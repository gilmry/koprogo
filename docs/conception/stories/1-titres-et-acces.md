# Epic 1 : Titres et accès

Incrément 1. Qui êtes-vous, et au nom de quoi agissez-vous ?

### 1.1 : Se connecter
- **En tant que** personne inscrite, **je veux** me connecter et voir mes titres, **afin de** choisir celui
  sous lequel j'agis.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-016
- **Points d'API** : `POST /session`, `DELETE /session`, `GET /moi`
- **Après** : 0.2, 0.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Sofia, créée par la commande du serveur, quand elle se connecte, alors elle voit
  qu'elle administre et qu'elle n'a aucun titre.
- **Tests** :
  - `@happy` : connexion, lecture de ses titres, déconnexion.
  - `@negative` : mauvais mot de passe, même réponse que pour un courriel inconnu.
  - `@edge` : aucun titre en cours, la personne ne voit que ses propres données ; session expirée.
  - `@security` : essais répétés ralentis ; session révoquée inutilisable ; demande venue d'un autre site
    refusée ; aucun compte par défaut.

### 1.2 : Activer le second facteur
- **En tant que** syndic, **je veux** un second facteur, **afin qu'**un mot de passe volé ne suffise pas.
- **Exigences** : FR-003, SEC-004, SEC-018
- **Points d'API** : `POST /moi/second-facteur`
- **Après** : 1.1
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Sofia sans second facteur, quand elle veut inscrire une ACP, alors le produit
  refuse et lui propose de l'activer.
- **Tests** :
  - `@happy` : secret, code, activation, codes de secours, puis connexion avec un code.
  - `@negative` : code faux, code périmé.
  - `@edge` : secret redemandé, l'ancien ne marche plus ; code de secours utilisé deux fois, refusé.
  - `@security` : code rejoué refusé ; essais ralentis ; remplacer un facteur actif sans l'avoir passé est
    refusé.

### 1.3 : Inscrire une personne
- **En tant qu'**administratrice, **je veux** inscrire une personne une seule fois, **afin qu'**elle retrouve
  toutes ses ACP avec un compte.
- **Exigences** : FR-002, SEC-006
- **Points d'API** : `POST /personnes`, `GET /personnes`, `POST /activation`
- **Après** : 1.2
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Sofia inscrit Claire, alors Claire reçoit un lien à usage unique et choisit son mot de
  passe.
- **Tests** :
  - `@happy` : un humain, puis une société.
  - `@negative` : courriel mal formé ; mot de passe trop court.
  - `@edge` : personne déjà inscrite, sa fiche est proposée ; lien expiré ou déjà utilisé.
  - `@security` : l'activation ne révèle pas si un courriel est connu ; une personne non administratrice ne
    cherche personne.

### 1.4 : Retrouver son accès
- **En tant que** syndic bénévole, **je veux** un nouveau lien quand j'ai oublié mon mot de passe, **afin de**
  ne pas attendre l'administratrice.
- **Exigences** : FR-003, SEC-006, SEC-018
- **Points d'API** : aucun nouveau, `POST /activation` avec un courriel seul
- **Après** : 1.3
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné Bruno qui a oublié son mot de passe, quand il donne son courriel, alors il reçoit
  un lien, et ses anciennes sessions se ferment au changement.
- **Tests** :
  - `@happy` : demande, lien, nouveau mot de passe, connexion avec le code.
  - `@negative` : lien expiré.
  - `@edge` : deux demandes de suite, seul le dernier lien marche.
  - `@security` : même réponse et même durée pour un courriel inconnu ; envois limités ; le second facteur
    reste exigé pour agir comme syndic.

### 1.5 : Inscrire une ACP
- **En tant qu'**administratrice, **je veux** inscrire une ACP sur pièce, **afin qu'**elle existe avant toute
  autre donnée.
- **Exigences** : FR-001, SEC-012
- **Points d'API** : `POST /acps`, `GET /acps`
- **Après** : 1.2, 0.5
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné les statuts transcrits, quand Sofia inscrit « Les Tilleuls », alors l'ACP existe,
  sans syndic.
- **Tests** :
  - `@happy` : inscription complète ; le fichier joint devient la première pièce de l'ACP.
  - `@negative` : pièce absente, numéro d'entreprise invalide, statuts non transcrits.
  - `@edge` : même numéro inscrit deux fois en même temps, une seule ACP créée ; stockage injoignable,
    ni ACP ni pièce.
  - `@security` : une personne non administratrice est refusée ; fichier déguisé refusé.

### 1.6 : Inscrire et clore un titre
- **En tant qu'**administratrice, **je veux** inscrire un titre sur pièce, **afin que** la personne agisse pour
  cette ACP, et pour elle seule.
- **Exigences** : FR-004, SEC-014
- **Points d'API** : `POST /acps/{acp}/titres`, `GET /acps/{acp}/titres`, `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 1.5, 1.3, 3.1
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné un PV validé qui nomme Bruno, quand Sofia inscrit son mandat, alors il commence à
  sa date et l'ACP en est avertie.
- **Tests** :
  - `@happy` : syndic, membre du conseil, commissaire, comptable externe ; syndic provisoire sur jugement.
  - `@negative` : pièce absente ; mandat de plus de trois ans.
  - `@edge` : trois ans jour pour jour ; deux syndics à la même date ; syndic nommé par le ROI, fin à la
    première assemblée ; mandat judiciaire que l'assemblée ne révoque pas.
  - `@security` : sans titre, seule l'administratrice passe, les autres reçoivent la réponse d'une ACP
    inconnue ; l'administratrice ne s'inscrit aucun titre ; un syndic n'entre ni au conseil, ni comme
    commissaire.
- **Note** : jusqu'à la story 6.1, un mandat échu ne permet plus rien. C'est plus strict que la cible.

### 1.7 : Tenir les preuves du mandat
- **En tant que** copropriétaire, **je veux** voir si le syndic est assuré et déclaré, **afin de** réagir s'il
  ne l'est pas.
- **Exigences** : FR-004
- **Points d'API** : `PUT /acps/{acp}/declaration-bce`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire syndic et la BCE qui nomme encore Bruno, alors l'écart est affiché à tous
  jusqu'à la preuve de la correction.
- **Tests** :
  - `@happy` : assurance et agréation déposées, déclaration inscrite par le syndic, puis par
    l'administratrice ; plus aucun manque.
  - `@negative` : déclaration sans preuve.
  - `@edge` : ACP sans syndic alors que la BCE en nomme un ; mandat gratuit, mêmes preuves demandées, sauf
    l'agréation.
  - `@security` : une preuve manquante n'empêche pas d'agir, mais nul ne peut masquer le signalement.
- **Note** : l'extrait à afficher sous huit jours est préparé ici, avec son échéance.

### 1.8 : Entrer dans une ACP
- **En tant que** titulaire d'un titre, **je veux** ouvrir mon ACP, **afin de** remplir mon rôle sans rien voir
  des autres.
- **Exigences** : FR-005, SEC-001, SEC-003
- **Points d'API** : `GET /acps/{acp}`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire, syndic des Tilleuls seulement, quand elle demande Le Parc, alors la
  réponse est la même que pour une ACP qui n'existe pas.
- **Tests** :
  - `@happy` : lecture avec un titre en cours.
  - `@negative` : titre à venir, titre clos.
  - `@edge` : titre qui se termine pendant la session ; deux titres, un seul à la fois.
  - `@security` : pour chaque route servie, objet d'une autre ACP dans le chemin, le corps ou une pièce.
- **Note** : ce test `@security` est rejoué pour chaque route ajoutée ensuite.

### 1.9 : Déléguer
- **En tant que** syndic, **je veux** confier une part de mon travail, **afin que** mon comptable encode sans
  partager mon compte.
- **Exigences** : FR-006
- **Points d'API** : `POST /acps/{acp}/delegations`
- **Après** : 1.8
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Anne déléguée par Bruno et Karim mandaté par l'ACP, quand le mandat de Bruno
  finit, alors Anne perd son accès et Karim garde le sien.
- **Tests** :
  - `@happy` : délégation d'encodage, puis retrait.
  - `@negative` : délégation de validation sans décision d'assemblée.
  - `@edge` : le mandat finit avant la délégation, qui s'éteint avec lui.
  - `@security` : redéléguer est refusé ; appartenir au cabinet n'ouvre rien.
- **Note** : la délégation de validation avec décision se prouve quand les décisions existent, en 5.4.

### 1.10 : Dépanner une ACP
- **En tant qu'**administratrice, **je veux** un accès court et motivé, **afin d'**aider sans détenir un accès
  permanent.
- **Exigences** : FR-007, SEC-014
- **Points d'API** : `POST /depannages`, `POST /depannages/{depannage}/fin`, `GET /acps/{acp}/depannages`
- **Après** : 1.8, 3.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Sofia ouvre un dépannage d'une heure avec son motif, alors l'ACP est prévenue et chaque
  lecture est inscrite.
- **Tests** :
  - `@happy` : ouverture, lecture, fin.
  - `@negative` : motif vide ; plus de quatre heures.
  - `@edge` : expiration pendant une lecture.
  - `@security` : toute écriture est refusée ; hors dépannage, ni compte, ni vote, ni pièce.

### 1.11 : Savoir ce qui m'attend
- **En tant que** syndic, **je veux** voir mes prochaines échéances légales, **afin de** ne rien oublier.
- **Exigences** : FR-009
- **Points d'API** : `GET /moi/echeances`
- **Après** : 1.7, 1.8, 2.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné Claire et ses trois ACP, alors elle voit leurs échéances, la plus proche d'abord,
  avec la raison de chacune.
- **Tests** :
  - `@happy` : Bruno, puis Claire avec trois ACP.
  - `@negative` : une échéance tenue disparaît.
  - `@edge` : mandat qui finit avant la prochaine assemblée ; trente ACP, réponse sous 300 ms.
  - `@security` : une ACP perdue par Claire disparaît aussitôt de sa liste.
- **Note** : chaque story qui crée un délai légal l'ajoute ici.
