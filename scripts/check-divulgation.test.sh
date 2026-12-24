#!/usr/bin/env bash
# Témoin de check-divulgation.sh (EXP-11) : les vrais fichiers, puis chaque
# promesse cassée une à une.
set -uo pipefail
RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
FICHIERS=(SECURITY.md .github/ISSUE_TEMPLATE/config.yml .github/DISCUSSIONS_WELCOME.md
  docs/GDPR_INCIDENT_RESPONSE.rst docs/maury/release-0.1.0/plan-vulnerabilites.md)
echecs=0
juger() { # attendu titre [fichier motif-sed]
  local rendu=vert
  rm -rf "$BAC/d" && mkdir -p "$BAC/d"
  (cd "$RACINE" && cp --parents "${FICHIERS[@]}" "$BAC/d/")
  if [ $# -gt 2 ]; then
    sed -i -E "$4" "$BAC/d/$3"
    cmp -s "$RACINE/$3" "$BAC/d/$3" && rendu="motif sans effet"
  fi
  [ "$rendu" = vert ] && { bash "$RACINE/scripts/check-divulgation.sh" "$BAC/d" >"$BAC/s" 2>&1 || rendu=rouge; }
  if [ "$rendu" = "$1" ]; then echo "ok   $2"; else
    echo "KO   $2 ($rendu)"
    cat "$BAC/s" 2>/dev/null
    echecs=$((echecs + 1))
  fi
}
PLAN=docs/maury/release-0.1.0/plan-vulnerabilites.md
juger vert "@happy la politique du dépôt"
juger rouge "@negative une version jamais publiée" SECURITY.md 's/^## Supported Versions/&\n\n| 0.1.x | yes |/'
juger vert "@edge une version publiée est admise" SECURITY.md 's~^## Supported Versions~&\n\n| [0.1.0](https://github.com/gilmry/koprogo/releases/tag/v0.1.0) | yes |~'
juger rouge "@negative un délai promis et absent du plan" "$PLAN" 's/5 jours ouvrés/5 jours/'
juger rouge "@edge aucun suppléant prévu" "$PLAN" '/^\| Suppléant \|/d'
juger rouge "@negative un avis sans échéance" "$PLAN" '/^\| Échéance \|/d'
juger rouge "@security une seconde adresse" docs/GDPR_INCIDENT_RESPONSE.rst 's/abuse@koprogo/security@koprogo/'
juger rouge "@security plus de canal privé" SECURITY.md 's#security/advisories/new#issues/new#'
juger rouge "@security le choix d'issue n'y mène plus" .github/ISSUE_TEMPLATE/config.yml 's#security/advisories/new#issues/new#'
exit $((echecs > 0))
