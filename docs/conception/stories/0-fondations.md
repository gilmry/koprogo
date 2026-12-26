# Epic 0 : Fondations

Rien de visible pour une copropriété, mais aucune autre story ne peut tourner sans elles.

### 0.1 : Lancer le squelette
- **En tant que** développeur neuf, **je veux** tout lancer avec une commande, **afin de** contribuer
  sans rien installer d'autre que bash, git et Docker.
- **Exigences** : ADR 0064, SEC-026
- **Points d'API** : aucun
- **Après** : rien
- **Couches** : toutes · **Taille** : L
- **Écran** : la page d'accueil, seule, sans donnée.
- **Critère** : Étant donné un clone neuf, quand je lance la commande, alors l'écran d'accueil répond et
  les gates passent.
- **Tests** :
  - `@happy` : clone, lancement, page d'accueil, gates verts.
  - `@negative` : une variable absente : le démarrage est refusé, la variable est nommée, et rien n'est écrit en
    base.
  - `@edge` : second lancement sur une base déjà migrée, rien ne se rejoue et l'écran d'accueil répond ; port déjà
    pris, le lancement s'arrête et nomme le port.
  - `@security` : une dépendance dont une faille grave est publiée bloque les gates ; une version non figée
    aussi. Défaut à remettre : ajouter une telle dépendance.
- **Note** : `kit-actix` à une révision fixe, domaine d'exemple retiré. Le gate `architecture` refuse un
  module qui dépend dans le mauvais sens et un cas d'usage sans accès.

### 0.2 : Tenir le contrat d'API
- **En tant que** développeur de l'écran, **je veux** que serveur, écran et fichier disent la même chose,
  **afin de** ne jamais coder contre un contrat périmé.
- **Exigences** : ADR 0068, SEC-010, SEC-017, SEC-022
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : http, écran, CI · **Taille** : M
- **Écran** : aucun à elle ; le client généré sert à tous. Un refus désigne le champ, à côté de lui.
- **Critère** : Étant donné une route qui rend un champ absent du fichier, quand les gates tournent, alors
  ils sont rouges et nomment le champ.
- **Tests** :
  - `@happy` : serveur, client généré et fichier concordent.
  - `@negative` : champ en trop, en moins, ou d'un autre type : la demande est refusée et rien ne change en base.
  - `@edge` : route « à venir » absente du serveur, acceptée ; la même, déjà servie mais encore dans la
    liste, refusée ; un refus désigne le champ, jamais sa valeur.
  - `@security` : le serveur refuse un champ inconnu, un texte de 10 Mo et une page de plus de cent éléments ; un
    texte avec une balise s'affiche tel quel, sans s'exécuter. Défauts à remettre : ignorer le champ inconnu ;
    retirer une borne ; afficher le texte sans l'échapper.
- **Note** : une réponse que le serveur compose n'a pas de borne dans le contrat : sa taille est mesurée par le gate
  `mesure`, construit en 3.5.

### 0.3 : Exiger un accès, dans le code et dans la base
- **En tant qu'**ACP, **je veux** que nul n'entre sans titre, **afin d'**être la seule maîtresse de mes
  données.
- **Exigences** : FR-005, ADR 0065, SEC-001, SEC-002, SEC-003, SEC-020, SEC-021
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : domain, application, adapter · **Taille** : L
- **Écran** : aucun à elle ; une page sans droit et une page inconnue se ressemblent.
- **Critère** : Étant donné deux ACP, quand une requête écrite sans filtre tourne avec l'accès des
  Tilleuls, alors elle ne rend que les lignes des Tilleuls.
- **Tests** :
  - `@happy` : lecture et écriture avec l'accès de la bonne ACP ; pour chaque rôle, `droits` égale la
    matrice.
  - `@negative` : aucun accès posé, aucune ligne n'est visible et toute écriture est refusée, sans rien changer ;
    citer une personne qui n'a, et n'a eu, aucun titre dans l'ACP est refusé, avec la même réponse que pour une
    personne inconnue, et rien ne s'écrit.
  - `@edge` : deux demandes de deux ACP sur la même connexion réutilisée, chacune ne reçoit que ses lignes ; titre
    qui finit aujourd'hui, il vaut jusqu'à minuit, heure de Bruxelles, et plus rien ensuite ; titre clos par une
    vente, accès réduit à « ma part ».
  - `@security` : fabriquer un accès hors de son service ne compile pas, ni appeler un geste sensible avec un accès
    ordinaire ; citer l'objet d'une autre ACP échoue en base ; une demande rejouée avec la clé d'une autre personne,
    ou avec la sienne une fois le titre clos, ne rend rien ; la fiche tient en deux lignes, le nom et les
    coordonnées : pour un mandataire de lot jamais titulaire, désignation en cours, à venir ou finie, et pour le
    représentant d'une société, titre en cours ou clos, la base laisse lire le nom dans l'ACP, et aucune ligne de
    coordonnées, quel que soit le titre de qui lit ; ce même nom, depuis une ACP où rien ne nomme la personne,
    aucune ligne. Défauts à remettre : retirer la politique de lignes d'une table d'ACP, puis celle de `personnes` ;
    garder l'état du titre en mémoire ; rendre la réponse gardée avant de vérifier l'accès ; une politique du nom au
    titre seul ; ne regarder que la désignation en cours ; ne garder que les titres en cours ; ouvrir la fiche
    entière ; oublier l'ACP dans la condition.
- **Note** : la table « Qui peut quoi » de l'architecture est écrite ici, en entier. `personnes` et `fiches` n'ont
  pas d'`acp_id` : elles ont leur propre politique. L'identifiant d'une personne est tiré au hasard (v4). Les
  désignations et les titres de société viennent ici de données d'essai : à qui chaque nom se montre se prouve en
  1.33 et en 2.5.

### 0.4 : Rendre un acte immuable
- **En tant que** copropriétaire, **je veux** qu'un acte validé ne bouge plus, **afin de** m'y fier.
- **Exigences** : FR-041, ADR 0066, SEC-007
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : domain, adapter · **Taille** : M
- **Écran** : aucun.
- **Critère** : Étant donné un acte validé, quand on tente de le modifier en SQL, alors la base refuse.
- **Tests** :
  - `@happy` : brouillon, validé, puis remplacé par un second acte ; l'acte et son annonce s'écrivent
    ensemble.
  - `@negative` : modifier ou supprimer un acte validé ou l'une de ses lignes : c'est refusé, et l'acte et ses
    lignes restent tels quels ; annonce impossible à écrire, l'acte est refusé et rien n'est écrit.
  - `@edge` : deux validations en même temps, une seule réussit ; deux remplaçants, le second est refusé.
  - `@security` : le compte de l'application ne peut ni vider la table, ni retirer le déclencheur. Défaut à
    remettre : lui rendre le droit de modifier la table.
- **Note** : deux types communs naissent ici, avec le premier acte : `PieceId`, la pièce que cite un acte, et
  `Avis`, l'annonce écrite dans la même transaction. La lecture et l'envoi des annonces viennent en 3.3.

### 0.5 : Signer la preuve avec l'acte
- **En tant que** copropriétaire, **je veux** une preuve pour chaque acte, **afin de** voir toute retouche.
- **Exigences** : FR-041, ADR 0067, SEC-007, SEC-009, SEC-025
- **Points d'API** : aucun
- **Après** : 0.4
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun.
- **Critère** : Étant donné une signature indisponible, quand on valide un acte, alors ni l'acte ni la
  preuve ne sont écrits.
- **Tests** :
  - `@happy` : trois actes, trois entrées qui se suivent, chaîne vérifiée.
  - `@negative` : signature en panne, ou plus de deux secondes : l'acte est refusé et rien n'est écrit.
  - `@edge` : deux actes à la même seconde, deux entrées qui se suivent et la vérification passe ; deux ACP valident
    ensemble, aucune n'attend l'autre.
  - `@security` : une ligne changée avec le compte propriétaire de la base est trouvée, à la bonne entrée ;
    aucun nom, montant ni texte libre dans la chaîne ; la clé de signature ne s'exporte pas, et la clé locale
    est refusée hors développement. Défauts à remettre : valider l'acte avant la signature ; démarrer avec la
    clé de l'essai.
- **Attention** : le format doit être fixé chez Kongruenz avant toute donnée réelle.

### 0.6 : Protéger les fiches et les fichiers
- **En tant que** personne, **je veux** que mes données soient chiffrées, **afin qu'**une base volée ne dise
  rien de moi.
- **Exigences** : FR-040, FR-045, ADR 0069, ADR 0071, SEC-007, SEC-015, SEC-024, SEC-025
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun à elle ; une fiche effacée se dit « effacée », partout où son nom se lirait.
- **Critère** : Étant donné la clé d'une personne détruite, quand on lit sa fiche, y compris dans une
  sauvegarde, alors elle est illisible.
- **Tests** :
  - `@happy` : écrire puis lire une fiche et un fichier ; chaque pièce a sa clé, enveloppée par celle de l'ACP ; un
    effacement écrit sa ligne dans le journal des gestes : rang, geste, identifiants, moment ; une sauvegarde
    restaurée est marquée, le journal est rejoué, l'effacement revient.
  - `@negative` : coffre injoignable, lire un nom est refusé, aucune fiche ne change, et les dates et les montants
    se lisent encore ; journal absent, illisible ou avec un rang manquant : le rejeu est refusé, le dit, ne change
    rien et laisse la marque.
  - `@edge` : deux personnes au même nom, deux fiches et deux clés : effacer l'une laisse l'autre lisible ; clé
    détruite pendant une lecture, la lecture suivante dit que la fiche est effacée ; journal rejoué deux fois, même
    résultat ; geste refusé, aucune ligne et aucun rang sauté.
  - `@security` : une contrainte qui échoue sur un courriel ne l'écrit ni dans les journaux, ni dans l'erreur ; une
    sauvegarde d'avant l'effacement est restaurée, la commande est jouée, la fiche et l'empreinte du courriel
    restent introuvables ; un nom, un courriel, une adresse et un motif témoins ne sont pas dans le journal des
    gestes ; le compte de l'application ajoute une ligne au journal, sans pouvoir la modifier ni la supprimer.
    Défauts à remettre : laisser passer l'erreur brute de la base ; ne pas rejouer la liste des clés détruites ;
    tenir un journal absent pour un journal vide ; écrire la fiche dans le journal ; donner à l'application le droit
    de le modifier.
- **Note** : les clés vivent dans leur propre base, avec la liste des clés détruites. Cette liste et le journal se
  rejouent ensemble. Leur garde hors du serveur dépend de Sluis (ADR 0071) : elle se prouve en recette, pas ici. La
  marque empêche le serveur de se dire « prêt » : cela se voit en 0.7. Les autres gestes, et la réouverture en
  entier, sont en 1.17.

### 0.7 : Livrer une image
- **En tant qu'**exploitant (Sluis), **je veux** une image unique et ses besoins écrits, **afin de** la
  mettre en service sans lire le code.
- **Exigences** : ADR 0071, SEC-008, SEC-017, SEC-025, SEC-026, SEC-028
- **Points d'API** : aucun
- **Après** : 0.2, 0.5, 0.6
- **Couches** : CI, livraison · **Taille** : L
- **Écran** : aucun, une image et des commandes sur le serveur. Une page dit « service indisponible » tant qu'il
  n'est pas prêt.
- **Critère** : Étant donné l'image et une base vide, quand je joue les migrations puis lance le serveur,
  alors il se dit « prêt ».
- **Tests** :
  - `@happy` : migrations, démarrage, « vivant », puis « prêt » ; la fin de chaque chaîne et le dernier rang du
    journal des gestes s'écrivent chaque jour dans les journaux.
  - `@negative` : schéma d'une autre version, secret absent, ou base restaurée encore marquée : le service est
    refusé, le serveur ne se dit pas prêt et nomme ce qui manque, et la base ne change pas.
  - `@edge` : image précédente sur le nouveau schéma, elle marche ; deux serveurs, un seul courriel envoyé.
  - `@security` : aucun outil superflu ni secret dans l'image, désignée par son empreinte, avec la liste de ses
    composants ; une demande trop grosse ou trop lente est coupée ; seuls les cinq voisins prévus sont appelés, et
    les mesures ne répondent pas à l'entrée. Défauts à remettre : démarrer avec le secret de l'essai ; mettre une
    adresse dans un document produit et attendre un appel ; croire l'en-tête d'adresse d'une entrée non déclarée.
- **Note** : la boucle qui envoie les courriels en file est écrite ici. Le plan de gestion des vulnérabilités aussi.
  Ce que Sluis garantit est dans l'ADR 0071 et se prouve en recette, pas dans cette story. Les limites de demandes
  par personne et par ACP viennent en 1.8, et la commande du serveur s'ajoute à cette image en 1.12. Aucune mise en
  ligne.
