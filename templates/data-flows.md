Format: 0.2.0

# Data flows

A flow takes the outcome of its weakest or least-known hop, and the urgency of the longest-lived data class it carries. Stored copies are tracked in `stored-copies.csv`, not here. Outcomes: fix now, move now, protect another way, already protected, unknown, accept for now.

| flow_id | data_class_ids | from | to | hops | observable_by | protection_per_hop | outcome | reason |
|---|---|---|---|---|---|---|---|---|
| F1 | D1 | customer browser | origin | browser→CDN; CDN→origin | internet path; CDN provider | hybrid observed 2026-12-14 (one endpoint); CDN→origin unknown | unknown | the CDN-to-origin hop is not measured |

```mermaid
flowchart LR
  B[Customer browser] -- "hybrid TLS, observed" --> C[CDN edge]
  C -- "unknown" --> O[Origin]
```
