#!/usr/bin/env bash
# Témoin de alerte-ci.sh (#1142), sur un faux `gh` : aucune issue n'est ouverte.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT

# Le faux `gh` rend des lignes déjà filtrées, comme le ferait `--jq`.
cat >"$BAC/gh" <<'FAUX'
#!/usr/bin/env bash
printf '%s\n' "$*" >>"$JOURNAL"
case "$*" in
*commits/feature/dev*) printf '%s\n' "$TETE" ;;
*vps-feature-dev.yml/runs*status=success*) printf '%s\n' "$SAIN" ;;
*vps-feature-dev.yml/runs*) [ "$BARRAGE" != panne ] || exit 1; printf '%s\n' "$BARRAGE" ;;
*ci.yml/runs*) printf '%s\n' "$CAMPAGNE" ;;
"issue list "*) [ "$OUVERTES" != panne ] || exit 1; echo "$OUVERTES" ;;
"label create "*) ;;
"issue create "*) exit "${CANAL:-0}" ;;
*) echo "appel imprévu : $*" >&2; exit 9 ;;
esac
FAUX
chmod +x "$BAC/gh"

VERT="success aaaaaaaaaa https://github.com/x/y/actions/runs/1"
ROUGE="failure bbbbbbbbbb https://github.com/x/y/actions/runs/2"
RECENT=$(date -u -d '-2 hours' +%Y-%m-%dT%H:%M:%SZ)
ANCIEN=$(date -u -d '-25 hours' +%Y-%m-%dT%H:%M:%SZ)

echecs=0
cas() { # titre, code attendu, alertes attendues, texte attendu, variables
  local titre=$1 code=$2 alertes=$3 texte=$4 rc vu
  shift 4
  : >"$BAC/journal"
  env PATH="$BAC:$PATH" JOURNAL="$BAC/journal" GITHUB_REPOSITORY=x/y \
    TETE="aaaaaaaaaa $RECENT" SAIN=aaaaaaaaaa BARRAGE="$VERT" CAMPAGNE="$VERT" OUVERTES=0 "$@" \
    bash scripts/alerte-ci.sh >"$BAC/sortie" 2>&1
  rc=$?
  vu=$(grep -c '^issue create ' "$BAC/journal")
  if [ "$rc" = "$code" ] && [ "$vu" = "$alertes" ] && grep -q -- "$texte" "$BAC/journal"; then
    echo "ok   $titre"
  else
    echo "KO   $titre (code $rc, alertes $vu)"
    sed 's/^/       /' "$BAC/sortie" "$BAC/journal"
    echecs=$((echecs + 1))
  fi
}

cas "@happy barrage rouge : une alerte nomme le commit" 0 1 'bbbbbbb' BARRAGE="$ROUGE"
cas "@happy campagne rouge : une alerte" 0 1 'Campagne' CAMPAGNE="$ROUGE"
cas "@happy tout est vert : aucune alerte" 0 0 ''
cas "@happy tête sans image depuis 24 h : une alerte" 0 1 '24 h' \
  TETE="cccccccccc $ANCIEN"
cas "@edge tête sans image depuis 2 h : aucune alerte" 0 0 '' TETE="cccccccccc $RECENT"
cas "@edge tête ancienne mais construite : aucune alerte" 0 0 '' TETE="aaaaaaaaaa $ANCIEN"
cas "@edge alerte déjà ouverte : pas de seconde" 0 0 '' BARRAGE="$ROUGE" OUVERTES=1
cas "@edge campagne jamais jouée : aucune alerte" 0 0 '' CAMPAGNE=
cas "@edge délai dépassé : une alerte" 0 1 'timed_out' BARRAGE="${ROUGE/failure/timed_out}"
cas "@negative canal indisponible : rouge" 1 1 '' BARRAGE="$ROUGE" CANAL=1
cas "@negative runs illisibles : rouge" 1 0 '' BARRAGE=panne
cas "@negative issues illisibles : rouge, pas de doublon" 1 0 '' BARRAGE="$ROUGE" OUVERTES=panne

# @security : un champ qui n'a pas la forme attendue n'entre pas dans l'issue.
cas "@security commit mal formé : rouge, rien de publié" 1 0 '' \
  BARRAGE='failure $(id) https://github.com/x/y/actions/runs/2'
cas "@security lien étranger : rouge, rien de publié" 1 0 '' \
  BARRAGE='failure bbbbbbbbbb https://ailleurs.example/x'
if grep -v '^ *#' scripts/alerte-ci.sh | grep -Eq -- '--log|/logs|secrets'; then
  echo "KO   @security l'alerte lit un journal"
  echecs=$((echecs + 1))
else
  echo "ok   @security l'alerte ne lit aucun journal"
fi

# Un workflow renommé ne déclencherait plus rien, sans erreur.
for flux in vps-feature-dev ci; do
  nom=$(sed -n 's/^name: *//p' ".github/workflows/$flux.yml" | tr -d '"')
  if [ -n "$nom" ] && grep -Fq -- "- \"$nom\"" .github/workflows/alerte-ci.yml; then
    echo "ok   @edge $flux.yml déclenche l'alerte"
  else
    echo "KO   @edge $flux.yml (« $nom ») ne déclenche pas l'alerte"
    echecs=$((echecs + 1))
  fi
done

[ "$echecs" = 0 ]
