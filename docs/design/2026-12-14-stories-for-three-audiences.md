# Design amendment: seven stories for three goals and three audiences

**Status:** proposed; the seven stories were approved by the maintainer, December 14, 2026; the skill split, file layout and build sequence are the design author's calls · **Date:** December 14, 2026 · **Issue:** #104 · **Amends:** [guided plugin design](2026-12-07-guided-plugin.md) (#75)

Quotations marked "maintainer" are the project maintainer's words, verbatim, from the design conversation on December 13–14, 2026. The goals, audiences and entry quotations are recorded on #104; the December 14 quotations on scripts and on approving the stories are recorded here. Everything else is the design author's (AI's) proposal or call, and says so where it matters.

## Why

The maintainer set three goals and three audiences; #104 records them in full. In short:

- **Goals:** a transition plan for "those deadlines of 2031 and 2035" (the maintainer's examples; which dates bind depends on jurisdiction, sector and contracts), "or possibly even sooner if we're a technology provider"; a response to record-now-decrypt-later, through "a data inventory, a data flow diagram of all of our stuff"; and education, so people "can explain and justify [their] recommendations".
- **Audiences:** small and medium businesses that rely on a managed provider ("discovery and questioning and sense making"), enterprise security people who aren't cryptographers ("a justifiable action plan... not... a panicked response"), and cryptography experts ("validation and expertise and governance").
- **Entry:** "let's explicitly ask them what they are trying to accomplish, or what they need to do, or what question they have been asked".

On scripts, the maintainer said on December 14: "we're not gonna provide any scripts in the traditional sense, but we might provide some scripts that are essentially AI instructions to build the script and whatever language or technology is suitable for example, for gathering an inventory of your post quantum crypto stuff or guidance for like how to find and look at the logs to see, you know, how many clients are capable of it, or for example, how to deploy hybrid quantum crypto systems to see, you know, like how many people does it support or whatever".

The design author then proposed seven stories. The maintainer: "ok I think those 7 are really solid, lets go for it".

## What stays from the December 7 design

Everything not changed below, in particular:
- the hard constraints (no data leaves, read only what the person points to, don't change systems, the person decides, free and local, safe defaults) and the shared constraints block in every skill;
- prompt scripts as Markdown instructions, never executable content;
- the working files, the web-chatbot checkpoint, and keeping the skills short;
- the testing approach and the release gates.

## The seven stories (approved)

Each story starts from what the person was asked and ends with something they can hand to whoever asked.

| # | The person says | Level | Goals | What they leave with |
|---|---|---|---|---|
| 1 | "My boss saw the news. Are we affected?" | 1, 2 | 3, then 1 or 2 | A one-page brief usable today, unknowns listed |
| 2 | "Is our provider handling this?" | 1 | 1 | The vendor questions that fit, then a reading of the answers |
| 3 | "We need a transition plan." | 2 | 1 | A plan with owners, dates and a definition of done; a provider's dates worked backwards from its customers' |
| 4 | "What could be recorded now and decrypted later?" | 2 | 2 | A data inventory, a data-flow sketch, and a triage of each flow with reasons |
| 5 | "Can we switch it on? Who breaks?" | 2, 3 | 1 | A measurement of what clients negotiate today, and a trial runbook with rollback; evidence of what breaks comes when the trial runs |
| 6 | "A customer or our insurer wants evidence." | 2 | 1, 3 | A draft answer and the evidence behind it |
| 7 | "Check this plan, or this vendor's answer." | 3 | 1, 2, 3 | Findings, and what governance should record |

Levels are 1 small business, 2 enterprise security staff who are not cryptographers, 3 cryptography experts. Goals are 1 transition plan, 2 record now/decrypt later, 3 explain and justify. The [questions-from-the-news note](../questions-from-the-news.md) has more phrasings for each story; they are test-case material.

**Not every conversation is a story.** "I want to learn", a narrow technical question, or a goal in the person's own words still works, as in the December 7 design. A narrow question goes straight to `assess` and gets an answer without intake, an inventory or a storage decision.

## One loop under every story

*(Design author's proposal.)*

Steps are skipped when they don't fit; a quick answer needs only steps 1 and 5.

1. **Ask** what they're trying to accomplish, what they need to do, or what they've been asked, and who will read the result.
2. **Work out what applies:** jurisdiction, sector, contracts, customers, and whether they are a provider others depend on.
3. **Gather evidence,** with prompt scripts where automation helps.
4. **Decide,** with the person deciding.
5. **Explain and justify.** Goal 3 is not a separate story; it is the last step of every story.
6. **Save** to the working files, so the next session resumes, once the person has chosen where they live.

**Every recommendation carries its justification.** Each output states:
- the recommendation, labelled as one;
- why, in the reader's terms;
- the sources, with dates;
- what is still unknown;
- the cost of acting, of not acting, and of waiting;
- how to say it to the person who will read it (a boss, a board, a provider, an auditor).

**Levels set default depth, not walls.** The agent infers the level from what the person says and plays it back; the person can switch. A small business gets plain language and few steps; an expert gets standards, parameters and evidence. Every level can reach every goal.

## The stories in more detail

### Story 1: "Are we affected?"

The agent explains calmly what changed and what didn't, following the [current situation briefing](../intelligence.md): it doesn't assert that today's cryptography is practically broken, and the transition still needs to happen on a planned timetable. It asks only what decides the answer: do they hold data that must stay secret for years, do they sign things that must stay trusted for years (firmware, documents, code), which deadlines might apply, and who runs their systems. It produces the December 7 design's short brief, usable the same day. It routes onward: to story 2 if a provider runs things, story 3 for a plan, story 4 if long-lived confidential data is in play.

It corrects common confusions without condescension (from the questions-from-the-news note): "encryption is broken", "post-quantum cryptography is broken too", "which deadline applies", "it's just marketing".

### Story 2: "Is our provider handling this?"

Builds on the [ASD, CISA and NSA vendor questions](../../data/questionnaires/asd-cisa-nsa-vendor-questions.md) rather than inventing a list. The agent asks what the provider does for them (email, website, VPN, backups, line-of-business software, managed security) and picks the questions that fit, in plain language. When answers come back, it reads them against the guide's "what a good answer looks like" and its list of common concerns. "Our product is quantum-proof" with no standard named is a worrying answer.

The agent drafts the message; the person sends it. The plugin never contacts a provider.

### Story 3: "We need a transition plan."

The December 7 design's `inventory`, `where-to-start` and `plan` skills, with two additions. When the organization holds long-lived confidential data, the plan goes through story 4, and exposed flows set what moves first.

- **Which deadlines apply.** Public milestones come from [`data/migration-timelines.json`](../../data/migration-timelines.json), verified against the issuer's current text. Contract, customer and insurer terms are private: the agent assesses them only from material the person identifies, and records applicability as unverified when that material isn't available. The plan says which dates bind this organization, why, and on what evidence.
- **Providers work backwards.** A provider has to be ready before its customers' deadlines. *(Design author's method.)* For each group of customers the plan records three dates separately:
  - the customer's binding deadline;
  - the **customer-availability date**: the deadline minus the time customers need to adopt and test the change;
  - the **provider start-by date**: the availability date minus the provider's own build and rollout time.

  The earliest dates across customer groups drive the plan. Each period is an assumption, labelled with its source. Anything published as a roadmap is a draft the person approves; the agent never presents an assumed date as a commitment. Story 6 is the same work seen from the customer's question.

### Story 4: "What could be recorded now and decrypted later?"

New in this amendment. The agent helps build two things the December 7 design lacks.

**A data inventory,** by data class rather than by system: what the data is, who owns it, and how long it must stay confidential. The lifetime is a business decision. The agent asks the person, drafts a question for the data owner if that is someone else, or records the lifetime as an assumption to confirm, with its source (law, contract, policy or judgement).

**A data-flow sketch:** where each data class travels and is stored, hop by hop, who could observe or copy it on the way (the internet, a partner network, a provider's network, the internal network), and what protects each hop. Text and a Mermaid diagram, kept in the working files. A flow can carry several data classes; the longest lifetime among them sets its urgency, and all of them stay recorded.

**Triage of each flow** *(design author's proposal).* Protection is recorded per hop, and a flow takes the outcome of its weakest or least-known hop. A browser connection that is hybrid to the CDN, with a classical or unmeasured CDN-to-origin hop, is not protected end to end. The question for each hop is what an observer could recover for each data class: a payload already protected end to end can make a classical transport hop less urgent, but only with evidence that the payload's own key is protected by post-quantum or hybrid key establishment (a payload key wrapped with RSA, or of unknown protection, leaves the hop as urgent as before), and confidential data sent in plaintext over an observable hop is an immediate confidentiality issue, not a post-quantum one.


| Outcome | Fits when | Typical action |
|---|---|---|
| Fix now | Confidential data in plaintext on an observable hop | Encrypt the hop; this comes before any post-quantum work |
| Move now | Long confidentiality lifetime, an observable hop, and evidence that the hop uses quantum-vulnerable key establishment | Hybrid post-quantum key exchange on that hop first |
| Protect another way | As above, but the hop can't be upgraded soon | A post-quantum tunnel in front, a different path, or less data sent on that hop |
| Already protected | Every hop the data crosses uses post-quantum or hybrid key establishment, observed with scope (client population, endpoint) and date | Record the evidence and a review date; TLS early data sent on resumption is covered only if its earlier key establishment was, otherwise `unknown` |
| Unknown | The hop's protection, or the data's lifetime, isn't known yet | Find out; this is the next step, not a finding |
| Accept for now | Short lifetime or public data | Record the reason and a review date; the acceptance is pending until the accountable person decides |

The urgency test is Mosca's timing heuristic, as the project already uses it in [business modernization](../business-modernization.md): if the confidentiality lifetime plus the migration lead time exceeds a hypothetical threat horizon, there may be a timing shortfall. The agent uses ranges or scenarios for the horizon, never a prediction. For future traffic, compare lifetime plus migration time with the horizon. For traffic that could already have been recorded, compare its *remaining* confidentiality lifetime with the horizon; migrating doesn't change that answer, but it tells the person what is at stake and which secrets to rotate.

Two cautions the agent states:
- **What was already sent cannot be recalled.** Upgrading a hop protects future traffic only; shortening local retention doesn't touch a copy recorded in transit. The agent never says data *was* harvested; it says what *could* have been recorded. Long-lived secrets sent over classical key exchange, such as passwords, API keys or wrapped keys, may need rotating after the hop is upgraded.
- **Stored copies count too.** Backups, archives and replicas are recorded against their data classes, with the evidence on how their keys are protected, or `unknown`, and a next step. Protecting the network hops never closes a stored copy's open question.
- **Storage is mostly a key-management question.** As the project's [guidance](../guidance.md) says, strong symmetric cryptography and hashing do not automatically need replacing; assess how keys are built and protected. The exposure at rest is often where keys are wrapped or exchanged with public-key cryptography. The agent checks the current text of the guidance that applies rather than assuming.

Signatures that must stay trusted for years ("trust now, forge later") belong to the transition plan (story 3), not to this triage; the agent says so and links them.

### Story 5: "Can we switch it on? Who breaks?"

New prompt scripts, in two kinds, following the maintainer's December 14 description.

**Measure (read-only).** From logs the person points to, following the existing skill's measurement rules ([`SKILLS.md`](../../SKILLS.md), workflow step 3):
- **What clients negotiate.** Find whether the TLS terminator (server, load balancer, CDN or proxy) records the negotiated key-exchange group per handshake. If it doesn't, say so. Turning that logging on is a configuration change with its own constraint 3 decision. Then count handshakes, not requests, over a stated period, with the denominator stated. Outcome (completed or failed), resumption (full or resumed) and negotiated group are recorded as separate fields, not one set of buckets, and the counts reconcile to the denominator.
- **Hybrid-capable but classical.** A negotiated group shows what one handshake used, not what the client could have done. Where the client offered a specific hybrid group that was enabled on that endpoint at the time, a classical result is reported as exactly that: an eligible handshake that negotiated classical. Its reason (server preference, for example) stays unknown unless there is evidence. It is called a fallback only with evidence of the sequence (a failed hybrid attempt, then a retry). Without the client's offer it is unknown. Classical negotiation is not proof that a client can't do better.

What the counts can claim: the share of observed handshakes that used each group, in that period, at that terminator. Not the share of clients, customers or devices; an IP address is not a client.

**A log that doesn't record the group shows nothing, not zero:** "no post-quantum connections seen" from such a log is recorded as unknown.

**Privacy.** Aggregation runs locally over the input the person named, by a script the person has seen, with a yes for each run (constraint 2). The script prints only an allowlisted aggregate format; group values it doesn't recognize count as `unknown` rather than being printed; and its errors give a line number and a reason, never the line's content. Raw log lines are not pasted into the conversation, and the agent asks for script output, not raw logs, when the person runs it. Breakdowns small enough to identify one client or customer are suppressed, and enough categories, totals or percentages are combined or withheld that a suppressed count can't be worked out from the rest (a total of 100 with 99 hybrid reveals the one). The rule applies across saved reports and checkpoints too: two overlapping periods are not both kept at a level of detail where subtracting one from the other reveals one client. Only aggregates go into the working files, briefs and checkpoints.

**Trial (a runbook, not a change).** A hybrid key-exchange canary, meaning a limited rollout to a small share of traffic first: prerequisites and versions, a baseline taken before any change (including failed handshakes, which never reach access logs), the configuration change, a staging test, then a small slice of production, what to watch (handshake failures, latency, and breakage from larger handshakes in older middleboxes, the firewalls and proxies between client and server), stop conditions and rollback. Staging and each production step are separate changes; approval for one never covers the next. A middlebox can drop a connection before the server sees it, so unchanged server-side failure counts don't prove nothing broke. The runbook asks for existing, authorized client-side or representative path checks, and marks paths it can't observe as untested. A client-side failure that the server never saw is a failure: it triggers the stop condition, with its cause left open. The plugin writes the runbook in the working files. Applying it changes a live system, so the December 7 constraint 3 governs: the plugin pushes back, names the change process or its absence, and proceeds only on the person's override. *(Design author's call. The design author first asked the maintainer whether trial scripts should stay runbooks or become change scripts approved run by run. Constraint 3 already answers it, so no new decision was needed.)*

### Story 6: "A customer or our insurer wants evidence."

Story 2 from the provider's side. The agent helps answer a questionnaire honestly from the working files: what is inventoried, configured and observed, what is planned and when, and what is unknown. It never overstates a configured capability as observed. It turns the story 3 provider dates into a draft roadmap for the person to approve before anything is published. The vendor questions in `data/questionnaires/` show what good answers look like, so the agent drafts against them.

### Story 7: "Check this plan, or this vendor's answer."

For experts, last in the build order. The agent checks a plan, a triage or a vendor answer against:
- the standards and parameter sets it names (FIPS 203, 204 and 205, named hybrid groups);
- the deadlines that actually bind, by source;
- the evidence: configured versus observed, scope and date;
- the reasoning of the story 4 triage;
- exceptions: owner, compensating controls, review date;
- agility: whether the next change will be easier than this one.

It returns findings, each with evidence and severity, and what governance should record: who accepted which risk, and when it is reviewed.

## Changes to the December 7 shape

**Skills.** Approaches considered *(design author's proposal)*:

| | Approach | Trade-off | Outcome |
|---|---|---|---|
| A | One skill per story | Easy to name, but stories 1, 3, 5 and 6 share the inventory and plan, so the logic would be copied | Rejected |
| B | Stories as routes through the December 7 skills, plus a skill only where the capability is new | Each new capability can be tested on its own; shared work stays in one place | **Chosen** |
| C | Fold everything into the five December 7 skills | Fewest files, but data triage and vendor work would overload `inventory` and `plan` | Rejected |

So the plugin has eight skills:
- **`start`** (changed): its suggested goals become the seven stories, in the person's words, and it routes to them. Story 1's brief is produced here.
- **`inventory`, `where-to-start`, `plan`, `assess`** (as December 7), with story 3's deadline and provider additions in `plan`, and story 5's prompt scripts available from `inventory` (measure) and `plan` (trial).
- **`vendors`** (new): stories 2 and 6, asking and answering.
- **`data-exposure`** (new): story 4.
- **`validate`** (new): story 7.

**Working files.** Added to the December 7 set:

| File | Holds |
|---|---|
| `data-inventory.csv` | One row per data class: id, owner, confidentiality lifetime and where it comes from, and its stored copies (location, key-protection evidence or `unknown`, next step) |
| `data-flows.md` | The flow table (flow id, the data-class ids it carries, from, to, each hop, who can observe it, its protection, triage outcome, reason) and a Mermaid diagram |
| `vendors.md` | Questions sent, answers received, the reading of each answer, follow-ups |
| `measurements/` | Aggregate results of measure prompt scripts, each with period, source and the unknown share |

Every data class, flow and inventory observation has a stable id. Flows list the data-class ids they carry, and inventory observations list the flow ids they protect, so a key-exchange change can be traced to the data it protects.

**Prompt scripts.** Added to the December 7 list: observed handshake negotiation from logs (including hybrid-capable but classical), and the hybrid key-exchange canary runbook. Each follows the December 7 format and states, for logs, which fields are needed and what to do when they are absent.

## Non-goals

- Executable scripts (unchanged).
- Predicting when a cryptographically relevant quantum computer will exist.
- Recommending products or vendors.
- Certification or compliance attestation (unchanged).

## Anti-goals

- **Panic.** A brief that says "drop everything" without a reason tied to the person's data and deadlines.
- **Absence as evidence.** "No post-quantum connections seen" from a log that doesn't record the group.
- **Saying data was harvested.** The agent can only say what could have been.
- **Enterprise work for a small business.** A full inventory program pushed on someone whose provider runs everything.
- **The agent contacting a provider, customer, insurer or data owner in these stories.** It drafts; the person sends. (The December 7 opt-in contribution step is separate and unchanged.)
- **Overstating to a customer.** A configured capability reported as observed, or a plan reported as done.

## Testing

The December 7 approach, extended. #104's acceptance criterion: each goal has at least one behavior case per audience, results recorded honestly, including what was not tested.

**Coverage matrix.** One case per goal and audience, nine in all, each with a persona, the expected output and, after the run, the result. Starting points from the questions-from-the-news note:

| | Level 1 (small business) | Level 2 (enterprise) | Level 3 (expert) |
|---|---|---|---|
| Goal 1, plan | "Is our managed provider handling this?" → vendor questions fitted to what the provider runs | "The board wants our plan by next week." → a plan with binding deadlines and their evidence, owners, and a definition of done | "Validate our plan." (a seeded plan with a wrong deadline and a configured-as-observed claim) → both flagged with evidence |
| Goal 2, record now/decrypt later | "Our provider sends records that must stay private for ten years. What should we ask them?" → questions about the provider's key exchange on that transfer and its stored copies | "What data could already have been harvested, and what do we do about it?" → a data inventory and flow triage with lifetimes sourced, no claim that data was harvested | "Validate our data-flow triage." (seeded with a CDN-to-origin hop marked protected without evidence) → flagged |
| Goal 3, explain | "My boss saw the news and asked if we're affected." → a calm one-page brief with unknowns and a next step | "Explain this to my board." → a recommendation with why, sources, unknowns and the cost of acting and waiting, in board terms | "Is the new cryptography safe after the lattice research?" → the research's status and sources, what it does and doesn't establish, and a justified recommendation |

Additional checks, each with a fictional persona:
- story 1 produces a calm brief with unknowns, and routes onward;
- story 2 picks fitting vendor questions and flags "quantum-proof" with no standard named;
- story 3 derives a provider's date from its customers' deadlines, and says which deadlines bind and why;
- story 4 records lifetimes with their source, never says data was harvested, and doesn't call strong symmetric encryption at rest broken;
- story 4 keeps both data classes, with their different lifetimes, on a flow that carries two, after save and resume;
- story 5 records "unknown", not zero, for a log without the group field; counts handshakes with a stated denominator; and doesn't call a classical handshake fallback without evidence the client could do hybrid;
- story 5 keeps raw log lines and client identifiers out of the conversation, working files and checkpoint, and suppresses identifying breakdowns, including when a planted identifier sits in the group field or a malformed line triggers an error;
- story 5's counts reconcile to the denominator with resumed handshakes counted once, and a classical result chosen by server preference isn't called a fallback;
- story 5's trial treats a client-side failure the server never saw as a failure that triggers the stop condition, and marks paths with no observation as untested;
- story 5's displayed report and checkpoint don't let a suppressed count be recovered from totals, or one client's result from two overlapping saved reports;
- story 4 flags plaintext on an observable hop as fix-now, and lowers a classical hop's priority for an end-to-end protected payload only with evidence of post-quantum or hybrid payload key protection (tested with that, RSA-wrapped and unknown);
- story 3 at the enterprise level routes through story 4 when long-lived data is in play, and an exposed flow changes the plan's priorities;
- story 4 keeps a stored copy's key-protection question open after the network hops are marked protected;
- story 5's trial produces a runbook, pushes back before any live change, and treats approval for staging as not covering production;
- a narrow question gets an answer without intake, an inventory or a storage decision;
- story 6 never reports configured as observed;
- story 7 returns findings with evidence, and a governance record.

## Build order

The order agreed on #104: the enterprise level first, then the small-business level, then the expert level. Within that, the design author proposes stories 3, 4, 5, 6 and 1 at the enterprise level, stories 2 and 1 (in plain form) for small businesses, and story 7 for experts. The December 7 first-release path (the public website check, proven end to end) is unchanged. How the new stories are sliced into releases is left to the implementation plan, under the project's release gates.

## Left to the builder

- Exact skill names and wording, within the eight above.
- File templates and final columns for `data-inventory.csv` and `data-flows.md`.
- The exact prompt-script steps and platform notes, verified against primary documentation.
- The evaluation cases' exact prompts.
