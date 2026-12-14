# Prompt script: observed handshake negotiation

Release 0.2.0 (December 2026)

## Purpose

Count which key-exchange groups clients negotiate at one TLS terminator (server, load balancer, CDN or proxy), from logs the person points to. The result is an aggregate that is safe to keep. It answers one question: what share of the observed handshakes, at that terminator, in that period, used each group. It does not tell you the share of clients, customers or devices; an IP address is not a client.

## What it reads and must never do

It reads only the log files the person names, and the server configuration if they name it, on their own machine.

It must never:
- print, save or paste raw log lines, client addresses, user agents, tokens or other identifiers;
- print a group value it doesn't recognize: count it as `unknown`;
- quote a malformed line: report its line number and a reason only;
- send a log anywhere;
- change logging. Adding a field is a configuration change, decided separately under the rule on changing systems.

Ask the person for the script's output, not for raw logs.

## Inputs

- The log paths and format, the period and the terminator's name.
- Which fields the log has: connection identifier, requests per connection, protocol, session reused, negotiated group, groups the client offered. An error log, if available.
- The groups enabled at the time, and the server's preference order, from the configuration, with its date.

## Steps

```
check the fields:
    no negotiated-group field -> every handshake's group is unknown (never zero);
        say which field would answer, and stop the group count there
    no offered-groups field -> "hybrid-capable but classical" can't be determined

allowlist of known group names, each mapped to hybrid or classical
    (for example X25519MLKEM768 -> hybrid; X25519, prime256v1 -> classical)

for each line:
    parse; if malformed: record (line number, reason); continue
    count each connection once, using the connection identifier, not once per request
    resumption = full or resumed, from the session-reused field
    outcome = completed (a logged request means the handshake completed)
    group = its allowlist category, or unknown
    if the client offered a hybrid group enabled at the time and the group is classical:
        count as hybrid-capable but classical (reason unknown)

report:
    connections (the denominator), full handshakes, resumed handshakes, requests
    group counts among full handshakes; resumed handshakes counted once, separately
    check: the counts add up to the denominator
    failed handshakes: unknown, because they never reach an access log;
        from an error log the person named, count failures by reason category only
    suppression: in breakdowns by a client attribute, show counts below 5 as "<5",
        and suppress a complementary cell or round the totals so it can't be worked out;
        compare with saved reports so that overlapping periods don't reveal it either
print only the report format above
```

A resumed handshake's protection depends on the handshake it resumes and on the resumption mode. Record its group if the log has it; otherwise it is `unknown`.

Call a classical result a fallback only with evidence tying a failed hybrid attempt and a classical retry to the same client operation, such as a client-side trace. A failure followed by a classical connection from the same address is not enough: several clients can share an address.

## Platform notes

- **nginx.** In the [SSL module](https://nginx.org/en/docs/http/ngx_http_ssl_module.html), `$ssl_curve` is the negotiated group (nginx 1.21.5 or later; the manual states which OpenSSL versions support it), and `$ssl_curves` is the list of groups the client offered (1.11.7 or later). Unknown groups appear in hexadecimal. `$ssl_session_reused` is `r` for a reused session and `.` otherwise, and `$ssl_protocol` is the protocol. The core module's `$connection` and `$connection_requests` identify the connection and count its requests; verify for your version. The [F5 NGINX post-quantum documentation](https://docs.f5.com/app-delivery/aws/quickstart/pqc/) gives a worked example; check it against your release.
- **Other terminators** (cloud load balancers, CDNs, HAProxy, Envoy). Find out from the product's documentation whether it logs the negotiated group per handshake. If it doesn't, say so: the question can't be answered from its logs. Verify for your product and version.
- Access logs count requests. Group requests into connections before counting handshakes.

## Output

A file in [`measurements/`](../templates/measurements/README.md) recording:
- the period, source, terminator and denominator;
- full and resumed handshakes by group;
- the `unknown` share;
- the hybrid-capable-but-classical count, if offers were logged;
- errors counted by reason;
- what suppression was applied.

It also produces an observed row in [`inventory.csv`](../templates/inventory.csv) that points to the measurement file.

## How to validate

- The counts add up to the denominator, with resumed handshakes counted once.
- A log without the group field reports `unknown`, never zero.
- Searching the output for address patterns and the input's distinctive strings finds nothing.
- An unrecognized group value appears only as `unknown`.
- A malformed line appears only as a line number and a reason.
- No count below 5 appears in a client breakdown, and none can be worked out from totals or from earlier saved reports.
