# Epic 3 : Dossier

Incrément 1. Les pièces, la preuve, les annonces et les données personnelles.

### 3.1 : Déposer et lire une pièce
- **En tant que** copropriétaire, **je veux** lire les pièces de l'ACP, **afin de** vérifier par moi-même.
- **Exigences** : FR-040, SEC-012, SEC-014, SEC-017
- **Points d'API** : `POST /acps/{acp}/pieces`, `GET /acps/{acp}/pieces`, `GET /acps/{acp}/pieces/{piece}`
- **Après** : 1.5, 0.6
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/dossier` : liste, filtre, dépôt, envoi en cours ; pièce privée, pièce retirée ; type refusé,
  fichier trop grand, limite de l'ACP atteinte ; dossier vide.
- **Critère** : Étant donné une pièce privée, quand une personne la cherche, alors elle la voit seulement si la pièce
  la désigne.
- **Tests** :
  - `@happy` : dépôt et lecture d'un devis ; traduction à côté de l'original ; le conseil lit une pièce de gestion et le
    syndic en est avisé.
  - `@negative` : type refusé ; 20 000 001 octets ; correspondance d'avocat sans son litige ; nature `convocation`,
    que seul KoproGo produit : à chaque fois, c'est refusé et rien n'est gardé.
  - `@edge` : 20 000 000 octets acceptés ; même fichier déposé deux fois, deux pièces de même empreinte ; stockage
    injoignable, aucune pièce inscrite ; dépôt qui amène l'ACP à 5 000 000 000 octets juste, accepté ; un octet de
    plus, refusé avec sa raison, rien n'est gardé et les pièces déjà là se lisent toujours.
  - `@security` : une page HTML nommée `.pdf` et un nom avec `../` sont refusés ou neutralisés ; lien direct vers
    une pièce privée refusé ; Karim lit une facture, pas un litige ; chaque rôle ne dépose que les natures de la
    matrice ; deux dépôts en même temps, dont un seul tient dans la limite, un accepté et l'autre refusé ; la nature
    d'une pièce et la qualité de qui l'a déposée sont gardées au dépôt et ne changent plus ; Bruno, syndic et
    administrateur, dépose sous un seul titre, et la pièce le dit. Défauts à remettre : croire l'extension ;
    accepter une facture déposée par Nadia ; lire le total des pièces, puis écrire, sans tenir les deux ensemble ;
    garder la personne sans la qualité employée.
- **Note** : ce que chaque titre dépose, selon la matrice. Copropriétaire : accord au courriel, requête signée.
  Conseil et commissaire : leur rapport. Comptable externe : une facture. Administratrice : ce qui fonde un titre,
  un acte de base ou une détention, un jugement, les preuves du syndic. Qui tient une séance : procurations et PV de
  cette séance. Les titres n'existent pas encore : la règle s'écrit ici avec des accès d'essai, et se rejoue en 1.8.
  Une pièce déposée à tort s'efface en 1.21, par la commande du serveur. La limite de 5 000 000 000 octets par ACP
  est décidée par délégation du PO.

### 3.2 : Vérifier que rien n'a été retouché
- **En tant que** copropriétaire, **je veux** vérifier la chaîne moi-même, **afin de** faire confiance aux actes.
- **Exigences** : FR-041, SEC-007, SEC-008
- **Points d'API** : `GET /acps/{acp}/preuve`
- **Après** : 1.8, 2.2
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/registre` : chaîne intacte, chaîne rompue à un acte nommé, vérification en cours.
- **Critère** : Étant donné une ligne changée en base, quand Nadia vérifie, alors l'écran montre à partir de quel
  acte la preuve est rompue.
- **Tests** :
  - `@happy` : chaîne intacte, dernière empreinte affichée et imprimée.
  - `@negative` : une entrée changée, une entrée retirée au milieu : la chaîne est refusée à partir de cet acte, qui
    est nommé, et la vérification ne répare ni ne change rien.
  - `@edge` : deux actes validés à la même seconde, deux entrées qui se suivent et la vérification passe ; ACP qui
    n'a que son inscription, une seule entrée et la vérification passe ; mille entrées, toutes vérifiées.
  - `@security` : dernières entrées supprimées, l'empreinte imprimée et celle gardée dans les journaux ne se retrouvent
    plus. Défaut à remettre : ne vérifier que la suite des entrées, sans comparer la fin.
- **Note** : le registre des décisions, à imprimer pour le siège, vient en 4.10. La chaîne d'un exercice complet se
  vérifie en 5.11, et celle d'un acte dont la pièce est retirée en 1.21.

### 3.3 : Prévenir les copropriétaires
- **En tant que** copropriétaire, **je veux** être prévenu quand change qui peut agir, **afin de** réagir.
- **Exigences** : FR-046, FR-004, FR-002, SEC-001, SEC-015, SEC-022, SEC-027
- **Points d'API** : `GET /acps/{acp}/annonces`
- **Après** : 1.6, 2.4
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id` : annonces, lues ou non, chacune avec son texte ; liste « à poster », pour le syndic et le
  conseil ; aucune annonce.
- **Critère** : Quand un titre est inscrit ou clos, alors une annonce est visible de tous les copropriétaires et
  part par courriel, sauf à Omar, sans courriel, que le syndic et le conseil voient à prévenir sur papier.
- **Tests** :
  - `@happy` : mandat inscrit, puis échu ; titre qui attend sa confirmation depuis deux jours ; preuve du syndic
    manquante ; Paul, du conseil, voit qu'il faut poster à Omar ; titulaires oubliés d'un lot du premier acte,
    inscrits par Sofia après le titre de Bruno (2.4) : tous sont prévenus, avec le lot et le jour, sans nom.
  - `@negative` : Sofia, administratrice, demande les annonces de l'ACP : c'est refusé et rien n'est lu ; courriel
    en échec, l'annonce reste visible et inchangée ; second courriel pour une convocation, un PV ou un appel, aucun
    ne part.
  - `@edge` : dix annonces le même jour, un seul courriel ; courriel d'Omar à confirmer, ses annonces restent à
    poster ; son lien utilisé, les suivantes partent par courriel ; Claire, syndic, n'a pas utilisé son lien, ses
    annonces sont à poster ; Omar a un titre dans deux ACP, chaque syndic voit à poster les annonces de la sienne ;
    un accès fermé, un second facteur retiré, un compte changé et un titre inscrit le même jour, un seul courriel,
    où les deux premiers viennent avant le compte, et le titre en dernier ; titre qui attend depuis un jour, aucune
    annonce ; un même PV cité par deux actes donne deux annonces.
  - `@security` : dans un courriel groupé de dix annonces, l'accès fermé et le second facteur retiré, puis le
    changement de compte, se lisent d'abord ; le courriel ne nomme personne, et l'annonce de ces deux gestes dit qui
    et quand, jamais pourquoi ; ni montant, ni IBAN, ni texte libre, ni donnée d'un autre ; un nom d'ACP avec un
    retour à la ligne n'ajoute aucun en-tête ; `objet` n'apparaît que si la personne peut le lire ; Nadia ne voit
    pas à qui poster, et personne n'y lit d'adresse ; le syndic du Parc ne voit rien des annonces des Tilleuls ; le
    titre du destinataire est relu à l'envoi ; l'annonce des titulaires oubliés échoue, alors ils ne sont pas
    inscrits. Défauts à remettre : ranger les annonces par heure seulement ; rendre `a_poster` à tous ; tenir un
    courriel à confirmer pour un courriel qui sert ; rendre à un syndic les annonces à poster des autres ACP
    d'Omar ; oublier cette annonce ; y nommer la personne.
- **Note** : cette story porte l'annonce de tous les titres de 1.6. Les actes qui préviennent (2.3, 2.6, 5.1 et la
  suite) viennent après elle et n'ajoutent que leur nature d'annonce. Le changement de compte, le second facteur
  retiré et l'accès fermé viennent ici de données d'essai : les vrais gestes sont en 2.6, en 1.13 et en 1.14. Les
  autres annonces naissent avec leur geste : courriel corrigé en 1.16, adresse en 1.20, courriel d'un syndic en
  1.26, inscription remplacée en 1.28, pièce retirée en 1.21, nom corrigé en 1.22, mandataire en 2.5, acte corrigé
  en 2.11, décision annulée en 4.10, budget remplacé en 5.12, paiement contre-passé en 5.19, titulaires corrigés en
  6.20. Limite de la 0.1.0 : sans compte ouvert au syndic ni au conseil, ce qui est à poster attend. Que le conseil
  voie à qui poster est décidé par délégation du PO, **à relire par le PO**.

### 3.4 : Gérer ses données personnelles
- **En tant que** personne, **je veux** lire, corriger et faire effacer mes données, **afin d'**exercer mes droits.
- **Exigences** : FR-045, SEC-006, SEC-015, SEC-018, SEC-020, SEC-024
- **Points d'API** : `GET /moi/donnees`, `PUT /moi/coordonnees`, `POST /moi/effacement`
- **Après** : 1.4, 1.9, 1.14, 2.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/moi` : mes données, qui a demandé la liste ; courriel en attente de confirmation ; effacement, et
  son refus tant qu'un titre est en cours.
- **Critère** : Étant donné Nadia qui change son courriel, quand elle ouvre le lien reçu à la nouvelle adresse, alors ce
  courriel sert, sans mot de passe à poser. Avant cela, l'ancien reste en usage et il est prévenu.
- **Tests** :
  - `@happy` : lecture, avec qui a demandé la liste, par son nom, et quand ; adresse corrigée par la personne, son
    compte ouvert ; courriel changé puis confirmé ; fiche effacée une fois sans titre, les actes restent valables et
    gardent l'identifiant.
  - `@negative` : effacement par un copropriétaire en titre : c'est refusé et sa fiche ne change pas ; lien de
    confirmation expiré ou déjà utilisé ; accès fermé pendant qu'un nouveau courriel attend : ce lien est refusé et
    aucun courriel n'est remplacé ; Nadia demande à changer son nom : aucune route ne le fait, et l'écran dit à qui
    s'adresser.
  - `@edge` : session de quatorze minutes acceptée pour changer de courriel, de seize refusée ; adresse et téléphone
    corrigés avec une session d'une heure ; coordonnées jamais confirmées effacées après quatre-vingt-dix jours, le titre
    reste à confirmer ; nom présent dans un PV, la réponse dit que la question est chez le juriste.
  - `@security` : personne n'agit sur la fiche d'un autre ; changer de courriel avec une session d'une heure est
    refusé (`code_recent_requis`) ; le lien de confirmation ne pose aucun mot de passe et n'ouvre aucune session ;
    un courriel déjà pris donne la même réponse ; après l'effacement, une sauvegarde restaurée ne rend ni la fiche,
    ni les sessions, ni les liens ; un accès fermé après la sauvegarde reste fermé. Défauts à remettre : écrire le
    nouveau courriel avant sa confirmation ; restaurer sans rejouer les effacements ; oublier le courriel en attente
    à la fermeture d'un accès.
- **Note** : le code récent pour changer de courriel est décidé par délégation du PO. Avant l'ouverture du compte,
  l'administratrice corrige la fiche (1.16 et 1.20). La restauration en entier est en 1.17 et en 1.25. Un nom mal
  écrit se corrige par la commande du serveur (1.22). Ce que lit une personne remplacée par une correction se prouve
  en 6.21.

### 3.5 : Montrer que l'ACP existe
- **En tant que** PO, **je veux** voir le flux 1 en entier, **afin de** juger l'incrément 1.
- **Exigences** : FR-001, FR-002, FR-003, FR-004, FR-005, FR-010, FR-011, FR-013, FR-050, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 1.7, 1.10, 1.11, 1.18, 1.25, 1.28, 2.6, 2.7, 2.9, 2.11, 3.4
- **Couches** : écran, tests · **Taille** : L
- **Écran** : tous ceux des epics 1 à 3, enchaînés, au clavier et à 360 px de large.
- **Critère** : Étant donné un serveur neuf, quand Sofia, créée par la commande, inscrit Les Tilleuls, alors Nadia y
  entre, et une personne sans titre ne voit rien. Sur 100 ACP de 19 lots et cinq ans d'histoire, 95 % des lectures
  répondent en moins de 300 ms, et aucune réponse ne dépasse 1 000 000 octets avant compression, fichiers des pièces
  exclus.
- **Tests** :
  - `@happy` : le parcours 1 de [parcours.json](../parcours.json) en entier, où Sofia inscrit Paul, Lin et Karim
    avant Bruno, le 8 sans l'accord au courriel, puis la reprise, les règles, la délégation et la liste du 9, avec
    un compte par rôle ; le flux 1 est filmé.
  - `@negative` : chaque geste refusé pendant le parcours dit la règle, l'article quand la loi en a un, et quoi
    faire, et rien n'a changé dans l'ACP.
  - `@edge` : tout au clavier et à 360 px, le parcours se termine sans rien perdre ; application au repos sous 128
    Mo, pages sous 300 Ko hors pièces ; l'attente sous le verrou de l'ACP est mesurée et notée, aucun seuil n'est
    fixé.
  - `@security` : une personne sans titre, puis avec un titre du Parc, essaie chaque page et chaque route : elle
    reçoit la réponse d'une ACP inconnue ; le gate `mesure` lit chaque lecture déjà construite avec chaque titre et
    garde la plus grande réponse. Défauts à remettre : retirer la politique de lignes d'une table ; rendre une liste
    entière sans la couper en pages.
- **Note** : cette story construit le gate `mesure` et sa base remplie, qui ne contient que ce qui existe à ce jour.
  Les votes s'ajoutent en 4.12, les comptes en 5.11, la vente en 6.7. Si une réponse dépasse, sa liste passe en
  pages dans le contrat, on ne relève pas le chiffre. Tous ces chiffres sont des hypothèses à revoir à la première
  mesure.
