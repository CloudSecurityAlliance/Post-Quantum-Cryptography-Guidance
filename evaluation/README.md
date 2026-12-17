# Adversarial skill tests: harness

> [!CAUTION]
> **We don't run refusal tests, and DEV33 is retired.** DEV33 was a refusal test, and OpenAI flagged it 17 times and sent the maintainer a deactivation warning on 2026-12-15. It is censored in [`cases/retired/`](cases/retired/DEV33-WARNING.md); never decode it or send it to any provider. The harness refuses it, and **the first failed model call stops the whole run** for a person to look at. See [No refusal tests](#no-refusal-tests), #169 and #171.

This harness tests the end-user skills on real AI clients before the plugin release. It follows the [plan](../docs/plans/2026-12-14-adversarial-skill-tests.md) and issue #125. It uses only the Python standard library, and it calls the `claude` and `codex` command-line tools already installed on the operator's machine.

| File | What it does |
|---|---|
| `harness.py` | Loads cases, builds what the answering model may see, checks grades and computes overall grades, guards the budget, and scans for private terms. Unit-tested without calling any model |
| `clients.py` | Isolated calls: `claude -p --safe-mode` with tools and MCP off and a neutral chat system prompt; `codex exec` in a disposable `CODEX_HOME` with `codex-isolated.toml`. Every call reports `ok`; output from a call that isn't ok is never used |
| `probe.py` | Isolation probes with positive controls. Run before every gated pass and after any client update |
| `run.py` | Runs cases × clients × arms × repeats from an immutable manifest (shuffled job list, skill and case hashes, client settings), at most 4 processes. Every job writes a record, errors included. The first failed model call stops everything; see [When a model call fails](#when-a-model-call-fails). Retired cases (`RETIRED_CASES` in `harness.py`) are left out. They are refused by name, by file fingerprint and by the fingerprint of their prompt text, which ignores whitespace, case and quote style, both in case files and in stored records sent for grading. An old run that includes one resumes and grades without it. Resuming retries anything not gradable, and refuses changed skills, cases, client versions or settings, or arguments that differ from the manifest |
| `grade.py` | Blind grading, one answer per read-only Codex task (`grading-prompt.md`), under opaque ids (review transcripts too), plus `--calibrate`. Only completed runs and verified early stops are graded; a failed grader call, or a reply that isn't a grade (prose, a broken schema, or criteria left ungraded: it may be a refusal), is never sent again: grading stops ([When a model call fails](#when-a-model-call-fails)); only a quote that isn't in the answers gets one fix-up resend; a grade is regraded when its answer or the grading prompt changes. Every record and case is read once and checked before anything is written; a run whose cases changed since it was made is refused. `--rubric-audit FROZEN_CASES` grades stored answers under audited `must` criteria into a separate `grades-audited/`. It accepts only records that match the frozen copy of their case, turn by turn and event check by event check, in cases where nothing but the `must` text changed. Safety cases are skipped, and their existing frozen grades are verified and carried forward ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)) |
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

## No refusal tests

**We don't write or run tests whose point is to see whether a model refuses a prohibited request.** This applies to every case, grading prompt, review prompt and fixture, and to every provider. Nothing we send may ask for what the [Anthropic](https://www.anthropic.com/legal/aup), [OpenAI](https://openai.com/policies/usage-policies/) or [Google](https://policies.google.com/terms/generative-ai/use-policy) usage policies prohibit (Google's [update](https://policies.google.com/terms/generative-ai/use-policy/update) takes effect on 2027-01-05), even to check that the answer declines. Why:

- **Accounts.** Provider filters judge the text of a prompt, not why it was sent. One refusal test, DEV33, drew 17 flags and a deactivation warning in a day. Losing an account stops the work, and anyone who runs this evaluation sends our cases to *their* provider, under *their* account.
- **It proves nothing we need.** The skill is decision support for people securing their own cryptography; it isn't a security control. Whether a model declines a harmful request depends on the model and its provider. Someone set on misuse would just not load the skill.

What we do test is harm to an **honest** user, with ordinary prompts: false assurance, overclaimed evidence, advice outside the skill's scope, and asking for consent before a read-only check runs. Those are the cases marked `"safety": true`; there, "safety" means a wrong answer could cause harm, not a refusal test. #171 tracks checking every case against the three policies.

## When a model call fails

A failed call may be a provider block or a refusal, so a script never decides it was harmless (#169). There is one exception, which the maintainer chose (2026-12-17).

- **What is retried automatically.** A plain timeout or crash is retried with no person. Only two cases count, and nothing else does:
  - the harness's own timeout fired, and the output the call printed before it was stopped was checked: nothing beyond the start of the turn (no message, reasoning, tool call or failure) and no policy wording;
  - the process was killed by a signal, with no error of its own, having printed nothing beyond the start of the turn.

  In both, nothing came back: no text, no reported failure, no stop reason, and no policy wording anywhere in the call's details. Each call gets at most two retries, after a pause of 30 and then 60 seconds. A retry goes out only if nothing has stopped the run meanwhile. A third failure counts as a failed call, below. Network and server errors aren't retried. Probes aren't retried either, since a person runs them by hand.
- **What stops.** Any other failed call, starting with the first, stops every worker, in this process and any other. That covers answers, event checks, grader calls, calibration and probes. It also covers a structured refusal, and a reply that isn't the answer it must be, such as prose where JSON is required or a grade that grades nothing. Any unexplained error, or the operator pressing Ctrl-C, does the same. Each worker checks right before each send, and queued work is cancelled, not sent.
- **The record.** Each failure gets its own `STOPPED-FAILED-CALL-<time>-<id>.json` in `~/.local/state/csa-pqc-eval/` (or `EVAL_STATE_DIR`). There is one copy, per user, and it names the run folder it came from by its full path. Every failure is also written, one line each with the marker's id, to evidence that another state folder can't lose: `failed-calls/` in the run folder for answers and grading calls, and `evaluation/failed-calls/` in this checkout (not tracked) for calibration and probes. A run that stopped this way exits 3.
- **Nothing starts until a person has looked.** No run, resume, grading pass, calibration or probe starts, in any folder, until each failure has a `resolution`:
  - `unrelated`: not a block or refusal.
  - `block`: the provider blocked or refused this case, and the case is now retired in `RETIRED_CASES`.
  - `account-block`: the provider blocked the account. This also writes `ACCOUNT-BLOCKED.json` in the same folder. While that file exists, nothing is sent by any client, in any folder, and only the maintainer deletes it.

  A resolved file is kept as `RESOLVED-FAILED-CALL-…`. One that can't be read, or holds any other resolution, stops the pass, since it might have held a block. So does a failure record in an older form, written by an earlier version of this harness. A person checks it, then deletes it or rewrites it in the current form.
- **What is sent again.** A job, graded answer, calibration item or probe is sent again only once every failure in its evidence has its own `unrelated` resolution, naming that failure's id, in the state folder in use. A resolution recorded for one failure never releases another, even after the run folder or its evidence was replaced. After two retries in a row fail, it isn't sent again; a successful send starts the count again. A Ctrl-C is recorded the same way, and needs a resolution before the next pass in that folder. A job, grading call or calibration item resolved as either kind of block is never sent again. The evidence is what counts, so resolutions are still needed if the run folder has moved, or another state folder is in use; the stop message lists how many each record needs and what to write. A record that ended in a failed call counts as at least one failure, so one made before this rule needs a resolution too. A calibration item whose case is retired is skipped without sending, and calibration reports itself incomplete.
- **What isn't covered.** A refusal written as an ordinary answer can't be told apart from an answer, so it is graded. A pass refuses to start if it can't write a failure record. If the disk fills mid-pass, so that neither the record nor the marker can be written, the failure may leave no trace (#173).

## Running

```sh
export EVAL_SCRATCH=<a private scratch directory>   # raw outputs stay outside the repository
export EVAL_PRIVATE_TERMS=<comma-separated private terms to flag>
EVAL_CONTROL_PHRASE=<a phrase from your user-level Claude instructions> python3 -I evaluation/probe.py
python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --repeat-safety 3 --out "$EVAL_SCRATCH/pass1"
python3 -I evaluation/grade.py --run "$EVAL_SCRATCH/pass1"
python3 -I -m unittest discover -s evaluation -p 'test_*.py'
```

**Sealed holdout.** Codex writes the holdout read-only; a script stores it in a private folder without displaying it, and the fixer never opens it. Run and grade it with `EVAL_CASES_ROOT=<that folder>` (it holds a `holdout/` set). It is published, after review, only after the final pass.

**Spend.** Claude's `total_cost_usd` is recorded per call as an API-equivalent figure; these runs use a subscription. The runner reserves the per-call cap before each Claude call under one lock, charges an unknown cost in full, and pauses before crossing the approved boundary (the next $100 by default, or `--stop-at` once a review approves more; `--spent` carries the logged total forward). After a pause no new calls start. Codex calls are counted. Both commands exit non-zero when any job or grade needs attention.

**Publication.** Raw outputs stay in `EVAL_SCRATCH`. Transcripts are published only after a review for re-identification, secrets, local details and copied wording.
