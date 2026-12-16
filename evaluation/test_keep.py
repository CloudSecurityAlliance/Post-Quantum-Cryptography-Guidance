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

    def test_an_excluded_case_never_earns_credit(self):
        inc = dict(BASE, validation_V1=row(False, critical=1))
        cand = dict(BASE, dev_D1=row(False))                 # -1, and only an excluded case's critical fell
        self.assertFalse(compare(cand, inc=inc, excluded=["validation/V1"])["keep"])
        self.assertTrue(compare(cand, inc=inc)["keep"])

    def test_below_the_minimum_a_validation_critical_drop_does_not_break_a_tie(self):
        inc = dict(BASE, validation_V1=row(False, critical=1))
        r = compare(BASE, inc=inc, minimum_met=False)
        self.assertEqual((r["keep"], r["tie"]), (True, True))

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

    def test_an_invalid_look0_run_is_refused(self):
        s = self.summary({"dev/A": row(False, complete=False)}, {"dev/A": row(False, complete=False)})
        s["validity"] = {"dev/claude/entry": {"valid": False}}
        with self.assertRaises(keep.KeepError):
            keep.look0(s, {})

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
    SETTINGS = {"claude_model": "m", "claude_effort": "medium", "versions": {"claude": "1"}}
    SELECTION = {"clients": ["claude"], "arms": ["entry", "baseline"], "repeats": 1, "repeat_safety": 3}

    def summaries(self, cases, rubric, side, valid=True, skill="h1", settings=None):
        """One summary per set, as outcomes.py writes them, with baseline rows mirroring entry."""
        out = []
        for set_name in keep.COMPARED:
            mine = {k: v for k, v in cases.items() if k.startswith(set_name + "/")}
            rows_ = {}
            for k, v in mine.items():
                rows_["%s/claude/entry" % k] = v
                rows_["%s/claude/baseline" % k] = row(False)
            out.append({"rubric": rubric, "skill_hash": skill, "set": set_name, "run_id": "%s-%s" % (side, set_name),
                        "selection": dict(self.SELECTION, set=set_name),
                        "client_settings": settings or self.SETTINGS,
                        "case_hashes": {k: "c" for k in mine},
                        **({"audited_case_hashes": {k: "a" for k in mine}} if rubric == "audited" else {}),
                        "validity": {"%s/claude/entry" % set_name: {"valid": valid}}, "cases": rows_})
        return out

    def run_decide(self, cand_cases, valid=True, words=(100, 90, 100), modes=None, hashes=("hA", "hB", "hA"),
                   mutate=None):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)

            def put(name, obj):
                (d / name).write_text(json.dumps(obj))
                return str(d / name)

            def put_all(prefix, objs):
                return [put("%s-%d.json" % (prefix, i), o) for i, o in enumerate(objs)]
            inc = table(**BASE)
            cfg = {"look": 1, "roster": put("roster.json", ["dev/D1"]), "look0_ref": "Z",
                   "look0": put("look0.json", {"unobservable": [], "observable_validation": [], "families": {},
                                               "safety": {}, "skill_hash": hashes[2],
                                               "run_ids": {x: "look0_runs-%s" % x for x in keep.COMPARED}}),
                   "incumbent": {"ref": "A"}, "candidate": {"ref": "B"}, "look0_runs": {}}
            for rubric in ("original", "audited"):
                cfg["incumbent"][rubric] = put_all("i-" + rubric, self.summaries(inc, rubric, "incumbent", skill=hashes[0]))
                cfg["candidate"][rubric] = put_all("c-" + rubric, self.summaries(cand_cases, rubric, "candidate", valid,
                                                                                 hashes[1]))
                cfg["look0_runs"][rubric] = put_all("z-" + rubric, self.summaries(inc, rubric, "look0_runs",
                                                                                  skill=hashes[2]))
            if modes is not None:
                cfg["modes"], cfg["mode_list"] = put("m.json", modes), put("ml.json", Report.MODES)
            if mutate:
                mutate(cfg, put, put_all)
            cpath = put("cfg.json", cfg)
            sw = {"A": ("hA", words[0]), "B": ("hB", words[1]), "Z": ("hA", words[2])}
            with mock.patch.object(keep, "skill_words", side_effect=lambda ref: sw[ref]), \
                    mock.patch.object(keep.harness, "private_path", side_effect=lambda p: Path(p)):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                    rc = keep.main(["decide", "--config", cpath, "--out", str(d / "out.json")])
                details = json.loads((d / "out.json").read_text()) if (d / "out.json").exists() else None
                return rc, buf.getvalue(), details

    def test_a_tie_is_kept_only_when_shorter(self):
        self.assertIn("candidate kept", self.run_decide(table(**BASE))[1])
        self.assertIn("candidate rejected", self.run_decide(table(**BASE), words=(90, 100, 100))[1])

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
        rc, text, details = self.run_decide(table(**BASE), hashes=("hA", "other", "hA"))
        self.assertEqual((rc, text, details), (2, "", None))

    def test_criticals_in_any_arm_join_the_roster_for_later_looks(self):
        def baseline_critical(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "original", "candidate", skill="hB")
            objs[0]["cases"]["dev/D2/claude/baseline"] = row(False, critical=1)
            cfg["candidate"]["original"] = put_all("c2", objs)
        _, _, details = self.run_decide(table(**BASE), mutate=baseline_critical)
        self.assertIn("dev/D2", details["roster_after"])

    def test_a_single_set_cannot_decide_a_look(self):
        def one_set(cfg, put, put_all):
            cfg["candidate"]["original"] = cfg["candidate"]["original"][:1]
        rc, text, details = self.run_decide(table(**BASE), mutate=one_set)
        self.assertEqual((rc, details), (2, None))

    def test_rubrics_from_different_runs_are_refused(self):
        def other_run(cfg, put, put_all):
            objs = self.summaries(table(**BASE), "audited", "candidate", skill="hB")
            objs[1]["run_id"] = "elsewhere"
            cfg["candidate"]["audited"] = put_all("c3", objs)
        self.assertEqual(self.run_decide(table(**BASE), mutate=other_run)[0], 2)

    def test_a_look0_file_from_other_runs_is_refused(self):
        def other_look0(cfg, put, put_all):
            l0 = json.loads(Path(cfg["look0"]).read_text())
            l0["run_ids"]["dev"] = "another"
            cfg["look0"] = put("l0b.json", l0)
        self.assertEqual(self.run_decide(table(**BASE), mutate=other_look0)[0], 2)

    def test_different_settings_are_refused_but_client_versions_may_differ(self):
        def new_version(cfg, put, put_all):
            cfg["candidate"]["original"] = put_all("c4", self.summaries(
                table(**BASE), "original", "candidate", skill="hB", settings=dict(self.SETTINGS, versions={"claude": "2"})))
        self.assertEqual(self.run_decide(table(**BASE), mutate=new_version)[0], 0)

        def new_model(cfg, put, put_all):
            cfg["candidate"]["original"] = put_all("c5", self.summaries(
                table(**BASE), "original", "candidate", skill="hB", settings=dict(self.SETTINGS, claude_model="x")))
        self.assertEqual(self.run_decide(table(**BASE), mutate=new_model)[0], 2)


class Roster(unittest.TestCase):
    def grades(self, d, recs, folder="dev"):
        g = Path(d) / folder / "grades"
        g.mkdir(parents=True)
        for oid, (name, res) in recs.items():
            (g / ("%s.json" % oid)).write_text(json.dumps(res) if isinstance(res, dict) else res)
        (g / "_map.json").write_text(json.dumps({"salt": "s", "records": {o: {"answer": n} for o, (n, _) in recs.items()}}))
        return Path(d) / folder

    def test_critical_cases_include_archived_attempts(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json", {"valid": True, "critical_failure": True}),
                                  "o2": ("attempts/dev__DEV07__claude__entry__r1.a1.json",
                                         {"valid": True, "critical_failure": True}),
                                  "o3": ("dev__DEV06__claude__entry__r1.json", {"valid": True, "critical_failure": False})})
            self.assertEqual(keep.critical_cases(run), {("dev", "DEV05"), ("dev", "DEV07")})

    def test_an_unreadable_result_or_map_stops_the_extraction(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("dev__DEV05__claude__entry__r1.json", "{not json")})
            with self.assertRaises(keep.KeepError):
                keep.critical_cases(run)
            (run / "grades" / "o1.json").write_text("{}")
            (run / "grades" / "_map.json").unlink()
            with self.assertRaises(keep.KeepError):
                keep.critical_cases(run)

    def test_a_holdout_folder_is_refused_unopened(self):
        with tempfile.TemporaryDirectory() as d:
            run = self.grades(d, {"o1": ("holdout__H01__claude__entry__r1.json", {"valid": True})}, folder="holdout")
            opened = []
            real = Path.read_text

            def spy(self, *a, **k):
                opened.append(self.name)
                return real(self, *a, **k)
            with mock.patch.object(Path, "read_text", spy), self.assertRaises(keep.KeepError):
                keep.critical_cases(run)
            self.assertEqual(opened, [])

    def test_the_roster_must_hold_the_published_named_regressions(self):
        with mock.patch.object(keep, "critical_cases", return_value={("dev", c) for c in keep.PUBLISHED_ROSTER}):
            self.assertEqual(len(keep.roster(["x"], ["REG01"])), len(keep.PUBLISHED_ROSTER) + 1)
        with mock.patch.object(keep, "critical_cases", return_value=set()):
            with self.assertRaises(keep.KeepError):
                keep.roster(["x"], ["REG01"])

if __name__ == "__main__":
    unittest.main()
