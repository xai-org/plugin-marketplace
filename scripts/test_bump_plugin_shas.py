import contextlib
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch


SPEC = importlib.util.spec_from_file_location(
    "bump_plugin_shas", Path(__file__).with_name("bump-plugin-shas.py")
)
bump = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bump)


class WorktreePreflightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "--quiet", "--initial-branch=main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "commit.gpgsign", "false")
        self.tracked = self.repo / "tracked.txt"
        self.tracked.write_text("committed\n", encoding="utf-8")
        self.git("add", "tracked.txt")
        self.git("commit", "--quiet", "-m", "Initial commit")
        origin = self.root / "origin.git"
        self.git("clone", "--quiet", "--bare", str(self.repo), str(origin))
        self.git("remote", "add", "origin", str(origin))
        self.base = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.repo, check=True, capture_output=True, text=True
        ).stdout.strip()

    def run_main(self, discover):
        argv = [
            "bump-plugin-shas.py", "--day", "2026-01-01",
            "--base-branch", "main", "--github-output", "",
        ]
        with (
            patch.object(bump, "REPO_ROOT", self.repo),
            patch.object(bump, "discover_candidates", discover),
            patch.object(sys, "argv", argv),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            return bump.main()

    def assert_dirty_preserved(self):
        status = self.git("status", "--porcelain")
        discover = Mock(return_value=([], []))
        with self.assertRaisesRegex(RuntimeError, "working tree is dirty"):
            self.run_main(discover)
        discover.assert_not_called()
        self.assertEqual(self.git("status", "--porcelain"), status)
        self.assertEqual(self.git("symbolic-ref", "--short", "HEAD"), "main")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.base)

    def test_preserves_unstaged_changes(self):
        self.tracked.write_text("unstaged edit\n", encoding="utf-8")
        self.assert_dirty_preserved()
        self.assertEqual(self.tracked.read_text(encoding="utf-8"), "unstaged edit\n")

    def test_preserves_staged_changes(self):
        self.tracked.write_text("staged edit\n", encoding="utf-8")
        self.git("add", "tracked.txt")
        self.assert_dirty_preserved()
        self.assertEqual(self.git("show", ":tracked.txt"), "staged edit")
        self.assertEqual(self.tracked.read_text(encoding="utf-8"), "staged edit\n")

    def test_preserves_untracked_files(self):
        untracked = self.repo / "notes" / "draft.txt"
        untracked.parent.mkdir()
        untracked.write_text("keep this draft\n", encoding="utf-8")
        self.assert_dirty_preserved()
        self.assertEqual(untracked.read_text(encoding="utf-8"), "keep this draft\n")

    def test_clean_worktree_discovers_from_origin_base(self):
        self.git("checkout", "--quiet", "-b", "feature")
        self.tracked.write_text("feature commit\n", encoding="utf-8")
        self.git("add", "tracked.txt")
        self.git("commit", "--quiet", "-m", "Feature commit")

        def discover(**kwargs):
            self.assertEqual(self.git("rev-parse", "HEAD"), self.base)
            self.assertEqual(self.git("status", "--porcelain"), "")
            self.assertEqual(self.tracked.read_text(encoding="utf-8"), "committed\n")
            return [], []

        mock_discover = Mock(side_effect=discover)
        self.assertEqual(self.run_main(mock_discover), 0)
        mock_discover.assert_called_once()


if __name__ == "__main__":
    unittest.main()
