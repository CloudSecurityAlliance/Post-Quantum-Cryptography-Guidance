# Future technology transitions — draft graphic evidence

**Draft · December 4, 2026.** Selected planning examples, not a comprehensive forecast or a claim that any listed date causes universal failure. [Full-size SVG](future-transitions.svg) · [Project README](../../README.md).

## Purpose

When already investing in cryptographic modernization, consider other foreseeable technology changes across the expected service life of the equipment, software and dependencies. Where safe and proportionate, combining requirements can reduce avoidable replacement, disruption, expenditure and technical debt. Do not delay urgent security work or binding requirements to bundle changes.

The graphic separates scheduled policy/standards changes, published targets or carrier plans, and fixed technical boundaries. Years are January 1 on a linear calendar-year scale; exact dates are positioned within their year. Year-only PQC milestones are shown as shaded ranges, not exact deadlines. An illustrative asset installed on January 1, 2028 has a ten-year service horizon ending January 1, 2038 and a twenty-year horizon ending January 1, 2048. These are hypothetical lifetimes, not measured averages or a recommendation to keep equipment that long. The ten-year example reaches the NTP boundary but ends before the January and November 2038 events; the twenty-year example crosses both. Future-date calculations can encounter a range limit earlier.

## Selected events and primary sources

| Date / horizon | Type | Transition, scope and practical implications | Source |
| --- | --- | --- | --- |
| 2027-03-15 | Scheduled requirement | Maximum validity of newly issued publicly trusted TLS subscriber certificates falls to 100 days. Automate issuance, domain/IP validation, renewal, deployment and monitoring; not a blanket private PKI limit. | [CA/Browser Forum TLS Baseline Requirements §6.3.2](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) |
| 2027-05-20 | Scheduled standards change | Continuous UTC becomes effective; maximum magnitude of UT1–UTC difference increases to 3,600 seconds. Review GNSS/time-distribution interfaces, synchronization, leap-second assumptions and dependent systems. The 2026 resolution brings forward the earlier 2035 horizon; no automatic clock jump or universal failure implied. | [CGPM Resolution 5 (2026)](https://www.bipm.org/en/cgpm-2026/resolution-5), adopted 2026-10-15; [Resolution 4 (2022), historical](https://www.bipm.org/en/-/resolution-cgpm-27-4) |
| 2028-06-30 | Published carrier plan | Deutsche Telekom plans to retire its German 2G network. Review actual carrier, region, contracts, IoT/M2M equipment and alternative connectivity. Not a date for all carriers, countries or 2G/3G technologies. Verify updated plans before relying on them. | [Deutsche Telekom announcement, 2024-10-22](https://www.telekom.com/en/newsroom/latest-updates/media-information/2024/10/2g-switch-off-ensures-better-network); [IoT migration information](https://iot.telekom.com/en/2g-farewell-iot-m2m) |
| 2029-03-15 | Scheduled requirement | Maximum validity of newly issued publicly trusted TLS subscriber certificates falls to 47 days; domain/IP validation reuse separately falls to 10 days under §4.2.1. Ensure automated lifecycle and validation workflows are compatible. | [CA/Browser Forum TLS Baseline Requirements §§4.2.1, 6.3.2](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) |
| 2030–2031; 2035 | Selected planning milestones | Government and standards transition horizons vary by authority, function and applicability. Consult the canonical project migration timeline for exact scope and dates; no universal deadline or guarantee of security until then. | [Migration evidence and source-linked data](../README.md) |
| 2036-02-07 06:28:16 UTC | Fixed technical boundary | NTP era 0's unsigned 32-bit seconds field wraps. Correct era-aware implementations handle it. Review cold boot, clocks, time sources, certificate validation and logs. | [RFC 5905, §6](https://datatracker.ietf.org/doc/html/rfc5905), 1900 epoch + 2^32 seconds |
| 2038-01-19 03:14:08 UTC | Fixed technical boundary | First unrepresentable second for signed 32-bit Unix/POSIX seconds. Check ABIs, application code, serialized values, firmware, interfaces, databases and data formats; a 64-bit kernel or CPU does not guarantee all fields are safe. | [Linux time(2)](https://man7.org/linux/man-pages/man2/time.2.html), 1970 epoch + 2^31 seconds; [Debian time64 transition](https://wiki.debian.org/ReleaseGoals/64bit-time) |
| 2038-11-20 | Fixed legacy-format boundary | Next rollover of the 10-bit legacy GPS LNAV week count according to GPS.gov. Modernized CNAV uses a different width. Assess actual receivers, firmware and timing/navigation dependencies; device-specific failures can occur earlier or later. | [GPS.gov week number rollover](https://www.gps.gov/news/gps-week-number-rollover) |

Primary-source spot checks on 2026-12-04: CA/B Forum, BIPM 2026 and 2022 resolutions, Deutsche Telekom announcement and current IoT page, RFC 5905, Linux time(2), GPS.gov, and MySQL documentation. The PQC milestones reuse the existing project dataset; not independently re-audited here. No device or workload testing was conducted. Retain source/review dates and revise scheduled plans when authorities change them.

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
