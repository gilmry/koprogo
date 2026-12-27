#!/usr/bin/env bash
# Gate `maquette` : ce que la maquette v2 a montré, comparé au contrat, à la matrice, aux parcours et aux stories.
# Sans navigateur ni réseau : il lit la trace que `jouer.js` a enregistrée, et dit si elle est périmée.
# Obligatoire. Sortie 0 : vert. Tout autre code : rouge. Le code 3 ne sort que si OBLIGATOIRE est remis à faux dans
# harness/maquette/gate.py.
set -euo pipefail
racine="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
docker run --rm --memory 1g --network none -v "$racine":/depot:ro -w /depot/harness/maquette \
  -e PYTHONDONTWRITEBYTECODE=1 \
  python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90 \
  sh -ec '
    python -m unittest -q test_gate
    python gate.py /depot'
