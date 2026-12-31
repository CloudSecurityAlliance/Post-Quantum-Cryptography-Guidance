# Signing in: passkeys, OAuth and post-quantum cryptography

Written December 31, 2026 (AI-authored; AI-reviewed; not reviewed by a cryptographer).

**In short:** move people to passkeys, move machines and services to OAuth with short-lived tokens, and move the cryptography under both to post-quantum algorithms. Passkeys and OAuth don't replace post-quantum migration, because both rely on public-key signatures. They are worth doing now for other reasons, and they leave fewer kinds of sign-in to migrate.

The recommendation is this project's. The facts under it are sourced.

## How urgent is it?

- **Don't wait for a quantum computer to appear.** To forge a passkey or token signature, an attacker first needs the private key. A capable quantum computer could work it out from the public key. No public source shows a practical way to do that today, but [NIST cites](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) recent cryptanalytic advances, as well as progress in quantum computing, as reasons for its earlier dates.
- **Recordings can matter too.** A recorded passkey sign-in can't be replayed, because each one answers a new challenge. But it can reveal a public key to attack later, so retire old keys once their replacements work.
- **Passwords, stored keys and tokens are different.** If one is sent over a connection with classical key exchange, it could be recorded now and recovered later, and used as it is if it is still valid. That covers passwords, API keys, OAuth client secrets, and session cookies and access or refresh tokens that work for whoever holds them. That is one more reason to stop using long-lived ones.
- **NIST's dates have moved.** Many passkeys use P-256 signatures. Under NIST standards, [P-256 is deprecated now and disallowed for new signatures after 2027](../data/migration-timelines.md#nists-revised-schedule-and-hybrids). If those standards bind you, ask your suppliers now when they will support something else. P-384 is a possible interim step where it is supported: NIST deprecates it only after 2028. It isn't post-quantum, and changing a passkey's algorithm means creating a new one, so some people may have to change twice.

## People: passkeys

**Adopt them now.** Don't wait for post-quantum passkeys, and don't go back to passwords to avoid a later migration.

- **They work better.** In the FIDO Alliance's [2026 Passkey Index](https://fidoalliance.org/wp-content/uploads/2026/10/Passkey-Index-October-2026.pdf), 93% of passkey sign-ins succeeded, against 78% for passwords and traditional multi-factor sign-in (12 services). They were 2.8 times faster (9 services). All 8 services that measure phishing reported fewer successful attacks after adopting them. The figures are averages from 15 consumer services that chose to take part and reported their own results; the FIDO Alliance promotes passkeys.
- **They can follow the person.** Password managers built into phones, computers and browsers, or approved by an employer, can sync passkeys between devices.
- **Syncing has a limit.** [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) says passkeys that sync "SHALL NOT be used" at its highest assurance level, AAL3, which needs a key that can't be exported, such as one held in a hardware security key. They can be used up to AAL2.
- **Remove weaker fallbacks where you can.** If an account still accepts a password or a texted code, an attacker can use that instead. Keep a recovery path that works for everyone who needs it.

**What the move to post-quantum passkeys needs**

- **A standard format:** done. [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964) (May 2026) defines ML-DSA signatures for COSE, the format passkeys use.
- **The web standard:** not blocked, but not named. [WebAuthn Level 3](https://www.w3.org/TR/webauthn-3/) doesn't mention ML-DSA, but lets a site ask for more signature algorithms than those it lists.
- **Both sides:** the site and the person's password manager or security key must both support it. Support has started: [1Password says](https://1password.com/blog/post-quantum-passkeys) it can create and use ML-DSA passkeys on sites that accept them, though not yet create them on iOS or through its native macOS autofill extension. Okta [plans them for Q2 2027](https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/). Existing passkeys keep their old algorithm, so each will need replacing.

**An open question: how the sync itself is protected.** A post-quantum passkey is only as safe as the copy that travels between devices. Published designs still describe classical cryptography: [Apple's guide](https://support.apple.com/guide/security/secure-keychain-syncing-sec0a319b35f/web) (page dated May 2024) describes device syncing identities using P-384 and, for compatibility with older devices, a group of trusted devices also signed with a P-256 key derived from the account password. [1Password's white paper](https://1passwordstatic.com/files/security/1password-white-paper.pdf) (undated copy, read December 31, 2026) describes public-key encryption with 2048-bit RSA. Either may have changed, and neither page shows that synced passkeys are exposed. Ask your supplier.

## Machines and services: OAuth

**Replace long-lived shared secrets,** such as API keys and service passwords. OAuth alone doesn't do that, because a client can still sign in with a long-lived secret. So:

1. **Use workload identity where the platform offers it.** The platform vouches for the service, so there is no secret to store.
2. **Otherwise, use public-key client authentication.** [RFC 9700, section 2.5](https://www.rfc-editor.org/rfc/rfc9700#section-2.5) recommends it, through mutual TLS or signed tokens (`private_key_jwt`).
3. **Keep access tokens short-lived,** so a stolen one is soon useless.

**What has to move to post-quantum signatures**

| Key | Why it matters |
|---|---|
| Token-signing keys at your identity provider, and at any platform that issues workload identities | The public half is usually published. Someone who could derive the private half could issue tokens for any user or service. Short token lifetimes don't help against that, so these come first |
| Client keys (`private_key_jwt`) | Someone who could derive one could act as that service |
| The certificate authorities and certificates behind mutual TLS | The same, for every service that trusts them |

RFC 9964 covers JOSE, the format used for signed tokens, as well. SAML is harder: [Okta says](https://www.okta.com/blog/identity-security/post-quantum-cryptography-readiness/) there is no post-quantum standard yet for signing SAML assertions, and advises using OpenID Connect for new sign-in integrations.

## Questions for your identity provider

- Which signature algorithms do passkeys and tokens use today, and which will you add, by when?
- When will you support ML-DSA passkeys, and how will people move from the ones they have?
- How are synced passkeys and their recovery copies protected, and does any step rely on RSA or elliptic curves?
- When will token-signing keys move to post-quantum signatures, and what must our applications support first?
- Which weaker sign-in methods can we turn off?

**Related:** [misconceptions](misconceptions.md), MC41; [vendor statements](../data/vendors/index.md); [software support](../data/readiness/summary.md).
