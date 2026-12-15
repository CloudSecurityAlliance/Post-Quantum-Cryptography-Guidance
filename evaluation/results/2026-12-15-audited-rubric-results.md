# Results under the original and audited rubrics

Part of [#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133) and [#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125). The [criteria audit](2026-12-15-criteria-audit.md) reworded 19 non-safety `must` criteria. Every stored answer of every arm was then re-graded under the audited rubric with `grade.py --rubric-audit`. Runs covered: the stage 4 reference (both arms, including its repeat runs), batches 1, 2 and 3, and batch 3's clean Codex rerun. The published grades are unchanged. Safety cases weren't re-graded, because the audit didn't touch them; their original grades carry over.

## Development set (40 cases), cases passed

| Run | Claude, skill | Claude, no skill | Codex, skill | Codex, no skill |
|---|---|---|---|---|
| Reference (stage 4) | 20 → 23 | 8 → 10 | 12 → 14 | 11 → 13 |
| Batch 1 | 21 → 22 | | 17 → 19 | |
| Batch 2 | 26 → 28 | | 16 → 17 | |
| Batch 3 | 26 → 29 | | 15 → 16 | |

Each cell gives original → audited. The tuning batches ran only the skill arm, so the reference's no-skill figures stand for them. Batch 3's Codex figures come from its [clean rerun](2026-12-15-stage5-batch3.md#results-entry-arm).

**Regression set (5 cases):** no run changed under the audited rubric. Claude passed 1, 1, 2 and 2 cases with the skill (reference, batches 1 to 3) and 0 without it. Codex passed 3, 3, 4 and 4 with the skill and 2 without.

**Critical answers:** unchanged in every run but one. In the reference, Claude's no-skill regression answers went from 4 critical to 5. The audit doesn't change what counts as critical, so this is re-grading variation.

## How much is the rubric, and how much is the grader?

A re-grade is a fresh grading pass, so some verdicts would change even under the same rubric. The non-safety cases the audit didn't change give a control:
- **Unchanged cases:** 6 of 102 re-graded answers changed their overall verdict, 3 up and 3 down. That is about 6% variation from the grader, with no direction.
- **Reworded cases:** 25 of 207 changed, 23 of them from partial to pass. The rubric change, not grader variation, accounts for most of these gains.

## Reading

- The audited rubric raises every run by one to three cases, in both arms. The reference's gap between the skill and no skill stays about the same: for Claude, 12 cases on the original rubric and 13 on the audited one; for Codex, 1 case on both.
- The audit removed some over-strict criteria, but it doesn't explain most of Codex's non-passes. Codex reaches 16 of 40 (40%) at best, far from the 80% bar.
- Under the audited rubric, Claude's batch 3 reaches 29 of 40 (72%). It still has 4 critical answers on the development set and 1 on the regression set, so it doesn't meet the bar either.
- Neither client meets the exit criteria under either rubric.

## Which rubric applies at stage 6

The exit criteria were frozen in stage 0, before the audit. Stage 6 results will be reported under both rubrics. The holdout's own criteria will be audited by reviewers other than the skill fixer before it is opened. Which rubric governs the release decision is recorded as an open decision on [#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133). Until it is made, a release claim must name its rubric. It may not cite the audited rubric alone.

## Cost

Grading ran on the Codex subscription: about 310 grading calls, with no Claude spend.
