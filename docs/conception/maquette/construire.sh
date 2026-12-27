#!/usr/bin/env bash
# Assemble la maquette dans site-vitrine/, depuis le contrat, les situations écrites à la main et source/.
# Refuse une situation qui sort du contrat. Il faut bash et Docker, comme pour les gates.
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
racine="$(cd "$ici/../../.." && pwd)"
version="${1:-v1-apres-prd}"
sortie="$racine/site-vitrine/vitrine/$version"
mkdir -p "$sortie/maquette"
docker run --rm --memory 1g --user "$(id -u):$(id -g)" -v "$racine":/depot:ro -v "$sortie":/sortie \
  -w /depot/docs/conception/maquette -e PYTHONDONTWRITEBYTECODE=1 -e HOME=/tmp \
  python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90 \
  sh -ec '
    pip install -q --user --disable-pip-version-check --no-warn-script-location \
      --only-binary :all: --require-hashes -r /depot/harness/conception/requirements.txt
    python construire.py /sortie'
cmp "$racine/openapi/koprogo.openapi.json" "$sortie/koprogo.openapi.json"
