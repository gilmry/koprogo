# Epics et stories de la 0.1.0

- **Statut** : reprises une sixième fois le 2026-12-25. Elles suivent les entrées ci-dessous et le modèle, dans leur texte du
  commit `d1452b67`, vérifié le 2026-12-26. Relues par le [Validateur](../validation.md) sur `9fe26224` : PASS. À accepter par
  le PO, avant tout code.
- **Entrées** : [PRD](../prd.md), [architecture](../architecture.md),
  [matrice des rôles](../matrice-des-roles.md), [contrat d'API](../../../openapi/koprogo.openapi.json),
  [sécurité](../securite.md), [parcours](../parcours.json).

| Epic | Incrément | Stories | S | M | L |
|---|---|---|---|---|---|
| [0. Fondations](0-fondations.md) | avant 1 | 7 | 0 | 2 | 5 |
| [1. Titres et accès](1-titres-et-acces.md) | 1 | 28 | 1 | 18 | 9 |
| [2. Statuts et lots](2-statuts-et-lots.md) | 1 | 11 | 1 | 4 | 6 |
| [3. Dossier](3-dossier.md) | 1 | 8 | 0 | 4 | 4 |
| [4. Assemblée](4-assemblee.md) | 2 | 15 | 1 | 8 | 6 |
| [5. Comptes](5-comptes.md) | 3 | 22 | 1 | 16 | 5 |
| [6. L'ACP dure](6-l-acp-dure.md) | 4 | 29 | 0 | 15 | 14 |
| **Total** | | **120** | 4 | 67 | 49 |

Cinquante-neuf stories se sont ajoutées aux 61 premières. Elles prennent un numéro libre à la fin de leur epic : aucun autre
numéro n'a bougé.

- Première reprise, neuf découpes : 2.9, 4.13, 5.12, 5.13, 5.14, 6.8, 6.9, 6.10 et 6.11.
- Seconde reprise, huit stories : 1.12 (première administratrice), 1.13 (accès sans second facteur), 5.15 (clore des
  travaux), 5.16 (réserve trop basse), 5.17 (première clôture après une reprise), 6.12 (confirmer la vente), 6.13
  (frais extraordinaires) et 6.14 (corriger un acheteur ou des droits).
- Troisième reprise, quatre stories : 1.14 (fermer un accès), 1.15 (ajouter une administratrice), 1.16 (corriger le
  courriel d'une personne sans compte) et 1.17 (rouvrir après une restauration).
- Quatrième reprise, huit stories : 1.18 (relire ce qu'un accès fermé a fait), 1.19 (faire partir une administratrice),
  1.20 (corriger l'adresse d'une personne sans compte), 6.15 (remplacer un constat, ou le dire sans suite), 6.16
  (revérifier un constat), 6.17 (partager les charges au jour de la jouissance), 6.18 (clore quand une vente attend) et
  6.19 (confirmer un acte appris après une clôture).
- Cinquième reprise, vingt-deux stories : 1.21 (effacer une pièce), 1.22 (corriger un nom), 1.23 (faire confirmer un titre
  par une autre), 1.24 (clore un titre), 1.25 (refaire les gestes de la commande), 1.26 (courriel d'un syndic sans
  compte), 1.27 (fiche d'une administratrice), 1.28 (corriger l'inscription d'une ACP), 2.10 (faire valider l'acte de base
  par une autre), 2.11 (erreur de saisie de l'acte de base), 5.18 (note ou facture d'un exercice clos), 5.19 (paiement mal
  attribué), 5.20 (note de crédit), 6.20 et 6.21 (corriger les premiers titulaires, avant puis après la reprise), 6.22
  (quinze jours après un titre de syndic), 6.23 (personnes du constat), 6.24 (titulaires d'un lot neuf), 6.25 (note tardive
  après une vente), 6.26 (comptes d'un lot divisé ou corrigé), 6.27 (procuration à vérifier) et 6.28 (coordonnées de
  l'acheteur).
- Sixième reprise, huit stories : 3.6 (pièce de remboursement privée), 3.7 (faire effacer ses données), 3.8 (l'essentiel
  d'abord, et à qui poster), 4.14 (corriger une présence ou une heure), 4.15 (accord au courriel), 5.21 (encaisser sans
  lot), 5.22 (payer une somme due sans appel) et 6.29 (adresse pour un recommandé).

## Ordre de travail

Les numéros rangent les sujets, pas le travail. Voici un ordre où chaque story vient après toutes celles qu'elle attend.

| Incrément | Ordre |
|---|---|
| Avant 1 | 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7 |
| 1. L'ACP existe | 1.12, 1.1, 1.2, 1.3, 1.15, 1.4, 1.5, 3.1, 1.6, 1.24, 1.23, 1.8, 1.7, 2.1, 2.2, 2.10, 2.4, 3.3, 3.8, 1.28, 1.16, 1.20, 1.26, 1.27, 1.9, 1.13, 1.14, 1.19, 1.10, 3.6, 2.5, 2.3, 2.11, 2.6, 1.18, 3.2, 1.21, 1.22, 1.17, 1.25, 1.11, 2.7, 2.8, 2.9, 3.4, 3.7, 3.5 |
| 2. L'ACP décide | 4.1, 4.2, 4.15, 4.4, 4.5, 4.7, 4.6, 4.14, 4.8, 4.13, 4.9, 4.10, 4.11, 4.3, 4.12 |
| 3. L'ACP compte | 5.1, 5.12, 5.2, 5.3, 5.4, 5.20, 5.5, 5.16, 5.6, 5.7, 5.19, 5.8, 5.10, 5.21, 5.22, 5.13, 5.14, 5.9, 5.15, 5.17, 5.18, 5.11 |
| 4. L'ACP dure | 6.1, 6.2, 6.29, 6.3, 6.8, 6.4, 6.9, 6.5, 6.10, 6.27, 6.15, 6.12, 6.28, 6.22, 6.23, 6.16, 6.11, 6.17, 6.20, 6.21, 6.24, 6.18, 6.19, 6.25, 6.26, 6.13, 6.14, 6.6, 6.7 |

L'annonce (3.3) vient avant les actes qui préviennent, et les comptes de l'ACP (2.6) avant le premier appel (5.6). La
relecture de ce qu'un accès fermé a fait (1.18) vient après les actes qu'elle liste (1.9 et 2.6).
Clore un titre (1.24) vient avant d'en confirmer un autre (1.23). Les gestes de la commande se refont (1.25) après la
dernière story qui en ajoute un. Une correction de titulaires (6.20) suit le constat, sa confirmation et les quinze jours.
La pièce de remboursement (3.6) vient bien avant l'avoir rendu (5.14), et l'accord au courriel (4.15) avant de
convoquer (4.4).

## Ce que dit une story

- **Exigences** : les `FR` du PRD et les `SEC` de l'architecture qu'elle sert.
- **Points d'API** : ceux qu'elle crée. Chacun est créé par une seule story.
- **Après** : les stories à finir avant. Elles sont du même incrément ou d'un précédent, et toujours avant elle dans
  l'ordre de travail. Leur numéro peut être plus grand.
- **Écran** : la page du PRD, § 8, où la story se voit, puis les états, les refus et les attentes à montrer. La maquette
  part de cette ligne.
- **Taille** : une story tient en une session de travail. S, M ou L, jamais plus.
- **`@security`** : la protection visée, puis le **défaut à remettre**. Le défaut remis, ce test doit échouer, sinon il
  ne compte pas ([sécurité, § 5](../securite.md)).
- **Note** : qui a décidé et qui doit relire. « Validé par le PO » vaut pour D1 à D14 et trois droits. Le reste est
  « décidé par délégation du PO ».

## Estimation

Ce n'est qu'une estimation : rien n'a encore été mesuré. Avec le gabarit de Foyer (S = 0,5 jour, M = 0,75 jour,
L = 1 jour), les 120 stories font 101,25 jours, et 121,5 jours avec un cinquième de réserve. On corrigera après l'epic 0,
avec les durées réelles.

| Epic | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|---|
| Jours, sans réserve | 6,5 | 23 | 9,5 | 7 | 12,5 | 17,5 | 25,25 | 101,25 |

## Finie, pour toute story

1. Les tests des quatre classes ont d'abord échoué, puis passent.
2. Le défaut remis fait échouer le test.
3. Les droits suivent la matrice des rôles, avec un refus prouvé pour chaque « non ».
4. `bash harness/ci.sh` est vert, sur un commit nommé.
5. Le contrat, le code et l'écran concordent.
6. La documentation touchée est à jour.
7. Une personne a relu.

## Avant de commencer

| Quand | Il faut |
|---|---|
| Première donnée réelle | le format de preuve fixé chez Kongruenz |
| Ouvrir l'incrément 2 | trois entretiens |
| Fermer l'incrément 2 | l'avis écrit d'un juriste |
| Ouvrir l'incrément 3 | une ACP pilote, et l'avis d'un comptable sur la TVA |

## Ce qui attend une personne

| Qui | Quoi | Stories |
|---|---|---|
| PO | noms à convoquer sans syndic, puis adresse pour un recommandé | 6.2, 6.29 |
| PO | décompte de l'ancien copropriétaire | 6.11 |
| PO | comptes, pour qui peut seulement encoder | 1.9, 5.1 |
| PO | son propre vote | 4.9 |
| PO | noms à prévenir sur papier, et leur lot, pour le conseil | 3.8, 4.9 |
| PO | roulement permanent et frais extraordinaires, en totaux | 5.1, 5.15 |
| PO | appels, paiements et écart d'un lot, pour chacun de ses titulaires | 5.6, 5.7, 5.8, 5.9 |
| PO | jour de l'assemblée qui bloque une confirmation, pour l'administratrice | 6.16 |
| PO | dates et procurations retenues, pour le vendeur et l'acheteur | 6.11 |
| PO | procuration à vérifier, pour le syndic et l'administratrice | 6.27 |
| PO | courriel à confirmer, oui ou non, et commune entre homonymes, pour l'administratrice | 1.3 |
| PO | noms, lots et parts, sans coordonnées, pour qui présidait, quand aucun syndic ne suit | 6.3 |
| PO | pièce de remboursement fermée, et avoir rendu annoncé à la personne, au syndic et au conseil | 3.6, 5.14 |
| PO | total dû par les lots, avoirs déduits, pour chaque copropriétaire | 5.7 |
| PO | dossier de vente complété et remis sans lien | 6.4 |
| PO | annonce à poster née de son geste, pour l'administratrice | 1.16, 1.20 |
| PO | adresse changée, sans la lire, pour le syndic et le conseil | 1.20 |
| PO | pièce et bons titulaires d'une correction, pour l'administratrice | 6.20 |
| PO | ses paiements et son avoir, pour la personne remplacée | 6.21 |
| PO | pièce retirée et jour du retrait, pour les copropriétaires | 1.21 |
| PO | pièce d'un acte de base à valider, pour l'administratrice qui n'y a pas touché | 2.1, 2.10 |
| Juriste | mandat échu, deux tiers exactement, cinquième prouvé par requête, lot suspendu dans le quorum | 6.1, 4.7, 4.3, 4.5 |
| Juriste | son propre vote, nom dans un PV | 4.9, 3.7 |
| Juriste | appel au nom du mandataire ou du premier inscrit ; premier exercice où la réserve est due | 5.6, 5.16 |
| Juriste | dossier de vente, décompte de l'ancien copropriétaire | 6.4, 6.11 |
| Juriste | procuration déclarée ou inscrite, laquelle fait foi ; dates lues par les deux | 6.27, 6.11 |
| Juriste | qui porte les frais extraordinaires, accord contraire | 6.13 |
| Juriste | erreur vue après la confirmation, acte rectificatif | 6.12, 6.14 |
| Juriste | acte appris après une clôture ; vente sans syndic en fonction | 6.19, 6.10 |
| Juriste | charges partagées au jour de la jouissance | 6.17 |
| Juriste | traces gardées cinq ans (question 36) | 1.15 |
| Juriste | quinze jours après un titre de syndic, et vente qui attend (question 38) | 6.22, 6.10 |
| Juriste | premiers titulaires corrigés, votes et actes d'entre-temps (question 39) | 6.20, 6.21 |
| Juriste | erreur de recopie de l'acte de base, sur la même pièce (question 40) | 2.11 |
| Juriste | pièce effacée alors qu'un acte la cite (question 41) | 1.21 |
| Juriste | votes recalculés après une correction (question 16) | 4.14 |
| Juriste | accord au courriel retiré sans écrit (question 42) ; bulletin blanc ou nul (question 43) | 4.15, 4.7 |
| Juriste | mandat voté pour plus de trois ans (question 44) | 1.6 |
| Juriste | liste sans coordonnées, sans syndic suivant (question 45) ; adresse pour un recommandé (question 46) | 6.3, 6.29 |
| Comptable | égalité et dettes de la reprise, première clôture | 2.8, 2.9, 5.17 |
| Comptable | début d'exercice, réserve minimum, TVA | 5.1, 5.16, 5.3 |
| Comptable | ordre des dettes, renvoi, argent sans lot, avoir | 5.5, 5.7, 5.8, 5.13, 5.14, 5.21 |
| Comptable | écart de clôture, écart des travaux | 5.9, 5.15 |
| Comptable | partage de la vente, appel passé, erreur après la confirmation | 6.11, 6.12, 6.13, 6.14, 6.17 |
| Comptable | acte appris après une clôture, charge à sa vraie date | 6.19 |
| Comptable | clôture qui attend une vente ; reprise figée après une clôture ou une vente | 6.18, 2.9, 5.17, 6.16 |
| Comptable | premiers titulaires corrigés, sans toucher au roulement (question 12) | 6.20, 6.21 |
| Comptable | note de crédit, avant et après une clôture (question 13) | 5.20, 5.18, 6.25 |
| Comptable | quotités mal recopiées, depuis l'exercice ouvert (question 14) | 6.26 |
| Comptable | somme due payée sans appel (question 15) | 5.22 |
| Comptable | avoir rendu contrôlé sans ouvrir sa pièce (question 16) | 3.6, 5.9, 5.14 |

Les vingt lectures, et ce que change un non, sont dans la
[matrice des rôles](../matrice-des-roles.md#lectures-à-relire-par-le-po). Les questions complètes sont dans le
[modèle](../../domaine/modele-de-domaine.md), § 13 pour le juriste et § 14 pour le comptable.

## Contrôle

Le gate `conception` refuse une story incomplète, une exigence, un risque ou un point d'API sans story,
un prérequis inconnu, en boucle ou d'un incrément suivant.
Il contrôle aussi l'ordre de travail, les routes créées par une seule story et les montants cités. Il ne voit pas un
résultat attendu absent, ni un montant juste mis au mauvais endroit : cela se relit.
