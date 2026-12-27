# 2026-12-27 : Scrum Master, les stories suivent le tri en trois groupes

- **Rôle** : scrum master (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `7d980fc8`

## Fait

- [README des stories](../conception/stories/README.md), « Avant de commencer » : l'avis d'un juriste ne ferme plus l'incrément 2, celui d'un
  comptable sur la TVA n'ouvre plus l'incrément 3. L'ACP pilote reste. Le groupe C attend l'ASBL avant toute donnée réelle, le groupe B une
  relecture avant l'usage réel de la règle.
- « Ce qui attend une personne » : le groupe et le numéro de question remplacent « Juriste » et « Comptable ». Une question à cheval sur deux
  groupes a une ligne dans chacun, la question 34 comprise. Les questions sans ligne sont citées.
- Epic 4 (tête et 4.12), epic 5 (tête) et note de 6.30 : même alignement.

## Décidé par délégation du PO

- 5.11 : la relecture du décompte par un professionnel ne ferme plus l'incrément 3. Elle vient avant l'usage réel, comme le groupe B.

## Vérifié

- Par script, hors du dépôt : le groupe de chaque ligne est celui du modèle, et aucune story de l'ancienne table n'est perdue.

## Pas fait

- Note de 4.9 : laissée, la règle est d'abord à écrire dans G17, par l'Analyste.
- Les mentions « à confirmer par un juriste » ou « par un comptable » restent dans les notes. Le README dit comment les lire.
- Aucune règle, aucun test, aucune taille n'a changé. Aucune question n'a reçu de réponse. Rien n'est poussé.

# Seconde passe : les stories suivent la reprise groupée

- **Autorisé par** : la session principale. Base : `3fbc6f39`

## Fait

- **Douze stories neuves** : 0.8, 0.9, 0.10, 1.34, 1.35, 1.36, 1.37, 3.14, 5.23, 6.32, 6.33 et 6.34. Total : 144.
- **Règles changées** : un syndic échu ne fait plus rien, sauf la remise (6.1, 2.8, 1.6, 4.4, 3.1) ; aucune annonce et aucun titre en
  cours pour un mandat échu (1.13, 1.14, 1.22, 1.32, 3.10, 3.13) ; PV périmé et PV non déposé (4.9) ; blanc ou nul (4.7) ; ouverture d'un
  accès (1.18) ; débit (1.8, 1.12, 6.5) ; délais (0.7).
- **Montants** de 6.14, 6.19, 6.25 et 6.26 refaits d'après le modèle et le PRD.
- **Preuves** : chaque story qui a un mutant déclaré nomme ses tests et ses mutants. Dans le catalogue, les 26 mutants « à placer » ont leur
  story. Aucun défaut, aucun identifiant n'a changé.
- README : ordre, tailles, totaux, questions répondues, deux séries de tests d'intrusion, deux points de plus à « Finie ».

## Décidé par délégation du PO

- La découpe et la taille des douze stories, et leur place dans l'ordre.
- Un scénario de la série A dont l'écran n'existe pas encore se joue avant qu'une donnée réelle y entre.

## À reprendre par d'autres

- **UX** : ranger les stories neuves dans la maquette ; écrans changés en 6.1, 6.8, 6.14, 4.7 et 4.9.
- **Veilleur mutants** : le test `assemblee_apres_le_mandat` porte le même nom qu'un exemple du contrat, à renommer ; un mutant manque pour
  le PV périmé, la passation fermée par une reconduction, un seul titre par décision, et `trace_avec_l_acte`.
- **Architecte sécurité** : la table des exigences de `securite.md` ne connaît pas encore les stories neuves.
- **AppSec** : `preuves-securite.md`, § 3, dit encore que le délai d'une demande trop lente manque. L'architecture le fixe.

## Pas fait

- L'incrément 1 fait 62 stories. Sa coupe en étapes revient au PO.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

# Troisième passe : finition avant la validation

- **Autorisé par** : la session principale. Base : `771fb1b6`

## Fait

- 0.10 : les cinq voisins sont les deux bases, le coffre, le stockage et le relais de courriel.
- 1.36, 6.1 et 6.2 : règle T10. Une assemblée tenue un jour sans syndic en fonction ne donne pas de titre. Avec un syndic provisoire ce
  jour-là, elle est acceptée. L'administratrice relit le titre avec le PV.
- **0.11, neuve** : la forme du catalogue des mutants, coupée de 0.9, avec les quatre cas de l'ADR 0072 et les faiblesses sans objet.
- 0.8 : la règle de codage 8 a aussi sa règle locale.
- 6.8 et 6.34 : le jour de la remise est dit, et Bruno désigne une pièce déjà au dossier, sans en déposer.
- Lignes « Preuves » accordées au catalogue de `feb57216`, 206 mutants, en 1.35, 1.36, 4.9 et 6.3. 0.2 cite SEC-016 et 1.3 cite SEC-022.
- README : 145 stories, 124 jours, 148,8 avec la réserve.

## Décidé par délégation du PO

- La coupe de 0.9, la taille de 0.11 et sa place, juste après 0.8.

## À reprendre par d'autres

- **UX** : ranger 0.11 avec les autres stories neuves.
- **Veilleur mutants** : rien, les tests du catalogue sont passés dans `test_prevu` au commit `feb57216`.

## Pas fait

- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.
