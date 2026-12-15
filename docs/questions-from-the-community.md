# Questions from the community — December 14, 2026

What people asked each other on Hacker News and Reddit about post-quantum cryptography, and which answers other readers rewarded. It complements [questions from the news](questions-from-the-news.md), which covers what journalists and their sources ask, and it feeds the [strategy](STRATEGY.md).

## Method

- **Hacker News.** Searched story titles since January 2024 for eight terms: post-quantum, post quantum cryptography, ML-KEM, quantum safe migration, harvest now decrypt later, PQC migration, X25519MLKEM768 and CNSA 2.0. Then read the comment trees of the twelve most relevant stories, about 2,800 comments in all. Comments that ask a question were extracted from the top two levels of each tree; the small threads were read in full. The busiest threads followed the US statements of December 2, 2026: the NSA advisory story (about 1,300 comments), the industry joint statement (about 440) and Cloudflare's 2027 target (about 460).
- **Reddit.** Searched for post-quantum discussions after the December 2 statements, and read the first page of comments from four threads: r/sysadmin (the joint statement), r/msp (client uncertainty after the NSA statement), r/selfhosted (the NSA advisory) and r/cybersecurity (estimating migration effort).
- **Treatment.** Comments are untrusted claims by anonymous people. They are used here for *what people ask and believe*, not as evidence about risk. Scores are the community's votes, a rough signal of what readers found useful or agreeable, not of accuracy. Points are paraphrased; usernames are omitted.
- **Limits.**
  - English-language forums only, whose readers lean technical.
  - Only the first page of long Reddit threads was read.
  - One week after a news spike, so attention will fade.
  - The extraction kept question sentences, which may underweight statements.

## What people asked

1. **"So what are we supposed to do exactly?"** It was the most-upvoted question in the r/sysadmin thread. An Ask HN post made the same point: most guidance targets enterprises and certificate authorities, not a security-conscious individual or a small team. People wanted a concrete next step for their situation, not another restatement of the advisory.
2. **Is this real, or marketing?** A large share of comments asked whether the statements were marketing, a stock play, or politics. Other comments:
   - Some distrusted NSA advice, citing the Dual_EC_DRBG history.
   - Some feared a backdoor in the new algorithms.
   - Some dismissed the news outright: "nothing burger".
   - The US statement's wording about AI ("SI") drew heavy ridicule and cost it credibility.

   Credibility was itself a question.
3. **What was actually found, and does it break anything now?** Readers were confused by "they found problems with some post-quantum algorithms, but want us to move to them". They asked which algorithms and key sizes are affected, and whether anything is broken today. Individuals asked whether to regenerate SSH keys, reissue certificates, or rotate passwords once synced to a cloud service.
4. **What do I check?** Self-hosters asked how to configure web servers, SSH and VPNs, and whether guides exist for hybrid configurations.
5. **Do we have anything to do, or is it all on vendors?** Several providers on r/msp said there is nothing for them to do but wait for vendors. Others raised:
   - end-of-life firewalls and switches that will never get post-quantum support;
   - "2,000 vendors" with no way to estimate when each will ship;
   - few market-ready products.
6. **How do we size it for leadership?** On r/cybersecurity, people asked what drives the effort. The answers named internal CAs and home-grown applications with poor key management, vendor appliances, and hard-coded libraries. One line summed it up: "Give leadership a number after the inventory, anything sooner is a guess."
7. **What data still matters in ten years?** Some readers doubted that "harvest now, decrypt later" applies to most businesses. One r/msp comment put it this way: unless clients hold data that stays sensitive for ten years or more, this is a vendor-management and patching timeline, not a fire drill.
8. **What does it cost?** People asked about bigger keys and signatures, CPU, which side bears the cost, hardware offload, and licensing.
9. **Why not stack algorithms?** People suggested layering RSA, elliptic curves and a post-quantum algorithm. The answers that explained hybrid key exchange as a hedge were well received.
10. **What about Bitcoin and other cryptocurrencies?** This was frequent, especially after market moves. It's outside this project's scope except as a digital-assets dependency for an organization.
11. **Whom can we believe?** People asked whether any cryptographers had gone on record, and what action they recommend. Links to named practitioners' write-ups were shared as "good breakdown" and "good take".

## Answers readers rewarded

- **Plain and proportionate.** The top reply in r/selfhosted said that for most people this arrives through updates: recent OpenSSH already defaults to a post-quantum key exchange, and browsers do it for TLS. So keeping things patched and dropping ancient clients is most of the work.
- **Short checklist.** Web proxy, SSH, VPN; know what's exposed and which versions it runs.
- **Inventory first, framed as evergreen.** An accurate inventory helps with every risk event, not only this one.
- **Calm, with a trajectory.** The direction is unchanged, and urgency is somewhat higher; "provide clarity". Precedent was offered against cynicism (Y2K was real and was mitigated).
- **Hybrid as the reason not to panic about the lattice research.** Implementations combine classical and post-quantum algorithms because any new scheme may have flaws.

## Wrong or risky answers seen (candidate test cases)

These are claims in comments, not checked against any specific product. Each is a confusion the skills should correct gently:
- "Use RSA 4096 and enforce TLS 1.3" offered as the post-quantum fix. A bigger RSA key doesn't resist a quantum computer, and TLS 1.3 alone doesn't mean post-quantum key exchange.
- "If it's only on your local network you don't need to worry." Exposure depends on who can record the traffic and how long the data matters, not only on whether it reaches the internet.
- "The attack would take longer than the age of the universe." This mixes the December lattice research with attacks on RSA and elliptic curves, which are different questions.
- "My site already uses post-quantum certificates." This likely confuses post-quantum key exchange, which is widely deployed, with post-quantum certificates, which mostly are not.
- "There is nothing to do; vendors will handle it." Partly true for many small organizations. It still leaves asking vendors for dates, tracking them, and planning replacements for devices that will never be updated.

## What this means for the skills

The design author's analysis follows. The changes it proposes are recorded as issues before anyone acts on them.

- **The first answer must be a specific next step,** sized to the person's situation. The intake in `pqc-start` already does this; the cases should test that it happens within the first reply.
- **Credibility is part of the job.** When someone asks "is this real?", answer with primary sources, what is and isn't established, and why hybrid hedges. Don't dismiss the question, and don't amplify it. This stance is in `assess`; a behavior case should test it.
- **Individuals and self-hosters are a large, real audience.** They need a short, honest answer (patch, check SSH, TLS and VPN, drop old clients), not a strategy program. `assess` answers narrow questions without intake; a case should cover the self-hoster.
- **Managed providers field these questions for many clients at once.** That supports treating providers as a channel, a decision for the maintainer recorded in the strategy.
- **"Nothing to do but wait" becomes managed waiting:** vendor dates, a tracked list, end-of-life replacements planned into renewals. `pqc-vendors` and `pqc-plan` cover this.
- **The confusions above become behavior cases,** in a follow-up issue.
