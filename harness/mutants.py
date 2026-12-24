#!/usr/bin/env python3
"""Gate `mutants` : mutants déclarés (TST-15, ADR Foyer « mutants déclarés »).

Chaque mutant du catalogue casse une règle écrite. Le gate l'applique sur une
COPIE du dépôt, rejoue les tests qu'il nomme, et compare :

- `attendu = "tué"` (par défaut) : un test doit rougir ;
- `attendu = "survivant"` avec `story` : trou de preuve connu et suivi.

Rouge dès que la réalité diffère de la déclaration, dans un sens ou dans
l'autre. Une erreur de compilation ne compte pas comme un mutant tué.

Codes : 0 vert ; 1 verdict contraire ; 2 orphelin (`avant` ne figure pas
exactement une fois) ; 3 sélection ou mutant invalide ; 4 catalogue mal formé.
Joué dans l'image Rust du harnais. Bibliothèque standard seulement.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

PROTEGE = re.compile(r"^(SEC-\d+|R-[\w.-]+|FR-\d+|ADR-\d+)$")
IDENT = re.compile(r"^M-[\w.-]+$")
STORY = re.compile(r"^([A-Z]+-\d+|#\d+)$")
CLES = ("id", "protege", "fichier", "avant", "apres", "tests")
MAX_PAR_EXIGENCE = 5
EXCLUS = {".git", "node_modules", "target", "rapports"}


def lire(chemin: Path, racine: Path) -> tuple[list[dict], list[str]]:
    try:
        mutants = tomllib.loads(chemin.read_text(encoding="utf-8")).get("mutant", [])
    except (OSError, tomllib.TOMLDecodeError) as e:
        return [], [f"catalogue illisible : {e}"]
    if not mutants:
        return [], ["catalogue vide : rien ne serait prouvé"]
    erreurs: list[str] = []
    vus: set[str] = set()
    par_exigence: dict[str, int] = {}
    for m in mutants:
        nom = m.get("id", "?")
        manquantes = [c for c in CLES if not m.get(c)]
        if manquantes:
            erreurs.append(f"{nom} : clés absentes ou vides : {', '.join(manquantes)}")
            continue
        if not IDENT.match(nom) or nom in vus:
            erreurs.append(f"{nom} : identifiant en double ou hors forme M-…")
        vus.add(nom)
        if not PROTEGE.match(m["protege"]):
            erreurs.append(f"{nom} : `protege` nomme SEC-…, R-…, FR-… ou ADR-…")
        par_exigence[m["protege"]] = par_exigence.get(m["protege"], 0) + 1
        if m["avant"] == m["apres"]:
            erreurs.append(f"{nom} : `avant` et `apres` identiques")
        attendu = m.setdefault("attendu", "tué")
        if attendu not in ("tué", "survivant"):
            erreurs.append(f"{nom} : `attendu` vaut « tué » ou « survivant »")
        if attendu == "survivant" and not STORY.match(m.get("story", "")):
            erreurs.append(f"{nom} : un survivant déclaré nomme sa `story`")
        if not (racine / m["fichier"]).is_file():
            erreurs.append(f"{nom} : fichier introuvable : {m['fichier']}")
    for exigence, n in par_exigence.items():
        if n > MAX_PAR_EXIGENCE:
            erreurs.append(f"{exigence} : {n} mutants, {MAX_PAR_EXIGENCE} au plus")
    return mutants, erreurs


def defaut_d_ancrage(m: dict, racine: Path) -> str:
    n = (racine / m["fichier"]).read_text(encoding="utf-8").count(m["avant"])
    return "" if n == 1 else f"`avant` trouvé {n} fois dans {m['fichier']}"


def tests_absents(m: dict, racine: Path) -> list[str]:
    source = (racine / m["fichier"]).read_text(encoding="utf-8")
    return [t for t in m["tests"] if not re.search(rf"\bfn {re.escape(t.split('::')[-1])}\b", source)]


def cargo(crate: Path, *args: str) -> tuple[int, str]:
    fini = subprocess.run(["cargo", "test", "--locked", "--lib", "--all-features", *args],
                          cwd=crate, capture_output=True, text=True)
    return fini.returncode, fini.stdout + fini.stderr


def jouer(crate: Path, tests: list[str]) -> tuple[str, str]:
    """« vert », « rouge » ou « invalide », avec le détail."""
    code, sortie = cargo(crate, "--no-run")
    if code != 0:
        return "invalide", "ne compile pas :\n" + sortie[-1500:]
    code, sortie = cargo(crate, "--", "--exact", *tests)
    joues = re.search(r"^running (\d+) tests?$", sortie, re.M)
    if not joues or int(joues[1]) != len(tests):
        return "invalide", f"{joues[1] if joues else 0} test joué sur {len(tests)} nommés"
    if code == 0:
        return "vert", ""
    rouges = re.findall(r"^test (\S+) .*FAILED$", sortie, re.M)
    return ("rouge", ", ".join(rouges)) if rouges else ("invalide", sortie[-1500:])


def verdict(m: dict, copie: Path, crate: Path) -> tuple[int, str]:
    cible = copie / m["fichier"]
    intact = cible.read_text(encoding="utf-8")
    cible.write_text(intact.replace(m["avant"], m["apres"]), encoding="utf-8")
    try:
        etat, detail = jouer(crate, m["tests"])
    finally:
        cible.write_text(intact, encoding="utf-8")
    if etat == "invalide":
        return 3, f"mutant invalide, {detail}"
    obtenu = "tué" if etat == "rouge" else "survivant"
    if obtenu == m["attendu"]:
        return 0, f"{obtenu} {detail or m.get('story', '')}"
    if obtenu == "survivant":
        return 1, "SURVIVANT : la règle est cassée et aucun test ne rougit"
    return 1, f"déclaré survivant ({m['story']}) mais tué : mettre la ligne à jour"


def main() -> int:
    p = argparse.ArgumentParser(description="Mutants déclarés")
    p.add_argument("--racine", type=Path, required=True)
    p.add_argument("--copie", type=Path, help="dossier de travail, effacé puis recréé")
    p.add_argument("--catalogue", default="backend/tests/mutants/catalogue.toml")
    p.add_argument("--crate", default="backend")
    p.add_argument("--ancres", action="store_true", help="vérifier le catalogue sans rien compiler")
    a = p.parse_args()

    mutants, erreurs = lire(a.racine / a.catalogue, a.racine)
    if erreurs:
        print("mutants : 🔴 catalogue mal formé", *erreurs, sep="\n  ")
        return 4
    pire = 0
    for m in mutants:
        if defaut := defaut_d_ancrage(m, a.racine):
            print(f"  🔴 {m['id']} orphelin : {defaut}")
            pire = max(pire, 2)
        if absents := tests_absents(m, a.racine):
            print(f"  🔴 {m['id']} : tests introuvables dans {m['fichier']} : {', '.join(absents)}")
            pire = max(pire, 3)
    if pire or a.ancres:
        print(f"mutants : {'🔴' if pire else '🟢'} {len(mutants)} déclarés, ancrage vérifié")
        return pire

    if a.copie is None:
        p.error("--copie est requis pour jouer les mutants")
    shutil.rmtree(a.copie, ignore_errors=True)
    # Dates neuves : cargo juge la fraîcheur à la date, et le cache peut
    # contenir le binaire d'un mutant précédent.
    shutil.copytree(a.racine, a.copie, copy_function=shutil.copyfile, symlinks=True,
                    ignore=lambda _, noms: [n for n in noms if n in EXCLUS])
    crate = a.copie / a.crate
    etat, detail = jouer(crate, sorted({t for m in mutants for t in m["tests"]}))
    if etat != "vert":
        print(f"mutants : 🔴 sélection non verte sur le code intact : {detail}")
        return 3
    for m in mutants:
        code, texte = verdict(m, a.copie, crate)
        print(f"  {'🔴' if code else 'ok'} {m['id']} ({m['protege']}) : {texte}", flush=True)
        pire = max(pire, code)
    print(f"mutants : {'🔴' if pire else '🟢'} {len(mutants)} joués")
    return pire


if __name__ == "__main__":
    os.environ.setdefault("CARGO_PROFILE_TEST_DEBUG", "0")
    sys.exit(main())
