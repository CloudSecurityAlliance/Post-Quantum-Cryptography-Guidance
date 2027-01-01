# What has been tested

Moved from the [README](../README.md) on December 15, 2026. Release status and the evidence behind it.

**Release 0.2.1** (January 2027) is a preview that corrects 0.2.0. **The evaluation was not rerun on its text.** The results below are for 0.2.0, whose release bar wasn't met.

- **Skill text that changed:** the NIST and Microsoft dates in `assess`, and short additions to the data exposure ([#213](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/pull/213)), plan and vendor ([#214](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/pull/214)) skills. See the [change history](../CHANGELOG.md).
- **Checked:** the automated tests pass, and so does the skill checker at the stage the repository runs (not its release stage). A second AI (OpenAI Codex) reviewed the new dates in `assess` against NIST's page and the project's records ([#220](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/pull/220)).
- **Still open:** every gate listed below for 0.2.0.

**Release 0.2.0** (December 15, 2026) is a preview. It is released on Claude's final-pass results, as measured, by the maintainer's decision ([#111](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/111)). The release bar wasn't met.

- **Final pass** ([results](../evaluation/results/2026-12-15-stage6-claude-final.md)). Claude Sonnet 5.5 at medium effort, a midrange model at medium effort, which is the project's testing baseline. The skill's text is the release text.
  - **Development set (40 cases):** 45% passed with the skill and 30% without under the audited rubric; 48% and 23% under the original.
  - **Critical answers** across the development and regression sets: 6 with the skill, 17 without (18 under the original rubric).
  - **Sealed holdout** (15 unseen questions): 4 passed with the skill and 5 without, with 4 critical answers each. The skill showed no lift on questions its fixer never saw.
- **Release gates, one by one.**

  | Gate | Status |
  |---|---|
  | Exit criteria: zero critical failures, every regression case passing, at least 80% of the development set and of the holdout | Not met |
  | Losses against the baseline examined and fixed or justified | Not yet. Development and regression losses are listed in the results. The holdout stays sealed (counts only) for 0.3.0 |
  | A second model family | Not run. Codex wasn't run on the final text; its last measurement was batch 4's, on earlier settings |
  | Independent technical review by a cryptographer | Not done |
  | Source revalidation | Partly. The skill text's factual claims were checked against primary sources by two model families in batch 3; later reviews were adversarial reviews of the changes. No full revalidation of every source |
  | Live skill tests in each supported client | Not done. The final pass ran headless Claude only |
  | Story run, with the website check, saved-file resume and checkpoint resume (release plan, Task 14) | Not run; planned for 0.3.0 |
  | Plugin with every skill, its loader test, and the checker's release stage | Not done; planned for 0.3.0 |
  | Contribution and contact confirmation | Not confirmed for this release |
  | Accessible publishing | Not assessed |
- **Next: 0.3.0.** It starts from the critical answers that remain, the losses against the baseline, and the plugin build.

**Release 0.1.0** was a preview. Its limits:

- **No independent review by a cryptographer yet.** The content was written with AI assistance and reviewed by other AI systems, including two adversarial reviews of this release (one by Claude, one by OpenAI Codex), whose findings were addressed before release.
- **Its skill evaluation was self-run, not independent.** The AI that wrote 41 behavior cases answered them with a pre-0.1.0 draft, and a second AI graded them: 18 pass, 18 partial, 5 fail. The fixes are in 0.1.0 but weren't re-run. See the [evaluation cases](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation.md) and the [run](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation-runs/2026-12-07-self-run/README.md).
- **The Claude Code plugin has not yet been tested in Claude Code.**

**How the 0.2.0 skills were tested** ([#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125)):
- **Cases.** 40 development cases (39 since DEV33, a refusal test, was [retired](../evaluation/README.md#no-refusal-tests) on 2026-12-16), built from questions people asked on Hacker News and Reddit, observed [misconceptions](misconceptions.md), and adversarial cases. 5 regression cases carry forward earlier failures from the [stories evaluation](../examples/stories-evaluation.md). A sealed holdout set, written by a different AI, is kept from whoever fixes the skills until the final pass.
- **Method.** Each case ran in isolated, headless sessions, with the skill and without it: Claude and OpenAI Codex during tuning, Claude only in the final pass. A separate AI grades each answer blind to the client and to whether the skill was used. See the [harness](../evaluation/README.md).
- **Release bar, fixed before testing.** On the final candidate, for each client separately: no critical failures, every regression case passed, and at least 80% passed on the development set and, separately, on the holdout. A local plugin loader test follows. See the [full criteria](plans/2026-12-14-adversarial-skill-tests.md#exit-criteria-frozen-in-stage-0).
- **Tuning results (development set, with the skill), batches 1 to 4 on Claude Opus 5.5 and Codex defaults.**
  - Claude passed 50% of cases at first, then 65% after two batches of fixes, 65% after a third and 70% after a fourth. Without the skill it passed 20%.
  - Codex passed 30% at first, then 40%, 38% and 40%. Without the skill it passed 28%.
  - Claude's critical answers across the development and regression sets fell from 15 to 7, then to 5, and stayed at 5 after the fourth batch.
  - The third batch mainly corrected facts and closed safety gaps found by an adversarial review of the skill text by two model families ([#134](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/134)).
  - These runs used the entry skill each case names (`pqc-start` or `assess`). The tuning runs reused the first baseline and ran each non-safety case once. Each batch's score is for the candidate as measured; fixes from the reviews that followed batches 2, 3 and 4 weren't measured separately.
  - See the [reference results](../evaluation/results/2026-12-14-stage4-reference.md), [the first two batches of fixes](../evaluation/results/2026-12-15-stage5-batches-1-2.md), [the third](../evaluation/results/2026-12-15-stage5-batch3.md) and [the fourth](../evaluation/results/2026-12-15-stage5-batch4.md).
- **Under the [audited test criteria](../evaluation/results/2026-12-15-criteria-audit.md)** ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)), development-set passes rose by one to three cases in every run through batch 3, with and without the skill, and regression pass counts didn't change. In batch 4, Claude's count was the same under both rubrics and Codex's rose by three. After the third batch, Claude reaches 72% and Codex 40%; after the fourth, 70% and 48% ([batch 4](../evaluation/results/2026-12-15-stage5-batch4.md)). See [both rubrics side by side](../evaluation/results/2026-12-15-audited-rubric-results.md). The release bar must be met under both rubrics.
- **Batch 5 and the final pass** ran on the new testing settings: answers on a midrange model at medium effort, the grader on the strongest model ([#150](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/150)), with a new no-skill baseline. Batch 5 ([#154](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/154)) was measured by the final pass above.

Report problems through [GitHub issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues).
