# Questions people are being asked — December 14, 2026

**Research note for [#104](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/104).** It lists the post-quantum questions that news coverage from late November to mid-December 2026 is likely to put to people at work: who asks whom, and what they ask. The skill uses them as entry points and test cases. This is a reading of news coverage and published guidance, not a survey of what people actually asked.

The maintainer asked for it: "let's research what is the news media saying and what questions are likely to come up from it. I would assume things like what is our plan for going to post quantum crypto or how are we dealing with this? Some variation of that, right? Like we need to help them understand the problem and come up with a response and a plan for it".

For what happened, see the [current situation briefing](intelligence.md). In short: AI companies disclosed research affecting some cryptography, NSA advised national security systems to "immediately accelerate" the transition, and large technology companies backed the advice in a joint statement. All of this came on December 1–4, 2026. The coverage reached general news (BBC, CNN, Reuters, The Guardian, The New York Times, CNBC, Fortune), so the questions now reach executives, boards and small businesses, not only security teams.

## Method

- **Searched:** news results for the month to December 14, 2026, covering post-quantum cryptography, "harvest now, decrypt later", boards and CISOs, small businesses and managed providers, vendors, insurers and regulators. Read in full: BBC, Fortune, Business Insider, Raconteur, the CISA page for the vendor-questions guidance, and summaries of an Insurance Business and a National Law Review article. Other sources are cited from search excerpts and say so.
- **Not verified here:** claims a source reports but this note didn't check against the primary text, marked *(as reported)*.
- **Commercial interest:** many authors sell post-quantum products or services, so their framing may favor urgency. This note uses them for *what questions are being raised*, not as evidence of risk.

## The questions, by who asks whom

### Leadership asks security (or IT, or the managed provider)

| Question | Where it shows up |
|---|---|
| "Are we affected? Has encryption been broken?" | [BBC, December 3](https://www.bbc.com/news/articles/c6wy4gxvxnj1o): the announcement "does not tell us that today's encryption has suddenly been broken" (a Forrester analyst). [Business Insider, December 14](https://www.businessinsider.com/ai-encryption-cybersecurity-quantum-computing-cryptography-nsa-interview-2026-12): a mathematical weakness is not a practical attack. |
| "How worried should we be?" | BBC's headline question. |
| "What's our plan?" / "How are we dealing with this?" | A Cisco customer post titled ["From 'Are We Ready?' to 'Here's Our Plan'"](https://blogs.cisco.com/customerexperience/from-are-we-ready-to-heres-our-plan-quantum-readiness-roadmap-with-cisco-iq) (December 2026, search excerpt). [Fortune, December 7](https://fortune.com/2026/12/07/ai-encryption-threat-akamai-ceo-tom-leighton/) quotes Akamai's CEO advising leaders who haven't yet called their security chief to do so, "probably not waiting until Monday morning". |
| "Who is looking after this, and what do they need?" | [Raconteur, December 1](https://www.raconteur.net/technology/harvest-now-decrypt-later-why-quantum-readiness-starts-with-leadership): the author would ask a leadership team "Who is looking after this for us, and what do they need from us to get started?" |
| "Should we rush a fix?" | Fortune, December 7: the Akamai CEO warns that emergency upgrades mean "you cut corners". |
| "Is this another Y2K?" | [CNBC, December 11](https://www.cnbc.com/2026/12/11/quantum-computing-digital-security-threat.html), quoting Palo Alto Networks' CEO: "like a Y2K event". |
| "What's the deadline: 2027, 2031 or 2035?" | BBC: NCSC advises moving by 2031. Raconteur: NCSC's 2028, 2031 and 2035 milestones and NIST's 2030 and 2035 dates. [A comparison of NIST, NSA and BSI dates](https://shattered.io/post-quantum-cryptography-deadlines-nist-vs-nsa-vs-bsi-dec-10/) (search excerpt). |
| "What will it cost?" | BBC quotes Thales: an initial cost, then "doesn't need to be a huge costly undertaking". Raconteur: fund it through normal investment cycles. |
| "Does this affect our digital assets?" | [Reuters, December 3](https://www.reuters.com/legal/government/crypto-prices-sink-us-tech-companies-sound-quantum-security-alarm-2026-12-03/): the crypto market fell below $2 trillion after the warnings. |

### Boards and governance

| Question | Where it shows up |
|---|---|
| "Who owns this? Is it on the risk register?" | Raconteur: name a senior owner with authority across teams, and add quantum risk to the risk register. |
| "Are critical suppliers planning, and do our contracts cover it?" | [National Law Review, November 2026](https://natlawreview.com/article/quantum-readiness-boardroom-issue-post-quantum-cryptography-migration-roadmap), under questions boards should ask (search excerpt). |
| "Which data needs protecting for how long?" | Raconteur: a business decision, not only a technical one. Ask business owners "how long their most important data needs to remain confidential". |

### Customers and partners ask a provider

| Question | Where it shows up |
|---|---|
| "What is your post-quantum roadmap?" | [Cloudflare, December 3](https://blog.cloudflare.com/project-quantum-leap) *(as reported by [Hospitality Net](https://www.hospitalitynet.org/opinion/4135966/harvest-now-check-out-later))* will require critical vendors to protect its data with post-quantum cryptography: a supplier obligation. |
| "Is my bank (or other provider) post-quantum secure?" | Business Insider, December 14, headline: "Have you asked your bank about post-quantum security? Maybe you should". |

### An organization asks its vendors or managed provider

| Question | Where it shows up |
|---|---|
| A structured set of vendor-readiness questions | [CISA, ASD's ACSC and NSA, "Post-Quantum Questions to Ask Your Vendors", November 5, 2026](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors) ([full text at ASD](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)). It comes with a quick-reference list, for procurement, renewals and vendor assurance. It tests whether a vendor understands the risk, is transparent about its cryptography, and supports a timely, cost-effective transition. CISA tags it for small and medium businesses among others. |
| "Do you have a cryptographic inventory for our service? Which NIST standards, where? For encryption, signatures or both? What will you require of your suppliers?" | [Hospitality Net, December 2026](https://www.hospitalitynet.org/opinion/4135966/harvest-now-check-out-later), with examples of good and worrying answers. A worrying answer is "Our product is quantum-proof" with no standard named. |
| "Do you have a roadmap, and when?" at every renewal | [Spiceworks, December 2026](https://www.spiceworks.com/security/q-day-just-got-closer-heres-what-changed/) (search excerpt). |

### Insurers, regulators and auditors ask the organization

| Question | Where it shows up |
|---|---|
| "Do you have a cryptographic inventory and a migration plan?" at renewal | [Insurance Business, December 11](https://www.insurancebusinessmag.com/us/news/cyber/postquantum-migration-the-questions-your-clients-will-face-at-renewal-600849.aspx): insurers want clear strategies as clients approach 2027 renewals. Being unprepared may affect claims *(as reported)*. |
| "Do bank examinations capture quantum risk?" | [FDIC](https://postquantum.com/quantum-policy/fdic-pqc-bank-examinations/) *(as reported, December 2026)*. Financial supervisors are tracked in [#94](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/94). |
| "Start now, even without a deadline" | [IOSCO report](https://postquantum.com/quantum-policy/iosco-quantum-report-deadline/) *(as reported, November 2026)*. |

### Practitioners ask themselves, or their peers

| Question | Where it shows up |
|---|---|
| "Where is our cryptography?" | Business Insider: "I'm not so sure that companies are even aware of where cryptography is used". |
| "What first?" | Inventory first: Raconteur, the National Law Review roadmap, and others. |
| "Is the new cryptography safe, after the lattice research?" | [Al Jazeera, December 1](https://www.aljazeera.com/economy/2026/12/1/anthropic-unveils-algorithm-that-could-theoretically-break-post-quantum-enc) and [Scientific American, November 30](https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/). Al Jazeera quotes a cryptographer: "the biggest mistake organisations could make right now would be slowing down the transition". See the [NCSC statement](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research) and the project's [lattice-confidence lead](intelligence.md). |
| "Is 'harvest now, decrypt later' real or marketing?" | [Blocks and Files, December 11](https://www.blocksandfiles.com/security/2026/12/11/ctera-harvest-now-decrypt-later-is-not-fud/5316017): an exchange between a journalist and a vendor CTO. |
| "What about signatures?" | "Trust now, forge later": [Recorded Future, December 2026](https://www.recordedfuture.com/research/post-quantum-cryptography-migration) (search excerpt), Raconteur, and [Israel's draft guidance](https://postquantum.com/security-pqc/israel-trust-now-forge-later-pqc-guidance/) *(as reported)*. |

### The public

| Question | Where it shows up |
|---|---|
| "Should I worry? What can I do?" | BBC quotes the UK prime minister: "The best thing the public can do is keep their devices up to date". |

## Patterns (the design author's analysis)

1. **The question that matters most comes from leadership: "are we affected, and what's our plan?"** The news reached executives, and most organizations have nothing to show. A poll at one vendor's webinar (Raconteur) found 73% "aware of the issue but had no formal plans". That's a small, self-selected sample, but it fits the coverage.
2. **The coverage pulls two ways at once.** On one side: "immediately", "not waiting until Monday". On the other: "one should not panic" (Business Insider), and emergency upgrades "cut corners" (Fortune). The skill's stance, calm with urgency, answers both.
3. **Outside pressure arrives through contracts.** Insurers at renewal, customers' supplier requirements (Cloudflare's flow-down), regulators and examiners. "Someone outside asked us for evidence" is a common way in.
4. **Vendor accountability has an authoritative question set.** The CISA, ASD and NSA vendor questions are vendor-neutral, free and tagged for small businesses. The small-business level should build on them and help judge the answers, not invent its own list.
5. **Common confusions to correct, without condescension:**
   - "encryption is broken" (no practical break is established);
   - "post-quantum cryptography is broken too" (theoretical research, with advice to keep migrating and build agility);
   - which deadline applies (it depends on jurisdiction, sector and contracts);
   - "it's just marketing" (the risk depends on how long data must stay secret, which is a business question).
6. **Ownership is the first gap.** Several sources say the hard part is who leads and where to begin, not the technology.

## Entry questions for the skill

The skill starts by asking what the person is trying to accomplish, what they need to do, or what they've been asked. The likely answers below become test cases. *Level* is the audience in #104: 1 small business, 2 enterprise security without crypto specialists, 3 cryptography experts. *Goal* is 1 transition plan, 2 record now/decrypt later, 3 explain and justify.

| What the person says | Typical asker | Level | Goals |
|---|---|---|---|
| "My boss saw the news and asked if we're affected." | Leadership | 1, 2 | 3, then 1 and 2 |
| "The board wants our post-quantum plan by next week." | Board | 2 | 1, 3 |
| "Who should own this, and what do they need?" | Leadership | 2 | 1, 3 |
| "Is our managed provider (or our SaaS vendors) handling this?" | Owner, IT generalist | 1 | 1 (vendor questions) |
| "Our cyber insurer asked for our cryptographic inventory and plan." | Insurer | 1, 2 | 1, 2, 3 |
| "A customer sent us a post-quantum questionnaire." | Customer | 2, 3 | 1 (provider side), 3 |
| "Our biggest customer says suppliers must protect its data with PQC." | Customer | 2 | 1 (provider deadline worked backwards) |
| "Which deadline applies to us?" | Anyone | 1, 2, 3 | 1 |
| "Should we drop everything and patch?" | Leadership | 1, 2 | 3, 1 |
| "What data could already have been harvested, and what do we do about it?" | Security, legal | 2, 3 | 2 |
| "Is the new cryptography safe after the lattice research?" | Security, engineers | 2, 3 | 3 |
| "Check this vendor's answer: is it any good?" | Procurement, security | 1, 2, 3 | 1, 3 |
| "Validate our plan, or our inventory." | Crypto lead, auditor | 3 | 1, 2 |
| "Explain this to my team, or my board." | Anyone | 1, 2, 3 | 3 |
| "Does this affect our digital assets or wallets?" | Finance, leadership | 2, 3 | 3, then 1 |

## Limits

- News coverage shows what is being *raised*, not what people *ask*. Real questions from users should replace or supplement these cases when available.
- English-language, mostly US and UK sources, over about four weeks after a news spike. The questions will shift as coverage fades.
- Search excerpts and secondary reports are marked. Treat claims marked *(as reported)* as leads to verify, not facts.
