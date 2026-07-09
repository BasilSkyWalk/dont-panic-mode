import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "dont_panic.py"
WORDS = json.loads((REPO_ROOT / "words.json").read_text(encoding="utf-8"))


def run(args, settings_path):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--settings", str(settings_path)],
        capture_output=True,
        text=True,
    )


class DontPanicTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.settings = Path(self.tmp.name) / "settings.json"

    def read_settings(self):
        return json.loads(self.settings.read_text(encoding="utf-8"))

    def test_on_creates_settings_file_when_missing(self):
        result = run(["on"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.read_settings()
        self.assertEqual(data["spinnerVerbs"], {"mode": "replace", "verbs": WORDS})

    def test_on_preserves_other_settings_and_backs_up(self):
        self.settings.write_text(json.dumps({"theme": "dark", "model": "opus"}))
        result = run(["on"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.read_settings()
        self.assertEqual(data["theme"], "dark")
        self.assertEqual(data["model"], "opus")
        self.assertIn("spinnerVerbs", data)
        backup = self.settings.with_name("settings.json.bak")
        self.assertTrue(backup.exists())
        self.assertEqual(json.loads(backup.read_text()), {"theme": "dark", "model": "opus"})

    def test_on_append_mode(self):
        result = run(["on", "append"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.read_settings()["spinnerVerbs"]["mode"], "append")

    def test_off_removes_only_spinner_verbs(self):
        run(["on"], self.settings)
        self.settings.write_text(
            json.dumps({"theme": "dark", "spinnerVerbs": {"mode": "replace", "verbs": ["X"]}})
        )
        result = run(["off"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.read_settings()
        self.assertNotIn("spinnerVerbs", data)
        self.assertEqual(data["theme"], "dark")

    def test_off_when_not_on_is_a_noop(self):
        self.settings.write_text(json.dumps({"theme": "dark"}))
        result = run(["off"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Nothing to do", result.stdout)
        self.assertEqual(self.read_settings(), {"theme": "dark"})

    def test_round_trip_on_append_off(self):
        self.settings.write_text(json.dumps({"theme": "dark"}))
        run(["on"], self.settings)
        run(["on", "append"], self.settings)
        run(["off"], self.settings)
        self.assertEqual(self.read_settings(), {"theme": "dark"})

    def test_malformed_settings_aborts_without_changes(self):
        self.settings.write_text("{not json")
        result = run(["on"], self.settings)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not valid JSON", result.stderr)
        self.assertEqual(self.settings.read_text(), "{not json")

    def test_respects_claude_config_dir_env(self):
        env = {**os.environ, "CLAUDE_CONFIG_DIR": self.tmp.name}
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "on"],
            capture_output=True,
            text=True,
            env=env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("spinnerVerbs", self.read_settings())

    def test_empty_settings_file_is_treated_as_empty_object(self):
        self.settings.write_text("")
        result = run(["on"], self.settings)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("spinnerVerbs", self.read_settings())


class WordListTests(unittest.TestCase):
    def test_word_list_passes_validation(self):
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "validate_words.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
