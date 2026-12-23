#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le WBS de la 0.1.0 : lots, capacités, paquets de travail, personas.

Les capacités, les tailles et l'état des stories viennent de
`backlog-structure.py` : les redéfinir ici ferait deux vérités. Ce script
ajoute ce qu'un WBS doit dire et que le backlog ne dit pas : dans quel lot, qui
tient, qui relit, de quoi le paquet dépend.

La génération échoue si une capacité n'a pas de lot ou de persona, si une
persona n'existe pas dans `.foyer`, ou si une issue ouverte n'est nulle part.

Usage :
    python3 scripts/wbs-capacites.py              # écrit docs/WBS_v0_1_0.md
    python3 scripts/wbs-capacites.py --verifier   # contrôles seuls
"""
import importlib.util
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.dirname(ICI)
CADRAGE = os.path.join(DEPOT, "docs", "maury", "release-0.1.0")
SORTIE = os.path.join(DEPOT, "docs", "WBS_v0_1_0.md")
DEBUT = "<!-- WBS:DEBUT — engendré par scripts/wbs-capacites.py, ne pas éditer à la main -->"
FIN = "<!-- WBS:FIN -->"

_spec = importlib.util.spec_from_file_location(
    "backlog", os.path.join(ICI, "backlog-structure.py"))
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

# (id, titre, capacités, condition de sortie). L'ordre est celui du backlog
# signé, sauf C13.2 et C10.1 : voir REL-10.
LOTS = [
    ("0", "Reprendre le cadrage", [],
     "Les corrections sont faites et le PO signe les stories du lot 1."),
    ("1", "Le filet", ["C7.4", "C7.3", "C7.1", "C9.3"],
     "`harness/ci.sh` est vert sur le commit, et Actions tourne."),
    ("2", "Protéger la donnée d'autrui", ["C4.1", "C4.8", "C4.9", "C12.1", "C9.6"],
     "Les invariants 1 et 2 ont un test qui rougit ; une restauration a réussi."),
    ("3", "L'ACP au centre", ["C1.7", "C4.6", "C4.7", "C4.2"],
     "Une ACP change de syndic sans perte, et l'ancien ne voit plus rien."),
    ("4", "L'assemblée et les comptes", ["C1.1", "C1.3", "C1.8", "C2.4", "C2.5", "C2.6"],
     "Une AG va de la convocation au PV ; les quotes-parts tombent au centime."),
    ("5", "Écrans, communauté, parcours filmés",
     ["C5.2", "C5.1", "C10.1", "C1.2", "C1.4", "C1.5", "C1.6", "C2.3", "C3.1",
      "C3.2", "C3.3", "C4.4", "C4.5", "C5.3", "C6.1", "C7.2", "C8.1", "C8.2",
      "C8.3", "C8.4", "C9.1", "C9.2", "C9.4"],
     "Les six parcours du PRD sont filmés, sans scénario rouge."),
    ("6", "Dire vrai et trouver un pilote", ["C12.2", "C13.1", "C13.2"],
     "Aucune affirmation publique sans source ; une ACP pilote nommée."),
    ("7", "Recevoir et taguer", ["C9.5"],
     "Aucun no-go ouvert, revue humaine signée, tag posé par le PO."),
    ("8", "Longue portée, après le tag", ["C14.1", "C14.2", "C14.3", "C14.4"],
     "Chaque issue a son brief. Ce lot ne retient pas le tag (A1)."),
]

# Capacité → (persona qui tient, personas qui relisent, surface exposée ?).
# « Exposée » appelle le pentester à chaque story, une fois foyer#123 fusionnée.
_JURIDIQUE = ["veilleur-reglementaire", "testing-engineer"]
_SECU = ["architecte-securite", "appsec"]
PERSONAS = {
    "C7.4": ("platform-engineer", ["testing-engineer", "veilleur-mutants"], False),
    "C7.3": ("chef-de-projet", ["csi-engineer"], False),
    "C7.1": ("platform-engineer", ["testing-engineer"], False),
    "C9.3": ("mainteneur-securite", ["appsec"], False),
    "C4.1": ("lead-developer", _SECU, True),
    "C4.8": ("lead-developer", _SECU + ["dpo"], True),
    "C4.9": ("lead-developer", _SECU + ["chercheur-ux"], True),
    "C12.1": ("dpo", ["appsec", "testing-engineer"], True),
    "C9.6": ("platform-engineer", ["architecte-securite"], False),
    "C1.7": ("lead-developer", _SECU + ["veilleur-reglementaire"], True),
    "C4.6": ("lead-developer", ["architecte-securite", "dpo"], True),
    "C4.7": ("lead-developer", _SECU, True),
    "C4.2": ("lead-developer", ["appsec", "chercheur-ux"], True),
    "C1.1": ("lead-developer", _JURIDIQUE + ["appsec"], True),
    "C1.3": ("lead-developer", _JURIDIQUE, False),
    "C1.8": ("veilleur-reglementaire", ["testing-engineer"], False),
    "C2.4": ("lead-developer", _JURIDIQUE, True),
    "C2.5": ("lead-developer", _JURIDIQUE + ["veilleur-mutants"], True),
    "C2.6": ("chercheur-ux", ["testing-engineer", "appsec"], True),
    "C5.2": ("testing-engineer", ["testeur-exploratoire"], False),
    "C5.1": ("chercheur-ux", ["testeur-exploratoire"], False),
    "C10.1": ("product-manager", ["architecte-securite"], False),
    "C1.2": ("lead-developer", _JURIDIQUE + ["appsec"], True),
    "C1.4": ("lead-developer", _JURIDIQUE, True),
    "C1.5": ("lead-developer", _JURIDIQUE + ["appsec"], True),
    "C1.6": ("chercheur-ux", ["testeur-exploratoire", "appsec"], True),
    "C2.3": ("lead-developer", _JURIDIQUE, True),
    "C3.1": ("lead-developer", ["testeur-exploratoire", "appsec"], True),
    "C3.2": ("lead-developer", ["architecte-securite", "testing-engineer"], True),
    "C3.3": ("lead-developer", ["architecte-securite", "testing-engineer"], True),
    "C4.4": ("lead-developer", ["appsec", "chercheur-ux"], True),
    "C4.5": ("lead-developer", ["testing-engineer"], True),
    "C5.3": ("chercheur-ux", ["testeur-exploratoire"], False),
    "C6.1": ("chercheur-ux", ["testing-engineer"], False),
    "C7.2": ("testing-engineer", ["csi-engineer"], False),
    "C8.1": ("testeur-exploratoire", ["chercheur-ux"], False),
    "C8.2": ("testeur-exploratoire", ["chercheur-ux"], False),
    "C8.3": ("testeur-exploratoire", ["testing-engineer"], False),
    "C8.4": ("support-engineer", ["csi-engineer"], False),
    "C9.1": ("platform-engineer", ["architecte-securite"], True),
    "C9.2": ("platform-engineer", ["testing-engineer"], False),
    "C9.4": ("csi-engineer", ["architecte-securite"], False),
    "C12.2": ("dpo", ["juriste-contrats", "veilleur-reglementaire"], False),
    "C13.1": ("stratege-produit-marche", ["juriste-contrats"], False),
    "C13.2": ("stratege-produit-marche", ["growth-engineer", "chercheur-ux"], False),
    "C9.5": ("chef-de-projet", ["platform-engineer"], False),
    "C14.1": ("platform-engineer", ["estimateur-capacite-cout"], False),
    "C14.2": ("architecte", ["chercheur-ux"], False),
    "C14.3": ("analyste", ["dpo", "architecte-securite"], False),
    "C14.4": ("analyste", ["stratege-produit-marche"], False),
}
# Écrite dans foyer#123, pas encore dans le sous-module épinglé.
PAS_ENCORE_FUSIONNEES = {"chasseur-de-failles"}

CLOS = {"fait", "sans objet"}

INVARIANTS = [
    ("1. Un identifiant reçu ne donne jamais accès hors périmètre", "C4.1, C4.7", "2, puis 3"),
    ("2. Le rôle décide du geste", "C4.1, REL-15", "2"),
    ("3. Montants, quotités et quorum calculés par le serveur", "C1.1, C2.5", "4"),
    ("4. Un transfert d'ACP ne perd rien", "C1.7", "3"),
    ("5. La somme des quotes-parts égale l'appel", "C2.5 (TST-08)", "4"),
]


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def paquets_ajoutes():
    return json.loads(lire(os.path.join(CADRAGE, "paquets-relecture.json")))["paquets"]


def exigences():
    """Capacité → FR, lu dans les titres du PRD."""
    par_cap = {}
    for fr, caps in re.findall(r"^### (FR-\d+) — .* · (.+)$",
                               lire(os.path.join(CADRAGE, "prd.md")), re.M):
        for c in re.findall(r"C\d+\.\d+", caps):
            par_cap.setdefault(c, []).append(fr)
    return par_cap


def controles(ajouts):
    erreurs = []
    connues = [c[0] for c in B.CAPACITES]
    placees = [c for _, _, caps, _ in LOTS for c in caps]
    for c in connues:
        if placees.count(c) != 1:
            erreurs.append(f"{c} : présente {placees.count(c)} fois dans les lots")
        if c not in PERSONAS:
            erreurs.append(f"{c} : aucune persona")
    erreurs += [f"{c} : inconnue du backlog" for c in set(placees) - set(connues)]

    racine = os.path.join(DEPOT, ".foyer")
    if not os.path.isdir(os.path.join(racine, "personas")):
        erreurs.append(".foyer vide : git submodule update --init .foyer")
    else:
        existantes = {f[:-3] for f in os.listdir(os.path.join(racine, "personas"))}
        existantes |= {re.sub(r"^\d+-", "", f[:-3])
                       for f in os.listdir(os.path.join(racine, "bmad", "personas"))}
        citees = {p for t, r, _ in PERSONAS.values() for p in [t] + r}
        citees |= {a["tient"] for a in ajouts}
        erreurs += [f"persona absente de .foyer : {p}"
                    for p in sorted(citees - existantes - PAS_ENCORE_FUSIONNEES)]
    lots = {l[0] for l in LOTS}
    erreurs += [f"{a['id']} : lot {a['lot']} inconnu" for a in ajouts if a["lot"] not in lots]
    ids = [a["id"] for a in ajouts]
    erreurs += [f"{i} : en double" for i in sorted({i for i in ids if ids.count(i) > 1})]
    return erreurs


def cout(tailles):
    return sum(B.JOURS[t] for t in tailles), sum(B.TOURS[t] for t in tailles)


def court(titre, n=95):
    titre = titre.replace("|", "\\|")
    return titre if len(titre) <= n else titre[:n - 1] + "…"


def rendu(vivantes, ajouts):
    corps, ecrites, fr = B.corps_des_issues(), B.stories_ecrites(), exigences()
    caps = {c[0]: c for c in B.CAPACITES}
    constats = {}
    for c in B.CONSTATS:
        constats.setdefault(c["capacite"], []).append(c)

    def pret(cle, texte=""):
        return any(t and not B._pret.manquants(t) for t in (texte, ecrites.get(cle, "")))

    def etat(cle, taille, num=None, reserve=False):
        if num in B.A_VERIFIER:
            return "à fermer ?"
        if taille == "P":
            return "chapeau"
        if taille == "X":
            return "à découper"
        ok = pret(cle, corps.get(num, "") if num else "")
        return ("prête" if ok else "à écrire") + (", réservé" if reserve else "")

    def depend(cle):
        m = re.search(r"\*\*Dépend de\*\* : (.+)", ecrites.get(cle, ""))
        d = [] if not m or m.group(1).strip() == "aucune" else [m.group(1).strip()]
        return ", ".join(d) or "—"

    # (lot, capacité, clé, titre, taille, état, dépendance)
    P = []
    for lot, _, liste, _ in LOTS:
        for a in (x for x in ajouts if x["lot"] == lot):
            P.append((lot, None, a["id"], a["titre"], a["taille"], a.get("etat", "à signer"),
                      a.get("depend", "—")))
        for cid in liste:
            for n, t in sorted(caps[cid][4].items()):
                P.append((lot, cid, f"#{n}", vivantes[n]["title"], t,
                          etat(str(n), t, num=n), depend(str(n))))
            for c in constats.get(cid, []):
                P.append((lot, cid, c["id"], c["titre"], c["taille"],
                          etat(c["id"], c["taille"], reserve=c["reserve"]), depend(c["id"])))

    signes = [p for p in P if p[1]]
    neufs = [p for p in P if not p[1]]
    a_fermer = [p for p in P if p[5] == "à fermer ?"]
    # Le coût est un RESTE à faire : un paquet clos ne compte plus.
    j = lambda ps: cout([p[4] for p in ps if p[5] not in CLOS])
    out = []
    w = out.append

    w("## 1. Vue d'ensemble")
    w("")
    w(f"**{len(P)} paquets de travail** : {len(vivantes)} issues ouvertes, "
      f"{len(B.CONSTATS)} constats de la revue des personas et du rétrofit, "
      f"{len(neufs)} paquets ajoutés par la relecture du 2026-12-23.")
    w("")
    w("| Lot | Contenu | Paquets | Prêts | Jours | Tours | Sortie |")
    w("|---|---|---:|---:|---:|---:|---|")
    for lot, titre, _, sortie in LOTS:
        ps = [p for p in P if p[0] == lot]
        jours, tours = j(ps)
        prets = sum(p[5].startswith("prête") for p in ps)
        cj = "non chiffré" if lot == "8" else f"{jours:.2f}"
        w(f"| **{lot}** | {titre} | {len(ps)} | {prets} | {cj} | {tours or '—'} | {sortie} |")
    w(f"| | **Total** | **{len(P)}** | **{sum(p[5].startswith('prête') for p in P)}** "
      f"| **{j(P)[0]:.2f}** | **{j(P)[1]}** | |")
    w("")
    w(f"- **Déjà au backlog signé** : {j(signes)[0]:.2f} jours. "
      f"**Ajoutés ici, non signés** : {j(neufs)[0]:.2f} jours.")
    w(f"- **À retrancher sans doute** : {len(a_fermer)} issues marquées « à fermer ? », "
      f"soit {j(a_fermer)[0]:.2f} jours. Le PO ferme, sur preuve.")
    w("- Les jours mesurent le temps du superviseur (S 0,5 · M 0,75 · L 1), les tours le "
      "coût des agents. Première passe. Un premier coût réel, mesuré en septembre, est au "
      "[Gantt](GANTT_PASSES_v0_1_0.md). Le temps des "
      "gardiens et du pentester **n'est pas compté** : il n'a jamais été mesuré.")
    w("")
    w("**Enchaînement.** 0 → 1 → 2 → 3 → 4 → 5 → 7 → 8. Le lot 6 avance en parallèle dès la "
      "fin du lot 0. Dans le lot 1 : EXP-14, puis le reste du bloc A, puis RET-01. C9.6 "
      "passe avant le lot 3, dont les migrations ne se défont pas.")
    w("")
    w("## 2. Décisions du PO")
    w("")
    w("| # | Question | Proposition | Bloque |")
    w("|---|---|---|---|")
    w("| D1 | Quand accepter une donnée réelle ? | **Tranché le 2026-12-23** : fin du lot 4 "
      "(A12) | — |")
    w("| D2 | Réactiver GitHub Actions (EXP-01, A2) | **Fait le 2026-12-23**, contrôles seulement | — |")
    w("| D3 | Signer les 34 stories du lot 1 | **Signées le 2026-12-23**, toutes | — |")
    w("| D4 | Avancer la recherche du pilote | **Tranché le 2026-12-23** : dès maintenant "
      "(A13) | — |")
    w("| D5 | Fusionner foyer#123 : pentester à chaque story, chasse avant livraison | "
      "Après deux corrections : le rôle qui livre ignore la phase R, et le test par story "
      "n'est pas borné | lots 2 et 7 |")
    w("| D6 | Quorum à 50 % (A11) | **Tranché le 2026-12-23** : plus de la moitié des personnes "
      "et au moins la moitié des quotités | — |")
    w("| D7 | Base légale de l'identité partagée (A10) | Avis qualifié, demande du PO à "
      "envoyer | donnée réelle |")
    w("| D8 | Quand redéployer la démo ? | **Suspendu le 2026-12-23** : après EXP-02, EXP-03, "
      "les failles d'accès de #1173 et le changement du mot de passe superadmin | démo |")
    w("")
    w("## 3. Où chaque promesse est prouvée")
    w("")
    w("| Invariant du brief | Capacités | Lot |")
    w("|---|---|---|")
    for ligne in INVARIANTS:
        w("| " + " | ".join(ligne) + " |")
    w("")
    w("## 4. Qui tient, qui relit")
    w("")
    w("Personas de `.foyer`, appelables par les agents `foyer-*` de `.claude/agents/`. "
      "Celui qui tient n'est jamais celui qui relit. Le product owner relit "
      "`@happy` partout et décide seul des points irréversibles.")
    w("")
    w("| Persona | Tient | Relit |")
    w("|---|---|---|")
    noms = sorted({p for t, r, _ in PERSONAS.values() for p in [t] + r}
                  | {a["tient"] for a in ajouts})
    for p in noms:
        tient = [c for l in LOTS for c in l[2] if PERSONAS[c][0] == p]
        tient += [a["id"] for a in ajouts if a["tient"] == p]
        relit = [c for l in LOTS for c in l[2] if p in PERSONAS[c][1]]
        note = " *(foyer#123)*" if p in PAS_ENCORE_FUSIONNEES else ""
        w(f"| {p}{note} | {', '.join(tient) or '—'} | {', '.join(relit) or '—'} |")
    exposees = [c for l in LOTS for c in l[2] if PERSONAS[c][2]]
    vus = [p for p in signes if p[1] in exposees and p[4] not in "PX" and p[5] != "à fermer ?"]
    w(f"| pentester *(foyer#123)* | — | {len(vus)} paquets des {len(exposees)} capacités "
      "exposées, au sixième temps de la story |")
    w("")
    w("## 5. Les paquets, lot par lot")
    w("")
    w("État : **prête** (les huit éléments BMAD sont présents, contrôle de forme), **à "
      "écrire**, **à signer** (ajouté par la relecture), **fait**, **chapeau** (compté dans ses "
      "filles), **à fermer ?**. *Réservé* : le détail est dans #1173.")
    w("")
    for lot, titre, liste, sortie in LOTS:
        ps = [p for p in P if p[0] == lot]
        w(f"### Lot {lot} — {titre}")
        w("")
        w(f"*{len(ps)} paquets, {j(ps)[0]:.2f} jours. Sortie : {sortie}*")
        w("")
        siens = [a for a in ajouts if a["lot"] == lot]
        if siens:
            w("| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |")
            w("|---|---|---|---|---|---|---|---|")
            for a in siens:
                w(f"| {a['id']} | {a['titre']} | {a['constat']} | {a['tient']} | {a['taille']} "
                  f"| {a.get('etat', 'à signer')} | {a.get('depend', '—')} | {a['bloque']} |")
            w("")
        for cid in liste:
            cp = [p for p in ps if p[1] == cid]
            t, r, expo = PERSONAS[cid]
            w(f"#### {lot}.{cid} — {caps[cid][2]}")
            w("")
            w(f"**{caps[cid][3]}** · exigence : {', '.join(fr.get(cid, [])) or 'ses issues'} · "
              f"{j(cp)[0]:.2f} j · tient : {t} · relisent : {', '.join(r)}"
              + (" · exposée" if expo else ""))
            w("")
            deps = any(p[6] != "—" for p in cp)
            w("| Paquet | Intitulé | Taille | État |" + (" Dépend de |" if deps else ""))
            w("|---|---|---|---|" + ("---|" if deps else ""))
            for p in cp:
                w(f"| {p[2]} | {court(p[3])} | {p[4]} | {p[5]} |"
                  + (f" {p[6]} |" if deps else ""))
            w("")
    return "\n".join(out).strip()


def main():
    ajouts = paquets_ajoutes()
    vivantes = B.issues_ouvertes()
    _, trous = B.verifier(vivantes)
    erreurs = trous + controles(ajouts)
    if erreurs:
        print("\n".join(erreurs), file=sys.stderr)
        return 1
    if "--verifier" in sys.argv:
        print(f"WBS complet : {len(vivantes)} issues, {len(B.CONSTATS)} constats, "
              f"{len(ajouts)} paquets ajoutés, {len(B.CAPACITES)} capacités.")
        return 0
    texte = lire(SORTIE)
    if texte.count(DEBUT) != 1 or texte.count(FIN) != 1:
        print("balises WBS absentes ou en double", file=sys.stderr)
        return 1
    neuf = texte.split(DEBUT)[0] + DEBUT + "\n\n" + rendu(vivantes, ajouts) \
        + "\n\n" + FIN + texte.split(FIN)[1]
    with open(SORTIE, "w", encoding="utf-8") as f:
        f.write(neuf)
    print("docs/WBS_v0_1_0.md : écrit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
