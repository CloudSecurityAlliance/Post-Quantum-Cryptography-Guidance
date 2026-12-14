# Published post-quantum questionnaires

**Questions organizations are encouraged to ask, and to answer.** This directory collects published question sets about post-quantum readiness: questions to put to vendors, readiness self-assessments, and suggested questions for boards to ask management. Collected December 14, 2026 ([#106](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/106)). It is a research collection, not CSA policy or endorsement, and not a complete survey.

The full text is here only where the publisher's license allows it. Everything else is a link and a short summary in our own words. Each transcription says what it is copied from, under what license, and what was changed.

## Full text in this repository

| File | What it is | Publisher | Version | Who asks whom | License |
|---|---|---|---|---|---|
| [asd-cisa-nsa-vendor-questions.md](asd-cisa-nsa-vendor-questions.md) | *Post-quantum questions to ask your vendors*: 31 questions in five phases (locate, assess, triage, implement, communicate and educate), each with why it matters and what a good answer looks like, plus seven common concerns in vendor responses | Australian Signals Directorate's Australian Cyber Security Centre (ASD's ACSC), with the US CISA and NSA | First published July 2026; updated November 2026 | A customer (procurement, vendor management, security) asks a vendor, at purchase, renewal or ongoing assurance | CC BY 4.0, © Commonwealth of Australia 2026 |
| [singapore-quantum-readiness-index.md](singapore-quantum-readiness-index.md) | *Quantum Readiness Index* (QRI): five domains, ten objectives (one "no-regrets" objective per domain), four levels (L0–L3) with descriptors, and recommendations for moving up each level. The questions themselves are in the online form; the version 1.1 publication does not print them. Transcribed: selected sections and all of Annex A | Cyber Security Agency of Singapore | Version 1.1, November 20, 2026 | An organization assesses itself; aimed at CIOs, CISOs, CROs and other senior leaders | CC BY 4.0 |

The Cyber Security Agency of Singapore is not related to the Cloud Security Alliance, which hosts this repository.

## Referenced, not copied

| Resource | What it offers | Why it is not copied |
|---|---|---|
| [Quick-reference list](https://www.cyber.gov.au/sites/default/files/2026-11/Post-quantum%20questions%20to%20ask%20your%20vendor%20-%20Quick%20reference%20list%20%28November-2026%29.pdf) for the vendor questions (ASD, CISA and NSA, November 2026; 2 pages) | The same 31 questions in shorter wording, without the explanations. It says organizations need not ask every question of every vendor, but should choose by the vendor's risk level, data sensitivity and longevity, and their own stage of transition | The PDF carries no license statement of its own. The site's general terms appear to cover it, but we could not load them in full, so it is linked rather than copied. Every question is in the full guide transcribed above |
| [NACD quantum computing discussion guide](https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/2026-cyber-risk-oversight/cyber-risk-handbook-toolkit-2026/quantum-computing-discussion-guide/), part of the NACD-ISA *Director's Handbook on Cyber-Risk Oversight* toolkit (April 16, 2026) | An overview of quantum impacts, with suggested questions for directors: about the board's own understanding of quantum computing, and for directors to discuss with management | Copyrighted by its publishers; no reuse license found |
| [Singapore QRI online self-assessment](https://go.gov.sg/qri) | The questions behind the QRI levels; results and recommendations are emailed as a PDF report | Interactive form; the questions are not published as a document |
| [*Quantum-Readiness: Migration to Post-Quantum Cryptography*](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography) (CISA, NSA and NIST, August 2023) | An earlier factsheet, not a questionnaire. It tells organizations to ask vendors for lists of the cryptography embedded in their products, to discuss vendors' PQC roadmaps, and to plan contract changes so that new products arrive with PQC and older ones are upgraded | Not a question set; linked as background |
| [*Immediate Actions to Push Toward Post-Quantum*](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) (NSA, December 2026) | Six actions, not a questionnaire, ordered to put quick wins with the broadest reach first: inventory where cryptography is used; move TLS services to TLS 1.3 where possible; stand up PQC certificate authorities and roots of trust; replace or reconfigure certificates, PKI and code signing; update software and firmware to enable PQC; triage systems that cannot be upgraded and detect weak cryptography still in use. It names CNSA 2.0 as the guidance specific to national security systems. For products with no available updates, it cites the vendor questions above | Not a question set; linked as background |
| [NIST NCCoE post-quantum FAQ](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/) | Answers "What should I ask vendors about their product's CRQC readiness?" by pointing to the ASD, CISA and NSA vendor questions *(seen in a search excerpt)* | Points to a source already collected here |

**Not found.** In web searches up to December 14, 2026, we found no public questionnaire from an insurer or a financial regulator. Questionnaires and scorecards written by security vendors and consultancies exist; they are not collected, because they are commercial content and often lead to a product.

**Leads not yet reviewed:** [FS-ISAC's PQC resources](https://www.fsisac.com/knowledge/pqc), and a German supervisory notice on quantum risk in financial firms (BaFin Aufsichtsmitteilung 11/2026, December 7, 2026), seen only in a third-party article.

## Two editions of the vendor questions

The same publication is also hosted by NSA as a [separately laid-out PDF](https://media.defense.gov/2026/Nov/04/2004022835/-1/-1/0/POST_QUANTUM_QUESTIONS_TO_ASK_YOUR_VENDORS.PDF) (19 pages; SHA-256 `f055137e821455af7cd18af62065e9633ebe5df3b86b584438eac9f22a6e400c`). It covers the same 31 questions under the same phases. The transcription here follows the ASD edition. The differences we found:

- three questions are worded differently: "temporary transition mechanism" instead of "temporary PQC transition mechanism"; "Do you provide customer-ready transition guides for PQC?" instead of "Do you provide customers with PQC transition guides?"; and "relevant PQC standards bodies" instead of "relevant standards bodies". The quick-reference list uses phrasing close to the NSA edition for these three, but shortens most questions;
- it numbers the tables (Table 1 to Table 5), often says "transition to PQC" where the ASD edition says "PQC transition", and points to "ASD's ACSC's LATICE framework" by name;
- its further-information list differs: for example, it points to ASD's *Guidelines for cryptography* where the ASD edition points to the *Information security manual*;
- its copyright notice also excludes "the entity's logo" and "third party content" from the CC BY 4.0 license.

## How these fit the project's work

*This section is the project's proposal, not part of any source.* [#104](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/104) plans three audiences for the skill and plugin: small and medium businesses that rely on providers, enterprise security staff who are not cryptographers, and cryptography specialists. These question sets are candidate inputs; the skill does not use them yet.

- **Small and medium businesses** most need the vendor questions, cut down to the few that matter for each provider. The publication itself says not every question needs to go to every vendor.
- **Enterprise security staff** can use the vendor questions for procurement and renewals, and the QRI's domains and levels to judge where their own program stands and to track progress.
- **Boards and leadership** are the audience of the NACD guide. Its suggested questions are examples of what may lie behind a request such as "my board asked me about our plan".
- The [questions the December 2026 news is prompting](../../docs/questions-from-the-news.md) cover who is asking whom more broadly.

## How the transcriptions were checked

The source PDFs were retrieved on December 14, 2026. The cyber.gov.au site refused scripted downloads, so its PDFs were fetched through a web-retrieval service. The PDFs themselves are not committed, so the logos and coats of arms they contain are not redistributed.

| Transcription | Source PDF | SHA-256 | Pages |
|---|---|---|---|
| [Vendor questions](asd-cisa-nsa-vendor-questions.md) | ASD edition, November 2026 | `abbe95b8d2792871f1c0a1031c1910e2dc3f66053fa8dff7df9dfc3d096fa561` | 21 |
| [Quantum Readiness Index](singapore-quantum-readiness-index.md) | Version 1.1, November 2026 | `1e387100fbb9b44035d7c28b036b51ceae4f6481d11e97a80b00aad91aa38c4d` | 35 |

Each transcription was compared word for word with the text extracted from its PDF by `pdftotext` (poppler). The remaining differences are line-break hyphenation, bullet characters, table layout, the page furniture and sections each file says it omits, and the corrections each file lists. Link destinations in the vendor questions were checked against the links inside the PDF. To check against a newer download, compare the SHA-256 first. If the hash differs, compare the new copy with the recorded edition before relying on the transcription.

## Licensing

The transcriptions keep their publishers' CC BY 4.0 licenses and attribution; see [third-party notices](../../licenses/THIRD-PARTY-NOTICES.md#cc-by-40-transcriptions-of-published-questionnaires). They are not offered under this repository's own grant, and they do not imply that their publishers endorse this project. The index and summaries in this file are the project's own work.
