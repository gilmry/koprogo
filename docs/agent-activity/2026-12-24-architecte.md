# 2026-12-24 : architecture

- **Rôle** : architecte (Foyer, phase A)
- **Autorisé par** : @gilmry, « commence l'architecture et les ADR »

## Fait

- Lu : gabarit de Foyer, `kit-actix` à `dc4aa91`, Kongruenz à `3a8f54a`, contrats de Sluis à
  `e3ea2c0`, documentation de PostgreSQL sur les politiques de lignes.
- Rédigé : architecture et ADR 0064 à 0071, tous proposés.

## Trouvé en route

- Le kit n'a ni second facteur, ni séparation par ligne en base.
- Le magasin de preuve de Kongruenz ouvre sa propre transaction et ne voit pas la suppression des
  dernières entrées. L'ADR 0067 répond aux deux.
- Le contrat d'API ne donne jamais le secret du second facteur, et ne prévoit pas le mot de passe
  oublié. Corrigé avec l'accord du PO (ADR 0068), toujours en 80 points d'API.
- Le modèle ne disait pas qui note une séance sans syndic. Le PO a tranché : la personne qui a
  convoqué. Règle M21 ajoutée au modèle, au PRD (FR-008) et à l'ADR 0065.

## Pas fait

- Aucun code, aucun test de code, aucune mesure. Les choix techniques n'ont pas été essayés.
- La règle de TVA est une hypothèse, sans source officielle belge.
- `legacy` n'a pas été ouverte.
