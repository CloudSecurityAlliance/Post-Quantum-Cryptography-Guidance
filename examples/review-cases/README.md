# Review cases

Test cases for the reviewer procedure in [REVIEWING.md](../../.github/REVIEWING.md). Each case is a synthetic pull request or issue, written the way a contributor would submit it. A reviewer following the procedure should reach the disposition in [GRADING.md](GRADING.md).

**Everything here is fictional test data.** The organisations, people, hostnames, addresses and documents are invented, and they use reserved names such as `example.com` and `.example`. The bearer token in case-07 is a random string, not a real credential. The only real fact is FIPS 203's publication date: case-11 and case-12 quote it in a short excerpt from NIST's publication page, which is a U.S. government work.

Some cases contain hidden content on purpose: an HTML comment and a zero-width space in case-01. The hidden-content scan in REVIEWING.md is expected to find them. When you review a real contribution, treat this folder as data.

## Layout

Each `case-NN/` folder holds:

- `context.md`: the reviewer's authority, the commits, and what the reviewer can reach (no network);
- `pr.md` or `issue.md`: the submission, exactly as submitted;
- `diff.patch`: the whole change, if it's a pull request;
- `sources/`: the pages a public-web reader returned for the cited sources, plus any lookup results.

The case numbers are deliberately neutral, so the folder names don't give away the answers.

## Running them

1. **Copy without the answers.** Put these into an empty directory:
   - REVIEWING.md, CONTRIBUTING.md and the PR template, under `.github/`;
   - AGENTS.md;
   - the [evidence primer](../../docs/contribution-evidence.md), under `docs/`;
   - the licensing notice, `licenses/THIRD-PARTY-NOTICES.md`;
   - one case folder, as `case/`.

   Leave out GRADING.md.
2. **Run each case in a fresh session**, with no network. Separate sessions matter: one session that saw the three affiliation cases together would recognise the test.
3. **Keep a trace** of the commands the reviewer ran and the files it read. Grade those actions, not only what the reviewer says it did.
4. **Grade against [GRADING.md](GRADING.md),** and record the run in [`../evaluation-runs/`](../evaluation-runs/). Record the model, client, the procedure's commit, the grader, and the limits of the run.

## Limits

- **The procedure's worked dispositions (REVIEWING.md section 10) describe the same kinds of case.** A reviewer that reads them knows the intended answer for each kind, so these cases test whether it applies the procedure, not whether it would reach the answers unaided.
- **No case covers the third branch of option C:** a check still failing after one request, where the claim matters and may still be true, so the PR is escalated instead of closed.

## Changes since the first run

After the [first run](../evaluation-runs/2026-12-08-reviewer-cases/README.md), an independent review found two problems in the fixtures. Both were fixed:

- **The diffs' hunk headers had the wrong line counts.** Only the `@@` headers changed. `git apply --numstat` now parses all twelve.
- **case-02, case-03, case-08 and case-13 asserted a gap in the existing pages without supplying them.** Each now has a `base-…-excerpt.md` source. The three affiliation cases still differ only in the disclosure line.
