#!/usr/bin/env bash
# Gate `playwright` : le projet chromium contre la pile de recette, déjà
# démarrée (`make dev`). Hors `ci.sh`, il exige cette pile ; `make ci` le joue.
#
# Le navigateur est sur le réseau de l'HÔTE. Les écrans appellent l'API sur le
# port publié de la recette : depuis le conteneur du frontend, rien n'y répond,
# et tout parcours passant par un écran échouait (#1048).
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

RECETTE="${RECETTE:-http://localhost:8090}"
# La campagne écrit ; le port 80 est celui de la démo (ADR 0050, #872).
if [[ ! "$RECETTE" =~ ^http://localhost:[0-9]+$ || "$RECETTE" == *:80 ]]; then
  rouge "RECETTE=$RECETTE : attendu http://localhost:<port>, hors 80"
fi

MONTAGES=(--network host
  -e "PLAYWRIGHT_BASE_URL=$RECETTE" -e "PLAYWRIGHT_API_BASE=$RECETTE/api/v1")
navigateur 'npx playwright test --project=chromium'
