# 2026-12-24 : exigences et contrat après le FAIL

- **Rôle** : Product Manager (Foyer, persona 02, phase A)
- **Autorisé par** : @gilmry, décisions D1 à D14, puis trois droits validés le même jour

## Fait

- Modèle, normes et PRD corrigés : D1 à D14, délégation confirmée par l'administratrice (T10), requête
  déposée par un copropriétaire (G3), lecture du seul acte de vente (S1).
- Contrat réécrit, toujours en 80 points d'API. Deux routes renommées : `departs` devient `presences`,
  `declaration-bce` devient `preuves-du-syndic`.
- Les sept flux du PRD § 9 déroulés contre le contrat : tout identifiant envoyé a été rendu avant à la
  personne qui agit. Le contrôle est un script jetable, hors du dépôt.
- 26 égalités recalculées sur les exemples du contrat : parts, appel, budget, soldes, vote, vente.

## Trouvé en route

- L'exemple d'une arrivée en séance gardait le quorum d'avant. Corrigé : cinq personnes, 850 quotités.
- Le contrat laissait l'administratrice lire le document d'une délégation. Aucune règle ne le permet.
  Retiré : le titre à confirmer montre déjà la personne, les pouvoirs et les dates.
- La loi admet aussi les propositions écrites du conseil (3.87 § 3), pas la règle G23. À trancher.

## Pas fait

- Le gate `conception` reste rouge : matrice, stories et `parcours.json` ne suivent pas encore.
- Aucun juriste, aucun comptable n'a relu. Aucun code. `legacy` n'a pas été ouverte.
