# Hidden mechanisms: autonomous scaling and task-environment co-design
2026-12-17. Qualitative reconstruction from available dialogue and compressed earlier history; no independent efficacy or originality claim. Parent: [record](record.json). Each candidate is inferred, not a measured result. Existing algorithms are donors, not new IDs.

## H1 — Reduce required intelligence by redesigning the task environment
Observation: large model → small local model + private memory + tools → verified fast path. Mechanism: externalize stable procedural and factual work into retrieval and deterministic execution; reserve inference for unresolved decisions. Principle: optimize required capability as well as supplied capability.
Procedure: freeze outcome and quality; partition recurring operations, retrieval, uncertain decisions; reuse verified tools and indexed evidence; measure residual reasoning demand; choose smallest executor meeting held-out criteria; retain fallback and revalidate on drift.
Applications: learning with worked examples and checklists; work with scripts; decision support with explicit criteria. Limits/counterexample: unfamiliar tasks or ambiguous evidence can require more reasoning; brittle scripts may conceal errors. Test: factorial small/large model × tool environment, equal tasks, quality, latency, energy and fallback rate. Donors ALG-0039/0043, tool-first, constraint-based-adaptation.

## H2 — Move ownership before optimizing communication
Observation: shared memory was corrected to one private database per unit. Mechanism: changing ownership removes a mandatory dependency rather than accelerating its requests. Principle: relocate state and decision authority to the locus of repeated use when consistency permits.
Procedure: map state owners and access paths; count mandatory remote dependencies; partition by authority and locality; define explicit exchange contracts; compare local and shared alternatives including synchronization, duplication and recovery; retain only verified benefit.
Applications: edge services, departmental autonomy, offline learning materials. Counterexample: shared financial ledger requiring global consistency; duplicated stale state can be worse. Test: same workload and consistency SLA, remote calls, latency, conflict rate, recovery cost. Donors ALG-0004/0045, AU/1, RAO.

## H3 — Turn corrections into generator constraints
Observation: correcting one diagram required changes across specifications and simulator assumptions. Mechanism: a local correction is evidence of a missing invariant in the artifact generator. Principle: fix the rule producing errors, not merely the latest instance.
Procedure: compare expected/actual; locate first divergent transition; extract smallest acceptance predicate; identify dependent artifacts; add a regression fixture and a legitimate exception; regenerate or patch; verify each dependency and replay on unrelated task.
Applications: recurring work mistakes, learning misconceptions, software review. Counterexample: one-off preference is not a universal rule; overgeneralization blocks valid cases. Test: held-out repeated-error traces versus local-only repair; measure recurrence and false positives. Donors ALG-0034/0075/0077.

## H4 — Frontier by successive constraint removal
Observation: relay saturation led to P2P candidates, then local compute saturation remained; search shifted from building to finding existing solutions. Mechanism: each accepted change alters the active constraint, so optimization is a sequence of different problems. Principle: search for the next limiting condition, not a permanent favorite technique.
Procedure: freeze end outcome; measure baseline; perturb suspected constraint; seek complete existing fix then component; compare under equal budget; reprofile; follow prior-art limitation chain; stop or checkpoint.
Applications: study time, workflow throughput, research novelty. Counterexample: coupled constraints and nonmonotone response invalidate one-factor attribution or binary search. Test: synthetic multi-bottleneck workload with known switches; compare fixed optimization strategy. Donors RAO, AFR-A V3, ALG-0018/0049.

## H5 — Dual representation with one source of truth
Observation: human needed animated HTML; AI needed structured Python logs. Mechanism: representations serve different observers while shared event state prevents divergence. Principle: separate observation interface from system semantics.
Procedure: define canonical state/events and units; generate machine-readable trace; derive human view from same trace; test matching values and invariants; use discrepancies as diagnostics; retain provenance.
Applications: education diagrams and exercises, financial planning dashboards, incident analysis. Counterexample: a visually plausible simulation can still encode a wrong model; shared source does not prove validity. Test: replay fixtures, compare every displayed metric to trace and independently measured events. Donors ALG-0055/0008, reality-twin-novelty-discovery, RAO.

## H6 — Optimize useful work rather than visible activity
Observation: message throughput could rise while root tasks stall; adding routers cannot repair saturated local LLM. Mechanism: proxy improvement can increase coordination work and consume critical-path capacity. Principle: measure terminal outcomes and opportunity cost, not activity.
Procedure: define root task and acceptance; trace dependencies and retries; measure completed accepted tasks, quality, cost and latency; identify proxy divergence; challenge optimizer with a case where proxy improves but outcome worsens; reject proxy-only gains.
Applications: study by retained competence rather than hours, work by accepted deliverables rather than messages, planning by completed goals. Counterexample: intermediate indicators can be useful leading signals if calibrated. Test: compare policies under frozen end metrics and proxy counterexamples. Donors ALG-0008/0044, BDO/RAO.

## H7 — Make waiting a schedulable state
Observation: proposed task A waits for peer while B and C run; response resumes A. Mechanism: dependency wait need not occupy scarce execution slot. Principle: separate blocked state from active resource ownership.
Procedure: identify wait boundaries; persist minimal resumable state; release scarce slot; schedule ready tasks fairly; resume on verified event; bound concurrency, context cost and deadlines; detect cycles.
Applications: batch administrative work, asynchronous learning feedback, build pipelines. Counterexample: switching costs exceed waiting time, or safety requires uninterrupted attention. Test: serial versus async under identical arrivals, p99, throughput, memory, starvation. Donors ALG-0068/0077, DUNA.

## H8 — Transfer mechanisms, not whole systems
Observation: Symphony was selected as donor but mobile constraint required smaller local models and selective reuse. Mechanism: separate a useful causal operator from its original implementation assumptions. Principle: borrow function, preserve target constraints.
Procedure: specify target resource and quality contract; inspect donor code and evidence; isolate mechanism and prerequisites; identify incompatible dependencies; choose minimal compatible adaptation; compare donor, target baseline and adapted version; reject if benefit disappears.
Applications: learning techniques across disciplines, organizational practices across team sizes, software reuse. Counterexample: mechanism depends on removed infrastructure or licensing prohibits reuse. Test: paired target-domain experiments and ablation. Donors ALG-0003/0036/0061, AFR-A/CBA.

## H9 — Bound recursion by conserved resources
Observation: peer fanout grows geometrically; independent local decisions can collectively overload the network. Mechanism: local limits do not imply global limits; a root-scoped budget prevents amplification. Principle: delegate portions of a finite budget, not unlimited permission.
Procedure: assign root ID and resource budget; split disjoint child allocations; enforce deadline, depth and deduplication; reclaim only confirmed unused budget; detect cycles; measure useful output per root.
Applications: project delegation, research rabbit holes, recursive software tasks. Counterexample: strict budget may cut off necessary discovery; adaptive expansion requires explicit policy. Test: adversarial branching and retry fixtures; assert total expenditure never exceeds allocation. Donors ALG-0028/0038, DUNA.

## H10 — Convert interaction into reusable infrastructure
Observation: repeated manual run/upload and repeated requests to publish led to one-command runner, direct GitHub writes and readback. Mechanism: repeated coordination becomes a stable interface and verified postcondition. Principle: automate the transition, not just the operation.
Procedure: map human interventions to missing capability/invocation/data/verification; find authorized existing automation; bind input/output and completion event; checkpoint; verify side effects; retain exception path; compare total lifetime cost.
Applications: recurring reports, learning feedback loops, household administration. Counterexample: rare tasks may cost more to automate; approvals cannot be bypassed. Test: repeated workflows, human minutes, correctness, recovery and permissions. Donor ALG-0077.

## H11 — Evidence-aware compression
Observation: earlier history was compressed, raw logs unavailable; analytic results were distinguishable from measured results. Mechanism: summaries preserve decisions but lose evidence needed to validate claims. Principle: compress access, not provenance.
Procedure: preserve authorized originals and hashes; summarize with locators and evidence classes; mark missing bytes; retrieve primary evidence for consequential claims; prevent unsupported status promotion; checkpoint coverage.
Applications: study notes, research memory, incident reports. Counterexample: inaccessible or confidential originals cannot be published; retain only permitted metadata. Test: truncated vs complete known corpus, claim accuracy and false certainty. Donors ALG-0054/0025/0008.

## H12 — Compose environment, ownership, budget and feedback
Observation: the dialogue moved between model, unit, department, network, simulator and research process. Mechanism hypothesis: the same contract can recur at multiple scales while ownership and budgets bound dependencies. Principle: build a hierarchy of independently testable capabilities, not a hierarchy of unrestricted coordinators.
Procedure: apply H1 to each unit; H2 to state; H9 to delegation; H5 to observability; H6 to evaluation; H4 to improvement; expose a stable capability contract; compose clusters only when measured benefit exceeds coordination; repeat at next scale.
Applications: modular learning curriculum, distributed organizations, edge computing, research agents. Counterexample: globally coupled tasks, skew, quality aggregation and serial critical paths prevent linear scaling. Test: compare flat and hierarchical systems under equal resources, skew and failure; measure scaling efficiency, per-controller load, root quality. No proof of infinite scaling.
 
## Coverage of ten questions
Exceptional leverage H1/H2/H3; implicit procedures H3/H7/H9/H10; reconstructed mechanisms H1–H12; practical life principles H1/H4/H6/H7/H10; algorithm improvement H3/H5/H6/H11; composition H12; cross-domain transfer in each entry; abstraction levels operation→task→unit→cluster→research process H12; overlooked patterns H2/H5/H6/H9/H11. These are candidate mechanisms, not claims of scientific novelty. Next: prioritize H1 factorial experiment and H3 held-out trace replay; no target hardware runner established.
