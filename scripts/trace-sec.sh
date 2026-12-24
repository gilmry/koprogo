#!/usr/bin/env bash
# Chaque exigence de sécurité a sa preuve, ou un lot encore ouvert où elle est
# due (RET-03).
#
#   bash scripts/trace-sec.sh             rend un nombre, c'est tout
#   bash scripts/trace-sec.sh --detail    nomme les manques, refusé en CI
#
# Le dépôt et ses journaux de CI sont publics : dire quelle exigence n'est pas
# tenue, c'est dire où frapper.
#
# Les exigences et leur lot : docs/maury/release-0.1.0/architecture.md.
# Les lots clos : ligne « Lots clos » de RELEASE.md.
# Une preuve est un test qui sera joué et qui cite l'exigence :
#   Rust        /// Exigence SEC-001.     juste au-dessus de #[test]
#   BDD         @SEC-001                  sur la ligne d'étiquettes du scénario
#   navigateur  test("… SEC-001 …")
# Elle se cite quand elle tient, jamais pour annoncer un travail.
set -euo pipefail

detail=non
if [[ "${1:-}" == --detail ]]; then
  detail=oui
  shift
fi
if [[ $detail == oui && -n "${CI:-}${GITHUB_ACTIONS:-}" ]]; then
  echo "🔴 --detail est refusé en CI : ses journaux sont publics." >&2
  exit 2
fi
cd "${1:-$(dirname "${BASH_SOURCE[0]}")/..}"

citees() {
  find backend/tests -name '*.rs' -exec awk '
    FNR == 1 { ids = ""; test = 0 }
    /^[[:space:]]*\/\/\// { s = $0; while (match(s, /SEC-[0-9][0-9][0-9]/)) { ids = ids substr(s, RSTART, 7) "\n"; s = substr(s, RSTART + 7) } next }
    /^[[:space:]]*#\[ignore/ { ids = ""; next }
    /^[[:space:]]*#\[([a-z_]+::)?test[](]/ { test = 1; next }
    /^[[:space:]]*#\[/ { next }
    { if (test) printf "%s", ids; ids = ""; test = 0 }' {} +
  find backend/tests -name '*.feature' -exec grep -hE '^[[:space:]]*@' {} + | grep -oE 'SEC-[0-9]{3}\b' || [[ $? -eq 1 ]]
  find frontend/tests -name '*.ts' -exec grep -hE '^[[:space:]]*test\(' {} + | grep -oE 'SEC-[0-9]{3}\b' || [[ $? -eq 1 ]]
}

ecarts="$(awk -F'|' '
  FILENAME == ARGV[1] { citee[$1] = 1; next }
  FILENAME == ARGV[2] {
    if ($0 ~ /^- \*\*Lots clos\*\* : ./) { declares = 1; sub(/.* : /, ""); n = split($0, l, /[^0-9]+/); for (i = 1; i <= n; i++) if (l[i] != "") clos[l[i]] = 1 }
    next
  }
  /^\| SEC-[0-9][0-9][0-9] \|/ {
    id = $2; gsub(/ /, "", id); lot = $5; gsub(/^ +| +$/, "", lot)
    if (id in vue) print id " : numéro employé deux fois"
    vue[id] = 1; total++
    if (id in citee) next
    if (lot !~ /^lot [0-7]$/) { print id " : ni test qui la cite, ni lot avant le tag"; next }
    sub(/lot /, "", lot)
    if (lot in clos) print id " : le lot " lot " est clos sans sa preuve"
  }
  END {
    if (!total) print "aucune exigence lue"
    if (!declares) print "la ligne « Lots clos » manque dans RELEASE.md"
    for (id in citee) if (!(id in vue)) print id " : citée par un test, inconnue du tableau"
    print "total " total + 0
  }' <(citees) RELEASE.md docs/maury/release-0.1.0/architecture.md)"

total="${ecarts##*total }"
ecarts="$(grep -v '^total ' <<<"$ecarts" || [[ $? -eq 1 ]])"
if [[ -n "$ecarts" ]]; then
  [[ $detail == oui ]] && echo "$ecarts" >&2
  echo "🔴 exigences de sécurité : $(wc -l <<<"$ecarts") écart(s) sur $total. Les nommer, en local : bash scripts/trace-sec.sh --detail" >&2
  exit 1
fi
echo "exigences de sécurité : $total suivies, 0 écart."
