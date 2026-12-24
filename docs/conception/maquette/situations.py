"""Ce que les exemples du contrat ne montrent pas : autres personnes, autres dates, autres refus.

Écrit à la main, avec les données fictives du PRD (§ 6). Chaque valeur est contrôlée par
construire.py contre le schéma de sa route. Format : nom -> (route, statut, valeur).
"""
import copy
import json
from pathlib import Path

API = json.loads((Path(__file__).parent / "../../../openapi/koprogo.openapi.json").read_text(encoding="utf-8"))
SITUATIONS = {}


def ex(route, statut="200"):
    verbe, chemin = route.split(" ", 1)
    contenu = API["paths"]["/api/v1" + chemin][verbe.lower()]["responses"][statut]["content"]["application/json"]
    return copy.deepcopy(contenu["example"] if "example" in contenu else next(iter(contenu["examples"].values()))["value"])


def dit(nom, route, valeur, statut="200"):
    assert nom not in SITUATIONS, nom
    SITUATIONS[nom] = (route, statut, valeur)


def page(nom, route, elements, **autres):
    if route == "GET /moi/echeances":
        elements = sorted(elements, key=lambda e: e["avant_le"])
    dit(nom, route, {"elements": elements, **autres})


def refus(nom, route, code, message, action, regle=None, article=None, statut="422"):
    v = {"code": code, "message": message, "action": action}
    if regle:
        v["regle"] = regle
    if article:
        v["article"] = article
    dit(nom, route, v, statut)


def I(n):
    return f"0193f0a1-7c00-7000-8000-{n:012d}"


# --- Les personnes, les lots -------------------------------------------------------------
ACP = I(1)
P = {"nadia": I(2), "bruno": I(31), "paul": I(32), "omar": I(33), "claire": I(34), "lin": I(35),
     "ida": I(46), "eve": I(47), "marc": I(48), "anne": I(201), "karim": I(202), "sofia": I(203)}
NOM = {k: k.capitalize() + " Exemple" for k in P} | {"eve": "Ève Exemple"}
LOTS = [("A1", 40, "appartement", 160, ["bruno"]), ("A2", 6, "appartement", 160, ["nadia"]),
        ("B1", 50, "appartement", 160, ["paul"]), ("B2", 51, "appartement", 160, ["lin"]),
        ("C1", 52, "appartement", 150, ["omar"]), ("C2", 53, "appartement", 150, ["eve", "marc"]),
        ("G1", 54, "garage", 30, ["bruno"]), ("G2", 55, "garage", 30, ["lin"])]
IDLOT = {n: I(i) for n, i, *_ in LOTS}
QUOT = {n: q for n, _, _, q, _ in LOTS}


def cite(qui):
    return {"personne": P[qui], "nom": NOM[qui]}


def lots(vu_par=None, a2="nadia", mandataire=True, sans=()):
    r = []
    for num, i, nature, q, qui in LOTS:
        qui = [a2] if num == "A2" else qui
        l = {"identifiant": I(i), "numero": num, "nature": nature, "quotites": q,
             "participation_suspendue": num == "C2" and not mandataire}
        if (vu_par is None or vu_par in qui) and num not in sans:
            n = len(qui)
            l["titulaires"] = [{**cite(x), "droit": "indivision" if n > 1 else "propriete",
                                "numerateur": 1, "denominateur": n} for x in qui]
            if n > 1 and mandataire:
                l["mandataire"] = P["eve"]
        r.append(l)
    return r


L = "GET /acps/{acp}/lots"
page("lots_tous", L, lots())
page("lots_ida", L, lots(a2="ida"))
page("lots_sans_a2", L, lots(sans=("A2",), mandataire=False))
page("lots_c2_suspendu", L, lots(mandataire=False))
for qui in ("nadia", "bruno", "paul"):
    page(f"lots_{qui}", L, lots(vu_par=qui))
page("lots_vus_ida", L, lots(vu_par="ida", a2="ida"))
page("lots_sans_noms", L, lots(vu_par="personne"))
vente_a_confirmer = lots()
vente_a_confirmer[1]["vente"] = ex(L)["elements"][0]["vente"]
page("lots_vente", L, vente_a_confirmer)

dit("participants", "POST /acps/{acp}/participants/demandes", {"elements": [
    {"nom": NOM[q], "adresse": "Rue des Tilleuls 1, 1000 Bruxelles", "quotites": n, "lots": l, "personne": P[q]}
    for q, n, l in (("bruno", 190, ["A1", "G1"]), ("nadia", 160, ["A2"]), ("paul", 160, ["B1"]),
                    ("lin", 190, ["B2", "G2"]), ("omar", 150, ["C1"]), ("eve", 150, ["C2"]))]}, "201")

A = "GET /acps/{acp}/actes-de-base"
base = ex(A)["elements"][0]
manque = copy.deepcopy(base) | {"etat": "brouillon", "somme": 999, "ecart": 1}
manque["lots"][-1]["quotites"] = 29
dit("acte_999", "PUT /acps/{acp}/actes-de-base/{acte}", manque)

page("acte_999_liste", A, [manque])
bureau = copy.deepcopy(base) | {"identifiant": I(225), "etat": "brouillon", "effet": "2027-10-01", "piece": I(226), "somme": 1000, "ecart": 0,
                                "remplace": base["identifiant"]}
bureau.pop("valide_le", None)
bureau["lots"][3]["nature"] = "bureau"
page("acte_bureau", A, [bureau, base])

# --- L'ACP -------------------------------------------------------------------------------
G = "GET /acps/{acp}"
acp = ex(G)
dit("acp_naissante", G, {k: v for k, v in acp.items() if k not in ("syndic", "nom_syndic", "bce", "exercice")}
    | {"etat_mandat": "absent", "lu_au": "2026-12-28"})
dit("acp_claire", G, acp | {"syndic": I(39), "nom_syndic": NOM["claire"], "lu_au": "2027-04-02", "passation": I(28),
    "bce": {"syndic_declare": cite("bruno"), "declare_le": "2025-04-02", "conforme_au_titre": False}})
dit("acp_claire_ok", G, acp | {"syndic": I(39), "nom_syndic": NOM["claire"], "lu_au": "2027-04-14",
    "bce": {"syndic_declare": cite("claire"), "declare_le": "2027-04-02", "conforme_au_titre": True}})
dit("acp_echue", G, acp | {"etat_mandat": "echu", "lu_au": "2028-04-04", "exercice": 2028})
sans = {k: v for k, v in acp.items() if k not in ("syndic", "nom_syndic")}
dit("acp_absente", G, sans | {"etat_mandat": "absent", "lu_au": "2028-05-02", "exercice": 2028,
    "bce": {"syndic_declare": cite("bruno"), "declare_le": "2025-04-02", "conforme_au_titre": False}})
dit("acp_claire_2028", G, acp | {"syndic": I(239), "nom_syndic": NOM["claire"], "lu_au": "2028-06-01", "exercice": 2028,
    "bce": {"syndic_declare": cite("bruno"), "declare_le": "2025-04-02", "conforme_au_titre": False}})
page("registre_vide", "GET /acps", [])
for n in ("naissante", "absente", "claire_2028"):
    page("acps_" + n, "GET /acps", [SITUATIONS["acp_" + n][2]])


# --- Les titres --------------------------------------------------------------------------
def titre(n, qui, nature, etat="en_cours", debut="2026-01-01", fin=None, manque=(), **k):
    v = {"identifiant": I(n), "acp": ACP, "nom": NOM[qui], "nature": nature, "etat": etat, "debut": debut,
         "preuves_manquantes": list(manque)}
    if k.pop("inscrite", True):
        v["personne"] = P[qui]
    return v | ({"fin": fin} if fin else {}) | k


COPRO = {q: titre(n, q, "coproprietaire") for q, n in
         (("bruno", 210), ("nadia", 3), ("paul", 211), ("lin", 212), ("omar", 213), ("eve", 214))}
COPRO["ida"] = titre(215, "ida", "coproprietaire", debut="2027-06-15")
bruno = titre(38, "bruno", "syndic", debut="2025-04-01", fin="2028-03-31", remuneration="gratuit", piece=I(82))
bruno_clos = bruno | {"etat": "clos", "fin": "2027-03-31"}
bruno_sortant = bruno_clos | {"passation": I(28)}
bruno_echu = bruno | {"etat": "echu"}
bruno_parti = bruno | {"etat": "clos", "fin": "2028-04-30"}
paul = titre(216, "paul", "membre_conseil", debut="2026-03-10")
paul27 = titre(217, "paul", "membre_conseil", debut="2027-03-12")
lin = titre(218, "lin", "commissaire_aux_comptes", debut="2027-03-12")
karim = titre(219, "karim", "comptable_externe", debut="2026-03-10", pouvoirs=["encoder", "lire_comptes"])
anne = titre(220, "anne", "delegue", debut="2027-01-01", fin="2027-12-31", pouvoirs=["encoder"])
anne_clos = anne | {"etat": "clos", "fin": "2027-03-31"}
anne_neuve = titre(45, "anne", "delegue", "a_confirmer", "2027-04-05", "2028-03-31", pouvoirs=["encoder"], piece=I(221),
                   a_inscrire=[{"nature": "humain", "nom": NOM["anne"], "adresse": "Rue Haute 4, 1000 Bruxelles",
                                "courriel": "anne@exemple.invalid"}])
lin26 = titre(224, "lin", "commissaire_aux_comptes", debut="2026-03-10")
claire_prete = ex("GET /acps/{acp}/titres")["elements"][1]
claire = titre(39, "claire", "syndic", debut="2027-04-01", fin="2030-03-31", remuneration="forfait", decision=I(64), piece=I(25),
               manque=("assurance", "bce", "agreation"))
claire_ok = claire | {"preuves_manquantes": ["agreation"]}
claire28_prete = claire_prete | {"identifiant": I(239), "debut": "2028-06-01", "fin": "2031-05-31", "decision": I(240), "piece": I(241)}
claire28 = claire | {"identifiant": I(239), "debut": "2028-06-01", "fin": "2031-05-31", "decision": I(240), "piece": I(241)}

T = "GET /acps/{acp}/titres"
autres = [paul27, lin, karim]
page("titres_jan", T, [bruno, paul, lin26, karim, anne])
page("titres_sans_anne", T, [bruno, paul, lin26, karim])
page("titres_mars", T, [bruno, *autres, anne])
page("titres_a_confirmer", T, [claire_prete, bruno])
page("titres_a_clore", T, [claire | {"etat": "a_venir"}, bruno])
page("titres_avril", T, [claire, *autres, bruno_clos, anne_clos])
page("titres_avril_ok", T, [claire_ok, *autres, bruno_clos, anne_clos])
page("titres_delegation", T, [anne_neuve])
page("titres_echu", T, [bruno_echu, *autres])
page("titres_absent", T, [*autres, bruno_parti])
page("titres_confirmer_2028", T, [claire28_prete])
page("titres_juin_2028", T, [claire28, *autres, bruno_parti])
page("titres_vides", T, [])

M = "GET /moi"


def moi(nom, qui, titres, admin=False):
    dit(nom, M, {"personne": P[qui], "nom": NOM[qui], "administrateur": admin, "titres": titres})


moi("moi_sofia", "sofia", [], True)
moi("moi_bruno", "bruno", [bruno, COPRO["bruno"]])
moi("moi_bruno_sortant", "bruno", [bruno_sortant, COPRO["bruno"]])
moi("moi_bruno_echu", "bruno", [bruno_echu, COPRO["bruno"]])
moi("moi_bruno_copro", "bruno", [COPRO["bruno"]])
moi("moi_paul", "paul", [paul27, COPRO["paul"]])
moi("moi_anne", "anne", [anne])
moi("moi_anne_vide", "anne", [])
moi("moi_karim", "karim", [karim])
moi("moi_claire", "claire", [claire])
moi("moi_claire_ok", "claire", [claire_ok])
moi("moi_ida", "ida", [COPRO["ida"]])
moi("moi_lin", "lin", [lin26, COPRO["lin"]])

D = "GET /moi/donnees"
for qui, n in (("bruno", [COPRO["bruno"]]), ("paul", [COPRO["paul"]]), ("ida", [COPRO["ida"]]), ("sofia", []), ("anne", []),
               ("karim", [karim]), ("claire", [claire]), ("lin", [lin26, COPRO["lin"]])):
    dit(f"donnees_{qui}", D, {"personne": P[qui], "nom": NOM[qui], "titres": n, "consultations": [], "coordonnees": {
        "adresse": "Rue Exemple 1, 1000 Bruxelles", "courriel": f"{qui}@exemple.invalid"}})

# --- Ce qui attend -----------------------------------------------------------------------
E = "GET /moi/echeances"


def ech(quoi, pourquoi, article, avant, objet=None, retard=False):
    return {"acp": ACP, "nom_acp": "Les Tilleuls", "quoi": quoi, "pourquoi": pourquoi, "article": article,
            "avant_le": avant, "en_retard": retard} | ({"objet": objet} if objet else {})


page("ech_preparer", E, [
    ech("Préparer l'assemblée de l'année", "Elle se tient entre le 1er et le 15 mars, selon le règlement de l'immeuble.", "3.87 § 2", "2027-02-25"),
    ech("Appeler les fonds du deuxième trimestre", "Le budget 2027 le prévoit.", "3.86 § 3", "2027-04-01")])
page("ech_convoquer", E, [
    ech("Envoyer la convocation", "Quinze jours au moins avant l'assemblée du 12 mars.", "3.87 § 3", "2027-02-25", I(10)),
    ech("Appeler les fonds du deuxième trimestre", "Le budget 2027 le prévoit.", "3.86 § 3", "2027-04-01")])
page("ech_seance", E, [ech("Tenir l'assemblée", "Elle est convoquée pour ce soir, à 19 h.", "3.87 § 5", "2027-03-12", I(10))])
page("ech_pv", E, [ech("Transmettre le PV signé", "Trente jours au plus après l'assemblée.", "3.87 § 12", "2027-04-11", I(10))])
page("ech_seconde", E, [ech("Convoquer une seconde séance", "Le quorum manquait le 12 mars. La suivante décide sans quorum.", "3.87 § 5", "2027-03-15", I(10))])
page("ech_fevrier", E, [
    ech("Valider une facture", "Elle est encodée, et elle attend votre accord.", "3.89 § 5", "2027-02-28", I(18)),
    ech("Envoyer la convocation", "Quinze jours au moins avant l'assemblée du 12 mars.", "3.87 § 3", "2027-02-25", I(10))])
page("ech_appel", E, [
    ech("Appeler les fonds du deuxième trimestre", "Le budget 2027 est voté.", "3.86 § 3", "2027-04-01", I(16)),
    ech("Transmettre le dossier au nouveau syndic", "Trente jours au plus après la fin du mandat.", "3.89 § 5, 7°", "2027-04-30")])
page("ech_sortant", E, [ech("Transmettre le dossier au nouveau syndic", "Trente jours au plus après la fin de votre mandat.", "3.89 § 5, 7°", "2027-04-30", I(28))])
page("ech_claire", E, [
    ech("Afficher votre nomination", "Sous huit jours, à l'entrée de l'immeuble.", "3.89 § 2", "2027-04-09"),
    ech("Déposer vos preuves de syndic", "Assurance, Banque-Carrefour des Entreprises, agréation.", "3.89 § 5, 8°", "2027-04-09"),
    ech("Recevoir le dossier de Bruno Exemple", "Il a trente jours pour le remettre.", "3.89 § 5, 7°", "2027-04-30", I(28))])
page("ech_vente", E, [ech("Donner les informations au notaire", "Vente du lot A2, demandée le 1er avril.", "3.94 § 1er", "2027-04-16", I(29))])
page("ech_releves", E, [ech("Donner les quatre relevés au notaire", "Vente du lot A2, demandée le 25 mai.", "3.94 § 2", "2027-06-24", I(29))])
page("ech_echu", E, [
    ech("Convoquer une assemblée pour nommer un syndic", "Votre mandat est échu depuis le 31 mars.", "3.89 § 1er", "2028-04-15", retard=False),
    ech("Payer la réparation de la chaudière", "Elle est urgente : l'immeuble n'a plus de chauffage.", "3.89 § 5", "2028-04-10", I(250))])
page("ech_urgence", E, [ech("Convoquer une assemblée pour nommer un syndic", "Votre mandat est échu depuis le 31 mars.", "3.89 § 1er", "2028-04-15")])
page("ech_vide", E, [])

# --- L'assemblée du 12 mars --------------------------------------------------------------
AG = "GET /acps/{acp}/assemblees/{assemblee}"
ag = ex(AG)
points = {p["rang"]: p for p in ag["points"]}


def nu(rang):
    return {k: v for k, v in points[rang].items() if k not in ("resultat", "vote")}


def vote(majorite, pour, contre, requis, texte, resultat="adopte", decision=None, abst=0):
    v = {"majorite": majorite, "pour": pour, "contre": contre, "abstentions": abst, "base_calcul": pour + contre,
         "requis": requis, "plafonnes": [], "exclus": [], "resultat": resultat, "explication": texte}
    return v | ({"decision": decision} if decision else {})


V = "POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote"
v1 = vote("absolue", 660, 0, 331, "Il faut plus de la moitié des 660 voix émises, soit 331. Il y en a 660 pour.", decision=I(63))
v7 = vote("absolue", 850, 0, 426, "Il faut plus de la moitié des 850 voix émises, soit 426. Il y en a 850 pour.", decision=I(64))
v6 = points[6]["vote"]
dit("vote_comptes", V, v1, "201")
dit("vote_syndic", V, v7, "201")
dit("vote_toiture_rejetee", V, vote("deux_tiers", 350, 310, 440, "Deux tiers des 660 voix émises font 440. Il y en a 350 pour.", "rejete"), "201")
dit("vote_toiture_unanime", V, vote("deux_tiers", 660, 0, 440, "Deux tiers des 660 voix émises font 440. Il y en a 660 pour.", decision=I(8)), "201")


def voté(rang):
    p = copy.deepcopy(points[rang])
    if rang in (1, 2, 3, 4):
        p["vote"] = v1 | {"decision": I(60 + (rang + 2) % 7)}
    if rang == 7:
        p["vote"] = v7
    return p


COMMUN = {k: ag[k] for k in ("identifiant", "nature", "le", "lieu", "lieu_distant")}
RANGS = (1, 2, 3, 4, 5)
dit("ag_ordre", AG, COMMUN | {"etat": "en_preparation", "points": [nu(r) for r in RANGS]})
dit("ag_six", AG, COMMUN | {"etat": "en_preparation", "points": [nu(r) for r in (*RANGS, 6)]})
dit("point_claire", "POST /acps/{acp}/assemblees/{assemblee}/points", nu(7), "201")
dit("ag_prete", AG, COMMUN | {"etat": "en_preparation", "points": [nu(r) for r in points]})
dit("ag_convoquee", AG, COMMUN | {"etat": "convoquee", "points": [nu(r) for r in points]})
ouverte = COMMUN | {"etat": "ouverte", "quorum": ag["quorum"], "observations_occupants": ag["observations_occupants"]}
quatre, cinq = ag["presences"][:4], ag["presences"]
dit("ag_ouverte", AG, ouverte | {"presences": quatre, "points": [nu(r) for r in points]})
dit("ag_toiture", AG, ouverte | {"presences": quatre, "points": [voté(r) for r in RANGS] + [nu(6), nu(7)]})
dit("ag_apres_toiture", AG, ouverte | {"presences": quatre, "points": [voté(r) for r in range(1, 7)] + [nu(7)]})
dit("ag_avec_lin", AG, ouverte | {"presences": cinq, "points": [voté(r) for r in range(1, 7)] + [nu(7)]})
dit("ag_tout_vote", AG, ouverte | {"presences": cinq, "points": [voté(r) for r in points]})
dit("ag_close", AG, ag | {"points": [voté(r) for r in points]})

AL = "GET /acps/{acp}/assemblees"
avant = {"identifiant": I(230), "nature": "ordinaire", "etat": "close", "le": "2026-03-10T19:00:00+01:00",
         "lieu": "Salle communale", "points": []}
proposition = {"identifiant": I(12), "intitule": "Refaire la toiture", "motif": "L'eau entre au dernier étage.",
               "nature": "travaux_parties_communes", "recue_le": "2027-01-15T10:00:00+01:00", "au_nom_du_conseil": False,
               "inscrite_a": "prochaine_assemblee"}
dit("proposition_toiture", "POST /acps/{acp}/propositions", proposition, "201")


def liste(nom, *assemblees, **k):
    page(nom, AL, list(assemblees), **k)


def copie(nom):
    return copy.deepcopy(SITUATIONS[nom][2])


liste("ags_vide")
liste("ags_jan", propositions=[], requetes=[])
liste("ags_proposee", propositions=[proposition], requetes=[])
liste("ags_ordre", copie("ag_ordre"), propositions=[proposition], requetes=[])
liste("ags_six", copie("ag_six"), propositions=[], requetes=[])
liste("ags_prete", copie("ag_prete"), propositions=[], requetes=[])
liste("ags_convoquee", copie("ag_convoquee"), propositions=[], requetes=[])
liste("ags_ouverte", copie("ag_toiture"), propositions=[], requetes=[])
liste("ags_close", copie("ag_close"), propositions=[], requetes=[])

Q = "POST /acps/{acp}/assemblees/{assemblee}/ouverture"
manque_q = {"tetes_presentes": 3, "tetes_total": 6, "quotites_presentes": 540, "quotites_total": 1000, "atteint": False, "par": "aucun"}
second_q = {"tetes_presentes": 2, "tetes_total": 6, "quotites_presentes": 350, "quotites_total": 1000, "atteint": True, "par": "seconde_seance"}
dit("quorum_manque", Q, manque_q, "201")
dit("quorum_seconde", Q, second_q, "201")
trois = [{**cite(q), "mouvement": "present", "a": "2027-03-12T19:00:00+01:00"} for q in ("bruno", "nadia", "lin")]
dit("ag_manquee", AG, COMMUN | {"etat": "quorum_manque", "quorum": manque_q, "presences": trois, "points": [nu(r) for r in points]})
liste("ags_manquee", copie("ag_manquee"), propositions=[], requetes=[])
AG2 = COMMUN | {"identifiant": I(231), "nature": "seconde_seance", "le": "2027-03-30T19:00:00+02:00"}
dit("ag2_prete", AG, AG2 | {"etat": "en_preparation", "points": [nu(r) for r in points]})
dit("ag2_convoquee", AG, AG2 | {"etat": "convoquee", "points": [nu(r) for r in points]})
deux = [{**cite(q), "mouvement": "present", "a": "2027-03-30T19:00:00+02:00"} for q in ("bruno", "nadia")]
dit("ag2_ouverte", AG, AG2 | {"etat": "ouverte", "quorum": second_q, "presences": deux, "points": [nu(r) for r in points]})
liste("ags2_prete", copie("ag2_prete"), copie("ag_manquee"), propositions=[], requetes=[])
liste("ags2_convoquee", copie("ag2_convoquee"), copie("ag_manquee"), propositions=[], requetes=[])

# --- 2028 : sans syndic, une seule question ----------------------------------------------
AG3 = {"identifiant": I(242), "nature": "extraordinaire", "le": "2028-05-20T10:00:00+02:00", "lieu": "Hall de l'immeuble"}
p3 = {"identifiant": I(243), "rang": 1, "intitule": "Nommer Claire Exemple comme syndic", "nature": "nomination_syndic",
      "majorite": "absolue", "article": "3.87 § 8", "personne_concernee": {"nom": NOM["claire"]},
      "mandat": {"debut": "2028-06-01", "fin": "2031-05-31", "remuneration": "forfait"}}
v3 = vote("absolue", 660, 0, 331, "Il faut plus de la moitié des 660 voix émises, soit 331. Il y en a 660 pour.", decision=I(240))
q3 = {"tetes_presentes": 4, "tetes_total": 6, "quotites_presentes": 660, "quotites_total": 1000, "atteint": True, "par": "double_moitie"}
pres3 = [{**cite(q), "mouvement": "present", "a": "2028-05-20T10:00:00+02:00"} for q in ("nadia", "paul", "lin", "eve")]
pv3 = {"identifiant": I(244), "etat": "valide", "document": I(245), "transmettre_avant_le": "2028-06-19", "piece": I(241),
       "titres_a_confirmer": [I(239)], "a_poster": [P["omar"]]}
dit("quorum_2028", Q, q3, "201")
dit("vote_2028", V, v3, "201")
dit("ag3_vide", AG, AG3 | {"etat": "en_preparation", "points": []})
dit("ag3_prete", AG, AG3 | {"etat": "en_preparation", "points": [p3]})
dit("ag3_convoquee", AG, AG3 | {"etat": "convoquee", "points": [p3]})
dit("ag3_ouverte", AG, AG3 | {"etat": "ouverte", "quorum": q3, "presences": pres3, "points": [p3]})
dit("ag3_votee", AG, AG3 | {"etat": "ouverte", "quorum": q3, "presences": pres3, "points": [p3 | {"resultat": "adopte", "vote": v3}]})
dit("ag3_close", AG, AG3 | {"etat": "close", "quorum": q3, "presences": pres3, "points": [p3 | {"resultat": "adopte", "vote": v3}], "proces_verbal": pv3})
dit("point_2028", "POST /acps/{acp}/assemblees/{assemblee}/points", p3, "201")
dit("pv_2028", "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal", {k: v for k, v in pv3.items() if k not in ("piece", "titres_a_confirmer")} | {"etat": "brouillon", "a_poster": []}, "201")
liste("ags_2028", avant | {"identifiant": I(10), "le": "2027-03-12T19:00:00+01:00"}, propositions=[], requetes=[])
for n in ("ag3_vide", "ag3_prete", "ag3_convoquee", "ag3_ouverte", "ag3_votee", "ag3_close"):
    liste("ags_" + n, copie(n), propositions=[], requetes=[])

DE = "GET /acps/{acp}/decisions"


def decision(n, rang, intitule, le="2027-03-12", jusqu="2027-07-12", assemblee=10, piece=25):
    return {"identifiant": I(n), "assemblee": I(assemblee), "le": le, "intitule": intitule, "resultat": "adopte", "etat": "valide",
            "recours_jusqu_au": jusqu, "rang": rang, "piece": I(piece)}


decs = [decision(64, 7, "Nommer Claire Exemple comme syndic"), decision(8, 6, "Refaire la toiture"),
        decision(62, 4, "Commissaire aux comptes"), decision(61, 3, "Budget extraordinaire 2027"),
        decision(60, 2, "Budget ordinaire 2027"), decision(63, 1, "Approuver les comptes 2026")]
page("decisions_mars", DE, decs)
page("decisions_vides", DE, [])
page("decisions_echu", DE, decs[1:])
page("decisions_2028", DE, [decision(240, 1, "Nommer Claire Exemple comme syndic", "2028-05-20", "2028-09-20", 242, 241)] + decs[1:])

# --- Les comptes -------------------------------------------------------------------------
X = "GET /acps/{acp}/exercices/{exercice}"
exo = ex(X)
mv = {m["identifiant"][-2:]: m for m in exo["mouvements"]}
depart = exo["reprise"]["soldes"]
appele = [s | {"centimes": s["centimes"]} for s in exo["soldes"]]
appele[1] = appele[1] | {"centimes": -52900}
budget_avant = {k: v for k, v in exo["budgets"][0].items() if k not in ("point", "decision")} | {
    "decision_anterieure": {"assemblee_le": "2026-12-10", "intitule": "Budget ordinaire 2027", "piece": I(232)}}
dit("exo_jan", X, exo | {"budgets": [budget_avant], "recettes_centimes": 0, "depenses_centimes": 0, "compte_roulement_centimes": 297500,
    "compte_reserve_centimes": 1200000, "tresorerie_centimes": 1497500, "roulement_centimes": 300000, "reserve_centimes": 1200000,
    "mouvements": [], "soldes": depart})
dit("exo_fev", X, exo | {"budgets": [budget_avant], "recettes_centimes": 0, "compte_roulement_centimes": 287499,
    "compte_reserve_centimes": 1200000, "tresorerie_centimes": 1487499, "roulement_centimes": 289999, "reserve_centimes": 1200000,
    "mouvements": [mv["41"]], "soldes": depart})
dit("exo_mars", X, exo | {"budgets": [budget_avant], "recettes_centimes": 0, "compte_roulement_centimes": 287499,
    "compte_reserve_centimes": 1200000, "tresorerie_centimes": 1487499, "mouvements": [mv["41"]], "soldes": appele})
dit("exo_avril", X, exo | {"budgets": [budget_avant]})
b28 = budget_avant | {"identifiant": I(233), "exercice": 2028, "decision_anterieure": budget_avant["decision_anterieure"]}
b28 = {k: v for k, v in b28.items() if k != "decision_anterieure"} | {"point": I(234), "decision": I(235)}
exo28 = {k: v for k, v in exo.items() if k != "reprise"} | {
    "exercice": 2028, "debut": "2028-01-01", "fin": "2028-12-31", "budgets": [b28], "recettes_centimes": 0, "depenses_centimes": 0,
    "compte_roulement_centimes": 320000, "compte_reserve_centimes": 1260000, "tresorerie_centimes": 1580000,
    "roulement_centimes": 320000, "reserve_centimes": 1260000, "mouvements": [], "soldes": [s | {"centimes": 0} for s in depart]}
chaud = {"identifiant": I(251), "date": "2028-04-05", "fonds": "roulement", "moyen": "virement", "centimes": -185000,
         "libelle": "Réparation de la chaudière", "piece": I(252)}
dit("exo_2028", X, exo28)
dit("exo_2028_urgent", X, exo28 | {"depenses_centimes": 185000, "compte_roulement_centimes": 135000, "tresorerie_centimes": 1395000,
    "roulement_centimes": 135000, "mouvements": [chaud]})


def pour(nom, source, lots_vus):
    """Le même exercice, vu par un copropriétaire : ses soldes seulement."""
    v = copie(source)
    miens = {IDLOT[l] for l in lots_vus}
    v["soldes"] = [s for s in v["soldes"] if s["lot"] in miens]
    if "reprise" in v:
        v["reprise"]["soldes"] = [s for s in v["reprise"]["soldes"] if s["lot"] in miens]
    dit(nom, X, v)


MES = {"nadia": ["A2"], "bruno": ["A1", "G1"], "paul": ["B1"], "ida": ["A2"]}
for m in ("mars", "avril"):
    for q in ("nadia", "bruno", "paul"):
        pour(f"exo_{m}_{q}", f"exo_{m}", MES[q])
for q in ("nadia", "bruno", "paul"):
    pour(f"exo_2028_{q}", "exo_2028_urgent", MES[q])
pour("exo_avril_ida", "exo_avril", [])

C = "GET /acps/{acp}/charges"
charge = ex(C)["elements"][0]
payee = charge | {"etat": "payee", "par_moi": False}


def euro(c):
    s = f"{c // 100:,}".replace(",", " ")
    return f"{s},{c % 100:02d} €"


def parts(id_charge, libelle, total, piece, fonds="roulement"):
    """Parts écrites pour l'exemple, montants ronds : aucun reste à répartir."""
    r = []
    for n, _, _, q, _ in LOTS:
        assert total * q % 1000 == 0, (libelle, n)
        c = total * q // 1000
        r.append({"lot": n, "charge": id_charge, "libelle": libelle, "cle": "quotites", "centimes": c,
                  "calcul": f"{euro(total)} × {q} / 1 000 = {euro(c)}", "piece": piece, "fonds": fonds})
    return r


urgente = {"identifiant": I(250), "etat": "brouillon", "libelle": "Réparation de la chaudière", "centimes": 185000, "fonds": "roulement",
           "date": "2028-04-04", "fournisseur": {"nom": "Chauffage Exemple"}, "iban": "BE68539007547034", "cle": "quotites",
           "fondement": {"nature": "acte_conservatoire"}, "motif_urgence": "Panne de chauffage. Il fait 12 degrés dans les appartements.",
           "piece": I(252), "iban_change": False, "concerne_le_syndic": False, "par_moi": True,
           "parts": parts(I(250), "Réparation de la chaudière", 185000, I(252))}
peinture = {"identifiant": I(253), "etat": "brouillon", "libelle": "Peinture du hall", "centimes": 240000, "fonds": "roulement",
            "date": "2028-04-01", "fournisseur": {"nom": "Peinture Exemple"}, "iban": "BE68539007547034", "cle": "quotites",
            "fondement": {"nature": "budget", "reference": I(233)}, "piece": I(254), "iban_change": False, "concerne_le_syndic": False,
            "par_moi": True, "parts": parts(I(253), "Peinture du hall", 240000, I(254))}
dit("charge_urgente", "POST /acps/{acp}/charges", urgente, "201")
page("charges_vides", C, [])
page("charges_brouillon", C, [charge | {"par_moi": True}])
page("charges_a_valider", C, [charge | {"par_moi": False}])
page("charges_validees", C, [charge | {"etat": "valide", "par_moi": False}])
page("charges_payees", C, [payee])
page("charges_echu", C, [peinture])
page("charges_urgente", C, [urgente, peinture])
page("charges_echu_payee", C, [urgente | {"etat": "payee", "par_moi": False}, peinture])
page("charges_2028", C, [urgente | {"etat": "payee", "par_moi": False}, peinture | {"par_moi": False}])


def charges_de(nom, liste_charges, lots_vus):
    """Un copropriétaire ne voit ni l'IBAN, ni la part d'un autre."""
    page(nom, C, [{k: v for k, v in c.items() if k != "iban"} | {"par_moi": False, "parts": [p for p in c["parts"] if p["lot"] in lots_vus]}
                  for c in liste_charges])


for q in ("nadia", "bruno", "paul"):
    charges_de(f"charges_{q}", [payee], MES[q])
    charges_de(f"charges_2028_{q}", [urgente | {"etat": "payee"}, peinture], MES[q])

AP = "GET /acps/{acp}/appels"


def appel(lot, etat="envoye"):
    n = {"A2": 19}.get(lot, 260 + [x[0] for x in LOTS].index(lot))
    return {"identifiant": I(n), "periode": "2027-T2", "lot": lot, "centimes": 315000 * QUOT[lot] // 1000,
            "dont_reserve_centimes": 15000 * QUOT[lot] // 1000, "echeance": "2027-04-15", "etat": etat}


page("appels_vides", AP, [])
page("appels_envoyes", AP, [appel(l[0]) for l in LOTS])
page("appels_avril", AP, [appel(l[0], "solde" if l[0] == "A2" else "envoye") for l in LOTS])
for q in ("nadia", "bruno", "paul"):
    page(f"appels_{q}", AP, [appel(l) for l in MES[q]])

MP = "GET /acps/{acp}/ma-part"
part_de = {p["lot"]: p for p in charge["parts"]}


def ma_part(nom, lots_vus, appels, solde, paiements=(), depart_c=0, parts_=None, le="2027-01-01", piece=83, **k):
    dit(nom, MP, {"lots": lots_vus, "depart_centimes": depart_c, "depart_le": le, "depart_pieces": [I(piece)], "solde_centimes": solde,
                  "appels": appels, "paiements": list(paiements), "parts": [part_de[l] for l in lots_vus] if parts_ is None else parts_} | k)


ma_part("part_nadia_jan", ["A2"], [], -2500, depart_c=-2500, parts_=[])
ma_part("part_nadia_mars", ["A2"], [appel("A2")], -52900, depart_c=-2500)
ma_part("part_bruno", ["A1", "G1"], [appel("A1"), appel("G1")], -59850)
ma_part("part_paul", ["B1"], [appel("B1")], -50400)
ma_part("part_vide", ["A2"], [], 0, parts_=[])
roul_ida = {"identifiant": I(270), "periode": "Fonds de roulement, à l'achat du lot", "lot": "A2", "centimes": 48000,
            "dont_reserve_centimes": 0, "echeance": "2027-07-15", "etat": "envoye"}
ma_part("part_ida", ["A2"], [roul_ida], -48000, parts_=[], le="2027-06-15", piece=56)
for q in ("nadia", "bruno", "paul"):
    ma_part(f"part_2028_{q}", MES[q], [], 0, le="2028-01-01", parts_=[p for p in urgente["parts"] if p["lot"] in MES[q]])

for q in MES:
    if q != "ida":
        page(f"appels_2028_{q}", AP, [])
page("contrats_vides", "GET /acps/{acp}/contrats", [])
page("litiges_vides", "GET /acps/{acp}/litiges", [])

# --- Les pièces, les annonces ------------------------------------------------------------
PI = "GET /acps/{acp}/pieces"


def piece(n, nature, nom, le="2027-03-12T19:05:00+01:00", visibilite="commune", **k):
    return {"identifiant": I(n), "nature": nature, "nom": nom, "octets": 120400, "empreinte": "9f86d081884c7d65" * 4,
            "visibilite": visibilite, "deposee_le": le} | k


statuts = piece(271, "statuts", "statuts-tilleuls.pdf", "2026-12-28T10:00:00+01:00")
roi = piece(57, "reglement_ordre_interieur", "reglement-interieur.pdf", "2027-01-05T10:00:00+01:00")
facture = piece(58, "facture", "facture-nettoyage-janvier.pdf", "2027-02-01T10:00:00+01:00")
contrat = piece(73, "contrat", "contrat-nettoyage.pdf", "2027-01-08T10:00:00+01:00")
devis = piece(20, "devis", "devis-toiture.pdf", "2027-02-10T10:00:00+01:00")
pv = piece(25, "proces_verbal", "pv-2027-03-12.pdf", "2027-03-20T10:00:00+01:00")
releve = piece(83, "releve_bancaire", "releve-1er-janvier.pdf", "2027-01-05T10:00:00+01:00")
page("pieces_vides", PI, [])
page("pieces_jan", PI, [releve, roi, statuts])
page("pieces_fev", PI, [facture, devis, contrat, releve, roi, statuts])
page("pieces_mars", PI, [pv, facture, devis, contrat, releve, roi, statuts])
page("pieces_comptes", PI, [facture, contrat, releve])
page("pieces_pv", PI, [pv])
page("pieces_acte_vente", PI, [piece(56, "acte_de_vente", "avis-du-notaire-lot-A2.pdf", "2027-06-16T10:00:00+02:00", "privee")])
page("pieces_pv_2028", PI, [piece(241, "proces_verbal", "pv-2028-05-20.pdf", "2028-05-20T12:00:00+02:00")])
page("pieces_2028", PI, [piece(252, "facture", "facture-chaudiere.pdf", "2028-04-04T20:00:00+02:00"), pv, contrat, roi, statuts])

N = "GET /acps/{acp}/annonces"


def annonce(le, nature, texte, courriel="envoye"):
    return {"le": le, "nature": nature, "texte": texte, "courriel": courriel}


page("annonces_vides", N, [])
page("annonces_jan", N, [annonce("2026-12-28T11:00:00+01:00", "titre_inscrit", "Bruno Exemple est inscrit comme syndic, jusqu'au 31 mars 2028.")])
confirme = annonce("2027-03-22T10:00:00+01:00", "titre_inscrit", "Claire Exemple est inscrite comme syndic, à partir du 1er avril.")
clos = annonce("2027-04-01T00:05:00+02:00", "titre_clos", "Le mandat de Bruno Exemple a pris fin le 31 mars.")
bce = annonce("2027-04-01T00:06:00+02:00", "preuve_manquante", "La Banque-Carrefour des Entreprises nomme encore Bruno Exemple comme syndic.")
page("annonces_mars", N, [annonce("2027-03-12T21:30:00+01:00", "titre_inscrit", "Paul Exemple est réélu au conseil de copropriété.")])
page("annonces_avril", N, [bce, clos, confirme])
page("annonces_avril_ok", N, [clos, confirme])
echu = annonce("2028-04-01T00:05:00+02:00", "mandat_echu", "Le mandat du syndic a pris fin le 31 mars. Personne n'a encore été nommé.")
urg = annonce("2028-04-05T09:00:00+02:00", "depense_urgente", "Réparation de la chaudière, 1 850,00 €. Motif du syndic : panne de chauffage, il fait 12 degrés dans les appartements.")
page("annonces_echu", N, [echu])
page("annonces_urgente", N, [urg, echu])
page("annonces_absent", N, [annonce("2028-05-01T00:05:00+02:00", "titre_clos", "Bruno Exemple a démissionné. L'ACP n'a plus de syndic."), urg, echu])
page("annonces_2028", N, [annonce("2028-05-24T10:00:00+02:00", "titre_inscrit", "Claire Exemple est inscrite comme syndic, à partir du 1er juin."),
                          annonce("2028-05-01T00:05:00+02:00", "titre_clos", "Bruno Exemple a démissionné. L'ACP n'a plus de syndic.")])

# --- Passation et vente ------------------------------------------------------------------
remise = ex("GET /acps/{acp}/passations/{passation}") | {"etat": "remise", "manquants": []}
for e in remise["elements"]:
    if e["element"] == "sinistres":
        e["explication"] = "Jamais reçu du syndic précédent."
dit("passation_remise", "GET /acps/{acp}/passations/{passation}", remise)

VE = "GET /acps/{acp}/ventes/{vente}"
vente = ex(VE)
donnees = vente | {"etat": "informations_donnees", "lien_expire_le": "2027-05-01T00:00:00+02:00", "lien_ouvertures": 0}
quatre_releves = [
    {"element": "depenses_decidees_avant", "pieces": [I(25)], "explication": "Toiture, votée le 12 mars. Rien n'est encore appelé."},
    {"element": "appels_approuves_et_urgents", "pieces": [], "centimes": 0, "explication": "Aucun appel approuvé, aucuns travaux urgents."},
    {"element": "acquisitions_de_parties_communes", "pieces": [], "explication": "Aucune."},
    {"element": "dettes_de_litiges", "pieces": [], "explication": "Aucune dette certaine. Une action est en cours."}]
dit("vente_donnee", VE, donnees)
dit("vente_releves", "POST /acps/{acp}/ventes", vente | {"etat": "releves_a_donner", "releves_avant_le": "2027-06-24", "elements": quatre_releves}, "201")
dit("vente_releves_donnes", VE, vente | {"etat": "releves_donnes", "releves_avant_le": "2027-06-24", "elements": quatre_releves,
    "lien_expire_le": "2027-07-01T00:00:00+02:00", "lien_ouvertures": 2})
dossier = ex("GET /liens/{jeton}")
dit("dossier_notaire", "GET /liens/{jeton}", dossier | {"participants": [
    {k: v for k, v in p.items() if k != "personne"} for p in SITUATIONS["participants"][2]["elements"]]})

# --- Le registre des personnes, les dépannages ---------------------------------------------
page("personnes", "GET /personnes", [{"identifiant": P[q], "nature": "humain", "nom": NOM[q], "activee": q not in ("omar", "claire")}
                                     for q in ("bruno", "nadia", "paul", "omar", "claire", "lin", "eve", "marc")])
page("depannages_vides", "GET /acps/{acp}/depannages", [])
ouvert = ex("GET /acps/{acp}/depannages")["elements"][0]
page("depannage_ouvert", "GET /acps/{acp}/depannages", [ouvert | {"lectures": []}])
page("depannage_fini", "GET /acps/{acp}/depannages", [ouvert | {"fin": "2027-03-12T19:25:00+01:00"}])

# --- Des refus que les exemples ne montrent pas ------------------------------------------
refus("refus_validation_anne", "POST /acps/{acp}/charges/{charge}/validation", "titre_insuffisant",
      "Vous pouvez préparer cette facture, pas la valider.", "Demandez au syndic de la valider, ou à l'assemblée de vous donner ce pouvoir.",
      "T4 bis", "3.89 § 6", "403")
refus("refus_motif_urgence", "POST /acps/{acp}/charges", "regle_non_respectee",
      "Votre mandat est échu : une dépense urgente demande un motif.", "Écrivez pourquoi elle ne peut pas attendre. Tous les copropriétaires le liront.", "M3", "3.89 § 5")
refus("refus_non_urgent", "POST /acps/{acp}/charges/{charge}/validation", "titre_insuffisant",
      "Votre mandat est échu : cette dépense doit attendre le prochain syndic.", "Payez seulement l'urgent, et convoquez l'assemblée pour nommer un syndic.", "M2", None, "403")
refus("refus_sans_syndic", "POST /acps/{acp}/charges/{charge}/paiement", "titre_insuffisant",
      "L'ACP n'a pas de syndic : aucun paiement ne part.", "Réunissez une assemblée pour en nommer un.", "M7", "3.87 § 2", "403")
refus("refus_acte_manquant", "POST /acps/{acp}/ventes/{vente}/transfert", "regle_non_respectee",
      "L'acte de vente manque.", "Joignez l'avis du notaire, ou l'acte avec le prix masqué.", "C8", "3.94 § 5")
refus("refus_piece_titulaire", "POST /acps/{acp}/lots/{lot}/detentions", "regle_non_respectee",
      "Rien ne prouve encore que Nadia Exemple détient ce lot.", "Joignez l'acte d'achat.", "S4")
refus("refus_code", "POST /session", "second_facteur_requis",
      "Il manque le code de votre téléphone.", "Écrivez les six chiffres affichés par l'application, ou un code de secours.", statut="401")
refus("refus_mot_de_passe", "POST /activation", "champ_invalide",
      "Ce mot de passe est trop court.", "Prenez douze signes ou plus. Une phrase convient très bien.")

# --- Le PV écrit, pas encore signé ---------------------------------------------------------
pv_projet = ex("POST /acps/{acp}/assemblees/{assemblee}/proces-verbal", "201")
dit("ag_pv", AG, copie("ag_tout_vote") | {"proces_verbal": pv_projet})
dit("ag3_pv", AG, copie("ag3_votee") | {"proces_verbal": copie("pv_2028")})
liste("ags_ag3_pv", copie("ag3_pv"), propositions=[], requetes=[])

# --- Parcours 8 à 12 -----------------------------------------------------------------------
zero = [s | {"centimes": 0} for s in depart]
dit("exo_vierge", X, {k: v for k, v in copie("exo_jan").items() if k != "reprise"} | {"budgets": [], "compte_roulement_centimes": 0,
    "compte_reserve_centimes": 0, "tresorerie_centimes": 0, "roulement_centimes": 0, "reserve_centimes": 0, "soldes": zero})
dit("exo_sans_budget", X, copie("exo_jan") | {"budgets": []})
double = charge | {"identifiant": I(255), "etat": "valide", "par_moi": False, "piece": I(256), "date": "2027-02-12"}
double["parts"] = [p | {"charge": I(255), "piece": I(256)} for p in double["parts"]]
page("charges_double", C, [double, payee])
page("charges_double_annulee", C, [double | {"etat": "annulee"}, payee])
deux_fois = copie("exo_avril")
deux_fois["mouvements"].append(mv["42"] | {"identifiant": I(272), "doublon_de": I(42)})
for k in ("recettes_centimes", "compte_roulement_centimes", "tresorerie_centimes"):
    deux_fois[k] += 50400
deux_fois["soldes"][1]["centimes"] += 50400
dit("exo_deux_fois", X, deux_fois)
page("decisions_annulee", DE, [d | {"etat": "annulee"} if d["identifiant"] == I(8) else d for d in decs])
dit("requete_revoquer", "POST /acps/{acp}/requetes", ex("POST /acps/{acp}/requetes", "201"), "201")

refus("refus_code_forme", "POST /moi/second-facteur", "champ_invalide", "Ce code n'est pas complet.", "Recopiez les six chiffres affichés par l'application.")
refus("refus_accord", "PUT /acps/{acp}/accord-courriel", "champ_invalide", "Votre accord écrit manque.", "Joignez-le, signé de votre main.")
refus("refus_citation", "POST /acps/{acp}/litiges", "champ_invalide", "La citation manque.", "Joignez l'acte qui ouvre le procès.")
refus("refus_fichier", "POST /acps/{acp}/pieces", "champ_invalide", "Aucun fichier n'est joint.", "Choisissez le fichier, puis déposez-le.")
refus("refus_rapport", "POST /acps/{acp}/exercices/{exercice}/rapports", "champ_invalide", "Le rapport manque.", "Joignez-le, puis déposez.")
refus("refus_jugement", "POST /acps/{acp}/jugements", "champ_invalide", "Le jugement manque.", "Joignez le texte du jugement.")
refus("refus_personne", "POST /personnes", "champ_invalide", "Il manque le nom ou l'adresse.", "Complétez, puis inscrivez.")
