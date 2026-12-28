# Epic 2 : Statuts et lots

Incrément 1. Ce que l'acte authentique dit de l'immeuble et de ses titulaires.

### 2.1 : Préparer l'acte de base
- **En tant qu'**administratrice, **je veux** saisir les lots et leurs quotités, **afin de** reproduire l'acte
  authentique.
- **Exigences** : FR-010, FR-012, SEC-010, SEC-014
- **Points d'API** : `POST /acps/{acp}/actes-de-base`, `GET /acps/{acp}/actes-de-base`, `PUT /acps/{acp}/actes-de-base/{acte}`
- **Après** : 1.8, 3.1
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/lots` : brouillon des lots, somme et écart lus après l'enregistrement, pièce à choisir ;
  refus de la pièce, qui dit quoi déposer ; seuil de vingt lots ; associations partielles refusées, et pourquoi.
- **Critère** : Étant donné les lots A1 à G1 saisis, soit 970 quotités sur 1 000, quand Sofia lit le brouillon, alors
  l'écart est de -30 : il manque 30.
- **Tests** :
  - `@happy` : les huit lots des Tilleuls, écart de 0 ; brouillon qui cite les statuts déposés par Sofia, ou par une
    autre administratrice ; brouillon à 999 sur 1 000, enregistré quand même, et l'écran montre qu'il manque 1
    (exemple « il_manque_une_quotite » du contrat).
  - `@negative` : quotité nulle, négative ou décimale ; numéro en double ; acte sans pièce : à chaque fois, c'est
    refusé (cas 4) et l'acte en préparation ne change pas ; brouillon qui cite un PV, un jugement, des statuts
    déposés par Bruno, une pièce inconnue ou une pièce d'une autre ACP : le même refus, qui dit quoi déposer
    (`regle_non_respectee`, exemple « piece_pas_deposee_pour_un_acte » du contrat), et rien ne change (cas 4).
  - `@edge` : 19 appartements et 10 garages acceptés ; 20 appartements refusés, avec la raison ; 15 appartements et
    10 garages acceptés, sauf si l'acte crée des associations partielles ; associations partielles avec 19 lots en
    tout, refusées, et le refus cite la loi (`regle_non_respectee`, exemple
    « associations_partielles_sous_vingt_lots » du contrat) ; avec 25 lots en tout, refusées, et le refus dit la
    limite de la 0.1.0 (exemple « associations_partielles_pas_encore ») ; seule la date d'effet du brouillon change,
    la même pièce reste acceptée.
  - `@security` : Bruno, syndic, ne saisit pas l'acte de base ; une somme ou un écart envoyés par l'écran sont
    refusés, le produit les calcule à l'enregistrement ; la règle sur la pièce vaut à l'envoi et à la correction, un
    test par route ; Bruno, syndic et administrateur, dépose les statuts comme syndic : refusé. Défauts à remettre :
    ouvrir la route au titre de syndic ; vérifier la pièce à l'envoi seulement ; regarder sa nature sans la qualité
    de qui l'a déposée ; dire que la pièce n'existe pas.
- **Note** : décidé par délégation du PO, accepté comme base de travail : un brouillon ne cite qu'une pièce de
  nature « statuts », déposée par une administratrice à ce titre. L'auteur de chaque envoi et de chaque correction
  est gardé avec le brouillon : 2.10 s'en sert.

### 2.2 : Figer l'acte de base
- **En tant qu'**administratrice, **je veux** valider l'acte, **afin que** plus personne ne le change en silence.
- **Exigences** : FR-011, FR-003, SEC-007, SEC-009, SEC-018, SEC-029
- **Points d'API** : `POST /acps/{acp}/actes-de-base/{acte}/validation`
- **Après** : 2.1, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/lots` : valider, avec l'écart qui bloque ; acte figé, le jour et par qui ; brouillon changé
  entre-temps ; avertissement avant de figer ; code trop ancien.
- **Critère** : Étant donné 999 quotités sur 1 000, quand Sofia valide, alors c'est refusé et il manque 1.
- **Tests** :
  - `@happy` : 1 000 sur 1 000, l'acte se verrouille et la preuve est inscrite ; qui lit l'acte lit le jour de la
    validation et la personne qui l'a validé.
  - `@negative` : 999, puis 1 001 : figer est refusé (cas 4), l'écart est de -1, puis de 1, et l'acte reste en
    préparation.
  - `@edge` : premier acte de base, sans fondement à citer, aucun avertissement ; total de 10 000 accepté si les
    lots font 10 000, refusé s'ils font 9 999 ; deux validations en même temps, une seule passe, l'autre dit que
    l'acte a changé ; code de quatorze minutes, accepté ; validation et correction du brouillon envoyées ensemble, à
    deux connexions : l'une passe, l'autre reçoit `etat_change`.
  - `@security` : une écriture directe en base sur un acte validé échoue ; signature en panne, rien n'est figé ;
    avec un code de plus de quinze minutes, c'est refusé (`code_recent_requis`) et l'acte reste un brouillon ; acte
    modificatif sans fondement, donnée d'essai : au premier envoi, 409 `avertissement_a_lire` (exemple
    « quotites_corrigees » du contrat) et rien n'est écrit ; au second, avec l'empreinte, l'acte figé et sa trace
    s'écrivent ensemble ; le brouillon change entre les deux envois : l'avertissement revient (règle commune :
    1.35). Défauts à remettre : retirer le déclencheur de la table des lots ; oublier l'âge du code sur cette
    route ; lire le brouillon avant de prendre le verrou ; écrire dès le premier envoi ; croire une empreinte sans
    tout relire.
- **Preuves** : `somme_des_quotites_exacte` ; mutant M-R-B1-1.
- **Note** : avant le premier titre de syndic, Sofia écrit et valide seule. La règle d'après ce titre est en 2.10.
  Décidé par délégation du PO. Les situations qui avertissent naissent en 2.12, en 2.11, en 6.10 et en 6.26.

### 2.10 : Faire valider l'acte de base par une autre
- **En tant que** copropriétaire, **je veux** que l'acte de base soit validé par une autre personne que celle qui
  l'écrit, **afin que** deux personnes l'aient lu.
- **Exigences** : FR-011, FR-012, SEC-001, SEC-007, SEC-009, SEC-014, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/actes-de-base/{acte}/validation` et `GET
  /acps/{acp}/pieces/{piece}`
- **Après** : 2.2, 1.15, 1.23, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` et `/administration` : acte qui attend une autre personne, vu par Sofia ; pièce à lire
  et validation, vues par Rosa ; toutes ont touché au brouillon.
- **Critère** : Étant donné le titre de syndic de Bruno inscrit, quand Sofia envoie un brouillon, alors elle ne peut
  pas le valider : Rosa lit la pièce de l'acte, puis le valide.
- **Tests** :
  - `@happy` : Sofia écrit, Rosa lit la pièce, puis valide ; chaque lecture laisse sa ligne : la personne, la pièce,
    l'acte, le moment ; le brouillon sans écart compte dans les confirmations en attente de Rosa, et Sofia, qui l'a
    écrit, lit qu'il attend une autre personne.
  - `@negative` : Sofia valide le brouillon qu'elle a envoyé, ou qu'elle a corrigé, même pour la seule date
    d'effet : c'est refusé (cas 5, `titre_insuffisant`, exemple « acte_par_la_meme_personne » du contrat), et l'acte
    reste un brouillon.
  - `@edge` : brouillon écrit avant le premier titre de syndic, validé après : la même règle vaut ; ce titre est
    provisoire, ou clos depuis : de même ; il est encore à confirmer : Sofia valide seule ; Rosa a corrigé le
    brouillon de Sofia : ni l'une, ni l'autre ne le valide, Sofia en écrit un nouveau et Rosa le valide ; brouillon
    avec un écart, il ne compte chez personne ; premier titre de syndic et validation envoyés ensemble, à deux
    connexions : l'un après l'autre.
  - `@security` : une fois l'acte validé, ou dès qu'elle a corrigé le brouillon, Rosa n'ouvre plus la pièce déposée
    par Sofia ; le jugement ou le PV cité comme fondement ne s'ouvre pas ; une pièce retirée répond 404 ; la ligne
    de lecture ne s'écrit pas, alors rien n'est rendu ; Rosa valide un acte modificatif sans fondement, donnée
    d'essai : au premier envoi, 409 `avertissement_a_lire` (exemple « quotites_corrigees » du contrat) et rien n'est
    écrit ; au second, avec l'empreinte, l'acte figé par Rosa et sa trace s'écrivent ensemble ; le brouillon change
    entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : oublier la règle ;
    garder le dernier auteur seul ; tenir une liste de champs ; vérifier à l'envoi seulement ; garder les auteurs de
    l'ancien brouillon ; lire les auteurs avant de prendre le verrou ; ouvrir la pièce sans regarder l'état de
    l'acte ; ouvrir toute pièce citée ; écrire la ligne après l'envoi du fichier ; garder la lecture de Sofia pour
    celle de Rosa.
- **Preuves** : `qui_ecrit_ne_valide_pas` ; mutant M-SEC-014-3.
- **Note** : décidé par délégation du PO. La lecture de la pièce est gardée par le PO le 2026-12-26. Le même refus
  suit celui qui a agi sous un autre titre : l'auteur gardé est une personne. ADR 0065, 0068 et 0071.

### 2.3 : Remplacer l'acte de base
- **En tant qu'**administratrice, **je veux** inscrire un acte modificatif, **afin de** suivre une division de lot.
- **Exigences** : FR-012, FR-046, SEC-007, SEC-009, SEC-014, SEC-027
- **Points d'API** : aucun nouveau, ceux de 2.1 et 2.2
- **Après** : 2.4, 2.5, 2.10, 3.3
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/lots` : diviser, réunir, d'où vient chaque lot ; les deux actes et leurs dates ; « validé,
  pas encore en effet », puis l'ancien « remplacé ».
- **Critère** : Quand le lot A2 est divisé, alors un nouvel acte remplace l'ancien à sa date d'effet, dit que A2a et
  A2b viennent de A2, Nadia est titulaire des deux sans autre saisie, et les deux actes restent lisibles.
- **Tests** :
  - `@happy` : division sur un jugement, avec sa pièce : tous les copropriétaires sont prévenus quand l'acte est
    figé ; Sofia écrit, Rosa valide ; A1 et A2, de mêmes titulaires et de mêmes droits, réunis sous le numéro A1.
  - `@negative` : pas de pièce ; total faux ; réunion de deux lots qui n'ont pas les mêmes titulaires, avec les
    mêmes droits ; premiers titulaires inscrits sur A2a, qui en a déjà ; numéro A2 donné à un lot qui vient de B1
    (`regle_non_respectee`, exemple « numero_repris » du contrat) : à chaque fois, c'est refusé (cas 4) et l'acte en
    vigueur reste le même.
  - `@edge` : acte validé le 1er mars avec effet au 1er avril, il est « validé, pas encore en effet », l'ancien vaut
    jusqu'au 31 mars, puis il est « remplacé » (exemple « pas_encore_en_effet » du contrat) ; effet déjà passé,
    l'ancien est remplacé dès la validation ; lot divisé en indivision, les nouveaux lots ont les mêmes droits et le
    même mandataire ; deux actes modificatifs écrits sur le même acte : l'un est validé, l'autre reçoit
    `etat_change`, et sa pièce ne s'ouvre plus à qui devait le valider.
  - `@security` : l'ancien acte ne peut être ni supprimé, ni redaté ; si l'annonce ne peut pas s'écrire, l'acte
    n'est pas figé ; deux lots qui citent chacun le numéro de l'autre sont refusés. Défauts à remettre : écrire
    l'annonce après l'acte, hors de sa transaction ; croire l'origine envoyée avant le numéro ; comparer les
    titulaires sans leurs droits ; regarder l'état du brouillon sans celui de l'acte remplacé.
- **Note** : décidé par délégation du PO. Ce qui fonde l'acte, et l'avertissement quand rien n'est cité, sont en
  2.12. Une erreur de recopie se corrige en 2.11. Les comptes d'un lot divisé se prouvent en 6.26, la division d'un
  lot qu'un constat attend en 6.38, les titulaires d'un lot neuf en 6.24. Une décision prise dans KoproGo comme
  fondement se prouve en 4.10, les quotités du jour de la séance en 4.5. Limite de la 0.1.0 : une vente apprise
  après la division se constate sur chaque lot né d'elle, au plus tôt au jour de la division.

### 2.11 : Corriger une erreur de saisie de l'acte de base
- **En tant qu'**administratrice, **je veux** corriger ce qui a été mal recopié, **afin que** l'acte inscrit dise ce
  que dit sa pièce.
- **Exigences** : FR-012, FR-013, FR-046, SEC-007, SEC-009, SEC-014, SEC-027, SEC-029
- **Points d'API** : aucun nouveau, ceux de 2.1 et 2.2
- **Après** : 2.3, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : corriger une saisie, motif demandé ou « motif non donné », lots renumérotés ;
  avertissement avant la validation : ce lot attendra un constat du syndic.
- **Critère** : Étant donné A2 saisi à 106 quotités au lieu de 160, quand Sofia écrit l'acte corrigé, sur la même
  pièce, et que Rosa le valide, alors il vaut depuis le premier jour du plus ancien exercice ouvert, et tous sont
  prévenus.
- **Tests** :
  - `@happy` : quotités corrigées avec un motif, sans décision, ni nouvel acte authentique ; A2 renuméroté A3 après
    le titre de Bruno, Nadia en reste titulaire.
  - `@negative` : avec une autre pièce ; après le premier titre de syndic, lot retiré sans dire lequel le remplace,
    ou remplacé par un lot qui a d'autres titulaires ou d'autres droits (`regle_non_respectee`, exemples
    « lot_sans_remplacant » et « remplacant_different » du contrat) : à chaque fois, c'est refusé (cas 4) et rien ne
    change.
  - `@edge` : sans motif : l'acte passe, marqué « motif non donné », avec une ligne sous le champ et aucun
    avertissement ; numéro de lot corrigé seul : aucun avertissement ; lot remplacé par un lot déjà inscrit, de
    mêmes titulaires et de mêmes droits, accepté ; avant le premier titre de syndic, Sofia écrit et valide seule,
    puis inscrit les titulaires du lot né de la correction, et tous sont prévenus, avec le lot et le jour, sans
    nom ; numéros G1 et G2 échangés : nature et quotités corrigées, les titulaires passent ensuite par un constat
    (6.21) ; brouillon écrit avant ce titre, validé après : la règle d'après s'applique.
  - `@security` : Bruno, syndic, n'inscrit pas une erreur de saisie ; après le premier titre de syndic, même clos
    depuis, Sofia n'inscrit pas sans constat les titulaires d'un lot neuf ou né de la correction
    (`regle_non_respectee`, exemple « lot_ne_d_une_correction » du contrat), et l'écran le dit avant la validation ;
    l'annonce échoue, alors l'acte n'est pas validé ; quotités corrigées, une part de réserve déjà appelée, donnée
    d'essai : au premier envoi, 409 `avertissement_a_lire` (exemple « quotites_corrigees » du contrat) et rien n'est
    écrit ; au second, avec l'empreinte, l'acte figé et sa trace s'écrivent ensemble ; une part de réserve de plus
    est appelée entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : créer
    un lot neuf pour un numéro neuf ; perdre les titulaires d'un lot retiré ; comparer les personnes sans leurs
    droits ; exiger un nouveau dépôt de la pièce ; lire le titre en cours seul ; compter un titre à confirmer ;
    écrire l'annonce après la transaction ; dire l'exercice, la réserve ou un montant dans la phrase ; écrire dès le
    premier envoi.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Un lot déjà appelé ne se retire plus : cela se
  prouve en 5.6. L'effet sur les comptes se prouve en 6.26, avec un vrai exercice clos et une vraie part de réserve.
  Limite de la 0.1.0 : un lot saisi en trop reste dès qu'un montant est inscrit à son nom.

### 2.12 : Dire ce qui fonde un acte modificatif
- **En tant que** copropriétaire, **je veux** savoir ce qui fonde un nouvel acte de base, **afin de** réagir si rien
  ne le fonde.
- **Exigences** : FR-012, FR-046, SEC-007, SEC-009, SEC-014, SEC-027, SEC-029
- **Points d'API** : aucun nouveau, ceux de 2.1 et 2.2
- **Après** : 2.3, 1.35, 1.38
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/acp/:id/lots` : fondement de l'acte, sa pièce, le jour et le rang de la décision ; avertissement
  avant de valider ; « fondement à préciser » ; ligne sous le champ, « assemblée tenue hors de KoproGo ».
- **Critère** : Étant donné un acte modificatif qui ne cite aucun fondement, quand Rosa continue après
  l'avertissement, alors il est validé, et tous lisent « fondement à préciser ».
- **Tests** :
  - `@happy` : décision antérieure à KoproGo, avec son PV, le jour de l'assemblée et le rang ; acte sans fondement,
    validé après avertissement : chaque fois, tous sont prévenus quand il est figé.
  - `@negative` : décision antérieure sans PV, sans jour ou sans rang (cas 4, `champ_invalide`) ; motif envoyé avec
    un jugement (cas 4) ; assemblée datée de demain (cas 4, `champ_invalide`, exemple « jour_a_venir » du contrat) :
    c'est refusé, et le brouillon ne change pas.
  - `@edge` : assemblée tenue hors de KoproGo après l'inscription de l'ACP (exemple « vote_hors_de_koprogo » du
    contrat) : une ligne sous le champ, aucun avertissement, la marque et l'annonce à tous ; la veille de
    l'inscription, ni ligne, ni marque ; acte avec son fondement, aucun avertissement ; assemblée d'aujourd'hui,
    heure de Bruxelles : acceptée.
  - `@security` : la marque vient de la date comparée par le serveur, jamais de l'écran : envoyée par l'écran, elle
    n'est pas gardée ; la marque, le jour et le PV se lisent par tous ; Rosa, qui valide, n'ouvre pas la pièce du
    fondement ; aucun fondement cité : au premier envoi, 409 `avertissement_a_lire` (exemple « quotites_corrigees »
    du contrat) et rien n'est écrit ; au second, avec l'empreinte, l'acte figé et sa trace s'écrivent ensemble ; le
    brouillon change entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre :
    croire une marque envoyée ; taire la marque dans l'annonce ; écrire dès le premier envoi ; croire une empreinte
    sans tout relire.
- **Preuves** : `jour_d_assemblee_juge_par_le_serveur` (part de l'acte modificatif)
- **Note** : décidé par délégation du PO, à part de 2.3, déjà pleine. Une décision prise dans KoproGo se prouve en
  4.10.

### 2.4 : Inscrire les premiers titulaires d'un lot
- **En tant qu'**administratrice, **je veux** inscrire qui détient un lot, **afin de** savoir qui vote et qui paie.
- **Exigences** : FR-013, SEC-002, SEC-005, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : `GET /acps/{acp}/lots`, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 2.2, 1.6, 1.15
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : lot sans titulaire, un titulaire, indivision et ses parts, usufruit ; lot déjà
  détenu, qui mène au constat du syndic ; lot à son propre nom, à inscrire par une autre administratrice.
- **Critère** : Quand Nadia est inscrite comme propriétaire de A2, qui n'a encore aucun titulaire, alors elle a un
  titre de copropriétaire à la même date. Dès que le lot a un titulaire, tout changement passe par un constat du
  syndic.
- **Tests** :
  - `@happy` : propriétaire unique sur A2 ; Ève et Marc en indivision sur C2 ; Bruno pour A1 et G1, un seul titre de
    copropriétaire.
  - `@negative` : parts d'indivision qui ne font pas un entier ; détention sans pièce (`champ_invalide`), car elle
    donne un titre : c'est refusé (cas 4, puis cas 1) et le lot reste sans titulaire ; nouveaux titulaires inscrits
    sans vente sur A2, qui en a déjà (`regle_non_respectee`, exemple « lot_deja_detenu » du contrat) : c'est refusé
    (cas 4), Nadia reste titulaire et aucun titre ne naît ; Sofia parmi les titulaires à inscrire
    (`titre_insuffisant`, exemple « lot_a_son_nom ») : c'est refusé (cas 5), le lot reste sans titulaire et le refus
    dit qu'une autre administratrice le fait.
  - `@edge` : usufruit et nue-propriété, tous tenus de la charge entière ; deux inscriptions envoyées ensemble pour
    un lot sans titulaire, une passe et l'autre est refusée ; détention à venir, elle s'inscrit et n'ouvre rien
    avant sa date ; titulaire dont le courriel est à confirmer, son titre est inscrit et ne lui ouvre rien avant
    l'usage de son lien ; détention inscrite avec un code de quatorze minutes, acceptée ; lot du premier acte resté
    sans titulaire, inscrit par Sofia après le titre de Bruno, accepté ; date d'effet saisie au 1er mars, Nadia
    porte quand même tout depuis la reprise, et l'écran le dit ; Marc puis Ève nommés dans cet ordre : le lot rend
    Marc, puis Ève.
  - `@security` : le titre naît de la détention, jamais d'une demande directe ; Sofia ne s'inscrit titulaire d'aucun
    lot, seule ou avec d'autres, dès la première inscription, et une autre administratrice, ajoutée en 1.15, le
    fait ; avec un code de plus de quinze minutes, elle n'inscrit aucune détention (`code_recent_requis`) ; Nadia ne
    voit pas les titulaires des lots des autres ; pour une personne encore à inscrire, Bruno, Paul, le commissaire
    et Nadia lisent au plus le nom et le droit, jamais l'adresse ni le courriel, que Sofia seule lit ; la session de
    Sofia se ferme pendant que le geste attend un verrou : 401 `non_connecte`, et rien n'est écrit ; un titulaire à
    la fiche effacée, donnée d'essai : c'est refusé (`regle_non_respectee`, exemple « fiche_effacee » de la route
    `detentions`), et le lot reste sans titulaire. Défauts à remettre : ne contrôler le lot à son nom qu'à la
    vente ; oublier l'âge du code sur cette route ; lire les titulaires du lot avant de prendre le verrou de l'ACP ;
    accepter l'inscription sur un lot qui a un titulaire ; rendre `a_inscrire` à tout lecteur des lots ; se fier à
    la session lue avant les verrous ; ne regarder que la fiche du premier titulaire ; trier les titulaires par nom.
- **Note** : que l'administratrice n'inscrive seule que les premiers titulaires est décidé par délégation du PO. Le
  verrou de l'ACP naît ici ([architecture, § 4](../architecture.md#des-gestes-dune-même-acp-lun-après-lautre)), les
  autres gestes le prennent ensuite. La confirmation après une vente passe par la même route, avec le constat que
  Sofia a lu : elle est dans 6.12. L'annonce à tous des titulaires oubliés est en 3.3, le refus pour un lot né d'une
  correction en 2.11. Ce que les premiers titulaires portent se prouve en 5.7. Le mandataire se désigne en 2.5. Ce
  qui part sur papier se prouve en 3.3. Inscrire des titulaires prend leurs fiches, dans l'ordre des identifiants,
  puis l'ACP : envoyée avec un accès fermé, l'inscription se prouve en 1.29, avec un effacement en 3.10. L'ordre des
  titulaires après un acte est en 6.31.

### 2.5 : Désigner le mandataire d'un lot partagé
- **En tant qu'**indivisaire, **je veux** que l'un de nous soit désigné, **afin que** notre lot participe.
- **Exigences** : FR-013, FR-046, SEC-001, SEC-002, SEC-003, SEC-009, SEC-010, SEC-014, SEC-018, SEC-020, SEC-027
- **Points d'API** : `POST /acps/{acp}/lots/{lot}/mandataire`
- **Après** : 2.4, 3.3
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : participation suspendue et comment la rétablir ; mandataire inscrit, avec son nom ;
  refus pour soi. `/acp/:id` : l'annonce, pour les titulaires.
- **Critère** : Étant donné Ève et Marc qui n'ont désigné personne, quand on lit le lot C2, alors sa participation est
  suspendue et le produit dit comment la rétablir.
- **Tests** :
  - `@happy` : désignation d'Ève, inscrite par l'administratrice sur l'écrit des titulaires ; Ève et Marc sont
    prévenus, avec le lot, la personne désignée et le jour.
  - `@negative` : désignation sans pièce : c'est refusé (cas 4) et le mandataire reste le même, ou le lot reste sans
    mandataire ; Sofia, titulaire de C2 avec Ève, s'inscrit elle-même : c'est refusé (cas 1, `titre_insuffisant`,
    exemple « mandataire_pour_soi » du contrat), et Rosa l'inscrit sur l'écrit des deux.
  - `@edge` : mandataire changé après la convocation, le nouveau vote et la convocation reste valable ; un même
    titulaire pour deux lots compte pour une tête, avec les quotités des deux ; mandataire remplacé, Ève et Marc
    sont prévenus de nouveau ; code de quatorze minutes, accepté ; mandataire de C2 jamais titulaire, désignation en
    cours, à venir, puis finie : un titulaire de C2 lit son nom.
  - `@security` : Ève ne se désigne pas elle-même : la route est fermée aux copropriétaires, avec ou sans pièce ;
    avec un code de plus de quinze minutes, Sofia n'inscrit aucun mandataire (`code_recent_requis`) ; Lin et Paul ne
    voient pas l'annonce, et le courriel ne nomme personne ; un copropriétaire lit le nom du mandataire de ses
    propres lots, pas celui des autres : pour un autre lot, le mandataire est absent de sa réponse ; une personne
    sans titre dans l'ACP, désignée mandataire de C2, n'y lit rien et n'y fait rien : la réponse est celle d'une ACP
    inconnue ; un acte qui la cite est refusé, comme pour une personne inconnue ; fiche effacée, donnée d'essai, à
    désigner : c'est refusé, « fiche_effacee », et rien ne change. Défauts à remettre : ouvrir la route aux
    titulaires du lot ; laisser Sofia s'inscrire ; oublier l'âge du code ; prévenir le premier titulaire seul ;
    annoncer à toute l'ACP ; rendre le mandataire à tout copropriétaire ; rendre tout nom que la base laisse lire ;
    ne regarder que la désignation en cours ; ouvrir un accès par la désignation ; ouvrir aussi `personnes` par la
    désignation ; oublier la désignation parmi les gestes qui demandent une fiche en état.
- **Preuves** : `mandataire_jamais_soi_meme` ; mutant M-R-B3-2.
- **Note** : le vote et la tête se rejouent en séance en 4.5 et en 4.7. Le nom porté par l'appel se prouve en 5.6.
  Être désigné n'ouvre aucun accès, et un mandataire ne renonce pas dans le produit : les titulaires en désignent un
  autre. Inscrire un mandataire prend sa fiche, puis l'ACP, sans relire la session de qui agit : sa désignation ne
  laisse rien lire de plus, et rien n'est détruit. Décidé par délégation du PO, à confirmer par un juriste. Ce
  qu'une désignation retient se prouve en 3.13, et sa fin en 6.30.

### 2.6 : Inscrire les règles et les comptes de l'ACP
- **En tant que** syndic, **je veux** inscrire le ROI, les clés de répartition et les deux comptes de l'ACP, **afin
  que** le produit les applique.
- **Exigences** : FR-014, FR-046, SEC-005, SEC-009, SEC-018, SEC-019, SEC-027
- **Points d'API** : `POST /acps/{acp}/regles`, `GET /acps/{acp}/regles`
- **Après** : 2.2, 1.8, 3.3, 1.29
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : règles, clés, comptes ; nouveau compte et le jour où il servira ; début
  d'exercice figé.
- **Critère** : Étant donné un nouveau compte de roulement inscrit le 3 mars, quand on lit les règles, alors l'ancien
  sert jusqu'au 9 mars et le nouveau à partir du 10. Tous sont prévenus dès le 3.
- **Tests** :
  - `@happy` : période annuelle et deux clés, dont « ascenseur » sans les garages ; les deux premiers comptes, avec
    un document de la banque : ils servent tout de suite et sont annoncés.
  - `@negative` : clé sans aucun lot, ou lot inconnu (cas 4) ; IBAN invalide, même compte pour les deux fonds (cas
    4) ; compte sans document de la banque (cas 5) : à chaque fois, c'est refusé, et les règles et les comptes en
    vigueur ne changent pas.
  - `@edge` : règle remplacée en cours d'année, l'ancienne vaut pour les dates d'avant ; sixième jour, l'ancien
    compte, septième, le nouveau ; un second changement pendant l'attente repart pour sept jours ; clause de seconde
    assemblée à 25 % de présence, non appliquée, l'article 3.87 § 5 est affiché ; sans date au ROI, l'exercice
    commence le 1er janvier ; premier compte remplacé le lendemain, le nouveau sert au septième jour ; début
    d'exercice changé par de nouvelles règles, avant tout appel et toute charge, accepté ; clé changée seule, sans
    « comptes », et accès de Bruno fermé pendant qu'elle attend l'ACP : elle vaut.
  - `@security` : Karim ne change ni une clé, ni un compte ; une date d'effet passée ne raccourcit pas les sept
    jours ; changer le compte avec un code de plus de quinze minutes est refusé ; aucun compte n'entre sans son
    annonce ; compte inscrit, puis changé, un test chacun, et accès de Bruno fermé, à deux connexions, dans les deux
    ordres : la fermeture d'abord, 401 `non_connecte` et le compte ne change pas, le changement d'abord, il vaut ;
    la personne qui a inscrit chaque version d'un compte est gardée avec elle. Défauts à remettre : servir le
    nouveau compte à sa date d'effet ; garder une session d'une heure pour ce geste ; ne prendre que l'ACP ; se fier
    à la session lue avant les verrous ; garder l'auteur de la dernière version seule.
- **Preuves** : `sept_jours_depuis_l_inscription`, `borne_des_sept_jours`, `premier_compte_annonce_aussi` ; mutants
  M-SEC-019-1, M-SEC-019-2, M-SEC-019-3.
- **Note** : les sept jours sont décidés par délégation du PO. L'écran conseille de ne rien appeler pendant ces
  jours. Après le premier appel ou la première charge, le début de l'exercice ne change plus : cela se prouve en 5.3
  et en 5.6. Le compte d'un appel se prouve en 5.6, celui d'un virement en 5.5. Le seuil de mise en concurrence est
  en 2.13. Avec « comptes », le geste prend la fiche de qui agit, puis l'ACP, et relit la session. Sans « comptes »,
  il ne prend que l'ACP et ne la relit pas : il n'ouvre aucun accès et ne détruit rien. La liste rendue à la
  fermeture d'un accès est en 1.18.

### 2.13 : Inscrire le montant de mise en concurrence
- **En tant que** syndic, **je veux** inscrire le montant à partir duquel il faut plusieurs devis, **afin d'**être
  averti quand un contrat le dépasse.
- **Exigences** : FR-014, FR-046, SEC-009, SEC-027, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/regles`
- **Après** : 2.6, 1.35, 1.38
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/acp/:id/comptes` : le montant et la décision qui le fixe ; avertissement ; « décision à préciser » ;
  ligne sous le champ, « assemblée tenue hors de KoproGo ».
- **Critère** : Étant donné un montant sans décision citée, quand Bruno continue après l'avertissement, alors il
  s'inscrit, et Nadia lit « décision à préciser ».
- **Tests** :
  - `@happy` : montant fixé par une décision antérieure à KoproGo, avec son PV et le jour de l'assemblée, annoncé à
    tous ; montant sans décision, inscrit après avertissement.
  - `@negative` : décision d'une autre ACP (cas 4) ; PV sans le jour de l'assemblée, ou le jour sans PV (cas 4,
    `champ_invalide`) ; assemblée datée de demain (cas 4, `champ_invalide`, exemple « jour_a_venir » du contrat) ;
    montant inscrit par Nadia (cas 1) : c'est refusé, et les règles en vigueur ne changent pas.
  - `@edge` : montant avec sa décision, aucun avertissement ; décision d'une assemblée tenue hors de KoproGo après
    l'inscription de l'ACP (exemple « seuil_vote_hors_de_koprogo » du contrat) : une ligne sous le champ, aucun
    avertissement, la marque et l'annonce à tous ; la veille de l'inscription, ni ligne, ni marque ; règles sans
    aucun montant, aucun avertissement ; assemblée d'aujourd'hui, heure de Bruxelles : acceptée.
  - `@security` : la marque vient de la date comparée par le serveur, jamais de l'écran : envoyée par l'écran, elle
    n'est pas gardée ; la marque, le jour et le PV se lisent par tous ; sans l'annonce, le montant n'est pas
    inscrit ; montant sans décision : au premier envoi, 409 `avertissement_a_lire` (exemple « seuil » du contrat) et
    rien n'est écrit ; au second, avec l'empreinte, le montant et sa trace s'écrivent ensemble ; le montant change
    entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : croire une marque
    envoyée ; écrire l'annonce après la transaction ; écrire dès le premier envoi ; croire une empreinte sans tout
    relire ; taire la marque dans l'annonce.
- **Preuves** : `jour_d_assemblee_juge_par_le_serveur` (part du montant)
- **Note** : décidé par délégation du PO, à part de 2.6, déjà pleine. Le montant ne sert qu'à avertir, en 5.2. Une
  décision prise dans KoproGo se cite de même, et se prouve en 5.2.

### 2.7 : Donner la liste des participants
- **En tant que** copropriétaire, **je veux** la liste des autres copropriétaires, **afin de** les joindre.
- **Exigences** : FR-015, SEC-015
- **Points d'API** : `POST /acps/{acp}/participants/demandes`
- **Après** : 2.4
- **Couches** : toutes · **Taille** : S
- **Écran** : `/acp/:id/lots` : avant la demande : « Votre demande sera inscrite. Les personnes de la liste la
  verront. » ; puis la liste.
- **Critère** : Quand Nadia demande la liste, alors elle reçoit noms, adresses, quotités et lots, et sa demande
  est inscrite.
- **Tests** :
  - `@happy` : demande de Nadia ; demande de Bruno, syndic.
  - `@negative` : demande d'un ancien copropriétaire : c'est refusé (cas 1), aucun nom ne sort et aucune demande
    n'est inscrite.
  - `@edge` : ACP sans syndic, la liste reste disponible.
  - `@security` : ni courriel, ni téléphone ; Karim, Paul sous son titre de conseil et Sofia ne l'obtiennent pas ; elle
    ne se lit jamais sans demande inscrite. Défaut à remettre : rendre la liste avant d'inscrire la demande, puis
    faire échouer l'inscription.
- **Note** : la liste pour le notaire vient en 6.5.

### 2.8 : Reprendre une ACP déjà en vie
- **En tant que** syndic, **je veux** inscrire la situation de départ, **afin de** ne pas attendre un dossier
  parfait.
- **Exigences** : FR-016, SEC-003, SEC-029
- **Points d'API** : `POST /acps/{acp}/reprise`
- **Après** : 2.4, 1.6, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : reprise en étapes, un champ par lot, les deux côtés et leur écart, ce qui
  manque ; « sans pièce » à côté des charges ; reprise à zéro ; aucune reprise encore.
- **Critère** : Étant donné 14 975,00 € en banque et 25,00 € dus par Nadia, quand Bruno valide 3 000,00 € de
  roulement, tous permanents, et 12 000,00 € de réserve, alors la reprise est figée, car les deux côtés font
  15 000,00 €.
- **Tests** :
  - `@happy` : reprise des Tilleuls au 1er janvier 2027, avec ses pièces, sans aucune dette, et les 12 000,00 € de
    charges ordinaires de 2026 ; autre cas, reprise au 1er juillet 2027, 3 400,00 € de roulement, dont 3 000,00 €
    permanents, et les charges ordinaires de 2027 d'avant la reprise en plus de celles de 2026 ; les 12 000,00 € de
    2026 sans pièce, inscrits après avertissement : marqués « sans pièce », ils servent de base à la réserve
    minimum, et aucun solde ne change.
  - `@negative` : date à venir ; réserve de 11 999,99 € : l'écart d'un centime est montré ; roulement permanent
    absent ou négatif ; deux lignes de charges ordinaires pour le même exercice : à chaque fois, c'est refusé (cas
    4) et aucune reprise n'est inscrite.
  - `@edge` : mandat de Bruno déjà échu, la reprise lui est refusée (cas 1, `titre_insuffisant`, exemple
    « mandat_echu » de la route `reprise`) et attend un syndic en fonction ; PV de 2023 introuvable, ou charges de
    2026 absentes : listés comme manquants, et la reprise passe, sans avertissement ; roulement du jour de 2 800,00
    € pour 3 000,00 € permanents, accepté ; ACP neuve, reprise à zéro, acceptée ; une autre somme de 200,00 € due
    par un tiers entre dans l'égalité.
  - `@security` : Sofia ne fait pas la reprise et n'en voit rien ; sans syndic, personne ne la fait ; ni Karim, ni
    un délégué ; charges ordinaires de 2026 sans pièce : au premier envoi, 409 `avertissement_a_lire` (exemple
    « reprise » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la reprise et sa trace s'écrivent
    ensemble ; le montant des charges change entre les deux envois : l'avertissement revient (règle commune : 1.35).
    Défauts à remettre : traiter le mandat échu comme un mandat en cours pour cette route ; écrire dès le premier
    envoi ; croire une empreinte sans tout relire.
- **Note** : la saisie d'un grand nombre de lots attend la 0.2.0. L'écran dit deux limites avant la validation : le
  roulement permanent ne s'augmente pas en 0.1.0, et mieux vaut faire la reprise une fois facturés les travaux déjà
  appelés. Les deux montants du roulement, les charges d'avant et ces limites sont décidés par délégation du PO. Ils
  sont à confirmer par un comptable, comme l'égalité. Tant qu'aucune reprise n'est inscrite, aucun transfert ne se
  confirme (6.16) et aucun exercice ne se clôt (5.9). Sa date n'est jamais après celle d'un appel, d'une charge ou
  d'un paiement déjà inscrit : cela se prouve en 5.7. Les comptes s'ouvrent sur ces montants en 5.1. Les charges
  d'avant fixent la réserve minimum en 5.16. Ce que la première clôture rend ou réclame se prouve en 5.17. Chacun
  voit son solde de départ en 5.10.

### 2.9 : Reprendre les dettes et corriger la reprise
- **En tant que** syndic, **je veux** inscrire ce que l'ACP doit, créancier par créancier, et corriger une erreur,
  **afin que** chaque dette puisse ensuite se payer.
- **Exigences** : FR-016, SEC-007, SEC-015
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/reprise`
- **Après** : 2.8
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : créanciers ligne par ligne ; les deux reprises, l'ancienne et la bonne ; reprise
  figée.
- **Critère** : Étant donné 300,00 € dus au chauffagiste et 300,00 € de plus en banque, quand Bruno valide, alors les deux
  côtés font 15 300,00 € et la dette a sa ligne, sa facture et son identifiant.
- **Tests** :
  - `@happy` : reprise avec deux créanciers ; puis un solde corrigé par une nouvelle reprise, les deux restent
    lisibles.
  - `@negative` : dettes sans ligne ; somme des lignes fausse d'un centime ; ligne sans facture : à chaque fois,
    c'est refusé (cas 4) et la reprise en vigueur ne change pas.
  - `@edge` : la même reprise corrigée deux fois en même temps, une seule réussit ; corriger une reprise déjà
    remplacée est refusé (cas 4).
  - `@security` : une reprise validée ne se modifie pas en base ; l'IBAN d'un créancier ne sort ni dans une erreur, ni
    dans un journal. Défaut à remettre : laisser l'erreur de la base citer la ligne refusée.
- **Note** : une ligne par créancier est décidée par délégation du PO, à confirmer par un comptable. La reprise ne
  se corrige plus dès qu'un exercice est clos ou qu'un transfert est confirmé : décidé par délégation du PO, à
  confirmer par un comptable. Ces gestes n'existent pas encore : les refus se prouvent en 5.17 pour la clôture
  (exemple « exercice_clos » du contrat) et en 6.16 pour le transfert (exemple « vente_confirmee »). Une correction
  des premiers titulaires ne la fige pas (6.20). La correction qui garde les dettes déjà payées se prouve en 5.5. La
  lecture par Nadia, sans l'IBAN du créancier, se prouve en 5.10.
