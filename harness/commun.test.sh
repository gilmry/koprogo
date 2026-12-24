#!/usr/bin/env bash
# Témoin de commun.sh (#1140), sur un faux `docker` : un volume de compilation
# n'appartient qu'à un arbre de travail.
set -uo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
export BAC
mkdir -p "$BAC/bin" "$BAC/volumes" "$BAC/un/depot/harness" "$BAC/deux/depot/harness"
cp "$ICI/commun.sh" "$ICI/Dockerfile" "$BAC/un/depot/harness/"
cp "$ICI/commun.sh" "$ICI/Dockerfile" "$BAC/deux/depot/harness/"

# Les volumes sont des fichiers qui portent leur étiquette.
cat >"$BAC/bin/docker" <<'FAUX'
#!/usr/bin/env bash
dernier="${*: -1}"
case "$1 $2" in
"volume inspect") cat "$BAC/volumes/$dernier" 2>/dev/null || exit 1 ;;
"volume create")
  for a in "$@"; do case "$a" in koprogo.arbre=*) echo "${a#*=}" >"$BAC/volumes/$dernier" ;; esac; done ;;
"volume rm") rm -f "$BAC/volumes/$dernier" ;;
"image inspect") ;;
run*) echo "$*" >>"$BAC/lances"
  case "$*" in *chown*) exit "${CHOWN:-0}" ;; esac ;;
*) echo "appel imprévu : $*" >&2; exit 9 ;;
esac
FAUX
chmod +x "$BAC/bin/docker"
export PATH="$BAC/bin:$PATH"

echecs=0
verifier() { # titre, commande…
  local titre=$1
  shift
  if "$@"; then
    echo "ok   $titre"
  else
    echo "KO   $titre"
    echecs=$((echecs + 1))
  fi
}
volume() { (source "$BAC/$1/depot/harness/commun.sh" && echo "$VOLUME"); }
compiler() { (source "$BAC/$1/depot/harness/commun.sh" && rust true) >"$BAC/sortie" 2>&1; }
chowns() { grep -c chown "$BAC/lances"; }

: >"$BAC/lances"
verifier "@edge premier build, volume absent : créé et rendu à l'utilisateur" \
  eval 'compiler un && [ "$(chowns)" = 1 ]'
verifier "@happy build suivant : le même volume, sans le préparer à nouveau" \
  eval 'compiler un && [ "$(chowns)" = 1 ]'
verifier "@security deux arbres de même nom ont chacun leur volume" \
  test "$(volume un)" != "$(volume deux)"
verifier "@happy le volume monté est celui de l'arbre" \
  grep -q -- "-v $(volume un):/cache" "$BAC/lances"

echo "/ailleurs/depot" >"$BAC/volumes/$(volume un)"
avant=$(wc -l <"$BAC/lances")
verifier "@negative volume d'un autre arbre : rouge, rien n'est compilé" \
  eval '! compiler un && [ "$(wc -l <"$BAC/lances")" = "$avant" ] && grep -q /ailleurs/depot "$BAC/sortie"'

export CHOWN=1
verifier "@negative préparation interrompue : le volume ne reste pas" \
  eval '! compiler deux && [ ! -e "$BAC/volumes/$(volume deux)" ]'

[ "$echecs" = 0 ]
