#!/usr/bin/env bash
# Régénère docs/api/openapi.json depuis la source Rust. Le fichier suivi n'est
# remplacé que par un contrat complet ; un échec le laisse intact et montre la
# sortie de cargo (#1093).
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

CONTRAT="$RACINE/docs/api/openapi.json"
NEUF="$(mktemp)"
trap 'rm -f "$NEUF"' EXIT

rust 'cargo run --quiet --locked --bin export_openapi' >"$NEUF" ||
  rouge "export en échec, voir l'erreur ci-dessus ; openapi.json est inchangé"
python3 -c 'import json, sys; sys.exit(not json.load(sys.stdin)["paths"])' <"$NEUF" ||
  rouge "export en échec, contrat invalide ou sans route ; openapi.json est inchangé"

# Le remplacement est un renommage dans le même dossier : jamais à moitié fait.
install -m 644 "$NEUF" "$CONTRAT.neuf"
mv "$CONTRAT.neuf" "$CONTRAT"
echo "🟢 docs/api/openapi.json écrit ($(wc -c <"$CONTRAT") octets)"
