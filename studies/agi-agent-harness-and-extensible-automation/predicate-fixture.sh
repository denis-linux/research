#!/usr/bin/env bash
# Synthetic empty-file fixture. No installers are executed.
set -euo pipefail
export LC_ALL=C
sandbox=$(mktemp -d)
trap 'rm -rf -- "$sandbox"' EXIT
shopt -s nullglob
for scenario in empty malformed valid mixed; do
  d="$sandbox/$scenario"; mkdir "$d"
  case "$scenario" in
    malformed) touch "$d/1junk-install-example.sh";;
    valid) touch "$d/1-install-example.sh" "$d/10-install-example.sh" "$d/2-install-example.sh";;
    mixed) touch "$d/1junk-install-example.sh" "$d/2-install-example.sh"; ln -s "$d/2-install-example.sh" "$d/3-install-example.sh";;
  esac
  broad=(); strict=()
  for f in "$d"/[1-9]*-install-*.sh; do
    [[ -f "$f" && ! -L "$f" ]] && broad+=("$f")
  done
  for f in "$d"/*.sh; do
    [[ -f "$f" && ! -L "$f" ]] || continue
    [[ "${f##*/}" =~ ^[1-9][0-9]*-install-.*\.sh$ ]] || continue
    strict+=("$f")
  done
  printf '%s broad=%s strict=%s local_selection_mismatch=%s\n' "$scenario" "${#broad[@]}" "${#strict[@]}" "$(( ${#broad[@]} > 0 && ${#strict[@]} == 0 ))"
  if (( ${#strict[@]} > 0 )); then printf '%s\n' "${strict[@]##*/}" | sort -V | paste -sd ',' -; fi
done
