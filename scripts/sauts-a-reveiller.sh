#!/usr/bin/env bash
# Signale les tests sautés dont l'issue est fermée (#427) : le défaut est
# corrigé, le test peut être réveillé.
#
# Un avertissement, jamais un rouge : fermer une issue ne change aucun commit.
# Un état illisible, lui, fait échouer le relevé.
#
# La forme des citations est imposée par garde-skips-e2e.test.ts et
# garde_skips_justifies.rs. Appelé par .github/workflows/campagne-nocturne.yml.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

DEPOT="${GITHUB_REPOSITORY:?dépôt absent}"
RECETTES="${RECETTES:-frontend/tests/e2e backend/tests/features}"

# shellcheck disable=SC2086 # deux dossiers, séparés par une espace
citations=$(grep -rnoE "(// (Skip|Fixme) |# raison: |[\"'\`])#[0-9]+ : " $RECETTES) || {
  [ $? = 1 ] || exit 1
  echo "Aucun test sauté ne cite d'issue"
  exit 0
}

fermees=0
for issue in $(grep -oE '#[0-9]+ : $' <<<"$citations" | tr -d '#: ' | sort -nu); do
  etat=$(gh api "repos/$DEPOT/issues/$issue" --jq .state)
  case "$etat" in
  open) ;;
  closed)
    fermees=$((fermees + 1))
    while IFS=: read -r fichier ligne _; do
      echo "::warning file=$fichier,line=$ligne::#$issue est fermée : réveiller ce test"
    done < <(grep -F "#$issue : " <<<"$citations")
    ;;
  *)
    echo "#$issue : état illisible « $etat »" >&2
    exit 1
    ;;
  esac
done
echo "$fermees issue(s) fermée(s) citée(s) par un test sauté"
