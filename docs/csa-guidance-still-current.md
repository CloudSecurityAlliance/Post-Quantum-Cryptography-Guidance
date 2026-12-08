# What CSA has said about post-quantum cryptography that still holds

First extraction, December 4, 2026. AI-authored from CSA's own papers and blogs. A second AI reviewed it adversarially against the source texts and it was revised in response. Review by a cryptographer is still needed.

These selected recommendations from CSA's work since 2015 remain useful under the conditions shown: data recorded today can be decrypted later, migration takes years, find your cryptography first, give priority to what must stay protected longest, and stay able to change. The page is a selection, not a count of everything CSA recommended. What dated was mostly specific: named candidate algorithms, arrival dates, and the early recommendation to deploy quantum key distribution (QKD) broadly.

How to read this page:

- "First found" is the earliest place the point appears in the material read, not proof of who said it first.
- Page numbers are PDF pages. Section numbers (§) are used for *Practical Preparations* (2021).
- The "Today" columns and everything under "Dated, changed or wrong" are this project's assessment, not CSA's.
- The [timeline](csa-pqc-timeline.md) shows when each idea arrived.
- CSA's 2025 *Practitioner's Guide* is in the [publication history](csa-pqc-publications.md) but isn't used as a source here. Version 2 is in peer review. We do cite its companion post, the [2025 blog][bhybrid] on hybrid key exchange, which is drawn from the guide.

## Guidance that still holds

### Why act before a capable quantum computer exists

| What CSA said | First found | Later CSA sources | Today |
|---|---|---|---|
| Encrypted data captured now can be decrypted later. | [2015][qss], p2 | [2017][applied], p4, p6; [2026][km], p8 | Holds. [NIST IR 8547][ir8547] §3 says this makes acting now necessary, especially for data with long-term sensitivity. |
| Migration takes years, so start before the threat arrives. | [2015][pqc], p3 | [2018][state], p6; [2019][prep], p7 | Holds. NIST says past migrations took over a decade and this one will likely take at least that long (§3). |
| Compare how long data must stay secret, plus how long migration takes, with how long until a capable machine exists (X + Y > Z). | [2019][prep], p7 | [2019][hybrid], p6 | Holds. NIST uses the same test (§3). It covers confidentiality; assess signatures separately. |
| An uncertain date is not a reason to wait. | [2017][applied], p4 | [2019][prep], p8, p11; [2022 blog][b2022] | Holds. |
| Signatures matter too. Broken signatures allow forged software updates, and records signed today may be hard to authenticate later. | Forged updates: [2015][pqc], p4; [2018][day], p9–10. Signed records: [2018][state], p7–8 | [2026][km], p8, p23 | Holds. How exposed an old record is depends on its validation evidence, such as timestamps. NIST says signatures are not exposed to "harvest now, decrypt later", but moving them is still urgent because it takes longer and involves more parties (§3). |

### Organize the work

| What CSA said | First found | Later CSA sources | Today |
|---|---|---|---|
| Treat this as risk management fitted to each use. There is no single answer. | [2017][applied], p5 | | Holds. |
| Get senior support, name someone to follow developments, and build a team that includes compliance, purchasing and communications. | [2021][pp], §2.2–2.3.1 | [2022 slides][slides], slide 5 (support, team and education lead) | Holds. |
| Don't wait for every standard. Most of the work can come first. | Start without replacements available: [2019][prep], p8. Most of the work comes before standards: [2021][pp], §2.1 | [2026][km], p10 | Holds, and is easier to act on: FIPS 203, 204 and 205 have been final since August 2024. |
| Have an emergency plan, with incident response and communications, in case the break comes before you finish. | [2021][pp], §2.3.1 | | Holds, and deserves more attention than later papers give it. |
| Bring suppliers, contracts and policy into scope. | [2018][day], p10 | [2021][pp], §2.6.1; [2026][km], p18–19, p24 | Holds. |
| Start with one critical service within 30 days. | [2026 joint statement][joint] | | Current. Issued December 4, 2026. |

### Find your cryptography and decide what goes first

| What CSA said | First found | Later CSA sources | Today |
|---|---|---|---|
| Inventory hardware, software, firmware, IoT, PKI and network links. | [2019][prep], p8–11 | [2021][pp], §2.4; [2026][km], p21–22 | Holds. |
| Record version, location, owner, criticality, useful life, algorithm, type of use (such as key exchange or signature), current and maximum key size, and vendor support. | [2021][pp], §2.4.1.1 | | Holds. Beyond the 2021 checklist, add evidence of what connections actually negotiate, as a [2026 guest post][thales] (Thales) asks. The [2026 paper][km] (p16) calls for algorithm telemetry. |
| Protection is only as good as the weakest cryptography an attacker can reach. Having strong cryptography present doesn't mean it is used. | [2021][pp], §2.4.5 | [2026 guest blog][thales] (Thales): prove what runs in production | Holds. |
| If you can't tell what cryptography a system uses, treat it as high risk until you have looked into it. | [2021][pp], §2.4.4 | | Holds as a provisional rating. The paper then asks whether each unknown is minor enough to ignore or should be a top priority. Use asset criticality and how long protection is needed. |
| Look for public-key use in PKI, key management, TLS, SSH, IKE, S/MIME, PGP, DNSSEC, VoIP and encrypted file systems. | [2021][conf], p5 | | Holds as a checklist. |
| Give early priority to long-lived data and to devices that are hard to update. | Long-lived data: [2016 guest blog][b2016] (ID Quantique). Devices that are hard to change: [2019][hybrid], p6, which names both as the groups to act first | [2019][prep], p9, covers long device lifetimes, patching and vendor roadmaps | Holds. NIST gives the same warning for devices whose signature verification can't be updated (§3.1.1). |
| Handle the greatest risks first. Quick wins or grouping related work can justify a different order. | [2021][pp], §2.5.6 | | Holds. |
| Give priority to the root of the key hierarchy. Protecting lower layers under a root that a quantum computer can break is not enough. | [2026][km], p22 | [2026 blog][root] | Holds, with care about order. First find which wrapping keys and trust anchors use RSA or ECC; a strong symmetric wrapping key is not the problem. Prepare recovery and the systems that rely on a root before changing it: the paper warns that the wrong sequence can cause outages (p30). Don't call the hierarchy quantum-resistant until every vulnerable root has moved. Re-wrapping keys does not protect wrapped keys and data already captured (our addition). |

### Build and test

| What CSA said | First found | Later CSA sources | Today |
|---|---|---|---|
| Don't hard-code algorithms or key sizes. | [2019][prep], p9 | [2021][pp], §2.6.2.9 | Holds. |
| A hybrid is meant to stay secure while one of its parts does, at the price of cost and complexity. | [2015][pqc], p4; [2019][hybrid], p5–6 | [2025 blog][bhybrid]; [2026][km] | Holds as a goal, not a guarantee. The 2019 paper (p8) questions how much security a hybrid provides "without careful thought". NIST calls survival of one part the "desired property", to be analyzed case by case (§3.2.1). It also expects hybrids to be temporary (§3.2). Use standardized hybrids, and check what was negotiated and what happens on fallback. |
| Implementation mistakes can be a bigger danger than the quantum computer. | [2019][hybrid], p8 | [2023 blog][b2023], on side channels | Holds. NIST also warns about early implementations (§3.2). |
| When combining two quantum-resistant algorithms, consider ones based on different hard mathematical problems. Expect more algorithms to fall. | Example of such a pair: [2018][state], p10. How to choose one: [2019][hybrid], p7 | [2021][conf], p16, on algorithms falling | Holds for that case. It isn't advice that everyone needs two. Two schemes these papers discussed were later broken; see below. |
| Larger keys and signatures affect protocols, bandwidth and storage. Test message sizes, fragmentation and middleboxes. | Size effects: [2015][pqc], p4; [2018][state], p9. Measuring handshake sizes and piloting with real clients and load balancers: [2025 blog][bhybrid] | Fragmentation, MTU and middleboxes: [2026][km], p10–16 | Holds. |
| Track and limit fallback to classical cryptography. Fail closed where quantum resistance is required. | Tracking and limiting: [2025 blog][bhybrid]. Failing closed: [2026][km], p14, p16 | | Holds. |
| Good randomness is a prerequisite. | [2015][qkd], p1 (weak generators as a threat) | [2016][qrng], p4–5; [2017][applied], p7 | Holds. It does not follow that you need a quantum random number generator. |
| Stateful hash-based signatures fail if a one-time key is reused. | [2017][applied], p9 | [2018][state], p8–9 | Holds. NIST has approved LMS and XMSS ([SP 800-208][sp208]) but says they are not intended for general use, because keeping track of used keys needs strict operational control (IR 8547 §2.1.1). Software and firmware signing is the usual fit. |
| AES-256 is strong enough. | [2015][pqc], p3 (AES not broken by Shor); [2017][applied], p8, p12 | [2018][state], p7 | Holds. NIST does not go as far as requiring it; see below. |

### Keep it working

| What CSA said | First found | Later CSA sources | Today |
|---|---|---|---|
| For long-term signatures, move both the signing certificate and the timestamp authority, and renew timestamps. | Renewing timestamps and quantum-resistant keys for the timestamp authority: [2024 guest blog][asc] (Ascertia). Moving both certificates: [2026][km], p23 | | Holds. |
| Include old archives in validation, and cover hybrid and PQC keys in disaster recovery. | [2026][km], p27–30 | | Holds. |
| Review cloud providers' progress regularly and engage them where your data is at risk. | [2026][km], p24 | | Holds. The paper cites CCM STA-06 "on supply-chain management", but STA-06 is a shared-responsibility control (SSRM Control Implementation in CCM 4.0, SSRM Documentation Review in 4.1). Supply chain risk management is STA-08 in CCM 4.0 and STA-10 in 4.1; periodic review of providers' governance is STA-13 and STA-15. See the [review of the 2026 paper](reviews/2026-12-08-pqc-key-management-paper.md#9-ccm-sta-06-p24-44). |
| Audit key management at a frequency that matches the risk, at least annually, and after any security event. | [2024][ccm], CCM CEK-09 | [2026][km], p22 | Holds. CEK-09 has the same title in CCM 4.0 and 4.1. |

## Dated, changed or wrong

Don't repeat these as current advice.

| What was said | Where | Now |
|---|---|---|
| Use quantum key distribution (QKD). CSA sources recommended different things. | With PQC, in one integrated solution: [2015][qss], p2. As one recommended technology: [2015][qkd], p2. For high-value links and all links needing long-term privacy: [2017][applied], p14. For specialized uses, with PQC for general ones: [2021][pp], §2.6.2.4 | Broad deployment is poorly supported today. An extra layer on specific links with long secrecy needs is still defensible. CSA's [2024 CCM mapping][ccm] (under "Relevant Quantum Technologies in Development") says QKD is "considered advantageous by some but impractical by others" and is not part of any PQC solution. A [2024 working group blog][b2024] says only that it could be used together with the new algorithms. The [UK NCSC][ncsc] will not support it for government or military use, and the [NSA][nsa] calls it impractical for National Security Systems. Use PQC first; see [protecting key distribution for the long term](research-watchlist.md#protecting-key-distribution-for-the-long-term). |
| SIDH or SIKE as a candidate. | Early surveys: [2015][pqc], p4; [2018][state], p9–10. Later: [2019][hybrid], p7; [2021][pp], §2.5.4 (candidate list) | [Broken in 2022][sike]. Its own team says it is [insecure and should not be used][r4]. The 2021 paper warned that candidates might be dropped. |
| Rainbow as a signature candidate. | Listed as an example or candidate: [2015][pqc], p4; [2018][state], p9; [2021][pp], §2.5.4. "Considerable promise" for blockchains: [2021][chain], p14 | [A 2022 attack][rainbow] recovered keys for one second-round parameter set in about a weekend on a laptop. NIST [did not select it][ir8413]. |
| PQC is "for the most part" a drop-in replacement, "with some differences". | [2015][pqc], p4 | Don't plan on a drop-in. The same page already warned about larger keys and performance. Later CSA papers add protocol changes and long migrations. |
| Some organizations could wait for standards before deploying hybrids. | [2019][hybrid], p6, p8 | It applied to those not worried about "harvest now, decrypt later". The paper put long-lived secrets and hard-to-update systems first. Standardized PQC algorithms have been available since August 2024, so check that the protocol and product you need are ready, and don't wait for the algorithms. |
| Triple DES is authorized through 2030. | [2018][day], p8 | [Disallowed after 2023][tdea], except to process data already protected with it. |
| "It is believed that Grover's Algorithm will be able to break any symmetric key currently in use, for which the maximum key length is 128 bits." | [2018][day], p8 | Two errors. AES already allowed 192 and 256 bits, and [NIST][faq] says Grover is quite likely to give little or no advantage against AES. The paper's point that 256-bit keys remain safe still holds. |
| Move from AES-128 to AES-256, and from SHA-256 to SHA-384 or SHA-512. | [2026][km], p11. Earlier, [2021][pp] §2.5.3 classed AES-128 as quantum-susceptible. | Reasonable extra margin, but not a NIST requirement. NIST does not expect to move away from its existing symmetric standards (IR 8547 §2.1, §4.1.3). Put public-key migration first. The 112-bit symmetric options do need replacing. The 2026 paper's own paragraph says SHA-256 can continue to be used ([review](reviews/2026-12-08-pqc-key-management-paper.md#13-aes-256-and-sha-384512-as-best-practice-p11-22-p6)). The 2021 paper's examples of 256-bit symmetric algorithms, "including AES, SHAKE, and SNOW 3G" (§2.6.2.2), are wrong apart from AES-256: SHAKE is an extendable-output function ([FIPS 202][fips202]), not a cipher, and SNOW 3G uses 128-bit keys. |
| zk-SNARKs as an example of other ways to reduce reliance on public-key cryptography. | [2019][prep], p10 | The paper said "certain types", only for specific scenarios. The name alone doesn't tell you whether a proof system is quantum-resistant: CSA's [2021 blockchain paper][chain] (p11–12) describes Zcash as vulnerable and lattice-based versions as research. Check the particular system. |
| A pseudorandom generator is unlikely to be sufficient; use a quantum source. | [2016][qrng], p6, p8 | Overclaims. NIST lists its random bit generators among the standards it does not expect to transition away from (IR 8547 §2.1, §4.1.3). |
| NSA was moving to "a new cipher suite (Suite B) that is resistant to quantum attacks". | [2015][pqc], p3 | Wrong when written. In August 2015 NSA announced a move away from Suite B, toward quantum-resistant algorithms. Suite B's elliptic-curve algorithms are among those a quantum computer would break. |
| A capable machine by 2030, within 5 to 15 years, or on April 14, 2030. | [2015][qss], p1; [2017][applied], p4; [2022 release][y2q] | Forecasts and a planning date, not facts. Plan from your own data lifetimes and from [published deadlines](../data/migration-timelines.md). |

### Notes on using current CSA material

- **CCM versions.** The [2024 mapping][ccm] was written for CCM 4.0, where STA-08 is Supply Chain Risk Management. In 4.1 that control is **STA-10**, and STA-08 is Supply Chain Inventory. The assessment question is nearly the same, but 4.0 asks whether cloud providers do the review and 4.1 doesn't name who. The guidance in both versions says providers and customers each do their own. The other controls the mapping cites (GRC-02, BCR-02, CEK-03, CEK-04, CEK-09, CEK-10, DSP-09, IPY-03) keep their numbers; for those, only titles were compared. CEK-03 is now titled "Data Protection".
- **Roadmap dates.** The 2026 paper's phases (0–12, 12–36 and 36+ months, p28–30) include early pilots and say long-lived data should move faster. Work backward from your own deadline, dependencies and start date. For example, US federal high value assets and high impact systems must use PQC for key establishment by December 31, 2030 and for signatures by December 31, 2031 (IR 8547 §4). Those dates don't bind every organization.

## Using this page

- The full sentences behind the main quotations are in the [quote records](../data/evidence/quotes.md).
- Cite the original paper and page, not this summary.
- Attribute guest and vendor posts to their authors, not to CSA.
- The 2026 key management paper has further errors that a reader could act on, including on key exchange, Mosca's inequality and product availability. They are listed, with sources and suggested corrections, in a [separate review](reviews/2026-12-08-pqc-key-management-paper.md).
- For decisions, start with current standards and the 2024 CCM mapping, and check any paper's technical claims against primary sources. Use older papers for background and history.

[qss]: https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security
[qkd]: https://cloudsecurityalliance.org/artifacts/what-is-quantum-key-distribution
[pqc]: https://cloudsecurityalliance.org/artifacts/what-is-post-quantum-cryptography
[qrng]: https://cloudsecurityalliance.org/artifacts/quantum-random-number-generators
[applied]: https://cloudsecurityalliance.org/artifacts/applied-quantum-safe-security/
[day]: https://cloudsecurityalliance.org/artifacts/a-day-without-safe-cryptography
[state]: https://cloudsecurityalliance.org/artifacts/the-state-of-post-quantum-cryptography
[prep]: https://cloudsecurityalliance.org/artifacts/preparing-enterprises-for-the-quantum-computing-cybersecurity-threats
[hybrid]: https://cloudsecurityalliance.org/artifacts/mitigating-the-quantum-threat-with-hybrid-cryptography
[chain]: https://cloudsecurityalliance.org/artifacts/blockchains-in-the-quantum-era
[conf]: https://cloudsecurityalliance.org/artifacts/confidence-in-post-quantum-algorithms
[pp]: https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world
[slides]: https://cloudsecurityalliance.org/artifacts/getting-quantum-safe-in-5-slides
[ccmall]: https://cloudsecurityalliance.org/research/cloud-controls-matrix
[ccm]: https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix
[km]: https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management
[joint]: https://cloudsecurityalliance.org/accelerating-pqc
[y2q]: https://cloudsecurityalliance.org/press-releases/2022/03/09/cloud-security-alliance-sets-countdown-clock-to-quantum
[b2016]: https://cloudsecurityalliance.org/blog/2016/02/25/quantum-technologies-and-real-world-information-security-challenges
[b2022]: https://cloudsecurityalliance.org/blog/2022/04/02/what-is-quantum-computing-why-should-i-be-concerned
[b2023]: https://cloudsecurityalliance.org/blog/2023/04/03/is-pqc-broken-already-implications-of-the-successful-break-of-a-nist-finalist
[b2024]: https://cloudsecurityalliance.org/blog/2024/08/15/nist-fips-203-204-and-205-finalized-an-important-step-towards-a-quantum-safe-future
[asc]: https://cloudsecurityalliance.org/blog/2024/05/03/post-quantum-preparedness
[bhybrid]: https://cloudsecurityalliance.org/blog/2025/11/17/prepare-for-q-day-with-hybrid-mode-key-exchange
[root]: https://cloudsecurityalliance.org/blog/2026/09/28/post-quantum-key-management-starts-at-the-root
[thales]: https://cloudsecurityalliance.org/blog/2026/10/05/post-quantum-cryptography-is-not-an-algorithm-upgrade
[ir8547]: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
[sp208]: https://csrc.nist.gov/pubs/sp/800/208/final
[sp57]: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
[fips202]: https://csrc.nist.gov/pubs/fips/202/final
[rfc8446]: https://www.rfc-editor.org/rfc/rfc8446
[eo]: https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks
[ir8413]: https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf
[faq]: https://csrc.nist.gov/projects/post-quantum-cryptography/faqs
[r4]: https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/round-4-submissions
[tdea]: https://csrc.nist.gov/news/2023/nist-to-withdraw-sp-800-67-rev-2
[sike]: https://eprint.iacr.org/2022/975
[rainbow]: https://eprint.iacr.org/2022/214
[ncsc]: https://www.ncsc.gov.uk/whitepaper/quantum-security-technologies
[nsa]: https://www.quantum.gov/nsa-cybersecurity-perspectives-on-quantum-key-distribution-and-quantum-cryptography/
[openssh]: https://www.openssh.com/pq.html
