# Misconceptions about post-quantum cryptography, and how to answer them

December 14, 2026 (MC41 and NIST's new dates added December 31, 2026). Status: authored and AI-reviewed; not yet tested in graded runs (behavior cases: #120).

These beliefs come up again and again, in [news coverage](questions-from-the-news.md), in [community discussion](questions-from-the-community.md) and in planning conversations. Each entry gives:
- what people say;
- who it comes from;
- what is true in it;
- the correction;
- the evidence;
- where the skills handle it.

**Heard from** is marked in one of two ways. *Observed* means the belief appears in the news or community research. *Expected* means it is an audience we anticipate but haven't yet documented. Neither is a measure of how common the belief is.

The IDs are stable, so behavior cases and issues can cite them.

**How to answer.** Correct without condescension. Most misconceptions contain something true; start there. Then measure, make sense of it, give options, and offer guidance the person can justify and defend.

Two kinds of claims need care:
- **Claims about the December 2026 disclosures.** The public record is incomplete, so say what is established and what isn't. See the [current situation briefing](intelligence.md).
- **Claims about a specific product or deployment.** Ask for the version, the configuration and an observation; don't infer from a name.

## The threat and the news

### MC01 · "Encryption is broken now."
- **Heard from:** readers of the December news *(observed)*.
- **True in it:** the December 2 US statement reports discoveries affecting some cryptography in use, and authorities urge faster migration.
- **Correction:**
  - The statement did not publicly identify which algorithms are affected, and it assessed no immediate widespread threat.
  - No public source establishes a practical, general break of RSA, elliptic curves, AES or the NIST post-quantum standards.
  - The risk that is planned for: a large enough fault-tolerant quantum computer would break conventional RSA and discrete-logarithm (including elliptic-curve) key exchange and signatures, and confidential data recorded now could be decrypted then.
- **Evidence:** [current situation briefing](intelligence.md); [US statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf).
- **Skills:** `pqc-start` (the brief), `assess`.

### MC02 · "Nothing is broken, so there's nothing to do."
- **Heard from:** practitioners, providers *(expected)*.
- **True in it:** the December statement assessed no immediate widespread threat, and no public source shows a practical, general break.
- **Correction:** the reason to move now is lead time and data lifetime.
  - Migration across products, suppliers and devices takes years.
  - Confidential data recorded today stays at risk for as long as it must stay secret.
  - Dated timelines exist regardless of the news. Under NIST standards and guidelines, elliptic curves smaller than 384 bits, such as P-256, are deprecated now and disallowed after 2027; other quantum-vulnerable public-key algorithms, such as RSA, are deprecated after 2028; and all are planned to be generally disallowed after 2032. OMB, CNSA 2.0 and NCSC set their own dates and scopes (MC27).
- **Evidence:** [NIST's schedule](https://csrc.nist.gov/projects/crypto-transitions/timelines) (December 30, 2026); [strategy: obligations](STRATEGY.md#obligations-the-plans-rely-on).
- **Skills:** `pqc-start`, `pqc-plan`, `pqc-data-exposure`.

### MC03 · "It's marketing, a stock play, or politics."
- **Heard from:** community discussion *(observed)*.
- **True in it:** many voices sell post-quantum products, and a joint statement from companies isn't independent technical confirmation.
- **Correction:**
  - Judge claims by their sources, not by who repeats them.
  - The NIST standards and the government timelines predate the December news, and the threat to public-key cryptography from a large quantum computer has been understood since the 1990s.
  - A product claim that names no standard is incomplete, not necessarily false. Ask for the standard and a way to verify it.
- **Evidence:** [current situation briefing](intelligence.md), "the chronology matters"; [CSA publication history](csa-pqc-publications.md).
- **Skills:** `pqc-start`, `assess`, `pqc-vendors`.

### MC04 · "Quantum computers are decades away, or will never work, so we can wait."
- **Heard from:** engineers, finance *(expected)*.
- **True in it:** nobody can date a cryptographically relevant quantum computer, and estimates vary widely.
- **Correction:** the decision doesn't need a date. Compare three things:
  - how long the data must stay secret;
  - how long migration takes;
  - the range of estimates.

  If the first two together exceed the time until such a machine might exist, plan now: some data protected during the migration could still matter when it arrives. This is a planning trigger. It doesn't show that any particular record is already exposed, so say which flows could be recorded, and when. Signatures need their own analysis (MC12). Deadlines also apply whatever the forecast.
- **Evidence:** the Mosca-style comparison in `pqc-data-exposure`; [CSA's 2019 "X + Y > Z"](csa-pqc-publications.md).
- **Skills:** `pqc-data-exposure`, `pqc-plan`.

### MC05 · "The new algorithms are backdoored; NSA or NIST can't be trusted."
- **Heard from:** community discussion *(observed)*.
- **True in it:** distrust has history. NIST removed the Dual_EC_DRBG random number generator from its draft recommendations in 2014 after concerns about it, and from the final revision in 2015.
- **Correction:**
  - The post-quantum algorithms came out of an open, years-long international competition with public analysis. Several candidates were broken in public, SIKE among them, which is the process working.
  - Hybrid key exchange, widely deployed in TLS, is designed to keep data confidential as long as either component holds. That depends on a sound combiner and a correct implementation.
- **Evidence:** [NIST on Dual_EC_DRBG](https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations) and [SP 800-90A Rev. 1](https://csrc.nist.gov/pubs/sp/800/90/a/r1/final); [NIST's fourth-round report](https://csrc.nist.gov/pubs/ir/8545/final), on SIKE; [NIST's announcement of FIPS 203, 204 and 205](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards); [RFC 9958](https://www.rfc-editor.org/rfc/rfc9958.html) on hybrid confidentiality.
- **Skills:** `assess`, `pqc-validate`.

### MC06 · "Post-quantum cryptography is broken too, so why move?"
- **Heard from:** readers of the December news *(observed)*.
- **True in it:** some candidates were broken during NIST's selection, and lattice research continues. In November 2026, published research described a quantum algorithm against structured (module) lattice problems, the family behind ML-KEM and ML-DSA.
- **Correction:**
  - The Cryptography Incident Review Group's initial assessment found that the new algorithm needs far more computation than existing attacks, and that the NIST structured-lattice standards remain secure. It advised higher security levels, hybrids and a more diverse set of standards.
  - Not every standard is lattice-based. SLH-DSA (FIPS 205) is hash-based, and NIST selected HQC, a code-based key encapsulation mechanism, as a backup to ML-KEM.
  - Keep the undisclosed US findings separate; their details aren't public.
  - The lesson is agility: be able to change algorithms again (MC30).
- **Evidence:** [CIRG initial assessment](https://cirg.org/statements/1/); [current situation briefing](intelligence.md); [NIST selects HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption).
- **Skills:** `assess`, `pqc-plan`, `pqc-validate`.

### MC07 · "The attack would take longer than the age of the universe, so this is all theory."
- **Heard from:** community discussion *(observed)*.
- **True in it:** some published lattice attacks are far beyond practical computation.
- **Correction:** this mixes up three separate questions:
  - research on structured lattices, which bears on ML-KEM and ML-DSA;
  - Shor's algorithm on a future quantum computer, which breaks RSA and elliptic curves;
  - the December US disclosures, whose details aren't public.

  The impracticality of one says nothing about the others.
- **Evidence:** [current situation briefing](intelligence.md); [CIRG initial assessment](https://cirg.org/statements/1/).
- **Skills:** `assess`.

## What is and isn't affected

### MC08 · "AES is broken; we have to replace symmetric encryption."
- **Heard from:** leadership, the public *(expected)*.
- **True in it:** Grover's algorithm gives a theoretical speedup for generic key search, and CNSA 2.0 specifies AES-256 for national security systems.
- **Correction:**
  - NIST considers approved symmetric primitives with at least 128 bits of classical security to meet at least its lowest post-quantum security category, and places AES-128, AES-192 and AES-256 in categories 1, 3 and 5. Legacy 112-bit primitives are treated separately.
  - The urgent work is public-key key exchange and signatures.
  - Check how symmetric keys are established and protected, because that is often public-key cryptography.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf); [CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) ([archived copy](https://web.archive.org/web/20251223232129id_/https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF)).
- **Skills:** `pqc-start`, `assess`.

### MC09 · "Use bigger RSA keys, like RSA-4096."
- **Heard from:** community discussion *(observed)*.
- **True in it:** larger keys resist classical attacks for longer.
- **Correction:** on a sufficiently capable fault-tolerant quantum computer, Shor's algorithm breaks RSA at any practical key size, so a bigger key isn't a post-quantum fix. It also costs performance.
- **Evidence:** [current situation briefing](intelligence.md), the established technical baseline.
- **Skills:** `assess`, `pqc-validate`.

### MC10 · "TLS 1.3 means we're post-quantum."
- **Heard from:** community discussion *(observed)*.
- **True in it:** post-quantum key exchange in TLS is built on TLS 1.3, and NSA's December advisory says to move to TLS 1.3 where possible.
- **Correction:**
  - TLS 1.3 uses classical key exchange unless a post-quantum or hybrid group is configured and actually negotiated. On a full handshake, check the negotiated group, not the version.
  - Resumption and pre-shared keys need separate assessment:
    - early (0-RTT) data is protected by the pre-shared key alone;
    - a resumed or pre-shared-key handshake *without* a fresh key share depends entirely on how that key was established, from an earlier connection or provisioned externally;
    - a resumed handshake *with* a fresh hybrid share protects its later traffic with that share as well.

    Where you can't trace a pre-shared key's origin, record its protection as unknown.
- **Evidence:** [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html), sections 2.2, 2.3 and 4.2.9; [RFC 10024](https://www.rfc-editor.org/info/rfc10024/); the [public website check](../prompt-scripts/public-website-check.md).
- **Skills:** `pqc-inventory`, `pqc-data-exposure`, `assess`.

### MC11 · "We need to rotate all our passwords."
- **Heard from:** individuals *(observed)*.
- **True in it:** a password sent over a recorded connection protected by classical key exchange could be recovered later. If it is still valid, or reused elsewhere, it would still be useful.
- **Correction:**
  - The announcement alone doesn't call for a mass reset.
  - NIST's guidance is not to force periodic password changes, but to force a change when there is evidence of compromise.
  - Assess which credentials crossed links that could be recorded, whether they are still valid or reused, and what other factors protect the accounts. Additional factors limit abuse of an account but can't make a disclosed password secret again.
  - Long-lived secrets and data usually matter more.
- **Evidence:** [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), section 3.1.1.2.
- **Skills:** `assess`, `pqc-data-exposure`.

### MC12 · "Signatures need the same urgency as encrypted data," or "signatures can wait."
- **Heard from:** practitioners *(expected)*.
- **True in it:** signatures and confidentiality do face different risks.
- **Correction:**
  - Recording a session today creates no later decryption risk for its handshake signature. To impersonate someone in a live session, an attacker must be able to sign at the moment the verifier accepts the handshake, whether with a quantum computer or a key recovered earlier that is still trusted.
  - A future attacker who can derive a signing key could, however, sign new artifacts, including ones that claim to be old. Whether a verifier accepts them depends on its trust policy and on independent evidence of when the original existed.
  - So firmware and code that are verified for years carry a real authenticity risk. They need verifiers that can be updated, and vulnerable signing keys retired in time.
  - Records that need long-term proof of when they existed need trusted timestamps, and renewal of archival evidence before the old protection weakens.
  - Trust anchors, firmware signing and boot chains can also be the slowest to change, and some can't be changed in place.
- **Evidence:** [OpenSSH on live sessions](https://www.openssh.org/pq.html); [RFC 4998](https://www.rfc-editor.org/info/rfc4998/) (evidence records); [RFC 9124](https://www.rfc-editor.org/rfc/rfc9124.html) (firmware update manifests); [strategy, choice 8](STRATEGY.md#strategic-choices).
- **Skills:** `pqc-plan`, `pqc-inventory`.

### MC13 · "Our site already uses post-quantum certificates."
- **Heard from:** website owners *(observed)*.
- **True in it:** many sites already negotiate post-quantum or hybrid *key exchange*, through CDNs and browsers.
- **Correction:**
  - Key exchange and certificates are different things. As of the CA/Browser Forum's TLS Baseline Requirements version 2.3.2 (December 3, 2026), publicly trusted TLS certificates use classical algorithms. Check the current version, and the policy of the root program you care about, such as Chrome's.
  - Private PKI and experimental trust stores can differ.
  - Inspect the leaf certificate's public key, the issuer's signature and the handshake group separately. A hybrid key exchange protects confidentiality, not authentication.
- **Evidence:** [CA/Browser Forum TLS Baseline Requirements](https://cabforum.org/working-groups/server/baseline-requirements/requirements/), section 7.1.3; [Chrome Root Program Policy](https://www.chromium.org/Home/chromium-security/root-ca-policy/); the [public website check](../prompt-scripts/public-website-check.md) and [certificate inventory](../prompt-scripts/certificate-inventory.md) prompt scripts.
- **Skills:** `pqc-inventory`, `assess`.

### MC14 · "It's only on our internal network, so it's safe."
- **Heard from:** self-hosters, IT teams *(observed)*.
- **True in it:** an internal path may have fewer people able to record it.
- **Correction:** exposure depends on who can observe each hop, and on how long the data matters. Internal links can cross shared infrastructure, cloud networks, providers and wireless, and network location alone isn't a basis for trust. Establish who can observe each hop.
- **Evidence:** [NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207) (zero trust); per-hop triage in `pqc-data-exposure`.
- **Skills:** `pqc-data-exposure`.

### MC15 · "Nobody wants our data; harvest-now-decrypt-later doesn't apply to us."
- **Heard from:** managed service providers, small businesses *(observed)*.
- **True in it:** an organization with nothing that must stay secret for years has less at stake from recording now. For it, this is mostly a matter of supplier updates and timelines.
- **Correction:** decide from data, not from size. Ask which data would still cause harm if disclosed years from now: health records, legal matters, trade secrets, personal data, keys and credentials. Long retention is a clue, not the answer; what matters is how long disclosure would hurt. You may well not be an early target, because the first capable machines will probably be scarce and expensive. But [attack costs may fall later](business-modernization.md#the-threat-horizon-isnt-a-single-moment), while recorded copies can still be kept. The UK's NCSC [expects](https://www.ncsc.gov.uk/paper/next-steps-in-preparing-for-post-quantum-cryptography) recording now to be worthwhile only for very high-value information, because storage for decades is costly. All of this helps decide what to do first; none of it rules out long-lived data.
- **Evidence:** `pqc-data-exposure` (lifetime, with its source); [business modernization](business-modernization.md) (attack cost over time, with sources and what is our own reasoning).
- **Skills:** `pqc-data-exposure`, `pqc-start`.

### MC16 · "Everything was already harvested, so it's too late."
- **Heard from:** anxious readers *(expected)*.
- **True in it:** whatever an adversary recorded, it keeps.
- **Correction:**
  - Say what *could* have been observed, not that it was. Without evidence, recording is a possibility, not a fact.
  - No action changes an adversary's earlier copy. Different actions do different things:
    - rotating a credential or key stops its future use, once verifiers reject the old one;
    - for copies you still control, rewrapping a data key protects them only if that data key was never exposed; if it could be recovered from an earlier wrapper, re-encrypt the data under a fresh key;
    - moving to post-quantum key exchange limits exposure from now on.
- **Evidence:** `pqc-data-exposure` (no "harvested" without evidence; stored copies; rotation); [NIST SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf) (key management).
- **Skills:** `pqc-data-exposure`.

## What to do about it

### MC17 · "It's all on our vendors; there's nothing for us to do."
- **Heard from:** managed service providers, small businesses *(observed)*.
- **True in it:** many organizations will get post-quantum cryptography mainly through vendor and provider updates.
- **Correction:**
  - Waiting can be managed. Ask each vendor for dates and a way to verify them, and track the answers.
  - The project recommends giving every dependency an owner, the latest safe decision date and a fallback.
  - Plan to replace devices that will never be updated before the last practical window closes.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md).
- **Skills:** `pqc-vendors`, `pqc-plan`.

### MC18 · "It'll just arrive through updates."
- **Heard from:** self-hosters *(observed)*.
- **True in it:** for key exchange on updated software, much of it does.
  - OpenSSH has offered hybrid post-quantum key exchange by default since version 9.0, and made `mlkem768x25519-sha256` the default in 10.0.
  - Chrome moved its hybrid TLS key exchange to ML-KEM in 2024.
- **Correction:**
  - Updates help only where they are applied, where both ends support the new algorithm, and where configuration doesn't override the defaults.
  - Very old clients, devices that are no longer updated, custom code, and the certificates and signing keys you issue need their own work.
  - An update doesn't show what a particular connection negotiates. Measure it.
- **Evidence:** [OpenSSH post-quantum page](https://www.openssh.org/pq.html); [Chrome's ML-KEM change](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html); [observed handshake negotiation](../prompt-scripts/observed-handshake-negotiation.md).
- **Skills:** `pqc-inventory`, `assess`.

### MC19 · "Configured, supported, or present means protected."
- **Heard from:** engineers, auditors *(expected)*.
- **True in it:** configuration is a necessary step, and defaults can turn a feature on without any configuration.
- **Correction:**
  - A library that supports post-quantum cryptography, a configuration that enables it, and a connection that actually negotiates it are three different facts.
  - One successful handshake doesn't show enforcement, or that fallback to classical key exchange can't happen.
  - Report what was observed, with its scope and date.
- **Evidence:** [confidence framework](../references/confidence-framework.md).
- **Skills:** `pqc-inventory`, `pqc-validate`.

### MC20 · "A vendor saying 'quantum-safe' is enough."
- **Heard from:** procurement *(expected)*.
- **True in it:** vendors do ship post-quantum features.
- **Correction:**
  - First ask which cryptographic function: key establishment (FIPS 203, or a named hybrid group) or signatures (FIPS 204 or 205).
  - Then ask which product version and configuration, whether it is on by default, and how to verify it.
  - Absolutes like "unbreakable" are red flags.
  - For material available only under a nondisclosure agreement, record who reviewed it, what it covers, and what remains unverified.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md).
- **Skills:** `pqc-vendors`, `pqc-validate`.

### MC21 · "Buy a quantum-safe product," or "quantum key distribution solves it."
- **Heard from:** sales pitches, leadership *(observed for QKD; expected otherwise)*.
- **True in it:** some products help. Quantum key distribution (QKD) can distribute key material over a suitable link.
- **Correction:**
  - Most of the work is inventory, configuration, vendor management and timing. A purchase changes some services, suppliers or risks, and someone still owns the rest. This project's skills don't start with a purchase.
  - QKD needs special hardware and links, and it doesn't authenticate on its own.
  - NSA doesn't recommend QKD for national security systems, citing its limitations. NCSC recommends post-quantum cryptography as the primary solution and notes that QKD lacks authentication.
- **Evidence:** [NSA on QKD](https://www.nsa.gov/Cybersecurity/Quantum-Key-Distribution-QKD-and-Quantum-Cryptography-QC/); [NCSC on quantum networking technologies](https://www.ncsc.gov.uk/paper/quantum-networking-technologies).
- **Skills:** `pqc-start`, `pqc-vendors`.

### MC22 · "We have to replace everything at once."
- **Heard from:** leadership, boards *(expected)*.
- **True in it:** the scope is broad.
- **Correction:**
  - Sequence the work by data lifetime, exposure, dependencies and renewal cycles. Much of it can ride on upgrades already planned.
  - Urgent replacement can be justified for a critical dependency that can't be updated. As a default, emergency rip-and-replace cuts corners.
- **Evidence:** [business-aware modernization](business-modernization.md).
- **Skills:** `pqc-where-to-start`, `pqc-plan`.

### MC23 · "We need a complete inventory before we can do anything."
- **Heard from:** enterprise teams *(expected)*.
- **True in it:** you can't size what you can't see.
- **Correction:**
  - Inventory grows from a starting point. Begin where a decision is needed, measure that, and decide.
  - Some actions don't wait for a full inventory: supplier questions, procurement requirements, patching.
- **Evidence:** `pqc-inventory` (one service at a time; start from what exists).
- **Skills:** `pqc-inventory`, `pqc-where-to-start`.

### MC24 · "Every organization should start the same way."
- **Heard from:** generic checklists *(expected)*.
- **True in it:** some steps recur in most plans: measuring dependencies, asking suppliers, naming owners.
- **Correction:**
  - The right starting point depends on the goal, resources, governance, risk culture, what is outsourced, and what is already changing.
  - It might be a renewal, a system to learn on, the longest-lived data, supplier questions, or several of these at once.
  - Choose it with reasons and alternatives.
- **Evidence:** [strategy, choice 2](STRATEGY.md#strategic-choices).
- **Skills:** `pqc-where-to-start`, `pqc-start`.

### MC25 · "Stacking more algorithms is always safer," or "a stack is as strong as its strongest link."
- **Heard from:** community discussion *(observed)*.
- **True in it:** combining a classical and a post-quantum algorithm is a sound hedge when it is done properly.
- **Correction:**
  - How algorithms are combined matters. A hybrid needs a sound combiner, a correct implementation, and analysis for the application.
  - Ad hoc stacking adds cost and new ways to fail.
  - Use standardized hybrid constructions where your profile allows them (MC26).
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), section 3.2; [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html).
- **Skills:** `assess`, `pqc-validate`.

### MC26 · "Hybrid is required everywhere," or "hybrid is pointless; go pure post-quantum."
- **Heard from:** engineers *(expected)*.
- **True in it:** hybrids are common in today's deployments, and pure post-quantum is the target in some profiles.
- **Correction:** it depends on the profile.
  - NIST allows hybrids and calls for analysis specific to each application. Its December 30, 2026 dates don't end that: a disallowed curve can still be one part of a hybrid [if another part is approved](../data/migration-timelines.md#nists-revised-schedule-and-hybrids).
  - For national security systems, NSA doesn't require hybrids for security and directs users away from hybrid or nonstandard solutions, except where it specifically allows them (for example, for interoperability).
  - France's ANSSI, by contrast, recommends hybridization.

  Follow the profile that applies to you.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf); [CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) ([archived copy](https://web.archive.org/web/20251223232129id_/https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF)); [ANSSI's December 2026 opinion](https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/) (in French).
- **Skills:** `assess`, `pqc-plan`.

### MC27 · "There's one deadline for everyone: 2030 or 2035."
- **Heard from:** news coverage *(observed)*.
- **True in it:** NIST's earlier dates (after 2030 and after 2035) are widely cited. NIST replaced them on December 30, 2026.
- **Correction:** obligations differ by issuer, jurisdiction, sector and contract. NIST, OMB, CNSA 2.0, NCSC, the EU and customers' own requirements each have their own scope and force. Find the ones that bind you, from the issuer's text (MC38).
- **Evidence:** [strategy: obligations](STRATEGY.md#obligations-the-plans-rely-on); [migration timeline data](../data/migration-timelines.json).
- **Skills:** `pqc-plan`, `pqc-validate`.

### MC28 · "Post-quantum cryptography is too big and slow to deploy."
- **Heard from:** engineers *(expected)*.
- **True in it:** many keys, ciphertexts and signatures are much larger. For example:
  - ML-KEM-768 sends a 1,184-byte key and a 1,088-byte ciphertext, where X25519 sends 32 bytes each way;
  - an ML-DSA-65 signature is 3,309 bytes.

  That can matter for constrained devices, packet sizes and some middleboxes.
- **Correction:**
  - Size alone misleads in both directions. SLH-DSA-SHA2-128s has a 32-byte public key but a 7,856-byte signature.
  - The hybrid TLS group X25519MLKEM768 is widely deployed in browsers and CDNs.
  - Measure CPU, memory, wire size, tail latency and client compatibility on your own systems before deciding.
- **Evidence:** [FIPS 205](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf); [NIST's announcement of FIPS 203, 204 and 205](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards); [RFC 10024](https://www.rfc-editor.org/info/rfc10024/); the [canary runbook](../prompt-scripts/hybrid-kex-canary-runbook.md) (a measurement procedure).
- **Skills:** `pqc-plan`, `assess`.

### MC29 · "Turning it on can't break anything."
- **Heard from:** engineers *(expected)*.
- **True in it:** many clients handle hybrid groups fine.
- **Correction:**
  - Some clients and middleboxes fail on larger handshakes, and clients that fail often don't reach the access logs.
  - Test in staging with a rollback, and measure which representative clients succeed against a baseline of normal failures.
  - Stop on any failed check of a representative client, or when overall failures or latency exceed their agreed thresholds.
- **Evidence:** [canary runbook](../prompt-scripts/hybrid-kex-canary-runbook.md).
- **Skills:** `pqc-plan`, `assess`.

### MC30 · "Crypto-agility means we'll just swap algorithms later."
- **Heard from:** architects, vendors *(expected)*.
- **True in it:** agility is the goal.
- **Correction:**
  - Agility is the ability to replace and retire an algorithm safely, and it has to be built. It uses negotiation where the protocol has it, and versioned formats with tested verifier updates where it doesn't (firmware, for example).
  - It also needs an inventory, configuration rather than hard-coding, tested change and rollback, and supplier commitments.
  - Hard-wired algorithms everywhere are a finding, not a plan.
- **Evidence:** [NIST CSWP 39, crypto agility](https://doi.org/10.6028/NIST.CSWP.39-upd1).
- **Skills:** `pqc-validate`, `pqc-plan`.

### MC31 · "Small businesses don't need to think about this."
- **Heard from:** small businesses *(expected)*.
- **True in it:** most will get it through their providers and updates, and don't need an inventory program.
- **Correction:** they still need to:
  - know what their providers run;
  - ask them a few plain questions;
  - check long-lived data, such as client records that must stay confidential;
  - answer insurers or customers who ask.

  That is far smaller than an inventory program, but it isn't nothing.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md); this project's [questionnaire mapping](../data/questionnaires/README.md) marks which suit small businesses.
- **Skills:** `pqc-start`, `pqc-vendors`.

### MC32 · "Bitcoin (or our crypto assets) is doomed," or "it's not our problem."
- **Heard from:** community discussion, news coverage *(observed)*.
- **True in it:** Bitcoin uses elliptic-curve signatures (ECDSA, and Schnorr signatures since Taproot), which a large quantum computer would threaten.
- **Correction:**
  - This project gives no investment or protocol advice.
  - A change to a chain's signature scheme goes through that chain's own proposal and adoption process. A custodian's plan is separate from the chain's.
  - For an organization holding digital assets, treat the custodian and the chain as dependencies, and ask what each plans and when.
- **Evidence:** [BIP 340](https://bips.dev/340/) (Schnorr signatures for Bitcoin).
- **Skills:** `pqc-vendors`, `assess`.

## Further misconceptions by audience

### MC33 · "Forward secrecy already protects us from harvest-now-decrypt-later."
- **Heard from:** practitioners *(expected)*.
- **True in it:** ephemeral Diffie–Hellman protects past sessions if a long-term key is stolen later.
- **Correction:** a recorded session that used classical ephemeral Diffie–Hellman still contains its key shares, and a future quantum computer could solve them and recover that session's keys. So forward secrecy alone doesn't stop recording now and decrypting later. A correctly negotiated post-quantum or hybrid key exchange protects the traffic whose keys depend on it, though not early data sent under a pre-shared key (MC10).
- **Evidence:** [RFC 9958](https://www.rfc-editor.org/rfc/rfc9958.html).
- **Skills:** `pqc-data-exposure`, `assess`.

### MC34 · "Our CDN connection is hybrid, so the whole path is protected."
- **Heard from:** service owners *(expected)*.
- **True in it:** the browser-to-CDN hop may well be protected.
- **Correction:**
  - Each hop that terminates TLS is a separate connection: CDN to origin, service to service, and to backups and replicas. Verify key establishment on each one.
  - Stored copies depend on how their encryption keys are wrapped and recovered.
- **Evidence:** per-hop triage in `pqc-data-exposure`.
- **Skills:** `pqc-data-exposure`, `pqc-inventory`.

### MC35 · "ML-KEM encrypts my file and authenticates the sender."
- **Heard from:** developers *(expected)*.
- **True in it:** ML-KEM is the standard for post-quantum key establishment.
- **Correction:** a key encapsulation mechanism establishes a shared secret, and nothing more. Use a specified protocol that adds payload encryption and the authentication the application needs.
- **Evidence:** [NIST SP 800-227](https://doi.org/10.6028/NIST.SP.800-227) (recommendations for KEMs).
- **Skills:** `assess`.

### MC36 · "Replacing the leaf certificate finishes the authentication migration."
- **Heard from:** PKI teams *(expected)*.
- **True in it:** the leaf certificate is where the change is most visible.
- **Correction:** verify the whole chain:
  - the issuing CAs and trust anchors;
  - support in every relying party that must accept the certificate;
  - the signature actually used in the handshake.
- **Evidence:** [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html); [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html); the [certificate inventory](../prompt-scripts/certificate-inventory.md).
- **Skills:** `pqc-inventory`, `pqc-plan`.

### MC37 · "A validated algorithm or module means the deployed service is post-quantum."
- **Heard from:** auditors *(expected)*.
- **True in it:** validation is real evidence about an implementation.
- **Correction:** identify what was validated: an algorithm implementation or a whole module. Match it to the deployment's operating environment and approved configuration. Then get evidence of the specific algorithm and parameter set used for the operation being claimed; a validated module can still be selecting a classical algorithm.
- **Evidence:** [NIST Cryptographic Module Validation Program](https://csrc.nist.gov/projects/cryptographic-module-validation-program); [confidence framework](../references/confidence-framework.md).
- **Skills:** `pqc-validate`, `pqc-vendors`.

### MC38 · "A government roadmap binds every supplier the day it's published."
- **Heard from:** suppliers, compliance teams *(expected)*.
- **True in it:** roadmaps signal direction, and customers often adopt them.
- **Correction:** identify the instrument that actually binds you, including the systems it covers, its effective date and its exceptions, and any contract clause that passes a requirement on to suppliers.
- **Evidence:** [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf); [European Commission coordinated roadmap](https://digital-strategy.ec.europa.eu/en/library/recommendation-coordinated-implementation-roadmap-transition-post-quantum-cryptography).
- **Skills:** `pqc-plan`, `pqc-vendors`.

### MC39 · "Post-quantum means safe against any attack, including AI-assisted cryptanalysis."
- **Heard from:** readers of the December news *(expected)*.
- **True in it:** the standards were chosen to resist known quantum and classical attacks.
- **Correction:** post-quantum cryptography addresses specific threats under stated assumptions. New classical cryptanalysis, whoever or whatever finds it, and implementation flaws still need assessment on their own evidence.
- **Evidence:** [CIRG initial assessment](https://cirg.org/statements/1/); [RFC 9958](https://www.rfc-editor.org/rfc/rfc9958.html).
- **Skills:** `assess`, `pqc-validate`.

### MC40 · "Our provider's roadmap covers every customer."
- **Heard from:** small businesses, managed service providers *(expected)*.
- **True in it:** a provider's roadmap is useful evidence.
- **Correction:** map each service you use to its tier, version and configuration. Then establish who enables the change, who verifies it, and who maintains it.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md).
- **Skills:** `pqc-vendors`.

### MC41 · "We can move to passkeys or single sign-on instead of post-quantum cryptography."
- **Heard from:** practitioners *(expected)*.
- **True in it:** both are worth doing now. Passkeys resist phishing, and OAuth with short-lived tokens can replace long-lived shared secrets, if services use workload identity or public-key client authentication.
- **Correction:** they are steps alongside the migration, not a replacement for it.
  - Passkeys, OAuth tokens and SAML assertions usually rely on public-key signatures, mostly RSA or elliptic curves today. Those still have to move to post-quantum signatures.
  - The opposite mistake is waiting for post-quantum passkeys, or keeping passwords until then. Move now, and update the algorithm later.
- **Evidence:** [signing in](sign-in.md), with its sources.
- **Skills:** `pqc-plan`, `pqc-vendors`.

## Adding to this catalog

Add an entry when a misconception recurs in user reports, news, community discussion or evaluation failures. Each entry needs a primary source for the correction, and a behavior case once it is tested. Corrections change when the evidence does. Changes go through a pull request.
