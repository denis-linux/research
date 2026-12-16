# Roadmap — 17.12.2026

## Actual
[Дневник](journey.md), структурированный journey в [record.json](record.json).

## Optimized (кандидат)
1. Зафиксировать обязательные файлы, вопросы, права и критерии.
2. Найти каноническое исследование и источники по ревизии; извлекать только смысловую дельту.
3. Разделить наблюдения, гипотезы, результаты публикации и независимые измерения.
4. Переиспользовать ALG-0070, ALG-0077, SEE, RCCR и ALG-0048; [скрытые механизмы](hidden-mechanisms.md) применять как проверяемые композиции.
5. Сформировать комплект и сверить индекс, очередь, checkpoint до отчёта.
6. Применить валидатор, исправить только собственные недостающие данные, прочитать обратно; при конфликте перечитать SHA и согласовать дельту.

## Future
- **UR-T1** (1): Audit every bibliography entry in S1 against DOI/PMID and original title, abstract/full text, retraction status and evidence class; record exact spans and invalid links. Dependencies: none. Acceptance: Every included claim has matching primary evidence or explicit unresolved status; no fabricated citation.
- **UR-T2** (2): Compare RCCR and ordinary gap search on a frozen set of 30 public papers; independently label documented constraints, later solutions and feasibility. Dependencies: UR-T1. Acceptance: Report precision, coverage, cost and uncertainty; no novelty claim without current prior art and experimental result.
- **UR-T3** (3): Run a small reproducible LBD benchmark using a pinned public implementation and time-split corpus; compare lexical baseline and graph method. Dependencies: UR-T1. Acceptance: Record source license, environment, held-out metrics, failed runs, cost and reproducibility.
- **UR-T4** (4): Test research publication gate on synthetic stale-date, incomplete citation, wrong-content, concurrent-write and no-change fixtures; compare existence-only baseline. Dependencies: none. Acceptance: Detect seeded defects without publishing private text or duplicate writes; report false positives and manual interactions.
- **UR-T5** (5): Prototype evidence-based decision support using synthetic ordinary decisions, fixed user-defined goals and prospective probabilistic forecasts; compare Brier score against base-rate model. Dependencies: UR-T1. Acceptance: No hidden-message inference; compare calibrated predictions, safety and human effort on untouched cases.

Следующий научный шаг: UR-T1. UR-T4 — локальная проверка манифеста и синтетических дефектов; реальная гонка GitHub и независимое сравнение остаются открыты. Бюджет: одна ограниченная сессия на задачу. Не менять рабочий протокол без независимой оценки.
