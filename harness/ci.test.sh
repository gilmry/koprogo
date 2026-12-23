#!/usr/bin/env bash
# Témoin de `harness/ci.sh` (RET-01) : quatre classes de tests, sans Docker.
#
# Le vrai ci.sh est joué dans un dossier jetable où chaque gate est remplacé
# par un factice qui note son passage. On éprouve donc l'enchaînement, pas les
# gates : un gate rouge arrête tout, est nommé, et rien ne se perd en route.
#
# Usage : bash harness/ci.test.sh
set -uo pipefail

RACINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ATELIER="$(mktemp -d "${TMPDIR:-/tmp}/harness-ci-test.XXXXXX")"
trap 'rm -rf "$ATELIER"' EXIT
ECHECS=0
TOTAL=0

verifier() { # libellé, puis commande qui doit réussir
  local libelle="$1"
  shift
  TOTAL=$((TOTAL + 1))
  if "$@" >/dev/null 2>&1; then
    echo "ok   $libelle"
  else
    echo "FAIL $libelle"
    ECHECS=$((ECHECS + 1))
  fi
}
refuser() { # libellé, puis commande qui doit échouer
  local libelle="$1"
  shift
  verifier "$libelle" eval "! $(printf '%q ' "$@")"
}

# Les gates du tableau d'AGENTS.md : `dedans|hors<TAB>script<TAB>ligne`.
gates_declares() {
  local ligne script place
  grep -E '^\| `[a-z]+` ' "$1/AGENTS.md" | while IFS= read -r ligne; do
    script="$(grep -oE 'bash harness/[a-z0-9_-]+\.sh' <<<"$ligne" | head -1 | cut -d' ' -f2)"
    place=dedans
    [[ "$ligne" == *'hors `ci.sh`'* ]] && place=hors
    printf '%s\t%s\t%s\n' "$place" "${script:-aucun}" "$ligne"
  done
}

# Chaque gate déclaré est appelé par ci.sh, et chaque gate appelé est déclaré.
complet() {
  local appels declares
  appels="$(grep -vE '^[[:space:]]*#' "$1/harness/ci.sh" | grep -oE 'harness/[a-z0-9_-]+\.sh' | sort -u)"
  declares="$(gates_declares "$1" | awk -F'\t' '$1 == "dedans" { print $2 }' | sort -u)"
  [[ -n "$declares" && "$appels" == "$declares" ]]
}

# Sans gate déclaré, tout le reste passerait à vide.
if [[ ! -f "$RACINE/harness/ci.sh" || -z "$(gates_declares "$RACINE" 2>/dev/null)" ]]; then
  echo "FAIL harness/ci.sh absent, ou aucun gate déclaré dans AGENTS.md" >&2
  exit 1
fi

# Une copie jouable : le vrai ci.sh, des gates factices.
monter() {
  local dossier="$ATELIER/$1" script
  mkdir -p "$dossier/harness"
  cp "$RACINE/AGENTS.md" "$dossier/"
  cp "$RACINE/harness/ci.sh" "$dossier/harness/"
  while IFS= read -r script; do
    printf '#!/usr/bin/env bash\necho %s >> %q\n' "$script" "$dossier/passages" >"$dossier/$script"
  done < <(gates_declares "$RACINE" | awk -F'\t' '$1 == "dedans" { print $2 }')
  echo "$dossier"
}

# --- @happy : tout est vert, chaque gate est joué une fois, sortie 0 ---------
D="$(monter happy)"
verifier "@happy sortie 0 quand tous les gates sont verts" bash "$D/harness/ci.sh"
attendus="$(gates_declares "$RACINE" | awk -F'\t' '$1 == "dedans" { print $2 }' | sort)"
verifier "@happy chaque gate bloquant est joué exactement une fois" \
  test "$(sort "$D/passages" 2>/dev/null)" = "$attendus"
verifier "@happy ci.sh et AGENTS.md déclarent les mêmes gates" complet "$RACINE"

# --- @negative : un gate rouge arrête tout, et il est nommé ------------------
D="$(monter negative)"
premier="$(gates_declares "$RACINE" | awk -F'\t' '$1 == "dedans" { print $2 }' | sed -n 1p)"
rouge="$(gates_declares "$RACINE" | awk -F'\t' '$1 == "dedans" { print $2 }' | sed -n 2p)"
printf 'exit 7\n' >"$D/$rouge"
sortie="$(bash "$D/harness/ci.sh" 2>&1)"
code=$?
verifier "@negative le code du gate rouge est rendu" test "$code" -eq 7
verifier "@negative le gate rouge est nommé" grep -qF "🔴 $(basename "$rouge" .sh)" <<<"$sortie"
verifier "@negative les gates suivants ne sont pas joués" \
  test "$(cat "$D/passages" 2>/dev/null)" = "$premier"
refuser "@negative aucun verdict vert après un rouge" grep -qF "🟢 tous" <<<"$sortie"

# --- @edge : gates hors ci.sh, appel depuis ailleurs, gate oublié ------------
hors="$(gates_declares "$RACINE" | awk -F'\t' '$1 == "hors" { print $3 }')"
verifier "@edge au moins un gate long est déclaré hors ci.sh" test -n "$hors"
refuser "@edge chaque gate hors ci.sh donne sa raison" \
  grep -qvE 'hors `ci\.sh` : [^|]{20,}' <<<"$hors"
D="$(monter ailleurs)"
verifier "@edge joué depuis un autre dossier" bash -c "cd / && bash '$D/harness/ci.sh'"
D="$(monter oubli)"
grep -v "$rouge" "$RACINE/harness/ci.sh" >"$D/harness/ci.sh"
refuser "@edge un gate retiré de ci.sh se voit" complet "$D"

# --- @security : aucun gate ne peut avaler son échec -------------------------
muets() { # vrai si un script du dossier contourne un échec
  find "$1" -name '*.sh' ! -name 'ci.test.sh' -exec grep -hvE '^[[:space:]]*#' {} + |
    grep -E '\|\| *(true|:|echo|printf|exit 0)|set \+e|; *true *$|exit 0'
}
refuser "@security aucun gate n'avale son échec" muets "$RACINE/harness"
D="$(monter muet)"
printf 'cargo audit || true\n' >"$D/$rouge"
verifier "@security un « || true » ajouté se voit" muets "$D/harness"
refuser "@security ci.sh ne se laisse sauter aucun gate par une variable" \
  grep -nE '\$\{?(SKIP|SAUTER|SANS)_' "$RACINE/harness/ci.sh"
refuser "@security aucune image sans empreinte" \
  bash -c "grep -hoE '(^FROM|IMAGE_[A-Z]+=).*' '$RACINE'/harness/* 2>/dev/null | grep -v '@sha256:' | grep -v 'koprogo-harness'"

echo "$TOTAL assertions, $ECHECS échec(s)"
[[ "$ECHECS" -eq 0 ]]
