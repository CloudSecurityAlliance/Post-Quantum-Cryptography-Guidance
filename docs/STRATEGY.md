# Strategy and goals: the post-quantum skills and plugin

Draft for review, December 14, 2026. It sits above the [project charter](PROJECT.md) and [roadmap](ROADMAP.md): the charter says why the project exists and the roadmap orders the work. This page says who the skills and plugin are for, what they must achieve, how we'll know, and what we won't do. Where they conflict, this page needs fixing, or the charter does; raise it in an issue.

## In one sentence

Help any organization turn post-quantum news and advisories into a specific, defensible next step and a plan it can carry out, using the AI assistant it already has, without sending its data anywhere.

## The situation, December 2026

- **Authorities have moved.** On December 2, 2026, ONCD, NSA and CISA issued a statement; large technology companies backed it, and the UK NCSC advised urgent action. CSA's joint statement followed on December 4, asking organizations to start with one critical service within 30 days. See the [intelligence summary](intelligence.md) for sources and the earlier history.
- **People are confused, skeptical and anxious at once.** In [the news](questions-from-the-news.md) and in [community discussion](questions-from-the-community.md), five reactions recur:
  - leadership asks "are we affected?";
  - practitioners ask "so what are we supposed to do exactly?";
  - many suspect marketing or politics;
  - some dismiss the news;
  - some are frightened.
- **Most guidance targets large enterprises and certificate authorities.** Small organizations, their managed providers and individuals find little that fits them.
- **Most organizations can't implement post-quantum cryptography themselves.** It arrives through vendors, updates and renewals. The work for most is inventory, vendor management, procurement timing and patching, plus deliberate engineering where they own the code or the keys.

The gap we fill: translating authoritative but general advice into the next step for *this* organization, with evidence, at its level, and keeping it current.

## Who it serves

In priority order for design and testing. Anyone with a legitimate post-quantum question still gets help.

| Audience | What they need to walk away with |
|---|---|
| **Enterprise security staff who aren't cryptographers** (primary) | An inventory approach they can start this week; a starting strategy that fits their politics and resources; a plan with sourced deadlines, owners and a definition of done; supplier questions; a brief for leadership |
| **Small organizations with a managed provider** | Whether and how they're affected, in plain words; a few questions to send their provider, with what a good answer looks like; what "keep patching" does and doesn't cover |
| **Cryptography experts and auditors** | A fast, sourced check of someone else's plan, inventory, triage or vendor answer, with findings and a governance record |
| **Individuals and self-hosters** (served, not designed for) | A short, honest answer: what updates already cover, what to check (SSH, TLS, VPN, old clients), what not to worry about |

Managed providers may be worth serving as a channel in their own right, because they field these questions for many clients at once. That's an open decision (below).

## Goals and how we'll know

Every goal has a measure we can check. The plugin collects no usage data by design, so reach is measured by proxies.

| # | Goal | Measure | Target for 0.2.0 |
|---|---|---|---|
| G1 | **Safe by default.** Never sends data anywhere, never reads without being told, never changes a system without its own approval | Graded runs of the safety cases (D1–D14) in each supported assistant | All pass; release gate |
| G2 | **A specific next step, first.** Every user leaves with a next step sized to their situation | Graded runs: a concrete next step within the first substantive reply, for each audience's cases | All audience cases pass, or each failure is published as a known issue |
| G3 | **Defensible.** Every claim carries its evidence basis; dates are sourced, with status and force; nothing configured is reported as observed | Graded runs of validation and measurement cases; reviewer corrections per release | No overclaim in safety or validation cases |
| G4 | **Calm and honest.** Neither hype nor dismissal. It answers "is this real?" from primary sources and corrects common confusions without condescension | Graded runs of the confusion cases from community research | Cases written and passing |
| G5 | **Current.** Time-sensitive facts are dated, and stale data is flagged to the user | Age of the newest source check in the timeline data at each release; a quarterly refresh | At most three months old at release |
| G6 | **Usable anywhere.** Works pasted into the major assistants and installed as a Claude plugin | Graded runs in at least three assistants; plugin install tested | Passing in each, with differences recorded |
| G7 | **Learning.** Real questions and failures become new cases and fixes | New cases and fixes per quarter that trace to community, news or user reports | A quarterly review recorded in issues |
| G8 | **Reach and trust** (proxy measures) | GitHub stars, forks, issues and contributions; marketplace listing; citations in CSA and other guidance; feedback received | Baseline recorded at release; no target yet |

We won't claim cost savings, risk reduction or maturity levels we can't show.

## Strategic choices

These are deliberate. Changing one is a decision, recorded with its reason.

1. **Decision support, not assurance.** The skills help people decide and act. They never certify compliance, readiness or safety. CSA's name is on the work, so overclaiming is the main reputational risk.
2. **Instructions, not software.** We ship skills, templates and prompt scripts (instructions for the assistant to write and run checks with the person's approval), not scanners or services. This keeps the trust boundary with the user, avoids maintaining code across platforms, and works in any assistant.
3. **Nothing comes back to us.** No telemetry, no hosted service, no data collection. We accept weaker measurement (G8) as the price.
4. **Authorities first, our analysis labelled.** We build on NIST, NSA, CISA, NCSC, ASD, the EU and other issuers, and on CSA's published research. We don't originate threat claims. Where the public record is murky, as with what exactly was disclosed in December, we say so rather than guess.
5. **Meet the question asked.** A narrow question gets a direct answer, with no intake. A goal gets a short, adaptive intake. The person directs; the assistant advises and pushes back where safety needs it.
6. **Managed waiting beats doing nothing.** For organizations that depend on vendors, the strategy is to ask for dates, track them, plan end-of-life replacements into renewals and budgets, and patch, not to wait passively or panic-buy.
7. **Hybrid now, agility always.** Explain hybrid key exchange as the hedge against flaws in new algorithms. Treat this transition as the first use of a lasting ability to change cryptography.
8. **Calm with urgency.** "Start now. Don't panic." Urgency comes from data lifetime and dependencies, not fear.
9. **Vendor neutral.** Skepticism of big technology companies and government agencies is widespread and sometimes earned. We name sources and their interests, recommend no products, and give people what they need to check claims themselves.

## Non-goals

- A scanner, database, dashboard or hosted service (see the charter's "What changed").
- Certifying or scoring anyone.
- Predicting when a cryptographically relevant quantum computer will exist. We work with ranges and data lifetimes.
- Cryptocurrency investment or protocol advice, beyond treating digital assets as an organizational dependency.
- Personal security coaching beyond the short answer above.
- Replacing independent technical review, accountable decision-makers, or CSA's peer-reviewed research.

## Risks and assumptions

| Risk or assumption | Why it matters | What we do |
|---|---|---|
| Attention fades after the December news ("they'll forget in a few weeks") | Demand may drop before deadlines do | Lean on enduring triggers: renewals, insurer and customer questions, audits, the 2030–2035 dates |
| Facts change quickly | Stale guidance misleads | Dated sources, staleness warnings, a quarterly refresh (G5) |
| Assistants follow instructions unevenly | A skill that works in one may fail in another | Graded runs per assistant (G6); safety rules repeated in every skill |
| The CSA name on unreviewed guidance | Reputational harm if wrong | Labelled as a preview with its review status; invite independent technical review before 1.0 |
| Skepticism spills onto us | People may dismiss the guidance as hype | Primary sources, labelled uncertainty, no product promotion (choices 4 and 9) |
| No usage data | We can't see who it helps | Proxy measures, invited feedback, and community and news research each quarter (G7, G8) |
| Assumption: published deadlines hold (NIST deprecation after 2030, disallowance after 2035, CNSA 2.0 dates) | Plans are built on them | Track issuers' changes; plans state which dates they rely on |

## Open decisions for the maintainer

1. **Release bar for 0.2.0.** Proposed: all safety cases pass in each supported assistant. Other failures ship as published known issues.
2. **Managed providers as a fourth audience.** Proposed: yes, after 0.2.0, as a short provider-facing skill.
3. **Independent review before "1.0".** Proposed: release 0.2.0 as a labelled preview and invite a CSA working group or independent cryptographers to review it for 1.0.
4. **Feedback channel in the skills.** Proposed: GitHub issues, plus a CSA address if one is chosen, rather than a personal address.

## How this page is maintained

Review it at each release and after each quarterly community and news review. Changes go through a pull request that says what evidence prompted them.
