#!/usr/bin/env bash
# Témoin de `playwright.sh` et de `make ci` (#1048) : un échec Playwright
# rougit, et le navigateur atteint l'API publiée sur l'hôte. Docker est feint.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
mkdir -p "$BAC/bin" "$BAC/depot/harness"
export APPELS="$BAC/appels"

cat >"$BAC/bin/docker" <<'FAUX'
#!/usr/bin/env bash
[ "$1 $2" = "volume inspect" ] && exit 1
if [[ "$*" == *"playwright test"* ]]; then
  printf '%s\n' "$@" >"$APPELS"
  exit "${CODE:-0}"
fi
FAUX
chmod +x "$BAC/bin/docker"

echecs=0
constat() { # titre, code attendu, code obtenu
  if [ "$2" = "$3" ]; then
    echo "ok   $1"
  else
    echo "KO   $1 (attendu $2, obtenu $3)"
    sed 's/^/       /' "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}

gate() { env PATH="$BAC/bin:$PATH" "$@" bash harness/playwright.sh >"$BAC/sortie" 2>&1; }

gate CODE=0
constat "@happy campagne verte : vert" 0 $?
grep -qx host "$APPELS" && grep -qx PLAYWRIGHT_BASE_URL=http://localhost:8090 "$APPELS" &&
  grep -qx PLAYWRIGHT_API_BASE=http://localhost:8090/api/v1 "$APPELS"
constat "@edge le navigateur est sur le réseau de l'hôte, face à la recette" 0 $?
gate CODE=7
constat "@negative campagne rouge : le gate rend son code" 7 $?
gate RECETTE=http://localhost
constat "@security le port 80, celui de la démo, est refusé" 1 $?

# `make ci` joué pour de vrai, sur des gates feints.
cp Makefile "$BAC/depot/"
cp -r scripts "$BAC/depot/scripts"
printf '#!/bin/sh\necho id-stable\n' >"$BAC/bin/empreinte"
chmod +x "$BAC/bin/empreinte"
fabrique() { # code de ci.sh, code de playwright.sh
  echo "exit $1" >"$BAC/depot/harness/ci.sh"
  echo "exit $2" >"$BAC/depot/harness/playwright.sh"
  env PATH="$BAC/bin:$PATH" KOPROGO_E2E_BACKEND_EXEC="$BAC/bin/empreinte" \
    make -C "$BAC/depot" ci >"$BAC/sortie" 2>&1
}
fabrique 0 0
constat "@happy make ci : tout vert" 0 $?
fabrique 0 1
constat "@negative make ci : Playwright rouge" 2 $?
fabrique 1 0
constat "@negative make ci : commande unique rouge" 2 $?

[ "$echecs" = 0 ]
