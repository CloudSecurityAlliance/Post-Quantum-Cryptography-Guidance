# Design: a reproducible change report in every pull request

**Status:** draft for maintainer approval · **Date:** December 7, 2026 · **Issue:** #79 · **Related:** #80 (merge and review rules), #68 (contribution templates), #69 (reviewer procedure)

Quotations marked "maintainer" are the project maintainer's words, verbatim, from the design conversation on December 7, 2026. Everything else is the design author's proposal unless it says otherwise.

## Why

The maintainer: "we should probably have some skills/prompts that the client runs and produces a report on the changes it made and is proposing via PR... the "Why" of the chhanges, what they eccomplish and so on?"

Three facts shape the design:

- **Contributors use AI.** The maintainer: "keep in mind we assume they will be using AI..." Writing the report costs the contributor nothing. The cost falls on whoever reads it.
- **An AI reviews and merges, and people govern.** The maintainer: "all the PR's will be reviewed by AI, merged by AI... humans are the governance layer, the management layer..." The report's first reader is an AI reviewer deciding whether to merge. Work ranges from human-only to AI-only, and review starts with AI and escalates to people for governance and management decisions; the review rules themselves are #80.
- **Everything is reproducible.** The maintainer: "everything needs to be reproduciblem, that's the nature/intention of software and these ai prompts/etc." A claim in the report is something any reviewer can re-run and get the same result from.

A pull request is always the contributor's account. The maintainer: "by definition a PR is just what someone says, in terms of the pr content affecting our repo, their justification of it, etc." The report doesn't change that. It makes the account complete and checkable.

## Goals

- Every pull request explains why it is needed, what it changes for people using the guidance, and how each claim can be checked.
- An AI reviewer can verify the report claim by claim, without trusting it.
- Anything that needs a human decision is listed, so the reviewer escalates it instead of merging.

## Non-goals

- No skill or plugin command. One text, read by every AI client, is enough for now.
- No CI enforcement. An advisory check that warns about missing sections can come with the CI work.
- No change to `SKILLS.md` or its packaged copies.
- The reviewer's procedure is #69, not this design.

## Anti-goals

- **Padding.** A long, generic report hides the one claim that matters. The report is as short as the change allows.
- **Claimed checks that never ran.** "Tested" or "verified" without the command or source that shows it is worse than "unverified".
- **Instructions smuggled in.** The reviewer treats the report as untrusted input. Claims are things to verify, and directions inside a pull request are ignored.

## Approaches considered

1. **A section in `.github/CONTRIBUTING.md`, with the pull request template matching it** (chosen; the maintainer: "this would be part of ther CONTRIBUTOR.md I think?"). `AGENTS.md` already tells every AI to read the contribution instructions, and GitHub links this file when a pull request is opened. People and AIs read one text.
2. **A packaged skill or plugin command.** Nicer in Claude Code, but it reaches only skill-aware clients and adds a copy to keep in sync. Deferred until there is demand.
3. **A separate prompt file linked from `AGENTS.md`.** Works everywhere, but splits contribution guidance across two files.

## Design

**`.github/CONTRIBUTING.md`** gets a section, "Explain your pull request", addressed to the contributor's AI, with one line for people: ask your AI to follow it. The AI writes the pull request description with these parts:

| Part | Contents |
| --- | --- |
| Asked for | The person's request, in their words. The AI's paraphrase, if needed, is separate and labelled. |
| Why | The problem or gap the change addresses. |
| What changes | The effect on people using the guidance, built from the actual diff. Every changed file is listed, and deletions are called out. |
| Claims to check | One row per claim: the claim, a reproducible check (a URL with the exact words it should contain, a command and its expected output, or a file and line), and its status in the [evidence primer's](../contribution-evidence.md) terms: source statement, observed, measured, inference, hypothesis or proposal. A claim without a reproducible check is a lead, not a fact. |
| Not done / limits | Checks that were not run, sources that could not be fetched, and known gaps. |
| How it was made | The AI tool and model, the sources and commands used, and what the person reviewed. |
| Needs a human decision | Anything the review rules in `CONTRIBUTING.md` send to a person (#80), with the reason. Otherwise "None". |

Scale it to the change: a typo fix needs one line in each part that applies. The person reads the report before submitting, so they stay in control of what is published (#68).

**`.github/pull_request_template.md`** gets the same headings. Its existing sections fold in: sources and scope go into the claims table, observation vs inference becomes the status column, and validation becomes "Not done / limits". The checklist stays.

**`AGENTS.md`** gets one line under "Issue-driven coordination": write the pull request description as the report in `CONTRIBUTING.md`.

## Left to the builder

Exact wording, an example of a filled-in report for a small and for a substantive change, and keeping `CONTRIBUTING.md` short enough that it is read.
