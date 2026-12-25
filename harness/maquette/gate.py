"""Ce que vaut la couverture de la maquette v2 dans la CI.

Tant que OBLIGATOIRE est faux, un trou se lit à chaque passage et ne bloque pas. Trois choses bloquent toujours : un
contrôle qui plante, un contrôle qui n'a rien contrôlé, et un contrôle devenu vert que l'on dit encore facultatif.
"""

import subprocess
import sys
from pathlib import Path

# Vrai depuis que les écrans suivent la conception du 25 décembre 2026. Le remettre à faux est un choix du Chercheur UX,
# à écrire dans son journal : tant qu'il l'est, un trou s'affiche sans bloquer.
OBLIGATOIRE = True

VERT, ROUGE, INFORME = 0, 1, 3
SUJET = "docs/conception/maquette/v2"
CONTROLES = (("test_couverture.py", "\nRan "), ("couverture.py", "\ncouverture : "))


def juger(resultats, obligatoire):
    """[(nom, code, sortie, verdict attendu dans la sortie)] -> (code du gate, phrase)."""
    for nom, code, sortie, verdict in resultats:
        if verdict not in sortie or "\nRan 0 tests" in sortie:
            return ROUGE, f"maquette : ROUGE, {nom} n'a rien contrôlé"
    rouges = [nom for nom, code, *_ in resultats if code]
    if not rouges:
        if obligatoire:
            return VERT, "maquette : vert"
        return ROUGE, "maquette : ROUGE, tout est vert mais OBLIGATOIRE est faux dans harness/maquette/gate.py"
    if obligatoire:
        return ROUGE, f"maquette : ROUGE, {' et '.join(rouges)}"
    return INFORME, (
        f"maquette : ROUGE, {' et '.join(rouges)}. PAS ENCORE OBLIGATOIRE : les écrans suivent un contrat plus ancien. "
        "Ce gate le devient après la passe du Chercheur UX (ADR 0068, onzième amendement)."
    )


def main(racine):
    resultats = []
    for nom, verdict in CONTROLES:
        x = subprocess.run(
            [sys.executable, "-B", nom],
            cwd=racine / SUJET,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        print(f"· {nom}, code {x.returncode}\n{x.stdout}", flush=True)
        resultats.append((nom, x.returncode, "\n" + x.stdout, verdict))
    code, phrase = juger(resultats, OBLIGATOIRE)
    print(phrase)
    return code


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
