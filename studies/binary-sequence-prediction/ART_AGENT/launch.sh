#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 agent.py --self-test
if [[ $# -gt 0 ]]; then
  if [[ ! -f "$1" ]]; then echo "Нет файла: $1" >&2; exit 1; fi
  # Immutable snapshot: avoid silently replacing observations or mixing semantics.
  if ! python3 agent.py list | python3 -c 'import json,sys;sys.exit(0 if any(x["id"]=="binary_archive" for x in json.load(sys.stdin)) else 1)'; then
    python3 agent.py add binary_archive "$1" --description 'Следующий бит зарегистрированного бинарного ряда равен 1 (1=да, 0=нет); индексы с 1.' --source 'Локальный пользовательский файл; семантика чётности не подтверждена'
  else
    echo 'Ряд binary_archive уже зарегистрирован; сохранена исходная версия.'
  fi
fi
if ! python3 -c 'from agent import api; print("Модель:", api("http://127.0.0.1:8080","/v1/models")["data"][0]["id"])'; then
  echo 'Не найден локальный llama-server на 127.0.0.1:8080. Ядро работает; запусти существующий сервер и повтори запуск.' >&2
  exit 1
fi
exec python3 agent.py chat
