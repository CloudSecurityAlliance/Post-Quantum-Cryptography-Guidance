# Decision records

Why this project's advice says what it says. Each record covers one piece of work in one readable page: what we knew, how we worked, what was chosen, and what would change it.

| Date | Record | In short |
|---|---|---|
| December 4, 2026 | [Protecting key distribution, and where QKD fits](2026-12-04-key-distribution-and-qkd.md) | PQC first. QKD only as an added layer on fixed, high-value links. |

## How they're written

They use the three perspectives in [contribution evidence](../contribution-evidence.md), which come from the idea of Knowledge, Cognitive and Decision Bills of Materials:

- **Knowledge:** what we know, from which source, and how well it's supported. Includes evidence that points the other way.
- **Method:** what was actually done, with its limits and what went wrong.
- **Decisions:** what was chosen, by whom, what was rejected and why, and when to look again.

Keep it light:

- One page per piece of work, not one file per claim. Use local IDs such as K01, M01 and D01 so that others can point to a line.
- Write a record when a choice is contested, likely to change, or hard to reconstruct later. Most edits don't need one.
- Say who decided. "The AI chose this" is a valid answer, and an important one.
- Say when it was written. A reason written down afterwards is weaker evidence than one recorded at the time.
- Don't rewrite an old record when things change. Write a new dated one that links to it.

This is an experiment, not a fixed format. It's worth keeping if it makes a later question quicker or safer to answer.

**First test, December 4, 2026.** A fresh AI (OpenAI Codex, `gpt-6.2-astra`) was given only the QKD record and an invented 2029 case: a hospital network with a shared 60 km fiber and a certified QKD offer.

- **What worked:** it found the decisions to reopen, kept a device certificate, a traffic test and a shared-fiber demonstration apart as different kinds of evidence, and found a possibly cheaper option.
- **What was missing:** facts about the specific link, a named way to combine keys, and a time horizon that fits the case. One statement claimed more than its source. The record was changed in response.
- **What this doesn't show:** that a record beats the advice page alone, or that it's worth the effort. It was one invented case, and neither was measured.
