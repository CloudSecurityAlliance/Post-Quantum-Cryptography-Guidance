# IETF mailing lists on post-quantum cryptography: 167 threads, 2016–2026

Collected December 15, 2026, for [#145](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/145). The [Hacker News note](hacker-news-threads.md) records what the public asks. This note records what the people writing the standards argued about: the IETF and IRTF working groups that define post-quantum TLS, certificates, SSH, IPsec, OpenPGP and the rest. Their disputes decide what products will ship, and their asides show where adopters are likely to go wrong.

This note shows **what participants said**, not what is true or what was decided. A thread can end before a decision, and later threads can reverse it. Each summary says only what its thread states. For corrections with sources, see the [misconceptions catalog](misconceptions.md).

**No one is named.** The archive is public, but this project doesn't write about specific people. Participants are described by role where the thread makes it clear (a chair, an area director, a draft author, an implementer). Individual drafts appear under their identifiers, which often include an author's surname; that is the only place a name appears.

## Method

- **Finding threads.** The IETF mail archive was searched on December 15, 2026, through its anonymous IMAP service (imap.ietf.org). The web archive turns away scripted requests. The search covered 21 lists: TLS, CFRG, PQUIP (`pqc`), LAMPS (`spasm`), SSHM (`ssh`), CURDLE, OpenPGP, IPsecME (`ipsec`), HPKE, COSE, JOSE, SAAG, UTA, ACME, MLS, SECDISPATCH, DNSOP, the general IETF list, and the KEM-combiners, PQ-DNSSEC and crypto-panel lists. It matched subjects against 33 terms (quantum, PQ, ML-KEM, Kyber, ML-DSA, SLH-DSA, hybrid, KEM, composite, combiner, XMSS, LMS, NTRU, CNSA and others).
  - 18,143 messages matched. Grouped by list and subject, they formed 2,713 threads.
  - 196 threads had at least 20 messages, and 188 of those started in 2014 or later.
  - 10 where the match was incidental were dropped: TLS handshake mechanics, MLS trees, hash-to-curve, HPKE key formats, and process threads. That left 178.
  - A thread posted to several lists appears once per list. Copies with the same subject were merged: seven threads ran on two lists and two on three. That left 167 threads with 8,017 distinct messages. The earliest starts in 2016.
- **What "thread" and "replies" mean.** A thread is one list's messages under one subject. A discussion that changed subject is split, and replies under a new subject are missed. "Replies" counts messages that answer a message directly. Mailing lists have no votes, so a reply count measures discussion, not agreement.
- **Collecting.** Threads still active on December 15, 2026 were collected as they stood that day. For each message, only the date, the archive link and the text were kept. Quoted text, signatures and email addresses were stripped. Each sender was replaced with a pseudonym that holds within one thread. Senders' names were not stored with the text.
- **Drafting.** Each thread became a digest: the opening message, then the later messages in date order.
  - 88 threads fit in 8,000 words, so every message went in, each cut to 350 words.
  - For the 79 longer threads, the digest kept:
    - the 12 most-replied-to messages;
    - up to 8 messages that mention consensus;
    - the last three messages;
    - the earliest of the rest at 60 words each, until the budget ran out.

    The rest were left out, so a summary of a long thread can miss a point made in an omitted message. For these 79 threads the outcome line is headed "Outcome in the digest": it covers the messages the digest kept, which always include the last three, so "no decision is stated" there means none appears in the kept messages.

  OpenAI Codex drafted each section from its digest, with these rules: paraphrase, attribute every argument, name no one, report an outcome only if the thread states it, and use at most one quotation of 12 words or fewer per thread.
- **Checking.** Claude, which directed the research, checked every section with a script:
  - each heading links the thread's opening message;
  - the message, participant and date counts match the data;
  - each of the 351 linked messages is in its thread, with the stated reply count;
  - no quotation runs over 12 words;
  - no sender's name appears. This was checked against the 494 sender names, which are held locally and not published.

  The script found three mistyped links, which were corrected. Claude also reviewed the sections for names and overclaiming. No person has reviewed the summaries.
- **Logged.** Every thread and every linked message is recorded in the [research log](../data/research-log/README.md).

Limits:
- Standards participants are specialists, not typical adopters.
- Subject search misses post-quantum discussion under other subjects.
- The outcome lines report only what the thread or digest says, not what happened afterwards.

## Across the threads

### Volume

Of the 18,143 matched messages, 15,573 have subjects that name a post-quantum term directly. These are the search terms other than "hybrid" and "KEM", which also match unrelated topics, plus PQUIP. The table shows the 15,401 of them dated 2016 to 2026, across the 21 lists:

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Messages | 137 | 193 | 82 | 183 | 85 | 160 | 881 | 1,305 | 3,034 | 4,768 | 4,573 |

Discussion jumped in 2022, when NIST chose its first algorithms, and again in 2024, when it published the standards. The largest threads of 2025 and 2026 are adoption calls and last calls on specific drafts.

### Largest threads

| Thread | List | Started | Messages | Participants |
|---|---|---|---|---|
| [Renewed working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/ol2otAvtdDrdz_xY0_eKcuY1om0) | tls | 2026-06 | 603 | 193 |
| [Last call on ML-KEM identifiers in draft-ietf-lamps-kyber-certificates](https://mailarchive.ietf.org/arch/msg/spasm/5Z682GmYPv607umuEbwp2-c56NA) | spasm | 2025-01 | 335 | 38 |
| [Working group last call on draft-ietf-tls-mldsa](https://mailarchive.ietf.org/arch/msg/tls/0aXUb2aovzclOBLvrHt64pn_KQg) | tls | 2026-04 | 270 | 61 |
| [Second working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/-Te4ZxhhFiQ9CwPaLnAta63mCn0) | tls | 2026-02 | 201 | 53 |
| [Last call on composite ML-DSA signatures for X.509 and PKIX](https://mailarchive.ietf.org/arch/msg/spasm/O8FioGH2oT1MwuiHy0SmlJOIERY) | spasm | 2025-09 | 137 | 33 |
| [Post-quantum signature choices in draft-ietf-openpgp-pqc](https://mailarchive.ietf.org/arch/msg/openpgp/Qrg41OFg_tmlvRg_NGXqGYSCoaU) | openpgp | 2024-02 | 131 | 17 |
| [Last call on hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/Yt4TwqAHamHSktChXbBggYjWods) | tls | 2025-10 | 130 | 35 |
| [Request to extend review of ML-KEM and ML-DSA private key formats](https://mailarchive.ietf.org/arch/msg/spasm/6iUmCadOg3PfGja7j26-MUXTUVk) | spasm | 2025-01 | 127 | 33 |
| [ML-DSA signatures in TLS](https://mailarchive.ietf.org/arch/msg/tls/nxYSuH6gC9c59QQ_xdfODHSd9ts) | tls | 2024-10 | 122 | 21 |
| [Formal analysis of standalone and hybrid ML-KEM in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/yDET33KZbtU85IqrZ0kuZG4nUMw) | tls | 2026-06 | 112 | 30 |
| [Documenting NTRU Prime key exchange in SSH](https://mailarchive.ietf.org/arch/msg/saag/WTPLc60EOamzg9HHSqEDiLmaz5c) | saag, ietf | 2024-03 | 112 | 30 |
| [First working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/Pzdox1sDDG36q19PWDVPghsiyXA) | tls | 2025-11 | 109 | 35 |

### What the arguments are about

- **Standalone ML-KEM or hybrid only.** The TLS draft for ML-KEM alone went through an adoption call, three last calls, a liaison from IEEE 802.11 and a formal analysis. Four of the twelve largest threads are about it.
  - Supporters cite shipped implementations, government requirements and other standards bodies that need a document to cite.
  - Opponents argue that publishing an RFC reads as an endorsement, and that dropping the classical component gives up protection if ML-KEM or its implementation fails.
  - Both sides refer to the registry's "Recommended" column, which marks the hybrid as the preferred option; they disagree on whether readers will notice it.
- **Composite or separate signatures.** Composite signatures pack a post-quantum and a classical signature into one algorithm.
  - Supporters cite devices whose trust anchors are hard to replace, and protocols with room for only one signature.
  - Opponents cite cost and complexity, and the option of sending two separate signatures.
  - Reviewers argued that some composites lose a property ML-DSA has on its own: with them, an attacker without the signing key could produce another valid signature for a message that is already signed.
  - A 2023 adoption call found no consensus. The draft was adopted later, and its 2025 last call ended with plans for another.
- **Private key formats.** The question was whether ML-KEM and ML-DSA private keys travel as a 32- or 64-byte seed, as the expanded key, or as both. It produced 335 and 127 messages in early 2025.
  - Hardware that never kept the seed can export only the expanded key.
  - Carrying both raises the question of what to do when they disagree.
- **How to combine algorithms in a hybrid KEM.** The research group (CFRG) debated generic combiners and which properties each component must have. It also debated whether faster designs are safe when an implementation skips a check that interoperability testing wouldn't catch ([generic and concrete hybrid KEM drafts](https://mailarchive.ietf.org/arch/msg/cfrg/n-h_XAdiZUw-BSo-cqJsl5-Lrck), [requirements for hybrid KEMs](https://mailarchive.ietf.org/arch/msg/cfrg/e-RkN2FePZe6rZILtHKchmyX8lc)).
- **Which SSH hybrid to recommend.** OpenSSH shipped an NTRU Prime hybrid years before ML-KEM was standardized. The SSH group argued over MAY and SHOULD in the registry, through an appeal and three consensus calls ([registry guidance](https://mailarchive.ietf.org/arch/msg/ssh/8hui9ZbA_wUJP6KiM27HEFRo52k)). The practical point raised there: a new client that implements only the ML-KEM hybrid can end up with a classical exchange when it connects to an older server.
- **Large hash-based signatures in TLS.** The chairs declared consensus to adopt SLH-DSA on the first call, then reopened the call after an appeal. The second call proposed an applicability statement flagging slow signing and signatures from 7,856 to 49,856 bytes. It ended in adoption, with publication on hold until another standard or significant implementations show demand ([second adoption call](https://mailarchive.ietf.org/arch/msg/tls/R8jw8Gh3_BGCpXwwFAyrs0YPfS4)).

### Where adopters can go wrong

Each summary ends with questions and confusions that matter to people deploying post-quantum cryptography. 83 of these match an existing catalog entry. The six tags used most cover 67 of them, and eleven other entries cover the remaining 16:

| Thread summaries | Catalog entry |
|---|---|
| 15 | MC26 "Hybrid is required everywhere," or "hybrid is pointless" |
| 14 | MC19 "Configured, supported, or present means protected" |
| 13 | MC25 "Stacking more algorithms is always safer" |
| 13 | MC12 "Signatures need the same urgency as encrypted data," or "signatures can wait" |
| 7 | MC28 "Post-quantum cryptography is too big and slow to deploy" |
| 5 | MC30 "Crypto-agility means we'll just swap algorithms later" |

Another 84 questions are new to the catalog. Most fall into six groups:

- **What IETF status means.**
  - A registered code point, a "Recommended" flag, a mandatory-to-implement requirement, working group adoption and Informational status are different things. Participants worried that adopters and purchasers would confuse them.
  - `Recommended=N` doesn't identify a flaw, and a code point doesn't make an algorithm mandatory ([hybrid ECDHE-MLKEM last call](https://mailarchive.ietf.org/arch/msg/tls/Yt4TwqAHamHSktChXbBggYjWods)).
- **Moving private keys.** Whether a key can be moved to new hardware depends on which format the old device can export and the new one can import (seed, expanded key or both). The same key can also appear under different identifiers.
- **Interoperability details.**
  - Draft versions and early code points (Kyber before ML-KEM).
  - The order of shared secrets in a hybrid.
  - Label bytes.
  - Algorithm names in SSH.

  Two products that both "support ML-KEM" can still fail to connect.
- **Signing large data and remote signing.** Pure ML-DSA versus HashML-DSA: whether a remote signer or smartcard can be sent a digest, and what it then signs ([HashML-DSA in CA certificates](https://mailarchive.ietf.org/arch/msg/spasm/RulUE3ODsmJKEt0B_4J0dvxsNTs), [pure and prehash composites](https://mailarchive.ietf.org/arch/msg/spasm/J6fkMAJ_MKzLcs1vg0fOO6daMDw)).
- **Reading national guidance.** Participants argued that leaving an algorithm out of a national catalog or guideline does not by itself show it is insecure, and that one country's selection doesn't bind other implementations ([BSI guidance on hybrid KEMs](https://mailarchive.ietf.org/arch/msg/openpgp/rwzt-vG6QconOITuBChAIfD4ktw)).
- **Key reuse and randomness.** Whether an ephemeral key may be reused across connections, which value must be fresh, and whether a failed handshake should trigger an ML-KEM retry ([key share reuse](https://mailarchive.ietf.org/arch/msg/tls/T8wwc3h9b072eOaEdjZfgYKMW2w), [ML-KEM failures](https://mailarchive.ietf.org/arch/msg/tls/nwmf8mQBodwIEAiPzoiGPlpgT1U)).

## The threads

Newest first within each period. Each section covers the opening message, the main positions, the messages that stand out, the outcome as the thread states it, and the questions that matter for adopters.

### 2026 (43 threads)

#### [Adding an Ed448 option to draft-ietf-sshm-composite-sigs](https://mailarchive.ietf.org/arch/msg/ssh/94Vb2ZGQSMmZlVt_nv2spG3LFYw)
ssh · 2026-12-08 to 2026-12-09 · 20 messages · 10 participants

**The opening message.** A participant asks the SSH working group to add ssh-mldsa87-ed448 alongside its Ed25519 and P-384 composite signatures. The proposer points to an existing specification and wants a classical component outside both Ed25519 and the NIST P-curves.

**Main positions.**

- The proposer favors Ed448 for its security margin, speed, and ease of implementation. Others question the case for moving away from 256-bit curves before more evidence is public.
- Some participants favor more alternatives as insurance against weaknesses in individual schemes. Others point to the cost of maintaining each option and the difficulty of withdrawing one once devices depend on it.

**Stand-out messages.**

- One participant argues that every server-enabled option needs a sound implementation because a client can select a weak one during negotiation. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/heLzSobvsVPo1etfQLGG03ZhUng))
- A user reports that an OpenSSH update disrupted connections at work by changing key-exchange defaults, even though the machines still supported a mutually acceptable algorithm. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/vuE4jRF3H79usM_LVZHDgti8t70))

**Outcome in the thread.** The thread ends without a decision on adding ssh-mldsa87-ed448.

**For adopters.**

- How easily can an SSH algorithm be retired? Participants describe older devices that still require it and downstream users who may defer updates to retain access. (MC30)

#### [A TLS code point for MLKEM768X448](https://mailarchive.ietf.org/arch/msg/tls/a3qAbXYHfMbbuLJJWQSW4Z-2X0o)
tls · 2026-12-05 to 2026-12-12 · 39 messages · 20 participants

**The opening message.** A draft author reports adding MLKEM768X448 and requesting a TLS code point after reports of unpublished attacks on traditional cryptography. The author argues that X448 offers a larger classical security margin than X25519 and that pairing it with ML-KEM-768 keeps the client key share smaller than pairing it with ML-KEM-1024.

**Main positions.**

- Supporters want an interoperable option for deployments that require a hybrid and want to retain confidence in its classical component.
- Others favor continuing the rollout of X25519MLKEM768 and prioritizing authentication. Some consider the unpublished information insufficient to change recommendations, while others would consider standalone ML-KEM.

**Stand-out messages.**

- An implementer corrects an earlier report about OpenSSL plans. The planned addition was MLKEM1024X448, and there were no immediate plans for MLKEM768X448. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/TZgHLrzsF3Xlbv8jMJMc1WwS7Hg))
- One participant attributes their confidence in the deployed hybrid chiefly to ML-KEM-768 and sees P-384 as a temporary option for servers lacking ML-KEM support. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/LMLbrXLAefOXdw5IBttnnC6gjrs))

**Outcome in the digest.** The author later reports registering two X448-based algorithms, and the digest records no change to TLS recommendations.

**For adopters.**

- Can an administrator switch from X25519 to X448 by changing a preference? Participants distinguish a registered combination from one that both peers’ released TLS libraries implement. (MC30)

#### [Working group last call on draft-ietf-tls-composite-mldsa](https://mailarchive.ietf.org/arch/msg/tls/3DcPS7C-Mor5qL5IBZpP64hSaSw)
tls · 2026-12-04 to 2026-12-15 · 84 messages · 39 participants

**The opening message.** The working group opens a last call through December 18 on publishing draft-ietf-tls-composite-mldsa. The draft pairs ML-DSA with traditional signatures for TLS 1.3 authentication, including certificate signatures, to guard against a weakness in ML-DSA or its implementation.

**Main positions.**

- Critics favor registering code points without publishing the draft. They question how sites will manage certificates across many combinations and whether the composites preserve properties applications expect from ML-DSA.
- Supporters argue that a fresh handshake transcript makes ordinary unforgeability sufficient for TLS authentication. They also cite private networks where operators can deploy one combination across all peers.

**Stand-out messages.**

- A draft author distinguishes signing a fresh handshake transcript from identifying a certificate by its fingerprint. The author acknowledges that changing a valid certificate signature can change its fingerprint. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/1pAsqgCHdSLazTQ8s45xqMsrkwY))
- A participant reports that 3GPP approved text specifying composite signatures for its networks and cites interoperability there as a reason to publish. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/K32s9oqTnYwihZurEwAn5UVj25Y))

**Outcome in the digest.** Collection stopped on December 15, before the call's December 18 deadline; no decision is recorded by then.

**For adopters.**

- Does a certificate fingerprint have to identify the same signed object consistently? Participants distinguish applications that rely on that property from TLS peers verifying a fresh handshake. (new)

#### [Reviving hash-based SLH-DSA signatures for SSH](https://mailarchive.ietf.org/arch/msg/ssh/r7MIjjWTzn43Os6wnUTk977dHII)
ssh · 2026-12-03 to 2026-12-13 · 22 messages · 13 participants

**The opening message.** An SSH user asks how to revive a proposal pairing Ed25519 with SLH-DSA, seeking an alternative to ML-DSA after questions about module lattices. The user asks whether slow signing matters as much for a personal login key.

**Main positions.**

- Some participants favor a traditional signature alongside SLH-DSA to hedge against implementation faults. Others favor standalone SLH-DSA as a fallback and want to limit the parameter choices implementers must support.
- Participants weigh fast signing against smaller signatures. They give different weight to signing latency for interactive logins, packet size on the wire, and the needs of long-lived keys.

**Stand-out messages.**

- One participant says the 256s signature fits narrowly within the packet size SSH implementations must accept, while 256f exceeds it. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/RD7xptEMnAFLIQ1M7fSO63FURvs))
- The author of an experimental OpenSSH implementation reports testing SHA2-128f and subsequently leaning toward SHAKE-256s, with one or at most two parameter sets for a fallback. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/Uz84CUltSSIYXai1AIbvFJtTZ2A))

**Outcome in the thread.** Participants expressed interest, but the thread records neither adoption nor agreement on a parameter set.

**For adopters.**

- Is a hash-based SSH signature too slow for a user key? Participants suggest considering how often the user signs and whether the resulting signature fits the peer’s packet limits. (MC28)

#### [What reported attacks mean for SHA-2 hash-based signature parameters](https://mailarchive.ietf.org/arch/msg/cfrg/Nt2jDyXJY1aSa7I8GqvEropOrR0)
cfrg · 2026-11-20 to 2026-11-24 · 22 messages · 9 participants

**The opening message.** A participant asks how much storage 2^64 signatures would represent, using DNA storage as a comparison. The forwarded discussion describes two papers claiming lower security bounds for certain SHA-2-based HSS/LMS and XMSS parameter sets.

**Main positions.**

- Some participants question the practical significance of the storage and computation required. A paper author agrees that the costs are impractical today but argues that a lower security bound matters when schemes are chosen for their advertised guarantees.
- One participant proposes phasing out SHA-2 broadly. Others ask which parameter sets are affected and point to existing SHAKE256 options.

**Stand-out messages.**

- A paper author explains that 2^64 target signatures came from NIST’s resource model and distinguishes the theoretical bound from a practical attack. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/E0g2FgGd_ChQEhuKNpsgWttrBWg))
- The author identifies existing SHAKE256 parameter sets for HSS/LMS and XMSS that the reported attacks do not affect, distinguishing them from similarly named XMSS sets using SHAKE128. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/j4tYNZdMjWpF80aaaUJzJoSzbP0))

**Outcome in the thread.** The discussion closes with a revised estimate for one parameter set and no stated deprecation decision.

**For adopters.**

- Must one key produce all the target signatures? A participant retracts that assumption, and a paper author explains that exposure for a particular verifier depends on signatures under all the keys it accepts. (new)

#### [Adopting composite signature authentication for IKEv2](https://mailarchive.ietf.org/arch/msg/ipsec/wEqP6ae5Mbcq5DRQ1AJMImXiMLM)
ipsec · 2026-10-14 to 2026-11-02 · 25 messages · 17 participants

**The opening message.** The IPsecME working group opens an adoption call through October 28 on using composite certificates for IKEv2 authentication. The draft pairs ML-DSA with a traditional signature to protect authentication if either component develops a weakness.

**Main positions.**

- Supporters say composite keys fit existing IKEv2 negotiation with little protocol change. An objector cites implementation experience and warnings about hybrid signatures, including the loss of strong unforgeability.
- Some participants want to accommodate two post-quantum signatures or cover hybrid key exchange. Authors say the authentication mechanism could carry a future two-PQ composite and can already operate with different key exchanges.

**Stand-out messages.**

- A draft author argues that each IKE security association signs unique data, so another valid signature on previously signed data would not authenticate a new association. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/TfVxvrFMakrOMX7NNYj7FywpaJ8))
- A chair reports agreement to allow for two post-quantum signatures, finds no consensus to add hybrid key exchange, and requests a broader title. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/KdpUcYdl-xXypkLT3S8CKNfRHXU))

**Outcome in the thread.** A chair declared rough consensus to adopt, and the authors reported submitting draft-ietf-ipsecme-pq-hybrid-auth for chair approval.

**For adopters.**

- Does choosing composite authentication also select ML-KEM for key exchange? A draft author explains that ML-KEM appears as an example and that peers can use other exchanges, including multiple key exchanges. (new)

#### [Exploring strong unforgeability for hybrid signatures](https://mailarchive.ietf.org/arch/msg/cfrg/HaPTmTOFZSBSjw1vbhXCeya0tH8)
cfrg · 2026-10-14 to 2026-11-21 · 23 messages · 18 participants

**The opening message.** The CFRG chairs ask whether to explore a hybrid that prevents an attacker without the signing key from producing a second valid signature on an already signed message whenever either component retains that property. They request use cases by October 30 to help scope possible research.

**Main positions.**

- Supporters cite replay detection, systems that identify signed objects by their hashes, and protocol proofs that assume strong unforgeability. They also point to signatures being reused outside their original protocols.
- Others argue that ordinary unforgeability suffices for many protocols and that another construction could delay migration. They favor guidance on existing schemes or changes to protocols that depend on signature uniqueness.

**Stand-out messages.**

- A participant explains that changing a signature can give the same authenticated content a second identifier. They also note that an existing SSH security proof assumes strong unforgeability. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/7iDrOeHnU3AlEiRh9JV7EBxUwdM))
- Another participant explains why nesting signatures can preserve strong unforgeability when the outer signer provides it, while preserving it when only the inner signer does is harder. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/mcsR2EKRZGEw4z-yejsWV4CC280))

**Outcome in the thread.** The thread ends without a chairs’ decision on starting work.

**For adopters.**

- Does a hybrid inherit its strongest component’s protection against altered signatures? Participants say the answer depends on how the signatures are bound together and which component remains secure. (MC25)

#### [Adopting security guidance for ML-KEM and FrodoKEM](https://mailarchive.ietf.org/arch/msg/cfrg/EUq66xOu-YqS-Q2l4FvXm3uSi6k)
cfrg · 2026-10-14 to 2026-11-13 · 22 messages · 19 participants

**The opening message.** The CFRG chairs ask whether to adopt security guidance for post-quantum KEMs in IETF protocols, beginning with ML-KEM and FrodoKEM. They also seek an editor for shared guidance on topics such as randomness, validation, and key reuse, with a separate adoption call once a draft exists.

**Main positions.**

- Participants support both security drafts. Several also seek a freely accessible FrodoKEM specification, arguing that paywalls impede review. The chairs say the request identifies no research need for CFRG to address.
- Some want comparisons of size and speed. Others caution that performance figures depend on hardware and software, while an implementer offers measurements tied to specific builds and link conditions.

**Stand-out messages.**

- The chairs announce adoption of both security drafts and ask the authors to extract the material common to all KEMs. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/87MkF3BiXirh-xcQOU9AHujFsNk))
- An implementer reports TLS handshakes of 36 seconds with FrodoKEM-976 and 3.7 seconds with ML-KEM-768 on the same emulated 9.6 kbit/s link. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/5S3MJe4VvGChkHpC1xr_JbjF2fo))

**Outcome in the thread.** CFRG adopted both security drafts without objection, and the common document still needed an editor.

**For adopters.**

- Which costs determine whether a KEM fits a constrained device? An implementer reports that link speed, buffer capacity, and working memory each affected the comparison. (MC28)

#### [Choosing between composite signatures and dual certificates for TLS](https://mailarchive.ietf.org/arch/msg/tls/U6u0f-9bKS_NccffzQqVoE0rMiM)
tls · 2026-09-28 to 2026-10-23 · 62 messages · 46 participants

**The opening message.** The TLS chairs ask the list to confirm the direction indicated by meeting polls at IETF 126. They ask whether to work on hybrid signatures and whether to pursue composite ML-DSA, dual certificates, or both.

**Main positions.**

- Composite supporters cite customer demand, long-lived device credentials, and fewer changes to TLS libraries. Dual-certificate supporters want to reuse separate credentials and avoid maintaining an additional composite certificate infrastructure.
- Some participants question the need for either approach or whether the proposed composites meet regional requirements. Others say deployments with slow credential replacement have different needs from websites that can rotate keys quickly.

**Stand-out messages.**

- A draft author describes networks where manufacturers provision device identities and trust anchors for years, making rapid replacement an unreliable response to an algorithm weakness. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/0JWQbzxtYQkhyP011s6HI7VW5GU))
- A chair reports consensus to take up only the composite ML-DSA draft as a working group item. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/D_STp4lLJf38XNXZc9hqote3yQo))

**Outcome in the digest.** The chairs selected the composite draft alone, and a final reply left open whether the work would extend beyond registering code points.

**For adopters.**

- Does every TLS deployment need hybrid signatures? Participants give different answers for readily updated web systems and devices whose trust anchors may remain in place for years. (MC26)

#### [Charter complaint about draft-ietf-tls-mldsa and draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/fxYN0_VHAL4m29Q_6z5wsUSM6MY)
tls · 2026-09-19 to 2026-09-26 · 21 messages · 9 participants

**The opening message.** A participant asks the area directors to stop the standalone ML-DSA and ML-KEM drafts and requests a pause in processing while complaints are resolved. The complaint argues that choosing standalone PQ algorithms over hybrids conflicts with the TLS working group’s security goals.

**Main positions.**

- The complainant compares standalone PQ with ECC plus PQ, arguing that ECC can still protect users if new PQ software has flaws.
- Another participant compares the proposals with algorithms already deployed. They argue that standalone ML-DSA improves on existing signatures and serves emerging TLS use cases within the charter.

**Stand-out messages.**

- A participant reports that Postfix can send an initial X25519 key share while advertising X25519MLKEM768, allowing a server to request the hybrid in a retry. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/egNh2M50GLMCVHBezJbT_gHp2qw))
- The RFC Production Center reports that both drafts were placed on Stream Hold pending resolution of the discussion. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/GFO18YOcgjbBzAQ7CkmsUufcpDU))

**Outcome in the digest.** Both drafts were placed on hold after discussion with the IESG, and the TLS chairs locked replies to the thread without reporting a ruling on the complaint.

**For adopters.**

- Does advertising a hybrid guarantee its use? Participants note that the server’s preference and both peers’ ability to complete a retry affect which exchange the connection uses. (MC19)

#### [DTLS 1.3 interoperability, handshake retries, and MLKEM512X25519](https://mailarchive.ietf.org/arch/msg/tls/6ca1XMbTsd1m1qJPPRhD0bhQujs)
tls · 2026-08-31 to 2026-12-08 · 23 messages · 13 participants

**The opening message.** A tester reports that BoringSSL and wolfSSL failed to interoperate with their default DTLS 1.3 settings. Separate TLS 1.3 tests across 11 libraries raised doubts about relying on HelloRetryRequest (HRR) to handle large initial ClientHello messages, prompting interest in MLKEM512X25519.

**Main positions.**

- Implementers report different results across library pairs and configurations. Several trace failures to the handling of a fragmented first ClientHello before the server validates the client’s address.
- Some favor a smaller key share or a retry to keep the first message small. Others point out that a smaller group can still exceed the packet limit and that routinely using a retry adds latency.

**Stand-out messages.**

- A tester reports that, in their follow-up tests, NSS interoperated with BoringSSL and with wolfSSL except when a wolfSSL server rejected a fragmented ClientHello from NSS. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/fcNbn5nqyeFNvgeqW2L4s0yFrFc))
- A Pion maintainer reports sending X25519 first while advertising the hybrid so a server can request it through HRR. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/RjhIGGz3P0a4DmwWVP4gg9uFiTA))
- A prototype tester reports that the retry moves fragmentation to the second ClientHello, where cookie placement matters for address validation. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/VIoLKsfS_6dJogZQcMKxyPUsi6Y))

**Outcome in the thread.** Implementers reported work to combine their tests, and the thread records no agreed protocol change.

**For adopters.**

- Will enabling a hybrid work with existing DTLS defaults? Testers found that peer configuration, message size, and retry handling affected interoperability. (MC29)

#### [IESG last call on standalone ML-KEM key agreement in draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/Y3yr2X6q44gOYI_WeTeHoAhSFnQ)
tls · 2026-07-30 to 2026-08-12 · 21 messages · 12 participants

**The opening message.** The IESG requests final comments by August 13 on publishing draft-ietf-tls-mlkem as an Informational RFC. The draft defines standalone ML-KEM-512, ML-KEM-768, and ML-KEM-1024 groups for TLS 1.3 key agreement.

**Main positions.**

- Opponents argue that moving from a hybrid to standalone ML-KEM gives up protection if ML-KEM or its implementation fails. Some also dispute how the working group characterized consensus.
- Supporters argue that documenting standalone groups gives deployments a choice. They point to the proposed Informational status, the stated preference for hybrids, and each peer’s control over negotiation.

**Stand-out messages.**

- An opponent identifies publication itself as the point of disagreement because some implementers said an RFC would influence whether they shipped standalone ML-KEM. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/FahkzC2JUQ8rW__YJOW0kOC13ME))
- An implementer explains that TLS 1.3 incorporates the handshake transcript into its output secrets, correcting a claim based on how the master secret worked in TLS 1.2. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/LaZwmoGaUxxGQXKvfa58mPg77y0))

**Outcome in the digest.** The thread ends before the comment deadline without a stated IESG decision.

**For adopters.**

- Would publication oblige a site to switch away from hybrid key exchange? Supporters say peers can retain hybrid preferences, while opponents worry that publication will influence implementation and deployment defaults. (MC26)

#### [A second composite signature scheme in draft-miller-sshm-composite-sigs](https://mailarchive.ietf.org/arch/msg/ssh/S7escPYTMcHi05y_w8yhGAH_wrw)
ssh · 2026-07-24 to 2026-07-28 · 24 messages · 9 participants

**The opening message.** The author announces a revised SSH draft adding ML-DSA-87 with P-384 alongside ML-DSA-44 with Ed25519. Citing apparent support for adoption, the author replaces vendor-specific names with proposed IANA names and requests review.

**Main positions.**

- One participant favors P-521 because its stated classical security level more closely matches the target for ML-DSA-87. The author says P-384 addresses reported compliance needs and has wider deployment.
- Some participants emphasize implementation experience and the risk of bugs when choosing a curve. Others want the group to specify which security or performance criterion it is optimizing.
- A participant asks how the revision relates to an earlier composite-signature draft. The author traces the revision to an OpenSSH implementation, and a chair says all relevant drafts will be considered.

**Stand-out messages.**

- A participant asks what technical consideration favors P-384 when P-521 offers a higher classical security level. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/BxsbIF-HIZz-Q2g2IatGaXRbxRo))
- The author says P-384 answers requests from deployments subject to particular standards, while ML-DSA-87 provides their more conservative PQ option. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/dVniDE0I42sOF-48312H70NMLY0))

**Outcome in the thread.** A chair asks participants to defer parameter choices until after the adoption calls, and the thread records no adoption decision.

**For adopters.**

- Does choosing a larger classical curve improve quantum resistance? One participant says either curve would be vulnerable to a capable quantum computer and attributes the pairing’s PQ protection to ML-DSA. (new)

#### [Choosing hybrid signature algorithms for SSH](https://mailarchive.ietf.org/arch/msg/ssh/wsHE_Jnfm7MCy6l9rHyFQnAxy2o)
ssh · 2026-07-23 to 2026-08-02 · 20 messages · 10 participants

**The opening message.** After feedback that one hybrid signature combination may be too few, the draft author asks whether ML-DSA-87 with ECDSA P-384 would cover deployments with compliance requirements. The author invites alternatives that could meet those needs with one additional combination.

**Main positions.**

- Some participants favor keeping ML-DSA-44 with Ed25519 as the sole hybrid until implementers show demand. Others support adding ML-DSA-87 with P-384 for deployments unwilling to use the first pair.
- Some favor SLH-DSA to provide a choice based on a different primitive. Others cite signing time on slower machines and the load on a busy SSH host as reasons to retain a faster option.

**Stand-out messages.**

- A participant reports single-threaded SLH-DSA signing times of 9.1 and 16.6 milliseconds for two variants on a high-end PC and asks how representative those times are for SSH. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/bGw-2DD6RGak2ZStU_f5-lSuiVw))
- An implementer reports benchmarks from an SSH demonstration and considers SLH-DSA acceptable for a user identity, while raising a performance concern for host keys. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/NnXzZ6xULSNQz78b1AjN6qkq-4c))

**Outcome in the thread.** A chair says SLH-DSA and related topics will return at an interim meeting after the initial adoption calls.

**For adopters.**

- Is SLH-DSA too slow for SSH? Participants distinguish occasional user authentication from repeated host signing and question whether desktop timings represent slower devices. (MC28)

#### [A deployment path for post-quantum DNSSEC](https://mailarchive.ietf.org/arch/msg/dnsop/OGWJlCVqcs9GEoAKh5UGVoz8_-4)
dnsop · 2026-07-19 to 2026-09-10 · 36 messages · 25 participants

**The opening message.** A participant asks how DNSSEC could meet a 2031 target for some systems. The proposal would return large ML-DSA-44 signatures to clients that signal support and let resolvers trust TLD keys while waiting for the root to sign.

**Main positions.**

- Some participants favor selective responses to protect clients that struggle with large answers. A negotiation-draft author notes that caches could then lack a signature needed by a downstream validator.
- Some argue that resolvers should already support TCP. Others cite failed fallback, repeated UDP queries and uncertainty about the load on authoritative servers.
- Some suggest smaller signatures such as SQISign. Others question their maturity on the proposed timeline and point to the demands of online signing.

**Stand-out messages.**

- A participant reports that when double-signing pushed some responses over 1,500 bytes, some resolvers repeatedly retried over UDP. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/dnsop/_GayxgYJ3uCI16bBurS931PaInQ))
- A test-bed participant reports failure rates from 10% to 40% across earlier Dilithium2 experiments, with results varying by configuration and query. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/dnsop/LVE-w8dzUT1XzAMQxdNlBAUz3Yg))

**Outcome in the thread.** The initiator reports enabling ML-DSA-44 validation on 1.1.1.1, setting up test zones and launching probes to measure performance and failures.

**For adopters.**

- Will TCP fallback make larger signatures transparent to clients? Participants report failures and caution that measurements can reflect the path from a stub to its resolver as well as the upstream path. (MC29)

#### [Consensus call on publishing draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/tPe7m_vpmDco43588yVW3JWrb8U)
tls · 2026-07-19 to 2026-07-22 · 20 messages · 16 participants

**The opening message.** The chairs report rough consensus to advance standalone ML-KEM for TLS as an Informational working group document. They propose explaining the registry designation and adding guidance about randomness to both the standalone and hybrid documents.

**Main positions.**

- Some participants question how the chairs weighed prior participation and expertise, particularly for first-time contributors. The chairs say they considered public responses and applied judgment without a numerical threshold.
- A supporter wants library support so deployments can select standalone ML-KEM later. An opponent sees no deployment benefit over the existing hybrid and argues that it protects against more failure scenarios.
- Reviewers ask for wording that ties the randomness concern specifically to an insecure generator. One notes that a hybrid peer can also recover the ML-KEM input.

**Stand-out messages.**

- The chairs distinguish standalone ML-KEM’s `Recommended=N` designation from the hybrid’s `Y` and propose explaining what `N` communicates to readers. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/tPe7m_vpmDco43588yVW3JWrb8U))
- A chair reaffirms the consensus judgment and declines to publish a further breakdown of participant counts or weights. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/RLDcZHHbCUZRgmmWbP1j2dDQhAQ))

**Outcome in the thread.** The chairs affirm rough consensus to proceed toward Informational publication and address the issues raised.

**For adopters.**

- Does `Recommended=N` identify a known flaw? The chairs’ proposed explanation says the designation gives no IETF judgment of suitability and can reflect limited applicability. (new)

#### [Last call on generic and concrete hybrid KEMs](https://mailarchive.ietf.org/arch/msg/cfrg/A-bYInAtHtP-h7p-2DIxpttGsGQ)
cfrg · 2026-07-08 to 2026-07-22 · 50 messages · 19 participants

**The opening message.** A two-week research group last call opens on draft-irtf-cfrg-hybrid-kems and draft-irtf-cfrg-concrete-hybrid-kems, both intended as Informational RFCs. Participants are asked to assess publication readiness separately for the generic constructions and the concrete combinations.

**Main positions.**

- Critics question four frameworks when all three concrete combinations use one. Supporters see value in documenting the trade-offs for future KEMs, and one participant reports plans to use all three combinations in MLS.
- Some favor a single combiner relying on IND-CCA2 to reduce implementation mistakes. Others argue that a more efficient combiner is useful when its additional security assumption holds.
- One reviewer questions the need for an IANA registry. A respondent says security requires labels chosen so none ends with another registered label.

**Stand-out messages.**

- A reviewer asks how the draft’s key-generation interface maps to NIST guidance and whether a hybrid should be implemented inside an HSM when component keys stay there. (8 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/ny8pyHWVGHBiH8be0jdAjAwe5Tw))
- A participant reports 57 machine-checked proofs covering four frameworks and two decapsulation-key formats. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/ZMZhu6oMR051aa6vvVQDtKfkD4E))

**Outcome in the digest.** The registry objection was withdrawn, and the thread ends without a publication decision.

**For adopters.**

- Which component guarantees survive combination? Participants say the answer depends on the combiner’s assumptions and the security property the consuming protocol needs. (MC25)

#### [Refreshing large DNS record sets without downloading them again](https://mailarchive.ietf.org/arch/msg/dnsop/_khU1aBW2KzsKANjaVprRpvR74Y)
dnsop · 2026-07-02 to 2026-07-09 · 22 messages · 13 participants

**The opening message.** The author introduces draft-hardaker-dnsop-nothing-new as a way to reduce repeated transfers of large record sets, including those carrying PQ signatures. The author asks whether resolvers can check for changes without opening a TCP connection and downloading the full answer each time.

**Main positions.**

- Some participants propose sending a hash of cached data for the server to check. The author prefers letting the client compare a server-provided value, avoiding a requirement to compute or store hashes for requests.
- Critics say a server can always indicate that data changed, forcing another transfer. The author agrees and expects savings when parties cooperate.
- Some participants favor putting effort into reliable TCP or other stream transports. Others see room to improve transport and reduce ordinary refresh traffic in parallel.

**Stand-out messages.**

- The author distinguishes the cache TTL from signature expiry and explains why an unchanged record might remain usable after a refresh check. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/dnsop/eUWXFBqyf13I7Ro1i958nbfUV1c))
- The author acknowledges that the optimization cannot prevent forced transfers and identifies routine repeat requests as its target. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/dnsop/Pf8nqkPYoDjmt5vStTjDjl6Dv-I))

**Outcome in the thread.** The thread ends with alternative designs and transport suggestions, without a stated decision.

**For adopters.**

- Can operators size for the traffic savings they expect during ordinary cache refreshes? Participants warn that uncooperative servers can still force resolvers to fetch full answers. (new)

#### [Whether SSH should adopt a standalone ML-DSA draft](https://mailarchive.ietf.org/arch/msg/ssh/ys0vs2HtcPNSsJVLyGzN2vnXmQE)
ssh · 2026-07-01 to 2026-07-09 · 24 messages · 13 participants

**The opening message.** A draft author asks the working group to adopt one of two standalone ML-DSA proposals for SSH, saying they differ only in code points. The author argues that the time needed for standardization warrants starting work on authentication now.

**Main positions.**

- Supporters say standalone ML-DSA is straightforward enough to advance while work on composites proceeds. Others favor adopting a hybrid first or pursuing standalone registration separately.
- Some want larger ML-DSA parameter sets in hybrids. An OpenSSH implementer favors gaining deployment experience with one combination before adding more.
- Participants ask which draft identifiers existing software supports and what evidence of interoperability is available.

**Stand-out messages.**

- An implementer says OpenSSH 10.4 is expected to ship one experimental composite signature scheme, disabled by default. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/aD7XvFW8ZE6fichyh76ETyHORCU))
- An AsyncSSH implementer reports successful tests with Termius for both host and client ML-DSA keys using draft-sfluhrer-ssh-mldsa. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/YolIzYcdr_AukCtO-1U76d9uGm4))

**Outcome in the thread.** Participants report adding SSH interoperability testing to the hackathon, and no adoption decision is stated.

**For adopters.**

- Will two SSH implementations that support ML-DSA recognize each other’s keys? One implementer reports using a special build with compatible algorithm-name aliases for an interoperability test. (new)

#### [Dual certificates for post-quantum and traditional TLS authentication](https://mailarchive.ietf.org/arch/msg/tls/ewDnZGGZeXYaXcXES-YWTk4Q8j8)
tls · 2026-06-25 to 2026-07-15 · 35 messages · 15 participants

**The opening message.** An author announces a revision of draft-yusef-tls-pqt-dual-certs that negotiates dual authentication through the existing `signature_algorithms` extension. New code points specify how the existing Certificate and CertificateVerify messages carry two chains and two signatures.

**Main positions.**

- The authors say enterprises controlling both endpoints could maintain traditional and PQ certificate infrastructures and later retire the traditional chain. They argue that composites introduce a third infrastructure during migration.
- Composite supporters say one signature algorithm fits existing TLS and certificate interfaces more easily. An operator replies that introducing another line of certificates can require manual work even with automated issuance.
- Reviewers ask exactly which handshake bytes each signature covers. An author reports revising the design so both use a single transcript.

**Stand-out messages.**

- A reviewer asks whether avoiding separate composite certificates justifies the extra TLS complexity given automated issuance and shorter certificate lifetimes. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/O8tAvZBfLXXwYlTWjJEGJwnpo1I))
- A private-PKI implementer reports adding composite signatures without changing certificate, revocation or other signed PKI structures once the cryptographic library supported the algorithm. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/Mtqx61J4TggVtGkk-QBaSzxOy9Q))

**Outcome in the thread.** An author reports the single-transcript change and defers stricter encoding rules, with no working group choice between dual and composite certificates.

**For adopters.**

- What remains after issuing a new leaf certificate? Participants identify trust-root distribution, CA certificates and server selection of the right chain for each client. (MC36)

#### [Renewed working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/ol2otAvtdDrdz_xY0_eKcuY1om0)
tls · 2026-06-24 to 2026-07-18 · 603 messages · 193 participants

**The opening message.** The chairs open a new last call on publishing standalone ML-KEM key establishment for TLS 1.3. They cite revised hybrid guidance, a prohibition on key-share reuse across connections, updated formal analysis and requests from other standards bodies for a stable reference.

**Main positions.**

- Supporters say implementers and standards bodies need a stable specification. They point to the hybrid’s `Recommended=Y` and standalone groups’ `Recommended=N` as evidence of the deployment preference.
- Opponents argue that RFC publication itself could signal endorsement and encourage deployments to give up protection against failure of ML-KEM.
- Participants debate what a peer can learn from the random input used in encapsulation. Some raise concerns about defective generators, while others emphasize the specification’s assumption of an adequate generator.

**Stand-out messages.**

- The chairs ask whether to publish and name O-RAN, IEEE 802.11 and 3GPP as requesting a reference they can cite. (53 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/ol2otAvtdDrdz_xY0_eKcuY1om0))
- A participant explains that the TLS client recovers the server’s encapsulation input and distinguishes the consequences of different generator failures. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/qnudL_jKVprROO2flnoOpslJFJg))

**Outcome in the digest.** The thread ends with discussion of randomness and no stated judgment on the last call.

**For adopters.**

- Would publishing standalone ML-KEM make it the preferred TLS group? Supporters distinguish a stable reference from deployment guidance, while opponents worry that readers will miss the registry distinction. (new)

#### [How CFRG should document security considerations for individual KEMs](https://mailarchive.ietf.org/arch/msg/cfrg/5IygquS2iZfFlidIKLRuUibdIQI)
cfrg · 2026-06-23 to 2026-07-12 · 25 messages · 11 participants

**The opening message.** The chairs open a two-week comment period on the submitted per-KEM security drafts and an NTRU-family checklist. They ask participants to identify overlap and suitable starting documents for a single adoption call on the topic.

**Main positions.**

- Some participants favor one integration guide with common guarantees that protocol designers can rely on when substituting KEMs. Others say a single guide could obscure differences in security assumptions, failure behavior and application needs.
- A proposed compromise pairs a common checklist with analysis specific to each KEM. Some participants also want algorithm specifications or explicit suitability judgments, while the chairs describe the current effort as guidance for secure integration.

**Stand-out messages.**

- A chair asks for more input after the comment period draws little discussion and announces plans to discuss the topic at the next meeting. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/9vx9ez4GV_agoKjURHeAlXeD0jU))
- A participant proposes covering validation, failure handling, key reuse and fallback in a shared checklist, with separate treatment of each KEM’s assumptions and implementation pitfalls. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/MFpUXj2vT3Og1rF0RJvdRbu6K48))

**Outcome in the thread.** The chairs plan an open meeting discussion, and the thread records no adoption call or choice of documents.

**For adopters.**

- Can one KEM safely replace another behind the same interface? Participants say the protocol must be able to rely on the replacement’s security guarantees, including how it handles invalid inputs. (MC30)

#### [Formal analysis of standalone and hybrid ML-KEM in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/yDET33KZbtU85IqrZ0kuZG4nUMw)
tls · 2026-06-04 to 2026-06-16 · 112 messages · 30 participants

**The opening message.** A paper author presents a symbolic analysis of TLS 1.3 that models the distinct roles of the two parties in ML-KEM. The author reports that standalone exchange depends on ML-KEM remaining secure, while the modeled hybrid withstands failure of either one of its components.

**Main positions.**

- Some participants want the TLS draft to cite the analysis and explain the preference for hybrids. Others say the registry already signals that preference and question whether the paper supports broader deployment advice.
- Reviewers distinguish a modeled component failure from a software defect affecting both components. One also notes that if a quantum attacker can already break the classical component, the hybrid still depends on ML-KEM.

**Stand-out messages.**

- The author reports that, without a secret pre-shared key, losing the sole key-exchange secret can compromise handshake authentication as well as confidentiality. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/yDET33KZbtU85IqrZ0kuZG4nUMw))
- A reviewer identifies key-share reuse as a threat to forward secrecy and explains how the hybrid result changes when the attacker is assumed capable of breaking ECDHE. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/BKQde4SaG9Jx0QcwvE5Yz30xbHw))

**Outcome in the digest.** Participants propose draft edits and review of the models, with no stated decision on the final text.

**For adopters.**

- Does a hybrid always provide two layers of protection against a quantum attacker? A reviewer says its extra protection depends on which components the attacker can already defeat. (MC25)

#### [Complaint about the consensus call on draft-ietf-tls-mldsa](https://mailarchive.ietf.org/arch/msg/tls/qKMc0U0gebMvJPEJL14XetrvAi4)
tls · 2026-05-19 to 2026-06-01 · 32 messages · 18 participants

**The opening message.** The opening post criticizes the solicitation of participants through social media in the dispute over advancing standalone ML-DSA for TLS. It argues that a consensus judgment need not include everyone recruited that way. The formal complaint appears in the following message.

**Main positions.**

- The complainant argues that objections remained unresolved when the chairs declared consensus and challenges proceeding to last call. Others dispute that this warrants reversal, and one earlier objector says a subsequent technical response addressed their concern.
- Some participants distinguish future impersonation from retrospective decryption of recorded sessions. Hybrid proponents argue that a traditional signature could protect live authentication if a PQ implementation fails, and that replacing long-lived credentials takes time.

**Stand-out messages.**

- The complainant asks the security area directors to reverse the declaration and withdraw the draft’s referral, and separately challenges the IESG last call while that dispute is unresolved. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/YuPYdAeSRJkSkfPZsVxGtbLwAb4))
- An area director declines to process the complaint with its derivative-works notice attached and invites resubmission. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/nKi4gVhhCxDujYF6ZG6cdPAofzM))

**Outcome in the digest.** The IESG accepted the appeal addressed to it for processing and announced that it had posted a response, whose disposition is not stated in the digest.

**For adopters.**

- Do signatures have the same migration deadline as encrypted traffic? Participants distinguish the lifetime of a completed connection from the lifetime of credentials that peers may still accept. (MC12)

#### [IETF last call on ML-DSA authentication in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/QlJ78fealFo4Ffrb0X7XiXdre8M)
tls · 2026-05-18 to 2026-06-13 · 49 messages · 26 participants

**The opening message.** The IESG requested final comments on publishing draft-ietf-tls-mldsa as an Informational RFC. The draft specifies how TLS 1.3 uses ML-DSA for authentication.

**Main positions.**

- Some participants wanted guidance on when to deploy standalone signatures. Some favored a hybrid to guard against weaknesses in ML-DSA, while another favored limiting post-quantum authentication to experiments for now.
- Supporters of publication said a preference for hybrids still left a need to document standalone ML-DSA. An implementer argued that waiting for a deployable hybrid could delay protection for devices that retain their keys for years.
- Participants disagreed over whether references to FIPS 204 gave TLS implementers enough guidance on signing and testing.

**Stand-out messages.**

- A reviewer asked whether TLS 1.3’s existing need for randomness justified explicitly requiring hedged signing. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/TmE2ysEem4llkNH5wupCzW09NxM))
- An implementer reported finding two hybrid signature products whose implementations reduced protection to that of the weaker component. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/F1Mj5qBCfi4GnCSGcr6mF6CKEuQ))

**Outcome in the digest.** Participants reported that the chairs had declared working group consensus, but the digest records no IESG decision.

**For adopters.**

- How long must a signing key remain trustworthy? One participant distinguished cloud services that can rotate keys weekly from devices that may retain a provisioned key for 15 years. (MC12)

#### [Formal proofs for standalone ML-KEM in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/oFStmGOn6zQkiz6uNSLme5YNPl0)
tls · 2026-05-15 to 2026-06-02 · 31 messages · 14 participants

**The opening message.** A draft author moved the ML-KEM analysis into a separate draft and requested review of a new section. The author argued that existing ProVerif proofs of TLS 1.3 rely on a property that ML-KEM does not share, warranting FATT review.

**Main positions.**

- The author sought an automated symbolic proof that could be updated as TLS evolves. Several respondents said the existing model assumed commutativity and that this limitation also applied to hybrid key exchange.
- Participants cited computational proofs for standalone KEMs in TLS. The author and a contributor to earlier TLS models agreed that these addressed a different question from automated symbolic verification.

**Stand-out messages.**

- A participant asked whether losing an existing proof exposed a problem with the proposal and whether a revised proof could settle the issue. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/DHiCocmiLb8gu6vkLsekTeA_wf8))
- A contributor to earlier TLS models distinguished two pen-and-paper analyses of standalone KEMs from a mechanized analysis of a hybrid. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/zLaqtQMexGFvTko7s6EpLK48Syg))

**Outcome in the digest.** A contributor reported updating a ProVerif model to RFC 8446, with the requested standalone ML-KEM proof still open.

**For adopters.**

- What does a failed proof establish? Participants distinguished a model’s inability to represent a key exchange from evidence that the exchange itself is insecure. (new)

#### [Recommended status for X25519MLKEM768 in draft-ietf-tls-ecdhe-mlkem](https://mailarchive.ietf.org/arch/msg/tls/mrOkZZ9tWur1dqUdhPNSjTbxNec)
tls · 2026-05-11 to 2026-05-26 · 35 messages · 31 participants

**The opening message.** The TLS chairs opened a working group last call on changing the IANA Recommended field for X25519MLKEM768 from N to Y. They proposed making the change in draft-ietf-tls-ecdhe-mlkem and asked for responses by May 25.

**Main positions.**

- Participants broadly supported the change. One conditioned support on preserving the draft’s place in the publication queue and avoiding substantial delay.
- Several participants asked which approval procedure applied. A chair said the draft was already on the standards track and that the chairs would consult the area director about another IETF last call.

**Stand-out messages.**

- A chair reported strong working group consensus, requested a revised draft, and referred the next step to the area director. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/aMSUCAkupMVhP4UBVyXkA4MX7I8))
- The area director reported submitting the draft for IETF last call and confirmed that the RFC Editor was holding its place in the queue. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/524KEs3edBhoSohTBcfoUH17NGo))

**Outcome in the thread.** The working group agreed to recommend X25519MLKEM768, and the area director initiated IETF last call.

**For adopters.**

- Which group did the proposed recommendation cover? The chairs identified the specific combination of X25519 and ML-KEM-768 under the existing code point 4588. (new)

#### [Challenge to the consensus call on draft-ietf-tls-mldsa](https://mailarchive.ietf.org/arch/msg/tls/6vMx7qvfwDlnFMPRRIHRvxm2omk)
tls · 2026-05-04 to 2026-05-06 · 21 messages · 10 participants

**The opening message.** A participant asked for the consensus declaration on publishing draft-ietf-tls-mldsa to be withdrawn. The participant argued that a complaint held in moderation for several days and an edit still under discussion made it difficult to see how the chairs had addressed objections.

**Main positions.**

- Some participants sought a public account of how objections were considered. Others attributed the moderation to a notice restricting derivative works and said chairs could also receive feedback off-list.
- One objector argued that the rationale for hybrid signatures in another draft weighed against standalone ML-DSA. Respondents said that rationale had limited scope and that the group could consider an objection and still proceed.

**Stand-out messages.**

- A participant explained why chairs assess consensus, pointing to feedback that list readers may never see. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/eDP68lBbXix8avPLETqXyYXfZ0Y))
- A respondent cited RFC 9881 as an example of standalone ML-DSA in certificates and questioned whether another draft’s informative text ruled it out elsewhere. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/Y9AyAgaDG8bQSSTzwweUMza9w7E))

**Outcome in the thread.** One technical objector returned to a neutral position after receiving feedback, and the thread records no reversal of the consensus call.

**For adopters.**

- Does a rationale for hybrid signatures in one specification require hybrids in other uses? Participants disputed that reading and pointed to the scope of each document. (MC26)

#### [Which post-quantum signatures should SSH specify?](https://mailarchive.ietf.org/arch/msg/ssh/znsliDNdDlHLnGdSpaM-zY7hp1U)
ssh · 2026-04-28 to 2026-06-15 · 44 messages · 19 participants

**The opening message.** A chair asked which post-quantum signatures participants wanted SSH to specify before considering individual drafts. The question focused on which options implementers and users would actually deploy.

**Main positions.**

- Some favored standalone ML-DSA because libraries and implementations already supported it. Others favored pairing it with an established signature to limit damage if the post-quantum algorithm or its implementation failed.
- Some wanted several choices for fallback. Others wanted a short list that SSH implementations could support in common.
- Participants weighed the benefit of explicit signing contexts for host and user authentication against changes to signing libraries and the SSH agent protocol.

**Stand-out messages.**

- A participant explained that storing only an expanded ML-DSA private key could prevent an operator from preserving a host’s identity when switching to software that expects a seed. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/opa4gn8qgQI-kxsMA1oQeDgGT50))
- A participant compared an empty context, a single SSH context, and role-specific contexts that could let a separate signer restrict what it signs. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/_09AwI0CZ3cIRJtC1A8VL3E-mNE))

**Outcome in the digest.** A chair proposed further discussion of standalone ML-DSA, ML-DSA with EdDSA or ECDSA, and SLH-DSA, without declaring a selection.

**For adopters.**

- Can a server keep its host key through a software change? Participants said portability can depend on whether the original implementation retained the seed. (new)

#### [Standalone ML-DSA for SSH host and user authentication](https://mailarchive.ietf.org/arch/msg/ssh/9s0wLfUE_vMlYuTmkXhHRXS1hJQ)
ssh · 2026-04-27 to 2026-05-03 · 44 messages · 14 participants

**The opening message.** A participant requested adoption of drafts for standalone ML-DSA host and user keys. The sender said some SSH projects were waiting for an RFC and that customers needed time to test and deploy the change.

**Main positions.**

- Some favored standalone ML-DSA because choosing a composite could delay deployment and complicate key handling. Hybrid proponents drew a different conclusion from the compressed timetable, arguing that less time for scrutiny increased the value of retaining a traditional signature.
- Some participants emphasized the short lifetime of a login signature and the ability to revoke trust. Others pointed to long-lived host keys, CA signatures, and keys used to authenticate software updates.

**Stand-out messages.**

- An implementer reported testing ML-DSA-65 with Ed25519 in OpenSSH and asked whether distinct signing contexts would help distinguish user logins from host authentication. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/8SQUrpXrNZg558ZldWIrS4EmR7M))
- Another implementer reported standalone support for ML-DSA-44, -65, and -87, with both plain and certificate-based key types. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/imVdsonawtFQihz032hY86FLLzw))

**Outcome in the thread.** A chair said the group should first discuss which schemes it wanted to deploy and would open a separate thread before calling for adoption.

**For adopters.**

- Can SSH authentication migration wait because a login is brief? Participants distinguished the lifetime of a login signature from the years a host key or software-update key may remain trusted. (MC12)

#### [Composite ML-DSA signatures in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/4ZoDO9RwIjNTyPB9AEArMxFWCe0)
tls · 2026-04-15 to 2026-06-04 · 67 messages · 26 participants

**The opening message.** A draft author proposed registering only those composite ML-DSA combinations compatible with traditional signatures already recommended for TLS 1.3. The author argued that peers also need TLS-specific rules, including agreement on the signing context, to verify one another’s signatures.

**Main positions.**

- Opponents said composite keys would complicate libraries, hardware interfaces, and configuration. Supporters said a crypto library could expose one key object and handle both components internally.
- Some implementers questioned how many combinations stacks would support in common. Others wanted a limited set for client authentication or for certificates embedded in devices that rarely receive updates.

**Stand-out messages.**

- A participant reported that the Windows PKI stack hides the component keys, allowing TLS and other applications to handle a composite certificate through their existing interface. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/pAX8qOuVqt8ORR5iiTW3s207Y4Y))
- A composite specification author explained the choice of one identifier and one private-key encoding per combination, and identified long-lived CA certificates as a use case. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/KIS6O3ZOIVL6KjnhdbRiBhIODlE))

**Outcome in the digest.** Participants were reminded that no working group adoption call for composite ML-DSA was underway.

**For adopters.**

- Can one signing interface still serve a composite key if its components reside on different hardware devices? Implementers identified coordinating two devices as a separate integration problem. (new)

#### [KEM security requirements for single-packet VPN handshakes](https://mailarchive.ietf.org/arch/msg/pqc/FMQ1Ahw39x_7pHiSTclCZRcq-uU)
pqc · 2026-04-13 to 2026-04-18 · 20 messages · 7 participants

**The opening message.** A participant asked whether protocols such as WireGuard should have KEMs designed for ephemeral keys and a single UDP packet. The sender proposed accepting occasional decryption failures like packet losses and asked how that trade-off compared with a second handshake round.

**Main positions.**

- Some saw room for smaller exchanges when a protocol needs only IND-CPA security. Others warned that an implementation might later reuse an ephemeral key and suggested investigating compact KEMs that retain CCA security.
- Participants considered splitting a handshake across packets. Some favored sending redundant data to tolerate loss, while others favored retransmission on networks where loss is rare.

**Stand-out messages.**

- A respondent said the size savings for many KEMs considered by NIST were small and warned that later key reuse could invalidate the original security rationale. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/345FweBsZPbo-toj13F8YlKcP24))
- The proposer calculated that one DAWN configuration filled a 1,232-byte initial packet exactly, but required a smaller parameter set for the accompanying ciphertext. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/snr-4hrfq1E2nVBhhjy4JJCJFxM))

**Outcome in the thread.** The discussion ended with a suggestion to retransmit the whole group of packets on timeout, without agreement on a KEM or handshake design.

**For adopters.**

- Does exceeding one packet necessarily add a round trip? Participants described sending several packets before waiting for a response and explained how loss could then add delay. (new)

#### [Security guidance for standalone ML-KEM in TLS](https://mailarchive.ietf.org/arch/msg/tls/GrPnA8uU9Y-QeeI1NjbPJ6wk93k)
tls · 2026-04-10 to 2026-04-16 · 68 messages · 16 participants

**The opening message.** A participant proposed adding deployment advice to the security considerations in draft-ietf-tls-mlkem. The proposed text favored considering a hybrid where size and computation costs were acceptable, citing the longer history of analysis of traditional algorithms.

**Main positions.**

- Some participants wanted a clear preference for hybrids because the traditional component could preserve confidentiality if a weakness emerged in ML-KEM.
- Others, including some who preferred hybrids, opposed an unconditional security claim. They argued that extra code could expose an endpoint to failures affecting both components and that deployment costs extended beyond bytes on the wire.

**Stand-out messages.**

- A participant distinguished the probability of both algorithms being broken from the risk that a flaw in either implementation could compromise the endpoint, and favored expressing a preference in the registry. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/QGXbTWZu1GV9BkyAXJ-0mvvy6xc))
- A participant shared draft text describing the assumptions behind standalone ML-KEM and why hybrid proponents considered retaining a traditional algorithm conservative. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/VIu437S0K4japbnMcDgaLf-BdD0))

**Outcome in the thread.** A participant reported updating the draft text, while discussion continued without a stated consensus on recommending hybrids in that section.

**For adopters.**

- Is a deployed hybrid always as secure as its stronger component? Participants distinguished a failure confined to one algorithm from an implementation flaw that exposes both secrets. (MC25)

#### [Working group last call on draft-ietf-tls-mldsa](https://mailarchive.ietf.org/arch/msg/tls/0aXUb2aovzclOBLvrHt64pn_KQg)
tls · 2026-04-09 to 2026-05-13 · 270 messages · 61 participants

**The opening message.** The TLS chairs asked whether draft-ietf-tls-mldsa, covering ML-DSA in TLS 1.3, was ready for publication. They requested reasons for objections and set April 23 as the end of the working group last call.

**Main positions.**

- Supporters found the specification clear enough to implement and publish. Some argued that a document defining one signature scheme could leave comparisons with hybrids to separate guidance.
- Objectors asked for deployment guidance, stronger security considerations, or further review. One favored experiments pending guidance, while another wanted the draft to prohibit deterministic signing explicitly.

**Stand-out messages.**

- An objector requested cryptographic review and argued that a reference to FIPS left implementers uncertain about deterministic signing where side channels or faults were a concern. (6 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/eCUMQ0iS9wJKPSYD7jMsd0rSFEY))
- An implementer reported that the Go standard library implementation interoperated with Chrome Canary. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/wUqaHcg1Pbgob8OFROx5VMLpZjc))
- Another implementer reported that Windows TLS and Chrome Canary worked with ML-DSA server certificates, while Chrome client-certificate signing failed. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/TTITuXm8QcKphWHSxCHlqL59LiY))

**Outcome in the digest.** A participant questioned the chairs’ consensus conclusion on publication and asked how they had weighed the objections.

**For adopters.**

- Does successful server authentication establish that client authentication works too? The Windows test report and follow-up identified missing integration for client keys held by the operating system. (MC19)

#### [IEEE 802.11 liaison on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/qwTWOxQUxo8mbQdm7Ek5n8OnUCo)
tls · 2026-04-02 to 2026-04-09 · 103 messages · 23 participants

**The opening message.** The notice announced a liaison from IEEE 802.11 concerning draft-ietf-tls-mlkem. It requested action from the TLS working group and a reply by July 1.

**Main positions.**

- Some participants said IEEE needed a stable document it could cite and that implementers needed TLS-specific details beyond a registry number. Others suggested that IEEE could specify its own requirements using the registered groups.
- Some saw publication as a way to support interoperability. Others worried that readers would take a TLS working group RFC as an endorsement of standalone ML-KEM even if the registry marked it N.
- Participants also differed on whether guidance about hybrid and standalone algorithms belonged in this draft or in guidance covering several protocols.

**Stand-out messages.**

- A participant who described the coordination between the two bodies said IEEE publications could reference documents but had no way to cite individual IANA code points. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/XLVkJyGFbE1zG2JlEbC3wfLAPoU))
- A participant asked what technical analysis supported IEEE’s preference and argued for documenting the risks of standalone use. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/mvOQ565CWrFL_MWp78-4Zj0PJ7w))

**Outcome in the digest.** Participants proposed replies, but the digest records no agreed liaison response or publication decision.

**For adopters.**

- What does a registered TLS group tell a purchaser? Participants distinguished having an identifier and an interoperable specification from having a working group recommendation to deploy it. (new)

#### [Adopting FN-DSA drafts for CMS and certificates](https://mailarchive.ietf.org/arch/msg/spasm/Ym4pYIQct6uIUDEd32sbBLIqxkQ)
spasm · 2026-04-01 to 2026-05-12 · 22 messages · 14 participants

**The opening message.** A participant proposed that LAMPS adopt two drafts covering FN-DSA in CMS and certificates. The proposal was to take them on now and advance them once FIPS 206 was published and the OIDs assigned.

**Main positions.**

- Participants supported starting early so the group could review operational choices alongside the developing NIST specification. One worried that adopters might already have completed their transitions by the time FN-DSA became available.
- Some questioned the two-document structure because both drafts use the same identifiers and related ASN.1 definitions. They suggested combining the documents or putting the common definitions in a third document.

**Stand-out messages.**

- A reviewer traced the CMS draft’s dependency on definitions in the certificate draft and proposed one shared module. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/UfESD4KJBMXPo36NliImlOmXl6s))
- After a draft author asked about submitting working group versions, a participant clarified that the earlier expressions of support were informal and initiated a formal adoption call. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/TTRrmT5BoLih-6XcLkkxNbQFzWs))

**Outcome in the thread.** Both documents were declared adopted, and a draft author outlined plans to submit working group versions.

**For adopters.**

- Does working group adoption settle identifiers and key formats? Participants treated adoption as the start of work and identified OID assignment, prehashing, and private-key format as matters still to follow. (new)

#### [Status of the TLS last call on standalone ML-KEM](https://mailarchive.ietf.org/arch/msg/tls/noKJGzvKmeCygpXU6plOUOV5tfI)
tls · 2026-03-22 to 2026-03-28 · 22 messages · 13 participants

**The opening message.** The chairs identify three issues for the author of draft-ietf-tls-mlkem to address after last call. They ask for revisions on key reuse, the preference for hybrids, and whether to explain why deployments might choose standalone ML-KEM.

**Main positions.**

- Some participants ask whether the last call succeeded and whether another full review is needed. The chairs propose asking specifically whether the revisions resolve earlier objections.
- Some participants want a clearer threat model and further cryptographic review. Others cite the NIST review and distinguish scrutiny of an algorithm from experience with its implementation.
- Some want stronger justification for standalone use. Others argue that a stable specification can explain how to interoperate without advocating deployment.

**Stand-out messages.**

- A participant reports negotiating ML-KEM-1024 with a Gmail mail server after explicitly configuring the OpenSSL client to offer it. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/gufUQUsB7jpTAlJaIctDXjdDIN8))
- A chair asks those who proposed changes to say whether the revised text addresses them. Other participants’ earlier positions would stand unless they reconsidered. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/XMe96RVPWaKL-ypVoI8NM3Q5jXs))

**Outcome in the thread.** The chairs report no rough consensus and plan a targeted call after revision.

**For adopters.**

- Would two peers negotiate standalone ML-KEM by default? The mail-server test depended on what the client offered. (MC19)

#### [How draft-ietf-tls-mlkem should explain hybrid and standalone key establishment](https://mailarchive.ietf.org/arch/msg/tls/pwOCTRxh7-EMZSqeelSgkfHCPDs)
tls · 2026-02-27 to 2026-03-04 · 24 messages · 15 participants

**The opening message.** A participant proposes security considerations for standalone ML-KEM in TLS 1.3. The wording identifies its cryptographic assumptions and explains why hybrid proponents favor retaining protection from a traditional algorithm.

**Main positions.**

- Some participants want the draft to state the threat model, explain the risks of standalone use, and reconcile its advice with the TLS hybrid draft.
- One participant suggests that registry recommendations already convey the preference. Others say a recommendation for one particular hybrid cannot tell operators how to judge hybrids generally.
- Some support documenting standalone use while avoiding claims about when operators should choose it. Others want explicit exceptions for deployments with particular requirements.

**Stand-out messages.**

- A participant asks what an operator should conclude from two contemporaneous TLS documents if one favors hybrids and the other gives no reason for departing from that advice. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/RGrVWf-E3Yabia_uryRcDCslaYs))
- A participant proposes preferring hybrids while allowing exceptions for a prescribed security profile, unacceptable cost on constrained systems, or a quantum computer that defeats traditional cryptography. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/OJ5ggAz489lxJt00QAPeo5WRgrg))

**Outcome in the thread.** Participants suggest several formulations without settling on wording.

**For adopters.**

- Does a recommendation for one hybrid apply to every hybrid deployment? Participants distinguish the specific combination, the threat it addresses, and the requirements an operator faces. (MC26)

#### [Post-quantum key management for constrained networks beyond the web](https://mailarchive.ietf.org/arch/msg/secdispatch/A70fzu-dx1i9sHeDaaUvtLHk7pM)
secdispatch · 2026-02-23 to 2026-03-08 · 31 messages · 13 participants

**The opening message.** The proposer requests meeting time to discuss Layer 3 and Layer 4 key management where bandwidth or computing power is limited, or a sensor has fewer resources than its peer. Four drafts offer starting points for TLS and QUIC, and the proposer seeks collaborators.

**Main positions.**

- Reviewers ask which requirements existing work on TLS ExtendedKeyUpdate and EDHOC leaves unmet. The proposer says the presentation will focus on requirements and the drafts illustrate possible approaches.
- Some question the cost of MLS signatures and group machinery for two devices. Others see value in allowing a stronger peer to do more of the work and in supporting multicast or mesh networks.

**Stand-out messages.**

- The proposer explains that the drafts demonstrate both interest in doing the work and the availability of more than one design. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/RxavypWBjfNCW_SeF-uHOWJgQS4))
- A participant reports that EDHOC with ML-KEM-512 uses larger messages than EDHOC with ECC, but smaller ones than the TLS 1.3 configurations compared. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/8ug0Ne7agdVGAc03GMN4Vkaeb4I))

**Outcome in the thread.** A participant volunteers to help develop a two-party MLS profile, with no decision recorded on forming a working group.

**For adopters.**

- Will a PQ exchange fit a constrained link? Participants compare whole handshake sizes and ask whether a long-lived connection can refresh its key incrementally. (MC28)

#### [Security analysis and key reuse in draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/i2A1x7ujSBbFeG5vLeyg1dn45UQ)
tls · 2026-02-12 to 2026-03-10 · 50 messages · 15 participants

**The opening message.** A reviewer objects to publication while reserving judgment on the mechanism. The reviewer asks who needs standalone ML-KEM, which policies require it, and what evidence supports claims about size, computation, and simplicity.

**Main positions.**

- Some participants request formal review of how substituting a KEM and allowing client key-share reuse affect existing TLS proofs. Others cite prior KEM analysis and say protocol analysis cannot settle confidence in ML-KEM itself.
- Some read the draft as encouraging static client keys. Others say TLS already discourages key-share reuse and the draft must account for implementations that reuse them.
- Supporters want a stable reference for existing implementations. Critics question what publication adds to the registered code points.

**Stand-out messages.**

- A researcher identifies steps in a KEMTLS proof that they say also cover substituting a KEM for ECDH in TLS 1.3. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/rwEGgnw5aqY6i6UndoY7C_d859Y))
- A participant revises an earlier assessment of repeated encapsulation randomness, explaining that two recipients could each learn the other’s shared secret. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/UxmGa1BQrF5kWPYCzEBS0JeDr40))

**Outcome in the digest.** The discussion ends on assumptions about randomness, without a publication decision.

**For adopters.**

- Which value needs to be fresh? Participants distinguish reusing a client key share from repeating the server’s randomness during encapsulation, which the draft author says the revised text forbids. (new)

#### [Second working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/-Te4ZxhhFiQ9CwPaLnAta63mCn0)
tls · 2026-02-12 to 2026-03-02 · 201 messages · 53 participants

**The opening message.** The chairs start a second last call, ending February 27, on the revised standalone ML-KEM draft. They ask those who requested more deployment context whether the new text addresses their concerns and whether they support publication.

**Main positions.**

- Supporters cite existing implementations and communities that want an optional standalone group. Critics say the stated use cases do too little to justify giving up protection if ML-KEM fails.
- Some reviewers seek clearer rules for ephemeral and reused keys. Others support publication while expressing a preference for clarification.
- An area director focuses the call on the changed text about preferring hybrids. Several participants read the earlier chairs’ announcement as reopening the publication question as a whole.

**Stand-out messages.**

- An area director describes the first call as conditional on adding a general preference for hybrids and asks reviewers to assess that change. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/x7KDwtto0yAEeJVqCG5w7hz7R1Y))
- A reviewer calculates that switching one example ClientHello from hybrid to standalone ML-KEM-768 saves 23 bytes and questions whether that solves the stated middlebox problem. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/F4de-UHY7XqQQSAqvR-X_4SG7BA))

**Outcome in the digest.** The digest records no chairs’ determination on the second last call.

**For adopters.**

- Who must meet a government requirement for standalone ML-KEM? Participants distinguish rules for particular government purchases from obligations applying to private-sector deployments generally. (MC38)

#### [Preventing a return to classical certificates during TLS migration](https://mailarchive.ietf.org/arch/msg/tls/9y_zwRhBj9814dZ3_hAdRwqMDBc)
tls · 2026-02-01 to 2026-03-03 · 38 messages · 11 participants

**The opening message.** A draft author requests feedback before a proposed IETF 125 presentation. The draft aims to prevent an attacker from steering a returning client back to classical certificates while servers are migrating to PQC or composite certificates.

**Main positions.**

- Some participants suggest caching trust-anchor information or using DNS or an HTTP header. The author argues that observing a server’s current capabilities gives the client too little assurance about what the server will support on its next visit.
- Supporters of remembering a server’s commitment say it lets clients continue reaching classical-only servers elsewhere. Reviewers ask how clients recover if a configuration change makes a legitimate server appear to have rolled back.

**Stand-out messages.**

- The author clarifies that the proposal assumes an earlier genuine connection. A client facing an impersonator from its first visit would lack the commitment needed to detect a rollback. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/NT1fdZjkYz7AZsQ5oGpSYuGuP-I))
- A browser participant argues that an attacker could still present a classical certificate if the client continued to trust a classical CA for that site. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/v6dnr9_2UVfZLfhHVegO6eZYkNg))

**Outcome in the digest.** The thread ends without agreement on a continuity mechanism.

**For adopters.**

- Does installing a PQ server certificate complete the change? Participants say protection also depends on which certification paths a returning client will accept. (MC36)

#### [Call to adopt FrodoKEM for IKEv2 key exchange](https://mailarchive.ietf.org/arch/msg/ipsec/_PForl7_tA1syRhWpLDDzdVWSUY)
ipsec · 2026-01-12 to 2026-02-08 · 36 messages · 18 participants

**The opening message.** The ipsecme working group opens an adoption call ending February 9. The draft specifies FrodoKEM as an additional IKEv2 key exchange to help protect recorded traffic against later decryption.

**Main positions.**

- Supporters cite algorithm diversity, including the option to use an unstructured-lattice KEM alongside work on ML-KEM.
- Some reviewers favor registering FrodoKEM without prescribing its companion algorithm or its place in every exchange. A draft author says the main case pairs it with traditional ECDHE and agrees that the text should allow other uses.
- Participants question whether a separate draft is necessary. One reviewer sees value in documenting which FrodoKEM variants the group intends to use.

**Stand-out messages.**

- A reviewer explains that the title could suggest a traditional component even when the initial exchange uses ML-KEM and the additional exchange uses FrodoKEM. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/WAw6Vx-MQ9ugNsYdWsySw6-mXDM))
- An implementer reports FrodoKEM support on a strongSwan development branch and requests early allocation of key-exchange identifiers. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/KfamKIvdBfduoI_ahlq3J71Vo8I))

**Outcome in the digest.** Participants express support for adoption, but the thread ends before the deadline without a chairs’ decision.

**For adopters.**

- Must IKEv2 run a traditional exchange first? Reviewers say the framework permits other choices and discuss whether a standalone FrodoKEM exchange would fit the transport. (MC26)

### 2025 (42 threads)

#### [Near-term PQC deployment guidance across IETF protocols](https://mailarchive.ietf.org/arch/msg/saag/QPVwvSTfRNmBUs4hymy51dnsyXo)
saag · 2025-12-01 to 2025-12-12 · 62 messages · 18 participants

**The opening message.** A draft author brings revised guidance to SAAG after discussion at secdispatch. The author argues that operators choosing among growing numbers of PQ code points need near-term advice and asks whether it should span protocols or come from individual working groups.

**Main positions.**

- Supporters say a short document could make deployment preferences easier to find. Critics say protocol working groups can give more precise recommendations and that a general preference for hybrids still leaves operators choosing among them.
- The author considers signature guidance unsettled. Others object that broad advice to wait overlooks devices and trust anchors that may be hard to update over their lifetimes.

**Stand-out messages.**

- A participant proposes describing considerations operators can apply to their own circumstances, especially when selecting signatures. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/OHHCGKxoSbKfqZpCaOp6hGzjV5I))
- A reviewer distinguishes standalone from hybrid signatures and identifies long-lived trust anchors, hardware devices, and digital contracts as cases where waiting could carry risks. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/saag/rmY5MuRmq9XMZB4lpR6ulHtc-B4))

**Outcome in the thread.** The author agrees that protocol-specific deployment guidance should take precedence, with no decision recorded on taking up the draft.

**For adopters.**

- Can signature migration wait? Participants say the answer can depend on how long a device must verify firmware or software updates with its existing trust keys. (MC12)

#### [Choosing a key type for PQC KEMs in COSE and JOSE](https://mailarchive.ietf.org/arch/msg/cose/PHRnBtZb4aBs2wtAIKAzUMmkx3E)
cose, jose · 2025-11-13 to 2025-12-02 · 20 messages · 6 participants

**The opening message.** The author of draft-ietf-jose-pqc-kem asks how COSE and JOSE should represent KEM keys. The choices are AKP, which requires an algorithm identifier, OKP, which permits reuse across modes but uses curve terminology, and a purpose-built KEM key type.

**Main positions.**

- AKP supporters favor explicit algorithm binding. One distinguishes the serialized key object from its underlying key material, which could appear in more than one object.
- OKP supporters say it already represents this kind of key. They argue that requiring a separate object for each permitted algorithm combination complicates HPKE decryption and interoperability.
- Participants disagree about how many HPKE combinations would actually be registered and whether receivers can readily enforce the algorithm restriction.

**Stand-out messages.**

- The draft author reports consensus on AKP for PQC KEMs and proposes OKP separately for PQ/T HPKE in JWE. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cose/MeDQ07F_K6oPLZvO46FIJC75rxU))
- The author illustrates the concern with three KDFs and two AEADs, which could require six representations of the same KEM key under AKP. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/VuuiE2iEWw3iU_6m_Pj9lmu6xLY))

**Outcome in the thread.** The author says the draft will clarify the AKP choice for PQC KEMs, while the representation for PQ/T HPKE remains disputed.

**For adopters.**

- If two key objects carry different algorithm identifiers, do they contain different key material? Participants distinguish the material from the permitted use recorded in each object. (new)

#### [Truncating authentication tags to fit routing protocol fields](https://mailarchive.ietf.org/arch/msg/pqc/7rvTOPDFuXx4nzltuG-9CHHdO84)
pqc · 2025-11-06 to 2025-12-10 · 21 messages · 11 participants

**The opening message.** A participant working on routing authentication asks whether longer outputs can be shortened to fit existing fixed-width fields and how many bits may be removed. They seek a reference accessible to a nontechnical decision-maker.

**Main positions.**

- The requester wants guidance across algorithms because the field sizes are fixed and customers want different replacements. Respondents ask which construction is in use, what protection it provides, and how many bits would remain.
- Participants identify the examples as MACs and distinguish resistance to forgery from hash collision resistance. Several question whether a quantum threat itself calls for changing the existing construction.

**Stand-out messages.**

- After the field size is identified, a participant cites guidance for truncating HMAC to 128 bits and points to a KMAC variant with 128-bit output. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/-lTtIbtlO-svab9XOk-VeFD1QJI))
- A co-chair says the truncation question concerns existing algorithms and directs further questions to CFRG or SAAG. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/9KtzaVC1jL3NHpbL2ucPOv6XEXg))

**Outcome in the thread.** The requester says their questions have been addressed.

**For adopters.**

- Is there one safe number of bits to discard? Participants say the relevant details are the chosen MAC, the tag length left on the wire, and the resulting resistance to forgery. (new)

#### [First working group last call on draft-ietf-tls-mlkem](https://mailarchive.ietf.org/arch/msg/tls/Pzdox1sDDG36q19PWDVPghsiyXA)
tls · 2025-11-05 to 2026-02-28 · 109 messages · 35 participants

**The opening message.** A three-week last call requests support or objections to publishing draft-ietf-tls-mlkem. The draft defines TLS 1.3 groups for standalone ML-KEM-512, ML-KEM-768, and ML-KEM-1024.

**Main positions.**

- Supporters cite implementations and government requirements as reasons to document an optional mode. Critics say publication without guidance could suggest that operators should choose standalone ML-KEM as readily as a hybrid.
- Some participants see value for constrained devices or networks with older middleboxes. Others question the claimed savings and ask whether existing TLS mechanisms can handle the compatibility problem.

**Stand-out messages.**

- A reviewer asks the group to acknowledge the disagreement over hybrids in the draft itself, arguing that silence could mislead readers. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/9leGMn86l5pTWJCfDzfCppGPWCU))
- A participant reports problems testing X25519MLKEM768 with legacy servers and middleboxes on one telecom network and says the available data cannot establish how common those problems are. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/2YvwlSy6-7Ec1tK2gTp53rkZvMg))

**Outcome in the digest.** The tester accepts a HelloRetryRequest and its extra round trip as a solution for that network’s middleboxes, with no last-call determination recorded in the digest.

**For adopters.**

- What happens if a middlebox rejects a large initial ClientHello? A participant explains that the client can offer support for the group and send its key share when the server requests it. (MC29)

#### [Estimating migration risk for hybrid and standalone post-quantum signatures](https://mailarchive.ietf.org/arch/msg/pqc/PFPCrvb1WmeKXDezjJF0X6FmSwI)
pqc, saag · 2025-11-03 to 2025-11-10 · 30 messages · 12 participants

**The opening message.** A presenter shares a HotRFC talk comparing signature migration policies using a probability model. Under the chosen assumptions, the presenter estimates that hybrid signatures could reduce migration risk to one-fifth of the risk of moving directly to PQ signatures.

**Main positions.**

- Reviewers question the sources of the probabilities and whether the failure of one candidate informs estimates for other algorithms. The presenter describes the numbers as illustrative and invites better-supported estimates.
- The presenter assumes a hybrid preserves the security property of interest if either component holds. Critics ask which construction satisfies that assumption and how the calculation accounts for rollout failures, software updates, or a second migration.

**Stand-out messages.**

- The presenter acknowledges lacking a solid source for one probability and explains that the estimate drew on SIKE’s failure among third-round NIST candidates. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/iYt_IcFttJ97gahaEm63ZeUYlgI))
- A reviewer identifies risks from changing protocols, transitioning keys, and rolling out software, and questions whether the signature examples offer comparable security levels. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/BJztHtNpPi1s8wf-AM8s6vycA4w))

**Outcome in the digest.** The thread ends without agreement on the risk estimates or a migration policy.

**For adopters.**

- Does combining two signatures automatically preserve the stronger component’s protection? Participants ask what the specific combination guarantees and whether a system could authenticate an update if a component failed. (MC25)

#### [Choosing labels for draft-irtf-cfrg-concrete-hybrid-kems](https://mailarchive.ietf.org/arch/msg/hpke/8hIcfxUZuwawNqW4HqJona8KTnE)
cfrg, spasm, hpke · 2025-10-29 to 2025-10-31 · 44 messages · 18 participants

**The opening message.** A LAMPS draft author asks CFRG to restore descriptive labels for two hybrid KEMs. The author says LAMPS had already changed its specification, reference implementation, and test vectors to match the earlier CFRG labels.

**Main positions.**

- Some participants favor labels that identify the algorithms. They say spaces and backslashes are easy to miscopy and make errors hard to diagnose.
- Others favor fixed byte values shown in hexadecimal. They argue that implementations could then use stable constants even if the algorithms’ names change.

**Stand-out messages.**

- A participant reports that a label lost its final backslash in both the HTML and plain-text versions of the draft. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/RSYHmEf_YJmIIU-CIvgWZy9kdIA))
- A LAMPS author offers to change the labels before a hackathon and asks whether the groups can commit to keeping the resulting test vectors stable. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/c0IW8x0BXkMO3bKRWDCQIu3DS2o))

**Outcome in the digest.** An interim poll favored descriptive labels, while a LAMPS change using the existing CFRG bytes had attracted implementation work, and the digest records no final choice.

**For adopters.**

- Which label bytes does each implementation use? Participants distinguish the readable algorithm name from the value that must match for the two implementations to interoperate. (new)

#### [TLS server endpoint channel binding with ML-DSA certificates](https://mailarchive.ietf.org/arch/msg/tls/CEaZg1l-4iVg0_wdEr5_rXfGYWc)
tls · 2025-10-28 to 2025-11-05 · 21 messages · 9 participants

**The opening message.** A participant reports that RFC 5929 leaves applications without a clear hash choice for `tls-server-end-point` when a certificate is signed with ML-DSA. The message asks whether to specify a default hash, take one from the handshake, or define an explicit mapping.

**Main positions.**

- Some participants suggest using SHAKE256 because ML-DSA uses it internally. Others argue that an application should be able to compute the binding without interpreting the internals of each signature scheme.
- Some favor `tls-exporter` for new signatures. Others point out that applications already using `tls-server-end-point` generally lack a way to negotiate a different binding.

**Stand-out messages.**

- A participant proposes preserving the existing hash choices for deployed signatures and using SHA-256 as the default for others. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/b6jqEVg_KFTAPHjI-XYioLOaOC4))
- A participant explains that ML-DSA’s internal `mu` calculation includes scheme-specific inputs and objects to treating it as a general-purpose certificate digest. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/YKkYJ3TlqcvVnSKdu1MQJPDTGzg))

**Outcome in the thread.** A participant volunteered to draft an update, but the thread records no agreed binding rule.

**For adopters.**

- Can both ends of an application still compute the same channel binding after an ML-DSA certificate is installed? Participants identify this as a separate compatibility question from verifying the certificate signature. (new)

#### [Last call on hybrid ML-KEM key exchange for SSH](https://mailarchive.ietf.org/arch/msg/ssh/leVwjF5sfSKLK2FTqK9zB_lroRc)
ssh · 2025-10-20 to 2025-11-12 · 21 messages · 14 participants

**The opening message.** The chairs open a three-week working group last call on draft-ietf-sshm-mlkem-hybrid-kex. They ask whether the SSH transport methods combining ML-KEM with traditional elliptic-curve key exchange are ready for publication.

**Main positions.**

- One reviewer favors Informational status to match another SSH hybrid and wants the draft to explain reasons to prefer X25519. A draft author argues that the standardized components justify Standards Track and agrees to add guidance on curve choice.
- Reviewers ask for more explicit input checks. On decapsulation, a draft author distinguishes checking the received ciphertext length from checking a private key that the client generated itself.

**Stand-out messages.**

- A reviewer reports that OpenSSH checks the exact length of the client’s combined key-exchange field and asks the draft to require that check. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/Sad-xns4XLmmjbxTbYstusfj0C8))
- The chairs report that the authors uploaded a revised draft and identify a shepherd write-up and submission to the IESG as the next steps. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/qc15-y4Cum6zTloNZD08Ls4o3LM))

**Outcome in the thread.** The chairs declared consensus to publish the revised draft as an Informational RFC.

**For adopters.**

- Does Informational status settle which SSH hybrid to enable? Participants discuss publication status, implementation recommendations, and the trade-offs between curves as distinct questions. (new)

#### [Proposed IETF guidance on deploying post-quantum cryptography](https://mailarchive.ietf.org/arch/msg/secdispatch/-pyvvxQmdz4X7yUwPwx9PddJ8dI)
secdispatch · 2025-10-15 to 2025-10-21 · 40 messages · 14 participants

**The opening message.** A participant asks for agenda time to discuss a proposed BCP extending an earlier TLS proposal. It would advise deployers to begin using hybrid KEMs and generally defer post-quantum signatures.

**Main positions.**

- The proposer argues that concise deployment advice would help operators choose among the combinations vendors offer. Protocol working groups could continue developing signature schemes in the meantime.
- Other participants argue that a single recommendation would obscure differences between live connections, signed documents, and firmware. They cite long-lived devices whose signature verification keys can be difficult or impossible to replace.

**Stand-out messages.**

- A participant questions advising action on key exchange alone, citing devices and contracts that last decades and the time needed to migrate a PKI. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/qs5fMWMzTkEkrjai0Dh6rIYuarY))
- A participant points to roots of trust fixed in mask ROM and asks what algorithm guidance hardware designers can use before manufacture. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/zruSka5rNLYbmpCMghAX1pNbEm4))

**Outcome in the thread.** The proposal was promised agenda time and the author revised the text, with no adoption decision stated.

**For adopters.**

- Can signature migration wait if the software is updatable but its root of trust is fixed? Participants disagree about how widely advice to defer signatures can apply. (MC12)

#### [Cross-testing the LAMPS and CFRG hybrid KEMs](https://mailarchive.ietf.org/arch/msg/spasm/mxQLPMisWRN1txnGGAc1qycUqTQ)
cfrg, spasm, hpke · 2025-10-15 to 2025-11-05 · 63 messages · 24 participants

**The opening message.** A LAMPS draft author reports that the CFRG test vectors produced matching shared secrets for X-Wing but different secrets for ML-KEM-768 with P-256, even after aligning the label. The author requests feedback before the LAMPS last call.

**Main positions.**

- Some participants question whether seed-based test vectors assume a particular way to generate or store private keys. Others point to provisions for working without seeds and argue that different key-generation methods should still interoperate.
- Some favor descriptive labels across all variants. Implementers object that changing the X25519 label would produce a variant incompatible with deployed X-Wing implementations.

**Stand-out messages.**

- The tester reports matching P-256 results after recognizing that the vector represented the EC private key as a big-endian integer. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/Bu5QBnf0X8pQyvaDIgm7vit6Zto))
- A closing clarification explains that the poll on descriptive labels covered the NIST curves, and that subsequent responses favored preserving the deployed X-Wing label. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/6xBjDk14uAPf0_zgKmOGDXD6l3w))

**Outcome in the digest.** The tester reported P-256 interoperability, and the discussion settled on descriptive labels for the NIST-curve variants and the existing label for X25519.

**For adopters.**

- When a shared-secret test fails, does the vector supply a seed or an already-derived private key? The tester traced the P-256 mismatch to the interpretation of the key material. (new)

#### [Last call on hybrid ECDHE and ML-KEM key agreement for TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/Yt4TwqAHamHSktChXbBggYjWods)
tls · 2025-10-07 to 2025-10-27 · 130 messages · 35 participants

**The opening message.** The chairs ask whether draft-ietf-tls-ecdhe-mlkem is ready for publication and flag a potential IPR issue raised during adoption. They place the choice of mandatory-to-implement cipher suites outside the scope of the call.

**Main positions.**

- Some participants favor marking X25519MLKEM768 as recommended because clients and servers already support it widely. They argue that recommending more groups could increase handshake retries.
- Others favor recommending the NIST-curve variants as well, citing deployment requirements and the registry’s definition of suitability. Another proposal would publish the groups together and revisit recommendations separately.

**Stand-out messages.**

- One participant reports that, over 24 hours, 94% of observed client handshakes offering any post-quantum option indicated support for X25519MLKEM768. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/c5gEMi7Lv6glU-8dKEulz_X9FbI))
- The chairs report no consensus to split the draft, add groups, or change which entries receive a recommendation. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/P6S17DHHuk5TUNW4hSQw4E82Pdo))

**Outcome in the digest.** The chairs concluded that the Informational draft should advance with all three registry entries retaining `Recommended=N`.

**For adopters.**

- Does a registry recommendation create an implementation requirement? Participants distinguish a judgment that a group is suitable for its purpose from a requirement that every implementation support it. (new)

#### [Representing post-quantum KEM keys in JOSE and COSE](https://mailarchive.ietf.org/arch/msg/jose/TRV3QXw7PwAXR70uaLOB-9dUt_Q)
jose · 2025-10-03 to 2025-10-23 · 37 messages · 8 participants

**The opening message.** A draft announcement introduces a revision of draft-ietf-jose-pqc-kem. It describes conventions for using post-quantum KEMs in JOSE and COSE.

**Main positions.**

- Supporters of AKP argue that binding a key to an explicit algorithm simplifies key selection and helps implementations reject an unsuitable algorithm specified in a message.
- Others argue that requiring `alg` in the key restricts reuse across direct encryption and key wrapping. Several participants favor defining a separate key type if the field is to be optional.

**Stand-out messages.**

- A reviewer argues that changing AKP would change the security properties users expect from existing keys and proposes giving keys intended for multiple algorithms their own type. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/jose/jqvPulhoQRSO4vVJszDoOEJOQ_Y))
- A reviewer identifies two problems with a proposed format. A future KEM could share an ML-KEM public-key length, and including `alg` in the key thumbprint calculation conflicts with making it optional. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/jose/UvNKawcNOn4rYPeoYMsPyysxtg0))

**Outcome in the thread.** A draft author revised the new-key-type proposal and left the choice among formats to the working group.

**For adopters.**

- Can software infer the intended algorithm from public-key length alone? A reviewer distinguishes identifying a parameter set within ML-KEM from identifying the KEM itself. (new)

#### [Request for an adoption call on composite signatures for JOSE and COSE](https://mailarchive.ietf.org/arch/msg/jose/LYYYMhjOUg0EK6OF5dAcGhEOdco)
jose, cose · 2025-10-02 to 2025-10-23 · 29 messages · 11 participants

**The opening message.** A draft co-author asks the JOSE chairs to consider an adoption call for composite post-quantum and traditional signatures. The author says the draft incorporates meeting feedback and aligns with related COSE and LAMPS work.

**Main positions.**

- Some participants see little benefit for short-lived access tokens. Others cite verification keys embedded in hardware and the time needed to coordinate standards, products, and deployments.
- Supporters describe composites as a hedge against a break in one algorithm. Reviewers question whether the construction preserves ML-DSA’s stronger protection against producing another valid signature for an already-signed message.

**Stand-out messages.**

- A participant asks for a concrete use case, distinguishing ordinary access tokens from long-lived identity credentials on devices that cannot be upgraded. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/jose/0aYf2Sfxlw9hzyBFjrnHS0w_fLA))
- A draft author points to revised LAMPS text explaining the limits of strong unforgeability and proposes documenting the limitation here as well. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/jose/MK0VOinMm4b4jNN1PSdnMJo-mzw))

**Outcome in the digest.** The digest records the request for an adoption call and no decision from the chairs.

**For adopters.**

- Does a short token lifetime mean its signing system can migrate quickly? Participants distinguish token expiry from the time needed to replace a verification key embedded in hardware. (MC12)

#### [Handling RSA-OAEP errors in a composite KEM](https://mailarchive.ietf.org/arch/msg/spasm/-8O9dFQruU9pQN81aHJb0f2FjGE)
spasm · 2025-09-29 to 2025-10-03 · 67 messages · 19 participants

**The opening message.** A draft author asks whether the composite KEM should return a substitute shared secret when its RSA-OAEP component reports a padding error. The author asks whether that change to the draft is warranted.

**Main positions.**

- Some participants favor interfaces that always return a secret because callers can mishandle errors. Others question whether a wrapper can conceal an error already exposed by the underlying implementation.
- Several participants argue for forwarding component errors to the application. They point out that a generic KEM interface may already need to report input errors, including a ciphertext of the wrong length.

**Stand-out messages.**

- The author explains that adding a rejection seed to the composite private key would change the key format and asks whether any implementation actually needs that change. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/1FUld6X_c1oY6hZNBUfR5y0lVDE))
- A participant cites ML-KEM’s input checks to explain how an implementation can use implicit rejection and still report errors to callers. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/1WMDIpRnVLqFjH6uw4YZBjopBQk))

**Outcome in the digest.** The author revised the proposed text to require forwarding component errors and removed the option to return a randomized shared secret.

**For adopters.**

- Can a caller assume decapsulation always returns a usable key? Participants distinguish implicit rejection inside one component from the composite interface’s obligation to report an explicit error. (new)

#### [Last call on composite ML-DSA signatures for X.509 and PKIX](https://mailarchive.ietf.org/arch/msg/spasm/O8FioGH2oT1MwuiHy0SmlJOIERY)
spasm · 2025-09-22 to 2026-01-08 · 137 messages · 33 participants

**The opening message.** The chairs open a two-week last call on draft-ietf-lamps-pq-composite-sigs. The draft pairs ML-DSA with traditional signatures for operators seeking protection if ML-DSA or its implementation fails.

**Main positions.**

- Reviewers argue that some composites let an attacker without the signing key produce another valid signature for an already-signed message, which ML-DSA alone prevents. A draft author acknowledges that earlier security text assumed a randomizer since removed from the design.
- Some participants want to exchange expanded ML-DSA private keys as well as seeds, citing hardware compatibility. Others defend the agreed seed format and point out that an implementation can store an expanded key locally.
- Participants differ over whether the disclosed IPR terms pose a problem for open-source implementations.

**Stand-out messages.**

- A chair identifies two outstanding last-call issues: the signature security claims and the recommended private-key format. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/uTOHtf5vCBil8sm8O0a3RbYVGGM))
- A tester confirms that the revised test vectors verified with the updated identifiers and labels. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/yq0WxOKNDKdYZEBQxLogkq4xiHo))

**Outcome in the digest.** After revision 14 was posted with substantial editorial changes, a chair announced plans for a new working group last call.

**For adopters.**

- Does adding a traditional signature preserve every ML-DSA guarantee? Reviewers distinguish forging a signature on a new message from producing another valid signature on one already signed. (MC25)

#### [Whether TLS needs guidance on ML-KEM failures](https://mailarchive.ietf.org/arch/msg/tls/nwmf8mQBodwIEAiPzoiGPlpgT1U)
tls · 2025-09-22 to 2025-11-02 · 61 messages · 33 participants

**The opening message.** A participant proposes deleting the failure paragraph from draft-ietf-tls-hybrid-design. It describes the small chance that honest peers derive different secrets and says clients may retry after a handshake failure.

**Main positions.**

- Some participants favor deletion because the ML-KEM interface gives TLS no distinct signal for this case. They argue that retry guidance could lead implementers to look for a condition they cannot identify.
- Others favor a short explanation for readers familiar with ML-KEM’s failure probability. Some also note that the generic hybrid draft could cover a future KEM that explicitly reports failure.

**Stand-out messages.**

- A participant explains that ML-KEM can return a random-looking secret when decapsulation fails, so TLS observes the consequences of mismatched keys later in the handshake. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/E0Ow8AKRkOWPor2cmFTpgZyHAXI))
- A participant narrows the question to whether a client should do anything beyond its usual handling of a failed connection. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/ta8i6LeakMw8q9ypsftMGNw2VWM))

**Outcome in the thread.** A chair reported consensus to remove the paragraph through an instruction to the RFC Editor.

**For adopters.**

- Should a failed TLS handshake trigger a special ML-KEM retry? Participants say the ordinary failure signal does not tell the client that honest peers derived different secrets. (new)

#### [Reusing a component key share within one TLS ClientHello](https://mailarchive.ietf.org/arch/msg/tls/T8wwc3h9b072eOaEdjZfgYKMW2w)
tls · 2025-09-22 to 2025-10-26 · 21 messages · 10 participants

**The opening message.** After approving draft-ietf-tls-hybrid-design, the sender reopens a question about the TLS 1.3 requirement to generate key shares independently. The draft would allow the same algorithm’s public share to appear in multiple offers within one ClientHello.

**Main positions.**

- Some participants prefer a single independence rule and question whether generating a second share imposes a noticeable cost on clients.
- Others report that implementations already copy shares to save work. They argue that the server selects only one offer, so repeating a public value in the offer still results in a single private-key operation.

**Stand-out messages.**

- A participant cites a rustls benchmark showing a 4.3% difference in the worst resumed-handshake case and asks whether anyone observes a comparable effect in deployment. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/IjR-VfuGbJOwspu_4AIdgvnq8mk))
- A participant traces the standalone and hybrid offers through server selection, explaining why only the selected share contributes to the shared secret. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/uq2GNVHf0yS5EWYaZs20aOSjyKU))

**Outcome in the thread.** A chair reported emerging consensus to retain the exception and invited objections by October 30, with no final call recorded in the thread.

**For adopters.**

- Does permission to repeat a public share in one ClientHello extend to reusing an ephemeral private key across connections? Participants distinguish those cases and raise privacy and forward-secrecy concerns about cross-connection reuse. (new)

#### [Security proofs for RSA-OAEP in composite KEMs](https://mailarchive.ietf.org/arch/msg/spasm/n3JExEG42jUGCImvoTaUpPNCBsQ)
spasm · 2025-08-11 to 2025-08-20 · 23 messages · 10 participants

**The opening message.** A reviewer asks whether a proof covers replacing a curve with RSA-OAEP in the composite KEM draft. The reviewer says the cited X-Wing proof relies on a property of the curve that RSA-OAEP’s security claim does not establish.

**Main positions.**

- A draft editor asks whether RSA-OAEP’s resistance to chosen-ciphertext attacks makes the substitution safe. Reviewers answer that the proof must cover how the specific components are combined.
- Some participants see a reviewed proof as a way to identify what a construction promises. Others cite failures in previously analyzed designs and call for public attempts to break the proposed construction.

**Stand-out messages.**

- The opening reviewer explains why combining arguments from two papers still requires a new proof and proposes narrowing the draft’s claim. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/BaReMdjyRmOtMBLgEoHMTMKRdtU))
- A participant cites XCB as a case where two reviewed proofs preceded reported breaks, and asks whether a proof’s assumptions match the intended use. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/MBIO_Q0k0o_kQzH6qw4c8xgPGx0))

**Outcome in the thread.** An editor reopened the issue and added a suggested starting point, but the thread records no completed proof for the RSA-OAEP combination.

**For adopters.**

- Does a hybrid inherit the strongest security claim made for either component? Reviewers ask for evidence about the exact combination being deployed. (MC25)

#### [Registry guidance for draft-ietf-sshm-ntruprime-ssh](https://mailarchive.ietf.org/arch/msg/ssh/8hui9ZbA_wUJP6KiM27HEFRo52k)
ssh · 2025-08-05 to 2025-08-22 · 82 messages · 26 participants

**The opening message.** An area director records a DISCUSS ballot on the SSH NTRU Prime hybrid key exchange draft. Subsequent messages identify the disputed point as the strength of the implementation recommendation in the IANA registry.

**Main positions.**

- Some participants favor SHOULD for both the NTRU Prime and ML-KEM hybrids. They say older systems already support the former and could lose a shared post-quantum option if new implementations support only the latter.
- Others question what SHOULD tells implementers about enabling an algorithm. Some favor MAY or a separate document where recommendations can change as deployment changes.
- A chair stands by the earlier rough-consensus finding. A security area director seeks another call to clarify the group’s position.

**Stand-out messages.**

- A participant lists ten SSH implementations supporting the exchange and explains why an upstream release can take years to reach users of long-term support systems. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/FZPkVvrMq7DiV96XZk2xD92CGwQ))
- A participant proposes accepting the older algorithm name as an alias so peers can negotiate the same exchange across releases. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/mxTBBs5OSeIqvyt9n6g0ajjX2P8))

**Outcome in the digest.** A security area director opened a third consensus call, and the digest records no final registry recommendation.

**For adopters.**

- Can two SSH peers that implement the same hybrid actually negotiate it? Participants identify enabled algorithms and the names each peer advertises as separate checks. (MC19)

#### [Generic and concrete hybrid KEM drafts](https://mailarchive.ietf.org/arch/msg/cfrg/n-h_XAdiZUw-BSo-cqJsl5-Lrck)
cfrg · 2025-07-16 to 2025-08-04 · 84 messages · 22 participants

**The opening message.** The authors announce a draft describing three ways to combine algorithms into a hybrid KEM and a companion draft specifying three curve and ML-KEM combinations. They invite review of the assumptions each construction makes about its components.

**Main positions.**

- Some participants favor one conservative combiner because implementers may apply an optimized design to a KEM that lacks a required property. An author says GHP and PRE remain available when the extra property required by QSF, called C2PRI, has not been established.
- Participants who favor hashing ciphertexts in advance cite reduced buffering. Others ask which deployments need it and whether existing proofs cover the change.

**Stand-out messages.**

- A paper author reports results extending the case for QSF beyond ML-KEM and describes a variant for combining two KEMs. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/Xj2CrD5Xm3Nvsj8zWyRpqNiEHBY))
- A reviewer asks which results apply to KEMs as currently specified, pointing out that a proposed change to HQC would matter to that assessment. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/eNYRE7Pk66_fnuh7P982NhzmViM))

**Outcome in the digest.** The thread ends without a stated choice among the combiners.

**For adopters.**

- Would successful interoperability tests reveal an omitted re-encryption check? One participant warns that an implementation could still interoperate in ordinary exchanges while losing a property assumed in its security analysis. (MC19)

#### [Second adoption call for SLH-DSA in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/R8jw8Gh3_BGCpXwwFAyrs0YPfS4)
tls · 2025-07-14 to 2025-08-24 · 93 messages · 46 participants

**The opening message.** Following an appeal, the chairs reopen the adoption call and propose an applicability statement. It would flag slow signing and signatures ranging from 7,856 to 49,856 bytes, while recognizing that long-lived connections may absorb the handshake cost.

**Main positions.**

- Opponents say the caveat leaves the limited demand unresolved. They suggest registering code points against FIPS 205 and question whether uses in certificate chains justify signing every new connection with SLH-DSA.
- Supporters cite private infrastructure and long-lived telecom connections where handshake costs may be acceptable. They want a stable specification explaining when and how to use the algorithm.

**Stand-out messages.**

- A participant challenges the claim that 3GPP intends to deploy SLH-DSA, explaining that its security group had yet to discuss algorithm preferences. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/1EVOo88cMR2xgwG52NYebbTNkWo))
- The chairs identify the missing deployment case as a recurring objection and propose holding publication until another standard or significant implementations demonstrate demand. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/YQ3ju1KXzwrT1T2U4ny8YK-ZmU0))

**Outcome in the digest.** The chairs announced adoption with publication on hold pending external interest, and a draft author said the authors would request code points.

**For adopters.**

- Does library support for SLH-DSA make it available in TLS? A participant corrected an earlier claim, reporting that OpenSSL 3.5 lacked the TLS code points for SLH-DSA. (MC19)

#### [Implementer feedback on draft-ietf-jose-pqc-kem](https://mailarchive.ietf.org/arch/msg/jose/27vWb7j8bGbfSX1hZGR1q9BIu3U)
jose · 2025-06-25 to 2025-07-24 · 24 messages · 5 participants

**The opening message.** An implementer of ML-KEM for JWE requests test vectors and guidance on representing keys in JWKs. The implementer also flags conflicting instructions about where to read the ciphertext and asks how recipients know whether to include optional private information in key derivation.

**Main positions.**

- Some participants say AKP’s mandatory algorithm field ties a key to one mode, limiting reuse for direct agreement and key wrapping. Another sees value in that restriction because supporting both modes adds complexity.
- Participants discuss which context fields key derivation needs. One argues for including the algorithm and key length and questions what sender-identifying fields can establish when there is no sender key.

**Stand-out messages.**

- A participant explains the multiple-recipient constraint: direct agreement gives each recipient a different content key, while a General JWE carries one ciphertext. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/jose/0rejUOxRw4DYFTaVYhdBVsBxAt0))
- A Web Crypto API editor says an exporter may have no basis for choosing a single algorithm and proposes a KEM key type with an optional algorithm field. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/jose/Z-c11UJs9Z4lVpuZ3tt4os5qruQ))

**Outcome in the thread.** A draft author updated a proposed revision and put the key-type question on the working group’s meeting agenda, with no final choice recorded.

**For adopters.**

- Can the same exported ML-KEM key serve single-recipient and multiple-recipient messages? Participants distinguish the key’s declared mode from the message format’s constraints. (new)

#### [Requirements for adopting post-quantum KEM drafts](https://mailarchive.ietf.org/arch/msg/cfrg/slQWH2XnonZJmpFM8QaxcjUndqM)
cfrg · 2025-06-25 to 2025-08-18 · 26 messages · 12 participants

**The opening message.** The chairs invite a presentation on Classic McEliece and propose discussing what problem CFRG would solve by adopting additional KEMs. They ask whether to write requirements first or evaluate proposals such as Classic McEliece and FrodoKEM directly.

**Main positions.**

- Some participants want CFRG to assess the available security evidence and consider algorithms that have withstood sustained public analysis. One questions whether CFRG should select algorithms for IETF at all.
- Supporters of publishing both drafts cite alternatives to structured lattices and the value of freely accessible specifications. Others worry that separately maintained specifications could diverge.
- Participants disagree about what a paper on recognizing structured public keys establishes and how to interpret European guidance on Classic McEliece.

**Stand-out messages.**

- A participant distinguishes recognizing a Classic McEliece public key from recovering plaintext and argues that the cited security proof relies on the latter problem. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/uN7tAqm3rERq8tM6O8i9VJpvk3A))
- Another participant says the paper discusses a proof for the original cryptosystem and disputes the claim that it describes the assumptions of the Classic McEliece proof. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/ThsAvRuuGTsoZItQS9SM88MOiOo))

**Outcome in the thread.** The thread records neither a choice of evaluation process nor adoption of a KEM draft.

**For adopters.**

- Does omission from a European algorithm catalog show that most countries rejected the algorithm? Participants dispute that inference and distinguish a national agency’s stated position from the catalog’s silence. (new)

#### [Standalone ML-KEM key exchange and ML-DSA authentication for SSH](https://mailarchive.ietf.org/arch/msg/ssh/TMdthKjL27jdIhXaTQ-G1j3Bhoc)
ssh · 2025-06-19 to 2025-07-17 · 35 messages · 17 participants

**The opening message.** A participant asks what the working group would need before adopting two SSH drafts. One specifies standalone ML-KEM for key exchange, the other ML-DSA for authentication, and the proposer wants them available alongside hybrid options.

**Main positions.**

- Supporters cite possible compliance needs and favor documenting optional algorithms. Opponents argue that retaining a classical component offers protection if a post-quantum algorithm fails, and several implementers report no current plans for standalone support.
- A chair asks for evidence of deployment or broad implementation interest specifically in SSH. Others point to interest across IETF protocols and argue that a specification could help deployment begin.

**Stand-out messages.**

- An implementer argues that SSH implementations will retain ECDH during migration anyway, making the combiner the main additional maintenance cost of hybrid key exchange. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/em3-ZJf2G6GMuJ374_hVSQokAT4))
- A participant cites Common Criteria guidance they received and their reading of draft CNSA 2.0 language as reasons to keep a standalone ML-KEM option. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/BgZUQxPStNUQlPGptwGUeQkFl08))

**Outcome in the thread.** A draft contributor logged a technical comment about decapsulation, and the thread records no adoption decision for either draft.

**For adopters.**

- Does the applicable compliance profile require standalone ML-KEM or allow a hybrid? Participants read the guidance differently, a distinction that matters when selecting an SSH implementation. (MC26)

#### [Area director review of draft-ietf-sshm-ntruprime-ssh](https://mailarchive.ietf.org/arch/msg/ssh/r5F6-V-VQiVCnHrFoFqC46mVTAY)
ssh · 2025-06-01 to 2025-07-04 · 22 messages · 8 participants

**The opening message.** A security area director reviews the SSH hybrid key exchange draft and asks for a warning about inadequate randomness. The review also suggests moving implementation details, retaining credit for the work, and adjusting the wording of a recommendation.

**Main positions.**

- Some participants object to citing RFC 4086 because its discussion could encourage application developers to build a random number generator despite the availability of operating-system facilities.
- Others want the draft to identify where security depends on unpredictable values. They note that operating systems vary and that other protocol uses of randomness, such as distributing load, serve different purposes.
- The editor argues that the implementation history credits contributions that shaped the protocol and belongs in the published acknowledgments.

**Stand-out messages.**

- A participant asks whether mentioning strong randomness in just one SSH draft could leave readers thinking another exchange permits weaker randomness. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/Ly8h9PVKQnVdq16W1y07WaHQKqU))
- The editor reports adding a statement that SSH and the hybrid exchange depend on the availability and proper use of cryptographically secure random data. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/w7Gp-C6LdLQUUhvAcnWkeBkWmy4))

**Outcome in the thread.** After reviewing the revision, the area director said the draft would be submitted to IETF Last Call.

**For adopters.**

- Where does an SSH implementation get randomness for key generation? Participants favor using a strong operating-system facility where available and making that dependency explicit. (new)

#### [Transcript binding and downgrade protection in draft-ietf-ipsecme-ikev2-mlkem](https://mailarchive.ietf.org/arch/msg/ipsec/5oSGMBl8RQm4-ZT15CJHNqkSqr8)
ipsec · 2025-05-16 to 2025-07-23 · 45 messages · 10 participants

**The opening message.** A reviewer asks whether IKEv2 binds the derived key to the ECDH shares, ML-KEM public key and ciphertext, as the reviewer says TLS 1.3 does. The reviewer also asks why the draft recommends input validation without requiring it.

**Main positions.**

- Participants distinguish binding the messages during key derivation from checking them during authentication. The reviewer asks whether peers that allow classical fallback could lose the benefit of ML-KEM against an active attacker.
- Some participants say operators can require ML-KEM for known peers. Others point to mixed deployments where peer capabilities may be unknown and identity becomes available only after key exchange.

**Stand-out messages.**

- The reviewer narrows an earlier downgrade scenario, explaining that the initiator would reject the responder’s authentication message in the PSK mode originally considered. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ipsec/WNIHG2qwyagC2ctYIGUQJuBea10))
- An extension author explains how the proposal would include both the initial request and the response in the data each peer authenticates. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/EYHlZfcuW4qPmzTlfyFLUVCZipQ))

**Outcome in the digest.** A participant published a separate downgrade-prevention draft, and discussion continued about its design and when configuration could address the risk.

**For adopters.**

- If both peers support ML-KEM, can they still negotiate classical key exchange alone? Participants say the answer depends on fallback policy and when each peer can enforce it. (MC19)

#### [First adoption call for SLH-DSA in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/o4KnXjI-OpuHPcB33e8e78rACb0)
tls · 2025-05-16 to 2025-06-18 · 60 messages · 25 participants

**The opening message.** The chairs ask whether to adopt a draft for using SLH-DSA in TLS 1.3 and invite reviews and objections by May 30. They distinguish adoption from selecting mandatory-to-implement cipher suites.

**Main positions.**

- Opponents cite signature size, signing time and the cost of frequent handshakes. Some favor registering code points against FIPS 205 and gathering deployment evidence before committing working group time.
- Supporters want a hash-based alternative to ML-DSA. They cite certificate authorities and long-lived infrastructure connections as cases where small public keys or infrequent signing could justify larger signatures.
- Some participants say an RFC would give other standards bodies a stable reference and explain TLS-specific choices, including signing modes and per-key signature limits.

**Stand-out messages.**

- A participant who measured handshake performance reports larger handshakes and higher latency, while identifying small public keys as an advantage for storage-constrained devices. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/i4hoW4yp92Q-8RbJh7bIaX4fdQ8))
- A participant corrects a deployment claim, reporting that OpenSSL 3.5 had TLS code points for ML-DSA only. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/R11gY-Al1nGs7bryKGUWEiqjJOg))

**Outcome in the thread.** The chairs declared consensus to adopt draft-ietf-tls-slhdsa and said applicability concerns could be addressed after adoption.

**For adopters.**

- How much does signing cost matter for this workload? Participants distinguish a busy server signing for each new connection from infrequent handshakes on long-lived links. (MC28)

#### [Working Group Last Call for draft-ietf-openpgp-pqc](https://mailarchive.ietf.org/arch/msg/openpgp/9x8pATcZ6cZVZaJMMyFeyigztD8)
openpgp · 2025-04-15 to 2025-05-09 · 20 messages · 10 participants

**The opening message.** The chairs open a four-week Working Group Last Call and request implementation reports, questions and objections. They also ask for help updating the interoperability test vectors.

**Main positions.**

- Several reviewers support advancing the draft, citing improvements to backwards compatibility and experience testing implementations together.
- Implementers question guidance suggesting that adding a PQC encryption subkey protects a message while older subkeys remain usable. Others argue that senders need discretion over key selection and that the PQC draft should leave that policy open.

**Stand-out messages.**

- A tester reports that three development versions passed interoperability tests but made three different choices for the same certificate: all encryption subkeys, the PQC subkey alone, or the ECC subkey alone. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/openpgp/ipOOKb5TKii_xtNxe3gifF50d2w))
- An implementer reports changing an experimental sender to use only valid PQC subkeys whenever it finds any on a recipient’s certificate. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/openpgp/wpFV_Fpl4fsBkVhKl3CyO7DYpqo))

**Outcome in the thread.** The editors removed subkey-selection guidance from their copy and updated the test vectors, with no final last-call determination recorded.

**For adopters.**

- Does adding a PQC subkey protect mail sent to an existing certificate? Participants warn that a sender can still select a classical subkey, and that encrypting the same message to both leaves a classical route to its contents. (MC19)

#### [Adoption call for ML-DSA in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/kkTZYoBlJDRS4bkDhCr0VvomqTA)
tls · 2025-04-15 to 2025-05-15 · 32 messages · 24 participants

**The opening message.** The chairs ask whether to adopt a draft specifying ML-DSA signatures in TLS 1.3 and invite reviews and objections by April 29. They say the call concerns working group adoption and leaves mandatory cipher-suite choices for a separate decision.

**Main positions.**

- Some participants want to finish post-quantum key establishment first because an attacker could retain encrypted traffic for later decryption. Supporters say signature work can proceed alongside it and cite authentication needs in infrastructure outside the web.
- Some worry that standardizing standalone ML-DSA could narrow future certificate choices. Others say users request keys from the set their CA supports, and adoption of a TLS draft does not determine what a CA will issue.

**Stand-out messages.**

- A participant proposes reconsidering signatures once the working group completes its key-establishment documents. (6 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/_DhBuW4Z79w2uokt2MYL60Snork))
- A participant reports that OpenSSL 3.5 already supports the draft and cites telecom and national security systems as prospective users of post-quantum authentication. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/i-uykqLx6zNS0OfjZiCAPM6BrCw))

**Outcome in the thread.** The chairs declared consensus to adopt draft-ietf-tls-mldsa and said they expected key-establishment work to continue.

**For adopters.**

- Must authentication migration follow the same timetable as protection for recorded traffic? Participants identify different reasons for urgency, including confidentiality today and the time infrastructure operators need to deploy new authentication. (MC12)

#### [Adopting draft-ietf-tls-mlkem for standalone ML-KEM in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/PpVAwrBTuRb5pR6D0C1ipdQuvYc)
tls · 2025-04-01 to 2025-04-25 · 97 messages · 34 participants

**The opening message.** The chairs asked whether the working group should adopt a draft for standalone ML-KEM key agreement in TLS 1.3. They invited reviewers and objections and said the choice of mandatory TLS cipher suites was outside the call.

**Main positions.**

- Some participants favored keeping an ECC fallback in case ML-KEM weaknesses emerged. They worried that adopters would read publication as an endorsement of standalone use.
- Supporters said implementations had already shipped and that adoption would let the group set requirements, including whether to prohibit ephemeral key reuse. Several supported adoption while reserving judgment on recommending deployment.

**Stand-out messages.**

- A participant asked how the chairs had weighed the missing ECC fallback and the request for an engineering justification for standalone use. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/iCPW1FHzdwoYuUztIVfZvDtJYII))
- An area director said hybrids added complexity and that supporting both options would let implementers choose defaults for their deployments. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/RK1HQB7Y-WFBxQaAveeT7pHZbbc))
- A chair said enough people had volunteered to review the draft and that advancing it would require further consensus. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/25uD_umU7uOL9LQ1sirFxyA9xmA))

**Outcome in the digest.** The chairs declared consensus to adopt draft-ietf-tls-mlkem and upheld that call after reviewing the objections.

**For adopters.**

- Must every TLS deployment use a hybrid? Participants weighed the value of an ECC fallback against the work of implementing and maintaining both components. (MC26)

#### [Negative test examples for ML-DSA and ML-KEM certificate drafts](https://mailarchive.ietf.org/arch/msg/spasm/GLrR_u_AVof-ymjvzTLLnGQwKYw)
spasm · 2025-03-20 to 2025-03-26 · 20 messages · 13 participants

**The opening message.** The sender asked whether the ML-DSA and ML-KEM certificate drafts should include negative examples. The message linked the issue where the suggestion had been raised.

**Main positions.**

- Supporters said carefully chosen invalid keys would help developers test rejection checks that require expertise to exercise.
- Others questioned how many examples belonged in a specification. Suggestions included a companion document or an appendix, and one initially skeptical participant accepted the three concrete ML-DSA cases.

**Stand-out messages.**

- A contributor supplied three ML-DSA-44 examples. One paired a seed with the wrong expanded key. The other two contained inconsistencies within the expanded key itself. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/ilkCRTr0RaquWwqW891zFQQ7mSM))
- For two malformed ML-KEM expanded keys, a contributor said a pairwise consistency check should catch both, while checking the public key hash would catch only one. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/EqFih2rTxmMuewPBsTB2QBRCweA))

**Outcome in the thread.** The sender requested review of three ML-DSA examples and agreed to follow up after a contributor pointed out the existing ML-KEM examples.

**For adopters.**

- Which malformed keys will an importer reject? Contributors distinguished checking a seed against its expansion from checking whether an expanded key is internally consistent. (new)

#### [Classic McEliece as a fallback for SSH key exchange](https://mailarchive.ietf.org/arch/msg/ssh/p8eumG_E0oo9Wk3nA3DIxv-Zcpc)
ssh · 2025-03-18 to 2025-03-24 · 42 messages · 19 participants

**The opening message.** A participant asked whether the SSH working group was interested in adopting a draft on Classic McEliece. The request invited the chairs and the list to consider the proposal.

**Main positions.**

- Supporters wanted a non-lattice fallback if weaknesses emerged in lattice-based exchanges. They proposed giving it low priority so other exchanges would handle routine connections.
- Critics said a roughly 1 MB handshake could delay useful traffic on slow links and impose repeated costs on automation. Others questioned how much memory a server would need before authenticating a client.
- Participants proposed reusing established SSH connections or processing the public key incrementally. Others noted that SSH implementations commonly buffer an entire packet.

**Stand-out messages.**

- A participant described automation opening hundreds of short-lived sessions and operators relying on slow out-of-band or mobile links. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/n6G-xSKb6bs-QlVl1fOXSvV2N_g))
- Another asked whether buffering could move to the client, given the potential cost of holding 1 MB for each unfinished connection. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/KKcPeGAl94EUBP5aaqsrN4bAmR4))
- A PuTTY implementer expressed intent to add the exchange once a specification was agreed. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/GC-2Y0HzX1xsUw3QKTIMLl4HVdM))

**Outcome in the thread.** Implementers expressed interest, but the thread records no adoption decision.

**For adopters.**

- Does handshake size make this option impractical? Participants distinguished occasional fallback use from workloads that establish a fresh connection for every command. (MC28)

#### [Key-share reuse with X25519MLKEM768 in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/Ly_c5gcWnvvgtbP0EUM8CPbnO4E)
tls · 2025-03-09 to 2025-03-18 · 21 messages · 10 participants

**The opening message.** A participant asked for a way to know whether a compliant peer reused its X25519MLKEM768 key share. The suggested options were a prohibition, a reuse signal that let the peer abort, or separate groups for the two behaviors.

**Main positions.**

- Supporters of single-use keys wanted to limit the consequences of a client key leaking across connections to different servers. They questioned whether reuse saved enough work to justify it.
- Others favored a recommendation or implementation choice, citing repeated connections between the same peers. Some also questioned what a signal could establish about a peer’s behavior.

**Stand-out messages.**

- A participant explained that the client supplies the ML-KEM public key and the server encapsulates to it. The server’s X25519 share could still be reused. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/zX1NrZT0jcrd_HaP9h2l--zIReg))
- One participant reported about 18,000 cycles for ML-KEM key generation on an older laptop and asked which workloads would benefit from amortizing that cost. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/n10vg-cYq4K65AxTPcqdu_bpRZk))

**Outcome in the thread.** Proposed text was offered for review, and the thread ended with disagreement over whether a reuse rule belonged in this draft or in TLS 1.3 generally.

**For adopters.**

- Which peer holds the key that might be reused? Participants distinguished client reuse of an ML-KEM key across servers from server reuse of an X25519 share. (new)

#### [Choosing SHOULD or MAY for the SSH NTRU Prime hybrid](https://mailarchive.ietf.org/arch/msg/ssh/ChPbWyBVOrSehsRIX153X0JEb_A)
ssh · 2025-02-27 to 2025-03-10 · 71 messages · 27 participants

**The opening message.** The chairs asked whether the IANA registry should mark sntrup761x25519-sha512 as SHOULD or MAY to implement. They invited participants to reconsider earlier positions and limited the question to this draft.

**Main positions.**

- Supporters of SHOULD cited years of deployment and interoperability with OpenSSH. Some wanted equal guidance for the NTRU Prime and ML-KEM hybrids to preserve post-quantum coverage during migration.
- Supporters of MAY favored introducing new exchanges as optional and reviewing recommendations together later. They also pointed out that distributions differed in which exchanges they enabled.

**Stand-out messages.**

- A participant reported that several Linux distributions disabled the exchange by default through system-wide policy and proposed reviewing all SSH algorithm recommendations together. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/Bn81Wde0Av_CY8HxDuqQ_8IHKkk))
- A chair said the earlier last call had established agreement on giving the two hybrids the same registry value. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/l8bYx6rQekUCB3_iWd7myDnnswM))
- The chairs described the appeal that prompted the poll and said the responses gave no unambiguous consensus. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/NU4KkOw-kqLh39PeIgzbuBTos90))

**Outcome in the digest.** The chairs reported mixed preferences, and the digest gives no final choice between SHOULD and MAY.

**For adopters.**

- Does a shipped SSH implementation use the hybrid by default? Participants reported packages that included the code while system policy left it disabled. (MC19)

#### [Adopting draft-ietf-tls-ecdhe-mlkem for hybrid TLS 1.3 key agreement](https://mailarchive.ietf.org/arch/msg/tls/58UGn_7Jz_lU4Iv5fClPN5lYU6U)
tls · 2025-02-26 to 2025-03-20 · 45 messages · 28 participants

**The opening message.** The chairs asked whether to adopt the hybrid ECDHE-MLKEM key agreement draft and invited offers to review or contribute text. They said mandatory TLS cipher suites were outside the call.

**Main positions.**

- Some participants questioned what adoption would add once code points existed and implementations interoperated. Others reported that customers and suppliers waited for a published RFC before deploying or selling a feature.
- A participant raised patent and licensing concerns under BCP 79. A chair reported that no formal disclosure had been filed for the draft, and participants sought clarification from potential rights holders.

**Stand-out messages.**

- A supporter asked whether adoption was a good use of working group time given that the registry already contained the code points. (6 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/HtvZQFDz-VZ12xQDqw3HiUX-5go))
- A participant shared a mail log showing a TLS 1.3 connection that negotiated X25519MLKEM768 and used an ECDSA server signature. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/gGCAe_Tyfcwxdx6EpmibQ32Tr8g))
- A chair requested an initial working group version with changes limited to the draft name, dates, and other boilerplate. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/iGLZeIYzsIZPYO1ezA2Eulv5x98))

**Outcome in the thread.** A chair declared consensus to adopt the draft as draft-ietf-tls-ecdhe-mlkem.

**For adopters.**

- What shows that a TLS 1.3 connection used hybrid key agreement? The posted log identified the negotiated exchange separately from the TLS version and server signature. (MC10)

#### [Reviewing hybrid KEM constructions in draft-irtf-cfrg-hybrid-kems](https://mailarchive.ietf.org/arch/msg/cfrg/b5iiE00waWTJ49wg0wfF_ePuhmk)
cfrg · 2025-02-25 to 2025-03-02 · 32 messages · 13 participants

**The opening message.** The announcement introduced a revision of the CFRG draft on combining post-quantum and traditional KEM components. It described generic constructions with specified security requirements and concrete combinations built from them.

**Main positions.**

- Some participants favored Chempat because implementations could cache hashes of keys and ciphertexts. The draft author defended KitchenSink on grounds of simplicity, an existing security proof, and alignment with draft NIST guidance.
- Some opposed registering combinations with NIST P-curves or SHA-2 and warned that more choices could fragment implementations. Others said existing audited systems needed a migration path and protocol teams needed common specifications.

**Stand-out messages.**

- The author invited review of two generic constructions, three concrete combinations, test vectors, and a reference implementation. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/6DlztezKThZoi1Qqbh7_4FVhpQA))
- A participant explained that X-Wing targeted ML-KEM-768 and argued that the draft’s ML-KEM-1024 and P-384 combination addressed a separate need. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/rhWFd52g_5ePFGfzE9OSeDFuGO8))

**Outcome in the digest.** The author requested review, and the digest records no group decision on the combiner or the registrations.

**For adopters.**

- Which hybrid does a peer implement? Participants warned that independently adapting X-Wing to a different ML-KEM parameter set could produce incompatible implementations. (new)

#### [China’s next-generation commercial cryptography program](https://mailarchive.ietf.org/arch/msg/pqc/N0CPXj3-T5IVgkkUfAftjFMkYxY)
pqc · 2025-02-06 to 2025-02-13 · 23 messages · 12 participants

**The opening message.** A participant relayed China’s announcement of a global program to solicit public-key algorithms, hashes, and block ciphers. The message pointed to requests for comment on submission and evaluation criteria for public-key algorithms and hashes.

**Main positions.**

- Some questioned why the program needed fresh submissions after NIST’s international process. Others cited its eligibility rules and disputed whether earlier work had exhausted the promising candidates.
- Participants asked how algorithms selected nationally would interoperate in TLS and IPsec. Replies distinguished protocol-specific registrations from changes made in national versions of the protocols.

**Stand-out messages.**

- One participant asked whether China’s versions changed the protocols themselves or simply assigned code points locally, noting difficulty finding IPsec assignments. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/7xNXt8Osrk64AKCcB-KuEsmG2Yk))
- A respondent described both protocol changes and national code points, and identified separate TLS and IKEv2 documents. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/MwR4vT6IQwDF39TU-OpelGVQMSM))
- Another cited submission rules excluding algorithms already undergoing or having completed standardization elsewhere, along with minimally changed variants. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/OtDkEwKsrUX9h6XpUfRTGMLArbU))

**Outcome in the thread.** The sender agreed to seek a speaker for PQUIP, and the thread records no decision on TLS requirements.

**For adopters.**

- Would TLS implementations have to support every national selection to interoperate? A respondent placed that decision with the TLS working group, and others pointed to differences between protocol profiles. (new)

#### [Progressing NTRU Prime and Classic McEliece drafts in CFRG](https://mailarchive.ietf.org/arch/msg/cfrg/0xLzh4SgEflmOujbF73MnNB9jQc)
cfrg · 2025-01-24 to 2025-02-02 · 35 messages · 17 participants

**The opening message.** A participant proposed advancing drafts for NTRU Prime and Classic McEliece. The sender cited deployment interest, a long history of cryptanalysis, and the possibility of avoiding some patent claims associated with Kyber.

**Main positions.**

- Supporters cited VPN deployments and applications that could distribute a large Classic McEliece public key once and then send many small ciphertexts. Others wanted concrete protocol needs to guide CFRG’s limited effort.
- Some wanted an alternative to ML-KEM or a selection process for lattice-based KEMs. Others questioned the benefit of another lattice KEM and favored concentrating review on algorithms with distinct uses or security assumptions.

**Stand-out messages.**

- One participant estimated that, when the public key travels in-band, Classic McEliece could use fewer total bytes than ML-KEM at the same security level after a few hundred encapsulations. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/FXKZhBKCSd113MAg_4BuB-aeyjQ))
- A participant proposing a selection process requested performance data across platforms and cautioned against carrying conclusions about NTRU over to Streamlined NTRU Prime. (5 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/xzL70hlLMtsHwORyGrmXoJp9C2o))

**Outcome in the thread.** Participants discussed use cases and selection precedents without deciding to advance either draft or start a competition.

**For adopters.**

- Does a large public key rule out deployment? Participants said the bandwidth calculation depends on how often the key travels compared with the ciphertexts. (MC28)

#### [Request to extend review of ML-KEM and ML-DSA private key formats](https://mailarchive.ietf.org/arch/msg/spasm/6iUmCadOg3PfGja7j26-MUXTUVk)
spasm · 2025-01-22 to 2025-02-05 · 127 messages · 33 participants

**The opening message.** The signatories requested an extension through the end of January for the two certificate drafts. They proposed an ASN.1 encoding that could carry a seed, an expanded private key, or both, citing the import and export options in PKCS#11 and KMIP.

**Main positions.**

- Supporters of a flexible format said some hardware retained only expanded keys and that an exporter might not know what the recipient could import. They preferred explicit tags to inferring the format from its length.
- Others favored seeds for simplicity and to avoid inconsistent representations of the same key. Some proposed a separate identifier if expanded keys had to be supported.

**Stand-out messages.**

- A response argued that software could expand a seed before import and that a separate OID would make an expanded-key format explicit. (6 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/ebsJvsNJSjs-vTylmFoMoPd9AJ8))
- A participant reported production ML-DSA hardware that had never saved the seed and proposed sending only the seed by default when it was available. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/BGWyao47oRe4K4JfL5gD7eNsF8Y))

**Outcome in the digest.** The sender was asked whether review could finish by January 31, and discussion continued without a stated final encoding.

**For adopters.**

- Can a private key survive migration to replacement hardware? Participants warned that an existing device might export only an expanded key, making the replacement’s supported import formats decisive. (new)

#### [Last call on ML-DSA identifiers in draft-ietf-lamps-dilithium-certificates](https://mailarchive.ietf.org/arch/msg/spasm/8X18YwfmX3NARu7b6-loforZykY)
spasm · 2025-01-14 to 2025-04-25 · 21 messages · 14 participants

**The opening message.** The LAMPS chairs opened working group last call on ML-DSA algorithm identifiers for X.509. They asked by January 29 whether the group should request Standards-Track publication from the IESG.

**Main positions.**

- Some favored seed-only private keys or a single representation. Others said PKCS#11 left the choice to vendors, so deployments could encounter modules that imported or exported only expanded keys.
- A participant questioned whether PKCS#11 provided the interface needed to sign using an externally computed message representative, mu. A chair later cited a NIST clarification as resolving the conformance question.

**Stand-out messages.**

- An objector distinguished computing mu inside a vendor’s library from passing mu in from a separate cryptographic module. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/FJM64WC3rzQYXKpo-YbbXMyMFec))
- A contributor reported updating example certificates for CMS verification and adding a note that production CAs might choose different key-usage bits. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/sgn0Q7vbX9XaaFpBZspc-tGHQgQ))
- A chair identified the NIST announcement on computing mu as resolving what the chair believed was the last open issue. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/n1v0coaxmeGLeIsqdODpXO59Bls))

**Outcome in the thread.** The LAMPS chairs reported consensus on revision 08 and linked the shepherd write-up.

**For adopters.**

- Which signing interface does the application need? Participants distinguished passing a message to the module from supplying a message representative computed elsewhere. (new)

#### [Last call on ML-KEM identifiers in draft-ietf-lamps-kyber-certificates](https://mailarchive.ietf.org/arch/msg/spasm/5Z682GmYPv607umuEbwp2-c56NA)
spasm · 2025-01-08 to 2025-03-05 · 335 messages · 38 participants

**The opening message.** The LAMPS chairs opened working group last call on ML-KEM algorithm identifiers for X.509. They asked by January 22 whether the group should request Standards-Track publication from the IESG.

**Main positions.**

- Seed advocates cited smaller keys and stronger binding properties. Others said seed-only encoding would leave some PKCS#11 modules unable to exchange private keys.
- Some wanted to carry both representations when the recipient’s capabilities were unknown. Critics asked what would happen if the seed and expanded key disagreed.
- A participant argued that patent claims raised BCP 79 concerns. Others replied that protocols using X.509 choose their mandatory algorithms and that no formal disclosure had been filed against this draft.

**Stand-out messages.**

- A chair asked whether the group could accept a choice between a seed and an expanded key, citing implementers’ requests for a timely decision. (9 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/7ZTMWg3FrRxjnisqQUsDFm5QfH8))
- A later proposal allowed both forms together, required the sender to ensure they matched, and allowed the recipient to reject a mismatch. (8 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/vkoJZ0qninQHwSCGeSmTyE11va8))

**Outcome in the digest.** A chair reported that consensus remained elusive and proposed expanded keys alone, with no subsequent agreement recorded in the digest.

**For adopters.**

- If a key file carries both forms, can an importer assume they identify the same key? Participants said checking requires expanding the seed and comparing the result. (new)

#### [Last call on NTRU Prime key exchange for SSH in draft-ietf-sshm-ntruprime-ssh](https://mailarchive.ietf.org/arch/msg/ssh/PVBl6I1qyDTj3U2R7X0ePsDKomk)
ssh · 2025-01-07 to 2025-03-02 · 73 messages · 26 participants

**The opening message.** The chairs opened a working group last call and requested feedback by January 21. They asked whether the draft was ready for publication, whether to seek Informational or Proposed Standard status, and whether the implementation guidance should say MUST, SHOULD, or MAY.

**Main positions.**

- Some participants favored Informational status and MAY because the draft documented an existing deployment. They wanted to compare SSH algorithms together before recommending particular ones.
- Others argued that widespread deployment justified stronger guidance so new implementations could protect connections to existing peers. Some wanted the NTRU Prime and ML-KEM hybrids to receive equal recommendations.

**Stand-out messages.**

- The chairs initially judged that the group could accept Informational publication and SHOULD for both hybrids, and invited reasoned objections. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/5Plc5CBkNJ-D4Ds26k-OF49Fi4g))
- A participant proposed introducing algorithms at MAY and raising their status through periodic reviews that explain each change. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/1M3GPnADpFrTu1XWK2Ebqd9rbe8))

**Outcome in the digest.** After an appeal and discussion with the area director, the chairs reopened the MAY versus SHOULD question in a separate thread.

**For adopters.**

- Can SSH deployments wait until a quantum attack appears imminent? One participant argued that waiting could expose traffic recorded during the transition, especially where upgrades take years. (MC04)

### 2024 (37 threads)

#### [Which post-quantum TLS drafts should receive adoption calls?](https://mailarchive.ietf.org/arch/msg/tls/yGZV5dBTcxHJhG-JtfaP6beTd68)
tls · 2024-12-16 to 2025-02-25 · 52 messages · 21 participants

**The opening message.** The chairs sought input on whether to hold adoption calls for four drafts covering standalone and hybrid key exchange, composite ML-DSA, and SLH-DSA. They explained that authors could obtain code points with Recommended set to N independently of working group adoption.

**Main positions.**

- Some participants wanted hybrid key exchange first because it addressed recorded traffic and had broad support. Others wanted both key exchange drafts considered promptly because implementers wanted both options.
- Some favored calls for all the drafts to help implementations interoperate. Others wanted signatures deferred while questions about their design and use remained open.
- A participant questioned the purpose of a preliminary consultation. The chairs said they were deciding which adoption calls to run and how to organize them.

**Stand-out messages.**

- One participant judged the key exchange drafts more mature and urgent than the signature drafts and proposed leaving the recommendation decision for later. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/Z2XtNdOjZpgp0U7z0AS680-ZsVg))
- The chairs cited the risk to recorded traffic, community support, and the workload of moderating several discussions when explaining their sequence. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/KMOTm_lE5OIAKG8_chDlRKuav7c))

**Outcome in the digest.** The chairs announced successive adoption calls for hybrid ECDHE-ML-KEM, standalone ML-KEM, ML-DSA, SLH-DSA, and composite ML-DSA, in that order.

**For adopters.**

- Does a TLS code point make an algorithm mandatory to implement? The chairs explained that the drafts assigned identifiers and that TLS implementation requirements were specified separately. (new)

#### [Review of the SSH hybrid exchange in draft-ietf-sshm-ntruprime-ssh](https://mailarchive.ietf.org/arch/msg/ssh/2nAOFvMCijCcRSaI0nK06k1jDFE)
ssh · 2024-12-09 to 2025-01-11 · 89 messages · 24 participants

**The opening message.** The announcement introduced a revision of the SSH working group draft. Its abstract described a widely deployed hybrid key exchange combining sntrup761 and X25519 with SHA-512.

**Main positions.**

- Implementers reported different reasons for using ECDH or HYBRID message names. Existing names let one implementation reuse handlers, while HYBRID names helped others share code across hybrids or interpret debugging output.
- Some participants favored MAY for the NTRU Prime hybrid, citing broader standards support and scrutiny for ML-KEM. Others warned that implementing only ML-KEM could leave connections to older peers using classical key exchange.

**Stand-out messages.**

- A draft author proposed allowing either set of symbolic names provided implementations produced identical bytes on the wire. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/vQsrHb-dHcP_xQSuNKNy78WFiPE))
- In response to doubts about ML-KEM deployment, an implementer reported successful interoperability tests across several SSH implementations. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/wv9U8afpwUj26bu7s4AS2QmAitI))

**Outcome in the digest.** A chair said the chairs would assess implementation guidance after the working group last call.

**For adopters.**

- Does adding a PQ exchange protect connections to older SSH peers? Participants warned that a client and server supporting different hybrids could still negotiate a classical exchange. (MC19)

#### [Standalone ML-KEM key agreement for TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/R-iLgW0mrYBL4iQ0W7ZpGZJKF-Q)
tls · 2024-12-05 to 2024-12-18 · 63 messages · 24 participants

**The opening message.** A participant asked how to advance the draft defining standalone ML-KEM key agreement for TLS. The sender considered its construction straightforward and asked whether it could proceed while discussion of the hybrid draft continued.

**Main positions.**

- Supporters wanted an interoperable option for deployments choosing standalone ML-KEM. Some favored adoption even though they preferred hybrid key exchange for wider deployment.
- Critics worried that standalone ML-KEM might become a default and would leave no classical protection if ML-KEM failed. Supporters pointed to TLS negotiation and urged progress on the hybrid draft as well.
- Participants disputed whether claims about customer demand should influence standardization. The chairs said the message raising that issue should not prevent technical discussion.

**Stand-out messages.**

- A participant reported plans to implement standalone ML-KEM for customers and argued that advancing both drafts would preserve the hybrid option. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/S9Mwv28VEHrG189ZtoubUani7J8))
- A contributor reported that rustls had merged preliminary support for MLKEM768-only key agreement. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/19DuZw7VySKwsXJLdfB3Nw9D1BY))

**Outcome in the digest.** The thread ends without a stated adoption decision.

**For adopters.**

- Should every TLS deployment require a hybrid? Participants weighed protection against a possible ML-KEM failure against the ability to select standalone ML-KEM for particular deployments. (MC26)

#### [Adoption call for hybrid HPKE with JOSE and COSE](https://mailarchive.ietf.org/arch/msg/cose/7nL2_tuetxpkW7qG2butW_JCuec)
cose · 2024-11-08 to 2025-01-17 · 34 messages · 8 participants

**The opening message.** Following discussion at IETF 121, the chairs opened a two-week adoption call for a draft on using a hybrid KEM with HPKE in JOSE and COSE. They requested feedback by November 22.

**Main positions.**

- A reviewer asked which registered HPKE KEM the draft intended. A draft author identified X-Wing and reported revising the draft to specify the full algorithm combinations.
- Some participants preferred AKP because it identifies the algorithm directly. Others favored OKP because one X-Wing key could be used with several HPKE suites and OKP could represent byte-string keys.
- The author favored progressing alongside the base HPKE specifications. A reviewer questioned taking on the hybrid work before the base specifications were ready.

**Stand-out messages.**

- A reviewer asked for explicit KEM, KDF, and AEAD identifiers because the hybrid name alone did not identify a registered HPKE suite. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/jEvwkRL1SF3c5ysX3d_hDBENoxQ))
- Another reviewer objected that placing X-Wing in a field called `crv` could lead readers to mistake the hybrid for an elliptic curve. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/O69tvVk8JU9FteK4U8czq0lgKWg))

**Outcome in the thread.** The chairs declined to adopt the original draft and deferred a decision on the revision until draft-ietf-cose-hpke successfully completed working group last call.

**For adopters.**

- Does an X-Wing key identify the whole HPKE suite? Participants gave examples pairing the same KEM with different AEADs and emphasized the need to identify the intended combination. (new)

#### [X-Wing alignment in draft-ietf-lamps-pq-composite-kem](https://mailarchive.ietf.org/arch/msg/spasm/Fq06ghviNMejesJNR4XzP5x0ecI)
spasm · 2024-11-07 to 2025-01-26 · 27 messages · 8 participants

**The opening message.** A reviewer questioned whether the draft’s X-Wing-style combiner provided the protection against implementation flaws that its introduction suggested. The reviewer asked the authors to explain the trade-off and challenged the claimed compatibility with BSI guidance.

**Main positions.**

- Some participants favored including the ML-KEM ciphertext in key derivation so that certain ML-KEM implementation errors would not undermine the hybrid. They argued that the extra hashing cost was small.
- Others argued that well-chosen test vectors could detect the specific error under discussion, that extra hashing had a cost at scale, and that including the ciphertext would not protect against every implementation flaw.

**Stand-out messages.**

- A reviewer identified the ML-KEM re-encryption check as a specific assumption on which the combiner’s chosen-ciphertext security depended. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/OunDghPUaGv8aaECC0bGRtB6TvY))
- A reviewer explained that ETSI CatKDF includes both components’ public keys and ciphertexts, and questioned extending the X-Wing argument from ECDH to RSA-OAEP. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/RxkfnNe5__CmXR5ApQ4ayVRQ4tU))

**Outcome in the digest.** A draft author corrected the proposed CatKDF comparison and requested another review, leaving the RSA-OAEP combiner question open.

**For adopters.**

- Does a hybrid retain the stronger component’s protection if the other is implemented incorrectly? Participants said the answer depends on the combiner, the particular flaw, and the security property at issue. (MC25)

#### [ML-KEM private key formats in draft-ietf-lamps-kyber-certificates](https://mailarchive.ietf.org/arch/msg/spasm/2NSVqvpGKAA6psB3OLvApT5BTwQ)
spasm · 2024-11-04 to 2024-11-19 · 20 messages · 8 participants

**The opening message.** The announcement introduced a revision of the draft specifying ML-KEM algorithm identifiers for X.509. The draft also described how to represent subject public keys and private keys.

**Main positions.**

- A reviewer questioned whether FIPS 203 clearly specified the 64-octet seed as an external private key format, since its main key-generation interface returns the expanded key.
- Others read FIPS 203 as permitting seed export and favored specifying seeds for PKIX. Participants still questioned whether hardware built to the published interface would retain and export the seed.

**Stand-out messages.**

- A participant reported that PKCS#11 seed support was under internal review and that work to confirm what HSMs could do was continuing. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/s4NLcjIrndv0gCo6sSU8rNvd0rk))
- A participant involved in that review said the initial proposal left support optional and undertook to raise mandatory support for both seed and expanded forms during key generation. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/5Ob5ia7zoEOKyy84RAj505bKJJE))

**Outcome in the digest.** The PKCS#11 proposal remained under review, with no final decision reported on mandatory format support.

**For adopters.**

- Can a private key be moved to a system that accepts only seeds? A participant warned that a module returning only the expanded key cannot recover the original seed from it. (new)

#### [ML-DSA signatures in TLS](https://mailarchive.ietf.org/arch/msg/tls/nxYSuH6gC9c59QQ_xdfODHSd9ts)
tls · 2024-10-23 to 2024-11-28 · 122 messages · 21 participants

**The opening message.** A draft author circulated a short proposal assigning TLS signature algorithm identifiers to ML-DSA. The author asked whether signing should use a nonempty context string.

**Main positions.**

- Some participants wanted standalone identifiers promptly for deployments facing migration deadlines. Others wanted the group to compare standalone and hybrid authentication before adoption.
- Supporters of hybrid signatures wanted protection if one algorithm failed. Critics argued that the mechanism combining the signatures could introduce failures of its own.
- Some favored preparing WebPKI support while deferring default use because of certificate size. Others wanted gradual deployment to uncover compatibility problems while there was time to address them.

**Stand-out messages.**

- One participant distinguished preparing PQ certificates from enabling them by default and questioned the immediate benefit of sending larger certificates in the WebPKI. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/yIi1CECPI8T05dRjzdmjdQZLFSI))
- Another proposed comparing composite keys and signatures in one certificate chain with authentication using two chains, as participants were doing for IPsec. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/dKtxDWUFejDTcIQTCDg5Fupdx8A))

**Outcome in the digest.** The thread ends without a stated adoption decision or a choice between standalone and hybrid signatures.

**For adopters.**

- Can signature migration wait until a quantum computer is near? Participants distinguished authentication from the risk to recorded traffic, while warning that certificate rollout and configuration changes can take years. (MC12)

#### [Adoption call for Streamlined NTRU Prime and X25519 key exchange in SSH](https://mailarchive.ietf.org/arch/msg/ssh/FrJZBTGVxBmywOQBTH0-tWHscNM)
ssh · 2024-10-22 to 2024-11-07 · 39 messages · 16 participants

**The opening message.** The SSHM chairs asked whether to adopt a draft describing the sntrup761x25519-sha512 key exchange, which the authors described as widely deployed. They invited reviewers and contributors to respond by November 5.

**Main positions.**

- Supporters wanted a lasting reference for interoperability across SSH implementations. Several favored Informational publication, while others wanted the working group to decide the intended status after adoption.
- Opponents argued that the assigned code point already identified a stable specification and that an RFC might imply broader endorsement. Others saw value in working group review and a permanent RFC for implementers.

**Stand-out messages.**

- One participant argued that publication would add little to the existing deployment and could create a misleading impression about IETF plans for NTRU Prime. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/NOAfsBZKQbyu_CqKaypEam3k2VI))
- A participant explained that the registry cited a specific draft revision whose number would remain tied to the same text after expiry. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ssh/ivR4kWXwOH5gwU4IDffmPczx-Aw))

**Outcome in the thread.** The chairs announced adoption and requested submission under the name draft-ietf-sshm-ntruprime-ssh.

**For adopters.**

- Does adoption mean an SSH implementation should enable the exchange? Participants distinguished documenting how peers interoperate from deciding the algorithm’s implementation recommendation. (new)

#### [Last call on hybrid signature properties in draft-ietf-pquip-hybrid-signature-spectrums](https://mailarchive.ietf.org/arch/msg/pqc/JAI1hAbODs-QI4ShWQpMG_YL8cQ)
pqc · 2024-10-17 to 2024-12-17 · 31 messages · 7 participants

**The opening message.** The working group last call requested reviews of the current draft, including from people who had reviewed its predecessor. It set November 7 as the closing date and asked readers to report both agreement and concerns about the definitions.

**Main positions.**

- Reviewers questioned what simultaneous verification guarantees and whether the examples clearly distinguished it from non-separability. A draft author clarified the limits of the guarantee, including what happens if a verifier deliberately departs from its algorithm.
- Reviewers wanted a clearer distinction between forging a hybrid signature and producing a signature accepted under a different algorithm. An author explained the security models being considered and invited replacement wording.

**Stand-out messages.**

- A reviewer accepted the clarification about simultaneous verification in the examples but identified language that could still lead readers to overestimate the protection. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/KR4F4GtFEMSGsRL851e9oBO6TuM))
- A draft author reported incorporating and adapting suggested text distinguishing cross-protocol forgery from the standard EUF-CMA case. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/wOQLiZtD9EtcUGAM6gJzrvv9q1w))

**Outcome in the digest.** The participant conducting the last call announced that the draft would move forward in the IETF process, and an author subsequently reported revising Section 5.

**For adopters.**

- Does simultaneous verification guarantee that even a deliberately misbehaving verifier checks both components? A draft author said that guarantee lay outside the definition. (new)

#### [Component order in the TLS group X25519MLKEM768](https://mailarchive.ietf.org/arch/msg/tls/_awBNmOykMb9zusWfHAvwBkw7eE)
tls · 2024-10-17 to 2024-10-23 · 33 messages · 18 participants

**The opening message.** A participant asked why the group was named X25519MLKEM768 when its construction placed ML-KEM first. The sender compared it with SecP256r1MLKEM768, whose name followed its component order.

**Main positions.**

- Some participants wanted names to match the order used in key derivation so implementers could apply one rule. Others preferred consistent names across groups for the people choosing them.
- Participants cited FIPS requirements as the reason for placing ML-KEM first with X25519. Others questioned how the cited guidance applied to TLS 1.3 and argued that changing an already deployed exchange would disrupt interoperability.

**Stand-out messages.**

- A participant explained the approved-secret-first interpretation behind the X25519 ordering and suggested that renaming the group could preserve its code point. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/fgwAwpK6pzvjTtr4aLJn4WXXfIs))
- Another reported wide deployment of X25519MLKEM768 and opposed an incompatible change, while leaving open the ordering of less widely deployed groups. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/jIVq-j7Lu6LlFsDoQUJ4nED6coA))

**Outcome in the thread.** The thread records no decision to rename or reorder the group, and the final technical explanation expressly disclaimed authority to announce future NIST policy.

**For adopters.**

- Can implementers infer the order of shared secrets from the group name? Participants pointed to this group as a case where the specified order differs from the label. (new)

#### [Pure and prehash modes for composite ML-DSA signatures](https://mailarchive.ietf.org/arch/msg/spasm/J6fkMAJ_MKzLcs1vg0fOO6daMDw)
spasm · 2024-10-07 to 2024-11-05 · 21 messages · 9 participants

**The opening message.** A draft author proposed pure and prehash modes for composite signatures, citing large CRLs and protocols that do not already hash the content efficiently. The author expected separate identifiers for the modes to double the number of OIDs.

**Main positions.**

- Some participants wanted the ML-DSA component to identify the composite scheme in its signing context. They proposed using the composite OID so libraries and HSMs could use the public signing interface.
- Participants favored a common construction across protocols to reduce implementation errors. They differed on whether a context should identify the composite algorithm or the format of the signed input.
- The authors saw a use for prehashing large inputs. Another participant argued that remote signing could use pure ML-DSA by computing its message identifier separately.

**Stand-out messages.**

- A reviewer found that LAMPS used an encoded OID as its domain separator while the JOSE proposal used the algorithm name, and asked how the groups would coordinate. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/mrXUCv7Y36EcXYKErsHQD4B7sdg))
- A participant described how a PKCS11-style HSM could process the message incrementally and finish the signature after the last chunk. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/BLk8wqQeeUqcsnv60HjGW0VTjCo))

**Outcome in the digest.** An author reported publishing a revision using the composite OID as the ML-DSA context, while the prehash question remained open.

**For adopters.**

- Does remote signing require HashML-DSA? A participant described computing the pure ML-DSA message identifier outside the signing module using public inputs. (new)

#### [Using HashML-DSA in CA certificates](https://mailarchive.ietf.org/arch/msg/spasm/RulUE3ODsmJKEt0B_4J0dvxsNTs)
spasm · 2024-09-23 to 2024-10-31 · 29 messages · 12 participants

**The opening message.** A participant questions whether LAMPS should rule out HashML-DSA in CA certificates. The writer sees little advantage to the prehash mode for that use, but asks whether an explicit prohibition would amount to setting deployment policy.

**Main positions.**

- Some participants favor specifying pure ML-DSA for certificate signatures and adding other modes only for demonstrated uses. One distinguishes the algorithm used to sign a certificate from the public key carried in it.
- Others cite large CRLs and signing-service input limits as reasons to allow HashML-DSA. They argue that sending a digest can matter when a remote HSM would otherwise receive the entire object.

**Stand-out messages.**

- A participant changes position after encountering a cloud signing service with a message-size limit, and explains why larger inputs could also reduce HSM throughput. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/4iLXyRL6EHd1n9LPf1yNMje2vCI))
- A participant asks what an HSM would do differently if an application supplied the same bytes as a digest or as a short message. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/Kq7QmJEMAEvmgDhDiQiOOHQrwpU))

**Outcome in the digest.** A participant asks to reopen the issue at IETF 121, and the digest records no decision on CA certificates.

**For adopters.**

- Can an application hash a large CRL and pass the digest to pure ML-DSA? Respondents say the verifier must know what was hashed and caution that signing a bare digest this way loses the distinction between the two modes. (new)

#### [How draft-ietf-lamps-pq-composite-sigs combines signatures](https://mailarchive.ietf.org/arch/msg/spasm/-wg0a8xuhrosRdZlzvQpYD1r0vE)
spasm · 2024-09-19 to 2024-10-07 · 36 messages · 9 participants

**The opening message.** A participant questions what the draft achieves by having both component algorithms sign a domain identifier and a message hash. Assuming component keys are also used independently, the writer argues that a removed signature can verify on different input and that standalone signatures could be presented as a composite.

**Main positions.**

- Some participants favor a fused design that makes successful verification depend cryptographically on both components. They argue that checking a message prefix adds a policy rule that older verifiers may never enforce.
- Draft authors favor reusing existing implementations. They say the composite identifier requires both signatures to verify and the draft requires fresh keys dedicated to composite use.

**Stand-out messages.**

- A draft author accepts that a component signature can verify on the transformed input, questions the claimed reverse attack, and asks what a stronger combiner would cost. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/PtodNoLoBFeCvX3EILI_R8ejGHI))
- Another draft author explains that a verifier accepting one successful component check would violate the rules attached to the composite identifier. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/oUiCVDj8LyEzR6GgZLCQHIYci_w))

**Outcome in the digest.** A draft author posts revised security considerations for review and personally favors retaining the construction.

**For adopters.**

- What does a successful composite verification establish? Participants distinguish a verifier that actually checks both components from a construction that makes skipping either check impossible. (MC25)

#### [Where composite signatures are suitable](https://mailarchive.ietf.org/arch/msg/spasm/OHYYdw2BXRPMFMfmz4LzgpyF6sE)
spasm · 2024-09-07 to 2024-09-13 · 21 messages · 11 participants

**The opening message.** A participant asks for an applicability statement for the composite signatures draft, recalling that the chairs had acknowledged limits when announcing adoption. The writer opens an issue and asks the list to identify where composites make sense, from the Web to private networks.

**Main positions.**

- Supporters argue that retaining a traditional signature can protect difficult-to-update systems if an early ML-DSA implementation proves faulty. They cite embedded trust anchors and long-lived signed records.
- Skeptics distinguish authentication from long-term confidentiality. They suggest replaceable roots, hash-based signatures, or timestamping for particular uses and ask what extra protection a composite would provide there.

**Stand-out messages.**

- An implementer says adding ML-DSA to every profile would quadruple its size and push some messages beyond one UDP packet. The proposed alternative stores fingerprints to enable a later upgrade. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/kWSfTE72FgeNlf4tcOPVxwNXR6A))
- A participant cites passport authorities, secure-boot trust chains fixed in ROM, and signed contracts to challenge the assumption that Web certificate lifetimes bound all signature use. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/yIpcZCH3b_M9RCkHPSWxLcl-OKw))

**Outcome in the thread.** The thread records an open issue and no agreement on applicability text.

**For adopters.**

- Does every signing system need a hybrid? Participants give different answers depending on how long signatures must verify and whether trust anchors can be replaced if an implementation fails. (MC26)

#### [Adding a P-384 and ML-KEM-1024 group to TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/YcjHZ6-dWL54lBQQavAUoyxf4sI)
tls · 2024-09-06 to 2024-09-10 · 20 messages · 8 participants

**The opening message.** A participant asks whether draft-kwiatkowski-tls-ecdhe-mlkem will specify SecP384r1MLKEM1024 or whether a separate draft is needed. The request cites systems that require P-384 and are expected to require ML-KEM-1024.

**Main positions.**

- Several participants support adding P-384 to the existing draft. One suggests X448 for consistency with other protocols, while others see no corresponding deployment or policy requirement for it in TLS.
- Some participants favor Standards Track publication and recommended registry entries. A draft contributor explains that the existing recommendation flag reflected the choice of Informational track.

**Stand-out messages.**

- A contributor invites a change to the existing draft and proposes requesting a code point once a revision is available. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/AFY_9IAvpMeMcsBSfPwJ3qjBhDo))
- A participant says the draft already asks IANA to mark earlier Kyber assignments obsolete and asks whether the list can agree on recommendation status before the next meeting. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/RVVJsurBeR8u-uRyd3uRJU-hGEk))

**Outcome in the thread.** A P-384 pull request was opened and revised after objections to X448, with no final decision stated on publication track or recommendation status.

**For adopters.**

- Why might a proposed TLS group lack a recommendation flag? A contributor links the flag to the document’s publication track, while others argue that the ML-KEM groups merit a recommendation. (new)

#### [Working group last call on draft-ietf-pquip-pqt-hybrid-terminology](https://mailarchive.ietf.org/arch/msg/pqc/blW9sBWWDf2qcUx3DTjeG13ia8c)
pqc · 2024-08-22 to 2024-11-07 · 38 messages · 14 participants

**The opening message.** The opening starts a working group last call on terminology for post-quantum and traditional hybrids. It asks both new and returning reviewers to assess the current text, with September 4 as the intended close if enough people respond.

**Main positions.**

- Some reviewers prefer *quantum-resistant* or *quantum-safe* and question whether *cryptographically relevant* is precise enough when the resources needed depend on the algorithm and parameters.
- Others favor retaining widely used terms, including *post-quantum* and *hybrid*, while explaining alternatives. A draft author argues that advice on when to deploy hybrids belongs in separate guidance.

**Stand-out messages.**

- A draft author says replacing both *post-quantum* and *traditional* with terms abbreviated *PQ* would introduce ambiguity, and offers to clarify the existing vocabulary. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/rfO-K6yKAB-tykSq2SPhnho93Zg))
- A participant uses a network gateway to distinguish the ability to communicate with a PQC peer from the protection of internal connections, storage, and updates. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/asA0DRcz-pmxSWPG_leu7CJfNa8))

**Outcome in the digest.** Participants reviewed a revised draft, and the last message reports that the area director would review outstanding feedback before the document advanced.

**For adopters.**

- What does a product’s quantum-safe label cover? Participants suggest asking which external and internal functions it covers and describe their proposed product terminology as separate from the draft. (MC20)

#### [Using seeds to transfer ML-DSA and ML-KEM private keys](https://mailarchive.ietf.org/arch/msg/spasm/vaAKtzW3BVHN8cm_JbwIaX-ypms)
spasm · 2024-08-21 to 2024-09-04 · 40 messages · 11 participants

**The opening message.** A participant asks which private-key representation LAMPS should specify. The writer favors seeds, citing 32 bytes for ML-DSA and 64 bytes for ML-KEM, fast expansion, and simpler validation than for expanded keys.

**Main positions.**

- Several participants favor seed-only interchange and say implementations can cache the expanded key in whatever form suits their workload.
- Others worry about migrating a long-lived key from hardware that discarded its seed. Suggested answers include supporting both forms or explicitly telling implementers to retain the seed.

**Stand-out messages.**

- A participant points out that expansion works in one direction and asks how an operator could export an expanded key from an old device if the transfer format requires the original seed. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/_SCVY0wgSBD0i214xuMxuastu6I))
- A participant reports that the ML-KEM implementations they have seen serialize the seed as `d || z` and recommends documenting that order. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/h45FEv_atYGTQq1k83J67HQDi6k))

**Outcome in the digest.** A chair reports consensus supporting seed-based private-key transfer and leaves internal storage to implementations.

**For adopters.**

- Can a device that still uses a key also export it for migration? Participants warn that a device retaining only the expanded key may be unable to produce the seed required for transfer. (new)

#### [ML-KEM hybrid key exchange in SSH](https://mailarchive.ietf.org/arch/msg/ssh/uwI6sSVOlRaRXUe4qAE-50AZkjQ)
ssh · 2024-08-20 to 2024-12-07 · 25 messages · 11 participants

**The opening message.** A draft author announces updated references to finalized ML-KEM and requests IANA registration of three SSH hybrid key-exchange methods through expert review. The author cites existing SSH implementation patterns and wants to avoid a long wait for method names.

**Main positions.**

- Some participants favor early registration. Others ask for interoperability evidence first and say vendor-specific names allow testing while the specification develops.
- A reviewer supports documenting the implemented method but questions generalizing the combiner to other algorithms. Respondents say SSH also hashes the exchange data when deriving and authenticating the result.

**Stand-out messages.**

- A participant distinguishes a research fork from production deployment and describes how SSH developers have used vendor-specific names for field testing. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/pMPWmhZ9-5D5lWGDcNGRPr4Qkso))
- An implementer reports that OpenSSH patches for `mlkem768x25519-sha256` interoperated with both a related OpenSSH fork and a separately modified Go SSH implementation. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ssh/CSYZD2viX70hTqg4Y58ntNZd3fg))

**Outcome in the thread.** A chair starts an adoption call after the author submits a revised draft, and no adoption decision is recorded.

**For adopters.**

- Does code in an SSH release mean the method is enabled? An implementer reports that the initial patches were disabled by default, and a later participant reports default support in OpenSSH 9.9. (MC19)

#### [BSI guidance on hybrid KEMs for OpenPGP](https://mailarchive.ietf.org/arch/msg/openpgp/rwzt-vG6QconOITuBChAIfD4ktw)
openpgp · 2024-08-08 to 2024-09-15 · 21 messages · 6 participants

**The opening message.** A participant forwards an explanation of what it means for a hybrid KEM to follow BSI guidance. The writer says every component must be recommended to claim conformity with TR-02102-1, while particular government uses can have additional requirements.

**Main positions.**

- Some participants ask whether an unlisted curve could serve as a fallback alongside ML-KEM. The response distinguishes approval for a particular use from a general recommendation and argues that the fallback itself matters if the PQ component fails.
- Some favor coordinating combinations with CFRG to reduce differences across protocols. Others question the cost of delaying OpenPGP encryption while messages requiring long-term confidentiality are already being sent.

**Stand-out messages.**

- A participant says BSI would be unlikely to accept ML-KEM-1024 with X448 for products processing confidential information under the recommendations then in effect. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/openpgp/FHku9iS8MbuROKlc4OHbKk-UzqU))
- A participant asks whether waiting for CFRG should apply equally to X25519 and Brainpool combinations, given the possible delay to OpenPGP deployment. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/6zk1DaeiTLswa7uk57Jl6sIj9uc))

**Outcome in the thread.** The thread records no choice of OpenPGP combination or decision to wait for CFRG.

**For adopters.**

- Does omission from a BSI guideline establish that a mechanism is insecure? A participant says the list is selective and distinguishes a product-specific evaluation from a claim that every component follows the guideline. (new)

#### [Design team proposal for hybrid KEM combiners](https://mailarchive.ietf.org/arch/msg/cfrg/CwrVvm-J7o85TEWkG9RJxZwfXDY)
cfrg · 2024-07-10 to 2024-07-15 · 24 messages · 11 participants

**The opening message.** A design team proposes that CFRG identify the security properties protocols need and publish concrete hybrid KEMs with pseudocode and test vectors. It proposes P-256 or X25519 with ML-KEM-768, and P-384 with ML-KEM-1024.

**Main positions.**

- Team members prioritize interoperable combinations that protocols can use soon. They would welcome a common construction if developing it allows that work to proceed promptly.
- Other participants argue that a generic combiner is already within reach. Respondents ask which properties it preserves beyond secrecy, including how the result is bound to the public keys and ciphertexts.

**Stand-out messages.**

- A participant asks why the report leaves open the practical question of how to turn two shared secrets into one. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/2N_-wjOlOKfXh2g1kTqV-sGrCOc))
- A design team member explains that the assignment was to propose a scope and that CFRG would still need to accept it and adopt a draft. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/jyOyy2td4Mk6gFIZqmcELUV_bCU))

**Outcome in the thread.** Participants discussed the proposed scope without recording CFRG acceptance, draft adoption, or a delivery date.

**For adopters.**

- Will two libraries interoperate if they implement the same generic combining rule? Participants point to choices in encoding and ordering, and several favor exposing fully specified combinations to applications. (new)

#### [Replacing RSA-KEM with RSA-OAEP in draft-ietf-lamps-pq-composite-kem](https://mailarchive.ietf.org/arch/msg/spasm/Z5746qbrg027Jvah8vI-S3ffCR8)
spasm · 2024-07-08 to 2024-09-14 · 26 messages · 13 participants

**The opening message.** A draft author reports replacing RSA-KEM with RSA-OAEP and asks for review of the RSA details. The author also asks whether binding the RSA ciphertext and public key in a revised, X-Wing-style combiner addresses earlier concerns.

**Main positions.**

- Reviewers question whether X-Wing’s proof carries over to RSA-OAEP and whether component keys could be used independently. The author agrees that the components need fresh keys and cites deployments with long certification cycles as a reason to retain RSA options.
- Some participants want fewer combinations to limit interoperability costs. Others cite requests for particular sizes and disagree about whether identifiers should encode RSA key length or whether both components need matching security levels.

**Stand-out messages.**

- A reviewer explains which assumption about the traditional component changes with RSA-OAEP and calls for a new proof. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/Kxol5ZgDR777Y58XsLPHwvl6uY8))
- A reviewer asks the author to specify the OAEP operations, label, and mask generation function so implementers can reproduce the RSA component. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/e7OlkcpDMtOWbGLPQB1hEPyyjXQ))

**Outcome in the digest.** The author posts RSA-OAEP revisions for review, and the thread ends with a request to remove RSA-2048 and no recorded decision on that request.

**For adopters.**

- What does a larger RSA key contribute to a hybrid? One participant says increasing the RSA size does not provide quantum resistance and questions matching the sizes of components intended to address different threats. (MC09)

#### [Scheduling the KEM combiners design team’s work](https://mailarchive.ietf.org/arch/msg/kem-combiners/FJeoyovRRuqo9N_3iEUs2lLMimo)
kem-combiners · 2024-05-20 to 2024-07-09 · 22 messages · 6 participants

**The opening message.** A participant asks whether the team should meet the next day. Some people who attended the previous call are unavailable, and the following week also poses scheduling problems.

**Main positions.**

- Some participants want to meet because a draft is ready for discussion. Others report conflicts or missing invitations, and attendees twice judge their numbers too small to conduct team business.
- Participants propose collecting written comments and using a recurring calendar invitation. Those preparing material for IETF 120 want its attribution to reflect who actually contributed.

**Stand-out messages.**

- A participant reports that three people joined a call, judged that they lacked a quorum, and discussed PKI informally. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/kem-combiners/WSFR83o9SF2k0EvENCEumdVhirU))
- A later report proposes turning shared notes into slides, seeking 20 minutes at IETF 120, and inviting others to comment on the draft outline. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/kem-combiners/cqfgeOXUlpz_zPZmftmZNAVEnQg))

**Outcome in the thread.** Participants made presentation plans, and the final messages confirm availability for a July 9 call without recording a technical decision.

**For adopters.**

- Whose view would the proposed slides represent? The contributors say that, absent further input, they would describe the material as the work of the three people who discussed it. (new)

#### [LAMPS adoption call for draft-ounsworth-pq-composite-sigs](https://mailarchive.ietf.org/arch/msg/spasm/zmUi0SJXaHdEzrvE9WASgnxPvlw)
spasm · 2024-04-16 to 2024-07-25 · 81 messages · 27 participants

**The opening message.** A chair opens a two-week call on adopting the composite signatures draft after the authors requested one at IETF 119. The chair asks participants to state their positions by April 30.

**Main positions.**

- Supporters say a composite algorithm lets protocols with room for one signature operation require both a traditional and a PQ signature. They cite systems where replacing trust anchors or changing application code is difficult.
- Opponents question the cost to implementers and relying parties. Some argue that signing can wait in many deployments and point to hash-based signatures or multiple timestamps for records needing long-term assurance.

**Stand-out messages.**

- A participant argues that putting one signature around another lets the outer signature be removed while the inner one still verifies, and favors linking both at the same layer. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/TVhv0_V5iG4z5lv3zIaouNmKjXI))
- A chair recalls the charter’s provision for dual signatures and asks whether an Informational RFC would serve those seeking composites. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/nZpAUoeGXmXut2vqdY86pT-Qt5E))

**Outcome in the digest.** The digest records discussion of publication tracks and verification requirements but shows no chair’s decision closing the adoption call.

**For adopters.**

- Does migration require composite signatures? A chair says they are optional for migration, while proponents identify a specific need when a protocol must check two algorithms in one signature operation. (MC26)

#### [Documenting NTRU Prime key exchange in SSH](https://mailarchive.ietf.org/arch/msg/saag/WTPLc60EOamzg9HHSqEDiLmaz5c)
saag, ietf · 2024-03-22 to 2024-04-23 · 112 messages · 30 participants

**The opening message.** A participant asks whether an RFC should document curve25519+sntrup761 despite a reported decision against standardization. They say several SSH implementations support the exchange and OpenSSH intends to retain it after ML-KEM standardization.

**Main positions.**

- Some participants favor an RFC because it tells implementers which specification is final, especially when a registry and the latest draft point to different revisions.
- Others argue that a numbered draft provides a stable reference and that SSH implementations can use the exchange without an RFC. They distinguish documenting deployed behavior from endorsing an algorithm.

**Stand-out messages.**

- A TLS registry designated expert cites registrations backed by documents other than RFCs and argues that requiring RFC publication would discourage registration. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/TCmVnJJj97P4VN663wWApNv0GzQ))
- A participant identifies a TLS registry entry pointing to an older draft revision and asks which version an implementer should follow. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/bcRLbtOLXr3-3UIYkxkL6Wns_W4))
- Another participant says SSH key exchange names are subject to expert review and can be registered without an RFC. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ietf/ctxlrO1IKU9ReKU66oglkSdX5S4))

**Outcome in the digest.** The final message proposes an SSH working group charter and offers editing help, with no publication decision reported.

**For adopters.**

- Which method name and specification revision does a peer implement? Participants distinguish the name already used by OpenSSH from a possible IANA registration. (new)

#### [Google’s threat model for post-quantum cryptography](https://mailarchive.ietf.org/arch/msg/cfrg/HvXXwGyu_VQlIND63ZMzn4nYzgw)
cfrg · 2024-03-12 to 2024-03-19 · 43 messages · 16 participants

**The opening message.** A participant shares Google’s published threat model for post-quantum cryptography. The post is offered for the list’s attention without a specific question.

**Main positions.**

- Some participants prioritize hybrid key agreement because traffic can be recorded now and decrypted later. Others emphasize that firmware verification, long-lived contracts and slow PKI migrations give some signature deployments their own urgency.
- Some favor independent signatures so older applications can still verify one. Others favor a composite signature so every application gets the same rule requiring both components to verify.
- Participants seeking shared guidance worry that protocols or hardware will settle on incompatible hybrids. A threat-model author cites differing curve requirements as one reason it was difficult to recommend a single scheme.

**Stand-out messages.**

- A participant asks whether recommending hybrids without specifying a common construction could lock incompatible choices into hardware. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/T-WsC_yzCpd3kxrSqu-1dMlEEZw))
- A threat-model author calls firmware signing urgent, considers standalone SPHINCS+ acceptable for it, and urges steady progress on signatures more broadly. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/qNF1m7Jajz7qsQt1ufwPYVErKhw))

**Outcome in the digest.** The thread ends without a stated CFRG recommendation on signature timing or construction.

**For adopters.**

- Can signature migration wait? Participants distinguish short-lived session authentication from firmware or signed records that may need verification decades later. (MC12)

#### [Post-quantum key encapsulation in JOSE and COSE](https://mailarchive.ietf.org/arch/msg/cose/eEKBV6h7Qn1eEb-GhNSWKHIea68)
cose, jose · 2024-03-05 to 2024-03-06 · 20 messages · 5 participants

**The opening message.** A draft author requests comments on conventions for post-quantum key encapsulation in JOSE and COSE. The draft focuses on ML-KEM and presents the mechanism as applicable to other PQ-KEMs.

**Main positions.**

- Some participants favor adding suites through HPKE to avoid duplicate registrations and incompatible ways to perform the same operation. Others argue that existing JOSE key-agreement machinery could accommodate ML-KEM with smaller changes.
- The author favors fixing the KEM, KDF and AEAD combinations to limit configurations and match security levels. Reviewers say JWE callers expect to select content encryption independently through the `enc` field.

**Stand-out messages.**

- A reviewer asks what implementers need from a standalone mechanism that HPKE cannot provide, especially if hybrids would otherwise be registered twice. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/gnzpnu_pRc3Vetg7dOlRa_0_yBA))
- Another reviewer proposes adapting ECDH-ES by deriving the shared secret through encapsulation and carrying the KEM ciphertext in a new header field. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cose/PLRklWkOgVipE8XDUxbNghv1AqU))

**Outcome in the thread.** The author accepts parts of the suggested encoding, while the exchange ends with disagreement over coupling key agreement to content encryption.

**For adopters.**

- What encrypts the message when ML-KEM is selected? Reviewers say ML-KEM establishes a shared secret and the AEAD selected through `enc` encrypts the content. (MC35)

#### [Standalone ML-KEM key agreement for TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/709h2kzkR0ZXruwA5sQ5sRgXQeU)
tls · 2024-03-05 to 2024-03-19 · 53 messages · 20 participants

**The opening message.** A draft author announces preliminary TLS 1.3 named groups for standalone ML-KEM-768 and ML-KEM-1024. The author wants these options available for users preparing deployments under FIPS or CNSA 2.0.

**Main positions.**

- Supporters cite demand for standalone ML-KEM-1024 and the cost of performing two operations per handshake. The author distinguishes making an option available from recommending its use.
- Others favor deploying a hybrid first because its traditional component could protect users if ML-KEM or its implementation proves weak. Some argue that supporting both modes adds complexity while hybrid-only peers remain deployed.
- Some participants also request ML-KEM-512, while the opening draft starts with the two larger parameter sets.

**Stand-out messages.**

- A participant with server deployments reports that the extra computation has a meaningful cost at scale, while judging the hybrid worth that cost for now. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/JSLpXCQqEPhvlp4d-N2xNt7BxQU))
- A participant asks that the hybrid receive a code point before standalone ML-KEM does. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/uZifcyWiG1o2oO9lYKQoWEyKaS4))

**Outcome in the thread.** The thread ends with a request for all three ML-KEM parameter sets and no reported allocation or adoption decision.

**For adopters.**

- When would standalone key agreement suit a TLS deployment? Participants weigh compliance needs and handshake cost against the protection a traditional component might retain. (MC26)

#### [Requirements for hybrid KEMs](https://mailarchive.ietf.org/arch/msg/cfrg/e-RkN2FePZe6rZILtHKchmyX8lc)
cfrg · 2024-02-20 to 2024-02-22 · 49 messages · 13 participants

**The opening message.** A participant favors a small set of Kyber and ECDH combinations, citing performance, interoperability and ease of security analysis. They ask for protection if either component remains secure and argue that a proof assuming two CCA2-secure KEMs does not establish that property for ECDH.

**Main positions.**

- Some participants favor fixed combinations to limit testing, negotiation and maintenance. Others want a migration path for systems built around RSA code or hardware, including applications outside TLS.
- One participant questions what a classical component contributes once a quantum computer can break it. Others answer that it can still protect data today if a new PQ algorithm or implementation fails first.
- Participants dispute whether accommodating legacy RSA encryption helps migration. Critics cite implementation problems and challenge the claimed FIPS rationale for retaining PKCS#1 v1.5 padding.

**Stand-out messages.**

- A participant explains why a traditional component could protect against an undiscovered weakness in a PQ implementation during migration. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/c62ygjLZqdD4cP12dw2ayRjueKE))
- A participant advocating RSA options says the aim is to reuse existing code with fresh keys, reducing the amount of unfamiliar code introduced at once. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/FGyRTfP9-yk4IWrZPbI72jkp1QQ))

**Outcome in the digest.** The thread ends without a stated choice of combinations.

**For adopters.**

- Is a hybrid pointless if a future quantum computer can break its classical component? Participants distinguish exposure before such a computer exists from the later confidentiality of recorded traffic. (MC26)

#### [Post-quantum signature choices in draft-ietf-openpgp-pqc](https://mailarchive.ietf.org/arch/msg/openpgp/Qrg41OFg_tmlvRg_NGXqGYSCoaU)
openpgp · 2024-02-17 to 2024-03-08 · 131 messages · 17 participants

**The opening message.** A draft contributor requests feedback by March 8 on signature algorithms, parameters and implementation requirements. The draft pairs ML-DSA with existing curves and lists standalone SLH-DSA options, which the contributor considers better suited to software signing than real-time messaging.

**Main positions.**

- Some participants favor separate signatures for compatibility with existing mail and package verifiers. They question the benefit of composite algorithms if senders must also issue a classical signature during migration.
- Composite proponents say applications commonly accept any one valid signature. They argue that requiring both checks within one algorithm protects against a single component failure and also matters for signatures that bind OpenPGP subkeys.

**Stand-out messages.**

- A participant proposes sending an Ed25519 signature alongside an Ed25519+ML-DSA composite so older recipients can verify the first and newer recipients can verify both components of the second. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/-2_2YpBWCQ7LMluzTGl3jyuu7Ms))
- A participant building devices says manufacturer certificates must authenticate them for decades, even though their operational certificates are refreshed frequently. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/Bd6TtHM1XaBgqfLX50JB_zEVv_I))

**Outcome in the digest.** A co-chair reports prior consensus to address signatures alongside KEMs, while the digest records no decision on composite signatures or the proposed algorithm list.

**For adopters.**

- Does attaching two signatures mean the recipient requires both? Participants describe verifiers that accept either one and debate how to handle a missing or invalid signature. (MC25)

#### [Licensing terms for two patents associated with Kyber](https://mailarchive.ietf.org/arch/msg/pqc/ArqjlUc2cVmRQZeavDRDoXHwkyo)
pqc · 2024-02-12 to 2024-03-04 · 20 messages · 9 participants

**The opening message.** A pypqc maintainer asks whether anyone has obtained clearer terms for two patent licenses NIST says it secured for Kyber. Before approaching NIST’s legal team, the maintainer wants to learn what others have already tried and limits the question to the license terms.

**Main positions.**

- The maintainer seeks signed terms that users can examine. A forwarded response offers a meeting with NIST’s legal team and expresses confidence about implementations following the standard.
- Some participants say developers and users must assess patent questions themselves. Others point to BCP 79 and argue that licensing information can still affect a working group’s technology choices.
- Participants disagree about discussing prior art publicly. Some see value in early disclosure, while others warn it can disadvantage parties that may later contest a claim.

**Stand-out messages.**

- A participant cites BCP 79’s preference for royalty-free licensing of mandatory security technology and its provision for documented exceptions. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/Ab8bGWQMW7ttEqmMPN4Wryx5RLU))
- A participant distinguishes NIST’s published license excerpts from the full signed agreements and cautions against inferring a conclusion about patent coverage. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/WIyeNvmSX8_cJwpypWWiGunelSU))

**Outcome in the thread.** No participant reports obtaining a signed agreement or sublicense.

**For adopters.**

- What evidence of licensing terms can a software distributor pass on to users? The maintainer distinguishes a private assurance from terms users can inspect themselves. (new)

#### [Post-quantum encryption choices in draft-ietf-openpgp-pqc](https://mailarchive.ietf.org/arch/msg/openpgp/Z-6ex95ol2YcXnyADW-qvQTdVLg)
openpgp · 2024-02-07 to 2024-02-09 · 21 messages · 13 participants

**The opening message.** A draft contributor requests feedback by March 1 on six ML-KEM and curve combinations. The proposal requires ML-KEM-768+X25519, recommends ML-KEM-1024+X448 and makes four combinations with NIST or Brainpool curves optional.

**Main positions.**

- Some participants favor fewer curves to ease implementation and interoperability. Draft contributors say the list follows existing OpenPGP requirements and that some deployments need particular curves, including Brainpool in German public administration.
- Some favor requiring the larger parameter set. Others question making X448 mandatory when library support varies, even if its speed and key size are acceptable.
- Participants caution that draft identifiers may change and discuss how to test more algorithms than fit in the experimental range.

**Stand-out messages.**

- A participant suggests making ML-KEM-1024+X448 optional and giving stronger implementation requirements to choices suitable for FIPS and European deployments. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/-anv42IK8QaML4skmWivIGT_x-8))
- An implementer reports that, when last checked, only one of five supported cryptographic libraries offered X448. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/OBCRDZaRo9OoWtb21FCPvSrFyUY))

**Outcome in the thread.** The exchange ends with a proposal to assign experimental identifiers first to required and recommended algorithms, without a final selection.

**For adopters.**

- Can an early implementation rely on the draft’s numeric identifiers? Participants say IANA had yet to assign them and expect experimental values to change before deployment. (new)

#### [Use cases and verification rules for composite post-quantum signatures](https://mailarchive.ietf.org/arch/msg/spasm/1z1i_2FrsjTrjCP7BytCi9ofDEY)
spasm · 2024-02-07 to 2024-02-20 · 73 messages · 16 participants

**The opening message.** A reviewer asks for a deployment where composite signatures provide a clear benefit. They also ask the draft to explain whether components can be separated, clarify whether exactly two algorithms are combined and correct its description of verification.

**Main positions.**

- Skeptics ask why code-signing systems cannot attach separate signatures and let package verifiers enforce policy. They note that older recipients may still need a standalone classical signature.
- Proponents cite long-lived trust roots and systems that are slow to patch. They argue that a composite lets a library require both checks consistently across applications if one algorithm later fails.
- A draft author narrows the case for adoption to deployments whose policy or jurisdiction calls for hybrids. Other participants still ask which applications need a composite specifically.

**Stand-out messages.**

- A participant reports that BSI is preparing a project to establish a quantum-safe X.509 root for the German public administration. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/LdjVSB4asaSsWteEnUVzCIR-_u4))
- A participant explains that when the RFC 5752 multiple-signatures attribute is present, the signatures it references must also validate. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/DYCtCj8yDnmHKUto2fUqinSWPoI))

**Outcome in the digest.** A draft author records issues for editing, and the thread ends without agreement on where composite signatures are necessary.

**For adopters.**

- Does a policy requiring hybrid signatures also require a composite certificate? Participants distinguish the policy goal from the mechanisms available to enforce both signature checks. (new)

#### [CFRG adoption call on hybrid KEM combiners](https://mailarchive.ietf.org/arch/msg/cfrg/PSvLFyBWDdrRaOmaXBStRpGoH3c)
cfrg · 2024-01-31 to 2024-03-08 · 41 messages · 21 participants

**The opening message.** The chairs open a three-week call to adopt research on safely combining KEMs. They propose an informational document comparing general and specialized constructions, with concrete combinations, pseudocode and test vectors for protocol designers.

**Main positions.**

- Supporters want a common security analysis for protocol groups already designing hybrids. Some cite deployments that still depend on RSA as a reason to study more than ECDH with a PQ KEM.
- Others favor a narrow scope so a commonly needed combination can be ready promptly. They argue that additional choices increase review work and can lead libraries to expose combinations that have received little testing.
- Some question adopting a topic before settling its scope. The chairs say the group can refine the scope after adoption and that the call does not commit it to a particular draft.

**Stand-out messages.**

- A chair clarifies that the research can cover combining ECDH with a PQ KEM, including cases where the surrounding protocol contributes to security. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/sMg9cAOp9rtuVJ-hqUWyvaBNv8w))
- The chairs close the extended call, invite further design-team volunteers and reserve discussion time at IETF 119. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/ZYd_q7QP17EtHtvSj60eSeJvkX0))

**Outcome in the digest.** The chairs report sufficient support to adopt the research topic.

**For adopters.**

- Did adoption select a hybrid for deployment? The chairs describe an informational research project and leave cryptographic choices to the relevant protocol groups. (new)

#### [Chempat-X as a hybrid of X25519 and sntrup761](https://mailarchive.ietf.org/arch/msg/cfrg/H0BsL72fFljs87iIvuE3xx5N0ck)
cfrg · 2024-01-20 to 2024-01-29 · 29 messages · 13 participants

**The opening message.** A draft author introduces Chempat-X, a named combination of X25519 and sntrup761 for consideration beyond SSH. The revision changes how the shared secrets are combined compared with the construction the author says OpenSSH uses.

**Main positions.**

- One participant argues that existing analysis supports the original construction in SSH. Another explains that the analysis relies on ciphertexts entering session-key derivation, a condition that matters when moving the construction to another protocol.
- Library maintainers favor fixed, named combinations that can be tested exhaustively. Others argue that a fixed public interface can still use a general construction internally, simplifying security review across implementations.
- Participants disagree on which keys and ciphertexts the combiner should hash. Some see redundant work, while others value reducing reliance on properties specific to the chosen KEM.

**Stand-out messages.**

- A participant explains why the cited SSH analysis does not establish that the same construction is safe as a standalone KEM in HPKE. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/O9I9-wbTZit91W_XPz_W36Plw3I))
- A library maintainer describes how exposing a configurable combiner in one implementation can pressure others to support additional combinations for interoperability. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/EHyi5iJftr1VIOaILrB3DOjtBjs))

**Outcome in the thread.** The thread ends without a stated decision on Chempat-X or its combiner.

**For adopters.**

- Does a hybrid reviewed for SSH carry the same assurance into HPKE? Participants say the answer depends on which inputs the surrounding protocol binds into its keys. (new)

#### [Research group last call on additional LMS signature parameters](https://mailarchive.ietf.org/arch/msg/cfrg/v8AShkThtgGXPvuqj5b8_xOhE7w)
cfrg · 2024-01-15 to 2024-04-30 · 26 messages · 9 participants

**The opening message.** The chairs open a three-week last call on additional parameter sets for LMS hash-based signatures, initially due to end February 6. They ask whether the draft is ready for RFC publication and point to three Crypto Review Panel reviews.

**Main positions.**

- Two implementers report that they implemented the draft and consider it ready. A draft author cites roughly 40% smaller signatures and argues that the 192-bit option offers adequate resistance to forgery.
- Critics ask what security claim applies when an attacker can target many keys and what resources the estimate assumes. Some prefer 256-bit hashes where signature size matters less.
- The author argues that parallel quantum search still requires substantial sequential work. A reviewer disputes whether the cited proof supports the estimate for many targets.

**Stand-out messages.**

- A participant distinguishes forgery from repudiation, giving a lower strength estimate for the latter and offering to add a caveat. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/i95b58KcGKEOxrbXoLhiFf6_-2g))
- The draft author proposes an AES-192 comparison, more discussion of parallel and multi-target attacks, and an additional verification test vector. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/2MDitf0cTd5YK8j63YwRPTWCwpI))

**Outcome in the thread.** The chairs declare the research group last call successful and report sufficient support to proceed.

**For adopters.**

- What does the 192-bit parameter tell a firmware signer? Participants distinguish signature size, verification time and resistance to forgery across many keys when assessing that choice. (new)

#### [Adoption call for draft-wussler-openpgp-pqc](https://mailarchive.ietf.org/arch/msg/openpgp/0hiAhqvf8P8PQg5Fs21Z0VcX6Zs)
openpgp · 2024-01-13 to 2024-01-23 · 20 messages · 11 participants

**The opening message.** The OpenPGP working group was asked to adopt the draft as one document and respond by January 27. The draft pairs ML-KEM encryption and ML-DSA signatures with elliptic curve cryptography and also specifies standalone SLH-DSA signatures.

**Main positions.**

- Several participants supported adoption and offered to review or implement the draft. One supporter wanted a second KEM based on different assumptions in case lattice-based schemes proved vulnerable.
- Others favored waiting for another KEM to be standardized. They argued that deployed algorithms would need long-term support and that the group could add alternatives later.

**Stand-out messages.**

- A draft author reported an implementation in RNP and described work underway in libgcrypt and GnuPG. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/openpgp/GKn4UO4ElGJ98UMFgSDpyCL-e54))
- A participant explained that a roughly 1 MB public key would reach Hockeypuck’s default whole-key limit, while an individual packet had an 8 kB default limit. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/openpgp/StYfhyqJ-7AwUbMT3IJ4WH3sQHU))
- A chair invited objections and clarified that adoption would leave algorithm choices open. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/openpgp/k7Tgd3IJdJ1u-P85DRsQk7xRWCg))

**Outcome in the thread.** A chair reported apparent support midway through the call, which was still open when the thread ended.

**For adopters.**

- Could an OpenPGP keyserver distribute a proposed larger key? Participants identified separate limits on packet size and whole-key size that a deployment would need to check. (new)

#### [X-Wing as a hybrid KEM for TLS and HPKE](https://mailarchive.ietf.org/arch/msg/cfrg/ZnUjSRe6EksTaSmuu45pxE37qp0)
cfrg, tls · 2024-01-10 to 2024-01-18 · 40 messages · 20 participants

**The opening message.** The authors proposed X-Wing, a fixed combination of X25519 and ML-KEM-768 intended for applications including TLS and HPKE. They asked for technical feedback and whether CFRG should standardize it.

**Main positions.**

- Supporters argued that fixing the algorithms and parameters would help independent libraries interoperate. The authors said a property of ML-KEM allowed X-Wing to omit its ciphertext from the final hash.
- Critics preferred hashing the full ciphertext and public key. They argued that a common construction would reduce review work and the risk of someone reusing the design with a KEM that lacks the required property.
- Participants differed on the cost of the extra hashing. Some compared it with transmission time, while others emphasized the processing budget of embedded devices.

**Stand-out messages.**

- A reviewer explained that X-Wing still relies on ML-KEM ciphertext collision resistance even when X25519 remains secure. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/1QubI9TWZxjWv0xUdg0F6f-Vkl4))
- An implementer reported passing the draft’s test vectors and credited its deterministic test functions with making that check easier. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/AS5zuvEq_lfeHCfLVQF9OSgeyEc))

**Outcome in the digest.** The thread ends without a decision to standardize X-Wing or recommend it as a default.

**For adopters.**

- Is a hybrid automatically as strong as its strongest component? Participants said X-Wing’s security argument depends on how these particular components are combined. (MC25)

### 2016 to 2023 (45 threads)

#### [Whether cms-kemri should include the ciphertext in key derivation](https://mailarchive.ietf.org/arch/msg/spasm/EQ3OZNgZ-xrWhS_qO8dNo1IucO4)
spasm · 2023-11-28 to 2023-12-10 · 20 messages · 10 participants

**The opening message.** The sender reported that the IESG had returned cms-kemri to the working group after the ML-KEM draft removed a ciphertext hash from shared-secret derivation. The question was whether CMS should include that hash when deriving its key-encryption key.

**Main positions.**

- Some participants favored including the ciphertext in CMS so that different KEMs would follow one rule. Others wanted each KEM specification to identify any additional inputs it needed.
- One participant argued that ML-KEM retained its chosen-ciphertext security and asked what additional property CMS needed. Another favored binding the recipient’s public key too, because a generic KEM might omit it.

**Stand-out messages.**

- A participant explained why changing a ciphertext would still generally change the ML-KEM shared secret, and distinguished that claim from a stronger property involving two public keys. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/nae1zLHBvQ9Ke3srZtE3zzRARL4))
- A reviewer asked whether the recipient could access its public key where key derivation runs and whether its encoding would match the sender’s. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/cGCqEhe-i-blsQHSwQuRKpZLk7k))

**Outcome in the digest.** The final sender favored including the ciphertext and leaned toward doing so in cms-kemri, with no working-group decision stated.

**For adopters.**

- Can an extra ciphertext hash compensate for choosing a weaker KEM? One participant said it would not make a KEM lacking the required chosen-ciphertext security safe to use. (new)

#### [Identifiers for prehashed ML-DSA and SLH-DSA signatures](https://mailarchive.ietf.org/arch/msg/spasm/0z5ihrKIK94aSt9OdtGPCYIkQD4)
spasm · 2023-11-21 to 2024-01-19 · 46 messages · 15 participants

**The opening message.** The sender asked which applications needed separate OIDs for prehashed signatures. They questioned the performance benefit for certificate-related objects and argued that a PKCS#11 interface could already indicate which digest it was passing.

**Main positions.**

- Some participants wanted concrete cases where a new identifier was necessary. Others reported that sending whole messages to a remote HSM could strain the connection even when hashing itself was inexpensive.
- Some favored handling prehashing in each protocol. Others wanted the signature algorithm to distinguish direct signing from prehashed signing consistently across protocols.

**Stand-out messages.**

- A participant offered remote PDF signing as a case where the signing service should never receive the private document. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/ylvWfAmyrb_h2MXBz4SvGjS17z4))
- The same participant corrected the example, explaining that eIDAS signing used a CMS message digest to keep the document private. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/k1qPFXSz_dwf31ZsuEAEIGYRadk))
- A participant explained why a verifier must be able to distinguish a signature on a prehashed message from a direct signature on the digest bytes. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/iMiHU8IBBkCvAnI8QN157XAckFU))

**Outcome in the digest.** A participant reported that NIST had sought vendor feedback on separate signing modes, and the digest records no decision on OIDs.

**For adopters.**

- Does sending only a digest to a remote signer require a prehashed signature algorithm? Participants distinguished hashing by the document format from hashing by the signature algorithm. (new)

#### [Separating component signatures in draft-ounsworth-pq-composite-sigs](https://mailarchive.ietf.org/arch/msg/spasm/l9HO5HJKt4C4G_bi-srKTl3gfVM)
spasm · 2023-11-14 to 2023-11-30 · 40 messages · 13 participants

**The opening message.** A reviewer asked what prevented a component of a composite signature from verifying independently. The concern was that the component key could validate a signature on the algorithm identifier and message digest as a standalone message.

**Main positions.**

- Participants defending the construction said component keys were intended solely for the composite. They argued that accepting a component separately would require a verifier to trust it in that other context.
- Critics questioned whether every implementation would enforce that restriction. They favored making the signing contexts cryptographically distinct and cautioned against relying on assumptions about which message formats a verifier would accept.

**Stand-out messages.**

- A reviewer urged the group to specify which security properties it needed, noting the difficulty of enforcing separation while using existing signing algorithms unchanged. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/biAMOxO4_f-ttZwHP4AS89CbLX0))
- A participant proposed asking NIST for a flag distinguishing direct and prehashed signing and a context string that applications could set. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/Kdq66Q2kWKtYN2pindYNNpAodf0))

**Outcome in the digest.** An implementer reported submitting a request to NIST for prehashed variants, while the discussion ended without a final choice of composite construction.

**For adopters.**

- May a verifier trust a component public key on its own? Participants said separate trust in that key would undermine the intended restriction on where its signatures could be accepted. (new)

#### [Planning quantum-resistant key exchange and signatures for TLS](https://mailarchive.ietf.org/arch/msg/tls/SGOlqfUoEhQErpeHxe60_NqvXow)
tls · 2023-11-06 to 2023-11-09 · 35 messages · 16 participants

**The opening message.** The sender asked for the TLS working group’s plan for ML-KEM and ML-DSA in TLS, DTLS, and QUIC. They sought standards-track RFCs and registrations for all NIST security levels soon after NIST finalized the algorithms.

**Main positions.**

- Some participants wanted choices for different deployment and compliance needs. Others favored a short list so early adopters could interoperate without implementing and validating many similar combinations.
- Some saw hybrid key exchange as protection while confidence in new algorithms developed. Others asked when negotiating a single algorithm would suffice.
- One participant proposed negotiating multiple key shares generically. Others favored named combinations and warned that revisiting negotiation could delay deployment.

**Stand-out messages.**

- A participant proposed starting with one ML-KEM-768 hybrid and treating handshake signatures and the future of AuthKEM as separate decisions. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/tcHgqOhTeWU93Vva3hLfjlNECp8))
- A participant who preferred generic negotiation recalled earlier working-group consensus for named combinations and questioned reopening it. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/QGQ57RK1lFY_cGRShJrHAlSN9y8))

**Outcome in the digest.** Participants recalled an earlier preference for named hybrids but the digest records no new decision on registrations or a TLS migration plan.

**For adopters.**

- Does certification settle whether to use hybrid key exchange? Participants differed on how much confidence certification provides and whether keeping a traditional component was worth its cost. (MC26)

#### [A public specification for Classic McEliece](https://mailarchive.ietf.org/arch/msg/cfrg/nwwRR-bsFG7o6wkP20cYn-_8sP8)
cfrg · 2023-10-15 to 2023-12-12 · 23 messages · 7 participants

**The opening message.** The sender introduced draft-josefsson-mceliece as a starting point based on text prepared for a proposed ISO specification. They invited comments and asked that substantive algorithm feedback preferably go to the Classic McEliece team.

**Main positions.**

- Some participants wanted a freely available specification for an algorithm they said was already deployed. One favored waiting for NIST’s decision on code-based KEMs, while another argued that CFRG could document existing use independently.
- A reviewer questioned whether text resembling an ISO working draft could be reproduced. Others traced the text to an earlier public document and favored keeping specifications aligned.
- A reviewer questioned the number of parameter sets. A respondent explained that some variants represented implementation trade-offs and could interoperate.

**Stand-out messages.**

- A participant traced the Internet-Draft to the team’s public April text and said the ISO working draft had circulated later, in August. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/j-NQCbTyVeopiku0o0bqDbg4JWk))
- A participant said the `f` variant uses additional code to speed up key generation and interoperates with its corresponding non-`f` variant. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/6XLFljPkqESNWA9jWJ0jXonoi5I))

**Outcome in the thread.** The final messages supported moving the draft forward, with no adoption decision stated.

**For adopters.**

- Does a specification prepared in ISO format indicate ISO approval? Participants distinguished the publicly available algorithm description from a standards decision they said was still pending. (new)

#### [Post-quantum cryptography and quantum readiness](https://mailarchive.ietf.org/arch/msg/pqc/ODm_v2wAPt3TYcvFU3HBYPR7qcQ)
pqc · 2023-08-23 to 2023-10-02 · 37 messages · 18 participants

**The opening message.** The sender pointed to a CISA white paper and suggested that *quantum-ready* might better convey the need to prepare in advance. They asked whether its use gave PQUIP an alternative to the established term *post-quantum*.

**Main positions.**

- Some participants said readers understood *post-quantum* as a reason to wait. They favored *quantum-ready* for preparation or *quantum-resistant* to describe a security goal.
- Others favored keeping the familiar term for algorithms. Several participants read readiness as a broader description of a system, organization, or migration plan.

**Stand-out messages.**

- A reader challenged the premise that CISA was renaming PQC, noting that the paper used both terms for different subjects. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/7OvIJ4BG0IaJxs_xeP0jEXEdMKA))
- A participant urged the IETF to use *quantum-resistant* in RFCs, citing CNSA 2.0 terminology. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/_yNndyLRl1zmK1xmmHJiwrOsil4))

**Outcome in the digest.** The closing summary reported no consensus to change terminology and asked the authors of draft-ietf-pquip-pqc-engineers to explain both terms in its introduction.

**For adopters.**

- Does *post-quantum* mean preparation can wait until a relevant quantum computer exists? Participants said readers had drawn that conclusion and cited the prospect of later decryption of data collected today. (MC02)

#### [Algorithm negotiation and KEM certificates in ACME](https://mailarchive.ietf.org/arch/msg/acme/FEZYTUfhSeur-wKQI6H2xytSkvY)
acme · 2023-08-06 to 2023-08-29 · 29 messages · 7 participants

**The opening message.** The draft authors proposed letting ACME clients discover whether a server supports a desired algorithm before requesting a certificate. They also proposed two ways to automate issuance of KEM certificates.

**Main positions.**

- Several reviewers favored general certificate profiles. They wanted clients to discover combinations of algorithms and other certificate properties through the ACME directory.
- Some participants wanted an optional challenge to establish control of a KEM private key. Others questioned which deployments needed that proof or whether it belonged in an algorithm-selection draft.
- Reviewers objected that encrypting an issued certificate would prove little if the requester could obtain it from a CT log. A draft author acknowledged the limitation.

**Stand-out messages.**

- A reviewer explained that presenting an already signed certificate request need not demonstrate control of the private key, since someone else can obtain and submit the request. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/acme/QMz7wnTzakF5ISCW1uZZZREVTEY))
- A participant outlined a challenge in which the client supplies a KEM public key and demonstrates possession by returning the plaintext recovered from the server’s ciphertext. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/acme/YRZBx7IBxbCrrHELP1_UJVkSiRM))

**Outcome in the digest.** A draft author reported compiling revisions around general profile selection and treating proof of possession as a separate issue.

**For adopters.**

- What does successful enrollment establish about the requester? Participants distinguished authorization for a domain from evidence of control of the certificate’s private key. (new)

#### [Working-group last call for draft-ietf-lamps-cms-kemri](https://mailarchive.ietf.org/arch/msg/spasm/UVldwDeCjQdJVWmTioVUtWNxpE8)
spasm · 2023-06-27 to 2023-07-24 · 26 messages · 7 participants

**The opening message.** The sender opened a LAMPS last call on using KEM algorithms in CMS, citing reports that implementations appeared to interoperate and requesting comments by July 14. A follow-up corrected the reference to the working-group draft.

**Main positions.**

- Reviewers questioned whether the key-derivation context, `info`, could be optional. The author said it must carry the key-encryption algorithm and key length even when optional user keying material, `ukm`, is absent.
- Some favored supporting `ukm` in every recipient for interoperability. Others wanted recipients that did not support the field to stop processing when it appeared.

**Stand-out messages.**

- An implementer reported testing the structures with RSA-KEM and Kyber, verifying the RSA-KEM examples, and finding ambiguity about which algorithm could require `ukm`. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/0sOfmHbJXehgLkGXhHKz4WX3qkQ))
- Another implementer reported interoperability between Bouncy Castle and other implementations and independent verification of the examples. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/XkALxtd7bwmtCuD5GS--cUH1ZyU))

**Outcome in the digest.** The author reported revised wording under which recipients lacking `ukm` support should stop processing gracefully when it is present, and no formal last-call disposition was stated.

**For adopters.**

- Does optional `ukm` mean a recipient may silently ignore a supplied value? The author’s wording distinguished omitting the field from receiving a value the implementation cannot process. (new)

#### [Post-quantum cryptography guidance for engineers](https://mailarchive.ietf.org/arch/msg/pqc/laAGipfscyR5FMFrz2Mv1W5y3CQ)
pqc · 2023-06-16 to 2023-09-07 · 41 messages · 15 participants

**The opening message.** The authors announced a PQUIP draft on what engineers should understand about post-quantum cryptography. They invited feedback on its explanation of the quantum threat to existing systems and the transition needed for long-term security.

**Main positions.**

- Reviewers wanted key and ciphertext sizes, clearer diagrams, and examples of how applications use KEMs. Some also wanted accessible explanations of algorithm internals, while others favored concentrating on correct protocol use.
- Some wanted guidance on composite algorithms and matching security levels across a suite. Others cautioned that the group had yet to settle some combinations and questioned whether particular hash recommendations were specific to PQC.

**Stand-out messages.**

- A reviewer explained that encapsulation generally produces a shared key. If an application needs to choose its own data-encryption key, it can use the KEM-derived material to protect that key. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/4cUWJpFf4TIywYdI4h6YftntDdg))
- A participant traced a question about migrating from SHA-256 to ANSSI guidance and asked whether its recommendation assumed a PQC migration was already underway. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/aJK8tcreMj3RsXGXpgCluQT9lZ8))

**Outcome in the digest.** The authors announced revision 01 and later reported incorporating further comments in the repository, while discussion of hash guidance continued.

**For adopters.**

- Does a KEM encrypt the application payload? Reviewers distinguished establishing shared key material from encrypting data or wrapping a separately chosen data-encryption key. (MC35)

#### [Adoption call for composite signatures, keys, and KEMs in Internet PKI](https://mailarchive.ietf.org/arch/msg/spasm/m8tyW7y3C5yjSZz8Y8YVrC555Gg)
spasm · 2023-05-30 to 2023-07-04 · 103 messages · 27 participants

**The opening message.** The LAMPS chairs asked whether to adopt three drafts covering composite signatures, public and private keys, and KEMs. They requested responses by June 14 after the authors reported incorporating earlier meeting feedback.

**Main positions.**

- Supporters cited smartcards and devices with embedded trust anchors that could remain deployed for a decade. They wanted a common way to retain traditional protection while introducing PQC.
- Opponents questioned the need for composite signatures in X.509 and asked how deployments would revoke or replace a weakened component. Some saw the earlier WebPKI migration to ECC as evidence that a transition could proceed without hybrids.
- Others saw a clearer use for hybrid key establishment and favored considering the KEM draft separately.

**Stand-out messages.**

- A certificate authority operator reported testing composite keys and signatures in projects spanning multiple industries. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/WQj9KP_T2vtm9D0ccCV14WTiwWs))
- A draft author distinguished the WebPKI case from closed deployments where replacing devices and their trust anchors could take years. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/4RgTelmuDjxe6i3GSZ5wqB1-NCY))
- The chairs reported their assessment of the three drafts and opened a separate adoption call for the KEM draft. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/hR_oGBgpUj4oM-4TD_LkcoMYKRU))

**Outcome in the digest.** The chairs found no consensus to adopt the three drafts, and the digest states no result for the separate KEM call.

**For adopters.**

- Can signature migration wait? Participants weighing urgency distinguished short-lived authentication from devices whose embedded trust anchors may be difficult to replace. (MC12)

#### [Publishing the sntrup761x25519-sha512 key exchange for SSH](https://mailarchive.ietf.org/arch/msg/saag/ZD0if6HxeAxemQzEOQIN2ZAJduA)
saag · 2023-05-19 to 2023-05-27 · 23 messages · 13 participants

**The opening message.** The draft author asks how to publish a description of an SSH key exchange already used by OpenSSH. Citing the SSH registry’s IETF review requirement, the author asks whether a working group or an area director should take it forward.

**Main positions.**

- Some participants prefer to standardize a Kyber combination because other protocols are using Kyber. The author argues that documenting an existing deployment and developing a Kyber exchange can proceed together.
- One participant questions whether the IETF would have authority to change a deployed protocol and suggests independent publication. The author says an IETF-controlled identifier is part of the proposal and expects incompatible changes to receive a different name.

**Stand-out messages.**

- The author says the deployed exchange will remain worth documenting even if SSH implementations also adopt Kyber. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/xRZRKnB8M_G0zEwmZsTXMXjdxzc))
- A participant explains that implementations could alias two names if the exchanges were identical, but would need to implement both variants if the IETF changed the protocol. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/saag/CcpQSyqpryzdIxVdHU70jPdqemw))

**Outcome in the thread.** The thread ends without a decision on sponsorship or publication.

**For adopters.**

- Does a widely supported SSH algorithm name imply IETF review? Participants explain that organizations can assign names under their own domains. (new)

#### [Listing PQC algorithms still under consideration](https://mailarchive.ietf.org/arch/msg/pqc/Ws_IBzpHMAxZaK6EOzjlQmyDUz0)
pqc · 2023-05-03 to 2023-06-01 · 23 messages · 14 participants

**The opening message.** A co-chair asks whether an index of IETF work should also point protocol developers to algorithms under consideration at NIST or elsewhere, including FrodoKEM. The message asks how to set inclusion criteria without appearing to promote lightly reviewed proposals.

**Main positions.**

- Some participants favor keeping the index focused on IETF work because maintaining a wider catalog would duplicate other resources. Others say protocol engineers would benefit from short status notes and links to current specifications.
- Some favor limiting coverage to NIST algorithms. Others ask whether that limit would itself amount to choosing algorithms, while a co-chair says protocol working groups retain responsibility for their choices.

**Stand-out messages.**

- A participant challenges the suggestion that NIST will standardize all remaining KEM finalists, distinguishing its published expectations from commitments on selections or dates. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/uv9MDvsM1ySOe5jJCz5yBWnXlj0))
- A co-chair says PQUIP can discuss why different groups might wait for different algorithms and what delay could mean for traffic captured in the meantime. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/j-EszsKVV0W9ZV8sty2oFydJA3I))

**Outcome in the thread.** The thread ends without an agreed inclusion rule.

**For adopters.**

- Does finalist status mean an algorithm and publication date are settled? A participant points to uncertainty about both when interpreting NIST announcements. (new)

#### [Allocating codepoints for draft-ietf-tls-hybrid-design](https://mailarchive.ietf.org/arch/msg/tls/Yofcleqk6scxCOvwv2cwwKCdgUI)
tls · 2023-03-29 to 2023-05-19 · 41 messages · 15 participants

**The opening message.** The chairs seek consensus on removing codepoints from the general hybrid-design draft. They propose a separate specification and codepoint for the preliminary X25519+Kyber768 combination so deployments can use an identifiable version.

**Main positions.**

- Supporters of a common web default say competing choices could force clients to send two large key shares or retry the handshake. Others seek a P-256 option for FIPS requirements or hardware that already supports P-256.
- Participants favor keeping the experimental codepoint tied to its original Kyber version. They warn that changing its meaning could break connections between implementations.

**Stand-out messages.**

- A participant explains how differing client and server defaults could add a handshake retry even when both sides support hybrid key exchange. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/ogKLtiqZG5PWO5k-y11z0O1gTTU))
- A chair reports consensus to remove the codepoints from the design draft and seek experimental allocations separately. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/HAWpNpgptl--UZNSYuvsjB-Pc2k))
- A participant reports that IANA listed `X25519Kyber768Draft00` at 25497 and identified it as using pre-standard Kyber768. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/o7X5lQeEcpN-HnhW98JmssIVjIQ))

**Outcome in the thread.** Following the chairs’ consensus call, participants reported IANA assignments for X25519+Kyber768 and P-256+Kyber768.

**For adopters.**

- Could a deployment keep using `0x6399` for final Kyber? Respondents say the final version would need its own codepoint. (new)

#### [Combining KEMs while preserving chosen-ciphertext security](https://mailarchive.ietf.org/arch/msg/cfrg/OSG9rayj_-FAmIIXa8BuJ39HvWo)
cfrg · 2023-03-26 to 2023-04-14 · 23 messages · 11 participants

**The opening message.** The authors invite feedback on a hybrid KEM combiner ahead of its CFRG presentation. They describe a KMAC construction intended to preserve chosen-ciphertext security and fit NIST’s one-step KDF.

**Main positions.**

- Some participants question the cost of including ciphertexts when combining shared secrets. Others argue that doing so matters when only one component provides chosen-ciphertext security.
- Reviewers ask how closely the construction follows the cited proof. The authors argue that reordering and optionally hashing inputs preserve the argument in the random-oracle model. Reviewers ask them to make that assumption explicit.

**Stand-out messages.**

- A participant explains that the sponge proof rules out a generic weakness under its model, while confidence in the particular Keccak permutation also depends on cryptanalysis. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/mf8nCNji_yVwF5pQtNM4W4XOzgc))
- A participant gives an example in which changing one component’s ciphertext leaves its secret unchanged, explaining why combining only the secrets can lose the desired security property. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/YtJrKVkbDjiao6emltbGmXSIDhM))

**Outcome in the digest.** The discussion ends with a clarification of the proof assumptions and no stated decision on the draft.

**For adopters.**

- Does a hybrid automatically inherit its stronger component’s security? Participants say the answer depends on how the combiner handles the component secrets and ciphertexts. (MC25)

#### [Terminology for post-quantum and traditional hybrid schemes](https://mailarchive.ietf.org/arch/msg/pqc/3hKDhB8r8wnbG5M_iTb8JIrIaGc)
pqc · 2023-03-18 to 2023-03-29 · 35 messages · 15 participants

**The opening message.** A reviewer of the hybrid terminology draft proposes distinguishing one combined exchange from multiple exchanges whose individual results the protocol can see. The reviewer also asks for clearer terms than *non-composite* and *traditional*.

**Main positions.**

- Some participants prefer *classical* because readers already use it. Others say the word can describe the computer running an algorithm, which would also cover PQC.
- Some favor *quantum-resistant* as easier to understand than *post-quantum*. Others argue that security terminology should describe the attack a scheme was designed to withstand without implying it has succeeded.
- Several participants favor terminology broad enough to cover combinations of two post-quantum schemes as well as combinations used during migration.

**Stand-out messages.**

- A participant identifies two meanings of *classical*: the attacks an algorithm was designed for and the machine that runs it. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/8RTmYY4NUwoo81sZgEiUpMXJPE8))
- A participant uses SIKE to illustrate why an algorithm can remain classified as post-quantum after someone finds a way to break it. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/bW0goDrLQPtYA6Ic5p1dEkufYrY))

**Outcome in the digest.** The thread ends without an agreed replacement term.

**For adopters.**

- Does *post-quantum* imply safety against every attack? Participants describe it as a design goal and point out that an attack using a classical computer can still succeed. (MC39)

#### [Proposed CFRG adoption of a Kyber implementation draft](https://mailarchive.ietf.org/arch/msg/cfrg/Ta4p37KxuaFD0AlfgPMO5SVpjr4)
cfrg · 2023-03-08 to 2023-03-14 · 30 messages · 19 participants

**The opening message.** A participant requests an adoption call for a Kyber draft that implementers could use for experiments before NIST publishes its standard. The proposer wants an accessible reference for work such as TLS and anticipates incompatible changes between draft versions.

**Main positions.**

- Supporters say a common specification would help implementers test interoperability, allocate protocol codepoints and find errors while changes are still practical.
- Some worry that an interim draft could become a competing standard. The authors favor tracking NIST while allowing experiments to cite a fixed draft version. Participants also question whether NIST’s licensing arrangements would cover a divergent version.

**Stand-out messages.**

- The opening proposal identifies the Round 3 submission’s accessibility and subsequent changes as obstacles for protocol implementers. (9 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/Ta4p37KxuaFD0AlfgPMO5SVpjr4))
- A draft author points early implementers to specific revisions and reports adding a warning about the draft’s stability. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/YLCDEsUk86Znv0dYTBx79AZbU-I))

**Outcome in the thread.** Both authors agreed to work on the draft if adopted and reported technical corrections, but the thread records no adoption decision.

**For adopters.**

- Which Kyber version did two implementations test against? The authors suggest identifying the revision explicitly because later changes could affect interoperability. (new)

#### [Considering alternatives to X.509 during the PQC transition](https://mailarchive.ietf.org/arch/msg/pqc/Q8GDQPTsmhOIblYECcaEMIwRhP0)
pqc · 2023-01-31 to 2023-02-03 · 34 messages · 15 participants

**The opening message.** A participant asks whether the PQC transition is an opportunity to move beyond X.509, citing concern about the attack surface of extending it. The message seeks interest and ideas before proposing a replacement.

**Main positions.**

- Some participants want to revisit assumptions such as one public key per certificate and mandatory expiration fields. Others defend validity dates and human-readable issuer names for operational use.
- Some suggest CBOR encoding as a step away from existing complexity. Others ask which shortcomings a redesign would solve, given the cost of supporting installed devices alongside a new format.

**Stand-out messages.**

- A participant points to the RFC 5280 value for a certificate with no well-defined expiry and distinguishes the format from Web PKI lifetime policy. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/NXwa7vUJ1GEVyX9VcbKbAMH1tAw))
- The proposer describes a certificate carrying three signatures that some recipients might accept on the RSA signature alone while others require an additional signature. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/kcahQw4aB-BT6Wj8g0nc4MTySxE))

**Outcome in the thread.** Several participants expressed interest, but the thread selected no replacement for X.509.

**For adopters.**

- If a certificate carries a post-quantum signature, which signature does the recipient actually check? The proposer’s example shows why the recipient’s acceptance rule matters. (MC19)

#### [Prehashing messages for Dilithium, Falcon and SPHINCS+ signatures](https://mailarchive.ietf.org/arch/msg/spasm/xchLLz0kdM1sUjlCBYNZaPj4jt4)
spasm · 2022-12-12 to 2023-01-06 · 25 messages · 7 participants

**The opening message.** A participant preparing a signature migration asks how systems that send digests to an HSM would use the three proposed signature schemes. Large CRLs and high volumes of OCSP responses illustrate the bandwidth cost of sending whole messages.

**Main positions.**

- Some participants favor explicit prehash modes so remote signers can receive short inputs and verifiers can tell what was signed. An HSM design team expects protocol designers to sign hashes informally if no mode is defined.
- Others favor direct signatures where practical and ask which protocols cannot handle hashing themselves. They cite misuse risks and the resulting dependence on the hash function’s collision resistance.

**Stand-out messages.**

- A participant says Dilithium’s 64-byte intermediate value can be computed outside the HSM without secrets or salts, and says the same approach does not carry over to Falcon or SPHINCS+. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/CxeYForpcdq2TPG0GtmmMkYWfKM))
- A participant describes cloud HSM constraints that affect even certificate issuance, where transaction rate and latency matter alongside maximum message size. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/Vflz5wGfCobnvCmgPCwxztgmJSk))

**Outcome in the digest.** Several participants supported offering both direct and prehashed modes, but the digest records no LAMPS decision.

**For adopters.**

- Can an existing digest-only signing workflow be reused? Participants ask where hashing occurs and how the verifier learns whether the signer processed a digest or the full message. (new)

#### [Using Kyber with HPKE for certificate management](https://mailarchive.ietf.org/arch/msg/cfrg/zTnaLhO5N7ipvPyJ8lmV7Iic9RU)
cfrg · 2022-11-24 to 2022-11-29 · 28 messages · 12 participants

**The opening message.** A participant working on CMPv3 asks whether implementing HPKE now would later provide Kyber-based protection for certificate-management messages. The question covers both ordinary and authenticated encapsulation, as well as the expected specification timeline.

**Main positions.**

- Respondents say Kyber fits HPKE’s base operations, but the authenticated Kyber exchange cited in the opening requires two messages. HPKE’s authenticated interface assumes a non-interactive operation.
- Some propose adding a signature. The requester explains that a client renewing or revoking a KEM certificate may have no signing credential and can tolerate an additional round trip.

**Stand-out messages.**

- The requester distinguishes authenticating a renewal request from proving possession of a key and suggests that infrequent certificate operations could bear the extra exchange. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/HRSECdaLTzD2Y6f6LEF6669xGQc))
- An implementer reports prototyping Kyber with HPKE’s base interface and identifies seed-based key generation and public-key serialization as details that a specification should settle. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/p8ojH_vcPi711xtM9gwPv9u9Vlg))

**Outcome in the thread.** The requester accepted that HPKE would not supply the desired interactive authentication and said a design would be brought to LAMPS.

**For adopters.**

- Does encapsulating to a recipient’s Kyber key authenticate the sender? Respondents say a client with only a Kyber credential needs an interactive exchange for the authentication discussed here. (MC35)

#### [Naming the proposed PQC transition working group](https://mailarchive.ietf.org/arch/msg/pqc/sxgI-MZesqvCrOx8KjGH5RVO1hY)
pqc · 2022-11-22 to 2022-11-27 · 22 messages · 16 participants

**The opening message.** Following mailing-list and IETF 115 discussions of the charter, the proposer identifies the working group’s name as the remaining choice before advancing it. The message asks for objections to SEPP, short for Supporting Evolution to PQC-enabled Protocols.

**Main positions.**

- Several participants want *PQ* visible in the abbreviation so people can find the group. Suggestions include PQUIP for Post-Quantum Use in Protocols and PQT for Post Quantum Transition.
- Some favor a pronounceable name that sounds like *PQC*. Others say that resemblance would make spoken references ambiguous, or prefer a shorter name that describes the transition directly.

**Stand-out messages.**

- A participant proposes PQSIE as a name pronounced like *PQC* and invites alternatives that preserve the sound. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/7g-EKnnd46VQw-KnYOh2KSEz9ik))
- A participant identifies a specific collision with SEPP, saying it already denotes the Security Edge Protection Proxy in 5G. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/LWAbYW6vljj2FK_8lA6__yhfx2A))

**Outcome in the thread.** The thread ends with further suggestions and no announced choice.

**For adopters.**

- How would someone looking for protocol-transition work distinguish the group from the broader subject or a 5G component? Participants cite searchability and spoken ambiguity as reasons for their preferences. (new)

#### [Dilithium identifiers by security level in draft-ietf-lamps-dilithium-certificates](https://mailarchive.ietf.org/arch/msg/spasm/SNCDfi9N1XvoC4SAV8vYMVccVvs)
spasm · 2022-11-19 to 2022-11-28 · 34 messages · 16 participants

**The opening message.** A participant defining composite algorithm pairs asks which Dilithium identifiers the certificate draft will register. The message asks how its signature and public-key identifiers relate and whether each security level will have its own OID.

**Main positions.**

- Participants favor a distinct OID for each level, citing implementation problems with earlier identifiers that required a separate parameter to identify the algorithm.
- Some want a simple private-key format without an optional public-key copy. Others say that deriving the public key requires computation and that an application cannot assume its crypto module exposes that operation.
- Storing only a seed appeals to participants concerned about scarce secure storage. Others question support for seed expansion across implementations and the cost of doing it when signing.

**Stand-out messages.**

- A participant corrects a reading of the Round 3 specification: the overview omits compression, while the detailed algorithm splits a value between the two keys. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/tI3KkQ81LODwSDO6aIzHbbQILyE))
- An implementer reports that signing from a seed slowed the reference implementation on one laptop by 18%, 14% and 10% for levels 2, 3 and 5, respectively. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/avbI8oiH_8i8BQvOJ95eXFikykA))

**Outcome in the thread.** A participant confirmed plans for NIST to assign per-level OIDs, while the private-key format remained unsettled.

**For adopters.**

- Can software recover the public key by copying bytes from the private key? Participants distinguish deriving the key from finding it already stored in full. (new)

#### [Proposed working group for PQC transition guidance at IETF 115](https://mailarchive.ietf.org/arch/msg/pqc/FdsciCPx5lmkkUFtz7D9poObTFY)
pqc · 2022-10-29 to 2022-11-07 · 53 messages · 22 participants

**The opening message.** The area directors seek feedback on a working group that would share operational experience and publish guidance for teams adapting IETF protocols to PQC. They invite discussion of the charter and next steps at an IETF 115 side meeting.

**Main positions.**

- Supporters want scheduled meetings where implementers and protocol groups can compare deployment experience, settle terminology and document lessons that apply across protocols.
- Skeptics say the mailing list and existing guidance already cover discussion. Some would prioritize protocols lacking a maintenance group. Respondents point out that DNSSEC has a home in DNSOP, while SSH lacks one.
- The proposer places protocol changes with the responsible groups and leaves assessment of cryptographic mechanisms outside the proposed charter.

**Stand-out messages.**

- A participant argues that another publication effort would draw people away from migration work and asks for attention to SSH and DNSSEC. (4 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/DW2nSxCAERDh2r4acPGnQE_yyns))
- The proposer explains that a DNSSEC design choice could merit discussion if other groups faced it too, with shared lessons potentially becoming an informational RFC. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/pqc/KDxChpr0TSNOl14dbvGF9eh1jZ8))

**Outcome in the digest.** The proposer reported charter edits in response to feedback, but the digest records no decision to establish the group.

**For adopters.**

- Where should deployers bring an issue that affects several protocols? The proposer envisages a shared venue for operational experience, with each protocol’s group handling its specification changes. (new)

#### [Incompatible key encodings in post-quantum signature drafts](https://mailarchive.ietf.org/arch/msg/spasm/KFnN8830v9WNHhDN6t9YO2BMfWY)
spasm · 2022-09-28 to 2022-09-30 · 22 messages · 13 participants

**The opening message.** An implementer testing Dilithium, Falcon and SPHINCS+ across vendors reports finding incompatible ASN.1 encodings for Dilithium keys. The implementer asks the draft authors to agree on a common format so that vendors can exchange keys without supporting several representations.

**Main positions.**

- Several participants favor carrying the byte string already used by Dilithium implementations. They argue that splitting it into fields adds parsing and repacking work.
- Some participants favor storing a short seed where storage or bandwidth is scarce. Others point out that storing the expanded private key saves the recipient the cost of regenerating it.

**Stand-out messages.**

- A participant traces both the packed private key and the 32-byte seed to the Dilithium specification and explains how the packed form matches the test vectors. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/LiWdwXMzH7hgRGsz0UYW7ZpWNpI))
- The implementer reports changing a public-key encoding from OCTET STRING to BIT STRING for compatibility, then encountering implementations that split the key into fields. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/aCXjmh1GmfK4UqcF1qZdr91qHHc))

**Outcome in the thread.** A participant reports a fix in the revised Dilithium X.509 draft, but the thread records no agreement on a common format across drafts.

**For adopters.**

- Can two products that support Dilithium import each other’s keys? The implementer found that even the choice of ASN.1 wrapper mattered. (new)

#### [Why SPHINCS+, Dilithium and Falcon use keyed message digests](https://mailarchive.ietf.org/arch/msg/pqc/cOXzXPNQmUaTKmXUO_Zlfkos_zA)
pqc, cfrg · 2022-09-18 to 2022-09-28 · 28 messages · 17 participants

**The opening message.** A participant asks what security properties the keyed digests in the three signature schemes provide. The practical question is whether a caller can send a short digest to a cryptographic module when the message is too large to transfer conveniently.

**Main positions.**

- Some participants argue that external pre-hashing makes the signature depend on the collision resistance of the chosen hash. Others consider that acceptable with a suitable hash and the scheme’s internal signing procedure intact.
- Several participants favor signing a short, protocol-defined structure containing the digest and relevant context. They caution that moving an internal randomized step outside the signer poses a different risk.

**Stand-out messages.**

- A participant explains that SPHINCS+ uses random input to resist collisions and public-key input to limit the advantage of attacking many keys at once. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/bgljO-JEBSA0ViY7_xkmgs2pptQ))
- Another explains why Falcon salts its input. Different floating-point implementations could otherwise produce distinct signatures for the same input and key, potentially exposing the key. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/pqc/XTJhMTUCL6z5rMr864rG2j5z6_w))

**Outcome in the digest.** The opening poster favors protocol-defined envelopes in a personal summary, and the discussion ends without a common recommendation.

**For adopters.**

- When a smartcard signs a large file, what exactly does it receive? Participants distinguish signing a manifest containing the file digest from delegating the signer’s internal hashing step to the caller. (new)

#### [Security priorities for post-quantum key exchange in TLS](https://mailarchive.ietf.org/arch/msg/tls/2gexNJMGsxeK7e0D3S7SoR3nHHk)
tls · 2022-08-05 to 2022-08-10 · 35 messages · 12 participants

**The opening message.** A participant proposes targeting a confidentiality standard by 2025 and broader quantum protection before 2030. The proposal would protect the initial key exchange and carry its contribution into later rekeying, while deferring work on signatures.

**Main positions.**

- Some participants agree that recorded traffic makes confidentiality the first priority. One objects that even 2025 could be too late for data being sent today that must remain secret for a decade.
- Several favor hybrid key exchange while experience with newer algorithms grows. Participants disagree over how much the failures of individual candidates should affect confidence in Kyber.
- Some distinguish schemes that force a quantum attacker to repeat expensive work for each exchange. Others question whether that property is precise or useful enough to guide deployment.

**Stand-out messages.**

- A participant illustrates the repeated-work distinction with password protocols. In one case, a costly computation tests one password guess for one exchange. In another, it can compromise a whole parameter set. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/avrd2-Y7vHL_aEx_SmbFZn-McuY))
- Another argues for testing hybrid deployments and assessing each algorithm on its own research and implementation history. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/YYfC7P0m6o98Jflz2jJ2mG65w40))

**Outcome in the digest.** The digest records no agreed timeline or TLS design.

**For adopters.**

- Should signatures and key exchange follow the same schedule? Participants give recorded traffic a distinct urgency because its confidentiality may need to outlast the migration. (MC12)

#### [Where Kyber can replace DH in key agreement](https://mailarchive.ietf.org/arch/msg/cfrg/nnk4ysjiNn4MOUhszKVVwDOYf5s)
cfrg · 2022-08-02 to 2022-08-05 · 20 messages · 10 participants

**The opening message.** A participant asks whether a format for stored data can add Kyber’s shared secret to a KDF that already takes a per-message salt and an ECDH result. The poster asks which constraints of Kyber’s interface the proposal might overlook.

**Main positions.**

- Participants say an ephemeral TLS exchange can use a client public key followed by a server encapsulation. They caution that protocols that also use DH for authentication can depend on operations that Kyber does not provide.
- Some participants see little need for extra processing of a particular KEM’s output. Others argue that a protocol supporting several KEMs or needing keys of different lengths still has a use for a KDF.

**Stand-out messages.**

- A participant uses OPTLS to show where direct substitution fails. Its server authenticates using a long-term DH secret and the client’s public value. Reproducing that step with a KEM changes the message flow. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/rG2ReOSbnXoDLXyfHIPY_XgymOI))
- Another explains that Kyber’s encapsulation interface returns a shared secret to the caller and provides no input for a caller-chosen key to wrap. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/IT8scR4At7xA6UYFD3qsGjstyI8))

**Outcome in the thread.** The thread ends without a decision on the proposed stored-data format.

**For adopters.**

- What does the existing protocol use DH for? Participants say the answer changes the migration work, particularly when DH also authenticates a peer. (MC30)

#### [Adoption call for draft-prorock-cose-post-quantum-signatures](https://mailarchive.ietf.org/arch/msg/cose/q4As8V_y9TEKfJS4BLA9iOEDSts)
cose · 2022-07-28 to 2022-08-12 · 22 messages · 13 participants

**The opening message.** A COSE co-chair opens a two-week call to adopt draft-prorock-cose-post-quantum-signatures as a working group document. The chair invites support and objections through August 11.

**Main positions.**

- Participants support taking on the draft. A concern is whether the references are stable enough for publication, and an editor proposes advancing the text while waiting for NIST to finalize parameters.
- Some favor provisional code points so implementers can experiment against a common draft. Another asks how those implementations would be distinguished if the parameters change.
- Participants suggest revising the title so readers can see that the draft covers both JOSE and COSE.

**Stand-out messages.**

- A participant proposes a stable implementation draft so experimenters can agree on encodings and avoid choosing unassigned code points independently. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/RtwoxYV1uHpZRAVmR_i1cKNMwTQ))
- The co-chair reports support without opposition and asks the editors to submit the first working group version. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/IGA7FZxc9RFa-ryuJ2qpxLMGMbQ))

**Outcome in the thread.** The COSE co-chair declares the draft adopted, and an editor agrees to prepare the working group version.

**For adopters.**

- Can an experimental implementation keep its code point if parameters change? A participant says a fresh code point may be needed if older implementations cannot all be located and updated. (new)

#### [Key types and parameter sets in draft-prorock-cose-post-quantum-signatures](https://mailarchive.ietf.org/arch/msg/cose/71Hrxanri6c8xe0TUfN1dXEuRXM)
cose · 2022-07-06 to 2022-07-12 · 22 messages · 6 participants

**The opening message.** A reviewer objects to grouping diverse algorithms under the proposed `PQK` key type and treating incompatible signature variants as settings of one algorithm. The reviewer suggests a byte-string key format tied to a specific algorithm and argues that encryption has the more urgent migration timeline.

**Main positions.**

- Some implementers favor one key type per algorithm family so a platform can select the right cryptographic provider. Others say unrelated algorithms can share a byte-string format and parser if another field identifies the exact operation.
- Some favor assigning a separate key type to each exact configuration to reduce ambiguity. Others question how that fits existing software, which already consults a subtype or algorithm field.

**Stand-out messages.**

- An implementer describes decoding the key format first and selecting the subtype next. With an optional algorithm field and no subtype, the loader can be left unable to identify the key. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/SI3_leo7Tw8BaoemDxsev6SDPWA))
- Another implementer explains why family names matter to an application using typed key objects, even when the platform hides serialization details. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cose/1vSHtFN6DlM3sjUGUb8_0C09pa4))

**Outcome in the thread.** An editor promises revisions, but the thread records no choice of key type or parameter field.

**For adopters.**

- Is identifying a key as Dilithium enough to use it? The reviewer says Dilithium 2, 3 and 5 are incompatible even when their implementations share code. (new)

#### [Working group last call for draft-ietf-tls-hybrid-design](https://mailarchive.ietf.org/arch/msg/tls/9U8S7_CtCkceeuzmwOCTjMOrUf4)
tls · 2022-04-27 to 2022-08-30 · 41 messages · 17 participants

**The opening message.** The TLS chairs open a working group last call on the hybrid key-exchange design through May 13. They propose holding the draft after review and allocating code points once suitable algorithms are available for consideration.

**Main positions.**

- Some reviewers favor treating each hybrid as one named group and passing the concatenated secret into the existing TLS key schedule. Others consider the review premature while duplicate key shares, compression and handshake retries remain under discussion.
- Some favor a single widely supported hybrid to simplify negotiation. Others want several pairings to accommodate packet-size limits, existing hardware and requirements for FIPS validation of both components.

**Stand-out messages.**

- A participant describes a handshake in which both peers advertise hybrid support but complete a classical exchange because the client sends only a classical share and the server accepts it. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/5NmkfA1NU3iHc7g1U36slAg1swE))
- An implementer reports testing X25519 with both Kyber512 and Kyber768 because the larger pairing caused fragmentation in cases where the smaller one did not. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/tls/JJe9fwFbeof_uN-qmZQ_bOeYDvM))
- A chair reports that the draft will stay in the working group pending remaining work, including code-point allocation. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/0SGjtyZ-L3FBnaPN7scLGbAdhWI))

**Outcome in the thread.** The chairs retain the draft in the working group, and the later discussion records no final choice of pairings.

**For adopters.**

- Which group did the connection actually negotiate? A participant shows how mutual support for a hybrid can still produce a classical handshake. (MC19)

#### [Who sets the verification rule for composite signatures?](https://mailarchive.ietf.org/arch/msg/spasm/iZJDuH4kMQj7_9gMHOI_LDSJYHM)
spasm · 2022-04-22 to 2022-05-04 · 29 messages · 12 participants

**The opening message.** A participant questions whether a composite signature should tell the verifier to accept one, all or a threshold of its components. The proposal is to sign the same content with two keys and leave acceptance to the verifier’s policy.

**Main positions.**

- Some participants say relying parties should decide which algorithms they trust. Others argue that a certificate holder needs a way to limit which combinations can authorize a signature attributed to them.
- Some see accepting either signature as a way to phase in new algorithms. Others point out that an older verifier may reject the composite identifier before it examines either signature.

**Stand-out messages.**

- A participant argues that a holder who requires both signatures needs to be able to express that restriction, since accepting either component could expose the holder to forgery if one weakens. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/sy16qVgrZ6_GjTPAi9jNhuu6WFI))
- Another asks how a bootloader verifying signed firmware could negotiate formats with the signer. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/_CUcyzsrAvBLPRuQ5e0gOVybOnI))
- A draft editor proposes dropping the mode that lets signers omit components and asks separately whether verifiers need an encoded threshold. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/rwUzE1OAmzeaf4NfAg2SFNN0Rj0))

**Outcome in the thread.** The thread records no decision on where the verification rule belongs.

**For adopters.**

- Does adding a second signature preserve the stronger algorithm’s protection? Participants say the answer depends on how many signatures the verifier requires. (MC25)

#### [Signature key formats and algorithm identifiers in draft-prorock-cose-post-quantum-signatures](https://mailarchive.ietf.org/arch/msg/cose/KWJjO_XSkGrg-5iB4-N2GAnHfVg)
cose · 2022-03-08 to 2022-03-20 · 47 messages · 10 participants

**The opening message.** A reviewer asks why the draft does not reuse OKP for the byte-string keys of Dilithium, Falcon and SPHINCS+. The reviewer also asks how to identify variants without creating ambiguity or permitting a key to be used with the wrong algorithm.

**Main positions.**

- Some participants favor reusing OKP because the key bytes fit its format. Implementers counter that existing software uses the key-type field to choose a library or construct a platform-specific key object.
- Several want an algorithm identifier that specifies a complete, tested parameter set. They disagree about whether the key must carry that identifier when the signed message already supplies it.

**Stand-out messages.**

- The participant who designed `kty` explains that it tells a decoder how to read the key fields. Determining how to use the key also requires the algorithm identifier. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/DQzYcXlVKS633EJvnIau5sFIWW0))
- A draft author illustrates an alternative with different key types for lattice-based and hash-based signatures, and a separate identifier for the precise algorithm and parameters. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cose/2HkebUUO1RH_6dPsZQfUA2Gxq1g))

**Outcome in the thread.** The editors report opening an issue on key types, and participants support registering intended parameter combinations without settling the key format.

**For adopters.**

- Does a recognized key format tell a verifier which signature operation to run? Participants point out that different algorithms can use keys with the same layout. (new)

#### [Hybrid cryptography and certificate validation during PQC migration](https://mailarchive.ietf.org/arch/msg/cfrg/fhaid7v_6CSNE613QvFjKEuFApE)
cfrg · 2021-11-12 to 2021-12-17 · 56 messages · 19 participants

**The opening message.** A participant favors certificates carrying multiple signatures and questions whether separate classical and post-quantum certificates would simplify validation. The poster asks how older clients would handle either arrangement and anticipates mistakes when software must check two chains together.

**Main positions.**

- Some participants favor retaining ECC alongside newer algorithms to protect against a classical break or an implementation flaw. Others argue that the added complexity offers little benefit if a future quantum computer breaks the classical component and the PQ component also fails.
- Some prefer separate certificate chains so clients can request the protection they need. Others favor checking both signatures in one verification operation to reduce the chance that a client accepts only one chain.

**Stand-out messages.**

- A participant compares the changes needed in new clients. A composite requires support for a new signature scheme, while separate certificates require logic to validate the two together. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/GER1s8_hpoF5Pdz_Qs_XRDcTM6o))
- Another describes keeping classical keys in an HSM while adding PQ keys in software. In that scenario, the participant argues, an attacker would need access to the software keys today as well as a future quantum capability. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/cfrg/7a22v8GW7vy6WNPc45w5NtPkQ-A))

**Outcome in the digest.** The thread ends without a CFRG recommendation on hybrid use or certificate design.

**For adopters.**

- When is hybrid worth its cost? Participants give different answers depending on the threat to recorded traffic, confidence in the new implementation and where the keys are held. (MC26)

#### [Denial-of-service protection for post-quantum IKEv2 exchanges](https://mailarchive.ietf.org/arch/msg/ipsec/iA8wPqcxyxsH5hcEgqj7EbHB2rs)
ipsec · 2021-10-18 to 2021-11-12 · 21 messages · 10 participants

**The opening message.** The posters raise concerns about gateway resources consumed by large IKEv2 exchanges before peer authentication. They propose combining SNTRUP761 and X25519 in the initial exchange and reserving larger exchanges for authenticated peers, while protecting the handshake against an active quantum attacker.

**Main positions.**

- The posters argue that cookies and puzzles impose a cost per connection while several large exchanges can take place within one connection. Others reply that responders can limit the number and types of exchanges through negotiation and local policy.
- Some participants question how large keys would perform on lossy links. Others discuss retrying only missing fragments or switching the subsequent IKE exchanges to TCP.

**Stand-out messages.**

- A participant explains that the negotiated methods must be distinct and that the responder can decline costly combinations. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ipsec/JUErEkBBFlzwFnz8f4Td2kCJiWs))
- Another clarifies that the multiple-exchange draft retains a 64 KB limit and that a separate draft addresses larger payloads. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ipsec/G0ItTnE6yCtkhPzcBfm-nKtWork))
- An implementer describes configurable thresholds for issuing cookies and puzzles and reports having done no puzzle interoperability test with the other implementer. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/YMDC7pUX-mzFdWTV2UF_nRzL1mQ))

**Outcome in the digest.** Two implementers report puzzle support without interoperability testing between them, and the digest records no decision on the proposed hybrid exchange.

**For adopters.**

- When will a gateway actually issue a puzzle? Implementers describe operator settings and load thresholds that determine whether support is active. (MC19)

#### [Proposed IETF working group for PQC updates to existing protocols](https://mailarchive.ietf.org/arch/msg/saag/oHqit0O7N7uhucuDAMwWgRPWqIc)
saag · 2021-07-28 to 2022-03-29 · 25 messages · 9 participants

**The opening message.** A participant asks what commitment the proposed charter expects from PQC collaborators and what its exclusion of new methods covers. The poster suggests explicitly grounding the work in future NIST or international PQ standards.

**Main positions.**

- Some participants see a role for a group that updates protocols lacking an active working group, with SSH suggested as a first candidate. Others want specific work identified before a group is formed.
- Participants argue that existing protocol groups should retain responsibility where they have the expertise. Several favor a shared activity list or mailing list to identify gaps across groups.

**Stand-out messages.**

- The charter editor reports changing the proposed name to PQC Agility WG and clarifying that the work concerns changes to IETF protocols, registries and code points. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/idQm9MlI9IdJJ_WgnyBR8iudTk0))
- The editor later reports that progress depends on identifying initial milestones for protocols needing PQC work and lacking an existing group to do it. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/X6MPk-KXlKWyop_A4isAmD9YVFI))

**Outcome in the digest.** The group remains a proposal, and the thread closes with an unanswered question about who will handle SSH key exchange and authentication.

**For adopters.**

- Where should someone tracking SSH migration look for a specification? Participants distinguish an entry on the IETF activity list from a working group taking responsibility for the protocol. (new)

#### [Adoption request for draft-stebila-tls-hybrid-design on hybrid key exchange in TLS 1.3](https://mailarchive.ietf.org/arch/msg/tls/wEoPqEWR7PvFjNTFo_PqhL7K8cQ)
tls · 2020-02-12 to 2020-02-24 · 32 messages · 14 participants

**The opening message.** The authors ask the TLS working group to adopt their draft on combining classical and post-quantum key exchange. They say the revision incorporates feedback from two IETF meetings and subsequent discussion.

**Main positions.**

- Supporters argue that TLS can define how to negotiate and combine key exchanges before NIST selects algorithms. They cite experiments with candidates that have different performance characteristics.
- Some participants favor adoption but want publication to wait until NIST’s selections are known. Another opposes adoption for now, arguing that candidate sizes and added protocol complexity could affect the design.

**Stand-out messages.**

- One reviewer favors letting each combination specify its encoding, since fixed-length and variable-length key shares have different needs. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/81NtZA8xME2Jpf3eXw3VCa8BIO4))
- After reviewing a TLS experiment, a participant accepts starting the work but questions whether results for two candidates justify publishing a framework for the others. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/tls/hX5Ei2x1zxbtdzai99D-kXMHtTE))

**Outcome in the thread.** The thread ends without a stated adoption decision.

**For adopters.**

- Would hybrid exchange still serve a purpose after NIST selection? Participants weigh the cost of keeping a classical exchange against the protection it might provide if a new algorithm proves weak. (MC26)

#### [Returning composite signature work to LAMPS](https://mailarchive.ietf.org/arch/msg/secdispatch/xoMVUyGYqNIM3ghCUzbXGuFIguQ)
secdispatch · 2020-01-16 to 2020-01-23 · 24 messages · 10 participants

**The opening message.** A draft author asks whether there is enough interest to continue work on composite signatures and whether SecDispatch is assigning it back to LAMPS. The authors offer to simplify draft-ounsworth-pq-composite-sigs to fit that group’s scope.

**Main positions.**

- Supporters want an open format in time for hardware development and testing between vendors. They argue that the format can carry algorithms whose parameters are specified separately.
- An opponent favors waiting for more experience with the algorithms, citing the risk of adding failure modes to certificate-processing code.
- Participants differ on how much flexibility implementations need. Some favor one identifier per combination, while others want the format to identify each component.

**Stand-out messages.**

- A draft author explains that the proposed ASN.1 structures carry lists of public keys, algorithm identifiers and signature values. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/5Wa47aQ9N-k-LO_Xtf49_3kDvaY))
- A participant reports that several implementations of hybrid certificates already exist and cannot interoperate. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/2KsX7JMjIUusF38OStbA-HUIRWo))

**Outcome in the thread.** A draft author says work will continue with vendors interested in testing, but the thread records no assignment to LAMPS.

**For adopters.**

- Can an existing client verify a certificate if it recognizes one component signature? Participants point out that a client may reject the composite signature’s outer algorithm identifier. (new)

#### [Adoption call for draft-mu-curdle-ssh-xmss on XMSS keys in SSH](https://mailarchive.ietf.org/arch/msg/curdle/Jqr4WDz67EanVCzAs_kiS2KTHow)
curdle · 2019-11-20 to 2019-12-06 · 20 messages · 10 participants

**The opening message.** The chairs open an adoption call for a draft specifying XMSS public key algorithms for SSH. They request support or objections by December 5.

**Main positions.**

- Supporters cite existing OpenSSH implementation work. One proposes stronger guidance on managing signing state and suggests including LMS.
- Opponents argue that short, frequent sessions, concurrent use of a key and restoration from backup make signing state difficult to manage safely. One favors limiting these signatures to tightly controlled uses such as code signing.
- A participant proposes keeping the key and its state on a dedicated device. Others question whether clients could verify that safeguard or whether a suitable device was available.

**Stand-out messages.**

- One participant illustrates how quickly sessions accumulate when Git opens a connection per command or a file-transfer client opens one per file. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/curdle/VHqHLyLP17iH2KfwQylkwikpNFI))
- The chairs ask implementers which code point they use so that a future allocation can avoid a collision. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/curdle/-B5xEQ5GfmuFK9nT0I5L8A5r1No))

**Outcome in the thread.** The chairs report substantial opposition and say the working group appears to favor leaving the work outside the group.

**For adopters.**

- Would changing SSH authentication protect sessions recorded today? Participants distinguish the lifetime of an authorization decision from the confidentiality of captured traffic. (MC12)

#### [A problem statement for post-quantum PKI using multiple algorithms](https://mailarchive.ietf.org/arch/msg/secdispatch/bShD4lyu_cgiS6LeBemGKb8_ZCQ)
secdispatch · 2019-09-11 to 2019-12-08 · 49 messages · 19 participants

**The opening message.** The sender brings a PKI problem statement to SecDispatch after discussion in LAMPS. They say choosing an approach may require changes beyond PKIX and input from several working groups.

**Main positions.**

- Some participants want a migration path for existing X.509 deployments. They cite long-lived devices, the time needed to distribute a root certificate and the need for clients, servers and CAs to coordinate.
- Others question whether X.509 should carry multiple keys or signatures, particularly while NIST parameters remain unsettled. The draft author argues that work on a container can proceed independently of the encodings it carries.

**Stand-out messages.**

- A participant reports that customers deploying devices with 20-year lifetimes are already asking for post-quantum protection with minimal code changes. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/GS6wDRk-zKEI2BZ58ZPUmvfeV74))
- The author reports revising draft-pq-pkix-problem-statement to clarify that the composite format could also serve protocols that represent keys and signatures as octet strings. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/secdispatch/ew1aIPjHCVPWCTnjLse3yNmemqE))

**Outcome in the digest.** The author reports a revision, and the thread ends with terminology still under discussion and no approach selected.

**For adopters.**

- Can a firmware update move a vehicle controller to a new algorithm family? Participants cite limits on memory, bandwidth and hardware acceleration that an update alone may leave unresolved. (MC30)

#### [Fault attacks and key-generation costs for LMS signature trees](https://mailarchive.ietf.org/arch/msg/spasm/oi_5JmwVB6wnwG4UGpXqCQjDjKE)
spasm · 2019-03-26 to 2019-04-12 · 23 messages · 7 participants

**The opening message.** A participant shares the attack paper mentioned at a meeting. They also cite an LMS draft timing of 1.5 hours to generate a single tree of height 25, with capacity for 2²⁵ signatures.

**Main positions.**

- One participant favors a single tree when key generation can take hours, citing the paper’s fault attack on multi-level signing.
- Others argue that memory limits and the time available for a key-generation ceremony can favor multiple levels. They also describe ways to check signing computations for faults.

**Stand-out messages.**

- A participant clarifies that the 1.5-hour measurement used 15 cores and a parameter choice favoring shorter signatures at the cost of slower key generation. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/spasm/0N2czE66zORpOooIdiZZvqIpVO0))
- Another explains that a two-level signer can keep one subtree at a time and defer generating later subtrees. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/spasm/39cv1eXvgPHoWMMa-CpIdJn_C90))

**Outcome in the thread.** Several participants object to recommending single-level trees on the strength of the attack, and no draft change is reported.

**For adopters.**

- Does a signer with limited memory have to rebuild the entire tree for every signature? Participants describe algorithms that retain part of the tree and precompute the next authentication path. (new)

#### [Registration and recommendation of national cryptographic profiles](https://mailarchive.ietf.org/arch/msg/saag/191HsyL9q2SajgnhK2MGBi6GG9M)
saag · 2018-10-02 to 2018-10-04 · 27 messages · 11 participants

**The opening message.** A participant describes a change to TLS cipher-suite registration that allows a documented suite to receive an identifier without a published RFC. They point to a separate registry column indicating recommendation status.

**Main positions.**

- Some participants favor assigning identifiers to publicly documented national algorithms so implementations can interoperate without claiming unassigned values.
- Others want recommendations for whole suites to receive IETF review and question when externally defined profiles merit RFC publication. Participants distinguish the review needed for an identifier from the review needed for a recommendation.

**Stand-out messages.**

- An area director, speaking individually, explains why assigning a documented suite a code point can be preferable to uncoordinated use even when experts doubt the suite. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/saag/9VONQpaTXj3pMfEVk33xLE9NoUo))
- A participant cites RFC 8447 to explain that a positive recommendation requires Standards Action, while an N can reflect limited applicability or lack of IETF consensus review. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/saag/1hTAMixORGRa5L-F3NBiBJq4zQM))

**Outcome in the thread.** The final reply clarifies that an Internet-Draft can satisfy the TLS registry’s specification requirement, and the thread records no new policy on national profiles.

**For adopters.**

- What does a TLS registry entry say about deployment? Participants distinguish having an identifier, receiving an affirmative recommendation and being appropriate for a particular use. (new)

#### [Carrying post-quantum key exchange data in IKEv2](https://mailarchive.ietf.org/arch/msg/ipsec/Ek1u_UXROwi6YXrfMoLzz4_54to)
ipsec · 2017-08-03 to 2017-09-29 · 34 messages · 9 participants

**The opening message.** The sender proposes amending draft-tjhai-ipsecme-hybrid-qske-ikev2 to carry post-quantum key exchange data in IKE_SA_INIT, with optional fragmentation. The stated aim is to protect the following IKE_AUTH exchange against later decryption of a recording.

**Main positions.**

- Proponents favor negotiating support before sending a large key share. Others favor an intermediate exchange that can use existing fragmentation, while critics of that alternative point to extra round trips during tunnel setup.
- Some participants question the size and complexity of retaining classical DH alongside one or more new exchanges. Supporters want to preserve the protection they already attribute to IKE while confidence in the new algorithms develops.

**Stand-out messages.**

- A reviewer asks why the new exchange supplements DH and suggests a fragmentation mechanism that could also carry other large initial payloads. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/3vfKEWwWKVCK6PaLr7o_lyFbzGs))
- A participant sketches an exchange between IKE_SA_INIT and IKE_AUTH that would carry fragmented data before authentication. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/5885Tavv9NmN4h4D3kuSl-2y_KU))

**Outcome in the digest.** The thread ends with payload sizes and fragmentation still under discussion and no design selected.

**For adopters.**

- Does protecting a recorded exchange also authenticate the peer against a future active attacker? The proponents explicitly limit their claim to protection against passive collection. (new)

#### [Mixing a preshared key into IKEv2 derivation and authentication keys](https://mailarchive.ietf.org/arch/msg/ipsec/JjTUh632CQyZNPq6kI8JTchfmQE)
ipsec · 2017-03-30 to 2017-04-13 · 38 messages · 6 participants

**The opening message.** The sender proposes mixing a PPK into SK_d, SK_pi and SK_pr. They say this would protect Child SAs and the IKE SA after rekeying, while making mismatched PPKs fail during authentication.

**Main positions.**

- Some participants want a PPK mismatch to produce the ordinary authentication failure so observers learn little about its cause. Others want enough diagnostic information for operators to fix a mismatch without disabling PPK use.
- Participants propose signaling support early and sending the key identifier in IKE_AUTH. They differ on whether a responder must first have keys for every possible peer and how much information the identifier should reveal.

**Stand-out messages.**

- A draft author identifies a timing problem for incremental rollout. The initiator must calculate AUTH before the existing notification tells it whether the responder supports PPKs. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/FJc8IxGaMhtUngJPQsHGczCft7M))
- The author describes an intermediate configuration in which upgraded peers can use PPKs and still communicate with peers at the preceding rollout stage. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/U_rQXdZsR17Xn0CPP3E5cBex8Ow))

**Outcome in the thread.** The draft author reports preparing updates, and discussion ends on representing configured PPK values without a stated final decision.

**For adopters.**

- Must every peer switch at once? Participants describe installing keys, allowing their use and then requiring them, with different provisioning needs for a gateway and a remote client. (MC22)

#### [Preshared key placement and identity protection in quantum-resistant IKEv2](https://mailarchive.ietf.org/arch/msg/ipsec/saNRET_aNkITI5jQ46pOI2e-WG0)
ipsec · 2016-12-06 to 2017-02-15 · 33 messages · 9 participants

**The opening message.** The sender reports that the working group agreed in Seoul to take up draft-fluhrer-qr-ikev2. They ask where to mix a preshared key into key derivation and whether the draft should address identity protection through pseudonyms.

**Main positions.**

- Some favor mixing the PPK into the initial SK_d so that both IPsec traffic and later IKE SAs benefit and the implementation can discard the PPK after negotiation. Changing only KEYMAT appeals to those chiefly concerned with IPsec traffic.
- Participants interested in anonymity discuss mapping pseudonyms to local identities. Others favor separate work, citing the management burden and the risk that a transmitted certificate could still identify the peer.

**Stand-out messages.**

- A participant proposes also mixing the PPK into the authentication keys so mismatched keys cause authentication to fail before peers establish unusable traffic keys. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/831VmU_S1ABAybT-Nj4gi3ZUBMc))
- Responding to the author’s informal summary, a participant questions whether the few responses establish consensus on key placement. (1 reply, [message](https://mailarchive.ietf.org/arch/msg/ipsec/UDrS8fl6Qfh5NqiUg8UN2JjXM6A))

**Outcome in the thread.** The author plans to revise the draft around initial SK_d mixing and defer anonymity, while another participant disputes that consensus on mixing has been established.

**For adopters.**

- Does rekeying protect identity information sent during the initial IKE exchange? The opening message says all three proposed placements leave that first exchange outside the PPK’s protection. (new)

#### [Requirements for near-term quantum resistance in IKE](https://mailarchive.ietf.org/arch/msg/ipsec/eYVC9f0Rjhz5hN7B9dqGPUq0BbQ)
ipsec · 2016-08-11 to 2016-11-15 · 20 messages · 9 participants

**The opening message.** The sender reports that quantum resistance became a work item in Berlin and asks what an interim solution must protect. They propose an option for deployments able to distribute secrets while a longer-term replacement for (EC)DH is investigated.

**Main positions.**

- Participants favor preserving existing IKE security and limiting implementation changes. They differ over whether protecting IPsec traffic is enough or whether IKE messages and the ability to link sessions also matter.
- Some worry that sharing a PPK across a group could repeat earlier authentication problems. Others answer that ordinary IKEv2 authentication would remain in place, while acknowledging the loss of added protection if the group key becomes known.

**Stand-out messages.**

- A draft author summarizes differing requirements for traffic protection, identity privacy and key management, and reports updating the draft. (2 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/jbiaTs9H0XRosk8fm8L-OM1jwsI))
- A participant argues that mixing the PPK into SK_d once would let an implementation clear the PPK from memory sooner. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/ipsec/vVxuy2M8b_NP893bpd5O--zEcwA))

**Outcome in the digest.** A revised draft is reported, and discussion continues over where to incorporate the PPK without a final choice.

**For adopters.**

- Does a shared PPK replace each peer’s authentication credential? Participants describe it as an additional input and explain how exposing it could affect everyone who shares it. (new)

#### [Deployment guidance for draft-irtf-cfrg-xmss-hash-based-signatures](https://mailarchive.ietf.org/arch/msg/cfrg/zK6KYJ8FvhtikeSWBAJ9woQXQI0)
cfrg · 2016-07-06 to 2016-09-07 · 22 messages · 8 participants

**The opening message.** An Internet-Draft announcement introduces a revision of the XMSS specification. It describes WOTS+ as the one-time signature scheme underlying both the single-tree and multi-tree variants.

**Main positions.**

- Some participants want a common caution for CFRG’s post-quantum drafts because deployment experience is limited and publication may encourage early reliance.
- Others want the guidance to distinguish confidence in XMSS’s cryptography from confidence in its operation. They identify preventing reuse of secret key state as the specific challenge for implementers.

**Stand-out messages.**

- One participant argues that confidence in the scheme does not establish that new implementations are ready for widespread reliance. (3 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/0D80314tU8Zc7mL7cy3qcxOtIoM))
- A draft author reports that two updated reference implementations were cross-checked and produced matching results. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/LfhCGdoDm3buXp9CtuqgM4kcOrw))
- The chairs circulate proposed language on experimentation, alongside an XMSS-specific warning that reusing secret key state voids its security guarantees. (0 replies, [message](https://mailarchive.ietf.org/arch/msg/cfrg/ylj_oymRltjWauEfkqTvJO5sMwM))

**Outcome in the thread.** The chairs request comments on the proposed wording, and the thread records no final decision.

**For adopters.**

- Do signatures and key exchange need the same deployment timetable? One participant argues that many online authorizations expire, while recorded ciphertext can retain its value to a future attacker. (MC12)
