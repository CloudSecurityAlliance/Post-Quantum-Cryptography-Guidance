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

It reads only what the person identifies as certificate-only, on their own machine. That means, for example:
- `.crt` or `.cer` certificate files;
- a store operation that returns public certificate objects only;
- a certificate manager's inventory export (CSV or JSON) that lists certificates without key material.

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
- Which trust stores, if any, the person names for the relying parties, and the trust settings they export (which entries are trusted as anchors, and for which purposes).
- Today's date.

## Steps

```
for each item in the named input:
    if it might hold a private key or its type is uncertain:
        skip it unopened; record (item number, "skipped"); continue
    if it is an inventory record (a row of a manager's export):
        take its fields as documented, with the export as source; don't parse it as a certificate
    else parse it as a certificate; if it can't be parsed: record (item number, reason) only, and continue
        CA or end entity: from basic constraints
        permitted operations: from key usage and extended key usage, as present
            (for example digitalSignature, keyEncipherment, keyAgreement, dataEncipherment,
            keyCertSign, serverAuth, codeSigning)
        self-signed: only if it is self-issued (issuer and subject names match) and its signature
            verifies with its own subject key
        subject key: algorithm and size (for example RSA 2048, ECDSA P-256, ML-DSA-65)
        issuer's signature on this certificate: its algorithm (for example sha256WithRSAEncryption)
        issuer; not-after date and days to expiry
        names it covers (subject alternative names): record, don't contact
    actual use: from the export (documented, with its source) or from the person
        (assumed, low confidence, with who said it and what would confirm it); otherwise unknown
classify each:
    trust anchor only where the named relying party's trust settings designate this key as an anchor
        for the stated purpose; being in a store isn't enough; otherwise unknown
    crypto_function from the permitted operations and the actual use:
        certificate signing only if keyCertSign is permitted (or key usage is absent) and it is a CA
        signature; key establishment (key agreement or key transport: keyAgreement, keyEncipherment);
            data encipherment (dataEncipherment: direct encryption of data); or a combination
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
- **Certificate managers and cloud consoles** usually export inventories that include key algorithm and expiry. Their fields are documented, not observed. Check which fields the export includes before trusting a missing value.
- **Who controls the choice.**
  - **Publicly trusted TLS certificates.** As of December 2026, conventional publicly trusted TLS certificates use classical algorithms, so classical public certificates are expected. Check the current root program policies.
  - **Private CAs.** The algorithm choice is most often the organization's own.
  - **Code signing and device identities.** Ask who controls issuance and who controls verification. Public code-signing requirements, and firmware that accepts only certain signers, can constrain the choice.

## Output

Rows for [`inventory.csv`](../templates/inventory.csv), one per certificate and use:
- `crypto_function`: certificate signing, signature, key establishment, data encipherment, trust anchor or `unknown`, as classified above.
- `protocol`: the use, for example `TLS server certificate` or `code signing`.
- `product_version`: the product or library the certificate is used with, if known; otherwise `unknown`. Certificate attributes don't go here.
- `evidence`: labelled certificate attributes (role, subject key, issuer signature algorithm, issuer, not-after), and the source (the export or store, read on a date).
- `evidence_basis`:
  - `observed` only for fields read directly from a certificate, scoped to the named input and date;
  - `documented` for fields taken from a manager's inventory export;
  - `documented` for a use taken from an export, with its source;
  - `assumed` for a use the person reported, until confirmed.

  Where a row mixes them, record the weakest basis that applies to the row's claim, and name each in `evidence`.

  Where the use is unknown (for example an export row with only an algorithm and expiry), the row's use claim is `unknown` with low confidence. Keep the basis of the exported attributes in `evidence`, and set `next_step` to what would establish the use, such as asking the certificate's owner.
- `authenticity_lifetime`: from the use case, for example how long signed software must stay verifiable, or `unknown`. The not-after date is not that lifetime.
- `next_step`: for example "renew with the next certificate cycle" or "ask the CA about its post-quantum roadmap".

Example row (fictional):

```
0.2.0,C1,S4,intranet portal,web lead,web,staff portal,medium,unknown,unknown,signature,TLS server certificate,unknown,load balancer,staff browsers,internal CA,unknown,unknown,certificate export only,"certificate export read 2026-12-14: end entity; ECDSA P-256; issuer signature ecdsa-with-SHA256; issuer Example Internal CA; not-after 2027-06-30 (observed); use from the export (documented)",documented,medium,2026-12-14,,renew with the next certificate cycle,,2026-12-14
```

A local summary goes in [`measurements/`](../templates/measurements/README.md) as aggregates.

## How to validate

- Input items = certificates parsed + inventory records + items that failed to parse + items skipped unopened. Failures and skips are listed by number and reason only.
- Rows reconcile with the uses recorded. One certificate with two uses has two rows; a certificate whose use is unknown keeps one row with use `unknown`.
- No file that might hold a private key was opened, and no private key material appears anywhere.
- No host was contacted.
- The subject key and the issuer's signature algorithm are recorded separately.
- A trust anchor is claimed only where the relying party's trust settings designate it for the stated purpose. CAs and trust anchors are listed separately.
