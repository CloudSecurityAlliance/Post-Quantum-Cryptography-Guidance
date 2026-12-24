# Post-quantum readiness — reusable pitch deck

*Because cryptography is everyone's responsibility now.*

Based on release 0.1.0 · December 2026. Adapt to your audience; retain evidence, caveats and attribution.

The deck argues for ideas, not for any organization: start now without panic, decide from evidence, and test one service. Present it as your own proposal.

Credit when you reuse it: "CSA Post-Quantum Cryptography Guidance — project contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance, modified if applicable." Don't suggest that CSA endorses your adaptation. The HTML counterpart uses the proprietary CSA Component Library; see [README](README.md) for permissions and presentation instructions. Slide breaks are `---`. The `<!-- slide: ... -->` comment under each heading sets the HTML deck's label and background; `build_pitch.py` generates `pitch.html` from this file.

## 01 — Post-quantum readiness

<!-- slide: label="The idea" surface="dark" -->

*Because cryptography is everyone's responsibility now.*

**Start now. Don't panic.**

**Sound technology. Sound security. Intelligent business decisions.**

Decisions grounded in technical and security evidence, weighed against business needs and adapted to your organization's maturity.

> **Speaker notes:** Present this as your proposal to an internal sponsor. The immediate catalyst is cryptographic modernization; the enduring objective is cryptographic agility. The open CSA Post-Quantum Cryptography Guidance is one tool for doing the work; the case doesn't depend on it. Nothing in the deck is CSA policy or a CSA endorsement of your proposal.

---

## 02 — Start now. Don't panic.

<!-- slide: label="Why now" surface="light" cards="figures" -->

*NIST algorithm selection in July 2022. First final standards in August 2024. The direction is known; deployment takes time.*

- **2027–2029:** Commercial roadmaps — Cloudflare (all products), Microsoft (critical products and services, to hybrid cryptography) and Okta (Okta and Auth0 products) end-2027; AWS 2027 component targets, no overall date; Google Cloud and Tencent Cloud 2027 partial milestones, broad readiness by 2029.
- **2030–2031:** Priority milestones in US, European, Canadian and UK guidance; Australia targets broader migration by 2030.
- **2035:** Broader migration targets in several government roadmaps.

**In June 2026 Microsoft moved its target from 2033 to 2029; in December Cloudflare, and then Microsoft for critical products and services, moved theirs from 2029 to the end of 2027. Different dates and stated drivers; not proof of a universal break.**

Use existing budgets, renewal cycles and validated capabilities where risk permits. Prioritize by data lifetime, business value, exposure and foundational trust; not every system needs the same timetable.

Sources / next steps: [NIST selection and standards chronology](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/csa-pqc-publications.md#from-research-to-operational-adoption) · [Current migration timeline and evidence](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/data/README.md) · [US EO 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

> **Speaker notes:** Microsoft announced its revision June 30; Google Cloud published its roadmap August 11 and Tencent Cloud November 18; ONCD/NSA/CISA and AWS December 2; Cloudflare December 3; AWS (dated component targets) and Okta December 16; Microsoft December 18 (critical products and services, to hybrid cryptography; plan details promised for late January 2027). AWS gives no overall completion date. Distinguish vendor roadmaps, standards transitions and jurisdiction-specific obligations. No implication of foreknowledge of particular discoveries, identical scope, achieved deployment or safety until the deadline. See the full chart with announcement dates and original sources. NIST encouraged preparation in 2022, not production adoption of unfinished specifications. Final standards do not establish vendor availability or customer deployment. Different implementation timelines are not evidence of negligence. The message is action without panic, not a promise of low costs or permission to delay urgent work.

---

## 03 — From reading guidance to applying it.

<!-- slide: label="The approach" surface="gradient" -->

*Standards, government guidance and research describe the changes needed; how binding each is depends on the service and its obligations. AI assistance can help apply that knowledge to your own services, budget and maturity.*

- **Foundations:** Published standards, government guidance, vendor evidence and research

- **Integrated expertise:** Business, financial, procurement and operational reasoning, applied through an AI assistant

- **Outcomes:** Help the team choose its next step and test it, at a depth that fits its needs and maturity

**Build readiness. Strengthen your decision-making.** Complement reports with AI assistance that helps people do the work.

Sources / next steps: [Source guide](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/sources.md)

> **Speaker notes:** Reports remain essential. The pilot can use AI assistants and tools you already have; it doesn't need a new cryptographic scanner or hosted service. An optional assessment skill, such as this guidance's, researches and explains suitable existing tools, then helps interpret results. Use only AI environments your organization has authorized.

---

## 04 — Help organizations climb the maturity ladder.

<!-- slide: label="The practical value" surface="light" -->

*Adapt to individual expertise and organizational maturity separately; find the evidence that changes the decision.*

- **Know:** Assets, versions, patches, documentation and configured capabilities

- **Measure:** Actual negotiation, telemetry, client identities and ownership

- **Decide:** Business dependencies, costs, options, validation and safe enforcement

**Help newcomers step by step; support experts with precise evidence. Use existing tools and validate results.**

> **Speaker notes:** Capability, configuration and actual usage are distinct. Logs can count requests rather than handshakes. Distinguish connections from people, accounts and organizations. Work on authorized assets and keep private correlations in the user's environment. The maturity ladder is not mandatory or a score; assess technical, security, operational, business, financial, procurement and governance capabilities independently.

---

## 05 — Same traffic statistic. Different business decision.

<!-- slide: label="Demo / business case" surface="gradient" -->

*Both hypothetical environments have 100,000 monthly handshakes; 50% use classical-only key establishment.*

- **1 partner:** Accounts for all 50,000 classical-only handshakes and is known to be incompatible. 0.01% of 10,000 accounts; $200,000 monthly associated revenue; expected upgrade in three months.

- **5,000 consumers:** Account for the same 50,000 handshakes and are known to be incompatible. 50% of 10,000 accounts; older devices and varied upgrade options. Revenue impact needs investigation.

**Compare the cost of action, inaction and delay. Associated revenue is not revenue lost.**

Sources / next steps: [Run the live demo](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/examples/business-impact.md) · [Evaluation checklist](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/examples/evaluation.md)

> **Speaker notes:** Optionally, run the example live with an AI assistant, with and without the assessment skill. Give it the fictional counts and check whether it asks what was measured, identifies telemetry the team could verify, and explores staged enforcement and alternatives. All numbers are fictional. The partner's timeline is not guaranteed; classical negotiation alone is not proof of incompatibility. No measured AI cost savings are claimed.

---

## 06 — Act now. Prepare next. Watch continuously.

<!-- slide: label="The response" surface="light" -->

*Enable stronger mechanisms where practical; enforce them where evidence and compatibility justify it.*

- **Days:** Understand exposure and obligations; find tools and low-regret improvements.

- **Weeks:** Upgrade supported endpoints; test and measure PQC negotiation.

- **Months:** Prioritize investments; coordinate counterparties; stage stronger enforcement.

- **Years:** Modernize trust infrastructure, retire legacy dependencies and maintain agility.

**Watch PKI, root keys, signing, recovery and standards. PQC key exchange is not PQC authentication; test them separately.**

Use planned IT renewals and make appropriate PQC and agility part of new purchases. [Procurement guidance](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/procurement.md).

> **Speaker notes:** These are proposed horizons, not deadlines or permission to defer urgent risks or binding obligations. Historical exposure and difficult legacy equipment remain concerns. Public certificate infrastructure depends on browser and CA ecosystem changes.

---

## 07 — Coordinate rather than duplicate.

<!-- slide: label="Working together" surface="light" -->

*Start the pilot with the guidance, tools and evidence that already exist; identify gaps as you assess the service. Share what you learn.*

- **Reference:** Reuse existing research, datasets and tools before building your own.

- **Contribute:** Share public, verifiable lessons with peers and open projects; AI can help prepare them.

- **Verify:** Check shared evidence independently before relying on it, whoever published it.

**Use what already exists: an AI assistant, existing tools and open guidance. The pilot doesn't need a new service or scanner.**

Sources / next steps: [NCSC-NL precedent](https://github.com/NCSC-NL/log4shell) · [SecID](https://secid.cloudsecurityalliance.org/)

> **Speaker notes:** Inspired by NCSC-NL Log4Shell. Share public, verifiable facts, and label practical ideas as proposals. Never share private customer data, logs or keys. Verify source rights and obtain explicit permission before sharing.

---

## 08 — Start a pilot. Bring the evidence to your sponsor.

<!-- slide: label="The ask" surface="dark" -->

*A small, real assessment is more useful than another speculative roadmap.*

- **Internal champion:** Propose one critical service, an owner and an authorized AI environment.

- **Security + business team:** Assess the service with existing tools and an authorized AI assistant; validate the evidence, costs and migration options.

- **Sponsor:** Confirm the service and owner, and set a date to test the migration, including interoperability and rollback.

**A December 2026 joint statement, signed by dozens of organizations, calls for starting with one critical service within 30 days. A pilot like this is one way to take that step.**

Sources / next steps: [Joint statement](https://cloudsecurityalliance.org/accelerating-pqc) · [Optional assessment skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/SKILLS.md)

> **Speaker notes:** The ask is a small pilot, not new infrastructure or a blanket upgrade mandate. Measure time and quality of decisions, review effort, useful findings and outcomes, and report them to the sponsor. Publishing anything is optional and separate: only approved, publicly verifiable facts or a synthetic example, since a single partner's traffic share or revenue can identify it. CSA published the joint statement on December 4, 2026; 54 organizations had signed it as of December 12, 2026. It also asks technology providers for a migration plan customers can use.
