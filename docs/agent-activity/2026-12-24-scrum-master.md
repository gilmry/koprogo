# 2026-12-24 : epics, stories, matrice des rôles

- **Rôle** : découpage (Foyer, phase A)
- **Autorisé par** : @gilmry, signature de l'architecture, puis « Il faut peut-être faire une matrice
  des rôles »

## Fait

- 61 stories en sept epics, chacune avec ses quatre classes de tests.
- Matrice des rôles : les 80 points d'API, rôle par rôle.
- Deux contrôles ajoutés au gate `conception`, écrits après leurs tests. Chaque test plante un défaut.

## Trouvé en route

- Le contrat exige un titre de l'administratrice, qui n'en a pas.
- Le contrat demande une pièce pour inscrire la première ACP, alors qu'aucune ne peut encore exister.
- Quatre droits n'étaient écrits nulle part. Ils sont proposés dans la matrice.

## Pas fait

- Le contrat n'est pas corrigé : le PO décide.
- Le rapport de validation croisée attend cette correction.
- Aucun code. Aucune durée estimée. `legacy` n'a pas été ouverte.
