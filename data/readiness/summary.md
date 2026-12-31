# Does the software you run support post-quantum cryptography?

**Start here.** For each product: the earliest release we have a record for, where the support reaches, and whether it is on by default. Details, conditions and every source are in the tables for [operating systems](operating-systems.md), [applications](applications.md) and [libraries](libraries.md).

How to read it:

- **Where** matters most. *TLS* or *SSH* means the protocol can negotiate it. *Library or API* means software can call it, which does not show that any product does.
- **Earliest recorded** is the earliest release with a record here, not proof that earlier releases lack support. A preview is shown only when no supported release is recorded. A few dates are when a document mentioned the support rather than when it shipped; the detail tables say which. Different release lines, such as RHEL 9 and 10, can differ, so check your own release in the detail table.
- **On by default** gives the earliest release recorded that way. It can still depend on the peer, the TLS version, a system policy or your configuration.
- **FIPS 140-3 certificates** cover one build of one cryptographic module, not the whole product. "None recorded" means we linked none, not that none exists. NIST data as of 2026-12-09; see [validations](../validations/README.md).
- **A missing product means we have no record**, not that it lacks support.

Working research from vendor documents and source code; not tested on running systems and not approved CSA guidance.

<!-- BEGIN GENERATED: check_readiness.py -->
*Generated from [readiness.json](readiness.json) by `check_readiness.py`, as of 2026-12-31. Edit the JSON, not this page.*

## Operating systems

| Product | For | Where | Earliest recorded | On by default | Methods | FIPS 140-3 certificates | Sources | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Active Directory Certificate Services | Signature | certificates | Windows Server 2025 (2026-05): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Microsoft](<https://learn.microsoft.com/windows-server/identity/ad-cs/post-quantum-cryptography-overview>) | 2026-12-31 |
| AlmaLinux OS | Key establishment | TLS | 9.7 (2025-11-17): opt-in | 10.1 (2025-11-24): default | ML-KEM | none recorded | [AlmaLinux](<https://wiki.almalinux.org/release-notes/9.7.html>); [AlmaLinux](<https://wiki.almalinux.org/release-notes/10.1.html>) | 2026-12-31 |
| Alpine Linux | Key establishment | SSH | 3.22 (2025-05-30): default | from that release | mlkem768x25519-sha256 | none recorded | [Alpine Linux](<https://gitlab.alpinelinux.org/alpine/aports/-/raw/v3.22.0/main/openssh/APKBUILD>) | 2026-12-31 |
| Alpine Linux | Key establishment | TLS | 3.22 (2025-05-30): default | from that release | X25519MLKEM768 | none recorded | [Alpine Linux](<https://gitlab.alpinelinux.org/alpine/aports/-/raw/v3.22.0/main/openssl/APKBUILD>) | 2026-12-31 |
| Amazon Linux 2023 | Key establishment | TLS | AL2023.12 or later (2026-06-23): opt-in | none recorded | ML-KEM | none recorded | [Amazon Web Services](<https://docs.aws.amazon.com/linux/al2023/ug/crypto-policies-pq.html>) | 2026-12-31 |
| Amazon Linux 2023 | Signature | library or API | AL2023.12 or later (2026-06-23): opt-in | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Amazon Web Services](<https://docs.aws.amazon.com/linux/al2023/ug/crypto-policies-pq.html>) | 2026-12-31 |
| Android | Key establishment | TLS | 17 (API 37) (2026-06-16): opt-in | none recorded | X25519MLKEM768 | none recorded | [Google](<https://android.googlesource.com/platform/external/boringssl/+/refs/heads/android17-release/src/ssl/ssl_key_share.cc>) | 2026-12-31 |
| Android | Signature | library or API | 17 (API 37) (2026-06-16): available | none recorded | ML-DSA-65, ML-DSA-87 | none recorded | [Google](<https://android-developers.googleblog.com/2026/06/Android-17.html>) | 2026-12-31 |
| Android | Signature | signed formats | 17 (API 37) (2026-06-16): available | none recorded | ML-DSA | none recorded | [Google](<https://android-developers.googleblog.com/2026/06/Android-17.html>) | 2026-12-31 |
| Debian | Key establishment | library or API | 13 (trixie) (2025-08-09): available | none recorded | ML-KEM | none recorded | [Debian](<https://www.debian.org/releases/trixie/release-notes/whats-new.en.html?pubDate=20250809>) | 2026-12-31 |
| Debian | Key establishment | SSH | 13 (trixie) (2025-08-09): default | from that release | mlkem768x25519-sha256 | none recorded | [Debian](<https://www.debian.org/releases/trixie/release-notes/whats-new.en.html?pubDate=20250809>) | 2026-12-31 |
| Debian | Key establishment | SSH | 12 (bookworm) (2023-06-10): default | from that release | sntrup761x25519-sha512@openssh.com (not a NIST standard) | none recorded | [Debian](<https://www.debian.org/releases/trixie/release-notes/whats-new.en.html?pubDate=20250809>) | 2026-12-31 |
| Debian | Key establishment | TLS | 13 (trixie) (2025-08-09): default | from that release | X25519MLKEM768 | none recorded | [Debian](<https://sources.debian.org/data/main/o/openssl/3.5.9-1~deb13u1/ssl/t1_lib.c>) | 2026-12-31 |
| Debian | Signature | library or API | 13 (trixie) (2025-08-09): available | none recorded | ML-DSA, SLH-DSA | none recorded | [Debian](<https://www.debian.org/releases/trixie/release-notes/whats-new.en.html?pubDate=20250809>) | 2026-12-31 |
| Fedora | Key establishment | TLS | 43 (2025-10-28): default | from that release | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | none recorded | [Fedora Project](<https://packages.fedoraproject.org/pkgs/crypto-policies/crypto-policies/fedora-43.html>) | 2026-12-31 |
| Fedora | Signature | library or API | 43 (2025-10-28): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Fedora Project](<https://packages.fedoraproject.org/pkgs/crypto-policies/crypto-policies/fedora-43.html>) | 2026-12-31 |
| FreeBSD | Key establishment | SSH | 14.3 (2025-06-10): default | from that release | sntrup761x25519-sha512, mlkem768x25519-sha256 | none recorded | [FreeBSD](<https://raw.githubusercontent.com/freebsd/freebsd-src/release/14.3.0/crypto/openssh/myproposal.h>) | 2026-12-31 |
| FreeBSD | Key establishment | TLS | 15.0 (2025-12-02): default | from that release | X25519MLKEM768 | none recorded | [FreeBSD](<https://raw.githubusercontent.com/freebsd/freebsd-src/release/15.0.0/crypto/openssl/ssl/t1_lib.c>) | 2026-12-31 |
| iOS, iPadOS, macOS, tvOS, watchOS | Key establishment | library or API | 26 (2025-09-15): available | none recorded | ML-KEM-768, ML-KEM-1024 | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| iOS, iPadOS, macOS, tvOS, watchOS | Key establishment | TLS | 26 (2025-09-15): default | from that release | X25519MLKEM768 | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| iOS, iPadOS, macOS, tvOS, watchOS | Not stated | IKEv2 | 26 (2025-09-15): available | none recorded | not named | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| iOS, iPadOS, macOS, tvOS, watchOS | Signature | library or API | 26 (2025-09-15): available | none recorded | ML-DSA-65, ML-DSA-87 | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| iOS, iPadOS, macOS, watchOS | Not stated | iMessage PQ3 | iOS/iPadOS 17.4, macOS 14.4, watchOS 10.4 (2024-03): available | none recorded | not named | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| iOS, watchOS | Key establishment | iPhone to Apple Watch link | 26 (2025-09-15): available | none recorded | ML-KEM | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| macOS | Key establishment | SSH | 26 (2025-09-15): available | none recorded | not named | none recorded | [Apple](<https://support.apple.com/guide/security/quantum-secure-cryptography-apple-devices-secc7c82e533/web>) | 2026-12-31 |
| Oracle Linux | Key establishment | TLS | 10.1 (not dated): default | from that release | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | none recorded | [Oracle](<https://docs.oracle.com/en/operating-systems/oracle-linux/10/relnotes10.1/ol10-features-Security.html>) | 2026-12-31 |
| Oracle Linux | Signature | TLS | 10.1 (not dated): default | from that release | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Oracle](<https://docs.oracle.com/en/operating-systems/oracle-linux/10/relnotes10.1/ol10-features-Security.html>) | 2026-12-31 |
| Red Hat Enterprise Linux | Key establishment | SSH | 10.1+ (2025-11-11): default | from that release | mlkem768x25519-sha256 | none recorded | [Red Hat](<https://access.redhat.com/security/pqc/rhel>) | 2026-12-31 |
| Red Hat Enterprise Linux | Key establishment | TLS | 9.7+ (2025-11-11): opt-in; 10.1+ (2025-11-11): default | 10.1+ (2025-11-11): default | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | none recorded | [Red Hat](<https://access.redhat.com/kb/7139604>); [Red Hat](<https://access.redhat.com/security/pqc/rhel>) | 2026-12-31 |
| Red Hat Enterprise Linux | Not stated | library or API | 10.1+ (2025-11-11): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024, ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Red Hat](<https://access.redhat.com/security/pqc/rhel>) | 2026-12-31 |
| Red Hat Enterprise Linux | Not stated | library or API | 10.0 (2025-05-20): preview | none recorded | not named | none recorded | [Red Hat](<https://access.redhat.com/kb/7119430>) | 2026-12-31 |
| Rocky Linux | Not stated | not stated | 10.1 (2025-11-25): default | from that release | not named | none recorded | [Rocky Linux](<https://rockylinux.org/news/rocky-linux-10-1-ga-release>) | 2026-12-31 |
| SUSE Linux Enterprise Server | Key establishment | SSH | 16.0 (2026-07-21): default | from that release | mlkem768x25519-sha256, sntrup761x25519-sha512 | none recorded | [SUSE](<https://documentation.suse.com/releasenotes/sles/html/releasenotes_sles_16.0/index.html>) | 2026-12-31 |
| SUSE Linux Enterprise Server | Not stated | library or API | 16.0 (not dated): available | none recorded | ML-KEM, ML-DSA | none recorded | [SUSE](<https://www.suse.com/blog/what-is-new-in-suse-linux-enterprise-server-16-0/>) | 2026-12-31 |
| Ubuntu | Key establishment | library or API | 25.10 (2025-10-09): available | none recorded | ML-KEM | none recorded | [Canonical](<https://ubuntu.com/blog/ubuntu-25-10-security-updates>) | 2026-12-31 |
| Ubuntu | Key establishment | SSH | 25.10 (2025-10-09): default | from that release | mlkem768x25519-sha256 | none recorded | [Canonical](<https://ubuntu.com/blog/ubuntu-25-10-security-updates>) | 2026-12-31 |
| Ubuntu | Key establishment | SSH | 22.04 LTS (2022-04-21): default | from that release | sntrup761x25519-sha512@openssh.com (not a NIST standard) | none recorded | [OpenSSH](<https://raw.githubusercontent.com/openssh/openssh-portable/V_8_9_P1/myproposal.h>) | 2026-12-31 |
| Ubuntu | Key establishment | TLS | 25.10 (2025-10-09): default | from that release | ML-KEM | none recorded | [Canonical](<https://ubuntu.com/blog/ubuntu-25-10-security-updates>) | 2026-12-31 |
| Ubuntu | Signature | library or API | 25.10 (2025-10-09): available | none recorded | ML-DSA, SLH-DSA | none recorded | [Canonical](<https://ubuntu.com/blog/ubuntu-25-10-security-updates>) | 2026-12-31 |
| Windows 11 | Key establishment | TLS | 24H2/25H2 (2026-05-26): opt-in | none recorded | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/new-windows-features-to-secure-today%E2%80%99s-data-in-a-post-quantum-world/4523370>) | 2026-12-31 |
| Windows 11 | Not stated | library or API | 24H2/25H2 (2026-06-23): available; 26H1 (2026-06-23): available | none recorded | ML-KEM, ML-DSA | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/new-windows-features-to-secure-today%E2%80%99s-data-in-a-post-quantum-world/4523370>) | 2026-12-31 |
| Windows 11, Windows Server | Key establishment | TLS | October 2026 security update (2026-10): opt-in | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/preparing-for-a-post-quantum-future-with-tls-in-windows/4572619>) | 2026-12-31 |
| Windows 11, Windows Server | Signature | TLS | October 2026 security update (2026-10): available | none recorded | ML-DSA | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/preparing-for-a-post-quantum-future-with-tls-in-windows/4572619>) | 2026-12-31 |
| Windows Server | Key establishment | TLS | 2025 (2026-07-14): opt-in | none recorded | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/new-windows-features-to-secure-today%E2%80%99s-data-in-a-post-quantum-world/4523370>) | 2026-12-31 |
| Windows Server | Not stated | library or API | 2025 (2026-07-14): available | none recorded | ML-KEM, ML-DSA | none recorded | [Microsoft](<https://techcommunity.microsoft.com/blog/microsoft-security-blog/new-windows-features-to-secure-today%E2%80%99s-data-in-a-post-quantum-world/4523370>) | 2026-12-31 |

Recorded as planned, not supported, retired or unknown:

- Android 16, up to QPR2, key establishment, TLS: unknown
- Debian 12 (bookworm), not stated, library or API: unknown
- Fedora 48 (proposed), signature, signed formats: planned
- SUSE Linux Enterprise Server 16.0, key establishment, TLS: unknown
- Ubuntu 22.04 LTS, not stated, library or API: unknown
- Ubuntu 24.04 LTS, not stated, library or API: unknown
- Windows devices Windows feature update planned for 2027, signature, signed formats: planned

## Applications and servers

| Product | For | Where | Earliest recorded | On by default | Methods | FIPS 140-3 certificates | Sources | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Apache HTTP Server | Key establishment | TLS | 2.4.68 with OpenSSL 3.5 or later (not dated): default | from that release | X25519MLKEM768 | none recorded | [Apache Software Foundation](<https://github.com/apache/httpd/blob/2.4.68/modules/ssl/ssl_engine_init.c>) | 2026-12-31 |
| Chrome (desktop) | Key establishment | TLS | 131 (2024-11-12): default | from that release | X25519MLKEM768 | none recorded | [Google](<https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html>) | 2026-12-31 |
| Edge | Key establishment | TLS | 147 (not dated): default | from that release | not named | none recorded | [Microsoft](<https://learn.microsoft.com/en-us/deployedge/microsoft-edge-browser-policies/postquantumkeyagreementenabled>) | 2026-12-31 |
| Envoy (downstream: clients to Envoy) | Key establishment | TLS | 1.40.0 (2026-10-13): default | from that release | X25519MLKEM768 | none recorded | [Envoy project](<https://github.com/envoyproxy/envoy/blob/v1.40.2/changelogs/1.40.0.yaml>) | 2026-12-31 |
| Envoy (upstream: Envoy to servers) | Key establishment | TLS | 1.40.0 (2026-10-13): opt-in | none recorded | X25519MLKEM768 | none recorded | [Envoy project](<https://github.com/envoyproxy/envoy/blob/v1.40.2/changelogs/1.40.0.yaml>) | 2026-12-31 |
| Firefox (desktop) | Key establishment | QUIC (TLS 1.3) | 135 (2025-02-04): default | from that release | mlkem768x25519 | none recorded | [Mozilla](<https://www.firefox.com/en-US/firefox/135.0/releasenotes/>) | 2026-12-31 |
| Firefox (desktop) | Key establishment | TLS | 132 (2024-10-29): default | from that release | mlkem768x25519 | none recorded | [Mozilla](<https://www.firefox.com/en-US/firefox/132.0/releasenotes/>) | 2026-12-31 |
| Firefox for Android | Key establishment | TLS | 145 (2025-11-11): default | from that release | mlkem768x25519 | none recorded | [Mozilla](<https://www.firefox.com/en-US/firefox/android/145.0/releasenotes/>) | 2026-12-31 |
| HAProxy | Key establishment | TLS | 3.5.0 with OpenSSL 3.5 or later (not dated): default | from that release | X25519MLKEM768 | none recorded | [HAProxy](<https://github.com/haproxy/haproxy/blob/v3.5.0/src/ssl_sock.c>) | 2026-12-31 |
| Libreswan | Key establishment | IKEv2 | 5.4 (2026-08-13): opt-in | none recorded | ML-KEM-768 | none recorded | [Libreswan](<https://github.com/libreswan/libreswan/blob/v5.4.2/CHANGES>) | 2026-12-31 |
| nginx | Key establishment | TLS | 1.31.11 with OpenSSL 3.5 or later (not dated): default | from that release | X25519MLKEM768 | none recorded | [nginx](<https://nginx.org/en/docs/http/ngx_http_ssl_module.html>) | 2026-12-31 |
| OpenSSH | Key establishment | SSH | 9.9 (2024-09-19): default | from that release | mlkem768x25519-sha256 | none recorded | [OpenSSH](<https://www.openssh.com/pq.html>) | 2026-12-31 |
| OpenSSH | Key establishment | SSH | 9.0 (2022-04-08): default | from that release | sntrup761x25519-sha512@openssh.com (not a NIST standard) | none recorded | [Open Quantum Safe](<https://github.com/open-quantum-safe/liboqs/blob/0.17.0/README.md>) | 2026-12-31 |
| OpenVPN | Key establishment | TLS | 2.7.10 with OpenSSL 3.5 or later (not dated): default | from that release | X25519MLKEM768 | none recorded | [OpenVPN](<https://github.com/OpenVPN/openvpn/blob/v2.7.10/src/openvpn/ssl.c>) | 2026-12-31 |
| strongSwan | Key establishment | IKEv2 | 6.0.0 (2024-12-03): opt-in | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [strongSwan](<https://github.com/strongswan/strongswan/releases/tag/6.0.0>) | 2026-12-31 |
| strongSwan | Signature | IKEv2 | 6.2.0 (2026-12-07): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [strongSwan](<https://github.com/strongswan/strongswan/blob/6.2.0/NEWS>) | 2026-12-31 |

Recorded as planned, not supported, retired or unknown:

- Acrobat as stated 2026-12-10, signature, signed formats: not supported
- Chrome (desktop) 124 to 130, key establishment, TLS: retired
- WireGuard protocol, read 2026-12-31, key establishment, WireGuard: not supported

## Libraries and runtimes

| Product | For | Where | Earliest recorded | On by default | Methods | FIPS 140-3 certificates | Sources | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| .NET | Key establishment | library or API | 10.0 (2025-11-11): available | none recorded | ML-KEM | none recorded | [Microsoft](<https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-10/libraries>) | 2026-12-31 |
| .NET | Signature | library or API | 10.0 (2025-11-11): preview | none recorded | ML-DSA, SLH-DSA | none recorded | [Microsoft](<https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-10/libraries>) | 2026-12-31 |
| AWS-LC | Key establishment | library or API | 1.35.0 (2024-09-17): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | [5298](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5298), [5314](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5314), [5595](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5595), [5596](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5596) | [Amazon Web Services](<https://github.com/aws/aws-lc/releases/tag/v1.35.0>) | 2026-12-31 |
| AWS-LC | Key establishment | TLS | 1.35.1 (2024-09-19): available | none recorded | X25519MLKEM768, SecP256r1MLKEM768 | none recorded | [Amazon Web Services](<https://github.com/aws/aws-lc/releases/tag/v1.35.1>) | 2026-12-31 |
| AWS-LC | Signature | library or API | 1.41.0 (2024-12-10): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | [5595](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5595), [5596](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5596) | [Amazon Web Services](<https://github.com/aws/aws-lc/releases/tag/v1.41.0>) | 2026-12-31 |
| BoringSSL | Key establishment | library or API | main branch, read 2026-12-31 (not dated): available | none recorded | ML-KEM-768, ML-KEM-1024 | none recorded | [Google](<https://boringssl.googlesource.com/boringssl/+/refs/heads/main/include/openssl/mlkem.h>) | 2026-12-31 |
| BoringSSL | Key establishment | TLS | main branch, read 2026-12-31 (not dated): available | none recorded | X25519MLKEM768 | none recorded | [Google](<https://boringssl.googlesource.com/boringssl/+/refs/heads/main/include/openssl/ssl.h>) | 2026-12-31 |
| BoringSSL | Signature | library or API | main branch, read 2026-12-31 (not dated): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87, SLH-DSA-SHA2-128s, SLH-DSA-SHAKE-256f | none recorded | [Google](<https://boringssl.googlesource.com/boringssl/+/refs/heads/main/include/openssl/mldsa.h>) | 2026-12-31 |
| Bouncy Castle C# | Key establishment | library or API | 2.5.0 (2024-12-01): available | none recorded | ML-KEM | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-csharp/blob/master/crypto/ReleaseNotes.md>) | 2026-12-31 |
| Bouncy Castle C# | Key establishment | TLS | 2.7.0 (2026-07-30): available | none recorded | ML-KEM | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-csharp/blob/master/crypto/ReleaseNotes.md>) | 2026-12-31 |
| Bouncy Castle C# | Signature | library or API | 2.5.0 (2024-12-01): available | none recorded | ML-DSA, SLH-DSA | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-csharp/blob/master/crypto/ReleaseNotes.md>) | 2026-12-31 |
| Bouncy Castle Java | Key establishment | library or API | 1.79 (2024-10-30): available | none recorded | ML-KEM | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-java/blob/main/docs/releasenotes.md>) | 2026-12-31 |
| Bouncy Castle Java | Key establishment | TLS | 1.81 (2025-06-04): default | from that release | X25519MLKEM768 | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-java/blob/r1rv81/tls/src/main/java/org/bouncycastle/jsse/provider/NamedGroupInfo.java>) | 2026-12-31 |
| Bouncy Castle Java | Signature | library or API | 1.79 (2024-10-30): available | none recorded | ML-DSA, SLH-DSA | none recorded | [Legion of the Bouncy Castle](<https://github.com/bcgit/bc-java/blob/main/docs/releasenotes.md>) | 2026-12-31 |
| CIRCL | Key establishment | library or API | 1.4.0 (2024-08-20): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [Cloudflare](<https://github.com/cloudflare/circl/releases/tag/v1.4.0>) | 2026-12-31 |
| CIRCL | Signature | library or API | 1.5.0 (2024-10-10): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Cloudflare](<https://github.com/cloudflare/circl/releases/tag/v1.5.0>) | 2026-12-31 |
| Cryptography Primitives Library (formerly IPP Cryptography) | Key establishment | library or API | 2.4.0 (2026-11-04): available | none recorded | ML-KEM | none recorded | [Intel](<https://github.com/intel/cryptography-primitives/blob/develop/CHANGELOG.md>) | 2026-12-08 |
| Cryptography Primitives Library (formerly IPP Cryptography) | Signature | library or API | 2.4.0 (2026-11-04): available | none recorded | ML-DSA, LMS, XMSS | none recorded | [Intel](<https://github.com/intel/cryptography-primitives/blob/develop/CHANGELOG.md>) | 2026-12-08 |
| GnuTLS | Key establishment | TLS | 3.8.8 (2024-11-05): preview | none recorded | X25519MLKEM768, SecP256r1MLKEM768 | none recorded | [GnuTLS](<https://gitlab.com/gnutls/gnutls/-/blob/master/NEWS>) | 2026-12-31 |
| GnuTLS | Signature | TLS | 3.8.10 (2025-07-08): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [GnuTLS](<https://gitlab.com/gnutls/gnutls/-/blob/master/NEWS>) | 2026-12-31 |
| Go standard library | Key establishment | library or API | 1.24 (2025-02-11): available | none recorded | ML-KEM-768, ML-KEM-1024 | [5247](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5247), [5581](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5581) | [The Go Project](<https://go.dev/doc/go1.24>) | 2026-12-31 |
| Go standard library | Key establishment | TLS | 1.24 (2025-02-11): default | from that release | X25519MLKEM768 | none recorded | [The Go Project](<https://go.dev/doc/go1.24>) | 2026-12-31 |
| JDK | Key establishment | library or API | 24 (2025-03-18): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [OpenJDK](<https://openjdk.org/jeps/496>) | 2026-12-31 |
| JDK | Signature | library or API | 24 (2025-03-18): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [OpenJDK](<https://openjdk.org/jeps/497>) | 2026-12-31 |
| liboqs | Key establishment | library or API | 0.17.0 (not dated): preview | none recorded | ML-KEM | none recorded | [Open Quantum Safe](<https://github.com/open-quantum-safe/liboqs/blob/0.17.0/README.md>) | 2026-12-31 |
| liboqs | Signature | library or API | 0.17.0 (not dated): preview | none recorded | ML-DSA, SLH-DSA | none recorded | [Open Quantum Safe](<https://github.com/open-quantum-safe/liboqs/blob/0.17.0/README.md>) | 2026-12-31 |
| mlkem-native | Key establishment | library or API | 1.0.0 (2025-06-04): available | none recorded | ML-KEM | none recorded | [PQ Code Package](<https://github.com/pq-code-package/mlkem-native/releases/tag/v1.0.0>) | 2026-12-31 |
| Multi-Buffer Crypto for IPsec Library | Key establishment | library or API | 3.0.0 (2026-10-01): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [Intel](<https://github.com/intel/intel-ipsec-mb/releases/tag/v3.0.0>) | 2026-12-08 |
| Multi-Buffer Crypto for IPsec Library | Signature | library or API | 3.0.0 (2026-10-01): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [Intel](<https://github.com/intel/intel-ipsec-mb/releases/tag/v3.0.0>) | 2026-12-08 |
| Network Security Services (NSS) | Key establishment | library or API | 3.105 (2024-09-26): available | none recorded | ML-KEM-768 | none recorded | [Mozilla](<https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_105.html>) | 2026-12-31 |
| Network Security Services (NSS) | Key establishment | TLS | 3.105 (2024-09-26): available | none recorded | mlkem768x25519 | none recorded | [Mozilla](<https://firefox-source-docs.mozilla.org/security/nss/releases/nss_3_105.html>) | 2026-12-31 |
| Node.js | Key establishment | library or API | 24.19.0 (2026-08-03): available | none recorded | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | none recorded | [OpenJS Foundation](<https://github.com/nodejs/node/blob/v24.19.0/doc/api/crypto.md>) | 2026-12-31 |
| Node.js | Key establishment | TLS | 24.5.0 (2025-07-31): default | from that release | X25519MLKEM768 | none recorded | [OpenJS Foundation](<https://github.com/nodejs/node/releases/tag/v24.5.0>) | 2026-12-31 |
| Node.js | Signature | library or API | 24.6.0 (2025-08-14): available | none recorded | ML-DSA-44, ML-DSA-65, ML-DSA-87 | none recorded | [OpenJS Foundation](<https://github.com/nodejs/node/releases/tag/v24.6.0>) | 2026-12-31 |
| OpenSSL | Key establishment | library or API | 3.5.0 (2025-04-08): available | none recorded | ML-KEM | [5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) | [OpenSSL Library](<https://openssl-library.org/news/openssl-3.5-notes/>) | 2026-12-31 |
| OpenSSL | Key establishment | TLS | 3.5.0 (2025-04-08): default | from that release | X25519MLKEM768 | none recorded | [OpenSSL Library](<https://openssl-library.org/news/openssl-3.5-notes/>) | 2026-12-31 |
| OpenSSL | Signature | library or API | 3.5.0 (2025-04-08): available | none recorded | ML-DSA, SLH-DSA | [5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) | [OpenSSL Library](<https://openssl-library.org/news/openssl-3.5-notes/>) | 2026-12-31 |
| Python | Key establishment | TLS | 3.14.6 (2026-06-10): default | from that release | X25519MLKEM768 | none recorded | [Python Software Foundation](<https://github.com/python/cpython/blob/v3.14.6/PCbuild/get_externals.bat>) | 2026-12-31 |
| rustls | Key establishment | TLS | 0.23.22 (2025-01-30): default | from that release | X25519MLKEM768 | none recorded | [The rustls project](<https://github.com/rustls/rustls/releases/tag/v%2F0.23.22>) | 2026-12-31 |
| rustls | Signature | TLS | 0.23.44 (2026-09-07): default | from that release | ML-DSA | none recorded | [The rustls project](<https://github.com/rustls/rustls/releases/tag/v%2F0.23.44>) | 2026-12-31 |
| SymCrypt | Key establishment | library or API | 103.5.0 (2024-09-06): available | none recorded | ML-KEM | none recorded | [Microsoft](<https://github.com/microsoft/SymCrypt/blob/main/CHANGELOG.md>) | 2026-12-31 |
| SymCrypt | Signature | library or API | 103.5.0 (2024-09-06): available | none recorded | XMSS | none recorded | [Microsoft](<https://github.com/microsoft/SymCrypt/blob/main/CHANGELOG.md>) | 2026-12-31 |
| wolfSSL | Key establishment | library or API | 5.9.1 (2026-04-08): default | from that release | ML-KEM | none recorded | [wolfSSL](<https://github.com/wolfSSL/wolfssl/blob/master/ChangeLog.md>) | 2026-12-31 |
| wolfSSL | Key establishment | TLS | 5.9.1 (2026-04-08): default; 5.9.1 (2026-04-08): opt-in | 5.9.1 (2026-04-08): default | SecP256r1MLKEM768, SecP384r1MLKEM1024, X25519MLKEM768 | none recorded | [wolfSSL](<https://github.com/wolfSSL/wolfssl/pull/9732>) | 2026-12-31 |
| wolfSSL | Signature | library or API | 5.9.0 (2026-03-18): opt-in | none recorded | SLH-DSA | none recorded | [wolfSSL](<https://github.com/wolfSSL/wolfssl/blob/master/ChangeLog.md>) | 2026-12-31 |

Recorded as planned, not supported, retired or unknown:

- AOCL-Cryptography 6.0.0, signature, library or API: not supported
- AOCL-Cryptography 4.1 to 6.0.0, not stated, library or API: unknown
<!-- END GENERATED -->
