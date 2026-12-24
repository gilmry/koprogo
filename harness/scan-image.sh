#!/usr/bin/env bash
# La nomenclature d'une image Docker, puis ses failles connues (EXP-13).
#
# Usage : bash harness/scan-image.sh <image locale> [fichier de sortie]
#
# Rouge si l'image porte une faille haute ou critique DONT LE CORRECTIF EXISTE :
# il suffit alors d'avancer `CORRECTIFS_DU` dans le Dockerfile, ou l'empreinte
# de la base. Les failles sans correctif publié sont affichées, sans bloquer.
#
# Hors `ci.sh` : il faut une image construite, et la CI de publication le joue
# entre la construction et l'envoi au registre. Le binaire Rust n'annonce pas
# ses crates : elles sont dans la nomenclature des verrous (`sbom.sh`).
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"
cd "$RACINE"

[[ $# -ge 1 ]] || rouge "usage : bash harness/scan-image.sh <image locale> [fichier de sortie]"
image="$1"

# Dans l'arbre, et non dans /tmp : un Docker installé par snap n'y lit rien.
travail="$(mktemp -d "$RACINE/.scan-image-XXXXXX")"
trap 'rm -rf "${travail:?}"' EXIT

# L'archive plutôt que la socket Docker : la socket donnerait la machine à un
# outil tiers. L'analyse de l'image se fait sans réseau.
docker save "$image" >"$travail/image.tar"
docker run --rm --memory "$HARNESS_MEM" --network none --user "$(id -u):$(id -g)" \
  --tmpfs /tmp:mode=1777 -e HOME=/tmp -e SYFT_CHECK_FOR_APP_UPDATE=false -v "$travail:/t" \
  "$IMAGE_SBOM" scan docker-archive:/t/image.tar --quiet --source-name "$image" \
  -o syft-json=/t/image.json -o cyclonedx-json=/t/image.cdx.json

paquets="$(grep -oE '"purl": ?"pkg:(deb|apk)/' "$travail/image.cdx.json" | wc -l)"
if [[ "$paquets" -lt 10 ]]; then
  rouge "seulement $paquets paquets système lus dans $image : l'analyse ne voit pas l'image."
fi

# Seule la nomenclature est montrée à l'analyseur, qui a besoin du réseau pour
# sa base. Une base de plus de cinq jours le fait échouer de lui-même.
analyser() { # arguments de grype
  docker run --rm --memory "$HARNESS_MEM" --tmpfs /tmp:mode=1777 \
    -e GRYPE_CHECK_FOR_APP_UPDATE=false -e GRYPE_DB_CACHE_DIR=/base \
    -v koprogo-harness-failles:/base -v "$travail:/t:ro" "$IMAGE_FAILLES" "$@"
}

# Témoin : une version de libxslt dont la faille est exploitée et corrigée.
code=0
analyser "pkg:apk/alpine/libxslt@1.1.43-r3?distro=alpine-3.23.0" \
  --quiet --only-fixed --fail-on high >/dev/null || code=$?
if [[ $code -ne 2 ]]; then
  rouge "l'analyseur ne voit pas une faille connue (code $code) : son vert ne vaut rien."
fi

code=0
analyser sbom:/t/image.json --quiet --only-fixed --fail-on high >"$travail/failles.txt" || code=$?
if [[ $# -gt 1 ]]; then
  cp "$travail/image.cdx.json" "$2"
fi
case $code in
  0)
    grep -qE '^NAME|No vulnerabilities found' "$travail/failles.txt" ||
      rouge "l'analyse de $image est sortie sans verdict."
    ;;
  2)
    grep -E ' (NAME|High|Critical) |^NAME' "$travail/failles.txt" >&2
    rouge "$image porte des failles hautes ou critiques déjà corrigées (ci-dessus). Avancer CORRECTIFS_DU dans son Dockerfile, ou l'empreinte de sa base."
    ;;
  *) rouge "l'analyse de $image n'a pas abouti (code $code)." ;;
esac
echo "$image : $paquets paquets système, aucune faille haute ou critique corrigeable."
