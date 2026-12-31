# The reasons to wait, and what answered them — draft graphic evidence

**Draft · December 4, 2026.** An editorial selection from the history records, not a complete timeline. [Graphic](pqc-reasons-to-wait.svg) · [Full history](../../docs/pqc-history.md) · [CSA timeline](../../docs/csa-pqc-timeline.md).

![The reasons to wait, and what answered them](pqc-reasons-to-wait.svg)

## What it shows

The case for starting a move to post-quantum cryptography hasn't changed: data captured now can be decrypted later, and migration takes years. What changed between 2014 and 2026 is what organizations can act on. Each of four reasons to wait has a dated milestone addressing it, through the work of NIST, vendors, standards bodies and governments. One of them, the deadline, is answered only for some systems. A fifth reason, not knowing where your cryptography is, can't be removed by any outside event. Taking an inventory removes it.

CSA's quantum-safe work runs along the bottom as a 12-year band, from the working group charter opened for comment in October 2014 to December 2026. The first CSA paper found on the topic came in 2015. The graphic places CSA's work beside the other events. It doesn't claim that CSA caused, led or predicted them, and it records CSA examples that later dated.

The reasons in quotation marks are this project's paraphrases of objections an organization might raise. They aren't quotations from anyone, and the project hasn't measured how often organizations give them. Each bar starts at the left edge of the period shown and fades in; the fade marks where the display starts, not when the reason began.

This graphic covers the past. For deadlines from 2027 on, see [migration pace](migration-pace.svg).

## The reasons and their dates

Each ID is a record in [`data/history/events.md`](../history/events.md), with its source, the supporting words and its limits.

| Reason (paraphrase) | Shown on the bar | Ends | Records |
|---|---|---|---|
| "We're waiting for a production tool to enable it by default." | 2016-07-07: Google's experiment in Chrome Canary, the test version | 2022-04-08: OpenSSH 9.0 enables a hybrid post-quantum key exchange by default. Then Signal's announcement (2023-09-19), Apple's announcement (2024-02-21, rollout planned from iOS 17.4) and the IETF's publication of hybrid key exchange for TLS 1.3 as RFC 10024 (2026-08). | D01, D02, D03, D04, I07 |
| "NIST hasn't picked its algorithms yet." | 2016-12-20: NIST call; 2017-12-21: NIST announces 69 first-round candidates (82 were submitted); 2020-07-22: finalists | 2022-07-05: NIST picks its first four competition algorithms: Kyber, Dilithium, Falcon and SPHINCS+ | N03, N04, N06, N08 |
| "The competition's first standards aren't final." | 2023-08-24: drafts | 2024-08-13: FIPS 203, 204 and 205, the first standards from NIST's competition, are final | N10, N11 |
| "There's no deadline." | 2022-05-04: goal of 2035 (NSM-10); 2022-09-07: CNSA 2.0, with NSA expecting the move for national security systems to be complete by 2035; 2024-12: NSA reports required dates for national security systems (2027, 2030, 2031) | 2026-06-22: EO 14412 requires key establishment by 2030 and signatures by 2031 for US federal high value assets and high impact systems, excluding national security systems | G01, S03, S04, G05 |
| "We don't know where our cryptography is." | — | Not ended. | — |

**The hatched part of the deadline bar** runs from 2022 to June 2026. In 2022, 2035 was a goal for mitigating as much quantum risk as feasible, but obligations to inventory and plan already existed for federal agencies, with national security systems excluded: OMB's M-23-02 (G02) and the Quantum Computing Cybersecurity Preparedness Act (G03). NSA's dates for national security systems were requirements by December 2024 (S04). The June 2026 order set dates for the most important federal systems outside national security systems. NIST IR 8547, final on 2026-10-27, set deprecation of quantum-vulnerable public-key cryptography after 2030 and disallowance under NIST standards after 2035 (N16); on 2026-12-30 NIST replaced those dates with earlier ones (N20). Neither is on the graphic. These federal requirements set no common deadline for other organizations, so for many readers this reason has shrunk rather than gone.

**Side note: R06.** A 2025 estimate put the machine needed to break RSA-2048 at under one million noisy qubits, in under a week. The same paper cites the 2019 estimate of 20 million, in eight hours. These are paper estimates for a machine that doesn't exist, so the graphic shows them as context rather than as a reason going away.

## CSA's band

Dates and titles are from the [CSA timeline](../../docs/csa-pqc-timeline.md). The short labels summarize points that the [review of CSA's guidance](../../docs/csa-guidance-still-current.md) found still hold.

| Date | Label | CSA source |
|---|---|---|
| 2014-10-24 | Working group charter for comment | [Charter opened for comment](https://cloudsecurityalliance.org/press-releases/2014/10/24/csa-seeks-input-on-open-peer-review-csa-quantum-safe-security-working-group-charter) |
| 2015-05-19 | Data captured now can be decrypted later | [What is Quantum-Safe Security](https://cloudsecurityalliance.org/artifacts/what-is-quantum-safe-security), p2 |
| 2017-03-13 | Start now; manage it as a risk | [Applied Quantum-Safe Security](https://cloudsecurityalliance.org/artifacts/applied-quantum-safe-security/), p4–5 |
| 2019-05-23 | X + Y > Z; inventory; crypto-agility | [Preparing Enterprises for the Quantum Computing Cybersecurity Threats](https://cloudsecurityalliance.org/artifacts/preparing-enterprises-for-the-quantum-computing-cybersecurity-threats), p7–11 |
| 2021-10-19 | A project plan | [Practical Preparations for the Post-Quantum World](https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world) |
| 2024-07-30 | Mapped to the Cloud Controls Matrix | [Governance with the Cloud Controls Matrix](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix) |
| 2026-08-19 | Key management | [Post-Quantum Cryptography Key Management](https://cloudsecurityalliance.org/artifacts/post-quantum-cryptography-key-management) |
| 2026-12-04 | Start with one critical service within 30 days | [Joint statement](https://cloudsecurityalliance.org/accelerating-pqc) |

The last two markers share one label, which dates each.

**CSA examples that later dated.** CSA papers up to 2021 listed SIKE and Rainbow among candidates, though the 2021 paper warned that candidates might be dropped. SIKE was broken in 2022 (B02). An attack recovered Rainbow keys for the smallest parameters of its second-round version, and NIST didn't select it (B01). CSA sources have recommended different things about quantum key distribution. See "Dated, changed or wrong" in the [guidance review](../../docs/csa-guidance-still-current.md#dated-changed-or-wrong).

**Credit.** A researcher at the University of Waterloo presented X + Y > Z at ETSI's first quantum-safe workshop in 2013 (R10). CSA's 2019 paper uses it. The records don't establish who framed it first.

## Why these, and what was left out

The graphic answers the reader's question "why start now?" rather than telling the whole history; the [history page](../../docs/pqc-history.md) has that. Not plotted on the main bars:

- **Research and standards before 2014**, from McEliece in 1978 on. The field is much older than the 12 years shown. Lattice cryptography had IEEE and US banking standards by 2010 (I13, I14), so the second and third rows are about NIST's competition, not about the first post-quantum standards anywhere. The axis starts in 2014 to match CSA's band.
- **NIST's hash-based signatures outside the competition** (SP 800-208, 2020; N07), and Germany's recommendations from 2020 (I03).
- **Breaks, withdrawals and changed recommendations** (B01–B04). They argue for being able to change algorithms again, which is a different point. The footnotes mention B01 and B02 only as CSA examples that later dated.
- **Algorithm selections, recommendations, calls for proposals, candidate lists and migration roadmaps outside the US** (I03, I04, I05, I09, I11, I12). The deadline row uses US dates because they are the firmest dated requirements in the records. That doesn't make them universal.
- **NSA's later restatement of its dates** (S06). Future deadlines are in the [migration pace](migration-pace.svg) graphic.

## How it was made

[`pqc-reasons-to-wait.py`](pqc-reasons-to-wait.py) writes the SVG, with each date placed in proportion within its year. Run `python3 pqc-reasons-to-wait.py pqc-reasons-to-wait.svg` to regenerate it. Every record cited here passes the history checker (`python3 data/history/check_events.py`), which checks each record's supporting words against its live source.

## Graphic review

Draft. Still to check: the accessible title and description, the linked text alternative, rendering on GitHub on desktop and mobile and in dark mode, and independent technical and editorial review before public release.
