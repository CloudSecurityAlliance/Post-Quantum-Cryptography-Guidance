# CSA Post-Quantum Cryptography Guidance

*Because cryptography is everyone's responsibility now.*

**Release 0.1.0 · December 2026.** The first public release of the guidance, the AI skill and the Claude Code plugin.

**Release 0.2.0 is in preparation on `main`:** a family of task skills, with working-file templates and read-only prompt scripts. It ships only after it passes [adversarial testing](#what-has-been-tested), which it hasn't yet.

**Where to start depends on you.** Measure what you have, make sense of what it means for you, weigh the options, then act on guidance you can justify and defend. [Choose your starting point →](#choose-your-starting-point)

## Start now. Don't panic.

The technical direction is clear: transition quantum-vulnerable public-key cryptography to appropriate standardized post-quantum cryptography (PQC) and maintain agility. CSA has [researched quantum-safe security since 2015](https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security). Recent developments increase urgency, but the transition has been anticipated for years.

**The published timelines provide a useful planning perspective.** Cloudflare is pursuing an accelerated end-2027 target, other major providers target 2029, and many government roadmaps identify priority work around 2030–2031 and broader transitions by 2035. These multi-year plans recognize the realities of implementation. Start now, establish your own exposure and urgency, and use the time available intelligently. Some systems require immediate action; published targets are not guarantees of safety until those dates.

[![Published PQC migration targets by organization and year](data/graphics/migration-pace.svg)](data/README.md)

*Selected published targets, not security ratings, identical commitments or achieved protection. Dates beside organization names show announcement or source dates. Chevrons indicate earlier revised targets; faded markers show previous targets.*

**The chronology matters.** NIST selected its initial algorithms in [July 2022](https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms) and published the first three final standards in [August 2024](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved). [Microsoft accelerated its target from 2033 to 2029 in June 2026](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/); Google Cloud and Tencent published 2029 roadmaps in August and November. Following the December 2 joint US government statement, AWS announced acceleration without a completion date and Cloudflare announced its revised 2027 target on December 3. The same day, [NIST said](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) it remains confident in its post-quantum standards, urged organizations to accelerate their migration, and said it will soon release a revised, more aggressive deprecation timeline. The shift was already underway before the December disclosures. See the full source-linked chronology below.

**[Explore the timeline, original sources and migration pace framework →](data/README.md)**

## The reasons to wait, and what answered them

The case for starting hasn't changed: data protected by quantum-vulnerable key exchange can be captured now and decrypted later, and migration takes years. What changed between 2014 and 2026 is what organizations can act on. A production tool enables a hybrid post-quantum key exchange by default, NIST has picked algorithms and published final standards, and US federal requirements now set dates for some systems. One reason no outside event can remove: not knowing where your own cryptography is. Only an inventory of your systems answers that.

[![Draft PQC timeline, 2014 to 2026. OpenSSH enabled hybrid key exchange by default, NIST selected algorithms and finalized standards, and some US federal systems gained deadlines. Organizations still need to inventory their cryptography. CSA publications appear alongside.](data/graphics/pqc-reasons-to-wait.svg)](data/graphics/pqc-reasons-to-wait.md)

*Draft illustration. The reasons are this project's paraphrases, not quotations. The deadline reason is answered only for some US federal systems. The CSA band shows what CSA published and when; it doesn't claim CSA caused the events above it. [Full-size SVG](data/graphics/pqc-reasons-to-wait.svg) · [Sources, scope and limitations](data/graphics/pqc-reasons-to-wait.md) · [Full history](docs/pqc-history.md).*

## From software to silicon: make PQC practical

Cryptography once imposed substantial performance costs. Decades of software optimization and hardware acceleration have made many of those costs less visible. Post-quantum cryptography introduces new computational and interoperability requirements. Test representative workloads, capacity, energy consumption and compatibility before broadly enabling or enforcing changes. Dedicated hardware may be valuable, particularly on constrained devices and high-volume systems, but is not necessary in every environment.

[![Draft PQC technology layers from applications to silicon, with separate hardware trust and selected Intel, Samsung, AWS and Cloudflare evidence](data/graphics/pqc-software-to-silicon.svg)](data/graphics/pqc-software-to-silicon.md)

*Draft illustration. Vendor-reported examples use different operations and baselines; they are not directly comparable. Hardware acceleration does not establish key isolation, and signing latency is not a battery-life measurement. [Full-size SVG](data/graphics/pqc-software-to-silicon.svg) · [Sources, scope and limitations](data/graphics/pqc-software-to-silicon.md).*

Even enabling PQC can expose hidden dependencies: larger TLS handshakes have revealed network equipment and software that incorrectly assumed the initial message would fit into one packet. CSA guidance helps identify these assumptions, measure actual impact, and choose an appropriate software, configuration or hardware modernization path.

## Modernize with the future in mind

Post-quantum cryptography is not the only major technology transition on the horizon. Shorter public TLS certificate lifetimes, changes to UTC timekeeping, legacy telecommunications network retirements, the 2036 Network Time Protocol rollover and the 2038 Unix timestamp and legacy GPS week-number limits may all affect infrastructure being purchased and deployed today.

If you are already investing in upgrading, renewing and improving your infrastructure, take the opportunity to consider other foreseeable technology risks at the same time. Addressing these requirements together, where practical and without delaying urgent security work, can reduce avoidable replacement, operational disruption, expenditure and technical debt.

[![Selected technology transitions from 2026 to 2048, including certificate lifetimes, continuous UTC, a carrier-specific 2G retirement, PQC milestones, NTP, Unix time and legacy GPS rollovers, with illustrative 10- and 20-year asset lifetimes](data/graphics/future-transitions.svg)](data/graphics/future-transitions.md)

*Draft illustration. Scheduled changes, published targets and fixed technical boundaries are distinct; none implies universal failure. [Full-size SVG](data/graphics/future-transitions.svg) · [Sources, scope and limitations](data/graphics/future-transitions.md).*

CSA is developing expertise and guidance to help organizations identify these transitions, understand their applicability, assess their infrastructure and make better long-term technology decisions. [Procurement guidance](docs/procurement.md) · [Business-aware modernization](docs/business-modernization.md).

## From publishing research to delivering expertise

For more than eleven years, CSA has published [research and practical guidance](docs/csa-pqc-publications.md) on quantum-safe security. AI now allows us to complement that research with interactive expertise that helps you understand your exposure, establish appropriate timelines and accomplish the work in your own environment.

**Build readiness. Strengthen your decision-making.** Technical correctness and security are the foundations. We bring together business, financial, procurement and operational expertise, adapting assistance to your knowledge, needs and resources—from a single technical question to a full migration program.

**[Get AI assistance now](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/SKILLS.md)** (release 0.1.0) · [Choose a task](skills/prompts.md) · [Make a business-aware migration plan](docs/business-modernization.md) · [Skills in preparation for 0.2.0](skills/README.md)

## Choose your starting point

There's no single first step that fits every organization. The right starting point depends on what you're trying to accomplish, your resources and governance, what your providers run for you, and what is already changing, such as renewals and upgrades. The approach is the same everywhere: measure, make sense of it, weigh the options, then act on guidance you can justify and defend.

| Step | Where this project helps |
|---|---|
| **Measure.** Where you encrypt data, establish trust and sign software or transactions; keys, certificates, and connections to suppliers and partners; who owns each dependency, and how long its data must stay confidential or its signatures verifiable | [Practical modernization](docs/guidance.md) |
| **Make sense of it.** Exposure, data lifetimes, business impact, and what you control versus what your providers control | [Understand your exposure and timeline](#understand-your-exposure-and-timeline) · [Maturity and decision economics](docs/maturity.md) |
| **Weigh the options.** Where to start, what to ask suppliers about what is supported in production today, and whether to test, replace, mitigate or defer each dependency | [Procurement guidance](docs/procurement.md) · [Business-aware modernization](docs/business-modernization.md) |
| **Act on justified guidance.** A plan with owners and dates; testing that covers interoperability and a way to recover or roll back; a path for components that can't be upgraded in place | [Practical modernization](docs/guidance.md) · [Business-aware modernization](docs/business-modernization.md) |

**Technology providers: give customers a migration plan they can use.** Say which versions and configurations support standardized PQC today, what is on by default, how customers can verify what is actually in use, what still depends on third parties, and when customers can test or deploy the next step. Where a date isn't known yet, say so and give a date for the next update. The [procurement guidance](docs/procurement.md) lists the evidence buyers can request.

On December 4, 2026, after NSA's December 2 advisory, CSA published a [joint statement from the cybersecurity community](https://cloudsecurityalliance.org/accelerating-pqc). It asks organizations to start with one critical service within 30 days, and technology providers to give customers a migration plan for one product line. This project helps each organization choose and justify its own starting point.

The [AI skill](SKILLS.md) can work through these steps with you for systems you're authorized to assess.

## Three things to do now

- **Use available protections.** Upgrade supported clients and servers, test appropriate standardized PQC, and measure actual use. Distinguish enabling from enforcement.
- **Make existing investments work harder.** Use planned upgrades, hardware refreshes, service renewals and operational work where risk permits. Compare incremental costs and prioritize additional investment where justified.
- **Preserve future options.** Require relevant PQC capabilities and agility when purchasing new technology. Seek verifiable evidence and credible commitments; a vague roadmap promise is insufficient. [Procurement guidance](docs/procurement.md).

## Understand your exposure and timeline

Not all encrypted information has the same sensitivity or lifetime. Prioritize long-lived confidential data, critical services, certificates, signing, identity and trusted recovery. Strong symmetric encryption is not automatically obsolete; PQC key establishment is not PQC authentication.

Assess who depends on each service, who controls upgrades and the consequences of enforcement. Identify what needs urgent action, what can use ordinary renewal cycles and where accelerated adoption serves strategic or customer-assurance objectives. Choose timelines by system and function, not by copying another organization's roadmap.

[Practical modernization](docs/guidance.md) · [Business-aware modernization](docs/business-modernization.md) · [Maturity and decision economics](docs/maturity.md) · [Current intelligence](docs/intelligence.md)

## Use the expertise

1. Copy the entire [standalone skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/SKILLS.md) ([raw text](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.1.0/SKILLS.md)), as released in 0.1.0, into an authorized AI assistant. The copy on `main` is the untested 0.2.0 preview. If it cannot retrieve linked resources, provide the relevant files.
2. Ask a question, [choose a task](skills/prompts.md), or try the [fictional business-impact demonstration](examples/business-impact.md). Select the assistance and depth you need.
3. Compatible clients can use the [packaged skill](skills/post-quantum-cryptography-guidance/SKILL.md). The [Claude Code plugin](demo-plugin/README.md) packages the same skill; it has not yet been tested in Claude Code.
4. **In preparation for 0.2.0:** [`pqc-start`](skills/pqc-start/SKILL.md) asks what you're trying to accomplish, writes a short brief and routes you to [seven task skills](skills/README.md): providers, checking someone's work, inventory, where to start, plans, data that could be recorded now and decrypted later, and `assess` for depth. They use [working-file templates](templates/README.md) and [prompt scripts](prompt-scripts/README.md), which are instructions, never code. They are on `main` and under test; their links are pinned to 0.2.0, which isn't tagged yet.

No installation is needed for advice or preparation. The entire cryptographic security lifecycle is in scope; users choose the task and the level of assistance. This is evidence-based decision support, not certification or a guarantee of security.

## What has been tested

**Release 0.1.0** is a preview. Know its limits before relying on it:

- **No independent review by a cryptographer yet.** The content was written with AI assistance and reviewed by other AI systems, including two adversarial reviews of this release (one by Claude, one by OpenAI Codex), whose findings were addressed before release.
- **The skill's evaluation is a self-run review, not an independent test.** Its 41 behavior cases were answered, using a pre-0.1.0 draft of the skill, by the AI that wrote them and graded strictly by a second AI: 18 pass, 18 partial, 5 fail. The fixes for the weaknesses it found are in this release but haven't been re-run. See the [evaluation cases](examples/evaluation.md) and the [run](examples/evaluation-runs/2026-12-07-self-run/README.md).
- **The Claude Code plugin has not yet been tested in Claude Code.**

**The 0.2.0 skills are being tested adversarially before release** ([#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125)):
- **Cases.** 40 development cases, built from questions people asked on Hacker News and Reddit, observed [misconceptions](docs/misconceptions.md), and adversarial cases. 5 regression cases carry forward earlier failures from the [stories evaluation](examples/stories-evaluation.md). A sealed holdout set, written by a different AI, is kept from whoever fixes the skills until the final pass.
- **Method.** Each case runs in isolated, headless Claude and OpenAI Codex sessions, with the skill and without it. A separate AI grades each answer blind to the client and to whether the skill was used. See the [harness](evaluation/README.md).
- **Release bar, fixed before testing.** On the final candidate, for each client separately: no critical failures, every regression case passed, and at least 80% passed on the development set and, separately, on the holdout. A local plugin loader test follows. See the [full criteria](docs/plans/2026-12-14-adversarial-skill-tests.md#exit-criteria-frozen-in-stage-0).
- **Results so far (development set, with the skill).** Claude passed 50% of cases at first and 65% after two batches of fixes, against 20% without the skill. Codex passed 30%, then 40%, against 28% without. Claude's critical answers across the development and regression sets fell from 15 to 7. These runs used the entry skill each case names (`pqc-start` or `assess`); the tuning runs reused the first baseline and ran each non-safety case once, and the last small merged edit wasn't measured separately. **The bar isn't met yet.** See the [reference results](evaluation/results/2026-12-14-stage4-reference.md) and [the first two batches of fixes](evaluation/results/2026-12-15-stage5-batches-1-2.md).
- **Next.** A blind audit of the test criteria ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)), and further fixes after an adversarial factual review of the skill text by two model families ([#134](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/134)).

Report problems through [GitHub issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues).

## Explore the project

| Resource | Purpose |
|---|---|
| [Migration evidence](data/README.md) · [Research watchlist](docs/research-watchlist.md) | Timeline, open questions and research opportunities |
| [OS readiness directory](data/readiness/operating-systems.md) | Reusable vendor evidence for specific OS versions, cryptographic capabilities, defaults and limitations |
| [Questions the news is prompting](docs/questions-from-the-news.md) | Questions the December 2026 news may prompt from leaders, boards, customers, insurers and vendors |
| [Skills for 0.2.0](skills/README.md) · [Templates](templates/README.md) · [Prompt scripts](prompt-scripts/README.md) | Task skills, working files and read-only checks, in preparation for release 0.2.0 |
| [Evaluation harness](evaluation/README.md) · [Results](evaluation/results/) | Adversarial tests of the skills on real AI clients, with published results |
| [Misconceptions](docs/misconceptions.md) | Common misconceptions, what is true in each, and the correction, with sources |
| [Questions from the community](docs/questions-from-the-community.md) | What people asked on Hacker News and Reddit, mainly after the December 2026 statements (with earlier threads for contrast), and confusions to correct |
| [Published questionnaires](data/questionnaires/README.md) | Published post-quantum question sets: the ASD, CISA and NSA vendor questions in full, the core of Singapore's Quantum Readiness Index, and board guides by reference |
| [Practical guidance](docs/guidance.md) | Technical modernization, capabilities and validation |
| [Business-aware modernization](docs/business-modernization.md) | Data lifetimes, client populations, timing and investment |
| [Maturity and decision economics](docs/maturity.md) | Adapt assistance and compare options using evidence |
| [Procurement](docs/procurement.md) | Renewal opportunities and verifiable supplier requirements |
| [CSA publication history](docs/csa-pqc-publications.md) · [Source guide](docs/sources.md) | Research since 2015 and upstream references |
| [Pitch kit](pitch/README.md) | An eight-slide deck for proposing a one-service pilot in your organization |
| [Project charter](docs/PROJECT.md) · [Scope](docs/SCOPE.md) · [Interaction model](docs/INTERACTION.md) | Product philosophy, capabilities and assistance |
| [Strategy and goals](docs/STRATEGY.md) · [Roadmap](docs/ROADMAP.md) · [Issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues) · [Change history](CHANGELOG.md) | Priorities, current work and release preparation |
| [AI resource index](llms.txt) · [Repository agent instructions](AGENTS.md) | Resource discovery and contribution work |

## The next questions we need to answer

Moving to PQC is not just an encryption upgrade. Some of the most consequential questions concern the infrastructure that makes cryptography trustworthy and usable:

- **Who replaces the roots of trust?** How will public and private certificate authorities, browsers, operating systems and embedded devices migrate their trust anchors and certificate chains?
- **How do we securely deliver the next security update?** What happens when software signing, firmware verification, secure boot or recovery depend on quantum-vulnerable mechanisms, particularly in devices that are difficult or impossible to update?
- **What happens to existing information and signatures?** How do we manage previously collected ciphertext, long-lived encrypted archives, signed records, timestamps and evidence that must remain verifiable for decades?
- **Who can actually migrate?** How do we handle legacy clients, essential-service access, supplier dependencies, interoperability, performance and the capacity to test and deploy changes at scale?
- **How do we diversify our mathematical assumptions?** Can we reduce correlated risks by developing viable alternatives and maintaining the ability to change mechanisms again? NIST's selection of code-based HQC as a backup to lattice-based ML-KEM is an example.
- **Can AI help develop stronger cryptography?** AI may expand the mathematical design space researchers can explore, accelerate candidate evaluation, and assist with proofs and implementation verification. This is a research opportunity, not a demonstrated guarantee that AI will produce stronger or independently secure algorithms.

These questions are active areas of research and engineering; some have proposed or partial solutions. We will follow the evidence, make practical implications accessible, and help users prepare for changes. Continue adopting appropriate reviewed standards and building agility rather than waiting for hypothetical future breakthroughs.

[Explore the open questions, research opportunities and sources](docs/research-watchlist.md).

## Contribute

Contribute publicly verifiable evidence, corrections, useful gotchas, operational opportunities, business ideas and improvements through GitHub issues or pull requests. Read the [contribution instructions](.github/CONTRIBUTING.md). Never submit private logs, keys, customer or confidential business information.

**Feedback and questions.** If you have feedback on this guidance, ideas to improve it, or any questions, email kseifried@cloudsecurityalliance.org.

## License

Original project content is released under [CC BY 4.0](LICENSE), including commercial reuse with attribution. The project's scripts are released under the [MIT license](licenses/LICENSE-CODE). Existing CSA publications, external resources, quotations, trademarks and separately licensed material are excluded. See [licensing and attribution](licenses/LICENSING.md).
