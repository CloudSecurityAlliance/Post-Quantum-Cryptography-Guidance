Format: 0.2.0

# Measurements

One file per measurement, aggregate results only, never raw log lines or client identifiers. Each file states:
- the period and the source (which server or log, which fields);
- the denominator (full handshakes, with resumed sessions counted once and separately);
- the unknown share, reported as `unknown`, never as zero;
- which small counts were suppressed, and how totals were kept from revealing them.
