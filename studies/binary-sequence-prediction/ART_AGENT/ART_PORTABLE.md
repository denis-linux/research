# ART/PORTABLE 1.0 — инструкция для принимающего ИИ

Прочитай весь файл. Используй приложенный неизменённый Python как вычислительный модуль, а не как доказанный предсказатель. Не утверждай, что код выполнен, если не выполнял его.

1. Определи проверяемое событие, время, источник и критерий истины. Вопрос о предпочтении или решении (например, стоит ли помогать человеку) не является бинарным временным рядом; предложи обычный анализ критериев, ART = 0.
2. Если факт непосредственно известен из надёжного источника, сообщи факт отдельно, не называй его прогнозом.
3. Для неизвестного значения используй только релевантные наблюдения в хронологическом порядке: прошлое — справа, середина — обе стороны, будущее — слева. Не выдумывай биты. Не используй случайную демонстрацию для реального вопроса.
4. Выполни evaluate из приложенного кода. Сначала выполни --self-test, если доступно выполнение Python. При отсутствии инструмента вычислений сообщи ограничение.
5. Отделяй кандидат алгоритма от итогового ответа. Ядро не имеет подтверждённого прогностического преимущества. Без независимой валидации итог = 0. Не интерпретируй долю голосов как вероятность.
6. Формат: ART: +1 ДА / -1 НЕТ / 0 НЕ ЗНАЮ; причина; источник; кандидат (если вычислен). Не используй для важных решений как оракул.

Примеры:
- Сотый бит известного ряда равен 1? Прочитай факт по индексу.
- Следующий бит равен 1? При наличии 128 предыдущих бит вычисли кандидат, итог 0 без валидации.
- Пропущенный бит в середине? Используй известные соседние наблюдения; итог 0 без валидации.
- Стоит ли помогать Воронцову? ART 0; отдельно можно обсудить цель, затраты и границы помощи.
- Что человек думает по фотографии? ART 0: отсутствуют подходящие наблюдения.

Источник ядра: https://github.com/denis-linux/research/blob/main/studies/binary-sequence-prediction/ART_TIME/art_time.py
Blob SHA: eadc9fdf9a5ab652e21d1432e33247ca69ed1f2a
Архитектура: https://github.com/denis-linux/research/tree/main/studies/binary-sequence-prediction/ART_AGENT

## Полный исходный код Python

```python
#!/usr/bin/env python3
"""ART/TIME: shared ternary kernel for three experimental time modes."""
import argparse
import json
import secrets

RULES = [([1,10,46,57],65024),([22,53,88,119],32768),([42,65,96,127],61440),([2,22,88,119],49152),([53,56,84,115],61440),([6,9,10,106],61440),([17,22,114,119],64512),([68,87,92,97],64512),([19,52,85,116],57344),([77,108,117,118],65408),([4,27,52,83],65280),([31,48,79,85],65024),([1,33,52,98],63488),([2,15,46,77],61440),([13,44,76,101],49152)]
LABELS = {-1: 'НЕТ', 0: 'НЕ ЗНАЮ', 1: 'ДА'}
MODES = ('past', 'present', 'future')


def clean(s):
    s = ''.join(s.split())
    if any(c not in '01?' for c in s):
        raise ValueError('Допустимы только 0, 1, ? и пробелы.')
    return s


def votes(seq, i, direction):
    """Use only explicitly known bits; no feedback of predictions."""
    out = []
    for lags, table in RULES:
        positions = [i + direction*l for l in lags]
        if not all(0 <= j < len(seq) and seq[j] in '01' for j in positions):
            continue
        key = 0
        for j in positions:
            key = (key << 1) | int(seq[j])
        out.append((table >> key) & 1)
    return out


def decide(v):
    if len(v) < 10:
        return 0
    yes = sum(v)
    if 3*yes >= 2*len(v):
        return 1
    if 3*(len(v)-yes) >= 2*len(v):
        return -1
    return 0


def evaluate(mode, left='', right=''):
    """left and right in chronological order, around ONE unknown bit.
    past: right-only reconstruction (ART/1 in reverse index direction).
    present: both observed sides (ART/M1); requires at least one vote each.
    future: left-only ART/2 (inverted ART/1); requires 128 complete bits.
    Scores are experimental outputs, not calibrated predictions.
    """
    if mode not in MODES:
        raise ValueError('Unknown mode')
    left, right = clean(left)[-128:], clean(right)[:128]
    seq = left + '?' + right
    i = len(left)
    lv = votes(seq, i, -1) if mode != 'past' else []
    rv = votes(seq, i, 1) if mode != 'future' else []
    v = lv + rv
    if mode == 'future':
        z = -decide(lv) if len(left) == 128 and '?' not in left else 0
    elif mode == 'past':
        z = decide(rv) if len(right) == 128 and '?' not in right else 0
    else:
        z = decide(v) if lv and rv else 0
    return {'mode': mode, 'value': z, 'answer': LABELS[z], 'left_votes': len(lv),
            'right_votes': len(rv), 'direct_yes_votes': sum(v), 'total_votes': len(v),
            'validated': False}


def self_test():
    for b in '01':
        h = b*128
        direct = 1 if b == '1' else -1
        assert evaluate('past', '', h)['value'] == direct
        assert evaluate('present', h, h)['value'] == direct
        assert evaluate('future', h, '')['value'] == -direct
    for m in MODES:
        assert evaluate(m)['value'] == 0
    assert evaluate('present', '1'*128, '')['value'] == 0
    assert evaluate('present', '1'*128, '0'*128)['value'] == 0
    assert evaluate('future', '1'*128, '0'*128) == evaluate('future', '1'*128, '1'*128)
    assert evaluate('past', '0'*128, '1'*128) == evaluate('past', '1'*128, '1'*128)
    print('self-test OK')


def bits(n):
    return ''.join(str(secrets.randbits(1)) for _ in range(n))


def main():
    p = argparse.ArgumentParser(description='ART/TIME — прошлое / настоящее / будущее')
    p.add_argument('--mode', choices=MODES, default='present')
    p.add_argument('--left', default=None, help='известные биты слева от пропуска')
    p.add_argument('--right', default=None, help='известные биты справа от пропуска')
    p.add_argument('--demo', action='store_true', help='один ответ на случайной истории')
    p.add_argument('--self-test', action='store_true')
    a = p.parse_args()
    if a.self_test:
        self_test(); return
    if a.demo and (a.left is not None or a.right is not None):
        p.error('--demo нельзя совмещать с фактами')
    if a.demo or a.left is not None or a.right is not None:
        left, right = (bits(128), bits(128)) if a.demo else (a.left or '', a.right or '')
        print(json.dumps({**evaluate(a.mode, left, right), 'source': 'synthetic' if a.demo else 'observed'}, ensure_ascii=False))
        return
    mode = a.mode
    h = bits(256)
    print('ART/TIME — экспериментальный генератор. История искусственная.')
    print('1 — прошлое, 2 — настоящее, 3 — будущее; Enter — ответ; q — выход.')
    while True:
        try: command = input(f'[{mode}] > ').strip().lower()
        except (EOFError, KeyboardInterrupt): break
        if command in ('q','exit'): break
        if command in ('1','2','3'):
            mode = MODES[int(command)-1]; continue
        if command: continue
        print(evaluate(mode,h[:128],h[128:])['answer'])
        h = h[1:] + bits(1)

if __name__ == '__main__':
    main()

```
