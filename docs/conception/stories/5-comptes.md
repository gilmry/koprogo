# Epic 5 : Comptes

Incrément 3. Avant de l'ouvrir : une ACP pilote. La TVA se relit avant l'usage réel des charges : voir le
[README](README.md#avant-de-commencer).

Des tables du PRD servent de données de test : celles de FR-032 pour la dette, celle de FR-034 pour l'égalité,
celles de FR-035 pour la clôture. Une story qui change un montant refait l'égalité : trésorerie et sommes dues font
les deux fonds et les dettes.

### 5.1 : Préparer les budgets et ouvrir les comptes
- **En tant que** syndic, **je veux** proposer deux budgets et lire les comptes, **afin que** l'assemblée vote en
  connaissance.
- **Exigences** : FR-030, FR-035, FR-016, FR-006, SEC-001, SEC-003, SEC-029
- **Points d'API** : `POST /acps/{acp}/budgets`, `GET /acps/{acp}/exercices/{exercice}`
- **Après** : 4.12, 2.9, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : les deux fonds, la banque, qui doit quoi au total ; deux exercices ouverts,
  lequel on regarde et lequel reste à clore ; budget proposé, voté, rejeté ; aucune reprise encore.
- **Critère** : Étant donné la reprise des Tilleuls, quand Bruno ouvre les comptes de 2027, alors 14 975,00 € en
  banque et 25,00 € dus par Nadia font 3 000,00 € de roulement et 12 000,00 € de réserve, et ses deux budgets sont
  joints à l'ordre du jour.
- **Tests** :
  - `@happy` : deux budgets proposés, chacun sur son point, puis votés : chacun montre la décision qui le vote ; les
    comptes s'ouvrent sur la reprise, 15 000,00 € des deux côtés, puis 15 300,00 € avec le chauffagiste ; l'état
    montre à part le roulement permanent, 3 000,00 €, et les frais extraordinaires pas encore terminés.
  - `@negative` : budget inscrit par Nadia (cas 1) ; ligne sans montant (cas 4, `champ_invalide`) ; appel sur un
    budget rejeté par le vote (cas 1, exemple « sans_decision » du contrat) : à chaque fois, c'est refusé, et aucun
    budget, ni appel n'est inscrit.
  - `@edge` : reprise à 3 400,00 € de roulement, dont 3 000,00 € permanents, les deux montants se lisent ; un seul
    budget à l'ordre du jour de l'assemblée ordinaire, la convocation part après avertissement, et l'écran dit
    lequel manque ; entre la fin d'un exercice et sa clôture, deux exercices sont ouverts, l'écran dit dans lequel
    on est et rappelle celui qui reste à clore ; exercice qui ne commence pas le 1er janvier, il dure douze mois à
    partir de la date du ROI.
  - `@security` : un budget seulement proposé ne sert à rien ; Anne lit les comptes si sa délégation lui confie un
    geste des comptes, et plus rien le jour où elle finit ; Nadia lit les totaux, jamais ce que doit un autre ;
    convocation avec un seul budget : au premier envoi, 409 `avertissement_a_lire` (exemple « convocation » du
    contrat) et rien n'est écrit ; au second, avec l'empreinte, la convocation, son annonce et sa trace s'écrivent
    ensemble ; un point ajouté ou retiré entre les deux envois : l'avertissement revient (règle commune : 1.35).
    Défauts à remettre : garder l'état du titre d'Anne en mémoire ; rendre à Nadia le solde de chaque lot ; écrire
    dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : que l'aide chargée d'encoder lise les comptes, et que tout copropriétaire lise le roulement permanent
  et les frais extraordinaires, est gardé par le PO le 2026-12-26. L'exercice commence à la date du ROI (C20) : à
  confirmer par un comptable. La réserve minimum est dans 5.16.

### 5.2 : Inscrire et évaluer un contrat
- **En tant que** syndic, **je veux** inscrire les contrats, **afin de** rattacher les factures et de montrer les
  liens d'intérêt.
- **Exigences** : FR-036, FR-014, FR-046, SEC-002, SEC-029
- **Points d'API** : `POST /acps/{acp}/contrats`, `GET /acps/{acp}/contrats`, `POST /acps/{acp}/contrats/{contrat}/evaluations`
- **Après** : 4.12, 2.6, 3.3, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : contrats, devis, fin, évaluation ; contrat lié au syndic ; contrat remplacé et
  son motif, ou « motif non donné » ; avertissement, puis les mentions lues par tous.
- **Critère** : Étant donné un contrat avec un proche du syndic, quand il ne cite aucune décision, alors un
  avertissement le dit, et si Bruno continue, il s'inscrit et tous lisent « sans accord de l'assemblée ».
- **Tests** :
  - `@happy` : entretien d'un an, lu par Nadia, puis son évaluation jointe à l'assemblée ordinaire ; un seul devis
    avec son cahier des charges, sans motif : inscrit après avertissement, et Nadia lit « motif non donné » ;
    contrat du syndic, avec forfait, suppléments et preuve d'assurance ; contrat fondé sur une décision antérieure,
    annoncé à tous ; seuil fixé par une décision prise dans KoproGo ; contrat mal saisi, remplacé avec sa pièce,
    l'ancien reste lisible.
  - `@negative` : contrat qui cite une décision d'une autre ACP, ou annulée (cas 4) ; contrat inscrit par Paul,
    membre du conseil (cas 1) ; contrat déjà remplacé, remplacé encore (cas 2) ; motif ajouté après coup sur le
    contrat inscrit (cas 2) : un nouveau contrat le remplace ; contrat qui finit avant de commencer (cas 4,
    `champ_invalide`) ; décision d'une assemblée tenue demain (cas 4, `champ_invalide`, exemple « jour_a_venir » du
    contrat) : à chaque fois, c'est refusé et aucun contrat n'est inscrit.
  - `@edge` : un seul devis au-dessus du seuil, sans motif ni cahier des charges : un seul avertissement dit les
    deux, puis Nadia lit « motif non donné » et « sans cahier des charges » ; un seul devis avec son motif et son
    cahier des charges, ou montant égal au seuil, aucun avertissement ; Bruno renonce devant l'avertissement du
    motif : rien n'est inscrit ; fin du contrat le jour de la fin du mandat, aucun, le lendemain, sans décision
    expresse, avertissement ; décision d'une assemblée tenue hors de KoproGo après l'inscription : avertissement,
    marque « assemblée tenue hors de KoproGo » et annonce à tous ; remplacement sans motif, une ligne sous le champ
    et « motif non donné » ; décision d'une assemblée tenue aujourd'hui, hors de KoproGo : acceptée après le même
    avertissement.
  - `@security` : la décision citée est de la même ACP, et non annulée ; une décision datée d'après l'inscription ne
    se montre jamais comme antérieure ; aucun contrat sur décision antérieure sans son annonce ; aucune route ne
    retire « sans accord de l'assemblée », ni « motif non donné », et la trace de l'avertissement ne se modifie, ni
    ne se supprime ; contrat lié au syndic, sans accord, avec un seul devis sans motif : au premier envoi, 409
    `avertissement_a_lire` (exemple « engagement » du contrat) et rien n'est écrit ; au second, avec l'empreinte, le
    contrat et sa trace s'écrivent ensemble ; le montant, ou la décision citée entre les deux envois :
    l'avertissement revient (règle commune : 1.35). Défauts à remettre : chercher la décision citée sans regarder
    l'ACP ; écrire dès le premier envoi ; croire une empreinte sans tout relire ; refuser le devis unique sans
    motif ; laisser ajouter le motif sur le contrat inscrit.
- **Preuves** : `devis_unique_sans_motif_inscrit`, `mention_sans_motif_ne_s_efface_pas`
- **Note** : qu'un devis unique sans motif s'inscrive après avertissement, « motif non donné », est décidé par le PO
  le 2026-12-28 : cela remplace le motif obligatoire de D14. « Sans cahier des charges » est décidé par délégation
  du PO. De même, une charge qui cite un contrat remplacé avertit : cela se prouve en 5.24. Celles déjà validées
  restent.

### 5.3 : Encoder et répartir une charge
- **En tant que** comptable, **je veux** encoder une facture, **afin que** chacun connaisse sa part.
- **Exigences** : FR-031, FR-027, FR-032, SEC-002, SEC-010, SEC-011
- **Points d'API** : `POST /acps/{acp}/charges`, `GET /acps/{acp}/charges`
- **Après** : 5.1, 5.2, 2.6, 4.26
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : encoder une facture, aperçu des parts et de leur calcul ; IBAN jamais payé ;
  facture « sans pièce », et la pièce ajoutée ensuite.
- **Critère** : Étant donné 100,01 € pour 1 000 quotités, alors A1 doit 16,01 €, A2, B1 et B2 16,00 €, C1 et C2 15,00 €,
  G1 et G2 3,00 €, et le total fait 100,01 €.
- **Tests** :
  - `@happy` : charge générale, puis clé « ascenseur » ; chaque part montre son calcul, sa clé, sa pièce et la date
    de la charge ; facture sans pièce, encodée en brouillon et marquée « sans pièce » ; facture sans période du 30
    juin, sa part montre sa seule date, facture de l'année, sa part montre aussi le début et la fin de la période ;
    une charge fondée sur le budget ordinaire ou un contrat régulier est ordinaire, toute autre est extraordinaire,
    et l'écran le dit sans le demander.
  - `@negative` : montant nul ; montant négatif sans charge citée (`champ_invalide`, exemple « note_sans_charge » du
    contrat) ; clé inconnue (cas 4 à chaque fois) ; facture encodée par Nadia (cas 1) : à chaque fois, c'est refusé
    et aucune charge n'est encodée.
  - `@edge` : 0,01 €, tout va au lot A1, les autres à 0,00 € ; 100,07 €, le centime va à G1, 3,01 €, et A1 reste à
    16,01 € ; pièce ajoutée après coup, « sans pièce » disparaît ; restes égaux, l'ordre des lots de l'acte
    départage ; début d'exercice à changer après cette première charge, refusé (`regle_non_respectee`, exemple
    « exercice_commence ») ; deux charges de 1 000,00 €, dont une seule est liée au litige, où Nadia demande, puis
    « fondée » : de celle-ci, A2 porte 0,00 €, A1, B1 et B2 190,48 € chacun, C1 et C2 178,57 €, G1 et G2 35,71 €, et
    A2 garde ses 160,00 € de l'autre ; avant le jugement, ou « fondée en partie », A2 porte 160,00 € de chacune. Au
    hasard : la somme des parts est toujours exacte.
  - `@security` : une part envoyée par l'écran est refusée (cas 4), même celle d'un procès ; « Ascenseurs Dupond »
    au lieu de « Ascenseurs Dupont », avec un autre IBAN, est signalé comme jamais payé ; Nadia ne lit pas l'IBAN du
    fournisseur ; une charge qui cite une pièce de remboursement reçoit le refus d'une pièce inconnue ; Karim,
    comptable externe, cite un litige : refusé (cas 4, `regle_non_respectee`, exemple « litige_inconnu » du
    contrat), aucun brouillon ne naît, et la même facture sans citation est acceptée. Défauts à remettre : ignorer
    le champ inconnu ; ne comparer l'IBAN que si le nom est déjà connu ; ne contrôler la nature de la pièce que pour
    un remboursement ; dispenser la partie adverse de toute charge, liée ou non ; juger la personne, et non le titre
    utilisé.
- **Preuves** : `jamais_paye_est_signale`, `nouveau_fournisseur_signale_aussi`, `meme_entreprise_autre_compte`,
  `somme_des_parts_exacte` ; mutants M-SEC-011-2, M-SEC-011-3, M-SEC-011-4, M-R-C4-1.
- **Note** : montants TVA comprise, à confirmer par un comptable. Qu'une charge soit ordinaire ou extraordinaire
  selon son fondement est décidé par délégation du PO, à confirmer par un comptable. Qui peut citer un litige, et
  les parts quand l'ACP demande, sont en 5.26, un recours en 5.30, lier une charge déjà validée en 5.27. Une note de
  crédit s'encode en 5.20, une facture d'un exercice clos en 5.18. Une charge à cheval sur une vente se prouve en
  6.17, et en 6.19 si son exercice est clos. Encoder n'avertit pas : ce qui manque se lit à la validation, en 5.4 et
  en 5.24.

### 5.4 : Valider ou annuler une charge
- **En tant que** syndic, **je veux** valider une charge, **afin qu'**aucune dépense ne parte sans titre.
- **Exigences** : FR-032, FR-006, SEC-003, SEC-007, SEC-009, SEC-029
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/validation`, `POST /acps/{acp}/charges/{charge}/annulation`
- **Après** : 5.3, 5.2, 1.9, 4.10, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : charge en brouillon, validée, annulée, avec son fondement ; brouillon d'une autre
  personne ; mandat ou décision à son terme ; facture sans fondement, avertissement puis mention.
- **Critère** : Étant donné 4 600,00 € de roulement et une facture de 600,00 €, quand Bruno valide, alors le
  roulement passe à 4 000,00 € et les dettes à 600,00 € ; s'il annule avant de payer, ils reviennent à 4 600,00 € et
  à 0,00 €. L'égalité tient à chaque fois : 17 200,00 €.
- **Tests** :
  - `@happy` : validation par Bruno, qui cite un des cinq fondements : budget, contrat régulier, décision, acte
    conservatoire ou jugement ; par Anne, avec une décision qui l'autorise pour un an, et la charge cite cette
    décision ; annulation, puis nouvelle charge ; Anne annule le brouillon qu'elle a encodé ; Bruno annule un
    brouillon d'Anne ; timbres remboursés à Bruno, marqués « syndic » pour le conseil et le commissaire.
  - `@negative` : charge qui cite un budget ou une décision d'une autre ACP (cas 1) ; décision annulée citée comme
    fondement (cas 4) ; charge déjà annulée (cas 4, `etat_change`) ; charge payée, annulée (cas 2) ; le lendemain du
    terme de sa décision, Anne valide (cas 1) : à chaque fois, c'est refusé, et ni la charge, ni les fonds, ni les
    dettes ne changent.
  - `@edge` : toiture de 8 000,00 € que personne n'a votée, validée après avertissement : elle porte « sans
    fondement », elle est extraordinaire, et le roulement passe de 3 000,00 € à -5 000,00 € ; décision prise
    ensuite, notée à côté, sans changer le calcul ; annulation sans motif, « motif non donné » ; dernier jour du
    mandat, la validation est acceptée ; deux validations en même temps, une seule passe et la dette ne naît qu'une
    fois ; contrat remplacé après la validation, la charge reste telle quelle.
  - `@security` : Anne, sans décision, ne valide pas, n'annule ni une charge validée, ni le brouillon d'une autre
    personne ; une charge validée ne se modifie pas en base ; l'avertissement n'ouvre pas à Anne le pouvoir de
    valider ; facture sans fondement : au premier envoi, 409 `avertissement_a_lire` (exemple « facture » du contrat)
    et rien n'est écrit ; au second, avec l'empreinte, la charge validée et sa trace s'écrivent ensemble ; la
    facture remplacée entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre :
    accepter qu'Anne annule tout brouillon ; retirer le déclencheur de la table des charges ; écrire dès le premier
    envoi ; croire une empreinte sans tout relire.
- **Note** : qu'une charge compte dès sa validation est décidé par délégation du PO, à confirmer par un comptable.
  Des travaux payés par un budget extraordinaire citent ce budget, pas la décision qui le vote. Une charge payée et
  annulée, envoyées ensemble, sont en 5.5. La citation d'un litige, une fois la charge validée, est en 5.26. Les
  autres situations du même avertissement sont en 5.24.

### 5.24 : Valider une facture à relire
- **En tant que** syndic, **je veux** lire ce qui cloche dans une facture avant de la valider, **afin de** décider
  en le sachant.
- **Exigences** : FR-032, FR-031, FR-036, FR-008, SEC-003, SEC-011, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges/{charge}/validation`
- **Après** : 5.4, 2.10
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : une seule liste de ce qui est à relire, la plus grave d'abord ; lien vers la
  dette de la reprise ; dépassement du budget, puis une simple ligne aux factures suivantes ; « sans pièce ».
- **Critère** : Étant donné un budget de 12 000,00 €, quand Bruno valide la facture qui porte le total à
  12 600,00 €, alors un avertissement dit 600,00 € de trop, et si Bruno continue, elle est validée avec sa trace.
- **Tests** :
  - `@happy` : facture sans pièce, validée « sans pièce » ; contrat de Bruno, forfait et supplément « assemblée de
    plus » à 150,00 € : aucun avertissement ; prestation « suivi de chantier » à 90,00 €, absente du contrat :
    avertissement, puis elle est validée.
  - `@negative` : Anne, sans décision, valide une facture à relire (cas 1), avec ou sans empreinte ; Bruno, le
    lendemain de son dernier jour (cas 1, exemple « mandat_echu » du contrat) : à chaque fois, le refus seul, sans
    aucune situation, et rien n'est validé.
  - `@edge` : 12 000,00 € de charges sur ce budget, aucun avertissement, un centime de plus, il dit 0,01 € ; facture
    suivante sur le même budget, une ligne met le dépassement à jour, sans avertissement ; facture déjà dans les
    dettes de la reprise, l'écran montre cette dette ; contrat remplacé, la charge qui le cite avertit ; facture
    sans fondement, sans pièce et vers un compte jamais payé : un seul avertissement dit les trois ; la pièce
    s'ajoute ensuite et « sans pièce » disparaît, la trace reste.
  - `@security` : « Ascenseurs Dupond » au lieu de « Ascenseurs Dupont » : le compte jamais payé est dit dans le
    même avertissement que le budget dépassé ; la phrase ne contient ni IBAN, ni nom saisi ; facture qui dépasse le
    budget : au premier envoi, 409 `avertissement_a_lire` (exemple « facture » du contrat) et rien n'est écrit ; au
    second, avec l'empreinte, la charge validée et sa trace s'écrivent ensemble ; une autre facture validée sur ce
    budget entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : compter les
    seules charges payées dans le budget ; taire le compte quand le budget est dépassé ; écrire dès le premier
    envoi ; croire une empreinte sans tout relire.
- **Preuves** : `depassement_dit_au_centime`, `compte_dit_avec_le_reste`.
- **Note** : décidé par délégation du PO. La charge « sans fondement » est en 5.4, la note de crédit sans pièce en
  5.20.

### 5.20 : Encoder une note de crédit
- **En tant que** comptable, **je veux** encoder une note de crédit, **afin que** chacun retrouve sa part.
- **Exigences** : FR-031, FR-032, SEC-002, SEC-007, SEC-009, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges` et sa validation
- **Après** : 5.4, 5.24, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : note de crédit depuis la charge qu'elle corrige, ce qui reste à créditer ; note
  trop grande ; note « sans pièce ».
- **Critère** : Étant donné une charge de 100,01 €, quand Anne encode une note de -100,01 € qui la cite, alors les
  parts sont les mêmes, avec le signe inversé, et la note garde la clé, la date et la période de la charge.
- **Tests** :
  - `@happy` : note de 50,00 € validée par Bruno : le roulement monte de 50,00 € et les dettes baissent de 50,00 €.
  - `@negative` : note sans charge citée (cas 4, `champ_invalide`, exemple « note_sans_charge » du contrat) ; note
    de 100,02 € sur une charge de 100,01 € ; seconde note qui fait dépasser ce montant (cas 4,
    `regle_non_respectee`, exemple « note_trop_grande ») : à chaque fois, c'est refusé, aucune note n'est encodée et
    ni les fonds, ni les dettes ne changent.
  - `@edge` : note sans pièce : elle s'encode, sa validation avertit, puis elle porte « sans pièce » jusqu'au dépôt
    de la pièce ; deux notes qui font juste 100,01 €, acceptées ; deux notes envoyées ensemble, trop grandes à elles
    deux : une seule passe ; note de 50,00 € sur une charge payée par la réserve : la réserve monte de 50,00 € et
    aucun solde ne change.
  - `@security` : une note ne cite pas la charge d'une autre ACP, et la réponse est celle d'une charge inconnue ;
    une clé, une date ou une part envoyées avec la note sont refusées ; Anne, sans décision, ne valide pas la note ;
    note de crédit de -50,00 € sans pièce : au premier envoi, 409 `avertissement_a_lire` (exemple « facture » du
    contrat) et rien n'est écrit ; au second, avec l'empreinte, la note validée « sans pièce » et sa trace
    s'écrivent ensemble ; une autre note validée sur la même charge entre les deux envois : l'avertissement revient
    (règle commune : 1.35). Défauts à remettre : comparer chaque note seule à la charge ; lire les notes déjà
    inscrites avant de prendre le verrou de l'ACP ; chercher la charge citée sans regarder l'ACP ; répartir entre
    les lots une note sur la réserve ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `notes_jamais_au_dela_de_la_charge`, `note_sur_la_reserve`, `note_sans_piece_avertit` ; mutants
  M-R-C19-2, M-FR-032-2.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. La note sur un exercice clos est en 5.18,
  celle d'un lot vendu en 6.25.

### 5.5 : Préparer et constater un paiement
- **En tant que** syndic, **je veux** préparer un virement, **afin de** payer depuis le bon compte.
- **Exigences** : FR-032, FR-016, FR-026, SEC-003, SEC-009, SEC-011
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/paiement`
- **Après** : 5.4, 2.6, 2.9, 4.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : virement préparé, payé ; IBAN changé, et quoi faire ; charge payée, qui ne
  s'annule plus.
- **Critère** : Étant donné la facture validée de 600,00 €, quand Bruno constate son paiement, alors la trésorerie
  passe de 17 200,00 € à 16 600,00 €, la dette s'éteint, et ni le roulement, ni la réserve ne bougent.
- **Tests** :
  - `@happy` : virement préparé avec l'IBAN validé, paiement constaté ; les 300,00 € du chauffagiste payés sans créer de
    charge : la trésorerie passe de 15 275,00 € à 14 975,00 €, les fonds ne bougent pas et personne ne reçoit de part.
  - `@negative` : dépense de réserve payée par le roulement (cas 5) ; charge non validée (cas 4) ; charge ou dette
    de reprise déjà payée (cas 4) ; annulation d'une charge payée (cas 2, `regle_non_respectee`, exemple
    « deja_payee » du contrat), le refus dit d'encoder la note de crédit du fournisseur, avec sa pièce : à chaque
    fois, c'est refusé, et ni la trésorerie, ni les dettes ne changent.
  - `@edge` : IBAN du fournisseur changé depuis la validation, refusé (cas 5, exemple « autre_iban » du contrat) :
    on annule la charge et on en encode une nouvelle ; paiement constaté à une date passée, il porte cette date ;
    deux paiements en même temps de la même charge, puis de la même dette, un seul passe ; charge payée et charge
    annulée, à deux connexions, dans les deux ordres : le paiement d'abord, l'annulation est refusée
    (« deja_payee »), l'annulation d'abord, le paiement est refusé (409 `etat_change`) et la trésorerie ne bouge
    pas ; reprise corrigée après ce paiement, la dette payée le reste.
  - `@security` : une dette de reprise ne se paie ni sur un autre IBAN que celui de sa ligne, ni sans le pouvoir de
    payer ; sans syndic, rien ne se paie ; une décision annulée ne permet plus aucun paiement ; avant la validation,
    l'IBAN changé ou jamais payé est signalé. Défauts à remettre : comparer l'IBAN des charges et pas celui des
    dettes de reprise ; reprendre un fournisseur connu avec une lettre de plus et un autre IBAN ; lire l'état de la
    charge, ou de la dette, avant le verrou de l'ACP.
- **Preuves** : `paiement_vers_le_compte_de_la_charge`, `payer_ne_touche_aucun_fonds` ; mutants M-SEC-011-1,
  M-FR-032-1.
- **Note** : payer une dette de reprise sans charge, et corriger une charge payée par une note de crédit, sont
  décidés par délégation du PO, à confirmer par un comptable. Le paiement après la clôture se prouve en 5.9.

### 5.6 : Appeler les fonds
- **En tant que** syndic, **je veux** envoyer à chacun sa part, **afin de** financer le budget voté.
- **Exigences** : FR-033, FR-013, FR-012, FR-046, FR-050, SEC-001, SEC-003, SEC-018, SEC-019, SEC-029
- **Points d'API** : `POST /acps/{acp}/appels`, `GET /acps/{acp}/appels`
- **Après** : 5.1, 5.3, 2.6, 2.11, 3.3, 4.10, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : préparer un appel, aperçu par lot ; mois déjà appelé ; avertissement avant
  l'envoi. `/acp/:id/ma-part` : l'appel reçu, son calcul, où payer.
- **Critère** : Quand Bruno appelle le trimestre, alors Nadia lit 504,00 €, dont 24,00 € pour la réserve, et le calcul :
  (12 000,00 € + 600,00 €) × 3 / 12 × 160 / 1 000.
- **Tests** :
  - `@happy` : appel d'avril à juin ; Nadia lit le compte de roulement, l'ACP comme bénéficiaire, la date où ce compte a
    été inscrit, une communication propre à cet appel et à son lot, et le reste dû.
  - `@negative` : aucun compte inscrit pour l'ACP (cas 4) ; mois déjà appelé (cas 4, exemple « mois_deja_appeles »
    du contrat) ; période qui déborde de l'exercice (cas 4) ; appel envoyé par Nadia (cas 1) : à chaque fois, c'est
    refusé et aucun appel ne part.
  - `@edge` : quatre trimestres font l'année au centime : avec un budget de 12 000,01 € et 600,00 € de réserve, les
    quatre appels font ensemble 12 000,01 € de roulement et 600,00 € de réserve, ni plus ni moins ; les trois
    premiers appellent 3 000,00 €, le quatrième 3 000,01 €, et A1 y a 480,01 €, A2 480,00 €, chacun avec 24,00 € de
    réserve en plus ; juillet à septembre appelé en dernier, c'est cet appel qui fait 3 000,01 € ; décision votée
    qui change les quotités, acte pas encore inscrit : l'avertissement se rend (`avertissement_a_lire`, exemple
    « appel_avant_l_acte » du contrat), puis l'appel part sur l'acte inscrit, avec sa trace ; C2 sans mandataire, un
    seul appel de 472,50 €, au nom d'Ève, première inscrite ; Marc désigné, le suivant est au nom de Marc ;
    usufruit, un seul appel, et chaque titulaire est averti et le lit ; appel envoyé pendant les sept jours d'un
    nouveau compte, il porte l'ancien, et le garde même si l'ACP en change ; deux appels du même mois en même temps,
    un seul passe ; après ce premier appel, début d'exercice à changer, refusé (`regle_non_respectee`, exemple
    « exercice_commence ») ; lot retiré par une correction de l'acte alors qu'il a été appelé, refusé (exemple
    « lot_deja_appele ») ; mandataire de C2 jamais titulaire, l'appel est à son nom, et chaque titulaire de C2 lit
    ce nom ; désignation finie, l'appel suivant est au premier titulaire inscrit, ou au seul titulaire ; lots
    d'essai déjà changés de mains : Ève a vendu sa part à Lin, ou l'a rachetée ensuite, l'appel est à Marc, resté
    titulaire ; Lin et Ida inscrits le même jour, nommés Lin puis Ida, il est à Lin.
  - `@security` : Nadia ne voit pas l'appel d'Omar ; elle lit le compte de l'ACP, jamais l'IBAN d'un fournisseur ;
    Marc lit l'appel de C2 au nom d'Ève, mais rien de l'autre lot d'Ève, ni son adresse, ni son courriel, ni son
    compte bancaire ; un lot d'essai qui a changé de mains, chaque côté lit ses seuls appels ; Karim, sans décision,
    n'appelle pas ; après un retrait de son second facteur, Bruno n'appelle pas avec son seul mot de passe ; aucun
    appel ne part sans annonce, ni sans la date du compte ; pendant la recherche d'un effacement (3.13), un appel
    est demandé : aucune ligne. Défauts à remettre : lire selon la personne nommée sur l'appel ; étendre la lecture
    à tous les lots du cotitulaire ; lire selon le lot seul après une vente ; se servir du nouveau compte le sixième
    jour ; composer l'appel sans `compte_inscrit_le` ; adresser l'appel à une désignation finie ; une politique du
    nom au titre seul ; trier les titulaires par nom ; ouvrir les appels à la portée de cette recherche.
- **Preuves** : `appel_dit_l_age_du_compte`, `mois_appele_une_seule_fois`, `quatre_trimestres_font_l_annee` ;
  mutants M-SEC-019-4, M-R-C3-1.
- **Note** : l'appel unique par lot est décidé par délégation du PO, à confirmer par un juriste : il dit à qui
  l'appel s'adresse, pas qui doit la somme. Que chaque titulaire du lot le lise est gardé par le PO le 2026-12-26, à
  confirmer par un juriste. Le renvoi sur un nouveau compte est dans 5.13. À la confirmation d'une vente, un appel
  parti trop tard passe à l'acheteur, si son exercice est encore ouvert : cela se prouve en 6.11, et en 6.19 après
  une clôture. La désignation finie vient ici de données d'essai : sa fin se prouve en 6.30. L'ordre des titulaires
  se rejoue après de vrais actes en 6.31. Un budget pas encore voté, et un lot sans titulaire, sont en 5.25. Que le
  dernier appel porte le reste du budget est décidé par délégation du PO, à confirmer par un comptable.

### 5.25 : Appeler sans attendre
- **En tant que** syndic, **je veux** appeler les fonds même si un vote ou un titulaire manque, **afin que** l'ACP
  puisse payer.
- **Exigences** : FR-033, FR-024, FR-035, FR-046, SEC-001, SEC-009, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/appels`
- **Après** : 5.6, 4.20
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : ce qui manque, dit avant l'envoi ; part « à appeler » d'un lot sans titulaire,
  puis appelée. `/acp/:id/ma-part` : « budget non voté » sur l'appel reçu.
- **Critère** : Étant donné C2 sans titulaire et un trimestre de 3 150,00 €, quand Bruno continue après
  l'avertissement qui nomme C2, alors 2 677,50 € partent et 472,50 € restent « à appeler », ni dus, ni comptés dans
  un solde.
- **Tests** :
  - `@happy` : budget de 12 000,00 € pas encore voté : après avertissement, l'appel d'A2 part pour 480,00 € hors
    réserve et porte « budget non voté » ; aux Bornes, travaux de 10 000,00 € « adopté selon le PV » : le PV signé
    déposé, l'appel part, dont 100,00 € pour L11.
  - `@negative` : mêmes travaux appelés avant le dépôt du PV, le calcul disant « refusé » (cas 1) ; décision
    « refusé selon le PV » (cas 1, exemple « refuse_selon_le_pv » du contrat) : à chaque fois, c'est refusé et aucun
    appel ne part.
  - `@edge` : C2 reçoit un titulaire, ses 472,50 € s'appellent à la date de cet envoi, une seule fois, même demandés
    deux fois ensemble ; budget non voté et lot sans titulaire, un seul avertissement dit les deux ; budget voté
    ensuite à 11 400,00 €, la clôture rend 24,00 € à A2.
  - `@security` : la part « à appeler » se lit par qui tient ou contrôle les comptes, et par aucun autre
    copropriétaire ; budget non voté et lot sans titulaire : au premier envoi, 409 `avertissement_a_lire` (exemple
    « appel_avant_l_acte » du contrat) et rien n'est écrit ; au second, avec l'empreinte, les appels, leurs annonces
    et sa trace s'écrivent ensemble ; le budget voté, ou un titulaire inscrit entre les deux envois :
    l'avertissement revient (règle commune : 1.35). Défauts à remettre : répartir la part de C2 entre les autres
    lots ; la compter comme due ; taire « budget non voté » sur l'appel ; écrire dès le premier envoi ; croire une
    empreinte sans tout relire.
- **Preuves** : `part_a_appeler_hors_des_soldes`, `budget_non_vote_se_lit_sur_l_appel`.
- **Note** : décidé par délégation du PO. L'avertissement qui attend l'acte modificatif est en 5.6.

### 5.7 : Constater les paiements reçus
- **En tant que** comptable, **je veux** inscrire un paiement reçu, **afin que** les soldes soient à jour.
- **Exigences** : FR-034, SEC-001, SEC-007
- **Points d'API** : `POST /acps/{acp}/encaissements`
- **Après** : 5.6
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : inscrire un paiement, partiel, exact, trop-perçu ; même paiement déjà inscrit,
  signalé. `/acp/:id/ma-part` : « dû par les lots, avoirs déduits », et mon solde.
- **Critère** : Étant donné Paul qui paie 600,00 € pour un appel de 504,00 €, alors son avoir est de 96,00 €, et l'appel
  suivant de 504,00 € ne laisse que 408,00 € à payer.
- **Tests** :
  - `@happy` : paiement exact, avec la communication de l'appel ; paiement partiel, le reste est exact.
  - `@negative` : montant nul ; date à venir ; lot inconnu (cas 4) : à chaque fois, c'est refusé et aucun solde ne
    change.
  - `@edge` : même lot, même date et même montant deux fois, le second est accepté et signalé ; dans un même appel,
    le roulement s'éteint avant la réserve : Nadia doit 25,00 € au départ, puis 480,00 € de roulement et 24,00 € de
    réserve, et paie 504,00 € ; le départ est éteint, il reste 1,00 € de roulement et 24,00 € de réserve ; reprise
    inscrite avec une date d'après ce paiement, refusée (`regle_non_respectee`, exemple « apres_un_mouvement » du
    contrat), au jour même, acceptée ; paiement du 5 janvier 2028 sur un appel de 2027, il va à l'exercice 2028 et
    l'appel reste sur 2027 ; paiement pour C2 sans titulaire dit, il est au nom d'Ève, comme l'appel.
  - `@security` : un encaissement ne se modifie pas en base ; Anne, si sa délégation ne porte pas l'encodage,
    n'encode pas ; Nadia ne lit pas ce qu'a payé Paul ; Marc lit les paiements de C2, et aucun de l'autre lot
    d'Ève ; Nadia lit le total dû par les lots, avoirs déduits, et son solde, ni un autre solde, ni le nombre de
    lots en dette. Défauts à remettre : laisser changer la ligne en base ; lire selon la personne nommée sur le
    paiement ; étendre la lecture à tous les lots du cotitulaire ; rendre le détail par lot ; éteindre l'appel le
    plus récent d'abord ; éteindre la réserve avant le roulement.
- **Preuves** : `plus_ancienne_dette_d_abord`, `roulement_avant_reserve` ; mutants M-FR-034-1, M-FR-034-2.
- **Note** : l'ordre des dettes et l'exercice de chaque mouvement sont décidés par délégation du PO, à confirmer par
  un comptable. Que chaque titulaire d'un lot lise ses paiements est gardé par le PO le 2026-12-26. Choisir la dette
  que l'on paie est en 5.23. Un paiement mal attribué se corrige en 5.19. Le total est gardé aussi. L'argent sans
  lot est en 5.21, le remboursement d'un avoir en 5.14. Le paiement qui arrive après une clôture est en 5.9, celui
  d'un lot vendu en 6.11.

### 5.19 : Corriger un paiement mal attribué
- **En tant que** comptable, **je veux** contre-passer un paiement inscrit au mauvais nom, **afin que** le bon solde
  bouge et que la personne le sache.
- **Exigences** : FR-034, FR-046, SEC-001, SEC-007, SEC-009, SEC-020, SEC-027
- **Points d'API** : `POST /acps/{acp}/encaissements/{encaissement}/annulation`
- **Après** : 5.7, 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : contre-passer, puis réinscrire, les deux lignes visibles ; l'annulation cite le
  paiement d'origine et son motif, ou « motif non donné ». `/acp/:id` : l'annonce à la personne.
- **Critère** : Étant donné un paiement inscrit à Nadia au lieu de Paul, quand Karim le contre-passe et l'inscrit au
  nom de Paul, alors les deux lignes restent visibles, et Nadia est prévenue.
- **Tests** :
  - `@happy` : paiement contre-passé, puis réinscrit au bon lot ; l'annonce est dans KoproGo, et son courriel ne dit
    pas le montant.
  - `@negative` : paiement déjà contre-passé (cas 4) ; paiement inconnu (cas 1) ; motif trop long (cas 4,
    `champ_invalide`) : à chaque fois, c'est refusé, aucun solde ne change et personne n'est prévenu.
  - `@edge` : sans motif, « motif non donné » ; l'ordre des dettes éteintes se refait ; dette choisie avec le
    premier paiement, elle se choisit de nouveau en réinscrivant (5.23) ; deux contre-passations du même paiement, à
    deux connexions, une seule passe ; personne sans courriel, l'annonce est à poster ; un payeur sans fiche, un
    assureur par exemple, n'est pas prévenu ; Ève et Marc, titulaires de C2, la personne nommée sur le paiement est
    prévenue.
  - `@security` : ni Lin, ni Ida n'en sont prévenues ; le paiement d'une autre ACP répond comme un paiement
    inconnu ; l'annonce échoue, alors rien n'est contre-passé ; Anne, si sa délégation ne porte pas l'encodage, ne
    contre-passe rien. Défauts à remettre : corriger la ligne au lieu d'ajouter le mouvement contraire ; écrire le
    montant dans le courriel ; annoncer à toute l'ACP ; écrire l'annonce après la transaction ; lire l'état du
    paiement avant le verrou de l'ACP.
- **Note** : décidé par délégation du PO. La personne qui n'a plus de lot est prévenue aussi : cela se prouve en
  6.11.

### 5.8 : Comprendre ma part
- **En tant que** copropriétaire, **je veux** mon décompte expliqué, **afin de** le vérifier à la main.
- **Exigences** : FR-031, FR-033, FR-034, FR-013, SEC-001
- **Points d'API** : `GET /acps/{acp}/ma-part`
- **Après** : 5.7, 5.4
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : solde, appels, paiements, parts de charge et leur calcul ; plusieurs lots ;
  indivision ; avoir ; aucune ligne encore.
- **Critère** : Quand Nadia ouvre sa part, alors chaque ligne montre la charge, sa date, sa période si elle en a
  une, la clé, le calcul et la pièce, et chaque appel dit ce qui en reste dû, dont la part de réserve.
- **Tests** :
  - `@happy` : décompte de Nadia, refait à la main : départ, plus payé, moins appelé.
  - `@negative` : Karim, comptable externe, sans lot (cas 1) : 403 `titre_insuffisant` ; personne sans titre dans
    l'ACP (cas 1) : 404 `introuvable`, comme pour une ACP inconnue ; à chaque fois, c'est refusé, aucun montant ne
    sort et rien ne change.
  - `@edge` : Bruno, deux lots, un avoir sur l'un et une dette sur l'autre, aucune compensation automatique ; Ève et
    Marc lisent les mêmes appels, les mêmes paiements et le même solde pour C2 ; charge annulée, visible avec sa
    correction ; ACP sans aucune charge, le décompte montre le solde de départ et rien d'autre.
  - `@security` : jamais la part d'un autre ; Marc ne lit ni appel, ni paiement, ni solde de l'autre lot d'Ève ; un
    lot d'essai qui a changé de mains, chaque côté lit son seul décompte ; Paul, sous son titre de conseil,
    n'obtient pas la sienne ; l'IBAN d'un fournisseur n'y est pas ; le mouvement d'un autre lot ne porte ni `piece`,
    ni `piece_reservee`, ni `autre_compte`. Défauts à remettre : prendre la personne dans l'adresse, pas dans la
    session ; lire selon la personne nommée ; lire selon le lot seul après une vente ; ne retirer que le lot.
- **Note** : l'absence de compensation entre deux lots est à confirmer par un comptable. La lecture par chaque
  titulaire d'un lot est gardée par le PO le 2026-12-26. Un avoir rendu vient ici de données d'essai : le vrai geste
  est en 5.14. L'écart d'un exercice clos s'ajoute au décompte en 5.9, celui des travaux en 5.15. Le décompte de
  l'ancien copropriétaire est dans 6.11, et l'exercice clos avec le jour où commence le partage dans 6.19.

### 5.9 : Rendre les comptes
- **En tant que** commissaire aux comptes, **je veux** un état simplifié complet, **afin de** contrôler avant
  l'assemblée.
- **Exigences** : FR-035, FR-034, FR-040, SEC-001, SEC-007, SEC-009, SEC-014, SEC-022, SEC-029
- **Points d'API** : `POST /acps/{acp}/exercices/{exercice}/rapports`, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 5.5, 5.8, 5.10, 5.12, 5.13, 5.14, 5.20, 5.21, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : rapport du commissaire, clôture, la liste de ce qui attend, dite avant de
  continuer ; ce qui la refuse : ordre, situation de départ absente, décision absente ; année close ; export.
- **Critère** : Étant donné 12 000,00 € appelés hors réserve et 11 000,00 € de charges validées, dont 600,00 €
  impayés, quand l'exercice approuvé se ferme, alors 1 000,00 € sont rendus aux lots, jamais 1 600,00 € : le
  roulement passe de 4 000,00 € à 3 000,00 €, la réserve reste à 12 600,00 € et la dette de 600,00 € reste due.
- **Tests** :
  - `@happy` : l'état, quand Paul a payé ses 600,00 € en espèces : 600,00 € en espèces et 15 378,99 € en compte,
    soit 15 978,99 € de trésorerie ; 5 899,99 € de roulement et 12 150,00 € de réserve ; 2 167,00 € dus par les lots
    et 96,00 € d'avoir pour Paul ; aucune dette ; Lin lit chacun de ces montants ; rapport du commissaire, lu avec
    les comptes : qui, quand, quel avis ; exercice approuvé puis fermé, tout payé ; Nadia lit son écart et son
    calcul dans sa part, le jour de la clôture et pas avant ; export en CSV et en JSON, chaque mouvement dit son
    origine : lot, charge, appel, nature, fondement.
  - `@negative` : clôture sans la décision qui approuve les comptes (cas 1) ; clôture faite par Karim (cas 1) ;
    clôture de 2028 avant celle de 2027 (cas 4, `regle_non_respectee`, exemple « dans_l_ordre » du contrat) ; ACP
    sans reprise inscrite, le refus dit d'inscrire la reprise, même à zéro (cas 4, `regle_non_respectee`, exemple
    « reprise_absente ») : à chaque fois, c'est refusé et l'exercice reste ouvert, avec les mêmes fonds et les mêmes
    soldes.
  - `@edge` : facture encore en brouillon : après avertissement, 2027 se clôt, et elle va à 2028 quand Bruno la
    valide ; 12 000,00 € de charges, l'écart est nul et le roulement ne bouge pas ; 12 500,00 €, A2 doit 80,00 € ;
    facture de 600,00 € payée le 20 mars 2028, après la clôture, le paiement va à l'exercice 2028 et ne change ni un
    fonds, ni un solde ; la même payée le 10 janvier, avant la clôture, même dernier état ; facture de décembre 2027
    encodée après la clôture, elle est sur 2028 ; vingt lots atteints en cours d'exercice, il se termine en régime
    simplifié et aucun autre ne s'ouvre ; clôture et validation d'une charge envoyées ensemble, l'une passe après
    l'autre et aucune charge ne se perd. À toute date, l'égalité tient ; reprise inscrite à zéro après ce refus, la
    même clôture passe.
  - `@security` : conseil et commissaire lisent tout et n'écrivent que leur rapport ; le syndic n'en dépose pas ;
    Marc lit l'écart de C2, pas celui de l'autre lot d'Ève ; un fournisseur nommé `=1+1` ne devient pas une formule
    dans le CSV ; l'export ne contient pas l'IBAN d'un copropriétaire remboursé ; Lin et Karim lisent d'un avoir
    rendu sur un autre compte le montant, la date, le libellé, que la demande a été confirmée le 3 mai et, à la
    place de sa pièce, « Cette pièce est privée. Votre titre ne l'ouvre pas. » ; de même des 529,00 € rendus à Ida
    sur le compte d'où l'argent est venu ; l'export ne contient ni IBAN, ni pièce de remboursement ; facture en
    brouillon : au premier envoi, 409 `avertissement_a_lire` (exemple « cloture » du contrat) et rien n'est écrit ;
    au second, avec l'empreinte, la clôture, les écarts et sa trace s'écrivent ensemble ; un second brouillon encodé
    entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : écrire les cellules
    sans les neutraliser ; ouvrir le dépôt d'un rapport au syndic ; lire les charges ou la reprise avant de prendre
    le verrou de l'ACP ; rendre l'écart de chaque lot à tout copropriétaire ; exporter toutes les pièces des
    comptes ; écrire dès le premier envoi ; croire une empreinte sans tout relire ; oublier une ligne de l'état.
- **Preuves** : `cellule_neutralisee`, `ecart_sur_les_charges_validees`, `exercices_clos_dans_l_ordre` ; mutants
  M-SEC-022-1, M-R-C19-1, M-R-C20-1.
- **Note** : l'écart à la clôture, et clore avec un impayé, sont décidés par délégation du PO, à confirmer par un
  comptable. Les travaux terminés sont dans 5.15. La première clôture après une reprise, et la reprise qui ne change
  plus ensuite, sont dans 5.17. Une note ou une facture d'un exercice clos est en 5.18. Le lien entre une charge et
  un litige, caché dans les comptes et l'export, est en 5.29. Contrôler un avoir rendu sans ouvrir sa pièce est
  décidé par délégation du PO, à confirmer par un comptable. Une vente ou une correction qui attend s'ajoute à la
  même liste : 6.18. L'écart du vendeur et de l'acheteur est dans 6.17, la clôture avec une vente en attente dans
  6.18.

### 5.10 : Repartir des soldes repris
- **En tant que** copropriétaire, **je veux** voir mon solde de départ, **afin de** le contester s'il est faux.
- **Exigences** : FR-016, FR-034, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, ceux de 2.8, 5.1 et 5.8
- **Après** : 5.8, 2.9
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/acp/:id/ma-part` : solde de départ et sa pièce, ancien et nouveau après une correction ; départ à
  zéro.
- **Critère** : Étant donné 25,00 € dus par Nadia au départ et un appel de 504,00 €, quand Nadia paie 504,00 €, alors
  les 25,00 € s'éteignent d'abord, et il reste 25,00 € : 1,00 € de roulement et 24,00 € de réserve.
- **Tests** :
  - `@happy` : solde de Nadia repris, avec sa pièce, puis premier appel et ce paiement.
  - `@negative` : mouvement daté d'avant la reprise (cas 4, exemple « avant_la_reprise » du contrat) : c'est refusé
    et aucun solde ne change.
  - `@edge` : solde de départ nul, rien ne s'éteint avant le premier appel ; ACP neuve, reprise à zéro, le décompte
    le dit ; avoir au départ, il s'impute sur le premier appel ; solde corrigé par une nouvelle reprise, l'ancien
    reste visible à côté.
  - `@security` : Nadia lit les dettes reprises de l'ACP sans l'IBAN des créanciers, et jamais le solde de départ
    d'Omar. Défaut à remettre : rendre la ligne de dette entière à tous.

### 5.11 : Montrer que l'ACP compte
- **En tant que** PO, **je veux** voir le flux 4 en entier, **afin de** juger l'incrément 3.
- **Exigences** : FR-016, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 5.15, 5.16, 5.17, 5.18, 5.19, 5.22, 5.23, 5.24, 5.25, 5.28, 5.29
- **Couches** : écran, tests · **Taille** : M
- **Écran** : ceux de l'epic 5, enchaînés, à 360 px de large.
- **Critère** : Quand Anne encode et que Bruno valide et appelle, alors la part de Nadia tombe juste au centime.
- **Tests** :
  - `@happy` : les parcours 4, 9 et 10 de [parcours.json](../parcours.json), avec un compte par rôle ; les quatre
    lignes de la table de FR-034 se retrouvent à l'écran ; la chaîne de preuve se vérifie après l'exercice complet ;
    le flux 4 est filmé.
  - `@negative` : Bruno change le montant d'une charge validée (cas 2) : c'est refusé et elle reste telle quelle ;
    il l'annule, et la correction est visible de tous les titres concernés.
  - `@edge` : cinq ans de comptes ajoutés à la base de `mesure`, 95 % des lectures sous 300 ms et aucune réponse
    au-dessus de 1 000 000 octets ; écran de 360 px, le décompte se lit en entier ; l'attente sous le verrou de
    l'ACP est mesurée et notée, avec une clôture, une validation et un paiement envoyés ensemble.
  - `@security` : Omar cherche la part de Nadia par chaque page et chaque route des comptes, et ne trouve rien.
    Défauts à remettre : retirer la politique de lignes de la table des appels ; rendre tous les exercices quand un
    seul est demandé.
- **Preuves** : `un_seul_exercice` ; mutant M-FR-035-1.
- **Attention** : le décompte est dans le groupe B. Un syndic professionnel ou un comptable du pilote le relit avant son
  usage réel. L'incrément se ferme sans attendre cette relecture.

### 5.12 : Reprendre un budget déjà voté
- **En tant que** syndic, **je veux** inscrire le budget voté avant l'arrivée de l'ACP, **afin d'**appeler sans attendre
  une assemblée.
- **Exigences** : FR-030, FR-046, SEC-007, SEC-027, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/budgets`
- **Après** : 5.1, 3.3, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : budget « décision antérieure », son PV ; « assemblée tenue hors de KoproGo »,
  avertissement puis marque ; remplacé et pourquoi ; remplacement refusé après un appel.
- **Critère** : Quand Bruno inscrit le budget 2027 avec son PV, alors il est voté aussitôt, affiché « décision
  antérieure », et tous les copropriétaires en sont prévenus.
- **Tests** :
  - `@happy` : budget antérieur ordinaire, puis extraordinaire ; il permet d'appeler ; budget mal recopié, remplacé
    avant tout appel, avec le même PV : tous sont prévenus de nouveau ; budget voté par une assemblée tenue hors de
    KoproGo après l'inscription : après avertissement, il s'inscrit, marqué et annoncé à tous.
  - `@negative` : sans PV (cas 4) ; avec un point et une décision antérieure à la fois (cas 4) ; budget voté dans
    KoproGo remplacé de cette façon (cas 2, `regle_non_respectee`, exemple « vote_dans_koprogo » du contrat) ;
    budget inscrit par Nadia (cas 1) ; assemblée datée de demain (cas 4, `champ_invalide`, exemple « jour_a_venir »
    du contrat) : à chaque fois, c'est refusé, aucun budget n'est inscrit et personne n'est prévenu.
  - `@edge` : PV de la veille de l'inscription, aucun avertissement ; remplacement sans motif, « motif non donné » ;
    même PV pour les deux budgets, deux annonces ; le budget remplacé reste lisible et ne sert plus ; assemblée
    tenue aujourd'hui, hors de KoproGo : acceptée après l'avertissement.
  - `@security` : une décision datée d'après l'inscription porte « assemblée tenue hors de KoproGo », jamais
    « décision antérieure », et n'ouvre ni délégation, ni pouvoir de valider, de payer ou d'appeler ; le PV est
    lisible de tous ; si l'annonce ne peut pas s'écrire, le budget n'est pas inscrit ; Karim, comptable externe, ne
    remplace pas un budget ; le remplacement échoue si son annonce ne peut pas s'écrire ; assemblée tenue hors de
    KoproGo après l'inscription : au premier envoi, 409 `avertissement_a_lire` (exemple « engagement » du contrat)
    et rien n'est écrit ; au second, avec l'empreinte, le budget, son annonce et sa trace s'écrivent ensemble ; le
    jour de l'assemblée entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre :
    écrire l'annonce après le budget, hors de sa transaction ; remplacer sans prévenir ; écrire dès le premier
    envoi ; croire une empreinte sans tout relire.
- **Note** : décidé par délégation du PO. Après le premier appel, le remplacement est refusé, et l'appel suivant un
  remplacement part du nouveau budget : les deux se prouvent en 5.13.

### 5.13 : Renvoyer un appel sur un nouveau compte
- **En tant que** syndic, **je veux** renvoyer les appels non soldés quand l'ACP change de compte, **afin que** personne
  ne paie sur l'ancien.
- **Exigences** : FR-033, FR-046, SEC-019
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/appels`
- **Après** : 5.6, 5.7, 5.10, 5.12
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : appels à renvoyer sur le nouveau compte, et le jour où c'est possible.
  `/acp/:id/ma-part` : l'appel renvoyé et sa raison.
- **Critère** : Étant donné Omar, qui n'a rien payé, et Nadia, qui a payé 479,00 € de son appel, quand Bruno renvoie,
  alors Omar reçoit 472,50 €, dont 22,50 € de réserve, et Nadia 25,00 €, dont 24,00 €. Les comptes ne changent pas.
- **Tests** :
  - `@happy` : les deux renvois, annoncés avec leur raison ; avant et après, 15 378,99 € et 2 671,00 € font 5 899,99 € et
    12 150,00 €, soit 18 049,99 €.
  - `@negative` : appel soldé, ou déjà renvoyé (cas 4) ; appel dont le compte sert encore (cas 5,
    `regle_non_respectee`, exemple « ancien_compte_en_service » du contrat) : à chaque fois, c'est refusé et l'appel
    garde son compte et son montant ; budget antérieur remplacé après son premier appel (cas 2, exemple
    « deja_appele »).
  - `@edge` : sixième jour refusé, septième accepté ; l'appel renvoyé garde son rang parmi les dettes ; Nadia paie
    avec l'ancienne communication, son lot est reconnu et rien n'est compté deux fois ; budget antérieur remplacé
    avant tout appel, le premier appel part du nouveau ; remplacement et appel envoyés ensemble, l'un passe après
    l'autre et aucun appel ne part de l'ancien.
  - `@security` : sans le pouvoir d'appeler, aucun renvoi ; aucun ne part sans annonce. Défaut à remettre : renvoyer
    sans prévenir que le compte a changé.
- **Note** : le renvoi est décidé par délégation du PO, à confirmer par un comptable.

### 5.14 : Rembourser un avoir
- **En tant que** syndic, **je veux** rendre un avoir sur pièce, **afin que** la personne retrouve son argent et le
  sache.
- **Exigences** : FR-034, FR-040, FR-046, SEC-001, SEC-003, SEC-009, SEC-011, SEC-015, SEC-018, SEC-020, SEC-027,
  SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/encaissements`
- **Après** : 5.7, 5.10, 3.6, 3.3, 3.10, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : rembourser un avoir, son montant ; plus que l'avoir, avertissement et dette qui
  en naît ; le compte d'où l'argent est venu, un autre, ou des espèces ; demande écrite et jour de sa confirmation ;
  code trop ancien ; avoir du moment, s'il a baissé. `/acp/:id` : l'annonce à Paul.
- **Critère** : Étant donné l'avoir de 96,00 € de Paul, quand Bruno le rembourse sur pièce, alors la trésorerie passe de
  15 978,99 € à 15 882,99 €, les fonds ne bougent pas, et le conseil voit le mouvement sans le compte de Paul.
- **Tests** :
  - `@happy` : avoir rendu sur le compte d'où l'argent est venu, sur un autre compte avec sa demande écrite et le
    jour où Bruno l'a confirmée, puis en espèces : à chaque fois, la trésorerie baisse d'autant et Paul est prévenu.
  - `@negative` : remboursement sans pièce (cas 5), ou sans IBAN pour un virement (cas 4) ; sans dire si le compte
    est celui d'où l'argent est venu (cas 5, `regle_non_respectee`, exemple « compte_non_dit » du contrat) ; autre
    compte (cas 5) sans demande écrite (exemple « autre_compte_sans_demande »), sans le jour de la confirmation
    (exemple « autre_compte_sans_confirmation »), sans l'une ni l'autre (exemple « autre_compte_sans_preuve », un
    seul refus nomme les deux), ou avec un jour à venir : à chaque fois, c'est refusé, ni la trésorerie, ni l'avoir
    de Paul ne changent, et personne n'est prévenu.
  - `@edge` : avoir exact, remboursé sans avertissement ; 96,01 €, après avertissement, Paul doit 0,01 € ; Ida,
    avoir de 529,00 €, remboursée de 600,00 € après avertissement, doit 71,00 € : la trésorerie baisse de 600,00 €
    et ce que doivent les lots monte d'autant ; appel envoyé entre-temps, l'avertissement dit que l'avoir est
    dépassé ; réserve de 24,00 € non payée, rien n'est à virer ; compte d'origine et demande écrite envoyés
    ensemble, refusé ; Paul sans courriel, l'annonce est à poster ; demande confirmée le jour même, accepté ; avoir
    de Paul, effacé depuis, rendu par virement : accepté, le syndic et le conseil sont prévenus, aucune annonce ne
    s'adresse à Paul, et sa fiche ne change pas ; avoir rendu, par virement, puis en espèces, un test chacun, et
    effacement de Paul, à deux connexions, dans les deux ordres : l'effacement d'abord, le remboursement passe, sans
    annonce à Paul, le remboursement d'abord, Paul est prévenu, puis l'effacement passe.
  - `@security` : Paul est prévenu les trois fois, avec le syndic et le conseil, sans montant ni IBAN dans
    l'annonce, et ni Nadia, ni Lin ne le sont ; l'annonce échoue, rien n'est remboursé ; `piece`, puis
    `demande_ecrite`, d'une autre nature que « remboursement » sont refusées (exemple
    « piece_d_une_autre_nature ») ; Paul ouvre sa pièce après le remboursement, pas avant, et jamais celle d'une
    autre personne ; Paul, au titre du conseil, voit le mouvement d'une autre personne et ne l'ouvre pas : Paul, Lin
    et Karim lisent « Cette pièce est privée. Votre titre ne l'ouvre pas. », mot pour mot, et le lien direct leur
    répond 404 `introuvable`, comme pour une pièce inconnue ; un `titulaire` jamais inscrit sur ce lot et un inconnu
    reçoivent le même refus ; avec un code de plus de quinze minutes, aucun remboursement ; Anne, qui encode, ne
    rembourse pas ; sans syndic, personne ; l'IBAN de Paul ne sort ni à l'écran d'un autre, ni dans une erreur ;
    pour une personne effacée, l'IBAN est chiffré avec la clé de la pièce du remboursement, et jamais rendu ; aucune
    clé ne naît pour sa fiche ; la pièce retirée ensuite (1.21), l'IBAN ne se lit plus ; par virement, l'effacement
    d'abord, l'IBAN se déchiffre encore avec la clé de la pièce, le remboursement d'abord, il est sous la clé de
    Paul et ne se lit plus après l'effacement ; montant plus grand que l'avoir : au premier envoi, 409
    `avertissement_a_lire` (exemple « avoir_depasse » du contrat) et rien n'est écrit ; au second, avec l'empreinte,
    le remboursement, son annonce et sa trace s'écrivent ensemble ; un appel imputé sur l'avoir entre les deux
    envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : n'annoncer que l'autre compte ;
    annoncer hors de la transaction ; ne contrôler que `piece` ; rendre la date facultative ; ouvrir la pièce à tout
    copropriétaire remboursé ; dire que la personne n'existe pas ; garder une session d'une heure pour ce geste ;
    ouvrir le remboursement au pouvoir d'encoder ; refuser cet avoir comme un geste sur la fiche ; recréer sa clé ;
    garder l'IBAN en clair ; le chiffrer avec la clé de l'ACP, ou de la demande écrite ; écrire l'annonce à la
    personne effacée ; ne prendre que l'ACP ; lire l'état de la fiche avant son verrou ; écrire dès le premier
    envoi ; croire une empreinte sans tout relire ; dire pourquoi la pièce est privée ; répondre 403 au lien direct.
- **Preuves** : `avoir_depasse_avertit_puis_dette`, `piece_privee_meme_texte` (part du remboursement) ; mutant
  M-FR-034-4.
- **Note** : rembourser un avoir, l'annonce et la confirmation d'un autre compte sont gardés par le PO le
  2026-12-26, et à confirmer par un comptable. Rembourser un avoir est un paiement inscrit : il prend la fiche de la
  personne remboursée, puis l'ACP. L'argent sans lot est en 5.21. Un syndic échu ne rembourse rien : cela se prouve
  en 6.1, l'avoir d'une personne remplacée en 6.21.

### 5.15 : Clore des travaux
- **En tant que** syndic, **je veux** dire quels travaux sont terminés à la clôture, **afin que** ce qui reste
  revienne à ceux qui ont payé.
- **Exigences** : FR-035, FR-033, SEC-002, SEC-010
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 5.9
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : à la clôture, travaux terminés ou gardés comme avance. `/acp/:id/ma-part` : les
  deux écarts, à part.
- **Critère** : Étant donné 10 000,00 € appelés pour la toiture et une facture de 9 500,00 €, quand Bruno clôt en
  disant la toiture terminée, alors A2 reçoit 80,00 €, à part de son écart ordinaire.
- **Tests** :
  - `@happy` : toiture terminée à 10 000,00 €, son écart est nul et le roulement revient à 3 000,00 € ; Nadia lit
    deux lignes dans sa part, l'écart ordinaire et celui des travaux, chacune avec son calcul.
  - `@negative` : travaux terminés qui citent un budget ordinaire ou des travaux déjà terminés (cas 4), ou un budget
    d'une autre ACP (cas 1) : la clôture entière est refusée, l'exercice reste ouvert et aucun solde ne change.
  - `@edge` : toiture à 10 500,00 €, A2 doit 80,00 € ; toiture appelée en 2027 et facturée en 2028, la clôture de
    2027 n'en rend rien et la garde comme une avance, celle de 2028 fait son écart ; toiture de 8 000,00 € « sans
    fondement », sans aucun appel, A2 doit 1 280,00 € à la clôture, sur sa propre ligne ; chaudière réparée sur acte
    conservatoire pour 500,00 €, sans aucun appel, A2 doit 80,00 € à la clôture, sans que Bruno la cite.
  - `@security` : le budget d'une autre ACP reçoit la même réponse qu'un budget inconnu ; un écart envoyé par
    l'écran est refusé ; Nadia lit les frais extraordinaires de l'ACP en totaux, sans lot ni personne. Défauts à
    remettre : chercher le budget cité sans regarder l'ACP ; ignorer le champ inconnu.
- **Note** : l'écart des travaux est décidé par délégation du PO, à confirmer par un comptable. Que tout
  copropriétaire lise ces totaux est gardé par le PO le 2026-12-26. Un surplus revient à ceux qui ont été appelés,
  un manque à qui porterait un appel ce jour-là : après une vente, cela se prouve en 6.13.

### 5.16 : Signaler une réserve trop basse
- **En tant que** copropriétaire, **je veux** savoir si la réserve proposée est sous le minimum légal, **afin de**
  voter en connaissance.
- **Exigences** : FR-030, FR-016, SEC-010
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/budgets`
- **Après** : 5.1, 5.4, 4.8
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : minimum légal, sa base et son origine ; réserve signalée ; repère, quand la base
  manque ; renonciation votée.
- **Critère** : Étant donné 11 000,00 € de charges ordinaires validées en 2027, dont 600,00 € impayés, quand Bruno
  propose le budget 2028, alors le minimum est de 550,00 €, avec sa base et son origine. À 549,99 €, la réserve est
  signalée, et le budget se propose quand même.
- **Tests** :
  - `@happy` : budget 2027, 12 000,00 € de charges de 2026 lus à la reprise, minimum de 600,00 € ; budget 2028
    proposé en novembre 2027, le minimum se calcule sur 2026, dernier exercice fini, et l'écran le dit.
  - `@negative` : 11 000,00 € de charges et 549,99 € de réserve : signalée, un centime sous le minimum, et le budget
    se propose quand même ; Karim, comptable externe, propose un budget (cas 1) : c'est refusé et aucun budget n'est
    inscrit ; charges de 2026 inconnues : 600,00 € sont montrés comme un repère tiré du budget proposé, jamais comme
    le minimum légal, et rien n'est signalé.
  - `@edge` : réserve de 550,00 €, rien n'est signalé ; 10 000,05 € de charges, le minimum est de 500,01 €, pas
    500,00 € : cinq pour cent font 500,0025 € ; réception provisoire le 31 décembre 2022, un budget 2027 à 0,00 € de
    réserve est signalé ; le 1er janvier 2023, il ne l'est pas ; première année sans exercice précédent, le repère
    et aucun manquement ; renonciation votée aux quatre cinquièmes, rien n'est signalé ; budget extraordinaire,
    aucun minimum.
  - `@security` : un minimum ou une base envoyés par l'écran sont refusés ; la renonciation se lit dans la décision
    votée, jamais dans la demande. Défaut à remettre : ignorer le champ inconnu.
- **Preuves** : `minimum_au_centime_du_dessus`, `minimum_sur_les_charges_validees` ; mutants M-R-C2-1, M-R-C2-2.
- **Note** : la base sur l'exercice précédent est la loi. L'arrondi au centime du dessus, le repère et le choix du
  dernier exercice fini sont décidés par délégation du PO, à confirmer par un comptable. Le premier exercice où un
  manquement est signalé est à confirmer par un juriste.

### 5.17 : Clore une première fois après une reprise
- **En tant que** copropriétaire, **je veux** que l'écart d'avant la reprise me revienne une seule fois, **afin
  que** le roulement reparte juste.
- **Exigences** : FR-016, FR-035, SEC-001, SEC-007, SEC-009, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/exercices/{exercice}/cloture` et `POST /acps/{acp}/reprise`
- **Après** : 5.9, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : écart d'avant et d'après la reprise, sur deux lignes. `/acp/:id/comptes` :
  reprise figée.
- **Critère** : Étant donné une reprise au 1er juillet 2027 avec 3 400,00 € de roulement, dont 3 000,00 €
  permanents, puis 6 000,00 € appelés hors réserve et 5 500,00 € validés, quand l'exercice se ferme, alors A2 reçoit
  144,00 €, dont 64,00 € d'avant la reprise, et le roulement revient à 3 000,00 €.
- **Tests** :
  - `@happy` : Nadia lit deux lignes dans sa part, 64,00 € d'avant la reprise et 80,00 € d'après, chacune avec son
    calcul.
  - `@negative` : seconde clôture du même exercice (cas 2) ; reprise corrigée une fois 2027 clos (cas 2,
    `regle_non_respectee`, exemple « exercice_clos » du contrat) : à chaque fois, c'est refusé, et ni la reprise, ni
    les fonds, ni un solde ne changent.
  - `@edge` : clôture de l'année suivante, les 400,00 € d'avant la reprise ne sont pas rendus une seconde fois : A2
    a reçu 144,00 € pour 2027, et reçoit 0,00 € pour 2028 si l'écart de 2028 est nul ; roulement du jour de
    2 800,00 € pour 3 000,00 € permanents, la première clôture réclame 200,00 €, dont 32,00 € pour A2 ;
    reprise faite juste après une clôture, les deux montants sont égaux et aucune ligne d'avant la reprise
    n'apparaît ; reprise corrigée et clôture envoyées ensemble : la reprise d'abord, la clôture compte depuis elle, la clôture d'abord, la
    correction est refusée.
  - `@security` : Nadia lit sa ligne d'avant la reprise, jamais celle d'Omar ; la reprise ne se modifie pas en base
    pour changer cet écart ; reprise corrigée avant la clôture, sans pièce pour les charges de 2026 : au premier
    envoi, 409 `avertissement_a_lire` (exemple « reprise » du contrat) et rien n'est écrit ; au second, avec
    l'empreinte, la reprise corrigée et sa trace s'écrivent ensemble ; le montant de ces charges entre les deux
    envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : rendre les lignes de tous les
    lots ; relire l'état des exercices avant de prendre le verrou de l'ACP ; écrire dès le premier envoi ; croire
    une empreinte sans tout relire ; rendre de nouveau l'écart d'avant la reprise l'année suivante.
- **Preuves** : `ecart_d_avant_la_reprise_rendu_une_fois`
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Quand le lot a été vendu entre-temps, les
  64,00 € vont à qui l'avait le jour de la reprise : cela se prouve en 6.17. Le refus après une vente confirmée est
  en 6.16.

### 5.18 : Encoder une note ou une facture d'un exercice clos
- **En tant que** comptable, **je veux** encoder ce qui arrive après la clôture, **afin que** l'exercice approuvé ne
  change pas.
- **Exigences** : FR-032, FR-035, FR-031, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges`
- **Après** : 5.9, 5.20
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : note ou facture tardive, l'exercice où elle compte et pourquoi.
  `/acp/:id/ma-part` : sa vraie date et cet exercice.
- **Critère** : Étant donné 2027 clos et une note de 500,00 € reçue en 2028 sur la prime de 2027, quand Bruno la
  valide, alors elle entre dans l'exercice 2028, 2027 ne change pas, et à la clôture de 2028 les 80,00 € de A2 vont
  à Nadia, qui avait porté la prime.
- **Tests** :
  - `@happy` : note, puis facture de décembre 2027, inscrites en 2028 ; chacun lit dans sa part la vraie date et
    l'exercice où elle compte.
  - `@negative` : note plus grande que la charge de 2027 (cas 4, `regle_non_respectee`, exemple « note_trop_grande »
    du contrat) ; exercice choisi par l'écran (cas 4) : à chaque fois, c'est refusé, et ni 2027, ni 2028 ne
    changent.
  - `@edge` : 2027 et 2028 encore ouverts, la note va sur 2027 ; 2027 clos entre l'encodage et la validation, elle
    va sur 2028 ; clôture et validation envoyées ensemble, l'une passe après l'autre ; note sur une charge de la
    réserve, la réserve monte et personne ne reçoit de part.
  - `@security` : l'écart de 2027 ne se modifie pas en base ; Nadia lit sa part de la note, jamais celle d'Omar.
    Défauts à remettre : rouvrir l'exercice clos ; dater la note du jour où elle est inscrite ; la répartir sur les
    titulaires du jour.
- **Preuves** : `plus_ancien_exercice_ouvert`, `note_garde_la_date_de_la_charge` ; mutants M-R-C19-3, M-FR-032-3.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Les mêmes après une vente sont en 6.25.

### 5.21 : Encaisser sans lot
- **En tant que** comptable, **je veux** inscrire l'argent qui ne vient d'aucun lot, **afin que** les comptes disent
  tout.
- **Exigences** : FR-034, SEC-003, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/encaissements`
- **Après** : 5.7, 5.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : argent sans lot, son payeur, sa nature et le fonds ; virement entre deux
  comptes ; lot et payeur ensemble, refusé.
- **Critère** : Étant donné 350,00 € versés par l'assureur, quand Karim les inscrit au roulement, alors la
  trésorerie et le roulement montent de 350,00 €, et le solde d'aucun lot ne change.
- **Tests** :
  - `@happy` : assureur, 350,00 € au roulement ; banque, 12,34 € d'intérêt sur la réserve ; loyer du jardin payé par
    Lin, nommé par son identifiant, qui n'éteint pas ses appels ; virement entre les deux comptes de l'ACP.
  - `@negative` : sans payeur ; sans nature ; lot et payeur ensemble (cas 4 à chaque fois) : à chaque fois, c'est
    refusé, et ni la trésorerie, ni un fonds, ni un solde ne changent.
  - `@edge` : 200,00 € dus par un tiers, nommé, avant KoproGo, la créance baisse et les fonds ne bougent pas ;
    fournisseur qui rend 120,00 € sur une facture d'avant la reprise : l'argent s'encaisse sans lot, dans le plus
    ancien exercice ouvert, et ne change le solde de personne ; virement entre les deux comptes, la trésorerie
    totale ne bouge pas.
  - `@security` : Anne, si sa délégation ne porte pas l'encodage, n'inscrit rien ; Nadia lit le mouvement et sa
    nature, sans l'IBAN du payeur ; la ligne ne se modifie pas en base. Défauts à remettre : ouvrir ce geste à toute
    délégation ; rendre l'IBAN avec le payeur ; éteindre les appels de Lin avec son loyer.
- **Note** : garder l'argent sans lot dans le fonds, et le loyer payé par un copropriétaire, sont décidés par
  délégation du PO, à confirmer par un comptable. Le remboursement d'un avoir est en 5.14.

### 5.22 : Payer une somme due sans appel
- **En tant que** copropriétaire, **je veux** payer ce que je dois sans attendre un appel, **afin de** ne pas garder
  une dette.
- **Exigences** : FR-033, FR-034, FR-016, SEC-001, SEC-019
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/ma-part`
- **Après** : 5.7, 5.8, 5.10
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : somme due sans appel, à part, où et comment payer, sans date limite ; payée ;
  aucune.
- **Critère** : Étant donné 25,00 € dus par Nadia au départ, avant tout appel, quand elle ouvre sa part, alors elle
  lit cette somme, le compte de roulement et une communication propre à son lot et à elle, sans date limite.
- **Tests** :
  - `@happy` : Nadia lit ses 25,00 € (exemple « avant_tout_appel » du contrat), les paie, Karim les inscrit, et la
    somme n'est plus montrée ; non payée, elle se lit à part à côté de l'appel suivant : 504,00 € et 25,00 €.
  - `@negative` : Nadia demande la part d'Omar par une adresse que le contrat n'a pas (cas 1) : 404 `introuvable` ;
    Karim, sans lot, demande une part (cas 1) : 403 `titre_insuffisant` ; à chaque fois, c'est refusé, aucune somme
    n'en sort et rien ne change.
  - `@edge` : la somme n'est jamais fondue dans l'appel, ni comptée deux fois ; avoir au départ, rien n'est à
    payer ; paiement partiel de 1,00 €, il reste 24,00 € ; compte de l'ACP changé, la somme se paie sur le compte en
    service ce jour-là.
  - `@security` : Ève et Marc lisent la somme due pour C2, chacun avec sa communication, et aucun ne lit celle de
    l'autre lot d'Ève ; la communication ne contient ni nom, ni numéro de compte. Défauts à remettre : ajouter la
    somme au montant de l'appel ; donner la même communication à tous les titulaires ; lire selon la personne
    nommée.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Une ligne d'écriture corrective se paie de
  la même façon : 6.32.

### 5.23 : Choisir la dette que l'on paie
- **En tant que** copropriétaire, **je veux** dire quelle dette je paie, **afin que** mon paiement aille où je l'ai
  décidé.
- **Exigences** : FR-034, SEC-001, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/encaissements`
- **Après** : 5.19, 5.22
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : dettes du lot, la plus ancienne d'abord, et celle que la personne a choisie, avec
  ce qu'elle en a dit. `/acp/:id/ma-part` : la dette choisie et ce qui reste.
- **Critère** : Étant donné 25,00 € dus au départ et un appel de 504,00 €, quand Nadia paie 504,00 € et choisit
  l'appel, alors l'appel est soldé et les 25,00 € restent dus.
- **Tests** :
  - `@happy` : dette choisie, inscrite avec l'encaissement (exemple « dette_choisie » du contrat) ; sans choix, la
    plus ancienne d'abord : les 25,00 € de départ sont éteints, et il reste 1,00 € de roulement et 24,00 € de
    réserve.
  - `@negative` : dette d'un autre lot ou d'une autre personne (cas 4, `regle_non_respectee`, exemple
    « dette_d_un_autre_lot ») ; dette déjà éteinte (cas 4, exemple « dette_deja_eteinte ») : à chaque fois, c'est
    refusé et aucun solde ne change.
  - `@edge` : paiement plus grand que la dette choisie, le reste suit l'ordre ordinaire ; communication d'un appel
    sans choix exprimé, l'ordre ordinaire vaut ; paiement contre-passé puis réinscrit, le choix se note de nouveau ;
    deux paiements ensemble qui choisissent la même dette, un seul passe, à deux connexions.
  - `@security` : le choix ne se modifie pas en base ; Marc lit celui d'un paiement de C2, jamais celui de l'autre
    lot d'Ève. Défauts à remettre : ignorer le choix ; deviner un choix dans la communication ; accepter la dette
    d'un autre titulaire ; lire la dette avant le verrou de l'ACP.
- **Preuves** : `dette_choisie_suivie` ; mutant M-FR-034-3.
- **Note** : décidé par délégation du PO, à confirmer par un comptable.

### 5.26 : Citer un litige sur une charge
- **En tant que** syndic, **je veux** dire qu'une facture est un frais d'un procès, **afin que** les parts suivent
  le jugement.
- **Exigences** : FR-027, FR-032, FR-006, SEC-002, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges`, sa validation et `POST /acps/{acp}/jugements`
- **Après** : 5.4, 4.26
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` : à l'encodage, le litige dont la facture est un frais, proposé au seul syndic ;
  refus, qui dit d'encoder sans litige. `/acp/:id/ma-part` : la part, avant et après le jugement.
- **Critère** : Étant donné Nadia qui attaque l'ACP, et une facture d'avocat de 1 000,00 € encodée par Bruno, qui
  cite le litige, quand elle est validée, alors A2 porte 160,00 € jusqu'au jugement, puis 0,00 € si sa demande est
  « fondée ».
- **Tests** :
  - `@happy` : dans un exercice encore ouvert, Nadia demande et gagne, « fondée », puis l'ACP demande contre Nadia
    et perd, « non fondée », un test chacun : A2 porte 0,00 € et A1 190,48 €, deux fois, sans écriture corrective ;
    facture encodée par Anne, déléguée, sans citer de litige : acceptée.
  - `@negative` : charge qui cite le litige encodée par Nadia, copropriétaire (cas 1, `titre_insuffisant`) ; encodée
    par Karim, comptable externe, ou par Anne, déléguée de Bruno (cas 4, `regle_non_respectee`, exemple
    « litige_inconnu » du contrat) ; citation ajoutée, changée ou retirée sur une charge validée (cas 2) : à chaque
    fois, c'est refusé, aucun brouillon ne naît et aucune part ne change.
  - `@edge` : charge de Karim sans citation, encore en brouillon : Bruno l'annule, puis encode la même en citant le
    litige : un seul brouillon reste, et aucune dette n'est née ; l'ACP demande et gagne, « fondée », puis Nadia
    demande et perd, « non fondée », puis « fondée en partie » dans chacun des deux rôles, quatre tests : A2 et A1
    portent 160,00 € chacun ; fin sans jugement : de même ; jugement qui annule une décision et rejette le reste,
    « fondée en partie » : A2 garde ses 160,00 €.
  - `@security` : un vrai litige, un litige d'une autre ACP, puis un identifiant au hasard : trois réponses égales,
    mot pour mot, un test chacun pour Karim, pour Karim partie adverse, pour Anne, et pour Nadia, déléguée de Bruno
    et partie adverse, qui lit les litiges comme copropriétaire ; la même charge sans citation est acceptée ; Bruno,
    syndic, cite un litige d'une autre ACP : la réponse d'un litige inconnu ; Sofia, qui inscrit le jugement, ne lit
    aucun montant ; jugement et validation de la charge ensemble, dans les deux ordres : les mêmes parts. Défauts à
    remettre : dire que le litige est réservé ; prendre les droits d'un autre titre de la même personne ; garder le
    brouillon sans sa citation ; déduire l'issue de l'annulation d'une décision ; lire l'issue sans le rôle ;
    dispenser qui se défend, quelle que soit l'issue ; lire l'issue avant le verrou de l'ACP.
- **Preuves** : `litige_inconnu_sous_ce_titre`, `dispense_selon_le_role_et_l_issue`
- **Note** : décidé par délégation du PO, à confirmer par un comptable. La dispense se calcule avec le rôle et
  l'issue : elle ne se saisit pas, et ne se lit nulle part. Un copropriétaire est dispensé s'il demande et que c'est
  « fondée », ou si l'ACP demande contre lui et que c'est « non fondée » (loi, 3.92 § 9). Une demande en retour,
  dans le même procès, ne se suit pas en 0.1.0 (question 67). Pour qui vaut la dispense, cotitulaire compris
  (question 66, base de travail), et une charge qu'elle laisserait sans payeur, sont en 5.31. Un lot vendu est en
  6.45. Un recours et une correction sont en 5.30. Une charge déjà validée se lie en 5.27, le syndic partie adverse
  est en 5.28, un exercice clos en 6.39.

### 5.27 : Lier une charge validée à un litige
- **En tant que** syndic, **je veux** lier à un litige une charge déjà validée, **afin que** sa part suive aussi le
  jugement.
- **Exigences** : FR-027, FR-032, FR-003, SEC-002, SEC-009, SEC-018
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges`
- **Après** : 5.26, 5.5, 5.20, 4.25, 4.36
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : charges du procès, à l'inscription du litige ou en le corrigeant ; ajouter,
  retirer ; code demandé ; refus, avec sa raison et la charge.
- **Critère** : Étant donné Nadia qui attaque l'ACP, et la facture de 1 000,00 € encodée par Karim et validée, quand
  Bruno remplace le litige et l'y lie, puis que Nadia gagne en entier dans le même exercice, alors A2 porte 0,00 €
  et A1 190,48 €.
- **Tests** :
  - `@happy` : charge liée à l'inscription du litige, puis une autre à son remplacement ; charge payée, puis liée :
    son montant, son paiement et sa date ne changent pas, et la dette reste à 0,00 €.
  - `@negative` : charge en brouillon ou annulée (exemple « charge_pas_validee » du contrat) ; charge inconnue
    (exemple « charge_inconnue ») ; charge liée à un autre litige (exemple « charge_deja_liee ») ; charge à retirer
    que le premier litige ne liait pas (exemple « charge_pas_liee ») : cas 4, `regle_non_respectee` ; charge
    ajoutée, puis retirée, avec un code de plus de quinze minutes (cas 5, `code_recent_requis`) : à chaque fois,
    tout le geste est refusé, et ni le litige, ni un lien ne changent.
  - `@edge` : litige remplacé sans rien retirer : le second garde les deux charges, celle qui citait le premier et
    celle qu'il citait ; charge retirée : elle reste telle que validée et ne suit plus ce litige ; litige déjà
    gagné, remplacé par un second qui ajoute une charge de l'exercice ouvert : ses parts se recalculent aussitôt ;
    recours qui cite le premier litige et la même charge : accepté ; note de crédit de 84,00 € sur la charge liée,
    après le procès gagné : 0,00 € pour A2, 16,00 € pour A1, B1 et B2, 15,00 € pour C1 et C2, 3,00 € pour G1 et G2 ;
    litige inscrit avec une charge et un code de seize minutes : accepté.
  - `@security` : une charge d'une autre ACP reçoit la réponse d'une charge inconnue, mot pour mot ; deux litiges
    qui citent la même charge, à deux connexions : un seul passe, l'autre reçoit « charge_deja_liee », et rien de
    lui n'est écrit ; une bonne charge et une mauvaise dans le même envoi : aucun lien ne naît ; les refus se jugent
    dans l'ordre : titre, droit de lire, partie adverse, code récent, rôle, charges : charge inconnue et code
    ancien, le syndic partie adverse reçoit « syndic_partie_adverse », un autre syndic `code_recent_requis`, puis,
    avec un code récent, « charge_inconnue » ; recours avec un autre rôle et une charge inconnue :
    « role_different » ; un lien ne se modifie pas en base. Défauts à remettre : accepter une partie des charges ;
    rendre une raison à part pour une autre ACP ; lire les liens avant le verrou de l'ACP ; perdre les charges qui
    citaient le premier litige ; changer la charge ; lire les charges avant l'âge du code, puis avant le rôle.
- **Preuves** : `charge_d_une_autre_acp_inconnue`, `charge_liee_une_seule_fois`, `refus_d_un_litige_dans_l_ordre`
  (part des charges)
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Une charge d'un exercice clos se lie de
  même : l'écriture qui la suit est en 6.39.

### 5.28 : Écarter des frais d'un procès le syndic qui y est partie
- **En tant que** copropriétaire, **je veux** qu'un syndic ne touche pas aux frais de son propre procès, **afin
  qu'**un autre syndic le fasse.
- **Exigences** : FR-027, FR-032, FR-006, SEC-002, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges` et `POST /acps/{acp}/charges`
- **Après** : 5.27, 4.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` et `/acp/:id/comptes` : le refus et sa phrase, avec qui peut faire ce geste ;
  litige sans charge, accepté.
- **Critère** : Étant donné Nadia, élue syndic et partie adverse, quand elle lie une charge à ce litige, alors c'est
  refusé, et elle lit « Vous êtes partie adverse de ce litige. Un autre syndic en fonction peut faire ce geste. »
- **Tests** :
  - `@happy` : Nadia inscrit le litige sans charge : il est inscrit et les copropriétaires sont prévenus ; Claire,
    syndic provisoire adjointe, le remplace et y lie la charge de 1 000,00 € : le lien naît ; de même pour un syndic
    nommé par un juge, dans sa mission.
  - `@negative` : Nadia, un test par geste : inscrire le litige avec une charge, le remplacer, y ajouter une charge,
    en retirer une, encoder une charge qui le cite, inscrire un recours avec une charge : cas 5,
    `titre_insuffisant`, exemple « syndic_partie_adverse » du contrat ; à chaque fois, c'est refusé, et ni un
    litige, ni un lien, ni une charge ne changent.
  - `@edge` : la même charge sans citation, encodée par Nadia : acceptée ; recours sans charge, puis son
    désistement, inscrits par Nadia : acceptés, et aucune part ne change ; jugement inscrit par Nadia : accepté,
    mais il attend un accord (4.37), et aucune part ne change ; Bruno, syndic et demandeur, 190 quotités, charge de
    1 000,00 € liée par Claire, exercice ouvert, jugement « fondée » inscrit par Bruno : il porte 190,00 € jusqu'à
    l'accord de Rosa, puis 0,00 € ; Claire corrige un litige et y cite Nadia : les charges déjà liées le restent,
    puis Nadia en retire une, refusé ; Nadia, seul syndic, qui a attaqué l'ACP, gagne en entier, jugement inscrit
    par Sofia : la charge pas liée laisse 160,00 € à A2 ; Claire, syndic suivante, la lie dans le même exercice : A2
    porte 0,00 €.
  - `@security` : charge validée, brouillon, charge déjà liée, charge inconnue : quatre réponses égales, mot pour
    mot, car aucune charge n'est lue avant ; la règle vaut si le premier litige seul, puis le second seul, cite le
    syndic ; de même pour le syndic qui représente une société citée ; une personne déléguée par Nadia cite ce
    litige : « litige_inconnu » ; aucun autre titre ne reçoit ce geste : Paul et Sofia, refusés (cas 1). Défauts à
    remettre : oublier un des six gestes ; lire les charges avant de juger la personne ; ne regarder que l'un des
    deux litiges ; juger une déléguée sans son syndic ; refuser à tout syndic ; corriger une part avant l'accord.
- **Preuves** : `syndic_partie_adverse_sans_charge`, `syndic_partie_adverse_meme_refus`
- **Note** : décidé par délégation du PO. En 0.1.0, sans autre syndic en fonction, personne ne lie de charge à ce
  litige. L'accord sur le jugement est décidé par le PO le 2026-12-28, et prouvé en 4.37 et 4.38.

### 5.29 : Cacher le lien entre une charge et un litige
- **En tant que** copropriétaire, **je veux** que les frais d'un procès se lisent sans livrer la défense de l'ACP,
  **afin que** chacun lise sa part.
- **Exigences** : FR-027, FR-035, FR-040, SEC-001, SEC-002
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/charges`, `GET /acps/{acp}/ma-part`, `GET /acps/{acp}/litiges`
  et `GET /acps/{acp}/pieces/{piece}`
- **Après** : 5.9, 5.27
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/comptes` et `/acp/:id/ma-part` : la charge, son montant et ma part ; le litige, pour qui
  peut le lire ; à la place d'une pièce fermée, « Cette pièce est privée. Votre titre ne l'ouvre pas. »
- **Critère** : Étant donné une charge de 1 000,00 € liée au litige, quand Nadia, partie adverse, la lit, alors elle
  lit 1 000,00 € et sa part de 160,00 €, puis 0,00 € une fois le procès gagné, qu'elle ait demandé ou se soit
  défendue, sans aucun lien.
- **Tests** :
  - `@happy` : Omar, copropriétaire, lit le lien dans les deux sens ; Karim, comptable externe, ouvre la facture
    d'un procès, et rien ne lui dit qu'un litige existe.
  - `@negative` : Nadia, partie adverse, ouvre par son lien direct la facture faite pour ce litige (cas 1, 404
    `introuvable`) ; Karim ouvre la lettre à l'avocat (même réponse) : à chaque fois, c'est refusé et rien n'est
    rendu.
  - `@edge` : trois charges à pièce privée, dont une seule pour un litige : Nadia, puis Omar, qui n'est pas partie
    adverse, lisent trois fois « Cette pièce est privée. Votre titre ne l'ouvre pas. », mot pour mot ; Karim, partie
    adverse à son tour : la facture lui est fermée, avec le même texte ; Nadia membre du conseil, puis syndic : rien
    de plus ne s'ouvre.
  - `@security` : aucune charge liée, une, trois, puis un lien retiré : la réponse a la même forme pour Nadia et
    pour Karim, sur la charge, la part, la pièce, le litige et l'export, champs absents et non vides ; à une date
    passée et pour une réponse rejouée, de même ; le texte et la trace ne disent pas pourquoi la pièce est privée ;
    ni le litige, ni le jugement, ni la charge ne donnent à quiconque une liste de personnes dispensées. Défauts à
    remettre : rendre une liste vide ou un nombre ; ne filtrer que le litige ; laisser à Karim le champ `litige` ;
    un texte par raison ; oublier l'export ; rendre la liste des personnes dispensées.
- **Preuves** : `lien_charge_litige_cache` (sauf l'écriture corrective), `piece_privee_meme_texte`
- **Note** : décidé par délégation du PO. Le lien dans une écriture corrective est en 6.39.

### 5.30 : Suivre un recours ou une correction dans les parts
- **En tant que** copropriétaire, **je veux** que ma part suive l'issue qui tient, **afin de** payer ce que le
  dernier juge a décidé.
- **Exigences** : FR-027, FR-032, SEC-002, SEC-009, SEC-010
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `POST /acps/{acp}/litiges` et `GET
  /acps/{acp}/ma-part`
- **Après** : 5.31, 5.27, 4.36
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : la part se lit dans `/acp/:id/ma-part`, comme en 5.26.
- **Critère** : Étant donné une charge de 1 000,00 € liée au litige, dans un exercice ouvert, et Nadia qui a attaqué
  l'ACP et gagné, quand l'ACP fait appel et perd, alors la demande de départ reste « fondée », A2 porte 0,00 € et A1
  190,48 €.
- **Tests** :
  - `@happy` : l'ACP attaque Nadia et gagne, puis Nadia fait appel et gagne, « non fondée » : A2 passe de 160,00 € à
    0,00 €, et A1 de 160,00 € à 190,48 € ; Nadia attaque et perd, puis fait appel et gagne, « fondée » : de même.
  - `@negative` : jugement de l'appel envoyé avec une liste de personnes dispensées, puis avec un montant (cas 4,
    `champ_invalide`) : à chaque fois, c'est refusé, aucun jugement ne s'inscrit et aucune part ne change.
  - `@edge` : l'ACP demande et perd, puis fait appel et perd : A2 garde 0,00 € ; Nadia gagne, puis l'ACP fait appel
    et gagne, « non fondée » : A2 et A1 portent 160,00 € chacun ; l'ACP demande et gagne, puis Nadia fait appel et
    perd : de même ; Nadia gagne, le pourvoi de l'ACP est rejeté, « Ce jugement ne change rien à la demande de
    départ. », puis un troisième litige dit « non fondée » : A2 porte 0,00 €, puis 0,00 €, puis 160,00 € ; décision
    cassée : les parts ne changent pas avant le nouveau jugement, et une seule fois après ; appel irrecevable de
    Nadia, puis de l'ACP : l'issue d'avant tient ; l'ACP demande et perd, puis son pourvoi reçoit la quatrième
    réponse : « non fondée » tient, A2 garde 0,00 € et A1 190,48 € ; quatrième réponse sur un premier litige, que
    Nadia demande, puis que l'ACP demande, un test chacun, et de même sur un recours sans issue d'avant : à chaque
    fois, A2 et A1 portent 160,00 € chacun ; elle remplace une fin sans jugement : de même ; « fondée », puis
    corrigée par elle : A2 passe de 0,00 € à 160,00 €, et l'inverse : de 160,00 € à 0,00 € ; « non fondée » inscrite
    par erreur sur l'appel irrecevable de l'ACP, puis corrigée par elle : « fondée » tient de nouveau, A2 0,00 € ;
    jugement corrigé, qui citait le mauvais litige : les parts faites pour lui sont défaites ; appel en cours, ou
    fini par un désistement : l'issue d'avant tient ; appel qui ne cite pas le premier litige et a sa propre charge
    de 1 000,00 €, avec la quatrième réponse : A2 porte 160,00 € de cette charge, et garde 0,00 € de l'autre ;
    litige où l'ACP demande, inscrit par erreur « l'autre partie », puis jugé « non fondée » : A2 porte 160,00 €,
    et, une fois le rôle corrigé, 0,00 €, A1 190,48 € ; un recours qui le citait suit le rôle corrigé ; deux charges
    liées, 200,00 € dont la clé ne vise que A2, et 1 000,00 € selon les quotités : Nadia gagne, puis l'ACP gagne en
    appel, A2 porte 200,00 € de la première avant et après, et 0,00 €, puis 160,00 € de la seconde ; rôle corrigé
    qui dispense Nadia : la première ne bouge pas, et la seconde passe à 0,00 € ; charge de 200,00 € dont la clé ne
    vise que A2, l'ACP demande et gagne, puis Nadia fait appel et gagne : A2 porte 200,00 € avant et après.
  - `@security` : Nadia avait gagné, puis le jugement d'appel, « non fondée », et la validation de la charge
    ensemble, à deux connexions : A2 porte 160,00 € dans les deux ordres ; rôle corrigé et jugement ensemble, à deux
    connexions, dans les deux ordres : les mêmes parts ; Sofia, qui inscrit le jugement, ne lit ni montant, ni part,
    et la réponse ne dit pas qu'une part a changé. Défauts à remettre : prendre qui fait appel pour qui a demandé ;
    compter la quatrième réponse comme une issue ; s'arrêter à deux litiges ; garder les parts d'avant après une
    correction ; dispenser sans issue d'avant ; appliquer l'issue à un litige qui n'est pas cité ; lire la suite des
    litiges avant le verrou de l'ACP ; recalculer la charge sans autre payeur.
- **Preuves** : `parts_suivent_l_issue_qui_tient`, `parts_suivent_le_role_corrige`
- **Note** : décidé par délégation du PO, à confirmer par un juriste. À part de 5.26, déjà pleine. Opposition :
  comme l'appel. Un exercice clos est en 6.44, un lot vendu en 6.45.

### 5.31 : Dispenser la bonne personne des frais d'un procès
- **En tant que** copropriétaire, **je veux** que la dispense vaille pour la personne qui gagne et pour elle seule,
  **afin que** chaque autre lot paie sa part juste.
- **Exigences** : FR-027, FR-031, FR-032, SEC-001, SEC-002, SEC-010
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, la validation d'une charge et `GET
  /acps/{acp}/ma-part`
- **Après** : 5.26
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : la part se lit dans `/acp/:id/ma-part`, comme en 5.26. Aucun texte ne dit qu'une charge
  garde ses parts.
- **Critère** : Étant donné Ève et Marc, cotitulaires de C2, une charge liée de 1 000,00 €, et Ève qui a attaqué
  l'ACP seule, quand sa demande est « fondée », alors C2 porte 0,00 €, A1, A2 et B1 188,24 € chacun, B2 188,23 €, C1
  176,47 €, G1 et G2 35,29 € chacun.
- **Tests** :
  - `@happy` : copropriétaire de deux lots, cité et dispensé : les deux portent 0,00 € ; Ève a aussi C1 à elle
    seule : C1 et C2 portent 0,00 €, A1, A2, B1 et B2 228,57 € chacun, G1 et G2 42,86 € chacun.
  - `@negative` : jugement envoyé avec le lot à dispenser, puis charge envoyée avec la même chose (cas 4,
    `champ_invalide`) : à chaque fois, c'est refusé, ni jugement, ni brouillon ne naît, et aucune part ne change.
  - `@edge` : Marc, non cité, a C1 à lui seul : C1 paie ses 176,47 € ; partie adverse qui n'est pas copropriétaire,
    un fournisseur, dans les deux rôles et pour chaque issue : A2 et A1 gardent 160,00 € ; société titulaire de C2,
    représentée par la personne titulaire de C1, citée et gagnante : C2 porte 0,00 €, C1 176,47 € et A1 188,24 € ;
    ACP de deux lots, 600 quotités à Ève seule et 400 à Ève et Marc, Ève gagne : le jugement s'inscrit sans
    avertissement, et les lots gardent 600,00 € et 400,00 € ; deux charges liées au litige de Nadia, 200,00 € dont
    la clé ne vise que A2, et 1 000,00 € selon les quotités, puis Nadia gagne : A2 garde 200,00 € de la première, et
    porte 0,00 € de la seconde, dont A1 porte 190,48 € ; la charge dont la clé ne vise que A2, validée après le
    jugement : acceptée, et A2 la porte.
  - `@security` : Ève citée et gagnante : Marc lit les mêmes champs et les mêmes pièces qu'avant, et n'est pas
    partie adverse ; charge qui garde ses parts, faute d'un autre payeur : la réponse au jugement et à la validation
    est la même que pour une autre charge, sans avertissement, ni texte, ni champ de plus. Défauts à remettre : ne
    dispenser qu'un lot de la personne ; ne dispenser que la part d'un cotitulaire ; dispenser un lot que l'autre
    cotitulaire a sans elle ; tenir l'autre cotitulaire pour partie adverse ; dispenser la personne qui représente
    la société ; dispenser pour un fournisseur ; diviser par zéro ; refuser le jugement ou la charge ; mettre toutes
    les parts à zéro ; juger le cas pour tout le litige, et non charge par charge ; afficher un texte.
- **Preuves** : `dispense_vaut_pour_tout_le_lot`, `charge_sans_autre_payeur_garde_ses_parts`
- **Note** : décidé par délégation du PO. À part de 5.26, déjà pleine. Qu'un cotitulaire dispense tout le lot est
  une base de travail, à confirmer par un juriste avant tout usage réel (question 66). Qu'une charge sans autre
  payeur garde ses parts est à confirmer par un juriste. Un recours est en 5.30, un exercice clos en 6.39 et 6.44,
  un lot vendu en 6.45.
