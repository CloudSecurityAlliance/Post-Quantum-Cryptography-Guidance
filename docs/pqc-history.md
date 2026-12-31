# History of post-quantum cryptography: NIST, NSA and everyone else

**Compiled December 4, 2026 · draft, not reviewed by a cryptographer**

NIST ran the process that chose the main algorithms now being deployed. NSA is the other major US player: it announced its own move in 2015, gave NIST input along the way, and sets the rules for national security systems. But the field is older than NIST's competition. University and industry researchers built the mathematics from 1978 on, lattice cryptography had IEEE and US banking standards by 2010, outside teams designed the algorithms NIST chose, researchers inside and outside government attacked them, and Germany, China, South Korea, ISO and the IETF have each gone their own way on some points.

Each event has an ID that points to [its record](../data/history/events.md), with the source, the exact words that support it and its limits. CSA's own work is in a [separate timeline](csa-pqc-timeline.md). Future deadlines are in the [migration timelines](../data/migration-timelines.md). A draft graphic, [the reasons to wait, and what answered them](../data/graphics/pqc-reasons-to-wait.md), draws on a few of these records.

## Who does what

| Who | Role | Main choices |
|---|---|---|
| **NIST** | Runs the open selection process and writes the standards for US federal systems, other than national security systems. Apple, the IETF and others build on its choices. | ML-KEM, ML-DSA and SLH-DSA are final (N11). Falcon (to be FN-DSA) and HQC are chosen but not yet standards (N08, N13). |
| **NSA** | Sets the rules for US national security systems. Picks from NIST's selections. | CNSA 2.0: ML-KEM-1024 and ML-DSA-87. LMS and XMSS are also allowed for signing software and firmware (S03, S04). |
| **White House, OMB, Congress** | Set goals and deadlines for federal agencies. | High value assets and high impact systems must move by 2030 for key establishment and 2031 for signatures (G05). National security systems are excluded. |
| **European Union** | Funded early research, then asked its members to plan together. | Research projects from 2015 (I15, I01, I16); a joint roadmap (I11, I12). |
| **Germany (BSI)** | Recommends algorithms independently of NIST. | Advises hybrids where possible. Recommended Classic McEliece from 2020, then advised against new use in 2026 (I03, B04). |
| **South Korea** | Ran its own competition. | Four algorithms of its own (I04). |
| **China** | Running its own program. | 119 candidates entered the first round in September 2026 (I05, I09). |
| **ETSI, IETF and ISO** | Workshops, Internet protocols and international standards. | Hybrid TLS (I07); Classic McEliece (I06). |
| **IEEE and ANSI X9** | Standardized lattice cryptography before NIST's competition. | IEEE 1363.1-2008, published in 2009; a lattice standard for US banking in 2010 (I13, I14). |
| **Researchers** in universities, companies and government | Built the mathematics, designed the algorithms, and broke some of them. | Bell Labs (R02, R03), Stanford (R07), Brown (R09), Tel Aviv (R04) and the PQCrypto conferences from 2006 (R05). Rainbow and SIKE fell to published attacks (B01, B02). |
| **University of Waterloo** (Institute for Quantum Computing) | A long-running voice on when to start, and a source of open software. | The x + y > z test, 2013 (R10); Open Quantum Safe, 2014 (D06); a company co-founded by the same researcher wrote the Quantum Threat Timeline report in 2019 (R11). |
| **Patent holders** | Owned patents that could have blocked free use of Kyber. | French public research bodies and a company worked with NIST; NIST signed two licenses (N19). |
| **Companies** | Designed algorithms and deployed early, often before standards existed. | IBM says its researchers developed ML-KEM and ML-DSA with partners, and calls Falcon IBM-developed (D10). A company was founded in 1996 to sell NTRU (R09). PQShield, 2018 (D07). Chrome test in 2016, Cloudflare and Google in 2019, Signal and Apple after OpenSSH (D01, D08, D03, D04). |
| **Open-source projects** | Made candidates usable in real protocols. | Open Quantum Safe, with Microsoft Research and others, now in the Linux Foundation's Post-Quantum Cryptography Alliance (D06, D09). OpenSSH made a hybrid its default in 2022 (D02). |
| **CSA** | Has published on planning since 2015. | See the [CSA timeline](csa-pqc-timeline.md). |

## What NSA's part has been

**It moved publicly in August 2015.** NSA said it was planning for quantum-resistant algorithms, and told partners and vendors who hadn't yet adopted its elliptic-curve suite not to spend heavily on it (S01). NIST's 2016 report named this as one reason interest had grown (N02). It doesn't say NSA started the effort. NIST had already held a workshop in April 2015 (N01), and ETSI's began in 2013 (I10).

**It chooses from NIST's list.** CNSA 2.0 came out two months after NIST's first selections (N08, S03). NSA says it did its own analysis. It requires the largest parameter sets of ML-KEM and ML-DSA, and doesn't expect to add FN-DSA (S04).

**It starts in 2027.** NSA lists three general dates for commercial products in national security systems, each "unless otherwise noted" (S04):

- **January 1, 2027:** new purchases must comply.
- **December 31, 2030:** equipment and services that can't support the algorithms must be phased out.
- **December 31, 2031:** the algorithms must be used.

Systems that didn't meet the older CNSA 1.0 rules had less time: six months from the policy's publication, or 90 days to ask for a waiver.

**It doesn't require hybrids.** NSA says it has confidence in the algorithms alone, though availability and compatibility may lead to hybrids (S04). BSI advises combining post-quantum with classical algorithms where possible (I03). The IETF argued over the same question. It standardized hybrids for TLS, and put ML-KEM alone on track to be published without a recommendation (I07, I08).

### Did NSA influence NIST's choices?

This is disputed, and the doubt started earlier. In 2014 NIST dropped Dual EC, a random number generator NSA had contributed, from its draft guidance after news reports raised concern about it (N17). NIST's outside advisers then said it must be able to assess NSA's advice "and reject it when warranted" (N18).

This is what we could check for the first two rounds of the post-quantum process:

| Question | What the documents say | ID |
|---|---|---|
| **What does NIST say?** | On the second round: NSA's feedback "did not change any of our decisions and did not substantively change our 2nd Round Report". NIST alone decides, and had made its decisions by around the end of May 2020. | S02 |
| **Did NSA give private input?** | Yes. It sent NIST a note in 2018, during the first round. It grouped hashing, lattices, coding theory and multivariate schemes as well studied, advised low priority for some other designs, and said it wasn't commenting on specific proposals. | S05 |
| **Did NSA's wording reach a NIST report?** | The records don't settle it. A comment on a June 2020 draft suggested a sentence favoring Kyber over NewHope, and the published report has a close version. The person who requested the records says the commenter worked at NSA; the draft gives only a first name. | S05 |
| **Did that comment change the outcome?** | Nothing we read shows it. The same draft already had the technical argument and the decision to drop NewHope. The comment proposed the blunter sentence. | S05 |
| **What does the critic say?** | That NSA secretly promoted lattices, and Kyber in particular, and that the sentence is a mathematical error. The 2018 note favors lattices only as one of four groups. We didn't check the mathematics or the critic's other records. | S05 |

Our reading: NSA gave more input than the public could see at the time. Nothing we read shows that it changed a selection or weakened an algorithm. We read a few of the records, not all of them.

## Timeline

Dates are when something was published or announced, unless the record says otherwise. A selection or a draft isn't a standard.

### 1978–2014: the problem, the mathematics, early standards and a loss of trust

| Date | Event | ID |
|---|---|---|
| 1978 | The McEliece cryptosystem, based on error-correcting codes, is published | R01 |
| 1979 | A Stanford report describes signatures built only from hash functions, the idea behind XMSS, LMS and SLH-DSA | R07 |
| 1994 | Shor's algorithm: a quantum computer could break RSA, Diffie-Hellman and elliptic-curve cryptography | R02 |
| 1996-05-29 | Grover's algorithm: a smaller effect, on searching for symmetric keys | R03 |
| 1996 | A security proof: an efficient solver for random instances of a new lattice problem (SIS) would find short vectors in any integer lattice | R08 |
| 1996 | Brown mathematicians found a company to sell NTRU, the first practical lattice system and the basis of Falcon | R09 |
| 2005 | Learning with errors, part of the basis for ML-KEM and ML-DSA | R04 |
| 2006-05-23 | First PQCrypto workshop | R05 |
| 2009 | IEEE publishes a lattice cryptography standard, 1363.1-2008 | I13 |
| 2010 | US banking standard for lattice key establishment (X9.98) | I14 |
| 2013 | ETSI starts its quantum-safe workshops | I10 |
| 2013-09 | A Waterloo researcher's test for when to start: x + y > z, at ETSI's first workshop (September 26–27) | R10 |
| 2014 | Open Quantum Safe starts at Waterloo | D06 |
| 2014-04-21 | **NIST** drops Dual EC, contributed by NSA, from its draft guidance | N17 |
| 2014-07-14 | Advisers tell NIST to be able to reject NSA's advice | N18 |

### 2015–2017: governments act

| Date | Event | ID |
|---|---|---|
| 2015-01-01 | The EU-funded SAFEcrypto project starts | I15 |
| 2015-03-01 | The EU-funded PQCRYPTO project starts | I01 |
| 2015-04-02 | **NIST** holds its first post-quantum workshop | N01 |
| 2015-08-11 | **NSA** says it will move to quantum-resistant algorithms | S01 |
| 2016-04-28 | **NIST** publishes its Report on Post-Quantum Cryptography | N02 |
| 2016-07-07 | Google announces a post-quantum test in Chrome Canary | D01 |
| 2016-12-20 | **NIST** calls for algorithms | N03 |
| 2017-12-21 | **NIST** round 1: 82 submitted, 69 accepted | N04 |

### 2018–2022: elimination

| Date | Event | ID |
|---|---|---|
| 2018-01-01 | The EU-funded PROMETHEUS project starts | I16 |
| 2018-05 | PQShield is founded at Oxford | D07 |
| 2018-05 | XMSS hash-based signatures published as RFC 8391 | I02 |
| 2019-01-30 | **NIST** round 2: 26 candidates | N05 |
| 2019-10-03 | The Quantum Threat Timeline report | R11 |
| 2019-10-30 | Cloudflare reports results from its joint test with Google of two hybrid key exchanges | D08 |
| 2020-04 | Germany's BSI recommends algorithms before NIST chooses | I03 |
| 2020-07-22 | **NIST** round 3: 7 finalists and 8 alternates | N06 |
| 2020-09 | NIST says NSA's feedback changed no second-round decisions | S02 |
| 2020-10 | **NIST** approves LMS and XMSS signatures for limited uses | N07 |
| 2022-02-25 | An attack on Rainbow, a finalist, recovers a key on a laptop for its smallest second-round parameters | B01 |
| 2022-04-08 | OpenSSH makes a post-quantum hybrid its default | D02 |
| 2022-05-04 | White House memorandum NSM-10 sets a 2035 goal | G01 |
| 2022-07-05 | **NIST** chooses Kyber, Dilithium, Falcon and SPHINCS+ | N08 |
| 2022-07-05 | **NIST** reports it is finalizing patent agreements for its Kyber standard | N19 |
| 2022-07-30 | SIKE is broken, 25 days after NIST kept it for a fourth round | B02 |
| 2022-09 | **NIST** asks for more signature schemes | N09 |
| 2022-09-07 | **NSA** announces CNSA 2.0 | S03 |
| 2022-11-18 | OMB tells agencies to inventory their cryptography | G02 |
| 2022-12-21 | Quantum Computing Cybersecurity Preparedness Act | G03 |

### 2023–2025: standards and rival programs

| Date | Event | ID |
|---|---|---|
| 2023-08-21 | CISA, NSA and NIST publish joint advice | G04 |
| 2023-08-24 | **NIST** drafts FIPS 203, 204 and 205 | N10 |
| 2023-09-19 | Signal adds post-quantum key agreement | D03 |
| 2024-02-06 | The Linux Foundation launches the Post-Quantum Cryptography Alliance | D09 |
| 2024-02-21 | Apple announces PQ3 for iMessage | D04 |
| 2024-04-11 | The EU asks its members to plan together | I11 |
| 2024-08-13 | **NIST** finalizes FIPS 203 (ML-KEM), 204 (ML-DSA) and 205 (SLH-DSA), the first standards from its competition | N11 |
| 2024-08-13 | IBM says its researchers developed ML-KEM and ML-DSA with partners, and Falcon | D10 |
| 2024-11-12 | **NIST** publishes a draft transition report (IR 8547) | N12 |
| 2024-12 | **NSA** explains the 2027, 2030 and 2031 dates for national security systems | S04 |
| 2024-12-13 | Released records show more of NSA's input to NIST | S05 |
| 2025-01-16 | South Korea selects four algorithms | I04 |
| 2025-02-05 | China launches its own program | I05 |
| 2025-03-11 | **NIST** picks HQC as a backup to ML-KEM | N13 |
| 2025-05-21 | Estimate for breaking RSA-2048: under a million qubits in under a week, against 20 million in eight hours before | R06 |
| 2025-06-06 | Executive Order 14306 orders rules for federal agencies to support TLS 1.3 by 2030 | G07 |
| 2025-06-23 | EU countries publish a joint roadmap | I12 |
| 2025-09 | **NIST** publishes guidance on using KEMs (SP 800-227) | N14 |

### 2026: deadlines and new attacks

| Date | Event | ID |
|---|---|---|
| 2026-05-14 | **NIST** keeps nine additional signature schemes | N15 |
| 2026-06 | ISO standardizes Classic McEliece | I06 |
| 2026-06-22 | Executive Order 14412 sets 2030 and 2031 dates for federal agencies' most important systems | G05 |
| 2026-07-29 | The HAWK team withdraws its candidate after a new attack | B03 |
| 2026-08 | Hybrid key exchange for TLS becomes RFC 10024 | I07 |
| 2026-09-16 | Last draft of ML-KEM alone for TLS, to be published without a recommendation | I08 |
| 2026-09-20 | China publishes 119 candidates | I09 |
| 2026-09-29 | Germany stops recommending Classic McEliece for new work | B04 |
| 2026-10-01 | **NSA** restates its dates | S06 |
| 2026-10-27 | **NIST** finalizes its transition report: deprecated after 2030, disallowed after 2035 | N16 |
| 2026-12-02 | White House, NSA and CISA issue a joint statement | G06 |
| 2026-12 | **NSA** lists six immediate actions | S07 |
| 2026-12-02 | Nine technology companies back the US guidance | D05 |
| 2026-12-30 | **NIST** brings its dates forward: P-256 and other smaller curves deprecated now and disallowed after 2027 | N20 |
| 2026-12-30 | Five US agencies name the algorithms to migrate first | G08 |

## What the history shows

These are our readings, not the sources'.

- **Candidates can fall late.** Rainbow was a finalist and SIKE had just been kept when each was broken. In 2026 HAWK was withdrawn. So plan to be able to change algorithms again.
- **Age isn't proof.** Classic McEliece rests on a 1978 design. In 2026 new attacks led BSI to advise against new use, although it reported no practical break (B04).
- **A hybrid is a safety net with limits.** With a sound combiner, such as the TLS 1.3 key exchanges in RFC 10024, the shared key stays secret as long as either part resists the attacker. So if the post-quantum part fails, the classical part still protects against today's computers, but not against a future quantum computer. That depends on the construction and on the hybrid actually being negotiated; check both.
- **Some dates have moved earlier.** In 2022 the US goal was 2035 (G01). Federal agencies' most important systems now have to move by 2030 and 2031 (G05). NIST kept 2035 as its end date in October 2026 (N16), then moved it to 2032 two months later, and to 2027 for curves such as P-256 (N20). As recently as May 2020, NIST listed P-256's level of security as acceptable for "2031 and Beyond" ([SP 800-57 Part 1 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), Table 4).
- **Lattice cryptography wasn't new to standards.** A company was founded to sell NTRU in 1996, and IEEE published a lattice standard, 1363.1-2008, in 2009 (R09, I13). NIST's competition didn't start the field.
- **Patents were a risk to adoption.** NIST obtained royalty-free protection under two patent portfolios for implementers and end users of its Kyber standard (N19).
- **It took almost eight years from the call to the first three standards** (N03, N11), and deployment started before they were done (D02–D04).

## What we don't know

- When Falcon and HQC will become standards. [NIST's project page](https://csrc.nist.gov/projects/post-quantum-cryptography) still described both as under way on December 4, 2026, and we found no public draft of either.
- Which cryptography the December 2026 statement is about (G06).
- How the freedom of information lawsuits over NIST's records ended, or whether they have.
- The full record of NSA's input to NIST, and whether the critic's mathematical objection is right.
- What China will choose, and whether others will have to support it.

**Not covered:** earlier NSA or GCHQ work that isn't public, who coined the terms "post-quantum cryptography" and "Y2Q" (we found no reliable source), most companies and research groups beyond those named, Russia, Japan, China's 2018–2019 competition, quantum hardware milestones other than one estimate, and most national roadmaps, which are in the [migration timelines](../data/migration-timelines.md).

## How this was made

One AI assistant (Claude, made by Anthropic) wrote it on December 4, 2026, working for the project owner. Anthropic is part of two events here (B03, D05), so those deserve a second look. A second AI (OpenAI Codex) checked the page and every record against the sources twice, and we corrected the errors it found. The last corrections weren't reviewed again. No cryptographer has reviewed it. We read the cited passages, not every document in full. NSA's site refuses automated reading, so we used Internet Archive copies of its public pages and advisories. The person who requested the released records hosts those (S05). The evidence is first-party: standards, papers, government documents, and organizations' own announcements and blogs. Where we rely on one organization's account of another's work, the record says so. [How the records work and what the trial showed](../data/history/README.md).
