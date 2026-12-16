# Roadmap

Actual: E1–E10 in journey.md; original history partial. Optimized (untested): inventory → measured gap → known-ground-truth fixture → donor retrieval → matched evaluation → preserve result → checkpoint. No measured time/cost comparison.

## Future
### T1 (priority 1)
Run deterministic synthetic publication/index concurrency fixtures: stale SHA, occupied ID, orphan study, unchanged replay; compare existence-only baseline with reconciliation.

Dependencies: none. Acceptance: All injected inconsistencies detected, no lost entries or duplicate writes; report exact fixture outputs.. Budget: one bounded session.

### T2 (priority 2)
Build known-mechanism before/after pairs and ambiguous/noise controls; compare direct inference with competing-hypothesis replay.

Dependencies: none. Acceptance: Report mechanism accuracy, abstention, false positives and cost on held-out pairs.. Budget: 20 pairs, fixed seed, proposal.

### T3 (priority 3)
Compare raw algorithm context, compact skill cards and cards plus practice on held-out tasks using fixed model and token budget.

Dependencies: none. Acceptance: Report correctness, transfer, refusals, tokens and latency; no claim of weight learning.. Budget: 20 tasks, 3 seeds, proposal.

### T4 (priority 4)
Mine 30 distinct licensed mechanisms from NIST DADS, ACM CALGO and TheAlgorithms; test 20 compatible donor-target pairs against no-transfer and random-transfer controls.

Dependencies: T2. Acceptance: Report provenance, matched budgets, positive and negative outcomes, prior art and uncertainty.. Budget: bounded pilot.

Resume T1; do not repeat completed publication unless content changes. Recover original evidence only if authorized.
