# 2026-12-25, la vidéo de présentation dans la vitrine

Demandé par le PO le 25 décembre 2026 : ajouter le deck à la vitrine, sous forme de vidéo.

## Fait

- `site/pitch/` : la vidéo, 8 min 50, sans son, et son image d'attente. Elle montre la
  présentation du projet, puis 222 captures de la future version 2 de la maquette.
- `site/vitrine/index.html` : la section « KoproGo en détail », des boutons pour aller à une
  partie, et l'essentiel en texte.

- `site/clip/` : le clip, 5 min 32, avec le son, et son image d'attente. Demandé par le PO le même
  jour, sur une chanson qu'il a créée avec Suno. Cent écrans de la maquette, sept esquisses
  marquées « Esquisse » et une carte de principe.
- `site/vitrine/index.html` : la section « KoproGo en chanson », des boutons par couplet et les
  paroles en texte.

## Prouvé

Dans Chrome, à 360 et 1280 px, sur un serveur local : aucun débordement, aucune erreur, le bouton
« Assemblées » mène au bon passage et la lecture démarre. Les débuts des parties viennent de la
durée mesurée de chaque segment. Le texte de la vidéo a été relu : données fictives seulement.

Mêmes contrôles pour le clip : le bouton « Les comptes » mène au bon couplet, la lecture démarre
avec le son. Durée, pistes et niveau du son mesurés sur le fichier.

## Pas prouvé

- Le droit de diffuser la musique en public dépend de l'abonnement Suno du PO : à confirmer par lui.
- La synchronisation des paroles est calculée par un outil, pas vérifiée à l'oreille.
- Aucun essai sur un vrai téléphone, avec Safari ou avec un lecteur d'écran.
- Les écrans montrés viennent d'une conception en cours : ils vont changer.
- Les règles montrées restent à relire par un juriste et un comptable.
