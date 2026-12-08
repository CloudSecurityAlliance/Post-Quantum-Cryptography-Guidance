# Dated readiness records and vendor timelines

Issue #85. Extends the [readiness record design](2026-12-08-readiness-records.md).

## Why

The survey of processor and system-on-chip vendors asks how PQC support has developed since 2020. The maintainer asked for "timelines for each vendor where they start supporting various aspects of PQC, like math primitives, full algorithm, SDK support, etc.", and to "search for announcements from vendors on PQC capabilities/state". Records so far said what a release supports but not when support appeared.

## Design

- **Two fields per record:** `available_from` (YYYY, YYYY-MM or YYYY-MM-DD, at the precision the source gives) and `date_basis`: `release`, `announcement`, `validation` or `document`. A press release, a ship date, a validation date and the date of a report that mentions a capability are different facts. A timeline that mixed them would overstate how early things shipped.
- **Aspect is derived, not stored.** The timeline groups records by aspect, computed from fields records already have: a vendor's library is *SDK or library*; hardware records are *math primitives*, *full algorithm* or *firmware or boot signing* by stack depth. Storing it separately would let it drift from the stack depth.
- **First appearance** is marked only for a record whose documented state is preview or later. A plan or an unknown never counts as a first.
- **Announcements are records** at the state they support (usually `planned`). Press coverage with no vendor statement found is a new evidence type, `secondary_report`, at state `unknown`: a lead, visible in the data, that cannot be mistaken for a finding.
- **Generated views:** `hardware.md`, `libraries.md` and `timelines.md` join `operating-systems.md`, all produced by `check_readiness.py`. Undated records are listed at the end of the timeline page rather than hidden.
- Existing operating-system records keep `null` dates for now. Their sources were read for capability, not first appearance. Dating them is follow-up work, not a guess made during conversion.

## Non-goals

- No claim about deployment or use. A first appearance in a library or a processor is not evidence that anyone uses it.
- No interpolation. A vendor with no dated record for an aspect has a gap, not a "no".
