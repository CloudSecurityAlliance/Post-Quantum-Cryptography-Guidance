# Vendor PQC timelines

When each vendor's products began supporting each aspect of post-quantum cryptography, from the dated records in [readiness.json](readiness.json). **Date is** says what the date means: a *release*, an *announcement*, a *validation*, or only the date of the *document* that mentions it. These are different facts: an announcement is not a shipped product. **Aspect** is derived from each record: *SDK or library* (a vendor's library, at any depth); for hardware, *math primitives*, *full algorithm* or *firmware or boot signing*; for operating systems, *platform API*, *protocol*, *signed formats* or *PKI*. **(first)** marks the earliest record of an aspect whose documented state is preview or later; planned and unknown records are listed but never marked first. A gap means no dated record yet, not no support.

Working research, not independently tested or approved CSA guidance. Unknown is not a negative finding. Field definitions: [README](README.md).

<!-- BEGIN GENERATED: check_readiness.py -->
*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of 2026-12-08. Edit the JSON, not this page.*

### AMD

| Date | Date is | Aspect | Product and release | Function | Algorithms | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-09-25 | validation | **Firmware or boot signing** (first) | AMD Versal AI Edge Series Gen 2 and Versal Prime Series Gen 2 (adaptive SoCs) Gen 2 BootROM (firmware 9.1 as validated) | Signature | LMS | available | `amd-versal-gen2-bootrom-lms` |
| 2024-10-11 | announcement | Firmware or boot signing | AMD Products integrating Caliptra (not named) 2026 and later product lineup | Not stated | not stated | planned | `amd-caliptra-plan` |
| 2026-08-25 | document | Full algorithm (hardware) | AMD Versal Premium Series Gen 2 (adaptive SoCs) Versal Premium Gen 2 | Not stated | ML-KEM, HQC, ML-DSA, NTRU-based signatures (as reported), LMS, XMSS | unknown | `amd-versal-premium-gen2-pqc-agility` |
| 2026-11-10 | announcement | Firmware or boot signing | AMD EPYC Embedded 9006 Series (SP7) 6th Gen EPYC Embedded | Signature | not stated | available | `amd-epyc-embedded-9006-fw-signing` |
| 2026-11-12 | announcement | Firmware or boot signing | AMD Versal AI Edge Series Gen 2 tamper-resistant devices (2VE3358TR, 2VE3558TR, 2VE3858TR) Versal AI Edge Gen 2 TR | Signature | ML-DSA, SLH-DSA | planned | `amd-versal-tr-mldsa-slhdsa` |

### Intel

| Date | Date is | Aspect | Product and release | Function | Algorithms | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2023 | document | **Firmware or boot signing** (first) | Intel Core Ultra Series 1 processors (client) Core Ultra Series 1 | Signature | not stated | available | `intel-core-ultra-s1-microcode-auth` |
| 2023-12-14 | release | **SDK or library** (first) | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2021.10 | Signature | XMSS | preview | `intel-ippcp-2021.10-xmss-verify` |
| 2024 | document | Firmware or boot signing | Intel Core Ultra 200V series processors Core Ultra 200V | Signature | not stated | available | `intel-core-ultra-200v-security-engine-fw` |
| 2024 | document | Firmware or boot signing | Intel Xeon 6 processors with P-cores (server) Xeon 6 (P-core) | Signature | not stated | available | `intel-xeon6-pcore-microcode-auth` |
| 2024-05-31 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2021.12 | Signature | LMS | preview | `intel-ippcp-2021.12-lms-verify` |
| 2025-05-30 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.2.0 | Signature | XMSS | preview | `intel-ippcp-1.2.0-xmss-sign` |
| 2025-10-01 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.3.0 | Key establishment | ML-KEM | preview | `intel-ippcp-1.3.0-mlkem` |
| 2026-02-25 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.4.0 | Signature | LMS | preview | `intel-ippcp-1.4.0-lms-sign` |
| 2026-02-25 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.4.0 | Signature | ML-DSA | preview | `intel-ippcp-1.4.0-mldsa` |
| 2026-10-01 | release | SDK or library | Intel Multi-Buffer Crypto for IPsec Library 3.0.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | available | `intel-ipsecmb-3.0.0-mldsa` |
| 2026-10-01 | release | SDK or library | Intel Multi-Buffer Crypto for IPsec Library 3.0.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | available | `intel-ipsecmb-3.0.0-mlkem` |
| 2026-11 | announcement | Math primitives (hardware) | Intel Xeon processors based on the Coral Rapids server microarchitecture (future) Coral Rapids | Signature | ML-DSA | planned | `intel-coral-rapids-vpmldsabflydq` |
| 2026-11-04 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2.4.0 | Key establishment | ML-KEM | available | `intel-ippcp-2.4.0-kem-ga` |
| 2026-11-04 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2.4.0 | Signature | ML-DSA, LMS, XMSS | available | `intel-ippcp-2.4.0-sig-ga` |

### Not yet dated

43 records have no `available_from` yet, so they are not placed on a timeline:

- AMD: `amd-epyc-9006-server-rot-pqc`, `amd-aocl-crypto-no-pqc-found`
- Apple: `apple-17.4-imessage-pq3`, `apple-26-tls-hybrid`, `apple-26-ikev2`, `apple-26-cryptokit-mlkem`, `apple-26-cryptokit-mldsa`, `apple-macos-26-ssh`
- Canonical: `ubuntu-25.10-openssl-mlkem`, `ubuntu-25.10-openssl-sig`, `ubuntu-25.10-tls-default`, `ubuntu-25.10-ssh-default`, `ubuntu-26.04-tls-default`, `ubuntu-26.04-ssh-default`, `ubuntu-26.10-openssl4`
- Debian: `debian-13-openssl-kem`, `debian-13-openssl-sig`, `debian-13-ssh`, `debian-12-openssl`, `debian-12-ssh`
- Fedora Project: `fedora-43-tls-policy`, `fedora-43-gnutls-mldsa`, `fedora-48-openpgp-signing`
- Google: `android-17-keystore-mldsa`, `android-17-apk-signing`, `android-tls-unresolved`
- Intel: `intel-qat-pqc-role`
- Microsoft: `win11-24h2-25h2-tls-hybrid`, `win11-26h1-tls-hybrid`, `winserver2025-2026-07-tls-hybrid`, `winserver2025-2026-07-composite-api`, `win-2026-10-tls-mlkem`, `win-2026-10-tls-mldsa-auth`, `ms-adcs-mldsa`, `win-27h2-secure-boot`
- Red Hat: `rhel-9.7-tls-optin`, `rhel-10.0-oqs-preview`, `rhel-10.1-openssl`, `rhel-10.1-tls-default`, `rhel-10.1-ssh-default`
- SUSE: `sles-16-openssl`, `sles-16-ssh-default`, `sles-16-tls`
<!-- END GENERATED -->
