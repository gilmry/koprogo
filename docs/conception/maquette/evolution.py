"""Compare deux contrats OpenAPI : ce qui entre, ce qui sort, ce qui change, et pourquoi.

    python evolution.py <avant.json> <après.json> <raisons.json> <dossier de sortie>

Bibliothèque standard seulement. Les renommages se déclarent à la main dans raisons.json, avec les raisons.
Un changement sans raison connue s'affiche « raison à préciser » : rien n'est deviné.
"""
import json
import re
import sys
from collections import Counter
from html import escape
from pathlib import Path

VERBES = ("get", "post", "put", "patch", "delete")
REGLAGES = ("type", "format", "pattern", "minimum", "maximum", "minLength", "maxLength", "minItems", "maxItems", "additionalProperties", "const")
RIEN = "raison à préciser"


def court(ref):
    return ref.rsplit("/", 1)[-1]


def champs(schema, lieu, chemin="", requis=True):
    """Aplati un schéma : (lieu, champ) -> ce qui compte. Un $ref n'est pas suivi : le schéma cité se compare une seule fois."""
    vus = {}
    note = {"requis": requis, "valeurs": sorted(map(str, schema.get("enum", []))), "reglages": {k: schema[k] for k in REGLAGES if k in schema and not isinstance(schema[k], dict)}}
    if "$ref" in schema:
        note["reglages"]["schema"] = court(schema["$ref"])
    vus[(lieu, chemin)] = note
    for nom, sous in schema.get("properties", {}).items():
        vus |= champs(sous, lieu, f"{chemin}.{nom}".lstrip("."), nom in schema.get("required", []))
    if isinstance(schema.get("items"), dict):
        vus |= champs(schema["items"], lieu, chemin + "[]")
    for mot in ("allOf", "oneOf", "anyOf"):
        for i, sous in enumerate(schema.get(mot, [])):
            if mot == "allOf":
                vus |= {k: v for k, v in champs(sous, lieu, chemin, requis).items() if k != (lieu, chemin)}
                if "$ref" in sous:
                    vus[(lieu, chemin)]["reglages"]["schema"] = court(sous["$ref"])
            else:
                vus |= champs(sous, lieu, f"{chemin}<{mot} {i + 1}>")
    return vus


def lire(contrat):
    """Toutes les opérations, et tous les champs : paramètres, corps, réponses, schémas nommés."""
    operations, tout = {}, {}
    suivre = lambda x: contrat["components"][x["$ref"].split("/")[-2]][court(x["$ref"])] if "$ref" in x else x
    for chemin, verbes in contrat["paths"].items():
        for verbe in VERBES:
            if verbe not in verbes:
                continue
            o, nom = verbes[verbe], f"{verbe.upper()} {re.sub('^/api/v1', '', chemin)}"
            operations[nom] = {"resume": o.get("summary", ""), "reponses": sorted(o["responses"])}
            for p in map(suivre, [*verbes.get("parameters", []), *o.get("parameters", [])]):
                tout |= champs(p.get("schema", {}), nom + ", demande", f"{p['name']} ({p['in']})", p.get("required", False))
            for type_, m in suivre(o.get("requestBody", {})).get("content", {}).items():
                tout |= champs(m.get("schema", {}), nom + ", corps")
            for statut, r in o["responses"].items():
                for type_, m in suivre(r).get("content", {}).items():
                    if "json" in type_:
                        tout |= champs(m.get("schema", {}), f"{nom}, réponse {statut}")
    for nom, s in contrat.get("components", {}).get("schemas", {}).items():
        tout |= champs(s, nom)
    return operations, tout


def comparer(avant, apres, renommes=None):
    """La liste des changements. Un lieu né ou disparu en entier compte pour un seul changement."""
    renommes = renommes or {}
    (oa, ca), (ob, cb) = lire(avant), lire(apres)
    rop, rchamps = renommes.get("operations", {}), renommes.get("champs", {})
    for vieux, neuf in rop.items():
        if vieux not in oa or neuf not in ob:
            sys.exit(f"renommage déclaré à tort : {vieux} → {neuf}")
    liste = [{"genre": "operation_renommee", "ou": neuf, "avant": vieux, "apres": neuf} for vieux, neuf in sorted(rop.items())]
    liste += [{"genre": "operation_retiree", "ou": o, "avant": oa[o]["resume"]} for o in sorted(set(oa) - set(ob) - set(rop))]
    liste += [{"genre": "operation_ajoutee", "ou": o, "apres": ob[o]["resume"]} for o in sorted(set(ob) - set(oa) - set(rop.values()))]
    for o in sorted(set(oa) & set(ob)):
        a, b = set(oa[o]["reponses"]), set(ob[o]["reponses"])
        if a != b:
            liste.append({"genre": "reponses_changees", "ou": o, "ajoute": sorted(b - a), "retire": sorted(a - b)})
    traduit = lambda lieu: next((lieu.replace(v, n, 1) for v, n in rop.items() if lieu.split(", ")[0] == v), lieu)
    ca = {(traduit(l), c): v for (l, c), v in ca.items()}
    for cle, neuf in rchamps.items():
        lieu, vieux = cle.rsplit(" . ", 1)
        if (lieu, vieux) not in ca or (lieu, neuf) not in cb:
            sys.exit(f"renommage déclaré à tort : {cle} → {neuf}")
        ca[(lieu, neuf)] = ca.pop((lieu, vieux))
        liste.append({"genre": "champ_renomme", "ou": lieu, "champ": neuf, "avant": vieux, "apres": neuf})
    la, lb = {l for l, _ in ca}, {l for l, _ in cb}
    neuves, mortes = {x["ou"] for x in liste if x["genre"] == "operation_ajoutee"}, {x["ou"] for x in liste if x["genre"] == "operation_retiree"}
    de = lambda lieu: lieu.split(", ")[0]
    liste += [{"genre": "forme_ajoutee", "ou": l, "champs": sum(1 for x, c in cb if x == l and c)} for l in sorted(lb - la) if de(l) not in neuves]
    liste += [{"genre": "forme_retiree", "ou": l, "champs": sum(1 for x, c in ca if x == l and c)} for l in sorted(la - lb) if de(l) not in mortes]
    for lieu, champ in sorted(set(cb) - set(ca)):
        if lieu in la and not any(champ.startswith(p + s) for s in ".[<" for (l, p) in set(cb) - set(ca) if l == lieu and p and p != champ):
            liste.append({"genre": "champ_ajoute", "ou": lieu, "champ": champ, "requis": cb[(lieu, champ)]["requis"]})
    for lieu, champ in sorted(set(ca) - set(cb)):
        if lieu in lb and not any(champ.startswith(p + s) for s in ".[<" for (l, p) in set(ca) - set(cb) if l == lieu and p and p != champ):
            liste.append({"genre": "champ_retire", "ou": lieu, "champ": champ})
    for (lieu, champ) in sorted(set(ca) & set(cb)):
        a, b = ca[(lieu, champ)], cb[(lieu, champ)]
        if a["requis"] != b["requis"]:
            liste.append({"genre": "devenu_obligatoire" if b["requis"] else "devenu_facultatif", "ou": lieu, "champ": champ})
        if a["valeurs"] != b["valeurs"]:
            liste.append({"genre": "valeurs_changees", "ou": lieu, "champ": champ, "ajoute": sorted(set(b["valeurs"]) - set(a["valeurs"])), "retire": sorted(set(a["valeurs"]) - set(b["valeurs"]))})
        if a["reglages"] != b["reglages"]:
            cles = sorted(k for k in {*a["reglages"], *b["reglages"]} if a["reglages"].get(k) != b["reglages"].get(k))
            liste.append({"genre": "reglage_change", "ou": lieu, "champ": champ, "avant": {k: a["reglages"].get(k) for k in cles}, "apres": {k: b["reglages"].get(k) for k in cles}})
    return liste, {"operations_avant": len(oa), "operations_apres": len(ob)}


TITRES = {"operation_renommee": "Points d'API renommés", "operation_ajoutee": "Points d'API ajoutés", "operation_retiree": "Points d'API retirés", "reponses_changees": "Réponses ajoutées ou retirées",
          "forme_ajoutee": "Formes de données ajoutées", "forme_retiree": "Formes de données retirées", "champ_ajoute": "Champs ajoutés", "champ_retire": "Champs retirés",
          "champ_renomme": "Champs renommés", "devenu_obligatoire": "Champs devenus obligatoires", "devenu_facultatif": "Champs devenus facultatifs",
          "valeurs_changees": "Valeurs permises changées", "reglage_change": "Types ou limites changés"}


def cle(x):
    """Ce que les motifs lisent : « lieu | champ | valeurs »."""
    plus = [*x.get("ajoute", []), *x.get("retire", [])] if x["genre"] == "valeurs_changees" else []
    if x["genre"] == "reglage_change":
        plus = [str(v) for v in x["apres"].values() if v]
    return " | ".join([x["ou"], *filter(None, [x.get("champ", "")]), *(["= " + " ".join(plus)] if plus else [])])


def expliquer(liste, themes):
    """Donne à chaque changement le premier thème qui le reconnaît. Aucun : « raison à préciser »."""
    for x in liste:
        nu = " | ".join([x["ou"], *filter(None, [x.get("champ", "")])])
        # Un thème de réglages prend un changement qui ne touche qu'à eux : une limite ajoutée, sans autre effet.
        limite = lambda t: x["genre"] == "reglage_change" and set(x["apres"]) <= set(t.get("reglages", []))
        t = next((t for t in themes if limite(t) or any(re.search(m, nu) or (len(m) > 6 and "|" not in m and "^" not in m and re.search(m, cle(x))) for m in t["motifs"])), None)
        x["theme"], x["raison"] = (t["titre"], t["source"]) if t else (None, RIEN)
    vides = [t["titre"] for t in themes if not any(x["theme"] == t["titre"] for x in liste)]
    if vides:
        sys.exit("thème qui n'explique rien : " + " ; ".join(vides))
    return liste


def dire(x):
    g, c = x["genre"], escape(x.get("champ", ""))
    code = lambda t: f"<code>{escape(str(t))}</code>"
    tete = code(x["ou"]) + (f" {code(x['champ'])}" if c else "")
    if g in ("operation_renommee", "champ_renomme"):
        return f"{code(x['avant'])} devient {tete}"
    if g == "operation_ajoutee":
        return f"{tete} {escape(x['apres'])}"
    if g == "operation_retiree":
        return f"{tete} {escape(x['avant'])}"
    if g in ("forme_ajoutee", "forme_retiree"):
        return f"{tete}, {x['champs']} champ{'s' * (x['champs'] > 1)}"
    if g == "champ_ajoute":
        return tete + (", obligatoire" if x["requis"] else "")
    if g in ("valeurs_changees", "reponses_changees"):
        return tete + "".join(f"<br>{mot} : {', '.join(map(code, x[k]))}" for k, mot in (("ajoute", "ajouté"), ("retire", "retiré")) if x[k])
    if g == "reglage_change":
        return tete + "".join(f"<br>{escape(k)} : {code(x['avant'][k]) if x['avant'][k] is not None else 'rien'} → {code(x['apres'][k]) if x['apres'][k] is not None else 'rien'}" for k in x["apres"])
    return tete


def page(e):
    par = {}
    for x in e["changements"]:
        par.setdefault(x["theme"], []).append(x)
    n = lambda k: e["totaux"]["par_genre"].get(k, 0)
    pluriel = lambda k, un, des: f"{k} {un if k < 2 else des}"
    detail = lambda l: "".join(f"<h4>{TITRES[g]}</h4><ul class=\"tech\">" + "".join(f"<li>{dire(x)}</li>" for x in l if x["genre"] == g) + "</ul>" for g in TITRES if any(x["genre"] == g for x in l))
    themes = "".join(f"""<article><h3>{escape(t['titre'])}</h3><p>{escape(t['gens'])}</p><p class="pourquoi"><b>Pourquoi</b> {escape(t['genre'])} : {escape(t['source'])}.</p>
<details><summary>{pluriel(len(par[t['titre']]), 'changement technique', 'changements techniques')}</summary>{detail(par[t['titre']])}</details></article>""" for t in e["themes"])
    reste = par.get(None, [])
    fin = f"""<article class="reste"><h3>Raison à préciser</h3><p>{pluriel(len(reste), 'changement n’a', 'changements n’ont')} pas de raison écrite dans le dépôt. Nous ne l’inventons pas.</p>
<details><summary>Voir la liste</summary>{detail(reste)}</details></article>""" if reste else ""
    a, b, t = e["avant"], e["apres"], e["totaux"]
    v = e.get("page", {"version": 1, "dit": "Le contrat décrit tout ce que KoproGo saura faire. Entre sa signature et la version 1, il a été relu, contesté, puis corrigé."})
    chiffres = [(f"{t['operations_avant']} → {t['operations_apres']}", "points d'API"), (n("operation_renommee"), "renommés"), (n("champ_ajoute"), "champs ajoutés"), (n("champ_retire"), "champs retirés"),
                (n("forme_ajoutee"), "formes de données ajoutées"), (n("devenu_facultatif"), "champs devenus facultatifs"), (n("devenu_obligatoire"), "devenus obligatoires"), (n("valeurs_changees"), "listes de valeurs changées")]
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ce qui a changé dans le contrat, KoproGo</title><link rel="icon" href="data:,"><link rel="stylesheet" href="../vitrine.css"></head>
<body><header class="tete simple"><p><a href="index.html">La vitrine, version {v['version']}</a></p><h1>Ce qui a changé</h1>
<p>{escape(v['dit'])}</p></header>
<main><section><p class="trajet">De : {escape(a['nom'])}, commit <code>{a['commit']}</code>.<br>À : {escape(b['nom'])}, commit <code>{b['commit']}</code>.</p>
<dl class="chiffres">{''.join(f'<div><dt>{m}</dt><dd>{v}</dd></div>' for v, m in chiffres)}</dl>
<p>{pluriel(t['changements'], 'changement', 'changements')} en tout, dont {t['sans_raison']} sans raison connue. Les données, pour un outil : <a href="evolution.json">evolution.json</a>.</p></section>
<section><h2>Pour les gens</h2>{themes}{fin}</section></main></body></html>
"""


def main():
    avant, apres, notes = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:4])
    liste, totaux = comparer(avant, apres, notes["renommes"])
    expliquer(liste, notes["themes"])
    totaux |= {"changements": len(liste), "sans_raison": sum(1 for x in liste if x["raison"] == RIEN), "par_genre": dict(Counter(x["genre"] for x in liste))}
    e = {"avant": notes["avant"], "apres": notes["apres"], "totaux": totaux, "themes": [{k: v for k, v in t.items() if k not in ("motifs", "reglages")} for t in notes["themes"]], "changements": liste}
    if "page" in notes:
        e["page"] = notes["page"]
    sortie = Path(sys.argv[4])
    (sortie / "evolution.json").write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (sortie / "evolution.html").write_text(page(e), encoding="utf-8")
    print(json.dumps(totaux, ensure_ascii=False))


if __name__ == "__main__":
    main()
