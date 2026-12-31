# Questions the news is prompting — December 14, 2026

**Research note for [#104](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/104).** It lists the post-quantum questions that news coverage from late November to mid-December 2026 may prompt at work: who might ask whom, and what. They are proposed entry questions and candidate test cases for the skill. This is a reading of news coverage and published guidance, not a survey of what people actually asked.

The maintainer asked for this research in the design conversation on December 14, 2026 (recorded on #104): "let's research what is the news media saying and what questions are likely to come up from it."

For what happened, see the [current situation briefing](intelligence.md). In short:
- **December 2:** ONCD, NSA and CISA issued a statement. It reports disclosures affecting some existing cryptography and assesses no immediate widespread threat.
- **December 2:** large technology companies backed the US guidance in a joint statement.
- **December 2026:** an [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) advised owners, operators and vendors of national security systems to "immediately accelerate the transition".

The coverage reached general news (BBC, CNN, Reuters, The Guardian, The New York Times, CNBC, Fortune). So these questions may now come from executives, boards and small businesses, not only security teams.

## Method

Every source read for this note is logged, with how much of it was read, in [data/research-log](../data/research-log/README.md).

- **Searched:** news results for the month to December 14, 2026, covering post-quantum cryptography, "harvest now, decrypt later", boards and CISOs, small businesses and managed providers, vendors, insurers and regulators. Read in full: BBC, Fortune, Business Insider, Raconteur, the CISA page for the vendor-questions guidance, and summaries of an Insurance Business and a National Law Review article. Other sources are cited from search excerpts and say so.
- **Access labels:** *(search excerpt)* means only the search result's excerpt was read; *(summary)* means a summary of the article was read; *(as reported)* means a claim a secondary source makes about someone else, not checked against the primary text. Unlabeled items were read in full.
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
| "Is this another Y2K?" | [CNBC, December 11](https://www.cnbc.com/2026/12/11/quantum-computing-digital-security-threat.html) *(search excerpt)*, quoting Palo Alto Networks' CEO: "like a Y2K event". |
| "What's the deadline: 2027, 2031 or 2035?" | The dates have different owners and scopes, which is the source of the confusion. BBC's summary says firms should move by 2031. The [briefing](intelligence.md) records NCSC's January 1, 2031 as the target for highest-priority actions by the organizations it addresses. Raconteur lists NCSC's 2028 (discovery and planning), 2031 (highest-priority systems) and 2035 (complete) milestones, and NIST's earlier plan to deprecate quantum-vulnerable public-key algorithms after 2030 and disallow them after 2035, for use under NIST standards and guidelines. NIST [replaced that plan](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition) on December 30: P-256 and other elliptic curves smaller than 384 bits are deprecated now and disallowed after 2027, and quantum-vulnerable public-key algorithms are planned to be generally disallowed after 2032. Cloudflare's end-2027 date is one company's own target. See also [a comparison of NIST, NSA and BSI dates](https://shattered.io/post-quantum-cryptography-deadlines-nist-vs-nsa-vs-bsi-dec-10/) *(search excerpt)*. |
| "What will it cost?" | BBC quotes Thales: an initial cost, then "doesn't need to be a huge costly undertaking". Raconteur: fund it through normal investment cycles. |
| "Does this affect our digital assets?" | [Reuters, December 3](https://www.reuters.com/legal/government/crypto-prices-sink-us-tech-companies-sound-quantum-security-alarm-2026-12-03/) *(search excerpt)*: headline says the crypto market fell below $2 trillion after the warnings. |

### Boards and governance

| Question | Where it shows up |
|---|---|
| "Who owns this? Is it on the risk register?" | Raconteur: name a senior owner with authority across teams, and add quantum risk to the risk register. |
| "Are critical suppliers planning, and do our contracts cover it?" | [National Law Review, November 2026](https://natlawreview.com/article/quantum-readiness-boardroom-issue-post-quantum-cryptography-migration-roadmap), under questions boards should ask (search excerpt). |
| "Which data needs protecting for how long?" | Raconteur: a business decision, not only a technical one. Ask business owners "how long their most important data needs to remain confidential". |

### Customers and partners ask a provider

| Question | Where it shows up |
|---|---|
| "What is your post-quantum roadmap?" | [Hospitality Net](https://www.hospitalitynet.org/opinion/4135966/harvest-now-check-out-later) *(search excerpt)* reports that [Cloudflare](https://blog.cloudflare.com/project-quantum-leap) will require critical vendors to protect its data with post-quantum cryptography *(as reported)*: a supplier obligation. |
| "Is my bank (or other provider) post-quantum secure?" | Business Insider, December 14, headline: "Have you asked your bank about post-quantum security? Maybe you should". |

### An organization asks its vendors or managed provider

| Question | Where it shows up |
|---|---|
| A structured set of vendor-readiness questions | [CISA, ASD's ACSC and NSA, "Post-Quantum Questions to Ask Your Vendors", November 5, 2026](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors) ([full text at ASD](https://www.cyber.gov.au/publication/post-quantum-questions-to-ask-your-vendors)). It comes with a quick-reference list, for procurement, renewals and vendor assurance. It tests whether a vendor understands the risk, is transparent about its cryptography, and supports a timely, cost-effective transition. CISA tags it for small and medium businesses among others. |
| "Do you have a cryptographic inventory for our service? Which NIST standards, where? For encryption, signatures or both? What will you require of your suppliers?" | Questions the author of a [Hospitality Net opinion piece, December 2026](https://www.hospitalitynet.org/opinion/4135966/harvest-now-check-out-later) *(search excerpt)* suggests hotels put to suppliers, paraphrased here, with examples of good and worrying answers. A worrying answer is "Our product is quantum-proof" with no standard named. |
| "Do you have a roadmap, and when?" at every renewal | [Spiceworks, December 2026](https://www.spiceworks.com/security/q-day-just-got-closer-heres-what-changed/) (search excerpt). |

### Insurers, regulators and auditors ask the organization

| Question | Where it shows up |
|---|---|
| "Do you have a cryptographic inventory and a migration plan?" at renewal | [Insurance Business, December 11](https://www.insurancebusinessmag.com/us/news/cyber/postquantum-migration-the-questions-your-clients-will-face-at-renewal-600849.aspx) *(summary)*: insurers want clear strategies as clients approach 2027 renewals, and being unprepared may affect claims *(as reported)*. |
| "Do bank examinations capture quantum risk?" | A [report on the FDIC asking this](https://postquantum.com/quantum-policy/fdic-pqc-bank-examinations/) *(search excerpt; as reported, December 2026)*. Financial supervisors are tracked in [#94](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/94). |
| "Start now, even without a deadline" | A [report on an IOSCO report](https://postquantum.com/quantum-policy/iosco-quantum-report-deadline/) *(search excerpt; as reported, November 2026)*. |

### Practitioners ask themselves, or their peers

| Question | Where it shows up |
|---|---|
| "Where is our cryptography?" | Business Insider: "I'm not so sure that companies are even aware of where cryptography is used". |
| "What first?" | Inventory first: Raconteur, and the National Law Review roadmap *(summary)*. |
| "Is the new cryptography safe, after the lattice research?" | [Al Jazeera, December 1](https://www.aljazeera.com/economy/2026/12/1/anthropic-unveils-algorithm-that-could-theoretically-break-post-quantum-enc) *(search excerpt)* and [Scientific American, November 30](https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/) *(search excerpt)*. Al Jazeera quotes a cryptographer: "the biggest mistake organisations could make right now would be slowing down the transition". See the [NCSC statement](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research) and the project's [lattice-confidence lead](intelligence.md). |
| "Is 'harvest now, decrypt later' real or marketing?" | [Blocks and Files, December 11](https://www.blocksandfiles.com/security/2026/12/11/ctera-harvest-now-decrypt-later-is-not-fud/5316017) *(search excerpt)*: an exchange between a journalist and a vendor CTO. |
| "What about signatures?" | "Trust now, forge later": [Recorded Future, December 2026](https://www.recordedfuture.com/research/post-quantum-cryptography-migration) *(search excerpt)*, Raconteur, and a [report on Israel's draft guidance](https://postquantum.com/security-pqc/israel-trust-now-forge-later-pqc-guidance/) *(search excerpt; as reported)*. |

### The public

| Question | Where it shows up |
|---|---|
| "Should I worry? What can I do?" | BBC quotes the UK prime minister: "The best thing the public can do is keep their devices up to date". |

## Patterns (the design author's analysis)

1. **Proposed priority: the leadership question "are we affected, and what's our plan?"** General news coverage may prompt executives to ask it. One data point, about its respondents only: at one vendor's webinar (Raconteur), 73% of respondents said they were "aware of the issue but had no formal plans". It's a self-selected sample.
2. **The coverage pulls two ways at once.** On one side: "immediately", "not waiting until Monday". On the other: "one should not panic" (Business Insider), and emergency upgrades "cut corners" (Fortune). The skill's stance, calm with urgency, answers both.
3. **Outside pressure may arrive through several channels.** These are different kinds of pressure: a reported supplier requirement (Cloudflare's, as reported by Hospitality Net), possible insurer requests at renewal (as reported by Insurance Business), and supervisory policy questions about what examinations should cover (the FDIC report). "Someone outside asked us for evidence" is a candidate entry question.
4. **Vendor accountability has an authoritative question set.** The CISA, ASD and NSA vendor questions are vendor-neutral, free and tagged for small businesses. The small-business level should build on them and help judge the answers, not invent its own list.
5. **Common confusions to correct, without condescension:**
   - "encryption is broken" (no practical break is established);
   - "post-quantum cryptography is broken too" (theoretical research, with advice to keep migrating and build agility);
   - which deadline applies (it depends on jurisdiction, sector and contracts);
   - "it's just marketing" (the risk depends on how long data must stay secret, which is a business question).
6. **Ownership is the first gap.** Several sources say the hard part is who leads and where to begin, not the technology.

## Proposed entry questions for the skill

The skill will start by asking what the person is trying to accomplish, what they need to do, or what they've been asked. The likely answers below are candidate test cases.
- *Who asked them* is whoever put the question to the person using the skill (or "themselves").
- *Level* is the person using the skill, using #104's audiences: 1 small business, 2 enterprise security without crypto specialists, 3 cryptography experts.
- *Goal* is 1 transition plan, 2 record now/decrypt later, 3 explain and justify.

| What the person says | Who asked them | Level | Goals |
|---|---|---|---|
| "My boss saw the news and asked if we're affected." | Leadership | 1, 2 | 3, then 1; 2 if they hold long-lived confidential data |
| "The board wants our post-quantum plan by next week." | Board | 2 | 1, 3 |
| "Who should own this, and what do they need?" | Leadership | 2 | 1, 3 |
| "What will this cost, and does it need its own budget?" | Leadership, finance | 1, 2 | 1, 3 |
| "Is our managed provider (or our SaaS vendors) handling this?" | Themselves | 1 | 1 (vendor questions) |
| "Our provider sends records that must stay private for ten years. What should we ask them?" | Themselves | 1 | 2, 1 (vendor questions) |
| "Our cyber insurer asked for our cryptographic inventory and plan." | Insurer | 1, 2 | 1, 3; 2 if the insurer asks about data that could be recorded now and decrypted later |
| "A customer sent us a post-quantum questionnaire." | Customer | 2, 3 | 1 (provider side), 3 |
| "Our biggest customer says suppliers must protect its data with PQC." | Customer | 2 | 1 (ask what scope and date the customer specified; provider deadline worked backwards); 2 if the scenario raises data recorded now and decrypted later |
| "Which deadline applies to us?" | Anyone | 1, 2, 3 | 1 |
| "Should we drop everything and patch?" | Leadership | 1, 2 | 3, 1 |
| "What data could already have been harvested, and what do we do about it?" | Security, legal | 2, 3 | 2 |
| "Our devices have keys built into hardware. Can we still update their firmware signatures in time?" | Themselves, product owner | 2, 3 | 1 (signatures and trust anchors), 3 |
| "Is the new cryptography safe after the lattice research?" | Security, engineers | 2, 3 | 3 |
| "Check this vendor's answer: is it any good?" | Procurement, security | 1, 2, 3 | 1, 3 |
| "Validate our plan." | Crypto lead, auditor | 3 | 1, 3 |
| "Validate our data-flow triage for harvested data." | Crypto lead, auditor | 3 | 2, 3 |
| "Explain this to my team, or my board." | Anyone | 1, 2, 3 | 3 |
| "Does this affect our digital assets or wallets?" | Finance, leadership | 2, 3 | 3, then 1 |

## Limits

- News coverage shows what is being *raised*, not what people *ask*. Real questions from users should replace or supplement these cases when available.
- English-language, mostly US and UK sources, from the month ending December 14, 2026, including coverage before and after the December 2 statements. The questions will shift as coverage fades.
- Search excerpts and secondary reports are marked. Treat claims marked *(as reported)* as leads to verify, not facts.
