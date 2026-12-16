# Constraint-driven targeted algorithm-skill practice: ablation is not learning

**Status:** hypothesis_design_only. **Scope:** current available chat; older parts reconstructed from compressed summaries, not original private transcripts. Independent empirical validation absent unless explicitly stated.

## Goal and verified scope
Test whether limiting a shortcut during controlled practice improves subsequent algorithm synthesis on held-out tasks; isolate exposure, memory and weight-update effects.

## Chronological episodes
1. **Induce target algorithm-generation behavior.** Propose restricting a model's habitual shortcut and assign tasks forcing new algorithms → Theory stated, no actual training run reported in accessible current dialogue. Evidence: S4; direct_dialogue.
2. **Separate restriction from capability loss.** Document CDEL: remove tool availability instead of altering weights; keep verifier and safe primitives → CDEL v0.2 includes conditional curriculum and control design. Evidence: S1; direct_document.
3. **Avoid duplicate concept.** Check EFAC extension is alias of CDEL → Existing CDEL explicitly treats EFAC as same idea, no separate methodology needed. Evidence: S1; direct_document.

## Observations and findings
- Task forcing can increase observed use of a behavior without changing underlying model weights.
- If a familiar library is removed, more generated code does not imply better algorithmic skill; correctness can fall.
- Independent success on fresh families after restoring ordinary tools is a stronger transfer indicator than output length in restricted tasks.
- Ablating a physical model component can damage unrelated skills; tool permission restriction is a reversible first intervention.

## Claims and negative results
- **observed:** CDEL specification and EFAC same-concept extension are saved in methodology. Limits: No experimental learning effect shown. [S1]
- **hypothesis:** Artificial restrictions cause persistent improved novel algorithm synthesis. Limits: No controlled training run, heldout outcomes or novelty review. [S1, S4]
- **refuted:** Restricting tools updates neural network weights by itself. Limits: Weight updates require a separate training procedure. [S1]
No absent experiment is treated as an observed negative result.

## Errors, cause hypotheses and prevention
1. **Risk of mistaking forced algorithm output for trained intelligence.** Only design and illustrated sorting example; no measured improvement Cause (high conceptual distinction): Behavioral elicitation and learning are different mechanisms. Correction: Matched controlled trials and post-intervention held-out evaluation. Verification: proposed only. Prevent/test: Gate claim on observed held-out transfer; frozen evaluator (CDEL-T1).
2. **Potential shortcut bypass or contamination.** Not executed Cause (test risk): Uncontrolled access to memorized and external algorithms possible. Correction: Tool policy and task generation with independent hidden tests. Verification: not run. Prevent/test: Capture tool calls and compare with unrestricted arm (CDEL-T1).

## Hidden algorithms, transfer and counterexamples
- **CDEL+ALG-0021+0034:** Measure pre-intervention skill → randomize practice with and without shortcut restriction → keep feedback/experience budget matched → separately manipulate external memory and training → remove restrictions for equal-condition held-out transfer tests → record errors, regressions, cost and uncertainty. Preconditions: safe reversible tool controls; access to test runner. Outputs: per-arm raw logs; skill comparison; transfer or null result. Failure cases: distribution shift, shortcut leakage, evaluation leakage, confusing retrieval with learning.
- Transfer candidate: Systems optimization training: restrict a profiler as a controlled study only, then restore it for production. **Untested.**
- Transfer candidate: Architecture design practice: require design under component availability constraints and test new domains. **Untested.**
- Transfer candidate: Agent selection skills: hide rote answers for practice, restore normal resources during final assessment. **Untested.**

## Next questions and actions
- Can restrictions improve correctness of algorithm design rather than merely increase effort?
- Does external verified memory outperform restricting it?
- Which restrictions preserve unrelated abilities and reduce total learning cost?
- **CDEL-T1:** Create a synthetic safe task suite with train/heldout families and frozen evaluator. Test unrestricted versus restricted tool use, with and without verified external memory. Acceptance: Per-arm correctness, cost, failures and post-restriction transfer; hold all other conditions constant.
- **CDEL-T2:** If a real training loop is available, add matched weight-update condition with learning curves and unrelated-skill regression. Acceptance: Independent heldout gains and rollback, no novelty claim without literature search.

## Evidence boundaries
- S1: [public artifact](https://github.com/denis-linux/methodology/blob/main/constraint-driven-experience-learning.md) — CDEL v0.2 read in current audit, includes EFAC same-concept alias and factorial design; public.
- S2: [public artifact](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0021.json) — counterfactual ablation algorithm read in current audit; public.
- S3: [public artifact](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0034.json) — before/after extraction algorithm read in current audit; public.
- S4: Private source excluded — sanitized current user idea about removal of helper mechanism; private abstract.

[Machine record](record.json) · [Journey and 3 roadmaps](journey.md). No private dialogue, raw local logs or confidential implementation details are published.
