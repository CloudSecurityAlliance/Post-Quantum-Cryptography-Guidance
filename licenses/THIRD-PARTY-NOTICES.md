# Third-party material and references

The project uses hyperlinks, attributed source leads and original synthesis. It does not import the full text of external reports or datasets, except the openly licensed questionnaire transcriptions recorded below. Existing CSA publications retain their own terms, as do NIST, national agencies, IETF, CycloneDX, vendor resources and other linked sources. See [sources.md](../docs/sources.md).

No third-party logo or trademark license is implied. If material is later reproduced, record file/path, source URL, rights holder, license/permission, and modification details here. Do not assume public accessibility confers redistribution rights.

The standard CC BY 4.0 and MIT license texts are included as license instruments, not relicensed project content.

## CSA Component Library (linked, not copied)

- **Where:** `pitch/pitch.html`.
- **What:** stylesheets from the [CSA Component Library](https://github.com/CloudSecurityAlliance/CSA-Component-Library/tree/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b), loaded through jsDelivr at a pinned commit, and the CSA logo (`csa-logo-white.svg` and `csa-logo-rgb.svg`) from the same commit. The page uses the library's class names. `pitch/build_pitch.py` writes these links into the generated page. No library code, logos, icons or illustrations are copied into this repository.
- **Rights holder:** Cloud Security Alliance. The library is proprietary and excluded from this repository's CC BY 4.0 and MIT grants. Its [license](https://github.com/CloudSecurityAlliance/CSA-Component-Library/blob/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b/LICENSE) allows use by CSA staff, contractors and volunteers acting for CSA, and by others CSA has authorized in writing, and only for materials for CSA or uses CSA has approved in writing.
- **Fonts:** the page also loads fonts from Adobe Fonts (CSA's font kit) and Google Fonts (Red Hat Text). They stay under their providers' terms; no font files are copied here.
- **Basis:** the HTML deck is CSA's own presentation of this project, for use when presenting for CSA. Anyone presenting for their own organization without CSA's written approval reuses the slide text in `pitch/pitch.md` under CC BY 4.0 with their own branding; see [pitch/README.md](../pitch/README.md).

## Short quotations from CSA papers

- **Where:** `docs/csa-guidance-still-current.md`.
- **What:** phrases and single sentences from CSA papers, quoted to identify and discuss them, each with its paper and page or section cited next to it. No modifications. Text from CSA web pages is paraphrased, not quoted.
- **Rights holder:** Cloud Security Alliance. These quotations are excluded from this repository's CC BY 4.0 grant.
- **Basis:** CSA papers state that portions may be quoted under US fair use with attribution to CSA. No separate written permission is recorded.

## Short quotations elsewhere

- **Where:** `data/evidence/quotes.md` and `data/history/events.md` (supporting words for each record), and short quotations in the documentation, such as `docs/intelligence.md` and `docs/pqc-history.md`, each with its source linked next to it or identified by a record ID (such as S02) that links to its source in `data/history/events.md`.
- **What:** short excerpts (usually one sentence or less) from the cited sources, including government agencies, standards bodies, vendors, researchers and CSA, reproduced so that each claim can be checked against its source. The scripts in those folders check that the words still appear in the source.
- **Source attribution:** each source is named and linked as described above. The project has not verified who holds the rights in each case; rights remain with their holders. These excerpts are excluded from this repository's CC BY 4.0 grant.
- **Basis:** short quotation for verification and commentary, with attribution, relying on applicable quotation and fair-use exceptions. No separate written permission is recorded. If you are a rights holder and object to an excerpt, open an issue and it will be removed or paraphrased.

## CC BY 4.0 transcriptions of published questionnaires

- **Where:** `data/questionnaires/asd-cisa-nsa-vendor-questions.md` and `data/questionnaires/singapore-quantum-readiness-index.md`.
- **What:** Markdown transcriptions of *Post-quantum questions to ask your vendors* (ASD's ACSC with CISA and NSA, November 2026; [PDF](https://www.cyber.gov.au/sites/default/files/2026-11/Post-quantum%20questions%20to%20ask%20your%20vendors%20%28November-2026%29.pdf)), and of selected sections and Annex A of the *Quantum Readiness Index* version 1.1 (Cyber Security Agency of Singapore, November 2026; [PDF](https://isomer-user-content.by.gov.sg/36/09fbc78d-7620-4141-95b6-a11be96c59f7/QRI%202026%20(Version%201.1)%20%E2%80%93%20Updated%20Terms%20of%20Use.pdf)). Each file links its source PDF and gives the PDF's SHA-256.
- **Rights holders and licenses:** © Commonwealth of Australia 2026, licensed under CC BY 4.0, with the Coat of Arms excluded and not reproduced; the Coat of Arms notice is preserved. The *Quantum Readiness Index* is published by the Cyber Security Agency of Singapore under CC BY 4.0. These files keep their publishers' licenses and attribution. Publication on a government website alone was not relied on; each license is stated in the publication itself.
- **Modifications:** converted to Markdown, layout restructured, page furniture omitted, and the QRI trimmed to the sections listed, including dropping its table column of CMMI wording; two slips in the ASD PDF corrected to the publisher's web wording. Each file lists its own changes. The publishers have not reviewed or endorsed the transcriptions or this project.
