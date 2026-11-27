#!/usr/bin/env python3
"""Build a compact map of the project's document chain.

Used by:
  - SessionStart hook:  python doc_map.py --hook session
  - /doc-map skill:     python doc_map.py --format markdown

Read-only. Standard library only. UTF-8 output is forced for Windows consoles.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

VERSION_PATTERNS = [
    re.compile(r"\*\*版本\*\*\s*[：:]\s*(v\d+\.\d+)"),
    re.compile(r"方案版本记录\s*[：:]\s*(v\d+\.\d+)"),
]
DATE_PATTERNS = [
    re.compile(r"\*\*日期\*\*\s*[：:]\s*(20\d{2}-\d{2}-\d{2})"),
    re.compile(r"\*\*版本\*\*\s*[：:]\s*v\d+\.\d+\s*（(20\d{2}-\d{2}-\d{2})"),
    re.compile(r"方案版本记录\s*[：:]\s*v\d+\.\d+\s*（(20\d{2}-\d{2}-\d{2})"),
]
BASIS_PATTERN = re.compile(r"1_plan/index\.md`?\s*(v\d+\.\d+)")
PENDING_PATTERN = re.compile(r"待核|待验证|待询价|待确认|待实测|待补")

FILES = [
    ("1_plan/index.md", "主方案（权威源）"),
    ("2_report/index.md", "内部技术周报"),
    ("3_question/index.md", "八问解答"),
    ("4_purchase/index.md", "采购清单"),
    ("5_research/hardware/charge.md", "回充专项（定案依据）"),
    ("5_research/hardware/index.md", "预留占位"),
    ("5_research/software/index.md", "预留占位"),
]

PROMPTS = [
    "1_plan/prompt.md",
    "2_report/prompt.md",
    "3_question/prompt.md",
    "4_purchase/prompt.md",
]


@dataclass
class DocInfo:
    path: str
    role: str
    version: str
    date: str
    lines: int
    bytes: int
    pending: int
    sections: list[str]
    placeholder: bool


def project_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parents[2]


def first_match(text: str, patterns: list[re.Pattern[str]]) -> str:
    for pat in patterns:
        m = pat.search(text)
        if m:
            return m.group(1)
    return ""


def read_info(path: Path, role: str) -> DocInfo:
    if not path.exists():
        return DocInfo(str(path), role, "-", "-", 0, 0, 0, [], True)
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    size = path.stat().st_size
    version = first_match(text, VERSION_PATTERNS)
    date = first_match(text, DATE_PATTERNS)
    basis = ""
    for line in lines[:12]:
        m = BASIS_PATTERN.search(line)
        if m:
            basis = m.group(1)
            break
    if not version and basis:
        version = f"依据 {basis}"
    sections = [ln[3:].strip() for ln in lines if ln.startswith("## ")]
    pending = len(PENDING_PATTERN.findall(text))
    return DocInfo(
        path=str(path.relative_to(project_root()).as_posix()),
        role=role,
        version=version or "-",
        date=date or "-",
        lines=len(lines),
        bytes=size,
        pending=pending,
        sections=sections,
        placeholder=size == 0,
    )


def build_map() -> list[DocInfo]:
    root = project_root()
    infos = [read_info(root / rel, role) for rel, role in FILES]
    for rel in PROMPTS:
        p = root / rel
        infos.append(
            DocInfo(
                path=rel,
                role="原始需求（只读）",
                version="-",
                date="-",
                lines=len(p.read_text(encoding="utf-8").splitlines()) if p.exists() else 0,
                bytes=p.stat().st_size if p.exists() else 0,
                pending=0,
                sections=[],
                placeholder=not p.exists(),
            )
        )
    return infos


def format_markdown(infos: list[DocInfo]) -> str:
    rows = [
        "| 文件 | 角色 | 版本 | 日期 | 行数 | 待核 |",
        "|---|---|---|---|---:|---:|",
    ]
    for d in infos:
        version = d.version if not d.placeholder else "—"
        date = d.date if not d.placeholder else "—"
        note = "（预留占位）" if d.placeholder and "预留" not in d.role else ""
        rows.append(
            f"| `{d.path}` | {d.role}{note} | {version} | {date} | {d.lines} | {d.pending} |"
        )
    body = "\n".join(rows)
    return (
        body
        + "\n\n先读：`1_plan/index.md` §2/§3/§5/§6/§10；采购看 `4_purchase/index.md`；"
        "回充看 `5_research/hardware/charge.md`。\n"
        "只读：4 个 `prompt.md`。项目内不留 backup；需要比对时快照到 `%TEMP%`。\n"
        "空占位：`0_docs/`、`5_research/hardware/index.md`、`5_research/software/index.md`。"
    )


def format_session(infos: list[DocInfo]) -> str:
    by_path = {d.path: d for d in infos}

    def v(p: str) -> str:
        d = by_path.get(p)
        if not d or d.placeholder:
            return "—"
        return d.version

    def dt(p: str) -> str:
        d = by_path.get(p)
        if not d or d.placeholder:
            return "—"
        return d.date

    heads = [
        f"1_plan {v('1_plan/index.md')} {dt('1_plan/index.md')} 主方案",
        f"2_report {v('2_report/index.md')} {dt('2_report/index.md')} 周报",
        f"3_question {v('3_question/index.md')}",
        f"4_purchase {dt('4_purchase/index.md')}",
        f"charge.md {dt('5_research/hardware/charge.md')} 回充定案",
    ]
    pending = " | ".join(
        f"{(d.path.split('/')[0] if d.path.count('/') == 1 else d.path.split('/')[-1])} {d.pending}"
        for d in infos
        if d.pending and not d.placeholder
    )
    return "\n".join(
        [
            "[文档地图] " + " | ".join(heads),
            "[先读] `1_plan/index.md` §2/§3/§5/§6/§10；采购看 `4_purchase/index.md`；回充看 `5_research/hardware/charge.md`",
            "[只读] 4 个 `prompt.md`；项目内不留 backup，快照到 `%TEMP%`",
            "[待核] " + (pending or "无"),
            "[占位] `0_docs/`、`5_research/hardware/index.md`、`5_research/software/index.md`",
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Compact map of project documents")
    parser.add_argument("--format", choices=["markdown", "session", "json"], default="markdown")
    parser.add_argument("--hook", choices=["session"], help="emit hook JSON instead of plain text")
    args = parser.parse_args()

    infos = build_map()

    if args.hook == "session":
        payload = {
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": format_session(infos),
            }
        }
        print(json.dumps(payload, ensure_ascii=False))
        return 0

    if args.format == "json":
        print(json.dumps([asdict(d) for d in infos], ensure_ascii=False, indent=2))
    elif args.format == "session":
        print(format_session(infos))
    else:
        print(format_markdown(infos))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
