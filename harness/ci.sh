#!/usr/bin/env bash
# Tous les gates, en local comme en CI. Il faut bash, git et Docker, rien d'autre.
# Les gates ne dépendent pas l'un de l'autre : ils tournent ensemble.
# Sortie 0 : vert. Tout autre code : rouge.
set -uo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
journaux="$(mktemp -d)"
trap 'rm -rf "$journaux"' EXIT

gates=(secrets conception)
declare -A pids
for gate in "${gates[@]}"; do
  bash "$ici/$gate.sh" >"$journaux/$gate" 2>&1 &
  pids[$gate]=$!
done

rouges=()
for gate in "${gates[@]}"; do
  wait "${pids[$gate]}" || rouges+=("$gate")
  echo "── $gate"
  cat "$journaux/$gate"
done

if ((${#rouges[@]})); then
  echo "ROUGE : ${rouges[*]}" >&2
  exit 1
fi
echo "tous les gates : vert"
