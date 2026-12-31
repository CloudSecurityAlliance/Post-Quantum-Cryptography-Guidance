# Server TLS settings at the time (fictional)

- `ssl_ecdh_curve X25519:X25519MLKEM768;` with `ssl_prefer_server_ciphers on;` until 13:00:01, then changed to `X25519MLKEM768:X25519` (change ticket CHG-1042).
- The access log adds `offered=$ssl_curves`: the groups the client offered.
