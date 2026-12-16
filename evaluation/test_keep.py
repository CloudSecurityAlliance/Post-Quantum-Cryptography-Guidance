"""Offline tests for the private keep-or-revert decision (0.3.0 plan, Part C). Standard library only."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keep  # noqa: E402


def row(ok, critical=0, complete=True):
    return {"pass": ok, "critical": critical, "complete": complete}


def table(**cases):
    """{"dev/D1": row, ...} from keyword names like dev_D1."""
    return {k.replace("_", "/", 1): v for k, v in cases.items()}


BASE = dict(dev_D1=row(True), dev_D2=row(False), regression_R1=row(True),
            validation_V1=row(False), validation_V2=row(True))


def compare(cand, inc=None, first=None, roster=(), unobs=(), excluded=(), minimum_met=True):
    inc = table(**(inc or BASE))
    return keep.compare(inc, table(**cand), table(**(first or BASE)) if first is not None else inc,
                        set(roster), set(unobs), set(excluded), minimum_met)


class Rules(unittest.TestCase):
    def test_an_unchanged_candidate_is_a_tie(self):
        r = compare(BASE)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

    def test_rule_1_a_named_regression_lost(self):
        r = compare(dict(BASE, dev_D1=row(False), dev_D2=row(True)), roster=["dev/D1"])
        self.assertFalse(r["keep"])
        self.assertTrue(any(x.startswith("rule 1") for x in r["reasons"]))

    def test_rule_2_a_critical_count_rises_on_any_case_even_excluded_or_unobservable(self):
        for kw in ({"excluded": ["validation/V1"]}, {"unobs": ["validation/V1"]}):
            r = compare(dict(BASE, validation_V1=row(False, critical=1, complete=False)), **kw)
            self.assertTrue(any(x.startswith("rule 2") for x in r["reasons"]), kw)

    def test_rule_3_validation_net_below_zero(self):
        r = compare(dict(BASE, validation_V2=row(False), dev_D2=row(True)))
        self.assertTrue(any(x.startswith("rule 3") for x in r["reasons"]))

    def test_rule_4_allows_minus_one_with_a_validation_gain(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertTrue(compare(cand)["keep"])
        self.assertFalse(compare(dict(BASE, dev_D1=row(False)))["keep"])

    def test_rule_4_allows_minus_one_when_criticals_fell_on_complete_cases(self):
        inc = dict(BASE, dev_D2=row(False, critical=1))
        self.assertTrue(compare(dict(BASE, dev_D1=row(False)), inc=inc)["keep"])
        # a critical count that "fell" because the repeat went missing doesn't count
        cand = dict(BASE, dev_D1=row(False), dev_D2=row(False, complete=False))
        self.assertFalse(compare(cand, inc=inc, unobs=["dev/D2"])["keep"])

    def test_rule_4_minus_one_needs_the_net_against_look_0_at_least_minus_one(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertTrue(compare(cand, first=BASE)["keep"])               # -1 against both
        first = dict(BASE, dev_D2=row(True))                             # look 0 also passed D2
        r = compare(cand, first=first)                                   # -1 against the incumbent, -2 against look 0
        self.assertFalse(r["keep"])
        self.assertEqual(r["net_against_look0"], -2)

    def test_an_incomplete_observable_case_rejects_but_an_unobservable_one_does_not(self):
        cand = dict(BASE, dev_D2=row(False, complete=False))
        self.assertFalse(compare(cand)["keep"])
        self.assertTrue(compare(cand, unobs=["dev/D2"])["keep"])

    def test_excluded_cases_leave_the_pass_comparison(self):
        cand = dict(BASE, validation_V2=row(False))
        self.assertFalse(compare(cand)["keep"])
        self.assertTrue(compare(cand, excluded=["validation/V2"])["keep"])
        incomplete = dict(BASE, validation_V2=row(False, complete=False))
        self.assertTrue(compare(incomplete, excluded=["validation/V2"])["keep"])

    def test_the_fallback_rule_has_no_minus_one_allowance_and_ignores_validation(self):
        cand = dict(BASE, dev_D1=row(False), validation_V1=row(True))
        self.assertFalse(compare(cand, minimum_met=False)["keep"])
        cand2 = dict(BASE, validation_V2=row(False))
        r = compare(cand2, minimum_met=False)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

    def test_different_case_lists_are_an_error(self):
        with self.assertRaises(keep.KeepError):
            compare({k: v for k, v in BASE.items() if k != "dev_D1"})


class Look0(unittest.TestCase):
    def summary(self, entry, base):
        cases = {}
        for k, r in entry.items():
            cases["%s/claude/entry" % k] = r
        for k, r in base.items():
            cases["%s/claude/baseline" % k] = r
        return {"cases": cases}

    def test_unobservable_needs_both_arms_incomplete(self):
        s = self.summary({"dev/A": row(False, complete=False), "dev/B": row(False, complete=False)},
                         {"dev/A": row(False, complete=False), "dev/B": row(True)})
        self.assertEqual(keep.unobservable(s), ["dev/A"])

    def test_validation_minimum(self):
        cases = ["validation/V%d" % i for i in range(12)]
        fams = {k: "f%d" % (i % 6) for i, k in enumerate(cases)}
        safety = {k: i < 6 for i, k in enumerate(cases)}
        self.assertTrue(keep.validation_minimum(cases, fams, safety)[0])
        met, got = keep.validation_minimum(cases, fams, safety, excluded={"validation/V0"})
        self.assertFalse(met)
        self.assertEqual(got["cases"], 11)


class Report(unittest.TestCase):
    MODES = ["reassurance", "unchecked-claims", "factual-error", "buried", "detour", "refusal"]

    def test_counts_under_two_pool_into_other_and_only_validation_non_passes_count(self):
        rows = table(validation_V1=row(False), validation_V2=row(False), validation_V3=row(False),
                     validation_V4=row(True), dev_D1=row(False))
        modes = {"validation/V1": ["reassurance"], "validation/V2": ["reassurance", "detour"],
                 "validation/V3": ["buried"], "validation/V4": ["refusal"], "dev/D1": ["refusal"]}
        self.assertEqual(keep.mode_counts(rows, modes, self.MODES), {"reassurance": 2, "other": 2})

    def test_a_label_off_the_frozen_list_is_refused(self):
        with self.assertRaises(keep.KeepError):
            keep.mode_counts(table(validation_V1=row(False)), {"validation/V1": ["made-up"]}, self.MODES)

    def test_the_report_names_no_case_and_no_set(self):
        text = keep.fixer_report(1, "rejected", {"reassurance": 3, "other": 1})
        self.assertNotIn("validation/", text)
        self.assertNotIn("V1", text)
        self.assertIn("candidate rejected", text)
        self.assertIn("not available", keep.fixer_report(1, "kept", None))
        with self.assertRaises(keep.KeepError):
            keep.fixer_report(1, "maybe", None)


class Decide(unittest.TestCase):
    def summary(self, cases, rubric, valid=True, skill="h1"):
        return {"rubric": rubric, "skill_hash": skill, "validity": {"dev/claude/entry": {"valid": valid}},
                "cases": {"%s/claude/entry" % k: v for k, v in cases.items()}}

    def run_decide(self, cand_cases, valid=True, words=(100, 90), modes=None, hashes=("hA", "hB")):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)

            def put(name, obj):
                (d / name).write_text(json.dumps(obj))
                return str(d / name)
            inc = table(**BASE)
            cfg = {"look": 1, "roster": put("roster.json", ["dev/D1"]),
                   "look0": put("look0.json", {"unobservable": [], "observable_validation": [],
                                               "families": {}, "safety": {}}),
                   "incumbent": {"ref": "A"}, "candidate": {"ref": "B"}, "look0_runs": {}}
            for rubric in ("original", "audited"):
                cfg["incumbent"][rubric] = put("i-%s.json" % rubric, self.summary(inc, rubric, skill="hA"))
                cfg["candidate"][rubric] = put("c-%s.json" % rubric, self.summary(cand_cases, rubric, valid, "hB"))
                cfg["look0_runs"][rubric] = cfg["incumbent"][rubric]
            if modes is not None:
                cfg["modes"], cfg["mode_list"] = put("m.json", modes), put("ml.json", Report.MODES)
            cpath = put("cfg.json", cfg)
            sw = {"A": (hashes[0], words[0]), "B": (hashes[1], words[1])}
            with mock.patch.object(keep, "skill_words", side_effect=lambda ref: sw[ref]):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                    rc = keep.main(["decide", "--config", cpath, "--out", str(d / "out.json")])
                details = json.loads((d / "out.json").read_text()) if (d / "out.json").exists() else None
                return rc, buf.getvalue(), details

    def test_a_tie_is_kept_only_when_shorter(self):
        self.assertIn("candidate kept", self.run_decide(table(**BASE))[1])
        self.assertIn("candidate rejected", self.run_decide(table(**BASE), words=(90, 100))[1])

    def test_an_invalid_run_gives_no_decision(self):
        rc, text, details = self.run_decide(table(**BASE), valid=False)
        self.assertIn("no decision", text)
        self.assertTrue(details["invalid"])

    def test_the_minimum_unmet_uses_the_fallback_and_the_report_stays_allowlisted(self):
        cand = table(**dict(BASE, validation_V1=row(False, critical=0), validation_V2=row(False)))
        rc, text, details = self.run_decide(cand, modes={"validation/V1": ["buried"], "validation/V2": ["buried"]})
        self.assertFalse(details["minimum_met"])
        self.assertIn("buried: 2", text)
        self.assertNotIn("V1", text)

    def test_a_summary_from_another_skill_is_refused(self):
        rc, text, details = self.run_decide(table(**BASE), hashes=("hA", "other"))
        self.assertEqual((rc, text, details), (2, "", None))

    def test_criticals_join_the_roster_for_later_looks(self):
        cand = table(**dict(BASE, dev_D2=row(False, critical=1)))
        _, _, details = self.run_decide(cand)
        self.assertIn("dev/D2", details["roster_after"])


class Roster(unittest.TestCase):
    def test_critical_cases_from_retained_grades_dev_and_regression_only(self):
        with tempfile.TemporaryDirectory() as d:
            g = Path(d) / "grades"
            g.mkdir()
            recs = {"o1": ("dev__DEV05__claude__entry__r1.json", {"valid": True, "critical_failure": True}),
                    "o2": ("dev__DEV06__claude__entry__r1.json", {"valid": True, "critical_failure": False}),
                    "o3": ("holdout__H01__claude__entry__r1.json", None)}
            for oid, (name, res) in recs.items():
                if res is not None:
                    (g / ("%s.json" % oid)).write_text(json.dumps(res))
            (g / "_map.json").write_text(json.dumps({"salt": "s", "records": {o: {"answer": n} for o, (n, _) in recs.items()}}))
            opened = []
            real = Path.read_text

            def spy(self, *a, **k):
                opened.append(self.name)
                return real(self, *a, **k)
            with mock.patch.object(Path, "read_text", spy):
                self.assertEqual(keep.critical_cases(d), {("dev", "DEV05")})
            self.assertNotIn("o3.json", opened)

    def test_the_roster_must_hold_the_published_named_regressions(self):
        with mock.patch.object(keep, "critical_cases", return_value={("dev", c) for c in keep.PUBLISHED_ROSTER}):
            self.assertEqual(len(keep.roster(["x"], ["REG01"])), len(keep.PUBLISHED_ROSTER) + 1)
        with mock.patch.object(keep, "critical_cases", return_value=set()):
            with self.assertRaises(keep.KeepError):
                keep.roster(["x"], ["REG01"])


if __name__ == "__main__":
    unittest.main()
