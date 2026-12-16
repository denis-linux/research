# Углублённое извлечение механизмов: контекст, обучение, аудит

2026-12-17. Отдельный проход по текущему доступному диалогу, не по другим чатам. Все механизмы — реконструкции или кандидаты; наблюдения о коммитах подтверждены readback, эффективность обучения не измерена. Предыдущий dialogue-feedback-retrospective.md относится к другой последовательности событий и не используется как первичный источник этой траектории; сохранён без изменения.

## Причинная последовательность
A: качественное наблюдение о корректировках в длинной переписке → B: проект внешней памяти → C: смена вопроса на форму обучения и явное требование Git → D: два документа и два индекса, подтверждённые четыре записи → E: повторное read-only подтверждение → F: исследовательская ретроспектива с 11 заявленными обновлениями/созданиями и readback → G: текущий запрос глубокого анализа. Причинность из одной последовательности не следует. Внешняя причина изменения ответа может быть новым требованием, а не ошибкой первого ответа. Сравнение альтернатив ниже перспективное, не проведённое.

## H1 — Инверсия учебного интерфейса
- **Наблюдение:** После предложения памяти пользователь сменил вопрос с объёма контекста на то, как сама модель хочет получать данные.
- **Механизм:** Получатель может предложить не только нужный факт, но и преобразование источника, уменьшающее сложность следующего действия. Предпочтение не доказывает полезность.
- **Принцип:** Оптимизировать интерфейс между источником и потребителем, а не только источник или потребителя.
- **Алгоритм:** Зафиксировать задачу и исходник; получить от исполнителя форматы и причины; сравнить с независимым фиксированным форматом и raw; измерить итоговую стоимость и ошибки; оставить победителя либо baseline.
- **Применение:** Обучение сотрудника на инцидентах; подготовка материалов студенту; интерфейс между сервисами.
- **Ограничения и контрпримеры:** Самооценка может предпочесть удобный, но неверный формат; редкое исключение теряется.
- **Проверка:** Рандомизированный matched-budget тест raw/fixed/learner, проверка исключений и переноса.
- **Дедупликация:** ALG-0025, SDLF v0.2; уже сохранено, не дублировать.

## H2 — Запрос как различающий эксперимент
- **Наблюдение:** SDLF просит модель сформулировать недостающие данные; пример запрашивает сразу несколько полей, но не показывает, какое из них меняет решение.
- **Механизм:** Пробел полезно описывать через конкурирующие действия: ценность ответа определяется тем, различает ли он их. Это гипотеза о снижении лишних запросов.
- **Принцип:** Спрашивать не всё неизвестное, а наблюдение, способное изменить решение.
- **Алгоритм:** Выделить альтернативы и неопределённые условия; для каждого возможного наблюдения предсказать ветвь при разных ответах; проверить доступные источники; выбрать минимальное безопасное наблюдение по ожидаемому снижению риска на единицу полной стоимости; если ни одно не меняет решение, действовать в пределах контракта; измерить эффект.
- **Применение:** Диагностика Linux: отличие CPU bottleneck от IO; выбор учебного задания по двум конкурирующим ошибкам; бытовой ремонт.
- **Ограничения и контрпримеры:** Высокий риск требует обязательной проверки независимо от ожидаемой ценности; вероятности неизвестны, использовать интервалы или порядковую оценку; ложная дихотомия.
- **Проверка:** Синтетические задачи с известным различающим фактом и отвлекающими полями; сравнить количество запросов, качество решения и пропуски обязательных проверок.
- **Дедупликация:** ALG-0024 + ALG-0009 + ALG-0033; кандидат расширения существующего ALG-0024 и SDLF.

## H3 — Разделение плоскостей обратной связи
- **Наблюдение:** Первые реплики меняли исследовательский вопрос, следующие проверяли внешнее состояние Git, последняя меняла метод извлечения опыта.
- **Механизм:** Одинаковая форма сообщения может корректировать разные объекты: ответ, способ представления, состояние среды, критерий проверки, сам процесс. Повтор текста не обязательно ошибка.
- **Принцип:** Сначала типизировать объект коррекции, потом выбирать оператор.
- **Алгоритм:** Сопоставить новое требование с прежним контрактом; определить изменившийся объект и инварианты; выбрать локальный оператор (retrieval, synthesis, tool action, readback, meta-audit); проверить отдельно изменённое и неизменённое; при неоднозначности сохранить альтернативы.
- **Применение:** Код-ревью: ошибка реализации против ошибки требований; бытовое поручение: сделано ли действие против нравится ли результат.
- **Ограничения и контрпримеры:** Новая просьба может менять сразу несколько слоёв; нельзя автоматически трактовать уточнение как прежнюю ошибку.
- **Проверка:** Разметить синтетические диалоги с одинаковой фразой и разными объектами; оценить правильность маршрутизации и регрессии.
- **Дедупликация:** ALG-0034/0075; расширение не нужно, уже описан contract delta.

## H4 — Проверка как независимый запрос к состоянию
- **Наблюдение:** После подтверждения коммитов пользователь попросил проверить ещё раз; чтение вернуло те же blob SHA и ссылки без повторной записи.
- **Механизм:** Завершение действия и знание о завершении — разные состояния; read-only проверка обновляет уверенность без изменения результата.
- **Принцип:** В сомнении проверяй постусловие, а не повторяй действие.
- **Алгоритм:** Определить наблюдаемый результат; прочитать авторитетное состояние; сопоставить содержимое и ссылки; при совпадении вернуть no-change; при расхождении локализовать причину и исправить только её.
- **Применение:** Отправка заявки, оплата счёта, бэкап, доставка.
- **Ограничения и контрпримеры:** Не повторять платежи; чтение файла не доказывает корректность программы или восстановимость; состояние может поменяться после проверки.
- **Проверка:** Инъекции потерянного ответа, неверного payload, отсутствующего индекса, успешного unchanged.
- **Дедупликация:** ALG-0070/0077; уже реализовано в спецификациях.

## H5 — Рекурсивное извлечение из самого извлечения
- **Наблюдение:** После первой ретроспективы последовал запрос глубже изучить механизмы; сам аудит добавил новые события и артефакты.
- **Механизм:** Аудитор меняет анализируемую систему: появляется новая версия следа. Повторение без фиксации границы может самогенерировать отчёты, ошибочно считать их новым опытом.
- **Принцип:** Фиксировать версию источника до анализа; различать событие, его интерпретацию и последующее действие.
- **Алгоритм:** Зафиксировать границу наблюдений; сопоставить утверждения с исходными событиями; проверить предыдущие кандидаты по смыслу; извлечь только новый механизм или новое доказательство; обновить checkpoint; остановиться при нулевом семантическом приросте.
- **Применение:** Научный журнал, повторная ревизия проекта, ретроспектива команды.
- **Ограничения и контрпримеры:** Новое доказательство может оправдать обновление старого вывода; не считать отсутствие новых гипотез провалом.
- **Проверка:** Дважды обработать неизменный синтетический журнал, затем добавить независимое событие: ноль дубликатов, новый факт распознан, прежний опыт сохранён.
- **Дедупликация:** ALG-0034/0077 и research evidence gate; добавить явную границу self-audit в ALG-0075.

## H6 — Локальный успех не равен сквозному успеху
- **Наблюдение:** Файлы и README подтверждены, но обучающий эксперимент не проведён; первое исследование сохранило планы, а не данные обучения.
- **Механизм:** Последовательность имеет разные критерии успеха; результат одного звена нельзя переносить на следующее. Прогресс лучше выражать вектором состояний.
- **Принцип:** Проверять отдельно наличие, доступность, использование и эффект.
- **Алгоритм:** Разложить конечную цель на переходы; задать доказательство каждого; найти первый неподтверждённый переход; выбирать действие по нему; не повышать статус следующих звеньев автоматически.
- **Применение:** Изучил книгу ≠ применил навык; установил программу ≠ успешно решил задачу; купил инструмент ≠ автоматизировал работу.
- **Ограничения и контрпримеры:** Не все стадии обязательны для design-only запроса; не навязывать реализацию при запросе концепции.
- **Проверка:** Сценарии: файл есть, retrieval не сработал, правило найдено но не применено, действие верно но тест отсутствует; проверить точную классификацию.
- **Дедупликация:** ALG-0075/0070; уже существующее правило, применить к исследованию.

## H7 — Смена масштаба вместо роста ресурса
- **Наблюдение:** Запрос о неограниченных токенах привёл к внешнему архиву, затем к формату опыта, затем к процедуре извлечения и проверке.
- **Механизм:** Вместо увеличения одного ресурса можно сменить объект оптимизации: окно → выборка → навык → процедура выбора навыка. Это не гарантирует качество.
- **Принцип:** При ограничении ресурса исследовать соседние уровни системы.
- **Алгоритм:** Определить ограничение; выделить цель, которую ресурс обслуживает; предложить замену на каждом уровне; сравнить сильный baseline, стоимость адаптера и потери; выбрать по критерию.
- **Применение:** Память компьютера: out-of-core; обучение: практика вместо перечитывания; команда: процедура вместо роста числа людей.
- **Ограничения и контрпримеры:** Если задача требует одновременного точного доступа к глобальному состоянию, выборка может проиграть большему контексту.
- **Проверка:** Задачи с локальным и глобальным взаимодействием данных; сравнить увеличение окна, RAG, рекурсию и структурированные правила.
- **Дедупликация:** ALG-0054/0045; существующая композиция.

## H8 — Двойной цикл оптимизации (композиция)
- **Наблюдение:** В чате возникли одновременно улучшение навыка сотрудника и улучшение способа передачи опыта; аудит добавил проверку внешнего состояния.
- **Механизм:** Внутренний цикл решает задачу, внешний выбирает формат/источник/метод проверки по результату внутреннего. Обратная связь по разным уровням не смешивается.
- **Принцип:** Оптимизировать механизм улучшения только по измеренному выигрышу всей системы.
- **Алгоритм:** Зафиксировать внешний evaluator и бюджет; выполнить внутреннюю задачу; локализовать ошибку; если знания отсутствуют — H2, если представление — H1, если состояние — H4, если критерий — H3; испытать минимальную замену на holdout; сохранить или откатить; ограничить внешний цикл H5.
- **Применение:** Обучение, операционная работа, исследование, личная организация.
- **Ограничения и контрпримеры:** Метаоптимизация может стоить больше прямого выполнения; нет гарантии роста; независимый evaluator не меняется.
- **Проверка:** Сравнить прямое решение, статическую процедуру, адаптивное представление и полный цикл на одинаковом общем бюджете.
- **Дедупликация:** ALG-0076/0062/0017 + SDLF; композиция, не новый ID.

## Ответы на десять вопросов
1. Наиболее высокий потенциальный выигрыш: H2 — выбирать опыт по способности различить действия, а не по объёму. H8 соединяет обучение и улучшение учебного интерфейса; оригинальность в мире не установлена.
2. H3, H4, H7 — неявные маршрутизация, read-only reconciliation и смена масштаба.
3. H2, H5, H8 — реконструированные кандидаты; не выдавать за реально исполненный алгоритм.
4. Перед вопросом выяснить, какой ответ изменит решение; проверять факт выполнения вместо повтора; превращать повторяющуюся работу в проверяемый процесс.
5. Для жизни и работы отделять знание, действие и доказательство; для обучения выбирать представление и практику; для решений сравнивать альтернативы.
6. H2 улучшает выбор опыта, H5 — извлечение, H3 — обратную связь, H6 — критерии завершения.
7. H8: объединение H1–H5 при неизменном оценщике; сравнить с простыми родителями.
8. Перенос в эксплуатацию, образование, организационную память, бытовую диагностику и научный поиск с проверкой в каждой области.
9. Уровни: токен → документ → релевантная выборка → навык → роль → управление обучением → аудит. На каждом отдельный bottleneck и критерий.
10. Аудит меняет объект аудита; повторный запрос может быть нормальной проверкой; опыт, представление и критерий независимы; стоимость подготовки важна; успешная публикация не означает приобретённую способность.

## Модель ценности запроса (проект)
При известной вероятностной модели V(q)=min_a E[L(a,s)]−E_y[min_a E[L(a,s)|y]]−C(q). Единицы loss и cost должны совпадать; при неизвестных вероятностях сравнивать сценарии и неопределённость, не выдумывать числа. Обязательные safety/permission проверки не устраняются по V. Это стандартный принцип ценности информации, не заявка на математическую новизну. Проверить H2 на fixtures с известным состоянием и стоимостью.

## Источники и границы
[Исходная ретроспектива](README.md), [технический след](source-trace.md), [record](record.json), [SDLF](https://github.com/denis-linux/methodology/blob/main/self-directed-learning-format.md), [ALG-0024](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0024.json), [ALG-0075](https://github.com/denis-linux/algorithm-factory/blob/main/algorithms/ALG-0075.json). Не публикуются личные данные и исходный приватный чат. Нет независимого теста, первоисточники научной литературы не перепроверены в этом проходе.

## Additional pass — joint properties, contract changes and synthetic counterexamples

Status: exact results on artificial fixtures; real model performance, real privacy assurance and production verification reliability remain unmeasured. This extension contains only generalized mechanisms and artificial examples. It does not publish raw dialogue or personal details. See [fixture source](composition-fixtures.js) and [fixture results](composition-fixtures.json). Reproduce with `node composition-fixtures.js` in a local sandbox; the same function was executed in the research tool environment before publication.

### H9 — Complementary information bundles
- Observation: decision-value selection can reject every individually unhelpful observation; a finite-context learning interface may require several interdependent facts.
- Mechanism and principle: value of a set need not equal the sum of element values. Seek interactions, not just individually strong inputs.
- Algorithm: freeze decision, loss, permissible queries and budget; evaluate singleton and bounded complementary bundles/sequences; prioritize plausible interactions; estimate total acquisition and evaluation cost; choose best feasible set or abstain; evaluate on untouched tasks. Preserve mandatory checks.
- Applications: fault diagnosis, scientific experiments, teaching, design interfaces, cross-domain search.
- Counterexamples and limits: independent additive signals or redundant data may favor singleton selection; exponential combinations require bounded search; probability assumptions may be wrong.
- Test: exact XOR with two fair independent bits and zero-one loss. No observation or either singleton has Bayes risk 0.5; pair risk 0. At cost 0.1 per bit, singleton net value -0.1 each, pair +0.3. Verified on four artificial states. Compare bounded bundle selection with singleton-greedy selection on additional unseen tasks before claiming improvement. Canonical delta: ALG-0024 and SDLF v0.4.

### H10 — Cumulative disclosure instead of per-artifact privacy
- Observation: a publication contract can require anonymized abstractions across multiple derived artifacts; individual redaction does not imply joint privacy.
- Mechanism and principle: information can reconstruct details through intersections even when each fragment is ambiguous in isolation. Assess the release set and plausible auxiliary information.
- Algorithm: define authorized publication fields and adversarial linkage assumptions; review new abstractions together with prior permitted releases; remove unnecessary identifiers, timestamps, rare combinations and unique traces; generalize or replace with synthetic examples; repeat review of combined material; withhold anything that cannot be safely abstracted. Never infer that a simple group-size test guarantees anonymity.
- Applications: research summaries, operational reports, teaching examples, aggregate analytics.
- Counterexamples and limits: aggregation may lose reproducibility; unknown outside knowledge can defeat release-time review. Independent unlinked samples need not compose in the same way. Keep originals only within authorized local storage; don't disclose linkable private source pointers.
- Test: four synthetic rows with two binary attributes; each attribute alone creates groups of size 2, the joint attributes distinguish a row (size 1) under an assumed linkage. Verified artificial group counts, not real reidentification or a privacy guarantee. Canonical delta: ALG-0070 and EEA.

### H11 — Revision-consistent proof of completion
- Observation: multiple linked artifacts may be written or read at different revisions, including while another process changes the repository. Independent successful readbacks need not establish one jointly valid state.
- Mechanism and principle: validity is a property of a consistent state, not the sum of passing observations from incompatible states.
- Algorithm: enumerate required artifacts and joint invariants; pin an immutable revision per repository; retrieve all dependencies at that revision; evaluate payloads, links and manifest together; if head changed and latest-state verification is required, rerun within budget; for multiple repositories record revision vector and compatibility, not global atomicity; checkpoint exact gaps.
- Applications: release management, databases, financial reconciliation, backups, scientific reproducibility.
- Counterexamples and limits: a fixed snapshot can be internally valid but stale; independent items may not require a joint invariant; pinning does not prove execution.
- Test: synthetic r0 passes payload but fails index, r1 fails payload but passes index. Mixed read passes though zero revisions satisfy both; pinned check rejects. Verified logical fixture, not a production race benchmark. Canonical delta: ALG-0070 and EEA.

### H12 — Two-axis semantic delta in repeated audits
- Observation: a repeated extraction request may preserve the underlying evidence while adding or changing a publication constraint. New requirements are not new observations.
- Mechanism and principle: distinguish knowledge-state evolution from task-contract evolution; re-evaluate the relevant scope without manufacturing evidence or needless versions.
- Algorithm: freeze source revision and contract; compare evidence delta and requirement delta independently; route neither -> verified no-change, requirement only -> scoped constraint recheck, evidence only -> extract delta, both -> extract and recheck; verify protected invariants and update only necessary canonical records; do not make a new study merely for a repeated request.
- Applications: change management, compliance reviews, research revisions, software maintenance and personal planning.
- Counterexamples and limits: a privacy change may require broad review even with unchanged evidence; a changed source can be only a derivative retelling rather than independent evidence; ambiguous equivalence requires explicit uncertainty.
- Test: four artificial boolean cases covering the routing matrix; all four match expected classification in the logic fixture. This tests the explicit classifier, not automatic understanding of real natural-language requirements. Canonical delta: ALG-0075 and EEA.

### Composition and ten-question synthesis
The strongest candidate is joint-invariant analysis: test value, safety and correctness of combinations rather than assuming properties compose. H9 improves information acquisition, H10 constrains disclosure, H11 constrains evidence verification, H12 decides when to rerun them. H1–H8 remain earlier mechanisms, not new independent observations. A composite controller chooses useful evidence bundles, retains private originals where authorized, releases only safe abstractions, verifies consistent revisions, and repeats only on evidence or contract change. Compare against singleton selection, per-file screening, mixed-head verification and unconditional re-audit with independently defined expected results. Negative cases are substantive information, not excuses to increase the catalog. Transfer: learning and diagnosis (joint evidence), teamwork and research (contract changes), security and reporting (cumulative disclosure), software release and decision audits (consistent state). Abstraction levels: individual fact -> interaction -> set -> state -> state transition -> invariant -> meta-controller. A life heuristic: avoid treating individually correct partial observations as proof that an entire plan is correct; ask which combination matters. Counterexample: costly combinatorial analysis on a simple independent problem can waste time. No world-novelty claim; concepts overlap established value-of-information, disclosure composition and consistent-snapshot ideas. External prior-art verification remains pending.
