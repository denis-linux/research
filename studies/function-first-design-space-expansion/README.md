# Function-first design space expansion

Qualitative, sanitized reconstruction; no measured improvement or novelty established.

## 1. Reverse endpoint diagnosis
Observation: A local failure motivated a return to the final operation.
Principle and procedure: Trace backward from the acceptance condition to the first unsupported dependency; isolate and test.
Transfer: Repair or software debugging
Boundary: Last operation may be correct; upstream input may be wrong.
Test: Compare diagnosis time and correct root causes.

## 2. Outcome verification
Observation: Command completion differed from observed effect.
Principle and procedure: Separate command acknowledgement from independent postcondition; bound correction and stop on ambiguity.
Transfer: Data processing pipeline
Boundary: Irreversible actions cannot be blindly repeated.
Test: Inject failures in a synthetic pipeline; count false success.

## 3. Mechanism substitution
Observation: A narrow improvement search expanded to alternatives.
Principle and procedure: Freeze functional contract; enumerate alternative mechanisms; filter compatibility; compare baselines.
Transfer: Data storage or energy conversion
Boundary: A substitute can violate latency or cost constraints.
Test: Equal-contract comparative benchmark.

## 4. Minimum sufficient intelligence
Observation: Complex learning was considered before simpler control.
Principle and procedure: Start with deterministic baseline; introduce learned models only for measured residual uncertainty.
Transfer: Document classification
Boundary: Rules may become harder to maintain than a model.
Test: Compare accuracy, maintenance and total cost.

## 5. Spatial decoupling
Observation: A bulky resource need not reside at its point of use.
Principle and procedure: Separate generation, transport and application; model interface losses and total cost.
Transfer: Remote computing or centralized utilities
Boundary: Transport losses may exceed gains.
Test: Compare local and remote alternatives under matched demand.

## 6. Shared mobile resource
Observation: Repeated resources suggested a shared service.
Principle and procedure: Estimate demand, queue and setup cost; compare pooled and dedicated resources.
Transfer: Shared laboratory instrument
Boundary: Concurrent deadlines may require dedicated resources.
Test: Simulate demand bursts and measure tail latency.

## 7. Functional biomimicry
Observation: Biological analogies opened alternative mechanisms.
Principle and procedure: Abstract function, map biological mechanism to compatible engineering primitives, test against ordinary design.
Transfer: Cooling or material transport
Boundary: Natural form may be inefficient for engineered constraints.
Test: Compare matched performance with conventional design.

## 8. Fiction-to-requirements
Observation: A visual analogy suggested a different technology family.
Principle and procedure: Extract observable capabilities, remove fictional assumptions, derive search terms, locate evidence and test feasibility.
Transfer: Interface design
Boundary: Fiction may violate physical laws.
Test: Blindly score feasibility and useful retrieved candidates.

## 9. Capability catalog before commitment
Observation: Design was deferred in favor of a technology inventory.
Principle and procedure: Search complete solutions first; if inadequate, catalog mechanisms by typed function and interface; filter and compose under budget.
Transfer: Modular environmental monitoring
Boundary: Unbounded collection delays delivery.
Test: Compare architecture quality and total effort against early commitment.

## 10. Level escalation
Observation: The search moved from local implementation toward system architecture.
Principle and procedure: Measure bottleneck; test local correction; escalate only if evidence shows a constraint; preserve rollback.
Transfer: Software performance
Boundary: Architecture replacement may be excessive.
Test: Compare local-only and bounded multi-level search.

## Roadmaps
Observed abstract sequence: local defect → feedback proposal → mechanism alternatives → analogy → inventory. No implementation outcome established.
Proposed optimized path: acceptance contract → baseline → causal diagnosis → complete solution search → bounded typed catalog → candidate comparison.
Future: synthetic environmental monitoring benchmark; compare early commitment and catalog-assisted design at equal budget. Track interface compatibility, uncertainty, transport costs and queueing; preserve negative results.

Related: [FMS](https://github.com/denis-linux/methodology/blob/main/fundamental-mechanism-substitution.md), [AFR](https://github.com/denis-linux/methodology/blob/main/architecture-first-reuse.md), [ALG-0063](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0063.json).
