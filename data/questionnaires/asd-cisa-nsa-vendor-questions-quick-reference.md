# Post-quantum questions to ask your vendors: quick-reference list

> **What this file is.** A Markdown transcription of the two-page quick-reference list that accompanies [the full publication](asd-cisa-nsa-vendor-questions.md), by ASD’s ACSC in partnership with CISA and NSA. It is not an official version, and the publishers have not reviewed or endorsed it. Where it differs from the publisher’s PDF, the PDF governs.
>
> **Source.** [PDF, November 2026](https://www.cyber.gov.au/sites/default/files/2026-11/Post-quantum%20questions%20to%20ask%20your%20vendor%20-%20Quick%20reference%20list%20%28November-2026%29.pdf), linked from the [publication page](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors). Retrieved December 14, 2026. SHA-256 of the PDF: `03a354d912489f2b0a54107011bc874163a64e53b3b2de61ca379a42249042aa` (2 pages).
>
> **License.** © Commonwealth of Australia 2026. Licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/), the terms stated in the full publication and on cyber.gov.au; the quick-reference PDF itself carries no copyright notice. The Coat of Arms is excluded from the license and is not reproduced here.
>
> **Changes from the PDF.** Converted to Markdown; two-column layout flattened, phase names made headings, page furniture omitted. No wording changed.

This quick-reference list supports the full publication, developed by the Australian Signals Directorate’s Australian Cyber Security Centre (ASD’s ACSC) in partnership with the United States’ Cybersecurity and Infrastructure Security Agency (CISA) and National Security Agency (NSA).

Use these questions to assess vendor readiness for post-quantum cryptography (PQC) across the key phases of a PQC transition, aligned to ASD’s ACSC’s LATICE framework.

Organisations do not need to ask every question of every vendor. Instead, apply the questions based on the vendor’s risk level, data sensitivity and longevity, and the organisation’s current stage of PQC transition.

## Locate

- Do you maintain a current inventory of cryptographic dependencies, such as cryptographic bills of materials or equivalent artefacts?
- Where is cryptography implemented?
- Is any cryptography hardcoded, fixed or hardware bound?
- Do third-party dependencies introduce cryptography?
- How is cryptography updated?
- Do your products rely on hardware roots of trust?
- How is firmware authenticity verified?
- Can the firmware and boot processes be updated to support PQC signature schemes?

## Assess

- Which customer data flows rely on traditional asymmetric cryptography?
- What assumptions does your product or service make about the lifespan of the data it processes or stores, and how can customers configure or manage those lifespans?
- Do you have a documented, product- or service-specific assessment of CRQC risks?
- Do you distinguish between signing, encryption and authentication risks?
- Can customers choose stronger cryptographic settings today?
- What authentication mechanisms rely on traditional asymmetric cryptography?

## Triage

- Which products or services will be PQC-ready early enough to support customer rollout before the end of 2030?
- Which components require hardware replacement or re-architecture?
- Do you support post-quantum/traditional (PQ/T) hybrid modes as a temporary transition mechanism, and how and when will you transition to PQC-only?
- How do you consider customer risk when prioritising PQC transition activities?
- What internal governance arrangements oversee your PQC transitions?

## Implement

- Which PQC algorithms will you support, and when will support be generally available to customers?
- Is your PQC implementation production ready and available for customer use?
- How do you validate and maintain cryptographic libraries?
- How will key management, certificate sizes and lifecycle processes change under PQC?
- How do customers enable PQC in your product or service?
- Is PQC included in base licensing?

## Communicate and educate

- How are customers notified of cryptographic changes?
- Do you provide customer-ready transition guides for PQC?
- How will traditional cryptography be deprecated, including any temporary use of PQ/T hybrid approaches?
- Are your support and engineering teams trained to support PQC?
- Does your roadmap align with relevant guidance and support PQC transition by the end of 2030?
- Do you contribute to or track relevant PQC standards bodies, and how does this influence your roadmap?
