# 2026-12-24 : maquette et vitrine

- **Rôle** : chercheur UX (Foyer)
- **Autorisé par** : @gilmry, « tout le périmètre dans la maquette », le contrat comme base des écrans, parcours filmés et
  commentés, vitrine en version 1 « après le PRD », évolution du contrat tracée

## Fait

- La maquette ([`docs/conception/maquette/`](../conception/maquette/README.md)) : douze parcours, dont les sept flux du PRD. Les
  écrans appellent les routes du contrat ; un simulateur répond dans le navigateur.
- Douze films commentés, tirés du même parcours que le test.
- La vitrine, dans `site-vitrine/` : page des versions, films, maquette, couverture, évolution du contrat depuis `e2d86c16`.

## Prouvé

Sur l'arbre de travail remis avec ce journal, contrat au commit `9d5f08f3` :

- `construire.sh` : 231 réponses conformes au contrat, 80 opérations, 64 lignes de droits.
- `derouler.js` : les douze parcours vont au bout à 360 et à 1280 px, 1206 captures, 0 défaut.
- `prism.sh` : 199 demandes rejouées contre un simulateur indépendant, 163 acceptées, 36 refusées, 0 écart.
- `vitrine.sh` : 80 opérations sur 80 appelées avec succès dans un parcours, 305 changements du contrat dont 36 sans raison connue.
- `pages.js` : 0 défaut, sur le dépôt et sur un site assemblé avec la vidéo du pivot. Sans cette vidéo, le site assemblé échoue.
- `harness/ci.sh` : rouge, comme avant ce travail et sur les mêmes écarts : `stories` (4), `matrice` (5), `liens`
  (1, `parcours.json` cité par le PRD). Verts : `secrets`, 34 tests, `openapi`, `contrat`, `tracabilite`.

## Trouvé en route

- Le contrat ne dit pas ce qu'un titre permet, ni où et comment payer un appel, ni comment l'appel a été calculé. La liste
  complète des demandes de changement est remise au PO. Rien n'a été modifié dans le contrat, le PRD ou le modèle.
- La matrice des rôles est en retard de cinq lignes sur le modèle et le PRD. La maquette les complète chez elle, et le dit.

## Pas fait

- Aucun essai avec de vraies personnes, ni sur un vrai téléphone, ni avec un lecteur d'écran.
- Rien n'est poussé ni publié.
- Ni juriste ni comptable n'ont relu les règles montrées.
