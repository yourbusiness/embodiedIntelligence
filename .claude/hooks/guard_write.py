#!/usr/bin/env python3
"""PreToolUse guard: protect immutable prompts and the document chain.

This is a guard against common accidents, not a shell security boundary.
All denials use hookSpecificOutput; malformed input is logged and left to the
normal permission system.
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

DOC_DIRS = ("plan", "purchase", "research")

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
GIT_DESTRUCTIVE = {"restore", "checkout", "reset", "clean"}
WRAPPERS = {"sudo", "command", "env", "do", "then", "else"}
PYTHON_WRITE_PATTERNS = [
    re.compile(r"Path\(\s*['\"]([^'\"]+)['\"]\s*\)\.(?:write_text|write_bytes)\s*\("),
    re.compile(r"\bopen\(\s*['\"]([^'\"]+)['\"]\s*,\s*['\"][^'\"]*[wa+][^'\"]*['\"]"),
]
BULK_LOOP_RE = re.compile(
    r"\bfor\b.*\bdo\b.*\b(?:rm|mv|del|remove-item|move-item)\b",
    re.IGNORECASE | re.DOTALL,
)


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
    # Only the project's top-level document folders count; the folder names are
    # generic words now (e.g. .claude/skills/research/ must not be protected).
    try:
        parts = path.resolve().relative_to(root.resolve()).parts
    except (ValueError, OSError):
        return False
    return bool(parts) and parts[0] in DOC_DIRS and path.suffix.lower() == ".md"


def resolve_target(raw: str, cwd: Path) -> Path:
    expanded = os.path.expandvars(os.path.expanduser(raw.strip()))
    path = Path(expanded)
    if not path.is_absolute():
        path = cwd / path
    return path.resolve()


def protected_target(path: Path, root: Path) -> bool:
    resolved = path.resolve()
    root = root.resolve()
    if resolved == root:
        return True
    for directory in DOC_DIRS:
        base = (root / directory).resolve()
        if resolved == base or base in resolved.parents:
            return True
    return protected_path(resolved, root)


def segments(cmd: str) -> list[str]:
    return [s for s in re.split(r"(?:&&|\|\||[;|\n])", cmd) if s.strip()]


def tokens(seg: str) -> list[str]:
    try:
        return shlex.split(seg, posix=True)
    except ValueError:
        return seg.split()


def command_head(toks: list[str]) -> int:
    i = 0
    while i < len(toks) - 1 and toks[i].lower() in WRAPPERS:
        i += 1
    return i


def next_cwd(seg: str, cwd: Path) -> Path:
    toks = tokens(seg)
    if not toks:
        return cwd
    i = command_head(toks)
    if toks[i].lower() != "cd":
        return cwd
    args = toks[i + 1 :]
    if not args:
        return Path.home()
    if args[0] == "-":
        return cwd
    raw = next((token for token in args if token != "--" and not token.startswith("-")), "")
    if not raw:
        return cwd
    try:
        return resolve_target(raw, cwd)
    except (OSError, ValueError):
        return cwd


def destructive_segment(seg: str) -> bool:
    toks = tokens(seg)
    if not toks:
        return False
    lowered = [t.lower() for t in toks]
    i = command_head(toks)
    head = lowered[i]
    if head in DESTRUCTIVE_TOKENS:
        return True
    if head == "git" and any(t in GIT_DESTRUCTIVE for t in lowered[i + 1 : i + 3]):
        return True
    if head == "sed" and any(t == "-i" or t.startswith("-i") for t in lowered[i + 1 :]):
        return True
    if head == "perl" and any(t.startswith("-p") and "i" in t for t in lowered[i + 1 :]):
        return True
    return False


def repository_wide_git_destructive(seg: str) -> bool:
    toks = tokens(seg)
    if not toks:
        return False
    lowered = [t.lower() for t in toks]
    i = command_head(toks)
    if lowered[i] != "git":
        return False
    subcommands = lowered[i + 1 : i + 3]
    reset_hard = "reset" in subcommands and "--hard" in lowered
    clean = "clean" in subcommands and not {"-n", "--dry-run"}.intersection(lowered)
    return reset_hard or clean


def copy_destination(seg: str, cwd: Path) -> Path | None:
    toks = tokens(seg)
    if not toks or toks[command_head(toks)].lower() != "cp":
        return None
    operands = [token for token in toks[command_head(toks) + 1 :] if not token.startswith("-")]
    if len(operands) < 2:
        return None
    try:
        return resolve_target(operands[-1], cwd)
    except (OSError, ValueError):
        return None


def redirection_targets(seg: str, cwd: Path) -> list[Path]:
    targets = []
    toks = tokens(seg)
    for i, token in enumerate(toks):
        match = re.match(r"^\d*(>>?)(.*)$", token)
        if not match or match.group(2).startswith("&"):
            continue
        raw = match.group(2)
        if not raw and i + 1 < len(toks):
            raw = toks[i + 1]
        if not raw:
            continue
        try:
            targets.append(resolve_target(raw, cwd))
        except (OSError, ValueError):
            continue
    return targets


def token_targets(seg: str, cwd: Path) -> list[Path]:
    targets = []
    for token in tokens(seg):
        token = re.sub(r"^\d*>>?", "", token).rstrip(";")
        if not token or token.startswith("-") or token in {"=", ">", ">>"}:
            continue
        try:
            targets.append(resolve_target(token, cwd))
        except (OSError, ValueError):
            continue
    return targets


def bash_targets_protected(cmd: str, root: Path, cwd: Path) -> bool:
    if BULK_LOOP_RE.search(cmd):
        if any(protected_target(path, root) for path in token_targets(cmd, cwd)):
            return True
        if re.search(r"(?<![/\w])\*\.md\b", cmd.lower()):
            return True

    current_cwd = cwd
    for seg in segments(cmd):
        for pattern in PYTHON_WRITE_PATTERNS:
            for match in pattern.finditer(seg):
                if protected_path(resolve_target(match.group(1), current_cwd), root):
                    return True

        if repository_wide_git_destructive(seg) and is_under(current_cwd, root):
            return True

        destination = copy_destination(seg, current_cwd)
        if destination is not None and protected_target(destination, root):
            return True

        if destructive_segment(seg):
            if any(protected_target(path, root) for path in token_targets(seg, current_cwd)):
                return True

        if any(protected_target(path, root) for path in redirection_targets(seg, current_cwd)):
            return True

        current_cwd = next_cwd(seg, current_cwd)
    return False


def recursive_rm(cmd: str, root: Path, cwd: Path) -> bool:
    root = root.resolve()
    current_cwd = cwd.resolve()
    for seg in segments(cmd):
        toks = tokens(seg)
        if toks:
            i = command_head(toks)
            if toks[i].lower() == "rm":
                rest = toks[i + 1 :]
                if any(t.startswith("-") and "r" in t.lower() for t in rest):
                    for token in rest:
                        if token.startswith("-"):
                            continue
                        if any(char in token for char in "*?["):
                            return True
                        try:
                            target = resolve_target(token, current_cwd)
                        except (OSError, ValueError):
                            continue
                        if target in {Path("/"), Path.home(), root, current_cwd} or target in root.parents:
                            return True
            current_cwd = next_cwd(seg, current_cwd)
    return False


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        print(f"Invalid hook JSON: {exc}", file=sys.stderr)
        return 0

    tool = data.get("tool_name", "")
    tool_input = data.get("tool_input") or {}
    root = project_root()
    try:
        cwd = Path(data.get("cwd") or root).resolve()
    except OSError:
        cwd = root

    if tool in {"Edit", "Write", "MultiEdit", "NotebookEdit"}:
        raw = tool_input.get("file_path") or tool_input.get("notebook_path")
        if not raw:
            return 0
        path = resolve_target(str(raw), cwd)
        if path.name == "prompt.md" and is_under(path, root):
            emit_deny("prompt.md 是原始需求，按项目规范不可修改；不要通过调整 Hook 绕过。")
            return 0
        if tool == "Write" and protected_path(path, root):
            content = tool_input.get("content", "")
            if not str(content).strip():
                emit_deny("拒绝把受保护文档写成空内容；如确需重置，请先说明并改用受控流程。")
                return 0
        return 0

    if tool == "Bash":
        cmd = str(tool_input.get("command", ""))
        if bash_targets_protected(cmd, root, cwd):
            emit_deny(
                "检测到可能删除/移动/覆盖项目文档的命令。"
                "项目内文档受保护；如确需操作，请先说明并改用受控流程。"
            )
            return 0
        if recursive_rm(cmd, root, cwd):
            emit_deny("检测到递归删除当前目录/项目根/通配符的命令，已拦截。")
            return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
