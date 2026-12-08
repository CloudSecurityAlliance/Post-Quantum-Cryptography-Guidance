# Contribution evidence and intellectual provenance

**Draft for review — December 4, 2026.** A lightweight project convention inspired by Knowledge, Cognitive and Decision Bills of Materials (BOMs), not a finalized specification, certification or mandatory full-report format.

## Why we ask for this

We welcome useful ideas, questions, observations, public resources, tools, corrections, practical lessons and improvements to our AI expertise. Every contribution should explain why it matters to users and merits consideration. The contributor supplies that justification; CSA reviewers independently evaluate the submission before incorporating it into maintained guidance. Inclusion is not an endorsement or certification. Evidence requirements are proportional to the type, scope and consequences of the contribution.

## Three complementary perspectives

| Perspective | Question | What to preserve when relevant |
| --- | --- | --- |
| Knowledge BOM — knowing | What do we know, and how well is it supported? | Claims, sources, observations, measurements, assumptions, hypotheses, uncertainty, contradictory evidence, dates and provenance. |
| Cognitive BOM — working and evaluating | How did we obtain or assess the information? | Research or test method, inputs, tools/models and versions where relevant, environment, selection criteria, checks, limitations and actual results. Record inspectable work, not private AI reasoning. |
| Decision BOM — choosing | What are we proposing or deciding, and why? | Objective, value, options, criteria, constraints, rationale, trade-offs, rejected or deferred alternatives, authority, risks and reconsideration triggers. |

These perspectives overlap and may be captured in one readable Markdown issue or report, with links and optional structured metadata. Do not force three separate documents or a record for every sentence. Use expanded names to avoid confusion with the Cryptography Bill of Materials (CBOM), which is a different concept. This project-specific primer is intentionally small and provisional.

## Contribution types and proportionate evidence

| Type | Minimum useful information |
| --- | --- |
| Idea or research question | The idea or question, why it could be useful, and what would help investigate it. No external citation is mandatory for an original idea; distinguish any supporting factual assertions. |
| Hypothesis or suspected gotcha | Proposed explanation or possible failure, applicable conditions, potential consequences and a way to test or disconfirm it. Label unverified. |
| Observed gotcha or operational lesson | What happened, when, relevant product/version/configuration, scope, evidence or redacted reproducible observations, uncertainty and why it matters. If evidence cannot be shared, label as a lead, not a verified general finding. |
| Resource, dataset, tool or service | Canonical public URL or verified SecID, task and audience, concrete value, incremental benefit where applicable, evidence, costs/access, limitations, maintenance and relevant affiliation. Do not imply independent testing unless performed. |
| Factual claim or correction | Specific claim, primary or otherwise appropriate verifiable evidence, source location, date/version, exact scope and limits. Explain what is being corrected and why. |
| Benchmark or experiment | Actual measured results, test environment, versions/configuration, method, baseline, sample, units, relevant variance or limitations, and reproducibility information. Separate measured and modeled results. |
| Recommendation or prompt change | Proposed action/change, rationale, evidence, relevant alternatives/trade-offs, applicability, risks and how to evaluate improvement. Include reproducible failure/evaluation cases where appropriate. |

Distinguish source assertions, direct observations, measured results, inference, hypotheses, proposals and adopted decisions. A citation demonstrates that a source made a claim, not necessarily that the claim is true. A valid observation in one environment does not establish a universal product limitation. No need to invent a citation for an original idea. Do not confuse lack of evidence with evidence of absence.

## What we want contributed: intellectual asset taxonomy

The categories below are intentionally overlapping. They identify what a contribution contains, not the maturity, evidence strength or review status of the submission. A documented gotcha may contain knowledge, evidence, a technique, a decision method and executable expertise. Choose relevant categories only; contributors do not need to understand the whole taxonomy.

### Knowledge — what we know
- Facts and verifiable information.
- Definitions, terms, acronyms, synonyms and explanations.
- Algorithms, parameters, protocols, formats, specifications and standards.
- Product/version-specific capabilities, default behavior, configuration, constraints and limitations.
- Dates, milestones, support windows and retirement events.
- Laws, policies, contractual requirements and guidance, with exact applicability.
- Relationships and dependencies, including trust, signing, recovery and suppliers.
- Historical cases, threat intelligence, emerging cryptanalysis and security assumptions.
- Economic intelligence, supply constraints, replacement rates and migration costs.
- Corrections, supersessions and updates to existing knowledge.

### Evidence — what supports knowledge
- Primary sources, public papers, reports, vendor documentation and authoritative references.
- Public datasets, observations, measurements, benchmarks and experiments.
- Negative findings, failed approaches and contradictory evidence.
- Independent validation and reproduction.
- Scope, provenance, uncertainty, version/date boundaries and limits of evidence.

### Resources — what we can use
- Software tools, services, APIs, data sources, catalogs and registries.
- Educational resources, tutorials and reference implementations.
- SecID identities, mappings, resolution improvements and lightweight discovery tags.
- Consumption notes: how to access, select, interpret and safely use resources.
- Reusable identity belongs upstream/SecID where appropriate; curated value, testing and application guidance belong in the PQC knowledge layer. No blanket vendor exclusion; explain value and relevant affiliation.

### Cognition — how we investigate and understand
- Research, discovery, measurement, analysis, evidence evaluation and validation methods.
- Modeling techniques, mental models, heuristics and reasoning frameworks.
- Questions experts know to ask, methods for recognizing hidden dependencies, and interpretation guidance.
- Techniques for comparing sources, assessing uncertainty and preventing misleading inferences.

### Techniques — how we accomplish work
- Configuration, implementation, optimization, testing and migration techniques.
- Interoperability and coexistence, compensating controls, monitoring, recovery and retirement.
- Operational and architectural patterns and anti-patterns.
- Safe scope, prerequisites, applicability, validation, rollback and actual outcomes where relevant.

### Decisions — what was chosen and why
- Anonymized technical, security, business, procurement, timing and risk acceptance decisions.
- Objectives, criteria, assumptions, constraints, rationale, risks and costs.
- Selected, rejected and deferred alternatives, outcomes, revisions and triggers for reconsideration.
- Label actual, proposed and fictional decisions distinctly.

### Decision methods — how we choose
- Risk/exposure/urgency assessments, prioritization and option comparison.
- Cost-benefit, lifecycle/renewal and value-of-information analysis.
- Customer impact, procurement evaluation, sequencing, logistics and critical-path models.
- Enforcement/retirement decision frameworks, thresholds, trees, escalation and reassessment criteria.
- Worked methods adaptable to the user's context, not universal rules.

### Ideas, gotchas and opportunities — what to investigate
- Original ideas, research questions, hypotheses, unexplored research and suspected failure modes.
- Documented gotchas, unexpected dependencies and practical lessons.
- Opportunities to improve protection, reduce costs and reuse existing work, infrastructure or budgets.
- Proposed experiments, future scenarios and emerging risks.
- Unverified ideas do not require invented citations; factual assertions within them still require evidence. Observations must be appropriately scoped.

### Executable expertise — how we teach AI
- New or improved prompts, Agent Skills instructions and task workflows.
- Retrieval, resource selection, tool use and interpretation.
- Questions, proactive gotchas and opportunities, adaptation to expertise and context.
- Deliverable/report templates, communication and explanation methods.
- Authorization, safe execution, safeguards, feedback and contribution assistance.
- Route canonical skill changes through the designated owner and test behavior.

### Evaluation — how we establish usefulness
- Representative scenarios, worked examples, success and failure cases, expected behavior.
- Regression tests, baseline vs skill comparisons, actual evaluation outputs and reviewer corrections.
- Evaluation methodologies, quality metrics, limitations and named model/client/version/tool context.
- AI client, skill and plugin install, compatibility and update tests.
- Label fictional scenarios, proposed tests and actual executed tests separately.

### Communication and knowledge engineering
- Better explanations, analogies, graphics, diagrams and accessible representations.
- Data structures, schemas, organization, metadata and tagging.
- Source indexes, resource discovery, maintenance, consistency and quality checks.
- Contribution process and review improvements.

Every contribution must explain why it is valuable to users and merits inclusion. CSA reviews before incorporation; registration, curation, source verification, software inspection, testing and independent reproduction are different things. An idea may be accepted as a research lead without being accepted as true. Retain relevant review decisions and rationale; no private data or unnecessary spam retention.

## Lightweight contribution template

Use what is applicable. Short answers are welcome; elaborate only when the significance or uncertainty warrants it.

- **Type and summary:** What are you submitting? Is it an idea, observation, sourced claim, resource, test, recommendation, or combination?
- **Why valuable / why accept:** Who benefits, what problem does this address, and what does it improve or add?
- **Knowledge / evidence:** What is known, asserted, observed, inferred or hypothesized? Link sources or verified SecIDs where applicable, identify dates, exact versions and source locations, distinguish paraphrases from quotations, and state uncertainty, contradictory evidence and gaps.
- **Cognition / method (when relevant):** How did you find, test or evaluate it? What inputs, tools, versions, conditions and checks were used? What was not tested?
- **Proposed decision (when relevant):** What should change, what alternatives were considered, what trade-offs or constraints matter, and what could change your recommendation?
- **Disclosures:** Relevant affiliation/conflicts, cost/access, rights/licensing, privacy limitations and any AI assistance relevant to verification. Never submit private inventories, credentials, private keys, customer data, confidential logs or material you lack rights to share.

An AI can help draft the contribution but must not invent sources, measurements, benefits or reviewer decisions, and must not submit without authorization.

## Two illustrative submissions

**Idea — unverified:** Could older printers accept a larger PQC-enabled firmware signature without exhausting boot-time memory? Useful because firmware trust may be a harder constraint than network encryption. Proposed investigation: review public model-specific boot/update documentation, then use authorized representative lab tests if feasible. No assertion that any printer is affected; no source is needed for posing the question.

**Hypothetical observation — not an actual test:** A test environment's TLS intermediary drops a connection when a ClientHello spans multiple TCP segments. Potential value: avoid rollout failures even when clients and servers support the new key exchange. A real submission should supply versions, configuration, actual negotiation, sanitized evidence, comparison with a matched baseline and test limits. Reviewers would determine whether the observation supports an implementation-specific gotcha, not a universal claim.

## Review and acceptance

CSA reviews all submissions before inclusion, proportionate to significance. Assess relevance, evidence quality, technical accuracy, privacy, licensing, conflicts, duplication and manipulation/promotion risk. A reviewer may request clarification, decline a submission, accept it as a research lead, accept a scoped observation, or promote reviewed evidence to maintained guidance. Record the actual disposition, accountable reviewer, rationale, conditions/limitations and material reconsideration triggers; preserve contrary findings and history. A proposal is not an accepted decision, and a review is not a software test. Retrospective rationale must be labeled rather than presented as contemporaneous evidence. The step-by-step review procedure, with worked dispositions, is in [REVIEWING.md](../.github/REVIEWING.md).

Keep resource identity/resolution (SecID where appropriate) distinct from curated inclusion, verification and domain-specific guidance. For worked examples from this project, see the [decision records](decisions/README.md) and [quote records](../data/evidence/README.md). See also the [contribution instructions](../.github/CONTRIBUTING.md), [source guide](sources.md) and [licensing](../licenses/LICENSING.md).
