# Cryptographic migration intelligence and data

**What is happening, when, and why it matters.** This directory collects public statements from governments, standards organizations and technology providers, preserves their provenance, and translates their migration milestones into reusable evidence. It supports the project README, graphics, presentations and AI expertise. It is a working research dataset, not approved CSA policy, a complete global survey, or a substitute for an organization's own risk assessment.

## TL;DR: multiple sources point in the same direction

The selected evidence indicates a strong convergence around starting now, migrating high-priority systems by **2030–2031**, and completing broader transitions by **2035**, with some vendors and governments pursuing earlier milestones. The case for modernization does not depend on believing any single cryptanalytic claim.

[![Published PQC migration targets by organization and year](graphics/migration-pace.svg)](graphics/migration-pace.svg)

*Click to inspect the SVG. It shows selected milestones, not every record. The far-right 2036+ column is an open-ended timing band, not a forecast or a claim that an organization has published a milestone there.*

**The chronology matters.** The push toward earlier migration predates the December 2026 disclosures: [Microsoft accelerated its target from 2033 to 2029 on June 30](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/); [Google Cloud published its 2029 roadmap on August 11](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap); [Tencent Cloud announced its 2029 roadmap on November 18](https://pqc.tencent.com/en/articles/tencent-cloud-pqc-migration-roadmap/). On December 2, [ONCD/NSA/CISA issued a joint statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) and [AWS announced further acceleration](https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/) without specifying a completion year. On December 3, [Cloudflare advanced its target from 2029 to end-2027](https://blog.cloudflare.com/project-quantum-leap/), explicitly citing recent developments and the joint statement. Earlier public action demonstrates that urgency was already increasing; it does not establish advance knowledge of particular discoveries or prove a practical cryptographic break. These are selected announcements, not equivalent commitments or achieved deployments.

### What supports this interpretation?

| Evidence | Published direction | What it means for organizations |
|---|---|---|
| [Canada federal policy](https://www.canada.ca/en/government/system/digital-government/policies-standards/spin/migrating-government-canada-post-quantum-cryptography.html) and [UK NCSC guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) | Priority migrations: UK by January 1, 2031 (per the NCSC statement of December 2, 2026); Canada by end-2031. Remaining/broader migration in 2035. Canada also has April 2028 identification and transition milestones. | Inventory, prioritize, assign responsibility, plan procurement and begin execution. Distinct policy scopes and authority apply. |
| [US OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) | Priority key establishment in 2030, signatures in 2031, remaining migrations in 2035. | Confidentiality and authentication are separate workstreams; plan trusted updates and identity infrastructure as well as communications. |
| [NIST IR 8547 (final)](https://csrc.nist.gov/pubs/ir/8547/final) | Quantum-vulnerable public-key algorithms deprecated after 2030 and disallowed under NIST standards after 2035. | Technical standards transition, not an identical enterprise completion deadline or a universal law. |
| [Australia ASD](https://www.cyber.gov.au/publication/planning-for-post-quantum-cryptography) and [EU coordinated guidance](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography) | Australia targets broad transition by end-2030; EU high-risk use cases by end-2030. | Consider earlier action where sensitivity, exposure or applicable guidance requires it. |
| [Cloudflare's April roadmap](https://blog.cloudflare.com/post-quantum-roadmap/) and [Google Cloud's roadmap](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap) | Google Cloud targets 2029; [Cloudflare revised its own target to end-2027](https://blog.cloudflare.com/project-quantum-leap/) on December 3. | Vendor support, authentication, interoperability and retirement of legacy mechanisms can change before an organization's own deadlines. |

These are complementary lines of policy, standards and market evidence, not independent discoveries of cryptographic weaknesses. Some sources reference or implement others. Read the [full source-linked tracker](migration-timelines.md) for precise scope, dates and evidence status. A planned target is not proof of completion, and a late target is not proof of negligence or accepted risk.

### How to read the colors

| Color | Migration pace | Timing |
|---|---|---|
| Dark green | **Accelerated** | Through end-2027 |
| Light green | **Proactive** | 2028–2029 |
| Yellow | **Conventional** | 2030–2031 |
| Red | **Extended** | 2032–2035 |
| Dark red | **Extended — beyond 2035** | 2036 onward |

Four migration categories, five visual levels. These project-defined bands describe timing, not current security, compliance, risk acceptance or the likelihood of a cryptographic break. Marker shapes distinguish broad readiness, priority/partial milestones, standards transitions, pilots and legacy retirement. White circles denote pilots; faded markers retain historical targets. Left-pointing green chevrons connect a superseded target to its earlier revised target (Cloudflare: 2029 to end-2027); any future secondary-only plotted target must use a dashed outline. Year lines mark January 1. January 1 markers appear just after the boundary, December 31/end-year markers just before the following boundary. Year-only markers sit at the center of their year without claiming an exact date. White House/OMB, NIST and NSA national security systems share a United States group with separate tracks; their records, authority and scope remain distinct. NSA guidance for national security systems is not interchangeable with general federal IT migration policy.

The [December 2 joint ONCD/NSA/CISA statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) calls for faster modernization but does not itself specify new deadlines. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) establishes December 31, 2030 and December 31, 2031 priority milestones and a NIST pilot by December 31, 2027. The UK [December 2 statement](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography) emphasizes January 1, 2031 for highest-priority activities. These dates straddle calendar boundaries; the graphic preserves the distinction.

The [NSA national security systems announcement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4615285/nsa-announces-post-quantum-cryptography-measures-to-safeguard-national-security/) provides a separate 2030 legacy-retirement milestone, plotted within the United States group.

## Commercial roadmap revisions: separate dates, separate reasons

| Provider | Original → revised target | Announcement date | Stated reason / scope |
|---|---|---|---|
| Cloudflare | 2029 → end-2027 | December 3, 2026 | AI-accelerated research, recent internal analysis and December 2 joint government statement; [announcement](https://blog.cloudflare.com/project-quantum-leap/). |
| Microsoft | 2033 → 2029 (products and services) → end-2027 (critical products and services, to hybrid cryptography; the December 18 post describes the June target as for critical products and services) | June 30 and December 18, 2026 | June 30: quantum R&D and emerging government guidance; [original](https://www.microsoft.com/en-us/security/blog/2025/08/20/quantum-safe-security-progress-towards-next-generation-cryptography/) and [revision](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/), which predates the December disclosures. December 18: AI-accelerated cryptographic risk; the target to transition critical products and services to hybrid cryptography moved to the end of 2027, with a roadmap update promised for late January 2027 ([announcement](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/)). The timeline data and chart still show 2029 until [#195](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/195) updates them. |
| Tencent Cloud | 2029 broad coverage | November 18, 2026 | [Roadmap](https://pqc.tencent.com/en/articles/tencent-cloud-pqc-migration-roadmap/); continuing long-lived trust work; not an SLA. |
| AWS | No dated overall completion target established; dated component targets in a December 16 post | December 2 and 16, 2026 | [Acceleration statement](https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/) (December 2): majority of API endpoints already support PQC per AWS. [Later post](https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/) (December 16): ninety percent of AWS services provide post-quantum key exchange on their public endpoints, per AWS, and AWS expects to complete post-quantum key exchange across all public service TLS endpoints and all protocols by March 2027, and has moved its goal for issuing post-quantum certificates in ACM up to December 31, 2027. Use [service-specific readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) to assess customer responsibilities. |

Announcement dates are distinct from target dates. Every plotted lane identifies the current target announcement or relevant source publication/update date where established. Dates not established remain explicitly unknown; multiple dates distinguish original guidance and later clarifications. Microsoft had publicly accelerated its program five months before December 2026, and accelerated it again on December 18; the earlier announcement establishes chronology, not undisclosed foreknowledge. The chevrons depict a revised schedule, not a shared cause, evidence of a practical break, or an achieved migration. AWS has no overall completion year, so it is not positioned at a particular year; its December 16 component targets are in the [vendor statement register](vendors/index.md). Alibaba and Baidu remain research leads for product-level evidence, not inferred completion dates. Oracle, IBM and Huawei are further research targets.

## European guidance

- EU and Germany: priority migration by end-2030; medium-risk and feasible low-risk migration by end-2035. Not a universal all-system deadline. Germany implements the EU roadmap rather than offering independent proof of a threat.
- France ANSSI: intends PQC qualification requirements from 2027; advises against purchasing non-PQC products after 2030 and recommends integrating PQC into planned renewal cycles. The chart uses procurement/qualification markers, not migration-completion markers.
- Netherlands NCSC and Denmark Kvantesikker: practical risk assessment and migration resources; no additional dated milestones plotted without verified dates.
- G7 joint call: begin transition promptly. ECCG Agreed Cryptographic Mechanisms v3.0: mechanism-specific certification reference, not an enterprise deadline.
- Proposed Quantum Act (COM(2026) 965): Article 21 would introduce PQC and agility requirements for certain public purchases; Article 24 would allow binding migration milestones through delegated acts. Neither is a current enacted obligation.

See the [source-linked records](migration-timelines.md) for source URLs and distinctions. Europe is grouped visually, with separate tracks for EU, German, French and UK guidance. The UK is geographically grouped with Europe, not represented as an EU member. The United States is the first government group, following the commercial provider lanes, then Australia, Canada and Europe, to make US guidance prominent for the primary audience. This ordering is editorial, not a ranking of risk or policy.

## Product capability knowledge

Complement migration targets with the readiness directories for [operating systems](readiness/operating-systems.md) and [hardware](readiness/hardware.md), and the per-vendor [timelines](readiness/timelines.md) of when each kind of support appeared: version-, function- and configuration-specific vendor evidence, kept as [structured records](readiness/readiness.json) that say how far up the stack support reaches (algorithm, platform API, protocol, format or PKI) and whether it is on by default ([field definitions](readiness/README.md)). A roadmap and a shipped capability are different records. A selection of what vendors themselves have published, including their advice to customers, is recorded in the [vendor statement register](vendors/index.md). Maintain this as a growing information product; preserve explicit gaps and reference upstream rather than re-researching the same facts for every assessment.

## How to use this evidence

The [integrated expertise model](../docs/SCOPE.md#integrated-expertise-model) makes technical and security evidence the foundation of a decision, not the entire decision. Consider business exposure, costs and client consequences, existing renewal opportunities, organizational maturity and applicable requirements. Use the [business-aware framework](../docs/business-modernization.md) to compare feasible options. These roadmap dates guide investigation, not a security rating or permission to defer work.

A single organization may need all four paces simultaneously. Assess systems by function, data sensitivity and required lifetime, actual usage, exposure, trust dependencies, business criticality, compatibility and earliest feasible transition. Prioritize signing and recovery paths where they enable safe future changes. Compare action, inaction and delay, including cost and disruption. For extended schedules identify interim protections, residual risk, accountable decision makers, review dates and triggers for reconsideration.

- [Read the migration pace and decision methodology](guidance/README.md).
- [Copy the zero-install AI skill](../SKILLS.md), then [use the migration planning prompt](../skills/prompts.md).
- [Review practical modernization guidance](../docs/guidance.md) and the [maturity model](../docs/maturity.md).

## Procurement and renewal cycles

Use already-budgeted hardware refreshes, software upgrades and service renewals to reduce incremental migration cost. Make appropriate PQC support, cryptographic agility and a credible upgrade path purchase requirements now; see [procurement guidance](../docs/procurement.md). A low initial price can conceal premature replacement, forced contract exit, downtime and repeat integration costs. Do not wait for a routine refresh if risk or an applicable obligation requires earlier action.

## Files and provenance

Current snapshot (December 23, 2026): **46 selected PQC migration milestones, 45 of them primary-document-checked, plus 6 root-program trust and issuance changes (`root_program_policy`, not PQC targets, all primary-document-checked); 38 source references.** These counts describe records, not independent votes. The earlier secondary report is retained for provenance; the revised Cloudflare target now has primary confirmation. All records are subject to review. German roadmap text was checked through a document mirror; direct PDF and page rendering were unavailable.

| File | Purpose |
|---|---|
| [readiness/readiness.json](readiness/readiness.json) | Product capability records: one release, function and stack depth per record, with documented state, a dated first appearance, evidence type and sources. Generated from it: tables for [operating systems](readiness/operating-systems.md), [hardware](readiness/hardware.md) and [libraries and SDKs](readiness/libraries.md), and per-vendor [timelines](readiness/timelines.md). |
| [vendors/statements.json](vendors/statements.json) | Vendor statement register: one record per vendor publication, with the plans, shipped capabilities and advice it states, attributed to the vendor; plans link to timeline milestones where one exists, and capabilities can link to readiness records. Generated from it: the [index](vendors/index.md), by function and by date. Inclusion and neutrality rules are in [vendors/README.md](vendors/README.md). |
| [migration-timelines.json](migration-timelines.json) | Canonical evidence: source metadata and normalized milestones with scope, authority, dates and evidence status. |
| [migration-timelines.md](migration-timelines.md) | Human-readable view with links to original publications. |
| [guidance/README.md](guidance/README.md) | Synthesis, interpretation, system profiles and decision methodology. |
| [guidance/pace-bands.json](guidance/pace-bands.json) | Separate, machine-readable project interpretation of timing bands. |
| [graphics/migration-pace.svg](graphics/migration-pace.svg) | Selected milestone visualization reused by the main README. It leaves out `root_program_policy` records (see [Fields and maintenance](#fields-and-maintenance)). |
| [questionnaires/README.md](questionnaires/README.md) | Published post-quantum questionnaires: vendor questions and readiness self-assessments, transcribed where the license allows. |
| [research-log/README.md](research-log/README.md) | What the project has already read for its community and news research, source by source, and where other research is recorded. Check it before researching. |

Maintain source records separately from interpretive labels. Link to original documents rather than copying their contents; original sources retain their own rights. The exception is the openly licensed questionnaire transcriptions in [questionnaires/](questionnaires/README.md), recorded in the [third-party notices](../licenses/THIRD-PARTY-NOTICES.md). See [licensing](../licenses/LICENSING.md).

## Fields and maintenance

- `migration-timelines.json`'s `as_of` is the date the file was last updated; each record's `reviewed_on` says when that record was checked. Records not touched by an update are not rechecked by it.
- Stable milestone `id`; organization; year; exact date if actually stated; date precision (year, day, mid_year, end_of_year).
- Milestone type distinguishes planning, start, key establishment, signatures, priority completion, full migration/readiness, legacy retirement and new-system capability. Adding a value to these fields doesn't change `schema_version`. For root programs, `trust_removal` is a planned end of trust, whose `target_date` is the date on or by which the program plans it; `issuance_restriction` is a bar on issuing certificates in a specified way (for example, signing with a P-256 CA key), whose `target_date` is the date from which it applies.
- Scope and authority_type distinguish corporate targets, government policy, advisory guidance, standards transition and root program policy (`root_program_policy`: a browser or platform root program's planned trust or issuance change). Root program records are not PQC migration targets. They are shown in their own section of the [tracker](migration-timelines.md#root-program-trust-changes-for-p-256-ca-certificates) and on the [future-transitions page](graphics/future-transitions.md), not on the migration-pace graphic. The migration-pace graphic is a checked-in snapshot with no generator yet; when it is regenerated, or a generator is written, records with `authority_type` `root_program_policy` must be left out.
- Evidence status distinguishes primary-source verification from secondary reporting. Source IDs resolve to URLs, publisher, source type and publication/update date when known. Null means not established; review date is distinct from publication date.
- Preserve old commitments and add new records linked with previous_milestone_id and revision_status. Never erase history or silently promote a reported update to confirmed.
- Add reusable source references to SecID when available; no identifiers are invented.

## Evidence-based graphic

Use Accelerated (dark green, through 2027), Proactive (light green, 2028–29), Conventional (yellow, 2030–31), Extended (red, 2032–35; dark red, beyond 2035) as project-defined timing bands, separate from milestone type and evidence status. See [decision guidance](guidance/README.md) and [machine-readable pace bands](guidance/pace-bands.json). Do not infer risk acceptance or the cause of a schedule from its color. NIST standards transition dates describe deprecation/disallowance after the indicated years, not system-level completion.

`milestone_type` separates `full_readiness` (a stated complete target for the stated scope) from `broad_readiness` (a broad target where the source says some components continue later), and `mandatory_use` (a date by which use is required) from capability and retirement dates. Record `announced_on` only where an announcement is established; `target_evidence_date`, `target_evidence_date_type` and `target_evidence_source_id` distinguish source publication/update date from a first announcement. Record these separately from target_year and stated drivers separately from inferred causality. Plot target_year along the horizontal axis, organizations on separate lanes, milestone_type by marker shape, and evidence_status by solid vs outlined/dashed markers. Use exact target_date where available and symbolic boundary offsets for end-of-year precision; do not invent exact dates for year-only claims. Separate planning/start from completion and distinguish priority from full scope. Show Cloudflare's primary-confirmed end-2027 revision and retain the faded 2029 roadmap marker, connected by left-pointing green chevrons to indicate acceleration; show the UK January 1 clarification rather than counting both UK 2031 entries as separate commitments. Label scope, authority and source links. A roadmap is not evidence that a migration has already happened. Do not interpret these markers as a quantitative ranking of security posture or universal deadlines.

On data changes, update the human-readable table and regenerate or update the SVG using the canonical JSON and pace-bands.json; verify marker years, scope, evidence state and colors. The current SVG is a checked-in snapshot, not a live query; the repository does not yet contain a generator. Review source links and counts, and keep the main README summary consistent. Initial source checks were performed on 2026-12-03; expert review and further coverage remain outstanding.

## Contribute

Use the [contribution instructions](../.github/CONTRIBUTING.md) to propose a new public source, corrected date, changed commitment, or useful interpretation. Include the source URL, publication date, specific section, scope, and what the evidence establishes. Preserve prior roadmaps when targets change. Do not submit private organizational inventories, logs or confidential data.
