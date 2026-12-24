# Epic 1 : Titres et accès

Incrément 1. Qui êtes-vous, et au nom de quoi agissez-vous ?

L'ordre de travail est dans le [README](README.md#ordre-de-travail) : il mêle les epics 1, 2 et 3.

### 1.1 : Se connecter
- **En tant que** personne inscrite, **je veux** me connecter et voir mes titres, **afin de** choisir celui
  sous lequel j'agis.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-006, SEC-016
- **Points d'API** : `POST /session`, `DELETE /session`, `GET /moi`
- **Après** : 0.2, 0.6, 0.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Sofia, créée par la commande du serveur, quand elle se connecte, alors elle voit
  qu'elle administre et qu'elle n'a aucun titre.
- **Tests** :
  - `@happy` : connexion, lecture de ses titres, déconnexion.
  - `@negative` : mauvais mot de passe, courriel inconnu : un seul message, qui invite à vérifier le courriel, le
    mot de passe et, si on en a un, le code.
  - `@edge` : aucun titre en cours, la personne ne voit que ses propres données ; session de douze heures
    expirée.
  - `@security` : même réponse et même durée pour un courriel inconnu ; essais ralentis par compte et par
    origine ; au centième échec de suite, un nouveau lien est demandé ; session révoquée inutilisable ; demande
    venue d'un autre site refusée ; aucun compte par défaut. Défauts à remettre : répartir les essais entre deux
    adresses ; garder l'ancienne session après la déconnexion ; ne plus vérifier l'origine.
- **Note** : le choix entre deux titres se prouve en 1.8, dès qu'un titre existe.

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
  - `@edge` : secret redemandé, l'ancien ne marche plus ; code de secours utilisé deux fois, refusé ; code de la
    période d'avant accepté, celui d'avant encore refusé.
  - `@security` : code rejoué refusé ; remplacer un facteur actif sans l'avoir passé, ou avec un code de plus de
    quinze minutes, est refusé ; activer ferme les autres sessions. Défauts à remettre : accepter un code deux
    fois ; remplacer le facteur avec une session d'une heure.
- **Note** : deux refus naissent ici, et chaque route s'en sert ensuite. `second_facteur_requis` : pour
  l'administratrice, le syndic et tout titre qui valide, paie ou appelle. `code_recent_requis` : pour un geste
  sensible, après quinze minutes. Sans second facteur, on redonne son mot de passe.

### 1.3 : Inscrire une personne
- **En tant qu'**administratrice, **je veux** inscrire une personne une seule fois, **afin qu'**elle retrouve
  toutes ses ACP avec un compte.
- **Exigences** : FR-002, FR-003, SEC-006, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /personnes`, `GET /personnes`, `POST /activation`
- **Après** : 1.2
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Sofia inscrit Claire, alors Claire reçoit un lien à usage unique, valable sept jours, et
  choisit un mot de passe de quinze caractères au moins.
- **Tests** :
  - `@happy` : un humain, puis une société ; premier accès avec l'usage `premier_acces`.
  - `@negative` : courriel mal formé ; quatorze caractères ; mot de passe trop connu ; un syndic sans courriel.
  - `@edge` : personne déjà inscrite, sa fiche est proposée ; Omar, sans courriel, inscrit sans compte ; un
    courriel ajouté plus tard ouvre un compte ; lien expiré ou déjà utilisé.
  - `@security` : Sofia sans second facteur est refusée (`second_facteur_requis`) ; un jeton ne sert qu'à son
    usage : un jeton de courriel à confirmer ne pose pas de mot de passe et n'ouvre pas de session ; inscrire de
    nouveau Claire avec un autre courriel ne change pas sa fiche ; une personne non administratrice ne cherche
    personne, et chaque recherche est tracée. Défauts à remettre : accepter un jeton sans regarder son usage ;
    répondre « déjà utilisé » ; écrire le nouveau courriel dans la fiche existante.
- **Note** : `POST /activation` a trois envois. Le premier accès est ici, le mot de passe oublié en 1.4, le
  courriel à confirmer en 3.4.

### 1.4 : Retrouver son accès
- **En tant que** syndic bénévole, **je veux** un nouveau lien quand j'ai oublié mon mot de passe, **afin de**
  ne pas attendre l'administratrice.
- **Exigences** : FR-003, SEC-005, SEC-006, SEC-018
- **Points d'API** : aucun nouveau, `POST /activation` avec un courriel seul, puis avec l'usage
  `mot_de_passe_oublie`
- **Après** : 1.3
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné Bruno qui a oublié son mot de passe, quand il donne son courriel, alors il reçoit
  un lien valable une heure, et ses anciennes sessions se ferment au changement.
- **Tests** :
  - `@happy` : demande, lien, nouveau mot de passe, connexion avec le code.
  - `@negative` : lien expiré ; nouveau mot de passe de quatorze caractères.
  - `@edge` : deux demandes de suite, seul le dernier lien marche ; lien de premier accès expiré, un nouveau est
    envoyé.
  - `@security` : même réponse et même durée pour un courriel inconnu ; envois limités ; la session ouverte par
    le lien n'a pas passé le second facteur, qui reste exigé. Défauts à remettre : envoyer le courriel avant de
    répondre ; lever le second facteur avec le lien ; garder les anciennes sessions.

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
  - `@edge` : même numéro inscrit deux fois en même temps, une seule ACP créée ; pièce de 20 000 000 octets
    acceptée ; stockage injoignable, ni ACP ni pièce.
  - `@security` : une personne non administratrice est refusée ; une page HTML nommée `.pdf` aussi. Défaut à
    remettre : croire l'extension du fichier.
- **Note** : la liste porte `confirmations_en_attente`, montré à la seule administratrice. Il vaut zéro ici et
  se prouve en 1.6.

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
  - `@edge` : trois ans jour pour jour ; deux syndics titulaires à la même date ; syndic nommé par le ROI, fin à la
    première assemblée ; mandat judiciaire que l'assemblée ne révoque pas ; conseil et commissaire, fin à
    l'assemblée ordinaire suivante.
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
  - `@edge` : ACP sans syndic alors que la BCE en nomme un ; mandat gratuit, mêmes preuves, sauf l'agréation ;
    une preuve envoyée seule ne change pas les autres ; syndic comparé par son numéro d'entreprise, puis par son
    nom.
  - `@security` : une preuve manquante n'empêche pas d'agir, mais personne ne peut masquer le signalement ; Nadia
    et Karim n'inscrivent aucune preuve. Défaut à remettre : croire un `conforme_au_titre` envoyé par l'écran.
- **Note** : l'extrait à afficher sous huit jours est préparé ici, avec son échéance.

### 1.8 : Entrer dans une ACP
- **En tant que** titulaire d'un titre, **je veux** ouvrir mon ACP, **afin de** remplir mon rôle sans rien voir
  des autres.
- **Exigences** : FR-005, FR-003, SEC-001, SEC-002, SEC-003
- **Points d'API** : `GET /acps/{acp}`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire, syndic des Tilleuls seulement, quand elle demande Le Parc, alors la
  réponse est la même que pour une ACP qui n'existe pas.
- **Tests** :
  - `@happy` : lecture avec un titre en cours, avec `mandat_fin` ; Bruno, copropriétaire puis syndic, n'y lit pas
    les mêmes `droits`.
  - `@negative` : titre à venir, titre clos, titre à confirmer.
  - `@edge` : titre qui se termine pendant la session ; deux titres, un seul à la fois ; ACP sans syndic,
    `mandat_fin` absent.
  - `@security` : pour chaque route servie, objet d'une autre ACP dans le chemin, le corps ou une pièce, et
    `Titre-Id` d'une autre personne ; un geste absent de `droits` est refusé même appelé directement ; un geste de
    la liste est refusé si le titre a changé depuis. Défauts à remettre : accepter un titre sans regarder à qui
    il est ; croire `droits` au lieu de vérifier.
- **Note** : ce test `@security` est rejoué pour chaque route ajoutée ensuite.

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
  - `@edge` : quatre heures juste ; expiration pendant une lecture ; deux ouvertures en même temps, une seule
    réussit.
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
  - `@edge` : mandat qui finit avant la prochaine assemblée ; trente ACP, réponse sous 300 ms.
  - `@security` : une ACP perdue par Claire disparaît aussitôt de sa liste. Défaut à remettre : garder la liste
    en mémoire.
- **Note** : chaque story qui crée un délai légal l'ajoute ici.
