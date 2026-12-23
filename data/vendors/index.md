# Vendor post-quantum statements: index

What vendors have published about their own post-quantum plans, shipped capabilities and advice, grouped by function and then by date. It records statements, not assessments: see the [README](README.md) for the neutrality rules and how to correct a record.

<!-- BEGIN GENERATED: check_statements.py -->
*Generated from [statements.json](statements.json) by `check_statements.py`, as of 2026-12-23: 13 statements (11 current), 9 recorded gaps. Edit the JSON, not this page.*

Each row is one publication. Everything in it is what the publisher says, not a finding by this project. A dash means nothing of that kind has been recorded from the statement yet, not that it has none. Within each function, publishers are in alphabetical order.

## Root programs and trust stores

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| Apple | [Apple Root Program Policy, version 2.1, section 1.7.1 (ECDSA P-256 keys in CA certificates)](<https://github.com/apple/apple-root-program/blob/main/policy.md#171-ecdsa-p-256-keys-in-ca-certificates>) (2026-12-10) | From this date, CAs in the Apple Root Certificate Program may not use a P-256 CA key to sign subscriber certificates or precertificates (2027-01-15) · `apple-p256-issuance`<br>Block all CA certificates in the program that have an ECDSA P-256 key, for every trust purpose, not only TLS (2027-03-15) · `apple-p256-ca` | — | — |
| Google | [Chrome will soon block certificate chains that include P-256 CA keys](<https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o>) (2026-12-03) | Chrome: block certificate chains to a Chrome Root Store root that include a P-256 CA key; a site's own P-256 key is not affected at this time (2027-03-15) · `chrome-p256-ca` | — | — |
| Microsoft | [Microsoft to Remove Trust in ECDSA P-256 Root Certificates](<https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md#microsoft-to-remove-trust-in-ecdsa-p-256-root-certificates>) (2026-12-04) | Windows: remove trust in ECDSA P-256 root certificates in the Microsoft Trusted Root Program; not limited to TLS, and other Microsoft products are still being evaluated (2027-02-23) · `ms-windows-p256-roots` | — | — |
| Mozilla | [Intent to Distrust P-256 CA Certificates for TLS in Firefox on March 15, 2027](<https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c>) (2026-12-10) | Firefox: announced intent to stop accepting publicly trusted TLS chains that include a P-256 signature (intermediate and root certificates) (2027-03-15) · `firefox-p256-ca` | — | — |

## Browsers

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| Google | [Chrome will soon block certificate chains that include P-256 CA keys](<https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o>) (2026-12-03) | Chrome: block certificate chains to a Chrome Root Store root that include a P-256 CA key; a site's own P-256 key is not affected at this time (2027-03-15) · `chrome-p256-ca` | — | — |
| Microsoft | [Post-quantum certificate changes coming to Microsoft Edge](<https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/>) (2026-12-04, updated 2026-12-08) | Edge and apps using WebView2: stop trusting site certificates that chain to a CA with a P-256 key (2027-03-15) · `edge-p256-ca` | — | — |
| Mozilla | [Intent to Distrust P-256 CA Certificates for TLS in Firefox on March 15, 2027](<https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c>) (2026-12-10) | Firefox: announced intent to stop accepting publicly trusted TLS chains that include a P-256 signature (intermediate and root certificates) (2027-03-15) · `firefox-p256-ca` | — | — |

## Operating systems

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| Apple | [Apple Root Program Policy, version 2.1, section 1.7.1 (ECDSA P-256 keys in CA certificates)](<https://github.com/apple/apple-root-program/blob/main/policy.md#171-ecdsa-p-256-keys-in-ca-certificates>) (2026-12-10) | From this date, CAs in the Apple Root Certificate Program may not use a P-256 CA key to sign subscriber certificates or precertificates (2027-01-15) · `apple-p256-issuance`<br>Block all CA certificates in the program that have an ECDSA P-256 key, for every trust purpose, not only TLS (2027-03-15) · `apple-p256-ca` | — | — |
| Microsoft | [Accelerating the quantum-safe timeline](<https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/>) (2026-06-30) | Broad transition goal for Microsoft products and services, including Azure (revised from 2033) (2029) · `ms-2029` | — | — |
| Microsoft | [Microsoft to Remove Trust in ECDSA P-256 Root Certificates](<https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md#microsoft-to-remove-trust-in-ecdsa-p-256-root-certificates>) (2026-12-04) | Windows: remove trust in ECDSA P-256 root certificates in the Microsoft Trusted Root Program; not limited to TLS, and other Microsoft products are still being evaluated (2027-02-23) · `ms-windows-p256-roots` | — | — |

## Cloud platforms

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| AWS | [Accelerating PQC migration on AWS](<https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/>) (2026-12-16, updated 2026-12-17) | AWS expects to complete post-quantum key exchange across all public service TLS endpoints and across all protocols (2027-03)<br>Issue post-quantum certificates in AWS Certificate Manager (ACM); the goal was moved up, aligned with the browsers' timelines (2027-12-31)<br>Test infrastructure for Merkle Tree Certificates in ACM, in early 2027<br>Demonstrate, with cross-industry collaboration, the interoperability of post-quantum digital certificates (2027-H1) | Ninety percent of AWS services provide post-quantum key exchange on their public endpoints<br>AWS KMS supports ML-KEM and ML-DSA; AWS Private CA can issue ML-DSA certificates; AWS CloudHSM supports ML-DSA signatures<br>AWS Site-to-Site VPN and AWS Client VPN can use ML-KEM to establish tunnels | — |
| Google | [PQC in Plaintext: Google Cloud's post-quantum cryptography roadmap](<https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap>) (2026-08-11) | Google Cloud: complete targeted mitigations against retrospective decryption (2027) · `google-2027`<br>Google Cloud: integrity, non-repudiation, key management and foundational upgrades (2028) · `google-2028`<br>Google Cloud: broad post-quantum readiness; some physical components may transition later (2029) · `google-2029` | — | — |
| Microsoft | [Accelerating the quantum-safe timeline](<https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/>) (2026-06-30) | Broad transition goal for Microsoft products and services, including Azure (revised from 2033) (2029) · `ms-2029` | — | — |
| Tencent Cloud | [Tencent Cloud Post-Quantum Cryptography Migration Roadmap](<https://pqc.tencent.com/en/articles/tencent-cloud-pqc-migration-roadmap/>) (2026-11-18) | Inventory, cryptographic agility and initial modernization of long-lived assets (2026) · `tencent-2026`<br>Hybrid key agreement on key public ingress and management endpoints (2027) · `tencent-2027`<br>Begin hybrid certificate adoption as standards and client support mature; expand endpoint coverage (2028) · `tencent-2028`<br>Extend post-quantum protection broadly across products and services; work on long-lived trust assets continues (2029) · `tencent-2029` | — | — |

## CDN and edge networks

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| Cloudflare | [Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](<https://blog.cloudflare.com/project-quantum-leap/>) (2026-12-03) | All Cloudflare products and internal infrastructure fully post-quantum, by the end of 2027 (2027) · `cf-2027-confirmed`<br>Key system components, including the internal CA, support post-quantum cryptography, by the end of 2026 (2026) · `cf-2026-components`<br>Ready to issue post-quantum Merkle Tree Certificates (2027-Q1) · `cf-2027-q1`<br>Post-quantum JWTs, and post-quantum encrypted and authenticated TLS and SSH, on internal and customer-facing interfaces (2027-Q2) · `cf-2027-q2`<br>Require critical vendors to protect Cloudflare data with post-quantum cryptography | — | — |

## Identity providers

| Publisher | Statement | Dated plans, per the publisher | Shipped, per the publisher | Advice, per the publisher |
| --- | --- | --- | --- | --- |
| Okta | [Okta's path to post-quantum cryptography readiness](<https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/>) (2026-12-16, updated 2026-12-22) | Post-quantum methods in use across key exchange, certificates, token signing and other public-key cryptography in Okta and Auth0 products (2027-Q4)<br>Hybrid key exchange (X25519MLKEM768) on all TLS and mTLS connections for Auth0 and Okta-managed domains (2027-Q2)<br>Rotate any remaining P-256 certificate chains (2027-Q1)<br>Post-quantum passkeys (ML-DSA) (2027-Q2)<br>General availability of ML-DSA for signing authentication tokens: Auth0 in Q2 2027, Okta in H2 2027 (2027-H2)<br>In the Okta Integration Network, ML-DSA starts as opt-in, per tenant and per app, with RS256 still supported alongside it | Auth0 uses hybrid post-quantum key exchange (TLS 1.3 with ML-KEM) for supported client connections to Auth0 cloud environments | Upgrade any client, proxy or app that connects to Okta or Auth0 over TLS 1.2 to support TLS 1.3, no later than the end of Q2 2027; post-quantum key exchange only works over TLS 1.3 (2027-Q2) *(customers)*<br>Use OpenID Connect for new app sign-in integrations and plan the migration of existing SAML apps; there is currently no post-quantum standard for signing SAML assertions *(customers)*<br>Read signing keys from the published JWKS or metadata endpoint; don't hard-code or pin Okta or Auth0 keys or certificates *(customers)*<br>If you upload your own TLS certificates for custom Okta or Auth0 domains, ask your certificate authority whether the chain uses P-256 keys, and move to a different chain before February 23, 2027 if it does (2027-02-23) *(customers)* |

## All statements by date

Newest first. Superseded statements stay listed, so a changed plan keeps its history.

- 2026-12-16 · Okta · [Okta's path to post-quantum cryptography readiness](<https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/>) · `okta-2026-12-16`
- 2026-12-16 · AWS · [Accelerating PQC migration on AWS](<https://aws.amazon.com/blogs/security/accelerating-pqc-migration-on-aws/>) · `aws-2026-12-16`
- 2026-12-10 · Mozilla · [Intent to Distrust P-256 CA Certificates for TLS in Firefox on March 15, 2027](<https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c>) · `mozilla-2026-12-10`
- 2026-12-10 · Apple · [Apple Root Program Policy, version 2.1, section 1.7.1 (ECDSA P-256 keys in CA certificates)](<https://github.com/apple/apple-root-program/blob/main/policy.md#171-ecdsa-p-256-keys-in-ca-certificates>) · `apple-root-program-2026-12-10`
- 2026-12-04 · Microsoft · [Microsoft to Remove Trust in ECDSA P-256 Root Certificates](<https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md#microsoft-to-remove-trust-in-ecdsa-p-256-root-certificates>) · `microsoft-trp-2026-12-04`
- 2026-12-04 · Microsoft · [Post-quantum certificate changes coming to Microsoft Edge](<https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/>) · `microsoft-edge-2026-12-04`
- 2026-12-03 · Cloudflare · [Project Quantum Leap: Cloudflare will be fully post-quantum in 2027](<https://blog.cloudflare.com/project-quantum-leap/>) · `cloudflare-2026-12-03`
- 2026-12-03 · Google · [Chrome will soon block certificate chains that include P-256 CA keys](<https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o>) · `chrome-root-program-2026-12-03`
- 2026-11-18 · Tencent Cloud · [Tencent Cloud Post-Quantum Cryptography Migration Roadmap](<https://pqc.tencent.com/en/articles/tencent-cloud-pqc-migration-roadmap/>) · `tencent-cloud-2026-11-18`
- 2026-08-11 · Google · [PQC in Plaintext: Google Cloud's post-quantum cryptography roadmap](<https://cloud.google.com/blog/products/identity-security/pqc-in-plaintext-google-clouds-post-quantum-cryptography-roadmap>) · `google-cloud-2026-08-11`
- 2026-06-30 · Microsoft · [Accelerating the quantum-safe timeline](<https://www.microsoft.com/en-us/security/blog/2026/06/30/microsoft-advances-quantum-safe-security-as-the-risk-timeline-shifts/>) · `microsoft-2026-06-30`
- 2026-04-07 · Cloudflare · [Cloudflare targets 2029 for full post-quantum security](<https://blog.cloudflare.com/post-quantum-roadmap/>) · `cloudflare-2026-04-07` *(superseded by `cloudflare-2026-12-03`)*
- 2025-08-20 · Microsoft · [Quantum-safe security: Progress towards next-generation cryptography](<https://www.microsoft.com/en-us/security/blog/2025/08/20/quantum-safe-security-progress-towards-next-generation-cryptography/>) · `microsoft-2025-08-20` *(superseded by `microsoft-2026-06-30`)*

## Not found in this pass

We searched for a public, primary-source statement from these and did not find one. That is a fact about our search on that date, not about the vendor's plans. Corrections with a source are welcome.

- **Azure Key Vault and Managed HSM** (HSMs and key management; Cloud platforms), searched 2026-12-22: Only a community forum answer was found, not Microsoft documentation.
- **Cisco Duo** (Identity providers), searched 2026-12-22
- **CyberArk** (Identity providers), searched 2026-12-22
- **HashiCorp Vault** (HSMs and key management), searched 2026-12-22: The page found was a general post on discovering and prioritizing cryptography, not a product statement.
- **Huawei** (Cloud platforms; Network security and VPN), searched 2026-12-22: The statements found date from before 2024.
- **Mastercard** (Payments), searched 2026-12-22: The page found was an explainer.
- **Microsoft Entra ID** (Identity providers), searched 2026-12-22: Searched for post-quantum token-signing plans.
- **Swift** (Payments), searched 2026-12-22: The page found was a training course.
- **Visa** (Payments), searched 2026-12-22: The page found was a research page.
<!-- END GENERATED -->
