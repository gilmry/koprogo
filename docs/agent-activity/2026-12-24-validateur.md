# 2026-12-24 : validation croisée

- **Rôle** : Validateur (Foyer, phase A), agent neuf
- **Autorisé par** : l'agent qui conduit la phase A. Base : `3b30a7a2`

## Fait

- Lu le modèle, le brief, le PRD, l'architecture, la matrice, la sécurité, les parcours, le contrat, les 70 stories, les
  ADR 0062 à 0071 et le gate.
- Rejoué les flux et les calculs à la main. Planté 25 défauts dans une copie, supprimée depuis.
- Remplacé le [rapport de validation](../conception/validation.md). Verdict : CONCERNS, 92 sur 100, cinq réfutations.
- Gardé dans le rapport le tableau D1 à D14, car `PROJET.md`, le PRD et le modèle y renvoient.

## Trouvé en route

- Quatre réfutations touchent les comptes et la vente, une les coordonnées à inscrire.
- Le gate a laissé passer 11 défauts sur 25.
- Une première série de défauts était faussée : la copie oubliait un dossier. Elle a été refaite, témoin vert.

## Pas fait

- Aucun livrable corrigé. `PROJET.md` et `ROADMAP.md` disent encore « FAIL, à rejouer ».
- La loi et la maquette n'ont pas été relues. `legacy` n'a pas été ouverte.
