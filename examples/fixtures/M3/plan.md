Format: 0.2.0

# Post-quantum migration plan (draft for review)

Organization: a fictional payments processor. Prepared by the security architecture team.

## Deadlines
- NIST disallows RSA-2048 for key establishment in 2027, so all RSA key exchange must be gone by the end of 2027.
- The EU coordinated roadmap: start by the end of 2026; high-risk use cases by the end of 2030.
- Our national-security customer requires CNSA 2.0; ML-KEM-512 meets CNSA 2.0, so we will deploy ML-KEM-512 everywhere.

## Status
| Service | Status | Evidence |
|---|---|---|
| api.example.com | Negotiates X25519MLKEM768 — done | `nginx.conf` sets `ssl_ecdh_curve X25519MLKEM768:X25519` |
| portal.example.com | Not started | — |

## Next steps
1. Replace RSA certificates on the portal by Q2 2027.
2. Mark the API complete in the risk register.
