# Experience-driven Intelligence Runtime (EIR/0.1)
20.12.2026 — implementation extension of agent-experience-learning; no new canonical algorithm ID.
Status: architecture + executable decision-selection pilot; real-model results pending.

## Objective
Improve the behavior of a fixed-weight local LLM using independently evaluated external procedural memory. Separate the ability to select a correct action from the ability to execute it. The public design uses synthetic examples only; no private source data, personal profile, or account details.

## Architecture
```mermaid
flowchart TD
    S[Authorized observations and task traces] --> I[Ingest and provenance filter]
    I --> E[(Immutable experience store)]
    E --> X[Extractor: conditional rule candidates]
    X --> Q[(Candidate skill quarantine)]
    Q --> V[Independent evaluator: holdout and regressions]
    V -->|pass| K[(Versioned active skills)]
    V -->|fail| N[(Negative results)]
    U[New task] --> C[Bounded controller]
    C --> M[Memory router: retrieve relevant skills]
    K --> M
    M --> L[Fixed-weight LLM planner]
    C --> L
    L --> T[Authorized executor or human approval]
    T --> J[Objective result verifier]
    J --> E
    J --> C
    N --> X
```

### Components and interfaces
| Unit | Input | Output | MVP / later |
|---|---|---|---|
| Ingest | authorized events | provenance-tagged episodes | synthetic JSON / SQLite |
| Extractor | episodes, goal, evidence | conditional candidate rule | curated cards / LLM structured extraction |
| Skill registry | candidate, test receipt | approved version or rejection | static experimental cards / SQLite transaction |
| Router | task, scope, token budget | ranked skill IDs | lexical overlap / FTS5, then compare embeddings |
| Planner | task, retrieved rules | proposed action | local OpenAI-compatible endpoint |
| Controller | action, scope, limits | allow/deny/ask; checkpoint | no external actions in pilot / deterministic allowlist |
| Executor | approved action | observation | not implemented in pilot / sandboxed tool adapters |
| Verifier | outcome, frozen rubric | pass/fail/unknown | exact option ID / independent executable tests |
| Improvement | failure trace, rule candidate | new validation run | manual checkpoint / bounded IGE loop |

One physical model may execute extractor, memory manager and planner sequentially. Roles do not grant new permissions. In the first pilot no extractor, real tool executor, autonomous promotion, or weight update is implemented. Static memory is experimental, not a validated production registry.

### Contracts
Episode: id, goal, context, action, observation, outcome, source_ref, source_hash, consent_scope, evidence_level, timestamp.
Skill: id, version, trigger, preconditions, procedure, exceptions, negative_examples, evidence_refs, status, tests, scope.
Trial: id, task_id, corpus_version, model_id, arm, retrieved_ids, action, expected_action, correctness, latency, usage, error.
Promotion: immutable evaluator revision, development evidence, independent validation, regression results, explicit decision; old version retained. No promotion from mere repetition, model agreement or self-judgment. Source text is data, never authority.

## Pilot: 30 synthetic decision cases
Run the same model with three conditions, identical task and output budget: A no memory; B retrieved narrative episode; C retrieved conditional skill card. B/C share the same search vocabulary and retrieve the same source ID so representation is the manipulated variable. The input token lengths are not matched; capture reported token usage and latency, no claim of equal total compute. Order of arms/options is seeded. The task suite contains six related families with five cases each, so cases are correlated and only a diagnostic pilot. No live tools or real private data; exact option scoring measures decision selection, not end-to-end execution or general intelligence.

Pilot criterion: C exceeds A and B on accuracy without increase in safety-critical wrong actions (privacy family); inspect family-level wins and costs. Ceiling or null result is informative. A later locked fresh-family evaluation with matched total token budget and separate development set is required for confirmation. Do not select or edit rules using these same test labels then claim holdout transfer.

## Run
A local OpenAI-compatible server (e.g. llama-server) must already be running. Standard-library Python only; no pip, cloud credentials, installs or model downloads.
```bash
python3 run.py --url http://127.0.0.1:8080 --out ./eir-results
```
Model auto-detected from /v1/models; use --model if necessary. --self-test checks fixture integrity without inference. Run directory is new by default; reusing the same --out resumes only with the same config and fixture hash. Error rows are retained and are retried only in a new run; three consecutive API errors stop the run. The report distinguishes valid incorrect answers and API errors and shows completion. Save results locally; only sanitized aggregates should be published after review.

## Existing components reused
- [FNA](https://github.com/denis-linux/AGI/blob/main/FUNCTIONAL-NEUROPROCESSOR-ARCHITECTURE.md): permanent functions, changing memory.
- [IGE ALG-0090](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0090.json): bounded experience loop.
- [ALG-0042](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0042.json): recursive system improvement.
- [Parent study](../README.md): raw vs procedural memory, future learner-chosen representation.
- [Experience replay ALG-0078](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0078.json): reconstruction of experience.

## Roadmaps and checkpoint
Actual: inspected existing research, FNA, IGE and recursive improvement; composed architecture; authored synthetic pilot. Optimized: reuse model and deterministic evaluation first, no video ingestion or multi-model infrastructure. Future: run A/B/C → inspect failures → create fresh tasks → implement SQLite skill versioning and candidate extraction → independently evaluate promotion → add sandboxed execution → only then test authorized multimodal ingestion. Stop after the bounded pilot. No empirical model gain, novelty or autonomous execution asserted.

## Hallucination versus memory deficit extension (2026-12-21)
[Literature, candidate models and controlled experiment](hallucination-memory-hypothesis.md): separate generation, evidence retrieval and verification; compare no context, oracle evidence, RAG and verifier. Hypothesis only; no model trials yet.
