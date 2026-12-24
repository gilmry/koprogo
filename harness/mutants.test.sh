#!/usr/bin/env bash
# Témoin de `mutants.py` : chaque verdict, sur une crate jetable d'une règle.
# Se joue dans l'image Rust du harnais (harness/mutants.sh).
set -uo pipefail
OUTIL="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/mutants.py"
BAC="$(mktemp -d)"
trap 'rm -rf "$BAC"' EXIT
export CARGO_TARGET_DIR="$BAC/target"
D="$BAC/depot"
mkdir -p "$D/src"
cat >"$D/Cargo.toml" <<'TOML'
[package]
name = "temoin"
version = "0.0.0"
edition = "2021"
TOML
cat >"$D/src/lib.rs" <<'RS'
pub fn majeur(age: u32) -> bool {
    age >= 18
}
pub fn libelle(nom: &str) -> &str {
    nom.trim()
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn borne() {
        assert!(majeur(18));
    }
    #[test]
    fn libelle_rendu() {
        assert!(libelle(" a ").contains('a'));
    }
    #[test]
    fn casse() {
        assert!(majeur(17));
    }
}
RS
(cd "$D" && cargo generate-lockfile --offline --quiet)
echecs=0
cas() { # titre, code attendu, motif attendu, avant, après, test, suite
  printf '[[mutant]]\nid = "M-1"\nprotege = "R-age"\nfichier = "src/lib.rs"\navant = "%s"\napres = "%s"\ntests = ["tests::%s"]\n%b\n' \
    "$4" "$5" "$6" "${7:-}" >"$D/catalogue.toml"
  local empreinte code=0
  empreinte="$(sha256sum "$D/src/lib.rs")"
  python3 "$OUTIL" --racine "$D" --copie "$BAC/copie" --catalogue catalogue.toml --crate . \
    ${OPTIONS:-} >"$BAC/sortie" 2>&1 || code=$?
  if [[ $code -eq $2 ]] && grep -q -- "$3" "$BAC/sortie" && [[ "$empreinte" == "$(sha256sum "$D/src/lib.rs")" ]]; then
    echo "ok   $1"
  else
    echo "FAIL $1 (code $code, attendu $2)"
    cat "$BAC/sortie"
    echecs=$((echecs + 1))
  fi
}
cas "@happy un mutant tué, le test est nommé" 0 "tué tests::borne" "age >= 18" "age > 18" borne
cas "@negative un survivant non déclaré est rouge et nommé" 1 "M-1.*SURVIVANT" "nom.trim()" "nom" libelle_rendu
SUIVI='attendu = "survivant"\nstory = "TST-10"'
cas "@happy un survivant déclaré, avec sa story" 0 "survivant TST-10" "nom.trim()" "nom" libelle_rendu "$SUIVI"
cas "@edge un survivant déclaré mais tué : ligne à jour" 1 "mais tué" "age >= 18" "age > 18" borne "$SUIVI"
cas "@negative un survivant sans story est refusé" 4 "nomme sa" "nom.trim()" "nom" libelle_rendu 'attendu = "survivant"'
cas "@edge une ligne mutée qui a disparu" 2 "trouvé 0 fois" "age >= 21" "age > 21" borne
cas "@security ne pas compiler n'est pas être tué" 3 "ne compile pas" "age >= 18" "age >= rien" borne
cas "@security un test déjà rouge ne prouve rien" 3 "code intact" "age >= 18" "age > 18" casse
cas "@security un test inexistant ne prouve rien" 3 "introuvables" "age >= 18" "age > 18" fantome
OPTIONS=--ancres
cas "@edge --ancres voit l'orphelin sans compiler" 2 "trouvé 0 fois" "age >= 21" "age > 21" borne
cas "@happy --ancres accepte un catalogue ancré" 0 "ancrage" "age >= 18" "age > 18" borne
[[ $echecs -eq 0 ]]
