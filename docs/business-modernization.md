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

### The threat horizon isn't a single moment

Ask whether the data could be worth more to an attacker than the cost of breaking it at any time while it is still sensitive, not only when the first capable machine appears.

- **At first, attacks would probably be expensive.** A [2023 estimate by RAND researchers](https://arxiv.org/abs/2304.14344), which they call extremely rough, puts the electricity to break one public key at about $64,000, on top of the enormous cost of building the machine. They say that, even if one is built, operating it would probably remain the domain of nation-states and large organizations for a significant period.
- **Later, costs may fall.** Estimates of the machine needed have already dropped: for a 2048-bit RSA key, [from a billion physical qubits in 2012 to 20 million in 2019 and about one million in 2025](https://blog.google/security/tracking-cost-of-quantum-factori/). Those are estimates on paper, and they point to a smaller machine, not to less electricity per key: the 2025 design would take about a week, against [about 8 hours for the 2019 one](https://arxiv.org/abs/1905.09749). (The electricity comparison is our arithmetic, assuming similar power per qubit.) That the cost of real attacks would fall once machines exist is our reasoning, not a sourced forecast, and we give no rate or date.
- **Recorded copies don't expire, but keeping them costs money.** The UK's NCSC says that, because storing vast amounts of old data for decades is costly, collecting it now to decrypt later is [only likely to be worthwhile for very high-value information](https://www.ncsc.gov.uk/paper/next-steps-in-preparing-for-post-quantum-cryptography). For organizations that must protect such information for a long time, it calls the possibility of a future machine "a relevant threat now". Our reasoning, not NCSC's: small, easily recognized items, such as keys and credentials, cost little to keep.

So being an unlikely early target is a reason to put other work first. It isn't a reason to call data safe if it must stay secret for decades.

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
