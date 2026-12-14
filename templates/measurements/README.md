Format: 0.2.0

# Measurements

One file per measurement, with aggregate results only: never raw log lines or client identifiers. Each file states:
- **Period and source:** which server or log, which fields, and which fields were missing.
- **Population and denominator.** Count TLS connections, not requests. Record each connection's outcome (completed or failed). Failures before any request is logged are `unknown` unless measured separately, for example in an error log or at the client. Split them into full handshakes and resumed sessions, each counted once. Then break full handshakes down by negotiated group. Every breakdown adds up to its denominator. Example: 13 requests on 11 connections, of which 8 are full handshakes (6 X25519, 2 X25519MLKEM768) and 3 are resumed.
- **Unknowns:** reported as `unknown`, never as zero, with their share of the denominator.
- **Suppression.** In any breakdown by a client attribute (category, network, region, software version), a count below 5 is shown as `<5`. Totals for the whole population, such as full and resumed handshakes, are not breakdowns. When a total would let a suppressed count be worked out by subtraction, suppress a second cell or round the totals. Check new reports against reports already saved, so differences between them don't reveal a suppressed count.
