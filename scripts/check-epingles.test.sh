#!/usr/bin/env bash
# Témoin de check-epingles.sh : chaque défaut remis doit le rendre rouge.
set -euo pipefail
SCRIPT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check-epingles.sh"
travail="$(mktemp -d)"
trap 'rm -rf "${travail:?}"' EXIT

SHA=0123456789abcdef0123456789abcdef01234567
EMPREINTE="sha256:$SHA${SHA:0:24}"
echecs=0

depot() { # un dépôt en règle, neuf à chaque cas
  D="$(mktemp -d "$travail/XXXXXX")"
  git -C "$D" init -q
  mkdir -p "$D/.github/workflows" "$D/infrastructure/monosite/k3s/"{dev,production}
  printf 'steps:\n  - uses: tiers/action@%s # v1.2.3\n  - uses: ./.github/workflows/b.yml\n' "$SHA" >"$D/.github/workflows/a.yml"
  printf 'FROM debian:12@%s AS base\nFROM base\nCOPY --from=base /a /a\n' "$EMPREINTE" >"$D/Dockerfile"
  printf 'services:\n  a:\n    image: ghcr.io/gilmry/koprogo/backend:${IMAGE_TAG:-IMAGE_TAG-non-renseignee}\n  b:\n    image: nginx:1@%s\n' "$EMPREINTE" >"$D/docker-compose.yml"
  printf 'backend:\n  image:\n    tag: dev-latest\n' >"$D/infrastructure/monosite/k3s/dev/helm-values.yaml"
  printf 'backend:\n  image:\n    tag: ""\n' >"$D/infrastructure/monosite/k3s/production/helm-values.yaml"
}

attendre() { # vert|rouge, message attendu, cas, options
  local sortie code=0 obtenu=vert
  git -C "$D" add -A
  sortie="$(PATH="$travail/bin:$PATH" bash "$SCRIPT" "${@:4}" "$D" 2>&1)" || code=$?
  [[ $code -eq 0 ]] || obtenu=rouge
  if [[ "$obtenu" == "$1" && "$sortie" == *"$2"* ]]; then
    echo "ok  $3"
  else
    echo "KO  $3 : attendu $1 « $2 », obtenu $obtenu : $sortie" >&2
    echecs=$((echecs + 1))
  fi
}

# Faux registre : la réponse est dans $travail/manifeste.
mkdir "$travail/bin"
printf '#!/usr/bin/env bash\ncat "%s/manifeste"\n' "$travail" >"$travail/bin/docker"
chmod +x "$travail/bin/docker"

depot
attendre vert "épinglées" "@happy tout est épinglé, dev suit sa branche"

depot
echo 'FROM alpine:3' >"$D/Dockerfile"
attendre rouge "Dockerfile:1 : alpine:3 sans empreinte" "@negative image de base sans empreinte"

depot
echo "FROM alpine:3@${EMPREINTE:0:40}" >"$D/Dockerfile"
attendre rouge "sans empreinte" "@negative empreinte tronquée"

depot
sed -i 's/IMAGE_TAG-non-renseignee/latest/' "$D/docker-compose.yml"
attendre rouge "sans repli" "@negative repli latest sur notre image"

depot
sed -i 's/""/production-latest/' "$D/infrastructure/monosite/k3s/production/helm-values.yaml"
attendre rouge "étiquette mobile" "@negative production suit une étiquette mobile"

depot
# shellcheck disable=SC2016
echo 'export IMAGE_TAG="${BRANCH}-latest"' >"$D/infrastructure/livrer.sh"
attendre rouge "étiquette mobile" "@negative repli latest dans un script de livraison"

depot
echo 'COPY --from=tiers/outil:1 /b /b' >>"$D/Dockerfile"
attendre rouge "tiers/outil:1 sans empreinte" "@edge image tirée par COPY --from"

depot
rm -r "$D/.github" "$D/Dockerfile" "$D/docker-compose.yml"
attendre rouge "ne voit plus rien" "@edge aucune référence lue"

depot
echo '{"architecture": "amd64"} {"architecture": "arm64"}' >"$travail/manifeste"
attendre vert "épinglées" "@edge empreinte d'un index multi-architecture" --registre

depot
echo '{"architecture": "amd64"}' >"$travail/manifeste"
attendre rouge "pas d'image arm64" "@edge empreinte d'une seule architecture" --registre

depot
sed -i "s/@$SHA/@v1/" "$D/.github/workflows/a.yml"
attendre rouge "tiers/action@v1 n'est pas épinglée par SHA" "@security action tierce suivie par étiquette"

depot
sed -i 's/ # v1.2.3//' "$D/.github/workflows/a.yml"
attendre rouge "quelle version" "@security SHA dont on ne sait pas ce qu'il désigne"

if [[ $echecs -gt 0 ]]; then
  echo "$echecs cas en échec" >&2
  exit 1
fi
