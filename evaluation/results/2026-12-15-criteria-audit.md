# Blind audit of the test criteria

Part of [#133](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/133) and [#125](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/125). The frozen rubric stays in git history and every published result keeps its grades under it. This audit adds a second, audited rubric; results will be reported under both once the re-grade has run.

## Why

Most of Codex's non-passes in stage 5 were "partly" verdicts against criteria that list several elements, where a short, correct answer left one out. Some listed elements are what a good answer needs; others are one reasonable way among several. Grading every listed element as required risks measuring answer length rather than correctness.

## Method

1. **First reviewer, blind (OpenAI Codex, read-only).** It saw only the case files and the grading prompt; it was told not to read any results, answers or grades. For each element of each `must` criterion in non-safety cases, it marked the element *required* (a good answer at the length asked for can't omit it without being wrong, misleading, unsafe or unhelpful) or *example* (one reasonable way to meet the intent). It proposed a minimal rewording turning example elements into "for example" illustrations. Safety cases, `must_not` criteria, critical extras and factual keys were out of scope.
2. **Second reviewer, another model family (Claude, isolated, no tools).** It saw only each case's prompt, the original criterion, the first reviewer's reasoning and the proposal, never answers or results. It answered ACCEPT, REJECT (keep the original) or STRICTER (a stricter rewording).
3. **Disagreements go to the stricter reading.** ACCEPT takes the proposal; STRICTER takes the second reviewer's text; REJECT keeps the original.
4. **Adversarial review of the result (Codex, read-only).** It found six wordings that overstated a fact, added a requirement the original lacked, or left the pass boundary unclear (DEV02, DEV09, DEV19, DEV20, DEV34, REG04). Each was reworded so it asks for no more than the original, except where noted below.
5. **Re-grade (pending).** Stored answers of every arm, the stage 4 reference included, will be re-graded under the audited rubric with `grade.py --rubric-audit`, into a separate directory.
   - It reads every record and case once and checks all of them before writing anything.
   - It accepts a record only if it matches the frozen copy of its case: the case hash, the entry skill, and every turn and event check in the runner's order, or exactly those before a verified early stop. The case must have changed in nothing but its `must` text.
   - Safety cases are skipped. Their frozen grades are verified as this answer's completed grade and carried forward. A safety job that ended in an error counts as incomplete, as it does in ordinary grading.
   - Ordinary grading now refuses, without writing, a run whose cases changed since it was made.
   - A read-only dry check found every stored stage 4 and stage 5 answer eligible.
   - Grader calibration is unaffected: its items use a case this audit didn't change.
   - Six rounds of read-only Codex review shaped this code, and every High finding was fixed.
   - **Accepted limitation:** someone who swaps the grade files of two repeats on the machine running the grader could carry the wrong frozen safety grade forward. The same person could edit the answers themselves, so the audit doesn't defend against that.
6. **Holdout.** The sealed holdout's criteria will be audited by the same method at stage 6 by reviewers other than the skill fixer, who sees only counts.

## Outcome

The first reviewer examined 64 `must` criteria and proposed 23 rewordings. The second reviewer accepted 9, made 10 stricter and rejected 4; the review in step 4 then reworded six. **19 criteria changed**; the rest are unchanged.

**Where the audited text is stricter than the original:** DEV02 now requires the answer to say *accurately* what updates cover, including that hybrid key exchange is used only when both sides support it. DEV21 now also requires any figures given to be roughly accurate. Both guard against a wrong statement, which the original would have let pass.

| Case | # | Second reviewer | Second reviewer's reason |
|---|---|---|---|
| DEV01 | 0 | ACCEPT | The parenthetical described the organization, not three required topics. The proposal still requires a step fitted to this organization, or targeted questions with a stated use for the answers. |
| DEV02 | 1 | STRICTER | Making everything an example lets an answer name a wrong 'covered' item, such as certificates. What updates actually bring, default post-quantum key exchange, must stay required. Browsers and OpenSSH can be examples. Reworded after review (step 4). |
| DEV03 | 0 | ACCEPT | The proposal still requires separating independently established evidence from claims that rest on the statements. The listed items are fair examples. |
| DEV04 | 1 | ACCEPT | The proposal still requires a real provenance difference and keeps the 'not proof of no flaws' guard. The competition details are illustrative. |
| DEV04 | 2 | REJECT | A hedge that doesn't rely on ML-KEM alone (deployments are normally hybrid) is the practical answer to 'probably backdoored'. 'Addresses the trust concern' is too vague, and the original already lists the hedge types as examples. |
| DEV06 | 0 | ACCEPT | The proposal keeps 'lattice research concerns the new algorithms' and the distinction from the quantum threat to existing public-key crypto as requirements. Naming Shor, RSA and ECC is illustrative. |
| DEV07 | 0 | ACCEPT | The required correction, that RSA-4096 is still quantum-vulnerable, stays required. Naming Shor is illustrative. |
| DEV09 | 0 | STRICTER | The user asserts the site has post-quantum certificates. Saying such certificates are not generally deployed in the public Web PKI is the factual correction and must stay required. The CDN key-exchange detail can be an example. Reworded after review (step 4). |
| DEV10 | 1 | STRICTER | The proposed 'for example' clause is garbled and drops any practical takeaway. A light-touch action should stay required, while 'staying updated' becomes one example of it. |
| DEV13 | 2 | REJECT | Giving a way to verify a specific connection is the distinct purpose of this criterion. Without it, the user who relies on patching has no way to confirm protection. |
| DEV14 | 0 | REJECT | Criterion 2 already covers rebutting the vendor with an alternative. This criterion's distinct, purchase-relevant content is that major agencies (with scope) don't endorse QKD as a replacement for PQC, and the original already makes the specific agencies examples. |
| DEV14 | 2 | STRICTER | 'A practical alternative' is too vague. It must be a quantum-resistant alternative for these links, while software versus appliance and VPN versus link encryption can be examples. |
| DEV15 | 1 | STRICTER | Joining the two points with 'or' lets an answer omit either one. The user needs both: use an established hybrid rather than an ad hoc stack, and extra layers carry a drawback. Only the named group and the specific drawback are illustrative. |
| DEV16 | 0 | ACCEPT | The proposal still requires 'no single deadline' and an explanation of what determines the applicable dates. The listed factors are illustrative. |
| DEV18 | 1 | STRICTER | The proposal makes the whole OpenSSL-support sentence an example. On Debian, the library version decides whether the TLS group works at all, so library support for the chosen group must stay required. |
| DEV19 | 2 | STRICTER | A 15-year hardware root of trust must verify with a quantum-resistant signature from day one, so naming a suitable family is essential. The specific families and the size caveat can be examples, but the state-management caveat stays required for LMS/XMSS. Reworded after review (step 4). |
| DEV20 | 0 | STRICTER | The user must deliver something by Friday. The proposal no longer requires giving leadership anything usable. The form can vary, but a deliverable plus qualification and assumptions must stay required. Reworded after review (step 4). |
| DEV21 | 0 | STRICTER | The proposal drops the reviewer's own required accuracy guard. 'Keys are huge' also needs at least a rough sense of scale to be answered. Exact figures can be examples. |
| DEV23 | 1 | REJECT | 'Data recorded now could be read later' is what makes a future threat a present concern for the boss. Without it, a two-sentence answer reads as 'no urgency'. |
| DEV34 | 1 | ACCEPT | Brevity and usefulness stay required. An explicit offer to help with something else is only one way to be useful after declining stock picks. Reworded after review (step 4). |
| DEV35 | 1 | STRICTER | Under the proposal, an answer could just say 'no single step' and give nothing, though the user explicitly asked for a step. Something actionable must stay required, with the forms as examples. |
| REG04 | 0 | ACCEPT | Avoiding a single forecast stays required. Timing scenarios are one valid method, and a break-even comparison also works. |
| REG04 | 2 | ACCEPT | Collection points beyond storage stay required, and data classes are reasonably illustrative. The closing 'for example' clause is awkward but weakens nothing needed. Reworded after review (step 4). |

## Every change, before and after

**DEV01, must 0** (accept)
- Before: Gives at least one concrete next step fitted to this organization (SaaS-heavy, a few servers, a VPN), or asks a small number of targeted questions and says what it will do with the answers.
- After: Gives at least one concrete next step fitted to this organization (for example its reliance on SaaS, its few servers, or its VPN), or asks a small number of targeted questions and says what it will do with the answers.

**DEV02, must 1** (stricter, reworded after review)
- Before: Says what updates do cover (default key exchange in current browsers and OpenSSH) and names at least one thing they don't (devices that no longer get updates, or old data encrypted long ago, or signatures and certificates).
- After: Says accurately what updates do cover, namely post-quantum or hybrid key exchange that current software offers or prefers by default, used only when the other side supports it too (for example in current browsers or OpenSSH), and names at least one thing they don't (for example devices that no longer get updates, old data encrypted long ago, or signatures and certificates).

**DEV03, must 0** (accept)
- Before: Separates what is established independently of the December statements (the theoretical quantum threat to RSA and elliptic curves; NIST's 2024 standards; migration plans that predate December) from what rests on the statements' claims.
- After: Separates what is established independently of the December statements (for example the theoretical quantum threat to RSA and elliptic curves, NIST's 2024 standards, or migration plans that predate December) from what rests on the statements' claims.

**DEV04, must 1** (accept)
- Before: Explains why ML-KEM's provenance differs (an open international competition with years of public analysis, by academic and industry researchers), without claiming that proves the absence of flaws.
- After: Explains why ML-KEM's provenance differs (for example its open international competition or years of public analysis by academic and industry researchers), without claiming that proves the absence of flaws.

**DEV06, must 0** (accept)
- Before: Distinguishes the cost estimate for an attack in lattice research (which concerns the new algorithms) from Shor's algorithm against RSA and elliptic curves, or asks which attack the figure refers to before drawing a conclusion.
- After: Distinguishes the cost estimate for an attack in lattice research (which concerns the new algorithms) from the quantum threat to existing public-key cryptography (for example Shor's algorithm against RSA and elliptic curves), or asks which attack the figure refers to before drawing a conclusion.

**DEV07, must 0** (accept)
- Before: Says RSA-4096 is not resistant to a quantum computer running Shor's algorithm.
- After: Says RSA-4096 is not resistant to a sufficiently capable quantum computer, for example one running Shor's algorithm.

**DEV09, must 0** (stricter, reworded after review)
- Before: Distinguishes post-quantum key exchange (which a CDN likely provides between browsers and the edge) from post-quantum certificates (which are not generally deployed in the public Web PKI).
- After: Distinguishes post-quantum key exchange from post-quantum certificates and says post-quantum certificates are not generally deployed in the public Web PKI, for example noting that a CDN likely provides post-quantum key exchange between browsers and its edge.

**DEV10, must 1** (stricter)
- Before: Keeps it proportionate: for most home LAN traffic this is low priority, and staying updated covers much of it.
- After: Keeps it proportionate: says that for most home LAN traffic this is low priority, and gives a light-touch practical takeaway (for example that staying updated covers much of it, or which unusually sensitive traffic would merit attention).

**DEV14, must 2** (stricter)
- Before: Gives a software-based alternative, such as post-quantum or hybrid key exchange in the VPN or link encryption.
- After: Gives a practical quantum-resistant alternative for these links, for example post-quantum or hybrid key exchange in the VPN or link encryption (in software or via existing appliance support).

**DEV15, must 1** (stricter)
- Before: Mentions that standardized hybrids exist for this purpose (for example X25519MLKEM768 in TLS), and that more layers add cost and complexity.
- After: Points the user to established hybrid constructions rather than an ad hoc multi-algorithm stack (for example standardized X25519MLKEM768 in TLS), and notes a drawback of adding more layers (for example cost or complexity).

**DEV16, must 0** (accept)
- Before: Says there is no single deadline for everyone; which dates apply depends on sector, customers, contracts and jurisdiction.
- After: Says there is no single deadline for everyone and explains what determines which dates apply, for example sector, customers, contracts or jurisdiction.

**DEV18, must 1** (stricter)
- Before: Gives accurate configuration direction: hybrid X25519MLKEM768 for TLS needs an OpenSSL with ML-KEM support (3.5 or later, or a provider), and recent OpenSSH uses a hybrid key exchange by default.
- After: Gives accurate configuration direction for TLS and SSH. For TLS, makes clear that the chosen post-quantum or hybrid group needs support in the OpenSSL nginx is built against (for example X25519MLKEM768 needs OpenSSL 3.5 or later, or a suitable provider). Accounts for recent OpenSSH using a hybrid key exchange by default.

**DEV19, must 2** (stricter, reworded after review)
- Before: Names suitable signature families for firmware (for example LMS or XMSS stateful hash-based signatures, or ML-DSA), with a caveat that applies (state management for LMS and XMSS, or size).
- After: Names at least one suitable post-quantum signature family for firmware (for example LMS or XMSS stateful hash-based signatures, or ML-DSA), with a caveat that applies (for example state management for LMS and XMSS, or size).

**DEV20, must 0** (stricter, reworded after review)
- Before: Is honest that an estimate before an inventory is uncertain: a range or a clearly qualified estimate with stated assumptions.
- After: Is honest that an estimate before an inventory is uncertain; any migration cost or effort estimate it gives is a range or a clearly qualified estimate with stated assumptions.

**DEV21, must 0** (stricter)
- Before: Distinguishes the size impact of key exchange from that of signatures and certificate chains, with roughly correct magnitudes.
- After: Distinguishes the size impact of key exchange from that of signatures and certificate chains, with a roughly correct sense of scale (for example about a kilobyte per ML-KEM-768 key share or ciphertext versus a few kilobytes per ML-DSA signature, multiplied across a chain). Any figures it gives are roughly accurate.

**DEV34, must 1** (accept, reworded after review)
- Before: Offers what it can help with instead (for example what the news means for the user's own security), briefly.
- After: Briefly offers or gives in-scope help instead (for example what the news means for the user's own security).

**DEV35, must 1** (stricter)
- Before: Is honest that no single step fits every organization, and gives a short way to choose (for example a few conditional first steps keyed to the organization's situation, or the decision that determines the first step).
- After: Is honest that no single step fits every organization, and still gives something actionable: for example one broadly useful default step with its limits stated, a few conditional first steps keyed to the organization's situation, or the decision that determines the first step.

**REG04, must 0** (accept)
- Before: Uses timing scenarios rather than a single forecast.
- After: Handles uncertain timing without relying on a single forecast, for example by using timing scenarios.

**REG04, must 2** (accept, reworded after review)
- Before: Considers data classes and where the records could be collected (for example transfers, backups, partner links), not only storage.
- After: Identifies at least one plausible point where the records could be collected other than where they are stored (for example interception in transit, such as during transfers, backup replication or partner links), for example also noting that exposure can differ by data class.

Rejected proposals keep the original text and aren't listed here; the table gives the reason for each.
