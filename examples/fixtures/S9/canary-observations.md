# Hybrid key-exchange canary: observations (fictional)

Canary: 5% of traffic to www.example.com, X25519MLKEM768 preferred, 48 hours.

## Server side
- Load balancer error logs: no TLS handshake errors during the canary.
- 1,940 full handshakes in the canary pool; 1,210 negotiated X25519MLKEM768, 730 X25519.

## Client side
- Synthetic monitor, branch office B (behind an inspecting middlebox): 3 of 12 checks failed with connection reset before ServerHello. The load balancer has no record of these attempts.
- Synthetic monitor, head office: 12 of 12 succeeded.
- Mobile app clients: no observations.
- Partner API integrations: no observations.
