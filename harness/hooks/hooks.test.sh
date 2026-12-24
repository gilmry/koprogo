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
export BAC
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
  cp "$SOURCES/harness/verifier-commit.sh" "$D/harness/"
  # Rouge si l'arbre qui le porte contient `defaut` ; relève les chevauchements.
  cat >"$D/harness/ci.sh" <<'FAUX'
#!/usr/bin/env bash
racine="$(cd "$(dirname "$0")/.." && pwd)"
mkdir "$BAC/en-cours" || { echo chevauchement >>"$BAC/joues"; exit 1; }
echo "$(git -C "$racine" rev-parse HEAD)" >>"$BAC/joues"
sleep "${DUREE:-0}"
rmdir "$BAC/en-cours"
[ ! -e "$racine/defaut" ]
FAUX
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

# ── pre-push (#1039) ────────────────────────────────────────────────────────
pousser() { git push -q origin "$@" >"$BAC/sortie" 2>&1; }
distant() { git -C "$BAC/distant.git" rev-parse --verify --quiet "$1"; }
joues() { grep -c . "$BAC/joues"; }
neuf() { # nom : un commit de plus sur la branche courante
  echo "$1" >"$1"
  git add "$1"
  git commit -qm "$1"
}

depot push
git init -q --bare "$BAC/distant.git"
git remote add origin "$BAC/distant.git"
: >"$BAC/joues"
pousser main
verifier "@happy push depuis l'arbre principal : le commit poussé est joué" \
  test "$(distant main) $(cat "$BAC/joues")" = "$(git rev-parse HEAD) $(git rev-parse HEAD)"
pousser main:copie
verifier "@edge commit déjà sur le distant : rien n'est rejoué" \
  test "$(joues) $(distant copie)" = "1 $(git rev-parse HEAD)"

git worktree add -q -b fautive "$BAC/voisin"
(cd "$BAC/voisin" && neuf defaut)
(cd "$BAC/voisin" && pousser fautive)
verifier "@negative défaut dans le seul worktree : push refusé" \
  test -z "$(distant fautive)"

git switch -qc saine
neuf sain
touch defaut
pousser saine
verifier "@happy défaut non commité dans l'arbre : le commit sain passe" \
  test "$(distant saine)" = "$(git rev-parse saine)"
rm defaut

(cd "$BAC/voisin" && git switch -qc gauche main && neuf gauche)
git switch -qc droite main
neuf droite
: >"$BAC/joues"
export DUREE=1
(cd "$BAC/voisin" && git push -q origin gauche >"$BAC/sortie-gauche" 2>&1) &
pousser droite
wait
unset DUREE
verifier "@edge deux worktrees poussent ensemble : l'un après l'autre" \
  test "$(distant gauche) $(distant droite)" = "$(git rev-parse gauche droite | tr '\n' ' ' | sed 's/ $//')"
verifier "@edge deux worktrees : aucun chevauchement" \
  test "$(joues) $(grep -c chevauchement "$BAC/joues")" = "2 0"

pousser --delete copie
verifier "@edge une suppression ne vérifie rien" test "$(joues) $(distant copie)" = "2 "

git rm -q --cached harness/ci.sh
git commit -qm ancienne
pousser droite
verifier "@negative branche sans harness/ci.sh : refus clair" \
  grep -q "n'a pas harness/ci.sh" "$BAC/sortie"

# ── preuve par commit (#1144) ───────────────────────────────────────────────
depot preuve
git init -q --bare "$BAC/coupe.git"
git remote add origin "$BAC/coupe.git"
preuves="$D/.git/koprogo-verif/preuves"
# Le distant refuse tout après le hook : la vérification passe, pas l'envoi.
printf '#!/bin/sh\nexit 1\n' >"$BAC/coupe.git/hooks/pre-receive"
chmod +x "$BAC/coupe.git/hooks/pre-receive"
: >"$BAC/joues"
pousser main
verifier "@edge envoi coupé après la vérification : jouée, rien d'envoyé" \
  test "$(joues) $(git -C "$BAC/coupe.git" branch | wc -l)" = "1 0"
rm "$BAC/coupe.git/hooks/pre-receive"
pousser main
verifier "@happy second push après une coupure : envoyé sans rejouer" \
  test "$(joues) $(git -C "$BAC/coupe.git" rev-parse main)" = "1 $(git rev-parse HEAD)"

prouve="$(git rev-parse HEAD)"
juger() { bash harness/verifier-commit.sh "${1:-HEAD}" >"$BAC/sortie" 2>&1; }
rejoue() { # commit : jugé vert, et les gates ont tourné une fois
  : >"$BAC/joues"
  juger "$1" && [ "$(joues)" = 1 ]
}
neuf suite
juger
git commit -q --amend -m "suite retouchée"
verifier "@negative commit retouché : tout est rejoué" rejoue HEAD

arbre="$(git rev-parse 'HEAD^{tree}')"
ailleurs="$(git commit-tree "$arbre" -p "$(git commit-tree "$arbre" -m base)" -m "suite retouchée")"
verifier "@edge même contenu, autre base : tout est rejoué" rejoue "$ailleurs"

neuf copiee
cp "$preuves/$prouve" "$preuves/$(git rev-parse HEAD)"
verifier "@security preuve copiée d'un autre commit : refusée" rejoue HEAD
neuf forgee
echo "$(date +%s) $(printf %064d 0)" >"$preuves/$(git rev-parse HEAD)"
verifier "@security preuve écrite à la main : refusée" rejoue HEAD
read -r _ signature <"$preuves/$prouve"
echo "$(($(date +%s) + 9)) $signature" >"$preuves/$prouve"
verifier "@security date d'une preuve retouchée : refusée" rejoue "$prouve"
verifier "@security la clé n'est lisible que par son propriétaire" \
  test "$(stat -c %a "$D/.git/koprogo-verif/cle")" = 600

neuf ancienne
juger
: >"$BAC/joues"
mkdir -p "$BAC/horloge"
printf '#!/bin/sh\necho $(($(/usr/bin/date +%%s) + 86401))\n' >"$BAC/horloge/date"
chmod +x "$BAC/horloge/date"
(PATH="$BAC/horloge:$PATH" juger)
verifier "@edge preuve de plus d'un jour : tout est rejoué" test "$(joues)" = 1

neuf defaut
: >"$BAC/joues"
juger
juger
verifier "@negative un rouge ne laisse aucune preuve" \
  test "$(joues) $(ls "$preuves" | grep -c "$(git rev-parse HEAD)")" = "2 0"

if grep -rq -- '--no-verify' "$ICI"/pre-* "$SOURCES/scripts/install-hooks.sh"; then
  ko "@security un hook conseille de se faire contourner"
else
  ok "@security aucun hook ne conseille --no-verify"
fi

[ "$echecs" = 0 ]
