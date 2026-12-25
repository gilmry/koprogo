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

# 2026-12-25 : maquette 2, lot 3

- **Base** : `4892b8df`. **Demande** : l'assemblée, après trois retouches du lot 2.

## Fait

- Retouches : les lots sont triés par numéro ; après un refus définitif pour la personne, le bouton disparaît ; dans une vente, les
  valeurs sont alignées, les montants à droite.
- Le lot 3 : proposition, requête, ordre du jour, convocation à quinze jours, accord pour le courriel, procurations, présences,
  quorum et seconde séance, votes, procès-verbal, décisions, actions en justice, séance sans syndic. 92 écrans de plus, 264 en tout.
- Les présences et le vote se font au téléphone, une case par personne. Si la connexion coupe, les choix restent à l'écran.
- « Dossier » et « Comptes » n'ont que la partie utile à ce lot. Le reste est annoncé comme non dessiné.
- `construire.py` refuse deux scènes du même nom. Le cas s'était produit, et la trace en était faussée.

## Prouvé

- `couverture.py` : socle 13 sur 13, lot 1 221 sur 221, lot 2 163 sur 163, lot 3 144 sur 144. Les lots 4 et 5 ont 295 trous.
- `jouer.js` : 1436 refus joués, 4960 écrans contrôlés à 360 et 1280 px, 0 défaut.
- Il rougit : sur une copie, la scène « réparation urgente, après le mandat » retirée et tout rejoué, `couverture.py --lot 3` sort en
  code 1, 143 sur 144, et nomme « parcours 6/urgence ».
- Il ne rougit pas toujours : « convocation trop tardive » retirée de la même façon, il reste vert. D'autres scènes portent les mêmes
  attendus. C'est écrit dans les limites du README.
- `jouer.js` avait un défaut : il jouait le site déjà construit, mais signait avec l'empreinte des sources. Sur la copie, un site ancien
  est passé pour vert. Il reconstruit maintenant le site lui-même, s'arrête en code 1 si la construction échoue, et n'écrit rien si une
  source change pendant le jeu (ce dernier refus n'a pas été provoqué). Le site joué pour ce lot était identique aux sources.

## Trouvé en route

- Vingt-six points pour les autres rôles, remis avec ce travail. Trois bloquent un geste : l'adresse des recommandés quand le conseil
  convoque, une présence corrigée par erreur, et la pièce exigée pour refuser le courriel. Rien n'est comblé dans la maquette.

## Pas fait

- Les lots 4 et 5, et les films. Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Le simulateur indépendant n'a pas rejoué la version 2. Rien n'est poussé ni publié.

# 2026-12-25 : maquette 2, lot 4

- **Base** : `708297d7`. **Demande** : ma part et les comptes, après deux retouches du lot 3.

## Fait

- Retouches : au vote, « Mettre les lignes encore vides à : Pour, Contre, S'abstient », trois boutons de même taille, une ligne notée
  ne change pas ; à la convocation, « Pourquoi c'est urgent » n'apparaît que si le délai est plus court que quinze jours.
- Le lot 4 : situation de départ, comptes bancaires, clés, contrats, budgets, factures, appels, paiements, remboursement, correction
  d'un paiement, ma part, vente, contrôle, clôture, réparation urgente. 114 écrans de plus, 378 en tout.
- Chaque écran dit d'abord la somme due ou le geste attendu. Les montants sont à droite. Le détail s'ouvre.
- L'appel de Nadia dit « payé en partie », avec 25,00 € à payer, et pourquoi. L'erreur était dans la version 1, pas dans le contrat.

## Prouvé

- `construire.py` a deux contrôles neufs. Sur une copie, un centime ajouté aux dettes, puis au solde de Nadia : il refuse les deux.
- `jouer.js` a un contrôle neuf : un texte ne sort pas de sa carte. Il a rougi sur la communication d'un appel, à 360 px.
- `jouer.js` a trouvé un vrai défaut : un refus restait caché dans une ligne refermée. La ligne reste maintenant ouverte.
- `couverture.py` a nommé une étape oubliée : Karim relit les comptes après le changement de syndic. L'écran a été ajouté.
- L'œil a trouvé ce que les outils ne voyaient pas : après une correction, l'écran barrait deux paiements au lieu d'un.

- `couverture.py` : socle 13 sur 13, lot 1 221 sur 221, lot 2 163 sur 163, lot 3 144 sur 144, lot 4 203 sur 203.
- `jouer.js` : 1974 refus joués, 6686 écrans contrôlés à 360 et 1280 px, 0 défaut.

## Trouvé en route

- Quatorze points pour les autres rôles, remis avec ce travail. Un seul bloque un geste : payer une somme qui ne vient pas d'un appel.
  L'écran le dit, il ne le comble pas.

## Pas fait

- Le lot 5, et les films. Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Le simulateur indépendant n'a pas rejoué la version 2. Rien n'est poussé ni publié.

# 2026-12-25 : maquette 2, lot 5

- **Base** : `69a25d68`. **Demande** : dossier, annonces, passation, mes données, après trois retouches. Ce lot ferme la maquette.

## Fait

- Retouches : l'étiquette « Concerne le syndic » reprend sa largeur à 1280 px ; « Les comptes » montrent deux blocs de même total, ce
  que l'ACP a, puis à quoi c'est destiné ; au téléphone, le menu dit « Qui agit », sur une ligne.
- Le lot 5 : pièces par titre, dépôt, pièce privée, pièce retirée, preuve, annonces, passation, remise, dossier reçu, coordonnées,
  courriel à confirmer, effacement. 44 écrans de plus, 422 en tout.
- Les douze parcours se suivent dans l'ordre de `parcours.json`. Avant, ils suivaient l'ordre des lots.
- `navigation.js` : chaque écran s'atteint par les liens, aucun n'est sans issue, aucun n'est orphelin.

## Prouvé

- `jouer.js`, complet : 422 scènes, 2186 refus joués, 7486 écrans, 0 défaut. `test_couverture` : 8 tests verts.
- `couverture.py` : lot 0, 13 sur 13 ; lot 1, 221 ; lot 2, 163 ; lot 3, 144 ; lot 4, 203 ; lot 5, 105 sur 105. Aucun trou.
- `navigation.js` : 420 scènes, 48 vues, 12 parcours suivis jusqu'au bout, 0 défaut. Les écrans « panne » et « refus » n'y sont pas.
- Le premier jeu complet avait six défauts. Les nouvelles réponses par défaut avaient vidé la liste des actions en justice du lot 3,
  et Paul ouvrait la convocation avant de l'avoir demandée. Corrigé dans les scènes, puis tout rejoué.
- `navigation.js` rougit : lien vers « Mes données » retiré, vue jamais citée, page « Plus » sans lien. Les trois sont nommés.
- `navigation.js` a trouvé un vrai défaut : en repassant par « Mon compte », Nadia perdait le droit de convoquer que lui donne sa
  requête, dans cinq écrans, et l'état de sa vente dans un sixième. Le bouton garde maintenant la situation.
- `jouer.js` a un contrôle neuf, le cul-de-sac. Il a rougi sur la page du notaire et sur une page qui se charge. Les deux sont
  admises : sans compte, le notaire lit, puis redemande un lien au syndic ; un chargement passe tout seul.
- La relecture des stories a trouvé ce que la couverture ne voyait pas : sans syndic suivant, Nadia, qui présidait la dernière
  assemblée, reçoit le dossier. Deux écrans ajoutés.

## Trouvé en route

- Dix-sept points pour les autres rôles, remis avec ce travail. Aucun ne bloque un geste. Deux critères ne tiennent pas à l'écran
  seul : l'acte où la preuve est rompue n'a pas de nom, et le refus d'une remise ne nomme pas l'élément. Rien n'est comblé.

## Pas fait

- Les films : ils se font après la passe de corrections. Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Le simulateur indépendant n'a pas rejoué la version 2. Rien n'est poussé ni publié.

# 2026-12-25 : maquette 2, les écrans suivent la conception finale

- **Base** : `eccddb9a`. **Demande** : ajuster les écrans au contrat neuf, puis rendre le gate `maquette` obligatoire.

## Fait

- Les refus se lisent dans `raison`. La liste des refus connus, écrite à la main, a disparu.
- Rendre un avoir : le compte d'origine, un autre compte ou la caisse. Trois annonces, et une pièce « existe, réservée ».
- Les huit stories neuves ont leur écran. Au vote : « Mettre les lignes encore vides à ». L'urgence ne se motive que si le délai est court.
- Plus aucune « Note de maquette », plus aucun écran « pas encore dessiné ». 452 écrans, contre 422.
- `OBLIGATOIRE = True` dans `harness/maquette/gate.py`, dans le même commit que la trace neuve.

## Prouvé

- `jouer.js`, complet : 452 scènes, 2670 refus joués, 8822 écrans contrôlés à 360 et 1280 px, 0 défaut.
- `couverture.py` : 916 vérifications sur 916, aucun trou, aucun écart. `test_couverture` : 8 tests verts.
- Le premier jeu complet avait 14 défauts, 3 trous et 15 écarts. Tous corrigés, puis tout rejoué.
- `navigation.js` : 450 scènes, 49 vues, 12 parcours suivis, 0 défaut. Il en avait trouvé quatre : une assemblée préparée après une
  autre n'entrait pas dans la liste. La liste suit maintenant chaque étape, pour Bruno, Paul et Nadia.

## Trouvé en route

- Des défauts de règle, d'exemple ou de texte, remis avec ce travail. Rien n'est comblé à l'écran.

## Pas fait

- Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran. Le simulateur indépendant n'a pas rejoué la version 2.

# 2026-12-25 : maquette 2, les douze films

- **Demande** : un film par parcours, commenté à l'écran, lisible sur un téléphone, selon la liste du Scrum Master.

## Fait

- Douze films, 23 min 09 en tout, de 1 min 06 à 2 min 56. 720 px de large, sans le son. 20 Mo avec les images.
- Onze montrent un refus. Le parcours 9 n'en a pas : la liste n'en prévoit aucun.

## Prouvé

- `filmer.js` joue les vrais gestes et s'arrête au premier défaut : écran inattendu, refus absent, texte hors du cadre. 0 défaut.
- Des images de chaque film final ont été regardées. Un texte était faux dans le film 8 : corrigé, puis retourné.

## Pas fait

- Aucune personne extérieure n'a regardé les films. Il n'y a ni voix, ni sous-titres séparés : le commentaire se lit aussi sur la page.

# 2026-12-25 : vitrine, version 2

- **Demande** : la maquette, les films, le contrat, et ce qui a changé depuis la version 1. La version 1 ne bouge pas.

## Fait

- `site/vitrine/v2-apres-conception/` : films, maquette à essayer, différence (neuf règles, douze parcours côte à côte), évolution du
  contrat. 740 changements, chacun rangé sous une raison ; 80 points d'API avant et après.
- L'accueil de la vitrine porte la fiche « Version 2 ». Seuls cette fiche et le bouton du haut changent.
- Chaque page dit que rien n'est programmé, que les données sont fictives, et que ni juriste ni comptable n'ont relu.

## Prouvé

- `pages.js`, sur le site assemblé, à 360 et 1280 px : liens, douze films lus, douze boutons « Essayer », débordement. 0 défaut.
- Il rougit sur un lien cassé, une page trop large et un film illisible. Il a trouvé des durées trop courtes de 3,5 s : corrigé.

## Pas fait

- Rien n'est poussé ni publié. Ni vrai téléphone, ni lecteur d'écran, ni personne extérieure.
