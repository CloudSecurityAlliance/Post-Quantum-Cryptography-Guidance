# Event records

**An experiment, started December 4, 2026.** The KnowledgeBOM (Knowledge Bill of Materials) view of a timeline: each event in the [history of post-quantum cryptography](../../docs/pqc-history.md) has a record showing what supports it. The records are in [events.md](events.md).

It follows from the [quote records](../evidence/README.md), which asked: "Is it worth it for paraphrases, which are most of what we cite?" A timeline is nearly all paraphrase.

## What goes in a record

```markdown
### N11 · 2024-08-13 · Short title
- **What happened:** our own words.
> the exact words in the source that support it
- **Date is:** announced, published, signed, submitted, or a deadline. Say if it's someone else's account.
- **Source:** `[title](link)`, section
- **Limits:** what this doesn't show, what we didn't check, or who has an interest. Leave it out if there's nothing to say.
```

- **The supporting words can be a fragment.** They let a reader find the passage. They aren't for quoting elsewhere; use a [quote record](../evidence/README.md) for that.
- **Support each part of the sentence.** If "What happened" makes three claims, it usually needs three lines of support.
- **Say what kind of date it is.** A draft, a selection, a final standard and a deadline are easy to mix up.
- **IDs never change.** They're labels, not an order. A later addition gets the next free number.

## Checking

`python3 data/history/check_events.py` rereads every source online, which takes a few minutes. Add IDs to check only those sources, or `--offline` to skip them. It reports a problem if:

- supporting words aren't in any of the record's sources;
- a field is missing, an ID is used twice, or records are out of date order;
- the history page cites an ID with no record, leaves one out, or gives a different date.

PDFs need `pdftotext`. It compares words without spaces or hyphens, because PDFs break words across lines. **It can't tell whether our sentence is a fair reading of the words.** That needs a reader, and the first review below shows how much it matters.

## What the first trial showed

**The script passed records that were wrong.** All 55 original records passed. Then an independent AI (OpenAI Codex, `gpt-6.2-astra`) compared each one with the full source text and reported 24 problems and 3 missing events. We checked them against the sources and changed the records or the page for nearly all of them. Typical ones:

| What we wrote | What the source also said |
|---|---|
| NIST removed Dual EC from its standards in April 2014 | It was removed from a *draft*, with final comments still to come |
| China took proposals until June 30, 2026 | No new ones after April 30, only updates |
| A comment, probably from NSA, favored Kyber | The same draft already said the rival wasn't selected |

In each case the supporting words were exact. The missing part was nearby.

**Corrections need review too.** A second review of the corrected version reported nine smaller problems, several of them in text we had just rewritten. We fixed those, and they haven't been reviewed again.

**The extra fields helped a little.** Two fresh reviewers judged the same ten statements, six of them wrong or too strong. One had only dates, our summaries and links. The other had the full records.

| The reviewer had | Runs | Wrong or too strong, marked WRONG (of 6) | Correct, confirmed (of 4) |
|---|---|---|---|
| Date, summary and link | 1 | 3 | 3 |
| Full record | 1 | 5 | 3 |

Neither accepted a false statement. The shorter version just left more as "cannot tell". The full record settled two more, in one case because "Limits" said the Classic McEliece attacks weren't a practical break. Both missed the same correct statement because our supporting words had left out "well-studied". The record now includes it.

**The script's own test:** it flagged all seven faults planted in a copy: two changed quotations, a wrong date, a duplicate ID, a missing field, a deleted record and one out of order.

**Limits of the trial.** One run for each setup, ten statements, and the same AI wrote the records and the statements. The trial used the records as they were before the corrections.

## The third round: who else made it happen

On December 4 the project asked which organizations helped make post-quantum cryptography happen. We answered from memory first, then checked the claims against the sources we could obtain. We added 15 records, extended R03 and R04, and renamed R01 after review.

**Some of our memory was wrong, and more of it couldn't be confirmed.** Open Quantum Safe started in 2014, not 2016. We couldn't confirm IBM as the employer behind the 1996 lattice proof, or the Jet Propulsion Laboratory behind the 1978 McEliece paper (its scan has no text). We couldn't confirm that a Canadian company (ISARA) was a Waterloo spin-out, who coined "post-quantum cryptography" or "Y2Q", or that the X9.98 banking standard is NTRU. Search-engine summaries were wrong or unsupported several times, so they were used only to find sources.

**The script caught an invented quotation while writing.** We had put words in NIST's mouth for R08 that weren't in its report. The check flagged them before any review.

**Review still found what the script can't.** Codex reported 12 source-based problems in the new material, such as overclaims ("the usual way", "first" edition, patents as a definite obstacle) and a definition stated more loosely than the source. Separately, it flagged a person's surname used as a record's subject, and, from its own knowledge, OpenSSH listed under companies. A second Codex run checked our fixes and found 8 more problems, mostly places where the page still said what a record had corrected. We fixed those, and they haven't been reviewed again.

## The two questions

**What did having the records enable that would otherwise have been difficult?** A reviewer could check every event against its source in one run. The script also confirmed that the words behind every correction are in the sources.

**What do we wish we had captured differently?** The sentence before and after each supporting passage. Most of the errors were a missing condition nearby, which is what "Around it" in the quote records is for.

## Still to find out

- Would an "Around it" line catch these errors while writing, and is it worth it for every event?
- How often do the sources change or disappear?
- Can this work without the author and the reviewer both being AI?
