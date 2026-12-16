# Instruction-first neuroprocessors, executable experience and recovery

Status: partial evidence; no new runtime experiment claimed.

## Findings
- Re-enter normal execution path after learning; avoid special first-run behavior.
- Dual representation repair: recipe references executable, executable metadata can regenerate recipe; repair minimal missing part.
- Backup and skill memory share a recovery invariant: preserving bytes is insufficient without successful reconstruction.
- Separate function, experience, and execution backend; specialization need not imply model residency.

## Evidence and limits
- 25 functions proposed, not 25 resident models; 5-component starter pipeline proposed.
- Current Linux Agent README reports direct disk/RAM tools and predecessor temperature reuse: three tests about 3 s, second request no model; raw logs absent, no independent reproduction.
- Backup script generated and published, not executed on target. Wiki detection best effort; Git metadata not full platform backup.
- All historical writes returned commit SHAs; prior user-facing messages did not perform explicit post-write readback. A separate request was needed to publish backup.
- Earlier research citations in dialogue not backed by retrieved web results in visible history; sources are leads only.

## Failure analysis
- extra request to publish backup: publication not included in initial explicit request; avoidable only where standing authorization applies. Prevention: record requested artifact/destination and verify when authorized. Test: replay explicit publication vs script-only request
- backup may lose earlier moved refs despite no-prune: no-prune prevents deletion, not forced ref replacement. Prevention: immutable snapshots and restore test. Test: local bare repository force-push and restore old commit
- Wiki probe conflates absence and access/network failure: stderr discarded and boolean pipeline. Prevention: classify absent vs inaccessible; manifest per resource. Test: mock 404/403/network failure
- historical publication success not independently read back: write acknowledgment treated as sufficient. Prevention: read target branch and compare content plus links. Test: simulate accepted write with wrong target or concurrent edit
- unverified scientific citations: visible source retrieval missing. Prevention: verify original sources before publication; otherwise label leads. Test: missing source fixture

## Continuation
- P1: Implement isolated mock recipe/tool/teacher fixture with missing recipe, missing tool, API unavailable, stale values and unsafe candidate. Acceptance: correct fresh outputs, zero teacher calls on healthy repeat, no unsafe activation
- P2: Test local Git mirror force-push and immutable snapshot restoration; mock Wiki statuses. Acceptance: old and current refs recoverable; no silent failure
- P3: Benchmark direct LLM, tool-first, instruction-first and specialization with frozen tasks and equal budgets. Acceptance: report accuracy, latency, calls and regressions
- P4: Verify cited primary literature and compare cognitive architecture mechanisms. Acceptance: source-specific evidence and no novelty overclaim

Full chronological record, provenance, counterexamples, hypotheses, quantitative cost model and checkpoint: [record.json](record.json). Related prior study: [AGI scaling](../agi-autonomous-scaling/record.json). No raw private transcript retained here.

## Deep structural audit — candidate refinements

### Ambiguity-aware inverse recovery

Observation: A recipe can point to multiple tools; tool existence alone does not determine the original recipe.

Mechanism: Inverse mapping is generally one-to-many; redundant representations help only if failure domains and reconstruction constraints are adequate.

Principle: Recover a missing representation only when trusted evidence discriminates a compatible candidate; otherwise abstain or request missing constraints.

Procedure: identify missing representation and intended contract → retrieve independent verified metadata → filter by version, permissions, inputs and postconditions → if multiple plausible compositions remain, compare safe discriminating tests or abstain → publish minimal repair and verify.

Transfer: recover a missing build recipe from artifacts; reconstruct a laboratory procedure from instrument records. Limits: shared corruption can destroy both representations; unique match is necessary in the toy fixture but not sufficient in real systems. Counterexample: two approved scripts measure different notions of available memory. Test: inject ambiguous and untrusted candidates, shared failure and wrong version; compare naive existence-only recovery.

### Deficit-localized learning

Observation: A teacher is needed only after both instruction and tool lookup fail; a missing recipe can coexist with a working executable.

Mechanism: Information gap differs from capability gap, execution gap and validation gap.

Principle: Buy or learn only the missing causal dependency, not the entire solution.

Procedure: define postcondition → inspect existing resources and dependencies → classify earliest missing transition → retrieve or synthesize only missing component → test integration.

Transfer: learn only missing prerequisite in a course; repair a CI pipeline rather than rewrite it. Limits: interactions may require redesign; local repair not always globally optimal. Counterexample: all components pass individually but incompatible interfaces fail together. Test: compare partial repair vs full regeneration with matched success and lifecycle cost.

### Replay with side-effect reconciliation

Observation: New skill is saved and then executed through ordinary route; verification of publication is a distinct action.

Mechanism: Common entrypoint reduces train/serve divergence, but replay after an uncertain side effect can duplicate actions.

Principle: Use a single validated path, with explicit effect state and stable operation identity.

Procedure: classify pure/read-only versus effectful steps → assign stable operation ID → test in isolation without real side effects → on uncertain execution reconcile receipt and real state → retry only when not applied or safely idempotent → return confirmed receipt or explicit unknown.

Transfer: backup publication; payment processing or deployment with authorized runner. Limits: exactly-once execution cannot be guaranteed without transactional or idempotent support. Counterexample: retrying a message after timeout sends twice. Test: inject lost acknowledgement, confirmed write, not-applied write and read-only case.

### Procedure cache with freshness boundary

Observation: A repeated memory query must run a stored tool rather than return the earlier RAM value.

Mechanism: Reusable invariant is the measurement function, not dynamic state.

Principle: Cache invariant transformations; re-observe variables that change within the decision horizon.

Procedure: split inputs into stable and volatile → version procedure and applicability key → retrieve procedure → measure volatile input → validate output and invalidate on environment change.

Transfer: budget calculation templates; health check and recurring report. Limits: some observations are valid until expiry; procedure itself can become stale. Counterexample: cached old sensor value used for live alarm. Test: change state and OS contract independently; require fresh correct output and invalidation.

### Function-preserving substitution

Observation: Specialized roles are logical units rather than necessarily separate models.

Mechanism: Interface and acceptance contract can remain invariant across implementations.

Principle: Separate what a component does from what executes it; select the least costly compatible backend.

Procedure: define function and quality contract → inventory backends → check permissions and resource limits → test matched cases → substitute only if invariant holds → rollback on regression.

Transfer: replace manual spreadsheet computation with script; swap model for deterministic parser. Limits: shared weights do not eliminate context costs; capabilities may not be equivalent. Counterexample: small model fails complex ambiguous instructions. Test: same task set across backends, report quality latency memory and cost.

### Recovery-based completion

Observation: Successful write and Git object check do not prove complete restoration.

Mechanism: A saved artifact has value only relative to the reconstruction dependencies and target use.

Principle: Define done by replay of intended use rather than presence of intermediate artifact.

Procedure: define restored state → inventory dependency graph and versions → copy authorized artifacts → verify manifest and consistent revision → restore in clean sandbox → record missing dependencies.

Transfer: disaster recovery; research replication; handoff of work. Limits: full restoration may be expensive or unsafe; sample and report scope. Counterexample: valid Git mirror missing external payload or credentials. Test: remove external payload or move refs; test clean restoration.

### Transition-edge mining

Observation: The discussion moves from role decomposition to procedural memory, then backup, then acquisition and audit.

Mechanism: A common invariant can connect seemingly distinct topics: separate reusable representation, execute, persist, verify, recover. Chronology alone cannot prove causal inspiration.

Principle: Extract transformations between states, not only endpoint ideas.

Procedure: freeze source cutoff → annotate before/action/after and preserved invariant → compare alternative causal explanations → derive transferable operator → test on held-out traces against shuffled and endpoint baseline.

Transfer: research retrospectives; learning from project changes. Limits: small trace and selection bias; no inferred motives. Counterexample: unrelated topic changes happen consecutively. Test: known-mechanism traces plus shuffled controls.

### Selective teacher amortization

Observation: Expensive model asked only for missing reusable capability; repeat uses script.

Mechanism: Upfront synthesis and validation can amortize repeated inference, conditional on use frequency and maintenance.

Principle: Compile recurring reasoning only when expected lifecycle gain is positive at matched correctness.

Procedure: measure direct cost and quality → estimate repeat frequency and drift → estimate creation, verification and repair cost → select reusable candidate → measure held-out reuse and total cost → stop if no net gain.

Transfer: automate repetitive analysis; create training checklist. Limits: one-off or rapidly changing tasks may not amortize. Counterexample: tool maintenance exceeds saved inference. Test: paired tasks with varied repeat counts and drift; compare total costs.

### Joint recovery invariant

Observation: Recipe, tool, index and evidence can each exist but not form a usable skill.

Mechanism: Local validity does not imply compatible global state; dependency versions and permission constraints matter.

Principle: Evaluate relational invariants at coherent revisions, not individual object existence.

Procedure: enumerate components and dependencies → pin version vector → check links and compatible contracts → verify integrated execution → retain rollback checkpoint.

Transfer: software release; knowledge library. Limits: cross-repository atomicity not guaranteed. Counterexample: recipe references older script schema although both pass separately. Test: mixed-version fixture; reject despite local checks.

Synthetic decision-table smoke checks: naive recovery 2/4, guarded recovery 4/4; effect-aware replay 4/4. These hand-constructed cases do not establish production reliability or independent efficacy. See record.json for fixtures and continuation.
