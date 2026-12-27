# Epic 6 : L'ACP dure

Incrément 4. Les moments où tout se perd d'habitude.

### 6.1 : Vivre avec un mandat échu
- **En tant que** copropriétaire, **je veux** qu'un syndic échu garde le strict nécessaire, **afin que** l'ACP
  continue sans le laisser s'installer.
- **Exigences** : FR-008, FR-032, FR-033, FR-034, FR-035, SEC-003, SEC-005, SEC-009
- **Points d'API** : aucun nouveau
- **Après** : 5.11, 1.29
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id` et `/acp/:id/comptes` : mandat échu, ce qui reste permis, motif d'urgence visible ; chaque
  refus dit la règle.
- **Critère** : Étant donné le mandat de Bruno échu la veille, quand la chaudière casse, alors Bruno encode, valide et
  paie la réparation, avec un motif visible de tous. Hors convocation, urgence, reprise et transmission, tout lui est
  refusé.
- **Tests** :
  - `@happy` : mode restreint, copropriétaires prévenus, facture d'un contrat en cours payée, puis renouvellement ;
    pendant ce temps, Nadia paie son appel, et Karim, comptable externe, inscrit ce paiement à sa vraie date.
  - `@negative` : paiement non urgent ; urgence sans motif (`champ_invalide`, exemple « mandat_echu_sans_motif » du
    contrat) ; appel de fonds ; avoir à rembourser ; clôture d'un exercice ; paiement reçu de Nadia encodé par
    Bruno : à chaque fois, c'est refusé, le refus cite la règle M3, et les comptes ne changent pas.
  - `@edge` : dernier jour du mandat, tout passe, le lendemain, non ; échéance pendant une séance ouverte, Bruno la
    termine, car l'assemblée lui reste permise ; mandat échu dès la reprise, mode restreint aussitôt.
  - `@security` : la délégation d'Anne s'éteint le même jour, même si sa session est ouverte ; Bruno, sous son titre
    échu, n'encode rien d'ordinaire ; mandat de Bruno échu, titre de Claire, qui lui succède, clos par Sofia et
    accès de Sofia fermé, à deux connexions, dans les deux ordres : la fermeture d'abord, 401 `non_connecte`, Claire
    reste syndic et Bruno ne retrouve rien, la clôture d'abord, elle vaut. Défauts à remettre : garder l'état du
    titre en mémoire pendant la session ; ne prendre que l'ACP pour clore ; se fier à la session lue avant les
    verrous.
- **Note** : l'étendue de ce que garde un syndic échu est à confirmer par un juriste. Il ne constate ni vente, ni
  correction de titulaires, non plus : cela se prouve en 6.10 et en 6.20.

### 6.2 : Sortir d'une absence de syndic
- **En tant que** copropriétaire, **je veux** que l'ACP nomme un syndic elle-même, **afin de** ne pas rester
  bloquée.
- **Exigences** : FR-008, FR-004, FR-021, FR-022, FR-034, SEC-003, SEC-014, SEC-015, SEC-018
- **Points d'API** : aucun nouveau, ceux de l'assemblée
- **Après** : 6.1, 1.23, 4.9
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id` et `/acp/:id/assemblees/:id` : aucun syndic, qui peut convoquer, le seul point permis ;
  noms à convoquer, sans adresse avant l'envoi. `/titres` : Claire à confirmer, refusée à qui a tenu la séance.
- **Critère** : Étant donné une ACP sans syndic, quand Paul convoque au nom du conseil, alors il écrit le seul point
  permis, tient la séance, puis dépose les procurations et le PV signé qui nomme Claire.
- **Tests** :
  - `@happy` : Paul lit les noms à convoquer, convoque, tient la séance sans second facteur, dépose le PV ; Sofia
    confirme Claire, avec un code récent ; Claire inscrit en mai un paiement reçu en avril, daté d'avril.
  - `@negative` : un second point ; un autre objet que la nomination ; Nadia, qui n'a pas convoqué, note un vote : à
    chaque fois, c'est refusé et rien n'est inscrit.
  - `@edge` : pas de conseil, le président de la dernière assemblée convoque ; aux Bornes, ni conseil, ni président
    connu, L1 et L2 ont 200 quotités et convoquent, L1 seul, à 199, est refusé ; quorum manqué, une seconde séance
    se tient quinze jours après, pour ce seul point ; Sofia, copropriétaire, a tenu la séance, ou déposé le PV ou la
    requête : Rosa confirme Claire.
  - `@security` : aucun paiement ne part ; le PV déposé, Claire n'a aucun droit tant que Sofia n'a pas confirmé ;
    avant l'envoi, Paul ne voit aucune adresse parmi les destinataires ; il ne voit plus aucun nom une fois le PV
    transmis, et ne note plus rien, même avec sa session encore ouverte ; il ne tient aucune autre assemblée ; le
    conseil ne reçoit aucun autre pouvoir du syndic ; Sofia, qui a tenu cette séance, ne confirme pas Claire et
    n'inscrit pas son titre directement (`titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne » du
    contrat). Défauts à remettre : laisser ouverte la lecture des noms après le PV transmis ; ouvrir le titre de
    Claire dès le dépôt du PV ; garder le droit de Paul jusqu'à la fin de sa session ; ne regarder que les gestes
    faits comme syndic.
- **Note** : que la personne qui convoque lise ces noms est gardé par le PO le 2026-12-26. Que Paul n'ait pas besoin
  d'un second facteur est voulu : son droit ne vaut que pour cette séance. Claire constate une vente dès que son
  titre est inscrit : cela se prouve en 6.10. L'adresse pour poster un recommandé se lit en 6.29.

### 6.3 : Ouvrir la passation
- **En tant que** nouveau syndic, **je veux** trouver le dossier et ce qui lui manque, **afin que** rien ne se perde.
- **Exigences** : FR-042, SEC-001, SEC-003, SEC-005, SEC-009
- **Points d'API** : `GET /acps/{acp}/passations/{passation}`
- **Après** : 6.1, 1.21, 1.24, 1.29
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/dossier` : passation ouverte, douze éléments, présents avec le nom de leurs pièces,
  manquants, pièce retirée ; sans syndic suivant, noms, lots et parts, et comment obtenir les adresses ; jours
  restants, retard ; aucune passation.
- **Critère** : Quand le mandat de Bruno est clos, alors une passation s'ouvre, Claire y lit les douze éléments déjà
  remplis avec ce que KoproGo possède, ce qui manque, et l'échéance de trente jours.
- **Tests** :
  - `@happy` : de Bruno à Claire, sans qu'aucune donnée bouge : statuts, ROI, PV, registre, comptes, relevés bancaires,
    contrats, assurances, sinistres, litiges, participants, affectation des sommes ; Karim garde son accès.
  - `@negative` : Karim, comptable externe, demande la passation : c'est refusé et rien n'en est lu ; passation
    demandée pour une ACP dont le mandat est en cours, refusée comme un objet inconnu, et aucune ne s'ouvre.
  - `@edge` : trentième jour, aucune alerte, trente et unième, le retard est affiché ; mandat clos le jour où
    l'autre commence, une seule passation s'ouvre ; élément vide, listé comme manquant ; titre de Bruno clos pour
    « erreur de saisie », aucune passation ne s'ouvre et aucune échéance ne s'affiche ; pièce obligatoire retirée
    par la commande (1.21), elle est listée comme manquante ; aucun syndic ne suit, Nadia, qui présidait la dernière
    assemblée, lit la passation (exemple « sans_syndic_suivant » du contrat).
  - `@security` : Bruno, comme syndic sortant, ne lit rien de ce qui suit son départ ; comme copropriétaire, il
    garde tous ses droits ; une pièce retirée ne s'ouvre pas depuis la passation ; sans syndic suivant, qui
    présidait lit les noms, les lots et les parts, sans adresse, ni courriel, ni téléphone ; Claire en fonction,
    plus rien ; Claire ouvre la pièce de remboursement déposée par Bruno, et Bruno, sorti, ne l'ouvre plus ; titre
    du dernier syndic clos par Sofia et accès de Sofia fermé, à deux connexions, dans les deux ordres : la fermeture
    d'abord, 401 `non_connecte`, le titre reste, aucune passation ne s'ouvre et Nadia, qui présidait, n'en lit rien,
    la clôture d'abord, elle vaut et la passation s'ouvre. Défauts à remettre : filtrer sur la personne au lieu du
    titre présenté ; garder dans la passation une copie de la pièce ; rendre la fiche entière ; lier la lecture à
    qui a déposé ; ne prendre que l'ACP pour clore ; se fier à la session lue avant les verrous.

### 6.4 : Répondre avant la vente
- **En tant que** syndic, **je veux** donner les six informations dans les délais, **afin que** la vente se passe bien.
- **Exigences** : FR-043, SEC-001, SEC-013, SEC-014
- **Points d'API** : `POST /acps/{acp}/ventes`, `GET /acps/{acp}/ventes/{vente}`
- **Après** : 5.11
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : vente ouverte, six informations, chacune par un montant, une pièce ou une
  explication, qui l'a donnée et quand ; ce qui manque ; dossier remis sans lien et quel jour ; quinze jours,
  retard.
- **Critère** : Étant donné la demande reçue pour le lot A2, quand Bruno ouvre la vente, alors le produit remplit ce
  qu'il sait des six informations et affiche l'échéance de quinze jours.
- **Tests** :
  - `@happy` : fonds de roulement et de réserve, arriérés et frais, appels pour la réserve, procédures en cours, PV
    et décomptes, dernier bilan ; Bruno complète, sans lien et sans code récent, et Nadia lit son dossier (exemple
    « complement » du contrat) ; tout est donné, Bruno le dit remis à Nadia le jour qu'il inscrit.
  - `@negative` : lot inconnu ; élément sans montant, ni pièce, ni explication ; dossier dit remis alors qu'une
    information manque (`regle_non_respectee`, exemple « element_manquant ») ; dossier demandé par le notaire, dit
    remis sans lien (exemple « par_lien ») : à chaque fois, c'est refusé et aucun dossier de vente n'est ouvert ni
    complété.
  - `@edge` : quinzième jour, aucune alerte, seizième, le retard est affiché à Bruno et à qui lit déjà ces dates
    (exemple « en_retard ») ; vente sans aucun arriéré, le dossier dit 0,00 € ; lot sans procès en cours, le dossier
    le dit.
  - `@security` : Omar ne lit pas la vente de Nadia ; Sofia ne voit ni la vente, ni les six informations ; la
    correspondance d'avocat n'entre jamais dans le dossier ; chaque complément garde qui et quand, et un lien déjà
    créé ne change pas ; un élément qui cite une pièce de remboursement reçoit le refus d'une pièce inconnue ; Lin
    ne lit ni l'échéance, ni le retard. Défauts à remettre : rendre à Sofia la vente en cours avant l'acte ; relire
    le dossier à l'ouverture du lien ; ne contrôler que les charges ; rendre le retard à tout copropriétaire.
- **Note** : le module `dossier` conduit la vente. Il demande les montants à `comptes`. Compléter sans lien et dire
  le jour de la remise est décidé par délégation du PO, accepté comme base de travail. Le contenu du dossier est à
  confirmer par un juriste. Le lien déjà créé se prouve avec 6.5.

### 6.5 : Ouvrir un dossier au notaire
- **En tant que** notaire, **je veux** un lien vers le dossier, **afin de** préparer l'acte sans compte.
- **Exigences** : FR-043, FR-015, FR-050, SEC-005, SEC-009, SEC-013, SEC-015, SEC-018
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/lien`, `DELETE /acps/{acp}/ventes/{vente}/lien`, `GET /liens/{jeton}`
- **Après** : 6.9, 2.7, 1.14, 1.21, 3.10
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : créer, montrer une fois, retirer un lien. `/lien#jeton` : dossier du notaire ; lien
  fini, retiré ou inconnu, même page : « Ce lien ne s'ouvre pas, ou plus. Demandez un nouveau lien au syndic. » ;
  pièce retirée.
- **Critère** : Quand le notaire ouvre le lien, alors il voit ce dossier seul, tel qu'il était à la création, et
  l'ouverture est inscrite.
- **Tests** :
  - `@happy` : lien créé pour les informations, ouvert, une pièce téléchargée, puis retiré ; second lien pour les
    relevés, avec la liste des participants que le notaire a demandée, et cette demande est inscrite.
  - `@negative` : lien expiré, retiré ou inconnu : c'est refusé, avec la même réponse, rien du dossier ne se lit et
    il ne change pas.
  - `@edge` : lien demandé pour trente jours, accepté, pour trente et un, refusé ; nouveau lien, l'ancien s'éteint ;
    pièce ajoutée ou information complétée après la création, absente du dossier ; accès de Bruno fermé, les liens
    créés sous cet accès sont refusés dans chacune de ses ACP, et celui de Claire sert encore ; lien créé et un
    autre geste, à deux connexions, dans les deux ordres : accès de Bruno fermé d'abord, 401 `non_connecte` et aucun
    lien, le lien d'abord, il est retiré et reçoit 404 ; mot de passe posé d'abord, 401, le lien d'abord, il sert
    encore ; titre clos d'abord, 403 `titre_insuffisant`, le lien d'abord, il sert jusqu'à sa fin ou son retrait ;
    dossier changé pendant que la création attend : 409 `etat_change`, et aucun lien ; lien créé, titre de Bruno
    clos, puis sa fiche effacée : le lien sert jusqu'à sa fin, et Claire peut encore le retirer.
  - `@security` : jeton deviné ou modifié ; pièce d'un autre dossier refusée ; sans demande du notaire, aucun nom de
    participant ; après une ouverture, puis une erreur, le jeton est cherché dans tous les journaux et n'y est pas ;
    un code de plus de quinze minutes ne crée aucun lien ; une pièce retirée par la commande (1.21) ne s'ouvre plus
    par un lien créé avant ; lien créé, titre de Bruno clos, puis son accès fermé : le lien est refusé, sans annonce
    dans cette ACP. Défauts à remettre : écrire le chemin entier dans le journal des erreurs ; accepter un lien sans
    fin ; distinguer un lien expiré, retiré ou inconnu ; créer un lien sans regarder l'âge du code ; relire le
    dossier à l'ouverture ; ne retirer les liens d'un accès fermé que dans la première ACP ; retirer tous les liens
    de l'ACP ; servir la pièce depuis le contenu figé ; ne prendre que l'ACP ; ne pas relire la session, le titre,
    puis le dossier ; lister les liens avant le verrou de la fiche ; retirer un lien pour un mot de passe posé ou un
    titre clos ; ne parcourir que les ACP où un titre compte ; retirer un lien à l'effacement de son auteur ; perdre
    alors le lien vers son dossier.
- **Note** : la page lit le jeton après « # ». Le masquage par l'entrée dépend de Sluis (ADR 0071) : il se prouve en
  recette, pas ici.

### 6.6 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était, **afin de** comprendre une
  décision ancienne.
- **Exigences** : FR-044, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, les lectures acceptent une date
- **Après** : 6.3, 6.21, 6.31, 2.11
- **Couches** : application, adapter, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` et `/titres` : choisir une date, bandeau « état du », corrections signalées ; date
  d'avant l'inscription.
- **Critère** : À la date de l'assemblée, Paul voit les lots, les titulaires et les titres de ce jour, et les
  corrections faites depuis sont signalées.
- **Tests** :
  - `@happy` : état du 12 mars, lu avant puis après la vente de A2 : le même, et Nadia y détient A2.
  - `@negative` : date future : c'est refusé et aucun état n'est rendu ni changé.
  - `@edge` : date d'avant l'inscription, rien à montrer, et l'écran le dit ; jour d'un changement de syndic, les
    deux titres se lisent avec leurs dates ; premiers titulaires corrigés depuis, l'état du 12 mars montre la bonne
    personne et signale la correction ; lot lu à une date d'avant une vente, ses titulaires sont dans l'ordre de ce
    jour-là.
  - `@security` : la lecture passée suit les droits d'aujourd'hui : Nadia, qui a vendu, ne lit pas l'ACP à une date
    où elle détenait A2. Défauts à remettre : chercher le titre à la date demandée au lieu d'aujourd'hui ; ne garder
    que l'ordre d'aujourd'hui.

### 6.7 : Montrer que l'ACP dure
- **En tant que** PO, **je veux** voir les flux 5, 6 et 7 en entier, **afin de** juger la 0.1.0.
- **Exigences** : FR-004, FR-006, FR-008, FR-021, FR-042, FR-043, FR-045, FR-050, SEC-001, SEC-007, SEC-015,
  SEC-017, SEC-024
- **Points d'API** : aucun
- **Après** : 6.2, 6.5, 6.6, 6.8, 6.13, 6.14, 6.18, 6.24, 6.25, 6.26, 6.27, 6.28, 6.29
- **Couches** : écran, tests · **Taille** : L
- **Écran** : tous, avec les douze parcours, un compte par rôle, à 360 px de large.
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
- **Écran** : `/acp/:id/dossier` : compléter, expliquer un manque, remettre ; remise refusée, chaque élément
  manquant nommé ; dossier remis, dossier reçu, retard.
- **Critère** : Étant donné le dossier des sinistres absent, quand Bruno remet sans pièce ni explication, alors c'est
  refusé, et l'élément manquant est nommé.
- **Tests** :
  - `@happy` : Bruno ajoute les relevés bancaires, explique ce qu'il n'a jamais reçu, remet ; Claire lit tout.
  - `@negative` : remise déclarée complète avec une pièce obligatoire absente ; seconde remise : à chaque fois,
    c'est refusé et la passation ne change pas.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit et lit ; remise faite le
    trente-cinquième jour, acceptée, et son retard de cinq jours se lit encore après ; deux éléments manquants, le
    refus nomme les deux.
  - `@security` : une fois le dossier remis, Bruno ne peut plus rien sous ce titre ; Claire ne remet pas à la place
    de Bruno ; la remise ne se modifie pas en base ; le dossier remis ne contient aucune pièce de remboursement.
    Défauts à remettre : laisser le titre clos agir après la remise ; joindre toutes les pièces des comptes.

### 6.9 : Donner les relevés à l'acte
- **En tant que** syndic, **je veux** donner les quatre relevés au notaire, **afin que** l'acte partage bien les dettes.
- **Exigences** : FR-043, FR-027, SEC-014
- **Points d'API** : aucun nouveau, ceux de 6.4
- **Après** : 6.4
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : quatre relevés, de quoi chaque montant est fait ; trente jours, retard.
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
- **Exigences** : FR-043, FR-008, FR-012, SEC-002, SEC-003, SEC-005, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.9, 6.2, 4.5, 2.3, 1.24
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : constater l'acte, dates, procuration par assemblée, acheteurs ; conseil avant le
  dépôt ; assemblée oubliée, nommée ; acte trop ancien.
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
    assemblée d'une autre ACP ; acte daté de la veille de la reprise, ou du jour même (`regle_non_respectee`,
    exemple « avant_la_reprise » de la même route) ; acte daté de la veille du début de la détention en cours
    (exemple « avant_la_detention ») ; A2 à diviser pendant que son constat attend (exemple « constat_en_attente »
    du contrat) ; constat envoyé par Bruno, son mandat échu (`titre_insuffisant`, exemple « mandat_echu », règle
    M3) : à chaque fois, c'est refusé, aucun constat n'est inscrit et Nadia reste titulaire ; constat qui cite une
    fiche effacée (`regle_non_respectee`, « fiche_effacee ») : c'est refusé, et aucun constat n'est inscrit.
  - `@edge` : assemblée tenue le jour du compromis ou de l'acte, le dossier la demande ; deux acquéreurs, leurs
    droits se notent ; acte daté du lendemain de la reprise, accepté ; acte daté du jour même où la détention en
    cours commence, accepté ; ACP sans reprise, l'acte se constate et l'écran dit que la confirmation attendra la
    reprise ; un syndic provisoire est désigné après l'acte, il le constate à sa vraie date ; titre de Claire
    inscrit le 1er avril, elle constate le jour même, accepté ; constat et clôture du titre de qui constate, envoyés
    ensemble, à deux connexions : l'un passe après l'autre, et la clôture d'abord, le constat est refusé ; vente
    apprise après la division de A2, elle se constate sur A2a et sur A2b, au plus tôt au jour de la division.
  - `@security` : Bruno envoie l'adresse et le courriel d'Ida, puis ne relit que son nom et son droit, comme le
    notaire par son lien ; avec un code de plus de quinze minutes, Bruno ne constate pas (`code_recent_requis`) ; un
    jour envoyé par l'écran ne compte pas, le serveur lit son horloge ; premier constat et accès de Bruno fermé, à
    deux connexions, dans les deux ordres : la fermeture d'abord, 401 `non_connecte` et rien n'est écrit, le constat
    d'abord, il vaut. Défauts à remettre : garder une attente après un nouveau titre de syndic ; croire le jour
    reçu ; lire le titre avant de prendre le verrou de l'ACP ; rendre à Bruno l'adresse d'Ida ; accepter le constat d'un
    syndic échu ; oublier l'âge du code sur cette route ; ne regarder si une fiche est effacée qu'à la
    confirmation ; ne prendre que l'ACP ; se fier à la session lue avant les verrous.
- **Note** : le module `dossier` conduit la vente. Comparer les procurations est en 6.27. Deux limites de la 0.1.0,
  décidées par délégation du PO : un acte daté du jour de la reprise ou d'avant n'est pas une vente à constater,
  l'acheteur est le premier titulaire (6.20) ; sans syndic en fonction, personne ne constate une vente, elle attend
  qu'un syndic, même provisoire, soit désigné, et vaut au jour de l'acte, à confirmer par un juriste. Qu'un nouveau
  syndic constate dès que son titre est inscrit est décidé par le PO. Tout constat relit la session de qui agit : la
  règle est en 1.29. Remplacer un constat est en 6.15, la confirmation en 6.12, ce que la procuration change aux
  montants en 6.13.

### 6.27 : Signaler une procuration à vérifier
- **En tant que** copropriétaire, **je veux** que la procuration déclarée soit comparée à celles inscrites, **afin
  qu'**un écart se voie avant la confirmation.
- **Exigences** : FR-043, SEC-001, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et la lecture du constat
- **Après** : 6.10, 4.5
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : chez Bruno, l'assemblée et l'écart. `/administration` : chez Sofia, « une
  procuration est à vérifier », et rien d'autre.
- **Critère** : Étant donné Bruno qui déclare qu'Ida avait procuration le 20 mai, quand la séance n'en a aucune,
  alors l'écart est signalé à Bruno et à Sofia, et l'acte est constaté quand même.
- **Tests** :
  - `@happy` : procuration déclarée et inscrite, ou ni l'une ni l'autre : aucun signalement.
  - `@negative` : signalement effacé ou caché par l'écran : c'est refusé, et le signalement reste.
  - `@edge` : les quatre lignes du tableau des procurations de FR-043, un test par ligne ; inscrite sans être
    déclarée, signalée ; procuration notariée encore valable, elle compte comme inscrite ; procuration inscrite à
    « Ida Exemples », le nom diffère et l'écart est signalé ; constat remplacé avec la bonne déclaration, le
    signalement disparaît.
  - `@security` : Bruno voit l'assemblée en cause, Sofia voit seulement qu'une procuration est à vérifier, et ce
    signalement ne lui ouvre ni la séance, ni le dossier ; ni Nadia, ni Paul, ni le commissaire ne le voient.
    Défauts à remettre : refuser le constat en cas d'écart ; rendre le signalement à tout lecteur des lots ; rendre
    l'assemblée à Sofia.
- **Note** : comparer les procurations et signaler l'écart sans bloquer sont décidés par délégation du PO, la
  comparaison à confirmer par un juriste. Que Bruno et Sofia voient chacun leur part du signalement est gardé par le
  PO le 2026-12-26.

### 6.15 : Remplacer un constat, ou le dire sans suite
- **En tant que** syndic, **je veux** corriger ou retirer mon constat avant sa confirmation, **afin que**
  l'administratrice ne confirme que le bon.
- **Exigences** : FR-043, SEC-005, SEC-007, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/lots` : remplacer, dire sans suite avec un motif ; anciens constats, pour Bruno seul ; rien
  à confirmer, chez Sofia.
- **Critère** : Étant donné le constat du 15 juin qui attend sa confirmation, quand Bruno le dit sans suite avec un
  motif, alors plus rien n'est à confirmer, Nadia reste titulaire, et la vente reste ouverte.
- **Tests** :
  - `@happy` : un second constat remplace le premier, personne n'est prévenu, et Bruno relit l'ancien ; un constat
    sans suite, puis un nouveau constat, accepté.
  - `@negative` : constat sans suite sans motif (`champ_invalide`, exemple « motif_absent » du contrat) ; sans suite
    alors qu'aucun constat n'attend, ou une seconde fois (`regle_non_respectee`, exemple « aucun_constat ») : à
    chaque fois, c'est refusé, et ni la vente, ni le constat en cours ne changent.
  - `@edge` : deux constats envoyés ensemble, l'un après l'autre, et le dernier seul est à confirmer ; la même pièce
    citée par les deux constats, elle reste lisible à Sofia ; constat de Bruno, son mandat fini, dit sans suite par
    Claire, accepté.
  - `@security` : le constat remplacé ou dit sans suite, les coordonnées d'Ida n'existent plus en base et sa pièce
    est fermée à Sofia ; Bruno seul relit les anciens constats et le motif, sans adresse ni courriel ; Sofia, Nadia
    et Paul ne voient pas qu'ils ont existé ; l'ancien constat ne se modifie pas en base ; avec un code de plus de
    quinze minutes, ni remplacement, ni constat sans suite ; l'auteur de chaque version est gardé, 6.12 s'en sert ;
    second constat, puis constat sans suite, un test chacun, et accès de Bruno fermé, à deux connexions : la
    fermeture d'abord, 401 `non_connecte`, le premier constat et ses coordonnées restent, le constat d'abord, il
    vaut. Défauts à remettre : garder les coordonnées du constat remplacé ; montrer les constats remplacés, ou le
    motif, à tout lecteur de la vente ; laisser la pièce ouverte à Sofia après un constat sans suite ; ne demander
    un code récent que pour le premier constat ; garder l'auteur de la dernière version seule ; ne prendre que l'ACP
    pour un constat ; se fier à la session lue avant les verrous.
- **Note** : décidé par délégation du PO. Confirmer un constat remplacé se refuse en 6.12, la clôture qui n'attend
  plus se prouve en 6.18.

### 6.11 : Séparer les comptes du vendeur et de l'acheteur
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** mon seul décompte, **afin de** savoir ce que je dois ou
  ce qu'on me doit.
- **Exigences** : FR-043, FR-034, FR-033, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, ceux de 5.7 et 5.8
- **Après** : 6.16, 5.8, 5.14, 5.19
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : décompte de Nadia arrêté à l'acte, décompte d'Ida qui part de zéro ; appel passé
  de l'une à l'autre, vu de chaque côté.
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
    départ de ce lot ne change pas ; donation, ni date de compromis ni procuration dans les deux décomptes ; ACP
    neuve, reprise à zéro, A2 vendu à Ida le 15 juin 2027 : 0,00 € de roulement est rendu et appelé ; paiement de
    Nadia contre-passé après la vente de son seul lot, elle en est prévenue.
  - `@security` : après l'acte, Nadia ne lit ni les pièces, ni les comptes, ni ce que doit ou paie Ida ; Ida ne lit
    pas les paiements de Nadia, et l'identifiant de l'appel de Nadia lui répond comme un appel inconnu ; Nadia lit
    son appel passé, pour zéro, sans rien qui mène au nouveau ; toutes deux lisent les mêmes dates et les mêmes
    procurations, sans aucun montant de l'autre ; toute autre lecture sous le titre clos est refusée. Défauts à
    remettre : filtrer le décompte sur le lot et non sur la personne titulaire ; ajouter à ces dates un montant de
    l'autre ; rendre `remplace_par` à Nadia ; ouvrir à Ida l'appel cité dans `remplace`.
- **Note** : les exemples du contrat `vendeur_appel_passe`, `acheteur_appel_passe` et `appel_ordinaire_tardif`
  servent de données de test. Le décompte de l'ancien copropriétaire, et la lecture par les deux des dates et des
  procurations retenues, sont gardés par le PO le 2026-12-26. Le décompte est à confirmer par un juriste. Le
  roulement au jour de l'acte est à confirmer par un juriste. La base du roulement rendu, l'appel tardif et le
  départ à zéro sont à confirmer par un comptable. Les charges et les écarts sont dans 6.17, une vente apprise après
  une clôture dans 6.19, les frais extraordinaires dans 6.13, l'acte rectificatif dans 6.14.

### 6.12 : Confirmer la vente
- **En tant qu'**administratrice, **je veux** confirmer l'acte que j'ai lu, **afin que** le lot change de mains une
  seule fois.
- **Exigences** : FR-043, FR-013, FR-004, FR-033, SEC-003, SEC-005, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.15, 2.4, 1.6, 1.15, 5.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : vente à confirmer, l'acte à lire, avertissement avant de confirmer ; constat
  changé depuis la lecture ; refusé à qui a constaté ; lot pour soi ; code trop ancien. `/acp/:id` : l'annonce aux
  deux.
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté par Bruno, quand Sofia le lit et confirme ce constat,
  alors Ida est titulaire de A2 à cette date, le titre de Nadia se clôt, et toutes deux sont prévenues.
- **Tests** :
  - `@happy` : acte lu puis confirmé, par la route de 2.4 ; l'écran dit à Sofia, avant sa confirmation, que les
    dates et la procuration ne se corrigeront plus ; un appel ordinaire envoyé à Nadia après l'acte passe à Ida au
    même instant.
  - `@negative` : vente sans acte constaté ; vente sans dire quel constat est confirmé ; constat remplacé depuis la
    lecture, par un autre constat ou par un constat sans suite (`etat_change`) ; Sofia achète le lot
    (`titre_insuffisant`, exemple « lot_a_son_nom » de la route `detentions`) et reste seule administratrice : à
    chaque fois, c'est refusé, rien n'est confirmé et Nadia reste titulaire ; nouveau constat de Bruno, ou constat
    sans suite, après la confirmation (`etat_change`) : c'est refusé, Ida reste titulaire et les montants ne
    changent pas.
  - `@edge` : erreur sur la date de l'acte, du compromis ou de la jouissance, ou sur une procuration, vue après la
    confirmation : les comptes ne changent pas, et pour ces erreurs seules ; Ida n'a pas utilisé son lien, ce qui
    s'adresse à elle est à envoyer sur papier ; Sofia achète le lot, une autre administratrice, ajoutée en 1.15,
    confirme ; décès, avec deux héritiers en indivision, les deux deviennent titulaires ; Nadia détient un autre
    lot, elle garde son titre ; une procuration à vérifier est signalée, Sofia confirme quand même et les montants
    suivent la déclaration ; deux confirmations en même temps, une seule passe ; remplacement et confirmation en
    même temps, un seul passe et l'autre est refusé.
  - `@security` : Sofia lit cet acte et lui seul, puis plus rien une fois la confirmation donnée ; elle ne confirme
    pas une vente dont elle est l'acquéreuse ; avec un code de plus de quinze minutes, elle ne confirme pas ; un
    appel qui ne peut pas passer, rien n'est confirmé ; Ida ne voit rien avant ; Marc cède sa part de C2, sa session
    déjà ouverte ne lit plus les appels suivants ; qui a inscrit le constat, une version remplacée ou un constat
    sans suite de ce dossier ne le confirme pas (`titre_insuffisant`, exemple « constat_par_la_meme_personne » du
    contrat), même son titre clos, même comme représentante d'une société : une autre administratrice le confirme ;
    confirmation et accès de Sofia fermé, à deux connexions : la fermeture d'abord, 401 `non_connecte` et Nadia
    reste titulaire, la confirmation d'abord, elle vaut. Défauts à remettre : ne contrôler le lot à son nom qu'à la
    première inscription ; confirmer le dernier constat sans comparer l'identifiant ; lire le dernier constat avant
    de prendre le verrou de l'ACP ; faire passer les appels hors de la transaction ; garder l'état du titre en
    mémoire pendant la session ; laisser l'acte lisible après la confirmation ; lire le dernier constat seul ;
    comparer les titres, et non les personnes ; comparer à la société ; se fier à la session lue avant les verrous.
- **Note** : que l'administratrice lise l'acte de vente est validé par le PO. Confirmer un constat précis, et ne
  plus rien corriger ensuite, est décidé par délégation du PO, la seconde règle à confirmer par un juriste et par un
  comptable. Le module `statuts` inscrit le titulaire. Les personnes confirmées sont celles du constat (6.23). Ce
  que la confirmation revérifie est dans 6.16, les montants de chacune dans 6.11. Ce que la vente fait à la
  désignation d'un mandataire est en 6.30, et les gestes sur les fiches envoyés avec la confirmation en 6.23.
  L'ordre des titulaires après une vente est en 6.31.

### 6.28 : Effacer les coordonnées de l'acheteur
- **En tant qu'**acheteuse, **je veux** que mes coordonnées ne servent qu'à m'inscrire, **afin qu'**elles ne restent
  pas dans le dossier.
- **Exigences** : FR-043, FR-045, SEC-007, SEC-015, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.12
- **Couches** : domain, application, adapter, écran · **Taille** : M
- **Écran** : `/administration` : coordonnées de l'acheteur, le temps de confirmer ; effacées après quatre-vingt-dix
  jours, et à qui les redemander ; courriel déjà pris.
- **Critère** : Étant donné l'adresse et le courriel d'Ida envoyés avec le constat, quand Sofia confirme, alors ils
  sont dans la fiche d'Ida et leur ligne préparée n'existe plus en base.
- **Tests** :
  - `@happy` : coordonnées lues par Sofia jusqu'à la confirmation, puis plus du tout.
  - `@negative` : lecture de ces coordonnées par Bruno, Nadia ou le notaire : c'est refusé, et rien ne change.
  - `@edge` : sans confirmation, elles se lisent au quatre-vingt-dixième jour du constat qui les porte et sont
    effacées au quatre-vingt-onzième ; courriel d'Ida déjà sur la fiche d'une autre personne, la vente se confirme
    et Ida est inscrite sans courriel ; Ida est cette personne, Sofia vise sa fiche et la vente se confirme.
  - `@security` : un courriel préparé ne remplace pas celui d'une personne déjà inscrite ; aucun journal ne contient
    ces coordonnées. Défauts à remettre : garder les coordonnées après la confirmation ; compter les
    quatre-vingt-dix jours depuis l'ouverture de la vente ; écrire le courriel préparé dans la fiche existante.
- **Note** : décidé par délégation du PO. Un constat remplacé ou dit sans suite les efface aussi (6.15).

### 6.23 : Confirmer les personnes du constat
- **En tant que** copropriétaire, **je veux** que seules les personnes du constat deviennent titulaires, **afin
  que** la confirmation dise la même chose que l'acte.
- **Exigences** : FR-013, FR-043, SEC-009, SEC-014, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.28, 1.22
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/administration` : personnes du constat à confirmer, fiche neuve ou connue ; refus qui ne dit pas qui
  diffère et renvoie au syndic.
- **Critère** : Étant donné un constat qui nomme Ida, avec son courriel, quand Sofia confirme une autre personne, un
  autre droit ou un autre courriel, alors c'est refusé et Nadia reste titulaire.
- **Tests** :
  - `@happy` : Ida confirmée avec sa fiche neuve ; Ida déjà connue, sa fiche citée par le constat ; Bruno lit
    ensuite la fiche retenue.
  - `@negative` : une personne en plus, en moins, ou autre ; une autre part ; un usufruit au lieu de la pleine
    propriété ; une autre fiche au même nom ; un autre courriel (`regle_non_respectee`, exemple « autre_personne »
    de la route `detentions`) : à chaque fois, c'est le même refus, rien n'est confirmé et personne n'est prévenu.
  - `@edge` : majuscule, accent, espace, trait d'union ou apostrophe, droite ou courbe, qui diffère dans le nom,
    accepté, une lettre, refusé ; majuscules du courriel, acceptées ; courriel du constat déjà pris par une autre
    personne, fiche neuve sans courriel acceptée ; constat sans courriel, la fiche neuve n'en reçoit pas ; fiche
    déjà inscrite sans courriel, acceptée ; nom corrigé par la commande pendant la confirmation, l'un passe après
    l'autre et la confirmation relit le nom ; constat confirmé et courriel d'une personne nommée changé, à deux
    connexions : la confirmation d'abord, la personne en est prévenue dans cette ACP aussi ; le courriel d'abord, la
    confirmation compare au nouveau, et refuse s'il n'est pas celui du constat ; constat remplacé pendant que la
    confirmation attend une fiche, refusé (409 `etat_change`) ; deux confirmations, dans deux ACP, nomment les deux
    mêmes personnes dans l'ordre inverse : les deux passent, sans blocage ; vente confirmée et PV signé dans la même
    ACP, avec les mêmes personnes : les deux passent, sans blocage.
  - `@security` : le refus ne dit pas quelle personne diffère ; Bruno ne lit pas la fiche retenue avant la
    confirmation, ni dans un refus ; Sofia parmi les personnes du constat, elle ne le confirme pas, même avec
    d'autres acheteurs. Défauts à remettre : comparer le nombre de personnes ; vérifier la première seule ; comparer
    les personnes sans leurs droits ni leurs parts ; accepter toute fiche au même nom ; comparer à la lettre près ;
    accepter un courriel envoyé à la confirmation ; nommer la personne dans le refus ; ne regarder que la première
    personne pour savoir si le lot est à elle ; ne prendre que l'ACP ; comparer une fiche lue avant son verrou ;
    relire le constat avant les verrous ; verrouiller les fiches du nouveau constat après l'ACP ; verrouiller les
    fiches dans l'ordre de la demande ; prendre l'ACP avant les fiches à la signature d'un PV ; y suivre l'ordre du
    PV.
- **Note** : décidé par délégation du PO. La même règle vaut pour un transfert rectificatif et pour une correction
  (6.14, 6.20). Le gate ne compare ni les droits, ni les parts, ni l'écriture d'un nom : ces tests le prouvent.
  Après un refus, rien n'est écrit : chaque test à deux connexions se joue dans les deux ordres, sur PostgreSQL.

### 6.30 : Finir la désignation d'un mandataire
- **En tant qu'**indivisaire, **je veux** que la désignation de notre mandataire finisse quand le lot change de
  mains, **afin que** le lot suive ses titulaires.
- **Exigences** : FR-013, FR-043, FR-033, FR-045, SEC-003, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.23, 3.13, 4.7, 5.6
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/lots` : participation de nouveau suspendue, et comment la rétablir ; titulaire seul, sans
  mandataire.
- **Critère** : Étant donné C2 détenu par Ève et Marc, avec Ève pour mandataire, quand Sofia confirme le 25 juin la
  vente de la part d'Ève à Lin, faite le 15, alors la désignation est finie au 15 juin, et la participation de C2
  est suspendue jusqu'à une nouvelle désignation.
- **Tests** :
  - `@happy` : Ève et Marc vendent tout C2 à Ida et Lin : la désignation est finie ; Marc rachète la part d'Ève :
    elle est finie, et Marc, seul titulaire, vote sans désignation ; une nouvelle désignation s'inscrit ensuite pour
    le lot resté partagé.
  - `@negative` : la désignation d'Ève finie et C2 resté partagé, Ève vote pour ce lot, puis Marc sans être
    désigné : à chaque fois, c'est refusé et aucune voix n'est notée.
  - `@edge` : Marc vend sa part et Ève, mandataire, reste : la désignation continue ; mandataire jamais titulaire :
    elle continue tant qu'un de ceux qui l'ont donnée reste titulaire d'un lot partagé, et finit avec le dernier ;
    un appel ordinaire parti le 20 juin au nom d'Ève passe à Marc, premier titulaire inscrit, à la confirmation du
    25 ; Ève vend sa part, puis la rachète : la désignation ne reprend pas ; constat confirmé et mandataire du même
    lot inscrit, envoyés ensemble : ceux qui ont donné la désignation sont les titulaires au jour de l'inscription,
    dans les deux ordres, et sa fin est juste ; constat confirmé qui finit une désignation, et effacement de ce
    mandataire, envoyés ensemble : aucun blocage, l'effacement d'abord est refusé (exemple « mandataire_de_lot » du
    contrat), et refait après la confirmation, il passe.
  - `@security` : la vente confirmée, l'ancien mandataire ne vote plus et ne reçoit plus d'appel pour C2, même si
    personne ne l'a remplacé. Défauts à remettre : oublier l'un des trois cas ; ne regarder que le mandataire ;
    finir à tout transfert ; finir au jour de la confirmation ; laisser l'appel à une désignation finie ; calculer
    sur les titulaires du jour ; ne lire que les détentions en vigueur ; prendre pour auteurs de la désignation les
    titulaires du jour d'effet ; lire les titulaires avant le verrou de l'ACP ; verrouiller la fiche du mandataire
    après l'ACP.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Trois cas finissent une désignation : aucun de
  ceux qui l'ont donnée n'est encore titulaire ; un seul titulaire reste, sans droit partagé ; le mandataire était
  titulaire et ne l'est plus. Une seule fonction le calcule. Un vote émis entre l'acte et la confirmation, et une
  procuration donnée par ce mandataire, sont deux questions ouvertes du groupe B. La même fin après une correction se
  prouve en 6.20 et en 6.21, après un acte rectificatif en 6.14. L'ordre des titulaires est en 6.31.

### 6.16 : Revérifier un constat avant de le confirmer
- **En tant qu'**administratrice, **je veux** que ma confirmation soit refusée si le constat ne tient plus, **afin
  de** ne pas inscrire un titulaire sur des faits dépassés.
- **Exigences** : FR-043, FR-016, FR-013, SEC-002, SEC-009, SEC-014, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions` et `POST /acps/{acp}/reprise`
- **Après** : 6.12, 2.8, 2.9, 4.5
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/administration` : confirmation refusée, avec sa raison et qui doit agir : assemblée oubliée et son
  jour, reprise absente, reprise corrigée, détention plus récente.
- **Critère** : Étant donné le constat du 15 juin et une assemblée du 20 mai inscrite après lui, quand Sofia
  confirme, alors c'est refusé, le refus dit le jour de cette assemblée, et Nadia reste titulaire.
- **Tests** :
  - `@happy` : constat remplacé par Bruno, avec la procuration pour le 20 mai, puis confirmé ; reprise corrigée, ou
    première reprise inscrite, pendant qu'un constat attend, acceptée, puis la vente se confirme ; reprise inscrite
    à zéro après un refus, la même confirmation passe, 0,00 € de roulement est rendu et appelé.
  - `@negative` : assemblée tenue entre le compromis et l'acte, inscrite après le constat (`regle_non_respectee`,
    exemple « assemblee_oubliee » de la route `detentions`) ; reprise corrigée après le constat, l'acte est
    désormais du même jour ou d'avant (`regle_non_respectee`, exemple « avant_la_reprise » de la même route) ; ACP
    sans reprise, le refus dit de l'inscrire, même à zéro (exemple « reprise_absente ») ; transfert daté d'avant la
    détention en cours, inscrite depuis le constat (exemple « avant_la_detention ») : à chaque fois, la confirmation
    est refusée et Nadia reste titulaire ; vente confirmée, puis reprise corrigée (`regle_non_respectee`, exemple
    « vente_confirmee » du contrat) : c'est refusé, et ni la reprise, ni les soldes ne changent ; Ida, citée par le
    constat, effacée depuis : la confirmation est refusée (`regle_non_respectee`, exemple « fiche_effacee » de la
    route `detentions`), Nadia reste titulaire, et Bruno remplace le constat.
  - `@edge` : assemblée inscrite après le constat et tenue le jour même du compromis ou de l'acte, la confirmation
    est refusée ; tenue le 12 mars ou le 16 juin, la vente se confirme ; donation sans compromis, aucune assemblée
    ne la retient ; détention commencée le jour même de l'acte, la vente se confirme ; reprise corrigée et
    confirmation envoyées ensemble : la reprise d'abord, la confirmation relit les dates, la confirmation d'abord,
    la correction est refusée.
  - `@security` : le refus dit à Sofia le jour de l'assemblée, et rien d'autre : ni son contenu, ni une procuration,
    et la séance lui reste fermée ; constat remplacé et fiche d'Ida effacée avant la même confirmation : le refus
    est « fiche_effacee ». Défauts à remettre : ne vérifier les dates et les assemblées qu'au constat ; confirmer
    sans reprise en comptant zéro ; relire la reprise avant de prendre le verrou de l'ACP ; rendre à Sofia
    l'assemblée entière dans le refus ; ne regarder la fiche qu'au constat ; répondre `etat_change` ; contrôler la
    version d'abord.
- **Note** : décidé par délégation du PO. Que Sofia lise le jour de cette assemblée est gardé par le PO le
  2026-12-26. Qu'une reprise ne se corrige plus après une vente est gardé aussi, à confirmer par un comptable.

### 6.17 : Partager les charges au jour de la jouissance
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** ne porter que les charges de mes jours, **afin que**
  mon écart de clôture soit le mien.
- **Exigences** : FR-043, FR-035, FR-031, SEC-001
- **Points d'API** : aucun nouveau, ceux de 5.8 et 5.9
- **Après** : 6.11, 5.9, 5.17
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : chaque charge, sa date ou sa période, les jours portés ; écart de Nadia, écart
  d'Ida.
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
    reprise sont à Nadia. Au hasard : la part du vendeur et celle de l'acheteur font toujours celle du lot ; ACP
    neuve, reprise à zéro (cas g de FR-043) : à la clôture, Nadia reçoit 164,38 €, Ida doit 4,38 €, le roulement est
    à 0,00 € et la réserve à 600,00 €.
  - `@security` : Ida ne lit pas l'écart de Nadia, ni Nadia celui d'Ida ; toutes deux lisent les mêmes dates.
    Défauts à remettre : rendre l'écart du lot entier aux deux ; partager au jour de l'acte au lieu du jour de la
    jouissance ; ignorer une part envoyée au lieu de la refuser.
- **Note** : les exemples du contrat `vendeur_apres_cloture`, `acheteur_apres_cloture`,
  `vendeur_vente_avant_cloture` et `acheteur_vente_avant_cloture` servent de données de test. Décidé par délégation
  du PO. Le jour de la jouissance est à confirmer par un juriste, l'arrondi du partage et les deux écarts par un
  comptable.

### 6.20 : Corriger les premiers titulaires avant la reprise
- **En tant que** copropriétaire, **je veux** que le bon titulaire soit inscrit depuis le début, **afin que** la
  reprise se fasse à son nom.
- **Exigences** : FR-043, FR-013, FR-046, SEC-003, SEC-007, SEC-009, SEC-014, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes`, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.30, 2.8, 3.3
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : dossier de correction, motif, pièce, bons titulaires et parts ; en attente,
  remplacée, sans suite. `/administration` : correction à confirmer, avec le jour de la première inscription,
  calculé et pas à retaper, sans le motif.
- **Critère** : Étant donné A2 inscrit à Ida au lieu de Nadia, avant la reprise, quand Bruno constate la correction
  avec sa pièce et son motif, et que Sofia la confirme, alors Nadia détient A2 depuis la première inscription, aucun
  montant ne bouge, et toutes deux sont prévenues (cas a de FR-043).
- **Tests** :
  - `@happy` : dossier de correction, sans compromis, ni acte, ni jouissance, ni procuration ; puis la reprise
    inscrit -25,00 € à Nadia ; correction remplacée, dite sans suite, puis constatée de nouveau.
  - `@negative` : sans pièce (`champ_invalide`, exemple « correction_sans_piece » de la route `transfert`) ; sans
    motif (exemple « correction_sans_motif ») ; une date d'acte ou un compromis en plus ; un autre jour d'effet
    envoyé à la confirmation (exemple « effet_different » de la route `detentions`) ; titulaires changés par Sofia
    sans constat (`regle_non_respectee`, exemple « lot_deja_detenu » du contrat) ; constat de Bruno, son mandat
    échu : à chaque fois, c'est refusé, Ida reste titulaire et personne n'est prévenu.
  - `@edge` : Ève et Marc, une demie chacun, deviennent trois quarts et un quart : aucun montant ne bouge et C2
    reste au nom d'Ève (cas f) ; mandataire de C2 retiré des titulaires, il perd ce rôle et l'appel suivant est au
    premier titulaire inscrit ; mandataire jamais titulaire, tous ceux qui l'ont désigné remplacés, il perd ce rôle
    aussi ; une seconde correction remet les premiers titulaires, la désignation ne reprend pas ; correction
    refaite, la dernière compte ; le même jour d'effet envoyé, ou aucun, accepté ; correction de A2 après sa
    division, A2a et A2b suivent ; A2b corrigé à part, puis A2 : A2a change, A2b garde les siens ; remplacement et
    confirmation envoyés ensemble, un seul passe et l'autre reçoit `etat_change` ; correction confirmée et courriel
    d'un titulaire nommé changé, à deux connexions, même résultat qu'en 6.23.
  - `@security` : Sofia lit la pièce et les bons titulaires jusqu'à sa confirmation, jamais le motif ; elle ne
    confirme ni une correction pour un lot à elle, ni celle qu'elle a constatée, ni avec un code de plus de quinze
    minutes ; ni Lin, ni Paul ne sont prévenus ; une écriture échoue au milieu, rien n'a changé ; constat de
    correction et accès de Bruno fermé, envoyés ensemble : comme en 6.10. Défauts à remettre : regarder si le lot a
    changé de mains, au lieu de regarder s'il a un titulaire ; rendre à Sofia le constat entier ; prendre le jour
    envoyé ; laisser la pièce ouverte après ; ne vérifier le code que pour une vente ; oublier de prévenir la
    personne remplacée ; une transaction par effet ; ne regarder que le mandataire ; relire ceux qui l'ont désigné
    dans les détentions corrigées ; calculer la fin d'une désignation sur les seules détentions en vigueur ; ne
    prendre que l'ACP à la confirmation.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Que Sofia lise la pièce et les titulaires
  d'une correction est gardé par le PO le 2026-12-26. Une correction ne fige pas la reprise. Les montants d'après la
  reprise sont en 6.21. L'ordre des titulaires après une correction est en 6.31.

### 6.21 : Corriger les premiers titulaires après la reprise
- **En tant que** copropriétaire inscrite trop tard, **je veux** que le solde, les appels et les charges me
  reviennent, **afin de** porter ma part et elle seule.
- **Exigences** : FR-043, FR-034, FR-033, FR-045, SEC-001, SEC-003, SEC-007, SEC-009, SEC-018
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`, `GET /moi/donnees`
- **Après** : 6.20, 6.11, 5.9, 3.4
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : avoir de la personne remplacée, à rembourser, et la question du compte d'où
  l'argent venait. `/moi` : Ida lit ses paiements et son avoir, sans plus d'accès à l'ACP. `/acp/:id/ma-part` :
  Nadia, sa dette et pourquoi. `/acp/:id/lots` : trop tard, et quoi faire.
- **Critère** : Étant donné 25,00 € dus au départ, un appel de 504,00 € et 529,00 € payés par Ida, quand la
  correction pour Nadia est confirmée, alors Ida a 529,00 € d'avoir, Nadia doit 529,00 €, et le roulement reste à
  6 000,00 € (cas b de FR-043).
- **Tests** :
  - `@happy` : suite du cas b : Bruno rembourse 529,00 € à Ida, la trésorerie passe de 18 150,00 € à 17 621,00 €,
    Nadia paie, puis 2027 se ferme : Nadia a porté 1 881,00 €, soit 25,00 € de départ, 1 760,00 € de charges et
    96,00 € de réserve, et Ida est à 0,00 € (cas c).
  - `@negative` : un centime de plus que 529,00 € à rembourser à Ida (`regle_non_respectee`, exemple
    « avoir_depasse » du contrat) ; correction après la clôture (exemple « correction_exercice_clos » de la route
    `transfert`), ou après un transfert confirmé de A2 ou de A2b né de lui (exemple
    « correction_transfert_confirme ») ; vente de A2 confirmée pendant qu'une correction de A2 attend (exemple
    « correction_en_attente » de la route `detentions`) ; correction constatée avant une clôture, confirmée après
    (exemple « correction_trop_tard ») : à chaque fois, c'est refusé et ni les titulaires, ni un solde ne changent.
  - `@edge` : les 529,00 € venaient du compte de Nadia : Bruno contre-passe et réinscrit, 0,00 € chacune (cas d) ;
    avoir de départ de 200,00 € déjà remboursé à Ida : Nadia a 200,00 € et Ida doit rendre 200,00 € (cas e) ;
    transfert confirmé d'un autre lot, la correction de A2 passe ; clôture d'avant l'inscription du lot, la
    correction passe ; numéros G1 et G2 échangés, chacun a son constat ; les votes et les actes déjà validés
    restent ; tous ceux qui ont désigné le mandataire de C2 remplacés, sa désignation est finie, même s'il n'a
    jamais été titulaire, et les votes qu'il a donnés restent.
  - `@security` : dès la confirmation, la session ouverte d'Ida, sans autre titre, ne lit plus l'ACP ; Ida lit dans
    « toutes mes données » ses paiements et son avoir, ni appel, ni pièce, ni nom, ni paiement de Nadia ; Nadia ne
    lit pas ceux d'Ida ; Anne, qui encode, ne rembourse pas Ida ; Ida, remplacée puis remboursée, sans titre, est
    prévenue, et elle n'ouvre pas la pièce. Défauts à remettre : garder le titre d'Ida jusqu'à la prochaine
    connexion ; lire les paiements selon le lot ; faire passer les paiements avec les appels ; rendre ou réclamer du
    roulement ; oublier l'un des effets hors de la transaction ; exiger un titre pour prévenir ; ne regarder que le
    mandataire pour finir une désignation.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Que la personne remplacée lise ses paiements
  et son avoir est gardé par le PO le 2026-12-26. L'exemple « personne_remplacee » du contrat sert de donnée de
  test. Le gate ne refait que le cas b : les cas a, c, d, e et f se prouvent ici et en 6.20. Trop tard pour
  corriger, on passe par 6.14. Le constat relit la session de qui agit, comme en 6.20.

### 6.24 : Constater les titulaires d'un lot neuf
- **En tant que** copropriétaire, **je veux** que les titulaires d'un lot ajouté passent par un constat, **afin
  que** deux personnes les aient lus.
- **Exigences** : FR-012, FR-013, FR-043, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.21, 2.11
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : lot sans titulaire, qui attend le constat du syndic. `/administration` : ses
  titulaires à confirmer, et le jour d'effet de l'acte, calculé et pas à retaper.
- **Critère** : Étant donné un lot neuf ajouté à l'acte de base après le premier titre de syndic, quand Bruno
  constate ses titulaires et que Sofia les confirme, alors le lot a ses titulaires depuis l'effet de l'acte, et
  l'appel suivant peut partir.
- **Tests** :
  - `@happy` : lot oublié, ajouté par une correction de l'acte (exemple « correction_lot_sans_titulaire » du
    contrat) ; lot neuf d'un acte modificatif.
  - `@negative` : titulaires inscrits par Sofia sans constat (`regle_non_respectee`, exemple
    « lot_ne_d_une_correction » de la route `detentions`) ; constat sans pièce : à chaque fois, c'est refusé, et le
    lot reste sans titulaire.
  - `@edge` : après une clôture, accepté, et l'exercice clos ne change pas ; mandat de Bruno échu, le lot attend le
    constat du syndic suivant ; titre de Bruno clos depuis, la même règle vaut ; lot qui a reçu ses titulaires, une
    seconde correction suit les limites de 6.21, comptées depuis son inscription.
  - `@security` : Sofia ne confirme pas un lot neuf pour elle, ni avec un code de plus de quinze minutes ; le
    constat et l'acte qui retire ce lot envoyés ensemble, l'un passe après l'autre. Défauts à remettre : regarder
    seulement si le lot a des titulaires ; refuser ce constat après une clôture ; lire le titre de syndic en cours
    seul.
- **Note** : décidé par délégation du PO. Ce constat relit la session de qui agit, comme tout constat : 6.10.

### 6.18 : Clore quand une vente attend
- **En tant que** syndic, **je veux** que la clôture attende les ventes à confirmer, **afin de** ne pas fermer un
  exercice sur un mauvais titulaire.
- **Exigences** : FR-035, FR-043, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 6.15, 6.16, 6.17, 6.21
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : clôture retenue par une vente ou une correction, nommée, avec quoi faire.
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté et pas confirmé, quand Bruno clôt 2027 le 15 mars 2028,
  alors c'est refusé, et le refus nomme la vente, avec son lot et ses deux dates.
- **Tests** :
  - `@happy` : la vente confirmée, la même clôture passe et partage l'exercice ; dans un autre cas, le constat est
    dit sans suite, et la même clôture passe avec Nadia pour seule titulaire.
  - `@negative` : clôture du 15 mars 2028 avec un constat à confirmer (`regle_non_respectee`, exemple
    « vente_a_confirmer » du contrat) : acte du 15 juin 2027 ; jouissance le 1er décembre 2027 et acte le 15 janvier
    2028 ; acte du 15 février 2028 ; correction des premiers titulaires de A2 à confirmer, le refus nomme le lot
    (`regle_non_respectee`, exemple « correction_a_confirmer ») : à chaque fois, c'est refusé, l'exercice reste
    ouvert et aucun solde ne change.
  - `@edge` : vente ouverte sans aucun constat, la clôture passe ; clôture et constat envoyés ensemble : la clôture
    d'abord, elle passe, le constat est inscrit et 2027 ne change plus, le constat d'abord, la clôture est refusée ;
    clôture et confirmation envoyées ensemble : la clôture d'abord, elle est refusée et la confirmation passe, la
    confirmation d'abord, la clôture passe et partage l'exercice ; cent essais de chaque paire, aucun blocage et
    jamais un autre résultat ; correction confirmée, ou dite sans suite, la même clôture passe ; correction et
    clôture envoyées ensemble, une seule passe d'abord : la clôture, et le constat est refusé, ou le constat, et la
    clôture est refusée.
  - `@security` : une vente d'une autre ACP ne retient rien et n'est jamais nommée. Défauts à remettre : prendre un
    verrou sur la vente au lieu de l'ACP ; lire les constats avant de prendre le verrou ; ne regarder que le jour de
    l'acte ; chercher les ventes sans regarder l'ACP ; oublier les corrections dans ce qui retient la clôture.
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
- **Écran** : `/acp/:id/ma-part` : exercice déjà clos, jour où le partage commence, les deux côtés.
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

### 6.25 : Rendre une note tardive à qui avait payé
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** qu'une note de crédit revienne à qui a porté la
  charge, **afin que** la vente n'y change rien.
- **Exigences** : FR-032, FR-043, FR-035, SEC-001, SEC-007
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges` et la clôture
- **Après** : 5.18, 6.19
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : note tardive, sa charge d'origine, la part de chacune.
- **Critère** : Étant donné une note de 500,00 € reçue en 2028 sur la prime de 2027, et A2 vendu le 15 juin 2028,
  quand 2028 se ferme, alors les 80,00 € de A2 vont à Nadia, qui avait porté la prime (cas h de FR-043).
- **Tests** :
  - `@happy` : vente du 15 juin 2027 confirmée avant la clôture de 2027 : Nadia reçoit 36,16 € et Ida 43,84 € (cas
    i).
  - `@negative` : partage envoyé par l'écran ; note qui dépasse la charge de 2027 : à chaque fois, c'est refusé et
    aucun solde ne change.
  - `@edge` : même vente, apprise après la clôture de 2027 : Nadia reçoit 80,00 € et Ida rien (cas j) ; note sur une
    charge de la réserve, personne ne reçoit rien ; Nadia n'a plus de lot, son avoir se lit et se rembourse.
  - `@security` : Ida ne lit pas la part de Nadia, ni Nadia celle d'Ida ; l'écart de 2027 ne se modifie pas en base.
    Défauts à remettre : rendre la note aux titulaires du jour ; refaire le partage de 2027 au lieu de lire celui de
    sa clôture ; montrer à l'une la part de l'autre.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Une facture tardive suit sa vraie date :
  cela se prouve en 6.19.

### 6.26 : Suivre les comptes d'un lot divisé ou corrigé
- **En tant que** copropriétaire d'un lot divisé, **je veux** que chaque nouveau lot porte sa part, **afin que** le
  total du lot d'origine reste juste.
- **Exigences** : FR-012, FR-033, FR-035, FR-043, SEC-001, SEC-007
- **Points d'API** : aucun nouveau, ceux de 2.1, 5.6, 5.8 et 5.9
- **Après** : 6.17, 6.21, 2.11
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` et `/acp/:id/lots` : lot d'origine et lots nés de lui, ce qui reste à l'un et
  commence aux autres ; quotités corrigées.
- **Critère** : Étant donné A2 divisé le 1er juillet 2027 en A2a, 100 quotités, et A2b, 60, quand le trimestre
  suivant est appelé, alors A2a reçoit 315,00 € et A2b 189,00 €, et l'appel déjà parti reste à A2, au nom de Nadia.
- **Tests** :
  - `@happy` : Nadia vend A2b à Ida le 15 septembre, 180,00 € de roulement changent de main ; à la clôture, 175,29 €
    sont rendus à Nadia et 15,29 € réclamés à Ida, soit 160,00 € en tout.
  - `@negative` : constat de la vente de A2b daté d'avant la division ; correction des premiers titulaires de A2
    après la vente de A2b : à chaque fois, c'est refusé et ni un titulaire, ni un solde ne changent.
  - `@edge` : A2 saisi à 106 quotités au lieu de 160, corrigé après le premier appel de 2027 : à la clôture, A2
    porte 1 760,00 € sur 11 000,00 €, et la réserve appelée sur l'année reste de 87,90 €, au lieu de 96,00 € ;
    exercice déjà clos, il ne change pas ; A2 renuméroté A3, le solde de Nadia ne change pas ; les appels, les
    transferts confirmés et les votes d'avant restent.
  - `@security` : Ida lit le décompte de A2b depuis son acte, et rien de A2, ni de A2a ; les appels d'avant ne se
    modifient pas en base. Défauts à remettre : partager l'année entière selon les nouvelles quotités ; faire passer
    le solde de A2 aux nouveaux lots ; ouvrir A2 à qui détient un lot né de lui.
- **Note** : décidé par délégation du PO. L'exemple de la saisie corrigée est à confirmer par un comptable.

### 6.13 : Partager les frais extraordinaires
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** savoir qui porte les travaux votés autour de la
  vente, **afin de** ne payer que ma part.
- **Exigences** : FR-043, FR-033, FR-035, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, ceux de 5.6, 5.8 et 5.9
- **Après** : 6.19, 5.15
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : travaux votés autour de la vente, qui les porte et pourquoi. `/acp/:id/comptes` :
  l'appel qui a changé de personne.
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
- **Après** : 6.19, 6.21, 6.23, 6.30
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/lots` : transfert rectificatif, depuis la vente confirmée ou une correction trop tardive ;
  ce qui ne se corrige plus dans le produit.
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
    appelés pour le lot, au nom du mandataire ou du premier inscrit ; acte juste mais mauvaise fiche retenue : Bruno
    envoie la même pièce, le transfert vaut au jour de son constat et 480,00 € de roulement changent de main ;
    premiers titulaires faux, trop tard pour les corriger (6.21) : transfert rectificatif, au jour de son acte ou,
    si cet acte n'est pas après la reprise, au jour du constat, et 480,00 € changent de main ; C2 change de
    titulaires par un acte rectificatif : la désignation de son mandataire finit, ou continue, comme en 6.30.
  - `@security` : la vente confirmée ne se modifie pas en base ; Lin ne lit rien de ce qu'a payé Ida avant le 1er
    septembre ; Sofia ne lit que l'acte rectificatif, et ne le confirme ni si elle est l'acquéreuse, ni avec un code
    de plus de quinze minutes (`code_recent_requis`) ; qui a constaté cet acte ne le confirme pas ; une autre
    personne que celle du constat ne se confirme pas ; Bruno, avec un code de plus de quinze minutes, ne constate
    pas. Défauts à remettre : oublier l'âge du code quand la pièce est un acte rectificatif ; lire selon le lot sans
    regarder la date ; changer le titulaire dans la vente d'origine au lieu d'ajouter un transfert ; n'appliquer ces
    règles qu'à la première vente ; n'appliquer la fin d'une désignation qu'à une vente.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Qu'une erreur de date ou de procuration ne se
  corrige pas dans le produit est une limite de la 0.1.0, à confirmer par un juriste et par un comptable. Le constat
  de l'acte rectificatif relit la session de qui agit, comme tout constat : 6.10.

### 6.29 : Lire l'adresse pour un recommandé
- **En tant que** membre du conseil qui convoque sans syndic, **je veux** l'adresse des personnes à qui poster un
  recommandé, **afin que** chacune soit convoquée.
- **Exigences** : FR-008, FR-021, FR-045, SEC-001, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/assemblees/{assemblee}` et `GET /moi/donnees`
- **Après** : 6.2, 3.4, 3.8
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : après l'envoi, l'adresse à recopier pour chaque recommandé, et jusqu'à
  quand. `/moi` : qui a lu mon adresse, et quand.
- **Critère** : Étant donné l'ACP sans syndic et la convocation envoyée par Paul, quand il ouvre l'assemblée, alors
  il lit l'adresse postale d'Omar, convoqué par recommandé, et Omar lit dans ses données qui l'a lue, et quand.
- **Tests** :
  - `@happy` : Paul lit l'adresse d'Omar jusqu'à la séance (exemple « sans_syndic » du contrat) ; Nadia, qui
    présidait la dernière assemblée et convoque faute de conseil, a la même lecture ; Paul lit la liste à poster
    pour la convocation, puis pour le PV.
  - `@negative` : Lin demande l'adresse d'Omar : c'est refusé, aucune adresse n'est rendue et aucune trace ne naît.
  - `@edge` : convocation annulée, l'adresse se ferme, puis une nouvelle convocation la rouvre pour ses seuls
    destinataires ; Omar convoqué par courriel cette fois, son adresse reste fermée ; Claire en fonction avant la
    séance, elle se ferme pour Paul ; deux lectures, deux traces.
  - `@security` : ni l'aperçu, ni le brouillon ne la portent ; après l'envoi, Paul lit celle d'Omar, jamais celle de
    Nadia, convoquée par courriel, ni un courriel, ni un téléphone ; un autre membre du conseil n'en voit aucune ;
    qui convoque au titre du cinquième, ou après une requête, non plus ; la séance tenue, elle se ferme, même avec
    une page restée ouverte ; la trace, l'annonce, la pièce de la convocation, l'export et les journaux ne la
    contiennent pas. Défauts à remettre : la rendre à tout le conseil ; ne pas relire l'état de l'assemblée ;
    recopier l'adresse dans la trace.
- **Note** : décidé par délégation du PO, puis gardé par le PO le 2026-12-26, à confirmer par un juriste. Qui
  convoque au titre du cinquième, ou après une requête, passe par la liste des participants (2.7).

### 6.31 : Garder l'ordre des titulaires
- **En tant que** cotitulaire, **je veux** que l'ordre des titulaires de mon lot suive une règle écrite, **afin de**
  savoir à qui l'appel s'adresse.
- **Exigences** : FR-013, FR-033, FR-043, SEC-007
- **Points d'API** : aucun
- **Après** : 6.12, 6.21, 6.23, 6.30
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : `/acp/:id/lots` : les titulaires, dans leur ordre ; `/acp/:id/comptes` : à qui l'appel s'adresse.
- **Critère** : Étant donné C2 détenu par Ève et Marc, sans mandataire, quand Ève vend sa part à Lin, alors le lot
  rend Marc, puis Lin, et l'appel suivant est à Marc.
- **Tests** :
  - `@happy` : vente à Ida et Lin, le constat nomme Ida puis Lin, la confirmation Lin puis Ida : elle passe, le lot
    rend Lin puis Ida, et l'appel suivant est à Lin.
  - `@negative` : la confirmation oublie Lin : c'est refusé, « autre_personne », et l'ordre du lot ne change pas.
  - `@edge` : Marc, premier de deux, vend une partie de sa part : il reste premier ; Marc, second, rachète une
    partie de la part d'Ève : Ève puis Marc ; Ève vend tout, puis rachète : Marc puis Ève, et l'appel est à Marc ;
    correction, avant puis après la reprise, qui remplace Ève par Ida et garde Marc, nommés Ida puis Marc : Marc
    puis Ida, et l'appel est à Marc.
  - `@security` : le jour et le rang gardés avec une détention ne se modifient pas en base ; l'appel, le paiement et
    l'avoir prennent le même premier titulaire. Défauts à remettre : trier par nom ; prendre l'ordre du constat ;
    faire perdre son rang à qui change de part ; trier par dernière inscription ; rendre son ancien rang à qui
    rachète ; faire passer un nouveau titulaire avant qui reste ; laisser changer le rang en base.
- **Note** : décidé par délégation du PO, et à confirmer par un juriste pour la personne à qui l'appel s'adresse.
  L'ordre à une date passée est en 6.6.
