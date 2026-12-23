#!/usr/bin/env bash
# Témoin de check-openapi-coverage.sh (#1149) : le cliquet refuse une route de
# trop. Joué sur des dossiers de handlers fabriqués, jamais sur le dépôt.
#
# Usage : bash scripts/check-openapi-coverage.test.sh
set -uo pipefail

GARDE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check-openapi-coverage.sh"
PLAFOND="$(grep -oE '^BASELINE=[0-9]+' "$GARDE" | cut -d= -f2)"
ATELIER="$(mktemp -d "${TMPDIR:-/tmp}/openapi-coverage-test.XXXXXX")"
trap 'rm -rf "$ATELIER"' EXIT
ECHECS=0

# Un fichier de handlers à $2 routes nues, plus les lignes de $3.
handlers() {
  mkdir -p "$ATELIER/$1"
  {
    for ((i = 0; i < $2; i++)); do
      printf '#[get("/r%d")]\npub async fn r%d() {}\n' "$i" "$i"
    done
    printf '%b' "${3:-}"
  } >"$ATELIER/$1/essai.rs"
}

attendre() { # libellé, code attendu, dossier, texte attendu
  local sortie code
  sortie="$(bash "$GARDE" "$ATELIER/$3" 2>&1)"
  code=$?
  if [[ $code -eq $2 ]] && grep -qF -- "$4" <<<"$sortie"; then
    echo "ok   $1"
  else
    echo "FAIL $1 : code $code, attendu $2, texte attendu « $4 »"
    ECHECS=$((ECHECS + 1))
  fi
}

handlers sous $((PLAFOND - 1))
attendre "@happy la dette baisse : accepté, et l'écart est dit" 0 sous "Abaissez BASELINE"

handlers dessus $((PLAFOND + 1))
attendre "@negative une route nue de trop : refusé" 1 dessus "1 route(s) ont été ajoutées"

handlers pile "$PLAFOND"
attendre "@edge plafond atteint exactement : accepté" 0 pile "Aucune nouvelle route"

handlers longue "$PLAFOND" '#[utoipa::path(\n    get,\n\n\n\n\n\n\n\n\n\n\n\n\n)]\n#[get("/x")]\nfn x() {}\n'
attendre "@edge une annotation longue compte pour sa route" 0 longue "Aucune nouvelle route"

handlers inconnue "$PLAFOND" '#[utoipa::path(get)]\n#[get("/x")]\npub async fn route_jamais_enregistree() {}\n'
attendre "@security annotée mais absente de openapi.rs : refusé et nommé" 1 inconnue "essai::route_jamais_enregistree"

mkdir "$ATELIER/vide"
printf '// aucune route\n' >"$ATELIER/vide/essai.rs"
attendre "@security zéro route lue n'est pas un succès" 2 vide "analyse invalide"

[[ $ECHECS -eq 0 ]]
