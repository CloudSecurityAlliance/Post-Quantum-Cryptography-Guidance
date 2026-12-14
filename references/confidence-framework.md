Format: 0.2.0

# Confidence framework

Every analytical claim the skills make, whether in a reply, a working file or a brief, carries two labels:
- its **basis**: how it is known;
- its **confidence**: how strongly the support holds.

They answer different questions. Two claims can share a basis and differ in confidence. A vendor's release note and an independent test report are both "documented", but they don't carry the same weight.

These labels formalize rules the project already uses:
- [SKILLS.md](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.2.0/SKILLS.md) separates source assertions, observed facts, inferences, hypotheses and recommendations, and labels anything unverified in the session as unverified;
- the [readiness records](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.2.0/data/readiness/README.md) keep a vendor's documented state apart from anything observed, and treat `unknown` as "not established", never as "no".

## Basis

| Basis | Use when | Must also record |
|---|---|---|
| **Observed** | Someone saw it happen: a handshake negotiated, a log field counted, a certificate read from a live endpoint | Scope (which endpoint, which clients, which hop) and date. One observation covers only its scope |
| **Documented** | A source says so: vendor documentation, a configuration file, a standard, a regulator's notice, a contract | The source, its date, and for a configuration, that it is configured, not observed |
| **Inferred** | It follows from other facts by stated reasoning | The facts it rests on and the reasoning, in one line |
| **Assumed** | Taken as true for now, so the work can go on | Who assumed it, and what would confirm or overturn it |
| **Unknown** | Looked for, not established | What would establish it. Unknown is a next step, not a finding, and never means "no" or zero |

A configured setting is **documented**, not observed. It says what the system should do, not what a client actually negotiated.

## Confidence

| Level | Meaning | Typical support |
|---|---|---|
| **High** | Unlikely to change with more checking | Direct observation within the stated scope, repeated or reproducible; or a primary, current, authoritative source that addresses the exact claim |
| **Medium** | Probably right, with a known gap | A single observation; a primary source that is older, or addresses a nearby version or configuration; independent sources that agree but don't address the exact case |
| **Low** | Plausible, but weakly supported | A secondary source, marketing material, an unverified claim, a stale record, or an inference with more than one assumption in it |

Confidence never rises above what the basis allows. An assumption is at most low. An inference is at most the lowest confidence of the facts it rests on.

## Worked examples

- **High.** "www.example.org negotiated X25519MLKEM768 with a client offering hybrid and classical groups, December 14, 2026." *Observed, high*, for that endpoint and that client offer only. The same check from a classical-only client is a separate claim.
- **Medium.** "Our load balancer firmware supports hybrid key exchange." *Documented, medium*: the vendor's release notes for the next minor version say so, and the version actually running hasn't been checked.
- **Low.** "Our VPN appliance is quantum-proof." *Documented, low*: a sales reply that names no standard. It is a reason to ask which standard and for the product's own report, not a finding.
- **Unknown.** "The CDN-to-origin hop uses classical key exchange." The honest label is *unknown*: the hop isn't observable from outside. Next step: ask the CDN provider, or measure at the origin.

## What the labels limit

- A **plan** treats only observed, high claims as done. Everything else needs a next step.
- A **brief for leaders** states the basis in plain words ("the vendor says", "we tested one server", "we don't know yet") rather than the labels themselves.
- A **validation** flags any claim whose wording outruns its labels. Examples: "done" on a documented basis; "all clients" from one observation; "safe" from an assumption.
