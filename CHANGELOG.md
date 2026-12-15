# Change history

## Unreleased (0.2.0 in preparation)

- **Skills.** An entry skill, `pqc-start`, and six task skills alongside `assess`, sharing one block of rules (#115, #116, #117). There are also working-file templates, and prompt scripts that are instructions, never code. See [skills](skills/README.md).
- **Guidance.** [Misconceptions catalog](docs/misconceptions.md), 40 entries (#124); [questions from the community](docs/questions-from-the-community.md) and a [strategy](docs/STRATEGY.md) (#119); [questions the news is prompting](docs/questions-from-the-news.md) (#105); published [questionnaires](data/questionnaires/README.md) (#107, #110); a [pitch kit](pitch/README.md) (#97, #100, #103); no fixed starting prescription (#122).
- **Evidence.** Structured OS readiness records (#86) and per-vendor x86 timelines (#88). NIST's December 3, 2026 statement was added to the [current situation](docs/intelligence.md) (#135). A [research log](data/research-log/README.md) records, source by source, what the community and news research read and how much of it, with a checker that keeps it in step with the notes (#145, #146).
- **Evaluation.** An [adversarial test harness](evaluation/README.md) with isolated Claude and Codex runners and a blind, calibrated grader (#127). It comes with 40 development and 5 regression cases and a sealed holdout (#128), a harness fix (#131), and published results: the pilot (#129), the reference pass (#130), two batches of skill fixes (#132), and a third batch after an adversarial factual review of the skill text (#134). A blind audit of the test criteria added a second, audited rubric and a re-grade mode that leaves published grades untouched (#133). The release bar isn't met yet; see [what has been tested](docs/testing.md).

## 0.1.0 — December 2026 (first public release)

The first public release of **CSA Post-Quantum Cryptography Guidance**.

- **AI skill.** [SKILLS.md](SKILLS.md) is the end-user skill, written to be pasted into any chatbot. It is packaged identically as an [Agent Skill](skills/post-quantum-cryptography-guidance/SKILL.md) and as a [Claude Code plugin](demo-plugin/). Its resource links are pinned to this release.
- **Guidance.** Scope, the interaction model, practical modernization guidance, business-aware planning, procurement, maturity and the current situation (December 7, 2026), with source guidance and a research watchlist.
- **Evidence and data.** A source-linked [migration timeline](data/migration-timelines.md) with [machine-readable data](data/migration-timelines.json) (46 milestones), a [history of post-quantum cryptography](docs/pqc-history.md) backed by 74 event records, and quote records. Scripts check that the supporting words still appear in their sources.
- **CSA's work.** A [publication history](docs/csa-pqc-publications.md), a [timeline](docs/csa-pqc-timeline.md), and [what CSA has said that still holds](docs/csa-guidance-still-current.md).
- **Graphics.** Four draft illustrations: migration targets, the reasons to wait and what answered them, software to silicon, and future technology transitions.
- **Evaluation.** 41 behavior cases and a [self-run review](examples/evaluation-runs/2026-12-07-self-run/README.md) of single-turn answers from a pre-0.1.0 draft of the skill (18 pass, 18 partial, 5 fail; not re-run since). See [what has been tested](docs/testing.md).

Before release, two adversarial AI reviews of this release (one by Claude, one by OpenAI Codex) were carried out and their findings addressed. No cryptographer has reviewed this release independently.

Earlier drafts were not published. This history starts at 0.1.0.
