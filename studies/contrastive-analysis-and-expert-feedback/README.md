# Contrastive analysis and expert feedback

Anonymized retrospective of an analytical workflow. No personal data, original messages, or identifying case details. Scope: accessible ordered interactions through the audit request; earlier claims about a source were not independently rechecked. This is qualitative experience, not a confirmed scientific discovery.

## Findings
### H1: Type gate before optimization
- Observation: Successive answers substituted an abstract theme for the requested concrete representation.
- Mechanism hypothesis: An optimizer can improve the wrong output type indefinitely; a type gate prevents category errors before scoring.
- Principle: Validate the kind of result before its quality.
- Procedure: Extract requested result type and exclusions → Construct positive and negative examples → Reject wrong-type candidates before ranking → Preserve the type during revision.
- Transfer: Architecture vs feature list; diagnosis vs symptom; literary image vs theme.
- Limit: Some tasks permit hybrid or disputed categories; ask only when the distinction changes the result.
- Counterexample: A request for an abstract theme should not require a physical object.
- Test: Compare wrong-type rate on blinded tasks with and without gate.
- Evidence: observed failure; proposed safeguard

### H2: Contrastive evidence selection
- Observation: Multiple candidates explained the same broad passages; a difficult episode exposed the weakness of the leading interpretation.
- Mechanism hypothesis: Evidence common to all candidates increases compatibility but does not discriminate; search for observations predicted differently by alternatives.
- Principle: Choose the next observation by its ability to change the decision, not its ease of supporting the favorite.
- Procedure: Freeze candidates and criteria → Map each candidate's explicit predictions to units → Identify disagreements and unexplained high-weight units → Inspect original evidence for those units → Update ranking or retain ambiguity → Check full coverage before conclusion.
- Transfer: Fault isolation, competing causal explanations, procurement, textual interpretation.
- Limit: Predictions must be grounded and not fitted retrospectively; ambiguous evidence may not separate candidates.
- Counterexample: All hypotheses predict the same observation; adding repetitions cannot distinguish them.
- Test: Compare equal-budget coverage-first vs disagreement-first retrieval on held-out tasks; measure candidate discrimination and coverage.
- Evidence: observed qualitative example; unvalidated transfer

### H3: Feedback as executable acceptance predicate
- Observation: A single concrete counterexample yielded a more useful correction than requesting the entire expert method.
- Mechanism hypothesis: An expert can recognize a violation without verbalizing their full procedure; turn the violation into a narrow test and propagate it.
- Principle: Ask for the smallest discriminating observation, not an entire theory.
- Procedure: Capture rejected output and reason → Infer minimal predicate plus alternative interpretations → Apply to all affected candidates → Replay original and new examples → Keep rule scoped until transfer is tested.
- Transfer: Code reviews, tutoring, design review, personal decision-making.
- Limit: Expert preference is not factual truth; sparse corrections may be ambiguous.
- Counterexample: A reviewer dislikes a correct answer solely for stylistic reasons; factual rule must not change.
- Test: Blind comparison of minimal-feedback vs full-procedure requests; measure correctness and correction turns.
- Evidence: existing ALG-0034/0077; no new rule

### H4: Depth as marginal explanatory gain
- Observation: Moving from names of objects to relations and role reversals created a richer hypothesis, but it still did not prove the required answer type.
- Mechanism hypothesis: Representational shifts expose invariants, yet abstract explanations can drift away from the deliverable.
- Principle: Deepen the representation, then map back to the required result and test newly explained evidence.
- Procedure: Set obvious baseline → Represent entities, relations, transitions and formal patterns → Find a candidate invariant → Map back to answer type → Require specific newly explained observation and alternative comparison → Stop when gain stalls.
- Transfer: System architecture, debugging, learning from literature.
- Limit: Novel complexity and metaphor are not evidence; simple answers can be right.
- Counterexample: A complicated causal narrative with no additional predictions is not deeper.
- Test: Blind review with fixed corpus and budget; measure additional supported explanations and type fidelity.
- Evidence: existing ALG-0075; qualitative reinforcement

### H5: Separate discovery from presentation
- Observation: A short requested deliverable repeatedly acquired extra methodological material and required another compression request.
- Mechanism hypothesis: Internal investigation and external artifact have different optimal detail; combining them shifts editing work to the user.
- Principle: Maintain rich internal evidence and render the exact requested interface.
- Procedure: Freeze final format → Store evidence and reasoning summary separately → Compose concise output → Check length, standalone usability and factual support → Expose detail only when requested.
- Transfer: Executive decisions, incident reports, educational answers.
- Limit: Do not omit material uncertainty or safety information to meet brevity.
- Counterexample: A request for full audit requires detail, not only a summary.
- Test: Measure follow-up formatting requests and correctness at matched constraints.
- Evidence: existing ALG-0077; no new rule

### H6: Proof-state separation
- Observation: Earlier answers asserted complete source review without a visible verification trace; later repository writes had actual tool-confirmed readback.
- Mechanism hypothesis: Retrieval, inspection, inference, persistence and independent validation are distinct state transitions.
- Principle: Do not promote a claim based on a different kind of success.
- Procedure: Track source availability and inspected portions → Bind each claim to evidence → Mark hypotheses separately from established facts → Verify publication by readback → Only mark efficacy validated after independent tests.
- Transfer: Research, deployment, procurement, audit.
- Limit: Missing visible trace does not prove a claim false; mark unverified.
- Counterexample: A successfully saved test plan is not a successful experiment.
- Test: Inject missing source, failed write and unexecuted test; require exact status.
- Evidence: existing ALG-0070/0077/0075; observed publication verification

### H7: Concurrent improvement as semantic merge
- Observation: During an update, the canonical version advanced twice; rereading preserved changes from other work.
- Mechanism hypothesis: Optimistic concurrency plus semantic deduplication avoids overwriting independent progress.
- Principle: Treat a changed baseline as information, not an error to bypass.
- Procedure: Read current revision and planned delta → Detect revision mismatch → Re-read and compare semantic overlap → Merge only missing compatible changes → Write with revision guard → Read back.
- Transfer: Collaborative policy editing, code, shared plans.
- Limit: Conflicting invariants require resolution, not automatic concatenation.
- Counterexample: Two mutually exclusive access policies cannot both be silently merged.
- Test: Race two synthetic updates; require no lost changes or duplicate rules.
- Evidence: observed read-reconcile-write; existing safeguard

## Synthesis
The high-leverage composition is type gate → full evidence map → contrastive evidence selection → hard-case challenge → deeper representation → map back to requested type → bounded expert feedback → verified delivery. A second composition is feedback predicate → regression fixture → canonical algorithm patch → revision-aware readback. The latter was partially observed, not independently benchmarked. Do not equate repeated confirmations with discriminatory evidence or user approval with truth.

## Deduplication
Screened repository inventories and relevant canonical records ALG-0075, ALG-0034 and ALG-0077, and methodology's fundamental-mechanism-extraction, contradiction-driven-learning-and-optimization, sequential-dialogue-learning, semantic-deabstraction and literary-experience-extraction. Full-text exhaustive deduplication is not established. H2 is a targeted refinement of ALG-0075, not a new algorithm ID. Other candidates reuse existing records. No separate methodology is necessary.

## Next experiment
Use independent annotated source-based and diagnostic tasks; freeze evaluator, budget and acceptance criteria. Compare coverage-first against contrastive retrieval plus final full-coverage gate. Include identical predictions, missing sources and simple correct answers. Measure correctness, coverage, discriminator retrieval rate, avoidable user corrections and cost. No experiments run in this audit.
