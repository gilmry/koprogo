#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gantt de la v0.1.0, en tours d'agent supervisés.

Persona chef de projet de Foyer : « axe relatif = passes d'agent ». L'axe n'est
pas un calendrier. Le script ORDONNE, il ne prédit pas de date.

Les paquets, leurs lots et leurs tailles viennent de `wbs-capacites.py` et de
`backlog-structure.py`. Ce fichier n'ajoute que ce qui ordonne : les
dépendances, chacune avec sa raison, et les domaines d'écriture. Une dépendance
oubliée est un parallélisme optimiste : le graphe est une hypothèse falsifiable.

Un CRÉNEAU regroupe des paquets menés de front : dépendances closes, un seul par
domaine, `LARGEUR` au plus. Il dure autant que son paquet le plus long.

Usage :
    python3 scripts/gantt-passes.py            # le livrable sur stdout
    python3 scripts/gantt-passes.py --ecrire   # ... ou dans docs/ (garde la signature)
    python3 scripts/gantt-passes.py --verifier # cohérence du graphe seulement
    python3 scripts/gantt-passes.py --creneaux-json [lot] [creneau]
        # le plan lu par `fanout-stories.yml` : les ISSUES seulement, un constat
        # sans issue n'a rien qu'un agent de fan-out puisse lire.
"""
import importlib.util
import json
import os
import re
import statistics
import sys

DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SORTIE = os.path.join(DEPOT, "docs", "GANTT_PASSES_v0_1_0.md")
STORIES = os.path.join(DEPOT, "docs", "maury", "release-0.1.0", "stories-vague-1.md")
TELEMETRIE = os.path.join(DEPOT, "docs", "telemetrie", "passes.jsonl")

# Chantiers menés de front. L'amendement du 2026-09-12 levait ce plafond ; la
# reprise des agents, fin octobre, l'a ramené à trois ou quatre. À trancher par
# le PO à la signature.
LARGEUR = 3

# ── Le graphe ─────────────────────────────────────────────────────────────
# paquet : (ce qu'il attend, pourquoi). Sans raison écrite, pas de dépendance.
# Les dépendances des stories de la vague 1 et des paquets de la relecture ne
# sont pas recopiées ici : elles sont lues à leur source.
DEPS = {
    # Lot 3 — l'ordre de la lettre du 2026-10-31 (#1046) : filet, mandat,
    # accès, rattachement, puis isolation en base.
    1069: ([1068], "le filet de caractérisation du transfert vient d'abord"),
    1070: ([1069], "l'historique du transfert s'écrit dans le mandat"),
    1071: ([1069], "supprimer un syndic se juge sur ses mandats"),
    1072: ([1069, 1070], "l'accès se lit sur le mandat actif"),
    1073: ([1072], "l'accès des copropriétaires suit la même décision"),
    1074: ([1072], "une ACP sans mandat est un cas de la même règle"),
    1075: ([1072], "acp_id après l'accès par mandat"),
    1076: ([1072], "idem, et la personne globale de l'ADR 0057"),
    1077: ([1072], "idem"),
    1078: ([1072], "idem"),
    1079: ([1072], "idem"),
    1082: ([1072], "la transaction portée reprend la décision d'accès"),
    1081: ([1082], "changer de rôle sans portée couperait l'application"),
    1080: ([1075, 1076, 1077, 1078, 1079, 1081, 1082],
           "le RLS sans acp_id complet couperait des accès légitimes"),
    # Lot 2.
    864: (["REL-15"], "les gardes deviennent les appelants d'une décision unique"),
    # Lot 4.
    581: ([576], "dépend de la Story 4.1"),
    846: ([694], "le sort de user_building_access se coordonne avec #694"),
    "TST-10": ([576], "le quorum légal s'appuie sur le calcul agrégé"),
    # Lot 7.
    1000: (["REC-02", "REC-03", "REC-04", "REC-05"], "on tague ce que la recette a jugé"),
    # Lot 5.
    779: ([798], "le porteur de périmètre est ce que #798 déplace"),
    555: ([762], "l'épopée suit sa moitié bornée"),
    578: ([579], "le PV signé suppose l'adaptateur de signature"),
    583: ([579], "dépend de l'adaptateur de signature"),
    586: ([585], "la garde d'interface suit la garde serveur"),
    587: ([585], "RBAC Communauté sur le registre de modules"),
    588: ([587], "l'exception du syndic suit la règle"),
    589: ([587], "idem"),
    590: ([585], "audit et archivage du cycle de vie des modules"),
    591: ([585, 586], "l'assistant suppose registre et garde"),
    355: ([354], "restructurer sans filet, c'est déplacer à l'aveugle"),
    817: ([835], "le ticket va jusqu'au prestataire, par un seul lien"),
    813: ([806, 808, 809, 810, 811, 812, 817],
          "on ne range pas selon une structure qui n'existe pas encore"),
}
for _m in (818, 820, 821, 822, 823, 824, 825, 826, 827):
    DEPS[_m] = ([797, 802], "refondre un écran suppose jetons et tests adaptés")
for _p in (806, 808, 809, 810, 811, 812, 817):
    DEPS[_p] = (DEPS.get(_p, ([], ""))[0] + [805], "suit le cadre commun des parcours")

# Le lot 1 suit l'ordre écrit de ses stories : A, puis RET-01, puis B, C et D de
# front, puis E. Les trois issues déjà prêtes n'ont pas de bloc : le voici.
BLOC_SANS_STORY = {"1093": "C", "880": "D", "432": "A"}
# Un geste du PO, sans attente : il passe avec le bloc A.
AVANT_TOUT = {"EXP-01"}

# ── Domaines d'écriture ───────────────────────────────────────────────────
# Deux agents qui écrivent au même endroit entrent en conflit de fusion.
DOMAINES_EPOPEE = {
    "E1": "back/copropriete", "E2": "back/comptabilite",
    "E3": "back/communaute", "E4": "back/plateforme",
    "T1": "front/composants", "T2": "front/mobile-a11y",
    "T3": "harnais", "T4": "docs-vivante", "T5": "iac", "T6": "front/composants",
    "T7": "conformite", "T8": "site-public", "T9": "longue-portee",
}
DOMAINES_BLOC = {"A": "dependances", "B": "ci", "C": "hooks", "D": "tests",
                 "E": "plancher"}
DOMAINES_PAQUET = {
    "841": "front/composants", "868": "front/composants", "798": "front/composants",
    "427": "harnais", "425": "meta", "429": "meta", "595": "docs-vivante",
    "854": "docs-vivante", "556": "meta",
}


def _charger(nom, fichier):
    spec = importlib.util.spec_from_file_location(
        nom, os.path.join(DEPOT, "scripts", fichier))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


W = _charger("wbs", "wbs-capacites.py")


def charger_backlog():
    return W.B


def _blocs():
    """Paquet du lot 1 → lettre de son bloc, lue dans le fichier des stories."""
    blocs, courant = dict(BLOC_SANS_STORY), None
    for ligne in W.lire(STORIES).split("\n"):
        m = re.match(r"## ([A-E])\. ", ligne)
        if m:
            courant = m.group(1)
        m = re.match(r"### (\S+) — ", ligne)
        if m:
            blocs[m.group(1).lstrip("#")] = courant
    return blocs


def _cle(x):
    x = str(x).strip().lstrip("#")
    return int(x) if x.isdigit() else x


def calculer(mod):
    """Rend (creneau_par_paquet, meta, alertes). Clés : int, ou identifiant."""
    ajouts = W.paquets_ajoutes()
    lot_de = {c: l[0] for l in W.LOTS for c in l[2]}
    meta, alertes, exclus = {}, [], {}

    def poser(cle, cap, epopee, moscow, taille, lot):
        if taille in "PX" or cle in mod.A_VERIFIER:
            exclus[cle] = ("à fermer ?" if cle in mod.A_VERIFIER else
                           "chapeau" if taille == "P" else "longue portée")
            return
        meta[cle] = dict(cap=cap, epopee=epopee, moscow=moscow, taille=taille,
                         jours=mod.JOURS[taille], tours=mod.TOURS[taille], lot=lot)

    caps = {c[0]: c for c in mod.CAPACITES}
    for cid, eid, _, moscow, issues in mod.CAPACITES:
        for num, taille in issues.items():
            poser(num, cid, eid, moscow, taille, lot_de[cid])
    for c in mod.CONSTATS:
        cap = caps[c["capacite"]]
        poser(c["id"], cap[0], cap[1], cap[3], c["taille"], lot_de[cap[0]])
    for a in ajouts:
        if a.get("etat") not in W.CLOS:
            poser(a["id"], "relecture", None, "Must", a["taille"], a["lot"])

    connus = set(meta) | set(exclus) | {a["id"] for a in ajouts}
    deps = {n: set() for n in meta}

    def ajouter(n, amont):
        for d in amont:
            if d not in connus:
                alertes.append(f"{n} attend {d}, qui n'est nulle part")
            elif d in meta and n in meta and d != n:
                deps[n].add(d)

    for n, (amont, _) in DEPS.items():
        if n not in connus:
            alertes.append(f"{n} : au graphe, mais fermée ou inconnue")
        ajouter(n, amont)
    ecrites = mod.stories_ecrites()
    for cle, texte in ecrites.items():
        m = re.search(r"\*\*Dépend de\*\* : (.+)", texte)
        if m and m.group(1).strip() not in ("aucune", "geste du PO"):
            ajouter(_cle(cle), [_cle(x) for x in m.group(1).split(",")])
    for a in ajouts:
        for x in a.get("depend", "").split(","):
            x = x.strip()
            # « C9.6 » ou « foyer#123 » : tenu par l'ordre des lots, ou hors dépôt.
            if x and not re.match(r"C\d+\.|foyer#", x):
                ajouter(a["id"], [_cle(x)])

    blocs = _blocs()
    for n in meta:
        if meta[n]["lot"] != "1":
            continue
        b = blocs.get(str(n))
        if b is None:
            alertes.append(f"{n} : au lot 1, sans bloc A à E")
            continue
        meta[n]["bloc"] = b
        if n in AVANT_TOUT or b == "A":
            continue
        for d in meta:
            bd = blocs.get(str(d))
            if meta[d]["lot"] != "1" or d == n:
                continue
            avant = bd == "A" or d in AVANT_TOUT
            if n != "RET-01":
                avant = avant or d == "RET-01" or (b == "E" and bd != "E")
            if avant:
                deps[n].add(d)

    for n, amont in deps.items():
        for d in amont:
            if int(meta[d]["lot"]) > int(meta[n]["lot"]):
                alertes.append(f"CONTRADICTION : {n} (lot {meta[n]['lot']}) attend "
                               f"{d} (lot {meta[d]['lot']})")

    calculer.deps, calculer.exclus = deps, exclus
    creneaux = {}
    for lot, *_ in W.LOTS:
        restant = {n for n in meta if meta[n]["lot"] == lot}
        faits, k = {n for n in meta if int(meta[n]["lot"]) < int(lot)}, 0
        lev = levier(meta)
        ordre = {c: i for i, c in enumerate(
            ["relecture"] + [c for l in W.LOTS for c in l[2]])}
        while restant:
            k += 1
            prets = sorted((n for n in restant if deps[n] <= faits),
                           key=lambda n: (-lev[n], ordre[meta[n]["cap"]],
                                          -meta[n]["tours"], str(n)))
            if not prets:
                alertes.append(f"CYCLE au lot {lot} : "
                               + ", ".join(sorted(map(str, restant))))
                break
            pris, vus = [], set()
            # Le lot 6 avance à côté des autres : un seul de front.
            for n in prets:
                d = domaine(n, meta)
                if d not in vus and len(pris) < (1 if lot == "6" else LARGEUR):
                    vus.add(d)
                    pris.append(n)
            for n in pris:
                creneaux[n] = (int(lot), k)
            restant -= set(pris)
            faits |= set(pris)
    return creneaux, meta, alertes


calculer.deps, calculer.exclus = {}, {}


def domaine(n, meta):
    cle, m = str(n), meta[n]
    if m.get("bloc"):
        return DOMAINES_BLOC[m["bloc"]]
    if cle in DOMAINES_PAQUET:
        return DOMAINES_PAQUET[cle]
    if cle.startswith("UX-"):
        return "front/composants"
    if cle.startswith(("REL-", "REC-")):
        return "pilotage" if m["lot"] in "07" else "decision"
    return DOMAINES_EPOPEE[m["epopee"]]


def levier(meta):
    """Combien de paquets chacun débloque, transitivement."""
    aval = {}
    for n, amont in calculer.deps.items():
        for d in amont:
            aval.setdefault(d, set()).add(n)
    res = {}
    for n in meta:
        vus, pile = set(), list(aval.get(n, ()))
        while pile:
            x = pile.pop()
            if x not in vus:
                vus.add(x)
                pile += aval.get(x, ())
        res[n] = len(vus - {n})
    return res


NON_SIGNE = [
    "signature_humaine:", "  date: null", "  nom: null", "  role: null",
    "  etat: NON SIGNÉ — en attente de validation du superviseur",
]


def signature_existante():
    """Le bloc de signature du livrable déjà écrit : le script ne signe jamais."""
    try:
        lignes = W.lire(SORTIE).split("\n")
    except OSError:
        return NON_SIGNE
    bloc, dedans = [], False
    for ligne in lignes[1:]:
        if ligne.strip() == "---":
            break
        if ligne.startswith("signature_humaine:"):
            dedans = True
            bloc.append(ligne)
        elif dedans and ligne.startswith("  "):
            bloc.append(ligne)
        elif dedans:
            break
    return bloc or NON_SIGNE


def mesures():
    """Coût et durée médians d'un passage d'agent, par taille estimée."""
    par = {}
    with open(TELEMETRIE, encoding="utf-8") as f:
        for ligne in filter(str.strip, f):
            d = json.loads(ligne)
            if isinstance(d.get("cout_usd"), (int, float)):
                par.setdefault(d["taille_estimee"], []).append(
                    (d["cout_usd"], d["duree_agent_ms"] / 60000))
    return {t: (len(v), statistics.median(c for c, _ in v),
                statistics.median(m for _, m in v)) for t, v in par.items()}


def nom(n):
    return f"#{n}" if isinstance(n, int) else n


def livrable(mod):
    cren, meta, alertes = calculer(mod)
    exclus, deps = calculer.exclus, calculer.deps
    o = []
    w = o.append

    par_lot = {}
    for n, (lot, k) in cren.items():
        par_lot.setdefault(lot, {}).setdefault(k, []).append(n)
    duree = {l: sum(max(meta[n]["tours"] for n in ns) for ns in ks.values())
             for l, ks in par_lot.items()}
    debut, t = {}, 0
    for l in sorted(par_lot):
        if l == 6:
            continue
        debut[l] = t
        t += duree[l]
    debut[6] = debut[1]
    total = t
    pos = {}
    for l, ks in par_lot.items():
        x = debut[l]
        for k in sorted(ks):
            for n in ks[k]:
                pos[n] = (x, x + meta[n]["tours"])
            x += max(meta[n]["tours"] for n in ks[k])

    w("---")
    w("livrable: Gantt en tours d'agent (pilotage — persona chef de projet)")
    w("projet: KoproGo")
    w("jalon: v0.1.0")
    w("genere_par: scripts/gantt-passes.py")
    for ligne in signature_existante():
        w(ligne)
    w("---")
    w("")
    w("# Gantt de la v0.1.0 — en tours d'agent")
    w("")
    w("*Généré par `scripts/gantt-passes.py --ecrire` : ne pas éditer à la main.*")
    w("")
    tours = sum(m["tours"] for m in meta.values())
    w(f"**{len(meta)} paquets à planifier, {tours} tours de travail, {total} tours de bout "
      f"en bout** à {LARGEUR} chantiers de front.")
    w("")
    w("Un *tour* est une boucle supervisée : l'agent produit, l'humain relit. Ce n'est "
      "**pas un calendrier**, et aucune date n'en découle. Le contenu des lots est au "
      "[WBS](WBS_v0_1_0.md).")
    w("")
    w("## Le diagramme")
    w("")
    pas = max(1, -(-total // 72))
    larg = -(-total // pas)
    w(f"Une colonne vaut {pas} tours. `█` : des paquets de cette ligne sont en cours.")
    w("")
    w("```text")

    def barre(ns):
        cases = ["·"] * larg
        for n in ns:
            a, b = pos[n]
            for i in range(a // pas, max(a // pas + 1, -(-b // pas))):
                if i < larg:
                    cases[i] = "█"
        return "".join(cases)

    titres = {int(l[0]): l[1] for l in W.LOTS}
    for l in sorted(par_lot):
        ns = [n for ks in par_lot[l].values() for n in ks]
        w(f"LOT {l}  {titres[l]}")
        for c in ["relecture"] + W.LOTS[l][2]:
            siens = [n for n in ns if meta[n]["cap"] == c]
            if siens:
                w(f"  {c:<10}{len(siens):>3}  {barre(siens)}")
    w("```")
    w("")
    w("## Lot par lot")
    w("")
    w("| Lot | Paquets | Tours de travail | Durée en tours | Créneaux | Domaine le plus chargé |")
    w("|---|---:|---:|---:|---:|---|")
    for l in sorted(par_lot):
        ns = [n for ks in par_lot[l].values() for n in ks]
        dom = {}
        for n in ns:
            dom[domaine(n, meta)] = dom.get(domaine(n, meta), 0) + meta[n]["tours"]
        d = max(dom, key=lambda x: (dom[x], x))
        w(f"| **{l}** {titres[l]} | {len(ns)} | {sum(meta[n]['tours'] for n in ns)} "
          f"| {duree[l]}{' *(en parallèle)*' if l == 6 else ''} | {len(par_lot[l])} "
          f"| `{d}`, {dom[d]} tours |")
    w("")
    goulots = [l for l in sorted(par_lot) if l not in (0, 6, 7) and duree[l] * 0.6 < max(
        sum(meta[n]["tours"] for ks in par_lot[l].values() for n in ks
            if domaine(n, meta) == d)
        for d in {domaine(n, meta) for ks in par_lot[l].values() for n in ks})]
    if goulots:
        w(f"**Ce qui fixe la durée.** Aux lots {', '.join(map(str, goulots))}, un seul "
          "domaine d'écriture occupe l'essentiel du temps : ajouter des agents n'y "
          "raccourcit rien, sauf à découper ce domaine.")
        w("")
    lev = levier(meta)
    w("## Ce qui tient une file")
    w("")
    w("Les paquets qui en débloquent le plus dans leur graphe, barrières du lot 1 comprises.")
    w("")
    w("| Paquet | Lot | Débloque |")
    w("|---|---|---:|")
    for n in sorted(meta, key=lambda n: (-lev[n], str(n)))[:10]:
        w(f"| {nom(n)} | {meta[n]['lot']} | {lev[n]} |")
    w("")
    w("## Les barrières")
    w("")
    w("1. **Entre les lots** : un lot s'ouvre quand le précédent a sa sortie. Le lot 6 fait "
      "exception, il avance à côté dès la fin du lot 0.")
    w("2. **Dans le lot 1** : EXP-01 et le bloc A, puis **RET-01**, puis B, C et D de front, "
      "puis E. RET-01 livre la commande unique : sans elle, aucun vert ne prouve rien.")
    w("3. **Dans le lot 3** : filet, mandat, accès, `acp_id`, puis RLS.")
    w("4. **Par domaine** : deux paquets du même domaine ne sont jamais de front.")
    w("")
    w("## Les créneaux")
    w("")
    for l in sorted(par_lot):
        w(f"### Lot {l} — {titres[l]}")
        w("")
        w("| Créneau | Paquets | Domaines | Tours |")
        w("|---|---|---|---:|")
        for k in sorted(par_lot[l]):
            ns = par_lot[l][k]
            w(f"| {l}.{k} | {', '.join(map(nom, ns))} | "
              f"{', '.join(domaine(n, meta) for n in ns)} | "
              f"{max(meta[n]['tours'] for n in ns)} |")
        w("")
    w("## Ce que coûte un passage d'agent")
    w("")
    m = mesures()
    w(f"Médianes sur {sum(v[0] for v in m.values())} passages réels du fan-out "
      "(`docs/telemetrie/passes.jsonl`, septembre 2026) :")
    w("")
    w("| Taille | Passages | Coût | Durée |")
    w("|---|---:|---:|---:|")
    for t in "SML":
        if t in m:
            w(f"| {t} | {m[t][0]} | {m[t][1]:.2f} $ | {m[t][2]:.0f} min |")
    w("")
    if all(t in m for t in "SML"):
        c = sum(m[x["taille"]][1] for x in meta.values())
        w(f"À **un seul passage par paquet**, le plan coûterait environ **{c:.0f} $** de "
          "modèle. C'est un plancher : ni reprise, ni gardien, ni pentester n'y sont, et "
          "les modèles et leurs prix ont pu changer. Les passages ratés sont comptés.")
        w("")
    w("## Où l'exécuter")
    w("")
    w("La machine actuelle a 2 cœurs et 3,7 Go de mémoire (relevé du 2026-12-23) : pas "
      f"assez pour compiler et tester {LARGEUR} chantiers de front. Le plan suppose "
      "donc **GitHub Actions réactivé** (EXP-01) ou des agents distants.")
    w("")
    w("Le fan-out (`fanout-stories.yml`) lit ce plan, mais **seulement les issues**. "
      f"{sum(isinstance(n, str) for n in meta)} paquets n'ont pas d'issue et "
      "se mènent en session. Il ne vérifie pas non plus qu'ils sont faits avant de lancer "
      "la suite : lancer un créneau à la fois, dans l'ordre.")
    w("")
    w("## Ce qui n'est pas planifié")
    w("")
    for raison in ("à fermer ?", "chapeau", "longue portée"):
        ns = sorted(n for n, r in exclus.items() if r == raison)
        suite = {"à fermer ?": "le PO ferme sur preuve, sinon elles reviennent au plan",
                 "chapeau": "comptées dans leurs filles",
                 "longue portée": "après le tag (A1)"}[raison]
        w(f"- **{raison}** ({len(ns)}) : {suite}. {', '.join(map(nom, ns))}.")
    w("")
    w("## Cadre de travail")
    w("")
    w(f"À {LARGEUR} de front, **une seule équipe suffit** : Scrum, pas Nexus. La largeur "
      "est à confirmer par le PO : son amendement du 2026-09-12 ne la plafonnait plus, les "
      "règles d'agents de fin octobre la ramènent à trois ou quatre.")
    w("")
    if alertes:
        w("## Alertes du générateur")
        w("")
        for a in alertes:
            w(f"- {a}")
        w("")
    w("---")
    w("")
    w("*Dérivé du Manifeste Maury (CC BY-SA 4.0). Persona `chef-de-projet` de Foyer.*")
    return "\n".join(o) + "\n"


def main():
    mod = charger_backlog()
    if "--creneaux-json" in sys.argv:
        cren, meta, _ = calculer(mod)
        reste = [int(a) for a in sys.argv[sys.argv.index("--creneaux-json") + 1:]
                 if not a.startswith("-")]
        print(json.dumps([
            {"issue": n, "vague": l, "creneau": k, "cle": f"V{l}.{k}",
             "capacite": meta[n]["cap"], "domaine": domaine(n, meta),
             "taille": meta[n]["taille"], "branche": f"story/{n}"}
            for n, (l, k) in sorted(cren.items(), key=lambda x: (x[1], str(x[0])))
            if isinstance(n, int) and [l, k][:len(reste)] == reste[:2]],
            ensure_ascii=False))
        return 0
    if "--verifier" in sys.argv:
        cren, meta, alertes = calculer(mod)
        for a in alertes:
            print(a, file=sys.stderr)
        print(f"{len(cren)} paquets planifiés sur {len(meta)}, "
              f"{len(set(cren.values()))} créneaux.")
        return 1 if alertes or len(cren) != len(meta) else 0
    texte = livrable(mod)
    if "--ecrire" in sys.argv:
        with open(SORTIE, "w", encoding="utf-8") as f:
            f.write(texte)
        print(f"écrit : {SORTIE}", file=sys.stderr)
        return 0
    print(texte, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
