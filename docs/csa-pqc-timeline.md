# Timeline of CSA activity on post-quantum cryptography

Compiled December 4, 2026. This is the CSA track only; NIST, government and industry events are tracked separately.

CSA has published on quantum-safe security since 2015, after opening a working group charter for comment in 2014. Early work explained the threat. In 2017 it called for risk-management planning, in 2019 it set out preparation steps such as inventories and vendor roadmaps, and since 2024 it has covered controls, key management and deployment.

Dates are publication dates on CSA pages unless noted. "What it added" is this project's reading of each item. For what still holds, see [guidance that is still current](csa-guidance-still-current.md). For every item found, see the [publication history](csa-pqc-publications.md).

## 2012–2016: naming the problem

| Date | Event | What it added |
|---|---|---|
| 2012-09-21 | [Guest blog on computing power and cryptography][b2012] | Earliest mention of quantum risk found on CSA's blog. Mainly about cloud supercomputing. |
| 2014-10-24 | [Working group charter opened for comment][charter14] | Public start of the Quantum-Safe Security Working Group. Comments closed November 23. |
| 2015-05-19 | [What is Quantum-Safe Security][qss] | First CSA paper found on the topic: RSA and ECC will break, and captured data can be decrypted later. |
| 2015-05-28 | [Working group announced][wg15] | A CIO with no plan when public-key cryptography breaks. |
| 2015-08-05 | [What is Quantum Key Distribution][qkd] | QKD background, with a recommendation to use it. |
| 2015-09-28 | [What is Post-Quantum Cryptography][pqc] | Algorithm families, forged software updates, and hybrids as a bridge. |
| 2016-03-04 | RSA Conference panel, [announced in a guest blog][b2016] | Public outreach. The panel itself was not reviewed. |
| 2016-06-09 | [Quantum Random Number Generators][qrng] | Randomness as a prerequisite. |

## 2017–2019: from explaining to preparing

| Date | Event | What it added |
|---|---|---|
| 2017-01-24 | [Quantum-Safe Security Glossary][gloss] | Shared terms. |
| 2017-03-13 | [Applied Quantum-Safe Security][applied] | Start now; plan for quantum risk and fit the response to each use; cloud links and key management are exposed. |
| 2018-01-26 | [Awareness survey][survey] | 60% very or somewhat aware and 40% working to future-proof data. The report says the sample is not statistically significant. |
| 2018-04-19 | [A Day Without Safe Cryptography][day] | The business case for executives: payments, identity, suppliers and contracts. |
| 2018-05-23 | [The State of Post-Quantum Cryptography][state] | Migration of ten years or more; signed data that may be hard to authenticate later. |
| 2019-05-23 | [Preparing Enterprises for the Quantum Computing Cybersecurity Threats][prep] | The X + Y > Z test, inventory, crypto-agility and vendor roadmaps. |
| 2019-06-17 | [Mitigating the Quantum Threat with Hybrid Cryptography][hybrid] | Costs and limits of hybrids; implementation risk; diverse mathematics. |

## 2020–2023: a project plan, and a date to plan against

| Date | Event | What it added |
|---|---|---|
| 2020-07-07 | [Working group charter][charter20] | Scope covering both PQC and QKD. |
| 2020-11-04 | [First webinar found][web1] | Six more followed by April 20, 2022. |
| 2021-02-05 | [Blockchains in the Quantum Era][chain] | Signatures are the main exposure, and hashing is much less affected. |
| 2021-02-25 | [Confidence in Post Quantum Algorithms][conf] | Confidence comes from years of analysis, so expect some algorithms to fall. |
| 2021-10-19 | [Practical Preparations for the Post-Quantum World][pp] | The first full project plan: sponsor, team, inventory, analysis, mitigation and an emergency plan. |
| 2021-10 | *Crypto News*, earliest issue found | Monthly news digest. Issues were found to October 2025, not on CSA's site. |
| 2022-02-03 | [Emerging technology survey released][tech22] | 54% of respondents' organizations were not planning to use quantum-safe security. A different survey from 2018's, so the two don't show a trend. |
| 2022-03-09 | [Y2Q countdown clock][y2q] | Set to April 14, 2030, with a statement from CSA's CEO. A planning date, not a fact. |
| 2022-04-19 | [Getting Quantum Safe in 5 Slides][slides] | The 2021 plan condensed for leaders. |
| 2023-03-10 | [Working group charter 2023][charter23] | Updated scope and planned papers. |
| 2023-04-03 | [Is PQC Broken Already?][b2023] | An attack on an implementation is not a break of the algorithm, but side channels matter. |

## 2024–2026: controls, keys and deployment

| Date | Event | What it added |
|---|---|---|
| 2024-07-30 | [Governance with the Cloud Controls Matrix][ccm] (v1.1 dated 2024-09-26) | Maps PQC work to CCM controls. Says QKD is not part of any PQC solution. |
| 2024-08-15 | [Blog on FIPS 203, 204 and 205][b2024] | Published two days after the standards were finalized. |
| 2025-03-20 | [Blog on draft NIST IR 8547][b2025] | Turns the standards into transition steps. For dates, use [NIST's schedule of December 30, 2026](https://csrc.nist.gov/projects/crypto-transitions/timelines). |
| 2025-11-10 | [A Practitioner's Guide to Post-Quantum Cryptography][guide] | Data value, mitigation cost and where the risk sits: at rest, in transit and in signatures. Listed for the record; not used as a source here. |
| 2025-11-17 | [Blog on hybrid key exchange][bhybrid] | A hybrid TLS rollout, including tracking classical fallback. |
| 2026-03-15 | [Earliest Labs note found that is mainly about PQC][labs1] | AI-assisted rapid research; 14 notes found by December 3. |
| 2026-06-17 | [Quantum Computing & Artificial Intelligence][qai] | Related research, not migration guidance. |
| 2026-08-19 | [Post-Quantum Cryptography Key Management][km] | Key lifecycle, downgrade detection, HSM and KMS limits, and a phased roadmap. |
| 2026-09-28 | [Blog on starting at the root][root] | Find vulnerable wrapping keys and roots, sequence the change carefully, and don't declare success until the roots have moved. |
| 2026-10-30 | [Labs note on the final NIST IR 8547][labs8547] | Deadlines as vendor requirements. NIST has since moved the dates earlier (December 30, 2026). |
| 2026-11-20 | [Blog on defense contractors][bdef] | Plan PQC alongside US and Canadian defense compliance. |
| 2026-12-04 | [Joint statement][joint] | Start with one critical service within 30 days; providers should publish a usable migration plan. |
| Open to 2027-01-01 | Peer review of the [Practitioner's Guide v2][v2] and the [PQC Reference Architecture][arch] | Drafts, not final guidance. |

## What changed over time

- **Constant since 2015:** captured data can be decrypted later, start early, signatures matter, and hybrids can bridge the change.
- **Added by 2021:** fit the plan to the risk, inventory, crypto-agility, suppliers, governance and an emergency plan.
- **Added since 2024:** control mappings, the key hierarchy, downgrade detection, and continuous validation.
- **Never settled: QKD.** In May 2015 a paper recommended PQC and QKD together in one solution, and in August another listed QKD as one recommended technology. The 2017 paper recommended it for high-value links and those needing long-term privacy. The 2021 plan reserved it for specialized uses. The 2024 CCM mapping says opinions differ and that QKD is not part of any PQC solution, and a working group blog two weeks later said it could be used together with PQC. These are different authors and purposes, not a formal change of CSA policy. See [where QKD fits](research-watchlist.md#where-qkd-fits).

## Limits

- This shows what CSA published and when. It does not show that CSA caused, led or predicted work by NIST or others.
- It selects milestones. Press releases, most blogs and the individual webinars are in the publication history.
- Gaps between dates may reflect what was found, not a lack of activity.

[b2012]: https://cloudsecurityalliance.org/blog/2012/09/21/the-impact-of-computing-power-on-cryptography
[charter14]: https://cloudsecurityalliance.org/press-releases/2014/10/24/csa-seeks-input-on-open-peer-review-csa-quantum-safe-security-working-group-charter
[qss]: https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security
[wg15]: https://cloudsecurityalliance.org/blog/2015/05/28/csa-establishes-quantum-safe-security-working-group-and-releases-what-is-quantum-safe-security-position-paper
[qkd]: https://cloudsecurityalliance.org/artifacts/what-is-quantum-key-distribution
[pqc]: https://cloudsecurityalliance.org/artifacts/what-is-post-quantum-cryptography
[b2016]: https://cloudsecurityalliance.org/blog/2016/02/25/quantum-technologies-and-real-world-information-security-challenges
[qrng]: https://cloudsecurityalliance.org/artifacts/quantum-random-number-generators
[gloss]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-glossary
[applied]: https://cloudsecurityalliance.org/artifacts/applied-quantum-safe-security/
[survey]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-awareness-survey
[day]: https://cloudsecurityalliance.org/artifacts/a-day-without-safe-cryptography
[state]: https://cloudsecurityalliance.org/artifacts/the-state-of-post-quantum-cryptography
[prep]: https://cloudsecurityalliance.org/artifacts/preparing-enterprises-for-the-quantum-computing-cybersecurity-threats
[hybrid]: https://cloudsecurityalliance.org/artifacts/mitigating-the-quantum-threat-with-hybrid-cryptography
[charter20]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-working-group-charter/
[web1]: https://www.brighttalk.com/webcast/10415/442756
[chain]: https://cloudsecurityalliance.org/artifacts/blockchains-in-the-quantum-era
[conf]: https://cloudsecurityalliance.org/artifacts/confidence-in-post-quantum-algorithms
[pp]: https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world
[tech22]: https://cloudsecurityalliance.org/press-releases/2022/02/03/new-cloud-security-alliance-survey-finds-uneven-adoption-of-emerging-technologies
[y2q]: https://cloudsecurityalliance.org/press-releases/2022/03/09/cloud-security-alliance-sets-countdown-clock-to-quantum
[slides]: https://cloudsecurityalliance.org/artifacts/getting-quantum-safe-in-5-slides
[charter23]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-working-group-charter-2023
[b2023]: https://cloudsecurityalliance.org/blog/2023/04/03/is-pqc-broken-already-implications-of-the-successful-break-of-a-nist-finalist
[ccm]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix
[b2024]: https://cloudsecurityalliance.org/blog/2024/08/15/nist-fips-203-204-and-205-finalized-an-important-step-towards-a-quantum-safe-future
[b2025]: https://cloudsecurityalliance.org/blog/2025/03/20/nistir-8547-from-pqc-standards-to-real-world-implementations
[guide]: https://cloudsecurityalliance.org/artifacts/a-practitioners-guide-to-post-quantum-cryptography
[bhybrid]: https://cloudsecurityalliance.org/blog/2025/11/17/prepare-for-q-day-with-hybrid-mode-key-exchange
[labs1]: https://labs.cloudsecurityalliance.org/research/strategic-post-quantum-cryptography-migration-enterprise-roa/
[qai]: https://cloudsecurityalliance.org/artifacts/quantum-computing--artificial-intelligence-harnessing-the-synergy-of-two-emerging-technologies
[km]: https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management
[root]: https://cloudsecurityalliance.org/blog/2026/09/28/post-quantum-key-management-starts-at-the-root
[labs8547]: https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/
[bdef]: https://cloudsecurityalliance.org/blog/2026/11/20/pqc-for-defense-contractors-supporting-the-usa-and-canadian-governments
[joint]: https://cloudsecurityalliance.org/accelerating-pqc
[v2]: https://cloudsecurityalliance.org/artifacts/practitioner-s-guide-to-pqc-v2
[arch]: https://cloudsecurityalliance.org/artifacts/pqc-reference-architecture
