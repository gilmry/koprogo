# Epic 6 : L'ACP dure

Incrément 4. Les moments où tout se perd d'habitude.

### 6.1 : Vivre avec un mandat échu
- **En tant que** copropriétaire, **je veux** qu'un syndic échu garde le strict nécessaire, **afin que** l'ACP
  continue sans le laisser s'installer.
- **Exigences** : FR-008, FR-032, FR-033, FR-034, FR-035, SEC-003
- **Points d'API** : aucun nouveau
- **Après** : 5.11
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné le mandat de Bruno échu la veille, quand la chaudière casse, alors Bruno encode, valide et
  paie la réparation, avec un motif visible de tous. Hors convocation, urgence, reprise et transmission, tout lui est
  refusé.
- **Tests** :
  - `@happy` : mode restreint, copropriétaires prévenus, facture d'un contrat en cours payée, puis renouvellement ;
    pendant ce temps, Nadia paie son appel, et Karim, comptable externe, inscrit ce paiement à sa vraie date.
  - `@negative` : paiement non urgent ; urgence sans motif ; appel de fonds ; avoir à rembourser ; clôture d'un
    exercice ; paiement reçu de Nadia encodé par Bruno : à chaque fois, c'est refusé, le refus cite la règle M3, et
    les comptes ne changent pas.
  - `@edge` : dernier jour du mandat, tout passe, le lendemain, non ; échéance pendant une séance ouverte, Bruno la
    termine, car l'assemblée lui reste permise ; mandat échu dès la reprise, mode restreint aussitôt.
  - `@security` : la délégation d'Anne s'éteint le même jour, même si sa session est ouverte ; Bruno, sous son titre
    échu, n'encode rien d'ordinaire. Défaut à remettre : garder l'état du titre en mémoire pendant la session.
- **Note** : l'étendue de ce que garde un syndic échu est à confirmer par un juriste. Il ne constate aucune vente
  non plus : cela se prouve en 6.10.

### 6.2 : Sortir d'une absence de syndic
- **En tant que** copropriétaire, **je veux** que l'ACP nomme un syndic elle-même, **afin de** ne pas rester
  bloquée.
- **Exigences** : FR-008, FR-021, FR-022, FR-034, SEC-003, SEC-015, SEC-018
- **Points d'API** : aucun nouveau, ceux de l'assemblée
- **Après** : 6.1
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Étant donné une ACP sans syndic, quand Paul convoque au nom du conseil, alors il écrit le seul point
  permis, tient la séance, puis dépose les procurations et le PV signé qui nomme Claire.
- **Tests** :
  - `@happy` : Paul lit les noms à convoquer, convoque, tient la séance sans second facteur, dépose le PV ; Sofia
    confirme Claire, avec un code récent ; Claire inscrit en mai un paiement reçu en avril, daté d'avril.
  - `@negative` : un second point ; un autre objet que la nomination ; Nadia, qui n'a pas convoqué, note un vote : à
    chaque fois, c'est refusé et rien n'est inscrit.
  - `@edge` : pas de conseil, le président de la dernière assemblée convoque ; aux Bornes, ni conseil, ni président
    connu, L1 et L2 ont 200 quotités et convoquent, L1 seul, à 199, est refusé ; quorum manqué, une seconde séance
    se tient quinze jours après, pour ce seul point.
  - `@security` : aucun paiement ne part ; le PV déposé, Claire n'a aucun droit tant que Sofia n'a pas confirmé ;
    Paul ne voit aucune adresse parmi les destinataires, puis plus aucun nom une fois le PV transmis, et ne note
    plus rien, même avec sa session encore ouverte ; il ne tient aucune autre assemblée ; le conseil ne reçoit aucun
    autre pouvoir du syndic. Défauts à remettre : laisser ouverte la lecture des noms après le PV transmis ; ouvrir
    le titre de Claire dès le dépôt du PV ; garder le droit de Paul jusqu'à la fin de sa session.
- **Note** : que la personne qui convoque lise ces noms est décidé par délégation du PO, **à relire par le PO**. Que
  Paul n'ait pas besoin d'un second facteur est voulu : son droit ne vaut que pour cette séance. Pour poster, elle
  demande la liste des participants sous son titre de copropriétaire.

### 6.3 : Ouvrir la passation
- **En tant que** nouveau syndic, **je veux** trouver le dossier et ce qui lui manque, **afin que** rien ne se perde.
- **Exigences** : FR-042, SEC-001, SEC-003
- **Points d'API** : `GET /acps/{acp}/passations/{passation}`
- **Après** : 6.1
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand le mandat de Bruno est clos, alors une passation s'ouvre, Claire y lit les douze éléments déjà
  remplis avec ce que KoproGo possède, ce qui manque, et l'échéance de trente jours.
- **Tests** :
  - `@happy` : de Bruno à Claire, sans qu'aucune donnée bouge : statuts, ROI, PV, registre, comptes, relevés bancaires,
    contrats, assurances, sinistres, litiges, participants, affectation des sommes ; Karim garde son accès.
  - `@negative` : Karim, comptable externe, demande la passation : c'est refusé et rien n'en est lu ; passation
    demandée pour une ACP dont le mandat est en cours, refusée comme un objet inconnu, et aucune ne s'ouvre.
  - `@edge` : trentième jour, aucune alerte, trente et unième, le retard est affiché ; mandat clos le jour où
    l'autre commence, une seule passation s'ouvre ; élément vide, listé comme manquant.
  - `@security` : Bruno, comme syndic sortant, ne lit rien de ce qui suit son départ ; comme copropriétaire, il garde
    tous ses droits. Défaut à remettre : filtrer sur la personne au lieu du titre présenté.

### 6.4 : Répondre avant la vente
- **En tant que** syndic, **je veux** donner les six informations dans les délais, **afin que** la vente se passe bien.
- **Exigences** : FR-043, SEC-001, SEC-014
- **Points d'API** : `POST /acps/{acp}/ventes`, `GET /acps/{acp}/ventes/{vente}`
- **Après** : 5.11
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné la demande reçue pour le lot A2, quand Bruno ouvre la vente, alors le produit remplit ce
  qu'il sait des six informations et affiche l'échéance de quinze jours.
- **Tests** :
  - `@happy` : fonds de roulement et de réserve, arriérés et frais, appels pour la réserve, procédures en cours, PV et
    décomptes, dernier bilan ; Bruno complète, Nadia lit son dossier.
  - `@negative` : lot inconnu ; élément sans montant, ni pièce, ni explication : à chaque fois, c'est refusé et
    aucun dossier de vente n'est ouvert ni complété.
  - `@edge` : quinzième jour, aucune alerte, seizième, le retard est affiché ; vente sans aucun arriéré, le dossier
    dit 0,00 € ; lot sans procès en cours, le dossier le dit.
  - `@security` : Omar ne lit pas la vente de Nadia ; Sofia ne voit ni la vente, ni les six informations ; la
    correspondance d'avocat n'entre jamais dans le dossier. Défaut à remettre : rendre à Sofia la vente en cours avant
    l'acte.
- **Note** : le module `dossier` conduit la vente. Il demande les montants à `comptes`. Le contenu du dossier est à
  confirmer par un juriste.

### 6.5 : Ouvrir un dossier au notaire
- **En tant que** notaire, **je veux** un lien vers le dossier, **afin de** préparer l'acte sans compte.
- **Exigences** : FR-043, FR-015, FR-050, SEC-013, SEC-015, SEC-018
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/lien`, `DELETE /acps/{acp}/ventes/{vente}/lien`, `GET /liens/{jeton}`
- **Après** : 6.9, 2.7, 1.14
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand le notaire ouvre le lien, alors il voit ce dossier seul, tel qu'il était à la création, et
  l'ouverture est inscrite.
- **Tests** :
  - `@happy` : lien créé pour les informations, ouvert, une pièce téléchargée, puis retiré ; second lien pour les
    relevés, avec la liste des participants que le notaire a demandée, et cette demande est inscrite.
  - `@negative` : lien expiré, retiré ou inconnu : c'est refusé, avec la même réponse, rien du dossier ne se lit et
    il ne change pas.
  - `@edge` : lien demandé pour trente jours, accepté, pour trente et un, refusé ; nouveau lien, l'ancien s'éteint ;
    pièce ajoutée après la création, absente du dossier ; accès de Bruno fermé, les liens créés sous cet accès sont
    refusés dans chacune de ses ACP, et celui de Claire sert encore.
  - `@security` : jeton deviné ou modifié ; pièce d'un autre dossier refusée ; sans demande du notaire, aucun nom de
    participant ; après une ouverture, puis une erreur, le jeton est cherché dans tous les journaux et n'y est pas ;
    un code de plus de quinze minutes ne crée aucun lien. Défauts à remettre : écrire le chemin entier dans le
    journal des erreurs ; accepter un lien sans fin ; ne retirer les liens d'un accès fermé que dans la première
    ACP ; retirer tous les liens de l'ACP.
- **Note** : la page lit le jeton après « # ». Le masquage par l'entrée dépend de Sluis (ADR 0071) : il se prouve en
  recette, pas ici.

### 6.6 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était, **afin de** comprendre une
  décision ancienne.
- **Exigences** : FR-044, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, les lectures acceptent une date
- **Après** : 6.3, 6.12, 2.3
- **Couches** : application, adapter, écran · **Taille** : M
- **Critère** : À la date de l'assemblée, Paul voit les lots, les titulaires et les titres de ce jour, et les
  corrections faites depuis sont signalées.
- **Tests** :
  - `@happy` : état du 12 mars, lu avant puis après la vente de A2 : le même, et Nadia y détient A2.
  - `@negative` : date future : c'est refusé et aucun état n'est rendu ni changé.
  - `@edge` : date d'avant l'inscription, rien à montrer, et l'écran le dit ; jour d'un changement de syndic, les
    deux titres se lisent avec leurs dates.
  - `@security` : la lecture passée suit les droits d'aujourd'hui : Nadia, qui a vendu, ne lit pas l'ACP à une date où
    elle détenait A2. Défaut à remettre : chercher le titre à la date demandée au lieu d'aujourd'hui.

### 6.7 : Montrer que l'ACP dure
- **En tant que** PO, **je veux** voir les flux 5, 6 et 7 en entier, **afin de** juger la 0.1.0.
- **Exigences** : FR-004, FR-006, FR-008, FR-021, FR-042, FR-043, FR-045, FR-050, SEC-001, SEC-007, SEC-015,
  SEC-017, SEC-024
- **Points d'API** : aucun
- **Après** : 6.2, 6.5, 6.6, 6.8, 6.13, 6.14
- **Couches** : écran, tests · **Taille** : L
- **Critère** : Les Tilleuls changent de syndic sans perdre une donnée, et les sept flux passent.
- **Tests** :
  - `@happy` : les douze parcours de [parcours.json](../parcours.json), avec un compte par rôle ; les flux 5, 6 et 7 sont
    filmés.
  - `@negative` : une règle du modèle visée par la 0.1.0 sans son test : la release est refusée et rien n'est
    publié ; journal absent après une restauration, ou geste de la commande listé que l'exploitant n'a pas confirmé
    avoir refait : la réouverture est refusée et la marque reste.
  - `@edge` : une sauvegarde des Tilleuls restaurée rend la même ACP et une chaîne intacte ; les effacements et les
    accès fermés depuis sont rejoués avant la réouverture ; un second facteur retiré et une administratrice ajoutée
    sont dans la liste, l'exploitant les refait avant de rouvrir ; une fiche modifiée est dans la même liste, le
    service rouvre, puis Sofia refait le geste ; rien depuis la sauvegarde, la liste est vide et le dit ; base de
    `mesure` complétée des ventes et des passations, aucune réponse ne dépasse 1 000 000 octets.
  - `@security` : les 28 exigences SEC ont leur test, et chacun échoue quand on remet son défaut (sécurité, § 5) ;
    ni le journal, ni la liste ne contiennent un nom, un courriel, une adresse ou un motif ; revue par un agent
    neuf, sans contexte. Défaut à remettre : retirer un seul de ces tests, la release est refusée.
- **Attention** : publier la 0.1.0 reste une décision du PO.

### 6.8 : Remettre le dossier
- **En tant que** syndic sortant, **je veux** compléter et remettre le dossier, **afin de** finir mon mandat en règle.
- **Exigences** : FR-042, SEC-003, SEC-007
- **Points d'API** : `POST /acps/{acp}/passations/{passation}/remise`
- **Après** : 6.3, 4.9
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné le dossier des sinistres absent, quand Bruno remet sans pièce ni explication, alors c'est
  refusé, et l'élément manquant est nommé.
- **Tests** :
  - `@happy` : Bruno ajoute les relevés bancaires, explique ce qu'il n'a jamais reçu, remet ; Claire lit tout.
  - `@negative` : remise déclarée complète avec une pièce obligatoire absente ; seconde remise : à chaque fois,
    c'est refusé et la passation ne change pas.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit et lit ; remise faite le trente et
    unième jour, acceptée avec son retard affiché.
  - `@security` : une fois le dossier remis, Bruno ne peut plus rien sous ce titre ; Claire ne remet pas à la place de
    Bruno ; la remise ne se modifie pas en base. Défaut à remettre : laisser le titre clos agir après la remise.

### 6.9 : Donner les relevés à l'acte
- **En tant que** syndic, **je veux** donner les quatre relevés au notaire, **afin que** l'acte partage bien les dettes.
- **Exigences** : FR-043, FR-027, SEC-014
- **Points d'API** : aucun nouveau, ceux de 6.4
- **Après** : 6.4
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné la demande des relevés sur la même vente, quand Bruno la note, alors le produit prépare les
  quatre relevés, dit de quoi chaque montant est fait, et affiche l'échéance de trente jours.
- **Tests** :
  - `@happy` : dépenses décidées avant, appels approuvés et urgents, acquisitions de parties communes, dettes de litiges.
  - `@negative` : relevé sans montant, ni pièce, ni explication : c'est refusé et les relevés déjà donnés ne
    changent pas.
  - `@edge` : relevés demandés sans que les informations l'aient été, la vente s'ouvre avec eux seuls ; décès au
    lieu d'une vente, les mêmes relevés se donnent ; appel voté entre la première demande et l'acte, il figure dans
    les relevés ; trentième jour, aucune alerte, trente et unième, le retard est affiché.
  - `@security` : une seconde demande complète la vente ouverte et ne montre rien d'un autre lot ; la partie adverse d'un
    litige n'en lit pas les pièces par ce chemin. Défaut à remettre : joindre toutes les pièces du litige au relevé.

### 6.10 : Constater l'acte de vente
- **En tant que** syndic, **je veux** noter l'acte de vente et ses dates, **afin que** chacun puisse refaire son calcul.
- **Exigences** : FR-043, FR-008, SEC-002, SEC-003, SEC-014, SEC-020
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.9, 4.5
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné le compromis du 10 avril 2027 et l'assemblée du 20 mai, quand Bruno constate l'acte du
  15 juin et dit qu'Ida avait procuration, alors le dossier garde ces dates et cette procuration, et rien ne change
  encore : Nadia reste titulaire de A2.
- **Tests** :
  - `@happy` : acte constaté avec sa pièce, le jour de la jouissance et un accord contraire noté ; l'écran conseille
    à Bruno l'avis du notaire, ou l'acte avec le prix masqué, et lui dit qu'une erreur de date ou de procuration ne
    se corrige plus une fois la vente confirmée, et que les comptes ne changeront pas pour elle.
  - `@negative` : sans date d'acte, ou sans la pièce ; vente sans compromis, ou compromis daté d'après l'acte ;
    décès avec un compromis ; donation sans compromis, avec une assemblée « entre les deux » ; assemblée du 20 mai
    oubliée, le refus la nomme (`regle_non_respectee`, exemple « assemblee_oubliee » de la route `transfert`) ;
    assemblée d'une autre ACP ; acte daté de la veille de la reprise (`regle_non_respectee`, exemple
    « avant_la_reprise » de la même route) ; constat envoyé par Bruno, son mandat échu (`titre_insuffisant`, exemple
    « mandat_echu », règle M3) : à chaque fois, c'est refusé, aucun constat n'est inscrit et Nadia reste titulaire.
  - `@edge` : assemblée tenue le jour du compromis ou de l'acte, le dossier la demande ; procuration déclarée et
    inscrite, ou ni l'une ni l'autre, aucun signalement ; déclarée sans être inscrite, ou inscrite sans être
    déclarée, l'écart est signalé et l'acte est constaté ; procuration notariée encore valable, elle compte comme
    inscrite ; procuration inscrite à « Ida Exemples », le nom diffère et l'écart est signalé ; deux acquéreurs,
    leurs droits se notent ; acte daté du jour même de la reprise, accepté ; un syndic provisoire est désigné après
    l'acte, il le constate à sa vraie date.
  - `@security` : Bruno voit l'assemblée en cause, Sofia voit seulement qu'une procuration est à vérifier, et ce
    signalement ne lui ouvre ni la séance, ni le dossier ; ni Nadia, ni Paul, ni le commissaire ne le voient ; Bruno
    envoie l'adresse et le courriel d'Ida, puis ne relit que son nom et son droit, comme le notaire par son lien.
    Défauts à remettre : refuser le constat en cas d'écart ; rendre le signalement à tout lecteur des lots ;
    accepter le constat d'un syndic échu.
- **Note** : le module `dossier` conduit la vente. Comparer les procurations et signaler l'écart sans bloquer sont
  décidés par délégation du PO, la comparaison à confirmer par un juriste. Que Bruno et Sofia voient chacun leur
  part du signalement est décidé par délégation du PO, **à relire par le PO**. Deux limites de la 0.1.0, décidées
  par délégation du PO : un acte d'avant la reprise n'est pas géré ; sans syndic en fonction, personne ne constate
  une vente, elle se constate dès qu'un syndic est désigné et vaut au jour de l'acte, à confirmer par un juriste.
  Remplacer un constat est en 6.15, la confirmation en 6.12, ce que la procuration change aux montants en 6.13.

### 6.15 : Remplacer un constat, ou le dire sans suite
- **En tant que** syndic, **je veux** corriger ou retirer mon constat avant sa confirmation, **afin que**
  l'administratrice ne confirme que le bon.
- **Exigences** : FR-043, SEC-007, SEC-009, SEC-014, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.10
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné le constat du 15 juin qui attend sa confirmation, quand Bruno le dit sans suite avec un
  motif, alors plus rien n'est à confirmer, Nadia reste titulaire, et la vente reste ouverte.
- **Tests** :
  - `@happy` : un second constat remplace le premier, personne n'est prévenu, et Bruno relit l'ancien ; un constat
    sans suite, puis un nouveau constat, accepté.
  - `@negative` : constat sans suite sans motif (`champ_invalide`, exemple « motif_absent » du contrat) ; sans suite
    alors qu'aucun constat n'attend, ou une seconde fois (`regle_non_respectee`, exemple « aucun_constat ») : à
    chaque fois, c'est refusé, et ni la vente, ni le constat en cours ne changent.
  - `@edge` : deux constats envoyés ensemble, l'un après l'autre, et le dernier seul est à confirmer ; la même pièce
    citée par les deux constats, elle reste lisible à Sofia.
  - `@security` : le constat remplacé ou dit sans suite, les coordonnées d'Ida n'existent plus en base et sa pièce
    est fermée à Sofia ; Bruno seul relit les anciens constats et le motif, sans adresse ni courriel ; Sofia, Nadia
    et Paul ne voient pas qu'ils ont existé ; l'ancien constat ne se modifie pas en base. Défauts à remettre :
    garder les coordonnées du constat remplacé ; montrer les constats remplacés, ou le motif, à tout lecteur de la
    vente ; laisser la pièce ouverte à Sofia après un constat sans suite.
- **Note** : décidé par délégation du PO. Confirmer un constat remplacé se refuse en 6.12, la clôture qui n'attend
  plus se prouve en 6.18.

### 6.11 : Séparer les comptes du vendeur et de l'acheteur
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** mon seul décompte, **afin de** savoir ce que je dois ou
  ce qu'on me doit.
- **Exigences** : FR-043, FR-034, FR-033, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, ceux de 5.7 et 5.8
- **Après** : 6.12, 5.8, 5.14
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Quand la vente de A2 est confirmée, alors Nadia lit 480,00 € de roulement rendus, soit 160 millièmes
  des 3 000,00 € permanents, et Ida, partie de zéro, 480,00 € appelés à l'entrée, avec le compte où les payer et le
  reste dû. La réserve ne bouge pas.
- **Tests** :
  - `@happy` : les quatre premières lignes de la table de FR-043 : Nadia, au jour de l'acte puis remboursée, finit à
    0,00 € ; Ida, au jour de l'acte puis fin décembre, finit à 0,00 €.
  - `@negative` : paiement après l'acte au nom d'une personne qui n'a jamais détenu ce lot : c'est refusé et aucun
    solde ne change.
  - `@edge` : appel ordinaire de 504,00 € envoyé le 20 juin, vente confirmée le 25 : impayé, Nadia a 480,00 € et Ida
    doit 984,00 €, payé par Nadia, elle a 984,00 € et Ida doit 984,00 € ; le même envoyé le 14 juin reste à Nadia,
    envoyé le 15, il passe à Ida ; paiement du 10 juin encodé le 20, il est à Nadia ; appel payé par Ida avant la
    confirmation et inscrit au nom de Nadia, Bruno le contre-passe et le réinscrit au nom d'Ida, qui ne paie pas
    deux fois ; Nadia paie une dette après l'acte, son solde bouge, celui d'Ida non ; Ida avait déjà un lot, le
    départ de ce lot ne change pas ; donation, ni date de compromis ni procuration dans les deux décomptes.
  - `@security` : après l'acte, Nadia ne lit ni les pièces, ni les comptes, ni ce que doit ou paie Ida ; Ida ne lit
    pas les paiements de Nadia, et l'identifiant de l'appel de Nadia lui répond comme un appel inconnu ; Nadia lit
    son appel passé, pour zéro, sans rien qui mène au nouveau ; toutes deux lisent les mêmes dates et les mêmes
    procurations, sans aucun montant de l'autre ; toute autre lecture sous le titre clos est refusée. Défauts à
    remettre : filtrer le décompte sur le lot et non sur la personne titulaire ; ajouter à ces dates un montant de
    l'autre ; rendre `remplace_par` à Nadia ; ouvrir à Ida l'appel cité dans `remplace`.
- **Note** : les exemples du contrat `vendeur_appel_passe`, `acheteur_appel_passe` et `appel_ordinaire_tardif`
  servent de données de test. Le décompte de l'ancien copropriétaire, et la lecture par les deux des dates et des
  procurations retenues, sont décidés par délégation du PO, **à relire par le PO** et à confirmer par un juriste. Le
  roulement au jour de l'acte est à confirmer par un juriste. La base du roulement rendu, l'appel tardif et le
  départ à zéro sont à confirmer par un comptable. Les charges et les écarts sont dans 6.17, une vente apprise après
  une clôture dans 6.19, les frais extraordinaires dans 6.13, l'acte rectificatif dans 6.14.

### 6.12 : Confirmer la vente
- **En tant qu'**administratrice, **je veux** confirmer l'acte que j'ai lu, **afin que** le lot change de mains une
  seule fois.
- **Exigences** : FR-043, FR-013, FR-004, FR-033, SEC-003, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.15, 2.4, 1.6, 1.15, 5.7
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté par Bruno, quand Sofia le lit et confirme ce constat,
  alors Ida est titulaire de A2 à cette date, le titre de Nadia se clôt, et toutes deux sont prévenues.
- **Tests** :
  - `@happy` : acte lu puis confirmé, par la route de 2.4 ; l'écran dit à Sofia, avant sa confirmation, que les
    dates et la procuration ne se corrigeront plus ; un appel ordinaire envoyé à Nadia après l'acte passe à Ida au
    même instant.
  - `@negative` : vente sans acte constaté ; vente sans dire quel constat est confirmé ; constat remplacé depuis la
    lecture, par un autre constat ou par un constat sans suite (`etat_change`) ; Sofia achète le lot et reste seule
    administratrice : à chaque fois, c'est refusé, rien n'est confirmé et Nadia reste titulaire ; nouveau constat de
    Bruno, ou constat sans suite, après la confirmation (`etat_change`) : c'est refusé, Ida reste titulaire et les
    montants ne changent pas.
  - `@edge` : erreur sur la date de l'acte, du compromis ou de la jouissance, ou sur une procuration, vue après la
    confirmation : les comptes ne changent pas, et pour ces erreurs seules ; courriel d'Ida déjà sur la fiche d'une
    autre personne, la vente se confirme et Ida est inscrite sans courriel ; Ida est cette personne, Sofia vise sa
    fiche et la vente se confirme ; Ida n'a pas utilisé son lien, ce qui s'adresse à elle est à envoyer sur papier ;
    Sofia achète le lot, une autre administratrice, ajoutée en 1.15, confirme ; décès, avec deux héritiers en
    indivision, les deux deviennent titulaires ; Nadia détient un autre lot, elle garde son titre ; une procuration
    à vérifier est signalée, Sofia confirme quand même et les montants suivent la déclaration ; deux confirmations
    en même temps, une seule passe ; remplacement et confirmation en même temps, un seul passe et l'autre est
    refusé.
  - `@security` : Sofia lit cet acte et lui seul, puis plus rien une fois la confirmation donnée ; elle ne confirme
    pas une vente dont elle est l'acquéreuse ; avec un code de plus de quinze minutes, elle ne confirme pas ; un
    appel qui ne peut pas passer, rien n'est confirmé ; Ida ne voit rien avant ; Marc cède sa part de C2, sa session
    déjà ouverte ne lit plus les appels suivants ; les coordonnées d'Ida se lisent chez Sofia jusqu'à la
    confirmation, puis leur ligne n'existe plus en base ; sans confirmation, elles se lisent au quatre-vingt-dixième
    jour du constat qui les porte et sont effacées au quatre-vingt-onzième ; un courriel préparé ne remplace pas
    celui d'une personne déjà inscrite. Défauts à remettre : confirmer le dernier constat sans comparer
    l'identifiant ; lire le dernier constat avant de prendre le verrou de l'ACP ; faire passer les appels hors de la
    transaction ; garder l'état du titre en mémoire pendant la session ; laisser l'acte lisible après la
    confirmation ; garder les coordonnées après elle ; écrire le courriel préparé dans la fiche existante.
- **Note** : que l'administratrice lise l'acte de vente est validé par le PO. Confirmer un constat précis, et ne
  plus rien corriger ensuite, est décidé par délégation du PO, la seconde règle à confirmer par un juriste et par un
  comptable. Le module `statuts` inscrit le titulaire. Ce que la confirmation revérifie est dans 6.16, les montants
  de chacune dans 6.11.

### 6.16 : Revérifier un constat avant de le confirmer
- **En tant qu'**administratrice, **je veux** que ma confirmation soit refusée si le constat ne tient plus, **afin
  de** ne pas inscrire un titulaire sur des faits dépassés.
- **Exigences** : FR-043, FR-016, SEC-002, SEC-009, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions` et `POST /acps/{acp}/reprise`
- **Après** : 6.12, 2.9, 4.5
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné le constat du 15 juin et une assemblée du 20 mai inscrite après lui, quand Sofia
  confirme, alors c'est refusé, le refus dit le jour de cette assemblée, et Nadia reste titulaire.
- **Tests** :
  - `@happy` : constat remplacé par Bruno, avec la procuration pour le 20 mai, puis confirmé ; reprise corrigée, ou
    première reprise inscrite, pendant qu'un constat attend, acceptée, puis la vente se confirme.
  - `@negative` : assemblée tenue entre le compromis et l'acte, inscrite après le constat (`regle_non_respectee`,
    exemple « assemblee_oubliee » de la route `detentions`) ; reprise corrigée après le constat, l'acte est
    désormais d'avant elle (`regle_non_respectee`, exemple « avant_la_reprise » de la même route) : à chaque fois,
    la confirmation est refusée et Nadia reste titulaire ; vente confirmée, puis reprise corrigée
    (`regle_non_respectee`, exemple « vente_confirmee » du contrat), ou première reprise (`regle_non_respectee`,
    exemple « premiere_vente_confirmee ») : c'est refusé, et ni la reprise, ni les soldes ne changent.
  - `@edge` : assemblée inscrite après le constat et tenue le jour même du compromis ou de l'acte, la confirmation
    est refusée ; tenue le 12 mars ou le 16 juin, la vente se confirme ; donation sans compromis, aucune assemblée
    ne la retient ; ACP sans reprise, la vente se confirme et 0,00 € de roulement change de main ; reprise corrigée
    et confirmation envoyées ensemble : la reprise d'abord, la confirmation relit les dates, la confirmation
    d'abord, la correction est refusée.
  - `@security` : le refus dit à Sofia le jour de l'assemblée, et rien d'autre : ni son contenu, ni une procuration,
    et la séance lui reste fermée. Défauts à remettre : ne vérifier les dates et les assemblées qu'au constat ;
    relire la reprise avant de prendre le verrou de l'ACP ; rendre à Sofia l'assemblée entière dans le refus.
- **Note** : décidé par délégation du PO. Que Sofia lise le jour de cette assemblée est **à relire par le PO**.
  Qu'une reprise ne se corrige plus après une vente est à confirmer par un comptable.

### 6.17 : Partager les charges au jour de la jouissance
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** ne porter que les charges de mes jours, **afin que**
  mon écart de clôture soit le mien.
- **Exigences** : FR-043, FR-035, FR-031, SEC-001
- **Points d'API** : aucun nouveau, ceux de 5.8 et 5.9
- **Après** : 6.11, 5.9, 5.17
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné 1 760,00 € de charges pour A2 en 2027 et la jouissance le 15 juin, quand l'exercice se
  ferme, alors Nadia porte 165 jours sur 365, soit 795,62 €, et Ida 964,38 € : leurs écarts, 164,38 € et -4,38 €,
  font les 160,00 € du lot.
- **Tests** :
  - `@happy` : les deux lignes « après la clôture » de la table de FR-043 ; chacune lit dans sa part les dates, la
    période et le calcul de chaque charge.
  - `@negative` : part de vendeur ou d'acheteur envoyée par l'écran : c'est refusé et le partage calculé ne change
    pas.
  - `@edge` : jouissance le 1er juillet, Nadia porte 181 jours sur 365, 872,77 €, et Ida 887,23 €, le roulement
    restant dû au 15 juin ; facture sans période du 30 juin, à Nadia, du 1er juillet, à Ida ; vente le 15 février
    2028, avant la clôture de 2027, Nadia a 480,00 € puis 640,00 €, Ida reste à -480,00 € ; reprise en cours
    d'année, puis vente en décembre, Nadia reçoit 480,00 € et non 544,00 €, et à la clôture les 64,00 € d'avant la
    reprise sont à Nadia. Au hasard : la part du vendeur et celle de l'acheteur font toujours celle du lot.
  - `@security` : Ida ne lit pas l'écart de Nadia, ni Nadia celui d'Ida ; toutes deux lisent les mêmes dates.
    Défauts à remettre : rendre l'écart du lot entier aux deux ; partager au jour de l'acte au lieu du jour de la
    jouissance ; ignorer une part envoyée au lieu de la refuser.
- **Note** : les exemples du contrat `vendeur_apres_cloture`, `acheteur_apres_cloture`,
  `vendeur_vente_avant_cloture` et `acheteur_vente_avant_cloture` servent de données de test. Décidé par délégation
  du PO. Le jour de la jouissance est à confirmer par un juriste, l'arrondi du partage et les deux écarts par un
  comptable.

### 6.18 : Clore quand une vente attend
- **En tant que** syndic, **je veux** que la clôture attende les ventes à confirmer, **afin de** ne pas fermer un
  exercice sur un mauvais titulaire.
- **Exigences** : FR-035, FR-043, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 6.15, 6.16, 6.17
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté et pas confirmé, quand Bruno clôt 2027 le 15 mars 2028,
  alors c'est refusé, et le refus nomme la vente, avec son lot et ses deux dates.
- **Tests** :
  - `@happy` : la vente confirmée, la même clôture passe et partage l'exercice ; dans un autre cas, le constat est
    dit sans suite, et la même clôture passe avec Nadia pour seule titulaire.
  - `@negative` : clôture du 15 mars 2028 avec un constat à confirmer (`regle_non_respectee`, exemple
    « vente_a_confirmer » du contrat) : acte du 15 juin 2027 ; jouissance le 1er décembre 2027 et acte le 15 janvier
    2028 ; acte du 15 février 2028 : à chaque fois, c'est refusé, l'exercice reste ouvert et aucun solde ne change.
  - `@edge` : vente ouverte sans aucun constat, la clôture passe ; clôture et constat envoyés ensemble : la clôture
    d'abord, elle passe, le constat est inscrit et 2027 ne change plus, le constat d'abord, la clôture est refusée ;
    clôture et confirmation envoyées ensemble : la clôture d'abord, elle est refusée et la confirmation passe, la
    confirmation d'abord, la clôture passe et partage l'exercice ; cent essais de chaque paire, aucun blocage et
    jamais un autre résultat.
  - `@security` : une vente d'une autre ACP ne retient rien et n'est jamais nommée. Défauts à remettre : prendre un
    verrou sur la vente au lieu de l'ACP ; lire les constats avant de prendre le verrou ; ne regarder que le jour de
    l'acte ; chercher les ventes sans regarder l'ACP.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Les autres gestes envoyés ensemble se
  prouvent là où ils naissent : deux inscriptions en 2.4, reprise et clôture en 5.17, constat et confirmation en
  6.12, reprise et confirmation en 6.16.

### 6.19 : Confirmer un acte appris après une clôture
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** qu'une vente apprise tard ne refasse pas un exercice
  clos, **afin que** des comptes approuvés le restent.
- **Exigences** : FR-043, FR-035, FR-033, SEC-001, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions` et `GET /acps/{acp}/ma-part`
- **Après** : 6.18
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Étant donné l'acte et la jouissance du 15 juin 2027, 11 000,00 € de charges et 2027 clos le 15 mars
  2028, quand Sofia confirme le 20 mars, alors Ida est titulaire au 15 juin 2027, l'écart de 2027 reste de 160,00 €
  à Nadia, un seul appel de 504,00 € passe à Ida, Nadia a 1 144,00 € et Ida doit 984,00 €.
- **Tests** :
  - `@happy` : l'exemple chiffré de FR-043, ses deux colonnes et ses totaux : confirmée le 10 mars, 1 512,00 €
    d'appels passent, Nadia a 2 156,38 € et Ida doit 1 996,38 € ; confirmée le 20, les totaux de l'ACP ne bougent
    pas, 18 750,00 € des deux côtés.
  - `@negative` : confirmation du 20 mars qui citerait un partage ou un exercice choisi par l'écran : c'est refusé,
    Nadia reste titulaire et 2027 ne change pas ; après la confirmation, nouvelle clôture de 2027, refusée, et son
    écart reste le même.
  - `@edge` : les cas 1, 2, 3a, 3b et 5 du tableau de FR-043, avec 11 000,00 € de charges : écarts, soldes juste
    après la confirmation et après la clôture qui suit ; les mêmes avec 12 500,00 €, leurs écarts : cas 1, Nadia
    55,89 € et Ida -135,89 €, cas 2, 3a et 5, Nadia -80,00 €, cas 3b, Nadia 89,86 € et Ida -169,86 € ; dans chaque
    cas, les 480,00 € de roulement changent de main une seule fois, dans le plus ancien exercice ouvert ; facture de
    500,00 € sans période, inscrite en 2028 : datée du 10 décembre 2027, ses 80,00 € sont à Ida, datée du 14 juin
    2027, à Nadia.
  - `@security` : Nadia et Ida lisent toutes deux l'exercice déjà clos et le jour où le partage commence, sans aucun
    montant de l'autre ; la clôture de 2027 et ses appels ne se modifient pas en base. Défauts à remettre : refaire
    l'écart d'un exercice clos ; faire passer un appel d'un exercice clos ; rendre le roulement une fois par
    exercice ; dater une charge du jour où elle est inscrite ; montrer à l'une l'écart de l'autre.
- **Note** : les exemples du contrat `vendeur_acte_appris` et `acheteur_acte_appris` servent de données de test. Les
  tableaux entiers restent dans le PRD. Décidé par délégation du PO, à confirmer par un juriste et par un
  comptable ; la charge à sa vraie date, par un comptable. Le cas 4 est en 6.14, les frais extraordinaires en 6.13.

### 6.13 : Partager les frais extraordinaires
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** savoir qui porte les travaux votés autour de la
  vente, **afin de** ne payer que ma part.
- **Exigences** : FR-043, FR-033, FR-035, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, ceux de 5.6, 5.8 et 5.9
- **Après** : 6.19, 5.15
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Étant donné 800,00 € de travaux votés le 20 mai, entre le compromis et l'acte, et appelés à Nadia le
  1er juin, quand la vente est confirmée et qu'Ida avait procuration, alors les 800,00 € passent à Ida le 15 juin ;
  sans procuration, ils restent à Nadia.
- **Tests** :
  - `@happy` : les treize cas du tableau de FR-043, un test par case, chacun avec son résultat ; Nadia avait déjà
    payé ces 800,00 € : son solde est de 1 280,00 €, celui d'Ida de -1 280,00 €.
  - `@negative` : appel sans budget voté, pour un acte conservatoire ou un jugement, refusé, et aucun appel ne
    part : c'est la clôture qui demande sa part ; travaux partagés au jour près comme une charge ordinaire, demandés
    par l'écran, refusés, et le calcul ne change pas.
  - `@edge` : assemblée tenue le jour même du compromis ou de l'acte, elle compte comme tenue entre les deux ; appel
    du 20 juin pour des travaux du 12 mars, acte confirmé le 25, les 800,00 € passent de Nadia à Ida ; constat sans
    procuration le 16 juin, corrigé le 17 avec procuration, puis confirmé, les 800,00 € passent à Ida et Nadia n'en
    doit rien ; décès, travaux appelés la veille, ils restent à la succession, appelés le jour même, ils sont à
    l'héritier ; travaux appelés avant la vente et facturés après : à 9 500,00 €, Nadia reçoit 80,00 €, à
    10 500,00 €, Ida doit 80,00 €, et le roulement rendu reste de 480,00 € ; accord contraire noté, aucun montant ne
    change ; cas 7 du tableau, vente confirmée après la clôture de 2027 : les 80,00 € restent à Nadia ; travaux de
    800,00 € appelés en 2027 au nom de Nadia après l'acte, exercice clos, travaux pas terminés : l'appel reste à
    Nadia, et à la clôture de 2028 un surplus est à Nadia, un manque est demandé à Ida.
  - `@security` : après un appel passé de l'une à l'autre, Nadia lit le sien pour zéro et rien de ce que doit ou
    paie Ida ; Ida lit le sien, sans savoir si Nadia avait payé ; un des appels ne peut pas passer, aucun ne passe.
    Défauts à remettre : lire l'appel selon le lot seul ; faire passer les appels un par un, hors d'une transaction.
- **Note** : les données `vendeur_travaux` et `avec_procuration` du contrat servent de base. Le partage selon la
  décision et l'appel est décidé par délégation du PO, à confirmer par un juriste ; la part demandée à la clôture,
  par un juriste et par un comptable. Les cas 7 à 9 se jouent à la clôture du 15 mars 2028.

### 6.14 : Corriger un acheteur ou des droits après la vente
- **En tant que** syndic, **je veux** suivre un acte rectificatif, **afin que** le bon titulaire soit inscrit sans
  refaire le passé.
- **Exigences** : FR-043, FR-013, SEC-001, SEC-007, SEC-014, SEC-018
- **Points d'API** : aucun nouveau, ceux de 6.4, 6.10 et 2.4
- **Après** : 6.19
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné Ida inscrite à la place de Lin, quand Bruno constate l'acte rectificatif du 1er
  septembre et que Sofia le confirme, alors Lin détient A2 à partir de ce jour, 480,00 € de roulement sont rendus à
  Ida et 480,00 € sont dus par Lin.
- **Tests** :
  - `@happy` : nouveau transfert sans compromis, avec l'acte rectificatif comme pièce ; la vente d'origine reste
    lisible, inchangée ; Ida et Lin sont prévenues.
  - `@negative` : acte rectificatif sans sa pièce ; nouveau constat envoyé sur la vente déjà confirmée
    (`etat_change`) ; date de l'acte d'origine à changer, l'écran dit que cela se règle entre les parties : à chaque
    fois, c'est refusé, Ida reste titulaire et la vente d'origine ne change pas.
  - `@edge` : l'appel de 504,00 € envoyé le 20 juin reste à Ida ; cas 4 du tableau de FR-043, acte rectificatif du
    1er septembre 2027 confirmé le 20 mars 2028, 2027 clos : les écarts de 2027 restent de 164,38 € à Nadia et de
    -4,38 € à Ida, Lin n'en a pas, Nadia a 1 148,38 €, Ida doit 4,38 € et Lin 984,00 €, puis 824,00 € après la
    clôture de 2028 ; Ida n'avait que l'usufruit et Lin la nue-propriété, Ida reçoit 480,00 €, et 480,00 € sont
    appelés pour le lot, au nom du mandataire ou du premier inscrit.
  - `@security` : la vente confirmée ne se modifie pas en base ; Lin ne lit rien de ce qu'a payé Ida avant le 1er
    septembre ; Sofia ne lit que l'acte rectificatif, et ne le confirme ni si elle est l'acquéreuse, ni avec un code
    de plus de quinze minutes (`code_recent_requis`). Défauts à remettre : oublier l'âge du code quand la pièce est
    un acte rectificatif ; lire selon le lot sans regarder la date ; changer le titulaire dans la vente d'origine au
    lieu d'ajouter un transfert.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Qu'une erreur de date ou de procuration ne se
  corrige pas dans le produit est une limite de la 0.1.0, à confirmer par un juriste et par un comptable.
