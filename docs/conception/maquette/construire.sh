#!/usr/bin/env bash
# Reconstruit index.html depuis le contrat d'API, les situations écrites à la main et source/.
# Refuse une situation qui sort du contrat. Il faut bash et Docker, comme pour les gates.
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
racine="$(cd "$ici/../../.." && pwd)"
docker run --rm --memory 1g -v "$racine":/depot:ro -w /depot/docs/conception/maquette \
  -e PYTHONDONTWRITEBYTECODE=1 \
  python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90 \
  sh -ec '
    pip install -q --root-user-action=ignore --disable-pip-version-check \
      --only-binary :all: --require-hashes -r /depot/harness/conception/requirements.txt
    python construire.py' >"$ici/index.html.neuf" || { rm -f "$ici/index.html.neuf"; exit 1; }
mv "$ici/index.html.neuf" "$ici/index.html"
