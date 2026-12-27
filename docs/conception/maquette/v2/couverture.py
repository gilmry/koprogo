"""Ce que la maquette v2 montre, et ce qui manque, lot par lot.

    python3 -B couverture.py [--lot N]... [--trace joue.json]

`joue.json` vient de `jouer.js` : ce sont les réponses vraiment lues à l'écran dans un navigateur, jamais une liste
écrite à la main. Le reste est lu à la source : contrat, matrice, parcours.json, stories, attendus.json.
Chaque trou est listé. Le contrôle échoue s'il reste un trou, dans tous les lots, ou dans ceux que `--lot` demande.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
PREFIXE = "/api/v1"
ROLES = ("copro", "conseil", "commissaire", "syndic", "comptable", "delegue", "admin", "depannage")
MESURES = ("points d'API", "refus", "rôles et pages", "états", "étapes des parcours", "branches", "stories")
VERBES = ("get", "post", "put", "patch", "delete")


def empreinte():
    """L'état de ce que la trace a joué. Un écran, une situation ou le contrat change : la trace ne vaut plus."""
    fichiers = [RACINE / "openapi/koprogo.openapi.json", RACINE / "docs/conception/matrice-des-roles.md",
                ICI / "situations.py", ICI / "construire.py", *sorted((ICI / "source").rglob("*"))]
    somme = hashlib.sha256()
    for f in fichiers:
        if f.is_file():
            somme.update(f"{f.relative_to(RACINE)}\n".encode() + hashlib.sha256(f.read_bytes()).digest())
    return somme.hexdigest()


def lire():
    texte = lambda f: (RACINE / f).read_text(encoding="utf-8")
    return {
        "contrat": json.loads(texte("openapi/koprogo.openapi.json")),
        "matrice": texte("docs/conception/matrice-des-roles.md"),
        "parcours": json.loads(texte("docs/conception/parcours.json")),
        "stories": "\n".join(f.read_text(encoding="utf-8") for f in sorted((RACINE / "docs/conception/stories").glob("[0-9]*.md"))),
        "attendus": json.loads((ICI / "attendus.json").read_text(encoding="utf-8")),
    }


def operations(contrat):
    """« GET /acps » -> l'opération du contrat."""
    return {f"{v.upper()} {c.removeprefix(PREFIXE)}": o
            for c, vs in contrat["paths"].items() for v, o in vs.items() if v in VERBES}


def lot_de(attendus, op):
    regle = attendus["operations"]
    return regle["sauf"].get(op["operationId"]) or regle["par_theme"].get(op["tags"][0])


def exemples(contrat, reponse):
    if "$ref" in reponse:
        reponse = contrat["components"]["responses"][reponse["$ref"].split("/")[-1]]
    for contenu in reponse.get("content", {}).values():
        if "examples" in contenu:
            yield from ((n, e["value"]) for n, e in contenu["examples"].items())
        elif "example" in contenu:
            yield "exemple", contenu["example"]


def texte_du_refus(corps):
    return " | ".join(str(corps.get(k, "")) for k in ("code", "message", "action"))


def refus(contrat, attendus):
    """Un refus, c'est son texte : le même texte sur dix routes se voit une fois. {texte: (lot, où)}"""
    ou = {}
    for route, op in operations(contrat).items():
        for statut, reponse in op["responses"].items():
            if statut[0] in "45":
                for nom, corps in exemples(contrat, reponse):
                    ou.setdefault(texte_du_refus(corps), []).append((lot_de(attendus, op), f"{route} {statut} {nom}"))
    # Un refus que trois lots partagent est un écran commun.
    return {t: ("0" if len({x for x, _ in l}) > 2 else min(x for x, _ in l),
                l[0][1] + (f" et {len(l) - 1} autres" if len(l) > 1 else "")) for t, l in ou.items()}


def droits(matrice):
    table = {}
    for ligne in matrice.splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if len(cases) == 10 and (m := re.fullmatch(r"`([A-Z]+ /\S*)`", cases[1])):
            table[m[1]] = dict(zip(ROLES, cases[2:]))
    return table


def ecrans_des_stories(stories):
    """Story -> les pages que sa ligne « Écran » nomme."""
    rendu, story, dedans = {}, None, False
    for ligne in stories.splitlines():
        if m := re.match(r"### (\d+\.\d+) ", ligne):
            story, dedans = m[1], False
            rendu[story] = ""
        elif story:
            dedans = ligne.startswith("- **Écran**") or (dedans and ligne.startswith("  ") and not ligne.lstrip().startswith("- "))
            if dedans:
                rendu[story] += " " + ligne.strip()
    pages = {}
    for story, texte in rendu.items():
        routes = re.findall(r"`(/[^`]*)`", texte)
        pages[story] = sorted({"/acp/:id" + r if r in ("/titres", "/lots", "/registre", "/comptes", "/ma-part", "/dossier") else r for r in routes})
    return pages


def attendu(s):
    """Tout ce qui doit se voir : {mesure: {clé: (lot, ce que c'est)}}. Et ce qui n'a pas de lot, qui est un écart."""
    a, ops = s["attendus"], operations(s["contrat"])
    ecarts = [f"{r} : sans lot" for r, o in ops.items() if lot_de(a, o) not in a["lots"]]
    tout = {m: {} for m in MESURES}
    tout["points d'API"] = {r: (lot_de(a, o), r) for r, o in ops.items()}
    tout["refus"] = {t: (lot, f"{ou} : {t}") for t, (lot, ou) in refus(s["contrat"], a).items()}

    table = droits(s["matrice"])
    for nom, page in a["pages"].items():
        if "cle" not in page:
            continue
        if page["cle"] not in table:
            ecarts.append(f"page {nom} : {page['cle']} absente de la matrice")
            continue
        for role in ROLES:
            if table[page["cle"]][role] != "non":
                tout["rôles et pages"][f"{role}/{nom}"] = (page["lot"], f"{role} sur {page['route']}")
    tout["rôles et pages"]["admin/administration"] = ("1", "admin sur /administration")

    for lot, etats in a["etats"].items():
        tout["états"].update({e: (lot, f"{e} : {quoi}") for e, quoi in etats.items()})
    natures = set(s["contrat"]["components"]["schemas"]["Annonce"]["properties"]["nature"]["enum"])
    rangees = {n: lot for lot, l in a["annonces"].items() for n in l}
    ecarts += [f"annonce {n} : sans lot" for n in sorted(natures - set(rangees))]
    ecarts += [f"annonce {n} : inconnue du contrat" for n in sorted(set(rangees) - natures)]
    tout["états"].update({f"annonce_{n}": (rangees[n], f"annonce « {n} »") for n in natures & set(rangees)})

    for p in s["parcours"]["parcours"]:
        for i, e in enumerate(p["etapes"], 1):
            if "appel" not in e:
                continue
            if e["appel"] not in ops:
                ecarts.append(f"parcours {p['numero']}.{i} : {e['appel']} absent du contrat")
                continue
            qui = e.get("qui")
            tout["étapes des parcours"][f"{p['numero']}/{qui}/{e['appel']}"] = (
                lot_de(a, ops[e["appel"]]), f"parcours {p['numero']}, étape {i} : {qui}, {e['appel']}")
    tout["branches"] = {b: (lot, f"parcours {b} : {quoi}") for b, (lot, quoi) in a["branches"].items()}

    pages, rangees = ecrans_des_stories(s["stories"]), {n: lot for lot, l in a["stories"].items() for n in l}
    ecarts += [f"story {n} : sans lot" for n in sorted(set(pages) - set(rangees))]
    ecarts += [f"story {n} : absente des stories" for n in sorted(set(rangees) - set(pages))]
    connues = {p["route"] for p in a["pages"].values()}
    for story, routes in pages.items():
        for r in routes:
            if r not in connues:
                ecarts.append(f"story {story} : page {r} inconnue")
            elif story in rangees:
                tout["stories"][f"{story} {r}"] = (rangees[story], f"story {story} sur {r}")
    return tout, ecarts


def vu(s, trace):
    """Ce que la trace a montré, avec les mêmes clés."""
    a, rendu = s["attendus"], {m: set() for m in MESURES}
    for scene in trace["scenes"]:
        for appel in scene["appels"]:
            if not appel["vu"]:
                continue
            if appel["refus"]:
                rendu["refus"].add(appel["refus"])
            else:
                rendu["points d'API"].add(appel["route"])
                for n in scene["parcours"]:
                    rendu["étapes des parcours"].add(f"{n}/{scene['qui']}/{appel['route']}")
        rendu["rôles et pages"].add(f"{scene['role']}/{scene['page']}")
        rendu["états"].update(scene["etats"])
        rendu["branches"].update(scene["branches"])
        route = a["pages"].get(scene["page"], {}).get("route")
        rendu["stories"].update(f"{story} {route}" for story in scene["stories"])
    return rendu


def mesurer(s, trace):
    """(tableau, trous, écarts) : tableau[lot][mesure] = (vus, attendus) ; trous = [(lot, mesure, quoi)]."""
    tout, ecarts = attendu(s)
    montre = vu(s, trace)
    tableau = {lot: {m: [0, 0] for m in MESURES} for lot in s["attendus"]["lots"]}
    trous = []
    for mesure, cles in tout.items():
        for cle, (lot, quoi) in cles.items():
            if lot not in tableau:
                continue
            tableau[lot][mesure][1] += 1
            if cle in montre[mesure]:
                tableau[lot][mesure][0] += 1
            else:
                trous.append((lot, mesure, quoi))
    etats = set(tout["états"])
    ecarts += [f"état « {e} » montré, mais absent d'attendus.json" for e in sorted(montre["états"] - etats)]
    ecarts += [f"branche « {b} » jouée, mais absente d'attendus.json" for b in sorted(montre["branches"] - set(tout["branches"]))]
    ecarts += [f"{x['id']} : propose « {g} », que ses droits ne permettent pas" for x in trace["scenes"] for g in x["hors_droit"]]
    ecarts += [f"{x['id']} : {d}" for x in trace["scenes"] for d in x["defauts"]]
    return tableau, sorted(trous), ecarts


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lot", action="append", help="n'échouer que pour ce lot ; les autres trous restent listés")
    p.add_argument("--trace", type=Path, default=ICI / "joue.json")
    p.add_argument("--court", action="store_true", help="le tableau, sans la liste des trous des autres lots")
    o = p.parse_args()
    s = lire()
    trace = json.loads(o.trace.read_text(encoding="utf-8")) if o.trace.exists() else {"empreinte": None, "scenes": []}
    tableau, trous, ecarts = mesurer(s, trace)
    if not trace["scenes"]:
        ecarts.append("aucune trace : rien n'a été joué")
    elif trace["empreinte"] != empreinte():
        ecarts.append("trace périmée : un écran, une situation, la matrice ou le contrat a changé. Relancer jouer.js")
    demandes = set(o.lot or s["attendus"]["lots"])
    if demandes - set(s["attendus"]["lots"]):
        sys.exit(f"lot inconnu : {sorted(demandes - set(s['attendus']['lots']))}")

    for lot, mesures in tableau.items():
        v, t = (sum(m[i] for m in mesures.values()) for i in (0, 1))
        print(f"lot {lot}, {s['attendus']['lots'][lot]} : {v} sur {t}")
        for m, (a, b) in mesures.items():
            if b:
                print(f"   {m:<22} {a:>4} / {b:<4}{'' if a == b else f'  {b - a} manquent'}")
    liste = [x for x in trous if not o.court or x[0] in demandes]
    print(f"\n{len(trous)} trous" + (f", dont {len(liste)} listés" if len(liste) < len(trous) else ""))
    for lot, mesure, quoi in liste:
        print(f"  lot {lot} · {mesure} · {quoi}")
    for e in ecarts:
        print(f"  écart · {e}")
    bloquants = [x for x in trous if x[0] in demandes]
    if bloquants or ecarts:
        sys.exit(f"\ncouverture : rouge, {len(bloquants)} trous dans les lots {', '.join(sorted(demandes))}, {len(ecarts)} écarts")
    print(f"\ncouverture : vert pour les lots {', '.join(sorted(demandes))}")


if __name__ == "__main__":
    main()
