#!/usr/bin/env bash
# Témoin de trace-sec.sh (RET-03).
set -uo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
echecs=0

# Un dépôt factice : SEC-001 due au lot 2, SEC-002 au lot 1, aucun test.
monter() {
  rm -rf "$BAC/d"
  mkdir -p "$BAC/d/docs/maury/release-0.1.0" "$BAC/d/backend/tests/features" "$BAC/d/frontend/tests"
  EXIGENCES="$BAC/d/docs/maury/release-0.1.0/architecture.md"
  printf '%s\n' '| Exigence | Énoncé | Menace (STRIDE) | Preuve due |' '|---|---|---|---|' \
    '| SEC-001 | Phrase une | fuite | lot 2 |' '| SEC-002 | Phrase deux | fuite | lot 1 |' >"$EXIGENCES"
  echo "- **Lots clos** : ${1:-aucun}" >"$BAC/d/RELEASE.md"
}
juger() { # attendu, titre, options de trace-sec
  local attendu="$1" titre="$2" rendu=vert
  shift 2
  env -u CI -u GITHUB_ACTIONS bash "$ICI/trace-sec.sh" "$@" "$BAC/d" >"$BAC/sortie" 2>&1 || rendu=rouge
  if [ "$rendu" = "$attendu" ]; then echo "ok   $titre"; else
    echo "KO   $titre ($rendu)"
    sed 's/^/       /' "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}
rust() { printf '%s\n' "$@" >"$BAC/d/backend/tests/essai.rs"; }

monter
juger vert "@happy chaque exigence a son lot ouvert"
monter 1
rust '/// Exigence SEC-002.' '#[actix_web::test]' '#[serial]' 'async fn security_x() {'
juger vert "@happy lot clos, exigence citée par un test Rust"
monter 1
printf '%s\n' '  @security @SEC-002' '  Scenario: x' >"$BAC/d/backend/tests/features/x.feature"
juger vert "@happy lot clos, exigence citée par un scénario"
monter 1
echo '  test("@security SEC-002 : x", async () => {' >"$BAC/d/frontend/tests/x.spec.ts"
juger vert "@happy lot clos, exigence citée par un test du navigateur"

monter
sed -i 's/| lot 2 |$/| |/' "$EXIGENCES"
juger rouge "@negative ni test ni lot"
monter
rust '/// Exigence SEC-404.' '#[test]' 'fn x() {'
juger rouge "@negative un test cite une exigence inconnue"
monter
sed -i 's/SEC-002/SEC-001/' "$EXIGENCES"
juger rouge "@negative deux exigences au même numéro"
monter
: >"$EXIGENCES"
juger rouge "@negative aucune exigence lue"
monter
: >"$BAC/d/RELEASE.md"
juger rouge "@negative les lots clos ne sont pas déclarés"

monter 1
juger rouge "@edge lot clos sans la preuve due"
monter "1, 2"
rust '/// Exigence SEC-002.' '#[test]' 'fn x() {'
juger rouge "@edge deux lots clos, une seule preuve"
monter 1
rust '// SEC-002 : voir plus tard' 'fn aide() {'
juger rouge "@edge un commentaire hors d'un test ne prouve rien"
monter 1
rust '/// Exigence SEC-002.' '#[test]' '#[ignore]' 'fn x() {'
juger rouge "@edge un test ignoré ne prouve rien"
monter 1
echo '  test.skip("SEC-002 : x", async () => {' >"$BAC/d/frontend/tests/x.spec.ts"
juger rouge "@edge un test sauté ne prouve rien"
monter
sed -i 's/lot 2/lot 8/' "$EXIGENCES"
juger rouge "@edge une preuve renvoyée après le tag"

monter 1
juger rouge "@security sans option, un manque ne se nomme pas"
if grep -q 'SEC-' "$BAC/sortie"; then
  echo "KO   @security la sortie nomme une exigence"
  echecs=$((echecs + 1))
fi
if env CI=true bash "$ICI/trace-sec.sh" --detail "$BAC/d" >"$BAC/sortie" 2>&1 || grep -q 'SEC-' "$BAC/sortie"; then
  echo "KO   @security le détail sort en CI"
  echecs=$((echecs + 1))
else echo "ok   @security le détail est refusé en CI"; fi
juger rouge "@security en local, le détail nomme le manque" --detail
grep -q 'SEC-002' "$BAC/sortie" || {
  echo "KO   le détail local ne nomme rien"
  echecs=$((echecs + 1))
}

exit $((echecs > 0))
