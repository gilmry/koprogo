#!/usr/bin/env bash
# Joue `harness/ci.sh` sur un commit, pas sur l'arbre de travail (#1039).
#
# Le commit est extrait dans un arbre réservé, sous le dossier git commun : ni
# les modifications en cours, ni la branche d'un worktree voisin n'y entrent.
# Une seule vérification à la fois : deux compilations épuisent la mémoire.
#
# Un vert laisse une preuve, attachée à ce SHA : repousser après une coupure ne
# rejoue rien (#1144). Elle vaut un jour, car l'audit dépend des avis du moment.
# Sa signature écarte une preuve écrite ou copiée à la main. Elle n'arrête pas
# quelqu'un qui lit la clé sur sa propre machine : la CI reste le juge.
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

dossier="$commun/koprogo-verif"
arbre="$dossier/arbre"
cle="$dossier/cle"
preuve="$dossier/preuves/$sha"
mkdir -p "$dossier/preuves"

signer() { # date
  printf '%s %s %s' "$(cat "$cle")" "$sha" "$1" | sha256sum | cut -d' ' -f1
}
deja_prouve() { # vrai si ce commit porte une preuve signée de moins d'un jour
  local date signature age
  [ -s "$cle" ] && [ -s "$preuve" ] || return 1
  read -r date signature <"$preuve"
  [[ "$date" =~ ^[0-9]{1,12}$ ]] && [ "$signature" = "$(signer "$date")" ] || return 1
  age=$(($(date +%s) - date))
  [ "$age" -ge 0 ] && [ "$age" -lt 86400 ] || return 1
  echo "🟢 ${sha:0:9} est déjà vérifié, il y a $((age / 60)) min."
}
verrouiller() {
  exec 9>"$dossier/verrou"
  if ! flock -n 9; then
    echo "⏳ Une autre vérification est en cours, la vôtre suit."
    flock 9
  fi
}
extraire() {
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
}
prouver() {
  local maintenant
  if [ ! -s "$cle" ]; then
    (umask 077 && head -c 32 /dev/urandom | sha256sum | cut -d' ' -f1 >"$cle")
  fi
  maintenant="$(date +%s)"
  echo "$maintenant $(signer "$maintenant")" >"$preuve"
}

if ! deja_prouve; then
  verrouiller
  # Pendant l'attente, le même commit a pu être vérifié par un autre push.
  if ! deja_prouve; then
    extraire
    echo "🔎 Vérification de ${sha:0:9}"
    bash "$arbre/harness/ci.sh" 9>&-
    prouver
  fi
fi
