# Sources and consumption notes — reference guide

Reference rather than replicate. These are research leads carried over from the checkpoint; verify titles, dates, authorship, scope, accessibility and current applicability before public release. Do not attribute automated Labs notes to individual executives or treat them as approved policy. Existing reports retain their own licenses. Register reusable sources in SecID where appropriate; no IDs are invented here.

## Existing CSA research

See the [dated CSA PQC and quantum-safe publication history](csa-pqc-publications.md) for 23 identified artifact records (2015–2026), peer-review drafts, the December 4, 2026 joint statement, related artifacts, blogs, announcements, CEO statements, webinars and Labs research. The records establish a long-running program; use current publications and verify older material's applicability. The following table is a selected consumption guide, not the full bibliography.

| Resource | How to use it |
|---|---|
| [December 4, 2026 joint statement](https://cloudsecurityalliance.org/accelerating-pqc) | Two practical first steps for organizations and providers; keep its qualifications about the threat. Attribute [expert commentary](https://cloudsecurityalliance.org/accelerating-pqc-expert) to each speaker. |
| [PQC Key Management](https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management) | Review key lifecycle, KMS, HSM and cross-cloud dependencies. |
| [Structured-Lattice Monoculture](https://labs.cloudsecurityalliance.org/research/csa-research-note-structured-lattice-monoculture-pqc-2026120/) | Verify research scope and recommendations for diversity. |
| [Eroding Lattice Confidence](https://labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/) | Agility and algorithm replaceability; distinguish published lattice research from undisclosed claims. |
| [Cryptographic Assumption Horizon](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-cryptanalysis-assumption-horizon-202610/) | Planning horizons and changing assumptions. |
| [Breaking Trust Without Breaking Math](https://labs.cloudsecurityalliance.org/research/csa-slack-20261030-223713-01-csa-styled/) | Systemic trust and failure scenarios. |
| [Post-Quantum Key Management Starts at the Root](https://cloudsecurityalliance.org/blog/2026/09/28/post-quantum-key-management-starts-at-the-root) | Key hierarchy and migration sequencing. |
| [PQC Is Not an Algorithm Upgrade](https://cloudsecurityalliance.org/blog/2026/10/05/post-quantum-cryptography-is-not-an-algorithm-upgrade) | Operational dependencies; attribute guest/vendor perspective. |
| [PQC for Defense Contractors](https://cloudsecurityalliance.org/blog/2026/11/20/pqc-for-defense-contractors-supporting-the-usa-and-canadian-governments) | Procurement and regulatory scope; distinguish current and future obligations. |
| [Agent-Written Kernel Shields](https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-written-kernel-shields-systemic-risk/) | Software signing and trust. |
| [Digital Identity Ready for the Quantum Era](https://cloudsecurityalliance.org/blog/2026/12/02/is-your-digital-identity-ready-for-the-quantum-era) | Identity and certificates. |
| [Standing Orders](https://cloudsecurityalliance.org/blog/2026/12/01/standing-orders) (CSA blog) | Apply decision rights, preauthorization and disruption tolerance; not a crypto-specific policy, so do not attribute one to its author. |
| [AI Vulnerability Storm](https://labs.cloudsecurityalliance.org/research/ai-vulnerability-storm-mythos-ready-security-program/) | AI-accelerated threat context. |
| [Dec 1 briefing](https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261201/) / [alternative](https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-01/) | Follow leads to primary sources. |
| [Dec 2 briefing](https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20261202/) / [alternative](https://labs.cloudsecurityalliance.org/research/alt-ciso-briefing-2026-12-02/) | Follow leads; deduplicate and establish scope. |

Discover more via [Labs PQC search](https://labs.cloudsecurityalliance.org/?s=Pqc), [November archive](https://labs.cloudsecurityalliance.org/research/archive-2026-11/), [Quantum-Safe Security Working Group](https://cloudsecurityalliance.org/research/working-groups/quantum-safe-security/) and [Cloud Key Management Working Group](https://cloudsecurityalliance.org/research/working-groups/cloud-key-management). The earlier survey was incomplete; do not claim all relevant publications have been found.

## Research watchlist

See [open questions and research opportunities](research-watchlist.md) for source-linked references on PKI sequencing, mathematical assumption diversity (including NIST's HQC selection), automated cryptographic design and AI-assisted verification. Research leads are not production recommendations.

## Upstream references

| Source | Consumption instructions and limits |
|---|---|
| [NIST PQC](https://csrc.nist.gov/projects/post-quantum-cryptography) | Retrieve FIPS and current transition guidance; identify parameter set and purpose. |
| [NIST's algorithm transition schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines) | The current status and dates for each algorithm, parameter set and use, also as JSON and CSV. Its dates supersede those in SP 800-131A and IR 8547, and NIST will update it. |
| [NIST SP 800-131A](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) | Check current edition, distinguish deprecated, disallowed and legacy verification. |
| [Canada SPIN](https://www.canada.ca/en/government/system/digital-government/policies-standards/spin/migrating-government-canada-post-quantum-cryptography.html) | Extract exact policy scope, dates, inventory deliverables; map to technical roadmap. |
| [Canada roadmap](https://www.cyber.gc.ca/en/guidance/roadmap-migration-post-quantum-cryptography-government-canada-itsm40001) | Identify practical discovery and prioritization approaches; distinguish policy and guidance. |
| [UK NCSC timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) | Retrieve latest milestones; do not treat advisory dates as universal legal obligations. |
| [NSA hub](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/) | NSS-specific standards and guidance; assess applicability separately. |
| [CycloneDX registry](https://cyclonedx.org/registry/cryptography/) | Use identifiers and aliases, not universal security classifications. |
| [IANA registries](https://www.iana.org/protocols) | Retrieve protocol identifiers and registry status; distinguish registration from recommendation. |
| [Cloudflare PQC support](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/) | Check software/version, key establishment vs signing, default vs optional support; verify vendor docs. |
| [Tencent PQC InfoHub](https://pqc.tencent.com/en/products/) | Find software capability records; verify scope, version and original sources. |
| [Repology OpenSSL](https://repology.org/project/openssl/versions) | Map distribution package versions; does not establish build flags, backports or runtime usage. |
| [endoflife.date](https://endoflife.date/) | Query release lifecycle; does not establish cryptographic support. |
| [Fedora crypto policies](https://gitlab.com/redhat-crypto/fedora-crypto-policies) | Inspect release-specific policy data and overrides; confirm actual applications and builds. |
| [NIST CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/validated-modules/search) | Search exact validated module/configuration; not proof of every product capability. |
| [NGINX PQC](https://docs.f5.com/app-delivery/aws/quickstart/pqc/) | Verify telemetry ($ssl_curve), version, configuration and event definitions; negotiated group does not prove all client capabilities. |
| [CA/Browser Forum](https://cabforum.org/) / [CCADB](https://www.ccadb.org/resources) | Check baseline requirements and root/intermediate reports; differentiate pilot vs production trust and trust-store membership. |
| [IETF PLANTS](https://datatracker.ietf.org/wg/plants/about/) | Track emerging Merkle Tree Certificate standards and status; drafts are not final RFCs. |
| [NIST NCCoE PQC](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/) | Find discovery, inventory, interoperability and migration resources. |
| [SecID](https://secid.cloudsecurityalliance.org/) | Find or propose reusable source descriptions and mappings; do not invent identifiers. |
| [NCSC-NL Log4Shell](https://github.com/NCSC-NL/log4shell) / [review HOWTO](https://github.com/NCSC-NL/log4shell/blob/main/software/HOWTO.pr-review.md) | Adopt low-friction contributions, explicit evidence, reviewer instructions and simple automation; not a PQC authority. |

For each new source: record canonical URL, format/location (repository path, API, document section), scope, how to retrieve and interpret, freshness, limitations, original evidence, rights/permission and last review. Verify before importing any dataset. Contributions should improve upstream where appropriate.


## December 2026 primary sources

- [EO 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/): §4 exact federal priority dates and NIST pilot.
- [December 2 joint ONCD/NSA/CISA statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf): urgency and scope of disclosed discoveries; no new specific deadline.
- [Cloudflare Project Quantum Leap](https://blog.cloudflare.com/project-quantum-leap/): revised 2027 target, intermediate milestones and dependencies; not proof of completed migration.

## European implementation, procurement and technical guidance

- [COM(2026) 965 final — proposed Quantum Act](https://publications.europa.eu/resource/cellar/a4c2f277-e8b5-11f1-b745-01aa75ed71a1.0001.02/DOC_1) — Recital 31 restates EU roadmap; Articles 21 and 24 concern procurement and migration. Proposal, not enacted law.
- [Nationale Umsetzung der EU-Roadmap zur Umstellung auf Post-Quanten-Kryptografie](https://www.publikationen-bundesregierung.de/pp-de/publikationssuche/post-quanten-kryptografie-2456584) — Document date; official catalog accessed, document text checked via mirror. Official PDF and mirror page rendering unavailable.
- [Post-quantum cryptography (PQC)](https://cyber.gouv.fr/en/technological-and-cybersecurity-challenges/post-quantum-cryptography/) — Qualification objective and renewal-cycle guidance; not blanket legal mandates.
- [Quantumveilige cryptografie](https://www.ncsc.nl/quantumveilige-cryptografie) — Risk analysis and practical guidance; no dated national completion target established here.
- [National roadmap for the transition to quantum-secure cryptography](https://kvantesikker.dk/roadmap-for-the-transition-to-quantum-secure-cryptography-english/) — Linked by European Commission national implementation page; document milestones need separate verification.
- [Preparing for the Post-Quantum Era: A Call to Action](https://cyber.gouv.fr/en/publications/jointly-led-international-publications/preparing-for-the-post-quantum-era-a-call-to-action/) — Calls for early action; no fixed date asserted here.
- [Agreed Cryptographic Mechanisms v3.0](https://certification.enisa.europa.eu/document/download/66de2afa-4863-4115-8253-855a557b6967_en?filename=202612-eccg-acm-3.0.pdf) — Certification mechanism reference; not an enterprise migration deadline. Indexed text checked, page rendering unavailable.

## Commercial provider roadmaps and product documentation

See the [canonical commercial evidence and chronology](../data/README.md#commercial-roadmap-revisions-separate-dates-separate-reasons) and [source-linked dataset](../data/migration-timelines.md). Vendor roadmaps are planning evidence, not proof of support for a particular service, version, region or configuration. For AWS use its [service-by-service PQ confidentiality readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/) and verify shared responsibility. Follow supplier-specific documentation and current validation evidence before recommending controls. Do not infer company-wide readiness from one service or infer a missing date.

## Product and operating system readiness directory

See the [OS readiness seed](../data/readiness/operating-systems.md) for primary vendor release notes and capability-specific evidence, including minimum versions, updates, default/opt-in/preview states, dependencies and unresolved gaps. Reuse the directory rather than repeating the same research; verify freshness and local applicability. Expand product coverage in W14; do not infer absence of capability from missing documentation.
