#!/usr/bin/env bash
# Témoin de check-registre.sh (#999).
set -uo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
echecs=0
cat >"$BAC/sain.md" <<'M'
- **Dernière mise à jour** : 2026-12-24
## Prochaine étape
- **Étape** : #1, écrire a
- **Phase** : C
- **Finie quand** : `bash a.sh` rend 0
- **Point irréversible** : non
- **Dernière étape conclue** : #0, gates 🟢 sur `0123abcd`
## Décisions attendues du PO
| N° | Question | Options | Recommandation |
|---|---|---|---|
| D1 | a ? | b, c | b |
| D2 | d ? | e, f | e |
## Journal
M
juger() { # attendu titre [motif sed]
  sed -E "${3:-}" "$BAC/sain.md" >"$BAC/r.md"
  local rendu=vert
  bash "$ICI/check-registre.sh" "$BAC/r.md" >"$BAC/sortie" 2>&1 || rendu=rouge
  if [ "$rendu" = "$1" ]; then echo "ok   $2"; else
    echo "KO   $2 ($rendu)"
    cat "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}
juger vert "@happy registre complet"
juger vert "@edge aucune décision ouverte" '/^\| D/d'
juger rouge "@edge une seconde décision sans recommandation" 's/\| e \|$/|  |/'
juger rouge "@negative étape conclue sur un gate rouge" 's/🟢/🔴/'
juger rouge "@negative étape conclue sans commit" 's/ sur `.*`//'
juger rouge "@negative deux dates de mise à jour" '1p'
juger rouge "@negative deux prochaines étapes" 's/^## Journal/## Prochaine étape/'
juger rouge "@negative une « Prochaine action » concurrente" '1a - **Prochaine action** : autre'
juger rouge "@negative étape sans condition de fin" '/Finie quand/d'
juger rouge "@security point irréversible sans accord" 's/(irréversible\*\* : ).*/\1oui/'
juger rouge "@security accord sans date" 's/(irréversible\*\* : ).*/\1oui, accordé par le PO/'
juger vert "@security accord daté" 's/(irréversible\*\* : ).*/\1oui, accordé par le PO le 2026-12-24/'
[ "$echecs" = 0 ]
