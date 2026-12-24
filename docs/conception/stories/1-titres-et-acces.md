# Epic 1 : Titres et accès

Incrément 1. Qui êtes-vous, et au nom de quoi agissez-vous ?

L'ordre de travail est dans le [README](README.md#ordre-de-travail) : il mêle les epics 1, 2 et 3.

### 1.1 : Se connecter
- **En tant que** personne inscrite, **je veux** me connecter et voir mes titres, **afin de** choisir celui
  sous lequel j'agis.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-006, SEC-016
- **Points d'API** : `POST /session`, `DELETE /session`, `GET /moi`
- **Après** : 0.2, 0.6, 1.12
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Sofia, créée par la commande du serveur et déjà activée (1.12), quand elle se connecte,
  alors elle voit qu'elle administre et qu'elle n'a aucun titre.
- **Tests** :
  - `@happy` : connexion, lecture de ses titres, déconnexion.
  - `@negative` : mauvais mot de passe, courriel inconnu : un seul message, qui invite à vérifier le courriel, le
    mot de passe et, si on en a un, le code.
  - `@edge` : aucun titre en cours, la personne ne voit que ses propres données ; session de douze heures passées,
    refusée, il faut se reconnecter.
  - `@security` : même réponse et même durée pour un courriel inconnu ; essais ralentis par compte et par origine ;
    session révoquée inutilisable ; demande venue d'un autre site refusée ; aucun compte par défaut. Défauts à
    remettre : répartir les essais entre deux adresses ; garder l'ancienne session après la déconnexion ; ne plus
    vérifier l'origine.
- **Note** : le choix entre deux titres se prouve en 1.8, dès qu'un titre existe. Le centième échec de suite, qui
  demande un nouveau lien, se prouve en 1.4 : c'est là que ce lien existe. L'en-tête d'adresse cru d'une seule
  entrée déclarée est prouvé en 0.7. Se connecter sans second facteur reste permis : le refus
  `second_facteur_requis` se prouve sur les gestes, en 1.2 et en 1.5.

### 1.2 : Activer le second facteur
- **En tant que** syndic, **je veux** un second facteur, **afin qu'**un mot de passe volé ne suffise pas.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-018
- **Points d'API** : `POST /moi/second-facteur`
- **Après** : 1.1
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Sofia sans second facteur, quand elle prépare le sien puis donne un code, alors il
  devient actif et ses codes de secours s'affichent une seule fois.
- **Tests** :
  - `@happy` : secret, code, activation, codes de secours, puis connexion avec un code.
  - `@negative` : code faux, code périmé, code absent : le même message qu'en 1.1.
  - `@edge` : secret redemandé, l'ancien ne marche plus ; code de secours utilisé deux fois, le second essai est
    refusé ; code de la période d'avant accepté, celui d'encore avant refusé.
  - `@security` : code rejoué refusé ; remplacer un facteur actif sans l'avoir passé, ou avec un code de plus de
    quinze minutes, est refusé ; activer ferme les autres sessions. Défauts à remettre : accepter un code deux
    fois ; remplacer le facteur avec une session d'une heure.
- **Note** : deux refus naissent ici, et chaque route s'en sert ensuite. `second_facteur_requis` : pour
  l'administratrice, le syndic et tout titre qui valide, paie ou appelle. `code_recent_requis` : pour un geste
  sensible, après quinze minutes. Sans second facteur, on redonne son mot de passe. Deux refus 429 ne se confondent
  pas : `trop_d_essais`, pour trop de codes faux, est prouvé ici ; `trop_de_demandes` l'est en 1.8. Téléphone et
  codes de secours perdus : aucune route ne rend l'accès, seule la commande du serveur le fait (1.13).

### 1.3 : Inscrire une personne
- **En tant qu'**administratrice, **je veux** inscrire une personne une seule fois, **afin qu'**elle retrouve
  toutes ses ACP avec un compte.
- **Exigences** : FR-002, SEC-006, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /personnes`, `GET /personnes`
- **Après** : 1.2, 0.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Sofia inscrit Claire, alors Claire reçoit un lien à usage unique, valable sept jours, et
  choisit un mot de passe de quinze caractères au moins.
- **Tests** :
  - `@happy` : un humain, puis une société ; Claire ouvre son lien et pose son mot de passe, par la route de 1.12.
  - `@negative` : courriel mal formé ; un syndic sans courriel.
  - `@edge` : personne déjà inscrite, sa fiche est proposée et aucune seconde n'est créée ; Omar, sans courriel, est
    inscrit sans compte et recevra tout sur papier ; un courriel ajouté plus tard à sa fiche lui envoie un lien, qui
    ouvre un compte ; lien expiré ou déjà utilisé, refusé, et Claire en demande un nouveau.
  - `@security` : Sofia sans second facteur est refusée (`second_facteur_requis`) ; inscrire de nouveau Claire avec
    un autre courriel ne change pas sa fiche ; la réponse à un lien refusé ne dit pas si le courriel est connu ; une
    personne non administratrice ne cherche personne, et chaque recherche est tracée. Défauts à remettre : traiter
    « pas de second facteur » comme « second facteur passé » ; répondre « déjà utilisé » ; écrire le nouveau
    courriel dans la fiche existante.
- **Note** : le contrat ne dit pas encore par quelle route on ajoute un courriel à la fiche d'Omar, qui n'a pas de
  compte. L'Architecte le fixe avant d'ouvrir cette story.

### 1.4 : Retrouver son accès
- **En tant que** syndic bénévole, **je veux** un nouveau lien quand j'ai oublié mon mot de passe, **afin de**
  ne pas attendre l'administratrice.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-006, SEC-018
- **Points d'API** : aucun nouveau, `POST /activation` avec un courriel seul, puis avec l'usage
  `mot_de_passe_oublie`
- **Après** : 1.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Bruno qui a oublié son mot de passe, quand il donne son courriel, alors il reçoit
  un lien valable une heure, et ses anciennes sessions se ferment au changement.
- **Tests** :
  - `@happy` : demande, lien, nouveau mot de passe, connexion avec le code.
  - `@negative` : lien expiré ; nouveau mot de passe de quatorze caractères.
  - `@edge` : deux demandes de suite, le nouveau lien annule le précédent, qui est refusé ; quatre-vingt-dix-neuf
    échecs de suite, le bon mot de passe passe encore, ralenti ; au centième, il ne suffit plus, et un nouveau lien
    rend l'accès.
  - `@security` : même réponse et même durée pour un courriel inconnu ; envois limités ; la session ouverte par le
    lien n'a pas passé le second facteur, qui reste exigé : agir comme syndic ou le remplacer est refusé. Défauts à
    remettre : envoyer le courriel avant de répondre ; lever le second facteur avec le lien ; garder les anciennes
    sessions ; ne plus compter les échecs.

### 1.5 : Inscrire une ACP
- **En tant qu'**administratrice, **je veux** inscrire une ACP sur pièce, **afin qu'**elle existe avant toute
  autre donnée.
- **Exigences** : FR-001, SEC-012, SEC-018
- **Points d'API** : `POST /acps`, `GET /acps`
- **Après** : 1.2, 0.5
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné les statuts transcrits, quand Sofia inscrit « Les Tilleuls », alors l'ACP existe,
  sans syndic, et sa première pièce est la preuve de transcription.
- **Tests** :
  - `@happy` : inscription complète ; le fichier joint devient la première pièce, commune.
  - `@negative` : pièce absente, numéro d'entreprise invalide, statuts non transcrits ; pièce de
    20 000 001 octets.
  - `@edge` : même numéro inscrit deux fois en même temps, une seule ACP créée ; pièce de 20 000 000 octets,
    acceptée ; stockage injoignable, ni ACP ni pièce.
  - `@security` : une personne non administratrice est refusée (`titre_insuffisant`) ; Sofia, connectée sans second
    facteur, l'est aussi (`second_facteur_requis`), et le refus demande son code ; une page HTML nommée `.pdf` est
    refusée. Défauts à remettre : traiter « pas de second facteur » comme « second facteur passé » ; croire
    l'extension du fichier.
- **Note** : la liste porte `confirmations_en_attente`, montré à la seule administratrice. Il vaut zéro ici et se
  prouve en 1.6. Cette story finit aussi la preuve de FR-050 : la première administratrice, née en 1.12, inscrit Les
  Tilleuls et n'y a aucun titre.

### 1.6 : Inscrire, confirmer et clore un titre
- **En tant qu'**administratrice, **je veux** inscrire un titre sur pièce, **afin que** la personne agisse pour
  cette ACP, et pour elle seule.
- **Exigences** : FR-004, SEC-003, SEC-006, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /acps/{acp}/titres`, `GET /acps/{acp}/titres`, `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 1.5, 1.3, 3.1
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné un titre de syndic préparé pour Bruno, quand Sofia lit le PV signé puis le confirme,
  alors le mandat commence à sa date. Avant cela, Bruno ne peut rien.
- **Tests** :
  - `@happy` : syndic, membre du conseil, commissaire, comptable externe ; syndic provisoire sur jugement, avec sa
    mission ; titre préparé, montré avec sa date de préparation, compté dans la liste des ACP, puis confirmé.
  - `@negative` : pièce absente ; mandat de plus de trois ans, avec l'article ; société sans représentant ;
    confirmation avec d'autres dates ou d'autres pouvoirs que ceux préparés.
  - `@edge` : trois ans jour pour jour, accepté, un jour de plus, refusé ; deux syndics titulaires à la même date,
    le second est refusé ; syndic nommé par le ROI, son titre cesse à la première assemblée ; mandat judiciaire
    révoqué par l'assemblée, refusé, car seul le juge le révoque ; conseil et commissaire, leur titre cesse à
    l'assemblée ordinaire suivante, sauf nouvelle élection.
  - `@security` : sans titre, seule l'administratrice passe, les autres reçoivent la réponse d'une ACP inconnue ;
    Sofia ne s'inscrit aucun titre, une autre administratrice le fait ; elle lit la seule pièce à confirmer, et
    plus après la confirmation ; confirmer avec un code de plus de quinze minutes est refusé ; un titre préparé
    avec un autre courriel ne change pas une fiche existante ; un syndic n'entre ni au conseil, ni comme
    commissaire. Défauts à remettre : laisser Sofia s'inscrire ; laisser la pièce lisible après la confirmation ;
    écrire dans la fiche les coordonnées préparées.
- **Note** : le titre préparé vient ici des données d'essai. Il naît vraiment d'une délégation en 1.9 et d'un PV
  en 4.9. L'annonce aux copropriétaires, et celle d'un titre qui attend depuis deux jours, viennent en 3.3.
  Jusqu'à la story 6.1, un mandat échu ne permet plus rien, sauf la reprise (2.8). C'est plus strict que la
  cible.

### 1.7 : Tenir les preuves du mandat
- **En tant que** copropriétaire, **je veux** voir si le syndic est assuré et déclaré, **afin de** réagir s'il
  ne l'est pas.
- **Exigences** : FR-004
- **Points d'API** : `PUT /acps/{acp}/preuves-du-syndic`
- **Après** : 1.6, 1.8
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire syndic et la BCE qui nomme encore Bruno, quand Nadia ouvre l'ACP, alors elle
  voit l'écart, jusqu'à la preuve de la correction.
- **Tests** :
  - `@happy` : Claire ajoute déclaration à la BCE, assurance et agréation, une par une, et plus rien ne
    manque ; dans une autre ACP, Sofia inscrit la déclaration.
  - `@negative` : envoi sans aucune preuve ; déclaration ou assurance sans sa pièce.
  - `@edge` : ACP sans syndic alors que la BCE en nomme un, l'écart est affiché à tous ; mandat gratuit, mêmes
    preuves, sauf l'agréation, qui n'est pas demandée ; une preuve envoyée seule ne change pas les autres ; même
    numéro d'entreprise, aucun écart, même si le nom s'écrit autrement ; sans numéro, le nom décide.
  - `@security` : une preuve manquante n'empêche pas d'agir, mais personne ne peut masquer le signalement ; Nadia
    et Karim n'inscrivent aucune preuve. Défaut à remettre : croire un `conforme_au_titre` envoyé par l'écran.
- **Note** : l'extrait à afficher sous huit jours est préparé ici, avec son échéance.

### 1.8 : Entrer dans une ACP
- **En tant que** titulaire d'un titre, **je veux** ouvrir mon ACP, **afin de** remplir mon rôle sans rien voir
  des autres.
- **Exigences** : FR-005, FR-003, SEC-001, SEC-002, SEC-003, SEC-017
- **Points d'API** : `GET /acps/{acp}`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné Claire, syndic des Tilleuls seulement, quand elle demande Le Parc, alors la
  réponse est la même que pour une ACP qui n'existe pas.
- **Tests** :
  - `@happy` : lecture avec un titre en cours, avec `mandat_fin` ; Bruno, copropriétaire puis syndic, n'y lit pas
    les mêmes `droits`.
  - `@negative` : titre à venir, titre clos, titre à confirmer.
  - `@edge` : titre qui se termine pendant la session, le geste suivant est refusé ; deux titres, on agit sous un
    seul à la fois et l'acte le dit ; ACP sans syndic, `mandat_fin` est absent ; trois centième demande en une
    minute acceptée, la suivante refusée (429 `trop_de_demandes`), et `Retry-After` dit quand revenir ; mille deux
    centième demande vers l'ACP acceptée, la suivante refusée, et Le Parc répond toujours.
  - `@security` : pour chaque route servie, objet d'une autre ACP dans le chemin, le corps ou une pièce, et
    `Titre-Id` d'une autre personne ; un geste absent de `droits` est refusé même appelé directement ; un geste de
    la liste est refusé si le titre a changé depuis ; les demandes de trop d'une personne ne ralentissent aucune
    autre ; sans accès à l'ACP, la réponse est 404 et la limite de l'ACP n'est pas entamée. Défauts à remettre :
    accepter un titre sans regarder à qui il est ; croire `droits` au lieu de vérifier ; compter les demandes par
    adresse du client ; compter pour l'ACP avant de vérifier l'accès.
- **Note** : ce test `@security` est rejoué pour chaque route ajoutée ensuite, limites comprises. 300 demandes par
  minute et par personne, 1 200 par ACP : chiffres de départ, décidés par délégation du PO, à revoir à la première
  mesure.

### 1.9 : Déléguer
- **En tant que** syndic, **je veux** confier une part de mon travail, **afin que** mon comptable encode sans
  partager mon compte.
- **Exigences** : FR-006, SEC-003, SEC-006, SEC-018
- **Points d'API** : `POST /acps/{acp}/delegations`
- **Après** : 1.8, 3.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Bruno qui prépare la délégation d'Anne, quand Sofia la confirme sur ce que montre le
  titre, alors Anne peut encoder. Avant cela, la délégation n'ouvre rien.
- **Tests** :
  - `@happy` : délégation d'encodage préparée par Bruno, confirmée par Sofia, puis retirée par Bruno ; après deux
    jours d'attente, l'ACP est prévenue.
  - `@negative` : délégation de validation sans décision d'assemblée ; ou avec un PV d'avant l'inscription de
    l'ACP (A8).
  - `@edge` : le mandat finit avant la délégation, qui s'éteint avec lui, et Karim, mandaté par l'ACP, garde son
    accès ; le mandat finit avant la confirmation, qui est refusée.
  - `@security` : Bruno ne confirme pas la délégation qu'il a préparée ; Sofia n'ouvre pas son document ; la
    réponse est la même qu'Anne ait déjà un compte ou non, et la liste des titres ne montre pas sa fiche à
    Bruno ; redéléguer est refusé ; appartenir au cabinet n'ouvre rien. Défauts à remettre : ouvrir l'accès dès
    la préparation ; rendre `personne` à Bruno ; garder la délégation après la fin du mandat.
- **Note** : confirmer une délégation est un droit validé par le PO. Encoder, valider, payer ou appeler donne
  aussi la lecture des comptes (T5) : décidé par délégation du PO, **à relire par le PO**. Cette lecture se prouve
  en 5.1, et la validation avec une décision en 5.4.

### 1.10 : Dépanner une ACP
- **En tant qu'**administratrice, **je veux** un accès court et motivé, **afin d'**aider sans détenir un accès
  permanent.
- **Exigences** : FR-007, SEC-014, SEC-018, SEC-023
- **Points d'API** : `POST /depannages`, `POST /depannages/{depannage}/fin`, `GET /acps/{acp}/depannages`
- **Après** : 1.8, 3.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Sofia ouvre un dépannage d'une heure avec son motif, alors l'ACP est prévenue et chaque
  lecture est inscrite.
- **Tests** :
  - `@happy` : ouverture, lecture d'une pièce, fin ; Nadia lit qui a lu quoi.
  - `@negative` : motif vide ; plus de quatre heures ; second dépannage pendant le premier.
  - `@edge` : quatre heures juste, acceptées ; expiration pendant une lecture, la lecture suivante est refusée ;
    deux ouvertures en même temps, une seule réussit, l'autre dit qu'un dépannage est déjà ouvert.
  - `@security` : toute écriture est refusée ; hors dépannage, ni compte, ni vote, ni pièce ; ouvrir avec un code
    de plus de quinze minutes est refusé ; pendant le dépannage, `bulletins` et `mon_vote` ne sortent jamais.
    Défauts à remettre : ouvrir deux dépannages ; rendre les bulletins à l'accès de dépannage.
- **Note** : les votes n'existent pas encore. Le test sur les bulletins porte ici sur le type de réponse, et se
  rejoue en 4.7 et 4.9.

### 1.11 : Savoir ce qui m'attend
- **En tant que** syndic, **je veux** voir mes prochaines échéances légales, **afin de** ne rien oublier.
- **Exigences** : FR-009, SEC-003
- **Points d'API** : `GET /moi/echeances`
- **Après** : 1.7, 1.8, 2.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire et ses trois ACP, quand elle ouvre ses échéances, alors elle les voit toutes, la
  plus proche d'abord, avec la raison de chacune et un modèle prêt.
- **Tests** :
  - `@happy` : Bruno, puis Claire avec trois ACP.
  - `@negative` : une échéance tenue disparaît.
  - `@edge` : mandat qui finit avant la prochaine assemblée ordinaire, sa fin est affichée avec sa date et l'étape
    proposée est de convoquer ; trente ACP, réponse sous 300 ms.
  - `@security` : une ACP perdue par Claire disparaît aussitôt de sa liste. Défaut à remettre : garder la liste
    en mémoire.
- **Note** : chaque story qui crée un délai légal l'ajoute ici.

### 1.12 : Créer la première administratrice
- **En tant que** personne qui tient le serveur, **je veux** créer la première administratrice par une commande,
  **afin que** personne ne puisse le faire depuis le réseau.
- **Exigences** : FR-050, FR-002, FR-003, SEC-007, SEC-014, SEC-015
- **Points d'API** : `POST /activation`
- **Après** : 0.6, 0.7
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné un serveur neuf, sans aucun compte, quand la commande reçoit le nom, l'adresse et le
  courriel de Sofia, alors sa fiche existe, elle reçoit un lien à usage unique, et elle choisit un mot de passe de
  quinze caractères au moins.
- **Tests** :
  - `@happy` : création, lien valable sept jours, premier accès avec l'usage `premier_acces`, session ouverte sans
    second facteur ; la commande conseille d'avoir deux administratrices, et n'en impose pas une seconde.
  - `@negative` : créer une première administratrice alors qu'il en existe une, refusé et rien ne change ; courriel
    mal formé ; quatorze caractères ; mot de passe trop connu.
  - `@edge` : lien expiré ou déjà utilisé, refusé, et Sofia en obtient un autre avec son seul courriel ; relais de
    courriel en panne, la fiche existe et le lien se redemande ; commande lancée deux fois en même temps, une seule
    administratrice existe, et le second lancement ne laisse aucune fiche.
  - `@security` : un serveur neuf refuse toute connexion ; aucune route ne crée une administratrice ; un jeton
    présenté pour un autre usage est refusé comme un lien expiré ; l'écran de la commande donne l'issue et
    l'identifiant, sans lien, courriel ni secret ; le journal dit le geste, l'identifiant et le moment, rien
    d'autre ; le compte de l'application ajoute une ligne à `gestes_du_serveur`, et ne peut ni la modifier ni la
    supprimer. Défauts à remettre : lire « aucune administratrice », puis écrire, sans contrainte en base ; afficher
    le lien d'activation ; donner à l'application le droit de modifier la trace ; accepter un jeton sans regarder
    son usage.
- **Note** : décidé par délégation du PO. `POST /activation` a trois envois : le premier accès et le lien redemandé
  sont ici, le mot de passe oublié en 1.4, le courriel à confirmer en 3.4. La commande est dans l'image, à côté de
  `migrate`. Le second facteur de Sofia vient en 1.2, et sa première ACP en 1.5 : jusque-là, aucun geste
  d'administratrice ne passe.

### 1.13 : Rendre l'accès sans second facteur
- **En tant que** syndic qui a perdu son téléphone et ses codes de secours, **je veux** faire retirer mon second
  facteur, **afin d'**en préparer un autre, sans que cela passe inaperçu.
- **Exigences** : FR-050, SEC-007, SEC-015, SEC-018, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.2, 1.9, 2.4, 3.3
- **Couches** : domain, application, adapter, commande · **Taille** : M
- **Critère** : Étant donné Bruno, dont Sofia a vérifié l'identité hors du produit, quand l'exploitant du serveur
  lance le retrait avec son motif, alors ses codes de secours sont annulés, ses sessions fermées, et Les Tilleuls
  sont prévenus. Son mot de passe ne change pas.
- **Tests** :
  - `@happy` : retrait, courriel à Bruno, annonce aux Tilleuls qui dit qui et quand ; Bruno lit encore l'ACP sous
    son titre de copropriétaire, prépare un nouveau second facteur, puis agit de nouveau comme syndic : il prépare
    une délégation (1.9).
  - `@negative` : motif absent, ou fait d'espaces ; personne inconnue ; personne sans second facteur : à chaque
    fois, c'est refusé, rien ne change et rien n'est annoncé.
  - `@edge` : Bruno est syndic de deux ACP, chacune a son annonce ; Omar, simple copropriétaire, a un second
    facteur : il est retiré, Omar reçoit son courriel et aucune ACP n'est prévenue ; Sofia, unique administratrice,
    perd le sien : le motif dit que l'exploitant a vérifié son identité, toutes les ACP inscrites reçoivent
    l'annonce, sans le motif, et la commande conseille une seconde administratrice ; deux retraits en même temps, un
    retrait, une trace, une annonce par ACP.
  - `@security` : aucune route ne retire le second facteur d'une autre personne ; la session ouverte de Bruno et ses
    codes de secours sont refusés aussitôt ; avec son seul mot de passe, il ne prépare aucune délégation ; un mot
    témoin mis dans le motif se retrouve dans la trace, jamais dans l'annonce, le courriel, le journal ni l'écran ;
    le courriel aux copropriétaires ne nomme personne ; l'annonce de la seconde ACP échoue, alors ni retrait, ni
    trace, ni première annonce ; la trace ne se modifie pas. Défauts à remettre : ajouter une route de retrait ;
    rendre le motif facultatif ; oublier de fermer les sessions, puis d'annuler les codes ; traiter « pas de second
    facteur » comme « second facteur passé » ; recopier le motif dans l'annonce, puis dans le journal ; écrire les
    annonces après la transaction ; annoncer avant de relire l'état.
- **Note** : décidé par délégation du PO. Les textes et leurs destinataires sont fixés dans [sécurité,
  § 5](../securite.md#5-ce-que-chaque-test-doit-voir). Le motif dit qui a vérifié l'identité, par sa fonction,
  jamais par son nom. Convoquer et appeler des fonds avec le seul mot de passe se rejouent en 4.4 et en 5.6.
