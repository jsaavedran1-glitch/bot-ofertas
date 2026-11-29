from pathlib import Path
import unittest


class WorkflowTests(unittest.TestCase):
    def test_workflow_is_safe_by_default(self):
        text = Path(".github/workflows/bot.yml").read_text(encoding="utf-8")
        self.assertIn("contents: read", text)
        self.assertIn("concurrency:", text)
        self.assertIn("timeout-minutes:", text)
        self.assertNotIn("actions/cache@", text)
        self.assertIn('POST_MODE: "review"', text)
        self.assertNotIn("FB_APP_SECRET", text)

    def test_tests_run_on_every_push_and_never_block_publishing(self):
        bot = Path(".github/workflows/bot.yml").read_text(encoding="utf-8")
        tests = Path(".github/workflows/pruebas.yml").read_text(encoding="utf-8")
        self.assertNotIn("run: python -m unittest", bot)   # a failing test no longer stops the posts (27/11)
        self.assertIn("  push:", tests)
        self.assertIn("python -m unittest discover -s tests", tests)
        self.assertIn("contents: read", tests)
        self.assertNotIn("secrets.", tests)                 # tests never need the page token or the database

    def test_permissions_mode_is_wired(self):
        text = Path(".github/workflows/bot.yml").read_text(encoding="utf-8")
        self.assertIn("          - permisos\n", text)
        self.assertIn("permisos)  python main.py permisos ;;", text)
