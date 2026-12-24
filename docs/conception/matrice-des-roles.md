# Matrice des rôles

- **Statut** : proposée le 2026-12-24, à valider par le PO.
- **Source** : [modèle de domaine](../domaine/modele-de-domaine.md) (règles T, M, G, S),
  [PRD](prd.md), et la table courte de l'[architecture](architecture.md#qui-peut-quoi), qu'elle
  détaille. En cas d'écart, le modèle signé prime.
- **Contrôle** : le gate `conception` vérifie que chaque point d'API y figure une fois.

Ce qui n'est pas écrit « oui » est refusé.

## Les rôles

| Rôle | D'où il vient | Il voit |
|---|---|---|
| **Copropriétaire** | il détient un lot | la vie de l'ACP, et sa part |
| **Conseil** | élu par l'assemblée | tout, pour contrôler |
| **Commissaire** aux comptes | désigné chaque année par l'assemblée | tout, pour contrôler |
| **Syndic** | nommé par le ROI, l'assemblée ou le juge | tout, pour gérer |
| **Comptable externe** | mandaté par l'ACP, il survit au changement de syndic | les comptes seulement |
| **Délégué** | choisi par le syndic, il part avec lui | ce qui lui est confié |
| **Administratrice** | tient le registre de KoproGo, sans titre dans l'ACP | ce qu'elle inscrit |
| **Dépannage** | l'administratrice, sur motif, quatre heures au plus | l'ACP, en lecture |

Une personne peut avoir plusieurs titres. Elle agit sous un seul à la fois (T3).

## Lire une case

| Mot | Sens |
|---|---|
| oui | permis |
| non | refusé |
| soi | seulement ce qui la concerne |
| confié | seulement si la délégation le dit |
| décision | seulement si une décision d'assemblée le permet, pour une durée |
| partiel | voir la note sous la table |

## Dans une ACP

### Titres et accès

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lire l'ACP | `GET /acps/{acp}` | oui | oui | oui | oui | oui | oui | oui | oui |
| Lire qui peut agir | `GET /acps/{acp}/titres` | oui | oui | oui | oui | oui | oui | oui | oui |
| Inscrire un titre | `POST /acps/{acp}/titres` | non | non | non | non | non | non | oui | non |
| Clore un titre | `POST /acps/{acp}/titres/{titre}/cloture` | non | non | non | partiel | non | non | oui | non |
| Inscrire le syndic déclaré à la BCE | `PUT /acps/{acp}/declaration-bce` | non | non | non | oui | non | non | oui | non |
| Déléguer | `POST /acps/{acp}/delegations` | non | non | non | oui | non | non | non | non |
| Lire les dépannages | `GET /acps/{acp}/depannages` | oui | oui | oui | oui | oui | oui | oui | oui |

Clore un titre : le syndic ne retire que ses propres délégations.

### Statuts et lots

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lire l'acte de base | `GET /acps/{acp}/actes-de-base` | oui | oui | oui | oui | oui | confié | oui | oui |
| Préparer un acte de base | `POST /acps/{acp}/actes-de-base` | non | non | non | non | non | non | oui | non |
| Corriger un brouillon | `PUT /acps/{acp}/actes-de-base/{acte}` | non | non | non | non | non | non | oui | non |
| Figer l'acte de base | `POST /acps/{acp}/actes-de-base/{acte}/validation` | non | non | non | non | non | non | oui | non |
| Lire les lots | `GET /acps/{acp}/lots` | partiel | oui | oui | oui | oui | confié | oui | oui |
| Inscrire les titulaires d'un lot | `POST /acps/{acp}/lots/{lot}/detentions` | non | non | non | non | non | non | oui | non |
| Inscrire le mandataire d'un lot | `POST /acps/{acp}/lots/{lot}/mandataire` | non | non | non | non | non | non | oui | non |
| Lire les règles propres | `GET /acps/{acp}/regles` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire les règles propres | `POST /acps/{acp}/regles` | non | non | non | oui | non | non | non | non |
| Demander la liste des participants | `POST /acps/{acp}/participants/demandes` | oui | non | non | oui | non | non | non | non |
| Inscrire la situation de départ | `POST /acps/{acp}/reprise` | non | non | non | oui | non | non | non | non |

Lire les lots : un copropriétaire voit les lots et leurs quotités. Pour les noms des autres, il demande
la liste des participants, et sa demande est inscrite (FR-015).

### Assemblée

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les assemblées | `GET /acps/{acp}/assemblees` | oui | oui | oui | oui | non | confié | non | oui |
| Lire une assemblée | `GET /acps/{acp}/assemblees/{assemblee}` | oui | oui | oui | oui | non | confié | non | oui |
| Préparer une assemblée | `POST /acps/{acp}/assemblees` | partiel | partiel | non | oui | non | non | non | non |
| Ajouter un point | `POST /acps/{acp}/assemblees/{assemblee}/points` | non | non | non | oui | non | non | non | non |
| Proposer un point | `POST /acps/{acp}/propositions` | oui | non | non | non | non | non | non | non |
| Exiger une assemblée | `POST /acps/{acp}/requetes` | oui | non | non | non | non | non | non | non |
| Accepter le courriel | `PUT /acps/{acp}/accord-courriel` | soi | non | non | non | non | non | non | non |
| Convoquer | `POST /acps/{acp}/assemblees/{assemblee}/convocation` | partiel | partiel | non | oui | non | non | non | non |
| Ouvrir la séance | `POST /acps/{acp}/assemblees/{assemblee}/ouverture` | partiel | partiel | non | oui | non | non | non | non |
| Noter un départ | `POST /acps/{acp}/assemblees/{assemblee}/departs` | partiel | partiel | non | oui | non | non | non | non |
| Noter les votes | `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote` | partiel | partiel | non | oui | non | non | non | non |
| Rédiger le PV | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal` | partiel | partiel | non | oui | non | non | non | non |
| Déposer le PV signé | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature` | partiel | partiel | non | oui | non | non | non | non |
| Lire le registre des décisions | `GET /acps/{acp}/decisions` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire un jugement | `POST /acps/{acp}/jugements` | non | non | non | oui | non | non | non | non |
| Lire les litiges | `GET /acps/{acp}/litiges` | partiel | oui | oui | oui | non | non | non | oui |
| Inscrire un litige | `POST /acps/{acp}/litiges` | non | non | non | oui | non | non | non | non |

- **Partiel, pour préparer, convoquer et tenir la séance** : sans syndic, le conseil, à défaut le
  président de la dernière assemblée, à défaut un cinquième des quotités. La personne qui a convoqué
  tient cette séance, et elle seule (M7, M21). Avec un syndic, un signataire d'une requête restée
  trente jours sans suite peut convoquer (G3).
- **Partiel, pour les litiges** : tous savent qu'un litige existe. La correspondance avec l'avocat
  reste cachée à la partie adverse.
- Voter n'est pas une action de l'écran en 0.1.0. Le vote se donne en séance, et la personne qui la
  tient le note.

### Comptes

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Proposer un budget | `POST /acps/{acp}/budgets` | non | non | non | oui | non | non | non | non |
| Lire les contrats | `GET /acps/{acp}/contrats` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire un contrat | `POST /acps/{acp}/contrats` | non | non | non | oui | non | non | non | non |
| Évaluer un contrat | `POST /acps/{acp}/contrats/{contrat}/evaluations` | non | non | non | oui | non | non | non | non |
| Lire les charges | `GET /acps/{acp}/charges` | partiel | oui | oui | oui | oui | confié | non | oui |
| Encoder une charge | `POST /acps/{acp}/charges` | non | non | non | oui | oui | confié | non | non |
| Valider une charge | `POST /acps/{acp}/charges/{charge}/validation` | non | non | non | oui | décision | décision | non | non |
| Annuler une charge validée | `POST /acps/{acp}/charges/{charge}/annulation` | non | non | non | oui | décision | décision | non | non |
| Constater un paiement | `POST /acps/{acp}/charges/{charge}/paiement` | non | non | non | oui | décision | décision | non | non |
| Lire les appels | `GET /acps/{acp}/appels` | soi | oui | oui | oui | oui | confié | non | oui |
| Appeler les fonds | `POST /acps/{acp}/appels` | non | non | non | oui | décision | décision | non | non |
| Encoder un paiement reçu | `POST /acps/{acp}/encaissements` | non | non | non | oui | oui | confié | non | non |
| Corriger un paiement reçu | `POST /acps/{acp}/encaissements/{encaissement}/annulation` | non | non | non | oui | oui | confié | non | non |
| Comprendre sa part | `GET /acps/{acp}/ma-part` | soi | non | non | non | non | non | non | non |
| Lire budgets et comptes | `GET /acps/{acp}/exercices/{exercice}` | partiel | oui | oui | oui | oui | confié | non | oui |
| Déposer un rapport de contrôle | `POST /acps/{acp}/exercices/{exercice}/rapports` | non | oui | oui | non | non | non | non | non |
| Clore un exercice approuvé | `POST /acps/{acp}/exercices/{exercice}/cloture` | non | non | non | oui | non | non | non | non |

Partiel : un copropriétaire lit les charges et les totaux, jamais ce que doit un autre.

### Dossier

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les pièces | `GET /acps/{acp}/pieces` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Lire une pièce | `GET /acps/{acp}/pieces/{piece}` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Déposer une pièce | `POST /acps/{acp}/pieces` | non | partiel | partiel | oui | partiel | confié | partiel | non |
| Vérifier la preuve | `GET /acps/{acp}/preuve` | oui | oui | oui | oui | oui | confié | non | oui |
| Lire les annonces | `GET /acps/{acp}/annonces` | oui | oui | oui | oui | oui | confié | non | oui |
| Lire une passation | `GET /acps/{acp}/passations/{passation}` | partiel | oui | oui | oui | non | non | non | oui |
| Remettre le dossier | `POST /acps/{acp}/passations/{passation}/remise` | non | non | non | partiel | non | non | non | non |
| Ouvrir une vente | `POST /acps/{acp}/ventes` | non | non | non | oui | non | non | non | non |
| Lire une vente | `GET /acps/{acp}/ventes/{vente}` | soi | oui | oui | oui | non | non | non | oui |
| Créer le lien du notaire | `POST /acps/{acp}/ventes/{vente}/lien` | non | non | non | oui | non | non | non | non |
| Retirer le lien du notaire | `DELETE /acps/{acp}/ventes/{vente}/lien` | non | non | non | oui | non | non | non | non |
| Constater le transfert | `POST /acps/{acp}/ventes/{vente}/transfert` | non | non | non | oui | non | non | non | non |

- **Pièces en lecture** : le copropriétaire lit les pièces communes ; le comptable externe, celles des
  comptes (T9) ; l'administratrice, celles qu'elle a déposées.
- **Pièces en dépôt** : le conseil et le commissaire joignent leur rapport ; le comptable externe, une
  facture ; l'administratrice, ce qui fonde un titre, un acte de base ou une détention.
- **Passation** : le syndic sortant remet. Sans successeur, le président de la dernière assemblée
  reçoit et lit (M6).

## Hors d'une ACP

| Action | Point d'API | Qui |
|---|---|---|
| Activer son compte | `POST /activation` | toute personne qui a un lien |
| Se connecter | `POST /session` | toute personne inscrite |
| Se déconnecter | `DELETE /session` | soi |
| Activer le second facteur | `POST /moi/second-facteur` | soi |
| Lire ses ACP et ses titres | `GET /moi` | soi |
| Lire ses échéances | `GET /moi/echeances` | soi, comme syndic |
| Lire ses données | `GET /moi/donnees` | soi |
| Corriger ses coordonnées | `PUT /moi/coordonnees` | soi |
| Demander l'effacement | `POST /moi/effacement` | soi, sans titre en cours |
| Lister les ACP | `GET /acps` | soi, ses ACP ; l'administratrice, celles du registre |
| Inscrire une ACP | `POST /acps` | l'administratrice |
| Chercher une personne | `GET /personnes` | l'administratrice |
| Inscrire une personne | `POST /personnes` | l'administratrice |
| Ouvrir un dépannage | `POST /depannages` | l'administratrice |
| Fermer un dépannage | `POST /depannages/{depannage}/fin` | l'administratrice |
| Lire un dossier de vente par lien | `GET /liens/{jeton}` | le porteur du lien |

## Quand la situation change

| Situation | Ce qui reste permis |
|---|---|
| **Mandat à venir** | rien |
| **Syndic échu**, sans successeur | convoquer et tenir l'assemblée, payer l'urgent avec un motif, transmettre (M2, M3) |
| **Syndic sortant** | transmettre le dossier, sans rien lire de postérieur à son départ |
| **ACP sans syndic** | lire, et nommer un syndic. Aucun paiement (M7) |
| **Syndic provisoire**, **administrateur provisoire** | les seules missions de la décision ou du jugement (M4, M15) |
| **Mandat du syndic terminé** | ses délégués perdent leur accès le même jour. Le comptable externe garde le sien (T4) |

## Ce que la matrice a fait voir

1. **L'administratrice n'a pas de titre, et le contrat en exige un.** L'en-tête `Titre-Id` est
   obligatoire partout dans une ACP. Elle ne pourrait donc ni inscrire un titre, ni figer un acte de
   base, ni lire pendant un dépannage.
   **Proposé** : en-tête facultatif sur les seules routes où une des deux dernières colonnes n'est pas
   « non ». Sans en-tête, seule l'administratrice passe, au registre ou en dépannage.
2. **La première ACP ne peut pas naître.** `POST /acps` demande une pièce déjà déposée, et une pièce ne
   se dépose que dans une ACP existante.
   **Proposé** : joindre le fichier à l'inscription. Le nombre de points d'API ne change pas.
3. **Quatre cases n'étaient écrites nulle part.** Elles sont proposées ainsi :
   - déclaration à la BCE : le syndic ou l'administratrice ;
   - mandataire d'un lot partagé : l'administratrice, sur l'écrit des titulaires ;
   - contrats : lisibles par tous les copropriétaires, car la loi ouvre les documents non privés
     (3.89 § 5, 9°) ;
   - assemblées : fermées au comptable externe, qui lit seulement les décisions.
