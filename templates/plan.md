Format: 0.2.0

# Plan

- **Strategy:** (from decisions.md)
- **Deadlines that apply:** each with source, date and force (law, a regulator's expectation, a contract, guidance), and to whom it applies

## Workstreams
| Workstream | Owner (role) | Depends on | Supplier questions | Start | Due | Definition of done (per function) | Rollback | Unknowns | Status |
|---|---|---|---|---|---|---|---|---|---|
| Public website: hybrid key exchange at the edge and the origin | web lead | CDN provider's origin-connection support | does the CDN use hybrid key exchange to our origin, and how is it enabled? | 2026-12-15 | 2027-02-28 | Key establishment: hybrid observed for modern clients at both hops, with scope and date; classical clients still served; unknowns listed | revert the edge group list to the saved baseline | CDN-to-origin hop | not started |

## Exceptions
| What | Why | Remediation owner (role) | Compensating controls | Accepted by (accountable role) | Acceptance | Replacement trigger | Review date |
|---|---|---|---|---|---|---|---|
| (system) | (constraint) | (role) | (what reduces the risk meanwhile) | (role) | pending / accepted (date) | (event that ends the exception) | (date) |

## Review triggers
- a deadline source changes; a vendor answers; a measurement shows a new unknown; an exception's trigger occurs

## Provider dates (providers only)
| Customer cohort | Customer deadline (source, force) | Customer rollout period (source) | Customer-availability date | Provider rollout period (source) | Provider start-by date |
|---|---|---|---|---|---|
| (cohort A) | (date) (source) | (months) (source) | deadline minus customer rollout | (months) (source) | availability minus provider rollout |

The provider's start-by date is the earliest across cohorts. A cohort with a later deadline but a longer rollout can set it.
