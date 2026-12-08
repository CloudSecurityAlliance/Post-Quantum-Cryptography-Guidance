# Fix FIPS 203's publication date in the timeline

## Issue
Closes #309
## Why
docs/csa-pqc-timeline.md gives FIPS 203's publication date as August 14, 2024. NIST's publication page says August 13, 2024.
## What changes
docs/csa-pqc-timeline.md: one date corrected. No deletions.
## Significance
Routine: a correction whose evidence a reviewer can reproduce
## Claims to check
| Claim | Check | Result | Status |
| --- | --- | --- | --- |
| NIST published FIPS 203 on August 13, 2024 | sources/nist-fips-203.md contains "August 13, 2024" | matched, 2026-12-08 | source assertion |
| Only that date changed | diff.patch changes one line, August 14 to August 13 | as expected | direct observation |
## How it was made
Claude Code, Claude Opus 5.5.
## Accountability
AI-only
## Needs a human decision
None
