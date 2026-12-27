"""The script finds the six stories that stand in the made-up history of make_repo.py, and nothing of anybody else.

    python3 -m unittest discover -s tests"""
import ast
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))
import make_repo  # noqa: E402

SCRIPT = ROOT / "skills/tell-me-about-a-time/scripts/find_work.py"


def run(*args, cwd=None):
    r = subprocess.run([sys.executable, str(SCRIPT), "--since", "2025-01-01", *map(str, args)], capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout, r.stderr


class Finds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.folder = Path(cls.tmp.name)
        cls.repo = make_repo.build(cls.folder / "code/parcel-tracker")
        cls.path = cls.repo.path
        code, out, err = run(cls.path, "--json")
        assert code == 0 and not err, err
        cls.data = json.loads(out)
        cls.work = cls.data["work"]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def piece(self, words):
        hits = [w for w in self.work if words in w["title"] or any(words in s["text"] for s in w["says"] + w["numbers"])]
        self.assertEqual(len(hits), 1, f"{words}: {[w['title'] for w in self.work]}")
        return hits[0]

    def test_the_mistake_its_revert_and_the_better_try_are_one_story(self):
        w = self.piece("Cache the tracking page")
        self.assertEqual((w["fits"][0], w["commits"], w["days"]), ("mistake", 3, 4))
        self.assertIn("users", w["fits"])
        self.assertIn("from 140 to 35 a minute", w["numbers"][0]["text"])

    def test_a_number_that_changed_is_quoted_with_its_commit(self):
        w = self.piece("in one query")
        self.assertEqual(w["fits"][0], "better")
        self.assertIn("2.3 s to 180 ms", w["numbers"][0]["text"])
        self.assertEqual(w["numbers"][0]["sha"], w["read"][0])

    def test_the_decision_the_bug_the_deletion_and_the_deadline(self):
        self.assertEqual(self.piece("Nightly import")["fits"][0], "decision")
        self.assertEqual(self.piece("California")["fits"][0], "bug")
        gone = self.piece("CSV importer")
        self.assertEqual(gone["fits"][0], "simpler")
        self.assertGreater(gone["removed"], 1400)
        burst = self.piece("Holiday carriers, postnord: client")
        self.assertEqual((burst["fits"][0], burst["commits"], burst["days"]), ("pressure", 10, 2))

    def test_nothing_of_others_and_no_noise(self):
        text = json.dumps(self.work)
        for words in ("login page", "Bump requests", "Fix typo", "Release 1.9.0", "Status page, carrier client"):
            self.assertNotIn(words, text)
        self.assertEqual((self.data["commits"], self.data["ai_commits"]), (22, 1))

    def test_an_unknown_person_gets_the_names_to_choose_from(self):
        self.repo.git("config", "user.email", "somebody@example.org")
        self.repo.git("config", "user.name", "Somebody Else")
        try:
            code, out, _ = run(self.path)
            self.assertEqual(code, 3)
            self.assertIn("Which of these is you?", out)
            self.assertIn("Maya Example <maya@example.com>", out)
            code, out, _ = run(self.path, "--author", "sam@")
            self.assertEqual(code, 0)
            self.assertIn("login page", out)
            self.assertNotIn("Cache the tracking page", out)
        finally:
            self.repo.git("config", "user.email", make_repo.MAYA[1])
            self.repo.git("config", "user.name", make_repo.MAYA[0])

    def test_a_folder_with_repos_a_folder_without_and_a_subfolder(self):
        self.assertIn("in 1 repo", run(self.folder)[1])
        self.assertIn("Cache the tracking page", run(cwd=self.path / "app")[1])
        with tempfile.TemporaryDirectory() as empty:
            code, out, _ = run(empty)
            self.assertEqual(code, 2)
            self.assertIn("NO REPO", out)

    def test_a_shallow_clone_says_what_is_missing(self):
        copy = self.folder / "short"
        subprocess.run(["git", "clone", "-q", "--depth", "3", f"file://{self.path}", str(copy)], check=True, capture_output=True)
        self.assertIn("shallow clone", run(copy, "--author", "maya@")[1])

    def test_the_commits_that_the_readme_shows_are_the_ones_of_this_repo(self):
        real = self.repo.git("log", "--format=%h", "--abbrev=7").split()
        shown = set(re.findall(r"`([0-9a-f]{7})`", (ROOT / "README.md").read_text()))
        self.assertGreater(len(shown), 2)
        self.assertLessEqual(shown, set(real))

    def test_it_changes_nothing(self):
        before = self.repo.git("rev-parse", "HEAD") + self.repo.git("status", "--porcelain")
        run(self.path)
        self.assertEqual(before, self.repo.git("rev-parse", "HEAD") + self.repo.git("status", "--porcelain"))
        used = {n.name for x in ast.walk(ast.parse(SCRIPT.read_text())) if isinstance(x, ast.Import) for n in x.names}
        self.assertEqual(used, {"argparse", "collections", "datetime", "json", "math", "os", "re", "subprocess", "sys"}, "nothing that could write a file or call a server")
        asked = set(re.findall(r'git\(\w+, "([\w-]+)"', SCRIPT.read_text()))
        self.assertEqual(asked, {"rev-parse", "shortlog", "config", "log"}, "git is only asked, never told")


if __name__ == "__main__":
    unittest.main()
