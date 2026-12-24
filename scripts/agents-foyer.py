#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Installe les agents de Foyer dans `.claude/agents/`, et vérifie qu'ils suivent.

Foyer livre un agent par rôle, plus `foyer-persona` qui joue n'importe quelle
persona. Leurs chemins partent de la racine de Foyer ; ici, Foyer est le
sous-module `.foyer`. Le script les réécrit, et rien d'autre : la méthode reste
dans le sous-module.

Usage :
    python3 scripts/agents-foyer.py              # (ré)installe
    python3 scripts/agents-foyer.py --verifier   # code 1 si une copie a dérivé
"""
import os
import re
import sys

DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOYER = os.path.join(DEPOT, ".foyer")
SOURCE = os.path.join(FOYER, "pilote", "adapters", "claude", "agents")
CIBLE = os.path.join(DEPOT, ".claude", "agents")
CHEMIN = re.compile(r"(?<![\w./-])(?=(?:pilote|skills|personas|bmad|tools)/)")
NOTE = ("\nDans KoproGo, Foyer est le sous-module `.foyer` et le registre d'état est "
        "`RELEASE.md`.\nSi `.foyer/pilote/` est vide, arrête-toi : "
        "`git submodule update --init --recursive`.\nLes règles de "
        "`.claude/rules/CRITICAL.md` priment.\n")


def attendus():
    for nom in sorted(os.listdir(SOURCE)):
        if nom.startswith("foyer-") and nom.endswith(".md"):
            with open(os.path.join(SOURCE, nom), encoding="utf-8") as f:
                yield nom, CHEMIN.sub(".foyer/", f.read()).rstrip() + "\n" + NOTE


def chemins_morts(texte):
    """Les chemins cités, sans joker ni gabarit, qui n'existent pas."""
    return [c for c in re.findall(r"\.foyer/[\w./-]+\.md", texte)
            if not os.path.exists(os.path.join(DEPOT, c))]


def main():
    if not os.path.isdir(SOURCE):
        print(".foyer vide : git submodule update --init --recursive", file=sys.stderr)
        return 1
    fautes, voulus = [], dict(attendus())
    for nom, texte in voulus.items():
        fautes += [f"{nom} cite {c}, absent" for c in chemins_morts(texte)]
        cible = os.path.join(CIBLE, nom)
        if "--verifier" not in sys.argv:
            with open(cible, "w", encoding="utf-8") as f:
                f.write(texte)
            continue
        try:
            with open(cible, encoding="utf-8") as f:
                if f.read() != texte:
                    fautes.append(f"{nom} a dérivé de Foyer")
        except OSError:
            fautes.append(f"{nom} n'est pas installé")
    fautes += [f"{n} n'existe plus dans Foyer" for n in sorted(os.listdir(CIBLE))
               if n.startswith("foyer-") and n not in voulus]
    print("\n".join(fautes) or f"{len(voulus)} agents Foyer en place",
          file=sys.stderr if fautes else sys.stdout)
    return 1 if fautes else 0


if __name__ == "__main__":
    raise SystemExit(main())
