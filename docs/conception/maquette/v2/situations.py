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
}
