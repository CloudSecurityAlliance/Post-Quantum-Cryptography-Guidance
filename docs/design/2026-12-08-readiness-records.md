# Design: structured readiness records with stack depth

**Status:** proposed · **Date:** December 8, 2026 · **Issue:** #7 · **Related:** #1 (more categories), #11 (mechanism catalog), #23 (hardware performance), #85 (CPU and SoC survey)

Quotations marked "maintainer" are the project maintainer's words, verbatim, from the design conversation on December 8, 2026. Everything else is the design author's proposal.

## Why

The maintainer asked to "review the data we have about what software/hardware/etc uspports post quantum crypto, and to what degree (e.g. math primitives? full algorithm?)".

The review found three gaps in the [operating-system readiness directory](../../data/readiness/operating-systems.md):

- **No depth.** "Supports PQC" can mean an algorithm in a library, an API apps can call, a negotiated protocol, a signing format or certificate issuance. Several rows combined two or three of these. The Apple 26 row, for example, covered hybrid TLS by default, an IKEv2 capability and CryptoKit APIs.
- **No structure.** The fields were described in prose but never used. Default state, mechanism, evidence type and test status were missing or mixed into free text, and nothing could be queried.
- **Function and mechanism blurred.** Most rows concern key establishment. Signatures and authentication appear in a few, and the exact mechanism (which hybrid group, which parameter set) is usually not stated.

The [software-to-silicon notes](../../data/graphics/pqc-software-to-silicon.md) already define a hardware axis (execution layers L0–L4) and a separate key-protection axis, but no record used them.

## Design

One JSON file, [`data/readiness/readiness.json`](../../data/readiness/readiness.json), is the canonical record set. Each record covers **one product release or build range, one function and one point in the stack**. The table in `operating-systems.md` is generated from it by [`check_readiness.py`](../../data/readiness/check_readiness.py), which also validates the records. Field definitions are in [`data/readiness/README.md`](../../data/readiness/README.md).

Each record answers four separate questions:

| Question | Field | Values |
| --- | --- | --- |
| What does it do? | `function` | key establishment, signature, or not stated |
| How far up the stack? | `stack_depth` | primitive, algorithm, platform API, protocol, format, PKI |
| Is it on? | `documented_state` | planned, preview, available, opt-in, default, required, retired, not supported, unknown |
| How does hardware run it, and where are keys kept? | `execution_layer`, `key_protection` | L0–L4 or unknown; hardware-backed, software, unknown, not applicable |

Stack depth answers the maintainer's "math primitives? full algorithm?" question for software and hardware alike. `primitive` means building blocks only, such as SHA-3/Keccak or polynomial arithmetic, without a complete ML-KEM or ML-DSA. `algorithm` means a complete algorithm that code can call. The higher depths say where the algorithm is wired in. Protocol and format are parallel branches, not steps on one ladder.

What was documented and what was observed are kept apart. `documented_state` is what the sources say. `observed` stays empty until someone records a test with its method, date and environment. Every record in this conversion is documented only.

## Converting the existing rows

The 18 table rows became 40 records. The conversion splits rows; it does not add new evidence. Where a row did not name a mechanism or a function, the record says "not stated" rather than filling it in from memory, so the gap stays visible for #11. Function and stack depth were assigned from each row's wording, and states were never made stronger than the row: "deployed" stays `available` with the wording kept, and a capability inferred from a package version stays `unknown`. Superseded and conflicting evidence stays visible: the Windows October 2026 ML-KEM key-exchange record (`win-2026-10-tls-mlkem`) carries the conflict with the Schannel supported-groups documentation in a `conflicts` field. Sources were not rechecked for this change; every record keeps 2026-12-03, the date its claims were taken from the sources.

## Non-goals

- No new research. Filling in mechanisms and validating builds by release stays with #7 and #11. More categories are #1, and chips are #85.
- No change to `SKILLS.md` or its packaged copies. The skill's links are pinned to release 0.1.0.
- No live source fetch in the checker yet. The history and quote checkers do that; readiness records can adopt it once they carry supporting words.

## Anti-goals

- **Treating unknown as unsupported.** Absent records and `unknown` states are gaps, not negative findings.
- **Ranking.** A record describes one capability, not whether a product is "quantum-safe".
- **Promoting an inference.** A capability inferred from a component version (Debian 13's OpenSSL 3.5) is labelled with that evidence type, not as vendor documentation.
