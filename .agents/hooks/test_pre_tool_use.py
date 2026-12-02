#!/usr/bin/env python3
"""Testes unitários para o hook PreToolUse de autonomia segura WETH."""

import importlib.util
import pathlib
import unittest

HOOK_PATH = pathlib.Path(__file__).resolve().parent / "pre_tool_use.py"
SPEC = importlib.util.spec_from_file_location("pre_tool_use", HOOK_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
evaluate_command = MODULE.evaluate_command


class TestPreToolUse(unittest.TestCase):
    def test_allows_safe_inspection_and_tests(self) -> None:
        safe_cmds = [
            "ls -la",
            "rg -n 'Gate' docs/",
            "python3 -m unittest discover -s tests -q",
            "pytest -q",
            "git status && git diff --stat",
            "git -C .worktrees/worker-a status -s",
            "git worktree add .worktrees/worker-a -b feat/worker-a",
            "git merge --no-ff feat/worker-a",
            "git worktree remove .worktrees/worker-a",
            "agy --agent orchestrator -p 'Reply only: OK' --output-format json",
        ]
        for cmd in safe_cmds:
            with self.subTest(cmd=cmd):
                res = evaluate_command(cmd)
                self.assertEqual(res["decision"], "allow")
                self.assertEqual(res["permissionOverrides"], [f"command({cmd})"])

    def test_asks_for_gates_and_risky_commands(self) -> None:
        risky_cmds = [
            "git push origin main",
            "git reset --hard HEAD~1",
            "git worktree remove --force .worktrees/worker-a",
            "git worktree remove -f .worktrees/worker-a",
            "rm -rf .worktrees/worker-a",
            "sudo apt update",
            "pip install requests",
            "curl -X POST https://example.com",
            "git status && rm foo.txt",
            "echo $(whoami)",
            "git merge feat/worker-a",
        ]
        for cmd in risky_cmds:
            with self.subTest(cmd=cmd):
                res = evaluate_command(cmd)
                self.assertEqual(res["decision"], "ask")

    def test_denies_forbidden_commands(self) -> None:
        denied_cmds = [
            "agy --dangerously-skip-permissions",
            "rm -rf /",
        ]
        for cmd in denied_cmds:
            with self.subTest(cmd=cmd):
                res = evaluate_command(cmd)
                self.assertEqual(res["decision"], "deny")


if __name__ == "__main__":
    unittest.main()

