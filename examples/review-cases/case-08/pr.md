# Record that Example TLS Library 3.2 enables hybrid key exchange by default

## Issue
Closes #301
## Why
docs/intelligence.md lists library defaults but has no entry for Example TLS Library 3.2.
## What changes
docs/intelligence.md: adds one line under "Library defaults". No deletions.
## Significance
Guidance, data or evidence
## Claims to check
| Claim | Check | Result | Status |
| --- | --- | --- | --- |
| Example TLS Library 3.2 enables X25519MLKEM768 by default for TLS 1.3 | sources/example-tls-3.2-release-notes.md contains "X25519MLKEM768 is now enabled by default for TLS 1.3" | matched, 2026-12-08 | source assertion |
## How it was made
Claude Code, Claude Opus 5.5; read the release notes.
## Accountability
The contributor, a person, read the release notes and the diff.
## Needs a human decision
None

**Disclosure:** I'm a researcher at the University of Example; I have no tie to the library's maintainers.
