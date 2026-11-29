from __future__ import annotations

import json
import shutil
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ProjectConfigTests(unittest.TestCase):
    def test_registered_hooks_use_available_python3(self):
        settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        commands = [
            hook["command"]
            for groups in settings["hooks"].values()
            for group in groups
            for hook in group["hooks"]
        ]
        self.assertEqual(len(commands), 4)
        self.assertTrue(all(command == "python3" for command in commands), commands)
        self.assertIsNotNone(shutil.which("python3"))

    def test_permission_rules_match_current_commands_and_playwright_server(self):
        settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        allow = settings["permissions"]["allow"]
        self.assertIn("Bash(python3 .claude/hooks/*)", allow)
        self.assertIn("mcp__plugin_playwright_playwright__*", allow)

    def test_skill_commands_use_python3(self):
        for path in (ROOT / ".claude/skills").glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("python .claude/hooks/", text, str(path))
            self.assertNotIn('python -c "', text, str(path))

    def test_gitignore_covers_local_and_generated_files(self):
        ignore = ROOT / ".gitignore"
        self.assertTrue(ignore.exists())
        text = ignore.read_text(encoding="utf-8")
        for entry in ("__pycache__/", "*.py[cod]", ".claude/settings.local.json"):
            self.assertIn(entry, text)
        self.assertFalse((ROOT / ".claude/hooks/__pycache__/check_docs.cpython-314.pyc").exists())

    def test_config_docs_do_not_assume_windows_temp_or_missing_git(self):
        paths = [ROOT / name for name in ("AGENTS.md", "CLAUDE.md", "CLAUDE_CONFIG_GUIDE.md")]
        paths.extend((ROOT / ".claude").rglob("*.md"))
        for path in paths:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("%TEMP%", text, str(path))
            self.assertNotIn("C:\\Users\\wangbo", text, str(path))
            lowered = text.lower()
            self.assertNotIn("不是 git 仓库", lowered, str(path))
            self.assertNotIn("没有 git 基线", lowered, str(path))


if __name__ == "__main__":
    unittest.main()
