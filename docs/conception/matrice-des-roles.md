# Matrice des rôles

- **Statut** : validée par @gilmry le 2026-12-24. Mise à jour le même jour après les décisions D1 à D14, les
  trois droits validés par le PO et les choix faits par délégation. Chaque changement est tracé
  [en fin de page](#mise-à-jour-du-2026-12-24).
- **Source** : [modèle de domaine](../domaine/modele-de-domaine.md) (règles T, M, G, S),
  [PRD](prd.md), et la table courte de l'[architecture](architecture.md#qui-peut-quoi), qu'elle
  détaille. En cas d'écart, le modèle signé prime.
- **Contrôle** : le gate `conception` vérifie que chaque point d'API y figure une fois, et que le contrat
  n'accepte l'absence de titre que là où l'administratrice a un droit. Il déroule aussi les
  [parcours](parcours.json) : un appel refusé ici le fait échouer.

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
| Lire qui peut agir | `GET /acps/{acp}/titres` | partiel | oui | oui | oui | partiel | partiel | oui | oui |
| Inscrire un titre | `POST /acps/{acp}/titres` | non | non | non | non | non | non | oui | non |
| Clore un titre | `POST /acps/{acp}/titres/{titre}/cloture` | non | non | non | partiel | non | non | oui | non |
| Inscrire les preuves du syndic | `PUT /acps/{acp}/preuves-du-syndic` | non | non | non | oui | non | non | oui | non |
| Préparer une délégation | `POST /acps/{acp}/delegations` | non | non | non | partiel | non | non | non | non |
| Lire les dépannages | `GET /acps/{acp}/depannages` | oui | oui | oui | oui | oui | oui | oui | oui |

- **Lire qui peut agir** : tous voient qui agit pour l'ACP. Un copropriétaire, le comptable externe et un
  délégué ne voient pas les titres des autres copropriétaires : ces noms se demandent par la liste des
  participants (B9). L'administratrice seule lit les coordonnées des personnes à inscrire, jusqu'à la
  confirmation du titre.
- **Inscrire un titre** : l'administratrice inscrit, ou confirme un titre préparé par un PV ou par une
  délégation (T10).
- **Clore un titre** : le syndic ne retire que ses propres délégations.
- **Inscrire les preuves du syndic** : déclaration à la BCE, assurance, agréation (M12, M19, M20).
- **Préparer une délégation** : le syndic prépare. Rien ne s'ouvre avant la confirmation de
  l'administratrice (T10). La réponse est la même, que la personne soit déjà inscrite ou non.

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
la liste des participants, et sa demande est inscrite (FR-015). L'administratrice y lit la vente à
confirmer. Avec cette vente, elle confirme l'acte et le nouveau titulaire (C8).

Inscrire la situation de départ : le syndic, même échu (M2).

### Assemblée

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les assemblées | `GET /acps/{acp}/assemblees` | oui | oui | oui | oui | non | confié | non | oui |
| Lire une assemblée | `GET /acps/{acp}/assemblees/{assemblee}` | oui | oui | oui | oui | non | confié | non | oui |
| Préparer une assemblée | `POST /acps/{acp}/assemblees` | partiel | partiel | non | oui | non | non | non | non |
| Ajouter un point | `POST /acps/{acp}/assemblees/{assemblee}/points` | partiel | partiel | non | oui | non | non | non | non |
| Proposer un point | `POST /acps/{acp}/propositions` | oui | oui | non | non | non | non | non | non |
| Exiger une assemblée | `POST /acps/{acp}/requetes` | oui | non | non | non | non | non | non | non |
| Accepter le courriel | `PUT /acps/{acp}/accord-courriel` | soi | non | non | non | non | non | non | non |
| Convoquer | `POST /acps/{acp}/assemblees/{assemblee}/convocation` | partiel | partiel | non | oui | non | non | non | non |
| Ouvrir la séance | `POST /acps/{acp}/assemblees/{assemblee}/ouverture` | partiel | partiel | non | oui | non | non | non | non |
| Noter une arrivée, un départ, une correction | `POST /acps/{acp}/assemblees/{assemblee}/presences` | partiel | partiel | non | oui | non | non | non | non |
| Noter les votes | `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote` | partiel | partiel | non | oui | non | non | non | non |
| Rédiger le PV | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal` | partiel | partiel | non | oui | non | non | non | non |
| Déposer le PV signé | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature` | partiel | partiel | non | oui | non | non | non | non |
| Lire le registre des décisions | `GET /acps/{acp}/decisions` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire un jugement | `POST /acps/{acp}/jugements` | non | non | non | oui | non | non | oui | non |
| Lire les litiges | `GET /acps/{acp}/litiges` | partiel | oui | oui | oui | non | non | non | oui |
| Inscrire un litige | `POST /acps/{acp}/litiges` | non | non | non | oui | non | non | non | non |

- **Partiel, pour préparer, convoquer et tenir la séance** : sans syndic, le conseil, à défaut le
  président de la dernière assemblée, à défaut un cinquième des quotités. La personne qui a convoqué
  tient cette séance, et elle seule (M7, M21). Avec un syndic, un signataire d'une requête restée
  trente jours sans suite peut convoquer (G3).
- **Partiel, pour ajouter un point** : la même personne, et elle seule. Sans syndic, un seul point : nommer
  un syndic (M7). Après une requête sans suite, les points de la requête, et eux seuls (G3).
- **Proposer un point** : un copropriétaire, ou un membre du conseil au nom du conseil. Seul un
  copropriétaire signe et dépose une requête (G23).
- **Relire les votes** : la personne qui tient la séance relit les votes qu'elle a notés, jusqu'au PV
  transmis. Ensuite, chacun lit ce que dit le PV : qui a voté contre ou s'est abstenu. Personne ne lit plus
  qui a voté pour (G12, G17).
- **Inscrire un jugement** : le syndic, ou l'administratrice. Elle désigne la décision par sa date et son
  rang, ou le litige par son numéro de rôle, sans lire ni l'un ni l'autre (A7).
- **Partiel, pour les litiges** : tous savent qu'un litige existe. La correspondance avec l'avocat
  reste cachée à la partie adverse, même membre du conseil, et sous tout autre titre (C15).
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
| Annuler une charge | `POST /acps/{acp}/charges/{charge}/annulation` | non | non | non | oui | partiel | partiel | non | non |
| Constater un paiement | `POST /acps/{acp}/charges/{charge}/paiement` | non | non | non | oui | décision | décision | non | non |
| Lire les appels | `GET /acps/{acp}/appels` | soi | oui | oui | oui | oui | confié | non | oui |
| Appeler les fonds | `POST /acps/{acp}/appels` | non | non | non | oui | décision | décision | non | non |
| Encoder un paiement reçu | `POST /acps/{acp}/encaissements` | non | non | non | oui | oui | confié | non | non |
| Corriger un paiement reçu | `POST /acps/{acp}/encaissements/{encaissement}/annulation` | non | non | non | oui | oui | confié | non | non |
| Comprendre sa part | `GET /acps/{acp}/ma-part` | soi | non | non | non | non | non | non | non |
| Lire budgets et comptes | `GET /acps/{acp}/exercices/{exercice}` | partiel | oui | oui | oui | oui | confié | non | oui |
| Déposer un rapport de contrôle | `POST /acps/{acp}/exercices/{exercice}/rapports` | non | oui | oui | non | non | non | non | non |
| Clore un exercice approuvé | `POST /acps/{acp}/exercices/{exercice}/cloture` | non | non | non | oui | non | non | non | non |

- **Partiel, en lecture** : un copropriétaire lit les charges et les totaux, jamais ce que doit un autre.
- **Annuler une charge** : le comptable externe et le délégué annulent le brouillon qu'ils ont eux-mêmes encodé
  (A2). Une charge validée demande en plus une décision de l'assemblée, comme pour valider (T4 bis).
- **Encoder un paiement reçu** : un virement entre les deux comptes de l'ACP demande le pouvoir de payer.
- **Budget et contrat** : une décision prise avant l'inscription de l'ACP est admise avec son PV, et annoncée
  à tous. Elle ne donne aucun pouvoir (A8).

### Dossier

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les pièces | `GET /acps/{acp}/pieces` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Lire une pièce | `GET /acps/{acp}/pieces/{piece}` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Déposer une pièce | `POST /acps/{acp}/pieces` | partiel | partiel | partiel | oui | partiel | confié | partiel | non |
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
  comptes (T9). L'administratrice lit celles qu'elle a déposées, et la seule pièce à confirmer : le PV signé
  qui nomme la personne, ou l'acte de vente. Une fois la confirmation donnée, elle ne la lit plus. Elle ne lit
  jamais le document d'une délégation (S1).
- **Pièces en dépôt** : un copropriétaire dépose son accord au courriel (G2) et sa requête signée (G3) ; le
  conseil et le commissaire, leur rapport ; le comptable externe, une facture ; l'administratrice, ce qui
  fonde un titre, un acte de base ou une détention, un jugement (A7), les preuves du syndic (M20). La personne
  qui tient une séance dépose les procurations et le PV de cette séance (G19).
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
| **Syndic échu**, sans successeur | convoquer et tenir l'assemblée, faire la reprise des comptes (M2), encoder, valider et payer l'urgent avec un motif visible de tous (M3), transmettre |
| **Syndic sortant** | transmettre le dossier, sans rien lire de postérieur à son départ. S'il a un lot, il garde tous ses droits de copropriétaire (T3) |
| **ACP sans syndic** | lire, et nommer un syndic : c'est le seul point à l'ordre du jour. Aucun paiement (M7) |
| **Syndic provisoire**, **administrateur provisoire** | les seules missions de la décision ou du jugement (M4, M15) |
| **Mandat du syndic terminé** | ses délégués perdent leur accès le même jour. Le comptable externe garde le sien (T4) |

## Ce que la matrice a fait corriger

Décidé par @gilmry le 2026-12-24.

1. **L'administratrice n'a pas de titre, et le contrat en exigeait un.** L'en-tête `Titre-Id` est
   facultatif là où une des deux dernières colonnes n'est pas « non ». Sans lui, elle seule passe (S6).
2. **La première ACP ne pouvait pas naître** : il fallait une pièce, qui demande une ACP. Le fichier
   est maintenant joint à l'inscription.
3. **Quatre droits n'étaient écrits nulle part.** Ils sont dans le modèle : déclaration à la BCE (M20),
   mandataire d'un lot (B3), lecture des contrats (C18), assemblées fermées au comptable externe (T9).

## Mise à jour du 2026-12-24

| Changement | Origine |
|---|---|
| Un copropriétaire dépose son accord au courriel ; qui tient la séance dépose procurations et PV | PO, D2 |
| Qui convoque sans syndic, ou après une requête sans suite, écrit l'ordre du jour | PO, D3 |
| L'administratrice confirme le nouveau titulaire après une vente | PO, D4 |
| Le syndic échu fait la reprise, et encode, valide et paie l'urgent nouveau | PO, D5 et D10 |
| L'administratrice lit le PV signé qui nomme | PO, D7 |
| La partie adverse ne lit rien de l'avocat, même membre du conseil | PO, D9 |
| Une arrivée et une correction se notent comme un départ : route renommée | PO, D11 |
| L'administratrice inscrit un jugement | PO, D13 |
| L'administratrice confirme une délégation préparée par le syndic | PO, droit validé |
| Un copropriétaire signataire dépose la requête signée | PO, droit validé |
| L'administratrice lit l'acte de vente à confirmer | PO, droit validé |
| Le conseil propose un point en son nom | délégation du PO, G23 |
| Qui a encodé un brouillon peut l'annuler | délégation du PO, A2 |
| L'administratrice ne lit plus la pièce après sa confirmation | délégation du PO, S1 |
| Une décision antérieure fonde un budget ou un contrat, et ne donne aucun pouvoir | délégation du PO, A8 |
| Qui tient la séance relit les votes jusqu'au PV transmis | délégation du PO, G12 |
| La partie adverse est écartée sous tout autre titre | délégation du PO, C15 |
| Les titres des autres copropriétaires ne se lisent pas dans la liste des titres | conséquence de B9 |
| Un virement entre les deux comptes de l'ACP demande le pouvoir de payer | conséquence de T4 bis |
| Déclaration à la BCE, assurance et agréation sur une seule route, renommée | conséquence de M12, M19, M20 |
