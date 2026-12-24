# Epic 5 : Comptes

Incrément 3. Avant de l'ouvrir : une ACP pilote, et l'avis d'un comptable sur la TVA.

Deux tables du PRD servent de données de test : celle de FR-034 pour l'égalité, celle de FR-035 pour la clôture. Une
story qui change un montant refait l'égalité : trésorerie et sommes dues font les deux fonds et les dettes.

### 5.1 : Préparer les budgets et ouvrir les comptes
- **En tant que** syndic, **je veux** proposer deux budgets et lire les comptes, **afin que** l'assemblée vote en
  connaissance.
- **Exigences** : FR-030, FR-016, FR-006, SEC-001, SEC-003
- **Points d'API** : `POST /acps/{acp}/budgets`, `GET /acps/{acp}/exercices/{exercice}`
- **Après** : 4.12, 2.9
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné 12 000,00 € de charges ordinaires l'an passé, quand la réserve proposée est sous 600,00 €,
  alors elle est signalée, et les deux budgets sont joints à l'ordre du jour.
- **Tests** :
  - `@happy` : deux budgets proposés sur leur point, puis votés : chacun montre la décision qui le vote ; les comptes
    s'ouvrent sur la reprise, 15 000,00 € des deux côtés, puis 15 300,00 € avec le chauffagiste.
  - `@negative` : un seul budget à l'ordre du jour ; budget rejeté, il reste sans effet.
  - `@edge` : réserve de 599,99 € signalée, de 600,00 € non ; réception provisoire il y a cinq ans jour pour jour ;
    première année sans exercice précédent ; renonciation votée aux quatre cinquièmes ; exercice qui ne commence pas le
    1er janvier.
  - `@security` : un budget seulement proposé ne sert à rien ; Anne lit les comptes si sa délégation lui confie un
    geste des comptes, et plus rien le jour où elle finit ; Nadia lit les totaux, jamais ce que doit un autre. Défauts à
    remettre : garder l'état du titre d'Anne en mémoire ; rendre à Nadia le solde de chaque lot.
- **Note** : que l'aide chargée d'encoder lise les comptes est décidé par délégation du PO, **à relire par le PO**.
  L'exercice commence à la date du ROI (C20) : à confirmer par un comptable.

### 5.2 : Inscrire et évaluer un contrat
- **En tant que** syndic, **je veux** inscrire les contrats, **afin de** rattacher les factures et de montrer les
  liens d'intérêt.
- **Exigences** : FR-036, FR-014, FR-046, SEC-002
- **Points d'API** : `POST /acps/{acp}/contrats`, `GET /acps/{acp}/contrats`, `POST /acps/{acp}/contrats/{contrat}/evaluations`
- **Après** : 4.12, 2.6, 3.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné un contrat avec un proche du syndic, quand il ne cite aucune décision, alors il est
  refusé.
- **Tests** :
  - `@happy` : entretien d'un an, lu par Nadia, puis son évaluation jointe à l'assemblée ordinaire ; contrat du syndic,
    avec forfait, suppléments et preuve d'assurance ; contrat fondé sur une décision antérieure, annoncé à tous ; seuil
    fixé par une décision prise dans KoproGo.
  - `@negative` : un seul devis au-dessus du seuil, sans motif ; contrat lié sans décision ; plusieurs devis sans
    cahier des charges.
  - `@edge` : un seul devis avec un motif, accepté, et Nadia lit le motif ; fin du contrat le jour de la fin du mandat,
    accepté ; le lendemain, il faut une décision expresse.
  - `@security` : la décision citée est de la même ACP, et non annulée ; une décision datée d'après l'inscription n'est
    pas acceptée comme antérieure ; aucun contrat sur décision antérieure sans son annonce. Défaut à remettre : chercher
    la décision citée sans regarder l'ACP.

### 5.3 : Encoder et répartir une charge
- **En tant que** comptable, **je veux** encoder une facture, **afin que** chacun connaisse sa part.
- **Exigences** : FR-031, FR-027, SEC-010, SEC-011
- **Points d'API** : `POST /acps/{acp}/charges`, `GET /acps/{acp}/charges`
- **Après** : 5.1, 5.2, 2.6
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné 100,01 € pour 1 000 quotités, alors A1 doit 16,01 €, A2, B1 et B2 16,00 €, C1 et C2 15,00 €,
  G1 et G2 3,00 €, et le total fait 100,01 €.
- **Tests** :
  - `@happy` : charge générale, puis clé « ascenseur » ; chaque part montre son calcul, sa clé et sa pièce.
  - `@negative` : facture sans pièce ; montant nul ; facture déjà inscrite comme dette de reprise.
  - `@edge` : 0,01 € ; restes égaux, l'ordre des lots de l'acte départage ; note de crédit ; procès gagné en entier par
    Nadia, elle n'en porte rien ; gagné en partie, elle participe. Au hasard : la somme des parts est toujours exacte.
  - `@security` : une part envoyée par l'écran est refusée ; « Ascenseurs Dupond » au lieu de « Ascenseurs Dupont »,
    avec un autre IBAN, est signalé comme jamais payé ; Nadia ne lit pas l'IBAN du fournisseur. Défauts à remettre :
    ignorer le champ inconnu ; ne comparer l'IBAN que si le nom est déjà connu.
- **Note** : montants TVA comprise, à confirmer par un comptable. Une charge à cheval sur une vente se prouve en 6.11.

### 5.4 : Valider ou annuler une charge
- **En tant que** syndic, **je veux** valider une charge, **afin qu'**aucune dépense ne parte sans titre.
- **Exigences** : FR-032, FR-006, SEC-003, SEC-007, SEC-009
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/validation`, `POST /acps/{acp}/charges/{charge}/annulation`
- **Après** : 5.3, 5.2, 1.9, 4.10
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une décision qui l'autorise pour un an, quand Anne valide, alors la charge cite cette
  décision ; le lendemain du terme, c'est refusé.
- **Tests** :
  - `@happy` : validation par Bruno, qui cite un budget, une décision ou un acte conservatoire ; annulation, puis
    nouvelle charge ; Anne annule le brouillon qu'elle a encodé ; Bruno annule un brouillon d'Anne ; timbres remboursés
    à Bruno, marqués « syndic » pour le conseil et le commissaire.
  - `@negative` : charge sans fondement ; décision annulée ; charge déjà annulée.
  - `@edge` : dernier jour du mandat ; deux validations en même temps, une seule passe.
  - `@security` : Anne, sans décision, ne valide pas, n'annule ni une charge validée, ni le brouillon d'une autre
    personne ; une charge validée ne se modifie pas en base. Défauts à remettre : accepter qu'Anne annule tout
    brouillon ; retirer le déclencheur de la table des charges.

### 5.5 : Préparer et constater un paiement
- **En tant que** syndic, **je veux** préparer un virement, **afin de** payer depuis le bon compte.
- **Exigences** : FR-032, FR-016, FR-026, SEC-003, SEC-011
- **Points d'API** : `POST /acps/{acp}/charges/{charge}/paiement`
- **Après** : 5.4, 2.6, 2.9, 4.10
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une charge validée, quand l'IBAN du fournisseur a changé, alors le paiement est refusé :
  on annule la charge et on en encode une nouvelle.
- **Tests** :
  - `@happy` : virement préparé avec l'IBAN validé, paiement constaté ; les 300,00 € du chauffagiste payés sans créer de
    charge : la trésorerie passe de 15 275,00 € à 14 975,00 €, les fonds ne bougent pas et personne ne reçoit de part.
  - `@negative` : dépense de réserve payée par le roulement ; charge non validée ; dette de reprise déjà payée.
  - `@edge` : charge déjà payée ; paiement constaté à une date passée ; deux paiements en même temps de la même dette, un
    seul passe ; reprise corrigée après ce paiement, la dette payée le reste.
  - `@security` : une dette de reprise ne se paie ni sur un autre IBAN que celui de sa ligne, ni sans le pouvoir de
    payer ; sans syndic, rien ne se paie ; une décision annulée ne permet plus aucun paiement ; avant la validation,
    l'IBAN changé ou jamais payé est signalé. Défauts à remettre : comparer l'IBAN des charges et pas celui des dettes de
    reprise ; reprendre un fournisseur connu avec une lettre de plus et un autre IBAN.
- **Note** : payer une dette de reprise sans charge est décidé par délégation du PO, à confirmer par un comptable.

### 5.6 : Appeler les fonds
- **En tant que** syndic, **je veux** envoyer à chacun sa part, **afin de** financer le budget voté.
- **Exigences** : FR-033, FR-046, SEC-001, SEC-019
- **Points d'API** : `POST /acps/{acp}/appels`, `GET /acps/{acp}/appels`
- **Après** : 5.1, 5.3, 2.6, 3.3
- **Couches** : toutes · **Taille** : L
- **Critère** : Quand Bruno appelle le trimestre, alors Nadia lit 504,00 €, dont 24,00 € pour la réserve, et le calcul :
  (12 000,00 € + 600,00 €) × 3 / 12 × 160 / 1 000.
- **Tests** :
  - `@happy` : appel d'avril à juin ; Nadia lit le compte de roulement, l'ACP comme bénéficiaire, la date où ce compte a
    été inscrit, une communication propre à cet appel et à son lot, et le reste dû.
  - `@negative` : budget non voté ; aucun compte inscrit pour l'ACP ; mois déjà appelé ; période qui déborde de
    l'exercice.
  - `@edge` : quatre trimestres font l'année au centime ; usufruit, chaque titulaire est averti ; appel envoyé pendant
    les sept jours d'un nouveau compte, il porte l'ancien ; un appel envoyé garde son compte, même si l'ACP en change ;
    deux appels du même mois en même temps, un seul passe.
  - `@security` : Nadia ne voit pas l'appel d'Omar ; elle lit le compte de l'ACP, jamais l'IBAN d'un fournisseur ; Karim,
    sans décision, n'appelle pas ; aucun appel ne part sans annonce, ni sans la date du compte. Défauts à remettre : se
    servir du nouveau compte le sixième jour ; composer l'appel sans `compte_inscrit_le`.
- **Note** : le renvoi sur un nouveau compte est dans 5.13. Un lot vendu entre deux appels se prouve en 6.11.

### 5.7 : Constater les paiements reçus
- **En tant que** comptable, **je veux** inscrire un paiement reçu, **afin que** les soldes soient à jour.
- **Exigences** : FR-034, SEC-007
- **Points d'API** : `POST /acps/{acp}/encaissements`, `POST /acps/{acp}/encaissements/{encaissement}/annulation`
- **Après** : 5.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Paul qui paie 600,00 € pour un appel de 504,00 €, alors son avoir est de 96,00 €, et l'appel
  suivant de 504,00 € ne laisse que 408,00 € à payer.
- **Tests** :
  - `@happy` : paiement exact, avec la communication de l'appel ; paiement partiel, le reste est exact.
  - `@negative` : montant nul ; date à venir ; lot inconnu.
  - `@edge` : même lot, même date et même montant deux fois, le second est accepté et signalé ; dans un même appel, le
    roulement s'éteint avant la réserve ; paiement mal attribué, corrigé par un mouvement contraire, qui refait l'ordre
    des dettes éteintes.
  - `@security` : un encaissement ne se modifie pas en base ; Anne, si sa délégation ne porte pas l'encodage, n'encode
    pas ; Nadia ne lit pas ce qu'a payé Paul. Défaut à remettre : corriger la ligne au lieu d'ajouter le mouvement
    contraire.
- **Note** : l'ordre des dettes est décidé par délégation du PO, à confirmer par un comptable. L'argent sans lot et le
  remboursement d'un avoir sont dans 5.14.

### 5.8 : Comprendre ma part
- **En tant que** copropriétaire, **je veux** mon décompte expliqué, **afin de** le vérifier à la main.
- **Exigences** : FR-031, FR-033, FR-034, SEC-001
- **Points d'API** : `GET /acps/{acp}/ma-part`
- **Après** : 5.7, 5.4
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Nadia ouvre sa part, alors chaque ligne montre la charge, la clé, le calcul et la pièce, et chaque
  appel dit ce qui en reste dû, dont la part de réserve.
- **Tests** :
  - `@happy` : décompte de Nadia, refait à la main : départ, plus payé, moins appelé.
  - `@negative` : personne sans lot dans l'ACP.
  - `@edge` : Bruno, deux lots, un avoir sur l'un et une dette sur l'autre, aucune compensation automatique ; charge
    annulée, visible avec sa correction ; ACP sans aucune charge.
  - `@security` : jamais la part d'un autre ; Paul, sous son titre de conseil, n'obtient pas la sienne ; l'IBAN d'un
    fournisseur n'y est pas. Défaut à remettre : prendre la personne dans l'adresse, pas dans la session.
- **Note** : l'absence de compensation entre deux lots est à confirmer par un comptable. Le décompte de l'ancien
  copropriétaire est dans 6.11.

### 5.9 : Rendre les comptes
- **En tant que** commissaire aux comptes, **je veux** un état simplifié complet, **afin de** contrôler avant
  l'assemblée.
- **Exigences** : FR-035, SEC-007, SEC-014, SEC-022
- **Points d'API** : `POST /acps/{acp}/exercices/{exercice}/rapports`, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 5.5, 5.8, 5.10, 5.12, 5.13, 5.14
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné 12 000,00 € appelés hors réserve et 11 000,00 € de charges, quand l'exercice approuvé se
  ferme, alors 1 000,00 € sont rendus aux lots, le roulement passe de 4 000,00 € à 3 000,00 € et la réserve reste à
  12 600,00 €.
- **Tests** :
  - `@happy` : rapport du commissaire, lu avec les comptes : qui, quand, quel avis ; exercice approuvé puis fermé ; export
    en CSV et en JSON, chaque mouvement dit son origine : lot, charge, appel, nature, fondement.
  - `@negative` : clôture avec une charge en brouillon, le refus dit de la valider ou de l'annuler ; clôture sans la
    décision qui approuve les comptes.
  - `@edge` : écart nul ; écart réclamé ; facture arrivée après la clôture, portée sur l'exercice ouvert ; vingt lots
    atteints en cours d'exercice, il se termine en régime simplifié. À toute date, l'égalité tient.
  - `@security` : conseil et commissaire lisent tout et n'écrivent que leur rapport ; le syndic n'en dépose pas ; un
    fournisseur nommé `=1+1` ne devient pas une formule dans le CSV ; l'export ne contient pas l'IBAN d'un
    copropriétaire remboursé. Défauts à remettre : écrire les cellules sans les neutraliser ; ouvrir le dépôt d'un
    rapport au syndic.
- **Note** : l'écart à la clôture est décidé par délégation du PO, à confirmer par un comptable. **Question ouverte** au
  Product Manager : l'exemple d'exercice clos avec `regularisations`. L'écart du vendeur et de l'acheteur est dans 6.11.

### 5.10 : Repartir des soldes repris
- **En tant que** copropriétaire, **je veux** voir mon solde de départ, **afin de** le contester s'il est faux.
- **Exigences** : FR-016, FR-034, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, ceux de 2.8, 5.1 et 5.8
- **Après** : 5.8, 2.9
- **Couches** : domain, application, écran · **Taille** : S
- **Critère** : Étant donné 25,00 € dus par Nadia au départ et un appel de 504,00 €, quand Nadia paie 504,00 €, alors
  les 25,00 € s'éteignent d'abord, et il reste 25,00 € : 1,00 € de roulement et 24,00 € de réserve.
- **Tests** :
  - `@happy` : solde de Nadia repris, avec sa pièce, puis premier appel et ce paiement.
  - `@negative` : mouvement daté d'avant la reprise.
  - `@edge` : solde nul ; avoir au départ, il s'impute sur le premier appel ; solde corrigé par une nouvelle reprise,
    l'ancien reste visible à côté.
  - `@security` : Nadia lit les dettes reprises de l'ACP sans l'IBAN des créanciers, et jamais le solde de départ
    d'Omar. Défaut à remettre : rendre la ligne de dette entière à tous.

### 5.11 : Montrer que l'ACP compte
- **En tant que** PO, **je veux** voir le flux 4 en entier, **afin de** juger l'incrément 3.
- **Exigences** : FR-016, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, SEC-001
- **Points d'API** : aucun
- **Après** : 5.9
- **Couches** : écran, tests · **Taille** : M
- **Critère** : Quand Anne encode et que Bruno valide et appelle, alors la part de Nadia tombe juste au centime.
- **Tests** :
  - `@happy` : les parcours 4, 9 et 10 de [parcours.json](../parcours.json), avec un compte par rôle ; les quatre lignes
    de la table de FR-034 se retrouvent à l'écran ; le flux 4 est filmé.
  - `@negative` : une erreur corrigée par annulation, visible de tous les titres concernés.
  - `@edge` : cinq ans d'histoire, lectures sous 300 ms ; écran de 360 px.
  - `@security` : Omar cherche la part de Nadia par chaque page et chaque route des comptes. Défaut à remettre : retirer
    la politique de lignes de la table des appels.
- **Attention** : un professionnel relit le décompte avant de fermer l'incrément.

### 5.12 : Reprendre un budget déjà voté
- **En tant que** syndic, **je veux** inscrire le budget voté avant l'arrivée de l'ACP, **afin d'**appeler sans attendre
  une assemblée.
- **Exigences** : FR-030, FR-046, SEC-007, SEC-027
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/budgets`
- **Après** : 5.1, 3.3
- **Couches** : domain, application, écran · **Taille** : S
- **Critère** : Quand Bruno inscrit le budget 2027 avec son PV, alors il est voté aussitôt, affiché « décision
  antérieure », et tous les copropriétaires en sont prévenus.
- **Tests** :
  - `@happy` : budget antérieur ordinaire, puis extraordinaire ; il permet d'appeler.
  - `@negative` : sans PV ; avec un point et une décision antérieure à la fois.
  - `@edge` : PV de la veille de l'inscription, accepté ; même PV pour les deux budgets, deux annonces.
  - `@security` : une décision datée d'après l'inscription n'est pas acceptée comme antérieure ; le PV est lisible de
    tous ; si l'annonce ne peut pas s'écrire, le budget n'est pas inscrit. Défaut à remettre : écrire l'annonce après
    le budget, hors de sa transaction.

### 5.13 : Renvoyer un appel sur un nouveau compte
- **En tant que** syndic, **je veux** renvoyer les appels non soldés quand l'ACP change de compte, **afin que** personne
  ne paie sur l'ancien.
- **Exigences** : FR-033, FR-046, SEC-019
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/appels`
- **Après** : 5.6, 5.7, 5.10
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné Omar, qui n'a rien payé, et Nadia, qui a payé 479,00 € de son appel, quand Bruno renvoie,
  alors Omar reçoit 472,50 €, dont 22,50 € de réserve, et Nadia 25,00 €, dont 24,00 €. Les comptes ne changent pas.
- **Tests** :
  - `@happy` : les deux renvois, annoncés avec leur raison ; avant et après, 15 378,99 € et 2 671,00 € font 5 899,99 € et
    12 150,00 €, soit 18 049,99 €.
  - `@negative` : appel soldé ; appel déjà renvoyé ; appel dont le compte sert encore.
  - `@edge` : sixième jour refusé, septième accepté ; l'appel renvoyé garde son rang parmi les dettes ; Nadia paie avec
    l'ancienne communication, son lot est reconnu et rien n'est compté deux fois.
  - `@security` : sans le pouvoir d'appeler, aucun renvoi ; aucun ne part sans annonce. Défaut à remettre : renvoyer
    sans prévenir que le compte a changé.
- **Note** : le renvoi est décidé par délégation du PO, à confirmer par un comptable.

### 5.14 : Encaisser sans lot et rembourser un avoir
- **En tant que** syndic, **je veux** inscrire l'argent qui ne vient d'aucun lot et rendre un avoir, **afin que** les
  comptes disent tout.
- **Exigences** : FR-034, SEC-003, SEC-015, SEC-018
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/encaissements`
- **Après** : 5.7, 5.10
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné l'avoir de 96,00 € de Paul, quand Bruno le rembourse sur pièce, alors la trésorerie passe de
  15 978,99 € à 15 882,99 €, les fonds ne bougent pas, et le conseil voit le mouvement sans le compte de Paul.
- **Tests** :
  - `@happy` : assureur, 350,00 € au roulement ; banque, 12,34 € d'intérêt sur la réserve ; loyer du jardin payé par Lin,
    qui n'éteint pas ses appels ; virement entre les deux comptes de l'ACP.
  - `@negative` : sans payeur ou sans nature ; lot et payeur ensemble ; remboursement sans pièce, sans IBAN pour un
    virement, ou de 96,01 €.
  - `@edge` : 200,00 € dus par un tiers avant KoproGo, la créance baisse et les fonds ne bougent pas ; avoir exact
    remboursé ; appel envoyé entre-temps, l'avoir a baissé et le remboursement est refusé ; réserve de 24,00 € non payée,
    rien n'est à virer.
  - `@security` : avec un code de plus de quinze minutes, aucun remboursement ; Anne, qui encode, ne rembourse pas ; sans
    syndic, personne ; l'IBAN de Paul ne sort ni à l'écran d'un autre, ni dans une erreur. Défauts à remettre : garder
    une session d'une heure pour ce geste ; ouvrir le remboursement au pouvoir d'encoder.
- **Note** : garder l'argent sans lot dans le fonds, rembourser un avoir et le loyer payé par un copropriétaire sont
  décidés par délégation du PO, à confirmer par un comptable. Le refus au syndic échu se prouve en 6.1.
