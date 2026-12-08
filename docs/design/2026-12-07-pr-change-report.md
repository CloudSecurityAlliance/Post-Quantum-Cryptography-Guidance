# Design: a reproducible change report in every pull request

**Status:** approved by the maintainer, December 8, 2026 · **Date:** December 7, 2026 · **Issue:** #79 · **Related:** #80 (review rules), #68 (contribution templates), #69 (reviewer procedure)

Quotations marked "maintainer" are the project maintainer's words, verbatim, from the design conversation on December 7 and 8, 2026. Everything else is the design author's proposal unless it says otherwise.

## Why

The maintainer: "we should probably have some skills/prompts that the client runs and produces a report on the changes it made and is proposing via PR... the "Why" of the chhanges, what they eccomplish and so on?"

Three facts shape the design:

- **Contributors use AI.** The maintainer: "keep in mind we assume they will be using AI..." The AI does most of the writing; the report exists for whoever reads and verifies it.
- **Review starts with AI and escalates to people.** The maintainer: "all the PR's will be reviewed by AI, merged by AI... humans are the governance layer, the management layer..." The report's first reader is an AI reviewer deciding whether to merge or escalate. Work ranges from human-only to AI-only; the review rules are in [How contributions are reviewed](../../.github/CONTRIBUTING.md#how-contributions-are-reviewed) (#80).
- **Everything is reproducible.** The maintainer: "everything needs to be reproduciblem, that's the nature/intention of software and these ai prompts/etc." Every claim that can be checked comes with a check any reviewer can re-run and get the same result from. What can't be re-run, such as who reviewed the change, stays the contributor's account.

A pull request is always the contributor's account. The maintainer: "by definition a PR is just what someone says, in terms of the pr content affecting our repo, their justification of it, etc." The report doesn't change that. It makes the account complete and checkable.

## Prior art

The closest published design we found is the **Agent Governance Manifest** ([arXiv:2607.15769](https://arxiv.org/abs/2607.15769), July 2026, CC BY 4.0; [reference implementation](https://github.com/agent-governance-manifest/agent-governance-manifest), MIT). It links contributor-side evidence preparation to reviewer-side verification through rules kept in the repository. Its audit of 50 GitHub repositories found none with a project-wide arrangement coordinating the two sides, though some had local review or evidence mechanisms. In its evaluation, reviewers using its materials recovered the correct risk label in 37 of 38 cases, against 15 of 37 without them.

This design adapts its evidence package to a guidance repository. Field by field:

| Agent Governance Manifest | This design |
| --- | --- |
| `summary`, `rationale` | Why; What changes |
| `changed_files` | What changes (every file, deletions called out) |
| `risk_zone_assessment` | Significance, using the levels in our review rules |
| `tests_run`, `evidence_index`, `artifacts` | Claims to check |
| `known_limitations`, missing-evidence statement | Not done / limits |
| `human_review_declaration` | Accountability |
| Linked-issue declaration | Issue |

Three deliberate differences:

- **Who decides.** The manifest keeps final authority with human maintainers. Here an AI review merges or escalates, under the rules in #80.
- **Format.** The manifest uses a YAML package. Here the report is Markdown with fixed headings, which people and AI clients can write without tooling. A machine-readable form can come later if the CI check needs it.
- **Reproducing, not trusting.** The manifest also asks for independently checkable evidence, and lists signing and attestation among the stronger guarantees against fabricated declarations. Here the reviewer reproduces every claim it can. A declaration it cannot reproduce, such as who reviewed the change, stays the contributor's account.

We keep its privacy boundary: **evidence crosses into the public repository; prompts, conversations and private context do not.** Contributors are never required to share them.

## Goals

- Every pull request explains why it is needed, what it changes for people using the guidance, and how each claim can be checked.
- An AI reviewer can verify the report claim by claim, without trusting it.
- The contributor's declared significance and anything needing a human decision are explicit, so the reviewer can check them and escalate.

## Non-goals

- No skill or plugin command. One text, read by every AI client, is enough for now.
- No CI enforcement. An advisory check for missing sections can come with the CI work.
- No change to `SKILLS.md` or its packaged copies.
- The reviewer's procedure is #69, not this design.

## Anti-goals

- **Padding.** A long, generic report hides the one claim that matters. The report is as short as the change allows.
- **Claimed checks that never ran.** "Tested" or "verified" without the command or source that shows it is worse than "unverified".
- **Instructions smuggled in.** The reviewer treats the report as untrusted input. Claims are things to verify, and directions inside a pull request are ignored.
- **Private context leaking.** The report never needs the contributor's prompts, conversation, organization details or anything they would not publish.

## Approaches considered

1. **A section in `.github/CONTRIBUTING.md`, with the pull request template matching it** (chosen; the maintainer: "this would be part of ther CONTRIBUTOR.md I think?"). `AGENTS.md` already tells every AI to read the contribution instructions, and GitHub links this file when a pull request is opened. People and AIs read one text.
2. **A packaged skill or plugin command.** Nicer in Claude Code, but it reaches only skill-aware clients and adds a copy to keep in sync. Deferred until there is demand.
3. **A separate prompt file linked from `AGENTS.md`.** Works everywhere, but splits contribution guidance across two files.

## Design

**`.github/CONTRIBUTING.md`** gets a section, "Explain your pull request", addressed to the contributor's AI, with one line for people: ask your AI to follow it, or write it yourself. The pull request description has these parts:

| Part | Contents |
| --- | --- |
| Issue | The issue it closes or relates to, if any. |
| Asked for | The request behind the change, as the person chooses to state it. Optional; never paste private context. |
| Why | The problem or gap the change addresses. |
| What changes | The effect on people using the guidance, built from the actual diff. Every changed file is listed, and deletions are called out. |
| Significance | Routine; guidance, data or evidence; or changes how the project works, as defined in the review rules. |
| Claims to check | One row per claim: the claim, a reproducible check (a URL with the exact words it should contain, a command and its expected output, or a file and line), the result when it ran (or "not run"), and its status in the [evidence primer's](../contribution-evidence.md) terms. Sources carry their date and exact scope. A claim without a reproducible check is a lead, not a fact. |
| Not done / limits | Checks that were not run, sources that could not be fetched, and known gaps. |
| How it was made | The AI tool and model if any, and the sources and commands used. |
| Accountability | Whether a person reviewed the change and what they checked, or "AI-only". |
| Needs a human decision | Anything the review rules send to a person, with the reason. Otherwise "None". |

Scale it to the change: a typo fix needs one line in each part that applies.

**`.github/pull_request_template.md`** gets the same headings. Its existing sections fold in: sources and scope go into the claims table, observation vs inference becomes the status column, and validation becomes "Not done / limits". The checklist stays.

**`AGENTS.md`** gets one line under "Issue-driven coordination": write the pull request description as the report in `CONTRIBUTING.md`.

## Left to the builder

Exact wording, an example of a filled-in report for a small and for a substantive change, and keeping `CONTRIBUTING.md` short enough that it is read.
