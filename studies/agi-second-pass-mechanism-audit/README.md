# Second-pass mechanism audit

Anonymized conceptual retrospective. No transcripts, personal details, private source identifiers or runtime measurements. Observations are generalized workflow patterns; causal mechanisms are hypotheses. Existing indexed mechanisms are reused rather than assigned duplicate IDs.

## C1: Marginal extraction
Observation: Repeated retrospective request after an indexed extraction.

Mechanism/principle: Repetition is not independent evidence; a second pass should search residual gaps.

Procedure: Compare prior coverage, mark overlap, seek omitted transitions and counterexamples, register only semantic deltas, stop when marginal yield falls.

Applications: Audits, literature reviews, learning.

Limitations/counterexample: A new source or changed objective can justify reprocessing; novelty alone is not utility.

Proposed test: Compare repeated full extraction with coverage-guided extraction on seeded omissions; measure recall, duplicates and cost.

Existing methods: ALG-0034, ALG-0007

## C2: Decision sufficiency
Observation: A multi-metric choice interface separates human preference from execution.

Mechanism/principle: A decision can be represented by a sufficient summary only if relevant consequences and uncertainty remain visible.

Procedure: Define decision and constraints, generate alternatives including no action, show predicted tradeoffs and uncertainty, ask for preference only if material, verify actual outcomes.

Applications: Procurement, planning, education.

Limitations/counterexample: Rare catastrophic risk or unknown preference cannot be compressed into a progress bar.

Proposed test: Compare full reports and summaries on decision regret, comprehension and time.

Existing methods: MCIM, ALG-0077

## C3: Demonstration ambiguity targeting
Observation: A partial example can seed an automated skill.

Mechanism/principle: Examples constrain multiple possible policies; discriminating examples reduce ambiguity more than redundant examples.

Procedure: Infer competing policies, identify inputs where they disagree, request the smallest safe discriminating example, test unseen cases, register skill only after validation.

Applications: Training, delegation, software requirements.

Limitations/counterexample: No safe experiment or unavailable expert; preserve uncertainty rather than guessing.

Proposed test: Compare random versus disagreement-selected demonstrations at equal human effort.

Existing methods: SDA, ALG-0024

## C4: Downstream bottleneck migration
Observation: A hypothetical perfect technology motivates a search for its next consumer.

Mechanism/principle: Solving one constraint changes which complementary capability limits useful outcomes.

Procedure: Define delivered outcome, map consumers and decisions, assume constraint removed, identify remaining bottlenecks, test demand and feasible alternatives, repeat within budget.

Applications: Product design, logistics, research.

Limitations/counterexample: No downstream demand or binding external constraint; perfect technology assumption may be unrealistic.

Proposed test: Compare ordinary brainstorming with consumer-chain analysis using independently confirmed needs.

Existing methods: RCF, BDO

## C5: Publication boundary transformation
Observation: A research extraction can be useful without publishing its originating interaction.

Mechanism/principle: A reusable mechanism and its identifying evidence have different disclosure requirements.

Procedure: Separate mechanism from source, remove identifiers and rare identifying combinations, use synthetic examples, assess residual disclosure risk, withhold unsafe cases, read back published payload.

Applications: Research sharing, incident postmortems, knowledge bases.

Limitations/counterexample: Some mechanisms cannot be explained safely without confidential details; keep private.

Proposed test: Use synthetic sensitive fixtures and independent disclosure review; measure retained utility and leakage.

Existing methods: ALG-0070, EEA

## C6: Evidence-type firewall
Observation: Repository readback verifies publication, not experimental performance.

Mechanism/principle: Evidence supports specific predicates; transferring confidence across predicates creates false claims.

Procedure: Define claim type, attach matching evidence, separate design/publication/runtime/causal/novelty status, reject unsupported promotions, schedule independent tests.

Applications: Engineering, science, education.

Limitations/counterexample: A single artifact may support several claims but each requires explicit reasoning.

Proposed test: Inject successful commits with failing tests and plausible designs with no measurements; measure false promotion rate.

Existing methods: ALG-0008, ALG-0070

## Compositions
C1+C6: evidence-aware residual extraction; C2+C3: minimal discriminating human interface; C4+C2: consumer-driven opportunity selection; C5+C6: privacy-preserving evidence publication. None independently validated. Prior audit covers functional placement, pipelines, plateau recovery, contradiction handling, invariant repair, analogy, readback and cross-level optimization. Do not count repetitions as independent observations.
