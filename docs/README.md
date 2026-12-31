# Documents

The project's written guidance, research and project records. The structured evidence (timelines, readiness records, vendor statements and charts) is in [data](../data/README.md); the skills are in [skills](../skills/README.md).

Each document says at the top when it was written and what review it has had. Where a document is a draft, AI-authored or not yet reviewed by a cryptographer, its line below repeats that status.

## Guidance

| Document | What it covers |
|---|---|
| [Practical modernization](guidance.md) | Technical modernization, capabilities and validation |
| [Business-aware modernization](business-modernization.md) | Data lifetimes, client populations, timing and investment |
| [Maturity and decision economics](maturity.md) | Adapting assistance by service or scope, not an organization-wide score, and comparing options using evidence |
| [Procurement and planned IT renewal](procurement.md) | Renewal opportunities and verifiable supplier requirements |
| [Signing in](sign-in.md) | Passkeys for people, OAuth for machines and services, and the post-quantum work under both (December 31, 2026); AI-authored and AI-reviewed, not reviewed by a cryptographer |
| [Misconceptions](misconceptions.md) | Common misconceptions, what is true in each, and the correction, with sources (December 14, 2026; MC41 and NIST's new dates added December 31); AI-reviewed, not yet tested in graded runs |

## The current situation and open questions

| Document | What it covers |
|---|---|
| [Current situation](intelligence.md) | A briefing dated December 7, 2026 and updated December 15, separating established facts, public statements and open research questions; verify primary sources before applying it |
| [Questions the news is prompting](questions-from-the-news.md) | Questions that news coverage from late November to mid-December 2026 may prompt from leaders, boards, customers, insurers and vendors |
| [Research watchlist](research-watchlist.md) | Open questions as of December 4, 2026: trust and operational dependencies, mathematical diversity, AI-assisted research hypotheses and sources |

## Community research

The three thread notes record what people said, not what is true or what was decided.

| Document | What it covers |
|---|---|
| [What the community research means](community-research-findings.md) | Eight topics from the Hacker News, IETF and pqc-forum notes where adopters can go wrong and this project's guidance, as of December 15, 2026, says little; with proposed changes |
| [Questions from the community](questions-from-the-community.md) | What people asked each other on Hacker News and Reddit, and how others answered, as of December 14, 2026 (the Hacker News note below goes further); not a measure of how common a view is or which answer is right |
| [Hacker News threads](hacker-news-threads.md) | 121 threads, 2010 to 2026: a summary of each thread, the comments that stood out, and recurring questions and misconceptions |
| [IETF mailing lists](ietf-mailing-lists.md) | 167 IETF and IRTF threads, 2016 to 2026: what standards participants argued about, and where each thread ended, as the thread states |
| [NIST pqc-forum](nist-pqc-forum.md) | 184 threads from NIST's public discussion list, 2016 to 2026: attacks, parameters, patents and the details of the standards, as participants discussed them |

## History, CSA's record and sources

| Document | What it covers |
|---|---|
| [History of post-quantum cryptography](pqc-history.md) | NIST, NSA and the wider field since 1978, each event tied to its sourced record; a draft, not reviewed by a cryptographer |
| [Timeline of CSA activity](csa-pqc-timeline.md) | CSA's own track, from its first blog mention of quantum risk in 2012, with this project's reading of what each item added (December 4, 2026) |
| [What CSA has said that still holds](csa-guidance-still-current.md) | Selected CSA recommendations since 2015 that remain useful, and under what conditions; AI-authored and adversarially reviewed, not yet reviewed by a cryptographer |
| [CSA publication history](csa-pqc-publications.md) | CSA quantum-safe publications found since 2015 (the page records its gaps), with the NIST selection and standards chronology |
| [Sources](sources.md) | CSA and external references and how to use them; research leads still to be verified |

## The project

| Document | What it covers |
|---|---|
| [Project charter](PROJECT.md) | Purpose, product philosophy, delivery priorities, governance and release gates |
| [Scope of expertise](SCOPE.md) | Capabilities, technical scope, assistance levels and boundaries |
| [Interaction model](INTERACTION.md) | The design specification the 0.1.0 skill draws on; checked only by a self-run review of single-turn answers from a pre-0.1.0 draft, not by tests in an installed client |
| [Strategy and goals](STRATEGY.md) | Who the skills and plugin serve, goals with measures, strategic choices, non-goals and risks; a draft for review (December 14, 2026) |
| [Implementation roadmap](ROADMAP.md) | Priorities, workstreams, release and evaluation criteria |
| [What has been tested](testing.md) | Release status and the evaluation evidence behind it |
| [Contribution evidence and provenance](contribution-evidence.md) | What to tell reviewers about where a contribution came from and why it matters; a draft convention |

## How the work was decided

- **[Decision records](decisions/README.md)** (index): why the advice says what it says, one piece of work per page.
  - [Protecting key distribution, and where QKD fits](decisions/2026-12-04-key-distribution-and-qkd.md) (December 4, 2026)
- **Designs:**
  - [A guided plugin for doing the work](design/2026-12-07-guided-plugin.md) (December 7, 2026; approved by the maintainer; an amendment is proposed, below, and parts are marked superseded)
  - [A reproducible change report in every pull request](design/2026-12-07-pr-change-report.md) (December 7, 2026; approved by the maintainer December 8)
  - [Structured readiness records with stack depth](design/2026-12-08-readiness-records.md) (December 8, 2026; proposed)
  - [Dated readiness records and vendor timelines](design/2026-12-08-vendor-timelines.md) (December 8, 2026; extends the readiness record design; no status recorded)
  - [Seven stories for three goals and three audiences](design/2026-12-14-stories-for-three-audiences.md) (December 14, 2026; a proposed amendment to the guided plugin design; the seven stories are approved by the maintainer)
- **Plans:**
  - [Skills and plugin: implementation plan](plans/2026-12-14-skills-and-plugin.md) (December 14, 2026; release 0.2.0)
  - [Adversarial skill tests before the plugin release](plans/2026-12-14-adversarial-skill-tests.md) (December 14, 2026)
  - [Release 0.3.0: make the skill generalize](plans/2026-12-15-release-0.3.0.md) (December 15, 2026)
