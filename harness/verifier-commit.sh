#!/usr/bin/env bash
# Joue `harness/ci.sh` sur un commit, pas sur l'arbre de travail (#1039).
#
# Le commit est extrait dans un arbre réservé, sous le dossier git commun : ni
# les modifications en cours, ni la branche d'un worktree voisin n'y entrent.
# Une seule vérification à la fois : deux compilations épuisent la mémoire.
#
# Usage : bash harness/verifier-commit.sh <commit>
set -euo pipefail

sha="$(git rev-parse --verify --quiet "${1:?commit attendu}^{commit}")" || {
  echo "🔴 commit introuvable : $1" >&2
  exit 1
}
commun="$(git rev-parse --path-format=absolute --git-common-dir)"
# Lancé depuis un hook, git impose des variables qui viseraient l'arbre appelant.
unset "${!GIT_@}"

arbre="$commun/koprogo-verif/arbre"
mkdir -p "$commun/koprogo-verif"
exec 9>"$commun/koprogo-verif/verrou"
if ! flock -n 9; then
  echo "⏳ Une autre vérification est en cours, la vôtre suit."
  flock 9
fi

if ! git -C "$arbre" rev-parse --git-dir >/dev/null 2>&1; then
  rm -rf "$arbre"
  git --git-dir="$commun" worktree prune
  git --git-dir="$commun" worktree add --quiet --detach --force "$arbre" "$sha"
fi
git -C "$arbre" checkout --quiet --force --detach "$sha"
git -C "$arbre" clean -ffdxq

if [ "$(git -C "$arbre" rev-parse HEAD)" != "$sha" ] ||
  [ -n "$(git -C "$arbre" status --porcelain)" ]; then
  echo "🔴 l'arbre de vérification ne contient pas exactement ${sha:0:9}" >&2
  exit 1
fi
if [ ! -f "$arbre/harness/ci.sh" ]; then
  echo "🔴 ${sha:0:9} n'a pas harness/ci.sh : fusionnez-y feature/dev" >&2
  exit 1
fi

echo "🔎 Vérification de ${sha:0:9}"
bash "$arbre/harness/ci.sh" 9>&-
