#!/usr/bin/env bash
# Écrit la vitrine d'une version : images d'attente, couverture, évolution du contrat, pages.
# Après construire.sh, derouler.js et filmer.sh.   vitrine.sh <journal.json> [version]
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
racine="$(cd "$ici/../../.." && pwd)"
version="${2:-v1-apres-prd}"
vitrine="$racine/site-vitrine/vitrine"
travail="$ici/dist" # ignoré par git
python="python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90"
ffmpeg="mwader/static-ffmpeg@sha256:a8090df5f5608daef387e1b2e93b98aaacb4d92153ad904e7d715c725724fca4"
mkdir -p "$travail"
cp "$1" "$travail/journal.json"
py() { docker run --rm --network none --user "$(id -u):$(id -g)" -v "$racine":/d -w /d/docs/conception/maquette "$python" python -B "$@"; }
py -m unittest -q test_outils
read -r avant apres < <(py -c 'import json,sys
v = next(v for v in json.load(open("versions.json")) if v["dossier"] == sys.argv[1]); print(v["avant"], v["contrat"])' "$version")
# La copie publiée est celle du commit annoncé.
git -C "$racine" show "$apres:openapi/koprogo.openapi.json" | cmp - "$vitrine/$version/koprogo.openapi.json"
git -C "$racine" show "$avant:openapi/koprogo.openapi.json" > "$travail/avant.json"
py -c 'import json,sys
for n, s in next(v for v in json.load(open("versions.json")) if v["dossier"] == sys.argv[1])["affiches"].items(): print(n, s)' "$version" > "$travail/affiches.txt"
while read -r n s; do
  docker run --rm --network none --user "$(id -u):$(id -g)" -v "$vitrine/$version/films":/o "$ffmpeg" \
    -v error -y -ss "$s" -i "/o/parcours-$n.mp4" -frames:v 1 -vf scale=480:-2 -q:v 5 "/o/parcours-$n.jpg" < /dev/null
done < "$travail/affiches.txt"
v="/d/site-vitrine/vitrine"
py couverture.py dist/journal.json "$v/$version"
py evolution.py dist/avant.json "$v/$version/koprogo.openapi.json" "evolution-${version%%-*}.json" "$v/$version"
py vitrine.py "$v"
