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

# 2026-12-25 : maquette 2, lot 2

- **Base** : `aad54ca9`. **Demande** : le lot 2, après quatre retouches du socle.

## Fait

- Le socle : l'accueil commence par « Ce qui vous attend » et ne répète plus la navigation ; les gestes rares sont rangés dans
  « Gérer » ; les icônes sont distinctes ; après un refus que le formulaire ne peut pas lever, le bouton n'est plus en avant.
- Le lot 2 : acte de base, lots, titulaires, vente, lien du notaire, correction. 78 écrans de plus, 172 en tout.
- Le lien du notaire est passé du lot 5 au lot 2 : il se crée depuis le dossier de vente. Le lot 2 compte donc 163 choses
  attendues au lieu de 152, et le lot 5 en compte 105 au lieu de 116.

## Prouvé

- `couverture.py` : socle 13 sur 13, lot 1 221 sur 221, lot 2 163 sur 163. Les lots 3 à 5 ont 450 trous, tous listés.
- `jouer.js` : 1000 refus joués, 3410 écrans contrôlés à 360 et 1280 px, 0 défaut.
- Il rougit : l'écran « Claire constate trop tôt » retiré d'une copie, puis tout rejoué, il nomme les deux trous (story 6.22, l'état
  « quinze jours »).

## Trouvé en route

- Vingt-deux points pour les autres rôles, remis avec ce travail. Un seul bloque un geste : pour confirmer une correction, on
  demande à l'administratrice une date qu'aucune lecture ne lui donne. L'écran le dit, il ne le comble pas.

## Pas fait

- Les lots 3 à 5, et les films. Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Le simulateur indépendant n'a pas rejoué la version 2. Rien n'est poussé ni publié.
