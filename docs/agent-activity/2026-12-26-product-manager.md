# 2026-12-26 : Product Manager, ce que le PO a validé dans la matrice

- **Base** : `1e44f97b`. **Demande** : corriger la remarque 3 de la [validation](../conception/validation.md).

## Fait

- `matrice-des-roles.md` : l'en-tête sépare ce que le PO a validé le 2026-12-24 de ce qui est décidé par délégation, à relire par le PO.
  Il annonce vingt lectures et cinq précisions, et nomme les cinq. Il disait quatre.
- Même fichier : le texte au-dessus de la table des précisions dit qu'il y en a cinq, et que le PO ne les a pas validées une à une.
- `prd.md` : l'en-tête renvoie aux deux listes, avec le compte et les exigences des cinq précisions.
- `maquette/v2/joue.json` : trace rejouée, car le gate la lie au texte de la matrice. Aucun écran ne change.

Aucune règle, aucun droit, aucune route ne change. Les tables de la matrice ne bougent pas.

## Comment c'est mesuré

- Tables de la matrice comptées par script : 20 lectures, 5 précisions, 20 changements marqués « à relire ».
- Table des changements : 75 lignes, dont 11 décidées par le PO, 61 par délégation et 3 qui sont des conséquences d'une règle.
- « Vingt lectures » est aussi le compte de `PROJET.md`, `ROADMAP.md`, `architecture.md`, l'ADR 0068, `validation.md` et du sommaire des
  stories. Seul l'en-tête de la matrice avait un compte faux.
- `jouer.js`, complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut.

## Pas fait

- Le PO n'a pas relu les vingt lectures ni les cinq précisions. Ce qui est dit « validé par le PO » vient de `PROJET.md` et de la
  matrice de `4b9c9277`, pas d'une question posée à nouveau.
- `PROJET.md` et `ROADMAP.md` citent les vingt lectures, pas les cinq précisions.
- Les autres remarques : à d'autres personas.
- Rien n'est poussé.
