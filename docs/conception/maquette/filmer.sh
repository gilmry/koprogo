#!/usr/bin/env bash
# Filme les douze parcours, depuis la maquette construite, et range les MP4 dans la version.
# Il faut Docker, node, playwright (NODE_PATH) et un navigateur (CHROME). filmer.sh [version] [parcours]
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
sortie="$ici/../../../site-vitrine/vitrine/${1:-v1-apres-prd}/films"
travail="$ici/dist/films" # dist/ est ignoré par git
python="python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90"
ffmpeg="mwader/static-ffmpeg@sha256:a8090df5f5608daef387e1b2e93b98aaacb4d92153ad904e7d715c725724fca4"
mkdir -p "$travail" "$sortie"
docker run --rm -v "$ici":/x:ro "$python" python -B /x/commentaires.py > "$travail/commentaires.json"
for n in ${2:-$(seq 1 12)}; do
  # Un filmage déjà fait et pas encore encodé se reprend ; un parcours en défaut s'arrête ici.
  [ -f "$travail/$n/film.json" ] || node "$ici/filmer.js" "$travail/commentaires.json" "$travail" "$n" || { rm -f "$travail/$n/film.json"; exit 1; }
  docker run --rm --network none --memory 1500m --user "$(id -u):$(id -g)" -v "$travail/$n":/i:ro -v "$sortie":/o "$ffmpeg" \
    -v error -y -f concat -i /i/liste.txt -vf fps=12,format=yuv420p -an -c:v libx264 -preset slow -tune animation -crf 32 \
    -profile:v high -level 4.0 -g 240 -movflags +faststart "/o/parcours-$n.mp4"
  cp "$travail/$n/film.json" "$sortie/parcours-$n.json"
  rm -rf "${travail:?}/$n"
done
du -ch "$sortie"/*.mp4 | tail -1
