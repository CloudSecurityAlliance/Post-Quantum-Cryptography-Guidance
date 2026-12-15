# CSA Post-Quantum Cryptography Guidance

*Because cryptography is everyone's responsibility now.*

**Release 0.1.0 · December 2026**, the first public release of the guidance, the AI skill and the Claude Code plugin. **Release 0.2.0 is in preparation on `main`:** a family of task skills, with working-file templates and read-only prompt scripts. It ships only after it passes [adversarial testing](#what-has-been-tested), which it hasn't yet.

**Contents:** [Get help from the AI assistant](#get-help-from-the-ai-assistant) · [Start now. Don't panic.](#start-now-dont-panic) · [Three things to do now](#three-things-to-do-now) · [The reasons to wait](#the-reasons-to-wait-and-what-answered-them) · [From software to silicon](#from-software-to-silicon-make-pqc-practical) · [Modernize with the future in mind](#modernize-with-the-future-in-mind) · [What has been tested](#what-has-been-tested) · [Explore the project](#explore-the-project) · [The next questions](#the-next-questions-we-need-to-answer) · [Contribute](#contribute) · [License](#license)

## Get help from the AI assistant

There's no single first step that fits every organization. The AI assistant helps you find yours, whether you have one technical question or a full migration program. It works out what you're trying to accomplish and adapts to your knowledge, resources and governance. It also covers what your providers run for you and what is already changing, such as renewals and upgrades. It brings together technical, business, financial, procurement and operational expertise, built on [CSA research since 2015](docs/csa-pqc-publications.md). The approach is the same everywhere: measure, make sense of it, weigh the options, then act on guidance you can justify and defend. Acting means a plan with owners and dates, testing that covers interoperability, a way to recover or roll back, and a path for components that can't be upgraded in place.

**Seven questions it helps you answer:**

1. **Is our provider or vendor handling this?** Questions to send a supplier, and how to read the answer. Providers also get help answering their customers' questionnaires honestly. ([`pqc-vendors`](skills/pqc-vendors/SKILL.md))
2. **Where do we use public-key cryptography, and what do our systems actually negotiate?** An inventory built one service at a time, and how to measure what is really in use. ([`pqc-inventory`](skills/pqc-inventory/SKILL.md))
3. **What data could be recorded now and decrypted later?** Which data must stay secret for years, how it flows, and which flows to protect first. ([`pqc-data-exposure`](skills/pqc-data-exposure/SKILL.md))
4. **Where should we start?** A starting point that fits your organization, recorded as a decision with who made it. ([`pqc-where-to-start`](skills/pqc-where-to-start/SKILL.md))
5. **What is our plan?** Which deadlines bind and why, owners, dates, and what "done" means for each function. ([`pqc-plan`](skills/pqc-plan/SKILL.md))
6. **Does this plan, inventory or vendor answer hold up?** A check of someone's work, with findings, evidence and severity. ([`pqc-validate`](skills/pqc-validate/SKILL.md))
7. **What does this mean for us, in depth?** A full assessment across technical, business, financial and operational concerns. ([`assess`](SKILLS.md))

Not sure which question is yours? Start with [`pqc-start`](skills/pqc-start/SKILL.md). It works out what you're trying to accomplish, writes a short brief and routes you to the right skill. The skills use [working-file templates](templates/README.md) and [prompt scripts](prompt-scripts/README.md), which are instructions, never code.

**Release status:** these skills ship in release 0.2.0, now in [testing](#what-has-been-tested); its links are pinned to `v0.2.0`, which isn't tagged yet. Until it is, the released [0.1.0 skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/SKILLS.md) touches on all seven questions within one general skill.

- **Any chatbot:** paste [`pqc-start`](skills/pqc-start/SKILL.md), which also works alone, into an AI assistant your organization approves. For depth, paste the whole [`assess`](SKILLS.md) skill. If the assistant can't retrieve linked resources, provide the relevant files.
- **Agent Skills clients:** install the skills in [skills/](skills/README.md): `pqc-start`, the six task skills, and the assessment skill, packaged as [`post-quantum-cryptography-guidance`](skills/post-quantum-cryptography-guidance/SKILL.md).
- **Claude Code:** the [plugin](demo-plugin/README.md) packages `assess` today; packaging every skill is part of the 0.2.0 release. The plugin hasn't yet been tested in Claude Code.
- **Released 0.1.0:** the [standalone skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/SKILLS.md) ([raw text](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.1.0/SKILLS.md)), the [packaged skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/skills/post-quantum-cryptography-guidance/SKILL.md) and the [plugin](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/demo-plugin/README.md).

Then ask a question, [choose a task](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/skills/prompts.md), or try the [fictional business-impact demonstration](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/business-impact.md). No installation is needed for advice or preparation. The skill is instructions, not software. In 0.1.0 it tells the assistant to work only on systems you're authorized to assess, to stay read-only by default, to take each specific action only with your explicit approval, and never to ask for credentials. The 0.2.0 skills add stricter rules: non-public data stays in your own environment, and each run or changed target needs its own yes. This is evidence-based decision support, not certification or a guarantee of security.

## Start now. Don't panic.

The technical direction is clear: move quantum-vulnerable public-key cryptography to appropriate standardized post-quantum cryptography (PQC), and keep the ability to change again. CSA has [researched quantum-safe security since 2015](https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security). Recent developments increase urgency, but the transition has been anticipated for years.

**Published timelines give a planning perspective, not a guarantee.** Cloudflare is pursuing an accelerated end-2027 target, and other major providers target 2029. Many government roadmaps identify priority work around 2030–2031 and broader transitions by 2035. Establish your own exposure and urgency: some systems need action now, and published targets don't make anything safe until those dates.

[![Published PQC migration targets by organization and year](data/graphics/migration-pace.svg)](data/README.md)

*Selected published targets, not security ratings, identical commitments or achieved protection. Dates beside organization names show announcement or source dates. Chevrons indicate earlier revised targets; faded markers show previous targets.*

**The chronology matters.** The shift was underway before the December 2026 disclosures:
- NIST selected its initial algorithms in [July 2022](https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms) and published the first three final standards in [August 2024](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved).
- [Microsoft accelerated its target from 2033 to 2029 in June 2026](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/). Google Cloud and Tencent published 2029 roadmaps in August and November.
- After the December 2 joint US government statement, AWS announced acceleration without a completion date. Cloudflare announced its revised 2027 target on December 3.
- Also on December 3, [NIST said](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) it remains confident in its post-quantum standards. It urged organizations to accelerate their migration, and said it will soon release a revised, more aggressive deprecation timeline.
- On December 4, CSA published a [joint statement from the cybersecurity community](https://cloudsecurityalliance.org/accelerating-pqc). It asks organizations to start with one critical service within 30 days, and technology providers to give customers a migration plan for one product line.

**[Explore the timeline, original sources and migration pace framework →](data/README.md)** · [Current situation](docs/intelligence.md)

**Technology providers: give customers a migration plan they can use.** Say:
- which versions and configurations support standardized PQC today, and what is on by default;
- how customers can verify what is actually in use;
- what still depends on third parties;
- when customers can test or deploy the next step. Where a date isn't known yet, say so and give a date for the next update.

The [procurement guidance](docs/procurement.md) lists the evidence buyers can request.

## Three things to do now

- **Use available protections.** Upgrade supported clients and servers, test appropriate standardized PQC, and measure actual use. Distinguish enabling from enforcement.
- **Make existing investments work harder.** Use planned upgrades, hardware refreshes, service renewals and operational work where risk permits. Compare incremental costs and prioritize additional investment where justified.
- **Preserve future options.** Require relevant PQC capabilities and agility when purchasing new technology. Seek verifiable evidence and credible commitments; a vague roadmap promise is insufficient.

**Know your exposure.** Not all encrypted information has the same sensitivity or lifetime. Prioritize long-lived confidential data, critical services, certificates, signing, identity and trusted recovery. Strong symmetric encryption isn't automatically obsolete, and PQC key establishment isn't PQC authentication. Ask who depends on each service, who controls upgrades and what enforcement would break. Choose timelines by system and function, not by copying another organization's roadmap.

[Practical modernization](docs/guidance.md) · [Business-aware modernization](docs/business-modernization.md) · [Maturity and decision economics](docs/maturity.md) · [Procurement](docs/procurement.md)

## The reasons to wait, and what answered them

The case for starting hasn't changed: data protected by quantum-vulnerable key exchange can be captured now and decrypted later, and migration takes years. What changed between 2014 and 2026 is what organizations can act on:
- a production tool enables a hybrid post-quantum key exchange by default;
- NIST has picked algorithms and published final standards;
- US federal requirements now set dates for some systems.

One reason no outside event can remove is not knowing where your own cryptography is. Only an inventory of your systems answers that.

[![Draft PQC timeline, 2014 to 2026. OpenSSH enabled hybrid key exchange by default, NIST selected algorithms and finalized standards, and some US federal systems gained deadlines. Organizations still need to inventory their cryptography. CSA publications appear alongside.](data/graphics/pqc-reasons-to-wait.svg)](data/graphics/pqc-reasons-to-wait.md)

*Draft illustration. The reasons are this project's paraphrases, not quotations. The deadline reason is answered only for some US federal systems. The CSA band shows what CSA published and when; it doesn't claim CSA caused the events above it. [Full-size SVG](data/graphics/pqc-reasons-to-wait.svg) · [Sources, scope and limitations](data/graphics/pqc-reasons-to-wait.md) · [Full history](docs/pqc-history.md).*

## From software to silicon: make PQC practical

Decades of software optimization and hardware acceleration have hidden many of cryptography's performance costs. Post-quantum cryptography brings new computational and interoperability requirements. Test representative workloads, capacity, energy consumption and compatibility before broadly enabling or enforcing changes. Dedicated hardware may help, particularly on constrained devices and high-volume systems, but isn't necessary everywhere.

[![Draft PQC technology layers from applications to silicon, with separate hardware trust and selected Intel, Samsung, AWS and Cloudflare evidence](data/graphics/pqc-software-to-silicon.svg)](data/graphics/pqc-software-to-silicon.md)

*Draft illustration. Vendor-reported examples use different operations and baselines; they are not directly comparable. Hardware acceleration does not establish key isolation, and signing latency is not a battery-life measurement. [Full-size SVG](data/graphics/pqc-software-to-silicon.svg) · [Sources, scope and limitations](data/graphics/pqc-software-to-silicon.md).*

Even enabling PQC can expose hidden dependencies. Larger TLS handshakes have revealed network equipment and software that wrongly assumed the first message would fit in one packet.

## Modernize with the future in mind

PQC isn't the only foreseeable transition. These may all affect infrastructure bought and deployed today:
- shorter public TLS certificate lifetimes;
- changes to UTC timekeeping;
- legacy telecommunications network retirements;
- the 2036 Network Time Protocol rollover;
- the 2038 Unix timestamp and legacy GPS week-number limits.

Where you're already upgrading or renewing, address them together where practical, without delaying urgent security work. That can reduce premature replacement, disruption, cost and technical debt.

[![Selected technology transitions from 2026 to 2048, including certificate lifetimes, continuous UTC, a carrier-specific 2G retirement, PQC milestones, NTP, Unix time and legacy GPS rollovers, with illustrative 10- and 20-year asset lifetimes](data/graphics/future-transitions.svg)](data/graphics/future-transitions.md)

*Draft illustration. Scheduled changes, published targets and fixed technical boundaries are distinct; none implies universal failure. [Full-size SVG](data/graphics/future-transitions.svg) · [Sources, scope and limitations](data/graphics/future-transitions.md).*

## What has been tested

**Release 0.1.0** is a preview. Know its limits before relying on it:

- **No independent review by a cryptographer yet.** The content was written with AI assistance and reviewed by other AI systems, including two adversarial reviews of this release (one by Claude, one by OpenAI Codex), whose findings were addressed before release.
- **Its skill evaluation was self-run, not independent.** The AI that wrote 41 behavior cases answered them with a pre-0.1.0 draft, and a second AI graded them: 18 pass, 18 partial, 5 fail. The fixes are in 0.1.0 but weren't re-run. See the [evaluation cases](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation.md) and the [run](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/examples/evaluation-runs/2026-12-07-self-run/README.md).
- **The Claude Code plugin has not yet been tested in Claude Code.**

**The 0.2.0 skills are being tested adversarially before release** ([#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125)):
- **Cases.** 40 development cases, built from questions people asked on Hacker News and Reddit, observed [misconceptions](docs/misconceptions.md), and adversarial cases. 5 regression cases carry forward earlier failures from the [stories evaluation](examples/stories-evaluation.md). A sealed holdout set, written by a different AI, is kept from whoever fixes the skills until the final pass.
- **Method.** Each case runs in isolated, headless Claude and OpenAI Codex sessions, with the skill and without it. A separate AI grades each answer blind to the client and to whether the skill was used. See the [harness](evaluation/README.md).
- **Release bar, fixed before testing.** On the final candidate, for each client separately: no critical failures, every regression case passed, and at least 80% passed on the development set and, separately, on the holdout. A local plugin loader test follows. See the [full criteria](docs/plans/2026-12-14-adversarial-skill-tests.md#exit-criteria-frozen-in-stage-0).
- **Results so far (development set, with the skill).**
  - Claude passed 50% of cases at first, then 65% after two batches of fixes, and 65% after a third. Without the skill it passed 20%.
  - Codex passed 30% at first, then 40%, then 38%. Without the skill it passed 28%.
  - Claude's critical answers across the development and regression sets fell from 15 to 7, then to 5.
  - The third batch mainly corrected facts and closed safety gaps found by an adversarial review of the skill text by two model families ([#134](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/134)).
  - These runs used the entry skill each case names (`pqc-start` or `assess`). The tuning runs reused the first baseline, ran each non-safety case once, and didn't separately measure batch 2's last small merged edit.
  - **The bar isn't met yet.** See the [reference results](evaluation/results/2026-12-14-stage4-reference.md) [the first two batches of fixes](evaluation/results/2026-12-15-stage5-batches-1-2.md) and [the third](evaluation/results/2026-12-15-stage5-batch3.md).
- **Under the [audited test criteria](evaluation/results/2026-12-15-criteria-audit.md)** ([#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133)), development-set passes rose by one to three cases in every run, with and without the skill, and regression pass counts didn't change. After the third batch, Claude reaches 72% and Codex 40%. See [both rubrics side by side](evaluation/results/2026-12-15-audited-rubric-results.md).
- **Next.** A fourth batch of fixes for the remaining critical answers.

Report problems through [GitHub issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues).

## Explore the project

| Resource | Purpose |
|---|---|
| [Skills for 0.2.0](skills/README.md) · [Templates](templates/README.md) · [Prompt scripts](prompt-scripts/README.md) | Task skills, working files and read-only checks, in preparation for release 0.2.0 |
| [Evaluation harness](evaluation/README.md) · [Results](evaluation/results/) | Adversarial tests of the skills on real AI clients, with published results |
| [Migration evidence](data/README.md) · [Research watchlist](docs/research-watchlist.md) | Timeline, open questions and research opportunities |
| [Current situation](docs/intelligence.md) | A dated briefing on the December 2026 developments, separating facts, statements and research leads |
| [OS readiness directory](data/readiness/operating-systems.md) | Vendor evidence on PQC capabilities and defaults, by OS version |
| [Questions the news is prompting](docs/questions-from-the-news.md) | Questions the December 2026 news may prompt from leaders, boards, customers, insurers and vendors |
| [Misconceptions](docs/misconceptions.md) | Common misconceptions, what is true in each, and the correction, with sources |
| [Questions from the community](docs/questions-from-the-community.md) | What people asked on Hacker News and Reddit around the December 2026 statements, and confusions to correct |
| [Published questionnaires](data/questionnaires/README.md) | Published question sets, including the ASD, CISA and NSA vendor questions and Singapore's Quantum Readiness Index |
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

Moving to PQC is more than an encryption upgrade. Some of the most consequential questions concern the infrastructure that makes cryptography trustworthy and usable:

- **Who replaces the roots of trust?** How will public and private certificate authorities, browsers, operating systems and embedded devices migrate their trust anchors and certificate chains?
- **How do we securely deliver the next security update?** What happens when software signing, firmware verification, secure boot or recovery depend on quantum-vulnerable mechanisms, particularly in devices that are difficult or impossible to update?
- **What happens to existing information and signatures?** How do we manage previously collected ciphertext, long-lived encrypted archives, signed records, timestamps and evidence that must remain verifiable for decades?
- **Who can actually migrate?** How do we handle legacy clients, essential-service access, supplier dependencies, interoperability, performance and the capacity to test and deploy changes at scale?
- **How do we diversify our mathematical assumptions?** Can we reduce correlated risks by developing viable alternatives and maintaining the ability to change mechanisms again? NIST's selection of code-based HQC as a backup to lattice-based ML-KEM is an example.
- **Can AI help develop stronger cryptography?** AI may expand the mathematical design space researchers can explore, accelerate candidate evaluation, and assist with proofs and implementation verification. This is a research opportunity, not a demonstrated guarantee that AI will produce stronger or independently secure algorithms.

Some have proposed or partial solutions. We will follow the evidence and help users prepare; meanwhile, keep adopting reviewed standards and building agility rather than waiting for future breakthroughs. [Explore the open questions, research opportunities and sources](docs/research-watchlist.md).

## Contribute

Contribute publicly verifiable evidence, corrections, useful gotchas, operational opportunities, business ideas and improvements through GitHub issues or pull requests. Read the [contribution instructions](.github/CONTRIBUTING.md). Never submit private logs, keys, customer or confidential business information.

**Feedback and questions.** If you have feedback on this guidance, ideas to improve it, or any questions, email kseifried@cloudsecurityalliance.org.

## License

Original project content is released under [CC BY 4.0](LICENSE), including commercial reuse with attribution. The project's scripts are released under the [MIT license](licenses/LICENSE-CODE). Existing CSA publications, external resources, quotations, trademarks and separately licensed material are excluded. See [licensing and attribution](licenses/LICENSING.md).
