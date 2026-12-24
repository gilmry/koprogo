"""Contrôles des documents de conception : contrat d'API, traçabilité, stories, matrice, liens.

Chaque fonction rend la liste des écarts. Liste vide : rien à signaler.
`test_verifier.py` plante un défaut par contrôle et exige qu'il soit vu.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path

from jsonschema import Draft202012Validator
from openapi_spec_validator import OpenAPIV31SpecValidator

VERBES = ("get", "post", "put", "patch", "delete")
CLASSES = ("@happy", "@negative", "@edge", "@security")
MAX_OPERATIONS = 80  # seuil du brief, § 13 : au-delà, on revoit le périmètre
# Règles des vingt lots et plus : écrites dans le modèle, hors de la 0.1.0.
HORS_0_1_0 = {"B10", "G20", "K1", "K2", "K3", "K4"}
CHAMPS = ("En tant que", "Exigences", "Points d'API", "Après", "Couches", "Critère", "Tests")
CASES = {"oui", "non", "soi", "confié", "décision", "partiel"}
INCREMENT = {"0": 0, "1": 1, "2": 1, "3": 1, "4": 2, "5": 3, "6": 4}  # par epic


def operations(api):
    for chemin, noeud in api["paths"].items():
        for verbe in VERBES:
            if verbe in noeud:
                yield f"{verbe.upper()} {chemin}", noeud[verbe]


def court(route):
    """Les documents écrivent les routes sans leur préfixe de version."""
    return route.replace(" /api/v1/", " /")


def references(noeud):
    if isinstance(noeud, dict):
        if isinstance(noeud.get("$ref"), str):
            yield noeud["$ref"]
        for valeur in noeud.values():
            yield from references(valeur)
    elif isinstance(noeud, list):
        for valeur in noeud:
            yield from references(valeur)


def resout(api, ref):
    noeud = api
    for cle in ref.removeprefix("#/").split("/"):
        if not isinstance(noeud, dict) or cle not in noeud:
            return False
        noeud = noeud[cle]
    return ref.startswith("#/")


def verifier_openapi(api):
    # La bibliothèque ne signale pas une référence vers un schéma inexistant.
    cassees = sorted({r for r in references(api) if not resout(api, r)})
    if cassees:
        return [f"référence inconnue : {r}" for r in cassees]
    try:
        return [e.message[:200] for e in OpenAPIV31SpecValidator(api).iter_errors()]
    except Exception as e:  # un contrat trop cassé fait lever la bibliothèque
        return [f"illisible, {type(e).__name__} : {e}"]


def verifier_contrat(api):
    """Ce que KoproGo exige en plus d'un document OpenAPI valide."""
    ecarts = []
    ops = list(operations(api))
    if len(ops) > MAX_OPERATIONS:
        ecarts.append(f"{len(ops)} points d'API, plafond {MAX_OPERATIONS}")

    for nom, schema in api["components"]["schemas"].items():
        if schema.get("type") == "object" and schema.get("additionalProperties") is not False:
            ecarts.append(f"schéma {nom} : un champ inconnu serait accepté")

    for ou, op in ops:
        contenus = [("demande", op.get("requestBody", {}).get("content", {}))]
        contenus += [(code, r.get("content", {})) for code, r in op["responses"].items()]
        for code, contenu in contenus:
            json_ = contenu.get("application/json")
            if json_ is None:
                continue
            if "example" not in json_:
                ecarts.append(f"{ou} [{code}] : pas d'exemple")
                continue
            schema = {**json_["schema"], "components": api["components"]}
            for e in Draft202012Validator(schema).iter_errors(json_["example"]):
                ecarts.append(f"{ou} [{code}] : exemple non conforme, {e.message[:120]}")

    if re.search(r"organi[sz]ation", json.dumps(api, ensure_ascii=False), re.I):
        ecarts.append("le mot « organisation » est banni du contrat (ADR 0062)")
    return ecarts


def verifier_tracabilite(modele, prd, api):
    """Règle du modèle -> exigence du PRD -> tests et point d'API."""
    ecarts = []
    regles = set(re.findall(r"^- \*\*([TMABGCSK]\d+(?: bis)?)\.\*\*", modele, re.M))
    blocs = {b[:6]: b for b in re.split(r"^#### ", prd, flags=re.M)[1:]}
    if not regles or not blocs:
        return ["aucune règle ou aucune exigence lue : le format a changé"]

    trace = {}
    for ligne in prd[prd.index("| Règles | Exigences |") :].splitlines():
        cases = [c.strip() for c in ligne.strip("|").split("|")]
        if len(cases) == 2 and re.search(r"FR-\d", cases[1]):
            trace.update({r.strip(): cases[1] for r in cases[0].split(",")})

    ecarts += [f"règle {r} sans exigence" for r in sorted(regles - set(trace) - HORS_0_1_0)]
    ecarts += [f"règle {r} citée mais absente du modèle" for r in sorted(set(trace) - regles)]
    for regle, fr in trace.items():
        bloc = blocs.get(fr)
        citees = bloc and re.search(r"\*\*Règles\*\* :(.*?)\.\s+\*\*", bloc, re.S)
        if not citees or regle not in [
            x.strip() for x in re.sub(r"\s+", " ", citees.group(1)).split(",")
        ]:
            ecarts.append(f"règle {regle} absente de {fr}")
    for fr, bloc in blocs.items():
        ecarts += [f"{fr} : {c} attendu une fois" for c in CLASSES if bloc.count(f"`{c}`") != 1]

    servies = {x for _, op in operations(api) for x in op["x-exigences"]}
    ecarts += [f"{fr} sans point d'API" for fr in sorted(set(blocs) - servies)]
    ecarts += [f"{fr} servie mais absente du PRD" for fr in sorted(servies - set(blocs))]
    return ecarts


def verifier_stories(texte, prd, archi, api):
    """Chaque exigence, risque et point d'API a sa story ; l'ordre est tenable."""
    ecarts = []
    morceaux = re.split(r"^### (\d+\.\d+) : ", texte, flags=re.M)[1:]
    if not morceaux:
        return ["aucune story lue : le format a changé"]
    numeros, corps = morceaux[::2], morceaux[1::2]
    ecarts += [f"{n} écrite deux fois" for n in sorted({n for n in numeros if numeros.count(n) > 1})]

    routes = {court(ou): set(op["x-exigences"]) for ou, op in operations(api)}
    creees, citees, apres = [], set(), {}
    for n, bloc in zip(numeros, corps):
        champs = dict(re.findall(r"^- \*\*([^*]+)\*\* ?:? ?(.*(?:\n  (?!- ).*)*)", bloc, re.M))
        champs = {c.replace("qu'", "que"): texte_ for c, texte_ in champs.items()}
        ecarts += [f"{n} : {c} absent" for c in CHAMPS if c not in champs]
        ecarts += [
            f"{n} : {c} attendu une fois"
            for c in CLASSES
            if len(re.findall(rf"^  - `{c}` : \S", bloc, re.M)) != 1
        ]
        exigences = set(re.findall(r"(?:FR|SEC)-\d{3}", champs.get("Exigences", "")))
        citees |= exigences
        api_ = champs.get("Points d'API", "")
        for route in [] if api_.startswith("aucun") else re.findall(r"`([^`]+)`", api_):
            creees.append(route)
            if route not in routes:
                ecarts.append(f"{n} : {route} absente du contrat")
            elif not routes[route] & exigences:
                ecarts.append(f"{n} : {route} ne sert aucune exigence de la story")
        apres[n] = re.findall(r"\d+\.\d+", champs.get("Après", ""))

    voulues = set(re.findall(r"^#### (FR-\d{3})", prd, re.M))
    voulues |= set(re.findall(r"^\| \*\*(SEC-\d{3})\*\*", archi, re.M))
    ecarts += [f"{x} sans story" for x in sorted(voulues - citees)]
    ecarts += [f"{x} inconnue" for x in sorted(citees - voulues)]
    ecarts += [f"{r} sans story" for r in sorted(set(routes) - set(creees))]
    ecarts += [f"{r} créée deux fois" for r in sorted({r for r in creees if creees.count(r) > 1})]

    for n, avant in apres.items():
        for a in avant:
            if a not in apres:
                ecarts.append(f"{n} : prérequis {a} inconnu")
            elif INCREMENT[a[0]] > INCREMENT[n[0]]:
                ecarts.append(f"{n} attend {a}, d'un incrément suivant")
    faites, reste = set(), {n: set(a) & set(apres) for n, a in apres.items()}
    while pretes := {n for n, a in reste.items() if a <= faites}:
        faites |= pretes
        reste = {n: a for n, a in reste.items() if n not in pretes}
    if reste:
        ecarts.append(f"prérequis en boucle : {', '.join(sorted(reste))}")
    return ecarts


def verifier_matrice(texte, api):
    """Chaque point d'API a sa ligne ; dans une ACP, chaque rôle a sa case."""
    ecarts, vues = [], []
    for ligne in texte.splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        route = len(cases) > 2 and re.fullmatch(r"`([A-Z]+ /\S*)`", cases[1])
        if not route:
            continue
        vues.append(route[1])
        if "/acps/{acp}" not in route[1]:
            continue
        if len(cases) != 10:
            ecarts.append(f"{route[1]} : 8 cases attendues, {len(cases) - 2} lues")
        ecarts += [f"{route[1]} : case illisible « {c} »" for c in cases[2:] if c not in CASES]
        # Sans titre, seule l'administratrice passe : au registre ou en dépannage.
        op = api["paths"].get(f"/api/v1{route[1].split()[1]}", {}).get(route[1].split()[0].lower())
        if op and len(cases) == 10:
            facultatif = {"$ref": "#/components/parameters/TitreIdFacultatif"} in op["parameters"]
            exige = {"$ref": "#/components/parameters/TitreId"} in op["parameters"]
            sans_titre = cases[8:] != ["non", "non"]
            if sans_titre and not (facultatif and not exige):
                ecarts.append(f"{route[1]} : titre exigé, mais l'administratrice y a droit")
            elif not sans_titre and not (exige and not facultatif):
                ecarts.append(f"{route[1]} : titre facultatif, mais l'administratrice n'y a pas droit")
    routes = {court(ou) for ou, _ in operations(api)}
    ecarts += [f"{r} absente de la matrice" for r in sorted(routes - set(vues))]
    ecarts += [f"{r} absente du contrat" for r in sorted(set(vues) - routes)]
    ecarts += [f"{r} écrite {vues.count(r)} fois" for r in sorted(set(vues)) if vues.count(r) > 1]
    return ecarts


def ancre(titre):
    titre = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titre).replace("`", "").replace("*", "")
    titre = unicodedata.normalize("NFC", titre.strip().lower())
    return re.sub(r"[^\w\- ]", "", titre).replace(" ", "-")


def verifier_liens(racine, fichiers):
    """Liens relatifs des fichiers Markdown : la cible existe, l'ancre aussi."""
    ecarts = []
    for f in fichiers:
        texte = re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)
        for lien in re.findall(r"\]\(([^)\s]+)\)", texte):
            if re.match(r"[a-z]+:", lien):
                continue
            chemin, _, fragment = lien.partition("#")
            cible = (f.parent / chemin).resolve() if chemin else f
            ou = f"{f.relative_to(racine)} : {lien}"
            if not cible.exists():
                ecarts.append(f"lien cassé, {ou}")
            elif fragment and cible.suffix == ".md":
                titres = re.findall(r"^#+ (.+)$", cible.read_text(encoding="utf-8"), re.M)
                if fragment not in {ancre(t) for t in titres}:
                    ecarts.append(f"ancre inconnue, {ou}")
    return ecarts


def lire(racine):
    api = json.loads((racine / "openapi/koprogo.openapi.json").read_text(encoding="utf-8"))
    modele = (racine / "docs/domaine/modele-de-domaine.md").read_text(encoding="utf-8")
    prd = (racine / "docs/conception/prd.md").read_text(encoding="utf-8")
    # `.claude` et `.foyer` ont leur propre cycle de vie.
    md = [f for f in racine.rglob("*.md") if not {".claude", ".foyer", ".git"} & set(f.parts)]
    return api, modele, prd, md


def lire_stories(racine):
    archi = (racine / "docs/conception/architecture.md").read_text(encoding="utf-8")
    epics = sorted((racine / "docs/conception/stories").glob("[0-9]-*.md"))
    return archi, "\n".join(f.read_text(encoding="utf-8") for f in epics)


def main(racine):
    api, modele, prd, md = lire(racine)
    archi, stories = lire_stories(racine)
    matrice = (racine / "docs/conception/matrice-des-roles.md").read_text(encoding="utf-8")
    openapi = verifier_openapi(api)
    rouge = False
    for nom, ecarts in (
        ("openapi", openapi),
        # Un document invalide ne se lit pas plus loin.
        ("contrat", [] if openapi else verifier_contrat(api)),
        ("tracabilite", [] if openapi else verifier_tracabilite(modele, prd, api)),
        ("stories", [] if openapi else verifier_stories(stories, prd, archi, api)),
        ("matrice", [] if openapi else verifier_matrice(matrice, api)),
        ("liens", verifier_liens(racine, md)),
    ):
        print(f"{nom} : {'ROUGE' if ecarts else 'vert'}")
        for e in ecarts:
            print(f"  - {e}")
        rouge = rouge or bool(ecarts)
    return int(rouge)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
