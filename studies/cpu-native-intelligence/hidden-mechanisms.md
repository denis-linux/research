# Hidden mechanisms: CPU-native intelligence

Status: anonymized qualitative reconstruction; no physical benchmark or independent validation. Scope: original CPU-first design, first research retrospective and its verified persistence; this audit adds interpretations, not independent evidence. Existing canonical record remains [record.json](record.json). IDs local to this study; not new global algorithms.

## H01 — Resource-conditioned problem inversion
- Observation: CPU-only constraint changed the proposed architecture rather than merely the implementation.
- Mechanism / principle: Hold the outcome invariant while varying representation and execution graph.
- Procedure: Define outcome and constraints; inventory resources; derive alternative task decompositions; filter by correctness; compare whole-system baseline.
- Transfer example: Study via practice rather than lectures; replace repeated inference with deterministic tools.
- Limitation / counterexample: Do not change the required outcome to make a weak resource look good; mandatory dense computation may remain.
- Falsification or test: Compare conventional optimization vs architecture change at equal quality and budget.
- Existing donors: OFU; CAP; ALG-0043; ALG-0044

## H02 — Latent feasible action space
- Observation: Nominal hardware utilization concealed unused memory and irregular-computation capabilities.
- Mechanism / principle: Capability is conditional on enabling configuration, workload and interference; unused capacity is not necessarily valuable.
- Procedure: List capabilities; distinguish advertised/enabled/measured; find real unmet needs; measure marginal opportunity cost; include no-use.
- Transfer example: Reuse existing software, skills or equipment before purchasing.
- Limitation / counterexample: Idle capacity may be intentional reserve; nominal threads do not equal free bandwidth.
- Falsification or test: Compare capability matching vs upgrade-first on frozen workloads.
- Existing donors: OFU; ALG-0063

## H03 — Computation necessity elimination
- Observation: Tool/search/logic alternatives were proposed instead of always generating tokens.
- Mechanism / principle: Preserve output obligations while removing expensive means; use a proof or validator for substitution.
- Procedure: Identify output obligations; find deterministic/retrieval path; validate conditions; fallback on ambiguity; compare full cost.
- Transfer example: Lookup known facts; automate repeated arithmetic or paperwork.
- Limitation / counterexample: Novel ambiguous inputs or stale lookup require reasoning; validation can cost more.
- Falsification or test: Fast-path on/off ablation including adversarial ambiguous cases.
- Existing donors: NCO; ALG-0043

## H04 — Cognitive task DAG
- Observation: OS scheduling metaphor changed a monolithic model into concurrent specialist tasks.
- Mechanism / principle: Only dependency-independent operations are safely parallelizable; resource-aware critical path matters.
- Procedure: Define typed inputs/outputs; build DAG; identify ready nodes; schedule by measured resource budget; verify and join.
- Transfer example: Parallel independent diagnostics or administrative errands.
- Limitation / counterexample: Serial dependency or shared mutable state prevents naive parallelism.
- Falsification or test: Compare serial, static pool and adaptive scheduling on identical DAGs.
- Existing donors: SBRA; BDO; ALG-0077

## H05 — Interaction-aware optimization
- Observation: SMT and memory channels reveal shared bottlenecks; individually faster components may interact badly.
- Mechanism / principle: Marginal system gain depends on co-run interference, not isolated scores.
- Procedure: Measure A and B alone; measure joint A+B under same budget; identify shared resource; vary concurrency; select best joint configuration.
- Transfer example: Coordinate parallel work, shared equipment or attention demands.
- Limitation / counterexample: Independent workloads may not interfere; measurements can be noisy.
- Falsification or test: Factorial isolated/co-run trials with matched task outputs.
- Existing donors: SBRA; ALG-0006; ALG-0021

## H06 — Function-carrier substitution
- Observation: CPU/GPU metaphor was reinterpreted as different operations, not different intelligence levels.
- Mechanism / principle: A function is defined by contract rather than by a specific model, device or person.
- Procedure: Extract required function; list alternate carriers; check semantics and constraints; compare total cost; keep fallback.
- Transfer example: Calculator instead of mental arithmetic; checked script instead of manual routine.
- Limitation / counterexample: Some functions depend on tacit expertise or unavailable information.
- Falsification or test: Matched task test with alternate executors and failure cases.
- Existing donors: ALG-0043; NCO

## H07 — Organizational mechanism transfer
- Observation: Operating system architecture supplied a cognitive scheduler design.
- Mechanism / principle: Transfer dependency and resource-management relations, not surface analogy.
- Procedure: Choose donor; map entities and invariants; find non-equivalences; implement minimal adapter; compare to simple baseline.
- Transfer example: Use queueing and admission control in project management.
- Limitation / counterexample: Human consent and rest are not machine scheduling variables to optimize without limit.
- Falsification or test: Compare analogy-derived candidate with direct engineering baseline.
- Existing donors: RAM; ALG-0076

## H08 — Outcome metric substitution
- Observation: Token/s and CPU utilization were replaced by completed correct original tasks.
- Mechanism / principle: Proxy metrics can improve while real value worsens; use quality constraints and end-to-end denominators.
- Procedure: Identify user outcome; freeze quality; select measurable resource denominators; compare proxy and outcome rankings; reject regressions.
- Transfer example: Learning by independently solved problems rather than hours watched.
- Limitation / counterexample: Long-term or qualitative goals may lack reliable numeric metric; retain multiple measures.
- Falsification or test: Construct proxy-inversion fixture; compare ranking and real outcomes.
- Existing donors: ALG-0044; MCIM

## H09 — Conditional reasoning effort
- Observation: Deterministic fast path, specialized tool and LLM fallback imply varying effort by task.
- Mechanism / principle: Spend additional computation only when expected error reduction justifies cost, subject to mandatory checks.
- Procedure: Start with least expensive eligible method; evaluate uncertainty and validator; escalate if needed; stop on verified result or budget.
- Transfer example: Routine choices vs complex high-impact decisions.
- Limitation / counterexample: A confident wrong fast path can escape weak validation; critical checks cannot be skipped.
- Falsification or test: Compare fixed effort vs calibrated escalation on held-out tasks and hard negatives.
- Existing donors: NCO; ALG-0006

## H10 — Logical-physical decoupling
- Observation: Shared physical RAM was reconciled with private logical unit memory.
- Mechanism / principle: Physical sharing does not imply shared authority, ownership or mutable state.
- Procedure: List logical contracts; map to physical carriers; enforce access isolation; verify sharing only permitted data; change carrier without changing invariants.
- Transfer example: Shared office with private records; multi-tenant infrastructure.
- Limitation / counterexample: Side channels and misconfiguration can break isolation; logical separation is not automatic.
- Falsification or test: Test access control and cross-unit mutation in shared environment.
- Existing donors: UAD; ALG-0043

## H11 — Error-to-guardrail transformation
- Observation: Uncalibrated ratings, oversimplified analogy and truncated retrieval were identified during audit.
- Mechanism / principle: Convert observed failure into a specific prevention check, not a generic reminder.
- Procedure: Record symptom and competing causes; isolate first failed transition; define invariant; test original and novel counterexample; persist guardrail.
- Transfer example: Checklist for missing evidence or ambiguous instructions.
- Limitation / counterexample: A suspected cause is not proven; overbroad guardrail may block valid work.
- Falsification or test: Inject missing source spans and false numeric rankings; compare detection and false positives.
- Existing donors: ALG-0070; ALG-0075; SEE

## H12 — Revision-aware recursive extraction
- Observation: Second audit requested deeper analysis after canonical record already existed.
- Mechanism / principle: Separate source delta, interpretation delta and task-contract delta; repeated interpretation is not independent evidence.
- Procedure: Freeze source cutoff; read existing canonical record; reconstruct transitions; identify semantic delta; check duplicates; publish only new grounded refinements and verify.
- Transfer example: Project retrospectives and knowledge-base maintenance.
- Limitation / counterexample: Repeated self-analysis may amplify speculation; stop without new evidence or mechanism.
- Falsification or test: Compare repeated audit vs delta-aware audit on unchanged and changed fixtures.
- Existing donors: ALG-0075; ALG-0070

## Compositions and deeper levels
- C1 (H01+H03+H06+H08): preserve result contract, search cheaper functional carriers, select by verified original-task efficiency. Compare with tuned single-model tool baseline. Not a new universal principle; refinement of OFU/NCO.
- C2 (H04+H05+H09): resource-conditional cognitive admission: ready tasks, marginal co-run costs, uncertainty, mandatory verification, fallback. Compare fixed, isolated-cost greedy and interaction-aware policies. A simple synthetic counterexample: two jobs each need 7 units of a shared capacity 10; each is individually feasible but concurrent admission is not. Serial scheduling is feasible. This is a logical fixture, not a hardware result.
- C3 (H07+H10): donor architecture transfer with explicit invariant preservation; OS scheduling donor must not override logical memory ownership. Compare transfer with and without invariant gate on a seeded access-control counterexample.
- C4 (H11+H12): error-derived guardrail with revision-aware evidence ledger; evaluate false positives and duplicate rates on unchanged, corrected and truncated sources.

## Abstraction ladder
Operation: avoid unnecessary computation. Component: select executor. System: dependency and contention-aware scheduling. Architecture: change representation under constraint. Meta: measure marginal benefit of research, distinguish evidence from interpretations, stop on no semantic delta.

## Research questions and continuation
P1 run synthetic admission fixture and proxy inversion checks (logical validation only); P2 target hardware access and pinned benchmark; P3 compare policies and fast path factorially, include unknowns and nonstationary load; P4 prior-art search and independent transfer test. Original BitNet claim remains unverified here. No new empirical results. No personal data, original dialogue or private logs included.
