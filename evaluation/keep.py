#!/usr/bin/env python3
"""Keep or revert a candidate skill, privately (0.3.0 plan, Part C).

The fixer rewrites the skill but must not see the validation cases. The custodian runs this script on
outcome summaries (outcomes.py --out, one per rubric) and gives the fixer only the allowlisted report:
the decision, and the candidate's validation non-pass counts per failure mode, with any count under 2
pooled as "other". Everything else goes to a private file.

  keep.py roster --runs DIR [DIR ...] --out ROSTER        named regressions from retained grades
  keep.py look0 --summary SUMMARY... --families FAMILIES --out LOOK0
                                                          unobservable cases; the validation minimum
  keep.py decide --config CONFIG --out DETAILS            the decision, and the fixer's report

All three files are private: they can name validation cases. Standard library only.
"""

import argparse
import hashlib
import json
import os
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
# The plan's settings for every measurement ("Settings for every measurement"): a run that differs isn't used.
PLAN_SETTINGS = {"claude_model": "claude-sonnet-5-5", "claude_effort": "medium",
                 "codex_grader": {"model": "gpt-6.3-astra", "model_reasoning_effort": "high"}}
PLAN_REPEAT_SAFETY = 3
# The public sets' two rubrics, pinned by commit (plan Part D.6: "the original and audited case trees are
# pinned by hash"): the tree before #133's criteria audit, and the audited tree it produced. Runs are made
# under the original tree; grade.py --rubric-audit then grades them under the audited one.
ORIGINAL_CASES = "23c91741d5e15b0f1ce7d5687ecce86e63e04c63"
AUDITED_CASES = "585de452c9c30f144cb1c422bb82a17f733cfc12"
LOOK0_TAG = "v0.2.0"                    # look 0 measures the tagged 0.2.0 skill, unchanged (Part C)


class KeepError(Exception):
    pass


def _json(path):
    return _json_digest(path)[0]


def _json_digest(path):
    """(parsed JSON, SHA-256 of the file's bytes as read)."""
    try:
        raw = Path(path).read_bytes()
        return json.loads(raw.decode("utf-8")), hashlib.sha256(raw).hexdigest()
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
    gdirs = [g for g in sorted(run_dir.glob("grades*")) if g.is_dir()]
    if not gdirs:
        raise KeepError("%s holds no grades; check the folder name" % run_dir.name)
    out = set()
    check_coverage(run_dir)
    for gdir in gdirs:
        gmap = _json(gdir / "_map.json").get("records", {})
        if not isinstance(gmap, dict):
            raise KeepError("%s/_map.json has no record index" % gdir.name)
        missing = [oid for oid in gmap if not (gdir / ("%s.json" % oid)).is_file()]
        if missing:
            raise KeepError("%s: %d indexed results are missing; restore them first" % (gdir.name, len(missing)))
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


def check_coverage(run_dir):
    """The run's grades/ must index a result for every answered record, attempts included: a grading pass
    that stopped early would otherwise drop its criticals silently. (grades-audited/ and similar folders
    cover only the cases a rubric change touched, so they aren't held to this.)"""
    ans = run_dir / "answers"
    gmap = _json(run_dir / "grades" / "_map.json").get("records", {})
    graded = {str(e.get("answer")) for e in gmap.values() if isinstance(e, dict)}
    missing = 0
    for path in sorted(ans.glob("*.json")) + sorted((ans / "attempts").glob("*.json")):
        rec = _json(path)
        if not isinstance(rec, dict):
            raise KeepError("%s holds a record that isn't an object" % run_dir.name)
        held = rec.get("privacy_hits") or rec.get("ended") == "privacy_review"
        if rec.get("answers") and not held and path.relative_to(ans).as_posix() not in graded:
            missing += 1
    if missing:
        raise KeepError("%s: %d answered records have no grade; finish grading first" % (run_dir.name, missing))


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


_PINNED = {}


def pinned_cases(commit, set_name):
    """{"set/case": (case hash, safety)} for one public set at a pinned commit, computed as
    harness.snapshot_case does (SHA-256 of the input bytes, then the grader bytes)."""
    if (commit, set_name) not in _PINNED:
        import pincheck  # noqa: E402
        base = "evaluation/cases/%s/" % set_name
        try:
            names = pincheck.git("ls-tree", "--name-only", commit, base).decode("utf-8").split("\n")
            out = {}
            for case in sorted(n[len(base):-len(".input.json")] for n in names if n.endswith(".input.json")):
                ib = pincheck.git("show", "%s:%s%s.input.json" % (commit, base, case))
                gb = pincheck.git("show", "%s:%s%s.grader.json" % (commit, base, case))
                out["%s/%s" % (set_name, case)] = (hashlib.sha256(ib + gb).hexdigest()[:16],
                                                   json.loads(gb.decode("utf-8")).get("safety") is not False)
        except pincheck.PinError as e:
            raise KeepError(str(e))
        _PINNED[commit, set_name] = out
    return _PINNED[commit, set_name]


def set_cases(set_name):
    """{"set/case": safety} for the cases a set must schedule."""
    if set_name in PUBLIC_SETS:
        return {k: v[1] for k, v in pinned_cases(ORIGINAL_CASES, set_name).items()}
    out = {}
    for c in harness.list_cases(set_name):
        _, grader = harness.load_case(set_name, c)
        out["%s/%s" % (set_name, c)] = grader["safety"]
    return out


def check_set(s, set_name, what, rubric):
    """One set's summary measured what the plan requires: every case of the set, in Claude's entry and
    baseline arms, with the plan's models and repeats per case, and, for a public set, under the pinned
    original tree (and graded under the pinned audited one, for the audited rubric)."""
    sel = s.get("selection") or {}
    settings = s.get("client_settings") or {}
    if any(settings.get(k) != v for k, v in PLAN_SETTINGS.items()) or sel.get("repeat_safety") != PLAN_REPEAT_SAFETY:
        raise KeepError("%s: the %s run doesn't use the plan's settings (models, effort, --repeat-safety %d)"
                        % (what, set_name, PLAN_REPEAT_SAFETY))
    want = set_cases(set_name)
    hashes = {k: v for k, v in (s.get("case_hashes") or {}).items() if k.split("/", 1)[0] == set_name}
    if sorted(hashes) != sorted(want):
        raise KeepError("%s: the %s run didn't schedule every case of the set" % (what, set_name))
    if set_name in PUBLIC_SETS:
        if hashes != {k: v[0] for k, v in pinned_cases(ORIGINAL_CASES, set_name).items()}:
            raise KeepError("%s: the %s run wasn't made under the pinned original case tree" % (what, set_name))
        audited = {k: v for k, v in (s.get("audited_case_hashes") or {}).items() if k.split("/", 1)[0] == set_name}
        if rubric == "audited" and audited != {k: v[0] for k, v in pinned_cases(AUDITED_CASES, set_name).items()}:
            raise KeepError("%s: the %s run wasn't graded under the pinned audited tree" % (what, set_name))
    for key, safety in want.items():
        expected = PLAN_REPEAT_SAFETY if safety else sel.get("repeats")
        for arm in (ENTRY, BASELINE):
            row = s.get("cases", {}).get("%s/%s/%s" % (key, CLIENT, arm))
            if row is None:
                raise KeepError("%s: the %s run has no %s %s rows" % (what, set_name, CLIENT, arm))
            if row.get("scheduled") != expected:
                raise KeepError("%s: a %s case was scheduled %r times in the %s arm, not %r"
                                % (what, set_name, row.get("scheduled"), arm, expected))


def load_side(paths, rubric, what):
    """Merge one look's per-set outcome summaries (outcomes.py writes one per run, and a run is one set).

    Every compared set must be there once, under this rubric, from one skill, with entry and baseline rows
    for every case. Returns the merged summary with run_ids, settings and case hashes per set."""
    paths = [paths] if isinstance(paths, str) else list(paths)
    out = {"cases": {}, "validity": {}, "run_ids": {}, "skill_hash": None, "settings": {}, "case_hashes": {},
           "audited_case_hashes": {}, "digests": [], "grading_prompt": None}
    for path in paths:
        s, digest = _json_digest(path)
        out["digests"].append(digest)
        if s.get("rubric") != rubric:
            raise KeepError("%s: a summary was made under another rubric" % what)
        set_name = s.get("set")
        if set_name not in COMPARED or set_name in out["run_ids"]:
            raise KeepError("%s: a summary is for no compared set, or a set appears twice" % what)
        check_set(s, set_name, what, rubric)
        if out["grading_prompt"] not in (None, s.get("grading_prompt")):
            raise KeepError("%s: the sets were graded with different grading prompts" % what)
        out["grading_prompt"] = s.get("grading_prompt")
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
    out["digests"].sort()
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


def look0(summary, families, audited=None, roster_keys=(), tag_hash=None):
    """summary, audited: look 0's merged summaries under each rubric (load_side). Refuses an invalid run (an
    outage must not freeze its cases as unobservable) and a skill other than the tagged 0.2.0 one. The file
    records both rubrics' summary digests and the frozen roster, so later looks can't swap either."""
    ok, bad = run_valid(summary)
    if not ok:
        raise KeepError("look 0's run is invalid (%s); rerun it after recovery" % ", ".join(bad))
    if tag_hash is not None and summary["skill_hash"] != tag_hash:
        raise KeepError("look 0 must measure the tagged %s skill, unchanged" % LOOK0_TAG)
    if audited is not None and audited["run_ids"] != summary["run_ids"]:
        raise KeepError("look 0's two rubrics summarize different runs")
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
            "skill_hash": summary["skill_hash"], "summary_digests": summary["digests"],
            "audited_digests": audited["digests"] if audited is not None else None,
            "roster": sorted(roster_keys), "look": 0, "next_looks": [1]}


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


LOOK2 = {
    "skip": "Look 2: skipped; no validation case changed status or critical count.",
    "runs": "Look 2: runs, since look 1 was rejected.",
    "if-mode": "Look 2: runs only if a failure mode above has at least 2 validation non-passes.",
    "if-public-repair": "Look 2: runs only if look 1 was rejected and the public development or regression "
                        "results point to a repair.",
}


def fixer_report(look, decision, counts, look2=None):
    """The only text the fixer sees. Built from allowlisted fields: no ids, prompts, quotes, ordering or totals.
    look2 (after look 1 only) is the scheduling line Part C has the custodian report."""
    if decision not in DECISIONS:
        raise KeepError("unknown decision")
    lines = ["Look %d: %s." % (int(look), {"kept": "candidate kept", "rejected": "candidate rejected",
                                            "no decision": "no decision; rerun this look on the same candidate"}[decision])]
    if counts is None:
        lines.append("Failure-mode counts: not available until the candidate's answers are labeled.")
    elif decision != "no decision":
        lines.append("Validation non-passes by failure mode (counts under 2 pooled as other):")
        lines += ["  %s: %d" % (m, n) for m, n in counts.items()] or ["  none"]
    if look2 is not None and decision != "no decision":
        lines.append(LOOK2[look2])
    return "\n".join(lines) + "\n"


def look2_line(decision, minimum_met, inc_rows, cand_rows):
    """Part C's scheduling of look 2, from look 1's result. inc_rows, cand_rows: {rubric: {"set/case": row}}."""
    if not minimum_met:
        return "if-public-repair"
    unchanged = all((inc_rows[r][k]["pass"], inc_rows[r][k]["critical"]) == (cand_rows[r][k]["pass"],
                                                                               cand_rows[r][k]["critical"])
                    for r in inc_rows for k in cand_rows[r] if k.startswith(VALIDATION + "/"))
    if unchanged:
        return "skip"
    return "runs" if decision == "rejected" else "if-mode"


def all_rows(summary):
    """{"set/case/client/arm": row} for every measured arm."""
    return dict(summary["cases"])


def check_bindings(sides, l0):
    """Refuse a decision from runs that don't belong together. sides: {(side, rubric): merged summary}."""
    for side in ("incumbent", "candidate", "look0_runs"):
        if sides[side, "original"]["run_ids"] != sides[side, "audited"]["run_ids"]:
            raise KeepError("the %s's two rubrics summarize different runs" % side)
    if sides["look0_runs", "original"]["digests"] != l0.get("summary_digests") or \
            sides["look0_runs", "audited"]["digests"] != l0.get("audited_digests") or \
            sides["look0_runs", "original"]["run_ids"] != l0.get("run_ids"):
        raise KeepError("the look 0 summaries aren't the ones the look 0 file was made from")
    ref = sides["incumbent", "original"]
    for side in ("candidate", "look0_runs"):
        other = sides[side, "original"]
        if other["settings"] != ref["settings"]:
            raise KeepError("the %s ran with different models, effort, prompts or repeats" % side)
        if other["case_hashes"] != ref["case_hashes"]:
            raise KeepError("the %s ran on different case files" % side)
    for side in ("incumbent", "candidate", "look0_runs"):
        for rubric in ("original", "audited"):
            if sides[side, rubric]["grading_prompt"] != ref["grading_prompt"]:
                raise KeepError("the %s was graded with a different grading prompt" % side)
        if sides[side, "audited"]["audited_case_hashes"] != sides["incumbent", "audited"]["audited_case_hashes"]:
            raise KeepError("the %s was graded under a different audited rubric" % side)


def resolve_ref(ref):
    """The commit a ref names, so a branch name and its SHA compare equal."""
    import pincheck  # noqa: E402
    try:
        return pincheck.git("rev-parse", "--verify", "%s^{commit}" % ref).decode().strip()
    except pincheck.PinError as e:
        raise KeepError(str(e))


def criticals(merged):
    """{"set/case"} with a critical answer in any arm or client of one merged summary."""
    return {"/".join(k.split("/")[:2]) for k, row in all_rows(merged).items() if row["critical"] > 0}


def read_ledger(path):
    """The private ledger: one JSON object per decide call, in order."""
    try:
        text = harness.private_path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError as e:
        raise KeepError("can't read the ledger: %s" % e)
    try:
        return [json.loads(line) for line in text.splitlines() if line.strip()]
    except ValueError:
        raise KeepError("the ledger is damaged; restore it before deciding")


def append_ledger(path, entry):
    with open(harness.private_path(path), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def chain(cfg, l0, l0_digest):
    """Part C compares each look against the last retained candidate. The previous record (look 0's file for
    look 1, else the latest decision's private details) fixes the incumbent, the roster and the exclusions;
    the ledger fixes which record is latest, and holds a look that reached no decision to a rerun on the
    same candidate. Returns (retained, roster, exclusions, previous digest)."""
    look = int(cfg["look"])
    prev, prev_digest = _json_digest(cfg["previous"])
    entries = read_ledger(cfg["ledger"])
    last = entries[-1] if entries else None
    if last is not None and last["decision"] == "no decision":
        if (last["look"], last["candidate"], last["previous"]) != (look, resolve_ref(cfg["candidate"]["ref"]),
                                                                    prev_digest):
            raise KeepError("the last look reached no decision: rerun the same look on the same candidate")
    elif prev_digest != (last["details"] if last else l0_digest):
        raise KeepError("the previous record isn't the latest decision")
    if look not in prev.get("next_looks", []):
        raise KeepError("look %d doesn't follow the previous record (next: %s)" % (look, prev.get("next_looks")))
    if prev.get("look") == 0:
        if prev_digest != l0_digest:
            raise KeepError("look 1's previous record must be look 0's file")
        retained = {"ref": resolve_ref(cfg["look0_ref"]), "run_ids": l0["run_ids"],
                    "digests": {"original": l0["summary_digests"], "audited": l0["audited_digests"]}}
        return retained, set(l0["roster"]), set(), prev_digest
    if prev.get("look0_digest") != l0_digest:
        raise KeepError("the previous decision was made against another look 0")
    return prev["retained"], set(prev["roster_after"]), set(prev.get("excluded_cases", [])), prev_digest


def load_diagnostic(paths, skill_hash, what):
    """A diagnostic arm's summaries (look 3's bundle arm): reported and added to the roster, never decisive."""
    out = {"cases": {}, "digests": []}
    for path in paths:
        s, digest = _json_digest(path)
        out["digests"].append(digest)
        settings = s.get("client_settings") or {}
        if any(settings.get(k) != v for k, v in PLAN_SETTINGS.items()) or s.get("skill_hash") != skill_hash:
            raise KeepError("%s: a diagnostic run doesn't match its side's skill or the plan's settings" % what)
        out["cases"].update(s.get("cases", {}))
    return out


def decide(cfg):
    """Returns (decision, details). cfg is the private config: see README."""
    l0, l0_digest = _json_digest(cfg["look0"])
    retained, roster_keys, prior_excluded, prev_digest = chain(cfg, l0, l0_digest)
    excluded = set(_json(cfg["excluded_cases"])) if cfg.get("excluded_cases") else set()
    if prior_excluded and excluded != prior_excluded:
        raise KeepError("the overlap exclusions changed after they were frozen")
    if not excluded <= set(set_cases(VALIDATION)):
        raise KeepError("an exclusion names a case outside the validation set")
    if resolve_ref(cfg["incumbent"]["ref"]) != retained["ref"]:
        raise KeepError("the incumbent isn't the last retained candidate")
    unobs = set(l0["unobservable"])
    minimum_met, counts0 = validation_minimum(l0["observable_validation"], l0["families"], l0["safety"], excluded)
    details = {"look": int(cfg["look"]), "minimum_met": minimum_met, "minimum_counts": counts0, "rubrics": {},
               "look0_digest": l0_digest, "excluded_cases": sorted(excluded), "previous": prev_digest,
               "candidate": resolve_ref(cfg["candidate"]["ref"])}
    sides = {(side, rubric): load_side(cfg[side][rubric], rubric, side)
             for side in ("incumbent", "candidate", "look0_runs") for rubric in ("original", "audited")}
    check_bindings(sides, l0)
    if sides["incumbent", "original"]["run_ids"] != retained["run_ids"] or \
            any(sides["incumbent", r]["digests"] != retained["digests"][r] for r in ("original", "audited")):
        raise KeepError("the incumbent's summaries aren't the last retained candidate's")
    for side, ref in (("incumbent", cfg["incumbent"]["ref"]), ("candidate", cfg["candidate"]["ref"]),
                      ("look0_runs", cfg["look0_ref"])):
        h, words = skill_words(ref)
        if sides[side, "original"]["skill_hash"] != h:
            raise KeepError("the %s's runs don't match the skill at its commit" % side)
        details[side + "_words"] = words
    diagnostics = {}
    for side in ("incumbent", "candidate"):
        if (cfg.get("diagnostics") or {}).get(side):
            diagnostics[side] = load_diagnostic(cfg["diagnostics"][side], sides[side, "original"]["skill_hash"], side)
    details["diagnostics"] = {side: d["cases"] for side, d in diagnostics.items()}
    if details["look"] == 1:
        # Look 0 is a look: its criticals, in any arm, name cases for look 1 onward (Part C).
        roster_keys |= criticals(sides["look0_runs", "original"]) | criticals(sides["look0_runs", "audited"])
    details["roster_used"] = sorted(roster_keys)
    invalid = []
    for (side, rubric), merged in sides.items():
        ok, bad = run_valid(merged)
        if not ok:
            invalid.append("%s %s: %s" % (side, rubric, ", ".join(bad)))
    details["invalid"] = invalid
    if invalid:
        details["decision"] = "no decision"
        return "no decision", details
    shorter = details["candidate_words"] < details["incumbent_words"]
    keep = True
    for rubric in ("original", "audited"):
        r = compare(rows(sides["incumbent", rubric]), rows(sides["candidate", rubric]),
                    rows(sides["look0_runs", rubric]), roster_keys, unobs, excluded, minimum_met)
        r["kept"] = r["keep"] and (not r["tie"] or shorter)
        details["rubrics"][rubric] = r
        keep = keep and r["kept"]
    decision = "kept" if keep else "rejected"
    details["decision"] = decision
    details["retained"] = ({"ref": details["candidate"], "run_ids": sides["candidate", "original"]["run_ids"],
                            "digests": {r: sides["candidate", r]["digests"] for r in ("original", "audited")}}
                           if keep else retained)
    # Part C: a case on any set that gives a critical answer during the looks joins the roster, in any arm.
    details["roster_after"] = sorted(roster_keys | {k for side in ("incumbent", "candidate")
                                                    for rubric in ("original", "audited")
                                                    for k in criticals(sides[side, rubric])}
                                     | {k for d in diagnostics.values() for k in criticals(d)})
    if details["look"] == 1:
        details["look2"] = look2_line(decision, minimum_met,
                                      {r: rows(sides["incumbent", r]) for r in ("original", "audited")},
                                      {r: rows(sides["candidate", r]) for r in ("original", "audited")})
    # Look 2 is optional (Part C) and skipped when the custodian reports no validation change.
    details["next_looks"] = ([3] if details.get("look2") == "skip" else [2, 3]) if details["look"] == 1 \
        else [details["look"] + 1]
    cand = rows(sides["candidate", "original"])
    details["candidate_validation_rows"] = {k: v for k, v in cand.items() if k.startswith(VALIDATION + "/")}
    return decision, details


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("roster")
    r.add_argument("--runs", nargs="+", required=True, help="retained run folders, one per set (dev and regression)")
    r.add_argument("--out", required=True)
    z = sub.add_parser("look0")
    z.add_argument("--summary", nargs="+", required=True,
                   help="look 0's outcome summaries under the original rubric, one per set")
    z.add_argument("--audited", nargs="+", required=True, help="the same runs' summaries under the audited rubric")
    z.add_argument("--roster", required=True, help="the frozen named regressions (keep.py roster)")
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
            import pincheck  # noqa: E402
            try:
                tag_hash = pincheck.release_hash(LOOK0_TAG)
            except pincheck.PinError as e:
                raise KeepError(str(e))
            out = look0(load_side(a.summary, "original", "look 0"), _json(a.families),
                        load_side(a.audited, "audited", "look 0"), _json(a.roster), tag_hash)
            harness.atomic_write(harness.private_path(a.out), json.dumps(out, indent=1, sort_keys=True))
            public = [k for k in out["unobservable"] if k.split("/")[0] in PUBLIC_SETS]
            print("unobservable development and regression cases: %s" % (", ".join(public) or "none"))
            print("validation minimum met: %s" % ("yes" if out["minimum_met"] else "no; the fallback rule applies"))
        else:
            cfg = _json(a.config)
            decision, details = decide(cfg)
            text = json.dumps(details, indent=1, sort_keys=True)
            harness.atomic_write(harness.private_path(a.out), text)
            append_ledger(cfg["ledger"], {"look": details["look"], "decision": decision, "candidate": details["candidate"],
                                          "previous": details["previous"],
                                          "details": hashlib.sha256(text.encode("utf-8")).hexdigest()})
            counts = None
            if cfg.get("modes") and decision != "no decision":
                counts = mode_counts(details["candidate_validation_rows"], _json(cfg["modes"]), _json(cfg["mode_list"]))
            sys.stdout.write(fixer_report(cfg["look"], decision, counts, details.get("look2")))
        return 0
    except KeepError as e:
        print("keep: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
