#!/usr/bin/env bash
# Gate `gardes` : l'architecture et tous les cliquets `garde_*.rs`.
#
# Ils ne lisent que des fichiers et n'ont aucune dépendance : `rustc` suffit, en
# secondes. Liste trouvée par motif : une garde neuve est jouée dès sa création.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust '
  export CARGO_MANIFEST_DIR="$PWD"
  mkdir -p /cache/gardes
  total=0
  rouges=""
  for source in tests/architecture.rs tests/garde_*.rs; do
    nom="$(basename "$source" .rs)"
    total=$((total + 1))
    if rustc --edition 2021 --test -o "/cache/gardes/$nom" "$source" &&
      "/cache/gardes/$nom" --quiet >"/cache/gardes/$nom.txt" 2>&1; then
      echo "ok   $nom"
    else
      echo "FAIL $nom"
      if [ -f "/cache/gardes/$nom.txt" ]; then cat "/cache/gardes/$nom.txt"; fi
      rouges="$rouges $nom"
    fi
  done
  echo "$total gardes"
  if [ -n "$rouges" ]; then echo "rouges :$rouges" >&2; exit 1; fi'

rust 'python3 /depot/harness/mutants.py --racine /depot --ancres'
