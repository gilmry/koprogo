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

## Suite du même jour : décisions D1 à D14, parcours et calculs

- **Autorisé par** : @gilmry, décisions D1 à D14, trois droits validés, choix techniques délégués

### Fait

- Matrice des rôles à jour, avec l'origine de chaque changement.
- `parcours.json` : douze parcours, les sept du PRD et les cinq de la maquette. Deux contrôles neufs dans le
  gate `conception`, `parcours` et `exemples`.
- Architecture à jour. Amendements datés aux ADR 0064, 0065, 0066, 0068, 0069 et 0070, sans toucher au texte signé.
- Faits réunis pour l'architecte sécurité : données, frontières, compte de l'ACP.

### Trouvé en route

- Le litige était dans `dossier`, alors que les comptes doivent en lire l'issue. Il passe dans `assemblee`.
- Une vente demandait à `statuts` et à `comptes` de connaître `dossier`. Le sens des modules est précisé.
- Karim lisait un exercice dont il n'avait jamais reçu le numéro : le contrôle l'a vu, le parcours est corrigé.
- Le premier contrôle des calculs ne regardait qu'une route par calcul. Un vote faussé ailleurs est passé. Il lit
  maintenant tous les exemples, et cinq tests les faussent un par un.

### Prouvé, et pas prouvé

- Chaque test neuf plante un défaut et exige qu'il soit vu. Trois défauts ont aussi été plantés dans une copie des
  vrais fichiers, et vus.
- `bash harness/ci.sh` reste rouge pour quatre écarts de stories, qui reviennent au Scrum Master.
- Les parcours ne jouent ni l'état d'un mandat, ni les dates, ni les refus. La phrase et les nombres du quorum ne sont
  pas recalculés.
- Aucun code produit, aucune mesure. `legacy` n'a pas été ouverte.
