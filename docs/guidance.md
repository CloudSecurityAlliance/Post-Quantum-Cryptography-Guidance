# Practical modernization

The technical direction is adopt appropriate standardized PQC and improve agility. The operational question is how quickly, widely, safely and economically to do so. Do not wait for every unknown to be resolved; do not use rumor as authority to disable critical access.

The [integrated expertise model](SCOPE.md#integrated-expertise-model) connects technical and security foundations with business decisions and maturity. Use the [business-aware framework](business-modernization.md) to choose a proportionate path and the [maturity guide](maturity.md) to adapt assistance to actual capabilities. Do not trade away necessary security for convenience or cost; evaluate alternatives and escalate residual-risk decisions.

## Start with what you already have

Use the skill to inventory assets, versions, patches, ownership, documentation, capabilities, configuration, actual usage, counterparties and business consequences. The right tools are different for different environments. Ask where TLS/VPN terminates, what logs are available, what their fields mean, whether they count requests or handshakes, whether client support was observed, and how to safely validate. See maturity.md.

Once you know the versions you run, compare them with the [software summary](../data/readiness/summary.md). It shows, for common operating systems, applications and libraries, the earliest release we recorded with PQC support and whether it is on by default. An older release may also have it, so check the conditions and the older-release notes before you plan an upgrade. Support in a release doesn't show that your systems use it, so measure what is negotiated.

## Days, weeks, months, years

| Horizon | Candidate activities |
|---|---|
| Days | Verify current guidance and applicable obligations. Identify important systems and termination points. Review existing inventories, available tooling and low-disruption configuration opportunities. |
| Weeks | Upgrade supported clients and servers; find certificates whose chain includes a P-256 CA and that will still be valid on the applicable date (February 23, 2027 for chains to a P-256 root in the Microsoft Trusted Root Program where clients use the Windows trust store, otherwise March 15, 2027), and replace them before then, or sooner if your CA revokes earlier (an interim step, not PQC: see [What to prepare for](#what-to-prepare-for)); test enabling or preferring standardized hybrid PQC where available; measure negotiation and counterparties; inventory signing and key-management dependencies. |
| Months | Model costs and disruption; coordinate suppliers; stage stronger enforcement with tests and rollback; manage necessary legacy exceptions; plan private PKI, identity, signing, recovery and procurement. |
| Years | Adopt upstream public authentication/trust changes as available; replace incompatible systems; meet applicable deadlines and maintain continuous agility. |

These are not fixed deadlines or permission to defer urgent action. Confirm requirements, scope and resource constraints.

## Modernization baseline

Use current standards and appropriate profiles, not blanket declarations. Review obsolete mechanisms urgently. Move traditional public-key key establishment toward ML-KEM/standardized hybrid constructions (agencies differ on hybrids: Germany's [BSI](https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Informationen-und-Empfehlungen/Quantentechnologien-und-Post-Quanten-Kryptografie/quantentechnologien-und-post-quanten-kryptografie_node.html) advises combining post-quantum and classical algorithms where possible, while NSA's [CNSA 2.0 FAQ](https://web.archive.org/web/20251223232129id_/https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) says it will not require hybrid products in national security systems "for security purposes", though interoperability may lead to them; follow the guidance that applies to you) and signatures toward standardized PQC as the ecosystem permits. Strong symmetric crypto and hashing do not automatically need replacing; assess construction and protection of keys. Avoid assuming a library or OS version proves effective security.

## Cloud and managed services

Use the [current commercial roadmap evidence](../data/README.md#commercial-roadmap-revisions-separate-dates-separate-reasons) and the [vendor statement register](../data/vendors/index.md) as a starting point, then verify the exact service, region, version, protocol, client, default and opt-in requirements. A provider's target does not establish an individual workload's actual protection. Map responsibilities across vendor-managed infrastructure, customer-managed configuration, clients, identity/signing and upstream trust. For AWS, consult its [service-level confidentiality readiness](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/); distinguish endpoint support from customer negotiation and authentication. Record what can be enabled and tested now and what depends on vendor delivery.

## Use procurement and planned renewal

Make appropriate PQC and agility requirements part of hardware, software and service selection and renewal. Use planned budgets and replacement cycles where risk permits. Verify vendor capability and commitments over the full support life; compare the incremental premium with potential premature replacement and repeat integration costs. Do not postpone high-risk or mandated actions. See [procurement and renewal guidance](procurement.md).

## Support versus enforcement

Upgrade → enable → prefer → measure → restrict → enforce → retire. Supporting PQC need not mean disabling every legacy option immediately. Distinguish tested downgrade protections, classical-only residual exposure and authentication paths. Test by service and counterparty; consider segmentation, gateways, bounded exceptions and alternative access. A gateway cannot repair all endpoint risks.

## What to prepare for

PQC key exchange does not imply PQC certificates. Public PKI is an upstream dependency: inventory roots, intermediates, signature and verification paths; monitor CA/Browser Forum, CCADB and vendor pilots. Do not promise that local configuration resolves a vulnerable root.

As announced by December 22, 2026, root programs have dated changes for CA certificates with ECDSA P-256 keys. From January 15, 2027, Apple's root program policy bars CAs in its program from using a P-256 CA key to sign subscriber certificates or precertificates. Microsoft plans to remove trust in P-256 root certificates in its Trusted Root Program from Windows on February 23, 2027, not only for TLS. Chrome (from 00:00 UTC), Apple and, by stated intent, Firefox plan to stop trusting CA certificates with P-256 keys on March 15, 2027, and Edge by that date. Scope varies by program. Chrome's and Firefox's changes cover publicly trusted TLS chains, and Chrome says locally trusted private PKI is not affected by this change. Edge's announcement, which covers apps using WebView2, mentions no private-PKI exception. Apple's covers CA certificates in its root program, for every trust purpose, not only TLS.

Certificates already issued under those CAs would then be rejected even if unexpired, so replace affected certificates well before the applicable date, and before any earlier revocation by your CA, rather than waiting for renewal. A site's own (leaf) P-256 key is not affected at this time; Chrome and Edge recommend moving it off P-256. If Edge or WebView2 clients rely on a private PKI with P-256 CAs, test now or confirm the scope with Microsoft. When finding and replacing affected certificates on Apple platforms, and for chains to P-256 roots in the Microsoft Trusted Root Program on Windows, include uses other than TLS, such as S/MIME. This is an interim step, not post-quantum authentication: the replacement P-384 and RSA chains are still quantum-vulnerable ([scope, effect and actions](../data/graphics/future-transitions.md#p-256-ca-certificates-scope-effect-and-actions); [dated records](../data/migration-timelines.md#root-program-trust-changes-for-p-256-ca-certificates)).

**NIST's dates for P-256 are now much earlier than those in IR 8547.** Since [December 30, 2026](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition), elliptic curves smaller than 384 bits, including P-256 and Ed25519, are deprecated for use under NIST standards, and they are disallowed after 2027 except for verifying signatures and recomputing keys for information already protected. RSA and P-384 are deprecated after 2028. Keep hybrids such as X25519MLKEM768 on: [a disallowed curve can still be one part of a hybrid](../data/migration-timelines.md#nists-revised-schedule-and-hybrids) if another part is approved.

Examine management identity, software/firmware signing, recovery keys, key wrapping and long-term authenticity. Prepare independent recovery before trust failures. A past recording cannot be made secret retroactively; assess confidentiality lifetime and collection opportunities separately.

## Use and contribute

Open [SKILLS.md](../SKILLS.md) and describe your situation. Contribute publicly verifiable facts, useful methods and business considerations through [CONTRIBUTING.md](../.github/CONTRIBUTING.md). Test practical changes in an authorized environment.

