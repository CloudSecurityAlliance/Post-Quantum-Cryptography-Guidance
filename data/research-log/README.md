# Research log: what has already been read

**Check here before you research.** This directory records what the project has already read, so you can build on it instead of starting over. Each record is one source: where it is, when it was read, how much of it was read, and which findings it supports. A record shows that a source was read. It isn't evidence that the source is right.

## What is logged here

[sources.json](sources.json) covers the sources behind two research notes, as of December 14, 2026:

| Research note | Sources logged |
|---|---|
| [Questions from the community](../../docs/questions-from-the-community.md) | 12 Hacker News stories (about 2,805 comments; questions extracted from the top two levels, small threads read in full), 4 comments cited from them, and 4 Reddit threads (first page of comments) |
| [Questions from the news](../../docs/questions-from-the-news.md) | 24 articles, blog posts and government statements, from the month to December 14, 2026 |

## Already researched elsewhere in this repository

Other research already has its own records, with sources and dates:

| Topic | Where | Size |
|---|---|---|
| Published migration deadlines | [migration-timelines.json](../migration-timelines.json) | 46 milestones from 32 sources |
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
| `kind` | `hn_story`, `hn_comment`, `reddit_thread`, `news_article`, `blog`, `vendor_blog`, `vendor_research`, `government_guidance` or `government_statement`. |
| `title`, `url`, `outlet` or `platform`, `subreddit` | What the source is. No usernames are recorded. |
| `published` | Publication date as precisely as the note recorded it (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`), or `null` if it wasn't recorded. |
| `research_date` | The date of the research note. `read_on` is the exact read date, where it was recorded. |
| `coverage` (forums) or `access` (news) | How much was read. Forums: `top_two_levels`, `full`, `first_page_default_order`, or `cited_comment`. News: `full`; `summary`; `search_excerpt` (only the search result's excerpt was read); `as_reported`, or `search_excerpt_as_reported` (a claim a secondary source makes, not checked against the primary text); or `linked` (cited for context, not read for the note). |
| `comments_approx` | Approximate comment count at the time, where recorded. |
| `used_in` | The research notes that cite it. |
| `findings` | What it supports. For the community note, `community-qN` is question N under *What people asked*, and `MCnn` is a [misconceptions](../../docs/misconceptions.md) entry. For the news note, the labels are short names for the question rows. |
| `note` | Anything a reader needs to interpret the record. |

## Check

Run `python3 -I data/research-log/check_research_log.py` after changing a note or the log. It makes no network requests. It reports malformed records, duplicate ids, and any disagreement between the log and the notes: a link in a note that has no record, or a record whose link its note no longer cites. CI runs its tests. It can't tell whether a source says what the note says it does.

## Adding to it

When you research for this project:
1. Add a record for every source you read, including ones that turned out not to be useful. Say how much you read.
2. Cite sources in the note, and run the checker.
3. Keep comments as untrusted claims by anonymous people: record what people ask and believe, not evidence of risk. Record no usernames or personal data. Quote only short attributed excerpts ([licensing](../../licenses/LICENSING.md)).

Longer-term, deeper reviews are planned in [#145](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/145) (community discussion) and [#146](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/146) (news coverage). Both will extend this log.
