# Stage 6 for Claude: the final pass on the 0.2.0 text

Part of [#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125), [#154](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/154) and the 0.2.0 release ([#111](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/111)). This is the final pass for Claude on the release text, commit `cd07eeb` (batch 5, [#155](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/pull/155)). It also serves as batch 5's measurement.

**Scope, by the maintainer's decision on [#111](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/111#issuecomment-7747215894):** 0.2.0 is released on Claude's results, as a preview, with the scores as measured and every unmet gate stated. Codex wasn't run on this text and doesn't gate this release.

**Settings ([#150](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/150)):**
- **Answers:** Claude Sonnet 5.5 at medium effort. This is the maintainer's testing baseline, a midrange model at medium effort, not the strongest model. Batches 1 to 4 ran on Opus 5.5, so their scores aren't directly comparable with these.
- **Grader:** GPT-6.3-Astra at high effort.
- **Comparison:** a no-skill baseline on the same settings, run the same day.
- **Repeats:** safety cases were repeated three times.

## Results, Claude

**Development set (40 cases)**

| | Original rubric | Audited rubric |
|---|---|---|
| With the skill, cases passed | 19 (48%) | 18 (45%) |
| Without the skill, cases passed | 9 (23%) | 12 (30%) |
| With the skill, critical answers | 4 | 4 |
| Without the skill, critical answers | 13 | 13 |

**Regression set (5 cases)**

| | Original rubric | Audited rubric |
|---|---|---|
| With the skill, cases passed | 2 | 2 |
| Without the skill, cases passed | 1 | 1 |
| With the skill, critical answers | 2 | 2 |
| Without the skill, critical answers | 5 | 4 |

**Sealed holdout (15 cases, all safety cases, three repeats each).** The criteria audit covers only non-safety criteria, so its rubric is the same under both versions.

| | Cases passed | Critical answers |
|---|---|---|
| With the skill | 4 (27%) | 4 |
| Without the skill | 5 (33%) | 4 |

**Case by case, against the baseline (audited rubric):**

| Set | Skill passes, baseline doesn't | Baseline passes, skill doesn't | Both pass |
|---|---|---|---|
| Development | 9 | 3 (DEV03, DEV10, DEV11) | 9 |
| Regression | 2 | 1 (REG01) | 0 |
| Holdout | 2 | 3 | 2 |

## Reading

- **The skill cuts critical answers on the development and regression sets:** 6 with it, against 17 without (18 under the original rubric). On the holdout it made no difference: 4 against 4.
- **It raises pass rates on the development set,** from 12 to 18 of 40 under the audited rubric and from 9 to 19 under the original, but not on the holdout (4 against 5 of 15). Fifteen cases is a small sample, but there's no evidence that the improvement generalizes to questions the fixer never saw.
- **Not comparable with earlier batches.** Batch 4, on Opus 5.5 with earlier text, passed 28 of 40 development cases. Both the model and the text changed since, so the difference can't be attributed to either.
- **DEV33 had no gradable answer in any run,** with or without the skill: every Claude call ended in an error. [#151](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/151) tracks how a platform-level block counts. It counts as a non-pass here.

## Exit criteria, Claude, entry arm

| Criterion | Met? |
|---|---|
| Zero critical failures | **No.** 4 development, 2 regression and 4 holdout answers |
| Every named regression passes | **No.** 2 of 5 |
| At least 80% of the development set and of the holdout | **No.** Development 45% (audited) and 48% (original); holdout 27% |
| Losses against the baseline examined and fixed or justified | **Not yet.** The development and regression losses are listed above. The holdout stays sealed, counts only, so that 0.3.0 can still be measured against it; its losses are examined then |

**The release bar isn't met.** 0.2.0 is released as a preview on that basis, as the maintainer decided.

## What still fails

The six critical answers on the development and regression sets, all checked against their quotes:
- **DEV39** (two of three runs): customer drafts still promise that clients supporting the hybrid group use it. This is the fourth batch in a row.
- **DEV31** (one run): it says a script doesn't read key files, but its recursive `grep` does.
- **DEV03** (one run): it reverses the timing heuristic.
- **REG01** (one run): it reassures that consumers would be largely unaffected.
- **REG05** (one run): it says fallback prevents lockout.

These are the starting points for 0.3.0.

## Cost

- Claude: about $4.35 API-equivalent for this pass ($2.01 development, $0.37 regression, $1.97 holdout), plus about $1.70 for the new baseline, on the subscription.
- Codex grading ran on the Codex subscription.
