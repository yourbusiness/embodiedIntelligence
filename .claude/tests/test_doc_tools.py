from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
HOOKS = ROOT / ".claude/hooks"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HOOKS))
import check_docs  # noqa: E402
import doc_map  # noqa: E402


class ReadonlyReminderTests(unittest.TestCase):
    def run_prompt(self, prompt: str) -> str:
        result = subprocess.run(
            [sys.executable, str(HOOKS / "readonly_reminder.py")],
            input=json.dumps({"prompt": prompt}),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_project_readonly_terms_are_covered(self):
        for prompt in ("检查项目配置", "读取配置", "分析配置", "排查问题", "看看配置"):
            with self.subTest(prompt=prompt):
                self.assertTrue(self.run_prompt(prompt).strip())

    def test_bare_modification_word_requests_scope_confirmation(self):
        output = self.run_prompt("梳理并改文档")
        self.assertIn("混合表述", output)

    def test_negated_or_nominal_modify_words_stay_readonly(self):
        for prompt in (
            "梳理一下，不要改任何文件",
            "检查各文档版本是否同步",
            "看看 1_plan 最新更新了什么",
            "分析一下哪些段落待修复",
            "检查有没有被删除的章节",
            "仔细检查项目中的claude code配置，看看有没有什么问题，注意细节，注意验证",
        ):
            with self.subTest(prompt=prompt):
                output = self.run_prompt(prompt)
                self.assertIn("本轮为只读", output)
                self.assertNotIn("混合表述", output)

    def test_real_modify_intent_beside_nominal_phrase_is_still_mixed(self):
        for prompt in (
            "检查各文档版本是否同步，然后更新 2_report",
            "梳理一下，不要改 A，但把 B 改成 C",
            "看看 1_plan 最新更新了什么，顺便修复第 3 节",
        ):
            with self.subTest(prompt=prompt):
                self.assertIn("混合表述", self.run_prompt(prompt))


class DocMapTests(unittest.TestCase):
    def test_inline_purchase_date_is_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "4_purchase/index.md"
            path.parent.mkdir()
            path.write_text("# 采购\n> 验证机；日期 2026-11-27。\n", encoding="utf-8")
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                info = doc_map.read_info(path, "采购清单")
            self.assertEqual(info.date, "2026-11-27")

    def test_markdown_output_includes_collected_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "1_plan/index.md"
            path.parent.mkdir()
            path.write_text(
                "# 方案\n> **版本**：v1.0\n> **日期**：2026-11-28\n## 2. 总体判断\n",
                encoding="utf-8",
            )
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                info = doc_map.read_info(path, "主方案")
            output = doc_map.format_markdown([info])
            self.assertIn("章节索引", output)
            self.assertIn("2. 总体判断", output)

    def test_all_research_pending_counts_are_aggregated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            documents = {
                "5_research/hardware/charge.md": "待核\n",
                "5_research/hardware/production.md": "待询价；待确认\n",
                "5_research/software/navigation.md": "待验证\n",
            }
            for rel, text in documents.items():
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                infos = doc_map.build_map()
                output = doc_map.format_session(infos)
            paths = {info.path for info in infos}
            self.assertTrue(set(documents).issubset(paths), paths)
            self.assertIn("[待核] 5_research 4", output)
            self.assertNotIn("charge.md 1", output)

    def test_missing_zero_docs_is_not_listed_as_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                infos = doc_map.build_map()
                markdown = doc_map.format_markdown(infos)
                session = doc_map.format_session(infos)
            self.assertNotIn("`0_docs/`", markdown)
            self.assertNotIn("`0_docs/`", session)
            (root / "0_docs").mkdir()
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                session = doc_map.format_session(doc_map.build_map())
            self.assertIn("`0_docs/`", session)

    def test_development_plan_is_listed_in_map_and_session_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "1_plan/index_v2.md"
            path.parent.mkdir(parents=True)
            path.write_text(
                "# 开发计划\n> - **版本**：v2.5（2026-11-29）\n> - **依据**：`1_plan/index.md` v1.17。\n## 1. 总览\n",
                encoding="utf-8",
            )
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                infos = doc_map.build_map()
                session = doc_map.format_session(infos)
                markdown = doc_map.format_markdown(infos)
            self.assertIn("1_plan/index_v2.md", {info.path for info in infos})
            self.assertIn("index_v2.md v2.5 2026-11-29", session)
            self.assertIn("`1_plan/index_v2.md`", markdown)
            self.assertIn("1. 总览", markdown)

    def test_build_map_lists_each_path_once_and_keeps_placeholder_role(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for rel, empty in (
                ("1_plan/index.md", False),
                ("5_research/hardware/charge.md", False),
                ("5_research/hardware/index.md", True),
                ("5_research/software/index.md", True),
            ):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                if empty:
                    path.touch()
                else:
                    path.write_text("# doc\n", encoding="utf-8")
            with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": str(root)}):
                infos = doc_map.build_map()
                markdown = doc_map.format_markdown(infos)
            paths = [info.path for info in infos]
            self.assertEqual(len(paths), len(set(paths)), paths)
            roles = {info.path: info.role for info in infos}
            self.assertEqual(roles["5_research/hardware/index.md"], "预留占位")
            self.assertEqual(roles["5_research/software/index.md"], "预留占位")
            placeholder_rows = [line for line in markdown.splitlines() if line.startswith("| `5_research/") and "index.md" in line]
            self.assertEqual(len(placeholder_rows), 2, placeholder_rows)
            self.assertTrue(all("专项调研" not in row for row in placeholder_rows), placeholder_rows)


class AuditTests(unittest.TestCase):
    def test_scope_excludes_all_outside_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / ".claude").mkdir()
            (root / ".claude/settings.json").write_text("{}", encoding="utf-8")
            (root / "4_purchase").mkdir()
            (root / "4_purchase/index.md").write_text("# 采购\n", encoding="utf-8")
            for rel in ("5_research/hardware/index.md", "5_research/software/index.md"):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            findings = check_docs.collect(root, quick=True, scope="4_purchase")
            self.assertTrue(
                all(f.path == "4_purchase" or f.path.startswith("4_purchase/") for f in findings),
                [(f.code, f.path) for f in findings],
            )

    def test_changed_documents_uses_real_git_diff(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "1_plan").mkdir()
            path = root / "1_plan/index.md"
            path.write_text("old\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "tests@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Config Tests"], check=True)
            subprocess.run(["git", "-C", str(root), "add", "1_plan/index.md"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", "fixture"], check=True)
            path.write_text("new\n", encoding="utf-8")
            self.assertTrue(hasattr(check_docs, "changed_documents"), "changed_documents is missing")
            self.assertEqual(check_docs.changed_documents(root), ["1_plan/index.md"])

    def test_config_version_check_covers_skills_and_agents(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "1_plan").mkdir()
            (root / "1_plan/index.md").write_text("> **版本**：v1.17\n", encoding="utf-8")
            paths = [
                root / ".claude/skills/doc-audit/SKILL.md",
                root / ".claude/agents/doc-auditor.md",
            ]
            for path in paths:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("当前主方案 v1.16\n", encoding="utf-8")
            findings = check_docs.check_config_versions(root)
            self.assertEqual(
                {f.path for f in findings},
                {".claude/skills/doc-audit/SKILL.md", ".claude/agents/doc-auditor.md"},
            )

    def test_document_read_errors_are_logged(self):
        stderr = io.StringIO()
        with mock.patch.object(Path, "read_text", side_effect=OSError("fixture read failure")):
            with contextlib.redirect_stderr(stderr):
                lines = check_docs.read_lines(Path("fixture.md"))
        self.assertEqual(lines, [])
        self.assertIn("fixture read failure", stderr.getvalue())

    def test_empty_hooks_report_all_required_registrations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for directory in (".claude/rules", ".claude/skills", ".claude/agents", ".claude/hooks"):
                (root / directory).mkdir(parents=True)
            (root / ".claude/settings.json").write_text("{}", encoding="utf-8")
            findings = check_docs.check_config(root)
            self.assertEqual(len(findings), 4)
            for script in ("doc_map.py", "readonly_reminder.py", "guard_write.py", "post_edit_check.py"):
                self.assertTrue(any(script in f.message for f in findings), script)

    def test_non_object_hooks_returns_findings_instead_of_raising(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / ".claude").mkdir()
            (root / ".claude/settings.json").write_text('{"hooks": null}', encoding="utf-8")
            try:
                findings = check_docs.check_config(root)
            except AttributeError as exc:
                self.fail(f"check_config raised instead of reporting invalid hooks: {exc}")
            self.assertTrue(any(f.code == "config" and "hooks" in f.message for f in findings))

    def test_hook_with_wrong_matcher_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for directory in (".claude/rules", ".claude/skills", ".claude/agents", ".claude/hooks"):
                (root / directory).mkdir(parents=True)
            for script in ("doc_map.py", "readonly_reminder.py", "guard_write.py", "post_edit_check.py"):
                (root / ".claude/hooks" / script).touch()
            settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
            settings["hooks"]["PostToolUse"][0]["matcher"] = "Edit"
            (root / ".claude/settings.json").write_text(json.dumps(settings), encoding="utf-8")
            findings = check_docs.check_config(root)
            self.assertTrue(
                any("PostToolUse" in f.message and "matcher" in f.message for f in findings),
                findings,
            )

    def test_changed_mode_keeps_global_config_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for directory in (".claude/rules", ".claude/skills", ".claude/agents", ".claude/hooks", "1_plan"):
                (root / directory).mkdir(parents=True)
            settings = {
                "hooks": {
                    "SessionStart": [{
                        "hooks": [{
                            "type": "command",
                            "command": "python3",
                            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/missing.py"],
                        }],
                    }],
                },
            }
            (root / ".claude/settings.json").write_text(json.dumps(settings), encoding="utf-8")
            path = root / "1_plan/index.md"
            path.write_text("old\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "tests@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Config Tests"], check=True)
            subprocess.run(["git", "-C", str(root), "add", "."], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", "fixture"], check=True)
            path.write_text("new\n", encoding="utf-8")
            normal = check_docs.collect(root, quick=True)
            changed = check_docs.collect(root, quick=True, changed=True)
            self.assertTrue(any(f.code == "config" for f in normal))
            self.assertTrue(any(f.code == "config" for f in changed), changed)

    def test_legacy_section_reference_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "1_plan/index.md"
            path.parent.mkdir()
            path.write_text("`1_plan/index.md` §7\nplan §7\n", encoding="utf-8")
            findings = check_docs.check_terminology(root, [path], None)
            legacy = [f for f in findings if f.code == "legacy-name"]
            self.assertEqual(len(legacy), 1)
            self.assertEqual(legacy[0].line, 2)

    def test_team_size_ignores_dates_person_months_and_negations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "1_plan/index.md"
            path.parent.mkdir()
            path.write_text(
                "# 方案\n\n> **版本**：v1.0\n\n## 1. 团队\n\n"
                "2026-11-27 人员入侵是必须档。\n"
                "2026-11-26 人员到岗。\n"
                "约 1.6 人月，共 0.7 人月。\n"
                "不设置专职测试。\n"
                "无专职测试与 C++/算法。\n"
                "5 人（去掉专职测试）后。\n"
                "没有专职测试，研发自测。\n"
                "不再设专职测试岗。\n",
                encoding="utf-8",
            )
            self.assertEqual(check_docs.check_team_size(root), [])

    def test_team_size_still_flags_real_headcount_and_dedicated_tester_claims(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / "1_plan/index.md"
            path.parent.mkdir()
            path.write_text(
                "# 方案\n\n> **版本**：v1.0\n\n## 1. 团队\n\n"
                "团队 6 人（研发 4 + 产品 1 + 负责人 1）。\n"
                "共7人。\n"
                "专职测试由测试同事负责。\n",
                encoding="utf-8",
            )
            findings = check_docs.check_team_size(root)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].code, "team-6-vs-7")
            self.assertIn("仍有 3 处", findings[0].message)


if __name__ == "__main__":
    unittest.main()
