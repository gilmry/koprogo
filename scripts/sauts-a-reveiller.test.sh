#!/usr/bin/env bash
# Témoin de sauts-a-reveiller.sh (#427), sur un faux `gh`.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
mkdir "$BAC/recettes" "$BAC/vide"

cat >"$BAC/gh" <<'FAUX'
#!/usr/bin/env bash
case "$2" in
repos/x/y/issues/10) echo open ;;
repos/x/y/issues/20 | repos/x/y/issues/200) echo closed ;;
repos/x/y/issues/300) echo '' ;;
*) echo "appel imprévu : $*" >&2; exit 9 ;;
esac
FAUX
chmod +x "$BAC/gh"

echecs=0
cas() { # titre, code attendu, avertissements attendus, dossier
  local titre=$1 code=$2 attendus=$3 rc vu
  env PATH="$BAC:$PATH" GITHUB_REPOSITORY=x/y RECETTES="$4" \
    bash scripts/sauts-a-reveiller.sh >"$BAC/sortie" 2>&1
  rc=$?
  vu=$(grep -c '^::warning file=.*,line=[0-9]*::#' "$BAC/sortie")
  if [ "$rc" = "$code" ] && [ "$vu" = "$attendus" ]; then
    echo "ok   $titre"
  else
    echo "KO   $titre (code $rc, avertissements $vu)"
    sed 's/^/       /' "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}

cas "@edge aucun saut" 0 0 "$BAC/vide"
echo '  // Skip #10 : la page redirige' >"$BAC/recettes/a.spec.ts"
echo '  // Skip A4 : module désactivé' >"$BAC/recettes/b.spec.ts"
cas "@happy issue ouverte ou module désactivé : rien à dire" 0 0 "$BAC/recettes"
echo '  # raison: #20 : route absente' >"$BAC/recettes/c.feature"
echo 'test.skip(true, "#20 : route absente");' >"$BAC/recettes/d.spec.ts"
cas "@edge issue fermée : signalée partout, sans rougir" 0 2 "$BAC/recettes"
echo '  // Fixme #200 : autre cause' >"$BAC/recettes/e.spec.ts"
cas "@edge #20 et #200 ne se confondent pas" 0 3 "$BAC/recettes"
echo '  // Skip #300 : état illisible' >"$BAC/recettes/f.spec.ts"
cas "@negative état illisible : rouge" 1 3 "$BAC/recettes"
echo '  // Skip #400 : GitHub refuse' >"$BAC/recettes/f.spec.ts"
cas "@negative GitHub injoignable : rouge" 9 3 "$BAC/recettes"
cas "@negative dossier absent : rouge" 1 0 "$BAC/absent"

[ "$echecs" = 0 ]
