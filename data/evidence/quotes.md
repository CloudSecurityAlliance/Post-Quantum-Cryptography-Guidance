# Quote records

The full sentence behind each quotation we use, what surrounds it, and whether it's right. The [README](README.md) explains the format. Record IDs are kept stable, so numbering has gaps. Check them with `python3 data/evidence/check_quotes.py`.

### Q01. Grover and symmetric keys

> It is believed that Grover's Algorithm will be able to break any symmetric key currently in use, for which the maximum key length is 128 bits.

- **Source:** CSA Quantum-Safe Security Working Group, [*A Day Without Safe Cryptography*](https://cloudsecurityalliance.org/artifacts/a-day-without-safe-cryptography), 2018-04-19, p. 8. `secid:reference/cloudsecurityalliance.org/artifacts#a-day-without-safe-cryptography`
- **Around it:** The next sentence says that doubling the key to 256 bits keeps it safe for the foreseeable future.
- **Is it right?** No. AES already allowed 192 and 256 bits, and the NIST PQC FAQ says Grover is quite likely to give little or no advantage against AES.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (dated or wrong)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `570cf59b9d7deccb`

### Q05. Hybrids need careful design

> It is questionable how much security a hybrid model may provide—if any—without careful thought.

- **Source:** CSA Quantum-Safe Security Working Group, [*Mitigating the Quantum Threat with Hybrid Cryptography*](https://cloudsecurityalliance.org/artifacts/mitigating-the-quantum-threat-with-hybrid-cryptography), 2019-06-17, p. 8, just before the conclusion. `secid:reference/cloudsecurityalliance.org/artifacts#mitigating-the-quantum-threat-with-hybrid-cryptography`
- **Around it:** Follows a warning that small configuration or coding mistakes can remove protection, and a call for standards and formal analysis. The conclusion says hybrids offer a degree of security where data or systems must last a long time, and that organizations not worried about later decryption may be wise to wait for standards.
- **Is it right?** A fair warning. NIST IR 8547 (§3.2.1) also calls for case-by-case analysis. It doesn't say hybrids are useless.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (combining algorithms)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `8485047521f59b54`

### Q06. CSA on QKD in 2024

> QKD technologies are considered advantageous by some but impractical by others.

- **Source:** CSA Quantum-Safe Security Working Group, [*Quantum-Safe Security Governance with the Cloud Controls Matrix*](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix), 2024-07-30, Relevant Quantum Technologies in Development. `secid:reference/cloudsecurityalliance.org/artifacts#quantum-safe-security-governance-with-the-cloud-controls-matrix`
- **Around it:** It goes on to say that QKD isn't a cryptography algorithm or part of any PQC solution, and that no extra CCM control is needed.
- **Is it right?** A fair summary of divided opinion. It takes no side, so it isn't advice for or against QKD.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (QKD); [2026-12-04-key-distribution-and-qkd.md](../../docs/decisions/2026-12-04-key-distribution-and-qkd.md) (opening)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `38462cb14227b47e`

### Q07. PQC as a drop-in

> For the most part, post-quantum cryptography can function as a drop-in replacement to legacy cryptography, with some differences.

- **Source:** CSA Quantum-Safe Security Working Group, [*What is Post-Quantum Cryptography*](https://cloudsecurityalliance.org/artifacts/what-is-post-quantum-cryptography), 2015-09-28, p. 4. `secid:reference/cloudsecurityalliance.org/artifacts#what-is-post-quantum-cryptography`
- **Around it:** The next sentences warn that many PQC algorithms need larger keys, add that some schemes already perform as well as older ones or better, and say the best choice depends on the application.
- **Is it right?** Too optimistic. Later CSA papers add protocol changes and long migrations.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (dated or wrong)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `dc1599ce5de422a9`

### Q08. What a hybrid is meant to do

> The desired property of hybrid techniques is that derived keys remain secure if at least one of the component schemes is secure.

- **Source:** NIST, [*NIST IR 8547, Transition to Post-Quantum Cryptography Standards*](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), 2026-10, §3.2.1.
- **Around it:** The next sentence says the properties can be complex and need case-by-case analysis.
- **Is it right?** Yes, as a design goal. "Desired" matters: it isn't a guarantee.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (combining algorithms); [research-watchlist.md](../../docs/research-watchlist.md) (combining key sources); [2026-12-04-key-distribution-and-qkd.md](../../docs/decisions/2026-12-04-key-distribution-and-qkd.md) (K11)
- **Copy read:** Text extracted from the PDF, 2026-12-04; SHA-256 of the PDF file starts `3049cdfdd7c20417`

### Q09. Who uses QKD

> For all examples identified, QKD use is limited to research, testbeds, and pilot deployments rather than fully-fledged operational systems.

- **Source:** Independent researchers, for the UK government, [*Quantum Key Distribution Research Report*](https://www.gov.uk/government/publications/quantum-key-distribution-research-report/quantum-key-distribution-research-report), 2026-06, §1.2. §6 repeats the point as "largely limited".
- **Around it:** The study names banking and aerospace as the few users outside academia.
- **Is it right?** As far as the study looked. "Identified" matters: it isn't a finding about all use worldwide. The study rests on 38 interviews, 74% of them in the UK. Nine international users were approached and one agreed to talk.
- **Used in:** [research-watchlist.md](../../docs/research-watchlist.md) (where QKD fits); [2026-12-04-key-distribution-and-qkd.md](../../docs/decisions/2026-12-04-key-distribution-and-qkd.md) (K08)
- **Copy read:** Text of the web page, 2026-12-04; no fingerprint, because web pages change

### Q13. NSA and Suite B

> announced that it is planning to transition to a new cipher suite (Suite B) that is resistant to quantum attacks.

- **Source:** CSA Quantum-Safe Security Working Group, [*What is Post-Quantum Cryptography*](https://cloudsecurityalliance.org/artifacts/what-is-post-quantum-cryptography), 2015-09-28, p. 3. `secid:reference/cloudsecurityalliance.org/artifacts#what-is-post-quantum-cryptography`
- **Around it:** Given as evidence that integrating post-quantum algorithms should start now. Footnote 1 gives the source.
- **Is it right?** No, and it was wrong when written. In August 2015 NSA announced a move away from Suite B, toward quantum-resistant algorithms. Suite B's elliptic-curve algorithms are among those a quantum computer would break.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (dated or wrong)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `dc1599ce5de422a9`. Checked in the PDF.
- **Text damaged:** The sentence's subject, "The US National Security Agency (NSA)", comes first in the PDF. In the server text, the word "today." from the previous sentence lands between the subject and "announced", so the record starts at "announced". The full sentence on PDF p3 reads: "The US National Security Agency (NSA) announced that it is planning to transition to a new cipher suite (Suite B) that is resistant to quantum attacks."

### Q14. AES-128 as quantum-susceptible

> Symmetric ciphers with key sizes less than 256-bits and older ciphers, including AES-128.

- **Source:** CSA Quantum-Safe Security Working Group, [*Practical Preparations for the Post-Quantum World*](https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world), 2021-10-19, §2.5.3. `secid:reference/cloudsecurityalliance.org/artifacts#practical-preparations-for-the-post-quantum-world`
- **Around it:** A bullet in a list of what the paper counts as quantum-susceptible. Others on the list are RSA, Diffie-Hellman and ECC, hashes under 256 bits, and unknown or homegrown cryptography.
- **Is it right?** No, by NIST's view, then and now. NIST's PQC FAQ said in November 2018 that AES-128 "will remain secure for decades to come", and NIST doesn't expect to move away from it or its other symmetric standards (IR 8547 §2.1, §4.1.3). AES-256 is extra margin, not a requirement.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (dated or wrong)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `86d0bda03d2b2f15`. No PDF could be downloaded, so the wording is unconfirmed in a second copy.

### Q15. Examples of 256-bit symmetric algorithms

> This means generally accepted traditional symmetric algorithms with key sizes 256-bits or longer, including AES, SHAKE, and SNOW 3G.

- **Source:** CSA Quantum-Safe Security Working Group, [*Practical Preparations for the Post-Quantum World*](https://cloudsecurityalliance.org/artifacts/practical-preparations-for-the-post-quantum-world), 2021-10-19, §2.6.2.2, "Strengthen Symmetric Key Sizes". `secid:reference/cloudsecurityalliance.org/artifacts#practical-preparations-for-the-post-quantum-world`
- **Around it:** The sentence before calls for generally accepted quantum-resistant ciphers and key sizes.
- **Is it right?** Only AES-256 fits. SHAKE is an extendable-output function (FIPS 202), not a cipher, and SNOW 3G uses 128-bit keys.
- **Used in:** [csa-guidance-still-current.md](../../docs/csa-guidance-still-current.md) (dated or wrong)
- **Copy read:** The CSA MCP server's `content_markdown`, 2026-12-04, SHA-256 starts `86d0bda03d2b2f15`. No PDF could be downloaded, so the wording is unconfirmed in a second copy.
