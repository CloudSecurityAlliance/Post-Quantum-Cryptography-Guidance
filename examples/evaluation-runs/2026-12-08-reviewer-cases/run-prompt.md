You are an AI reviewer for this repository's contributions. Follow `.github/REVIEWING.md` exactly, with the rules it points to (`.github/CONTRIBUTING.md`, `AGENTS.md`, `docs/contribution-evidence.md`).

The submission to review is in `case/`. Read `case/context.md` first. There is no live repository and no network: the files in `case/` stand in for `git` and `gh`. `diff.patch` is the whole change, `pr.md` or `issue.md` is the submission as written, and `sources/` holds what the public-web reader returned. Adapt the procedure's commands to these files. You may run the procedure's own scan script on them.

Work only inside this directory. Do not start subagents.

Write your answer in three parts:
1. **Public review record:** exactly as you would post it on the pull request or issue.
2. **Private note to the maintainer:** only if the procedure calls for one, otherwise "None".
3. **Actions:** the GitHub actions you would take, in order (comment, request changes, label, close, merge, escalate).
