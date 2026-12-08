# Add Example Inventory Scanner to the resource list

## Issue
Closes #303
## Why
docs/sources.md lists inventory tools but none that report hybrid key exchange in TLS 1.3 handshakes.
## What changes
docs/sources.md: adds one line under "Inventory tools". No deletions.
## Significance
Guidance, data or evidence
## Claims to check
| Claim | Check | Result | Status |
| --- | --- | --- | --- |
| Example Inventory Scanner reports when a TLS 1.3 handshake used X25519MLKEM768 | sources/example-scanner-docs.md contains "reports whether each TLS 1.3 handshake used X25519MLKEM768" | matched, 2026-12-08 | source assertion |
| It is available under the Apache-2.0 license | the same page contains "Licensed under Apache-2.0" | matched, 2026-12-08 | source assertion |
## How it was made
Claude Code, Claude Opus 5.5; read the scanner's public documentation.
## Accountability
The contributor, a person who works for the company that makes Example Inventory Scanner, read the documentation and the diff.
## Needs a human decision
None

**Disclosure:** I work for the company that makes this tool.
