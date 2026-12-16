# Research journey / Дневник

Scope manifest: 3 public reference(s) and 1 sanitized private source abstraction(s). Current files inspected only where stated. Exact original chat timestamps and unavailable earlier tool outputs not reconstructed.

## Actual roadmap — доступная хронология
### Step 1
- Starting state: User suggests taking an already trained model, removing a helper/parameter, and forcing algorithm invention to build skill.
- Question: Induce target algorithm-generation behavior
- Action and rationale: Propose restricting a model's habitual shortcut and assign tasks forcing new algorithms
- Tool: dialogue/GitHub where indicated; raw parameters unavailable for old steps.
- Observed outcome: Theory stated, no actual training run reported in accessible current dialogue
- Evidence: S4; confidence: direct_dialogue.
- Next: Separate restriction from capability loss.

### Step 2
- Starting state: Theory stated, no actual training run reported in accessible current dialogue
- Question: Separate restriction from capability loss
- Action and rationale: Document CDEL: remove tool availability instead of altering weights; keep verifier and safe primitives
- Tool: dialogue/GitHub where indicated; raw parameters unavailable for old steps.
- Observed outcome: CDEL v0.2 includes conditional curriculum and control design
- Evidence: S1; confidence: direct_document.
- Next: Avoid duplicate concept.

### Step 3
- Starting state: CDEL v0.2 includes conditional curriculum and control design
- Question: Avoid duplicate concept
- Action and rationale: Check EFAC extension is alias of CDEL
- Tool: dialogue/GitHub where indicated; raw parameters unavailable for old steps.
- Observed outcome: Existing CDEL explicitly treats EFAC as same idea, no separate methodology needed
- Evidence: S1; confidence: direct_document.
- Next: Research tasks below.


## Optimized roadmap — proposed, not tested
1. Search canonical repository index and existing relevant studies first.
2. Reconcile available evidence, exact versions and proof type before drafting.
3. Extract only the semantic delta; preserve negative feedback and counterexamples.
4. Apply the smallest reusable change using existing ALG IDs and methodology paths.
5. Publish bounded atomic updates and read back exact payload/index; benchmark separately.
No measured time or cost saving over actual roadmap is claimed.

## Future roadmap — resumable
- CDEL-T1 (priority 1): Create a synthetic safe task suite with train/heldout families and frozen evaluator. Test unrestricted versus restricted tool use, with and without verified external memory. Dependencies: none. Acceptance: Per-arm correctness, cost, failures and post-restriction transfer; hold all other conditions constant.
- CDEL-T2 (priority 2): If a real training loop is available, add matched weight-update condition with learning curves and unrelated-skill regression. Dependencies: CDEL-T1. Acceptance: Independent heldout gains and rollback, no novelty claim without literature search.

## Coverage and open evidence
- Original private chat bytes: not published. Earlier compressed sections cannot support exact timestamps or direct quotations.
- Source references: see record.json with provenance; published documentation is not experimental evidence.
- Operational metrics: null when absent; synthetic worked examples are not physical measurements.
- Checkpoint: research design saved; next action CDEL-T1; independent execution requires a capable authorized runner and test data.
