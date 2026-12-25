# Epic 2 : Statuts et lots

Incrément 1. Ce que l'acte authentique dit de l'immeuble et de ses titulaires.

### 2.1 : Préparer l'acte de base
- **En tant qu'**administratrice, **je veux** saisir les lots et leurs quotités, **afin de** reproduire l'acte
  authentique.
- **Exigences** : FR-010, SEC-010
- **Points d'API** : `POST /acps/{acp}/actes-de-base`, `GET /acps/{acp}/actes-de-base`, `PUT /acps/{acp}/actes-de-base/{acte}`
- **Après** : 1.8, 3.1
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné les lots A1 à G1 saisis, soit 970 quotités sur 1 000, quand Sofia lit le brouillon, alors
  l'écart est de -30 : il manque 30.
- **Tests** :
  - `@happy` : les huit lots des Tilleuls, écart de 0.
  - `@negative` : quotité nulle, négative ou décimale ; numéro en double ; acte sans pièce : à chaque fois, c'est
    refusé et l'acte en préparation ne change pas.
  - `@edge` : 19 appartements et 10 garages acceptés ; 20 appartements refusés, avec la raison ; 15 appartements et
    10 garages acceptés, sauf si l'acte crée des associations partielles.
  - `@security` : Bruno, syndic, ne saisit pas l'acte de base ; un écart envoyé par l'écran est refusé. Défaut à
    remettre : ouvrir la route au titre de syndic.

### 2.2 : Figer l'acte de base
- **En tant qu'**administratrice, **je veux** valider l'acte, **afin que** plus personne ne le change en silence.
- **Exigences** : FR-011, SEC-007, SEC-009
- **Points d'API** : `POST /acps/{acp}/actes-de-base/{acte}/validation`
- **Après** : 2.1
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné 999 quotités sur 1 000, quand Sofia valide, alors c'est refusé et il manque 1.
- **Tests** :
  - `@happy` : 1 000 sur 1 000, l'acte se verrouille et la preuve est inscrite.
  - `@negative` : 999, puis 1 001 : figer est refusé, l'écart est de -1, puis de 1, et l'acte reste en préparation.
  - `@edge` : total de 10 000 accepté si les lots font 10 000, refusé s'ils font 9 999 ; deux validations en même
    temps, une seule passe, l'autre dit que l'acte a changé.
  - `@security` : une écriture directe en base sur un acte validé échoue ; signature en panne, rien n'est figé.
    Défaut à remettre : retirer le déclencheur de la table des lots.

### 2.3 : Remplacer l'acte de base
- **En tant qu'**administratrice, **je veux** inscrire un acte modificatif, **afin de** suivre une division de lot.
- **Exigences** : FR-012, FR-046, SEC-007, SEC-027
- **Points d'API** : aucun nouveau, ceux de 2.1 et 2.2
- **Après** : 2.2, 2.4, 3.3
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Quand le lot A1 est divisé, alors un nouvel acte remplace l'ancien à sa date d'effet, dit que A1a et
  A1b viennent de A1, et les deux actes restent lisibles.
- **Tests** :
  - `@happy` : division sur un jugement, avec sa pièce ; puis sur une décision antérieure à KoproGo : tous les
    copropriétaires sont prévenus quand l'acte est figé.
  - `@negative` : pas de pièce ; pas de fondement ; total faux ; lot nouveau qui ne dit pas d'où il vient : à chaque
    fois, c'est refusé et l'acte en vigueur reste le même.
  - `@edge` : effet à venir, l'ancien acte vaut jusque-là ; le titulaire du lot divisé garde ses droits.
  - `@security` : l'ancien acte ne peut être ni supprimé, ni redaté ; une décision datée d'après l'inscription de
    l'ACP n'est pas acceptée comme antérieure ; si l'annonce ne peut pas s'écrire, l'acte n'est pas figé. Défaut à
    remettre : écrire l'annonce après l'acte, hors de sa transaction.
- **Note** : une décision prise dans KoproGo comme fondement se prouve en 4.10. Les quotités du jour de la séance se
  prouvent en 4.5.

### 2.4 : Inscrire les premiers titulaires d'un lot
- **En tant qu'**administratrice, **je veux** inscrire qui détient un lot, **afin de** savoir qui vote et qui paie.
- **Exigences** : FR-013, SEC-002, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : `GET /acps/{acp}/lots`, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 2.2, 1.6, 1.15
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Nadia est inscrite comme propriétaire de A2, qui n'a encore aucun titulaire, alors elle a un
  titre de copropriétaire à la même date. Dès que le lot a un titulaire, tout changement passe par un constat du
  syndic.
- **Tests** :
  - `@happy` : propriétaire unique sur A2 ; Ève et Marc en indivision sur C2 ; Bruno pour A1 et G1, un seul titre de
    copropriétaire.
  - `@negative` : parts d'indivision qui ne font pas un entier ; détention sans pièce : c'est refusé et le lot reste
    sans titulaire ; nouveaux titulaires inscrits sans vente sur A2, qui en a déjà (`regle_non_respectee`, exemple
    « lot_deja_detenu » du contrat) : c'est refusé, Nadia reste titulaire et aucun titre ne naît.
  - `@edge` : usufruit et nue-propriété, tous tenus de la charge entière ; deux inscriptions envoyées ensemble pour
    un lot sans titulaire, une passe et l'autre est refusée ; détention à venir, elle s'inscrit et n'ouvre rien
    avant sa date ; titulaire dont le courriel est à confirmer, son titre est inscrit et ne lui ouvre rien avant
    l'usage de son lien ; détention inscrite avec un code de quatorze minutes, acceptée.
  - `@security` : le titre naît de la détention, jamais d'une demande directe ; Sofia ne s'inscrit titulaire d'aucun
    lot, une autre administratrice, ajoutée en 1.15, le fait ; avec un code de plus de quinze minutes, elle
    n'inscrit aucune détention (`code_recent_requis`) ; Nadia ne voit pas les titulaires des lots des autres ; pour
    une personne encore à inscrire, Bruno, Paul, le commissaire et Nadia lisent au plus le nom et le droit, jamais
    l'adresse ni le courriel, que Sofia seule lit. Défauts à remettre : laisser Sofia s'inscrire titulaire d'un
    lot ; oublier l'âge du code sur cette route ; lire les titulaires du lot avant de prendre le verrou de l'ACP ;
    accepter l'inscription sur un lot qui a un titulaire ; rendre `a_inscrire` à tout lecteur des lots.
- **Note** : que l'administratrice n'inscrive seule que les premiers titulaires est décidé par délégation du PO. Le
  verrou de l'ACP naît ici ([architecture, § 4](../architecture.md#des-gestes-dune-même-acp-lun-après-lautre)), les
  autres gestes le prennent ensuite. La confirmation après une vente passe par la même route, avec le constat que
  Sofia a lu : elle est dans 6.12. Le mandataire se désigne en 2.5. Ce qui part sur papier se prouve en 3.3.

### 2.5 : Désigner le mandataire d'un lot partagé
- **En tant qu'**indivisaire, **je veux** que l'un de nous soit désigné, **afin que** notre lot participe.
- **Exigences** : FR-013, SEC-010
- **Points d'API** : `POST /acps/{acp}/lots/{lot}/mandataire`
- **Après** : 2.4
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné Ève et Marc qui n'ont désigné personne, quand on lit le lot C2, alors sa participation est
  suspendue et le produit dit comment la rétablir.
- **Tests** :
  - `@happy` : désignation d'Ève, inscrite par l'administratrice sur l'écrit des titulaires.
  - `@negative` : désignation sans pièce : c'est refusé et le mandataire reste le même, ou le lot reste sans
    mandataire.
  - `@edge` : mandataire changé après la convocation, le nouveau vote et la convocation reste valable ; un même
    titulaire pour deux lots compte pour une tête, avec les quotités des deux.
  - `@security` : Ève ne se désigne pas elle-même : la route est fermée aux copropriétaires, avec ou sans pièce.
    Défaut à remettre : ouvrir la route aux titulaires du lot.
- **Note** : le vote et la tête se rejouent en séance en 4.5 et en 4.7. Le nom porté par l'appel se prouve en 5.6.

### 2.6 : Inscrire les règles et les comptes de l'ACP
- **En tant que** syndic, **je veux** inscrire le ROI, les clés de répartition et les deux comptes de l'ACP, **afin
  que** le produit les applique.
- **Exigences** : FR-014, FR-046, SEC-018, SEC-019, SEC-027
- **Points d'API** : `POST /acps/{acp}/regles`, `GET /acps/{acp}/regles`
- **Après** : 2.2, 1.8, 3.3
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné un nouveau compte de roulement inscrit le 3 mars, quand on lit les règles, alors l'ancien
  sert jusqu'au 9 mars et le nouveau à partir du 10. Tous sont prévenus dès le 3.
- **Tests** :
  - `@happy` : période annuelle et deux clés, dont « ascenseur » sans les garages ; les deux premiers comptes, avec un
    document de la banque : ils servent tout de suite et sont annoncés ; seuil fixé par une décision antérieure, avec
    son PV, annoncé à tous.
  - `@negative` : clé sans aucun lot, ou lot inconnu ; seuil sans décision ; compte sans document de la banque, IBAN
    invalide, même compte pour les deux fonds : à chaque fois, c'est refusé, et les règles et les comptes en vigueur
    ne changent pas.
  - `@edge` : règle remplacée en cours d'année, l'ancienne vaut pour les dates d'avant ; sixième jour, l'ancien
    compte, septième, le nouveau ; un second changement pendant l'attente repart pour sept jours ; clause de seconde
    assemblée à 25 % de présence, non appliquée, l'article 3.87 § 5 est affiché ; sans date au ROI, l'exercice
    commence le 1er janvier.
  - `@security` : Karim ne change ni une clé, ni un compte ; une date d'effet passée ne raccourcit pas les sept jours ;
    changer le compte avec un code de plus de quinze minutes est refusé ; aucun compte n'entre sans son annonce.
    Défauts à remettre : servir le nouveau compte à sa date d'effet ; garder une session d'une heure pour ce geste.
- **Note** : les sept jours sont décidés par délégation du PO. Le compte d'un appel se prouve en 5.6, celui d'un
  virement en 5.5. Un seuil fixé par une décision prise dans KoproGo se prouve en 5.2.

### 2.7 : Donner la liste des participants
- **En tant que** copropriétaire, **je veux** la liste des autres copropriétaires, **afin de** les joindre.
- **Exigences** : FR-015, SEC-015
- **Points d'API** : `POST /acps/{acp}/participants/demandes`
- **Après** : 2.4
- **Couches** : toutes · **Taille** : S
- **Critère** : Quand Nadia demande la liste, alors elle reçoit noms, adresses, quotités et lots, et sa demande
  est inscrite.
- **Tests** :
  - `@happy` : demande de Nadia ; demande de Bruno, syndic.
  - `@negative` : demande d'un ancien copropriétaire : c'est refusé, aucun nom ne sort et aucune demande n'est
    inscrite.
  - `@edge` : ACP sans syndic, la liste reste disponible.
  - `@security` : ni courriel, ni téléphone ; Karim, Paul sous son titre de conseil et Sofia ne l'obtiennent pas ; elle
    ne se lit jamais sans demande inscrite. Défaut à remettre : rendre la liste avant d'inscrire la demande, puis
    faire échouer l'inscription.
- **Note** : la liste pour le notaire vient en 6.5.

### 2.8 : Reprendre une ACP déjà en vie
- **En tant que** syndic, **je veux** inscrire la situation de départ, **afin de** ne pas attendre un dossier
  parfait.
- **Exigences** : FR-016, SEC-003
- **Points d'API** : `POST /acps/{acp}/reprise`
- **Après** : 2.4, 1.6
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné 14 975,00 € en banque et 25,00 € dus par Nadia, quand Bruno valide 3 000,00 € de
  roulement, tous permanents, et 12 000,00 € de réserve, alors la reprise est figée, car les deux côtés font
  15 000,00 €.
- **Tests** :
  - `@happy` : reprise des Tilleuls au 1er janvier 2027, avec ses pièces, sans aucune dette, et les 12 000,00 € de
    charges ordinaires de 2026 ; autre cas, reprise au 1er juillet 2027, 3 400,00 € de roulement, dont 3 000,00 €
    permanents, et les charges ordinaires de 2027 d'avant la reprise en plus de celles de 2026.
  - `@negative` : date à venir ; réserve de 11 999,99 € : l'écart d'un centime est montré ; roulement permanent
    absent ou négatif ; charges ordinaires sans pièce, ou deux lignes pour le même exercice : à chaque fois, c'est
    refusé et aucune reprise n'est inscrite.
  - `@edge` : mandat de Bruno déjà échu, la reprise passe et le reste lui est refusé ; PV de 2023 introuvable, ou
    charges de 2026 absentes : listés comme manquants, et la reprise passe ; roulement du jour de 2 800,00 € pour
    3 000,00 € permanents, accepté ; ACP neuve, roulement permanent à zéro, accepté ; une autre somme de 200,00 €
    due par un tiers entre dans l'égalité.
  - `@security` : Sofia ne fait pas la reprise et n'en voit rien ; sans syndic, personne ne la fait ; ni Karim, ni un
    délégué. Défaut à remettre : traiter le mandat échu comme un mandat en cours pour toutes les routes.
- **Note** : l'écran dit deux limites avant la validation : le roulement permanent ne s'augmente pas en 0.1.0, et
  mieux vaut faire la reprise une fois facturés les travaux déjà appelés. Les deux montants du roulement, les
  charges d'avant et ces limites sont décidés par délégation du PO. Ils sont à confirmer par un comptable, comme
  l'égalité. Les comptes s'ouvrent sur ces montants en 5.1. Les charges d'avant fixent la réserve minimum en 5.16.
  Ce que la première clôture rend ou réclame se prouve en 5.17. Chacun voit son solde de départ en 5.10.

### 2.9 : Reprendre les dettes et corriger la reprise
- **En tant que** syndic, **je veux** inscrire ce que l'ACP doit, créancier par créancier, et corriger une erreur,
  **afin que** chaque dette puisse ensuite se payer.
- **Exigences** : FR-016, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/reprise`
- **Après** : 2.8
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Étant donné 300,00 € dus au chauffagiste et 300,00 € de plus en banque, quand Bruno valide, alors les deux
  côtés font 15 300,00 € et la dette a sa ligne, sa facture et son identifiant.
- **Tests** :
  - `@happy` : reprise avec deux créanciers ; puis un solde corrigé par une nouvelle reprise, les deux restent
    lisibles.
  - `@negative` : dettes sans ligne ; somme des lignes fausse d'un centime ; ligne sans facture : à chaque fois,
    c'est refusé et la reprise en vigueur ne change pas.
  - `@edge` : la même reprise corrigée deux fois en même temps, une seule réussit ; corriger une reprise déjà
    remplacée est refusé.
  - `@security` : une reprise validée ne se modifie pas en base ; l'IBAN d'un créancier ne sort ni dans une erreur, ni
    dans un journal. Défaut à remettre : laisser l'erreur de la base citer la ligne refusée.
- **Note** : une ligne par créancier est décidée par délégation du PO, à confirmer par un comptable. La reprise ne
  s'inscrit et ne se corrige plus dès qu'un exercice est clos ou qu'une vente est confirmée : décidé par délégation
  du PO, la correction à confirmer par un comptable. Ces gestes n'existent pas encore : les refus se prouvent en
  5.17 pour la clôture (exemples « exercice_clos » et « premiere_exercice_clos » du contrat) et en 6.16 pour la
  vente (exemples « vente_confirmee » et « premiere_vente_confirmee »). La correction qui garde les dettes déjà
  payées se prouve en 5.5. Une ACP sans reprise part de zéro (5.10). La lecture par Nadia, sans l'IBAN du créancier,
  se prouve en 5.10.
