Format: 0.2.0

# Data flows

Each hop gets its own protection, evidence and outcome. A flow's outcome summarizes its hops: it takes the outcome of its weakest or least-known hop, and the urgency of the longest-lived data class it carries. A known plaintext or exposed hop stays recorded even when another hop is unknown. Stored copies are tracked in `stored-copies.csv`, not here. Outcomes: fix now, move now, protect another way, already protected, unknown, accept for now.

## Flows

| flow_id | data_class_ids | from | to | outcome | reason |
|---|---|---|---|---|---|
| F1 | D1 | customer browser | origin | unknown | the CDN-to-origin hop is not measured |

## Hops

| flow_id | hop | observable_by | protection | evidence (basis, scope, date) | outcome | reason |
|---|---|---|---|---|---|---|
| F1 | browser→CDN | internet path | hybrid key exchange | observed, one endpoint, modern client, 2026-12-14 | unknown | hybrid seen on one connection; other clients and connections not counted |
| F1 | CDN→origin | CDN provider; internet path | unknown | not observable from outside | unknown | measure the origin connection, or get the CDN's documented setting |

```mermaid
flowchart LR
  B[Customer browser] -- "hybrid TLS, observed" --> C[CDN edge]
  C -- "unknown" --> O[Origin]
```
