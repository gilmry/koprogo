#!/usr/bin/env bash
# Gate `secrets` : aucun secret dans les fichiers du dépôt (gitleaks). Lit les
# fichiers suivis et ceux que git n'ignore pas. N'examine pas l'historique.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

scanner() { # lit une archive tar
  docker run --rm -i --memory 1g --entrypoint sh \
    ghcr.io/gitleaks/gitleaks@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f -c '
    mkdir /tmp/depot && cd /tmp/depot && tar -xf - &&
    gitleaks dir . --no-banner --redact --verbose --config .gitleaks.toml'
}

# Le scanner doit d'abord attraper un faux secret, assemblé ici pour ne jamais
# être écrit en clair. S'il le manque, son vert ne vaut rien.
leurre="$(mktemp -d)"
trap 'rm -rf "$leurre"' EXIT
cp .gitleaks.toml "$leurre/"
printf 'aws_access_key_id = "%s%s"\n' AKIA Q3EGRIDWMZ5TKPLX >"$leurre/leurre.txt"
if tar -C "$leurre" -cf - . | scanner >"$leurre/vus" 2>&1; then
  echo "secrets : ROUGE, le scanner ne voit pas un secret planté" >&2
  exit 1
fi
grep -q 'leurre.txt' "$leurre/vus" || {
  echo "secrets : ROUGE, le scanner n'a pas tourné" >&2
  cat "$leurre/vus" >&2
  exit 1
}

git ls-files -z --cached --others --exclude-standard |
  while IFS= read -r -d '' f; do if [ -f "$f" ]; then printf '%s\0' "$f"; fi; done |
  tar --null -T - -cf - | scanner
echo "secrets : vert"
