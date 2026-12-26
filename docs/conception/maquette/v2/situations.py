"""Les réponses du simulateur que le contrat ne donne pas telles quelles.

Tout part d'un exemple du contrat, avec quelques champs changés. `construire.py` refuse une situation qui sort du
schéma de sa route : aucun champ inventé. Les droits viennent de la matrice des rôles. Données fictives.
"""
import copy
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
CONTRAT = json.loads((RACINE / "openapi/koprogo.openapi.json").read_text(encoding="utf-8"))
MATRICE = (RACINE / "docs/conception/matrice-des-roles.md").read_text(encoding="utf-8")
COLONNES = ("copro", "conseil", "commissaire", "syndic", "comptable", "delegue", "admin", "depannage")
OPS = {o["operationId"]: (v.upper(), c.removeprefix("/api/v1"), o)
       for c, vs in CONTRAT["paths"].items() for v, o in vs.items() if v in ("get", "post", "put", "patch", "delete")}
PAR_ROUTE = {f"{v} {c}": i for i, (v, c, _) in OPS.items()}


def u(fin):
    return "0193f0a1-7c00-7000-8000-" + fin.rjust(12, "0")


def ex(op, statut="200", nom=None):
    """L'exemple du contrat, copié."""
    contenu = next(iter(OPS[op][2]["responses"][statut]["content"].values()))
    valeur = contenu["example"] if nom is None else contenu["examples"][nom]["value"]
    return copy.deepcopy(valeur)


def avec(base, sans=(), **plus):
    rendu = {k: v for k, v in copy.deepcopy(base).items() if k not in sans}
    return {**rendu, **plus}


# --- Les droits, lus dans la matrice ---
# « partiel » en lecture ouvre l'écran. En écriture, il dépend de la situation : la liste ci-dessous dit lesquels sont ouverts ici.
PARTIELS = {"syndic": ("post_acps_acp_titres_titre_cloture", "post_acps_acp_delegations")}
# Rien à lire sans passation ouverte, ni sans vente de son lot : l'exemple du contrat ne les donne pas à Nadia.
SANS_OBJET = {"get_acps_acp_passations_passation", "post_acps_acp_passations_passation_remise"}
POUVOIRS = {
    "encoder": ("post_acps_acp_charges", "post_acps_acp_encaissements", "post_acps_acp_encaissements_encaissement_annulation"),
    "lire_comptes": ("get_acps_acp_actes_de_base", "get_acps_acp_lots", "get_acps_acp_regles", "get_acps_acp_contrats", "get_acps_acp_charges",
                     "get_acps_acp_appels", "get_acps_acp_exercices_exercice", "get_acps_acp_preuve", "get_acps_acp_pieces", "get_acps_acp_pieces_piece"),
    "lire_assemblees": ("get_acps_acp_assemblees", "get_acps_acp_assemblees_assemblee", "get_acps_acp_decisions"),
}


def droits(role, *pouvoirs):
    rendu = []
    for ligne in MATRICE.splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        m = len(cases) == 10 and re.fullmatch(r"`([A-Z]+ /\S*)`", cases[1])
        if not m:
            continue
        op, mot = PAR_ROUTE[m[1]], cases[2 + COLONNES.index(role)]
        ouvert = mot in ("oui", "soi") or (mot == "partiel" and (op.startswith("get_") or op == "post_acps_acp_pieces" or op in PARTIELS.get(role, ())))
        ouvert = ouvert or (mot == "confié" and (any(op in POUVOIRS[p] for p in pouvoirs) or (op == "post_acps_acp_pieces" and "encoder" in pouvoirs)))
        if ouvert and op not in SANS_OBJET and not (role == "copro" and op == "get_acps_acp_ventes_vente"):
            rendu.append(op)
    return rendu


# --- Les personnes et leurs titres ---
ACP, PARC, CHENES = u("1"), u("101"), u("102")
NADIA, BRUNO, CLAIRE, OMAR, PAUL, LIN = u("2"), u("31"), u("34"), u("33"), u("32"), u("35")
SOFIA, ROSA, KARIM, ANNE, IDA, AMIR = u("a1"), u("a2"), u("a3"), u("a4"), u("46"), u("a5")
PV = u("25")


NOMS_ACP = {ACP: "Les Tilleuls", PARC: "Le Parc", CHENES: "Les Chênes"}


def cite(personne, prenom):
    return {"personne": personne, "nom": prenom + " Exemple"}


def titre(bout, personne, nom, nature, debut, etat="en_cours", acp=ACP, **plus):
    return {"identifiant": u(bout), "acp": acp, "nom_acp": NOMS_ACP[acp], **({"personne": personne} if etat != "a_confirmer" else {}), "nom": nom, "nature": nature,
            "etat": etat, "debut": debut, "preuves_manquantes": [], **plus}


T_NADIA = ex("get_moi")["titres"][0]
T_BRUNO, T_CLAIRE_PREPARE = ex("get_acps_acp_titres", nom="liste")["elements"]
T_BRUNO_COPRO = titre("b01", BRUNO, "Bruno Exemple", "coproprietaire", "2015-06-01")
T_PAUL_COPRO = titre("b02", PAUL, "Paul Exemple", "coproprietaire", "2015-06-01")
T_PAUL = titre("b03", PAUL, "Paul Exemple", "membre_conseil", "2026-03-15", piece=u("82"))
T_LIN = titre("b04", LIN, "Lin Exemple", "commissaire_aux_comptes", "2026-03-15", fin="2027-03-31", piece=u("82"))
T_KARIM = titre("b05", KARIM, "Karim Exemple", "comptable_externe", "2026-01-01", fin="2027-12-31", remuneration="forfait",
                piece=u("82"), pouvoirs=["encoder"])
T_ANNE = titre("45", ANNE, "Anne Exemple", "delegue", "2027-01-01", fin="2027-12-31", pouvoirs=["encoder", "lire_comptes"], piece=u("d1"))
T_CLAIRE = titre("39", CLAIRE, "Claire Exemple", "syndic", "2027-04-01", fin="2030-03-31", remuneration="forfait", decision=u("64"), piece=PV,
                 preuves_manquantes=["assurance", "bce", "agreation"])
FICHE_ANNE = {"nature": "humain", "nom": "Anne Exemple", "adresse": "Rue Haute 4, 1000 Bruxelles", "courriel": "anne@exemple.invalid"}
# Une société syndic, et la personne qui agit pour elle (T8).
SOCIETE = "Gestion Exemple"
PAR_CLAIRE = {"personne": CLAIRE, "nom": "Claire Exemple"}
T_SOCIETE = titre("b30", AMIR, SOCIETE, "syndic", "2027-04-01", fin="2030-03-31", remuneration="forfait", decision=u("64"), piece=PV, representant=PAR_CLAIRE, preuves_manquantes=["assurance", "bce", "agreation"])
T_SOCIETE_PREPARE = avec(T_CLAIRE_PREPARE, nom=SOCIETE, representant={"nom": "Claire Exemple"}, a_inscrire=[
    {"nature": "societe", "nom": SOCIETE, "adresse": "Rue du Marché 5, 1000 Bruxelles", "courriel": "gestion@exemple.invalid", "numero_entreprise": "0999.999.922"}, *T_CLAIRE_PREPARE["a_inscrire"]])
BRUNO_CLOS = avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation")
T_ANNE_PREPARE = avec(T_ANNE, sans=("personne",), etat="a_confirmer", source="delegation", prepare_le="2027-03-10T09:00:00+01:00")


def moi(personne, nom, *titres, admin=False):
    """Ce que lit la personne connectée. Qui agit pour l'ACP a un second facteur ; son accord au courriel est sur son titre de copropriétaire."""
    agit = admin or any(t["nature"] != "coproprietaire" for t in titres)
    accord = {"accepte": True, "piece": u("74"), "depuis_le": "2027-01-12T18:00:00+01:00", "par": {"personne": personne, "nom": nom}}
    siens = [{**t, "accord_courriel": accord} if t["nature"] == "coproprietaire" and t["etat"] == "en_cours" and personne != OMAR else t for t in titres]
    return {"personne": personne, "nom": nom, "administrateur": admin, "second_facteur": agit, "titres": siens}


def accord_de_nadia(accord):
    m = ex("get_moi")
    m["titres"] = [{**{k: v for k, v in t.items() if k != "accord_courriel"}, **({"accord_courriel": accord} if accord else {})} for t in m["titres"]]
    return m


def page(*elements):
    return {"elements": list(elements)}


# --- L'ACP, lue par chacun ---
LUE = ex("get_acps_acp", nom="nadia")
SANS_DROITS = avec(LUE, sans=("droits",))


def acp(role, *pouvoirs, base=LUE, sans=(), **plus):
    return avec(base, sans=sans, **{"droits": droits(role, *pouvoirs), **plus})


BCE_BRUNO = LUE["bce"]
ECART = {**BCE_BRUNO, "conforme_au_titre": False}
A_JOUR = {"syndic_declare": {"personne": CLAIRE, "nom": "Claire Exemple"}, "declare_le": "2027-04-02", "conforme_au_titre": True}
CHEZ_CLAIRE = {"syndic": T_CLAIRE["identifiant"], "nom_syndic": "Claire Exemple", "mandat_fin": "2030-03-31", "lu_au": "2027-04-05"}
SANS_SYNDIC = {"sans": ("syndic", "nom_syndic", "mandat_fin"), "etat_mandat": "absent", "lu_au": "2027-04-05"}
MAL_ECRIT = {"situation": "Rue des Tilleuls 1, 1000 Bruxelles", "nom_usuel": "Les Tileuls", "numero_entreprise": "0123.456.749",
             "transcription_le": "2015-06-01", "reception_provisoire_le": "2015-05-01", "piece": u("72"),
             "remplacee_le": "2026-12-28T10:00:00+01:00", "motif": "Le nom usuel était mal écrit."}
NEUVE = avec(SANS_DROITS, sans=("syndic", "nom_syndic", "mandat_fin", "bce", "exercice"), etat_mandat="absent", total_quotites=1, lots_comptes=0,
             lots_total=0, confirmations_en_attente=0)


# --- Les personnes, vues par l'administratrice ---
def fiche(personne, nom, activee=False, a_confirmer=False, version=1, nature="humain", **plus):
    return {"identifiant": personne, "nature": nature, "nom": nom, "activee": activee, "courriel_a_confirmer": a_confirmer, "version": version, **({"courriel_efface_le": "2027-07-13"} if a_confirmer else {}), **plus}


CLAIRE_NEUVE, OMAR_NEUF = ex("get_personnes", nom="liste")["elements"]

# --- Les annonces ---
ANNONCES = {a["nature"]: avec(a, sans=("a_poster",)) for n in ("coproprietaire", "conseil", "remboursement") for a in ex("get_acps_acp_annonces", nom=n)["elements"]}


OMAR_C1 = {**cite(OMAR, "Omar"), "lots": ["C1"]}
# Une annonce importante reste en tête tant que sa date utile n'est pas passée, ou jusqu'au fait qui la retire (S4).
JUSQU_AU_FAIT = ("titre_a_confirmer", "mandat_echu", "preuve_manquante", "depannage")


def annonce(nature, le, texte, courriel="envoye", jusqu_au=None, finie=False):
    tete = not finie and (nature in JUSQU_AU_FAIT or jusqu_au is not None)
    return {"le": le, "nature": nature, "texte": texte, "courriel": courriel, "en_tete": tete, **({"en_tete_jusqu_au": jusqu_au} if tete and jusqu_au else {})}


CONVOQUES = annonce("convocation", "2027-02-20T09:00:00+01:00", "L'assemblée se tient le 12 mars 2027 à 19 h, salle communale.", jusqu_au="2027-03-12")
CALMES = (annonce("titre_inscrit", "2026-03-20T10:00:00+01:00", "Paul Exemple est membre du conseil depuis le 15 mars 2026."),)
TRAVAIL = "2027-03-12T19:05:00+01:00"
DEPANNAGE = ex("get_acps_acp_depannages")["elements"][0]

# --- Les lots, l'acte de base et les ventes ---
EVE, MARC, ZOE = u("47"), u("48"), u("a6")
VENTE, DU_20_MAI = u("29"), u("c6")


def tit(personne, nom, droit="propriete", num=1, den=1):
    return {"personne": personne, "nom": nom + " Exemple", "droit": droit, "numerateur": num, "denominateur": den}


def lot(bout, numero, quotites, *titulaires, nature="appartement", **plus):
    return {"identifiant": u(bout), "numero": numero, "nature": nature, "quotites": quotites, "titulaires": list(titulaires), "participation_suspendue": False, **plus}


T_NADIA_A2, T_IDA_A2 = tit(NADIA, "Nadia"), tit(IDA, "Ida")
LOTS = {x["numero"]: x for x in (
    lot("6", "A2", 160, T_NADIA_A2), lot("701", "A1", 160, tit(BRUNO, "Bruno")), lot("702", "B1", 160, tit(PAUL, "Paul")), lot("703", "B2", 160, tit(LIN, "Lin")),
    lot("704", "C1", 150, tit(OMAR, "Omar")), lot("53", "C2", 150, tit(EVE, "Ève", "indivision", 1, 2), tit(MARC, "Marc", "indivision", 1, 2), mandataire=cite(EVE, "Ève")),
    lot("705", "G1", 30, tit(BRUNO, "Bruno"), nature="garage"), lot("706", "G2", 30, tit(LIN, "Lin"), nature="garage"))}


def lots(*nouveaux, siens=None, **change):
    """Les lots de l'ACP, avec ce qui change. « siens » : une copropriétaire ne voit que ses titulaires."""
    rendu = [{k: v for k, v in avec(x, **change.get(n, {})).items() if v is not None} for n, x in LOTS.items()] + list(nouveaux)
    return page(*(x if siens is None or x["numero"] in siens else avec(x, sans=("titulaires", "mandataire")) for x in rendu))


# C2 après la vente de la part d'Ève à Lin : le mandataire était titulaire et ne l'est plus, sa désignation est finie (B3).
# L'ordre : le jour depuis lequel chacun est titulaire sans interruption. Marc garde son rang, Lin arrive après lui (C5).
C2_APRES = [tit(MARC, "Marc", "indivision", 1, 2), tit(LIN, "Lin", "indivision", 1, 2)]
C2_FINI = {"titulaires": C2_APRES, "participation_suspendue": True, "mandataire": None}

CONSTAT_ADMIN = ex("get_acps_acp_lots", nom="administratrice")["elements"][0]["vente"]
CONSTAT_SYNDIC = avec(CONSTAT_ADMIN, sans=("a_inscrire",))
OUVERTE = {"identifiant": VENTE, "etat": "informations_a_donner"}
CORRIGE = {"identifiant": u("ea"), "etat": "acte_constate", "constat": u("eb"), "effet": "2027-01-01", "acquereurs": [T_NADIA_A2], "piece": u("56"), "procuration_a_verifier": False, "correction": True}
G3 = lot("707", "G3", 30, nature="garage", a_constater=True)
VENTE_G3 = {"identifiant": u("ee"), "etat": "acte_constate", "constat": u("ed"), "effet": "2027-01-01", "acquereurs": [T_NADIA_A2], "piece": u("56"), "procuration_a_verifier": False, "correction": True}

ACTE = ex("get_acps_acp_actes_de_base", nom="liste")["elements"][0]


def acte(etat="brouillon", bout="5", base=ACTE, retire=(), ajoute=(), **plus):
    """Un acte, ses lots changés. La somme et l'écart suivent, comme le serveur les rendrait."""
    neufs = {x["numero"]: x for x in ajoute}
    gardes = [neufs.pop(x["numero"], x) for x in base["lots"] if x["numero"] not in retire] + list(neufs.values())
    somme = sum(x["quotites"] for x in gardes)
    return avec(base, sans=("valide_le", "valide_par") if etat == "brouillon" else (), identifiant=u(bout), etat=etat, lots=gardes, somme=somme, ecart=somme - base["total"], **plus)


def app(numero, quotites, *issu_de, nature="appartement"):
    return {"numero": numero, "nature": nature, "quotites": quotites, **({"issu_de": list(issu_de)} if issu_de else {})}


DECISION = {"nature": "decision", "decision": {"assemblee_le": "2027-03-12", "rang": 6}, "piece": PV}
AVANT = {"nature": "decision_anterieure", "decision": {"assemblee_le": "2026-03-15", "rang": 4}, "piece": u("82")}
MAL_COPIE = {"nature": "erreur_de_saisie", "motif": "Les quotités de A2 et de C2 étaient mal recopiées."}
FAUX = acte("valide", ajoute=(app("A2", 106), app("C2", 204)), effet="2027-01-01")
DIVISE = acte(bout="720", retire=("A2",), ajoute=(app("A2a", 80, "A2"), app("A2b", 80, "A2")), effet="2027-04-01", remplace=ACTE["identifiant"], fondement=DECISION, piece=u("731"))
REUNI = acte(bout="721", retire=("G2",), ajoute=(app("B2", 190, "G2"),), effet="2027-04-01", remplace=ACTE["identifiant"], fondement=AVANT, piece=u("732"))
RECOPIE = acte(bout="722", base=FAUX, ajoute=(app("A2", 160), app("C2", 150)), remplace=FAUX["identifiant"], fondement=MAL_COPIE)
RENUMEROTE = acte(bout="723", retire=("G2",), ajoute=(app("P2", 30, "G2", nature="garage"),), effet="2027-01-01", remplace=ACTE["identifiant"], fondement={"nature": "erreur_de_saisie", "motif": "Le garage G2 s'appelle P2 dans l'acte."})
AVEC_G3 = acte(bout="724", ajoute=(app("C1", 120), app("G3", 30, nature="garage")), effet="2027-01-01", remplace=ACTE["identifiant"], fondement={"nature": "erreur_de_saisie", "motif": "Le garage G3 manquait, et ses quotités étaient comptées avec C1."})

# --- Une vente, du premier jour à la confirmation ---
INFOS, CONSTATEE, REMPLACEE, SANS_SUITE = (ex("get_acps_acp_ventes_vente", nom=n) for n in ("informations", "acte_constate", "constat_remplace", "sans_suite"))
RELEVES = [{"element": "depenses_decidees_avant", "centimes": 80000, "pieces": [PV]}, {"element": "appels_approuves_et_urgents", "centimes": 50400, "pieces": []},
           {"element": "acquisitions_de_parties_communes", "pieces": [], "explication": "Aucun achat décidé par l'assemblée."},
           {"element": "dettes_de_litiges", "pieces": [], "explication": "Aucune dette. Une action est encore en cours."}]
RELEVES_DUS = avec(INFOS, etat="releves_a_donner", releves_avant_le="2027-06-14", elements=INFOS["elements"] + RELEVES)
AVEC_LIEN = avec(INFOS, etat="informations_donnees", lien_expire_le="2027-05-01T00:00:00+02:00", lien_ouvertures=2)
INCOMPLETE = avec(INFOS, elements=[avec(e, sans=("explication",)) if e["element"] == "procedures_en_cours" else e for e in INFOS["elements"]])
A_CORRIGER = ex("post_acps_acp_ventes", "201", "correction")
CORRECTION = ex("post_acps_acp_ventes_vente_transfert", "201", "correction")
CORRIGEE = avec(A_CORRIGER, etat="acte_constate", correction=CORRECTION)
CORRECTION_AVANT = {"constat": u("ec"), "constate_le": "2027-04-18T09:00:00+02:00", "remplace_le": "2027-04-20T09:00:00+02:00", "titulaires": [tit(NADIA, "Nadia", "usufruit")], "piece": u("56"),
                    "motif": "Le lot A2 a été inscrit au nom d'une autre personne."}
CORRECTION_G3 = ex("post_acps_acp_ventes_vente_transfert", "201", "correction_lot_sans_titulaire")
G3_A_CONSTATER = avec(A_CORRIGER, identifiant=u("ee"), lot=u("707"), numero="G3")
RECTIFICATIF = {"identifiant": u("b29"), "lot": u("6"), "numero": "A2", "motif": "autre_transfert", "etat": "informations_a_donner", "informations_avant_le": "2027-09-16", "en_retard": False, "elements": INFOS["elements"]}
T_LIN_A2 = {"nom": "Lin Exemple", "personne": LIN, "droit": "propriete", "numerateur": 1, "denominateur": 1}


def echeance(quoi, pourquoi, avant_le, article, retard=True):
    return {"acp": ACP, "nom_acp": "Les Tilleuls", "quoi": quoi, "pourquoi": pourquoi, "article": article, "avant_le": avant_le, "en_retard": retard, "objet": VENTE}


ASSEMBLEE = ex("get_acps_acp_assemblees")["elements"][0]
CELLE_DU_20_MAI = avec(ASSEMBLEE, sans=("pv_transmis_le",), identifiant=DU_20_MAI, nature="extraordinaire", etat="close", le="2027-05-20T19:00:00+02:00", tenue_par=cite(CLAIRE, "Claire"), par_moi=True, nombre_de_points=1)
DOSSIER = ex("get_liens_jeton")
RECTIFIE = {"acte_le": "2027-09-01", "constat": u("ef"), "jouissance_le": "2027-09-01", "appels_passes_centimes": 0, "etat": "acte_constate", "roulement_rembourse_centimes": 48000, "roulement_appele_centimes": 48000,
            "charges_sortant_centimes": 0, "charges_entrant_centimes": 0, "reserve_inchangee": True,
            "calcul": "Roulement : 3 000,00 € × 160 / 1 000 = 480,00 €, rendus à Ida et appelés à Lin. Aucune charge n'est à partager."}

# --- L'assemblée, étape par étape ---
AS, UNE, DEC, LIT, CH = "get_acps_acp_assemblees", "get_acps_acp_assemblees_assemblee", "get_acps_acp_decisions", "get_acps_acp_litiges", "get_acps_acp_charges"
SEANCE = [PAR_ROUTE[f"POST /acps/{{acp}}/{r}"] for r in ("assemblees", *("assemblees/{assemblee}/" + s for s in (
    "points", "convocation", "ouverture", "presences", "points/{point}/vote", "proces-verbal", "proces-verbal/signature")))]
CLOSE = ex(UNE, nom="close")
QUORUM, PRESENCES, PV_VALIDE, CONVOCATION = CLOSE["quorum"], CLOSE["presences"], CLOSE["proces_verbal"], CLOSE["convocation"]
DESTINATAIRES = ex(SEANCE[2], "201", "avec_syndic")["destinataires"]
SEANCE_OUVERTE, QUORUM_850 = ex(SEANCE[3], "201"), ex(SEANCE[4], "201", "arrivee")["quorum"]
VOTE_TOIT = ex(SEANCE[5], "201")
POINTS = [avec(p, sans=("resultat", "vote", "votants", "anciens_resultats")) for p in CLOSE["points"]]
COMPTES, ORDINAIRE, EXTRA, COMMISSAIRE, EVALUATION, TOITURE, NOMMER = POINTS
PROPOSITION, REQUETE = ex(PAR_ROUTE["POST /acps/{acp}/propositions"], "201", "prochaine_assemblee"), ex(PAR_ROUTE["POST /acps/{acp}/requetes"], "201")
TARDIVE = ex(PAR_ROUTE["POST /acps/{acp}/propositions"], "201", "assemblee_suivante")
SOIR = "2027-03-12T%s:00+01:00"


def resume(s):
    """Une assemblée dans la liste : ni ses points, ni ses votes."""
    transmis = s.get("proces_verbal", {}).get("transmis_le")
    return {**{k: s[k] for k in ("identifiant", "nature", "etat", "le", "lieu", "tenue_par", "par_moi")}, "nombre_de_points": len(s["points"]), **({"pv_transmis_le": transmis} if transmis else {})}


def liste_as(*elements, propositions=(), requetes=()):
    return {**page(*(resume(s) for s in elements)), "propositions": list(propositions), "requetes": list(requetes)}


def seance(etat, points, bout="10", **plus):
    """Une assemblée à une étape. Rien de ce qui vient après n'y figure. Qui la tient voit qui convoquer et qui peut voter."""
    s = avec(CLOSE, sans=[k for k in ("quorum", "presences", "observations_occupants", "proces_verbal", "president", "secretaire", "convocation", "lieu_distant") if k not in plus],
             **{"identifiant": u(bout), "etat": etat, "points": copy.deepcopy(list(points)), "tenue_par": cite(BRUNO, "Bruno"), "urgence": False, **plus})
    transmis = "transmis_le" in s.get("proces_verbal", {})
    s = {"par_moi": "destinataires" in s.get("convocation", {"destinataires": ()}), **{k: v for k, v in s.items() if k != "par_moi" or "par_moi" in plus}, "bulletins_fermes": transmis}
    if s["par_moi"] and etat in ("ouverte", "close") and not transmis:
        s["points"] = [{**p, "votants": votants(p, s["presences"])} if "majorite" in p else p for p in s["points"]]
    return s


VOIX = {BRUNO: ("Bruno", {"A1": 160, "G1": 30}), NADIA: ("Nadia", {"A2": 160}), PAUL: ("Paul", {"B1": 160}), OMAR: ("Omar", {"C1": 150}), LIN: ("Lin", {"B2": 160, "G2": 30}),
        u("b31"): ("Zoé", {"P1": 800}), u("b32"): ("Yves", {"P2": 120})}


def votants(point, presences):
    """Qui peut voter sur ce point, avec ses voix, d'après les présences."""
    rendu, partis = [], {p["personne"] for p in presences if p["mouvement"] in ("depart", "absent")}
    for p in {p["personne"]: p for p in presences if p["mouvement"] in ("present", "represente", "arrivee")}.values():
        prenom, siens = VOIX[p["personne"]]
        siens = {n: v for n, v in siens.items() if point.get("cle") is None or n[0] != "G"}
        absent, mission = p["personne"] in partis, point["nature"] == "contrat_lie_au_syndic" and p["personne"] == BRUNO
        rendu.append({**cite(p["personne"], prenom), "lots": list(siens), "voix": sum(siens.values()), **({"mandataire": p["mandataire"]} if "mandataire" in p else {}), "peut_voter": not (absent or mission),
                      **({"raison": "absent_a_ce_moment"} if absent else {"raison": "propre_mission"} if mission else {})})
    return rendu


def bulletins(**choix):
    qui = {"bruno": (BRUNO, "Bruno"), "nadia": (NADIA, "Nadia"), "paul": (PAUL, "Paul"), "omar": (OMAR, "Omar"), "lin": (LIN, "Lin")}
    return [{**cite(*qui[q]), "choix": c} for q, c in choix.items()]


def vote(majorite, pour, contre, requis, explication, resultat="adopte", abstentions=0, **plus):
    return {"majorite": majorite, "pour": pour, "contre": contre, "abstentions": abstentions, "base_calcul": pour + contre, "requis": requis, "plafonnes": [], "exclus": [],
            "resultat": resultat, "explication": explication, **plus}


def vote_note(point, v):
    return {**point, "resultat": v["resultat"], "vote": v}


TOUS = {q: "pour" for q in ("bruno", "nadia", "paul", "omar")}
V_660 = vote("absolue", 660, 0, 331, "Il faut plus de la moitié des 660 voix émises, soit 331. Il y en a 660 pour.", bulletins=bulletins(**TOUS))
V_TOIT_FAUX = vote("deux_tiers", 350, 310, 440, "Deux tiers des 660 voix émises font 440. Il y en a 350 pour.", "rejete", bulletins=bulletins(bruno="pour", nadia="contre", paul="pour", omar="contre"))
V_LIN = vote("absolue", 850, 0, 426, "Il faut plus de la moitié des 850 voix émises, soit 426. Il y en a 850 pour.", bulletins=bulletins(**TOUS, lin="pour"))
QUOTITES = {"identifiant": u("76"), "rang": 1, "intitule": "Changer les quotités de C2 et de G1", "nature": "quotites", "majorite": "unanimite_de_tous", "article": "3.88 § 3"}
ASCENSEUR = {"identifiant": u("77a"), "rang": 1, "intitule": "Réparer l'ascenseur", "nature": "travaux_parties_communes", "majorite": "deux_tiers", "article": "3.88 § 1er, 1° b"}
VELOS = {**ASCENSEUR, "identifiant": u("12a"), "rang": 6, "intitule": PROPOSITION["intitule"], "proposition": PROPOSITION["identifiant"]}
MISSION = {"identifiant": u("77b"), "rang": 2, "intitule": "Confier le nettoyage à une société liée au syndic", "nature": "contrat_lie_au_syndic", "majorite": "absolue", "article": "3.89 § 9", "personne_concernee": {"personne": BRUNO, "nom": "Bruno Exemple"}}
REVOQUER = {"identifiant": u("77c"), "rang": 1, "intitule": "Révoquer le syndic", "nature": "revocation_syndic", "majorite": "absolue", "article": "3.87 § 8", "personne_concernee": {"personne": BRUNO, "nom": "Bruno Exemple"}}
SEUL_POINT = {**NOMMER, "rang": 1}
AVEC_NOMS = {**CONVOCATION, "destinataires": DESTINATAIRES}
BUREAU = {"president": CLOSE["president"], "secretaire": CLOSE["secretaire"]}
EN_SEANCE = {"convocation": AVEC_NOMS, "quorum": SEANCE_OUVERTE, "presences": PRESENCES[:4], **BUREAU}
NOTES = [vote_note(COMPTES, V_660), vote_note(ORDINAIRE, V_660), vote_note(EXTRA, V_660), vote_note(COMMISSAIRE, V_660), EVALUATION]
AVEC_LIN = {**EN_SEANCE, "presences": PRESENCES}
SANS_OMAR = {**EN_SEANCE, "presences": PRESENCES + [{"personne": OMAR, "nom": "Omar Exemple", "mouvement": "depart", "a": SOIR % "20:40"}]}
PERDU = {"tetes_presentes": 3, "tetes_total": 6, "quotites_presentes": 510, "quotites_total": 1000, "atteint": False, "par": "aucun", "seconde_seance_apres": "2027-03-27",
         "explication": "Omar n'était pas représenté à l'ouverture. Trois copropriétaires sur six étaient là, avec 510 quotités sur 1 000. Il en faut plus de la moitié en nombre."}
CORRIGE_PAR_BRUNO = {"le": SOIR % "20:50", "par": cite(BRUNO, "Bruno")}
SANS_PROCURATION = {**cite(OMAR, "Omar"), "mouvement": "absent", "a": SOIR % "19:00", "motif": "La procuration n'était pas signée.",
                    "corrections": [{"mouvement": "represente", "a": SOIR % "19:00", "motif": "La procuration n'était pas signée.", **CORRIGE_PAR_BRUNO}]}
TOMBEE = {**EN_SEANCE, "quorum": PERDU, "presences": [*PRESENCES[:3], SANS_PROCURATION]}
LIN_AVANT = {**EN_SEANCE, "presences": [*PRESENCES[:4], {**PRESENCES[4], "a": SOIR % "20:05", "motif": "L'heure était mal notée.",
                                                        "corrections": [{"mouvement": "arrivee", "a": SOIR % "20:20", "motif": "L'heure était mal notée.", **CORRIGE_PAR_BRUNO}]}]}
MANQUE = {"tetes_presentes": 3, "tetes_total": 6, "quotites_presentes": 540, "quotites_total": 1000, "atteint": False, "par": "aucun", "seconde_seance_apres": "2027-03-27",
          "explication": "Trois copropriétaires sur six sont là, avec 540 quotités sur 1 000. Il faut plus de la moitié des copropriétaires et la moitié des quotités, ou plus des trois quarts des quotités."}
TROIS_LA = [avec(PRESENCES[0]), avec(PRESENCES[1]), {**PRESENCES[1], "personne": LIN, "nom": "Lin Exemple"}]
SECONDE = {"tetes_presentes": 3, "tetes_total": 6, "quotites_presentes": 540, "quotites_total": 1000, "atteint": True, "par": "seconde_seance", "explication": "C'est une seconde séance : elle décide avec les personnes présentes, 540 quotités sur 1 000."}
SIX_POINTS = [avec(p) for p in CLOSE["points"]]
BROUILLON = {"identifiant": PV_VALIDE["identifiant"], "etat": "brouillon", "document": u("24"), "transmettre_avant_le": "2027-04-11", "a_poster": []}
FINIE = {**AVEC_LIN, "observations_occupants": CLOSE["observations_occupants"]}
VOTES_FINIS = [*NOTES, vote_note(TOITURE, VOTE_TOIT), vote_note(NOMMER, V_LIN)]
MANQUEE = vote("unanimite_de_tous", 850, 0, 1000, "Il faut l'accord de tous, soit 1 000 voix. Il y en a 850 pour, et personne n'est contre.", "seconde_seance", seconde_seance_apres="2027-04-11")
MANQUEE["base_calcul"] = 1000
REFUSEE = vote("unanimite_de_tous", 690, 160, 1000, "Il faut l'accord de tous, soit 1 000 voix. Il y en a 690 pour et 160 contre. Quelqu'un a voté contre : pas de seconde séance.", "rejete")
REFUSEE["base_calcul"] = 1000
# Au Parc, une personne tient 800 quotités sur 1 000.
ZED, YVE = u("b31"), u("b32")
AU_PARC = [{"personne": ZED, "canal": "courriel", "nom": "Zoé Exemple"}, {"personne": YVE, "canal": "courriel", "nom": "Yves Exemple"}]
QUORUM_PARC = {"tetes_presentes": 2, "tetes_total": 3, "quotites_presentes": 920, "quotites_total": 1000, "atteint": True, "par": "double_moitie", "explication": "Deux copropriétaires sur trois sont là, avec 920 quotités sur 1 000."}
FACADE = {"identifiant": u("b33"), "rang": 1, "intitule": "Repeindre la façade", "nature": "autre", "majorite": "absolue", "article": "3.87 § 8"}
V_PARC = vote("absolue", 120, 120, 121, "Les 800 voix de Zoé sont ramenées à 120, autant que toutes les autres. Il faut plus de la moitié des 240 voix, soit 121. Il y en a 120 pour.", "rejete",
              plafonnes=[{**cite(ZED, "Zoé"), "voix_propres": 800, "voix_retenues": 120}], bulletins=[{**cite(ZED, "Zoé"), "choix": "pour"}, {**cite(YVE, "Yves"), "choix": "contre"}])
PARC_OUVERTE = {"convocation": {**CONVOCATION, "destinataires": AU_PARC}, "quorum": QUORUM_PARC, "presences": [{"personne": q["personne"], "nom": q["nom"], "mouvement": "present", "a": "2027-05-05T19:00:00+02:00"} for q in AU_PARC],
                "president": {"personne": YVE, "nom": "Yves Exemple"}, "secretaire": cite(CLAIRE, "Claire"), "le": "2027-05-05T19:00:00+02:00", "tenue_par": cite(CLAIRE, "Claire")}
V_ASCENSEUR = vote("deux_tiers", 480, 150, 420, "Seuls les lots qui paient l'ascenseur votent : les garages n'en sont pas. Deux tiers de 630 voix font 420. Il y en a 480 pour.", bulletins=bulletins(**{**TOUS, "omar": "contre"}))
V_MISSION = vote("absolue", 320, 150, 236, "Bruno ne vote pas sur ce contrat. Il faut plus de la moitié des 470 voix émises, soit 236. Il y en a 320 pour.", exclus=[cite(BRUNO, "Bruno")], bulletins=bulletins(nadia="pour", paul="pour", omar="contre"))
# Nadia convoque après la requête, Paul au nom du conseil.
LE_5_MARS, LE_20_AVRIL = "2027-03-05T19:00:00+01:00", "2027-04-26T19:00:00+02:00"
CHEZ_NADIA = {"le": LE_5_MARS, "nature": "extraordinaire", "requete": REQUETE["identifiant"], "bout": "10a", "tenue_par": cite(NADIA, "Nadia")}
CHEZ_PAUL = {"le": LE_20_AVRIL, "nature": "extraordinaire", "bout": "10b", "tenue_par": cite(PAUL, "Paul")}
LA_LE_SOIR = lambda le: [{**p, "a": le} for p in PRESENCES[:4]]
NADIA_SEANCE = {**CHEZ_NADIA, "convocation": {**AVEC_NOMS, "envoyee_le": "2027-02-16T09:00:00+01:00"}, "quorum": SEANCE_OUVERTE, "presences": LA_LE_SOIR(LE_5_MARS), "president": {"personne": PAUL, "nom": "Paul Exemple"}, "secretaire": {"personne": LIN, "nom": "Lin Exemple"}}
PAUL_SEANCE = {**CHEZ_PAUL, "convocation": {**AVEC_NOMS, "envoyee_le": "2027-04-08T09:00:00+02:00"}, "quorum": SEANCE_OUVERTE, "presences": LA_LE_SOIR(LE_20_AVRIL), "president": CLOSE["president"], "secretaire": {"personne": LIN, "nom": "Lin Exemple"}}
AVEC_ADRESSE = {**PAUL_SEANCE["convocation"], "destinataires": ex(SEANCE[2], "201", "sans_syndic")["destinataires"]}
MANDAT_PAUL = {**SEUL_POINT, "mandat": {"debut": "2027-05-01", "fin": "2030-04-30", "remuneration": "forfait"}}
SANS_NOMS = lambda k: avec(k, convocation=avec(k["convocation"], sans=("destinataires",)))
V_REVOQUE = vote("absolue", 470, 190, 331, "Il faut plus de la moitié des 660 voix émises, soit 331. Il y en a 470 pour.", bulletins=bulletins(bruno="contre", nadia="pour", paul="pour", omar="pour"))
DECIDEE = ex(DEC)["elements"][0]
LITIGE = ex(LIT)["elements"][0]
REPARATION = avec(ex(CH, nom=None) if "example" in next(iter(OPS[CH][2]["responses"]["200"]["content"].values())) else {"elements": [ex(PAR_ROUTE["POST /acps/{acp}/charges"], "201")]})["elements"][0]
REPARATION = avec(REPARATION, sans=("periode_debut", "periode_fin", "contrat", "fondement", "iban", "cle"), identifiant=u("18b"), etat="payee", libelle="Réparer la chaudière", centimes=85000, date="2028-04-01", exercice=2028, parts=[],
                  fournisseur={"nom": "Chauffage Exemple"}, motif_urgence="L'immeuble n'a plus de chauffage.")

L, A, V = "get_acps_acp_lots", "get_acps_acp_actes_de_base", "get_acps_acp_ventes_vente"

TOUCHE = lambda *points: [{"point": p["identifiant"], "rang": p["rang"], "intitule": p["intitule"]} for p in points]
SANS_LUI = {"quorum": PERDU, "votes_annules": TOUCHE(COMPTES, ORDINAIRE, EXTRA, COMMISSAIRE, TOITURE), "votes_revenus": [], "votes_recalcules": [], "avant": {"present": True}, "quorum_avant": SEANCE_OUVERTE}
PLUS_TOT = {"quorum": SEANCE_OUVERTE, "votes_annules": [], "votes_revenus": [], "votes_recalcules": TOUCHE(TOITURE), "avant": {"present": True, "a": SOIR % "20:20"}}
SITUATIONS = {
    # Qui est connecté
    "moi_sofia": ("get_moi", "200", moi(SOFIA, "Sofia Exemple", admin=True)),
    "moi_rosa": ("get_moi", "200", moi(ROSA, "Rosa Exemple", admin=True)),
    "moi_nadia": ("get_moi", "200", ex("get_moi")),
    "moi_nadia_papier": ("get_moi", "200", accord_de_nadia(None)),
    "moi_nadia_retire": ("get_moi", "200", accord_de_nadia(ex("put_acps_acp_accord_courriel", nom="retire"))),
    "moi_bruno": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", T_BRUNO, T_BRUNO_COPRO)),
    "moi_paul": ("get_moi", "200", moi(PAUL, "Paul Exemple", T_PAUL, T_PAUL_COPRO)),
    "moi_lin": ("get_moi", "200", moi(LIN, "Lin Exemple", T_LIN)),
    "moi_karim": ("get_moi", "200", moi(KARIM, "Karim Exemple", T_KARIM)),
    "moi_anne": ("get_moi", "200", moi(ANNE, "Anne Exemple", T_ANNE)),
    "moi_claire_represente": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", T_SOCIETE)),
    "moi_claire": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", T_CLAIRE)),
    "moi_claire_trois": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", avec(T_CLAIRE, preuves_manquantes=[]),
                                               titre("b10", CLAIRE, "Claire Exemple", "syndic", "2025-01-01", acp=PARC, fin="2027-12-31"),
                                               titre("b11", CLAIRE, "Claire Exemple", "syndic", "2026-06-01", acp=CHENES, fin="2029-05-31"))),
    "moi_claire_a_venir": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", avec(T_CLAIRE, etat="a_venir"))),
    "moi_marc_aucun": ("get_moi", "200", moi(u("48"), "Marc Exemple")),
    "moi_bruno_echu": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", avec(T_BRUNO, etat="echu"), T_BRUNO_COPRO)),
    "moi_bruno_clos": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", avec(T_BRUNO, etat="clos", fin="2027-03-31", passation=u("28")), T_BRUNO_COPRO)),
    "moi_ida": ("get_moi", "200", moi(IDA, "Ida Exemple", titre("b12", IDA, "Ida Exemple", "coproprietaire", "2027-06-15"))),
    "session_sans_facteur": ("post_session", "201", avec(ex("post_session", "201"), second_facteur=False)),
    # Le contrat ne nomme pas un lien mort : seul le champ désigné le dit.
    "lien_mort": ("post_activation", "422", ex("post_activation", "422", "lien_inutilisable")),

    # Échéances
    "echeances_aucune": ("get_moi_echeances", "200", page()),
    "echeances_bruno": ("get_moi_echeances", "200", page(*ex("get_moi_echeances")["elements"], {
        "acp": ACP, "nom_acp": "Les Tilleuls", "quoi": "Transmettre le procès-verbal", "pourquoi": "Trente jours au plus après l'assemblée.",
        "article": "3.87 § 12", "avant_le": "2027-04-11", "en_retard": False})),
    "echeances_requete": ("get_moi_echeances", "200", page(avec(echeance("Convoquer l'assemblée demandée", "Trente jours au plus après la requête.", "2027-02-14", "3.87 § 2", False), objet=u("13")))),
    "echeances_retard": ("get_moi_echeances", "200", page(
        {"acp": ACP, "nom_acp": "Les Tilleuls", "quoi": "Transmettre le procès-verbal", "pourquoi": "Trente jours au plus après l'assemblée.",
         "article": "3.87 § 12", "avant_le": "2027-04-11", "en_retard": True})),
    "echeances_trois": ("get_moi_echeances", "200", page(
        {"acp": ACP, "nom_acp": "Les Tilleuls", "quoi": "Afficher les coordonnées du syndic", "pourquoi": "Huit jours au plus après le début du mandat.",
         "article": "3.89 § 2", "avant_le": "2027-04-09", "en_retard": False, "modele": u("22")},
        {"acp": PARC, "nom_acp": "Le Parc", "quoi": "Envoyer la convocation", "pourquoi": "Quinze jours au moins avant l'assemblée.",
         "article": "3.87 § 3", "avant_le": "2027-04-20", "en_retard": False},
        {"acp": CHENES, "nom_acp": "Les Chênes", "quoi": "Transmettre le procès-verbal", "pourquoi": "Trente jours au plus après l'assemblée.",
         "article": "3.87 § 12", "avant_le": "2027-04-28", "en_retard": False})),

    # Les ACP du registre, et les miennes
    "acps_aucune": ("get_acps", "200", page()),
    "acps_registre": ("get_acps", "200", page(avec(SANS_DROITS, confirmations_en_attente=1),
                                              avec(NEUVE, identifiant=PARC, nom_usuel="Le Parc", numero_entreprise="0987.654.394",
                                                   nom_legal="Association des copropriétaires, avenue du Parc 2, 1000 Bruxelles"))),
    "acps_neuve": ("get_acps", "200", page(NEUVE)),
    "acps_a_jour": ("get_acps", "200", page(avec(SANS_DROITS, confirmations_en_attente=0))),
    "acps_miennes": ("get_acps", "200", page(SANS_DROITS)),
    "acps_claire": ("get_acps", "200", page(avec(SANS_DROITS, **CHEZ_CLAIRE), avec(SANS_DROITS, **CHEZ_CLAIRE | {
        "identifiant": PARC, "nom_usuel": "Le Parc", "mandat_fin": "2027-12-31", "numero_entreprise": "0987.654.394",
        "nom_legal": "Association des copropriétaires, avenue du Parc 2, 1000 Bruxelles"}), avec(SANS_DROITS, **CHEZ_CLAIRE | {
            "identifiant": CHENES, "nom_usuel": "Les Chênes", "mandat_fin": "2029-05-31", "numero_entreprise": "0555.123.421",
            "nom_legal": "Association des copropriétaires, rue des Chênes 9, 1000 Bruxelles"}))),

    # L'ACP, selon qui la lit
    "acp_copro": ("get_acps_acp", "200", acp("copro")),
    "acp_conseil": ("get_acps_acp", "200", acp("conseil")),
    "acp_commissaire": ("get_acps_acp", "200", acp("commissaire")),
    "acp_syndic": ("get_acps_acp", "200", acp("syndic")),
    "acp_comptable": ("get_acps_acp", "200", acp("comptable")),
    "acp_delegue": ("get_acps_acp", "200", acp("delegue", "encoder", "lire_comptes")),
    "acp_admin": ("get_acps_acp", "200", acp("admin")),
    "acp_depannage": ("get_acps_acp", "200", acp("depannage")),
    "acp_claire": ("get_acps_acp", "200", acp("syndic", **CHEZ_CLAIRE, bce=ECART)),
    "acp_claire_a_jour": ("get_acps_acp", "200", acp("syndic", **CHEZ_CLAIRE, bce=A_JOUR)),
    "acp_parc": ("get_acps_acp", "200", acp("syndic", **CHEZ_CLAIRE | {"identifiant": PARC, "nom_usuel": "Le Parc", "mandat_fin": "2027-12-31", "numero_entreprise": "0987.654.394",
        "nom_legal": "Association des copropriétaires, avenue du Parc 2, 1000 Bruxelles"}, bce=A_JOUR)),
    "acp_chenes": ("get_acps_acp", "200", acp("syndic", **CHEZ_CLAIRE | {"identifiant": CHENES, "nom_usuel": "Les Chênes", "mandat_fin": "2029-05-31", "numero_entreprise": "0555.123.421",
        "nom_legal": "Association des copropriétaires, rue des Chênes 9, 1000 Bruxelles"}, bce=A_JOUR)),
    "acp_copro_societe": ("get_acps_acp", "200", acp("copro", **{**CHEZ_CLAIRE, "syndic": T_SOCIETE["identifiant"], "nom_syndic": SOCIETE}, sans=("bce",))),
    "acp_copro_ecart": ("get_acps_acp", "200", acp("copro", **CHEZ_CLAIRE, bce=ECART)),
    "acp_copro_sans_syndic": ("get_acps_acp", "200", acp("copro", **SANS_SYNDIC, bce=ECART)),
    "acp_admin_sans_syndic": ("get_acps_acp", "200", acp("admin", **SANS_SYNDIC, bce=ECART)),
    "acp_admin_neuve": ("get_acps_acp", "200", acp("admin", base=NEUVE, sans=("confirmations_en_attente",))),
    "acp_admin_sans_reprise": ("get_acps_acp", "200", acp("admin", reprise_inscrite=False)),
    "acp_admin_echu": ("get_acps_acp", "200", acp("admin", etat_mandat="echu", lu_au="2028-04-03")),
    "acp_copro_echu": ("get_acps_acp", "200", acp("copro", etat_mandat="echu", lu_au="2028-04-03")),
    "acp_admin_corrigee": ("get_acps_acp", "200", acp("admin", inscriptions_remplacees=[MAL_ECRIT])),
    "acp_admin_mal_ecrite": ("get_acps_acp", "200", acp("admin", nom_usuel="Les Tileuls")),
    "acp_copro_corrigee": ("get_acps_acp", "200", acp("copro", inscriptions_remplacees=[MAL_ECRIT])),

    # Qui peut agir
    "titres_tous": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM, T_ANNE)),
    "titres_admin": ("get_acps_acp_titres", "200", page(T_CLAIRE_PREPARE, T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_admin_deux": ("get_acps_acp_titres", "200", page(T_CLAIRE, avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation"), T_PAUL, T_LIN, T_KARIM)),
    "titres_claire_a_venir": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, etat="a_venir"), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_ecart": ("get_acps_acp_titres", "200", page(T_CLAIRE, T_PAUL, T_LIN, T_KARIM)),
    "titres_claire_a_jour": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, preuves_manquantes=["agreation"]), T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_sans_anne": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_attend": ("get_acps_acp_titres", "200", page(T_ANNE_PREPARE, T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_retiree": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM, avec(T_ANNE, etat="clos", fin="2027-03-12"))),
    "titres_admin_ramene": ("get_acps_acp_titres", "200", page(avec(ex("get_acps_acp_titres", nom="mandat_ramene_a_trois_ans")["elements"][0], nom_acp="Les Tilleuls"), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_prepares_par_soi": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE_PREPARE, prepare_par_moi=True), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_sofia_delegation": ("get_acps_acp_titres", "200", page(avec(T_ANNE_PREPARE, a_inscrire=[FICHE_ANNE]), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_sans_syndic": ("get_acps_acp_titres", "200", page(avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation"), T_PAUL, T_LIN, T_KARIM)),
    "titres_sans_paul": ("get_acps_acp_titres", "200", page(T_BRUNO, T_LIN, T_KARIM)),
    "titres_claire_complet": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, preuves_manquantes=[]), T_PAUL, T_LIN, T_KARIM)),
    "titres_echu": ("get_acps_acp_titres", "200", page(avec(T_BRUNO, etat="echu"), T_PAUL, T_KARIM)),
    "titres_parc": ("get_acps_acp_titres", "200", page(titre("b10", CLAIRE, "Claire Exemple", "syndic", "2025-01-01", acp=PARC, fin="2027-12-31", remuneration="forfait"))),
    "titres_chenes": ("get_acps_acp_titres", "200", page(titre("b11", CLAIRE, "Claire Exemple", "syndic", "2026-06-01", acp=CHENES, fin="2029-05-31", remuneration="forfait"))),
    "titres_vide": ("get_acps_acp_titres", "200", page()),
    "titres_paul_faux": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, debut="2025-03-15"), T_LIN, T_KARIM)),
    "titres_paul_clos": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, debut="2025-03-15", etat="clos", fin="2027-03-12", motif_de_fin="erreur_de_saisie"), T_LIN, T_KARIM)),
    "titres_paul_corrige": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, identifiant=u("b13")), avec(T_PAUL, debut="2025-03-15", etat="clos", fin="2027-03-12", motif_de_fin="erreur_de_saisie"),
                                                            T_LIN, T_KARIM)),
    "titres_personne_effacee": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, identifiant=u("b14"), sans=("personne",), nom="Personne effacée", personne_effacee=True, debut="2020-03-15",
                                                                                fin="2023-03-14", etat="clos"), T_PAUL, T_LIN, T_KARIM)),

    # Les personnes
    "personnes_aucune": ("get_personnes", "200", page()),
    "personnes_claire": ("get_personnes", "200", page(CLAIRE_NEUVE)),
    "personnes_claire_inscrite": ("get_personnes", "200", page(fiche(CLAIRE, "Claire Exemple", a_confirmer=True, version=2, syndic=True))),
    "personnes_anne_inscrite": ("get_personnes", "200", page(fiche(ANNE, "Anne Exemple", a_confirmer=True))),
    "personnes_claire_syndic": ("get_personnes", "200", page(fiche(CLAIRE, "Claire Exemple", a_confirmer=True, syndic=True))),
    "personnes_homonymes": ("get_personnes", "200", ex("get_personnes", nom="homonymes")),
    "personnes_omar": ("get_personnes", "200", page(OMAR_NEUF)),
    "personnes_rosa": ("get_personnes", "200", page(fiche(ROSA, "Rosa Exemple", activee=True, version=2, administrateur=True))),
    "personnes_paul": ("get_personnes", "200", page(fiche(PAUL, "Paul Exemple", activee=True, version=3))),
    "personnes_societe": ("get_personnes", "200", page(fiche(AMIR, SOCIETE, a_confirmer=True, nature="societe"))),
    "personnes_societe_claire": ("get_personnes", "200", page(fiche(AMIR, SOCIETE, a_confirmer=True, nature="societe"), fiche(CLAIRE, "Claire Exemple", activee=True, version=2))),
    "personnes_societe_sofia": ("get_personnes", "200", page(fiche(AMIR, SOCIETE, a_confirmer=True, nature="societe"), fiche(SOFIA, "Sofia Exemple", activee=True, version=2, administrateur=True))),
    "personnes_nadia": ("get_personnes", "200", page(fiche(NADIA, "Nadia Exemple", activee=True, version=2))),
    "titres_societe_preparee": ("get_acps_acp_titres", "200", page(T_SOCIETE_PREPARE, T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_societe": ("get_acps_acp_titres", "200", page(T_SOCIETE, BRUNO_CLOS, T_PAUL, T_LIN, T_KARIM)),
    "titres_societe_lus": ("get_acps_acp_titres", "200", page(avec(T_SOCIETE, sans=("personne",), representant={"nom": "Claire Exemple"}), avec(BRUNO_CLOS, sans=("personne",)), *(avec(t, sans=("personne",)) for t in (T_PAUL, T_LIN, T_KARIM)))),
    # Le contrat n'a pas d'exemple propre à ce refus sur cette route : le texte est celui du champ absent.
    "representant_absent": ("post_acps_acp_titres", "422", {**ex("post_personnes", "422", "champ_invalide"), "champ": "representant"}),
    "personnes_omar_courriel": ("get_personnes", "200", page(fiche(OMAR, "Omar Exemple", a_confirmer=True, version=2))),
    "personnes_ida": ("get_personnes", "200", page(fiche(IDA, "Ida Exemple", a_confirmer=True))),
    "fiche_ida": ("post_personnes", "201", fiche(IDA, "Ida Exemple", a_confirmer=True)),
    "fiche_anne": ("post_personnes", "201", fiche(ANNE, "Anne Exemple", a_confirmer=True)),
    "fiche_claire_courriel": ("post_personnes", "200", fiche(CLAIRE, "Claire Exemple", a_confirmer=True, version=2)),

    # Preuves
    "preuves_completes": ("put_acps_acp_preuves_du_syndic", "200", avec(ex("put_acps_acp_preuves_du_syndic"), manquantes=[], agreation="numéro-fictif")),

    # Dépannages
    "depannages_aucun": ("get_acps_acp_depannages", "200", page()),
    "depannages_ouvert": ("get_acps_acp_depannages", "200", page(avec(DEPANNAGE, lectures=[]))),
    "depannages_finis": ("get_acps_acp_depannages", "200", page(DEPANNAGE)),

    # Annonces
    "annonces_aucune": ("get_acps_acp_annonces", "200", page()),
    "annonces_calmes": ("get_acps_acp_annonces", "200", page(
        annonce("titre_inscrit", "2026-03-20T10:00:00+01:00", "Paul Exemple est membre du conseil depuis le 15 mars 2026."))),
    "annonces_tete": ("get_acps_acp_annonces", "200", page(CONVOQUES, *CALMES)),
    "annonces_tete_conseil": ("get_acps_acp_annonces", "200", page({**CONVOQUES, "a_poster": [OMAR_C1]}, *CALMES)),
    "annonces_apres_assemblee": ("get_acps_acp_annonces", "200", page(
        annonce("proces_verbal", "2027-03-15T10:00:00+01:00", "Le procès-verbal de l'assemblée du 12 mars 2027 est à lire."), avec(CONVOQUES, sans=("en_tete_jusqu_au",), en_tete=False, a_poster=[OMAR_C1]), *CALMES)),
    "annonces_attente": ("get_acps_acp_annonces", "200", page(
        annonce("titre_a_confirmer", "2027-03-22T10:00:00+01:00", "Le titre de syndic de Claire Exemple attend sa confirmation depuis deux jours."),
        annonce("titre_inscrit", "2026-03-20T10:00:00+01:00", "Paul Exemple est membre du conseil depuis le 15 mars 2026."))),
    "annonces_ecart": ("get_acps_acp_annonces", "200", page(
        annonce("preuve_manquante", "2027-04-05T08:00:00+02:00", "La Banque-Carrefour des Entreprises nomme encore Bruno Exemple. Le syndic en titre est Claire Exemple."),
        annonce("preuve_manquante", "2027-04-05T08:00:00+02:00", "Il manque l'assurance de Claire Exemple, syndic."),
        ANNONCES["titre_clos"],
        annonce("titre_inscrit", "2027-03-24T10:00:00+01:00", "Claire Exemple est syndic à partir du 1er avril 2027."))),
    "annonces_echu": ("get_acps_acp_annonces", "200", page(
        annonce("mandat_echu", "2028-04-01T00:05:00+02:00", "Le mandat de syndic de Bruno Exemple s'est terminé le 31 mars 2028, sans successeur."))),
    "annonces_depannage": ("get_acps_acp_annonces", "200", page(
        annonce("depannage", TRAVAIL, "L'administratrice a ouvert un dépannage jusqu'à 20 h 05. Motif : le syndic ne voit plus un PV."))),
    "annonces_serveur": ("get_acps_acp_annonces", "200", page(ANNONCES["acces_ferme"], ANNONCES["second_facteur_retire"])),
    "annonces_depart_sofia": ("get_acps_acp_annonces", "200", page(
        annonce("acces_ferme", "2027-04-19T14:00:00+02:00", "L'accès de Sofia Exemple, administratrice de KoproGo, a été fermé le 19 avril 2027 à 14 h, par la personne qui tient le serveur. Sofia Exemple n'est plus administratrice. Si cela vous surprend, demandez-lui, autrement que par KoproGo."))),
    "annonces_courriel_syndic": ("get_acps_acp_annonces", "200", page(
        annonce("courriel_modifie", "2027-04-14T09:00:00+02:00", "Le courriel inscrit sur la fiche KoproGo de Claire Exemple, syndic, a été remplacé le 14 avril 2027 à 9 h, par l'administratrice."),
        annonce("titre_inscrit", "2027-03-24T10:00:00+01:00", "Claire Exemple est syndic à partir du 1er avril 2027."))),
    "annonces_inscription": ("get_acps_acp_annonces", "200", page(
        annonce("inscription_corrigee", "2026-12-28T10:00:00+01:00", "L'administratrice a corrigé l'inscription de l'ACP. Motif : le nom usuel était mal écrit."))),

    # Les lots
    "lots_tous": (L, "200", lots()), "lots_nadia": (L, "200", lots(siens=("A2",))), "lots_eve": (L, "200", lots(siens=("C2",), C2={"participation_suspendue": True, "mandataire": None})),
    "lots_aucun": (L, "200", page()),
    "lots_c2_sans": (L, "200", lots(C2={"titulaires": [], "mandataire": None})),
    "lots_c2_suspendu": (L, "200", lots(C2={"participation_suspendue": True, "mandataire": None})),
    "lots_c2_constat": (L, "200", lots(C2={"vente": {"identifiant": u("e30"), "etat": "acte_constate", "constat": u("e31"), "acte_le": "2027-06-15", "acquereurs": [{k: v for k, v in t.items()} for t in C2_APRES], "piece": u("56"), "procuration_a_verifier": False}})),
    "lots_c2_fini": (L, "200", lots(C2=C2_FINI)), "lots_c2_fini_marc": (L, "200", lots(siens=("C2",), C2=C2_FINI)),
    "lots_c2_marc_mandataire": (L, "200", lots(C2={"titulaires": C2_APRES, "mandataire": cite(MARC, "Marc")})),
    "lots_c2_marc_seul": (L, "200", lots(siens=("C2",), C2={"titulaires": [tit(MARC, "Marc")], "mandataire": None})),
    "personnes_lin_marc": ("get_personnes", "200", page(fiche(MARC, "Marc Exemple", activee=True), fiche(LIN, "Lin Exemple", activee=True))),
    "acp_admin_juin": ("get_acps_acp", "200", acp("admin", **{**CHEZ_CLAIRE, "lu_au": "2027-06-25"}, bce=A_JOUR)),
    "lots_usufruit": (L, "200", lots(C1={"titulaires": [tit(OMAR, "Omar", "usufruit"), tit(ZOE, "Zoé", "nue_propriete")], "mandataire": cite(OMAR, "Omar")})),
    "lots_vente_ouverte": (L, "200", lots(A2={"vente": OUVERTE})),
    "lots_nadia_vente": (L, "200", lots(siens=("A2",), A2={"vente": OUVERTE})),
    "lots_constat_admin": (L, "200", lots(A2={"vente": CONSTAT_ADMIN})),
    "lots_constat_fiche_effacee": (L, "200", lots(A2={"vente": avec(CONSTAT_ADMIN, sans=("a_inscrire",), acquereurs=[T_IDA_A2])})),
    "lots_constat_syndic": (L, "200", lots(A2={"vente": CONSTAT_SYNDIC})),
    "lots_constat_lu": (L, "200", lots(A2={"vente": avec(CONSTAT_SYNDIC, sans=("constat", "procuration_a_verifier"))})),
    "lots_constat_change": (L, "200", lots(A2={"vente": avec(CONSTAT_ADMIN, constat=u("e3"), acte_le="2027-06-16")})),
    "lots_procuration_admin": (L, "200", lots(A2={"vente": avec(CONSTAT_ADMIN, procuration_a_verifier=True)})),
    "lots_procuration_syndic": (L, "200", lots(A2={"vente": avec(CONSTAT_SYNDIC, procuration_a_verifier=True)})),
    "lots_apres_vente": (L, "200", lots(A2={"titulaires": [T_IDA_A2], "vente": {"identifiant": VENTE, "etat": "transfere"}})),
    "lots_ida": (L, "200", lots(A2={"titulaires": [T_IDA_A2]})),
    "lots_correction_ouverte": (L, "200", lots(A2={"titulaires": [T_IDA_A2], "vente": {"identifiant": u("ea"), "etat": "a_constater"}})),
    "lots_correction": (L, "200", lots(A2={"titulaires": [T_IDA_A2], "vente": CORRIGE})),
    "lots_corriges": (L, "200", lots(A2={"vente": {"identifiant": u("ea"), "etat": "transfere"}})),
    "lots_rectificatif": (L, "200", lots(A2={"titulaires": [T_IDA_A2], "vente": avec(CONSTAT_SYNDIC, identifiant=u("b29"), constat=u("ef"), acte_le="2027-09-01", acquereurs=[T_LIN_A2])})),
    "lots_g3": (L, "200", lots(G3, C1={"quotites": 120})),
    "lots_g3_constat": (L, "200", lots(avec(G3, vente=VENTE_G3), C1={"quotites": 120})),
    "lots_g3_confirme": (L, "200", lots(avec(G3, sans=("a_constater",), titulaires=[T_NADIA_A2], vente={"identifiant": u("ee"), "etat": "transfere"}), C1={"quotites": 120})),

    # L'acte de base
    "actes_aucun": (A, "200", page()),
    "actes_fige": (A, "200", page(ACTE)),
    "actes_par_sofia": (A, "200", page(avec(ACTE, valide_par=cite(SOFIA, "Sofia")))),
    "actes_970": (A, "200", page(acte(par_moi=True, ajoute=(app("C2", 120),)))),
    "actes_999": (A, "200", page(acte(par_moi=True, ajoute=(app("C2", 149),)))),
    "actes_complet": (A, "200", page(acte(par_moi=True))),
    "actes_division": (A, "200", page(DIVISE, ACTE)), "actes_division_soi": (A, "200", page(avec(DIVISE, par_moi=True), ACTE)),
    "actes_division_validee": (A, "200", page(avec(DIVISE, sans=("par_moi",), etat="a_venir", valide_le="2027-03-20", valide_par=cite(ROSA, "Rosa")), ACTE)),
    "actes_reunion": (A, "200", page(REUNI, ACTE)),
    "actes_remplaces": (A, "200", page(avec(REUNI, sans=("par_moi",), etat="valide", effet="2027-01-01", valide_le="2027-03-20", valide_par=cite(ROSA, "Rosa")), avec(ACTE, etat="remplace"))),
    "actes_faux": (A, "200", page(FAUX)),
    "actes_recopie": (A, "200", page(RECOPIE, FAUX)),
    "actes_recopie_validee": (A, "200", page(avec(RECOPIE, sans=("par_moi",), etat="valide", valide_le="2027-03-20", valide_par=cite(ROSA, "Rosa")), avec(FAUX, etat="remplace"))),
    "actes_renumerote": (A, "200", page(RENUMEROTE, ACTE)),
    "actes_g3": (A, "200", page(AVEC_G3, ACTE)),
    "actes_g3_valide": (A, "200", page(avec(AVEC_G3, sans=("par_moi",), etat="valide", valide_le="2027-03-20", valide_par=cite(ROSA, "Rosa")), avec(ACTE, etat="remplace"))),

    # Une vente
    "vente_incomplete": (V, "200", INCOMPLETE), "vente_avec_lien": (V, "200", AVEC_LIEN), "vente_lien_neuf": (V, "200", avec(AVEC_LIEN, lien_ouvertures=0)),
    "vente_completee": (V, "200", ex("post_acps_acp_ventes", "200", "complement")), "vente_releves_retard": (V, "200", avec(RELEVES_DUS, en_retard=True)),
    "vente_releves": (V, "200", RELEVES_DUS), "vente_releves_lien": (V, "200", avec(RELEVES_DUS, etat="releves_donnes", lien_expire_le="2027-06-10T00:00:00+02:00", lien_ouvertures=0)),
    "vente_procuration": (V, "200", avec(CONSTATEE, assemblees_avant_acte=[{"assemblee": DU_20_MAI, "acheteur_avait_procuration": False}], transfert=ex("post_acps_acp_ventes_vente_transfert", "201", "procuration_a_verifier"))),
    "vente_apres_cloture": (V, "200", avec(CONSTATEE, sans=("assemblees_avant_acte",), acte_le="2028-02-15", jouissance_le="2028-02-15", compromis_le="2027-12-10", transfert=ex("post_acps_acp_ventes_vente_transfert", "201", "avant_la_cloture"))),
    "vente_lue": (V, "200", avec(CONSTATEE, sans=("transfert",))),
    "vente_transferee": (V, "200", avec(CONSTATEE, sans=("transfert",), etat="transfere")),
    "rectificatif_ouvert": (V, "200", RECTIFICATIF),
    "rectificatif_constate": (V, "200", avec(RECTIFICATIF, etat="acte_constate", acte_le="2027-09-01", jouissance_le="2027-09-01", acquereurs=[T_LIN_A2], accord_contraire=False, piece=u("56"), transfert=RECTIFIE)),
    "rectificatif_montants": ("post_acps_acp_ventes_vente_transfert", "201", RECTIFIE),
    "rectificatif_cree": ("post_acps_acp_ventes", "201", RECTIFICATIF),
    "releves_crees": ("post_acps_acp_ventes", "201", RELEVES_DUS),
    "correction_ouverte": (V, "200", A_CORRIGER), "correction_constatee": (V, "200", CORRIGEE),
    "correction_remplacee": (V, "200", avec(CORRIGEE, corrections_remplacees=[CORRECTION_AVANT])),
    "correction_g3_ouverte": (V, "200", G3_A_CONSTATER), "correction_g3_creee": ("post_acps_acp_ventes", "201", G3_A_CONSTATER),
    "correction_g3": (V, "200", avec(G3_A_CONSTATER, etat="acte_constate", correction=CORRECTION_G3)),
    "assemblees_mai": ("get_acps_acp_assemblees", "200", {**page(CELLE_DU_20_MAI, ASSEMBLEE), "propositions": [], "requetes": []}),
    "dossier_releves": ("get_liens_jeton", "200", avec(DOSSIER, etape="releves", elements=RELEVES, documents=[
        avec(DOSSIER["documents"][0], nom="pièce retirée", retiree_le="2027-06-02T10:00:00+02:00")])),
    "acp_copro_vente": ("get_acps_acp", "200", avec(acp("copro"), droits=[*droits("copro"), "get_acps_acp_ventes_vente"])),

    # Les personnes et les titres du lot 2
    "personnes_eve_marc": ("get_personnes", "200", page(fiche(EVE, "Ève Exemple", a_confirmer=True), fiche(MARC, "Marc Exemple", a_confirmer=True))),
    "personnes_ida_ouverte": ("get_personnes", "200", page(fiche(IDA, "Ida Exemple", activee=True, version=4))),
    "titres_au_12_mars": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM, T_ANNE)),
    "moi_eve": ("get_moi", "200", moi(EVE, "Ève Exemple", titre("b15", EVE, "Ève Exemple", "coproprietaire", "2015-06-01"))),

    # Les annonces du lot 2
    "annonces_acte_corrige": ("get_acps_acp_annonces", "200", page(annonce("acte_de_base_corrige", "2027-01-08T10:00:00+01:00", "L'administratrice a corrigé la saisie de l'acte de base. Motif : les quotités de A2 et de C2 étaient mal recopiées."))),
    "annonces_corriges": ("get_acps_acp_annonces", "200", page(annonce("titulaires_corriges", "2027-04-21T10:00:00+02:00", "Les premiers titulaires du lot A2 ont été corrigés le 21 avril 2027. Vous en êtes titulaire depuis le 1er janvier 2027."))),
    "annonces_inscrits": ("get_acps_acp_annonces", "200", page(annonce("titulaires_inscrits", "2027-01-10T10:00:00+01:00", "Les premiers titulaires du lot C2 ont été inscrits le 10 janvier 2027."))),
    "annonces_mandataire": ("get_acps_acp_annonces", "200", page(annonce("mandataire_inscrit", "2027-01-11T10:00:00+01:00", "Ève Exemple est mandataire du lot C2 à partir du 10 janvier 2027."))),
    "annonces_vente": ("get_acps_acp_annonces", "200", page(annonce("titre_inscrit", "2027-06-18T10:00:00+02:00", "Vous êtes titulaire du lot A2 depuis le 15 juin 2027."))),

    # Lot 3 : qui peut tenir la séance
    "acp_syndic_janvier": ("get_acps_acp", "200", acp("syndic", lu_au="2027-01-20")),
    "acp_syndic_tard": ("get_acps_acp", "200", acp("syndic", lu_au="2027-02-26")),
    "acp_syndic_fevrier": ("get_acps_acp", "200", acp("syndic", lu_au="2027-02-20")),
    "acp_syndic_mars": ("get_acps_acp", "200", acp("syndic", lu_au="2027-03-14")),
    "acp_syndic_avril": ("get_acps_acp", "200", acp("syndic", lu_au="2027-04-12")),
    "acp_syndic_echu": ("get_acps_acp", "200", avec(acp("syndic", etat_mandat="echu", lu_au="2028-04-03"), droits=[
        o for o in droits("syndic") if o.startswith("get_") or o in SEANCE or o in ("post_acps_acp_charges", "post_acps_acp_pieces")])),
    "acp_copro_janvier": ("get_acps_acp", "200", acp("copro", lu_au="2027-01-20")),
    "acp_nadia_lit_fevrier": ("get_acps_acp", "200", acp("copro", lu_au="2027-02-12")),
    "acp_copro_avril": ("get_acps_acp", "200", acp("copro", lu_au="2027-04-12")),
    "acp_nadia_convoque": ("get_acps_acp", "200", avec(acp("copro", lu_au="2027-02-16"), droits=[*droits("copro"), *SEANCE])),
    "acp_paul_convoque": ("get_acps_acp", "200", avec(acp("conseil", **SANS_SYNDIC, bce=ECART), droits=[*droits("conseil"), *SEANCE])),
    "acp_paul_apres": ("get_acps_acp", "200", acp("conseil", **{**SANS_SYNDIC, "lu_au": "2027-04-28"}, bce=ECART)),
    "acp_delegue_assemblees": ("get_acps_acp", "200", acp("delegue", "encoder", "lire_comptes", "lire_assemblees")),

    # Lot 3 : les listes
    "assemblees_aucune": (AS, "200", liste_as()),
    "assemblees_preparee": (AS, "200", liste_as(seance("en_preparation", POINTS[:5]), propositions=[PROPOSITION])),
    "assemblees_convoquee": (AS, "200", liste_as(seance("convoquee", POINTS, convocation=CONVOCATION), propositions=[{**PROPOSITION, "point": u("12a")}])),
    "assemblees_velos": (AS, "200", liste_as(seance("en_preparation", [*POINTS[:5], VELOS]), propositions=[{**PROPOSITION, "point": VELOS["identifiant"]}])),
    "assemblees_reportee": (AS, "200", liste_as(seance("en_preparation", POINTS[:5]), propositions=[TARDIVE])),
    "assemblees_conseil": (AS, "200", liste_as(seance("en_preparation", POINTS[:5]), propositions=[{**PROPOSITION, "au_nom_du_conseil": True}])),
    "assemblees_requete": (AS, "200", liste_as(requetes=[REQUETE])),
    "assemblees_requete_suivie": (AS, "200", liste_as(seance("en_preparation", [REVOQUER], **CHEZ_NADIA), requetes=[{**REQUETE, "etat": "convoquee"}])),
    "assemblees_manquee": (AS, "200", liste_as(seance("quorum_manque", POINTS, convocation=CONVOCATION, quorum=MANQUE, presences=TROIS_LA))),
    "assemblees_unanimite": (AS, "200", liste_as(seance("close", [vote_note(QUOTITES, MANQUEE)], **SANS_NOMS(AVEC_LIN), proces_verbal=PV_VALIDE))),
    "assemblees_de_mars": (AS, "200", liste_as(CLOSE)),

    # Lot 3 : une assemblée, à chaque étape
    "as_prep": (UNE, "200", seance("en_preparation", POINTS[:5])),
    "as_prep_velos": (UNE, "200", seance("en_preparation", [*POINTS[:5], VELOS])),
    "as_prep_toit": (UNE, "200", seance("en_preparation", POINTS[:6])),
    "as_prep_complete": (UNE, "200", seance("en_preparation", POINTS)),
    "as_convoquee": (UNE, "200", seance("convoquee", POINTS, convocation=AVEC_NOMS)),
    "as_convoquee_lue": (UNE, "200", seance("convoquee", POINTS, convocation=CONVOCATION)),
    "as_ouverte": (UNE, "200", seance("ouverte", POINTS, **EN_SEANCE)),
    "as_ouverte_lue": (UNE, "200", seance("ouverte", [avec(p, sans=("vote",)) for p in NOTES] + [TOITURE, NOMMER], **SANS_NOMS(EN_SEANCE))),
    "as_un_vote": (UNE, "200", seance("ouverte", [NOTES[0], *POINTS[1:]], **EN_SEANCE)),
    "as_au_toit": (UNE, "200", seance("ouverte", [*NOTES, TOITURE, NOMMER], **EN_SEANCE)),
    "as_toit_vote": (UNE, "200", seance("ouverte", [*NOTES, vote_note(TOITURE, VOTE_TOIT), NOMMER], **EN_SEANCE)),
    "as_toit_corrige": (UNE, "200", seance("ouverte", [*NOTES, {**vote_note(TOITURE, VOTE_TOIT), "anciens_resultats": [{"pour": 350, "contre": 310, "abstentions": 0, "resultat": "rejete", "motif": "Le vote de Nadia était mal noté.", **CORRIGE_PAR_BRUNO}]}, NOMMER], **EN_SEANCE)),
    "as_heure_corrigee": (UNE, "200", seance("ouverte", [*NOTES, vote_note(TOITURE, VOTE_TOIT), NOMMER], **LIN_AVANT)),
    "as_convoquee_urgence": (UNE, "200", seance("convoquee", POINTS, convocation={**AVEC_NOMS, "envoyee_le": "2027-02-26T09:00:00+01:00"}, urgence=True, motif_urgence="La toiture menace de tomber sur le trottoir.")),
    "as_unanimite": (UNE, "200", seance("close", [vote_note(QUOTITES, avec(MANQUEE, sans=("bulletins",)))], **SANS_NOMS(AVEC_LIN), proces_verbal=PV_VALIDE)),
    "as_toit_faux": (UNE, "200", seance("ouverte", [*NOTES, vote_note(TOITURE, V_TOIT_FAUX), NOMMER], **EN_SEANCE)),
    "as_lin": (UNE, "200", seance("ouverte", [*NOTES, vote_note(TOITURE, VOTE_TOIT), NOMMER], **AVEC_LIN)),
    "as_sans_omar": (UNE, "200", seance("ouverte", [*NOTES, vote_note(TOITURE, VOTE_TOIT), NOMMER], **SANS_OMAR)),
    "as_tombee": (UNE, "200", seance("quorum_manque", [p if p is EVALUATION or p is NOMMER else {**p, "vote_tombe": True} for p in POINTS], **TOMBEE)),
    "as_manque": (UNE, "200", seance("quorum_manque", POINTS, convocation=AVEC_NOMS, quorum=MANQUE, presences=TROIS_LA)),
    "as_seconde_prep": (UNE, "200", seance("en_preparation", POINTS, bout="10c", nature="seconde_seance", premiere_seance={"assemblee": u("10"), "le": CLOSE["le"]}, raison="quorum_manque", le="2027-03-30T19:00:00+02:00")),
    "as_seconde": (UNE, "200", seance("convoquee", POINTS, bout="10c", nature="seconde_seance", premiere_seance={"assemblee": u("10"), "le": CLOSE["le"]}, raison="quorum_manque", le="2027-03-30T19:00:00+02:00", convocation=AVEC_NOMS)),
    "as_seconde_ouverte": (UNE, "200", seance("ouverte", POINTS, bout="10c", nature="seconde_seance", premiere_seance={"assemblee": u("10"), "le": CLOSE["le"]}, raison="quorum_manque", le="2027-03-30T19:00:00+02:00", convocation=AVEC_NOMS, quorum=SECONDE, presences=TROIS_LA, **BUREAU)),
    "as_quotites": (UNE, "200", seance("ouverte", [QUOTITES], **AVEC_LIN)),
    "as_quotites_manquee": (UNE, "200", seance("ouverte", [vote_note(QUOTITES, MANQUEE)], **AVEC_LIN)),
    "as_quotites_refusee": (UNE, "200", seance("ouverte", [vote_note(QUOTITES, REFUSEE)], **AVEC_LIN)),
    "as_parc": (UNE, "200", seance("ouverte", [FACADE], bout="b30", **PARC_OUVERTE)),
    "as_parc_vote": (UNE, "200", seance("ouverte", [vote_note(FACADE, V_PARC)], bout="b30", **PARC_OUVERTE)),
    "as_ascenseur": (UNE, "200", seance("ouverte", [ASCENSEUR, MISSION], **EN_SEANCE)),
    "as_ascenseur_vote": (UNE, "200", seance("ouverte", [vote_note(ASCENSEUR, V_ASCENSEUR), MISSION], **EN_SEANCE)),
    "as_mission_votee": (UNE, "200", seance("ouverte", [vote_note(ASCENSEUR, V_ASCENSEUR), vote_note(MISSION, V_MISSION)], **EN_SEANCE)),
    "as_votes_finis": (UNE, "200", seance("ouverte", VOTES_FINIS, **AVEC_LIN)),
    "as_pv_brouillon": (UNE, "200", seance("close", VOTES_FINIS, **FINIE, proces_verbal=BROUILLON)),
    "as_pv_brouillon_lu": (UNE, "200", seance("close", [avec(p, sans=("vote",)) for p in VOTES_FINIS], **SANS_NOMS(FINIE), proces_verbal=BROUILLON)),
    "as_pv_sans_titre": (UNE, "200", avec(CLOSE, proces_verbal={**PV_VALIDE, "titres_a_confirmer": [], "a_poster": [OMAR_C1]})),
    "as_pv_transmis": (UNE, "200", avec(CLOSE, proces_verbal={**PV_VALIDE, "a_poster": [OMAR_C1]})),
    "as_nadia_vide": (UNE, "200", seance("en_preparation", [], **CHEZ_NADIA)),
    "as_nadia_prep": (UNE, "200", seance("en_preparation", [REVOQUER], **CHEZ_NADIA)),
    "as_nadia_convoquee": (UNE, "200", seance("convoquee", [REVOQUER], **{k: v for k, v in NADIA_SEANCE.items() if k not in ("quorum", "presences", "president", "secretaire")})),
    "as_nadia_ouverte": (UNE, "200", seance("ouverte", [REVOQUER], **NADIA_SEANCE)),
    "as_nadia_votee": (UNE, "200", seance("ouverte", [vote_note(REVOQUER, V_REVOQUE)], **NADIA_SEANCE)),
    "as_nadia_pv": (UNE, "200", seance("close", [vote_note(REVOQUER, V_REVOQUE)], **NADIA_SEANCE, proces_verbal={**BROUILLON, "transmettre_avant_le": "2027-04-04"})),
    "as_nadia_transmise": (UNE, "200", seance("close", [vote_note(REVOQUER, avec(V_REVOQUE, sans=("bulletins",), nommes=[{"personne": BRUNO, "nom": "Bruno Exemple", "choix": "contre"}], mon_vote="pour"))], **SANS_NOMS(NADIA_SEANCE),
                                                proces_verbal={**PV_VALIDE, "transmettre_avant_le": "2027-04-04", "titres_a_confirmer": [], "a_poster": [OMAR_C1]})),
    "as_paul_vide": (UNE, "200", seance("en_preparation", [], **CHEZ_PAUL)),
    "as_paul_prep": (UNE, "200", seance("en_preparation", [MANDAT_PAUL], **CHEZ_PAUL)),
    "as_paul_convoquee": (UNE, "200", seance("convoquee", [MANDAT_PAUL], **{**{k: v for k, v in PAUL_SEANCE.items() if k not in ("quorum", "presences", "president", "secretaire")}, "convocation": AVEC_ADRESSE})),
    "as_paul_ouverte": (UNE, "200", seance("ouverte", [MANDAT_PAUL], **PAUL_SEANCE)),
    "as_paul_lin": (UNE, "200", seance("ouverte", [MANDAT_PAUL], **{**PAUL_SEANCE, "presences": [*PAUL_SEANCE["presences"], {**PRESENCES[4], "a": "2027-04-26T19:20:00+02:00"}]})),
    "as_paul_votee": (UNE, "200", seance("ouverte", [vote_note(MANDAT_PAUL, V_LIN)], **{**PAUL_SEANCE, "presences": [*PAUL_SEANCE["presences"], {**PRESENCES[4], "a": "2027-04-26T19:20:00+02:00"}]})),
    "as_paul_pv": (UNE, "200", seance("close", [vote_note(MANDAT_PAUL, V_LIN)], **PAUL_SEANCE, proces_verbal={**BROUILLON, "transmettre_avant_le": "2027-05-26"})),
    "as_paul_transmise": (UNE, "200", seance("close", [vote_note(MANDAT_PAUL, avec(V_LIN, sans=("bulletins",), nommes=[]))], **SANS_NOMS(PAUL_SEANCE), proces_verbal={**PV_VALIDE, "transmettre_avant_le": "2027-05-26", "transmis_le": "2027-04-27T10:00:00+02:00", "a_poster": [OMAR_C1]})),

    # Lot 3 : ce que répond une présence ou un vote, quand l'exemple du contrat dit autre chose
    "ouverture_manquee": (SEANCE[3], "201", MANQUE),
    "ouverture_seconde": (SEANCE[3], "201", SECONDE),
    "presence_apercue": (SEANCE[4], "200", SANS_LUI),
    "presence_tombee": (SEANCE[4], "201", SANS_LUI),
    "heure_apercue": (SEANCE[4], "200", PLUS_TOT),
    "heure_corrigee": (SEANCE[4], "201", PLUS_TOT),
    "vote_comptes": (SEANCE[5], "201", V_660),
    "vote_manque": (SEANCE[5], "201", MANQUEE),
    "vote_refuse": (SEANCE[5], "201", REFUSEE),
    "vote_parc": (SEANCE[5], "201", V_PARC),
    "vote_ascenseur": (SEANCE[5], "201", V_ASCENSEUR),
    "vote_mission": (SEANCE[5], "201", V_MISSION),
    "vote_nomination": (SEANCE[5], "201", V_LIN),
    "vote_revocation": (SEANCE[5], "201", V_REVOQUE),
    "point_nommer": (SEANCE[1], "201", MANDAT_PAUL),
    "point_velos": (SEANCE[1], "201", VELOS),
    "point_revoquer": (SEANCE[1], "201", REVOQUER),
    "proposition_tardive": (PAR_ROUTE["POST /acps/{acp}/propositions"], "201", TARDIVE),
    "proposition_du_conseil": (PAR_ROUTE["POST /acps/{acp}/propositions"], "201", {**PROPOSITION, "au_nom_du_conseil": True}),
    "accord_refuse": ("put_acps_acp_accord_courriel", "200", ex("put_acps_acp_accord_courriel", nom="retire")),

    # Lot 3 : décisions, litiges, dépenses urgentes, annonces
    "decisions_aucune": (DEC, "200", page()),
    "decisions_annulee": (DEC, "200", page({**DECIDEE, "etat": "annulee"})),
    "decisions_reformee": (DEC, "200", page({**DECIDEE, "etat": "reformee"})),
    "litiges_aucun": (LIT, "200", page()),
    "litiges_termine": (LIT, "200", page({**LITIGE, "issue": "partiellement_fondee", "dispenses_des_frais": [NADIA]})),
    "litiges_sans_piece": (LIT, "200", page(avec(LITIGE, sans=("pieces",)))),
    "charges_aucune": (CH, "200", page()),
    "charges_urgente": (CH, "200", page(REPARATION)),
    "charge_urgente": (PAR_ROUTE["POST /acps/{acp}/charges"], "201", {**REPARATION, "etat": "brouillon", "par_moi": True}),
    "annonces_convocation": ("get_acps_acp_annonces", "200", page(annonce("convocation", "2027-02-20T09:00:00+01:00", "L'assemblée se tient le 12 mars 2027 à 19 h, salle communale.", jusqu_au="2027-03-12"))),
    "annonces_pv": ("get_acps_acp_annonces", "200", page(annonce("proces_verbal", "2027-03-15T10:00:00+01:00", "Le procès-verbal de l'assemblée du 12 mars 2027 est à lire."))),
    "annonces_annulee": ("get_acps_acp_annonces", "200", page(annonce("decision_annulee", "2027-09-10T10:00:00+02:00", "La décision « Refaire la toiture », prise le 12 mars 2027, a été annulée par un jugement du 1er septembre 2027."))),
    "annonces_litige": ("get_acps_acp_annonces", "200", page(annonce("litige", "2027-05-03T10:00:00+02:00", "Une action en justice est introduite par l'ACP. Objet : une malfaçon en toiture."))),
    "annonces_conseil": ("get_acps_acp_annonces", "200", page(annonce("consultation_du_conseil", "2027-02-18T10:00:00+01:00", "Paul Exemple, du conseil, a lu les pièces de la reprise."))),
    "titres_claire_mai": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE_PREPARE, debut="2027-05-01", fin="2030-04-30", prepare_le="2027-04-27T10:00:00+02:00"), avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation"), T_PAUL, T_LIN, T_KARIM)),
    "titres_claire_des_mai": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, debut="2027-05-01", fin="2030-04-30"), avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation"), T_PAUL, T_LIN, T_KARIM)),
    "acp_admin_claire_mai": ("get_acps_acp", "200", acp("admin", **{**CHEZ_CLAIRE, "mandat_fin": "2030-04-30", "lu_au": "2027-05-03"}, bce=ECART)),
}

# --- Le lot 4 : ma part et les comptes ---
EXO, AP, CO, RG, MP = (PAR_ROUTE["GET /acps/{acp}/" + c] for c in ("exercices/{exercice}", "appels", "contrats", "regles", "ma-part"))
ENCODER, VALIDER, ANNULER, PAYER, RECEVOIR, BUDGETER, REPRISES = (PAR_ROUTE["POST /acps/{acp}/" + c] for c in (
    "charges", "charges/{charge}/validation", "charges/{charge}/annulation", "charges/{charge}/paiement", "encaissements", "budgets", "reprise"))
# Le contrat et la maquette n'ont pas donné les mêmes identifiants aux lots : ceux de la maquette restent.
MEMES_LOTS = {u(a): u(b) for a, b in (("40", "701"), ("50", "702"), ("51", "703"), ("52", "704"), ("54", "705"), ("55", "706"))}
ID_LOT = {n: x["identifiant"] for n, x in LOTS.items()}


def nos_lots(v):
    if isinstance(v, dict):
        return {k: MEMES_LOTS.get(x, x) if k == "lot" else nos_lots(x) for k, x in v.items()}
    return [nos_lots(x) for x in v] if isinstance(v, list) else v


def soldes(**par_lot):
    return [{"lot": ID_LOT[n], "numero": n, "centimes": par_lot.get(n, 0)} for n in ("A1", "A2", "B1", "B2", "C1", "C2", "G1", "G2")]


def comptes(base, *neufs, retire=(), soldes_de=None, **ecart):
    """Un état des comptes, changé de quelques montants. L'argent et ce à quoi il sert doivent rester égaux."""
    e = copy.deepcopy(base)
    for k, v in ecart.items():
        e[k] = e[k] + v if isinstance(v, int) and k.endswith("_centimes") else v
    e["tresorerie_centimes"] = e["compte_roulement_centimes"] + e["compte_reserve_centimes"] + e["especes_centimes"]
    for n, c in (soldes_de or {}).items():
        next(s for s in e["soldes"] if s["lot"] == ID_LOT[n])["centimes"] = c
    e["mouvements"] = [m for m in e["mouvements"] if m["identifiant"] not in retire] + list(neufs)
    e = {k: v for k, v in e.items() if v is not None}
    du = -sum(s["centimes"] for s in e["soldes"] if s["centimes"] < 0)
    trop = sum(s["centimes"] for s in e["soldes"] if s["centimes"] > 0)
    gauche = e["tresorerie_centimes"] + du + e["autres_creances_centimes"]
    droite = e["roulement_centimes"] + e["reserve_centimes"] + e["dettes_centimes"] + trop
    if gauche != droite:
        raise SystemExit(f"Maquette : comptes inégaux, {gauche} contre {droite} ({ecart})")
    return e


def mouvement(bout, date, centimes, libelle, nature, **plus):
    return {"identifiant": u(bout), "date": date, "fonds": "roulement", "moyen": "virement", "centimes": centimes, "libelle": libelle, "nature": nature, **plus}


REPRISE_OK = nos_lots(ex(REPRISES, "201", "debut_exercice"))
REPRISE_JUILLET = nos_lots(ex(REPRISES, "201", "en_cours_exercice"))
CHAUFFAGE = {"identifiant": u("d41"), "creancier": {"nom": "Chauffage Exemple"}, "centimes": 30000, "fonds": "roulement", "iban": "BE68539007547034", "piece": u("d42"), "etat": "due"}
REPRISE_DETTE = avec(REPRISE_OK, compte_roulement_centimes=327500, dettes_centimes=30000, dettes=[CHAUFFAGE])
REPRISE_CORRIGEE = avec(REPRISE_DETTE, identifiant=u("d43"), remplace=u("43"), compte_roulement_centimes=322500, especes_centimes=5000)
REPRISE_ZERO = {"identifiant": u("d44"), "date": "2027-01-01", **{k: 0 for k in REPRISE_OK if k.endswith("_centimes")}, "soldes": soldes(), "pieces": [u("83")], "manquants": [], "dettes": []}

B27, B28, B_TOIT = (ex(BUDGETER, "201", n) for n in ("ordinaire_2027", "ordinaire_2028", "extraordinaire"))
VOTE27, VOTE_TOIT_B = avec(B27, etat="vote", decision=u("61")), avec(B_TOIT, etat="vote", decision=u("c8"))
B28_BAS = avec(B28, reserve_centimes=54999, reserve_insuffisante=True)
B27_REPERE = avec(B27, sans=("reserve_minimum_exercice",), reserve_minimum_origine="budget_propose")
AVANT_KOPROGO = {"assemblee_le": "2026-12-10", "intitule": "Budget 2027", "piece": u("d45")}
B27_ANTERIEUR = avec(B27, sans=("point",), identifiant=u("d46"), etat="vote", decision_anterieure=AVANT_KOPROGO)
B27_FAUX = avec(B27_ANTERIEUR, identifiant=u("d47"), total_centimes=1100000, lignes=[avec(B27["lignes"][0]), {**B27["lignes"][1], "centimes": 380000}, *B27["lignes"][2:]])
B27_REMPLACE = avec(B27_FAUX, etat="remplace")
B27_BON = avec(B27_ANTERIEUR, remplace=u("d47"), motif="Le nettoyage était mal recopié : 4 800 €, et non 3 800 €.")

E_AVRIL = nos_lots(avec(ex(EXO, nom="en_cours"), sans=("rapports",)))
E_CLOS = nos_lots(ex(EXO, nom="clos_avec_impaye"))
E_TRAVAUX = nos_lots(ex(EXO, nom="travaux_en_cours"))
E_REPRIS = comptes(E_AVRIL, mouvements=[], soldes=REPRISE_OK["soldes"], budgets=[], recettes_centimes=-50400, depenses_centimes=-10001, compte_roulement_centimes=-40399,
                   roulement_centimes=-289999, reserve_centimes=-15000)
E_JANVIER = {**E_REPRIS, "budgets": [B27, B_TOIT]}
E_DETTE = comptes(E_REPRIS, reprise=REPRISE_DETTE, compte_roulement_centimes=30000, dettes_centimes=30000)
E_DETTE_CORRIGEE = comptes(E_DETTE, reprise=REPRISE_CORRIGEE, reprises_remplacees=[avec(REPRISE_DETTE, remplacee_par=u("d43"))], compte_roulement_centimes=-5000, especes_centimes=5000)
E_DETTE_PAYEE = comptes(E_DETTE, mouvement("d48", "2027-01-25", -30000, "Chauffage Exemple, facture de 2026", "paiement_d_une_dette_de_depart", dette_de_depart=u("d41")),
                        reprise={**REPRISE_DETTE, "dettes": [{**CHAUFFAGE, "etat": "payee"}]}, compte_roulement_centimes=-30000, dettes_centimes=-30000, depenses_centimes=30000)
E_VIDE = comptes(E_REPRIS, reprise=REPRISE_ZERO, soldes=soldes(), compte_roulement_centimes=-297500, compte_reserve_centimes=-1200000, roulement_centimes=-300000, roulement_permanent_centimes=-300000, reserve_centimes=-1200000)
E_SANS = avec(E_VIDE, sans=("reprise",))
E_JUILLET = comptes(E_VIDE, reprise=REPRISE_JUILLET, compte_roulement_centimes=340000, compte_reserve_centimes=1230000, roulement_centimes=340000, roulement_permanent_centimes=300000, reserve_centimes=1230000)
P_NETTOYAGE, P_NADIA = E_AVRIL["mouvements"]
E_VOTE = comptes(E_REPRIS, P_NETTOYAGE, budgets=[VOTE27], compte_roulement_centimes=-10001, roulement_centimes=-10001, depenses_centimes=10001)
P_PAUL = mouvement("d51", "2027-04-14", 60000, "Appel d'avril à juin 2027, lot B1", "paiement_d_un_lot", lot="B1", appel=u("d61"), affectations=[
    {"dette": "appel", "appel": u("d61"), "fonds": "roulement", "centimes": 48000}, {"dette": "appel", "appel": u("d61"), "fonds": "reserve", "centimes": 2400}, {"dette": "avance", "fonds": "roulement", "centimes": 9600}])
P_RENDU = mouvement("d52", "2027-04-26", -9600, "Remboursement, lot B1", "remboursement_d_un_avoir", lot="B1", piece=u("f6"), affectations=[{"dette": "avance", "fonds": "roulement", "centimes": -9600}])
E_PAUL = comptes(E_AVRIL, P_PAUL, soldes_de={"B1": 9600}, compte_roulement_centimes=60000, recettes_centimes=60000)
P_RENDU_AUTRE = {**ex(RECEVOIR, "201", "autre_compte"), "affectations": P_RENDU["affectations"]}
P_RENDU_ESPECES = {**P_RENDU, "identifiant": u("da2"), "moyen": "especes"}
E_PAUL_CAISSE = comptes(E_PAUL, compte_roulement_centimes=-20000, especes_centimes=20000)
E_RENDU_AUTRE = comptes(E_PAUL, P_RENDU_AUTRE, soldes_de={"B1": 0}, compte_roulement_centimes=-9600, depenses_centimes=9600)
E_RENDU_ESPECES = comptes(E_PAUL_CAISSE, P_RENDU_ESPECES, soldes_de={"B1": 0}, especes_centimes=-9600, depenses_centimes=9600)
E_RENDU = comptes(E_PAUL, P_RENDU, soldes_de={"B1": 0}, compte_roulement_centimes=-9600, depenses_centimes=9600)
P_FAUX = mouvement("d54", "2027-04-13", 50400, "Virement reçu, lot A2", "paiement_d_un_lot", lot="A2", affectations=[
    {"dette": "appel", "appel": u("19"), "fonds": "roulement", "centimes": 100}, {"dette": "appel", "appel": u("19"), "fonds": "reserve", "centimes": 2400}, {"dette": "avance", "fonds": "roulement", "centimes": 47900}])
P_DEFAIT = avec(P_FAUX, sans=("affectations",), identifiant=u("d55"), date="2027-04-14", centimes=-50400, libelle="Annulation, virement reçu, lot A2", annule=u("d54"), motif="Ce paiement vient de Paul, lot B1.")
P_FAUX_ANNULE = {**P_FAUX, "annule_par": u("d55")}
P_REINSCRIT = mouvement("d56", "2027-04-13", 50400, "Appel d'avril à juin 2027, lot B1", "paiement_d_un_lot", lot="B1", appel=u("d61"), affectations=P_PAUL["affectations"][:2])
E_FAUX = comptes(E_AVRIL, P_FAUX, soldes_de={"A2": 47900}, compte_roulement_centimes=50400, recettes_centimes=50400)
E_DEFAIT = comptes(E_AVRIL, P_FAUX_ANNULE, P_DEFAIT)
E_REFAIT = comptes(E_DEFAIT, P_REINSCRIT, soldes_de={"B1": 0}, compte_roulement_centimes=50400, recettes_centimes=50400)
P_LOYER = ex(RECEVOIR, "201", "loyer")
P_ASSURANCE = mouvement("d57", "2027-04-21", 35000, "Dégât des eaux du hall", "indemnite_assurance", payeur={"nom": "Assurance Exemple"})
P_INTERET = {**mouvement("d58", "2027-04-22", 1234, "Intérêt du compte d'épargne", "interet", payeur={"nom": "Banque Exemple"}), "fonds": "reserve"}
P_VIREMENT = {**mouvement("d59", "2027-04-22", 15000, "Part de réserve, avril à juin", "virement_interne"), "fonds": "reserve", "moyen": "virement_interne"}
E_LOYER = comptes(E_AVRIL, P_LOYER, compte_roulement_centimes=5000, roulement_centimes=5000, recettes_centimes=5000)
E_AUTRES = comptes(E_LOYER, P_ASSURANCE, P_INTERET, compte_roulement_centimes=35000, roulement_centimes=35000, compte_reserve_centimes=1234, reserve_centimes=1234, recettes_centimes=36234)
E_INTERET = comptes(E_LOYER, P_INTERET, compte_reserve_centimes=1234, reserve_centimes=1234, recettes_centimes=1234)
P_FOURNISSEUR = ex(RECEVOIR, "201", "fournisseur_avant_la_reprise")
E_FOURNISSEUR = comptes(E_AVRIL, P_FOURNISSEUR, compte_roulement_centimes=12000, roulement_centimes=12000, recettes_centimes=12000)
E_VIRE = comptes(E_AUTRES, P_VIREMENT, compte_roulement_centimes=-15000, compte_reserve_centimes=15000)
# Facture de 600 € : 17 200 € en banque, puis 16 600 €.
E_600_DUE = comptes(E_CLOS, etat="ouvert", regularisations=None, soldes=soldes(), roulement_centimes=100000)
E_600_AVANT = comptes(E_600_DUE, roulement_centimes=60000, dettes_centimes=-60000)
P_600 = mouvement("d5a", "2027-12-20", -60000, "Entretien technique, décembre", "paiement_d_une_charge", charge=u("d71"), piece=u("d72"), fondement={"nature": "budget", "reference": u("16")})
E_600_PAYEE = comptes(E_600_DUE, P_600, compte_roulement_centimes=-60000, dettes_centimes=-60000, depenses_centimes=60000)
RAPPORT = ex(EXO, nom="clos_avec_impaye")["rapports"][0]
E_A_CLORE = {**E_600_DUE, "rapports": [avec(RAPPORT, depose_le="2028-02-20T18:00:00+01:00")]}
E_CLOS_LU = {**E_CLOS, "rapports": E_A_CLORE["rapports"]}
E_TOIT = comptes(E_TRAVAUX, soldes=soldes())
TOIT = E_TRAVAUX["frais_extraordinaires"][0]
P_TOIT = mouvement("d5b", "2027-09-20", -950000, "Toiture", "paiement_d_une_charge", charge=u("d5"), piece=u("d6"))
E_TOIT_PAYE = comptes(E_TOIT, P_TOIT, compte_roulement_centimes=-950000, roulement_centimes=-950000, depenses_centimes=950000, frais_extraordinaires=[{**TOIT, "valide_centimes": 950000, "reste_centimes": 50000}])
R_TOIT = soldes(A1=8000, A2=8000, B1=8000, B2=8000, C1=7500, C2=7500, G1=1500, G2=1500)
E_TOIT_CLOS = comptes(E_TOIT_PAYE, etat="clos", soldes=R_TOIT, regularisations=R_TOIT, roulement_centimes=-50000, frais_extraordinaires=[{**TOIT, "valide_centimes": 950000, "reste_centimes": 50000, "termine": True}])
# 2028 : l'année d'avant est close, 600 € restent à payer, les avoirs de 2027 sont là.
E_2028 = comptes(E_CLOS, exercice=2028, debut="2028-01-01", fin="2028-12-31", etat="ouvert", regularisations=None, mouvements=[], budgets=[B28], recettes_centimes=-1262500, depenses_centimes=-1040000)
E_2028_NOTE = comptes(E_2028, autres_creances_centimes=50000, roulement_centimes=50000)
P_NOTE = mouvement("d5c", "2028-03-01", 50000, "Note de crédit, assurance de 2027", "paiement_d_une_charge", charge=u("d75"), piece=u("d76"))
E_2028_RECUE = comptes(E_2028_NOTE, P_NOTE, autres_creances_centimes=-50000, compte_roulement_centimes=50000, recettes_centimes=50000)
E_2028_NEUF = comptes(E_600_DUE, exercice=2028, debut="2028-01-01", fin="2028-12-31", mouvements=[], budgets=[], recettes_centimes=-1262500, depenses_centimes=-1040000)
E_ECHU_DU = comptes(E_2028, dettes_centimes=85000, roulement_centimes=-85000)
P_URGENT = mouvement("d5d", "2028-04-02", -85000, "Réparer la chaudière", "paiement_d_une_charge", charge=u("18b"), piece=u("58"))
E_ECHU_PAYE = comptes(E_ECHU_DU, P_URGENT, compte_roulement_centimes=-85000, dettes_centimes=-85000, depenses_centimes=85000)
# Une autre personne avait été inscrite sur A2 par erreur : Ida a payé 529 €.
P_IDA = ex("get_moi_donnees", nom="personne_remplacee")["apres_correction"][0]["paiements"][0]
AVOIR_IDA = {"lot": ID_LOT["A2"], "numero": "A2", "centimes": 52900, "ancien_titulaire": IDA}
E_IDA = comptes(E_AVRIL, P_IDA, retire=(u("42"),), soldes=[*({**s, "centimes": -52900} if s["lot"] == ID_LOT["A2"] else s for s in E_AVRIL["soldes"]), AVOIR_IDA], compte_roulement_centimes=2500, recettes_centimes=2500)
E_IDA_RENDU = comptes(E_IDA, ex(RECEVOIR, "201", "personne_remplacee"), soldes=E_IDA["soldes"][:-1], compte_roulement_centimes=-52900, depenses_centimes=52900)
# La vente du 15 juin : le roulement de Nadia lui est rendu.
E_VENTE = comptes(E_AVRIL, soldes=[*({**s, "centimes": -48000} if s["lot"] == ID_LOT["A2"] else s for s in E_AVRIL["soldes"]), {"lot": ID_LOT["A2"], "numero": "A2", "centimes": 48000, "ancien_titulaire": NADIA}], compte_roulement_centimes=2500, recettes_centimes=2500)
P_VENTE = mouvement("ba", "2027-06-30", -48000, "Remboursement du roulement, lot A2", "remboursement_d_un_avoir", lot="A2", piece=u("be"), titulaire=NADIA)
E_VENTE_RENDU = comptes(E_VENTE, P_VENTE, soldes=E_VENTE["soldes"][:-1], compte_roulement_centimes=-48000, depenses_centimes=48000)


# --- Ce que chacun lit : sans le solde des autres ---
def sans_la_piece(m):
    """Un remboursement, lu par qui ne peut pas rembourser : la pièce existe, elle ne s'ouvre pas."""
    if m["nature"] != "remboursement_d_un_avoir":
        return m
    return {**avec(m, sans=("piece",)), "piece_reservee": True, **({"autre_compte": avec(m["autre_compte"], sans=("demande_ecrite",))} if "autre_compte" in m else {})}


def au_conseil(e):
    return {**e, "mouvements": [sans_la_piece(m) for m in e["mouvements"]]}


def lue_par(e, lot_=None):
    siens = (ID_LOT.get(lot_),)
    pour_tous = [m if m.get("lot") in (None, lot_) else {**{k: v for k, v in sans_la_piece(m).items() if k not in ("lot", "appel", "payeur", "titulaire", "affectations", "motif")}, "libelle": "Paiement d'un copropriétaire" if m["centimes"] > 0 else "Somme rendue à un copropriétaire"}
                 for m in e["mouvements"]]
    pour_tous = [avec(m, sans=("payeur",)) if m["nature"] == "loyer" else m for m in pour_tous]
    plus = {k: [s for s in e[k] if s["lot"] in siens and "ancien_titulaire" not in s] for k in ("soldes", "regularisations") if k in e}
    miens = lambda r: {**r, "soldes": [s for s in r["soldes"] if s["lot"] in siens]}
    rep = {**({"reprise": miens(e["reprise"])} if "reprise" in e else {}), **({"reprises_remplacees": [miens(r) for r in e["reprises_remplacees"]]} if "reprises_remplacees" in e else {})}
    return {**e, "mouvements": pour_tous, **plus, **rep}


# Ce que lit chacun à côté de sa part : le total des lots doit coller à son solde (C16).
def nouveaux_soldes(e, *autres, sauf=("A2",), **ecart):
    return comptes(e, soldes=[s for s in e["soldes"] if s["numero"] not in sauf] + [{"lot": ID_LOT.get(n, i), "numero": n, "centimes": c, **({"ancien_titulaire": q} if q else {})} for n, c, i, q in autres], **ecart)


E_DEPART_PAYE = comptes(E_VOTE, soldes_de={"A2": 0}, compte_roulement_centimes=2500, recettes_centimes=2500)
E_RIEN_PAYE = comptes(E_AVRIL, retire=(u("42"),), soldes_de={"A2": -52900}, compte_roulement_centimes=-50400, recettes_centimes=-50400)
E_BRUNO_PAYE = comptes(E_AVRIL, soldes_de={"A1": 0, "G1": 0}, compte_roulement_centimes=59850, recettes_centimes=59850)
# En juillet, le deuxième appel est parti : le premier est payé par tous, et Paul a 96 € d'avance.
E_ETE = comptes(E_PAUL, soldes=soldes(A1=-50400, A2=-50400, B1=-40800, B2=-50400, C1=-47250, C2=-47250, G1=-9450, G2=-9450), compte_roulement_centimes=216700, recettes_centimes=216700, roulement_centimes=300000, reserve_centimes=15000)
E_DIVISE = nouveaux_soldes(E_ETE, ("A2a", -31500, u("d9e"), None), ("A2b", -18900, u("d9f"), None))
E_JUILLET_CLOS = comptes(E_JUILLET, etat="clos", soldes=soldes(A1=14400, A2=14400, B1=14400, B2=14400, C1=13500, C2=13500, G1=2700, G2=2700), compte_roulement_centimes=50000, roulement_centimes=-40000, recettes_centimes=600000, depenses_centimes=550000)
E_TRAVAUX_PASSES = comptes(E_VENTE_RENDU, soldes_de={"A2": -128000}, compte_roulement_centimes=420000, roulement_centimes=500000, recettes_centimes=420000)
E_CLOS_VENTE = nouveaux_soldes(E_CLOS_LU, ("A2", -438, None, None), ("A2", 16438, None, NADIA))
E_APPRIS = nouveaux_soldes(E_2028, ("A2", -98400, None, None), ("A2", 114400, None, NADIA))
VUS_DE_MA_PART = {
    "nadia_zero": lue_par(E_VIDE, "A2"), "nadia_depart_paye": lue_par(E_DEPART_PAYE, "A2"), "nadia_rien_paye": lue_par(E_RIEN_PAYE, "A2"), "bruno_paye": avec(E_BRUNO_PAYE, soldes=[s for s in E_BRUNO_PAYE["soldes"] if s["numero"] in ("A1", "G1")]),
    "paul_avoir": lue_par(E_PAUL, "B1"), "paul_ete": lue_par(E_ETE, "B1"), "paul_rendu": lue_par(E_RENDU_AUTRE, "B1"), "nadia_faux": lue_par(E_FAUX, "A2"), "nadia_defait": lue_par(E_DEFAIT, "A2"),
    "nadia_juillet": lue_par(E_JUILLET_CLOS, "A2"), "nadia_2028_neuf": lue_par(E_2028_NEUF, "A2"), "ida_entree": lue_par(E_VENTE_RENDU, "A2"), "ida_travaux": lue_par(E_TRAVAUX_PASSES, "A2"), "ida_clos": lue_par(E_CLOS_VENTE, "A2"),
    "ida_appris": lue_par(E_APPRIS, "A2"), "nadia_divise": avec(E_DIVISE, soldes=[s for s in E_DIVISE["soldes"] if s["numero"] in ("A2a", "A2b")]), "nadia_retablie": lue_par(E_IDA, "A2"),
}


# --- Factures ---
F = ex(CH)["elements"][0] if "example" in next(iter(OPS[CH][2]["responses"]["200"]["content"].values())) else ex(ENCODER, "201")


def parts(total, libelle, date, **plus):
    rendu = []
    for n, x in LOTS.items():
        rendu.append((n, x["quotites"], total * x["quotites"] // 1000))
    return [{"lot": n, "libelle": libelle, "date": date, "cle": "quotites", "centimes": c, "calcul": f"{euros(total)} × {q} / 1 000 = {euros(c)}", **plus} for n, q, c in rendu]


def euros(c):
    e, r = divmod(abs(c), 100)
    return ("-" if c < 0 else "") + f"{e:,}".replace(",", " ") + f",{r:02d} €"


def facture(bout, libelle, centimes, date, etat, fournisseur, sans=(), **plus):
    base = avec(F, sans=("contrat", "iban_nouveau", *sans), identifiant=u(bout), libelle=libelle, centimes=centimes, date=date, etat=etat, fournisseur={"nom": fournisseur}, **plus)
    return avec(base, parts=parts(centimes, libelle, date, charge=u(bout), piece=base["piece"], fonds="roulement", nature="ordinaire", **{k: base[k] for k in ("periode_debut", "periode_fin") if k in base}))


def pour_lot(charge, *numeros):
    return {**charge, "parts": [p for p in charge["parts"] if p["lot"] in numeros]}


F_VALIDE, F_PAYEE, F_ANNULEE = avec(F, etat="valide"), avec(F, sans=("iban_nouveau",), etat="payee"), avec(F, etat="annulee")
F_ANNE = facture("d73", "Entretien de la chaudière", 24000, "2027-04-15", "brouillon", "Chauffage Exemple", par_moi=True, periode_debut="2027-04-01", periode_fin="2027-04-30")
F_AUTRE = avec(F, par_moi=False)
F_CHANGE = avec(F, etat="valide", iban="BE43068999999501", iban_change=True)
F_600 = facture("d71", "Entretien technique, décembre", 60000, "2027-12-05", "brouillon", "Technique Exemple", piece=u("d72"), periode_debut="2027-12-01", periode_fin="2027-12-31")
F_SYNDIC = facture("d74", "Frais du syndic, sur pièces", 12000, "2027-04-08", "payee", "Bruno Exemple", concerne_le_syndic=True, periode_debut="2027-01-01", periode_fin="2027-03-31")
F_NOTE = avec(F, sans=("contrat", "iban", "iban_nouveau"), identifiant=u("d77"), etat="brouillon", libelle="Note de crédit, facture de nettoyage", centimes=-10001, date="2027-04-16", corrige=F["identifiant"],
              parts=[{**p, "charge": u("d77"), "libelle": "Note de crédit, facture de nettoyage", "date": "2027-04-16", "centimes": -p["centimes"], "calcul": f"Même part que la facture du 1er février, en sens inverse : {euros(-p['centimes'])}"} for p in F["parts"]])
F_NOTE_2028 = facture("d75", "Note de crédit, assurance de 2027", -50000, "2028-02-20", "valide", "Assurance Exemple", sans=("iban",), exercice=2028, piece=u("d76"), corrige=u("d78"), periode_debut="2027-01-01", periode_fin="2027-12-31")
URGENT_ENCODE = {**REPARATION, "etat": "brouillon", "par_moi": True}

# --- Appels ---
A_NADIA = ex(MP, nom="deuxieme_trimestre")["appels"][0]
COMPTE_NEUF = {"iban": "BE43068999999501", "compte_inscrit_le": "2027-04-15", "echeance": "2027-04-30"}


def appel(bout, numero, reste=None, etat="envoye", **plus):
    q = LOTS[numero]["quotites"]
    c = 1260000 * q // 4000
    r = 60000 * q // 4000
    reste = c if reste is None else reste
    return avec(A_NADIA, **{"identifiant": u(bout), "lot": numero, "centimes": c, "dont_reserve_centimes": r, "etat": etat, "reste_centimes": reste, "reste_reserve_centimes": min(r, reste),
                            "communication": f"+++000/0000/0{bout[-2:].replace('d', '1').replace('e', '2').replace('f', '3').rjust(4, '4')}+++", "calcul": f"(12 000,00 € + 600,00 €) × 3 / 12 × {q} / 1 000 = {euros(c)}", **plus})


A_PAUL, A_OMAR, A_C2 = appel("d61", "B1"), appel("d62", "C1"), ex(AP)["elements"][1]
# L'appel suivant de C2, après la vente d'Ève à Lin : au nom de Marc, titulaire depuis plus longtemps (C5).
A_C2_MARC = avec(A_C2, identifiant=u("b31"), titulaire=MARC, periode_debut="2027-07-01", periode_fin="2027-09-30", echeance="2027-07-15", communication="+++000/0003/14141+++")
TOUS_APPELS = [appel("d60", "A1"), A_NADIA, A_PAUL, appel("d63", "B2"), A_OMAR, A_C2, appel("d64", "G1"), appel("d65", "G2")]
VIEUX_NADIA, VIEUX_OMAR = avec(A_NADIA, etat="renvoye", reste_centimes=0, reste_reserve_centimes=0, annule_centimes=2500, remplace_par=u("d66")), avec(A_OMAR, etat="renvoye", reste_centimes=0, reste_reserve_centimes=0, annule_centimes=47250, remplace_par=u("d67"))
NEUF_NADIA = {**avec(A_NADIA, etat="envoye", centimes=2500, dont_reserve_centimes=2400, reste_centimes=2500, remplace=A_NADIA["identifiant"], identifiant=u("d66"), communication="+++000/0000/04747+++", calcul="Ce qui restait dû sur l'appel d'avril à juin : 25,00 €"), **COMPTE_NEUF}
NEUF_OMAR = {**avec(A_OMAR, remplace=A_OMAR["identifiant"], identifiant=u("d67"), communication="+++000/0000/04848+++"), **COMPTE_NEUF}
PAYES = [avec(x, etat="solde", reste_centimes=0, reste_reserve_centimes=0) for x in TOUS_APPELS if x["lot"] not in ("A2", "C1")]

# --- Contrats et règles ---
CONTRAT_N = ex(CO)["elements"][0]
CONTRAT_LIE = avec(CONTRAT_N, sans=("devis", "motif_devis_unique", "cahier_des_charges"), identifiant=u("d81"), objet="Entretien du jardin", prestataire={"nom": "Jardin Exemple"}, montant_centimes=90000, lie_au_syndic=True, regulier=False, alertes=[])
CONTRAT_FAUX = avec(CONTRAT_N, remplace_par=u("d82"))
CONTRAT_BON = avec(CONTRAT_N, identifiant=u("d82"), montant_centimes=460000, remplace=CONTRAT_N["identifiant"], motif="Le montant était mal recopié : 4 600 €.")
CONTRAT_NOTE = avec(CONTRAT_N, evaluation={"avis": "satisfaisant", "commentaire": "Travail soigné, horaires tenus."})
REGLE = nos_lots(ex(RG)["elements"][0])


def regle_neuve(inscrits, utiles):
    return avec(REGLE, identifiant=u("d83"), effet=inscrits[:10], comptes={**REGLE["comptes"], "roulement_iban": "BE43068999999501", "piece": u("d84"), "inscrits_le": inscrits, "utilisables_le": utiles})


# --- Ma part, pour chacun ---
def ma_part(lots_, appels=(), paiements=(), parts_=(), depart=0, **plus):
    p = {"lots": lots_, "depart_centimes": depart, "depart_le": "2027-01-01", "depart_pieces": [u("83")], "solde_centimes": 0, "appels": list(appels), "paiements": list(paiements), "parts": list(parts_), **plus}
    return {**p, "solde_centimes": solde_de(p)}


def solde_de(p):
    return (p["depart_centimes"] - sum(a["centimes"] - a.get("annule_centimes", 0) for a in p["appels"]) + sum(m["centimes"] for m in p["paiements"]) + p.get("roulement_rendu_centimes", 0)
            - sum(e["centimes"] for e in p.get("entrees", ())) + p.get("regularisation_centimes", 0))


SANS_APPEL = ex(MP, nom="avant_tout_appel")["sommes_sans_appel"]
A_NADIA_SEUL = avec(A_NADIA, etat="envoye", reste_centimes=50400, sommes_a_part=SANS_APPEL)
P_DEPART = mouvement("d9b", "2027-04-12", 2500, "Solde de départ, lot A2", "paiement_d_un_lot", lot="A2", affectations=[{"dette": "solde_de_depart", "fonds": "roulement", "centimes": 2500}])


def part_de(charge, numero):
    return next(p for p in charge["parts"] if p["lot"] == numero)


M_NADIA = ex(MP, nom="deuxieme_trimestre")
SOLDE = {"etat": "solde", "reste_centimes": 0, "reste_reserve_centimes": 0}
A_PAUL_ETE = appel("d68", "B1", 40800, "partiel", periode_debut="2027-07-01", periode_fin="2027-09-30", echeance="2027-07-15")
P_PAUL_ETE = {**P_PAUL, "affectations": [*P_PAUL["affectations"][:2], {"dette": "appel", "appel": u("d68"), "fonds": "roulement", "centimes": 9600}]}
SORTIE = ex(MP, nom="vendeur_apres_cloture")["sorties"][0]
M_VENDEUR = ex(MP, nom="vendeur_apres_cloture")
AN_NADIA = [avec(appel(b, "A2", 0, "solde"), periode_debut=d, periode_fin=f) for b, d, f in (("d91", "2027-07-01", "2027-12-31"),)]
F_ANNEE = ex(MP, nom="vendeur_acte_appris")["parts"][0]
NOTE_80 = {"lot": "A2", "charge": u("d75"), "libelle": "Note de crédit, assurance de 2027", "date": "2028-02-20", "periode_debut": "2027-01-01", "periode_fin": "2027-12-31", "cle": "quotites", "centimes": -8000,
           "calcul": "-500,00 € × 160 / 1 000 = -80,00 €", "piece": u("d76"), "fonds": "roulement", "nature": "ordinaire"}
A_2028 = appel("d92", "A2", 0, "solde", periode_debut="2028-01-01", periode_fin="2028-12-31", centimes=201600, dont_reserve_centimes=9600, echeance="2028-01-15", calcul="(12 000,00 € + 600,00 €) × 12 / 12 × 160 / 1 000 = 2 016,00 €")
P_2028 = mouvement("d93", "2028-01-12", 201600, "Appel de l'année 2028, lot A2", "paiement_d_un_lot", lot="A2", appel=u("d92"), affectations=[{"dette": "appel", "appel": u("d92"), "fonds": "roulement", "centimes": 192000}, {"dette": "appel", "appel": u("d92"), "fonds": "reserve", "centimes": 9600}])
A_JUILLET = appel("d94", "A2", 0, "solde", periode_debut="2027-07-01", periode_fin="2027-12-31", centimes=100800, dont_reserve_centimes=4800, echeance="2027-07-15", calcul="(12 000,00 € + 600,00 €) × 6 / 12 × 160 / 1 000 = 1 008,00 €")
P_JUILLET = mouvement("d95", "2027-07-12", 100800, "Appel de juillet à décembre 2027, lot A2", "paiement_d_un_lot", lot="A2", appel=u("d94"), affectations=[{"dette": "appel", "appel": u("d94"), "fonds": "roulement", "centimes": 96000}, {"dette": "appel", "appel": u("d94"), "fonds": "reserve", "centimes": 4800}])
PART_JUILLET = {**NOTE_80, "charge": u("d96"), "libelle": "Charges de juillet à décembre 2027, réunies pour l'exemple", "date": "2027-12-31", "periode_debut": "2027-07-01", "centimes": 88000, "calcul": "5 500,00 € × 160 / 1 000 = 880,00 €", "piece": u("d97")}
A_TOIT = ex(MP, nom="vendeur_travaux")["appels"][0]
P_TOIT_NADIA = ex(MP, nom="vendeur_travaux")["paiements"][0]
PART_TOIT = {**ex(MP, nom="vendeur_travaux")["parts"][0], "calcul": "9 500,00 € × 160 / 1 000 = 1 520,00 €"}
P_IDA_ENTREE = ex(MP, nom="acheteur_appel_passe")["entrees"][0]
DIVISES = [appel("d98", "A2", periode_debut="2027-07-01", periode_fin="2027-09-30", echeance="2027-07-15", lot="A2a", centimes=31500, dont_reserve_centimes=1500, reste_centimes=31500, reste_reserve_centimes=1500, calcul="(12 000,00 € + 600,00 €) × 3 / 12 × 100 / 1 000 = 315,00 €"),
           appel("d99", "A2", periode_debut="2027-07-01", periode_fin="2027-09-30", echeance="2027-07-15", lot="A2b", centimes=18900, dont_reserve_centimes=900, reste_centimes=18900, reste_reserve_centimes=900, calcul="(12 000,00 € + 600,00 €) × 3 / 12 × 60 / 1 000 = 189,00 €")]
MA_PART = {
    "vide": ma_part(["A2"]), "vide_autre": ma_part(["C2"]), "paul_mars": ma_part(["B1"], parts_=[part_de(F_PAYEE, "B1")]), "bruno_mars": ma_part(["A1", "G1"], parts_=[part_de(F_PAYEE, "A1"), part_de(F_PAYEE, "G1")]),
    "nadia_depart": ma_part(["A2"], depart=-2500, sommes_sans_appel=SANS_APPEL), "nadia_depart_paye": ma_part(["A2"], [], [P_DEPART], [part_de(F_PAYEE, "A2")], -2500),
    "nadia_faux": {**M_NADIA, "appels": [{**A_NADIA, **SOLDE}], "paiements": [P_NADIA, P_FAUX], "solde_centimes": 47900},
    "nadia_defait": {**M_NADIA, "paiements": [P_NADIA, P_FAUX_ANNULE, P_DEFAIT]},
    "nadia_renvoi": ma_part(["A2"], [VIEUX_NADIA, NEUF_NADIA], [P_NADIA], M_NADIA["parts"], -2500),
    "nadia_note": {**M_NADIA, "parts": [part_de(F_PAYEE, "A2"), part_de(F_NOTE, "A2")]},
    "nadia_toit": ma_part(["A2"], [avec(A_TOIT, sans=("titulaire",))], [avec(P_TOIT_NADIA, sans=("titulaire",))], [PART_TOIT], -2500, regularisation_centimes=8000, ecarts=ex(MP, nom="vendeur_travaux")["ecarts"]),
    "nadia_juillet": {**ma_part(["A2"], [A_JUILLET], [P_JUILLET], [PART_JUILLET], regularisation_centimes=14400, ecarts=[
        {"exercice": 2027, "lot": "A2", "nature": "ordinaire", "centimes": 8000, "calcul": "960,00 € appelés hors réserve - 880,00 € de charges = 80,00 €"},
        {"exercice": 2027, "lot": "A2", "nature": "avant_reprise", "centimes": 6400, "calcul": "(3 400,00 € - 3 000,00 €) × 160 / 1 000 = 64,00 €"}]), "depart_le": "2027-07-01"},
    "nadia_2028": {**ma_part(["A2"], [A_2028], [P_2028], [NOTE_80], 0), "depart_le": "2028-01-01"},
    "nadia_note_tardive": {**M_VENDEUR, "parts": [*M_VENDEUR["parts"], NOTE_80], "ecarts": [*M_VENDEUR["ecarts"], {"exercice": 2028, "lot": "A2", "nature": "ordinaire", "centimes": 8000, "calcul": "0,00 € appelé + 80,00 € rendus par l'assurance = 80,00 €"}],
                           "regularisation_centimes": 24438, "solde_centimes": 24438},
    "nadia_divise": ma_part(["A2a", "A2b"], [{**A_NADIA, **SOLDE}, *DIVISES], [P_NADIA, mouvement("d9a", "2027-05-10", 2500, "Solde de l'appel d'avril à juin 2027, lot A2", "paiement_d_un_lot", lot="A2", appel=u("19"), affectations=[
        {"dette": "appel", "appel": u("19"), "fonds": "roulement", "centimes": 100}, {"dette": "appel", "appel": u("19"), "fonds": "reserve", "centimes": 2400}])], M_NADIA["parts"], -2500),
    "nadia_sans_paiement": ma_part(["A2"], [A_NADIA_SEUL], [], M_NADIA["parts"], -2500, sommes_sans_appel=SANS_APPEL),
    "nadia_vendue": {**ma_part(["A2"], [], [avec(P_DEPART, titulaire=NADIA), sans_la_piece(P_VENTE)], [], -2500, roulement_rendu_centimes=48000, sorties=[SORTIE], arrete_le="2027-06-15")},
    "ida_entree": ma_part(["A2"], [], [], [], entrees=[avec(P_IDA_ENTREE, sans=("procurations",))], depart_le="2027-06-15", depart_pieces=[]),
    "paul_avoir": ma_part(["B1"], [{**A_PAUL, **SOLDE}], [P_PAUL], [part_de(F_PAYEE, "B1")]),
    "paul_ete": ma_part(["B1"], [{**A_PAUL, **SOLDE}, A_PAUL_ETE], [P_PAUL_ETE], [part_de(F_PAYEE, "B1")]),
    "paul_rendu": ma_part(["B1"], [{**A_PAUL, **SOLDE}], [P_PAUL, P_RENDU_AUTRE], [part_de(F_PAYEE, "B1")]),
    "bruno": ma_part(["A1", "G1"], [{**appel("d60", "A1"), **SOLDE}, {**appel("d64", "G1"), **SOLDE}], [mouvement("d9c", "2027-04-10", 59850, "Appels d'avril à juin 2027, lots A1 et G1", "paiement_d_un_lot", lot="A1", appel=u("d60"), affectations=[
        {"dette": "appel", "appel": u("d60"), "fonds": "roulement", "centimes": 48000}, {"dette": "appel", "appel": u("d60"), "fonds": "reserve", "centimes": 2400}, {"dette": "appel", "appel": u("d64"), "fonds": "roulement", "centimes": 9000}, {"dette": "appel", "appel": u("d64"), "fonds": "reserve", "centimes": 450}])],
        [part_de(F_PAYEE, "A1"), part_de(F_PAYEE, "G1")]),
    "c2": ma_part(["C2"], [A_C2], [], [part_de(F_PAYEE, "C2")]),
    "omar_renvoi": ma_part(["C1"], [VIEUX_OMAR, NEUF_OMAR], [], [part_de(F_PAYEE, "C1")]),
}

# --- Les vues de l'ACP, à chaque moment ---
EN_2028 = {"lu_au": "2028-02-25", "exercice": 2028, "exercices_a_clore": [2027]}
APRES_CLOTURE = {"lu_au": "2028-03-20", "exercice": 2028}

# Une assemblée préparée après une autre rejoint la liste, et la liste suit chacune de ses étapes.
for _une, _avant, _requetes in (
        *((f"as_seconde{x}", [SITUATIONS["as_manque"][2]], ()) for x in ("_prep", "", "_ouverte")),
        *((f"as_paul_{x}", [CLOSE], ()) for x in ("vide", "prep", "convoquee", "ouverte", "lin", "votee", "pv", "transmise")),
        *((f"as_nadia_{x}", [], [{**REQUETE, "etat": "convoquee"}]) for x in ("convoquee", "ouverte", "votee", "pv", "transmise"))):
    SITUATIONS["liste_" + _une] = (AS, "200", liste_as(SITUATIONS[_une][2], *_avant, requetes=_requetes))


SITUATIONS.update({
    **{f"acp_{nom}_{quand}": ("get_acps_acp", "200", acp(r, *p, **plus)) for nom, r, p in (("syndic", "syndic", ()), ("copro", "copro", ()), ("conseil", "conseil", ()), ("commissaire", "commissaire", ()), ("comptable", "comptable", ("encoder",)), ("delegue", "delegue", ("encoder", "lire_comptes")))
       for quand, plus in (("fin_avril", {"lu_au": "2027-04-28"}), ("mai", {"lu_au": "2027-05-05"}), ("en_2028", EN_2028), ("apres_cloture", APRES_CLOTURE))
       if (nom, quand) not in (("conseil", "en_2028"), ("conseil", "apres_cloture"), ("comptable", "en_2028"), ("comptable", "apres_cloture"), ("delegue", "en_2028"), ("delegue", "apres_cloture"), ("commissaire", "fin_avril"), ("copro", "en_2028"), ("commissaire", "apres_cloture"), *((x, "mai") for x in ("commissaire", "comptable", "delegue")))},
    **{f"acp_{nom}_annule": ("get_acps_acp", "200", (lambda a: {**a, "droits": [*a["droits"], ANNULER]})(acp(r, *p, lu_au="2027-04-28"))) for nom, r, p in (("comptable", "comptable", ("encoder",)), ("delegue", "delegue", ("encoder", "lire_comptes")))},
    "acp_syndic_mars_3": ("get_acps_acp", "200", acp("syndic", lu_au="2027-03-03")),
    "acp_claire_juin": ("get_acps_acp", "200", acp("syndic", **{**CHEZ_CLAIRE, "lu_au": "2027-06-28"}, bce=A_JOUR)),
    "acp_comptable_claire": ("get_acps_acp", "200", acp("comptable", "encoder", **{**CHEZ_CLAIRE, "lu_au": "2027-04-28"}, bce=A_JOUR)),
    "acp_copro_juillet": ("get_acps_acp", "200", acp("copro", **{**CHEZ_CLAIRE, "lu_au": "2027-07-02"}, bce=A_JOUR)),
    "acp_urgence": ("get_acps_acp", "200", (lambda a: {**a, "droits": [*a["droits"], VALIDER, PAYER]})(SITUATIONS["acp_syndic_echu"][2])),
    "moi_lin_2028": ("get_moi", "200", moi(LIN, "Lin Exemple", avec(T_LIN, fin="2028-03-31"))),
    "moi_marc": ("get_moi", "200", moi(MARC, "Marc Exemple", titre("d9d", MARC, "Marc Exemple", "coproprietaire", "2015-06-01"))),
    "moi_omar": ("get_moi", "200", moi(OMAR, "Omar Exemple", titre("da1", OMAR, "Omar Exemple", "coproprietaire", "2015-06-01"))),
    "lots_omar": (L, "200", lots(siens=("C1",))),
    "moi_ida_aucun": ("get_moi", "200", moi(IDA, "Ida Exemple")),
    "lots_divises": (L, "200", page(*[x for x in lots(siens=("A2",))["elements"] if x["numero"] != "A2"], lot("d9e", "A2a", 100, T_NADIA_A2), lot("d9f", "A2b", 60, T_NADIA_A2))),
    **{f"comptes_{n}": (EXO, "200", v) for n, v in {
        "sans_reprise": E_SANS, "zero": E_VIDE, "repris": E_REPRIS, "janvier": E_JANVIER, "dette": E_DETTE, "dette_corrigee": E_DETTE_CORRIGEE, "nadia_depart_corrige": lue_par(E_DETTE_CORRIGEE, "A2"), "dette_payee": E_DETTE_PAYEE, "juillet": E_JUILLET,
        "budget_faux": {**E_REPRIS, "budgets": [B27_FAUX]}, "budget_anterieur": {**E_REPRIS, "budgets": [B27_ANTERIEUR]}, "budget_corrige": {**E_REPRIS, "budgets": [B27_BON, B27_REMPLACE]}, "budget_repere": {**E_REPRIS, "budgets": [B27_REPERE]},
        "avril": E_AVRIL, "vote": E_VOTE,
        "paul": E_PAUL, "rendu": E_RENDU, "rendu_autre": E_RENDU_AUTRE, "rendu_especes": E_RENDU_ESPECES, "paul_caisse": E_PAUL_CAISSE, "rendu_conseil": au_conseil(E_RENDU_AUTRE), "nadia_rendu": lue_par(E_RENDU_AUTRE, "A2"), "interet": E_INTERET, "fournisseur": E_FOURNISSEUR, "faux": E_FAUX, "defait": E_DEFAIT, "refait": E_REFAIT, "loyer": E_LOYER, "autres": E_AUTRES, "vire": E_VIRE,
        "600_avant": E_600_AVANT, "600_due": E_600_DUE, "600_payee": E_600_PAYEE, "a_clore": E_A_CLORE, "clos": E_CLOS_LU, "toit": {**E_TOIT, "budgets": [VOTE_TOIT_B]}, "toit_clos": {**E_TOIT_CLOS, "budgets": [VOTE_TOIT_B]},
        "2028": E_2028, "2028_neuf": E_2028_NEUF, "2028_budget": {**E_2028_NEUF, "budgets": [B28]}, "2028_bas": {**E_2028_NEUF, "budgets": [B28_BAS]}, "2028_note": E_2028_NOTE, "2028_recue": E_2028_RECUE, "echu_du": E_ECHU_DU, "echu_paye": E_ECHU_PAYE,
        "ida": E_IDA, "ida_rendu": E_IDA_RENDU, "vente": E_VENTE, "vente_rendue": E_VENTE_RENDU,
        "sans_rapport": {**E_600_DUE, "rapports": []}, "nadia_avril": lue_par(E_AVRIL, "A2"), "autres_avril": lue_par(E_AVRIL), "nadia_vote": lue_par(E_VOTE, "A2"), "autres_vote": lue_par(E_VOTE), "paul_faux": lue_par(E_REFAIT, "B1"), "nadia_clos": lue_par(E_CLOS_LU, "A2"), "nadia_2028": lue_par(E_2028, "A2"), "nadia_echu": lue_par(E_ECHU_PAYE, "A2"),
        "nadia_toit": lue_par({**E_TOIT_CLOS, "budgets": [VOTE_TOIT_B]}, "A2"), **VUS_DE_MA_PART}.items()},
    **{f"ma_part_{n}": (MP, "200", v) for n, v in MA_PART.items()},
    "charges_nettoyage": (CH, "200", page(F)), "charges_validee": (CH, "200", page(F_VALIDE)), "charges_payee": (CH, "200", page(F_PAYEE)), "charges_annulee": (CH, "200", page(F_ANNULEE)), "charges_change": (CH, "200", page(F_CHANGE)),
    "charges_avril": (CH, "200", page(F_SYNDIC, F_PAYEE)), "charges_karim": (CH, "200", page(F_ANNE, F_AUTRE)), "charges_karim_sans": (CH, "200", page(F_AUTRE, avec(F_ANNE, etat="annulee"))), "charges_nadia_mars": (CH, "200", page(pour_lot(F_PAYEE, "A2"))), "charges_nadia": (CH, "200", page(pour_lot(F_SYNDIC, "A2"), pour_lot(F_PAYEE, "A2"))),
    "charges_600": (CH, "200", page(F_600)), "charges_600_due": (CH, "200", page(avec(F_600, etat="valide"))), "charges_600_payee": (CH, "200", page(avec(F_600, etat="payee"))),
    "charges_note": (CH, "200", page(F_NOTE, F_PAYEE)), "charges_2028_note": (CH, "200", page(F_NOTE_2028)), "charges_2028_recue": (CH, "200", page(avec(F_NOTE_2028, etat="payee"))),
    "charges_urgente_brouillon": (CH, "200", page(URGENT_ENCODE)), "charges_urgente_due": (CH, "200", page(avec(URGENT_ENCODE, etat="valide"))),
    "charge_anne": (ENCODER, "201", F_ANNE), "charge_note": (ENCODER, "201", F_NOTE),
    "paye_600": (PAYER, "201", P_600), "paye_dette": (PAYER, "201", E_DETTE_PAYEE["mouvements"][-1]), "paye_urgent": (PAYER, "201", P_URGENT), "paye_note": (PAYER, "201", P_NOTE),
    "appels_aucun": (AP, "200", page()), "appels_nadia": (AP, "200", page(A_NADIA)), "appels_nadia_a_part": (AP, "200", page(A_NADIA_SEUL)), "appels_partis": (AP, "200", page(*(avec(a, etat="envoye", reste_centimes=a["centimes"], reste_reserve_centimes=a["dont_reserve_centimes"]) for a in TOUS_APPELS))), "appels_c2": (AP, "200", page(A_C2)), "appels_c2_marc": (AP, "200", page(A_C2_MARC)),
    "appels_vieux": (AP, "200", page(A_NADIA, A_OMAR, *PAYES)), "appels_renvoyes": (AP, "200", page(NEUF_NADIA, NEUF_OMAR, VIEUX_NADIA, VIEUX_OMAR, *PAYES)), "appels_nadia_renvoi": (AP, "200", page(NEUF_NADIA, VIEUX_NADIA)),
    "appels_ida": (AP, "200", page(ex(MP, nom="acheteur_appel_passe")["appels"][0])),
    "recu_paul": (RECEVOIR, "201", P_PAUL), "recu_refait": (RECEVOIR, "201", P_REINSCRIT), "recu_assurance": (RECEVOIR, "201", P_ASSURANCE), "recu_virement": (RECEVOIR, "201", P_VIREMENT), "recu_rendu": (RECEVOIR, "201", P_RENDU), "recu_rendu_especes": (RECEVOIR, "201", P_RENDU_ESPECES), "recu_interet": (RECEVOIR, "201", P_INTERET), "recu_vente": (RECEVOIR, "201", P_VENTE),
    "recu_double": (RECEVOIR, "201", {**P_NADIA, "identifiant": u("d5e"), "doublon_de": P_NADIA["identifiant"]}),
    "budget_bas": (BUDGETER, "201", B28_BAS), "budget_repere": (BUDGETER, "201", B27_REPERE), "budget_anterieur": (BUDGETER, "201", B27_ANTERIEUR), "budget_bon": (BUDGETER, "201", B27_BON),
    "reprise_dette": (REPRISES, "201", REPRISE_DETTE), "reprise_corrigee": (REPRISES, "201", REPRISE_CORRIGEE), "reprise_zero": (REPRISES, "201", REPRISE_ZERO),
    "contrats_aucun": (CO, "200", page()), "contrats_corriges": (CO, "200", page(CONTRAT_BON, CONTRAT_FAUX)), "contrats_evalues": (CO, "200", page(CONTRAT_NOTE)), "contrats_lie": (CO, "200", page(CONTRAT_LIE, CONTRAT_N)),
    "regles_aucune": (RG, "200", page()), "regles_une": (RG, "200", page(REGLE)), "regles_mars": (RG, "200", page(regle_neuve("2027-03-03T10:00:00+01:00", "2027-03-10"), REGLE)),
    "regles_attente": (RG, "200", page(regle_neuve("2027-04-25T10:00:00+02:00", "2027-05-02"), REGLE)), "regles_avril": (RG, "200", page(regle_neuve("2027-04-15T10:00:00+02:00", "2027-04-22"), REGLE)),
    **{f"annonces_{n}": ("get_acps_acp_annonces", "200", page(annonce(nat, le, t, jusqu_au=j))) for n, nat, le, t, j in (
        ("appel", "appel", "2027-04-01T09:00:00+02:00", "Un appel de 504,00 € est parti pour le lot A2. À payer avant le 15 avril 2027.", "2027-04-15"),
        ("compte", "compte_de_l_acp", "2027-03-03T10:00:00+01:00", "L'ACP change de compte bancaire. Le nouveau servira à partir du 10 mars 2027. D'ici là, rien ne change. Si vous avez un doute, demandez le document de la banque au syndic ou au conseil.", "2027-03-10"),
        ("budget_repris", "decision_anterieure", "2027-01-20T10:00:00+01:00", "Le syndic a inscrit le budget ordinaire 2027, voté le 10 décembre 2026, avant KoproGo. Le PV est joint. S'il est faux, dites-le au syndic et au conseil.", None),
        ("budget_corrige", "budget_corrige", "2027-01-21T10:00:00+01:00", "Le budget ordinaire 2027 a été corrigé. Motif : le nettoyage était mal recopié.", None),
        ("urgente", "depense_urgente", "2028-04-02T10:00:00+02:00", "Une dépense urgente de 850,00 € a été validée après la fin du mandat. Motif : l'immeuble n'a plus de chauffage.", None),
        ("corrige", "paiement_contre_passe", "2027-04-14T10:00:00+02:00", "Un paiement de 504,00 € inscrit à votre nom a été annulé. Le motif se lit dans vos comptes.", None),
        ("rendu_origine", "avoir_rendu", "2027-04-26T10:00:00+02:00", "Le syndic a inscrit le 26 avril 2027 que votre avoir vous est rendu, sur le compte d'où l'argent est venu. Si vous ne le recevez pas, prévenez le syndic et le conseil.", None),
        ("rendu_especes", "avoir_rendu", "2027-04-26T10:00:00+02:00", "Le syndic a inscrit le 26 avril 2027 que votre avoir vous est rendu en espèces. Si vous ne l'avez pas reçu, prévenez le syndic et le conseil.", None),
        ("vendeur", "titre_clos", "2027-06-18T10:00:00+02:00", "Vous n'êtes plus titulaire du lot A2 depuis le 15 juin 2027. Votre décompte reste à lire.", None))},
    "annonces_rendu_autre": ("get_acps_acp_annonces", "200", page(ANNONCES["avoir_rendu"])),
})
for _nom, _p in [(n, v) for n, (op, _, v) in SITUATIONS.items() if op == MP]:
    if _p["solde_centimes"] != solde_de(_p):
        raise SystemExit(f"Maquette : le solde de {_nom} vaut {_p['solde_centimes']}, ses lignes font {solde_de(_p)}")
    _reste = sum(x["reste_centimes"] for k in ("appels", "entrees", "sommes_sans_appel") for x in _p.get(k, ()))
    if _reste and _reste != -_p["solde_centimes"] or not _reste and _p["solde_centimes"] < 0:
        raise SystemExit(f"Maquette : {_nom} doit {-_p['solde_centimes']}, l'écran dit comment payer {_reste}")


# --- Lot 5 : le dossier, la passation, la preuve, les annonces à poster, mes données ---
LIRE_PIECES, DEPOSER, PASSER, REMETTRE, PROUVER, ANNONCER, MES_DONNEES = (
    "get_acps_acp_pieces", "post_acps_acp_pieces", "get_acps_acp_passations_passation", "post_acps_acp_passations_passation_remise",
    "get_acps_acp_preuve", "get_acps_acp_annonces", "get_moi_donnees")
PIECE = ex(DEPOSER, "201")
LA_PASSATION = u("28")


def piece(bout, nature, nom, jour, octets, **plus):
    return avec(PIECE, identifiant=u(bout), nature=nature, nom=nom, octets=octets, deposee_le=jour + "T10:00:00+0" + ("2" if "03-28" <= jour[5:] < "10-31" else "1") + ":00", **plus)


P_STATUTS = piece("72", "statuts", "statuts-2015.pdf", "2026-12-28", 2400000)
P_ROI = piece("57", "reglement_ordre_interieur", "reglement-ordre-interieur.pdf", "2027-01-05", 640000)
P_PV26 = piece("82", "proces_verbal", "proces-verbal-2026-03-15.pdf", "2026-12-28", 310000)
P_PV27 = piece("25", "proces_verbal", "proces-verbal-2027-03-12.pdf", "2027-03-15", 480000)
P_CONTRAT = piece("73", "contrat", "contrat-nettoyage.pdf", "2027-01-06", 220000)
P_FACTURE = piece("e19", "facture", "facture-nettoyage-janvier.pdf", "2027-02-02", 88000)
P_RELEVE = piece("83", "releve_bancaire", "releve-janvier.pdf", "2027-02-03", 96000)
P_RELEVE_2 = piece("e83", "releve_bancaire", "releve-fevrier.pdf", "2027-03-02", 97000)
P_ASSURANCE = piece("88", "assurance", "attestation-assurance-immeuble.pdf", "2027-01-05", 150000)
P_DEVIS = piece("20", "devis", "devis-toiture.pdf", "2027-02-10", 120400)
P_CONTROLE = piece("e20", "rapport_de_controle", "rapport-de-controle-2026.pdf", "2027-02-26", 260000, deposee_par={**cite(LIN, "Lin"), "titre": "commissaire_aux_comptes"})
P_ACCORD = piece("e21", "accord_courriel", "accord-courriel.pdf", "2027-01-09", 74000, visibilite="privee", deposee_par={**cite(NADIA, "Nadia"), "titre": "coproprietaire"}, lisible_par=[cite(NADIA, "Nadia"), cite(BRUNO, "Bruno")])
P_AVOCAT = piece("e22", "correspondance_avocat", "lettre-avocat.pdf", "2027-05-03", 132000, visibilite="privee", litige=u("15"), lisible_par=[cite(BRUNO, "Bruno"), cite(PAUL, "Paul")])
P_RETIREE = piece("e23", "facture", "pièce retirée", "2027-03-12", 91000, retiree_le="2027-04-12T10:15:00+02:00")
# Dans le contrat, Claire, syndic en mai, la dépose. Ici, Bruno l'a déposée pendant son mandat : Claire la retrouve ensuite.
P_REMBOURSEMENT = avec(ex(LIRE_PIECES, nom="remboursement")["elements"][0], deposee_le="2027-03-16T10:30:00+01:00", deposee_par={**cite(BRUNO, "Bruno"), "titre": "syndic"},
                       lisible_par=[cite(BRUNO, "Bruno"), cite(PAUL, "Paul")])
P_SINISTRE = piece("e24", "sinistre", "declaration-sinistre.pdf", "2027-04-05", 180000)
GESTION = [P_RELEVE_2, P_DEVIS, P_RELEVE, P_FACTURE, P_CONTRAT, P_ROI, P_ASSURANCE, P_STATUTS, P_PV26]
A_CLAIRE = dict(syndic=T_CLAIRE["identifiant"], nom_syndic="Claire Exemple", mandat_fin="2030-03-31", bce=A_JOUR, passation=LA_PASSATION)

PASSEE = ex(PASSER, nom="ouverte")


def passation(vides=("sinistres", "litiges"), expliques=None, **plus):
    """Les douze éléments, dont ceux qui manquent. « manquants » suit, comme le serveur le rendrait."""
    expliques = expliques or {}
    elements = [{"element": e["element"], "pieces": [] if e["element"] in vides or e["element"] in expliques else e["pieces"],
                 **({"explication": expliques[e["element"]]} if e["element"] in expliques else {})} for e in PASSEE["elements"]]
    return avec(PASSEE, elements=elements, manquants=[e["element"] for e in elements if not e["pieces"] and "explication" not in e], **plus)


def vue_passation(role, lu_au="2027-04-05", **plus):
    a = acp(role, **{**A_CLAIRE, "lu_au": lu_au, **plus})
    return {**a, "droits": [*a["droits"], PASSER]}


def donnees(situation, adresse, telephone=None, courriel=None, consultations=(), **plus):
    m = SITUATIONS[situation][2]
    nom = m["nom"].split()[0].lower().replace("è", "e")
    return (MES_DONNEES, "200", {"personne": m["personne"], "nom": m["nom"], "titres": m["titres"], "consultations": list(consultations),
                                 "coordonnees": {"adresse": adresse, "courriel": courriel or nom + "@exemple.invalid", **({"telephone": telephone} if telephone else {})}, **plus})


LUE_PAR_PAUL = ex(MES_DONNEES, nom="nadia")["consultations"]
TILLEULS = "Rue des Tilleuls 1, 1000 Bruxelles"
JAMAIS_RECU = "Le syndic d'avant ne m'a remis aucun dossier de sinistre."
SORTANT = ["get_acps_acp", PASSER, REMETTRE, DEPOSER, "get_acps_acp_pieces_piece"]
ANNONCE_PV = annonce("proces_verbal", "2027-03-15T10:00:00+01:00", "Le procès-verbal de l'assemblée du 12 mars 2027 est à lire.")
ANNONCE_OMAR = ANNONCES["courriel_modifie"]
ANNONCE_NOM = annonce("nom_corrige", "2027-04-12T10:15:00+02:00", "Le nom d'Omar Exemple a été corrigé sur sa fiche le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Ses titres et ses lots ne changent pas. Les actes déjà validés gardent le nom d'alors. Si cela vous surprend, demandez-lui, autrement que par KoproGo.")
RETIREE_LUE = "Le contenu d'une pièce (facture, déposée le 12 mars 2027) a été effacé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. L'acte qui la cite reste valable. Si cela vous surprend, demandez au syndic, autrement que par KoproGo."
RETIREE_PRIVEE = "Le contenu d'une pièce privée a été effacé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. L'acte qui la cite reste valable."


def retrait(texte):
    return page(annonce("piece_retiree", "2027-04-12T10:15:00+02:00", texte), ANNONCE_PV)


SITUATIONS.update({
    # Les pièces, selon le titre
    "pieces_lues": (LIRE_PIECES, "200", page(*GESTION)), "pieces_nadia": (LIRE_PIECES, "200", page(P_RELEVE_2, P_DEVIS, P_RELEVE, P_FACTURE, P_CONTRAT, P_ACCORD, P_ROI, P_ASSURANCE, P_STATUTS, P_PV26)),
    "pieces_syndic": (LIRE_PIECES, "200", page(P_RELEVE_2, P_CONTROLE, P_DEVIS, P_RELEVE, P_FACTURE, P_ACCORD, P_CONTRAT, P_ROI, P_ASSURANCE, P_STATUTS, P_PV26)),
    "pieces_comptes": (LIRE_PIECES, "200", page(P_RELEVE_2, P_RELEVE, P_FACTURE, P_CONTRAT)),
    "pieces_admin": (LIRE_PIECES, "200", page(P_PV27, P_STATUTS, P_PV26)), "pieces_aucune": (LIRE_PIECES, "200", page()),
    "pieces_apres_pv": (LIRE_PIECES, "200", page(P_PV27, *GESTION)),
    "pieces_debut": (LIRE_PIECES, "200", {**page(P_PV27, P_RELEVE_2, P_CONTROLE, P_DEVIS), "suivant": "curseur-opaque"}),
    "pieces_suite": (LIRE_PIECES, "200", page(P_RELEVE, P_FACTURE, P_ACCORD, P_CONTRAT, P_ROI, P_ASSURANCE, P_STATUTS, P_PV26)),
    "pieces_retiree": (LIRE_PIECES, "200", page(P_PV27, P_RETIREE, *GESTION)),
    "pieces_avocat": (LIRE_PIECES, "200", page(P_AVOCAT, P_PV27, *GESTION)),
    "pieces_deposee": (LIRE_PIECES, "200", page(P_AVOCAT, P_PV27, P_RELEVE_2, P_CONTROLE, P_DEVIS, P_RELEVE, P_FACTURE, P_ACCORD, P_CONTRAT, P_ROI, P_ASSURANCE, P_STATUTS, P_PV26)),
    "pieces_remboursement": (LIRE_PIECES, "200", page(P_REMBOURSEMENT, P_PV27, *GESTION)),
    "pieces_remboursement_claire": (LIRE_PIECES, "200", page(avec(P_REMBOURSEMENT, lisible_par=[cite(CLAIRE, "Claire"), cite(PAUL, "Paul")]), P_PV27, *GESTION)),
    "depot_remboursement": (DEPOSER, "201", avec(P_REMBOURSEMENT, lisible_par=[cite(BRUNO, "Bruno")])),
    "depot_avocat": (DEPOSER, "201", P_AVOCAT), "depot_facture": (DEPOSER, "201", P_FACTURE), "depot_controle": (DEPOSER, "201", P_CONTROLE),

    # La passation, de Bruno à Claire
    "acp_sortant": ("get_acps_acp", "200", avec(acp("copro", **{**A_CLAIRE, "lu_au": "2027-04-05"}), droits=SORTANT)),
    "acp_sortant_seul": ("get_acps_acp", "200", avec(acp("copro", **SANS_SYNDIC, bce=ECART, passation=LA_PASSATION), droits=SORTANT)),
    "acp_claire_passation": ("get_acps_acp", "200", vue_passation("syndic")),
    "acp_claire_retard": ("get_acps_acp", "200", vue_passation("syndic", "2027-05-04")),
    "acp_claire_recu": ("get_acps_acp", "200", vue_passation("syndic", "2027-04-28")),
    "acp_paul_passation": ("get_acps_acp", "200", vue_passation("conseil")),
    "acp_lin_passation": ("get_acps_acp", "200", vue_passation("commissaire")),
    "passation_ouverte": (PASSER, "200", passation()),
    "passation_en_retard": (PASSER, "200", passation(en_retard=True)),
    "passation_remise_tard": (PASSER, "200", passation((), {"sinistres": JAMAIS_RECU, "litiges": "Aucun litige en cours."}, etat="remise", remise_le="2027-05-04T10:00:00+02:00", en_retard=True)),
    "acp_claire_mai": ("get_acps_acp", "200", vue_passation("syndic", "2027-05-05")),
    "passation_a_completer": (PASSER, "200", passation(("releves_bancaires", "sinistres", "litiges"))),
    "passation_sans_suivant": (PASSER, "200", passation(destinataire=CLOSE["president"])),
    "passation_a_nadia": (PASSER, "200", passation((), {"sinistres": JAMAIS_RECU, "litiges": "Aucun litige en cours."}, etat="remise", remise_le="2027-04-20T10:00:00+02:00", destinataire=CLOSE["president"], participants=ex(PASSER, nom="sans_syndic_suivant")["participants"])),
    "acp_nadia_recoit": ("get_acps_acp", "200", avec(acp("copro", **{**SANS_SYNDIC, "lu_au": "2027-04-28"}, bce=ECART, passation=LA_PASSATION), droits=[*droits("copro"), PASSER])),
    "passation_remise": (PASSER, "200", passation((), {"sinistres": JAMAIS_RECU, "litiges": "Aucun litige en cours."}, etat="remise", remise_le="2027-04-20T10:00:00+02:00")),
    "remise_faite": (REMETTRE, "200", passation((), {"sinistres": JAMAIS_RECU, "litiges": "Aucun litige en cours."}, etat="remise", remise_le="2027-04-20T10:00:00+02:00")),
    "passation_piece_retiree": (PASSER, "200", avec(passation(), elements=[{**e, "pieces": [{"piece": P_RETIREE["identifiant"], "nom": "pièce retirée", "nature": "contrat"}]} if e["element"] == "contrats" else e for e in passation()["elements"]], manquants=["contrats", "sinistres", "litiges"])),
    "pieces_contrat_retire": (LIRE_PIECES, "200", page(P_PV27, avec(P_RETIREE, nature="contrat"), *[p for p in GESTION if p is not P_CONTRAT])),
    "moi_bruno_remis": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", avec(T_BRUNO, etat="clos", fin="2027-03-31", motif_de_fin="revocation"), T_BRUNO_COPRO)),

    # La preuve
    "preuve_rompue": (PROUVER, "200", ex(PROUVER, nom="rompue")), "preuve_sans_nom": (PROUVER, "200", ex(PROUVER, nom="rompue_sans_nom")),

    # Les annonces, et ceux qu'on prévient sur papier
    "annonces_pv_a_poster": (ANNONCER, "200", page({**ANNONCE_PV, "a_poster": [OMAR_C1]}, annonce("titre_inscrit", "2026-03-20T10:00:00+01:00", "Paul Exemple est membre du conseil depuis le 15 mars 2026."))),
    "annonces_courriel_omar": (ANNONCER, "200", page({**ANNONCE_OMAR, "a_poster": [OMAR_C1]}, {**ANNONCE_PV, "a_poster": [OMAR_C1]})),
    "annonces_adresse_omar": (ANNONCER, "200", page(ANNONCES["adresse_modifiee"], {**ANNONCE_OMAR, "a_poster": [OMAR_C1]}, {**ANNONCE_PV, "a_poster": [OMAR_C1]})),
    "annonces_nom": (ANNONCER, "200", page(ANNONCE_NOM, ANNONCE_PV)),
    "annonces_retiree": (ANNONCER, "200", retrait(RETIREE_LUE)), "annonces_retiree_privee": (ANNONCER, "200", retrait(RETIREE_PRIVEE)),
    "annonces_renvoi": (ANNONCER, "200", page(annonce("appel", "2027-04-27T09:00:00+02:00", "Votre appel du 1er avril 2027 a été annulé, puis renvoyé : l'ACP a changé de compte. Seul le nouveau est à payer.", jusqu_au="2027-04-30"), ANNONCE_PV)),

    # Mes données, par personne
    "donnees_nadia_corrigees": (MES_DONNEES, "200", avec(ex(MES_DONNEES, nom="nadia"), coordonnees={"adresse": "Rue des Tilleuls 1, boîte 2, 1000 Bruxelles", "courriel": "nadia@exemple.invalid", "telephone": "+32 2 000 00 00"})),
    "donnees_nadia_partie": (MES_DONNEES, "200", avec(ex(MES_DONNEES, nom="nadia"), titres=[avec(T_NADIA, etat="clos", fin="2027-06-14")])),
    "moi_nadia_partie": ("get_moi", "200", moi(NADIA, "Nadia Exemple", avec(T_NADIA, etat="clos", fin="2027-06-14"))),
    "nouveau_courriel": ("post_activation", "200", {"courriel": "nadia.neuve@exemple.invalid"}),
    "coordonnees_nadia": ("put_moi_coordonnees", "200", {"adresse": "Rue des Tilleuls 1, boîte 2, 1000 Bruxelles", "courriel": "nadia@exemple.invalid", "telephone": "+32 2 000 00 00"}),
    "donnees_sofia": donnees("moi_sofia", "Rue du Registre 1, 1000 Bruxelles"), "donnees_rosa": donnees("moi_rosa", "Rue du Registre 2, 1000 Bruxelles"),
    "donnees_paul": donnees("moi_paul", TILLEULS), "donnees_lin": donnees("moi_lin", TILLEULS, consultations=LUE_PAR_PAUL),
    "donnees_bruno": donnees("moi_bruno", TILLEULS, "+32 2 000 00 01", consultations=LUE_PAR_PAUL), "donnees_karim": donnees("moi_karim", "Rue des Comptes 5, 1000 Bruxelles"),
    "donnees_anne": donnees("moi_anne", FICHE_ANNE["adresse"]), "donnees_claire_represente": donnees("moi_claire_represente", "Avenue du Parc 2, 1000 Bruxelles"), "donnees_claire": donnees("moi_claire", "Avenue du Parc 2, 1000 Bruxelles"),
    "donnees_marc": donnees("moi_marc_aucun", TILLEULS), "donnees_ida": donnees("moi_ida", "Rue Neuve 3, 1000 Bruxelles"),
    "donnees_eve": donnees("moi_eve", TILLEULS, consultations=LUE_PAR_PAUL), "donnees_omar": donnees("moi_omar", TILLEULS, consultations=[*LUE_PAR_PAUL, *ex(MES_DONNEES, nom="adresse_lue")["consultations"]]),
    "donnees_nadia_attente": (MES_DONNEES, "200", avec(ex(MES_DONNEES, nom="nadia"), coordonnees=ex("put_moi_coordonnees", "200", "courriel_en_attente"))),
})
