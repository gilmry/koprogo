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

## Suite du même jour : les stories suivent la conception du jour

- **Autorisé par** : la mission du coordinateur. Aucun droit nouveau. Les choix de découpe sont décidés par
  délégation du PO.

### Fait

- 61 stories relues et réécrites, 70 à l'arrivée. Neuf découpes : 2.9, 4.13, 5.12, 5.13, 5.14, 6.8, 6.9,
  6.10 et 6.11. Aucun autre numéro n'a bougé.
- Les 14 écarts du gate `stories` sont fermés. Chaque `@security` nomme son défaut à remettre.
- Un ordre de travail explicite, vérifié par un script jetable. Une estimation, dite comme telle.
- PROJET.md et la feuille de route disent 70 stories, à revalider.

### Trouvé en route

- Le plan ne peut pas suivre les numéros : les annonces (3.3) viennent avant les actes qui préviennent.
- Deux tests du gate plantent leur défaut dans une ligne précise des stories 1.1 et 1.5. En relisant ces deux
  lignes, une dépendance et une exigence étaient de trop : elles sont retirées.

### Pas fait

- Aucun code. Aucun juriste, aucun comptable, aucun PO n'a relu ces stories.
- Trois questions restent ouvertes pour le Product Manager. Elles sont marquées dans 5.9, 6.10 et 6.11.
