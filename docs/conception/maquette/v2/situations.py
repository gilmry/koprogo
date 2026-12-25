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


def titre(bout, personne, nom, nature, debut, etat="en_cours", acp=ACP, **plus):
    return {"identifiant": u(bout), "acp": acp, **({"personne": personne} if etat != "a_confirmer" else {}), "nom": nom, "nature": nature,
            "etat": etat, "debut": debut, "preuves_manquantes": [], **plus}


T_NADIA = ex("get_moi")["titres"][0]
T_BRUNO, T_CLAIRE_PREPARE = ex("get_acps_acp_titres")["elements"]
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
T_ANNE_PREPARE = avec(T_ANNE, sans=("personne",), etat="a_confirmer", prepare_le="2027-03-10T09:00:00+01:00")


def moi(personne, nom, *titres, admin=False):
    return {"personne": personne, "nom": nom, "administrateur": admin, "titres": list(titres)}


def page(*elements):
    return {"elements": list(elements)}


# --- L'ACP, lue par chacun ---
LUE = ex("get_acps_acp")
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
def fiche(personne, nom, activee=False, a_confirmer=False, version=1, nature="humain"):
    return {"identifiant": personne, "nature": nature, "nom": nom, "activee": activee, "courriel_a_confirmer": a_confirmer, "version": version}


CLAIRE_NEUVE, OMAR_NEUF = ex("get_personnes")["elements"]

# --- Les annonces ---
ANNONCES = {a["nature"]: avec(a, sans=("a_poster",)) for a in ex("get_acps_acp_annonces")["elements"]}


def annonce(nature, le, texte, courriel="envoye"):
    return {"le": le, "nature": nature, "texte": texte, "courriel": courriel}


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
    lot("704", "C1", 150, tit(OMAR, "Omar")), lot("53", "C2", 150, tit(EVE, "Ève", "indivision", 1, 2), tit(MARC, "Marc", "indivision", 1, 2), mandataire=EVE),
    lot("705", "G1", 30, tit(BRUNO, "Bruno"), nature="garage"), lot("706", "G2", 30, tit(LIN, "Lin"), nature="garage"))}


def lots(*nouveaux, siens=None, **change):
    """Les lots de l'ACP, avec ce qui change. « siens » : une copropriétaire ne voit que ses titulaires."""
    rendu = [{k: v for k, v in avec(x, **change.get(n, {})).items() if v is not None} for n, x in LOTS.items()] + list(nouveaux)
    return page(*(x if siens is None or x["numero"] in siens else avec(x, sans=("titulaires", "mandataire")) for x in rendu))


CONSTAT_ADMIN = ex("get_acps_acp_lots", nom="administratrice")["elements"][0]["vente"]
CONSTAT_SYNDIC = avec(CONSTAT_ADMIN, sans=("a_inscrire",))
OUVERTE = {"identifiant": VENTE, "etat": "informations_a_donner"}
CORRIGE = {"identifiant": u("ea"), "etat": "acte_constate", "constat": u("eb"), "acquereurs": [T_NADIA_A2], "piece": u("56"), "procuration_a_verifier": False, "correction": True}
G3 = lot("707", "G3", 30, nature="garage")
VENTE_G3 = {"identifiant": u("ee"), "etat": "acte_constate", "constat": u("ed"), "acquereurs": [T_NADIA_A2], "piece": u("56"), "procuration_a_verifier": False, "correction": True}

ACTE = ex("get_acps_acp_actes_de_base")["elements"][0]


def acte(etat="brouillon", bout="5", base=ACTE, retire=(), ajoute=(), **plus):
    """Un acte, ses lots changés. La somme et l'écart suivent, comme le serveur les rendrait."""
    neufs = {x["numero"]: x for x in ajoute}
    gardes = [neufs.pop(x["numero"], x) for x in base["lots"] if x["numero"] not in retire] + list(neufs.values())
    somme = sum(x["quotites"] for x in gardes)
    return avec(base, identifiant=u(bout), etat=etat, lots=gardes, somme=somme, ecart=somme - base["total"], **plus)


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
RECTIFICATIF = {"identifiant": u("b29"), "lot": u("6"), "numero": "A2", "motif": "autre_transfert", "etat": "informations_a_donner", "informations_avant_le": "2027-09-16", "elements": INFOS["elements"]}
T_LIN_A2 = {"nom": "Lin Exemple", "personne": LIN, "droit": "propriete", "numerateur": 1, "denominateur": 1}


def echeance(quoi, pourquoi, avant_le, article, retard=True):
    return {"acp": ACP, "nom_acp": "Les Tilleuls", "quoi": quoi, "pourquoi": pourquoi, "article": article, "avant_le": avant_le, "en_retard": retard, "objet": VENTE}


ASSEMBLEE = ex("get_acps_acp_assemblees")["elements"][0]
CELLE_DU_20_MAI = {"identifiant": DU_20_MAI, "nature": "extraordinaire", "etat": "close", "le": "2027-05-20T19:00:00+02:00", "lieu": "Salle communale", "points": [ASSEMBLEE["points"][5]]}
DOSSIER = ex("get_liens_jeton")
RECTIFIE = {"acte_le": "2027-09-01", "constat": u("ef"), "jouissance_le": "2027-09-01", "appels_passes_centimes": 0, "etat": "acte_constate", "roulement_rembourse_centimes": 48000, "roulement_appele_centimes": 48000,
            "charges_sortant_centimes": 0, "charges_entrant_centimes": 0, "reserve_inchangee": True,
            "calcul": "Roulement : 3 000,00 € × 160 / 1 000 = 480,00 €, rendus à Ida et appelés à Lin. Aucune charge n'est à partager."}

L, A, V = "get_acps_acp_lots", "get_acps_acp_actes_de_base", "get_acps_acp_ventes_vente"

SITUATIONS = {
    # Qui est connecté
    "moi_sofia": ("get_moi", "200", moi(SOFIA, "Sofia Exemple", admin=True)),
    "moi_rosa": ("get_moi", "200", moi(ROSA, "Rosa Exemple", admin=True)),
    "moi_nadia": ("get_moi", "200", ex("get_moi")),
    "moi_bruno": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", T_BRUNO, T_BRUNO_COPRO)),
    "moi_paul": ("get_moi", "200", moi(PAUL, "Paul Exemple", T_PAUL, T_PAUL_COPRO)),
    "moi_lin": ("get_moi", "200", moi(LIN, "Lin Exemple", T_LIN)),
    "moi_karim": ("get_moi", "200", moi(KARIM, "Karim Exemple", T_KARIM)),
    "moi_anne": ("get_moi", "200", moi(ANNE, "Anne Exemple", T_ANNE)),
    "moi_claire": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", T_CLAIRE)),
    "moi_claire_trois": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", avec(T_CLAIRE, preuves_manquantes=[]),
                                               titre("b10", CLAIRE, "Claire Exemple", "syndic", "2025-01-01", acp=PARC, fin="2027-12-31"),
                                               titre("b11", CLAIRE, "Claire Exemple", "syndic", "2026-06-01", acp=CHENES, fin="2029-05-31"))),
    "moi_claire_a_venir": ("get_moi", "200", moi(CLAIRE, "Claire Exemple", avec(T_CLAIRE, etat="a_venir"))),
    "moi_marc_aucun": ("get_moi", "200", moi(u("48"), "Marc Exemple")),
    "moi_bruno_echu": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", avec(T_BRUNO, etat="echu"), T_BRUNO_COPRO)),
    "moi_bruno_clos": ("get_moi", "200", moi(BRUNO, "Bruno Exemple", avec(T_BRUNO, etat="clos", fin="2027-03-31"), T_BRUNO_COPRO)),
    "moi_ida": ("get_moi", "200", moi(IDA, "Ida Exemple", titre("b12", IDA, "Ida Exemple", "coproprietaire", "2027-05-10"))),
    "session_sans_facteur": ("post_session", "201", avec(ex("post_session", "201"), second_facteur=False)),
    # Le contrat ne nomme pas un lien mort : seul le champ désigné le dit.
    "lien_mort": ("post_activation", "422", avec(ex("post_activation", "422"), champ="jeton")),

    # Échéances
    "echeances_aucune": ("get_moi_echeances", "200", page()),
    "echeances_bruno": ("get_moi_echeances", "200", page(*ex("get_moi_echeances")["elements"], {
        "acp": ACP, "nom_acp": "Les Tilleuls", "quoi": "Transmettre le procès-verbal", "pourquoi": "Trente jours au plus après l'assemblée.",
        "article": "3.87 § 12", "avant_le": "2027-04-11", "en_retard": False})),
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
    "acp_copro_ecart": ("get_acps_acp", "200", acp("copro", **CHEZ_CLAIRE, bce=ECART)),
    "acp_copro_sans_syndic": ("get_acps_acp", "200", acp("copro", **SANS_SYNDIC, bce=ECART)),
    "acp_admin_sans_syndic": ("get_acps_acp", "200", acp("admin", **SANS_SYNDIC, bce=ECART)),
    "acp_admin_neuve": ("get_acps_acp", "200", acp("admin", base=NEUVE, sans=("confirmations_en_attente",))),
    "acp_admin_echu": ("get_acps_acp", "200", acp("admin", etat_mandat="echu", lu_au="2028-04-03")),
    "acp_copro_echu": ("get_acps_acp", "200", acp("copro", etat_mandat="echu", lu_au="2028-04-03")),
    "acp_admin_corrigee": ("get_acps_acp", "200", acp("admin", inscriptions_remplacees=[MAL_ECRIT])),
    "acp_admin_mal_ecrite": ("get_acps_acp", "200", acp("admin", nom_usuel="Les Tileuls")),
    "acp_copro_corrigee": ("get_acps_acp", "200", acp("copro", inscriptions_remplacees=[MAL_ECRIT])),

    # Qui peut agir
    "titres_tous": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM, T_ANNE)),
    "titres_admin": ("get_acps_acp_titres", "200", page(T_CLAIRE_PREPARE, T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_admin_deux": ("get_acps_acp_titres", "200", page(T_CLAIRE, avec(T_BRUNO, etat="clos", fin="2027-03-31"), T_PAUL, T_LIN, T_KARIM)),
    "titres_claire_a_venir": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, etat="a_venir"), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_ecart": ("get_acps_acp_titres", "200", page(T_CLAIRE, T_PAUL, T_LIN, T_KARIM)),
    "titres_claire_a_jour": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, preuves_manquantes=["agreation"]), T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_sans_anne": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_attend": ("get_acps_acp_titres", "200", page(T_ANNE_PREPARE, T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_bruno_retiree": ("get_acps_acp_titres", "200", page(T_BRUNO, T_PAUL, T_LIN, T_KARIM, avec(T_ANNE, etat="clos", fin="2027-03-12"))),
    "titres_admin_trop_long": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE_PREPARE, fin="2031-03-31"), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_sofia_delegation": ("get_acps_acp_titres", "200", page(avec(T_ANNE_PREPARE, a_inscrire=[FICHE_ANNE]), T_BRUNO, T_PAUL, T_LIN, T_KARIM)),
    "titres_sans_syndic": ("get_acps_acp_titres", "200", page(avec(T_BRUNO, etat="clos", fin="2027-03-31"), T_PAUL, T_LIN, T_KARIM)),
    "titres_sans_paul": ("get_acps_acp_titres", "200", page(T_BRUNO, T_LIN, T_KARIM)),
    "titres_claire_complet": ("get_acps_acp_titres", "200", page(avec(T_CLAIRE, preuves_manquantes=[]), T_PAUL, T_LIN, T_KARIM)),
    "titres_echu": ("get_acps_acp_titres", "200", page(avec(T_BRUNO, etat="echu"), T_PAUL, T_KARIM)),
    "titres_parc": ("get_acps_acp_titres", "200", page(titre("b10", CLAIRE, "Claire Exemple", "syndic", "2025-01-01", acp=PARC, fin="2027-12-31", remuneration="forfait"))),
    "titres_chenes": ("get_acps_acp_titres", "200", page(titre("b11", CLAIRE, "Claire Exemple", "syndic", "2026-06-01", acp=CHENES, fin="2029-05-31", remuneration="forfait"))),
    "titres_vide": ("get_acps_acp_titres", "200", page()),
    "titres_paul_faux": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, debut="2025-03-15"), T_LIN, T_KARIM)),
    "titres_paul_clos": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, debut="2025-03-15", etat="clos", fin="2027-03-12"), T_LIN, T_KARIM)),
    "titres_paul_corrige": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, identifiant=u("b13")), avec(T_PAUL, debut="2025-03-15", etat="clos", fin="2027-03-12"),
                                                            T_LIN, T_KARIM)),
    "titres_personne_effacee": ("get_acps_acp_titres", "200", page(T_BRUNO, avec(T_PAUL, identifiant=u("b14"), sans=("personne",), nom="effacée", debut="2020-03-15",
                                                                                fin="2023-03-14", etat="clos"), T_PAUL, T_LIN, T_KARIM)),

    # Les personnes
    "personnes_aucune": ("get_personnes", "200", page()),
    "personnes_claire": ("get_personnes", "200", page(CLAIRE_NEUVE)),
    "personnes_claire_inscrite": ("get_personnes", "200", page(fiche(CLAIRE, "Claire Exemple", a_confirmer=True, version=2))),
    "personnes_anne_inscrite": ("get_personnes", "200", page(fiche(ANNE, "Anne Exemple", a_confirmer=True))),
    "personnes_omar": ("get_personnes", "200", page(OMAR_NEUF)),
    "personnes_rosa": ("get_personnes", "200", page(fiche(ROSA, "Rosa Exemple", activee=True, version=2))),
    "personnes_paul": ("get_personnes", "200", page(fiche(PAUL, "Paul Exemple", activee=True, version=3))),
    "personnes_societe": ("get_personnes", "200", page(fiche(AMIR, "Gestion Exemple", a_confirmer=True, nature="societe"))),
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
    "annonces_attente": ("get_acps_acp_annonces", "200", page(
        annonce("titre_a_confirmer", "2027-03-22T10:00:00+01:00", "Le titre de syndic de Claire Exemple attend sa confirmation depuis deux jours."),
        annonce("titre_inscrit", "2026-03-20T10:00:00+01:00", "Paul Exemple est membre du conseil depuis le 15 mars 2026."))),
    "annonces_ecart": ("get_acps_acp_annonces", "200", page(
        annonce("preuve_manquante", "2027-04-05T08:00:00+02:00", "La Banque-Carrefour des Entreprises nomme encore Bruno Exemple. Il manque aussi l'assurance et l'agréation de Claire Exemple."),
        ANNONCES["titre_clos"],
        annonce("titre_inscrit", "2027-03-24T10:00:00+01:00", "Claire Exemple est syndic à partir du 1er avril 2027."))),
    "annonces_echu": ("get_acps_acp_annonces", "200", page(
        annonce("mandat_echu", "2028-04-01T00:05:00+02:00", "Le mandat de Bruno Exemple s'est terminé le 31 mars 2028, sans successeur."))),
    "annonces_depannage": ("get_acps_acp_annonces", "200", page(
        annonce("depannage", TRAVAIL, "L'administratrice a ouvert un dépannage jusqu'à 20 h 05. Motif : le syndic ne voit plus un PV."))),
    "annonces_serveur": ("get_acps_acp_annonces", "200", page(ANNONCES["acces_ferme"], ANNONCES["second_facteur_retire"])),
    "annonces_depart_sofia": ("get_acps_acp_annonces", "200", page(
        annonce("acces_ferme", "2027-04-19T14:00:00+02:00", "L'accès de Sofia Exemple, administratrice de KoproGo, a été fermé le 19 avril 2027 à 14 h, par la personne qui tient le serveur."))),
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
    "lots_usufruit": (L, "200", lots(C1={"titulaires": [tit(OMAR, "Omar", "usufruit"), tit(ZOE, "Zoé", "nue_propriete")], "mandataire": OMAR})),
    "lots_vente_ouverte": (L, "200", lots(A2={"vente": OUVERTE})),
    "lots_nadia_vente": (L, "200", lots(siens=("A2",), A2={"vente": OUVERTE})),
    "lots_constat_admin": (L, "200", lots(A2={"vente": CONSTAT_ADMIN})),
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
    "lots_g3_confirme": (L, "200", lots(avec(G3, titulaires=[T_NADIA_A2], vente={"identifiant": u("ee"), "etat": "transfere"}), C1={"quotites": 120})),

    # L'acte de base
    "actes_aucun": (A, "200", page()),
    "actes_fige": (A, "200", page(ACTE)),
    "actes_970": (A, "200", page(acte(ajoute=(app("C2", 120),)))),
    "actes_999": (A, "200", page(acte(ajoute=(app("C2", 149),)))),
    "actes_complet": (A, "200", page(acte())),
    "actes_division": (A, "200", page(DIVISE, ACTE)),
    "actes_division_validee": (A, "200", page(avec(DIVISE, etat="valide"), avec(ACTE, etat="valide"))),
    "actes_reunion": (A, "200", page(REUNI, ACTE)),
    "actes_remplaces": (A, "200", page(avec(REUNI, etat="valide", effet="2027-01-01"), avec(ACTE, etat="remplace"))),
    "actes_faux": (A, "200", page(FAUX)),
    "actes_recopie": (A, "200", page(RECOPIE, FAUX)),
    "actes_recopie_validee": (A, "200", page(avec(RECOPIE, etat="valide"), avec(FAUX, etat="remplace"))),
    "actes_renumerote": (A, "200", page(RENUMEROTE, ACTE)),
    "actes_g3": (A, "200", page(AVEC_G3, ACTE)),
    "actes_g3_valide": (A, "200", page(avec(AVEC_G3, etat="valide"), avec(ACTE, etat="remplace"))),

    # Une vente
    "vente_incomplete": (V, "200", INCOMPLETE), "vente_avec_lien": (V, "200", AVEC_LIEN), "vente_lien_neuf": (V, "200", avec(AVEC_LIEN, lien_ouvertures=0)),
    "vente_releves": (V, "200", RELEVES_DUS), "vente_releves_lien": (V, "200", avec(RELEVES_DUS, etat="releves_donnes", lien_expire_le="2027-06-10T00:00:00+02:00", lien_ouvertures=0)),
    "vente_procuration": (V, "200", avec(CONSTATEE, assemblees_avant_acte=[{"assemblee": DU_20_MAI, "acheteur_avait_procuration": False}])),
    "vente_apres_cloture": (V, "200", avec(CONSTATEE, sans=("assemblees_avant_acte",), acte_le="2028-02-15", jouissance_le="2028-02-15", compromis_le="2027-12-10")),
    "vente_transferee": (V, "200", avec(CONSTATEE, etat="transfere")),
    "rectificatif_ouvert": (V, "200", RECTIFICATIF),
    "rectificatif_constate": (V, "200", avec(RECTIFICATIF, etat="acte_constate", acte_le="2027-09-01", jouissance_le="2027-09-01", acquereurs=[T_LIN_A2], accord_contraire=False, piece=u("56"))),
    "rectificatif_montants": ("post_acps_acp_ventes_vente_transfert", "201", RECTIFIE),
    "rectificatif_cree": ("post_acps_acp_ventes", "201", RECTIFICATIF),
    "releves_crees": ("post_acps_acp_ventes", "201", RELEVES_DUS),
    "correction_ouverte": (V, "200", A_CORRIGER), "correction_constatee": (V, "200", CORRIGEE),
    "correction_remplacee": (V, "200", avec(CORRIGEE, corrections_remplacees=[CORRECTION_AVANT])),
    "correction_g3_ouverte": (V, "200", G3_A_CONSTATER), "correction_g3_creee": ("post_acps_acp_ventes", "201", G3_A_CONSTATER),
    "correction_g3": (V, "200", avec(G3_A_CONSTATER, etat="acte_constate", correction=CORRECTION_G3)),
    "echeances_infos_retard": ("get_moi_echeances", "200", page(echeance("Donner les six informations", "Quinze jours au plus après la demande.", "2027-04-16", "3.94 § 1er"))),
    "echeances_releves_retard": ("get_moi_echeances", "200", page(echeance("Donner les quatre relevés", "Trente jours au plus après la demande.", "2027-06-14", "3.94 § 2"))),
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
    "annonces_corriges": ("get_acps_acp_annonces", "200", page(annonce("titulaires_corriges", "2027-04-21T10:00:00+02:00", "Les premiers titulaires du lot A2 ont été corrigés. Vous en êtes titulaire depuis le 1er janvier 2027."))),
    "annonces_inscrits": ("get_acps_acp_annonces", "200", page(annonce("titulaires_inscrits", "2027-01-10T10:00:00+01:00", "Les premiers titulaires du lot C2 ont été inscrits le 10 janvier 2027."))),
    "annonces_mandataire": ("get_acps_acp_annonces", "200", page(annonce("mandataire_inscrit", "2027-01-11T10:00:00+01:00", "Ève Exemple est mandataire du lot C2 à partir du 10 janvier 2027."))),
    "annonces_vente": ("get_acps_acp_annonces", "200", page(annonce("titre_inscrit", "2027-06-18T10:00:00+02:00", "Vous êtes titulaire du lot A2 depuis le 15 juin 2027."))),
}
