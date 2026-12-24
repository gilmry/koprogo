# Epic 3 : Dossier

Incrément 1. Les pièces, la preuve, les annonces et les données personnelles.

### 3.1 : Déposer et lire une pièce
- **En tant que** copropriétaire, **je veux** lire les pièces de l'ACP, **afin de** vérifier par moi-même.
- **Exigences** : FR-040, SEC-012
- **Points d'API** : `POST /acps/{acp}/pieces`, `GET /acps/{acp}/pieces`, `GET /acps/{acp}/pieces/{piece}`
- **Après** : 1.5, 0.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une pièce privée, alors elle dit qui peut la lire, et les autres ne la voient pas.
- **Tests** :
  - `@happy` : dépôt et lecture d'un devis ; traduction à côté de l'original.
  - `@negative` : type refusé ; plus de 20 Mo.
  - `@edge` : même fichier déposé deux fois ; stockage injoignable.
  - `@security` : fichier déguisé refusé ; lien direct vers une pièce privée refusé ; Karim lit une facture,
    pas un litige.
- **Note** : les lectures selon le titre se rejouent en 1.8, dès que les titres existent.

### 3.2 : Vérifier que rien n'a été retouché
- **En tant que** copropriétaire, **je veux** vérifier la chaîne moi-même, **afin de** faire confiance aux actes.
- **Exigences** : FR-041, SEC-008
- **Points d'API** : `GET /acps/{acp}/preuve`
- **Après** : 1.8, 2.2
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une ligne changée en base, quand Nadia vérifie, alors l'écran montre à partir de quel
  acte la preuve est rompue.
- **Tests** :
  - `@happy` : chaîne intacte, dernière empreinte affichée et imprimée.
  - `@negative` : une entrée changée, une entrée retirée au milieu.
  - `@edge` : ACP sans aucun acte ; mille entrées.
  - `@security` : dernières entrées supprimées, l'empreinte imprimée ne se retrouve plus.

### 3.3 : Prévenir les copropriétaires
- **En tant que** copropriétaire, **je veux** être prévenu quand change qui peut agir, **afin de** réagir.
- **Exigences** : FR-046
- **Points d'API** : `GET /acps/{acp}/annonces`
- **Après** : 1.6, 2.4
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand un titre est inscrit ou clos, alors une annonce est visible et part par courriel.
- **Tests** :
  - `@happy` : mandat inscrit ; mandat échu.
  - `@negative` : courriel en échec, l'annonce reste visible.
  - `@edge` : dix annonces le même jour, un seul courriel.
  - `@security` : ni montant, ni donnée d'un autre dans le courriel.

### 3.4 : Gérer ses données personnelles
- **En tant que** personne, **je veux** lire, corriger et faire effacer mes données, **afin d'**exercer mes droits.
- **Exigences** : FR-045, SEC-015
- **Points d'API** : `GET /moi/donnees`, `PUT /moi/coordonnees`, `POST /moi/effacement`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une personne sans titre en cours, quand sa fiche est effacée, alors les actes restent
  valables et gardent son identifiant.
- **Tests** :
  - `@happy` : lecture, correction, effacement.
  - `@negative` : effacement par un copropriétaire en titre.
  - `@edge` : nom présent dans un PV, la réponse dit que la question est chez le juriste.
  - `@security` : personne n'agit sur la fiche d'un autre ; après effacement, une sauvegarde reste illisible.

### 3.5 : Montrer que l'ACP existe
- **En tant que** PO, **je veux** voir le flux 1 en entier, **afin de** juger l'incrément 1.
- **Exigences** : FR-001, FR-002, FR-003, FR-004, FR-005, FR-010, FR-011, FR-013
- **Points d'API** : aucun
- **Après** : 1.9, 1.10, 1.11, 2.3, 2.5, 2.7, 2.8, 3.2, 3.4, 0.7
- **Couches** : écran, tests · **Taille** : M
- **Critère** : Étant donné un produit vide, quand Sofia crée Les Tilleuls, alors Nadia y entre, et une personne
  sans titre ne voit rien.
- **Tests** :
  - `@happy` : flux 1 filmé, avec un compte par rôle.
  - `@negative` : chaque refus montré dit la règle, l'article et quoi faire.
  - `@edge` : tout au clavier ; écran de 360 px.
  - `@security` : une personne sans titre, puis avec un titre du Parc, essaie chaque page.
- **Note** : mesures sur 100 ACP : lectures sous 300 ms, moins de 128 Mo au repos, pages sous 300 Ko.
