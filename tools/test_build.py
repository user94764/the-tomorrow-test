"""Exercise both the finished prompts and failure paths using disposable copies."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


PROJECT = Path(__file__).resolve().parents[1]


class BuildTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for directory in ("skills", "examples", "evals"):
            shutil.copytree(PROJECT / directory, self.root / directory)
        for name in ("README.md", "CONTRIBUTING.md", "LICENSE", "learning.md", "psyc-learning.md",
                     "tools/build.py"):
            destination = self.root / name
            destination.parent.mkdir(exist_ok=True)
            shutil.copyfile(PROJECT / name, destination)

    def run_build(self, check=True, success=True):
        command = [sys.executable, str(self.root / "tools/build.py")]
        if check:
            command.append("--check")
        result = subprocess.run(command, capture_output=True, text=True, cwd=self.root.parent)
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stderr

    def edit(self, name, old, new):
        path = self.root / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_clean_and_portable(self):
        self.run_build()
        general, psyc = [(self.root / file).read_text(encoding="utf-8")
                         for file in ("learning.md", "psyc-learning.md")]
        self.assertIn(general.partition("\n")[2].strip(), psyc)
        for text in (general, psyc):
            self.assertTrue(text.startswith("# "))
            self.assertNotIn("<!--", text)
            self.assertNotIn("references/", text)
            self.assertNotIn("description: ", text)

    def test_fresh_generation(self):
        for file in ("learning.md", "psyc-learning.md"):
            (self.root / file).unlink()
        self.run_build(check=False)
        for file in ("learning.md", "psyc-learning.md"):
            self.assertEqual((PROJECT / file).read_bytes(), (self.root / file).read_bytes())
        self.run_build()

    def test_drift_is_detected_without_writing(self):
        path = self.root / "learning.md"
        path.write_text("Changed manually\n", encoding="utf-8")
        self.assertIn("learning.md", self.run_build(success=False))
        self.assertEqual(path.read_text(encoding="utf-8"), "Changed manually\n")

    def test_shared_update_preserves_specialization(self):
        self.edit("skills/general-learning/SKILL.md", "<!-- core:start -->",
                  "<!-- core:start -->\nCore test instruction.")
        self.edit("skills/psyc-learning/SKILL.md", "<!-- core:end -->",
                  "<!-- core:end -->\nUnique psychology instruction.")
        self.assertIn("psyc-learning/SKILL.md", self.run_build(success=False))
        self.run_build(check=False)
        self.run_build()
        for file in ("learning.md", "psyc-learning.md", "skills/psyc-learning/SKILL.md"):
            text = (self.root / file).read_text(encoding="utf-8")
            self.assertEqual(text.count("Core test instruction."), 1)
            self.assertEqual("Unique psychology instruction." in text, file != "learning.md")

    def test_duplicate_markers_fail(self):
        self.edit("skills/psyc-learning/SKILL.md", "<!-- core:end -->", "<!-- core:end -->" * 2)
        self.assertIn("markers", self.run_build(success=False))

    def test_wrong_name_fails(self):
        self.edit("skills/general-learning/SKILL.md", "name: general-learning", "name: something-else")
        self.assertIn("frontmatter", self.run_build(success=False))

    def test_missing_reference_fails(self):
        (self.root / "skills/psyc-learning/references/paper-critique-rubric.md").unlink()
        self.assertIn("paper-critique-rubric.md", self.run_build(success=False))

    def test_broken_link_fails(self):
        self.edit("README.md", "](learning.md)", "](missing.md)")
        self.assertIn("missing.md", self.run_build(success=False))


if __name__ == "__main__":
    unittest.main()
