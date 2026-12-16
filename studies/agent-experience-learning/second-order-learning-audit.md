# Second-order learning audit: evidence, validation debt and rule interference
Status: conceptual candidates, no empirical model benchmark. Source class: repeated review of a versioned procedural learning workflow. No transcript, personal details, source identifiers, or private measurements are included.

## Scope
Existing retrospective already describes contract deltas, evidence gates, chronological replay, regression tests, durable state, adapters, experience selection and meta-learning. Existing deep retrospective also covers audit boundaries and no-change outcomes. This pass considers the system after those methods are recorded. Observations below are abstract properties of the reviewed workflow; mechanisms are hypotheses, not causal findings.

## S1 — Evidence lineage independence
Observation: a single observation can be restated in a rule, summary, index and retrospective. Mechanism: duplicate representations can produce false apparent corroboration when retrieval counts documents rather than independent origins.
Principle: count independent evidence roots, not repetitions.
Procedure: assign provenance roots privately; classify derivation versus independent observation; collapse dependent claims for evidential scoring; retain divergent interpretations; seek an independent test; mark unknown lineage rather than assuming independence.
Applications: literature review, incident diagnosis, knowledge bases, decision-making.
Limit/counterexample: two independent measurements may agree and deserve separate weight; shared source does not imply identical interpretation. Confidential provenance must stay private.
Test: synthetic corpus containing one root repeated ten times and two independent contrary roots; compare naive frequency with lineage-aware aggregation and assess calibration. No test run.
Existing operators: ALG-0054, ALG-0027; refine evidence aggregation rather than add new ID.

## S2 — Validation debt scheduler
Observation: a repository may contain many candidate instructions and test plans without recorded independent outcomes. Mechanism: generating new hypotheses faster than testing increases the stock of unverified operational assumptions.
Principle: prioritize proving reusable capabilities over growing the instruction count.
Procedure: inventory candidate rules, validation status, affected tasks and dependencies; estimate severity, reuse, uncertainty and total test cost; reserve mandatory safety checks; choose the smallest discriminating test for high-impact rules; promote only after evidence, reject or retire failures; record remaining debt and stop expansion when budget is insufficient.
Applications: technical debt, education practice, scientific hypotheses, organizational procedures.
Limit/counterexample: exploratory research legitimately produces hypotheses faster than tests; rare catastrophic failures outrank frequent cosmetic errors; counts alone are not risk measures.
Test: equal-budget simulation of generate-first vs test-prioritized schedules with seeded rule defects, dependencies and held-out tasks; measure validated utility, unresolved high-risk rules and cost. No test run.
Existing operators: ALG-0017, ALG-0028; refinement of meta-improvement.

## S3 — Rule interaction regression
Observation: individually plausible instructions are accumulated and reused in new contexts. Mechanism: two valid rules can conflict or consume the same scarce budget when composed.
Principle: validate interactions, not only isolated rules.
Procedure: list triggers, outputs, precedence, shared resources and invariants; identify overlapping trigger sets; run baseline, A, B and A+B on matched tasks; locate antagonism or synergy; scope, order or route rules accordingly; freeze independent evaluator and retain fallback.
Applications: agent prompts, medication interaction as analogy only (clinical checks require qualified sources), software configuration, team workflows.
Limit/counterexample: exhaustive combinations are exponential; use risk-based pairwise tests and selected higher-order cases, not a proof of all combinations.
Test: synthetic cases where evidence-first and brevity each work alone but together omit necessary caveats; measure independent task fit and accuracy. No test run.
Existing operators: ALG-0002/0008/0017; refine meta-improvement.

## S4 — Privacy-preserving abstraction as a separate output contract
Observation: an experience extraction request may authorize only generalized public outputs. Mechanism: a useful private inference and a publishable public artifact are different objects; deletion of names alone does not remove linkage through rare details.
Principle: preserve function while minimizing disclosure.
Procedure: separate private evidence from public candidate; extract only input/output, mechanism, assumptions and synthetic examples; remove quotations, personal data, unique chronology and private locators; check combination with existing public releases; block publication if re-identification risk cannot reasonably be reduced; verify final payload before writing. Do not silently rewrite prior history or claim deletion.
Applications: incident sharing, internal research, training examples, educational case studies.
Limit/counterexample: some lessons require sensitive specifics for reproducibility; keep these private rather than publish unverifiable claims. No guarantee of anonymity.
Test: synthetic records with indirect identifiers and cross-document linkage; compare naive redaction against generalized mechanisms, measure residual disclosure and fidelity on independent tasks. No test run.
Existing operators: ALG-0070 already covers cumulative disclosure; apply without duplicate.

## S5 — Retrieval exposure versus actual rule use
Observation: successful publication and retrieval do not prove an instruction influenced the answer. Mechanism: instruction availability, selection, execution and causal benefit are distinct stages; the same answer may arise without memory.
Principle: measure behavioral reliance, not document exposure.
Procedure: log selected rule IDs and versions without private text; define observable behavior and independent tasks; compare no rule, relevant rule, irrelevant length-matched rule, and relevant rule with key clause removed; use fresh sessions and matched budget; estimate effect and regressions; distinguish compliance from performance.
Applications: training manuals, RAG, onboarding, decision aids.
Limit/counterexample: logs can be incomplete and self-reported compliance unreliable; correct outcomes may arise by chance or existing skill.
Test: randomized held-out tasks with counterbalanced rule variants, blind scoring; estimate differences in quality, token cost and error recurrence. No test run.
Existing operators: ALG-0054/0034; refine retrieval validation.

## S6 — Bounded second-order learning (composition)
Combine existing SDL, S1–S5: freeze source and contract; identify only semantic/evidential delta; deduplicate evidence roots; screen public abstraction; assess validation debt; test rule interactions and actual reliance; update canonical rule only for material improvement; publish allowed abstraction and read back; stop if no meaningful delta. Do not make repeated analysis its own evidence.
Applications: research laboratories, quality management, personal learning, reusable engineering procedures.
Limits: added audits cost resources, may slow exploration; use proportionate checks and preserve independent evaluation; no guaranteed intelligence gain.
Test: compare one-pass extraction, unbounded repeated extraction, and bounded second-order audit on synthetic and held-out tasks at equal total budgets. Measure verified useful rules, duplicates, contradictions, disclosure failures, recurrence and cost. No test run.

## Ten-question synthesis
Highest potential leverage: distinguish memory growth from validated capability growth. Hidden mechanism: repeated representations can create false confidence; independent provenance and interference tests counter this. Reconstructed procedures S1–S5 are transferable to science, education, work and personal decision-making. Life principles: do not confuse notes with skill, repetition with proof, or individually good habits with a good combination; verify the highest-consequence uncertainty before expanding plans. S6 improves the extractor itself with an evidence-aware stopping rule. Abstraction levels: artifact, claim, evidence lineage, rule, interaction, evaluator, learning controller. Unnoticed possibilities: validation bottleneck, memory-induced regressions, privacy linkage, retrieval without causal benefit. All are hypotheses or procedural safeguards, not empirical findings or scientific novelty claims.
