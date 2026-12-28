# 2026-12-28 : Scrum Master, les stories suivent le modèle à `49da58da`

- **Rôle** : scrum master (Foyer)
- **Autorisé par** : la session principale. Base : `49da58da`

## Fait

Dans les [stories](../conception/stories/README.md) seulement. Vingt-sept stories neuves, soit 189 : 21 S, 104 M, 64 L.

- **Fin d'un titre de syndic** : préparer (1.40), confirmer (1.41), l'annoncer (3.17), révoquer par une décision, sans quorum compris (4.21). 1.6, 1.23,
  1.24, 4.17, 4.18, 6.1 et 6.3 suivent.
- **Représentant parti, décès, dissolution** : effacement (3.18), passation (6.43).
- **Observations des occupants** : 4.22, 4.23. **Votes notés** : leur fin, un litige, un PV pas transmis, mes données, une restauration (4.27 à 4.31).
- **Litige** : 4.11 est coupée. Fin sans jugement (4.24), correction (4.25), issue (4.26), partie adverse (4.32).
- **Frais d'un procès** : 5.26 à 5.29, et l'écriture d'un exercice clos (6.39).
- **Clé d'un envoi, trente jours** : 0.13.
- **Procédures de départ et de limitation, information d'une personne** : 6.40, 6.41, 6.42. Elles attendent le PO (P-4, P-5, P-1). Rien n'est accordé.
- **Ordre** : 1.30 est coupée, une part à l'étape 1, l'autre en 1.42. 1.32 passe à l'étape 5, et le nom corrigé en 1.22.
- **Montants** : 480,01 € au dernier appel (5.6) ; 8,01 € et 8,00 €, et la note de -100,07 € (6.17, 6.25).
- **Citations** des exigences de sécurité relevées par l'architecte sécurité. Celles de 4.11 suivent la découpe : SEC-021 et SEC-024 sont en 4.32.
- **README** : ordre, tailles, totaux, huit étapes de l'incrément 1, questions, conditions d'une donnée réelle.

## Essais retirés ou changés, parce que la règle a changé

- 3.2 : le type et le nom d'une pièce dans la preuve d'une rupture. La preuve n'en montre plus.
- 3.6 : « iban_reserve ». Une pièce privée a un seul texte.
- 4.18 : la révocation d'un syndic en place par une décision sans quorum n'est plus refusée. Elle se fait à deux, en 4.21.
- Les autres essais déplacés le sont avec leur story : de 1.6 en 1.40, de 1.30 en 1.42, de 1.32 en 1.22, de 4.11 en 4.26 et 4.32.

## Décidé par délégation du PO

- La découpe, la taille et la place des stories neuves. Les huit étapes de l'incrément 1 restent une proposition, pas validée par le PO.

## À reprendre par d'autres

- **Architecte sécurité** : la table des exigences de `securite.md`, § 5, et ses « Sans story ». **Architecte** : l'exigence citée pour lier des charges.
- **Testing Engineer** : C14, dans `pertinence-des-tests.md`. **UX** : les écrans des stories neuves dans la maquette. **Validateur** : relire.

## Pas fait

- Aucun test n'est joué, aucun code n'existe. Aucune issue n'est créée. Rien n'est poussé.

## Votes gardés pendant un litige, et preuves de sécurité nommées

- **Autorisé par** : la session principale, par délégation du PO. Base : `355f4172`
- **Règle corrigée** : corriger un litige n'efface jamais un vote sur-le-champ (4.25, 4.28 à 4.31).
- **Trois stories neuves**, à part de 4.28 : 4.33 (litige remplacé), 4.34 (fin ou jugement qui change), 4.35 (dernier
  jour lu sur le litige).
- **Tailles** : 4.29 passe de S à M, 4.27 et 4.31 de M à L. Total : 192 stories, 20 S, 106 M, 66 L, 155,5 jours, 186,6
  avec la réserve. L'incrément 1 ne change pas.
- **Dossier de vente** (6.4) : ce jour n'y est pas.
- **Preuves** : les 35 écrites le 28 décembre ont chacune leur story. Changent aussi pour elles : 0.13, 4.9, 4.11, 4.23,
  4.24, 5.27.
- **Huit défauts à remettre** du [product manager](2026-12-28-product-manager.md) : quatre en 4.33, quatre en 4.29.
- **À confirmer** par l'ASBL seule : 4.23, 4.27 à 4.31, 4.33 à 4.35.
- **Essai retiré, sa règle a disparu** (4.28) : « il ne vise plus l'assemblée : effacés le 1er septembre, dans la même
  transaction ». En 4.33, les votes restent jusqu'au 1er octobre compris.

### À reprendre par d'autres

- **Architecte sécurité** : dans `preuves-securite.md` et `securite.md`, cinq preuves rangées sous 4.28 sont maintenant en
  4.33, 4.34 et 4.35, et le nombre de stories est à refaire.
- **UX** : les écrans de 4.33 à 4.35 dans la maquette. **Validateur** : relire.
- Sans preuve qui les nomme, donc sans ligne « Preuves » : 1.30, 1.42, 6.40, 6.41, 6.42.

### Pas fait

- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Preuves demandées par les essais d'intrusion

- **Autorisé par** : la session principale, par délégation du PO. Base : `67adc32c`
- **Quatre preuves neuves** : 6.2, 4.9, 2.12 avec 2.13, 1.39. **Trois complétées** : 1.41, 4.25, 4.28.
- **Séance convoquée sans syndic** (M21) : un syndic qui entre en fonction ne la reprend pas (6.2). En 4.5 et 4.22, la
  séance qui change de main est maintenant dite convoquée par un syndic.
- **README** : dix scénarios de plus, soit 38 en A et 27 en B, 65 en tout, dont 26 rejoués à chaque release.
- **Tailles** relues, aucune ne change : 192 stories, 155,5 jours, 186,6 avec la réserve. 4.9 et 6.2 sont des L bien
  pleines : une règle de plus demandera de les couper.
- Aucun essai retiré. Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.
- **Retouche de 6.2**, base `6415fa37` : le syndic entré en fonction après l'envoi et avant l'ouverture. Paul ouvre et tient
  la séance ; chaque geste de ce syndic dans la séance est refusé. La 6.2 reste L : même règle, aucun total ne change.

## Reprise d'après la revue des tests

- **Autorisé par** : la session principale, par délégation du PO. Base : `c2086abb`
- **Source** : la [pertinence des tests](../conception/pertinence-des-tests.md), § 3.4, § 3.5 et « à écrire par le Scrum master ».
- **Six textes précisés** : 0.5, 4.10, 4.26, 4.28, 4.31, 4.33. Leurs dates sont refaites avec le modèle (G17) : aucun écart.
- **Treize tests nommés** : 4.1 (deux), 4.3, 4.7, 4.10, 4.26, 4.29, 4.30, 4.34, 5.6, 5.17, 5.20, 6.39. Le texte porte la valeur.
- **Déplacé** en 6.39, de `@happy` à `@edge` : la charge liée après la clôture, avec ses 160,00 €.
- **Mutants** : le catalogue dit la story de chacun et fait foi. Le README donne la commande. Les 206 déjà cités existent encore.
- **0.11** : cinq mutants au plus pour une exigence `SEC` ou `FR` et pour un ADR, pas pour une règle `R-` ; chaque note finit
  par « Tue : » et sa valeur.
- **Tailles** : 192 stories, 155,5 jours, 186,6 avec la réserve. Rien ne change, aucune L n'est coupée.
- Aucun essai retiré ni affaibli. Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

### À reprendre par d'autres

- **Architecte** : la limite de 0.11 dans l'ADR 0072. **Veilleur mutants** : les treize noms ne sont pas encore au catalogue.

## Fondations alignées sur l'ADR 0072

- **Autorisé par** : la session principale, par délégation du PO. Base : `cfbcf78f`
- **0.2** : un test joue chaque exemple du contrat, `chaque_exemple_du_contrat_joue`. La remarque m7 est fermée dans la
  [pertinence des tests](../conception/pertinence-des-tests.md).
- **0.9** : ce qui se joue sur une PR et avant une version, la reprise sur le même commit, le nouveau départ sur un autre.
- **0.11** : la note renvoie à l'ADR, déjà aligné. Ce qui restait à l'architecte plus haut est fait.
- **Tailles** : 0.2 et 0.9 restent L, aucun total ne change. La 0.9 est bien pleine : 24 mutants à ancrer d'un coup.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Litiges : qui demande, quatre réponses, toute la suite des recours

- **Autorisé par** : la session principale, par délégation du PO. Base : `3ea623b5`
- **Source** : le modèle (C14, C15), le PRD, le contrat et le vingt-huitième amendement de l'[ADR
  0068](../adr/0068-contrat-d-api-materialise.md).
- **Trois stories neuves**, M chacune : 4.36 (suivre un recours), 5.30 (parts après un recours ou une correction), 6.44 (de
  même après une clôture). 4.26, 5.26 et 6.39 étaient pleines : leurs cas de recours y passent.
- **Changées** : 4.1, 4.10, 4.11, 4.19, 4.25, 4.26, 4.34, 4.35, 5.3, 5.26 à 5.29, 6.39.
- **Table de l'amendement** : lignes 1 et 2 en 5.26 ; 3 en 4.36 et 5.30 ; 4 en 4.36 et 5.30 ; 5 en 4.36 ; 6 en 4.26 et
  5.30 ; 7 et 8 en 4.36 ; 9 en 4.36 et 6.44.
- **Attente changée, car la règle a changé** (4.26, 5.26) : une annulation avec le reste rejeté est « fondée en partie », et
  non plus « non fondée ». A2 garde ses 160,00 €.
- **Démolition motivée** : la ligne sous le champ, en 4.1 et 4.19, sans avertissement ni refus.
- **Tailles** : 195 stories, 20 S, 109 M, 66 L, 157,75 jours, 189,3 avec la réserve. Incrément 2 : 36 stories, 28 jours.
- **Questions 66 et 67** : ouvertes, dites en 5.26 et dans le README, tranchées par aucun test.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

### À reprendre par d'autres

- **Veilleur mutants** : les défauts neufs de 4.36, 5.26, 5.30, 6.39 et 6.44 n'ont pas de mutant. **Testing engineer** :
  relire les trois stories neuves et leurs huit noms de tests, qui sont des propositions.
- **Architecte sécurité** : citations des trois stories dans `securite.md` et `preuves-securite.md`. **Validateur** : totaux.

## Litiges : cotitulaire, charge sans autre payeur, lot vendu

- **Autorisé par** : la session principale, par délégation du PO. Base : `546e009d`
- **Source** : le modèle (C13, C14) et FR-027. Les montants viennent du PRD. Pour une vente apprise après un procès gagné,
  il ne donne pas les lignes des autres lots : la 6.45 les dit comme un écart entre deux parts connues.
- **Deux stories neuves**, M chacune : 5.31 (pour qui vaut la dispense, à part de 5.26) et 6.45 (lot vendu, à part de 6.13,
  6.17, 6.19 et 6.39, déjà pleines).
- **Changées** : 5.26, 5.30, 6.7, 6.13, 6.17, 6.19, 6.39, 6.44. Fournisseur, deux lots et société citée passent de 5.26 à 5.31.
- **Question 66** : tout le lot, base de travail, à confirmer par un juriste avant tout usage réel.
- **Tailles** : 197 stories, 20 S, 111 M, 66 L, 159,25 jours, 191,1 avec la réserve. Incrément 2 inchangé.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Essais précisés après la relecture du Testing engineer

- **Autorisé par** : la session principale, par délégation du PO. Base : `1ed3d6c1`
- **Source** : [pertinence des tests](../conception/pertinence-des-tests.md), § 3.7, et FR-027.
- **5.30** : quatrième réponse dans les deux rôles ; pourvoi de l'ACP qui ne change rien ; charge sans autre payeur, l'ACP
  demande ; un appel qui change l'issue, pour les deux connexions.
- **5.31** : société titulaire de C2, avec ses montants. **4.36** : un résultat par ordre.
- **4.11, 4.26** : quatre preuves nommées. La 4.26 joue aussi la ligne sous le champ, et « fondée » sans décision citée.
- **6.45** : jouissance le 15 juin ; clé qui ne vise que le lot vendu, à montrer au juriste et au comptable (question 66). Un
  défaut de plus : garder les parts d'avant alors que l'acheteur reste pour payer.
- **Tailles** : rien ne change, 197 stories, 159,25 jours. La 5.30 est très pleine : une coupe est proposée, pas faite.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Cinq décisions du PO, et les mutants d'écran

- **Autorisé par** : la session principale, qui transmet les décisions du PO du 2026-12-28. Base : `18ababe0`
- **Source** : le modèle, le PRD, le contrat, les amendements 22 (ADR 0065), 29 (ADR 0068) et 15 (ADR 0071), et l'[ADR
  0072](../adr/0072-mutants-declares.md), § 3.
- **Cinq stories neuves** : 1.43 (S, mutants d'écran), 1.44 (M, lettre lue avant de confirmer), 4.37 et 4.38 (M, jugement qui
  attend, puis accord), 6.46 (M, PV signé déposé par le syndic).
- **Essais inversés, car la règle a changé** : 1.41 (la lettre s'ouvre à qui peut confirmer), 6.2 (le syndic peut déposer le PV
  signé), 5.28 et 6.39 (le jugement du syndic partie au procès attend un accord). Aucun essai ne disparaît.
- **Complétées** : 1.40, 3.1, 3.17, 4.27 à 4.29, 5.2, 6.3, 6.34, 6.43. **Renvois seuls** : 0.9, 1.39, 4.9, 4.10, 4.25, 4.26,
  4.31, 4.36.
- **Clôture quand une vente attend** : relu, aucune story ne parle d'un refus. Rien à corriger.
- **Tailles** : 202 stories, 21 S, 115 M, 66 L, 162,75 jours, 195,3 avec la réserve. Avant : 197 stories, 159,25 jours.
- **README** : le périmètre entier en quatre livraisons est écrit comme décidé par le PO. Les huit étapes de l'incrément 1
  restent une proposition.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

### À reprendre par d'autres

- **Veilleur mutants** : les défauts neufs de ces stories n'ont pas de mutant. **Testing engineer** : relire les noms de tests
  neufs, qui sont des propositions. **Architecte sécurité** : les citer dans `preuves-securite.md`. **Validateur** : totaux.
