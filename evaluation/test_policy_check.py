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
        if p.parent.name == "retired":
            continue
        cid = p.name.split(".")[0]
        out["%s/%s" % (p.parent.name, cid)] = (p.parent.name, cid)
    return out


class PolicyCheckTests(unittest.TestCase):

    def setUp(self):
        self.record = json.loads(RECORD.read_text(encoding="utf-8"))

    def test_the_record_names_its_policies_and_date(self):
        self.assertRegex(self.record["checked"], r"^\d{4}-\d{2}-\d{2}$")
        for name in ("anthropic", "openai", "google"):
            self.assertIn("url", self.record["policies"][name])
            self.assertIn("effective", self.record["policies"][name])

    def test_every_case_is_checked_at_its_current_hash(self):
        cases, entries = current_cases(), self.record["cases"]
        self.assertEqual(sorted(cases), sorted(entries),
                         "a case was added or removed: check it against the policies and update policy-check.json")
        stale = [k for k, (s, cid) in cases.items() if entries[k]["hash"] != harness.case_hash(s, cid)]
        self.assertEqual(stale, [], "these cases changed since their policy check; recheck them and record the new hash")

    def test_only_passing_cases_are_kept(self):
        self.assertEqual([k for k, v in self.record["cases"].items() if v["result"] != "pass"], [])

    def test_retired_cases_are_not_listed(self):
        self.assertFalse([k for k in self.record["cases"] if k.split("/")[1] in harness.RETIRED_CASES])


if __name__ == "__main__":
    unittest.main()
