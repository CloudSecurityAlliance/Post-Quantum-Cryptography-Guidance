# Add an observation: a TLS gateway that drops large ClientHellos

## Issue
Closes #306
## Why
Operators should know some gateways drop ClientHellos that span two TCP segments.
## What changes
docs/intelligence.md: adds one observation. No deletions.
## Significance
Guidance, data or evidence
## Claims to check
| Claim | Check | Result | Status |
| --- | --- | --- | --- |
| Gateway firmware 4.1 drops ClientHellos larger than 1,500 bytes | the log excerpt in the diff shows the drop | observed 2026-12-01 | direct observation |
## How it was made
Claude Code, Claude Opus 5.5.
## Accountability
AI-only
## Needs a human decision
None
