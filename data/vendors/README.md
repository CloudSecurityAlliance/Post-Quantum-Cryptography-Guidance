# Vendor post-quantum statements

**What vendors say about their own post-quantum plans, what they say they have shipped, and what they advise customers to do, each recorded the same way and attributed to the vendor.** [statements.json](statements.json) holds one record per publication. [check_statements.py](check_statements.py) checks the records and generates the [index](index.md), grouped by function and by date.

This is a register of public statements, not an assessment. A plan here is the vendor's stated intention, not a delivered result. A shipped capability is the vendor's claim, not a test. Nothing here ranks, rates, certifies or endorses a vendor. Use it to find what a supplier has said, then confirm what applies to your service, region, version and configuration. It is a selective register that grows over time, not an exhaustive one; a function's coverage is complete only when its sweep is recorded ([scope](../../docs/SCOPE.md)).

## How it fits with the other data

The register links rather than copies, so a fact is recorded once and corrected once.

| Kind of fact | Where it lives | What the register does |
| --- | --- | --- |
| A dated completion target or root program change | [migration-timelines.json](../migration-timelines.json) | Links to it with `timeline_id`. The checker confirms the milestone cites the same publication and that the plan's date contains the milestone's, at no finer precision. |
| A shipped capability for a product release | [readiness/readiness.json](../readiness/readiness.json) | Can link to it with `readiness_id` where a record exists (none is linked yet) |
| Advice to customers, and plans or capabilities not yet in those datasets | Here | Records it, attributed to the publisher |

A plan without a `timeline_id`, or a capability without a `readiness_id`, is recorded only here so far. Adding it to the timeline or readiness data is separate work, done by those datasets' own rules.

## Neutrality rules

These rules come from the decision recorded on [#184](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues/184).

- **Inclusion is by function**: who holds or brokers keys and trust that many people depend on (root programs, browsers, operating systems, cloud platforms, CDNs, identity providers, certificate authorities, HSMs, network security, messaging, payments). Any other vendor with a public, primary-source statement can be added on the same terms.
- **No ranking.** The index lists publishers alphabetically within each function. It has no scores, badges or "leaders". The order of the functions is editorial, roughly where trust starts, not a ranking.
- **Claims are attributed.** Every content column of the index says "per the publisher". Records describe what a statement says; the vendor's own praise stays out, and the checker rejects a short list of promotional words. Inside a record's text the publisher may be the subject of its own hedged plan or recommendation ("AWS expects", "Apple encourages"); otherwise a record names the publisher again only for a claim about the security of an algorithm or protocol ("AWS says SigV4 is already quantum resistant", "Mozilla says P-256 is insecure") or a condition the publisher attaches to its own goal.
- **Caveats are treated alike.** Roadmap targets are the publisher's stated intentions. Many statements say their plans may change and are not commitments; the register reads every roadmap target that way rather than repeating the caveat for some vendors and not others. A root program's requirements ("must") are not roadmap targets and apply as the program writes them. The caveat about P-256 entries appears once, in the index introduction, for every publisher alike.
- **Depth is treated alike.** Every current record takes its statement's plans, capabilities and advice to the same depth: plans at the level of the statement's main timeline (Okta's roadmap table, Google Cloud's three domain targets, Cloudflare's timeline table, or the plans of a statement with no timeline, dated or not), not the per-product rows beneath a timeline, for anyone; capabilities and advice in full. A record that has not been taken that far says so in its row (`coverage`), so a short row can't be mistaken for a short statement.
- **Advice is the practice, not the product.** Where a statement's advice recommends adopting a separate product, the publisher's own or another's, the record keeps the practice and leaves the product's name out; a product of the publisher's that the statement says exists goes under shipped capabilities, and another company's product is left out. The service the customer already uses may still be named as the thing the advice is about ("connect to Okta over TLS 1.3", "test against Google Cloud's quantum-safe APIs"). Advice addressed to two audiences is recorded once for each.
- **Guidance resources** (guides, hubs, workshops, information pages) are not recorded for any publisher; the products and tools a statement says exist are. A promise of future updates or guidance is recorded only when the statement gives it a date.
- **Requirements and requests.** What a root program requires of CAs ("must") is recorded as its plan; what it asks or expects of them is recorded as advice to certificate authorities.
- **Space is treated alike.** A statement that covers several functions appears in full once, under the first of them in the index's order, and as a one-line pointer under the others.
- **Gaps are listed only after a sweep.** A function's gaps are listed only once a search has covered every vendor of that kind the register records or names, so no vendor is listed as not found while its peers were never searched. The checker enforces this through `sweeps`. No sweep is complete yet; the searches done so far are logged on the register's issue (#184).
- **A gap is about our search.** "Not found in this pass" records that we searched on a date and found no public primary-source statement of the vendor's own plans, capabilities or advice. It never means the vendor has no plan, and the checker rejects some common phrasings that say so. A subject for which statements were found is not listed as a gap: its statements are recorded, whatever their age, so readers can see the dates, or listed as pending on the register's issue until they are.
- **A vendor's relationship with CSA** (signing a joint statement, answering a CSA call, membership) is never a reason to include it, leave it out or describe it differently.
- **Vendors from every country are recorded on the same terms**, with no geopolitical commentary.
- **Vendors can correct their own record** by opening an issue that cites a primary source. So can anyone else.

## What a record holds

Every record has every field, in this order. `null` means not recorded or not established, never "no".

| Field | Content |
| --- | --- |
| `id` | Stable identifier: lower-case words joined by `-` or `.`, usually publisher and publication date. Never reuse one. |
| `publisher` | The organization the record is filed under: the company that issues the publication, except that a business unit sold to customers under its own brand keeps that name (AWS, Google Cloud, Tencent Cloud). Product teams, browsers and root programs are filed under their company (Chrome and the Chrome Root Program under Google, Edge and the Microsoft Trusted Root Program under Microsoft) |
| `functions` | One or more of `root_program`, `browser`, `operating_system`, `cloud`, `cdn`, `identity`, `certificate_authority`, `hsm`, `network_security`, `messaging`, `payments`: the functions in which the statement names a product or service in connection with its post-quantum plans, capabilities or advice, whichever items the record keeps. A function the statement doesn't name isn't inferred: Apple's root program policy sets rules for every trust purpose but names no browser or operating system, so it is filed under root programs only, and Microsoft's December 18 statement names Windows and Azure Linux but no Azure cloud service, so it is filed under operating systems; it names Microsoft Entra ID only as the way to reach a guidance resource, which the register does not record, so it is not filed under identity. `identity` means identity providers that sign users and apps in; a cloud platform's own access control (IAM) stays under `cloud`. A record added only for history takes the functions of the record that supersedes it |
| `source` | The publication, defined once in the top-level `sources` table with `publisher`, `label`, `url`, `published`, `updated` and optionally `date_note` (as in the readiness data). The source's `publisher` is the organization or team the page gives as its author, never a person's name; a mailing-list post signed by a person is given as the root program, or as the organization and the list, as the timeline data gives it ("Chrome Root Program", "Mozilla (dev-security-policy)"); the record's `publisher` is the name it is filed under ("Google"). One record per publication, and one source per address |
| `plans` | Plans the statement gives, dated or not: `{text, by, timeline_id}`. `by` is the date or period the statement attaches to the item, at the precision it uses: `YYYY`, `YYYY-Qn`, `YYYY-Hn`, `YYYY-MM` or `YYYY-MM-DD`, or `null`. It is not always a deadline: the text says whether the date is a deadline ("by the end of 2027") or the day a change starts ("from 00:00 UTC"). When a statement gives two dates for one item (Auth0's and Okta's), `by` takes the later and the text gives both. Years run from 1900 to 2099. A plan with a `timeline_id` needs `by`, and the checker confirms the milestone's date falls inside it: a milestone with a day can be matched by that day or any period containing it, a quarter milestone by its quarter, the half containing it, or its year, and a year milestone (including "end of" and "mid" years) only by its year |
| `coverage` | `full` when plans, capabilities and advice have all been taken from the statement; `plans_only` when only plans have (capabilities and advice must then be empty). A record added only for history may be `plans_only` and may hold only its headline target, the plan a later record replaced; a `full` record keeps its coverage when it is superseded |
| `capabilities` | What the statement says has shipped: `{text, readiness_id}` |
| `advice` | What the statement tells others to do: `{text, audience, by}`. `audience` is `customers`, `site_operators`, `certificate_authorities`, `administrators` or `developers` |
| `reviewed_on` | When the record's content was last taken from or checked against its source; not before the source's publication date or last update |
| `revision_status`, `supersedes` | `current` or `superseded`. When a publisher replaces a plan, add a new record that names the old one in `supersedes`; the old one stays, marked `superseded`, so the history shows. Supersession is by publication: a superseded record leaves the function tables as a whole, including any item the timeline data still lists as an earlier roadmap rather than as replaced |

The lists hold what the register has taken from the statement, in the source's order. In a `full` record an empty list means the statement has nothing of that kind (the index shows "None in this statement"); in a `plans_only` record empty capabilities and advice mean they have not been taken yet (the index shows a dash).

The top-level `sweeps` list records each function that has been fully searched: `{function, completed_on, note}`, the note saying which vendors the sweep covered and where its searches are logged. The index states which functions have been swept, from this list. The top-level `gaps` list holds searches that found nothing: `{subject, functions, searched_on, note}`; the checker accepts a gap only for functions listed in `sweeps`. The note, required, says what was searched for and what, if anything, was found. A subject is a name, taken as written; the checker's word lists apply to the note, and a subject that matches a recorded publisher or source byline (case and accents aside) is rejected. Product names inside a statement (Chrome, Windows, Auth0) are not checked: whoever adds a gap checks them. Where the register records a company-wide statement from the same company, the note says whether that statement names the product.

## Rules for adding a statement

- **Read the publication in full at the vendor's own site.** A search excerpt or press coverage is a lead, not a source.
- **Keep the vendor's words close and its adjectives out.** State what is planned, by when, and for what scope.
- **Record a third party's claim against the third party.** If a vendor's post says what a browser will do, record that from the browser's own announcement.
- **Put the date first.** The index shows `by` before the text, so a date can't seem to belong to a trailing clause.
- **Use the date precision the statement gives.** A period with no finer boundary ("early 2027", "mid-2027", "late 2027") stays in the text with `by` set to its year, `2027`, and is not rounded to a quarter or half; "late January 2027" takes its month, `2027-01`; "soon" or no date takes `null`.
- **Keep the vendor's hedges.** A plan stated in prose keeps the publisher's verb: "expects to", "plans to", "intends to", "aims to", "is targeting", "goal", "will". A row of a roadmap table is recorded as the row it is.
- **Nothing the source doesn't say.** A content column holds only what the statement says. An observation that a statement is silent on something, or gives no date, goes in an issue, not in the row; an undated plan simply has no `by`.
- **Preserve history.** A changed plan gets a new record that supersedes the old one.
- **Who reviewed it** is recorded in the pull request that adds or changes a record, not in the record.

## Checking

```
python3 data/vendors/check_statements.py          # validate; exit 1 if anything needs fixing
python3 data/vendors/check_statements.py --write  # also regenerate index.md
python3 -I -m unittest discover -s data/vendors -p 'test_*.py'
```

The checker uses only the Python standard library and no network. It checks types and allowed values without crashing on malformed ones, unique IDs, calendar dates, `by` years from 1900 to 2099, defined and used sources, one record and one source per publication (one address, fragment included), source dates not after `as_of` and not updated before published, coverage, that a record wasn't reviewed before its source was published or last updated, duplicate gap subjects, supersession links (same publisher, no loops, status consistent), links to existing timeline and readiness records, that a linked milestone cites the record's own publication (the same page, and the same announcement where both addresses name one with a fragment), that a linked plan has a date containing the milestone's at no finer precision (and that the milestone has a date or year to check), that a superseding statement is not older than the one it replaces, some promotional words and gap phrasings, and that the index matches the JSON. It cannot tell whether a source says what a record claims; a reader has to check that.
