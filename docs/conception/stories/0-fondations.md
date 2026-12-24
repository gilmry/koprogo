# Epic 0 : Fondations

Rien de visible pour une copropriété, mais aucune autre story ne peut tourner sans elles.

### 0.1 : Lancer le squelette
- **En tant que** développeur neuf, **je veux** tout lancer avec une commande, **afin de** contribuer
  sans rien installer d'autre que bash, git et Docker.
- **Exigences** : ADR 0064
- **Points d'API** : aucun
- **Après** : rien
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné un clone neuf, quand je lance la commande, alors l'écran d'accueil répond et
  les gates passent.
- **Tests** :
  - `@happy` : clone, lancement, page d'accueil, gates verts.
  - `@negative` : une variable absente empêche le démarrage et est nommée.
  - `@edge` : second lancement sur une base déjà migrée ; port déjà pris, message clair.
  - `@security` : une version d'essai (clé locale, boîte de capture) est refusée hors développement.
- **Note** : `kit-actix` à une révision fixe, domaine d'exemple retiré. Le gate `architecture` refuse un
  module qui dépend dans le mauvais sens et un cas d'usage sans accès.

### 0.2 : Tenir le contrat d'API
- **En tant que** développeur de l'écran, **je veux** que serveur, écran et fichier disent la même chose,
  **afin de** ne jamais coder contre un contrat périmé.
- **Exigences** : ADR 0068, SEC-010
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : http, écran, CI · **Taille** : M
- **Critère** : Étant donné une route qui rend un champ absent du fichier, quand les gates tournent, alors
  ils sont rouges et nomment le champ.
- **Tests** :
  - `@happy` : serveur, client généré et fichier concordent.
  - `@negative` : champ en trop, en moins, ou d'un autre type.
  - `@edge` : route « à venir » absente du serveur, acceptée ; la même, déjà servie mais encore dans la
    liste, refusée.
  - `@security` : un champ inconnu dans une demande est refusé par le serveur.

### 0.3 : Exiger un accès, dans le code et dans la base
- **En tant qu'**ACP, **je veux** que nul n'entre sans titre, **afin d'**être la seule maîtresse de mes
  données.
- **Exigences** : FR-005, ADR 0065, SEC-001, SEC-002, SEC-003
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : domain, application, adapter · **Taille** : L
- **Critère** : Étant donné deux ACP, quand une requête écrite sans filtre tourne avec l'accès des
  Tilleuls, alors elle ne rend que les lignes des Tilleuls.
- **Tests** :
  - `@happy` : lecture et écriture avec l'accès de la bonne ACP.
  - `@negative` : aucun accès posé, aucune ligne visible.
  - `@edge` : deux demandes de deux ACP sur la même connexion réutilisée ; titre qui finit aujourd'hui à
    minuit, heure de Bruxelles.
  - `@security` : fabriquer un accès hors de son service ne compile pas ; citer l'objet d'une autre ACP
    échoue en base ; une table d'ACP sans politique fait rougir le gate.
- **Note** : la table « Qui peut quoi » de l'architecture est écrite ici, en entier.

### 0.4 : Rendre un acte immuable
- **En tant que** copropriétaire, **je veux** qu'un acte validé ne bouge plus, **afin de** m'y fier.
- **Exigences** : FR-041, ADR 0066, SEC-007
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : domain, adapter · **Taille** : M
- **Critère** : Étant donné un acte validé, quand on tente de le modifier en SQL, alors la base refuse.
- **Tests** :
  - `@happy` : brouillon, validé, puis remplacé par un second acte.
  - `@negative` : modifier ou supprimer un acte validé ou l'une de ses lignes.
  - `@edge` : deux validations en même temps, une seule réussit ; deux remplaçants, le second est refusé.
  - `@security` : le compte de l'application ne peut ni vider la table, ni retirer le déclencheur.

### 0.5 : Signer la preuve avec l'acte
- **En tant que** copropriétaire, **je veux** une preuve pour chaque acte, **afin de** voir toute retouche.
- **Exigences** : FR-041, ADR 0067, SEC-009
- **Points d'API** : aucun
- **Après** : 0.4
- **Couches** : application, adapter · **Taille** : L
- **Critère** : Étant donné une signature indisponible, quand on valide un acte, alors ni l'acte ni la
  preuve ne sont écrits.
- **Tests** :
  - `@happy` : trois actes, trois entrées qui se suivent, chaîne vérifiée.
  - `@negative` : signature en panne, ou plus de deux secondes : rien n'est écrit.
  - `@edge` : deux actes à la même seconde ; deux ACP qui valident ensemble sans s'attendre.
  - `@security` : une ligne changée en base est trouvée, à la bonne entrée ; aucun nom, montant ni texte
    libre dans la chaîne.
- **Attention** : le format doit être fixé chez Kongruenz avant toute donnée réelle.

### 0.6 : Protéger les fiches et les fichiers
- **En tant que** personne, **je veux** que mes données soient chiffrées, **afin qu'**une base volée ne dise
  rien de moi.
- **Exigences** : FR-040, FR-045, ADR 0069, SEC-015
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : application, adapter · **Taille** : L
- **Critère** : Étant donné la clé d'une personne détruite, quand on lit sa fiche, y compris dans une
  sauvegarde, alors elle est illisible.
- **Tests** :
  - `@happy` : écrire puis lire une fiche et un fichier.
  - `@negative` : coffre injoignable, les noms ne s'affichent plus, les dates et les montants oui.
  - `@edge` : deux personnes au même nom ; clé détruite pendant une lecture.
  - `@security` : aucun nom des données d'essai dans la base, les journaux ou les erreurs.

### 0.7 : Livrer une image
- **En tant qu'**exploitant (Sluis), **je veux** une image unique et ses besoins écrits, **afin de** la
  mettre en service sans lire le code.
- **Exigences** : ADR 0071, SEC-017
- **Points d'API** : aucun
- **Après** : 0.2, 0.5, 0.6
- **Couches** : CI, livraison · **Taille** : M
- **Critère** : Étant donné l'image et une base vide, quand je joue les migrations puis lance le serveur,
  alors il se dit « prêt ».
- **Tests** :
  - `@happy` : migrations, démarrage, « vivant », puis « prêt ».
  - `@negative` : schéma d'une autre version, le serveur ne se dit pas prêt.
  - `@edge` : image précédente sur le nouveau schéma, elle marche ; deux serveurs, un seul courriel envoyé.
  - `@security` : aucun outil superflu ni secret dans l'image ; une demande trop grosse ou trop lente est
    coupée.
- **Note** : le plan de gestion des vulnérabilités s'écrit ici. Aucune mise en ligne.
