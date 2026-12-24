#!/usr/bin/env bash
# La commande unique : dit si ce commit est bon. Tous les gates bloquants
# d'AGENTS.md, du plus rapide au plus long ; le premier rouge arrête tout.
#
# Usage : bash harness/ci.sh        (hôte : bash, git, Docker)
set -euo pipefail
RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

jouer() {
  local nom code=0
  nom="$(basename "$1" .sh)"
  echo ""
  echo "▶ $nom"
  bash "$RACINE/$1" || code=$?
  if [[ $code -ne 0 ]]; then
    echo "🔴 $nom (code $code). Rejouer seul : bash $1. Les gates suivants n'ont pas été joués." >&2
    exit "$code"
  fi
}

jouer harness/secrets.sh
jouer harness/statique.sh
jouer harness/format.sh
jouer harness/sbom.sh
jouer harness/gardes.sh
jouer harness/migrations.sh
jouer harness/audit.sh
jouer harness/lint.sh
jouer harness/unit.sh
jouer harness/contrat.sh
jouer harness/frontend.sh

# Un vert se rattache à un commit. Un arbre modifié n'en est pas un.
commit="hors git"
if git -C "$RACINE" rev-parse HEAD >/dev/null 2>&1; then
  commit="$(git -C "$RACINE" rev-parse --short HEAD)"
fi
if [[ -n "$(git -C "$RACINE" status --porcelain 2>/dev/null)" ]]; then
  commit="$commit, arbre modifié"
fi
echo ""
echo "🟢 tous les gates bloquants sont verts ($commit)."
