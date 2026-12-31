# Procurement and planned IT renewal

**Do not buy another generation of avoidable cryptographic technical debt.** Make appropriate PQC support and cryptographic agility a default requirement for new hardware, software, cloud and managed services, including renewals. Use existing replacement cycles and budgets where risk permits; a planned refresh is an opportunity, not permission to defer an urgent change.

Require appropriate PQC capabilities now where suitable products exist; a vague promise to upgrade later is not sufficient. Verify availability and commitments, and account for exceptions where capabilities do not yet exist. See [business-aware modernization](business-modernization.md).

Evaluate technical suitability and security requirements before comparing lifecycle costs. An inexpensive product that fails a required control or cannot meet an applicable obligation is not an acceptable equivalent. Where several suitable options exist, compare actual incremental cost, support lifetime, evidence, interoperability, customer impact, and future flexibility. See the [integrated expertise model](SCOPE.md#integrated-expertise-model).

## Start with the money already allocated

Map assets and cryptographic functions to expected support life, planned replacement, approved budgets, contract renewals and notice periods, vendor dependencies, and the earliest feasible secure transition. Engage procurement, architecture, security, finance and service owners before specifications and budgets are finalized. Compare normal renewal with accelerating refresh and buying a product that needs early replacement. Distinguish baseline spend (already planned), incremental upgrade or migration spend, and avoided future costs. Use the same horizon and currency; include training, licensing, implementation, revalidation, disruption, data portability, termination, decommissioning and residual value. Do not count the full planned purchase as a security premium or count avoided costs twice.

## Procurement questions and evidence

| Requirement | Evidence to request |
|---|---|
| Relevant standardized PQC functions and profiles | Exact product, SKU, version, cryptographic function and protocol; interoperability, validation/certification where applicable, availability, configuration and deployment evidence. |
| Cryptographic agility | Supported changes to algorithms, parameters, trust anchors, certificates, keys, signing/verification and hardware/firmware dependencies; tested upgrade and rollback path. |
| Lifecycle support | Support and security-update dates, dependencies and service tiers, upgrade eligibility and costs, and commitments covering the intended service life. |
| Missing capabilities | Dated, scoped migration plan with milestones, dependencies, accountable vendor contact, written commitment and acceptance tests; distinguish public roadmap from contractual obligation. |
| Interoperability and exit | Integration tests, migration/export paths, coexistence, alternative suppliers, exit/termination terms and transition assistance. |

For common operating systems, applications and libraries, check a vendor's answer against the [software summary](../data/readiness/summary.md): the earliest release we recorded, the conditions, and the source. It is a starting point, not proof about the product you are buying, and a missing product means only that we have no record. If a vendor names an earlier release than ours, ask for its evidence.

Ask whether features are available now, enabled by default, only offered on a different tier or product, or merely planned. Check both sides of protocols and the entire trust/update chain. Do not treat marketing claims such as “quantum safe” as proof. Do not require irrelevant algorithms on a product with no affected crypto function; derive fit-for-purpose requirements and consider applicable sector rules. A product that supports PQC in one interface may still use classical signatures or insecure dependencies elsewhere.

## Sample RFP language (adapt with procurement and legal counsel)

For the cryptographic functions and service lifetime identified in this specification, the supplier shall describe support for applicable standardized post-quantum mechanisms and cryptographic agility, including exact versions, scope, interoperability, update and recovery mechanisms, and evidence of testing. Where required capabilities are not yet available, the supplier shall provide a documented, time-bound upgrade plan, dependencies, pricing and support commitments for evaluation. Acceptance criteria, remedies, exceptions and exit provisions shall be agreed in the contract. Exceptions shall be limited, risk-assessed, approved and reviewed; no exception waives applicable mandatory requirements.

## Illustrative business case (fictional, not a market quote)

A firewall fleet already has a planned $100,000 refresh. A suitable option with evidenced PQC/upgrade support costs $105,000. A $100,000 alternative has no supported path and might require $100,000 premature replacement plus $20,000 repeat integration. The immediate incremental cost is $5,000, versus a conditional $120,000 future expenditure if early replacement becomes necessary. This is not a prediction or guaranteed saving: check lifecycle, functionality, timing, discounts, residual value and alternative remediation. If the future expense is avoidable or the premium option does not actually support the required functions, revise the comparison. Do not invent a probability.

## Evidence and applicability

- [France ANSSI PQC guidance](https://cyber.gouv.fr/en/technological-and-cybersecurity-challenges/post-quantum-cryptography/) advocates using renewal cycles to manage and potentially lower migration cost and advises against non-PQC product purchases after 2030.
- [Proposed EU Quantum Act, COM(2026) 965](https://publications.europa.eu/resource/cellar/a4c2f277-e8b5-11f1-b745-01aa75ed71a1.0001.02/DOC_1), Article 21, proposes scoped public procurement requirements and documented exceptions; not enacted law as of December 3, 2026.
- [Canada federal SPIN](https://www.canada.ca/en/government/system/digital-government/policies-standards/spin/migrating-government-canada-post-quantum-cryptography.html) includes PQC-related procurement direction for its applicable scope.

Use the [evidence collection](../data/README.md), [maturity guidance](maturity.md), [skill](../SKILLS.md) and [prompts](../skills/prompts.md) to make an environment-specific purchase decision. These are suggested project practices, not a universal legal mandate.
