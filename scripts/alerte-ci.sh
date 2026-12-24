#!/usr/bin/env bash
# Ouvre une issue quand `feature/dev` est bloquée (#1142) : barrage rouge,
# campagne rouge, ou tête sans image depuis 24 h.
#
# Une seule alerte à la fois : tant que l'issue est ouverte, un nouvel échec
# n'en ouvre pas d'autre. Une personne la ferme.
#
# Le dépôt est public : l'issue porte le nom du contrôle, le commit et le lien
# du run. Aucun journal n'est lu.
#
# Limite : la révision réellement servie n'est pas lisible d'ici. Le script juge
# la dernière révision dont les images ont été construites.
#
# Appelé par .github/workflows/alerte-ci.yml.
set -euo pipefail

DEPOT="${GITHUB_REPOSITORY:?dépôt absent}"
BRANCHE=feature/dev
ETIQUETTE=alerte-ci
DELAI_H=24

runs() { # workflow, filtre de statut, champs
  gh api "repos/$DEPOT/actions/workflows/$1/runs?branch=$BRANCHE&status=$2&per_page=1" \
    --jq ".workflow_runs[0] // empty | $3"
}

raisons=()
juger() { # titre, workflow
  local ligne verdict commit lien
  ligne=$(runs "$2" completed '"\(.conclusion) \(.head_sha) \(.html_url)"')
  [ -n "$ligne" ] || return 0
  read -r verdict commit lien <<<"$ligne"
  case "$verdict" in success | cancelled | skipped) return 0 ;; esac
  if ! [[ "$verdict" =~ ^[a-z_]+$ && "$commit" =~ ^[0-9a-f]{7,40}$ &&
    "$lien" == "https://github.com/$DEPOT/actions/runs/"* ]]; then
    echo "$2 : réponse inattendue de GitHub, rien n'est publié" >&2
    exit 1
  fi
  raisons+=("- $1 : $verdict sur ${commit:0:7}, $lien")
}

juger "Barrage" vps-feature-dev.yml
juger "Campagne complète" ci.yml

tete=$(gh api "repos/$DEPOT/commits/$BRANCHE" --jq '"\(.sha) \(.commit.committer.date)"')
read -r commit date <<<"$tete"
construit=$(runs vps-feature-dev.yml success .head_sha)
age_h=$((($(date +%s) - $(date -d "$date" +%s)) / 3600))
if [ "$commit" != "$construit" ] && [ "$age_h" -ge "$DELAI_H" ]; then
  raisons+=("- Aucune image pour la tête ${commit:0:7} depuis plus de $DELAI_H h")
fi

if [ "${#raisons[@]}" = 0 ]; then
  echo "$BRANCHE : rien à signaler"
  exit 0
fi
printf '%s\n' "${raisons[@]}"

ouvertes=$(gh issue list --repo "$DEPOT" --label "$ETIQUETTE" --state open --json number --jq length)
if [ "$ouvertes" != 0 ]; then
  echo "Une alerte est déjà ouverte : pas de seconde"
  exit 0
fi

gh label create "$ETIQUETTE" --repo "$DEPOT" --color B60205 --force \
  --description "Ouverte par alerte-ci.yml : feature/dev est bloquée"
gh issue create --repo "$DEPOT" --label "$ETIQUETTE" --assignee "${DEPOT%%/*}" \
  --title "ci: feature/dev est bloquée" \
  --body "$(printf '%s\n' "${raisons[@]}" "" "Tant que cette issue est ouverte, aucun autre échec n'en ouvre une nouvelle. À fermer une fois la branche verte.")"
