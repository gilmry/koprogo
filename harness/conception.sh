#!/usr/bin/env bash
# Gate `conception` : contrat d'API valide, exemples conformes, chaque règle du
# modèle suivie jusqu'à une exigence, ses tests et un point d'API, stories complètes et ordonnées, matrice des rôles
# sans trou, parcours permis et faisables avec ce que chacun a reçu, une autre personne quand la règle l'exige, calculs des exemples et montants des documents
# refaits, liens vivants.
# Les contrôles sont éprouvés d'abord : chacun doit voir le défaut qu'on lui plante.
set -euo pipefail
racine="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
docker run --rm --memory 1g -v "$racine":/depot:ro -w /depot/harness/conception \
  -e RACINE=/depot -e PYTHONDONTWRITEBYTECODE=1 \
  python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90 \
  sh -ec '
    pip install -q --root-user-action=ignore --disable-pip-version-check \
      --only-binary :all: --require-hashes -r requirements.txt
    python -m unittest -q test_verifier
    python verifier.py /depot'
