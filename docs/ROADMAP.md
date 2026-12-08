# Implementation roadmap

**Full scope from the start; depth and assurance in priority order.** See [scope of expertise](SCOPE.md). Priorities are relative development, review and evaluation effort, not restrictions on legitimate user tasks. Use the core skill for any relevant task; load only the applicable guidance. Do not wait to publish until every domain or integration has exhaustive coverage.

## Architectural direction

Complement established CSA research with AI-delivered assistance. The first deliverables are portable prompts, skills and practical examples that help users apply research in their own environments. Evaluate actual usefulness and correctness; use existing tools and CSA infrastructure rather than building a duplicate platform. Reports and human review remain part of the foundation.

The [integrated expertise model](SCOPE.md#integrated-expertise-model) is canonical: technical correctness and security are the foundations; business and financial decision-making integrates operational consequences and investment; maturity adapts assistance to individual and organizational capability. Preserve the broad capability and technical scope. Do not expand scope merely to accumulate features; prioritize depth, evidence and usefulness.

GitHub issues hold the operational queue: claims, dependencies, acceptance evidence and work status. The roadmap defines long-term strategy and priority. Use separate branches and independent review for parallel contributors. Release 0.1.0 is the baseline for the dedicated prompt/skill review. Start with the [interaction and assistance model](INTERACTION.md), then design knowledge architecture, gotchas/opportunities, deliverable requirements and evaluations before refactoring the prompts.

Decision quality under uncertainty is a cross-cutting goal (W01/W04/W05/W13/W14): sequence work by risk and prerequisites, manage lifecycle cost and preserve options, communicate uncertainty calmly, and consider correlated ecosystem demand and capacity constraints. Initial guidance should include a bounded fictional scenario and clear decision/reassessment criteria; deeper source-linked macroeconomic research is P1, not a release prerequisite. See [business-aware modernization](business-modernization.md).

## Priority bands

| Priority | Meaning | Acceptance |
|---|---|---|
| P0 — launch core | Broadly useful, urgent, directly actionable, demonstrable and safety-critical | Explicit guidance and deliverables, representative examples, behavioral tests and reviewer sign-off before release claims. |
| P1 — deepen | Full in-scope workflows with more specialized evidence, templates and execution patterns | Include baseline instructions now; deepen incrementally based on demand, risk and failures. Validate before asserting specific runtime or environment support. |
| P2 — scale | Automation, richer integrations, specialized sector/vendor playbooks and maintenance infrastructure | Add when reuse, measured value and available capacity justify effort; no separate platform required. |

Prioritize high impact, common frequency, urgent timing, reusable methods, low incremental effort, and high consequences of error. Lower priority means less initial investment, not less importance to a user with that problem. Specialist critical infrastructure may need intensive review even when broadly lower-frequency.

## Workstreams and deliverables

| ID | Workstream | Priority | Current state / next deliverable |
|---|---|---|---|
| W01 | Core skill, routing, prompts and user experience | P0 | Interaction model authored; next: design knowledge architecture, gotchas/opportunities and deliverable requirements; review the 0.1.0 skill against these designs, simplify routing and test. |
| W02 | Current intelligence and evidence | P0 | Authored dataset and chart; verify sources, chronology, definitions and visual rendering. Maintain the [research watchlist](research-watchlist.md), distinguishing established engineering challenges from speculative opportunities for AI-assisted design and mathematical diversification; specialist research is not a launch blocker. Maintain event/target distinctions, including research, selection, standards, product availability and deployment. Communicate the value of preparation through positive capability-building language: build readiness and strengthen decision-making. Avoid implied criticism of past decisions. Reuse and maintain the [CSA publication history](csa-pqc-publications.md) as the research foundation. |
| W03 | Discovery, product research and measurement | P0 | Core method authored; build representative TLS/cloud, inventory and dependency walkthroughs using existing tools. |
| W04 | Exposure, maturity, business impact and migration decisions | P0 | Integrated model, independent maturity dimensions and [business-aware modernization](business-modernization.md) authored; build decision brief, economic examples, client-population assessment, data lifetime, exposure/urgency profiles, differentiated target timelines, customer assurance objectives and renewal opportunity analysis. |
| W05 | Procurement and renewal | P0 | Guidance/RFP example authored; add reusable procurement checklist, supplier questionnaire and example comparison. |
| W06 | Validation, safeguards and governance | P0 | Core rules authored; develop permission boundaries, tests, scope mapping, exception and rollback templates; validate negative cases. |
| W07 | Trust, signing, PKI, identity, key lifecycle and recovery | P0/P1 | Critical dependency guidance at launch; add explicit trust/update dependency map and gotchas (including classical roots, immutable boot trust and recovery). Deepen tested implementation patterns subsequently. |
| W08 | Architecture and authorized implementation | P1 | Baseline scope now; add tested platform examples, change plans, configuration review and rollback patterns. Never imply generic commands are universally safe. |
| W09 | Incident response, reassessment and continuous agility | P1 | Baseline scope now; add alert triage, response playbooks, watchlist, escalation and recurring review designs. |
| W10 | Legacy, embedded and sector-specific modernization | P1/P2 | In scope now; deepen medical/industrial/immutable hardware case studies with domain expert review and compensating controls. |
| W11 | Contributions and knowledge lifecycle | P1 | Existing GitHub workflow; enhance evidence submissions, independent review, negative findings, feedback and versioned change history. |
| W12 | Delivery channels and automation | P0/P2 | P0: public repository and zero-install access (included in 0.1.0). P2: integration with existing CSA services, automated chart/table generation and validation. No standalone service. |
| W13 | Gotchas and opportunities | P0/P1 | Seed decision-changing insights and source-backed practical patterns: trust dependencies, client exclusion, false capability assumptions, shared responsibility, lifecycle opportunities and economics. Start with reusable entries, deepen as evidence and usage warrant. |
| W14 | Living cryptographic knowledge and product readiness directory | P0 seed / P1 expand / P2 scale | Permanent information-product goal, not a launch-blocking exhaustive database. Start with [major OS releases](../data/readiness/operating-systems.md), then libraries, browsers, runtimes, servers, cloud services, networking, hardware and trust infrastructure. Maintain source-linked capability/negative findings, exact release/build/patch, mechanism/function, defaults, dependencies, constraints and review status; expose reusable structured records and human-readable pages. |

## Sequence

Prioritize a reviewed, useful minimum over exhaustive product or terminology coverage. Keep the canonical knowledge in GitHub.

### Phase A — First public release (0.1.0, December 2026)
- The skill, packaged Agent Skill and Claude Code plugin; guidance, evidence, timeline data, history and graphics; contribution workflow; behavior cases and a first self-run review. Known limitations are listed in the [README](../README.md#what-has-been-tested).

### Phase B — Validate
- Independent technical review by cryptographers and practitioners.
- Re-run the behavior cases against the current skill, in more than one AI client, and test the plugin in Claude Code.
- Revalidate sources and time-sensitive claims; fix what fails and record the results.

### Phase C — Deepen based on evidence and adoption
- Expand the living readiness directory from OS and library coverage to browsers, runtimes, web and database servers, proxies, VPN/networking, cloud/SaaS, KMS/HSM, firmware, PKI and signing. Add targeted implementation/validation recipes, trust-dependency visualizations, incident/recovery and recurring review workflows, additional regional/sector guidance.
- Add sample deliverables, regression cases, and specialized guidance where user demand or technical risk warrants. Maintain task-oriented retrieval rather than bloating every prompt.
- Measure actual usefulness and failures; revise priorities without narrowing scope.

### Phase D — Scale delivery
- Automate validation, chart/table generation and source refresh where justified; keep provenance and review, escalating to people as CONTRIBUTING.md describes. Provide a stable machine-readable capability schema, downloadable data and generated searchable human/AI-facing views; reuse upstream identifiers and existing CSA Labs, GitHub, SecID and MCP rather than duplicate services. Measure coverage, freshness, evidence quality and maintenance burden.
- Use SecID references and existing CSA infrastructure, adding integrations only after testing. Support ongoing operations through the user's authorized systems; no new hosted customer execution platform.

## Definition of done (per feature)
A feature is not validated merely because instructions exist. Track authored, reviewed, tested, released and maintained states separately. For each capability or playbook record goal, user/context, sources and scope, output template, authorized action boundaries, representative positive/negative tests, model/client and tool limitations, reviewer, version, remaining gaps and revisit triggers.

## Evidence of value
Track time to a verified decision, quality of evidence, useful next actions, reviewer corrections, user-reported work completed, regressions avoided, actual vs baseline evaluation and lifecycle cost insights. Avoid invented savings and numerical maturity claims. Use findings to allocate effort. User autonomy and task selection remain independent of project priorities.

See [evaluation cases](../examples/evaluation.md), [prompt catalog](../skills/prompts.md) and [project charter](PROJECT.md).
