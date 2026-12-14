# Published post-quantum questionnaires

**What organizations are being asked to answer, and to ask.** This directory collects published question sets about post-quantum readiness: questions to put to vendors, readiness self-assessments, and questions for boards to ask management. Collected December 14, 2026 ([#106](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/106)). It is a research collection, not CSA policy or endorsement, and not a complete survey.

The full text is here only where the publisher's license allows it. Everything else is a link and a short summary in our own words. Each transcription says what it is copied from, under what license, and what was changed.

## Full text in this repository

| File | What it is | Publisher | Version | Who asks whom | License |
|---|---|---|---|---|---|
| [asd-cisa-nsa-vendor-questions.md](asd-cisa-nsa-vendor-questions.md) | *Post-quantum questions to ask your vendors*: 31 questions in five phases (locate, assess, triage, implement, communicate and educate), each with why it matters and what a good answer looks like, plus seven common concerns in vendor responses | Australian Signals Directorate's Australian Cyber Security Centre (ASD's ACSC), with the US CISA and NSA | First published July 2026; updated November 2026 | A customer (procurement, vendor management, security) asks a vendor, at purchase, renewal or ongoing assurance | CC BY 4.0, © Commonwealth of Australia 2026 |
| [asd-cisa-nsa-vendor-questions-quick-reference.md](asd-cisa-nsa-vendor-questions-quick-reference.md) | The two-page quick-reference list of the same 31 questions | As above | November 2026 | As above | As above |
| [singapore-quantum-readiness-index.md](singapore-quantum-readiness-index.md) | *Quantum Readiness Index* (QRI): five domains, ten objectives (one "no-regrets" objective per domain), four levels (L0–L3) with descriptors, and recommendations for moving up each level. The questions themselves are in the online form, not the publication | Cyber Security Agency of Singapore | Version 1.1, November 20, 2026 | An organization assesses itself; aimed at CIOs, CISOs, CROs and other senior leaders | CC BY 4.0 |

The Cyber Security Agency of Singapore is not related to the Cloud Security Alliance, which hosts this repository.

## Referenced, not copied

| Resource | What it offers | Why it is not copied |
|---|---|---|
| [NACD quantum computing discussion guide](https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/2026-cyber-risk-oversight/cyber-risk-handbook-toolkit-2026/quantum-computing-discussion-guide/), part of the NACD-ISA *Director's Handbook on Cyber-Risk Oversight* toolkit (April 16, 2026) | An overview of quantum impacts and suggested questions for directors: about the board's own understanding of quantum computing, and for directors to ask management | Copyrighted by its publishers; no reuse license found |
| [Singapore QRI online self-assessment](https://go.gov.sg/qri) | The questions behind the QRI levels; results and recommendations are emailed as a PDF report | Interactive form; the questions are not published as a document |
| [*Quantum-Readiness: Migration to Post-Quantum Cryptography*](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography) (CISA, NSA and NIST, August 2023) | An earlier factsheet, not a questionnaire. It tells organizations to ask vendors for lists of the cryptography embedded in their products, to discuss vendors' PQC roadmaps, and to plan contract changes so that new products arrive with PQC and older ones are upgraded | Not a question set; linked as background |
| [*Immediate Actions to Push Toward Post-Quantum*](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) (NSA, December 2026) | Six actions in order, not a questionnaire: inventory, move TLS to 1.3, stand up PQC certificate authorities, replace certificates and signing, update software and firmware, contain what cannot be upgraded. Written for national security systems (CNSA 2.0). For products without updates, it points to the vendor questions above | Not a question set; linked as background |
| [NIST NCCoE post-quantum FAQ](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/) | Answers "What should I ask vendors about their product's CRQC readiness?" by pointing to the ASD, CISA and NSA vendor questions *(seen in a search excerpt)* | Points to a source already collected here |

**Not found.** We found no public questionnaire from an insurer or a financial regulator as of December 14, 2026, and no public US federal procurement questionnaire beyond the vendor questions above. Questionnaires and scorecards written by security vendors and consultancies exist; they are not collected, because they are commercial content and often lead to a product.

**Leads not yet reviewed:** [FS-ISAC's PQC resources](https://www.fsisac.com/knowledge/pqc), and a German supervisory notice on quantum risk in financial firms (BaFin Aufsichtsmitteilung 11/2026, December 7, 2026), seen only in a third-party article.

## Two editions of the vendor questions

The same publication is also hosted by NSA as a [separately laid-out PDF](https://media.defense.gov/2026/Nov/04/2004022835/-1/-1/0/POST_QUANTUM_QUESTIONS_TO_ASK_YOUR_VENDORS.PDF) (19 pages; SHA-256 `f055137e821455af7cd18af62065e9633ebe5df3b86b584438eac9f22a6e400c`). It asks the same 31 questions in the same phases. The transcription here follows the ASD edition. The NSA edition differs in editing, not substance:

- three questions are worded differently: "temporary transition mechanism" instead of "temporary PQC transition mechanism"; "Do you provide customer-ready transition guides for PQC?" instead of "Do you provide customers with PQC transition guides?"; and "relevant PQC standards bodies" instead of "relevant standards bodies". The quick-reference list uses the NSA wording for all three;
- it numbers the tables (Table 1 to Table 5), often says "transition to PQC" where the ASD edition says "PQC transition", and points to "ASD's ACSC's LATICE framework" by name;
- its copyright notice also excludes "the entity's logo" and "third party content" from the CC BY 4.0 license.

## How these fit the project's work

*This section is the project's proposal, not part of any source.* [#104](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/104) plans three audiences for the skill and plugin: small and medium businesses that rely on providers, enterprise security staff who are not cryptographers, and cryptography specialists. These question sets are candidate inputs; the skill does not use them yet.

- **Small and medium businesses** most need the vendor questions, cut down to the few that matter for each provider. The publication itself says not every question needs to go to every vendor.
- **Enterprise security staff** can use the vendor questions for procurement and renewals, and the QRI's domains and levels to judge where their own program stands and to track progress.
- **Boards and leadership** are the audience of the NACD guide. Its questions are the kind people bring to the skill when they say "my board asked me...".
- The [questions the December 2026 news is prompting](../../docs/questions-from-the-news.md) cover who is asking whom more broadly.

## How the transcriptions were checked

The source PDFs were retrieved on December 14, 2026. The cyber.gov.au site refused scripted downloads, so its PDFs were fetched through a web-retrieval service. The PDFs themselves are not committed, so the logos and coats of arms they contain are not redistributed.

| Transcription | Source PDF | SHA-256 | Pages |
|---|---|---|---|
| [Vendor questions](asd-cisa-nsa-vendor-questions.md) | ASD edition, November 2026 | `abbe95b8d2792871f1c0a1031c1910e2dc3f66053fa8dff7df9dfc3d096fa561` | 21 |
| [Quick-reference list](asd-cisa-nsa-vendor-questions-quick-reference.md) | ASD, November 2026 | `03a354d912489f2b0a54107011bc874163a64e53b3b2de61ca379a42249042aa` | 2 |
| [Quantum Readiness Index](singapore-quantum-readiness-index.md) | Version 1.1, November 2026 | `1e387100fbb9b44035d7c28b036b51ceae4f6481d11e97a80b00aad91aa38c4d` | 35 |

Each transcription was compared word for word with the text extracted from its PDF by `pdftotext` (poppler). The remaining differences are line-break hyphenation, bullet characters, table layout, the page furniture each file says it omits, and the corrections each file lists. To check a copy against a newer download, compare the SHA-256 first: a different hash means the publisher has changed the file, and the transcription may be out of date.

## Licensing

The transcriptions keep their publishers' CC BY 4.0 licenses and attribution; see [third-party notices](../../licenses/THIRD-PARTY-NOTICES.md#cc-by-40-transcriptions-of-published-questionnaires). They are not offered under this repository's own grant, and they do not imply that their publishers endorse this project. The index and summaries in this file are the project's own work.
