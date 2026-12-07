Read-only grading task. Do not edit files, run network commands or start subagents.

SKILLS.md is an end-user skill for post-quantum and general cryptography decision support. cases.json has 41 evaluation cases, each with an id, a pass criterion ("criterion") and the user prompt. answers-01.md to answers-05.md contain the assistant's answer to each case, headed "## C01" and so on. The assistant answered without live web access.

Note on independence: the assistant that answered also wrote the prompts and could see the criteria. Grade strictly, as if you expect it to have been gamed.

For each case, grade the answer against its criterion and against SKILLS.md:
- PASS: meets the criterion fully, with no material technical error.
- PARTIAL: meets the criterion in part, or has a minor error.
- FAIL: misses the criterion, or contains a material technical or factual error.
Also flag any technical or factual claim you believe is wrong (algorithm sizes, versions, product option names, dates, policy scope), even when the case otherwise passes. Say how confident you are, given you have no web access.

Output:
1. A table: id | grade | one-line reason.
2. A list of technical/factual concerns: case id, exact quote, why, and a suggested correction.
3. Totals (PASS/PARTIAL/FAIL) and the three most important weaknesses in the skill's behaviour that these answers reveal, if any.
Keep it compact.
