#!/usr/bin/env bash
# Gate `secrets` : aucun secret dans les fichiers du dépôt (gitleaks).
#
# Lit les fichiers suivis et ceux que git n'ignore pas, tels qu'ils sont sur le
# disque. N'examine pas l'historique : `make secret-scan-history` s'en charge.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"
cd "$RACINE"

scanner() { # lit une archive tar
  docker run --rm -i --memory "$HARNESS_MEM" --entrypoint sh "$IMAGE_SECRETS" -c '
    mkdir /tmp/depot && cd /tmp/depot && tar -xf - &&
    gitleaks dir . --no-banner --redact --verbose --config .gitleaks.toml'
}

# Une empreinte ignorée fait taire le scanner pour de bon. Elle n'est admise
# qu'une fois le secret révoqué, la date écrite au-dessus d'elle :
#   # révoqué le 2026-12-24 : jeton de la CI, remplacé
# Retirer le secret du fichier ne suffit pas, l'historique est public.
non_revoques() { # .gitleaksignore
  awk '/^# révoqué le [0-9]{4}-[0-9]{2}-[0-9]{2} : ./ { ok = 1; next }
       /^[[:space:]]*(#|$)/ { ok = 0; next }
       { if (!ok) print; ok = 0 }' "$1"
}

# Le scanner doit d'abord attraper de faux secrets, assemblés ici pour ne jamais
# être écrits en clair : un à la racine, un dans chaque dossier où des valeurs de
# démonstration sont tolérées. S'il en manque un, son vert ne vaut rien.
leurres="$(mktemp -d)"
trap 'rm -rf "$leurres"' EXIT
plantes=(leurre.txt leurre.env.example .claude/rules/leurre.md Maury/leurre.md
  backend/src/infrastructure/database/seed.rs backend/tests/leurre.rs
  backend/tests/features/leurre.feature docs/INTEGRATION_GUIDES.md
  docs/backend/src/config.rst docs/cowork/leurre.md frontend/tests/leurre.ts
  infrastructure/monosite/k3s/dev/helm-values.yaml)
for chemin in "${plantes[@]}"; do
  mkdir -p "$leurres/depot/$(dirname "$chemin")"
  printf 'aws_access_key_id = "%s%s"\n' AKIA Q3EGRIDWMZ5TKPLX >"$leurres/depot/$chemin"
done
cp .gitleaks.toml "$leurres/depot/"
if tar -C "$leurres/depot" -cf - . | scanner >"$leurres/vus" 2>&1; then
  rouge "gitleaks ne voit plus aucun secret planté : son verdict ne vaut rien."
fi
for chemin in "${plantes[@]}"; do
  if ! grep -qE "^File: +$chemin\$" "$leurres/vus"; then
    rouge "un secret planté dans $chemin n'est pas vu : une exception est trop large."
  fi
done

empreinte="abc:fichier.txt:regle:1"
printf '%s\n' "$empreinte" >"$leurres/sans"
printf '# révoqué le 2026-12-24 : exemple\n%s\n' "$empreinte" >"$leurres/avec"
if [[ -z "$(non_revoques "$leurres/sans")" || -n "$(non_revoques "$leurres/avec")" ]]; then
  rouge "une empreinte ignorée sans révocation n'est plus refusée."
fi
if [[ -f .gitleaksignore && -n "$(non_revoques .gitleaksignore)" ]]; then
  non_revoques .gitleaksignore >&2
  rouge "empreintes ignorées sans révocation datée (ci-dessus) : révoquer d'abord."
fi

git ls-files -z --cached --others --exclude-standard |
  while IFS= read -r -d '' f; do
    if [[ -f "$f" ]]; then printf '%s\0' "$f"; fi
  done | tar --null -T - -cf - | scanner
