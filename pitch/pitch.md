# CSA Post-Quantum Cryptography Guidance — reusable pitch deck

*Because cryptography is everyone's responsibility now.*

Based on release 0.1.0 · December 2026. Adapt to your audience; retain evidence, caveats and attribution.

Credit when you reuse it: "CSA Post-Quantum Cryptography Guidance — project contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance, modified if applicable." Don't suggest that CSA endorses your adaptation. The HTML counterpart uses the proprietary CSA Component Library; see [README](README.md) for permissions and presentation instructions. Slide breaks are `---`.

## 01 — CSA Post-Quantum Cryptography Guidance

*Because cryptography is everyone's responsibility now.*

**Start now. Don't panic.**

**Sound technology. Sound security. Intelligent business decisions.**

Technical and security foundations, integrated with business expertise and adapted to your maturity.

*Old keys lose their strength*  
*Trust must change before it fails*  
*We adapt in time*

> **Speaker notes:** Introduce this as CSA Post-Quantum Cryptography Guidance. The immediate catalyst is cryptographic modernization; the enduring objective is agility. This is a reusable pitch for an internal sponsor, not an assertion of approved CSA policy.

---

## 02 — Start now. Don't panic.

*CSA research since 2015. NIST algorithm selection in July 2022. First final standards in August 2024. The direction is known; deployment takes time.*

- **2027–2029:** Commercial roadmaps — Cloudflare end-2027; Microsoft, Google Cloud and Tencent Cloud 2029.
- **2030–2031:** Priority milestones in US, European, Canadian and UK guidance; Australia targets broader migration by 2030.
- **2035:** Broader migration targets in several government roadmaps.

**In June 2026 Microsoft moved its target from 2033 to 2029; in December Cloudflare moved its target from 2029 to the end of 2027. Different dates and stated drivers; not proof of a universal break.**

Use existing budgets, renewal cycles and validated capabilities where risk permits. Prioritize by data lifetime, business value, exposure and foundational trust; not every system needs the same timetable.

Sources / next steps: [NIST selection and standards chronology](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/csa-pqc-publications.md#from-research-to-operational-adoption) · [CSA research since 2015](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/csa-pqc-publications.md) · [Current migration timeline and evidence](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/data/README.md) · [US EO 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

> **Speaker notes:** Microsoft announced its revision June 30; Google Cloud published its roadmap August 11 and Tencent Cloud November 18; ONCD/NSA/CISA and AWS December 2; Cloudflare December 3. AWS gives no completion date. Distinguish vendor roadmaps, standards transitions and jurisdiction-specific obligations. No implication of foreknowledge of particular discoveries, identical scope, achieved deployment or safety until the deadline. See the full chart with announcement dates and original sources. NIST encouraged preparation in 2022, not production adoption of unfinished specifications. Final standards do not establish vendor availability or customer deployment. Different implementation timelines are not evidence of negligence. The message is action without panic, not a promise of low costs or permission to delay urgent work.

---

## 03 — From publishing research to delivering expertise.

*Eleven years of CSA quantum-safe research provide the foundation. AI lets us deliver that expertise interactively, adapted to each organization.*

- **Foundations:** Existing CSA and upstream technical/security research, standards and evidence

- **Integrated expertise:** Business, financial, procurement and operational reasoning through AI prompts and skills

- **Outcomes:** Help the team choose its next step and test it, at a depth that fits its needs and maturity

**Build readiness. Strengthen your decision-making.** Complement reports with AI-powered tools and assistance that help people accomplish the work.

Sources / next steps: [CSA quantum-safe research since 2015](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/csa-pqc-publications.md)

> **Speaker notes:** Reports remain essential. We are extending research delivery through zero-install skills and existing tools, not building a cryptographic scanner or a hosted AI service. The skill researches and explains suitable existing tools, then helps interpret results. Secure access to authorized tools complements CSA's MCP security work.

---

## 04 — Help organizations climb the maturity ladder.

*Adapt to individual expertise and organizational maturity separately; find the evidence that changes the decision.*

- **Know:** Assets, versions, patches, documentation and configured capabilities

- **Measure:** Actual negotiation, telemetry, client identities and ownership

- **Decide:** Business dependencies, costs, options, validation and safe enforcement

**Help newcomers step by step; support experts with precise evidence. Use existing tools and validate results.**

> **Speaker notes:** Capability, configuration and actual usage are distinct. Logs can count requests rather than handshakes. Distinguish connections from people, accounts and organizations. Work on authorized assets and keep private correlations in the user's environment. The maturity ladder is not mandatory or a score; assess technical, security, operational, business, financial, procurement and governance capabilities independently.

---

## 05 — Same traffic statistic. Different business decision.

*Both hypothetical environments have 100,000 monthly handshakes; 50% use classical-only key establishment.*

- **1 partner:** Accounts for all 50,000 classical-only handshakes and is known to be incompatible. 0.01% of 10,000 accounts; $200,000 monthly associated revenue; expected upgrade in three months.

- **5,000 consumers:** Account for the same 50,000 handshakes and are known to be incompatible. 50% of 10,000 accounts; older devices and varied upgrade options. Revenue impact needs investigation.

**Compare the cost of action, inaction and delay. Associated revenue is not revenue lost.**

Sources / next steps: [Run the live demo](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/examples/business-impact.md) · [Evaluation checklist](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/examples/evaluation.md)

> **Speaker notes:** Run the example with and without the skill. Give the assistant the fictional counts and check whether it asks what was measured, identifies telemetry the team could verify, and explores staged enforcement and alternatives. All numbers are fictional. The partner's timeline is not guaranteed; classical negotiation alone is not proof of incompatibility. No measured AI cost savings are claimed.

---

## 06 — Act now. Prepare next. Watch continuously.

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

*Every organization applying the guidance can help improve it.*

- **Reference:** Reuse existing research and datasets; find or propose reusable source descriptions in SecID.

- **Contribute:** GitHub issues and pull requests; AI helps prepare public evidence and ideas.

- **Review & publish:** Every contribution gets independent evidence checks and an AI review; people decide the cases the AI review refers to them.

**Use what already exists: paste the standalone skill into an AI assistant and contribute on GitHub. No separate service or scanner.**

Sources / next steps: [NCSC-NL precedent](https://github.com/NCSC-NL/log4shell) · [SecID](https://secid.cloudsecurityalliance.org/)

> **Speaker notes:** Inspired by NCSC-NL Log4Shell. Contribute public verifiable facts, or label practical ideas as proposals. Never submit private customer data, logs or keys. Verify source rights and obtain explicit permission before submitting. Use GitHub for contributions; verify future integration availability.

---

## 08 — Start a pilot. Bring the evidence to your sponsor.

*A small, real assessment is more useful than another speculative roadmap.*

- **Internal champion:** Propose one critical service, an owner and an authorized AI environment.

- **Security + business team:** Use the skill with existing tools; validate the evidence, costs and migration options.

- **Sponsor:** Confirm the service and owner, and set a date to test the migration, including interoperability and rollback.

**CSA's joint statement asks organizations to start with one critical service within 30 days. A pilot like this is one way to take that step.**

Sources / next steps: [CSA's joint statement](https://cloudsecurityalliance.org/accelerating-pqc) · [Copy the skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/SKILLS.md) · [Project charter](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/docs/PROJECT.md) · [Contribute](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/.github/CONTRIBUTING.md)

> **Speaker notes:** For other organizations the ask is a small pilot, not new infrastructure or a blanket upgrade mandate. Measure time and quality of decisions, review effort, useful findings and outcomes, and report them to the sponsor. Publishing anything is optional and separate: only approved, publicly verifiable facts or a synthetic example, since a single partner's traffic share or revenue can identify it. The joint statement was published December 4, 2026 and signed by 47 organizations; it also asks technology providers for a migration plan customers can use.
