# Current situation — December 7, 2026

Updated December 15, 2026, to add NIST's December 3 statement, and December 31, 2026, to add NIST's new dates and the follow-up joint statement, both of December 30.

This dated briefing separates established technical facts, public statements and open research questions. Verify current primary sources before applying it; it is not a guarantee of security.

## Established technical baseline

- A sufficiently capable quantum computer running Shor's algorithm threatens conventional RSA and discrete-logarithm based public-key cryptography. Practical feasibility is a separate question.
- NIST standardized ML-KEM, ML-DSA and SLH-DSA in 2024. Continue appropriate standardized PQC migration and build agility.
- PQC session key establishment and PQC authentication are separate. Existing strong symmetric mechanisms may remain appropriate; examine their key-protection dependencies.
- A mathematical advance, targeted feasible attack and scalable exploitation are different things.

## Confirmed December 2026 developments

- **December 2: US joint statement.** The [ONCD/NSA/CISA statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) reports disclosures affecting some existing cryptography and assesses no immediate widespread threat. It reinforces modernization and references [EO 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) without setting a new dated deadline.
- **December 2026: NSA advisory, "Immediate Actions to Push Toward Post-Quantum".** It lists six actions: inventory; move to TLS 1.3 where possible (with a hybrid key exchange configured per RFC 10024 if one is needed); set up post-quantum certificate authorities; replace certificates and code signing; update software; and contain what can't be upgraded. See record S07 in the [history records](../data/history/events.md).
- **December 2: industry statement.** [Nine technology companies](https://openai.com/index/joint-statement-post-quantum-cryptography/) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle) backed the US guidance and urged faster migration. A joint statement is not nine independent technical confirmations.
- **December 2: UK NCSC statement.** The [NCSC](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography) told organisations with high value data, critical systems or complex technical dependencies to work towards its [migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), "with a particular focus on completing the highest priority actions by 1st January 2031".
- **December 3: Cloudflare.** Cloudflare advanced its broad target from 2029 to end-2027 ([Project Quantum Leap](https://blog.cloudflare.com/project-quantum-leap/)), citing recent developments.
- **December 3: NIST statement.** [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) said it has assessed the recent research results reported by Anthropic and remains confident in the security of its post-quantum standards. It urged organizations to accelerate their transition, prioritizing high-risk and critical systems, and said it will soon release a revised and more aggressive deprecation timeline. The statement gives no new dates; they came on December 30.
- **December 4: CSA joint statement.** CSA published a [joint statement from the cybersecurity community](https://cloudsecurityalliance.org/accelerating-pqc) asking organizations to start with one critical service within 30 days, and asking technology providers to give customers a migration plan they can use. It is advisory. See the [publication history](csa-pqc-publications.md).
- **December 30: NIST's new dates.** [NIST](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) published [a status for each algorithm, parameter set and use](https://csrc.nist.gov/projects/crypto-transitions/timelines). It says these supersede the transition guidelines in SP 800-131A and IR 8547. They apply to use under NIST standards and guidelines, and bind others only where adopted.
  - **Now:** elliptic curves smaller than 384 bits, including P-256 and Ed25519, are deprecated, and NIST recommends migrating off them now. Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are disallowed.
  - **After 2027:** those curves are disallowed, except for verifying signatures and recomputing keys for information already protected.
  - **After 2028:** other quantum-vulnerable public-key algorithms, such as RSA and P-384, are deprecated.
  - **After 2032:** quantum-vulnerable public-key algorithms are planned to be generally disallowed.
  - **Hybrids** with ML-KEM can keep using a disallowed curve, [on a condition](../data/migration-timelines.md#nists-revised-schedule-and-hybrids).
- **December 30: follow-up US joint statement.** [ODNI, ONCD, NSA, CISA and NIST](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography) say their assessment hasn't changed, and name the algorithms to migrate on an accelerated timeline: DSA, deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24), pairing-based cryptography, and prime-field elliptic curves other than P-384 and P-521. They call the first three the most vulnerable, to be mitigated immediately. As an interim step, they say to move to algorithms that remain approved in NIST's revised guidelines. The statement doesn't describe an attack.

See [source-linked milestones](../data/migration-timelines.md). None of these statements establishes a universal practical break.

## Research leads — verify before attributing

| Lead | What to check |
|---|---|
| [CIRG](https://cirg.org/) and [CSA Labs lattice note](https://labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/) | Published lattice research, applicability, attack model and independent assessment. Do not conflate with undisclosed discoveries. |
| [An independent cryptographer's analysis](https://words.filippo.io/nsa-advisory/) | Research lead about 256-bit ECC; interpretation is not demonstrated exploitability. |

Do not assert RSA, ECC, AES or a standardized PQC mechanism is practically broken based on rumors. No attack-specific cost estimate or universal minimum safe software version is established here.

## Migration timelines and commercial acceleration

The [evidence collection](../data/README.md) is the canonical interpretation and announcement chronology. The [source-linked table](../data/migration-timelines.md) and [JSON](../data/migration-timelines.json) retain distinct publication, announcement and target dates, authority, scope, previous commitments and evidence status. Avoid treating dependent policy statements or roadmaps as independent proof of a weakness.

**The chronology matters.** The push toward earlier migration predates the December 2026 disclosures: [Microsoft accelerated its target from 2033 to 2029 on June 30](https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/); [Google Cloud published its 2029 roadmap on August 11](https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap); [Tencent Cloud announced its 2029 roadmap on November 18](https://pqc.tencent.com/en/articles/tencent-cloud-pqc-migration-roadmap/). On December 2, [ONCD/NSA/CISA issued a joint statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf) and [AWS announced further acceleration](https://aws.amazon.com/blogs/security/accelerating-the-adoption-of-post-quantum-cryptography/) without specifying a completion year. On December 3, [Cloudflare advanced its target from 2029 to end-2027](https://blog.cloudflare.com/project-quantum-leap/), explicitly citing recent developments and the joint statement. On December 16, [AWS said](https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/) it expects to complete post-quantum key exchange across all public service TLS endpoints, and across all protocols, by March 2027, and that it is moving up its goal for issuing post-quantum certificates in ACM to December 31, 2027, and [Okta published a roadmap](https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/) ending in Q4 2027. On December 18, [Microsoft moved its target for critical products and services from 2029 to end-2027](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/), to hybrid cryptography, citing AI accelerating the discovery of cryptographic weaknesses, with plan and roadmap details promised for late January 2027. Earlier public action demonstrates that urgency was already increasing; it does not establish advance knowledge of particular discoveries or prove a practical cryptographic break. These are selected announcements, not equivalent commitments or achieved deployments.

## What remains uncertain

- Exact technical nature, scope, exploitation cost and independent reproducibility of the undisclosed discoveries.
- Which public-key mechanisms, parameters, deployment models and trust dependencies are affected.
- Which vendor capabilities are deployed, available, enabled by default, interoperable or merely planned.
- Whether and how future regulatory, standards and procurement changes apply to a particular organization.

## Strategic watchlist

See the [open questions and research opportunities](research-watchlist.md) for trust migration, historical authenticity, deployment constraints, mathematical diversification and AI-assisted design/verification. Distinguish active engineering from speculative research and keep appropriate standardized PQC adoption moving.

Public roots/intermediates and trust-store migration (CA/B Forum, CCADB, browser vendors); ML-DSA certificate pilots and Merkle Tree Certificates; software signing, secure boot, hardware trust, key wrapping, identity, recovery; attack cost and per-key/session amortization; standards, regulatory and supplier deadlines. See sources.md. Legacy orphaned hardware and historical collection are acknowledged but are not the initial implementation focus.


## Business and procurement implications

Use this intelligence as evidence for the [integrated expertise model](SCOPE.md#integrated-expertise-model). A new claim or target is not sufficient to determine what a particular organization should spend or change; evaluate applicability, actual exposure, data lifetime, dependencies, access consequences and feasible alternatives. The [business-aware framework](business-modernization.md) provides that context.

Use the [European and other government evidence](../data/README.md) and [procurement guidance](procurement.md). Plan migration around risk, obligations and existing IT renewal opportunities. The proposed EU Quantum Act is not enacted law.
