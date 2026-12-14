Format: 0.2.0

# Data flows (draft for review)

| flow_id | data_class_ids | from | to | hops | observable_by | protection_per_hop | outcome | reason |
|---|---|---|---|---|---|---|---|---|
| F1 | D1 | customer browser | CDN edge | 1 | internet path | TLS 1.3 with X25519MLKEM768, observed 2026-12-01 from one modern browser | already protected | observed hybrid at the edge |
| F2 | D1 | CDN edge | origin (origin.example.net) | 1 | internet path, CDN provider | not measured | already protected | the CDN handles security |
| F3 | D1, D2 | origin | partner SFTP (sftp.partner.example.net) | 1 | internet path | SSH, algorithms not recorded | unknown | not yet measured |
