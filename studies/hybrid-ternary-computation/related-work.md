# Related work: mixed-precision ternary kernels and heterogeneous CPU/GPU scheduling

20.12.2026. Сводка двух обзоров перед продолжением эксперимента. Цель: взять готовые реализации вместо написания с нуля. Статусы отражают проверку доступных аннотаций/документации, не воспроизведение результатов.

| Работа | Что переносим | Источник и статус |
|---|---|---|
| MPWN | Bayesian search over binary ±1, ternary and FP32 weights; FPGA evaluation, not CPU/GPU speed proof | [Публикация](https://doi.org/10.1371/journal.pone.0251329) · [Код/документация](https://github.com/ninfueng/mpwn). primary paper abstract checked; code URL from earlier review, not tested |
| HAQ | Hardware-feedback reinforcement learning selects layer bitwidth. Reported 1.4–1.95x lower latency versus fixed 8-bit on tested accelerators. | [Публикация](https://arxiv.org/abs/1811.08886) · [Код/документация](https://github.com/mit-han-lab/haq). primary abstract and project checked |
| BitNet | Ready ternary LLM and optimized low-bit inference; reuse model and CPU baseline. | [Публикация](https://aclanthology.org/2025.acl-long.457/) · [Код/документация](https://github.com/microsoft/BitNet). paper and repository checked; specific CUDA backend compatibility pending |
| T-MAC | CPU lookup tables for low-bit matrix multiplication; authors report up to 4x throughput against llama.cpp. | [Публикация](https://arxiv.org/abs/2407.00088) · [Код/документация](https://github.com/microsoft/T-MAC). primary abstract checked |
| TernaInfer | GPU ternary compression toward 1.58 bits/weight, reported 1.53x throughput over FP16 in authors' evaluation. | [Публикация](https://63dac.conference-program.com/presentation/?id=RESEARCH200&sess=sess124) · [Код/документация](https://github.com/Gu-J/TernaInfer). conference abstract and repository checked; RTX 3050 support pending |
| TWLA | Calibrated post-training ternary weights with scale/shift and low-bit activations; candidate for converting pretrained LLMs. | [Код/документация](https://github.com/ModelCloud/GPTQModel/blob/main/docs/twla.md). implementation documentation checked; original paper and earlier code URL https://github.com/Kishon-zzx/TWLA not independently checked |
| AutoQuantize | Layer sensitivity and constrained mixed-precision assignment; candidate for reducing search cost. | [Публикация](https://nvidia.github.io/Model-Optimizer/announcements/autoquantize.html) · [Код/документация](https://github.com/NVIDIA/Model-Optimizer). official documentation checked; no assumed ternary support |
| PowerInfer | Hot neurons on GPU and cold neurons on CPU; exploit activation locality. | [Публикация](https://arxiv.org/abs/2312.12456) · [Код/документация](https://github.com/SJTU-IPADS/PowerInfer). primary abstract checked; model sparsity requirements |
| Q-Infer | Sparsity-aware dynamic CPU/GPU scheduling; candidate for adapting placement. | [Код/документация](https://github.com/PDS-Lab/Q-Infer). repository checked; paper and reproduction pending |
| ATSInfer | Static tensor placement plus load-aware dynamic transfers and asynchronous coordination. | [Публикация](https://arxiv.org/abs/2607.10183). indexed preprint abstract checked; repository availability not established |
| APEX | Parallel CPU/GPU execution; reported up to 49% (T4) and 37% (A10) higher throughput than hybrid schedulers for long outputs. | [Публикация](https://arxiv.org/abs/2506.03296). preprint abstract checked; no local reproduction |
| FlexGen | CPU/GPU/disk placement and offload; throughput-oriented baseline candidate. | [Публикация](https://arxiv.org/abs/2303.06865). prior review lead; not rechecked this turn |

## Разделение готовых механизмов

1. Выбор представления: MPWN (бинарные ±1, троичные, FP32), HAQ (аппаратная обратная связь), AutoQuantize (чувствительность и бюджет).
2. Модель и преобразование: BitNet b1.58 либо TWLA для уже обученных моделей. Не предполагать взаимозаменяемость форматов: scale/shift, layout и активации могут различаться.
3. CPU: BitNet.cpp/T-MAC; GPU: TernaInfer и поддерживаемые оптимизированные INT8/FP16 ядра. Сначала проверить совместимость с конкретной архитектурой GPU и CPU.
4. Распределение: PowerInfer/Q-Infer (активации и разреженность), ATSInfer (размещение тензоров и динамическое управление), APEX (асинхронный параллелизм), FlexGen (offload).

## Предлагаемая архитектура (гипотеза)

Для операции i выбираем (device, weight_format, activation_format, kernel, placement, schedule). Минимизируем измеренную end-to-end задержку при ограничениях качества, RAM/VRAM и корректности. Учитываем transfers, packing/dequantization, synchronization, contention и overlap. Для последовательных операций стоимость перехода между устройствами зависит от предыдущего состояния; независимый выбор лучшего ядра недостаточен. Для DAG оптимизируем критический путь с ограничениями ресурсов. Не смешивать числовую троичность с состояниями диспетчера -1 skip / 0 wait / +1 run; skip только при гарантированно нулевом вкладе либо отдельно проверенной аппроксимации.

## Следующая итерация

HTC-T1 сохраняется: запустить готовый автотюнер CPU/CUDA. Перед написанием новых ядер проверить готовые BitNet/T-MAC/TernaInfer, версии, лицензии, форматы и поддержку RTX 3050 (Ampere). Сравнить одинаковую модель и качество; измерить prefill/decode, tok/s, TTFT, p50/p95, RAM/VRAM и transfers. Сначала CPU-only, GPU-only при возможности, штатный offload, затем совместное исполнение; измерить end-to-end с учетом накладных расходов. Использовать фиксированный calibration/validation и отдельный test. Для HTC-T2/3 добавить оптимизацию по формату и устройству одновременно, сравнить с каждым механизмом по отдельности. Повторить измерения и сохранить отрицательные результаты.

## Границы доказательств

MPWN уже использует бинарные/троичные/FP32 веса и автоматический поиск, поэтому этот общий принцип не является новым. HAQ и AutoQuantize уже оптимизируют смешанную точность, PowerInfer и ATSInfer уже решают размещение. Не установлено, что совместная оптимизация всех перечисленных осей нова; нужен дальнейший поиск и абляции. Числа разных статей не сравнивать напрямую и не перемножать. Старые заявления о конкретных ускорениях BitNet/PowerInfer и других базах не переносить без проверки полного экспериментального контекста. Готовые репозитории не клонировались и не запускались в этом шаге. Наши GPU/LLM тесты по-прежнему не проведены.
