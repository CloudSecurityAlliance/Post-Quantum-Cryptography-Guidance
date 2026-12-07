# Maturity and decision economics

Meet users where they are, by service or scope, not an organization-wide invented score. Do not block useful low-regret improvements while gathering more evidence.

| Rung | Question | Evidence / next action |
|---|---|---|
| 1 Asset visibility | What do we own or operate? | Inventory and owners |
| 2 Characterization | What exactly is it? | OS, versions, patches, firmware, support dates |
| 3 Documented capability | What can it do? | Vendor docs, available upgrades, dependencies |
| 4 Configuration | What is enabled? | Algorithms, policies, certificates, trust stores |
| 5 Operational visibility | What is happening? | Logs, negotiated mechanisms, event definitions, authorized tests |
| 6 Counterparties | Who depends on it? | Distinct devices, accounts, suppliers, integrations |
| 7 Business context | Why does it matter? | Transactions, sensitivity, revenue, critical services |
| 8 Impact model | What if we change it? | Costs, alternatives, affected populations, uncertainty |
| 9 Controlled modernization | Can we change safely? | Staging, owners, testing, rollback, exceptions |
| 10 Continuous agility | Can we do this again? | Monitoring, procurement, lifecycle, recovery readiness |

## Independent maturity dimensions

The ladder above describes a practical progression for an individual service or decision; it is not a mandatory sequence or a validated maturity rating. The [integrated expertise model](SCOPE.md#integrated-expertise-model) treats technical correctness and security as foundations, and uses business context and maturity to decide how best to act.

| Dimension | Questions that guide assistance |
|---|---|
| Technical | Are assets, implementations, versions, dependencies and configurations understood? |
| Security | Can threats, actual exposure, trust, controls, obligations and residual risk be assessed? |
| Operational | Can changes be implemented, tested, recovered and maintained safely? |
| Business | Are service criticality, client populations, access, value and counterparties understood? |
| Financial | Can costs, budgets, alternatives, incremental investments and opportunity costs be assessed? |
| Procurement | Can the organization verify supplier claims, contract for capabilities, and exploit renewal windows? |
| Governance | Are decision ownership, approvals, policy, evidence, exceptions and revisit triggers established? |

Assess qualitatively, separately and only as relevant. A capable engineer may lack procurement authority; an experienced executive may need a plain-language explanation; a mature security team may not have good customer or financial data. Distinguish individual expertise from organizational capability, task depth, time and authority. Identify the next useful action, not a fabricated overall score. Low-risk improvements need not await a complete inventory or formal maturity assessment.

## Tool literacy

Establish the question before selecting the tool. Inventory identifies assets; SBOM identifies dependencies, not usage; CBOM identifies cryptographic assets, not necessarily live negotiation; firewall logs depend on protocol and observation point; CRM/finance provide business context, not cryptographic capability. Identify and research available tools, explain their limitations and validate the results. Do not require new software when existing capabilities suffice. For each metric record the time window, event type, denominator, unknowns and confidence. Distinguish connections, requests, unique clients, accounts and organizations. Source IP is not a reliable customer identity.

## Business context and timing

Use the [business-aware modernization framework](business-modernization.md): confidentiality and authenticity lifetimes, asset lifetime, migration lead time, renewal cycle and uncertain threat horizon. Profile client populations and upgrade control, including essential-service access and accessibility where relevant, without inferring personal characteristics from technical telemetry.

## Economics

Compare action, inaction and delay over a consistent time horizon. Include staff, hardware, subscriptions, testing, downtime, support, migration and recovery. Distinguish associated revenue from actual incremental loss. Use ranges and orders of magnitude; identify assumptions and source evidence. Unknown attack likelihood is not zero or a number to invent. Use conditional loss scenarios and sensitivity analysis; consider whether further information changes the decision. Binding obligations, safety and critical availability constrain options. Keep private correlations in authorized systems; do not send them to CSA.

Example: 50% classical-only handshakes may be one partner or thousands of consumers. Determine whether clients are genuinely incompatible or merely negotiate a classical mechanism; map them to business context and upgrade control. A partner may have an upgrade roadmap; consumers may lack a supported device. Estimate business consequences and alternatives, including staged enforcement, separate policies, temporary exceptions and compensating controls. Do not infer customer affordability from device model.

## Procurement and renewal economics

Correlate inventory, lifecycle and supplier commitments with approved refresh budgets, contract renewal dates and notice periods. Separate planned baseline spend from incremental security investment. Compare options over a consistent service horizon, including premature replacement, repeat implementation, exit, disruption and avoided future cost. Require evidence for vendor claims, dated upgrade paths and limited exceptions; use [procurement guidance](procurement.md). A refresh cycle is an opportunity, not a reason to defer a binding requirement or urgent risk.

## Deliverable

A decision brief: scope and decision, maturity/next rung, observed facts versus assumptions, tool/measurement plan, alternatives and cost ranges, residual risks, required approvals, recommended steps with owners/dates, validation and rollback, watchlist, source references, confidence and revisit triggers. A high-cost decision warrants more investigation than a cheap reversible improvement. Aim to reduce the cost of analysis itself, not just the cost of security work. This is a proposed methodology, not a validated maturity standard.

