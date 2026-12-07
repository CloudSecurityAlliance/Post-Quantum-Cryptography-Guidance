# PQC: from software to silicon — draft graphic evidence

**Draft · December 4, 2026.** This is an editorial draft for technical and visual review, not a product benchmark or assurance claim. [Graphic](pqc-software-to-silicon.svg) · [Project README](../../README.md).

## Goal and reading guide

Show why PQC readiness spans the full technology stack, why performance and interoperability need testing, and why hardware acceleration can be valuable without being mandatory. The seven visual components are technology layers, not a required sequence or an organizational maturity score. Key protection and roots of trust form a separate dimension from compute acceleration. L0 portable CPU software; L1 optimized general instructions; L2 supporting primitive engines; L3 dedicated PQC arithmetic; L4 algorithm-level accelerators. Record unknown execution mechanism as unknown. Distinguish supported, enabled, negotiated, enforced and retired; key establishment is not signature authentication.

| Evidence shown | Source and scope | Limits |
| --- | --- | --- |
| Intel AES-NI 3–10× acceleration | [Intel technical overview](https://www.intel.com/content/www/us/en/developer/articles/technical/advanced-encryption-standard-instructions-aes-ni.html), updated 2012-02-02; introduced with 2010 Westmere. Vendor estimate for AES vs completely software implementation. | Symmetric encryption, not a PQC benchmark; historical context, not a comparison against Samsung or AWS. |
| Samsung 335.97 ms vs 19.02 ms; ~17.7× speedup | [Samsung S3SSE2A](https://semiconductor.samsung.com/security-solution/mobile-iot-se/part-number/s3sse2a-2/), ML-DSA-65 signing, software vs hardware+software at 200 MHz. Ratio 335.97/19.02 = 17.66; elapsed time reduction ~94.3%. | Specific secure-element vendor benchmark; no measured smartphone battery life, general SoC performance or TLS effect. Only these matched times use a common bar scale. |
| AWS 0.05% / 2.3% TPS reduction | [AWS Security Blog, April 7, 2025](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/), KMS GenerateDataKey Java SDK workload; classical P256 vs hybrid X25519MLKEM768, with/without connection reuse. | Specific workload; vendor report, not a universal overhead or claim about signatures. |
| Cloudflare fewer than 0.34% origins failed | [Cloudflare 2023 origin scan](https://blog.cloudflare.com/post-quantum-to-origins/), preliminary failure fraction when sending prestandard PQ key share in first ClientHello. [2024 retrospective](https://blog.cloudflare.com/pq-2024/) discusses intermediaries assuming a single packet. | Historical cohort, not present-day rates, not a universal incompatibility rate. Many failures involved HelloRetryRequest; do not attribute all to large ClientHello. |

Source leads previously consulted in December 2026; no new independent reproduction or live source revalidation performed for this draft. Verify precise scope, dates, units and source links before public release.

## Supporting context and next evidence

[Gmail January 2010](https://gmail.googleblog.com/2010/01/default-https-access-for-gmail.html) describes optional HTTPS in 2008 and default in 2010 after performance/security tradeoffs; [March 2014](https://gmail.googleblog.com/2014/03/staying-at-the-forefront-of-email-security.html) HTTPS-only. [Cloudflare automatic key exchange](https://blog.cloudflare.com/automatic-key-exchange-for-origins/) reports 99.2% single-round-trip PQ TLS 1.3 connections for the scanned origin cohort and reduced p90 latency for scanned origins. Optimization and compatibility are workload-specific.

Further research: exact processor and device support, workload-level battery/energy, latency/throughput, memory and thermal impacts, network overhead and compatibility, client population, hardware lifecycle and costs. Compare matched workloads and equivalent security functions; do not conflate ML-KEM, ML-DSA and symmetric AES. Use safe authorized tests and record environment, method, baselines and limitations. Hardware may be retained if relevant software, trust and operational requirements are satisfied.

## Review criteria

Verify the four numeric callouts against their sources; check wording, units and bar ratios, legibility at GitHub desktop/mobile widths, light/dark presentation, accessible alt text and companion notes. Do not claim measured battery impact or require L4. Keep the existing migration timeline separate. No new performance tests have been conducted for this draft.
