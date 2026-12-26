# 2026-12-26 : Architecte, ce que l'accord du PO couvre

- **Base** : `a3f2d596`. **Demande** : corriger la remarque 1 de la [validation](../conception/validation.md).

## Fait

- `architecture.md` : le statut dit que l'accord du 2026-12-24 porte sur le texte de `e2252b45`. Une section neuve liste ce que le PO a
  accepté ensuite, et les sections changées depuis, décidées par délégation, à relire par le PO.
- ADR 0064, 0065, 0066, 0068, 0069, 0070 et 0071 : l'en-tête sépare le texte signé des amendements, et nomme les points décidés par le PO.
- ADR 0062, 0063 et 0067 : non amendées depuis leur signature, donc inchangées.

Aucune règle, aucun droit, aucune route ne change. Le texte des amendements ne bouge pas.

## Comment c'est mesuré

- Chaque section de `e2252b45` comparée à la même dans `9fe26224`, puis commit par commit avec `git log`.
- Hors de l'en-tête et des amendements, deux ADR ont changé après la signature, dans `4b9c9277` : la 0065 (§ 2, règle S6) et la 0068
  (« Quatre trous corrigés »). `PROJET.md` inscrit l'accord du PO sur les deux.

## Pas fait

- Les remarques 2 à 6 : à d'autres personas.
- Le PO n'a pas relu ces changements. Ce qui est dit « décidé par le PO » vient de `PROJET.md` et des amendements, pas d'une question
  posée à nouveau.
- Rien n'est poussé.
