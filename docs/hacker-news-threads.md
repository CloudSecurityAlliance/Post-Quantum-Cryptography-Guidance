# Hacker News on post-quantum cryptography: 121 threads, 2010–2026

Collected December 15, 2026, for [#145](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/145). This note records what Hacker News readers posted, asked and argued about post-quantum cryptography: one summary per thread, the comments that stood out, and the questions and misconceptions that recur. It extends the December 14 snapshot in [questions from the community](questions-from-the-community.md), which read 12 of these threads to the top two levels of comments. This pass collected every comment in 121 threads and searched all of them for questions; each thread's summary was drafted from a digest of it, as [Method](#method) describes.

This note shows **what people said**, not what is true. Comments are claims by anonymous people. Where a thread summary repeats a claim, it is attributed, not endorsed. The [misconceptions catalog](misconceptions.md) gives corrections, with sources.

## Method

- **Finding threads.** Hacker News's search (Algolia) was queried on December 15, 2026 for 28 terms, including post-quantum, ML-KEM, Kyber, ML-DSA, SPHINCS, harvest now decrypt later, X25519MLKEM768, CNSA 2.0, Q-Day, quantum-safe, Shor's algorithm, Merkle tree certificates and P-256. Stories with at least 10 comments by the search's count, which includes deleted comments, and a related title were kept: 140. The comment counts shown below count only comments with text, so a few are under 10. Of those, 21 were dropped as unrelated to cryptography (physics, simulators, chip foundries, and the NSA "Quantum Insert" network attack). The 12 threads from the December 14 snapshot are included, two of which have fewer than 10 comments.
- **Collecting.** For each story, the full comment tree came from the Algolia items API, and the story's points and the order of its top-level comments from Hacker News's official API, both on December 15, 2026. **Hacker News publishes no comment scores.** "Rank" below is a top-level comment's position in that order when collected; Hacker News orders comments by votes and age. Reply counts count every reply beneath a comment. Neither measures accuracy.
- **Linked articles.** 114 stories link an article; 7 are text posts. For 88, the first 900 or so words were read. One was a PDF whose text wasn't extracted, and 25 weren't retrieved (blocked requests, paywalls, dead links, or pages that need JavaScript); those summaries say so and rely on the title and the discussion. An article summary covers the excerpt, not the whole article.
- **Drafting.** No one read every comment. Each thread was reduced to a digest: the article excerpt, the first 20 top-level comments in ranked order, and the ten deeper comments with the most replies. The 51 threads with 25 or fewer comments went into their digests whole. OpenAI Codex drafted each section from its digest, under rules: paraphrase, attribute every claim, at most one quotation of 12 words or fewer per thread, and no usernames.
- **Checking.** Claude, which directed the research, checked the drafts with a script when they were made: each of the 397 linked comments exists in its thread, the 298 labeled top-level have the stated rank and reply count, the 99 labeled replies have the stated reply count, no commenter's username appears, and no quotation is over 12 words. These checks aren't part of the repository's checker, which only confirms each link is logged. Claude also read sections for overclaiming, and an independent AI review (Codex) sampled them. No person has reviewed the summaries.
- **Themes over time.** The counts in [How the questions changed](#how-the-questions-changed) come from all 2,504 sentences ending in a question mark across every collected comment, grouped by the story's date and matched to themes by keyword. They're approximate. A sentence can match several themes, or match without being on topic.
- **Logged.** Every story, every cited comment and every article linked over https is recorded in the [research log](../data/research-log/README.md). Twelve older stories link plain-http pages; those are named by domain, not linked. Usernames of Hacker News commenters aren't recorded, but a source's own link can contain an account name, such as a social media post or a code repository.

Limits: English-language, one forum whose readers lean technical; threads found by title search, so discussions buried in unrelated threads are missed; December 2026 dominates by volume (3,714 of 9,675 comments in 24 threads).

## Across the threads

### Most upvoted

Story points as read on December 15, 2026.

| Points | Comments | Date | Thread |
|---:|---:|---|---|
| 2,785 | 1,275 | 2026-12-02 | [NSA advises immediate transition to post-quantum cryptography](https://news.ycombinator.com/item?id=50730738) |
| 1,009 | 226 | 2026-12-02 | [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://news.ycombinator.com/item?id=50736464) |
| 974 | 425 | 2022-08-05 | [NSA, NIST, and post-quantum crypto: my second lawsuit against the US government](https://news.ycombinator.com/item?id=32360533) |
| 930 | 459 | 2026-12-03 | [Cloudflare will be fully post-quantum in 2027](https://news.ycombinator.com/item?id=50744609) |
| 815 | 440 | 2026-11-30 | [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://news.ycombinator.com/item?id=50707834) |
| 637 | 285 | 2025-10-02 | [Signal Protocol and Post-Quantum Ratchets](https://news.ycombinator.com/item?id=45451527) |
| 551 | 248 | 2026-04-06 | [A cryptography engineer's perspective on quantum computing timelines](https://news.ycombinator.com/item?id=47662234) |
| 521 | 236 | 2026-12-04 | [I just heard from a reliable source that ECC P-256 was broken](https://news.ycombinator.com/item?id=50767100) |
| 517 | 100 | 2026-12-03 | [Post-quantum key exchange in Tailscale v1.106](https://news.ycombinator.com/item?id=50750276) |
| 477 | 410 | 2026-12-03 | [Joint statement on transition to post-quantum cryptography](https://news.ycombinator.com/item?id=50740554) |
| 468 | 199 | 2023-10-03 | [Debunking NIST's calculation of the Kyber-512 security level](https://news.ycombinator.com/item?id=37756656) |
| 446 | 127 | 2025-08-11 | [OpenSSH Post-Quantum Cryptography](https://news.ycombinator.com/item?id=44863242) |

Highest comments per story point (stories with at least 50 points), which shows discussion, not necessarily disagreement: two December threads on quantum attacks against cryptocurrencies (about 1.1 comments per point), the 2018 *Economist* piece "Quantum computers will break the encryption that protects the internet" (1.0), and the 2019 story "Don't rush quantum-proof encryption, warns NSA research director" (0.9).

### How the questions changed

Question sentences per theme, by the story's date: before 2024, January 2024 to November 2026, and December 2026. Keyword-matched, so approximate.

| Theme | Before 2024 | 2024 to Nov. 2026 | Dec. 2026 |
|---|---:|---:|---:|
| Is it real, hype or trustworthy (NSA, NIST, vendors) | 91 | 51 | 100 |
| What exactly broke, and what is affected | 44 | 52 | 87 |
| When a capable quantum computer arrives | 42 | 50 | 60 |
| AI finding attacks | 3 | 16 | 70 |
| What should I do, which setting | 16 | 13 | 45 |
| RSA and key sizes | 24 | 25 | 34 |
| Elliptic curves, P-256, Curve25519 | 12 | 12 | 37 |
| Hybrid and combining algorithms | 26 | 22 | 31 |
| Size and performance | 30 | 35 | 28 |
| Standards, NIST, compliance | 59 | 19 | 17 |
| All question sentences | 793 | 763 | 948 |

Standards questions were more common before 2024 than since. December 2026, a single month, produced more questions about AI, about what to do and about specific curves than all earlier periods combined.

### Misconceptions seen most often

How many thread summaries tag each catalog entry in their questions and misconceptions. A tag can mark a question about the belief, not only the belief itself, and a belief voiced in a thread was often disputed there.

| Thread summaries | Misconception |
|---:|---|
| 20 | MC05 · "The new algorithms are backdoored; NSA or NIST can't be trusted." |
| 6 | MC01 · "Encryption is broken now." |
| 6 | MC32 · "Bitcoin (or our crypto assets) is doomed," or "it's not our problem." |
| 6 | MC09 · "Use bigger RSA keys, like RSA-4096." |
| 5 | MC04 · "Quantum computers are decades away, or will never work, so we can wait." |
| 5 | MC03 · "It's marketing, a stock play, or politics." |
| 4 | MC15 · "Nobody wants our data; harvest-now-decrypt-later doesn't apply to us." |
| 4 | MC25 · "Stacking more algorithms is always safer," or "a stack is as strong as its strongest link." |
| 4 | MC26 · "Hybrid is required everywhere," or "hybrid is pointless; go pure post-quantum." |
| 3 | MC21 · "Buy a quantum-safe product," or "quantum key distribution solves it." |
| 2 | MC02 · "Nothing is broken, so there's nothing to do." |
| 2 | MC33 · "Forward secrecy already protects us from harvest-now-decrypt-later." |
| 2 | MC06 · "Post-quantum cryptography is broken too, so why move?" |
| 2 | MC12 · "Signatures need the same urgency as encrypted data," or "signatures can wait." |
| 2 | MC18 · "It'll just arrive through updates." |

### Beliefs and questions the catalog doesn't cover yet

Recurring items from the thread summaries that have no catalog entry. They're candidates for the catalog and for behavior cases, each needing sourced corrections first.

- **"Elliptic-curve cryptography is already quantum-resistant,"** or the problem is specific to P-256, so Ed25519, Curve25519 or bigger RSA keys are the fix. Seen in 2018 ([18141029](https://news.ycombinator.com/item?id=18141029)), 2022 ([30272059](https://news.ycombinator.com/item?id=30272059)) and December 2026 ([50770896](https://news.ycombinator.com/item?id=50770896), [50734745](https://news.ycombinator.com/item?id=50734745)). Related: why Chrome kept P-256 as the classical half of its hybrid signature ([50771154](https://news.ycombinator.com/item?id=50771154)).
- **Rotating or renewing keys more often to protect recorded traffic,** suggested in [42555328](https://news.ycombinator.com/item?id=42555328) and asked about in [50806181](https://news.ycombinator.com/item?id=50806181).
- **"Changing key exchange means replacing my identity keys,"** and its converse, whether SSH users should replace their keys now ([30971052](https://news.ycombinator.com/item?id=30971052), [47675625](https://news.ycombinator.com/item?id=47675625)).
- **Does a post-quantum signature on the application protect the boot chain** when the ROM still verifies the bootloader with a classical signature? Asked in [50772972](https://news.ycombinator.com/item?id=50772972).
- **Old bundled software:** when long-term-support distributions ship the new OpenSSH, what to do on an internet-facing Debian server meanwhile, and whether pinning versions helps ([50781297](https://news.ycombinator.com/item?id=50781297), [50770294](https://news.ycombinator.com/item?id=50770294)).
- **Hashes and symmetric encryption:** whether Git's SHA-256 must be replaced, and whether symmetric file encryption alone is enough ([50770294](https://news.ycombinator.com/item?id=50770294), [50831784](https://news.ycombinator.com/item?id=50831784), [34917164](https://news.ycombinator.com/item?id=34917164)).
- **"Post-quantum cryptography would protect us if P = NP"** ([40845945](https://news.ycombinator.com/item?id=40845945), [31990696](https://news.ycombinator.com/item?id=31990696)).
- **How quantum computers work:** "it tries every key at once" ([16029108](https://news.ycombinator.com/item?id=16029108), [16369987](https://news.ycombinator.com/item?id=16369987)), and "using post-quantum cryptography requires a quantum computer" ([50744609](https://news.ycombinator.com/item?id=50744609)).
- **Factoring headlines:** a claimed factorization of an RSA-2048 number read as the RSA-2048 challenge falling ([43952396](https://news.ycombinator.com/item?id=43952396)), and the small-number factoring record read as progress stalling ([50833330](https://news.ycombinator.com/item?id=50833330)).
- **Overgeneralized harvest-now-decrypt-later:** that a future quantum computer could decrypt all recorded internet traffic, or every earlier Signal message ([39672583](https://news.ycombinator.com/item?id=39672583), [45451527](https://news.ycombinator.com/item?id=45451527)).
- **Obscurity:** treating SSH public keys as partly secret ([50767154](https://news.ycombinator.com/item?id=50767154)), or hiding messages instead of encrypting them ([10244248](https://news.ycombinator.com/item?id=10244248)).

## The threads

Newest first, by period. Each summary was drafted by AI from the thread's digest and checked as described in [Method](#method).

## December 2026 (24 threads)

#### [Why haven't quantum computers factored 21 yet?](https://news.ycombinator.com/item?id=50833330)
2026-12-10 · 61 points · 10 comments · [linked article](https://algassert.com/post/2500)

**The post.** The author says factoring 15 permits arithmetic shortcuts. The circuit shown for 21 needs over 100 times as many entangling gates.

**Stand-out comments.**

- A commenter asks whether larger numbers admit similar shortcuts (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=50835606)).
- A commenter blames scaling and cooling difficulties. A reply questions their relevance to the article (top-level rank 3, 2 replies, [comment](https://news.ycombinator.com/item?id=50835385)).

**Questions and misconceptions.**

- Does the factoring record imply progress has stalled? (new)
- Could a demonstration skip 21? (new)

**Reception.** Arithmetic shortcuts ranked first, while skepticism about hardware drew the most replies.

#### [Show HN: Canaryfile. Post-quantum E2EE file sending](https://news.ycombinator.com/item?id=50831784)
2026-12-10 · 34 points · 13 comments · [linked article](https://canaryfile.com)

**The post.** Article not retrieved; summarized from the title and discussion. A commenter describes browser-based file encryption.

**Stand-out comments.**

- A commenter claims symmetric encryption already makes all end-to-end encryption post-quantum (top-level rank 3, 6 replies, [comment](https://news.ycombinator.com/item?id=50833993)).
- A commenter disputes this, saying the file key may still depend on asymmetric key exchange (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=50834233)).

**Questions and misconceptions.**

- Is symmetric file encryption alone sufficient? (new)
- Will services transparently upgrade key exchange? (MC18)

**Reception.** A question about hosted and open-source versions ranked first, while key exchange drew the most replies.

#### [Quantum attacks on ECC within the block times of most cryptocurrencies](https://news.ycombinator.com/item?id=50821821)
2026-12-09 · 181 points · 197 comments · [linked article](https://arxiv.org/abs/2612.13694)

**The post.** The abstract estimates that a prepared fleet of quantum computers could recover a secp256k1 private key about 21 seconds after receiving its public key. The authors estimate that up to 13 quantum-networked or 37 classically networked quantum machines would suffice on their assumed architecture, potentially exposing transactions before confirmation.

**Stand-out comments.**

- A commenter says each of the 13 machines would need about 1,450 logical qubits and puts the current record at 48. Another commenter gives a conflicting figure of eight (top-level rank 1, 27 replies, [comment](https://news.ycombinator.com/item?id=50829067)).
- A commenter says the paper estimates what a sufficiently capable fleet could do and leaves open when such machines might exist (top-level rank 2, 14 replies, [comment](https://news.ycombinator.com/item?id=50826603)).
- A commenter predicts that draining or freezing Bitcoin’s creator’s wallet would end Bitcoin. A reply disputes that prediction (top-level rank 4, 23 replies, [comment](https://news.ycombinator.com/item?id=50823063)).
- A commenter asks why block time matters if a wallet’s public key is already known (top-level rank 7, 17 replies, [comment](https://news.ycombinator.com/item?id=50822912)).

**Questions and misconceptions.**

- The belief that draining an early wallet would end Bitcoin (MC32).
- Could more machines with fewer qubits each achieve the same result? (new)

**Reception.** Conflicting hardware estimates prompted two of the largest exchanges, alongside disagreement about what a wallet compromise would mean for Bitcoin.

#### [Ask HN: What are you changing in your setup after the NSA PQC advisory?](https://news.ycombinator.com/item?id=50806181)
2026-12-08 · 6 points · 3 comments

**The post.** The poster asks which precautions individuals and self-hosters should take after the advisory. They ask where recorded traffic remains exposed.

**Stand-out comments.**

- A commenter says pre-shared keys can be combined with elliptic-curve key exchange (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=50815977)).

**Questions and misconceptions.**

- Does post-quantum TLS at a CDN protect traffic onward to the origin? (MC34)
- Would frequent rekeying reduce exposure to later decryption? (new)

**Reception.** The only reply discussed AES rounds, leaving little basis to infer agreement on personal precautions.

#### [OpenSSH adds support for composite ML-DSA 87 / ECDSA p384](https://news.ycombinator.com/item?id=50781297)
2026-12-06 · 437 points · 178 comments · [linked article](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94)

**The post.** The OpenSSH commit adds support for signatures combining ML-DSA-87 and ECDSA P-384. The diff shows changes for host and user keys, certificate handling and the SSH agent.

**Stand-out comments.**

- A commenter welcomes the change and asks whether simultaneous migrations across many projects increase the chance of implementation mistakes (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=50781468)).
- A commenter cites Dual_EC_DRBG, SIMON and SPECK as reasons to scrutinize hurried cryptographic changes, without identifying a flaw in the OpenSSH scheme (top-level rank 3, 68 replies, [comment](https://news.ycombinator.com/item?id=50781756)).
- A commenter points SSH hardware-key users to a Yubico beta that the commenter says includes ML-DSA support (top-level rank 6, 46 replies, [comment](https://news.ycombinator.com/item?id=50781543)).
- A commenter asks how the beta helps existing YubiKey owners, given what they describe as firmware that cannot be updated (reply, 40 replies, [comment](https://news.ycombinator.com/item?id=50781666)).

**Questions and misconceptions.**

- When will Ubuntu long-term support releases ship the new OpenSSH version? (new)
- What action makes sense for an internet-facing Debian SSH server running an earlier version? (new)

**Reception.** Rollout risk ranked first, but trust in cryptographic standards and the implications for existing hardware keys drew the two largest discussions.

#### [Practical Quantum Safe Bitcoin](https://news.ycombinator.com/item?id=50780464)
2026-12-06 · 50 points · 55 comments · [linked article](https://github.com/EspressoSystems/PQSB)

**The post.** The repository describes two proposed ways to protect Bitcoin spends, one using legacy Bitcoin Script and one compatible with SegWit v0. It reports a trade-off between signing time and forgery resistance, with benchmarks and hardware-specific estimates for different settings.

**Stand-out comments.**

- A commenter claims migration would necessarily lock out people who kept their old keys. A reply disputes that this applies to every proposal (top-level rank 1, 9 replies, [comment](https://news.ycombinator.com/item?id=50781899)).
- A commenter says BIP361 includes a lockout phase, while BIP360 would let holders opt in (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=50781952)).
- A commenter questions whether 24 seconds per signature is practical. The repository presents that figure as an estimate for one GPU and security setting (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=50781214)).
- A commenter says concentrated ownership poses a greater risk to Bitcoin than quantum computing and questions its usefulness beyond speculation (top-level rank 6, 16 replies, [comment](https://news.ycombinator.com/item?id=50780953)).

**Questions and misconceptions.**

- The belief that every post-quantum Bitcoin proposal would lock holders out of unmigrated funds (new).
- Where can readers find the competing migration proposals? (new)

**Reception.** Access to old funds ranked first, while a broader challenge to Bitcoin’s value drew the longest exchange.

#### [Show HN: Post-quantum secure boot for the ESP32 and Pico 2](https://news.ycombinator.com/item?id=50772972)
2026-12-05 · 99 points · 32 comments · [linked article](https://github.com/microtun/microtun-boot)

**The post.** The repository describes an experimental Rust bootloader for ESP32 boards and the Pico 2 that uses the MCUboot image format. It says the bootloader checks each application at startup using draft FN-DSA-512 signatures and refuses images that fail verification.

**Stand-out comments.**

- A commenter says the Pico 2 ROM uses secp256k1 to authenticate the bootloader itself. In that account, the application check depends on the security of the earlier signature (top-level rank 1, 6 replies, [comment](https://news.ycombinator.com/item?id=50776861)).
- A commenter asks how much a post-quantum signature adds to Pico boot time (top-level rank 3, 9 replies, [comment](https://news.ycombinator.com/item?id=50773524)).
- A commenter reports a Pico 2 benchmark of 4.8 milliseconds for key decoding and signature verification together, using about 7 KiB of SRAM (reply, 8 replies, [comment](https://news.ycombinator.com/item?id=50774291)).

**Questions and misconceptions.**

- Does a post-quantum application signature protect the whole boot chain if the ROM verifies the bootloader with a classical signature? (new)
- How do verification time, code size and signature size compare with a hash-based alternative? (new)

**Reception.** The hardware root of trust drew the top-ranked objection, while the boot-time question and its benchmark response drew the most replies.

#### [I Have Post-Quantum Depression](https://news.ycombinator.com/item?id=50772938)
2026-12-05 · 68 points · 15 comments · [linked article](https://blog.miguelgrinberg.com/post/i-have-post-quantum-depression)

**The post.** The author traces rumors of an RSA break alongside Anthropic’s stock price and argues that coverage amplified unsubstantiated claims. The author cites a review that described a quantum attack on lattice cryptography as far short of compromising current NIST standards and recommended continuing migration.

**Stand-out comments.**

- A commenter says Chrome compressed a deprecation timeline from three years to three months and infers an undisclosed emergency. The reason for the timing remains unverified (top-level rank 1, 8 replies, [comment](https://news.ycombinator.com/item?id=50775842)).
- A commenter says an internal discussion exposed how little participants knew about which systems were threatened or whether the news affected them (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=50775768)).
- A commenter says NIST’s timetable had stayed the same and cites embedded devices as one reason a worldwide three-month migration would be impractical (reply, 7 replies, [comment](https://news.ycombinator.com/item?id=50777214)).

**Questions and misconceptions.**

- The belief that the warnings were an Anthropic marketing campaign (MC03).
- The rumor that RSA had already been cracked (MC01).
- What can operators infer from different timelines at Chrome and NIST? (new)

**Reception.** The top-ranked comment and its replies focused on whether Chrome’s accelerated schedule implied a threat that NIST’s timetable did not reflect.

#### [Chrome switched config signing from P-256 to hybrid post-quantum MLDSA and P-256](https://news.ycombinator.com/item?id=50771154)
2026-12-05 · 259 points · 85 comments · [linked article](https://twitter.com/paulmillr/status/2129049156719427881)

**The post.** The post says Chrome replaced its P-256 configuration-signing key with a hybrid ML-DSA and P-256 scheme on November 21, eleven days before the NSA warning. It says Chrome stopped accepting the old key and shipped the change across release channels, including long-term support.

**Stand-out comments.**

- A commenter speculates that AI labs found a classical attack on P-256 and that this prompted the change. The thread offers no confirmation (top-level rank 1, 18 replies, [comment](https://news.ycombinator.com/item?id=50823488)).
- A commenter says Chrome checks the signature on a downloaded configuration file because the file determines which experiments and features a browser enables (reply, 12 replies, [comment](https://news.ycombinator.com/item?id=50818526)).
- A commenter asks what additional computation PQC requires and whether the client or server bears the cost (top-level rank 5, 6 replies, [comment](https://news.ycombinator.com/item?id=50819539)).

**Questions and misconceptions.**

- The belief that AI has already broken elliptic-curve cryptography (MC01).
- Why retain P-256 as the classical half of the signature instead of using P-384? (new)

**Reception.** Speculation about the rollout’s timing ranked first and drew the most replies, while the explanation of what Chrome signs also drew sustained discussion.

#### [NSA, NIST, and post-quantum cryptography (2022)](https://news.ycombinator.com/item?id=50770896)
2026-12-05 · 202 points · 23 comments · [linked article](https://blog.cr.yp.to/20220805-nsa.html)

**The post.** The 2022 entry announces the author’s second lawsuit against the U.S. government and links it to NSA and NIST involvement in post-quantum cryptography. The excerpt shows the blog index and gives no details of the filing.

**Stand-out comments.**

- A commenter asks for the year in the headline because readers might mistake the lawsuit for a response to current events (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=50771614)).
- A commenter claims the government began releasing records in September 2022 and points to an index. The excerpt does not verify that account (top-level rank 7, 0 replies, [comment](https://news.ycombinator.com/item?id=50771736)).
- A commenter says an intelligence agency’s interception role gives readers reason to question its advice on elliptic-curve cryptography. Replies dispute the commenter’s characterization of industry opinion (top-level rank 11, 7 replies, [comment](https://news.ycombinator.com/item?id=50771858)).

**Questions and misconceptions.**

- The belief that the NSA recommends algorithms it secretly knows how to compromise (MC05).
- Do moves away from P-256 point to a weakness specific to that curve? (new)

**Reception.** The date clarification ranked first, while the challenge to the NSA’s credibility drew the most replies.

#### [What broke when I enabled PQC for Git and SSH](https://news.ycombinator.com/item?id=50770294)
2026-12-05 · 215 points · 81 comments · [linked article](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe compatibility problems when enabling PQC for Git and SSH on Apple and Ubuntu systems, including a reported Apple Git build whose TLS library lacked hybrid key exchange support.

**Stand-out comments.**

- A commenter says an OpenSSH source change switched the default key generated by `ssh-keygen` from Ed25519 to ECDSA P-384. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=50773047))
- A commenter says upgrading OpenSSH still left them maintaining separate configurations for compatible and incompatible servers. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=50777122))
- A commenter asks where key exchange takes place when using Git. (top-level rank 9, 6 replies, [comment](https://news.ycombinator.com/item?id=50771060))
- A commenter asks whether developers could learn to help individuals migrate alongside the work large providers are doing. (top-level rank 10, 14 replies, [comment](https://news.ycombinator.com/item?id=50770831))

**Questions and misconceptions.**

- Does the NSA notice also call for replacing SHA-256 as Git’s commit hash? (new)
- Would pinning package versions resolve the compatibility problems? (new)

**Reception.** The key-generation change ranked first without replies, while developer opportunities and criticism of Apple and Ubuntu each drew 14.

#### [Post-Quantum GitHub SSH](https://news.ycombinator.com/item?id=50767154)
2026-12-04 · 58 points · 29 comments · [linked article](https://bauer.codes/post/2026/12/post-quantum-github-ssh/)

**The post.** The guide shows how to inspect the key exchange negotiated with GitHub and the identity key accepted for SSH authentication. It says GitHub offers hybrid key exchange and recommends RSA-3072 or P-384 as interim authentication choices while post-quantum authentication remains unavailable there.

**Stand-out comments.**

- A commenter says gaps in server, client, and package support leave small businesses little to do but wait. The guide describes checks already available for GitHub SSH. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=50769565))
- A commenter challenges the suggestion that pure post-quantum key exchange is preferable to GitHub’s hybrid. The article records a correction on this point. (top-level rank 5, 3 replies, [comment](https://news.ycombinator.com/item?id=50767956))
- A commenter questions the urgency unless users have posted their public keys themselves. A reply says GitHub already publishes SSH public keys. (top-level rank 7, 14 replies, [comment](https://news.ycombinator.com/item?id=50768123))

**Questions and misconceptions.**

- Is pure post-quantum key exchange inherently preferable to a hybrid? (MC26)
- One commenter argues that SSH public keys should be treated as partly secret. (new)
- How do P-384 and P-521 compare for interim authentication?

**Reception.** Deployment gaps ranked first, while the question about who can see a public key drew the longest exchange.

#### [I just heard from a reliable source that ECC P-256 was broken](https://news.ycombinator.com/item?id=50767100)
2026-12-04 · 521 points · 236 comments · [linked article](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)

**The post.** The author interprets NSA guidance as a possible signal that some elliptic curves offer less security than expected. An update relays a secondhand claim about P-256, acknowledges that the technical details are unknown, and distinguishes reduced security from a practical attack on deployed systems.

**Stand-out comments.**

- A commenter says the NSA’s instruction to prioritize migration is clear even though ambiguity about the underlying discovery has encouraged rumors. (top-level rank 1, 14 replies, [comment](https://news.ycombinator.com/item?id=50768988))
- A commenter asks whether a speculative estimate reducing security from roughly 128 to 85 bits could explain the warning. The thread supplies no evidence for that estimate. (top-level rank 2, 22 replies, [comment](https://news.ycombinator.com/item?id=50767733))
- A commenter says they take the report seriously but object to circulating vague, unofficial claims. (top-level rank 3, 40 replies, [comment](https://news.ycombinator.com/item?id=50768249))
- A commenter says earlier NSA guidance already excluded P-256, challenging the inference that its omission signals a new result. (top-level rank 6, 4 replies, [comment](https://news.ycombinator.com/item?id=50767810))

**Questions and misconceptions.**

- One commenter favors staying with RSA-4096 while ML-KEM receives more scrutiny. (MC09)
- Would the alleged weakness expose recorded sessions or allow access to live servers?

**Reception.** The objection to circulating unofficial claims drew more replies than the speculative numerical estimate.

#### [Got PQC?](https://news.ycombinator.com/item?id=50759568)
2026-12-04 · 339 points · 175 comments · [linked article](https://www.gotpqc.com)

**The post.** The page offers a domain check and says each domain can be retested every 30 minutes. It points readers to HAProxy guidance on enabling post-quantum cryptography at TLS termination.

**Stand-out comments.**

- A commenter says constrained devices may be harder to migrate than websites and speculates that rotating elliptic-curve keys more often might help. The thread does not establish that rotation would suffice. (top-level rank 1, 36 replies, [comment](https://news.ycombinator.com/item?id=50761640))
- A commenter says sites using Let’s Encrypt certificates passed the check and asks how that fits with waiting for certificate support. (reply, 13 replies, [comment](https://news.ycombinator.com/item?id=50761942))
- A commenter says the reported result identifies the negotiated key exchange while the certificate can still use a classical algorithm. (reply, 10 replies, [comment](https://news.ycombinator.com/item?id=50762038))
- A commenter asks what the test would report for an origin server behind a CDN. (top-level rank 6, 1 reply, [comment](https://news.ycombinator.com/item?id=50761358))

**Questions and misconceptions.**

- Does a successful hybrid key exchange show that a site already uses a post-quantum certificate? (MC13)
- Does the checker also test whether a server accepts a downgrade to TLS 1.2?

**Reception.** The highest-ranked branch drew 36 replies, with readers debating device constraints and reconciling a passing test with classical certificates.

#### [The post-quantum right answers for December 2026](https://news.ycombinator.com/item?id=50754649)
2026-12-04 · 51 points · 18 comments · [linked article](https://www.latacora.com/blog/post-quantum-right-answers-december-2026/)

**The post.** Latacora recommends identifying where TLS connections terminate, enabling hybrid key exchange, and verifying what a compatible client actually negotiates. For signatures, it recommends starting with verifiers that are hard to update and planning how to retire their old trusted keys.

**Stand-out comments.**

- A commenter says the title led them to expect guidance extending beyond systems behind a load balancer or CDN. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=50755139))
- A commenter says SLH-DSA suits software updates because releases are signed infrequently and the signature is small compared with the download. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=50757539))
- A commenter says AWS load balancers created through the console and API can receive different default TLS policies, affecting hybrid key exchange. (top-level rank 3, 0 replies, [comment](https://news.ycombinator.com/item?id=50756964))
- A commenter claims the feared event is impossible and preparation unwarranted. Replies challenge that premise. (top-level rank 8, 4 replies, [comment](https://news.ycombinator.com/item?id=50755069))

**Questions and misconceptions.**

- Can Windows verify post-quantum signatures on kernel drivers and reject older signatures?
- Why deploy lattice-based algorithms after a theoretical weakness was reported?

**Reception.** The scope objection ranked first, while the claim that preparation was unwarranted drew the most replies.

#### [Post-quantum key exchange in Tailscale v1.106](https://news.ycombinator.com/item?id=50750276)
2026-12-03 · 517 points · 100 comments · [linked article](https://tailscale.com/blog/pqc-key-exchange)

**The post.** Tailscale says two devices running v1.106 or later automatically add ephemeral ML-KEM-768 key agreement to their WireGuard handshake to protect recorded traffic against future decryption. It says a connection falls back to the standard handshake if either device runs an older version.

**Stand-out comments.**

- A commenter says the change protects ephemeral key exchange against later decryption while leaving active impersonation as a separate authentication problem. (top-level rank 1, 33 replies, [comment](https://news.ycombinator.com/item?id=50750704))
- A commenter says mainstream post-quantum algorithms establish keys differently from the pattern WireGuard’s Noise handshake expects, complicating a redesign. (reply, 29 replies, [comment](https://news.ycombinator.com/item?id=50751019))
- A commenter says the tunnel could protect traffic from an older application, while traffic outside the tunnel and stored data need separate consideration. (top-level rank 6, 0 replies, [comment](https://news.ycombinator.com/item?id=50754692))

**Questions and misconceptions.**

- How will peers authenticate each other without relying on elliptic curves?
- Does upgrading both endpoints make redesigning the handshake straightforward? (new)

**Reception.** The scope of the handshake protection led the ranking and prompted a sustained exchange about how a post-quantum design could fit WireGuard.

#### [Ask HN: How are crypto exchanges preparing for post-quantum cryptography?](https://news.ycombinator.com/item?id=50747535)
2026-12-03 · 9 points · 3 comments

**The post.** The author asks how exchanges are preparing. They cite Coinbase’s assessment that recent research shows no practical break in Bitcoin or Ethereum.

**Stand-out comments.**

- A commenter says cryptocurrencies themselves need protocol upgrades. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=50749805))
- A commenter asks how exchanges would migrate existing wallets, custody systems, and withdrawals. (top-level rank 3, 0 replies, [comment](https://news.ycombinator.com/item?id=50747571))

**Questions and misconceptions.**

- How could owners authorize migration if signatures became forgeable?
- Are exchanges testing post-quantum signatures in production?

**Reception.** Protocol upgrades ranked first, but none of the three comments drew replies.

#### [Cloudflare will be fully post-quantum in 2027](https://news.ycombinator.com/item?id=50744609)
2026-12-03 · 930 points · 459 comments · [linked article](https://blog.cloudflare.com/project-quantum-leap/)

**The post.** Cloudflare says AI-assisted research and US government guidance prompted it to move its migration target from 2029 to 2027. It reports that 73% of browser connections to its network use post-quantum encryption and says those connections still rely on classical certificates for authentication.

**Stand-out comments.**

- A commenter says a critique of how cryptographic standards are selected warrants skepticism. Replies dispute its relevance to Cloudflare’s deployment. (top-level rank 1, 93 replies, [comment](https://news.ycombinator.com/item?id=50744826))
- A commenter asks why resistance to known quantum algorithms should imply resistance to weaknesses an AI might discover. (top-level rank 2, 67 replies, [comment](https://news.ycombinator.com/item?id=50749307))
- A commenter claims Cloudflare’s chief executive confirmed that RSA and elliptic-curve cryptography were compromised. A reply disputes that reading, and the article provides no such confirmation. (top-level rank 5, 78 replies, [comment](https://news.ycombinator.com/item?id=50744789))

**Questions and misconceptions.**

- Does post-quantum design also guarantee resistance to AI-assisted cryptanalysis? (MC39)
- Would layering many algorithms guarantee confidentiality whenever any one remains secure? (MC25)
- Does using PQC require a quantum computer? (new)

**Reception.** The largest branches concerned trust in standardization, the alleged compromise, and whether PQC addresses the threat readers associated with AI.

#### [Four wallets dormant for 17 years move 50 BTC each after NSA quantum alert](https://news.ycombinator.com/item?id=50744304)
2026-12-03 · 59 points · 15 comments · [linked article](https://www.coindesk.com/markets/2026/12/03/four-satoshi-era-wallets-move-50-btc-each-after-nearly-17-years)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters discuss four transfers of 50 BTC each from long-dormant wallets and offer competing explanations for their timing.

**Stand-out comments.**

- A commenter asks whether the original owners moving funds as a precaution is more plausible than a compromise. The discussion establishes neither explanation. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=50749780))
- A commenter asks whether changing algorithms would secure an existing address if its original algorithm were compromised. (top-level rank 3, 7 replies, [comment](https://news.ycombinator.com/item?id=50745263))
- A commenter claims unspent bitcoin is quantum-safe if addresses are never reused. A reply identifies older pay-to-public-key outputs as an exception. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=50745607))

**Questions and misconceptions.**

- Can the timing of a transfer distinguish a theft from an owner’s precaution?
- One commenter assumes every unspent output conceals its public key until spending. (new)

**Reception.** The question about the owners’ motives ranked first, while the discussion of address types and moving funds drew more replies.

#### [Joint statement on transition to post-quantum cryptography](https://news.ycombinator.com/item?id=50740554)
2026-12-03 · 477 points · 410 comments · [linked article](https://openai.com/index/joint-statement-post-quantum-cryptography/)

**The post.** Nine technology companies endorse US government guidance urging organizations to accelerate migration to NIST’s post-quantum standards. They say they are helping organizations and governments implement the change across the internet.

**Stand-out comments.**

- A commenter says Cloudflare’s chief executive described a briefing and urged immediate attention. The account gives no technical details of a break. (top-level rank 1, 201 replies, [comment](https://news.ycombinator.com/item?id=50740826))
- A commenter asks how much computing power an attacker would need and whether key exchange or authentication is at risk, saying those details would guide priorities. (top-level rank 3, 6 replies, [comment](https://news.ycombinator.com/item?id=50742146))
- A commenter says they read CISA’s guidance as warning about a future capability and asks why PQC would fare better against it. (reply, 56 replies, [comment](https://news.ycombinator.com/item?id=50742053))

**Questions and misconceptions.**

- Does having once synced a password database to cloud storage mean every password should be rotated? (MC11)
- One commenter suspects the new algorithms contain a backdoor and acknowledges having no evidence. (MC05)

**Reception.** The reported briefing led the ranking and drew 201 replies, with readers disputing how much the public could infer from it.

#### [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://news.ycombinator.com/item?id=50736464)
2026-12-02 · 1009 points · 226 comments · [linked article](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an update about WireGuard’s post-quantum plans and the protection its existing pre-shared key option may offer when peers exchange the key securely.

**Stand-out comments.**

- A commenter says using a pre-shared key gives them confidence exposing WireGuard to the internet and describes public SSH as dangerous. Replies challenge that comparison. (top-level rank 1, 133 replies, [comment](https://news.ycombinator.com/item?id=50736789))
- A commenter asks what evidence shows that exposing an OpenSSH server is inherently dangerous. (reply, 120 replies, [comment](https://news.ycombinator.com/item?id=50737292))
- A commenter claims an unauthenticated probe gets no response from WireGuard and concludes its port is undetectable. Replies dispute what that silence establishes about security. (reply, 102 replies, [comment](https://news.ycombinator.com/item?id=50737304))
- A commenter says SSH could benefit from a pre-shared key alongside asymmetric cryptography, while acknowledging the difficulty of managing the extra secret. (top-level rank 4, 13 replies, [comment](https://news.ycombinator.com/item?id=50737206))

**Questions and misconceptions.**

- Does a service’s visibility to scanners make it unsafe to expose? (new)
- Could AI-assisted cryptanalysis also find weaknesses in symmetric ciphers?

**Reception.** The nested debate over port visibility and public SSH exposure drew substantially more replies than the proposals for changing WireGuard.

#### [OpenSSH Post-Quantum Cryptography](https://news.ycombinator.com/item?id=50734745)
2026-12-02 · 287 points · 33 comments · [linked article](https://www.openssh.org/pq.html)

**The post.** OpenSSH says it has offered hybrid post-quantum key agreement by default since version 9.0 and that version 10.1 warns when a connection negotiates a classical alternative. It prioritizes key agreement because someone could record an SSH session today and decrypt it later.

**Stand-out comments.**

- A commenter says a hybrid identity key generated with OpenSSH 10.5p1 failed against a 10.6 server, and that regenerating it with 10.6 worked. (top-level rank 1, 5 replies, [comment](https://news.ycombinator.com/item?id=50737840))
- A commenter says the 10.6 release notes describe a change to the hybrid signature algorithm’s name, offering a possible explanation for the incompatibility. (reply, 1 reply, [comment](https://news.ycombinator.com/item?id=50739160))
- A commenter claims RSA resists quantum attacks better than elliptic-curve cryptography because its keys are larger. Replies dispute what key length alone establishes. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=50737077))

**Questions and misconceptions.**

- Can RSA’s longer keys establish that it offers better quantum resistance? (new)
- When might quantum computers capable of attacking SSH keys arrive?

**Reception.** A link about upgrading SSH keys drew the largest top-level branch, with nine replies, while a concrete version mismatch led the ranking.

#### [NSA advises immediate transition to post-quantum cryptography](https://news.ycombinator.com/item?id=50730738)
2026-12-02 · 2785 points · 1275 comments · [linked article](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an NSA call to accelerate migration for national security systems and disagree about what prompted it.

**Stand-out comments.**

- A commenter says a separate release assessed the immediate, widespread threat as limited while urging faster upgrades. (top-level rank 1, 455 replies, [comment](https://news.ycombinator.com/item?id=50730989))
- A commenter claims that assessment conflicts with the advisory’s warning about newly disclosed weaknesses. Others read the statements as compatible. (reply, 227 replies, [comment](https://news.ycombinator.com/item?id=50731362))
- A commenter says the risk of someone recording traffic for later decryption could explain the urgency without a demonstrated break. (top-level rank 3, 57 replies, [comment](https://news.ycombinator.com/item?id=50731168))
- A commenter says some legacy systems accept only RSA-2048 certificates and are difficult to upgrade or automate. (top-level rank 4, 15 replies, [comment](https://news.ycombinator.com/item?id=50746727))

**Questions and misconceptions.**

- Does the advisory signal a practical break in RSA or elliptic-curve cryptography today? (MC01)
- One commenter says signature migration can wait until someone has a capable quantum computer. (MC12)

**Reception.** The 455-reply branch, including 227 replies to a challenge within it, suggests the relationship between the two official statements drew the most argument.

#### [Post-quantum cryptography is still safe](https://news.ycombinator.com/item?id=50709585)
2026-12-01 · 244 points · 43 comments · [linked article](https://blog.cloudflare.com/pq-is-still-safe/)

**The post.** Cloudflare says Anthropic’s lattice research offers new mathematical techniques, but estimates that the proposed attacks would cost more than existing attacks at the parameter sizes ML-KEM and ML-DSA use. A later update moves Cloudflare’s migration target from 2029 to 2027 while retaining that assessment.

**Stand-out comments.**

- A commenter asks whether finding a solver with better theoretical scaling reveals a fundamental weakness even if it never becomes practical. (top-level rank 1, 16 replies, [comment](https://news.ycombinator.com/item?id=50710204))
- A commenter asks whether ML-KEM remains the right migration target if later work reduces the solver’s computational cost. (top-level rank 3, 7 replies, [comment](https://news.ycombinator.com/item?id=50710889))
- A commenter says an earlier AES result illustrates how an attack can improve on brute force while remaining beyond available computing power. (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=50710642))

**Questions and misconceptions.**

- How much should a theoretical improvement change the choice of an algorithm for deployment?
- One commenter takes the lattice result as grounds to distrust all cryptography. (MC01)

**Reception.** The highest-ranked comment drew the most replies by asking what should count as a fundamental weakness.

## January 2024 to November 2026 (42 threads)

#### [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://news.ycombinator.com/item?id=50707834)

2026-11-30 · 815 points · 440 comments · [linked article](https://cirg.org/statements/1/)

**The post.** The assessment says Anthropic found a quantum attack on certain structured-lattice problems whose cost grows more slowly as one parameter increases. It says the attack would cost far more than earlier attacks against current ML-KEM and ML-DSA parameters and recommends continuing migration.

**Stand-out comments.**

- A commenter says the result concerns hypothetical, much larger variants of some schemes and sees limited immediate impact. (top-level rank 1, 117 replies, [comment](https://news.ycombinator.com/item?id=50709120))
- A commenter says the disclosed result is less alarming than the rumors that preceded it. (top-level rank 5, 44 replies, [comment](https://news.ycombinator.com/item?id=50708453))
- A commenter says TLS offers too few post-quantum choices, echoing the assessment’s call for alternatives based on different mathematics. (top-level rank 8, 24 replies, [comment](https://news.ycombinator.com/item?id=50707921))
- A commenter urges readers to assume any internet communication might be recorded and later decrypted. Replies dispute how widely an adversary could retain traffic. (reply, 88 replies, [comment](https://news.ycombinator.com/item?id=50709463))

**Questions and misconceptions.**

- What does quasi-polynomial running time mean for the security of deployed parameters?
- Could the result affect previously recorded Signal messages?
- One commenter suggests only highly targeted people need worry about later decryption. (MC15)

**Reception.** The practical meaning of the attack led both ranking and replies, with the extent of traffic collection drawing the largest deeper exchange.

#### [Post-quantum encryption adoption](https://news.ycombinator.com/item?id=50693569)

2026-11-29 · 433 points · 211 comments · [linked article](https://radar.cloudflare.com/post-quantum)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe a Cloudflare dashboard tracking PQC adoption, including support at origin servers and figures by country.

**Stand-out comments.**

- A commenter discusses competing rumors about RSA and lattice schemes and proposes combining three key-exchange algorithms. The comment substantiates neither rumored break. (top-level rank 1, 15 replies, [comment](https://news.ycombinator.com/item?id=50698349))
- A commenter reports seeing 28.7% origin support and asks whether large providers or a long tail of older sites explain the figure. (top-level rank 3, 17 replies, [comment](https://news.ycombinator.com/item?id=50694305))
- A commenter says resistance to quantum attacks offers no guarantee against new mathematics discovered with AI. (top-level rank 7, 103 replies, [comment](https://news.ycombinator.com/item?id=50694698))
- A commenter claims confidence in encryption requires a proof that P differs from NP. The comment offers no justification for that prerequisite. (reply, 57 replies, [comment](https://news.ycombinator.com/item?id=50694769))

**Questions and misconceptions.**

- Can an operator check PQC support for an individual domain?
- One commenter expects modern server software and operating systems to deliver PQC almost automatically. (MC18)
- One commenter speculates that an AI lab has already broken RSA. (MC01)

**Reception.** Rumors ranked first, but the question of AI-assisted mathematical discoveries drew far more replies than the adoption figures.

#### [Show HN: PQCrypta Proxy: Rust proxy with HTTP/3, QUIC, hybrid post-quantum TLS](https://news.ycombinator.com/item?id=50591024)

2026-11-21 · 47 points · 25 comments · [linked article](https://github.com/PQCrypta/pqcrypta-proxy)

**The post.** The project describes a Rust reverse proxy supporting HTTP/3 over QUIC and hybrid X25519 and ML-KEM-768 key exchange. Its README says operators can terminate TLS, re-encrypt traffic to a backend or pass connections through.

**Stand-out comments.**

- A commenter asks what advantage would justify switching from an existing proxy. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=50637511))
- A commenter claims a personal static site could be safer over plain HTTP because TLS adds implementation complexity. Replies challenge that assessment. (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=50638041))
- A commenter says the project runs the proxy on its own services and asks operators what would encourage or rule out deployment. (top-level rank 6, 13 replies, [comment](https://news.ycombinator.com/item?id=50591147))
- A commenter says the project’s cookie prompt prevented them from reading even the homepage header. (reply, 7 replies, [comment](https://news.ycombinator.com/item?id=50636455))

**Questions and misconceptions.**

- What does the proxy offer operators already using Caddy?
- One commenter says PQC is too distant a concern to justify changing components. (MC04)

**Reception.** The comparison with existing proxies ranked first, while the request for operator feedback drew the most replies, several about obstacles to evaluating the project.

#### [Merkle Tree Certificates](https://news.ycombinator.com/item?id=50583134)

2026-11-20 · 40 points · 13 comments · [linked article](https://datatracker.ietf.org/doc/draft-ietf-plants-merkle-tree-certs/)

**The post.** The IETF draft integrates public logging into X.509 certificates. It describes a size optimization for up-to-date clients.

**Stand-out comments.**

- A commenter claims certificates would last at most seven days and urges automated renewal. (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=50587413))
- A commenter disputes that limit, citing 47 days for Chrome and attributing seven days to an Apple announcement. (reply, 1 reply, [comment](https://news.ycombinator.com/item?id=50591444))

**Questions and misconceptions.**

- What does the tree add to certificate chains?
- Is ACME the only issuance option? (new)

**Reception.** The lifetime claim and a request for a plain-language explanation each drew three replies.

#### [(Post-Quantum) Cryptographic Right Answers](https://news.ycombinator.com/item?id=50055409)

2026-10-12 · 111 points · 32 comments · [linked article](https://words.filippo.io/right-answers/)

**The post.** The author updates a developer guide to cryptographic choices, recommending hybrid X25519 and ML-KEM-768 key exchange while retaining familiar symmetric algorithms. The guide presents 2029 as a consensus transition target and distinguishes its general advice from requirements under specific compliance regimes.

**Stand-out comments.**

- A commenter says the guide helps developers follow changes without keeping up with TLS working-group correspondence. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=50062254))
- A commenter asks why SHA-256 remains a default recommendation when length-extension attacks make some uses easy to get wrong. (top-level rank 2, 6 replies, [comment](https://news.ycombinator.com/item?id=50063028))
- A commenter says HMAC addresses the keyed-hashing concern and cites hardware support as a reason to retain SHA-2. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=50063076))
- A commenter claims PQC diverts resources from more valuable work, a judgment other commenters dispute. (top-level rank 9, 6 replies, [comment](https://news.ycombinator.com/item?id=50060952))

**Questions and misconceptions.**

- When would the larger ML-KEM-1024 and X448 combination be appropriate?
- Why does the backup advice favor restic over rclone?

**Reception.** Appreciation for the guide ranked first, while SHA-256 and the value of PQC work each drew six replies.

#### [France's Anssi Will Block PQC-Free Products from Certification Starting 2027](https://news.ycombinator.com/item?id=48994116)

2026-07-21 · 106 points · 61 comments · [linked article](https://postquantum.com/security-pqc/anssi-pqc-certification-2027/)

**The post.** The article reports that France’s ANSSI plans to require PQC for products entering qualification in 2027. An October update says the author had yet to see implementing text specifying the products, schemes or effective date, and distinguishes qualification eligibility from permission to sell in France.

**Stand-out comments.**

- A commenter says PQC means post-quantum cryptography and points readers to a NIST introduction. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=48997198))
- A commenter predicts that viable quantum computers will still be absent in 2050 and that migration will slow TLS connections. Both are forecasts. (top-level rank 5, 46 replies, [comment](https://news.ycombinator.com/item?id=48995024))
- A commenter says equipment can remain in service for decades, explaining why an organization might require cryptographic inventories and PQC in new purchases well before an anticipated threat. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=48997215))

**Questions and misconceptions.**

- What happens to products that already hold a qualification?
- One commenter treats a long expected wait for viable quantum computers as grounds to defer migration. (MC04)

**Reception.** The acronym explanation ranked first without replies, while the 2050 prediction drew 46 and prompted debate over procurement lead times.

#### [Show HN: Ekko – post-quantum E2EE layer for Instagram, WhatsApp, Telegram Web](https://news.ycombinator.com/item?id=48986762)

2026-07-21 · 10 points · 10 comments · [linked article](https://useekko.app/)

**The post.** Ekko says its extension encrypts messages inside existing chats using hybrid key exchange. Both participants need the extension.

**Stand-out comments.**

- A commenter says the design recalls earlier encryption tools for SMS. (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=48993140))
- A commenter says finding someone else to try it with is a barrier. (top-level rank 2, 2 replies, [comment](https://news.ycombinator.com/item?id=48989474))

**Questions and misconceptions.**

- What does sending an encrypted message look like?
- How much AI helped build the app?

**Reception.** The SMS comparison, adoption concerns and request for a demonstration each drew two replies.

#### [A Post-Quantum Future for Let's Encrypt](https://news.ycombinator.com/item?id=48385114)

2026-06-03 · 320 points · 167 comments · [linked article](https://letsencrypt.org/2026/06/03/pq-certs)

**The post.** Let’s Encrypt proposes signing certificates in batches and distributing batch signatures to browsers separately. It says Merkle Tree Certificates would keep TLS handshakes small and make public logging part of issuance.

**Stand-out comments.**

- A commenter says planning for quantum attacks recalls a fictional system that physically distributes pieces of one-time pads. (top-level rank 1, 47 replies, [comment](https://news.ycombinator.com/item?id=48386547))
- A commenter says the design could improve performance but would leave operators with less experience and fewer established tools. (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=48385874))
- A commenter asks how researchers can design protection before knowing what a practical quantum computer could do. (top-level rank 13, 60 replies, [comment](https://news.ycombinator.com/item?id=48385569))
- A commenter says theoretical models already describe quantum operations well enough to inform a threat model. (reply, 22 replies, [comment](https://news.ycombinator.com/item?id=48385635))

**Questions and misconceptions.**

- How long would a new server wait for its first certificate under batch issuance?
- One commenter suspects the proposed algorithms contain government backdoors. (MC05)
- One commenter assumes encrypting data twice preserves confidentiality if either algorithm fails. (MC25)

**Reception.** The question about modeling future computers drew the most replies, followed by the first-ranked science-fiction comparison.

#### [A Gentle Introduction to Lattice-Based Cryptography \[pdf\]](https://news.ycombinator.com/item?id=48318624)

2026-05-29 · 183 points · 19 comments · [linked article](https://cryptography101.ca/wp-content/uploads/lattice-based-cryptography.pdf)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe the PDF as an introduction to lattice cryptography and suggest resources for readers trying to understand the mathematics behind ML-KEM.

**Stand-out comments.**

- A commenter says guides to polynomials, linear algebra and the number theoretic transform helped them implement ML-KEM from its specification. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=48346081))
- A commenter asks what background would make the paper accessible to a beginner. (top-level rank 4, 3 replies, [comment](https://news.ycombinator.com/item?id=48346768))
- A commenter jokes that readers may need life extension to see a quantum computer capable of breaking cryptography. Replies dispute the implied timeline. (top-level rank 6, 6 replies, [comment](https://news.ycombinator.com/item?id=48344276))
- A commenter says Chrome and Firefox already use hybrid X25519 and ML-KEM key agreement by default. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=48344410))

**Questions and misconceptions.**

- Can problems involving lattices be reduced to problems involving error-correcting codes?
- How much should a secret’s required lifetime affect concern about future decryption?

**Reception.** Learning resources ranked highly, while the joke about quantum timelines drew the most replies and prompted discussion of current deployments.

#### [Coldkey – Post-quantum age key generation and paper backup tool](https://news.ycombinator.com/item?id=48144410)

2026-05-15 · 23 points · 13 comments · [linked article](https://github.com/pike00/coldkey)

**The post.** Coldkey says it generates hybrid ML-KEM-768 and X25519 keys for age. Its printable backup includes QR codes and transcribable key text.

**Stand-out comments.**

- A commenter says printing should be separate from key generation. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=48299076))
- A commenter asks whether an undisclosed quantum breakthrough explains growing PQC adoption, offering no evidence. (top-level rank 3, 9 replies, [comment](https://news.ycombinator.com/item?id=48145568))

**Questions and misconceptions.**

- Why use Docker when the key stays on the host?
- Could concern about later decryption explain adoption?

**Reception.** The printing critique ranked first, but adoption timing drew nine replies.

#### [Quantum Key Distribution (QKD) and Quantum Cryptography (QC)](https://news.ycombinator.com/item?id=48025828)

2026-05-05 · 49 points · 23 comments · [linked article](https://www.nsa.gov/Cybersecurity/Quantum-Key-Distribution-QKD-and-Quantum-Cryptography-QC/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe the NSA page as guidance against relying on quantum key distribution and discuss how communicating parties would authenticate each other.

**Stand-out comments.**

- A commenter says UK and European agencies favor PQC and see limited uses for QKD, citing their published guidance. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=48026179))
- A commenter claims slow PQC standardization created an opening for QKD vendors and that some products fell short on eavesdropping protection. The comment gives no product examples. (top-level rank 3, 9 replies, [comment](https://news.ycombinator.com/item?id=48027265))
- A commenter says QKD security proofs assume an authenticated classical channel and specific behavior from the quantum hardware, conditions that can be difficult to achieve in practice. (reply, 8 replies, [comment](https://news.ycombinator.com/item?id=48027398))

**Questions and misconceptions.**

- Commenters describe vendors presenting QKD as a complete answer to the risk of later decryption. (MC21)
- If authentication already requires a shared secret, what additional protection does QKD provide?

**Reception.** The agency comparison ranked first, while the claims about commercial equipment drew the longest exchange about authentication and hardware assumptions.

#### [GnuPG – post-quantum crypto landing in mainline](https://news.ycombinator.com/item?id=47907018)

2026-04-26 · 174 points · 57 comments · [linked article](https://lists.gnupg.org/pipermail/gnupg-announce/2026q2/000504.html)

**The post.** The GnuPG release announcement identifies Kyber, also called ML-KEM, as a main addition to the 2.5 series alongside improvements for 64-bit Windows. It urges users to move to 2.5.19 because the 2.4 series was due to reach end of life within two months.

**Stand-out comments.**

- A commenter says the brief release note makes a change once portrayed as a threat to privacy look routine. (top-level rank 1, 5 replies, [comment](https://news.ycombinator.com/item?id=47907779))
- A commenter reports concerns about compatibility with IETF standards and questions whether the divergence was deliberate. Replies disagree about how it arose. (top-level rank 5, 24 replies, [comment](https://news.ycombinator.com/item?id=47908514))
- A commenter says ML-KEM-768 can be faster than X25519 in computation while its larger keys can add overhead for small payloads. (reply, 9 replies, [comment](https://news.ycombinator.com/item?id=47907955))

**Questions and misconceptions.**

- Does this release combine ML-KEM-768 with X25519, and could the X25519 key stay on existing hardware?
- One commenter suggests nobody would want to read their encrypted email. (MC15)

**Reception.** The concise announcement drew the first-ranked reaction, while standards compatibility drew the most replies.

#### [Cloudflare targets 2029 for full post-quantum security](https://news.ycombinator.com/item?id=47675625)
2026-04-07 · 386 points · 108 comments · [linked article](https://blog.cloudflare.com/post-quantum-roadmap/)

**The post.** Cloudflare says it has moved its target for post-quantum security, including authentication, to 2029 after researchers lowered estimates for attacking elliptic curves. It reports that over 65% of human traffic to Cloudflare already uses post-quantum encryption.

**Stand-out comments.**

- A commenter says Cloudflare can let browsers and backend systems upgrade on different schedules, drawing a parallel with HTTPS adoption (top-level rank 1, 16 replies, [comment](https://news.ycombinator.com/item?id=47677520))
- A commenter asks what working quantum systems have actually broken (top-level rank 6, 42 replies, [comment](https://news.ycombinator.com/item?id=47677147))
- A commenter says internal connections between services can be harder to migrate because they often use older TLS software and longer-lived certificates (top-level rank 7, 0 replies, [comment](https://news.ycombinator.com/item?id=47680101))
- A commenter questions the security of post-quantum algorithms. Replies dispute whether a weakness found in one candidate casts doubt on other designs (reply, 26 replies, [comment](https://news.ycombinator.com/item?id=47677283))

**Questions and misconceptions.**

- Should SSH users replace their keys now? (new)
- Will older devices slow down without hardware acceleration for the new algorithms? (new)
- One commenter interprets the attention as speculative investment hype. (MC03)

**Reception.** The rollout comparison ranked first, while the request for evidence from working hardware drew 42 replies and opened a debate about confidence in PQC.

#### [A cryptography engineer's perspective on quantum computing timelines](https://news.ycombinator.com/item?id=47662234)
2026-04-06 · 551 points · 248 comments · [linked article](https://words.filippo.io/crqc-timeline/)

**The post.** The author says lower resource estimates for attacking elliptic curves changed their assessment of how much migration time remains. They argue for deploying post-quantum signatures alongside key exchange now, even where protocols still assume signatures are small.

**Stand-out comments.**

- A commenter says ML-KEM key establishment in TLS and SSH deserves priority because an adversary could record traffic now for later decryption (top-level rank 1, 39 replies, [comment](https://news.ycombinator.com/item?id=47664342))
- A commenter asks why quantum forecasts appear to skip the progressively larger factoring demonstrations seen with classical computers (top-level rank 2, 23 replies, [comment](https://news.ycombinator.com/item?id=47665042))
- A commenter says the time needed to specify, deploy, and rotate authentication keys could already consume the remaining window (reply, 25 replies, [comment](https://news.ycombinator.com/item?id=47664435))
- A commenter says hybrid algorithms would keep attacks expensive even after capable machines arrive. Replies challenge the assumption that those costs would stay high for a decade (reply, 24 replies, [comment](https://news.ycombinator.com/item?id=47665123))

**Questions and misconceptions.**

- Can deployment of post-quantum signatures wait if preparations begin now? (MC12)
- Is a combined scheme always at least as secure as its strongest component? (MC25)

**Reception.** Key establishment led the ranking, while the reply counts suggest sustained disagreement over when to switch signatures and whether to retain classical algorithms.

#### [Safeguarding cryptocurrency by disclosing quantum vulnerabilities responsibly](https://news.ycombinator.com/item?id=47582418)
2026-03-31 · 88 points · 35 comments · [linked article](https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/)

**The post.** Google reports lower estimates for the qubits and gates a future machine would need to break 256-bit elliptic-curve cryptography. It says it used a zero-knowledge proof to support the estimates while withholding the circuits, and urges blockchains to prepare for migration.

**Stand-out comments.**

- A commenter says a second paper released that week also examines how error correction and circuit design affect the resources needed (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=47583128))
- A commenter says most readers can wait for a demonstration factoring arbitrary 32-bit integers and predicts at least another decade afterward. Replies dispute that forecast (top-level rank 2, 6 replies, [comment](https://news.ycombinator.com/item?id=47583719))
- A commenter asks why the disclosure emphasizes cryptocurrency over HTTPS and digital signatures, and speculates about market manipulation. A reply rejects that interpretation (top-level rank 9, 8 replies, [comment](https://news.ycombinator.com/item?id=47583240))

**Questions and misconceptions.**

- Can preparation wait because practical attacks are still many years away? (MC04)
- How much scrutiny should a scheme receive before the absence of a known quantum attack warrants calling it resistant? (new)

**Reception.** The second paper ranked first without replies, while the cryptocurrency focus and the proposed factoring milestone drew the most argument.

#### [Robust and efficient quantum-safe HTTPS](https://news.ycombinator.com/item?id=47183396)
2026-02-27 · 119 points · 25 comments · [linked article](https://security.googleblog.com/2026/02/cultivating-robust-and-efficient.html)

**The post.** Google says Chrome is testing certificates that let a server send a compact proof that its certificate belongs to a tree signed by a certificate authority. It describes an experiment with Cloudflare backed by existing X.509 certificates and plans for a dedicated Chrome root store in 2027.

**Stand-out comments.**

- A commenter says Open Quantum Safe offers a way to experiment with browsers, servers, and command-line clients (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=47205420))
- A commenter says ML-KEM addresses passive interception and identifies server authentication as the part of HTTPS discussed here (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=47206683))
- A commenter questions the redesign, estimating the delay for a hypothetical 160 KB chain from connection bandwidth alone (top-level rank 4, 14 replies, [comment](https://news.ycombinator.com/item?id=47208874))
- A commenter says that estimate misses time spent waiting for acknowledgments when the chain exceeds TCP’s initial congestion window (reply, 7 replies, [comment](https://news.ycombinator.com/item?id=47209082))

**Questions and misconceptions.**

- Which default parameters should operators choose? (new)
- Can a server safely increase its initial congestion window enough to send the entire chain at once? (new)

**Reception.** Experimentation tools ranked first, while the bandwidth estimate drew 14 replies debating what actually delays a new connection.

#### [Shor's algorithm: the one quantum algo that ends RSA/ECC tomorrow](https://news.ycombinator.com/item?id=46075219)
2025-11-28 · 68 points · 35 comments · [linked article](https://blog.ellipticc.com/posts/what-is-shors-algorithm-and-why-its-the-single-biggest-threat-to-classical-cryptography/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an explanation of how Shor’s algorithm threatens RSA and elliptic-curve cryptography, followed by a recommendation to move anything that must last more than ten years to pure PQC.

**Stand-out comments.**

- A commenter says records for factoring small numbers are a poor measure of progress and points to the ability to compute reliably with logical qubits as a better indicator (top-level rank 1, 5 replies, [comment](https://news.ycombinator.com/item?id=46078237))
- A commenter says the explanation was accessible but questions the recommendation to move long-lived uses directly to pure PQC (top-level rank 2, 2 replies, [comment](https://news.ycombinator.com/item?id=46079099))
- A commenter says the headline depends on practical hardware that might never arrive. A reply disputes the physical-qubit estimate the commenter cites for RSA-2048 (top-level rank 5, 17 replies, [comment](https://news.ycombinator.com/item?id=46077209))

**Questions and misconceptions.**

- Should all long-lived uses move directly to pure post-quantum algorithms? (MC26)
- Would reliable logical qubits bring rapid progress, or would wiring and measurement still limit scale? (new)

**Reception.** How to measure progress ranked first, while the challenge to the headline’s timeline drew the largest exchange, with 17 replies.

#### [ML-KEM Mythbusting](https://news.ycombinator.com/item?id=46074183)
2025-11-27 · 43 points · 14 comments · [linked article](https://keymaterial.net/2025/11/27/ml-kem-mythbusting/)

**The post.** The author describes changes from Kyber to ML-KEM. They argue its parameters cannot conceal a backdoor usable only by its designer.

**Stand-out comments.**

- A commenter suspects NSA influence could enable downgrades, without substantiating that motive (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=46076898))
- A commenter says ML-KEM establishes keys and distinguishes it from certificate signatures (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=46075336))

**Questions and misconceptions.**

- Did the NSA steer the standard toward a weakness? (MC05)
- When would bandwidth savings justify omitting the classical exchange? (new)

**Reception.** NSA suspicion ranked first, while certificate signatures prompted the longest exchange.

#### [Kyber vs. RSA-2048](https://news.ycombinator.com/item?id=45999912)
2025-11-21 · 11 points · 11 comments · [linked article](https://blog.ellipticc.com/posts/kyber-vs-rsa-2048/)

**The post.** Article not retrieved; summarized from the title and discussion. A commenter describes implementing Kyber for encrypted browser messaging.

**Stand-out comments.**

- A commenter asks whether the examples were tested after a Python import failed (reply, 1 reply, [comment](https://news.ycombinator.com/item?id=46002990))
- A commenter says only the RSA example was tested initially and reports changing the Kyber library (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=46003348))

**Questions and misconceptions.**

- Would the published Kyber example run? (new)
- Does punctuation establish that AI generated an article? (new)

**Reception.** Suspected AI authorship drew five replies, more than the implementation discussion.

#### [Keeping the Internet fast and secure: introducing Merkle Tree Certificates](https://news.ycombinator.com/item?id=45740214)
2025-10-28 · 215 points · 91 comments · [linked article](https://blog.cloudflare.com/bootstrap-mtc/)

**The post.** Cloudflare says post-quantum keys and signatures could add tens of kilobytes to a TLS handshake when repeated across a certificate chain. It proposes testing Merkle Tree Certificates with Chrome to reduce how much authentication data a server sends.

**Stand-out comments.**

- A commenter asks whether telling servers which tree heads a browser has fetched could help them recognize that browser across sites. Replies disagree about how much this would reveal (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=45742317))
- A commenter asks how curl and custom HTTP clients would obtain updates as browser vendors take on more responsibility for certificate validation (top-level rank 3, 2 replies, [comment](https://news.ycombinator.com/item?id=45746648))
- A commenter claims the phase precision required by Shor’s algorithm makes attacks on modern cryptography implausible. Replies treat the limits of scaling as unsettled (top-level rank 4, 12 replies, [comment](https://news.ycombinator.com/item?id=45743424))

**Questions and misconceptions.**

- Could distributing certificate-validation data separately from the handshake reveal browsing activity? (new)
- Do certificates negotiate the session key, and could an attacker recover that key without seeing the exchange? (new)

**Reception.** Browser fingerprinting ranked first, while quantum feasibility drew 12 replies and the privacy of distributing validation data drew 11.

#### [Can someone explain why Bitcoin isn't crashing due to quantum?](https://news.ycombinator.com/item?id=45701682)
2025-10-25 · 11 points · 53 comments

**The post.** The author predicts that accelerating progress could put Bitcoin at risk as early as 2027–2028. They ask why institutional investors continue to hold it at its current price if they can foresee that risk.

**Stand-out comments.**

- A commenter says a practical attack is probably decades away, offering a competing forecast without establishing a date (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=45703911))
- A commenter says a soft fork could introduce quantum-resistant addresses and assumes everyone would move their coins. Other commenters question what happens to holders who miss the transition (top-level rank 2, 0 replies, [comment](https://news.ycombinator.com/item?id=45702930))
- A commenter says a near-term break would have consequences well beyond Bitcoin and expects a switch to resistant algorithms (top-level rank 6, 10 replies, [comment](https://news.ycombinator.com/item?id=45701723))
- A commenter says the price could reflect investors assigning a low probability to a break in 2027–2028 (reply, 8 replies, [comment](https://news.ycombinator.com/item?id=45701862))

**Questions and misconceptions.**

- Is a quantum attack certain enough to make a Bitcoin price collapse inevitable? (MC32)
- How would holders establish ownership if their public keys became vulnerable during migration? (new)

**Reception.** The skeptical forecast ranked first, but the prospect of switching algorithms drew the longest exchange, including disagreement about what Bitcoin’s price reveals.

#### [Signal Protocol and Post-Quantum Ratchets](https://news.ycombinator.com/item?id=45451527)
2025-10-02 · 637 points · 285 comments · [linked article](https://signal.org/blog/spqr/)

**The post.** Signal says its earlier upgrade added a quantum-resistant secret when a chat began. Its new Sparse Post Quantum Ratchet refreshes secrets during the conversation alongside the existing Double Ratchet, with the aim of protecting earlier messages and letting later messages regain confidentiality after a compromise.

**Stand-out comments.**

- A commenter says the risk of someone taking control of a phone number deserves higher priority. Replies dispute what control of the number would mean for account security (top-level rank 1, 74 replies, [comment](https://news.ycombinator.com/item?id=45454478))
- A commenter asks what extra protection the ratchet provides and whether it slows message delivery (top-level rank 4, 45 replies, [comment](https://news.ycombinator.com/item?id=45451754))
- A commenter says the relevant threat is someone recording encrypted conversations now because their contents could still matter years later (reply, 41 replies, [comment](https://news.ycombinator.com/item?id=45452217))

**Questions and misconceptions.**

- Does a ratchet help if a compromised device also holds readable message history? (new)
- One commenter read the announcement as implying that a future quantum computer could decrypt every earlier Signal message. (new)

**Reception.** Phone-number identification led the ranking and drew 74 replies, while the request for a plain-language explanation of the ratchet drew 45.

#### [Why haven't quantum computers factored 21 yet?](https://news.ycombinator.com/item?id=45082587)

2025-08-31 · 340 points · 197 comments · [linked article](https://algassert.com/post/2500)

**The post.** The author estimates that the illustrated circuit for factoring 21 uses over 100 times as many entangling gates as the circuit for 15. They attribute much of the gap to shortcuts specific to 15, where most modular multiplications can be skipped.

**Stand-out comments.**

- A commenter says a plausible future attack on RSA or elliptic-curve cryptography is reason to prepare even with an uncertain hardware timeline. (top-level rank 1, 6 replies, [comment](https://news.ycombinator.com/item?id=45083990))
- A commenter asks how many gates a cryptographically useful factorization would require and whether such a machine is feasible this century. (top-level rank 2, 73 replies, [comment](https://news.ycombinator.com/item?id=45083253))
- A commenter says the answer depends on the target number and the design of the machine. (reply, 40 replies, [comment](https://news.ycombinator.com/item?id=45084350))
- A commenter cites an estimate of seven billion Toffoli gates for RSA-2048 and points to error correction as a requirement for that calculation. (reply, 18 replies, [comment](https://news.ycombinator.com/item?id=45085735))

**Questions and misconceptions.**

- Does the jump from 15 to 21 imply that circuit requirements grow faster than any polynomial?
- One commenter suggests that a sufficiently large RSA key could provide post-quantum protection. (MC09)

**Reception.** The case for preparing under uncertainty ranked first, while the feasibility of factoring cryptographically relevant numbers drew the longest exchange.

#### [OpenSSH Post-Quantum Cryptography](https://news.ycombinator.com/item?id=44863242)

2025-08-11 · 446 points · 127 comments · [linked article](https://www.openssh.com/pq.html)

**The post.** OpenSSH says it has offered post-quantum key agreement by default since version 9.0 to protect recorded sessions against later decryption. It describes a warning in 10.1 when a connection negotiates classical key exchange and advises checking server support and configuration.

**Stand-out comments.**

- A commenter says the important design choice is retaining X25519 alongside ML-KEM so the classical component still offers protection if ML-KEM weakens. (top-level rank 1, 17 replies, [comment](https://news.ycombinator.com/item?id=44863764))
- A commenter questions the pace of adoption, assuming larger keys impose substantial network and CPU costs. Replies dispute that estimate for SSH. (top-level rank 2, 68 replies, [comment](https://news.ycombinator.com/item?id=44863450))
- A commenter says the extra work concerns session key agreement and expects little overhead for the connection as a whole. (reply, 40 replies, [comment](https://news.ycombinator.com/item?id=44863549))
- A commenter says a hybrid can withstand an algorithmic flaw while adding opportunities for implementation bugs. Their estimate of the increase is unverified. (reply, 14 replies, [comment](https://news.ycombinator.com/item?id=44864064))

**Questions and misconceptions.**

- One commenter assumes PQC key sizes make deployment prohibitively expensive. (MC28)
- When will post-quantum keys be available for host and user authentication?

**Reception.** The hybrid design ranked first, while its cost and the urgency of adoption drew the most replies.

#### [Quantum Scientists Have Built a New Math of Cryptography](https://news.ycombinator.com/item?id=44684212)

2025-07-25 · 39 points · 11 comments · [linked article](https://www.quantamagazine.org/quantum-scientists-have-built-a-new-math-of-cryptography-20250725/)

**The post.** Quanta describes a possible quantum foundation for cryptography if classical one-way functions fail. The result depends on conjectures.

**Stand-out comments.**

- A commenter says the analogies obscure the result and links the paper. (top-level rank 1, 9 replies, [comment](https://news.ycombinator.com/item?id=44685134))
- A commenter asks whether the result concerns symmetric or public-key encryption. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=44685305))

**Questions and misconceptions.**

- Would the construction work if P equals NP?
- Does it have a practical application?

**Reception.** The critique of the article’s clarity drew nearly all the discussion.

#### [Debunking NIST's calculation of the Kyber-512 security level (2023)](https://news.ycombinator.com/item?id=44320435)

2025-06-19 · 59 points · 21 comments · [linked article](https://blog.cr.yp.to/20231003-countcorrectly.html)

**The post.** The author challenges NIST’s calculation of Kyber-512’s security level. The excerpt lists a follow-up disputing the gate counts used in that calculation but gives no derivation to evaluate.

**Stand-out comments.**

- A commenter asks whether NIST formally acknowledged or rebutted the alleged error and says they know of neither response. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=44343336))
- A commenter asks for the source of a comparison with Bitcoin mining. Replies challenge the hash function used in the commenter’s estimate and discuss what counts as a bit operation. (top-level rank 3, 4 replies, [comment](https://news.ycombinator.com/item?id=44326238))
- A commenter says they expected machine-checked proofs at every step to rule out this kind of error. (top-level rank 4, 11 replies, [comment](https://news.ycombinator.com/item?id=44322640))
- A commenter speculates that political influence or payment favored Kyber over NTRU, without offering evidence. (reply, 9 replies, [comment](https://news.ycombinator.com/item?id=44323399))

**Questions and misconceptions.**

- One commenter implies that machine-checked proofs necessarily prevent errors in security estimates. (new)
- Some commenters suspect deliberate interference by the NSA in algorithm selection. (MC05)

**Reception.** The request for NIST’s response ranked first, while the longest exchange moved from proof practices to institutional trust.

#### [A first successful factorization of RSA-2048 integer by D-Wave quantum computer](https://news.ycombinator.com/item?id=43952396)

2025-05-11 · 28 points · 20 comments · [linked article](https://www.sciopen.com/article/10.26599/TST.2024.9010028)

**The post.** The authors report using a D-Wave quantum annealer to factor a specially constructed class of 2,048-bit integers. They say they expressed factoring as an optimization problem and give ten examples from that class.

**Stand-out comments.**

- A commenter says the factors differ at just two specified bit positions and argues that classical factoring methods could exploit that restriction. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=43953466))
- A commenter says the headline initially led them to expect the factors of the particular RSA-2048 challenge number. On reading the results, they withdrew that interpretation. (top-level rank 2, 0 replies, [comment](https://news.ycombinator.com/item?id=43953599))
- A commenter claims the headline serves investors and that breaking RSA is quantum computing’s only plausible use. The motive is unverified, and a reply disputes the claim about uses. (top-level rank 7, 5 replies, [comment](https://news.ycombinator.com/item?id=43953623))

**Questions and misconceptions.**

- The headline prompted the belief that the RSA-2048 challenge number had been factored. (new)
- One commenter attributes claims of quantum progress to efforts to attract investors. (MC03)

**Reception.** The restrictions on the factors dominated the highest-ranked comments, while the claim about quantum computing’s only use drew the most replies.

#### [NIST selects HQC as fifth algorithm for post-quantum encryption](https://news.ycombinator.com/item?id=43332944)

2025-03-11 · 164 points · 57 comments · [linked article](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)

**The post.** NIST says it selected HQC as a backup for ML-KEM because HQC relies on error-correcting codes and ML-KEM uses structured lattices. NIST expected a final HQC standard in 2027 and recommended continuing migration to its 2024 standards.

**Stand-out comments.**

- A commenter points readers to NIST’s report explaining the selection. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=43333462))
- A commenter says HQC is the fifth PQC selection overall and the second key encapsulation mechanism. The other three selections concern signatures. (top-level rank 2, 0 replies, [comment](https://news.ycombinator.com/item?id=43337138))
- A commenter asks whether systems should use several post-quantum algorithms together in case one proves weak, and how urgently recorded HTTPS traffic needs protection. (top-level rank 3, 32 replies, [comment](https://news.ycombinator.com/item?id=43333739))
- A commenter suggests nesting encrypted channels. Other replies dispute whether combining algorithms safely is that straightforward. (reply, 12 replies, [comment](https://news.ycombinator.com/item?id=43335791))

**Questions and misconceptions.**

- One commenter assumes that nesting encrypted channels is a straightforward way to gain protection from several algorithms. (new)
- How likely is it that quantum-resistant algorithms will be needed by 2050?

**Reception.** The decision report ranked first, while the proposal to use several algorithms together prompted the largest exchange.

#### [China and US rapidly developing quantum computers, yet Bitcoin is still $90k](https://news.ycombinator.com/item?id=43290791)

2025-03-07 · 5 points · 13 comments

**The post.** The author questions Bitcoin’s price given reported quantum progress. They ask whether holders should sell.

**Stand-out comments.**

- A commenter questions how soon enough error-corrected qubits will exist. (top-level rank 1, 6 replies, [comment](https://news.ycombinator.com/item?id=43290934))
- A commenter predicts AI will accelerate development enough within years, without substantiating that timeline. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=43291158))

**Questions and misconceptions.**

- How many usable qubits are within reach?
- One commenter argues that quantum progress makes Bitcoin’s decline inevitable. (MC32)

**Reception.** The hardware timeline drew the longest exchange.

#### [Elephant in the room: Quantum computers will destroy Bitcoin](https://news.ycombinator.com/item?id=43188345)

2025-02-26 · 4 points · 17 comments

**The post.** The author predicts that quantum computers will break Bitcoin’s cryptography within five years and doubts the network can migrate in time to preserve its value. They speculate that this risk explains a price decline.

**Stand-out comments.**

- A commenter says miners have a financial incentive to coordinate an upgrade. Whether they would succeed remains open. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=43188517))
- A commenter claims that all conventional blockchains have a post-quantum hard fork pending. A reply asks for the Bitcoin proposal, which the discussion does not identify. (top-level rank 3, 6 replies, [comment](https://news.ycombinator.com/item?id=43188681))
- A commenter claims exposure is limited to older pay-to-public-key holdings, estimated at under 9% of supply. A reply challenges that limit because spending can also reveal a public key. (top-level rank 4, 7 replies, [comment](https://news.ycombinator.com/item?id=43188439))

**Questions and misconceptions.**

- The author assumes quantum progress will make Bitcoin lose its value. (MC32)
- Which transaction types expose a public key, and when does exposure begin?

**Reception.** The argument about miners’ incentives ranked first, while claims about exposed holdings and a pending fork drew the most replies.

#### [Tuta Launches Post Quantum Cryptography for Email (2024)](https://news.ycombinator.com/item?id=43132040)

2025-02-21 · 48 points · 29 comments · [linked article](https://tuta.com/blog/post-quantum-cryptography)

**The post.** Tuta says it introduced TutaCrypt for new accounts in March 2024, combining Kyber and X25519 to protect messages against later decryption. Its stated threat model covers an attacker who records messages now and excludes active quantum tampering during an exchange.

**Stand-out comments.**

- A commenter claims migration requires decrypting and re-encrypting all previous data. A reply says some designs allow just the protection around a master key to change. (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=43171927))
- A commenter asks how users can verify server-supplied public keys independently. Their account of missing verification rests on an earlier check. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=43175775))
- A commenter says the post-quantum label made them less inclined to trust the product. (top-level rank 7, 12 replies, [comment](https://news.ycombinator.com/item?id=43169666))

**Questions and misconceptions.**

- What protection applies when a recipient uses a different mail service?
- One commenter treats the post-quantum label as a marketing ploy. (MC03)
- Another doubts anyone would collect ordinary email for later decryption. (MC15)

**Reception.** Migration costs ranked first, but skepticism about the product language drew the most replies.

#### [Ask HN: TLS 1.3 and Post-Quantum Encryption for HN?](https://news.ycombinator.com/item?id=42555328)

2024-12-31 · 15 points · 12 comments

**The post.** The author reports connecting over TLS 1.2 and asks about upgrading. They also ask whether Hacker News should adopt PQC.

**Stand-out comments.**

- A commenter favors enabling TLS 1.3 and retiring older options. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=42555407))
- A commenter claims frequent certificate renewal would suffice. Replies question what renewal does for key exchange. (top-level rank 2, 5 replies, [comment](https://news.ycombinator.com/item?id=42555378))

**Questions and misconceptions.**

- One commenter suggests that frequent renewal would protect recorded sessions. (new)
- Who controls key exchange?

**Reception.** Certificate renewal drew the longest exchange.

#### [PQConnect: Automated Post-Quantum End-to-End Tunnels](https://news.ycombinator.com/item?id=42521905)

2024-12-27 · 70 points · 17 comments · [linked article](https://www.pqconnect.net/)

**The post.** PQConnect says it can protect traffic between computers running its software while existing applications continue to operate. It describes how a server operator can advertise support so clients can establish a tunnel.

**Stand-out comments.**

- A commenter says discovery depends on observing DNS responses and questions whether it works with encrypted DNS or forged responses. A reply says the paper considers forgery but questions its mitigations. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=42527065))
- A commenter says they would prefer to build the tunnel over QUIC because the current design inspects DNS traffic inside the Linux networking stack. (top-level rank 2, 0 replies, [comment](https://news.ycombinator.com/item?id=42526454))
- A commenter asks whether the source is available. Replies point to a downloadable archive and a repository. (top-level rank 6, 3 replies, [comment](https://news.ycombinator.com/item?id=42524094))

**Questions and misconceptions.**

- What changes does installation make to a host’s networking configuration, and could they disrupt a production system?
- How does a client discover a compatible server when it cannot inspect the DNS response?

**Reception.** Discovery and network integration ranked highest, while source availability and credit for the software each drew three replies.

#### [What Is Post-Quantum Cryptography? – NIST](https://news.ycombinator.com/item?id=41383843)

2024-08-28 · 47 points · 45 comments · [linked article](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography)

**The post.** NIST explains why a sufficiently powerful quantum computer could threaten cryptography used to protect confidential data. It describes its first finalized PQC standards and the structured lattices and hash functions on which they rely.

**Stand-out comments.**

- A commenter points readers to Streamlined NTRU Prime as an expert recommendation. (top-level rank 1, 16 replies, [comment](https://news.ycombinator.com/item?id=41386027))
- A commenter asks which other cryptographers endorse that recommendation. (reply, 8 replies, [comment](https://news.ycombinator.com/item?id=41386089))
- A commenter asks whether anyone has added PQC to a WebRTC system with end-to-end encryption. (top-level rank 3, 1 reply, [comment](https://news.ycombinator.com/item?id=41388098))
- A commenter asks how long a successful break of widely used encryption might remain secret before the public learned of it. (top-level rank 4, 18 replies, [comment](https://news.ycombinator.com/item?id=41385424))

**Questions and misconceptions.**

- One commenter attributes NIST’s push for PQC to vendor pressure without offering evidence. (MC03)
- Another claims that the transition is an opportunity to introduce backdoors, also without offering evidence. (MC05)

**Reception.** The NTRU Prime recommendation ranked first, while the question about a secret cryptographic break drew slightly more replies.

#### [Cryptographic Right Answers: Post Quantum Edition](https://news.ycombinator.com/item?id=41254094)

2024-08-15 · 109 points · 49 comments · [linked article](https://www.latacora.com/blog/2024/07/29/crypto-right-answers-pq/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an update to a cryptography advice series that compares post-quantum key sizes and identifies software already using PQC.

**Stand-out comments.**

- A commenter says the tables give key sizes in bytes, a unit readers could easily mistake for bits. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=41254670))
- A commenter asks the authors to commit to a review date so readers can judge whether the advice is current. (top-level rank 2, 6 replies, [comment](https://news.ycombinator.com/item?id=41254361))
- A commenter asks whether a classical scheme could put a time limit on decrypting captured traffic. (top-level rank 4, 9 replies, [comment](https://news.ycombinator.com/item?id=41254833))
- A commenter asks how advice revised every few years can guide a decision meant to protect data for 30 years. (top-level rank 9, 17 replies, [comment](https://news.ycombinator.com/item?id=41254507))

**Questions and misconceptions.**

- Which implementations are ready for production, and how can an operator tell whether a custom build is secure?
- One commenter assumes that later decryption of recorded traffic is the only practical reason to consider PQC. (new)

**Reception.** The key-size reminder ranked first, while the question about the useful life of cryptographic advice drew the most replies.

#### [NIST Announces Post-Quantum Cryptography Standards](https://news.ycombinator.com/item?id=41239571)
2024-08-13 · 87 points · 32 comments · [linked article](https://spectrum.ieee.org/post-quantum-cryptography-2668949802)

**The post.** IEEE Spectrum reports that NIST released three post-quantum standards, with a fourth to follow. The article gives two reasons to begin migration early: devices may stay in service for years, and an adversary could keep encrypted records until it can decrypt them.

**Stand-out comments.**

- A commenter asks whether the standards support combining established and newer methods so that a weakness in one would still leave protection. (top-level rank 1, 10 replies, [comment](https://news.ycombinator.com/item?id=41272627))
- A commenter suggests encrypting one scheme’s output with the other. A subsequent reply challenges that proposed construction. (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=41272681))
- A commenter says nesting encryption can introduce pitfalls and points to the separate roles of key exchange and data encryption in TLS. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=41272735))
- A commenter asks whether Ed25519 would resist a quantum computer. (top-level rank 9, 5 replies, [comment](https://news.ycombinator.com/item?id=41273547))

**Questions and misconceptions.**

- How should users choose among the announced and forthcoming schemes? (new)
- Some commenters suspect the new standards may contain deliberate weaknesses. (MC05)

**Reception.** The first-ranked question drew the most replies, with the argument centering on whether nesting two schemes delivers the protection users expect.

#### [Quantum Cryptography Has Everyone Scrambling](https://news.ycombinator.com/item?id=41213387)
2024-08-11 · 62 points · 24 comments · [linked article](https://spectrum.ieee.org/quantum-key-distribution)

**The post.** IEEE Spectrum reports on quantum key distribution (QKD) research in China, India, the European Union and the United States. It describes how communicating parties could use photon measurements to establish a shared key and asks how QKD might fit alongside post-quantum algorithms.

**Stand-out comments.**

- A commenter distinguishes QKD hardware from lattice-based PQC and claims cryptography engineers generally dismiss QKD. The thread offers no evidence of a profession-wide consensus. (top-level rank 1, 5 replies, [comment](https://news.ycombinator.com/item?id=41213780))
- A commenter says two practical questions are how far a QKD link can reach and how each endpoint verifies who is at the other end. (top-level rank 2, 0 replies, [comment](https://news.ycombinator.com/item?id=41214077))
- A commenter asks what quantum computers can currently do after hearing earlier publicity about them. (top-level rank 6, 7 replies, [comment](https://news.ycombinator.com/item?id=41213956))

**Questions and misconceptions.**

- A commenter challenges the belief that QKD solves the same migration problem as post-quantum public-key algorithms. (MC21)
- A commenter asks whether a one-time pad is a means of authentication, confusing it with a one-time password. (new)

**Reception.** The distinction between QKD and PQC ranked first, while the question about current quantum hardware drew the most replies.

#### [Quantum is unimportant to post-quantum](https://news.ycombinator.com/item?id=40845945)
2024-07-01 · 110 points · 67 comments · [linked article](https://blog.trailofbits.com/2024/07/01/quantum-is-unimportant-to-post-quantum/)

**The post.** Trail of Bits argues that relying on a wider range of mathematical problems would benefit cryptography even if quantum computers never threaten existing keys. It cites revisions to estimates of RSA key strength as an example of how confidence can change.

**Stand-out comments.**

- A commenter cites attacks on two purported NIST finalists to challenge the claim that newer schemes are safer. Replies dispute whether SIKE counted as a finalist. (top-level rank 1, 17 replies, [comment](https://news.ycombinator.com/item?id=40850470))
- A commenter says larger keys and signatures make deployment harder and questions whether flexibility improves security. (top-level rank 2, 8 replies, [comment](https://news.ycombinator.com/item?id=40847170))
- A commenter says the article’s argument for benefits beyond quantum resistance changed their view of why migration was worth pursuing. (top-level rank 3, 27 replies, [comment](https://news.ycombinator.com/item?id=40847374))
- A commenter says finding a weakness while a candidate is still under evaluation shows the review process doing its job. (reply, 16 replies, [comment](https://news.ycombinator.com/item?id=40850804))

**Questions and misconceptions.**

- One commenter suggests PQC would offer protection if P equals NP. (new)
- Could early standardization lock users into schemes that lack features they need? (new)

**Reception.** Skepticism about safety ranked first, while the comment endorsing benefits beyond quantum resistance drew the most replies.

#### [Post-quantum cryptography is too damn big](https://news.ycombinator.com/item?id=39796349)
2024-03-23 · 168 points · 120 comments · [linked article](https://dadrian.io/blog/posts/pqc-signatures-2024/)

**The post.** The author argues that post-quantum key exchange can protect captured traffic, while authenticating a TLS connection presents a different size problem. In the author’s example, one ML-DSA public key exceeds the combined size of five signatures and two public keys in a conventional handshake.

**Stand-out comments.**

- A commenter suggests serving public assets over HTTP with integrity checks to detect tampering. Replies question the privacy cost. (top-level rank 1, 22 replies, [comment](https://news.ycombinator.com/item?id=39798085))
- A commenter says memory and computing limits on small embedded devices matter more than a slower web handshake. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=39802145))
- A commenter suggests sending a hash of an intermediate certificate’s signature so clients can request the certificate only when it is missing from their cache. (top-level rank 10, 3 replies, [comment](https://news.ycombinator.com/item?id=39797771))
- A commenter asks whether operators could wait for clearer signs of a practical quantum threat before deploying defenses. (top-level rank 11, 20 replies, [comment](https://news.ycombinator.com/item?id=39798014))

**Questions and misconceptions.**

- How large is handshake overhead relative to a whole web page? (new)
- Is quantum communication inherently unbreakable? (new)

**Reception.** Serving public assets over HTTP and waiting for clearer evidence of a threat drew the two largest discussions, with 22 and 20 replies respectively.

#### [Google's threat model for post-quantum cryptography](https://news.ycombinator.com/item?id=39672583)
2024-03-11 · 255 points · 73 comments · [linked article](https://bughunters.google.com/blog/5108747984306176/google-s-threat-model-for-post-quantum-cryptography)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters say Google recommends stateful tokens where practical and considers different signature schemes for firmware and software.

**Stand-out comments.**

- A commenter says keeping token state on the server avoids having to fit a large post-quantum signature into a cookie. (top-level rank 1, 25 replies, [comment](https://news.ycombinator.com/item?id=39673739))
- A commenter says uncertainty about quantum hardware still leaves a reason to prepare because developing and testing cryptographic schemes takes years. (top-level rank 2, 14 replies, [comment](https://news.ycombinator.com/item?id=39676248))
- A commenter asks whether a fundamental constraint prevents post-quantum signatures from being short. (reply, 9 replies, [comment](https://news.ycombinator.com/item?id=39674348))

**Questions and misconceptions.**

- Why does Google recommend SPHINCS+ for firmware while also listing a Dilithium hybrid for software? (new)
- Would separating names, accounts and addresses into distinct databases make stolen records harder to connect? (new)
- One commenter assumes a future quantum computer could decrypt all encrypted internet traffic. (new)

**Reception.** The first-ranked comment drew 25 replies, with readers debating cookie size and the cost of carrying signatures on small requests.

#### [Kyber](https://news.ycombinator.com/item?id=39464490)
2024-02-22 · 32 points · 10 comments · [linked article](https://pq-crystals.org/kyber/)

**The post.** The project describes Kyber as a lattice-based key encapsulation mechanism with three parameter sets. It recommends pairing Kyber with established key exchange.

**Stand-out comments.**

- A commenter says KyberSlash appears specific to implementations. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=39486045))
- A commenter asks whether Signal and iMessage use Kyber to encrypt messages. (top-level rank 2, 4 replies, [comment](https://news.ycombinator.com/item?id=39486005))

**Questions and misconceptions.**

- Why use Kyber instead of AES-256 or Ed25519? (new)
- Does KyberSlash affect the specification itself? (new)

**Reception.** Implementation security and Kyber’s role in messaging each drew four replies.

#### [Show HN: filippo.io/mlkem768 – Post-Quantum Cryptography for the Go Ecosystem](https://news.ycombinator.com/item?id=39214743)
2024-02-01 · 315 points · 93 comments · [linked article](https://words.filippo.io/dispatches/mlkem768/)

**The post.** The author describes implementing ML-KEM-768 in Go from the draft specification to see whether it was sufficient to produce interoperable code. The post says the code follows the specification’s notation to ease review and was intended for an opt-in Go TLS experiment.

**Stand-out comments.**

- A commenter says another Go library for quantum-resistant cryptography had recently been discontinued, making the release timely. (top-level rank 1, 7 replies, [comment](https://news.ycombinator.com/item?id=39216134))
- A commenter asks how close quantum hardware is to making this work necessary and whether the terminology reflects a change in capability. (top-level rank 2, 21 replies, [comment](https://news.ycombinator.com/item?id=39215815))
- A commenter asks whether writing the implementation entirely in Go exposes it to timing or power side channels. (top-level rank 4, 4 replies, [comment](https://news.ycombinator.com/item?id=39215646))
- A commenter says matching the draft’s Greek symbols makes it easier for reviewers to compare the code with the specification. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=39216205))

**Questions and misconceptions.**

- Should independent implementations be left to established projects such as OpenSSL? (new)
- One commenter asks whether the NSA deliberately weakened Kyber-512, a suspicion another reply rejects. (MC05)

**Reception.** The library withdrawal ranked first, while hardware readiness drew the most replies and the choice of variable names drew 14.

## Before 2024 (55 threads)

#### [Show HN: Forward Email – Open-Source Quantum Safe Encrypted Email Service](https://news.ycombinator.com/item?id=38788948)
2023-12-28 · 35 points · 14 comments · [linked article](https://forwardemail.net/en)

**The post.** Forward Email advertises open-source email hosting. It says it encrypts each mailbox with ChaCha20-Poly1305.

**Stand-out comments.**

- A commenter says DeltaChat group read receipts can exhaust a daily sending allowance. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=38798203))
- A commenter asks whether mail waits in plaintext while IMAP is disconnected. That detail is unconfirmed. (top-level rank 4, 0 replies, [comment](https://news.ycombinator.com/item?id=38798181))

**Questions and misconceptions.**

- What evidence supports the quantum-safety claim? (new)
- Could public-key encryption protect waiting mail? (new)

**Reception.** The sending-limit warning ranked first, while the quantum-safety pitch drew six replies.

#### [Java implementation of a quantum computing resistant cryptographic algorithm](https://news.ycombinator.com/item?id=37984404)
2023-10-23 · 267 points · 55 comments · [linked article](https://github.com/mthiim/dilithium-java)

**The post.** The repository presents an experimental Java implementation of the Dilithium 3.1 signature scheme. Its README says developers can try signing and verification through Java’s standard cryptography interface and distinguishes this version from the draft ML-DSA standard.

**Stand-out comments.**

- A commenter says the project was a programming exercise and reports that it passed the supplied test cases. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=37989764))
- A commenter asks whether to pair a new signature scheme with RSA or ECDSA while confidence in the newer scheme develops. (top-level rank 3, 36 replies, [comment](https://news.ycombinator.com/item?id=37984957))
- A commenter says the gap between available hardware and the qubit count they believe necessary leaves time to wait. The estimate is unverified. (reply, 17 replies, [comment](https://news.ycombinator.com/item?id=37985004))
- A commenter says the prospect of storing traffic for later decryption argues for a shorter timeline for protecting confidential data. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=37985163))

**Questions and misconceptions.**

- Can production work wait because current quantum hardware is too small? (MC04)
- What would a quantum computer capable of breaking elliptic-curve cryptography mean for Bitcoin? (new)

**Reception.** The project explanation ranked first, while the question about combining signatures drew 36 replies and widened into a debate about timing.

#### [Debunking NIST's calculation of the Kyber-512 security level](https://news.ycombinator.com/item?id=37756656)
2023-10-03 · 468 points · 199 comments · [linked article](https://blog.cr.yp.to/20231003-countcorrectly.html)

**The post.** The author challenges NIST’s calculation of Kyber-512’s security level. The excerpt lists addition and multiplication as topics but contains only the blog index, so readers cannot assess the calculation from it.

**Stand-out comments.**

- A commenter says independent teams designed the candidates and competitors and academics did much of the analysis, while NIST ran the competition. (top-level rank 1, 48 replies, [comment](https://news.ycombinator.com/item?id=37757935))
- A commenter says the author’s accusatory tone makes it hard to infer deception from a failure to respond. (top-level rank 2, 22 replies, [comment](https://news.ycombinator.com/item?id=37758566))
- A commenter asks what an agency would gain by deliberately selecting a weak algorithm if others could discover the weakness. The thread offers speculation about intent. (top-level rank 3, 27 replies, [comment](https://news.ycombinator.com/item?id=37757760))
- A commenter says independent submissions still leave NIST discretion over which candidate wins and gains adoption. (reply, 18 replies, [comment](https://news.ycombinator.com/item?id=37758682))

**Questions and misconceptions.**

- Does the evaluation give users a conservative lower bound on Kyber-512’s security? (new)
- Some commenters suspect NIST or the NSA deliberately promoted an algorithm they could break. (MC05)

**Reception.** The first-ranked explanation of who designed and reviewed Kyber drew the most replies, many concerning how much discretion NIST retained.

#### [Quantum Resistance and the Signal Protocol](https://news.ycombinator.com/item?id=37571919)
2023-09-19 · 292 points · 129 comments · [linked article](https://signal.org/blog/pqxdh/)

**The post.** Signal introduces PQXDH, an upgrade to its X3DH key agreement protocol. Signal says messages captured today could be decrypted if sufficiently powerful quantum computers become available, even years after the conversation ends.

**Stand-out comments.**

- A commenter welcomes retaining classical cryptography but claims interference between qubits will prevent anyone from building a machine capable of breaking public-key cryptography. Replies dispute that prediction. (top-level rank 1, 63 replies, [comment](https://news.ycombinator.com/item?id=37574928))
- A commenter asks whether interference alone settles the question, drawing an analogy with error correction in classical computers. Other replies dispute how far that analogy holds. (reply, 19 replies, [comment](https://news.ycombinator.com/item?id=37575322))
- A commenter says the specification still relies on classical cryptography for mutual authentication and asks why the upgrade stops there. (top-level rank 10, 1 reply, [comment](https://news.ycombinator.com/item?id=37575842))

**Questions and misconceptions.**

- Could adding qubits to existing designs be enough, or would breaking modern cryptography require a different architecture? (new)
- A commenter doubts the need for migration because a sufficiently powerful quantum computer will never work. (MC04)
- How long should an ordinary chat remain confidential? (new)

**Reception.** The first-ranked comment drew 63 replies, with the sharpest disagreement over whether interference puts a practical ceiling on quantum computing.

#### [Ask HN: How long until quantum computers break 512 bit RSA/ECDSA? 1024 bit?](https://news.ycombinator.com/item?id=37213529)
2023-08-21 · 13 points · 5 comments

**The post.** The author asks for timelines by algorithm and key size. They request detailed estimates.

**Stand-out comments.**

- A commenter says 512-bit RSA had already been broken (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=37214931)).
- A commenter says the available data cannot support a timeline (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=37215191)).

**Questions and misconceptions.**

- Does factoring 512-bit RSA require a quantum computer? (new)
- Is 1,024-bit RSA safe against conventional attacks? (new)

**Reception.** The first-ranked comment drew an acknowledgment about 512-bit RSA and a follow-up about 1,024-bit keys.

#### [Rosenpass – formally verified post-quantum WireGuard](https://news.ycombinator.com/item?id=34969760)
2023-02-28 · 285 points · 80 comments · [linked article](https://github.com/rosenpass/rosenpass)

**The post.** The project says Rosenpass establishes a symmetric key, supplies it through WireGuard’s preshared-key feature and refreshes it every two minutes while WireGuard carries the traffic. It reports a symbolic protocol analysis using ProVerif and says a cryptographic security proof is still in progress.

**Stand-out comments.**

- A commenter asks how Rosenpass and its proofs compare with earlier post-quantum WireGuard projects (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=34972663)).
- A commenter asks whether formal verification protects the implementation against buffer overflows (top-level rank 3, 29 replies, [comment](https://news.ycombinator.com/item?id=34970465)).
- A commenter says the symbolic analysis does not cover buffer overflows and credits Rust with preventing them. Other replies dispute that guarantee (reply, 15 replies, [comment](https://news.ycombinator.com/item?id=34970914)).
- A commenter asks what Rosenpass adds to WireGuard’s existing preshared-key option (top-level rank 5, 12 replies, [comment](https://news.ycombinator.com/item?id=34970263)).

**Questions and misconceptions.**

- Had conventional attacks already defeated nearly all proposed post-quantum algorithms? (MC06)
- Could refreshing a preshared key briefly interrupt VPN traffic? (new)

**Reception.** The comparison with earlier work ranked first, but the scope of verification drew the most discussion, particularly over what Rust guarantees.

#### [Show HN: Moochacha, quantum-safe file encryption (analyzed by Frama-C)](https://news.ycombinator.com/item?id=34917164)
2023-02-23 · 75 points · 24 comments · [linked article](https://codeberg.org/markdascher/moochacha)

**The post.** The project describes deriving each file’s encryption key from a shared secret keyfile and a random seed. It reports analyzing the C code with Frama-C and warns that the tool is unsafe for real data. The documentation says anyone who unlocks the keyfile can decrypt every file protected by it.

**Stand-out comments.**

- A commenter says the project began as an exercise in writing safer C and asks reviewers whether the keyfile design can protect output when a password is weak (top-level rank 1, 11 replies, [comment](https://news.ycombinator.com/item?id=34917204)).
- A commenter asks what distinguishes the tool’s quantum resistance from that of other symmetric encryption (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=34928711)).
- A commenter says tripling the first block’s size makes it possible to pad encrypted files to sizes the earlier format could not represent (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=34930288)).

**Questions and misconceptions.**

- Is every symmetric encryption scheme safe from quantum decryption? (new)
- Would compatibility with OpenSSL meaningfully increase confidence in this implementation? (new)

**Reception.** The first-ranked request for design review drew 11 replies, including a discussion of C verification tools, while the separate question about quantum resistance drew three.

#### [Breaking RSA with a quantum computer?](https://news.ycombinator.com/item?id=34235350)
2023-01-03 · 259 points · 152 comments · [linked article](https://www.schneier.com/blog/archives/2023/01/breaking-rsa-with-a-quantum-computer.html)

**The post.** The article describes a paper reporting that ten qubits helped factor numbers up to 48 bits and estimating that 372 physical qubits could challenge RSA-2048. In updates, the author questions the extrapolation because the researchers had not demonstrated that their method scales or offers a quantum speedup.

**Stand-out comments.**

- A commenter says the analysis appears to rely on disputed assumptions about how a classical factoring method performs on larger numbers (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=34237218)).
- A commenter says Shor’s factoring paper offers a useful comparison because it bounds the chance of success even when some starting values fail (top-level rank 2, 18 replies, [comment](https://news.ycombinator.com/item?id=34237886)).
- A commenter asks why a sudden collapse of encryption and digital authentication has not inspired a thriller (top-level rank 5, 54 replies, [comment](https://news.ycombinator.com/item?id=34236830)).
- A commenter says data that must remain confidential for years warrants migration planning regardless of whether this method scales (top-level rank 17, 24 replies, [comment](https://news.ycombinator.com/item?id=34236917)).

**Questions and misconceptions.**

- Would moving to 4,096- or 8,192-bit RSA suffice? (MC09)
- What would a break of RSA-2048 imply for elliptic curves? (new)

**Reception.** Doubts about scaling ranked first, while the fictional collapse scenario drew the largest exchange, including discussion of how banks could distribute one-time pads.

#### [“Quantum-Safe” Crypto Hacked by 10-Year-Old PC](https://news.ycombinator.com/item?id=32523584)
2022-08-19 · 370 points · 176 comments · [linked article](https://spectrum.ieee.org/quantum-safe-encryption-hacked)

**The post.** IEEE Spectrum reports that researchers broke SIKE in four minutes on a ten-year-old desktop. It identifies SIKE as one of four candidates undergoing further review after NIST announced its initial selections.

**Stand-out comments.**

- A commenter points to a podcast and transcript in which specialists discuss the mathematics behind the SIKE result (top-level rank 1, 17 replies, [comment](https://news.ycombinator.com/item?id=32524248)).
- A commenter recommends a less dramatic account of the review process (top-level rank 2, 25 replies, [comment](https://news.ycombinator.com/item?id=32524360)).
- A commenter asks whether the weakness was a deliberate backdoor. The discussion offers no evidence of intent (top-level rank 15, 25 replies, [comment](https://news.ycombinator.com/item?id=32524168)).
- A commenter says a protocol can change algorithms by issuing a new version and argues that letting peers negotiate among cipher suites has caused problems (reply, 11 replies, [comment](https://news.ycombinator.com/item?id=32525570)).

**Questions and misconceptions.**

- Was SIKE deliberately weakened before deployment? (MC05)
- Could recorded SIDH key exchanges be recovered, and would that affect Tor? (new)

**Reception.** The specialist interview ranked first, while the alternative account and the backdoor speculation each drew 25 replies, with sustained disagreement over how protocols should replace algorithms.

#### [NIST’s Post-Quantum Cryptography Standards](https://news.ycombinator.com/item?id=32384425)
2022-08-08 · 42 points · 11 comments · [linked article](https://www.schneier.com/blog/archives/2022/08/nists-post-quantum-cryptography-standards.html)

**The post.** The article presents late discoveries of weaknesses as a benefit of public review. It urges designers to make algorithms replaceable.

**Stand-out comments.**

- A commenter favors flexible choices, sensible defaults and prompt retirement of obsolete algorithms (top-level rank 1, 6 replies, [comment](https://news.ycombinator.com/item?id=32385089)).
- A commenter asks how negotiation can prevent an attacker from forcing a weaker choice (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=32386936)).

**Questions and misconceptions.**

- Are all the selections compromised by NSA influence? A commenter suspects this without evidence (MC05).
- Should every deployment retain a classical layer for two decades? (MC26)

**Reception.** The first-ranked comment drew the longest exchange, over downgrade attacks.

#### [NSA, NIST, and post-quantum crypto: my second lawsuit against the US government](https://news.ycombinator.com/item?id=32360533)
2022-08-05 · 974 points · 425 comments · linked article at blog.cr.yp.to (plain http, not linked)

**The post.** The author announces a second lawsuit against the US government concerning NSA and NIST’s post-quantum project. The excerpt contains the blog index. A commenter quoting the post says the suit sought records about possible NSA influence after a freedom-of-information request produced none.

**Stand-out comments.**

- A commenter points readers to the court docket and says the filings can be read free of charge (top-level rank 1, 22 replies, [comment](https://news.ycombinator.com/item?id=32361752)).
- A commenter says the cryptographic concerns seem overstated but expresses confidence in the lawyers pursuing the records (top-level rank 2, 105 replies, [comment](https://news.ycombinator.com/item?id=32361664)).
- A commenter asks which allegations the skeptic disputes and requests an explanation (reply, 88 replies, [comment](https://news.ycombinator.com/item?id=32363521)).
- A commenter says NIST should answer the records request and rejects speculation that a researcher was bribed to weaken a submission. The discussion supplies no evidence of bribery (reply, 87 replies, [comment](https://news.ycombinator.com/item?id=32363853)).

**Questions and misconceptions.**

- Should NIST be disregarded as a compromised standards body? (MC05)
- Would multiplying RSA key lengths by ten address the concern? (MC09)
- What prevents an agency from withholding records until sued? (new)

**Reception.** The docket link ranked first, while the 105-reply exchange centered on how to distinguish suspicions of interference from the case for releasing records.

#### [Post-quantum encryption contender is taken out by single-core PC and 1 hour](https://news.ycombinator.com/item?id=32317865)
2022-08-02 · 122 points · 53 comments · [linked article](https://arstechnica.com/information-technology/2022/08/sike-once-a-post-quantum-encryption-contender-is-koed-in-nist-smackdown/)

**The post.** Ars Technica reports that researchers recovered a SIKE key in about an hour on a conventional PC. The article says SIKE was still under review and that the attack did not affect the four algorithms NIST had already selected.

**Stand-out comments.**

- A commenter challenges the article’s inference that the break illustrates a risk of standardization, saying designers can devise schemes they cannot break themselves (top-level rank 1, 11 replies, [comment](https://news.ycombinator.com/item?id=32320184)).
- A commenter says finding a weakness during evaluation is the selection process working as intended (top-level rank 3, 1 reply, [comment](https://news.ycombinator.com/item?id=32318663)).
- A commenter says it is worrying that an ordinary computer could defeat a scheme designed to withstand a quantum one (reply, 10 replies, [comment](https://news.ycombinator.com/item?id=32320746)).
- A commenter questions the suggestion that RSA offers a firmer guarantee, saying its security assumption is also unproven (reply, 3 replies, [comment](https://news.ycombinator.com/item?id=32320108)).

**Questions and misconceptions.**

- What would happen if conventional attacks also broke the remaining candidates? (new)
- Does RSA have a security proof that the newer candidates lack? (new)

**Reception.** The first-ranked comment and its 10-reply rebuttal suggest the main disagreement concerned what SIKE’s failure said about the review process.

#### [NIST announces preliminary winners of post-quantum competition](https://news.ycombinator.com/item?id=32273327)
2022-07-29 · 87 points · 33 comments · [linked article](https://www.feistyduck.com/bulletproof-tls-newsletter/issue_91_nist_announces_preliminary_winners_of_post-quantum_competition)

**The post.** The newsletter reports that unresolved patent agreements could lead NIST to select NTRU in place of Kyber. It describes tradeoffs among the signature selections, including Falcon’s small signatures and demanding implementation requirements, and the larger signatures produced by SPHINCS+.

**Stand-out comments.**

- A commenter points readers to the Kyber and Dilithium project pages, distinguishing encryption from signing (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=32273926)).
- A commenter says large public keys would burden some applications and notes that SPHINCS+ poses a different size problem for signatures (top-level rank 3, 0 replies, [comment](https://news.ycombinator.com/item?id=32277366)).
- A commenter asks why NIST’s choices should carry weight after the controversy over its earlier random-number generator (top-level rank 7, 9 replies, [comment](https://news.ycombinator.com/item?id=32274762)).
- A commenter says organizations required to comply with NIST standards have a practical reason to follow its decisions (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=32275104)).

**Questions and misconceptions.**

- How settled was the choice of Kyber while patent agreements were pending? (new)
- Does the earlier controversy make NIST untrustworthy? (MC05)

**Reception.** Project links and congratulations ranked highest, while the challenge to NIST’s credibility drew the most replies of any top-level comment.

#### [NIST Announces First Four Quantum-Resistant Cryptographic Algorithms](https://news.ycombinator.com/item?id=31990696)
2022-07-05 · 176 points · 56 comments · [linked article](https://www.nist.gov/news-events/news/2022/07/nist-announces-first-four-quantum-resistant-cryptographic-algorithms)

**The post.** NIST announces its selection of Kyber for encryption and Dilithium, Falcon and SPHINCS+ for digital signatures. It describes SPHINCS+ as a backup because its security rests on hash functions, while the other three rely on structured lattices. NIST encourages experimentation while the specifications are still being drafted.

**Stand-out comments.**

- A commenter says an introductory book chapter explains the ideas behind the selections and points readers to a separate introduction to one-time signatures (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=31996819)).
- A commenter asks for an alternative standards body, alleging past NIST cooperation with NSA on backdoors. Replies dispute whether NIST knowingly cooperated (top-level rank 2, 40 replies, [comment](https://news.ycombinator.com/item?id=31992257)).
- A commenter says a competition can earn trust through the researchers who enter it and the teams behind the winning designs (reply, 13 replies, [comment](https://news.ycombinator.com/item?id=31994063)).

**Questions and misconceptions.**

- Can NIST’s selections be trusted given its history with NSA? (MC05)
- Would quantum resistance also protect a scheme if P equaled NP? (new)

**Reception.** The introductory resource ranked first, while the question about trusting NIST drew the largest exchange, with 40 replies.

#### [NIST announces first PQC algoritms to be standardized](https://news.ycombinator.com/item?id=31990276)
2022-07-05 · 182 points · 126 comments · [linked article](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/G0DoD7lkGPk)

**The post.** NIST says it selected four algorithms for standardization and would circulate drafts for public comment. It says Falcon addresses cases where Dilithium signatures are too large, while SPHINCS+ gives users a signature scheme based on different mathematical assumptions.

**Stand-out comments.**

- A commenter says PQC stands for post-quantum cryptography. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=31991165))
- A commenter asks whether OpenSSH will adopt Kyber after choosing NTRU Prime. (top-level rank 2, 20 replies, [comment](https://news.ycombinator.com/item?id=31990946))
- A commenter asks when quantum attacks on elliptic-curve cryptography might become practical. (top-level rank 8, 26 replies, [comment](https://news.ycombinator.com/item?id=31991808))
- A commenter asks whether NIST sought alternatives to lattices because of security concerns or differences in speed and size. (top-level rank 9, 30 replies, [comment](https://news.ycombinator.com/item?id=31992693))
- A commenter says an alternative would be valuable if researchers discovered a weakness shared across lattice schemes. (reply, 24 replies, [comment](https://news.ycombinator.com/item?id=31992706))

**Questions and misconceptions.**

- What would NIST’s patent agreements mean for implementations? (new)
- One commenter argues that the history of Dual_EC_DRBG makes reliance on NIST recommendations counterproductive. (MC05)

**Reception.** The acronym explanation ranked first, while the reasons for choosing alternatives to lattices and the timing of quantum attacks drew the most replies.

#### [OpenSSH now uses hybrid post-quantum streamlined NTRU Prime X25519 by default](https://news.ycombinator.com/item?id=30971052)
2022-04-09 · 75 points · 39 comments · [linked article](https://www.openssh.com/txt/release-9.0)

**The post.** The OpenSSH 9.0 release notes say the default key exchange pairs Streamlined NTRU Prime with X25519. The developers say they want to protect recorded SSH sessions against future decryption while retaining X25519 as a safeguard if weaknesses emerge in NTRU Prime.

**Stand-out comments.**

- A commenter asks how to understand the basis for the proposed quantum resistance. (top-level rank 1, 11 replies, [comment](https://news.ycombinator.com/item?id=30972353))
- A commenter raises a concern from research on other lattice schemes, acknowledging that the paper does not directly apply to NTRU Prime. (top-level rank 2, 2 replies, [comment](https://news.ycombinator.com/item?id=30974399))
- A commenter asks how much ciphertext held by security agencies could be decrypted while it still mattered. (top-level rank 3, 14 replies, [comment](https://news.ycombinator.com/item?id=30972301))
- A commenter says organizations could reissue keys and re-encrypt when a threat approaches. A reply challenges what that would accomplish for copies already captured. (reply, 12 replies, [comment](https://news.ycombinator.com/item?id=30972314))

**Questions and misconceptions.**

- Does changing SSH key exchange require replacing existing authentication keys? (new)
- One reply claims 256-bit hashes are already broken without identifying a hash when challenged. (new)

**Reception.** The request for an explanation ranked first, while the fate of stored ciphertext drew the longest exchange.

#### [Breaking 256-Bit Elliptic Curve Encryption with a Quantum Computer](https://news.ycombinator.com/item?id=30272059)
2022-02-09 · 117 points · 48 comments · [linked article](https://www.schneier.com/blog/archives/2022/02/breaking-245-bit-elliptic-curve-encryption-with-a-quantum-computer.html)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an estimate of the physical qubits needed to attack 256-bit elliptic-curve cryptography and discuss what the estimated attack time would mean for Bitcoin keys.

**Stand-out comments.**

- A commenter cites small factoring demonstrations as grounds for expecting a practical elliptic-curve attack to remain distant. Other commenters question that extrapolation. (top-level rank 1, 11 replies, [comment](https://news.ycombinator.com/item?id=30277208))
- A commenter reads the estimate as 13 million physical qubits and asks how quickly repeated doubling could close the gap. The proposed growth rate is speculative. (top-level rank 3, 8 replies, [comment](https://news.ycombinator.com/item?id=30274392))
- A commenter says the ten-minute exposure window applies only to certain Bitcoin payments using fresh keys and raises the case of public keys already visible on the blockchain. (top-level rank 4, 1 reply, [comment](https://news.ycombinator.com/item?id=30274978))

**Questions and misconceptions.**

- One reader had understood elliptic-curve cryptography itself to be quantum-resistant. (new)
- How would a comparable resource estimate for AES using Grover’s algorithm look? (new)

**Reception.** The long-timeline forecast ranked first and drew the most replies, while the prospect of rapid growth in qubit counts also prompted debate.

#### [Plagiarism as a patent amplifier: Understanding the delayed rollout of PQC](https://news.ycombinator.com/item?id=30127785)
2022-01-29 · 44 points · 16 comments · [linked article](https://blog.cr.yp.to/20220129-plagiarism.html)

**The post.** The title links alleged plagiarism and patents to delays in deploying PQC. The retrieved excerpt consists largely of the blog’s index and gives little of the argument behind that allegation.

**Stand-out comments.**

- A commenter claims patenting a cryptographic design guarantees its exclusion from standards, citing OCB. A reply disputes the description of OCB’s patent status. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=30128635))
- A commenter says the author offers a patent claim as a possible explanation for Google ending a PQC experiment. The commenter explicitly leaves that explanation unverified. (top-level rank 5, 7 replies, [comment](https://news.ycombinator.com/item?id=30128642))
- A commenter says the cited reporting establishes permission to retain encrypted traffic indefinitely, leaving actual retention an open question. (top-level rank 4, 0 replies, [comment](https://news.ycombinator.com/item?id=30130291))
- A commenter says an overlooked contribution could fit the account and questions whether the alleged omission was deliberate. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=30131437))

**Questions and misconceptions.**

- Could a buyout have resolved the patent issue, and on what terms? (new)
- Does silence in response to a public allegation establish deliberate deception? (new)

**Reception.** The objection to patenting ranked first, while the proposed explanation for Google’s decision drew the longest exchange, much of it about attribution and intent.

#### [Hackers are stealing data today so quantum computers can crack it in a decade](https://news.ycombinator.com/item?id=29093903)
2021-11-03 · 87 points · 52 comments · [linked article](https://www.technologyreview.com/2021/11/03/1039171/hackers-quantum-computers-us-homeland-security-cryptography/)

**The post.** The article reports that US officials suspect adversaries are collecting encrypted data for possible future decryption. It says the Department of Homeland Security urged organizations to identify their most sensitive data while waiting for vetted, standardized products.

**Stand-out comments.**

- A commenter cites a fictional exchange in which a claim about the time to break a long key depends on the technology assumed. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=29094335))
- A commenter asks how adversaries would obtain the ciphertext in the first place and says the article gives no concrete example. (top-level rank 3, 5 replies, [comment](https://news.ycombinator.com/item?id=29094945))
- A commenter dismisses the concern as fearmongering without addressing the collection scenario. (top-level rank 4, 9 replies, [comment](https://news.ycombinator.com/item?id=29094492))
- A commenter asks whether quantum attacks could put cryptocurrency holdings at risk and how taking funds that way would be treated legally. (top-level rank 6, 6 replies, [comment](https://news.ycombinator.com/item?id=29097249))

**Questions and misconceptions.**

- One commenter considers future decryption a special case because most data loses value quickly. (new)
- Would changing a cryptocurrency’s algorithm also protect coins held at old addresses? (new)

**Reception.** The fictional exchange ranked first, while the dismissal drew the most replies, many of them wordplay about its phrasing.

#### [Toshiba reports milestone in quantum cryptography](https://news.ycombinator.com/item?id=28311935)
2021-08-26 · 123 points · 51 comments · [linked article](https://www3.nhk.or.jp/nhkworld/en/news/20210826_10/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe a demonstration involving quantum key distribution (QKD) and encrypted human genome data, but differ over which part was novel.

**Stand-out comments.**

- A commenter says the reported 600 km distance concerned key distribution and that the genome was encrypted separately. The commenter speculates that the result shows commercial viability. (top-level rank 1, 36 replies, [comment](https://news.ycombinator.com/item?id=28312465))
- A commenter asks how the demonstration compares with earlier Chinese satellite and ground-based QKD systems. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=28312845))
- A commenter asks whether using genome data was itself the claimed milestone. (top-level rank 4, 5 replies, [comment](https://news.ycombinator.com/item?id=28312306))
- A commenter says detecting eavesdropping would still leave the parties needing a way to authenticate who is at the other end of the fiber. (reply, 10 replies, [comment](https://news.ycombinator.com/item?id=28312832))

**Questions and misconceptions.**

- Does establishing a quantum link settle whom to trust at the other end? (MC21)
- Would an intervening switch or router prevent home use even if the link could span the distance? (new)

**Reception.** The explanation of what traveled over the quantum channel ranked first and drew 36 replies, including sustained challenges about authentication.

#### [Falcon – ECDSA and Ed25519 replacement with post-quantum ring signatures](https://news.ycombinator.com/item?id=26348685)
2021-03-04 · 21 points · 10 comments · [linked article](https://falcon-sign.info/)

**The post.** Falcon’s designers describe a signature scheme based on NTRU lattices. They report desktop signing and verification speeds.

**Stand-out comments.**

- A commenter says Falcon’s larger public keys would lengthen SSH authorized-key entries. (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=26349616))
- A commenter asks for Go or Rust implementations to simplify builds. (top-level rank 3, 5 replies, [comment](https://news.ycombinator.com/item?id=26348814))

**Questions and misconceptions.**

- Why is there no 256 variant? (new)
- Is avoiding allocation unusual in Rust? Commenters disagree. (new)

**Reception.** Key size ranked first, while implementation languages drew five replies.

#### [NIST’s Post-Quantum Cryptography Program Enters ‘Selection Round’](https://news.ycombinator.com/item?id=23938736)
2020-07-24 · 107 points · 75 comments · [linked article](https://www.nist.gov/news-events/news/2020/07/nists-post-quantum-cryptography-program-enters-selection-round)

**The post.** NIST says it advanced seven finalists and eight alternates to a third round of public review. It describes the alternates as candidates that might need more study or serve specialized applications, and asks experts to examine both groups.

**Stand-out comments.**

- A commenter links the NIST report and groups the candidates by purpose, distinguishing key establishment from digital signatures. (top-level rank 1, 12 replies, [comment](https://news.ycombinator.com/item?id=23943516))
- A commenter says Classic McEliece has a long history of scrutiny, but its large public keys could limit where it can be used. (top-level rank 2, 22 replies, [comment](https://news.ycombinator.com/item?id=23940198))
- A commenter says RSA can be demonstrated by hand and finds the new candidates harder to explain to students. (top-level rank 4, 24 replies, [comment](https://news.ycombinator.com/item?id=23940598))
- A commenter says a 65 KB key would consume a substantial share of the flash memory on some embedded devices. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=23943210))

**Questions and misconceptions.**

- Which applications can accommodate large public keys and also need protection before their next upgrade? (new)
- Does understanding RSA’s arithmetic by hand extend to understanding its padding and implementation? (new)

**Reception.** The candidate list ranked first, while explaining the algorithms and accommodating McEliece keys drew the longest exchanges.

#### [A Reality Check on Quantum Computers](https://news.ycombinator.com/item?id=21699767)
2019-12-04 · 57 points · 34 comments · [linked article](https://www.wsj.com/articles/a-reality-check-on-quantum-computers-11575041271)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters say the article uses the example of a carbon atom exhibiting its own behavior to question what counts as a demonstration of quantum computation.

**Stand-out comments.**

- A commenter says the atom analogy overlooks the difference between observing a physical experiment and programming a computer to calculate a result. (top-level rank 1, 7 replies, [comment](https://news.ycombinator.com/item?id=21702159))
- A commenter asks for realistic bounds on quantum speedups after hearing estimates ranging from modest gains to almost instant AES-256 decryption. (top-level rank 5, 8 replies, [comment](https://news.ycombinator.com/item?id=21703502))
- A commenter says the analogy captures the limited programmability of the demonstrations. Another reader questions whether the author actually made that point. (reply, 3 replies, [comment](https://news.ycombinator.com/item?id=21706539))
- A commenter says the expected speedup for searching AES keys differs from the one discussed for factoring and discrete logarithms. (reply, 1 reply, [comment](https://news.ycombinator.com/item?id=21704266))

**Questions and misconceptions.**

- One reader reports encountering the claim that a quantum computer could crack AES-256 almost instantly. (MC08)
- Could quantum computers accelerate graph operations used in AI? (new)

**Reception.** The objection to the atom analogy ranked first, while the request for realistic performance estimates drew the most replies.

#### [Don’t Rush Quantum-Proof Encryption, Warns NSA Research Director](https://news.ycombinator.com/item?id=21586996)
2019-11-20 · 123 points · 111 comments · [linked article](https://www.nextgov.com/emerging-tech/2019/11/dont-rush-quantum-proof-encryption-warns-nsa-research-director/161217/)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an NSA research director urging caution about adopting new algorithms while they are still undergoing public review.

**Stand-out comments.**

- A commenter says designers should pair PQC with elliptic-curve cryptography to retain protection if the new algorithm proves weak. (top-level rank 1, 36 replies, [comment](https://news.ycombinator.com/item?id=21588368))
- A commenter questions whether the NSA’s interests align with those of people relying on encryption. (top-level rank 2, 11 replies, [comment](https://news.ycombinator.com/item?id=21587571))
- A commenter says the review process sounds transparent enough for public scrutiny despite their distrust of the agency. (top-level rank 4, 10 replies, [comment](https://news.ycombinator.com/item?id=21587617))
- A commenter says low-power devices may depend on cryptography built into silicon, making algorithm changes difficult over a 20-year hardware plan. (reply, 25 replies, [comment](https://news.ycombinator.com/item?id=21588606))

**Questions and misconceptions.**

- One commenter treats hybrid cryptography as a requirement for every protocol designer. (MC26)
- Several question whether the NSA can be trusted to advise on cryptographic standards. (MC05)

**Reception.** The hybrid proposal ranked first and drew 36 replies, with a sustained disagreement over what low-power hardware could support.

#### [A lattice-based cryptographic library in Go](https://news.ycombinator.com/item?id=21536168)
2019-11-14 · 73 points · 14 comments · [linked article](https://github.com/ldsec/lattigo)

**The post.** The README describes Lattigo as a Go library for multiparty homomorphic encryption. It claims performance comparable to C++ libraries.

**Stand-out comments.**

- A commenter asks how Go achieves the reported C++ performance. (top-level rank 1, 7 replies, [comment](https://news.ycombinator.com/item?id=21536731))
- A commenter suggests avoiding memory allocations helps Go run quickly. (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=21536860))

**Questions and misconceptions.**

- What does secure multiparty computation mean in everyday terms? (new)
- Did the C++ implementations use vector instructions? (new)

**Reception.** The performance question ranked first and drew seven replies, the largest exchange.

#### [Google Achieves Quantum Supremacy. Is Encryption Safe?](https://news.ycombinator.com/item?id=21100983)
2019-09-28 · 38 points · 21 comments · [linked article](https://www.tomshardware.com/news/google-quantum-supremacy-encryption-safe,40489.html)

**The post.** The article reports that Google claimed a 53-qubit processor outperformed classical supercomputers on a particular computation. It emphasizes that error rates also matter when judging what a machine can do.

**Stand-out comments.**

- A commenter points readers to the Financial Times report on which the article relies. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=21102018))
- A commenter says an estimate for breaking AES needs to account for the number of operations as well as the number of logical qubits. (top-level rank 2, 1 reply, [comment](https://news.ycombinator.com/item?id=21101396))
- A commenter asks whether the claim is credible and raises the possibility of academic dishonesty without offering evidence. (top-level rank 8, 10 replies, [comment](https://news.ycombinator.com/item?id=21101147))
- A commenter says a speed advantage on even a task with no practical use could meet the stated scientific goal. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=21101428))

**Questions and misconceptions.**

- Had Google announced the result publicly, or did the reporting still depend on a leak? (new)
- What would qualify as a general-purpose quantum computer? (new)

**Reception.** The source link ranked first, but the challenge to the claim’s credibility drew the longest exchange, including debate over what the experiment demonstrated.

#### [NIST Reveals 26 Algorithms Advancing to the Post-Quantum Crypto ‘Semifinals’](https://news.ycombinator.com/item?id=19149696)
2019-02-13 · 116 points · 55 comments · [linked article](https://www.nist.gov/news-events/news/2019/01/nist-reveals-26-algorithms-advancing-post-quantum-crypto-semifinals)

**The post.** NIST says it narrowed 69 submissions to 26 candidates and asked researchers to test performance on devices ranging from large computers to smart cards. It says it retained several mathematical approaches in case one family proves vulnerable.

**Stand-out comments.**

- A commenter recommends a talk surveying the candidates and the state of post-quantum cryptography. (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=19151197))
- A commenter says recorded HTTPS traffic could reveal information that still matters years later if capable quantum computers become available. (top-level rank 4, 13 replies, [comment](https://news.ycombinator.com/item?id=19153414))
- A commenter says PQC research is prudent despite seeing no near-term path to quantum factoring at a useful scale. Others question that forecast. (top-level rank 5, 13 replies, [comment](https://news.ycombinator.com/item?id=19150308))
- A commenter says even a winning algorithm takes time to reach software libraries and then operating-system distributions. (reply, 12 replies, [comment](https://news.ycombinator.com/item?id=19150466))

**Questions and misconceptions.**

- One commenter considers it naïve to plan for data to remain sensitive far into the future. (new)
- One argues that NIST’s history makes its cryptographic standards untrustworthy. (MC05)

**Reception.** A resource recommendation ranked first, while future exposure of HTTPS traffic and the timeline for quantum factoring each drew 13 replies.

#### [The year in post-quantum crypto \[video\]](https://news.ycombinator.com/item?id=18783226)
2018-12-29 · 62 points · 16 comments · [linked article](https://media.ccc.de/v/35c3-9926-the_year_in_post-quantum_crypto)

**The post.** The talk description reports that 13 of the original 69 NIST submissions had been broken and eight partially broken. It also raises questions about bandwidth, TLS integration, and the basis for selecting second-round candidates.

**Stand-out comments.**

- A commenter shares a link to the presentation slides. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=18790361))
- A commenter claims 21 was the factoring record for a method that could scale to cryptographic sizes. A reply cites a larger result, whose scalability another reply disputes. (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=18788239))
- A commenter speculates that pressure to publish explains some weak submissions. A reply suggests the competition deadline as another explanation. (top-level rank 3, 10 replies, [comment](https://news.ycombinator.com/item?id=18788528))
- A commenter says readers could mistake pqRSA for a serious deployment proposal after others describe it as partly satirical. (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=18790322))

**Questions and misconceptions.**

- Which factoring demonstrations use methods expected to scale?
- Could readers take pqRSA’s submission as a reason to deploy it? (new)
- Would standards arrive in time for infrastructure procurement cycles?

**Reception.** The slides ranked first without replies, while submission quality and the interpretation of pqRSA drew the longest exchange.

#### [Post-quantum cryptography](https://news.ycombinator.com/item?id=18432387)
2018-11-12 · 20 points · 14 comments · [linked article](https://en.wikipedia.org/wiki/Post-quantum_cryptography)

**The post.** The encyclopedia excerpt explains how researchers assess candidate algorithms. It cites long-lived secrets as a reason to begin migration early.

**Stand-out comments.**

- A commenter says broken console signatures could let owners run independent games. (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=18433010))
- A commenter asks which candidates to use for signing and encryption. (top-level rank 3, 3 replies, [comment](https://news.ycombinator.com/item?id=18432792))

**Questions and misconceptions.**

- Which factoring record involves two large prime factors?
- Is Bitcoin quantum-resistant?

**Reception.** Console ownership ranked first and drew as many replies as the implementation question.

#### [A Guide to Post-Quantum Cryptography](https://news.ycombinator.com/item?id=18280572)
2018-10-23 · 70 points · 11 comments · [linked article](https://blog.trailofbits.com/2018/10/22/a-guide-to-post-quantum-cryptography/)

**The post.** The guide considers future decryption of stored ciphertext. It compares candidate schemes by speed, size, and security assumptions.

**Stand-out comments.**

- A commenter says comparing the mathematical problems behind the candidates makes the guide accessible. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=18280602))
- A commenter asks whether sparse matrices could compress learning-with-errors public keys. (top-level rank 4, 2 replies, [comment](https://news.ycombinator.com/item?id=18285648))

**Questions and misconceptions.**

- Can smaller keys also support fast computation?
- Would imposing sparsity preserve security?

**Reception.** Praise ranked first, while the matrix question drew two replies.

#### [Quantum computers will break the encryption that protects the internet](https://news.ycombinator.com/item?id=18262212)
2018-10-20 · 101 points · 97 comments · [linked article](https://www.economist.com/science-and-technology/2018/10/20/quantum-computers-will-break-the-encryption-that-protects-the-internet)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe a threat to internet public-key cryptography and cite the work of updating thousands of applications alongside devices such as cars and electricity meters.

**Stand-out comments.**

- A commenter says quantum speedups apply to specific problems and dismisses the broader concern despite acknowledging the threat to RSA. Replies strongly dispute that conclusion. (top-level rank 1, 42 replies, [comment](https://news.ycombinator.com/item?id=18262688))
- A commenter says the discussion overlooks widely deployed public-key systems, arguing that variants of Shor’s algorithm threaten both RSA and elliptic-curve cryptography. (reply, 29 replies, [comment](https://news.ycombinator.com/item?id=18262794))
- A commenter asks whether increasing parameters, using a larger hash as an example, could preserve existing algorithms. (top-level rank 5, 12 replies, [comment](https://news.ycombinator.com/item?id=18262522))
- A commenter says traffic collected today could still be sensitive when a future attacker attempts decryption. (reply, 7 replies, [comment](https://news.ycombinator.com/item?id=18262734))

**Questions and misconceptions.**

- Can migration wait until a capable quantum computer exists? (MC02)
- Would increasing parameters protect every kind of algorithm? (new)
- A commenter predicts existing cryptocurrencies will break. (MC32)

**Reception.** The dismissal ranked first, and the 29 replies to its rebuttal suggest sustained disagreement about which systems were exposed.

#### [BlackBerry announces a new quantum-resistant code signing service](https://news.ycombinator.com/item?id=18141029)
2018-10-04 · 47 points · 34 comments · [linked article](https://techcrunch.com/2018/10/04/blackberry-races-ahead-of-security-curve-with-quantum-resistant-solution/)

**The post.** TechCrunch reports that BlackBerry announced a code-signing service using Isara’s cryptographic libraries. BlackBerry argues that manufacturers choosing how to verify software for cars and critical infrastructure need to consider attacks those products could face 10 to 15 years later.

**Stand-out comments.**

- A commenter says the report gives too little technical detail and points readers to Isara’s research, including qTESLA. The comment does not establish which scheme the service uses. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=18142082))
- A commenter says they initially assumed widely deployed elliptic-curve cryptography was quantum-resistant and revised that view after reading further. (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=18141347))
- A commenter asks whether people still use BlackBerry phones and whether shops still carry them. (top-level rank 5, 14 replies, [comment](https://news.ycombinator.com/item?id=18141840))

**Questions and misconceptions.**

- Is widely deployed elliptic-curve cryptography already quantum-resistant? (new)
- What evidence supports a candidate’s security against conventional attacks?
- What applications beyond cryptography might motivate quantum computing?

**Reception.** The request for technical detail ranked first, but BlackBerry’s continued presence in the handset market drew the most replies.

#### [Quantum Computing and Cryptography](https://news.ycombinator.com/item?id=17993170)
2018-09-15 · 87 points · 20 comments · [linked article](https://www.schneier.com/blog/archives/2018/09/quantum_computi_2.html)

**The post.** The article argues that a large quantum computer would threaten RSA and discrete-logarithm systems, while longer symmetric keys could still protect data. It describes research into replacement public-key algorithms and treats the hardware timeline as uncertain.

**Stand-out comments.**

- A commenter predicts error correction will make scalable quantum computing impractical. Replies question the basis for that prediction. (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=17999695))
- A commenter asks whether satellite links could broaden access to quantum key distribution and speculates that quantum cryptography might reveal any data breach. A reply challenges the breach-detection claim. (top-level rank 3, 10 replies, [comment](https://news.ycombinator.com/item?id=17998487))
- A commenter asks how a customer would establish a satellite link to a bank in cloudy weather. (reply, 2 replies, [comment](https://news.ycombinator.com/item?id=17999220))
- A commenter says quantum key distribution assumes an authenticated channel and asks how exchanging keys would reveal a compromise elsewhere. (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=17999420))

**Questions and misconceptions.**

- Would quantum key distribution reveal every breach? (new)
- Would it require equipment cooled to near absolute zero? (new)

**Reception.** Doubt about error correction ranked first, while the proposed uses and hardware requirements of quantum key distribution drew the most replies.

#### [Review of Vivek Wadhwa’s Washington Post Column on Quantum Computing](https://news.ycombinator.com/item?id=16369987)
2018-02-13 · 64 points · 49 comments · [linked article](https://www.scottaaronson.com/blog/?p=3645)

**The post.** The review challenges the column’s claim that a laptop would need a thousand years to find the shortest tour through 22 cities. It also disputes the suggestion that a quantum computer could quickly find the answer by trying every route simultaneously.

**Stand-out comments.**

- A commenter says the talk cited by the columnist had itself implied a quantum advantage for the traveling salesman problem. The review’s update distinguishes that implication from the column’s explicit claim. (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=16370926))
- A commenter says readers may notice a newspaper’s errors more readily when it covers a subject they know well. (top-level rank 3, 9 replies, [comment](https://news.ycombinator.com/item?id=16370861))
- A commenter says the columnist appears to have consulted relevant people and suggests letting sources check the finished technical explanation. (top-level rank 6, 12 replies, [comment](https://news.ycombinator.com/item?id=16370769))

**Questions and misconceptions.**

- Can a quantum computer efficiently solve the general traveling salesman problem? (new)
- Does trying every combination at once explain how a quantum algorithm delivers an answer? (new)

**Reception.** The origin of the technical claim ranked first, while the defense of the columnist’s reporting drew the most replies.

#### [Classical Cryptography Will Survive Quantum Computers](https://news.ycombinator.com/item?id=16029108)
2017-12-29 · 85 points · 39 comments · linked article at nautil.us (plain http, not linked)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an account of RSA’s vulnerability and a possible lattice-based replacement, with one asking whether that narrower subject justifies the headline.

**Stand-out comments.**

- A commenter says quantum algorithms exploit interference on particular problems and cautions against projecting a hardware timeline from Moore’s law. Another commenter nevertheless claims all keys can be searched simultaneously. (top-level rank 1, 15 replies, [comment](https://news.ycombinator.com/item?id=16030164))
- A commenter says lattice cryptography can be approached through concrete problems such as finding the shortest lattice vector or the lattice point closest to a target. (top-level rank 4, 0 replies, [comment](https://news.ycombinator.com/item?id=16030629))
- A commenter asks whether an exceptionally large key would let users keep RSA. (top-level rank 7, 3 replies, [comment](https://news.ycombinator.com/item?id=16029954))

**Questions and misconceptions.**

- Could a larger RSA key suffice? (MC09)
- Can a quantum computer search every possible key simultaneously and return the right one? (new)
- Which elliptic curves, if any, might resist quantum attack?

**Reception.** The explanation of interference ranked first and drew 15 replies, more than any other top-level comment.

#### [NIST Post-Quantum Cryptography Round 1 Submissions](https://news.ycombinator.com/item?id=16014628)
2017-12-27 · 130 points · 48 comments · [linked article](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Round-1-Submissions)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters compare NIST’s first-round candidates on key size, performance, patents, and their history of public scrutiny.

**Stand-out comments.**

- A commenter favors Classic McEliece as a conservative choice but calls its roughly megabyte-sized key private. The submission excerpt they cite identifies it as public. (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=16016952))
- A commenter asks whether a recorded TLS session using forward secrecy could expose information still valuable 150 years later. (top-level rank 3, 8 replies, [comment](https://news.ycombinator.com/item?id=16016029))
- A commenter asks for practical guidance on automating authentication with pre-shared keys. (top-level rank 4, 13 replies, [comment](https://news.ycombinator.com/item?id=16015814))
- A commenter says distributing shared secrets becomes difficult at internet scale. Replies disagree about how many keys a deployment would require. (reply, 10 replies, [comment](https://news.ycombinator.com/item?id=16016089))

**Questions and misconceptions.**

- Does forward secrecy already protect recorded TLS traffic against later quantum decryption? (MC33)
- A commenter suspects NIST would favor standards open to NSA attack, while acknowledging no inside knowledge. (MC05)
- Can patented algorithms qualify?

**Reception.** McEliece ranked first, while the mechanics of distributing pre-shared keys drew the largest exchange.

#### [World’s first quantum-cryptographic satellite network is likely to be Chinese](https://news.ycombinator.com/item?id=15289397)
2017-09-19 · 24 points · 14 comments · [linked article](https://www.economist.com/news/science-and-technology/21727889-quantum-cryptographys-early-birds-first-quantum-cryptographic-satellite)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters discuss Chinese satellite communications and detecting eavesdroppers.

**Stand-out comments.**

- A commenter predicts China’s long-term planning will bring global dominance, a speculative claim. (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=15290359))
- A commenter asks how entanglement reveals eavesdropping and questions wording suggesting faster-than-light communication. (top-level rank 2, 7 replies, [comment](https://news.ycombinator.com/item?id=15290071))

**Questions and misconceptions.**

- Does entanglement allow faster-than-light signaling? (new)
- Are measurement outcomes simply agreed in advance? (new)

**Reception.** Geopolitics ranked first, but entanglement drew more replies.

#### [SIDH in Go for quantum-resistant TLS 1.3](https://news.ycombinator.com/item?id=15152364)
2017-09-01 · 107 points · 18 comments · [linked article](https://blog.cloudflare.com/sidh-go/)

**The post.** Cloudflare describes an experimental TLS 1.3 handshake combining X25519 with a Go implementation of supersingular isogeny Diffie–Hellman (SIDH). The author focuses on key agreement because an attacker could record a connection and try to decrypt it years later.

**Stand-out comments.**

- A commenter says the experiment feeds both shared secrets into TLS key derivation to retain X25519’s protection if SIDH fails. (top-level rank 1, 12 replies, [comment](https://news.ycombinator.com/item?id=15152864))
- A commenter asks whether a high-level language can multiply two 64-bit integers and retain the full result without hand-written assembly. (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=15154226))
- A commenter asks why designers seldom encrypt a message with multiple ciphers as insurance against one failing. (reply, 11 replies, [comment](https://news.ycombinator.com/item?id=15152992))
- A commenter says combining ciphers can introduce implementation errors and side channels where the layers meet. (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=15154026))

**Questions and misconceptions.**

- Does layering ciphers guarantee the protection of the strongest one? (MC25)
- Does a rationale for combining two key exchanges also apply to encrypting a message twice? (new)

**Reception.** The hybrid handshake ranked first, and the question about extending its logic to layered encryption drew 11 replies.

#### [An Explanation of Shor's Quantum Factoring Algorithm](https://news.ycombinator.com/item?id=15118475)
2017-08-28 · 61 points · 17 comments · linked article at algassert.com (plain http, not linked)

**The post.** The author introduces Shor’s algorithm for readers with programming experience, starting with how frequencies reveal a repeating pattern in a signal. The explanation connects that idea to finding the period of modular multiplication and then to finding factors.

**Stand-out comments.**

- A commenter says the explanation helped them follow the algorithm, though the underlying physics still puzzled them. (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=15125353))
- A commenter claims readers need advanced linear algebra and quantum theory to gain any real understanding. Several replies dispute that threshold. (top-level rank 3, 14 replies, [comment](https://news.ycombinator.com/item?id=15125211))
- A commenter says an explanation between a superficial overview and a research paper can give newcomers a way into the subject. (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=15126693))
- A commenter says the article explains how period-finding leads to factors while leaving the workings of the quantum Fourier transform largely unexplored. (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=15127004))

**Questions and misconceptions.**

- Is studying the algorithm pointless without advanced mathematics? (new)
- Which steps can a reader understand before learning the physics of quantum gates?

**Reception.** Appreciation ranked first, but the challenge to the article’s educational value drew all 14 replies.

#### [Post-quantum RSA](https://news.ycombinator.com/item?id=14406874)
2017-05-24 · 71 points · 16 comments · [linked article](https://eprint.iacr.org/2017/351)

**The post.** The authors propose RSA parameters that they say would keep ordinary operations feasible while making known attacks impractical even on a scalable quantum computer. They describe a method for generating primes in batches and a quantum factoring algorithm they say can outperform Shor’s in some cases.

**Stand-out comments.**

- A commenter says the proposal depends on an unusually large RSA key and describes the factoring method as applying Grover’s search to one step of an existing algorithm. (top-level rank 1, 7 replies, [comment](https://news.ycombinator.com/item?id=14411580))
- A commenter asks how often the new method would beat Shor’s algorithm and whether that result is the bigger news. (top-level rank 3, 5 replies, [comment](https://news.ycombinator.com/item?id=14411241))
- A commenter claims quantum-resistant cryptography will be expensive. After others cite faster alternatives, the commenter qualifies that claim. (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=14411856))

**Questions and misconceptions.**

- Does Shor’s algorithm threaten asymmetric encryption in general? (new)
- Must quantum-resistant key exchange cost substantially more than existing methods? (new)

**Reception.** The paper’s practical meaning ranked first, and the cost of alternatives drew the longest exchange beneath it.

#### [Why Quantum Computers Might Not Break Cryptography](https://news.ycombinator.com/item?id=14342156)
2017-05-15 · 52 points · 23 comments · [linked article](https://www.quantamagazine.org/why-quantum-computers-might-not-break-cryptography/)

**The post.** Quanta describes a paper estimating that factoring a terabyte-size RSA key with Shor’s algorithm would take about 2¹⁰⁰ quantum operations. It reports that generating the key, encrypting, and decrypting took about five days, and quotes disagreement over the security margin.

**Stand-out comments.**

- A commenter questions the suggestion to delegate RSA key generation to a trusted third party. Others dispute how literally to read the proposal (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=14345561))
- A commenter says RSA would lose much of its practical appeal at that size and points to smaller lattice-based keys (top-level rank 3, 0 replies, [comment](https://news.ycombinator.com/item?id=14345656))
- A commenter says the argument turns on choosing a key size that makes an attack too expensive for the expected adversary (top-level rank 5, 3 replies, [comment](https://news.ycombinator.com/item?id=14344802))
- A commenter says the paper itself acknowledges the security questions and costs of delegated key generation (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=14345709))

**Questions and misconceptions.**

- Could sufficiently large RSA keys serve as a practical quantum-resistant replacement? (MC09)
- What storage and bandwidth would ordinary users need?

**Reception.** Delegated key generation ranked first, while arguments about attacker resources and secrecy each matched its three replies.

#### [Quantum cryptography is unbreakable. So is human ingenuity](https://news.ycombinator.com/item?id=14178056)
2017-04-23 · 31 points · 11 comments · [linked article](https://aeon.co/ideas/quantum-cryptography-is-unbreakable-so-is-human-ingenuity)

**The post.** The essay traces public-key cryptography’s origins. It describes two responses to quantum attacks: new classical algorithms and communication using quantum physics.

**Stand-out comments.**

- A commenter says secure key distribution covers only part of a communication system (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=14178514))
- A commenter says the article gives the subject too little depth (top-level rank 2, 3 replies, [comment](https://news.ycombinator.com/item?id=14178227))

**Questions and misconceptions.**

- Would breaking quantum cryptography require overturning physics or finding a flawed proof? (new)
- Can someone understand quantum computing without studying quantum mechanics?

**Reception.** The headline objection ranked first, while criticism of the article’s depth drew the most replies.

#### [How Classical Cryptography Will Survive Quantum Computers](https://news.ycombinator.com/item?id=13753029)
2017-02-28 · 64 points · 13 comments · linked article at nautil.us (plain http, not linked)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe lattice cryptography and quantum key distribution.

**Stand-out comments.**

- A commenter says quantum key distribution assumes an authenticated channel (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=13754122))
- A commenter says the reported weakness concerned one lattice scheme, disputing a broader reading (reply, 1 reply, [comment](https://news.ycombinator.com/item?id=13758189))

**Questions and misconceptions.**

- Does detecting interception establish the other party’s identity? (new)
- A commenter reads one scheme’s failure as discrediting lattice cryptography generally (MC06).

**Reception.** Authentication ranked first and drew the most replies, followed by disagreement over the lattice result.

#### [Experimenting with Post-Quantum Cryptography](https://news.ycombinator.com/item?id=12050220)
2016-07-07 · 163 points · 39 comments · [linked article](https://security.googleblog.com/2016/07/experimenting-with-post-quantum.html)

**The post.** The Google Security Blog excerpt identifies a post-quantum experiment but contains only the heading and site text. Commenters describe a TLS trial combining an existing key exchange with a post-quantum candidate.

**Stand-out comments.**

- A commenter says estimates of quantum attacks on AES count quantum operations, whose cost and scalability remain uncertain (top-level rank 1, 7 replies, [comment](https://news.ycombinator.com/item?id=12050827))
- A commenter asks where the TLS design is documented and whether it combines elliptic-curve and lattice methods as a precaution (top-level rank 3, 6 replies, [comment](https://news.ycombinator.com/item?id=12051418))
- A commenter says the trial combined the outputs of X25519 and NewHope in TLS key derivation, and that its limited scope explains the absence of a specification (reply, 4 replies, [comment](https://news.ycombinator.com/item?id=12051438))
- A commenter says a connection using symmetric encryption can still depend on a vulnerable method of exchanging keys (reply, 5 replies, [comment](https://news.ycombinator.com/item?id=12051179))

**Questions and misconceptions.**

- Does forward secrecy already protect recorded sessions from later quantum attacks? (MC33)
- Could any of the proposed algorithms replace PGP signatures for long-lived identity claims?

**Reception.** The cost of attacking symmetric encryption ranked first and drew seven replies, closely followed by the six-reply exchange about the TLS design.

#### [Supersingular Isogeny Diffie-Hellman: Post-Quantum Curves \[pdf\]](https://news.ycombinator.com/item?id=11598161)
2016-04-29 · 91 points · 25 comments · [linked article](https://eprint.iacr.org/2016/413.pdf)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe an implementation of ephemeral, unauthenticated Supersingular Isogeny Diffie-Hellman (SIDH) key exchange and discuss its key sizes, performance, and security claims.

**Stand-out comments.**

- A commenter says the paper reports 48-byte private keys, 751-byte public keys, and code designed to resist timing attacks. Its quantum security estimate is a claim from the paper (top-level rank 1, 14 replies, [comment](https://news.ycombinator.com/item?id=11598166))
- A commenter says the key-exchange tests passed on an x64 system and shares separate timings for key generation and public-key validation (top-level rank 3, 5 replies, [comment](https://news.ycombinator.com/item?id=11598363))
- A commenter asks for an explanation accessible to readers outside cryptography (reply, 8 replies, [comment](https://news.ycombinator.com/item?id=11599541))
- A commenter says the key exchange is one component of a protocol that would also need to authenticate participants (reply, 3 replies, [comment](https://news.ycombinator.com/item?id=11599445))

**Questions and misconceptions.**

- Which key size determines how many bytes cross the network?
- When might libraries and standards such as TLS and OpenPGP support the proposal?

**Reception.** The implementation summary ranked first and drew 14 replies, eight of them in the branch requesting a plain-language explanation.

#### [Quantum Computer Comes Closer to Cracking RSA Encryption](https://news.ycombinator.com/item?id=11241194)
2016-03-07 · 123 points · 81 comments · linked article at spectrum.ieee.org (plain http, not linked)

**The post.** IEEE Spectrum reports that researchers ran Shor’s algorithm with five qubits for a calculation expected to require at least twelve. It describes their ion-trap design as an effort to scale beyond an earlier demonstration that factored 15.

**Stand-out comments.**

- A commenter says the experiment made little practical difference to the prospect of cracking RSA (top-level rank 1, 11 replies, [comment](https://news.ycombinator.com/item?id=11242922))
- A commenter claims a decades-long forecast signals that researchers lack a path forward. Replies cite other long-running projects that reached their goals (top-level rank 2, 20 replies, [comment](https://news.ycombinator.com/item?id=11243611))
- A commenter asks what migration plans, OpenSSL algorithms, or TLS options would be available if RSA became vulnerable (top-level rank 5, 5 replies, [comment](https://news.ycombinator.com/item?id=11243516))
- A commenter asks how research into using quantum states to protect information compares with research into quantum factoring (top-level rank 6, 18 replies, [comment](https://news.ycombinator.com/item?id=11242817))

**Questions and misconceptions.**

- Would symmetric encryption suffice if powerful quantum computers existed?
- How would an observer know when a quantum calculation had finished?
- Does detecting interception suffice to handle an impersonator during key distribution? (new)

**Reception.** Skepticism about practical progress ranked first, while the forecast and the question about quantum encryption drew the longest exchanges.

#### [NSA Plans to Develop Encryption That Could Stump Quantum Computers](https://news.ycombinator.com/item?id=10244248)
2015-09-19 · 17 points · 12 comments · linked article at wired.com (plain http, not linked)

**The post.** The article describes the NSA’s planned transition. It reports questions about the security of some efficient lattice schemes.

**Stand-out comments.**

- A commenter predicts distrust of NSA designs. A reply disputes the agency’s incentive to weaken them (top-level rank 1, 4 replies, [comment](https://news.ycombinator.com/item?id=10245248))
- A commenter asks what a five-to-30-year forecast conveys (top-level rank 3, 4 replies, [comment](https://news.ycombinator.com/item?id=10245662))

**Questions and misconceptions.**

- Could the NSA be trusted to design the replacements? (MC05)
- Could hiding messages substitute for quantum-resistant encryption? (new)

**Reception.** Trust ranked first, while uncertainty about timing drew equally many replies.

#### [Post-quantum cryptography](https://news.ycombinator.com/item?id=10103975)
2015-08-22 · 50 points · 21 comments · [linked article](https://en.wikipedia.org/wiki/Post-quantum_cryptography)

**The post.** The retrieved encyclopedia excerpt defines post-quantum cryptography as algorithms believed to resist quantum attacks. It describes how researchers assess that belief and identifies two reasons to prepare early: migration takes time, and recorded messages may remain sensitive.

**Stand-out comments.**

- A commenter asks for feedback on an educational JavaScript implementation of hash-based signatures and describes it as insecure (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=10104552))
- A commenter says waiting for a successful attack leaves too little time to migrate and exposes messages that someone could record now and decrypt later (top-level rank 3, 12 replies, [comment](https://news.ycombinator.com/item?id=10104136))
- A commenter asks how to transmit a medical record that needs protection today (reply, 10 replies, [comment](https://news.ycombinator.com/item?id=10104191))
- A commenter says choosing an algorithm still leaves implementers to specify what each byte means and how recipients should process it (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=10104319))

**Questions and misconceptions.**

- Can migration wait until existing cryptography starts failing? (MC02)
- A commenter assumes a state actor would have no interest in an individual’s credit-card data (MC15).

**Reception.** The signature implementation ranked first, but the exchange about protecting long-lived records drew most of the replies.

#### [NSA announces plans for transitioning to quantum resistant algorithms](https://news.ycombinator.com/item?id=10064226)
2015-08-15 · 87 points · 37 comments · [linked article](https://www.nsa.gov/ia/programs/suiteb_cryptography/index.shtml)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters say the NSA advised partners still considering Suite B to limit new spending on it and prepare for a transition. They say the announcement did not name a quantum-resistant public-key algorithm.

**Stand-out comments.**

- A commenter speculates that NTRU might be considered and claims pre-shared keys preclude forward secrecy. A reply disputes that generalization for IPsec (top-level rank 1, 5 replies, [comment](https://news.ycombinator.com/item?id=10065157))
- A commenter asks for pointers to promising post-quantum algorithms (top-level rank 2, 5 replies, [comment](https://news.ycombinator.com/item?id=10064320))
- A commenter claims the NSA may want to introduce a backdoor, offering no evidence about a particular algorithm (top-level rank 4, 0 replies, [comment](https://news.ycombinator.com/item?id=10064809))

**Questions and misconceptions.**

- What makes an encryption algorithm quantum-resistant?
- A commenter suspects the transition is an opportunity to insert backdoors (MC05).
- Does the announcement imply that the NSA already has a capable quantum computer? (new)

**Reception.** The two highest-ranked comments each drew five replies about candidate algorithms and their properties, while the explicit backdoor allegation drew none.

#### [SPHINCS: practical stateless hash-based signatures](https://news.ycombinator.com/item?id=8421263)
2014-10-07 · 32 points · 11 comments · linked article at sphincs.cr.yp.to (plain http, not linked)

**The post.** The page describes SPHINCS-256, a hash-based scheme that requires no record after each signature. It lists 41 KB signatures and 1 KB keys.

**Stand-out comments.**

- A commenter welcomes stateless signing but flags signature size and speed (top-level rank 1, 0 replies, [comment](https://news.ycombinator.com/item?id=8423931))
- A commenter asks what prompted the page’s note to law enforcement (top-level rank 2, 6 replies, [comment](https://news.ycombinator.com/item?id=8421287))

**Questions and misconceptions.**

- When would stateless signing justify larger signatures?
- Did an earlier misunderstanding prompt the note?

**Reception.** The technical assessment ranked first, but the law-enforcement aside drew the most replies.

#### [NSA seeks to build quantum computer that could crack most types of encryption](https://news.ycombinator.com/item?id=7002607)
2014-01-02 · 156 points · 106 comments · linked article at washingtonpost.com (plain http, not linked)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe a reported NSA quantum-computing project and debate what its budget reveals about the agency’s ability to attack public-key encryption.

**Stand-out comments.**

- A commenter estimates that $80 million could fund a classical attack on RSA-1024 but would fall far short of a quantum machine capable of attacking RSA. Replies question the cost estimates (top-level rank 1, 60 replies, [comment](https://news.ycombinator.com/item?id=7002781))
- A commenter says government codebreaking research could improve encryption standards and questions whether the NSA retains the trust to contribute (top-level rank 2, 4 replies, [comment](https://news.ycombinator.com/item?id=7003401))
- A commenter initially reads the project as evidence that the NSA lacks such a machine, then revises that inference because the agency could fund several approaches (top-level rank 3, 2 replies, [comment](https://news.ycombinator.com/item?id=7002997))
- A commenter asks whether reusable hardware changes the estimated cost per RSA key when attacking many keys (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=7003239))

**Questions and misconceptions.**

- What could replace RSA while retaining its relative simplicity?
- Would a quantum computer doom Bitcoin? (MC32)

**Reception.** The budget comparison both ranked first and drew 60 replies, with sustained argument over the cost per key.

#### [What could the NSA do with a quantum computer?](https://news.ycombinator.com/item?id=5958879)
2013-06-28 · 32 points · 43 comments · linked article at newstatesman.com (plain http, not linked)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe speculation about how the NSA might use quantum computing to analyze collected data and what such a machine could do that existing computers could not.

**Stand-out comments.**

- A commenter says the article omitted Shor’s factoring algorithm and cites a demonstration factoring 21 to put the prospect of attacking RSA in perspective (top-level rank 1, 1 reply, [comment](https://news.ycombinator.com/item?id=5959205))
- A commenter asks for a plain-language comparison of quantum and classical computing (top-level rank 4, 14 replies, [comment](https://news.ycombinator.com/item?id=5959396))
- A commenter claims classical computers cannot run certain quantum algorithms. Replies dispute that wording and distinguish the ability to simulate a calculation from the time it takes (reply, 13 replies, [comment](https://news.ycombinator.com/item?id=5959495))
- A commenter asks which quantum algorithm would support another commenter’s prediction about forecasting crime (reply, 6 replies, [comment](https://news.ycombinator.com/item?id=5959322))

**Questions and misconceptions.**

- Could the NSA use a future machine on data it had already collected?
- Does a qubit represent two independent binary digits? (new)

**Reception.** The omission of Shor’s algorithm ranked first, while the request for a practical comparison drew the most replies.

#### [Serious Flaw Emerges In Quantum Cryptography](https://news.ycombinator.com/item?id=3509710)
2012-01-25 · 34 points · 46 comments · linked article at technologyreview.com (plain http, not linked)

**The post.** Article not retrieved; summarized from the title and discussion. Commenters describe a device that could retain data from one exchange and disclose it when used again.

**Stand-out comments.**

- A commenter says a malicious manufacturer could compromise classical equipment too, while acknowledging they had not read the paper (top-level rank 1, 6 replies, [comment](https://news.ycombinator.com/item?id=3509809))
- A commenter asks how participants could verify each other’s identities without a previously shared key (top-level rank 3, 3 replies, [comment](https://news.ycombinator.com/item?id=3510319))
- A commenter proposes hand-delivering matching drives containing a one-time pad and claims this would provide complete security, a claim challenged in replies (top-level rank 4, 33 replies, [comment](https://news.ycombinator.com/item?id=3510171))
- A commenter says faulty randomness, undetected message changes, and loss of synchronization could each undermine that proposal (reply, 14 replies, [comment](https://news.ycombinator.com/item?id=3510794))

**Questions and misconceptions.**

- Does sharing a one-time pad by itself establish a secure messaging protocol? (new)
- Would including an encrypted message digest authenticate a message? (new)

**Reception.** Manufacturer trust ranked first, but the proposed one-time pad drew the longest argument, with 33 replies.

#### [Researchers show how to break quantum cryptography](https://news.ycombinator.com/item?id=3224553)
2011-11-11 · 25 points · 13 comments · linked article at arstechnica.com (plain http, not linked)

**The post.** The article reports a demonstration with laboratory detectors. It says their readings reproduced the statistics expected from entangled photons.

**Stand-out comments.**

- A commenter says the headline generalizes from a detector flaw (top-level rank 1, 3 replies, [comment](https://news.ycombinator.com/item?id=3224744))
- A commenter says the experiment leaves a separate question open about quantum attacks on RSA (reply, 0 replies, [comment](https://news.ycombinator.com/item?id=3224748))

**Questions and misconceptions.**

- What hardware changes could address the flaw?
- A commenter claims widely used encryption is already broken (MC01).

**Reception.** The headline objection ranked first and tied two other comments at three replies each.

#### [Successful Attack Against a Quantum Cryptography System](https://news.ycombinator.com/item?id=1658266)
2010-09-03 · 38 points · 13 comments · linked article at schneier.com (plain http, not linked)

**The post.** The post reports that researchers recovered keys from two commercial quantum systems. It says the detectors gave the expected readings throughout.

**Stand-out comments.**

- A commenter says implementation faults affect classical and quantum cryptography alike (top-level rank 1, 2 replies, [comment](https://news.ycombinator.com/item?id=1658842))
- A commenter asks how instruments measure electron spin (top-level rank 3, 6 replies, [comment](https://news.ycombinator.com/item?id=1659376))

**Questions and misconceptions.**

- Can quantum cryptography protect stored data?
- Which measurements support competing interpretations of quantum mechanics?

**Reception.** Implementation faults featured in the highest-ranked comments, while the physics question drew the most replies.
