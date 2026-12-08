# CSA quantum-safe security and PQC publication history

**Research and guidance since 2015; operationalizing it today.** Bibliography extended December 4, 2026; see [how this inventory was built](#how-this-inventory-was-built-and-its-gaps).

See also [what still holds](csa-guidance-still-current.md) and the [CSA timeline](csa-pqc-timeline.md).

CSA opened the [proposed Quantum-Safe Security Working Group charter](https://cloudsecurityalliance.org/press-releases/2014/10/24/csa-seeks-input-on-open-peer-review-csa-quantum-safe-security-working-group-charter) for public comment on October 24, 2014, and published its first identified quantum-safe security position paper on May 19, 2015. Its [May 28, 2015 working group announcement](https://cloudsecurityalliance.org/blog/2015/05/28/csa-establishes-quantum-safe-security-working-group-and-releases-what-is-quantum-safe-security-position-paper) documents the group's existence and anticipates enterprises needing to respond to a future public-key cryptography break. In March 2017, *Applied Quantum Safe Security* called for the transition to start. This is an established research program, not a response invented for the December 2026 news cycle.

The technical direction is to transition quantum-vulnerable public-key functions to appropriate standardized PQC and maintain agility. The challenge is execution under finite budgets, time, staffing, vendor support and operational constraints. CSA's 2017 *Applied Quantum Safe Security* already treated the transition as risk management fitted to each use. This project applies that accumulated research through context-aware AI expertise, not by claiming that previous work omitted business considerations.

## From research to operational adoption

| Date | Milestone | What it enabled |
|---|---|---|
| October 2014 | CSA opens the proposed working group charter for comment | Public start of the working group's formation. |
| May 2015 | CSA publishes its first identified quantum-safe paper | Early awareness and understanding of future risks. |
| March 2017 | CSA publishes applied quantum-safe guidance | Risk-management planning fitted to each use, and a call to begin the transition. |
| July 5, 2022 | [NIST selects four algorithms](https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms) | Clearer technical direction and experimentation, not finalized production standards. NIST advised preparing rather than embedding unfinished algorithms in systems. |
| August 24, 2023 | [Three draft FIPS published](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline) | Public review and implementation preparation. |
| August 13, 2024 | [FIPS 203, 204 and 205 finalized](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved) | Standardized ML-KEM, ML-DSA and SLH-DSA ready for adoption. |
| 2026 | Selected commercial roadmaps accelerate | Implementation urgency increases; see [migration evidence](../data/README.md) for exact targets and announcements. |

The elapsed time between these stages is not evidence of complacency or negligence. Standards, protocols, products, validation, integration, procurement and safe deployment have different timelines. Some vendors supported experimental implementations before final standards; product-level availability must be verified independently. A standard or a vendor target does not prove protection in a user's environment.

The lesson is to anticipate change, use preparation time to expand available options and strengthen organizational capabilities. CSA's value is helping people build knowledge, strengthen decision-making and prepare for future transitions.

## December 2026 joint statement

On December 4, 2026 CSA published a joint statement from the cybersecurity community, two days after the NSA advisory. It asks organizations to start with one critical service within 30 days, and asks technology providers to give customers a migration plan they can use.

- [Joint statement and signatories](https://cloudsecurityalliance.org/accelerating-pqc)
- [Expert commentary](https://cloudsecurityalliance.org/accelerating-pqc-expert): individual views, including a Quantum-Safe Security Working Group co-chair. Most are from vendor executives. Attribute each to its speaker, not to CSA.
- [Press release](https://cloudsecurityalliance.org/press-releases/2026/12/04/cybersecurity-community-calls-for-faster-transition-to-post-quantum-cryptography)

The statement says the December 2 government assessment did not name an affected algorithm, and assessed that recent AI advances do not pose an immediate and widespread threat. Keep that qualification when citing it. This is separate from the December 2 statement by large technology companies.

## Published CSA research and related artifacts

This index includes 23 identified dated CSA artifact entries: migration guidance, technical papers, background resources, surveys, education and charters. Not all are PQC migration papers. The dates are the release dates on the [official Quantum-Safe Security publications index](https://cloudsecurityalliance.org/research/publications?term=quantum-safe-security) and individual artifact pages. Related artifacts, blogs, announcements, webinars and Labs notes are listed separately below. This is not a claim of exhaustive coverage.

| Released | Publication | Type | Relevance |
|---|---|---|---|
| 2015-05-19 | [What is Quantum Safe Security](https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security) | Position paper | Early overview of the threat and defensive approaches. |
| 2015-08-05 | [What is Quantum Key Distribution?](https://cloudsecurityalliance.org/artifacts/what-is-quantum-key-distribution) | Background | Related quantum communications technology; not synonymous with PQC. |
| 2015-09-28 | [What is Post-Quantum Cryptography](https://cloudsecurityalliance.org/artifacts/what-is-post-quantum-cryptography) | PQC primer | Explains risks to public-key infrastructure and secure communications. |
| 2016-06-09 | [Quantum Random Number Generators](https://cloudsecurityalliance.org/artifacts/quantum-random-number-generators) | Background | Randomness and its security role. |
| 2017-01-24 | [Quantum Safe Security Glossary](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-glossary) | Reference | Shared terminology. |
| 2017-03-13 | [Applied Quantum Safe Security](https://cloudsecurityalliance.org/artifacts/applied-quantum-safe-security/) | Practical guidance | Explicitly advocates beginning the quantum-safe transition. |
| 2018-01-26 | [Quantum-Safe Security Awareness Survey](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-awareness-survey) | Survey | Historical awareness baseline, not current adoption data. |
| 2018-04-19 | [A Day Without Safe Cryptography](https://cloudsecurityalliance.org/artifacts/a-day-without-safe-cryptography) | Impact analysis | Business and societal dependence on cryptography. |
| 2018-05-23 | [The State of Post-Quantum Cryptography](https://cloudsecurityalliance.org/artifacts/the-state-of-post-quantum-cryptography) | Technical survey | Historical survey of candidate families and transition challenges. |
| 2019-05-23 | [Preparing Enterprises for the Quantum Computing Cybersecurity Threats](https://cloudsecurityalliance.org/artifacts/preparing-enterprises-for-the-quantum-computing-cybersecurity-threats) | Practical guidance | Why and how enterprises should prepare. |
| 2019-06-17 | [Mitigating the Quantum Threat with Hybrid Cryptography](https://cloudsecurityalliance.org/artifacts/mitigating-the-quantum-threat-with-hybrid-cryptography) | Technical guidance | Hybrid constructions and their trade-offs; check current standards. |
| 2020-07-07 | [Quantum-Safe Security Working Group Charter](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-working-group-charter/) | Charter | Working group objectives; not its founding date. |
| 2021-02-05 | [Blockchains in the Quantum Era](https://cloudsecurityalliance.org/artifacts/blockchains-in-the-quantum-era) | Specialist guidance | Distributed ledger and blockchain context. |
| 2021-02-25 | [Confidence in Post Quantum Algorithms](https://cloudsecurityalliance.org/artifacts/confidence-in-post-quantum-algorithms) | Technical research | Algorithm confidence; historical NIST candidate context. |
| 2021-10-19 | [Practical Preparations for the Post-Quantum World](https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world) | Practical guidance | Actionable preparation blueprint and agility. |
| 2022-04-19 | [Getting Quantum Safe in 5 Slides](https://cloudsecurityalliance.org/artifacts/getting-quantum-safe-in-5-slides) | Executive education | Concise explanation of the problem and preparation. |
| 2023-03-10 | [Quantum-Safe Security Working Group Charter 2023](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-working-group-charter-2023) | Charter | Updated working group scope. |
| 2024-07-30 | [Quantum-Safe Security Governance with the Cloud Controls Matrix](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix) | Governance | Maps relevant CCM controls to preparation and agility. |
| 2025-11-10 | [A Practitioner’s Guide to Post-Quantum Cryptography](https://cloudsecurityalliance.org/artifacts/a-practitioners-guide-to-post-quantum-cryptography) | Practical guidance | Risk, data lifetime and mitigation costs. Listed for completeness; this project doesn't use it as a source. Version 2 is in peer review. |
| 2026-06-12 | [Post-Quantum Readiness for AI Model Infrastructure](https://cloudsecurityalliance.org/artifacts/post-quantum-readiness-for-ai-model-infrastructure) | Related research | PQC for AI model pipelines. The page returned 404 on December 4, 2026; its text was read through the CSA MCP server. Not used as a source. |
| 2026-06-17 | [Quantum Computing & Artificial Intelligence](https://cloudsecurityalliance.org/artifacts/quantum-computing--artificial-intelligence-harnessing-the-synergy-of-two-emerging-technologies) | Related research | Quantum/AI convergence; not a migration mandate. |
| 2026-06-24 | [Enterprise Cryptographic Readiness After EO 14409](https://cloudsecurityalliance.org/artifacts/enterprise-cryptographic-readiness-after-eo-14409) | Policy analysis | Calls EO 14412 "EO 14409", in its title too. The page returned 404 on December 4, 2026; its text was read through the CSA MCP server. Not used as a source. |
| 2026-08-19 | [Post-Quantum Cryptography Key Management](https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management) | Practical guidance | Key lifecycle, KMS/HSM, interoperability, lock-in and phased transition. Has errors; see the [review](reviews/2026-12-08-pqc-key-management-paper.md). |

### Related artifacts with some PQC content

These are about other subjects. Use them for their specific context, not as PQC migration guidance.

| Released | Publication | PQC relevance |
|---|---|---|
| 2022-02-06 | [Blockchains in the Quantum Era - Chinese Translation](https://cloudsecurityalliance.org/artifacts/blockchains-in-the-quantum-era-chinese-translation) | Chinese translation of the 2021 paper; not a separate work |
| 2025-12-03 | [Data Security within AI Environments](https://cloudsecurityalliance.org/artifacts/data-security-within-ai-environments) | Covers quantum computing as a future AI data security risk |
| 2025-12-10 | [Key Responsibility Models Infographic](https://cloudsecurityalliance.org/artifacts/key-responsibility-models) | Mentions planning for PQC |
| 2026-02-03 | [Stealth Mode SDP for Zero Trust Network Infrastructure](https://cloudsecurityalliance.org/artifacts/stealth-mode-sdp-for-zero-trust-network-infrastructure) | Notes that ECC and RSA are vulnerable and describes a modular protocol design |
| 2026-07-15 | [Multi-Cloud KMS Recommendations](https://cloudsecurityalliance.org/artifacts/multi-cloud-kms) | Multi-cloud KMS; discusses quantum exposure of RSA and Diffie-Hellman |
| 2026-09-28 | [Fully Homomorphic Encryption (FHE) vs. Other PETs](https://cloudsecurityalliance.org/artifacts/comparing-fhe-and-other-pets) | Compares quantum resistance of privacy-enhancing technologies |
| 2026-11-09 | [Confidential Computing: Simplifying Trust](https://cloudsecurityalliance.org/artifacts/confidential-computing-simplifying-trust-in-the-modern-enterprise) | Has a section on post-quantum considerations |

[Key Management in Cloud Services](https://cloudsecurityalliance.org/artifacts/key-management-in-cloud-services) also covers post-quantum transition and crypto-agility; no release date was found on its page.

## Current work under peer review

The following official artifact pages identify open peer review until January 1, 2027, as checked December 3, 2026. Treat as evolving drafts, not completed publications or authoritative new requirements.

- [Practitioner's Guide to PQC (v2)](https://cloudsecurityalliance.org/artifacts/practitioner-s-guide-to-pqc-v2)
- [PQC Reference Architecture](https://cloudsecurityalliance.org/artifacts/pqc-reference-architecture)

## CSA Labs rapid research

Separate from the dated working-group publications above. These are AI-assisted research leads for current intelligence and primary-source verification, not interchangeable with reviewed working-group guidance. The list covers the notes found that are mainly about PQC, quantum risk or cryptographic trust. Labs daily briefings that only summarize these topics are not listed individually.

- 2026-03-15 — [Q-Day Clock: Enterprise Post-Quantum Migration Imperative](https://labs.cloudsecurityalliance.org/research/strategic-post-quantum-cryptography-migration-enterprise-roa/).
- 2026-04-23 — [Kyber Ransomware: Post-Quantum Encryption as an Attack Weapon](https://labs.cloudsecurityalliance.org/research/csa-research-note-kyber-ransomware-post-quantum-encryption-2/). Criminal use of PQC; overlaps the April 24 note.
- 2026-04-24 — [Kyber Ransomware: First Criminal Use of Post-Quantum Encryption](https://labs.cloudsecurityalliance.org/research/csa-research-note-kyber-ransomware-postquantum-encryption-20/). Overlaps the April 23 note.
- 2026-05-18 — [Harvest Now, Decrypt Later: Quantum Risk to AI Infrastructure](https://labs.cloudsecurityalliance.org/research/ai-infrastructure-post-quantum-harvest-now-decrypt-later-v1/).
- 2026-05-31 — [Harvest Now, Decrypt Later: Enterprise PQC Migration Gap](https://labs.cloudsecurityalliance.org/research/csa-research-note-pqc-harvest-now-decrypt-later-enterprise-2/).
- 2026-06-22 — [The Quantum Executive Orders of June 2026](https://labs.cloudsecurityalliance.org/research/quantum-executive-orders-2026-cybersecurity-recommendations/). Uses the wrong order number; see the note below.
- 2026-06-24 — [EO 14409: Federal PQC Mandate and the Contractor Cascade](https://labs.cloudsecurityalliance.org/research/csa-research-note-eo14409-pqc-migration-2030-20260624-csa-st/). Uses the wrong order number; see the note below.
- 2026-07-10 — [Post-Quantum Cryptography: From Guidance to Mandate](https://labs.cloudsecurityalliance.org/research/csa-research-note-pqc-compliance-mandate-convergence-2026071/). Verify each jurisdiction's actual legal scope rather than adopting the headline.
- 2026-10-20 — [AI Cryptanalysis and the Cryptographic Assumption Horizon](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-cryptanalysis-assumption-horizon-202610/). Uses the wrong order number; see the note below.
- 2026-10-30 — [Breaking Trust Without Breaking Math](https://labs.cloudsecurityalliance.org/research/csa-slack-20261030-223713-01-csa-styled/). Trust failures that don't depend on breaking algorithms.
- 2026-10-30 — [NIST IR 8547 Final: Post-Quantum Deadlines Become Vendor Requirements](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/). Confirm status and dates against NIST.
- 2026-12-01 — [Structured-Lattice Monoculture: AI-Found Quantum Attacks and PQC Migration](https://labs.cloudsecurityalliance.org/research/csa-research-note-structured-lattice-monoculture-pqc-2026120/).
- 2026-12-02 — [Eroding Lattice Confidence: The Case for Crypto-Agility](https://labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/).
- 2026-12-03 — [Urgency From Undisclosed Findings: The NSA’s Immediate-PQC Advisory](https://labs.cloudsecurityalliance.org/research/csa-research-note-nsa-immediate-pqc-directive-private-disclo/).

**Executive order number.** The June 22, 2026 order "Securing the Nation Against Advanced Cryptographic Attacks" is [EO 14412, 91 FR 38483](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks). Three of the notes above call it EO 14409. So does *Enterprise Cryptographic Readiness After EO 14409*, in CSA's main library. The *EO 14409* note is in the library too, and both have the wrong number in their titles. Cite the Federal Register number.

## Blog posts

CSA's blog carries working-group, staff, guest and vendor writing. Publication there does not make a post reviewed CSA guidance. Older posts are historical: check algorithm names, standards status and dates before reuse.

### Working group, CSA staff and posts on CSA research

| Published | Post | Voice |
|---|---|---|
| 2015-08-11 | [What is Quantum Key Distribution?](https://cloudsecurityalliance.org/blog/2015/08/11/what-is-quantum-key-distribution-2) | CSA staff |
| 2017-01-25 | [CSA releases Quantum-Safe Security Glossary](https://cloudsecurityalliance.org/blog/2017/01/25/csa-releases-quantum-safe-security-glossary) | CSA |
| 2017-03-13 | [Preparing for the Quantum Future: Setting Global Security Standards to Make Us Quantum-Safe](https://cloudsecurityalliance.org/blog/2017/03/13/preparing-quantum-future-setting-global-security-standards-make-us-quantum-safe) | CSA staff, for the working group |
| 2017-03-22 | [Odds Are in Quantum Encryption’s Favor](https://cloudsecurityalliance.org/blog/2017/03/22/odds-quantum-encryptions-favor) | Working group co-chair (QuintessenceLabs) |
| 2018-05-23 | [What If the Cryptography Underlying the Internet Fell Apart?](https://cloudsecurityalliance.org/blog/2018/05/23/what-if-the-cryptography-underlying-the-internet-fell-apart) | Envieta author; published with *The State of Post-Quantum Cryptography* |
| 2019-05-23 | [What Will Happen If Encryption Used to Protect Data in Corporations Can Be Broken?](https://cloudsecurityalliance.org/blog/2019/05/23/what-will-happen-if-encryption-used-to-protect-data-in-corporations-can-be-broken) | Chevron author; published with *Preparing Enterprises…* |
| 2019-06-17 | [Will Hybrid Cryptography Protect Us from the Quantum Threat?](https://cloudsecurityalliance.org/blog/2019/06/17/hybrid-cryptography-quantum-threat) | BlackHorse Solutions author, on the working group's hybrid paper |
| 2019-08-01 | [Quantum Technology Captures Headlines in the Wall Street Journal](https://cloudsecurityalliance.org/blog/2019/08/01/quantum-technology-captures-headlines-in-the-wall-street-journal) | Working group |
| 2019-11-06 | [Google’s Potential Claim to the Throne of Quantum Supremacy: What Does it Mean for Cybersecurity?](https://cloudsecurityalliance.org/blog/2019/11/06/google-claim-to-quantum-supremacy-what-does-it-mean-for-cybersecurity) | Seven named authors; affiliations not checked |
| 2021-02-09 | [Can Blockchains Survive the Quantum Computer?](https://cloudsecurityalliance.org/blog/2021/02/09/can-blockchains-survive-the-quantum-computer) | No byline found |
| 2021-02-25 | [Building Confidence in Quantum-Resistant Algorithms: How much analysis is needed?](https://cloudsecurityalliance.org/blog/2021/02/25/building-confidence-in-quantum-resistant-algorithms-how-much-analysis-is-needed) | Working group lead author |
| 2022-04-02 | [What is Quantum Computing? Why Should I Be Concerned?](https://cloudsecurityalliance.org/blog/2022/04/02/what-is-quantum-computing-why-should-i-be-concerned) | Working group |
| 2023-04-03 | [Is PQC Broken Already? Implications of the Successful Break of a NIST Finalist](https://cloudsecurityalliance.org/blog/2023/04/03/is-pqc-broken-already-implications-of-the-successful-break-of-a-nist-finalist) | Working group |
| 2023-07-21 | [The Commercial Integration of Quantum Technology](https://cloudsecurityalliance.org/blog/2023/07/21/the-commercial-integration-of-quantum-technology) | Working group |
| 2023-09-20 | [Standards for Quantum-Safe Security and the Financial Industry](https://cloudsecurityalliance.org/blog/2023/09/20/standards-for-quantum-safe-security-and-the-financial-industry) | Working group member (Qrypt) |
| 2024-05-17 | [Apple's New iMessage, Signal, and Post-Quantum Cryptography](https://cloudsecurityalliance.org/blog/2024/05/17/apple-s-new-imessage-signal-and-post-quantum-cryptography) | Working group member (Qrypt) |
| 2024-08-15 | [NIST FIPS 203, 204, and 205 Finalized: An Important Step Towards a Quantum-Safe Future](https://cloudsecurityalliance.org/blog/2024/08/15/nist-fips-203-204-and-205-finalized-an-important-step-towards-a-quantum-safe-future) | Working group co-chair |
| 2024-10-25 | [How CSA Research Uses the Cloud Controls Matrix to Address Diverse Security Challenges](https://cloudsecurityalliance.org/blog/2024/10/25/how-csa-research-uses-the-cloud-controls-matrix-to-address-diverse-security-challenges) | No byline found; partly about the quantum-safe CCM mapping |
| 2025-01-20 | [Quantum Artificial Intelligence: Exploring the Relationship Between AI and Quantum Computing](https://cloudsecurityalliance.org/blog/2025/01/20/quantum-artificial-intelligence-exploring-the-relationship-between-ai-and-quantum-computing) | No byline found; CSA event session write-up on quantum and AI |
| 2025-03-20 | [NISTIR 8547: From PQC Standards to Real-World Implementations](https://cloudsecurityalliance.org/blog/2025/03/20/nistir-8547-from-pqc-standards-to-real-world-implementations) | Working group |
| 2025-10-10 | [Quantum Heist? Not So Fast — How Financial Institutions Can Fight Back](https://cloudsecurityalliance.org/blog/2025/10/10/quantum-heist-not-so-fast-how-financial-institutions-can-fight-back) | Working group co-chair; SEC PQFIF and financial services |
| 2025-11-17 | [Prepare for Q-Day with Hybrid Mode Key Exchange](https://cloudsecurityalliance.org/blog/2025/11/17/prepare-for-q-day-with-hybrid-mode-key-exchange) | No byline found; drawn from the 2025 practitioner guide |
| 2026-07-10 | [Quantum Computing & AI: When AI Starts Writing Quantum Code](https://cloudsecurityalliance.org/blog/2026/07/10/quantum-computing-ai-when-ai-starts-writing-quantum-code) | No byline found; quantum and AI, related background |
| 2026-09-28 | [Post-Quantum Key Management Starts at the Root](https://cloudsecurityalliance.org/blog/2026/09/28/post-quantum-key-management-starts-at-the-root) | No byline found; PQC key management |
| 2026-11-20 | [PQC for Defense Contractors Supporting the USA and Canadian Governments](https://cloudsecurityalliance.org/blog/2026/11/20/pqc-for-defense-contractors-supporting-the-usa-and-canadian-governments) | Working group member, with the co-chair contributing |

The May 28, 2015 working group announcement is linked at the top of this page.

### Guest and vendor posts

Attribute these to the author's organization, and expect a commercial perspective.

| Published | Post | Source |
|---|---|---|
| 2016-02-25 | [Quantum Technologies and Real World Information Security Challenges](https://cloudsecurityalliance.org/blog/2016/02/25/quantum-technologies-and-real-world-information-security-challenges) | ID Quantique |
| 2018-04-19 | [Imagine a Day Without Safe Cryptography](https://cloudsecurityalliance.org/blog/2018/04/19/imagine-day-without-safe-cryptography) | University of Oxford visiting fellow; on *A Day Without Safe Cryptography* |
| 2020-09-19 | [Quantum Bitcoin](https://cloudsecurityalliance.org/blog/2020/09/19/quantum-bitcoin) | CSA blockchain group advisor (Atea); quantum money, background |
| 2020-09-27 | [The Quantum Threat to Cyber Security — How to Prepare for Risk Mitigation](https://cloudsecurityalliance.org/blog/2020/09/27/the-quantum-threat-to-cyber-security-how-to-prepare-for-risk-mitigation) | Deloitte |
| 2022-09-19 | [NIST Post-Quantum Competition: And the Round 3 Finalists Are…](https://cloudsecurityalliance.org/blog/2022/09/19/nist-post-quantum-competition-and-the-round-3-finalists-are) | Entrust; historical NIST candidates |
| 2022-11-15 | [From Dynamite to Quantum Entanglement](https://cloudsecurityalliance.org/blog/2022/11/15/from-dynamite-to-quantum-entanglement) | Entrust |
| 2022-12-21 | [How Y2Q and the Quantum Threat Differs from Y2K](https://cloudsecurityalliance.org/blog/2022/12/21/how-y2q-and-the-quantum-threat-differs-from-y2k) | Entrust |
| 2023-07-20 | [Preparing for the Quantum-Resistant Cryptography Transition: Identifying Your Organization's Digital Footprint When Crypto is in Everything](https://cloudsecurityalliance.org/blog/2023/07/20/preparing-for-the-quantum-resistant-cryptography-transition-identifying-your-organization-s-digital-footprint-when-crypto-is-in-everything) | DigiCert |
| 2024-01-29 | [The Positive and the Negative Impacts of Quantum Computers on the Finance Sector](https://cloudsecurityalliance.org/blog/2024/01/29/the-positive-and-the-negative-impacts-of-quantum-computers-on-the-finance-sector) | DigiCert |
| 2024-02-12 | [Getting a Handle on Your Crypto Assets to Prepare for PQC](https://cloudsecurityalliance.org/blog/2024/02/12/getting-a-handle-on-your-crypto-assets-to-prepare-for-pqc) | DigiCert |
| 2024-02-14 | [Preparing for the Era of Post-Quantum Cryptography](https://cloudsecurityalliance.org/blog/2024/02/14/preparing-for-the-era-of-post-quantum-cryptography) | HCLTech |
| 2024-05-03 | [Post-Quantum Preparedness](https://cloudsecurityalliance.org/blog/2024/05/03/post-quantum-preparedness) | Ascertia |
| 2024-07-03 | [Quantum Readiness Importance: A Comprehensive Guide](https://cloudsecurityalliance.org/blog/2024/07/03/quantum-readiness-importance-a-comprehensive-guide) | Ascertia |
| 2025-10-07 | [What Does Quantum Computing Mean for MFT?](https://cloudsecurityalliance.org/blog/2025/10/07/what-does-quantum-computing-mean-for-mft) | Axway; managed file transfer |
| 2026-04-06 | [Post-Quantum Cryptographic Migration for Cloud-Native Zero-Trust Architectures: What CSA Members Need to Deploy Now](https://cloudsecurityalliance.org/blog/2026/04/06/post-quantum-cryptographic-migration-for-cloud-native-zero-trust-architectures-what-csa-members-need-to-deploy-now) | HCLTech author |
| 2026-10-05 | [Post Quantum Cryptography is Not an Algorithm Upgrade](https://cloudsecurityalliance.org/blog/2026/10/05/post-quantum-cryptography-is-not-an-algorithm-upgrade) | Thales |
| 2026-10-19 | [PQC is a Stress Test for Enterprise DNS](https://cloudsecurityalliance.org/blog/2026/10/19/pqc-is-a-stress-test-for-enterprise-dns) | CheckRed; DNS |
| 2026-12-02 | [Is Your Digital Identity Ready for the Quantum Era?](https://cloudsecurityalliance.org/blog/2026/12/02/is-your-digital-identity-ready-for-the-quantum-era) | Individual author; affiliation not checked |

The earliest mention of quantum risk found on the blog is in [The Impact of Computing Power on Cryptography](https://cloudsecurityalliance.org/blog/2012/09/21/the-impact-of-computing-power-on-cryptography) (September 21, 2012), which is mainly about cloud supercomputing and tokenization.

## Press releases and announcements

| Published | Announcement | Subject |
|---|---|---|
| 2014-10-24 | [CSA Seeks Input on Open Peer Review: CSA Quantum-Safe Security Working Group Charter](https://cloudsecurityalliance.org/press-releases/2014/10/24/csa-seeks-input-on-open-peer-review-csa-quantum-safe-security-working-group-charter) | Proposed working group charter opened for comment until November 23, 2014 |
| 2015-05-28 | [What is Quantum-Safe Security?](https://cloudsecurityalliance.org/press-releases/2015/05/28/what-is-quantum-safe-security) | Paper release |
| 2015-08-11 | [What is Quantum Key Distribution?](https://cloudsecurityalliance.org/press-releases/2015/08/11/what-is-quantum-key-distribution) | Paper release |
| 2015-10-06 | [What Is Post-Quantum Cryptography?](https://cloudsecurityalliance.org/press-releases/2015/10/06/what-is-post-quantum-cryptography) | Paper release |
| 2016-06-27 | [Cloud Security Alliance Issues New Paper on Understanding Quantum Random Number Generators](https://cloudsecurityalliance.org/press-releases/2016/06/27/cloud-security-alliance-issues-new-paper-on-understanding-quantum-random-number-generators) | Paper release |
| 2016-07-07 | [NEW! Quantum Safe Security Awareness Survey](https://cloudsecurityalliance.org/press-releases/2016/07/07/new-quantum-safe-security-awareness-survey) | Survey call |
| 2016-08-31 | [Cloud Security Alliance To Highlight Quantum-Safe Security, Containerization, and New Advanced Cloud Security Techniques at Upcoming Privacy.Security.Risk 2016 Conference](https://cloudsecurityalliance.org/press-releases/2016/08/31/cloud-security-alliance-to-highlight-quantum-safe-security-containerization-and-new-advanced-cloud-security-techniques-at-upcoming-privacy-security-risk-2016-conference) | Event with quantum-safe content |
| 2016-09-27 | [Open Peer Review - Applied Quantum-Safe Security: Quantum Resistant Algorithms and Quantum Key Distribution position paper](https://cloudsecurityalliance.org/press-releases/2016/09/27/open-peer-review-applied-quantum-safe-security-quantum-resistant-algorithms-and-quantum-key-distribution-position-paper) | Peer review call |
| 2016-09-27 | [Open Peer Review - Quantum-Safe Security Glossary](https://cloudsecurityalliance.org/press-releases/2016/09/27/open-peer-review-quantum-safe-security-glossary) | Peer review call |
| 2018-01-26 | [Cloud Security Alliance Releases Quantum-Safe Security Awareness Survey Report](https://cloudsecurityalliance.org/press-releases/2018/01/26/cloud-security-alliance-releases-quantum-safe-security-awareness-survey-report) | Survey results |
| 2018-04-19 | [Cloud Security Alliance's Newest Research Report Examines a Day Without Safe Cryptography](https://cloudsecurityalliance.org/press-releases/2018/04/19/report-examines-a-day-without-safe-cryptography) | Paper release |
| 2018-05-23 | [Cloud Security Alliance Releases The State of Post-Quantum Cryptography](https://cloudsecurityalliance.org/press-releases/2018/05/23/cloud-security-alliance-releases-the-state-of-post-quantum-cryptography) | Paper release |
| 2021-10-19 | [Latest Document From Cloud Security Alliance Outlines Tasks Every Organization Should Be Performing Now to Prepare for Post-Quantum World](https://cloudsecurityalliance.org/press-releases/2021/10/19/latest-document-from-cloud-security-alliance-outlines-tasks-every-organization-should-be-performing-now-to-prepare-for-post-quantum-world) | Paper release |
| 2022-02-03 | [New Cloud Security Alliance Survey Finds Uneven Adoption of Emerging Technologies](https://cloudsecurityalliance.org/press-releases/2022/02/03/new-cloud-security-alliance-survey-finds-uneven-adoption-of-emerging-technologies) | Emerging technology survey, including quantum-safe adoption |
| 2022-03-09 | [Cloud Security Alliance Sets Countdown Clock to Quantum](https://cloudsecurityalliance.org/press-releases/2022/03/09/cloud-security-alliance-sets-countdown-clock-to-quantum) | Y2Q countdown clock, set to April 14, 2030 |

The December 4, 2026 release is listed under the joint statement above. The [2018 call for a working group co-chair](https://cloudsecurityalliance.org/articles/co-chair-needed-quantum-safe-security-working-group) is a related notice.

## Statements by CSA's CEO

Public statements by CSA's co-founder and CEO that were found and checked on CSA pages. Only the first is about post-quantum security.

- **March 9, 2022**, [Y2Q countdown clock release](https://cloudsecurityalliance.org/press-releases/2022/03/09/cloud-security-alliance-sets-countdown-clock-to-quantum): says data with long-term value that is protected by traditional cryptography is already at risk, that solutions exist, and that the time to prepare is now.
- **January 13, 2017**, [CSA Summit release](https://cloudsecurityalliance.org/press-releases/2017/01/13/securing-the-converged-cloud-takes-center-stage-at-the-cloud-security-alliances-annual-csa-summit-at-rsa-conference-2017): names quantum computing, with the Internet of Things and containers, among trends that extend the cloud and create new attack vectors.
- **April 21, 2017**, [Self-Driving Information Security](https://cloudsecurityalliance.org/blog/2017/04/21/self-driving-information-security), about computing power: says quantum computing may be years away, but that government and industry are pursuing much faster computation.
- **November 16, 2020**, [Circle announcement](https://cloudsecurityalliance.org/blog/2020/11/16/circle-the-most-vital-cybersecurity-community): a passing mention of quantum, with 5G and AI, as technology that will challenge cybersecurity.

The December 4, 2026 joint statement, commentary and release do not quote the CEO. Do not attribute them to the CEO. The April 14, 2030 date is CSA's 2022 planning estimate, not a prediction to restate as fact.

## Webinars, podcast and newsletter

Titles and dates are from the hosting pages. The recordings were not reviewed.

- 2020-11-04 — [Get Quantum Safe](https://www.brighttalk.com/webcast/10415/442756) (CSA BrightTALK channel).
- 2020-12-02 — [Quantum Computers and Cryptography](https://www.brighttalk.com/webcast/10415/457949) (CSA BrightTALK channel).
- 2021-10-01 — [Identifying & Securing Against Crypto Asset Risks](https://www.brighttalk.com/webcast/10415/507816) (CSA BrightTALK channel).
- 2021-10-20 — [Practical Preparations for the Post-Quantum World](https://www.brighttalk.com/webcast/10415/511358) (CSA BrightTALK channel).
- 2021-12-09 — [Cybersecurity in the Quantum Era](https://www.brighttalk.com/webcast/10415/521202) (CSA BrightTALK channel).
- 2021-12-20 — [Cybersecurity in the Quantum Era](https://www.brighttalk.com/webcast/10415/521786) (CSA BrightTALK channel).
- 2022-04-20 — [Cybersecurity in the Quantum Era](https://www.brighttalk.com/webcast/10415/528792) (CSA BrightTALK channel).
- 2023-03-01 — [SilverLining Episode 58: Quantum computing security challenges](https://silverlining-il.castos.com/episodes/silverlining-episode-58-quantum-computing-security-challenges-csa-qss-working-group), a podcast interview with the working group's leaders.
- *Crypto News*, a monthly newsletter issued under the CSA name with working group editorials. Issues dated October 2021 to October 2025 were found on a [university site](https://iiitl.ac.in/?s=crypto+news), not on CSA's. It collects outside news and says the working group takes no position on the articles. The [2023 working group charter](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-working-group-charter-2023) (p6) says it is published monthly on the working group's LinkedIn page, which was not checked. No archive was found on CSA's site.

## How this inventory was built, and its gaps

Searched December 4, 2026: the CSA MCP server's publications, blogs and press releases; CSA's quantum-safe blog category and publication pages; the CSA Labs site; CSA's BrightTALK channel; and general web search. CSA pages listed here were opened. Being listed means found, not reviewed: full-text review is separate work.

Known gaps:

- Four items appear in the CSA MCP server but their artifact pages returned 404: *Post-Quantum Cryptography: From Guidance to Mandate* and *EO 14409: Federal PQC Mandate and the Contractor Cascade* (both available on Labs, above), plus *Enterprise Cryptographic Readiness After EO 14409* and *Post-Quantum Readiness for AI Model Infrastructure*. The text of all four was read through the CSA MCP server.
- LinkedIn and other social media, CSA Circle discussions, chapter sites, event recordings and most translations were not searched systematically.
- Posts and releases that only mention quantum computing in passing were left out, as were event announcements with a single quantum session.

See [source consumption guidance](sources.md) for further leads and verification practices.

## How to use the history

Start with current guidance for actual decisions: current applicable standards, the CCM mapping and recent CSA guidance, checking technical claims against primary sources. Use older material to understand the research lineage, not as a current algorithm approval list. Recheck standards, technical applicability, vendor capabilities and legal requirements; old forecasts and candidate-algorithm discussions are not present-day facts. Cite actual publications and respect original rights. No paper bodies are copied here.

Maintain the index against the [Quantum-Safe Security Working Group](https://cloudsecurityalliance.org/research/working-groups/quantum-safe-security), official publications catalog and other CSA groups. Record date, original title, canonical URL, status, scope and relevant use; distinguish translations, revisions and related background material. Record who is speaking: working group, CSA staff, guest, vendor or Labs.
