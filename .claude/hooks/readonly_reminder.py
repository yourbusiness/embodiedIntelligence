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

READ_ONLY_RE = re.compile(r"梳理|整理|看一下|看看|检查|读取|分析|排查")
MODIFY_RE = re.compile(r"改|落地|执行|同步|更新|修复|写入|创建|删除|调整|重写")
# 显式否定（“不要改”）和名词性用法（“是否同步”“待修复”“被删除”）不是修改指令，
# 先从提示里剥离，再用 MODIFY_RE 判断剩余文本。
NEGATION_RE = re.compile(
    r"(?:不要|不该|不应|不准|不得|不许|不能|不可|别|勿|无需|无须|不用|不必|不需要|禁止|不)"
    r"(?:再)?(?:改|修改|更改|改动|动|写入|编辑|创建|删除|更新|同步|调整|重写|落地|执行)"
)
NOMINAL_RE = re.compile(
    r"是否(?:已|已经)?(?:同步|更新|修改|删除|修复|改动|改)"
    r"|最新(?:的)?(?:更新|修改|改动)"
    r"|被(?:删除|修改|改动|移动|覆盖)"
    r"|待(?:修复|更新|修改|同步|删除)"
    r"|有没有(?:被)?(?:删除|修改|更新|改动)"
    r"|做了(?:哪些|什么)(?:更新|修改|改动)"
)


def wants_modification(prompt: str) -> bool:
    text = NOMINAL_RE.sub("", NEGATION_RE.sub("", prompt))
    return bool(MODIFY_RE.search(text))


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        print(f"Invalid hook JSON: {exc}", file=sys.stderr)
        return 0

    prompt = str(data.get("prompt") or data.get("user_prompt") or data.get("message") or "")
    if not READ_ONLY_RE.search(prompt):
        return 0

    if wants_modification(prompt):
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
