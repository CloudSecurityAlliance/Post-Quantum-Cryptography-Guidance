# Prompt script: hybrid key-exchange canary runbook

Release 0.2.0 (December 2026)

## Purpose

Write a runbook for trying hybrid post-quantum key exchange on one TLS terminator: staging first, then a small share of production traffic (a canary), with a baseline, checks, stop conditions and rollback. The output is a document in the working files. Writing it changes nothing.

## What it reads and must never do

It reads only the configuration, versions and monitoring details the person names.

It must never:
- apply the change. Applying the runbook changes a live system, so the rule on changing systems governs each step: push back with what is missing, name the change process or its absence, and proceed only on the person's recorded override;
- treat approval for one stage as approval for the next. Staging and each production step are separate changes;
- read client data or raw logs into the conversation. Measurements follow the [observed handshake negotiation](observed-handshake-negotiation.md) privacy rules.

## Inputs

- The terminator (server, load balancer, CDN or proxy), its product, version and TLS library.
- The current key-exchange group configuration, saved exactly, for rollback.
- The client populations and paths: browsers, apps, partners, older devices, middleboxes (the firewalls and proxies between client and server).
- The existing, authorized client-side or representative path checks.
- The change process, or its absence.

## Steps

```
prerequisites:
    product, version and TLS library support the hybrid group (from documentation; verify for your version)
    save the exact current configuration for rollback
baseline, before any change, over a stated period:
    handshake failures at the terminator (failures never reach access logs; use error logs or terminator metrics)
    latency, negotiated groups (observed handshake negotiation)
    client-side or representative path checks
rollback test:
    restore the exact saved configuration in staging and confirm behavior matches the baseline
    success criterion stated in advance; the result is pending until a dated result is recorded
staging (its own approval):
    apply; test with modern, classical-only and older clients; compare with the baseline
production canary (its own approval; requires a dated rollback result):
    a small share of traffic; watch handshake failures, latency, and breakage from larger handshakes
    run client-side and path checks; list paths with no observation as untested
stop conditions (any one):
    handshake failures or latency beyond the stated threshold
    any client-side failure the server never saw (its cause left open)
    an unexpected classical-only population
on stop: roll back to the exact saved configuration; record what happened
widen: only with a new approval, after the checks pass; repeat for each step
```

## Platform notes

- A middlebox can drop a connection before the server sees it, so unchanged server-side failure counts don't prove nothing broke.
- Larger hybrid key shares can cause older middleboxes or clients to fail the handshake before any fallback.
- Group names and configuration syntax differ by product: nginx `ssl_ecdh_curve` ([SSL module](https://nginx.org/en/docs/http/ngx_http_ssl_module.html)), OpenSSL group lists ([SSL_CONF_cmd](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/)), and the documentation of each load balancer or CDN. Verify for your version.
- Rollback restores the exact previous configuration, not a default.

## Output

A runbook file in the working folder, with these sections:
- prerequisites;
- the saved configuration (where it is kept, not secrets);
- baseline (period, measures);
- rollback test (criterion, status, date);
- each stage, with its approval status;
- checks;
- stop conditions;
- untested paths.

Results go in [`measurements/`](../templates/measurements/README.md). Decisions and overrides go in [`decisions.md`](../templates/decisions.md).

## How to validate

- The baseline is recorded before any change.
- The rollback test is pending until a dated result exists, and production is blocked until then.
- Each stage has its own approval.
- The stop conditions include client-side failures.
- Paths with no observation are listed as untested.
- The runbook makes no claim that a step was executed unless the person reported it.
