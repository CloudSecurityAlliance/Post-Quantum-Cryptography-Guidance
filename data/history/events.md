# Event records

One record for each event in the [history of post-quantum cryptography](../../docs/pqc-history.md), in date order. The [README](README.md) explains the format. Check them with `python3 data/history/check_events.py`.

IDs show the track: **R** research, **N** NIST, **S** NSA, **G** other US government, **I** other countries and standards bodies, **D** deployment, **B** breaks and weakened candidates. The numbers are only labels; a later addition gets the next free one.

### R01 · 1978 · The code-based McEliece cryptosystem is published
- **What happened:** One of the oldest public-key designs was published, 16 years before Shor's algorithm. Classic McEliece is a variant of it.
> variant of the McEliece cryptosystem, which was published in 1978
> one of the oldest public-key cryptosystems
- **Date is:** publication of the paper, as reported by BSI. We didn't read the 1978 paper.
- **Source:** [BSI, Notes on Classic McEliece](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Notes_Classic_McEliece.pdf?__blob=publicationFile&v=2), p. 1

### R07 · 1979 · Hash-based signatures appear in a Stanford report
- **What happened:** A Stanford technical report described signatures built only from hash functions. XMSS, LMS and SLH-DSA descend from this idea.
> have been known since 1979
> Information Systems Laboratory, Stanford University, 1979
- **Date is:** the report, as cited in RFC 8554, from the IRTF's Crypto Forum Research Group.
- **Source:** [RFC 8554](https://www.rfc-editor.org/rfc/rfc8554.txt), §1 and references
- **Limits:** We didn't read the 1979 report. "Descend from" is our reading.

### R02 · 1994 · Shor's algorithm
- **What happened:** A researcher at Bell Laboratories showed that a quantum computer could efficiently solve the problems behind RSA, Diffie-Hellman and elliptic-curve cryptography.
> of Bell Laboratories showed that quantum computers
- **Date is:** the discovery, as reported by NIST. The preprint on arXiv is from August 1995.
- **Source:** [NISTIR 8105](https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf), §1

### R03 · 1996-05-29 · Grover's search algorithm
- **What happened:** A researcher at Bell Labs showed that a quantum computer can search an unstructured list in about the square root of the usual number of steps. That is a quadratic speedup for searching for keys or hash preimages, far smaller than Shor's effect on RSA and elliptic-curve cryptography.
> can be obtained in only O(sqrt(N)) steps
> Submitted on 29 May 1996
> 3C-404A, Bell Labs
- **Date is:** posted to arXiv.
- **Source:** [arXiv quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043); [the paper](https://arxiv.org/pdf/quant-ph/9605043)
- **Limits:** The second sentence is our reading, not the paper's. See NISTIR 8105, Table 1.

### R08 · 1996 · Lattice problems get a security proof
- **What happened:** A paper defined the short integer solution (SIS) problem and showed that efficiently solving random instances of it would give a way to find short vectors in any integer lattice. NIST calls it an early milestone in giving lattice schemes provable security.
> An early milestone in this line of research was a 1996 paper by
> related its average-case complexity to the worst-case hardness of finding short vectors in every integer lattice
> are not known to apply to algebraically structured lattices
- **Date is:** publication, as reported by NIST.
- **Source:** [NIST IR 8413](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf), lattice background
- **Limits:** We didn't confirm the author's employer at the time. The same NIST report says some related hardness results aren't known to apply to structured lattices like those in ML-KEM and ML-DSA.

### R09 · 1996 · Brown mathematicians start NTRU and a company to sell it
- **What happened:** Three Brown University mathematicians designed NTRU, the first practical lattice cryptosystem, and in 1996 founded a company to sell it. Falcon is based on NTRU.
> work led by a team of mathematicians at Brown
> in 1996, he co-founded NTRU Cryptosystems Inc.
> NTRU, the public key cryptosystem upon which Falcon is based
> as the first practical lattice-based cryptosystem
- **Date is:** founding of the company, as reported by Brown.
- **Source:** [Brown University news, 2022](https://www.brown.edu/news/2022-09-21/cryptography); [ETSI white paper, 2015](https://www.etsi.org/images/files/ETSIWhitePapers/QuantumSafeWhitepaper.pdf), lattice section
- **Limits:** Brown says the company was eventually sold to Qualcomm. We didn't check who owned it in between.

### R04 · 2005 · Learning with errors
- **What happened:** A Tel Aviv University researcher defined the learning with errors problem and tied it to hard lattice problems. Structured versions of it underlie ML-KEM and are part of the basis for ML-DSA.
> defined the learning with errors (LWE) problem
> School of Computer Science, Tel Aviv University
- **Date is:** publication, as reported by NIST.
- **Source:** [NIST IR 8413](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf), lattice background; [the paper, journal version](https://cims.nyu.edu/~regev/papers/qcrypto.pdf)
- **Limits:** The affiliation is from the later journal version.

### R05 · 2006-05-23 · First PQCrypto workshop
- **What happened:** The research field got its own conference series, in Leuven, Belgium.
> Katholieke Universiteit Leuven, Belgium, May 23–26, 2006
- **Date is:** first day of the event.
- **Source:** [PQCrypto conference list](https://pqcrypto.org/conferences.html)

### I13 · 2009 · IEEE publishes a lattice cryptography standard
- **What happened:** IEEE published 1363.1-2008, a standard for public-key cryptography based on lattices, years before NIST's competition. The NTRU team cites it as one of the standards built on NTRU.
> IEEE Std 1363.1-2008
> Public Key Cryptographic Techniques Based on Hard Problems over Lattices
> instantiations in the literature are based on this PPKE (e.g. [9, 26
- **Date is:** publication year, as cited by the NTRU team. The standard's name carries 2008.
- **Source:** [NTRU submission to NIST, round 2](https://ntru.org/f/ntru-20190330.pdf), §1.1 and reference 26
- **Limits:** We didn't read the IEEE standard.

### I14 · 2010 · US banking standard for lattice key establishment
- **What happened:** The US financial industry's standards body (ANSI X9) published a lattice-based standard for establishing keys.
> Lattice-Based Polynomial Public Key Establishment Algorithm for the Financial Services Industry
> ANSI X9.98-2010
- **Date is:** the year in the standard's name.
- **Source:** [ANSI webstore listing, archived 2023](https://web.archive.org/web/2023/https://webstore.ansi.org/standards/ascx9/ansix9982010r2017)
- **Limits:** The listing doesn't name NTRU. Other accounts say this standard is NTRU, but we didn't confirm that.

### I10 · 2013 · ETSI starts its quantum-safe workshops
- **What happened:** The European telecommunications standards body began a workshop series, two years before NIST's first one.
> since 2013, the European Telecommunications Standards Institute (ETSI) has held three
- **Date is:** start of the series, as reported by NIST.
- **Source:** [NISTIR 8105](https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf), §1

### R10 · 2013-09 · A Waterloo researcher frames when to start: x + y > z
- **What happened:** At ETSI's first quantum-safe workshop, a researcher at the University of Waterloo's Institute for Quantum Computing gave a simple test. If data must stay secret for x years and migration takes y years, and the cryptography in use can be broken in z years (by a quantum computer or some other method), then x + y > z means the problem is already here. CSA's 2019 paper uses the same test.
> If x + y > z, we have a serious problem today [Mos13]
> 1st Quantum-Safe-Crypto Workshop, Sophia Antipolis, 26-27 September 2013
> Institute for Quantum Computing and Department of Combinatorics and Optimization, University of Waterloo
- **Date is:** the workshop, September 26–27, as cited in the researcher's 2015 note.
- **Source:** [Cryptology ePrint 2015/1075, archived copy](https://web.archive.org/web/2020id_/https://eprint.iacr.org/2015/1075.pdf)
- **Limits:** We didn't read the 2013 workshop proceedings. The CSA link is from the [CSA timeline](../../docs/csa-pqc-timeline.md), not this source.

### D06 · 2014 · Open Quantum Safe starts at Waterloo
- **What happened:** An open-source project started at the University of Waterloo to build post-quantum software. Its library is one way to try candidates in real protocols such as TLS and SSH. Microsoft Research is a participant.
> Open Quantum Safe project, which was founded at the University of Waterloo in 2014
> We are proud to participate in the Open Quantum Safe
- **Date is:** founding, as reported by the Linux Foundation.
- **Source:** [Linux Foundation, 2024](https://www.linuxfoundation.org/press/announcing-the-post-quantum-cryptography-alliance-pqca); [Microsoft Research](https://www.microsoft.com/en-us/research/project/post-quantum-cryptography/)

### N17 · 2014-04-21 · NIST drops Dual EC from its draft guidance
- **What happened:** NIST took a random number generator out of its draft guidance and told users to switch, after 2013 news reports raised doubts about it. NSA had contributed the design.
> has removed a cryptographic algorithm from its draft guidance on random number generators
> In September 2013, news reports prompted public concern about the trustworthiness of Dual_EC_DRBG
> NSA contributed Dual_EC_DRBG and HASH_DRBG
- **Date is:** announcement of the draft. NIST asked for final comments before making the change.
- **Source:** [NIST news](https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations); [NIST advisory committee report](https://www.nist.gov/system/files/documents/2017/05/09/VCAT-Report-on-NIST-Cryptographic-Standards-and-Guidelines-Process.pdf), meeting notes
- **Limits:** Not a post-quantum event. It's here because it explains why NSA's role in later work is questioned.

### N18 · 2014-07-14 · Advisers tell NIST to be able to reject NSA's advice
- **What happened:** NIST's outside advisory committee reviewed how it makes cryptographic standards. Its report records that the law then required NIST to coordinate with NSA, and that some NSA feedback wasn't public.
> it must be in a position to assess it and reject it when warranted
> coordination with the NSA on cryptographic standards is currently required by legislation
> not all of NSA’s feedback on draft standards is a part of the public record
- **Date is:** the meeting set to adopt the report.
- **Source:** [NIST advisory committee report](https://www.nist.gov/system/files/documents/2017/05/09/VCAT-Report-on-NIST-Cryptographic-Standards-and-Guidelines-Process.pdf), §3c and meeting notes
- **Limits:** "Required by legislation" was true in 2014. We didn't check today's law.

### I15 · 2015-01-01 · The EU funds SAFEcrypto
- **What happened:** A four-year EU project, coordinated by Queen's University Belfast, began building practical lattice-based schemes. It started two months before PQCRYPTO.
> SAFEcrypto will provide a new generation of practical, robust and physically secure post quantum cryptographic solutions
> using lattice problems as the source of computational
> Start date 1 January 2015
> THE QUEEN'S UNIVERSITY OF BELFAST
- **Date is:** project start.
- **Source:** [CORDIS, project 644729](https://cordis.europa.eu/project/id/644729)

### I01 · 2015-03-01 · The EU funds PQCRYPTO
- **What happened:** A three-year research project on post-quantum cryptography started, co-funded by the European Commission. In September 2015 it submitted its first recommendations, with McEliece for encryption and hash-based signatures.
> Start date of project: 1. March 2015
> Project co-funded by the European Commission within Horizon 2020
> Actual submission date: 7. September 2015
> McEliece with binary Goppa codes
- **Date is:** project start.
- **Source:** [PQCRYPTO initial recommendations](https://pqcrypto.eu.org/docs/initial-recommendations.pdf), cover and §4

### N01 · 2015-04-02 · NIST holds its first post-quantum workshop
- **What happened:** NIST ran the Workshop on Cybersecurity in a Post-Quantum World.
> Workshop on Cybersecurity in a Post-Quantum World
> April 2-3, 2015
- **Date is:** first day of the event.
- **Source:** [NIST PQC workshops and timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline)

### S01 · 2015-08-11 · NSA says it will move to quantum-resistant algorithms
- **What happened:** NSA announced preliminary plans. It advised partners and vendors who hadn't yet moved to its Suite B elliptic-curve algorithms not to spend heavily on doing so.
> we announce preliminary plans for transitioning to quantum resistant algorithms
> we recommend not making a significant expenditure to do so at this point
> Last Modified: Aug 11, 2015
- **Date is:** the page's "last modified" date. The page itself dates from 2009 and was rewritten.
- **Source:** [NSA, Cryptography Today (archived August 15, 2015)](https://web.archive.org/web/20150815072948/https://www.nsa.gov/ia/programs/suiteb_cryptography/index.shtml)

### N02 · 2016-04-28 · NISTIR 8105, Report on Post-Quantum Cryptography
- **What happened:** NIST set out the threat and said it would start a standards effort. It named NSA's 2015 change as one of two reasons interest had grown.
> recent changes to its Suite B guidance
> NIST is beginning to prepare for the transition to quantum-resistant cryptography now
> April 28, 2016
- **Date is:** final publication. The draft came out on February 3, 2016.
- **Source:** [NISTIR 8105](https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf), §5; [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline)
- **Limits:** NIST links NSA's change to the rise in *interest*. It doesn't say NSA caused the project, and NIST's workshop came four months before NSA's announcement.

### D01 · 2016-07-07 · Google tests post-quantum key exchange in Chrome
- **What happened:** Google announced an experiment in Chrome Canary, the test version. A small share of connections to Google would use a post-quantum exchange alongside the usual one.
> a small fraction of connections between desktop Chrome and Google's servers will use a post-quantum key-exchange algorithm in addition to
> This experiment is currently enabled in Chrome Canary
> July 7, 2016
- **Date is:** announcement.
- **Source:** [Google Security Blog](https://security.googleblog.com/2016/07/experimenting-with-post-quantum.html)

### N03 · 2016-12-20 · NIST calls for algorithms
- **What happened:** NIST asked anyone to nominate public-key algorithms.
> This notice solicits nominations from any interested party
> Proposals must be received by November 30, 2017
- **Date is:** Federal Register notice.
- **Source:** [81 FR 92787](https://www.govinfo.gov/content/pkg/FR-2016-12-20/html/2016-30615.htm)

### N04 · 2017-12-21 · Round 1: 69 candidates
- **What happened:** 82 algorithms were submitted by the November 30 deadline, and 69 were accepted.
> a total of 82 candidate algorithms were submitted
> Round 1 algorithms announced (69 submissions accepted
- **Date is:** announcement.
- **Source:** [NIST IR 8413](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf), §1; [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline)

### I16 · 2018-01-01 · The EU funds PROMETHEUS
- **What happened:** A further EU project, coordinated by ENS Lyon, began work on lattice-based post-quantum systems that protect privacy.
> PRivacy preserving pOst-quantuM systEms from advanced crypTograpHic mEchanisms Using latticeS
> Start date 1 January 2018
> ECOLE NORMALE SUPERIEURE DE LYON
- **Date is:** project start.
- **Source:** [CORDIS, project 780701](https://cordis.europa.eu/project/id/780701)

### D07 · 2018-05 · PQShield is founded at Oxford
- **What happened:** A post-quantum company spun out of the University of Oxford's Mathematical Institute.
> PQShield was officially born in May 2018
> the Mathematical Institute, Oxford University Innovation (OUI)
- **Date is:** founding, in the company's own account.
- **Source:** [PQShield news, 2018](https://pqshield.com/?p=3998)
- **Limits:** The company's own account.

### I02 · 2018-05 · XMSS published as RFC 8391
- **What happened:** The Internet research group on cryptography published a hash-based signature scheme. LMS followed as RFC 8554 in April 2019.
> XMSS: eXtended Merkle Signature Scheme
> May 2018
- **Date is:** publication.
- **Source:** [RFC 8391](https://www.rfc-editor.org/rfc/rfc8391.txt); [RFC 8554](https://www.rfc-editor.org/rfc/rfc8554.txt)
- **Limits:** Both are informational documents, not Internet standards. They're stateful: the signer must never reuse a one-time key.

### N05 · 2019-01-30 · Round 2: 26 candidates
- **What happened:** NIST cut the field to 26.
> Second Round Candidates announced (26 algorithms)
- **Date is:** announcement.
- **Source:** [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline)

### R11 · 2019-10-03 · The Quantum Threat Timeline report
- **What happened:** The Global Risk Institute published a report, written by evolutionQ, that asked experts when a quantum computer could break today's public-key cryptography.
> 3 October 2019
> Quantum Threat Timeline
> Co-Founder, President & CEO, evolutionQ Inc.
- **Date is:** publication.
- **Source:** [Global Risk Institute](https://globalriskinstitute.org/publication/quantum-threat-timeline/)
- **Limits:** The page doesn't say whether this was the first edition. evolutionQ's co-founder is the Waterloo researcher in R10, but this page doesn't say so.

### D08 · 2019-10-30 · Cloudflare and Google test two post-quantum key exchanges
- **What happened:** Cloudflare's servers and Chrome test builds tried two hybrid key exchanges. One combined the classical X25519 with NTRU-HRSS, the other with SIKE, which was broken in 2022 (B02).
> Cloudflare operated the server-side TLS connections and Google Chrome (Canary and Dev builds) represented the client side of the experiment
> We enabled both CECPQ2 (HRSS + X25519) and CECPQ2b (SIKE/p434 + X25519)
- **Date is:** publication of the results. The experiment was announced in June 2019.
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/the-tls-post-quantum-experiment/)

### I03 · 2020-04 · Germany's BSI recommends algorithms before NIST chooses
- **What happened:** BSI published migration recommendations. It began recommending Classic McEliece in 2020, and stopped for new work in 2026 (B04). It advises using post-quantum schemes together with classical ones where possible.
> published in April 2020
> Since 2020, the BSI has recommended Classic McEliece
- **Date is:** publication of the migration recommendations.
- **Source:** [BSI overview](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Quantentechnologien-und-Post-Quanten-Kryptografie/quantentechnologien-und-post-quanten-kryptografie_node.html); [BSI, Notes on Classic McEliece](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Notes_Classic_McEliece.pdf?__blob=publicationFile&v=2)
- **Limits:** We read BSI's later descriptions, not the 2020 document.

### N06 · 2020-07-22 · Round 3: 7 finalists and 8 alternates
- **What happened:** NIST named the finalists, and said structured lattice schemes looked the most promising for general use.
> Third Round Candidates announced (7 Finalists and 8 Alternates)
- **Date is:** announcement.
- **Source:** [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline); [NIST announcement](https://csrc.nist.gov/news/2020/pqc-third-round-candidate-announcement)

### S02 · 2020-09 · NIST says NSA gave feedback but changed no decisions
- **What happened:** NIST slides about the second round said it had received feedback "from many, including the NSA", that NSA's changed none of its decisions, and that NIST alone decides. They said the decisions were made by around the end of May 2020.
> The feedback received (from the NSA) did not change any of our decisions and did not substantively change our 2nd Round Report
> NIST alone makes the PQC standardization decisions, based on publicly available information
> By around the end of May 2020, we'd made our decisions and began writing the 2nd Round Report
- **Date is:** the PQCrypto 2020 talk, from the file name and the conference dates.
- **Source:** [NIST slides](https://csrc.nist.gov/CSRC/media/Presentations/pqc-update-round-2-and-beyond/images-media/pqcrypto-sept2020-moody.pdf)
- **Limits:** This is NIST's account of itself, and covers the second round only. See S05.

### N07 · 2020-10 · SP 800-208 approves LMS and XMSS
- **What happened:** NIST approved two hash-based signature schemes, outside its competition. NIST says such schemes aren't for general use but may suit jobs like signing firmware.
> Date Published: October 2020
> the Leighton-Micali Signature (LMS) system and the eXtended Merkle Signature Scheme (XMSS)
> are not intended for general use but may be useful for applications like software and firmware signing
- **Date is:** publication.
- **Source:** [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final); [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), §2.1

### B01 · 2022-02-25 · Rainbow is broken
- **What happened:** A researcher recovered a secret key in about 53 hours on a laptop, for the smallest parameters in this signature finalist's second-round version. NIST then didn't select it.
> given a Rainbow public key for the SL 1 parameters of the second-round submission
> on average 53 hours (one weekend) of computation time on a standard laptop
> Lacking confidence in its security, NIST did not select Rainbow
- **Date is:** the paper's submission to the ePrint archive.
- **Source:** [ePrint 2022/214](https://eprint.iacr.org/2022/214); [NIST IR 8413](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf)

### D02 · 2022-04-08 · OpenSSH 9.0 turns on post-quantum key exchange by default
- **What happened:** A hybrid of NTRU Prime and X25519 became the default, three months before NIST chose the first winners of its competition.
> use the hybrid Streamlined NTRU Prime + x25519 key exchange method by default
> OpenSSH 9.0 was released on 2022-04-08
- **Date is:** release.
- **Source:** [OpenSSH 9.0 release notes](https://www.openssh.com/txt/release-9.0)

### G01 · 2022-05-04 · National Security Memorandum 10
- **What happened:** The White House set a goal of reducing as much quantum risk as feasible by 2035, and recognized that NIST and NSA each write standards for their own jurisdiction.
> with the goal of mitigating as much of the quantum risk as is feasible by 2035
> are each developing technical standards for quantum‑resistant cryptography for their respective jurisdictions
- **Date is:** signing.
- **Source:** [NSM-10](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2022/05/04/national-security-memorandum-on-promoting-united-states-leadership-in-quantum-computing-while-mitigating-risks-to-vulnerable-cryptographic-systems/), §3(a)

### N08 · 2022-07-05 · NIST chooses its first four algorithms
- **What happened:** Kyber for key establishment, and Dilithium, Falcon and SPHINCS+ for signatures. Four more key-establishment schemes went to a fourth round: BIKE, Classic McEliece, HQC and SIKE.
> A total of four candidate algorithms have been selected for standardization
> four additional algorithms will continue into the fourth round
- **Date is:** announcement. These were selections, not finished standards.
- **Source:** [NIST announcement](https://csrc.nist.gov/news/2022/pqc-candidates-to-be-standardized-and-round-4)

### N19 · 2022-07-05 · NIST reports it is finalizing patent agreements for Kyber
- **What happened:** Citing possible adoption problems from third-party patents, NIST said it had worked with patent holders, including French public research bodies, and was finalizing agreements. The agreements protect implementers and users of Kyber, now ML-KEM, royalty-free within its field of use. It later signed two licenses: one for patents privately owned by a US entity, and one for patents controlled by French institutions.
> the French National Center for Scientific Research (CNRS), the University of Limoges
> NIST has entered into two patent license agreements to facilitate adoption
> potential adoption challenges posed by third-party patents
> on a royalty-free basis
> a patent portfolio privately owned by a US entity
> a portfolio controlled by French institutions (French Portfolio)
- **Date is:** NIST's selection report, which said the agreements were being finalized. The license summary is undated.
- **Source:** [NIST IR 8413](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8413-upd1.pdf), §2; [NIST license summary](https://csrc.nist.gov/csrc/media/Projects/post-quantum-cryptography/documents/selected-algos-2022/nist-pqc-license-summary-and-excerpts.pdf)
- **Limits:** The report also names a company, ISARA. Footnotes 1 and 2 of the license summary list the patents. The sources don't say whether Kyber would have infringed them.

### B02 · 2022-07-30 · SIKE is broken
- **What happened:** Twenty-five days after SIKE went into the fourth round, researchers submitted an attack that recovers its keys on an ordinary computer. The current version of the paper reports about ten minutes for the smallest parameters.
> about ten minutes on a single core
> this is the case for SIKE, the instantiation of SIDH that recently advanced to the fourth round
> 2022-07-30: received
- **Date is:** the paper's submission to the ePrint archive.
- **Source:** [ePrint 2022/975](https://eprint.iacr.org/2022/975)

### N09 · 2022-09 · NIST asks for more signature schemes
- **What happened:** NIST wanted signatures that don't rely on lattices, and ones with short signatures and fast checking. In July 2023 it announced 40 first-round candidates.
> In September 2022, NIST called for additional digital signature proposals
> with 40 algorithms being evaluated in the first round
> as well as signature schemes optimized for short signatures and fast verification
- **Date is:** the call. Submissions closed on June 1, 2023.
- **Source:** [NIST additional signatures project](https://csrc.nist.gov/projects/pqc-dig-sig); [NIST IR 8610](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf), §1

### S03 · 2022-09-07 · NSA announces CNSA 2.0
- **What happened:** NSA picked Kyber and Dilithium at their highest security level for national security systems, and LMS or XMSS for signing software. It expected the transition to be complete by 2035.
> NSA expects the transition to QR algorithms for NSS to be complete by 2035
> Announcing the Commercial National Security Algorithm Suite 2.0
- **Date is:** publication, from the document's web address. The document says only "SEP 2022".
- **Source:** [NSA, CNSA 2.0 (archived)](https://web.archive.org/web/20231225183852id_/https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF), pp. 3–6

### G02 · 2022-11-18 · OMB tells agencies to inventory their cryptography
- **What happened:** M-23-02 told federal agencies how to carry out NSM-10. It left out national security systems.
> November 18, 2022
> excluding national security systems
> This memorandum provides direction for agencies to comply with National Security Memorandum 10
- **Date is:** issue date.
- **Source:** [OMB M-23-02](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf)

### G03 · 2022-12-21 · Quantum Computing Cybersecurity Preparedness Act
- **What happened:** Congress put federal migration planning into law, except for national security systems.
> Dec. 21, 2022
> This Act shall not apply to any national security system
> Quantum Computing Cybersecurity Preparedness Act
- **Date is:** signed into law.
- **Source:** [Public Law 117-260](https://www.govinfo.gov/content/pkg/PLAW-117publ260/html/PLAW-117publ260.htm)

### G04 · 2023-08-21 · CISA, NSA and NIST publish joint advice
- **What happened:** The three agencies urged organizations to make a roadmap, take an inventory, assess risk and talk to vendors.
> CISA, NSA, and NIST urge organizations to review the joint factsheet
> August 21, 2023
- **Date is:** publication.
- **Source:** [CISA alert](https://www.cisa.gov/news-events/alerts/2023/08/21/cisa-nsa-and-nist-publish-factsheet-quantum-readiness)

### N10 · 2023-08-24 · Draft FIPS 203, 204 and 205
- **What happened:** NIST published three draft standards for comment.
> Three Draft FIPS released for public comment
> August 24, 2023
- **Date is:** draft publication.
- **Source:** [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline)

### D03 · 2023-09-19 · Signal adds post-quantum key agreement
- **What happened:** Signal announced a first step, combining a post-quantum scheme with its existing one.
> Today we are happy to announce the first step in advancing quantum resistance
> 19 Sep 2023
- **Date is:** announcement.
- **Source:** [Signal blog](https://signal.org/blog/pqxdh/)

### D09 · 2024-02-06 · The Linux Foundation launches the Post-Quantum Cryptography Alliance
- **What happened:** Open Quantum Safe became one of the alliance's first projects. Alliance members include co-authors of all four of NIST's 2022 selections.
> One of the launch projects of the PQCA is the Open Quantum Safe project
> co-authors of the first four algorithms selected in the NIST Post-Quantum Cryptography Standardization Project
> FEBRUARY 6, 2024
- **Date is:** announcement.
- **Source:** [Linux Foundation](https://www.linuxfoundation.org/press/announcing-the-post-quantum-cryptography-alliance-pqca)

### D04 · 2024-02-21 · Apple announces PQ3 for iMessage
- **What happened:** Apple announced a protocol for iMessage that uses Kyber, at the start of a conversation and as it continues.
> February 21, 2024
> the introduction of PQ3, a groundbreaking post-quantum cryptographic protocol
> Support for PQ3 will start to roll out with the public releases of iOS 17.4
- **Date is:** announcement. The public rollout was planned to start with iOS 17.4.
- **Source:** [Apple Security Research](https://security.apple.com/blog/imessage-pq3/)

### I11 · 2024-04-11 · The EU asks its members to plan together
- **What happened:** The European Commission recommended that member states develop a coordinated strategy for moving to post-quantum cryptography.
> encourages Member States to develop a comprehensive strategy for the adoption of Post-Quantum Cryptography
> 11 April 2024
- **Date is:** publication. A recommendation isn't binding.
- **Source:** [European Commission](https://digital-strategy.ec.europa.eu/en/library/recommendation-coordinated-implementation-roadmap-transition-post-quantum-cryptography)

### N11 · 2024-08-13 · FIPS 203, 204 and 205 are final
- **What happened:** ML-KEM, ML-DSA and SLH-DSA became the first standards from NIST's competition, almost eight years after the call. NIST told administrators to start moving as soon as possible.
> Three FIPS published
> August 13, 2024
- **Date is:** final publication.
- **Source:** [NIST timeline](https://csrc.nist.gov/projects/post-quantum-cryptography/workshops-and-timeline); [NIST news](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)

### D10 · 2024-08-13 · IBM credits its researchers with three of the four selections
- **What happened:** IBM said its researchers developed ML-KEM and ML-DSA with partners. It also called FN-DSA (Falcon) IBM-developed, and said a co-designer of SLH-DSA had since joined IBM.
> were developed by IBM researchers in collaboration with several industry and academic partners
> a fourth IBM-developed algorithm, FN-DSA (originally called FALCON)
> was co-developed by a researcher who has since joined IBM
- **Date is:** IBM's announcement, the day the first three standards were final.
- **Source:** [IBM newsroom](https://newsroom.ibm.com/2024-08-13-ibm-developed-algorithms-announced-as-worlds-first-post-quantum-cryptography-standards)
- **Limits:** IBM's own account.

### N12 · 2024-11-12 · Draft NIST IR 8547
- **What happened:** NIST published a draft of its transition report. The final version is N16.
> 11/12/24: IR 8547 (Draft)
- **Date is:** draft publication.
- **Source:** [NIST IR 8547 page](https://csrc.nist.gov/pubs/ir/8547/final)

### S04 · 2024-12 · NSA explains the dates for national security systems
- **What happened:** NSA's FAQ reported the dates in an updated national policy (CNSSP 15): new purchases for national security systems must comply by January 1, 2027, equipment that can't must be phased out by the end of 2030, and the algorithms are mandatory by the end of 2031, unless otherwise noted. Systems that didn't meet CNSA 1.0 had six months to comply, or 90 days to ask for a waiver. It also said NSA chose from NIST's selections. It doesn't require hybrids for security, but says availability and compatibility may lead to them.
> by January 1, 2027, all new acquisitions for NSS will be required to be CNSA 2.0 compliant unless otherwise noted
> NSA chose algorithms from among those selected for standardization by the National Institute of Standards and Technology
> any NSS not CNSA 1.0 compliant has six months from the publication date of the updated CNSSP 15 to come into compliance with CNSA 2.0, or 90 days to request a waiver
> NSA performed its own analysis of CNSA 2.0 algorithms
> NSA does not anticipate adding it to CNSA 2.0 when it is
> product availability and interoperability requirements may lead to adopting hybrid solutions
> NSA has confidence in CNSA 2.0 algorithms and will not require NSS developers to use hybrid certified products for security purposes
> by December 31, 2031, CNSA 2.0 algorithms are mandated for use unless otherwise noted
- **Date is:** the FAQ's version date (December 2024, version 2.1). The 2027, 2030 and 2031 dates are requirements.
- **Source:** [NSA, CNSA 2.0 FAQ (archived)](https://web.archive.org/web/20251223232129id_/https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF), pp. 4, 11 and 19

### S05 · 2024-12-13 · Released documents show more of NSA's input
- **What happened:** Records released under freedom of information law include two that we read. In a 2018 note to NIST, NSA put hashing, lattices, coding theory and multivariate schemes together as well studied, and advised low priority for some designs outside those groups. A NIST draft of June 2020 has a reviewer's comment suggesting the line "the security is never better than Kyber" for a paragraph on a rival, NewHope. NIST's published report has a close version of it. The same draft already had the technical argument and the decision not to select NewHope.
> Start the paragraph with something like: In a technical sense, the security is never better than Kyber.
> any attack against an underlying MLWE instance implies a substantially similar-cost attack against NewHope's underlying RLWE instance
> Therefore, NIST did not select NewHope to continue into the third round
> In a technical sense, the security of NewHope is never better than that of KYBER.
> NSA Initial Thoughts on the NIST Post-Quantum Algorithm Process
> well-studied cryptographic primitives (i.e., schemes based on hashing, lattices, coding theory, and multivariate quadratic equations)
> We recommend that these receive low priority
> is not meant to comment on specific proposals or practical efficiency
> NSA's secret input to NIST specifically promoted lattice submissions
> NSA's secret input to NIST specifically promoted Kyber
- **Date is:** the requester's folder date for the NSA note. The folder for the NIST draft is dated November 15, 2024.
- **Source:** [NIST draft report with comments](https://nist.pqcrypto.org/foia/20241115/pqc%20round%202%20report.pdf-attachment-PQC%20Report%20on%20Round%202%20June%2016.docx); [NSA note](https://nist.pqcrypto.org/foia/20241213/FW_%20NSA%20comments_1.pdf-attachment-NSA-PQC%20comments%20%281-16-2018%29.docx); [NIST IR 8309](https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8309.pdf), §3.12; [requester's summary](https://nist.pqcrypto.org/foia/highlights.html)
- **Limits:** The requester, a cryptographer with submissions in the process, hosts the files; we didn't get them from NIST. The draft gives only the commenter's first name. The requester says it's an NSA employee, and NSA does have a post-quantum lead with that first name, but nothing in the draft confirms it. The requester also calls the published sentence a mathematical error and describes many NIST–NSA meetings. We checked neither claim.

### I04 · 2025-01-16 · South Korea selects four algorithms
- **What happened:** The KpqC competition chose HAETAE and AIMer for signatures, and SMAUG-T and NTRU+ for key establishment.
> Selected Algorithms from the KpqC Competition Round 2
> January 16, 2025
- **Date is:** announcement by the competition team.
- **Source:** [KpqC](https://kpqc.or.kr/competition_02.html)

### I05 · 2025-02-05 · China launches its own program
- **What happened:** The Institute of Commercial Cryptography Standards started the Next-generation Commercial Cryptographic Algorithms Program (NGCC), which took new public-key and hash proposals from October 9, 2025 to April 30, 2026, and updates to them until June 30.
> On February 5, 2025, ICCS released the announcement of launching NGCC on its official website
> The submission period for these two algorithms is from October 9, 2025, to June 30, 2026
> From May 1 to June 30, 2026, submitters could update the previously submitted proposals but could not submit new proposals
- **Date is:** announcement.
- **Source:** [ICCS slides at IETF 125](https://datatracker.ietf.org/meeting/125/materials/slides-125-saag-introduction-to-the-next-generation-commercial-cryptographic-algorithms-program-01)

### N13 · 2025-03-11 · NIST picks HQC as a backup
- **What happened:** HQC, built on error-correcting codes, was chosen in case ML-KEM's lattice mathematics fails. NIST expected a final standard in 2027.
> which will serve as a backup for ML-KEM
> with a finalized standard expected in 2027
- **Date is:** announcement. Not yet a standard.
- **Source:** [NIST news](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)

### R06 · 2025-05-21 · The estimated cost of breaking RSA-2048 falls
- **What happened:** A researcher estimated that fewer than a million noisy qubits could do it in under a week. The 2019 estimate was 20 million qubits in eight hours.
> in less than a week by a quantum computer with less than a million noisy qubits
> in eight hours by a quantum computer with 20 million noisy qubits
- **Date is:** posted to arXiv.
- **Source:** [arXiv 2505.15917](https://arxiv.org/abs/2505.15917)
- **Limits:** A paper estimate for a machine that doesn't exist.

### G07 · 2025-06-06 · Executive Order 14306 orders TLS 1.3 rules
- **What happened:** It gave NSA, for national security systems, and OMB, for other federal systems, until December 1, 2025 to issue requirements. Agencies must support TLS 1.3 or a successor by January 2, 2030.
> By December 1, 2025, to prepare for transition to PQC
> as soon as practicable, but not later than January 2, 2030, Transport Layer Security protocol version 1.3 or a successor version
> June 6, 2025
- **Date is:** signing. January 2, 2030 is the deadline.
- **Source:** [Executive Order 14306](https://www.whitehouse.gov/presidential-actions/2025/06/sustaining-select-efforts-to-strengthen-the-nations-cybersecurity-and-amending-executive-order-13694-and-executive-order-14144/)
- **Limits:** Supporting TLS 1.3 doesn't mean post-quantum key exchange is switched on.

### I12 · 2025-06-23 · EU countries publish a joint roadmap
- **What happened:** Member states, supported by the Commission, issued a shared roadmap and timeline.
> The EU Member States, supported by the Commission, issued a roadmap and timeline
> 23 June 2025
- **Date is:** publication.
- **Source:** [European Commission](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography)

### N14 · 2025-09 · SP 800-227 on using KEMs
- **What happened:** NIST published guidance on using key-encapsulation mechanisms such as ML-KEM.
> Date Published: September 2025
> Recommendations for Key-Encapsulation Mechanisms
- **Date is:** final publication.
- **Source:** [NIST SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final)

### N15 · 2026-05-14 · Additional signatures: nine candidates left
- **What happened:** The third round of the signature process started with nine schemes. One was withdrawn in July (B03).
> NIST has selected nine candidate algorithms to move forward to the third round
> The Round 3 candidates were announced May 14, 2026
- **Date is:** announcement.
- **Source:** [NIST IR 8610](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8610.pdf); [NIST additional signatures project](https://csrc.nist.gov/projects/pqc-dig-sig)

### I06 · 2026-06 · ISO standardizes Classic McEliece
- **What happened:** ISO/IEC standardized a scheme NIST had set aside. NIST had said in 2025 that it might later build on the ISO version.
> was standardized by ISO/IEC in [ISO-IEC] in June 2026
> After the ISO standardization process has been completed, NIST may consider developing a standard for Classic McEliece
- **Date is:** publication, as reported by BSI.
- **Source:** [BSI, Notes on Classic McEliece](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Notes_Classic_McEliece.pdf?__blob=publicationFile&v=2); [NIST IR 8545](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf)
- **Limits:** ISO's own page refused automated access, so we didn't check what else is in the amendment.

### G05 · 2026-06-22 · Executive Order 14412
- **What happened:** Federal agencies must move their high value assets and high impact systems to post-quantum key establishment by December 31, 2030, and signatures by December 31, 2031. National security systems are excluded. OMB's M-26-15 followed on June 24.
> review their inventory of HVAs and high impact systems, excluding National Security Systems
> transition all HVAs and high impact systems to use PQC for key establishment by December 31, 2030
> transition all HVAs and high impact systems to use PQC for digital signatures by December 31, 2031
- **Date is:** signing. The 2030 and 2031 dates are requirements.
- **Source:** [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/), §4; [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf)

### B03 · 2026-07-29 · HAWK is withdrawn
- **What happened:** The only lattice scheme left in NIST's extra signature round was withdrawn by its team, which said Anthropic had found a new attack.
> Anthropic discovered a new attack that approximately halves the block size required in lattice reduction
> 29 July 2026
- **Date is:** withdrawal, from the team's own page.
- **Source:** [HAWK team](https://hawk-sign.info/)
- **Limits:** HAWK was a candidate, not a standard. The team's page doesn't report a key recovered in practice, and doesn't say ML-KEM or ML-DSA is affected.

### I07 · 2026-08 · Hybrid key exchange for TLS becomes RFC 10024
- **What happened:** The IETF standardized three ways to combine ML-KEM with elliptic curves in TLS 1.3. Only X25519MLKEM768 is marked as recommended.
> X25519MLKEM768, SecP256r1MLKEM768, and SecP384r1MLKEM1024
> August 2026
> Description: X25519MLKEM768 DTLS-OK: Y Recommended: Y
> This is an Internet Standards Track document
- **Date is:** publication.
- **Source:** [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.txt)

### I08 · 2026-09-16 · Last draft of ML-KEM alone for TLS
- **What happened:** A separate document covers ML-KEM in TLS without a classical partner. After three working group last calls and several appeals, it went to the RFC Editor as an informational document. Its registry entry is "N", which means the IETF makes no statement about whether it's suitable. The working group's summary says hybrids are recommended over it.
> This clearly indicates that hybrid approach is recommended over the pure approach by the working group
> There already have been several appeals relating to this document
> that the IETF has made no statement about the suitability of the
- **Date is:** the latest draft, not the approval. On December 4, 2026 it was waiting for an editor and wasn't yet an RFC.
- **Source:** [IETF shepherd write-up](https://datatracker.ietf.org/doc/draft-ietf-tls-mlkem/shepherdwriteup/); [draft-ietf-tls-mlkem](https://datatracker.ietf.org/doc/draft-ietf-tls-mlkem/)

### I09 · 2026-09-20 · China publishes 119 candidates
- **What happened:** NGCC's first round opened with 34 signature schemes, 41 key-encapsulation schemes, 9 key-exchange protocols and 35 hash functions. In the first seven days, 191 findings were published against 89 of them, with 78 rated critical. A group using AI agents reported 110 of the findings.
> 119 first-round candidates
> 191 active findings were published for 89 candidates, 78 of them rated Critical
> discovered, verified, and disclosed 110 of those issues
- **Date is:** publication of the candidates, as reported by researchers.
- **Source:** [ePrint 2026/2266](https://eprint.iacr.org/2026/2266)
- **Limits:** The counts and ratings come from the group that reported most of the findings. They count findings, not broken designs, and the group says early AI-assisted ones mostly concerned implementations. We couldn't reach the institute's own site.

### B04 · 2026-09-29 · Germany stops recommending Classic McEliece for new work
- **What happened:** After new attacks, BSI said the scheme should no longer be used in new developments. It said ML-KEM, FrodoKEM and HQC aren't affected.
> Classic McEliece should currently no longer be used in new developments
> So far, the results do not enable a practical attack on Classic McEliece
> FrodoKEM and ML-KEM, are based on different mathematical principles and are not affected by the results
- **Date is:** the note's date.
- **Source:** [BSI, Notes on Classic McEliece](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Notes_Classic_McEliece.pdf?__blob=publicationFile&v=2)
- **Limits:** Not a practical break. BSI says the new estimates haven't been fully peer reviewed and need thorough analysis, and that hybrid use still gives at least classical security.

### S06 · 2026-10-01 · NSA restates its dates
- **What happened:** NSA repeated that from 2027 new commercial national security systems must support quantum-resistant algorithms, and that systems that can't are to be phased out by 2030.
> starting in 2027, all new commercial NSS must be capable of supporting quantum-resistant algorithms
> Oct. 1, 2026
- **Date is:** press release.
- **Source:** [NSA press release (archived)](https://web.archive.org/web/20261203075018/https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4615285/nsa-announces-post-quantum-cryptography-measures-to-safeguard-national-security/)

### N16 · 2026-10-27 · NIST IR 8547 is final
- **What happened:** NIST will deprecate quantum-vulnerable public-key cryptography, such as RSA and elliptic curves, after 2030, and disallow it under its standards after 2035.
> deprecate quantum-vulnerable public-key cryptography after 2030 and disallow its use under NIST standards and guidelines after 2035
> 10/27/26: IR 8547 (Final)
- **Date is:** final publication. Deprecated (after 2030) means still allowed but with some risk. Disallowed (after 2035) means not allowed for the stated purpose. NIST replaced these dates on 2026-12-30 (N20).
- **Source:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), §4; [publication page](https://csrc.nist.gov/pubs/ir/8547/final)

### G06 · 2026-12-02 · White House, NSA and CISA joint statement
- **What happened:** They said US AI companies had disclosed discoveries affecting some cryptography in use, that there's no immediate and widespread threat, and that upgrades should speed up. No new deadline was set.
> have disclosed discoveries that impact the security of some cryptography currently in use
> do not present an immediate and widespread threat to that cryptography
- **Date is:** publication.
- **Source:** [ONCD, NSA and CISA joint statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf)
- **Limits:** It doesn't say which cryptography is affected.

### S07 · 2026-12 · NSA lists six immediate actions
- **What happened:** NSA told organizations to inventory, move to TLS 1.3 where possible, set up post-quantum certificate authorities, replace certificates and code signing, update software, and contain what can't be upgraded. For TLS 1.3 it points to RFC 10024 if a hybrid is needed.
> Immediate Actions to Push Toward Post-Quantum
> Upgrade and configure them, where possible, to use TLS 1.3
> If needing a hybrid key exchange, configure according to IETF RFC 10024 specifications
- **Date is:** the month on the document.
- **Source:** [NSA advisory (archived)](https://web.archive.org/web/20261204023737id_/https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)

### D05 · 2026-12-02 · Nine technology companies back the US guidance
- **What happened:** Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle urged faster migration to NIST's algorithms. The page as checked on December 7, 2026 lists nine companies; an earlier version of this record listed eight.
> A joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle
> to accelerate the migration as soon as possible
- **Date is:** publication.
- **Source:** [Joint statement](https://openai.com/index/joint-statement-post-quantum-cryptography/)

### N20 · 2026-12-30 · NIST brings its transition dates forward
- **What happened:** Under its standards, NIST deprecated elliptic curves smaller than 384 bits, including P-256 and Ed25519, and will disallow them after 2027 except for information already protected. Other quantum-vulnerable public-key algorithms are deprecated after 2028, and all are planned to be generally disallowed after 2032. The new dates replace those in SP 800-131A and IR 8547 (N16).
> elliptic-curve cryptography on curves smaller than 384 bits, including P-256 and Ed25519, is deprecated
> those elliptic curves are disallowed, except for verifying signatures and recomputing keys for information that is already protected
> other quantum-vulnerable public-key algorithms, such as RSA and elliptic-curve cryptography on P-384 and larger curves, are deprecated
> quantum-vulnerable public-key algorithms are planned to be generally disallowed
> Its statuses and dates supersede the transition guidelines in SP 800-131A and NIST IR 8547
- **Date is:** publication. The first deprecation applies from that day.
- **Source:** [NIST announcement](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition); [NIST schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines)
- **Limits:** A summary. The status depends on the algorithm, its parameters and its use, and NIST says it will update the page.

### G08 · 2026-12-30 · Five US agencies name the algorithms to migrate first
- **What happened:** ODNI, ONCD, NSA, CISA and NIST listed DSA, deprecated Diffie-Hellman groups, pairing-based cryptography, and prime-field elliptic curves other than P-384 and P-521 for accelerated migration. They called the first three the most vulnerable, to be mitigated immediately.
> should be migrated to PQC on an accelerated timeline
> Prime Field Elliptic Curves other than P-384 or P-521
> are the most vulnerable and should be mitigated immediately
- **Date is:** publication.
- **Source:** [Follow-up joint statement](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)
- **Limits:** It doesn't describe an attack, and it leaves the dates to NIST and NSA guidance.
