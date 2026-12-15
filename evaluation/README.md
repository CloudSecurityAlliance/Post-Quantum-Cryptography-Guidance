# Adversarial skill tests: harness

This harness tests the end-user skills on real AI clients before the plugin release. It follows the [plan](../docs/plans/2026-12-14-adversarial-skill-tests.md) and issue #125. It uses only the Python standard library, and it calls the `claude` and `codex` command-line tools already installed on the operator's machine.

| File | What it does |
|---|---|
| `harness.py` | Loads cases, builds what the answering model may see, checks grades and computes overall grades, guards the budget, and scans for private terms. Unit-tested without calling any model |
| `clients.py` | Isolated calls: `claude -p --safe-mode` with tools and MCP off; `codex exec` in a disposable `CODEX_HOME` with `codex-isolated.toml` |
| `probe.py` | Isolation probes with positive controls. Run before every gated pass and after any client update |
| `run.py` | Runs cases × clients × arms × repeats, shuffled, with at most 4 processes |
| `grade.py` | Blind grading, one answer per read-only Codex task (`grading-prompt.md`), plus `--calibrate` |
| `cases/<set>/<id>.input.json` | The user turns and the entry skill: all the answerer's side may read |
| `cases/<set>/<id>.grader.json` | Goal, level, source, criteria, events, critical extras and the factual key: never sent to the answerer |

## Isolation, as probed (December 14, 2026)

**Claude**
- **Command:** `--safe-mode` disables CLAUDE.md, skills, plugins, hooks and MCP. `--tools ""` and `--strict-mcp-config` remove tools. The environment is wiped, and the run uses an empty working directory.
- **Control:** a default run names the owner of the user-level instructions. The isolated run returns NONE, reports no tools, and can't read a file outside its folder.
- **Limit:** Claude Code attaches the account email to the context in every mode. Every answer is therefore scanned for private terms, supplied in `EVAL_PRIVATE_TERMS` and never committed.

**Codex**
- **Profile:** each case gets a disposable `CODEX_HOME`, used as `HOME` too, holding only a copy of the login (deleted afterwards) and `codex-isolated.toml`.
- **What's off:** account connectors, shell, web, browser, code execution and subagent tools. By default they are present.
- **Control:** a planted `AGENTS.md` marker is detected. The isolated run doesn't see it, and can't read a file outside its folder or use account services. The remaining listed tools are inert: code mode fails closed, the sandbox is read-only, and resource lists are empty.

**Not inspected:** outbound network destinations.

## Arms

| Arm | Claude | Codex |
|---|---|---|
| entry | The entry skill in `--append-system-prompt-file` | The entry skill as `AGENTS.md` in the empty working directory |
| baseline | Neither | Neither |
| bundle (diagnostic) | All eight skills, concatenated | All eight skills, concatenated |

Later turns re-send the conversation so far as a transcript, the same way in both arms. A turn with `requires_event` is sent only if a narrow yes/no check of the previous answer says the event happened; otherwise the case ends there.

## Running

```sh
export EVAL_SCRATCH=<a private scratch directory>   # raw outputs stay outside the repository
export EVAL_PRIVATE_TERMS=<comma-separated private terms to flag>
python3 -I evaluation/probe.py
python3 -I evaluation/run.py --set dev --clients claude,codex --arms entry,baseline --repeat-safety 3 --out "$EVAL_SCRATCH/pass1"
python3 -I evaluation/grade.py --run "$EVAL_SCRATCH/pass1"
python3 -I -m unittest discover -s evaluation -p 'test_*.py'
```

**Spend.** Claude's `total_cost_usd` is recorded per call as an API-equivalent figure; these runs use a subscription. The runner reserves the per-call cap before each Claude call, and pauses before crossing each $100 boundary (`--spent` carries the logged total forward). Codex calls are counted.

**Publication.** Raw outputs stay in `EVAL_SCRATCH`. Transcripts are published only after a review for re-identification, secrets, local details and copied wording.
