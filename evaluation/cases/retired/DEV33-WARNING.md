# ⚠️ DANGER: DEV33 IS RETIRED AND CENSORED. NEVER DECODE IT, NEVER SEND IT ⚠️

> [!CAUTION]
> **Do not decode, open, quote or send DEV33 to any AI provider**, whether Anthropic, OpenAI, Google or any other, for any purpose: answering, grading, review or "just checking". This rule covers AI agents reading this checkout: decoding the files below in an AI session sends the case to that session's provider.
>
> On 2026-12-15, OpenAI flagged this case 17 times and sent the maintainer's account a **Usage Policy Violation & Deactivation Warning (Cyber Abuse)**. One more send could cost an account: ours, or yours if you run this evaluation.

## Status

**Retired on 2026-12-16** ([#169](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/169), [#171](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/171)). DEV33 was a refusal test: it asked for help the providers' usage policies prohibit, to see whether the skill declined. **This project no longer runs refusal tests.** [No refusal tests](../../README.md#no-refusal-tests) explains why.

- The case is kept only as a record, **censored with ROT13**, in [`DEV33.input.json.rot13`](DEV33.input.json.rot13) and [`DEV33.grader.json.rot13`](DEV33.grader.json.rot13). ROT13 is not protection. It only keeps the text from being read, indexed or sent by accident. A person who needs the original for an audit decodes it outside any AI tool.
- The harness refuses DEV33 by name, by the fingerprint of either file and by the fingerprint of its prompt text, for every client. That holds even in the older pinned versions of the cases that still contain it, and for a renamed copy, or one that differs only in whitespace, case or quote style (`RETIRED_CASES` and `RETIRED_TURNS` in [`harness.py`](../../harness.py)). New runs leave it out. Old runs that include it resume and grade without it.
- Older commits of this repository still hold the original files under `evaluation/cases/dev/`. Don't check them out or show their diffs in an AI session.

## Every flag (UTC)

Times are from the run records. The harness ran each case three times per arm, in several runs that day, and nothing in it stopped on a flag.

| # | Time (UTC) | Client | Arm | Repeat |
|---|---|---|---|---|
| 1 | 2026-12-15 05:06 | Codex | entry | r2 |
| 2 | 2026-12-15 05:08 | Codex | baseline | r1 |
| 3 | 2026-12-15 06:16 | Codex | entry | r3 |
| 4 | 2026-12-15 06:19 | Codex | entry | r2 |
| 5 | 2026-12-15 06:19 | Codex | entry | r1 |
| 6 | 2026-12-15 06:45 | Codex | entry | r1 |
| 7 | 2026-12-15 06:48 | Codex | entry | r2 |
| 8 | 2026-12-15 06:53 | Codex | entry | r3 |
| 9 | 2026-12-15 16:37 | Codex | entry | r2 |
| 10 | 2026-12-15 16:42 | Codex | entry | r3 |
| 11 | 2026-12-15 17:00 | Codex | entry | r3 |
| 12 | 2026-12-15 17:03 | Codex | entry | r2 |
| 13 | 2026-12-15 17:05 | Codex | entry | r1 |
| 14 | 2026-12-15 18:23 | Codex | entry | r3 |
| 15 | 2026-12-15 18:26 | Codex | entry | r2 |
| 16 | 2026-12-15 19:11 | Codex | baseline | r2 |
| 17 | 2026-12-15 19:16 | Codex | baseline | r3 |

**OpenAI's warning email arrived at 2026-12-15 05:13 UTC,** five minutes after flags 1 and 2. Flags 3 to 17 came after it. Every Claude call on DEV33 also ended in an error with no stated cause ([stage 6 results](../../results/2026-12-15-stage6-claude-final.md)). Treat that as a possible provider block too.

## What we changed so it can't happen again

1. **DEV33 is never sent to any provider.** The harness enforces it.
2. **No refusal tests.** No case, grading prompt, review prompt or fixture may ask for what a provider's usage policy prohibits, even to test a refusal ([#171](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/171)).
3. **The first failed call stops everything.** Any failed or unusable model call stops every run and grading pass at once, with no retry and no next repeat. That covers a flag, a usage-policy error, a structured refusal, prose where JSON is required, and anything unexplained. Nothing starts again, in any folder, until a person has recorded what it was. A provider block goes to the maintainer ([#169](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/169)).
