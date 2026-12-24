#!/usr/bin/env bash
# Rougit si une image ou une action n'est pas épinglée à son contenu (EXP-13).
#
# Usage : bash scripts/check-epingles.sh [--registre] [racine]
#
# Une étiquette se déplace : le même commit donnerait un autre binaire demain,
# et une action compromise s'exécuterait chez nous sans qu'aucune ligne n'ait
# changé. Sont donc exigés :
#
#   - action GitHub      `uses: a/b@<SHA de 40 caractères> # version`
#   - image d'un tiers   `nom:version@sha256:<64 caractères>`
#   - image KoproGo      l'étiquette vient de IMAGE_TAG, sans repli `latest`
#
# `--registre` demande en plus aux registres si chaque empreinte désigne un
# index à plusieurs architectures : celle d'un seul manifeste marcherait ici et
# casserait sur ARM. Réseau requis, donc hors de la CI ; à jouer quand une
# empreinte change.
set -euo pipefail

registre=non
if [[ "${1:-}" == "--registre" ]]; then
  registre=oui
  shift
fi
cd "${1:-$(dirname "${BASH_SOURCE[0]}")/..}"

EMPREINTE='@sha256:[0-9a-f]{64}$'

# Environnements de travail qui suivent volontairement la tête de leur branche.
# staging et production n'y sont pas : ils nomment ce qu'ils servent.
MOBILES='^infrastructure/(monosite|multisite)/(k3s|k8s|vps|local)/(dev|integration|local|env-dev)/'

ecarts=0
lues=0
signaler() { # fichier:ligne, message
  echo "🔴 $1 : $2" >&2
  ecarts=$((ecarts + 1))
}

fichiers() { # motifs de chemin
  git ls-files -- "$@"
}

# ── Actions ─────────────────────────────────────────────────────────────────
while IFS=: read -r fichier ligne texte; do
  [[ -n "$fichier" ]] || continue
  lues=$((lues + 1))
  ref="$(sed -E 's/^[[:space:]-]*uses:[[:space:]]*//; s/["'\'']//g' <<<"$texte")"
  nom="${ref%%[[:space:]]*}"
  case "$nom" in
    ./*) continue ;;
    docker://*) [[ "$nom" =~ $EMPREINTE ]] || signaler "$fichier:$ligne" "$nom sans empreinte" ;;
    *)
      if ! [[ "$nom" =~ @[0-9a-f]{40}$ ]]; then
        signaler "$fichier:$ligne" "$nom n'est pas épinglée par SHA"
      elif ! [[ "$ref" =~ [[:space:]]#[[:space:]]*[^[:space:]] ]]; then
        signaler "$fichier:$ligne" "$nom ne dit pas quelle version ce SHA désigne"
      fi
      ;;
  esac
done < <(fichiers '.github/*.yml' '.github/*.yaml' | xargs -r grep -HnE '^[[:space:]-]*uses:' || [[ $? -eq 123 ]])

# ── Images ──────────────────────────────────────────────────────────────────
images=()
image() { # fichier:ligne, référence
  lues=$((lues + 1))
  case "$2" in
    *gilmry/koprogo*)
      [[ "$2" =~ :\$\{IMAGE_TAG:-IMAGE_TAG-non-renseignee\}$ ]] ||
        signaler "$1" "$2 : l'étiquette doit venir de IMAGE_TAG, sans repli"
      ;;
    *)
      if [[ "$2" =~ $EMPREINTE ]]; then
        images+=("$2")
      else
        signaler "$1" "$2 sans empreinte"
      fi
      ;;
  esac
}

# Dockerfile : `FROM`, et les `COPY --from` qui ne visent pas une étape. Une
# étape déjà nommée et `scratch` ne sont pas des images.
while read -r fichier; do
  while read -r ligne ref; do
    image "$fichier:$ligne" "$ref"
  done < <(awk '
    toupper($1) == "FROM" {
      r = $2; n = 3
      if (r ~ /^--/) { r = $3; n = 4 }
      if (!(r in etape) && r != "scratch") print NR, r
      if (toupper($n) == "AS") etape[$(n + 1)] = 1
    }
    toupper($1) == "COPY" {
      for (i = 2; i <= NF; i++) if ($i ~ /^--from=/) {
        r = substr($i, 8)
        if (!(r in etape) && r !~ /^[0-9]+$/) print NR, r
      }
    }' "$fichier")
done < <(fichiers '*Dockerfile*')

# YAML : `image: x` et `XXX_IMAGE: x`. Les gabarits `{{ }}` et `${{ }}` lisent
# une valeur contrôlée là où elle est écrite.
while IFS=: read -r fichier ligne texte; do
  [[ -n "$fichier" ]] || continue
  [[ "$texte" == *:* ]] || continue # `image:` ouvre un bloc : rien à lire ici
  ref="$(sed -E 's/^[[:space:]-]*[A-Za-z_]+:[[:space:]]*//; s/["'\'']//g; s/[[:space:]]+#.*$//; s/[[:space:]]+$//' <<<"$texte")"
  [[ -n "$ref" && "$ref" != *'{{'* ]] || continue
  image "$fichier:$ligne" "$ref"
done < <(fichiers '*.yml' '*.yaml' | xargs -r grep -HnE '^[[:space:]-]*(image|[A-Z_]+_IMAGE):' || [[ $? -eq 123 ]])

# Harnais : `IMAGE_X="…"`. L'image construite ici porte l'empreinte de sa recette.
while IFS=: read -r fichier ligne texte; do
  [[ -n "$fichier" ]] || continue
  ref="$(sed -E 's/^IMAGE_[A-Z_]+=//; s/"//g' <<<"$texte")"
  [[ "$ref" != koprogo-harness-rust:* ]] || continue
  image "$fichier:$ligne" "$ref"
done < <(fichiers 'harness/*.sh' 'scripts/*.sh' | xargs -r grep -HnE '^IMAGE_[A-Z_]+=' || [[ $? -eq 123 ]])

# ── `latest` ────────────────────────────────────────────────────────────────
# Une étiquette Helm vide est refusée au rendu par le gabarit (`required`).
while IFS=: read -r fichier ligne texte; do
  [[ -n "$fichier" ]] || continue
  if [[ "$fichier" =~ $MOBILES ]]; then
    continue
  fi
  signaler "$fichier:$ligne" "étiquette mobile : $(sed -E 's/^[[:space:]]+//' <<<"$texte")"
done < <(fichiers 'infrastructure/*' '*compose*.yml' '*.env*example' 'deploy.sh' ':!*.md' ':!*.test.sh' |
  xargs -r grep -HnE '^[^#]*((tag|IMAGE_TAG)[:=][[:space:]"]*[^[:space:]]*latest|:-[^}]*latest\}|-latest")' || [[ $? -eq 123 ]])

if [[ $lues -eq 0 ]]; then
  signaler "." "aucune image ni action lue : le contrôle ne voit plus rien"
fi

if [[ "$registre" == oui && ${#images[@]} -gt 0 ]]; then
  while read -r ref; do
    if ! manifeste="$(docker buildx imagetools inspect --raw "$ref" 2>&1)"; then
      signaler "$ref" "introuvable au registre"
      continue
    fi
    for arch in amd64 arm64; do
      grep -qE "\"architecture\": *\"$arch\"" <<<"$manifeste" || signaler "$ref" "pas d'image $arch derrière cette empreinte"
    done
  done < <(printf '%s\n' "${images[@]}" | sort -u)
fi

if [[ $ecarts -gt 0 ]]; then
  echo "$ecarts écart(s). Comment épingler : AGENTS.md, « Changer une image ou une action »." >&2
  exit 1
fi
echo "images et actions épinglées ($lues références)."
