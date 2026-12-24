# Epics et stories de la 0.1.0

- **Statut** : reprises le 2026-12-24 après la validation FAIL. À revalider, puis à accepter par le PO, avant tout
  code.
- **Entrées** : [PRD](../prd.md), [architecture](../architecture.md),
  [matrice des rôles](../matrice-des-roles.md), [contrat d'API](../../../openapi/koprogo.openapi.json),
  [sécurité](../securite.md), [parcours](../parcours.json).

| Epic | Incrément | Stories | S | M | L |
|---|---|---|---|---|---|
| [0. Fondations](0-fondations.md) | avant 1 | 7 | 0 | 2 | 5 |
| [1. Titres et accès](1-titres-et-acces.md) | 1 | 11 | 1 | 9 | 1 |
| [2. Statuts et lots](2-statuts-et-lots.md) | 1 | 9 | 3 | 5 | 1 |
| [3. Dossier](3-dossier.md) | 1 | 5 | 0 | 2 | 3 |
| [4. Assemblée](4-assemblee.md) | 2 | 13 | 1 | 7 | 5 |
| [5. Comptes](5-comptes.md) | 3 | 14 | 2 | 8 | 4 |
| [6. L'ACP dure](6-l-acp-dure.md) | 4 | 11 | 0 | 8 | 3 |
| **Total** | | **70** | 7 | 41 | 22 |

Neuf stories sont nées d'une découpe : 2.9, 4.13, 5.12, 5.13, 5.14, 6.8, 6.9, 6.10 et 6.11. Elles prennent un numéro
libre à la fin de leur epic : aucun autre numéro n'a bougé.

## Ordre de travail

Les numéros rangent les sujets, pas le travail. Voici un ordre où chaque story vient après toutes celles qu'elle attend.

| Incrément | Ordre |
|---|---|
| Avant 1 | 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7 |
| 1. L'ACP existe | 1.12, 1.1, 1.2, 1.3, 1.4, 1.5, 3.1, 1.6, 1.8, 1.7, 2.1, 2.2, 2.4, 3.3, 1.9, 1.13, 1.10, 2.3, 2.5, 2.6, 1.11, 2.7, 2.8, 2.9, 3.2, 3.4, 3.5 |
| 2. L'ACP décide | 4.1, 4.2, 4.4, 4.5, 4.7, 4.6, 4.8, 4.13, 4.9, 4.10, 4.11, 4.3, 4.12 |
| 3. L'ACP compte | 5.1, 5.12, 5.2, 5.3, 5.4, 5.5, 5.16, 5.6, 5.7, 5.8, 5.10, 5.13, 5.14, 5.9, 5.15, 5.17, 5.11 |
| 4. L'ACP dure | 6.1, 6.2, 6.3, 6.8, 6.4, 6.9, 6.5, 6.10, 6.11, 6.6, 6.7 |

L'annonce (3.3) vient avant les actes qui préviennent, et les comptes de l'ACP (2.6) avant le premier appel (5.6).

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
L = 1 jour), les 70 stories font 56,25 jours, et 67,5 jours avec un cinquième de réserve. On corrigera après l'epic 0,
avec les durées réelles.

| Epic | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|---|
| Jours, sans réserve | 6,5 | 8,25 | 6,25 | 4,5 | 10,75 | 11 | 9 | 56,25 |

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
| PO | cinq lectures à relire : noms à convoquer sans syndic, décompte de l'ancien copropriétaire, comptes pour qui encode, son propre vote, noms à prévenir sur papier | 6.2, 6.11, 1.9 et 5.1, 4.9, 3.3 et 4.9 |
| Product Manager | trois questions : exercice clos avec `regularisations`, jour de jouissance, `Mouvement.titulaire` | 5.9, 6.10, 6.11 |
| Juriste | son propre vote, deux tiers exactement, mandat échu, cinquième prouvé par requête, lot suspendu dans le quorum, dossier de vente, décompte de l'ancien copropriétaire, nom dans un PV | 4.9, 4.7, 6.1, 4.3, 4.5, 6.4, 6.11, 3.4 |
| Comptable | égalité et dettes de la reprise, début d'exercice, TVA, ordre des dettes, renvoi, argent sans lot, avoir, écart de clôture, vente | 2.8, 2.9, 5.1, 5.3, 5.5, 5.7, 5.8, 5.9, 5.13, 5.14, 6.11 |

## Contrôle

Le gate `conception` refuse une story incomplète, une exigence, un risque ou un point d'API sans story,
un prérequis inconnu, en boucle ou d'un incrément suivant.
L'ordre de travail, lui, a été vérifié par un script jetable, hors du gate.
