#!/usr/bin/env python3
"""UserPromptSubmit: remind the model when the user asks for a read-only pass.

Non-blocking. Adds a short additionalContext only when the prompt looks like
"梳理/整理/看一下/检查/分析/排查" and does not clearly ask to modify.
"""

from __future__ import annotations

import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

READ_ONLY_RE = re.compile(r"梳理|整理|看一下|检查一下|读取一下|分析一下|排查一下|梳理方案")
MODIFY_RE = re.compile(r"修改|改成|改一下|改一版|落地|执行|同步|更新|修复|写入|创建|删除|调整|重写")


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    prompt = str(data.get("prompt") or data.get("user_prompt") or data.get("message") or "")
    if not READ_ONLY_RE.search(prompt):
        return 0

    if MODIFY_RE.search(prompt):
        msg = (
            "检测到“梳理 + 修改”混合表述：先复述范围并请用户确认；"
            "未确认前只读，不要写入/编辑/创建/删除。"
        )
    else:
        msg = (
            "检测到梳理类请求：本轮为只读。只允许读取、搜索、分析；"
            "禁止写入/编辑/创建/删除；问题列清单，等待明确修改指令。"
        )

    payload = {
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": msg,
        }
    }
    print(json.dumps(payload, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
