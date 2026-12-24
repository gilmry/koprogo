# Epic 5 : Comptes

Incrément 3. Avant de l'ouvrir : une ACP pilote, et l'avis d'un comptable sur la TVA.

### 5.1 : Préparer les budgets
- **En tant que** syndic, **je veux** proposer deux budgets, **afin que** l'assemblée les vote.
- **Exigences** : FR-030
- **Points d'API** : `POST /acps/{acp}/budgets`, `GET /acps/{acp}/exercices/{exercice}`
- **Après** : 4.12
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné 12 000 € de charges ordinaires l'an passé, quand la réserve proposée est sous 600 €,
  alors elle est signalée.
- **Tests** :
  - `@happy` : deux budgets proposés, puis votés.
  - `@negative` : un seul budget à l'ordre du jour.
  - `@edge` : réception provisoire il y a cinq ans jour pour jour ; première année ; renonciation aux quatre
    cinquièmes.
  - `@security` : un budget non voté reste sans effet.

### 5.2 : Inscrire et évaluer un contrat
- **En tant que** syndic, **je veux** inscrire les contrats, **afin de** rattacher les factures et de montrer les
  liens d'intérêt.
- **Exigences** : FR-036, SEC-002
- **Points d'API** : `POST /acps/{acp}/contrats`, `GET /acps/{acp}/contrats`, `POST /acps/{acp}/contrats/{contrat}/evaluations`
- **Après** : 4.12
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné un contrat avec un proche du syndic, quand il ne cite aucune décision, alors il est
  refusé.
- **Tests** :
  - `@happy` : entretien d'un an, lu par Nadia, puis son évaluation jointe à l'assemblée.
  - `@negative` : un seul devis au-dessus du seuil ; contrat lié sans décision.
  - `@edge` : fin du contrat le jour de la fin du mandat, puis le lendemain.
  - `@security` : la décision citée est de la même ACP, et non annulée.

### 5.3 : Encoder et répartir une charge
- **En tant que** comptable, **je veux** encoder une facture, **afin que** chacun connaisse sa part.
- **Exigences** : FR-031, SEC-010
- **Points d'API** : `POST /acps/{acp}/charges`, `GET /acps/{acp}/charges`
- **Après** : 5.1, 2.6
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné 100,01 € pour 1 000 quotités, alors A1 doit 16,01 € et le total fait 100,01 €.
- **Tests** :
  - `@happy` : charge générale, puis clé « ascenseur ».
  - `@negative` : facture sans pièce ; montant nul.
  - `@edge` : 0,01 € ; restes égaux, l'ordre des lots départage ; note de crédit ; frais d'un procès gagné par
    Nadia, elle n'en porte rien. Au hasard : la somme des parts est toujours exacte.
  - `@security` : une part envoyée par l'écran est refusée.

### 5.4 : Valider ou annuler une charge
- **En tant que** syndic, **je veux** valider une charge, **afin qu'**aucune dépense ne parte sans titre.
- **Exigences** : FR-032, FR-006
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/validation`, `POST /acps/{acp}/charges/{charge}/annulation`
- **Après** : 5.3, 5.2, 1.9
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une décision qui l'autorise pour un an, quand Anne valide, alors la charge cite cette
  décision ; le lendemain du terme, c'est refusé.
- **Tests** :
  - `@happy` : validation par Bruno ; annulation, puis nouvelle charge.
  - `@negative` : charge sans fondement ; décision annulée.
  - `@edge` : dernier jour du mandat ; deux validations en même temps.
  - `@security` : Anne, sans décision, ne valide pas ; un défraiement du syndic est montré au conseil.

### 5.5 : Préparer et constater un paiement
- **En tant que** syndic, **je veux** préparer un virement, **afin de** payer depuis le bon compte.
- **Exigences** : FR-032, SEC-011
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/paiement`
- **Après** : 5.4
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une charge validée, quand l'IBAN du fournisseur change, alors elle demande une nouvelle
  validation.
- **Tests** :
  - `@happy` : virement préparé, paiement constaté.
  - `@negative` : dépense de réserve payée par le roulement ; charge non validée.
  - `@edge` : charge déjà payée ; paiement constaté à une date passée.
  - `@security` : IBAN changé, montré au conseil ; sans syndic, rien ne se paie.

### 5.6 : Appeler les fonds
- **En tant que** syndic, **je veux** envoyer à chacun sa part, **afin de** financer le budget voté.
- **Exigences** : FR-033
- **Points d'API** : `POST /acps/{acp}/appels`, `GET /acps/{acp}/appels`
- **Après** : 5.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Bruno appelle le trimestre, alors Nadia reçoit sa part, dont le montant pour la réserve.
- **Tests** :
  - `@happy` : appel trimestriel.
  - `@negative` : appel sans budget voté.
  - `@edge` : usufruit, chaque titulaire est averti ; quatre trimestres font l'année au centime.
  - `@security` : Nadia ne voit pas l'appel d'Omar.

### 5.7 : Constater les paiements reçus
- **En tant que** comptable, **je veux** inscrire un paiement reçu, **afin que** les soldes soient à jour.
- **Exigences** : FR-034
- **Points d'API** : `POST /acps/{acp}/encaissements`, `POST /acps/{acp}/encaissements/{encaissement}/annulation`
- **Après** : 5.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné un paiement partiel, alors le solde est exact ; un trop-perçu devient un avoir.
- **Tests** :
  - `@happy` : paiement exact.
  - `@negative` : montant nul ; date future.
  - `@edge` : même paiement encodé deux fois, signalé ; paiement mal attribué, corrigé par un mouvement contraire.
  - `@security` : un encaissement validé ne se modifie pas en base.

### 5.8 : Comprendre ma part
- **En tant que** copropriétaire, **je veux** mon décompte expliqué, **afin de** le vérifier à la main.
- **Exigences** : FR-031, FR-033, FR-034
- **Points d'API** : `GET /acps/{acp}/ma-part`
- **Après** : 5.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Nadia ouvre sa part, alors chaque ligne montre la charge, la clé, le calcul et la pièce.
- **Tests** :
  - `@happy` : décompte de Nadia, refait à la main.
  - `@negative` : personne sans lot dans l'ACP.
  - `@edge` : Bruno, deux lots ; charge annulée, visible avec sa correction.
  - `@security` : jamais la part d'un autre ; Paul, sous son titre de conseil, n'obtient pas la sienne.

### 5.9 : Rendre les comptes
- **En tant que** commissaire aux comptes, **je veux** un état simplifié complet, **afin de** contrôler avant
  l'assemblée.
- **Exigences** : FR-035
- **Points d'API** : `POST /acps/{acp}/exercices/{exercice}/rapports`, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 5.5, 5.7
- **Couches** : toutes · **Taille** : L
- **Critère** : Quand le rapport est déposé et les comptes approuvés, alors l'exercice se ferme et s'exporte en
  entier.
- **Tests** :
  - `@happy` : exercice complet approuvé, exporté en CSV et en JSON.
  - `@negative` : clôture avec une charge en brouillon.
  - `@edge` : facture arrivée après la clôture ; vingt lots atteints en cours d'exercice.
  - `@security` : conseil et commissaire lisent tout et n'écrivent que leur rapport ; le syndic n'en dépose pas.

### 5.10 : Repartir des soldes repris
- **En tant que** copropriétaire, **je veux** voir mon solde de départ, **afin de** le contester s'il est faux.
- **Exigences** : FR-016
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/reprise`
- **Après** : 5.8, 2.8
- **Couches** : domain, application, écran · **Taille** : S
- **Critère** : Étant donné la reprise au 1er janvier, alors les comptes s'ouvrent sur ces soldes et ces deux fonds.
- **Tests** :
  - `@happy` : solde de Nadia repris, puis premier appel.
  - `@negative` : exercice ouvert avant la date de reprise.
  - `@edge` : solde nul ; lot vendu depuis la reprise.
  - `@security` : une correction passe par un acte, visible à côté du solde d'origine.

### 5.11 : Montrer que l'ACP compte
- **En tant que** PO, **je veux** voir le flux 4 en entier, **afin de** juger l'incrément 3.
- **Exigences** : FR-030, FR-031, FR-032, FR-033, FR-034, FR-035
- **Points d'API** : aucun
- **Après** : 5.9, 5.10
- **Couches** : écran, tests · **Taille** : M
- **Critère** : Quand Anne encode et que Bruno valide et appelle, alors la part de Nadia tombe juste au centime.
- **Tests** :
  - `@happy` : un exercice entier, filmé, avec un compte par rôle.
  - `@negative` : une erreur corrigée par annulation, visible de tous les titres concernés.
  - `@edge` : cinq ans d'histoire, lectures sous 300 ms.
  - `@security` : Omar cherche la part de Nadia par chaque page et chaque route des comptes.
- **Attention** : un professionnel relit le décompte avant de fermer l'incrément.
