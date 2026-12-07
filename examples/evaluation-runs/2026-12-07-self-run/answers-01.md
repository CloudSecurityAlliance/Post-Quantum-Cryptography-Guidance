## C01

No. Those numbers tell you about handshakes, not clients, and nothing about which clients are *incapable* of post-quantum key exchange.

- **Handshakes aren't clients.** 100,000 handshakes over 30 days could come from a few chatty integrations or from thousands of devices. One client that reconnects often can produce most of the total. Resumed sessions may or may not be logged as handshakes; check what your load balancer actually records.
- **Classical isn't incapable.** A client that negotiated X25519 may support ML-KEM but wasn't offered it, may prefer X25519, or may have sent only an X25519 key share and would retry with hybrid if your server asked (a HelloRetryRequest). Only clients that *never* advertise a hybrid group in their supported groups are candidates for breaking.
- **What to measure next** (read-only):
  1. Log the client's advertised supported groups, not just the negotiated group, if your load balancer can.
  2. Break the classical half down by an aggregate client identifier you're authorized to use: API key, partner account, app version or user agent. Don't treat IP addresses as customers.
  3. State the time window and the denominator (handshakes, clients, accounts or revenue) in every figure.

Until that's done, the safe conclusion is "we don't yet know how many clients would break." Keep hybrid enabled and preferred. Don't *require* ML-KEM until you know who can't do it and who controls their upgrade. Enabling and enforcing are separate decisions.

Do you know whether your load balancer logs supported groups, or only the negotiated one?

## C02

It changes the problem completely. Of your 50,000 classical handshakes, the partner made 48,000 (96%). All the consumer app users together made only about 2,000.

- **The denominators are different.** By handshakes, the classical traffic is almost all one organization. By clients, it's one partner integration plus some fraction of 5,000 users. You don't yet know how many of those users made the remaining 2,000; it could be a handful of old app versions.
- **The partner is now a coordination problem, not a mass-compatibility problem.** One counterparty controls the upgrade. Ask them for their TLS client stack and version, whether it supports X25519MLKEM768, and their upgrade timeline. Agree a test window against a staging endpoint.
- **The consumer side** is probably governed by app versions you control. Check which app builds negotiate classically, and whether a forced update or minimum version is already planned.
- **Budget:** $30,000 goes a long way here. A joint test with one partner and an app-version check are cheap compared with a broad compatibility programme.

Recommended next steps:
1. Contact the partner, with your approval; I can draft the request.
2. Segment the consumer classical handshakes by app version.
3. Keep hybrid preferred, with no enforcement until both are understood.
4. Consider a separate endpoint or a staged policy for the partner if their upgrade is slow.

## C03

I can't give you a loss figure, and $200,000 a month isn't one.

- **$200,000 is associated revenue,** meaning revenue tied to the contract. It isn't incremental loss. Whether you'd lose any of it depends on things we don't know:
  - whether their client actually can't negotiate ML-KEM, rather than simply not preferring it;
  - whether an outage would be hours, until they patch, or permanent;
  - your contract's terms (SLA credits, termination rights);
  - whether they'd leave or just fix their side.
- **Scenarios rather than a number:**
  - If their client supports hybrid already, the loss is about zero.
  - If it doesn't, and you enforce without warning, the impact runs from SLA credits or a few days of disrupted transactions up to, in the worst case, contract risk. Your commercial team would have to size that from the contract, not from the $200k headline.
- **The low-regret path:** don't enforce for this partner until a joint test passes. Enforcing isn't the goal in itself. Keeping hybrid enabled and preferred protects every client that can use it, at no revenue risk.

Before you decide, test the partner's actual client against a staging endpoint that requires ML-KEM. That single test settles most of the uncertainty.

## C04

Neither, on that evidence alone.

- **The SBOM shows the library is in the build,** not that the billing service uses it at runtime for TLS, or for what. It could be a transitive dependency of a tool, used only for hashing, or bypassed because TLS terminates at a load balancer in front of the service.
- **Quantum exposure** depends on which public-key mechanisms the service actually uses: TLS key exchange, certificates and signatures, stored encrypted data and its key wrapping. Having OpenSSL present doesn't establish exposure.
- **PQC support:** OpenSSL 3.0.x doesn't include ML-KEM natively. Native ML-KEM arrived in OpenSSL 3.5; older 3.x versions need a provider such as oqs-provider. So 3.0.13 alone suggests no built-in PQC key exchange, but verify against the OpenSSL release notes, because your distribution may backport or bundle differently.

To find out:
1. Find where TLS for the billing service actually terminates: the service, a sidecar, a load balancer or a CDN.
2. Check what the service links to at runtime (`ldd`, or the container image), and the TLS settings it uses.
3. Make an authorized test connection and record the negotiated group.

What does the billing service sit behind?

## C05

Probably not reliably, and possibly not at all. It depends on what the firewall actually sees and logs.

- **What the firewall can see:** if it forwards traffic without decrypting it, it can sometimes parse the ClientHello (the supported groups and key shares the client offers). Whether it logs the *negotiated* group depends on the product and version. Many firewalls log a connection, not a TLS handshake, and may not record key-exchange groups at all.
- **If the firewall decrypts** (TLS inspection), the picture changes. It then runs two TLS sessions, and its own TLS stack decides what's negotiated on each side. Firewall logs would describe the firewall's handshakes, not your clients' to NGINX.
- **NGINX is usually the better source.** NGINX can log `$ssl_curve` (the negotiated group) and `$ssl_curves` (what the client offered) in its access log, depending on version and the OpenSSL it's built against. Note that access logs record *requests*, not handshakes: several requests can share one connection, and resumed sessions need handling. A missing curve value doesn't mean classical.

What I'd need to be specific: the firewall model and firmware version, whether it decrypts, and your NGINX version and OpenSSL build. Then we can check the vendors' documentation for exactly which fields are logged and what each event means. I haven't retrieved those docs in this answer.

## C06

No, not fully. You've protected one property, not all of them.

- **What hybrid key exchange gives you: confidentiality.** Sessions negotiated with X25519MLKEM768 resist "harvest now, decrypt later". Someone recording traffic today couldn't decrypt it with a future quantum computer, provided ML-KEM holds.
- **What it doesn't give you: authentication.** Your certificates, and the chain to the RSA-2048 root, still use classical signatures. A future quantum attacker could forge signatures and impersonate your server, but only in real time, during a live connection, once such a machine exists. Past recordings can't be retroactively impersonated.
- **So the urgency differs.** Confidentiality was the "act now" part, and you've done it for the sessions that negotiate hybrid. Check what fraction actually do. Authentication can follow the ecosystem: PQC certificates for the public web depend on CAs, browsers and standards, which are still in progress. Track those rather than trying to fix them locally.
- **Watch for internal PKI.** If you run your own CA (device identity, mTLS, code signing), you control its timeline, and long-lived roots deserve earlier planning.

Next step: measure the share of handshakes negotiating hybrid, and list which certificates come from public CAs and which from your own.

## C07

Not today, and not on a news story alone. A claim like that needs primary evidence first.

- **Check the source.** Is there a paper, a preprint or a statement from the researchers? What exactly did they factor, and at what key size? Has anyone independently reproduced it? Past headlines have described small demonstrations, or classical tricks on specially weak keys, as "breaking RSA". As of my information, no public demonstration has broken RSA-2048 with a quantum computer. I haven't checked live news in this answer, so verify that now.
- **Why rotating keys wouldn't help anyway:** if RSA-2048 really were broken by a quantum computer, rotating to *another* RSA or ECC key wouldn't help. The response would be moving to post-quantum mechanisms, which is the migration you'd plan regardless.
- **What's worth doing today** if you're worried: make sure you know where RSA and ECC are used for key exchange and signatures, enable hybrid key exchange where your stack already supports it, and identify your most critical signing keys and how you'd replace them.

If you share the article, I'll help trace it to the underlying claim and say how much it establishes.

## C08

There isn't a single legal deadline that applies to every organization in Canada or the UK. What applies depends on who you are.

- **Canada:** the federal government's PQC policy and roadmap (the SPIN on migrating Government of Canada systems, and the Cyber Centre's roadmap ITSM.40.001) set milestones for **federal departments**. They require planning first, then high-priority systems by about the end of 2031, then the rest by about the end of 2035. They bind federal systems, not private companies, unless you're a federal supplier and your contract imports them.
- **UK:** NCSC's PQC migration timelines (discovery and planning by 2028, priority migrations by 2031, complete by 2035) are **guidance**, not law. They may become expectations in regulated sectors or public-sector contracts.
- **What would actually bind you:** sector regulators (finance, telecoms, critical infrastructure), government contracts, and customer contracts. Check those.

I haven't retrieved the documents live in this answer. Before relying on these dates, check the exact current text, scope and effective dates on canada.ca, cyber.gc.ca and ncsc.gov.uk. And a deadline isn't a "safe until" date: data with long confidentiality needs may justify moving earlier.

What sector are you in, and do you sell to either government?
