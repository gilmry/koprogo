# Epics et stories de la 0.1.0

- **Statut** : reprises le 2026-12-25, après la validation écrite au commit `b4561dfa`, CONCERNS, une réfutation (R6).
  À relire par le Validateur, puis à accepter par le PO, avant tout code.
- **Entrées** : [PRD](../prd.md), [architecture](../architecture.md),
  [matrice des rôles](../matrice-des-roles.md), [contrat d'API](../../../openapi/koprogo.openapi.json),
  [sécurité](../securite.md), [parcours](../parcours.json).

| Epic | Incrément | Stories | S | M | L |
|---|---|---|---|---|---|
| [0. Fondations](0-fondations.md) | avant 1 | 7 | 0 | 2 | 5 |
| [1. Titres et accès](1-titres-et-acces.md) | 1 | 20 | 1 | 14 | 5 |
| [2. Statuts et lots](2-statuts-et-lots.md) | 1 | 9 | 3 | 4 | 2 |
| [3. Dossier](3-dossier.md) | 1 | 5 | 0 | 1 | 4 |
| [4. Assemblée](4-assemblee.md) | 2 | 13 | 1 | 7 | 5 |
| [5. Comptes](5-comptes.md) | 3 | 17 | 2 | 11 | 4 |
| [6. L'ACP dure](6-l-acp-dure.md) | 4 | 19 | 0 | 12 | 7 |
| **Total** | | **90** | 7 | 51 | 32 |

Vingt-neuf stories se sont ajoutées aux 61 premières. Elles prennent un numéro libre à la fin de leur epic : aucun autre
numéro n'a bougé.

- Première reprise, neuf découpes : 2.9, 4.13, 5.12, 5.13, 5.14, 6.8, 6.9, 6.10 et 6.11.
- Seconde reprise, huit stories : 1.12 (première administratrice), 1.13 (accès sans second facteur), 5.15 (clore des
  travaux), 5.16 (réserve trop basse), 5.17 (première clôture après une reprise), 6.12 (confirmer la vente), 6.13
  (frais extraordinaires) et 6.14 (corriger un acheteur ou des droits).
- Troisième reprise, quatre stories : 1.14 (fermer un accès), 1.15 (ajouter une administratrice), 1.16 (corriger la
  courriel d'une personne sans compte) et 1.17 (rouvrir après une restauration).
- Quatrième reprise, huit stories : 1.18 (relire ce qu'un accès fermé a fait), 1.19 (faire partir une administratrice),
  1.20 (corriger l'adresse d'une personne sans compte), 6.15 (remplacer un constat, ou le dire sans suite), 6.16
  (revérifier un constat), 6.17 (partager les charges au jour de la jouissance), 6.18 (clore quand une vente attend) et
  6.19 (confirmer un acte appris après une clôture).

## Ordre de travail

Les numéros rangent les sujets, pas le travail. Voici un ordre où chaque story vient après toutes celles qu'elle attend.

| Incrément | Ordre |
|---|---|
| Avant 1 | 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7 |
| 1. L'ACP existe | 1.12, 1.1, 1.2, 1.3, 1.15, 1.4, 1.5, 3.1, 1.6, 1.8, 1.7, 2.1, 2.2, 2.4, 3.3, 1.16, 1.20, 1.9, 1.13, 1.14, 1.19, 1.10, 2.3, 2.5, 2.6, 1.18, 1.17, 1.11, 2.7, 2.8, 2.9, 3.2, 3.4, 3.5 |
| 2. L'ACP décide | 4.1, 4.2, 4.4, 4.5, 4.7, 4.6, 4.8, 4.13, 4.9, 4.10, 4.11, 4.3, 4.12 |
| 3. L'ACP compte | 5.1, 5.12, 5.2, 5.3, 5.4, 5.5, 5.16, 5.6, 5.7, 5.8, 5.10, 5.13, 5.14, 5.9, 5.15, 5.17, 5.11 |
| 4. L'ACP dure | 6.1, 6.2, 6.3, 6.8, 6.4, 6.9, 6.5, 6.10, 6.15, 6.12, 6.16, 6.11, 6.17, 6.18, 6.19, 6.13, 6.14, 6.6, 6.7 |

L'annonce (3.3) vient avant les actes qui préviennent, et les comptes de l'ACP (2.6) avant le premier appel (5.6). La
relecture de ce qu'un accès fermé a fait (1.18) vient après les actes qu'elle liste (1.9 et 2.6).

## Ce que dit une story

- **Exigences** : les `FR` du PRD et les `SEC` de l'architecture qu'elle sert.
- **Points d'API** : ceux qu'elle crée. Chacun est créé par une seule story.
- **Après** : les stories à finir avant. Elles sont du même incrément ou d'un précédent, et toujours avant elle dans
  l'ordre de travail. Leur numéro peut être plus grand.
- **Taille** : une story tient en une session de travail. S, M ou L, jamais plus.
- **`@security`** : la protection visée, puis le **défaut à remettre**. Le défaut remis, ce test doit échouer, sinon il
  ne compte pas ([sécurité, § 5](../securite.md)).
- **Note** : qui a décidé et qui doit relire. « Validé par le PO » vaut pour D1 à D14 et trois droits. Le reste est
  « décidé par délégation du PO ».

## Estimation

Ce n'est qu'une estimation : rien n'a encore été mesuré. Avec le gabarit de Foyer (S = 0,5 jour, M = 0,75 jour,
L = 1 jour), les 90 stories font 73,75 jours, et 88,5 jours avec un cinquième de réserve. On corrigera après l'epic 0,
avec les durées réelles.

| Epic | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|---|
| Jours, sans réserve | 6,5 | 16 | 6,5 | 4,75 | 10,75 | 13,25 | 16 | 73,75 |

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
| PO | noms à convoquer sans syndic | 6.2 |
| PO | décompte de l'ancien copropriétaire | 6.11 |
| PO | comptes, pour qui peut seulement encoder | 1.9, 5.1 |
| PO | son propre vote | 4.9 |
| PO | noms à prévenir sur papier, pour le conseil | 3.3, 4.9 |
| PO | roulement permanent et frais extraordinaires, en totaux | 5.1, 5.15 |
| PO | appels, paiements et écart d'un lot, pour chacun de ses titulaires | 5.6, 5.7, 5.8, 5.9 |
| PO | jour de l'assemblée qui bloque une confirmation, pour l'administratrice | 6.16 |
| PO | dates et procurations retenues, pour le vendeur et l'acheteur | 6.11 |
| PO | procuration à vérifier, pour le syndic et l'administratrice | 6.10 |
| PO | courriel à confirmer, oui ou non, pour l'administratrice | 1.3 |
| PO | annonce à poster née de son geste, pour l'administratrice | 1.16, 1.20 |
| PO | adresse changée, sans la lire, pour le syndic et le conseil | 1.20 |
| Juriste | mandat échu, deux tiers exactement, cinquième prouvé par requête, lot suspendu dans le quorum | 6.1, 4.7, 4.3, 4.5 |
| Juriste | son propre vote, nom dans un PV | 4.9, 3.4 |
| Juriste | appel au nom du mandataire ou du premier inscrit ; premier exercice où la réserve est due | 5.6, 5.16 |
| Juriste | dossier de vente, décompte de l'ancien copropriétaire | 6.4, 6.11 |
| Juriste | procuration déclarée ou inscrite, laquelle fait foi ; dates lues par les deux | 6.10, 6.11 |
| Juriste | qui porte les frais extraordinaires, accord contraire | 6.13 |
| Juriste | erreur vue après la confirmation, acte rectificatif | 6.12, 6.14 |
| Juriste | acte appris après une clôture ; vente sans syndic en fonction | 6.19, 6.10 |
| Juriste | charges partagées au jour de la jouissance | 6.17 |
| Juriste | traces gardées cinq ans (question 36) | 1.15 |
| Comptable | égalité et dettes de la reprise, première clôture | 2.8, 2.9, 5.17 |
| Comptable | début d'exercice, réserve minimum, TVA | 5.1, 5.16, 5.3 |
| Comptable | ordre des dettes, renvoi, argent sans lot, avoir | 5.5, 5.7, 5.8, 5.13, 5.14 |
| Comptable | écart de clôture, écart des travaux | 5.9, 5.15 |
| Comptable | partage de la vente, appel passé, erreur après la confirmation | 6.11, 6.12, 6.13, 6.14, 6.17 |
| Comptable | acte appris après une clôture, charge à sa vraie date | 6.19 |
| Comptable | clôture qui attend une vente ; reprise figée après une clôture ou une vente | 6.18, 5.17, 6.16 |

Les treize lectures, et ce que change un non, sont dans la
[matrice des rôles](../matrice-des-roles.md#lectures-à-relire-par-le-po). Les questions complètes sont dans le
[modèle](../../domaine/modele-de-domaine.md), § 13 pour le juriste et § 14 pour le comptable.

## Contrôle

Le gate `conception` refuse une story incomplète, une exigence, un risque ou un point d'API sans story,
un prérequis inconnu, en boucle ou d'un incrément suivant.
Il contrôle aussi l'ordre de travail, les routes créées par une seule story et les montants cités. Il ne voit pas un
résultat attendu absent, ni un montant juste mis au mauvais endroit : cela se relit.
