# Prompt script: certificate inventory

Release 0.2.0 (December 2026)

## Purpose

Turn a certificate-only export, or a certificate store the person names, into inventory rows. Each row records:
- the subject key algorithm and size;
- the issuer's signature algorithm;
- the issuer and the expiry;
- how the certificate is used.

That shows the plan which certificates and CAs depend on quantum-vulnerable public-key cryptography, and when each is due for renewal anyway.

## What it reads and must never do

It reads only what the person identifies as certificate-only, on their own machine. That means, for example, `.crt` or `.cer` exports from a certificate manager, or a store operation that returns public certificate objects only.

It must never:
- open a file that might contain a private key. That includes `.key`, `.p12` and `.pfx` files, a `.pem` file not known to be certificate-only, and any file of uncertain type. Skip it unopened, and ask the person for a certificate-only export;
- read, export or print private keys, or ask for them;
- connect to any host. Names in a certificate are recorded, not contacted;
- send the certificates or results anywhere;
- change a certificate store.

Raw printed certificate details include names and extensions, so keep them local. Subject names and hostnames can be internal and sensitive. Until storage and this AI tool are approved for them, use aliases in anything that leaves the person's machine.

## Inputs

- The certificate-only export or store to read.
- How each certificate is used, if the export doesn't say: the service, endpoint, device or code signing, and who reported it.
- Which trust stores, if any, the person names as the relying parties' trust anchors.
- Today's date.

## Steps

```
for each item in the named input:
    parse it as a certificate; if it can't be parsed: record (item number, reason) only, and continue
    role, from basic constraints: CA or end entity; self-signed or not
    subject key: algorithm and size (for example RSA 2048, ECDSA P-256, ML-DSA-65)
    key usage and extended key usage (for example digitalSignature, keyEncipherment, keyCertSign,
        serverAuth, codeSigning)
    issuer's signature on this certificate: its algorithm (for example sha256WithRSAEncryption)
    issuer; not-after date and days to expiry
    names it covers (subject alternative names): record, don't contact
    use: from the export (documented, with its source) or from the person (assumed until confirmed,
        with who said it)
classify each:
    trust anchor only with evidence that a named relying party's trust store holds it
    crypto_function from key usage and the recorded use:
        CAs: certificate signing
        end entities: signature, key establishment, or both
        unknown if the input can't establish it
    quantum-vulnerable if the subject key or the issuer's signature uses RSA, ECDSA, EdDSA
        or another classical public-key scheme
summarize locally:
    counts by subject key algorithm, issuer signature algorithm and expiry year
    CAs and trust anchors listed separately, because they are the hardest to change
```

## Platform notes

- **OpenSSL.** `openssl x509 -in <file> -noout -text` prints full details, including the public key, signature algorithm, issuer, subject and extensions. `-subject`, `-issuer` and `-enddate` print single fields, and `-noout` suppresses the encoded certificate. See the [x509 manual](https://docs.openssl.org/3.5/man1/openssl-x509/). Older versions may not recognize post-quantum algorithms by name; verify for your version.
- **Operating-system stores.** Windows (`certutil`), macOS (`security`) and Linux distributions each list and export public certificates. Their options and output differ; verify for your platform.
- **Certificate managers and cloud consoles** usually export inventories that include key algorithm and expiry. Check which fields the export includes before trusting a missing value.
- **Who controls the choice.**
  - **Publicly trusted TLS certificates.** As of December 2026, conventional publicly trusted TLS certificates use classical algorithms, so classical public certificates are expected. Check the current root program policies.
  - **Private CAs.** The algorithm choice is most often the organization's own.
  - **Code signing and device identities.** Ask who controls issuance and who controls verification. Public code-signing requirements, and firmware that accepts only certain signers, can constrain the choice.

## Output

Rows for [`inventory.csv`](../templates/inventory.csv), one per certificate and use:
- `crypto_function`: certificate signing, signature, key establishment, trust anchor or `unknown`, as classified above.
- `protocol`: the use, for example `TLS server certificate` or `code signing`.
- `product_version`: the product or library the certificate is used with, if known; otherwise `unknown`. Certificate attributes don't go here.
- `evidence`: labelled certificate attributes (role, subject key, issuer signature algorithm, issuer, not-after), and the source (the export or store, read on a date).
- `evidence_basis`:
  - `observed` for the fields parsed from the certificate, scoped to the named input and date;
  - `documented` for a use taken from an export, with its source;
  - `assumed` for a use the person reported, until confirmed.

  Where a row mixes them, record the weakest basis that applies to the row's claim, and name each in `evidence`.
- `authenticity_lifetime`: from the use case, for example how long signed software must stay verifiable, or `unknown`. The not-after date is not that lifetime.
- `next_step`: for example "renew with the next certificate cycle" or "ask the CA about its post-quantum roadmap".

Example row (fictional):

```
0.2.0,C1,S4,intranet portal,web lead,web,staff portal,medium,unknown,unknown,signature,TLS server certificate,unknown,load balancer,staff browsers,internal CA,unknown,unknown,certificate export only,"certificate export read 2026-12-14: end entity; ECDSA P-256; issuer signature ecdsa-with-SHA256; issuer Example Internal CA; not-after 2027-06-30 (observed); use from the export (documented)",documented,medium,2026-12-14,,renew with the next certificate cycle,,2026-12-14
```

A local summary goes in [`measurements/`](../templates/measurements/README.md) as aggregates.

## How to validate

- Input items = certificates parsed + items that failed to parse. Failures are listed by number and reason only.
- Rows reconcile with the uses recorded for the parsed certificates. One certificate with two uses has two rows.
- No file that might hold a private key was opened, and no private key material appears anywhere.
- No host was contacted.
- The subject key and the issuer's signature algorithm are recorded separately.
- A trust anchor is claimed only with trust-store evidence. CAs and trust anchors are listed separately.
