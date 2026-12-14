# Prompt script: certificate inventory

Release 0.2.0 (December 2026)

## Purpose

Turn a certificate export or certificate store the person names into inventory rows. Each row records the key algorithm and size, the signature algorithm, issuer, expiry and where the certificate is used, so the plan can see which certificates and trust anchors depend on quantum-vulnerable signatures, and when each one is due for renewal anyway.

## What it reads and must never do

It reads only the export file, folder or certificate store the person names, on their own machine, and only public certificates.

It must never:
- read, export or print private keys, or ask for them;
- connect to any host. Hosts named in a certificate are recorded, not contacted;
- send the certificates or the results anywhere;
- change a certificate store.

Subject names and hostnames can be internal and sensitive: until storage and this AI tool are approved for them, use aliases in anything that leaves the person's machine.

## Inputs

- The export or store to read: for example a folder of PEM or DER files, a certificate manager's export (CSV or JSON), or an operating-system store.
- Where each certificate is used, if the export doesn't say: the service, endpoint or device.
- Today's date.

## Steps

```
for each certificate in the named input:
    parse it; if it can't be parsed: record (item number, reason) only, and continue
    subject key algorithm and size (for example RSA 2048, ECDSA P-256, ML-DSA-65)
    signature algorithm (for example sha256WithRSAEncryption, ecdsa-with-SHA384)
    issuer; whether it is a root, an intermediate or an end-entity certificate
    not-after date, and days to expiry
    names it covers (subject alternative names): record, don't contact
    where it is used, from the export or the person
classify each:
    crypto_function: signature for end-entity certificates; trust anchor for roots and intermediates
    quantum-vulnerable if the key or signature uses RSA, ECDSA, EdDSA or another classical public-key scheme
summarize locally: counts by key algorithm, signature algorithm and expiry year; private CAs and
    long-lived trust anchors listed separately, because they are the hardest to change
```

## Platform notes

- **OpenSSL.** `openssl x509 -in <file> -noout -text` prints full details, including the public key, signature algorithm, issuer and subject. `-subject`, `-issuer` and `-enddate` print single fields; `-noout` suppresses the encoded certificate. See the [x509 manual](https://docs.openssl.org/3.5/man1/openssl-x509/). Older versions may not recognize post-quantum algorithms by name; verify for your version.
- **Operating-system stores.** Windows (`certutil`), macOS (`security`) and Linux distributions each list and export public certificates. Their options and output differ; verify for your platform.
- **Certificate managers and cloud consoles** usually export inventories with key algorithm and expiry. Check which fields the export includes before trusting a missing value.
- Post-quantum certificates aren't yet part of the public web PKI (as of December 2026), so classical public certificates are expected. Private CAs, code signing and device identities are where the choice is the organization's own.

## Output

Rows for [`inventory.csv`](../templates/inventory.csv), one per certificate and use:
- `crypto_function`: `signature` or `trust anchor`;
- `protocol`: where it's used, for example `TLS server certificate` or `code signing`;
- `product_version`: issuer, key algorithm and size, signature algorithm;
- `authenticity_lifetime`: the not-after date, and for a trust anchor how long devices or clients will trust it;
- `evidence`: the export or store, read on a date; `evidence_basis`: `observed` (from the certificate itself), with confidence;
- `next_step`: for example "renew with the next certificate cycle" or "ask the CA about post-quantum roadmap".

A local summary goes in [`measurements/`](../templates/measurements/README.md) as aggregates.

## How to validate

- The number of rows matches the number of certificates in the named input, plus the parse errors listed.
- No private key material appears anywhere.
- No host was contacted.
- Key and signature algorithm are recorded separately.
- Trust anchors and private CAs are listed separately.
