"""Contrôles des documents de conception : contrat d'API, traçabilité, stories, matrice,
parcours, calculs des exemples, montants des documents, liens.

Chaque fonction rend la liste des écarts. Liste vide : rien à signaler.
`test_verifier.py` plante un défaut par contrôle et exige qu'il soit vu.
"""

import json
import re
import sys
import unicodedata
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path
from typing import NamedTuple

from jsonschema import Draft202012Validator
from openapi_spec_validator import OpenAPIV31SpecValidator

VERBES = ("get", "post", "put", "patch", "delete")
CLASSES = ("@happy", "@negative", "@edge", "@security")
MAX_OPERATIONS = 80  # seuil du brief, § 13 : au-delà, on revoit le périmètre
# Règles des vingt lots et plus : écrites dans le modèle, hors de la 0.1.0.
HORS_0_1_0 = {"B10", "G20", "K1", "K2", "K3", "K4"}
FORMATS_BORNES = {"uuid", "date", "date-time"}
# Coordonnées qu'une autre personne que l'administratrice peut lire, et pourquoi.
COORDONNEES = {
    "POST /activation.courriel",  # le sien
    "GET /moi/donnees.coordonnees.adresse",  # les siennes
    "GET /moi/donnees.coordonnees.courriel",
    "PUT /moi/coordonnees.adresse",
    "PUT /moi/coordonnees.courriel",
    "POST /acps/{acp}/participants/demandes.elements.adresse",  # liste demandée et inscrite (B9)
    "GET /liens/{jeton}.participants.adresse",  # la même, pour le notaire
    "GET /acps/{acp}/annonces.elements.courriel",  # un état d'envoi, pas une adresse
    "POST /acps/{acp}/ventes/{vente}/lien.adresse",  # l'adresse du lien
    # Pour poster un recommandé, à qui convoque, une fois la convocation envoyée (M21).
    "GET /acps/{acp}/assemblees/{assemblee}.convocation.destinataires.adresse",
    "POST /acps/{acp}/assemblees/{assemblee}/convocation.destinataires.adresse",
}
CHAMPS = ("En tant que", "Exigences", "Points d'API", "Après", "Couches", "Critère", "Tests")
CASES = {"oui", "non", "soi", "confié", "décision", "partiel"}
SECURITE = "docs/conception/securite.md"
# Une exigence sans route, déclarée une à une avec sa décision. Elle garde critères, tests et story.
SANS_ROUTE = {"FR-050": "commande du serveur, ADR 0069"}
# Sans ces champs, un calcul de vente ou de clôture n'a pas de base (C2, C8, C13).
OBLIGATOIRES = {
    "TransfertDemande": {"acte_le", "jouissance_le", "acquereurs"},
    "RepriseDemande": {"roulement_centimes", "roulement_permanent_centimes"},
    "Entree": {"le", "jouissance_le"},
    "Sortie": {"le", "jouissance_le"},
    "Appel": {"nature"},
    # Sans eux, un écran devine un état ou tait ce qui reste (A5, A7).
    "Moi": {"second_facteur"},
    "Depannage": {"etat"},
    "Effacement": {"reste"},
}
# Dans une réponse, ces personnes et ces pièces se nomment : un identifiant seul ne se lit pas.
NOMMES = {"a_poster", "a_recommander", "bulletins", "cosignataires", "exclus", "mandataire", "votants"}
# La trace de ces situations se lit en tenant la séance, jusqu'au PV transmis (§ 13, règle 7).
VOTE = "resultat_du_vote"
VOTE_RESERVE = {
    "plafonnement_a_l_unanimite",
    "plafonnement_une_seule_personne",
    "procuration_en_trop",
    "voix_sans_droit",
}
# Ce que le PV dit d'un vote sans droit, et rien d'autre (G11).
VOIX_SANS_DROIT = {"personne", "lot", "voix", "raison"}
# Ce qu'une réponse ne montre jamais, même si un écran le demandait : schéma, champs, raison.
INTERDITS = {
    "DestinataireApercu": ({"adresse"}, "rien n'est encore parti (M21)"),
    "PersonneEtLots": ({"adresse", "courriel", "telephone", "raison"}, "un nom et ses lots (S4)"),
    "AssembleeResumee": (
        {"points", "presences", "votants", "proces_verbal", "convocation"},
        "la liste reste courte, le reste se lit dans l'assemblée",
    ),
    "SommeSansAppel": ({"echeance"}, "aucune date limite n'est inventée (C19)"),
    "Mouvement": ({"iban"}, "aucun IBAN n'est rendu (C19)"),
    "AutreCompte": ({"iban"}, "aucun IBAN n'est rendu (C19)"),
    "PremiereRupture": ({"acte", "auteur", "nature", "nom", "type", "version"}, "le rang et la date (A1)"),
    "EntreePreuve": ({"acte", "auteur", "nature", "nom", "type", "version"}, "le rang, la date et l'empreinte (A1)"),
    "VenteDuLot": ({"ecritures_correctives", "calcul", "motif"}, "l'administratrice ne lit aucun montant (S1)"),
    "ParticipantSansCoordonnees": ({"adresse", "courriel", "telephone"}, "aucune coordonnée (M6)"),
}
# La seule lecture qui rend une commune : entre homonymes, à l'administratrice (A5).
COMMUNE = "GET /personnes"
# La seule route dont le 503 a sa propre phrase. Son exemple est exigé ci-dessous.
PANNE_A_PART = "POST /moi/effacement"
# M3 : ce que le syndic sortant lit encore après 90 jours, sans remise.
APRES_LA_LECTURE = {"identifiant", "echeance", "en_retard", "etat", "remise_le", "manquants", "avertissements"}
# Ces trois routes n'ont pas d'autre 403 : elles montrent le refus d'une origine étrangère (SEC-016).
SANS_SESSION_LUE = ("POST /activation", "POST /session", "DELETE /session")
# Une pièce dont l'empreinte ne correspond plus ne s'ouvre pas (SEC-007).
PIECE_ALTEREE = ("GET /acps/{acp}/pieces/{piece}", "GET /liens/{jeton}")

# Ce que le contrat doit montrer par un exemple nommé, et le code du refus.
EXEMPLES_EXIGES = {
    "POST /activation": {
        "422 lien_inutilisable": "champ_invalide",
        "422 mot_de_passe_trop_court": "champ_invalide",
        "422 mot_de_passe_trop_connu": "champ_invalide",
    },
    "POST /acps/{acp}/requetes": {"422 cosignataire_refuse": "regle_non_respectee"},
    "POST /acps/{acp}/charges/{charge}/annulation": {"422 deja_payee": "regle_non_respectee"},
    "POST /acps/{acp}/encaissements": {
        "demande autre_compte": None,
        "201 autre_compte": None,
        "422 compte_non_dit": "regle_non_respectee",
        "422 autre_compte_sans_demande": "regle_non_respectee",
        "422 autre_compte_sans_confirmation": "regle_non_respectee",
        "422 autre_compte_sans_preuve": "regle_non_respectee",
        "422 piece_d_une_autre_nature": "regle_non_respectee",
        "demande dette_choisie": None,
        "201 dette_choisie": None,
        "422 dette_deja_eteinte": "regle_non_respectee",
        "422 dette_d_un_autre_lot": "regle_non_respectee",
    },
    "GET /acps/{acp}/pieces/{piece}": {
        "403 lecture_finie": "titre_insuffisant",
    },
    "GET /acps/{acp}/pieces": {
        "200 vide": None,
        "200 remboursement": None,
        "200 lettre_de_demission": None,
    },
    "GET /acps/{acp}/preuve": {"200 rompue": None},
    # T10 : la fin du mandat en place, préparée puis confirmée.
    "POST /acps/{acp}/titres/{titre}/cloture": {
        "demande preparer": None,
        "demande demission": None,
        "demande deces": None,
        "demande confirmer": None,
        "demande autre_titre": None,
        "200 a_confirmer": None,
        "403 titre_prepare_par_la_meme_personne": "titre_insuffisant",
        "403 titre_pour_soi": "titre_insuffisant",
        "403 titre_par_une_seule_personne": "titre_insuffisant",
        "409 etat_change": "etat_change",
        "422 seul_le_juge": "regle_non_respectee",
        "422 sans_decision": "regle_non_respectee",
        "422 pv_signe_absent": "regle_non_respectee",
        "422 refuse_selon_le_pv": "regle_non_respectee",
    },
    "GET /acps/{acp}/titres": {
        "200 fin_a_confirmer": None,
        "200 demission_a_confirmer": None,
        "200 revocation_par_un_juge": None,
    },
    "GET /acps/{acp}": {"200 jugement_a_confirmer": None},
    # C15 : l'issue et l'effet se disent à part, un litige se corrige, un recours cite le litige d'avant.
    "POST /acps/{acp}/jugements": {
        "demande les_deux": None,
        "demande remplacement": None,
        "demande l_acp_perd": None,
        "demande sans_changement": None,
        "demande syndic_partie_adverse": None,
        "demande accord": None,
        "201 en_attente": None,
        "201 accord": None,
        "403 accord_d_un_autre_administrateur": "titre_insuffisant",
        "403 jugement_pas_lu": "titre_insuffisant",
        "409 accord_a_relire": "etat_change",
    },
    "POST /acps/{acp}/litiges": {
        "demande l_acp_demande": None,
        "demande litige_corrige": None,
        "demande recours": None,
        "demande charges_citees": None,
        "demande charge_retiree": None,
        "422 role_different": "regle_non_respectee",
        "422 charge_inconnue": "regle_non_respectee",
        "422 charge_pas_validee": "regle_non_respectee",
        "422 charge_deja_liee": "regle_non_respectee",
        "422 charge_pas_liee": "regle_non_respectee",
        "403 syndic_partie_adverse": "titre_insuffisant",
        "422 decision_inconnue": "regle_non_respectee",
    },
    # G17 : les votes notés effacés, rien ne se corrige plus et aucun PV ne s'en tire.
    "POST /acps/{acp}/assemblees/{assemblee}/presences": {"422 votes_effaces": "regle_non_respectee"},
    "POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote": {"422 votes_effaces": "regle_non_respectee"},
    "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal": {"422 votes_effaces": "regle_non_respectee"},
    # C15 : le lien entre une charge et un litige, et une pièce privée, selon qui lit.
    "GET /acps/{acp}/charges": {
        "200 litige_lie": None,
        "200 partie_adverse": None,
        "200 comptable_externe": None,
    },
    "GET /acps/{acp}/ma-part": {"200 partie_adverse": None, "200 litige_lie": None},
    "GET /acps/{acp}/litiges": {
        "200 litige_corrige": None,
        "200 recours": None,
        "200 l_acp_perd": None,
        "200 jugement_en_attente": None,
    },
    "GET /acps/{acp}/annonces": {
        "200 pv_pas_transmis": None,
        "200 conseil": None,
        "200 coproprietaire": None,
        "200 remboursement": None,
        "200 remboursement_compte_d_origine": None,
        "200 mandat_fini": None,
        "200 fin_de_mandat": None,
        "200 decision_retablie": None,
        "200 jugement_a_confirmer": None,
        "200 pv_a_la_place": None,
    },
    "GET /acps/{acp}/passations/{passation}": {
        "200 remise_en_retard": None,
        "200 sans_syndic_suivant": None,
        "200 apres_la_lecture": None,
        "200 apres_la_lecture_rien_ne_manque": None,
        "200 fermee": None,
        "200 deces": None,
    },
    "POST /acps/{acp}/passations/{passation}/remise": {
        "200 apres_la_lecture": None,
        "409 passation_fermee": "etat_change",
        "demande incomplete": None,
        "200 incomplete": None,
        "409 deja_remise": "etat_change",
        "422 piece_inconnue": "regle_non_respectee",
    },
    "GET /moi/donnees": {"200 usages": None},
    "POST /acps/{acp}/assemblees": {"403 requete_sous_le_seuil": "titre_insuffisant"},
    "GET /acps/{acp}/lots": {"200 correction_de_vente": None},
    "POST /acps/{acp}/ventes": {
        "demande correction_de_vente": None,
        "201 correction_de_vente": None,
        "422 vente_pas_confirmee": "regle_non_respectee",
        "422 par_lien": "regle_non_respectee",
    },
    "POST /acps/{acp}/pieces": {
        "422 type_refuse": "champ_invalide",
        "422 trop_lourd": "champ_invalide",
        "422 quota": "quota_atteint",
        "422 part": "quota_atteint",
        "422 reserve": "quota_atteint",
        "403 mandat_echu": "titre_insuffisant",
        "422 remboursement_prive": "champ_invalide",
        "422 piece_de_fin_privee": "champ_invalide",
    },
    "POST /personnes": {
        "demande inscrire": None,
        "demande une_autre_personne": None,
        "409 homonymes": "homonymes_a_voir",
        "demande ajouter": None,
        "demande remplacer": None,
        "demande retirer": None,
        "demande acheteur_sans_courriel": None,
        "demande corriger_l_adresse": None,
        "200 adresse_corrigee": None,
        "403 titre_insuffisant": "titre_insuffisant",
        "403 code_recent": "code_recent_requis",
        "409 etat_change": "etat_change",
        "422 autre_champ": "champ_invalide",
        "422 deux_choses": "champ_invalide",
        "422 compte_ouvert": "regle_non_respectee",
        "422 courriel_deja_pris": "regle_non_respectee",
        "422 fiche_d_une_administratrice": "regle_non_respectee",
        "422 fiche_effacee": "regle_non_respectee",
    },
    "GET /acps/{acp}/ventes/{vente}": {"200 correction_de_vente": None},
    "POST /acps/{acp}/assemblees/{assemblee}/convocation": {"200 apres_le_mandat": None},
    "POST /acps/{acp}/lots/{lot}/detentions": {
        "demande correction_de_vente": None,
        "409 constat_remplace": "etat_change",
        "422 parts": "regle_non_respectee",
        "422 constat_absent": "champ_invalide",
        "422 lot_deja_detenu": "regle_non_respectee",
        "422 avant_la_reprise": "regle_non_respectee",
        "422 reprise_absente": "regle_non_respectee",
        "422 avant_la_detention": "regle_non_respectee",
        "422 correction_trop_tard": "regle_non_respectee",
        "403 constat_par_la_meme_personne": "titre_insuffisant",
        "422 autre_personne": "regle_non_respectee",
        "422 lot_ne_d_une_correction": "regle_non_respectee",
        "403 lot_a_son_nom": "titre_insuffisant",
        "422 effet_different": "regle_non_respectee",
        "422 fiche_effacee": "regle_non_respectee",
        "422 a_refaire": "regle_non_respectee",
    },
    "POST /acps/{acp}/actes-de-base": {
        "demande lot_renumerote": None,
        "422 associations_partielles_sous_vingt_lots": "regle_non_respectee",
        "422 associations_partielles_pas_encore": "regle_non_respectee",
        "422 lot_sans_remplacant": "regle_non_respectee",
        "422 remplacant_different": "regle_non_respectee",
        "422 numero_repris": "regle_non_respectee",
        "422 piece_pas_deposee_pour_un_acte": "regle_non_respectee",
    },
    "PUT /acps/{acp}/actes-de-base/{acte}": {
        "422 piece_pas_deposee_pour_un_acte": "regle_non_respectee",
    },
    "POST /acps/{acp}/actes-de-base/{acte}/validation": {
        "403 acte_par_la_meme_personne": "titre_insuffisant",
    },
    "POST /acps/{acp}/titres": {
        "403 titre_prepare_par_la_meme_personne": "titre_insuffisant",
        "403 titre_pour_soi": "titre_insuffisant",
        "demande depuis_un_pv": None,
        "422 titre_deja_inscrit": "regle_non_respectee",
        "422 fiche_effacee": "regle_non_respectee",
        "demande preparer": None,
        "demande avertissement_lu": None,
        "403 titre_par_une_seule_personne": "titre_insuffisant",
        "422 pv_signe_absent": "regle_non_respectee",
        "422 decision_sans_titre": "regle_non_respectee",
        "422 refuse_selon_le_pv": "regle_non_respectee",
        "422 deux_syndics": "regle_non_respectee",
    },
    "POST /acps/{acp}/lots/{lot}/mandataire": {
        "403 mandataire_pour_soi": "titre_insuffisant",
    },
    "POST /moi/effacement": {
        "422 titre_en_cours": "regle_non_respectee",
        "422 mandataire_de_lot": "regle_non_respectee",
        "422 dossier_a_remettre": "regle_non_respectee",
        "503 effacement_peut_etre_fait": "service_indisponible",
    },
    "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature": {
        "200 personne_effacee": None,
        "409 pv_perime": "etat_change",
        "demande a_la_place": None,
        "200 a_la_place": None,
        "403 mandat_echu": "titre_insuffisant",
        "409 pv_a_la_place": "avertissement_a_lire",
        "409 pv_deja_depose": "etat_change",
        "422 pv_sans_texte": "regle_non_respectee",
    },
    "POST /acps/{acp}/ventes/{vente}/transfert": {
        "demande correction": None,
        "201 correction": None,
        "201 correction_avant_la_reprise": None,
        "201 correction_lot_sans_titulaire": None,
        "demande sans_suite": None,
        "200 sans_suite": None,
        "403 titre": "titre_insuffisant",
        "403 mandat_echu": "titre_insuffisant",
        "409 deja_confirmee": "etat_change",
        "422 aucun_constat": "regle_non_respectee",
        "422 avant_la_reprise": "regle_non_respectee",
        "422 avant_la_detention": "regle_non_respectee",
        "422 correction_exercice_clos": "regle_non_respectee",
        "422 correction_transfert_confirme": "regle_non_respectee",
        "demande correction_de_vente": None,
        "201 correction_de_vente": None,
        "422 correction_hors_des_dates": "regle_non_respectee",
    },
    "POST /acps/{acp}/exercices/{exercice}/cloture": {
        "422 dans_l_ordre": "regle_non_respectee",
        "422 reprise_absente": "regle_non_respectee",
    },
    "POST /acps/{acp}/reprise": {
        "422 egalite": "regle_non_respectee",
        "422 exercice_clos": "regle_non_respectee",
        "422 vente_confirmee": "regle_non_respectee",
        "422 apres_un_mouvement": "regle_non_respectee",
    },
    "POST /acps/{acp}/charges": {
        "422 note_sans_charge": "champ_invalide",
        "422 note_trop_grande": "regle_non_respectee",
        "422 litige_inconnu": "regle_non_respectee",
    },
    "POST /acps/{acp}/appels": {
        "422 mois_deja_appeles": "regle_non_respectee",
        "422 ancien_compte_en_service": "regle_non_respectee",
    },
}
# M2 : tout geste qui demande un syndic en fonction se refuse au syndic échu, qui apprend pourquoi.
SYNDIC_EN_FONCTION = (
    "POST /acps/{acp}/charges",
    "POST /acps/{acp}/charges/{charge}/validation",
    "POST /acps/{acp}/charges/{charge}/paiement",
    "POST /acps/{acp}/appels",
    "POST /acps/{acp}/encaissements",
    "POST /acps/{acp}/assemblees",
    "POST /acps/{acp}/assemblees/{assemblee}/convocation",
    "POST /acps/{acp}/assemblees/{assemblee}/ouverture",
    "POST /acps/{acp}/exercices/{exercice}/cloture",
    "POST /acps/{acp}/reprise",
    "POST /acps/{acp}/ventes",
    "POST /acps/{acp}/ventes/{vente}/transfert",
)
for _route in SYNDIC_EN_FONCTION:
    EXEMPLES_EXIGES.setdefault(_route, {})["403 mandat_echu"] = "titre_insuffisant"
# M3 : la seule chose qui reste ouverte au syndic sortant.
REMISE = "POST /acps/{acp}/passations/{passation}/remise"
# M2, M7 : l'urgence ne sert plus qu'à convoquer.
MOTIF_URGENCE = {"Assemblee", "ConvocationDemande"}
# Modèle, § 13 : une ligne de la table fermée, un avertissement. Ici : ses routes, et l'acte qui en garde
# la trace. Les situations et leurs phrases sont dans le contrat, « x-cas », et se comparent au modèle.
MESSAGE_D_AVERTISSEMENT = "Relisez avant de continuer. Rien n'est inscrit pour le moment."
_SEANCE = "POST /acps/{acp}/assemblees/{assemblee}"
AVERTISSEMENTS = {
    "POST /acps/{acp}/titres": ("titre_de_syndic", "Titre"),
    f"{_SEANCE}/proces-verbal/signature": ("titre_de_syndic", "Titre"),
    "POST /acps/{acp}/titres/{titre}/cloture": ("fin_de_mandat", "Titre"),
    "POST /acps/{acp}/requetes": ("requete", "Requete"),
    "PUT /acps/{acp}/accord-courriel": ("accord_courriel", "AccordCourriel"),
    f"{_SEANCE}/convocation": ("convocation", "Assemblee"),
    f"{_SEANCE}/points": ("point_ajoute", "Point"),
    f"{_SEANCE}/ouverture": ("quorum", "Assemblee"),
    f"{_SEANCE}/presences": ("quorum", "Assemblee"),
    f"{_SEANCE}/points/{{point}}/vote": ("resultat_du_vote", "ResultatVote"),
    f"{_SEANCE}/proces-verbal": ("resultat_proclame", "ProcesVerbal"),
    "POST /acps/{acp}/ventes/{vente}/transfert": ("vente_ou_correction", "Vente"),
    "POST /acps/{acp}/lots/{lot}/detentions": ("confirmation", "Vente"),
    "POST /acps/{acp}/ventes": ("dossier_de_vente", "Vente"),
    "POST /acps/{acp}/ventes/{vente}/lien": ("dossier_de_vente", "Vente"),
    "POST /acps/{acp}/actes-de-base/{acte}/validation": ("quotites_corrigees", "ActeDeBase"),
    "POST /acps/{acp}/budgets": ("engagement", "Budget"),
    "POST /acps/{acp}/contrats": ("engagement", "Contrat"),
    "POST /acps/{acp}/regles": ("seuil", "Regle"),
    "POST /acps/{acp}/reprise": ("reprise", "Reprise"),
    "POST /acps/{acp}/litiges": ("action_en_justice", "Litige"),
    "POST /acps/{acp}/charges/{charge}/validation": ("facture", "Charge"),
    "POST /acps/{acp}/appels": ("appel_avant_l_acte", "Appel"),
    "POST /acps/{acp}/encaissements": ("avoir_depasse", "Mouvement"),
    "POST /acps/{acp}/exercices/{exercice}/cloture": ("cloture", "EtatComptes"),
    "POST /acps/{acp}/passations/{passation}/remise": ("remise", "Passation"),
}
# M21 : le même geste avertit deux fois, l'une après l'autre. D'abord le dépôt lui-même, puis le titre.
AVERTISSEMENTS_D_ABORD = {f"{_SEANCE}/proces-verbal/signature": ("pv_a_la_place", "ProcesVerbal")}
# Ce qu'une phrase peut citer. Jamais un nom, un motif ni une coordonnée. Un montant : la facture seule,
# où le lecteur de la trace lit déjà le budget. La phrase est scellée avec l'acte (ADR 0067).
PARAMETRES = {"jour", "fin", "fin_votee", "lot", "annee", "nombre", "delai", "quotites", "seuil", "elements"}
PARAMETRES_DE = {"facture": {"montant"}}
# Actes que l'administratrice valide seule : elle ne lit ni exercice, ni appel, ni réserve (matrice).
CAS_DE_L_ADMINISTRATRICE = {"quotites_corrigees", "confirmation"}
FERMES_A_L_ADMINISTRATRICE = re.compile(r"\b(?:ann[ée]es?|r[ée]serves?|appel\w*)\b", re.I)
# Ce que l'ACP ou la personne apprend toujours (A2, A7, A8, B2, B3, C8, C16, S4, S5).
ANNONCES = (
    "adresse_modifiee", "courriel_modifie", "acces_ferme", "second_facteur_retire", "piece_retiree",
    "nom_corrige", "titulaires_corriges", "inscription_corrigee", "acte_de_base_corrige",
    "budget_corrige", "titulaires_inscrits", "mandataire_inscrit", "decision_annulee",
    "paiement_contre_passe", "avoir_rendu", "mandat_bientot_echu", "mandat_echu", "comptes_corriges",
    "fin_de_mandat_a_confirmer", "decision_retablie", "pv_pas_transmis",
    "jugement_a_confirmer",
)  # fmt: skip
# L'écran dit : année, facture, situation de départ, numéro de compte. Un refus aussi (FR-046).
MOTS_DE_COMPTABLE = re.compile(r"\b(?:exercices?|charges?|reprises?|IBAN|cl[oô]t\w*)\b", re.I)
# T10 : ces gestes tiennent la séance. Qui en fait un ne confirme pas le titre qui en naît.
TENIR_LA_SEANCE = {"ouverture", "presences", "vote", "proces-verbal", "signature"}
# C8, B2 : ce que chaque exemple de correction montre. Le contrat ne dit pas si la reprise est
# inscrite : c'est ici que cela se lit, jamais dans le jour du constat.
SITUATIONS_DE_CORRECTION = {
    "correction": "reprise inscrite",
    "correction_avant_la_reprise": "reprise pas encore inscrite",
    "correction_lot_sans_titulaire": "lot sans titulaire",
}
# Les gestes sensibles, dans les mots de FR-003, et la route de chacun.
GESTES_SENSIBLES = {
    "inscrire ou confirmer un titre ou une détention": (
        "POST /acps/{acp}/titres",
        "POST /acps/{acp}/lots/{lot}/detentions",
    ),
    "confirmer une délégation ou une vente": (
        "POST /acps/{acp}/titres",
        "POST /acps/{acp}/lots/{lot}/detentions",
    ),
    "ouvrir un dépannage": ("POST /depannages",),
    "changer le compte de l'ACP": ("POST /acps/{acp}/regles",),
    "remettre un lien de vente": ("POST /acps/{acp}/ventes/{vente}/lien",),
    "rembourser un avoir": ("POST /acps/{acp}/encaissements",),
    "changer son courriel": ("PUT /moi/coordonnees",),
    "remplacer son second facteur": ("POST /moi/second-facteur",),
    "changer le courriel ou l'adresse d'une fiche": ("POST /personnes",),
    "constater un transfert ou une correction ou les dire sans suite": (
        "POST /acps/{acp}/ventes/{vente}/transfert",
    ),
    "clore un titre ou retirer une délégation": ("POST /acps/{acp}/titres/{titre}/cloture",),
    "valider un acte de base": ("POST /acps/{acp}/actes-de-base/{acte}/validation",),
    "inscrire le mandataire d'un lot": ("POST /acps/{acp}/lots/{lot}/mandataire",),
    "demander l'effacement de ses données": ("POST /moi/effacement",),
    "remplacer un litige": ("POST /acps/{acp}/litiges",),
}
# A5 : une route qui ne demande un code que pour un de ses gestes. Lequel, et ce qui n'en demande pas.
SENSIBLES_EN_PARTIE = {
    "POST /acps/{acp}/litiges": (
        "Remplacer un litige",
        "Inscrire un litige, sa fin, ou corriger cette fin n'en demande pas",
    ),
}
# C15 : la même phrase pour tous les gestes refusés au syndic partie adverse, et l'ordre des refus.
PARTIE_ADVERSE = "Vous êtes partie adverse de ce litige. Un autre syndic en fonction peut faire ce geste."
ORDRE_DES_REFUS = {
    "POST /acps/{acp}/litiges": ("titre", "droit de lire", "partie adverse", "code récent", "le rôle", "charges"),
    "POST /acps/{acp}/charges": ("titre", "droit de lire", "partie adverse", "reste"),
}
# Un geste sur une fiche change le courriel ou l'adresse, et rien d'autre (A5).
GESTE_SUR_FICHE = {"personne", "version", "motif"}
SEULS_CHAMPS = {
    "CourrielDeFiche": GESTE_SUR_FICHE | {"courriel"},
    "RetraitDeCourriel": GESTE_SUR_FICHE | {"retirer_courriel"},
    "AdresseDeFiche": GESTE_SUR_FICHE | {"adresse"},
}
# A2, A3 : ce qu'on peut oublier. L'effacement de ses données garde le sien : la question est posée au PO.
SANS_BLOQUER = {
    **{nom: {"motif"} for nom in (*SEULS_CHAMPS, "SansSuiteDemande", "SansSuite", "MotifFacultatif")},
    **{nom: {"piece"} for nom in ("ChargeDemande", "Charge", "LitigeDemande", "ChargesOrdinaires", "TransfertDemande")},
    **{f"Correction{suite}": {"motif", "piece"} for suite in ("", "Demande", "DeVente", "DeVenteDemande")},
    "AcpDemande": {"fichier"},
}
# Les réponses communes d'une demande mal envoyée. 408 : partout. Les autres : là où un corps s'envoie.
ENVOIS = {"408": "DemandeTropLente", "413": "DemandeTropLourde", "415": "FormatRefuse"}
# C15 : ce que la partie adverse ne reçoit jamais, sous aucun titre, et sans que rien le dise.
CACHES_A_LA_PARTIE_ADVERSE = {
    "Litige": ["avertissements", "charges", "mentions", "pieces"],
    "FinDeLitige": ["avertissements", "mentions", "pieces"],
    "JugementDeLitige": ["pieces"],
    # Une pièce déjà commune reste lisible : seul son lien avec le litige se cache.
    "Piece": ["litige"],
    "Charge": ["litige"],
    "EcritureCorrective": ["charges", "origine"],
}
# T9, C15 : le comptable externe ne lit ni un litige, ni son lien avec une charge ou une pièce.
CACHES_AU_COMPTABLE_EXTERNE = {
    "Piece": ["litige"],
    "Charge": ["litige"],
    "EcritureCorrective": ["charges", "origine"],
}
# C15 : là où l'acte se lit, une pièce privée se dit toujours ainsi, sans sa raison.
PIECE_PRIVEE = "Cette pièce est privée. Votre titre ne l'ouvre pas."
AVEC_PIECE_RESERVEE = ("Charge", "Part", "Mouvement")
# Les seuls refus propres au lien direct vers une pièce : un titre qui n'ouvre aucune pièce, une lecture finie.
REFUS_DE_PIECE = {"titre_insuffisant", "lecture_finie"}
# Ce que la preuve montre d'une entrée, et rien d'autre (A1).
ENTREES_DE_LA_PREUVE = {"EntreePreuve": {"rang", "le", "empreinte"}, "PremiereRupture": {"rang", "le"}}
# C15 : ce que devient la demande de départ, et ce que le juge fait d'une décision. L'un ne se déduit pas de l'autre.
ISSUES = {"fondee", "partiellement_fondee", "non_fondee"}
# La quatrième réponse termine le litige sans lui donner d'issue : il se lit toujours « termine_sans_issue ».
REPONSES = ISSUES | {"sans_changement"}
ISSUES_PAR_SCHEMA = {
    "JugementDemande": REPONSES,
    "JugementDeLitige": REPONSES,
    "Litige": ISSUES | {"en_cours", "termine_sans_jugement", "termine_sans_issue"},
}
EFFETS = {"annule", "reforme", "decide"}
# Le seul endroit où l'administratrice lit une annonce, née de son geste (S4).
A_POSTER = ("POST /personnes", "200")
# Une adresse dans un texte : une rue, ou un code postal suivi d'une commune.
ADRESSE = re.compile(r"\b(?:[Rr]ue|[Aa]venue|[Cc]haussée|[Bb]oulevard|Place)\b|\b\d{4} [A-ZÉ]")
# Le seul refus qui dit qu'un courriel est connu : à l'administratrice (SEC-006).
COURRIEL_CONNU = ("POST /personnes", "422")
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


def sans_borne(api):
    """Ce qu'une personne envoie et dont la taille n'a pas de limite."""
    vus = set()

    def parcourt(schema, ou):
        if "$ref" in schema:
            nom = schema["$ref"].split("/")[-1]
            if nom in vus:
                return
            vus.add(nom)
            yield from parcourt(api["components"]["schemas"][nom], nom)
            return
        for mot in ("allOf", "oneOf", "anyOf"):
            for morceau in schema.get(mot, []):
                yield from parcourt(morceau, ou)
        genre = schema.get("type")
        ferme = {"enum", "const", "maxLength"} & set(schema)
        if genre == "string" and not ferme and schema.get("format") not in FORMATS_BORNES:
            motif = schema.get("pattern", "")
            fini = motif.startswith("^") and motif.endswith("$")
            if not fini or re.search(r"[*+]|,\}", motif):
                yield f"{ou} : texte sans longueur maximale"
        if genre in ("integer", "number") and not {"minimum", "maximum"} <= set(schema):
            if not {"enum", "const"} & set(schema):
                yield f"{ou} : nombre sans minimum et maximum"
        if genre == "array":
            if "maxItems" not in schema:
                yield f"{ou} : liste sans nombre maximal"
            yield from parcourt(schema["items"], f"{ou}[]")
        for nom, champ in schema.get("properties", {}).items():
            yield from parcourt(champ, f"{ou}.{nom}")

    for ou, op in operations(api):
        for contenu in op.get("requestBody", {}).get("content", {}).values():
            yield from parcourt(contenu["schema"], court(ou))
        for p in op.get("parameters", []):
            if "$ref" in p:
                p = api["components"]["parameters"][p["$ref"].split("/")[-1]]
            yield from parcourt(p["schema"], f"paramètre {p['name']}")


def coordonnees_montrees(api):
    """Une adresse ou un courriel rendu : à soi, à la seule administratrice, ou une exception dite."""

    def parcourt(schema, ou, reserve, vus):
        if "$ref" in schema:
            nom = schema["$ref"].split("/")[-1]
            if nom not in vus:
                yield from parcourt(api["components"]["schemas"][nom], ou, reserve, vus | {nom})
        for mot in ("allOf", "oneOf", "anyOf"):
            for morceau in schema.get(mot, []):
                yield from parcourt(morceau, ou, reserve, vus)
        if "items" in schema:
            yield from parcourt(schema["items"], ou, reserve, vus)
        for nom, champ in schema.get("properties", {}).items():
            a_part = reserve or "la seule administratrice" in champ.get("description", "")
            if nom in ("adresse", "courriel") and not a_part:
                yield f"{ou}.{nom}"
            yield from parcourt(champ, f"{ou}.{nom}", a_part, vus)

    for ou, op in operations(api):
        for code, reponse in op["responses"].items():
            for contenu in reponse.get("content", {}).values() if code[0] == "2" else ():
                yield from parcourt(contenu["schema"], court(ou), False, frozenset())


def limites_de_demandes(api):
    """SEC-017 : toute route a sa limite. Connectée, elle compte aussi les demandes d'une personne."""
    for ou, op in operations(api):
        reponse = op["responses"].get("429")
        if reponse is None:
            yield f"{ou} : pas de réponse 429"
            continue
        if "$ref" in reponse:
            reponse = api["components"]["responses"][reponse["$ref"].split("/")[-1]]
        if op.get("security") == []:
            continue  # sans compte : la limite porte sur les essais
        codes = {x.get("code") for c in reponse.get("content", {}).values() for x in valeurs(c)}
        if "trop_de_demandes" not in codes:
            yield f"{ou} : 429 sans « trop_de_demandes »"
        if "Retry-After" not in reponse.get("headers", {}):
            yield f"{ou} : 429 sans « Retry-After »"


def exemples_exiges(api, exiges):
    ops = {court(ou): op for ou, op in operations(api)}
    for route, attendus in exiges.items():
        for ou, code in attendus.items():
            statut, nom = ou.split()
            op = ops.get(route, {})
            noeud = op.get("requestBody") if statut == "demande" else op.get("responses", {}).get(statut)
            contenu = (noeud or {}).get("content", {}).get("application/json", {})
            exemple = contenu.get("examples", {}).get(nom)
            if exemple is None:
                yield f"{route} : exemple « {nom} » attendu ({statut})"
            elif code and exemple["value"].get("code") != code:
                yield f"{route} : exemple « {nom} » : code {code} attendu"


def champs_rendus(api):
    """Chaque champ de chaque réponse réussie : sa route, son chemin, son nom et son schéma."""

    def parcourt(schema, ou, vus):
        if "$ref" in schema:
            nom = schema["$ref"].split("/")[-1]
            if nom not in vus:
                yield from parcourt(api["components"]["schemas"][nom], ou, vus | {nom})
        for mot in ("allOf", "oneOf", "anyOf"):
            for morceau in schema.get(mot, []):
                yield from parcourt(morceau, ou, vus)
        if "items" in schema:
            yield from parcourt(schema["items"], ou, vus)
        for nom, champ in schema.get("properties", {}).items():
            yield ou[0], f"{ou[1]}.{nom}", nom, champ
            yield from parcourt(champ, (ou[0], f"{ou[1]}.{nom}"), vus)

    for ou, op in operations(api):
        for code, reponse in op["responses"].items():
            for contenu in reponse.get("content", {}).values() if code[0] == "2" else ():
                yield from parcourt(contenu["schema"], (court(ou), court(ou)), frozenset())


def lectures_mal_rendues(api):
    """Un nom à la place d'un identifiant nu, et la commune là seulement où le modèle l'ouvre."""
    for route, ou, nom, champ in champs_rendus(api):
        objet = champ.get("items", champ)
        if nom in NOMMES and objet.get("format") == "uuid":
            yield f"{ou} : un identifiant sans nom"
        if nom == "commune" and route != COMMUNE:
            yield f"{ou} : la commune ne se lit que dans « {COMMUNE} » (A5)"


def champs_interdits(api):
    """Ce qu'un schéma de réponse ne montre jamais : une adresse trop tôt, une raison de trop."""
    for nom, (champs, raison) in INTERDITS.items():
        schema = api["components"]["schemas"].get(nom)
        if schema is None:
            yield f"schéma {nom} : absent du contrat"
            continue
        for c in sorted(champs & set(schema.get("properties", {}))):
            yield f"schéma {nom} : « {c} » en trop, {raison}"


def atteints(api, noeud):
    """Les références d'un morceau du contrat, et celles qu'elles entraînent."""
    vus, reste = set(), set(references(noeud))
    while reste:
        ref = reste.pop()
        vus.add(ref)
        if ref.startswith("#/components/schemas/"):
            schema = api["components"]["schemas"].get(ref.split("/")[-1], {})
            reste |= set(references(schema)) - vus
    return {r for r in vus if r.startswith("#/components/schemas/")}


def avertissements_mal_dits(api):
    """Un seul avertissement par acte : les faits et leurs risques, de quoi continuer, et la trace."""
    ops = {court(ou): op for ou, op in operations(api)}
    # La trace se lit avec l'acte : son schéma la porte, et une lecture rend ce schéma.
    schemas = api["components"]["schemas"]
    lus = {r.split("/")[-1] for r in atteints(api, [op for ou, op in ops.items() if ou[:4] == "GET "])}
    lus = {n for n in lus if "avertissements" in schemas[n].get("properties", {})}
    prevus = {
        cas: {s["situation"]: s["phrase"] for s in x["situations"]}
        for cas, x in schemas["Avertissement"].get("x-cas", {}).items()
    }
    montres = {}
    for route, op in ops.items():
        for code, reponse in op["responses"].items():
            for x in valeurs(reponse.get("content", {}).get("application/json", {})):
                if not isinstance(x, dict) or "code" not in x:
                    continue
                dit = x["code"] == "avertissement_a_lire"
                if dit != ("avertissement" in x):
                    yield f"{route} [{code}] : avertissement : le code et le champ vont ensemble"
                    continue
                if not dit:
                    continue
                a = x["avertissement"]
                cas, dites = a["cas"], a["situations"]
                montres.setdefault(route, []).append(cas)
                if code != "409" or x.get("raison") != cas:
                    yield f"{route} [{code}] : avertissement {cas} : un 409, et sa raison"
                if x["message"] != MESSAGE_D_AVERTISSEMENT:
                    yield f"{route} : avertissement {cas} : le message n'est pas celui de tous"
                if not re.fullmatch(r"[0-9a-f]{64}", a.get("empreinte", "")):
                    yield f"{route} : avertissement {cas} : rien à renvoyer pour dire ce qu'on a lu"
                ordre = [s["situation"] for s in dites if isinstance(s, dict)]
                if not ordre or set(ordre) - set(prevus.get(cas, {})):
                    yield f"{route} : avertissement {cas} : situations d'un autre cas"
                    continue
                if ordre != [s for s in prevus[cas] if s in ordre]:
                    yield f"{route} : avertissement {cas} : le plus grave d'abord, une fois chacun"
                for s in dites:
                    morceaux = re.split(r"\{\w+\}", prevus[cas][s["situation"]])
                    if not re.fullmatch(".+?".join(map(re.escape, morceaux)), s["phrase"]):
                        yield f"{route} : avertissement {cas} : phrase de « {s['situation']} » changée"
    for route, (cas, acte) in (*AVERTISSEMENTS_D_ABORD.items(), *AVERTISSEMENTS.items()):
        attendus = [paire[route][0] for paire in (AVERTISSEMENTS_D_ABORD, AVERTISSEMENTS) if route in paire]
        if sorted(montres.get(route, ())) != sorted(attendus):
            lu = "aucun" if cas not in montres.get(route, ()) else montres[route]
            yield f"{route} : avertissement {cas} attendu, {lu} montré"
        corps = ops[route].get("requestBody", {}).get("content", {}).values()
        if not any(a_le_champ(api, c["schema"], ["avertissement_lu"]) for c in corps):
            yield f"{route} : avertissement {cas} : rien pour dire qu'il est lu"
        if acte not in lus:
            yield f"{route} : avertissement {cas} : sa trace ne se lit pas avec l'acte, {acte}"
    for route in sorted(set(montres) - set(AVERTISSEMENTS)):
        yield f"{route} : avertissement hors de la liste du modèle"
    if set(schemas["SituationAvertie"]["enum"]) != {s for x in prevus.values() for s in x}:
        yield "avertissement : les situations du contrat ne sont pas celles de la liste"
    if set(schemas.get("CasAvertissement", {}).get("enum", [])) != set(prevus):
        yield "schéma CasAvertissement : la liste des avertissements est fermée"
    for cas, phrases in prevus.items():
        for situation, phrase in phrases.items():
            en_trop = set(re.findall(r"\{(\w+)\}", phrase)) - PARAMETRES - PARAMETRES_DE.get(cas, set())
            if en_trop:
                yield f"avertissement {cas}, « {situation} » : cite {', '.join(sorted(en_trop))}"
            if cas in CAS_DE_L_ADMINISTRATRICE and FERMES_A_L_ADMINISTRATRICE.search(phrase):
                yield f"avertissement {cas}, « {situation} » : un fait que l'administratrice ne lit pas"
            if mot := MOTS_DE_COMPTABLE.search(re.sub(r"\{\w+\}", "", phrase)):
                yield f"avertissement {cas}, « {situation} » : « {mot[0]} » n'est pas un mot de l'écran"


def phrases_qui_nomment(api):
    """§ 13, règle 7, ADR 0067 : la phrase d'un avertissement est scellée avec l'acte. Aucun nom n'y entre."""
    for cas, x in api["components"]["schemas"]["Avertissement"].get("x-cas", {}).items():
        for s in x["situations"]:
            if re.search(r"\{[^}]*(?:personne|nom(?!bre))[^}]*\}", s["phrase"]):
                yield f"avertissement {cas}, « {s['situation']} » : un paramètre nomme une personne (ADR 0067)"
    vus = list(objets_des_exemples(api))
    noms = {x["nom"] for _, x in vus if "personne" in x and isinstance(x.get("nom"), str)}
    cherche = re.compile(rf"\b(?:{'|'.join(sorted({re.escape(m) for n in noms for m in n.split()}))})\b")
    for ou, x in vus:
        if "situation" in x and cherche.search(x.get("phrase", "")):
            yield f"{ou} : avertissement, « {x['situation']} » : la phrase nomme une personne (ADR 0067)"


def refus_hors_des_cinq_cas(api):
    """Modèle, § 1 : un refus relève d'un des cinq cas. Un fait averti ne se refuse pas au même endroit."""
    refus = api["components"]["schemas"]["Refus"].get("x-cas-de-refus", {})
    if list(refus) != ["1", "2", "3", "4", "5"]:
        yield "refus : les cinq cas du modèle, et eux seuls"
    connus = [r for raisons in refus.values() for r in raisons]
    if doubles := sorted({r for r in connus if connus.count(r) > 1}):
        yield f"refus : dans deux cas à la fois, {', '.join(doubles)}"
    prevus = api["components"]["schemas"]["Avertissement"].get("x-cas", {})
    vus = set()
    for ou, op in operations(api):
        averties = {
            s["situation"]
            for paire in (AVERTISSEMENTS_D_ABORD, AVERTISSEMENTS)
            for s in prevus.get(paire.get(court(ou), ("",))[0], {}).get("situations", ())
        }
        for statut, reponse in op["responses"].items():
            if "$ref" in reponse:
                reponse = api["components"]["responses"][reponse["$ref"].split("/")[-1]]
            for contenu in reponse.get("content", {}).values() if statut[0] == "4" else ():
                for x in valeurs(contenu):
                    if x["code"] == "avertissement_a_lire":
                        continue
                    if x["code"] == "regle_non_respectee" and "raison" not in x:
                        yield f"{court(ou)} [{statut}] : une règle refuse sans dire sa raison"
                        continue
                    dit = x.get("raison", x["code"])
                    vus.add(dit)
                    if dit not in connus:
                        yield f"{court(ou)} [{statut}] : refus « {dit} » hors des cinq cas du modèle"
                    if dit in averties:
                        yield f"{court(ou)} [{statut}] : « {dit} » avertit, et refuse aussi"
    if inutiles := sorted(set(connus) - vus):
        yield f"refus classés que rien ne montre : {', '.join(inutiles)}"


def oublis_refuses(api):
    """A2, A3 : un motif oublié donne une mention, une pièce oubliée un avertissement. Jamais un refus."""
    for nom, champs in SANS_BLOQUER.items():
        requis = set(api["components"]["schemas"].get(nom, {}).get("required", []))
        for c in sorted(champs & requis):
            yield f"schéma {nom} : sans « {c} », l'acte serait refusé (A2, A3)"


def envois_mal_bornes(api):
    """Trop lent, trop lourd, mauvais format : trois réponses communes, là où elles peuvent venir."""
    for ou, op in operations(api):
        for statut, nom in ENVOIS.items():
            attendue = {"$ref": f"#/components/responses/{nom}"} if statut == "408" or "requestBody" in op else None
            if op["responses"].get(statut) != attendue:
                yield f"{court(ou)} : réponse {statut} {'commune attendue' if attendue else 'de trop'}"


def verifier_avertissements(api, modele):
    """La table fermée du modèle et le contrat disent les mêmes actes et les mêmes situations."""
    titre = "### Les avertissements"
    partie = modele.partition(titre)[2].partition("\n### ")[0]
    table = next((lignes for _, entetes, lignes in tables(partie) if entetes[0] == "Acte"), [])
    attendus = {x[0]: x[1].split(" ; ") for x in table}
    schemas = api["components"]["schemas"]
    lus = {
        x["acte"]: list(dict.fromkeys(s["modele"] for s in x["situations"]))
        for x in schemas["Avertissement"].get("x-cas", {}).values()
    }
    ecarts = [] if attendus else ["modèle, § 13 : table des avertissements illisible"]
    ecarts += [f"avertissement : « {a} » est au modèle, pas au contrat" for a in attendus if a not in lus]
    ecarts += [f"avertissement : « {a} » n'est pas au modèle" for a in lus if a not in attendus]
    for acte in attendus.keys() & lus.keys():
        if attendus[acte] != lus[acte]:
            ecarts.append(f"avertissement « {acte} » : {lus[acte]} au contrat, {attendus[acte]} au modèle")
    # Une mention est un mot du modèle, et se lit sur un acte.
    mentions = schemas.get("Mention", {}).get("x-mots", {})
    if set(mentions) != set(schemas.get("Mention", {}).get("enum", [""])):
        ecarts.append("mentions : chacune a son mot, et chaque mot sa mention")
    texte = re.sub(r"\s+", " ", modele).lower()
    ecarts += [f"mention « {m} » : absente du modèle" for m in mentions.values() if f"« {m.lower()} »" not in texte]
    return ecarts


def mandat_echu_mal_borne(api):
    """M2, M3 : plus aucun pouvoir après la fin du mandat, sauf remettre le dossier."""
    for nom, schema in api["components"]["schemas"].items():
        if "motif_urgence" in schema.get("properties", {}) and nom not in MOTIF_URGENCE:
            yield f"schéma {nom} : « motif_urgence » ne sert plus qu'à convoquer (M2)"
    remise = next(op for ou, op in operations(api) if court(ou) == REMISE)
    if "mandat_echu" in json.dumps(remise["responses"]):
        yield f"{REMISE} : la remise reste ouverte au syndic sortant (M3)"


def assemblees_mal_montrees(api):
    """Les états d'une assemblée se répondent, dans chaque exemple (G7, G17, G2, M21)."""
    vus = list(objets_des_exemples(api))
    lots = next((x["lots"] for _, x in vus if x.get("lots") and "quotites" in x["lots"][0]), ())
    voix = {x["numero"]: x["quotites"] for x in lots}
    for ou, x in vus:
        # Les bulletins de chacun se ferment quand le PV est parti à tous, pas avant.
        if "bulletins_fermes" in x:
            parti = "transmis_le" in x.get("proces_verbal", {})
            if x["bulletins_fermes"] != parti:
                yield f"{ou} : assemblée : « bulletins_fermes » et le PV transmis se contredisent"
            if parti and any("bulletins" in p.get("vote", {}) for p in x.get("points", ())):
                yield f"{ou} : assemblée : des bulletins après le PV transmis"
        # L'adresse sert à poster ce recommandé. Elle disparaît quand l'assemblée est tenue.
        if "canal" in x and "adresse" in x and x["canal"] != "recommande":
            yield f"{ou} : convocation : une adresse sans recommandé"
        if x.get("etat") in ("ouverte", "quorum_manque", "close"):
            if any("adresse" in q for q in x.get("convocation", {}).get("destinataires", ())):
                yield f"{ou} : convocation : une adresse après la séance"
        if "peut_voter" in x:
            if x["peut_voter"] == ("raison" in x):
                yield f"{ou} : votant {x['nom']} : une raison si, et seulement si, il ne vote pas"
            if x["voix"] != sum(voix.get(n, 0) for n in x["lots"]):
                yield f"{ou} : votant {x['nom']} : ses voix ne sont pas celles de ses lots"
        if "accepte" in x and x["accepte"] != ("piece" in x):
            yield f"{ou} : accord au courriel : une pièce pour accepter, aucune pour refuser"
        if str(x.get("mouvement", "")).startswith("correction_") and "present" not in x:
            if "heure_notee" not in x or "motif" not in x:
                yield f"{ou} : heure corrigée : l'heure notée et le motif vont avec"


def seance_mal_gardee(api):
    """G11, G21, § 13 : ce qui se lit en tenant la séance s'arrête au PV transmis, et ne se dit pas."""
    schemas = api["components"]["schemas"]
    reservee = schemas["AvertissementLu"].get("x-tenue-de-seance", {})
    if reservee != {"cas": VOTE, "situations": sorted(VOTE_RESERVE)}:
        yield "schéma AvertissementLu : « x-tenue-de-seance » nomme le cas et ses quatre situations (§ 13)"
    en_trop = set(schemas.get("VoixSansDroit", {"properties": {"absent": 0}})["properties"]) - VOIX_SANS_DROIT
    if en_trop:
        yield f"schéma VoixSansDroit : {', '.join(sorted(en_trop))} en trop, jamais le sens du vote (G11)"
    vus = list(objets_des_exemples(api))
    for ou, x in vus:
        if "par_moi" not in x or "tenue_par" not in x:
            continue
        tenue, transmis = x["par_moi"], x.get("bulletins_fermes", False)
        votes = [p["vote"] for p in x.get("points", ()) if "vote" in p]
        if any("sans_droit" in y for y in votes) and not (tenue or transmis):
            yield f"{ou} : assemblée : un vote nommé avant le PV transmis (G11)"
        if tenue and not transmis:
            continue
        if "observations_occupants" in x:
            yield f"{ou} : assemblée : les observations se lisent en tenant la séance, jusqu'au PV (G21)"
        if any("resultat_avec_ces_voix" in y for y in votes):
            yield f"{ou} : assemblée : le résultat avec ces voix, hors de la séance (G11)"
        for lu in (a for y in votes for a in y.get("avertissements", ())):
            if lu["cas"] == VOTE and VOTE_RESERVE & {s["situation"] for s in lu["situations"]}:
                yield f"{ou} : assemblée : la trace d'un vote, hors de la séance (§ 13, règle 7)"


def litiges_mal_dits(api):
    """C15, A2 : la fin d'un litige se lit avec lui, et la partie adverse ne lit rien d'une pièce."""
    schemas = api["components"]["schemas"]
    lecteurs = (
        ("x-partie-adverse", CACHES_A_LA_PARTIE_ADVERSE),
        ("x-comptable-externe", CACHES_AU_COMPTABLE_EXTERNE),
    )
    for marque, table in lecteurs:
        for nom, caches in table.items():
            schema = schemas.get(nom, {"properties": {}})
            if schema.get(marque) != caches:
                yield f"schéma {nom} : « {marque} » nomme {', '.join(caches)} (C15)"
            if absents := sorted(set(caches) - set(schema["properties"])):
                yield f"schéma {nom} : « {marque} » nomme {', '.join(absents)}, qui n'y est pas (C15)"
            if exiges := sorted(set(caches) & set(schema.get("required", []))):
                yield f"schéma {nom} : {', '.join(exiges)} exigé, son absence se verrait (C15)"
    for nom, caches in CACHES_A_LA_PARTIE_ADVERSE.items():
        # Une charge se lit par tous : sa pièce, si elle est privée, se dit par « piece_reservee ».
        dites = {"piece", "piece_reservee"} if nom in AVEC_PIECE_RESERVEE else set()
        schema = schemas.get(nom, {"properties": {}})
        if autres := sorted(c for c in schema["properties"] if "piece" in c and c not in {*caches, *dites}):
            yield f"schéma {nom} : {', '.join(autres)} : une pièce hors de « x-partie-adverse » (C15)"
    for nom, attendues in ISSUES_PAR_SCHEMA.items():
        if set(schemas[nom]["properties"].get("issue", {}).get("enum", ())) != attendues:
            yield f"schéma {nom} : « issue » : {', '.join(sorted(attendues))} (C15)"
    for nom in ("LitigeDemande", "Litige"):
        role = schemas[nom]["properties"]["role"]
        dit = "demande de départ" in role.get("description", "")
        if not dit or set(role.get("enum", ())) != {"demandeur", "defendeur"}:
            yield f"schéma {nom} : « role » : celui de l'ACP dans la demande de départ, l'un des deux (C15)"
    for nom, schema in schemas.items():
        if any(c.startswith("dispens") for c in schema.get("properties", {})):
            yield f"schéma {nom} : la dispense se calcule, elle ne se saisit pas et ne se lit pas (C14)"
    if set(schemas["JugementDemande"]["properties"]["effet"]["enum"]) != EFFETS:
        yield "schéma JugementDemande : l'issue du litige et l'effet sur la décision se disent à part (C15)"
    for ou, x in objets_des_exemples(api):
        if "montant_centimes" in x and x.get("etat") == "en_vigueur" and "issue" not in x:
            yield f"{ou} : un litige en vigueur dit son issue (C15)"
        if not {"issue", "objet"} <= set(x):
            continue
        fins, jugements = x.get("fins", []), x.get("jugements", [])
        actes = {a["identifiant"]: a for a in (*fins, *jugements)}
        gardes = [a for a in actes.values() if a["etat"] == "en_vigueur"]
        if len(gardes) > 1:
            yield f"{ou} : litige : deux actes en vigueur y mettent fin (C15)"
        attendue = gardes[0].get("issue", "termine_sans_jugement") if gardes else "en_cours"
        if attendue == "sans_changement":
            attendue = "termine_sans_issue"
        if x["issue"] != attendue:
            yield f"{ou} : litige : issue {x['issue']}, {attendue} attendue (C15)"
        for a in actes.values():
            remplacant = actes.get(a.get("remplace_par"))
            if (a["etat"] == "remplace") != (remplacant is not None):
                yield f"{ou} : litige : l'acte remplacé et celui qui le remplace se lisent tous les deux (A2)"
            elif remplacant and remplacant["depose_le"] <= a["depose_le"]:
                yield f"{ou} : litige : le second acte se dépose après le premier (A2)"
            if (a["etat"] == "annule") != ("annule_le" in a):
                yield f"{ou} : litige : l'acte annulé dit quand (A2)"
    ops = {court(ou): op for ou, op in operations(api)}
    for x in valeurs(ops["POST /acps/{acp}/jugements"]["requestBody"]["content"]["application/json"]):
        if ("issue" in x) != bool({"litige", "numero_de_role"} & set(x)):
            yield "jugement : l'issue va avec le litige cité, et avec lui seul (C15)"
        if ("effet" in x) != bool({"decision", "vise"} & set(x)):
            yield "jugement : l'effet va avec la décision citée, et avec elle seule (A7)"
    lecture = ops["GET /acps/{acp}/litiges"]["responses"]["200"]["content"]["application/json"]
    exemples = {n: e["value"]["elements"] for n, e in lecture.get("examples", {}).items()}
    if "partie_adverse" not in exemples:
        yield "GET /acps/{acp}/litiges : la lecture par la partie adverse n'est pas montrée (C15)"
    if not any(x.get("issue") == "termine_sans_issue" for elements in exemples.values() for x in elements):
        yield "GET /acps/{acp}/litiges : un litige terminé sans issue se montre (C15)"
    for nom, elements in exemples.items():
        connus = {x["identifiant"]: x for x in elements}
        for x in elements:
            if (x["etat"] == "remplace") != (x.get("remplace_par") in connus):
                yield f"litiges, {nom} : le litige corrigé et celui qui le corrige se lisent tous les deux (A2)"
            en_trop = sorted({"issue", "fins", "jugements", "pieces", "charges"} & set(x))
            if x["etat"] == "remplace" and en_trop:
                yield f"litiges, {nom} : un litige corrigé n'a plus d'effet : {', '.join(en_trop)} (C15)"
            if x.get("litige_d_avant", x["identifiant"]) not in connus:
                yield f"litiges, {nom} : le recours cite un litige qui se lit (C15)"
            avant = connus.get(x.get("litige_d_avant"), x)
            if x["role"] != connus.get(avant.get("remplace_par"), avant)["role"]:
                yield f"litiges, {nom} : le recours garde le rôle du litige d'avant, même corrigé (C15)"
            for objet in (x, *x.get("fins", []), *x.get("jugements", [])):
                dits = sorted({"avertissements", "charges", "mentions", "pieces"} & set(objet))
                if nom == "partie_adverse" and dits:
                    yield f"litige lu par la partie adverse : {', '.join(dits)} (C15)"
            for fin in x.get("fins", ()) if nom != "partie_adverse" else ():
                if bool(fin.get("pieces")) == ("sans_piece" in fin.get("mentions", ())):
                    yield "litige : une fin a sa pièce, ou la marque « sans pièce » (A3)"


def partie_adverse_mal_refusee(api, modele):
    """C14, C15 : le syndic partie adverse reçoit une seule phrase, avant toute lecture des charges."""
    if PARTIE_ADVERSE not in " ".join(modele.split()):
        yield "syndic partie adverse : la phrase n'est plus celle du modèle (C15)"
    ops = {court(ou): op for ou, op in operations(api)}
    for ou, ordre in ORDRE_DES_REFUS.items():
        refus = [
            x
            for reponse in ops[ou]["responses"].values()
            for x in valeurs(reponse.get("content", {}).get("application/json", {}))
            if isinstance(x, dict) and x.get("raison") == "syndic_partie_adverse"
        ]
        if not refus or any(f"{x['message']} {x['action']}" != PARTIE_ADVERSE for x in refus):
            yield f"{ou} : syndic partie adverse : « {PARTIE_ADVERSE} » (C15)"
        if any({"champ", "article"} & set(x) for x in refus):
            yield f"{ou} : syndic partie adverse : le refus ne nomme aucun champ, il dirait quelle charge (C15)"
        dit = ops[ou].get("description", "").lower().partition("ordre")[2]
        rangs = [dit.find(mot) for mot in ordre]
        if -1 in rangs or rangs != sorted(rangs):
            yield f"{ou} : l'ordre des refus : {', '.join(ordre)} (C14, C15)"


def decisions_attaquees_mal_dites(api):
    """C15, G17 : la décision attaquée, facultative et bornée, se lit sur le litige, partie adverse comprise."""
    schemas = api["components"]["schemas"]
    for nom in ("LitigeDemande", "Litige"):
        champ = schemas[nom]["properties"].get("decisions_attaquees", {})
        if not (champ.get("minItems") == 1 and "maxItems" in champ and champ.get("uniqueItems")):
            yield f"schéma {nom} : « decisions_attaquees », une ou plusieurs, bornée, sans doublon (C15)"
        if "decisions_attaquees" in schemas[nom].get("required", ()):
            yield f"schéma {nom} : « decisions_attaquees » exigé : ne pas la citer n'empêche rien (C15)"
    ops = {court(ou): op for ou, op in operations(api)}
    lecture = ops["GET /acps/{acp}/litiges"]["responses"]["200"]["content"]["application/json"]["examples"]
    lus = {
        n: {x["identifiant"]: x.get("decisions_attaquees") for x in e["value"]["elements"]} for n, e in lecture.items()
    }
    vue, entiere = lus.get("partie_adverse", {}), lus.get("conseil", {})
    if not any(vue.values()) or any(entiere.get(i, d) != d for i, d in vue.items()):
        yield "litiges, partie_adverse : la décision attaquée se lit comme pour les autres (C15)"


def mois_apres(jour, nombre):
    """Le même jour, des mois plus tard ; s'il manque, le dernier du mois (G17)."""
    an, rang = divmod(jour.year * 12 + jour.month - 1 + nombre, 12)
    dernier = (date(an + rang // 11, (rang + 1) % 12 + 1, 1) - timedelta(days=1)).day
    return date(an, rang + 1, min(jour.day, dernier))


def votes_retenus_mal_dits(api):
    """G17, § 9 : jusqu'à quand un litige retient les votes notés, lui seul, et la même valeur pour tous."""
    schemas = api["components"]["schemas"]
    champ = schemas["Litige"]["properties"].get("votes_retenus", {})
    if "« Le terme ordinaire vaut s'il est plus tard. »" not in champ.get("description", ""):
        yield "schéma Litige : « votes_retenus » dit que le terme ordinaire vaut s'il est plus tard (G17)"
    if "votes_retenus" in schemas["Litige"].get("required", ()):
        yield "schéma Litige : « votes_retenus » exigé, un litige peut ne rien retenir (G17)"
    if "« votes_retenus »" not in schemas["DossierVente"]["properties"]["litiges"]["description"]:
        yield "schéma DossierVente : « votes_retenus » se dit absent (C7)"
    for ou, x in objets_des_exemples(api):
        if "votes_retenus" in x and not ou.startswith("GET /acps/{acp}/litiges "):
            yield f"{ou} : « votes_retenus » ne se lit que sur les litiges (C7)"
    ops = {court(ou): op for ou, op in operations(api)}
    lecture = ops["GET /acps/{acp}/litiges"]["responses"]["200"]["content"]["application/json"]["examples"]
    lus, sortes = {}, set()
    for nom, exemple in lecture.items():
        elements = {x["identifiant"]: x for x in exemple["value"]["elements"]}
        lus[nom] = {i: x.get("votes_retenus") for i, x in elements.items()}
        for x in elements.values():
            lignes = x.get("votes_retenus", ())
            sortes |= {(x["etat"], cle) for ligne in lignes for cle in ligne}
            if lignes and not {"decisions_attaquees", "litige_d_avant"} & set(x):
                yield f"litiges, {nom} : un litige qui ne vise aucune assemblée ne retient rien (G17)"
            visees = [ligne["assemblee"] for ligne in lignes]
            if len(set(visees)) < len(visees):
                yield f"litiges, {nom} : une assemblée visée se dit une fois (G17)"
            if x["etat"] == "remplace":
                second = elements.get(x.get("remplace_par"), {}).get("votes_retenus", ())
                if any("en_cours" in ligne for ligne in lignes) or {v["assemblee"] for v in second} & set(visees):
                    yield f"litiges, {nom} : remplacé, il ne dit que l'assemblée que le second ne vise plus (G17)"
                continue
            depuis = debut_du_mois(x)
            attendu = {"dernier_jour": str(mois_apres(depuis, 1))} if depuis else {"en_cours": True}
            for ligne in lignes:
                if {cle: v for cle, v in ligne.items() if cle != "assemblee"} != attendu:
                    yield f"litiges, {nom} : votes retenus : {attendu} attendu (G17)"
    if not {("en_vigueur", "en_cours"), ("en_vigueur", "dernier_jour"), ("remplace", "dernier_jour")} <= sortes:
        yield "litiges : « votes_retenus » se montre en cours, après une fin et après un remplacement (G17)"
    vue, entiere = lus.get("partie_adverse", {}), lus.get("conseil", {})
    if not any(vue.values()) or any(entiere.get(i, d) != d for i, d in vue.items()):
        yield "litiges, partie_adverse : « votes_retenus » se lit comme pour les autres (G17)"


def debut_du_mois(litige):
    """Le jour où part le mois : la première inscription de la fin en vigueur. Un jugement après une fin est neuf."""
    for actes in (litige.get("jugements", ()), litige.get("fins", ())):
        acte = next((a for a in actes if a["etat"] == "en_vigueur"), None)
        while acte:
            premier, acte = acte, next((a for a in actes if a.get("remplace_par") == acte["identifiant"]), None)
            if not acte:
                return date.fromisoformat(premier["depose_le"][:10])
    return None


def fin_des_votes_mal_dite(api, modele):
    """G17, § 9 : l'annonce avant l'effacement, à une personne, et mes votes avec leur fin."""
    ligne = re.search(r"^\| Procès-verbal pas transmis,[^|]*\| « (.*?) » \|", modele, re.M)
    if not ligne:
        yield "modèle, § 9 : l'annonce « Procès-verbal pas transmis » est introuvable"
        return
    jour, mois, an = re.search(r"s'effacent le (\d+) (\w+) (\d{4})", ligne[1]).groups()
    veille = date(int(an), MOIS.index(mois) + 1, int(jour)) - timedelta(days=1)
    dit = api["components"]["schemas"]["Annonce"]["properties"]["nature"]["description"]
    dit = dit.partition("« pv_pas_transmis »")[2]
    rangs = [dit.find(x) for x in ("tient la séance", "le syndic en fonction", "l'administratrice")]
    if -1 in rangs or rangs != sorted(rangs):
        yield "annonce pv_pas_transmis : qui tient la séance, à défaut le syndic, à défaut l'administratrice (G17)"
    for ou, x in objets_des_exemples(api):
        if x.get("nature") == "pv_pas_transmis":
            if x["texte"] != ligne[1]:
                yield f"{ou} : annonce pv_pas_transmis : le texte n'est pas celui du modèle (§ 9)"
            if "a_poster" in x:
                yield f"{ou} : annonce pv_pas_transmis : à une seule personne, jamais à poster par d'autres (G17)"
            if not x["en_tete"] or x.get("en_tete_jusqu_au") != str(veille):
                yield f"{ou} : annonce pv_pas_transmis : en tête jusqu'à la veille de l'effacement (§ 9)"
        for vote in x.get("mes_votes", ()) if "usages" in x else ():
            if "garde_jusqu_au" in vote and "retenu_par_un_litige" not in vote:
                if vote["garde_jusqu_au"] < str(mois_apres(date.fromisoformat(vote["assemblee_du"]), 5)):
                    yield f"{ou} : {x['nom']} : un vote noté se garde cinq mois au moins (G17)"
            elif "garde_jusqu_au" in vote or "retenu_par_un_litige" not in vote:
                yield f"{ou} : {x['nom']} : un vote dit sa fin, ou le litige qui le retient (FR-045)"
        for u in x.get("usages", ()):
            dits = " ".join((u["lecteurs"], u["duree"]))
            if u["sorte"] == "assemblees" and not (
                all(f"{q} : " in u["lecteurs"] and f"{q} : " in u["duree"] for q in ("Procès-verbal", "départ"))
                and "chacun son seul vote" in dits
                and "cinq mois" in dits
            ):
                yield f"{ou} : {x['nom']} : le procès-verbal et les votes notés, lecteurs et durée à part (FR-045)"
            if u["sorte"] == "litiges" and not re.search(
                r"partie adverse lit le litige, sans ses pièces ni ses liens.*comptable externe ne le lit pas", dits
            ):
                yield f"{ou} : {x['nom']} : ce que la partie adverse et le comptable externe lisent d'un litige (C15)"


def liens_et_pieces_mal_caches(api, modele):
    """C14, C15 : une charge et son litige, une pièce privée. Ce qui se cache ne se devine pas."""
    schemas = api["components"]["schemas"]
    if PIECE_PRIVEE not in " ".join(modele.split()):
        yield "pièce privée : le texte n'est plus celui du modèle (C15)"
    for nom in AVEC_PIECE_RESERVEE:
        champ = schemas[nom]["properties"].get("piece_reservee", {})
        if champ.get("const") is not True or f"« {PIECE_PRIVEE} »" not in champ.get("description", ""):
            yield f"schéma {nom} : « piece_reservee », toujours vrai, avec le texte de C15"
        if {"piece", "piece_reservee"} & set(schemas[nom].get("required", [])):
            yield f"schéma {nom} : une pièce ou sa marque exigée (C15)"
    ops = {court(ou): op for ou, op in operations(api)}
    refus = ops["GET /acps/{acp}/pieces/{piece}"]["responses"]["403"]["content"]["application/json"]
    if autres := sorted({x.get("raison") for x in valeurs(refus)} - REFUS_DE_PIECE):
        yield f"lien direct vers une pièce : {', '.join(map(str, autres))} : une pièce privée répond comme une inconnue"
    for ou, x in objets_des_exemples(api):
        if {"piece", "piece_reservee"} <= set(x):
            yield f"{ou} : la pièce, ou qu'elle est privée, jamais les deux (C15)"
        if x.get("erreur") == "issue_d_un_proces":
            if ("origine" in x) != ("charges" in x):
                yield f"{ou} : écriture corrective d'un procès : l'origine et les charges, ou aucune des deux (C15)"
        elif "erreur" in x and ("origine" not in x or "charges" in x):
            yield f"{ou} : écriture corrective : son origine, et jamais de charge liée hors d'un procès (C19)"

    def lus(route):
        reponse = ops[route]["responses"]["200"]["content"]["application/json"]
        return {n: e["value"] for n, e in reponse.get("examples", {}).items()}

    # Le même acte, lu par qui voit le lien puis par qui ne le voit pas : tout le reste est pareil.
    charges = {n: x["elements"] for n, x in lus("GET /acps/{acp}/charges").items()}
    entier = {x["identifiant"]: x for x in charges.get("litige_lie", ())}
    if not any("litige" in x for x in entier.values()):
        yield "charges : le lien avec un litige n'est montré à personne (C15)"
    for lecteur in ("partie_adverse", "comptable_externe"):
        vues = {x["identifiant"]: x for x in charges.get(lecteur, ())}
        if set(vues) != set(entier):
            yield f"charges, {lecteur} : les mêmes charges que « litige_lie » (C15)"
        if any("litige" in x for x in vues.values()):
            yield f"charges, {lecteur} : le lien avec un litige se lit (C15)"
        for i in set(vues) & set(entier):
            if any(vues[i].get(c) != entier[i].get(c) for c in ("etat", "libelle", "centimes", "date", "exercice")):
                yield f"charges, {lecteur} : le montant et l'état restent les mêmes (C15)"
    parts = lus("GET /acps/{acp}/ma-part")
    vue, montree = (
        [e for e in parts.get(n, {}).get("ecritures_correctives", ()) if e["erreur"] == "issue_d_un_proces"]
        for n in ("partie_adverse", "litige_lie")
    )
    if not vue or any({"charges", "origine"} & set(e) for e in vue):
        yield "ma part, partie_adverse : une écriture corrective, sans son origine ni la charge liée (C15)"
    if not montree or any({"charges", "origine"} - set(e) for e in montree):
        yield "ma part, litige_lie : une écriture corrective, avec son origine et la charge liée (C15)"
    for x in valeurs(ops["POST /acps/{acp}/litiges"]["requestBody"]["content"]["application/json"]):
        if "charges_retirees" in x and "remplace" not in x:
            yield "litige : une charge se retire en remplaçant le litige, jamais autrement (C14)"


# S1, T10 : la seule sorte de pièce que chaque motif de fin ouvre à l'administratrice qui peut confirmer.
PIECE_DE_FIN_OUVERTE = {
    "revocation": "proces_verbal",
    "demission": "lettre_de_demission",
    "deces": "acte_de_deces",
}
PIECES_DE_FIN_PRIVEES = ("lettre_de_demission", "acte_de_deces")


def pieces_de_fin_mal_montrees(api):
    """T10, S1 : une lettre de démission et un acte de décès ont leur nature, et restent privés."""
    schemas = api["components"]["schemas"]
    liste = next(op for ou, op in operations(api) if court(ou) == "GET /acps/{acp}/pieces")
    filtre = next(p["schema"] for p in liste["parameters"] if p.get("name") == "nature")
    listes = [(n, schemas[n]["properties"]["nature"]) for n in ("PieceDemande", "Piece", "PieceDuDossier")]
    listes += [("FinAConfirmer", schemas["FinAConfirmer"]["properties"]["nature_de_la_piece"])]
    for ou, champ in (*listes, ("filtre des pièces", filtre)):
        for nature in PIECES_DE_FIN_PRIVEES:
            if nature not in champ["enum"]:
                yield f"{ou} : la nature « {nature} » manque (T10)"
    choix = schemas["PieceDemande"]["properties"]["lisible_par"].get("description", "")
    for nature in PIECES_DE_FIN_PRIVEES:
        if f"« {nature} »" not in choix:
            yield f"PieceDemande : « lisible_par » ne dit pas qu'il est refusé avec « {nature} » (T10)"
    vus = list(objets_des_exemples(api))
    preparees = {
        x["piece"]: PIECE_DE_FIN_OUVERTE[x["motif"]]
        for _, x in vus
        if x.get("motif") in {"demission", "deces"} and "piece" in x
    }
    for ou, x in vus:
        if x.get("nature") in PIECES_DE_FIN_PRIVEES and x.get("visibilite", "privee") != "privee":
            yield f"{ou} : {x['nature']} : toujours privée (T10)"
        if "visibilite" in x and x["nature"] != preparees.get(x.get("identifiant"), x["nature"]):
            yield f"{ou} : pièce d'une fin de mandat : une autre nature (T10)"


# C15 : ce que lit qui donne l'accord. Rien d'autre du litige.
JUGEMENT_LU = {
    "identifiant", "inscrit_le", "numero_de_role", "role", "le", "texte", "issue", "decision", "effet",
    "piece", "empreinte",
}  # fmt: skip


def accords_mal_dits(api):
    """C15 : un jugement qui attend un accord. Ce que lit qui le donne, et ce que lisent les autres."""
    schemas = api["components"]["schemas"]
    lu = schemas.get("JugementAConfirmer", {"properties": {}})
    if set(lu["properties"]) != JUGEMENT_LU or lu.get("additionalProperties") is not False:
        yield f"schéma JugementAConfirmer : {', '.join(sorted(JUGEMENT_LU))}, et rien d'autre (C15)"
    if absents := sorted({"role", "piece", "empreinte"} - set(lu.get("required", ()))):
        yield f"schéma JugementAConfirmer : {', '.join(absents)} se lit toujours (C15)"
    if "jugements_a_confirmer" in schemas["Acp"].get("required", ()):
        yield "schéma Acp : « jugements_a_confirmer » exigé, son absence se verrait (C15)"
    marque = schemas["Litige"]["properties"].get("jugement_en_attente", {})
    if marque.get("const") is not True or "jugement_en_attente" in schemas["Litige"].get("required", ()):
        yield "schéma Litige : « jugement_en_attente » : vrai ou absent (C15)"
    if "jugement_en_attente" in schemas["Litige"].get("x-partie-adverse", ()):
        yield "schéma Litige : la partie adverse lit aussi qu'un jugement attend (C15)"
    for ou, x in objets_des_exemples(api):
        for j in x.get("jugements_a_confirmer", ()):
            if ("decision" in j) != ("effet" in j) or not {"issue", "decision"} & set(j):
                yield f"{ou} : jugement à confirmer : l'issue, ou la décision et son effet (C15, A7)"
            if j["identifiant"] in {a["identifiant"] for a in x.get("jugements", ())}:
                yield f"{ou} : jugement à confirmer : il ne se lit pas encore avec les autres (C15)"
        if "a_confirmer" in x and "empreinte" in x and set(x) != {"a_confirmer", "empreinte"}:
            yield f"{ou} : accord sur un jugement : ce qui est inscrit ne se renvoie pas (C15)"


def fins_de_mandat_mal_dites(api):
    """T10 : la fin d'un titre de syndic à deux, et ce que lit qui la confirme."""
    schemas = api["components"]["schemas"]
    motifs = [
        schemas[nom]["properties"].get(champ, {}).get("enum")
        for nom, champ in (("Cloture", "motif"), ("FinAConfirmer", "motif"), ("Titre", "motif_de_fin"))
    ]
    if any(m != motifs[0] for m in motifs) or "dissolution" not in motifs[0]:
        yield "fin d'un titre : les mêmes motifs partout, dissolution comprise (T10)"
    if {"motif", "nature_de_la_piece"} - set(schemas["FinAConfirmer"]["required"]):
        yield "schéma FinAConfirmer : le motif et la sorte de pièce se lisent toujours (T10)"
    if "effet" in schemas["FinAConfirmer"]["required"] or "effet" in schemas["Cloture"].get("required", ()):
        yield "fin de mandat : la pièce peut ne dire aucun jour (T10)"
    for ou, x in objets_des_exemples(api):
        if "nature_de_la_piece" in x:
            ouverte = PIECE_DE_FIN_OUVERTE.get(x["motif"]) == x["nature_de_la_piece"]
            if ("piece" in x) != ouverte or ("piece_reservee" in x) == ("piece" in x):
                yield f"{ou} : fin à confirmer : la pièce de ce motif s'ouvre, toute autre est réservée (S1, T10)"
        if "piece_de_fin" in x and "piece_de_fin_reservee" in x:
            yield f"{ou} : titre clos : la pièce de sa fin, ou qu'elle est réservée, jamais les deux (T10)"
        fin = x.get("fin_a_confirmer")
        if fin and "sans_quorum" in fin.get("mentions", ()) and fin.get("motif") != "revocation":
            yield f"{ou} : fin à confirmer : une mention de vote, sans vote (T10)"
        if "motif" in x and "a_confirmer" in x and "piece" in x:
            yield f"{ou} : confirmer une fin ne renvoie pas la pièce (S1, T10)"
        if x.get("motif") == "erreur_de_saisie" and "preparer" in x and "effet" in x:
            yield f"{ou} : une erreur de saisie ne dit aucun jour (T10)"
        if x.get("motif") in {"revocation", "dissolution"} and not {"a_confirmer", "preparer", "identifiant"} & set(x):
            yield f"{ou} : un mandat de syndic ne se clôt pas en un geste (T10)"


def mes_donnees_mal_dites(api):
    """FR-045 : chaque sorte de données y est, une fois. Un avertissement sans phrase : les votes seuls."""
    sortes = api["components"]["schemas"]["UsageDeMesDonnees"]["properties"]["sorte"]["enum"]
    for ou, x in objets_des_exemples(api):
        if "usages" not in x:
            continue
        if [u["sorte"] for u in x["usages"]] != sortes or "avertissements" not in sortes:
            yield f"{ou} : {x['nom']} : chaque sorte de données, une fois, dans l'ordre"
        for u in x["usages"]:
            if not u.get("base"):
                yield f"{ou} : {x['nom']}, {u['sorte']} : sur quelle base ? (FR-045)"
        for a in x.get("avertissements", ()):
            if "situations" not in a and a["cas"] != VOTE:
                yield f"{ou} : {x['nom']} : un avertissement sans ses phrases, hors des votes"


def assemblees_remplacees_mal_montrees(api):
    """A2 : une assemblée remplacée avant l'envoi dit par laquelle, et n'a rien envoyé."""
    for ou, x in objets_des_exemples(api):
        if (x.get("etat") == "remplacee") != ("remplace_par" in x) and ("tenue_par" in x):
            yield f"{ou} : assemblée : « remplacee » et « remplace_par » vont ensemble (A2)"
        if x.get("etat") == "remplacee" and "convocation" in x:
            yield f"{ou} : une assemblée remplacée a sa convocation : seule une assemblée pas encore envoyée se remplace"


def decisions_d_ailleurs_mal_dites(api):
    """A8 : une décision prise hors de KoproGo se dit avec son PV et son jour ; la marque ne va pas sans elle."""
    for ou, x in objets_des_exemples(api):
        if ("seuil_piece" in x) != ("seuil_assemblee_le" in x):
            yield f"{ou} : le PV du seuil et le jour de l'assemblée vont ensemble (A8)"
        fonde = x.get("fondement", {})
        ailleurs = isinstance(fonde, dict) and fonde.get("nature") == "decision_anterieure"
        mentions = x.get("mentions", ())
        if ailleurs and not {"decision", "piece"} <= set(fonde) and "fondement_a_preciser" not in mentions:
            yield f"{ou} : décision prise ailleurs : ni jour ni PV, et pas de « fondement à préciser » (A8, B2)"
        if "assemblee_hors_de_koprogo" in mentions and not (ailleurs or {"seuil_piece", "decision_anterieure"} & set(x)):
            yield f"{ou} : marqué hors de KoproGo, sans décision prise ailleurs (A8)"


def titres_nes_mal_dits(api):
    """T10 : le jour de l'assemblée et qui l'a convoquée, à l'administratrice seule, avant de confirmer."""
    duo = {"assemblee_le", "convoquee_par"}
    for ou, x in objets_des_exemples(api):
        if x.get("nature") != "syndic" or x.get("source") != "decision":
            continue
        if ("a_confirmer" in x or x.get("etat") == "a_confirmer" or "personne" in x) and duo - set(x):
            yield f"{ou} : titre de syndic : le jour de l'assemblée et qui l'a convoquée se disent (T10)"
    for ou, op in operations(api):
        if court(ou).startswith("GET /moi") and any(f'"{c}"' in json.dumps(op["responses"]) for c in duo):
            yield f"{court(ou)} : le jour de l'assemblée se lit par l'administratrice seule (T10)"
    if "document" not in api["components"]["schemas"]["PvSigne"]["required"]:
        yield "schéma PvSigne : « document » dit quel texte est signé (G17)"


def refus_de_securite_mal_dits(api):
    """Homonymes, origine étrangère, pièce altérée : chaque refus à sa place, sans rien de plus."""
    ops = {court(ou): op for ou, op in operations(api)}
    for route, op in ops.items():
        for statut, reponse in op["responses"].items():
            for x in valeurs(reponse.get("content", {}).get("application/json", {})) if statut[0] == "4" else ():
                if ("homonymes" in x) != (x.get("code") == "homonymes_a_voir"):
                    yield f"{route} [{statut}] : homonymes : le code et la liste vont ensemble (A5)"
                if "homonymes" in x and route != "POST /personnes":
                    yield f"{route} [{statut}] : homonymes montrés ailleurs qu'à l'inscription (A5)"
                for h in x.get("homonymes", ()):
                    if "commune" not in h or h["nom"] == "Personne effacée":
                        yield f"{route} [{statut}] : homonyme sans sa commune, ou effacé (A5)"
    for route in SANS_SESSION_LUE:
        if not ops[route]["responses"].get("403", {}).get("$ref", "").endswith("/OrigineRefusee"):
            yield f"{route} : le refus d'une origine étrangère manque (SEC-016)"
    for route in PIECE_ALTEREE:
        dits = valeurs(ops[route]["responses"].get("409", {}).get("content", {}).get("application/json", {}))
        if "piece_alteree" not in [x.get("code") for x in dits]:
            yield f"{route} : le refus d'une pièce altérée manque (SEC-007)"


def dossiers_mal_montres(api):
    """La preuve, les annonces, la passation et la vente disent leur état sans se contredire."""
    schemas = api["components"]["schemas"]
    if "piece" not in schemas.get("TypeActe", {}).get("enum", ()):
        yield "schéma TypeActe : une liste fixe, avec « piece » (A1)"
    for nom, champs in ENTREES_DE_LA_PREUVE.items():
        schema = schemas[nom]
        if set(schema["properties"]) != champs or schema.get("additionalProperties") is not False:
            yield f"schéma {nom} : {', '.join(sorted(champs))}, et rien d'autre (A1)"
    lues = api["paths"]["/api/v1/acps/{acp}/annonces"]["get"]["responses"]["200"]["content"]
    for nom, exemple in lues["application/json"].get("examples", {}).items():
        if nom != "conseil" and any("a_poster" in z for z in exemple["value"]["elements"]):
            yield f"annonces, {nom} : « a_poster » est absent pour ce lecteur (S4)"
    for ou, x in objets_des_exemples(api):
        if "intacte" in x and x["intacte"] == ("premiere_rupture" in x):
            yield f"{ou} : preuve : une rupture se montre si, et seulement si, elle existe"
        if "en_tete_jusqu_au" in x and not x["en_tete"]:
            yield f"{ou} : annonce {x['nature']} : une date en tête, sans être en tête"
        if x.get("nature") == "avoir_rendu":
            if MONTANT.search(x["texte"]) or re.search(r"\b[A-Z]{2}\d\d", x["texte"]):
                yield f"{ou} : annonce {x['nature']} : ni montant, ni IBAN"
        rangs = [not z["en_tete"] for z in x.get("elements", ()) if isinstance(z, dict) and "en_tete" in z]
        if rangs != sorted(rangs):
            yield f"{ou} : annonces : celles en tête viennent d'abord"
        if "en_retard" in x and x.get("etat") == "remise" and x["manquants"]:
            if "remise" not in {a["cas"] for a in x.get("avertissements", ())}:
                yield f"{ou} : passation : remise avec un élément vide, sans avertissement lu"
        if "en_retard" in x and "manquants" in x and "elements" not in x:
            # Après 90 jours : la sorte de ce qui manque et la date limite, rien d'autre (M3).
            if set(x) - APRES_LA_LECTURE:
                yield f"{ou} : passation après la lecture : {', '.join(sorted(set(x) - APRES_LA_LECTURE))} en trop"
            remise = x["etat"] == "remise"
            if not (remise or x["en_retard"]) or remise != ("remise_le" in x):
                yield f"{ou} : passation après la lecture : en retard, et remise si elle a son jour"
            avertie = "remise" in {a["cas"] for a in x.get("avertissements", ())}
            if "remise_le" in x and x["remise_le"][:10] <= x["echeance"] and not avertie:
                yield f"{ou} : passation après la lecture : une remise après l'échéance, ou d'abord incomplète"
            if remise and "remise_le" in x and x["en_retard"] != (x["remise_le"][:10] > x["echeance"]):
                yield f"{ou} : passation après la lecture : le retard se lit encore après la remise"
        if x.get("remise_attendue") is False:
            # Décès ou dissolution : personne ne remet, rien n'est en retard, le dossier se lit quand même (M3).
            en_trop = sorted({"echeance", "lecture_jusqu_au", "remise_le", "sortant"} & set(x))
            if en_trop or x["en_retard"] or x["etat"] != "ouverte":
                yield f"{ou} : passation sans remise attendue : ni échéance, ni retard, ni personne sortante (M3)"
        elif "elements" in x and "en_retard" in x and "manquants" in x and {"echeance", "sortant"} - set(x):
            yield f"{ou} : passation : la personne sortante et sa date limite (M6)"
        if "en_retard" in x and "manquants" in x and "elements" in x:
            if {"lecture_jusqu_au", "echeance"} <= set(x):
                # Trente jours pour remettre, quatre-vingt-dix pour lire : soixante de plus.
                fin = date.fromisoformat(x["echeance"]) + timedelta(days=60)
                if x["etat"] != "ouverte" or x["lecture_jusqu_au"] != fin.isoformat():
                    yield f"{ou} : passation : la lecture finit 90 jours après le mandat (M3)"
            vides = [e["element"] for e in x["elements"] if not e["pieces"] and "explication" not in e]
            if x["manquants"] != vides:
                yield f"{ou} : passation : « manquants » nomme les éléments vides"
            if (x["etat"] == "remise") != ("remise_le" in x):
                yield f"{ou} : passation : le jour de la remise va avec l'état « remise »"
            if "remise_le" in x and x["en_retard"] != (x["remise_le"][:10] > x["echeance"]):
                yield f"{ou} : passation : le retard se lit encore après la remise"
        attendus = {"informations_donnees": 6, "releves_donnes": 10}.get(x.get("etat"))
        if attendus and "elements" in x:
            dits = [e for e in x["elements"] if e["pieces"] or {"centimes", "explication"} & e.keys()]
            if len(dits) != attendus:
                yield f"{ou} : vente {x['etat']} : {len(dits)} éléments donnés sur {attendus}"
            if "donnees_le" not in x:
                yield f"{ou} : vente {x['etat']} : sans le jour"


def remises_mal_montrees(api):
    """Le dossier ouvert, son refus et sa remise racontent la même histoire (M6)."""
    lire = api["paths"]["/api/v1/acps/{acp}/passations/{passation}"]["get"]["responses"]["200"]
    lus = lire["content"]["application/json"]["examples"]
    ouverte = lus["ouverte"]["value"]["manquants"]
    # La remise incomplète ferme la lecture du dossier. La sorte de ce qui manque se lit encore (M3).
    reste = lus.get("remise_incomplete", {}).get("value", {})
    if reste.get("etat") != "remise" or not reste.get("manquants") or "elements" in reste:
        yield "passation : ce que le sortant relit d'une remise incomplète : la sorte de ce qui manque, seule"
    remettre = api["paths"]["/api/v1/acps/{acp}/passations/{passation}/remise"]["post"]
    avertis = [
        x
        for x in valeurs(remettre["responses"]["409"]["content"]["application/json"])
        if x["code"] == "avertissement_a_lire"
    ]
    for x in avertis:
        if x.get("elements") != ouverte:
            yield f"remise incomplète : elle nomme {x.get('elements')}, l'exemple « ouverte » {ouverte}"
    for nom, exemple in remettre["requestBody"]["content"]["application/json"]["examples"].items():
        demande = exemple["value"]
        # « completee » suit la remise incomplète : elle ne doit plus que ce qui y manque.
        attendus = set(reste.get("manquants", ouverte)) if nom == "completee" else set(ouverte)
        dits = {e["element"] for e in demande["elements"] if e["pieces"] or "explication" in e}
        if attendus - dits and "avertissement_lu" not in demande:
            yield f"remise acceptée sans avertir : rien n'est dit de {sorted(attendus - dits)}"
        if nom == "completee" and dits - attendus:
            yield f"remise complétée : {', '.join(sorted(dits - attendus))} ne manquait plus, rien ne se remplace"


FIN_DE_MANDAT = re.compile(r"Le mandat de syndic de ([^.]+?) a pris fin le (\d+)(?:er)? (\w+) (\d{4})\.")


def gestes_hors_mandat(api):
    """Ce qu'un syndic fait dans un exemple tombe dans son mandat, clos plus tôt si une annonce le dit (M3, M5)."""
    titres = api["paths"]["/api/v1/acps/{acp}/titres"]["get"]["responses"]["200"]["content"]
    mandats = {
        t["nom"]: (t["debut"], t["fin"])
        for t in valeurs(titres["application/json"])[0]["elements"]
        if t["nature"] == "syndic"
    }
    vus = list(objets_des_exemples(api))
    for _, x in vus:
        for nom, j, mois, an in FIN_DE_MANDAT.findall(x["texte"] if isinstance(x.get("texte"), str) else ""):
            debut, fin = mandats[nom]
            mandats[nom] = (debut, min(fin, f"{an}-{MOIS.index(mois) + 1:02}-{int(j):02}"))
    gestes = [
        (ou, x["deposee_par"]["nom"], x["deposee_le"][:10])
        for ou, x in vus
        if x.get("deposee_par", {}).get("titre") == "syndic"
    ]
    # Un mouvement ne dit pas qui l'inscrit : le résumé de l'exemple le nomme.
    for ou, op in operations(api):
        for noeud in (op.get("requestBody", {}), *op["responses"].values()):
            for contenu in noeud.get("content", {}).values():
                for e in contenu.get("examples", {}).values():
                    x = e["value"]
                    if x.get("sens") == "rembourse" or x.get("nature") == "remboursement_d_un_avoir":
                        cites = [n for n in mandats if re.search(rf"\b{n.split()[0]}\b", e.get("summary", ""))]
                        gestes += [(court(ou), n, x.get("recu_le") or x["date"]) for n in cites]
    for ou, nom, jour in gestes:
        debut, fin = mandats.get(nom, ("9", "0"))
        if not debut <= jour <= fin:
            yield f"{ou} : {nom} agit comme syndic le {jour}, hors de son mandat"


DATE_ET_HEURE = re.compile(r"\d+(?:er)? \w+ \d{4}(?: à \d+ h(?: \d+)?)?")
TEXTES_DE_SECURITE = ("second_facteur_retire", "acces_ferme", "courriel_modifie")


def verifier_textes_des_annonces(api, securite):
    """Le texte montré par le contrat est celui de securite.md, aux dates près."""
    lisse = lambda t: DATE_ET_HEURE.sub("<date>", re.sub(r"\s+", " ", t))  # noqa: E731
    dits = {lisse(t) for t in re.findall(r"« ([^»]+) »", securite)}
    return [
        f"{ou} : annonce {x['nature']} : son texte n'est pas dans securite.md"
        for ou, x in objets_des_exemples(api)
        if x.get("nature") in TEXTES_DE_SECURITE and "texte" in x and lisse(x["texte"]) not in dits
    ]


def remboursements_mal_montres(api):
    """Une pièce de remboursement a sa nature, reste privée, et ne prouve rien d'autre (C19)."""
    schemas = api["components"]["schemas"]
    liste = next(op for ou, op in operations(api) if court(ou) == "GET /acps/{acp}/pieces")
    filtre = next(p["schema"] for p in liste["parameters"] if p.get("name") == "nature")
    for ou, champ in (
        ("PieceDemande", schemas["PieceDemande"]["properties"]["nature"]),
        ("Piece", schemas["Piece"]["properties"]["nature"]),
        ("filtre des pièces", filtre),
    ):
        if "remboursement" not in champ["enum"]:
            yield f"{ou} : la nature « remboursement » manque (C19)"
    if "remboursement" in schemas["PieceDuDossier"]["properties"]["nature"]["enum"]:
        yield "PieceDuDossier : une pièce de remboursement n'entre dans aucun dossier remis (C19)"
    vus = list(objets_des_exemples(api))
    rendus = [
        x for _, x in vus
        if x.get("sens") == "rembourse"
        or (x.get("nature") == "remboursement_d_un_avoir" and "annule" not in x)
    ]  # fmt: skip
    demandes = [x["autre_compte"] for x in rendus if "autre_compte" in x]
    prouvent = {x[c] for x in rendus + demandes for c in ("piece", "demande_ecrite") if c in x}
    for ou, x in vus:
        if x.get("nature") == "remboursement_d_un_avoir" and "annule" not in x:
            if ("piece" in x) == ("piece_reservee" in x):
                yield f"{ou} : avoir rendu : la pièce, ou qu'elle est réservée, jamais les deux"
        if "visibilite" in x:
            if x["nature"] == "remboursement" and x["visibilite"] != "privee":
                yield f"{ou} : pièce de remboursement : toujours privée"
            if x.get("identifiant") in prouvent and x["nature"] != "remboursement":
                yield f"{ou} : pièce de remboursement : une autre nature"
        citees = [x.get("piece"), *(x["pieces"] if isinstance(x.get("pieces"), list) else ())]
        citees = [p.get("piece") if isinstance(p, dict) else p for p in citees]
        if prouvent & {p for p in citees if isinstance(p, str)} and not any(x is r for r in rendus):
            yield f"{ou} : pièce de remboursement : citée par un autre acte"


def comptes_mal_montres(api):
    """Une somme due se paie, une annulation cite ce qu'elle annule, un lot garde son numéro (C16, C19)."""
    vus = list(objets_des_exemples(api))
    numeros_, lignes = {}, {}
    for ou, x in vus:
        if {"lot", "numero", "centimes"} <= x.keys():
            connu = numeros_.setdefault(x["lot"], x["numero"])
            if connu != x["numero"]:
                yield f"{ou} : solde : le lot {x['lot']} a deux numéros, {connu} et {x['numero']}"
        if "annule" in x or "annule_par" in x:
            lignes[ou, x["identifiant"]] = x
        # Tout ce qu'un lot doit peut se payer : un appel, un roulement d'entrée, une somme sans appel.
        if "depart_centimes" in x and x["solde_centimes"] < 0:
            sommes = x.get("sommes_sans_appel", [])
            du = sum(z["reste_centimes"] for z in x["appels"] + x.get("entrees", []) + sommes)
            if du != -x["solde_centimes"]:
                yield f"{ou} : ma part : {du} à payer pour {-x['solde_centimes']} dus"
            lignes_dues = x["appels"] + x.get("entrees", []) + sommes
            dites = [z["communication"] for z in lignes_dues if z.get("etat") != "renvoye"]
            if len(set(dites)) != len(dites):
                yield f"{ou} : ma part : deux sommes ont la même communication"
        if x.get("compte_du_remboursement") == "autre_compte":
            if "demande_ecrite" not in x or x.get("demande_confirmee_le", "9") > x["recu_le"]:
                yield f"{ou} : autre compte : la demande écrite, confirmée avant de rendre l'argent"
    for (ou, i), x in lignes.items():
        autre = lignes.get((ou, x.get("annule") or x.get("annule_par")), {})
        if i not in (autre.get("annule"), autre.get("annule_par")):
            yield f"{ou} : paiement annulé : les deux lignes ne se citent pas"
        elif x["centimes"] != -autre["centimes"]:
            yield f"{ou} : paiement annulé : le montant n'est pas l'inverse"
        if "annule" in x and "motif" not in x:
            yield f"{ou} : paiement annulé : sans motif"


def pannes_tues(api):
    """Toute route dit la même chose quand le service ne répond pas, sauf l'effacement, qui a sa phrase (A5)."""
    for ou, op in operations(api):
        if court(ou) != PANNE_A_PART and op["responses"].get("503") != {"$ref": "#/components/responses/Indisponible"}:
            yield f"{ou} : pas de réponse 503 commune"


def refus_mal_dits(api):
    """Un refus se reconnaît à sa raison, jamais à son texte, et parle les mots de l'écran."""
    for ou, op in operations(api):
        for statut, reponse in op["responses"].items():
            if statut[0] != "4" or statut == "429" or "$ref" in reponse:
                continue
            for contenu in reponse.get("content", {}).values():
                nommes = contenu.get("examples", {})
                for nom, exemple in nommes.items() if len(nommes) > 1 else ():
                    if exemple["value"].get("raison") != nom:
                        yield f"{court(ou)} [{statut}] : la raison du refus « {nom} » manque ou diffère"
                for x in valeurs(contenu):
                    mot = MOTS_DE_COMPTABLE.search(f"{x.get('message', '')} {x.get('action', '')}")
                    if mot:
                        yield f"{court(ou)} [{statut}] : « {mot[0]} » n'est pas un mot de l'écran"


def courriels_reveles(api):
    """Un refus ne recopie aucun courriel, et un seul dit qu'une fiche le porte déjà (SEC-006)."""
    for ou, op in operations(api):
        for statut, reponse in op["responses"].items():
            for contenu in reponse.get("content", {}).values() if statut[0] == "4" else ():
                for x in valeurs(contenu):
                    dit = f"{x.get('message', '')} {x.get('action', '')}"
                    if "@" in dit:
                        yield f"{court(ou)} [{statut}] : montre un courriel"
                    connu = re.search(r"\bcourriel\b", dit) and re.search(
                        r"\bdéjà\b|\bautre (?:fiche|personne)|\bconnu", dit
                    )
                    if connu and (court(ou), statut) != COURRIEL_CONNU:
                        yield f"{court(ou)} [{statut}] : dit qu'un courriel est connu"


def annonces_a_poster(api):
    """L'administratrice ne lit que l'annonce née de son geste, dans la réponse à ce geste."""

    def montre(noeud, vus=frozenset()):
        for ref in set(references(noeud)) - vus:
            nom = ref.split("/")[-1]
            suite = api["components"]["schemas"].get(nom, {})
            if nom == "AnnonceAPoster" or montre(suite, vus | {ref}):
                return True
        return False

    for ou, op in operations(api):
        for statut, reponse in op["responses"].items():
            if montre(reponse) and (court(ou), statut) != A_POSTER:
                yield f"{court(ou)} [{statut}] : montre l'annonce à poster"
            if (court(ou), statut) == A_POSTER and not montre(reponse):
                yield f"{court(ou)} [{statut}] : ne rend pas l'annonce à poster"


def verifier_contrat(api):
    """Ce que KoproGo exige en plus d'un document OpenAPI valide."""
    ecarts = []
    ops = list(operations(api))
    if len(ops) > MAX_OPERATIONS:
        ecarts.append(f"{len(ops)} points d'API, plafond {MAX_OPERATIONS}")

    for nom, schema in api["components"]["schemas"].items():
        if schema.get("type") == "object" and schema.get("additionalProperties") is not False:
            ecarts.append(f"schéma {nom} : un champ inconnu serait accepté")

    ecarts += list(sans_borne(api))
    montrees = set(coordonnees_montrees(api))
    ecarts += [f"{x} : coordonnées montrées à d'autres (S1)" for x in sorted(montrees - COORDONNEES)]
    for nom, champs in OBLIGATOIRES.items():
        requis = set(deplie(api, api["components"]["schemas"].get(nom, {})).get("required", []))
        ecarts += [f"schéma {nom} : {c} doit être obligatoire" for c in sorted(champs - requis)]

    ecarts += list(limites_de_demandes(api))
    ecarts += [*exemples_exiges(api, EXEMPLES_EXIGES), *courriels_reveles(api), *annonces_a_poster(api)]
    ecarts += [*refus_mal_dits(api), *lectures_mal_rendues(api), *pannes_tues(api)]
    ecarts += [*champs_interdits(api), *avertissements_mal_dits(api), *mandat_echu_mal_borne(api)]
    ecarts += [*refus_hors_des_cinq_cas(api), *oublis_refuses(api), *envois_mal_bornes(api)]
    ecarts += [*titres_nes_mal_dits(api), *refus_de_securite_mal_dits(api)]
    if not any(court(ou) == A_POSTER[0] and A_POSTER[1] in op["responses"] for ou, op in ops):
        ecarts.append(f"{A_POSTER[0]} [{A_POSTER[1]}] : ne rend pas l'annonce à poster")
    for nom, champs in SEULS_CHAMPS.items():
        schema = api["components"]["schemas"].get(nom, {})
        en_trop = set(schema.get("properties", {})) - champs
        ecarts += [f"schéma {nom} : {c} en trop, la fiche changerait" for c in sorted(en_trop)]
        manquants = champs - {"motif"} - set(schema.get("required", []))
        ecarts += [f"schéma {nom} : {c} doit être obligatoire" for c in sorted(manquants)]

    contenus = [
        (f"réponse {nom}", r.get("content", {}))
        for nom, r in api["components"].get("responses", {}).items()
    ]
    for ou, op in ops:
        contenus.append((f"{ou} [demande]", op.get("requestBody", {}).get("content", {})))
        contenus += [(f"{ou} [{c}]", r.get("content", {})) for c, r in op["responses"].items()]
    for ou, contenu in contenus:
        json_ = contenu.get("application/json")
        if json_ is None:
            continue
        if not valeurs(json_):
            ecarts.append(f"{ou} : pas d'exemple")
            continue
        if "example" in json_ and "examples" in json_:
            ecarts.append(f"{ou} : « example » et « examples » s'excluent")
        schema = {**json_["schema"], "components": api["components"]}
        for x in valeurs(json_):
            for e in Draft202012Validator(schema).iter_errors(x):
                ecarts.append(f"{ou} : exemple non conforme, {e.message[:120]}")

    if re.search(r"organi[sz]ation", json.dumps(api, ensure_ascii=False), re.I):
        ecarts.append("le mot « organisation » est banni du contrat (ADR 0062)")
    return ecarts


def verifier_gestes_sensibles(api, prd, securite, matrice):
    """La liste de FR-003, le contrat et la table de securite.md nomment les mêmes gestes."""
    ecarts = []
    bloc = re.sub(r"\s+", " ", prd[prd.index("#### FR-003") :])
    liste = re.search(r"Les gestes sensibles : (.*?)\. L'inscription simple", bloc)
    if not liste:
        return ["FR-003 : la liste des gestes sensibles est illisible"]
    dits = re.sub(r" \(FR-\d+\)", "", liste.group(1)).split(", ")
    dits = {d.removeprefix("et ") for d in dits}
    ecarts += [f"FR-003 : « {g} » sans route connue" for g in sorted(dits - set(GESTES_SENSIBLES))]
    ecarts += [f"FR-003 : « {g} » absent de la liste" for g in sorted(set(GESTES_SENSIBLES) - dits)]

    routes = {r for rs in GESTES_SENSIBLES.values() for r in rs}
    refus = {"403 code_recent": "code_recent_requis"}
    ecarts += exemples_exiges(api, {r: refus for r in sorted(routes)})
    for ou, op in operations(api):
        exige = any(
            x.get("code") == "code_recent_requis"
            for reponse in op["responses"].values()
            for x in valeurs(reponse.get("content", {}).get("application/json", {}))
        )
        if exige and court(ou) not in routes:
            ecarts.append(f"{court(ou)} : code récent exigé, hors de la liste de FR-003")
        if court(ou) in routes and "quinze minutes" not in op.get("description", ""):
            ecarts.append(f"{court(ou)} : la description ne dit pas « quinze minutes »")
        if court(ou) in SENSIBLES_EN_PARTIE:
            geste, sans_code = SENSIBLES_EN_PARTIE[court(ou)]
            phrases = re.split(r"(?<=\.) ", op.get("description", ""))
            avec = [x for x in phrases if "quinze minutes" in x]
            if len(avec) != 1 or not avec[0].startswith(f"{geste} est un geste sensible"):
                ecarts.append(f"{court(ou)} : le code récent, pour « {geste} » et rien d'autre (A5)")
            if not any(x.startswith(sans_code) for x in phrases):
                ecarts.append(f"{court(ou)} : la description ne dit pas « {sans_code} » (A5)")
            for x in valeurs(op["responses"]["403"]["content"]["application/json"]):
                if x.get("raison") == "code_recent" and not x["message"].startswith(f"{geste} demande"):
                    ecarts.append(f"{court(ou)} : le refus du code nomme « {geste} » (A5)")

    table = securite.partition("| Geste sensible | Route |")[2].partition("\n\n")[0]
    dites = set(re.findall(r"`((?:POST|PUT|DELETE) /[^`]+)`", table))
    ecarts += [f"securite.md : {r} absent des gestes sensibles" for r in sorted(routes - dites)]
    ecarts += [f"securite.md : {r} en trop dans les gestes sensibles" for r in sorted(dites - routes)]

    # Le nombre écrit suit la liste. L'en-tête de securite.md raconte les passes d'avant : il n'est pas lu.
    exigence = "".join(x for x in securite.splitlines() if x.startswith("| SEC-018, gestes sensibles |"))
    code = matrice.partition("**Code de moins de quinze minutes**")[2].partition("\n\n")[0]
    for nom, texte in (("securite.md, § 6", exigence), ("matrice", code)):
        nombres = re.findall(rf"\b({'|'.join(NOMBRES)})\s+routes\b", texte)
        if nombres != [NOMBRES[len(routes)]]:
            ecarts.append(f"{nom} : {nombres or 'aucun nombre de'} routes, {NOMBRES[len(routes)]} attendues")
    return ecarts


def verifier_validation(api, modele, prd):
    """B2 : après le premier titre de syndic, tout acte de base est validé par une autre personne."""
    base = "/acps/{acp}/actes-de-base"
    titre = "**Qui écrit un acte ne le valide pas.**"
    dits = {
        ou: texte.partition(titre)[2].partition("\n  - **")[0]
        for ou, texte in (("modèle, B2", modele), ("PRD, FR-012", prd))
    }
    for ou, op in operations(api):
        if court(ou) in (f"POST {base}", f"PUT {base}/{{acte}}", f"POST {base}/{{acte}}/validation"):
            dits[court(ou)] = op.get("description", "")
    ecarts = []
    for ou, texte in dits.items():
        texte = re.sub(r"\s+", " ", texte)
        phrase = re.search(r"[^.]*\btout acte de base est validé par une autre personne[^.]*\.", texte)
        if not phrase:
            ecarts.append(f"{ou} : ne dit pas que tout acte de base est validé par une autre personne")
        elif re.search(r"(?<!même )\bsi\b", phrase[0]):
            ecarts.append(f"{ou} : une condition de trop sur la validation d'un acte de base")
    return ecarts


def verifier_piece_du_brouillon(api, modele, prd):
    """B2 : un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin. S1 : qui la lit."""
    base, titre = "/acps/{acp}/actes-de-base", "**La pièce d'un brouillon.**"
    lire = "GET /acps/{acp}/pieces/{piece}"
    decrits = {court(ou): op.get("description", "") for ou, op in operations(api)}
    dits = {
        "modèle, B2": modele.partition(titre)[2].partition("\n  - **")[0],
        "PRD, FR-012": prd.partition(titre)[2].partition("\n  - **")[0],
        **{ou: decrits.get(ou, "") for ou in (f"POST {base}", f"PUT {base}/{{acte}}")},
    }
    regle = "un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin"
    ecarts = [
        f"{ou} : ne dit pas qu'{regle}"
        for ou, texte in dits.items()
        if regle not in re.sub(r"\s+", " ", texte).lower()
    ]
    if "attend encore sa validation" not in decrits.get(lire, ""):
        ecarts.append(f"{lire} : ne dit pas que la pièce se lit tant que l'acte attend encore sa validation")
    return ecarts


def verifier_codes(api, textes):
    """Un code de refus cité par un document existe au contrat, avec ce statut (`409 etat_change`)."""
    codes, noms = {}, set()
    for _, op in operations(api):
        for statut, reponse in op["responses"].items():
            if "$ref" in reponse:
                reponse = api["components"]["responses"][reponse["$ref"].split("/")[-1]]
            for contenu in reponse.get("content", {}).values() if statut[0] == "4" else ():
                noms |= set(contenu.get("examples", {}))
                for x in valeurs(contenu):
                    codes.setdefault(x.get("code"), set()).add(statut)
    ecarts = []
    for ou, texte in textes.items():
        for statut, code in re.findall(r"\b(4\d\d)\s+`?([a-z]+(?:_[a-z]+)+)", texte):
            if statut not in codes.get(code, ()):
                ecarts.append(f"{ou} : {statut} {code} absent du contrat")
        for nom in sorted(set(re.findall(r"`([a-z]+(?:_[a-z]+)+)`", texte)) & noms - set(codes)):
            ecarts.append(f"{ou} : « {nom} » est un nom d'exemple, pas un code")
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
        if not re.search(r"^- \*\*Critères\*\* :.*\n  - \S", bloc, re.M):
            ecarts.append(f"{fr} : aucun critère")

    servies = {x for _, op in operations(api) for x in op["x-exigences"]}
    ecarts += [f"{fr} sans point d'API" for fr in sorted(set(blocs) - servies - set(SANS_ROUTE))]
    ecarts += [f"{fr} déclarée sans route, mais servie" for fr in sorted(set(SANS_ROUTE) & servies)]
    absentes = sorted(set(SANS_ROUTE) - set(blocs))
    ecarts += [f"{fr} déclarée sans route, absente du PRD" for fr in absentes]
    ecarts += [f"{fr} servie mais absente du PRD" for fr in sorted(servies - set(blocs))]
    return ecarts


def lire_ordre(readme):
    """La table « Ordre de travail » : les stories, dans l'ordre où elles se font."""
    debut = readme.find("| Incrément | Ordre |")
    ordre = []
    for ligne in readme[debut:].splitlines() if debut >= 0 else ():
        if not ligne.startswith("|"):
            break
        ordre += re.findall(r"\d+\.\d+", ligne.strip("|").split("|")[1])
    return ordre


def verifier_stories(texte, readme, prd, archi, api):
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
        securite = re.search(r"^  - `@security` : (.*(?:\n    .*)*)", bloc, re.M)
        if securite and not re.search(r"[Dd]éfauts?\s+à\s+remettre\s*:\s*\S", securite[1]):
            ecarts.append(f"{n} : @security sans défaut à remettre")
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

    ordre = lire_ordre(readme)
    ecarts += [f"{n} absente de l'ordre de travail" for n in sorted(set(apres) - set(ordre))]
    ecarts += [f"{n} dans l'ordre de travail, sans story" for n in sorted(set(ordre) - set(apres))]
    ecarts += [f"{n} deux fois dans l'ordre" for n in sorted({n for n in ordre if ordre.count(n) > 1})]
    rang = {n: i for i, n in enumerate(ordre)}
    for n, avant in apres.items():
        for a in avant:
            if n in rang and rang.get(a, -1) > rang[n]:
                ecarts.append(f"{n} passe avant {a}, qu'elle attend")
    return ecarts


ECRITS_DU_COMMISSAIRE = {
    "POST /acps/{acp}/pieces",
    "POST /acps/{acp}/exercices/{exercice}/rapports",
}


# Qui écrit, par route : « oui » ne se dit pas, « non » se tait. Un droit change ici et dans la
# matrice, jamais dans la matrice seule : c'est une décision du PO.
ECRITURES = {
    "POST /acps/{acp}/titres": "admin",
    "POST /acps/{acp}/titres/{titre}/cloture": "syndic:partiel admin",
    "PUT /acps/{acp}/preuves-du-syndic": "syndic admin",
    "POST /acps/{acp}/delegations": "syndic:partiel",
    "POST /acps/{acp}/actes-de-base": "admin",
    "PUT /acps/{acp}/actes-de-base/{acte}": "admin",
    "POST /acps/{acp}/actes-de-base/{acte}/validation": "admin",
    "POST /acps/{acp}/lots/{lot}/detentions": "admin",
    "POST /acps/{acp}/lots/{lot}/mandataire": "admin",
    "POST /acps/{acp}/regles": "syndic",
    "POST /acps/{acp}/participants/demandes": "copro syndic",
    "POST /acps/{acp}/reprise": "syndic",
    "POST /acps/{acp}/assemblees": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/assemblees/{assemblee}/points": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/propositions": "copro conseil",
    "POST /acps/{acp}/requetes": "copro",
    "PUT /acps/{acp}/accord-courriel": "copro:soi",
    "POST /acps/{acp}/assemblees/{assemblee}/convocation": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/assemblees/{assemblee}/ouverture": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/assemblees/{assemblee}/presences": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote": (
        "copro:partiel conseil:partiel syndic"
    ),
    "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal": "copro:partiel conseil:partiel syndic",
    "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature": (
        "copro:partiel conseil:partiel syndic"
    ),
    "POST /acps/{acp}/jugements": "syndic admin",
    "POST /acps/{acp}/litiges": "syndic",
    "POST /acps/{acp}/budgets": "syndic",
    "POST /acps/{acp}/contrats": "syndic",
    "POST /acps/{acp}/contrats/{contrat}/evaluations": "syndic",
    "POST /acps/{acp}/charges": "syndic comptable delegue:confié",
    "POST /acps/{acp}/charges/{charge}/validation": "syndic comptable:décision delegue:décision",
    "POST /acps/{acp}/charges/{charge}/annulation": "syndic comptable:partiel delegue:partiel",
    "POST /acps/{acp}/charges/{charge}/paiement": "syndic comptable:décision delegue:décision",
    "POST /acps/{acp}/appels": "syndic comptable:décision delegue:décision",
    "POST /acps/{acp}/encaissements": "syndic comptable delegue:confié",
    "POST /acps/{acp}/encaissements/{encaissement}/annulation": "syndic comptable delegue:confié",
    "POST /acps/{acp}/exercices/{exercice}/rapports": "conseil commissaire",
    "POST /acps/{acp}/exercices/{exercice}/cloture": "syndic",
    "POST /acps/{acp}/pieces": (
        "copro:partiel conseil:partiel commissaire:partiel syndic comptable:partiel delegue:confié admin:partiel"
    ),
    "POST /acps/{acp}/passations/{passation}/remise": "syndic:partiel",
    "POST /acps/{acp}/ventes": "syndic",
    "POST /acps/{acp}/ventes/{vente}/lien": "syndic",
    "DELETE /acps/{acp}/ventes/{vente}/lien": "syndic",
    "POST /acps/{acp}/ventes/{vente}/transfert": "syndic",
    "POST /activation": "toute personne qui a un lien",
    "POST /session": "toute personne inscrite",
    "DELETE /session": "soi",
    "POST /moi/second-facteur": "soi",
    "PUT /moi/coordonnees": "soi",
    "POST /moi/effacement": "soi, sans titre en cours",
    "POST /acps": "l'administratrice",
    "POST /personnes": "l'administratrice",
    "POST /depannages": "l'administratrice",
    "POST /depannages/{depannage}/fin": "l'administratrice",
}
# Qui lit, par route, dans les mots d'ECRITURES : la matrice telle que le PO l'a acceptée le
# 2026-12-26. En ouvrir ou en fermer une demande sa réponse, et se fait ici et dans la matrice.
LECTURES = {
    "GET /acps/{acp}": "copro conseil commissaire syndic comptable delegue admin depannage",
    "GET /acps/{acp}/titres": (
        "copro:partiel conseil commissaire syndic comptable:partiel delegue:partiel admin depannage"
    ),
    "GET /acps/{acp}/depannages": "copro conseil commissaire syndic comptable delegue admin depannage",
    "GET /acps/{acp}/actes-de-base": (
        "copro conseil commissaire syndic comptable delegue:confié admin depannage"
    ),
    "GET /acps/{acp}/lots": (
        "copro:partiel conseil commissaire syndic comptable delegue:confié admin depannage"
    ),
    "GET /acps/{acp}/regles": "copro conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/assemblees": "copro conseil commissaire syndic delegue:confié depannage",
    "GET /acps/{acp}/assemblees/{assemblee}": "copro conseil commissaire syndic delegue:confié depannage",
    "GET /acps/{acp}/decisions": "copro conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/litiges": "copro:partiel conseil commissaire syndic depannage",
    "GET /acps/{acp}/contrats": "copro conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/charges": "copro:partiel conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/appels": "copro:soi conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/ma-part": "copro:soi",
    "GET /acps/{acp}/exercices/{exercice}": (
        "copro:partiel conseil commissaire syndic comptable delegue:confié depannage"
    ),
    "GET /acps/{acp}/pieces": (
        "copro:partiel conseil commissaire syndic comptable:partiel delegue:confié admin:partiel depannage"
    ),
    "GET /acps/{acp}/pieces/{piece}": (
        "copro:partiel conseil commissaire syndic comptable:partiel delegue:confié admin:partiel depannage"
    ),
    "GET /acps/{acp}/preuve": "copro conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/annonces": "copro conseil commissaire syndic comptable delegue:confié depannage",
    "GET /acps/{acp}/passations/{passation}": "copro:partiel conseil commissaire syndic depannage",
    "GET /acps/{acp}/ventes/{vente}": "copro:soi conseil commissaire syndic depannage",
    "GET /moi": "soi",
    "GET /moi/echeances": "soi, comme syndic",
    "GET /moi/donnees": "soi",
    "GET /acps": "soi, ses ACP ; l'administratrice, celles du registre",
    "GET /personnes": "l'administratrice",
    "GET /liens/{jeton}": "le porteur du lien",
}
# S4 : qui poste une annonce sur papier, et où.
QUI_POSTE = {
    "adresse_modifiee": ("l'administratrice", "l'ancienne et la nouvelle"),
    "acces_ferme": ("l'exploitant", "l'adresse vérifiée"),
    "courriel_modifie": (
        "le syndic et le conseil ; l'administratrice, si nul autre ne peut la voir",
        "non montrée au syndic ni au conseil",
    ),
    "les autres": ("le syndic et le conseil", "non montrée"),
}
# Les traces, hors de toute ACP (SEC-027). Durée à confirmer par un juriste.
CONSERVATION = {
    "gestes_du_serveur": "cinq ans",
    "gestes_sur_les_fiches": "cinq ans",
    "journal_des_gestes": "cinq ans",
}


# Les lectures décidées par délégation, puis gardées par le PO le 2026-12-26. En ajouter une, ou en
# retirer une, demande sa réponse, et se fait ici et dans la matrice.
LECTURES_GARDEES = {
    "Qui convoque sans syndic lit les noms des personnes à convoquer, sans adresse",
    "L'ancien copropriétaire lit son décompte arrêté à la vente",
    "Qui peut seulement encoder lit les comptes",
    "Chacun relit son propre vote après le PV",
    "Le conseil voit aussi les noms des personnes à prévenir sur papier",
    "Tout copropriétaire lit le roulement permanent et les frais extraordinaires",
    "Chaque titulaire d'un lot lit les appels, les paiements et l'écart de ce lot",
    "Vendeur et acheteur lisent les dates et les procurations retenues pour leur calcul",
    "Le syndic et l'administratrice lisent qu'une procuration est à vérifier",
    "L'administratrice lit le jour de l'assemblée qui bloque sa confirmation, et rien d'autre",
    "L'administratrice voit si un courriel est à confirmer, sans le lire",
    "L'administratrice lit l'annonce à poster née de son geste, si nul autre ne peut la voir",
    "Le syndic et le conseil voient qu'une adresse a changé, sans la lire",
    "L'administratrice lit d'une correction la pièce et les titulaires, pas le motif",
    "La personne remplacée lit ses paiements et son avoir dans « toutes mes données »",
    "Les copropriétaires lisent qu'une pièce a été retirée, sans motif",
    "La personne appelée à valider un acte de base lit sa pièce, le temps de l'attente",
    "Qui convoque sans syndic pour le conseil, ou en ayant présidé,"
    " lit l'adresse des seules personnes à qui poster un recommandé",
    "Sans successeur, la personne qui présidait lit les noms, les lots et les parts des participants",
    "L'administratrice lit la commune entre personnes du même nom",
}
NOMBRES = (
    "zéro une deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize"
    " dix-sept dix-huit dix-neuf vingt"
).split()


def verifier_lectures(matrice, archi, autres=()):
    """Les lectures gardées par le PO : une table fermée, expliquées une à une, et bien comptées."""
    lues = {tuple(entetes): x for _, entetes, x in tables(matrice)}
    marquees = {x[0] for x in lues.get(("Changement", "Origine"), ()) if "**gardée**" in x[1]}
    ecarts = [f"« {x} » : lecture gardée, pas marquée" for x in sorted(LECTURES_GARDEES - marquees)]
    ecarts += [f"« {x} » : lecture gardée, inconnue du gate" for x in sorted(marquees - LECTURES_GARDEES)]
    attendu = len(LECTURES_GARDEES)
    expliquees = len(lues.get(("Lecture", "Pourquoi", "Si le PO dit non"), ()))
    if expliquees != attendu:
        ecarts.append(f"lectures gardées : {expliquees} expliquées, {attendu} attendues")
    for nom, texte in (("matrice", matrice), ("architecture", archi), *autres):
        for mot in re.findall(rf"\b({'|'.join(NOMBRES)}) lectures\b", texte.lower()):
            if mot != NOMBRES[attendu]:
                ecarts.append(f"{nom} : {mot} lectures écrites, {NOMBRES[attendu]} attendues")
    return ecarts


def verifier_qui_poste(texte):
    lues = [x for _, entetes, x in tables(texte) if entetes[:2] == ["Annonce", "Qui la poste"]]
    if len(lues) != 1:
        return ["qui poste : table absente, ou écrite deux fois"]
    ecrit = {x[0].strip("`"): tuple(x[1:]) for x in lues[0]}
    return [
        f"« {nom} » se poste autrement : {ecrit.get(nom)} écrit, {QUI_POSTE.get(nom)} décidé"
        for nom in sorted(ecrit.keys() | QUI_POSTE.keys())
        if ecrit.get(nom) != QUI_POSTE.get(nom)
    ]


def verifier_conservation(archi):
    lues = [x for _, entetes, x in tables(archi) if entetes == ["Trace", "Gardée"]]
    ecrit = {x[0].strip("`"): x[1] for x in lues[0]} if lues else {}
    return [
        f"{nom} : gardée « {ecrit.get(nom)} », « {CONSERVATION.get(nom)} » décidé"
        for nom in sorted(ecrit.keys() | CONSERVATION.keys())
        if ecrit.get(nom) != CONSERVATION.get(nom)
    ]


def verifier_verrous(archi, api):
    """Chaque route qui écrit dit ses verrous, et si elle relit la session de qui agit."""
    lues = [x for _, entetes, x in tables(archi) if entetes == ["Route", "Fiches", "ACP", "Session relue"]]
    if len(lues) != 1:
        return ["verrous : table absente, ou écrite deux fois"]
    ecarts, vues = [], set()
    for ligne in lues[0]:
        route = ligne[0].strip("`")
        if len(ligne) != 4 or not all(ligne):
            ecarts.append(f"verrous, {route} : quatre cases remplies attendues")
            continue
        if route in vues:
            ecarts.append(f"verrous, {route} : écrite deux fois")
        vues.add(route)
        relue = ligne[3] == "oui" or ligne[3].startswith("oui, ")
        if not relue and not re.match(r"non : \S", ligne[3]):
            ecarts.append(f"verrous, {route} : session « oui », ou « non : » et la raison")
        elif relue != ("qui agit" in ligne[1]):
            ecarts.append(f"verrous, {route} : relire la session, c'est prendre la fiche de qui agit")
    ecrivent = {court(route) for route, _ in operations(api) if not route.startswith("GET ")}
    ecarts += [f"verrous, {route} : écrit, mais absente de la table" for route in sorted(ecrivent - vues)]
    ecarts += [f"verrous, {route} : inconnue du contrat, ou n'écrit pas" for route in sorted(vues - ecrivent)]
    return ecarts


def droits_ecrits(route, cases):
    """Ce que la matrice donne, dans les mots d'ECRITURES et de LECTURES."""
    if "/acps/{acp}" not in route:
        return cases[2]
    dits = zip(COLONNES, cases[2:], strict=False)
    return " ".join(nom if c == "oui" else f"{nom}:{c}" for nom, c in dits if c != "non")


def page_de(api, noeud, cherches):
    """Une page rend une liste : on regarde ce que ses éléments sont."""
    for ref in references(noeud):
        page = api["components"]["schemas"].get(ref.split("/")[-1], {})
        elements = page.get("properties", {}).get("elements", {})
        if cherches & set(references(elements)):
            return True
    return False


def verifier_matrice(texte, api):
    """Chaque point d'API a sa ligne ; dans une ACP, chaque rôle a sa case."""
    ecarts, vues = [], []
    personnels = {f"#/components/schemas/{nom}" for nom in ("Appel", "MaPart", "Vente")}
    for ligne in texte.splitlines():
        cases = [c.strip() for c in ligne.strip().strip("|").split("|")]
        route = len(cases) > 2 and re.fullmatch(r"`([A-Z]+ /\S*)`", cases[1])
        if not route:
            continue
        vues.append(route[1])
        lit = route[1].startswith("GET ")
        de, decides = ("de lire", LECTURES) if lit else ("d'écrire", ECRITURES)
        ecrit = droits_ecrits(route[1], cases)
        if route[1] not in decides:
            ecarts.append(f"{route[1]} : droit {de} inconnu du gate")
        elif ecrit != decides[route[1]]:
            ecarts.append(f"{route[1]} : droit {de} « {ecrit} », « {decides[route[1]]} » décidé")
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
            # B4, C8 : l'appel, le décompte ou la vente d'une autre personne ne se lit pas.
            reussites = [x for code, x in op["responses"].items() if code[0] == "2"]
            if personnels & set(references(reussites)) or page_de(api, reussites, personnels):
                if cases[2] not in ("soi", "non"):
                    ecarts.append(f"{route[1]} : un copropriétaire ne lit que ce qui le concerne")
            if not route[1].startswith("GET "):
                if cases[9] != "non":
                    ecarts.append(f"{route[1]} : un dépannage est en lecture seule (S2)")
                if cases[4] != "non" and route[1] not in ECRITS_DU_COMMISSAIRE:
                    ecarts.append(f"{route[1]} : le commissaire n'écrit que son rapport (M22)")
    routes = {court(ou) for ou, _ in operations(api)}
    ecarts += [f"{r} absente de la matrice" for r in sorted(routes - set(vues))]
    ecarts += [f"{r} absente du contrat" for r in sorted(set(vues) - routes)]
    ecarts += [f"{r} écrite {vues.count(r)} fois" for r in sorted(set(vues)) if vues.count(r) > 1]
    return ecarts + verifier_qui_poste(texte)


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


def identifiants_lies(api, schema, avant=()):
    """Un identifiant que le contrat exige avec un autre champ : le schéma, lui, le dit facultatif."""
    schema = deplie(api, schema)
    if "items" in schema:
        yield from identifiants_lies(api, schema["items"], avant)
    for nom, champ in schema.get("properties", {}).items():
        dit = champ.get("description", "")
        lien = re.search(r"Exigée? avec « (\w+) »(, refusée? sans)?", dit)
        if lien and champ.get("format") == "uuid":
            autre = ".".join((*avant, lien[1]))
            yield ".".join((*avant, nom)), autre, bool(lien[2])
        yield from identifiants_lies(api, champ, (*avant, nom))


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
    tenus = {}  # par parcours : les lots qui ont un titulaire
    dossiers = {}  # par parcours et par vente : qui a constaté, et les personnes du dernier constat
    traces = {}  # par parcours : qui a écrit ou préparé quoi (T10, B2)

    def permis(ou, qui, etape, route):
        """La case de la matrice, pour le titre annoncé ou pour l'administratrice."""
        case = droits.get(route)
        if case is None:
            return [f"{ou} : absente de la matrice"]
        if qui in doc["sans_compte"]:
            return [] if "lien" in str(case) else [f"{ou} : {qui} n'a pas de compte"]
        if isinstance(case, str):
            if case == "l'administratrice" and qui not in doc["administratrices"]:
                return [f"{ou} : réservé à l'administratrice"]
            return []
        if "titre" in etape:
            titre = doc["titres"].get(etape["titre"], {})
            if titre.get("personne") != qui:
                return [f"{ou} : {etape['titre']} n'est pas à {qui}"]
            role = titre["role"]
        elif qui not in doc["administratrices"]:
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

    def transferer(ou, etape, numero):
        """C8 : qui constate ne confirme pas, et la confirmation porte les personnes du constat."""
        envoie, qui = etape.get("envoie", {}), etape["qui"]
        if etape["appel"].endswith("/transfert"):
            vente = etape.get("chemin", {}).get("vente")
            auteurs, _ = dossiers[numero].get(vente, (frozenset(), None))
            personnes = None  # « sans suite », sans pièce : plus rien à confirmer.
            if "piece" in envoie:
                cites = [envoie.get(f"{x}.personne", ()) for x in ("titulaires", "acquereurs")]
                personnes = {x for z in (*cites, etape.get("nomme", ())) for x in liste(z)}
                if not personnes:
                    yield f"{ou} : le constat ne nomme personne"
            dossiers[numero][vente] = (auteurs | {qui}, personnes)
        if etape["appel"].endswith("/detentions"):
            lot, vente = etape.get("chemin", {}).get("lot"), envoie.get("vente")
            if vente is None:
                if lot in tenus[numero]:
                    yield f"{ou} : {lot} a un titulaire, vente et constat attendus"
            else:
                auteurs, personnes = dossiers[numero].get(vente, (frozenset(), None))
                if qui in auteurs:
                    yield f"{ou} : {qui} a inscrit un constat de {vente}, et ne confirme pas"
                if personnes is None:
                    yield f"{ou} : aucun constat à confirmer pour {vente}"
                elif set(liste(envoie.get("titulaires.personne", ()))) != personnes:
                    yield f"{ou} : pas les personnes du constat, {', '.join(sorted(personnes))}"
            tenus[numero].add(lot)

    def separer(ou, etape, numero):
        """T10, B2 : qui prépare un titre ne le confirme pas, qui écrit un acte ne le valide pas."""
        qui, envoie, recoit = etape["qui"], etape.get("envoie", {}), etape.get("recoit", {})
        chemin, trace = etape.get("chemin", {}), traces[numero]
        auteurs, seances = trace["auteurs"], trace["seances"]
        verbe, fin = etape["appel"].split(" ")[0], etape["appel"].rsplit("/", 1)[1]
        neuf, piece = recoit.get("identifiant"), envoie.get("piece")
        if verbe == "POST" and fin in ("pieces", "delegations", "actes-de-base", "requetes", "assemblees"):
            for x in liste(neuf or ()):
                # La requête et son écrit ont déjà un auteur. L'assemblée qui en vient les garde.
                source = {"requetes": piece, "assemblees": envoie.get("requete")}.get(fin)
                auteurs[x] = auteurs.get(source, set()) | ({qui} if fin != "assemblees" else set())
                seances.pop(x, None)
        elif fin == "{acte}" and verbe == "PUT":
            auteurs.setdefault(chemin.get("acte"), set()).add(qui)
        elif fin == "validation" and "acte" in chemin:
            if trace["syndics"] and qui in auteurs.get(chemin["acte"], ()):
                yield f"{ou} : {qui} a écrit ou corrigé {chemin['acte']}, et ne le valide pas"
        elif fin in TENIR_LA_SEANCE and "assemblee" in chemin:
            ag = chemin["assemblee"]
            auteurs.setdefault(ag, set()).add(qui)
            if fin == "signature":
                auteurs[ag] |= auteurs.get(piece, set())
                seances[piece] = ag
            for titre in liste(recoit.get("titres_a_confirmer.titre", ())):
                seances[titre] = ag
        elif fin == "jugements":
            trace["jugements"].add(piece)
        elif etape["appel"] == "POST /acps/{acp}/titres":
            prepare = envoie.get("a_confirmer")
            for x in filter(None, (prepare, piece)):
                # Un jugement, jamais. Une autre pièce déposée, dès le premier titre de syndic.
                libre = x == piece and x not in seances
                if libre and (x in trace["jugements"] or not trace["syndics"]):
                    continue
                if qui in auteurs.get(seances.get(x, x), ()):
                    yield f"{ou} : {qui} a préparé ce titre, et ne le confirme pas ({x})"
            trace["syndics"] |= {
                x for x in (neuf, prepare) if doc["titres"].get(x, {}).get("role") == "syndic"
            }

    def citer(ou, etape, numero):
        """B2, S1 : un brouillon cite la pièce d'une administratrice ; qui le valide la lit, et lui seul."""
        qui, piece, trace = etape["qui"], etape.get("envoie", {}).get("piece"), traces[numero]
        neuf, chemin = etape.get("recoit", {}).get("identifiant"), etape.get("chemin", {})
        verbe, fin = etape["appel"].split(" ")[0], etape["appel"].rsplit("/", 1)[1]
        admin = "titre" not in etape and "depannage" not in etape and qui in doc["administratrices"]
        deposees, actes = trace["deposees"], trace["actes"]
        if verbe == "POST" and fin == "pieces":
            deposees[neuf] = qui if admin else None
        elif verbe != "GET" and fin in ("actes-de-base", "{acte}"):
            if deposees.get(piece) is None:
                yield f"{ou} : {piece} n'a pas été déposée par une administratrice"
            actes[neuf if fin == "actes-de-base" else chemin.get("acte")] = piece
        elif verbe == "POST" and fin == "validation":
            trace["valides"].add(chemin.get("acte"))
        elif verbe == "GET" and fin == "{piece}" and admin:
            lue = chemin.get("piece")
            citants = {x for x, cite in actes.items() if cite == lue}
            attendus = {x for x in citants - trace["valides"] if qui not in trace["auteurs"].get(x, ())}
            if citants and not attendus and deposees.get(lue) != qui:
                yield f"{ou} : {qui} n'a pas à lire {lue}"

    def jouer(numero):
        if numero in savoirs:
            return savoirs[numero]
        if numero in en_cours:
            ecarts.append(f"parcours {numero} en boucle")
            return {}
        en_cours.add(numero)
        parcours, sait = par_numero[numero], {}
        tenus[numero], dossiers[numero] = set(), {}
        traces[numero] = {
            "auteurs": {}, "seances": {}, "jugements": set(), "syndics": set(),
            "deposees": {}, "actes": {}, "valides": set(),
        }  # fmt: skip
        for avant in parcours["apres"]:
            if avant not in par_numero:
                ecarts.append(f"parcours {numero} : parcours {avant} inconnu")
                continue
            for qui, noms in jouer(avant).items():
                sait.setdefault(qui, set()).update(noms)
            tenus[numero] |= tenus[avant]
            dossiers[numero].update(dossiers[avant])
            for x, auteurs in traces[avant]["auteurs"].items():
                traces[numero]["auteurs"].setdefault(x, set()).update(auteurs)
            for quoi in ("seances", "jugements", "syndics", "deposees", "actes", "valides"):
                traces[numero][quoi].update(traces[avant][quoi])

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
            ecarts.extend(transferer(ou, etape, numero))
            ecarts.extend(separer(ou, etape, numero))
            ecarts.extend(citer(ou, etape, numero))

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
                for champ, autre, seul_refuse in identifiants_lies(api, demande):
                    avec = any(c == autre or c.startswith(f"{autre}.") for c in envoie)
                    if avec and champ not in envoie:
                        ecarts.append(f"{ou} : {champ} exigé avec {autre}, non fourni")
                    if seul_refuse and champ in envoie and not avec:
                        ecarts.append(f"{ou} : {champ} refusé sans {autre}")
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

    def nommes(route, code):
        op = ops[route.replace(" /", " /acps/{acp}/", 1)]
        noeud = op["requestBody"] if code == "demande" else op["responses"][code]
        contenu = next(iter(noeud["content"].values()))
        return {n: e["value"] for n, e in contenu.get("examples", {}).items()}

    def quotites():
        lots = exemple("POST /actes-de-base", "demande")["lots"]
        return {x["numero"]: x["quotites"] for x in lots}

    # Un exemple à part (« autre cas ») part d'un montant que le modèle donne, jamais d'un inconnu.
    donnes = set(montants(modele[modele.find("### Exemples chiffrés") :]))

    def base(calcul):
        """Le montant dont part un calcul. Il doit être donné ailleurs que dans l'exemple."""
        lu = montants(calcul)[0]
        return lu if lu in donnes else None

    def part(montant, lot):
        lots = quotites()
        return Fraction(montant) * lots[lot] / sum(lots.values())

    def permanent():
        return exemple("POST /reprise", "demande")["roulement_permanent_centimes"]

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
        for ou, montre in partout("parts"):
            egal("charge : lots", {p["lot"] for p in montre["parts"]} - set(lots), set(), ou)
            for p in montre["parts"]:
                if p["charge"] == x["identifiant"]:
                    attendu = attendues.get(p["lot"])
                    egal(f"charge : part de {p['lot']}", p["centimes"], attendu, ou)
                else:
                    a_part(montre, p, ou)

    def dates_des_parts():
        """C13 : une part montre la date et la période de sa charge, partout les mêmes."""
        champs = ("date", "periode_debut", "periode_fin")
        vus = list(objets_des_exemples(api))
        entiere = {"identifiant", "parts", "date"}
        charges = [(x["identifiant"], ou, x) for ou, x in vus if entiere <= x.keys()]
        parts = [(x["charge"], ou, x) for ou, x in vus if {"charge", "cle", "calcul"} <= x.keys()]
        dites = {}  # la charge d'abord ; à défaut, la première part qui la cite
        for qui, ou, x in charges + parts:
            lues = tuple(x.get(c) for c in champs)
            if (lues[1] is None) != (lues[2] is None):
                ecarts.append(
                    f"charge : « periode_debut » et « periode_fin » vont ensemble dans {ou}"
                )
            egal(f"charge : date et période de {qui}", lues, dites.setdefault(qui, lues), ou)

    def a_part(montre, p, ou):
        """La part d'une charge que le contrat ne montre pas : elle se refait, ou se refuse."""
        lot, total = p["lot"], base(p["calcul"])
        sans = f"charge : {p['charge']}, part de {lot} sans calcul possible"
        if total is None or part(total, lot).denominator != 1:
            ecarts.append(sans)
            return
        entiere = int(part(total, lot))
        if montre.get("identifiant") == p["charge"]:
            # La charge elle-même : son montant est la base, et toutes ses parts en font la somme.
            egal(f"charge : montant de {p['charge']}", total, montre["centimes"], ou)
            egal(f"charge : part de {lot}", p["centimes"], entiere, ou)
            if len(montre["parts"]) > 1:
                egal(f"charge : somme des parts de {p['charge']}", sum(z["centimes"] for z in montre["parts"]), total, ou)
            return
        if p["nature"] == "extraordinaire":
            # C13 : jamais au jour près. Elle est à qui porte l'appel, et tout entière.
            appels = [z for z in montre["appels"] if z["lot"] == lot and z["nature"] == p["nature"]]
            if not any(z["etat"] != "passe" for z in appels):
                ecarts.append(sans)
                return
            egal(f"charge : part extraordinaire de {lot}", p["centimes"], entiere, ou)
            return
        annees = [e["exercice"] for e in montre.get("ecarts", ()) if e["nature"] == "ordinaire"]
        if len(annees) != 1:
            ecarts.append(sans)
            return
        # C13 : au jour de la jouissance, pas à celui de l'acte.
        # Sur la période de la charge ; sans période, à sa date.
        debut, fin = (date.fromisoformat(p.get(c, p["date"])) for c in ("periode_debut", "periode_fin"))

        def au_vendeur(z):
            # C8, C20 : clos à la confirmation, l'exercice reste entier à qui était inscrit.
            if annees[0] in z.get("exercices_clos", ()):
                return entiere
            # C8 : la bonne date, sauf dans un exercice clos avant la correction. C19 y ajoute une
            # écriture corrective, sans toucher la part.
            corrigee = {
                e["exercice"]
                for e in montre.get("ecritures_correctives", ())
                if e["erreur"] == "vente_corrigee"
            }
            dates = z if annees[0] in corrigee else z.get("dates_corrigees", z)
            return part_du_vendeur(entiere, debut, fin, date.fromisoformat(dates["jouissance_le"]))

        vendus, achetes = (
            [au_vendeur(z) for z in montre.get(sens, ()) if z["lot"] == lot]
            for sens in ("sorties", "entrees")
        )
        attendu = max(min(vendus, default=entiere) - max(achetes, default=0), 0)
        egal(f"charge : partage de {lot}", p["centimes"], attendu, ou)

    def exercices_clos():
        """C8, C19 : un exercice clos à la confirmation ne change pas, une écriture corrective suit."""
        for ou, x in partout("depart_centimes"):
            apprises = {
                (n["lot"], e["exercice"]): (n["centimes"], date.fromisoformat(e["le"][:10]))
                for e in x.get("ecritures_correctives", ())
                if e["erreur"] == "vente_apprise_apres_la_cloture"
                for n in e["lignes"]
            }
            touches = {
                (z["lot"], an)
                for sens in ("sorties", "entrees")
                for z in x.get(sens, ())
                for an in z.get("exercices_clos", ())
            }
            egal("écriture corrective : exercices clos", sorted(apprises), sorted(touches), ou)
            for cote, sens in (("le vendeur", "sorties"), ("l'acheteur", "entrees")):
                for z in x.get(sens, ()):
                    lot, clos = z["lot"], z.get("exercices_clos")
                    if clos is None:
                        continue
                    acte, jouissance = (date.fromisoformat(z[c]) for c in ("le", "jouissance_le"))
                    premier = min(acte.year, jouissance.year)
                    suite = [premier + i for i in range(max(len(clos), 1))]
                    egal(f"exercices clos de {lot}", clos, suite, ou)
                    for an in clos:
                        if (lot, an) not in apprises:
                            continue
                        # Le même calcul que celui des tables du PRD et du modèle.
                        lu, le = apprises[lot, an]
                        vente_ = Transfert("Nadia", "Ida", acte, jouissance, le)
                        juste = simule([vente_], CHARGES, le)["corrections"].get(an, {})
                        qui = "Nadia" if sens == "sorties" else "Ida"
                        egal(f"écriture corrective de {an}, {cote}", lu, juste.get(qui), ou)
                    for a in x["appels"]:
                        annee = date.fromisoformat(a["periode_debut"]).year
                        bouge = a["etat"] == "passe" or "remplace" in a
                        if a["lot"] == lot and annee in clos and bouge:
                            ecarts.append(
                                f"exercice clos : appel de {annee} qui change de mains, chez {cote}"
                                f" de {lot} dans {ou}"
                            )
                    for e in x.get("ecarts", ()):
                        if sens == "entrees" and e["lot"] == lot and e.get("exercice") in clos:
                            ecarts.append(
                                f"exercice clos : écart de {e['exercice']} chez l'acheteur de {lot}"
                                f" dans {ou}"
                            )

    def ecritures_correctives():
        """C19 : une ligne par personne et par lot, somme nulle, l'erreur citée, jamais un autre montant."""
        for ou, x in partout("ecritures_correctives"):
            annees = [e["exercice"] for e in x["ecritures_correctives"]]
            egal("écriture corrective : une par exercice", annees, sorted(set(annees)), ou)
            for e in x["ecritures_correctives"]:
                lignes, nom = e["lignes"], f"écriture corrective de {e['exercice']}"
                qui = [(n["personne"], n["lot"]) for n in lignes]
                egal(f"{nom} : une ligne par personne et par lot", len(qui), len(set(qui)), ou)
                for n in lignes:
                    dit = montants(n["calcul"])[-1]
                    egal(f"{nom} : calcul", dit, n["centimes"], ou)
                    if not n["centimes"]:
                        ecarts.append(f"{nom} : une ligne à zéro dans {ou}")
                # Chaque copropriétaire ne lit que ses lignes : l'autre côté se compare ailleurs.
                if "depart_centimes" in x:
                    dues = {z["ecriture"]: z for z in x.get("sommes_sans_appel", ()) if "ecriture" in z}
                    reclame = -sum(n["centimes"] for n in lignes)
                    lu = dues.get(e["identifiant"], {}).get("centimes")
                    egal(f"{nom} : somme à payer", lu, reclame if reclame > 0 else None, ou)
                else:
                    egal(f"{nom} : somme des lignes", sum(n["centimes"] for n in lignes), 0, ou)
                if "inscrite_dans" in e and e["inscrite_dans"] <= e["exercice"]:
                    ecarts.append(f"{nom} : inscrite dans un exercice clos dans {ou}")

    def corrections_de_vente():
        """C8 : la correction d'une vente confirmée change l'argent, jamais les titulaires."""
        for ou, x in partout("avant"):
            if "acte_le" not in x["avant"]:
                continue
            entiere = int(part(CHARGES, "A2"))
            for an in {date.fromisoformat(y["jouissance_le"]).year for y in (x, x["avant"])}:
                bornes = (date(an, 1, 1), date(an, 12, 31))
                sien, dit = (
                    part_du_vendeur(entiere, *bornes, date.fromisoformat(y["jouissance_le"]))
                    for y in (x, x["avant"])
                )
                lignes = [
                    n["centimes"]
                    for e in x.get("ecritures_correctives", ())
                    if e["exercice"] == an
                    for n in e["lignes"]
                ]
                if lignes:
                    # Ce que la personne qui a vendu doit en moins, elle le reçoit ; l'autre le doit.
                    egal(f"correction de vente : lignes de {an}", lignes, [dit - sien, sien - dit], ou)
                for m in (sien, dit):
                    if m not in montants(x["calcul"]):
                        ecarts.append(f"correction de vente : {m} absent du calcul dans {ou}")
            egal("correction de vente : acheteur", "acquereurs" in x or "titulaires" in x, False, ou)

    def charges_validees(x):
        """C19 : une charge compte à sa validation. Payées, plus celles que l'ACP doit encore."""
        payees = -sum(m["centimes"] for m in x["mouvements"] if "charge" in m)
        return payees + x["dettes_centimes"] - x["reprise"]["dettes_centimes"]

    def charges_ordinaires_connues():
        reprise = exemple("POST /reprise", "demande")
        connues = {z["exercice"]: z["centimes"] for z in reprise["charges_ordinaires"]}
        for x in nommes("GET /exercices/{exercice}", "200").values():
            if x["etat"] == "clos":
                connues[x["exercice"]] = charges_validees(x)
        return connues

    def budget():
        connues = charges_ordinaires_connues()
        fiche = next(iter(ops["POST /acps"]["requestBody"]["content"].values()))
        reception = date.fromisoformat(valeurs(fiche)[0]["reception_provisoire_le"])
        for ou, x in partout("total_centimes"):
            total = sum(z["centimes"] for z in x["lignes"])
            egal("budget : total", x["total_centimes"], total, ou)
            champs = sorted(c for c in x if c.startswith(("reserve_minimum", "reserve_insuf")))
            if x["nature"] == "extraordinaire":
                egal("budget extraordinaire : réserve minimum", champs, [], ou)
                continue
            origine, de = x["reserve_minimum_origine"], x.get("reserve_minimum_exercice")
            if origine == "budget_propose":
                egal("budget : exercice de la base", de, None, ou)
                attendue = total
            else:
                egal("budget : origine", de == x["exercice"] - 1, origine == "exercice_precedent", ou)
                attendue = connues.get(de)
            egal("budget : base de la réserve", x["reserve_minimum_base_centimes"], attendue, ou)
            if attendue is None:
                continue
            minimum = reserve_minimum(attendue)
            egal("budget : réserve minimum", x["reserve_minimum_centimes"], minimum, ou)
            # C2 : l'exercice qui contient le cinquième anniversaire est le premier signalé.
            due = x["exercice"] >= reception.year + 5 and origine != "budget_propose"
            manque = due and x["reserve_centimes"] < minimum
            egal("budget : réserve insuffisante", x["reserve_insuffisante"], manque, ou)

    def mois(appel):
        debut, fin = (date.fromisoformat(appel[f"periode_{b}"]) for b in ("debut", "fin"))
        return (fin.year - debut.year) * 12 + fin.month - debut.month + 1

    def budgets():
        """Nature et exercice -> total et réserve de chaque budget montré."""
        connus = {}
        for _, x in partout("total_centimes"):
            montre = (x["total_centimes"], x["reserve_centimes"])
            connus.setdefault((x["nature"], x["exercice"]), set()).add(montre)
        return connus

    def appel():
        connus = budgets()
        montres = partout("dont_reserve_centimes")
        annules = {}
        for ou, x in montres:
            if "annule_centimes" in x:
                annules[x["identifiant"]] = x["annule_centimes"]
            if x["etat"] == "passe":
                # C8, C13 : il passe en entier, même déjà payé.
                egal("appel passé : montant", x["annule_centimes"], x["centimes"], ou)
        for ou, x in montres:
            if "remplace" in x:
                # C3 : un appel renvoyé ne redemande que ce qui restait dû.
                egal("appel renvoyé : montant", x["centimes"], annules.get(x["remplace"]), ou)
                continue
            annee = date.fromisoformat(x["periode_debut"]).year
            choix = connus.get((x["nature"], annee), set())
            if x["nature"] == "extraordinaire":
                # Plusieurs budgets la même année : le calcul dit lequel, il doit être connu.
                lu = montants(x["calcul"])[0]
                choix = {b for b in choix if b[0] == lu} or {(b, 0) for b in [base(x["calcul"])] if b}
            if len(choix) != 1:
                ecarts.append(f"appel : {x['identifiant']} sans budget connu dans {ou}")
                continue
            total, reserve = next(iter(choix))
            n = Fraction(mois(x), 12)
            egal("appel : montant", x["centimes"], part((total + reserve) * n, x["lot"]), ou)
            egal("appel : réserve", x["dont_reserve_centimes"], part(reserve * n, x["lot"]), ou)

    def fonds():
        for ou, x in partout("compte_roulement_centimes"):
            equilibre("comptes" if "tresorerie_centimes" in x else "reprise", x, ou)

    def comptes():
        exercices = nommes("GET /exercices/{exercice}", "200")
        trimestre = mois(exemple("GET /appels", "200")["elements"][0])
        connues = donnes | {exemple("POST /charges", "201")["centimes"], 0}
        lots = {z["identifiant"]: n for n, z in identites().items()}
        for nom, x in exercices.items():
            ou, depart = f"GET /exercices, {nom}", x["reprise"]
            clos = x["etat"] == "clos"
            # Un exercice clos a tout appelé, un exercice ouvert un trimestre.
            n = Fraction(12 if clos else trimestre, 12)
            hors_reserve = reserve = 0
            for b in x["budgets"]:
                n_ = n if b["nature"] == "ordinaire" else 1
                hors_reserve += b["total_centimes"] * n_
                reserve += b["reserve_centimes"] * n_
            externes = [m for m in x["mouvements"] if m["nature"] != "virement_interne"]
            egal("comptes : recettes", x["recettes_centimes"], somme(externes, 1), ou)
            egal("comptes : dépenses", x["depenses_centimes"], -somme(externes, -1), ou)
            caisses = ("compte_roulement_centimes", "compte_reserve_centimes", "especes_centimes")
            tresorerie = sum(x[k] for k in caisses)
            egal("comptes : trésorerie", x["tresorerie_centimes"], tresorerie, ou)
            attendue = sum(depart[k] for k in caisses) + sum(m["centimes"] for m in externes)
            egal("comptes : trésorerie, mouvements", tresorerie, attendue, ou)

            # C19 : la charge baisse son fonds à la validation, le paiement éteint la dette.
            valide = charges_validees(x)
            if valide not in connues:
                ecarts.append(f"comptes : roulement, charges validées de {valide} inconnues dans {ou}")
            frais = x["frais_extraordinaires"]
            for f in frais:
                reste = f["appele_centimes"] - f["valide_centimes"]
                egal("comptes : frais extraordinaires", f["reste_centimes"], reste, ou)
            avances = sum(f["reste_centimes"] for f in frais if not f["termine"])
            ecart = hors_reserve - valide - avances if clos else 0
            roulement = depart["roulement_centimes"] + hors_reserve - valide - ecart
            egal("comptes : roulement", x["roulement_centimes"], roulement, ou)
            egal("comptes : réserve", x["reserve_centimes"], depart["reserve_centimes"] + reserve, ou)
            fixe = roulement - avances if clos else depart["roulement_permanent_centimes"]
            egal("comptes : roulement permanent", x["roulement_permanent_centimes"], fixe, ou)

            rendus = {z["lot"]: z["centimes"] for z in x.get("regularisations", ())}
            if clos:
                egal("comptes : écarts", rendus, {i: part(ecart, m) for i, m in lots.items()}, ou)
            for z in depart["soldes"]:
                lot, lignes = lots[z["lot"]], [s for s in x["soldes"] if s["lot"] == z["lot"]]
                payes = sum(m["centimes"] for m in x["mouvements"] if m.get("lot") == lot)
                solde = z["centimes"] - part(hors_reserve + reserve, lot) + payes
                solde += part(ecart, lot) if clos else 0
                # C8 : le vendeur a sa ligne, avec son roulement rendu ; l'acheteur doit le sien.
                attendus, rendu = [(False, solde)], part(permanent(), lot)
                if any("ancien_titulaire" in s for s in lignes):
                    attendus = [(False, -rendu), (True, solde + rendu)]
                lus = sorted(("ancien_titulaire" in s, s["centimes"]) for s in lignes)
                egal(f"comptes : solde de {lot}", lus, attendus, ou)

    def somme(mouvements, signe):
        return sum(m["centimes"] for m in mouvements if m["centimes"] * signe > 0)

    def identites():
        """Le numéro d'un lot et son identifiant, dans l'ordre de l'acte et de la reprise."""
        soldes = exemple("POST /reprise", "demande")["soldes"]
        return {n: {"identifiant": s["lot"]} for n, s in zip(quotites(), soldes, strict=True)}

    def vote():
        for ou, x in partout("base_calcul"):
            egal("vote : voix", x["pour"] + x["contre"], x["base_calcul"], ou)
            # Une autre majorité dans un exemple demande d'écrire ici son calcul.
            seuils = {"deux_tiers": lambda n: -(-2 * n // 3), "absolue": lambda n: n // 2 + 1}
            if x["majorite"] not in seuils:
                ecarts.append(f"vote : nature : {x['majorite']} : son calcul reste à écrire ici ({ou})")
                continue
            seuil = seuils[x["majorite"]]
            egal("vote : majorité", x["requis"], seuil(x["base_calcul"]), ou)
            issue = "adopte" if x["pour"] >= x["requis"] else "rejete"
            egal("vote : résultat", x["resultat"], issue, ou)
            # G11 : l'autre résultat se refait avec les voix écartées, selon les votes notés.
            if "resultat_avec_ces_voix" in x:
                choix = {b["personne"]: b["choix"] for b in x["bulletins"]}
                ecartees = [(y["voix"], choix[y["personne"]["personne"]]) for y in x["sans_droit"]]
                pour = x["pour"] + sum(n for n, c in ecartees if c == "pour")
                emises = x["base_calcul"] + sum(n for n, c in ecartees if c in ("pour", "contre"))
                issue = "adopte" if pour >= seuil(emises) else "rejete"
                egal("vote : résultat avec ces voix", x["resultat_avec_ces_voix"], issue, ou)

    def vente():
        route = "POST /ventes/{vente}/transfert"
        demandes = nommes(route, "demande")
        charge = exemple("POST /charges", "201")
        nettoyage = next(p["centimes"] for p in charge["parts"] if p["lot"] == "A2")
        ordinaire = exemple("POST /budgets", "201")
        assurance = int(part(ordinaire["lignes"][0]["centimes"], "A2"))
        trimestre = Fraction(ordinaire["total_centimes"] + ordinaire["reserve_centimes"], 4)
        rendu = part(permanent(), "A2")
        for nom, x in nommes(route, "201").items():
            if "titulaires" in x or "avant" in x:
                continue  # Une correction n'est pas une vente : voir `correction` et `corrections_de_vente`.
            demande, ou = demandes.get(nom), f"{route}, {nom}"
            if demande:
                for champ in ("acte_le", "jouissance_le"):
                    egal(f"vente : {champ}", x[champ], demande[champ], ou)
            jouissance = date.fromisoformat(x["jouissance_le"])
            sortant = entrant = 0
            if jouissance.year == charge["exercice"]:
                periodes = (
                    (nettoyage, charge["periode_debut"], charge["periode_fin"]),
                    (assurance, f"{jouissance.year}-01-01", f"{jouissance.year}-12-31"),
                )
                for montant, debut, fin in periodes:
                    bornes = (date.fromisoformat(debut), date.fromisoformat(fin))
                    sien = part_du_vendeur(montant, *bornes, jouissance)
                    sortant, entrant = sortant + sien, entrant + montant - sien
            egal("vente : part du sortant", x["charges_sortant_centimes"], sortant, ou)
            egal("vente : part de l'entrant", x["charges_entrant_centimes"], entrant, ou)
            egal("vente : roulement remboursé", x["roulement_rembourse_centimes"], rendu, ou)
            egal("vente : roulement appelé", x["roulement_appele_centimes"], rendu, ou)
            # C13 : avec procuration, les travaux déjà appelés passent. C8 : sans demande montrée,
            # c'est l'appel ordinaire parti après l'acte.
            passe = part(trimestre, "A2")
            if demande:
                assemblees = demande.get("assemblees_avant_acte", ())
                votes = [base(m[0]) for m in TRAVAUX.finditer(x["calcul"])]
                avec = any(a["acheteur_avait_procuration"] for a in assemblees)
                passe = sum(part(v or 0, "A2") for v in votes) if avec else 0
                if avec and None in votes or avec != bool(votes):
                    ecarts.append(f"vente : travaux sans montant connu dans {ou}")
            egal("vente : appels passés", x["appels_passes_centimes"], passe, ou)
            signale(x, demande, ou)
        if not any("procurations_a_verifier" in x for x in nommes(route, "201").values()):
            ecarts.append("vente : aucun signalement montré")

    def correction():
        """C8 : le solde de départ et les appels passent, ce qui est payé reste, le roulement aussi."""
        route = "POST /ventes/{vente}/transfert"
        reprise, demande = exemple("POST /reprise", "demande"), nommes(route, "demande")["correction"]
        departs = {s["lot"]: s["centimes"] for s in reprise["soldes"]}
        depart = departs[identites()["A2"]["identifiant"]]
        ordinaire = exemple("POST /budgets", "201")
        trimestre = Fraction(ordinaire["total_centimes"] + ordinaire["reserve_centimes"], 4)
        # Ce que la personne remplacée avait payé : son départ et l'appel, tous deux partis.
        passe = part(trimestre, "A2")
        champs = ("personne", "droit", "numerateur", "denominateur")

        def qui(titulaires):
            return [tuple(z[c] for c in champs) for z in titulaires]

        for nom, x in nommes(route, "201").items():
            if "titulaires" not in x:
                continue
            ou, situation = f"{route}, {nom}", SITUATIONS_DE_CORRECTION.get(nom)
            if situation is None:
                ecarts.append(f"correction : {nom} : situation inconnue du gate")
                continue
            apres = situation == "reprise inscrite"
            attendus = [depart, passe, passe - depart] if apres else [0, 0]
            egal("correction : premier jour", x["effet"], reprise["date"], ou)
            egal("correction : titulaires", qui(x["titulaires"]), qui(demande["titulaires"]), ou)
            egal("correction : pièce", x["piece"], demande["piece"], ou)
            if situation != "lot sans titulaire":  # Un autre lot, donc un autre motif.
                egal("correction : motif", x["motif"], demande["motif"], ou)
            egal("correction : départ", x["solde_de_depart_centimes"], attendus[0], ou)
            egal("correction : appels passés", x["appels_passes_centimes"], attendus[1], ou)
            egal("correction : calcul", montants(x["calcul"]), attendus if apres else [], ou)

        lus = ops["GET /moi/donnees"]["responses"]["200"]["content"]["application/json"]["examples"]
        for z in lus["personne_remplacee"]["value"]["apres_correction"]:
            total = sum(m["centimes"] for m in z["paiements"])
            egal("mes données : avoir", z["avoir_centimes"], total)
            egal("mes données : avoir d'après la correction", z["avoir_centimes"], passe - depart)

    def lots_corriges():
        """B2 : dans une erreur de saisie, un lot reste, ou un autre dit qu'il le remplace."""
        route = "POST /actes-de-base"
        avant = {x["numero"]: x for x in exemple(route, "demande")["lots"]}
        for nom, acte in nommes(route, "demande").items():
            if acte.get("fondement", {}).get("nature") != "erreur_de_saisie":
                continue
            ou, numeros = f"acte de base, {nom}", {x["numero"] for x in acte["lots"]}
            egal(f"{ou} : total", sum(x["quotites"] for x in acte["lots"]), acte["total"])
            cites = [n for x in acte["lots"] for n in x.get("issu_de", ())]
            ecarts.extend(f"{ou} : {n} cité, inconnu" for n in cites if n not in avant)
            for n in sorted(set(avant) - numeros - set(cites)):
                ecarts.append(f"{ou} : {n} retiré sans remplaçant")
            for x in acte["lots"] if nom == "lot_renumerote" else ():
                for n in x.get("issu_de", ()):
                    if n in avant:
                        change = {**x, "numero": n}
                        change.pop("issu_de")
                        egal(f"{ou} : {x['numero']}", change, avant[n])

    def signale(x, demande, ou):
        # C13 : le signalement rend la déclaration du constat, assemblée par assemblée.
        lignes = x.get("procurations_a_verifier", ())
        if lignes and not demande:
            ecarts.append(f"vente : signalement sans la demande dans {ou}")
            return
        for z in lignes:
            declare = {
                a["assemblee"]: a["acheteur_avait_procuration"]
                for a in demande.get("assemblees_avant_acte", ())
            }.get(z["assemblee"], "aucune déclaration")
            egal("vente : procuration à vérifier", z["acheteur_avait_procuration"], declare, ou)
            if not demande["compromis_le"] <= z["tenue_le"] <= demande["acte_le"]:
                ecarts.append(f"vente : assemblée à vérifier hors de la période dans {ou}")

    def deux_cotes():
        # C13 : vendeur et acheteur lisent la même vente. Les exemples vont par paire, « vendeur_x »
        # et « acheteur_x ». Seul un exemple avec procuration ne peut pas rester sans l'autre côté.
        cotes, ecritures = {}, {}
        for nom, x in nommes("GET /ma-part", "200").items():
            for cote, sens in (("vendeur", "sorties"), ("acheteur", "entrees")):
                if nom.startswith(f"{cote}_"):
                    cas = nom.removeprefix(f"{cote}_")
                    cotes.setdefault(cas, {})[cote] = x.get(sens, [])
                    ecritures[cas, cote] = x.get("ecritures_correctives", ())
        montrees = False
        for cas, lus in cotes.items():
            avec = any("procurations" in z for lignes in lus.values() for z in lignes)
            montrees = montrees or avec
            if len(lus) < 2:
                if avec:
                    ecarts.append(f"vente des deux côtés : {cas} n'a qu'un côté")
                continue
            vendus, achetes = ({z["lot"]: z for z in lus[c]} for c in ("vendeur", "acheteur"))
            egal("vente des deux côtés : lots", sorted(achetes), sorted(vendus), cas)
            for lot in set(vendus) & set(achetes):
                for champ in (
                    "le", "jouissance_le", "compromis_le", "procurations", "exercices_clos",
                    "dates_corrigees",
                ):  # fmt: skip
                    lu, attendu = achetes[lot].get(champ), vendus[lot].get(champ)
                    egal(f"vente des deux côtés : {champ}", lu, attendu, cas)
            # C19 : ce qui est rendu à l'un est réclamé à l'autre, pour la même erreur.
            tenues = [
                {
                    (e["identifiant"], e["exercice"], e["erreur"], e["origine"], n["lot"]): signe * n["centimes"]
                    for e in ecritures.get((cas, cote), ())
                    for n in e["lignes"]
                }
                for cote, signe in (("acheteur", -1), ("vendeur", 1))
            ]
            egal("vente des deux côtés : écritures correctives", *tenues, cas)
        if not montrees:
            ecarts.append("vente des deux côtés : aucune procuration montrée")

    def ma_part():
        lots = identites()
        reprise = exemple("POST /reprise", "demande")
        departs = {s["lot"]: s["centimes"] for s in reprise["soldes"]}
        avant = reprise["roulement_centimes"] - permanent()
        for ou, x in partout("depart_centimes"):
            entrees, sorties = x.get("entrees", []), x.get("sorties", [])
            appels, ecarts_lus = x["appels"], x.get("ecarts", [])
            # C3, C8 : un appel renvoyé compte pour ce qui en est payé, un appel passé pour zéro.
            du = {z["identifiant"]: z["centimes"] - z.get("annule_centimes", 0) for z in appels}
            paye = sum(z["centimes"] for z in x["paiements"])
            attendu = x["depart_centimes"] - sum(du.values()) + paye
            # C8 : la part du roulement est appelée à l'acheteur, et rendue au vendeur.
            attendu += sum(z["centimes"] for z in sorties) - sum(z["centimes"] for z in entrees)
            # C19 : à la clôture, l'écart est rendu s'il est positif, réclamé s'il est négatif.
            attendu += sum(z["centimes"] for z in ecarts_lus)
            # C19 : mes lignes d'écriture corrective, rendues ou réclamées.
            corrige = x.get("ecritures_correctives", ())
            attendu += sum(n["centimes"] for e in corrige for n in e["lignes"])
            egal("ma part : solde", x["solde_centimes"], attendu, ou)
            for champ, lignes in (
                ("roulement_rendu_centimes", sorties),
                ("regularisation_centimes", ecarts_lus),
            ):
                total = sum(z["centimes"] for z in lignes) if lignes else None
                egal(f"ma part : {champ}", x.get(champ), total, ou)
            jour_de_sortie = max((z["le"] for z in sorties), default=None)
            egal("ma part : jour de l'acte", x.get("arrete_le"), jour_de_sortie, ou)

            for z in x["paiements"]:
                if "affectations" in z:
                    somme_ = sum(a["centimes"] for a in z["affectations"])
                    egal("ma part : affectations", somme_, z["centimes"], ou)
            eteint = [(z.get("lot"), a) for z in x["paiements"] for a in z.get("affectations", ())]
            for z in appels:
                i = z["identifiant"]
                reste = du[i] - sum(a["centimes"] for _, a in eteint if a.get("appel") == i)
                egal(f"ma part : reste de l'appel {i}", z["reste_centimes"], reste, ou)

            for z in sorties:
                egal("ma part : roulement rendu", z["centimes"], part(permanent(), z["lot"]), ou)
            for z in entrees:
                n = z["lot"]
                egal("ma part : roulement appelé", z["centimes"], part(permanent(), n), ou)
                regle = [a for lot, a in eteint if lot == n and a["dette"] == "roulement_d_entree"]
                reste = z["centimes"] - sum(a["centimes"] for a in regle)
                egal("ma part : reste du roulement", z["reste_centimes"], reste, ou)

            # C8 : un lot acheté ensuite part de zéro, le jour de l'acte. Les autres, de la reprise.
            achetes = {z["lot"] for z in entrees}
            anciens = [lots[n]["identifiant"] for n in x["lots"] if n not in achetes]
            depart = sum(departs[i] for i in anciens)
            jour_ = reprise["date"] if anciens else min(z["le"] for z in entrees)
            pieces = reprise["pieces"] if anciens else []
            egal("ma part : départ", x["depart_centimes"], depart, ou)
            egal("ma part : jour du départ", x["depart_le"], jour_, ou)
            egal("ma part : pièces du départ", x["depart_pieces"], pieces, ou)

            for e in ecarts_lus:
                # C19 : mes appels hors réserve de cet exercice, moins ma part des charges validées
                # prises sur le roulement, payées ou non. Une nature à la fois.
                def du_lot(z, e=e):
                    return z["lot"] == e["lot"] and z["nature"] == e["nature"]

                if e["nature"] == "avant_reprise":
                    egal("ma part : écart d'avant la reprise", e["centimes"], part(avant, e["lot"]), ou)
                    continue
                # La réserve d'un appel renvoyé est déjà dans celle de l'appel d'origine.
                hors_reserve = 0
                for z in appels:
                    if du_lot(z) and z["periode_debut"][:4] == str(e["exercice"]):
                        hors_reserve += du[z["identifiant"]]
                        if z["etat"] != "passe" and z.get("remplace") not in du:
                            hors_reserve -= z["dont_reserve_centimes"]
                charges = [p for p in x["parts"] if du_lot(p) and p["fonds"] == "roulement"]
                ecart = hors_reserve - sum(p["centimes"] for p in charges)
                egal("ma part : écart de clôture", e["centimes"], ecart, ou)

        # Le premier exemple se lit au même moment que les comptes de l'exercice en cours.
        x = exemple("GET /ma-part", "200")
        soldes = [
            s["centimes"]
            for s in exemple("GET /exercices/{exercice}", "200")["soldes"]
            if s["lot"] == lots[x["lots"][0]]["identifiant"]
            and ("ancien_titulaire" in s) == ("arrete_le" in x)
        ]
        egal("ma part : solde du lot", [x["solde_centimes"]], soldes)

    def convocation():
        x = exemple("POST /assemblees/{assemblee}/convocation", "201")
        par_canal = [(z["canal"] == "courriel", z["personne"]) for z in x["destinataires"]]
        courriels = sum(c for c, _ in par_canal)
        egal("convocation : courriels", x["envoyees_par_courriel"], courriels)
        egal("convocation : papier", [z["personne"] for z in x["a_recommander"]], [p for c, p in par_canal if not c])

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
                    # Le second facteur protège un compte : ce refus-là ne cite pas de règle.
                    if code == "403" and x.get("code") != "second_facteur_requis":
                        if x.get("regle") not in regles:
                            ecarts.append(f"{route} [403] : règle {x.get('regle')} inconnue")
                    champ = x.get("champ")
                    if champ is None and x.get("code") == "champ_invalide":
                        ecarts.append(f"{route} [{code}] : champ_invalide sans son champ")
                    if champ is not None:
                        corps = [c["schema"] for c in op.get("requestBody", {}).get("content", {}).values()]
                        connu = any(a_le_champ(api, c, champ.split(".")) for c in corps)
                        if not connu and champ not in {q.get("name") for q in op.get("parameters", [])}:
                            ecarts.append(f"{route} [{code}] : champ {champ} absent de la demande")

    def calculs():
        for ou, x in objets_des_exemples(api):
            for champ in ("calcul", "explication", "message"):
                for faux in egalites_fausses(x.get(champ) or ""):
                    ecarts.append(f"calcul faux, {faux} dans {ou}")
        for ou, op in ops.items():
            for noeud in (op.get("requestBody", {}), *op["responses"].values()):
                for contenu in noeud.get("content", {}).values():
                    for nom, e in contenu.get("examples", {}).items():
                        for faux in egalites_fausses(e.get("description", "")):
                            ecarts.append(f"calcul faux, {faux} dans {ou}, {nom}")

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
        ("dates des parts", dates_des_parts),
        ("budget", budget),
        ("appel", appel),
        ("fonds", fonds),
        ("comptes", comptes),
        ("vote", vote),
        ("vente", vente),
        ("correction", correction),
        ("lots corrigés", lots_corriges),
        ("ma part", ma_part),
        ("exercices clos", exercices_clos),
        ("écritures correctives", ecritures_correctives),
        ("corrections de vente", corrections_de_vente),
        ("vente des deux côtés", deux_cotes),
        ("convocation", convocation),
        ("droits", droits),
        ("refus", refus),
        ("calculs", calculs),
        ("numéros", numeros),
    ):
        try:
            calcul()
        except (KeyError, IndexError, TypeError, ValueError, StopIteration) as e:
            ecarts.append(f"{nom} : illisible, {type(e).__name__} {e}")
    # S4, S5 : ce que la commande du serveur ou un geste sur un courriel annonce.
    natures = api["components"]["schemas"]["Annonce"]["properties"]["nature"]["enum"]
    for nature in ANNONCES:
        if nature not in natures:
            ecarts.append(f"annonce {nature} : absente du contrat")
    for ou, x in objets_des_exemples(api):
        if x.get("nature") in natures and "@" in x.get("texte", ""):
            ecarts.append(f"{ou} : annonce {x['nature']} : montre un courriel")
        if x.get("nature") == "courriel_modifie" and "a_poster" in x:
            if x["courriel"] != "papier":
                ecarts.append(f"{ou} : annonce courriel_modifie : se poste")
            if len(x["a_poster"]) != 1:
                ecarts.append(f"{ou} : annonce courriel_modifie : une seule personne")
        if x.get("nature") == "adresse_modifiee":
            if x["courriel"] != "papier":
                ecarts.append(f"{ou} : annonce adresse_modifiee : se poste")
            if "a_poster" in x:
                ecarts.append(f"{ou} : annonce adresse_modifiee : l'administratrice la poste elle-même")
            if ADRESSE.search(x["texte"]):
                ecarts.append(f"{ou} : annonce adresse_modifiee : montre une adresse")
        if ADRESSE.search(x.get("annonce_a_poster", {}).get("texte", "")):
            ecarts.append(f"{ou} : annonce à poster : montre une adresse")
    ecarts += [*assemblees_mal_montrees(api), *comptes_mal_montres(api)]
    ecarts += [*assemblees_remplacees_mal_montrees(api), *decisions_d_ailleurs_mal_dites(api)]
    ecarts += [*dossiers_mal_montres(api), *remboursements_mal_montres(api)]
    ecarts += [*seance_mal_gardee(api), *mes_donnees_mal_dites(api), *litiges_mal_dits(api)]
    ecarts += [*liens_et_pieces_mal_caches(api, modele), *fins_de_mandat_mal_dites(api)]
    ecarts += [*pieces_de_fin_mal_montrees(api), *accords_mal_dits(api), *phrases_qui_nomment(api)]
    ecarts += [*remises_mal_montrees(api), *gestes_hors_mandat(api)]
    ecarts += [*partie_adverse_mal_refusee(api, modele), *decisions_attaquees_mal_dites(api)]
    ecarts += [*fin_des_votes_mal_dite(api, modele), *votes_retenus_mal_dits(api)]
    rendues = ops["POST /personnes"]["responses"]["200"]["content"]["application/json"]["examples"]
    if "annonce_a_poster" not in rendues.get("adresse_corrigee", {}).get("value", {}):
        ecarts.append("adresse corrigée : l'administratrice ne reçoit pas l'annonce à poster")
    return ecarts


MONTANT = re.compile(r"(?<![\dA-Z,])-?\d{1,3}(?: \d{3})*,\d\d(?!\d)")
NOMBRE = r"\d{1,3}(?: \d{3})*(?:,\d+)?"
TERME = rf"\(?-?{NOMBRE}\)?(?: €\)?)?(?: (?!et |ou )[a-zàéèêç']+)*"
SOMME = rf"{TERME}(?: [×/+-] {TERME})*"
TRAVAUX = re.compile(rf"Travaux votés [^:]*: {NOMBRE} €")
# Les Tilleuls, lot A2 : la donnée d'essai du PRD, en centimes. Le reste s'en déduit.
A2, TOTAL = 160, 1000
PERMANENT, BUDGET, RESERVE, CHARGES = 300000, 1200000, 60000, 1100000
DEPART = -2500  # le solde de départ de A2
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def centimes(texte):
    return int(re.sub(r"[ ,]", "", texte))


def montants(texte):
    return [centimes(x) for x in MONTANT.findall(texte)]


def arrondi(fraction):
    """Au centime le plus proche ; un montant négatif s'arrondit comme le positif (C13)."""
    entier = int(abs(fraction) + Fraction(1, 2))
    return entier if fraction >= 0 else -entier


def part_du_vendeur(part, debut, fin, jouissance):
    """C13 : une charge ordinaire se partage au jour près, le jour de jouissance à l'acheteur."""
    jours = (fin - debut).days + 1
    siens = min(max((jouissance - debut).days, 0), jours)
    return arrondi(Fraction(part * siens, jours))


def reserve_minimum(base):
    """C2 : 5 % de la base, au centime du dessus."""
    return -(-base * 5 // 100)


def egalites_fausses(texte):
    """« 3 000,00 € × 160 / 1 000 = 480,00 € » : les deux côtés se recalculent."""

    def valeur(cote):
        net = re.sub(r"[a-zàéèêç'€ ]+", "", cote).replace(",", ".").replace("×", "*")
        if net.count("(") != net.count(")"):
            raise SyntaxError(cote)
        # Que des nombres, + - * / et des parenthèses : le motif n'en laisse pas passer d'autres.
        return eval(re.sub(r"[\d.]+", r"F('\g<0>')", net), {"F": Fraction, "__builtins__": {}})

    texte = re.sub(r"\s+", " ", texte)
    for signe in re.finditer(r" = ", texte):
        gauche = re.search(rf"({SOMME})$", texte[max(0, signe.start() - 160) : signe.start()])
        droite = re.match(SOMME, texte[signe.end() : signe.end() + 160])
        if gauche and droite and MONTANT.search(gauche[1] + " " + droite[0]):
            try:
                juste = valeur(gauche[1]) == valeur(droite[0])
            except (SyntaxError, ZeroDivisionError):
                continue
            if not juste:
                yield f"{gauche[1]} = {droite[0]}"


def tables(texte):
    """Chaque table : numéro de sa première ligne, en-têtes, lignes."""
    for bloc in re.finditer(r"(?:^ *\|.*\n)+", texte + "\n", re.M):
        lignes = [[c.strip() for c in x.strip().strip("|").split("|")] for x in bloc[0].splitlines()]
        if len(lignes) > 2:
            yield texte[: bloc.start()].count("\n") + 1, lignes[0], lignes[2:]


def jour(texte, annee=2027):
    trouve = re.search(rf"(\d+)(?:er)? ({'|'.join(MOIS)})(?: (\d{{4}}))?", texte)
    return date(int(trouve[3] or annee), MOIS.index(trouve[2]) + 1, int(trouve[1]))


def a_l_acheteur(genre, decide, appele, acte, compromis, procuration):
    """C13 : qui porte des frais extraordinaires quand le lot change de mains."""
    if decide > acte:
        return True
    if genre == "assemblée" and compromis and compromis <= decide:
        return procuration
    return appele >= acte


def verifier_table(entetes, lignes):
    """Recalcule une table de montants, reconnue à ses en-têtes. Les autres sont laissées."""

    def colonne(debut):
        return next((i for i, e in enumerate(entetes) if e.startswith(debut)), None)

    def lu(ligne, i):
        return centimes(ligne[i])

    lots = colonne("Dû par les lots") if colonne("Lots") is None else colonne("Lots")
    if None not in (colonne("Trésorerie"), lots, colonne("Égalité")):
        t, rlt, res = colonne("Trésorerie"), colonne("Roulement"), colonne("Réserve")
        dettes, nadia, ida = colonne("Dettes"), colonne("Nadia"), colonne("Ida")
        avant, quotite = None, None
        for x in lignes:
            du = lu(x, dettes) if dettes is not None else 0
            cotes = {lu(x, t) + lu(x, lots), lu(x, rlt) + lu(x, res) + du, lu(x, colonne("Égalité"))}
            if len(cotes) > 1:
                yield f"« {x[0]} » : l'égalité C19 ne tient pas"
            geste = re.search(rf"\b(?:paie|verse|rembourse)\b.*?({MONTANT.pattern})", x[0])
            if avant and geste and abs(lu(x, t) - lu(avant, t)) != centimes(geste[1]):
                yield f"« {x[0]} » : la trésorerie bouge d'un autre montant"
            if avant and nadia is not None:
                n, i = lu(x, nadia) - lu(avant, nadia), lu(x, ida) - lu(avant, ida)
                vente = re.search(rf"({NOMBRE}) × ({NOMBRE}) / ({NOMBRE})", x[0])
                if vente:
                    if centimes(vente[1]) != PERMANENT:
                        yield f"« {x[0]} » : base de la vente fausse (C8)"
                    quotite = Fraction(centimes(vente[2]), centimes(vente[3]))
                    attendu = (quotite * centimes(vente[1]),) * 2
                    juste = (n, -i) == attendu
                else:
                    rendu = lu(avant, lots) - lu(x, lots)
                    juste = quotite is not None and (n, i) == (rendu * quotite, 0)
                if not juste:
                    yield f"« {x[0]} » : soldes de la vente faux (C8)"
            avant = x
    elif None not in (colonne("Départ"), colonne("Appelé"), colonne("Solde")):
        appele = BUDGET * 6 // 12 * A2 // TOTAL
        charges = CHARGES * A2 // TOTAL
        nadia = part_du_vendeur(charges, date(2027, 1, 1), date(2027, 12, 31), date(2027, 6, 15))
        ecarts = {"Nadia": appele - nadia, "Ida": appele - (charges - nadia)}
        for x in lignes:
            depart, appels, paye, rlt, ecart, solde = map(centimes, x[1:7])
            if solde != depart - appels + paye + rlt + ecart:
                yield f"« {x[0]} » : solde faux (C19)"
            if abs(rlt) != PERMANENT * A2 // TOTAL:
                yield f"« {x[0]} » : part du roulement permanent fausse (C8)"
            if ecart and ecart != ecarts[x[0].split(",")[0]]:
                yield f"« {x[0]} » : écart de clôture faux (C13, C19)"
    elif None not in (colonne("Base"), colonne("Minimum")):
        for x in lignes:
            if montants(x[colonne("Minimum")]) != [reserve_minimum(montants(x[colonne("Base")])[0])]:
                yield f"« {x[0]} » : réserve minimum fausse (C2)"
    elif None not in (colonne("Ancien appel"), colonne("Nouvel appel")):
        for x in lignes:
            ancien, paye, neuf, reserve = map(centimes, x[1:5])
            # Le roulement s'éteint avant la réserve : ce qui reste est d'abord de la réserve.
            if neuf != ancien - paye or reserve != min(neuf, ancien * RESERVE // (BUDGET + RESERVE)):
                yield f"« {x[0]} » : renvoi faux (C3)"
    elif colonne("Nadia, avant la confirmation") is not None:
        appel = (BUDGET + RESERVE) * 3 // 12 * A2 // TOTAL
        rendu = PERMANENT * A2 // TOTAL
        for x in lignes:
            avant, apres, ida = map(centimes, x[1:4])
            impaye = "n'a pas payé" in x[0]
            if (avant, apres, ida) != (-appel * impaye, avant + appel + rendu, -appel - rendu):
                yield f"« {x[0]} » : appel passé faux (C8)"
    elif colonne("Les travaux coûtent") is not None:
        appele = 1000000 * A2 // TOTAL
        for x in lignes:
            part = montants(x[0])[0] * A2 // TOTAL
            attendu = [abs(appele - part)] if part != appele else []
            sens = "reçoit" if part < appele else "doit" if part > appele else "rien"
            if montants(x[1]) != [part] or montants(x[2]) != attendu or sens not in x[2]:
                yield f"« {x[0]} » : écart des travaux faux (C19)"
    elif entetes == ["Cas", "Décidé", "Appelé", "Résultat"]:
        for x in lignes:
            decide = re.split(r", compromis|, acte", x[1])[0]
            compromis = re.search(r"compromis le ([^,]+)", x[1])
            acte = re.search(r"acte le ([^,]+)", x[1])
            compromis = jour(compromis[1]) if compromis else date(2027, 4, 10)
            genre = "assemblée" if "assemblée" in decide else "autre"
            a_ida = a_l_acheteur(
                genre,
                jour(decide),
                jour(x[2]),
                jour(acte[1]) if acte else date(2027, 6, 15),
                None if "donation" in decide else compromis,
                "avec procuration" in decide,
            )
            montant = (500000 if genre == "assemblée" else 50000) * A2 // TOTAL
            porte = re.search(r"passent à (\w+)", x[3]) or re.match(r"(\w+) doit", x[3])
            if montants(x[3]) != [montant] or not porte or (porte[1] == "Ida") != a_ida:
                yield f"« cas {x[0]} » : frais extraordinaires mal attribués (C13)"


class Transfert(NamedTuple):
    de: str
    a: str
    acte: date
    jouissance: date
    confirmation: date
    rectifie: bool = False  # C8 : il corrige l'acheteur du transfert d'avant


def cloture_de(annee):
    return date(annee + 1, 3, 15)


def porteurs(ventes, part, annee):
    """C13 : ce que chacun porte d'une charge de l'année, au jour près, d'après les ventes connues."""
    siens, avant, qui = {}, 0, "Nadia"
    for z in ventes:
        jusque = part_du_vendeur(part, date(annee, 1, 1), date(annee, 12, 31), z.jouissance)
        siens[qui] = siens.get(qui, 0) + jusque - avant
        avant, qui = jusque, z.a
    siens[qui] = siens.get(qui, 0) + part - avant
    return siens


def bonnes_ventes(confirmees):
    """C8 : les ventes telles qu'elles auraient dû être. Un rectificatif vaut, pour l'argent, dès l'acte d'origine."""
    bonnes = []
    for z in confirmees:
        if z.rectifie:
            origine = bonnes.pop()
            z = origine._replace(a=z.a)
        bonnes.append(z)
    return bonnes


def ecriture_corrective(bonnes, appels, ecart, part, annee, noms):
    """C19 : ce que l'exercice clos a laissé à chacun, moins ce qu'il aurait porté avec les bonnes données."""
    un_appel = (BUDGET + RESERVE) // 4 * A2 // TOTAL
    reserve = RESERVE // 4 * A2 // TOTAL
    juste = porteurs(bonnes, part, annee)
    lignes = {}
    for nom in noms:
        laisse, du = -ecart.get(nom, 0), juste.get(nom, 0)
        for z in appels:
            if z["annee"] == annee:
                laisse += un_appel * (z["a"] == nom)
                titulaire = next((b.a for b in reversed(bonnes) if b.acte <= z["le"]), "Nadia")
                du += reserve * (titulaire == nom)
        lignes[nom] = laisse - du
    if sum(lignes.values()):
        raise ValueError(f"écriture corrective de {annee} : ses lignes ne font pas zéro (C19)")
    return lignes


def simule(ventes, charges, fin, permanent=PERMANENT):
    """Le lot A2 jusqu'au soir de `fin` (C8, C13, C19, C20). Un appel part le 20 du mois qui précède
    son trimestre, et la personne appelée le paie. Un exercice se clôt le 15 mars suivant."""
    hors_reserve = BUDGET // 4 * A2 // TOTAL
    un_appel = (BUDGET + RESERVE) // 4 * A2 // TOTAL
    rendu, part = permanent * A2 // TOTAL, charges * A2 // TOTAL
    gestes = [(z.confirmation, 1, z) for z in ventes]
    for an in range(2027, fin.year + 2):
        gestes.append((cloture_de(an), 0, an))
        departs = (date(an - 1, 12, 20), date(an, 3, 20), date(an, 6, 20), date(an, 9, 20))
        gestes += [(le, 2, an) for le in departs]
    soldes, ecarts, appels, confirmees, passes = {"Nadia": 0}, {}, [], [], 0
    corrections = {}
    # Le même jour : la clôture, puis la confirmation, puis l'appel.
    for le, genre, quoi in sorted(gestes, key=lambda g: g[:2]):
        if le > fin:
            break
        if genre == 2:
            inscrit = confirmees[-1].a if confirmees else "Nadia"
            appels.append({"le": le, "annee": quoi, "a": inscrit})
        elif genre == 1:
            # C8 : le roulement change de main une fois. Un exercice clos garde ses appels.
            confirmees.append(quoi)
            soldes[quoi.de] += rendu
            soldes[quoi.a] = soldes.get(quoi.a, 0) - rendu
            bonnes = bonnes_ventes(confirmees)
            for z in appels:
                if z["a"] == quoi.de and z["le"] >= bonnes[-1].acte and z["annee"] not in ecarts:
                    z["a"], passes = quoi.a, passes + 1
                    soldes[quoi.de] += un_appel
                    soldes[quoi.a] -= un_appel
            # C19 : chaque exercice clos garde ses comptes, une écriture corrective s'y ajoute.
            for an, ecart in ecarts.items():
                deja = corrections.setdefault(an, {})
                lignes = ecriture_corrective(bonnes, appels, ecart, part, an, soldes)
                for nom, ligne in lignes.items():
                    soldes[nom] += ligne - deja.get(nom, 0)
                    deja[nom] = ligne
        else:
            # C19 : les appels hors réserve de l'année, moins les charges au jour près.
            siens = porteurs(bonnes_ventes(confirmees), part, quoi)
            ecarts[quoi] = {
                nom: hors_reserve * sum(z["a"] == nom and z["annee"] == quoi for z in appels)
                - siens.get(nom, 0)
                for nom in soldes
            }
            for nom, ecart in ecarts[quoi].items():
                soldes[nom] += ecart
    return {
        "soldes": soldes,
        "ecarts": ecarts,
        "corrections": corrections,
        "passes": passes * un_appel,
        "rendu": rendu,
    }


def par_personne(texte):
    """« Nadia 164,38 ; Ida -4,38 ; Lin rien » : chaque nom et son montant."""
    lus = re.findall(rf"([A-Z][a-z]+) (rien|{MONTANT.pattern})", texte)
    return {nom: 0 if m == "rien" else centimes(m) for nom, m in lus}


def sans_zero(montants_):
    return {nom: m for nom, m in montants_.items() if m}


def table_d_une_vente(entetes, lignes):
    """Les tables de l'acte appris après une clôture, reconnues à leurs en-têtes."""
    if entetes[0].startswith("En €, le soir du"):
        return "soir"
    if entetes[:3] == ["Cas", "Acte", "Jouissance"]:
        return "cas"
    if entetes[0] == "Cas" and entetes[1].startswith("Écart de 2027"):
        return "resultats"
    if entetes[0] == "Solde, en €":
        return "soldes"
    if entetes[0] == "Écriture corrective, en €":
        return "corrective"
    if "Égalité" in entetes and lignes[-1][0].startswith("Confirmation"):
        return "egalite"
    return None


# Où chaque table se lit. Absente, elle ne se vérifierait plus.
TABLES_D_UNE_VENTE = {
    "prd": {"soir", "cas", "resultats", "egalite"},
    "modele": {"soldes", "corrective", "egalite"},
}


def lire_cas(ligne):
    """Une ligne de la table des cas : ses ventes, dans l'ordre, et les exercices dits clos."""
    acte, jouissance, dit = ligne[1:4]
    confirmation = jour(dit)
    ventes, de, a = [], "Nadia", "Ida"
    entre = re.search(r"d'(\w+) à (\w+)", acte)
    if entre:
        de, a = entre.groups()
        avant = re.search(r"(\w+) avait vendu à (\w+) le ([^,]+), vente confirmée le (\d+)", dit)
        le = jour(avant[3])
        ventes.append(Transfert(avant[1], avant[2], le, le, le.replace(day=int(avant[4]))))
    ventes.append(
        Transfert(de, a, jour(acte), jour(jouissance), confirmation, "rectificatif" in acte)
    )
    clos = re.search(r"((?:\d{4}(?: et )?)+) clos", dit)
    return ventes, [int(x) for x in re.findall(r"\d{4}", clos[1])] if clos else []


def lire_lignes(dit):
    """« aucune », « Nadia 1,00 ; Ida -1,00 », ou une suite « 2027 : … . 2028 : … »."""
    if dit == "aucune":
        return {}
    annees = re.split(r"(\d{4}) : ", dit)[1:] or ["2027", dit]
    return {int(an): sans_zero(par_personne(x)) for an, x in zip(annees[::2], annees[1::2], strict=True)}


def corrections_de(x):
    return {an: sans_zero(e) for an, e in x["corrections"].items() if sans_zero(e)}


def phrases_d_une_ecriture_fausses(texte, cas, autres):
    """Les montants d'écriture corrective écrits en phrases dans FR-043, refaits."""
    plat = re.sub(r"\s+", " ", texte)
    m = rf"({MONTANT.pattern}) €"

    def lignes(numero, charges):
        ventes = cas[numero][0]
        return corrections_de(simule(ventes, charges, ventes[-1].confirmation))

    def de_nadia(corrigees, an):
        return corrigees.get(an, {}).get("Nadia", 0)

    deux, le_15_juin = cas["2"][0], date(2027, 6, 15)
    x = simule(deux, CHARGES, deux[-1].confirmation)
    ligne = {"Nadia": 0, "Ida": 0, **x["corrections"].get(2027, {})}
    appels = 2 * ((BUDGET + RESERVE) // 4 * A2 // TOTAL)
    part = CHARGES * A2 // TOTAL
    bornes = (date(2027, 1, 1), date(2027, 12, 31))
    dite, juste = (part_du_vendeur(part, *bornes, j) for j in (le_15_juin, date(2027, 7, 1)))
    l2, l3, l4, l5 = (lignes(n, autres) for n in ("2", "3a", "4", "5"))
    attendues = (
        (
            rf"deux appels de 2027 partis après l'acte, {m}, et {m} d'écart de charges\. "
            rf"Avant elle, le solde de Nadia est de {m} et celui d'Ida de {m}",
            [appels, ligne["Nadia"] - appels, *(x["soldes"][n] - ligne[n] for n in ("Nadia", "Ida"))],
        ),
        (
            rf"C'était le 1er juillet\..*?devait porter {m} de charges, et non {m}\. "
            rf"L'écriture corrective réclame {m} à Nadia et rend {m} à Ida",
            [juste, dite, juste - dite, juste - dite],
        ),
        (
            rf"Les lignes passent alors à {m} dans les cas 2 et 4, à {m} dans le cas 3a et, "
            rf"dans le cas 5, à {m} pour 2027 et {m} pour 2028",
            [de_nadia(x, an) for x, an in ((l2, 2027), (l3, 2027), (l5, 2027), (l5, 2028))],
        ),
    )
    if l4.get(2027) != {"Ida": de_nadia(l2, 2027), "Lin": -de_nadia(l2, 2027)}:
        yield "prd : écriture corrective, cas 2 et 4 : montants différents (C19)"
    for motif, attendu in attendues:
        lue = re.search(motif, plat)
        if not lue:
            yield "prd : phrase d'une écriture corrective absente"
        elif [centimes(z) for z in lue.groups()] != attendu:
            yield f"prd : écriture corrective : {lue[0][-90:]!r} écrit, {attendu} attendu (C19)"


def ventes_fausses(nom, texte):
    """L'acte du 15 juin 2027 appris avant ou après la clôture, refait geste par geste."""
    ecarts, lues = [], {}
    for ligne, entetes, lignes in tables(texte):
        genre = table_d_une_vente(entetes, lignes)
        if genre:
            lues[genre] = (entetes, lignes)
    manquent = TABLES_D_UNE_VENTE[nom] - lues.keys()
    if manquent:
        return [f"{nom} : table d'un acte appris absente, {', '.join(sorted(manquent))}"]

    def egal(quoi, lu, attendu):
        if lu != attendu:
            ecarts.append(f"{nom} : {quoi} : {lu} écrit, {attendu} attendu (C8)")

    def le_15_juin(confirmation):
        return [Transfert("Nadia", "Ida", date(2027, 6, 15), date(2027, 6, 15), confirmation)]

    # Toute l'ACP : cinq appels payés, une année de charges payée, puis l'écart rendu.
    roulement, reserve = PERMANENT + BUDGET * 5 // 4 - CHARGES, BUDGET + RESERVE * 5 // 4
    ecart, tresorerie = BUDGET - CHARGES, roulement + reserve
    apres = [tresorerie, -ecart, roulement - ecart, reserve, tresorerie - ecart]
    lignes = lues["egalite"][1]
    lu = [[centimes(c) for c in x[1:]] for x in lignes]
    egal("totaux de l'ACP", lu, [[tresorerie, 0, roulement, reserve, tresorerie], apres, apres])

    if nom == "modele":
        for x in lues["soldes"][1]:
            fin = date(2028, 3, 15 if x[0].startswith("Clôture") else 20)
            refait = simule(le_15_juin(date(2028, 3, 20)), CHARGES, fin)
            # Cette table montre les soldes avant l'écriture corrective, qui a la sienne.
            ligne = refait["corrections"].get(2027, {})
            attendu = [refait["soldes"].get(n, 0) - ligne.get(n, 0) for n in lues["soldes"][0][1:]]
            egal(f"solde, {x[0]}", [centimes(c) for c in x[1:]], attendu)
        noms = lues["corrective"][0][1:]
        appels = 2 * ((BUDGET + RESERVE) // 4 * A2 // TOTAL)
        sens = {"Nadia": appels, "Ida": -appels}
        attendu = [
            [sens[n] for n in noms],
            [ligne[n] - sens[n] for n in noms],
            [refait["soldes"][n] for n in noms],
        ]
        egal("écriture corrective", [[centimes(c) for c in x[1:]] for x in lues["corrective"][1]], attendu)
        return ecarts

    entetes, lignes = lues["soir"]
    for i, titre in enumerate(entetes[1:], 1):
        x = simule(le_15_juin(jour(titre, 2028)), CHARGES, jour(entetes[0]))
        attendu = {
            "Écart de 2027, Nadia": x["ecarts"][2027]["Nadia"],
            "Écart de 2027, Ida": x["ecarts"][2027].get("Ida", 0),
            "Roulement rendu à Nadia et appelé à Ida": x["rendu"],
            "Appels qui passent de Nadia à Ida": x["passes"],
            "Écriture corrective de 2027, Nadia": x["corrections"].get(2027, {}).get("Nadia", 0),
            "Écriture corrective de 2027, Ida": x["corrections"].get(2027, {}).get("Ida", 0),
            "Solde de Nadia": x["soldes"]["Nadia"],
            "Solde d'Ida": x["soldes"]["Ida"],
        }
        egal(titre, {z[0]: 0 if z[i] == "aucune" else centimes(z[i]) for z in lignes}, attendu)

    cas = {x[0]: lire_cas(x) for x in lues["cas"][1]}
    resultats = {x[0]: x[1:] for x in lues["resultats"][1]}
    egal("cas montrés", sorted(resultats), sorted(cas))
    for numero, (ventes, clos) in cas.items():
        confirmation = ventes[-1].confirmation
        x = simule(ventes, CHARGES, confirmation)
        egal(f"cas {numero}, exercices clos", clos, sorted(x["ecarts"]))
        dits, corrige, juste, suite = resultats[numero]
        egal(f"cas {numero}, lignes", lire_lignes(corrige), corrections_de(x))
        # « Nadia 160,00, puis 160,00 pour 2028 »
        puis = re.search(rf"(\w+) {MONTANT.pattern}, puis ({MONTANT.pattern}) pour (\d{{4}})", dits)
        lu = {2027: sans_zero(par_personne(dits))}
        if puis:
            lu[int(puis[3])] = {puis[1]: centimes(puis[2])}
        jusque = simule(ventes, CHARGES, max(confirmation, date(2028, 3, 15)))["ecarts"]
        egal(f"cas {numero}, écart", lu, {an: sans_zero(e) for an, e in jusque.items()})
        egal(f"cas {numero}, soldes", sans_zero(par_personne(juste)), sans_zero(x["soldes"]))
        annees = re.split(r"(\d{4}) : ", suite)[1:]
        premiere = max(x["ecarts"], default=2026) + 1
        egal(f"cas {numero}, clôture qui suit", annees[0:1], [str(premiere)])
        for an, dit in zip(annees[::2], annees[1::2], strict=True):
            soldes = simule(ventes, CHARGES, date(int(an) + 1, 3, 15))["soldes"]
            egal(f"cas {numero}, soldes de {an}", sans_zero(par_personne(dit)), sans_zero(soldes))

    phrase = re.search(
        rf"Avec ({MONTANT.pattern}) € de charges, l'écart de 2027 devient : ([^.]*)\.",
        re.sub(r"\s+", " ", texte),
    )
    if not phrase:
        return [*ecarts, f"{nom} : écarts avec d'autres charges : phrase absente"]
    vus = []
    for bout in phrase[2].split(" ; "):
        numeros, reste = re.fullmatch(r"cas ((?:\d[ab]?(?:, (?=\d)| et )?)+), (.*)", bout).groups()
        for numero in re.findall(r"\d[ab]?", numeros):
            vus.append(numero)
            ventes = cas[numero][0]
            jusque = max(ventes[-1].confirmation, date(2028, 3, 15))
            e = simule(ventes, centimes(phrase[1]), jusque)["ecarts"][2027]
            quoi = f"avec {phrase[1]} € de charges, cas {numero}"
            egal(quoi, sans_zero(par_personne(reste)), sans_zero(e))
    egal(f"cas montrés avec {phrase[1]} € de charges", sorted(vus), sorted(cas))
    ecarts += phrases_d_une_ecriture_fausses(texte, cas, centimes(phrase[1]))
    return ecarts


def cas_de_correction_faux(prd):
    """Les cas b, g, h, i et j de FR-043, refaits. Les autres ne sont pas recalculés ici."""
    lues = [x for _, entetes, x in tables(prd) if entetes == ["Situation", "Montants attendus"]]
    if len(lues) != 1:
        yield "correction : table des cas absente, ou écrite deux fois"
        return
    cas = {x[0][0]: (x[0], x[1].replace("+", "")) for x in lues[0]}
    if "".join(cas) != "abcdefghij":
        yield f"correction : cas {', '.join(cas)} écrits, a à j attendus"
        return

    def vente(texte, confirmation=None):
        acte = jour(texte)
        return Transfert("Nadia", "Ida", acte, acte, confirmation or acte.replace(day=25))

    def compare(nom, noms, attendus):
        dits = cas[nom][1]
        vont = re.search(r"vont à (\w+)", dits)
        lus = {vont[1]: montants(dits)[0]} if vont else par_personne(dits)
        if sans_zero(lus) != sans_zero(noms) or montants(dits) != attendus:
            yield f"correction, cas {nom} : « {dits} » écrit, {noms} et {attendus} attendus (C8, C19)"

    # b. Le départ et l'appel passent à Nadia. Ce qu'Ida a payé reste à elle.
    appel = (BUDGET + RESERVE) // 4 * A2 // TOTAL
    situation = montants(cas["b"][0])
    if situation != [DEPART, appel, appel - DEPART]:
        yield f"correction, cas b : situation {situation} écrite, autre que la donnée d'essai"
    ida, nadia = situation[2], situation[0] - situation[1]
    yield from compare(
        "b", {"Ida": ida, "Nadia": nadia}, [ida, nadia, PERMANENT + BUDGET // 4]
    )

    # g. Une reprise à zéro : aucun roulement à rendre. La réserve ne vient que des appels.
    x = simule([vente(cas["g"][0])], CHARGES, cloture_de(2027), permanent=0)
    e = x["ecarts"][2027]
    # C19 : la clôture rend tout l'écart. Le roulement revient au permanent, ici zéro.
    yield from compare("g", e, [x["rendu"], e["Nadia"], e["Ida"], 0, RESERVE])

    # h, i, j. La note reprend les parts de la clôture, ou celles qu'une écriture corrective a corrigées.
    note, exercice = montants(cas["h"][0])[0], int(re.search(r"prime de (\d{4})", cas["h"][0])[1])
    clos, veille = cloture_de(exercice), timedelta(days=1)
    ventes = {"h": vente(cas["h"][0])}
    for nom in "ij":
        dit = re.search(r"(avant|après) la clôture de (\d{4})", cas[nom][0])
        confirmation = cloture_de(int(dit[2])) + (veille if dit[1] == "après" else -veille)
        ventes[nom] = vente(cas["i"][0], confirmation)
    for nom, z in ventes.items():
        parts = porteurs([z], note * A2 // TOTAL, exercice)
        corrige = z.confirmation > clos and len(sans_zero(parts)) > 1
        if ("écriture corrective" in cas[nom][1]) != corrige:
            yield f"correction, cas {nom} : écriture corrective {'non ' * corrige}dite (C19)"
        yield from compare(nom, parts, [m for m in parts.values() if m])


def ecart_des_stories(stories):
    """C19 : ce que la clôture rend est ce qui a été appelé, moins les charges validées."""
    m = rf"({MONTANT.pattern}) €"
    lus = re.findall(
        rf"{m} appelés hors réserve et {m} de charges validées(?:(?!\*\*).)*?{m} sont rendus aux lots",
        re.sub(r"\s+", " ", stories),
    )
    if not lus:
        yield "stories : écart de clôture absent"
    for trois in lus:
        appele, valide, rendu = map(centimes, trois)
        if rendu != appele - valide:
            attendu = (appele - valide) / 100
            yield f"stories : {rendu / 100:.2f} rendus, {attendu:.2f} attendus (C19)"


def verifier_montants(prd, modele, stories):
    """Les montants écrits dans les documents se recalculent, ou viennent du PRD."""
    ecarts, vues = list(ecart_des_stories(stories)), 0
    for nom, texte in (("prd", prd), ("modele", modele)):
        try:
            ecarts += ventes_fausses(nom, texte)
        except (ValueError, IndexError, TypeError, KeyError, AttributeError) as e:
            ecarts.append(f"{nom} : vente illisible, {type(e).__name__} {e}")
    try:
        ecarts += cas_de_correction_faux(prd)
    except (ValueError, IndexError, TypeError, KeyError, AttributeError) as e:
        ecarts.append(f"correction : cas illisible, {type(e).__name__} {e}")
    for nom, texte in (("prd", prd), ("modele", modele), ("stories", stories)):
        ecarts += [f"{nom} : calcul faux, {x}" for x in egalites_fausses(texte)]
        for ligne, entetes, lignes in tables(texte):
            try:
                ecarts += [f"{nom}, table ligne {ligne} : {x}" for x in verifier_table(entetes, lignes)]
            except (ValueError, IndexError, TypeError, KeyError) as e:
                ecarts.append(f"{nom}, table ligne {ligne} : illisible, {type(e).__name__} {e}")
            vues += "Égalité" in entetes
        # Le budget et sa réserve se partagent par la même clé : le rapport ne change pas.
        for total, reserve in re.findall(
            rf"({NOMBRE}) €,? dont ({NOMBRE}) €? ?(?:de|pour la) réserve", re.sub(r"\s+", " ", texte)
        ):
            if centimes(total) * RESERVE != centimes(reserve) * (BUDGET + RESERVE):
                ecarts.append(f"{nom} : {total} € dont {reserve} € de réserve, rapport faux")
    if not vues:
        ecarts.append("aucune table de comptes lue : le format a changé")
    # Une story ne crée pas de montant. Un cas limite s'écarte d'un centime de celui du PRD.
    connus = {abs(m) for m in montants(prd) + montants(modele)}
    for m in sorted({abs(m) for m in montants(stories)}):
        if not {m - 1, m, m + 1} & connus:
            ecarts.append(f"stories : montant {m / 100:.2f} absent du PRD et du modèle")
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
    readme = (racine / "docs/conception/stories/README.md").read_text(encoding="utf-8")
    return archi, readme, "\n".join(f.read_text(encoding="utf-8") for f in epics)


def lire_textes(racine):
    """Les documents qui citent un code de refus. Les journaux racontent le passé : ils n'y sont pas."""
    docs = racine / "docs"
    fichiers = [*(docs / "conception").glob("*.md"), *(docs / "adr").glob("*.md")]
    fichiers += (docs / "conception/stories").glob("*.md")
    return {str(f.relative_to(racine)): f.read_text(encoding="utf-8") for f in sorted(fichiers)}


def lire_comptes(racine):
    """Les autres pages qui disent combien de lectures le PO a gardées."""
    pages = ("PROJET.md", "ROADMAP.md", "docs/conception/stories/README.md")
    return [(p, (racine / p).read_text(encoding="utf-8")) for p in pages]


def lire_parcours(racine):
    dossier = racine / "docs/conception"
    parcours = json.loads((dossier / "parcours.json").read_text(encoding="utf-8"))
    return parcours, (dossier / "matrice-des-roles.md").read_text(encoding="utf-8")


def main(racine):
    api, modele, prd, md = lire(racine)
    archi, readme, stories = lire_stories(racine)
    parcours, matrice = lire_parcours(racine)
    textes = lire_textes(racine)
    openapi = verifier_openapi(api)
    rouge = False
    for nom, ecarts in (
        ("openapi", openapi),
        # Un document invalide ne se lit pas plus loin.
        ("contrat", [] if openapi else verifier_contrat(api)),
        ("tracabilite", [] if openapi else verifier_tracabilite(modele, prd, api)),
        ("validation", [] if openapi else verifier_validation(api, modele, prd)),
        ("pièce d'un brouillon", [] if openapi else verifier_piece_du_brouillon(api, modele, prd)),
        ("sensibles", [] if openapi else verifier_gestes_sensibles(api, prd, textes[SECURITE], matrice)),
        ("codes", [] if openapi else verifier_codes(api, textes)),
        ("avertissements", [] if openapi else verifier_avertissements(api, modele)),
        ("stories", [] if openapi else verifier_stories(stories, readme, prd, archi, api)),
        (
            "matrice",
            [] if openapi else verifier_matrice(matrice, api) + verifier_lectures(matrice, archi, lire_comptes(racine)),
        ),
        ("conservation", verifier_conservation(archi)),
        ("verrous", [] if openapi else verifier_verrous(archi, api)),
        ("parcours", [] if openapi else verifier_parcours(parcours, api, matrice, modele, prd)),
        ("exemples", [] if openapi else verifier_exemples(api, modele)),
        ("textes", [] if openapi else verifier_textes_des_annonces(api, textes[SECURITE])),
        ("montants", verifier_montants(prd, modele, stories)),
        ("liens", verifier_liens(racine, md)),
    ):
        print(f"{nom} : {'ROUGE' if ecarts else 'vert'}")
        for e in ecarts:
            print(f"  - {e}")
        rouge = rouge or bool(ecarts)
    return int(rouge)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
