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

## Corrigé, avec l'accord du PO

- Modèle, PRD, contrat, ADR 0065 et 0068. Le gate compare maintenant le contrat et la matrice.

## Validation croisée

- Un agent neuf a rendu un FAIL : 34 constats, quatorze décisions pour le PO.

## Pas fait

- Aucun code. Aucune durée estimée. `legacy` n'a pas été ouverte.
