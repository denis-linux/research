# Persistent AI employee experience — research retrospective

Status: qualitative evidence and design; no model benchmark. See [machine-readable record](record.json), [sanitized source trace](source-trace.md), and [continuation](../../queue.json).

## Findings and scope
- User reports progressively better task alignment during long dialogues with corrections; no controlled measurement supplied.
- Initial answer identified ICL, textual reinforcement, memory and out-of-core processing; proposed EDAE and comparison with baseline, but did not show a GitHub write.
- User then requested publication verification and learner-selected training representation; repository audit found distributed context and workflow learning but no separate EDAE record.
- Two files and two README updates were committed; subsequent readback checked both file contents and README links.
- User requested a further independent readback; both file blobs and links were checked again.
- Current audit inspected research README and tree (only README), algorithm index (78 IDs, 0000–0077), relevant rules and canonical SDLF/OEL; no prior research study at that time. Other conversations and memory summaries excluded.

## All retrospective dimensions
Goal: growing role-specific experience and autonomous learning-format choice within finite context. Process and result: chronology above; four prior commits, two explicit follow-up requests mentioning persistence (one combined with a new task); no controlled quality data. Breakthrough hypothesis: the learner should optimize the representation of experience, not merely request more tokens. Distinguish storage, retrieval, representation, skill evaluation and weight training. Heuristic: virtual memory analogy, preserve raw source privately, use smallest missing datum. Wrong turn: initial conceptual answer lacked publication evidence; original publication intent was not explicit, so cause remains uncertain. Recheck followed verified commits; no evidence of upload failure. Correction: create both canonical docs, index and read back. Prevention: manifest plus exact payload and index receipt; do not mutate unchanged state. Counterfactual: automatic publication when authorized, fixed-format baseline, direct retrieval instead of user relay. No negative model result exists; tests were not run.

## Transfer and experiment
- software maintenance: replace dialogue with incident traces; held-out incidents
- research literature: source spans, competing interpretations, citation fidelity
- document workflows: before/after artifacts and invariant tests
- agent deployment: desired state and readback receipts

Potential chunk count under fixed tokenization: max(1, 1+ceil((N-C)/(C-O))) for N>0 and 0<=O<C. This estimates chunk count only, not latency or learning. Test on independent tasks, fixed model, fresh sessions, matched total budget including conversion, negative examples and rare exceptions. Compare no-memory, raw retrieval, fixed cards, learner-chosen format; separate Letta/RLM ablations. Preserve rejected candidates. No scientific novelty or measured performance asserted.

## Prior work and evidence
- [S2](https://github.com/denis-linux/AGI/commit/53f76bcc4666e68d3f1048ff189466bef439f7b3): EDAE creation; readback blob 32d2031a9168692a7439c2183db0d640761c24c8
- [S3](https://github.com/denis-linux/methodology/commit/2801aa1cdec78f0d0a53617f921405fdd6a8d03c): SDLF creation; readback blob 23435700ba74548e08796ffc43426d060609bd91
- [S4](https://github.com/denis-linux/AGI/commit/aa11240e25219b82be3edb80fa02a4a7de9ae0ad): README update; previous readback confirmed link
- [S5](https://github.com/denis-linux/methodology/commit/4248a5e2f4f02a4ebc1cff3324289ece8662add8): README update; current readback confirmed link
- [S6](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0077.json): existing autonomy protocol

Canonical donors: [SDLF](https://github.com/denis-linux/methodology/blob/main/self-directed-learning-format.md), [OEL](https://github.com/denis-linux/methodology/blob/main/out-of-core-experience-learning.md), [EDAE](https://github.com/denis-linux/AGI/blob/main/EXPERIENCE-DRIVEN-AI-EMPLOYEE.md), [algorithm index](https://github.com/denis-linux/algorithm-factory/blob/main/index.json). EDAE links to MemGPT/Letta, RLM, Reflexion, ExpeL, StreamingLLM, Infini-attention, Mem0/RAG and EM-LLM; source-level claims require separate revalidation. No raw private transcript published. No other chats or personal memory used.

## Next
- T1 — Build synthetic versioned correction corpus with two conflicting versions, a rare exception and held-out tasks; freeze gold labels and test split. Acceptance: No leakage; manifest with source offsets and deterministic tests.
- T2 — Run same fixed model and 8192-token budget on no-memory, raw retrieved dialogue, fixed procedural representation and learner-proposed representation; paired seeds, fresh sessions; separately compare Letta/RLM if compatible. Acceptance: Report accuracy, exception recall, repeated errors, total tokens including conversion, latency, RAM, human actions and uncertainty; retain baseline if no gain.
- T3 — Validate source links and original publications for MemGPT, RLM, Reflexion, ExpeL, StreamingLLM, Infini-attention, Mem0 and EM-LLM; record revisions, limits and compatibility. Acceptance: Primary source evidence per claim; mark unresolved links.
- T4 — Replay publication audit on synthetic missing-file, wrong-content, missing-index and unchanged-state fixtures, compare receipt gate vs simple existence check. Acceptance: Detect all seeded errors, no duplicate write on unchanged replay; report human actions and false positives.


## Sequential dialogue feedback retrospective (2026-12-17)
[Ten grounded candidate mechanisms and test plan](dialogue-feedback-retrospective.md): contract delta, independent evidence gates, prefix replay, regression tests, durable state, adapters, experience yield and meta-learning. Qualitative observations only; no independent benchmark. ALG-0034, ALG-0054 and SDL refined without new duplicate IDs.

## Deep retrospective
[Eight hidden mechanisms](hidden-mechanisms.md) — observations, mechanisms, procedures, limits and tests; [research journey](journey.md) — actual, optimized and future paths. Canonical refinements: ALG-0024, ALG-0075 and SDLF v0.3. All efficacy tests pending.

## Joint-property counterexamples
[Additional mechanisms H9–H12](hidden-mechanisms.md#additional-pass--joint-properties-contract-changes-and-synthetic-counterexamples) and [synthetic fixture results](composition-fixtures.json), [reproduction source](composition-fixtures.js). Four logical fixture checks passed; no real-model or production validation. Canonical refinements: ALG-0024, ALG-0070, ALG-0075, SDLF v0.4 and EEA. Follow-ups AEL-T7 and AEL-T8 in record.json and queue.json.

## Second-order audit
[Six anonymized candidate mechanisms](second-order-learning-audit.md): evidence lineage, validation debt, rule interference, public abstraction and behavioral reliance. Existing ALG-0017, ALG-0054 and SDL refined; tests pending.


## Experience-driven Intelligence Runtime (EIR/0.1, 2026-12-20)
[Architecture and benchmark protocol](experience-runtime/README.md) · [Local runnable pilot](experience-runtime/run.py). Three-arm, 30 synthetic cases (90 planned requests): no memory, retrieved narrative, retrieved conditional rule. Fixed model, no real tools or private data. Decision selection only; independent real-model validation pending. Resume from this pilot before adding extractor, versioned registry or autonomous execution.
