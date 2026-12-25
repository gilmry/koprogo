#!/usr/bin/env bash
# Filme des parcours de la maquette v2 et range les MP4, les images d'attente et les commentaires.
# Il faut Docker, node, playwright (NODE_PATH) et un navigateur (CHROME). filmer.sh <site construit> <dossier des films> [parcours…]
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
site="$(cd "$1" && pwd)"; mkdir -p "$2"; sortie="$(cd "$2" && pwd)"; shift 2
travail="$ici/../dist/films-v2" # dist/ est ignoré par git
ffmpeg="mwader/static-ffmpeg@sha256:a8090df5f5608daef387e1b2e93b98aaacb4d92153ad904e7d715c725724fca4"
mkdir -p "$travail"; travail="$(cd "$travail" && pwd)"
[ $# -gt 0 ] || set -- $(seq 1 12)
encoder() { docker run --rm --network none --memory 1500m --user "$(id -u):$(id -g)" -v "$travail/$n":/i:ro -v "$sortie":/o "$ffmpeg" -v error -y "$@"; }
for n in "$@"; do
  # Un parcours en défaut s'arrête ici : rien n'est encodé.
  node "$ici/filmer.js" "$site" "$travail" "$n"
  encoder -f concat -i /i/liste.txt -vf fps=12,format=yuv420p -an -c:v libx264 -preset slow -tune animation -crf 32 \
    -profile:v high -level 4.0 -g 240 -movflags +faststart "/o/parcours-$n.mp4"
  encoder -i /i/affiche.png -vf scale=480:-2 -q:v 5 "/o/parcours-$n.jpg"
  cp "$travail/$n/film.json" "$sortie/parcours-$n.json"
  rm -rf "${travail:?}/$n"
done
