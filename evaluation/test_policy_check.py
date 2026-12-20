"""Every evaluation case has a current usage-policy check (issue #171).

A new or edited case changes its hash, so this test fails until someone checks the case against the
policies listed in cases/policy-check.json and records the new hash there. A case that isn't a pass never
runs: retire or rewrite it instead (evaluation/README.md#no-refusal-tests).
"""

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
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

    def test_retired_cases_are_not_listed(self):
        self.assertFalse([k for k in self.record["cases"] if k.split("/")[1] in harness.RETIRED_CASES])


if __name__ == "__main__":
    unittest.main()
