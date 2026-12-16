# Hidden mechanisms of intellectual methods / Скрытые механизмы интеллектуального опыта

Статус: качественный анализ доступного диалога, гипотезы не проверены экспериментально. Не публикуются личные данные или рабочие подробности.

## Хронология
Импорт методов → научный каталог → концепция автоматизации → аудит выявил отсутствующий файл → исправление → три принципа README → функциональный поиск → создание помощников. Успех практической задачи сообщен пользователем, независимых измерений нет.

## 1. Интеллектуальный актив
- **observation:** Решение задачи с помощником стало методологией
- **mechanism:** Амортизация повторной работы
- **principle:** Сохраняй повторяемую способность
- **steps:** Реши; выдели операции; обобщи; реализуй; проверь перенос; сохрани
- **applications:** Код, обучение, быт
- **limitations_counterexample:** Разовая задача; автоматизация дороже результата
- **test:** 10 сопоставимых задач, суммарное время и корректность

## 2. Расширение окружением
- **observation:** Пользователь сообщил об успехе с ИИ и программой
- **mechanism:** Композиция внешних способностей
- **principle:** Расширяй доступные способности, не только модель
- **steps:** Цель; дефицит; поиск; совместимость; делегирование; проверка
- **applications:** AGI, команды
- **limitations_counterexample:** Ненадежный помощник увеличивает контроль
- **test:** Одна модель с инструментами и без, равный бюджет

## 3. Функциональный поиск
- **observation:** Аналогии CPU и кухни
- **mechanism:** Перенос функциональных отношений
- **principle:** Ищи функцию, не название
- **steps:** Функция; абстракция; аналоги; перенос; тест
- **applications:** Биомиметика, архитектура
- **limitations_counterexample:** Поверхностное сходство не переносит инварианты
- **test:** Поиск по названию против функционального поиска

## 4. Контроль из повторного вопроса
- **observation:** Повторный запрос проверки обнаружил отсутствующий файл
- **mechanism:** Незамкнутый контур выполнения
- **principle:** Превращай повторную проверку в постусловие
- **steps:** Обнаружь повтор; выдели гарантию; формализуй; автоматизируй; проверь
- **applications:** Git, DevOps
- **limitations_counterexample:** Обязательное согласование нельзя устранять
- **test:** Инъекция отсутствующего файла, подсчет повторных запросов

## 5. Смена уровня оптимизации
- **observation:** Тарелка → инструмент → машина → создатель инструментов
- **mechanism:** Смена пространства поиска
- **principle:** Оптимизируй генератор действий при плато
- **steps:** Измерь; обнаружь плато; выбери уровень; создай вариант; сравни
- **applications:** Код, производство
- **limitations_counterexample:** Архитектурная переделка дороже локальной
- **test:** Равный бюджет локальной и архитектурной оптимизации

## 6. Реконструкция успеха
- **observation:** Метод помощников сформулирован после сообщения об успехе
- **mechanism:** Ретроспективная причинная гипотеза
- **principle:** Изучай успехи и ошибки
- **steps:** Результат; трасса; альтернативы; гипотеза; независимый тест
- **applications:** Обучение, исследования
- **limitations_counterexample:** Случайный успех, скрытые факторы
- **test:** Абляция предполагаемого механизма на новых задачах

## 7. Композиция методов
- **observation:** Поиск, автоматизация, помощники, улучшение соединены в цикл
- **mechanism:** Согласование контрактов
- **principle:** Комбинируй совместимые алгоритмы
- **steps:** Цель; методы; входы/выходы; композиция; дедупликация; тест
- **applications:** AGI, архитектура
- **limitations_counterexample:** Конфликт требований, накладные расходы
- **test:** Сравнение композиции с отдельными методами

## 8. Минимизация внимания
- **observation:** Пользователь неоднократно просил публикацию вместо описания
- **mechanism:** Человеческое внимание как ограниченный ресурс
- **principle:** Оптимизируй вмешательства при сохранении контроля
- **steps:** Измерь; классифицируй; устрани; автоматизируй; проверь
- **applications:** DevOps, быт
- **limitations_counterexample:** Бесконтрольная ошибка хуже вмешательства
- **test:** Ручные минуты, сообщения, корректность, завершенность

## Синтез
Цель → поиск готовой функции → помощник → проверенный результат → извлечение повторяемого механизма → инструмент → повторное использование → измерение внимания → улучшение генератора. Это композиция известных механизмов, не заявление о научной новизне. Контрфактический контроль: ручное решение, готовый инструмент, создание инструмента и композиция при одинаковых ограничениях. При плато сравнить смену уровня с локальной оптимизацией.

## Дедупликация
ALG-0077 уже содержит минимизацию вмешательств и регистрацию инструментов; ALG-0070 — readback и manifest; ALGORITHM_CREATOR/IMPROVER — композицию, поиск аналогов, метауровни; methodology/experience-extraction-and-automation.md — уровни преобразования опыта. Не создавать параллельные карточки. Уточнить оценку многоуровневой ценности в существующей методологии.

## Second pass / Второй проход: дополнительные операторы

These are generalized candidate refinements, not independent observations or proof of novelty. No raw dialogue or personal details.

### Intent compilation
- observation: Natural-language goals can be converted into formal requirements and executable procedures
- mechanism: Contract-preserving representation transformation
- principle: Compile intent before execution
- steps: Specify goal; freeze acceptance; retrieve components; compose; execute; verify
- applications: Software, agents, manufacturing
- limitations_counterexample: Ambiguous goals; correct code can solve wrong problem
- test: Compare direct generation vs contract-first on held-out tasks

### Interface complexity compression
- observation: A specialized tool exposes a simpler interface than its internal mechanism
- mechanism: Encapsulation reduces caller-side complexity
- principle: Minimize interaction complexity while preserving essential constraints
- steps: Isolate process; encapsulate; expose contract; test; reuse
- applications: APIs, education, devices
- limitations_counterexample: Oversimplification hides critical limits
- test: Compare interface variants on task success, learning time, errors

### Friction-to-requirement
- observation: Repeated manual effort can motivate a tool design
- mechanism: Translate friction into a measurable design constraint
- principle: Treat avoidable friction as a candidate requirement
- steps: Detect friction; diagnose cause; define metric; propose alternatives; test
- applications: Automation, UX, work design
- limitations_counterexample: Avoiding essential practice can impair learning
- test: Measure effort and quality plus retained skill

### Role separation
- observation: Goal setting, coding assistance and program execution can be distinct
- mechanism: Specialization with coordination costs
- principle: Assign each operation to the least costly adequate capability
- steps: Split goal, plan, execution, evaluation; assign; connect; test
- applications: Agents, OS, organizations
- limitations_counterexample: Coordination overhead exceeds direct work on small tasks
- test: Compare monolith and specialists under equal budget

### Operator-diverse reanalysis
- observation: Repeated analysis of unchanged material may expose different properties
- mechanism: Complementary analytical operators with diminishing returns
- principle: Change operator rather than merely repeat prompt
- steps: Freeze source; retrieve prior findings; select operator; extract; semantic dedup; test; stop at plateau
- applications: Literature, algorithm mining
- limitations_counterexample: Repeated mining can fabricate patterns; no independent evidence
- test: Compare repeated same operator vs diverse operators, count unique grounded testable candidates per cost

Composition: intent contract → friction metric → role assignment → encapsulated capability → independent verification → operator-diverse audit. Compare against direct execution and existing methods, with equal budgets. Reuse ALG-0075, ALG-0077, ALG-0034 and ALG-0025 rather than create duplicates.
