#!/usr/bin/env bash
# Gate `contrat` : source Rust → openapi.json → types TypeScript → écrans.
# Compare sans rien réécrire dans l'arbre.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

NEUF="$(mktemp)"
trap 'rm -f "$NEUF"' EXIT
rust 'cargo run --quiet --locked --bin export_openapi' >"$NEUF" ||
  rouge "export en échec, voir l'erreur ci-dessus ; openapi.json n'a pas été comparé"
diff -u "$RACINE/docs/api/openapi.json" "$NEUF" ||
  rouge "docs/api/openapi.json ne suit plus la source Rust : make openapi-export"

node '
  npx openapi-typescript ../docs/api/openapi.json -o /tmp/api.d.ts
  npx prettier --stdin-filepath src/types/api.d.ts </tmp/api.d.ts >/tmp/api.formate.d.ts
  if ! diff -u src/types/api.d.ts /tmp/api.formate.d.ts; then
    echo "src/types/api.d.ts ne suit plus openapi.json : npm run types:generate" >&2
    exit 1
  fi
  npx astro sync
  npx svelte-check --fail-on-warnings
  enums="$(find src/lib/api -maxdepth 1 -name "*.ts" -exec grep -lE "^export enum [A-Z]" {} + | wc -l)"
  if [ "$enums" -gt 5 ]; then
    echo "$enums fichiers de src/lib/api écrivent un enum à la main (5 au plus)" >&2
    exit 1
  fi'
