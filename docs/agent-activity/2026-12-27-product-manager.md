# 2026-12-27 : Product Manager, le PRD suit le tri en trois groupes

- **Rôle** : product manager (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `4b69c590`

## Fait

- [PRD](../conception/prd.md) : les réserves renvoient au tri. Une phrase, au début, dit comment lire « à confirmer par un juriste » ou « par un
  comptable » dans tout le PRD. Les mentions des FR restent.
- Section 12 : « Questions de droit » et « Questions de comptes », par groupe, avec le numéro du modèle.
- « Encore ouvert » : l'avis d'un juriste ne ferme plus l'incrément 2. Le groupe B attend l'usage réel, le groupe C toute donnée réelle. L'ACP
  pilote reste exigée avant l'incrément 3.

## Décidé par délégation du PO

- La TVA est en B.
- Les points du PRD sans question au modèle suivent le groupe de leur objet, et le disent.

## Relu, sans changement

- Brief : le test de vérité (section 5bis) et l'arrêté royal du plan comptable, avant la 0.2.0, ne contredisent pas le tri.

## Pas fait

- FR-024 et G17, remarque 2 de la validation : le modèle ne dit pas qu'un PV corrigé se rédige et se signe de nouveau. Rien n'est écrit, le point
  est signalé.
- Aucune règle n'a changé, aucune question n'a reçu de réponse. Stories, architecture, sécurité, matrice et ADR 0069 : aux personas suivants.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Seconde passe : le PRD suit le modèle du 27 décembre

- **Autorisé par** : la session principale, sur les décisions du PO du 2026-12-27 (`PROJET.md`). Base : `0d039c9d`

### Fait

- [PRD](../conception/prd.md) : une aide à la conformité, sans garantie, avec six avertissements ; mandat de syndic échu réduit à la remise
  du dossier, et son alerte ; écriture corrective ; correction d'une vente confirmée ; dette choisie par la personne ; bulletin blanc ou nul à
  part ; troisième raison de refuser un effacement ; décision votée en attente de l'acte ; question 52.
- FR reprises : 004, 008, 009, 012, 016, 021 à 024, 032 à 036, 042, 043, 045, 046 et 050. Les tests des quatre classes suivent.
- [Brief](../conception/product-brief.md) : sections 5 et 10. [Matrice](../conception/matrice-des-roles.md) : le syndic échu ne garde que la
  remise. [Validation](../conception/validation.md) : D10 et une partie de D5 sont remplacées, le verdict ne change pas. `PROJET.md` : décisions et état.

- Gate `conception` : il recalcule l'écriture corrective des exemples, dans les tables et dans les phrases. Ses tests lui plantent des montants faux.

### Décidé par délégation du PO

- Un paiement plus grand que la dette choisie : le reste suit l'ordre sans choix. Choisir une dette éteinte ou d'un autre lot est refusé.
- Le refus d'effacement dit laquelle des trois raisons joue, et quoi faire.

### Pas fait

- FR-024 : le modèle, G17, ne dit toujours pas qu'un PV corrigé se rédige et se signe de nouveau. Rien n'est écrit, le point est signalé.
- Contrat, architecture, ADR, sécurité, maquette et stories : aux rôles suivants. Le résultat du gate est dans le compte rendu. Rien n'est poussé.

## Troisième passe : le modèle corrigé après la passe sécurité

- **Autorisé par** : la session principale. Base : `fd9b8df1`

### Fait

- [PRD](../conception/prd.md) : FR-002, 003, 004, 008, 023, 024, 034, 035, 040, 042, 043, 045 et 050, avec leurs tests ; sections 3, 4, 7, 10
  et 12. Chaque FR garde ses quatre classes de critères.
- [Matrice](../conception/matrice-des-roles.md) : syndic sortant avant et après le jour 90, syndic reconduit, jour et convocateur, homonymes, vente
  corrigée. Aucune case d'une table d'API ne change.
- [Normes](../domaine/normes.md), section 7 : 68 questions, et les deux recherches de l'Analyste. `PROJET.md` : étape réelle, livrables, attentes.

### Décidé par le PO, le 27 décembre

- Tout syndic sortant lit le dossier 90 jours, peut toujours déclarer la remise, et son effacement l'attend.

### Décidé par délégation du PO

- Le reste vient du modèle et de `securite.md`, sans règle ajoutée. Une précision au PRD, section 7 : un accès fermé coupe les sessions dès la
  demande suivante, sans délai.

### Pas fait

- Contrat, architecture, ADR, stories et maquette : aux rôles suivants. Le catalogue de mutants n'est pas touché.
- `ROADMAP.md` dit encore 28 exigences et le PASS du 26 décembre. Hors de la demande, signalé.
- Le résultat du gate est dans le compte rendu. Rien n'est poussé.

## Quatrième passe : deux précisions du modèle

- **Autorisé par** : la session principale, par délégation du PO. Base : `f1e59a26`
- **T10, M2** : PRD (FR-004, FR-008), contrat (descriptions seules), architecture et ADR 0065 disent qu'un titre demande un syndic en
  fonction le jour de l'assemblée, et que « syndic » veut dire en fonction le jour de l'envoi.
- **M3** : PRD (FR-042) et matrice disent que le syndic sortant désigne une pièce déjà au dossier, sans en déposer.
- Aucun champ, aucune route, aucune case de la matrice ne change. Rien n'est poussé.

## Cinquième passe : avertir et exécuter

- **Autorisé par** : la session principale, sur décision du PO du 27 décembre. Base : `227b7e07`

### Fait

- [PRD](../conception/prd.md), sections 3, 4, 8, 12 et 13 : les cinq cas de refus, l'avertissement et sa preuve en quatre points. La liste des
  avertissements reste au modèle, section 13.
- Exigences reprises : FR-001 à 004, 006 à 009, 012, 013, 020 à 027, 030 à 036, 042 à 046 et 050. Chacune garde un vrai refus en `@negative`.
- Pertinence des tests : bornes et montants recalculés (B1 à B7, C14, C16, M11, M12, M14).
- Conformité : numéro d'entreprise (FR-001), page « à propos » et texte d'aide (FR-003), rappel de copie et inventaire de remise (FR-042).
- Données personnelles : contenu de l'accès, recours, demande sans compte (FR-045). Les points P-1 à P-6 sont « en attente du PO ».

### Décidé par le PO

- KoproGo avertit, garde la trace et exécute. Il ne refuse que dans cinq cas. Les dix points de tête du modèle.
- Un syndic élu par une décision « adoptée selon le PV » ou « sans quorum » reçoit son titre, avec avertissement et second administrateur.
  Écrit en un seul endroit, FR-004. Le modèle, G9, dit encore le contraire : l'Analyste le corrige.

### Décidé par délégation du PO

- Le reste du classement, et la place des points de conformité dans des exigences existantes.

### Pas fait

- Délégation, siège au conseil, commissaire et révocation nés d'une telle décision : non admis, faute de décision du PO.
- Modèle, contrat, matrice, architecture, sécurité, stories et maquette : aux rôles suivants. Le résultat du gate est dans le compte rendu.
  Rien n'est poussé.

## Sixième passe : quatre écarts avec le modèle

- **Autorisé par** : la session principale, par délégation du PO. Base : `b9dfd177`
- **Avertir au lieu de refuser** : seuil sans décision (FR-014), charges ordinaires de la reprise sans pièce (FR-016), action en justice sans
  pièce (FR-027). Chaque `@negative` garde un vrai refus.
- **À confirmer par le PO** : le motif d'un devis unique, adouci par délégation (FR-036).
- **Question posée au PO** : mettre fin au mandat du syndic en place par une décision « adoptée selon le PV » ou « sans quorum ». Non admis d'ici
  là (FR-004). « Refusé selon le PV » ne prépare aucun titre.
- Seul le PRD change. Rien n'est poussé.

## Septième passe : quatre points du modèle

- **Autorisé par** : la session principale, par délégation du PO. Base : `0b758597`
- **FR-012** : une seule phrase d'avertissement à qui valide des quotités corrigées, sans année, réserve ni montant.
- **FR-012, 014, 030, 036** : assemblée tenue hors de KoproGo. Avertissement pour un budget et un contrat, ligne sous le champ pour le seuil et
  l'acte modificatif. Marque et annonce dans les quatre cas.
- **FR-021, 022, 023** : séance trop proche. Elle s'inscrit, l'avertissement vient avant l'envoi de la convocation.
- **FR-042, 045** : remise complète, explication qui ne se remplace pas, jour de la remise, sorte seule relue ensuite.
- Le PRD ne cite pas SEC-029 : la liste reste dans l'architecture. Rien n'est poussé.

## Huitième passe : aligner le PRD sur le modèle

- **Autorisé par** : la session principale, par délégation du PO. Base : `686ce4b1`
- **FR-032** : note de crédit sans pièce, même avertissement que la facture (A3, C19).
- **FR-033, FR-043** : reste d'un budget porté par le dernier appel (C3), demi-centime d'une vente et de sa note de crédit (C13).
- **FR-020, FR-023** : renvoi à la table des natures, et quotités changées par une autre décision (3.88 § 3).
- **FR-020** : la période du ROI est proche 90 jours avant son premier jour. Décidé par délégation du PO. Le modèle, G0, ne le dit pas encore.
- **FR-021** : observations des occupants, notées à l'ouverture et lues en séance (G21).
- **FR-001** : le critère du numéro d'entreprise existait. Seul « numéro à compléter » est ajouté (B7).
- **FR-035** : l'état simplifié a un test qui en lit les montants (I9, C16). Les lignes B1 à B7, m1, m3 et m5, et le reste de I9, étaient déjà
  réglées par la cinquième passe. Chaque calcul est refait.
- Modèle, contrat, stories, architecture et sécurité ne changent pas. Rien n'est poussé.

## Neuvième passe : trois précisions du modèle et la fiche des données

- **Autorisé par** : la session principale, par délégation du PO. Base : `518247a3`
- **FR-021** : observations des occupants lues par la seule personne qui tient la séance, effacées à terme, hors du PV et de la preuve (G21).
- **FR-023, FR-024** : le PV nomme un vote sans droit sans dire « pour » (G11, G12).
- **FR-008** : sans syndic, la convocation postée dit qui a convoqué et a lu l'adresse (M21).
- **FR-045** : base de chaque sorte, sorte « avertissements », personne qui convoque sans syndic parmi les lecteurs.
- **P-1 à P-6** : ouverts, le PO n'a pas répondu. La section 12 dit ce que chacun bloque : une donnée réelle, pas la conception.
- Le reste ne change pas. Rien n'est poussé.

## Dixième passe : lecteurs du second résultat d'un vote

- **Autorisé par** : la session principale, par délégation du PO. Base : `b306c80c`
- **FR-023, FR-024, section 3 et question 55** : le résultat avec les voix sans droit, et la trace des avertissements de vote de la règle 7, se
  lisent par la seule personne qui tient la séance, jusqu'au PV transmis (G11, G9).
- **FR-045** : ensuite, sa page dit l'acte et le moment, sans la phrase. À confirmer par l'ASBL. Le modèle ne le dit pas encore.
- Modèle, contrat et stories ne changent pas. Rien n'est poussé.

## Onzième passe : fin d'un litige, appel et vérification d'une preuve

- **Autorisé par** : la session principale, par délégation du PO. Base : `b568d5b3`
- **FR-021 et question 61** : trois mois après le dépôt du jugement ou de la fin sans jugement, appel compris, avec les dates du modèle (G21).
- **FR-027** : décision attaquée, appel, fin sans jugement et sa correction (C15, G15). Un jugement déposé ensuite est toujours accepté : choix
  neuf, que le modèle ne dit pas encore.
- **FR-041** : le contenu d'un acte se vérifie dans KoproGo. La signature du troisième amendement de l'ADR 0067 est attendue du PO.
- **FR-045** : le cas se lit encore après le PV transmis (§ 13, règle 7).
- Modèle, contrat et stories ne changent pas. Rien n'est poussé.

## Douzième passe : révocation du syndic, litiges corrigés, observations

- **Autorisé par** : la session principale, par délégation du PO. Base : `6259dc51`
- **FR-004** : une décision « sans quorum » ou « adoptée selon le PV » peut mettre fin au mandat du syndic en place (PO, 2026-12-27) ; les détails
  sont décidés par délégation (T10). FR-006, FR-022, FR-024 et questions 54 et 57 suivent.
- **FR-021 et question 61** : observations effacées au PV transmis, au plus tard quatre mois après l'assemblée (G21).
- **FR-026, FR-027, FR-035** : issue, jugement corrigé, recours, litige corrigé, charges d'avant le jugement (A7, C14, C15, C19).
- **FR-040, FR-043, FR-046, section 3** : ce que la partie adverse et le dossier de vente ne montrent pas (C15).
- **FR-041** : ce que « intacte » prouve, et ce que la preuve dit de la dernière entrée.
- Modèle, contrat et stories ne changent pas. Rien n'est poussé.

## Treizième passe : fin d'un titre de syndic à deux, charge d'un procès

- **Autorisé par** : la session principale, par délégation du PO. Base : `d8ac53d9`
- **FR-004, FR-006, FR-045, FR-046** : toute fin d'un titre de syndic avant son terme se prépare et se confirme à deux, quel que soit le motif (T10).
  Une société syndic qui change de représentant suit la même voie (T8).
- **FR-027, FR-032, FR-040** : une charge peut citer son litige. Elle seule suit le jugement (C14, C15).
- **FR-041** : une preuve rompue donne le rang et la date, à tous ses lecteurs.
- **FR-046** : exception au retrait d'une pièce, pour une pièce faite pour ce litige.
- **pertinence-des-tests.md** : C14 reste un trou, plus étroit.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Quatorzième passe : charge et litige liés, décès ou dissolution du syndic

- **Autorisé par** : la session principale, par délégation du PO. Base : `6a68bded`
- **FR-004** : pièce sans jour dit, le dernier jour est celui de la confirmation (T10).
- **FR-027, FR-032, FR-035** : deux façons de lier une charge à un litige, un seul litige à la fois, exemple d'une charge payée avant (C14, C15, C19).
- **FR-040** : facture d'un procès, et réponse commune pour la pièce privée d'une charge (T9, C15).
- **FR-042, FR-045 et question 51** : représentant parti, décès, dissolution (M3, A5). Un test de FR-045 laissait passer l'effacement du représentant
  parti sans remise : il est accordé à T8.
- **pertinence-des-tests.md** : C14 reste un trou.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.
