# 2026-12-25 : validation croisée, rejouée

- **Rôle** : Validateur (Foyer, phase A), agent neuf
- **Autorisé par** : l'agent qui conduit la phase A. Base : `5b1d113c`

## Fait

- Relu le modèle, le PRD, l'architecture, la sécurité, la matrice, les 82 stories, les ADR 0068 à 0071 et les principaux
  schémas du contrat.
- Vérifié une à une les cinq réfutations et les quinze remarques d'avant. Refait les montants à la main.
- Remis 27 défauts dans une copie, supprimée depuis : 19 refusés par le gate, 8 acceptés.
- Remplacé le [rapport de validation](../conception/validation.md), tableau D1 à D14 gardé. Verdict : CONCERNS, 96 sur
  100, une réfutation.
- Mis `PROJET.md` en accord avec ce verdict.

## Trouvé en route

- Une vente confirmée après la clôture de son exercice n'a pas de règle (R6).
- Le gate ne lit pas la prose : il laisse passer une contradiction entre deux documents.

## Pas fait

- Aucun autre document corrigé.
- La loi, la maquette, les parcours et les ADR 0062 à 0067 n'ont pas été relus en entier. `legacy` n'a pas été ouverte.

## Seconde passe, limitée, sur `b5d5b400`

### Fait

- Lu tout ce qui a changé depuis `5b1d113c`. Refait à la main les six cas de R6 et l'exemple chiffré, puis calculé
  quatre cas neufs : R6 est fermée.
- Vérifié les huit remarques d'avant : sept fermées, celle du gate en grande partie.
- Remis 22 défauts dans une copie, supprimée depuis : 16 refusés par le gate, 6 acceptés, tous de prose.
- Remplacé le rapport, tableau D1 à D14 gardé. Verdict : CONCERNS, 97 sur 100. `PROJET.md` suit.

### Trouvé en route

- Une erreur sur les premiers titulaires d'un lot n'a pas de correction juste (R7).

### Pas fait

- Aucun autre document corrigé. La loi n'a pas été relue à la source.
