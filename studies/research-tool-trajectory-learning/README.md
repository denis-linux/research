# Research-to-tool and trajectory learning: anonymized retrospective

Status: qualitative observations and unvalidated hypotheses. No raw dialogue, private infrastructure or personal data. Coverage: available dialogue only; earlier experiment details are summarized, not independently rerun.

## Journey
Research survey → request for minimal resource threshold → interactive calculator → clarification of epoch → state/action trajectory hypothesis → bidirectional prediction and simulation → recursive workflow audit. Earlier experiment summaries indicate a narrow QA speed/quality tradeoff, not autonomous language understanding. No new experimental measurements in this audit.

## C1 — Компиляция знания в инструмент
- Observation: После обзора возник интерактивный калькулятор; изменение параметров стало доступно без нового запроса.
- Mechanism/principle (hypothesis): Перенос повторяемой операции из человеческого рассуждения в параметризованную функцию.
- Algorithm: Выделить входы и выходы; извлечь формулы и область применимости; создать интерфейс; проверить эталонные точки; записывать новые наблюдения.
- Transfer: Инженерные расчёты, обучение, планирование ресурсов.
- Limits/counterexample: Неизвестная зависимость не становится известной после визуализации; красивый график может скрывать ошибку.
- Test: Сравнить время и корректность повторных задач с чтением статьи; проверить размерности и крайние случаи.
- Existing donor: R2T; ALG-0077

## C2 — Двунаправленная реконструкция траекторий
- Observation: Переход от повторного чтения к книге как следу событий.
- Mechanism/principle (hypothesis): Сжатие наблюдений в условную модель переходов; обратный вывод множества возможных предшественников.
- Algorithm: Выделить состояния, действия и цели; построить конкурирующие переходы; прогнозировать вперёд и восстанавливать назад; проверять на скрытых эпизодах; симулировать только с маркировкой неопределённости.
- Transfer: Диагностика, обучение, логистика, анализ историй.
- Limits/counterexample: Одинаковый результат может иметь разные причины; художественный сюжет не является причинным экспериментом.
- Test: Сравнить предсказание токенов, прямую модель состояний и двунаправленную модель на одинаковом бюджете; оценить перенос и калибровку.
- Existing donor: ALG-0060; ESG; BER

## C3 — Разделение источника опыта и объекта обучения
- Observation: Предложено использовать книги для изменения алгоритма обучения, а не только как обучающий корпус.
- Mechanism/principle (hypothesis): Перенос механизма на метауровень вместо добавления примеров.
- Algorithm: Заморозить baseline; извлечь механизм; сопоставить с узким местом; создать минимальную модификацию; сравнить с таким же поиском без источника; сохранить результат.
- Transfer: Педагогика → curriculum, логистика → планирование вычислений.
- Limits/counterexample: Совпадение ключевого слова с параметром не доказывает полезность книги; случайный поиск может быть лучше.
- Test: Парные seed, одинаковые операторы и бюджеты, скрытые тесты, абляция источника.
- Existing donor: ALG-0061; ALG-0062

## C4 — Граница достаточности вместо максимизации
- Observation: Вопрос о минимальном числе книг и времени заменил расплывчатую цель понимания.
- Mechanism/principle (hypothesis): Оптимизация ресурса до заранее заданного порога качества; разделение уникальных данных и повторных обработок.
- Algorithm: Задать независимый тест; выбрать сетку объёмов и бюджетов; измерить распределение времени достижения порога; сохранить недостигшие порог запуски; искать Парето-фронт.
- Transfer: Освоение навыка, настройка системы, выбор объёма подготовки.
- Limits/counterexample: Немонотонность качества делает бинарный поиск ненадёжным; узкий тест не равен пониманию.
- Test: Повторные запуски и независимые задания; сравнить с фиксированным большим бюджетом.
- Existing donor: ALG-0005; ALG-0006; absolute-minimum-methodology

## C5 — Симуляция как управляемое расширение опыта
- Observation: Возникла идея заменить повторение книги альтернативными сценариями.
- Mechanism/principle (hypothesis): Генерация вариаций механизма, а не дублирование наблюдения.
- Algorithm: Извлечь переходы; сформировать обычные, альтернативные и отрицательные сценарии; вычислять метки независимым проверяемым правилом; обучать при равном бюджете; измерить перенос на реальные данные.
- Transfer: Тренажёры, тестирование программ, обучение планированию.
- Limits/counterexample: Симулятор может тиражировать ошибочную модель; синтетические данные не добавляют независимых фактов о мире.
- Test: Сравнить повторение, обычную аугментацию и симуляцию; отделить реальные и синтетические тесты.
- Existing donor: ESG; ALG-0029; ALG-0060

## C6 — Интерфейс как датчик недостающего знания
- Observation: После калькулятора возник вопрос о значении эпохи и альтернативном механизме.
- Mechanism/principle (hypothesis): Неясный параметр обнаруживает пробел в концептуальной модели; вопрос может породить новую исследовательскую ветвь.
- Algorithm: Выявить непонятный параметр; объяснить операцию и единицы; проверить контрпример; предложить альтернативный механизм; сформировать тест; обновить интерфейс.
- Transfer: Обучение, UX, документация, архитектура.
- Limits/counterexample: Не каждый вопрос означает дефект интерфейса; лишние пояснения перегружают.
- Test: Сравнить интерфейс с контекстной подсказкой и без неё; измерить ошибки, время и качество переноса.
- Existing donor: R2T; ALG-0077

## C7 — Разделение локальной победы и общего улучшения
- Observation: Ускорение достижения узкого порога сопровождалось ухудшением другой метрики и зависимостью от seed.
- Mechanism/principle (hypothesis): Многокритериальная проверка выявляет подмену цели прокси-метрикой.
- Algorithm: Заморозить критерии; измерить baseline; сравнить парные запуски; проверить регрессии; подтвердить на независимом наборе; не продвигать неподтверждённый результат.
- Transfer: Производительность, образование, продуктовые метрики.
- Limits/counterexample: Одна метрика может улучшиться за счёт другой; повторное использование holdout создаёт утечку.
- Test: Парные повторения, интервалы неопределённости, замороженный финальный тест.
- Existing donor: ALG-0077; ALG-0061

## C8 — Аудит самого цикла улучшения
- Observation: Повторный аудит выявил стоимость ручного запуска аудита.
- Mechanism/principle (hypothesis): Рекурсивное применение критерия человеческих затрат к самому улучшателю.
- Algorithm: Зафиксировать ревизию; выделить новые дефекты; проверить существующие правила; применить минимальную дельту; прочитать обратно; при отсутствии дельты завершить без записи.
- Transfer: Автоматизация исследований, CI, управление знаниями.
- Limits/counterexample: Автоматический аудит без полномочий или бюджета может создать лишние изменения.
- Test: Сравнить ручные и разрешённые событийные аудиты; измерить дубликаты и ложные изменения.
- Existing donor: ALG-0077; ALG-0017

## Composition and next experiment
Combine C2+C5+C4: extract a state-transition model from a licensed corpus, generate verified counterfactual trajectories and measure minimum unique data and compute to a frozen threshold. Compare text repetition, ordinary augmentation and trajectory simulation at matched compute, with extraction cost included, paired seeds and untouched real-world tasks. Include a random/null control, ambiguous predecessors, unseen templates and semantic grounding. Separate simulator accuracy from real-world validity. C1+C6+C8 turn results into a reusable instrument and use interaction errors to refine it. No scientific novelty claim; prior art and empirical validation remain open.
