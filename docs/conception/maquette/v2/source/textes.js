// Les mots de l'écran. Un fichier à part, prêt pour le néerlandais.
const MOTS = {
  titre: { coproprietaire: "Copropriétaire", membre_conseil: "Conseil de copropriété", commissaire_aux_comptes: "Commissaire aux comptes",
    syndic: "Syndic", syndic_provisoire: "Syndic provisoire", administrateur_provisoire: "Administrateur provisoire",
    comptable_externe: "Comptable externe", delegue: "Délégation du syndic", admin: "Administratrice", depannage: "Dépannage, lecture seule" },
  etatTitre: { a_confirmer: "À confirmer", a_venir: "À venir", en_cours: "En cours", echu: "Échu", clos: "Terminé" },
  mandat: { en_cours: "Mandat en cours", echu: "Mandat échu", absent: "Pas de syndic" },
  remuneration: { gratuit: "Gratuit", forfait: "Au forfait" },
  pouvoir: { encoder: "encoder les factures", valider_charge: "valider les charges", payer: "payer", appeler: "appeler les fonds",
    lire_comptes: "lire les comptes", lire_assemblees: "lire les assemblées", lire_dossier: "lire le dossier" },
  preuve: { assurance: "Assurance responsabilité", bce: "Inscription à la Banque-Carrefour des Entreprises", agreation: "Agréation professionnelle" },
  source: { decision: "Une décision de l'assemblée", jugement: "Un jugement", reglement_ordre_interieur: "Le règlement d'ordre intérieur", delegation: "Une délégation du syndic" },
  motif: { revocation: "Révocation", demission: "Démission", deces: "Décès", fin_de_fonction: "Fin de fonction", erreur_de_saisie: "Erreur de saisie" },
  personne: { humain: "Une personne", societe: "Une société" },
  annonce: { titre_a_confirmer: "Un titre attend", titre_inscrit: "Titre inscrit", titre_clos: "Titre terminé", mandat_echu: "Mandat échu", depannage: "Dépannage",
    preuve_manquante: "Preuve manquante", second_facteur_retire: "Second facteur retiré", acces_ferme: "Accès fermé", courriel_modifie: "Courriel remplacé",
    inscription_corrigee: "Inscription corrigée" },
  courriel: { envoye: "envoyée par courriel", en_attente: "courriel en attente", echec: "courriel non remis", papier: "sur papier" },
  page: { accueil: "Accueil", titres: "Qui peut agir", lots: "Lots", assemblee: "Assemblées", registre: "Décisions", comptes: "Comptes", "ma-part": "Ma part",
    dossier: "Dossier", administration: "Administration", moi: "Mon compte" },
  champ: { courriel: "Courriel", mot_de_passe: "Mot de passe", code: "Code", nom: "Nom", adresse: "Adresse postale", motif: "Motif", duree_minutes: "Durée",
    "assurance.jusqu_au": "Assurance valable jusqu'au", jeton: "Lien reçu" },
};
// Ce que chaque rôle peut attendre de son accueil. Le reste vient des droits rendus par le serveur.
const ROLES = {
  copro: "Vous lisez tout ce qui concerne l'immeuble, et votre part.",
  conseil: "Vous suivez le travail du syndic, pièces à l'appui.",
  commissaire: "Vous contrôlez les comptes. Vous lisez, vous ne modifiez rien.",
  syndic: "Vous tenez l'immeuble : assemblée, comptes, dossier.",
  comptable: "Vous encodez ce qui vous est confié. Le syndic valide.",
  delegue: "Vous faites ce que le syndic vous a confié, rien de plus.",
  admin: "Vous tenez le registre des titres. Les comptes et les votes ne vous sont pas ouverts.",
  depannage: "Vous lisez pour dépanner. Vous ne pouvez rien écrire, et chaque lecture est inscrite.",
};
