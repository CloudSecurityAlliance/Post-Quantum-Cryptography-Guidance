# Protecting key distribution, and where QKD fits

**December 4, 2026 · status: direction agreed by the project owner; a second AI reviewed the advice and this record; not reviewed by a cryptographer**

How this project decided what to say about quantum key distribution (QKD), what the advice rests on, and what would change it. The advice itself is in the [research watchlist](../research-watchlist.md#protecting-key-distribution-for-the-long-term).

**In short:** deploy standardized post-quantum cryptography (PQC) first. Consider QKD only as an added layer on fixed, high-value links that carry long-lived secrets. It never replaces PQC.

**When this was written.** The research, the advice and this record were all done on December 4, 2026, by the same AI assistant working with the project owner. The direction in D01 was agreed before the advice was written. Most of the alternatives, the standing of each statement and the reconsideration triggers were written down afterwards, in this record.

## The question

Two questions started this: is anyone selling QKD systems, and could QKD supply the keys so that only symmetric cryptography such as AES is needed? That led to a longer question: how to protect key distribution itself over decades.

CSA sources have recommended different things. A May 2015 paper recommended PQC and QKD together. A 2017 paper recommended QKD for high-value links and those needing long-term privacy. The 2021 plan reserved it for specialized uses. The [2024 Cloud Controls Matrix paper](https://cloudsecurityalliance.org/artifacts/quantum-safe-security-governance-with-the-cloud-controls-matrix) says some see QKD as useful and others as impractical, and that it isn't part of any PQC solution. See [CSA guidance that still holds](../csa-guidance-still-current.md).

## Knowledge: what we know, and how well

"Source says" means we read the statement in the source. It doesn't mean we tested it.

| ID | Statement | Evidence | Standing |
|---|---|---|---|
| K01 | AES-256 isn't the weak point. The exposed part is how the two ends get the key. | [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) §2.1.2 (today's key establishment is vulnerable), §4.1.3 (symmetric standards are much less affected) | Well supported |
| K02 | QKD keys don't depend on a mathematical problem, so a later mathematical break doesn't expose them, if authentication held during the exchange. | Security model of QKD; [UK government study](https://www.gov.uk/government/publications/quantum-key-distribution-research-report/quantum-key-distribution-research-report) §6.2 | Well supported for ideal devices. Not a claim about products |
| K03 | Real QKD devices have been broken through their hardware. | [French, German, Dutch and Swedish agencies](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Crypto/Quantum_Positionspapier.html), p. 3 | Source says |
| K04 | Commercial fiber systems typically reach about 100 km. A route longer than the system's single-link reach needs relay sites that must be trusted. Quantum repeaters aren't practical yet. | Reach: four-agency paper, p. 4, which also says demonstrations have reached a few hundred km. Relays and repeaters: same page, and UK study §5.1 | Reach: one source. Relays and repeaters: two sources agree |
| K05 | Using AES with QKD keys means the data is still protected by AES, not by physics. | Four-agency paper, pp. 2–3 | Well supported |
| K06 | QKD needs separate authentication, from PQC signatures or pre-shared keys. | Four-agency paper, p. 4 | Well supported |
| K07 | Interfering with the quantum link can stop keys arriving. | Four-agency paper, p. 3 | Source says. It adds that this hasn't been studied thoroughly |
| K08 | Every QKD use the UK study identified was research, a testbed or a pilot. | UK study §1.2 and §6 | **Limited.** This isn't a finding about all use worldwide. It rests on 38 interviews, 74% of them in the UK. Nine international users were approached and one agreed to talk |
| K09 | QKD has worked with real equipment: AES-256-GCM VPN traffic totalling 99.62 Gbps over 46 km of installed fiber for 45 days. | [JPMorgan Chase and partners, 2024](https://arxiv.org/abs/2405.04415) (abstract) | Authors' own result, in an air-gapped demonstration. The rate is encrypted traffic, not keys |
| K10 | One demonstration ran QKD on the same 80 km fiber as heavy ordinary traffic. | UK study, Appendix A, citing KDDI and Toshiba, March 2025 | Reported second-hand; we didn't read the original. It doesn't show performance or price on any other fiber |
| K11 | Combining two key sources is meant to survive the failure of one, but that isn't automatic. | IR 8547 §3.2.1 calls it the "desired property" and asks for case-by-case analysis | Well supported |
| K12 | Pre-shared keys can protect IKEv2 traffic keys if the public-key exchange is later broken. | [RFC 8784](https://www.rfc-editor.org/rfc/rfc8784) §5.2.2 and §6 | Source says, for a key with enough entropy. The first control channel stays exposed. The RFC allows optional keys and discourages group keys. Requiring a separate, mandatory key for each pair of peers is our recommendation |

**Evidence that points the other way.** QKD fails differently from mathematical schemes, so each can cover the other's failure (UK study §6.2). That is the best argument for it, and it is why the advice isn't simply "don't use QKD". Some interviewees with security backgrounds answered that the benefit over well-designed PQC may be small.

**What we don't know**
- How likely it is that the mathematics behind ML-KEM weakens over the decades some data must stay secret. We found no reliable figure, and the value of any added layer depends on it.
- What a QKD link really costs over its life.
- How far China's networks are operational. The UK study describes them but doesn't assess them.

## Method: how we got here

| ID | What was done | Limits |
|---|---|---|
| M01 | Searched the web for QKD products, deployments and government positions | Search results pointed to sources. They weren't used as evidence |
| M02 | Read the cited passages in the NIST report, the UK study, the four-agency paper, the UK NCSC paper and the two IETF standards | Passages, not every page. NSA's own page refused automated access, so its view was read through a summary on quantum.gov |
| M03 | Looked for evidence on both sides, then wrote the advice | The same AI did both, which makes agreeing with itself easy |
| M04 | Wrote this record and rechecked each statement against its source | It caught one overstatement and then repeated it, as described below |
| M05 | Adversarial review by a different AI (OpenAI Codex, `gpt-6.2-astra`), which was given the source texts and told to prove the work wrong. It took four rounds to come back clean. Each finding was checked against the source before it was accepted | It is another AI, not a cryptographer, and it used the sources we chose |

**What the checks caught**

- **Writing this record** showed that the advice repeated the UK study's finding about pilots without saying how small its sample was (K08). The first review separately asked for the same limit. The first draft of this record then made the claim even broader than the study does, and a later review caught that.
- **The adversarial review of the advice** found more, and more serious, problems in the first version:
  - It said an attacker "must defeat every source" when keys are combined. That is the aim, not a guarantee (K11).
  - It said pre-shared keys protect against a break in "any public-key method". The standard promises less (K12).
  - It left out that a QKD link is easier to interrupt (K07), and didn't ask what the link should do when that happens.
  - It underplayed evidence in QKD's favor: the shared-fiber demonstration (K10).
  - It advised everyone to buy products that accept several key sources. Our sources don't support that as general advice, so D03 is now narrower.

The direction didn't change. The advice now has conditions on it that it lacked.

## Decisions

### D01. PQC first, and QKD only as an added layer

- **Chosen:** standardized PQC key establishment, then AES, for nearly everyone. Consider QKD as an added layer on fixed, high-value links that carry long-lived secrets. Never use it instead of PQC.
- **Decided by:** the AI proposed the position in short form: PQC first, QKD only as an added layer on fixed, high-value links, never as a replacement. The project owner agreed on December 4, 2026. The AI wrote the detail and the conditions.
- **Why:** PQC runs on ordinary networks and protects far more than one link. QKD adds protection against one specific failure, a later mathematical break, and only where its limits are acceptable.

| Alternative | Why not |
|---|---|
| QKD plus AES instead of PQC | It still needs authentication (K06), covers only certain links (K04), and does nothing for signatures, certificates or software updates |
| Explain what QKD adds, but advise deferring it wherever PQC or symmetric keys meet the need at lower cost. The four agencies' view is close to this (p. 4) | This is the strongest alternative, and in practice close to what we advise. We still name the case where a second layer may be worth it, so that people with such a link know what evidence to ask for |
| Recommend QKD for all long-lived secrets | QKD needs its own key-distribution path between the two endpoints, and our evidence of operational use is thin (K08) |

- **Risk we accept:** if a mathematical break comes early, users who followed this advice without an added layer have PQC alone. D02 is the answer for those who can't accept that.

### D02. For the longest-lived secrets, plan for any one method to fail

- **Chosen:** offer three independent sources of key material to add to the baseline: a method based on different mathematics, pre-shared keys, or QKD. Combine them only with standard, reviewed methods, and decide in advance what the link does if a source is missing.
- **Decided by:** the AI, answering the longer question.
- **Why:** the need is for independence from one assumption, not for QKD in particular. Pre-shared keys may be a cheaper way to get it, where delivering them is practical. We haven't compared costs.
- **Not chosen:** ranking the three. The right one depends on distance, the number of links and the ability to deliver keys safely.

### D03. Keep the option open, but only where it may be needed

- **Chosen:** record how long each link's data must stay secret. For links that may need a second key source, ask vendors whether they support the specific reviewed protocol and combination method.
- **Decided by:** the AI. Narrowed after review.
- **Rejected:** asking for this in every purchase. It was our first version. NIST leaves the choice of hybrids to each application because of cost and complexity (IR 8547 §3.2).

## Look again when

| Trigger | Affects | Where to look |
|---|---|---|
| A published attack weakens ML-KEM or structured lattices | D01, D02 | NIST, and this project's [intelligence page](../intelligence.md) |
| NIST finishes the HQC standard | D02: reassess the "different mathematics" option. The standard alone isn't enough; the protocol and the way of combining it with ML-KEM must be reviewed and supported too (K11) | NIST PQC project; protocol standards; vendors |
| QKD products get mature, independent certification. Suppliers familiar with the EU program told the UK study that it has a roadmap to secret-level assurance by 2029 (§8.1) | D01 | EU and national certification bodies |
| A weakness is found in a QKD device, or a relay site is compromised | D01, for links that use it | Vendor and national agency advisories |
| Quantum repeaters leave the laboratory, or QKD shares ordinary fiber at a reasonable price | D01: distance and cost limits change | New studies; network operators |
| The UK NCSC, NSA or the four agencies change position | D01 | Their own pages |
| None of these by December 2027 | All | Recheck K04, K08 and K10 anyway |

If a trigger fires, write a new dated record that links here. Don't rewrite this one.

**To apply this to a real link,** you need facts this record can't hold: how long the data must stay secret, the fiber route and its losses, who controls it, the certificate's exact scope, the acceptable outage, full costs, and the protocol that would combine the keys. The [advice page](../research-watchlist.md#where-qkd-fits) has a shorter checklist to start from.
