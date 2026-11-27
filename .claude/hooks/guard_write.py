#!/usr/bin/env python3
"""PreToolUse guard: protect immutable prompts and the document chain.

Blocks:
  - Any Edit/Write/MultiEdit to a prompt.md
  - Write that would empty a protected document
  - Destructive Bash commands targeting protected documents
  - Recursive rm of the project root / current directory / wildcard

Everything else is allowed. Emits hookSpecificOutput JSON and exits 0.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

DOC_DIRS = ("1_plan", "2_report", "3_question", "4_purchase", "5_research")

DESTRUCTIVE_TOKENS = {
    "rm",
    "rmdir",
    "mv",
    "del",
    "erase",
    "remove-item",
    "move-item",
    "truncate",
    "set-content",
    "out-file",
    "clear-content",
}
WRAPPERS = {"sudo", "command", "env", "do", "then", "else"}


def project_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parents[2]


def emit_deny(reason: str) -> None:
    payload = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }
    print(json.dumps(payload, ensure_ascii=False))


def is_under(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except (ValueError, OSError):
        return False


def protected_path(path: Path, root: Path) -> bool:
    if not is_under(path, root):
        return False
    if path.name == "prompt.md":
        return True
    parts = path.resolve().parts
    return any(part in DOC_DIRS for part in parts) and path.suffix.lower() == ".md"


def segments(cmd: str) -> list[str]:
    return [s for s in re.split(r"(?:&&|\|\||[;|\n])", cmd) if s.strip()]


def tokens(seg: str) -> list[str]:
    try:
        return [t.lower() for t in shlex.split(seg, posix=True)]
    except ValueError:
        return [t.lower() for t in seg.split()]


def destructive_segment(seg: str) -> bool:
    toks = tokens(seg)
    if not toks:
        return False
    i = 1 if toks[0] in WRAPPERS and len(toks) > 1 else 0
    head = toks[i]
    if head in DESTRUCTIVE_TOKENS:
        return True
    if head == "sed" and any(t == "-i" or t.startswith("-i") for t in toks[i + 1 :]):
        return True
    if head == "perl" and any(t.startswith("-p") and "i" in t for t in toks[i + 1 :]):
        return True
    # Output redirection, only when shlex gives a standalone redirection token.
    # This avoids false positives from quoted strings like echo "a > b".
    for t in toks:
        if t in {">", ">>"}:
            return True
        if re.match(r"^\d*>>?", t) and ">&" not in t:
            return True
    return False


BULK_LOOP_RE = re.compile(
    r"\bfor\b.*\bdo\b.*\b(?:rm|mv|del|remove-item|move-item)\b",
    re.IGNORECASE | re.DOTALL,
)


def bash_targets_protected(cmd: str) -> bool:
    lowered_all = cmd.lower()
    if BULK_LOOP_RE.search(lowered_all):
        if "*.md" in lowered_all or any(f"{d}/" in lowered_all for d in DOC_DIRS):
            return True
    for seg in segments(cmd):
        if not destructive_segment(seg):
            continue
        lowered = seg.lower()
        if "prompt.md" in lowered:
            return True
        for d in DOC_DIRS:
            if f"{d}/" in lowered or f"{d}\\" in lowered:
                return True
        if "*.md" in lowered:
            return True
        if "index.md" in lowered or "charge.md" in lowered:
            return True
    return False


def recursive_rm(cmd: str) -> bool:
    for seg in segments(cmd):
        toks = tokens(seg)
        if not toks:
            continue
        i = 1 if toks[0] in WRAPPERS and len(toks) > 1 else 0
        if toks[i] != "rm":
            continue
        rest = toks[i + 1 :]
        if not any(t.startswith("-") and "r" in t for t in rest):
            continue
        for t in rest:
            if t.startswith("-"):
                continue
            if t in {".", "*", "/", "~"} or re.match(r"^[a-z]:[\\/]", t):
                return True
    return False


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    tool = data.get("tool_name", "")
    tool_input = data.get("tool_input") or {}
    root = project_root()

    if tool in {"Edit", "Write", "MultiEdit", "NotebookEdit"}:
        raw = tool_input.get("file_path") or tool_input.get("notebook_path")
        if not raw:
            return 0
        path = Path(raw)
        if path.name == "prompt.md" and is_under(path, root):
            emit_deny(
                "prompt.md 是原始需求，按项目规范不可修改。"
                "如确需修改，请先明确解除该保护（修改 .claude/hooks/guard_write.py）。"
            )
            return 0
        if tool == "Write" and protected_path(path, root):
            content = tool_input.get("content", "")
            if not str(content).strip():
                emit_deny("拒绝把受保护文档写成空内容；如确需重置，请先说明并改用受控流程。")
                return 0
        return 0

    if tool == "Bash":
        cmd = str(tool_input.get("command", ""))
        if bash_targets_protected(cmd):
            emit_deny(
                "检测到可能删除/移动/覆盖项目文档的命令。"
                "项目内文档受保护；如确需操作，请先说明并改用受控流程。"
            )
            return 0
        if recursive_rm(cmd):
            emit_deny("检测到递归删除当前目录/项目根/通配符的命令，已拦截。")
            return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
