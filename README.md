# Research — Continuous Research & Experience Accumulation

Open research repository for reproducible experiments, scientific discovery, transferable knowledge and iterative algorithm improvement.

## Purpose / Цель

Preserve not merely conclusions but the experience that produced them, so another AI or researcher can reproduce, critique, generalize, combine and improve it. Treat every investigation, including unsuccessful ones, as potential training material for better procedures. This is external knowledge accumulation, not automatic model-weight training.

## Agent interaction protocol / Алгоритм взаимодействия

1. **Load:** read this README, relevant studies, index (if present), prior failures and linked algorithms. Search for existing results before doing new work.
2. **Capture:** inspect all available source material; reconstruct the goal, initial state, chronological actions, decisions, alternatives, outcomes and evidence. Mark inaccessible history and missing evidence explicitly.
3. **Analyze:** answer the questions below; distinguish observations, interpretations, hypotheses and validated results.
4. **Extract:** identify explicit and implicit algorithms, heuristics, reusable components, causal hypotheses, constraints and counterexamples.
5. **Generalize:** express transferable knowledge as inputs, preconditions, steps, outputs, failure modes and applicability limits. Search for analogous tasks and test transfer rather than assuming it.
6. **Improve:** propose alternatives, establish baseline and acceptance criteria, test candidates independently, record regressions and reject unverified improvements.
7. **Prevent:** convert recurring errors into actionable safeguards, tests, validation checks or tool automation. Verify the safeguard on the original failure and a different case.
8. **Persist:** create or extend the canonical study, deduplicate by topic/evidence, preserve provenance and previous results, link related algorithms and methodologies. Never publish private or confidential data, credentials, restricted datasets or unauthorized source material.
9. **Verify:** read back committed files, verify links and evidence; report commit and unresolved blockers. Do not claim execution or validation that did not occur.
10. **Continue:** record next questions, priority, dependencies and checkpoint. A later agent resumes from that checkpoint without repeating completed work.

## Mandatory retrospective questions / Вопросы извлечения опыта

| Area | Questions |
|---|---|
| Goal | What did we want? Why? What was the measurable success criterion? |
| Process | What exactly did we do, in what order, with which tools, inputs and versions? |
| Result | What was obtained? What evidence supports it? What remains unknown? |
| Breakthrough | What was unusually effective, surprising, elegant or high-leverage? Why? Can it be reproduced? |
| Heuristics | What shortcut, analogy, intuition, decomposition or rule of thumb helped? When does it fail? |
| Wrong turns | Where did we deviate from the goal? What early signal could have revealed this? |
| Errors | What failed, under which conditions, with what symptoms and consequences? |
| Root cause | What evidence distinguishes the root cause from plausible alternatives? |
| Correction | What fixed the problem? What did not? Was the fix tested? |
| Prevention | What invariant, preflight check, regression test, guardrail or automation would prevent recurrence? |
| Counterfactual | What could have been done differently? Which alternatives remain untested? |
| Improvement | What could be faster, simpler, cheaper, more accurate or more autonomous? How to measure it? |
| Hidden algorithms | What repeated decision sequence or implicit reasoning pattern can become a reusable procedure? |
| Transfer | Where else could this work? What must change? What counterexample limits it? |
| Approximation | Which variables, units, observations, ranges and uncertainty allow estimation or prediction? Is interpolation justified? Is extrapolation risky? |
| Knowledge gaps | What data, experiments or sources are missing? What would falsify the hypothesis? |
| Human effort | Which manual actions, repeated instructions and approvals were unnecessary? Which can safely be automated? |
| Next step | What is the smallest useful next experiment, its acceptance criterion and required resources? |

## Study record format / Формат исследования

Use Markdown for human-readable explanation and JSON for machine-readable records. Recommended paths: studies/<stable-id>/README.md and studies/<stable-id>/record.json. Keep large artifacts externally linked with hashes and licenses where applicable. These are conventions, not claims that directories already exist.

Required record fields (use null or empty arrays when unavailable; explain missing data):

- id, title, created_at, updated_at, status, tags, related_ids
- objective, success_criteria, initial_state, constraints
- sources (URL or artifact reference, version/date, provenance, access/license)
- actions (ordered steps, tool, parameters, inputs, outputs, evidence references)
- environment (hardware/software versions, seed and configuration where relevant)
- observations, results, metrics (units, baseline, sample size, uncertainty, raw data references)
- claims (statement, evidence references, status: observed / hypothesis / validated / refuted, limitations)
- breakthroughs, heuristics, extracted_algorithms (inputs, steps, outputs, preconditions, failure modes)
- failures (symptom, reproduction, expected/actual, cause, cause confidence, attempted fixes, verified fix, prevention, regression test)
- alternatives, decisions, tradeoffs, counterexamples
- transfer_candidates, approximation_candidates (variables, domain, assumptions, validation and uncertainty)
- improvement_candidates, human_interventions, automation_candidates
- open_questions, next_actions, checkpoint, verification_status

Never fabricate measurements or turn a qualitative impression into a numeric result. Preserve negative results and conflicting evidence. For predictions, use held-out validation where possible, report uncertainty and avoid unsupported extrapolation.

## Research Journey / Пошаговый дневник исследования

Preserve the chronological trajectory, not just the final outcome. Maintain studies/<stable-id>/journey.md and a machine-readable journey array in record.json. Reconstruct only the available history; mark gaps, uncertain ordering and retrospective interpretations. Never invent intermediate steps or publish confidential conversation content.

For each step record: sequence number, date/time if known, objective, starting state, question or hypothesis, action, tool and parameters, rationale, expected outcome, actual outcome, evidence references, errors, lessons, decision, next step and links to preceding/dependent steps. Mark abandoned branches, backtracking, breakthroughs and changes of direction. Separate what was known at the time from hindsight.

Maintain three roadmaps:
- Actual roadmap: the real chronological path, including unsuccessful attempts, dead ends and decision branches.
- Optimized roadmap: a proposed shorter or more reliable path derived from actual evidence; label untested shortcuts and validate before claiming improvement.
- Future roadmap: prioritized next tasks, dependencies, hypotheses, acceptance criteria and resumable checkpoint.

Compare actual and optimized paths using available evidence: steps, time, cost, human interventions, failures and outcome quality. Extract reusable decision patterns, early warning signals, shortcuts and prevention rules. Link extracted algorithms to the steps that motivated them. Use the actual journey as an immutable historical record; append corrections with provenance rather than silently rewriting history. Update the future roadmap after each iteration.

A study is not fully captured until its available journey and all three roadmaps are recorded, or their missing portions are explicitly explained.

## Continuous improvement / Непрерывное улучшение

Load experience → select a gap → propose a testable improvement → measure baseline → test candidate → compare → accept or reject → preserve evidence → update reusable procedures → checkpoint → repeat.

Each iteration must have a finite time/compute/cost budget and explicit acceptance criteria. Use independent evaluation and regression tests; preserve previous versions and allow rollback. If no useful improvement is found, record the negative result and change hypothesis or wait for new evidence. Do not manufacture work or promise monotonically increasing intelligence.

Improve the research protocol itself using the same loop. Evaluate it by reproducibility, task success, human interventions, latency, cost, error recurrence and transfer performance. Do not optimize a proxy metric at the expense of correctness or safety.

An external agent or scheduled runner is required for autonomous execution. This README alone does not run an infinite loop.

## Repository relationships

- [algorithm-factory](https://github.com/denis-linux/algorithm-factory): reusable algorithms; consult its creation/improvement rules and ALG-0077 before updating.
- [methodology](https://github.com/denis-linux/methodology): general research and reasoning principles.
- research: public evidence, experiments and sanitized transferable experience. Personal diaries and confidential work remain outside this public repository.

Recommended future files: index.json (searchable metadata), queue.json (prioritized research tasks), state.json (resumable checkpoints), schema/ (validation), experiments/ (reproduction scripts), benchmarks/ (evaluation), and .github/workflows/ (bounded automation). Do not assume these exist; inspect before use.

## Definition of done

A study is complete when another researcher can understand what was attempted, why, what worked or failed, how to reproduce it, what can be reused, what should be prevented and what to do next. Missing evidence is explicitly marked. Publication is checked for confidentiality, provenance and duplication; the committed result is read back.

## Quick instruction for any AI

Read this README. Retrieve relevant prior experience. Analyze the available research history using every applicable retrospective question. Save verified and unverified findings with distinct labels. Extract transferable algorithms and error-prevention rules, test proposed improvements where possible, update the canonical record without duplication, verify GitHub persistence and leave a resumable next step. Return a concise summary, links and blockers.

## Original README

# research
Open research repository for continuous knowledge accumulation, reproducible experiments, scientific discovery, algorithm development, and iterative intelligence improvement through accumulated experience.Open research repository for continuous knowledge accumulation, reproducible experiments, scientific discovery, algorithm development

## Evidence coverage safeguard (candidate)
For compressed or partial histories, maintain an explicit source manifest distinguishing original bytes, summaries and derived calculations. Never reconstruct missing raw data as observations. Reconcile each claim against its evidence class; checkpoint missing source retrieval separately. Test on a truncated corpus and a complete control corpus before claiming improvement. See [AGI scaling retrospective](studies/agi-autonomous-scaling/README.md).

## Сохранение промежуточных результатов

Для длинного прогона сохраняйте в устойчивом хранилище обезличенную строку с идентификатором вопроса, эталоном, рангом, единицей измерения и версией. Перед публикацией сверьте число уникальных строк с планом. При пропуске сохраните наблюдаемый префикс и границы результата. Код выхода подтверждает завершение процесса; точные метрики требуют самих строк. Повторный запуск получает новый идентификатор. Проверено на двух случаях: полный журнал маршрутизации позволяет пересчитать 25/26, а 11 доступных рангов поиска дают диапазон 10–11/12. Независимая проверка долговечности хранения ещё требуется. [Исследование](studies/local-tool-routing-and-passage-retrieval/README.md).


## Audit refinement — evidence stages and recoverability

Candidate protocol refinement (not empirically validated): maintain a source coverage ledger; explicitly distinguish reported result, write acknowledgement, target-branch content readback, independent execution and clean-state restoration. For public derived records do not copy private raw transcripts or private repository identifiers. Check manifest and recoverability rather than merely presence of a report. A repeated audit with unchanged semantic content should produce verified no-change, not duplicate studies. Evaluate against injected missing payload, inaccessible source and stale checkpoint cases. [Evidence and next experiments](https://github.com/denis-linux/research/blob/main/studies/instruction-first-neuroprocessors-and-recovery/record.json).

## Studies

- [Instruction-first neuroprocessors and recovery](studies/instruction-first-neuroprocessors-and-recovery/README.md) — procedural memory, dual-representation repair, backup limitations and verification; partial evidence.


## Evidence coverage gate / Дополнение протокола (2026-12-17)
Candidate refinement: track each source by revision and inspected ranges; distinguish a located file from a fully read file. On truncated retrieval, split requests or explicitly record missing ranges. Classify numerical evidence as reported claim, analytic calculation, simulation, or physical measurement; a negative experiment requires an actual run and criterion, not merely absent evidence. Preserve assumptions and counterexamples. Before reporting completion, compare read-back content with intended content and reconcile the requested deliverable ledger. Evaluate the gate on oversized-source and mixed-evidence fixtures against the previous protocol; independent evaluation pending. Motivation: [CPU-native intelligence study](studies/cpu-native-intelligence/README.md).

## Study index and continuation
- [Persistent AI employee experience and learner-selected representations](studies/agent-experience-learning/README.md) — qualitative audit; controlled learning benchmark pending. [Record](studies/agent-experience-learning/record.json), [sanitized inputs](studies/agent-experience-learning/source-trace.md).
- [Study index](index.json), [research queue](queue.json), [checkpoint](state.json).

## Candidate protocol refinement — evidence and publication gate (2026-12-17)
Use a revision-scoped source manifest with inspected, missing, excluded and derived items. Preserve technical paraphrases when raw dialogue is private; never represent them as verbatim originals. Record direct observations separately from causal hypotheses and unexecuted tests. For every requested destination, reconcile expected payload, index and source links with actual readback; retain commit/blob IDs and distinguish verified, verified-no-change, partial and blocked. A correct path alone is insufficient. Repeated verification must not create new writes absent semantic change. Use ALG-0070 and ALG-0077, not a parallel procedure. Test this candidate against a simple existence-check baseline using missing-file, wrong-content, missing-index and unchanged fixtures; compare detection, human interventions and duplicate writes. Independent efficacy testing pending; do not claim measured improvement.

## Studies
- [Functional neuroprocessor and context switching](studies/agi-functional-context-switching/README.md) — qualitative dialogue audit, evidence, negative results, transferable algorithms and next experiments. [Machine-readable record](studies/agi-functional-context-switching/record.json). Runtime unvalidated.

## Candidate protocol refinement — evidence and completion ledger
Before synthesis assign chronological episode IDs, record actual coverage and missing source spans; distinguish raw evidence, reconstruction, reported execution, confirmed commit, readback and independent empirical validation. Keep negative feedback and alternative causal explanations. Reuse canonical algorithm IDs, checkpoint bounded publication batches and record pending destinations. On interruption reconcile readback and resume only missing operations. Evaluate on synthetic traces, stale SHA and interrupted batches; no measured improvement yet. Use ALG-0070 and ALG-0077 rather than a parallel orchestration algorithm.

## Evidence integrity checkpoint (2026-12-17)
Before claiming source verification, reopen primary artifacts when available and record coverage and fingerprints. Reconcile raw precision with summaries; label workload equivalence and comparison denominators. Publish allowlisted evidence and link prior canonical reports rather than duplicate them. Verify persistence, actual execution, correctness and rendering as separate states. Test safeguards on the original failure and independent fixtures; do not promote untested safeguards. Example: [ASM runtime retrospective](studies/agi-asm-runtime/README.md).

## Multi-study continuation safeguard (candidate)
Reconcile index against actual study directories; preserve pending tasks and checkpoints by stable study ID instead of replacing the global queue with the latest study. Test missing and duplicate entries and stale state; do not mark unrelated studies complete. [Cross-domain retrospective](studies/cross-domain-discovery-and-evidence/README.md).


## AGI methodology evolution audit
[Study](studies/agi-methodology-evolution-2026-12-17/README.md) — 14 episodes, 10 error cases, 10 transfer hypotheses, reconstructed test fixture and resume tasks. For conversation audits distinguish source summaries, original messages, tool receipts, runtime logs and inferences; publication is not empirical validation. Record inaccessible spans; reconcile concurrent changes. Independent process evaluation pending.

## Shared research state reconciliation (candidate)
Compare actual study directory inventory with index; classify unindexed records without deleting them. Keep per-study continuation when shared queue/state belongs to another study. Re-read current SHA before mutation, merge unrelated entries, retry conflicts within budget. Test stale SHA, occupied ID, orphan study and unchanged replay. [Motivation and test plan](studies/algorithm-library-evolution/record.json). No measured efficacy yet.


## Current-chat extraction: methodology evolution, UAE and CDEL (2026-12-17)
- [78 provisional recommendation refinements](studies/methodology-recommendation-refinement/README.md) — publication versus scientific validation; [record](studies/methodology-recommendation-refinement/record.json) and [journey](studies/methodology-recommendation-refinement/journey.md).
- [Universal Architecture Explanation (UAE)](studies/architecture-explanation/README.md) — typed causal diagrams, novice glossary; real-document pilot pending.
- [Constraint-Driven Experience Learning (CDEL)](studies/constraint-driven-experience-learning/README.md) — controlled restrictions, external memory vs weight updates, transfer tests pending.
- [Complete study index](index.json), [research task queue](queue.json), [resumable checkpoints](state.json).

Observed process defect: the research directory contained 11 studies, while the initial index in this audit listed only 2 (then 5 after other updates). Reconciled index now contains the 14 extant study directories. GitHub source presence, exact-content readback, algorithm execution and independent scientific validation are separate states. This is a source-coverage audit, not a model benchmark. Source dialogue was not republished.


## Four-artifact research handoff

- [conclusions.md](studies/agi-methodology-evolution-2026-12-17/conclusions.md)
- [journey.md](studies/agi-methodology-evolution-2026-12-17/journey.md)
- [roadmap.md](studies/agi-methodology-evolution-2026-12-17/roadmap.md)
- [record.json](studies/agi-methodology-evolution-2026-12-17/record.json)

Actual journey is separate from proposed optimization. Evidence and empirical limitations are retained; resume from AME-T1. No new canonical algorithm claimed.

- [Executed synthetic study-index reconciliation fixture](experiments/study-index-reconciliation/README.md) — 5/5 seeded faults detected in deterministic runtime, existence-only baseline 1/5; no independent end-to-end reliability proof.

- [AGI distributed pipeline and plasticity retrospective](studies/agi-distributed-pipeline-plasticity/README.md) — eight reconstructed mechanisms, counterexamples and deferred tests; [record](studies/agi-distributed-pipeline-plasticity/record.json), [journey](studies/agi-distributed-pipeline-plasticity/journey.md).

- [Activity state transitions and passive outcomes](studies/activity-state-transition/README.md) — 12 candidate mechanisms, POM and ALG-0046 refinement; empirical validation pending. [Record](studies/activity-state-transition/record.json), [roadmap](studies/activity-state-transition/roadmap.md).

## Distributed context and minimal state change retrospective
[Study](studies/distributed-context-and-minimal-state-change/README.md) · [Record](studies/distributed-context-and-minimal-state-change/record.json) · [Journey](studies/distributed-context-and-minimal-state-change/journey.md). Eleven grounded candidate mechanisms; qualitative evidence, no runtime benchmark.

- [Declarative goals and adaptive opportunity](studies/declarative-goals-and-adaptive-opportunity/README.md) — ten sanitized candidate mechanisms, counterexamples and prospective tests; no independent empirical validation. [Record](studies/declarative-goals-and-adaptive-opportunity/record.json).

- [Adaptive model role discovery](studies/adaptive-model-role-discovery/README.md) — ten transferable mechanisms, activation/lifecycle tests, negative-result repurposing; qualitative, independent validation pending.


## От опыта к функциональной способности
[Обезличенное исследование: 15 кандидатов](studies/chat-experience-to-capability-2026-12-17/README.md) — два контура улучшения, приобретение компетенций, метаобучение из поправок, возобновление и конфиденциальность. Качественная реконструкция, эксперименты не проведены.
