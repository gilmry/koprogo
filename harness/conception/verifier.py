"""Contrôles des documents de conception : contrat d'API, traçabilité, stories, matrice,
parcours, calculs des exemples, liens.

Chaque fonction rend la liste des écarts. Liste vide : rien à signaler.
`test_verifier.py` plante un défaut par contrôle et exige qu'il soit vu.
"""

import json
import re
import sys
import unicodedata
from datetime import date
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


def valeurs(contenu):
    """Les exemples d'un contenu, « example » ou « examples ». Le premier sert aux autres calculs."""
    if "example" in contenu:
        return [contenu["example"]]
    return [e.get("value") for e in contenu.get("examples", {}).values()]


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
            if not valeurs(json_):
                ecarts.append(f"{ou} [{code}] : pas d'exemple")
                continue
            if "example" in json_ and "examples" in json_:
                ecarts.append(f"{ou} [{code}] : « example » et « examples » s'excluent")
            schema = {**json_["schema"], "components": api["components"]}
            for x in valeurs(json_):
                for e in Draft202012Validator(schema).iter_errors(x):
                    ecarts.append(f"{ou} [{code}] : exemple non conforme, {e.message[:120]}")

    if re.search(r"organi[sz]ation", json.dumps(api, ensure_ascii=False), re.I):
        ecarts.append("le mot « organisation » est banni du contrat (ADR 0062)")
    return ecarts


def verifier_tracabilite(modele, prd, api):
    """Règle du modèle -> exigence du PRD -> tests et point d'API."""
    ecarts = []
    regles = regles_du_modele(modele)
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


COLONNES = (
    "copro", "conseil", "commissaire", "syndic", "comptable", "delegue", "admin", "depannage",
)  # fmt: skip


def deplie(api, schema):
    """Suit les références et fond les morceaux d'un `allOf`."""
    while "$ref" in schema:
        nom = schema["$ref"].split("/")[-1]
        schema = api["components"]["schemas"][nom]
    if "allOf" in schema:
        fondu = {k: x for k, x in schema.items() if k != "allOf"}
        for morceau in map(lambda m: deplie(api, m), schema["allOf"]):
            proprietes = {**morceau.get("properties", {}), **fondu.get("properties", {})}
            requis = [*fondu.get("required", []), *morceau.get("required", [])]
            fondu = {**morceau, **fondu, "properties": proprietes, "required": requis}
        return fondu
    return schema


def a_le_champ(api, schema, chemin):
    """`elements.piece` : les listes se traversent sans se dire."""
    schema = deplie(api, schema)
    choix = schema.get("oneOf") or schema.get("anyOf")
    if choix:
        return any(a_le_champ(api, s, chemin) for s in choix)
    if not chemin:
        return True
    if schema.get("type") == "array":
        return a_le_champ(api, schema["items"], chemin)
    suite = schema.get("properties", {}).get(chemin[0])
    return suite is not None and a_le_champ(api, suite, chemin[1:])


def identifiants_exiges(api, schema, avant=()):
    schema = deplie(api, schema)
    if schema.get("type") == "array":
        if schema.get("minItems") or not avant:
            yield from identifiants_exiges(api, schema["items"], avant)
        return
    if schema.get("format") == "uuid":
        yield ".".join(avant)
    for nom in schema.get("required", []):
        if nom in schema.get("properties", {}):
            yield from identifiants_exiges(api, schema["properties"][nom], (*avant, nom))


def lignes_de_matrice(texte):
    """Route -> cases des rôles dans une ACP, ou texte de la colonne « Qui » ailleurs."""
    for ligne in texte.splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        route = len(cases) > 2 and re.fullmatch(r"`([A-Z]+ /\S*)`", cases[1])
        if route:
            dans_acp = len(cases) == 10
            yield route[1], dict(zip(COLONNES, cases[2:])) if dans_acp else cases[2]


def liste(valeur):
    return [valeur] if isinstance(valeur, str) else list(valeur)


def regles_du_modele(modele):
    return set(re.findall(r"^- \*\*([TMABGCSK]\d+(?: bis)?)\.\*\*", modele, re.M))


def flux_du_prd(prd):
    """Le tableau « Documentation vivante » : numéro -> nom et exigences."""
    trouves = re.findall(r"^\| (\d+)\. ([^|]+?) \| (FR-[^|]+?) \| \d+ \|$", prd, re.M)
    for numero, nom, texte in trouves:
        exigences = set()
        for debut, fin in re.findall(r"(\d{3})(?: à (\d{3}))?", texte):
            exigences |= {f"FR-{n:03}" for n in range(int(debut), int(fin or debut) + 1)}
        yield int(numero), nom, exigences


def verifier_parcours(doc, api, matrice, modele, prd):
    """Chaque appel est permis, et n'envoie que ce que cette personne a reçu."""
    ecarts, joues = [], set()
    ops = {court(ou): op for ou, op in operations(api)}
    droits = dict(lignes_de_matrice(matrice))
    regles = regles_du_modele(modele) | set(re.findall(r"^#### (FR-\d{3})", prd, re.M))
    par_numero = {p["numero"]: p for p in doc["parcours"]}
    servies = {n: set() for n in par_numero}
    savoirs, en_cours = {}, set()

    def permis(ou, qui, etape, route):
        """La case de la matrice, pour le titre annoncé ou pour l'administratrice."""
        case = droits.get(route)
        if case is None:
            return [f"{ou} : absente de la matrice"]
        if qui in doc["sans_compte"]:
            return [] if "lien" in str(case) else [f"{ou} : {qui} n'a pas de compte"]
        if isinstance(case, str):
            if case == "l'administratrice" and qui != doc["administratrice"]:
                return [f"{ou} : réservé à l'administratrice"]
            return []
        if "titre" in etape:
            titre = doc["titres"].get(etape["titre"], {})
            if titre.get("personne") != qui:
                return [f"{ou} : {etape['titre']} n'est pas à {qui}"]
            role = titre["role"]
        elif qui != doc["administratrice"]:
            return [f"{ou} : {qui} agit sans titre"]
        else:
            role = "depannage" if "depannage" in etape else "admin"
        mot = case.get(role, "non")
        if mot == "non":
            return [f"{ou} : la matrice refuse ({role})"]
        selon = [r.strip() for r in etape.get("selon", "").split(",") if r.strip()]
        inconnues = [f"{ou} : règle {r} inconnue" for r in selon if r not in regles]
        if mot in ("partiel", "confié", "décision") and not selon:
            return [f"{ou} : la matrice demande une règle ({mot})"]
        if mot in ("oui", "soi") and selon:
            return [f"{ou} : règle citée pour rien ({mot})"]
        return inconnues

    def jouer(numero):
        if numero in savoirs:
            return savoirs[numero]
        if numero in en_cours:
            ecarts.append(f"parcours {numero} en boucle")
            return {}
        en_cours.add(numero)
        parcours, sait = par_numero[numero], {}
        for avant in parcours["apres"]:
            if avant not in par_numero:
                ecarts.append(f"parcours {numero} : parcours {avant} inconnu")
                continue
            for qui, noms in jouer(avant).items():
                sait.setdefault(qui, set()).update(noms)

        for rang, etape in enumerate(parcours["etapes"], 1):
            qui = etape["qui"]
            connus = sait.setdefault(qui, set())
            ou = f"parcours {numero}, étape {rang}"
            if "transmet" in etape:
                ignores = [x for x in etape["transmet"] if x not in connus]
                ecarts.extend(f"{ou} : {qui} ne connaît pas {x} (transmis)" for x in ignores)
                sait.setdefault(etape["a"], set()).update(etape["transmet"])
                continue
            route = etape["appel"]
            ou += f", {route}"
            op = ops.get(route)
            if op is None:
                ecarts.append(f"{ou} : absente du contrat")
                continue
            joues.add(route)
            servies[numero] |= set(op["x-exigences"])
            ecarts.extend(permis(ou, qui, etape, route))

            chemin = {"acp": "acp", **etape.get("chemin", {})}
            utilises = []
            for nom in re.findall(r"\{(\w+)\}", route):
                if nom in chemin:
                    utilises.append((chemin[nom], f"chemin {nom}"))
                else:
                    ecarts.append(f"{ou} : chemin {nom} non fourni")
            if doc["titres"].get(etape.get("titre"), {}).get("personne") == qui:
                utilises.append((etape["titre"], "Titre-Id"))
            if "depannage" in etape:
                utilises.append((etape["depannage"], "dépannage ouvert"))

            corps = op.get("requestBody", {}).get("content", {})
            demande = next((c["schema"] for c in corps.values()), None)
            envoie = etape.get("envoie", {})
            for champ, valeur in envoie.items():
                if demande is None or not a_le_champ(api, demande, champ.split(".")):
                    ecarts.append(f"{ou} : champ {champ} absent de la demande")
                utilises += [(x, champ) for x in liste(valeur)]
            if demande is not None:
                manquants = set(identifiants_exiges(api, demande)) - set(envoie)
                ecarts.extend(f"{ou} : {c} obligatoire non fourni" for c in sorted(manquants))
            ecarts.extend(
                f"{ou} : {qui} ne connaît pas {x} ({champ})" for x, champ in utilises if x not in connus
            )

            rendus = [
                contenu["schema"]
                for code, reponse in op["responses"].items()
                if code.startswith("2")
                for contenu in reponse.get("content", {}).values()
            ]
            for champ, valeur in etape.get("recoit", {}).items():
                if not any(a_le_champ(api, s, champ.split(".")) for s in rendus):
                    ecarts.append(f"{ou} : champ {champ} absent de la réponse")
                    continue
                connus.update(liste(valeur))
            if route == "POST /depannages/{depannage}/fin":
                connus.discard(chemin.get("depannage"))
        en_cours.discard(numero)
        savoirs[numero] = sait
        return sait

    for numero in par_numero:
        jouer(numero)

    attendus = list(flux_du_prd(prd))
    if not attendus:
        ecarts.append("aucun flux lu dans le PRD : le format a changé")
    for numero, nom, exigences in attendus:
        if par_numero.get(numero, {}).get("nom") != nom:
            ecarts.append(f"flux {numero} du PRD absent : {nom}")
            continue
        manquantes = sorted(exigences - servies[numero])
        ecarts += [f"parcours {numero} : {fr} jamais servie" for fr in manquantes]
    ecarts += [f"{r} : aucun parcours ne la joue" for r in sorted(set(ops) - joues)]
    return ecarts


def modulo_97(texte):
    return int("".join(str(int(c, 36)) for c in texte)) % 97


def objets_des_exemples(api):
    """Chaque objet de chaque exemple, demandes et réponses, avec la route qui le montre."""

    def parcourt(ou, x):
        if isinstance(x, dict):
            yield ou, x
        for valeur in x.values() if isinstance(x, dict) else x if isinstance(x, list) else ():
            yield from parcourt(ou, valeur)

    for ou, op in operations(api):
        contenus = [("demande", op.get("requestBody", {})), *op["responses"].items()]
        for code, noeud in contenus:
            for contenu in noeud.get("content", {}).values():
                yield from parcourt(f"{court(ou)} [{code}]", valeurs(contenu))


def verifier_exemples(api, modele):
    """Refait chaque calcul montré par les exemples, d'un point d'API à l'autre."""
    ecarts = []
    ops = {court(ou): op for ou, op in operations(api)}

    def exemple(route, code):
        op = ops[route.replace(" /", " /acps/{acp}/", 1).rstrip("/")]
        noeud = op["requestBody"] if code == "demande" else op["responses"][code]
        return valeurs(next(iter(noeud["content"].values())))[0]

    def egal(quoi, lu, attendu, ou=""):
        if lu != attendu:
            ecarts.append(f"{quoi} : {lu} écrit, {attendu} attendu{ou and f' dans {ou}'}")

    def partout(champ):
        # Un même calcul se montre sur plusieurs routes : toutes doivent être justes.
        trouves = [(ou, x) for ou, x in objets_des_exemples(api) if champ in x]
        if not trouves:
            raise KeyError(champ)
        return trouves

    def quotites():
        lots = exemple("POST /actes-de-base", "demande")["lots"]
        return {x["numero"]: x["quotites"] for x in lots}

    def equilibre(quoi, x, ou):
        # C19 : ce que l'ACP a et ce qu'on lui doit = ses deux fonds et ce qu'elle doit.
        avoir = sum(x[f"{c}_centimes"] for c in ("compte_roulement", "compte_reserve", "especes"))
        avoir += x.get("autres_creances_centimes", 0) - sum(s["centimes"] for s in x["soldes"])
        fonds = x["roulement_centimes"] + x["reserve_centimes"] + x["dettes_centimes"]
        egal(f"{quoi} : égalité C19", avoir, fonds, ou)

    def charge():
        x, lots = exemple("POST /charges", "201"), quotites()
        parts = {p["lot"]: p["centimes"] for p in x["parts"]}
        egal("charge : somme des parts", sum(parts.values()), x["centimes"])
        # C4 : au centime. Le plus grand reste d'abord, puis l'ordre des lots.
        total = sum(lots.values())
        attendues = {n: x["centimes"] * q // total for n, q in lots.items()}
        ordre = sorted(lots, key=lambda n: -(x["centimes"] * lots[n] % total))
        for n in ordre[: x["centimes"] - sum(attendues.values())]:
            attendues[n] += 1
        egal("charge : lots", sorted(parts), sorted(lots))
        for n, attendu in attendues.items():
            egal(f"charge : part de {n}", parts.get(n), attendu)
        partagees = {}
        for ou, montre in partout("parts"):
            egal("charge : lots", {p["lot"] for p in montre["parts"]} - set(lots), set(), ou)
            for p in montre["parts"]:
                if p["charge"] == x["identifiant"]:
                    attendu = attendues.get(p["lot"])
                    egal(f"charge : part de {p['lot']}", p["centimes"], attendu, ou)
                else:
                    partagees.setdefault((p["charge"], p["lot"]), []).append((montre, p))
        # C8 : une charge de l'année d'une vente se partage au jour près. Toute autre charge
        # inconnue du contrat est refusée : rien ne permettrait d'en refaire le calcul.
        for (c, lot), montres in partagees.items():
            sortant = [(m, p) for m, p in montres if "arrete_le" in m]
            entrant = [(m, p) for m, p in montres if "entrees" in m]
            if len(montres) != 2 or len(sortant) != 1 or len(entrant) != 1:
                ecarts.append(f"charge : {c}, part de {lot} sans calcul possible")
                continue
            acte = date.fromisoformat(sortant[0][0]["arrete_le"])
            debut, fin = date(acte.year, 1, 1), date(acte.year + 1, 1, 1)
            part = sum(p["centimes"] for _, p in montres)
            du_sortant = round(part * (acte - debut).days / (fin - debut).days)
            egal(f"charge : partage de {lot}", sortant[0][1]["centimes"], du_sortant)

    def budget():
        for ou, x in partout("reserve_minimum_centimes"):
            total = sum(z["centimes"] for z in x["lignes"])
            egal("budget : total", x["total_centimes"], total, ou)
            egal("budget : réserve minimum", x["reserve_minimum_centimes"], total * 5 // 100, ou)

    def mois(appel):
        debut, fin = (date.fromisoformat(appel[f"periode_{b}"]) for b in ("debut", "fin"))
        return (fin.year - debut.year) * 12 + fin.month - debut.month + 1

    def appel():
        b, lots = exemple("POST /budgets", "201"), quotites()
        annee = 12 * sum(lots.values())
        total, reserve = b["total_centimes"] + b["reserve_centimes"], b["reserve_centimes"]
        montres = partout("dont_reserve_centimes")
        annules = {
            x["identifiant"]: x["annule_centimes"] for _, x in montres if "annule_centimes" in x
        }
        for ou, x in montres:
            if "remplace" in x:
                # C3 : un appel renvoyé ne redemande que ce qui restait dû.
                egal("appel renvoyé : montant", x["centimes"], annules.get(x["remplace"]), ou)
                continue
            part = mois(x) * lots[x["lot"]]
            egal("appel : montant", x["centimes"], total * part // annee, ou)
            egal("appel : réserve", x["dont_reserve_centimes"], reserve * part // annee, ou)

    def fonds():
        for ou, x in partout("compte_roulement_centimes"):
            equilibre("comptes" if "tresorerie_centimes" in x else "reprise", x, ou)

    def comptes():
        x, depart = exemple("GET /exercices/{exercice}", "200"), exemple("POST /reprise", "demande")
        b, c = exemple("POST /budgets", "201"), exemple("POST /charges", "201")
        n = mois(exemple("GET /appels", "200")["elements"][0])
        caisses = ("compte_roulement_centimes", "compte_reserve_centimes", "especes_centimes")
        egal("comptes : trésorerie", x["tresorerie_centimes"], sum(x[k] for k in caisses))
        roulement = depart["roulement_centimes"] + b["total_centimes"] * n // 12 - c["centimes"]
        egal("comptes : roulement", x["roulement_centimes"], roulement)
        reserve = depart["reserve_centimes"] + b["reserve_centimes"] * n // 12
        egal("comptes : réserve", x["reserve_centimes"], reserve)

    def vote():
        for ou, x in partout("base_calcul"):
            egal("vote : voix", x["pour"] + x["contre"], x["base_calcul"], ou)
            # Une autre majorité dans un exemple demande d'écrire ici son calcul.
            egal("vote : nature", x["majorite"], "deux_tiers", ou)
            egal("vote : majorité", x["requis"], -(-2 * x["base_calcul"] // 3), ou)
            issue = "adopte" if x["pour"] >= x["requis"] else "rejete"
            egal("vote : résultat", x["resultat"], issue, ou)

    def vente():
        x = exemple("POST /ventes/{vente}/transfert", "201")
        depart, lots = exemple("POST /reprise", "demande"), quotites()
        jouissance = date.fromisoformat(
            exemple("POST /ventes/{vente}/transfert", "demande")["jouissance_le"]
        )
        nettoyage = next(
            p["centimes"] for p in exemple("POST /charges", "201")["parts"] if p["lot"] == "A2"
        )
        assurance = exemple("POST /budgets", "201")["lignes"][0]["centimes"]
        part = assurance * lots["A2"] // sum(lots.values())
        jours = (jouissance - date(jouissance.year, 1, 1)).days
        sortant = nettoyage + round(part * jours / 365)
        egal("vente : part du sortant", x["charges_sortant_centimes"], sortant)
        egal("vente : part de l'entrant", x["charges_entrant_centimes"], nettoyage + part - sortant)
        roulement = depart["roulement_centimes"] * lots["A2"] // sum(lots.values())
        egal("vente : roulement remboursé", x["roulement_rembourse_centimes"], roulement)
        egal("vente : roulement appelé", x["roulement_appele_centimes"], roulement)

    def ma_part():
        numeros_des_lots = {
            z["numero"]: z["identifiant"] for z in exemple("GET /lots", "200")["elements"]
        }
        reprise, lots = exemple("POST /reprise", "demande"), quotites()
        departs = {s["lot"]: s["centimes"] for s in reprise["soldes"]}
        for ou, x in partout("depart_centimes"):
            entrees = x.get("entrees", [])
            # C3 : un appel renvoyé ne compte plus que pour ce qui en est déjà payé.
            du = {z["identifiant"]: z["centimes"] - z.get("annule_centimes", 0) for z in x["appels"]}
            paye = sum(z["centimes"] for z in x["paiements"])
            attendu = x["depart_centimes"] - sum(du.values()) + paye
            # C8 : la part du roulement est appelée à l'acheteur, et rendue au vendeur.
            attendu -= sum(z["centimes"] for z in entrees)
            attendu += x.get("roulement_rendu_centimes", 0)
            # C19 : à la clôture, l'écart est rendu s'il est positif, réclamé s'il est négatif.
            attendu += x.get("regularisation_centimes", 0)
            egal("ma part : solde", x["solde_centimes"], attendu, ou)

            for z in x["paiements"]:
                if "affectations" in z:
                    somme = sum(a["centimes"] for a in z["affectations"])
                    egal("ma part : affectations", somme, z["centimes"], ou)
            eteint = [(z.get("lot"), a) for z in x["paiements"] for a in z.get("affectations", ())]
            for z in x["appels"]:
                i = z["identifiant"]
                reste = du[i] - sum(a["centimes"] for _, a in eteint if a.get("appel") == i)
                egal(f"ma part : reste de l'appel {i}", z["reste_centimes"], reste, ou)

            def part_du_roulement(des_lots):
                total = sum(lots.values())
                return sum(reprise["roulement_centimes"] * lots[n] // total for n in des_lots)

            for z in entrees:
                n = z["lot"]
                egal("ma part : roulement appelé", z["centimes"], part_du_roulement([n]), ou)
                regle = [a for lot, a in eteint if lot == n and a["dette"] == "roulement_d_entree"]
                reste = z["centimes"] - sum(a["centimes"] for a in regle)
                egal("ma part : reste du roulement", z["reste_centimes"], reste, ou)
            if "roulement_rendu_centimes" in x:
                rendu = part_du_roulement(x["lots"])
                egal("ma part : roulement rendu", x["roulement_rendu_centimes"], rendu, ou)

            # C8 : un lot acheté ensuite part de zéro, le jour de l'acte. Les autres, de la reprise.
            achetes = {z["lot"] for z in entrees}
            anciens = [numeros_des_lots[n] for n in x["lots"] if n not in achetes]
            depart = sum(departs[i] for i in anciens)
            jour = reprise["date"] if anciens else min(z["le"] for z in entrees)
            pieces = reprise["pieces"] if anciens else []
            egal("ma part : départ", x["depart_centimes"], depart, ou)
            egal("ma part : jour du départ", x["depart_le"], jour, ou)
            egal("ma part : pièces du départ", x["depart_pieces"], pieces, ou)

            if "regularisation_centimes" in x:
                # C19 : mes appels hors réserve, moins ma part des charges payées par le roulement.
                # La réserve d'un appel renvoyé est déjà dans celle de l'appel d'origine.
                reserve = sum(z["dont_reserve_centimes"] for z in x["appels"] if "remplace" not in z)
                charges = sum(p["centimes"] for p in x["parts"] if p["fonds"] == "roulement")
                ecart = sum(du.values()) - reserve - charges
                egal("ma part : écart de clôture", x["regularisation_centimes"], ecart, ou)
                # L'exemple des comptes montre l'exercice ouvert : ce solde n'y est pas encore.
                continue
            # C8 : le solde du vendeur est tenu à part de celui du nouveau titulaire.
            soldes = [
                s["centimes"]
                for s in exemple("GET /exercices/{exercice}", "200")["soldes"]
                if s["lot"] == numeros_des_lots[x["lots"][0]]
                and ("ancien_titulaire" in s) == ("arrete_le" in x)
            ]
            egal("ma part : solde du lot", [x["solde_centimes"]], soldes, ou)

    def convocation():
        x = exemple("POST /assemblees/{assemblee}/convocation", "201")
        par_canal = [(z["canal"] == "courriel", z["personne"]) for z in x["destinataires"]]
        courriels = sum(c for c, _ in par_canal)
        egal("convocation : courriels", x["envoyees_par_courriel"], courriels)
        egal("convocation : papier", x["a_recommander"], [p for c, p in par_canal if not c])

    def droits():
        connus = {op["operationId"] for op in ops.values()}
        for d in exemple("GET /", "200")["droits"]:
            if d not in connus:
                ecarts.append(f"acp : droit {d} absent du contrat")

    def refus():
        regles = regles_du_modele(modele)
        for route, op in ops.items():
            for code, reponse in op["responses"].items():
                for x in valeurs(reponse.get("content", {}).get("application/json", {})):
                    if not isinstance(x, dict):
                        continue
                    # Le second facteur protège un compte : aucune règle du modèle n'en parle.
                    if code == "403" and op["operationId"] != "post_moi_second_facteur":
                        if x.get("regle") not in regles:
                            ecarts.append(f"{route} [403] : règle {x.get('regle')} inconnue")
                    if x.get("code") == "champ_invalide":
                        corps = next(iter(op["requestBody"]["content"].values()))["schema"]
                        champ = x["champ"]
                        if not a_le_champ(api, corps, champ.split(".")):
                            ecarts.append(f"{route} [{code}] : champ {champ} absent de la demande")

    def numeros():
        texte = json.dumps(api, ensure_ascii=False)
        for i in sorted(set(re.findall(r"\bBE\d{14}\b", texte))):
            if modulo_97(i[4:] + i[:4]) != 1:
                ecarts.append(f"IBAN {i} : clé fausse")
        for c in sorted(set(re.findall(r"\+\+\+\d{3}/\d{4}/\d{5}\+\+\+", texte))):
            chiffres = re.sub(r"\D", "", c)
            if (int(chiffres[:10]) % 97 or 97) != int(chiffres[10:]):
                ecarts.append(f"communication {c} : clé fausse")

    for nom, calcul in (
        ("charge", charge),
        ("budget", budget),
        ("appel", appel),
        ("fonds", fonds),
        ("comptes", comptes),
        ("vote", vote),
        ("vente", vente),
        ("ma part", ma_part),
        ("convocation", convocation),
        ("droits", droits),
        ("refus", refus),
        ("numéros", numeros),
    ):
        try:
            calcul()
        except (KeyError, IndexError, TypeError, ValueError, StopIteration) as e:
            ecarts.append(f"{nom} : illisible, {type(e).__name__} {e}")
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


def lire_parcours(racine):
    dossier = racine / "docs/conception"
    parcours = json.loads((dossier / "parcours.json").read_text(encoding="utf-8"))
    return parcours, (dossier / "matrice-des-roles.md").read_text(encoding="utf-8")


def main(racine):
    api, modele, prd, md = lire(racine)
    archi, stories = lire_stories(racine)
    parcours, matrice = lire_parcours(racine)
    openapi = verifier_openapi(api)
    rouge = False
    for nom, ecarts in (
        ("openapi", openapi),
        # Un document invalide ne se lit pas plus loin.
        ("contrat", [] if openapi else verifier_contrat(api)),
        ("tracabilite", [] if openapi else verifier_tracabilite(modele, prd, api)),
        ("stories", [] if openapi else verifier_stories(stories, prd, archi, api)),
        ("matrice", [] if openapi else verifier_matrice(matrice, api)),
        ("parcours", [] if openapi else verifier_parcours(parcours, api, matrice, modele, prd)),
        ("exemples", [] if openapi else verifier_exemples(api, modele)),
        ("liens", verifier_liens(racine, md)),
    ):
        print(f"{nom} : {'ROUGE' if ecarts else 'vert'}")
        for e in ecarts:
            print(f"  - {e}")
        rouge = rouge or bool(ecarts)
    return int(rouge)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
