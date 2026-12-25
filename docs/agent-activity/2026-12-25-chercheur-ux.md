# 2026-12-25 : maquette 2, socle et lot 1

- **Rôle** : chercheur UX (Foyer)
- **Autorisé par** : @gilmry, « il faut que la nouvelle maquette arrive complète avec tous les parcours possibles ». Base : `aeda667a`

## Fait

- Le contrôle de couverture ([`v2/`](../conception/maquette/README.md)), avant les écrans : points d'API, refus, rôles, états,
  parcours, branches, stories. Il compte par lot et liste chaque trou.
- Le socle : navigation tirée des droits, accueil par rôle, attente, vides, erreurs communes, code récent.
- Les écrans du lot 1 : accès, titres, administratrices. 94 scènes.

## Prouvé

- `couverture.py` : socle 13 sur 13, lot 1 221 sur 221. Les lots 2 à 5 ne sont pas dessinés : 614 trous, tous listés.
- Il rougit : l'écran « Corriger l'inscription » retiré puis tout rejoué, il nomme les deux trous (story 1.28, sa branche).
  `test_couverture.py` retire chaque chose attendue, une à la fois.
- `jouer.js` : 476 refus joués, 1752 écrans contrôlés à 360 et 1280 px, 0 défaut.
- Le contrôle de contraste ne voyait pas la bande sombre de l'ordinateur, où le nom KoproGo était illisible. Il la voit : rouge
  avant la correction, vert après.

## Trouvé en route

- Seize manques, pour l'architecte, l'analyste et l'architecte sécurité. La liste est remise avec ce travail. Rien n'a été
  comblé dans la maquette, ni modifié dans le contrat, le PRD ou le modèle.

## Pas fait

- Les lots 2 à 5, et les films.
- Aucun essai avec de vraies personnes, ni sur un vrai téléphone, ni avec un lecteur d'écran.
- Le simulateur indépendant n'a pas rejoué la version 2.
- Rien n'est poussé ni publié.
