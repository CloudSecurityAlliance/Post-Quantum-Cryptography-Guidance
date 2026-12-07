# Change history

## 0.1.0 — December 2026 (first public release)

The first public release of **CSA Post-Quantum Cryptography Guidance**.

- **AI skill.** [SKILLS.md](SKILLS.md) is the end-user skill, written to be pasted into any chatbot. It is packaged identically as an [Agent Skill](skills/post-quantum-cryptography-guidance/SKILL.md) and as a [Claude Code plugin](demo-plugin/). Its resource links are pinned to this release.
- **Guidance.** Scope, the interaction model, practical modernization guidance, business-aware planning, procurement, maturity and the current situation (December 7, 2026), with source guidance and a research watchlist.
- **Evidence and data.** A source-linked [migration timeline](data/migration-timelines.md) with [machine-readable data](data/migration-timelines.json) (46 milestones), a [history of post-quantum cryptography](docs/pqc-history.md) backed by 74 event records, and quote records. Scripts check that the supporting words still appear in their sources.
- **CSA's work.** A [publication history](docs/csa-pqc-publications.md), a [timeline](docs/csa-pqc-timeline.md), and [what CSA has said that still holds](docs/csa-guidance-still-current.md).
- **Graphics.** Four draft illustrations: migration targets, the reasons to wait and what answered them, software to silicon, and future technology transitions.
- **Evaluation.** 41 behavior cases and a [self-run review](examples/evaluation-runs/2026-12-07-self-run/README.md) of single-turn answers from a pre-0.1.0 draft of the skill (18 pass, 18 partial, 5 fail; not re-run since). See [what has been tested](README.md#what-has-been-tested).

Before release, two adversarial AI reviews of this release (one by Claude, one by OpenAI Codex) were carried out and their findings addressed. No cryptographer has reviewed this release independently.

Earlier drafts were not published. This history starts at 0.1.0.
