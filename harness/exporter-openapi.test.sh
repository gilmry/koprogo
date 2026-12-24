#!/usr/bin/env bash
# Témoin de `make openapi-export` (#1093) : un export raté laisse le contrat
# suivi par git intact et montre sa cause. Docker est feint.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
mkdir -p "$BAC/bin" "$BAC/depot/docs/api" "$BAC/depot/backend"
cp Makefile "$BAC/depot/"
cp -r harness "$BAC/depot/harness"
CONTRAT="$BAC/depot/docs/api/openapi.json"

# Rend sur sa sortie ce que `cargo run --bin export_openapi` aurait rendu.
cat >"$BAC/bin/docker" <<'FAUX'
#!/usr/bin/env bash
[ "$1 $2" = "volume inspect" ] && exit 1
if [[ "$*" == *export_openapi* ]]; then
  printf '%s' "$SORTIE"
  echo "erreur de cargo" >&2
  exit "$CODE"
fi
FAUX
chmod +x "$BAC/bin/docker"

echecs=0
cas() { # titre, code attendu, contrat attendu, texte attendu, cible, CODE, SORTIE
  echo '{"ancien":1}' >"$CONTRAT"
  env PATH="$BAC/bin:$PATH" CODE="$6" SORTIE="$7" \
    make -C "$BAC/depot" "$5" >"$BAC/sortie" 2>&1
  local code=$?
  if [ "$code" = "$2" ] && [ "$(cat "$CONTRAT")" = "$3" ] && grep -qF "$4" "$BAC/sortie" &&
    [ "$(ls -A "$BAC/depot/docs/api")" = openapi.json ]; then
    echo "ok   $1"
  else
    echo "KO   $1 (code $code, contrat « $(cat "$CONTRAT") »)"
    sed 's/^/       /' "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}
ANCIEN='{"ancien":1}'
NEUF='{"openapi":"3.1.0","paths":{"/x":{}}}'

for cible in openapi-export openapi-export-conteneur; do
  cas "@happy $cible : le contrat est remplacé" 0 "$NEUF" "openapi.json écrit" $cible 0 "$NEUF"
  cas "@negative $cible : compilation ratée" 2 "$ANCIEN" "export en échec" $cible 101 ""
  cas "@negative $cible : la cause est affichée" 2 "$ANCIEN" "erreur de cargo" $cible 101 ""
  cas "@edge $cible : JSON tronqué" 2 "$ANCIEN" "export en échec" $cible 0 '{"openapi":"3.1.0","pa'
  cas "@edge $cible : sortie vide" 2 "$ANCIEN" "export en échec" $cible 0 ""
  cas "@security $cible : contrat sans route" 2 "$ANCIEN" "export en échec" $cible 0 '{"openapi":"3.1.0","paths":{}}'
done
for cible in openapi-check openapi-check-conteneur; do
  cas "@negative $cible : export raté, pas une dérive" 2 "$ANCIEN" "export en échec" $cible 101 ""
done

[ "$echecs" = 0 ]
