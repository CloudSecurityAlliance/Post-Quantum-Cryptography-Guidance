Format: 0.2.0

# Working-file templates

The skills keep their work in these files, in a location the person chooses. Each file opens in a text editor, and the CSV files open in Excel or Google Sheets.

| File | Holds |
|---|---|
| [profile.md](profile.md) | Goal, level, who reads results, context, culture, how the person wants to work, storage approval |
| [inventory.csv](inventory.csv) | One row per scoped observation, grouped by `service_id` |
| [decisions.md](decisions.md) | Dated decisions: options, choice, who decided, why, risk accepted, change process, review date |
| [plan.md](plan.md) | Strategy, deadlines with their force, workstreams, owners, definition of done, exceptions, provider dates |
| [progress.md](progress.md) | Where the last session ended and what's next |
| [data-inventory.csv](data-inventory.csv) | One row per data class: owner, confidentiality lifetime and its source |
| [stored-copies.csv](stored-copies.csv) | One row per stored copy of a data class: location, kind, key-protection evidence, next step |
| [data-flows.md](data-flows.md) | Flows, hop by hop, with the triage outcome and a diagram |
| [vendors.md](vendors.md) | Questions to providers, answers, readings, follow-ups |
| [measurements/](measurements/README.md) | Aggregate measurement results |
| [cross-team-summary.md](cross-team-summary.md) | Dependencies, blockers and decisions for a central team, with no inventory details |
| [checkpoint.md](checkpoint.md) | A one-block summary to paste into a new chat |

## Conventions

- **Format version.** Every file carries format `0.2.0`: a `format_version` column on every CSV row, and a `Format: 0.2.0` first line in every Markdown file. A later release that changes a format says how to convert.
- **Stable IDs and owners.** Every row has an ID that never changes and an owning team. When two updates to the same row disagree, the skill shows both and asks the owner; it never picks one silently.
- **Evidence.** Configured, documented and observed are kept apart. Observations carry scope and date. `evidence_basis` and `confidence` follow the [confidence framework](../references/confidence-framework.md).
- **Unknown is a value.** Write `unknown` rather than leaving a cell empty when something hasn't been found out yet.
- **Privacy.** These files hold sensitive information about your systems. Keep them in storage your organization approves, never in a public repository. Until approval is confirmed, use aliases such as `web-frontend-1`. The example rows are fictional.

## Mapping to CycloneDX CBOM

The inventory can be exchanged with tools that read or write a CycloneDX cryptography bill of materials (CBOM). Field names below are from the [CycloneDX 1.7 JSON reference](https://cyclonedx.org/docs/1.7/json/), read December 14, 2026. CBOM describes cryptographic assets; most of this inventory's columns describe status, ownership and decisions, which have no CBOM field. Those can travel as CycloneDX `properties` (name-value pairs) if needed.

| Inventory column | CycloneDX 1.7 |
|---|---|
| `id` | component `bom-ref` |
| `service_id`, `system` | no equivalent in `cryptoProperties`; a top-level `services` entry or component `name` can carry it |
| `crypto_function` | `cryptoProperties.assetType` (algorithm, certificate, protocol, related crypto material) and `algorithmProperties.cryptoFunctions` (for example `encapsulate`/`decapsulate` for key establishment, `sign`/`verify` for signatures) |
| `protocol` | `protocolProperties.type` (for example `tls`, `ssh`, `ipsec`) and `protocolProperties.version` |
| `configured_status` (groups) | `protocolProperties.cipherSuites[].tlsGroups` lists groups; CBOM has no field for whether a group is available, enabled, preferred or enforced |
| algorithm details | `algorithmProperties.primitive`, `parameterSetIdentifier`, `nistQuantumSecurityLevel` |
| certificate details | `certificateProperties.subjectName`, `issuerName`, `notValidAfter`, `signatureAlgorithmRef`, `subjectPublicKeyRef` |
| `product_version` | a separate component for the library or product, with `name` and `version`, linked through `dependencies` |
| `observed_status`, `observation_scope`, `evidence_date` | no equivalent |
| `evidence_basis`, `confidence` | no equivalent. CycloneDX's `evidence.identity.confidence` is about how sure a tool is of a component's identity, not of its cryptographic status |
| `owner`, `team`, `business_function`, `criticality`, `confidentiality_lifetime`, `authenticity_lifetime`, `terminates_at`, `counterparties`, `upgrade_control`, `flow_ids`, `next_step`, `exception`, `last_reviewed` | no equivalent |
