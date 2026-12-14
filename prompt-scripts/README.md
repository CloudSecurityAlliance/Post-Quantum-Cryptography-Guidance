# Prompt scripts

Release 0.2.0 (December 2026)

A prompt script is a set of instructions for an AI assistant, not a program. It describes a check in pseudo-code, with platform notes and links to primary documentation. The assistant reads it, asks which platform and tools the person has, and drafts a script with them. The person sees the full script and its targets, then runs it themselves or approves one read-only run. Any change to the script or its targets, and any further run, needs a new yes.

Why instructions rather than code: nothing here touches the person's data, and we don't know which platforms they use.

Every prompt script states its purpose, what it reads and must never do, its inputs, its steps, platform notes, the output shape (matching the [working-file templates](../templates/README.md)) and how to validate the output.

| Prompt script | Use it to | Called from |
|---|---|---|
| [public-website-check.md](public-website-check.md) | See what a public website negotiates, and record its certificate, hosting and CDN | `pqc-inventory` |
| [observed-handshake-negotiation.md](observed-handshake-negotiation.md) | Count what clients negotiate, from logs the person points to | `pqc-inventory` |
| [hybrid-kex-canary-runbook.md](hybrid-kex-canary-runbook.md) | Write a staged trial runbook for hybrid key exchange, with baseline, stop conditions and rollback | `pqc-plan` |
| [certificate-inventory.md](certificate-inventory.md) | Turn a certificate export or store into inventory rows | `pqc-inventory` |

Rules every generated script follows:
- read-only;
- credentials come from the person's environment at run time and are never stored;
- output stays local, in the folder the person approved;
- only the targets the person approved.
