#!/usr/bin/env python3
"""Read-only checks for the project's document chain and Claude configuration."""

from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DOC_DIRS = ["1_plan", "2_report", "3_question", "4_purchase", "5_research"]
SKIP_CONTENT = {"prompt.md"}
PENDING_RE = re.compile(r"待核|待验证|待询价|待确认|待实测|待补")
REF_RE = re.compile(r"`((?:0_docs|1_plan|2_report|3_question|4_purchase|5_research)/[^`\n]+)`")
PLAN_VERSION_RE = re.compile(r"\*\*版本\*\*\s*[：:]\s*(v\d+\.\d+)")
BASIS_VERSION_RE = re.compile(r"1_plan/index\.md`?\s*(v\d+\.\d+)")
REPORT_VERSION_RE = re.compile(r"\*\*版本\*\*\s*[：:]\s*(v\d+\.\d+)")
OLD_NAMES = ["plan.md", "report.md", "answer.md", "purchase.md", "question.md", "programme.md"]
OLD_SECTION_REF_RE = re.compile(r"(?<![\w/])(?:plan|report|answer|purchase|question)\s*§")
REQUIRED_HOOKS = {
    "SessionStart": ("doc_map.py", None),
    "UserPromptSubmit": ("readonly_reminder.py", None),
    "PreToolUse": ("guard_write.py", "Edit|Write|MultiEdit|Bash"),
    "PostToolUse": ("post_edit_check.py", "Edit|Write|MultiEdit"),
}
REPORT_BANNED = [
    "一句话",
    "为什么这条路最适合",
    "不靠运气",
    "本质上",
    "值得注意",
    "真正的",
]
REPORT_BANNED_REGEX = [re.compile(r"不是.{0,16}而是")]


@dataclass
class Finding:
    severity: str  # P1 / P2 / P3
    code: str
    path: str
    line: int
    message: str
    evidence: str = ""


def project_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parents[2]


def rel(root: Path, p: Path) -> str:
    try:
        return p.relative_to(root).as_posix()
    except ValueError:
        return p.as_posix()


def is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except (ValueError, OSError):
        return False


def iter_docs(root: Path) -> list[Path]:
    out: list[Path] = []
    for d in DOC_DIRS:
        base = root / d
        if base.exists():
            out.extend(sorted(base.rglob("*.md")))
    return out


def read_lines(p: Path) -> list[str]:
    try:
        return p.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        print(f"[check_docs] Cannot read {p}: {exc}", file=sys.stderr)
        return []


def clip(s: str, n: int = 110) -> str:
    s = s.strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def plan_version(root: Path) -> str:
    p = root / "1_plan/index.md"
    if not p.exists():
        return ""
    m = PLAN_VERSION_RE.search(p.read_text(encoding="utf-8", errors="replace"))
    return m.group(1) if m else ""


def report_version(root: Path) -> str:
    p = root / "2_report/index.md"
    if not p.exists():
        return ""
    m = REPORT_VERSION_RE.search(p.read_text(encoding="utf-8", errors="replace"))
    return m.group(1) if m else ""


def check_local_refs(root: Path, docs: list[Path], scope: str | None) -> list[Finding]:
    findings: list[Finding] = []
    for p in docs:
        if p.name in SKIP_CONTENT:
            continue
        rp = rel(root, p)
        if scope and not (rp == scope or rp.startswith(scope.rstrip("/") + "/")):
            continue
        for lineno, line in enumerate(read_lines(p), 1):
            for raw in REF_RE.findall(line):
                target = re.split(r"[§\s]", raw, maxsplit=1)[0].rstrip("。，,;)）]")
                if not target or "*" in target or "?" in target:
                    continue
                if target.endswith("§"):
                    target = target[:-1]
                full = root / target
                if not full.exists():
                    findings.append(
                        Finding("P1", "broken-ref", rp, lineno, f"引用路径不存在：{target}", clip(line))
                    )
    return findings


def check_version_drift(root: Path, docs: list[Path], scope: str | None) -> list[Finding]:
    findings: list[Finding] = []
    pv = plan_version(root)
    rv = report_version(root)
    if not pv:
        return findings
    for p in docs:
        if p.name in SKIP_CONTENT:
            continue
        rp = rel(root, p)
        if scope and not (rp == scope or rp.startswith(scope.rstrip("/") + "/")):
            continue
        if rp == "1_plan/index.md":
            continue
        for lineno, line in enumerate(read_lines(p), 1):
            trusted = lineno <= 12 or "依据" in line
            if not trusted:
                continue
            m = BASIS_VERSION_RE.search(line)
            if m and m.group(1) != pv:
                findings.append(
                    Finding(
                        "P1", "version-drift", rp, lineno,
                        f"引用 1_plan 版本 {m.group(1)}，当前为 {pv}", clip(line),
                    )
                )
            if rp == "2_report/index.md" and rv:
                m2 = re.search(r"2_report/index\.md`?\s*(v\d+\.\d+)", line)
                if m2 and m2.group(1) != rv:
                    findings.append(
                        Finding(
                            "P1", "version-drift", rp, lineno,
                            f"引用 2_report 版本 {m2.group(1)}，当前为 {rv}", clip(line),
                        )
                    )
    return findings


def check_terminology(root: Path, docs: list[Path], scope: str | None) -> list[Finding]:
    findings: list[Finding] = []
    for p in docs:
        if p.name in SKIP_CONTENT:
            continue
        rp = rel(root, p)
        if scope and not (rp == scope or rp.startswith(scope.rstrip("/") + "/")):
            continue
        for lineno, line in enumerate(read_lines(p), 1):
            if "扩展坞" in line:
                findings.append(
                    Finding("P1", "term-dock", rp, lineno, "应统一用“拓展坞”，当前为“扩展坞”", clip(line))
                )
            if "伴飞" in line:
                findings.append(
                    Finding("P2", "term-bangfei", rp, lineno, "算力机应称“外挂 x86 / 外挂算力”，不用“伴飞”", clip(line))
                )
            for old in OLD_NAMES:
                if old in line:
                    findings.append(
                        Finding("P1", "legacy-name", rp, lineno, f"使用了旧文件名 {old}", clip(line))
                    )
                    break
            if OLD_SECTION_REF_RE.search(line):
                findings.append(
                    Finding("P1", "legacy-name", rp, lineno, "使用了旧式章节引用，应写完整相对路径", clip(line))
                )
    return findings


def check_empty_placeholders(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    zero = root / "0_docs"
    if zero.exists() and not any(zero.iterdir()):
        findings.append(Finding("P3", "placeholder", "0_docs/", 0, "空目录，背景文档已丢失；引用背景看 1_plan/prompt.md"))
    for relp in ["5_research/hardware/index.md", "5_research/software/index.md"]:
        p = root / relp
        if p.exists() and p.stat().st_size == 0:
            findings.append(Finding("P3", "placeholder", relp, 0, "预留占位，不是正文"))
    return findings


def check_stale_todos(root: Path, docs: list[Path], scope: str | None) -> list[Finding]:
    findings: list[Finding] = []
    for p in docs:
        if p.name in SKIP_CONTENT:
            continue
        rp = rel(root, p)
        if scope and not (rp == scope or rp.startswith(scope.rstrip("/") + "/")):
            continue
        for lineno, line in enumerate(read_lines(p), 1):
            m = PENDING_RE.search(line)
            if m:
                findings.append(
                    Finding("P2", "stale-todo", rp, lineno, f"未闭环标记：{m.group(0)}", clip(line))
                )
    return findings


def check_report_style(root: Path) -> list[Finding]:
    p = root / "2_report/index.md"
    if not p.exists():
        return []
    findings: list[Finding] = []
    for lineno, line in enumerate(read_lines(p), 1):
        for phrase in REPORT_BANNED:
            if phrase in line:
                findings.append(
                    Finding("P2", "report-tone", "2_report/index.md", lineno, f"周报禁用表述：{phrase}", clip(line))
                )
                break
        else:
            for pat in REPORT_BANNED_REGEX:
                if pat.search(line):
                    findings.append(
                        Finding("P2", "report-tone", "2_report/index.md", lineno, "周报避免“不是…而是…”式说服性解释", clip(line))
                    )
                    break
    return findings


def check_purchase_style(root: Path) -> list[Finding]:
    p = root / "4_purchase/index.md"
    if not p.exists():
        return []
    text = p.read_text(encoding="utf-8", errors="replace")
    findings: list[Finding] = []
    a = text.find("方案 A")
    b = text.find("方案 B")
    if a != -1 and b != -1 and b < a:
        findings.append(Finding("P2", "purchase-order", "4_purchase/index.md", 0, "推荐方案 A 应排在方案 B 之前"))
    if "外挂 x86" not in text:
        findings.append(Finding("P2", "purchase-term", "4_purchase/index.md", 0, "未出现统一术语“外挂 x86”"))
    return findings


TEAM_PATTERNS = [
    # 排除日期/小数里的 6、7（“2026-11-27 人员”“1.6 人月”），排除“人月/人天”等单位。
    re.compile(r"(?<![\d.])(?:6|7)\s*人(?![月天工时年])"),
    re.compile(r"C\+\+\s*后端"),
    re.compile(r"后续引入\s*1\s*名\s*C\+\+"),
    re.compile(r"专职测试"),
    re.compile(r"\+\s*1\s*测试"),
    re.compile(r"1\s*名\s*测试|一名测试"),
    re.compile(r"\|\s*测试\s*\|\s*测试\s*\|"),
    re.compile(r"测试协助"),
    re.compile(r"测试不单独配机"),
]
# 否定表述（“不设/无/没有/去掉/不再设置专职测试”）先剥离，不计。
NEGATED_TEAM = re.compile(
    r"(?:不再设|不设置|不设立|不配备|不安排|不引入|不设|没有|无|去掉)\s*专职测试"
)


def check_team_size(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for relp, severity in [
        ("1_plan/index.md", "P1"),
        ("3_question/index.md", "P2"),
        ("2_report/index.md", "P2"),
        ("4_purchase/index.md", "P2"),
    ]:
        p = root / relp
        if not p.exists():
            continue
        lines = read_lines(p)
        cutoff = len(lines)
        for i, line in enumerate(lines):
            if i < 6:
                continue
            head = line.lstrip("*> -")
            is_history = (
                head.startswith("方案版本记录")
                or "修订记录" in head[:12]
                or re.match(r"版本\*{0,2}\s*[：:]", head) is not None
            )
            if is_history:
                cutoff = i
                break
        hits: list[tuple[int, str]] = []
        for lineno, line in enumerate(lines[:cutoff], 1):
            if lineno <= 6:
                continue
            scan = NEGATED_TEAM.sub("", line)
            if any(pat.search(scan) for pat in TEAM_PATTERNS):
                hits.append((lineno, line))
        if not hits:
            continue
        line_list = ", ".join(str(n) for n, _ in hits[:12])
        more = "" if len(hits) <= 12 else f" 等 {len(hits)} 处"
        findings.append(
            Finding(
                severity, "team-6-vs-7", relp, hits[0][0],
                f"按 2026-11-27 用户确认的 5 人口径（研发 3 + 产品 1 + 负责人 1，不设专职测试），仍有 {len(hits)} 处 6 人/7 人/专职测试/C++ 专职表述待同步（行 {line_list}{more}）",
                clip(hits[0][1]),
            )
        )
    return findings


def check_prompt_protection(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for d in ["1_plan", "2_report", "3_question", "4_purchase"]:
        p = root / d / "prompt.md"
        if not p.exists():
            findings.append(Finding("P2", "prompt-missing", f"{d}/prompt.md", 0, "原始需求文件缺失"))
            continue
        head = "\n".join(read_lines(p))
        if "不要改动" not in head:
            findings.append(Finding("P2", "prompt-immutable", f"{d}/prompt.md", 0, "未找到“不要改动”声明，仍按只读处理"))
    return findings


def check_config(root: Path) -> list[Finding]:
    findings: list[Finding] = []

    def config_error(message: str) -> None:
        findings.append(Finding("P1", "config", ".claude/settings.json", 0, message))

    settings = root / ".claude/settings.json"
    if not settings.exists():
        config_error("缺少 settings.json")
    else:
        try:
            data = json.loads(settings.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            config_error(f"无法读取或解析 JSON：{exc}")
            data = None
        if data is not None:
            hooks = {}
            registrations = []
            if not isinstance(data, dict):
                config_error("settings.json 顶层必须是对象")
            else:
                raw_hooks = data.get("hooks", {})
                if not isinstance(raw_hooks, dict):
                    config_error("hooks 必须是对象")
                else:
                    hooks = raw_hooks
            for event, groups in hooks.items():
                if not isinstance(groups, list):
                    config_error(f"{event} 必须是 hook 组数组")
                    continue
                for group in groups:
                    if not isinstance(group, dict):
                        config_error(f"{event} 存在非对象 hook 组")
                        continue
                    hook_list = group.get("hooks", [])
                    if not isinstance(hook_list, list):
                        config_error(f"{event} 的 hooks 必须是数组")
                        continue
                    matcher = group.get("matcher")
                    for hook in hook_list:
                        if not isinstance(hook, dict):
                            config_error(f"{event} 存在非对象 hook")
                            continue
                        cmd = hook.get("command", "")
                        args = hook.get("args", []) or []
                        if not isinstance(args, list):
                            config_error(f"{event} 的 hook args 必须是数组")
                            args = []
                        for part in [cmd, *args]:
                            if isinstance(part, str) and "${CLAUDE_PROJECT_DIR}" in part:
                                path = part.replace("${CLAUDE_PROJECT_DIR}/", "")
                                if path.endswith(".py"):
                                    registrations.append((event, Path(path).name, matcher))
                                    if not (root / path).exists():
                                        config_error(f"hook 脚本不存在：{path}")
            for event, (script, expected_matcher) in REQUIRED_HOOKS.items():
                matches = [r for r in registrations if r[0] == event and r[1] == script]
                if not matches:
                    config_error(f"缺少 {event} hook 注册：{script}")
                    continue
                if expected_matcher is not None:
                    expected = set(expected_matcher.split("|"))
                    if not any(isinstance(r[2], str) and set(r[2].split("|")) == expected for r in matches):
                        config_error(f"{event} 中 {script} 的 matcher 应为 {expected_matcher}")
    for d in [".claude/rules", ".claude/skills", ".claude/agents", ".claude/hooks"]:
        if not (root / d).exists():
            findings.append(Finding("P1", "config", d, 0, "配置目录不存在"))
    return findings


def config_files(root: Path) -> list[Path]:
    files = [root / "AGENTS.md", root / "CLAUDE.md"]
    for directory in (".claude/rules", ".claude/agents"):
        files.extend(sorted((root / directory).glob("*.md")))
    files.extend(sorted((root / ".claude/skills").rglob("*.md")))
    return [p for p in files if p.exists()]


def check_config_versions(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    pv = plan_version(root)
    rv = report_version(root)
    for p in config_files(root):
        rp = rel(root, p)
        for lineno, line in enumerate(read_lines(p), 1):
            patterns = [
                (re.compile(r"当前主方案\s*(v\d+\.\d+)"), pv, "1_plan"),
                (re.compile(r"当前版本\s*(v\d+\.\d+)"), pv, "1_plan"),
                (re.compile(r"汇报\s*(v\d+\.\d+)"), rv, "2_report"),
                (re.compile(r"`1_plan(?:/index\.md)?`\s*(v\d+\.\d+)"), pv, "1_plan"),
                (re.compile(r"`2_report(?:/index\.md)?`\s*(v\d+\.\d+)"), rv, "2_report"),
            ]
            for pat, current, label in patterns:
                m = pat.search(line)
                if m and current and m.group(1) != current:
                    findings.append(
                        Finding(
                            "P2", "config-version-drift", rp, lineno,
                            f"{label} 配置版本 {m.group(1)}，当前为 {current}", clip(line),
                        )
                    )
            if "`1_plan/index.md`" in line and pv:
                m = re.search(r"\|\s*(v\d+\.\d+)\s*/", line)
                if m and m.group(1) != pv:
                    findings.append(
                        Finding(
                            "P2", "config-version-drift", rp, lineno,
                            f"1_plan 配置版本 {m.group(1)}，当前为 {pv}", clip(line),
                        )
                    )
            if "`2_report/index.md`" in line and rv:
                m = re.search(r"\|\s*(v\d+\.\d+)\s*/", line)
                if m and m.group(1) != rv:
                    findings.append(
                        Finding(
                            "P2", "config-version-drift", rp, lineno,
                            f"2_report 配置版本 {m.group(1)}，当前为 {rv}", clip(line),
                        )
                    )
    return findings


def dedupe(findings: list[Finding]) -> list[Finding]:
    seen = set()
    out = []
    for f in findings:
        key = (f.severity, f.code, f.path, f.line, f.message)
        if key in seen:
            continue
        seen.add(key)
        out.append(f)
    return out
