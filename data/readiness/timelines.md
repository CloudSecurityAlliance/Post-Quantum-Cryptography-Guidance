# Vendor PQC timelines

When each vendor's products began supporting each aspect of post-quantum cryptography, from the dated records in [readiness.json](readiness.json). **Date is** says what the date means: a *release*, an *announcement*, a *validation*, or only the date of the *document* that mentions it. These are different facts: an announcement is not a shipped product. **Aspect** is derived from each record: *SDK or library* (a vendor's library, at any depth); for hardware, *math primitives*, *full algorithm*, *firmware or boot signing*, or *PQC, depth not stated* when the vendor does not say; for operating systems, *platform API*, *protocol*, *signed formats* or *PKI*. **(first)** marks the earliest current record of an aspect whose documented state is preview or later. Planned, unknown, not-supported and superseded records, and hardware or operating-system records whose depth is not stated, are listed but never marked first. When dates of different precision overlap (a year and a day in that year), every record that could be earliest is marked as one of several possible firsts. A *retrospective* date is one a later vendor document gives for an earlier event. **Layer** is the execution layer (L0–L4), `unknown` unless a source says. A gap means no dated record yet, not no support.

Working research, not independently tested or approved CSA guidance. Unknown is not a negative finding. Field definitions: [README](README.md).

<!-- BEGIN GENERATED: check_readiness.py -->
*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of 2026-12-31. Edit the JSON, not this page.*

### AMD

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025 | release | **Firmware or boot signing** (first) | AMD Versal Prime Series Gen 2 adaptive SoC 2VM3858 production devices | Signature | LMS | unknown | available | `amd-versal-prime-gen2-2vm3858-lms` |
| 2026 | document | PQC, depth not stated (hardware) | AMD EPYC 9006 Series server processors (6th Gen, 'Venice') 6th Gen EPYC (server) | Signature | LMS | unknown | available | `amd-epyc-9006-server-pqc` |
| 2026-05-27 | document | Firmware or boot signing | AMD Versal Prime Series Gen 2 adaptive SoC 2VM3558 production devices | Signature | LMS | unknown | available | `amd-versal-prime-gen2-2vm3558-lms` |
| 2026-11-09 | document | Firmware or boot signing | AMD Versal Premium Series Gen 2 adaptive SoCs, standard devices (not memory-on-package) Premium Gen 2 | Signature | ML-DSA, SLH-DSA, LMS | unknown | available | `amd-versal-premium-gen2-asym-boot` |
| 2026-11-10 | release | SDK or library | AMD AOCL-Cryptography 6.0.0 | Signature | ML-DSA | unknown | not supported | `amd-aocl-crypto-6.0.0-no-mldsa` |
| 2026-11-10 | announcement | Firmware or boot signing | AMD EPYC Embedded 9006 Series (SP7) 6th Gen EPYC Embedded | Signature | LMS | unknown | planned | `amd-epyc-embedded-9006-lms` |
| 2026-11-12 | announcement | Firmware or boot signing | AMD Versal AI Edge Series Gen 2 tamper-resistant devices (2VE3358TR, 2VE3558TR, 2VE3858TR) Versal AI Edge Gen 2 TR | Signature | ML-DSA, SLH-DSA | unknown | planned | `amd-versal-tr-mldsa-slhdsa` |

### Intel

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2023 | retrospective | **Firmware or boot signing** (first) | Intel Core Ultra Series 1 processors (client) Core Ultra Series 1 | Signature | not stated | unknown | available | `intel-core-ultra-s1-microcode-auth` |
| 2023-12-14 | release | **SDK or library** (first) | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2021.10 (XMSS verification only) | Signature | XMSS | unknown | preview | `intel-ippcp-2021.10-xmss-verify` |
| 2024 | retrospective | Firmware or boot signing | Intel Core Ultra 200V series processors Core Ultra 200V | Signature | not stated | unknown | available | `intel-core-ultra-200v-security-engine-fw` |
| 2024 | retrospective | Firmware or boot signing | Intel Xeon 6 processors with P-cores (server) Xeon 6 (P-core) | Signature | not stated | unknown | available | `intel-xeon6-pcore-microcode-auth` |
| 2024-05-31 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2021.12 (LMS verification only) | Signature | LMS | unknown | preview | `intel-ippcp-2021.12-lms-verify` |
| 2025-05-30 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.2.0 (XMSS signing added) | Signature | XMSS | unknown | preview | `intel-ippcp-1.2.0-xmss-sign` |
| 2025-10-01 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.3.0 | Key establishment | ML-KEM | unknown | preview | `intel-ippcp-1.3.0-mlkem` |
| 2026-02-25 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.4.0 (LMS signing added) | Signature | LMS | unknown | preview | `intel-ippcp-1.4.0-lms-sign` |
| 2026-02-25 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 1.4.0 | Signature | ML-DSA | unknown | preview | `intel-ippcp-1.4.0-mldsa` |
| 2026-10-01 | release | SDK or library | Intel Multi-Buffer Crypto for IPsec Library 3.0.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | L1 | available | `intel-ipsecmb-3.0.0-mldsa` |
| 2026-10-01 | release | SDK or library | Intel Multi-Buffer Crypto for IPsec Library 3.0.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | L1 | available | `intel-ipsecmb-3.0.0-mlkem` |
| 2026-11 | announcement | Math primitives (hardware) | Intel Xeon processors based on the Coral Rapids server microarchitecture (future) Coral Rapids | Signature | ML-DSA | L3 | planned | `intel-coral-rapids-vpmldsabflydq` |
| 2026-11-04 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2.4.0 | Signature | LMS, XMSS | unknown | available | `intel-ippcp-2.4.0-hashsig-ga` |
| 2026-11-04 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2.4.0 | Key establishment | ML-KEM | L1 | available | `intel-ippcp-2.4.0-kem-ga` |
| 2026-11-04 | release | SDK or library | Intel Cryptography Primitives Library (formerly IPP Cryptography) 2.4.0 | Signature | ML-DSA | L1 | available | `intel-ippcp-2.4.0-mldsa-ga` |

### Mozilla

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-09-26 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Mozilla Network Security Services (NSS) 3.105 | Key establishment | ML-KEM-768 | unknown | available | `nss-3.105-mlkem` |
| 2024-09-26 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Mozilla Network Security Services (NSS) 3.105 | Key establishment | mlkem768x25519 | unknown | available | `nss-3.105-tls` |

### OpenJDK

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-03-18 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | OpenJDK JDK 24 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `jdk-24-mldsa` |
| 2025-03-18 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | OpenJDK JDK 24 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | available | `jdk-24-mlkem` |

### OpenSSH

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2022-04-08 | release | **Protocol** (first) | OpenSSH 9.0 | Key establishment | sntrup761x25519-sha512@openssh.com | unknown | default | `openssh-9.0-sntrup` |
| 2024-09-19 | release | Protocol | OpenSSH 9.9 | Key establishment | mlkem768x25519-sha256 | unknown | default | `openssh-9.9-mlkem` |
| 2025-04-09 | release | Protocol | OpenSSH 10.0 | Key establishment | mlkem768x25519-sha256 | unknown | default | `openssh-10.0-mlkem-default` |

### OpenSSL

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-04-08 | release | **SDK or library** (one of 3 possible firsts; same date, or dates too coarse to order) | OpenSSL 3.5.0 | Key establishment | ML-KEM | unknown | available | `openssl-3.5-mlkem` |
| 2025-04-08 | release | **SDK or library** (one of 3 possible firsts; same date, or dates too coarse to order) | OpenSSL 3.5.0 | Signature | ML-DSA, SLH-DSA | unknown | available | `openssl-3.5-sig` |
| 2025-04-08 | release | **SDK or library** (one of 3 possible firsts; same date, or dates too coarse to order) | OpenSSL 3.5.0 | Key establishment | X25519MLKEM768 | unknown | default | `openssl-3.5-tls-default` |

### The Go Project

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-02-11 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | The Go Project Go standard library 1.24 | Key establishment | ML-KEM-768, ML-KEM-1024 | unknown | available | `go-1.24-mlkem` |
| 2025-02-11 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | The Go Project Go standard library 1.24 | Key establishment | X25519MLKEM768 | unknown | default | `go-1.24-tls-default` |

### Not yet dated

44 records have no `available_from` yet, so they are not placed on a timeline:

- AMD: `amd-aocl-crypto-other-pqc-unknown`
- Apple: `apple-17.4-imessage-pq3`, `apple-26-tls-hybrid`, `apple-26-ikev2`, `apple-26-cryptokit-mlkem`, `apple-26-cryptokit-mldsa`, `apple-macos-26-ssh`
- Canonical: `ubuntu-25.10-openssl-mlkem`, `ubuntu-25.10-openssl-sig`, `ubuntu-25.10-tls-default`, `ubuntu-25.10-ssh-default`, `ubuntu-26.04-tls-default`, `ubuntu-26.04-ssh-default`, `ubuntu-26.10-openssl4`
- Debian: `debian-13-openssl-kem`, `debian-13-openssl-sig`, `debian-13-ssh`, `debian-12-openssl`, `debian-12-ssh`
- Fedora Project: `fedora-43-tls-policy`, `fedora-43-gnutls-mldsa`, `fedora-48-openpgp-signing`
- Google: `android-17-keystore-mldsa`, `android-17-apk-signing`, `android-tls-unresolved`
- Intel: `intel-qat-pqc-role`
- Microsoft: `win11-24h2-25h2-tls-hybrid`, `win11-26h1-tls-hybrid`, `winserver2025-2026-07-tls-hybrid`, `winserver2025-2026-07-composite-api`, `win-2026-10-tls-mlkem`, `win-2026-10-tls-mldsa-auth`, `ms-adcs-mldsa`, `win-27h2-secure-boot`
- Open Quantum Safe: `liboqs-0.17-kem`, `liboqs-0.17-sig`
- Red Hat: `rhel-9.7-tls-optin`, `rhel-10.0-oqs-preview`, `rhel-10.1-openssl`, `rhel-10.1-tls-default`, `rhel-10.1-ssh-default`
- SUSE: `sles-16-openssl`, `sles-16-ssh-default`, `sles-16-tls`
<!-- END GENERATED -->
