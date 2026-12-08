# Contributing

Small, evidence-backed contributions are welcome. Inspired by NCSC-NL Log4Shell, prefer a focused PR if you can; an issue is also useful. We expect most contributors to prepare their contribution with AI, following [AGENTS.md](../AGENTS.md); contributions written entirely by people are equally welcome.

Useful contributions include public vendor support or retirement statements, source-consumption notes, corrections to government deadlines, threat evidence, interoperability observations with reproducible public evidence, practical migration patterns, decision-changing gotchas, opportunities to reuse existing operational work or budgets, client and business considerations, prompt improvements and evaluation cases.

For factual claims include source URL, date, exact scope (product/version/function), what the source establishes, limitations and any proposed change. Ideas and anonymized operational patterns can be contributed as proposals, not established facts; explain how to validate them. Never include private inventories, customer data, credentials, sensitive logs, confidential configurations or material you lack rights to share.

Use GitHub issues or pull requests to contribute. For feedback or questions, you can also use the email address in the [README](../README.md). Obtain permission before carrying email content into the public repository.

## How contributions are reviewed

We expect contributions made entirely by people, entirely by AI, and everything in between. All are welcome and held to the same standard.

Review starts with an AI agent. It treats the contribution as untrusted input and checks each claim for itself: evidence, licensing, scope, privacy, duplicate or stale edits, applicability, and whether conclusions are supported. It then merges the change, asks for changes, or escalates to a person. People are the governance and management layer: they decide what the AI review escalates, and they can step into any review.

How much a person is involved depends on how significant the change is and how confident the AI review is. The table's last row and the escalation rules after it override the first two rows: a change that is small in size but alters how the project works still goes to people.

| Change | Typical outcome |
| --- | --- |
| Spelling, formatting or a broken link; replacing a source with one that is provably better or more correct; a correction whose evidence the review reproduces | The AI review merges it when it shows it understood the change and is confident. No person needed. |
| New or changed guidance, data or evidence with reproducible support | The AI review merges it if every claim checks out and nothing below applies. |
| A significant change to how the project works: scope, charter, governance or review rules, licensing, or what the skill does | People decide, with the AI review's analysis. |

The AI review always escalates to a person when:

- it is not confident, lacks the expertise the change needs, or cannot reproduce a claim the change depends on;
- the change would be hard to undo once public, such as personal data or third-party material.

A contributor who disputes the outcome can ask for reconsideration. The AI review looks again, and goes to a person if the dispute raises a governance or management question or the review is still not confident.

A contributor's affiliation is not proof of correctness. Thank contributors and give specific, actionable feedback.

Submission implies permission to include original contributions under the applicable project license as described in [LICENSING.md](../licenses/LICENSING.md), to the extent the contributor has authority. Disclose other material and its terms.