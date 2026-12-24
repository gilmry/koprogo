#!/usr/bin/env bash
# Lance la CI complète, campagne e2e comprise, sur la tête de `feature/dev`
# (#940). Le run porte ce commit : son verdict ne peut pas se lire pour un
# autre. Un commit déjà joué n'est pas rejoué.
#
# Appelé par .github/workflows/campagne-nocturne.yml.
set -euo pipefail

DEPOT="${GITHUB_REPOSITORY:?dépôt absent}"
BRANCHE=feature/dev

tete=$(gh api "repos/$DEPOT/commits/$BRANCHE" --jq .sha)

# Un run annulé n'a pas rendu de verdict : il ne compte pas.
deja=$(gh api "repos/$DEPOT/actions/workflows/ci.yml/runs?head_sha=$tete&per_page=100" \
  --jq '[.workflow_runs[] | select(.conclusion != "cancelled")] | length')

case "$deja" in
0) ;;
'' | *[!0-9]*)
  echo "Historique des runs illisible : « $deja »" >&2
  exit 1
  ;;
*)
  echo "${tete:0:7} : déjà joué, rien de neuf à éprouver"
  exit 0
  ;;
esac

gh workflow run ci.yml --repo "$DEPOT" --ref "$BRANCHE"
echo "${tete:0:7} : campagne lancée"
