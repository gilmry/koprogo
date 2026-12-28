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

## Pas fait

- Aucun mutant joué, aucune exigence couverte : il n'y a pas de code. Le gate `mutants` n'est pas écrit.
- Des défauts écrits dans les stories et les ADR n'ont pas de mutant, faute d'un test qui porte un nom. La liste est dans le compte rendu.
- Modèle, PRD, contrat, stories, ADR et plan de vulnérabilités : pas touchés. Leurs comptes de mutants sont périmés.
- Les gates `secrets` et `conception` sont lancés sur ce commit ; leur résultat est dans le compte rendu. Rien n'est poussé.
