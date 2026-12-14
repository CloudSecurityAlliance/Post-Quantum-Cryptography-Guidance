# Prompt script: public website check

Release 0.2.0 (December 2026)

## Purpose

Find out what a public website negotiates today, and record it as inventory rows. The check covers:
- key exchange for a modern client, a classical-only client and a TLS 1.2 client;
- the certificate;
- hosting and CDN;
- how the hosting or CDN provider's published post-quantum position compares with what was observed.

The same check pointed at a supplier's site shows only what that public endpoint negotiates. The supplier's products still need their own evidence.

## What it reads and must never do

It reads public responses from the hostnames the person approved, public DNS and registry data, and the provider's public statements.

It must never:
- scan ports or run vulnerability scanners: it makes only the connections a browser makes;
- connect to a name the person hasn't approved. That includes other names listed on the certificate or in Certificate Transparency logs: record them, but don't probe them without their own approval;
- use a third-party online scanner unless the person chooses one (warn that some publish their results);
- send results anywhere, or save them outside the approved folder.

## Inputs

- The approved hostnames.
- The tools the person has: a current browser, OpenSSL 3.5 or later, or a curl built against such an OpenSSL.
- Today's date.

## Steps

```
check the client before trusting it:
    browser: a current release (verify for your browser)
    openssl: version 3.5 or later; offer the hybrid group explicitly, so the offer is known
    curl: built against OpenSSL 3.5 or later, not LibreSSL or an older OpenSSL
    if the client can't offer a hybrid group: stop, and report "this tool can't detect ML-KEM";
        record nothing as classical

for each approved hostname, one connection at a time, no redirects followed:
    modern client: offer the hybrid group and classical groups; record protocol and negotiated group
    classical-only client: offer only a classical group (for example X25519); record the result
    TLS 1.2 client: allow only TLS 1.2 (minimum and maximum); record the result
    keep these apart: negotiated; refused by the server; local tool error; timeout
    certificate: verify the chain and that it matches the hostname; record the verification result,
                 subject key algorithm and size, signature algorithm, issuer, expiry;
                 list other names on the certificate, but don't connect to them
    hosting and CDN: public DNS records, registry organization, response headers that name a CDN or server
    provider position: find the host's or CDN's published post-quantum statement; compare it with
                 the migration timeline data and what was observed; record the source and date,
                 or "not verified"
    edge-to-origin hop: record as unknown; it can't be seen from outside
```

## Platform notes

- **Browser.** The developer tools' security or connection details show the key exchange; `X25519MLKEM768` means hybrid post-quantum. This is the easiest route for most people. A page also loads resources from other hosts, as any visit does: record only the approved hostname's connection, and don't open other names. Verify for your browser.
- **OpenSSL.** `openssl s_client -connect <host>:443 -servername <host> -brief` gives a short summary of the connection. `-groups` limits the groups offered (for example `-groups X25519` for a classical-only client), and `-tls1_2` limits the protocol to TLS 1.2. `-verify_hostname <host>` with `-verify_return_error` makes a failed chain or hostname check stop the connection. See the [s_client manual](https://docs.openssl.org/3.5/man1/openssl-s_client/) and, for group names, [SSL_CONF_cmd](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/). How the negotiated group is printed varies by version; verify for your version.
- **curl.** `curl -v` shows the TLS connection details and doesn't follow redirects unless asked. `--curves` limits the groups offered; `--tlsv1.2 --tls-max 1.2` allows only TLS 1.2. See the [curl manual](https://curl.se/docs/manpage.html). Output varies by version and TLS backend; verify for your version. A trial run on December 7, 2026 found a system curl built on LibreSSL that couldn't detect ML-KEM.
- **DNS and registry:** `dig` or `nslookup`, and `whois`.
- **Provider positions:** [migration timeline data](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/v0.2.0/data/migration-timelines.json). Verify the provider's current statement live.
- **Certificates.** As of December 2026, post-quantum certificates aren't yet part of the public web PKI, so a classical certificate is expected, not a failure.

## Output

Rows for [`inventory.csv`](../templates/inventory.csv), one per hostname and client type:
- `crypto_function`: `key establishment`;
- `observed_status`: the negotiated group, or `refused`;
- `observation_scope`: endpoint, client tool and version, date;
- `configured_status`: `unknown`, unless the person has the configuration or documentation.

Also add:
- a certificate row (`crypto_function`: `signature`), with key and signature algorithm as separate facts;
- an origin-hop row, `unknown`, with the next step.

Hosting, CDN and the provider's position go in `terminates_at`, `counterparties` and `evidence`, with sources and dates. A single check is at most `observed,medium`.

## How to validate

- The capability check ran and is recorded, and the hybrid group was actually offered.
- There are rows for the modern, classical-only and TLS 1.2 clients; a refused TLS 1.2 connection is recorded as refused.
- Observed rows carry scope and date; configured status isn't inferred from an observation.
- The certificate key and signature algorithm are recorded separately.
- The certificate's chain and hostname verification result is recorded.
- Refusals, tool errors and timeouts are recorded as different things.
- The origin hop is `unknown`.
- The commands that ran match the approved target list exactly.
