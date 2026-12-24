#!/usr/bin/env bash
# Le registre RELEASE.md dit une seule prochaine étape, et le pilote peut
# l'exécuter sans demander (#999).
#
# Usage : bash scripts/check-registre.sh [registre]
set -euo pipefail
registre="${1:-$(dirname "${BASH_SOURCE[0]}")/../RELEASE.md}"
ecarts=0
ecart() {
  echo "🔴 $registre : $1" >&2
  ecarts=$((ecarts + 1))
}
compter() { grep -cE "$1" "$registre" || test $? -eq 1; }
section() { # titre : le corps, jusqu'au titre de même rang
  awk -v t="## $1" '$0 == t {dedans = 1; next} /^## / {dedans = 0} dedans' "$registre"
}

[ "$(compter '^- \*\*Dernière mise à jour\*\*')" = 1 ] ||
  ecart "une seule ligne « Dernière mise à jour » ; les anciennes vont au journal"
[ "$(compter '^## Prochaine étape$')" = 1 ] || ecart "une seule section « Prochaine étape »"
[ "$(compter '^- \*\*Prochaine action\*\*')" = 0 ] ||
  ecart "« Prochaine action » concurrence la section « Prochaine étape »"

etape="$(section 'Prochaine étape')"
champ() { sed -nE "s/^- \*\*$1\*\* : (.+)$/\1/p" <<<"$etape"; }
for nom in Étape Phase 'Finie quand' 'Point irréversible' 'Dernière étape conclue'; do
  [ "$(champ "$nom" | grep -c .)" = 1 ] || ecart "« Prochaine étape » : le champ « $nom » manque ou se répète"
done
# Une étape ne se conclut que sur des gates verts, et un vert a un commit.
grep -qE '🟢.*`[0-9a-f]{8,40}`' <<<"$(champ 'Dernière étape conclue')" ||
  ecart "la dernière étape conclue ne cite pas de gate vert et son commit"
# Merge, déploiement, tag, fermeture : jamais sans une décision datée du PO.
grep -qE '^(non|oui, accordé par le PO le [0-9]{4}-[0-9]{2}-[0-9]{2})' <<<"$(champ 'Point irréversible')" ||
  ecart "« Point irréversible » vaut « non » ou « oui, accordé par le PO le AAAA-MM-JJ »"

# Autant de décisions ouvertes que nécessaire, chacune prête à être tranchée.
while IFS='|' read -r _ numero question options conseil _; do
  [[ "$numero" =~ ^\ *D[0-9]+\ *$ ]] || continue
  for colonne in "$question" "$options" "$conseil"; do
    [ -n "${colonne// /}" ] || ecart "décision${numero}incomplète : question, options, recommandation"
  done
done < <(section 'Décisions attendues du PO')
[ "$(compter '^## Décisions attendues du PO$')" = 1 ] || ecart "une seule section « Décisions attendues du PO »"

[ "$ecarts" = 0 ]
