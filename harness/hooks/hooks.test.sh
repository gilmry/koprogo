#!/usr/bin/env bash
# Témoin des hooks git, joué par le gate `statique` : un dépôt jetable, de
# vrais commits, et un formateur factice à la place des conteneurs.
set -uo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCES="$(cd "$ICI/../.." && pwd)"
# Lancé depuis un hook, git impose ses variables : elles viseraient ce dépôt.
unset "${!GIT_@}"
BAC=$(mktemp -d)
trap 'rm -rf "$BAC"' EXIT
export GIT_CONFIG_GLOBAL="$BAC/gitconfig"
git config --global user.name Temoin
git config --global user.email temoin@example.invalid
git config --global init.defaultBranch main

echecs=0
ok() { echo "ok   $1"; }
ko() {
  echo "KO   $1"
  [ ! -f "$BAC/sortie" ] || sed 's/^/       /' "$BAC/sortie"
  echecs=$((echecs + 1))
}
verifier() { # titre, commande…
  local titre=$1
  shift
  if "$@"; then ok "$titre"; else ko "$titre"; fi
}

depot() { # nom : un dépôt muni des hooks de cette branche
  D="$BAC/$1"
  mkdir -p "$D/harness/hooks" "$D/scripts" "$D/frontend" "$D/backend/src"
  cp "$ICI"/pre-* "$D/harness/hooks/"
  cp "$SOURCES/scripts/install-hooks.sh" "$D/scripts/"
  # Remplace les tabulations, refuse un fichier marqué « ILLISIBLE ».
  cat >"$D/harness/hooks/formater.sh" <<'FAUX'
#!/usr/bin/env bash
cd "$1" || exit 1
! grep -rq ILLISIBLE . || exit 1
find . -type f -print0 | while IFS= read -r -d '' f; do
  mkdir -p "$2/$(dirname "$f")"
  tr '\t' ' ' <"$f" >"$2/$f"
done
FAUX
  chmod +x "$D/harness/hooks/formater.sh"
  cd "$D" || exit 1
  git init -q
  printf 'fn a() {}\n' >backend/src/a.rs
  printf 'un\ndeux\ntrois\nquatre\ncinq\nsix\nsept\nhuit\n' >backend/src/b.rs
  git add -A
  git commit -qm depart
  bash scripts/install-hooks.sh >"$BAC/sortie" 2>&1 || ko "installation des hooks"
}
commis() { git show --name-only --format= HEAD | sort | tr '\n' ' '; }
commiter() { git commit -qm "$1" >"$BAC/sortie" 2>&1; }

# ── pre-commit (#1141) ──────────────────────────────────────────────────────
depot commit
printf 'fn a()\t{ 1 }\n' >backend/src/a.rs
printf 'x\ty\n' >"frontend/nom à espace.ts"
git add backend "frontend/nom à espace.ts"
printf 'brouillon\n' >>backend/src/b.rs
printf 'jeton\n' >secret.txt
ln -s /ailleurs frontend/node_modules
commiter reformate
verifier "@happy le reformatage entre dans le commit" \
  test "$(git show HEAD:backend/src/a.rs)" = 'fn a() { 1 }'
verifier "@happy l'arbre de travail suit le reformatage" \
  test "$(cat backend/src/a.rs)" = 'fn a() { 1 }'
verifier "@edge un nom avec espace et accent est traité" \
  test "$(git show 'HEAD:frontend/nom à espace.ts')" = 'x y'
verifier "@negative un fichier modifié mais non indexé reste dehors" \
  test -z "$(git show --format= HEAD -- backend/src/b.rs)"
verifier "@security un secret et un lien non suivis restent dehors" \
  test "$(git status --porcelain | grep -c '^??')" = 2

git checkout -q -- backend/src/b.rs
sed -i 's/^un$/un\tbis/' backend/src/b.rs
git add backend/src/b.rs
sed -i 's/^huit$/huit\tbrouillon/' backend/src/b.rs
commiter partiel
verifier "@edge fichier indexé en partie : la part choisie est reformatée" \
  test "$(git show HEAD:backend/src/b.rs | sed -n '1p;8p' | tr '\n' '|')" = 'un bis|huit|'
verifier "@edge fichier indexé en partie : le brouillon reste dans l'arbre" \
  test "$(sed -n 8p backend/src/b.rs)" = "$(printf 'huit\tbrouillon')"

git checkout -q -- backend/src/b.rs
avant=$(git rev-parse HEAD)
echo ILLISIBLE >backend/src/c.rs
git add backend/src/c.rs
commiter illisible
verifier "@negative le formateur échoue : pas de commit" \
  test "$(git rev-parse HEAD)" = "$avant"
git rm -qf --cached backend/src/c.rs
rm backend/src/c.rs

git rm -q backend/src/a.rs
commiter suppression
verifier "@edge une suppression seule passe" test "$(commis)" = 'backend/src/a.rs '

[ "$echecs" = 0 ]
