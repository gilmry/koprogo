# Epics et stories de la 0.1.0

- **Statut** : proposées le 2026-12-24, à valider par le PO avant tout code.
- **Entrées** : [PRD](../prd.md), [architecture](../architecture.md),
  [matrice des rôles](../matrice-des-roles.md), [contrat d'API](../../../openapi/koprogo.openapi.json).

| Epic | Incrément | Stories | S | M | L |
|---|---|---|---|---|---|
| [0. Fondations](0-fondations.md) | avant 1 | 7 | 0 | 3 | 4 |
| [1. Titres et accès](1-titres-et-acces.md) | 1 | 11 | 1 | 9 | 1 |
| [2. Statuts et lots](2-statuts-et-lots.md) | 1 | 8 | 3 | 5 | 0 |
| [3. Dossier](3-dossier.md) | 1 | 5 | 0 | 5 | 0 |
| [4. Assemblée](4-assemblee.md) | 2 | 12 | 1 | 7 | 4 |
| [5. Comptes](5-comptes.md) | 3 | 11 | 1 | 8 | 2 |
| [6. L'ACP dure](6-l-acp-dure.md) | 4 | 7 | 0 | 4 | 3 |
| **Total** | | **61** | 6 | 41 | 14 |

## Ce que dit une story

- **Exigences** : les `FR` du PRD et les `SEC` de l'architecture qu'elle sert.
- **Points d'API** : ceux qu'elle crée. Chacun est créé par une seule story.
- **Après** : les stories à finir avant. Leur numéro peut être plus grand, dans le même incrément.
- **Taille** : relative. Aucune durée n'est donnée, car rien n'a encore été mesuré. C'est un écart
  assumé au gabarit de Foyer. On chiffrera après l'epic 0. Garder un cinquième de réserve.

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
| Stories 1.5 et 1.6 | la correction du contrat ([matrice](../matrice-des-roles.md#ce-que-la-matrice-a-fait-voir), points 1 et 2) |
| Première donnée réelle | le format de preuve fixé chez Kongruenz |
| Ouvrir l'incrément 2 | trois entretiens |
| Fermer l'incrément 2 | l'avis écrit d'un juriste |
| Ouvrir l'incrément 3 | une ACP pilote, et l'avis d'un comptable sur la TVA |

## Contrôle

Le gate `conception` refuse une story incomplète, une exigence, un risque ou un point d'API sans story,
un prérequis inconnu, en boucle ou d'un incrément suivant.
