# What the community research means for this project — December 15, 2026

Three research notes summarize 472 public discussions of post-quantum cryptography:

- [Hacker News threads](hacker-news-threads.md): 121 threads;
- [IETF mailing lists](ietf-mailing-lists.md): 167 threads;
- [NIST pqc-forum](nist-pqc-forum.md): 184 threads.

This note asks what in them should change what the project tells adopters. It compares the questions those threads raise with the project's guidance as it stood on December 15, 2026.

**The short answer.**
- In Claude's reading, most of the discussion is about the standards process: parameters, attacks on candidates, patents, and how drafts are worded. That matters to the people writing standards. For most adopters, its practical upshot is already in the misconceptions catalog.
- The useful part is eight topics where an adopter can go wrong and the project says little or nothing:
  - six are missing from the project, or nearly so;
  - two are facts the project already states, with no catalog entry for the mistaken belief people actually hold.
- Each topic below ends with a proposed change. None of them is made here.

## How this was done

- **Sources.** Each thread summary in the three notes ends with questions that matter to adopters: 613 in all. 335 are marked new to the [misconceptions catalog](misconceptions.md) (MC01–MC40), 211 match an entry, and 67 in the Hacker News note carry neither label.
- **Grouping.** Claude grouped the questions marked new by topic, and drew on the threads' other summaries where they bear on a topic. A topic was kept if it either recurred across threads or would cause an adopter a concrete failure: a key that can't be moved, a signature that doesn't verify, a silent fallback to classical cryptography, or a leaked key. That is a judgment, not a count.
- **Coverage.** For each topic, Claude searched the project's guidance for its terms and read the matching passages:
  - [SKILLS.md](../SKILLS.md) and the topic skills in [skills/](../skills/);
  - the [misconceptions catalog](misconceptions.md);
  - [procurement](procurement.md), [intelligence](intelligence.md) and [guidance](guidance.md);
  - the [prompt scripts](../prompt-scripts/) and the [confidence framework](../references/confidence-framework.md);
  - the [vendor questionnaires](../data/questionnaires/).
- **Limits.**
  - These are discussion sources. They show what was asked and argued, not how common a view is or which answer is correct.
  - Statements below are attributed to the participants, chairs or NIST representatives who made them, as the three notes summarize them. Each links to the thread; the linked note has the summary.
  - A catalog entry or skill change needs corrections from primary sources (the FIPS standards, SP 800-208, the RFCs) before it ships.
  - The comparison looked for omissions. It was not a review of whether existing guidance is correct.
  - No person has reviewed this note.

## Eight gaps

| # | Topic | What can go wrong | Project now |
|---|---|---|---|
| 1 | Private keys as seeds or expanded keys | A key can't move to new hardware | Not mentioned |
| 2 | Pure ML-DSA, HashML-DSA and signing a digest | Signatures don't verify, or the mode is ambiguous | Not mentioned |
| 3 | "Supports post-quantum" versus interoperating | Connections fall back to classical, or fail | Principle in MC19 and MC29; no specific failure modes |
| 4 | Code point, recommended, required | Registry status misread in purchasing | Not mentioned |
| 5 | Constant-time code and the processor | Timing leaks a key despite "constant-time" code | Mentioned in passing; nothing for buyers |
| 6 | Stateful signatures (LMS, XMSS) as a purchase | A replacement signer reuses one-time keys | Operational rule in SKILLS.md; nothing for buyers |
| 7 | "Elliptic curves are quantum-safe," or "another curve would be" | A migration to the wrong algorithm | Fact stated (MC01, MC07); no entry for the belief |
| 8 | "Rotate keys or renew certificates to protect recorded traffic" | Effort that doesn't protect what was recorded | Fact stated (MC16, `pqc-data-exposure`); no entry for the belief |

### 1. Private keys stored as seeds or expanded keys

**What can go wrong.** ML-KEM and ML-DSA private keys can be held as a short seed or as the larger expanded key derived from it. If the old device exports only the expanded key, and the new one imports only seeds, the key can't move that way. A vendor may also make keys deliberately non-exportable. Either way, migration means generating new keys, and reissuing certificates for any keys that were certified.

**What the threads show.**
- On the IETF LAMPS list, a chair reported consensus for transferring ML-DSA and ML-KEM private keys as seeds, leaving internal storage to implementations. Participants warned that a device keeping only the expanded key may be unable to produce the seed a transfer needs ([thread](https://mailarchive.ietf.org/arch/msg/spasm/vaAKtzW3BVHN8cm_JbwIaX-ypms)).
- In a later LAMPS thread, participants warned that an existing device might export only an expanded key, which makes the replacement device's import formats decisive ([thread](https://mailarchive.ietf.org/arch/msg/spasm/6iUmCadOg3PfGja7j26-MUXTUVk)).
- On the pqc-forum, NIST confirmed that properly generated seeds may move between modules, and said a separate module may generate the seed using an appropriate NIST-approved random bit generator ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/949fsZRC6Ik)).
- Participants in another pqc-forum thread said a successful seed check shows an imported key is consistent, but not that whoever generated the seed can be trusted ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/gaHWR-Fs3yQ)).

**Project now.** Nothing on private-key formats.

**Proposed change.** A vendor question (below), and a behavior case on choosing a hardware security module.

### 2. Pure ML-DSA, HashML-DSA and signing a digest

**What can go wrong.** Remote signing services and hardware security modules often receive a digest rather than the whole message. Three operations get confused:
- pure ML-DSA signing the application's digest as if it were the message;
- HashML-DSA, which prehashes with a specified hash function and encodes the result its own way;
- pure ML-DSA where the message representative (μ) is computed outside the module.

The first two produce signatures a verifier checks differently, so a verifier expecting one rejects the other. The third is meant to produce an ordinary pure ML-DSA signature.

**What the threads show.**
- On the pqc-forum, participants explained that signing a SHA-384 digest with ML-DSA-87 doesn't make it HashML-DSA-87. The two procedures encode their inputs differently, which matters for verification. An NSA representative answered that the module could keep SHA-384 ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/8v0mRwtgBaM)).
- In a thread on PKCS#7 and CMS, the final reply cited NIST confirmation that a module may accept the precomputed message representative. Whether applications should have direct access to that interface was left open ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/OyQw3YpSh-s)).
- On the IETF LAMPS list, respondents said the verifier must know what was hashed, and cautioned that signing a bare digest with pure ML-DSA loses the distinction between the two modes ([thread](https://mailarchive.ietf.org/arch/msg/spasm/RulUE3ODsmJKEt0B_4J0dvxsNTs)).
- Participants asked for test vectors covering nonempty contexts and pre-hash signing, because tests of a module's internal interface can bypass both ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/vybKwrXx53k)).

**Project now.** No mention of HashML-DSA, pre-hashing or context strings.

**Proposed change.** A vendor question; a check in `pqc-validate` on which signing mode, context and interface were tested; a behavior case.

### 3. "Supports post-quantum" versus interoperating

**What can go wrong.** Two products that each support post-quantum key exchange or signatures can still connect classically, or fail to connect.

**What the threads show.**
- **Mismatched hybrids.** On the SSH list, participants warned that a client and server supporting different hybrid exchanges could still negotiate a classical one ([thread](https://mailarchive.ietf.org/arch/msg/ssh/2nAOFvMCijCcRSaI0nK06k1jDFE)).
- **Server versus client authentication.** In the TLS ML-DSA last call, a test report found server authentication working on Windows while client keys held by the operating system lacked integration ([thread](https://mailarchive.ietf.org/arch/msg/tls/0aXUb2aovzclOBLvrHt64pn_KQg)).
- **Library support without protocol support.** A participant corrected an earlier claim: OpenSSL 3.5 lacked the TLS code points for SLH-DSA ([thread](https://mailarchive.ietf.org/arch/msg/tls/R8jw8Gh3_BGCpXwwFAyrs0YPfS4)).
- **Draft versus final.** Respondents said the code point assigned to the draft X25519+Kyber768 group (`0x6399`) couldn't be reused for final ML-KEM, which needs its own ([thread](https://mailarchive.ietf.org/arch/msg/tls/Yofcleqk6scxCOvwv2cwwKCdgUI)). It follows, from how TLS negotiates groups, that a product offering only the draft group and one offering only the final group share no hybrid group. They then connect with a classical group if both allow one, and otherwise fail. For signatures, NIST identified final FIPS 204 as the common reference for implementations ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/haG8Wlh2zPE)).
- **Legacy servers and middleboxes.** A tester reported problems with X25519MLKEM768 on one telecom network's legacy servers and middleboxes, and said the data couldn't show how common they are. The tester accepted a HelloRetryRequest, at the cost of an extra round trip, as the workaround for that network ([thread](https://mailarchive.ietf.org/arch/msg/tls/Pzdox1sDDG36q19PWDVPghsiyXA)).

**Project now.** The catalog states the principles:
- MC18 says updates help only where both ends support the new algorithm;
- MC19 says supported, configured and negotiated are different facts, and fallback to classical can happen;
- MC29 says some clients and middleboxes fail on larger handshakes, and the [canary runbook](../prompt-scripts/hybrid-kex-canary-runbook.md) tests for it.

None names the specific failure modes above: draft versus final code points, mismatched hybrids, client versus server authentication, library support without protocol support, or HelloRetryRequest as a workaround.

**Proposed change.** Add these failure modes to MC19 as examples; a vendor question on exact groups and code points; a check in `pqc-validate` that tests client authentication as well as server authentication.

### 4. Code point, recommended, required

**What can go wrong.** A purchaser reads an IANA registry entry's status as a requirement, or reads `Recommended=N` as "don't use it".

**What the threads show.**
- In October 2025, the TLS chairs concluded that the hybrid key-agreement draft should advance with all three of its registry entries, X25519MLKEM768 among them, keeping `Recommended=N`. Participants distinguished a judgment that a group is suitable for its purpose from a requirement that every implementation support it ([thread](https://mailarchive.ietf.org/arch/msg/tls/Yt4TwqAHamHSktChXbBggYjWods)).
- In May 2026, the working group agreed to change X25519MLKEM768 to `Recommended=Y`, and the area director started IETF last call ([thread](https://mailarchive.ietf.org/arch/msg/tls/mrOkZZ9tWur1dqUdhPNSjTbxNec)). The threads don't show the registry change itself.

So within eight months the chairs advanced text keeping X25519MLKEM768 at `N`, and the working group then agreed to change it to `Y`. Neither decision says whether a given product must support the group, and neither thread shows the registry as it stands now.

**Project now.** Nothing on registry status.

**Proposed change.** A catalog entry: what a code point, the Recommended column and a requirement each mean, with the current registry checked at the time of writing.

### 5. Constant-time code and the processor

**What can go wrong.** An implementation written to run in constant time can still leak secrets through timing, because of the compiler or the hardware.

**What the threads show.**
- After the Hertzbleed paper, participants said whether a constant-time implementation rules out remote timing leakage also depends on how the processor adjusts its clock speed ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/jAj_8Hreqc0)).
- After a timing vulnerability was reported in a Rust ML-DSA implementation, participants explained that a memory-safe language doesn't establish constant-time behavior; compiler settings and the target hardware still matter ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/4zmi10if7_k)).
- Participants distinguished three different requirements: timing independent of secrets, a known worst-case running time, and the same running time on every call ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/i38i7t950Cw)).

**Project now.** The [timeline](csa-pqc-timeline.md) records a 2023 CSA article noting that side channels matter, and the readiness data records one XMSS implementation's limits on constant-time testing. Nothing helps a buyer judge timing evidence for the build and processor they will actually run.

**Proposed change.** A vendor question. This matters most to device makers and buyers of hardware security modules; most organizations rely on their libraries' maintainers for it.

### 6. Stateful hash-based signatures as a purchase

**What can go wrong.** LMS and XMSS signers use each one-time key once. A replacement or restored signer that doesn't know which keys were used can reuse one, which breaks the scheme.

**What the threads show.**
- NIST identified the ability to maintain state securely between signatures as a condition for the uses it expected to approve ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/WN3MJoe1RKQ)).
- In a thread on key export under SP 800-208, participants treated safe recovery of signing state as a separate requirement from access to the secret seed. NIST described a limited revision focused on provisioning, with a draft still pending at its last status update ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/t8SSD639Z0M)).

**Project now.** SKILLS.md already tells operators never to roll back, snapshot-restore or clone a stateful signer's state, and to plan recovery. Nothing helps a buyer ask how a product does this.

**Proposed change.** A vendor question.

### 7. "Elliptic curves are quantum-safe," or "another curve would be"

**What can go wrong.** An organization moves from P-256 to Ed25519 or Curve25519 and believes it has dealt with the quantum threat.

**What the threads show.** On Hacker News:
- in 2018 and 2022, readers said they had understood elliptic-curve cryptography to be quantum-resistant ([thread](https://news.ycombinator.com/item?id=18141029), [thread](https://news.ycombinator.com/item?id=30272059));
- in August 2024, a commenter asked whether Ed25519 would resist a quantum computer ([comment](https://news.ycombinator.com/item?id=41273547));
- in December 2026, a thread's questions included whether moves away from P-256 point to a weakness specific to that curve ([thread](https://news.ycombinator.com/item?id=50770896)).

**Project now.** The catalog says Shor's algorithm breaks elliptic curves (MC01, MC07), and MC09 covers "use bigger RSA keys". No entry addresses switching curves.

**Proposed change.** Widen MC09 to "bigger RSA keys, or a different curve such as Ed25519". This is the smallest of the changes. It's already listed in #159.

### 8. "Rotate keys more often to protect recorded traffic"

**What can go wrong.** Effort goes into rotation, which stops a key's future use but does nothing for traffic already recorded.

**What the threads show.** On Hacker News, a commenter claimed frequent certificate renewal would suffice, and replies questioned what renewal does for key exchange ([thread](https://news.ycombinator.com/item?id=42555328)). Another thread's questions included whether frequent rekeying would reduce exposure to later decryption ([thread](https://news.ycombinator.com/item?id=50806181)).

**Project now.** MC16 says rotating a key stops its future use, and `pqc-data-exposure` says what was sent can't be recalled. No entry addresses rotation as a fix for recorded traffic.

**Proposed change.** Add the question to MC16, whose correction already answers it, so readers asking it find that answer. It's already listed in #159.

## What the research confirms

The catalog entries the three notes matched most often:

| Entry | Hacker News | IETF | pqc-forum | Total |
|---|---|---|---|---|
| MC26 · hybrid everywhere, or pointless | 4 | 15 | 5 | 24 |
| MC05 · the algorithms are backdoored | 20 | 0 | 0 | 20 |
| MC25 · stacking algorithms is always safer | 4 | 13 | 3 | 20 |
| MC28 · too big and slow to deploy | 1 | 7 | 11 | 19 |
| MC12 · signatures: same urgency, or can wait | 2 | 13 | 3 | 18 |
| MC19 · configured or supported means protected | 0 | 14 | 0 | 14 |

These counts show where the existing entries matched questions in these sources. They don't measure how common the beliefs are. Distrust of the algorithms (MC05) appears only on Hacker News. Most of the matches for hybrids, combinations and signatures come from the standards lists.

## What isn't actionable for most adopters

These arguments fill many of the longest threads:
- Kyber-512's margin against AES-128;
- standalone ML-KEM versus hybrids in TLS;
- how composite signatures should be built;
- optional versus recommended methods in SSH;
- patents;
- attacks on candidates that were never standardized.

They explain why the standards say what they do, and the [research watchlist](research-watchlist.md) is the place to track them. For most adopters, their practical upshot is already in the catalog: MC26 on hybrids, and MC06 and MC39 on attacks.

## Proposed next steps

None of these is made by this note. Changes to the skills and the catalog go through their own pull requests and review.

1. **Catalog (#159).** Widen MC09 (gap 7); add the rotation question to MC16 (gap 8); add registry status (gap 4); add the failure modes in gap 3 to MC19. Each needs primary-source corrections first.
2. **Vendor questions.** Draft wording, to be checked against the standards before use:
   - **Private keys.** Which ML-KEM and ML-DSA private-key formats can the product import and export: seed, expanded key, or both? Are any keys non-exportable by design? Can a key generated here move to another vendor's device?
   - **Signing without the whole message.** What does each signing interface accept: a digest signed as the message with pure ML-DSA, a digest for HashML-DSA (with which hash function), or a precomputed μ? If μ, who computes it from the public key, context and message? What must the verifier be told? Which context strings are supported?
   - **Protocols.** Which TLS named groups does the product offer, by name and code point, and which SSH key-exchange methods, by the exact names it advertises? Are any of them draft or pre-standard, and when will those be removed?
   - **Client authentication.** Are post-quantum signatures supported for client authentication as well as server authentication, including keys held by the operating system or a hardware module?
   - **Stateful signatures.** For LMS and XMSS, how does signing continue if the device is lost? Which alternate key, or separately provisioned subtree, will verifiers trust? What prevents two signers from ever using the same one-time key?
   - **Side channels.** What side-channel testing has been done on the shipped implementation, and on which hardware?
3. **Validation.** In `pqc-validate`: record which signing mode, context and interface a test used, and test client authentication as well as server authentication.
4. **Behavior cases.** Questions drawn from the threads, so the skill is graded on them:
   - "We switched our SSH keys from ECDSA P-256 to Ed25519. Are we quantum-safe now?"
   - "Should we rotate our TLS keys monthly to protect against harvest-now-decrypt-later?"
   - "Our hardware security module vendor says it supports ML-DSA. What should we check before buying?"
   - "Our signing service only receives SHA-512 digests. Can we use ML-DSA?"
   - "Our client and server both support post-quantum key exchange. Are our connections protected?"
   - "The IANA registry lists a hybrid group as `Recommended=N`. Does that mean we shouldn't use it?"
5. **More community sources.** Reddit, Cryptography Stack Exchange and others would likely repeat these findings. Claude's recommendation is to act on the gaps above before collecting more.
