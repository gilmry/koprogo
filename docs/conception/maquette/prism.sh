#!/usr/bin/env bash
# Rejoue contre Prism, un simulateur écrit par d'autres, chaque demande que la maquette a faite.
# prism.sh <journal.json>   Prism lit le même contrat : il doit accepter et refuser les mêmes formes que nous.
set -euo pipefail
ici="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
image="stoplight/prism@sha256:87972b6cf73da2c0339fca18f362b6f93118152d652c970fab93ed13cfd55bae" # 5.14.2
nom="maquette-prism-$$"
docker run -d --rm --name "$nom" --memory 700m -p 127.0.0.1::4010 -v "$ici/../../../openapi":/c:ro "$image" \
  mock -h 0.0.0.0 --errors /c/koprogo.openapi.json > /dev/null
trap 'docker rm -f -v "$nom" > /dev/null' EXIT
node "$ici/prism.js" "$1" "http://$(docker port "$nom" 4010/tcp | head -1)"
