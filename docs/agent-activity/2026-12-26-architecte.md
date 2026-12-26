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

# 2026-12-26 : deux phrases du contrat reprises du modèle

- **Base** : `5b4a032a`. **Demande** : un écart de texte trouvé par le Scrum Master. Décidé par délégation du PO : le modèle fait foi.

## Fait

| Où, dans le contrat | Avant | Après |
|---|---|---|
| Nouveau lien demandé, exemple de la réponse et du schéma | Si ce courriel est inscrit, un lien vient d'y être envoyé. | Si ce courriel peut servir, un lien part. |
| Annonce d'une décision annulée, exemple `conseil` | …, point 6 de l'assemblée du 12 mars 2027, a été annulée… | …, prise le 12 mars 2027, a été annulée… |

- Maquette v2 : aucune source ne portait ces deux phrases. L'écran prend la première au contrat. Pour la seconde, la situation avait déjà
  le texte du modèle. `joue.json` est rejoué.
- Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- `jouer.js`, en un seul passage complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut. Il ne sait pas
  écrire une trace à partir de lots joués à part. Dans `joue.json`, seule l'empreinte change.
- Par script, hors du dépôt : les 134 citations entre guillemets du modèle (75) et du PRD (59), cherchées mot pour mot dans le contrat. Les
  absentes sont lues une à une : annonces que le contrat ne montre pas en exemple, titres, noms, textes d'écran. Le refus du lien de notaire
  est au contrat en deux champs, `message` et `action`. L'avoir rendu ne diffère que par la date de l'exemple.

## Pas fait

- Deux textes d'écran imposés par le modèle manquent à la maquette v2, au Chercheur UX : « La correspondance avec l'avocat n'est pas ouverte
  à la partie adverse. », absent des actions en justice ; « Votre demande est inscrite. Les personnes de la liste la verront. », où l'écran dit
  seulement « Votre demande sera inscrite. »
- La maquette v1 et les vitrines gardent les anciennes phrases : elles sont figées. Les films ne sont pas rejoués.
- Rien n'est poussé.
