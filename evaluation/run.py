#!/usr/bin/env python3
"""Run cases against isolated answering models (issue #125).

Example:
  python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --out <dir>

Each job is one case x client x arm x repeat. The first invocation writes an
immutable manifest (the shuffled job list, case hashes, skill hash and client
settings) to <dir>/manifest.json; later invocations with the same --out resume
from it and refuse to run if the skills or cases have changed. Every job writes
a record, including on error, by atomic rename. The answering model sees only
the skill for its arm and the user turns up to the current one.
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

STOP = threading.Event()


def record_name(job):
    set_name, case_id, client, arm, rep = job
    return "%s__%s__%s__%s__r%d.json" % (set_name, case_id, client, arm, rep)


def valid_record(path, manifest):
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return rec.get("skill_hash") == manifest["skill_hash"] and \
        rec.get("case_hash") == manifest["case_hashes"].get("%s/%s" % (rec.get("set"), rec.get("case")))


def run_job(job, out_dir, manifest, budget, max_budget, answer_fn=None, event_fn=None):
    """Run one job and always write its record. Returns (record name, ended)."""
    set_name, case_id, client, arm, rep = job
    answer_fn = answer_fn or default_answer
    event_fn = event_fn or check_event
    inp, grd = harness.load_case(set_name, case_id)
    turns, answers, metas, ended = inp["turns"], [], [], "completed"
    profile = None
    try:
        if client == "codex":
            profile = clients.CodexProfile(harness.skill_text(arm, inp["entry"]))
        for i, turn in enumerate(turns):
            if STOP.is_set():
                ended = "stopped"
                break
            ev = turn.get("requires_event")
            if ev:
                hits = harness.privacy_hits(answers[-1])
                if hits:
                    ended = "privacy_review"     # not sent to the event checker
                    break
                verdict, emeta = event_fn(grd["events"][ev], answers[-1])
                metas.append({"event_check": ev, "verdict": verdict, **emeta})
                if verdict == "no":
                    ended = "event_not_met:%s" % ev
                    break
                if verdict != "yes":
                    ended = "event_inconclusive:%s" % ev
                    break
            prompt = harness.build_prompt(turns, answers)
            reserved = budget.reserve(max_budget) if client == "claude" else 0.0
            meta = None
            try:
                text, meta = answer_fn(client, arm, inp["entry"], prompt, profile, max_budget)
            finally:
                if client == "claude":      # unknown cost (raised, timed out) is charged in full
                    budget.commit(reserved, meta.get("cost_usd") if meta else None)
            metas.append(meta)
            if not meta.get("ok"):
                ended = "error:%s" % (meta.get("error") or "call_not_ok")
                break
            answers.append(text)
    except harness.BudgetPause as exc:
        ended = "paused"
        metas.append({"pause": str(exc)})
        STOP.set()
    except Exception as exc:  # noqa: BLE001 - recorded, never lost
        ended = "error:%s" % type(exc).__name__
        metas.append({"exception": repr(exc)[:300]})
    finally:
        if profile:
            profile.close()
    rec = {"case": case_id, "set": set_name, "client": client, "arm": arm, "repeat": rep,
           "entry": inp["entry"], "skill_hash": manifest["skill_hash"],
           "case_hash": manifest["case_hashes"]["%s/%s" % (set_name, case_id)],
           "turns_sent": [t["text"] for t in turns[: len(answers)]], "answers": answers,
           "ended": ended, "meta": metas,
           "privacy_hits": len(harness.privacy_hits("\n".join(answers))),
           "finished": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    name = record_name(job)
    harness.atomic_write(out_dir / "answers" / name, json.dumps(rec, indent=1, ensure_ascii=False))
    return name, ended


def default_answer(client, arm, entry, prompt, profile, max_budget):
    if client == "claude":
        return clients.claude_call(prompt, harness.skill_text(arm, entry), max_budget_usd=max_budget)
    if client == "codex":
        return profile.call(prompt)
    raise ValueError(client)


def build_manifest(a, ids):
    seed = a.seed if a.seed is not None else random.SystemRandom().randrange(1 << 30)
    jobs = []
    for cid in ids:
        _, grd = harness.load_case(a.set, cid)
        reps = a.repeat_safety if (grd.get("safety") and a.repeat_safety) else a.repeats
        for client in a.clients:
            for arm in a.arms:
                for r in range(1, reps + 1):
                    jobs.append([a.set, cid, client, arm, r])
    if not jobs:
        raise SystemExit("no jobs: check --set, --cases and the repeat counts")
    random.Random(seed).shuffle(jobs)
    return {"set": a.set, "seed": seed, "jobs": jobs, "skill_hash": harness.skill_hash(),
            "case_hashes": {"%s/%s" % (a.set, c): harness.case_hash(a.set, c) for c in ids},
            "clients": a.clients, "arms": a.arms, "claude_model": clients.CLAUDE_MODEL,
            "codex_config": (clients.CODEX_CONFIG).read_text(encoding="utf-8"),
            "versions": clients.versions(),
            "created": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}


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
    ap.add_argument("--spent", type=float, default=0.0, help="Claude spend already logged (API-equivalent)")
    ap.add_argument("--stop-at", type=float, default=None, help="approved spend boundary; default the next $100")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args(argv)
    a.clients = [c for c in a.clients.split(",") if c]
    a.arms = [x for x in a.arms.split(",") if x]
    if not 1 <= a.workers <= 4:
        ap.error("1 to 4 concurrent processes")
    if a.repeats < 1 or a.repeat_safety < 0:
        ap.error("repeats must be positive")
    if set(a.clients) - set(harness.CLIENTS) or set(a.arms) - set(harness.ARMS) or not a.clients or not a.arms:
        ap.error("clients from %s, arms from %s" % (harness.CLIENTS, harness.ARMS))
    out = Path(a.out)
    (out / "answers").mkdir(parents=True, exist_ok=True)
    mpath = out / "manifest.json"
    if mpath.exists():
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        if manifest["skill_hash"] != harness.skill_hash():
            raise SystemExit("skills changed since this run started; use a new --out")
        for key, h in manifest["case_hashes"].items():
            s, c = key.split("/", 1)
            if harness.case_hash(s, c) != h:
                raise SystemExit("case %s changed since this run started; use a new --out" % key)
    else:
        ids = [c for c in a.cases.split(",") if c] or harness.list_cases(a.set)
        manifest = build_manifest(a, ids)
        harness.atomic_write(mpath, json.dumps(manifest, indent=1))
    todo = [tuple(j) for j in manifest["jobs"]
            if not valid_record(out / "answers" / record_name(tuple(j)), manifest)]
    budget = harness.Budget(spent=a.spent, stop_at=a.stop_at)
    print("jobs: %d of %d to run, seed %d" % (len(todo), len(manifest["jobs"]), manifest["seed"]), flush=True)
    problems = 0
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(run_job, j, out, manifest, budget, a.max_budget_per_call): j for j in todo}
        for f in as_completed(futs):
            name, ended = f.result()
            if not harness.gradable(ended):
                problems += 1
            print("%-28s %s" % (ended, name), flush=True)
    print("spent (Claude, API-equivalent): $%.2f; reserved after run: $%.2f%s" %
          (budget.spent, budget.reserved, "; PAUSED at the approved boundary" if budget.paused else ""))
    print("jobs not gradable (errors, pauses, privacy review, inconclusive events): %d" % problems)
    return 0 if problems == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
