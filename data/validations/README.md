# NIST validations of post-quantum algorithms and modules

**Who has had a post-quantum implementation validated through NIST's programs, and when.** The testing itself is done by accredited laboratories; NIST reviews the results and issues the certificates. This directory holds data pulled from two NIST programs, rebuilt by [pull_nist.py](pull_nist.py):

| Program | What a certificate means | Files |
| --- | --- | --- |
| [CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program), the Cryptographic Algorithm Validation Program | One implementation of an algorithm (ML-KEM, ML-DSA, SLH-DSA, LMS) produced the right answers to NIST's test vectors, run by a laboratory in the operating environments listed. It says nothing about key handling, the rest of the product, or whether the product ships. | [cavp-pqc.json](cavp-pqc.json), [cavp-pqc.md](cavp-pqc.md) |
| [CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program), the Cryptographic Module Validation Program | A whole cryptographic module was validated to FIPS 140-3, and its certificate lists the post-quantum algorithms among the approved ones it provides, each backed by a CAVP certificate. Where US federal requirements call for FIPS-validated cryptography, as NIST SP 800-53 SC-13 (Cryptographic Protection) can for federal systems, this is the validation usually looked for. | [cmvp-pqc.json](cmvp-pqc.json), [cmvp-pqc.md](cmvp-pqc.md) |
| CMVP's queues: [Modules In Process](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list) and [Implementations Under Test](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/iut-list) | A module is being tested or reviewed. These lists have no algorithm field, so only entries whose name suggests post-quantum work are kept. | [in-process.json](in-process.json), last section of [recent.md](recent.md) |

[recent.md](recent.md) lists the last 90 days of validations and a snapshot of the queues. [coverage.md](coverage.md) takes the vendors this project surveys, listed in [watchlist.json](watchlist.json) with the names NIST files them under, and shows for each what NIST has validated, which vendors with post-quantum validations the watch list does not cover yet, and which processor families the test environments name. Add a vendor to the watch list when a survey group starts on it.

## What a certificate does not show

The steps run from tested to used, and each is a separate claim:

1. An algorithm implementation passed NIST's tests (CAVP).
2. A module containing it was validated (CMVP).
3. A product release ships that module, in a supported configuration.
4. The product uses the algorithm, by default or once configured.

This data covers only steps 1 and 2. In the [readiness records](../readiness/README.md), a certificate goes in a record's `validation` field. It never makes a record `available` by itself; a vendor source has to show that the product ships it. Some CAVP tests run on emulators or prototyping platforms before silicon exists, and their certificates say so in the operating environment (for example AMD's A5805, tested on an emulation platform).

Other limits:

- **No certificate is not a "no".** Validation costs time and money, and many vendors ship post-quantum code without it, or validate later. A vendor missing from this data is unknown, not unsupported.
- **Names are NIST's, not the maker's.** Some validations are filed under a testing laboratory, a reseller or a subsidiary rather than the product's maker, and one vendor can appear under several spellings.
- **Early certificates probably tested drafts.** NIST published the final ML-KEM, ML-DSA and SLH-DSA standards (FIPS 203, 204 and 205) on 2024-08-13. A certificate for those algorithms dated before then was presumably tested against a draft (the AI's inference from the dates alone; the algorithm details on NIST's certificate page give what was tested). LMS and XMSS were approved earlier, in NIST SP 800-208 (October 2020).
- **Dates.** For CAVP, `first_validated` is the date NIST gives on the certificate. For CMVP, `validation_history` lists the initial validation and any updates; an update can add algorithms to an older certificate, so the date post-quantum algorithms were added may be later than the initial validation.
- **FIPS 140-3 only.** FIPS 140-2 certificates are not scanned. NIST stopped accepting new FIPS 140-2 submissions in September 2021, before ML-KEM, ML-DSA and SLH-DSA were standardized; LMS or XMSS on a FIPS 140-2 certificate would not appear here.

## Rebuilding and keeping it current

`pull_nist.py` has three steps. Only `fetch` uses the network.

```sh
python3 data/validations/pull_nist.py fetch --cache /path/to/cache   # download NIST's pages (about 1,400 requests the first time)
python3 data/validations/pull_nist.py parse --cache /path/to/cache   # cache -> cavp-pqc.json, cmvp-pqc.json, in-process.json
python3 data/validations/pull_nist.py views                          # JSON -> the Markdown views
python3 data/validations/pull_nist.py views --check                  # fail if the committed views are stale
```

- **Use a cache directory outside the repository.** It holds NIST's full pages, which can include vendor contact details; those must not be committed. The parser keeps only the fields in the JSON files, and stops if a vendor cell in the queue lists has a layout it does not recognise. Both `parse` and `views` check their output before writing anything, and refuse to write it if anything resembling an e-mail address or phone number is there. That check cannot recognise a person's name or a postal address, so read the diff too.
- **Be polite to NIST.** Requests go one at a time with a two-second pause (`--pause` to change it). When NIST answers "503 Service Unavailable" or "429 Too Many Requests", or times out, which it does when busy, the script waits and retries five times, waiting 30 seconds to 8 minutes, or as long as NIST's `Retry-After` asks, up to 15 minutes. With 3-minute timeouts, one page can take over an hour in the worst case before the script gives up. Other errors, including a failed TLS certificate check, stop the script at once. If it stops, run `fetch` again: validation and certificate pages already in the cache are not fetched again. The search listings are always refetched, including when resuming. A CAVP validation page is fetched once, on the assumption that NIST does not change a validation after issuing it (`--refresh-details` checks that). A CMVP certificate page is refetched when its listing changes (a new date or status) and in any case once the cached copy is more than 2 days old (long enough to resume an interrupted pull), because an update to a certificate, such as added algorithms, does not change its listing. `--refresh-details` refetches everything. `fetch` records the pages of a pull in `fetch-manifest.json` in the cache only when it finishes, and `parse` reads only those pages, so an interrupted or older pull cannot be mixed in. The script reads CAVP's one-validation pages, not its product pages, which repeat every validation of a product and can be too large for NIST to serve.
- **New algorithms are picked up automatically.** The CAVP algorithm list comes from NIST's search form, filtered by name (ML-KEM, ML-DSA, SLH-DSA, LMS, XMSS, HSS, FN-DSA, HQC). If NIST adds an algorithm under another name, add it to `PQC_NAME` in the script.
- **When.** Refresh monthly, and before a readiness pull request that relies on validation data. Commit the refresh through the normal branch and pull request, with the pull date in the title.
- **Check the diff before committing.** NIST can change its page layout. `parse` stops if any CAVP validation page or CMVP certificate page fails to parse, if a queue list has no entries, or if a count (validations, modules, certificates scanned, queue entries) falls by more than 10% from the committed files; a fall that is real (revocations, for example) can be accepted with `--allow-drop`. Smaller breakage, such as one optional field going empty, still needs a look at the diff. Spot-check a few new entries against NIST's pages.

## Checking for recent movements

**In this repository.** [recent.md](recent.md) shows the 90 days up to and including the latest pull; CMVP certificates are dated by their latest validation event, so an update to an older certificate shows there. To see exactly what changed between two pulls, compare the JSON in git. For example, this lists the certificates a pull added:

```sh
git diff HEAD~1 -- data/validations/cavp-pqc.json | grep '^+ *"cert"'
git log --oneline -- data/validations/        # when each refresh happened
```

**At NIST directly, for anything newer than the last pull:**

- **New algorithm validations:** NIST's [CAVP validation search](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/validation-search) has a date range. Choose "Validation" search, pick the post-quantum algorithms, and set the From date to the last pull. As a link, for ML-KEM since the start of November 2026: <https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/validation-search?searchMode=validation&algorithm=179&dateFrom=11%2F01%2F2026>. NIST's number for each algorithm is in [cavp-pqc.json](cavp-pqc.json) under `algorithms_queried`; NIST may renumber them, and the script reads them afresh from the form on each pull.
- **New module validations:** the [validated modules search](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search) with Standard "FIPS 140-3" and the current Validation Year lists the year's certificates, newest first. The search cannot filter by algorithm; open a certificate to see its algorithm list.
- **What is coming:** the [Modules In Process](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list) list shows modules in review, with their stage and date, and the [Implementations Under Test](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/iut-list) list shows modules still at a testing laboratory. Both show a "Last Updated" date. A module named as post-quantum there is a lead for a coming validation, not a validation.

## Fields

Every file has `schema`, `pulled_on` (the date of the fetch) and `generator`.

**cavp-pqc.json**, `validations[]`, one per certificate and implementation:

| Field | Content |
| --- | --- |
| `cert` | CAVP certificate number, such as A8481 |
| `vendor`, `implementation` | As NIST lists them |
| `type` | `software`, `firmware`, `hardware`, `sw hybrid` or `fw hybrid`, as the vendor declared it to NIST; `null` if not given |
| `version` | The implementation version NIST lists |
| `listed_date` | The date in NIST's search listing |
| `first_validated` | The first-validated date on the certificate |
| `algorithms` | The post-quantum algorithm tests on this certificate, such as `ML-KEM KeyGen` |
| `operating_environments` | The environments NIST lists for those tests (processor, platform, operating system) |
| `url` | The certificate on NIST's site |

**cmvp-pqc.json**, `modules[]`, one per FIPS 140-3 certificate that lists a post-quantum algorithm; `certificates_scanned` counts all FIPS 140-3 certificates read:

| Field | Content |
| --- | --- |
| `cert`, `vendor`, `module`, `module_type`, `embodiment`, `overall_level`, `status`, `sunset_date` | As on the certificate |
| `listed_date` | The date in NIST's search listing; in the data pulled so far this is the initial validation, not later updates |
| `validation_history` | Each validation event: `date` and `type` (Initial, Update and so on); the latest date here is the one [recent.md](recent.md) uses |
| `algorithms` | Post-quantum algorithm name to the CAVP certificates that back it |
| `url` | The certificate on NIST's site |

**in-process.json**, `lists.modules_in_process` and `lists.implementations_under_test`: NIST's `last_updated` date, the number of `entries`, and `pqc_named`, the entries whose module name suggests post-quantum work (module, vendor, standard, and status or date).

NIST's validation data is a work of the US government. This directory holds facts drawn from it (names, numbers, dates and algorithm lists) and links back to each certificate, not copies of NIST's pages.
