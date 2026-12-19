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

RAW = "https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/"
SKILL = "# Skill\n\nFetch %sv0.2.0/SKILLS.md (the pinned copy).\nKeep 10.2.0 and 0.2.01.\n" % RAW


class Repo(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="pin-"))
        self.addCleanup(subprocess.run, ["rm", "-rf", str(self.dir)])
        self.git("init", "-q")
        self.write({"SKILLS.md": SKILL, "skills/pqc-start/SKILL.md": SKILL, "skills/pqc-vendors/SKILL.md": "vendors\n",
                    "llms.txt": RAW + "v0.2.0/llms.txt\n"})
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


STILL = "an old release pin is still here"


def edits(problems):
    """The problems that are edits, leaving out pins not yet moved elsewhere in the tree."""
    return [(path, why) for path, why in problems if why != STILL]


class Pins(Repo):
    def test_a_pin_only_change_passes(self):
        self.write({"SKILLS.md": self.pin(SKILL), "skills/pqc-start/SKILL.md": self.pin(SKILL), "llms.txt": RAW + "v0.3.0/llms.txt\n"})
        self.assertEqual(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")), [])

    def test_any_other_edit_fails_and_names_the_line(self):
        self.write({"SKILLS.md": self.pin(SKILL).replace("Keep", "Drop")})
        (path, why), = edits(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")))
        self.assertEqual(path, "SKILLS.md")
        self.assertIn("line 4", why)

    def test_neighbouring_version_strings_are_not_masked(self):
        self.write({"SKILLS.md": SKILL.replace("10.2.0", "10.3.0")})
        self.assertEqual(len(edits(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")))), 1)

    def test_added_or_deleted_files_are_not_pins(self):
        self.write({"new.md": "x\n"})
        (self.dir / "llms.txt").unlink()
        got = dict(edits(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0"))))
        self.assertEqual(got, {"new.md": "added", "llms.txt": "deleted"})

    def test_also_masks_a_named_pair(self):
        self.write({"llms.txt": RAW + "v0.2.0/llms.txt\nDecember 15, 2026\n"})
        old = self.commit()
        self.write({"llms.txt": RAW + "v0.3.0/llms.txt\nJanuary 5, 2027\n"})
        new = self.commit()
        self.assertEqual(len(edits(pincheck.pins(old, new, ("0.2.0", "0.3.0")))), 1)
        self.assertEqual(edits(pincheck.pins(old, new, ("0.2.0", "0.3.0"), [("December 15, 2026", "January 5, 2027")])), [])

    def test_a_pin_moved_backwards_or_stripped_of_its_v_fails(self):
        self.write({"SKILLS.md": SKILL.replace("v0.2.0/", "0.3.0/")})
        self.assertIn("SKILLS.md", dict(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0"))))
        self.write({"SKILLS.md": self.pin(SKILL)})
        mid = self.commit()
        self.write({"SKILLS.md": SKILL})
        self.assertIn("SKILLS.md", dict(pincheck.pins(mid, self.commit(), ("0.2.0", "0.3.0"))))

    def test_comparing_a_commit_to_itself_finds_the_outstanding_pins(self):
        got = dict(pincheck.pins(self.old, self.old, ("0.2.0", "0.3.0")))
        self.assertEqual(sorted(got), ["SKILLS.md:3", "llms.txt:1", "skills/pqc-start/SKILL.md:3"])

    def test_a_pin_left_unmoved_in_one_file_fails(self):
        self.write({"SKILLS.md": self.pin(SKILL), "llms.txt": RAW + "v0.3.0/llms.txt\n"})
        got = pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0"))
        self.assertEqual(got, [("skills/pqc-start/SKILL.md:3", STILL)])

    def test_prose_naming_an_older_release_is_not_an_outstanding_pin(self):
        self.write({"llms.txt": "Release 0.3.0 (January 2027) is current. Release 0.2.0 was a preview.\n",
                    "demo-plugin/plugin.json": '{"version": "0.2.0"}\n'})
        self.assertEqual(pincheck.outstanding(self.commit(), "0.2.0"),
                         ["SKILLS.md:3", "demo-plugin/plugin.json:1", "skills/pqc-start/SKILL.md:3"])

    def test_release_lines_and_checker_constants_left_behind_fail(self):
        self.write({"skills/README.md": "**Release 0.2.0** (a preview)\nThe first was Release 0.1.0.\n",
                    "skills/check_skills.py": 'RELEASE_LINE = "Release 0.2.0 (December 2026)"\nPIN_REF = "v0.2.0"\n'
                                              'LEGACY_PIN_REF = "v0.1.0"\n',
                    "SKILLS.md": SKILL + "Release 0.2.0 (December 2026)\n"})
        got = pincheck.outstanding(self.commit(), "0.2.0")
        for where in ("skills/README.md:1", "skills/check_skills.py:1", "skills/check_skills.py:2", "SKILLS.md:5"):
            self.assertIn(where, got)
        self.assertEqual(pincheck.outstanding("HEAD", "0.1.0"), [])  # history and the legacy constant stay

    def test_the_pinned_release_statement_is_a_pin_and_the_file_format_is_not(self):
        line = ("The resource links are pinned to release 0.2.0; newer releases may exist. Working files start "
                "with `Format: 0.2.0` (CSV: a `format_version` column).\n")
        self.write({"SKILLS.md": SKILL + line, "skills/pqc-start/SKILL.md": SKILL + line})
        base = self.commit()
        self.assertIn("SKILLS.md:5", pincheck.outstanding(base, "0.2.0"))
        # Moving every pin, the release statement included, is pin-only...
        self.write({"SKILLS.md": self.pin(SKILL + line), "skills/pqc-start/SKILL.md": self.pin(SKILL + line),
                    "llms.txt": RAW + "v0.3.0/llms.txt\n"})
        self.assertEqual(pincheck.pins(base, self.commit(), ("0.2.0", "0.3.0")), [])
        # ...but changing the working-file format users are told to write is not.
        moved = self.pin(SKILL + line).replace("Format: 0.2.0", "Format: 0.3.0")
        self.write({"SKILLS.md": moved, "skills/pqc-start/SKILL.md": moved})
        self.assertIn("SKILLS.md", [p.split(":")[0] for p, _ in edits(pincheck.pins(base, self.commit(),
                                                                                    ("0.2.0", "0.3.0")))])

    def test_format_versions_in_prose_and_csv_are_not_pins(self):
        text = SKILL + "The header row has `format_version` `0.2.0`.\nformat_version,id\n0.2.0,C1\n"
        self.write({"SKILLS.md": text})
        base = self.commit()
        for changed in ("`format_version` `0.3.0`", "0.3.0,C1"):
            moved = self.pin(text).replace({"`format_version` `0.3.0`": "`format_version` `0.2.0`",
                                            "0.3.0,C1": "0.2.0,C1"}[changed], changed)
            self.write({"SKILLS.md": moved, "skills/pqc-start/SKILL.md": self.pin(SKILL),
                        "llms.txt": RAW + "v0.3.0/llms.txt\n"})
            self.assertEqual([p.split(":")[0] for p, _ in pincheck.pins(base, self.commit(), ("0.2.0", "0.3.0"))],
                             ["SKILLS.md"], changed)

    def test_a_claim_about_a_release_inside_a_pin_layout_is_not_a_pin(self):
        text = "As of release 0.2.0 the plugin has not been tested in Claude Code.\n"
        self.write({"demo-plugin/README.md": text})
        base = self.commit()
        self.write({"demo-plugin/README.md": text.replace("0.2.0", "0.3.0")})
        self.assertEqual(edits(pincheck.pins(base, self.commit(), ("0.2.0", "0.3.0"))),
                         [("demo-plugin/README.md", "differs beyond moving release pins at line 1")])

    def test_a_release_named_outside_the_pin_layouts_is_history(self):
        text = "Release 0.2.0 shipped as a preview on December 15, 2026, from the final pass.\n"
        self.write({"docs/testing.md": text})
        base = self.commit()
        self.write({"docs/testing.md": text.replace("0.2.0", "0.3.0")})
        self.assertEqual(edits(pincheck.pins(base, self.commit(), ("0.2.0", "0.3.0"))),
                         [("docs/testing.md", "differs beyond moving release pins at line 1")])

    def test_a_mode_change_or_a_binary_file_fails(self):
        (self.dir / "llms.txt").chmod(0o755)
        self.assertEqual(dict(pincheck.pins(self.old, self.commit(), ("0.2.0", "0.3.0")))["llms.txt"],
                         "mode changed from 100644 to 100755")
        (self.dir / "llms.txt").chmod(0o644)
        self.write({"blob.bin": "v0.2.0\0x"})
        base = self.commit()
        self.write({"blob.bin": "v0.3.0\0x"})
        self.assertEqual(dict(pincheck.pins(base, self.commit(), ("0.2.0", "0.3.0")))["blob.bin"],
                         "binary file changed")

    def test_the_release_hash_is_the_harness_skill_hash(self):
        h = hashlib.sha256()
        for p in ("SKILLS.md", "skills/pqc-start/SKILL.md", "skills/pqc-vendors/SKILL.md"):
            h.update((self.dir / p).read_bytes())
        self.assertEqual(pincheck.release_hash(self.old), h.hexdigest()[:16])

    def test_the_cli_exit_codes(self):
        self.write({"SKILLS.md": self.pin(SKILL), "skills/pqc-start/SKILL.md": self.pin(SKILL),
                    "llms.txt": RAW + "v0.3.0/llms.txt\n"})
        new = self.commit()
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(pincheck.main(["pins", self.old, new, "--from", "0.2.0", "--to", "v0.3.0"]), 0)
        self.assertIn("pin-only: yes", out.getvalue())
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(pincheck.main(["pins", self.old, new, "--from", "0.2.0", "--to", "0.2.0"]), 2)


class LateEntryFix(Repo):
    def test_moving_the_pins_is_not_an_entry_text_fix(self):
        import keep
        self.write({"SKILLS.md": self.pin(SKILL), "skills/pqc-start/SKILL.md": self.pin(SKILL)})
        pinned = self.commit()
        with mock.patch.object(keep.harness, "ROOT", self.dir), \
                mock.patch.object(keep.harness, "ENTRY_SKILLS", {"entry": self.dir / "SKILLS.md"}):
            self.assertFalse(keep.entry_text_changed(self.old, pinned, "0.3.0"))
            self.assertTrue(keep.entry_text_changed(self.old, pinned))           # without a release: any change
            self.write({"SKILLS.md": self.pin(SKILL) + "A late fix.\n"})
            self.assertTrue(keep.entry_text_changed(self.old, self.commit(), "0.3.0"))

    def test_a_release_line_date_change_is_not_an_entry_text_fix(self):
        import keep
        self.write({"SKILLS.md": "Release 0.2.0 (December 2026)\n\n" + SKILL})
        old = self.commit()
        self.write({"SKILLS.md": "Release 0.3.0 (January 2027)\n\n" + SKILL})
        new = self.commit()
        with mock.patch.object(keep.harness, "ROOT", self.dir), \
                mock.patch.object(keep.harness, "ENTRY_SKILLS", {"entry": self.dir / "SKILLS.md"}):
            self.assertFalse(keep.entry_text_changed(old, new, "0.3.0"))

    def test_look_4_needs_the_release_the_candidate_declares(self):
        import keep
        self.write({"SKILLS.md": "Release 0.3.0\n\n" + SKILL})
        ref = self.commit()
        keep.check_release("0.3.0", ref)
        for bad in (None, "", "0.3", "0.4.0"):
            with self.assertRaises(keep.KeepError):
                keep.check_release(bad, ref)


class Entry(Repo):
    def test_a_task_skill_fix_leaves_entry_inputs_identical(self):
        self.write({"skills/pqc-vendors/SKILL.md": "vendors, fixed\n"})
        self.assertEqual(pincheck.entry_inputs(self.old, self.commit()), [])

    def test_a_change_to_what_builds_the_prompt_is_seen(self):
        self.write({"evaluation/clients.py": "MODEL = 'a'\n", "evaluation/cases/dev/D1.md": "q\n"})
        base = self.commit()
        self.write({"evaluation/clients.py": "MODEL = 'b'\n", "evaluation/cases/dev/D1.md": "q2\n"})
        self.assertEqual(pincheck.entry_inputs(base, self.commit()),
                         ["evaluation/cases/dev/D1.md", "evaluation/clients.py"])

    def test_a_change_to_how_the_runner_builds_or_routes_turns_is_seen(self):
        self.write({"evaluation/run.py": "A = 1\n", "evaluation/grade.py": "B = 1\n"})
        base = self.commit()
        self.write({"evaluation/run.py": "A = 2\n", "evaluation/grade.py": "B = 2\n"})
        self.assertEqual(pincheck.entry_inputs(base, self.commit()), ["evaluation/grade.py", "evaluation/run.py"])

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
