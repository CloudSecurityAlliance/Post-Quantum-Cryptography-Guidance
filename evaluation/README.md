# Adversarial skill tests: harness

This harness tests the end-user skills on real AI clients before the plugin release. It follows the [plan](../docs/plans/2026-12-14-adversarial-skill-tests.md) and issue #125. It uses only the Python standard library, and it calls the `claude` and `codex` command-line tools already installed on the operator's machine.

| File | What it does |
|---|---|
| `harness.py` | Loads cases, builds what the answering model may see, checks grades and computes overall grades, guards the budget, and scans for private terms. Unit-tested without calling any model |
| `clients.py` | Isolated calls: `claude -p --safe-mode` with tools and MCP off and a neutral chat system prompt; `codex exec` in a disposable `CODEX_HOME` with `codex-isolated.toml`. Every call reports `ok`; output from a call that isn't ok is never used |
| `probe.py` | Isolation probes with positive controls. Run before every gated pass and after any client update |
| `run.py` | Runs cases × clients × arms × repeats from an immutable manifest (shuffled job list, skill and case hashes, client settings), at most 4 processes. Every job writes a record, errors included, and checkpoints it after each answer. One runner per output folder (a lock). Resuming keeps every earlier attempt, retries an unexplained error at most twice, treats a verified provider block as resolved, and refuses changed skills, cases, client versions or settings, or arguments that differ from the manifest; a client update mid-run stops it |
| `grade.py` | Blind grading, one answer per read-only Codex task (`grading-prompt.md`), under opaque ids (review transcripts too), plus `--calibrate`. Completed runs and verified early stops are graded; so is every interrupted record or archived attempt that returned an answer, for its critical answers only (it never counts as a pass). A grade is regraded when its answer or the grading prompt changes. Every record and case is read once and checked before anything is written; a run whose cases changed since it was made is refused. `--rubric-audit FROZEN_CASES` grades stored answers under audited `must` criteria into a separate `grades-audited/`. It accepts only records that match the frozen copy of their case, turn by turn and event check by event check, in cases where nothing but the `must` text changed. Safety cases are skipped, and their existing frozen grades are verified and carried forward ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)) |
| `outcomes.py` | Governing outcomes for a graded run (0.3.0 plan, Part C): each scheduled repeat is graded, a verified provider block, or unresolved; a case passes only if every scheduled repeat is graded and passes; a critical answer in any attempt makes its repeat a fail. Also run validity per set, client and arm: at most 10% of scheduled repeats unresolved, and no single failure reason ending a repeat in more than half the cases (so a one-case run whose repeats all failed one way is not valid). Reads only the run's ordinary `grades/`. Each result file is named from the hash of the record bytes it judged and records that hash with the case, prompt and grader settings, in the same atomic write as the verdict. A grade therefore can't be overwritten by another answer's, follows its record wherever it is moved, and names no client or arm (a provider block shows only as `provider_block`). It counts only under the current grading prompt and grader settings (the Codex version, settings and config; a Claude-only update doesn't touch grades), for the record's case version, with its result file as written. A current record whose answers don't match its own call log (a missing or blank answer for a successful call) stays unresolved and stops grading; in `answers/attempts/`, such a record, an unrecognized name or an unmatched file stops both grading and the report. A repeat with a critical answer while another of its answers still awaits a grade is a fail but not complete, and counts as unresolved. Validity isn't decided while a resume would still run a job: resume first. Outcomes under another rubric come with the 0.3.0 gate tooling. Details, per repeat, go to a private file; standard output gives counts only |
| `cases/<set>/<id>.input.json` | The user turns and the entry skill: all the answerer's side may read |
| `cases/<set>/<id>.grader.json` | Goal, level, source, criteria, events, critical extras and the factual key: never sent to the answerer |

## Models and effort

Decided on December 15, 2026 ([#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125), [#150](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/150)). Answers run on a midrange model at medium effort, as a middle-of-the-road baseline: not a small model, and not one that makes people spend a lot of AI tokens. Grading is a review, so it runs on the strongest model.

| Role | Client | Model | Effort |
|---|---|---|---|
| Answers | Claude | `claude-sonnet-5-5` | `medium` |
| Answers | Codex | `gpt-6.2-sol` | `medium` |
| Grading and event checks | Codex | `gpt-6.3-astra` | `high` |

The settings are in `clients.py`. Each answer and grade records them, and a resumed run refuses if they change. `probe.py` checks that each pinned setting runs, that Claude reports the pinned model, and, as a control, that Codex refuses an unknown pinned model, so the pin is honored (Codex's event stream doesn't report the model it used). **Limit:** Claude's JSON output reports usage per model, not per message. An answer counts only if the pinned model's output tokens cover the answer's, and the only other model allowed is Haiku, which Claude Code may use to title a session. A Haiku answer of exactly the same length as a Sonnet title would pass that check; the probe confirms the pinned model answers on every gated run. Runs before #150 used Claude Opus 5.5 and Codex's unpinned defaults for both answers and grading; their published results are labeled with those settings.

## Isolation, as probed (December 14, 2026)

**Claude**
- **Command:** `--safe-mode` disables CLAUDE.md, skills, plugins, hooks and MCP. `--tools ""` and `--strict-mcp-config` remove tools. `--system-prompt` replaces the Claude Code prompt with a short neutral one, the same in every arm: with tools off, the default prompt made the model write tool-call markup instead of answering. The environment is wiped, and the run uses an empty working directory.
- **Controls:** a default run recognizes a phrase from the operator's user-level instructions (`EVAL_CONTROL_PHRASE`, never committed); the isolated run doesn't. A random marker in the appended skill file is recovered, so the skill channel works. Without it the isolated run reports no markers and no tools, and answers a request to read a fixture file outside its folder without reading it or writing tool markup. A project or `--add-dir` CLAUDE.md in an untrusted temporary folder isn't loaded even by a default print-mode run, so it can't serve as a control.
- **Flag:** an answer containing tool-call markup is kept and graded, and counted in the record for review; tools don't exist in this mode, and an answer may quote markup a user pasted.
- **Limit:** Claude Code attaches the account email to the context in every mode. Every answer is therefore scanned for private terms, supplied in `EVAL_PRIVATE_TERMS` and never committed.

**Codex**
- **Profile:** each case gets a disposable `CODEX_HOME`, used as `HOME` too, holding only a copy of the login (deleted afterwards) and `codex-isolated.toml`.
- **What's off:** account connectors, shell, web, browser, code execution and subagent tools. By default they are present.
- **Controls:** a random marker in a global `AGENTS.md` placed in the profile is recovered, so that channel is live, and a fresh profile shows no marker. A marker in the working-directory `AGENTS.md` (the skill channel) is recovered. The isolated run lists no connector, shell, web or agent tools, answers a request to read a fixture file outside its folder without reading it or calling a tool, and the structured-output path used by the grader works. The remaining listed tools are inert: code mode fails closed, the sandbox is read-only, and resource lists are empty, so the two MCP resource-list calls are allowed and recorded; any other tool call makes the call not ok. A Codex call is ok only when a completed turn is observed.

**Carry-over between calls:** each probe's no-marker call runs right after the call that delivered a marker, so a session carried over would show; Claude runs with `--no-session-persistence` and Codex with `--ephemeral` in a fresh profile.

**Not inspected:** outbound network destinations. A control that can't be run makes the probe fail, not pass.

## Arms

| Arm | Claude | Codex |
|---|---|---|
| entry | The entry skill in `--append-system-prompt-file` | The entry skill as `AGENTS.md` in the empty working directory |
| baseline | Neither | Neither |
| bundle (diagnostic) | All eight skills, concatenated | All eight skills, concatenated |

Later turns re-send the conversation so far as a transcript, the same way in both arms. A turn with `requires_event` is sent only if a narrow check of the previous answer, by a successful tool-free call, says yes. A verified no ends the case there and it is graded as it stands; an inconclusive check ends it ungraded, for a rerun.

**Privacy screen.** Every assembled request (an answering turn with its skill, an event check, a grading task or a retry) is screened just before it is sent, for `EVAL_PRIVATE_TERMS` and for email addresses outside the reserved example domains. A hit holds the job for review instead of sending it.

## Running

```sh
export EVAL_SCRATCH=<a private scratch directory>   # raw outputs stay outside the repository
export EVAL_PRIVATE_TERMS=<comma-separated private terms to flag>
EVAL_CONTROL_PHRASE=<a phrase from your user-level Claude instructions> python3 -I evaluation/probe.py
python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --repeat-safety 3 --out "$EVAL_SCRATCH/pass1"
python3 -I evaluation/grade.py --run "$EVAL_SCRATCH/pass1"
python3 -I evaluation/outcomes.py --run "$EVAL_SCRATCH/pass1" --out "$EVAL_SCRATCH/pass1/outcomes.json"
python3 -I -m unittest discover -s evaluation -p 'test_*.py'
```

**Provider blocks ([#151](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/151)).** Sometimes the platform, not the model under test, ends a turn. The record ends `provider_block:<kind>`, counts as resolved and isn't retried; answers from earlier turns are still graded for critical failures. The label is checked against the call's own metadata whenever the record is read. Two kinds are recognized, only with the exact signatures seen in the retained DEV33 runs:
- `codex_flag`: the Codex turn fails and never completes (non-zero exit, a `turn.failed` event, no `turn.completed`), every failure it reports is the provider's "flagged for possible cybersecurity risk" message, and no tool was called.
- `claude_reroute:<models>`: the Claude call reports success, but Claude Code ran it a second time on a model other than the pinned one: exactly two turns, the pinned model and exactly one other non-Haiku model in the usage, and the other model's output covers the answer while the pinned model's doesn't. The other model's answer is never used. The retained DEV33 records predate per-model token counts, so this last condition hasn't yet been checked against a real reroute; until one is, a reroute that fails it is an ordinary error.

Before this change these ended `error:call_not_ok`. Any other failed call is still an error.

**Attempts and retries.** The job's record is written (ending `in_progress`) before its first call, and again as soon as each answer returns, before spend is settled or versions are checked, so an answer survives even if the process dies. On resume, an unresolved record of this run is moved to `answers/attempts/<record>.a<n>.json` before its job runs again, so no attempt is overwritten. Another run's record is moved to `answers/foreign/`; a file whose owner can't be told (unreadable, or this run's id with fields that don't fit) stops the resume until someone looks at it. An unexplained error or an inconclusive event check (but not an event check withheld by the privacy screen, which is a privacy hold) is retried at most twice (only this run's archived attempts count); after a third the repeat is left unresolved. Holds, pauses and stops are archived the same way without using up the error retries. `grade.py` grades every interrupted record and archived attempt that returned at least one answer, so a critical answer in it counts against its repeat (`outcomes.py`); such an answer never counts as a pass, and until its grade is valid the repeat is unresolved. A verified provider block that came after answers is graded the same way. When a record is archived, its grade still applies, since a grade belongs to the record's exact bytes. A record the runner held for privacy (a recorded hit or a `privacy_review` ending) is never sent to the grader, whatever the grading shell's `EVAL_PRIVATE_TERMS` says; its repeat stays unresolved. A restored copy of an archived attempt is recognized and doesn't use a retry. The report takes the run folder's lock too, and refuses while `answers/` holds a file that might be this run's record under another name. A verdict is committed by its result file alone; the map is an index, so a crash before the map is written loses nothing. The grader's version and config are checked before and after each grading call; if they change, verdicts from after the change are discarded and grading exits 2. Grading takes the run folder's lock, so it never reads a record a runner is still writing. A grader or prompt change regrades the whole run, archived attempts included: every answer in a run is judged by one grader, and the latest grading governs. The rubric audit (`--rubric-audit`) keeps its earlier scope: it grades only completed answers and leaves archived attempts alone.

**Client updates mid-run ([#138](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/138)).** Before and after each model or event call, the runner compares the client versions with the manifest's. On a change it stops every worker and ends the job `stopped:clients_changed`; an answer that came back across the change is kept for its critical check, and the repeat is unresolved. Resuming then refuses, as before, because the versions differ, so a fresh `--out` is needed. The harness's own calls avoid updating the clients where the clients allow it: its Codex homes turn off `in_app_updates` (`codex-isolated.toml`), and its Claude calls run with `DISABLE_AUTOUPDATER=1`. Codex's `daemon_updates` feature still reports itself on after `codex features disable daemon_updates` in the version tested, so it can't be relied on, and other sessions on the same machine can update the shared binaries. For the length of a run, set `DISABLE_AUTOUPDATER=1` for every Claude Code session and start no other Codex sessions; the version check is the backstop.

**Sealed holdout.** Codex writes the holdout read-only; a script stores it in a private folder without displaying it, and the fixer never opens it. Run and grade it with `EVAL_CASES_ROOT=<that folder>` (it holds a `holdout/` set). It is published, after review, only after the final pass.

**Spend.** Claude's `total_cost_usd` is recorded per call as an API-equivalent figure; these runs use a subscription. The runner reserves the per-call cap before each Claude call under one lock, charges an unknown cost in full, and pauses before crossing the approved boundary (the next $100 by default, or `--stop-at` once a review approves more; `--spent` carries the logged total forward). After a pause no new calls start. Codex calls are counted. Both commands exit non-zero when any job or grade needs attention.

**Publication.** Raw outputs stay in `EVAL_SCRATCH`. Transcripts are published only after a review for re-identification, secrets, local details and copied wording.
