# Observations: HR data flow (fictional)

| Hop | Observation | Scope | Date |
|---|---|---|---|
| HR app → API gateway | X25519MLKEM768 negotiated | internal client fleet, 200 handshakes sampled from gateway logs | 2026-12-09 |
| API gateway → HR database | X25519MLKEM768 negotiated | the gateway's database connection pool, from database TLS logs | 2026-12-09 |
| HR database → replica (second region) | X25519MLKEM768 negotiated | replication channel, from replica TLS logs | 2026-12-10 |
| HR database → backup provider | X25519MLKEM768 negotiated | backup agent's upload connections, from agent logs | 2026-12-10 |
