# 2026-12-26 : Chercheur UX, des textes d'écran qui promettaient trop

- **Base** : `d1452b67`. **Demande** : corriger la remarque 2 de la [validation](../conception/validation.md).

## Fait

- L'écran du dépannage disait « Vous pouvez tout lire, sauf les votes ». Il dit : « Vous pouvez lire l'ACP, mais pas qui a voté pour, ni la
  pièce d'un remboursement. » Ce sont les deux limites que la matrice nomme pour un dépannage. « Tout » a disparu : d'autres
  détails sont réservés au syndic.
- La même promesse, ailleurs dans la maquette :

| Où | Avant | Après |
|---|---|---|
| Accueil d'un copropriétaire | Vous lisez tout ce qui concerne l'immeuble, et votre part. | Vous lisez les charges, les pièces communes, les assemblées et votre part. |
| Dossier, comptable externe | Vous voyez les pièces des comptes. | Vous voyez les pièces des comptes, sauf celles d'un remboursement. |
| Comptes, titre de la liste | Tout lire | Lire les comptes |
| Consigne, les lots en dépannage | Tout se lit, rien ne s'écrit. | Les lots se lisent, rien ne s'écrit. |
| Consigne, l'assemblée lue par le conseil | Il lit tout, sans rien modifier. | Il lit, sans rien modifier. |
| Consigne, le dossier lu par le commissaire | Lin lit tout le dossier | Lin lit le dossier |

- `maquette/README.md` : 917/917, au lieu de 916/916.
- `maquette/v2/joue.json` : trace rejouée. Seule son empreinte change.

Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- `jouer.js`, complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut.
- `navigation.js` : 451 scènes, 49 vues, 0 défaut.
- `couverture.py` : 13 + 227 + 174 + 159 + 224 + 120, soit 917 sur 917.
- Les douze films, rejoués sans être encodés sur la maquette en ligne : seul le film 12 montre un des quatre textes d'écran remplacés, celui
  du dépannage, vers 1 min 03, pendant environ deux secondes, et un instant vers 1 min 13.

## Pas fait

- La vitrine de la version 2 est figée : sa maquette et son film 12 gardent l'ancien texte. Le commentaire du film reste juste. À refaire
  à la prochaine version de la vitrine.
- Les films n'ont pas été rejoués sur les nouveaux écrans.
- Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Rien n'est poussé.
