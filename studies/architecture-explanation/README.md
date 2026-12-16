# Causal and novice-oriented architecture explanation from source material

**Status:** design_only_not_empirically_validated. **Scope:** current available chat; older parts reconstructed from compressed summaries, not original private transcripts. Independent empirical validation absent unless explicitly stated.

## Goal and verified scope
Design an explanation method that converts a technical source into typed block diagrams, an end-to-end execution trace and a novice glossary without inventing undocumented connections.

## Chronological episodes
1. **Explain a complete architecture.** User proposes reusable explanation from arbitrary technical artifact, why each block exists and how all connect → Requirement includes schemes, causality, term expansion and newbie comprehension. Evidence: S3; direct_dialogue.
2. **Produce method.** Create Universal Architecture Explanation with inventory, typed edges, trace, glossary and Mermaid → UAE v1 exists and includes synthetic CPU pathway. Evidence: S1; direct_file_readback.
3. **Ground and limit examples.** Distinguish CPU/ALU/FPU from Unix/OS and mark diagram logical simplification → No real CPU manual or AG diagram validated against; no novice study. Evidence: S1; direct_file_readback.

## Observations and findings
- An explanation needs two linked representations: global hierarchy and step-level causal trace.
- A labeled arrow without payload, condition and source invites hidden assumptions.
- A word like Unix must be classified as an OS rather than fabricated into an internal CPU hardware block.
- Replacing unexplained acronym with another unexplained acronym defeats novice explanation.

## Claims and negative results
- **observed:** UAE is a published explanatory methodology with documented input/output contract. Limits: Document publication, not evidence of educational effect. [S1]
- **refuted:** The illustrated CPU execution chain reproduces any specific real processor. Limits: Diagram explicitly educational and omits actual pipeline details. [S1]
- **hypothesis:** Typed causal traces and progressive disclosure improve novice transfer to unseen diagrams. Limits: No novices, real manual, or independent test. [S1, S3]
No absent experiment is treated as an observed negative result.

## Errors, cause hypotheses and prevention
1. **Potential confusion of software and hardware in novice questions.** Question conflated Unix and FPU in one CPU explanatory context Cause (moderate): Category boundary ambiguity, not user error. Correction: Define every term and its layer; include OS/hardware boundary. Verification: documented, not tested with novice. Prevent/test: Layer-classifier and cross-layer edge annotation (AE-T1).
2. **Simplified flowchart could be mistaken for physical hardware.** Method explicitly marks sketch as logical not chip-specific Cause (design risk): Visualization can hide parallelism and topology. Correction: Separate physical topology versus execution flow and provenance. Verification: specification only. Prevent/test: Compare node and edge inventory against original drawing (AE-T1).

## Hidden algorithms, transfer and counterexamples
- **UAE+ALG-0075:** Inventory all source figures and blocks → construct typed relation graph with confidence and locators → trace one observable input through states to result and failure path → explain why each block and arrow exists in progressively simple language → validate comprehension on held-out question and expert source audit. Preconditions: primary diagram/source accessible. Outputs: novice guide; graph; glossary; coverage report. Failure cases: invented arrows, unexplained acronyms, confused topology, not enough source.
- Transfer candidate: OS kernel module explanations: file or interrupt path annotated by stages. **Untested.**
- Transfer candidate: Neural architecture: distinguish weight operations from routing and training. **Untested.**
- Transfer candidate: Enterprise workflows: separate decision, data movement and authorization edges. **Untested.**

## Next questions and actions
- Can UAE explain a pinned CPU ISA or microarchitecture manual without undocumented connections?
- Can an unfamiliar beginner predict which block receives a given input?
- Does a typed-edge graph find errors that a narrative-only description misses?
- **AE-T1:** Select one permissively available official CPU manual with diagrams; inventory pages and draw typed-edge graph with source anchors. Acceptance: Expert correctness, all chosen diagram blocks accounted for, beginner quiz on unseen input paths.
- **AE-T2:** Compare narrative summary versus UAE on same source with fresh novices or independent evaluators. Acceptance: Report understanding, omissions, hallucinated edges, generation cost and evaluation limitations.

## Evidence boundaries
- S1: [public artifact](https://github.com/denis-linux/methodology/blob/main/universal-architecture-explanation.md) — full file read in current audit; proposal with CPU illustration; public.
- S2: [public artifact](https://github.com/denis-linux/methodology/commit/32bd3f8d6f9c9518b2eb2f23d07a726cb566dca3) — previous RTI causal-step example, summary only; public link not reread.
- S3: Private source excluded — sanitized user request in current conversation; private source abstracted.

[Machine record](record.json) · [Journey and 3 roadmaps](journey.md). No private dialogue, raw local logs or confidential implementation details are published.
