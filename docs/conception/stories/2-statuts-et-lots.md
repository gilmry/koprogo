# Epic 2 : Statuts et lots

Incrément 1. Ce que l'acte authentique dit de l'immeuble et de ses titulaires.

### 2.1 : Préparer l'acte de base
- **En tant qu'**administratrice, **je veux** saisir les lots et leurs quotités, **afin de** reproduire l'acte
  authentique.
- **Exigences** : FR-010
- **Points d'API** : `POST /acps/{acp}/actes-de-base`, `GET /acps/{acp}/actes-de-base`, `PUT /acps/{acp}/actes-de-base/{acte}`
- **Après** : 1.5, 3.1
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné sept des huit lots saisis, alors le produit montre l'écart avec le total.
- **Tests** :
  - `@happy` : les huit lots des Tilleuls.
  - `@negative` : quotité nulle, négative ou décimale ; numéro en double.
  - `@edge` : 19 appartements et 10 garages acceptés ; 20 appartements refusés, avec la raison.
  - `@security` : un syndic ne saisit pas l'acte de base.

### 2.2 : Figer l'acte de base
- **En tant qu'**administratrice, **je veux** valider l'acte, **afin que** plus personne ne le change en silence.
- **Exigences** : FR-011, SEC-007
- **Points d'API** : `POST /acps/{acp}/actes-de-base/{acte}/validation`
- **Après** : 2.1
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné 999 quotités sur 1 000, quand Sofia valide, alors c'est refusé et il manque 1.
- **Tests** :
  - `@happy` : 1 000 sur 1 000, l'acte se verrouille et la preuve est inscrite.
  - `@negative` : 999, puis 1 001.
  - `@edge` : total de 10 000 ; deux validations en même temps.
  - `@security` : une écriture directe en base échoue.

### 2.3 : Remplacer l'acte de base
- **En tant qu'**administratrice, **je veux** inscrire un acte modificatif, **afin de** suivre une division de lot.
- **Exigences** : FR-012, SEC-007
- **Points d'API** : aucun nouveau, ceux de 2.1 et 2.2
- **Après** : 2.2, 2.4
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Quand le lot A1 est divisé, alors un nouvel acte remplace l'ancien à sa date d'effet, et les
  deux restent lisibles.
- **Tests** :
  - `@happy` : division d'un lot, avec sa pièce.
  - `@negative` : pas de pièce, ou total faux.
  - `@edge` : effet à venir, l'ancien acte vaut jusque-là ; le titulaire du lot divisé garde ses droits.
  - `@security` : l'ancien acte ne peut être ni supprimé, ni redaté.
- **Note** : les quotités du jour de la séance se prouvent en 4.5.

### 2.4 : Inscrire les titulaires d'un lot
- **En tant qu'**administratrice, **je veux** inscrire qui détient un lot, **afin de** savoir qui vote et qui paie.
- **Exigences** : FR-013
- **Points d'API** : `GET /acps/{acp}/lots`, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 2.2, 1.3
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Nadia est inscrite comme propriétaire de A2, alors elle a un titre de copropriétaire à la
  même date.
- **Tests** :
  - `@happy` : propriétaire unique ; Bruno pour A1 et G1.
  - `@negative` : parts d'indivision qui ne font pas un entier.
  - `@edge` : usufruit et nue-propriété, tous tenus de la charge entière ; détention à venir.
  - `@security` : le titre naît de la détention, jamais d'une demande directe.

### 2.5 : Désigner le mandataire d'un lot partagé
- **En tant qu'**indivisaire, **je veux** que l'un de nous soit désigné, **afin que** notre lot participe.
- **Exigences** : FR-013
- **Points d'API** : `POST /acps/{acp}/lots/{lot}/mandataire`
- **Après** : 2.4
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné Ève et Marc qui n'ont désigné personne, alors la participation de C2 est
  suspendue, et le produit dit comment la rétablir.
- **Tests** :
  - `@happy` : désignation d'Ève, inscrite par l'administratrice sur l'écrit des titulaires.
  - `@negative` : désigner une personne qui ne détient rien, sans pièce qui le fonde.
  - `@edge` : mandataire changé, l'ancien vaut jusqu'à la date d'effet.
  - `@security` : un titulaire ne se désigne pas seul contre les autres sans pièce.

### 2.6 : Inscrire les règles propres à l'ACP
- **En tant que** syndic, **je veux** inscrire le ROI et les clés de répartition, **afin que** le produit les
  applique.
- **Exigences** : FR-014
- **Points d'API** : `POST /acps/{acp}/regles`, `GET /acps/{acp}/regles`
- **Après** : 2.2, 1.8
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une clause contraire à la loi, alors elle n'est pas appliquée et l'article est
  affiché.
- **Tests** :
  - `@happy` : période annuelle et deux clés, dont « ascenseur » sans les garages.
  - `@negative` : clé sans aucun lot, ou lot inconnu.
  - `@edge` : règle remplacée en cours d'année, l'ancienne vaut pour les dates d'avant.
  - `@security` : un comptable ne change pas une clé.

### 2.7 : Donner la liste des participants
- **En tant que** copropriétaire, **je veux** la liste des autres copropriétaires, **afin de** les joindre.
- **Exigences** : FR-015
- **Points d'API** : `POST /acps/{acp}/participants/demandes`
- **Après** : 2.4
- **Couches** : toutes · **Taille** : S
- **Critère** : Quand Nadia demande la liste, alors elle reçoit noms, adresses, quotités et lots, et sa demande
  est inscrite.
- **Tests** :
  - `@happy` : demande de Nadia.
  - `@negative` : demande d'un ancien copropriétaire.
  - `@edge` : ACP sans syndic, la liste reste disponible.
  - `@security` : ni courriel, ni téléphone ; un comptable ne l'obtient pas.

### 2.8 : Reprendre une ACP déjà en vie
- **En tant que** syndic, **je veux** inscrire la situation de départ, **afin de** ne pas attendre un dossier
  parfait.
- **Exigences** : FR-016
- **Points d'API** : `POST /acps/{acp}/reprise`
- **Après** : 2.4, 1.6
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné un PV de 2023 introuvable, quand Bruno valide la reprise, alors il est listé comme
  manquant et rien n'est inventé.
- **Tests** :
  - `@happy` : reprise des Tilleuls au 1er janvier, avec ses pièces.
  - `@negative` : date à venir ; somme des soldes différente des fonds, l'écart est montré et bloque.
  - `@edge` : mandat déjà échu à la reprise ; aucun manquant.
  - `@security` : une reprise validée ne se refait pas, elle se corrige par un acte.
- **Note** : les soldes sont gardés ici, puis repris dans les comptes en 5.10.
