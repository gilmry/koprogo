#!/usr/bin/env bash
# Tous les gates, en local comme en CI. Il faut bash, git et Docker, rien d'autre.
# Les gates ne dépendent pas l'un de l'autre : ils tournent ensemble.
# Sortie 0 : tout gate obligatoire est vert. Tout autre code : rouge.
# `maquette` seul peut rendre 3 : rouge, pas encore obligatoire. La dernière ligne le dit alors, et ne dit pas « tous ».
set -uo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
journaux="$(mktemp -d)"
trap 'rm -rf "$journaux"' EXIT

gates=(secrets conception maquette)
declare -A pids
for gate in "${gates[@]}"; do
  bash "$ici/$gate.sh" >"$journaux/$gate" 2>&1 &
  pids[$gate]=$!
done

rouges=()
facultatifs=()
for gate in "${gates[@]}"; do
  code=0
  wait "${pids[$gate]}" || code=$?
  if [[ $gate == maquette && $code == 3 ]]; then
    facultatifs+=("$gate")
  elif ((code)); then
    rouges+=("$gate")
  fi
  echo "── $gate"
  cat "$journaux/$gate"
done

if ((${#rouges[@]})); then
  echo "ROUGE : ${rouges[*]}" >&2
  exit 1
fi
if ((${#facultatifs[@]})); then
  echo "gates obligatoires : vert. ROUGE, pas encore obligatoire : ${facultatifs[*]}"
  exit 0
fi
echo "tous les gates : vert"
