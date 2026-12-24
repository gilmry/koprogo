"""Assemble la maquette : exemples du contrat + situations contrôlées + source/. Écrit sur la sortie."""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from situations import SITUATIONS

ICI = Path(__file__).parent
API = json.loads((ICI / "../../../openapi/koprogo.openapi.json").read_text(encoding="utf-8"))
PREFIXE = "/api/v1"


def reponses(route):
    """Statut -> contenu JSON, pour une route écrite « GET /acps/{acp} »."""
    verbe, chemin = route.split(" ", 1)
    op = API["paths"][PREFIXE + chemin][verbe.lower()]
    return {s: r["content"]["application/json"] for s, r in op["responses"].items()
            if "application/json" in r.get("content", {})}


def exemples():
    """Le premier exemple de réussite et chaque refus de règle, route par route."""
    ok, refus = {}, {}
    for chemin, verbes in API["paths"].items():
        for verbe in verbes:
            if verbe not in {"get", "post", "put", "delete"}:
                continue
            route = f"{verbe.upper()} {chemin.removeprefix(PREFIXE)}"
            for statut, contenu in reponses(route).items():
                valeurs = [contenu["example"]] if "example" in contenu else [
                    e["value"] for e in contenu.get("examples", {}).values()]
                if statut[0] == "2" and valeurs:
                    ok.setdefault(route, valeurs[0])
                elif statut in {"403", "404", "422"} and valeurs:
                    refus[f"{route} {statut}"] = valeurs[0]
    return ok, refus


def controler():
    """Chaque situation écrite à la main obéit au schéma de sa route : aucun champ inventé."""
    ecarts = []
    for nom, (route, statut, valeur) in SITUATIONS.items():
        schema = {**reponses(route)[statut]["schema"], "components": API["components"]}
        for e in Draft202012Validator(schema).iter_errors(valeur):
            ecarts.append(f"{nom} ({route} {statut}) : {'/'.join(map(str, e.path))} {e.message[:160]}")
    return ecarts


def main():
    ecarts = controler()
    if ecarts:
        sys.exit("situations hors contrat :\n  - " + "\n  - ".join(ecarts))
    ok, refus = exemples()
    donnees = {
        "exemples": ok,
        "refus": refus,
        "situations": {n: {"route": r, "valeur": v} for n, (r, _, v) in SITUATIONS.items()},
    }
    lire = lambda f: (ICI / "source" / f).read_text(encoding="utf-8")
    page = lire("page.html")
    page = page.replace("/*STYLE*/", lire("style.css"))
    page = page.replace("/*DONNEES*/", json.dumps(donnees, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    page = page.replace("/*SCRIPT*/", "\n".join(lire(f) for f in ("textes.js", "parcours.js", "moteur.js", "ecrans.js")))
    sys.stdout.write(page)
    print(f"{len(SITUATIONS)} situations conformes, {len(ok)} réponses et {len(refus)} refus repris du contrat", file=sys.stderr)


main()
