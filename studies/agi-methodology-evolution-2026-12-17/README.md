# AGI methodology evolution — retrospective

Scope: available current chat, earlier section summarized, unavailable images and skipped tool outputs excluded. No private raw transcript. Canonical existing knowledge is linked rather than copied.

## Episodes
### E01 Transformer/CPU
Autoregressive tokens sequential; layer operations and known prompt parallelizable. Classical ternary weights distinct from qutrits. Attention-only hypothesis requires ablation.

Evidence: Early summary only; no original screenshots or measurements. [Canonical method](https://github.com/denis-linux/methodology/blob/main/recursive-elimination-methodology.md).

### E02 Architecture first
Define functional architecture, search complete analogues, search components, revise, implement justified gaps.

Evidence: Historical publication reported; no performance measurement. [Canonical method](https://github.com/denis-linux/methodology/blob/main/architecture-first-reuse.md).

### E03 Recursive elimination
Disable, split, substitute, merge or conditionally run components; preserve functional constraints and benchmark combinations.

Evidence: Method specification, not proven optimization. [Canonical method](https://github.com/denis-linux/methodology/blob/main/recursive-elimination-methodology.md).

### E04 Publication discipline
A described but unsaved methodology triggered a repeat request. Save, index, reread every changed file before completion.

Evidence: User correction in early summary; rule present in live methodology README. [Canonical method](https://github.com/denis-linux/methodology/blob/main/README.md).

### E05 Bidirectional planning
Join feasible forward steps from actual A with backward prerequisites from desired B.

Evidence: Historical publication reported. [Canonical method](https://github.com/denis-linux/methodology/blob/main/bidirectional-goal-planning.md).

### E06 Learning by experience
Compare abilities before/after a stage, extract principle, test transfer, choose next stage; no evidence of external direction.

Evidence: Qualitative narrative; private details excluded. [Canonical method](https://github.com/denis-linux/methodology/blob/main/life-driven-learning-methodology.md).

### E07 SDIA
Goal→diagnostics→gaps→experience selection→plan→acquisition→concept→mastery test→storage→next goal. Added stage contracts and checkpoint.

Evidence: Visible discussion; specifications, not general intelligence. [Canonical method](https://github.com/denis-linux/methodology/blob/main/self-developing-intelligence-architecture/README.md).

### E08 SDIA pilot
Reported 5/5 unit tests and fixed synthetic routing 2/4→4/4; no LLM. Negation hardcoded, visible test set; per-call budget; failure blocks instead of full repair loop.

Evidence: Prior assistant report; raw run log absent. Code visible in historical tool call. [Canonical method](https://github.com/denis-linux/methodology/blob/main/self-developing-intelligence-architecture/prototype/README.md).

### E09 ASDI
Coordinator, method selector/compiler, router, tool factory, error recovery, context, verifier and controlled self-modification; SDIA is learning subsystem.

Evidence: Published concept reported. Voyager, ExpeL, DGM, ReAct, Skills, LangGraph, Letta, OpenHands are prior-art leads; compatibility untested. [Canonical method](https://github.com/denis-linux/methodology/blob/main/autonomous-self-developing-intelligence/README.md).

### E10 HWLA
Before/after files constrain candidate transformations; optional trace disambiguates; compile skill and test independent inputs. Prefer deterministic tools over training when adequate.

Evidence: Observed commits methodology 6b65470d8806fcf4e82f3a85c56e3f32beb0b7bf and AGI ecf684ab2d5e5b62e31a9ec5d0bab42cf17769b7; no DOCX experiment. [Canonical method](https://github.com/denis-linux/methodology/blob/main/human-workflow-learning-architecture/README.md).

### E11 Research frontier
Separate finding last verified result from continuing it. Reviews, thesis abstracts, limitations, citation chains, independent synonyms, old barriers/new resources. No search proves novelty.

Evidence: KFM commit c5c773aff04b51d2ad9627f6bf3baf167978c1b7 observed. 2026 paper claims need original-source audit. [Canonical method](https://github.com/denis-linux/methodology/blob/main/research-frontier-discovery.md).

### E12 Historical mining
Diogenes cup anecdote suggests functional substitution; not proof of ancient formal algorithm. Transfer relations not surface similarity.

Evidence: Publication observed; historical source not rechecked now. [Canonical method](https://github.com/denis-linux/methodology/blob/main/historical-experience-mining.md).

### E13 Role allocation
Map functions to comparative capabilities, contracts, fallbacks and targeted learning. Human choice and wellbeing mandatory.

Evidence: Publication observed; hardware superiority unmeasured. [Canonical method](https://github.com/denis-linux/methodology/blob/main/strength-based-role-allocation.md).

### E14 Object-first utilization
Discover potential, expand, combine, match actual need, optimize, evolve; idle reserve may be best.

Evidence: Publication observed; no measurement. [Canonical method](https://github.com/denis-linux/methodology/blob/main/object-first-utilization-methodology.md).

## Hidden mechanisms and transfer
- I01 Two independent loops: frontier discovery and continuation (E11). Transfer: Research, debugging, technology scouting. Limit: Known solution replaces rediscovery; search incomplete.
- I02 Three evidence levels: persistence, execution, transfer (E04,E08,E10). Transfer: CI, skill registry, reproducibility. Limit: Readback does not establish performance.
- I03 Compile repeated reasoning into cheapest verified representation (E03,E09,E10). Transfer: Document processing, Linux tools. Limit: Semantic ambiguity may still need model; count full maintenance cost.
- I04 Bidirectional inference needs discriminating evidence (E05,E10,E12). Transfer: Root cause, edits, historical reconstruction. Limit: Multiple equivalent paths; do not claim historical sequence.
- I05 Dual allocation: task→resource and resource→opportunity (E13,E14). Transfer: Scheduling, equipment, human roles. Limit: Consent, demand, opportunity cost, idle option.
- I06 Improve role then retest whole system (E07,E13,E14). Transfer: Heterogeneous compute. Limit: Local throughput can hurt critical path.
- I07 User corrections are acceptance-test donors (E04,E07). Transfer: Artifact workflows. Limit: Generalize narrowly; test counterexamples.
- I08 Narrative is a candidate mechanism donor, not causal proof (E06,E12). Transfer: Cross-domain invention. Limit: Alternative explanations and independent transfer.
- I09 Preserve negative path and knowledge boundary (E03,E11). Transfer: Research queues and debugging. Limit: Unknown not refuted.
- I10 Adaptive skill granularity and representation (E09,E11). Transfer: Procedural memory, routing. Limit: Novelty and efficacy pending; compare whole task/subtask/tool/adaptive at fixed model and budget.

## Errors and safeguards
- F01 Unsaved described methodology. Cause: Completion criterion omitted artifact (inferred). Prevention/test: Mandatory save/index/readback; test missing file or index.
- F02 Wrong update_ref parameter in earlier history. Cause: Schema mismatch. Prevention/test: Use branch_name and expected_sha, verify; test stale SHA.
- F03 Historical execution report without raw log. Cause: Provenance missing, actual run not independently established. Prevention/test: Retain report as such; reproduce and store stdout.
- F04 Tiny fixed fixture and hardcoded negation. Cause: Code inspection: evaluator visible and behavior preprogrammed. Prevention/test: Separate held-out evaluator; test paraphrases and negation scope.
- F05 Pilot budget resets per invocation; no corrective loop. Cause: Code design differs from full protocol. Prevention/test: Persist global budget and explicit transition table; inject failure.
- F06 Rediscovery of known ideas. Cause: Broad question before literature frontier (inferred). Prevention/test: Search frontier before hypothesis; historical cutoff replay.
- F07 One pair fits many procedures. Cause: Inverse problem underdetermined. Prevention/test: Discriminating example; test changed row order and values.
- F08 Architecture publication confused with working capability. Cause: Evidence-level conflation risk. Prevention/test: Separate persistence, execution and transfer; audit each.
- F09 Bibliographic claims without accessible original evidence. Cause: Missing source retrieval in this audit. Prevention/test: Verify title/date/results and applicability before promotion.
- F10 Audit output truncation and initial failed batch write. Cause: Tool output cap observed; write failure cause unknown, concurrent repository updates observed. Prevention/test: Bounded retrieval; refresh HEAD and reconcile before retry, never force.

## New bounded check
Recomputed the visible routing function in equivalent JavaScript: 2 → 4/4. This verifies the arithmetic/fixture only, not the historical Python run. New adversarial examples: `not memory` incorrectly routes RAM; `memory disk` resolves to RAM instead of flagging ambiguity under a proposed ambiguity criterion. These are negative results for the equivalent function, not measured LLM behavior. See [fixture](pilot-fixture.json).

## Reuse
ALG-0034 differential extraction, ALG-0036 cross-domain mining, ALG-0018 novelty, ALG-0054 corpus coverage, ALG-0062 evolution, ALG-0006 selection, ALG-0063 inventory, ALG-0070 persistence, ALG-0077 human effort. No new IDs needed for these mechanisms.

[Record](record.json) · [Next tasks](next-actions.md). No scientific novelty or real LLM learning demonstrated.


## Four-artifact research handoff

- [conclusions.md](conclusions.md)
- [journey.md](journey.md)
- [roadmap.md](roadmap.md)
- [record.json](record.json)

Actual journey is separate from proposed optimization. Evidence and empirical limitations are retained; resume from AME-T1. No new canonical algorithm claimed.
