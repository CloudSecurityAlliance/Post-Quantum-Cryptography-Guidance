# Quote records

**An experiment, started December 4, 2026.** The KnowledgeBOM (Knowledge Bill of Materials) view of a quotation: the full sentence, where it came from, what surrounds it, and whether it's right. The records are in [quotes.md](quotes.md).

## What goes in a record

```markdown
### Q01. Short topic

> The full sentence, exactly as published.

- **Source:** who said it, `[title](link)`, date, page or section. SecID if one resolves.
- **Around it:** what the sentences before and after add or limit.
- **Is it right?** Our view, with the evidence. "The source says this" isn't the same as "this is true".
- **Used in:** links to each page in `docs/` that relies on it.
- **Copy read:** which text we read, when, and a fingerprint of it.
```

- **Keep the whole sentence,** even when a page prints only part of it. Qualifiers usually sit in the part that gets cut.
- **Don't alter the words.** If something must come out, end the quotation and start another.
- **Use your own words for "Around it".** Keep quotations short, and store no other text from the source.
- **One record per passage.** Every page that uses it links to the same source, so a correction is made once.
- **If we stop using a source,** "Used in" shows what has to change.
- Write a record for wording that a claim depends on. Common terms and section titles don't need one.

## Checking

`python3 data/evidence/check_quotes.py` rereads each source online and reports a problem if:

- the words aren't there, or were cut from a longer sentence;
- a field is missing, or an ID is used twice;
- a page under "Used in" no longer links to the source;
- a page in `docs/` links to the source and prints words from the record, but isn't under "Used in".

It also notes quoted text in `docs/` that has no record. Many of those are just terms or headings. It reads only approved hosts, and `--offline` skips the sources. For CSA papers, the fingerprint is the SHA-256 of the MCP server's `content_markdown`, in UTF-8. For PDFs, it's the SHA-256 of the file.

Each question needs its own kind of check:

| Question | Who can answer it |
|---|---|
| Are the words exact, and a whole sentence? | The script |
| Is the page or section right? | A reader with the source |
| Is the quotation fair in context? | A reader with the surrounding text |
| Is the statement true? | A reader with other evidence |

## What the first trial showed

**How it was tested.** A draft page held nine quotations: six misused on purpose and three used correctly. Fresh AI reviewers (OpenAI Codex, `gpt-6.2-astra`) saw only the page and the records shown.

| The reviewer had | Runs | Misuses caught (of 6) | Correct uses confirmed (of 3) |
|---|---|---|---|
| The quoted fragment and a page number, as before | 1 | 4 | 0 |
| Full sentence and source | 1 | 5 | 1 |
| Full sentence, source and "Around it" | 1 | 5 | 3 |
| First full record, with an extra "Take care" line: one run in Markdown, one in YAML | 2 | 6 in each | 3 in each |
| Final record, as used now | 2 | 6 in each | 3 in each |

- **"Around it" confirmed correct uses.** Without it, the reviewer could confirm only one of three.
- **"Is it right?" seems to be what catches an exact quotation of a false statement.** Reviewers without our assessment passed that one or couldn't tell. Every reviewer who had it caught it.
- **Markdown and YAML did equally well.** We chose Markdown because people can read it on GitHub.
- **The "Take care" line wasn't needed.** The final record does as well without it.
- **Writing the first record found a real error.** Our guidance page had quoted a 2018 paper exactly but left out "It is believed that". Earlier reviews had missed it.
- **The first version of the script was too forgiving.** It ignored punctuation and accepted fragments, and an independent review caught that. The current version flagged all 11 faults planted in a test, including a qualifier cut from the start of a sentence.

**Limits of the script.** It can miss a paraphrase that isn't under "Used in", and its test for a whole sentence is a rough one.

**Limits of the trial.** One or two runs for each setup, nine records, and the same AI wrote the records and the misuses. We didn't measure the time they take to write.

## Still to find out

- Is it worth it for paraphrases, which are most of what we cite?
- Does it hold up with hundreds of passages?
- How should a disagreement about "Is it right?" be recorded?
