# Project charter

## Purpose

CSA Post-Quantum Cryptography Guidance: Because cryptography is everyone's responsibility now. The immediate trigger is emerging cryptanalysis and accelerated PQC migration; the enduring goal is continuous cryptographic agility. CSA should complement its established reports with AI-delivered expertise that helps people apply them.

The [scope of expertise](SCOPE.md) and [implementation roadmap](ROADMAP.md) define all supported task areas and the initial emphasis. Priority governs investment, testing and depth, not what legitimate cryptographic work a user may ask for.

**Start now. Don't panic.** Communicate that this long-anticipated transition is manageable with risk-informed action, not that all systems can wait or all migrations are inexpensive. Help users leverage existing budgets and renewal cycles, prevent avoidable procurement debt, and prioritize data lifetime, trust, business and access consequences. See [business-aware modernization](business-modernization.md).

CSA's [research history](csa-pqc-publications.md) begins in 2015; practical transition guidance dates to at least 2017. The technical direction is established. The value of this project is helping resource-constrained organizations determine the order, timing, means and cost of transition according to actual data lifetimes, business value, trust and operational dependencies, rather than attempting to replace everything at once.

## Decision quality under uncertainty

The product is not merely expertise to perform cryptographic work. It is expertise to perform the right work well, in the right order and at an appropriate time: reduce security and operational risk, manage or reduce total lifecycle cost, preserve options, and make defensible decisions with incomplete information. Help users understand what matters, what can safely be done now, what depends on other actions, what can wait, why, and what evidence would change the plan. Reduce avoidable uncertainty, cognitive workload and stress through clarity and manageable next steps, not false reassurance or suppression of urgent risks. Neither cost savings nor stress reduction is guaranteed.

Consider organization-level economics and ecosystem-wide capacity. Simultaneous migrations may create correlated demand for hardware, components, engineering, vendor support, testing and integration, leading to lead-time, price, concentration and deployment risks. These are scenarios to investigate, not established market conditions. Compare early procurement and renewal opportunities against the risks of premature purchases, delay and binding obligations. See [business-aware modernization](business-modernization.md).

## Foresight and readiness

CSA's role is to help organizations recognize emerging changes, understand their implications, and prepare while there is still room to choose among options. The PQC timeline illustrates the difference between research awareness, initial algorithm selection (July 2022), final standards (August 2024), vendor implementation and customer adoption. See [publication and standards history](csa-pqc-publications.md#from-research-to-operational-adoption).

Use that history to demonstrate the value of preparation, not to claim exclusive foresight, assign blame, imply slow adoption is negligence, or claim that finalized mechanisms were available in 2022. Vendor-neutral communication recognizes genuine ecosystem dependencies and differing resource constraints. Help organizations wherever they are now; aim for informed, evidence-based decisions and preparedness for future changes.

## From research to AI-delivered assistance

Eleven years of quantum-safe research provide the intellectual foundation for this initiative. Reports and reviewed research remain essential: they establish shared understanding, evidence, methods and recommendations. AI adds a delivery mechanism that can adapt this knowledge to the user's technology, maturity, business, budget and authority, helping people accomplish practical work rather than merely consume information.

Build and evaluate portable prompts, skills, resource references, examples and practical assistance first. Enable authorized use of existing tools and, where supported, controlled implementation and ongoing review. Reuse existing CSA services rather than building new ones. This is an evolution of research delivery, not an assertion that reports are obsolete or AI can replace technical review, independent validation or accountable decision-makers.

Use cryptographic modernization to demonstrate how established CSA research and community expertise can support future-facing, resource-aware decisions.

## Positive, capability-building communication

**Build readiness. Strengthen your decision-making.** Present CSA research and AI assistance as ways to extend existing knowledge, strengthen decision-making capabilities, expand available options and support preparedness. Use constructive, additive language rather than implying past decisions were deficient. Recognize what organizations already know and do, and offer assistance appropriate to their circumstances. Distinguish genuine risks, requirements and shortcomings where evidence warrants, without using blame or fear as the value proposition.

The [interaction model](INTERACTION.md) defines a skilled CSA-informed consultant experience rather than a rigid assessment workflow. The user directs the engagement; the AI helps accomplish the task, offers relevant advice without unnecessary friction and respects informed choices within appropriate boundaries.

The primary audience is people and organizations seeking accessible, practical cryptographic expertise, including those without dedicated specialists. Advanced practitioners, early adopters and security-sensitive providers remain in scope. Calm assistance does not imply low urgency: support justified emergency response, strategic acceleration, customer assurance and proportionate renewal-based plans. See [exposure and urgency](INTERACTION.md#establish-exposure-urgency-and-the-users-objectives).

## Product philosophy

Sound technology. Sound security. Intelligent business decisions.

Technical correctness and security are non-negotiable foundations. The distinctive value is integrating them with business, financial, procurement, operational and governance expertise so people can act effectively in their actual circumstances. Maturity is the mechanism for delivering appropriate assistance, not a certification or a prerequisite. See the [integrated expertise model](SCOPE.md#integrated-expertise-model).

Use established CSA research and upstream technical/security expertise rather than duplicating it. Discover practical opportunities and overlooked dependencies, including renewal cycles, client populations, public-service access, certificates, signing and trusted recovery. Work should be proportionate to user needs, risk, resources and decision value.

## Product

1. Living, evidence-backed intelligence: what is confirmed, attributed, uncertain; government and industry responses, dates and commitments.
2. Connected knowledge: concise modernization baseline; references and consumption instructions for existing CSA research, standards, software/hardware capability sources, and SecID.
3. Executable expertise: versioned prompts, skills, context, examples and behavioral evaluations. Help users find and use existing tools, climb their maturity ladder, assess actual exposure, connect it to business impact, and compare costs of action, inaction and delay.

Use AI to do work faster, better and to make previously uneconomical decision analysis practical. Attackers use AI; defenders need it too. This complements CSA's MCP security work: secure tool access enables responsible applied expertise.

## What changed

We started with a comprehensive algorithm and software database, assuming better data would be useful by itself. We realized that data is necessary but not sufficient: the hard problem is context, applicability, tool literacy, coordination and migration economics. We narrowed the project infrastructure to actionable expertise and upstream references, not the breadth of legitimate tasks the expertise may address. Algorithm completeness, exhaustive compatibility tables, scanners and dashboards are not release blockers. This is a sequencing decision, not a permanent exclusion of information products. Build a durable, growing public cryptographic knowledge base alongside intelligence and executable expertise. Research common product/version capabilities once, preserve provenance and negative findings, and make the results reusable across organizations and tools. Start with major OS releases and upstream libraries; expand to other common products, configurations, protocols, services and trust dependencies. Reference upstream sources first; create and maintain original mappings and normalized capability records where they reduce duplicated work. See the [readiness directory](../data/readiness/operating-systems.md).

## How it is delivered

- This GitHub repository is the canonical source, with contribution and independent review instructions.
- Zero-install first: a standalone skill to paste into any chatbot, a packaged Agent Skill, a Claude Code plugin, `llms.txt`, documented examples and resources.
- Reuse SecID for references and mappings, and existing CSA services rather than building new ones.
- GitHub is the coordination route. The feedback email address in the README is an alternative. A public discussion channel may be added later.

## Delivery priorities

The [strategy](STRATEGY.md) sets who the skills and plugin serve, their goals and measures; the [roadmap](ROADMAP.md) sets priorities; GitHub issues hold the actionable backlog. Release 0.1.0 is the first public release of the documentation, the skill and the plugin.

## Scope and governance

Reference existing data first. Synthesize new knowledge and original guidance where it adds value. Review source rights; no indiscriminate copying. Public claims require reproducible evidence, review with the relevant expertise, and clear uncertainty. Distinguish binding obligations from advisory guidance. Accept small contributions (including negative findings, operational ideas and prompt failures); normalize with AI; require independent, reproducible verification. Work ranges from human-only to AI-only. Review starts with AI and escalates to people for governance and management decisions, as [How contributions are reviewed](../.github/CONTRIBUTING.md#how-contributions-are-reviewed) describes. Do not collect sensitive organizational information.

Monitor PKI, certificate signing and root trust, HSMs, secure updates, recovery, identity, regulatory changes and organizational commitments. Historical exposure and difficult orphaned and immutable industrial/medical hardware are explicitly in scope; specialized implementation playbooks and validation are lower initial priorities and require appropriate domain expertise. Provide useful bounded assistance now.

## Goals and measures

Make CSA's research useful in practice, increase public relevance and contribution, and reuse SecID and CSA platforms rather than building parallel ones. Measure time to verified guidance, human review effort, evidence quality, contributor diversity, demonstrated user outcomes, prompt regression performance, reuse of SecID references, coverage and freshness of high-value capability records, and reduced repeated product research. No arbitrary cost savings or maturity certification claims.

## Release gates

CSA authorized release 0.1.0 as a preview. It has not had independent technical review by a cryptographer, and its evaluation so far is a self-run review (see the [README](../README.md)). Later releases add technical review, source revalidation, live skill tests in each supported client, contribution and contact confirmation, and accessible publishing. Do not represent unreviewed material as approved CSA policy. License scope: [LICENSING.md](../licenses/LICENSING.md).

