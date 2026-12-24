#!/usr/bin/env bash
# La politique de divulgation tient ses promesses (EXP-11).
#
# Usage : bash scripts/check-divulgation.sh [dossier]
#
# Une personne qui trouve une faille n'a que SECURITY.md pour savoir à qui
# écrire et quoi attendre. Une adresse qui change d'un document à l'autre, une
# version qui n'existe pas ou un canal public l'envoient au mauvais endroit.
set -euo pipefail
cd "${1:-$(dirname "${BASH_SOURCE[0]}")/..}"
PLAN=docs/maury/release-0.1.0/plan-vulnerabilites.md
CANAL=security/advisories/new
ecarts=0
ko() {
  echo "🔴 $*" >&2
  ecarts=$((ecarts + 1))
}

grep -qF "$CANAL" SECURITY.md || ko "SECURITY.md ne donne pas le signalement privé GitHub"
grep -qF "$CANAL" .github/ISSUE_TEMPLATE/config.yml || ko "le choix d'issue ne renvoie pas au signalement privé"
grep -qi 'not.*public GitHub issue' SECURITY.md || ko "SECURITY.md n'écarte pas l'issue publique"

# Une version annoncée renvoie à sa publication, sinon elle n'existe pas.
versions="$(awk '/^## Supported Versions/ { d = 1; next } /^## / { d = 0 } d && /^\|[^|]*[0-9]+\.[0-9x]/ && !/releases\/tag\// ' SECURITY.md)"
[[ -z "$versions" ]] || ko "version annoncée sans publication : $versions"

# Une seule adresse de repli, la même partout où l'on parle de faille.
adresses="$(grep -hoE '(abuse|security)@koprogo\.[a-z]+' SECURITY.md "$PLAN" docs/GDPR_INCIDENT_RESPONSE.rst .github/DISCUSSIONS_WELCOME.md | sort -u)"
[[ "$(wc -l <<<"$adresses")" -eq 1 && -n "$adresses" ]] || ko "adresses de signalement divergentes : ${adresses//$'\n'/, }"

# Un avis trié porte une sévérité, une échéance et un responsable ; le
# responsable a un suppléant, faute de quoi son absence arrête tout.
for champ in Sévérité Échéance Responsable Suppléant; do
  grep -qE "^\| $champ \|" "$PLAN" || ko "la fiche de tri n'a pas de ligne « $champ »"
done

# Les délais publics sont ceux du plan.
for couple in "5 working days|5 jours ouvrés" "90 days|90 jours" "7 days|7 jours" "30 days|30 jours"; do
  grep -qF "${couple%|*}" SECURITY.md && grep -qF "${couple#*|}" "$PLAN" || ko "délai « ${couple#*|} » absent de SECURITY.md ou du plan"
done

[[ $ecarts -eq 0 ]] || exit 1
echo "politique de divulgation : cohérente."
