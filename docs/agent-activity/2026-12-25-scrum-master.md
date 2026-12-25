# 2026-12-25 : passe commune, les stories

- **Rôle** : Scrum Master (Foyer, phase A)
- **Autorisé par** : la mission du coordinateur. Aucun droit nouveau. Les choix de découpe sont décidés par délégation
  du PO.
- **Base** : commit `2cd18f54`

## Fait

- Stories accordées au modèle, au PRD et au contrat du jour, dans les epics 1 à 6.
- Huit stories neuves, 112 devenues 120. Aucun numéro n'a bougé, aucune route n'est ajoutée.
  - 3.6, pièce de remboursement ; 3.7, effacement, sorti de 3.4 ; 3.8, annonces à lire d'abord et à poster, sorti de 3.3.
  - 4.14, correction d'une présence, sortie de 4.6 ; 4.15, accord au courriel, sorti de 4.4.
  - 5.21, argent sans lot, sorti de 5.14 ; 5.22, somme due sans appel ; 6.29, adresse pour un recommandé.
- 5.14 ne porte plus que le remboursement d'un avoir. Quatre stories passent de M à L : 1.3, 4.3, 6.3 et 6.4.
- Chaque test de l'architecte sécurité est dans une story, avec son défaut à remettre. Ceux qu'il plaçait en 3.1, 3.3, 3.4
  et 6.2 suivent la découpe : 3.6, 3.8, 3.7 et 6.29. L'avoir annoncé, qu'il plaçait en 3.3, est en 5.14.
- Exigences ajoutées en 5.14 (FR-040, FR-046, SEC-001, SEC-011, SEC-020, SEC-027) et en 6.4 (SEC-013).
- Estimation : 101,25 jours, et 121,5 avec un cinquième de réserve. Elle était de 94 et de 112,8.
- README des stories, table des stories de la sécurité, PROJET.md et ROADMAP.md remis à l'état réel.
- Liste des films choisie, un par parcours, et remise au Chercheur UX.

## Refusé

- Tout garder dans 112 stories : 3.1, 3.3, 3.4, 4.4, 4.6, 5.14 et 6.2 ne tenaient plus en une session.
- Une exigence, un champ ou une route que ni le PRD, ni le contrat ne portent.
- Changer l'état de la validation : il appartient au Validateur.

## Trouvé en route

- Maquette : le texte de `effacer-nadia` dit que les actes restent sans le nom de la personne. Le modèle laisse à un
  juriste la question du nom dans un PV. Au Chercheur UX.
- Parcours 9 : la maquette n'y a aucune scène de refus. Au Chercheur UX.

## Pas fait

- Aucun code, aucun écran. Les huit stories neuves n'ont pas encore de lot dans la maquette.
- La validation complète, et la relecture par une personne.

## Vérifié

- `bash harness/ci.sh` : `secrets` et `conception` verts, `maquette` rouge, pas encore obligatoire.
- Chaque exemple du contrat cité par une story existe, avec le code écrit à côté. Script jetable, hors du dépôt.
- La durée des stories n'est pas mesurée : c'est le gabarit de Foyer.
