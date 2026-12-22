# Future technology transitions — draft graphic evidence

**Draft · December 4, 2026; P-256 row added December 22, 2026.** Selected planning examples, not a comprehensive forecast or a claim that any listed date causes universal failure. [Full-size SVG](future-transitions.svg) · [Project README](../../README.md).

## Purpose

When already investing in cryptographic modernization, consider other foreseeable technology changes across the expected service life of the equipment, software and dependencies. Where safe and proportionate, combining requirements can reduce avoidable replacement, disruption, expenditure and technical debt. Do not delay urgent security work or binding requirements to bundle changes.

The graphic separates scheduled policy/standards changes, published targets or carrier plans, and fixed technical boundaries. Years are January 1 on a linear calendar-year scale; exact dates are positioned within their year. Year-only PQC milestones are shown as shaded ranges, not exact deadlines. An illustrative asset installed on January 1, 2028 has a ten-year service horizon ending January 1, 2038 and a twenty-year horizon ending January 1, 2048. These are hypothetical lifetimes, not measured averages or a recommendation to keep equipment that long. The ten-year example reaches the NTP boundary but ends before the January and November 2038 events; the twenty-year example crosses both. Future-date calculations can encounter a range limit earlier.

## Selected events and primary sources

| Date / horizon | Type | Transition, scope and practical implications | Source |
| --- | --- | --- | --- |
| 2027-03-15 | Scheduled requirement | Maximum validity of newly issued publicly trusted TLS subscriber certificates falls to 100 days. Automate issuance, domain/IP validation, renewal, deployment and monitoring; not a blanket private PKI limit. | [CA/Browser Forum TLS Baseline Requirements §6.3.2](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) |
| 2027-03-15 (Chrome: 00:00 UTC; Windows: 2027-02-23) | Planned root program change | Browsers and platforms plan to stop trusting CA certificates, roots or intermediates, with an ECDSA P-256 key in their root programs. Certificates already issued under them would be rejected even if unexpired; a site's own P-256 key isn't affected for now. Replace affected certificates before the date rather than waiting for renewal. An interim measure, not post-quantum authentication. [Scope, effect and actions](#p-256-ca-certificates-scope-effect-and-actions) | [Chrome Root Program, CCADB, 2026-12-03](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o); [Chrome blog, 2026-12-03, updated 2026-12-11](https://blog.google/security/keeping-https-connections-safe-in-chrome/); [Mozilla dev-security-policy, intent to distrust, 2026-12-10](https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c); [Microsoft Edge, 2026-12-04](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/); [Microsoft Trusted Root Program announcement, read 2026-12-22](https://github.com/TrustedRootProgram/Program-Requirements/blob/main/Announcements.md#microsoft-to-remove-trust-in-ecdsa-p-256-root-certificates); [Apple Root Program Policy 2.1 §1.7.1, 2026-12-10](https://github.com/apple/apple-root-program/blob/main/policy.md#171-ecdsa-p-256-keys-in-ca-certificates); CA examples, not exhaustive (check your own CA's announcements): [Sectigo, 2026-12-14](https://www.sectigo.com/resource-library/december-14-update-deprecation-of-ecc-p-256-issuing-cas), [Google Trust Services, December 2026](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults) |
| 2027-05-20 | Scheduled standards change | Continuous UTC becomes effective; maximum magnitude of UT1–UTC difference increases to 3,600 seconds. Review GNSS/time-distribution interfaces, synchronization, leap-second assumptions and dependent systems. The 2026 resolution brings forward the earlier 2035 horizon; no automatic clock jump or universal failure implied. | [CGPM Resolution 5 (2026)](https://www.bipm.org/en/cgpm-2026/resolution-5), adopted 2026-10-15; [Resolution 4 (2022), historical](https://www.bipm.org/en/-/resolution-cgpm-27-4) |
| 2028-06-30 | Published carrier plan | Deutsche Telekom plans to retire its German 2G network. Review actual carrier, region, contracts, IoT/M2M equipment and alternative connectivity. Not a date for all carriers, countries or 2G/3G technologies. Verify updated plans before relying on them. | [Deutsche Telekom announcement, 2024-10-22](https://www.telekom.com/en/newsroom/latest-updates/media-information/2024/10/2g-switch-off-ensures-better-network); [IoT migration information](https://iot.telekom.com/en/2g-farewell-iot-m2m) |
| 2029-03-15 | Scheduled requirement | Maximum validity of newly issued publicly trusted TLS subscriber certificates falls to 47 days; domain/IP validation reuse separately falls to 10 days under §4.2.1. Ensure automated lifecycle and validation workflows are compatible. | [CA/Browser Forum TLS Baseline Requirements §§4.2.1, 6.3.2](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) |
| 2030–2031; 2035 | Selected planning milestones | Government and standards transition horizons vary by authority, function and applicability. Consult the canonical project migration timeline for exact scope and dates; no universal deadline or guarantee of security until then. | [Migration evidence and source-linked data](../README.md) |
| 2036-02-07 06:28:16 UTC | Fixed technical boundary | NTP era 0's unsigned 32-bit seconds field wraps. Correct era-aware implementations handle it. Review cold boot, clocks, time sources, certificate validation and logs. | [RFC 5905, §6](https://datatracker.ietf.org/doc/html/rfc5905), 1900 epoch + 2^32 seconds |
| 2038-01-19 03:14:08 UTC | Fixed technical boundary | First unrepresentable second for signed 32-bit Unix/POSIX seconds. Check ABIs, application code, serialized values, firmware, interfaces, databases and data formats; a 64-bit kernel or CPU does not guarantee all fields are safe. | [Linux time(2)](https://man7.org/linux/man-pages/man2/time.2.html), 1970 epoch + 2^31 seconds; [Debian time64 transition](https://wiki.debian.org/ReleaseGoals/64bit-time) |
| 2038-11-20 | Fixed legacy-format boundary | Next rollover of the 10-bit legacy GPS LNAV week count according to GPS.gov. Modernized CNAV uses a different width. Assess actual receivers, firmware and timing/navigation dependencies; device-specific failures can occur earlier or later. | [GPS.gov week number rollover](https://www.gps.gov/news/gps-week-number-rollover) |

Primary sources for the P-256 row were read on 2026-12-22 (research notes in [issue #184](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/184)). Primary-source spot checks on 2026-12-04: CA/B Forum, BIPM 2026 and 2022 resolutions, Deutsche Telekom announcement and current IoT page, RFC 5905, Linux time(2), GPS.gov, and MySQL documentation. The PQC milestones reuse the existing project dataset; not independently re-audited here. No device or workload testing was conducted. Retain source/review dates and revise scheduled plans when authorities change them.

## P-256 CA certificates: scope, effect and actions

Planned changes as announced by December 22, 2026. Sources are in the table above.

**Scope.**
- **Chrome** plans to block, from 00:00 UTC on 2027-03-15, TLS server authentication certificates that chain to a Chrome Root Store root if any CA certificate in the chain, including the root or a cross-certificate, has a P-256 key. It expects to enforce this from Chrome 164. Its 2026-12-11 update says it "will not block P-256 root or intermediate CAs in locally trusted private PKIs" as part of this change.
- **Firefox:** Mozilla has announced its intent that Firefox "will stop accepting publicly trusted certificate chains that include a P-256 signature" on the same date, covering intermediate and root certificates.
- **Edge** plans to stop trusting site certificates that chain to a CA with a P-256 key by the same date, including in apps using WebView2. Its announcement doesn't mention an exception for private PKI.
- **Windows:** Microsoft plans to remove trust in P-256 root certificates in its Trusted Root Program from Windows on 2027-02-23. Other Microsoft products are still being evaluated.
- **Apple's** policy says it will block all P-256 CA certificates in its root program on 2027-03-15 for every trust purpose, not only TLS. From 2027-01-15 it forbids CAs from using a P-256 CA key to sign subscriber certificates or precertificates.

**Effect.** Under these plans, certificates already issued under these CAs would be rejected from the date even if they haven't expired, and at least one CA plans to revoke its P-256 intermediates on or before it. As of 2026-12-02, about 330 subordinate CA certificates and 3 roots trusted by Chrome for TLS had P-256 keys. They were operated by 8 CA owners and accounted for about 25% of unexpired TLS certificates trusted by Chrome. More than 99% of those subscriber certificates were due to expire before the date. But a 90-day certificate issued from a P-256 CA on or after 2026-12-15 will still be valid then and, under Chrome's plan, stop working before it expires, and Mozilla notes that millions of longer-lived certificates on P-256 chains will still be valid on the date. A website's own (leaf) P-256 key is not affected for now: Chrome says "at this time". Chrome and Edge recommend moving the site's own key off P-256, and Apple encourages CAs to stop issuing P-256 subscriber certificates. At least one CA has already moved new ECC issuance to P-384 CAs; another is still deploying them and may pause ECDSA issuance. P-384 and RSA are still quantum-vulnerable: this is an interim measure, not post-quantum authentication.

**Actions.**
- Find certificates whose chain includes a P-256 CA and that are valid past 2027-03-15, or 2027-02-23 for chains to a P-256 root in the Microsoft Trusted Root Program where clients use the Windows trust store.
- Replace them with certificates from a chain with no P-256 CA key before then, or sooner if your CA revokes earlier, rather than waiting for renewal. Edge's date is a deadline, not a cutover time.
- On Apple platforms, include uses other than TLS, such as S/MIME.
- Make sure renewals come from a chain with no P-256 CA key, and stop serving P-256 intermediates or cross-certificates.
- Test that servers can serve, and clients and ACME tooling accept, both RSA and P-384 ECDSA chains; Chrome recommends P-384, or RSA of at least 3072 bits.
- Avoid pinning roots or intermediates.

## Why this matters to cryptography

Time handling can influence certificate validity, authentication, trusted signing and timestamps, key lifecycle, firmware updates, logging and incident reconstruction. A system that works today may calculate a date beyond its supported range before a nominal rollover. For example, [MySQL 8.4's TIMESTAMP type](https://dev.mysql.com/doc/refman/8.4/en/datetime.html) has a documented upper limit of 2038-01-19 03:14:07 UTC at whole-second precision (DATETIME has a different range). Inspect actual schema and semantic requirements before changing data types; don't infer that all MySQL time functions or all 64-bit applications share the limit.

Other relevant research includes vendor end-of-support, old root certificates and boot-signing infrastructure, regulatory/standard changes, legacy network sunsets and other format/counter boundaries. The examples here are an editorial subset of the project's developing transition-calendar research, not a separate exhaustive registry.

## Practical review questions

- What is the expected service life of the asset and its dependencies? Which transitions fall within it, including future-date calculations?
- Which specific implementations, versions, data types, time sources, network operators, update and recovery paths are affected?
- What evidence supports vendor readiness claims? Can representative non-production tests demonstrate compatibility, safe updates and recovery?
- Can already-planned changes address multiple risks at a reasonable incremental cost? What should be done sooner for security or compliance?
- What uncertainty, review date, maintenance commitment and reassessment triggers should be recorded?

Do not change production clocks, disrupt safety-critical equipment or perform unauthorized testing. Use isolated representative environments and document exact test conditions and observed results. See [procurement guidance](../../docs/procurement.md) and [business-aware modernization](../../docs/business-modernization.md).

## Graphic review

Draft: confirm source dates, labels and position semantics; check accessible title/description, linked text alternative, GitHub desktop/mobile and dark-mode rendering. Independent technical and editorial review before public release. The source-linked notes carry scope and limitations; the SVG is not evidence of product readiness.
