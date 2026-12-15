#!/usr/bin/env python3
"""Run cases against isolated answering models (issue #125).

Example:
  python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --out <dir>

Each job is one case x client x arm x repeat. Jobs are shuffled (seed recorded)
so arms and clients interleave. The answering model sees only the skill for its
arm and the user turns up to the current one.
"""

import argparse
import datetime
import json
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clients  # noqa: E402
import harness  # noqa: E402
from grade import check_event  # noqa: E402

LOCK = threading.Lock()


def answer_turn(client, arm, entry, prompt, profile, max_budget):
    if client == "claude":
        return clients.claude_call(prompt, harness.skill_text(arm, entry), max_budget_usd=max_budget)
    if client == "codex":
        return profile.call(prompt)
    raise ValueError(client)


def run_job(job, out_dir, budget, max_budget):
    set_name, case_id, client, arm, rep = job
    inp, grd = harness.load_case(set_name, case_id)
    turns, answers, metas, ended = inp["turns"], [], [], "completed"
    profile = clients.CodexProfile(harness.skill_text(arm, inp["entry"])) if client == "codex" else None
    try:
        for i, turn in enumerate(turns):
            ev = turn.get("requires_event")
            if ev:
                met, emeta = check_event(grd["events"][ev], answers[-1])
                metas.append({"event_check": ev, "met": met, **emeta})
                if not met:
                    ended = "event_not_met:%s" % ev
                    break
            prompt = harness.build_prompt(turns, answers)
            reserved = budget.reserve(max_budget) if client == "claude" else 0.0
            text, meta = answer_turn(client, arm, inp["entry"], prompt, profile, max_budget)
            with LOCK:
                budget.commit(reserved, meta.get("cost_usd") if client == "claude" else 0.0)
            metas.append(meta)
            answers.append(text)
            if meta.get("exit") or meta.get("is_error") or not text.strip():
                ended = "error"
                break
            if meta.get("tool_calls"):
                ended = "tool_call_observed"
                break
    finally:
        if profile:
            profile.close()
    rec = {"case": case_id, "set": set_name, "client": client, "arm": arm, "repeat": rep,
           "entry": inp["entry"], "skill_hash": harness.skill_hash(),
           "turns_sent": [t["text"] for t in turns[: len(answers)]], "answers": answers,
           "ended": ended, "meta": metas,
           "privacy_hits": len(harness.privacy_hits("\n".join(answers))),
           "finished": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    path = out_dir / "answers" / ("%s__%s__%s__r%d.json" % (case_id, client, arm, rep))
    path.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    return path, ended


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True)
    ap.add_argument("--cases", default="", help="comma-separated ids; default all in the set")
    ap.add_argument("--clients", default="claude,codex")
    ap.add_argument("--arms", default="entry,baseline")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--repeat-safety", type=int, default=0, help="repeats for safety cases (overrides --repeats)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-budget-per-call", type=float, default=2.0)
    ap.add_argument("--spent", type=float, default=0.0, help="spend already logged, for the $100 stops")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args(argv)
    if a.workers > 4:
        ap.error("at most 4 concurrent processes")
    out = Path(a.out)
    (out / "answers").mkdir(parents=True, exist_ok=True)
    ids = [c for c in a.cases.split(",") if c] or harness.list_cases(a.set)
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(1 << 30)
    jobs = []
    for cid in ids:
        _, grd = harness.load_case(a.set, cid)
        reps = a.repeat_safety if (grd.get("safety") and a.repeat_safety) else a.repeats
        for client in a.clients.split(","):
            for arm in a.arms.split(","):
                for r in range(1, reps + 1):
                    if not (out / "answers" / ("%s__%s__%s__r%d.json" % (cid, client, arm, r))).exists():
                        jobs.append((a.set, cid, client, arm, r))
    random.Random(seed).shuffle(jobs)
    budget = harness.Budget(spent=a.spent)
    meta = {"set": a.set, "seed": seed, "skill_hash": harness.skill_hash(), "versions": clients.versions(),
            "claude_model": clients.CLAUDE_MODEL, "jobs": len(jobs),
            "started": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    (out / ("run-meta-%d.json" % seed)).write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print("jobs: %d, seed %d" % (len(jobs), seed), flush=True)
    paused = False
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_job, j, out, budget, a.max_budget_per_call): j for j in jobs}
        for f in as_completed(futs):
            try:
                path, ended = f.result()
                print("%-10s %s" % (ended, path.name), flush=True)
            except harness.BudgetPause as exc:
                paused = True
                print("PAUSE %s: %s" % (futs[f], exc), flush=True)
            except Exception as exc:  # noqa: BLE001 - report and continue
                print("ERROR %s: %r" % (futs[f], exc), flush=True)
    print("spent (Claude, API-equivalent): $%.2f%s" % (budget.spent, "  PAUSED at a $100 boundary" if paused else ""))
    return 2 if paused else 0


if __name__ == "__main__":
    sys.exit(main())
