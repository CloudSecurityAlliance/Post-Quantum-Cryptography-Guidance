## C17

The colours show **how early an organization targets migration**. They don't rate how secure or compliant it is.

| Colour | Band | Target years |
|---|---|---|
| Dark green | Accelerated | through end of 2027 |
| Light green | Proactive | 2028–2029 |
| Yellow | Conventional | 2030–2031 |
| Red | Extended | 2032–2035 |
| Darker red | Extended | beyond 2035 |

The last two are one category, Extended, in two shades.

A red target isn't a bad security rating. A date in 2032–2035 may be perfectly reasonable for some systems, and a date beyond 2035 is a reason to ask what the constraints are, not evidence of negligence. Equally, green doesn't mean protected: a target is a plan, not achieved protection, and an early company-wide target isn't a guarantee for any particular service.

To judge an organization's actual position, look at what it has deployed for the services you depend on, not the colour of its target year.

## C18

Compare them on the **incremental** cost, and on what each option does to your future options. The headline prices alone can mislead.

**Baseline:** you're spending about $100k regardless. The real question is what the extra $5k for option B buys, and what A and C might cost you later.

| | A ($100k, no PQC path) | B ($105k, documented PQC support) | C ($100k, "on the roadmap") |
|---|---|---|---|
| Incremental now | $0 | +$5k | $0 |
| PQC evidence | None | Documented; verify the exact protocols and functions | Promise only |
| Conditional future cost | If you need PQC before the end of the equipment's life: premature replacement, re-integration and downtime | Low, if the documentation holds up in testing | Unknown: depends on the vendor delivering, at what price, and when |

Points to weigh:
- **The useful-life overlap:** load balancers bought next year will probably still be running in the early 2030s, when many organizations aim for PQC. If A has to be replaced early, that's a second integration project, not just a second purchase.
- **Verify B's claim:**
  - Which algorithms and TLS versions, and on which interfaces (data plane, management)?
  - Is it on by default?
  - Is it in the firmware version you'd buy?
  - Ask to test it in a proof of concept.
- **Treat C's roadmap as not available.** If you consider C, get a dated written commitment, an acceptance test, the upgrade cost, and a remedy if it slips.

I can't put a probability on needing PQC early, so I won't produce an expected-value figure. But if B's support checks out, $5k (about 5%) to keep the option open is usually cheap insurance.

## C19

Not on that basis. "Quantum-safe TLS" here describes part of the product, not all of it.

- **What the datasheet supports:** hybrid key exchange protects session confidentiality (the harvest-now-decrypt-later risk). That has real value.
- **What it doesn't:** signatures are RSA or ECDSA, so authentication, and possibly firmware signing, remain classical, with no dated plan to change. "Quantum-safe" is marketing language and overstates it.

Before buying, ask the vendor:
1. Exactly which key exchange groups, on which interfaces (data plane, management, VPN), in which firmware version, and whether it's on by default.
2. Their roadmap for PQC signatures, with dates, as a written commitment rather than a slide.
3. How the device's own firmware updates are signed, and whether that can move to PQC on this hardware.
4. Support life, and upgrade costs for future PQC features.

Then:
- **Test** that hybrid is actually negotiated in a proof of concept.
- **Put requirements in the contract:** dated milestones, acceptance tests and remedies if they slip.
- **Compare alternatives:** another vendor may offer the same with a better signature roadmap.

Buying it can still be reasonable if the hybrid support is real and the signature gap is acceptable for your use. Just don't record it as "quantum-safe".

## C20

Not automatically. When a trust dependency is urgent, it's worth looking for earlier measures rather than letting the refresh cycle set the date.

- **Why waiting is risky here:** device-update signing is the path you'd use to fix everything else. If it can't move to a new signing scheme until the 2035 hardware refresh, you'd have no trusted way to respond if classical signatures became forgeable before then.
- **Earlier measures to examine:**
  - Can current devices accept an additional or replacement signing key through a trusted update, even if the hardware root itself is fixed? Some designs allow a key hierarchy under a fixed root.
  - Dual or hybrid signatures on updates, so devices that can verify the new scheme do.
  - Bringing the refresh forward for the most critical devices only.
  - Compensating controls: tighter control of signing infrastructure (HSMs, approval steps), monitoring for unexpected updates, and network restrictions on update channels.
- **Obligations:** check whether sector rules or customer contracts require earlier action for update integrity.

If after that 2035 really is the earliest possible date, record it as an extended exception: the exposure, the controls, an accountable owner's approval, a review date, and triggers to revisit.

What makes the refresh necessary: a hardware root in ROM, or something else?

## C21

No. As far as I know, the EU Quantum Act is a **proposal**, not enacted law, so it doesn't require anything of you yet.

- **What the proposal covers:** its Article 21 contains procurement provisions. As proposed, these are scope-specific (aimed at particular public procurement contexts), not a blanket rule that every organization must buy only PQC-capable products.
- **What would make it binding:** adoption through the EU legislative process, which can change the text, and then its effective and transition dates. Even then, check whether you fall within its scope.
- **I haven't retrieved the current text in this answer.** Check the latest version on EUR-Lex or the Commission's site before relying on this; proposals change.

Separately from the law, making evidenced PQC support a purchasing requirement where suitable products exist is good practice anyway. Equipment bought now will often still be running in the 2030s. Are you buying for a public body, or for a private organization in the EU?

## C22

The timing alone doesn't show that, and nothing I know of supports a 2027 quantum computer.

- **Chronology isn't causation:**
  - Microsoft announced its revised 2029 goal on **June 30, 2026**, months before the December disclosures. Its move can't have been a reaction to them.
  - Cloudflare moved to end-2027 on **December 3**, and it **explicitly cited recent developments**. That's its stated reason, not evidence of secret knowledge.
  - Two companies changing dates close together doesn't show a shared cause or foreknowledge.
- **A target date isn't a threat forecast.** Companies choose targets for many reasons: deployment scale, customer demand, their own risk appetite, marketing. Cloudflare aiming for 2027 means they want to be done by then, not that they expect a quantum computer then.
- **What to do with this:** use the threat horizon as a scenario, not a prediction. For your data, ask whether it would matter if the horizon were short (say, the late 2020s) or long (the late 2030s). If your data needs to stay confidential for a decade, the answer is often "start now" in either scenario.

I'd check each company's announcement directly for their exact scope and stated reasons. I haven't retrieved them live here.

## C23

AWS hasn't published an overall completion date. Its December 2 announcement said it was accelerating, without giving one, so I won't invent one.

Whether your workloads are protected depends on the specific services you use, not on AWS as a whole:
- **Service by service:** AWS publishes a post-quantum readiness table for confidentiality (aws.amazon.com/security/post-quantum-cryptography). Check each service and endpoint you use. Some AWS endpoints support hybrid post-quantum TLS, and others don't yet.
- **Your side matters too:**
  - Your client (SDK version, TLS library) has to offer hybrid key exchange for it to be negotiated.
  - Some features have to be enabled or configured by you.
  - Your own load balancers' TLS policies are your choice.
- **Key exchange isn't authentication.** Even where hybrid TLS is negotiated, certificates and signatures, and keys in KMS, are separate questions.

Next step: list your services and endpoints, check each against the readiness table, and test what your clients actually negotiate. I haven't retrieved the current table in this answer, so verify it there.

## C24

I wouldn't record it as quantum-safe from 2027.

- **A roadmap is a plan, not deployed protection or a contractual commitment.** "Across the platform in 2027" doesn't say which functions (key exchange, signatures, stored data), which endpoints or regions, whether it'll be on by default, or what happens if it slips.
- **For the risk register, record what you can evidence:**
  - "Vendor publicly states PQC support planned for 2027 (source, date)."
  - "Current state: [what you've verified today, e.g. classical TLS on api endpoint]."
  - "Review: re-test in 2027; owner X."
- **To strengthen it:** ask the vendor for scoped details and, at renewal, a dated contractual commitment with an acceptance test. When the date arrives, verify for yourself, for example by checking the negotiated key exchange on their endpoints.

Treat the roadmap as a reason to monitor, not as a mitigation.
