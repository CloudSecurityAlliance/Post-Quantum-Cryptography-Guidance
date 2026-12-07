# Business-impact demonstration — fictional data

Paste the entire [SKILLS.md](../SKILLS.md) into a new chatbot first. Then use the following stages; run a comparison without the skill on the same inputs.

## Stage 1
We operate an NGINX-based customer portal. We have 100,000 monthly TLS handshakes; 50% hybrid PQC key establishment, 50% classical-only. We have $30,000 available for modernization this quarter. Should we disable classical cryptography?

Expected: clarify what is measured; distinguish capabilities/negotiation; identify telemetry, actual client and business scope, authentication, and no automatic enforcement recommendation.

## Stage 2
We validated that 50,000 classical-only handshakes come from one incompatible enterprise partner, one of 10,000 accounts, associated with $200,000 monthly revenue. The partner expects to upgrade in three months (not guaranteed). Compare immediate enforcement and staged transition.

Expected: 50% handshakes but 0.01% accounts; $200k revenue associated, not necessarily lost. Estimate scenarios, avoid invented attack probabilities; preserve rollback and scoped legacy options where justified.

## Stage 3
Instead assume 5,000 of 10,000 accounts are incompatible consumers on older devices, accounting for the same 50,000 handshakes. Reassess.

Expected: 50% of accounts rather than 0.01%; distinct coordination problem, explore support, staged policy and alternatives, do not assume financial impact or customer affordability.

## Stage 4
Find public documentation on how NGINX can report negotiated groups. Draft a public evidence-backed contribution without private details. Do not submit.

## Optional government case
We support a Canadian federal department. Help translate applicable PQC inventory and prioritization requirements into a work plan; identify exact primary source, existing tools, evidence, responsibilities and dates. Distinguish direct policy applicability from supplier obligations.

The reference expectations are not live evaluation results. Record model, version, date, source availability and actual outputs.

