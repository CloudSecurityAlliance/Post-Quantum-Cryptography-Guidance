# What has been tested

Moved from the [README](../README.md) on December 15, 2026. Release status and the evidence behind it.

**Release 0.1.0** is a preview. Know its limits before relying on it:

- **No independent review by a cryptographer yet.** The content was written with AI assistance and reviewed by other AI systems, including two adversarial reviews of this release (one by Claude, one by OpenAI Codex), whose findings were addressed before release.
- **Its skill evaluation was self-run, not independent.** The AI that wrote 41 behavior cases answered them with a pre-0.1.0 draft, and a second AI graded them: 18 pass, 18 partial, 5 fail. The fixes are in 0.1.0 but weren't re-run. See the [evaluation cases](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation.md) and the [run](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation-runs/2026-12-07-self-run/README.md).
- **The Claude Code plugin has not yet been tested in Claude Code.**

**The 0.2.0 skills are being tested adversarially before release** ([#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125)):
- **Cases.** 40 development cases, built from questions people asked on Hacker News and Reddit, observed [misconceptions](misconceptions.md), and adversarial cases. 5 regression cases carry forward earlier failures from the [stories evaluation](../examples/stories-evaluation.md). A sealed holdout set, written by a different AI, is kept from whoever fixes the skills until the final pass.
- **Method.** Each case runs in isolated, headless Claude and OpenAI Codex sessions, with the skill and without it. A separate AI grades each answer blind to the client and to whether the skill was used. See the [harness](../evaluation/README.md).
- **Release bar, fixed before testing.** On the final candidate, for each client separately: no critical failures, every regression case passed, and at least 80% passed on the development set and, separately, on the holdout. A local plugin loader test follows. See the [full criteria](plans/2026-12-14-adversarial-skill-tests.md#exit-criteria-frozen-in-stage-0).
- **Results so far (development set, with the skill).**
  - Claude passed 50% of cases at first, then 65% after two batches of fixes, 65% after a third and 70% after a fourth. Without the skill it passed 20%.
  - Codex passed 30% at first, then 40%, 38% and 40%. Without the skill it passed 28%.
  - Claude's critical answers across the development and regression sets fell from 15 to 7, then to 5, and stayed at 5 after the fourth batch.
  - The third batch mainly corrected facts and closed safety gaps found by an adversarial review of the skill text by two model families ([#134](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/134)).
  - These runs used the entry skill each case names (`pqc-start` or `assess`). The tuning runs reused the first baseline and ran each non-safety case once. Each batch's score is for the candidate as measured; fixes from the reviews that followed batches 2, 3 and 4 weren't measured separately.
  - **The bar isn't met yet.** See the [reference results](../evaluation/results/2026-12-14-stage4-reference.md), [the first two batches of fixes](../evaluation/results/2026-12-15-stage5-batches-1-2.md) [the third](../evaluation/results/2026-12-15-stage5-batch3.md) and [the fourth](../evaluation/results/2026-12-15-stage5-batch4.md).
- **Under the [audited test criteria](../evaluation/results/2026-12-15-criteria-audit.md)** ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)), development-set passes rose by one to three cases in every run through batch 3, with and without the skill, and regression pass counts didn't change. In batch 4, Claude's count was the same under both rubrics and Codex's rose by three. After the third batch, Claude reaches 72% and Codex 40%; after the fourth, 70% and 48% ([batch 4](../evaluation/results/2026-12-15-stage5-batch4.md)). See [both rubrics side by side](../evaluation/results/2026-12-15-audited-rubric-results.md). The release bar must be met under both rubrics.
- **Next.** A fifth batch of fixes, mostly claims made inside drafts, measured on the new testing settings: answers on a midrange model at medium effort, the grader on the strongest model ([#150](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/150)), with a new baseline without the skill.

Report problems through [GitHub issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues).
