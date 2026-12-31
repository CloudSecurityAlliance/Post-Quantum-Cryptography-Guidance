# Questions from the community — December 14, 2026

What people asked each other on Hacker News and Reddit about post-quantum cryptography, and how others answered. It complements [questions from the news](questions-from-the-news.md), which covers what journalists and their sources ask, and it feeds the [strategy](STRATEGY.md).

A deeper pass on December 15, 2026 collected every comment in 121 Hacker News threads from 2010 on, with a summary of each: see [Hacker News threads](hacker-news-threads.md).

This note shows **which questions were asked**. It doesn't show how common each view is, how large any audience is, or which answers are correct.

## Method

Every source read for this note is logged, with how much of it was read, in [data/research-log](../data/research-log/README.md).

### Hacker News

- **Search.** Story titles since January 2024, for eight terms: post-quantum, post quantum cryptography, ML-KEM, quantum safe migration, harvest now decrypt later, PQC migration, X25519MLKEM768 and CNSA 2.0.
- **Stories read.** The comment trees of twelve stories, 2,805 comments in all:
  - **Seven from the December reaction**, December 2–8, 2026:
    - the NSA advisory story ([50730738](https://news.ycombinator.com/item?id=50730738), about 1,280 comments);
    - the industry joint statement ([50740554](https://news.ycombinator.com/item?id=50740554), about 410);
    - Cloudflare's 2027 target ([50744609](https://news.ycombinator.com/item?id=50744609), about 460);
    - Chrome's hybrid signing change ([50771154](https://news.ycombinator.com/item?id=50771154));
    - "I Have Post-Quantum Depression" ([50772938](https://news.ycombinator.com/item?id=50772938));
    - two Ask HN posts, about individuals' setups ([50806181](https://news.ycombinator.com/item?id=50806181)) and crypto exchanges ([50747535](https://news.ycombinator.com/item?id=50747535)).
  - **Five earlier**, for contrast:
    - "Post-quantum cryptography is too damn big" (March 2024, [39796349](https://news.ycombinator.com/item?id=39796349));
    - "ML-KEM Mythbusting" (November 2025, [46074183](https://news.ycombinator.com/item?id=46074183));
    - Let's Encrypt's post-quantum plans (June 2026, [48385114](https://news.ycombinator.com/item?id=48385114));
    - "Post-quantum encryption adoption" (November 29, 2026, [50693569](https://news.ycombinator.com/item?id=50693569));
    - "Post-quantum cryptography is still safe" (December 1, 2026, [50709585](https://news.ycombinator.com/item?id=50709585)).
- **Extraction.** Comments that ask a question were extracted from the top two levels of each tree; the small threads were read in full.
- **No scores.** The Hacker News API returns no score for comments, so nothing here says which Hacker News answers readers preferred.

### Reddit

The first page of comments, in Reddit's default order, read on December 14, 2026, from four threads chosen because they match this project's audiences:
- [r/sysadmin](https://www.reddit.com/r/sysadmin/comments/1yboby6/joint_statement_on_transition_to_postquantum/), on the joint statement;
- [r/msp](https://www.reddit.com/r/msp/comments/1yekvja/what_to_do_about_the_uncertainty_generated_by_the/), on client uncertainty after the NSA statement;
- [r/selfhosted](https://www.reddit.com/r/selfhosted/comments/1ybz9xf/nsa_advisory_recommendation_to_push_toward/), on the NSA advisory;
- [r/cybersecurity](https://www.reddit.com/r/cybersecurity/comments/1wsnf75/how_are_you_estimating_the_effort_for_postquantum/), on estimating migration effort.

Comments and scores were read on December 14, 2026 through a third-party Reddit API (ScrapeCreators, via Firecrawl), because Reddit blocked direct requests. Scores change over time and reflect agreement, not accuracy. No ranking is claimed beyond the scores given.

### Treatment and limits

- Comments are untrusted claims by anonymous people. They're used for *what people ask and believe*, not as evidence about risk.
- Points are paraphrased; usernames are omitted.
- Limits:
  - English-language forums only, whose readers lean technical;
  - threads chosen on purpose, not sampled;
  - only first pages of long Reddit threads;
  - one week after a news spike, so attention will shift;
  - extraction by question sentences may underweight statements.

## What people asked

1. **What are we supposed to do, exactly?** A question to this effect scored 70 in the r/sysadmin thread when read. The Ask HN post on individuals' setups (three replies) said most guidance so far targets enterprises and certificate authorities. People wanted a concrete next step for their own situation.
2. **Is this real, or marketing?** Many comments in the December threads asked whether the statements were marketing, a stock play or politics. Others:
   - some distrusted NSA advice, citing the Dual_EC_DRBG history;
   - some feared a backdoor in the new algorithms;
   - some dismissed the news outright;
   - the US statement's wording about AI ("SI") drew ridicule in r/sysadmin; the top comment on that page, scoring 699 when read, mocked it.
3. **What was found, and does it break anything now?** Readers were confused that problems were reported in research on some post-quantum algorithms, yet the advice was to move to them. They asked which algorithms and key sizes are affected, and whether anything is broken today.
   - Individuals asked whether to regenerate SSH keys, reissue certificates, or rotate passwords once synced to a cloud service ([50742605](https://news.ycombinator.com/item?id=50742605)).
   - Others asked whether post-quantum algorithms are any stronger than classical ones against AI-assisted *classical* attacks ([50731897](https://news.ycombinator.com/item?id=50731897)).
4. **What do I check?** Self-hosters asked how to configure web servers, SSH and VPNs for post-quantum key exchange, and whether guides exist.
5. **Is it all on vendors?** In r/msp:
   - some providers said there is nothing for them to do but wait for vendors;
   - others raised end-of-life firewalls and switches that will never get post-quantum support.

   In r/cybersecurity, people mentioned thousands of vendors with no way to estimate when each will ship, and few market-ready products.
6. **The hardest part isn't key exchange.** A Hacker News comment ([50730978](https://news.ycombinator.com/item?id=50730978)) made this point: hybrid key exchange can ship in a software update, but firmware signatures and hardware roots of trust can't easily be changed.
7. **How do we size it for leadership?** Answers in r/cybersecurity named:
   - internal CAs and home-grown applications with poor key management;
   - vendor appliances and hard-coded libraries;
   - a view that any estimate before an inventory is a guess.
8. **What data still matters in ten years?** Some readers doubted that "harvest now, decrypt later" applies to most businesses. One r/msp comment argued that unless clients hold data that stays sensitive for a decade or more, this is a vendor-management and patching timeline, not an emergency.
9. **What does it cost?** People asked about larger keys and signatures, CPU, which side bears the cost, hardware offload and licensing.
10. **Why not stack algorithms?** People suggested layering RSA, elliptic curves and a post-quantum algorithm.
11. **What about Bitcoin and other cryptocurrencies?** This came up often in the December threads. It's outside this project's scope, except as a digital-assets dependency for an organization.
12. **Whom can we believe?** People asked whether any cryptographers had gone on record, and what action they recommend. Links to named practitioners' write-ups were shared as useful breakdowns.

## Answers that drew agreement on Reddit

These scores show agreement, not correctness.
- **Updates do most of it, for most people.** A reply in r/selfhosted that scored 148 when read, the highest on that page, said this arrives mostly through updates: recent OpenSSH defaults to a post-quantum key exchange, and browsers use one for TLS. So staying patched and dropping very old clients is most of the work.

  That holds for default key exchange on updated software. It doesn't show that any particular connection is protected. It also doesn't cover signatures, certificates, firmware, or anything a person doesn't update.
- **A short checklist:** web proxy, SSH, VPN; know what's exposed and which versions it runs.
- **Inventory first, as an evergreen practice** that helps with every risk event, not only this one.
- **Calm, with direction:** the trajectory is unchanged, urgency is somewhat higher, and the job is to provide clarity. Y2K was offered as a precedent for a real problem mitigated by work.

## Wrong or risky answers seen (candidate test cases)

These are claims in comments, paraphrased except where quoted with a link. Each is a confusion the skills should correct gently; the [misconceptions catalog](misconceptions.md) gives the full corrections (in order: MC09 and MC10, MC14, MC07, MC13, MC25, MC17):
- **Use RSA 4096 and enforce TLS 1.3, offered as the post-quantum fix.** A bigger RSA key doesn't resist a quantum computer, and TLS 1.3 alone doesn't mean post-quantum key exchange.
- **If it's only on your local network, don't worry.** Exposure depends on who can record the traffic and how long the data matters, not only on whether it reaches the internet.
- **The attack would take longer than the age of the universe.** This mixes the December lattice research with attacks on RSA and elliptic curves, which are different questions.
- **My sites already use post-quantum certificates.** This likely confuses post-quantum key exchange, which is widely deployed, with post-quantum certificates, which mostly aren't.
- **"Any stacked encryption scheme is as strong as its strongest link"** ([50752851](https://news.ycombinator.com/item?id=50752851)). Hybrid constructions need a sound combiner and analysis for the application; stacking isn't automatically safe. See NIST IR 8547, section 3.2.
- **There's nothing to do; vendors will handle it.** This is partly true for many small organizations. It still leaves asking vendors for dates, tracking them, and planning replacements before the last practical window closes, especially for devices that will never be updated.

## What this means for the skills

This section is the design author's analysis. Proposed changes are recorded as issues before anyone acts on them.

- **The first answer should be a specific next step,** or a direct answer when no action is needed. The cases should test this within the first substantive reply.
- **Credibility is part of the job.** When someone asks *is this real?*, answer with primary sources, what is and isn't established, and why hybrid hedges, with its limits. Don't dismiss the question, and don't amplify it.
- **Individuals and self-hosters asked repeatedly.** They need a short, honest answer about what updates cover and what they don't. This note doesn't establish how many there are.
- **Managed providers field these questions for clients,** and some believe there is nothing for them to do. Both sides of the client-provider handoff need testing.
- **Signatures, firmware and hardware roots of trust are where waiting is riskiest.** Cases should cover them alongside TLS.
- **The confusions above become behavior cases,** in a follow-up issue.
