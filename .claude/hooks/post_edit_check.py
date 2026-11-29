#!/usr/bin/env python3
"""PostToolUse: lightweight, non-blocking check after editing a project document.

Emits additionalContext only when something is worth surfacing.
Never writes files, never blocks.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_engine as check_docs  # noqa: E402


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        print(f"Invalid hook JSON: {exc}", file=sys.stderr)
        return 0

    tool_input = data.get("tool_input") or {}
    raw = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not raw:
        return 0

    root = check_docs.project_root()
    path = Path(raw)
    if not check_docs.is_relative_to(path, root):
        return 0
    rel = check_docs.rel(root, path)
    if not rel.endswith(".md"):
        return 0
    if rel.split("/")[0] not in check_docs.DOC_DIRS:
        return 0
    if path.name in check_docs.SKIP_CONTENT:
        return 0

    findings = []
    findings += check_docs.check_local_refs(root, [path], None)
    findings += check_docs.check_version_drift(root, [path], None)
    findings += check_docs.check_terminology(root, [path], None)
    if rel == "2_report/index.md":
        findings += check_docs.check_report_style(root)
    if rel == "4_purchase/index.md":
        findings += check_docs.check_purchase_style(root)

    findings = check_docs.dedupe(findings)
    if not findings:
        return 0

    lines = [f"[post-edit] {len(findings)} 项提示，未阻塞："]
    for f in findings[:8]:
        loc = f"{f.path}:{f.line}" if f.line else f.path
        lines.append(f"- {f.severity} `{loc}` {f.message}")
    if len(findings) > 8:
        lines.append(f"- …其余 {len(findings) - 8} 项见 `/doc-audit`")

    payload = {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": "\n".join(lines),
        }
    }
    print(json.dumps(payload, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
