# Autonomous agent scaling — retrospective
Canonical machine-readable [record](record.json). Scope: available current dialogue and compressed earlier history, not an exhaustive original transcript. No personal data or raw private logs included.

## Findings
The architectural invariant is private local memory and local inference per autonomous unit. Departments route tasks, not shared employee memory. Local-first, bounded peer calls, asynchronous waiting, hierarchical discovery and direct peer transport are candidate mechanisms. The most useful metric is completed original tasks at fixed quality and resources, not messages.

The reported analytic sweep predicts router saturation at 3000/500/100 units for 1/6/30 peer calls per minute and 100 messages/s capacity. At 60 and 300 calls/min the local compute model is already overloaded. These are conditional calculations, not measured physical capacity. The reported sampled results and parameters are preserved in record.json; original raw report is missing. A conditional 97.5% central relay payload reduction does not imply equivalent network or end-to-end speedup.

## Negative evidence and prevention
Shared-memory diagrams violated ownership; correct specifications and test ownership in every representation. Same-model adaptive trials are circular validation; use independent event simulation and real measurements. Tool quota failure motivates bounded retrieval with coverage checkpoints. Repeated manual handoff motivates authorized artifact collection, not bypassing permissions. A recent paper or largest published experiment does not establish a scientific frontier.

## Resume
Follow prioritized next_actions in record.json. Retrieve primary artifacts and literature before claiming novelty. No empirical improvement or unlimited scaling is established. Reuse existing RAO and ALG-0077 rather than duplicating their procedures.

## Hidden mechanisms
[H1–H12: grounded candidate mechanisms](hidden-mechanisms.md), including task-environment co-design, ownership, correction propagation, proxy divergence and conserved delegation budgets. Next tests: model-size × environment factorial and held-out correction replay. All candidates remain unvalidated.
