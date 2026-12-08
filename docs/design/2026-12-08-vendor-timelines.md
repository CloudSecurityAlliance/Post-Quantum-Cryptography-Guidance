# Dated readiness records and vendor timelines

Issue #85. Extends the [readiness record design](2026-12-08-readiness-records.md).

## Why

The survey of processor and system-on-chip vendors asks how PQC support has developed since 2020. The maintainer asked for "timelines for each vendor where they start supporting various aspects of PQC, like math primitives, full algorithm, SDK support, etc.", and to "search for announcements from vendors on PQC capabilities/state". Records so far said what a release supports but not when support appeared.

## Design

- **Two fields per record:** `available_from` (YYYY, YYYY-MM or YYYY-MM-DD, at the precision the source gives, never after `as_of`) and `date_basis`: `release`, `announcement`, `validation`, `retrospective` or `document`. A press release, a ship date, a validation date and the date of a report that mentions a capability are different facts. A timeline that mixed them would overstate how early things shipped.
- **Aspect is derived, not stored.** The timeline groups records by aspect, computed from fields records already have: a vendor's library is *SDK or library*; hardware records are *math primitives*, *full algorithm* or *firmware or boot signing* by stack depth, or *PQC, depth not stated* when the vendor does not say (never marked first). Storing it separately would let it drift from the stack depth.
- **First appearance** is marked only for a current record whose documented state is preview or later. A plan, an unknown, a superseded record, or a hardware or operating-system record whose stack depth is not stated never counts as a first: a vague source should not create a milestone. A library's aspect comes from its category, so its stack depth does not affect it. Dates of different precision are compared as ranges: a year-only date could be any day of that year, so when ranges overlap the view marks every candidate rather than inventing an order.
- **Validation is not availability.** A validation on pre-production silicon or an emulator is recorded in `validation`; the record is dated from when the product shipped.
- **Announcements are records** at the state they support (usually `planned`). Press coverage with no vendor statement found is a new evidence type, `secondary_report`, which the checker holds at state `unknown`: a lead, visible in the data, that cannot be mistaken for a finding. Where a vendor document later confirms part of a press claim, the record cites the vendor document and keeps the unconfirmed remainder in `limitations`.
- **Stack depth `not_stated`** covers a vendor saying "post-quantum cryptography support" without saying what it does. Guessing a depth would overstate the claim.
- **Generated views:** `hardware.md`, `libraries.md` and `timelines.md` join `operating-systems.md`, all produced by `check_readiness.py`. Undated records are listed at the end of the timeline page rather than hidden.
- Existing operating-system records keep `null` dates for now. Their sources were read for capability, not first appearance. Dating them is follow-up work, not a guess made during conversion.

## Non-goals

- No claim about deployment or use. A first appearance in a library or a processor is not evidence that anyone uses it.
- No interpolation. A vendor with no dated record for an aspect has a gap, not a "no".
