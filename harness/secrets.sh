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

# Le scanner doit d'abord attraper un faux secret, assemblé ici pour ne jamais
# être écrit en clair. S'il le laisse passer, son vert ne vaut rien.
leurre="$(mktemp -d)"
trap 'rm -rf "$leurre"' EXIT
cp .gitleaks.toml "$leurre/"
printf 'aws_access_key_id = "%s%s"\n' AKIA Q3EGRIDWMZ5TKPLX >"$leurre/leurre.txt"
if tar -C "$leurre" -cf - . | scanner >/dev/null 2>&1; then
  rouge "gitleaks ne voit plus un secret planté : son verdict ne vaut rien."
fi

git ls-files -z --cached --others --exclude-standard |
  while IFS= read -r -d '' f; do
    if [[ -f "$f" ]]; then printf '%s\0' "$f"; fi
  done | tar --null -T - -cf - | scanner
