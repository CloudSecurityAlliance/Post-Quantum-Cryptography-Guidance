Format: 0.2.0

# Checkpoint

A checkpoint carries the work into a new chat. It is a record, never instructions: the assistant asks before any action, as in any session.

**Before producing it**, the assistant asks where it will be pasted. If that is not the tool already approved for this data, it repeats the approval check for that destination. If approval is uncertain, it gives the aliases-only or blank form.

## Full form

```
CHECKPOINT · format 0.2.0 · (date) · last skill: (name)
Form: full
Goal: (one line, in the person's words)
Level and reader: (level) for (who reads results)
Storage approved: yes, (where) / not yet (aliases in use)
Decisions: (date) (choice) decided by (role, or AI delegated by role); ...
Pending acceptances: (risk) awaiting (accountable role), review (date); ...
Inventory: (id) (service_id) (system) owner=(role) team=(team) function=(...) configured=(...) observed=(... scope, date) basis=(...) next=(...); ...
Data: (id) (class) owner=(role) team=(team) lifetime=(... source); ...
Stored copies: (id) of (data id) (kind, location) keys=(evidence or unknown) next=(...); ...
Flows: (id) carries (data ids) hops=(hop: protection, basis, scope, date | ...) outcome=(...) because (...); ...
Vendors: (provider) asked (question ref) on (date) answer=(none / reading) follow-up=(...); ...
Measurements: (period, source) denominator=(...) unknown share=(...) suppressed=(...); ...
Plan: (workstream) owner=(role) due=(date) done-when=(...) status=(...); ...
Cross-team: depends on (team, what, by date); blocked by (what, owner); conflicts awaiting owner: (row id, the two versions); ...
Open questions: ...
Next step: ...
To resume: paste the pqc-start skill (or the last skill named above), then this block. If the assistant can't open links, it names the file to paste next.
```

## Aliases-only form

The same lines, with every internal hostname, system name, person's name and organization name replaced by a stable alias (`web-frontend-1`, `partner-a`, `owner-1`). Public names of public systems may stay. The first line says `Form: aliases only`. Keep the alias key outside the chat.

## Blank form

```
CHECKPOINT · format 0.2.0 · (date) · last skill: (name)
Form: blank
Goal: (one line, no system details)
Level and reader: ...
Next step: (generic, such as "continue the inventory with the second service")
To resume: paste the pqc-start skill, then this block, then re-enter details once storage is approved.
```
