# 2026-12-28 : Veilleur mutants, le catalogue suit les preuves et les stories

- **Rôle** : Veilleur mutants (Foyer)
- **Autorisé par** : la session principale. Base : `c169a6ee`

## Fait

- [Catalogue](../../tests/mutants/catalogue.toml) : 349 mutants, tous « prévu », contre 206. 143 neufs, aucun retiré, aucun identifiant changé.
- Les 96 preuves qui manquaient ont chacune un mutant par défaut écrit. Les 231 preuves nommées sont citées.
- Sept tests métier des stories 3.16, 4.20, 5.14, 5.24 et 5.25 ont le leur.
- **Calculs** : trois quarts au lieu de quatre cinquièmes, nature de décision et nature de charge mal rangées, reste donné au premier lot.
- **Amendements des ADR 0065, 0066, 0068 et 0071** : douze défauts de plus, quand un test nommé peut les voir.
- **Note** : chacune finit par « Tue : », la valeur et le résultat juste. Dix-huit notes sont récrites, surtout parce que l'acte avertit
  maintenant au lieu d'être refusé.
- **Noms repris** : `M-R-M2-1` attend `assemblee_sans_syndic_avertit`, `M-FR-034-4` attend `avoir_depasse_avertit_puis_dette`. L'ancien nom
  `avoir_rendu_au_plus_a_son_montant` est retiré : un remboursement trop grand avertit, puis fait une dette (C19).
- [Pertinence des tests](../conception/pertinence-des-tests.md) : seulement les lignes sur les mutants.
- **Contrôlé** par un script jetable, hors du dépôt : aucune preuve absente, aucun nom de test inconnu, chaque story citée porte le test.
- `veille.py statut` (kit actix), depuis une copie : code 0. Rien n'est écrit dans Foyer.

## Décidé par délégation du PO

- **Plus de cinq mutants pour une règle du modèle.** L'ADR 0072 en permet cinq par exigence, mais une seule règle porte parfois vingt preuves :
  54 mutants pour G17, 25 pour T10. La limite reste pour SEC, FR et les ADR. À écrire dans l'ADR 0072.
- La page « à propos » sans appel dehors est rangée sous l'ADR 0064, qui la décide : FR-003 et SEC-015 ont déjà leurs cinq mutants.
- Quatre cinquièmes et nature de décision attendent `deux_tiers_sans_arrondi`, faute d'un test à leur nom en 4.7.

## Seconde passe, base `659fb5a7`

Elle remplace, plus haut, le total de 349 et le test de M-R-G9-4 et M-R-G9-5.

- 361 mutants, tous « prévu ». Douze neufs, aucun retiré, aucun identifiant changé.
- Cinq notes récrites avec la valeur du Testing engineer : M-R-G17-19, M-R-G17-29, M-R-G17-46, M-R-A1-1 et M-R-C14-3, qui passe en 6.39.
- M-R-G9-4 attend `quatre_cinquiemes_pas_trois_quarts`, M-R-G9-5 `nature_donne_sa_majorite`, en 4.1.
- Les onze autres tests nommés ont leur mutant. `fin_annulee_puis_refaite` reprend M-R-G17-33, qui portait déjà ce défaut.
  `echeance_de_l_assemblee_ordinaire` et `note_sans_piece_avertit` en ont deux.
- En-tête du catalogue : la limite de cinq et qui fait foi pour la story d'un mutant.
- [Plan de vulnérabilités](../conception/plan-vulnerabilites.md), § 8 : tables refaites depuis le catalogue.
- Contrôle du catalogue par script jetable : zéro erreur. Les gates `secrets` et `conception` ne sont pas lancés dans cette passe.
- Les douze mutants neufs ne sont pas relus.

## Troisième passe, base `9c4f34b8`

- 362 mutants, tous « prévu ». Un neuf, M-ADR-0068-1 : un refus nommerait une autre règle que celle du contrat. Aucun autre ne le voyait.
- Il attend `chaque_exemple_du_contrat_joue`, preuve de la 0.2, mais s'ancre en 1.36 : le test ne joue que les routes servies, et la 0.2 n'en
  sert aucune qui rende cet exemple.
- « Sauter un exemple » n'a pas de mutant : c'est un défaut du test, pas du code. Le compte d'exemples, dans ce test, le tient.
- En-tête du catalogue : l'ADR 0072 dit maintenant la limite de cinq. Totaux du plan et de la pertinence des tests mis à jour.
- `harness/secrets.sh` et `verifier.py` : code 0. L'autotest du gate `conception` n'est pas joué jusqu'au bout.

## Quatrième passe, base `80b01351`

- 406 mutants, tous « prévu ». 44 neufs, pour la règle des frais d'un procès. Aucun retiré, aucun identifiant changé.
- 19 sous R-C14, 13 sous R-C15, 6 sous R-C19, 5 sous R-C13, un sous R-G17.
- Notes de M-R-C14-3 et M-R-C14-4 précisées : elles disent qui a demandé et l'issue, et non plus « gagné ». Aucun autre mutant n'est périmé.
- Un même défaut n'a qu'un mutant, même si deux stories l'écrivent : la quatrième réponse, la suite des recours, le rôle recopié.
- M-R-C13-10, quotités arrondies trop tôt : aucune valeur de la 6.45 ne le voit. La note en donne une, à porter dans la story.
- Un rôle qui manque (4.11) attend `recours_garde_le_role`, en 4.36 : la 4.11 n'a pas de preuve à ce nom.
- Onze preuves neuves des stories manquent à `preuves-securite.md`. Ce fichier n'est pas touché.
- Les 44 mutants neufs ne sont pas relus.

## Cinquième passe, base `7e5605a0`

Elle suit la relecture du Testing engineer ([pertinence des tests](../conception/pertinence-des-tests.md), § 3.7) et les stories corrigées.

- 412 mutants, tous « prévu ». Six neufs : M-R-C14-24 à M-R-C14-26, M-R-C15-26 à M-R-C15-28. Aucun retiré, aucun identifiant changé.
- Notes de M-R-C14-11, M-R-C14-13, M-R-C14-17 et M-R-C15-18 : la valeur du § 3.7.
- M-R-C15-13 passe en 4.11 et attend `role_manquant_refuse`. M-R-C15-22 et M-R-C15-23 attendent `sans_changement_remplace_la_fin`.
- M-R-C13-10 a maintenant sa valeur dans la 6.45.
- M-R-C15-25 ne bouge pas : la 5.31 n'a pas de preuve à part pour ce que Marc lit.
- Chaque test attendu est nommé dans les Preuves de sa story : vérifié par script pour les 412.
- Les six neufs et les quatre notes récrites ne sont pas relus.

## Sixième passe, base `634e188d`

Elle suit les cinq décisions du PO du 2026-12-28.

- 464 mutants, tous « prévu ». 52 neufs, aucun retiré, aucun identifiant changé.
- 15 sous R-T10, 20 sous R-C15, 10 sous R-M21, 3 sous R-G17, 3 sous R-C12, 1 sous R-C19.
- Note de M-R-C15-9 précisée : le jugement du syndic partie adverse est accepté, mais il attend un accord.
- Aucun mutant de la 1.41 ou de la 6.2 ne défendait une ancienne règle : ils restent tels quels.
- Pas de second mutant pour « le dépôt du PV préparerait un second titre » : M-R-T10-4 le porte déjà.
- Rien pour la 1.43 : ses défauts sont ceux du gate, pas du produit.
- Trois tests ont un nom qui ne dit pas tout ce qu'ils doivent voir : `nature_permise_par_le_titre` (3.1),
  `syndic_partie_adverse_sans_charge` (5.28) et `syndic_depose_le_pv_sans_lire_la_seance` (6.46, pour la déléguée).
- Sans mutant, faute d'une preuve nommée : la lettre fermée à une déléguée et à un dépannage (6.3), et un jugement cité par une fin de
  mandat, fermé à qui confirme (1.41).
- Contrôle du catalogue par script jetable : zéro erreur. Les 52 mutants neufs ne sont pas relus.

## Pas fait

- Aucun mutant joué, aucune exigence couverte : il n'y a pas de code. Le gate `mutants` n'est pas écrit.
- Des défauts écrits dans les stories et les ADR n'ont pas de mutant, faute d'un test qui porte un nom. La liste est dans le compte rendu.
- Modèle, PRD, contrat, stories, ADR et plan de vulnérabilités : pas touchés. Leurs comptes de mutants sont périmés.
- Les gates `secrets` et `conception` sont lancés sur ce commit ; leur résultat est dans le compte rendu. Rien n'est poussé.
