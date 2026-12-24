#!/usr/bin/env bash
# Reformate chaque fichier d'un dossier vers un autre, avec les outils et les
# réglages du gate `format`. Appelé par le pre-commit.
#
# Usage : formater.sh <avant> <apres>
source "$(dirname "${BASH_SOURCE[0]}")/../commun.sh"

avant="$(cd "$1" && pwd)"
apres="$(cd "$2" && pwd)"
MONTAGES=(-v "$avant:/avant:ro" -v "$apres:/apres")
cp -r "$avant/." "$apres/"

if [ -n "$(find "$avant" -name '*.rs' -print -quit)" ]; then
  rust 'cd /avant
    find . -name "*.rs" -print0 | while IFS= read -r -d "" f; do
      rustfmt --edition 2021 <"$f" >"/apres/$f" || { echo "rustfmt refuse $f" >&2; exit 1; }
    done'
fi

if [ -d "$avant/frontend" ]; then
  node 'cd /avant/frontend
    find . -type f ! -name "*.rs" -print0 | (
      cd /depot/frontend
      while IFS= read -r -d "" f; do
        npx prettier --stdin-filepath "$f" <"/avant/frontend/$f" >"/apres/frontend/$f"
      done
    )'
fi
