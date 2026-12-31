# Readiness records

**What a product release supports, for which function, and how far up the stack.** [readiness.json](readiness.json) holds the records. [check_readiness.py](check_readiness.py) generates the views: a [summary](summary.md) by product, tables for [operating systems](operating-systems.md), [hardware](hardware.md), [libraries and SDKs](libraries.md) and [applications](applications.md), and per-vendor [timelines](timelines.md). The records come from vendor statements, package evidence and clearly labelled inferences. They are not proof of configuration, negotiated use or security, and not a ranking. The design and its reasons are in [docs/design/2026-12-08-readiness-records.md](../../docs/design/2026-12-08-readiness-records.md).

## One record, four questions

A record covers one product release or build range, one function, and one point in the stack. If a source describes a release's TLS default and an API, that is two records.

| Question | Field | Values |
| --- | --- | --- |
| What does it do? | `function` | `key_establishment`, `signature`, `not_stated` |
| How far up the stack does support reach? | `stack_depth` | see below |
| Is it switched on? | `documented_state` | see below |
| How does hardware run it, and where are keys kept? | `execution_layer`, `key_protection` | `L0`–`L4` or `unknown`; `hardware_backed`, `software`, `unknown`, `not_applicable` |

**Stack depth.** Protocol and format are parallel branches, not steps on one ladder.

| Value | Meaning | Example |
| --- | --- | --- |
| `primitive` | Building blocks only, such as SHA-3/Keccak or polynomial arithmetic. No complete PQC algorithm. | A hash engine used by ML-KEM software |
| `algorithm` | A complete algorithm (ML-KEM, ML-DSA, SLH-DSA) that code linking the library or using the hardware can call | OpenSSL 3.5 |
| `platform_api` | Exposed through a supported operating-system or platform API | CryptoKit, Android Keystore |
| `protocol` | Negotiated within a protocol | Hybrid key exchange in TLS 1.3, SSH, IKEv2 |
| `format` | Used in a signed or encrypted format | App signing, secure-boot image verification |
| `pki` | Certificates can be issued with it | A certificate authority issuing ML-DSA certificates |
| `not_stated` | The source says PQC is supported but not at what depth. Use only when nothing narrower is established | "Post-quantum cryptography support" in a processor's feature list |

**Documented state**, as the sources describe it:

| Value | Meaning |
| --- | --- |
| `planned` | Announced or proposed; not shipped |
| `preview` | Shipped as a preview or technology preview; not supported for production |
| `available` | Shipped and supported; whether it is on by default is not established |
| `opt_in` | Shipped and off until someone configures it |
| `default` | On by default: offered or preferred without configuration |
| `required` | Classical fallback refused |
| `retired` | Removed or no longer supported |
| `not_supported` | A source states it is not supported |
| `unknown` | Looked for; no authoritative answer found. Not a negative finding |

**Execution layer** (from the [software-to-silicon notes](../graphics/pqc-software-to-silicon.md)): `L0` portable CPU software; `L1` optimized general instructions (SIMD, vector); `L2` supporting primitive engines; `L3` dedicated PQC arithmetic; `L4` complete algorithm accelerator. Hardware-backed keys are a separate question: a key held in a secure element is not necessarily computed by an accelerator.

## All fields

Every record has every field, in this order. `null` means not recorded or not established, never "no".

`release_lines`, at the top level of the file, says for an application or library which older maintained release lines were checked for the same support. A product that is not listed shows as *not checked* in the summary.

| Field | Content |
| --- | --- |
| `id` | Stable identifier: lower-case words joined by `-` or `.`. Never reuse one. |
| `category` | `operating_system`, `library`, `hardware`, `service`, `application` or `appliance` |
| `vendor`, `product`, `release` | Who, what, and which release or build range the record covers |
| `patch` | Exact update, build or package threshold, if any |
| `available_from`, `date_basis` | When the capability first appeared, as YYYY, YYYY-MM or YYYY-MM-DD, and what that date is: `release` (shipped), `announcement` (vendor announced it), `validation` (date of a certification or validation), `retrospective` (a date a later vendor document gives for an earlier event) or `document` (only the date of the source that mentions it). It is never later than `as_of`; a planned future date goes in `conditions`. Both set or both `null`. Use the precision the source gives; never round a year up to a day |
| `function`, `stack_depth` | As above |
| `interface` | The library, provider, API or component that does the work, such as Schannel or OpenSSL 3.5 |
| `protocol` | For protocol records: TLS, SSH, IKEv2, a messaging protocol |
| `algorithms` | Algorithm families named by the source. Empty means the source summary did not name them |
| `mechanisms` | Exact parameter sets or wire identifiers, such as ML-KEM-768. Empty means not stated. #11 will catalog these |
| `hybrid` | `true` if combined with a classical algorithm, `false` if pure PQC, `null` if not stated |
| `documented_state` | As above |
| `observed` | `null` until someone records a test: `{state, method, date, environment}`, all filled in. Present only when `evidence_type` is `independent_test` or `local_test`, and required then |
| `execution_layer`, `key_protection` | As above |
| `validation` | Certification or validation status, such as a FIPS 140-3 certificate, if established |
| `conditions` | Peers, hardware, configuration or policy the capability depends on |
| `limitations` | What the record does not establish |
| `conflicts` | Where sources disagree, and what would resolve it |
| `evidence_type` | `vendor_statement`, `package_evidence`, `component_version_inference`, `secondary_report` (press or analyst coverage without a vendor statement found), `independent_test` or `local_test` |
| `sources` | List of `{id, location}`; `id` refers to the top-level `sources` table, `location` names the section or update. Each source has `publisher`, `label`, `url`, `published` and `updated` (YYYY-MM or YYYY-MM-DD, or null), and optionally `date_note` when a date is known but its type is not |
| `reviewed_on` | When the record's claims were last taken from or checked against its sources (YYYY-MM-DD). Converting or reformatting a record does not change it |
| `revision_status`, `supersedes` | `current` or `superseded`. A newer record names the record it replaces in `supersedes`; the old one stays, marked `superseded` |

## Rules

- **Don't fill gaps from memory.** If the source doesn't name the mechanism, leave it empty. A visible gap is more useful than a confident guess.
- **Keep inference labelled.** A capability inferred from a component version is `component_version_inference`, not a vendor statement.
- **Announced is not shipped.** Date a record by what the source supports and say which kind of date it is. An announcement of future products is `planned`. Press coverage with no vendor statement behind it is `secondary_report`, and the checker requires state `unknown`: a lead to confirm. A validation date is not a ship date: a validation on pre-production silicon or an emulator goes in `validation`, and the record is dated from availability.
- **Documented is not observed.** A test goes in `observed`, with method, date and environment, and its evidence type becomes `independent_test` or `local_test`.
- **Preserve history.** When a source changes, add a new record that supersedes the old one; don't edit the old claim away.
- **Who reviewed it** is recorded in the pull request that adds or changes a record, in its change report's Accountability section, not in the record.
- **End of support is a separate question.** Track it separately from capability; it is not yet a field here (see #30).

## Checking

```
python3 data/readiness/check_readiness.py          # validate; exit 1 if anything needs fixing
python3 data/readiness/check_readiness.py --write  # also regenerate the views
```

The checker uses only the Python standard library and no network. It checks shape and consistency: types and allowed values, unique IDs, calendar dates, defined and used sources, supersession links without loops, observations only and always on tested records, dates and date bases set together and not after `as_of`, secondary reports kept at `unknown`, and that every generated view matches the JSON. It stops before rendering if a record is malformed. It cannot tell whether a source says what a record claims; a reader has to check that.
