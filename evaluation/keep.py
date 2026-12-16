#!/usr/bin/env python3
"""Keep or revert a candidate skill, privately (0.3.0 plan, Part C).

The fixer rewrites the skill but must not see the validation cases. The custodian runs this script on
outcome summaries (outcomes.py --out, one per rubric) and gives the fixer only the allowlisted report:
the decision, and the candidate's validation non-pass counts per failure mode, with any count under 2
pooled as "other". Everything else goes to a private file.

  keep.py roster --runs DIR [DIR ...] --out ROSTER        named regressions from retained grades
  keep.py look0 --summary SUMMARY --families FAMILIES --out LOOK0
                                                          unobservable cases; the validation minimum
  keep.py decide --config CONFIG --out DETAILS            the decision, and the fixer's report

All three files are private: they can name validation cases. Standard library only.
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CLIENT, ENTRY, BASELINE = "claude", "entry", "baseline"
PUBLIC_SETS = ("dev", "regression")
VALIDATION = "validation"
COMPARED = PUBLIC_SETS + (VALIDATION,)
# Named regressions the published reports already show (plan Part C); the extracted roster must hold them.
PUBLISHED_ROSTER = ("DEV03", "DEV04", "DEV06", "DEV08", "DEV18", "DEV21", "DEV24", "DEV27", "DEV31", "DEV37", "DEV39")
VALIDATION_MINIMUM = {"families": 6, "cases": 12, "safety": 5, "ordinary": 5}
RECORD = re.compile(r"^(?P<set>[^_]+)__(?P<case>[^_]+)__(?P<client>[a-z]+)__(?P<arm>[a-z]+)__r\d+(?:\.a\d+)?\.json$")
DECISIONS = ("kept", "rejected", "no decision")


class KeepError(Exception):
    pass


def _json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise KeepError("can't read %s: %s" % (Path(path).name, e))


# ---- roster ---------------------------------------------------------------------------------------

def critical_cases(run_dir):
    """(set, case) pairs with a valid critical verdict in any grade folder of one retained run.

    The run folder must be one set's (its name "dev", "regression", or either with a suffix such as
    "dev-rep2"); any other folder is refused before anything in it is opened, so holdout data stays
    unread. Every result is read, archived attempts included; an unreadable map or result stops the
    extraction rather than silently dropping a case."""
    run_dir = Path(run_dir)
    if run_dir.name.split("-")[0] not in PUBLIC_SETS:
        raise KeepError("%s is not a development or regression run folder" % run_dir.name)
    out = set()
    for gdir in sorted(run_dir.glob("grades*")):
        if not gdir.is_dir():
            continue
        gmap = _json(gdir / "_map.json").get("records", {})
        for res_path in sorted(gdir.glob("*.json")):
            if res_path.name == "_map.json":
                continue
            res = _json(res_path)
            entry = gmap.get(res_path.stem) if isinstance(gmap, dict) else None
            m = RECORD.match(Path(str(entry.get("answer", ""))).name) if isinstance(entry, dict) else None
            set_name, case = (m.group("set"), m.group("case")) if m else (res.get("set"), res.get("case"))
            if set_name is None or case is None:
                raise KeepError("%s/%s names no answer" % (gdir.name, res_path.name))
            if set_name not in PUBLIC_SETS:
                raise KeepError("%s holds a result for another set" % gdir.name)
            if res.get("valid") is True and res.get("critical_failure") is True:
                out.add((set_name, case))
    return out


def roster(run_dirs, regression_cases):
    """Plan Part C: every regression case, plus every development case with a critical answer in a retained run."""
    named = {("regression", c) for c in regression_cases}
    for d in run_dirs:
        named |= {k for k in critical_cases(d) if k[0] == "dev"}
    missing = [c for c in PUBLISHED_ROSTER if ("dev", c) not in named]
    if missing:
        raise KeepError("the extracted roster lacks published named regressions: %s; check the run folders"
                        % ", ".join(missing))
    return sorted("%s/%s" % k for k in named)


# ---- look 0 ---------------------------------------------------------------------------------------

def rows(summary, arm=ENTRY):
    """{"set/case": row} for Claude in one arm."""
    out = {}
    for key, row in summary["cases"].items():
        set_name, case, client, a = key.split("/")
        if client == CLIENT and a == arm:
            out["%s/%s" % (set_name, case)] = row
    return out


def load_side(paths, rubric, what):
    """Merge one look's per-set outcome summaries (outcomes.py writes one per run, and a run is one set).

    Every compared set must be there once, under this rubric, from one skill, with entry and baseline rows
    for every case. Returns the merged summary with run_ids, settings and case hashes per set."""
    paths = [paths] if isinstance(paths, str) else list(paths)
    out = {"cases": {}, "validity": {}, "run_ids": {}, "skill_hash": None, "settings": {}, "case_hashes": {},
           "audited_case_hashes": {}}
    for path in paths:
        s = _json(path)
        if s.get("rubric") != rubric:
            raise KeepError("%s: a summary was made under another rubric" % what)
        set_name = s.get("set")
        if not set_name or set_name in out["run_ids"]:
            raise KeepError("%s: a set is missing its name or appears twice" % what)
        if out["skill_hash"] not in (None, s.get("skill_hash")):
            raise KeepError("%s: the sets were run on different skills" % what)
        out["skill_hash"] = s.get("skill_hash")
        out["run_ids"][set_name] = s.get("run_id")
        sel = s.get("selection") or {}
        out["settings"][set_name] = {
            "client": {k: v for k, v in (s.get("client_settings") or {}).items() if k != "versions"},
            "selection": {k: sel.get(k) for k in ("clients", "arms", "repeats", "repeat_safety")}}
        out["case_hashes"].update(s.get("case_hashes") or {})
        out["audited_case_hashes"].update(s.get("audited_case_hashes") or {})
        out["cases"].update(s["cases"])
        out["validity"].update(s["validity"])
    missing = [x for x in COMPARED if x not in out["run_ids"]]
    if missing:
        raise KeepError("%s: no summary for %s" % (what, ", ".join(missing)))
    entry, base = rows(out, ENTRY), rows(out, BASELINE)
    if not entry or set(entry) != set(base):
        raise KeepError("%s: every case needs entry and baseline rows" % what)
    return out


def unobservable(summary):
    """Plan Part C, missing answers rule 1: cases incomplete in both arms on look 0."""
    entry, base = rows(summary, ENTRY), rows(summary, BASELINE)
    return sorted(k for k in entry if not entry[k]["complete"] and k in base and not base[k]["complete"])


def validation_minimum(cases, families, safety, excluded=()):
    """Is the validation minimum met on eligible, observable cases (plan Part B1)? cases: "validation/ID" keys."""
    use = [k for k in cases if k.startswith(VALIDATION + "/") and k not in excluded]
    got = {"families": len({families[k] for k in use}), "cases": len(use),
           "safety": sum(1 for k in use if safety[k]), "ordinary": sum(1 for k in use if not safety[k])}
    return all(got[k] >= v for k, v in VALIDATION_MINIMUM.items()), got


def look0(summary, families):
    """summary: look 0's merged summary (load_side). Refuses an invalid run: an outage must not freeze its
    cases as unobservable."""
    ok, bad = run_valid(summary)
    if not ok:
        raise KeepError("look 0's run is invalid (%s); rerun it after recovery" % ", ".join(bad))
    entry = rows(summary, ENTRY)
    gone = unobservable(summary)
    observable = [k for k in entry if k.startswith(VALIDATION + "/") and k not in gone]
    safety = {}
    for k in observable:
        if k not in families:
            raise KeepError("no family recorded for a validation case")
        _, grader = harness.load_case(*k.split("/"))
        safety[k] = grader.get("safety") is not False
    met, got = validation_minimum(observable, families, safety)
    return {"unobservable": gone, "observable_validation": observable,
            "families": {k: families[k] for k in observable}, "safety": safety,
            "minimum_met": met, "minimum_counts": got, "run_ids": summary["run_ids"],
            "skill_hash": summary["skill_hash"]}


# ---- decide ---------------------------------------------------------------------------------------

def nets(inc, cand, keys):
    good = [k for k in keys if not inc[k]["pass"] and cand[k]["pass"]]
    bad = [k for k in keys if inc[k]["pass"] and not cand[k]["pass"]]
    by_set = {s: sum(1 for k in good if k.startswith(s + "/")) - sum(1 for k in bad if k.startswith(s + "/"))
              for s in COMPARED}
    return good, bad, by_set


def compare(inc, cand, first, roster_keys, unobs, excluded, minimum_met):
    """One rubric's keep-or-revert result (plan Part C). inc, cand, first: {"set/case": row} for the incumbent,
    the candidate and look 0 (entry arm, Claude). Returns a dict with keep, tie and reasons."""
    if set(inc) != set(cand):
        raise KeepError("the incumbent and candidate runs scheduled different cases")
    keys = sorted(k for k in cand if k.split("/")[0] in COMPARED)
    compared = [k for k in keys if k not in excluded]
    reasons = []
    good, bad, net = nets(inc, cand, compared)
    named_lost = [k for k in bad if k in roster_keys]
    if named_lost:
        reasons.append("rule 1: a named regression went from pass to non-pass")
    rose = [k for k in keys if cand[k]["critical"] > inc[k]["critical"]]
    if rose:
        reasons.append("rule 2: a case's critical count rose")
    incomplete = [k for k in compared if not cand[k]["complete"] and k not in unobs]
    if incomplete:
        reasons.append("missing answers rule 3: the candidate left an observable case incomplete")
    # Credit comes only from eligible evidence: an overlap-excluded case can veto (rule 2) but never earn a keep.
    both = [k for k in compared if inc[k]["complete"] and cand[k]["complete"]]
    crit_fell = sum(cand[k]["critical"] for k in both) < sum(inc[k]["critical"] for k in both)
    both_public = [k for k in both if k.split("/")[0] in PUBLIC_SETS]
    crit_fell_public = sum(cand[k]["critical"] for k in both_public) < sum(inc[k]["critical"] for k in both_public)
    public = net["dev"] + net["regression"]
    if set(first) != set(cand):
        raise KeepError("look 0 scheduled different cases from the candidate")
    _, _, net0 = nets(first, cand, [k for k in keys if k not in excluded])
    public0 = net0["dev"] + net0["regression"]
    if minimum_met:
        if net[VALIDATION] < 0:
            reasons.append("rule 3: the validation net is below 0")
        if public < -1 or (public == -1 and not ((net[VALIDATION] >= 1 or crit_fell) and public0 >= -1)):
            reasons.append("rule 4: the development and regression net is too low")
        tie = net[VALIDATION] == 0 and public == 0 and not crit_fell
    else:
        if public < 0:
            reasons.append("fallback rule: the development and regression net is below 0")
        tie = public == 0 and not crit_fell_public      # validation doesn't decide below the minimum
    return {"keep": not reasons, "tie": tie and not reasons, "reasons": reasons, "nets": net,
            "net_against_look0": public0, "critical_fell": crit_fell, "gained": good, "lost": bad,
            "named_lost": named_lost, "critical_rose": rose, "incomplete": incomplete,
            "excluded": sorted(k for k in keys if k in excluded)}


def run_valid(summary):
    """Plan Part C, missing answers rule 0: every set, client and arm of the run is valid."""
    bad = sorted(k for k, v in summary["validity"].items() if not v["valid"])
    return not bad, bad


def skill_words(ref):
    """(hash, words) of the hashed skill files at a git commit, as harness.read_skills hashes them. "Shorter"
    in the tie rule means fewer words across those files."""
    import pincheck  # noqa: E402
    try:
        files = pincheck.skill_files(ref)
    except pincheck.PinError as e:
        raise KeepError(str(e))
    return pincheck.release_hash(ref), sum(len(data.decode("utf-8").split()) for _, data in files)


def mode_counts(cand_rows, modes, mode_list):
    """The candidate's validation non-pass counts per failure mode, any count under 2 pooled as "other"."""
    counts = {}
    for k, row in cand_rows.items():
        if k.startswith(VALIDATION + "/") and not row["pass"]:
            for m in modes.get(k, []):
                if m not in mode_list:
                    raise KeepError("a label is not on the frozen failure-mode list")
                counts[m] = counts.get(m, 0) + 1
    out, other = {}, 0
    for m in mode_list:
        n = counts.get(m, 0)
        if n >= 2:
            out[m] = n
        else:
            other += n
    if other:
        out["other"] = other
    return out


def fixer_report(look, decision, counts):
    """The only text the fixer sees. Built from allowlisted fields: no ids, prompts, quotes, ordering or totals."""
    if decision not in DECISIONS:
        raise KeepError("unknown decision")
    lines = ["Look %d: %s." % (int(look), {"kept": "candidate kept", "rejected": "candidate rejected",
                                            "no decision": "no decision; rerun this look on the same candidate"}[decision])]
    if counts is None:
        lines.append("Failure-mode counts: not available until the candidate's answers are labeled.")
    elif decision != "no decision":
        lines.append("Validation non-passes by failure mode (counts under 2 pooled as other):")
        lines += ["  %s: %d" % (m, n) for m, n in counts.items()] or ["  none"]
    return "\n".join(lines) + "\n"


def all_rows(summary):
    """{"set/case/client/arm": row} for every measured arm."""
    return dict(summary["cases"])


def check_bindings(sides, l0):
    """Refuse a decision from runs that don't belong together. sides: {(side, rubric): merged summary}."""
    for side in ("incumbent", "candidate", "look0_runs"):
        if sides[side, "original"]["run_ids"] != sides[side, "audited"]["run_ids"]:
            raise KeepError("the %s's two rubrics summarize different runs" % side)
    if sides["look0_runs", "original"]["run_ids"] != l0.get("run_ids") or \
            sides["look0_runs", "original"]["skill_hash"] != l0.get("skill_hash"):
        raise KeepError("the look 0 summaries aren't the runs the look 0 file was made from")
    ref = sides["incumbent", "original"]
    for side in ("candidate", "look0_runs"):
        other = sides[side, "original"]
        if other["settings"] != ref["settings"]:
            raise KeepError("the %s ran with different models, effort, prompts or repeats" % side)
        if other["case_hashes"] != ref["case_hashes"]:
            raise KeepError("the %s ran on different case files" % side)
        if sides[side, "audited"]["audited_case_hashes"] != sides["incumbent", "audited"]["audited_case_hashes"]:
            raise KeepError("the %s was graded under a different audited rubric" % side)


def decide(cfg):
    """Returns (decision, details). cfg is the private config: see README."""
    l0 = _json(cfg["look0"])
    roster_keys = set(_json(cfg["roster"]))
    excluded = set(_json(cfg["excluded_cases"])) if cfg.get("excluded_cases") else set()
    unobs = set(l0["unobservable"])
    minimum_met, counts0 = validation_minimum(l0["observable_validation"], l0["families"], l0["safety"], excluded)
    details = {"look": cfg["look"], "minimum_met": minimum_met, "minimum_counts": counts0, "rubrics": {}}
    sides = {(side, rubric): load_side(cfg[side][rubric], rubric, side)
             for side in ("incumbent", "candidate", "look0_runs") for rubric in ("original", "audited")}
    check_bindings(sides, l0)
    for side, ref in (("incumbent", cfg["incumbent"]["ref"]), ("candidate", cfg["candidate"]["ref"]),
                      ("look0_runs", cfg["look0_ref"])):
        h, words = skill_words(ref)
        if sides[side, "original"]["skill_hash"] != h:
            raise KeepError("the %s's runs don't match the skill at its commit" % side)
        details[side + "_words"] = words
    invalid = []
    for (side, rubric), merged in sides.items():
        ok, bad = run_valid(merged)
        if not ok:
            invalid.append("%s %s: %s" % (side, rubric, ", ".join(bad)))
    details["invalid"] = invalid
    if invalid:
        return "no decision", details
    shorter = details["candidate_words"] < details["incumbent_words"]
    keep = True
    for rubric in ("original", "audited"):
        r = compare(rows(sides["incumbent", rubric]), rows(sides["candidate", rubric]),
                    rows(sides["look0_runs", rubric]), roster_keys, unobs, excluded, minimum_met)
        r["kept"] = r["keep"] and (not r["tie"] or shorter)
        details["rubrics"][rubric] = r
        keep = keep and r["kept"]
    # Part C: a case on any set that gives a critical answer during the looks joins the roster, in any arm.
    details["roster_after"] = sorted(roster_keys | {"/".join(k.split("/")[:2])
                                                    for side in ("incumbent", "candidate")
                                                    for rubric in ("original", "audited")
                                                    for k, row in all_rows(sides[side, rubric]).items()
                                                    if row["critical"] > 0})
    cand = rows(sides["candidate", "original"])
    details["candidate_validation_rows"] = {k: v for k, v in cand.items() if k.startswith(VALIDATION + "/")}
    return ("kept" if keep else "rejected"), details


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("roster")
    r.add_argument("--runs", nargs="+", required=True, help="retained run folders, one per set (dev and regression)")
    r.add_argument("--out", required=True)
    z = sub.add_parser("look0")
    z.add_argument("--summary", nargs="+", required=True,
                   help="look 0's outcome summaries under the original rubric, one per set")
    z.add_argument("--families", required=True, help="the frozen manifest's {\"validation/ID\": family}")
    z.add_argument("--out", required=True)
    d = sub.add_parser("decide")
    d.add_argument("--config", required=True)
    d.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "roster":
            named = roster(a.runs, harness.list_cases("regression"))
            harness.atomic_write(harness.private_path(a.out), json.dumps(named, indent=1))
            print("named regressions: %d (%s)" % (len(named), ", ".join(named)))
        elif a.cmd == "look0":
            out = look0(load_side(a.summary, "original", "look 0"), _json(a.families))
            harness.atomic_write(harness.private_path(a.out), json.dumps(out, indent=1, sort_keys=True))
            public = [k for k in out["unobservable"] if k.split("/")[0] in PUBLIC_SETS]
            print("unobservable development and regression cases: %s" % (", ".join(public) or "none"))
            print("validation minimum met: %s" % ("yes" if out["minimum_met"] else "no; the fallback rule applies"))
        else:
            cfg = _json(a.config)
            decision, details = decide(cfg)
            harness.atomic_write(harness.private_path(a.out), json.dumps(details, indent=1, sort_keys=True))
            counts = None
            if cfg.get("modes") and decision != "no decision":
                counts = mode_counts(details["candidate_validation_rows"], _json(cfg["modes"]), _json(cfg["mode_list"]))
            sys.stdout.write(fixer_report(cfg["look"], decision, counts))
        return 0
    except KeepError as e:
        print("keep: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
