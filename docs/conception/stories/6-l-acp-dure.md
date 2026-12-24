# Epic 6 : L'ACP dure

Incrément 4. Les moments où tout se perd d'habitude.

### 6.1 : Vivre avec un mandat échu
- **En tant que** copropriétaire, **je veux** qu'un syndic échu garde le strict nécessaire, **afin que** l'ACP
  continue sans le laisser s'installer.
- **Exigences** : FR-008, FR-032, FR-034, SEC-003
- **Points d'API** : aucun nouveau
- **Après** : 5.11
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné le mandat de Bruno échu la veille, quand la chaudière casse, alors Bruno encode, valide et
  paie la réparation, avec un motif visible de tous. Hors convocation, urgence, reprise et transmission, tout lui est
  refusé.
- **Tests** :
  - `@happy` : mode restreint, copropriétaires prévenus, facture d'un contrat en cours payée, puis renouvellement.
  - `@negative` : paiement non urgent ; urgence sans motif ; appel de fonds ; avoir à rembourser.
  - `@edge` : dernier jour du mandat, tout passe, le lendemain, non ; échéance pendant une séance ouverte ; mandat échu
    dès la reprise.
  - `@security` : la délégation d'Anne s'éteint le même jour, même si sa session est ouverte ; Bruno, sous son titre
    échu, n'encode rien d'ordinaire. Défaut à remettre : garder l'état du titre en mémoire pendant la session.
- **Note** : l'étendue de ce que garde un syndic échu est à confirmer par un juriste.

### 6.2 : Sortir d'une absence de syndic
- **En tant que** copropriétaire, **je veux** que l'ACP nomme un syndic elle-même, **afin de** ne pas rester
  bloquée.
- **Exigences** : FR-008, FR-021, FR-022, SEC-003, SEC-015
- **Points d'API** : aucun nouveau, ceux de l'assemblée
- **Après** : 6.1
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Étant donné une ACP sans syndic, quand Paul convoque au nom du conseil, alors il écrit le seul point
  permis, tient la séance, puis dépose les procurations et le PV signé qui nomme Claire.
- **Tests** :
  - `@happy` : Paul lit les noms à convoquer, convoque, tient la séance, dépose le PV ; Sofia confirme Claire.
  - `@negative` : un second point ; un autre objet que la nomination ; Nadia, qui n'a pas convoqué, ne note rien.
  - `@edge` : pas de conseil, le président de la dernière assemblée convoque ; aux Bornes, ni conseil, ni président
    connu, L1 et L2 ont 200 quotités et convoquent, L1 seul, à 199, est refusé ; quorum manqué, seconde séance.
  - `@security` : aucun paiement ne part ; Paul ne voit aucune adresse parmi les destinataires, puis plus aucun nom une
    fois le PV transmis ; il ne tient aucune autre assemblée ; le conseil ne reçoit aucun autre pouvoir du syndic. Défaut
    à remettre : laisser ouverte la lecture des noms après le PV transmis.
- **Note** : que la personne qui convoque lise ces noms est décidé par délégation du PO, **à relire par le PO**. Pour
  poster, elle demande la liste des participants sous son titre de copropriétaire.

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
  - `@negative` : passation d'une ACP dont le mandat est en cours, elle n'existe pas ; Karim ne la lit pas.
  - `@edge` : trentième jour, puis trente et unième avec alerte ; mandat clos le jour où l'autre commence ; élément vide,
    listé comme manquant.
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
  - `@negative` : lot inconnu ; élément sans montant, ni pièce, ni explication.
  - `@edge` : quinzième jour, puis seizième avec alerte ; vente sans aucun arriéré ; lot sans procès en cours, le dossier
    le dit.
  - `@security` : Omar ne lit pas la vente de Nadia ; Sofia ne voit ni la vente, ni les six informations ; la
    correspondance d'avocat n'entre jamais dans le dossier. Défaut à remettre : rendre à Sofia la vente en cours avant
    l'acte.
- **Note** : le module `dossier` conduit la vente. Il demande les montants à `comptes`. Le contenu du dossier est à
  confirmer par un juriste.

### 6.5 : Ouvrir un dossier au notaire
- **En tant que** notaire, **je veux** un lien vers le dossier, **afin de** préparer l'acte sans compte.
- **Exigences** : FR-043, FR-015, SEC-013, SEC-015, SEC-018
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/lien`, `DELETE /acps/{acp}/ventes/{vente}/lien`, `GET /liens/{jeton}`
- **Après** : 6.9, 2.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand le notaire ouvre le lien, alors il voit ce dossier seul, tel qu'il était à la création, et
  l'ouverture est inscrite.
- **Tests** :
  - `@happy` : lien créé pour les informations, ouvert, une pièce téléchargée, puis retiré ; second lien pour les
    relevés, avec la liste des participants que le notaire a demandée, et cette demande est inscrite.
  - `@negative` : lien expiré, retiré ou inconnu, même réponse.
  - `@edge` : lien demandé pour trente jours, accepté, pour trente et un, refusé ; nouveau lien, l'ancien s'éteint ;
    pièce ajoutée après la création, absente du dossier.
  - `@security` : jeton deviné ou modifié ; pièce d'un autre dossier refusée ; sans demande du notaire, aucun nom de
    participant ; après une ouverture, puis une erreur, le jeton est cherché dans tous les journaux et n'y est pas ; un
    code de plus de quinze minutes ne crée aucun lien. Défauts à remettre : écrire le chemin entier dans le journal des
    erreurs ; accepter un lien sans fin.
- **Note** : la page lit le jeton après « # ». Le masquage par l'entrée dépend de Sluis (ADR 0071) : il se prouve en
  recette, pas ici.

### 6.6 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était, **afin de** comprendre une
  décision ancienne.
- **Exigences** : FR-044, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, les lectures acceptent une date
- **Après** : 6.3, 6.10, 2.3
- **Couches** : application, adapter, écran · **Taille** : M
- **Critère** : À la date de l'assemblée, Paul voit les lots, les titulaires et les titres de ce jour, et les
  corrections faites depuis sont signalées.
- **Tests** :
  - `@happy` : état du 12 mars, lu avant puis après la vente de A2 : le même, et Nadia y détient A2.
  - `@negative` : date future.
  - `@edge` : avant l'inscription ; jour d'un changement de syndic.
  - `@security` : la lecture passée suit les droits d'aujourd'hui : Nadia, qui a vendu, ne lit pas l'ACP à une date où
    elle détenait A2. Défaut à remettre : chercher le titre à la date demandée au lieu d'aujourd'hui.

### 6.7 : Montrer que l'ACP dure
- **En tant que** PO, **je veux** voir les flux 5, 6 et 7 en entier, **afin de** juger la 0.1.0.
- **Exigences** : FR-004, FR-006, FR-008, FR-021, FR-042, FR-043, SEC-001, SEC-024
- **Points d'API** : aucun
- **Après** : 6.2, 6.5, 6.6, 6.8, 6.11
- **Couches** : écran, tests · **Taille** : L
- **Critère** : Les Tilleuls changent de syndic sans perdre une donnée, et les sept flux passent.
- **Tests** :
  - `@happy` : les douze parcours de [parcours.json](../parcours.json), avec un compte par rôle ; les flux 5, 6 et 7 sont
    filmés.
  - `@negative` : une règle du modèle visée par la 0.1.0 sans son test fait refuser la release.
  - `@edge` : une sauvegarde restaurée rend la même ACP, une chaîne intacte, et rejoue les effacements.
  - `@security` : les 28 exigences SEC ont leur test, et chacun échoue quand on remet son défaut (sécurité, § 5) ; revue
    par un agent neuf, sans contexte. Défaut à remettre : retirer un seul de ces tests, la release est refusée.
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
  - `@negative` : remise déclarée complète avec une pièce obligatoire absente ; seconde remise.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit et lit ; remise faite le trente et unième
    jour, acceptée avec son retard affiché.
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
  - `@negative` : relevé sans montant, ni pièce, ni explication.
  - `@edge` : relevés demandés sans que les informations l'aient été ; décès au lieu d'une vente ; appel voté entre la
    première demande et l'acte ; trentième jour, puis trente et unième avec alerte.
  - `@security` : une seconde demande complète la vente ouverte et ne montre rien d'un autre lot ; la partie adverse d'un
    litige n'en lit pas les pièces par ce chemin. Défaut à remettre : joindre toutes les pièces du litige au relevé.

### 6.10 : Constater et confirmer l'acte
- **En tant que** syndic, **je veux** constater l'acte et que l'administratrice le confirme, **afin que** le lot change
  de mains une seule fois.
- **Exigences** : FR-043, FR-004, FR-013, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.9, 2.4, 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Bruno constate l'acte du 15 juin 2027 avec l'avis du notaire, alors rien ne change encore. Quand
  Sofia le confirme, alors Ida est titulaire de A2 à cette date et le titre de Nadia se clôt.
- **Tests** :
  - `@happy` : acte constaté, lu par Sofia, confirmé par la route de 2.4 ; l'écran conseille à Bruno l'avis du notaire,
    ou l'acte avec le prix masqué.
  - `@negative` : sans date d'acte ; sans la pièce ; confirmation d'une vente sans acte constaté.
  - `@edge` : décès, avec deux héritiers en indivision ; deux acquéreurs ; Nadia détient un autre lot, elle garde son
    titre ; deux confirmations en même temps, une seule passe.
  - `@security` : Sofia lit cet acte et lui seul, puis plus rien une fois la confirmation donnée ; elle ne confirme pas
    une vente dont elle est l'acquéreuse ; avec un code de plus de quinze minutes, elle ne confirme pas ; Ida ne voit rien
    avant ; un courriel préparé ne remplace pas celui d'une personne déjà inscrite. Défauts à remettre : laisser l'acte
    lisible après la confirmation ; écrire le courriel préparé dans la fiche existante.
- **Note** : que l'administratrice lise l'acte de vente est validé par le PO. Le module `dossier` conduit, `statuts`
  inscrit le titulaire. **Question ouverte** au Product Manager : le jour de jouissance quand il diffère de l'acte.

### 6.11 : Séparer les comptes du vendeur et de l'acheteur
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** mon seul décompte, **afin de** savoir ce que je dois ou
  ce qu'on me doit.
- **Exigences** : FR-043, FR-035, FR-033, FR-031, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, ceux de 5.7, 5.8 et 5.9
- **Après** : 6.10, 5.9
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Quand la vente de A2 est confirmée, alors Nadia lit 480,00 € de roulement rendus et Ida, partie de zéro,
  480,00 € appelés à l'entrée, avec le compte où les payer et le reste dû. La réserve ne bouge pas.
- **Tests** :
  - `@happy` : la table de FR-043, ligne par ligne : Nadia remboursée, solde de 0,00 € ; à la clôture, charges du lot de
    1 760,00 €, dont 795,62 € pour Nadia, soit 165 jours sur 365, et 964,38 € pour Ida ; écarts de 164,38 € et de
    -4,38 €, qui font les 160,00 € du lot.
  - `@negative` : paiement après l'acte au nom d'une personne qui n'a jamais détenu ce lot.
  - `@edge` : facture à cheval, partagée au jour près et au centime ; appel voté entre le compromis et l'acte, avec puis
    sans procuration de l'acheteuse ; lot vendu entre deux appels ; Nadia paie une dette après l'acte, son solde bouge,
    celui d'Ida non ; Ida avait déjà un lot, le départ de ce lot ne change pas.
  - `@security` : après l'acte, Nadia ne lit ni les pièces, ni les comptes, ni ce que paie Ida ; Ida ne lit ni les
    paiements, ni l'écart de Nadia ; toute autre lecture sous le titre clos est refusée. Défaut à remettre : filtrer le
    décompte sur le lot et non sur la personne titulaire.
- **Note** : les exemples `vendeur_apres_cloture` et `acheteur_apres_cloture` du contrat servent de données de test. Le
  décompte de l'ancien copropriétaire est décidé par délégation du PO, **à relire par le PO** et à confirmer par un
  juriste. La base du roulement rendu, le départ à zéro, les mouvements du vendeur après l'acte et les deux écarts sont
  à confirmer par un comptable. **Questions ouvertes** au Product Manager : le jour de jouissance dans « ma part » quand
  il diffère de l'acte ; `Mouvement.titulaire` sur les paiements du vendeur faits avant l'acte.
