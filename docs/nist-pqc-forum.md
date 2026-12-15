# The NIST pqc-forum: 184 threads, 2016–2026

Collected December 15, 2026, for [#145](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/145). The pqc-forum is the public discussion list NIST runs for its post-quantum cryptography standardization. Submitters, cryptanalysts, implementers and NIST staff argue there about attacks, parameters, patents and the wording of the standards. Its companions are the [Hacker News note](hacker-news-threads.md), which records what the public asks, and the [IETF note](ietf-mailing-lists.md), which records how the protocols are being built.

This note shows **what participants said**, not what is true or what NIST decided. A thread can end before a decision, and later documents can change it. Each summary says only what its thread states. For corrections with sources, see the [misconceptions catalog](misconceptions.md).

**No one is named.** The archive is public, but this project doesn't write about specific people. Participants are described by role where the thread makes it clear: a NIST representative, a submission team, an implementer. Mathematical objects named after people, such as Goppa codes and Merkle trees, keep their names.

## Method

- **Finding threads.** The forum's Google Groups archive listed 1,342 threads (6,731 messages) on December 15, 2026. The list pages were read in a browser, recording only each thread's identifier, title, message count and last-activity date. The 184 threads with at least 10 messages were kept: 3,884 messages. All are about post-quantum cryptography, so none were dropped as off-topic.
- **Collecting.** Each thread's page was fetched as plain HTML, four seconds apart, as the site's robots.txt allows. Two long threads were shown only in part: 96 of 122 messages, and 100 of 118. The rest load only in an interactive browser and weren't collected, so 3,840 messages were. For each message, only the date, the archive link and the text were kept. Quoted text and email addresses were stripped, and each sender was replaced with a pseudonym that holds within one thread.
- **What position and counts mean.** The archive shows threads as flat lists, with no reply structure and no votes. A stand-out message is cited by its position among the collected messages ("message 12 of 55"), which says nothing about agreement. In the two partial threads, "message 98 of 100" means the 98th of the 100 messages collected. Participant counts are distinct senders among the collected messages.
- **Drafting.** Each thread became a digest: the opening message, then the later messages in date order.
  - The collected text of 159 threads, before any shortening, was under 8,000 words. Every message went in, each cut to 350 words.
  - For the 25 threads over 8,000 words, which include some short threads with very long messages, the digest kept:
    - messages signed by the NIST team;
    - the ten longest messages;
    - the last three messages;
    - the earliest of the rest at 60 words each, until the budget ran out.

  For these threads, which include the two shown only in part, the outcome line is headed "Outcome in the digest": it covers only the messages kept. Every summary rests on excerpts of at most 350 words per message, so a statement that something is absent means absent from those excerpts. OpenAI Codex drafted each section from its digest, with these rules: paraphrase, attribute every argument, name no one, report an outcome only if the thread states it, and use at most one quotation of 12 words or fewer per thread.
- **Checking.** Claude, which directed the research, checked every section with a script:
  - each heading links its thread;
  - the message, participant and date counts match the data;
  - each of the 372 linked messages is in its thread, at the stated position;
  - no quotation runs over 12 words;
  - no participant's name appears. This was checked against the names of the senders and addressees in the collected threads, which are held locally and not published.

  Claude also reviewed every unusual capitalized word in the drafts for names. Two collection bugs were found and fixed before drafting:
  - quoted-text removal had dropped replies that Gmail places inside the quote block;
  - the sender pseudonyms didn't group a sender's messages together.

  No person has reviewed the summaries.
- **Logged.** Every thread and every linked message is recorded in the [research log](../data/research-log/README.md).

Limits:
- These discussions were selected by message count on a technical standards list. They cannot show how common a view is among adopters.
- Threads with fewer than 10 messages, including many short NIST announcements, aren't covered.
- The outcome lines report only what a thread says, not what NIST did afterwards.

## Across the threads

### Volume

Collected messages in the 184 threads, by the year each thread started:

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Threads | 2 | 10 | 15 | 12 | 11 | 12 | 21 | 30 | 36 | 13 | 22 |
| Messages | 29 | 158 | 199 | 217 | 207 | 289 | 483 | 585 | 750 | 343 | 580 |

The busiest years, 2023 and 2024, cover NIST's draft and final standards (FIPS 203, 204 and 205) and the first round of additional signatures. 2026 brought attacks on candidates in that process, and on Classic McEliece.

### Largest threads

| Thread | Started | Messages | Participants |
|---|---|---|---|
| [Reported quasipolynomial attacks on Classic McEliece](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2kfyUnLObWQ) | 2026-08 | 100 of 118 | 19 |
| [Comparing Kyber-512 security estimates with AES-128](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W2VOzy0wz_E) | 2023-10 | 96 of 122 | 25 |
| [Additional SLH-DSA parameter sets for fewer signatures per key](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vtMTuE_3u-0) | 2025-03 | 87 | 27 |
| [NIST's third-round candidates for additional digital signatures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LXoTAe5AN78) | 2026-05 | 55 | 23 |
| [NIST's first PQC selections and the fourth-round candidates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk) | 2022-07 | 55 | 20 |
| [Public comments on draft SP 800-227 guidance for KEMs](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lMTIIPu9yDY) | 2025-01 | 52 | 18 |
| [The CNRS patent claim on Kyber and Saber and possible NTRU alternatives](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2Xv0mrF9lVo) | 2021-10 | 50 | 15 |
| [How much cryptanalysis has tested small deterministic rounding?](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJVZFWos-TU) | 2021-12 | 47 | 17 |
| [HAWK key recovery and withdrawal from NIST evaluation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4) | 2026-07 | 45 | 25 |
| [What QROM proofs establish for proposed KEM parameters](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WxRmVPhAENw) | 2017-10 | 44 | 11 |
| [Key export and recovery for stateful signatures under SP 800-208](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/t8SSD639Z0M) | 2024-11 | 42 | 20 |
| [Hertzbleed, SIKE and processor timing](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0) | 2022-06 | 42 | 13 |

### What the arguments are about

- **How strong is Kyber-512?** Two long threads, in 2022–2023 and in 2023, dispute whether Kyber-512, the predecessor of ML-KEM-512, matches AES-128.
  - NIST said Kyber-512 is likely to meet category 1, the AES-128 level, once memory-access costs are counted, which the bit-operation estimates leave out.
  - A critic argued the comparison mixed baselines.
  - The collected messages record no resolution ([parameter choices](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4MBurXr58Rs), [AES-128 comparison](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W2VOzy0wz_E)).
- **Attacks and withdrawals.** Reported attacks on candidates draw some of the longest discussions.
  - HAWK's team withdrew its submission after an AI-assisted key-recovery attack.
  - SIKE drew a side-channel attack ([Hertzbleed](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0)).
  - Classic McEliece drew a reported quasipolynomial attack whose cost model participants disputed in the sampled messages.

  Participants asked repeatedly how far each result reaches. The HAWK researchers, for example, said theirs does not affect Falcon or ML-DSA.
- **Patents.** In 2020–2022, patent claims on lattice techniques (the CNRS patent) were argued at length. NIST's July 2022 announcement described an intended agreement with a patent holder under which implementers and users of the KEM standard would need no separate license from it ([first selections](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk)).
- **Signatures that fit real devices.** Implementers argued from concrete limits:
  - firmware verified within a boot deadline;
  - DNSSEC's message-size limit;
  - aviation links as slow as 2.4 kbps;
  - real-time systems that need worst-case signing times, not averages.

  These arguments run through the additional-signature process and the request for SLH-DSA parameters that allow fewer signatures per key.
- **The details of the standards.** Long threads on FIPS 203–206, SP 800-227 and SP 800-208 discuss both requirements and proposals:
  - **What the published standards require or permit:**
    - seeds as an accepted private-key format for ML-KEM and ML-DSA;
    - prehashing (HashML-DSA) versus signing a digest with pure ML-DSA;
    - implicit rejection in ML-KEM.
  - **Proposals:**
    - whether FN-DSA allows deterministic signing; a NIST representative said the draft permits only randomized signing;
    - a proposed revision of SP 800-208 to allow key export for stateful hash-based signatures.

### Where adopters can go wrong

Each summary ends with questions and confusions that matter to people deploying post-quantum cryptography: 186 in all. 49 match an existing catalog entry. The most common are MC28, "too big and slow to deploy" (11), then MC26, hybrid everywhere or nowhere (5). The other 137 are new to the catalog. These themes recur among them:

- **Reading security numbers.** A security category, a Core-SVP figure or a "bits of security" claim each rests on particular assumptions:
  - which attacks and which cost model;
  - whether memory costs count;
  - one key or many;
  - which version of a scheme.

  A category is a benchmark judged across several such assumptions. Participants repeatedly found two figures being compared that rested on different ones.
- **Reading benchmarks.** Which implementation, which device and which operation were measured? Averages hide rare slow signatures. On the Cortex-M4 one implementer tested, cycle counts gave an order-of-magnitude energy estimate, but measured power varied with the instructions run. A benchmark on one processor doesn't settle whether a scheme fits a smaller one.
- **Prehashing and remote signing.** When a hardware module or remote signer receives only a digest, is it producing HashML-DSA or pure ML-DSA? How does the verifier know which? These questions recur from 2023 to 2025.
- **Seeds and key storage.** Storing a private key as a seed raises its own questions:
  - which algorithm and parameter set the seed belongs to;
  - whether a key may be derived from a shorter master secret;
  - what a successful seed check proves about an imported key.
- **Tests and interoperability.** Two copies of one implementation agreeing proves little. Passing a test vector covers one version, one parameter set and one interface. The same algorithm name has covered different versions over time.
- **Constant time is not the whole story.** Code that runs in constant time can still leak through the processor's clock (Hertzbleed). Memory-safe code isn't constant-time by default, and the compiler and its settings matter.
- **Signing limits and state.** A stateful hash-based signer needs a safe record of which one-time keys it has used, and a plan for when a device fails. Even schemes with a limit on signatures per key need an estimate of total lifetime signatures across every device that shares the key.

## The threads

Newest first within each period. The periods follow NIST's process: the first two evaluation rounds (2016–2019), the third round and the first selections (2020–2022), the draft and final standards (2023–2024), and since then (2025–2026).

### 2025–2026 (35 threads)

#### [Trenza-AV’s three-way hybrid using X25519, ML-KEM and HQC](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EXeFf2xVaWM)
2026-12-04 to 2026-12-14 · 18 messages · 6 participants

**The opening message.** The developer requests criticism of a prototype that combines three key-agreement schemes and requires three signatures to verify. They ask what security the combinations provide and whether HQC justifies roughly 9 KB of additional ciphertext.

**Main positions.**

- Some participants favor retaining a classical component for its security history and low bandwidth cost. Others question its value alongside two post-quantum schemes.
- Participants argue that the key-agreement guarantee depends on how the protocol binds the secrets, ciphertexts and public keys together. Several favor standalone SLH-DSA because the triple signature would need its own analysis and consistent verification rules.

**Stand-out messages.**

- A participant explains that SP 800-227 gives a framework for combining secrets. A proof for Trenza-AV would still need to account for component ordering, encodings and decapsulation failures. (message 13 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EXeFf2xVaWM/m/O1dWwppNDwAJ))
- The developer reports switching to X448, revising the combiner, adopting standalone SLH-DSA-SHAKE and adding separate suites that require a pre-shared key. (message 16 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EXeFf2xVaWM/m/EkQesYDwDwAJ))

**Outcome in the thread.** The developer reports that version 0.5 documents the pre-shared-key assumptions and signs the full transcript in the demonstration handshake.

**For adopters.**

- What survives if one component fails? Participants say the answer depends on the combiner and the property the protocol needs. (MC25)

#### [NIST’s response to recent cryptographic security research](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Aq0IjvQM0yg)
2026-12-03 to 2026-12-09 · 21 messages · 11 participants

**The opening message.** NIST says it reviewed the reported lattice research, retains confidence in its PQC standards and urges organizations to accelerate migration, starting with high-risk and critical systems. It also announces a reassessment of how long existing quantum-vulnerable encryption standards will remain adequate.

**Main positions.**

- Participants ask what the announcement means for ECC, RSA and long-lived hardware. One favors software for ease of replacement. Another proposes accelerating common operations while keeping the choice of algorithm programmable.
- One participant proposes revising SHA-2 security ratings after reported attacks on LMS and XMSS. Others say the estimates depend on the signature construction, message length and number of signatures available.

**Stand-out messages.**

- NIST says it intends to publish a more aggressive deprecation timeline as part of its reassessment. (message 1 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Aq0IjvQM0yg/m/0D7l-sDIDgAJ))
- A researcher clarifies that the reported 100-bit loss assumes maximum-length messages and that the attacks cover SHA-256/192 as well as SHA-256. The researcher places SHAKE variants outside their scope. (message 13 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Aq0IjvQM0yg/m/B5w3bXo4BwAJ))

**Outcome in the thread.** NIST leaves the revised deprecation dates for a forthcoming release.

**For adopters.**

- Can an organization change a hardware-embedded algorithm as readily as a software library? Participants identify the replacement cycle of secure elements and industrial equipment as a migration constraint. (MC30)

#### [National guidance on hybrid PQC for cross-border deployments](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3_0-DgwaIko)
2026-12-03 to 2026-12-12 · 10 messages · 4 participants

**The opening message.** The subject raises the difficulty of applying different national recommendations to a cross-border deployment. The archived opening body contains only a sign-off, so its specific question is unavailable.

**Main positions.**

- One participant compares requirements, recommendations and permitted choices separately for key establishment and signatures. On their reading, a configuration can be permitted in two jurisdictions even when it follows only one jurisdiction’s recommendation.
- Participants question whether regional firmware settings could weaken boot verification. Proposed answers include checking both signatures on every device and requiring separate authorization for a policy change that removes a check.

**Stand-out messages.**

- A participant reads the NSA notice as conditional on needing hybrid key exchange and explains that Australian guidance permits hybrids while recommending against them. (message 2 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3_0-DgwaIko/m/03EdUC7hDgAJ))
- After Saudi Arabia’s NCS-2:2025 is supplied, a participant reads it as requiring a hybrid and questions whether any RFC 10024 group qualifies for its advanced level. (message 10 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3_0-DgwaIko/m/3i5W8dbhAAAJ))

**Outcome in the thread.** A participant said the Saudi document appears to qualify the proposed common configuration, while another questioned whether any such group meets its advanced level.

**For adopters.**

- Is hybrid use mandatory for this deployment? Participants say the answer depends on the jurisdiction, the operation and the strength of the guidance’s wording. (MC26)

#### [Implications of Anthropic’s module-lattice research for ML-KEM and ML-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zr7Vj3wRr9A)
2026-11-30 to 2026-12-07 · 17 messages · 11 participants

**The opening message.** A participant asks for details of an anticipated paper on quantum algorithms for small-rank module lattices. They ask whether the result applies to ML-KEM or ML-DSA.

**Main positions.**

- After the paper appears, participants distinguish its improvement as ring degree grows from its cost at standardized parameters. They say ML-KEM and ML-DSA keep the ring degree fixed at 256 and increase the module rank.
- Some ask whether earlier knowledge of the result would have influenced standardization or long-lived hardware choices. Others say the reported costs give little reason to change course, while leaving room for future improvements.

**Stand-out messages.**

- The opening participant reports that some intermediate sampling lattices in the ML-KEM-512 analysis have rank above 2^10400 and that the paper leaves the Module-SIS side of ML-DSA untreated. (message 9 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zr7Vj3wRr9A/m/ugY_nQSiBQAJ))
- A participant locates the paper’s lower bound on sampling rank and explains that it applies to the construction analyzed. Whether another construction could avoid the increase remains open. (message 14 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zr7Vj3wRr9A/m/eBgJZDESBgAJ))

**Outcome in the thread.** Participants report no practical compromise of the standardized parameter sets and leave the scope for improved algorithms open.

**For adopters.**

- Does the paper justify pausing migration? Participants who examined its parameter estimates say the reported attack gives no reason to delay. (MC06)

#### [Reported attacks on SHA-2 parameter sets in HSS/LMS and XMSS](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sPeAmTsW14E)
2026-11-20 to 2026-11-24 · 19 messages · 9 participants

**The opening message.** A researcher describes two independent papers claiming lower forgery costs for SHA-2 parameter sets of HSS/LMS and XMSS. They ask CFRG to assess the estimates and consider implications for the RFCs defining those sets.

**Main positions.**

- Some participants question whether an attacker could obtain 2^64 signatures or afford the computation and memory. The researcher replies that the analysis estimates a security bound, that signatures can come from multiple keys and that smaller target sets also matter.
- Participants distinguish a forgery somewhere in a large population from one accepted by a particular verifier. The researcher says the latter depends on which keys the verifier trusts and, for full SHA-256, the lengths of signed messages.

**Stand-out messages.**

- The researcher says the SHA-256/192 estimate reaches its reported 39-bit loss at about 2^40 target signatures. (message 9 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sPeAmTsW14E/m/fCV_x1oEAwAJ))
- The researcher identifies existing SHAKE256-based parameter sets for both signature families that fall outside the reported attacks. (message 12 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sPeAmTsW14E/m/g358Pf4TAwAJ))

**Outcome in the thread.** The researcher refines the estimate for a single verifier, and the thread records no CFRG decision.

**For adopters.**

- Which signatures count when assessing a firmware verifier? The researcher says to consider signatures issued under every key that verifier accepts. (new)

#### [Why lattice schemes reuse a modulus across security levels](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Tj42ACNns4Q)
2026-10-19 to 2026-11-08 · 14 messages · 7 participants

**The opening message.** A participant asks why FrodoKEM, ML-KEM and ML-DSA reuse a modulus across parameter sets. They suggest that choosing dimensions, modulus and error widths independently might improve performance or security, and ask what that would cost implementers.

**Main positions.**

- Participants interested in independent parameter choices point to the trade-off between error width and decryption failures. Others emphasize that a device supporting several levels must implement efficient arithmetic for each.
- Participants describe different priorities for small and fast devices. A power-of-two modulus can save chip area, while an NTT can favor speed. More flexible arithmetic or stronger error correction can require additional hardware.

**Stand-out messages.**

- A participant explains that general modular multiplication can require several multiplications and extra registers, whereas a specially chosen modulus can simplify reduction. (message 6 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Tj42ACNns4Q/m/FuA_UCCgAQAJ))
- An implementer of FIPS 204 in C explains how the transform constrains the modulus and how fitting it within a processor word helps multiplication. (message 9 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Tj42ACNns4Q/m/bU-ZnfTIAQAJ))

**Outcome in the thread.** Participants identify implementation trade-offs and propose further study without settling on a preferred parameter strategy.

**For adopters.**

- What does supporting several security levels cost on one device? Participants point to reusable arithmetic, chip area and the required speed. (new)

#### [Subexponential attack claims for LWE with small secrets and errors](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/roDGUaxsMvQ)
2026-10-08 to 2026-10-09 · 17 messages · 7 participants

**The opening message.** A participant links a paper reporting subexponential algorithms for several LWE settings. They invite discussion and say they have yet to read the paper.

**Main positions.**

- Some participants say the asymptotic improvement becomes relevant only at dimensions far beyond current parameters. Another argues that small errors occur in real proposals and that a result using only the samples available in a public key deserves attention.
- Participants dispute which assumptions support FrodoKEM’s noise choices. One explains that its specified widths are below those required by a commonly cited reduction, yet wider than ML-KEM’s. The participant who invoked that reduction withdraws the claim.

**Stand-out messages.**

- A participant identifies the use of only the public key’s samples as a contribution and explains why the slowly growing improvement need not lower attack costs at deployed sizes. (message 2 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/roDGUaxsMvQ/m/OWZcnB1XAQAJ))
- A participant compares FrodoKEM’s three specified noise widths and argues that its wider secrets and errors give it more margin against this particular attack. (message 15 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/roDGUaxsMvQ/m/_2wynDxyAQAJ))

**Outcome in the thread.** Participants report no demonstrated need to update standardized parameters and leave open a question about wider noise for ephemeral exchange.

**For adopters.**

- Does a subexponential result mean deployed ML-KEM has been broken? Participants say that conclusion would require a lower attack cost at an actual parameter set. (MC06)

#### [MIKE parameter choices and performance for non-interactive key exchange](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PUdioCNdEug)
2026-10-06 to 2026-11-30 · 17 messages · 10 participants

**The opening message.** The MIKE team announces an isogeny-based non-interactive key exchange with C, Rust and SageMath implementations. For its faster level I parameters, the team reports 80-byte public keys, 0.65 ms for key generation and 4.9 ms for secret derivation on its test processor.

**Main positions.**

- Participants ask whether MIKE and SQIsign could share a prime. The MIKE team says using SQIsign’s prime incurs a modest cost for MIKE, while the reverse choice penalizes SQIsign signing and key generation more heavily.
- Some participants see small keys as valuable on constrained radios where transmission dominates. Another raises the cost of processing unauthenticated requests on a weak processor and proposes symmetric authentication before the isogeny computation.

**Stand-out messages.**

- A team member explains that the faster parameters add an assumption about public keys and account for an attacker’s memory limit. They report that the conservative variant takes roughly twice as long. (message 3 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PUdioCNdEug/m/d5FF9f8EAQAJ))
- An implementer measures secret derivation on a shared SQIsign prime at about 1.7 times the cost of MIKE’s fast set on the tested processor. (message 15 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PUdioCNdEug/m/ftx6FwxJAAAJ))

**Outcome in the thread.** Participants share implementation measurements and later announce an introductory MIKE tutorial.

**For adopters.**

- Is computation or transmission the limiting cost? Participants ask for timings on constrained processors alongside measurements of the intended radio link. (MC28)

#### [Ideal-cipher assumptions in SDitH and MQOM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gWeL5Oiim-s)
2026-10-03 to 2026-10-12 · 11 messages · 7 participants

**The opening message.** A participant questions the ideal-cipher assumption in the proofs for SDitH and MQOM, citing related-key results on AES. They recommend stating narrower assumptions or reconsidering the cipher construction as a precaution.

**Main positions.**

- Some participants ask the teams to state the exact properties required of AES and Rijndael in each use. A submitter replies that the ideal-cipher proof addresses attacks treating the cipher as a black box and that several proof steps admit more specific assumptions.
- Participants distinguish ordinary encryption from constructions in which an adversary can influence an input used as a cipher key. They ask whether known ways to distinguish AES from an ideal cipher matter in those particular uses.

**Stand-out messages.**

- A submitter separates seed derivation, seed expansion and commitments, explaining why SDitH’s expansion can use a familiar pseudorandomness assumption while MQOM’s correlated seeds need a different argument. (message 3 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gWeL5Oiim-s/m/MQMa7ij7AAAJ))
- A participant identifies MQOM’s commitment proof as a remaining reliance on the model and asks about analysis of its specific use of adversarially influenced tweaks. (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gWeL5Oiim-s/m/s4IsC0d5AwAJ))

**Outcome in the thread.** The discussion identifies specific proof assumptions for further analysis and reports no attack on either signature scheme.

**For adopters.**

- Does distinguishing a cipher from an ideal model establish a signature forgery? Participants say that inference requires showing how the distinction affects the candidate’s actual construction. (new)

#### [NIST’s proposed fixed-point signing procedure for FN-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y)
2026-09-28 to 2026-11-21 · 38 messages · 20 participants

**The opening message.** NIST requests feedback on specifying fixed-point key generation and one precisely defined signing procedure in draft FIPS 206. It proposes exact-match signing tests and leaves room for later publications to specify compatible signing procedures.

**Main positions.**

- Some participants welcome reproducible signing outputs. Others say prescribing intermediate operations can restrict choices that save memory or improve speed on particular processors. NIST favors a narrowly specified initial procedure that it can assess with confidence.
- Implementers argue that ordinary end-to-end tests can miss rare sampling errors and suggest targeted component tests. NIST distinguishes publishing intermediate examples from requiring component tests for validation.

**Stand-out messages.**

- A participant reports that an implementation reproduced the Falcon test vectors despite a precision defect estimated to change a sampling decision about once per 2^33 samples. (message 9 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y/m/nmyhPF0KAQAJ))
- NIST clarifies that an equivalent implementation must produce identical outputs across the full input range, beyond the published test cases. (message 34 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y/m/jwxTy0SCBAAJ))

**Outcome in the thread.** NIST’s validation representative reports plans for intermediate examples and end-to-end validation of key generation, signing and verification. (message 37 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7z-y5qp-W2Y/m/LReKeHQ-AgAJ))

**For adopters.**

- Does an accepted signature establish that the signer used an approved procedure? Participants distinguish verifier compatibility from conformance of the signing implementation. (new)

#### [Prospects for hardware acceleration across PQC algorithms](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5TLJO1JU5Sc)
2026-09-18 to 2026-09-26 · 10 messages · 9 participants

**The opening message.** A participant points to uneven support for AES and hashing across microcontrollers and asks whether PQC algorithm diversity will delay hardware acceleration. They ask whether shared instructions could serve several schemes and how memory needs compare with the cost of dedicated circuitry.

**Main positions.**

- Participants identify Keccak as an operation shared by several schemes. They say full accelerators are harder to share because the schemes require different arithmetic, decoders and amounts of memory.
- Some expect acceleration to benefit devices that perform cryptography frequently. Others argue that the same chip area may deliver a greater overall gain when spent on general processing, particularly where public-key operations are infrequent.

**Stand-out messages.**

- A RISC-V International representative reports that a proposed Keccak instruction was under internal review and that the proof-of-concept work showed roughly 50% faster ML-KEM and ML-DSA. (message 5 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5TLJO1JU5Sc/m/E7a166A5AgAJ))
- A participant illustrates the workload effect: making a task ten times faster yields about a 1% overall speedup if it originally used 1% of processor cycles. (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5TLJO1JU5Sc/m/GgEL6TdDBAAJ))

**Outcome in the thread.** The RISC-V proposal was reported to be under review, with ratification expected in early 2027.

**For adopters.**

- What does a chip’s advertised hash acceleration cover? Participants distinguish SHA-2 support from SHA-3 support and ask how often the application uses the accelerated operation. (new)

#### [PQC migration limits in aviation, DNSSEC and long-lived records](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Gx71CNaej7k)
2026-09-07 to 2026-10-02 · 36 messages · 19 participants

**The opening message.** A participant asks for applications whose requirements current PQC algorithms may fail to meet. As a tentative example, they ask how an aircraft could establish a secure channel in one or two seconds over a 300-byte-per-second link, and suggest pre-provisioned keys and Tensor-MIKE.

**Main positions.**

- Some participants propose larger packets or protocol changes. Others point to radio spectrum, power and certification limits in aviation, and ask whether distributing keys before flight could keep certificates off the link.
- Participants identify fragmentation as a DNSSEC concern and discuss spreading signature costs across records. Ledger operators report different constraints at different volumes, including transaction size and keeping old receipts verifiable after key rotation.

**Stand-out messages.**

- A participant describes separate IETF drafts for direct ML-DSA signatures and a tree-based approach intended to spread DNSSEC signature overhead across records. (message 20 of 36, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Gx71CNaej7k/m/TMKFZZhLBAAJ))
- A low-volume notary operator reports rotating its ML-DSA signing key and verifying old receipts offline using a signed directory that retains key history. (message 36 of 36, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Gx71CNaej7k/m/WBvW97SdAAAJ))

**Outcome in the thread.** Participants identify application-specific blockers, and the final message leaves open whether verifiers can use a common convention for signing-key directories.

**For adopters.**

- Which limit actually prevents migration? Participants report that handshake airtime, bytes per transaction and access to historical keys can each determine feasibility in a different deployment. (MC28)

#### [Reported quasipolynomial attacks on Classic McEliece](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2kfyUnLObWQ)
2026-08-18 to 2026-10-05 · 100 of 118 messages · 19 participants

**The opening message.** A participant summarizes a paper claiming a provable way to distinguish Classic McEliece public keys from random bytes and a heuristic way to decrypt ciphertexts. The participant asks whether changing parameters would leave Classic McEliece with advantages over HQC or BIKE.

**Main positions.**

- The submission team initially argues that existing attacks are faster at every proposed parameter set. Other participants cite subsequent key-recovery work with lower estimated costs.
- Some participants judge the bit-operation estimates sufficient to reconsider deployment. Others argue that moving data through memory could dominate the cost and dispute how much an attacker would gain.
- Participants propose revised parameters, but disagree over whether resisting the reported attacks would justify continued confidence in the scheme.

**Stand-out messages.**

- The submission team gives a numerical example supporting its preliminary assessment and says its checks are incomplete (message 2 of 100, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2kfyUnLObWQ/m/jDPxToHVDwAJ))
- A participant reports recovering two small test keys in a revised study that also accounts more closely for memory costs (message 98 of 100, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2kfyUnLObWQ/m/ZqbS9Sa1AQAJ))

**Outcome in the digest.** The collected discussion ends with a revised analysis and an unresolved question about its cost model.

**For adopters.**

- Does the result extend to lattice-based PQC? Participants explain that the attack uses structure specific to Classic McEliece keys. (MC06)

#### [Fixed-point FN-DSA and its suitability for different workloads](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hIZo9htrDww)
2026-08-09 to 2026-08-21 · 20 messages · 14 participants

**The opening message.** A participant proposes that NIST specify fixed-point FN-DSA and derive its test vectors from that implementation. They question the special-purpose label for FN-DSA, arguing that repeated verification can outweigh the cost of signing once.

**Main positions.**

- Some participants emphasize certificates and software signatures that many parties verify. Others explain that TLS handshake workloads favor a balance between signing and verification, and that their concern about FN-DSA is the difficulty of implementing signing securely.
- Some favor fixed-point arithmetic to reduce reliance on hardware timing behavior. Others caution that test vectors designed to distinguish arithmetic formats could unnecessarily constrain implementations, and that physically accessible devices also face power and electromagnetic leakage.

**Stand-out messages.**

- An implementer reports that one fixed-point C implementation took twice as long as native floating point but ran eight times as fast as emulated floating point (message 7 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hIZo9htrDww/m/4MnI_-hQDQAJ))
- A participant reports identical results from fixed-point and floating-point implementations on 20 tests of one sampler step, and asks others to check the finding (message 20 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hIZo9htrDww/m/SF9RTgDqDwAJ))

**Outcome in the thread.** The thread ends without a stated decision on arithmetic or test vectors.

**For adopters.**

- How often will each signature be verified, and what side-channel protections does the signing device need? Participants identify both as factors in choosing a scheme. (new)

#### [HQC-KEM private-key format and caching in draft FIPS 207](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yl_whYYZ9RQ)
2026-08-03 to 2026-08-19 · 36 messages · 21 participants

**The opening message.** NIST requests feedback on using the seed as the only HQC-KEM private-key format in draft FIPS 207. Its initial proposal would prohibit caching expanded keys because NIST expects little performance benefit over retaining the public key alongside the seed.

**Main positions.**

- Several participants favor one portable format, citing incompatible implementation choices and more complex specifications when ML-KEM allowed multiple representations.
- Implementers distinguish exchanging keys from keeping a loaded key ready for use. They argue that repeated expansion can affect latency and expose secret-dependent computations to repeated observation.

**Stand-out messages.**

- A participant argues that regenerating a decryption key for every operation creates additional opportunities for side-channel and fault attacks (message 15 of 36, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yl_whYYZ9RQ/m/J2-wwgK2CgAJ))
- NIST identifies three exceptions that permit retaining the polynomial *y*, the implicit rejection seed and HQC-PKE decryption key, and the expanded public key (message 36 of 36, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yl_whYYZ9RQ/m/X4WsQt8qDwAJ))

**Outcome in the thread.** NIST says it added the three caching exceptions to draft FIPS 207 ahead of public release.

**For adopters.**

- Does importing a private key as a seed require expanding it for every operation? Participants distinguish the interoperable key format from the values a module may retain. (new)

#### [HAWK key recovery and withdrawal from NIST evaluation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4)
2026-07-28 to 2026-10-04 · 45 messages · 25 participants

**The opening message.** Researchers report an AI-assisted attack that reduces HAWK key recovery to SVP in dimension n/2 + 1. They report recovering a HAWK-256 secret key in a few hours on one server and give lower estimated attack costs for HAWK-512 and HAWK-1024.

**Main positions.**

- Participants ask whether larger parameters could preserve HAWK’s advantages. The submission team replies that doubling parameters or moving to higher-rank modules would leave the scheme uncompetitive.
- Some participants emphasize AI’s role in finding the attack. Others ask for independently checkable evidence, such as demonstrations on smaller instances, and caution that even machine-checked proofs depend on assumptions people must assess.

**Stand-out messages.**

- The HAWK team confirms that the attack roughly halves the lattice-reduction block size needed to recover an equivalent secret key and withdraws its submission (message 10 of 45, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ))
- NIST says it updated its third-round candidate page to record the withdrawal (message 12 of 45, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/BFQP9K-QCQAJ))

**Outcome in the thread.** NIST records HAWK’s withdrawal from the additional signature process.

**For adopters.**

- What does an AI-assisted attack on HAWK imply for other post-quantum signatures? The researchers explicitly limit their result and say it does not affect Falcon or ML-DSA. (MC39)

#### [ML-DSA signing retries and the FIPS 204 failure estimate](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BF7a9So7-1Y)
2026-07-13 to 2026-10-14 · 10 messages · 7 participants

**The opening message.** A participant reports that ML-DSA signing takes slightly more attempts on average than FIPS 204 lists for all three parameter sets. They suggest that the published figures omit a later rejection check, affecting the attempt limit calculated for a failure probability below 2⁻²⁵⁶.

**Main positions.**

- Participants trace most of the discrepancy to a check on the signature’s hints. One distinguishes rejections that prevent leakage about the private key from rejections needed to encode the signature.
- One participant warns that implementers subject to bounded-loop rules may choose an arbitrary cutoff. Others calculate how many attempts the stated failure target requires.

**Stand-out messages.**

- An independent implementation test reports averages of approximately 4.356, 5.139 and 3.905 attempts for ML-DSA-44, ML-DSA-65 and ML-DSA-87, respectively (message 5 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BF7a9So7-1Y/m/jofdJR6WBAAJ))
- The opening participant calculates that the minimum rises from 814 to 821, assuming independent, identically distributed attempts (message 6 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BF7a9So7-1Y/m/KEzWbmK6BAAJ))

**Outcome in the thread.** Participants report that the FIPS 204 errata updated the rates and raised the minimum attempt count to 821.

**For adopters.**

- If a signer has a retry limit, what failure probability does that imply? Participants distinguish the average number of attempts from the chance of exhausting a particular limit. (new)

#### [Merkle Tree Certificates in enterprise and private PKI](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XHaeIS4y4Ts)
2026-06-25 to 2026-07-03 · 11 messages · 6 participants

**The opening message.** A participant asks how enterprises adopting Merkle Tree Certificates (MTC) would continue using certificate fields for authorization, identity mapping and audit logs. They also ask what evidence to retain so an auditor can reconstruct a VPN login or validate archived signed software years later.

**Main positions.**

- One participant favors conventional ML-DSA or SLH-DSA certificates where they meet performance requirements. Others propose measuring live handshakes and investigating which MTC features would benefit private deployments.
- One participant initially says MTC requires external cosigners. Others explain that a private PKI can make a different choice when it does not require transparency.

**Stand-out messages.**

- The participant who raised the cosigner requirement clarifies that a CA could cosign its own issuance without submitting it elsewhere (message 8 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XHaeIS4y4Ts/m/knrnG4VaAwAJ))
- The opening participant describes measuring certificate-chain size, handshake size, fallback behavior and certificate identities on operational services (message 9 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XHaeIS4y4Ts/m/bHqGKrcoAQAJ))

**Outcome in the thread.** Participants describe plans for measurements, draft guidance and collaboration, while the archival question remains open.

**For adopters.**

- Which certificate fields and validation records must survive migration so applications can still authorize a user and auditors can later reconstruct the decision? (new)

#### [ENISA public review of Agreed Cryptographic Mechanisms version 3](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fJCsjrTMTWM)
2026-06-02 to 2026-07-31 · 21 messages · 9 participants

**The opening message.** A participant shares ENISA’s invitation to review draft version 3 of Agreed Cryptographic Mechanisms through the end of July 2026. The notice describes recommendations for cryptographic mechanisms in products submitted for certification.

**Main positions.**

- Some participants say giving AES-128, RSA and ECC the same classification obscures which migrations deserve priority. Another argues that classical attacks against deployments with many AES-128 keys already justify moving to 256-bit keys.
- One participant warns against treating certification guidance as a general allowlist. Others say listed mechanisms can simplify assessment while alternatives may require additional justification.

**Stand-out messages.**

- A participant points to the draft’s process for proposing HQC or another mechanism, including criteria for standardization, stability and public analysis (message 3 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fJCsjrTMTWM/m/VnwKBTnOAwAJ))
- A participant reports submitting feedback asking the guidance to prioritize migration from RSA where changes are difficult and to explain the different quantum attack costs (message 13 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fJCsjrTMTWM/m/yPeUv-RbBgAJ))

**Outcome in the thread.** Participants report submitting review comments, with no resulting change to the document stated.

**For adopters.**

- Does a shared classification mean AES-128 needs replacement as urgently as RSA? Participants distinguish the quantum threats and disagree about the priority of classical attacks on AES-128. (MC08)

#### [Use cases for small post-quantum signatures and public keys](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WYhp2g28_M0)
2026-05-15 to 2026-07-20 · 41 messages · 15 participants

**The opening message.** A participant presents Roughtime as a use case for SQIsign because it can trade processing time for smaller keys and signatures. They argue that using ML-DSA could force a change of transport just to authenticate 64 bits of time data.

**Main positions.**

- Some participants see compact signatures as attractive for DNSSEC. Another argues that slow verification would leave resolvers vulnerable to CPU exhaustion and that switching transports would still leave a message-size limit.
- Participants suggest shared secrets or preprovisioned keys for low-bandwidth aviation links. Others point to broadcast authentication, intermittent provisioning and the difficulty of relying on a distant key distribution service.

**Stand-out messages.**

- A participant evaluating DNSSEC says its 16-bit message-length limit persists over TCP and argues that verification must remain affordable under hostile workloads (message 3 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WYhp2g28_M0/m/OX7FYeokAgAJ))
- A participant describes civil aviation links operating as slowly as 2.4 kbps and says sending large McEliece public keys over the air would be infeasible there (message 24 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WYhp2g28_M0/m/R783fQ2jAAAJ))

**Outcome in the thread.** Participants propose several approaches without settling on a scheme for Roughtime, DNSSEC or aviation.

**For adopters.**

- What makes a signature too large or slow for a particular deployment? Participants identify different limits in Roughtime packets, DNS resolver workloads and aircraft provisioning. (MC28)

#### [NIST’s third-round candidates for additional digital signatures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LXoTAe5AN78)
2026-05-14 to 2026-07-13 · 55 messages · 23 participants

**The opening message.** NIST announces that FAEST, HAWK, MAYO, MQOM, QR-UOV, SDitH, SNOVA, SQIsign and UOV advance to round three. It points to NIST IR 8610 for its reasoning and expects roughly two years of evaluation, during which teams may update their submissions.

**Main positions.**

- Participants see value in comparing combined key and signature sizes against packet or physical storage limits. Others identify errors in circulated tables, including comparisons across different security levels.
- Some say average signing times are inadequate for real-time systems. Others discuss how to measure rare slow operations and compare implementations on the same hardware.

**Stand-out messages.**

- A participant asks submitters to report how long a signing operation can take at a stated low probability, so real-time designers can assess missed deadlines (message 7 of 55, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LXoTAe5AN78/m/Iey3TfWVCgAJ))
- A participant explains an apparent discrepancy in a comparison table: signing and verification times had each been scaled against the corresponding ML-DSA-44 operation (message 54 of 55, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LXoTAe5AN78/m/AWfjW2kjBAAJ))

**Outcome in the thread.** NIST advances nine candidates for further evaluation, and the participant who posted the disputed size table acknowledges errors and stops updating it.

**For adopters.**

- Could a signer with an acceptable average still miss a device deadline? Participants ask for measurements that capture rare, slow signing operations. (new)

#### [Timing vulnerability in a RustCrypto ML-DSA implementation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4zmi10if7_k)
2026-01-23 to 2026-01-28 · 13 messages · 11 participants

**The opening message.** A participant links to the advisory for CVE-2026-22705 in RustCrypto’s ML-DSA implementation. They identify it as an implementation issue.

**Main positions.**

- Some participants discuss how optimizing compilers can undermine constant-time code. Others point out that this case involved a potentially variable-time division already present in the source.
- Participants describe complementary checks, including source analysis, testing compiled code across build configurations and distinguishing secret from public data in the type system.

**Stand-out messages.**

- A library maintainer says an automated check intended to flag division and remainder operations missed this case and that configured exceptions need investigation (message 2 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4zmi10if7_k/m/F69kymu3AgAJ))
- A participant reports that a modified testing tool checks for secret-dependent divisions across 242 combinations of platform, compiler and optimization settings in two other implementations (message 8 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4zmi10if7_k/m/T3H1ZQBuAwAJ))

**Outcome in the thread.** The maintainer says they will investigate the missed check, and the thread records no result of that investigation.

**For adopters.**

- Does using a memory-safe language establish constant-time behavior? Participants explain why source operations, compiler settings and target hardware still matter. (new)

#### [BLAKE3 as a hash function for SPHINCS+](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qqTzxMZPSKY)
2025-10-16 to 2025-11-01 · 14 messages · 6 participants

**The opening message.** A participant asks why SPHINCS+ does not offer BLAKE2 or BLAKE3 alongside SHA2, SHA3 and Haraka. They cite the speed they have seen from the BLAKE family.

**Main positions.**

- Some participants cite BLAKE3 software benchmarks. Others argue that SHAKE, hardware acceleration, security margins and the cost of verifying and certifying another implementation also matter.
- Some see room to experiment outside standardized parameter sets. Others distinguish SPHINCS+ from standardized SLH-DSA and raise concerns about which assurances or agreements carry over when a hash is changed.

**Stand-out messages.**

- A participant says FIPS 205 addressed a vulnerability in earlier SHA-2-based SPHINCS+ variants and argues that the performance comparison should include SHAKE (message 9 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qqTzxMZPSKY/m/mOrOz2RCAAAJ))
- An experimenter reports about 20% lower average latency after substituting BLAKE3 in ML-KEM and ML-DSA on x86_64 Linux, and invites scrutiny of the measurements (message 11 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qqTzxMZPSKY/m/nz2yfVxRAAAJ))

**Outcome in the thread.** No BLAKE3 parameter set is announced, and the discussion ends with a concern about patent coverage for modified ML-KEM.

**For adopters.**

- Does a faster standalone hash imply faster signatures on the target device? Participants ask for scheme-specific measurements that account for the available hardware. (new)

#### [FIPS 206 draft status and proposed FN-DSA signing options](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1HXzjlMUU6Y)
2025-10-13 to 2026-04-13 · 31 messages · 17 participants

**The opening message.** Responding to NIST’s FIPS 206 status update, a participant asks about prehashing, hedged signing and the proposed security properties of FN-DSA. They support fixed-point signing and ask how many bytes key or message recovery could save on constrained radio links.

**Main positions.**

- Some participants favor hedged signing to reduce dependence on fresh randomness. NIST invites feedback on how to combine that randomness with secret-key material.
- Some favor fixed-point signing because hardware timing guarantees may exclude floating point. Others favor allowing implementers to choose a representation, while NIST says rounding differences complicate validation.
- Participants identify potential transmission savings from recovery modes and ask which changes will be available for public review.

**Stand-out messages.**

- A participant explains why a verifier receiving a large message before its signature may need to buffer the message, even when hashing can take place outside an HSM (message 12 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1HXzjlMUU6Y/m/N8lFdMA8AAAJ))
- NIST confirms plans to include External-μ and HashFN-DSA in the initial draft and expects to defer decisions on recovery modes and fixed-point signing until after public comment (message 14 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1HXzjlMUU6Y/m/NEdiz9TqAQAJ))

**Outcome in the thread.** NIST says the draft remains in administrative approval with no concrete release date.

**For adopters.**

- Can a memory-limited verifier process a message as it arrives? Participants say the answer depends on the signing mode and when the protocol delivers the signature. (new)

#### [Progress on the FN-DSA draft standard](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CsWPP35LJWw)
2025-08-21 to 2025-09-16 · 41 messages · 18 participants

**The opening message.** A participant asks how far NIST has progressed in standardizing Falcon as FN-DSA. They ask whether the draft will allow deterministic signing and whether NIST plans to adopt the HAWK sampler.

**Main positions.**

- Some participants favor integer or fixed-point arithmetic to simplify validation and implementation on devices with limited hardware. Others argue that changing how Falcon approximates real numbers would require fresh analysis.
- Some question whether processors provide adequate timing guarantees for signing. An implementer reports that the expensive operations account for a small share of signing time and that verification can use integers alone.

**Stand-out messages.**

- A NIST representative says the draft permits only randomized signing and allows fixed-point arithmetic in a modified key-generation sampler distinct from both Falcon’s original sampler and HAWK’s (message 3 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CsWPP35LJWw/m/ZAliOFiWBgAJ))
- NIST says IEEE granted permission to reproduce the necessary floating-point specifications in FIPS 206 (message 15 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CsWPP35LJWw/m/7pOF01tIAgAJ))
- An implementer reports that division and square root together accounted for 6.21% of signing time in constant-time Cortex M4 code (message 35 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CsWPP35LJWw/m/75g1EhKiAQAJ))

**Outcome in the thread.** NIST says it submitted the draft for approval to publish.

**For adopters.**

- Will a device sign challenges or only verify signatures? An implementer says the floating-point requirements differ between those roles. (new)

#### [An introductory PQC slide deck released under a Creative Commons license](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dhVMKBhMy0g)
2025-07-15 to 2025-07-21 · 21 messages · 14 participants

**The opening message.** The author releases slides and LaTeX source for a two-to-three-hour PQC lecture under a Creative Commons Attribution-NonCommercial-ShareAlike license. The author invites feedback with senior undergraduates and engineers in mind.

**Main positions.**

- Some participants distinguish a forgery attempted after a session ends from a forgery that a device will still accept years later. The author acknowledges that the slides overlooked hardware whose trusted keys are fixed at manufacture.
- Participants ask what HSM support for PQC means. Replies distinguish support in a key management service, successful algorithm tests, and completed validation of the hardware module.

**Stand-out messages.**

- A participant explains that a device may rely on a public key in ROM or fuses to authenticate the very software that would deliver an update (message 3 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dhVMKBhMy0g/m/ytGE3dRMAQAJ))
- A participant reads the cited product documentation as describing current ML-DSA support in the key management service and planned PQC support in the underlying HSM (message 15 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dhVMKBhMy0g/m/zZpVM_elAQAJ))

**Outcome in the thread.** The author reports publishing selected revisions after agreeing to address immutable hardware.

**For adopters.**

- Can signature migration wait until a forgery becomes practical? Participants point to devices that may still trust the same firmware-signing key at that point. (MC12)

#### [Government PQC migration timelines and guidance on hybrids](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5_WPq6mFi68)
2025-05-13 to 2025-05-16 · 13 messages · 9 participants

**The opening message.** A meeting organizer shares the recording, transcript, and slides from a discussion between government officials and technical specialists. The organizer summarizes the migration timelines and algorithm recommendations presented and invites additions.

**Main positions.**

- Some participants favor hybrids as protection against weaknesses discovered in a new algorithm. Others cite the time needed to implement and test combinations, especially where signature formats are still unsettled.
- Several participants distinguish key establishment from signing. They cite existing hybrid ML-KEM deployments in TLS and SSH while questioning whether hybrid signatures are ready for comparable use.

**Stand-out messages.**

- A UK NCSC representative says owners should weigh the costs and benefits of hybrids. If they choose one, NCSC recommends an interim design with a straightforward path to PQ-only operation (message 3 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5_WPq6mFi68/m/m8Raean3DgAJ))
- A participant cites a joint statement from partners in 18 EU member states recommending hybrids for most uses, alongside a Japanese financial-sector report listing hybrids as an option (message 12 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5_WPq6mFi68/m/Emzo1o3fFAAJ))

**Outcome in the thread.** The UK NCSC representative clarifies that its migration timeline makes no recommendation on hybrids.

**For adopters.**

- Is a hybrid required for this deployment? Participants distinguish the issuing authority, the protocol, and whether the operation is key establishment or signing. (MC26)

#### [Classic McEliece benchmarks in NIST IR 8545](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CSYRn8A-0zE)
2025-04-25 to 2025-08-12 · 14 messages · 9 participants

**The opening message.** A participant requests errata for NIST IR 8545, arguing that it overstates a Classic McEliece key-generation cost by a factor of four. They also dispute the report’s comparison with BIKE for hybrid XML encryption and SAML SSO.

**Main positions.**

- Critics argue that a benchmark for a modified implementation cannot establish the speed of the submitted software, even when the report accurately transcribes the measurement.
- NIST says it chose a consistently documented dataset for representative comparisons and also considered submission benchmarks. Another participant questions how much key-generation speed matters when an application reuses a static key.

**Stand-out messages.**

- The original commenter attributes the discrepancy to changes in third-party software, particularly a slower sorting routine, revising an earlier explanation that the figures came from an older submission (message 9 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CSYRn8A-0zE/m/M9MhaPqQAQAJ))
- A NIST representative says the evaluation included several sources and that key-generation cycle counts played little part in the decision on Classic McEliece (message 10 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CSYRn8A-0zE/m/jKkLsmzRAQAJ))

**Outcome in the thread.** NIST stands by the report’s conclusions and selection decision without announcing an erratum.

**For adopters.**

- Which implementation was measured, and how often will the application generate keys? Participants identify both as relevant to interpreting a cycle count. (new)

#### [ML-KEM and ML-DSA private-key formats and malicious key generation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gaHWR-Fs3yQ)
2025-03-24 to 2025-03-31 · 10 messages · 8 participants

**The opening message.** A participant describes a hypothetical malicious HSM that generates apparently ordinary ML-KEM or ML-DSA public keys while allowing its vendor to recover the private keys. They ask whether private-key exchange should use the original seed so another module can check the result.

**Main positions.**

- Advocates of seed-only exchange say it gives the receiving module a compact way to regenerate the key pair. Others favor retaining expanded keys for compatibility or carrying both forms so they can be checked against each other.
- Participants distinguish checking that a key matches a seed from trusting the device that chose the seed. They point to independent code review and certification as ways to assess the generator.

**Stand-out messages.**

- The opening participant explains that a separate module can regenerate the public key from an exported private seed and compare the result with the supplied public key (message 3 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gaHWR-Fs3yQ/m/w1on1-YbBQAJ))
- A participant working on COSE and JOSE key representations asks whether an expanded key should be accompanied by its seed to permit that check (message 7 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gaHWR-Fs3yQ/m/p5yPqz8hBQAJ))

**Outcome in the thread.** The thread ends without a decision on which private-key formats to support.

**For adopters.**

- What does a successful seed check establish about an imported key? Participants say it checks consistency while leaving the seed generator’s trustworthiness open. (new)

#### [Additional SLH-DSA parameter sets for fewer signatures per key](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vtMTuE_3u-0)
2025-03-03 to 2025-11-25 · 87 messages · 27 participants

**The opening message.** NIST says it will proceed with an SLH-DSA variant designed for fewer signatures per key. It asks which one or two parameter sets would serve specific applications, favoring interoperability and gradual loss of security if a key is moderately overused.

**Main positions.**

- Firmware implementers prioritize fast verification and small signatures because they sign releases infrequently and devices verify them at boot. Some would accept much slower signing to meet a boot deadline.
- Some participants favor lower limits where operators can control signing volume. Others point to shared keys and automated signing loops as reasons to leave more room for overuse.

**Stand-out messages.**

- A participant describes a PCI device that must be ready for link training within 100 milliseconds of power-on, leaving verification only part of that budget (message 28 of 87, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vtMTuE_3u-0/m/VfwjzA9MAQAJ))
- An implementer reports ten OpenTitan verification tests per parameter set using hardware SHA2, with G-7 averaging 337,322 cycles (message 36 of 87, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vtMTuE_3u-0/m/t5XtemsZAwAJ))

**Outcome in the digest.** NIST commits to the lower-limit variant, but the messages shown do not report a final parameter selection.

**For adopters.**

- How many signatures can every device or service sharing one key produce over its lifetime? Participants say that total matters when choosing a parameter set. (new)

#### [Constant-time signing and verification](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/i38i7t950Cw)
2025-02-20 to 2025-02-24 · 15 messages · 10 participants

**The opening message.** A participant asks whether NIST’s additional signature selection should prioritize constant-time signing and verification. They cite variable signing time in ML-DSA, floating-point implementation concerns for FN-DSA, and the value of predictable timing in safety assessments.

**Main positions.**

- Some participants want timing guarantees that simplify testing on constrained devices. Others distinguish preventing timing from revealing secrets from meeting a real-time deadline.
- Several participants question the need for identical verification times when the inputs are public. Replies identify applications with confidential inputs and devices that must finish firmware verification within a boot deadline.

**Stand-out messages.**

- A participant estimates that small changes would make SLH-DSA reference signing constant-time, while making verification constant-time would roughly double its runtime (message 3 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/i38i7t950Cw/m/jYb2hWHSAAAJ))
- The opening participant clarifies that their verification concern is predictable boot time, particularly when a safety assessment depends on it (message 9 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/i38i7t950Cw/m/GqdjG5nVAAAJ))

**Outcome in the thread.** The thread ends without a stated change to signature selection criteria.

**For adopters.**

- Does the application need timing independent of secrets, a known worst-case runtime, or identical runtime on every call? Participants distinguish all three requirements. (new)

#### [Updated CNSA 2.0 FAQ on signatures and hash functions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sS47RFCdJ74)
2025-01-13 to 2025-01-22 · 16 messages · 12 participants

**The opening message.** NSA announces a revised CNSA 2.0 FAQ following publication of NIST’s first post-quantum standards. It highlights updated timelines, permitted signatures for NSS, additional options for internal hardware checks, and guidance on hybrids.

**Main positions.**

- Some participants read the restriction on HashML-DSA as leaving the way to sign a SHA-2 digest unclear. Others say an application can prepare a message containing a digest and sign that message with pure ML-DSA-87.
- Participants ask where the allowance for internal SHA-3 use ends. They distinguish boot integrity checks from firmware updates, random bit generation, and a KEM combiner.

**Stand-out messages.**

- A participant suggests CMS could carry a digest and additional attributes at the application layer, while identifying this as their interpretation (message 7 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sS47RFCdJ74/m/VLGrhsxMBQAJ))
- Another participant describes computing ML-DSA’s intermediate value μ in one module and sending it to the signing module as a way to divide the work of pure ML-DSA (message 9 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sS47RFCdJ74/m/7ZgwVGNUBQAJ))

**Outcome in the thread.** NSA announces the revised FAQ, while the follow-up questions about specific SHA-3 uses receive no further NSA ruling in the thread.

**For adopters.**

- Does permission to use SHA-3 for an internal integrity check extend to signing a firmware update package? Participants explicitly seek clarification on that boundary. (new)

#### [External interface test vectors for ML-DSA and SLH-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5Q3Zw6WGfPU)
2025-01-13 to 2025-02-07 · 11 messages · 8 participants

**The opening message.** The CAVP announces plans to add SLH-DSA external interface tests and update the ML-DSA tests following a fix. It explains when implementers can expect the pre-generated vectors and when validation testing could begin.

**Main positions.**

- A participant questions vectors pairing ML-DSA-87 with a prehash whose collision resistance falls below the parameter set’s target. An implementer reads the FIPS 204 passage as explaining how to retain that strength, without requiring modules to reject weaker combinations.
- Implementers distinguish testing every supported interface from requiring every product to offer all of them. One notes that the signing module may have no way to check how an externally supplied μ was computed.

**Stand-out messages.**

- An implementer reports verifying the new vectors and identifies four signing interfaces exercised across the 360 ML-DSA signature tests (message 2 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5Q3Zw6WGfPU/m/H-xxMSsuCgAJ))
- A CAVP representative says the vectors were checked with the standards authors and confirms that a weaker prehash can lower the signature’s overall strength (message 7 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5Q3Zw6WGfPU/m/2VYm8oqZDAAJ))

**Outcome in the thread.** The CAVP confirms the repository update, and a participant later reports production testing and posted certificates.

**For adopters.**

- Does passing a prehash test vector establish the full strength associated with the ML-DSA parameter set? The CAVP says the chosen hash also matters. (new)

#### [Public comments on draft SP 800-227 guidance for KEMs](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lMTIIPu9yDY)
2025-01-07 to 2025-03-14 · 52 messages · 18 participants

**The opening message.** NIST releases draft SP 800-227 on the properties, implementation, and use of key-encapsulation mechanisms. It invites comments through March 7 and announces a February 25–26 workshop.

**Main positions.**

- Some participants argue that the draft’s RSA-KEM examples need a way to bind the session key to the intended public key. Others propose adding that property to the KEM before using it in the protocol.
- Some argue that explicitly reporting an invalid ciphertext can reveal information that implicit rejection conceals. Others question which constructions benefit and whether an observable handshake failure already conveys the same information.

**Stand-out messages.**

- A NIST representative says FIPS 203 requires an approved DRBG for ML-KEM key-generation seeds and that NIST is working on an SP 800-133 update to allow seeds from a KDF (message 9 of 52, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lMTIIPu9yDY/m/38felspKBQAJ))
- A participant explains that a dropped connection can reveal a failed handshake while leaving its cause unclear, since a transcript mismatch can also cause authentication to fail (message 42 of 52, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lMTIIPu9yDY/m/q0gP5hvjAAAJ))

**Outcome in the digest.** Participants report submitting comments, and the digest records no NIST decision on rejection behavior.

**For adopters.**

- What can a peer infer from a failed exchange? Participants distinguish the failure visible in the protocol from the validity decision inside the KEM. (new)

#### [Prehash choices in draft composite ML-DSA signatures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bQzjblRymPY)
2025-01-02 to 2025-01-03 · 18 messages · 5 participants

**The opening message.** A participant asks whether prehashed ML-DSA specifies a particular hash function. The question arises from a LAMPS composite-signature draft that mentions SHA2-384 for its elliptic-curve component.

**Main positions.**

- Some participants question the need for a separate prehashed composite mode. A draft author suggests allowing an application to perform part of each component’s hashing outside the signing module while retaining the same algorithm identifier.
- Some favor SHA-3 because ML-DSA already uses it internally. Others point to wider SHA-2 hardware support and explain that a module offering ML-DSA may give the surrounding application no separate SHA-3 interface.

**Stand-out messages.**

- A draft author identifies three hashing steps in the example. SHA2-512 prepares the composite message, ML-DSA-87 uses SHAKE internally, and the ECDSA component uses SHA2-384 (message 5 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bQzjblRymPY/m/kdqtFpjsBgAJ))
- The author says library support influenced the composite prehash choice, while feedback about customary P-384 usage favored SHA2-384 within ECDSA (message 6 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bQzjblRymPY/m/1UWCTxPtBgAJ))

**Outcome in the thread.** A draft author says the authors will discuss the proposed redesign for version -04.

**For adopters.**

- Which layer uses the named hash? The draft author distinguishes the composite prehash from each component’s internal hashing and cautions that the draft design may change. (new)

### 2023–2024 (66 threads)

#### [Lessons from earlier cryptographic migrations](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/TRFKt2HzhwM)
2024-12-02 to 2024-12-05 · 20 messages · 9 participants

**The opening message.** A participant seeks historical deployment data to understand how long PQC migration might take. They ask how deprecation deadlines, library maturity, security incidents, and sector differences affected earlier transitions involving RSA, ECC, DES, and AES.

**Main positions.**

- Several participants argue that a published deadline gives little indication of when the last systems will migrate. They cite long-lived hardware, fixed firmware trust anchors, and protocols that retain older algorithms.
- Participants distinguish widespread adoption from formal standards status. In discussing ChaCha20, they identify separate documents for the primitive and its use in TLS.

**Stand-out messages.**

- A participant reports that hardware can remain in service for 20 years and that changing an accelerated algorithm can impose an unacceptable performance cost (message 2 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/TRFKt2HzhwM/m/WxDN0eORAQAJ))
- A participant identifies RFC 7905 as the IETF Proposed Standard for ChaCha20-Poly1305 in TLS and explains its relationship to the informational specification of the primitives (message 20 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/TRFKt2HzhwM/m/tK9GHgEvAwAJ))

**Outcome in the thread.** Participants supply deployment references and examples without establishing a common migration duration.

**For adopters.**

- Will a software update suffice? Participants say a device’s fixed trust anchor or dependence on hardware acceleration can determine whether it can migrate in place. (MC18)

#### [Testing the external interfaces of ML-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bV_tuibsCWU)
2024-11-25 to 2025-01-04 · 18 messages · 7 participants

**The opening message.** The Cryptographic Algorithm Validation Program shared ML-DSA test vectors and intermediate values for signature generation. The tests included an option in which another module computes the message representative, μ, and supplies it to the signing module.

**Main positions.**

- Several implementers could reproduce deterministic signatures but reported failures in the hedged signing tests. They suspected the generator had used fresh randomness in place of the value supplied with each test.
- Participants questioned why the vectors included 224-bit prehashes and why an internal interface accepted external μ. The program manager acknowledged an error in the hash filter and explained that the interface label identifies the function receiving μ.

**Stand-out messages.**

- An implementer reported that failures were confined to cases with nondeterministic randomness inputs after checking both full-message and external-μ paths (message 5 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bV_tuibsCWU/m/rgCf39dHAAAJ))
- The program manager told testers to disregard the affected ML-DSA-44 cases and identified SHA2-256 as the lower bound for that parameter set (message 12 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/bV_tuibsCWU/m/R6G6tqVUAAAJ))

**Outcome in the thread.** The program manager promised corrections and an investigation, and a participant later confirmed agreement with another implementer’s unofficial vectors.

**For adopters.**

- Does inclusion in a test file establish that a prehash is permitted? The program manager identified cases that had passed an incorrectly configured filter. (new)

#### [Content digests and PQC signatures in PKCS#7/CMS](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OyQw3YpSh-s)
2024-11-21 to 2024-12-05 · 31 messages · 11 participants

**The opening message.** An implementer asked whether the CMS digest field requires use of a prehashed PQC signature algorithm. The question covered both signing content directly and signing attributes that contain a digest of the content.

**Main positions.**

- Participants distinguished the digest used by CMS from hashing inside the signature algorithm. They pointed to drafts using pure ML-DSA or SLH-DSA even when CMS digests the content.
- Some favored computing μ outside a remote signer so large messages could be signed with ordinary ML-DSA verification. Others warned that applications could construct μ incorrectly, especially if both signer and verifier accepted the same malformed value.

**Stand-out messages.**

- One participant explained that the CMS drafts allow signed attributes to carry the content digest while the signature operation uses pure mode (message 2 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OyQw3YpSh-s/m/Q-GzZOeSAQAJ))
- A participant explained that a conforming verifier recomputes μ using the public key and message, so it would reject a signature made with a μ that omitted the public-key contribution (message 22 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OyQw3YpSh-s/m/_CqivM3qAQAJ))

**Outcome in the thread.** The final reply cited NIST confirmation that a module may accept μ, while the discussion left open whether applications should have direct access to that interface.

**For adopters.**

- Does a CMS content digest select HashML-DSA? Participants said the CMS content-processing rules and the choice of signature algorithm answer different questions. (new)

#### [Ordering shared secrets in the SP 800-56C combiner](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ST_yMzYyMl0)
2024-11-19 to 2025-01-23 · 10 messages · 7 participants

**The opening message.** NIST said it intended to extend SP 800-56C key derivation to ML-KEM outputs and allow either order when concatenating an approved shared secret with another secret. It asked for feedback and said each protocol would still need to specify its order.

**Main positions.**

- Participants welcomed flexibility, including for protocols that combine three secrets. Some proposed fixed lengths, explicit length fields, or restrictions on the key-derivation function when an attacker could control one input.
- Participants differed over which ordering raised a concern with bare SHA-2. One identified length extension when the secure secret comes first and questioned whether anyone had demonstrated a resulting protocol failure.

**Stand-out messages.**

- A participant proposed placing auxiliary secrets on either side of the approved secret to accommodate three-part combinations (message 5 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ST_yMzYyMl0/m/FpC-VtcyCgAJ))
- Another participant explained why fixing the input length would rule out the particular SHA-2 length-extension concern they described (message 7 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ST_yMzYyMl0/m/8XkZ6kc3CgAJ))

**Outcome in the thread.** NIST stated its intent to allow either order in a revision, and a participant later reported submitting comments supporting combinations of multiple secrets.

**For adopters.**

- Could two implementations independently choose the order of hybrid secrets? NIST said the protocol must specify it even if validation permits either order. (new)

#### [NIST IR 8547 draft on the transition to post-quantum cryptography](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uHMw8RNGkC8)
2024-11-12 to 2025-10-22 · 31 messages · 22 participants

**The opening message.** NIST released the initial public draft of IR 8547 on migrating digital signatures and key establishment to PQC. It invited comments through January 10, 2025, to inform revisions and application-specific guidance.

**Main positions.**

- Participants read the proposed disallowance of ECC after 2035 differently. Some understood it to include ECC in hybrids. NIST said a hybrid could retain ECC if the approved PQC component alone provided the required security.
- Some participants wanted migration priorities to reflect data lifetimes, hardware replacement costs, and sector needs. Others argued that even low-value devices could pose collective risks when deployed in large numbers under a common signing key.

**Stand-out messages.**

- A NIST representative explained that a disallowed component must be treated as vulnerable when assessing whether the composite scheme remains secure (message 10 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uHMw8RNGkC8/m/AjupvtbgBwAJ))
- A participant asked NIST to clarify how deprecation would affect already-deployed hardware that could only be upgraded by replacing it (message 22 of 31, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uHMw8RNGkC8/m/lZD2cCJHBAAJ))

**Outcome in the thread.** NIST posted the public comments and said it would review them and revise the report as needed.

**For adopters.**

- Does the proposed 2035 date give every system the same migration priority? Participants distinguished systems protecting long-lived secrets from devices whose upgrade cycles or shared signing keys could determine when work must begin. (MC27)

#### [Computing M′ and μ outside the ML-DSA module under FIPS 204](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GPtJRsk67TY)
2024-11-12 to 2025-06-19 · 25 messages · 11 participants

**The opening message.** A participant asked whether FIPS 204 permits another module to compute the entire message representative μ or only the formatted message M′. A signer receiving μ cannot inspect how the context, hash identifier, or other fields in M′ were encoded.

**Main positions.**

- Some participants favored splitting hashing from signing so large messages could be processed near their source. NIST confirmed that an ML-DSA module may accept μ and discouraged applications from supplying it directly.
- Others emphasized that computing μ requires the public key before hashing starts. They questioned how implementations could verify correct construction, preserve the binding to that key, and accommodate devices that receive the verification key after the signed data.

**Stand-out messages.**

- A NIST representative said external μ computation requires a validated SHAKE256 implementation in a validated module. The signing module need not establish how the other module performed that computation (message 9 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GPtJRsk67TY/m/aR2WgB08CgAJ))
- A participant explained why an API that hashes a message before selecting a signing key cannot directly implement external μ (message 17 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GPtJRsk67TY/m/8vbWxGbrAAAJ))

**Outcome in the thread.** NIST updated its FAQ after consulting its validation programs, and participants continued discussing verification and streaming constraints.

**For adopters.**

- Can a service reuse one precomputed μ when signing the same message with different keys? Participants explained that μ incorporates the hash of the particular public key. (new)

#### [Key export and recovery for stateful signatures under SP 800-208](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/t8SSD639Z0M)
2024-11-08 to 2026-05-20 · 42 messages · 20 participants

**The opening message.** NIST announced a meeting on revising the SP 800-208 restriction on exporting private keys for stateful hash-based signatures. It planned to explain how export could be enabled while addressing the security risks.

**Main positions.**

- Some participants proposed separating secret seeds from the counter that tracks signing state. Others warned that two devices resuming from different counter records could reuse a one-time key. Proposed answers included serializing counter updates or assigning disjoint parts of the signing tree.
- Participants differed on how much signing capacity recovery arrangements must support. Some described infrequent production firmware releases, while others cited package builds and test pipelines that could require many signatures per day.

**Stand-out messages.**

- An implementer described provisioning mutually exclusive sets of one-time keys to different devices, allowing concurrent signing and recovery after device failure (message 21 of 42, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/t8SSD639Z0M/m/pJisKSOgAQAJ))
- A NIST representative said the revision was still at an early stage, with the details and requirements for provisioning under discussion (message 40 of 42, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/t8SSD639Z0M/m/NhadYl_OBAAJ))

**Outcome in the digest.** NIST held a follow-up discussion and described a limited revision focused on provisioning, with an initial public draft still pending at its status update.

**For adopters.**

- After a signing device fails, how does its replacement know which one-time keys have already been used? Participants treated safe recovery of signing state as a separate requirement from access to the secret seed. (new)

#### [Using seeds as private keys for ML-DSA and ML-KEM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/949fsZRC6Ik)
2024-10-29 to 2024-11-01 · 10 messages · 7 participants

**The opening message.** A participant asked whether FIPS 203 and FIPS 204 allow applications to import and export private keys as seeds, for example in PKCS#12 files. The standards permit later expansion of a stored seed but discourage exposing internal key-generation functions to applications.

**Main positions.**

- Participants questioned whether a module could import a seed when it could not establish how the seed was generated. NIST replied that another cryptographic module may generate it using an appropriate approved DRBG.
- Participants distinguished importing a private key from exposing the internal key-generation interface. NIST also distinguished storing the specified seed from deriving the 64-byte ML-KEM seed from a shorter master seed.

**Stand-out messages.**

- One participant described a hardware design in which storing an expanded private key of around 5 KB was costly enough to justify regenerating it from a seed (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/949fsZRC6Ik/m/wVxvP2ZZAAAJ))
- A NIST representative confirmed that seeds are acceptable private-key formats for both algorithms and that the generating module need not itself implement either algorithm (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/949fsZRC6Ik/m/Z8KsHs8iBQAJ))

**Outcome in the thread.** NIST confirmed that properly generated seeds may move between modules, and the opening participant said this resolved the question.

**For adopters.**

- Must the module that expands a private-key seed also generate it? NIST said a separate module may generate the seed using an appropriate NIST-approved DRBG. (new)

#### [Classic McEliece, BIKE, and HQC as alternatives to ML-KEM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9vSY7A8VH-k)
2024-10-26 to 2024-11-16 · 10 messages · 7 participants

**The opening message.** A participant urged NIST to standardize Classic McEliece for applications that reuse encapsulation keys, citing its small ciphertexts. They also proposed BIKE or HQC as a backup to ML-KEM for ephemeral key exchange.

**Main positions.**

- Supporters of Classic McEliece argued that a large public key can be provisioned separately or its transmission cost spread across many encapsulations. For ephemeral exchange, participants compared the combined sizes of the public key and ciphertext.
- Some favored combining ML-KEM with a code-based scheme to diversify assumptions. Others noted that structured lattices and quasi-cyclic codes share symmetries, leaving uncertainty about how independently the components might fail.

**Stand-out messages.**

- A participant compared public-key and ciphertext sizes for ML-KEM paired with BIKE or HQC against FrodoKEM, using ephemeral exchanges in TLS and IKEv2 as examples (message 3 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9vSY7A8VH-k/m/1pSEie5MBAAJ))
- Another cited a BIKE patch related to decryption failures and a separate FrodoKEM patch as reasons to examine the particular constructions when choosing a backup (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9vSY7A8VH-k/m/QrxWx0dmCAAJ))

**Outcome in the thread.** The thread ended with a request for further comparison of backup algorithms and no stated NIST selection.

**For adopters.**

- Does combining a lattice KEM and a code-based KEM guarantee independent protection? Participants disagreed about the likelihood of a weakness affecting both. (MC25)

#### [Signature encodings for FN-DSA in FIPS 206](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Dpr3tnTlKy0)
2024-10-22 to 2024-11-10 · 20 messages · 9 participants

**The opening message.** NIST requested feedback on three Falcon signature encodings for FIPS 206: padded compressed, unpadded compressed, and uncompressed. It described uncompressed signatures as an option where timing might reveal information about secret signatures or messages.

**Main positions.**

- Some favored a single fixed-length encoding for interoperability and predictable storage. Others favored unpadded signatures because many protocols already carry a length field and could use the bandwidth savings.
- Participants questioned whether timing concerns justified a separate uncompressed format. Some suggested constant-time compression, while others emphasized how often signing must restart when a result exceeds the chosen size.

**Stand-out messages.**

- A participant explained that secure-boot hardware must reserve space for the largest signature, so a smaller average offers no storage saving there (message 13 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Dpr3tnTlKy0/m/qv6nji8VBQAJ))
- An implementer reported that in 12.3 million Falcon-512 signing attempts, 55 failed the vector-length check and only two exceeded the encoded-size limit (message 19 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Dpr3tnTlKy0/m/J4cP-XgqBAAJ))

**Outcome in the thread.** Participants reported measurements and proposed encoding choices, with no final FIPS 206 format decision stated.

**For adopters.**

- Which signature size matters for a deployment? Participants distinguished average bytes transmitted over a network from maximum bytes reserved in fixed device storage. (new)

#### [Timing the deprecation of quantum-vulnerable cryptography](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q5Eyc8xSldg)
2024-10-16 to 2024-10-23 · 26 messages · 19 participants

**The opening message.** A participant anticipated a NIST deprecation proposal and asked that it account for protection lifetimes, constrained radio networks, and the cost of replacing deployed hardware. They contrasted decades of confidentiality for high-value data with short-lived authentication.

**Main positions.**

- Participants argued that systems ready to migrate should proceed even where others face bandwidth or hardware constraints. Several wanted guidance to account for how long migration takes as well as how long data needs protection.
- Some favored retaining ECC alongside PQC to protect against faults in new implementations. Others warned that the code combining the algorithms could introduce errors or allow a downgrade, particularly in more complex deployments.

**Stand-out messages.**

- A NIST representative said the initial migration document would outline its approach and that firm deprecation dates would appear in a future revision of SP 800-131A (message 18 of 26, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q5Eyc8xSldg/m/SLEmafTBAAAJ))
- A participant reported seeing an RSA+ECC deployment in which one component preserved protection when the other implementation was faulty (message 20 of 26, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q5Eyc8xSldg/m/ZeQN7JNWAQAJ))

**Outcome in the thread.** NIST announced forthcoming migration guidance and invited collaboration without setting firm deprecation dates in the thread.

**For adopters.**

- Does a decade-long migration goal set one deadline for every system? A participant read the goal as moving as many systems as possible within the period, with individual timing dependent on risks and constraints. (MC27)

#### [Deriving ML-KEM key-generation seeds from a shorter secret](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2EWXvBaE-Yw)
2024-09-30 to 2024-11-01 · 29 messages · 15 participants

**The opening message.** A participant asked whether NIST’s concern was the proposed 32-byte seed length or the use of seeds for ML-KEM key generation. They asked what difficulty NIST saw in allowing a single seed, suggesting 40 bytes as another possibility.

**Main positions.**

- Participants wanted a defined way to derive hybrid keys or per-user keys from existing secret material. NIST said its concern was changing a newly issued standard and that the existing implementation guidance did not cover this derivation.
- Participants distinguished the specified 64-byte ML-KEM seed from a shorter master secret. They also debated whether PKCS#11 and PKCS#12 should support both seeds and expanded keys or adopt a common seed-only format.

**Stand-out messages.**

- A NIST representative said supporting the proposed derivation would require revising SP 800-133 and requested concrete use cases (message 4 of 29, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2EWXvBaE-Yw/m/jjm0eiFnAwAJ))
- A participant cited FIDO2 tokens that derive per-site key pairs from one master secret so limited storage need not cap the number of sites (message 7 of 29, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2EWXvBaE-Yw/m/7mdhdEqvAwAJ))

**Outcome in the thread.** NIST left the 32-byte ML-KEM option under consideration and directed general seed-format questions to a separate thread.

**For adopters.**

- Does permission to store the standard ML-KEM seed also permit deriving it from a 32-byte master secret? Participants distinguished the permitted storage format from the proposed derivation. (new)

#### [Signing SHA-384 digests with ML-DSA-87 under CNSA 2.0](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8v0mRwtgBaM)
2024-09-17 to 2024-09-20 · 38 messages · 15 participants

**The opening message.** A participant asked whether a module replacing ECDSA with ML-DSA-87 could keep signing SHA-384 digests under CNSA 2.0. They asked how the Category 5 parameter requirement applies when the application has already hashed the data.

**Main positions.**

- Some participants read CNSA 2.0 as permitting both operations. Others argued that selecting ML-DSA-87 leaves the original content protected against collisions only to the strength of SHA-384.
- Participants distinguished signing an application-supplied digest from using HashML-DSA-87. Some said a protocol could prescribe the digest, while others asked how a certificate verifier would identify the exact hash and encoding.

**Stand-out messages.**

- An NSA representative said CNSA 2.0 permits ML-DSA-87 to sign a SHA-384 or SHA-512 digest and described pure ML-DSA-87 as the expected signing operation in that use case (message 25 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8v0mRwtgBaM/m/KlAPsgHnAgAJ))
- A participant explained that HashML-DSA adds formatting and domain separation, so its verifier expects different signed bytes from those produced by passing a raw digest to pure ML-DSA (message 31 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8v0mRwtgBaM/m/EXTYkNEkAwAJ))

**Outcome in the thread.** NSA answered that the module could retain SHA-384, and participants continued discussing how certificate formats would identify the operation.

**For adopters.**

- Does signing a digest with ML-DSA-87 automatically select HashML-DSA-87? Participants explained that the two procedures encode their inputs differently, which matters for verification. (new)

#### [Where FIPS 203 security categories are defined](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OmLRb2rQyN4)
2024-09-13 to 2024-09-17 · 17 messages · 9 participants

**The opening message.** A participant asks how NIST’s numbered security categories relate to security strength in bits. They found a reference to SP 800-57 Part 1 in FIPS 203, but could find only security strengths in the cited revision.

**Main positions.**

- Participants point to section 4.A.5 of the original call for proposals. They suggest linking the definitions from the FIPS publication pages while NIST revises SP 800-57.
- One participant associates a security category with the harm an incident could cause. Another explains that the PQC categories compare the computational resources needed to break a cryptographic primitive.

**Stand-out messages.**

- A NIST representative confirms that the planned SP 800-57 revision will use the definitions from the call for proposals (message 4 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OmLRb2rQyN4/m/_7y82chdAQAJ))
- A participant identifies the benchmarks for categories 1, 3, and 5 as key searches against 128-, 192-, and 256-bit block ciphers. Categories 2 and 4 use collision searches against 256- and 384-bit hashes (message 8 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OmLRb2rQyN4/m/YZgtAjThAQAJ))

**Outcome in the thread.** NIST said it would add the category definitions to SP 800-57.

**For adopters.**

- What does a category number tell someone selecting an algorithm? Participants describe an attack-cost benchmark and distinguish it from an assessment of harm to the application. (new)

#### [Using FIPS 204 pseudocode to implement CRYSTALS-Dilithium 3.1](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/haG8Wlh2zPE)
2024-09-11 to 2024-12-16 · 29 messages · 9 participants

**The opening message.** An implementer believes CRYSTALS-Dilithium 3.1 is the standard and FIPS 204 has been withdrawn. They ask whether they can use the FIPS pseudocode for routines such as ExpandA while following the 3.1 specification.

**Main positions.**

- A NIST representative directs implementers to final FIPS 204 for interoperability. Another participant says the choice between pure ML-DSA and HashML-DSA depends partly on whether a signing device can receive the whole message.
- The implementer asks how a randomized key generator can reproduce expected keys. Respondents explain how to supply the test vector’s seed and compare the resulting keys.
- Participants also distinguish the entropy source covered by SP 800-90B from the generators specified in SP 800-90A.

**Stand-out messages.**

- A NIST representative confirms that FIPS 204 had reached final publication the previous month and recommends it over the round-three specification (message 2 of 29, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/haG8Wlh2zPE/m/KefHxZX2AAAJ))
- A participant corrects earlier testing advice. ML-DSA’s internal key generator takes one seed, while the three values previously listed apply to SLH-DSA (message 17 of 29, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/haG8Wlh2zPE/m/lFFzVXQOBwAJ))

**Outcome in the thread.** The implementation team reported verifying its software key generation, then raised an unresolved discrepancy over SHAKE256 output for an empty message.

**For adopters.**

- Which specification should two implementations follow to interoperate? NIST identifies final FIPS 204 as the common reference. (new)

#### [Unofficial test vectors for ML-DSA and HashML-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/63upUY9hYPI)
2024-09-11 to 2024-11-09 · 21 messages · 7 participants

**The opening message.** An implementer shares test vectors for the signing and verification functions of ML-DSA and HashML-DSA. They ask others to cross-check them because the available ACVP vectors exercise internal functions.

**Main positions.**

- Testers want to reproduce keys and randomized signatures without adding the vector author’s random generator to their libraries. The author points to the supplied random inputs, but testers report that those values fail to reproduce the expected results.
- An implementer also questions the use of SHA-256 for the larger parameter sets. The author revises the vectors, and a later test exposes a separate error in how an implementation handles the context string.

**Stand-out messages.**

- The author posts revised randomness values and reports using SHA2-256, SHA2-384, and SHA2-512 for ML-DSA-44, ML-DSA-65, and ML-DSA-87 respectively (message 13 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/63upUY9hYPI/m/svRW9OR2AQAJ))
- A tester traces a later HashML-DSA mismatch to an implementation that omitted the context string. The tester reports that including it reproduces the expected results (message 20 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/63upUY9hYPI/m/ezhrQ2_lAwAJ))

**Outcome in the thread.** The author reported agreement across three independent implementations on the revised vectors, and a later participant confirmed the context-handling fix.

**For adopters.**

- How much assurance does an algorithm certificate give about the signing interface an application calls? A participant says the available validation tests could miss errors in that interface. (MC37)

#### [Sixth NIST PQC Standardization Conference](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8hfTdfh5MUM)
2024-09-09 to 2025-12-02 · 11 messages · 4 participants

**The opening message.** NIST announces plans to host its sixth PQC Standardization Conference. It gives September 24–26, 2025 as tentative dates and says further details will follow.

**Main positions.**

- NIST invites work on selected algorithms and candidates still under evaluation. It also asks users and implementers for case studies on testing, changes to existing applications, and transition planning.
- NIST offers virtual viewing alongside limited in-person attendance. When a participant reports that the draft agenda link no longer works, another supplies an updated link from the event site.

**Stand-out messages.**

- NIST moves the submission deadline from June 30 to June 16, 2025, citing travel and planning needs, and invites authors affected by the change to get in touch (message 3 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8hfTdfh5MUM/m/tWm7XsMHEAAJ))
- After the conference, NIST reports posting slides for every talk and directs readers to questions on which its PQC team sought feedback (message 10 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8hfTdfh5MUM/m/dsH0yfonAQAJ))

**Outcome in the thread.** NIST reported that the conference took place and that both the slides and a recording with chapters for individual talks were available.

**For adopters.**

- Where can a deployment team find the project updates and questions open for feedback? NIST points to the conference slides and later posts the recording. (new)

#### [Identifiers for pre-hash ML-DSA and SLH-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HXhRTjshe5E)
2024-08-30 to 2024-11-08 · 10 messages · 5 participants

**The opening message.** The announcement reports that NIST has published OIDs for pre-hash ML-DSA and SLH-DSA signatures and for the public keys used to verify them. It says the ASN.1 encodings being defined for pure keys and signatures also apply to the pre-hash variants.

**Main positions.**

- Participants ask whether the absence of ML-DSA pre-hash OIDs for SHA-3 or SHAKE rules out those choices. The response distinguishes the hash functions FIPS 204 permits from the smaller set NIST registered for interoperability.
- An implementer asks how a signing module can accept an externally computed message representative, `mu`, when the specification gives no explicit interface for it. A NIST validation representative says the team reads FIPS 204 as permitting that interface.

**Stand-out messages.**

- A participant explains that NIST chose one pre-hash option per parameter set. Consecutive OID numbers leave room for future assignments, and independently assigned OIDs may be unfamiliar to other implementations (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HXhRTjshe5E/m/iIbaAmxsBQAJ))
- A NIST validation representative says the team plans to add tests for signing and verification with externally computed `mu` (message 10 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HXhRTjshe5E/m/mkkFd7zcAwAJ))

**Outcome in the thread.** NIST’s validation team accepted the external-`mu` interpretation and said testing support would follow.

**For adopters.**

- Will another implementation recognize the chosen pre-hash? Participants distinguish permission to use an approved hash from agreement on an identifier for it. (new)

#### [Shorter seeds for ML-KEM key generation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1r6FnG0coiM)
2024-08-28 to 2024-09-18 · 22 messages · 8 participants

**The opening message.** A participant asks whether an implementation can store a shorter random seed and use an approved KDF to expand it into the two 32-byte inputs for ML-KEM key generation. They reason that the shorter seed could still match the required security strength.

**Main positions.**

- Some participants want compact storage and reproducible key generation. They discuss which expansion function to use and whether to bind the algorithm identifier into the derivation.
- One participant argues that a fixed derivation would give a malicious key generator less freedom to leak internal state through public keys.
- The NIST PQC team acknowledges possible benefits but says FIPS 203 disallows the 32-byte proposal. Participants ask NIST to reconsider and clarify what its answer means for hybrid keys.

**Stand-out messages.**

- The original poster clarifies that the proposal would store one fresh seed per key pair and expand it to regenerate that particular pair (message 3 of 22, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1r6FnG0coiM/m/4WG4jJs0AAAJ))
- NIST says the potential benefits do not justify changing FIPS 203 at this stage and cites the possibility of unintended consequences (message 18 of 22, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1r6FnG0coiM/m/3JQKgU2iAgAJ))

**Outcome in the thread.** NIST said it had no plans to allow a 32-byte ML-KEM seed, and the broader question about deriving seeds for hybrid keys remained open.

**For adopters.**

- Does permission to store the key-generation seed also cover storing a shorter value that expands to it? NIST said the proposed 32-byte representation falls outside FIPS 203. (new)

#### [When to use pure ML-DSA or HashML-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GMMKmejELfQ)
2024-08-27 to 2026-01-26 · 14 messages · 9 participants

**The opening message.** A participant asks how to read FIPS 204’s guidance on signing large messages. They expect pure ML-DSA to handle a message directly and ask when hashing belongs to the application and when it belongs to HashML-DSA.

**Main positions.**

- Some participants warn that signing a bare digest can leave its interpretation ambiguous if a verifier accepts multiple hash algorithms. The original poster argues that OpenPGP addresses this concern by fixing the hash for each ML-DSA parameter set.
- Respondents distinguish a protocol that signs a digest as its message from an implementation that divides one signature operation between a hashing component and a signing device.

**Stand-out messages.**

- A participant speaking personally says either variant appears usable for OpenPGP. They acknowledge that including the hash identifier only inside the data being hashed would not by itself prevent substitution if a verifier accepted a sufficiently broken hash (message 10 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GMMKmejELfQ/m/e8qnwDp0BAAJ))
- A participant points to a draft in which another component computes `mu`, allowing a signing device to handle a large message without buffering the entire input (message 14 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GMMKmejELfQ/m/jFF8sTLlAQAJ))

**Outcome in the thread.** Participants explained several ways to divide hashing and signing, without reporting an official NIST choice for OpenPGP.

**For adopters.**

- If a remote signer receives a digest, what signature is it producing? Participants say that depends on what the protocol defines as the message and which signing steps have already run. (new)

#### [Identifiers for ML-KEM and pure ML-DSA and SLH-DSA signatures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fxoRYGVmbRw)
2024-08-20 to 2024-08-26 · 23 messages · 8 participants

**The opening message.** The announcement reports one OID per parameter set for ML-KEM and the pure signature schemes, shared by the public key and its corresponding ciphertext or signature. It asks whether keys intended for pre-hash signatures should carry distinct OIDs, citing a CA that signs certificates and large CRLs with one key.

**Main positions.**

- Some participants favor binding each key to one signature variant so systems can enforce permitted uses and track revocation after compromise.
- Others argue that domain separation already distinguishes pure and pre-hash signatures. They differ on whether limiting CRL sizes would let a CA use pure signatures throughout or would complicate existing deployments.

**Stand-out messages.**

- A participant notes that separate certificates for the same key can have different fingerprints, raising the possibility that only one certificate is revoked after compromise (message 11 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fxoRYGVmbRw/m/F2ZojyS2BgAJ))
- A participant withdraws a proposed forgery argument after recognizing that HashML-DSA binds the pre-hash choice into the signed input (message 21 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fxoRYGVmbRw/m/Uz-gAkVDCAAJ))

**Outcome in the thread.** The announcement confirmed the ML-KEM and pure-signature OIDs, but the thread records no decision on identifiers for pre-hash public keys.

**For adopters.**

- If one key appears in certificates for two signature variants, how will both certificates be found after a compromise? Participants raise this as a key-management concern even with domain separation. (new)

#### [Availability and coverage of test vectors for FIPS 203–205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vybKwrXx53k)
2024-08-19 to 2025-01-02 · 23 messages · 11 participants

**The opening message.** A participant asks when NIST will publish static test vectors for FIPS 203, 204, and 205. They want repeatable inputs for preliminary checks and Known Answer Tests before formal ACVP testing.

**Main positions.**

- A NIST representative points to published static vectors and says most are randomly generated. Implementers ask which edge cases they exercise and identify some deliberate failure cases.
- Participants object that tests of internal signing functions miss how the public interfaces handle context strings and pre-hashing. NIST describes plans to test external signing and verification as well.

**Stand-out messages.**

- An implementer reports finding malformed-signature tests and ML-KEM rejection cases, while identifying a gap in tests for the formatting that precedes signing and verification (message 6 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vybKwrXx53k/m/7TVn-J2DCAAJ))
- A NIST representative says labs would be able to choose internal or external signature tests. For randomized external signing, implementations would need to accept the test’s supplied randomness (message 12 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vybKwrXx53k/m/El2mOg-DDgAJ))

**Outcome in the thread.** A NIST representative reported completing the ML-DSA testing work in November and expected updated SLH-DSA vectors later in January 2025.

**For adopters.**

- Do the available vectors exercise the same interface an application uses? Participants specifically ask about nonempty contexts and pre-hash signing because internal tests can bypass both. (new)

#### [Byte order of hash identifiers in FIPS 204](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iwUz64oTOSo)
2024-08-14 to 2024-08-26 · 13 messages · 6 participants

**The opening message.** A participant reports that the integer conversion in FIPS 204 reverses the bytes of the hash OID used by HashML-DSA signing and verification. They compare the result with DER and FIPS 205 and ask for tests of the signing and verification interfaces to catch interoperability problems.

**Main positions.**

- Participants call for consistent OID encoding, and NIST agrees that the byte order appears mistaken. When a reader questions whether the PDF changed, NIST points to the revised pseudocode.
- A participant asks whether SHAKE identifiers with explicit output lengths would help. Another explains that the length is a separate parameter and that the pre-hash input has a field only for the OID.

**Stand-out messages.**

- NIST reports correcting the byte order to match DER and FIPS 205 and revising three other algorithms to reduce the risk of implementation errors when passing inputs by reference (message 4 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iwUz64oTOSo/m/jHMUaORACAAJ))
- A NIST representative gives readers a way to identify the updated PDF despite its original cover date. Section 5.4 no longer applies `IntegerToBytes` to the OIDs (message 10 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iwUz64oTOSo/m/3mh8_DJECAAJ))

**Outcome in the thread.** NIST said it posted the corrected FIPS 204 PDF at the existing publication link.

**For adopters.**

- How can a team tell which encoding its implementation follows? Participants identify the OID conversion in section 5.4 as the distinguishing change. (new)

#### [Publication of NIST’s first three PQC standards](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s_Wez9FanHw)
2024-08-13 to 2025-01-10 · 35 messages · 20 participants

**The opening message.** NIST announces publication of FIPS 203 for key establishment and FIPS 204 and 205 for digital signatures. It identifies CRYSTALS-KYBER, CRYSTALS-Dilithium, and SPHINCS+ as their respective source submissions and says work continues on a FALCON-derived signature standard.

**Main positions.**

- Implementers report that early validation vectors miss changes from the drafts. NIST acknowledges key-generation discrepancies, while participants also ask for tests of the signing and verification functions applications call.
- Participants question the cost of pairwise consistency tests for ephemeral ML-KEM keys. A NIST representative attributes the requirement to ISO, while one participant argues that a cheaper test might still satisfy it.

**Stand-out messages.**

- NIST reports updating its demo and production test servers and publishing corrected ML-DSA and ML-KEM key-generation vectors for domain separation (message 21 of 35, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s_Wez9FanHw/m/4alRqqfSCgAJ))
- A NIST representative says FIPS 140-3 references the ISO requirement for pairwise consistency tests and that the implementation guidance specifies the steps for each algorithm (message 26 of 35, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s_Wez9FanHw/m/I8IrLpvACwAJ))

**Outcome in the thread.** NIST reported correcting the key-generation tests and later said it expected module testing labs to cover ML-KEM null-input checks.

**For adopters.**

- What does an algorithm certificate establish about a deployed signing service? Implementers point out that the initial tests exercised internal routines and left application-facing behavior unchecked. (MC37)

#### [Polynomial multiplication choices in Falcon](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QmOPIs3sm10)
2024-08-03 to 2024-08-08 · 12 messages · 5 participants

**The opening message.** A prospective implementer asks whether Falcon verification could use schoolbook polynomial multiplication in place of the Number Theoretic Transform (NTT). They ask how coefficient sizes and conversion costs affect efficiency and security.

**Main positions.**

- The implementer sees a possible advantage in parallel schoolbook multiplication on an FPGA. Other participants expect NTT to perform better at Falcon’s polynomial sizes of 512 and 1024, citing operation counts, parallelism within each stage, and memory access.
- A participant says verification leaves the multiplication method open. They distinguish key generation, where coefficients grow, from signing, where the sampler depends on the FFT structure.

**Stand-out messages.**

- A participant with FPGA experience identifies memory access as a constraint on how many coefficients hardware can process per clock cycle and expects NTT to compare favorably on performance and area (message 4 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QmOPIs3sm10/m/Gwj1aIKCAgAJ))
- A participant explains that alternative multiplication methods in key generation must accommodate increasing integer precision, while signature generation must preserve the sampler’s FFT structure (message 11 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QmOPIs3sm10/m/IDSJVkLCAgAJ))

**Outcome in the thread.** The implementer acknowledged the explanation, and the thread reports no comparative FPGA measurements.

**For adopters.**

- Does flexibility in Falcon verification extend to signing hardware? A participant identifies a signing constraint specific to the sampler, so the operation being accelerated matters. (new)

#### [Choosing pre-hash functions for SLH-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HmSNaPpX214)
2024-07-30 to 2024-08-01 · 19 messages · 9 participants

**The opening message.** NIST asks which pre-hash combinations should receive OIDs and proposes one per SLH-DSA parameter set. Its proposal pairs SHA2 sets with SHA-512 and SHAKE sets with SHAKE128 or SHAKE256 according to security category.

**Main positions.**

- NIST favors a short list so verifiers can support the combinations signers choose. Some participants favor more flexibility because the device hashing the message and the device holding the key can have different hardware.
- Several participants favor SHA-256 for the category 1 SHA2 sets. They argue that SHA-512’s speed advantage on some computers does not carry over to small controllers.

**Stand-out messages.**

- A participant explains that the two category 1 SHA2 sets already use SHA-256 and that adding SHA-512 would increase hardware size where SHA-256 acceleration is already available (message 2 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HmSNaPpX214/m/dnX1VcRHBQAJ))
- A NIST representative says FIPS 204 and 205 would allow approved pre-hashes with sufficient collision and second-preimage strength, including combinations outside NIST’s OID list (message 14 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/HmSNaPpX214/m/iw4yfUy2AQAJ))

**Outcome in the thread.** One participant withdraws an objection after NIST explains the scope of its OID list, and the final pairings remain open.

**For adopters.**

- Does a permitted pre-hash work with the intended verifier? NIST distinguishes what the standards would allow from what both endpoints implement (new).

#### [Compiler-introduced timing leakage in the Kyber reference implementation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hqbtIGFKIpU)
2024-06-03 to 2024-07-16 · 17 messages · 9 participants

**The opening message.** A participant reports that Clang versions 15–18 can introduce a secret-dependent branch when compiling the Kyber/ML-KEM reference implementation. The reporter says the reference code has been patched and several libraries that use it have been notified.

**Main positions.**

- Some participants question whether the patch will hold when the compiler optimizes across files. Implementers discuss ways to prevent the compiler from turning operations on secret bits into branches.
- Some favor inspecting and testing compiled code across targets. Another argues that lasting protection requires a language in which the compiler must preserve timing behavior.

**Stand-out messages.**

- The reporter says a laptop demonstration recovered an ML-KEM-512 key in under ten minutes from a vulnerable build (message 1 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hqbtIGFKIpU/m/cnE3pbueBgAJ))
- A participant reports that SUPERCOP began automatically checking 1,307 implementations that declared goals for secret-independent branches and memory access, with initial results available from one machine (message 13 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hqbtIGFKIpU/m/Tpf-n2ohAAAJ))

**Outcome in the thread.** Participants report an upstream patch and expanded testing, and the final message proposes another implementation for evaluation.

**For adopters.**

- Has the compiled library been checked with the compiler, settings, and processor used in deployment? Participants report that the same source can produce different timing behavior (new).

#### [The SHAKE interface in FIPS 203 and 204](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lR48aR8KDsw)
2024-04-19 to 2024-06-01 · 21 messages · 10 participants

**The opening message.** NIST proposes describing SHAKE with three operations that initialize a context, absorb input, and draw output as needed. Rejection sampling consumes a variable number of bytes, and NIST intends the new description to produce the same bytes as the existing one.

**Main positions.**

- Some participants welcome incremental output and ask for explicit permission to keep hashing inside the signature implementation, citing the cost of crossing module interfaces.
- One participant wants protocols to be able to absorb new input after drawing output. Another argues that this pattern belongs in a separately specified duplex construction with its own interface.
- Some participants propose changing how ML-KEM samples its matrix to simplify testing or bound the amount of SHAKE output consumed.

**Stand-out messages.**

- NIST specifies the intended equivalence: after all input has been absorbed, successive output requests should concatenate to the result of one SHAKE call (message 1 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lR48aR8KDsw/m/BjFWcYhxAQAJ))
- An implementer corrects a benchmark that ran the reference code twice. The arithmetic-coding implementation was slower in the corrected test, and the implementer declines to generalize from it (message 18 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lR48aR8KDsw/m/y1FRDYScAgAJ))

**Outcome in the thread.** NIST announces no decision on interleaving input and output or replacing the sampling method.

**For adopters.**

- Does an incremental SHAKE interface permit fresh input after output begins? Participants distinguish that proposed extension from the call sequence NIST described (new).

#### [Planned changes to FIPS 203 for ML-KEM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Rb0nFvfFTEQ)
2024-04-19 to 2024-05-03 · 18 messages · 11 participants

**The opening message.** NIST outlines planned revisions to draft FIPS 203, including restoring Kyber v3.02 matrix indexing, describing SHAKE output as a stream, and adding a lower-level interface for testing and seed storage. It proposes allowing limits on sampling loops and asks whether to change how decapsulation computes the implicit rejection key.

**Main positions.**

- Some participants argue that a rarely reached loop limit creates a failure path that is hard to test. They warn that returning a partially filled buffer could disclose data.
- NIST representatives say some implementations already impose limits and some critical systems require them. They favor specifying a minimum for any such limit and treating exhaustion as a fatal error.
- A participant welcomes compact seed storage but warns that expanding the same seed under different ML-KEM parameter sets can produce related keys.

**Stand-out messages.**

- A participant describes how a key service that records only a generic ML-KEM label could expand a stored seed under the wrong parameter set (message 3 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Rb0nFvfFTEQ/m/lw-k7tVdBQAJ))
- A NIST representative explains that an implementation reaching its sampling limit should stop without returning to the caller (message 18 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Rb0nFvfFTEQ/m/sVrRS0_qAwAJ))

**Outcome in the thread.** NIST clarifies the intended failure behavior, while the proposed change to implicit rejection remains undecided.

**For adopters.**

- Does constant-time sampling require an identical cycle count on every run? A participant identifies dependence on secret data as the relevant timing concern (new).

#### [Pure and pre-hash signing in FIPS 204 and 205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/JKMh0D0pa30)
2024-04-19 to 2024-05-07 · 24 messages · 13 participants

**The opening message.** NIST outlines plans for separate pure and pre-hash versions of FN-DSA, ML-DSA, and SLH-DSA. Its SLH-DSA example places the mode and context in the signed input and, for pre-hashing, also identifies the hash function.

**Main positions.**

- Some participants want protocols to specify what gets hashed and question the burden of supporting two modes. Others argue that encoding the mode in the signed input prevents a verifier from reinterpreting a signature on one kind of input as a signature on the other.
- Participants defending pure SLH-DSA cite its weaker assumptions about hash collisions. Those favoring a pre-hash option describe signing devices that benefit from receiving a fixed-size digest.

**Stand-out messages.**

- A participant argues that pure SLH-DSA avoids requiring both parties to support the same additional hash function (message 8 of 24, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/JKMh0D0pa30/m/heOa3xLEAAAJ))
- A participant cites high-volume OCSP signing as a case where fixed-size inputs can help even when individual responses are small (message 17 of 24, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/JKMh0D0pa30/m/vOSEtJ-lAAAJ))

**Outcome in the thread.** A NIST representative says final FIPS 204 will note that a separate cryptographic module may compute the ML-DSA message representative.

**For adopters.**

- If a protocol already signs a record containing a digest, which mode should the verifier use? Participants explain that the protocol must identify the signed input and mode unambiguously (new).

#### [A seed as the ML-KEM decapsulation key in FIPS 203](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5CT4NC_6zRI)
2024-04-17 to 2024-06-05 · 27 messages · 15 participants

**The opening message.** Participants propose deriving the entire ML-KEM decapsulation key from one 32-byte seed. They argue this would simplify validation, tie key components together, and allow implementations to cache expanded values for repeated use.

**Main positions.**

- A participant asks which protocol would gain protection from changing the key format if implementations still cache expanded keys. A proponent identifies protocols that accept private keys from another party as the case of concern.
- Some participants favor keeping the seed with an expanded key so either form can be exported. Others ask which representation a recipient should trust if the two disagree.
- Participants also propose incorporating the parameter set into key generation to reduce the risk of expanding a seed under the wrong parameters.

**Stand-out messages.**

- A proponent distinguishes accepting a serialized private key from another party from caching values expanded locally (message 3 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5CT4NC_6zRI/m/qc65eQ92AQAJ))
- NIST describes adding one parameter byte to the ML-KEM key-generation input and two to the ML-DSA input (message 19 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5CT4NC_6zRI/m/KyFx0sapAgAJ))

**Outcome in the thread.** NIST confirms parameter-set separation for FIPS 203 and 204, while the original proposal to derive the entire ML-KEM decapsulation key from one 32-byte seed receives no stated decision.

**For adopters.**

- What identifies the algorithm and parameter set when a key is stored as a seed? Participants recommend preserving that information with the key (new).

#### [Whether FIPS 203 would have a second public draft](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6u87csxbFBw)
2024-04-11 to 2024-05-19 · 15 messages · 9 participants

**The opening message.** A participant asks whether NIST will circulate a second draft after announcing changes to FIPS 203 at its conference. The specific questions concern which interface supplies randomness and how implementations may use key seeds.

**Main positions.**

- Some participants favor another review because small changes can affect compatibility and because the proposed interfaces’ key-binding properties still need analysis.
- Others say another formal comment period could delay hardware and certification work. Some support an informal working draft or further changes only for a serious security issue.

**Stand-out messages.**

- A participant says implementing, manufacturing, and testing secure hardware takes more than a year and explains how algorithm changes could disrupt certification preparations (message 9 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6u87csxbFBw/m/BVCP2izlAAAJ))
- NIST invites feedback on its conference slides and says it plans to publish final versions of FIPS 203, 204, and 205 as the next step (message 13 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6u87csxbFBw/m/W6yzm3DpAAAJ))

**Outcome in the thread.** NIST says it plans no second public draft, and a later request to share working text informally receives no recorded answer.

**For adopters.**

- Does support for storing seeds establish the key-binding properties a protocol needs? Participants disagree about what follows from the API change alone (new).

#### [Security analysis of Apple’s PQ3 protocol for iMessage](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/xwj8s8AR_Zc)
2024-02-22 to 2024-02-28 · 10 messages · 4 participants

**The opening message.** A participant shares a preprint analyzing PQ3 and says it has not yet been peer reviewed. The author welcomes ML-KEM and message padding but questions the symmetric key-update mechanism, the availability of protocol details, and the protection of message backups.

**Main positions.**

- The author argues that repeated key updates without a specified limit justify a worst-case analysis and reports a theoretical estimate of about 64 bits under one accounting of attack costs.
- A critic argues that the estimate omits attacker preparation and understates the work users must perform to reach the assumed chain lengths. The author says the paper treats preparation separately and describes the attacks as impractical.

**Stand-out messages.**

- A participant argues that PQ3’s use of signatures for message authentication costs it a deniability property available in Signal (message 2 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/xwj8s8AR_Zc/m/46HTzVDiAAAJ))
- The author acknowledges that readers could misinterpret the security estimate and promises to identify the costs included in each claim (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/xwj8s8AR_Zc/m/PwCSaduNAQAJ))

**Outcome in the thread.** The author promises clarification, and the final response continues to dispute the 64-bit characterization.

**For adopters.**

- What does the reported bit count measure? Participants distinguish work done during an attack, advance computation, and the number of key updates users would have to perform (new).

#### [FIPS certification of the X-Wing hybrid ML-KEM and X25519 construction](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6_D0mMSYJZY)
2024-01-29 to 2024-10-11 · 13 messages · 6 participants

**The opening message.** A participant asks whether X-Wing could qualify for FIPS certification once FIPS 203 is published. The post asks whether SP 800-56C covers the combined secrets and whether X-Wing’s fixed label can take the place of the specified counter.

**Main positions.**

- Some participants explore certification through an approved component and an approved key-derivation method. NIST replies that SP 800-56C then covered secrets established under SP 800-56A or 800-56B, which specified neither X-Wing component.
- Participants ask NIST to coordinate with the CFRG so implementers can choose combiners compatible with future guidance. NIST acknowledges the lack of guidance for achieving IND-CCA2 security with an ML-KEM hybrid.

**Stand-out messages.**

- NIST explains why it considers X-Wing outside the existing scope of SP 800-56C (message 4 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6_D0mMSYJZY/m/3DwwIAJXAwAJ))
- NIST later says it intends to allow SP 800-56C derivation methods on ML-KEM outputs and cautions that combining secrets can affect security against an active adversary (message 13 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6_D0mMSYJZY/m/5CQ0aiAhAQAJ))

**Outcome in the thread.** NIST points to forthcoming SP 800-227 guidance on combiners and an intended SP 800-56C update, without announcing certification of X-Wing.

**For adopters.**

- Does a hybrid inherit ML-KEM’s protection against an active adversary? NIST says the answer depends on how the shared secrets are combined (MC25).

#### [Distinguishing pure and pre-hash signatures in ML-DSA and SLH-DSA](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qsmP_5ZZx0g)
2024-01-09 to 2024-01-25 · 11 messages · 8 participants

**The opening message.** NIST reports a concern that a verifier could accept a signed digest as though the digest itself were the original content. It asks for comments on giving pure and pre-hash signatures distinct input prefixes, with a context string and, for pre-hashing, a hash identifier.

**Main positions.**

- Some participants favor handling the distinction in protocols and question the cost of implementing two modes. Others argue that a standard encoding would help protocols whose signed data does not identify the signature algorithm.
- Participants say pure SLH-DSA needs two passes over a message, which complicates streamed signing. Pre-hashing accommodates remote signers, but participants point out that it adds a collision-resistance assumption.

**Stand-out messages.**

- A participant explains that ML-DSA can process a streamed message in one pass, so it does not face the same buffering issue as SLH-DSA (message 5 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qsmP_5ZZx0g/m/Z8zXonyKAgAJ))
- A participant describes a qualified-signature workflow in which a user hashes data locally and sends the digest to a remote HSM for signing (message 8 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qsmP_5ZZx0g/m/ZNHC14l8BgAJ))

**Outcome in the thread.** NIST expresses a preference for separate modes and requests feedback, with no final choice recorded.

**For adopters.**

- How does the verifier know whether the signer received content or a digest? Participants say the distinction needs an unambiguous representation shared by both sides (new).

#### [Smaller SPHINCS+ signatures for keys with limited use](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9EhiPU2XgKs)
2024-01-08 to 2024-01-18 · 35 messages · 13 participants

**The opening message.** Two participants report a study of how much smaller SPHINCS+ signatures could be if each key signs fewer messages. They compare signing costs and examine how security changes when use modestly exceeds the design limit.

**Main positions.**

- Some participants request smaller parameter sets for offline roots and firmware signing. Others say a root’s lifetime allowance must leave room for unexpected revocations and additional certificates.
- Participants distinguish limiting total signatures from synchronizing a counter for every signature. Some describe gradual security loss with overuse, while others warn that distributed signers can exceed a low limit inadvertently.

**Stand-out messages.**

- A participant reports that proposed parameters matched RSA-3072 and ECDSA P256 verification speeds in an OpenTitan firmware benchmark (message 9 of 35, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9EhiPU2XgKs/m/GevKrIGUAgAJ))
- The study authors report adding results for a limit of 2¹⁰ signatures and for security level 5 (message 19 of 35, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9EhiPU2XgKs/m/P6uKV4SwAQAJ))

**Outcome in the thread.** NIST says any additional parameter sets would appear in a separate Special Publication to avoid delaying FIPS 205.

**For adopters.**

- Would verification be too slow for a firmware update? Participants report that the answer depends on the parameters, the platform, and how much signing time the application can afford (MC28).
- How much margin does an offline root need for unplanned signatures over its lifetime? Participants differ on the appropriate allowance (new).

#### [Variable-time division in Kyber implementations](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ldX0ThYJuBo)
2023-12-30 to 2024-01-18 · 17 messages · 11 participants

**The opening message.** Researchers report a second source of timing leakage in several Kyber implementations already patched for a message-decoding issue. They say compression during encryption also matters because decapsulation reuses that code with sensitive intermediate values.

**Main positions.**

- Participants distinguish operations on secret data from lookups whose access order is public and fixed. They identify secret-dependent timing during decapsulation as the concern.
- An implementer asks how to verify unfamiliar constants introduced by the fixes. Others explain their arithmetic origin and suggest documenting the operation centrally and testing it over all inputs.

**Stand-out messages.**

- A participant reports recovering a complete Kyber-512 key in two of three Raspberry Pi 2 trials involving the earlier decoding issue, which the participant calls KyberSlash1 (message 2 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ldX0ThYJuBo/m/uIOqRF5BAwAJ))
- An implementer reports that an independently written SPARK implementation produced division instructions under some compiler settings despite its memory- and type-safety proofs (message 7 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ldX0ThYJuBo/m/9ByugLQpBAAJ))

**Outcome in the thread.** Participants report fixes in Kyber-K2SO and crystals-go, and the latter’s maintainer says the research library was archived.

**For adopters.**

- Which timing issue did a library update fix? Participants distinguish KyberSlash1 in decoding from KyberSlash2 in compression and report that some implementations needed a second patch (new).

#### [ML-KEM test vectors for invalid inputs and rare cases](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aCAX-2QrUFw)
2023-12-17 to 2024-02-03 · 11 messages · 6 participants

**The opening message.** An implementer shares ML-KEM test vectors covering invalid keys, unusually long XOF reads, and intermediate values for debugging. They invite reports from other implementations and suggestions for cases the suite misses.

**Main positions.**

- One participant argues that even a large collection of test vectors cannot establish a safe fixed buffer size for rejection sampling.
- A contributor replies that the rare cases are meant to test whether SHAKE can supply more output when needed. They acknowledge the buffer risk and question whether making the hash function replaceable for testing could introduce another risk.
- Implementers favor identifying the two random inputs to key generation separately after finding that their order differs between the draft and reference code.

**Stand-out messages.**

- An implementer reports that the draft key-generation vectors passed after the two portions of the test entropy were reordered. (message 7 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aCAX-2QrUFw/m/5lk2PahAAQAJ))
- The vector author confirms the ordering difference and explains why comparison with the reference implementation had missed it. (message 8 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aCAX-2QrUFw/m/uz3a6xFgAQAJ))

**Outcome in the thread.** The vector author said they would reorder the inputs for Wycheproof or provide two separately labeled fields.

**For adopters.**

- Does passing the longest published test establish a maximum XOF read size? Participants explain that rejection sampling can require more output than any particular vector uses. (new)

#### [Variable-time division in Kyber reference software](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hWqFJCucuj4)
2023-12-15 to 2023-12-26 · 27 messages · 10 participants

**The opening message.** A participant reports finding division on a secret input in Kyber reference code and raises the possibility of timing leakage on some builds. They also ask NIST to reconsider draft wording that singles out floating-point computation when integer operations can exhibit timing variation.

**Main positions.**

- An implementer favors concrete guidance on compression in FIPS 203. Others favor a separately reviewed implementation guide or product testing for timing resistance.
- Some participants call for public notices because maintainers cannot identify everyone who copied the code. Others point to direct notifications and downstream users who track upstream changes.

**Stand-out messages.**

- A maintainer reports changes in two Kyber branches and cautions that an optimizing compiler still determines which instructions execute. (message 2 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hWqFJCucuj4/m/hAt3rLI-AAAJ))
- An implementer says a proof that execution was independent of secrets stalled on the division in their Rust code, leading the team to identify the same issue in the reference implementation. (message 17 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hWqFJCucuj4/m/VGN7Ql30AAAJ))

**Outcome in the thread.** Participants reported reference-code and downstream fixes, and the Kyber-K2SO implementers announced how they had addressed the issue.

**For adopters.**

- Does an upstream fix reach a library that copied the code? Participants tracked affected libraries individually and discussed how users would learn which versions needed patching. (new)

#### [Memory access in lattice sieving and Kyber-512 security estimates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sqyLiTAAHik)
2023-12-09 to 2023-12-11 · 11 messages · 3 participants

**The opening message.** A participant asks what supports NIST’s description of memory access in sieving as apparently unstructured. They cite a revised estimate of data movement and ask whether it changes NIST’s comparison of Kyber-512 with AES-128.

**Main positions.**

- The opening participant argues that grouping data into buckets makes a lower-cost scenario more concrete and warrants reassessing the likelihood NIST had assigned to it.
- The estimate’s author replies that the revision corrects a modeling error, that bucketing still entails substantial unstructured access, and that the calculation covers only part of an attack.

**Stand-out messages.**

- The estimate’s author explains that the model counts memory access and data movement for one subroutine, leaving out computation that could dominate the cost. (message 2 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sqyLiTAAHik/m/c67zJkw4AQAJ))
- The opening participant argues that a detailed description of the method gives the lower estimate more weight than it had when described as conjectural. (message 7 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/sqyLiTAAHik/m/ie6HPHqLAQAJ))

**Outcome in the thread.** The thread records no revised assessment from NIST.

**For adopters.**

- Does a lower estimate for moving data establish that Kyber-512 is easier to break than AES-128? The estimate’s author says that comparison exceeds what the model measures. (new)

#### [How many signatures must a signature scheme support per key?](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aIYzSPikoQE)
2023-12-09 to 2023-12-13 · 11 messages · 8 participants

**The opening message.** A participant asks where NIST specifies the minimum number of signatures a scheme must generate with one key. Their question concerns whether stateful and stateless hash-based schemes both run out of signatures.

**Main positions.**

- The questioner reads the call’s limit on chosen messages as an assumption for attack analysis. A NIST representative confirms that schemes were expected to retain their stated security for up to 2⁶⁴ signatures per key.
- Participants distinguish a stateful key that can be exhausted from a stateless scheme whose security can decline as the signature count rises.

**Stand-out messages.**

- A participant explains that SPHINCS+ can continue signing, while LMS or XMSS can return failure once a key is used up. (message 5 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aIYzSPikoQE/m/rRVLPZe1AQAJ))
- A NIST representative confirms the per-key security expectation and reports work on a special publication allowing a version of SPHINCS+ with smaller limits. (message 6 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/aIYzSPikoQE/m/02WZWy3CAQAJ))

**Outcome in the thread.** NIST clarified the 2⁶⁴ figure, and participants requested guidance showing how security changes beyond a parameter set’s limit.

**For adopters.**

- What happens when a signing key reaches its stated limit? Participants explain that the answer depends on the scheme and distinguish signing failure from gradual loss of security strength. (new)

#### [Interpreting the Goppa-McEliece-1409 decoding record](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WzgqEmAfnk8)
2023-12-04 to 2023-12-15 · 10 messages · 4 participants

**The opening message.** A participant asks what hardware and software accounted for a reported 30-hour solution to the Goppa-McEliece-1409 challenge. They ask how to reconcile that time with an earlier record and the challenge site’s estimate of relative difficulty.

**Main positions.**

- One participant uses estimates for specific challenge sizes to question the initial comparison and distinguishes modeled bit operations from hardware cycles.
- The team that solved the challenge attributes the elapsed time to a GPU implementation and an unusually short run relative to its own expectation.

**Stand-out messages.**

- A participant reports that CAT estimates a 2.46-bit increase in work from challenge 1347 to 1409 using the same modeled algorithm. (message 4 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WzgqEmAfnk8/m/cY5V6YDMAQAJ))
- The team reports using ten GPU-equipped desktop PCs. It estimates a 65-day mean solving time and about a 2% chance of finishing within 30 hours. (message 6 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WzgqEmAfnk8/m/HeGqEKDWAwAJ))

**Outcome in the thread.** The team identified its hardware and method and said it intended to publish a paper on the result.

**For adopters.**

- Is a record run a reliable estimate of typical attack cost? The team’s probability estimate shows how far one observed time can fall below its expected time for the same challenge. (new)

#### [Cloudflare’s comments on draft FIPS 203, 204, and 205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UqAj_vf-Q2U)
2023-11-26 to 2023-11-27 · 10 messages · 5 participants

**The opening message.** The sender forwards Cloudflare’s public comments on draft FIPS 203, 204, and 205. The covering message says the comments were submitted the previous week.

**Main positions.**

- Participants ask how to interpret the handshake-time graph and adoption percentages. The sender explains that the time axis is logarithmic, its labels were withheld pending clearance, and the 1.7% figure includes both TLS 1.3 over TCP and QUIC.
- One participant questions whether concatenating two shared secrets satisfies SP 800-56C Rev. 2. Others point to the document’s hybrid construction and explain where TLS applies its KDF.

**Stand-out messages.**

- A participant explains that the draft construction uses round-three Kyber, which has its own KDF step, and that TLS also processes the concatenated secrets and session transcript. (message 7 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UqAj_vf-Q2U/m/MpvHZqFVAQAJ))
- The sender identifies separate TLS and HPKE drafts that both use the name X25519Kyber768Draft00. (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UqAj_vf-Q2U/m/RsLtNzpeAQAJ))

**Outcome in the thread.** The participant who had understood X25519Kyber768Draft00 as HPKE-only acknowledged the two distinct protocol constructions.

**For adopters.**

- Does a TLS 1.3 connection necessarily use the hybrid exchange? The sender describes hybrid use as a measured subset of inbound TLS 1.3 connections. (MC10)

#### [Finding SPHINCS+ implementations for draft and final FIPS 205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3zcJKK19Eb4)
2023-11-22 to 2026-02-13 · 10 messages · 5 participants

**The opening message.** A participant evaluating SPHINCS+ as an emergency fallback for a blockchain application asks for reference code matching the latest NIST draft. They say they could not locate it in the expected repository.

**Main positions.**

- A participant identifies `consistent-basew` as the branch matching the draft. When the question returns for final FIPS 205, respondents identify implementations with different purposes and testing histories.
- The questioner also asks whether publishing part of a seed exposes the rest. A respondent says the answer depends on using a cryptographically secure random bit generator of suitable strength.

**Stand-out messages.**

- A NIST representative points to the readable C# implementation used to generate validation tests and says its design does not prioritize speed or security. (message 7 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3zcJKK19Eb4/m/OwOXMUKWBAAJ))
- An implementer reports checking an AVX2 implementation against NIST’s published keys and signatures, while noting that full ACVP testing had not been performed. (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3zcJKK19Eb4/m/WxHA8IKWBAAJ))

**Outcome in the thread.** The later questioner said they would examine the two suggested implementations.

**For adopters.**

- What does it mean for code to match FIPS 205? Participants distinguish matching a particular draft, generating validation tests, and checking an implementation against published vectors. (new)

#### [Draft FIPS 203, 204, and 205 comment deadline and proposed signing contexts](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XqJsNIx6uJ0)
2023-11-21 to 2023-11-23 · 11 messages · 7 participants

**The opening message.** NIST reminds readers that comments on the three initial public drafts are due November 22, 2023. It describes FIPS 203 as covering key establishment and FIPS 204 and 205 as covering digital signatures.

**Main positions.**

- A participant proposes a flag to distinguish direct signing from prehashing and a context string to distinguish uses such as standalone and composite signatures.
- Critics argue that another interface parameter adds complexity and that protocols sharing a key still need joint analysis. The proposer replies that CMS cannot always authenticate the distinction itself and that defaults could preserve a simple signing interface.
- Some participants favor deferring changes pending more analysis. Another argues that accommodating future modes requires reserving distinct inputs from the outset.

**Stand-out messages.**

- A participant explains that once every input string is valid for ordinary signing, a later mode cannot claim a disjoint set of inputs without an earlier reservation. (message 9 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XqJsNIx6uJ0/m/5zwvYlW7AAAJ))
- The proposer acknowledges that a generic context could serve both purposes and says the proposal had no LAMPS consensus. (message 10 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/XqJsNIx6uJ0/m/Ezda95O8AAAJ))

**Outcome in the thread.** NIST clarified how to submit formal comments, and the thread records no decision on the signing proposal.

**For adopters.**

- Can a verifier tell whether a signature was created for standalone or composite use? Participants ask what authenticated context the protocol provides. (new)

#### [Proposal to remove direct two-pass signing from draft FIPS 205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MTC3eCUD3Dw)
2023-11-21 to 2023-11-22 · 11 messages · 7 participants

**The opening message.** A participant proposes that SLH-DSA always sign a digest computed from the public key and message. They argue that this would avoid reading the message twice and prevent a verifier from confusing a signed digest with a directly signed message.

**Main positions.**

- The proposer argues that two dependent passes make direct signing difficult for streamed data. Some participants favor keeping both modes with a standardized way to distinguish them.
- A participant objects that mandatory prehashing would give up protection against hash collisions provided by randomized hashing. Others argue that an application can authenticate the mode or consistently use one mode per key.

**Stand-out messages.**

- A participant distinguishes two readings of the draft: selecting prehashing once for every message under a key, or selecting it separately according to message length. They argue for the first reading. (message 8 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MTC3eCUD3Dw/m/okd1cSx2AAAJ))
- The proposer explains that direct SLH-DSA signing needs a result from the first pass before the second can start, which matters when the input cannot be read again. (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MTC3eCUD3Dw/m/XNOEM3yKAAAJ))

**Outcome in the thread.** The thread ends without a stated decision on removing direct signing or distinguishing the modes in FIPS 205.

**For adopters.**

- If an application accepts both messages and precomputed digests, how does the verifier know which was signed? Participants discuss authenticated mode information and consistent use of each key. (new)

#### [Kyber decapsulation key storage and interface design](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IW2wVsK59x8)
2023-11-17 to 2023-11-20 · 16 messages · 8 participants

**The opening message.** A participant proposes removing the encapsulation key from Kyber’s decapsulation key and passing it separately during decapsulation. They estimate that devices storing both outputs could thereby avoid duplicating 800 to 1,568 bytes per key pair.

**Main positions.**

- The proposer wants constrained devices to avoid duplicate storage without regenerating keys from a seed, which they say adds runtime and side-channel hardening costs.
- Others favor a self-contained decapsulation key because a caller supplying two keys could accidentally pair the wrong ones. They point out that implementations can extract the public portion for distribution.
- Participants also discuss whether separating public and secret inputs would simplify tools that check how secret data flows through code.

**Stand-out messages.**

- The proposer suggests revising the key-generation description so readers can see where the public key is stored while retaining the existing encapsulation and decapsulation interfaces. (message 9 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IW2wVsK59x8/m/YLC1pUixCQAJ))
- A participant notes that a separate public-key argument would require specifying what decapsulation does when the supplied keys do not match. (message 11 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IW2wVsK59x8/m/OREo6A4MCgAJ))

**Outcome in the thread.** The final participant favored retaining the interface, and the thread records no NIST decision.

**For adopters.**

- Must a device store the encapsulation key twice? Participants describe extracting it from the decapsulation key when the storage format permits. (new)

#### [BSI’s report on quantum computer development and its PQC guidance](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/wF2c2cwBnNI)
2023-11-14 to 2023-11-17 · 18 messages · 10 participants

**The opening message.** A participant shares BSI’s updated report and interprets it as placing a cryptographically relevant quantum computer at least a decade away, and more likely two. They also cite BSI’s encouragement to move ahead with PQC migration.

**Main positions.**

- Participants ask whether BSI’s recommendations of FrodoKEM and Classic McEliece conflict with NIST’s selections. A conference attendee reports that BSI expected to retain those schemes and add selected NIST algorithms.
- Some participants worry that divergent specifications and restricted access to ISO material could complicate adoption. Others point to publicly available proposals submitted to ISO.
- Participants agree that development could speed up or slow down but differ on whether a proposed two-way quantum computing approach merits consideration.

**Stand-out messages.**

- An attendee reports that a BSI representative described TR-02102 as listing acceptable algorithms while allowing others with sufficient justification. (message 4 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/wF2c2cwBnNI/m/mA0Ux9BhCAAJ))
- A FrodoKEM implementer reports that the ISO proposal adds variants for ephemeral use and that an earlier specification gives more implementation detail. (message 11 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/wF2c2cwBnNI/m/LMJdENBsCAAJ))

**Outcome in the thread.** Participants identified BSI’s existing recommendations and reported expected additions, with no revised guideline announced in the thread.

**For adopters.**

- Does a forecast measured in decades justify waiting to migrate? The opening participant cites BSI’s call to proceed despite uncertainty about timing. (MC04)

#### [CSIDH, Swoosh, and non-interactive key exchange on constrained networks](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/y_nQ3xMDRy8)
2023-11-10 to 2023-11-23 · 11 messages · 6 participants

**The opening message.** A participant welcomes Swoosh as a lattice-based non-interactive key exchange and asks about differing estimates of CSIDH’s quantum security. They identify EDHOC and Group OSCORE as protocols whose existing key exchanges would need redesign to use a KEM.

**Main positions.**

- Some participants argue that small radio frames and long waits between transmissions can make message size the dominant cost. Others note that CSIDH’s computing and battery demands also matter on constrained devices.
- Participants discuss whether a short-lived, low-value use such as a disposable transit ticket justifies a smaller security margin, while pointing out that some devices protect data that remains valuable for years.
- Some favor studying protocol changes using available KEMs and ask for reproducible network conditions under which to compare them with non-interactive alternatives.

**Stand-out messages.**

- The opening participant identifies the 6TiSCH join process using EDHOC as a deployed example for investigating constrained key exchange. (message 10 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/y_nQ3xMDRy8/m/uChSDxQVCAAJ))
- A participant asks for distributions of delay, throughput, and bit errors, explaining why average network figures alone would make a poor benchmark. (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/y_nQ3xMDRy8/m/uI1nU5iuAAAJ))

**Outcome in the thread.** Participants identified deployment examples but reported no comparative benchmark or resolution of the CSIDH parameter question.

**For adopters.**

- Is PQC too large or slow for a constrained radio link? Participants say the answer depends on frame size, transmission delays, available computation, and how often key exchange runs. (MC28)

#### [Evidence for a claimed RSA-2048 break](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YqOWvwmwU7s)
2023-11-02 to 2023-11-02 · 11 messages · 8 participants

**The opening message.** A participant relays a claim that a quantum computing technique broke RSA-2048 on an ordinary phone or desktop computer. The post asks whether the claim is credible.

**Main positions.**

- Several participants say the claim could be checked independently if the claimant published the factors of a known challenge number or produced a verifiable signature.
- One participant asks whether simulated quantum methods could threaten RSA-2048. Others question what computation the paper actually describes and what the claimed hardware demonstrates.

**Stand-out messages.**

- A participant identifies two forms of evidence readers could verify for themselves: factors of a published RSA challenge number or a signature made using the corresponding key (message 2 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YqOWvwmwU7s/m/U1CnSwlSBAAJ))
- A participant who obtained the paper reports that it gives no description of the quantum circuits used and conflates classical processors with quantum computers (message 3 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YqOWvwmwU7s/m/m4ph2PRmBAAJ))

**Outcome in the thread.** No message in the digest supplies the requested factors or a verifiable signature.

**For adopters.**

- Does this announcement establish that RSA-2048 is already broken? Participants ask for a result that others can verify against a known key. (MC01)

#### [Hash choices in draft FIPS 203 and FIPS 204](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SPTpYEP7vRg)
2023-10-30 to 2023-11-19 · 17 messages · 11 participants

**The opening message.** NSA proposes that the drafts define their hash functions consistently, clarify how SHAKE supplies additional output, and fix one hash primitive per parameter set. It suggests SHA-2 could ease deployment on devices that already implement it.

**Main positions.**

- Supporters of SHA-2 emphasize reuse of validated implementations and existing hardware, particularly on devices that already need SHA-2 for other purposes.
- Other participants favor retaining SHAKE and SHA-3. They cite the cost of redesigning hardware, prior analysis of the submissions, and the work needed to protect implementations against side channels.
- Participants on both sides see value in clarifying how an implementation can request more SHAKE output when the required length is unknown at the start.

**Stand-out messages.**

- A participant reports that chip designs already in development integrate the hash functions closely with ML-KEM and ML-DSA, so changing them would require substantial verification work (message 5 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SPTpYEP7vRg/m/QyStDwX4AgAJ))
- NIST says replacing SHAKE and SHA-3 with SHA-2 would be a significant departure from the third-round submissions and that it wants to minimize such changes (message 14 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SPTpYEP7vRg/m/SHZUHAaMCQAJ))

**Outcome in the thread.** NIST says it has no current plans to consider the substitution and will evaluate comments after the deadline.

**For adopters.**

- Could each deployment choose its own hash? Even the proposed change would fix the choice per security level for interoperability. (new)

#### [Reporting ML-KEM decapsulation failures to callers](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0UdV6dk7ViE)
2023-10-11 to 2023-10-12 · 14 messages · 7 participants

**The opening message.** A team asks whether ML-KEM decapsulation may return a status code telling the caller whether it received the expected key or a rejection key. It argues that an early failure signal could save time in safety-critical systems.

**Main positions.**

- Supporters say protocols often detect a key mismatch later anyway, through key confirmation or a timeout, and ask what security is gained by waiting.
- Others argue that directly revealing ciphertext validity can tell an observer more than a later protocol failure. Participants also dispute whether similar security bounds establish that explicit and implicit rejection are equally secure.

**Stand-out messages.**

- A participant explains that an observer who does not know the expected shared key may be unable to tell from key confirmation whether the recipient used a rejection key (message 10 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0UdV6dk7ViE/m/y8gtYVdaBAAJ))
- Authors of a cited proof say their bounds are similar when memory overhead is set aside, but the bounds leave room for explicit rejection to be weaker (message 14 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0UdV6dk7ViE/m/grLtoXaEBAAJ))

**Outcome in the thread.** The thread ends without a NIST ruling on whether the proposed status code would comply.

**For adopters.**

- Would an early error code reveal anything that key confirmation does not? Participants say the answer depends in part on what the observer already knows about the key. (new)

#### [Known-answer tests for draft ML-KEM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VR46ff3LtQs)
2023-10-05 to 2023-10-23 · 32 messages · 15 participants

**The opening message.** A participant asks where to find known-answer test vectors for ML-KEM. The request is for a link to the expected results.

**Main positions.**

- Some participants want official vectors for each draft so independent implementations can check their interpretation before the standard is final.
- Others share community-generated vectors, recommend identifying the precise draft tested, and point out that tests with malformed inputs can uncover additional errors.
- Implementers trace differences in expected outputs to details including the order of random inputs and the row and column indices used to generate a matrix.

**Stand-out messages.**

- An implementer reports that two independent implementations following draft FIPS 203 interoperated in testing limited to the 768 parameter set (message 20 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VR46ff3LtQs/m/PqZCzQd7AAAJ))
- Another implementer reproduces those vectors and explains that they use the draft’s index order, which differs from the Kyber specification (message 22 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VR46ff3LtQs/m/b-9NVp61AAAJ))
- NIST says it intends compatibility with Kyber’s third-round PKE and presents two ways to express the matrix operations (message 24 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VR46ff3LtQs/m/53iA1F0xAAAJ))

**Outcome in the thread.** Participants reproduce a set of draft vectors, while the choice of matrix notation remains open.

**For adopters.**

- Which version and parameter set does a passing test cover? The reported match was specific to one draft interpretation and one parameter set. (new)

#### [Comparing Kyber-512 security estimates with AES-128](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W2VOzy0wz_E)
2023-10-03 to 2023-11-06 · 96 of 122 messages · 25 participants

**The opening message.** A participant challenges NIST’s interpretation of how memory access affects the cost of attacking Kyber. The participant asks NIST to withdraw its comparisons with AES and stop standardizing Kyber-512 because it might fall below AES-128.

**Main positions.**

- The critic argues that the cited estimate uses an attack iteration count as its baseline and that applying the same increase to a bit-operation count overstates the security margin.
- NIST defends its reading of the cited analysis and says several methods support its judgment about the cost of known attacks. Other participants ask for comparisons that apply the same cost model to AES and Kyber.
- Some participants consider Kyber-512 useful even if its security falls slightly below AES-128. The critic asks how much protection adopters can expect if the size of that gap is uncertain.

**Stand-out messages.**

- NIST says the two estimates the critic compares include different costs and stands by its assessment of all three Kyber parameter sets under realistic models (message 13 of 96, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W2VOzy0wz_E/m/UGeTmPCqBAAJ))
- The critic argues that total memory-access and bit-operation costs should be added and requests a correction to NIST’s account (message 89 of 96, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/W2VOzy0wz_E/m/efW8VoJ6BAAJ))

**Outcome in the digest.** The collected messages record no resolution of the disputed estimate.

**For adopters.**

- How much confidence should an AES comparison carry? Participants disagree about how memory costs and the choice of baseline affect the comparison. (new)

#### [Tracking changes from Kyber and naming draft algorithms](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/I4SLB8zyDnQ)
2023-09-29 to 2023-10-12 · 19 messages · 8 participants

**The opening message.** A participant asks whether NIST or anyone else is tracking differences between the public draft and the eventual standard. The request covers both the bytes sent on the wire and what senders and receivers are expected to do.

**Main positions.**

- Participants point to section 1.3 of each draft for differences from the original submission. Others want version-specific names so implementers can tell which draft they are testing.
- Some favor using submission names during experimentation. Others say a name such as Kyber may already denote a particular submission and that interim identifiers can persist in stored data.

**Stand-out messages.**

- A participant proposes using round numbers for Dilithium submissions, `ML-DSA-ipd` for the initial public draft, and `ML-DSA` for the final standard (message 8 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/I4SLB8zyDnQ/m/MqvBp4RkAwAJ))
- An implementer says a system for encrypted data at rest will use Dilithium signature keys in lifelong trust anchors, leaving future software to handle the interim identifiers (message 11 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/I4SLB8zyDnQ/m/mm76uYRPBAAJ))

**Outcome in the thread.** A participant reports that a naming change identifying Dilithium with the third-round submission was merged, and two participants favor `ML-KEM-ipd-768` for the draft parameter set.

**For adopters.**

- Could two systems using the same algorithm name implement different versions? Participants propose recording the submission round or draft alongside the parameter set. (new)

#### [Public-key validation in draft ML-KEM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ivu1i2uIbwY)
2023-09-27 to 2023-09-28 · 17 messages · 7 participants

**The opening message.** A participant summarizes three ways to handle a public key with out-of-range coefficients: reject it, reduce the coefficients and hash the received bytes, or reduce them and hash the re-encoded key. The participant reports that a prior discussion favored the second option.

**Main positions.**

- Supporters of removing the modulus check say the new error case complicates callers and catches only one kind of faulty key. They distinguish this check from enforcing the required input length.
- Supporters of keeping the check favor rejecting visibly malformed input. They argue that deployed systems already need error handling for failures in hardware or randomness generation.

**Stand-out messages.**

- A participant who favors dropping the modulus check supports retaining length checks, explaining that a wrong-length key or ciphertext has no defined interpretation in Kyber (message 4 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ivu1i2uIbwY/m/2qtVWllDAQAJ))
- A team supporting the draft asks how much the check costs relative to encapsulation and how callers would safely handle a randomness-source failure if they ignored return codes (message 6 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ivu1i2uIbwY/m/mBGhNb8UAgAJ))

**Outcome in the thread.** The discussion ends without a decision on retaining the modulus check.

**For adopters.**

- Would dropping this check let callers ignore all errors? Participants distinguish malformed coefficients, wrong-length inputs, and failures of the randomness source. (new)

#### [Matrix index order in draft ML-KEM and Kyber](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s-C-zIAeKfE)
2023-08-28 to 2023-10-20 · 10 messages · 6 participants

**The opening message.** A participant notices that an encryption step in draft FIPS 203 labels a matrix differently from the corresponding step in third-round Kyber. They ask whether the placement of the transpose changes compatibility even if each scheme works on its own.

**Main positions.**

- One reading treats the difference as a missing transpose or a change of notation. Some participants find the draft easier to read because key generation and encryption describe sampling in the same way.
- Others trace the row and column indices into the XOF and find a separate difference: the same seed can produce different matrices under the two specifications. They ask that the index order be corrected or the change documented.

**Stand-out messages.**

- A NIST representative acknowledges consulting the wrong equation to identify the row index and says the intention was compatibility with third-round Kyber (message 6 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s-C-zIAeKfE/m/Y4d7BsxyAAAJ))
- A participant explains that both specifications are internally consistent but pass the row and column to the XOF in opposite orders during key generation (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/s-C-zIAeKfE/m/aYZqxEnVAAAJ))

**Outcome in the thread.** A participant reports raising the index-order discrepancy through an official comment.

**For adopters.**

- Can a successful test between two copies of one implementation establish compatibility with another version? Participants identify an index difference that such a test could miss. (new)

#### [NIST requests comments on draft FIPS 203, 204 and 205](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EKoI0u_PuOw)
2023-08-24 to 2025-04-12 · 15 messages · 9 participants

**The opening message.** NIST announces initial public drafts of FIPS 203 for key establishment and FIPS 204 and 205 for digital signatures. It invites comments through November 22, 2023.

**Main positions.**

- Participants request test vectors or a worked example to check interoperability. NIST agrees that vectors matter and explains that publishing them separately makes updates easier.
- Participants question whether the ML-DSA size table reflects changes to the algorithm. NIST confirms discrepancies in both signature and private-key lengths.
- Researchers separately question the quantum attack cost estimates used in the drafts and report submitting details to NIST.

**Stand-out messages.**

- NIST says it will put example values on its Computer Security Resources Center page and announce their availability (message 5 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EKoI0u_PuOw/m/EJWyWH96AAAJ))
- NIST confirms signature lengths of 3,309 bytes for ML-DSA-65 and 4,627 bytes for ML-DSA-87 (message 10 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EKoI0u_PuOw/m/xQVnr5D0AQAJ))
- A reply confirms private-key lengths of 2,560, 4,032 and 4,896 bytes for the three ML-DSA parameter sets (message 12 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EKoI0u_PuOw/m/b02zPvomBAAJ))

**Outcome in the thread.** NIST says it will correct the ML-DSA lengths in the final FIPS and publish the test vectors separately.

**For adopters.**

- Which byte lengths should an implementation expect? Participants found that the draft table did not reflect increases in the sizes of individual fields. (new)

#### [Reported attacks and revisions for EagleSign and eMLE-Sig 2.0](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zas5PLiBe6A)
2023-07-17 to 2024-04-02 · 20 messages · 5 participants

**The opening message.** A participant reports that EagleSign signatures reveal statistical information about the signing key. They challenge the security proof because it models a signature component as uniform while its observed distribution depends on the key.

**Main positions.**

- Participants report recovering EagleSign key material from signatures. The EagleSign team acknowledges the work and says it is testing other variants.
- In a separate exchange on eMLE-Sig 2.0, a submitter challenges an attack tested with the wrong parameters. The researcher retracts that result and reports a separate signature-leakage attack, which the submitter acknowledges.
- The eMLE-Sig team proposes revisions. Researchers report that an early revision still leaks enough information to recover the key.

**Stand-out messages.**

- A participant reports recovering one EagleSign secret matrix from 300 signatures for EagleSign3 and 500 for EagleSign5, and another matrix from 2,000 signatures for either set (message 4 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zas5PLiBe6A/m/p_pevgyFBQAJ))
- Another participant reports recovering signing keys for 83 of 100 eMLE-Sig level-1 public test keys and checking that the recovered keys could produce forgeries (message 11 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zas5PLiBe6A/m/AKIzf2q8BgAJ))

**Outcome in the thread.** The EagleSign team reports testing variants, and the eMLE-Sig team later announces an updated C implementation and performance evaluation.

**For adopters.**

- How broadly does a reported break apply? Participants distinguish the two candidates, the parameter sets tested, and successive revisions of eMLE-Sig. (MC06)

#### [Quantum-resistance claims for Wrapped Raqcoin](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ghQUbu7r-Zg)
2023-06-29 to 2023-07-09 · 13 messages · 8 participants

**The opening message.** A promotional post announces a trading pair for Wrapped Raqcoin and describes how it can be converted to Raqcoin. It claims that the underlying coin can resist quantum attacks.

**Main positions.**

- Participants challenge the security claim, citing a reported break of the Rainbow signature scheme they say Raqcoin uses. One also asks for evidence that an advertised reward for breaking the scheme was paid.
- Several participants ask that promotion and cryptocurrency discussion move off the forum. One replies that claims of NIST approval warrant a public correction.

**Stand-out messages.**

- A response asks the promoter to stop sending advertisements and identifies discussion of NIST’s standardization project as the forum’s purpose (message 2 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ghQUbu7r-Zg/m/bENVcD4lAQAJ))
- A participant points to a published demonstration of a break of Rainbow as grounds for disputing the coin’s security claim (message 9 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ghQUbu7r-Zg/m/Wo-YHkAhAQAJ))

**Outcome in the thread.** The thread records requests to stop the promotion and no technical response from the promoter to the Rainbow objection.

**For adopters.**

- What supports the product’s quantum-resistance claim? Participants focus on the particular signature scheme the product uses and the evidence about that scheme. (MC20)

#### [Planned changes to Dilithium signing and hash lengths](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3pBJsYjfRw4)
2023-04-20 to 2024-02-23 · 17 messages · 10 participants

**The opening message.** NIST proposes hedged signing for its Dilithium-based standard, combining fresh randomness with a value derived using the private key while retaining deterministic signing. It also proposes doubling the length of the public-key hash and invites objections.

**Main positions.**

- Implementers favor a fixed-length randomness input to simplify testing and support both signing modes through one interface. They also raise concerns about protecting deterministic signing against physical attacks.
- Some implementers propose sampling signing randomness directly on constrained devices to reduce memory and masking costs. A NIST representative cites the additional specification, testing and review this option would require.
- A participant argues that the challenge hash also needs to be longer at higher security levels to bind a signature to its message.

**Stand-out messages.**

- A NIST representative says direct sampling could benefit some platforms but would be difficult to include in the FIPS, and leaves open a later separate publication (message 8 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3pBJsYjfRw4/m/0gM50GqdBAAJ))
- NIST announces planned challenge-hash lengths of 256, 384 and 512 bits for categories 2, 3 and 5, and a 256-bit randomness input set to zero for deterministic signing (message 15 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3pBJsYjfRw4/m/A4gtUaCwAQAJ))

**Outcome in the thread.** NIST announces revised plans, and later participants request clarification of the security properties claimed beyond unforgeability.

**For adopters.**

- Are deterministic and hedged signing interchangeable for device security? Implementers describe different fault and side-channel protection needs even with a common interface. (new)

#### [A wager on quantum factoring of RSA-2048 before 2050](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dezGXaKNNlU)
2023-04-18 to 2023-06-29 · 28 messages · 16 participants

**The opening message.** A participant offers $2,050 on the prediction that no quantum computer will factor the RSA-2048 challenge number before 2050. The participant asks NIST and NSA for a timeline and questions whether industry needs to migrate on the same schedule as systems protecting long-lived government secrets.

**Main positions.**

- Some participants expect a public factorization before 2050. Others point to unresolved engineering problems and the difficulty of predicting when a machine could do it.
- Participants distinguish the odds someone will accept in a wager from the risk an organization can tolerate. They also ask what public evidence would establish that a quantum computer produced the factors.

**Stand-out messages.**

- One participant uses SP 800-57 to argue that data needing 50 years of protection would warrant migration 40 years earlier than data needing ten years. (message 6 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dezGXaKNNlU/m/T5KjQ7zVBgAJ))
- A participant accepts the even-odds bet and asks what date the proposer would choose if a 5% chance of being unprepared were already too high. (message 16 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dezGXaKNNlU/m/pRBJ_FaCAAAJ))

**Outcome in the thread.** The proposer accepted four takers and closed the wager to further entries.

**For adopters.**

- Does one migration deadline fit every use? Participants argue that the required confidentiality period and the acceptable risk of migrating late both matter. (MC27)

#### [Proposed changes to Kyber’s FO transform](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WFRDl8DqYQ4)
2023-04-06 to 2023-05-30 · 38 messages · 17 participants

**The opening message.** The Kyber team proposes removing the ciphertext hash from the shared key on successful encapsulation while retaining the public-key hash and implicit rejection. The team says this simplifies security proofs and reports about 17% faster encapsulation in its AVX2 implementation.

**Main positions.**

- Some participants say removing the ciphertext hash can shift work into a hybrid key exchange. Others point out that TLS already hashes the ciphertext as part of its transcript.
- Participants separately debate hashing the fresh random input. Supporters want to avoid exposing raw generator output to the recipient. Critics question the cost and say hashing cannot supply missing entropy.

**Stand-out messages.**

- A participant reports that removing the random-input hash reduced encapsulation cycles by 2.3% to 3.2% across three AVX2 parameter sets, with smaller reductions on another platform. (message 35 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WFRDl8DqYQ4/m/d8SFB2RhAAAJ))
- A NIST representative says the draft targets FIPS-certifiable implementations and argues that an extra hash offers limited protection if the system’s random generator is compromised. (message 38 of 38, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WFRDl8DqYQ4/m/MRa5O0CvAAAJ))

**Outcome in the thread.** NIST said it planned to incorporate the proposed FO change and omit the separate random-input hash from the draft.

**For adopters.**

- Where does a hybrid protocol bind the ciphertext to the final key? Participants say the answer affects whether removing a hash from Kyber saves work across the full exchange. (new)

#### [Reported RSA key recovery on a quantum simulator](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Bcc_AGQwLKc)
2023-02-20 to 2023-02-22 · 12 messages · 8 participants

**The opening message.** A participant reports recovering an RSA private key using a quantum simulator. The post gives a figure of 58 simulated qubits and a runtime of about one hour and 54 minutes, but leaves the RSA key length unspecified.

**Main positions.**

- Respondents ask how large the factored number was and whether the method scales. They argue that a 14-bit example gives little evidence about deployed RSA key sizes.
- The original poster says the method applies to other five-digit semiprimes. Respondents question what a noiseless simulation establishes about performance on quantum hardware.

**Stand-out messages.**

- A participant identifies the example as 14 bits and draws attention to the gap between that size and 512- or 2048-bit RSA. (message 3 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Bcc_AGQwLKc/m/JgJHxZC0AQAJ))
- The original poster clarifies that the example had five decimal digits and that the quantum simulator ran on a classical computer. (message 6 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Bcc_AGQwLKc/m/g7YXyZXsAQAJ))

**Outcome in the thread.** The poster clarified the size and computing platform, and the thread reports no recovery of a deployment-sized RSA key.

**For adopters.**

- Does a report of RSA key recovery mean deployed encryption is already broken? Participants ask for the modulus size, the computing platform and evidence that the method scales. (MC01)

#### [AI-assisted cryptanalysis and cryptographic design](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/w4o-VCza_so)
2023-02-19 to 2026-08-28 · 24 messages · 17 participants

**The opening message.** A participant asks whether AI could discover attacks on cryptographic schemes or design new ones. The post asks how the community might prepare if only a few actors had access to such capabilities.

**Main positions.**

- Some participants suggest AI could uncover weaknesses earlier and help design schemes. Others question whether success on other tasks transfers to the mathematical problems underlying cryptography.
- Participants see a role for machine learning in finding implementation flaws. They disagree about how much a reported side-channel result says about AI’s ability to discover new attacks.

**Stand-out messages.**

- A participant says a reported Kyber result concerned leakage from a particular masked implementation and describes machine learning as an established tool for studying side channels. (message 12 of 24, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/w4o-VCza_so/m/OF9J7b4UAgAJ))
- A participant proposes audited access to advanced models for researchers and a computing allocation for AI-assisted evaluation of each standardization candidate. (message 24 of 24, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/w4o-VCza_so/m/Cqs6bLkAEgAJ))

**Outcome in the thread.** The thread ends with a proposal for a research program and no stated decision on it.

**For adopters.**

- What does an AI-assisted attack on a post-quantum scheme establish? Participants distinguish evidence about a particular implementation from evidence about the underlying algorithm. (MC39)

#### [NIST’s online PQC seminar series](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iQtZMbP-n_Y)
2023-02-13 to 2025-01-03 · 28 messages · 3 participants

**The opening message.** NIST invites proposals for hour-long online PQC seminars roughly every two to three weeks. It gives priority to presentations, implementations and attacks involving candidates for its additional signature call, and says presenting is optional and carries no evaluation advantage.

**Main positions.**

- NIST repeatedly invites community talks. Announcements cover signature candidates as well as topics such as attack-cost estimates, quantum computing and code-based candidates.
- A participant flags a clash with a PQC conference. The organizer says scheduling conflicts are difficult to avoid and points attendees to recordings and slides.

**Stand-out messages.**

- NIST announces that recordings of seminars 11 through 16 are available online. (message 21 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iQtZMbP-n_Y/m/EpMsWnVeAwAJ))
- NIST announces three talks on the fourth round of standardization, with one talk for each code-based candidate. (message 23 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/iQtZMbP-n_Y/m/9msBu24UAQAJ))

**Outcome in the digest.** NIST announced that the series would continue on January 7, 2025, with a seminar on predicting error floors in QC-MDPC codes.

**For adopters.**

- Does a seminar invitation signal that NIST favors a candidate? NIST says a presentation gives a submission no special consideration during evaluation. (new)

### 2020–2022 (44 threads)

#### [Falcon-512 key recovery from a seed and signature length](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3Cu70s0doYY)
2022-12-27 to 2023-09-01 · 17 messages · 10 participants

**The opening message.** A participant considering Falcon-512 for a blockchain asks whether a wallet can regenerate its private key from a seed phrase. After observing variable-length signatures in liboqs, the participant asks about the maximum length and the security of signing repeatedly to select the shortest result.

**Main positions.**

- Respondents describe repeatable key generation from a seed and say Falcon can reconstruct its public key from its private key. An implementer cautions that other schemes and library interfaces may offer different capabilities.
- One participant says the latest Falcon version has fixed-size signatures. Another reports variable-length output from the round-three reference implementation and asks for clarification.

**Stand-out messages.**

- A participant points to `falcon_make_public` as a way to reconstruct a Falcon public key. (message 7 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3Cu70s0doYY/m/NLGhbQeXAQAJ))
- A PQClean implementer explains that the library follows the NIST API and suggests storing both keys when an application needs both. (message 10 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3Cu70s0doYY/m/KhFzmtuLAgAJ))

**Outcome in the thread.** Participants identified a Falcon public-key recovery function, while the signature-length discrepancy and the question about selecting the shortest signature remained unresolved.

**For adopters.**

- Can a wallet restore everything needed to spend funds from its backup? Participants distinguish Falcon’s ability to reconstruct a public key from the functions a wallet library exposes. (new)

#### [Implicit rejection and side-channel protection in Kyber](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJ31w0QSmIM)
2022-12-16 to 2022-12-20 · 12 messages · 7 participants

**The opening message.** Participants studying side-channel protection ask how to protect `z`, the long-term secret Kyber uses to derive a key when it rejects a ciphertext. They describe the cost of protecting that computation and suggest explicit rejection or randomizing the rejection value.

**Main positions.**

- Some participants favor reporting failure directly to simplify protected implementations and let applications react sooner. Others warn that changing the rejection value can make failures observable and undermine security assumptions.
- Researchers say available proofs give explicit and implicit rejection similar bounds for Kyber under the assumptions they study. Another participant questions what those bounds establish about actual attack costs.

**Stand-out messages.**

- A participant reports that proofs for ephemeral key exchange in TLS 1.3 and KEMTLS needed to account for a decapsulation query, despite an initial expectation that protection against chosen plaintexts would suffice. (message 7 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJ31w0QSmIM/m/MtIlvjTcBAAJ))
- A participant explains that two variants can share the same lower bound on security while their actual security levels differ. (message 12 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJ31w0QSmIM/m/Qw2S55lBBQAJ))

**Outcome in the thread.** The thread ends without an agreed change to Kyber’s rejection mechanism or its side-channel protection.

**For adopters.**

- Can an implementation expose decapsulation failure to save work? Participants say the answer depends on what an observer can learn and what the surrounding protocol assumes. (new)

#### [Public-key and ciphertext hashing in Kyber’s FO transform](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/C0D3W1KoINY)
2022-12-03 to 2023-01-24 · 13 messages · 5 participants

**The opening message.** The Kyber team asks whether a sufficiently unpredictable public-key prefix could replace the full public-key hash and whether to drop the ciphertext hash from the shared key. It expects faster encapsulation and a simpler proof, while noting that implicit rejection still requires hashing the ciphertext during decapsulation.

**Main positions.**

- A participant asks what happens to applications relying on the key’s dependence on the entire exchange. The team acknowledges that either change would drop that property and distinguishes it from having both parties contribute to the key.
- Researchers present a proof covering the existing transform. Other participants question how closely its assumptions about attacks with low success probabilities match the attacks that researchers have studied.

**Stand-out messages.**

- An implementer explains that a longer prefix could require an extra masked permutation when secret inputs are processed, potentially slowing a side-channel-protected implementation. (message 2 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/C0D3W1KoINY/m/LDzGr4DBAwAJ))
- Researchers report proofs for anonymity and chosen-ciphertext security that account for Kyber’s existing nested hashes. (message 7 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/C0D3W1KoINY/m/SD4p4YZTCAAJ))

**Outcome in the thread.** The Kyber team said it would develop a concrete proposal, and the thread records no decision on either change.

**For adopters.**

- If both parties contribute to a shared key, does it depend on every exchanged byte? The team explains that the first property can survive a change that removes the second. (new)

#### [Symmetric primitives and TurboSHAKE in Kyber](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5HveEPBsbxY)
2022-12-03 to 2023-04-17 · 20 messages · 15 participants

**The opening message.** The Kyber team favors keeping Keccak as the common symmetric primitive to avoid incompatible versions. It asks whether to use cSHAKE or KMAC to separate the functions used internally, and whether 12-round TurboSHAKE should generate the public matrix.

**Main positions.**

- Supporters of TurboSHAKE expect faster matrix generation, particularly in software. Others question the gain across a full key exchange and point to hardware that already implements a fixed number of rounds.
- Some participants favor making domain separation explicit. Implementers note that cSHAKE can require an extra permutation or storage for precomputed states, a cost on constrained devices.

**Stand-out messages.**

- An implementer reports that a prototype SHAKE coprocessor spent more than 100 cycles transferring data, limiting the benefit of saving rounds inside the coprocessor. (message 11 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5HveEPBsbxY/m/tYr10n8IFgAJ))
- NIST cites the expected overall speedup, limited time for public scrutiny after round three and open questions about the matrix generator’s requirements. (message 12 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/5HveEPBsbxY/m/WNbAg-EnCgAJ))

**Outcome in the thread.** NIST said it did not plan to use 12-round Keccak in the PQC standards then under development and encouraged further study of TurboSHAKE.

**For adopters.**

- Would halving the rounds in matrix generation halve key-exchange time? Participants’ measurements and estimates put the gain in the context of the whole exchange and the target hardware. (new)

#### [Deployment uses for Classic McEliece](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jgevyeKehcM)
2022-11-30 to 2023-12-12 · 32 messages · 20 participants

**The opening message.** NIST expresses confidence in Classic McEliece and asks which applications would benefit enough to justify standardization. It suggests BIKE or HQC might be more attractive for general-purpose systems seeking a code-based option.

**Main positions.**

- Supporters cite VPNs, encrypted files and links between devices with pre-positioned keys. They argue that reusing a large public key lets many operations benefit from small ciphertexts.
- Critics cite connection latency, cache replacement and forward-secrecy requirements. They question whether the savings justify another algorithm in downstream protocols.

**Stand-out messages.**

- An implementer reports using Classic McEliece with ECDH P-384 in HSMs for transfers within a cluster, transfers to deployed devices and long-term archival storage. (message 9 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jgevyeKehcM/m/3lv2g2NYAwAJ))
- A participant distinguishes two TLS proposals, finding pre-distributed keys more promising for Classic McEliece than carrying its keys in certificates. Both drafts were still individual submissions. (message 25 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jgevyeKehcM/m/ej3-LZksAAAJ))

**Outcome in the thread.** Participants supplied deployment examples and objections, and NIST announced no standardization decision in the thread.

**For adopters.**

- Does public-key size alone make deployment impractical? Participants say the answer depends on how often keys cross the network, how many ciphertexts use each key and how frequently forward secrecy requires fresh keys. (MC28)

#### [SPHINCS+ variants with fewer signatures per key](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LUczQNCw7HA)
2022-11-30 to 2023-02-20 · 27 messages · 21 participants

**The opening message.** NIST asks whether applications would benefit from SPHINCS+ parameters supporting fewer than the original 2^64 signatures per key. It explains that a lower limit could permit smaller, faster signatures and that the probability of forgery grows with key use.

**Main positions.**

- Participants working on firmware updates and root certificates see value in smaller signatures when one key signs relatively few messages. Firmware implementers particularly value fast verification because devices verify at every boot.
- Some participants worry that users will exceed a lower limit. Others say tightly controlled signers can track usage and that the proposed parameters would still avoid synchronizing state across backups and signers.

**Stand-out messages.**

- A firmware implementer reports more than fourfold faster verification with a 2^20-signature parameter set than with the 2^64-signature set tested on the same hardware. (message 14 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LUczQNCw7HA/m/f50WvA3RBAAJ))
- A participant shares a parameter study that also evaluates how security degrades when the signature limit is exceeded. (message 19 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LUczQNCw7HA/m/6rQjqvaSBgAJ))

**Outcome in the thread.** NIST also requested feedback on the separate SPHINCS+C proposal, and the thread records no decision to adopt either change.

**For adopters.**

- Does a stateless signature scheme allow unlimited signing? Participants distinguish the need to track total key use from the need to synchronize signing state. (new)

#### [Parameter choices for Dilithium, Falcon, SPHINCS+ and Kyber](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4MBurXr58Rs)
2022-11-30 to 2023-01-27 · 41 messages · 15 participants

**The opening message.** NIST outlines planned security categories for Dilithium (2, 3 and 5), Falcon (1 and 5), and SPHINCS+ and Kyber (1, 3 and 5). It recommends category 3 as the Kyber default and explains why it considers Kyber-512 likely to meet category 1 when memory-access costs are included.

**Main positions.**

- A participant asks NIST to quantify Kyber-512’s margin over AES-128 under particular assumptions. NIST points to the cost of accessing large amounts of memory, while respondents dispute whether its analysis implies a specific margin.
- Some participants want a SHA-2 option for Dilithium to use existing hardware acceleration. Others prefer a single internal hash for interoperability and discuss a standardized way to hash messages before signing.

**Stand-out messages.**

- NIST contrasts an estimated 2^137 bit operations for a classical Kyber-512 attack with about 2^143 for AES-128 key search, explaining that the first estimate omits memory-access costs. (message 11 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4MBurXr58Rs/m/xHojUDCaBAAJ))
- A contributor to NISTIR 8413 clarifies that its parameter-set comparison used the security categories claimed by submitters. (message 31 of 41, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4MBurXr58Rs/m/VcKp223-DQAJ))

**Outcome in the digest.** NIST stated its planned parameter sets, and the kept messages end without a revised selection or an agreed numerical margin for Kyber-512.

**For adopters.**

- Does a category 1 label give a precise attack cost? NIST distinguishes a submitter’s category claim from its own assessment of known attacks under realistic memory costs. (new)

#### [ISARA’s patent dedication and the case for hybrid certificates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QjNsza6bQ-U)
2022-10-27 to 2022-10-28 · 18 messages · 7 participants

**The opening message.** ISARA announces that it has dedicated four patents covering hybrid certificates to the public. It says the dedication should make it easier for organizations to begin migrating to quantum-safe cryptography.

**Main positions.**

- Some participants favor parallel, independent PKIs. They argue that applications can obtain whichever certificates they need while retaining familiar procedures for validation and revocation.
- Others argue that hybrid certificates serve clients that are difficult to update and protocols that cannot carry two certificates in one exchange. They favor handling the combination in cryptographic libraries.

**Stand-out messages.**

- One participant says a legacy client could process a Catalyst certificate as a classical certificate while an upgraded client could use its post-quantum component. (message 16 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QjNsza6bQ-U/m/OP-2jplrDAAJ))
- Another asks how revocation and certificate-chain validation would work during migration, and argues that the extra bandwidth and maintenance costs could outlast the transition. (message 17 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/QjNsza6bQ-U/m/Li_6Rkh0DAAJ))

**Outcome in the thread.** The patent dedication was announced, and the discussion ended without agreement on a preferred certificate design.

**For adopters.**

- Does using hybrid cryptography require a hybrid certificate? Participants described separate certificates as an option and disagreed about which protocols and clients could use them. (MC26)

#### [Keyed message digests and external prehashing in SPHINCS+, Dilithium and Falcon](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cIsc6tUY9Rw)
2022-09-18 to 2023-04-28 · 27 messages · 13 participants

**The opening message.** A participant asks why the three signature schemes incorporate randomness or public-key data when hashing a message. They want to send a short digest to a cryptographic module and ask which security properties would survive hashing outside it.

**Main positions.**

- Some participants favor external prehashing for large documents and firmware images. They differ on whether a standard hash alone suffices or the protocol should also specify the context that gets signed.
- Others explain that each scheme uses its hash inputs for a particular purpose. A common prehash can introduce a dependence on collision resistance even when the signature scheme was designed to avoid it.

**Stand-out messages.**

- A participant explains that Falcon’s security argument depends on avoiding two different signatures for the same internal digest. Fresh randomness makes a repeated digest unlikely even when the message repeats. (message 2 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cIsc6tUY9Rw/m/E0fPG7QkAQAJ))
- A SPHINCS+ contributor says randomness protects against collisions, while public-key data limits the advantage of attacking many keys at once. (message 3 of 27, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cIsc6tUY9Rw/m/tfPMpElFAQAJ))

**Outcome in the thread.** The thread ends with a report of a fault attack on a deterministic Falcon variant and no common prehashing recommendation.

**For adopters.**

- What exactly does a signing module receive? Participants distinguished signing an externally computed digest from moving the scheme’s own hashing step outside the module. (new)

#### [NIST’s call for additional digital signature proposals](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dLe2k2H55MA)
2022-09-06 to 2022-09-12 · 23 messages · 12 participants

**The opening message.** NIST invites proposals by June 1, 2023, primarily seeking general-purpose signatures based on assumptions other than structured lattices. It also seeks short signatures with fast verification and says structured-lattice proposals would need a substantial performance or security advantage.

**Main positions.**

- Participants working with DNSSEC ask whether the call accommodates protocols that transmit both keys and signatures. A NIST representative confirms that the call includes those uses.
- Others would accept larger public keys where keys are distributed infrequently and signatures travel often. Participants discussing constrained devices say the radio link can impose a tighter limit than the processor.

**Stand-out messages.**

- One participant gives a target for a particular deployment of roughly 1 KB or less per signature, with fast verification essential and key-generation speed less important. (message 13 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dLe2k2H55MA/m/sQKPpI-UBwAJ))
- NIST explains why it cited certificate transparency. A few public keys travel out of band, while two or more signatures travel in each initial TLS handshake. (message 16 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/dLe2k2H55MA/m/K6z4sUfQBwAJ))

**Outcome in the thread.** NIST clarified that proposals could address either the general-purpose or the short-signature use case.

**For adopters.**

- Which sizes and timings determine whether a signature scheme fits? Participants compared how often keys and signatures cross the link, the available frame size and the cost of verification. (MC28)

#### [Integrating post-quantum signatures with incremental PKCS-#11 interfaces](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CO8cfknSqwA)
2022-08-18 to 2022-08-20 · 10 messages · 4 participants

**The opening message.** A participant explains that an incremental PKCS-#11 verifier receives the signature only after processing the message, although Falcon and SPHINCS+ need a value from the signature to begin hashing. They ask whether changing the order of the hash inputs could support existing interfaces.

**Main positions.**

- The proposer wants a module with limited memory to process a document in chunks. When a participant warns about applications acting on unverified data, the proposer clarifies that the application can retain the document until verification finishes.
- Other participants object that moving the nonce to the end changes the security assumptions. They argue that compatibility with an interface does not establish that two ways of hashing are equivalent.

**Stand-out messages.**

- The proposer distinguishes a module that cannot buffer a document from an application that must act on a live stream. Only the module faces the memory limit in the example. (message 3 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CO8cfknSqwA/m/l8n9YL5nAgAJ))
- A participant explains that if two message prefixes reach the same hash state, appending the same nonce preserves the collision. SPHINCS+ put the nonce first to avoid that dependency. (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CO8cfknSqwA/m/23FCn0zMAgAJ))

**Outcome in the thread.** The proposer accepted the collision argument and withdrew the proposal.

**For adopters.**

- Can a one-shot verifier be converted to incremental processing just by rearranging its inputs? Participants identified a security consequence of that change. (new)

#### [KEMs and hybrid key exchange for long-term secrecy](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/rL9T8mpAkMs)
2022-08-09 to 2022-08-12 · 25 messages · 13 participants

**The opening message.** A participant asks which KEMs and parameter sets others would trust for long-term secrecy. They ask about combining a post-quantum KEM with ECC or combining several post-quantum KEMs.

**Main positions.**

- Some participants favor retaining ECC as protection against a classical attack on a new KEM or a flaw in its implementation.
- Others argue that a second implementation and the code combining the two introduce their own risks and costs. They favor allowing applications to choose according to their constraints and how long the data must remain secret.
- Participants also differ on whether NIST should specify hybrids or leave protocol choices to bodies such as the IETF.

**Stand-out messages.**

- With secrecy taking priority over bandwidth and computation, one participant would pair mceliece8192128 with Ed448. They see less benefit from adding a third implementation. (message 4 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/rL9T8mpAkMs/m/zwxMsVldEAAJ))
- Another describes a model in which changing the estimated data value, attack effort or cost of using a scheme changes which combination is preferable. (message 16 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/rL9T8mpAkMs/m/mGgicx2XEAAJ))

**Outcome in the thread.** The discussion ends without a shared recommendation on a KEM, parameter set or hybrid.

**For adopters.**

- When is a hybrid worth its cost? Participants weighed the protection sought during the data’s lifetime against implementation complexity and device limits. (MC26)

#### [Reported SIDH key recovery and its implications for SIKE](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ygqtBcCdfF4)
2022-07-30 to 2022-08-12 · 16 messages · 12 participants

**The opening message.** A participant shares a paper reporting key recovery against SIKEp434 in about 62 minutes on one core. The paper also reports successful runs on larger SIKE parameter sets.

**Main positions.**

- Some participants ask whether changing the starting curve could resist the attack. Others caution that the attack’s apparent dependence on the original curve might disappear with further analysis.
- Some call for new KEM proposals to broaden the choice of assumptions and recover SIKE’s small key and ciphertext sizes. Others point to the code-based candidates already in round four.

**Stand-out messages.**

- A participant points to a subsequent paper claiming a polynomial-time attack on the proposed modification, while explicitly saying they had not verified it. (message 13 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ygqtBcCdfF4/m/_LHOtHq8EAAJ))
- A NIST representative says the team expects round four to provide a broadly usable non-lattice KEM and leaves open the possibility of a future call. (message 14 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ygqtBcCdfF4/m/2wgjwpT4EAAJ))

**Outcome in the thread.** NIST said it had no immediate plans to issue a new KEM call.

**For adopters.**

- Would moving to a larger SIKE parameter set address the reported attack? The opening cites key recovery on tested instances up to SIKEp751, which targeted level 5. (new)

#### [Hedged signing for CRYSTALS-Dilithium](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1mQjngj_2Po)
2022-07-07 to 2022-07-08 · 12 messages · 6 participants

**The opening message.** A participant asks NIST to standardize a hedged signing mode that derives its seed from the key, message and fresh randomness. The aim is to reduce exposure both to side channels during deterministic signing and to a weak random generator during randomized signing.

**Main positions.**

- Several participants favor one signing function with a randomization input. They argue that a fixed input would support reproducible tests and a fresh input would support hedged signing, with the same verifier for both.
- One participant objects that a module might need to read a large message twice. A reply explains that Dilithium already computes the message digest needed for the proposed change.

**Stand-out messages.**

- A participant points out that a signer could ignore one input and still produce signatures that verify. Known-answer tests with specified inputs could detect the error. (message 4 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1mQjngj_2Po/m/JcDhIRDjAwAJ))
- Another explains that the proposed seed derivation uses the existing digest alongside key material and either an empty string or fresh random bits. (message 10 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1mQjngj_2Po/m/GWYFOTj1AwAJ))

**Outcome in the thread.** The participant who raised the two-pass objection withdrew it, and NIST gave no decision in the thread.

**For adopters.**

- Does successful verification show that a signer incorporated fresh randomness correctly? Participants explained why verification alone could miss an omitted input. (new)

#### [NIST’s first PQC selections and the fourth-round candidates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk)
2022-07-05 to 2022-08-11 · 55 messages · 20 participants

**The opening message.** NIST selects CRYSTALS-KYBER for key establishment and CRYSTALS-Dilithium, Falcon and SPHINCS+ for signatures, recommending the first two for most uses. It advances BIKE, Classic McEliece, HQC and SIKE to round four and announces plans to seek additional signatures.

**Main positions.**

- Participants ask when early adopters can rely on stable parameters and wire formats. NIST describes a drafting process that includes public comment.
- Some participants request the Kyber license terms so implementers can assess coverage. Others debate whether reciprocal patent conditions are workable and whether even small per-copy fees would preclude free software distribution.
- Participants dispute the relative security and patent risks of NTRU and Streamlined NTRU Prime, including how much scrutiny later design changes received.

**Stand-out messages.**

- NIST says it selected Falcon for applications needing smaller signatures and SPHINCS+ to provide a signature option independent of lattice security. (message 1 of 55, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk/m/f3Hl0sh3AgAJ))
- NIST describes an intended patent agreement under which implementers and users of the resulting KEM standard would need no separate license from that patent holder. (message 5 of 55, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk/m/hFdKaHp-AgAJ))

**Outcome in the digest.** NIST published its selection rationale in NISTIR 8413 and said draft standards would follow.

**For adopters.**

- When can an implementation rely on a stable wire format? Participants distinguished selecting an algorithm from settling the parameters and encoding needed for interoperability. (new)

#### [Timing and criteria for NIST’s round-three announcement](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7yLIZcFOMF0)
2022-06-23 to 2022-07-07 · 12 messages · 6 participants

**The opening message.** A participant asks when NIST will announce which round-three candidates it plans to standardize. They request a more specific timetable than NIST had given.

**Main positions.**

- Participants seek dates for both selection and standardization. NIST initially says it cannot give an announcement date because the remaining legal and procedural steps are outside the team’s control.
- A participant asks how NIST applied its criteria across candidates. NIST points to its call for proposals, and the participant asks for further detail about proofs for actual parameter sets and the cost of memory access.

**Stand-out messages.**

- NIST attributes the delay to legal and procedural work and explicitly rules out a technical cause. (message 3 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7yLIZcFOMF0/m/2vsr04pgBAAJ))
- NIST later gives July 5 as the planned announcement date and says its report will explain both the selections and the decisions on fourth-round candidates. (message 9 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/7yLIZcFOMF0/m/vn43l1tQAQAJ))

**Outcome in the thread.** NIST gave a planned selection date and reaffirmed its aim to complete the initial PQC standards around 2024.

**For adopters.**

- Did the PQC selections imply that AES needed replacing? Asked about quantum attacks on AES, NIST said its existing guidance continued to support AES with 128-, 192- or 256-bit keys. (MC08)

#### [Proposed UOV parameters, public-key sizes and benchmarks](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/B1RFy31rH8I)
2022-06-19 to 2022-06-22 · 11 messages · 7 participants

**The opening message.** Citing a recent attack on Rainbow and NIST’s upcoming signature call, a team proposes four parameter sets for Unbalanced Oil and Vinegar. Two target security level 1, one targets level 3 and one targets level 5. The team says it will implement them.

**Main positions.**

- A participant’s initial public-key estimates exceed the team’s figures. Replies correct the size formula and a mistyped parameter in the second set, and the participant posts a revised table.
- A contributor distinguishes a fully expanded public key from one stored partly as a seed. Another participant requests measured costs for key generation, signing and verification.

**Stand-out messages.**

- A team member gives the plain public-key sizes as 412,160 and 278,432 bytes for the two level-1 proposals, 1,225,440 bytes for level 3 and 2,869,440 bytes for level 5. (message 4 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/B1RFy31rH8I/m/Sv7AOVOMBAAJ))
- Another team member says regenerating part of the first public key from a short seed reduces its representation from about 412.2 KB to 66.6 KB. (message 7 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/B1RFy31rH8I/m/RcbrEpGSBAAJ))

**Outcome in the thread.** The corrected key sizes were posted, and the team said it would publish benchmarks once its implementations were ready.

**For adopters.**

- Which UOV key size is being quoted? Participants reported different sizes for the same parameter set depending on whether the public key was expanded or represented partly by a seed. (new)

#### [Hertzbleed, SIKE and processor timing](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0)
2022-06-14 to 2022-06-26 · 42 messages · 13 participants

**The opening message.** A participant shares a paper reporting full SIKE key recovery through remote timing measurements, even against constant-time implementations. They ask whether the forum has discussed the result.

**Main positions.**

- Some participants trace the leakage to processor frequency changes that depend on power consumption. They favor controlling clock speed as a defense across algorithms.
- Others question whether operators can enforce that defense on phones or in public clouds. They argue that the cost of protecting actual implementations matters when evaluating a candidate.
- One participant questions the relevance of an attack using a reused key. Another replies that some protocols use long-term KEM keys for authentication.

**Stand-out messages.**

- A participant explains how allowing power and temperature to affect clock speed could make secret-dependent power consumption visible in execution time. (message 4 of 42, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0/m/_HV9FgdLAQAJ))
- Another says the SIKE demonstration produced a particularly strong power signal and cautions that its effectiveness against other systems was unknown. (message 33 of 42, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0/m/JJM6cOfpAgAJ))

**Outcome in the digest.** NIST stated no decision on SIKE, and the final reply said the paper alone did not justify penalizing the candidate.

**For adopters.**

- Does a constant-time implementation rule out remote timing leakage on the deployed processor? Participants said the answer also depends on how the hardware adjusts its clock. (new)

#### [Rainbow signatures in the Abcmint cryptocurrency](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MYmlJkXQDRI)
2022-06-08 to 2022-12-09 · 23 messages · 11 participants

**The opening message.** A participant argues that Rainbow is particularly suited to decentralized cryptocurrencies because of its short signatures and claimed long-term security. They invoke the difficulty of its underlying mathematical problem while also citing a practical attack on Rainbow.

**Main positions.**

- Supporters cite Abcmint’s operating history, signature size and a promised $400,000 reward as reasons for confidence. One later suggests the project could upgrade its parameters.
- Other participants question how those claims fit the published attack. A group reports recovering an actual Abcmint signing key and presents a forged signature as evidence.

**Stand-out messages.**

- Participants report recovering the key for an address holding 9 million ABC within a few hours. They provide a signed test message and a way to verify it. (message 10 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MYmlJkXQDRI/m/wKhZ-fuAAwAJ))
- Responding to a claim that this was the first cryptocurrency signature failure, another participant cites an earlier example of signature forgery involving IOTA. (message 14 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/MYmlJkXQDRI/m/AjIsKEGPAwAJ))

**Outcome in the thread.** Participants reported a forgery against an Abcmint key, and the thread records neither a parameter upgrade nor payment of the reward.

**For adopters.**

- What does a post-quantum claim establish about a cryptocurrency’s deployed signing keys? Participants challenged the general claim by testing the specific Rainbow parameters Abcmint used against a classical attack. (MC39)

#### [Revised dual lattice attack estimates for Kyber, Saber and Dilithium](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Fm4cDfsx65s)
2022-04-04 to 2023-10-02 · 34 messages · 9 participants

**The opening message.** A research team released an audit of Kyber, Saber and Dilithium. It reported improvements to a dual lattice attack that, under its cost model, put all three below their target security thresholds.

**Main positions.**

- Some participants questioned whether the operation counts supported a comparison with AES once the cost of accessing large amounts of memory was included.
- The report authors said they used the RAM model to allow comparison with earlier work. They expected much of the improvement to carry over because the revised attack needed a smaller lattice for its most memory-intensive step.
- Later participants distinguished corrections to the cost of individual steps from the disputed estimate of how often the whole attack would succeed.

**Stand-out messages.**

- Authors of earlier estimates accepted two corrections to their sieving costs and updated their scripts. They said the estimates still excluded memory-access costs (message 12 of 34, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Fm4cDfsx65s/m/m1vVrpoAAgAJ))
- A participant reported that later analysis and experiments challenged the attack’s assumptions and indicated that its success probability had been overestimated (message 32 of 34, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Fm4cDfsx65s/m/WVOhr0CrBQAJ))

**Outcome in the digest.** The final message asked whether a modification reported for a code-based attack could also work for lattices, a question left open.

**For adopters.**

- What memory costs and success probability underpin a headline attack estimate for a particular parameter set? (new)

#### [Key recovery against Rainbow and proposed parameter changes](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KFgw5_qCXiI)
2022-02-25 to 2022-03-02 · 13 messages · 11 participants

**The opening message.** A participant reported recovering a private key for Rainbow’s second-round level 1 parameters in an average of 53 hours on a laptop. The participant estimated that the third-round level 1 parameters would require about 256 times as much work.

**Main positions.**

- Some participants urged NIST to warn users about the drop in security. One argued that leaving Rainbow listed as a finalist could give users unwarranted confidence.
- The submission team proposed using larger parameter sets for lower security levels. A respondent argued that these might meet the revised targets, while acknowledging the cost in key and signature sizes and the need for further analysis.

**Stand-out messages.**

- The Rainbow team said it independently implemented and confirmed the attack, then proposed moving its level 3 parameters to level 1 and its level 5 parameters to level 3 (message 2 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KFgw5_qCXiI/m/cr66AGOfAgAJ))
- A participant said the proposed level 1 replacement would make signatures about 2.5 times as large and public keys about 4.4 times as large (message 4 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KFgw5_qCXiI/m/0XZepLr8AgAJ))

**Outcome in the thread.** The team confirmed the attack and proposed parameter changes, with no NIST decision recorded.

**For adopters.**

- Does a finalist label establish the security of the exact parameters a product uses? Participants called for warnings that distinguished the demonstrated recovery from estimates for larger sets. (new)

#### [How much cryptanalysis has tested small deterministic rounding?](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJVZFWos-TU)
2021-12-03 to 2022-10-26 · 47 messages · 17 participants

**The opening message.** A participant asked what cryptanalysis had specifically tested the small deterministic rounding used in Saber and NTRU Prime. The concern was that proofs required more rounding than the candidates used, while attack estimates often modeled rounding errors as random.

**Main positions.**

- Some participants argued that an attack designed to exploit deterministic rounding might behave differently from familiar lattice attacks. They asked what evidence supported relying on rounding over the long term.
- Others reported similar results for rounded and random errors in small experiments. The opening author welcomed the tests but emphasized that the algorithms tested had not been designed to exploit rounding.
- Participants also disputed how consistently researchers demanded tests specific to a design choice, citing the evidence for Kyber’s module structure as a comparison.

**Stand-out messages.**

- Researchers reported no statistically significant difference in key-recovery success between rounded and random errors in their small rank-2 experiments across the settings tested (message 29 of 47, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJVZFWos-TU/m/S-PgSGeSAAAJ))
- A NIST representative directed readers to section 4.3.4 of NISTIR 8413 for the explanation of its decision on Saber (message 41 of 47, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SJVZFWos-TU/m/Qfqoz6WhCwAJ))

**Outcome in the digest.** A participant shared the test script, while the broader question about attacks specific to rounding remained open.

**For adopters.**

- When a security estimate treats rounding errors as random, which experiments have tested that assumption, and at what scale? (new)

#### [Sizing post-quantum signatures for web TLS](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/anE3sBUWZS0)
2021-10-31 to 2021-11-12 · 15 messages · 7 participants

**The opening message.** An implementer counted at least six signatures and two public keys in a typical web TLS handshake and proposed a combined size target of about 9 kB. An experiment using padded certificate chains measured how adding bytes affected handshake time.

**Main positions.**

- Some participants proposed replacing the live handshake signature with KEMTLS or distributing long-lived signatures and certificate information through caches.
- The implementer said these changes could take years to deploy and would leave other signatures to account for. Participants differed on how readily existing DNS infrastructure could support caching them.

**Stand-out messages.**

- The implementer reported a double-digit percentage increase in handshake time below 10 kB, before the enlarged congestion window filled (message 1 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/anE3sBUWZS0/m/t7S8X25GBgAJ))
- The implementer counted five signatures still needed with KEMTLS in the web scenario, including signatures for the certificate chain, certificate transparency and revocation status (message 5 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/anE3sBUWZS0/m/ebcSm315BgAJ))

**Outcome in the thread.** Participants discussed several ways to reduce handshake traffic without settling on a deployment approach.

**For adopters.**

- Can signature migration wait? The implementer argued that the number of parties involved made an early start worthwhile even though signatures and encrypted traffic face different timelines. (MC12)
- Which authentication signatures remain after replacing the leaf certificate? (MC36)

#### [Comparing Kyber and other lattice KEMs on Cortex-M4](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ik1pXoAZk8s)
2021-10-20 to 2021-11-01 · 21 messages · 8 participants

**The opening message.** A participant compared the cost of receiving and decrypting messages on a Cortex-M4 at a specified Core-SVP threshold. Weighting received bytes alongside processor cycles put an NTRU Prime parameter set ahead of the Kyber, NTRU and Saber sets compared.

**Main positions.**

- Some participants argued that embedded deployments also face limits on RAM and executable size, and that fresh key generation can dominate the cost of a key exchange.
- The opening author defended measuring repeated decryption under a reused key. Others replied that this scenario also lets Kyber cache an expanded matrix, saving computation at the cost of storage.
- Participants differed on how frequently keys could be reused while meeting an application’s forward-secrecy requirements.

**Stand-out messages.**

- A respondent reported that the two NTRU implementations compared used roughly 8–20 times the code space and 2–5 times the RAM of the Kyber and Saber implementations (message 2 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ik1pXoAZk8s/m/exzVjOHrAAAJ))
- A participant reported 839,000 cycles for Kyber768 decapsulation, falling to 445,000 when matrix generation was excluded (message 19 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ik1pXoAZk8s/m/pwl0-vFAAgAJ))

**Outcome in the thread.** The final exchanges drew opposing conclusions about which scheme was faster in the cached-key scenario.

**For adopters.**

- Does the benchmark match the device’s available memory, the bytes it must receive and the frequency with which it generates keys? (new)

#### [ABCMint’s claims about Rainbow and NIST approval](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GZKDF25GYc8)
2021-10-13 to 2022-04-28 · 14 messages · 8 participants

**The opening message.** A participant asked whether ABCMint’s cryptography had NIST approval and whether its founder’s claim that it was the only viable solution was reliable. The participant supplied links to the project website and code.

**Main positions.**

- A respondent identified Rainbow as one of three third-round signature finalists and said that its candidacy did not establish approval. Participants asked for a source they could examine for the exclusivity claim.
- Participants debated whether other signature schemes suited digital currencies, citing speed, threshold signatures and examples of actual use.
- Later replies disputed whether increasing Rainbow’s parameters was a sufficient response to reported attacks and how the resulting estimates compared with NIST’s targets.

**Stand-out messages.**

- A participant pointed to NISTIR 8309 to explain Rainbow’s status at the time of the question (message 2 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GZKDF25GYc8/m/MX0r6IFRAQAJ))
- A respondent offered Tidecoin’s reported use of Falcon-512 as a concrete counterexample to the claim that only Rainbow was usable (message 9 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GZKDF25GYc8/m/oK_HlFHxCgAJ))

**Outcome in the thread.** The discussion identified Rainbow’s finalist status and ended with a disagreement about how to interpret attack estimates for its larger parameters.

**For adopters.**

- What evidence supports a product’s claim of quantum safety or NIST approval? Respondents pointed to the NIST status report and asked for the specific claim. (MC20)

#### [The CNRS patent claim on Kyber and Saber and possible NTRU alternatives](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2Xv0mrF9lVo)
2021-10-08 to 2021-10-24 · 50 messages · 15 participants

**The opening message.** Two participants argued that CNRS’s position in earlier patent proceedings contradicted its claim that the patent covered Kyber and Saber. If NIST still considered litigation a credible risk, they proposed allowing about six months to develop improved NTRU options.

**Main positions.**

- Some participants read the patent and the earlier proceedings as limiting the relevant claim to commutative rings. Another disputed that interpretation, and others argued that litigation risk could deter deployment even with a strong technical defense.
- The opening authors wanted newer NTRU designs considered. Others defended existing submissions and questioned whether new designs offered enough benefit to justify further evaluation.

**Stand-out messages.**

- One participant identified a required operation in the patent and questioned how it could satisfy the stated conditions in the matrix rings at issue (message 7 of 50, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2Xv0mrF9lVo/m/Osj4GIdCBwAJ))
- A participant distinguished the earlier challenge to the patent’s validity from the separate question of whether Kyber or Saber fell within its claims (message 30 of 50, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2Xv0mrF9lVo/m/2NFW5hdUAQAJ))

**Outcome in the digest.** The digest records neither a ruling on patent coverage nor a NIST decision to seek new NTRU designs.

**For adopters.**

- When someone says a patent survived a challenge, did the proceeding also address whether it covers the implementation being considered? (new)

#### [The NTRU Prime FAQ’s claims about Kyber and Saber ciphertext compression](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zWxLiIAFG8c)
2021-09-30 to 2021-10-11 · 17 messages · 4 participants

**The opening message.** A participant challenged the NTRU Prime FAQ’s description of a twofold ciphertext-compression mechanism in Kyber and Saber, arguing that it misleadingly linked both schemes to a patent. The participant said requests to revise the FAQ had been declined and asked NIST to respond.

**Main positions.**

- Critics compared Kyber with and without its own compression step. They attributed the smaller saving to a previously published method that drops low bits.
- A participant defending the FAQ used an earlier LPR ciphertext as the baseline and argued that the roughly twofold difference was relevant to the patent question. Critics replied that this comparison also captured differences between scheme designs.

**Stand-out messages.**

- A participant calculated an uncompressed Kyber-1024 ciphertext at 1,920 bytes and a version using earlier uniform rounding at 1,600 bytes, isolating the effect of that step (message 3 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zWxLiIAFG8c/m/cKwnvZqgBgAJ))
- NIST encouraged public technical criticism and disputed FAQ statements about discouraging patent discussion, inconsistent treatment of security categories and favoritism (message 5 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/zWxLiIAFG8c/m/VsVLDV2tBgAJ))

**Outcome in the thread.** NIST addressed forum conduct and its evaluation process, while the compression and patent interpretations remained disputed.

**For adopters.**

- What baseline does a claimed twofold size reduction use, and how much of the saving comes from the particular mechanism under discussion? (new)

#### [S-unit algorithms for ideal lattices and their relevance to PQC finalists](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3mVeyEfYnUY)
2021-08-20 to 2021-08-28 · 12 messages · 8 participants

**The opening message.** A participant announced a talk on finding vectors close in length to the shortest nonzero vector in certain ideal lattices. The speaker cited heuristic and experimental results and claimed an improvement over previously stated bounds.

**Main positions.**

- One participant, speaking personally, suggested that verified results could affect several finalists and asked for the evidence behind the claimed performance.
- Others questioned the extrapolation from the experiments and the interpretation of earlier bounds. They also asked how a result on ideal lattices would translate into key recovery for a candidate.

**Stand-out messages.**

- Authors of earlier work reported correcting a plotting error and said their lower bound applied to a specific class of algorithms. They disputed the evidence for the new performance claim (message 7 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3mVeyEfYnUY/m/qgmqYdLVAQAJ))
- NIST identified two gaps: evidence for the claimed approximation and a way to carry a rank-1 ideal-lattice result over to the higher-rank problems relevant to the candidates (message 8 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3mVeyEfYnUY/m/_xYg6HRcDQAJ))

**Outcome in the thread.** NIST said the work as presented would have no effect on the ongoing standardization process.

**For adopters.**

- Does a reported advance on a mathematical problem demonstrate a loss of security for a particular scheme? Participants asked for the connection to candidate key recovery. (new)

#### [Security categories and multi-target attacks for code-based cryptography](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6XbG66gI7v0)
2021-07-14 to 2021-09-09 · 20 messages · 7 participants

**The opening message.** The digest contains no body text for the opening message. The same sender’s follow-up links to questions about multi-target security requirements and the number of bit operations needed for information-set decoding.

**Main positions.**

- Some participants argued that an attacker with many ciphertexts under the same public key could gain more from searching encapsulation seeds than from a decoding attack. They differed on whether the remaining margins justified changing parameters.
- One participant argued that AES comparisons should allow the attacker equally many targets. A NIST representative replied that the way TLS 1.3 uses AES changes that comparison, and others asked how much protection it provides.

**Stand-out messages.**

- A NIST representative suggested a public salt and incorporating the public key when deriving randomness, while noting that the security proof would need checking (message 10 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6XbG66gI7v0/m/PAyiOeN9CwAJ))
- Researchers reported correcting an iteration count in their decoding estimates. They said the correction increased estimated work about 64-fold for the largest Classic McEliece set they examined (message 20 of 20, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/6XbG66gI7v0/m/SCRWP_sFBwAJ))

**Outcome in the thread.** Researchers updated their decoding estimates, and the thread records no change to NIST’s categories or candidate parameters.

**For adopters.**

- Does the cited security estimate cover one ciphertext, many ciphertexts under a shared key, or many independent keys? (new)

#### [How much security assurance do loose reductions give for LWR and LWE?](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yx0wZuZP6ag)
2021-06-11 to 2021-06-22 · 25 messages · 7 participants

**The opening message.** A participant urged NIST to give negative weight to submissions that advertised loose reductions connecting LWR or LWE to worst-case lattice problems. The author argued that the proofs gave little assurance at the submitted parameter sizes and asked why they should inspire greater confidence in LWE than in LWR.

**Main positions.**

- Some participants argued that designing around a loose proof could obscure weaknesses. They asked what running time and probability of success the proof actually implied for an attacker.
- Others argued that a reduction could guide design by ruling out some structural weaknesses even when it gave little guidance on parameter sizes. They distinguished an increase in running time from a loss in success probability.

**Stand-out messages.**

- A participant explained that FrodoKEM used worst-case reductions to guide its choice of underlying problem and viewed setting all parameters from such a theorem as impractical (message 9 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yx0wZuZP6ag/m/OcHWalIlCAAJ))
- Another participant observed that for some problems with checkable answers, repeating a computation can improve success probability at the cost of time, complicating that distinction (message 19 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Yx0wZuZP6ag/m/vPglWMgKCQAJ))

**Outcome in the digest.** Participants left unresolved how much weight NIST should give these reductions.

**For adopters.**

- Does a cited proof justify the security level at the deployed parameters, or does it support a more limited claim about the design? (new)

#### [Patent buyouts and licensing risks in PQC selection](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/nbIZhtICKWU)
2021-05-17 to 2021-05-21 · 15 messages · 9 participants

**The opening message.** A participant reported that NIST’s response to a FOIA request withheld three documents totaling 31 pages. The author questioned whether patent buyouts were feasible and called for detailed public analysis of claims affecting candidates and later implementation changes.

**Main positions.**

- Some participants wanted clear royalty-free terms, citing earlier deployments that they believed patent concerns had delayed. One raised the possibility of a patent claim on a specific use of a standardized algorithm.
- Others argued that the relevant lattice patents had narrow claims and that prior work and the details of each construction mattered. Participants disagreed over whether the cited claims reached the compression used by Kyber and Saber.

**Stand-out messages.**

- NIST said intellectual property had been an evaluation criterion from the start, invited feedback on its weight in selection and reminded teams to update signed statements when their circumstances changed (message 2 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/nbIZhtICKWU/m/lrUvZ3-dAwAJ))
- The BIKE team said it understood the CNRS patent to cover its abandoned BIKE-3 variant and considered the third-round BIKE-2 proposal unaffected (message 10 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/nbIZhtICKWU/m/6LWGV0EnBQAJ))

**Outcome in the digest.** NIST described its review as ongoing, and the digest records no buyout or licensing agreement.

**For adopters.**

- Which algorithm variant, implementation technique or use case does a reported patent claim cover? Participants drew different conclusions for different variants and uses. (new)

#### [Diversity among post-quantum signature schemes](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2LEoSpskELs)
2021-01-21 to 2021-03-22 · 25 messages · 21 participants

**The opening message.** NIST asked whether the three signature finalists and three alternates offered enough diversity for security and for different applications. It cited recent cryptanalysis affecting the assessment of Rainbow and GeMSS.

**Main positions.**

- Several participants supported a further call for signatures based on different security assumptions. Some wanted it to proceed without delaying round three.
- Some participants favored standardizing SPHINCS+ for applications that could tolerate its signing costs. One argued that a stateless scheme offered distributed signing services something that existing stateful schemes did not.
- One participant asked whether advances in lattice attacks deserved similar attention. A NIST representative said scrutiny of lattice signatures could proceed alongside work on alternatives.

**Stand-out messages.**

- A NIST representative asked whether there was value in standardizing more than one general-purpose signature scheme based on independent hardness assumptions. (message 6 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2LEoSpskELs/m/epGORsMTCQAJ))
- The SPHINCS+ team announced changes to SHA2 message hashing, including a move to SHA2-512 for two functions at level 5, in response to concerns about multiple targets and long messages. (message 19 of 25, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2LEoSpskELs/m/E9pwGmngBAAJ))

**Outcome in the thread.** The SPHINCS+ team announced two design changes, while NIST left the question of a further signature call open.

**For adopters.**

- Can signature planning wait for systems with long replacement cycles? One participant argued that embedded and industrial systems may need time to design and test a signature option even if they initially retain it as a fallback. (MC12)

#### [Decoding failures in Classic McEliece decapsulation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jYqDUX4qKE4)
2021-01-04 to 2021-01-08 · 28 messages · 10 participants

**The opening message.** A participant reported a message-recovery attack on a modification they understood the Classic McEliece implementation note to allow. They argued that the modification could make the returned session key predictable for one kind of failure, revealing whether decoding had succeeded.

**Main positions.**

- Critics argued that an implementer could follow the suggested change literally and produce a result outside the security proof. They asked for wording that made the required failure behavior explicit.
- A submitter replied that the note allowed different intermediate computations only when they preserved the specified output for every failure.
- Some participants wanted the specification to state what must stay secret. Others emphasized that the appropriate side-channel countermeasures depend on the device.

**Stand-out messages.**

- A participant warned that generic test vectors could miss a flaw involving an implementation-specific constant, even though code review could detect it. (message 9 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jYqDUX4qKE4/m/k26tQ8MECQAJ))
- A submitter explained that either cause of failure must lead to the same specified derivation of the fallback key for a given ciphertext. (message 17 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jYqDUX4qKE4/m/irtFME4lCQAJ))

**Outcome in the thread.** Participants described how to preserve the specified output, but the thread records no revision to the note.

**For adopters.**

- Can a service reveal why decapsulation failed even when it takes the same time to respond? Participants warned that the returned key could also distinguish failure cases. (new)

#### [Round-three CRYSTALS-Kyber security estimates and patent questions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/NSe0wAzKJtA)
2020-12-01 to 2021-05-22 · 40 messages · 10 participants

**The opening message.** A participant asked whether the reported Core-SVP estimate of 2^118 for round-three Kyber-512 was comparable to estimates for other lattice candidates. They questioned whether counting noise from ciphertext rounding changed the metric.

**Main positions.**

- The critic wanted a consistent comparison and a security claim that researchers could test. Other participants argued that rounding changed the lattice problem being assessed while the method for estimating lattice reduction costs stayed the same.
- The Kyber team distinguished an estimate based on MLWE alone from one that also credited rounding noise. Participants asked for a more formal account of that additional assumption.
- One participant raised patent concerns about reconciliation and ciphertext compression. Others disputed whether the claims covered Kyber and cited earlier publications describing its compression technique.

**Stand-out messages.**

- NIST said differences in Core-SVP methods had not affected round-two decisions. It said Kyber met the claimed categories *if* the submitted attack-cost analysis was correct. (message 12 of 40, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/NSe0wAzKJtA/m/WqWmlCiUAwAJ))
- The Kyber team reported adding a formal account of rounding noise to its specification and explained why it focused on the attack it expected to have lower overhead. (message 39 of 40, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/NSe0wAzKJtA/m/BtyM7wLTAQAJ))

**Outcome in the digest.** The team updated its security analysis, and participants continued to dispute patent coverage.

**For adopters.**

- Are two published Core-SVP figures directly comparable? Participants identified the treatment of rounding noise as an assumption worth checking. (new)

#### [Why Classic McEliece uses a Benes network](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/31xYbdOQ4m0)
2020-11-29 to 2020-12-06 · 10 messages · 6 participants

**The opening message.** A participant asked why Classic McEliece represents a secret permutation using Benes network control bits. They wanted to understand how this helped constant-time decoding when a table lookup looked simpler.

**Main positions.**

- Some participants said secret-indexed table lookups could leak information through timing. The questioner argued that cacheless microcontrollers and smart cards had different constraints and asked for implementation flexibility.
- The submission team favored a specified, convertible private-key format that encouraged constant-time implementations. Another participant distinguished compatibility on the wire from the ability to exchange stored private keys.

**Stand-out messages.**

- A participant explained that optimized SSE and AVX implementations used the network to permute other vectors during decryption, a use that was easy to miss in the reference code. (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/31xYbdOQ4m0/m/UY1plTSuAAAJ))
- The submission team explained why it chose control bits as the default, described other representations, and called for reviewing timing and other side channels on each platform. (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/31xYbdOQ4m0/m/w1v6kEuWAgAJ))

**Outcome in the thread.** The team explained the default format, and the final message clarified that the reference implementation separated the steps to make the code easier to follow.

**For adopters.**

- Will a device-specific private-key representation work with other implementations? A participant said ciphertexts could remain interoperable even when stored private keys could not be exchanged directly. (new)

#### [Security estimates for Classic McEliece parameter sets](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EiwxGnfQgec)
2020-11-09 to 2021-09-01 · 32 messages · 9 participants

**The opening message.** A participant asked the Classic McEliece team to justify the security categories claimed for its proposed parameter sets. They argued that asymptotic results did not settle the costs at those specific sizes and questioned whether memory costs made up for lower operation counts.

**Main positions.**

- The critic cited estimates for individual parameter sets and questioned the margin for the category 3 set. Other participants asked for estimates that could be traced to the exact parameters proposed.
- The submission team argued that comparing bit operations alone understated the cost of random memory access relative to AES key search. The critic replied that the cited estimates already included a logarithmic memory charge and that some attacks needed less memory than others.

**Stand-out messages.**

- The team acknowledged that a quoted estimate of 2^266.94 bit operations applied to a similar parameter set rather than the proposed set with 119 errors. (message 26 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EiwxGnfQgec/m/ujmfVzb0AAAJ))
- NIST requested better BJMM cost estimates across several memory models, including models in which the cost per access stays constant or grows logarithmically. (message 32 of 32, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/EiwxGnfQgec/m/xBky_FKFDgAJ))

**Outcome in the digest.** NIST requested further analysis without announcing a change to any security category.

**For adopters.**

- Can public-key size stand in for security strength? A submitter explained that parameter sets with similar key sizes could have different estimated attack costs. (new)

#### [Multi-recipient ciphertext compression for FrodoKEM, Kyber, Saber and SIKE](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LHQ308jHVF4)
2020-09-16 to 2020-09-18 · 10 messages · 5 participants

**The opening message.** Researchers proposed variants that let a sender distribute one session key to several recipients in a shared ciphertext. They reported bandwidth and computation savings over separate encapsulations and illustrated a use in group messaging.

**Main positions.**

- The researchers argued that sharing part of the ciphertext could reduce group traffic substantially. Their construction required changes to the original schemes.
- A participant questioned whether single-recipient security estimates carried over when more recipients exposed more samples. The researchers agreed that concrete security and recipient limits needed study, while questioning whether the suggested attack applied to NTRU LPRime.

**Stand-out messages.**

- For 64 recipients, the researchers reported 9,152 bytes for their Kyber-768 or Saber variant, compared with 69,632 bytes for separate encapsulations. (message 1 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LHQ308jHVF4/m/igckj8RmBQAJ))
- The participant who raised the attack concern accepted that NTRU LPRime used different rounding in different ciphertext components, leaving the proposed attack inconclusive. (message 10 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LHQ308jHVF4/m/KKyTjnEMBwAJ))

**Outcome in the thread.** The researchers identified security at specific group sizes and bounds on recipient counts as open questions.

**For adopters.**

- Must bandwidth make PQC impractical for group messaging? The researchers reported savings for modified schemes, while participants questioned how many recipients each variant could safely support. (MC28)

#### [How NIST assessed category 1 attack costs](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GR3plWpSV4U)
2020-08-17 to 2020-12-21 · 21 messages · 8 participants

**The opening message.** NIST said it was still uncertain which lattice parameters met category 1. It shared preliminary work on comparing attacks with AES-128 key search while accounting for computation, memory and energy.

**Main positions.**

- NIST wanted a common basis for comparison that still reflected the resources each attack needed. Participants questioned the assumed prices of memory access and noted that memory-intensive attacks also affected code-based schemes.
- Some participants favored comparisons based on hardware available when an attack starts. A NIST representative argued that future changes in the relative costs of memory and computation also mattered.
- In discussing TLS, participants distinguished the cost of signing a certificate offline from the cost of authenticating each connection. They differed on how much an alternative handshake could ease the need for fast signatures.

**Stand-out messages.**

- NIST expected classical attacks to decide category 1 for the round-three candidates and identified memory size, access counts and access patterns as quantities submitters could estimate. (message 1 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GR3plWpSV4U/m/NajnbRmxBQAJ))
- A participant recalculated the memory available at the start of a hypothetical 500-year attack and asked how the estimate changed if equipment had to be available on day one. (message 17 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/GR3plWpSV4U/m/oUUOE_B_AwAJ))

**Outcome in the digest.** The kept messages end with disagreement over the appropriate time horizon and no definitive list of qualifying parameters.

**For adopters.**

- What does a centuries-long attack estimate tell a deployer? A NIST representative described the exercise as a check on whether memory requirements were prohibitive. (MC07)

#### [Whether teams should offer category 5 parameter sets](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uy5vEFRHzGI)
2020-08-03 to 2020-08-14 · 17 messages · 10 participants

**The opening message.** NIST requested feedback on its encouragement to teams to add category 5 parameters. It said the choice was voluntary, had not affected advancement to round three, and remained open for standardization.

**Main positions.**

- Supporters cited long-lived classified information, the desire to match AES-256, and the value of reviewing higher-strength options before the process ended.
- Critics asked how NIST would compare schemes across categories and how much protection a higher category would provide against an unforeseen advance.
- An equipment manufacturer argued that customers might demand the highest category for every use, then reject PQC because of the performance they observed. Others wanted that option available for applications that needed it.

**Stand-out messages.**

- A participant working on decades-long protection of classified information wanted key agreement comparable in strength to AES-256, including on small devices. (message 3 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uy5vEFRHzGI/m/Sl_KWEhrBAAJ))
- An equipment manufacturer described how testing only category 5 might lead a customer to retain RSA or ECC even where a lower PQC category would perform adequately. (message 14 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/uy5vEFRHzGI/m/oC4QudFTAAAJ))

**Outcome in the thread.** NIST left submission of category 5 parameters to each team and announced no standardization decision.

**For adopters.**

- Does disappointing performance at the highest category make PQC too slow to deploy? One participant argued that a lower category could meet a customer’s needs. (MC28)

#### [AES and SHA-2 in the 90s parameter sets](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/mvJy7vFPqfE)
2020-07-23 to 2022-07-07 · 28 messages · 16 participants

**The opening message.** A participant asked how NIST viewed round-three variants that used AES and SHA-2 in place of SHA-3 or SHAKE. They asked whether these variants served only as performance comparisons or could enter a standard given existing hardware support.

**Main positions.**

- Some participants valued AES hardware already present in deployed devices. Others questioned whether software could use that hardware portably and whether the alternative constructions supported the same security arguments.
- Some favored Keccak to simplify implementation and side-channel protection. Others argued that its state size could be a constraint on small devices.
- A NIST representative said security and flexibility also mattered in selection and expected modest speed differences to carry little weight.

**Stand-out messages.**

- NIST said it expected to accommodate preferences among approved symmetric primitives when they provided the required functionality and preserved security. (message 2 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/mvJy7vFPqfE/m/w__R3yyGDAAJ))
- A participant reported faster Cortex-M4 benchmarks for Kyber768-90s but noted that the benchmarked AES code used table lookups on some secret inputs. (message 6 of 28, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/mvJy7vFPqfE/m/i1L6UZ-8DAAJ))

**Outcome in the digest.** Participants revisited the variants in 2022, without a stated NIST decision on their inclusion.

**For adopters.**

- Will a published speed advantage carry over to a particular device? Participants pointed to accelerator access, constant-time implementation and the relative costs of computation and communication. (new)

#### [NIST guidance on changes to third-round submissions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LPuZKGNyQJ0)
2020-07-23 to 2020-08-02 · 15 messages · 4 participants

**The opening message.** NIST set October 1, 2020 as the deadline for revised submissions and requested a summary of expected changes by August 10. It expected relatively minor changes to finalists and allowed alternates more latitude.

**Main positions.**

- A participant argued that encouraging category 5 narrowed the earlier recommendation to offer a set above category 3, which category 4 could satisfy. NIST replied that teams retained the choice.
- Some participants saw higher parameters as a hedge against improved attacks. They differed over how much additional margin category 4 offered under classical and quantum cost models.
- Participants argued that intermediate parameter choices could matter under tight bandwidth limits. NIST observed that a large number of sets made evaluation more difficult.

**Stand-out messages.**

- NIST distinguished its original focus on categories 1 through 3 from its later encouragement to a few teams to offer category 5, and said it did not anticipate requesting further sets. (message 10 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LPuZKGNyQJ0/m/ZUoZZss5AwAJ))
- A participant reported that including intermediate NTRU-HPS parameter sets changed how often it compared favorably with SABER between categories 1 and 3. (message 15 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/LPuZKGNyQJ0/m/2PLmrFsHBAAJ))

**Outcome in the thread.** NIST reaffirmed that teams could choose which additional parameter sets to submit.

**For adopters.**

- Do comparisons at named categories show which scheme best fits a particular bandwidth limit? Participants found that intermediate parameter choices could change the comparison. (new)

#### [The round-two category 1 claim for CRYSTALS-Kyber-512](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/o2roJXAlsUk)
2020-05-29 to 2020-06-25 · 14 messages · 6 participants

**The opening message.** A participant reviewing attack costs challenged parts of the argument that Kyber-512 met category 1. They questioned whether the submission justified the gap between its Core-SVP estimate and the estimated classical gate count for AES-128 key search.

**Main positions.**

- The critic argued that some claimed overheads did not apply to the attack under discussion and asked whether falling below the AES gate-count benchmark disqualified a parameter set.
- The Kyber team argued that realistic classical and quantum attack costs exceeded AES-128 key search, while acknowledging uncertainty in precise gate counts and an error concerning rounding noise.
- NIST considered classical gate count relevant and invited better metrics for memory-intensive attacks. It described selection as a judgment informed by several criteria.

**Stand-out messages.**

- The Kyber team agreed that ciphertext rounding added no protection against the particular key-recovery attack under discussion and said it would correct the specification. (message 4 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/o2roJXAlsUk/m/eXAWGK_DBAAJ))
- A NIST representative said that an attack cheaper than AES-128 key search in one plausible model still counted as evidence against category 1, even if another model priced it higher. (message 7 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/o2roJXAlsUk/m/69c5Ph9vCAAJ))

**Outcome in the digest.** NIST reaffirmed its evaluation approach without issuing a category ruling on Kyber-512.

**For adopters.**

- Is a Core-SVP figure directly comparable to the cost of AES key search? Participants distinguished the lattice estimate from the gate and memory costs of a complete attack. (new)

#### [SUPERCOP benchmark coverage of round-two submissions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2di9c7UmBmA)
2020-05-05 to 2020-06-19 · 10 messages · 2 participants

**The opening message.** A participant shared a chart showing which candidate versions and implementations appeared in SUPERCOP’s Haswell benchmarks and invited corrections. They asked whether NIST was primarily interested in each team’s newest version.

**Main positions.**

- The benchmark reporter distinguished changes to a cryptographic primitive from updates to the code implementing it. Either could affect the speed shown in the chart.
- NIST said its round-two evaluation covered the original submitted implementations as well as team updates that preserved the overall design.

**Stand-out messages.**

- A NIST representative clarified which versions counted in round two and said candidates advancing to round three could make small changes. (message 2 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2di9c7UmBmA/m/YiwA1GqiCAAJ))
- The reporter explained that one saberx4 benchmark operation handled four saber2 operations. The reported median of 251,484 cycles for encapsulation therefore represented 62,871 cycles per encapsulation in the batch. (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2di9c7UmBmA/m/HFErOYSCBAAJ))

**Outcome in the thread.** By June 19, the reporter said 19 of 26 submissions had sent their latest software to SUPERCOP.

**For adopters.**

- What does a benchmark cycle count measure? The reporter showed why the candidate version, implementation and number of operations per batch matter when interpreting a result. (new)

#### [Energy use of round-two candidates on embedded devices](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UH-8hkFODac)
2020-04-14 to 2020-04-18 · 10 messages · 5 participants

**The opening message.** An implementer reports Cortex-M4 energy measurements and argues that computation accounted for most of the energy in the mobile public-key exchanges examined. The post also recommends a shared SHA3 hardware accelerator for devices running several algorithms.

**Main positions.**

- The implementer argues that a battery budget should use measured processor and radio energy. Another participant argues that the relative cost of computation and communication can change enough across devices and over time to alter the comparison with SIKE.
- One participant questions whether the benchmarks reflect recent optimizations. The implementer says the faster SIKE software was unavailable when the measurements were taken.

**Stand-out messages.**

- A participant reports that optimized SIKE software for Cortex-M4 had just been released, with results about 1.5 times faster than previously announced. (message 4 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UH-8hkFODac/m/zaqsMnZNAAAJ))
- The implementer reports that average Cortex-M4 power varied by over 50% across cryptographic operations, limiting the precision of energy estimates based on cycle counts. (message 10 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/UH-8hkFODac/m/7bDR_xgHAQAJ))

**Outcome in the thread.** Participants identified newer SIKE implementations, but the thread reports no energy measurement using the newly released Cortex-M4 code.

**For adopters.**

- Can cycle counts predict battery use? The implementer found them useful for estimating the order of magnitude, while the instruction mix affected measured power. (new)

### 2016–2019 (39 threads)

#### [Why Kyber changed its prime modulus](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2hZlMrWBkyI)
2019-09-08 to 2019-09-10 · 14 messages · 6 participants

**The opening message.** A participant asks why Kyber changed its prime from 7681 to 3329. They propose reverting the change because they expect little speed gain and foresee extra work for libraries and hardware accelerators.

**Main positions.**

- The questioner argues that the bandwidth savings are too small to justify different arithmetic in the multiplication after the NTT, especially for hardware shared with NewHope.
- A Kyber submitter says the smaller prime limits public-key growth after removing compression so the security reduction applies. The submitter expects much of the transform logic to remain reusable and asks for measurements of the silicon cost.

**Stand-out messages.**

- The submitter explains that round-two Kyber uses seven transform stages instead of eight, then multiplies degree-one polynomials in the final step. (message 2 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2hZlMrWBkyI/m/YdewYdAJAQAJ))
- The submitter says leaving the NTT out of the specification would cost Kyber-768 nine extra transforms in key generation and nine in encapsulation. (message 10 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2hZlMrWBkyI/m/ABAJBnclAQAJ))

**Outcome in the thread.** The questioner still preferred to avoid the extra arithmetic, and no change to Kyber was announced.

**For adopters.**

- How much hardware can Kyber and NewHope share? Participants identified the final multiplication as a difference, but gave no measured area comparison. (new)

#### [Hybrid modes and the evaluation of PQC candidates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/msRrR13muS4)
2019-08-28 to 2019-10-29 · 23 messages · 10 participants

**The opening message.** A participant reports an impression that a conference panel favored hybrid use by default. They ask how that would affect security categories, the case for larger standalone schemes, and the use of newer candidates alongside better-studied ones.

**Main positions.**

- The opener proposes emphasizing quantum attack costs when an EC component supplies classical security. A NIST representative disputes the proposed category upgrade.
- Some participants argue that several compact KEMs could diversify assumptions at lower cost than one large-key KEM. Others ask for comparisons using specific parameters and applications.
- One participant argues that caching a server public key across users could favor McEliece. Others question the savings on the final network link and whether TLS deployments would distribute keys that way.

**Stand-out messages.**

- A NIST representative says they would not rate a category 2 PQC scheme combined with a 256-bit classically secure scheme as category 5. (message 2 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/msRrR13muS4/m/8ZtgiaITBgAJ))
- A participant explains that a straightforward TLS 1.3 integration would have the client generate the key pair and the server return a ciphertext, leaving no server KEM public key to cache. (message 21 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/msRrR13muS4/m/q2nBc4YjAAAJ))

**Outcome in the digest.** A TLS working-group participant suggested bringing the key-distribution proposal to the group, and no hybrid default was adopted in the digest.

**For adopters.**

- Is hybrid use required everywhere? Participants discussed different security goals, device limits and protocol constraints. (MC26)

#### [Implementation mistakes as a criterion for evaluating PQC candidates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/l2iYk-8sGnI)
2019-08-28 to 2019-10-26 · 37 messages · 18 participants

**The opening message.** A participant proposes evaluating candidates on how easily an implementer could make a security-critical mistake. They want the evaluation to cover both the primitive and the protocols built around it.

**Main positions.**

- Some participants argue that designers can prevent likely mistakes by simplifying sampling or using rounding. Others question how to compare those risks and argue that the security assumptions behind rounding also deserve scrutiny.
- Several participants call for precise implementation guidance and tests for insecure behavior. Others point out that tests can be skipped or can reproduce a mistake in the reference implementation.
- Participants distinguish small changes to a KEM’s noise distribution from errors such as reusing randomness, which they say can have much larger consequences.

**Stand-out messages.**

- A participant says a unit test could catch omission of Dilithium’s rejection step, while verifying that a sampler achieves the required precision is harder. (message 16 of 37, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/l2iYk-8sGnI/m/m3Q9pNpDBgAJ))
- An implementer proposes comparing bugs by how likely they are, what damage they cause and which tests would detect them, including tests with invalid inputs. (message 28 of 37, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/l2iYk-8sGnI/m/psyN2m4vAQAJ))

**Outcome in the digest.** Participants proposed ways to evaluate implementation mistakes without settling on a common measure.

**For adopters.**

- What does a successful exchange test establish if both ends use the same implementation? Participants distinguished that check from independent interoperability tests and tests with invalid inputs. (new)

#### [Whether PQC selection needed a third round](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qzM1qjcIkRA)
2019-08-18 to 2019-08-26 · 14 messages · 10 participants

**The opening message.** A participant asks whether NIST will address the choice between selecting standards after round two and holding a third round. They argue that a shorter candidate list would let cryptanalysts concentrate on schemes still under consideration.

**Main positions.**

- Several participants favor more time for analysis, citing the number of candidates, recent improvements in attacks and the time new researchers need to contribute.
- Some ask what evidence supports a near-term quantum threat. Others argue that long equipment lifetimes and the secrecy lifetime of information make planning urgent even with an uncertain attack date.
- One participant argues that deploying early also carries a cost if a weakness later forces replacement.

**Stand-out messages.**

- A participant estimates that a chip entering automotive design could still be on the road about 20 years later and points to the difficulty of replacing secure-boot keys built into hardware. (message 4 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qzM1qjcIkRA/m/UhCXY9-jDwAJ))
- Another proposes using hash-based signatures for firmware updates so a device could later authenticate code implementing the selected PQC algorithms. (message 12 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qzM1qjcIkRA/m/jYLbSCcEEAAJ))

**Outcome in the thread.** The thread records a NIST panel suggestion to focus first on a few candidates, but no decision on the number or length of rounds.

**For adopters.**

- Can planning wait until a quantum attack is close? Participants suggest comparing the possible attack horizon with the lifetime of equipment being designed now. (MC04)

#### [PQC message length and energy use on wireless devices](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/O9Ym_ZreV5Y)
2019-06-04 to 2019-06-10 · 16 messages · 10 participants

**The opening message.** A participant challenges the assumption that transmitting a public key and ciphertext always consumes more energy than computing the exchange. Using Cortex-M4 cycle counts and radio estimates, they argue that computation can dominate for SIKE.

**Main positions.**

- The opener argues that estimates drawn from lightweight symmetric cryptography or older radios can misrepresent public-key exchanges. Others say the radio technology, receive power, packet limits and retransmissions can change the result.
- Some participants ask for measurements of complete exchanges on real devices. Others add that future coprocessors could change the balance between SIKE’s computation cost and its short messages.

**Stand-out messages.**

- One participant reports that Sigfox devices can send 12-byte payloads and receive 8-byte payloads, and says radio use dominates battery life in that setting. (message 4 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/O9Ym_ZreV5Y/m/d6sy6cz9AAAJ))
- Another proposes measuring processor and radio consumption together on two Cortex-M4 devices during key agreement, including fragmentation when a public key exceeds the packet limit. (message 8 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/O9Ym_ZreV5Y/m/wd2ZtOaSAQAJ))

**Outcome in the thread.** A research group shared software-based energy profiles, while the proposed two-device radio experiment remained unreported.

**For adopters.**

- Does the shortest exchange give the longest battery life? Participants say the answer depends on the computation and on how the device sends and receives the messages. (new)

#### [NewHope patent questions, proof corrections and a key-mismatch report](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/P1B_InLVJmU)
2019-05-29 to 2019-09-04 · 10 messages · 7 participants

**The opening message.** A participant asks whether US Patent 9,698,986 B1 might cover part of NewHope or other lattice submissions. They ask whether candidates need changes and whether NIST should seek a declaration from the patent holder.

**Main positions.**

- One participant reads the patent as describing an improvement to NewHope and clarifies that this is a personal interpretation. Another asks whether an unfinished licensing agreement could influence selection.
- A participant questions how NewHope counts samples in its proof. The submission team acknowledges an inconsistency and revises the specification.
- A later question asks whether a reported key-mismatch attack affects NewHope. A respondent says the paper considers active attacks on the version designed for passive security.

**Stand-out messages.**

- The patent holder says it sought no payment for the planned royalty-free grant and had begun discussions with NIST. (message 6 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/P1B_InLVJmU/m/hWLNLNJRBgAJ))
- The NewHope team reports clarifying the sample-count notation and changing the two counts in Theorem 4.4 to one and two. (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/P1B_InLVJmU/m/7Ll4is2HCAAJ))

**Outcome in the thread.** The team posted a revised specification, and the patent holder announced its intention to provide a royalty-free grant without reporting a completed agreement.

**For adopters.**

- Which NewHope version did the key-mismatch paper examine? A respondent says the reported result falls outside the CPA version’s claimed protection and leaves the CCA version’s claim intact. (new)

#### [The security proof in the round-two FrodoKEM specification](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_kBMTq3RM28)
2019-05-24 to 2019-08-12 · 17 messages · 7 participants

**The opening message.** A participant asks for the proof of FrodoKEM’s Theorem 5.1. They question whether the cited results give the claimed tight security bound from the stated OW-CPA assumption.

**Main positions.**

- Respondents explain how the cited proof works from the stronger IND-CPA assumption. The questioner argues that simply substituting that assumption leaves a second issue concerning the scheme’s error distribution.
- The FrodoKEM team says the round-two specification named OW-CPA by mistake. It places the argument about changing error distributions at an intermediate search problem in the proof.

**Stand-out messages.**

- The questioner compares the two submission rounds and identifies where the theorem changed from IND-CPA to OW-CPA. (message 6 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_kBMTq3RM28/m/bxbQub2LBQAJ))
- The submitters explain that the revised proof starts from IND-CPA and handles the error distributions at the OW-PCA step before deriving IND-CCA security in the classical random oracle model. (message 13 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_kBMTq3RM28/m/Zj2CpnEzBgAJ))

**Outcome in the thread.** The FrodoKEM team reported revising Section 5.1, including Theorem 5.1, while retaining the scheme and all its parameters.

**For adopters.**

- Did the specification revision require an implementation change? The team described a correction to the proof and its assumptions, with the same algorithm and parameters. (new)

#### [Public-key rounding and the security model for NTRU LPRime](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/V1RNjpio5Ng)
2019-05-03 to 2019-05-07 · 14 messages · 5 participants

**The opening message.** A participant argues that rounding part of the NTRU LPRime public key makes it differ from the input modeled in Problem 3 of the submission. They suggest restricting the relevant coefficients to multiples of three and leave the security implications open.

**Main positions.**

- The opener says the discrepancy matters when asking whether encryption security follows from a Ring-LWE assumption. They clarify that they are questioning the model, without attributing such a proof to the submitters.
- A respondent says the submission already describes Problem 3 as a simplified target for cryptanalysis. Other participants distinguish the question about the actual public-key distribution from a separate debate about worst-case lattice problems.

**Stand-out messages.**

- A respondent explains that NTRU Prime claimed no Ring-LWE reduction and that attacks on the cryptosystem could differ from attacks on its models. (message 2 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/V1RNjpio5Ng/m/Iu9qoPQbBAAJ))
- A participant considers adding fresh error to alter the distribution, questions whether that would improve security and says a direct implementation could introduce decryption failures. (message 6 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/V1RNjpio5Ng/m/ZtvphnHZBAAJ))

**Outcome in the thread.** Participants acknowledged that the rounded coefficients are multiples of three, and the thread records no change to the scheme or demonstrated attack resulting from the observation.

**For adopters.**

- Does the LPRime name imply that the scheme inherits the LPR encryption proof? The opener describes making that inference and then checking what the submission actually claimed. (new)

#### [Estimating lattice-sieve costs at cryptographic dimensions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VHw5xZOJP5Y)
2019-04-11 to 2019-05-01 · 17 messages · 5 participants

**The opening message.** A participant proposes tables for estimating lattice-sieve costs at specific dimensions used in candidate evaluations. They argue that substituting a dimension into a leading asymptotic formula can omit sizeable terms.

**Main positions.**

- Several participants favor estimates for specific dimensions but question whether the maximum number of points that fit on a sphere predicts how many vectors a practical sieve needs.
- Participants cite experiments, memory costs and improvements to sieving algorithms as reasons to qualify the tables. They also distinguish running one sieve from the full cost of solving the lattice problem.

**Stand-out messages.**

- An implementer reports that a full sieve ran at every tested dimension through 128 using fewer vectors than one spherical-cap calculation suggested. (message 9 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VHw5xZOJP5Y/m/P7DI9oYrCwAJ))
- The proposer reports switching to a spherical-cap estimate. At dimension 300, the revised table exceeds the leading log-cost term by 7.56, compared with 22.9 in the original comparison. (message 11 of 17, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VHw5xZOJP5Y/m/QHgT2tp1CgAJ))

**Outcome in the thread.** The proposer revised the tables and explicitly withdrew the claim that they provide lower bounds on sieving costs.

**For adopters.**

- What does a quoted sieve cost establish about a candidate’s security? Participants distinguish a heuristic estimate for one algorithmic step from the time and memory required for a complete attack. (new)

#### [Private-key reuse in the CPA version of NewHope](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/u3FoYrN-7fk)
2019-03-05 to 2019-04-24 · 21 messages · 9 participants

**The opening message.** A participant describes a key-recovery risk if a protocol reuses a private key in CPA NewHope. They say the effectiveness depends on how the protocol confirms the shared key and distinguish this misuse from an attack on NewHope as intended.

**Main positions.**

- Some participants favor standardizing only CCA2-secure options because accidental key reuse can have serious consequences. They ask whether the extra protection adds a meaningful cost to a complete application.
- Others cite constrained devices, authenticated messaging and bandwidth limits as reasons to retain CPA options. Participants disagree about whether the reported differences would matter to users.
- Participants also dispute how much side-channel protection an ephemeral operation needs and how much masking could help.

**Stand-out messages.**

- A participant reports bandwidth differences of 6% to 12% between corresponding Round5 options and relates them to parameter choices and acceptable failure rates. (message 7 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/u3FoYrN-7fk/m/oJU_m2EFCQAJ))
- In response to a question about masking one-time keys, a participant points out that some side-channel attacks can use a single execution. (message 12 of 21, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/u3FoYrN-7fk/m/2ocuQu44CQAJ))

**Outcome in the thread.** The thread ends without a decision on whether to standardize a CPA option.

**For adopters.**

- Can a protocol reuse a CPA NewHope private key if it checks incoming messages? The opener says the safeguard for the described misuse is to use fresh keys. (new)

#### [Recommended hardware for round-two implementation comparisons](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cJxMq0_90gU)
2019-02-05 to 2019-02-06 · 11 messages · 7 participants

**The opening message.** A NIST representative asks for objections to focusing round-two implementation work on Cortex-M4 and Artix-7. NIST also invites results from teams and third parties working on other constrained devices.

**Main positions.**

- Participants see value in common platforms for comparisons and ask NIST to specify which Cortex-M4 options implementations may use.
- Some argue that smaller controllers still matter because of cost and long product lifetimes. Another questions whether sales figures or devices with a separate cryptographic processor show demand for PQC on the controller itself.

**Stand-out messages.**

- A participant reports that customers using M0, MSP430, 8051 and AVR controllers were asking to run public-key cryptography on the controller. (message 5 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cJxMq0_90gU/m/p9PFPvXLGwAJ))
- A NIST representative says several hardware teams were already implementing many candidates on the two proposed platforms and encourages independent results, including experiments on smaller devices. (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/cJxMq0_90gU/m/qbGEs3TXGwAJ))

**Outcome in the thread.** NIST said it would recommend Cortex-M4 with all options included and Artix-7 as common targets and would consider experimental data from other devices.

**For adopters.**

- Does a Cortex-M4 benchmark establish that a candidate will fit on a smaller controller? Participants asked for direct evidence that implementations could run on targets such as Cortex-M0 and AVR. (new)

#### [NTTRU performance with a dimension-768 NTT](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VK9dROwgY0Y)
2019-01-17 to 2019-01-24 · 23 messages · 10 participants

**The opening message.** The implementers introduce NTTRU, an NTRU-based KEM that uses a dimension-768 NTT for polynomial arithmetic. They report that their constant-time AVX2 implementation outperformed NTRU-HRSS on a Skylake laptop, with the largest gain in key generation.

**Main positions.**

- One participant argues that transmitting a larger ciphertext can outweigh the CPU savings. The implementers say their benchmark specifically compares NTTRU with NTRU-HRSS and discuss ways to reduce ciphertext size.
- One participant favors eliminating decryption failures to simplify security review. Others argue that sufficiently low failure rates can make attacks infeasible and that eliminating failures also has measurable costs.

**Stand-out messages.**

- The implementers report about 6,400 cycles for key generation, 6,100 for encapsulation and 7,900 for decapsulation on their test machine (message 1 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VK9dROwgY0Y/m/5GIPoWhDCAAJ))
- A participant compares NTTRU’s 1,248-byte ciphertext with a 1,047-byte NTRU Prime ciphertext and shows how charging for transmission changes the ranking (message 7 of 23, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/VK9dROwgY0Y/m/PIXc9wTtCAAJ))

**Outcome in the digest.** The kept messages end without agreement on the cost of eliminating decryption failures.

**For adopters.**

- Does the faster KEM on a benchmark machine also cost less on the intended link? Participants identify ciphertext size and transmission cost as inputs to that comparison. (new)

#### [Hardware platforms for comparing second-round implementations](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_0mDoyry1Ao)
2018-12-13 to 2019-03-29 · 18 messages · 11 participants

**The opening message.** NIST suggests microcontrollers and FPGA families already used by implementers as targets for second-round comparisons. It invites alternatives and strongly recommends an AVX2 implementation for Haswell.

**Main positions.**

- Some participants favor one baseline per hardware class so teams can optimize thoroughly. Others want additional targets such as Cortex-M0 to test whether schemes fit on more constrained devices.
- Participants advocating Cortex-M4 say more candidates can run on it. Others ask implementers to report RAM, ROM and hardware features so readers can judge how well results transfer to their devices.
- Several participants ask for hardware comparisons that specify the design goal, such as throughput, energy use or chip area.

**Stand-out messages.**

- A participant argues that choosing Cortex-M3 over Cortex-M4 could change the relative rankings because some polynomial multiplication routines benefit from M4 DSP instructions (message 16 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_0mDoyry1Ao/m/uXo_qPGKAgAJ))
- An implementer reports a roughly sixteenfold speedup at the same chip area in an experimental FrodoKEM FPGA design after replacing its Keccak component with a smaller generator (message 17 of 18, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_0mDoyry1Ao/m/xJIX87BjAwAJ))

**Outcome in the thread.** NIST does not announce a final choice of benchmark platforms in the thread.

**For adopters.**

- Is a candidate too large or slow for a particular device? Participants ask for memory use, timings and the processor features used in the measurement. (MC28)

#### [NIST’s timeline for second-round candidate selection](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9jWcxBOdLRM)
2018-12-04 to 2019-01-28 · 11 messages · 6 participants

**The opening message.** NIST expects to announce the second-round candidates in early January and publish a short report explaining its decisions. It sets March 15, 2019, as the deadline for justified minor revisions and for full submission packages from advancing merged teams.

**Main positions.**

- NIST wants time for researchers to evaluate revised submissions before the August workshop. A benchmark contributor asks teams to supply working, tested software and posts results as implementations arrive.
- Participants question whether the January announcement can proceed during the government shutdown. After returning to work, a NIST representative gives a revised estimate.

**Stand-out messages.**

- NIST schedules the announcement for January 10 at the Real World Crypto conference and says it plans to post the selections to the forum simultaneously (message 5 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9jWcxBOdLRM/m/5xlca9PgDgAJ))
- On January 28, a NIST representative says staff have returned after more than a month away and expect to announce the selections that week (message 10 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/9jWcxBOdLRM/m/LHkOUKrYBwAJ))

**Outcome in the thread.** NIST gives a revised announcement window, and the thread ends before it names any advancing candidates.

**For adopters.**

- Which version does a benchmark cover? NIST says advancing teams may revise specifications and implementations, subject to its review. (new)

#### [Proposed merger of NTRU-HRSS-KEM and NTRUEncrypt](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SrFO_vK3xbI)
2018-11-29 to 2018-12-14 · 11 messages · 4 participants

**The opening message.** The teams announce plans to merge NTRU-HRSS-KEM and NTRUEncrypt around a common CCA conversion. They intend to retain ntruhrss701 and replace NTRU-443 and NTRU-743 with parameter sets designed to eliminate decryption failures.

**Main positions.**

- A participant comparing the merger with NTRU Prime emphasizes that both designs avoid decryption failures but make different choices of polynomial and modulus. Discussion of ThreeBears prompts a correction about which algebraic properties it shares with NTRU Prime.
- One participant argues that including the public key or its seed in a hash limits the work an attacker can reuse across targets. Another favors allowing a larger single-target security margin because it is easier to evaluate.

**Stand-out messages.**

- A submitter releases a technical report and cautions that the highlighted parameter sets reflect a personal preference, with recommendations for a future submission still open (message 5 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SrFO_vK3xbI/m/8A0tr3v6CwAJ))
- A participant asks whether hashing the public key offers enough benefit in schemes that target only class V and have no decryption failures (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/SrFO_vK3xbI/m/utjUZ9hJDwAJ))

**Outcome in the digest.** The teams publish a fuller description of the planned merger, and the final parameter recommendations remain open.

**For adopters.**

- Does a quoted security level cover attacks against any one of many keys? Participants distinguish that question from the cost of attacking one specified key. (new)

#### [Timing leakage in LAC’s error correction](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ELk3ruitqAA)
2018-11-20 to 2018-12-10 · 22 messages · 11 participants

**The opening message.** A participant reports recovering LAC secret keys within hours by measuring variations in decoding time. The participant describes tests against both the reference and optimized implementations and says the attack applies across LAC’s security levels.

**Main positions.**

- The LAC team accepts the timing concern and argues that error correction is worth retaining because it helps keep public keys and ciphertexts small.
- Participants ask how much constant-time decoding would cost. Several point to existing decoders, while others emphasize that performance and error-correction capability depend on the code parameters.

**Stand-out messages.**

- A participant cites the constant-time decoder in Classic McEliece as an existing example in response to questions about whether constant-time error correction is practical (message 11 of 22, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ELk3ruitqAA/m/ggxq3MuZCQAJ))
- The LAC team reports that a change to its BCH decoder appears to prevent the reported attack, at the cost of slower decryption (message 22 of 22, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/ELk3ruitqAA/m/w-ixAQ0KBwAJ))

**Outcome in the thread.** The LAC team says work continues on a more efficient constant-time decoder.

**For adopters.**

- Does a post-quantum security claim cover timing leakage? The reported key recovery concerned the behavior of the supplied implementations at every claimed security level. (MC39)

#### [Round5 merger of Round2 and Hila5](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YsGkKEJTt5c)
2018-08-04 to 2018-08-25 · 10 messages · 4 participants

**The opening message.** The submission team announces Round5, combining the Round2 design with Hila5 error correction. The team says it selected parameters to meet NIST security levels while reducing decryption failures, bandwidth and CPU costs.

**Main positions.**

- A participant questions the assumption that bit errors occur independently and suggests testing conditions under which enough errors occur to measure their relationship.
- A team member acknowledges the uncertainty and describes an early experiment consistent with the predicted per-bit rate. A later analysis finds that several bits can fail together much more often than the independence assumption predicts.

**Stand-out messages.**

- A team member reports one bit error in roughly 2.57 billion trials with experimental parameters and cautions that a single error cannot establish independence (message 4 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YsGkKEJTt5c/m/Ic0gNgzDDQAJ))
- A participant reports that, with modified test parameters, failures occurred in roughly one trial in 5,300, while the independence assumption predicted fewer than one in four billion (message 7 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YsGkKEJTt5c/m/V0eivEroAAAJ))

**Outcome in the thread.** A team member reports running code for a proposed fix, with proof adjustments and parameter selection still under review.

**For adopters.**

- Does a low per-bit error rate establish that a whole message will decrypt reliably? Participants say the estimate also depends on whether errors cluster beyond the decoder’s capacity. (new)

#### [NIST’s request for feedback on stateful hash-based signatures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WN3MJoe1RKQ)
2018-06-13 to 2018-07-06 · 12 messages · 11 participants

**The opening message.** Following publication of XMSS as RFC 8391, NIST asks whether to begin work on XMSS immediately or wait for the expected LMS RFC. It asks about industry use and anticipates a separate process for applications, such as code signing, that can securely maintain signing state.

**Main positions.**

- Some participants favor starting with XMSS because its RFC is available. Others favor evaluating both schemes together so adopters can compare complexity, signature sizes and speed.
- Participants distinguish an Informational RFC from an IETF standard. One also points to the years of review behind the XMSS publication.

**Stand-out messages.**

- A participant reports that some chips already use an earlier version of LMS to sign FPGA firmware and suggests offline root signing as another possible application (message 3 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WN3MJoe1RKQ/m/Fsi_jjdRBAAJ))
- A participant challenges a claimed XMSS speed advantage, reporting that HSS/LMS was three to five times faster for equivalent parameter sets with similar signature sizes (message 12 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WN3MJoe1RKQ/m/uDaLmcZ6BAAJ))

**Outcome in the thread.** NIST does not state whether it will start with XMSS or evaluate both schemes together.

**For adopters.**

- Can the signing system securely maintain state between signatures? NIST identifies that ability as a condition for the uses it expects to approve. (new)

#### [Conditions for an NTT outside power-of-two dimensions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/r9R7OJT6x_c)
2018-04-13 to 2018-04-20 · 11 messages · 6 participants

**The opening message.** A participant challenges the belief that an NTT requires a power-of-two length. For the field with modulus 12,289, the participant explains that 768 divides the modulus minus one, allowing a length-768 transform using radix-3 and radix-2 steps.

**Main positions.**

- Participants distinguish the existence of a transform from the choice of ring for RLWE. One notes that the polynomial `x^768 + 1` factors over the integers, raising a security concern about that particular choice.
- Others give a degree-768 cyclotomic alternative. The discussion then turns to which earlier algorithms preserve the dimension throughout the computation.

**Stand-out messages.**

- A participant gives `x^768 − x^384 + 1` as a concrete degree-768 polynomial and describes how mixed-radix arithmetic applies to it (message 3 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/r9R7OJT6x_c/m/SPLXyym0BQAJ))
- A participant explains that multiplication in the cyclotomic ring needs evaluations only at primitive roots of unity, which can save space and time (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/r9R7OJT6x_c/m/ZruC2KKHBQAJ))

**Outcome in the thread.** A participant acknowledges that an equivalent form of the mixed-radix calculation had appeared by 2001.

**For adopters.**

- Must an NTT-based scheme use a power-of-two dimension? Participants give a counterexample and explain why the defining polynomial still matters. (new)

#### [Quantum attack costs and SIKE security estimates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/waHre1yjIDw)
2018-03-29 to 2018-04-05 · 11 messages · 6 participants

**The opening message.** A participant asks whether attacks known at the time would place two SIKE parameter sets in categories 2 and 4 as well as their submitted categories 1 and 3. The argument compares the cost of attacking SIKE with finding a hash collision and questions how the submission counts quantum memory access.

**Main positions.**

- A submitter accepts the comparison with hash collisions for the attacks then known. Other participants emphasize that physical memory access, error correction and communication can change the cost implied by a query count.
- Participants question whether competing attack estimates allow comparable parallelism and whether a low-memory attack applies to the specific isogeny problem underlying SIKE.

**Stand-out messages.**

- A submitter agrees that the available analysis supports categories 2 and 4 for SIKEp503 and SIKEp751, respectively, claims the submission had not made (message 2 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/waHre1yjIDw/m/-v1Nct6DAgAJ))
- A submitter explains that a low-memory search can be slower when it must find one particular collision and says the submission had used the more conservative generic estimate (message 11 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/waHre1yjIDw/m/3oDuix9CBAAJ))

**Outcome in the thread.** A submitter accepts the proposed interpretation of the two parameter sets, while participants leave aspects of the attack-cost comparison open.

**For adopters.**

- What does a quoted quantum attack cost count? Participants distinguish the number of queries from memory access, parallel processing and the kind of collision required. (new)

#### [Polynomial multiplication speed and timing in NTRU Prime](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fh2xGahC4LE)
2018-03-14 to 2018-06-27 · 11 messages · 5 participants

**The opening message.** Implementers propose speeding up NTRU Prime multiplication by storing the positions of positive and negative coefficients and processing them in parallel. They report about a 1.5-fold speedup over the optimized multiplication routine on their test processor.

**Main positions.**

- Some participants question whether using secret coefficient positions affects execution time. The implementers respond with repeated measurements and attribute the remaining variation in their later results to measurement error.
- A participant argues that comparing four cores with one obscures throughput and energy costs. The implementers confirm the difference in core use and say they used the optimized NTRU Prime code as their baseline.

**Stand-out messages.**

- A participant explains that processing separate operations on separate cores offers another way to use the same hardware and asks for a comparison that accounts for throughput (message 4 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fh2xGahC4LE/m/8WDmL_H4BQAJ))
- The implementers report 12,856 cycles for multiplication and 1,540 cycles for precomputation that depends only on the public input (message 9 of 11, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/fh2xGahC4LE/m/UAttlxQ7AgAJ))

**Outcome in the thread.** The implementers report revised timings, and a final question about the test machine’s CPU patch status goes unanswered.

**For adopters.**

- Does a small measured timing variation establish constant-time behavior? Participants ask whether the variation depends on the key and what evidence separates that effect from measurement noise. (new)

#### [Key-recovery reports and revisions to pqsigRM](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3l4UmEJFi6k)
2018-03-09 to 2019-06-11 · 10 messages · 2 participants

**The opening message.** A participant reports that an implementation recovered an equivalent private key for pqsigRM’s proposed 192-bit parameters within seconds. The participant expects similar performance for the 128-bit parameters and presents that result as a prediction.

**Main positions.**

- The submission team proposes changes to the public code intended to conceal the structure used in the attack while preserving decoding performance.
- The participant reporting the attack argues that successive revisions still expose structure. The team later reports finding a partial recovery attack of its own and revises the design again.

**Stand-out messages.**

- The submitters report that their analysis recovered half of a secret permutation in an earlier revision and describe a further change intended to address the weakness (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3l4UmEJFi6k/m/hFf56FZVAQAJ))
- The team reports that average signing time for pqsigRM511 fell from about 35.5 billion cycles to 11.4 million in a modified version (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/3l4UmEJFi6k/m/H8GlLEYzBgAJ))

**Outcome in the thread.** The team announces another update and says it resolved all issues raised on the forum.

**For adopters.**

- Which revision does a security claim cover? The thread records a demonstrated recovery against one original parameter set, further attacks on revisions and the team’s assessment of its final update. (new)

#### [Searchable tables and performance charts for NIST PQC candidates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0c-hrnEN6NI)
2018-02-14 to 2018-02-19 · 14 messages · 9 participants

**The opening message.** A project maintainer announces a searchable table of NIST candidates and charts based on measurements of the submitted optimized software. The project aims to track candidate status and collect future software and hardware results.

**Main positions.**

- Participants question repeated cycle counts, incomplete submitter listings and a candidate classification. The maintainer identifies a data-import error, and a NIST representative explains why using a code for error correction does not establish what a scheme’s security relies on.
- Contributors explore comparing bandwidth with estimated security. One cautions that speed rankings would require comparably optimized implementations tested across hardware.

**Stand-out messages.**

- The maintainer explains that the recurring value 2,147,483,647 came from an import error and promises a table correction (message 7 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0c-hrnEN6NI/m/LYq_I_toCQAJ))
- A contributor reports a preliminary bandwidth comparison and says ThreeBears’ favorable speed ranking could change once other implementations receive comparable optimization (message 9 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/0c-hrnEN6NI/m/jHrawPGRCQAJ))

**Outcome in the thread.** A contributor shares interactive comparison charts and reports adding NTRU data missing from the earlier charts.

**For adopters.**

- Does inclusion in a software library mean a candidate has been fully vetted or selected? A reader raises that question after seeing the library’s list of supported schemes. (new)

#### [WalnutDSA signature length, encoding and security proof](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IqmPrcdX0QQ)
2018-01-15 to 2018-12-15 · 14 messages · 6 participants

**The opening message.** A participant reports that an earlier forgery method still works after WalnutDSA switched from one private braid to two, but produces signatures too long for the submitted format. The participant also asks how the security proof answers an attacker’s signing requests.

**Main positions.**

- The WalnutDSA team says its length limit rules out the reported forgeries. The participant agrees about those forgeries but questions what the switch to two braids achieved.
- The team says its proof assumes a simulator can answer signing requests. The participant argues that the proof needs to show how to construct that simulator.
- A later analysis attributes a separate forgery risk to the message encoder. The team acknowledges the issue and proposes a replacement.

**Stand-out messages.**

- A participant estimates that encoding collisions reduce the work for a forgery to about 2⁵⁶ operations for the 256-bit parameters and 2³⁵ for the 128-bit parameters (message 12 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IqmPrcdX0QQ/m/VR_kusafBAAJ))
- The WalnutDSA team describes an alternative encoder and reports that its outputs span a much larger space in testing (message 13 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/IqmPrcdX0QQ/m/J0p_wtP4BAAJ))

**Outcome in the thread.** WalnutDSA’s team proposed an encoder change, and the final message separately reports that HQC’s team revised its proof to address a parity observation.

**For adopters.**

- Would a verifier accept the reported forgery? Participants distinguished the overlong signatures from a separate collision that could let one accepted signature verify a different message. (new)

#### [LAC security assumptions and decryption failures](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hoXYKt4hd1k)
2018-01-12 to 2018-04-13 · 19 messages · 7 participants

**The opening message.** A participant challenges LAC’s claimed connection to worst-case problems on ideal lattices. The objection is that LAC draws errors from three values, outside the distributions covered by the cited result.

**Main positions.**

- The submitters offer estimates for known attacks under different parameter choices. Other participants question whether the cited theorems cover LAC’s error distribution or the number of samples it exposes.
- Participants explore whether decryption failures could reveal a LAC256 key, particularly across many targets. Others argue that identifying a failure still leaves uncertainty about which errors caused it.
- One participant flags variable-time decoding. Another reports that initial timing measurements showed no clear relationship with the number of errors corrected.

**Stand-out messages.**

- A participant withdraws a proposed lattice attack after another participant identifies a mistake in the lattice dimensions (message 3 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hoXYKt4hd1k/m/UbzlhU-cAgAJ))
- A participant explains that error correction can make failures rarer overall while making their frequency more sensitive to the choice of ciphertext (message 18 of 19, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/hoXYKt4hd1k/m/Cg3pU9x5BQAJ))

**Outcome in the thread.** Participants withdrew early lattice attack proposals, while the later discussion left key recovery from decryption failures unresolved.

**For adopters.**

- Which failure rate does an estimate describe? Participants distinguished ordinary ciphertexts from deliberately selected ones and asked what an observer could learn from a failure. (new)

#### [Preliminary performance measurements for optimized submissions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CyQPHm_Lv3k)
2018-01-12 to 2018-04-11 · 15 messages · 8 participants

**The opening message.** A NIST representative shares preliminary cycle counts and byte sizes for submissions tested on the reference platform. NIST invites corrections and expects to consider additional implementations and third-party measurements.

**Main positions.**

- Submitters question unexpected security categories and missing entries. NIST says the categories were meant to reproduce submitters’ claims and acknowledges that Edon-K should have been included.
- Participants argue that separate size measurements understate what an ephemeral key exchange transmits. One suggests plotting the combined public-key and ciphertext size alongside operation costs.

**Stand-out messages.**

- A NIST representative explains that an assumption about the ThreeBears naming scheme led to incorrect categories and promises a correction (message 5 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CyQPHm_Lv3k/m/vTfQJL5hAgAJ))
- A participant posts KEM graphs pairing total public-key and ciphertext bytes with the combined average cost of key generation and encapsulation (message 13 of 15, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/CyQPHm_Lv3k/m/cQWDp2__BQAJ))

**Outcome in the thread.** NIST promised table corrections, participants updated the graphs, and a participant withdrew a suspected HILA5 timing error.

**For adopters.**

- Are the bandwidth and processing costs too high for an ephemeral exchange? Participants compared the bytes actually exchanged and the operations required on the tested platform. (MC28)

#### [Plaintext recovery in Compact LWE](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_fOnZNYHdE4)
2018-01-05 to 2018-01-14 · 10 messages · 5 participants

**The opening message.** A group reports recovering the plaintext of every ciphertext it tested under Compact LWE’s recommended parameters, without recovering the private key. It challenges the submission’s rationale for using small dimensions.

**Main positions.**

- Participants reporting the attack say that recovering the exact secret used in encryption is unnecessary to read a message. A second group reports an independent plaintext-recovery result.
- A submitter changes how the public key is calculated and reports that the original test no longer succeeds. The first group reports recovering messages again after adapting its analysis.

**Stand-out messages.**

- A submitter shares a revised reference implementation so others can check the proposed change and test decryption (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_fOnZNYHdE4/m/Df5FURpZAgAJ))
- A participant reports plaintext recovery in all ten revised instances tested at *m* = 50 and seven of ten at *m* = 128 (message 9 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/_fOnZNYHdE4/m/IzeNxh94AgAJ))

**Outcome in the thread.** A submitter confirmed the attack on the revised scheme and said the team would investigate the weakness further.

**For adopters.**

- Does protecting the private key establish message confidentiality? The groups reporting these experiments said they could read ciphertexts while the private key remained unknown. (new)

#### [Counting PQC proposals by field](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1lDNio0sKq4)
2017-12-27 to 2018-04-15 · 14 messages · 5 participants

**The opening message.** A participant shares an independent count of proposals by field. The participant notes discrepancies with previously announced totals.

**Main positions.**

- NIST attributes the differences to submission completeness and choices about categories. It counted encryption and KEM proposals together because it reserved the option to convert between them.
- Participants question whether related submissions should count separately. The LEDA team accepts grouping its two submissions if their differences in construction and key use stay visible.
- One participant proposes comparing sizes across families and cautions that declared bounds and observed test sizes answer different questions.

**Stand-out messages.**

- A participant reports that the largest size observed in a set of tests can understate actual overhead and that some test files and implementations appear to be missing (message 5 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1lDNio0sKq4/m/xjqy4K6SAgAJ))
- The LEDA team explains that its two schemes share a trapdoor, but only LEDAkem uses ephemeral keys and only LEDApkc uses the stated IND-CCA2 conversion (message 6 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1lDNio0sKq4/m/CWshoTDmAgAJ))

**Outcome in the thread.** The compiler revised the classification table several times and reported another update after the first PQC Standardization Conference.

**For adopters.**

- Is a published byte count a declared upper bound or the largest sample observed in testing? Participants identified cases where those figures differed. (new)

#### [McNie decoding attacks and revised parameters](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/b_6q0ZSWJWo)
2017-12-24 to 2017-12-26 · 12 messages · 5 participants

**The opening message.** A participant argues that an error-free part of the McNie ciphertext makes plaintext recovery much cheaper than claimed. The participant estimates that only a few bits of security remain across the proposed parameter sets.

**Main positions.**

- Other participants explain that the opening estimate counts error positions, whereas the submitted codes measure errors by rank. The participant who made the estimate accepts that it does not apply.
- A separate analysis argues that the error-free ciphertext component reduces the number of independent message values an attacker must recover. The submitters agree that this lowers their security estimates.

**Stand-out messages.**

- A submitter posts revised parameter sets after accounting for both the reduced message dimension and an improved decoding estimate for rank-based codes (message 10 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/b_6q0ZSWJWo/m/CLvYDkJiAwAJ))
- A participant estimates that the separate attack reduces the message dimension by a factor of two or three, depending on the parameters (message 11 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/b_6q0ZSWJWo/m/Oa5dgecuBwAJ))

**Outcome in the thread.** The opening participant withdrew the few-bit estimate, and the submitters published revised parameters in response to the separate analysis.

**For adopters.**

- Which attack estimate applies to the proposed parameters? Participants rejected one estimate because it used a different error metric, while accepting a separate reason to revise the parameters. (new)

#### [HK17 key agreement and shared-key recovery](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KaEUbyVSG1o)
2017-12-24 to 2018-01-08 · 16 messages · 5 participants

**The opening message.** A participant asks whether HK17 key agreement fits NIST’s submission categories. The participant also questions whether the proof that both parties derive the same key can legitimately change the order of multiplication.

**Main positions.**

- The submitter cites NIST’s key-agreement terminology and explains that the relevant polynomial powers commute when evaluated at the same input. The opening participant accepts that algebraic explanation but still questions rounding in the examples.
- Several participants report that a passive observer can recover the shared key. The submitter questions whether the analysis covers secret powers, then asks for a numerical demonstration using the submission’s examples.

**Stand-out messages.**

- A participant reports that a faster attack recovers keys almost immediately even at the largest proposed parameter and says the tested method covers almost all keys (message 14 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KaEUbyVSG1o/m/wSpTUijLAAAJ))
- The submitter accepts the original attack and says the changes contemplated for HK17plus exceed what the first round allows (message 16 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/KaEUbyVSG1o/m/egkUff6bBAAJ))

**Outcome in the thread.** The submitter withdrew HK17.

**For adopters.**

- What does a successful key-agreement example establish? Participants distinguished whether both parties obtain the same key from whether an observer can obtain it too. (new)

#### [DME implementation constants and security estimates](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YiRH4tDXe_k)
2017-12-23 to 2018-01-13 · 10 messages · 4 participants

**The opening message.** A participant reports that a polynomial described as irreducible in the DME implementation document can be factored. The participant says two constants differ in the reference code and that the code’s values do give an irreducible polynomial.

**Main positions.**

- A participant argues that separating the public map into two simpler maps could bring inversion below the claimed 256-bit cost. A submitter considers larger parameters and a modified construction.
- The submitter questions whether the decomposition method works over the two-element field. Other participants say a gap in the cited proof leaves the method’s practical success open.

**Stand-out messages.**

- A participant reports that the component maps were easy to invert in experiments, making the initial decomposition the decisive step in the proposed attack (message 4 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YiRH4tDXe_k/m/9dz5X4n1AgAJ))
- A NIST representative says first-round evaluation will use each submission’s original algorithm and parameters (message 8 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/YiRH4tDXe_k/m/RiWuLLm4AQAJ))

**Outcome in the thread.** Participants called for an implementation test, and the thread ends without a reported decomposition of a submitted DME public key.

**For adopters.**

- Which version does a security estimate cover? The thread discusses several DME revisions, while NIST specifies the original submission as the object of its evaluation. (new)

#### [What QROM proofs establish for proposed KEM parameters](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WxRmVPhAENw)
2017-10-14 to 2017-12-09 · 44 messages · 11 participants

**The opening message.** A participant argues that some KEM proofs give bounds too weak to support the security claimed for the proposed parameters. The participant highlights a paper claiming a tighter QROM proof and asks which assumptions and decryption-failure rules it needs.

**Main positions.**

- Some participants question whether a QROM proof should be required. Another argues that a classical random-oracle analysis leaves out quantum queries to a public hash function.
- One participant asks what credit a proof deserves when its bound is uninformative at the advertised parameters. Another argues that a reduction can still support the underlying design, while known attacks guide parameter selection.

**Stand-out messages.**

- A participant uses hash preimage search to explain why allowing queries in superposition changes the estimated work even for a public, unchanged hash function (message 12 of 44, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WxRmVPhAENw/m/hsQbyvkXAQAJ))
- A participant explains that judging a parameter choice requires analyzing a specific cryptosystem against known or extrapolated attacks (message 40 of 44, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WxRmVPhAENw/m/BFw86H5fAgAJ))

**Outcome in the digest.** The discussion ends without a stated decision on how NIST would weigh proofs whose bounds are weak at the submitted parameters.

**For adopters.**

- Does the proof support the parameter set used for the performance claim? Participants distinguished evidence about a design from a numerical security bound for a particular configuration. (new)

#### [Updated submission API for performance and known answer tests](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Sp1UYDd32qc)
2017-09-05 to 2017-09-06 · 10 messages · 7 participants

**The opening message.** NIST announces that performance measurements and known answer tests will use the same eBATS calls. It also describes how `randombytes()` will produce reproducible test results and announces code for a seed expander.

**Main positions.**

- Participants ask how to initialize the test generator and verify their outputs before the submission deadline. NIST explains the seed requirements and says it is preparing scripts.
- Participants ask whether schemes must adopt the supplied seed expander. NIST says its use is optional, including within a submitted algorithm.

**Stand-out messages.**

- A NIST representative explains that the 384-bit initialization input supplies 256 bits for the generator’s key and 128 bits for its internal value (message 4 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Sp1UYDd32qc/m/VgqUuWRIAAAJ))
- NIST declines to describe the seed expander as equivalent to SHAKE because that could imply the same security properties (message 5 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/Sp1UYDd32qc/m/2IddR0GMAgAJ))

**Outcome in the thread.** A participant confirmed the sample generator output, while the final question about an API for key exchange with reconciliation information went unanswered.

**For adopters.**

- Does reproducing a test vector require using the same seed expander inside the algorithm? NIST distinguished the test generator from the optional component available to scheme designers. (new)

#### [ANSI C and third-party library rules for submissions](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/letUUO7L2h0)
2017-08-07 to 2017-08-08 · 10 messages · 5 participants

**The opening message.** NIST announces revised guidance for mandatory reference and optimized implementations, including limits on original assembly and exceptions for third-party libraries. It lists NTL, GMP and OpenSSL and sets September 1 as the deadline to request another library.

**Main positions.**

- Participants ask whether the build must work on both Windows and Linux and whether ANSI C means C89. NIST clarifies that either operating system is sufficient and that C99 and C11 are acceptable.
- NIST emphasizes portability for mandatory implementations and allows additional implementations in other languages. A participant argues that restricting assembly can understate the speed achievable on a particular processor.

**Stand-out messages.**

- A NIST representative corrects the opening platform instructions and confirms that submitters may choose Windows or Linux (message 5 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/letUUO7L2h0/m/1sGrn70WAAAJ))
- A participant explains that SUPERCOP can test multiple implementations and report the fastest working one on each benchmark machine (message 10 of 10, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/letUUO7L2h0/m/Tn9ZOequCgAJ))

**Outcome in the thread.** NIST confirmed that mandatory implementations could use C99 or C11 with GCC 6.4.0 and retained the restriction on submitter-written assembly.

**For adopters.**

- Does a mandatory optimized implementation show the fastest speed achievable on a target device? A participant argued that processor-specific code could change the benchmark. (new)

#### [Post-quantum benchmarking and random-number generation](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PW6GF-wHGFE)
2017-07-23 to 2017-07-28 · 14 messages · 6 participants

**The opening message.** A participant announces that SUPERCOP can benchmark post-quantum submissions, including KEMs. The participant also describes SUPERCOP’s use of generators that erase old keys promptly and argues that they are simpler to analyze than NIST’s AES-CTR-DRBG.

**Main positions.**

- A participant favors a common interface for reproducible randomness so submitters can concentrate on their schemes. Others ask how NIST will compare encryption and KEM submissions, and NIST points to its published conversions.
- Some participants question the practical benefit of a random IV with AES-256 across many users. NIST defends it as a general default and describes multi-key resistance as desirable but optional.

**Stand-out messages.**

- NIST explains that its conversion from a KEM to public-key encryption uses the encapsulated key for AES-GCM encryption of the message (message 4 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PW6GF-wHGFE/m/gA04s3-aAQAJ))
- A NIST representative says categories 1, 3 and 5 use the cost of single-key recovery as a benchmark, with the attacker’s goals defined separately (message 7 of 14, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/PW6GF-wHGFE/m/xPq11olkAQAJ))

**Outcome in the thread.** NIST retained its suggested symmetric primitives, including AES-256-GCM with a random IV, and said further randomness guidance would follow.

**For adopters.**

- Does a security category specify the work needed to compromise any one user in a large deployment? Participants distinguished the single-key benchmark from claims about attacks across many keys. (new)

#### [Vector instructions and optimized ANSI C implementations](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qNxaWUtGtd8)
2017-05-31 to 2017-06-01 · 12 messages · 6 participants

**The opening message.** A participant asks how an optimized x64 implementation can demonstrate an algorithm’s speed when the call specifies ANSI C. They propose allowing intrinsics or assembly and specifying which vector instructions the target processor supports.

**Main positions.**

- Some participants argue that optimized ANSI C can show improvements that carry across platforms and give reviewers a common basis for comparison.
- The opening participant agrees that portable code can illustrate those techniques but argues that algorithms gain different amounts from vector instructions, so their relative speeds can change on x64.
- One participant questions the work of maintaining two versions. An implementer replies that a simple reference version is easier to check against the specification and can then be used to verify faster code.

**Stand-out messages.**

- A participant notes that the call allows teams to submit additional implementations alongside the two ANSI C versions (message 2 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qNxaWUtGtd8/m/bryHhXW0CAAJ))
- An implementer describes two ways to compute the authentication path for a hash-based signature. The reference code follows the draft closely, while a more complicated tree traversal demonstrates the speed achievable in portable code (message 10 of 12, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/qNxaWUtGtd8/m/P0SDCSoaAAAJ))

**Outcome in the thread.** The thread ends without a stated NIST decision on vector instructions.

**For adopters.**

- Does a faster tree traversal need different test vectors? The implementer says the same vectors apply to both versions. (new)

#### [Randomness in ANSI C submissions and benchmarks](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q6sEhkxZLSU)
2017-04-01 to 2017-05-01 · 16 messages · 7 participants

**The opening message.** A participant says some schemes must specify their random generator as part of the algorithm. They interpret NIST’s guidance as calling for an approved generator in those cases.

**Main positions.**

- A NIST representative argues that timing should include the cost of generating extra random bytes, including bytes consumed when a signature scheme rejects a sample and tries again.
- Some participants propose a common generator in the test software so teams can reproduce tests and compare candidates without each team optimizing the same code.
- A participant distinguishes drawing fresh randomness from reproducing a sequence at both ends of an exchange. For a generator that rekeys after each call, they say two one-byte requests can produce different output from one two-byte request.

**Stand-out messages.**

- A NIST representative explains that an approved DRBG may take input directly from `randombytes()` and use its output to seed another generator (message 8 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q6sEhkxZLSU/m/kkK7LNPYCAAJ))
- A participant disputes NIST’s description of the SUPERCOP test generator, saying it produces fresh output on successive calls within a run and repeats the sequence across known-answer test runs (message 12 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/q6sEhkxZLSU/m/tXyMVhPjAAAJ))

**Outcome in the thread.** NIST said it would retain Known Answer Tests and leave DRBG implementation to algorithm designers.

**For adopters.**

- How much of a benchmark time comes from generating randomness? Participants say the cost depends on how many bytes the scheme consumes and what the platform provides. (new)

#### [Key encapsulation and key exchange in NIST’s call for proposals](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/oc3Xl0ZKLGI)
2016-10-28 to 2016-11-22 · 13 messages · 9 participants

**The opening message.** NIST says its revised call will request key encapsulation mechanisms (KEMs) and asks for feedback. It seeks chosen-ciphertext security for general use and will also consider chosen-plaintext security for purely ephemeral exchanges whose protocols require only passive security from the KEM.

**Main positions.**

- Some participants argue that fitting an interactive exchange into a KEM interface leaves questions about authentication, forward secrecy and the cost of generating fresh keys. They ask NIST to address those protocol requirements explicitly.
- NIST representatives say schemes such as New Hope can fit the interface and that extra functionality can count in a submission’s favor. They describe the project’s focus as selecting underlying algorithms that protocols can use.

**Stand-out messages.**

- A participant explains that using a long-lived KEM key provides no forward secrecy in the example discussed, while generating a fresh key raises the question of how to authenticate it (message 6 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/oc3Xl0ZKLGI/m/S4xIjzkUAAAJ))
- A participant asks for distinct options for stateless messaging, such as email, and stateful protocols, such as TLS, where forward secrecy matters (message 12 of 13, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/oc3Xl0ZKLGI/m/mCCU4q1TAgAJ))

**Outcome in the thread.** NIST said the final call and FAQ would clarify expectations for ephemeral and static keys.

**For adopters.**

- Does using a KEM authenticate the sender? Participants describe authentication as a protocol step, with a signature over the exchange transcript as one example. (MC35)

#### [NIST’s proposed categories for measuring security strength](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lBc-Gj2rSx0)
2016-10-28 to 2016-11-28 · 16 messages · 6 participants

**The opening message.** NIST requests feedback on five proposed security categories. It would compare the cost of attacking a parameter set with the cost of attacking an AES or SHA benchmark across a range of assumptions about circuit depth and the relative cost of quantum and classical gates.

**Main positions.**

- Some participants argue that precise bit counts hide uncertainty in attack estimates. They also warn that emphasizing high classical security targets could favor schemes that perform poorly under applications’ bandwidth or speed constraints.
- NIST representatives describe the categories as preliminary estimates for comparing performance at similar strengths and planning future transitions. They say higher targets also serve users who need data to remain secret for decades.

**Stand-out messages.**

- A NIST representative says a new attack could move a parameter set into a lower category while leaving the scheme under consideration if the result raises no concern about its maturity (message 4 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lBc-Gj2rSx0/m/2x7mqNz3AQAJ))
- A participant argues that choosing an algorithm for its performance at a high security target could delay deployment even if the standard also offers lower-strength parameters (message 12 of 16, [message](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/lBc-Gj2rSx0/m/bNu1xwHcBQAJ))

**Outcome in the digest.** The kept messages end without a final decision on the categories.

**For adopters.**

- Does a category give a precise cost for a future attack? NIST describes it as a comparison whose practical meaning depends on assumptions about the attacker’s hardware. (new)
