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

## Seconde passe, après la validation CONCERNS

- **Autorisé par** : la mission du coordinateur. Aucun droit nouveau. Les choix de découpe sont décidés par
  délégation du PO.

### Fait

- Les 70 stories relues contre le modèle, le PRD, le contrat et la sécurité du jour. Il y en a 78. Aucun autre
  numéro n'a bougé.
- Cinq stories conseillées par la liste : 1.12, 1.13, 5.15, 6.12 et 6.13.
- Trois autres, pour ne pas entasser. 5.16 : la réserve minimum attend des charges validées et un vote, absents
  en 5.1. 5.17 : la première clôture après une reprise a ses propres montants. 6.14 : l'acte rectificatif est
  un second transfert, après une vente finie.
- 6.10 devient « Constater l'acte de vente », la confirmation passe en 6.12.
- Les tests aux limites disent leur résultat.
- README, PROJET.md et la feuille de route suivent. Neuf lectures attendent le PO.

### Trouvé en route

- Beaucoup de tests aux limites nommaient un cas sans dire ce qui devait arriver. Le gate ne le voit pas.
- Omar n'a pas de compte. Aucune route ne permet d'ajouter un courriel à sa fiche, alors que FR-002 le demande.
  C'est à l'architecte.
- La table « De la menace à la story » de la sécurité ne connaît pas encore les huit stories neuves.

### Pas fait

- Aucun code. Aucun juriste, aucun comptable, aucun PO n'a relu ces stories.
- L'estimation de 64 jours n'est pas une mesure.

## Troisième passe, le 2026-12-25 : fiches, accès et restauration

- **Autorisé par** : la mission du coordinateur. Aucun droit nouveau. Les choix de découpe sont décidés par
  délégation du PO.

### Fait

- La règle « après une restauration, les gestes de la commande se refont avant la réouverture » est écrite dans le
  modèle, le PRD, l'architecture, l'ADR 0071 et la sécurité, par exception.
- 82 stories. Deux étaient demandées : 1.14 (fermer un accès) et 1.15 (ajouter une administratrice).
- Deux autres, pour ne rien porter au-delà de L. 1.16 : corriger une fiche demande l'annonce (3.3), qui vient bien
  après l'inscription (1.3). 1.17 : la réouverture demande les gestes de 1.13 à 1.16, qui n'existent pas en 0.6.
- Seize stories de la liste reprises, puis 1.2 après relecture contre le PRD.
- La table « De la menace à la story » de la sécurité est relevée par un script jetable : plus rien à ajouter.
- README, PROJET.md et la feuille de route suivent. Douze lectures attendent le PO.

### Trouvé en route

- Une fois le rejeu fini, qui retire la marque « pas prêt » n'était pas dit. L'architecture dit maintenant que
  l'exploitant confirme avoir refait les gestes de la commande. À relire par l'Architecte.

### Pas fait

- Aucun code. Aucun juriste, aucun comptable, aucun PO n'a relu ces stories.
- L'estimation de 67,5 jours n'est pas une mesure.

## Quatrième passe, le 2026-12-25 : R6 et remarques 6 à 8

- **Autorisé par** : la mission du coordinateur. Aucun droit nouveau. Les choix de découpe sont décidés par
  délégation du PO.

### Fait

- 90 stories, huit de plus, aucun autre numéro n'a bougé. 1.14 donne 1.18 et 1.19 ; 1.16 donne 1.20 ; 6.10 donne 6.15 ;
  6.12 garde la confirmation et laisse la revérification du constat à 6.16 ; 6.11 donne 6.17, 6.18 et 6.19.
- Les cas de R6 sont dans 6.13, 6.14, 6.18 et 6.19, avec leurs montants. Les tableaux entiers restent dans le PRD.
- La reprise qui se fige après une clôture est prouvée en 5.17, qui passe de S à M. La liste proposait 5.9, déjà à L.
- Chaque `@negative` dit « refusé » et ce qui ne change pas.
- Un rapport de validation se cite par son commit, plus par son rang.
- Par exception : la treizième lecture dans la matrice et la sécurité, et la table « De la menace à la story ».
- README, PROJET.md et la feuille de route suivent. Treize lectures attendent le PO.

### Trouvé en route

- Le gate refuse un nom d'exemple du contrat écrit comme un code. Les stories citent donc le vrai code du refus, puis
  l'exemple entre guillemets.
- L'architecture dit encore « douze lectures », à deux endroits. C'est à l'Architecte.

### Pas fait

- Aucun code. Aucun juriste, aucun comptable, aucun PO n'a relu ces stories.
- L'estimation de 73,75 jours n'est pas une mesure.

## Cinquième passe, le 2026-12-25 : règles du jour et lignes « Écran »

- **Autorisé par** : la mission du coordinateur, demandée par le PO. Aucun droit nouveau. Les choix de découpe sont décidés
  par délégation du PO.

### Fait

- 112 stories, vingt-deux de plus, aucun autre numéro n'a bougé : 1.21 à 1.28, 2.10, 2.11, 5.18 à 5.20, 6.20 à 6.28.
- La route qui contre-passe un paiement passe de 5.7 à 5.19. Aucune route neuve : 80 en tout.
- Chaque story a une ligne « Écran » : la page, ses états, ses refus et ses attentes. Une story sans écran le dit.
- Les stories déjà écrites sont comparées au modèle, au PRD et au contrat. Les phrases d'une règle d'avant sont refaites.
- Par exception : FR-007 dans le PRD, et la table « De la menace à la story » de la sécurité.
- README, PROJET.md et la feuille de route suivent. Dix-sept lectures attendent le PO.

### Trouvé en route

- Le gate ne contrôle ni la ligne « Écran », ni le nombre de lectures du README. C'est à l'Architecte.
- La validation croisée parle encore de 90 stories. C'est au Validateur, à sa prochaine passe.

### Pas fait

- Aucun code. Aucun juriste, aucun comptable, aucun PO n'a relu ces stories.
- L'estimation de 94 jours n'est pas une mesure.
