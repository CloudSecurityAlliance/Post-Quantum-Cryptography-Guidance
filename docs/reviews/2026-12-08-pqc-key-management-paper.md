# Review of *Post-Quantum Cryptography Key Management* (CSA, 2026)

An adversarial technical review of the Cloud Key Management Working Group paper *[Post-Quantum Cryptography Key Management](https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management)*, released August 19, 2026. Each finding gives the page, a short quotation, what is wrong, the source that shows it, and a suggested correction.

**Status:** AI-authored and AI-reviewed. No cryptographer, and no author of the paper, has reviewed these findings. Treat them as checked claims to verify, not as CSA's position. [Method](#method) says what was checked and how.

**Version reviewed.** The PDF served from the artifact page on December 8, 2026: *Post-Quantum Cryptography Key Management 20260902*, 33 pages, SHA-256 `0a013b7509aeb55c07890b0441d493eb3738ba71ba334917499592973993404a`. Page numbers below are that PDF's printed page numbers. An earlier text of the paper has the same wording, but from §3.3 onward it puts passages one page earlier, and its table of contents gave wrong pages for the references and glossary; the September revision fixed that.

Most of the paper's guidance holds. Its main lines agree with NIST and with earlier CSA work: act on "store now, decrypt later", start with an inventory, plan for larger keys and messages, watch for fallback, and keep timestamps and archives in scope. See [What CSA has said that still holds](../csa-guidance-still-current.md). The findings below are specific statements that a reader could act on wrongly.

## Summary

Confidence is the reviewers' judgment. **High:** a primary source or a measurement settles it. **Medium:** it rests on reading a specification, or on how the paper's wording is best understood.

| # | Page | Finding | Kind | Confidence |
|---|---|---|---|---|
| 1 | 22 | Says protocols use RSA for key exchange and are fixed by replacing certificates | Error | High |
| 2 | 22 | Implies forward secrecy protects TLS against a quantum computer | Error | High |
| 3 | 21 | Misstates Mosca's inequality: does not add migration time to shelf life | Error | High |
| 4 | 18, 23 | Says hybrid key exchange is not supported out of the box; wrong about OpenSSH | Error | High |
| 5 | 22 | Says keys at rest are "ultimately protected by public key encryption" | Error | High |
| 6 | 12, 15 | Treats a large TLS handshake as IP fragmentation; a TLS setting that cannot shrink the first message | Error | High |
| 7 | 21 | Calls a CBOM a tool to buy, and argues against it | Error | High |
| 8 | 19 | Recommends "NIST PQC candidates" and a "draft" PKCS #11 v3.2 | Error, outdated | High |
| 9 | 24 | Cites CCM STA-06 for supply chain management | Wrong citation | High |
| 10 | 8, 23, 31 | Describes the TLS hybrid specifications as drafts; cites a superseded draft | Outdated | High |
| 11 | 9, 10 | Cites a NIST report for NSA's timelines; does not mention OMB M-26-15 | Wrong citation, outdated | High |
| 12 | 24–26 | Provider and product tables: wrong statuses, Kyber mixed with ML-KEM | Error, outdated | High |
| 13 | 6, 11 | Presents AES-256 and SHA-384/512 as general post-quantum best practice | Overclaim | High |
| 14 | 10, 17, 20 | Says PQC is slow at key generation and decryption | Partly wrong | High |
| 15 | 11, 17 | Says lattice-based schemes "would demand extensive randomness" | Overclaim | High |
| 16 | 8, 14, 15 | Downgrade: places the risk in the handshake rather than in fallback policy | Unclear | Medium |
| 17 | 20 | Calls dual-stack support "hybrid" | Unclear | High |
| 18 | 8 | Says parsing failures enable attackers to "inject fraudulent certificates" | Overclaim | Medium |
| 19 | 27 | Says re-encrypting and re-signing stored data mitigates "store now, decrypt later" | Overclaim | High |
| 20 | 8, 18 | Says "store now, decrypt later" also affects integrity | Unclear | High |
| 21 | 8, 25 | "actively exposed to exploitation"; "mathematically resistant" | Overclaim | Medium |
| 22 | 22–23 | Inventory taxonomy misses ordinary peer and origin authentication | Unclear | Medium |
| 23 | 18 | Uses crypto agility for a decision about when to migrate | Unclear | Medium |
| 24 | 7, 22 | Says PQC is not mapped into governance frameworks; CCM edition not named | Unclear | Medium |
| 25 | 17 | Cites SP 800-208 as a general source for PQC key generation | Wrong citation | High |
| 26 | 18 | Cites the Round 3 report for "Round 4 outcomes" | Wrong citation | High |
| 27 | 9–22 | Further citations that do not support the sentence | Wrong citation | High |
| 28 | 31–32 | References [4], [9] and [25]: wrong revision, superseded, abandoned | Wrong citation | High |
| 29 | 9, 10 | Leaves out two 2022 selections; "until standards are finalized" is ambiguous | Minor | High |
| 30 | 29 | An apparent editorial note left in the published text | Editorial | High |
| 31 | 6, 11, 12, 33 | Small technical and glossary corrections | Minor | High |

## Errors

### 1. Key exchange and certificates (p22, §4.2)

**The paper says:** "Most encryption-in-transit protocols use algorithms such as RSA for key exchange." And: "Securing these protocols against quantum attacks would require replacing certificates using the RSA algorithm." It adds that in a hybrid mode "the key exchange is further encapsulated or protected by a PQC key encapsulation mechanism".

**Problem.** TLS 1.3 has no RSA key exchange: "Static RSA and Diffie-Hellman cipher suites have been removed; all public-key based key exchange mechanisms now provide forward secrecy" ([RFC 9846](https://www.rfc-editor.org/rfc/rfc9846) §1.3, July 2026, which replaced RFC 8446 with the same sentence). SSH and IKEv2 also use Diffie-Hellman. In these protocols, recorded traffic is exposed through the key exchange, not the certificate. Only legacy RSA key transport (TLS 1.2 and earlier) uses the certified RSA key to protect the session secret. Authentication is a separate change: the end-entity key that signs the handshake, the certificate chain that vouches for it, and which chains relying parties accept all have to move to PQC to stop impersonation once a quantum computer exists. A certificate signed with ML-DSA can still carry a classical subject key. Nor is the classical exchange "encapsulated": in the standardized TLS hybrids, both exchanges run and their shared secrets are combined ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024), *Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3*, August 10, 2026).

**Suggested correction:** "Most encryption-in-transit protocols establish session keys with elliptic-curve or finite-field Diffie-Hellman; older TLS versions also allowed RSA key transport. Protecting recorded traffic against a future quantum computer requires changing the key exchange, for example to a hybrid group such as X25519MLKEM768, which combines a classical and an ML-KEM shared secret. Authentication must also move: the server's signing key, the certificate chain and the relying parties' acceptance policy. That stops impersonation once a quantum computer exists, and can follow the key exchange change."

### 2. Forward secrecy (p22, §4.2)

**The paper says:** S/MIME and OpenPGP, "unlike TLS, they lack forward secrecy, so messages stored today can later be decrypted by a quantum-capable adversary".

**Problem.** Forward secrecy protects past sessions if a long-term key is stolen later. It does not protect against a quantum computer, which can solve each recorded ephemeral (EC)DH exchange directly. TLS sessions that rely only on classical key exchange are exposed in the same way, as the paper itself says on p8; hybrid key exchange is what protects them. NIST treats email encryption as subject to "harvest now, decrypt later" like other confidentiality uses ([NIST IR 8547 initial public draft](https://doi.org/10.6028/NIST.IR.8547.ipd), the paper's reference [3], §3.1). What is different about S/MIME and OpenPGP is that messages are encrypted to a long-lived recipient key and often stored for years, so recovering one key exposes every message sent to it.

**Suggested correction:** "Store-and-forward protocols such as S/MIME and OpenPGP also benefit from hybrid models. Messages are encrypted to the recipient's long-term public key and often kept for years, so recovering one key exposes every message sent to it. Like TLS sessions that use only classical key exchange, they are exposed to 'store now, decrypt later'; forward secrecy does not change that."

### 3. Mosca's inequality (p21, §4)

**The paper says:** Mosca's theorem suggests considering remediation time and the data's shelf life, but "the shelf life needs to be compared with the Q day. If it is short and does not extend beyond the Q day, no risk exists and no remediation is needed." Remediation time "affects the risk exposure and needs to be compared with the cost of remediation".

**Problem.** The paper mentions remediation time but does not add it to the shelf life in the decision rule. Mosca's rule is "If x + y > z, we have a serious problem today", where x is the security shelf life, y the migration time and z the time until current public-key cryptography is broken ([Mosca, ePrint 2015/1075](https://eprint.iacr.org/2015/1075), §1). Comparing shelf life alone with the Q day misses data created during a migration that is still running when a quantum computer arrives, and authentication on live systems must move before that point whatever the data's shelf life. On dating: the paper says Mosca proposed the idea in 2015 but cites a 2018 article as [23]; the 2015 paper credits a 2013 talk. Cite the 2015 paper, which states the rule.

**Suggested correction:** "Mosca's inequality compares three periods: how long data must stay secret (x), how long migration will take (y), and how long until a quantum computer can break current public-key cryptography (z). If x + y is greater than z, there is a problem today. Migration time adds to the exposure: data created while a migration is still running, and whose secrecy must outlast the break, is exposed even if its shelf life is short."

### 4. Out-of-the-box support (p23, §4.3.1; p18, §3.2)

**The paper says:** "Even interim solutions enabled by FIPS 203 (ML-KEM) or hybrid mode for encryption-in-transit protocols are not yet supported by out-of-the-box products." And: "For example, OpenSSH version 10 may have its cryptographic library replaced to support PQC out of the box, but for versions 9 and below, one needs to compile and build with PQC module replacement oneself." Section 3.2 says well-packaged applications are rare and that organizations may need to compile or build applications themselves.

**Problem.** The general statement on p23 was wrong when published, and the same page says hybrid TLS key exchange "is being deployed at Internet scale". OpenSSH has used a post-quantum hybrid by default "since release 9.0 (April 2022)" and made mlkem768x25519-sha256 "the new default scheme in OpenSSH 10.0 (April 2025)" ([OpenSSH: post-quantum cryptography](https://www.openssh.com/pq.html); [release notes](https://www.openssh.com/releasenotes.html): 9.0 released 2022-04-08, 9.9 on 2024-09-19, 10.0 on 2025-04-09). No library replacement is needed. OpenSSL 3.5.0 (April 8, 2025) added "Support for PQC algorithms (ML-KEM, ML-DSA and SLH-DSA)" and changed its default TLS key shares to offer X25519MLKEM768 ([OpenSSL 3.5 release notes](https://openssl-library.org/news/openssl-3.5-notes/)). Chrome moved from Kyber to ML-KEM in Chrome 131 ([Google Security Blog, September 2024](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html)). These are counterexamples to the categorical claim. They do not show how many packaged enterprise applications support PQC, which is what §3.2 is about; this review has no data on that either.

**Suggested correction:** "Hybrid key exchange is available in mainstream software. OpenSSH has used a post-quantum hybrid by default since version 9.0 (2022), and mlkem768x25519-sha256 since 10.0 (2025). OpenSSL 3.5 (2025) supports ML-KEM, ML-DSA and SLH-DSA and offers X25519MLKEM768 by default. Major browsers negotiate hybrid ML-KEM. Gaps remain in what organizations run: older versions, appliances, embedded systems, packaged applications, PQC signatures and PKI." Section 3.2 should say where building one's own software is still needed, rather than imply it is the usual case.

### 5. Keys at rest (p22, §4.3.1)

**The paper says:** encryption keys "are ultimately protected by public key encryption using providers' certificates", and "Mitigation requires the providers' certificates to be quantum-safe and the KMS and HSMs to use PQC algorithms."

**Problem.** Key hierarchies inside KMSs and HSMs are often symmetric all the way to the root. For example, AWS KMS wraps its HSM backing keys with "A 256-bit AES-GCM key only in memory of an HSM" ([AWS KMS cryptographic details: key hierarchy](https://docs.aws.amazon.com/kms/latest/cryptographic-details/key-hierarchy.html)). Where that is so, public-key cryptography appears around the hierarchy: TLS connections to the KMS, importing or exporting wrapped keys, and replication between HSMs. Those uses need PQC; a strong symmetric root does not. Other products may differ, so the order of migration should follow each product's actual wrapping and trust dependencies. The paragraph cites Mosca [23] for its sequencing point, and that article does not discuss key hierarchies.

**Suggested correction:** "Data at rest is typically protected by symmetric encryption, and KMS and HSM key hierarchies are often symmetric too. Quantum exposure comes where public-key cryptography is used: TLS connections to the KMS, wrapped key import and export, key replication between HSMs, and any root or key-encryption key that is itself RSA or ECC. Find those dependencies for each product and move them to PQC or hybrid mechanisms, roots first."

### 6. Fragmentation (p12, §2.3; p15, §2.6.1)

**The paper says:** "This forces network packets to be fragmented." And: "Furthermore, security best practices include dropping fragmented packets by network devices and firewalls." Among the mitigations on p15: "TLS record size limits".

**Problem.** TLS and SSH run over TCP, which splits a large handshake message into several segments. That is not IP fragmentation, and firewalls do not drop ordinary TCP segments. With X25519MLKEM768, the client's key share is 1,216 bytes and the server's 1,120 bytes ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024); ML-KEM-768 sizes from [FIPS 203](https://doi.org/10.6028/NIST.FIPS.203)), so the ClientHello often needs two segments. The real failures are middleboxes that assume a ClientHello fits in one packet, which p14 describes correctly ("fragmentation or segmentation that some middleboxes or network devices do not handle correctly"). Over UDP each protocol differs. QUIC forbids IP fragmentation of its packets ([RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) §14) and spreads a large ClientHello across several packets. DTLS fragments handshake messages itself ([RFC 9147](https://www.rfc-editor.org/rfc/rfc9147) §5.5). IKEv2's own fragmentation ([RFC 7383](https://www.rfc-editor.org/rfc/rfc7383)) cannot cover the first exchange, IKE_SA_INIT, so large post-quantum key exchanges are carried in later exchanges ([RFC 9370](https://www.rfc-editor.org/rfc/rfc9370), [RFC 9242](https://www.rfc-editor.org/rfc/rfc9242)). The record size limit applies to "records that are created when encoding application data and the protected handshake message" ([RFC 8449](https://www.rfc-editor.org/rfc/rfc8449) §4). It can affect how later handshake messages such as certificates are split into records, but it does not reduce the total handshake size and cannot shrink the unprotected ClientHello.

**Suggested correction:** "Larger PQC keys can push handshake messages past a single packet. Over TCP (TLS, SSH) the message is split into several segments, and some middleboxes that expect a ClientHello in one packet fail. Over UDP, QUIC and DTLS split handshake messages themselves, and IKEv2 carries large post-quantum key exchanges in an intermediate exchange (RFC 9242, RFC 9370) because the first exchange cannot be fragmented. Test real paths, including middleboxes, before enabling PQC by default." On p15, explain that the TLS record size limit does not reduce handshake size or help with the ClientHello, or drop it.

### 7. Cryptography bill of materials (p21, §4.1)

**The paper says:** "Many advocate organizations to purchase a new type of tool called a cryptography bill of materials (CBOM)", and "CBOMs go against the trend of offloading lower layer technical responsibilities to cloud service providers and distract organizations' focus on their data."

**Problem.** A CBOM is an inventory, not a tool to buy. CycloneDX lists it alongside SBOM and HBOM as a kind of bill of materials and defines a format for it ([CycloneDX: CBOM](https://cyclonedx.org/capabilities/cbom/)). Scanners, build systems and providers can all supply the data. The argument against it treats the inventory and the products that produce one as the same thing.

**Suggested correction:** "A cryptography bill of materials (CBOM) records a cryptographic inventory in a form that can be exchanged and compared; CycloneDX defines one format. Organizations can start from what they already have: configuration management databases, cloud configuration and information from their providers, and add discovery tools where those leave gaps."

### 8. "NIST PQC candidates" and PKCS #11 (p19, §3.3)

**The paper says:** organizations "should prioritize solutions that adhere to open standards (e.g., KMIP, PKCS#11 v3.2(draft), NIST PQC candidates)".

**Problem.** Candidates are not standards and are not meant for production; the finalized standards are FIPS 203, 204 and 205, published in August 2024, as the paper says on p9. And PKCS #11 v3.2 was approved as an OASIS Standard on June 3, 2026 ([OASIS PKCS #11 v3.2](https://docs.oasis-open.org/pkcs11/pkcs11-spec/v3.2/os/pkcs11-spec-v3.2-os.html)), before the paper's release.

**Suggested correction:** "… open standards (e.g., KMIP, PKCS #11 v3.2, and NIST FIPS 203, 204 and 205)".

### 9. CCM STA-06 (p24, §4.4)

**The paper says:** "Following CSA CCM control STA-06 on supply-chain management, one should periodically review their cloud providers' progress on PQC migration."

**Problem.** STA-06 is "SSRM Control Implementation" in CCM 4.0 and "SSRM Documentation Review" in CCM 4.1. Supply chain risk management is STA-08 in CCM 4.0 and STA-10 in CCM 4.1 ("Are risk factors associated with supply chain relationships periodically reviewed?"). A periodic review of providers' governance is STA-13 in 4.0 and STA-15 in 4.1, "Supply Chain Governance Review". Control titles and assessment questions are from the CCM 4.0 and 4.1 releases ([CCM v4.1](https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1)), retrieved through the CSA MCP server on December 8, 2026. The paper does not say which CCM version it uses.

**Suggested correction:** "Following CSA CCM control STA-08 (Supply Chain Risk Management) in CCM 4.0, STA-10 in CCM 4.1, …". STA-08 matches the paper's wording best. STA-13 (4.0) and STA-15 (4.1), "Supply Chain Governance Review", also fit if the point is the periodic review.

### 10. Standards described as drafts (p8, §1; p23, §4.3.1; p31, reference [9])

**The paper says:** TLS, SSH and IKEv2 "are still undergoing updates within the Internet Engineering Task Force (IETF) to incorporate PQC mechanisms through hybrid- and migration-ready draft specifications"; "PQC digital signatures and full PKI integration remain under active standardization". Reference [9] is revision 16 of the TLS hybrid design draft.

**Problem.** Partly outdated at release. Before August 19, 2026, the IETF had published the TLS ECDHE/ML-KEM hybrid groups as a Standards Track RFC ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024), August 10, 2026), the TLS hybrid design that replaced reference [9] ([RFC 9954](https://www.rfc-editor.org/rfc/rfc9954), Informational, July 2026), the IKEv2 framework for multiple key exchanges ([RFC 9370](https://www.rfc-editor.org/rfc/rfc9370), Standards Track, 2023), and the SSH hybrid with Streamlined NTRU Prime ([RFC 9941](https://www.rfc-editor.org/rfc/rfc9941), Informational, April 2026). The IKEv2 ML-KEM specification was still a draft. For PKI, X.509 identifiers for ML-DSA ([RFC 9881](https://www.rfc-editor.org/rfc/rfc9881), October 2025) and SLH-DSA ([RFC 9909](https://www.rfc-editor.org/rfc/rfc9909), December 2025) were published, so "full PKI integration" still in progress is fair, but the building blocks were not drafts. (Later: composite ML-DSA certificates were published as [RFC 10073](https://www.rfc-editor.org/rfc/rfc10073) in November 2026.)

**Suggested correction:** "The IETF has published hybrid key exchange for TLS 1.3 (RFC 10024; design in RFC 9954), a framework for additional key exchanges in IKEv2 (RFC 9370), an SSH hybrid (RFC 9941), and certificate identifiers for ML-DSA (RFC 9881) and SLH-DSA (RFC 9909). ML-KEM for IKEv2, composite certificates and public web PKI are still being standardized." Cite RFC 9954 in place of reference [9].

### 11. Compliance timelines (p9–10, §1.3)

**The paper says:** the NSA "has already issued timelines for transitioning to quantum-safe algorithms in national security systems [3]", and organizations that wait "may find themselves scrambling to mitigate quantum risk and meet compliance requirements once formal timelines are established".

**Problem.** Reference [3] is a NIST report and does not mention NSA or CNSA; NSA's timelines are in CNSA 2.0. The paper also does not mention the main U.S. federal requirement in force at release: on June 24, 2026, [OMB Memorandum M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf) required covered federal agencies to submit migration plans "no later than 120 days from the date of this memorandum" and to reduce risk "as feasible by December 31, 2030". The warning about timelines yet to come is fair for organizations outside those mandates, but the sentence does not say whom it means.

**Suggested correction:** "In the U.S., NSA's CNSA 2.0 sets timelines for national security systems, and OMB Memorandum M-26-15 (June 2026) requires federal agencies to plan their migrations." And: "Organizations outside those mandates may face similar requirements through customers, contracts and regulators."

### 12. Provider and product tables (Table 6, p24; text and Table 7, p25–26)

**The paper says:** Table 6 lists Google Cloud's ML-DSA and SLH-DSA in Cloud KMS as "Preview" and AWS as available in "All regions except China". Table 7 lists SafeLogic CryptoComply as a "FIPS 140-3-validated TLS module" for ML-KEM, places OpenSSH under Open Quantum Safe, and names algorithms as "Kyber (ML-KEM)" and "ML-KEM (Kyber-768 hybrid TLS)". Footnote 5 says "Signal's PQXDH using ML-KEM".

**Problem.** Several entries were wrong or outdated at release:

- **Google Cloud KMS** made its PQC signing algorithms (ML-DSA-44, ML-DSA-65 and SLH-DSA variants among them) "in General Availability" on July 16, 2026 ([Cloud KMS release notes](https://docs.cloud.google.com/kms/docs/release-notes)).
- **AWS Private CA** ML-DSA support "is available in all commercial AWS Regions, the AWS GovCloud (US) Regions, and the China Regions" ([AWS, November 2025](https://aws.amazon.com/about-aws/whats-new/2025/11/aws-private-ca-post-quantum-digital-certificates/)). One region rule for several AWS services does not fit.
- **SafeLogic.** The NIST record for CryptoComply PQ TLS is an algorithm certificate, A6563, for ML-KEM key generation and encapsulation ([NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/details?product=19278)). No FIPS 140-3 module validation covering ML-KEM was found for it. Algorithm testing (CAVP) and module validation (CMVP) are different things; the table should say which component and which operations each validation covers.
- **OpenSSH and Open Quantum Safe.** Upstream OpenSSH has its own hybrid key exchange (finding 4). Open Quantum Safe maintains an experimental OpenSSH fork, separate from upstream, and says of its library: "WE DO NOT CURRENTLY RECOMMEND RELYING ON THIS LIBRARY IN A PRODUCTION ENVIRONMENT" ([liboqs](https://github.com/open-quantum-safe/liboqs)). The table should separate the OQS OpenSSL provider, the OQS OpenSSH fork and upstream OpenSSH.
- **Kyber and ML-KEM** do not interoperate: "The changes to the final version of ML-KEM make it incompatible with the previously deployed version of Kyber" ([Google Security Blog](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html)), so "Kyber (ML-KEM)" and "ML-KEM (Kyber-768 hybrid TLS)" each name two different things. Signal launched PQXDH with CRYSTALS-Kyber-1024 ([Signal, September 2023](https://signal.org/blog/pqxdh/)); its specification leaves the KEM as a parameter, with Kyber-1024 as the example ([PQXDH](https://signal.org/docs/specifications/pqxdh/) §2.1). Apple PQ3 launched with "Kyber-1024" and Kyber-768 ([Apple Security Research, February 2024](https://security.apple.com/blog/imessage-pq3/)), and the Secure Enclave is documented as generating the P-256 signing key. IBM's "CRYSTALS (Kyber/Dilithium)" is a pre-standard name too. (FrodoKEM, listed for Microsoft, is a separate algorithm, standardized by ISO in 2026 under that name.)
- **The sentence before Table 7** says "The listed algorithms (ML-KEM, ML-DSA, SLH-DSA) correspond to NIST FIPS 203–205 standards", but several rows name the Kyber and Dilithium drafts, which do not.

**Suggested correction:** give each row the feature, service, region scope, algorithm version (Kyber draft or ML-KEM) and status, with the date checked; separate algorithm certificates from module validations; point OpenSSH to upstream and mark Open Quantum Safe as for testing and prototyping; and for messaging apps, give the deployed algorithm and the date it was confirmed.

## Overclaims and unclear statements

### 13. AES-256 and SHA-384/512 as "best practice" (p11, §2.2; p6)

**The paper says:** "As a post-quantum migration best practice, organizations should transition from AES-128 to AES-256 for symmetric encryption at rest and in transit, and from SHA-256 to SHA-384 or SHA-512 for collision-resistant hashing". The same paragraph says hash functions such as SHA-256 "can continue to be used for typical applications".

**Problem.** The recommendation is presented as general migration practice, and its source [3] does not support that. NIST says: "NIST does not expect to need to transition away from these standards as part of the PQC migration", and all approved symmetric primitives with "at least 128 bits of classical security" are believed to meet its lowest post-quantum category ([NIST IR 8547 ipd](https://doi.org/10.6028/NIST.IR.8547.ipd) §2.1, §4.1.3; the same text is in the [final report](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), October 2026). AES-256 is a reasonable extra margin, and some profiles require it for their scope, such as NSA's CNSA 2.0, which also requires SHA-384 or SHA-512. It is not a general requirement and should not compete with public-key migration for effort. The symmetric options at the 112-bit level do need replacing: NIST allows them for new protection through 2030 and only for processing existing data after that.

**Suggested correction:** "NIST does not expect to transition away from its existing symmetric standards: AES-128 and SHA-256 remain acceptable. The 112-bit options may not be used to protect new data after 2030. Some profiles, such as CNSA 2.0 for national security systems, require AES-256 and SHA-384 or SHA-512. Organizations that want extra margin may standardize on AES-256 where it is cheap to do so, but public-key migration comes first."

### 14. Performance (p10, §2.1; p17, §3.1 and Table 4; p20, §3.4)

**The paper says:** PQC causes "longer key generation, signature verification, and ciphertext decryption times"; PQC algorithms "require larger key sizes and more computational resources than classical algorithms", causing "latency in encryption/decryption operations"; key rotation must change because of "PQC's computational demands".

**Problem.** Partly wrong. A measurement made after the paper's release, with OpenSSL 4.1.0 (October 2026) on an Apple M4 (`openssl speed -seconds 1 -mr`, operations per second), shows:

| Algorithm | Key generation | Encapsulate / sign | Decapsulate / verify |
|---|---|---|---|
| ML-KEM-768 | 42,371 | 64,352 | 40,963 |
| RSA-2048 (as a KEM) | 34 | 104,399 | 3,000 |
| X25519 (one key agreement) | | 53,715 | |
| ML-DSA-65 | 13,141 | 3,093 | 15,813 |
| ECDSA P-256 | | 89,356 | 29,993 |
| RSA-2048 (signature) | 38 | 3,044 | 116,008 |

ML-KEM key generation and decapsulation are far faster than RSA's; RSA encapsulation is faster than ML-KEM's. ML-KEM's per-operation cost is of the same order as one X25519 key agreement. So "longer key generation" and "decryption times" are wrong for key establishment against RSA. The claim is right for signatures: ML-DSA signs more slowly than ECDSA and verifies more slowly than RSA. SLH-DSA is slower still (315 signatures per second for SLH-DSA-SHA2-128f). Bulk encryption is symmetric and does not change. The main cost of ML-KEM and ML-DSA is size. Results differ on HSMs and constrained devices, which this measurement does not cover. The same algorithms were available in OpenSSL 3.5 (April 2025), but this review did not measure that version.

**Suggested correction:** "The main cost of ML-KEM and ML-DSA is size: larger keys, ciphertexts and signatures. ML-KEM key generation and decapsulation are much faster than RSA's, and its cost is comparable to elliptic-curve key exchange. ML-DSA signing and verification cost more than ECDSA, and SLH-DSA signing is much slower. Bulk encryption is unaffected. Measure the effect on your own handshakes, HSMs and devices before changing rotation schedules."

### 15. Randomness (p11, §2.2; p17, Table 4)

**The paper says:** "New PQC primitives, such as lattice-based schemes, would demand extensive randomness"; Table 4 lists "High-entropy requirements" for PQC key generation.

**Problem.** The amounts are small. ML-KEM key generation draws two 32-byte values from an approved random bit generator, d and z ([FIPS 203](https://doi.org/10.6028/NIST.FIPS.203), Algorithm 19); z is kept in the decapsulation key for implicit rejection. ML-KEM encapsulation draws one more 32-byte value. ML-DSA key generation draws one "256-bit (32-byte) random seed" ([FIPS 204](https://doi.org/10.6028/NIST.FIPS.204), Algorithm 1), and its default hedged signing draws 32 bytes per signature. Both expand seeds internally. What matters, as for classical keys, is an approved random bit generator at the required security strength.

**Suggested correction:** "Key generation and some operations need an approved random bit generator at the required security strength, as today. ML-KEM draws 64 bytes for key generation and 32 bytes for each encapsulation; ML-DSA draws 32 bytes for key generation and, in its default hedged mode, 32 bytes per signature. Both expand these seeds internally."

### 16. Downgrade "by a malicious actor" (p8, §1; Table 3, p14; p15, §2.6.3)

**The paper says:** "hybrid TLS handshakes that combine classical and PQC algorithms may be forced back to classical-only negotiation by a malicious actor"; "TLS stacks may silently fall back to classical RSA/ECC algorithms when PQC or hybrid cipher suites are not recognized". Table 3 lists "Hybrid cipher suites" as a mitigation and "TLS-based protocols such as QUIC, SSH".

**Problem.** The risk is real but sits in fallback policy, not in the handshake itself. In TLS 1.3 the offered and chosen groups are part of the handshake transcript ([RFC 9846](https://www.rfc-editor.org/rfc/rfc9846) §4.1), which both sides confirm in their Finished messages and which the server signs in certificate-authenticated handshakes (§4.4.3–4.4.4). An attacker who edits the negotiation breaks the handshake unless they can break its authentication in real time. An attacker can force classical-only key exchange only if an endpoint allows it: a client that retries without PQC after a failed attempt, a server or proxy that accepts classical-only groups, or TLS terminated at an intermediary that uses classical cryptography onward. Logging catches a downgrade after the session is set up; only policy applied to every attempt prevents it. In TLS 1.3, hybrids are key exchange groups, not cipher suites. SSH is not TLS-based; it has its own key exchange.

**Suggested correction:** "During migration, endpoints that support both classical and hybrid key exchange may end up using classical-only key exchange, and an attacker can cause this by blocking hybrid attempts if a client retries without PQC or a server or proxy accepts classical groups. TLS 1.3 protects the negotiation within a handshake, so the defence is fallback policy. Decide where classical-only connections are allowed, enforce it on every attempt, log the negotiated group, and fail closed where quantum resistance is required." Replace "hybrid cipher suites" with "hybrid key exchange groups", and list SSH separately from TLS-based protocols.

### 17. Dual-stack is not a hybrid (p20, §3.4)

**The paper says:** "A hybrid (dual-stack) approach, where both legacy and PQC algorithms coexist, becomes necessary during transition phases [24]".

**Problem.** A hybrid scheme combines components that "operate on the same input message", designed so that breaking it requires "successful breaking of all component algorithms" ([RFC 9794](https://www.rfc-editor.org/rfc/rfc9794) §2). Supporting classical and PQC algorithms side by side is not that: each connection may still use classical cryptography alone. The paper uses the terms correctly elsewhere: p23 describes parallel certificate chains as "separate classical and PQC trust paths". Reference [24], an IKEv2 extension, does not say dual-stack operation is necessary.

**Suggested correction:** "During transition, systems will support both classical and PQC algorithms (dual-stack). That is not the same as a hybrid, which combines both in one operation; with dual support, each connection may use either. Decide for each boundary which combinations are acceptable." On p14, where the paper recommends parallel certificate chains for interoperability, add that each relying party's acceptance policy decides whether a classical-only chain is still accepted.

### 18. Certificate parsing failures (p8, §1)

**The paper says:** "Legacy certificate parsing and validation routines may fail when encountering PQC artifacts, enabling attackers to bypass validation or inject fraudulent certificates".

**Problem.** The paper gives no example or source for failure turning into acceptance. A validator "MUST reject the certificate if it encounters a critical extension it does not recognize" ([RFC 5280](https://www.rfc-editor.org/rfc/rfc5280) §4.2), and a signature it cannot verify fails validation. The expected effect of a parser that does not understand PQC is an outage: rejected certificates and failed handshakes. A bypass would need a separate fail-open bug or policy. (The measurements the paper cites in [5] tested servers receiving post-quantum key shares in the ClientHello, not certificate parsing, so they do not bear on this either way.)

**Suggested correction:** "Legacy certificate parsing and validation routines may fail when they encounter PQC artifacts, causing rejected certificates and failed connections. Test fallback paths so that a validation failure cannot become acceptance."

### 19. Re-encrypting and re-signing (p27, §5.3)

**The paper says:** "This includes periodically re-encrypting or re-signing stored data, backups, and immutable logs to mitigate 'store now, decrypt later' risks".

**Problem.** Re-encrypting stored data cannot protect copies an adversary already captured, and symmetric encryption at rest is not the "store now, decrypt later" target. What helps is re-wrapping data keys that were wrapped with RSA or ECC, and retiring the old wrapped copies, before they are captured. For signed logs and archives, the original signature and its validation material should be kept, and new evidence added beside them rather than replacing them: an additional PQC signature, or a renewed timestamp or evidence record ([RFC 4998](https://www.rfc-editor.org/rfc/rfc4998)). A timestamp proves the data existed at a time; it does not by itself prove who signed it. Renewal has to happen while the earlier evidence is still trustworthy.

**Suggested correction:** "This includes re-wrapping data encryption keys that are protected by classical public-key mechanisms, and retiring the old wrapped copies. For signed archives and logs, keep the original signatures and validation data, and add PQC signatures or renew timestamps or evidence records before classical signatures can be forged. Re-encryption does not protect copies that have already been captured."

### 20. "Store now, decrypt later" and integrity (p18, §3.2; p8, §1)

**The paper says:** "Despite the name, the attack is not limited to data confidentiality and also affects data integrity." It describes "Trust Now, Forge Later" as adversaries who "harvest digitally signed artifacts today", "with the intent to retroactively forge or repudiate them".

**Problem.** NIST draws the line the other way: "an authentication system remains secure as long as the cryptographic algorithms and keys used to perform the authentication are secure when the authentication is performed" ([NIST IR 8547 ipd](https://doi.org/10.6028/NIST.IR.8547.ipd) §3.1; the final report says "signatures are not vulnerable to HNDL attacks"). The signature risk is real but different. Once a quantum computer exists, anyone with the public key can forge signatures, so old signatures can no longer be told apart from forgeries unless trusted timestamps or evidence show when they were made. Harvesting signed artifacts is not the step that makes this possible.

**Suggested correction:** "'Store now, decrypt later' is a confidentiality threat. Signatures face a different one: once a quantum computer can derive private keys from public keys, classical signatures can be forged, and old signatures can only be relied on if trusted timestamps or evidence records show when they were made. Migrating signatures is urgent because it takes longer and involves more parties."

### 21. Strength of wording (p8, §1; p25, §5.2)

**The paper says:** "the risk is not theoretical: protocols in transition are actively exposed to exploitation until PQC mechanisms are fully standardized, tested, and deployed"; PQC frameworks "are mathematically resistant to quantum-computer-based attacks".

**Problem.** Of the scenarios on p8, implementation bugs and misconfigured fallback can be exploited now, but the paper gives no evidence of exploitation. Decrypting recorded traffic needs a quantum computer that does not yet exist, as the paper says on p18. PQC algorithms are believed to resist quantum attacks. There is no proof, which is one reason NIST is standardizing a backup KEM, HQC ([NIST IR 8545](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf)).

**Suggested correction:** "The risk starts today: sessions that rely only on classical key exchange can be recorded now and decrypted once a cryptographically relevant quantum computer exists, and implementation and fallback errors during migration can be exploited." And: "are designed to resist known quantum attacks".

### 22. What to inventory (p22–23, §4.3.1)

**The paper says:** "Cryptography is used in three security function areas: encryption in transit, encryption at rest, and non-repudiation."

**Problem.** The paper treats authentication only as part of non-repudiation ("Non-repudiation can be regarded as a form of authentication with long-term value", p23). That misses ordinary peer and origin authentication, a large part of the signature migration: TLS server and client certificates, SSH host and user keys, code and firmware signing, device identity and tokens. NIST's key management guidance distinguishes confidentiality, integrity, authentication, authorization and non-repudiation ([SP 800-57 Part 1 Rev. 5](https://doi.org/10.6028/NIST.SP.800-57pt1r5) §3).

**Suggested correction:** "Inventory cryptography by the service it provides (confidentiality, integrity, authentication, authorization, non-repudiation) and by where it is used (in transit, at rest, in code and devices)."

### 23. Crypto agility (p18, §3.2)

The section uses "crypto agility" for deciding when to migrate, based on three moments in time, and for choosing between waiting and building one's own software. NIST describes crypto agility as "the capabilities needed to replace and adapt cryptographic algorithms in protocols, applications, software, hardware, firmware, and infrastructures while preserving security and ongoing operations" ([NIST CSWP 39 Update 1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final), which superseded the December 2025 edition on June 29, 2026). **Suggested correction:** use NIST's description for crypto agility, and present the timing argument as migration prioritization.

### 24. Governance mappings (p7, Table 1; p22, §4.3)

**The paper says:** "PQC patterns are not yet mapped into governance frameworks, creating accountability gaps", and "Included in CCM are mappings to the controls specified by other relevant frameworks such as CIS, ISO 27001, NIST 800-53 and CSF, and PCI DSS."

**Problem.** Its own footnote 2 on p7 cites CSA's July 2024 *[Quantum-Safe Security Governance with the Cloud Controls Matrix](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix)*, which identifies the CCM controls that apply to quantum-safe security. That is guidance on applicable controls, not a mapping of every PQC pattern, but it means "not yet mapped" overstates the gap. On mappings: CCM 4.0 publishes cross-framework mappings. For CCM 4.1, CSA's release page lists mappings including NIST SP 800-171 and DORA ([CCM v4.1](https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1)), but the CSA MCP server did not yet hold 4.1 mapping data on December 8, 2026, so this review did not check which frameworks each edition maps to. The paper does not say which edition it means.

**Suggested correction:** "Few governance frameworks address PQC directly; CSA's 2024 guide identifies the CCM controls that apply." Name the CCM edition, and the edition whose mappings are meant.

## Citations

### 25. SP 800-208 for key generation (p17, Table 4)

Table 4 cites "NIST SP 800-133 and SP 800-208" for PQC key generation. [SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) "specifies two algorithms … both of which are stateful hash-based signature schemes": LMS and XMSS, with their multi-tree variants. It is relevant to key generation for those schemes, including its rule that their private keys be generated in and not exported from hardware modules, but it does not cover ML-KEM, ML-DSA or SLH-DSA. **Suggested correction:** cite SP 800-133 Rev. 2 with FIPS 203, 204 and 205, and keep SP 800-208 for LMS and XMSS only.

### 26. Round 4 (p18, Table 4)

Table 4 cites "NIST PQC Round 4 outcomes" with reference [26], NIST IR 8413, the 2022 report on the third round. The fourth round ended in March 2025: "NIST has only selected HQC for standardization" ([NIST IR 8545](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf)). Selection is not yet a standard. **Suggested correction:** "(e.g., HQC, selected for standardization in March 2025)", citing IR 8545.

### 27. Other citations that do not support the sentence

| Page | Sentence | Cited | Problem | Suggested source |
|---|---|---|---|---|
| 9 | Kyber and Dilithium "are leading the adoption curve", citing [18, 19] | [18] CAVP, [19] CMVP | Validation program pages; they say nothing about adoption | Deployment measurements, or drop |
| 13 | HSM and KMS support is limited "[11, 12, 13, 22, 25]" | [25] | An abandoned 2023 draft on multi-key X.509 certificates | Drop [25] |
| 15 | Providers expose PQC "through inconsistent interfaces [7, 8]" | [7] RFC 9958 | *Post-Quantum Cryptography for Engineers* does not discuss cloud provider interfaces | Provider documentation, as in Table 6 |
| 15 | X.509 and PKCS#11 "are being extended inconsistently across implementations [4]" | [4] | A draft on TLS-based applications; it does not cover PKCS #11 | Interoperability test results, or drop |
| 18 | "many KMSs, cloud encryption services, and HSMs offer only limited or proprietary support for emerging PQC algorithms [16, 17, 18]" | [16], [17], [18] | NIST algorithm pages (Dilithium, SPHINCS+) and the CAVP page; none describe vendor support | Vendor documentation, or [11], [12], [13], [22] |
| 19 | "Cryptographic modules validated under NIST's CAVP and CMVP"; "NIST SP 800-140 series guidance provides transition procedures for specific scenarios [19, 20]" | [19], [20] | CAVP tests algorithm implementations; CMVP validates modules. SP 800-140 is the set of derived test requirements; module update scenarios are in the [CMVP FIPS 140-3 Management Manual](https://csrc.nist.gov/projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual). [20] is RFC 9794, hybrid terminology | CMVP Management Manual |
| 20 | Dual-stack "becomes necessary during transition phases [24]" | [24] RFC 9370 | An IKEv2 extension; it sets no enterprise requirement | Drop, or cite RFC 9794 for terms |
| 22 | Root-key sequencing risk "[23]" | [23] Mosca 2018 | About migration timing, not key hierarchies | None needed, or KMS vendor documentation |

### 28. References [4], [9] and [25] (p31–32)

- **[4]** gives "Reddy, T., & Tschofenig, H. (2024, July 15)" and "(Internet-Draft, Version 04)", with a link to draft-ietf-uta-pqc-app. No revision matches. The individual draft's revision 03 is dated June 4, 2024 and revision 04 December 18, 2024. The working group draft started on September 18, 2025, and was at revision 03 (July 4, 2026) when the paper was released ([IETF Datatracker](https://datatracker.ietf.org/doc/draft-ietf-uta-pqc-app/)). Reference [10] is the same document's individual revision 08. **Correction:** cite draft-ietf-uta-pqc-app-03 once, and drop the duplicate.
- **[9]** is draft-ietf-tls-hybrid-design revision 16. It was published as [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954) in July 2026. **Correction:** cite RFC 9954.
- **[25]** is draft-truskovsky-lamps-pq-hybrid-x509. Its final revision is a tombstone: "This draft is no longer being pursued at the IETF", with a variant adopted by ITU-T ([revision 02](https://datatracker.ietf.org/doc/html/draft-truskovsky-lamps-pq-hybrid-x509-02)). **Correction:** remove it, or replace it with a current source for the certificate construction being discussed, such as RFC 10073 for composite ML-DSA certificates.

## Minor and editorial

### 29. Selections and standards (p9, p10)

- p9: "In 2022, NIST announced its initial selections, CRYSTALS-Kyber for key establishment and CRYSTALS-Dilithium for digital signatures." NIST "selected four of the third-round candidates for standardization", including Falcon and SPHINCS+ ([NIST IR 8413](https://doi.org/10.6028/NIST.IR.8413)). **Correction:** list all four.
- p10: "Organizations that wait until standards are finalized may find themselves scrambling". The paper says on p9 that the first algorithm standards were finalized in August 2024 and that more are expected, so the sentence needs to say which standards it means. **Correction:** "Organizations that wait for every protocol and product standard …".

### 30. An apparent editorial note (p29, §6.1)

The roadmap bullet ends: "Adding an executive-level decision framework would enhance strategic planning value". It reads as an editorial note, such as a reviewer's suggestion to the authors, left in the published paper; the published text does not show who wrote it. **Correction:** remove the sentence, or add the framework.

### 31. Small corrections

- **p6:** symmetric algorithms "(e.g., AES-256)" and hash functions "can remain viable with modest key-size increases". AES-256 already uses the largest AES key, and SHA-256 has no key. **Correction:** "(e.g., AES) and hash functions (e.g., SHA-256) remain viable".
- **p11:** "AES-256 or higher remains secure". AES has no key size above 256 bits ([FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)). **Correction:** "AES-128 and above remain secure".
- **p12, Table 2:** the RSA-2048 private key is given as 256 bytes, which is the modulus size; a stored RSA private key is much larger. The ECDSA P-256 signature is given as 64 bytes, the raw encoding used in JWS ([RFC 7518](https://www.rfc-editor.org/rfc/rfc7518) §3.4); TLS and X.509 carry it DER-encoded, usually 70–72 bytes. **Correction:** state the representation for each row, and the source table.
- **p33, glossary:** "CCM2: Cloud Controls Matrix version 2" is not used in the text, and the controls cited (CEK-09, STA-06) are CCM 4 identifiers. "KSM: Key Security Module (sometimes also Key Management System)" does not match the paper's own term, KMS. **Correction:** name the CCM version where controls are cited, drop "CCM2", and define KMS as key management system.

## Checked and found correct

- Table 2's sizes (p12) for ML-DSA-44, -65 and -87 and SLH-DSA-256f match FIPS 204 and FIPS 205. ML-KEM-1024's 1,568-byte public key (p11) matches FIPS 203.
- FIPS 203, 204 and 205 published in August 2024 (p9); RFC 9958, RFC 9794 and RFC 9370 as cited; the EU *Coordinated Implementation Roadmap* published June 23, 2025. (The paper attributes it to the European Commission; the Commission says the EU Member States issued it with the Commission's support, through the NIS Cooperation Group.)
- The CCM CEK-09 wording (p22) matches CCM 4.0 and 4.1.
- Citing the initial public draft of NIST IR 8547 was right at release: the final report came later, in October 2026.
- Thales shipped ML-KEM and ML-DSA in Luna HSM firmware 7.9, and the paper rightly separates available features from formal validation (p13).
- Re-wrapping data keys under an ML-KEM-derived key-encryption key (p29) is a valid construction, given a specified key derivation and wrapping method.
- Prioritizing the root of the key hierarchy, timestamp authority migration, archive validation and the warning about sequencing outages (p22–23, p30) hold, with the cautions in [What CSA has said that still holds](../csa-guidance-still-current.md).

## Not verified

- Table 6's entries for Microsoft Azure, Oracle and IBM Cloud, as of August 2026.
- Which products in Table 7 use which library: Cloudflare products and CIRCL, Google Cloud KMS and BoringSSL, AWS HSMs and the PQ Code Package, DocuSign and DigiCert TrustCore.
- FN-DSA's sizes in Table 2. FIPS 206 was still in development, so there was no final FN-DSA encoding to compare with; the sizes match the Falcon submission.
- Which KEM Signal and Apple deployed as of August 2026.
- The paper's prevalence statements ("rare", "most", "the majority of applications"), which give no data.

## Considered and not included

Points raised during the review that were left out, with the reason:

- Key portability (p6, p19, p29) conflicts with stateful hash-based signatures, whose private keys must not be exported (SP 800-208). True, but narrow: it applies only to LMS and XMSS.
- Continuous validation (p27) goes beyond CCM CEK-09's annual minimum. CEK-09 itself prefers continuous auditing, so this is not a contradiction.
- Dual control "for key generation and rotation" (p28) is impractical for automatically generated keys, and cross-border key residency (p30) does not in itself make an organization compliant with GDPR or HIPAA. These are judgment calls about scope, not errors.

## Method

1. **Two independent reads.** Claude (Anthropic) read the full paper, and OpenAI Codex ran a separate read-only review without being told the earlier findings. Each reviewer's findings were checked against a primary source before being included; where they disagreed, both readings are given (finding 9). Codex then reviewed this document adversarially against the paper and the sources, and the findings that held were corrected.
2. **Primary sources.** Standards (FIPS 197, 203 and 204; SP 800-57 Part 1, SP 800-208; NIST IR 8413, IR 8545, IR 8547 draft and final; CSWP 39 Update 1), RFCs (4998, 5280, 7383, 7518, 8449, 9000, 9147, 9242, 9370, 9794, 9846, 9881, 9909, 9941, 9954, 9958, 10024, 10073), IETF Datatracker records, CCM control titles and assessment questions from the CSA MCP server, OMB M-26-15, OASIS PKCS #11 v3.2, the NIST CAVP record, and vendor and project documentation (OpenSSH, OpenSSL, Google, Apple, Signal, Open Quantum Safe, AWS, CycloneDX). Sources were retrieved on December 8, 2026 and searched for the passages quoted above.
3. **Measurement.** `openssl speed -seconds 1 -mr ML-KEM-768 ML-KEM-1024 ecdhx25519 ecdhp256 rsa2048` and `openssl speed -seconds 1 -mr ML-DSA-44 ML-DSA-65 ecdsap256 SLH-DSA-SHA2-128f`, with OpenSSL 4.1.0 (released October 23, 2026, after the paper) on an Apple M4. Absolute numbers vary by machine and build; the ratios are the point.
4. **Dates.** Each claim was judged against what was true on August 19, 2026, the release date. Later sources are marked as such.

Tracked in [issue #83](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/83).
