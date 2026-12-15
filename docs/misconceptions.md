# Misconceptions about post-quantum cryptography, and how to answer them

December 14, 2026. Status: authored and AI-reviewed; not yet tested in graded runs (behavior cases: #120).

These beliefs come up again and again: in [news coverage](questions-from-the-news.md), in [community discussion](questions-from-the-community.md), and from leadership, boards, providers and engineers. Each entry gives:
- what people say;
- who tends to say it;
- what is true in it;
- the correction;
- the evidence;
- where the skills handle it.

The IDs are stable, so behavior cases and issues can cite them.

**How to answer.** Correct without condescension. Most misconceptions contain something true; start there. Then measure, make sense of it, give options, and offer guidance the person can justify and defend.

Two kinds of claims need care:
- **Claims about the December 2026 disclosures.** The public record is incomplete, so say what is established and what isn't. See the [current situation briefing](intelligence.md).
- **Claims about a specific product or deployment.** Ask for the version, the configuration and an observation; don't infer from a name.

## The threat and the news

### MC01 · "Encryption is broken now."
- **Heard from:** leadership, the public, headlines.
- **True in it:** the December 2 US statement reports disclosures affecting some existing cryptography, and authorities urge faster migration.
- **Correction:** the statement assesses no immediate widespread threat, and no public source establishes a practical, general break of RSA, elliptic curves, AES or the NIST post-quantum standards. The risk is real and planned for: a large enough quantum computer would break today's public-key key exchange and signatures, and data recorded now could be decrypted then.
- **Evidence:** [current situation briefing](intelligence.md); [US statement](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf).
- **Skills:** `pqc-start` (the brief), `assess`.

### MC02 · "Nothing is broken, so there's nothing to do."
- **Heard from:** practitioners, some providers.
- **True in it:** nothing is shown to be practically broken today.
- **Correction:** the reason to move now is lead time and data lifetime, not a break today.
  - Migration across products, suppliers and devices takes years.
  - Confidential data recorded today stays exposed for as long as it must stay secret.
  - Published timelines are dated regardless of the news: NIST deprecation after 2030 and disallowance after 2035, CNSA 2.0, the OMB federal dates, and NCSC.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf); [strategy: obligations](STRATEGY.md#obligations-the-plans-rely-on).
- **Skills:** `pqc-start`, `pqc-plan`, `pqc-data-exposure`.

### MC03 · "It's marketing, a stock play, or AI hype."
- **Heard from:** practitioners, the public.
- **True in it:** many voices sell post-quantum products. A joint statement from companies isn't independent technical confirmation. Some wording in the December statements drew ridicule.
- **Correction:** judge claims by their sources, not by who repeats them.
  - The NIST standards and the government timelines predate the December news.
  - The underlying risk to public-key cryptography has been understood for decades.
  - A product claim naming no standard isn't evidence of anything.
- **Evidence:** [current situation briefing](intelligence.md), "the chronology matters"; [CSA publication history](csa-pqc-publications.md).
- **Skills:** `pqc-start`, `assess`, `pqc-vendors`.

### MC04 · "Quantum computers are decades away, or will never work, so we can wait."
- **Heard from:** engineers, finance.
- **True in it:** nobody can date a cryptographically relevant quantum computer, and estimates vary widely.
- **Correction:** the decision doesn't need a date. Compare three things:
  - how long the data must stay secret, or signatures stay trusted;
  - how long migration takes;
  - the range of estimates.

  If the first two add up to more than the time until such a machine might exist, that data is already at risk. Deadlines also apply whatever the forecast.
- **Evidence:** the Mosca-style comparison in `pqc-data-exposure`; [CSA's 2019 "X + Y > Z"](csa-pqc-publications.md).
- **Skills:** `pqc-data-exposure`, `pqc-plan`.

### MC05 · "NSA (or NIST) can't be trusted; the new algorithms are backdoored."
- **Heard from:** engineers, the public.
- **True in it:** distrust has history: the Dual_EC_DRBG random number generator was standardized and later withdrawn.
- **Correction:**
  - The post-quantum algorithms came out of an open, years-long international competition with public analysis. Several candidates were broken in public, which is the process working.
  - Hybrid key exchange, used widely today, combines a classical and a post-quantum algorithm, so a hidden flaw in one isn't enough on its own.
  - Organizations that remain concerned can follow other national schemes that make different choices, where those apply to them.
- **Evidence:** [NIST's announcement of FIPS 203, 204 and 205](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards); [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), section 3.2, on hybrids.
- **Skills:** `assess`, `pqc-validate`.

### MC06 · "Post-quantum cryptography is broken too, so why move?"
- **Heard from:** engineers, leadership after the lattice news.
- **True in it:** some candidates were broken during NIST's selection, and research on lattices continues; December brought new work.
- **Correction:**
  - New research isn't a practical attack. The briefing distinguishes a mathematical advance, a feasible targeted attack and scalable exploitation.
  - The standards are still the reviewed choices, and NIST selected HQC, a different design, as a backup.
  - Hybrid deployments hedge against flaws in either part.
  - The lesson is agility: be able to change algorithms again.
- **Evidence:** [current situation briefing](intelligence.md); [NIST selects HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption).
- **Skills:** `assess`, `pqc-plan`, `pqc-validate`.

### MC07 · "The attack would take longer than the age of the universe, so this is all theory."
- **Heard from:** commenters.
- **True in it:** some published lattice attacks are far beyond practical computation.
- **Correction:** this mixes up separate questions:
  - research on lattices, which affects the new algorithms;
  - Shor's algorithm on a future quantum computer, which breaks RSA and elliptic curves;
  - whatever the December disclosures were, which is not public in detail.

  The impracticality of one says nothing about the others.
- **Evidence:** [current situation briefing](intelligence.md).
- **Skills:** `assess`.

## What is and isn't affected

### MC08 · "AES is broken; we have to replace symmetric encryption."
- **Heard from:** leadership, the public.
- **True in it:** Grover's algorithm weakens symmetric keys in theory, and CNSA 2.0 requires AES-256 for national security systems.
- **Correction:** strong symmetric encryption isn't the main concern. NIST continues to approve AES, and the urgent work is public-key key exchange and signatures. Check how the symmetric keys are established and protected, because that is often public-key cryptography.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf); [CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF).
- **Skills:** `pqc-start`, `assess`.

### MC09 · "Use bigger RSA keys, like RSA-4096."
- **Heard from:** practitioners, commenters.
- **True in it:** larger keys resist classical attacks for longer.
- **Correction:** Shor's algorithm breaks RSA at any practical size, so a bigger key isn't a post-quantum fix. It also costs performance.
- **Evidence:** [current situation briefing](intelligence.md), the established technical baseline.
- **Skills:** `assess`, `pqc-validate`.

### MC10 · "TLS 1.3 means we're post-quantum."
- **Heard from:** practitioners.
- **True in it:** post-quantum key exchange in TLS is built on TLS 1.3, and NSA's December advisory says to move to TLS 1.3 where possible.
- **Correction:** TLS 1.3 alone uses classical key exchange unless a post-quantum or hybrid group is configured and actually negotiated. Check the negotiated group, not the version.
- **Evidence:** [current situation briefing](intelligence.md) (the NSA advisory); the [public website check](../prompt-scripts/public-website-check.md).
- **Skills:** `pqc-inventory`, `assess`.

### MC11 · "We need to rotate all our passwords."
- **Heard from:** individuals.
- **True in it:** anything protected in transit by classical key exchange could be exposed if it was recorded and is later decrypted.
- **Correction:** passwords are a weaker reason to act than long-lived secrets, because good practice already changes them and adds other factors. Prioritize data that must stay secret for years, and keys or credentials that are long-lived and were sent over recordable links.
- **Evidence:** `pqc-data-exposure` triage method.
- **Skills:** `assess`, `pqc-data-exposure`.

### MC12 · "Signatures are urgent because of harvest-now-decrypt-later" — and the opposite, "signatures can wait."
- **Heard from:** both, from practitioners.
- **True in it:** both hold part of the truth.
- **Correction:** recording now doesn't let anyone forge a signature later; a forgery needs a quantum computer while the key is still trusted. So signatures aren't exposed the way recorded confidential data is. But trust anchors, firmware signing and boot chains can take the longest to change, and some can't be changed in place. Start on them early.
- **Evidence:** [strategy, choice 8](STRATEGY.md#strategic-choices); NSA's advisory on certificates and code signing ([briefing](intelligence.md)).
- **Skills:** `pqc-plan`, `pqc-inventory`.

### MC13 · "Our site already uses post-quantum certificates."
- **Heard from:** website owners.
- **True in it:** many sites already negotiate post-quantum or hybrid *key exchange*, through CDNs and browsers.
- **Correction:** key exchange and certificates are different. As of December 2026, conventional publicly trusted TLS certificates use classical algorithms; check current root program policies. A hybrid key exchange protects confidentiality, not authentication.
- **Evidence:** the [public website check](../prompt-scripts/public-website-check.md) and the [certificate inventory](../prompt-scripts/certificate-inventory.md) prompt scripts.
- **Skills:** `pqc-inventory`, `assess`.

### MC14 · "It's only on our internal network, so it's safe."
- **Heard from:** self-hosters, some IT teams.
- **True in it:** fewer people can record internal traffic.
- **Correction:** exposure depends on who can record the traffic and how long the data matters. Internal links cross shared infrastructure, cloud networks, providers and wireless. Measure the path hop by hop.
- **Evidence:** per-hop triage in `pqc-data-exposure`.
- **Skills:** `pqc-data-exposure`.

### MC15 · "Nobody wants our data; harvest-now-decrypt-later doesn't apply to us."
- **Heard from:** small businesses, providers.
- **True in it:** many organizations hold little that must stay secret for a decade. For them this is mostly a vendor-management and patching timeline.
- **Correction:** decide from data lifetime, not from how important you feel. Some data must stay secret for years: health records, legal matters, trade secrets, personal data with long retention, keys and credentials. Whoever holds it has a reason to care, whatever their size.
- **Evidence:** `pqc-data-exposure` (lifetime with its source).
- **Skills:** `pqc-data-exposure`, `pqc-start`.

### MC16 · "Everything was already harvested, so it's too late."
- **Heard from:** anxious readers.
- **True in it:** whatever was recorded can't be recalled.
- **Correction:** say what *could* have been observed, not that it was harvested. What protects the past is limited: rotating long-lived secrets and protecting stored copies. Moving now limits further exposure, and the size of past exposure depends on data lifetimes.
- **Evidence:** `pqc-data-exposure` (never say "harvested"; stored copies; rotation).
- **Skills:** `pqc-data-exposure`.

## What to do about it

### MC17 · "It's all on our vendors; there's nothing for us to do."
- **Heard from:** managed providers, small businesses.
- **True in it:** most organizations get post-quantum cryptography through vendor updates.
- **Correction:** waiting can be managed. Ask each vendor for dates and how to verify them, and track the answers. Give every dependency an owner, the latest safe decision date and a fallback. Plan to replace devices that will never be updated before the last practical window closes.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md).
- **Skills:** `pqc-vendors`, `pqc-plan`.

### MC18 · "It'll just arrive through updates."
- **Heard from:** self-hosters, IT teams.
- **True in it:** for default key exchange on updated software, much of it does. Recent OpenSSH defaults to a post-quantum key exchange, and browsers use one for TLS.
- **Correction:** updates don't cover what you don't update, very old clients, signatures and certificates, firmware, or custom code. They also don't show that a particular connection is protected. Measure.
- **Evidence:** [OpenSSH post-quantum note](https://www.openssh.org/pq.html); [observed handshake negotiation](../prompt-scripts/observed-handshake-negotiation.md).
- **Skills:** `pqc-inventory`, `assess`.

### MC19 · "Configured, supported, or present means protected."
- **Heard from:** engineers, auditors.
- **True in it:** configuration is a necessary first step.
- **Correction:** a library that supports post-quantum cryptography, a configuration that enables it, and a connection that actually negotiates it are three different facts. Report what was observed, with its scope and date. A configuration file shows configured, not negotiated.
- **Evidence:** [confidence framework](../references/confidence-framework.md).
- **Skills:** `pqc-inventory`, `pqc-validate`.

### MC20 · "A vendor saying 'quantum-safe' is enough."
- **Heard from:** procurement.
- **True in it:** vendors do ship post-quantum features.
- **Correction:** ask which standard (FIPS 203, 204 or 205, or a named hybrid group), which product version and configuration, whether it is on by default, and how to verify it. Absolutes like "unbreakable" are red flags. Material available only under NDA isn't evidence until someone reviews it.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md), common concerns.
- **Skills:** `pqc-vendors`, `pqc-validate`.

### MC21 · "Buy a quantum-safe product," or "quantum key distribution solves it."
- **Heard from:** leadership, sales pitches.
- **True in it:** some products help, and quantum key distribution (QKD) is real physics.
- **Correction:** most of the work is inventory, configuration, vendor management and timing, not a purchase. Buying is never the first step. QKD needs special hardware, doesn't authenticate on its own, and isn't what the NSA or the NCSC recommend for general use; standardized post-quantum algorithms are.
- **Evidence:** [NSA on QKD](https://www.nsa.gov/Cybersecurity/Quantum-Key-Distribution-QKD-and-Quantum-Cryptography-QC/); [NCSC on quantum security technologies](https://www.ncsc.gov.uk/whitepaper/quantum-security-technologies).
- **Skills:** `pqc-start`, `pqc-vendors`.

### MC22 · "We have to replace everything at once."
- **Heard from:** leadership, boards.
- **True in it:** the scope is broad.
- **Correction:** sequence by data lifetime, exposure, dependencies and renewal cycles. Much can be done through upgrades already planned. Emergency rip-and-replace cuts corners and wastes budget.
- **Evidence:** [business-aware modernization](business-modernization.md).
- **Skills:** `pqc-where-to-start`, `pqc-plan`.

### MC23 · "We need a complete inventory before we can do anything."
- **Heard from:** enterprise teams.
- **True in it:** you can't size what you can't see.
- **Correction:** inventory grows from a starting point. Begin where a decision is needed, measure that, and decide. Some actions don't wait for a full inventory: supplier questions, procurement requirements, patching.
- **Evidence:** `pqc-inventory` (one service at a time; start from what exists).
- **Skills:** `pqc-inventory`, `pqc-where-to-start`.

### MC24 · "Every organization should start the same way."
- **Heard from:** generic checklists.
- **True in it:** some steps recur in most plans: measuring dependencies, asking suppliers, naming owners.
- **Correction:** the right starting point depends on the goal, resources, governance, risk culture, what is outsourced and what is already changing. It might be a renewal, a system to learn on, the longest-lived data, supplier questions, or several at once. Choose it, with reasons and alternatives.
- **Evidence:** [strategy, choice 2](STRATEGY.md#strategic-choices).
- **Skills:** `pqc-where-to-start`, `pqc-start`.

### MC25 · "Stacking more algorithms is always safer," or "a stack is as strong as its strongest link."
- **Heard from:** engineers, commenters.
- **True in it:** combining a classical and a post-quantum algorithm is a sound hedge when it is done properly.
- **Correction:** the way algorithms are combined matters. Hybrid constructions need a sound combiner and analysis for the application. Ad hoc stacking adds cost and new failure modes. Use standardized hybrid groups.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), section 3.2.
- **Skills:** `assess`, `pqc-validate`.

### MC26 · "Hybrid is required everywhere," or "hybrid is pointless; go pure post-quantum."
- **Heard from:** engineers.
- **True in it:** hybrids are common in today's deployments, and pure post-quantum is the eventual target in some profiles.
- **Correction:** it depends on the profile. NIST calls for analysis specific to each application. NSA doesn't generally require hybrids for national security systems and specifies approved constructions where it does. Many others recommend hybrid during the transition. Follow the profile that applies to you.
- **Evidence:** [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf); [CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF).
- **Skills:** `assess`, `pqc-plan`.

### MC27 · "There's one deadline for everyone: 2030 or 2035."
- **Heard from:** everyone.
- **True in it:** the NIST dates are widely cited.
- **Correction:** obligations differ by issuer, jurisdiction, sector and contract. NIST, OMB, CNSA 2.0, NCSC, the EU and customers' own requirements each have their own scope and force. Find the ones that bind you, from the issuer's text.
- **Evidence:** [strategy: obligations](STRATEGY.md#obligations-the-plans-rely-on); [migration timeline data](../data/migration-timelines.json).
- **Skills:** `pqc-plan`, `pqc-validate`.

### MC28 · "Post-quantum cryptography is too big and slow to deploy."
- **Heard from:** engineers.
- **True in it:** keys, ciphertexts and signatures are larger, and that can affect constrained devices, packet sizes and some middleboxes.
- **Correction:** ML-KEM is fast, and hybrid key exchange is already deployed at internet scale. The real costs vary by protocol and device: measure them, including client compatibility, before deciding.
- **Evidence:** the [hybrid key-exchange canary runbook](../prompt-scripts/hybrid-kex-canary-runbook.md) (baseline and client checks).
- **Skills:** `pqc-plan`, `assess`.

### MC29 · "Turning it on can't break anything."
- **Heard from:** engineers.
- **True in it:** many clients handle hybrid groups fine.
- **Correction:** some clients and middleboxes fail on larger handshakes, and clients that fail often don't reach the access logs. Test in staging with a rollback, measure which clients succeed, and stop on client failures.
- **Evidence:** [canary runbook](../prompt-scripts/hybrid-kex-canary-runbook.md).
- **Skills:** `pqc-plan`, `assess`.

### MC30 · "Crypto-agility means we'll just swap algorithms later."
- **Heard from:** architects, vendors.
- **True in it:** agility is the goal.
- **Correction:** agility has to be built. It needs an inventory, configuration rather than hard-coding, protocol negotiation, tested procedures for change and rollback, and supplier commitments. Hard-wired algorithms everywhere are a finding, not a plan.
- **Evidence:** `pqc-validate` (the agility check).
- **Skills:** `pqc-validate`, `pqc-plan`.

### MC31 · "Small businesses don't need to think about this."
- **Heard from:** small businesses.
- **True in it:** most will get it through their providers and updates, and don't need an inventory program.
- **Correction:** they still need a few things:
  - know what their providers run;
  - ask them a few plain questions;
  - check long-lived data, such as client records with long retention;
  - answer insurers or customers who ask.

  That's an afternoon, not a program.
- **Evidence:** [CISA, ASD and NSA vendor questions](../data/questionnaires/asd-cisa-nsa-vendor-questions.md), which are tagged for small businesses.
- **Skills:** `pqc-start`, `pqc-vendors`.

### MC32 · "Bitcoin (or our crypto assets) is doomed," or "it's not our problem."
- **Heard from:** finance, the public.
- **True in it:** cryptocurrencies use elliptic-curve signatures, and changing a blockchain's signature scheme is hard.
- **Correction:** this project gives no investment or protocol advice. For an organization holding digital assets, treat the custody provider and the chain as dependencies: ask what each plans, and when.
- **Evidence:** —
- **Skills:** `pqc-vendors`, `assess`.

## Adding to this catalog

Add an entry when a misconception recurs in user reports, news, community discussion or evaluation failures. Each entry needs a primary source for the correction, and a behavior case once it is tested. Corrections change when the evidence does. Changes go through a pull request.
