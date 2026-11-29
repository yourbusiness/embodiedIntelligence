#!/usr/bin/env python3
"""CLI for read-only document consistency checks.

Examples:
  python3 check_docs.py --json --quick
  python3 check_docs.py --json --stale --scope 1_plan
  python3 check_docs.py --json --quick --changed
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_engine import (  # noqa: E402
    DOC_DIRS,
    SKIP_CONTENT,
    Finding,
    check_config,
    check_config_versions,
    check_empty_placeholders,
    check_local_refs,
    check_prompt_protection,
    check_purchase_style,
    check_report_style,
    check_stale_todos,
    check_team_size,
    check_terminology,
    check_version_drift,
    dedupe,
    is_relative_to,
    iter_docs,
    project_root,
    read_lines,
    rel,
)


def git_document_paths(root: Path, *args: str) -> list[str]:
    result = subprocess.run(
        ["git", "-C", str(root), *args, "-z", "--", *DOC_DIRS],
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        message = result.stderr.strip() or f"git exited with {result.returncode}"
        raise RuntimeError(f"Cannot determine changed documents: {message}")
    return [name for name in result.stdout.split("\0") if name.endswith(".md")]


def changed_documents(root: Path) -> list[str]:
    """Return tracked edits plus untracked Markdown files in document directories."""
    tracked = git_document_paths(root, "diff", "--name-only", "--diff-filter=ACMR", "HEAD")
    untracked = git_document_paths(root, "ls-files", "--others", "--exclude-standard")
    return sorted(set(tracked + untracked))


def in_scope(path: str, scope: str) -> bool:
    normalized = scope.strip().strip("/").rstrip("/")
    candidate = path.rstrip("/")
    return candidate == normalized or candidate.startswith(normalized + "/")


def collect(
    root: Path,
    *,
    quick: bool = False,
    stale: bool = False,
    scope: str | None = None,
    changed: bool = False,
) -> list[Finding]:
    selected = set(changed_documents(root)) if changed else None
    docs = (
        [root / name for name in sorted(selected) if (root / name).exists()]
        if selected is not None
        else iter_docs(root)
    )
    findings: list[Finding] = []
    findings += check_config(root)
    findings += check_config_versions(root)
    findings += check_prompt_protection(root)
    findings += check_local_refs(root, docs, scope)
    version_docs = iter_docs(root) if changed else docs
    findings += check_version_drift(root, version_docs, scope)
    findings += check_team_size(root)
    if not quick:
        findings += check_terminology(root, docs, scope)
        findings += check_report_style(root)
        findings += check_purchase_style(root)
    findings += check_empty_placeholders(root)
    if stale:
        findings += check_stale_todos(root, docs, scope)

    if scope:
        findings = [f for f in findings if in_scope(f.path, scope)]
    if selected is not None:
        cross_document = {"version-drift", "config-version-drift", "config"}
        findings = [f for f in findings if f.path in selected or f.code in cross_document]

    order = {"P1": 0, "P2": 1, "P3": 2}
    return sorted(dedupe(findings), key=lambda f: (order.get(f.severity, 9), f.path, f.line))


def summary(findings: list[Finding]) -> dict[str, int]:
    out = {"P1": 0, "P2": 0, "P3": 0}
    for f in findings:
        out[f.severity] = out.get(f.severity, 0) + 1
    return out


def format_text(findings: list[Finding]) -> str:
    if not findings:
        return "未发现需要报告的问题。"
    lines = ["| 级别 | 位置 | 问题 | 证据 |", "|---|---|---|---|"]
    for f in findings:
        loc = f"{f.path}:{f.line}" if f.line else f.path
        lines.append(f"| {f.severity} | `{loc}` | {f.message} | {f.evidence} |")
    s = summary(findings)
    lines.append("")
    lines.append(f"合计：P1 {s.get('P1', 0)} / P2 {s.get('P2', 0)} / P3 {s.get('P3', 0)}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only document consistency checks")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    parser.add_argument("--quick", action="store_true", help="skip style/stale checks")
    parser.add_argument("--stale", action="store_true", help="list every pending marker")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--changed", action="store_true", help="check Git-changed documents")
    mode.add_argument("--scope", default=None, help="limit all findings to a path prefix")
    args = parser.parse_args()

    root = project_root()
    try:
        findings = collect(
            root,
            quick=args.quick,
            stale=args.stale,
            scope=args.scope,
            changed=args.changed,
        )
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {"summary": summary(findings), "findings": [asdict(f) for f in findings]},
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(format_text(findings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
