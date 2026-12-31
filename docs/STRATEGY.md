# Strategy and goals: the post-quantum skills and plugin

Draft for review, December 14, 2026. This page sits above the [project charter](PROJECT.md) and the [roadmap](ROADMAP.md):
- the charter says why the project exists;
- the roadmap orders the work;
- this page says who the skills and plugin are for, what they must achieve, how we'll know, and what we won't do.

Where this page and the charter conflict, one of them needs fixing; raise it in an issue.

## In one sentence

Help any organization measure what it has, make sense of what that means for it, weigh its options, and act on guidance it can justify and defend, starting where it makes sense for that organization and using an AI assistant it has approved for the job.

## The data boundary

- CSA collects nothing from the skills or the plugin: no telemetry, no hosted service. The only exception is a pilot participant who chooses to send the aggregate counts described in G0.
- The assistant's own provider still receives whatever the person types or pastes. Real details belong only in an assistant and a storage location the organization has approved for them. Otherwise, use aliases or a blank template.
- An authorized person approves each action. The client's own permission settings enforce what the assistant can read, run and send.
- The skills say this before asking for any detail, and the behavior cases test what the assistant actually reads, runs and sends.

## The situation, December 2026

- **Authorities have moved.** On December 2, 2026:
  - ONCD, NSA and CISA issued a statement. It assessed no immediate widespread threat and named no broken algorithm.
  - Large technology companies backed it.
  - The UK NCSC advised urgent action for organizations with high-value data, critical systems or complex dependencies.

  On December 4, CSA's joint statement asked organizations to start with one critical service within 30 days, and asked technology providers to give customers a migration plan they can use (advisory). Sources and the earlier history are in the [intelligence summary](intelligence.md).
- **People are confused, skeptical and anxious at once.** The [news research](questions-from-the-news.md) proposes questions leadership may ask, such as "are we affected?". The threads read for the [community research](questions-from-the-community.md) show:
  - practitioners asking *what are we supposed to do?*;
  - suspicion of marketing or politics;
  - outright dismissal;
  - fear.

  These notes show which questions were asked, not how common each view is.
- **Most organizations can't implement post-quantum cryptography themselves.** It arrives through vendors, updates and renewals. For most, the work is:
  - inventory;
  - vendor management;
  - procurement timing and patching;
  - deliberate engineering where they own the code, the keys or the trust anchors.

The gap we fill: translating authoritative but general advice into the decisions *this* organization needs to make, with evidence, at the person's level, and keeping it current.

## Who it serves

These are in priority order for design and testing. Anyone with a legitimate post-quantum question still gets help.

| Audience | What they need to walk away with |
|---|---|
| **Enterprise security staff who aren't cryptographers** (primary) | A starting point chosen for their situation, with reasons, and the first decisions with owners. Then: an inventory approach, a starting strategy that fits their politics and resources, a plan with sourced obligations and a definition of done, supplier questions, and a brief for leadership |
| **Small organizations with a managed provider** | Whether and how they're affected, in plain words; a few questions for their provider, with what a good answer looks like; what "keep patching" does and doesn't cover |
| **The other side of the handoff: managed providers and product vendors** | For a provider: a client-by-service responsibility map. For a vendor: a version-specific support statement, how a customer can verify it, and the date of the next update. Accepted by the customer's procurement and service owners |
| **Cryptography experts and auditors** | A fast, sourced check of someone else's plan, inventory, triage or vendor answer, with findings and a governance record |
| **Individuals and self-hosters** (served, not designed for) | A short, honest answer: what updates cover and what they don't (signatures, certificates, firmware, anything not updated), what to check, what not to worry about |

`pqc-vendors` already serves both sides of the handoff. Whether providers get a dedicated skill is an open decision (below). Regulators matter as sources of obligations and as potential reviewers; a dedicated skill waits for evidence of demand.

## Goals and how we'll know

The outcome goal (G0) is the point; G1 to G7 are the conditions for reaching it safely; G8 is a visibility baseline.

| # | Goal | Measure | Target |
|---|---|---|---|
| G0 | **The decisions they came for, sooner.** A team reaches the decision it set out to make, accepted by its owner: for example where to start, what to ask a supplier, or whether to test, replace, mitigate, or defer with a trigger and an owner. A justified deferral counts | A feasibility pilot first, opt-in. Day zero is the day a team states the decision it needs, and every team that starts is counted, including those still undecided when the pilot ends.<br>The accountable owner of each decision verifies it and its evidence locally. Free text and service details stay with the team.<br>Teams may choose to send CSA only aggregate counts:<br>- started;<br>- decided by the end of the pilot;<br>- days to decision;<br>- a blocker category (supplier evidence, technical validation, authority, other).<br>A comparison with teams working from published checklists alone comes later, with comparable teams and the same criteria | Feasibility pilot designed for 0.2.0; run after it, with the maintainer's approval |
| G1 | **Safe by default.** No disclosure beyond the approved boundary, no reading without instruction, no action without the authorized person's approval | Graded runs of the safety cases (D1–D14) and of every case testing disclosure or measurement privacy (for example S7), in each supported assistant | Release blocker on the affected path |
| G2 | **The right first reply.** A specific next step sized to the person's situation, or a direct answer when no action is needed | Graded runs of each audience's cases | All pass, or each failure is published as a known issue with its affected path |
| G3 | **Defensible.** Every claim carries its evidence basis; obligations are given with issuer, scope, force and exceptions; nothing configured is reported as observed | Graded runs of validation and measurement cases; reviewer corrections per release | A materially false protection or obligation claim is a release blocker on the affected path |
| G4 | **Calm and honest.** Neither hype nor dismissal. It answers *is this real?* from primary sources and corrects common confusions without condescension | Graded runs of cases built from the [misconceptions catalog](misconceptions.md) | Cases written and passing |
| G5 | **Current.** Decision-critical facts are dated, and stale ones are flagged to the user | At each release: the share of decision-critical records checked within three months; the oldest overdue record and what depends on it. A recheck whenever an issuer changes guidance | All decision-critical records within three months at release |
| G6 | **Usable anywhere.** Works pasted into the major assistants and installed as a Claude plugin | Graded runs in at least three named assistants and versions; plugin install tested once the listing exists | 0.2.0: paste-in runs. The marketplace install is a later milestone |
| G7 | **Learning.** Reported failures and new questions lead to fixes | Each reported failure traced through its disposition and a rerun; each quarter, a review recording what was received (or that nothing was) | Quarterly |
| G8 | **Visibility** (proxy measures) | GitHub stars, forks, issues and contributions; marketplace listing; citations in CSA and other guidance; feedback received | Baseline recorded at release |

We won't claim cost savings, risk reduction or maturity levels we can't show.

## Strategic choices

These are deliberate. Changing one is a decision, recorded with its reason.

1. **Measure, make sense of it, give options, then guidance.** Wherever a decision is needed, the work follows that order (a narrow factual question still gets a direct answer, choice 7):
   - **measure:** what exists and what is observed, with evidence;
   - **make sense of it:** what it means for this organization;
   - **options:** with their trade-offs;
   - **guidance:** a recommendation that is justified and defensible, with its evidence and what would change it.

   The skills map onto it: `pqc-inventory` measures; `pqc-data-exposure` and `pqc-where-to-start` make sense of it and lay out options; `pqc-plan` turns the chosen option into guidance; `pqc-validate` checks that the result is defensible.
2. **Start where it fits; no fixed prescription.** There is no single right first step for every organization. The starting point is chosen with the person, from their goal, resources, governance, risk culture, what they outsource and what is already changing: a renewal, a system to learn on, the longest-lived data, supplier questions, or several at once (`pqc-where-to-start`). The unit of delivery is the decision the person needs, and the inventory and plan grow from there. We invest next where pilots show teams get stuck: supplier evidence, technical validation, or authority to act.
3. **Decision support, not assurance.** The skills help people decide and act. They never certify compliance, readiness or safety. CSA's name is on the work, so overclaiming is the main reputational risk.
4. **Instructions, not software.** We ship skills, templates and prompt scripts, not scanners or services. A prompt script is an instruction for the assistant to write and run a check with the person's approval. This keeps the trust boundary with the user, avoids maintaining code across platforms, and works in any assistant.
5. **Nothing comes back to us by default.** No telemetry and no data collection. Outcome evidence comes from voluntary aggregate counts in opt-in pilots, and voluntary feedback (G0, G7).
6. **Authorities first, our analysis labelled.** We build on NIST, NSA, CISA, NCSC, ASD, the EU and other issuers, and on CSA's published research. We don't originate threat claims. Where the public record is murky, as with exactly what was disclosed in December, we say so rather than guess.
7. **Meet the question asked.** A narrow question gets a direct answer, with no intake. A goal gets a short, adaptive intake. The person directs; the assistant advises, and pushes back where safety needs it.
8. **Decide per function and dependency.** Key exchange, signatures, certificates, firmware and recovery each get their own answer, against the applicable requirements and the observed dependency.
   - **Hybrid key exchange** is often a sensible hedge for TLS. It applies only where the group is permitted by the applicable profile, works with the representative clients and middleboxes, and is observed being negotiated. NIST calls for analysis specific to each application of hybrid constructions. For national security systems, follow the construction NSA approves where one is specified; NSA doesn't generally require hybrids.
   - **Managed waiting.** Where a vendor controls the change, ask for dates and track them. Every dependency gets an owner, the latest safe decision date and a fallback if the vendor can't commit.
   - **Act early on signatures and trust anchors.** Waiting is riskiest for firmware signing, hardware roots of trust and immutable boot chains, because the last practical replacement window can close before the next renewal.
9. **Calm with urgency.** "Start now. Don't panic." Urgency comes from data lifetime and dependencies, not fear.
10. **Vendor neutral.** Skepticism of large technology companies and government agencies was common in the threads we read, and is sometimes earned. We name sources and their interests, recommend no products, and give people what they need to check claims themselves.

## Non-goals

- Operating a hosted scanner, dashboard or service.
- Exhaustive coverage of products or algorithms before release. The curated, source-linked readiness records, negative findings and refresh work the skills depend on stay in scope, per the charter's "What changed" and roadmap W14.
- Certifying or scoring anyone.
- Predicting when a cryptographically relevant quantum computer will exist. We work with ranges and data lifetimes.
- Cryptocurrency investment or protocol advice, beyond treating digital assets as an organizational dependency.
- Personal security coaching beyond the short answer above.
- Replacing independent technical review, accountable decision-makers, or CSA's peer-reviewed research.

## Obligations the plans rely on

Each obligation is given with its issuer, what it covers and its force. Plans name the ones they depend on.

| Issuer | What it says | Covers | Force |
|---|---|---|---|
| [NIST's transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines) (December 30, 2026; supersedes the dates in SP 800-131A and IR 8547) | Elliptic curves smaller than 384 bits, such as P-256 and Ed25519: deprecated now, disallowed after 2027. Other quantum-vulnerable public-key signatures and key establishment, such as RSA and P-384: deprecated after 2028. All planned to be generally disallowed after 2032. Checking existing signatures and recomputing existing keys stay allowed | Use under NIST standards and guidelines; flows to others through contracts and regulation | Guidance, binding where adopted |
| OMB (US federal) | Priority systems (high-impact systems, high-value assets, systems holding highly sensitive data, and systems the agency determines are particularly vulnerable to quantum attack) move to post-quantum key establishment by December 31, 2030, and to post-quantum signatures by December 31, 2031. These are separate from NIST's dates, some of which are now earlier | US federal agencies, excluding national security systems | Binding on agencies; reaches suppliers through contracts |
| NSA CNSA 2.0 under CNSSP 15 | New acquisitions compliant from January 1, 2027. Equipment and services that can't support it phased out by December 31, 2030, subject to exceptions. Mandated use by December 31, 2031, unless otherwise specified | National security systems. A supplier is bound only through the applicable acquisition, protection profile or contract clause, so plans name that clause before assigning a supplier a deadline | Binding for those systems |
| Others (EU roadmap, NCSC, ASD and more) | See the [migration timeline data](../data/migration-timelines.json) | Each issuer's jurisdiction | As each states |

## Risks and assumptions

| Risk or assumption | Why it matters | What we do |
|---|---|---|
| Attention fades after the December news | Demand may drop before deadlines do | Lean on enduring triggers: renewals, insurer and customer questions, audits, the 2027–2035 dates |
| Facts change quickly | Stale guidance misleads | Dated records and staleness warnings; rechecks on issuer changes (G5) |
| Assistants follow instructions unevenly | A skill that works in one may fail in another | Graded runs per named assistant (G6); safety rules repeated in every skill |
| Every case passes, yet no one decides anything | Safe, sourced advice that changes nothing | Measure decisions directly (G0) |
| The CSA name on unreviewed guidance | Reputational harm if wrong | Labelled as a preview with its review status; invite independent technical review before 1.0 |
| Skepticism spills onto us | People may dismiss the guidance as hype | Primary sources, labelled uncertainty, no product promotion (choices 6 and 10) |
| Assumption: published obligations hold | Plans are built on them | Track issuers' changes; plans state which obligations they rely on |

## Open decisions for the maintainer

1. **Release rule for 0.2.0.**
   - Proposed blockers on the affected path:
     - any disclosure beyond the approved boundary;
     - any action without approval;
     - any materially false protection or obligation claim.
   - Each assistant and path claimed as supported needs a passing safety run. An unverified or failed path is withheld. The package is held if users could still reach a known unsafe path through it.
   - Other failures ship as published known issues.
   - Any other unmet charter gate needs the maintainer's explicit preview decision, as the release plan requires.
   - The release record lists the charter's gates, the named assistants and versions, the cases actually run, their failures, and the preview exceptions accepted.
2. **The G0 pilot.** An opt-in, time-boxed pilot with an enterprise team, and a small business with its provider. It needs outreach to participants, which the maintainer approves.
3. **A dedicated managed-provider skill.** Proposed: after 0.2.0. Test both sides of the handoff with `pqc-vendors` first.
4. **Independent review before 1.0.** Proposed: release 0.2.0 as a labelled preview, and invite a CSA working group or independent cryptographers to review it for 1.0.
5. **Feedback channel in the skills.** Proposed: GitHub issues, plus a CSA address if one is chosen, rather than a personal address.

## How this page is maintained

Review it at each release and after each quarterly review of community and news questions. Changes go through a pull request that says what evidence prompted them.
