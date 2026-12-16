"""Offline tests for the pin-only and entry-arm checks (0.3.0 plan, Parts C and D). Standard library only."""

import contextlib
import hashlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402
import pincheck  # noqa: E402

SKILL = "# Skill\n\nFetch https://raw.githubusercontent.com/o/r/v0.2.0/SKILLS.md (release 0.2.0).\nKeep 10.2.0 and 0.2.01.\n"


class Repo(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="pin-"))
        self.addCleanup(subprocess.run, ["rm", "-rf", str(self.dir)])
        self.git("init", "-q")
        self.write({"SKILLS.md": SKILL, "skills/pqc-start/SKILL.md": SKILL, "skills/pqc-vendors/SKILL.md": "vendors\n",
                    "llms.txt": "v0.2.0\n"})
        self.old = self.commit()
        patch = mock.patch.object(pincheck, "ROOT", self.dir)
        patch.start()
        self.addCleanup(patch.stop)

    def git(self, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=self.dir,
                              check=True, capture_output=True).stdout.decode().strip()

    def write(self, files):
        for name, text in files.items():
            (self.dir / name).parent.mkdir(parents=True, exist_ok=True)
            (self.dir / name).write_text(text)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "c", "--allow-empty")
        return self.git("rev-parse", "HEAD")

    def pin(self, text):
        return text.replace("v0.2.0", "v0.3.0").replace("release 0.2.0", "release 0.3.0")


class Pins(Repo):
    def test_a_pin_only_change_passes(self):
        self.write({"SKILLS.md": self.pin(SKILL), "llms.txt": "v0.3.0\n"})
        self.assertEqual(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")), [])

    def test_any_other_edit_fails_and_names_the_line(self):
        self.write({"SKILLS.md": self.pin(SKILL).replace("Keep", "Drop")})
        (path, why), = pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0"))
        self.assertEqual(path, "SKILLS.md")
        self.assertIn("line 4", why)

    def test_neighbouring_version_strings_are_not_masked(self):
        self.write({"SKILLS.md": SKILL.replace("10.2.0", "10.3.0")})
        self.assertEqual(len(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0"))), 1)

    def test_added_or_deleted_files_are_not_pins(self):
        self.write({"new.md": "x\n"})
        (self.dir / "llms.txt").unlink()
        got = dict(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")))
        self.assertEqual(got, {"new.md": "added", "llms.txt": "deleted"})

    def test_also_masks_a_named_pair(self):
        self.write({"llms.txt": "v0.2.0\nDecember 15, 2026\n"})
        old = self.commit()
        self.write({"llms.txt": "v0.3.0\nJanuary 5, 2027\n"})
        new = self.commit()
        self.assertEqual(len(pincheck.pins(old, new, ("0.2.0", "0.3.0"))), 1)
        self.assertEqual(pincheck.pins(old, new, ("0.2.0", "0.3.0"), [("December 15, 2026", "January 5, 2027")]), [])

    def test_the_release_hash_is_the_harness_skill_hash(self):
        h = hashlib.sha256()
        for p in ("SKILLS.md", "skills/pqc-start/SKILL.md", "skills/pqc-vendors/SKILL.md"):
            h.update((self.dir / p).read_bytes())
        self.assertEqual(pincheck.release_hash(self.old), h.hexdigest()[:16])

    def test_the_cli_exit_codes(self):
        self.write({"SKILLS.md": self.pin(SKILL)})
        new = self.commit()
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(pincheck.main(["pins", self.old, new, "--from", "0.2.0", "--to", "v0.3.0"]), 0)
        self.assertIn("pin-only: yes", out.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(pincheck.main(["pins", self.old, new, "--from", "0.2.0", "--to", "0.2.0"]), 2)


class Entry(Repo):
    def test_a_task_skill_fix_leaves_entry_inputs_identical(self):
        self.write({"skills/pqc-vendors/SKILL.md": "vendors, fixed\n"})
        self.assertEqual(pincheck.entry_inputs(self.old, self.commit()), [])

    def test_an_entry_text_fix_is_seen(self):
        self.write({"skills/pqc-start/SKILL.md": SKILL + "more\n"})
        self.assertEqual(pincheck.entry_inputs(self.old, self.commit()), ["skills/pqc-start/SKILL.md"])


class RealRepo(unittest.TestCase):
    def test_release_hash_matches_the_working_tree_when_the_skills_are_committed(self):
        dirty = subprocess.run(["git", "status", "--porcelain", "--", "SKILLS.md", "skills"], cwd=harness.ROOT,
                               capture_output=True, text=True).stdout.strip()
        if dirty:
            self.skipTest("skill files have uncommitted changes")
        self.assertEqual(pincheck.release_hash("HEAD"), harness.skill_hash())


if __name__ == "__main__":
    unittest.main()
