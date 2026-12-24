#!/usr/bin/env bash
# Témoin de campagne-nocturne.sh (#940), sur un faux `gh` : rien n'est lancé.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT

cat >"$BAC/gh" <<'FAUX'
#!/usr/bin/env bash
echo "$*" >>"$JOURNAL"
case "$*" in
*commits/*) [ -n "$TETE" ] || exit 1; echo "$TETE" ;;
*actions/workflows/ci.yml/runs*) [ "$RUNS" != panne ] || exit 1; echo "$RUNS" ;;
"workflow run "*) exit "${LANCEMENT:-0}" ;;
*) echo "appel imprévu : $*" >&2; exit 9 ;;
esac
FAUX
chmod +x "$BAC/gh"

echecs=0
cas() { # titre, code attendu, lancée (0|1), variables
  local titre=$1 code=$2 lancee=$3 rc vu
  shift 3
  : >"$BAC/journal"
  env PATH="$BAC:$PATH" JOURNAL="$BAC/journal" GITHUB_REPOSITORY=x/y TETE=abc1234 RUNS=0 "$@" \
    bash scripts/campagne-nocturne.sh >"$BAC/sortie" 2>&1
  rc=$?
  vu=$(grep -c '^workflow run ci.yml .*--ref feature/dev$' "$BAC/journal")
  if [ "$rc" = "$code" ] && [ "$vu" = "$lancee" ]; then
    echo "ok   $titre"
  else
    echo "KO   $titre (code $rc, lancée $vu)"
    sed 's/^/       /' "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}

cas "@happy commit neuf : la campagne part" 0 1
cas "@edge commit déjà joué : rien ne part" 0 0 RUNS=1
cas "@negative tête illisible : rouge, rien ne part" 1 0 TETE=
cas "@negative historique illisible : rouge, rien ne part" 1 0 RUNS=panne
cas "@negative réponse vide : rouge, rien ne part" 1 0 RUNS=
cas "@negative lancement refusé : rouge" 1 1 LANCEMENT=1

# @security : la campagne ne vise que des services du runner.
# Seules les commandes et les variables comptent, pas les commentaires.
if sed -n '/^  playwright:/,/^  build:/p' .github/workflows/ci.yml |
  grep -v '^ *#' | grep -Eq 'https?://[a-z0-9.-]*koprogo\.com'; then
  echo "KO   @security la campagne vise la démo"
  echecs=$((echecs + 1))
else
  echo "ok   @security la campagne ne vise pas la démo"
fi

[ "$echecs" = 0 ]
