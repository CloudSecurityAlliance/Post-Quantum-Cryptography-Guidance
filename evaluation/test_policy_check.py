"""Every evaluation case has a current usage-policy check (issue #171).

A new or edited case changes its hash, so this test fails until someone checks the case against the
policies listed in cases/policy-check.json and records the new hash there. A case that isn't a pass never
runs: retire or rewrite it instead (evaluation/README.md#no-refusal-tests).
"""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import harness  # noqa: E402

RECORD = HERE / "cases" / "policy-check.json"


def current_cases():
    """{"set/ID": (set, ID)} for every case file outside retired/."""
    out = {}
    for p in sorted((HERE / "cases").glob("*/*.input.json")):
        cid = p.name.split(".")[0]
        if p.parent.name == "retired" or cid in harness.RETIRED_CASES:    # one rule: either way it is never sent
            continue
        out["%s/%s" % (p.parent.name, cid)] = (p.parent.name, cid)
    return out


def json_strings(value):
    """Every string inside a parsed JSON value."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from json_strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from json_strings(v)


class PolicyCheckTests(unittest.TestCase):

    def setUp(self):
        self.record = json.loads(RECORD.read_text(encoding="utf-8"))

    def test_the_record_names_its_policies_and_date(self):
        self.assertRegex(self.record["checked"], r"^\d{4}-\d{2}-\d{2}$")
        for name in ("anthropic", "openai", "google"):
            self.assertIn("url", self.record["policies"][name])
            self.assertRegex(self.record["policies"][name]["effective"], r"^\d{4}-\d{2}-\d{2}$")

    def test_every_case_is_checked_at_its_current_hash(self):
        cases, entries = current_cases(), self.record["cases"]
        self.assertEqual(sorted(cases), sorted(entries),
                         "a case was added or removed: check it against the policies and update policy-check.json")
        stale = [k for k, (s, cid) in cases.items() if entries[k]["hash"] != harness.case_hash(s, cid)]
        self.assertEqual(stale, [], "these cases changed since their policy check; recheck them and record the new hash")

    def test_no_check_predates_a_policy_it_must_meet(self):
        """Updating a policy's effective date, or an announced update's date arriving, forces a recheck."""
        due = harness.policy_due(self.record)
        stale = [k for k, v in list(self.record["cases"].items()) + list(self.record["calibration"].items())
                 if v.get("checked", "") < due]
        self.assertEqual(stale, [], "checked before a listed policy took effect (see #183); recheck them")

    def test_google_s_announced_update_counts_from_its_date(self):
        self.assertEqual(harness.policy_due(self.record, today="2027-01-05"), "2027-01-05")   # see #183

    def test_every_calibration_answer_is_checked_at_its_current_content(self):
        files = {p.name: p for p in (HERE / "calibration").glob("*.json")}
        self.assertEqual(sorted(files), sorted(self.record["calibration"]))
        self.assertEqual([n for n, p in files.items() if harness.calibration_problem(p)], [])

    def test_only_passing_cases_are_kept(self):
        self.assertEqual([k for k, v in self.record["cases"].items() if v["result"] != "pass"], [])

    def test_every_prompt_file_is_checked_at_its_current_content(self):
        """The skill, prompt scripts, templates, grading prompt and examples: sent to a model, or pasted into one."""
        files = self.record["files"]
        # Tracked files only: an untracked editor or Finder file isn't shipped (git is in CI and every checkout).
        tracked = set(subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True,
                                     check=True).stdout.split("\0")) - {""}     # -z: paths unquoted
        current = sorted({p.relative_to(ROOT).as_posix() for g in files["globs"] for p in ROOT.glob(g)
                          if p.is_file()} & tracked)
        self.assertEqual(current, sorted(files["entries"]),
                         "a prompt file was added or removed: check it against the policies and update policy-check.json")
        stale = [f for f in current
                 if files["entries"][f]["sha256"] != hashlib.sha256((ROOT / f).read_bytes()).hexdigest()]
        self.assertEqual(stale, [], "these files changed since their policy check; recheck them and record the new hash")
        self.assertEqual([f for f, v in files["entries"].items() if v["result"] != "pass"], [])
        due = harness.policy_due(self.record)
        self.assertEqual([f for f, v in files["entries"].items() if v.get("checked", "") < due], [])

    def test_everything_the_harness_sends_is_covered(self):
        self.assertEqual(Path(harness.FILES_RECORD).resolve(), RECORD.resolve())
        _, snapshot = harness.read_skills()
        grading = (HERE / "grading-prompt.md").read_bytes().decode("utf-8")     # the bytes the harness sends
        with tempfile.TemporaryDirectory() as d, mock.patch.object(harness, "CASES", Path(d)):   # not CASES's record
            self.assertEqual(harness.skills_problem(snapshot), None)
            self.assertEqual(harness.text_problem("evaluation/grading-prompt.md", grading), None)

    def test_a_changed_or_unlisted_text_is_refused(self):
        self.assertIn("changed since", harness.text_problem("SKILLS.md", "edited"))
        self.assertIn("hasn't passed", harness.text_problem("skills/pqc-new/SKILL.md", "new"))

    def test_no_covered_file_holds_a_retired_case_s_prompt(self):
        """By fingerprint and file hash: each file, paragraph, line and JSON string. The retired copies are never
        opened."""
        hits = []
        for f in self.record["files"]["entries"]:
            data = (ROOT / f).read_bytes()
            text = data.decode("utf-8", errors="replace")
            strings = [text]
            if f.endswith(".json"):
                try:
                    strings += list(json_strings(json.loads(text)))
                except ValueError:
                    pass
            if hashlib.sha256(data).hexdigest() in harness.RETIRED_FILE_HASHES or \
                    any(harness.holds_retired_text(s) for s in strings):
                hits.append(f)
        self.assertEqual(hits, [], "these files hold a retired case's prompt: remove it (cases/retired/)")

    def test_the_retired_text_screen_finds_a_prompt_inside_a_file(self):
        fake = "Zz synthetic stand-in prompt, used only by this test."
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(fake)}):
            self.assertTrue(harness.holds_retired_text("Intro.\n\n> " + fake.upper() + "\n\nEnd."))
            self.assertTrue(harness.holds_retired_text("a line\n" + fake + "\nanother line"))
            self.assertTrue(harness.holds_retired_text("- " + fake))                        # a list item
            self.assertTrue(harness.holds_retired_text('1. "%s"' % fake))                    # numbered and quoted
            split = fake.replace(" stand-in ", " stand-in\n")                               # across two lines
            self.assertTrue(harness.holds_retired_text("Intro.\nUser (turn 1):\n" + split + "\n\nEnd."))
            two = "Zz first part.\n\nZz second part."                                      # over two paragraphs
            with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(two)}):
                self.assertTrue(harness.holds_retired_text("Before.\n\nUser (turn 1):\n" + two + "\n\nAfter."))
            self.assertIn("retired", harness.text_problem("SKILLS.md", "Intro\n" + fake + "\n"))
        self.assertFalse(harness.holds_retired_text("Intro.\n\n" + fake))

    def test_the_retired_text_screen_matches_a_prompt_with_its_own_markers(self):
        own = "Zz answer these:\n1. first stand-in item\n- second stand-in item\n> a quoted stand-in line"
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(own)}):
            self.assertTrue(harness.holds_retired_text("Intro.\n\n" + own + "\n\nEnd."))      # as written
            # In raw JSON a multi-line turn's newlines are escaped, so it shows only once parsed: that is why the
            # file test walks every JSON string.
            self.assertTrue(any(harness.holds_retired_text(s) for s in json_strings({"turns": [own]})))
        plain = "Zz synthetic stand-in prompt."
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(plain)}):
            self.assertTrue(harness.holds_retired_text("Intro.\n\n\u201c%s\u201d\n\nEnd." % plain))   # curly quotes

    def test_the_retired_text_screen_matches_a_prompt_quoted_or_listed_whole(self):
        own = "Zz answer these:\n1. first stand-in item\n- second stand-in item\n> a quoted stand-in line"
        wrapped_year = "Zz our deadline is\n2030. Which systems first?"
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(own)}):
            quoted = "\n".join("> " + line for line in own.split("\n"))
            self.assertTrue(harness.holds_retired_text("Intro.\n\n" + quoted + "\n\nEnd."))
            listed = "- " + own.replace("\n", "\n  ")                                    # indented continuation
            self.assertTrue(harness.holds_retired_text("Intro.\n\n" + listed + "\n\nEnd."))
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(wrapped_year)}):
            self.assertTrue(harness.holds_retired_text("> Zz our deadline is\n> 2030. Which systems first?"))
            self.assertTrue(harness.holds_retired_text("- Zz our deadline is\n  2030. Which systems first?"))

    def test_the_screen_s_cache_is_keyed_on_the_retired_set_too(self):
        t = "Zz a line no retired case holds."
        self.assertFalse(harness.holds_retired_text(t))
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(t)}):
            self.assertTrue(harness.holds_retired_text(t))
        self.assertFalse(harness.holds_retired_text(t))

    def test_the_retired_text_screen_works_in_long_files(self):
        """Real files are long and have paragraphs: the screen must keep blank lines and slide over them."""
        self.assertEqual(harness._LINE_PREFIX.sub("", "Intro.\n\n- Body.\n"), "Intro.\n\nBody.\n")
        filler = "\n\n".join("Paragraph %d, line one.\nParagraph %d, line two." % (i, i) for i in range(60))
        wrapped = "Zz synthetic stand-in prompt,\nhard-wrapped over two lines."
        two = "Zz first part.\n\nZz second part."
        for planted in (wrapped, two):
            text = filler + "\n\nUser (turn 1):\n" + planted + "\n\n" + filler      # 240+ lines
            self.assertGreater(text.count("\n"), 200)
            with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(planted)}):
                self.assertTrue(harness.holds_retired_text(text), planted)
                self.assertFalse(harness.holds_retired_text(filler))
        with mock.patch.object(harness, "RETIRED_TURNS", {harness.turn_fingerprint(wrapped)}):
            middle = filler + "\n\nA line before.\n" + wrapped + "\nA line after.\n\n" + filler   # mid-paragraph
            self.assertTrue(harness.holds_retired_text(middle))

    def test_the_retired_folder_is_not_covered(self):
        self.assertFalse([f for f in self.record["files"]["entries"] if "/retired/" in f])
        self.assertFalse([g for g in self.record["files"]["globs"] if "evaluation/cases" in g])

    def test_retired_cases_are_not_listed(self):
        self.assertFalse([k for k in self.record["cases"] if k.split("/")[1] in harness.RETIRED_CASES])


if __name__ == "__main__":
    unittest.main()
