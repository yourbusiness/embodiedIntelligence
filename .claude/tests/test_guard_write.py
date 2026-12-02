from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".claude/hooks/guard_write.py"


class GuardWriteTests(unittest.TestCase):
    def setUp(self):
        self.project_tmp = tempfile.TemporaryDirectory()
        self.outside_tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.project_tmp.name).resolve()
        self.outside = Path(self.outside_tmp.name).resolve()
        (self.project / "plan").mkdir()

    def tearDown(self):
        self.project_tmp.cleanup()
        self.outside_tmp.cleanup()

    def run_guard(self, tool: str, tool_input: dict) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["CLAUDE_PROJECT_DIR"] = str(self.project)
        payload = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.project)}
        return subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            cwd=self.project,
            env=env,
            check=False,
        )

    def decision(self, tool: str, tool_input: dict) -> str:
        result = self.run_guard(tool, tool_input)
        self.assertEqual(result.returncode, 0, result.stderr)
        if not result.stdout.strip():
            return "allow"
        return json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"]

    def test_direct_prompt_edit_is_denied(self):
        path = self.project / "plan/prompt.md"
        result = self.run_guard("Edit", {"file_path": str(path)})
        payload = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(payload["permissionDecision"], "deny")
        self.assertNotIn("解除该保护", payload["permissionDecisionReason"])

    def test_recursive_project_root_variants_are_denied(self):
        for command in (f"rm -rf {self.project}", "rm -rf ./", "rm -rf ."):
            with self.subTest(command=command):
                self.assertEqual(self.decision("Bash", {"command": command}), "deny")

    def test_document_directory_removal_is_denied(self):
        self.assertEqual(self.decision("Bash", {"command": "rm -rf plan"}), "deny")

    def test_git_restore_of_document_is_denied(self):
        self.assertEqual(
            self.decision("Bash", {"command": "git restore plan/index.md"}),
            "deny",
        )

    def test_explicit_python_document_overwrite_is_denied(self):
        command = "python3 -c \"from pathlib import Path; Path('plan/index.md').write_text('')\""
        self.assertEqual(self.decision("Bash", {"command": command}), "deny")

    def test_redirection_to_project_document_is_denied(self):
        self.assertEqual(
            self.decision("Bash", {"command": "printf x > plan/index.md"}),
            "deny",
        )

    def test_outside_same_name_files_are_allowed(self):
        target = self.outside / "index.md"
        for command in (f"printf x > {target}", f"rm {target}"):
            with self.subTest(command=command):
                self.assertEqual(self.decision("Bash", {"command": command}), "allow")

    def test_repository_wide_git_destructive_commands_are_denied_only_inside_project(self):
        for command in ("git reset --hard", "git clean -fd"):
            with self.subTest(command=command, location="inside"):
                self.assertEqual(self.decision("Bash", {"command": command}), "deny")
            with self.subTest(command=command, location="outside"):
                external = f"cd {self.outside} && {command}"
                self.assertEqual(self.decision("Bash", {"command": external}), "allow")

    def test_git_clean_dry_run_is_allowed(self):
        for command in ("git clean -n", "git clean --dry-run -d"):
            with self.subTest(command=command):
                self.assertEqual(self.decision("Bash", {"command": command}), "allow")

    def test_copy_only_denies_writes_to_protected_documents(self):
        overwrite = f"cp {self.outside}/source.md plan/index.md"
        self.assertEqual(self.decision("Bash", {"command": overwrite}), "deny")
        snapshot = f"cp plan/index.md {self.outside}/snapshot.md"
        self.assertEqual(self.decision("Bash", {"command": snapshot}), "allow")

    def test_cd_changes_path_resolution_for_writes(self):
        for command in ("cd plan && rm index.md", "cd plan && printf x > index.md"):
            with self.subTest(command=command):
                self.assertEqual(self.decision("Bash", {"command": command}), "deny")
        external = f"cd {self.outside} && rm plan/index.md"
        self.assertEqual(self.decision("Bash", {"command": external}), "allow")

    def test_readonly_redirection_ignores_input_document_paths(self):
        commands = (
            f"git diff -- plan/index.md > {self.outside}/diff.patch",
            "python3 .claude/hooks/check_docs.py --json --scope plan "
            f"> {self.outside}/audit.json",
        )
        for command in commands:
            with self.subTest(command=command):
                self.assertEqual(self.decision("Bash", {"command": command}), "allow")

    def test_generic_folder_names_outside_document_roots_are_not_protected(self):
        target = self.project / ".claude/skills/research/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_text("x", encoding="utf-8")
        self.assertEqual(self.decision("Bash", {"command": "rm .claude/skills/research/SKILL.md"}), "allow")
        self.assertEqual(self.decision("Edit", {"file_path": str(target)}), "allow")

    def test_malformed_json_is_logged(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input="{bad json",
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Invalid hook JSON", result.stderr)


if __name__ == "__main__":
    unittest.main()
