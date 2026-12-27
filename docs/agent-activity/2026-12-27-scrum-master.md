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

# Quatrième passe : les stories suivent la règle « KoproGo obéit »

- **Autorisé par** : la session principale. Base : `5861b634`

## Fait

- Les refus que le modèle ne garde plus deviennent un avertissement, une mention ou « motif non donné », dans les epics 1 à 6. Chaque
  refus gardé cite un des cinq cas du modèle, § 1.
- **SEC-029** : trois tests dans chaque story qui avertit (premier envoi, second envoi avec l'empreinte, fait changé). Le mécanisme commun
  reste en 1.35 et 1.38.
- SEC-003, SEC-009, SEC-016, SEC-020 et SEC-021 ajoutées là où `securite.md` les demande.
- Règles neuves du PRD : remise complète ou incomplète (6.8, 6.34, 6.36), note de crédit sans pièce (5.20), textes sur mes données (3.15).
- **Dix-sept stories neuves** : 0.12, 1.38, 1.39, 2.12, 2.13, 3.15, 3.16, 4.17 à 4.20, 5.24, 5.25, 6.35 à 6.38.
- README : 162 stories, 133,75 jours, 160,5 avec la réserve ; ordre de travail ; questions de droit 53 à 65 et de comptes 17 à 20.

## Décidé par délégation du PO

- La découpe, la taille et la place des stories neuves.
- 5.20 : une note de crédit sans pièce suit la règle de la facture. Le modèle et le PRD ne le disent pas encore.

## À reprendre par d'autres

- **Veilleur mutants** : deux preuves ont changé de nom, `titre_refuse_sans_syndic_ce_jour_la` devient `assemblee_sans_syndic_avertit`
  (M-R-M2-1, 1.36) et `avoir_rendu_au_plus_a_son_montant` devient `avoir_depasse_avertit_puis_dette` (M-FR-034-4, 5.14). Notes à relire :
  M-R-G1-1, M-R-G6-1, M-R-G8-1, M-R-G8-3, M-R-G11-1, M-R-G14-1, M-R-B3-1 et M-R-C20-2. Preuves neuves à placer :
  `depassement_dit_au_centime`, `compte_dit_avec_le_reste`, `part_a_appeler_hors_des_soldes`, `budget_non_vote_se_lit_sur_l_appel`,
  `numero_sur_chaque_document` et `calcul_garde_a_cote_du_pv`.
- **Architecte sécurité** : la table « De la menace à la story » nomme 2.3, 2.6, 4.1, 5.3, 6.5 et 6.12. Les tests sont en 2.12, 2.13,
  4.19, 5.4 et 5.24, 6.35 et 6.16.
- **PM et architecte** : « deja_convoquee » et « deja_remise » n'ont pas le même cas au PRD (4) et au contrat (2). Les stories 4.4 et 6.8
  suivent le PRD.
- **PM** : aucun critère du PRD ne dit le numéro d'entreprise sur les documents (règle B7, 3.16).
- **UX** : ranger les dix-sept stories neuves dans la maquette.

## Pas fait

- `pertinence-des-tests.md` et la coupe de l'incrément 1, qui fait 68 stories.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

# Cinquième passe : des tests qui prouvent, et l'incrément 1 en étapes

- **Autorisé par** : la session principale. Base : `5e46013d`

## Fait

- [Pertinence des tests](../conception/pertinence-des-tests.md), relue contre le texte actuel. Chaque nombre est recalculé.
  - Écrits : B1 à B5, I1, I3 à I6, I8, I9 (C16, en 5.9), m1 en partie, m2, m4, m6, et les tests de contrat du § 5 en 0.2 et 0.7.
  - Déjà réglés avant cette passe : B6 (1.9), B7 (5.3), I2 (1.6), et I9 pour M11, M12, M14 et C14.
  - I2 : la 6.3 suit maintenant la borne de M4, le mandat de Claire commence le lendemain de celui de Bruno.
- La 0.2 passe de M à L. Totaux : 134 jours, 160,8 avec la réserve. Toujours 162 stories.
- Ordre de l'incrément 1 refait, sans cycle ni attente d'une story plus tardive, vérifié par script.
- README : le statut cite la dernière relecture, CONCERNS sur `169e4f1c`.

## Décidé par délégation du PO

- L'incrément 1 en huit étapes, chacune montrée à une personne. Le PO ne l'a pas validée.

## À reprendre par d'autres

- **Product manager** : écrire dans FR-043 l'exemple du demi-centime avec ses deux parts, car une story ne porte que des montants du PRD ou
  du modèle ; combien de jours avant la fin de la période du ROI le syndic est prévenu (4.1) ; un critère pour les
  observations des occupants (G21, 4.4) ; m3, m5 et l'état du 12 mars.
- **Analyste** : quel trimestre porte le centime de reste d'un budget (5.6) ; un demi-centime s'arrondit au-dessus pour le vendeur (6.17), « au
  centime le plus proche » ne le dit pas.
- **Analyste ou architecte** : la majorité de chaque nature n'est dans aucune table du modèle ni du contrat. La 4.1 suit `normes.md` et la
  maquette. « delegation_du_syndic » n'est pas dans `normes.md` : la majorité absolue y est déduite.
- **Veilleur mutants** : I10, les valeurs dans les notes, et les mutants neufs : trois quarts au lieu de quatre cinquièmes, nature mal
  rangée, reste au premier lot, deux parts arrondies.
- **Architecte** : m7.

## Pas fait

- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.
