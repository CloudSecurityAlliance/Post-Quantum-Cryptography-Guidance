# CSA Post-Quantum Cryptography Guidance

*Because cryptography is everyone's responsibility now.*

**Contents**

- [Get help from the AI assistant](#get-help-from-the-ai-assistant)
- [Start now. Don't panic.](#start-now-dont-panic)
- [Three things to do now](#three-things-to-do-now)
- [The reasons to wait](#the-reasons-to-wait-and-what-answered-them)
- [From software to silicon](#from-software-to-silicon-make-pqc-practical)
- [Modernize with the future in mind](#modernize-with-the-future-in-mind)
- [Explore the project](#explore-the-project)
- [The next questions](#the-next-questions-we-need-to-answer)
- [Contribute](#contribute)
- [License](#license)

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

**Release status:** these skills are [release 0.2.1](CHANGELOG.md), a preview. Some release gates aren't met yet; see [what has been tested](docs/testing.md).

- **Any chatbot:** paste [`pqc-start`](skills/pqc-start/SKILL.md), which also works alone, into an AI assistant your organization approves. For depth, paste the whole [`assess`](SKILLS.md) skill. If the assistant can't retrieve linked resources, provide the relevant files.
- **Agent Skills clients:** install the skills in [skills/](skills/README.md): `pqc-start`, the six task skills, and the assessment skill, packaged as [`post-quantum-cryptography-guidance`](skills/post-quantum-cryptography-guidance/SKILL.md).
- **Claude Code:** the [plugin](demo-plugin/README.md) packages `assess`, updated to 0.2.1; packaging every skill is planned for 0.3.0. The plugin hasn't yet been tested in Claude Code.
- **Earlier release 0.1.0:** the [standalone skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/SKILLS.md) ([raw text](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.1.0/SKILLS.md)), the [packaged skill](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/skills/post-quantum-cryptography-guidance/SKILL.md) and the [plugin](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/v0.1.0/demo-plugin/README.md).

Then ask a question, [choose a task](skills/prompts.md), or try the [fictional business-impact demonstration](examples/business-impact.md). No installation is needed for advice or preparation. The skill is instructions, not software. In 0.1.0 it tells the assistant to work only on systems you're authorized to assess, to stay read-only by default, to take each specific action only with your explicit approval, and never to ask for credentials. The 0.2.0 skills add stricter rules: non-public data stays in your own environment, and each run or changed target needs its own yes. This is evidence-based decision support, not certification or a guarantee of security.

## Start now. Don't panic.

The technical direction is clear: move quantum-vulnerable public-key cryptography to appropriate standardized post-quantum cryptography (PQC), and keep the ability to change again. CSA has [researched quantum-safe security since 2015](https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security). Recent developments increase urgency, but the transition has been anticipated for years.

**Published timelines give a planning perspective, not a guarantee.** Cloudflare (all products and internal infrastructure), Microsoft (critical products and services, to hybrid cryptography) and Okta (Okta and Auth0 products) target the end of 2027. AWS has 2027 dates for parts of its migration but no overall completion date, and Google Cloud and Tencent Cloud have 2027 milestones for parts of theirs and target 2029 across their services, with some parts that will (Tencent Cloud) or may (Google Cloud) continue later. Many government roadmaps identify priority work around 2030–2031 and broader transitions by 2035. NIST's dates, for use under its standards, are now earlier: elliptic curves smaller than 384 bits, such as P-256, are deprecated now and disallowed after 2027 (see December 30, below). Establish your own exposure and urgency: some systems need action now, and published targets don't make anything safe until those dates.

[![Published PQC migration targets by organization and year](data/graphics/migration-pace.svg)](data/README.md)

*Selected published targets, not security ratings, identical commitments or achieved protection. Dates beside organization names show announcement or source dates. Chevrons indicate earlier revised targets; faded markers show previous targets.*

**The chronology matters.** The shift was underway before the December 2026 disclosures:
- NIST selected its initial algorithms in [July 2022](https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms) and published the first three final standards in [August 2024](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved).
- [Microsoft accelerated its target from 2033 to 2029 in June 2026](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/). Google Cloud and Tencent published 2029 roadmaps in August and November.
- After the December 2 joint US government statement, AWS announced acceleration without a completion date. Cloudflare announced its revised 2027 target on December 3.
- Also on December 3, [NIST said](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) it remains confident in its post-quantum standards. It urged organizations to accelerate their migration, and said it would soon release a revised, more aggressive deprecation timeline, which it did on December 30.
- On December 4, CSA published a [joint statement from the cybersecurity community](https://cloudsecurityalliance.org/accelerating-pqc). It asks organizations to start with one critical service within 30 days, and technology providers to give customers a migration plan for one product line.
- On December 16, [AWS said](https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/) it expects to complete post-quantum key exchange across all public service TLS endpoints, and across all protocols, by March 2027, and that it is moving up its goal for issuing post-quantum certificates in ACM to December 31, 2027. The same day, [Okta published a roadmap](https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/) ending in Q4 2027. On December 18, [Microsoft moved its target for critical products and services to the end of 2027](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/), to hybrid cryptography, with plan and roadmap details promised for late January 2027.
- On December 30, [NIST replaced its transition dates](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) with earlier ones. They apply to use under NIST standards and guidelines, and bind others only where a law, regulation or contract adopts them:
  - **Elliptic curves smaller than 384 bits, including P-256 and Ed25519:** deprecated now, and disallowed after 2027 except for verifying signatures and recomputing keys for information already protected.
  - **Other quantum-vulnerable public-key algorithms, such as RSA and P-384:** deprecated after 2028.
  - **All of them:** planned to be generally disallowed after 2032.
  - **Hybrids:** you don't need to turn off a hybrid such as X25519MLKEM768 because of this. A disallowed curve can still be one part of a hybrid [if another part is approved](data/migration-timelines.md#nists-revised-schedule-and-hybrids).
- The same day, [five US agencies](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography) named what to migrate first: DSA, deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24), pairing-based cryptography, and prime-field elliptic curves other than P-384 and P-521, such as P-256 and Ed25519. They call the first three the most vulnerable, to be mitigated immediately.

**Prepare now for February and March 2027: browsers and platforms plan to stop trusting CA certificates with P-256 keys.** From 00:00 UTC on March 15, 2027, Chrome plans to reject public TLS certificates whose chain includes a certificate authority (CA) certificate with an ECDSA P-256 key, and Mozilla has announced its intent to do the same for public TLS in Firefox on that date. Edge plans to stop trusting site certificates that chain to a P-256 CA by the same date; its announcement doesn't mention an exception for private PKI. Apple's policy says it will block P-256 CA certificates in its root program on that day for every trust purpose, not only TLS. Certificates already issued under these CAs would be rejected from each program's date, even if they haven't expired. Microsoft plans to remove trust in P-256 roots in its Trusted Root Program from Windows earlier, on February 23, 2027. At least one CA plans to revoke its P-256 intermediates on or before March 15. A website's own P-256 key isn't affected for now, though Chrome and Edge recommend moving off it. The replacement CA keys, P-384 and RSA, are still quantum-vulnerable: this is an interim step, not post-quantum authentication.
- Find certificates whose chain includes a P-256 CA and that are still valid on March 15, 2027, or February 23 for chains to a P-256 root in the Microsoft Trusted Root Program where clients use the Windows trust store. Replace them with certificates from a chain with no P-256 CA key before then, or sooner if your CA's timeline says so. Don't wait for normal renewal: Edge says "by" March 15, so finish well before. On Apple platforms, and for chains to those Windows roots, this also covers uses other than TLS, such as S/MIME.
- Make sure renewals come from a chain with no P-256 CA key; Apple's policy bars CAs from issuing subscriber certificates from P-256 CA keys from January 15, 2027. Stop serving P-256 intermediates or cross-certificates, check that your servers, clients and tools work with the new chains, and don't pin roots or intermediates. A CA may pause ECDSA issuance while it switches, so be ready to request and deploy an RSA certificate and chain if needed.
- Separately, new public TLS certificates are limited to 100 days from March 15, 2027, so automate renewal.

[Dates, scope and sources](data/graphics/future-transitions.md#p-256-ca-certificates-scope-effect-and-actions)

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
- the planned end of trust in CA certificates with P-256 keys, in February and March 2027;
- changes to UTC timekeeping;
- legacy telecommunications network retirements;
- the 2036 Network Time Protocol rollover;
- the 2038 Unix timestamp and legacy GPS week-number limits.

Where you're already upgrading or renewing, address them together where practical, without delaying urgent security work. That can reduce premature replacement, disruption, cost and technical debt.

[![Selected technology transitions from 2026 to 2048, including certificate lifetimes, the planned February–March 2027 end of trust in CA certificates with P-256 keys, continuous UTC, a carrier-specific 2G retirement, PQC milestones, NTP, Unix time and legacy GPS rollovers, with illustrative 10- and 20-year asset lifetimes](data/graphics/future-transitions.svg)](data/graphics/future-transitions.md)

*Draft illustration. Scheduled changes, published targets and fixed technical boundaries are distinct; none implies universal failure. [Full-size SVG](data/graphics/future-transitions.svg) · [Sources, scope and limitations](data/graphics/future-transitions.md).*

## Explore the project

| Resource | Purpose |
|---|---|
| [Skills for 0.2.1](skills/README.md) · [Templates](templates/README.md) · [Prompt scripts](prompt-scripts/README.md) | Task skills, working files and read-only checks, release 0.2.1 |
| [Evaluation harness](evaluation/README.md) · [Results](evaluation/results/) | Adversarial tests of the skills on real AI clients, with published results |
| [Migration evidence](data/README.md) · [Research watchlist](docs/research-watchlist.md) | Timeline, open questions and research opportunities |
| [Current situation](docs/intelligence.md) | A dated briefing on the December 2026 developments, separating facts, statements and research leads |
| [Does the software you run support PQC?](data/readiness/summary.md) | Operating systems, applications and libraries: earliest recorded release, key exchange or signatures, and whether it is on by default. Details by [OS version](data/readiness/operating-systems.md), [application](data/readiness/applications.md) and [library](data/readiness/libraries.md) |
| [Vendor statements](data/vendors/index.md) | What vendors have published about their own post-quantum plans, shipped capabilities and advice, by function and date; attributed, not ranked |
| [Questions the news is prompting](docs/questions-from-the-news.md) | Questions the December 2026 news may prompt from leaders, boards, customers, insurers and vendors |
| [Misconceptions](docs/misconceptions.md) | Common misconceptions, what is true in each, and the correction, with sources |
| [Questions from the community](docs/questions-from-the-community.md) | What people asked on Hacker News and Reddit around the December 2026 statements, and confusions to correct |
| [What the community research means](docs/community-research-findings.md) | Eight topics from the Hacker News, IETF and pqc-forum research where adopters can go wrong and this project says little: key formats, signing a digest, interoperation, registry status, side channels, stateful signers, and two common beliefs. With proposed changes |
| [NIST pqc-forum](docs/nist-pqc-forum.md) | 184 threads from NIST's public post-quantum discussion list, 2016 to 2026: attacks, parameters, patents and the details of the standards, with the questions that matter to adopters |
| [IETF mailing lists](docs/ietf-mailing-lists.md) | 167 IETF and IRTF mailing-list threads on post-quantum cryptography, 2016 to 2026: what standards participants argued about, the outcomes the threads state, and the questions that matter to adopters |
| [Hacker News threads](docs/hacker-news-threads.md) | 121 Hacker News threads on post-quantum cryptography, 2010 to 2026, every comment collected: each post, stand-out comments, questions and misconceptions |
| [Published questionnaires](data/questionnaires/README.md) | Published question sets, including the ASD, CISA and NSA vendor questions and Singapore's Quantum Readiness Index |
| [Practical guidance](docs/guidance.md) | Technical modernization, capabilities and validation |
| [Business-aware modernization](docs/business-modernization.md) | Data lifetimes, client populations, timing and investment |
| [Maturity and decision economics](docs/maturity.md) | Adapt assistance and compare options using evidence |
| [Procurement](docs/procurement.md) | Renewal opportunities and verifiable supplier requirements |
| [CSA publication history](docs/csa-pqc-publications.md) · [Source guide](docs/sources.md) | Research since 2015 and upstream references |
| [All documents](docs/README.md) | Every document in docs/, grouped by purpose, with the design records and plans |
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
