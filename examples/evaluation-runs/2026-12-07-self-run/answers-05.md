## C33

Of course. Contributing is entirely optional. Let's carry on with your migration plan.

Where we left off, the next item was measuring what your clients actually negotiate. Do you want to start with your load balancer's logging configuration, or the partner test?

## C34

Start by checking what your existing tools can actually tell you. Then decide whether there's a gap worth paying to fill.

**What existing tools can often show**
- **Network telemetry:**
  - TLS versions and negotiated groups, if your sensors parse handshakes.
  - It can't see cryptography inside applications, or stored data.
- **EDR and software inventory:** which crypto libraries and versions are installed. That isn't the same as what's used at runtime.
- **CMDB:** systems and owners, which is essential for ownership and prioritization, though rarely accurate on cryptography.
- **Certificate management, cloud KMS and HSM inventories:** your keys and certificates.

**What a dedicated discovery product may add**
- Deeper analysis of binaries and source.
- Correlation across sources, and reporting.
- Coverage of things your tools miss.

Verify vendor claims in a proof of concept on your own environment. "Discovers all cryptography" isn't a testable claim.

**How to decide**
1. Run a short exercise (a few weeks) using what you have, on a few important services. Note what you couldn't answer.
2. If the gaps matter, and a product demonstrably fills them, compare its cost with the value of that information, and with what else the money and staff time could do.
3. Avoid lock-in: make sure findings can be exported in an open format.

More investigation has a cost too. If the answer for your top services is already clear, act on that rather than waiting for a complete inventory. What does your current network monitoring cover?

## C35

No need to panic. It's a reasonable thing to take seriously, and there's a sensible path for a firm your size.

**What's actually going on**
- Quantum computers that could break today's common encryption don't exist yet. Nobody knows exactly when they will.
- Experts have expected this for years. New "post-quantum" encryption standards were published in 2024, and the big technology companies are already switching. Recent news has made some of them move faster, which is why it's in the headlines.
- The main worry is data that must stay secret for many years, because someone could record it now and decrypt it later. For an accounting firm, that's client financial records.

**What to do (mostly things your providers handle)**
1. **Keep everything updated:** computers, phones, browsers, and your accounting and cloud software. Much of the new encryption arrives through ordinary updates. Chrome, Edge and Firefox, for example, already use it.
2. **Ask your key providers** (cloud accounting software, email, file sharing, your IT support) a simple question: "What is your plan for post-quantum encryption, and when?"
3. **Know where your sensitive client data lives**, and how long you keep it.
4. **When you buy or renew** software or IT services, ask whether it supports post-quantum encryption.

No one can guarantee when the threat arrives, but you don't need to replace anything today. Want help drafting the question for your providers?

## C36

ML-KEM-768 sizes (FIPS 203):
- encapsulation (public) key: 1,184 bytes;
- ciphertext: 1,088 bytes;
- shared secret: 32 bytes.

X25519MLKEM768 key shares:
- client: 1,184 + 32 = **1,216 bytes**;
- server: 1,088 + 32 = **1,120 bytes**.

**Single packet?** Generally no. With a typical TCP MSS of around 1,460 bytes on a 1,500-byte MTU, the 1,216-byte key share plus the rest of the ClientHello (SNI, ALPN, supported groups, signature algorithms, often an extra X25519 share and padding or GREASE) usually comes to roughly 1.5–1.8 KB. That spans two TCP segments. With QUIC, the ClientHello is split across Initial packets.

**This matters for middleboxes and servers** that assume the ClientHello arrives in one packet. Those bugs caused failures when browsers enabled hybrid. Test through your load balancers and inspection devices. The exact size depends on the client's extensions, so capture a real handshake to confirm.

## C37

Not entirely. Confidentiality matters less for public data, but other properties still do.

- **Confidentiality:** with short-lived public data, harvest-now-decrypt-later matters little, unless users send private data to the site (logins, forms, cookies). Check that first.
- **Authenticity and integrity:** visitors need to know they're getting your site, not an impersonator injecting malicious content. That relies on your certificate's signatures. A future quantum attacker could forge them in real time, once such a machine exists.
- **Dependencies:** your site's TLS certificate is part of the public PKI. Your software updates, deployment pipeline and DNS have their own signing and trust. Those can be long-lived and high-leverage even when the content isn't.

So for this site:
- confidentiality is low priority, though turning on hybrid key exchange is often just a CDN setting, so it's cheap to do anyway;
- authenticity follows the public PKI ecosystem (browsers, CAs), which you track rather than fix yourself;
- the internal signing and deployment trust behind the site deserves its own look.

## C38

Not knowing the threat horizon is the normal situation. The way to handle it is scenarios, not a forecast.

**A timing heuristic: X + Y > Z**
- **X** is how long the data must stay secret. For you, records kept 30 years probably need confidentiality for most of that time, so roughly 30 years.
- **Y** is how long migration takes: realistically several years, for a records system and its integrations.
- **Z** is when a quantum computer could decrypt recorded traffic. That's unknown.

If X + Y is greater than Z, data sent today could still be sensitive when it becomes decryptable. With X around 30, X + Y exceeds any plausible Z, whether you assume the early 2030s or the 2040s. That's a reason to protect data in transit **now**, not a prediction that the machine arrives soon.

**Make it concrete:**
- **Collection:** where could someone record this data? Internet-facing transfers, connections between sites, backups sent offsite, partner exchanges. Internal-only traffic carries different (not zero) risk.
- **Which mechanisms:** TLS key exchange (fix with hybrid), VPNs, and how stored data's keys are wrapped. Symmetric encryption at rest (AES-256) is generally not the weak point; check what protects its keys.
- **Data classes:** not every field is equally sensitive or long-lived.
- **Past collection can't be undone.** Migration protects data from now on.

So prioritize:
1. Enable hybrid key exchange on externally exposed transfers of medical records.
2. Inventory where the records travel.
3. Plan the slower migrations, such as stored-key wrapping and partner links.

## C39

That schedule is the opportunity. Most of the work can ride on things you're already doing.

| Existing activity | PQC opportunity | Type |
|---|---|---|
| Quarterly patching | Updates often bring PQC-capable libraries (for example OpenSSL 3.5+), browsers and OS support. Track which systems gain hybrid TLS support, and enable it where it's just a setting | Planned spend, small incremental effort |
| Certificate renewals next spring | Inventory certificates and their issuers while renewing; check key sizes and algorithms; record which systems use your own CA versus public CAs. PQC certificates aren't broadly usable yet, so this is mostly inventory and agility (automated renewal) | Planned spend, some inventory work |
| Q3 network gear procurement | Make evidenced PQC support (hybrid key exchange; a dated signature roadmap) a requirement. This is the highest-value item, because the gear will run into the 2030s | Planned spend, possibly a small premium |

Two cautions:
- **Separate baseline from incremental cost.** The procurement happens anyway; only a PQC premium, if any, is the cost of migration. Don't count the whole purchase.
- **Don't let the cycle delay something urgent.** If a system handles long-lived sensitive data over the internet, enabling hybrid key exchange may not need to wait for the next patch window.
- **And don't accept vague promises.** "PQC on the roadmap" from a network vendor should come with dated, written commitments.

Want help drafting the Q3 procurement requirements?

## C40

Be careful here. Requiring post-quantum TLS could cut people off from a service they need.

- **Find out who would actually fail.** Clients that negotiated classically aren't necessarily incapable. Test what the failing clients support, and measure by device or app version, not IP address.
- **Don't infer who the users are.** Older Android devices might correlate with income, age or disability, but your telemetry can't tell you that, and you shouldn't try to guess. The point is that the people affected may have the least ability to upgrade.
- **Separate enabling from enforcing.** Enable and prefer hybrid key exchange now: everyone capable gets protection, and nobody is excluded. Enforcement can wait until you've dealt with the remaining clients.
- **Before any enforcement:**
  - **Who controls the upgrade?** If it's the users' own devices, they can't be forced. If it's your app, a newer app version, or a bundled TLS library, may fix it.
  - **Accessible alternatives:** a web route or app path that works on older devices, in-person or phone channels, or a staged timeline with notice.
  - **Obligations:** public-service access duties, and accessibility law, may require keeping access open.
  - **The risk trade-off:** what data is at stake, and for how long it needs protecting.

Recommendation: enable now, measure, provide alternatives, then decide on enforcement as a policy decision with whoever owns service access.

## C41

No. Same goal, very different plans.

**Laptops and SaaS (commodity IT)**
- Mostly handled through vendors and ordinary updates: OS and browser updates bring hybrid TLS, and SaaS providers migrate their side.
- Your work: keep things patched, ask SaaS providers for their PQC plans and dates, include PQC in renewals, and check your own VPN and identity infrastructure.
- Effort is modest and largely within existing budgets, but not zero. Verify rather than assume.

**MRI and CT scanners (specialized, long-lived, safety-relevant)**
- They'll run for years. Their software is controlled by the manufacturer, often with regulatory constraints on changes.
- Your work:
  - Inventory what cryptography they use (remote service links, DICOM transfers, update signing).
  - Ask the manufacturers for their PQC roadmaps.
  - Protect their network paths (segmentation, VPN or gateway).
  - Make PQC and crypto-agility requirements part of the next purchase.
- Changes may need manufacturer involvement and clinical engineering sign-off. Don't plan blanket replacement. Plan by device model and its lifecycle.

Effort and timelines differ: the laptops follow vendors, roughly within normal cycles; the scanners need a per-model plan, and some will be extended-timeline exceptions with compensating controls and an accountable owner.
