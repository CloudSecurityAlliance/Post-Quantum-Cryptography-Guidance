# Cryptographic modernization: open questions and research opportunities

**Research watchlist — December 4, 2026.** Distinguish known dependencies, active engineering work, unresolved applicability and speculative research. The questions below are not assertions that no solutions exist. They do not justify delaying appropriate standardized PQC adoption.

## Trust and operational dependencies

| Question | Established issue / open investigation | Practical action now |
|---|---|---|
| Public and private PKI, roots and verifiers | Certificate issuance alone does not upgrade the full trust path. How will trust stores, certificate chains, validation policies, CAs and long-lived relying parties transition and retire classical trust? The Microsoft PQC TLS pilot is an example of active work, not production public trust. | Inventory public/private PKI, trust anchors, verifiers, ownership and vendor readiness; test approved mechanisms and follow ecosystem plans. |
| Trusted software, firmware and recovery | A future update may rely on the very signature mechanism being replaced. Some secure boot or firmware verifiers are immutable. How can updates, revocation, recovery and rollback remain trustworthy throughout migration? | Map signer-to-verifier dependencies, recovery paths, hardware roots, update authority and replacement options. |
| Historical confidentiality and authenticity | Replacing key establishment cannot undo past ciphertext collection. Existing signatures and archives may require durable evidence of authenticity. How can historical records, timestamps and evidence retain evidentiary value? | Determine protection lifetimes; assess key wrapping, backups, records and applicable obligations. Investigate appropriate archival validation and preservation mechanisms. |
| Product and service boundaries | A provider's published readiness or a hybrid TLS session does not establish PQC authentication, origin-hop protection, actual configuration or complete coverage. | Verify exact service/version/function, end-to-end paths, enabled mechanisms, measured usage and shared responsibility. |
| Legacy and constrained environments | Some clients, industrial/medical devices and orphaned equipment may be unable to migrate on ordinary schedules. Larger keys/signatures may affect bandwidth, latency, memory, fragmentation and interoperability. | Identify clients and update control; test representative environments; assess alternatives, isolation, replacement, interim controls and accountable exceptions. |
| Access, business and migration capacity | Enforcement can exclude legitimate clients or disrupt critical services. Synchronized demand may strain engineering, procurement, testing or supplier capacity; future shortages are scenarios, not predictions. | Measure affected populations without inferring sensitive traits; coordinate dependencies, alternate access, staged rollout, budgets and supplier commitments. |

## Diversifying mathematical assumptions

Cryptographic resilience depends in part on the underlying hardness assumptions and in part on implementations, protocols and operational trust. Widely deployed mechanisms sharing similar mathematical foundations may face correlated exposure if a relevant cryptanalytic advance applies to them. This is a reason to research diversity and agility, not evidence of a demonstrated common break.

NIST's [March 11, 2025 selection of HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) is an explicit example: it selected a code-based key-encapsulation mechanism as a backup to lattice-based ML-KEM. Selection is not a final standard; verify HQC's current status before recommending it. NIST's [standardization announcement](https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection) explains the process. Existing standardized SLH-DSA is hash-based and provides diversity for signatures, not a substitute KEM.

Research questions:

- How can different mathematical problem families provide practical alternatives for the same cryptographic function?
- How can we evaluate the extent of correlated assumptions and shared implementation or protocol dependencies?
- When do carefully reviewed hybrid constructions provide useful defense in depth, and what costs or new failure modes do they introduce?
- How can agility and procurement preserve credible fallback options without unnecessary complexity?

Diversity is not a guarantee of independent security. Algorithms, parameters and compositions require expert assessment, appropriate standards, implementation validation and interoperability testing. Do not prescribe bespoke combinations.

## Protecting key distribution for the long term

Strong symmetric encryption such as AES-256 is not the weak point. How the two ends get the key is. If key distribution fails later, everything recorded under it can be exposed, so it has to hold for as long as the data matters. For data that must stay secret for decades, plan for the possibility that any single method fails.

**Baseline for nearly everyone:** a standard, authenticated protocol that uses standardized PQC key establishment (ML-KEM, often in a hybrid) and authenticated encryption such as AES-GCM. It runs over ordinary networks and works at scale. Check what your systems actually negotiate, and what they do when the other end doesn't support it. Do this first; nothing below is a reason to wait.

**For the longest-lived, highest-value links,** consider adding an independent source of key material:

| Added source | What it can protect against | Costs and limits |
|---|---|---|
| A KEM based on different mathematics | A break in lattice cryptography | NIST selected HQC as an alternative to ML-KEM, not specifically to run alongside it. Its standard was [still in development in October 2026](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) (§2.1.2). |
| Pre-shared symmetric keys | A later break of the public-key exchange. In IKEv2 VPNs, [RFC 8784](https://www.rfc-editor.org/rfc/rfc8784) uses them to protect the traffic keys, and control channels created by rekeying the first one. | Keys must be random, delivered, stored and replaced safely, which is hard at scale. Use a separate key for each pair of peers, not one shared by a group, with at least 256 bits of entropy. Make it mandatory, or a connection can go ahead without it. Keep each peer's own authentication as well. The first control channel (the initial IKE SA) stays exposed to a later break, including who the peers are. Rekey it before sending anything sensitive over it; reconnecting doesn't help, because it repeats the exposed first step. If the first tunnel's settings are themselves sensitive, set up the control channel without a tunnel, rekey, and then create the tunnel (§6). |
| Quantum key distribution (QKD) | A later mathematical break of the key exchange | Special hardware and an optical link. Typical commercial fiber systems reach about 100 km. Longer routes than the system can reach need relay sites that must be trusted. Interference with the link can stop keys arriving. |

Combining sources is meant to keep the session keys secret as long as one source does. That depends on how they are combined. NIST calls it the "desired property" and says it needs case-by-case analysis (IR 8547 §3.2.1). So:

- **Use a standard, reviewed combination,** not a home-made one. NIST's composite method (IR 8547 §3.2.1) allows a secret from another scheme to be combined with one from an approved scheme, and [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) covers key combiners. [RFC 9370](https://www.rfc-editor.org/rfc/rfc9370) lets IKEv2 run several key exchanges, mainly against an attacker who records now and decrypts later. It isn't a general way to feed in keys from anywhere.
- **Decide what happens when a source is missing.** If the link must have it, the link stops. If the link carries on without it, the added protection is gone, so log that and raise an alert.
- **Check the whole protocol.** An approved way to combine keys doesn't validate the protocol, its authentication or its fallback behavior.

### Where QKD fits

QKD's real advantage is that its keys don't depend on a mathematical problem that might be solved later. If authentication holds during the exchange, recording the traffic does not help an attacker recover the key. It also fails in different ways from PQC, so each could cover a failure in the other. That matters most for long-term secrecy. Its limits also matter:

- **It needs separate authentication,** from PQC signatures or pre-shared keys.
- **Encrypting the data with AES means relying on AES.** That is fine in practice, but the whole system is then not "unbreakable by physics". A one-time pad would avoid this, but it needs as much key as data, far more than QKD can supply for most uses.
- **Devices can be attacked.** The security proofs describe ideal equipment, and real QKD systems have been broken through their hardware.
- **It is easier to interrupt.** Any interference with the quantum link can lead to denial of service.
- **It only distributes keys.** It does nothing for software signing, certificates or identity.

Products are on sale. In a [2026 UK study](https://www.gov.uk/government/publications/quantum-key-distribution-research-report/quantum-key-distribution-research-report), commissioned by the government from independent researchers, every use identified was research, a testbed or a pilot. The study rests on 38 interviews, 74% of them in the UK, and only one of the nine international users it approached took part, so it may have missed operational use elsewhere. Its interviewees expected any wider use to complement PQC, not replace it. Some cautioned that the added benefit over well-designed PQC may be small.

The technology is moving. The same study reports a 2025 demonstration in which QKD shared one 80 km fiber with 33.4 Tbps of ordinary traffic (that figure is the ordinary data, not the keys). Sharing fiber would remove a large cost. Price and assurance still have to be shown for each link.

The [French, German, Dutch and Swedish agencies](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Quantum_Positionspapier.html) say QKD suits only niche uses today and that PQC or symmetric keying comes first. The [UK NCSC](https://www.ncsc.gov.uk/whitepaper/quantum-security-technologies) will not support it for government or military use.

**Position for this project (AI-drafted, not reviewed by a cryptographer):** PQC first. Consider QKD only as an added layer on fixed, high-value links with long secrecy needs, never as a replacement for PQC. Before choosing it, compare it with the cheaper options above, and check:

- how long the data must stay secret, and from whom;
- distance, signal loss on the actual fiber, and who controls any relay sites;
- independent evidence that the specific device is secure, and exactly what any certificate covers;
- whether it supplies keys fast enough;
- what the link does when QKD is unavailable;
- cost beyond PQC or pre-shared keys alone.

The evidence, the options we rejected and what would change this position are in the [decision record](decisions/2026-12-04-key-distribution-and-qkd.md).

### Keep the option open

- For links that may need more than one key source, ask vendors whether they support the specific reviewed protocol and combination method you would use, and whether it can be changed later. A setting for mixing keys isn't enough evidence.
- Record how long each link's data must stay secret. It is the first input to deciding whether an extra layer is worthwhile.
- Reconsider QKD if independent certification matures, quantum repeaters become practical, sharing ordinary fiber proves affordable and secure for links like yours, or confidence in the available PQC key-establishment methods drops.

No added layer protects traffic that was already captured under a weaker key exchange.

## AI as a potential cryptographic research accelerator

AI may help researchers search a larger space of mathematical constructions, generate and screen candidate designs, investigate alternative assumptions, optimize implementations, develop formal specifications, assist with proofs and identify weaknesses. Human-guided exploration, parallel experimentation and automated evaluation are plausible ways to increase research throughput. The same capabilities may accelerate cryptanalysis.

There is established adjacent work, but the prospect of AI discovering substantially stronger new post-quantum constructions is a research hypothesis, not a demonstrated outcome. Examples:

- Mariot et al. (2022), [Artificial Intelligence for the Design of Symmetric Cryptographic Primitives](https://research.tudelft.nl/en/publications/artificial-intelligence-for-the-design-of-symmetric-cryptographic/): peer-reviewed overview of AI-assisted design of components such as Boolean functions, S-boxes and generators. This is not evidence of a new production-ready asymmetric algorithm.
- [CLAASP](https://opencryptology.org/2023/622) (2023): automated analysis of symmetric primitive designs; illustrates tooling for candidate evaluation.
- Google DeepMind (November 10, 2026), [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/): researchers report AI-assisted formal verification of key security properties of Signal's implementation. Verification of specified properties is not proof of universal security or discovery of a new mathematical primitive.
- Wang et al. (2026), [AICrypto](https://proceedings.mlr.press/v306/wang26em.html): benchmark reports strengths and limitations in model cryptographic reasoning, including difficult abstract and multi-step tasks.

Explore whether AI can assist the creation of distinct candidate families and substantially accelerate independent review and falsification. Generating candidates is easier than establishing confidence in them: an unbroken candidate, successful test or machine-checked proof under specified assumptions is not proof that the assumptions themselves are sound. Require reproducible evidence, independent expert cryptanalysis, explicit security models, peer review, standards and appropriate implementation assurance. Keep experimental schemes out of production decisions unless independently accepted for that use. This project tracks research and helps users understand implications; it does not commit to developing new cryptographic primitives.

## Source and review queue

- [NIST NCCoE migration to PQC](https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc): interoperability, discovery, migration and digital trust.
- [Microsoft post-quantum authentication guidance, October 8, 2026](https://www.microsoft.com/en-us/security/blog/2026/10/08/post-quantum-authentication-why-organizations-should-start-testing-certificate-ecosystems-now/): certificate ecosystem, pilot boundaries and testing.
- [Post-Quantum Authentication: Lessons from Prague](https://www.ietf.org/blog/iab-pq-workshop-impressions/) (IAB workshop, October 2026, with the [workshop page](https://datatracker.ietf.org/group/pqws/about/)): lessons from people deploying post-quantum authentication; check it for sequencing, roots and retirement of old trust.
- [UK NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines): sequencing, ecosystem readiness and trust.
- [CSA sources and consumption guide](sources.md): CSA Labs research leads on lattice concentration, changing assumptions, trust and agility; distinguish preliminary analyses from confirmed findings.

Maintain each question with evidence, applicability, status, uncertainty, dependencies, practical action, reviewer and revisit trigger. Seek specialist review and community input. See [intelligence](intelligence.md), [business-aware modernization](business-modernization.md) and [roadmap](ROADMAP.md). No speculative research result is a prerequisite to launching the practical guidance.
