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
Flows: (id) carries (data ids) hops=(hop: protection, basis, scope, date, outcome, reason | ...) outcome=(...) because (...); ...
Vendors: (provider) asked (question ref) on (date) answer=(none / reading) follow-up=(...); ...
Measurements: (period, source) denominator=(...) unknown share=(...) suppressed=(...); ...
Plan: (workstream) owner=(role) due=(date) done-when=(...) status=(...); ...
Cross-team: depends on (team, what, by date); blocked by (what, owner); conflicts awaiting owner: (row id, the two versions); ...
Open questions: ...
Next step: ...
To resume: restate the goal, decisions, the IDs with their unknowns, and the next step, then ask whether to continue. Loading a skill (pqc-start or the last one named) helps with further work but isn't needed to resume.
```

## Aliases-only form

For a destination that isn't approved, or when approval is uncertain. Only these lines travel, generalized:

```
CHECKPOINT · format 0.2.0 · (date) · last skill: (name)
Form: aliases only
Goal: (one line, no system details)
Level and reader: ...
Decisions: (date) (generic choice, such as "learn on a lower-stakes system first"), decided by (role); ...
Progress: (counts only, such as "3 services inventoried, 2 unknowns, 1 plan workstream started")
Next step: (generic, such as "measure the second service")
To resume: restate the goal, decisions, progress and next step, then ask whether to continue.
```

Never in this form: storage locations, hostnames or system names (even as aliases), topology, which systems lack protection, key-protection gaps, risk acceptances, disputed rows, vendor names. If the goal or decisions alone would identify the organization or reveal its risks, use the blank form.

## Blank form

```
CHECKPOINT · format 0.2.0 · (date) · last skill: (name)
Form: blank
Goal: (one line, no system details)
Level and reader: ...
Next step: (generic, such as "continue the inventory with the second service")
To resume: restate the goal and next step, then ask whether to continue; re-enter details once storage is approved.
```
