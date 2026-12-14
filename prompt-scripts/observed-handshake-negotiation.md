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
    no offered-groups field -> "eligible but classical" can't be determined
    no connection identifier -> connections can't be counted; report requests only, labelled as such

allowlist of known group names, each kept by name and mapped to a category
    (for example X25519MLKEM768 -> hybrid; X25519, prime256v1 -> classical)

population: TLS connections with at least one logged request, at this terminator, in the period.
    A connection counts as TLS only if the log records a TLS protocol for it. Requests with no protocol
    recorded (for example plain HTTP sent to the HTTPS port) are excluded and reported separately
first, gather each connection's lines (by connection identifier), then classify each connection once:
    outcome: completed if any of its requests was made after the handshake completed
        (a request not marked as early data, in a log that records early data, or any request when
        the configuration in effect, which the person named, disables early data);
        unknown if its only requests were early data, or early data can't be ruled out
    resumption: full or resumed, from the session-reused field; unknown if the field is missing
    group: its allowlisted name; unknown if absent or unrecognized
        (on a resumed handshake, a logged group may belong to the earlier session; treat it as
         unknown unless the product documents otherwise)
    if the client offered a hybrid group enabled at the time and the group is classical:
        eligible but classical (cause unknown without selection evidence)
malformed lines: record (line number, reason) only

report:
    connections (the denominator), requests
    each breakdown separately, each with its own unknown count:
        outcome and resumption, each adding up to the connections;
        group by name among full handshakes, adding up to the full handshakes
    resumed handshakes counted once, separately
    if the groups enabled or their preference changed during the period (from the configuration
        record the person named), give the eligible-but-classical count for each configuration period
    failed handshakes: a separate population; they usually don't reach an access log.
        From an error log the person named, count failures by reason category only,
        and don't add them to the access-log denominator unless coverage and deduplication are known
    suppression: in breakdowns by a client attribute, show counts below 5 as "<5",
        and suppress a complementary cell or round the totals so it can't be worked out.
        Check the report and the checkpoint together, and against earlier reports the person names;
        if those aren't available, withhold detail that could reveal a count. Save only the released report
sequence check, run locally over the named logs whenever fallback is the question:
    for each failed handshake in the error log, look for a request on a classical-only connection
    from the same address within a stated window; report only the number of such candidates,
    labelled "possible fallback, unverified". Access-log times are request times, not handshake
    times, so retry order and client identity stay unverified until handshake-time evidence or a
    client-side trace ties both to one client operation. Addresses, connection identifiers and
    timings stay local.
print only the report format above
```

A resumed handshake's protection depends on the handshake it resumes and on the resumption mode, so its group is `unknown` unless the log reliably records a fresh key exchange.

Call a classical result a fallback only with evidence tying a failed hybrid attempt and a classical retry to the same client operation, such as a client-side trace. A failure followed by a classical connection from the same address is not enough: several clients can share an address.

## Platform notes

- **nginx.** In the [SSL module](https://nginx.org/en/docs/http/ngx_http_ssl_module.html), `$ssl_curve` is the negotiated group (nginx 1.21.5 or later, with OpenSSL 3.0 or later; otherwise it is empty), and `$ssl_curves` is the list of groups the client offered (1.11.7 or later, with OpenSSL 1.0.2 or later, and only for new sessions). `$ssl_early_data` marks TLS 1.3 early data sent before the handshake completed. Unknown groups appear in hexadecimal. `$ssl_session_reused` is `r` for a reused session and `.` otherwise, and `$ssl_protocol` is the protocol. The core module's `$connection` and `$connection_requests` identify the connection and count its requests; verify for your version. The [F5 NGINX post-quantum documentation](https://docs.f5.com/app-delivery/aws/quickstart/pqc/) gives a worked example; check it against your release.
- **Other terminators** (cloud load balancers, CDNs, HAProxy, Envoy). Find out from the product's documentation whether it logs the negotiated group per handshake. If it doesn't, say so: the question can't be answered from its logs. Verify for your product and version.
- Access logs count requests. Group requests into connections before counting handshakes.

## Output

A file in [`measurements/`](../templates/measurements/README.md) recording:
- the period, source, terminator and denominator;
- full and resumed handshakes by group name;
- the `unknown` share;
- the eligible-but-classical count, if offers were logged, by configuration period, with the preference in effect;
- the sequence check result, when fallback is the question: the number of possible, unverified fallback sequences, and what would confirm them;
- errors counted by reason;
- what suppression was applied.

It also produces an observed row in [`inventory.csv`](../templates/inventory.csv) that points to the measurement file.

## How to validate

- Outcome and resumption add up to the connections; full-handshake groups add up to the full handshakes; resumed handshakes are counted once.
- A log without the group field reports `unknown`, never zero.
- Searching the output for address patterns and the input's distinctive strings finds nothing.
- An unrecognized group value appears only as `unknown`.
- A malformed line appears only as a line number and a reason.
- No count below 5 appears in a client breakdown, and none can be worked out from totals or from earlier saved reports.
