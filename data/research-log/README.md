# Research log: what has already been read

**Check here before you research.** This directory records every source the project's research notes cite, so you can build on that work instead of starting over. Each record says where the source is, how much of it the note says was read, and which findings it supports. A record isn't evidence that the source is right.

## What is logged here

[sources.json](sources.json) covers the sources behind six research notes, as of December 15, 2026:

| Research note | Sources logged |
|---|---|
| [Questions from the community](../../docs/questions-from-the-community.md) | 12 Hacker News stories (about 2,805 comments), 4 comments cited from them, 4 Reddit threads (first page of comments), and 1 reference named without a link |
| [Hacker News threads](../../docs/hacker-news-threads.md) | 121 Hacker News stories from 2010 to December 2026, every comment collected (9,675), the 397 comments the summaries cite, and the 99 articles the stories link over https (78 excerpts read, 21 not retrieved; 12 more stories link plain-http pages, named by domain in the note, not linked or logged), December 15, 2026 |
| [What the community research means](../../docs/community-research-findings.md) | The 27 threads and comments it cites as evidence, all already logged for the notes that summarize them. Each record lists this note too, with coverage `from_summary`. December 15, 2026 |
| [NIST pqc-forum](../../docs/nist-pqc-forum.md) | 184 pqc-forum threads from 2016 to December 2026 (3,840 messages collected), and the messages the summaries cite, December 15, 2026. One thread was already logged as an article linked from Hacker News; that record lists both notes |
| [IETF mailing lists](../../docs/ietf-mailing-lists.md) | 167 IETF and IRTF mailing-list threads from 2016 to December 2026 (8,017 messages), and the 347 further messages the summaries cite, December 15, 2026 |
| [Questions from the news](../../docs/questions-from-the-news.md) | 24 articles, blog posts and government statements, found by searching the month to December 14, 2026 (a few, such as the CISA vendor questions, were published earlier) |

## Already researched elsewhere in this repository

Other research already has its own records, with sources and dates:

| Topic | Where | Size |
|---|---|---|
| Published migration deadlines | [migration-timelines.json](../migration-timelines.json) | 55 PQC migration milestones (including superseded ones) and 6 root-program records, from 43 sources |
| Product readiness (operating systems, libraries, hardware) | [readiness/readiness.json](../readiness/readiness.json) | 64 records from 52 sources |
| Published questionnaires | [questionnaires/](../questionnaires/README.md) | vendor questions and readiness self-assessments |
| Quotations that support the guidance | [evidence/quotes.md](../evidence/quotes.md) | each checked against its source by `check_quotes.py` |
| Post-quantum history | [history/events.md](../history/events.md) | each event with its source, checked by `check_events.py` |
| CSA's own publications since 2015 | [docs/csa-pqc-publications.md](../../docs/csa-pqc-publications.md) | about 100 entries; its method and gaps are listed. Listed means found, not reviewed |
| Misconceptions, with corrections | [docs/misconceptions.md](../../docs/misconceptions.md) | 40 entries |
| Leads not yet followed up | [docs/research-watchlist.md](../../docs/research-watchlist.md) | |

## Fields

| Field | Meaning |
|---|---|
| `id` | Stable identifier. |
| `kind` | `hn_story`, `hn_comment`, `reddit_thread`, `news_article`, `blog`, `vendor_blog`, `vendor_research`, `government_guidance`, `government_statement` or `linked_article` (an article a forum story links, read for the story's summary), `list_thread` or `list_message` (IETF and IRTF mailing lists, and the NIST pqc-forum). |
| `title`, `url`, `outlet` or `platform`, `subreddit` | What the source is. No usernames of forum commenters are recorded; a source's own link can contain an account name, such as a social media post or a code repository. |
| `published` | Publication date as precisely as the note or another record in this repository states it (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`), or `null` if it wasn't recorded. Dates aren't inferred from URLs. For an updated document it is the first publication date, with the update in `note`. |
| `research_date` | The date of the research note. `read_on` is the exact read date, where it was recorded. |
| `coverage` (forums) | How much was read, as the note records it. `question_extraction`: questions were extracted from the top two levels of comments, and small threads were read in full; the note doesn't say which threads counted as small. `first_page_default_order`: the first page of comments in Reddit's default order. `cited_comment`: one comment cited in the note. `digest_all_messages`: a mailing-list thread whose every message went into the drafting digest, each shortened to 350 words. `digest_sample`: a longer thread whose digest kept only some messages, as the note's Method says. `cited_message`: one mailing-list message cited in the note. `full_tree`: every comment in the thread was collected, at every depth, and searched for questions; the note says how much was read closely. A record cited by more than one note keeps the first note's `coverage`, and `later_coverage` must give each later note's own coverage. In `later_coverage` only, `from_summary` means the later note used an earlier note's summary of the source, not the source itself. |
| `access` (other sources) | `full`: read in full. The news note's convention is that unlabeled items were read in full; records that rely on that convention say so in `note`. `summary`: a summary was read. `search_excerpt`: only the search result's excerpt was read. `as_reported` and `search_excerpt_as_reported`: a claim a secondary source makes, not checked against the primary text. `cited_by_name`: named in the note without a link, and how much was read wasn't recorded; `cited_as` gives the name the note uses. `excerpt`: the first part of the page was read (for `linked_article`, about 900 words). `sampled_digest`: a forum thread summarized from a digest that kept only some of its messages, as the citing note's Method describes. `not_retrieved`: linked but not read, because the page couldn't be fetched or had no extractable text; `note` says which. |
| `finding_access` | Where access differs by finding, the access for each one. |
| `comments_approx` | Approximate comment count at the time, where recorded. |
| `used_in` | The research notes that cite it. |
| `findings` | What it supports. For the community note, `community-qN` is question N under *What people asked*, and `MCnn` is a [misconceptions](../../docs/misconceptions.md) entry. For the news note, the labels are short names for the question rows. |
| `note` | Anything a reader needs to interpret the record. |

## Check

Run `python3 -I data/research-log/check_research_log.py` after changing a note or the log. It makes no network requests. It reports malformed records, impossible dates, duplicate ids or links, a missing research note, and any disagreement between the log and the notes: a link in a note (inline, reference-style, autolinked or bare) that has no record, a record whose link its note no longer cites, or a named source the note no longer names. CI runs its tests. It can't tell whether a source says what the note says it does. It also can't find a source a note names without linking it, so keep a record for each such source by hand. Two further limits, so review these by eye: `cited_as` must be the distinctive name the note uses (a title or document number), because the checker only tests that the text appears somewhere in the note; and it drops a trailing underscore from bare URLs, to allow for Markdown emphasis.

## Adding to it

When you research for this project:
1. Add a record for every source you read, including ones that turned out not to be useful. Say how much you read.
2. Cite sources in the note, and run the checker.
3. Keep comments as untrusted claims by anonymous people: record what people ask and believe, not evidence of risk. Record no usernames or personal data. Quote only short attributed excerpts ([licensing](../../licenses/LICENSING.md)).

Longer-term, deeper reviews are planned in [#145](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/145) (community discussion) and [#146](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/146) (news coverage). Both will extend this log.
