# Migration guidance: compare timing, decide by risk

**Evidence interpretation, December 3, 2026.** Published plans are evidence about the direction and timing of modernization, not a forecast of cryptographic failure or proof of deployed protection.

## What the evidence shows

Multiple different kinds of evidence converge: UK priority actions by January 1, 2031 and Canadian priority migration by end-2031, with broader completion by 2035; US OMB priority key establishment in 2030, signatures in 2031, remaining systems in 2035; NIST's standards transition, with P-256 and other smaller elliptic curves disallowed after 2027 and a general disallowance planned after 2032; Australia and EU high-risk targets in 2030; EU and Germany medium-risk and feasible low-risk targets by 2035; earlier vendor roadmaps. These statements overlap and sometimes reference each other. Do not count them as independent discoveries of a cryptographic weakness.

See the [source-linked tracker](../migration-timelines.md) and [canonical data](../migration-timelines.json). Cloudflare's [December 3 Project Quantum Leap announcement](https://blog.cloudflare.com/project-quantum-leap/) confirms end-2027 broad readiness, superseding its April 2029 roadmap. The historical records are preserved.

![Migration pace timeline](../graphics/migration-pace.svg)

## Traffic-light timing vocabulary

| Color | Label | Illustrative calendar window | Interpretation |
|---|---|---|---|
| Dark green | Accelerated | Through end-2027 | Urgent modernization, potentially outside normal IT replacement cycles. |
| Light green | Proactive | 2028–2029 | Deliberately move modernization ahead of conventional IT schedules. |
| Yellow | Conventional | 2030–2031 | A pace broadly consistent with established enterprise planning, procurement and IT lifecycle processes. |
| Red / dark red | Extended | 2032–2035 / beyond 2035 | Longer exposure horizon; investigate constraints, interim protection, and whether the accountable owner can accept residual risk. Dark red marks the particularly long horizon, not a fifth category. |

These bands are project-defined visualization choices, not source assertions, validated risk thresholds, compliance grades or judgments of an organization's competence. A 2030 **full** migration is earlier than a 2031 **priority** migration followed by 2035 completion. Interpret milestones with their actual scope. A target date alone establishes neither the cause of delay nor approval of residual risk.

## From timeline to decisions

Use the [integrated expertise model](../../docs/SCOPE.md#integrated-expertise-model): technical/security foundations, business and financial implications, and maturity-adapted assistance. The [business-aware framework](../../docs/business-modernization.md) covers the six planning clocks, client populations and existing investment opportunities.

A single organization can need all four paces simultaneously. Assess each system, cryptographic function, trust dependency and usage profile separately. Ask:

- What does the system protect, how exposed is it, and how long must confidentiality or authenticity survive? Consider retrospective collection and prospective forgery separately.
- Does it enable recovery, secure updates, identity or authentication for other systems? What is the blast radius if trust fails?
- What is the earliest feasible transition? Identify dependencies, vendor support, fixed hardware, contracts, staffing, testing and client compatibility; distinguish unavoidable constraints from discretionary delays.
- What would acceleration cost? What would waiting cost? Can enabling support, isolating, encapsulating, changing workflows or staging enforcement reduce exposure without unacceptable disruption?
- What residual risk remains, who has authority to accept it, and what review deadline, evidence and trigger would change the decision? Regulatory and safety constraints are not overridden by a financial tradeoff.

Example profiles (illustrative, not universal recommendations):

| System | Possible pace | Rationale / condition |
|---|---|---|
| Internet-facing TLS service with supported clients | Accelerated | Enable appropriate PQC early; measure negotiation and plan compatibility before enforcement. |
| Software signing / update trust path | Accelerated priority | Preserve a trusted migration and recovery mechanism before older trust can be undermined; prioritize actual dependencies. |
| Supported service requiring engineering and compatibility testing | Proactive | Bring modernization forward without forcing immediate enforcement; verify dependencies. |
| Internal business application with vendor upgrade next cycle | Conventional if justified | Compare business disruption and exposure, validate roadmap and controls; accelerate if evidence warrants. |
| Fixed-function equipment with no supported upgrade | Extended exception if authorized | Investigate alternatives, isolation, replacement and interim controls; document remaining risks, owner and expiry. |

## Urgency, strategic objectives and feasibility

Calm, evidence-based planning can result in immediate action. Emergency response to an applicable threat is distinct from strategic acceleration. Organizations may choose early adoption for customer assurance, contractual commitments or competitive differentiation even when no immediate incident has been established. Validate claims and security outcomes; do not infer motivations from a vendor's target alone. A single service can have separate dates for support, preference, measured coverage, authentication, enforcement and retirement. Record binding deadlines, chosen targets, earliest feasible dates, residual risk and review triggers separately. See [interaction design](../../docs/INTERACTION.md#establish-exposure-urgency-and-the-users-objectives).

## Use renewal cycles and procurement

Compare migration dates against existing refresh budgets, contract renewals and support lifetimes. Set appropriate PQC and agility requirements for new purchases; demand evidence of available capabilities or a time-bound upgrade commitment. Evaluate total lifecycle costs and the risk of buying another generation of legacy technology. See [procurement and renewal guidance](../../docs/procurement.md).

## Apply the expertise

[Copy SKILLS.md](../../SKILLS.md) into an authorized AI assistant, then ask it to compare migration options per system. See [task-specific prompts](../../skills/prompts.md) and [maturity guidance](../../docs/maturity.md). The assistant should recommend a justified course of action, not mechanically adopt a traffic-light date or equate an extended migration with acceptable risk. No change to a production system without explicit authorization.

## Graphic rules

Use dark green, light green, yellow, red, and dark red for the four pace categories (two visual shades for Extended). The [machine-readable pace bands](pace-bands.json) are project interpretation, separate from the evidence dataset. Use January 1 boundary lines and symbolic offsets for precise January 1 and December 31/end-year dates; center year-only markers within their calendar year without implying an exact date. Group European authorities (including the UK as a separate non-EU track) and White House/OMB, NIST and NSA national security systems visually, retaining distinct source records, scopes and marker tracks; distinguish priority/partial, broad completion, standards transition and legacy retirement by marker shape or labels. Use outline for secondary reporting, white circles for pilots, faded historical markers, and left-pointing green chevrons to show an earlier revised target. Preserve both source records and the revision link. Show the chart as selected milestones, not a ranking. Order commercial providers first (Cloudflare, Google Cloud, Microsoft, Tencent Cloud, AWS), then United States as the first government group, Australia, Canada and Europe. Label every lane with its current target announcement or relevant source publication/update date; distinguish dates not established and subsequent clarifications. Label revisions by announcement date and stated reason; never plot an undated target on a specific year. Keep evidence status and date precision independent of timing colors. Regenerate from canonical records when evidence changes.
