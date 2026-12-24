#!/usr/bin/env bash
# Gate `sbom` : la nomenclature des composants (CycloneDX), tirée des verrous.
#
# Usage : bash harness/sbom.sh [fichier de sortie]
#
# Sans argument, le document est vérifié puis jeté. Il doit citer chaque paquet
# des deux verrous : une nomenclature à trous rassure à tort le jour où l'on
# cherche si un composant vulnérable est chez nous. L'image Docker a la sienne
# à faire (EXP-13) : les paquets de Debian n'y sont pas.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"
cd "$RACINE"

# Les paquets que les verrous annoncent, un `type/nom@version` par ligne.
# koprogo-api est le produit lui-même, pas un de ses composants.
attendus() { # Cargo.lock, package-lock.json
  awk -F'"' '/^name = /{ n = $2 } /^version = /{ if (n && n != "koprogo-api") print "cargo/" n "@" $2 }' "$1"
  awk -F'"' '
    /^    "node_modules\// { n = $2; sub(/.*node_modules\//, "", n) }
    /^      "name": /      { if (n) n = $4 }
    /^      "version": /   { if (n) print "npm/" n "@" $4; n = "" }' "$2"
}

cites() { # nomenclature
  grep -oE '"purl": ?"pkg:(cargo|npm)/[^"?]+' "$1" | sed 's/.*"pkg://; s/%40/@/g; s/%2B/+/g'
}

manquants() { # nomenclature
  comm -23 <(attendus backend/Cargo.lock frontend/package-lock.json | sort -u) <(cites "$1" | sort -u)
}

travail="$(mktemp -d)"
trap 'rm -rf "$travail"' EXIT
sbom="$travail/sbom.json"

# Sans réseau : tout est lu dans les verrous. Les outils de construction sont
# gardés, ils écrivent le code servi.
docker run --rm --memory "$HARNESS_MEM" --network none \
  -e SYFT_CHECK_FOR_APP_UPDATE=false -e SYFT_JAVASCRIPT_INCLUDE_DEV_DEPENDENCIES=true \
  -v "$RACINE/backend/Cargo.lock:/verrous/backend/Cargo.lock:ro" \
  -v "$RACINE/frontend/package-lock.json:/verrous/frontend/package-lock.json:ro" \
  "$IMAGE_SBOM" scan dir:/verrous --quiet --source-name koprogo -o cyclonedx-json >"$sbom"

total="$(attendus backend/Cargo.lock frontend/package-lock.json | sort -u | wc -l)"
if [[ "$total" -lt 500 ]]; then
  rouge "seulement $total paquets lus dans les verrous : leur format a-t-il changé ?"
fi

# Le contrôle doit d'abord voir un trou : un composant retiré exprès.
sed 's#pkg:cargo/actix-web@#pkg:cargo/retire@#g' "$sbom" >"$travail/trouee.json"
if [[ -z "$(manquants "$travail/trouee.json")" ]]; then
  rouge "un composant retiré de la nomenclature ne se voit plus : son vert ne vaut rien."
fi

trous="$(manquants "$sbom")"
if [[ -n "$trous" ]]; then
  echo "$trous" >&2
  rouge "$(wc -l <<<"$trous") paquet(s) des verrous absents de la nomenclature (ci-dessus)."
fi

if [[ $# -gt 0 ]]; then
  cp "$sbom" "$1"
fi
echo "nomenclature complète : $total composants."
