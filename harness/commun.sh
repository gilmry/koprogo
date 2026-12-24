# Socle des gates, à sourcer. Tout tourne en conteneur : il suffit de bash, git
# et Docker sur l'hôte. Les artefacts vivent dans des volumes nommés, jamais
# dans l'arbre de travail.
#
#   HARNESS_MEM   mémoire maximale d'un conteneur (défaut 4g)
#   HARNESS_JOBS  compilations en parallèle       (défaut 2)
set -euo pipefail

RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HARNESS_MEM="${HARNESS_MEM:-4g}"
HARNESS_JOBS="${HARNESS_JOBS:-2}"

IMAGE_RUST="koprogo-harness-rust:$(sha256sum "$RACINE/harness/Dockerfile" | cut -c1-12)"
IMAGE_NODE="node:22.24.0-bookworm@sha256:9e8b1147e80ab337b0f2f41bfac690fea276ca07260da6131096cee403152d63"
IMAGE_NAVIGATEUR="mcr.microsoft.com/playwright:v1.64.1-noble@sha256:2f05f8a734509a7b3f26a912639488ee08f58a7b292d14d62271bcff9038768f"
IMAGE_SECRETS="ghcr.io/gitleaks/gitleaks:v8.30.1@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f"
IMAGE_SBOM="ghcr.io/anchore/syft:v1.58.0@sha256:1be4f32a53fdf0e20751603b88a26853044648089a017cc5cad7f5778a9fda03"
IMAGE_FAILLES="ghcr.io/anchore/grype:v0.124.0@sha256:4a04a5aa499cf7b31034a7a64adc098d642ab35b76535db878503dfacf8e9a77"
IMAGE_POSTGRES="postgres:15-alpine@sha256:9b8a3e9df409af98166c2faa940273f65a7a09fe4d5639c12027106aaaf3f8c1"

# Un volume par arbre de travail. cargo juge la fraîcheur à la date des
# fichiers : deux arbres dans un même volume se servent leurs binaires (#1140).
# L'empreinte du chemin distingue deux arbres de même nom.
VOLUME="koprogo-harness-$(basename "$RACINE" | tr -c 'a-zA-Z0-9\n' '-')-$(printf %s "$RACINE" | sha256sum | cut -c1-8)"

rouge() {
  echo "🔴 $*" >&2
  exit 1
}

# Montages de plus, posés par l'appelant.
MONTAGES=()

conteneur() { # options docker, image, commande
  docker run --rm --init --memory "$HARNESS_MEM" --memory-swap "$HARNESS_MEM" \
    --user "$(id -u):$(id -g)" -e HOME=/cache/home \
    -v "$VOLUME:/cache" "${MONTAGES[@]}" "$@"
}

# Crée le volume s'il manque, étiqueté du chemin de l'arbre, et le rend à
# l'utilisateur courant : un volume neuf appartient à root.
preparer_volume() { # image, volume
  local proprietaire
  if proprietaire="$(docker volume inspect -f '{{index .Labels "koprogo.arbre"}}' "$2" 2>/dev/null)"; then
    if [ "$proprietaire" != "$RACINE" ]; then
      rouge "le volume $2 appartient à « $proprietaire », pas à $RACINE : docker volume rm $2"
    fi
    return
  fi
  docker volume create --label "koprogo.arbre=$RACINE" "$2" >/dev/null
  if ! docker run --rm --user 0 -v "$2:/v" --entrypoint chown "$1" "$(id -u):$(id -g)" /v; then
    docker volume rm "$2" >/dev/null
    rouge "le volume $2 n'a pas pu être préparé"
  fi
}

rust() { # commande jouée dans backend/, sources en lecture seule
  if ! docker image inspect "$IMAGE_RUST" >/dev/null 2>&1; then
    docker build -t "$IMAGE_RUST" - <"$RACINE/harness/Dockerfile" >&2
  fi
  preparer_volume "$IMAGE_RUST" "$VOLUME"
  conteneur -v "$RACINE:/depot:ro" -w /depot/backend \
    -e CARGO_HOME=/cache/cargo -e CARGO_TARGET_DIR=/cache/target \
    -e CARGO_BUILD_JOBS="$HARNESS_JOBS" -e SQLX_OFFLINE=true \
    "$IMAGE_RUST" bash -euo pipefail -c "$1"
}

# node_modules vit dans son propre volume : celui de l'hôte n'est ni lu ni
# touché. `npm ci` n'est rejoué que si le verrou ou l'image a changé.
avec_node() { # image, commande jouée dans frontend/
  mkdir -p "$RACINE/frontend/node_modules"
  preparer_volume "$1" "$VOLUME"
  preparer_volume "$1" "$VOLUME-npm"
  conteneur -v "$RACINE:/depot" -v "$VOLUME-npm:/depot/frontend/node_modules" -w /depot/frontend \
    -e npm_config_cache=/cache/npm -e ASTRO_TELEMETRY_DISABLED=1 -e CI=1 \
    "$1" bash -euo pipefail -c '
      empreinte="$(cat package-lock.json | sha256sum) $(node --version)"
      if [ "$(cat node_modules/.harness 2>/dev/null)" != "$empreinte" ]; then
        npm ci --no-fund --no-audit
        echo "$empreinte" >node_modules/.harness
      fi
      '"$2"
}
node() { avec_node "$IMAGE_NODE" "$1"; }
navigateur() { avec_node "$IMAGE_NAVIGATEUR" "$1"; }
