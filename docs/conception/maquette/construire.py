"""Assemble la maquette : contrat recopié tel quel, situations contrôlées, droits tirés de la matrice, source/."""
import json
import re
import shutil
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from situations import SITUATIONS

ICI = Path(__file__).parent
CONTRAT = ICI / "../../../openapi/koprogo.openapi.json"
MATRICE = ICI / "../matrice-des-roles.md"
API = json.loads(CONTRAT.read_text(encoding="utf-8"))
PREFIXE = "/api/v1"
COLONNES = ["copro", "conseil", "commissaire", "syndic", "comptable", "delegue", "admin", "depannage"]

# La matrice est en retard sur le contrat. Le modèle et le PRD l'emportent : ces lignes la complètent.
COMPLEMENTS = {
    "PUT /acps/{acp}/preuves-du-syndic": {"syndic": "oui", "admin": "oui"},
    "POST /acps/{acp}/assemblees/{assemblee}/presences": {"copro": "partiel", "conseil": "partiel", "syndic": "oui"},
    "POST /acps/{acp}/assemblees/{assemblee}/points": {"copro": "partiel", "conseil": "partiel"},
    "POST /acps/{acp}/jugements": {"syndic": "oui", "admin": "oui"},
    "POST /acps/{acp}/pieces": {"copro": "partiel"},
}
ADMINISTRATRICE = ["POST /acps", "GET /personnes", "POST /personnes", "POST /depannages", "POST /depannages/{depannage}/fin"]


def routes():
    return {f"{v.upper()} {c.removeprefix(PREFIXE)}" for c, vs in API["paths"].items() for v in vs}


def droits():
    """Route -> colonne -> mot de la matrice, pour les routes du contrat."""
    table = {}
    for ligne in MATRICE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| [^|]+ \| `([A-Z]+ [^`]+)` \| (.+) \|$", ligne)
        mots = m and [x.strip() for x in m[2].split("|")]
        if m and len(mots) == len(COLONNES) and m[1] in routes():
            table[m[1]] = dict(zip(COLONNES, mots))
    for route, plus in COMPLEMENTS.items():
        table[route] = dict.fromkeys(COLONNES, "non") | table.get(route, {}) | plus
    return table


def controler():
    """Chaque situation écrite à la main obéit au schéma de sa route : aucun champ inventé."""
    ecarts = []
    for nom, (route, statut, valeur) in SITUATIONS.items():
        verbe, chemin = route.split(" ", 1)
        reponse = API["paths"][PREFIXE + chemin][verbe.lower()]["responses"].get(statut)
        if not reponse:
            ecarts.append(f"{nom} : {route} ne rend jamais {statut}")
            continue
        schema = {**reponse["content"]["application/json"]["schema"], "components": API["components"]}
        for e in Draft202012Validator(schema).iter_errors(valeur):
            ecarts.append(f"{nom} ({route} {statut}) : {'/'.join(map(str, e.path))} {e.message[:160]}")
    return ecarts


def cites():
    """Chaque situation que les parcours nomment existe."""
    texte = (ICI / "source/parcours.js").read_text(encoding="utf-8")
    mots = set(re.findall(r'(?:rend|refus|moi): "([a-z_0-9]+)"', texte))
    for bloc in re.findall(r"donnees: \{([^}]*)\}", texte) + re.findall(r"const MONDES = \{(.*?)\n\};", texte, re.S):
        mots |= {m for m in re.findall(r': "([a-z_0-9]+)"', bloc)}
    mondes = set(re.findall(r'\bde: "(\w+)"', texte))
    return [f"{m} : cité par un parcours, absent" for m in sorted(mots - set(SITUATIONS) - mondes)]


def main():
    sortie = Path(sys.argv[1])
    ecarts, table = controler() + cites(), droits()
    sans = {r for r in routes() if r.split(" ")[1].startswith("/acps/{acp}")} - set(table)
    if ecarts or sans:
        sys.exit("refusé :\n  - " + "\n  - ".join(ecarts + [f"{r} : aucun droit connu" for r in sorted(sans)]))
    shutil.copyfile(CONTRAT, sortie / "koprogo.openapi.json")
    donnees = {"situations": {n: {"route": r, "statut": s, "valeur": v} for n, (r, s, v) in SITUATIONS.items()},
               "droits": table, "administratrice": ADMINISTRATRICE}
    (sortie / "maquette/situations.json").write_text(
        json.dumps(donnees, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for f in sorted((ICI / "source").iterdir()):
        shutil.copyfile(f, sortie / "maquette" / ("index.html" if f.name == "page.html" else f.name))
    print(f"{len(SITUATIONS)} situations conformes, {len(routes())} opérations, {len(table)} lignes de droits")


main()
