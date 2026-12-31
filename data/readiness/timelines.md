# Vendor PQC timelines

When each vendor's products began supporting each aspect of post-quantum cryptography, from the dated records in [readiness.json](readiness.json). **Date is** says what the date means: a *release*, an *announcement*, a *validation*, or only the date of the *document* that mentions it. These are different facts: an announcement is not a shipped product. **Aspect** is derived from each record: *SDK or library* (a vendor's library, at any depth); for hardware, *math primitives*, *full algorithm*, *firmware or boot signing*, or *PQC, depth not stated* when the vendor does not say; for operating systems, *platform API*, *protocol*, *signed formats* or *PKI*. **(first)** marks the earliest current record of an aspect whose documented state is preview or later. Planned, unknown, not-supported and superseded records, and hardware or operating-system records whose depth is not stated, are listed but never marked first. When dates of different precision overlap (a year and a day in that year), every record that could be earliest is marked as one of several possible firsts. A *retrospective* date is one a later vendor document gives for an earlier event. **Layer** is the execution layer (L0–L4), `unknown` unless a source says. A gap means no dated record yet, not no support.

Working research, not independently tested or approved CSA guidance. Unknown is not a negative finding. Field definitions: [README](README.md).

<!-- BEGIN GENERATED: check_readiness.py -->
*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of 2026-12-31. Edit the JSON, not this page.*

### Amazon Web Services

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-09-17 | release | **SDK or library** (first) | Amazon Web Services AWS-LC 1.35.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | available | `aws-lc-1.35.0-mlkem` |
| 2024-09-19 | release | SDK or library | Amazon Web Services AWS-LC 1.35.1 | Key establishment | X25519MLKEM768, SecP256r1MLKEM768 | unknown | available | `aws-lc-1.35.1-tls` |
| 2024-12-10 | release | SDK or library | Amazon Web Services AWS-LC 1.41.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `aws-lc-1.41.0-mldsa` |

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

### Cloudflare

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-08-20 | release | **SDK or library** (first) | Cloudflare CIRCL 1.4.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | available | `circl-1.4.0-mlkem` |
| 2024-10-10 | release | SDK or library | Cloudflare CIRCL 1.5.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `circl-1.5.0-mldsa` |
| 2025-12-22 | release | SDK or library | Cloudflare CIRCL 1.6.2 | Signature | SLH-DSA | unknown | available | `circl-1.6.2-slhdsa` |

### Envoy project

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-10-13 | release | **Protocol** (one of 2 possible firsts; same date, or dates too coarse to order) | Envoy project Envoy (downstream: clients to Envoy) 1.40.0 | Key establishment | X25519MLKEM768 | unknown | default | `envoy-1.40-downstream-tls` |
| 2026-10-13 | release | **Protocol** (one of 2 possible firsts; same date, or dates too coarse to order) | Envoy project Envoy (upstream: Envoy to servers) 1.40.0 | Key establishment | X25519MLKEM768 | unknown | opt-in | `envoy-1.40-upstream-tls` |

### GnuTLS

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-11-05 | release | **SDK or library** (first) | GnuTLS 3.8.8 | Key establishment | X25519MLKEM768, SecP256r1MLKEM768 | unknown | preview | `gnutls-3.8.8-tls` |
| 2025-07-08 | release | SDK or library | GnuTLS 3.8.10 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `gnutls-3.8.10-mldsa-tls` |

### Google

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-05-23 | document | Protocol | Google Chrome (desktop) 124 to 130 | Key establishment | X25519Kyber768 | unknown | retired | `chrome-124-kyber` |
| 2024-11-12 | release | **Protocol** (first) | Google Chrome (desktop) 131 | Key establishment | X25519MLKEM768 | unknown | default | `chrome-131-mlkem` |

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

### Legion of the Bouncy Castle

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-10-30 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Legion of the Bouncy Castle Bouncy Castle Java 1.79 | Key establishment | ML-KEM | unknown | available | `bc-java-1.79-mlkem` |
| 2024-10-30 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Legion of the Bouncy Castle Bouncy Castle Java 1.79 | Signature | ML-DSA, SLH-DSA | unknown | available | `bc-java-1.79-sig` |
| 2024-12-01 | release | SDK or library | Legion of the Bouncy Castle Bouncy Castle C# 2.5.0 | Key establishment | ML-KEM | unknown | available | `bc-csharp-2.5.0-mlkem` |
| 2024-12-01 | release | SDK or library | Legion of the Bouncy Castle Bouncy Castle C# 2.5.0 | Signature | ML-DSA, SLH-DSA | unknown | available | `bc-csharp-2.5.0-sig` |
| 2025-06-04 | release | SDK or library | Legion of the Bouncy Castle Bouncy Castle Java 1.81 | Key establishment | X25519MLKEM768 | unknown | default | `bc-java-1.81-tls-default` |
| 2026-07-30 | release | SDK or library | Legion of the Bouncy Castle Bouncy Castle C# 2.7.0 | Key establishment | ML-KEM | unknown | available | `bc-csharp-2.7.0-tls` |
| 2026-11-11 | release | SDK or library | Legion of the Bouncy Castle Bouncy Castle Java 1.87 | Key establishment | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | unknown | default | `bc-java-1.87-tls-preferred` |

### Libreswan

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-08-13 | release | **Protocol** (first) | Libreswan 5.4 | Key establishment | ML-KEM-768 | unknown | opt-in | `libreswan-5.4-mlkem` |

### Microsoft

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-09-06 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Microsoft SymCrypt 103.5.0 | Key establishment | ML-KEM | unknown | available | `symcrypt-103.5.0-mlkem` |
| 2024-09-06 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Microsoft SymCrypt 103.5.0 | Signature | XMSS | unknown | available | `symcrypt-103.5.0-xmss` |
| 2024-11-23 | release | SDK or library | Microsoft SymCrypt 103.6.0 | Signature | LMS | unknown | available | `symcrypt-103.6.0-lms` |
| 2025-11-11 | release | SDK or library | Microsoft .NET 10.0 | Key establishment | ML-KEM | unknown | available | `dotnet-10-mlkem` |
| 2025-11-11 | release | SDK or library | Microsoft .NET 10.0 | Signature | ML-DSA, SLH-DSA | unknown | preview | `dotnet-10-sig` |

### Mozilla

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-09-26 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Mozilla Network Security Services (NSS) 3.105 | Key establishment | ML-KEM-768 | unknown | available | `nss-3.105-mlkem` |
| 2024-09-26 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | Mozilla Network Security Services (NSS) 3.105 | Key establishment | mlkem768x25519 | unknown | available | `nss-3.105-tls` |
| 2024-10-29 | release | **Protocol** (first) | Mozilla Firefox (desktop) 132 | Key establishment | mlkem768x25519 | unknown | default | `firefox-132-tls` |
| 2025-02-04 | release | Protocol | Mozilla Firefox (desktop) 135 | Key establishment | mlkem768x25519 | unknown | default | `firefox-135-http3` |
| 2025-11-11 | release | Protocol | Mozilla Firefox for Android 145 | Key establishment | mlkem768x25519 | unknown | default | `firefox-android-145-tls` |

### OpenJDK

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-03-18 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | OpenJDK JDK 24 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `jdk-24-mldsa` |
| 2025-03-18 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | OpenJDK JDK 24 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | available | `jdk-24-mlkem` |

### OpenJS Foundation

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-07-31 | release | **SDK or library** (first) | OpenJS Foundation Node.js 24.5.0 | Key establishment | X25519MLKEM768 | unknown | default | `node-24.5-tls-default` |
| 2025-08-14 | release | SDK or library | OpenJS Foundation Node.js 24.6.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `node-24.6-mldsa` |
| 2025-08-27 | release | SDK or library | OpenJS Foundation Node.js 24.7.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | preview | `node-24.7-mlkem` |
| 2026-08-03 | release | SDK or library | OpenJS Foundation Node.js 24.19.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | available | `node-24.19-mlkem` |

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

### PQ Code Package

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-06-04 | release | **SDK or library** (first) | PQ Code Package mlkem-native 1.0.0 | Key establishment | ML-KEM | unknown | available | `mlkem-native-1.0.0` |

### Python Software Foundation

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-06-10 | release | **SDK or library** (first) | Python 3.14.6 | Key establishment | X25519MLKEM768 | unknown | default | `python-3.14.6-tls-default` |
| 2026-09-30 | release | SDK or library | Python 3.13.16 | Key establishment | X25519MLKEM768 | unknown | default | `python-3.13.16-tls-default` |

### strongSwan

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-12-03 | release | **Protocol** (first) | strongSwan 6.0.0 | Key establishment | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | unknown | opt-in | `strongswan-6.0-mlkem` |
| 2026-12-07 | release | Protocol | strongSwan 6.2.0 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | available | `strongswan-6.2-mldsa` |

### The Go Project

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-02-11 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | The Go Project Go standard library 1.24 | Key establishment | ML-KEM-768, ML-KEM-1024 | unknown | available | `go-1.24-mlkem` |
| 2025-02-11 | release | **SDK or library** (one of 2 possible firsts; same date, or dates too coarse to order) | The Go Project Go standard library 1.24 | Key establishment | X25519MLKEM768 | unknown | default | `go-1.24-tls-default` |

### The rustls project

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2025-01-30 | release | **SDK or library** (first) | The rustls project rustls 0.23.22 | Key establishment | X25519MLKEM768 | unknown | default | `rustls-0.23.22-tls` |
| 2025-05-05 | release | SDK or library | The rustls project rustls 0.23.27 | Key establishment | X25519MLKEM768 | unknown | default | `rustls-0.23.27-tls-preferred` |
| 2026-09-07 | release | SDK or library | The rustls project rustls 0.23.44 | Signature | ML-DSA | unknown | default | `rustls-0.23.44-mldsa` |

### wolfSSL

| Date | Date is | Aspect | Product and release | Function | Algorithms | Layer | Documented state | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2024-10-24 | release | **SDK or library** (first) | wolfSSL 5.7.4 | Signature | ML-DSA-44, ML-DSA-65, ML-DSA-87 | unknown | preview | `wolfssl-5.7.4-mldsa` |
| 2026-03-18 | release | SDK or library | wolfSSL 5.9.0 | Signature | SLH-DSA | unknown | opt-in | `wolfssl-5.9.0-slhdsa` |
| 2026-04-08 | release | SDK or library | wolfSSL 5.9.1 | Key establishment | ML-KEM | unknown | default | `wolfssl-5.9.1-mlkem-default` |
| 2026-04-08 | release | SDK or library | wolfSSL 5.9.1 | Key establishment | SecP256r1MLKEM768, SecP384r1MLKEM1024 | unknown | default | `wolfssl-5.9.1-tls-default` |
| 2026-04-08 | release | SDK or library | wolfSSL 5.9.1 | Key establishment | X25519MLKEM768 | unknown | opt-in | `wolfssl-5.9.1-tls-x25519` |

### Not yet dated

54 records have no `available_from` yet, so they are not placed on a timeline:

- AMD: `amd-aocl-crypto-other-pqc-unknown`
- Apache Software Foundation: `httpd-openssl35-tls`
- Apple: `apple-17.4-imessage-pq3`, `apple-26-tls-hybrid`, `apple-26-ikev2`, `apple-26-cryptokit-mlkem`, `apple-26-cryptokit-mldsa`, `apple-macos-26-ssh`
- Canonical: `ubuntu-25.10-openssl-mlkem`, `ubuntu-25.10-openssl-sig`, `ubuntu-25.10-tls-default`, `ubuntu-25.10-ssh-default`, `ubuntu-26.04-tls-default`, `ubuntu-26.04-ssh-default`, `ubuntu-26.10-openssl4`
- Debian: `debian-13-openssl-kem`, `debian-13-openssl-sig`, `debian-13-ssh`, `debian-12-openssl`, `debian-12-ssh`
- Fedora Project: `fedora-43-tls-policy`, `fedora-43-gnutls-mldsa`, `fedora-48-openpgp-signing`
- Google: `android-17-keystore-mldsa`, `android-17-apk-signing`, `android-tls-unresolved`, `boringssl-main-mlkem`, `boringssl-main-sig`, `boringssl-main-tls`
- HAProxy: `haproxy-openssl35-tls`
- Intel: `intel-qat-pqc-role`
- Microsoft: `win11-24h2-25h2-tls-hybrid`, `win11-26h1-tls-hybrid`, `winserver2025-2026-07-tls-hybrid`, `winserver2025-2026-07-composite-api`, `win-2026-10-tls-mlkem`, `win-2026-10-tls-mldsa-auth`, `ms-adcs-mldsa`, `win-27h2-secure-boot`, `symcrypt-103.7.0-mldsa`, `edge-147-tls`
- nginx: `nginx-openssl35-tls`
- Open Quantum Safe: `liboqs-0.17-kem`, `liboqs-0.17-sig`
- OpenVPN: `openvpn-openssl35-tls`
- Red Hat: `rhel-9.7-tls-optin`, `rhel-10.0-oqs-preview`, `rhel-10.1-openssl`, `rhel-10.1-tls-default`, `rhel-10.1-ssh-default`
- SUSE: `sles-16-openssl`, `sles-16-ssh-default`, `sles-16-tls`
- WireGuard: `wireguard-protocol-pqc`
<!-- END GENERATED -->
