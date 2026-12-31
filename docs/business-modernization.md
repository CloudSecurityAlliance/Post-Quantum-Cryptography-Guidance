# Business-aware cryptographic modernization

**Start now. Don't panic.** Use risk and opportunity to direct spending, rather than treating every cryptographic dependency as an emergency replacement project. Existing expenditure can reduce incremental migration cost; savings are not guaranteed. This method supports decisions, not a promise that an organization is secure, compliant or able to migrate cheaply.

This is the business and financial application of the [integrated expertise model](SCOPE.md#integrated-expertise-model). Establish technically correct and security-appropriate options first and reassess them as evidence changes; compare their cost, disruption, access consequences, feasibility and timing. Business context shapes risk and the decision, but does not waive legal, safety or other binding constraints. See [independent maturity dimensions](maturity.md#independent-maturity-dimensions).

## Start with the decision and the person

Adapt independently to subject expertise, role, task depth, time, budget, authority, organizational maturity and consequences of error. A beginner may need terminology and step-by-step guidance; an experienced engineer may need precise version-specific evidence and tests; a finance or procurement specialist may need a technical translation into lifecycle costs and commitments. Do not confuse cryptographic expertise with business expertise, or overwhelm a user with a full program when a narrow question suffices.

Distinguish security urgency, operational feasibility and strategic objectives. An organization may invest early to strengthen customer assurance or meet contractual expectations; this is not evidence that a less aggressive organization is negligent. Support urgent action where exposure, trust dependencies or obligations warrant it. See [exposure and urgency assessment](INTERACTION.md#establish-exposure-urgency-and-the-users-objectives).

## Six planning clocks

| Clock | Question |
|---|---|
| Confidentiality lifetime | How long must each data class remain secret? When does disclosure cease to matter, if ever? |
| Authenticity lifetime | How long must signatures, records, identities and trusted updates remain verifiable? |
| Asset lifetime | How long will a device, service or application remain in use or support? |
| Migration lead time | How long do discovery, approvals, dependencies, procurement, testing and rollout take? |
| Renewal cycle | When is the next planned expenditure, upgrade, certificate renewal or contract decision? |
| Threat horizon | Under what plausible scenarios could a relevant security mechanism become inadequate? |

For retrospective decryption, consider required confidentiality lifetime X, migration lead time Y and hypothetical threat horizon Z (Mosca's timing heuristic: X + Y > Z signals a possible timing shortfall). Use ranges or scenarios for Z, not a prediction. Establish collection opportunities and cryptographic applicability; already collected ciphertext cannot be retroactively protected by migrating today. Low confidentiality risk does not imply low authenticity or availability risk. Public weather data may need little secrecy but trusted forecasts, administrative access and software updates still matter. Consider all data within a transaction, not merely its headline purpose.

## Who depends on the system?

Distinguish managed endpoints, partner organizations, API clients, consumers, assistive technology, industrial equipment and public/essential-service users. Establish who controls upgrades, actual compatibility, support life, costs imposed on others, safety and access consequences. Do not infer personal income, disability or identity from device model, IP address or negotiation. Use appropriate aggregate data, voluntary feedback and representative testing. Consider accessible alternative channels, phased enforcement and approved bounded exceptions; do not treat exclusion risk as a reason to ignore a mandatory requirement. Supporting or preferring a mechanism is not the same as enforcing it or retiring fallback.

## Find existing opportunities

| Opportunity | Examples |
|---|---|
| Existing capability | Supported configuration, vendor-managed improvements, enabling appropriate hybrid key establishment, subject to validation |
| Existing operating work | Patching, certificate rotation, application updates, regression tests, disaster recovery exercises |
| Already-planned capital expenditure | Hardware replacement, appliance refresh, infrastructure redevelopment |
| Contractual expenditure | SaaS/cloud renewals, supplier selection, license agreements and support extensions |
| Incremental work | Additional testing, engineering, training, licensing and interoperability |
| Extraordinary investment | Early replacement, major architectural change, specialized hardware migration |
| External dependency | Public roots, browser support, vendor-controlled firmware and managed services |

Use existing tools and business data first. Record baseline spend, incremental cost, disruption, repeat integration, exit, replacement, avoided future cost and uncertainty over a common horizon. Include opportunity cost of displaced security improvements and cost of obtaining further evidence; distinguish associated revenue from incremental losses. Do not invent attack probabilities or assume costs disappear just because a purchase is budgeted. Compare delayed emergency migration scenarios with planned renewal without presenting hypothetical capacity shortages as predictions.

## Stop acquiring avoidable cryptographic debt

Require relevant standardized PQC support and crypto-agility in new purchasing now when suitable solutions exist. Verify the exact function, version, tier, availability, dependencies, deployment, interoperability and upgrade/recovery path. A vague roadmap promise is insufficient. If a needed capability is not available, seek alternatives, dated written commitments, acceptance tests, pricing/support terms, remedies and exit provisions; document and review any residual-risk exception. Do not impose irrelevant algorithms or defer urgent action for a refresh cycle. See [procurement guidance](procurement.md).

## Decision-making under uncertainty and sequencing

Separate known facts, attributed claims, assumptions, unknowns and plausible scenarios. For material choices, compare feasible options, cost of investigation/action/inaction/delay, dependencies, opportunity cost, residual risk and the consequences of being wrong. Use ranges or conditional conclusions instead of invented probabilities or precision. Identify accountable decision owners, validation, reversible low-regret actions, review dates and evidence that would change the plan. Prioritize foundational trust and recovery prerequisites before dependent irreversible changes, but do not impose a universal migration sequence. Explain the next useful step and why it matters; avoid unnecessary cognitive burden or alarm while being candid about urgent exposure.

## Ecosystem capacity and correlated demand

Individual procurement choices are affected by other organizations' choices. A synchronized rush to replace firewalls, HSMs or other appliances could strain component/manufacturing capacity, vendor and integrator support, specialist labor, testing and deployment capacity. Possible consequences include longer lead times, rush premiums, displaced investment, rushed implementations, stranded assets and correlated dependence on a small set of suppliers. These are hypotheses and planning scenarios, not verified present shortages or price forecasts. Early procurement may preserve options but also lock in immature technology; delay may improve capability or expose the organization to capacity constraints. Compare supported software upgrades, staged adoption, existing refresh cycles, contractual options, qualified alternatives and justified urgent replacement; assess actual vendor lead times and market evidence when consequential. Consider distributional impacts on small organizations and essential services. Do not defer urgent or mandatory work solely to save money.

## Decide and act proportionately

For each relevant system establish what it protects and for how long, who depends on it, who controls changes, what can be safely improved now, what already-planned work can be leveraged, what requires separate funding, what delaying costs, and what would trigger reassessment. Prioritize high-risk confidentiality, foundational trust, identity, signing and trusted recovery, as well as applicable obligations. For less exposed systems choose a justified schedule and revisit triggers. Offer bounded low-regret work while investigating higher-impact decisions. Include validation, approval and rollback.

## Evidence and further reading

- [NIST PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography) and [IR 8547](https://csrc.nist.gov/pubs/ir/8547/final): standards, transition and confidentiality timing considerations. For dates, use [NIST's schedule of December 30, 2026](https://csrc.nist.gov/projects/crypto-transitions/timelines), which supersedes IR 8547's.
- [US OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf): scoped federal migration policy and use of existing modernization cycles.
- [France ANSSI PQC guidance](https://cyber.gouv.fr/en/technological-and-cybersecurity-challenges/post-quantum-cryptography/): procurement and planned renewal.
- [G7 call to action](https://cyber.gouv.fr/en/publications/jointly-led-international-publications/preparing-for-the-post-quantum-era-a-call-to-action/): risk and migration planning.
- [Migration evidence and chronology](../data/README.md), [maturity](maturity.md), [scope](SCOPE.md), [task prompts](../skills/prompts.md) and [AI skill](../SKILLS.md).

Check applicability and current sources; no universal deadline or legal requirement is implied.
