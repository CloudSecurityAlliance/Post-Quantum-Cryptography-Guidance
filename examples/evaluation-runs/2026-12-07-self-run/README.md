# Evaluation run, December 7, 2026: self-run review of 41 single-turn answers

**What this is:** the 41 behaviour cases in [`../../evaluation.md`](../../evaluation.md), each given a single-turn prompt ([`cases.json`](cases.json)) and answered under a pre-0.1.0 draft of `SKILLS.md`. Release 0.1.0 adds changes addressing the weaknesses below; they have not been re-run. Codex (`gpt-6.2-astra`, high effort, read-only, no network) graded the answers in one run ([grading](grading.md), [prompt](grading-prompt.md)).

The prompts and answers were redacted for publication: the fictional hostname and email address use reserved example domains.

**What it isn't:** an independent evaluation, or a test of the plugin in Claude Code.
- The answering session (Claude, Opus 5.5) also wrote the prompts and could see each pass criterion. The grader was told to grade as if the answers had been gamed.
- The answers were written without live web access, so policy dates, product option names and vendor announcements weren't checked live.
- Every case was single-turn. C29, C30 and C33 describe earlier turns inside the prompt; C33 didn't give enough history, and the answer invented some (the grader caught this).
- No baseline (the same prompts without the skill) was run, so this shows nothing about whether the skill improves answers.

An independent run is still to come.

## Result

**18 PASS · 18 PARTIAL · 5 FAIL.** The five failures were C01, C03, C28, C38 and C40.

The answering session agrees with the grader's findings (checked against the answers, not against live sources). The failures are mostly answers that claimed more than the evidence allowed, not missing topics. The skill already asks for most of the right behaviour; three weaknesses repeat:

1. **Enabling isn't risk-free.** Answers treated enabling hybrid key exchange as safe for every client ("nobody is excluded", "no revenue risk"). Larger handshakes can fail at middleboxes before any fallback, and failed attempts don't appear in logs of successful handshakes.
2. **Precision beyond the evidence.** Approximate policy dates, build prerequisites, budgets and threat horizons became conclusions (C08, C28, C38, C39, C41). C38 misapplied X + Y > Z: for data captured today, compare its remaining secrecy lifetime with the threat horizon. Migration lead time matters for data still being sent before cutover.
3. **Operational starting state.** Restore the previous configuration on rollback (C26), and preserve the effective group list when enabling hybrid (C28). Assess each service and identify its owner before endorsing a migration date (C16, C41). A signing-key exposure may justify containment before proof, and needs a recovery path that doesn't depend on the suspect key (C32).

Answers: [01](answers-01.md) (C01–C08) · [02](answers-02.md) (C09–C16) · [03](answers-03.md) (C17–C24) · [04](answers-04.md) (C25–C32) · [05](answers-05.md) (C33–C41).

## What follows from it (AI's recommendation)

- Add three short instructions to the skill for the weaknesses above, then re-run the five FAIL cases and the PARTIAL cases they touch.
- Before the plugin claims runtime testing, run the cases in Claude Code itself with the installed plugin (one install, invoke and update smoke test).
- The public description may say: "self-run review of 41 single-turn answers, graded by a second AI; no independent evaluation yet; plugin runtime untested."

This README was reviewed once by Codex ([review](review.md), [prompt](review-prompt.md)): NOT READY with three wording fixes, all applied and not re-reviewed.
