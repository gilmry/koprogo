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
- **Écran** : `/connexion`, puis `/moi` : formulaire, refus au message unique, attente après trop d'essais, session
  finie.
- **Critère** : Étant donné Sofia, créée par la commande du serveur et déjà activée (1.12), quand elle se connecte,
  alors elle voit qu'elle administre et qu'elle n'a aucun titre.
- **Tests** :
  - `@happy` : connexion, lecture de ses titres, déconnexion.
  - `@negative` : mauvais mot de passe, courriel inconnu : la connexion est refusée (cas 5) et aucune session ne
    s'ouvre, avec un seul message, qui invite à vérifier le courriel, le mot de passe et, si on en a un, le code.
  - `@edge` : aucun titre en cours, la personne ne voit que ses propres données ; session ouverte depuis douze
    heures, même utilisée sans arrêt, refusée : il faut se reconnecter.
  - `@security` : même réponse et même durée pour un courriel inconnu ; essais ralentis par compte et par origine ;
    session révoquée inutilisable ; demande venue d'un autre site refusée (403 `origine_refusee`), et l'écran ne
    garde aucune adresse de retour reçue ; aucun compte par défaut. Défauts à remettre : répartir les essais entre
    deux adresses ; garder l'ancienne session après la déconnexion ; ne plus vérifier l'origine ; repousser la fin
    de la session à chaque appel.
- **Preuves** : `ralenti_par_origine`, `ralenti_par_compte`, `douze_heures_quoi_qu_il_arrive`,
  `identifiant_neuf_a_la_connexion`, `session_gardee_en_empreinte`, `connexion_inconnue_calcule_aussi`,
  `origine_verifiee`, `cookie_strict`, `mot_de_passe_bien_garde` ; mutants M-SEC-004-3, M-SEC-004-4, M-SEC-005-2,
  M-SEC-005-3, M-SEC-005-4, M-SEC-006-2, M-SEC-016-1, M-SEC-016-2, M-SEC-016-3, M-SEC-016-4, M-FR-003-5.
- **Note** : le choix entre deux titres se prouve en 1.8, dès qu'un titre existe. Les échecs de suite qui demandent
  un nouveau lien, quatre-vingt-dix ou cent, se prouvent en 1.4 et en 1.34. L'en-tête d'adresse cru d'une seule
  entrée déclarée est prouvé en 0.7. Se connecter sans second facteur reste permis : le refus
  `second_facteur_requis` se prouve sur les gestes, en 1.2 et en 1.5.

### 1.2 : Activer le second facteur
- **En tant que** syndic, **je veux** un second facteur, **afin qu'**un mot de passe volé ne suffise pas.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-018
- **Points d'API** : `POST /moi/second-facteur`
- **Après** : 1.1
- **Couches** : toutes · **Taille** : M
- **Écran** : `/moi` : secret, code, codes de secours montrés une seule fois ; refus d'un code trop ancien, qui
  renvoie à `/connexion`.
- **Critère** : Étant donné Sofia sans second facteur, quand elle prépare le sien puis donne un code, alors il
  devient actif et ses codes de secours s'affichent une seule fois.
- **Tests** :
  - `@happy` : secret, code, activation, codes de secours, puis connexion avec un code.
  - `@negative` : code faux, code périmé, code absent : c'est refusé (cas 5), avec le même message qu'en 1.1, et
    aucune session ne s'ouvre.
  - `@edge` : secret redemandé, l'ancien ne marche plus ; code de secours utilisé deux fois, le second essai est
    refusé ; code de la période d'avant accepté, celui d'encore avant refusé ; avec un code de quatorze minutes, on
    remplace son second facteur ; de seize minutes, c'est refusé (`code_recent_requis`), puis accepté après une
    nouvelle connexion.
  - `@security` : code rejoué refusé ; remplacer un facteur actif sans l'avoir passé, ou avec un code de plus de
    quinze minutes, est refusé ; activer ferme les autres sessions. Défauts à remettre : accepter un code deux
    fois ; remplacer le facteur avec une session d'une heure.
- **Preuves** : `code_sert_une_fois`, `decalage_du_code`, `quinze_minutes`, `second_facteur_exige_par_le_titre`,
  `remplacer_exige_l_ancien` ; mutants M-SEC-004-1, M-SEC-004-5, M-SEC-018-2, M-SEC-018-3, M-SEC-018-5.
- **Note** : deux refus naissent ici, et chaque route s'en sert ensuite. `second_facteur_requis` : pour
  l'administratrice, le syndic et tout titre qui valide, paie ou appelle. `code_recent_requis` : pour un geste
  sensible, après quinze minutes. Sans second facteur, on redonne son mot de passe. Les gestes sensibles sont ceux
  de FR-003, l'effacement de ses données et le remplacement d'un litige compris : chaque story concernée le prouve
  pour sa route. Deux refus 429 ne se confondent pas : `trop_d_essais`, pour trop de codes faux, est prouvé ici ;
  `trop_de_demandes` l'est en 1.8. Téléphone et codes de secours perdus : aucune route ne rend l'accès, seule la
  commande du serveur le fait (1.13). Le même code envoyé deux fois ensemble se prouve en 1.30.

### 1.3 : Inscrire une personne
- **En tant qu'**administratrice, **je veux** inscrire une personne une seule fois, **afin qu'**elle retrouve
  toutes ses ACP avec un compte.
- **Exigences** : FR-002, SEC-005, SEC-006, SEC-014, SEC-018, SEC-020, SEC-022
- **Points d'API** : `POST /personnes`, `GET /personnes`
- **Après** : 1.2, 0.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : chercher une personne, l'inscrire ; fiche existante proposée ; commune entre
  homonymes, et vérification avec le syndic si elle est la même ; courriel à confirmer jusqu'au jour dit, pas de
  courriel ; courriel déjà pris, chercher la fiche ou inscrire sans courriel.
- **Critère** : Quand Sofia inscrit Claire, alors Claire reçoit un lien à usage unique, valable sept jours, et
  choisit un mot de passe de quinze caractères au moins. D'ici là, son courriel est « à confirmer ».
- **Tests** :
  - `@happy` : un humain, puis une société ; Claire ouvre son lien et pose son mot de passe, par la route de 1.12 :
    son compte est ouvert et son courriel confirmé ; deux personnes du même nom, Sofia lit la commune de chacune et
    choisit la bonne fiche.
  - `@negative` : courriel mal formé ; un syndic sans courriel ; courriel d'une autre fiche, confirmé ou encore à
    confirmer : c'est refusé (cas 4), aucune fiche ne naît et aucun lien ne part ; pour un courriel déjà pris, le
    refus propose de chercher la fiche existante ou d'inscrire sans courriel.
  - `@edge` : personne déjà inscrite, sa fiche est proposée et aucune seconde n'est créée ; Omar, sans courriel, est
    inscrit sans compte et recevra tout sur papier ; lien expiré ou déjà utilisé, refusé, et Claire en demande un
    nouveau ; courriel jamais confirmé, présent au quatre-vingt-dixième jour, effacé au quatre-vingt-onzième avec
    son empreinte : la fiche reste, et ce courriel redevient libre ; inscrire une personne avec un code de plus de
    quinze minutes, accepté ; une seule personne trouvée, la commune est absente ; chercher `%`, puis `_`, ne trouve
    que les noms qui les contiennent ; même nom et même commune, l'écran dit de vérifier avec le syndic, sur la
    pièce, hors de l'écran, et rien de plus n'est montré ; courriel à confirmer, le jour où il s'effacera est rendu.
  - `@security` : Sofia sans second facteur est refusée (`second_facteur_requis`) ; inscrire de nouveau Claire avec
    un autre courriel ne change pas sa fiche ; Bruno, qui n'est pas administrateur, envoie un courriel connu, puis
    un inconnu : le même refus (`titre_insuffisant`) ; la réponse à un lien refusé ne dit pas si le courriel est
    connu ; Bruno ne cherche personne, et chaque recherche est tracée ; la recherche dit si un courriel est à
    confirmer, sans le montrer ; Sofia, comme administratrice, lit la commune entre homonymes seulement, sans rue,
    code postal, courriel, téléphone ni date de naissance, et aucun autre titre ne la reçoit ; le refus d'un
    courriel déjà pris ne nomme personne ; la session de Sofia se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit ; l'adresse d'une fiche effacée, donnée d'essai, à corriger : c'est refusé,
    « fiche_effacee », et rien ne change. Défauts à remettre : traiter « pas de second facteur » comme « second
    facteur passé » ; vérifier le courriel avant le titre ; écrire le nouveau courriel dans la fiche existante ;
    arrêter le travail qui efface ; rendre la commune à chaque recherche ; se fier à la session lue avant les
    verrous ; ne pas demander si la fiche peut encore servir.
- **Preuves** : `titre_avant_courriel`, `joker_pris_comme_une_lettre` ; mutants M-SEC-006-4, M-SEC-022-5.
- **Note** : décidé par délégation du PO. Que Sofia voie qu'un courriel est à confirmer, oui ou non, et la commune
  entre homonymes, est gardé par le PO le 2026-12-26. Dire qu'un courriel est déjà pris n'est permis qu'ici, à
  l'administratrice. Corriger une fiche se fait par la même route : le courriel en 1.16, l'adresse en 1.20. Limite
  de la 0.1.0 : un courriel ne sert qu'à une personne. Une seule fonction du domaine, née ici, dit si une fiche peut
  encore servir. Chaque geste qui vise une personne l'appelle, et 3.9 en tient la liste. Montrer les homonymes avant
  d'inscrire est en 1.37. Un geste et l'accès fermé de qui agit, envoyés ensemble, se jouent en 1.29.

### 1.4 : Retrouver son accès
- **En tant que** syndic bénévole, **je veux** un nouveau lien quand j'ai oublié mon mot de passe, **afin de**
  ne pas attendre l'administratrice.
- **Exigences** : FR-003, FR-002, SEC-004, SEC-005, SEC-006, SEC-017, SEC-018
- **Points d'API** : aucun nouveau, `POST /activation` avec un courriel seul, puis avec l'usage
  `mot_de_passe_oublie`
- **Après** : 1.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/connexion` : lien demandé, et la même phrase pour tous : « Si ce courriel peut servir, un lien
  part. » ; lien qui ne s'ouvre pas, ou plus ; nouveau mot de passe, trop court ou trop connu.
- **Critère** : Étant donné Bruno qui a oublié son mot de passe, quand il donne son courriel, alors il reçoit
  un lien valable une heure, et ses anciennes sessions se ferment au changement.
- **Tests** :
  - `@happy` : demande, lien, nouveau mot de passe, connexion avec le code.
  - `@negative` : lien expiré, déjà utilisé ou inconnu, le même refus (`champ_invalide`, exemple
    « lien_inutilisable » du contrat) ; nouveau mot de passe de quatorze caractères (exemple
    « mot_de_passe_trop_court »), ou trop connu (exemple « mot_de_passe_trop_connu ») : à chaque fois, c'est refusé
    (cas 5) et l'ancien mot de passe sert encore.
  - `@edge` : deux demandes de suite, le nouveau lien annule le précédent, qui est refusé ; lien de premier accès
    redemandé au quatre-vingtième jour, le courriel à confirmer s'efface quand même au quatre-vingt-onzième ; ce
    courriel effacé, aucun lien ne part et la réponse reste la même ; quatre-vingt-neuf échecs de suite, le bon mot
    de passe passe encore, ralenti ; au quatre-vingt-dixième, il ne suffit plus, et un nouveau lien rend l'accès.
  - `@security` : même réponse et même durée pour un courriel inconnu ; cinq demandes en quinze minutes pour un
    courriel inscrit, puis pour un inconnu : la sixième reçoit le même 429 `trop_d_essais`, rien n'est gardé, et
    quinze minutes après la première, une demande reçoit 202 ; trente demandes d'une même origine, pour trente
    courriels, la suivante reçoit 429, et une autre origine 202 ; la session ouverte par le lien n'a pas passé le
    second facteur, qui reste exigé : agir comme syndic ou le remplacer est refusé ; lien déjà utilisé et mot de
    passe trop court ensemble, le refus parle du lien seul. Défauts à remettre : envoyer le courriel avant de
    répondre ; lever le second facteur avec le lien ; garder les anciennes sessions ; ne plus compter les échecs ;
    compter les quatre-vingt-dix jours depuis le dernier lien envoyé ; juger le mot de passe avant le lien ; ne
    compter que les courriels inscrits ; compter après avoir gardé la demande ; compter les refus ; ne compter que
    par courriel.
- **Preuves** : `dernier_echec_ailleurs`, `autres_sessions_fermees`, `oubli_repond_avant_de_chercher`,
  `nouveau_lien_garde_le_second_facteur`, `mot_de_passe_connu_refuse` ; mutants M-SEC-004-2, M-SEC-005-1,
  M-SEC-006-1, M-SEC-018-4, M-FR-003-4.
- **Note** : Les deux limites sont décidées par délégation du PO, et à revoir à la première mesure. La demande
  gardée, puis reprise après une panne, est en 1.31. Les dix échecs gardés aux appareils reconnus, et la borne de
  cent, sont en 1.34. Un lien et un autre geste envoyés ensemble se prouvent en 1.30.

### 1.5 : Inscrire une ACP
- **En tant qu'**administratrice, **je veux** inscrire une ACP sur pièce, **afin qu'**elle existe avant toute
  autre donnée.
- **Exigences** : FR-001, SEC-012, SEC-018
- **Points d'API** : `POST /acps`, `GET /acps`
- **Après** : 1.2, 0.5
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : inscrire une ACP avec sa pièce ; envoi en cours ; numéro déjà inscrit ; preuve pas
  jointe, une ligne sous le champ ; liste vide, puis une ACP sans syndic.
- **Critère** : Étant donné les statuts transcrits, quand Sofia inscrit « Les Tilleuls », alors l'ACP existe,
  sans syndic, et sa première pièce est la preuve de transcription.
- **Tests** :
  - `@happy` : inscription complète ; le fichier joint devient la première pièce, commune ; la liste des ACP et la
    réponse portent le nom légal et le numéro d'entreprise.
  - `@negative` : numéro d'entreprise invalide (cas 4), statuts sans date de transcription (cas 4) ; pièce de 20 000
    001 octets (cas 5) : à chaque fois, c'est refusé et aucune ACP n'est inscrite.
  - `@edge` : même numéro inscrit deux fois en même temps, une seule ACP créée ; pièce de 20 000 000 octets,
    acceptée ; stockage injoignable, ni ACP ni pièce ; sans la preuve de transcription : l'ACP est inscrite, marquée
    « preuve à joindre », sans avertissement, et la marque part quand le fichier est déposé.
  - `@security` : une personne non administratrice est refusée (`titre_insuffisant`) ; Sofia, connectée sans second
    facteur, l'est aussi (`second_facteur_requis`), et le refus demande son code ; une page HTML nommée `.pdf` est
    refusée. Défauts à remettre : traiter « pas de second facteur » comme « second facteur passé » ; croire
    l'extension du fichier ; refuser l'ACP sans preuve ; taire « preuve à joindre ».
- **Note** : la liste porte `confirmations_en_attente`, montré à la seule administratrice. Il vaut zéro ici et se
  prouve en 1.6. Cette story finit aussi la preuve de FR-050 : la première administratrice, née en 1.12, inscrit Les
  Tilleuls et n'y a aucun titre. Corriger une inscription est en 1.28.

### 1.6 : Inscrire et confirmer un titre
- **En tant qu'**administratrice, **je veux** inscrire un titre sur pièce, **afin que** la personne agisse pour
  cette ACP, et pour elle seule.
- **Exigences** : FR-004, SEC-001, SEC-003, SEC-005, SEC-006, SEC-009, SEC-014, SEC-018, SEC-020, SEC-029
- **Points d'API** : `POST /acps/{acp}/titres`, `GET /acps/{acp}/titres`
- **Après** : 1.5, 1.3, 1.15, 3.1
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` et `/acp/:id/titres` : titre à confirmer et depuis quand, sa pièce, la confirmation,
  chaque refus avec son article ; mandat voté pour plus de trois ans : la durée votée et la fin du pouvoir, avant la
  confirmation.
- **Critère** : Étant donné un titre de syndic préparé pour Bruno, quand Sofia lit le PV signé puis le confirme,
  alors le mandat commence à sa date. Avant cela, Bruno ne peut rien.
- **Tests** :
  - `@happy` : syndic, membre du conseil, commissaire, comptable externe ; syndic provisoire sur jugement, avec sa
    mission ; titre préparé, montré avec sa date de préparation, compté dans la liste des ACP, puis confirmé.
  - `@negative` : pièce absente (cas 1) ; un seul point qui nomme deux membres du conseil (cas 4) ; confirmation
    avec d'autres dates ou d'autres pouvoirs que ceux préparés (cas 4) : à chaque fois, c'est refusé, aucun titre ne
    naît, et un titre préparé reste à confirmer.
  - `@edge` : trois ans jour pour jour, sans avertissement, un jour de plus, avec ; mandat de Bruno jusqu'au 31 mars
    2028 : celui de Claire refusé le 31 mars, accepté le 1er avril ; deux syndics titulaires à la même date, le
    second est refusé ; syndic nommé par le ROI, son titre cesse à la première assemblée ; conseil et commissaire,
    leur titre cesse à l'assemblée ordinaire suivante, sauf nouvelle élection ; Claire, syndic, n'a pas encore
    utilisé son lien : son titre est inscrit, elle ne peut rien faire ; titre inscrit avec un code de quatorze
    minutes, accepté ; deux titres de syndic inscrits en même temps, à deux connexions : l'un passe, l'autre est
    refusé.
  - `@security` : sans titre, seule l'administratrice passe, les autres reçoivent la réponse d'une ACP inconnue ; un
    titre au nom de Sofia, à l'inscription, puis à la confirmation : deux cas, refusés (`titre_insuffisant`, exemple
    « titre_pour_soi » du contrat), et Rosa, ajoutée en 1.15, y arrive ; elle lit la seule pièce à confirmer, et
    plus après la confirmation ; inscrire ou confirmer avec un code de plus de quinze minutes est refusé
    (`code_recent_requis`), et rien ne change ; un titre préparé avec un autre courriel ne change pas une fiche
    existante ; Claire, syndic, inscrite au conseil ou comme commissaire : le titre naît après avertissement et
    n'ouvre rien de plus que lui ; la session de Sofia se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit, à l'inscription, puis à la confirmation ; titre pour une fiche effacée,
    donnée d'essai, à l'inscription, puis à la confirmation d'un titre préparé avant : c'est refusé,
    « fiche_effacee », et rien ne change ; mandat voté pour quatre ans le 12 avril 2028 : au premier envoi, 409
    `avertissement_a_lire` et rien n'est écrit ; au second, avec l'empreinte, le titre et sa trace s'écrivent
    ensemble ; la durée votée change entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts
    à remettre : ne vérifier qu'à l'inscription ; compter un titre préparé comme inscrit ; oublier l'âge du code sur
    cette route seule ; laisser la pièce lisible après la confirmation ; écrire dans la fiche les coordonnées
    préparées ; prendre le verrou après avoir lu les titres ; se fier à la session lue avant les verrous ; ne
    regarder la fiche qu'à la préparation ; inscrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `quatorze_gestes_code_recent`, `titre_prepare_ne_touche_pas_la_fiche`,
  `coordonnees_lues_par_une_seule`, `effacees_a_la_confirmation`, `aucun_titre_pour_soi`,
  `trois_ans_jour_pour_jour`, `un_seul_syndic_a_la_fois` ; mutants M-SEC-018-1, M-SEC-020-1, M-SEC-020-3,
  M-SEC-020-4, M-SEC-014-1, M-R-M1-1, M-R-M4-1.
- **Note** : le titre préparé vient ici des données d'essai. Il naît vraiment d'une délégation en 1.9 et d'un PV en
  4.9. Le clore est en 1.24, la fin d'un titre de syndic en 1.40 et 1.41, celle d'un syndic nommé par un juge en
  1.40, et qui prépare un titre ne le confirme pas (1.23). L'annonce aux copropriétaires, et celle d'un titre qui
  attend depuis deux jours, viennent en 3.3. Un mandat échu ne permet plus rien : la remise du dossier, seule
  exception, est en 6.8, et tous les gestes se rejouent en 6.1. 1.6 et 1.35 se livrent ensemble : 1.35 apporte
  l'avertissement. Ce qu'on déclare de l'assemblée est en 1.36. Un titre préparé se confirme tel quel, ou pas du
  tout. Le titre garde la durée votée, et le pouvoir s'arrête à trois ans (PO, 2026-12-27) : la fin du pouvoir se
  prouve en 6.1. Un syndic élu « sans quorum » ou « selon le PV » est en 4.17 et 4.18. Le titre d'une société est en
  1.33. Le titre prend la fiche, puis l'ACP. Envoyés ensemble, titre et courriel changé ou retiré se prouvent en
  1.26, titre et accès fermé en 1.29, titre et effacement en 3.10.

### 1.24 : Clore un titre
- **En tant qu'**administratrice, **je veux** clore un titre, même mal saisi, **afin que** l'ACP n'ait que des
  titres justes.
- **Exigences** : FR-004, FR-003, SEC-003, SEC-005, SEC-009, SEC-014, SEC-018
- **Points d'API** : `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` et `/acp/:id/titres` : clore, avec le motif ; titre clos et titre corrigé côte à
  côte ; refus d'un code trop ancien.
- **Critère** : Étant donné le titre de Paul, au conseil, inscrit avec une date fausse, quand Sofia le clôt seule
  pour « erreur de saisie », puis inscrit le bon, alors un seul titre est en cours et les deux se lisent.
- **Tests** :
  - `@happy` : titre clos à sa date, avec son motif ; titre de Paul clos pour « erreur de saisie », puis inscrit
    avec la bonne date.
  - `@negative` : motif inconnu (cas 4) ; titre déjà clos (cas 4) ; Paul demande la clôture du titre d'Omar (cas
    1) ; titre de syndic clos en un seul geste par Sofia (cas 5, `titre_insuffisant`, exemple
    « titre_par_une_seule_personne » du contrat) : à chaque fois, c'est refusé et aucun titre ne change.
  - `@edge` : titre de Karim clos pour « erreur de saisie », ce qu'il a déjà encodé reste ; code de quatorze
    minutes, accepté ; deux clôtures en même temps, une seule passe ; clôture et nouveau titre envoyés ensemble, à
    deux connexions : l'un après l'autre.
  - `@security` : avec un code de plus de quinze minutes, c'est refusé (`code_recent_requis`) et rien ne change ; le
    titre clos, le geste suivant de cette personne est refusé, même dans une session ouverte ; la session de Sofia
    se ferme pendant que la clôture attend un verrou : 401 `non_connecte`, et le titre reste. Défauts à remettre :
    oublier l'âge du code sur cette route ; annuler les actes faits sous ce titre ; garder l'état du titre en
    mémoire ; lire les titres avant de prendre le verrou ; ne prendre que l'ACP ; se fier à la session lue avant les
    verrous ; prendre la nature du titre dans la demande, et non en base.
- **Note** : décidé par délégation du PO. Cette story clôt les titres autres que syndic : conseil, commissaire,
  comptable externe. Une administratrice le fait seule, en un geste. La fin d'un titre de syndic avant son terme se
  prépare en 1.40 et se confirme en 1.41, à deux. Retirer une délégation est en 1.9. Le constat et la clôture d'un
  titre envoyés ensemble se prouvent en 6.10. Clore un titre prend la fiche de qui agit, puis l'ACP, car une clôture
  peut rendre un accès à quelqu'un d'autre. La clôture envoyée avec la fermeture d'un accès se prouve en 1.29, et la
  lecture de qui présidait en 6.3.

### 1.23 : Faire confirmer un titre par une autre
- **En tant que** copropriétaire, **je veux** que la personne qui prépare un titre ne le confirme pas, **afin que**
  deux personnes l'aient regardé.
- **Exigences** : FR-004, SEC-005, SEC-009, SEC-014, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres`
- **Après** : 1.6, 1.15, 1.24, 1.33, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : titre que cette administratrice a préparé, avec le refus et ce qu'il faut faire :
  une autre le confirme.
- **Critère** : Étant donné Sofia, qui a déposé un PV antérieur après le premier titre de syndic, quand elle inscrit
  le conseiller qu'il nomme, alors c'est refusé, et Rosa l'inscrit.
- **Tests** :
  - `@happy` : Sofia, seule, inscrit d'un même PV antérieur le conseil, le commissaire et le comptable, puis le
    premier syndic ; Sofia, seule, inscrit un syndic sur un jugement qu'elle a déposé ; Rosa inscrit un titre que
    Sofia a préparé.
  - `@negative` : après le premier titre de syndic, Sofia inscrit ou confirme un titre né d'un PV antérieur ou du
    ROI qu'elle a déposé : c'est refusé (cas 5, `titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne »
    du contrat), et rien ne change.
  - `@edge` : premier titre de syndic provisoire, ou clos depuis : la même règle vaut ; ce titre encore à
    confirmer : la règle d'avant vaut ; jugement déposé par Sofia après ce titre, accepté.
  - `@security` : Sofia inscrit le titre sans citer celui qui est préparé, avec la même pièce : même refus ; elle a
    préparé sous un autre titre, clos depuis : même refus ; la pièce est un jugement, et le titre est au nom de
    Sofia ou la nomme représentante d'une société : elle ne l'inscrit pas et ne le confirme pas (exemple
    « titre_pour_soi »), et Rosa y arrive ; la session de Rosa se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit ; titre préparé, puis fiche effacée, donnée d'essai, avant la confirmation
    de Rosa : c'est refusé, « fiche_effacee », et rien ne change ; Rosa confirme le titre que Sofia a préparé, voté
    pour quatre ans : au premier envoi, 409 `avertissement_a_lire` (exemple « titre_de_syndic » du contrat) et rien
    n'est écrit ; au second, avec l'empreinte, le titre et sa trace s'écrivent ensemble ; un second fait s'ajoute,
    Claire entre au conseil, entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : chercher par le titre cité seul ; comparer les titres, et non les personnes ; étendre la règle au
    jugement ; laisser l'exception du PV antérieur sans fin ; lire le titre en cours seul ; faire exception à
    « aucun titre pour soi » pour un jugement ; se fier à la session lue avant les verrous ; répondre `etat_change`
    pour une fiche effacée ; avertir à la préparation seule ; inscrire au premier envoi de la confirmation.
- **Preuves** : `exception_du_pv_anterieur_finie` ; mutant M-R-T10-1.
- **Note** : décidé par délégation du PO, puis gardé par le PO le 2026-12-26. Le titre préparé vient ici des données
  d'essai. Huit gestes préparent un titre, et chacun se prouve là où il naît : la délégation en 1.9, la requête en
  4.3, l'ouverture et la présence en 4.5, le vote en 4.7, le PV produit, signé ou déposé en 4.9. L'auteur gardé est
  une personne, jamais un titre. La fin d'un titre de syndic suit la même règle, en 1.40 et 1.41.

### 1.7 : Tenir les preuves du mandat
- **En tant que** copropriétaire, **je veux** voir si le syndic est assuré et déclaré, **afin de** réagir s'il
  ne l'est pas.
- **Exigences** : FR-004
- **Points d'API** : `PUT /acps/{acp}/preuves-du-syndic`
- **Après** : 1.6, 1.8
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id` et `/titres` : preuves présentes et manquantes, écart avec la BCE, vu par tous.
- **Critère** : Étant donné Claire syndic et la BCE qui nomme encore Bruno, quand Nadia ouvre l'ACP, alors elle
  voit l'écart, jusqu'à la preuve de la correction.
- **Tests** :
  - `@happy` : Claire ajoute déclaration à la BCE, assurance et agréation, une par une, et plus rien ne
    manque ; dans une autre ACP, Sofia inscrit la déclaration.
  - `@negative` : envoi sans aucune preuve ; déclaration ou assurance sans sa pièce : c'est refusé (cas 4) et les
    preuves déjà inscrites ne changent pas.
  - `@edge` : ACP sans syndic alors que la BCE en nomme un, l'écart est affiché à tous ; mandat gratuit, mêmes
    preuves, sauf l'agréation, qui n'est pas demandée ; une preuve envoyée seule ne change pas les autres ; même
    numéro d'entreprise, aucun écart, même si le nom s'écrit autrement ; sans numéro, le nom décide ; titre pris le
    1er avril 2028, extrait à afficher au plus tard le 9 : à temps ce jour-là, en retard le 10, et l'écran le dit au
    syndic.
  - `@security` : une preuve manquante n'empêche pas d'agir, mais personne ne peut masquer le signalement ; Nadia
    et Karim n'inscrivent aucune preuve. Défaut à remettre : croire un `conforme_au_titre` envoyé par l'écran.
- **Note** : l'extrait à afficher est prêt dès l'inscription du titre, avec son échéance.

### 1.8 : Entrer dans une ACP
- **En tant que** titulaire d'un titre, **je veux** ouvrir mon ACP, **afin de** remplir mon rôle sans rien voir
  des autres.
- **Exigences** : FR-005, FR-003, SEC-001, SEC-002, SEC-003, SEC-017
- **Points d'API** : `GET /acps/{acp}`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : L
- **Écran** : `/moi`, puis `/acp/:id` : choisir un titre parmi deux ; accueil de chaque rôle ; ACP introuvable ;
  titre fini pendant la session ; trop de demandes.
- **Critère** : Étant donné Claire, syndic des Tilleuls seulement, quand elle demande Le Parc, alors la
  réponse est la même que pour une ACP qui n'existe pas.
- **Tests** :
  - `@happy` : lecture avec un titre en cours, avec `mandat_fin` ; Bruno, copropriétaire puis syndic, n'y lit pas
    les mêmes `droits`.
  - `@negative` : titre à venir, titre clos, titre à confirmer : l'entrée est refusée (cas 1), rien de l'ACP ne se
    lit et rien ne change.
  - `@edge` : titre qui se termine pendant la session, le geste suivant est refusé ; deux titres, on agit sous un
    seul à la fois et l'acte le dit ; ACP sans syndic, `mandat_fin` est absent ; trois centième demande en une
    minute acceptée, la suivante refusée (429 `trop_de_demandes`), et `Retry-After` dit quand revenir ; à partir de
    la neuf cent soixantième demande vers l'ACP dans la minute, le reste est réservé à qui en a fait moins de
    soixante ; mille deux centième demande acceptée, la suivante refusée, et Le Parc répond toujours.
  - `@security` : pour chaque route servie, objet d'une autre ACP dans le chemin, le corps ou une pièce, et
    `Titre-Id` d'une autre personne ; un geste absent de `droits` est refusé même appelé directement ; un geste de
    la liste est refusé si le titre a changé depuis ; les demandes de trop d'une personne ne ralentissent aucune
    autre ; sans accès à l'ACP, la réponse est 404 et la limite de l'ACP n'est pas entamée. Défauts à remettre :
    accepter un titre sans regarder à qui il est ; croire `droits` au lieu de vérifier ; compter les demandes par
    adresse du client ; compter pour l'ACP avant de vérifier l'accès ; ouvrir la réserve à tous.
- **Preuves** : `debit_par_personne`, `debit_par_acp`, `reserve_du_debit` ; mutants M-SEC-017-2, M-SEC-017-3,
  M-SEC-017-6.
- **Note** : ce test `@security` est rejoué pour chaque route ajoutée ensuite, limites comprises. 300 demandes par
  minute et par personne, 1 200 par ACP, dont les 240 dernières réservées à qui en a fait le moins : chiffres de
  départ, décidés par délégation du PO, à revoir à la première mesure.

### 1.9 : Déléguer
- **En tant que** syndic, **je veux** confier une part de mon travail, **afin que** mon comptable encode sans
  partager mon compte.
- **Exigences** : FR-006, FR-004, SEC-003, SEC-005, SEC-006, SEC-014, SEC-018, SEC-020
- **Points d'API** : `POST /acps/{acp}/delegations`
- **Après** : 1.8, 1.23, 1.24, 1.41, 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/titres` : préparer, attendre la confirmation, retirer ; vu par Bruno sans la fiche, par
  Sofia avec elle.
- **Critère** : Étant donné Bruno qui prépare la délégation d'Anne, quand Sofia la confirme sur ce que montre le
  titre, alors Anne peut encoder. Avant cela, la délégation n'ouvre rien.
- **Tests** :
  - `@happy` : délégation d'encodage préparée par Bruno, confirmée par Sofia, puis retirée par Bruno ; après deux
    jours d'attente, l'ACP est prévenue.
  - `@negative` : délégation de validation sans décision d'assemblée ; ou avec un PV d'avant l'inscription de l'ACP
    (A8) ; délégation d'un pouvoir que Bruno n'a pas, celui de confirmer un titre : c'est refusé (cas 1) et aucune
    délégation ne naît.
  - `@edge` : le mandat finit avant la délégation, qui s'éteint avec lui, et Karim, mandaté par l'ACP, garde son
    accès ; le mandat finit avant la confirmation, qui est refusée ; démission de Bruno confirmée le 7 mai pour le
    30 juin : Anne encode encore le 30 juin, et plus le lendemain (cas 1).
  - `@security` : Bruno ne confirme pas la délégation qu'il a préparée ; Sofia n'ouvre pas son document ; elle ne
    confirme pas avec un code de plus de quinze minutes (`code_recent_requis`) ; la réponse est la même qu'Anne ait
    déjà un compte ou non, et la liste des titres ne montre pas sa fiche à Bruno ; redéléguer est refusé ;
    appartenir au cabinet n'ouvre rien ; Bruno, syndic et administrateur, a préparé la délégation : il ne la
    confirme pas (`titre_insuffisant`), et Sofia le fait ; la retirer avec un code de plus de quinze minutes est
    refusé, et Anne garde son accès ; la session de Bruno se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit ; délégation à une fiche effacée, donnée d'essai, à la préparation, puis à
    la confirmation : c'est refusé, « fiche_effacee », et rien ne change. Défauts à remettre : ouvrir l'accès dès la
    préparation ; oublier l'âge du code quand le titre est une délégation ; rendre `personne` à Bruno ; garder la
    délégation après la fin du mandat ; comparer les titres, et non les personnes ; oublier l'âge du code au
    retrait ; se fier à la session lue avant les verrous ; oublier la délégation parmi les gestes qui demandent une
    fiche en état ; laisser déléguer un pouvoir que le syndic n'a pas.
- **Preuves** : `delegation_finit_avec_le_mandat`, `delegation_jamais_plus_large` ; mutants M-R-T5-1, M-R-T5-2.
- **Note** : confirmer une délégation est un droit validé par le PO. Encoder, valider, payer ou appeler donne aussi
  la lecture des comptes (T5) : décidé par délégation du PO, puis gardé par le PO le 2026-12-26. Cette lecture se
  prouve en 5.1, et la validation avec une décision en 5.4. Préparer et l'accès de Bruno fermé, envoyés ensemble, se
  jouent en 1.29.

### 1.10 : Dépanner une ACP
- **En tant qu'**administratrice, **je veux** un accès court et motivé, **afin d'**aider sans détenir un accès
  permanent.
- **Exigences** : FR-007, SEC-005, SEC-014, SEC-018, SEC-023
- **Points d'API** : `POST /depannages`, `POST /depannages/{depannage}/fin`, `GET /acps/{acp}/depannages`
- **Après** : 1.8, 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` et `/acp/:id` : ouvrir avec un motif, temps restant, fin ; liste des lectures, vue
  par Nadia.
- **Critère** : Quand Sofia ouvre un dépannage d'une heure avec son motif, alors l'ACP est prévenue et chaque
  lecture est inscrite.
- **Tests** :
  - `@happy` : ouverture, lecture d'une pièce, fin ; Nadia lit qui a lu quoi.
  - `@negative` : motif vide, plus de quatre heures (cas 4) ; second dépannage pendant le premier (cas 5) : à chaque
    fois, c'est refusé, aucun dépannage ne s'ouvre, et celui en cours garde sa fin.
  - `@edge` : quatre heures juste, acceptées ; expiration pendant une lecture, la lecture suivante est refusée ;
    deux ouvertures en même temps, une seule réussit, l'autre dit qu'un dépannage est déjà ouvert.
  - `@security` : toute écriture est refusée ; hors dépannage, ni compte, ni vote, ni pièce, sauf celles que S1 lui
    ouvre : la pièce d'un titre ou d'une détention à confirmer, et celle d'un acte de base à valider ; aucune autre
    pièce ne s'ouvre ; ouvrir avec un code de plus de quinze minutes est refusé ; pendant le dépannage, `bulletins`
    et `mon_vote` ne sortent jamais ; la session de Sofia se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit. Défauts à remettre : ouvrir deux dépannages ; rendre les bulletins à
    l'accès de dépannage ; ouvrir toute pièce à l'administratrice ; se fier à la session lue avant les verrous.
- **Preuves** : `un_seul_depannage` ; mutant M-SEC-014-4.
- **Note** : les votes n'existent pas encore. Le test sur les bulletins porte ici sur le type de réponse, et se
  rejoue en 4.7 et 4.9. Ouvrir et l'accès de Sofia fermé, envoyés ensemble, se jouent en 1.29.

### 1.11 : Savoir ce qui m'attend
- **En tant que** syndic, **je veux** voir mes prochaines échéances légales, **afin de** ne rien oublier.
- **Exigences** : FR-009, SEC-003
- **Points d'API** : `GET /moi/echeances`
- **Après** : 1.7, 1.8, 2.6
- **Couches** : toutes · **Taille** : M
- **Écran** : `/moi` et `/acp/:id` : échéances, la plus proche d'abord, raison et modèle ; aucune échéance.
- **Critère** : Étant donné Claire et ses trois ACP, quand elle ouvre ses échéances, alors elle les voit toutes, la
  plus proche d'abord, avec la raison de chacune et un modèle prêt.
- **Tests** :
  - `@happy` : Bruno, puis Claire avec trois ACP.
  - `@negative` : demande sans session ouverte, refusée (cas 1), et rien ne se lit ni ne change ; une échéance tenue
    disparaît.
  - `@edge` : mandat qui finit avant la prochaine assemblée ordinaire, sa fin est affichée quatre-vingt-dix jours
    avant, pas quatre-vingt-onze, avec sa date, et l'étape proposée est de tenir l'assemblée avant ce jour ; trente
    ACP, réponse sous 300 ms.
  - `@security` : une ACP perdue par Claire disparaît aussitôt de sa liste. Défaut à remettre : garder la liste
    en mémoire.
- **Note** : chaque story qui crée un délai légal l'ajoute ici.

### 1.12 : Créer la première administratrice
- **En tant que** personne qui tient le serveur, **je veux** créer la première administratrice par une commande,
  **afin que** personne ne puisse le faire depuis le réseau.
- **Exigences** : FR-050, FR-002, FR-003, SEC-007, SEC-014, SEC-015, SEC-017
- **Points d'API** : `POST /activation`
- **Après** : 0.6, 0.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/connexion` : poser son mot de passe depuis le lien ; lien expiré. La commande n'a pas d'écran.
- **Critère** : Étant donné un serveur neuf, sans aucun compte, quand la commande reçoit le nom, l'adresse et le
  courriel de Sofia, alors sa fiche existe, elle reçoit un lien à usage unique, et elle choisit un mot de passe de
  quinze caractères au moins.
- **Tests** :
  - `@happy` : création, lien valable sept jours, premier accès avec l'usage `premier_acces`, session ouverte sans
    second facteur ; la commande conseille d'avoir deux administratrices, et n'en impose pas une seconde ; courriel
    mal saisi, création relancée avec un autre et un motif : même fiche, et le nouveau lien ouvre le compte.
  - `@negative` : relancer alors que le compte de Sofia est ouvert ; relancer sans motif, ou avec des espaces (cas
    5) ; relancer avec un courriel déjà sur la fiche d'une autre personne ; créer une première administratrice avec
    un tel courriel, ou alors qu'il en existe une autre (cas 4) ; courriel mal formé : à chaque fois, c'est refusé,
    et ni la fiche, ni le lien en cours, ni la trace ne changent ; quatorze caractères (exemple
    « mot_de_passe_trop_court » du contrat) ; mot de passe trop connu (exemple « mot_de_passe_trop_connu ») : c'est
    refusé (cas 5) et le compte reste à ouvrir.
  - `@edge` : lien expiré ou déjà utilisé, refusé, et Sofia en obtient un autre avec son seul courriel ; après une
    relance, l'ancien lien est refusé et une seule fiche existe ; courriel de Sofia effacé après quatre-vingt-dix
    jours, création relancée, Sofia active son compte ; trente ouvertures de lien en quinze minutes depuis une
    origine passent, la suivante reçoit 429 `trop_d_essais`, que le lien existe ou non, et une autre origine est
    servie ; relais de courriel en panne, la fiche existe et le lien se redemande ; commande lancée deux fois en
    même temps, une seule administratrice existe, et le second lancement ne laisse aucune fiche.
  - `@security` : un serveur neuf refuse toute connexion ; aucune route ne crée une administratrice ; un jeton
    présenté pour un autre usage est refusé comme un lien expiré ; le mot de passe est gardé par Argon2id, au moins
    19 456 Kio, deux passes et un fil ; le moment où l'accès s'ouvre est gardé, 1.18 s'en sert ; l'écran de la
    commande donne l'issue et l'identifiant, sans lien, courriel ni secret ; le journal dit le geste, l'identifiant
    et le moment, rien d'autre ; le compte de l'application ajoute une ligne à `gestes_du_serveur`, et ne peut ni la
    modifier ni la supprimer ; le motif d'une relance est dans cette trace, et nulle part ailleurs. Défauts à
    remettre : lire « aucune administratrice », puis écrire, sans contrainte en base ; afficher le lien
    d'activation ; donner à l'application le droit de modifier la trace ; accepter un jeton sans regarder son
    usage ; créer une seconde fiche à la relance ; relancer sans regarder si un compte est ouvert ; annuler l'ancien
    lien avant de vérifier le courriel ; rendre le motif facultatif ; ne plus compter les ouvertures par origine.
- **Preuves** : `activation_limitee_par_origine` ; mutant M-FR-002-1.
- **Note** : décidé par délégation du PO. `POST /activation` a trois envois : le premier accès et le lien redemandé
  sont ici, le mot de passe oublié en 1.4, le courriel à confirmer en 3.4. La commande est dans l'image, à côté de
  `migrate`. Le second facteur de Sofia vient en 1.2, et sa première ACP en 1.5 : jusque-là, aucun geste
  d'administratrice ne passe. Ajouter une autre administratrice est en 1.15, relancer pour une personne ajoutée
  aussi, relancer après une fermeture en 1.19, et corriger l'adresse d'une administratrice en 1.27.

### 1.13 : Rendre l'accès sans second facteur
- **En tant que** syndic qui a perdu son téléphone et ses codes de secours, **je veux** faire retirer mon second
  facteur, **afin d'**en préparer un autre, sans que cela passe inaperçu.
- **Exigences** : FR-050, FR-003, FR-046, SEC-005, SEC-007, SEC-009, SEC-015, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.2, 1.9, 1.26, 2.4, 3.3
- **Couches** : domain, application, adapter, commande · **Taille** : L
- **Écran** : aucun écran propre, une commande. Son effet se voit dans les annonces de `/acp/:id`, et sur `/moi` :
  second facteur à préparer.
- **Critère** : Étant donné Bruno, dont Sofia a vérifié l'identité hors du produit, quand l'exploitant du serveur
  lance le retrait avec son motif, alors ses codes de secours sont annulés, ses sessions fermées, et Les Tilleuls
  sont prévenus. Son mot de passe ne change pas.
- **Tests** :
  - `@happy` : retrait, courriel à Bruno, annonce aux Tilleuls qui dit qui et quand ; Bruno lit encore l'ACP sous
    son titre de copropriétaire, prépare un nouveau second facteur, puis agit de nouveau comme syndic : il prépare
    une délégation (1.9).
  - `@negative` : motif absent, ou fait d'espaces ; personne inconnue ; personne sans second facteur : à chaque
    fois, c'est refusé (cas 5), rien ne change et rien n'est annoncé.
  - `@edge` : Bruno est syndic de deux ACP, chacune a son annonce ; Omar, simple copropriétaire, a un second
    facteur : il est retiré, Omar reçoit son courriel et aucune ACP n'est prévenue ; Sofia, unique administratrice,
    perd le sien : le motif dit que l'exploitant a vérifié son identité, toutes les ACP inscrites reçoivent
    l'annonce, sans le motif, et la commande conseille une seconde administratrice ; deux retraits en même temps, un
    retrait, une trace, une annonce par ACP ; Bruno représente la société syndic de deux ACP, sans titre à son nom :
    une annonce dans chacune ; ce titre clos dans l'une, l'autre seule est prévenue ; mandat de syndic échu, à son
    nom, puis comme représentant, sans successeur, puis avec : aucune annonce ne part pour ce mandat.
  - `@security` : aucune route ne retire le second facteur d'une autre personne ; la session ouverte de Bruno et ses
    codes de secours sont refusés aussitôt ; avec son seul mot de passe, il ne prépare aucune délégation ; un mot
    témoin mis dans le motif se retrouve dans la trace, jamais dans l'annonce, le courriel, le journal ni l'écran ;
    le courriel aux copropriétaires ne nomme personne ; l'annonce de la seconde ACP échoue, alors ni retrait, ni
    trace, ni première annonce ; la trace ne se modifie pas ; une ACP ne répond pas : la commande dit la panne, et
    ni le second facteur, ni les codes, ni les sessions, ni les annonces ne changent ; fiche effacée, donnée
    d'essai : la commande refuse, dit pourquoi, et rien ne change. Défauts à remettre : ajouter une route de
    retrait ; rendre le motif facultatif ; oublier de fermer les sessions, puis d'annuler les codes ; traiter « pas
    de second facteur » comme « second facteur passé » ; recopier le motif dans l'annonce, puis dans le journal ;
    écrire les annonces après la transaction ; annoncer avant de relire l'état ; ne chercher que les titres à son
    nom ; compter un titre clos ; ne compter que les titres en cours ; compter un mandat échu ; écrire ici une
    seconde règle ; annoncer aux seules ACP qui ont répondu ; oublier la commande du serveur.
- **Note** : décidé par délégation du PO. Les textes et leurs destinataires sont fixés dans [sécurité,
  § 5](../securite.md#5-ce-que-chaque-test-doit-voir). Le motif dit qui a vérifié l'identité, par sa fonction,
  jamais par son nom. Convoquer et appeler des fonds avec le seul mot de passe se rejouent en 4.4 et en 5.6. Fermer
  un accès en entier est en 1.14, celui d'une administratrice en 1.19. Une seule fonction, née en 1.26, cherche la
  personne dans toutes les ACP. Un titre clos ou un successeur parti pendant le geste se prouve en 1.32, une
  connexion envoyée avec le retrait en 1.42.

### 1.14 : Fermer un accès
- **En tant que** personne inscrite, **je veux** faire fermer mon accès, **afin que** plus personne n'agisse avec
  lui.
- **Exigences** : FR-050, FR-046, SEC-005, SEC-007, SEC-009, SEC-013, SEC-015, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.12, 1.13, 1.16, 3.3
- **Couches** : domain, application, adapter, commande · **Taille** : L
- **Écran** : aucun écran propre, une commande. Son effet se voit dans les annonces de `/acp/:id` et sur
  `/connexion`.
- **Critère** : Étant donné Bruno, dont l'identité et l'adresse sont vérifiées hors du produit, quand l'exploitant
  lance la fermeture avec son motif et cette adresse, alors plus rien de l'ancien accès ne sert, l'adresse est dans
  la fiche, et ses ACP sont prévenues.
- **Tests** :
  - `@happy` : accès de Bruno fermé, le téléphone effacé, l'avis prêt pour l'exploitant, qui le poste à l'adresse
    vérifiée ; Sofia saisit un nouveau courriel (1.16), et le nouveau lien ouvre le compte.
  - `@negative` : sans motif ; sans adresse postale ; personne inconnue ; compte pas encore ouvert, son courriel se
    remplace alors en 1.16 : à chaque fois, c'est refusé (cas 5), rien ne change et rien n'est annoncé.
  - `@edge` : Bruno est syndic de deux ACP, chacune a son annonce et l'exploitant poste un avis, que ni un syndic,
    ni le conseil, ni Sofia ne voient à poster ; Omar, simple copropriétaire au compte ouvert, aucune ACP n'est
    prévenue et l'exploitant lui poste son avis ; un PV signé avant la fermeture reste tel quel, les titres aussi,
    et la chaîne se vérifie ; deux fermetures en même temps, une seule trace et une annonce par ACP ; Bruno
    représente la société syndic de deux ACP, sans titre à son nom : une annonce dans chacune ; ce titre clos dans
    l'une, l'autre seule est prévenue ; mandat de syndic échu, à son nom, puis comme représentant, sans successeur,
    puis avec : aucune annonce ne part pour ce mandat.
  - `@security` : sont refusés après la fermeture : une session ouverte, chaque lien en cours, l'ancien mot de
    passe, l'ancien second facteur et un ancien code de secours, même une fois le compte rouvert ; l'ancien courriel
    n'est plus dans la fiche et son empreinte est libre ; rien ne part à cet ancien courriel ; aucune route ne ferme
    l'accès d'une autre personne ; un motif et une adresse témoins ne sont ni dans l'annonce, ni dans le courriel,
    ni dans le journal, et l'adresse n'est pas dans la trace ; dans un courriel groupé, cette ligne vient en tête,
    sans nommer personne ; l'écriture échoue dans la seconde ACP, alors rien n'est retiré, tracé ni annoncé ; une
    ACP ne répond pas : la commande dit la panne, l'accès reste ouvert et aucune annonce ne part. Défauts à
    remettre : un à la fois, oublier les sessions ; oublier un des liens ; garder le mot de passe ; garder le
    secret ; garder les codes de secours ; garder l'empreinte ; garder le téléphone ; adresser l'avis à l'ancienne
    adresse ; clore les titres avec l'accès ; rendre le motif ou l'adresse facultatif ; accepter un compte jamais
    ouvert ; ouvrir une transaction par ACP ; annoncer avant de relire l'état ; ne chercher que les titres à son
    nom ; compter un titre clos ; ne compter que les titres en cours ; compter un mandat échu ; écrire ici une
    seconde règle ; annoncer aux seules ACP qui ont répondu.
- **Note** : décidé par délégation du PO. Les textes, les destinataires et les défauts sont fixés dans [sécurité,
  § 5](../securite.md#5-ce-que-chaque-test-doit-voir). La liste des gestes à relire est en 1.18, l'accès d'une
  administratrice en 1.19. Ce qui n'existe pas encore se prouve ailleurs : le courriel en attente en 3.4, la fin de
  l'accord de convocation en 4.4, les liens de vente retirés en 6.5. La fermeture rejouée après une restauration est
  en 1.17. Une seule fonction, née en 1.26, cherche la personne dans toutes les ACP. Un geste envoyé avec la
  fermeture se prouve ailleurs : le geste de qui perd son accès en 1.29, une connexion ou un lien en 1.42, un titre
  clos en 1.32.

### 1.15 : Ajouter une administratrice
- **En tant que** personne qui tient le serveur, **je veux** ajouter une administratrice, **afin que** KoproGo n'en
  dépende pas d'une seule.
- **Exigences** : FR-050, FR-002, SEC-007, SEC-014, SEC-015, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.3, 1.12
- **Couches** : domain, application, adapter, commande · **Taille** : L
- **Écran** : aucun, une commande et un courriel. La personne ajoutée passe par l'écran de 1.12.
- **Critère** : Étant donné Sofia, seule administratrice, quand l'exploitant ajoute Rosa avec un motif, alors Rosa
  reçoit son lien, active son accès, et Sofia est prévenue par courriel.
- **Tests** :
  - `@happy` : ajout, trace, courriel à Sofia sans nom ; la nouvelle administratrice active son accès, prépare son
    second facteur et inscrit une personne.
  - `@negative` : sans motif, ou avec des espaces, même quand il n'en reste aucune (cas 5) ; aucune n'a jamais été
    créée ; courriel déjà sur la fiche d'une autre personne ; courriel mal formé (cas 4) : à chaque fois, c'est
    refusé, rien n'est créé et personne n'est prévenu ; création relancée pour la personne ajoutée, mais sans motif,
    avec un courriel déjà sur une autre fiche, ou une fois son compte ouvert : c'est refusé (cas 5), et ni sa fiche,
    ni son lien ne changent.
  - `@edge` : Nadia, déjà inscrite, devient administratrice, sa fiche reste la seule ; courriel mal saisi à l'ajout,
    la création relancée avec un motif le remplace dans la fiche visée tant que ce compte n'est pas ouvert, même si
    celui de Sofia l'est : l'ancien lien est refusé, le nouveau ouvre le compte, et aucune autre fiche ne naît ; il
    n'en reste aucune en place, une autre personne est ajoutée avec un motif : elle active son accès, la trace
    existe et aucun courriel de prévenance ne part ; une administratrice en place a un courriel encore à confirmer,
    rien ne lui part ; créer une première et en ajouter une autre en même temps, il n'y a jamais deux premières ;
    trace présente à cinq ans, supprimée le lendemain.
  - `@security` : aucune route n'ajoute une administratrice ; sans second facteur, la nouvelle ne fait aucun geste
    d'administratrice ; un nom, un courriel et un motif témoins ne sont ni à l'écran, ni dans le journal ; le motif
    n'est que dans la trace ; le compte de l'application ne supprime aucune trace, même après cinq ans, et la base
    refuse d'en supprimer une plus jeune, même au compte propriétaire ; fiche effacée, donnée d'essai : la commande
    refuse de l'ajouter, dit pourquoi, et rien ne change. Défauts à remettre : oublier le courriel aux
    administratrices en place ; rendre le motif facultatif ; créer une seconde fiche ; créer la fiche avant de
    vérifier le courriel ; laisser l'ajout créer la première ; refuser la relance parce qu'un autre compte est
    ouvert ; laisser vivre l'ancien lien ; refuser l'ajout parce qu'il n'en reste aucune ; donner la suppression au
    compte de l'application ; supprimer sans regarder l'âge ; oublier la commande du serveur.
- **Note** : décidé par délégation du PO. L'état « il n'en reste aucune » vient ici de données d'essai : le vrai
  départ est en 1.19. La suppression des traces est une étape à part, que Sluis lance chaque jour (ADR 0071). La
  durée de cinq ans est à confirmer par l'ASBL (question 36).

### 1.16 : Corriger le courriel d'une personne sans compte
- **En tant que** personne sans compte ouvert, **je veux** faire corriger mon courriel, **afin de** recevoir ce qui
  m'est destiné.
- **Exigences** : FR-002, FR-046, SEC-001, SEC-005, SEC-006, SEC-007, SEC-015, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun nouveau, `POST /personnes`
- **Après** : 1.3, 1.4, 3.3
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : fiche au compte pas ouvert, courriel et motif ; annonce à poster, montrée une
  fois ; fiche changée entre-temps. `/acp/:id` : annonce à poster, pour le syndic.
- **Critère** : Étant donné Omar, sans courriel ni compte, quand Sofia vise sa fiche et y ajoute un courriel avec un
  motif, alors le lien part à ce courriel et ouvre un compte, le reste de la fiche ne change pas, et l'annonce est à
  poster à Omar seul.
- **Tests** :
  - `@happy` : courriel ajouté, puis lien utilisé ; courriel mal saisi, remplacé avant l'usage du lien, le nouveau
    lien ouvre le compte.
  - `@negative` : courriel de Nadia, dont le compte est ouvert (cas 3) ; courriel déjà sur la fiche de Nadia,
    confirmé ou à confirmer ; un courriel et un autre nom (cas 4) : à chaque fois, c'est refusé, et ni la fiche, ni
    le lien en cours, ni la trace ne changent.
  - `@edge` : remplacé ou retiré, l'ancien lien est refusé aussitôt ; courriel de Nadia saisi par erreur pour Omar,
    retiré, puis accepté pour Nadia ; remplacé, le délai de quatre-vingt-dix jours repart ; courriel effacé au
    quatre-vingt-onzième jour, Sofia en saisit un autre ; deux ajouts en même temps, un seul passe, un seul lien
    part, l'autre reçoit `etat_change` ; deux ajouts l'un après l'autre, le second remplace le premier ; le lien
    sert pendant que Sofia remplace le courriel, un seul des deux gestes passe ; Omar a un titre dans deux ACP,
    chaque syndic voit l'annonce du courriel à poster, pour la sienne ; Omar sans titre, ou nul autre avec un compte
    ouvert au syndic ou au conseil, Sofia reçoit l'annonce ; code de quatorze minutes, accepté ; sans motif, le
    geste passe, une ligne s'affiche sous le champ et la trace dit « motif non donné ».
  - `@security` : Bruno, syndic, ne corrige pas la fiche d'Omar et reçoit le même refus pour un courriel connu ou
    inconnu ; avec un code de plus de quinze minutes, Sofia n'ajoute, ne remplace ni ne retire rien
    (`code_recent_requis`) ; l'annonce ne montre pas le courriel et ne va ni à Nadia, ni à Lin ; Sofia ne voit que
    l'annonce née de son geste ; un motif témoin est dans la trace, jamais dans l'annonce, la réponse ni le
    journal ; la trace ne se modifie pas ; la session de Sofia se ferme pendant que le geste attend un verrou : 401
    `non_connecte`, et rien n'est écrit, pour un courriel ajouté, remplacé, puis retiré ; courriel saisi sur une
    fiche effacée, donnée d'essai, avec une version dépassée : c'est refusé, « fiche_effacee », et rien ne change.
    Défauts à remettre : vérifier le second facteur sans regarder son âge ; vérifier le courriel avant le titre ;
    annuler l'ancien lien avant de vérifier ; laisser vivre l'ancien lien ; lire la fiche avant de prendre le
    verrou ; oublier de regarder si le compte est ouvert ; rendre à Sofia toutes les annonces de l'ACP ; recopier le
    motif dans l'annonce ; se fier à la session lue avant les verrous ; contrôler la version avant de regarder la
    fiche ; refuser un geste sans motif ; taire « motif non donné » dans la trace.
- **Note** : décidé par délégation du PO. Que Sofia lise l'annonce née de son geste est gardé par le PO le
  2026-12-26. Les textes sont fixés dans [sécurité, § 5](../securite.md#5-ce-que-chaque-test-doit-voir). Limite de
  la 0.1.0 : l'annonce n'est rendue qu'une fois. L'adresse postale se corrige en 1.20, le courriel d'un syndic en
  1.26, et la fiche d'une administratrice en 1.27. Une fois le compte ouvert, la personne corrige seule (3.4).

### 1.17 : Rejouer le journal après une restauration
- **En tant que** personne qui tient le serveur, **je veux** remettre ce qui a suivi la sauvegarde, **afin de**
  rouvrir sans rien faire revenir.
- **Exigences** : FR-045, FR-050, SEC-005, SEC-007, SEC-014, SEC-015, SEC-024
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 0.6, 0.7, 1.9, 1.13, 1.14, 1.16, 1.19, 1.20, 1.24, 1.26, 1.41
- **Couches** : application, adapter, commande · **Taille** : L
- **Écran** : aucun, une commande sur le serveur.
- **Critère** : Étant donné une sauvegarde d'avant la fermeture de l'accès de Bruno, quand l'exploitant rejoue le
  journal, alors cet accès est de nouveau fermé, et le service rouvre si la liste ne porte aucun geste de la
  commande à refaire.
- **Tests** :
  - `@happy` : effacement, fermeture d'accès, fin du titre de Bruno et de la délégation d'Anne rejoués ; second
    facteur retiré par la commande, rejoué aussi ; puis le serveur se dit « prêt ».
  - `@negative` : journal absent, illisible, ou avec un rang manquant : la réouverture est refusée, la commande le
    dit, la marque reste et le serveur ne se dit pas « prêt ».
  - `@edge` : journal rejoué deux fois, même état et aucune annonce de plus ; mot de passe de Paul changé depuis la
    sauvegarde, il passe par « mot de passe oublié » ; second facteur de Bruno remplacé, ou code de secours utilisé,
    il en prépare un nouveau ; courriel de Nadia changé, sa fiche n'en a plus, Sofia en saisit un autre et le
    nouveau lien ouvre le compte ; titre de Claire inscrit depuis la sauvegarde, il s'inscrit de nouveau ; Nadia
    n'avait plus de lot, seul son accès à l'ACP se ferme, et le lot attend un nouveau constat ; adresse d'Omar
    corrigée, sa fiche est dans la liste, le service rouvre, puis Sofia refait le geste ; fermeture rejouée, la
    fiche est dans la liste, car l'adresse vérifiée est à remettre ; lecture de la pièce d'un acte de base, rien à
    refaire ; rien depuis la sauvegarde, la liste est vide, elle le dit, et le service rouvre ; fin d'un titre de
    syndic préparée et pas confirmée avant la sauvegarde, confirmée depuis : elle est rejouée ; seulement préparée
    depuis : rien n'est rejoué, elle se prépare de nouveau.
  - `@security` : sont refusés après le rejeu : l'ancien mot de passe, l'ancien second facteur, un code de secours
    déjà utilisé, les sessions et les liens d'avant ; un titre clos n'ouvre rien ; rien ne part à l'ancien
    courriel ; un nom, un courriel, une adresse et un motif témoins ne sont ni dans le journal, ni dans la liste,
    qui donne le geste, les identifiants et le moment. Défauts à remettre : rejouer les effacements seuls ; rejouer
    les accès fermés sans les titres ; un à la fois, oublier le mot de passe, le second facteur, les codes, le
    courriel ; attendre de l'exploitant le second facteur retiré ; annoncer à chaque rejeu ; lister sans regarder le
    moment de la sauvegarde ; attendre aussi les gestes sur les fiches.
- **Preuves** : `fins_de_titre_rejouees` ; mutant M-SEC-024-4.
- **Note** : décidé par délégation du PO. Le journal des gestes et le rejeu des effacements sont construits en 0.6.
  Les gestes de la commande qui ne se rejouent pas sont en 1.25. La garde du journal hors de la machine dépend de
  Sluis (ADR 0071) : elle se prouve en recette. Limite de la 0.1.0 : une ligne pas encore sortie au moment de la
  panne est perdue. La fiche effacée rendue par une sauvegarde se prouve en 3.11.

### 1.25 : Refaire les gestes de la commande avant de rouvrir
- **En tant que** personne qui tient le serveur, **je veux** la liste des gestes à refaire, **afin de** ne rouvrir
  qu'une fois tout remis.
- **Exigences** : FR-045, FR-050, SEC-007, SEC-014, SEC-015, SEC-024
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.15, 1.17, 1.21, 1.22, 1.27
- **Couches** : application, adapter, commande · **Taille** : L
- **Écran** : aucun, une commande sur le serveur.
- **Critère** : Étant donné une pièce effacée depuis la sauvegarde, quand le journal est rejoué, alors la commande
  liste ce geste, et le service ne rouvre qu'une fois le geste refait et confirmé.
- **Tests** :
  - `@happy` : Rosa ajoutée, son adresse corrigée, une pièce effacée et le nom d'Omar corrigé depuis la sauvegarde :
    l'exploitant refait les quatre, le confirme à la commande, puis le serveur se dit « prêt ».
  - `@negative` : un des quatre gestes n'est pas confirmé : la réouverture est refusée, la commande le dit, et la
    marque reste ; tant que la marque est là, une administratrice ajoutée sans ligne à refaire dans la liste : c'est
    refusé (cas 5) et aucune fiche ne naît.
  - `@edge` : liste avec une fiche modifiée et une pièce effacée, le service attend la pièce seule ; confirmer deux
    fois, même état ; administratrice ajoutée depuis la sauvegarde et jamais effacée : à refaire, en citant sa
    ligne, puis le service rouvre ; administratrice ajoutée, son adresse, son nom et son courriel corrigés, puis son
    effacement, tout depuis la sauvegarde : ces gestes sont signalés à part, « personne effacée, rien à refaire »,
    ni l'exploitant, ni Sofia n'ont à les refaire, et le service rouvre sans eux.
  - `@security` : la pièce effacée depuis la sauvegarde ne s'ouvre pour personne à la réouverture ; un nom, une
    adresse, un motif et un nom de fichier témoins ne sont pas dans la liste ; tant que la marque est là, ajouter
    une administratrice pour une personne effacée, avec sa ligne, puis sans : refusé, et aucune fiche, neuve ou non,
    ne reçoit cette qualité. Défauts à remettre : oublier un des quatre gestes ; ne lister que les fiches ; retirer
    la marque dès la fin du rejeu ; rejouer les clés des personnes seules ; écrire le nom dans le journal ; proposer
    à refaire un geste signalé à part ; laisser ce geste retenir la marque ; faire la liste avant le rejeu ; tout
    signaler à part ; ne pas chercher la ligne ; créer une fiche neuve.
- **Note** : décidé par délégation du PO. L'exploitant redonne le nom et le motif : le journal ne les porte pas. La
  ligne d'effacement vient ici d'un journal d'essai. L'état de la fiche effacée après un rejeu se prouve en 3.11.

### 1.18 : Relire ce qu'un accès fermé a fait
- **En tant que** personne qui tient le serveur, **je veux** la liste des gestes graves faits sous l'accès que je
  ferme, **afin que** les ACP les relisent.
- **Exigences** : FR-050, SEC-005, SEC-007, SEC-009, SEC-015
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.14, 1.24, 1.9, 2.6
- **Couches** : domain, application, adapter, commande · **Taille** : M
- **Écran** : aucun, une liste rendue par la commande.
- **Critère** : Étant donné Bruno, qui a choisi une déléguée et changé un compte de l'ACP, quand l'exploitant ferme
  son accès, alors la commande liste ces deux gestes, et les deux restent.
- **Tests** :
  - `@happy` : une délégation et un changement de compte listés, chacun avec son ACP, son identifiant et son
    moment ; la déléguée agit encore, et le nouveau compte sert toujours à sa date.
  - `@negative` : fermeture refusée, faute de motif (cas 5) : aucune liste n'est donnée et aucun geste ne change.
  - `@edge` : Bruno n'a ni délégué, ni changé de compte, la liste est vide et le dit ; Bruno est syndic de deux ACP,
    les gestes des deux y sont ; compte changé dans une ACP, délégation préparée dans une autre, les deux titres de
    Bruno clos, puis son accès fermé : les deux gestes sont listés, sans annonce dans ces ACP ; mot de passe reposé,
    second facteur refait, courriel changé ou titre inscrit depuis l'ouverture : la liste remonte toujours à
    l'ouverture ; accès fermé, puis rouvert, puis fermé : la seconde liste part de la réouverture ; moment
    d'ouverture absent : tout est listé, et la commande le dit ; compte changé et accès de Bruno fermé, à deux
    connexions, dans les deux ordres : le changement d'abord, il est dans la liste, la fermeture d'abord, il est
    refusé et la liste ne le porte pas.
  - `@security` : la liste ne montre ni IBAN, ni nom, et rien d'elle n'est dans le journal ; les deux mêmes gestes,
    faits par une autre personne, puis par Bruno avant l'ouverture de cet accès, un test chacun : absents de la
    liste. Défauts à remettre : lister les gestes de toute l'ACP ; recopier l'acte dans la liste ; annuler les
    gestes listés ; ne parcourir que les ACP où un titre compte, ou celles d'un lien ou d'un accord ; oublier le
    moment où l'accès s'est ouvert ; lire la liste avant le verrou de la fiche ; faire repartir ce moment à un
    simple changement de mot de passe.
- **Note** : décidé par délégation du PO. L'accès s'ouvre quand le lien d'activation sert et que le compte s'ouvre.
  Chaque geste se corrige ensuite par sa voie ordinaire. L'auteur d'un changement de compte est gardé en 2.6.

### 1.19 : Faire partir une administratrice
- **En tant que** personne qui tient le serveur, **je veux** fermer l'accès d'une administratrice, **afin que** sa
  qualité finisse avec lui.
- **Exigences** : FR-050, SEC-007, SEC-014, SEC-018, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.12, 1.14, 1.15
- **Couches** : domain, application, commande · **Taille** : M
- **Écran** : aucun écran propre, une commande. Son effet se voit dans les annonces de `/acp/:id`.
- **Critère** : Étant donné deux administratrices, quand l'exploitant ferme l'accès de l'une, alors elle n'est plus
  administratrice, même son compte rouvert, et toutes les ACP inscrites sont prévenues.
- **Tests** :
  - `@happy` : une administratrice sur deux part, sans avertissement, et l'autre continue ; la dernière part, la
    commande avertit, conseille d'ajouter d'abord la remplaçante, et ferme ; la création relancée, avec un motif,
    lui rend sa qualité sur la même fiche.
  - `@negative` : fermeture sans motif ou sans adresse (cas 5) ; ajout d'une administratrice par celle qui est
    partie, son compte rouvert ; inscription d'une personne par elle (cas 1) : à chaque fois, c'est refusé, et ni
    les accès, ni les fiches ne changent.
  - `@edge` : elle était aussi copropriétaire, ses autres titres ne changent pas, ni à la fermeture, ni à la
    relance ; il n'en reste aucune, l'ajout d'une autre personne marche (1.15) ; deux ACP inscrites, une annonce
    dans chacune ; Rosa, compte ouvert, ne peut plus y entrer : son accès est fermé avec l'adresse vérifiée, puis
    elle est ajoutée de nouveau avec un autre courriel, sur la même fiche.
  - `@security` : sa session ouverte ne fait plus aucun geste d'administratrice ; l'annonce dit qui et quand, jamais
    pourquoi. Défauts à remettre : garder la qualité d'administratrice ; prévenir seulement les ACP où elle a un
    titre ; créer une seconde fiche à la relance ; refuser de fermer l'accès de la dernière.
- **Note** : décidé par délégation du PO.

### 1.20 : Corriger l'adresse d'une personne sans compte
- **En tant que** personne sans compte ouvert, **je veux** faire corriger mon adresse postale, **afin de** recevoir
  ce qui m'est destiné.
- **Exigences** : FR-002, FR-046, SEC-001, SEC-007, SEC-015, SEC-018, SEC-020, SEC-027
- **Points d'API** : aucun nouveau, `POST /personnes`
- **Après** : 1.16
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : même fiche, l'adresse ; annonce à poster aux deux adresses. `/acp/:id` : une
  adresse a changé.
- **Critère** : Étant donné Omar, sans compte ouvert, quand Sofia corrige son adresse avec un motif, alors rien
  d'autre ne change dans sa fiche, et Sofia reçoit l'annonce à poster, à l'ancienne et à la nouvelle adresse.
- **Tests** :
  - `@happy` : adresse corrigée, trace écrite, annonce rendue à Sofia ; Bruno et Paul voient qu'une adresse a
    changé.
  - `@negative` : adresse de Nadia, dont le compte est ouvert (cas 3) ; un courriel et une adresse ensemble ; une
    adresse et un autre nom (cas 4) : à chaque fois, c'est refusé, et ni la fiche, ni le lien en cours, ni la trace
    ne changent.
  - `@edge` : adresse corrigée pendant qu'un courriel est à confirmer, le lien envoyé reste bon ; Sofia reçoit
    toujours l'annonce, même si Bruno a un compte ouvert ; deux corrections en même temps, une seule passe, l'autre
    reçoit `etat_change` ; code de quatorze minutes, accepté ; sans motif, le geste passe, une ligne s'affiche sous
    le champ et la trace dit « motif non donné ».
  - `@security` : avec un code de plus de quinze minutes, Sofia ne corrige rien (`code_recent_requis`) ; Bruno,
    syndic, ne corrige pas la fiche d'Omar ; l'annonce ne montre ni l'ancienne adresse, ni la nouvelle ; Bruno et
    Paul ne les lisent pas et n'ont rien à poster, et Nadia ne voit rien ; aucun courriel ne part ; un motif témoin
    n'est que dans la trace ; version dépassée et fiche effacée, donnée d'essai, ensemble : le refus est
    « fiche_effacee ». Défauts à remettre : oublier l'âge du code, ou le motif, pour l'adresse ; appliquer le
    courriel et taire l'adresse ; citer la nouvelle adresse dans le texte ; mettre Omar dans la liste à prévenir de
    Bruno ; contrôler la version avant de regarder la fiche ; refuser un geste sans motif ; taire « motif non
    donné » dans la trace.
- **Note** : décidé par délégation du PO. Que Sofia lise l'annonce née de son geste, et que le syndic et le conseil
  voient qu'une adresse a changé, est gardé par le PO le 2026-12-26. Limites de la 0.1.0 : l'ancienne adresse n'est
  pas montrée à Sofia, et l'annonce n'est rendue qu'une fois. L'adresse d'une administratrice se corrige en 1.27.

### 1.21 : Effacer une pièce déposée à tort
- **En tant que** personne qui tient le serveur, **je veux** effacer le contenu d'une pièce déposée à tort, **afin
  que** plus personne ne l'ouvre.
- **Exigences** : FR-050, FR-040, FR-041, FR-046, SEC-007, SEC-009, SEC-014, SEC-015, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.13, 3.1, 3.2, 3.3
- **Couches** : domain, application, adapter, commande · **Taille** : L
- **Écran** : aucun écran propre, une commande. Son effet se voit dans `/acp/:id/dossier`, « pièce retirée », et
  dans les deux annonces de `/acp/:id`.
- **Critère** : Étant donné une pièce déposée à tort et une demande vérifiée hors du produit, quand l'exploitant
  donne son identifiant et un motif, alors son contenu est effacé, son empreinte et ses dates restent, et l'ACP est
  prévenue.
- **Tests** :
  - `@happy` : pièce effacée ; la liste des pièces la montre « retirée », avec le jour ; l'acte qu'elle prouve reste
    et cite une pièce retirée ; une nouvelle pièce se dépose à côté.
  - `@negative` : sans motif (cas 5) ; pièce inconnue ; pièce déjà effacée (cas 4) : à chaque fois, c'est refusé,
    rien ne change et rien n'est annoncé.
  - `@edge` : acte signé qui cite la pièce : la chaîne se vérifie et l'acte garde son empreinte ; arrêt entre la
    base, la clé et le fichier : la pièce ne s'ouvre déjà plus, et la commande relancée finit, sans seconde trace ni
    seconde annonce ; même fichier déposé deux fois, la commande donne l'identifiant de l'autre pièce et n'y touche
    pas ; le total des pièces de l'ACP baisse de la taille du fichier.
  - `@security` : la pièce répond 404 à chaque titre et pendant un dépannage ; son nom de fichier n'est plus nulle
    part ; l'annonce dit quelle pièce et quand, jamais pourquoi ; qui ne pouvait pas lire la pièce lit « une pièce
    privée » ; pièce faite pour un litige : la partie adverse ne reçoit ni annonce, ni courriel ; pièce déjà commune
    qu'un litige cite : elle est prévenue comme tous, sans que rien dise ce litige ; aucune route n'efface une
    pièce ; un motif témoin n'est que dans la trace. Défauts à remettre : ne fermer que la route de lecture ; mettre
    le nom du fichier ou l'état de la pièce dans ce qui est signé ; dire « fait » avant la dernière étape ; annoncer
    à chaque relance ; retirer les deux pièces égales sans le dire ; dire la nature à tous ; annoncer avant de
    relire l'état ; ajouter une route ; annoncer à la partie adverse une pièce de litige, même sans son nom ; la
    priver de l'annonce d'une pièce commune.
- **Note** : décidé par délégation du PO, puis gardé par le PO le 2026-12-26, à confirmer par un juriste. La lecture
  « pièce retirée », pour les copropriétaires, est gardée aussi. Les textes sont fixés dans [sécurité,
  § 5](../securite.md#5-ce-que-chaque-test-doit-voir). La partie adverse vient ici des données d'essai ; la pièce
  d'un litige se rejoue en 4.11, le lien du notaire en 6.5, la passation en 6.3.

### 1.22 : Corriger l'orthographe d'un nom
- **En tant que** personne inscrite, **je veux** faire corriger mon nom mal écrit, **afin que** les documents
  suivants portent le bon.
- **Exigences** : FR-050, FR-045, FR-046, SEC-007, SEC-009, SEC-015, SEC-020, SEC-027
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.21, 1.26, 1.32, 2.4, 3.3
- **Couches** : domain, application, adapter, commande · **Taille** : M
- **Écran** : aucun écran propre, une commande. Son effet se voit dans les annonces de `/acp/:id` et sur `/moi`.
- **Critère** : Étant donné Omar, dont l'identité est vérifiée hors du produit, quand l'exploitant donne la pièce,
  le nom juste et un motif, alors sa fiche porte ce nom, et rien d'autre n'y change.
- **Tests** :
  - `@happy` : nom corrigé, trace écrite ; Omar et tous les copropriétaires de ses ACP sont prévenus ; le document
    suivant porte le bon nom.
  - `@negative` : sans motif, sans pièce (cas 5) ; pièce inconnue ou effacée ; nom vide ou fait d'espaces ; personne
    inconnue (cas 4) : à chaque fois, c'est refusé, le nom ne change pas et rien n'est annoncé.
  - `@edge` : un acte déjà validé garde le nom d'alors, et la chaîne se vérifie ; Omar a un titre dans deux ACP,
    chacune a son annonce ; il n'en a aucun, lui seul est prévenu ; il n'a pas de courriel, son avis est à poster ;
    Claire représente la société syndic de deux ACP, sans titre à son nom : une annonce dans chacune ; ce titre clos
    dans l'une, l'autre seule est prévenue ; mandat de syndic échu, à son nom, puis comme représentant, sans
    successeur, puis avec : aucune annonce ne part pour ce mandat ; titre clos pendant que la correction attend le
    verrou d'une ACP : il est relu clos, et aucune annonce ne part pour lui ; mandat de Bruno échu, Claire en
    fonction, puis le titre de Claire clos pendant la correction : dans les deux ordres, aucune annonce pour ce
    mandat, et la clôture passe, sans blocage.
  - `@security` : titres, lots, soldes, courriel et accès sont inchangés ; l'annonce ne redonne pas l'ancien nom ;
    la trace cite la pièce par son identifiant, sans nom de personne ni de fichier ; aucune route ne corrige un nom,
    ni pour Sofia, ni pour la personne ; une ACP ne répond pas : la commande dit la panne, le nom ne change pas et
    aucune annonce ne part ; fiche effacée, donnée d'essai : la commande refuse, dit pourquoi, et rien ne change.
    Défauts à remettre : refaire la fiche au lieu d'y corriger le nom ; recalculer un document déjà produit ;
    oublier la seconde ACP ; écrire l'ancien nom dans l'annonce ; recopier le nom dans la trace ; rendre la pièce
    facultative ; ne pas regarder si elle est effacée ; ne chercher que les titres à son nom ; compter un titre
    clos ; ne compter que les titres en cours ; compter un mandat échu ; écrire ici une seconde règle ; annoncer aux
    seules ACP qui ont répondu ; oublier la commande du serveur.
- **Note** : décidé par délégation du PO. Changer de personne n'est pas corriger un nom : c'est un constat ou un
  autre titre. Le PV d'avant garde le nom d'alors : cela se rejoue en 4.9. Le nom corrigé pendant une confirmation
  se prouve en 6.23. Une seule fonction, née en 1.26, cherche la personne dans toutes les ACP. Un titre clos pendant
  le geste suit la règle commune de 1.32, et se joue ici à deux connexions.

### 1.26 : Changer le courriel d'un syndic sans compte
- **En tant que** copropriétaire, **je veux** savoir que le courriel de mon syndic a changé, **afin de**
  suivre la vie de mon ACP.
- **Exigences** : FR-002, FR-004, FR-046, FR-050, SEC-009, SEC-014, SEC-020, SEC-027
- **Points d'API** : aucun nouveau, `POST /personnes`
- **Après** : 1.12, 1.16, 1.24, 1.33
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : la fiche d'un syndic, qui dit que tous seront prévenus. `/acp/:id` : l'annonce,
  sans le courriel.
- **Critère** : Étant donné Claire, syndic de deux ACP et sans compte ouvert, quand Sofia remplace son courriel,
  alors tous les copropriétaires des deux ACP sont prévenus, sans voir ce courriel.
- **Tests** :
  - `@happy` : courriel remplacé, une annonce dans chaque ACP ; de même quand il est ajouté, puis retiré ; de même
    pour Claire sans titre à son nom, qui représente la société syndic des deux ACP.
  - `@negative` : par la commande, sans motif (cas 5) ; compte de Claire ouvert (cas 3) : c'est refusé, rien ne
    change et rien n'est annoncé ; une ACP ne répond pas (503 `service_indisponible`), par la route, puis par la
    commande : c'est refusé, et ni le courriel, ni les annonces ne changent.
  - `@edge` : première inscription de Claire avec un courriel, aucune annonce de courriel ; Rosa, syndic et
    administratrice au compte pas ouvert, voit son courriel remplacé par la commande : même annonce à tous ;
    courriel changé et titre clos en même temps, à deux connexions : l'un après l'autre ; titre de syndic inscrit,
    puis confirmé, et courriel de la même fiche remplacé, puis retiré, à deux connexions, dans les deux ordres : le
    titre d'abord, le changement est annoncé à tous dans cette ACP aussi ; le courriel d'abord, le titre lit la
    fiche d'après, et il est refusé si elle n'a plus de courriel ; les deux mêmes gestes sur deux ACP, avec un acte
    qui cite la fiche : tous finissent, sans blocage ; par la route, sans motif : le geste passe, et la trace dit
    « motif non donné ».
  - `@security` : l'annonce ne montre ni le courriel, ni le motif ; l'annonce de la seconde ACP échoue, alors rien
    n'a changé. Défauts à remettre : oublier l'ajout, le remplacement ou le retrait ; montrer le courriel ; ne
    prévenir que la personne ; ne traiter que la route et oublier la commande ; prendre le verrou de l'ACP avant
    celui de la fiche ; ne chercher que les titres à son nom ; annoncer aux seules ACP qui ont répondu ; ne prendre
    que l'ACP pour le titre ; lire la liste des ACP avant de verrouiller la fiche ; faire attendre la fiche à l'acte
    qui la cite.
- **Note** : décidé par délégation du PO. Chercher une personne dans toutes les ACP naît ici, en une seule
  fonction : elle pose les ACP une à une, n'ouvre aucun accès, et un parcours incomplet est une panne. 1.13, 1.14,
  1.22 et 3.13 s'en servent, et 1.32 prouve ce qu'elle relit sous chaque verrou. Un geste prend les fiches, puis les
  ACP, chacune dans l'ordre des identifiants ([architecture,
  § 4](../architecture.md#des-gestes-dune-même-acp-lun-après-lautre)) : ces tests se jouent sur PostgreSQL.

### 1.27 : Corriger la fiche d'une administratrice
- **En tant que** personne qui tient le serveur, **je veux** corriger l'adresse d'une administratrice sans compte
  ouvert, **afin que** ses avis lui arrivent.
- **Exigences** : FR-050, FR-002, SEC-007, SEC-014, SEC-015, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, une commande sur le serveur, et `POST /personnes`
- **Après** : 1.15, 1.20
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : fiche d'une administratrice, sans geste possible, et qui dit à qui s'adresser. La
  commande n'a pas d'écran.
- **Critère** : Étant donné Rosa, ajoutée et sans compte ouvert, quand l'exploitant corrige son adresse avec un
  motif, alors sa fiche porte la nouvelle, une trace existe, et il poste l'avis aux deux adresses.
- **Tests** :
  - `@happy` : adresse de Rosa corrigée par la commande, rien d'autre ne change dans sa fiche ; l'avis est à poster
    aux deux adresses.
  - `@negative` : sans motif ; compte de Rosa ouvert ; Sofia change le courriel ou l'adresse de Rosa, compte ouvert
    ou non : à chaque fois, c'est refusé (cas 5, `regle_non_respectee`, exemple « fiche_d_une_administratrice » du
    contrat) et rien ne change.
  - `@edge` : Nadia, copropriétaire et administratrice : même refus pour Sofia ; Rosa n'est plus administratrice et
    son accès est fermé, Sofia saisit de nouveau son courriel.
  - `@security` : la trace et le journal ne contiennent pas l'adresse ; aucune route ne change le courriel ou
    l'adresse d'une autre administratrice ; fiche effacée, donnée d'essai : la commande refuse, dit pourquoi, et
    rien ne change. Défauts à remettre : regarder l'état du compte avant la qualité ; ne traiter que le courriel ;
    accepter un compte ouvert ; recopier l'adresse dans la trace ; oublier la commande du serveur.
- **Preuves** : `fiche_d_administratrice_par_la_commande` ; mutant M-SEC-014-5.
- **Note** : décidé par délégation du PO. Le refus de la commande est un message à l'écran, celui de la route un
  422. Son courriel mal saisi se remplace par la création relancée (1.12, 1.15). Ses propres gestes sur son courriel
  et son adresse se prouvent en 3.4.

### 1.28 : Corriger l'inscription d'une ACP
- **En tant qu'**administratrice, **je veux** remplacer une inscription mal saisie, **afin que** les documents
  suivants soient justes.
- **Exigences** : FR-001, FR-046, SEC-009, SEC-014, SEC-018, SEC-027
- **Points d'API** : aucun nouveau, `POST /acps`
- **Après** : 1.5, 2.4, 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : inscription à corriger, motif, les versions qui se lisent. `/acp/:id` : l'annonce.
- **Critère** : Étant donné Les Tilleuls, inscrits avec un nom mal recopié, quand Sofia envoie une nouvelle
  inscription, avec sa pièce, un motif et celle qu'elle remplace, alors le dossier ne change pas, les deux se
  lisent, et tous sont prévenus.
- **Tests** :
  - `@happy` : nom corrigé, le document suivant porte le bon ; situation, numéro et dates corrigés de même.
  - `@negative` : numéro d'entreprise invalide ; numéro d'une autre ACP (cas 4) : c'est refusé (`champ_invalide`,
    `regle_non_respectee`), l'inscription d'avant reste et rien n'est annoncé.
  - `@edge` : inscription corrigée deux fois, la dernière compte et les trois se lisent ; deux corrections en même
    temps, à deux connexions : une seule passe ; les documents déjà sortis gardent l'ancien numéro, les suivants
    portent le nouveau ; sans motif, l'inscription passe et se lit « motif non donné ».
  - `@security` : Bruno, syndic, ne remplace pas une inscription (`titre_insuffisant`) ; Sofia sans second facteur
    non plus (`second_facteur_requis`) ; l'annonce échoue, alors rien ne change. Défauts à remettre : créer une
    seconde ACP ; vérifier le titre pour inscrire seulement ; écrire l'annonce après la transaction ; effacer
    l'inscription d'avant ; exiger un motif ; taire « motif non donné » ; relire l'ancien numéro pour un document
    neuf.
- **Note** : décidé par délégation du PO. Limite de la 0.1.0 : une ACP inscrite en trop reste, vide et sans syndic.

### 1.29 : Agir avec un accès toujours ouvert
- **En tant que** copropriétaire, **je veux** que nul n'ouvre un accès avec une session fermée, **afin qu'**un accès
  fermé le soit vraiment.
- **Exigences** : FR-003, FR-050, SEC-005, SEC-009, SEC-014
- **Points d'API** : aucun
- **Après** : 1.9, 1.10, 1.14, 1.16, 1.19, 1.23, 1.24, 1.41, 2.4
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun à elle : le geste refusé renvoie à `/connexion`, session finie.
- **Critère** : Étant donné Sofia qui confirme le titre de Paul, quand son accès est fermé pendant que la
  confirmation attend un verrou, alors elle reçoit 401 `non_connecte`, et le titre reste à confirmer.
- **Tests** :
  - `@happy` : chaque geste de la liste, seul, avec une session ouverte : il passe ; l'accès fermé juste après, il
    vaut encore.
  - `@negative` : un test par geste, la fermeture d'abord : c'est refusé (cas 1, 401 `non_connecte`) et rien n'est
    écrit. La liste : inscrire une personne (1.3) ; ajouter, remplacer, puis retirer un courriel (1.16) ; inscrire,
    puis confirmer un titre (1.6, 1.23) ; préparer une délégation, puis la retirer (1.9) ; clore un titre (1.24) ;
    préparer, puis confirmer la fin d'un titre de syndic (1.40, 1.41) ; ouvrir un dépannage (1.10) ; inscrire les
    premiers titulaires d'un lot (2.4).
  - `@edge` : les mêmes, le geste d'abord : il vaut, puis l'accès se ferme ; dépannage ouvert d'abord, il ne sert
    plus à cette personne, et l'ACP le lit encore dans sa liste ; Sofia confirme un titre de Rosa pendant que Rosa
    confirme un titre de Sofia : les deux finissent, sans blocage.
  - `@security` : un geste qui ouvre un accès durable, ou qui efface une donnée, tout constat compris, clore un
    titre, et un geste que la fermeture d'un accès liste (1.18) : chacun prend la fiche de qui agit, triée avec les
    autres, et relit sa session sous les verrous. Défauts à remettre : oublier un des gestes de la liste ; se fier à
    la session lue avant les verrous ; verrouiller la fiche de qui agit à part, hors du tri ; laisser servir le
    dépannage après la fermeture.
- **Preuves** : `session_relue_sous_les_verrous` ; mutant M-SEC-005-5.
- **Note** : décidé par délégation du PO. La règle est dans l'[architecture,
  § 4](../architecture.md#des-gestes-dune-même-acp-lun-après-lautre). Ces tests se jouent à deux connexions, dans
  les deux ordres, sur PostgreSQL. Cette story tient le test commun et sa liste. Chaque geste d'une story plus
  tardive joue le sien là où il naît : compte de l'ACP inscrit ou changé en 2.6, courriel demandé en 3.4, effacement
  en 3.10, accord au courriel en 4.15, lien de vente en 6.5, confirmation d'une vente en 6.12, premier constat en
  6.10, constat remplacé ou dit sans suite en 6.15. Tout constat suit la règle, correction, lot neuf et acte
  rectificatif compris : 6.14, 6.20, 6.21 et 6.24 renvoient à 6.10.

### 1.30 : Relire le compte avant d'ouvrir une session
- **En tant que** personne inscrite, **je veux** que mon compte soit relu au moment d'ouvrir une session, **afin
  qu'**un ancien accès ne serve plus dès qu'il change.
- **Exigences** : FR-002, FR-003, SEC-004, SEC-005, SEC-006, SEC-018
- **Points d'API** : aucun
- **Après** : 1.4, 1.31
- **Couches** : application, adapter · **Taille** : M
- **Écran** : aucun à elle : `/connexion` montre le même refus qu'en 1.1, ou le lien qui ne s'ouvre pas de 1.4.
- **Critère** : Étant donné Bruno qui change son mot de passe, quand une connexion avec l'ancien, déjà vérifiée,
  attend sa fiche, alors elle reçoit 401 `connexion_refusee`, et aucune session ne s'ouvre.
- **Tests** :
  - `@happy` : Bruno se connecte et rien n'a changé depuis la vérification : sa session s'ouvre ; il redonne son
    code sur une session ancienne : une nouvelle session s'ouvre, avec son moment de code.
  - `@negative` : connexion, et l'autre geste d'abord (cas 5), un test chacun : mot de passe posé, second facteur
    activé, remplacé : c'est refusé, avec la même réponse qu'une connexion ratée, et aucune session ne s'ouvre ; de
    même pour une connexion qui demande un code récent, et l'ancienne session n'en reçoit aucun moment ; usage d'un
    lien, et les mêmes gestes d'abord : c'est refusé (`champ_invalide`, exemple « lien_inutilisable » du contrat),
    ni mot de passe, ni session.
  - `@edge` : les mêmes paires, la connexion d'abord : sa session est fermée par l'autre geste ; même code de
    secours, même code de l'application, puis même lien, envoyé deux fois ensemble : un seul passe.
  - `@security` : fiche tenue par un autre geste : le hachage du mot de passe est fini avant que la connexion
    attende, et le verrou ne couvre aucun hachage. Défauts à remettre : relire le compte avant le verrou ; oublier
    un des états ; laisser un de ces gestes sans le verrou ; donner le moment de code à la session ouverte ; créer
    le lien sans relire ; relire le lien, et pas le compte ; se fier à la session lue avant le verrou ; marquer un
    code ou un lien utilisé hors de la transaction ; hacher sous le verrou.
- **Note** : décidé par délégation du PO. La règle est dans l'[architecture,
  § 4](../architecture.md#ouvrir-une-session-créer-un-lien). Chaque paire se joue à deux connexions, dans les deux
  ordres, sur PostgreSQL. Les mêmes, avec un courriel remplacé, un second facteur retiré ou un accès fermé, se
  jouent en 1.42, avec un effacement en 3.10, et le nouveau courriel demandé en 3.4.

### 1.31 : Garder une demande de mot de passe oublié
- **En tant que** syndic bénévole, **je veux** que ma demande survive à une panne, **afin de** recevoir mon lien
  sans la refaire.
- **Exigences** : FR-003, SEC-006, SEC-015, SEC-017
- **Points d'API** : aucun nouveau, `POST /activation`
- **Après** : 1.4
- **Couches** : application, adapter · **Taille** : M
- **Écran** : `/connexion` : la même phrase qu'en 1.4 ; panne, à réessayer plus tard.
- **Critère** : Étant donné Bruno qui a demandé un lien, quand le serveur s'arrête avant l'envoi puis redémarre,
  alors un seul lien part, dans l'heure.
- **Tests** :
  - `@happy` : demande gardée, réponse 202, puis un lien envoyé et la demande effacée.
  - `@negative` : la demande ne peut pas être gardée : elle est refusée (503 `service_indisponible`) pour un
    courriel inscrit comme pour un inconnu, et aucun lien ne part.
  - `@edge` : envoi en échec, serveur arrêté puis relancé : un seul lien part, dans l'heure ; envoi en échec plus
    d'une heure : la demande est effacée, aucun lien ne part, et une nouvelle demande marche.
  - `@security` : 202 avant toute recherche et tout verrou : même durée quand un autre geste tient la fiche de ce
    courriel, et pour un courriel inconnu ; la demande gardée a la même forme dans les deux cas, l'empreinte et le
    moment, sans courriel en clair. Défauts à remettre : chercher la fiche, ou attendre son verrou, avant de
    répondre ; n'écrire que pour un courriel inscrit ; garder le courriel ; répondre 202 sans rien garder ; garder
    la demande en mémoire ; l'effacer avant de créer le lien ; recommencer sans fin ; envoyer un lien après l'heure.
- **Note** : décidé par délégation du PO. Les deux limites de demandes sont en 1.4.

### 1.32 : Relire les titres sous chaque verrou
- **En tant que** copropriétaire, **je veux** que l'annonce d'un accès changé suive les titres du moment, **afin
  d'**être prévenu quand il le faut, et seulement alors.
- **Exigences** : FR-046, FR-050, SEC-009, SEC-027
- **Points d'API** : aucun
- **Après** : 1.13, 1.14, 1.24, 1.26
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle. Son effet se voit dans les annonces de `/acp/:id`.
- **Critère** : Étant donné Bruno, syndic des Tilleuls, dont le titre se clôt pendant que la fermeture de son accès
  attend l'ACP, quand elle reprend, alors ce titre est relu clos, et aucune annonce ne part pour lui.
- **Tests** :
  - `@happy` : second facteur retiré (1.13), accès fermé (1.14), courriel changé (1.26), aucun titre ne bouge : une
    annonce par ACP où un titre compte.
  - `@negative` : une ACP ne répond pas au milieu du parcours : le geste est refusé, et aucune annonce ne part, même
    dans les ACP déjà lues.
  - `@edge` : titre clos pendant que chacun des trois gestes attend le verrou de l'ACP : aucune annonce pour lui ;
    mandat de Bruno échu, Claire en fonction, puis le titre de Claire clos pendant un second facteur retiré, puis un
    accès fermé, un test chacun : dans les deux ordres, aucune annonce ne part pour ce mandat, et la clôture passe,
    sans blocage ; geste commencé avant minuit et fini après : un seul jour pour toutes les ACP.
  - `@security` : titre du successeur clos et un autre successeur inscrit pendant que l'ACP est lue : la réponse est
    celle d'un état qui a existé dans cette ACP. Défauts à remettre : se fier à la liste sans relire ; figer l'image
    de la base avant le verrou ; lire les titres avant de verrouiller la fiche ; ajouter une ACP à la liste une fois
    un verrou d'ACP pris ; prendre à la clôture la fiche du syndic échu, après l'ACP ; compter un mandat échu ;
    relire l'horloge à chaque ACP.
- **Preuves** : `fiches_triees`, `fiche_avant_acp` ; mutants M-SEC-009-4, M-SEC-009-5.
- **Note** : décidé par délégation du PO. Cette story tient le test commun de la fonction née en 1.26. Il se joue à
  deux connexions, dans les deux ordres, sur PostgreSQL. Le nom corrigé suit la même règle en 1.22, et l'effacement
  en 3.10.

### 1.33 : Inscrire le titre d'une société
- **En tant qu'**administratrice, **je veux** inscrire le titre d'une société avec son représentant, **afin que**
  l'ACP sache qui agit pour elle.
- **Exigences** : FR-004, SEC-001, SEC-009, SEC-014, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres`
- **Après** : 1.6, 1.24
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` et `/acp/:id/titres` : la société et son représentant ; représentant absent ; titre
  pour soi.
- **Critère** : Étant donné une société syndic représentée par Claire, quand Sofia confirme ce titre sur sa pièce,
  alors Claire agit pour elle, et chaque copropriétaire lit les deux noms.
- **Tests** :
  - `@happy` : titre de société inscrit avec son représentant, puis préparé et confirmé ; Claire agit sous ce titre.
  - `@negative` : société sans représentant : c'est refusé (cas 4), et aucun titre ne naît.
  - `@edge` : titre de comptable externe d'une société, en cours, puis clos (1.24), puis un nouveau titre, avec sa
    pièce, qui nomme une autre personne : un copropriétaire lit chaque nom avec son titre.
  - `@security` : un titre qui nomme Sofia représentante, à l'inscription, puis à la confirmation : deux cas,
    refusés (`titre_insuffisant`, exemple « titre_pour_soi » du contrat), et Rosa, ajoutée en 1.15, y arrive ; titre
    à confirmer, Sofia seule lit le nom du représentant ; représentant à la fiche effacée, donnée d'essai, à
    l'inscription, puis à la confirmation : c'est refusé (`regle_non_respectee`, exemple « fiche_effacee » de la
    route `titres`), et rien ne change. Défauts à remettre : ne comparer que la personne du titre ; ne regarder que
    la personne qui a le titre pour montrer un nom, puis pour savoir si une fiche est effacée ; ne garder que les
    titres en cours ; ne prendre que le verrou de l'ACP, sans la fiche du représentant.
- **Note** : à part de 1.6, déjà pleine. Un titre inscrit ne change pas de représentant : il se clôt, puis un
  nouveau titre nomme l'autre personne. Pour une société syndic, cette fin se fait à deux : 1.40 et 1.41. Aucun
  titre pour soi vaut aussi pour le représentant : décidé par délégation du PO.

### 1.34 : Garder l'accès sur un appareil reconnu
- **En tant que** personne inscrite, **je veux** que des échecs venus d'ailleurs ne me ferment pas mon propre
  appareil, **afin de** continuer à travailler.
- **Exigences** : FR-003, SEC-004, SEC-005, SEC-016
- **Points d'API** : aucun nouveau, `POST /session`
- **Après** : 1.2, 1.4
- **Couches** : toutes · **Taille** : M
- **Écran** : `/connexion` : le même refus, avec ou sans appareil reconnu ; demander un nouveau lien.
- **Critère** : Étant donné quatre-vingt-dix échecs de suite venus d'ailleurs, quand Bruno se connecte depuis son
  appareil reconnu, avec son mot de passe et son code, alors il entre.
- **Tests** :
  - `@happy` : connexion entière, second facteur compris : l'appareil est reconnu, et la connexion suivante demande
    encore le code.
  - `@negative` : au quatre-vingt-dixième échec, le bon mot de passe est refusé hors d'un appareil reconnu ; au
    dixième échec sur les appareils reconnus, tous ensemble, plus aucun n'est reconnu : à chaque fois (cas 5),
    aucune session ne s'ouvre, et un nouveau lien rend l'accès.
  - `@edge` : quatre-vingt-dix-neuf échecs en tout, l'appareil reconnu passe encore, au centième, non ; appareil
    reconnu au quatre-vingt-dixième jour, plus au quatre-vingt-onzième ; réussir sur l'appareil reconnu ne lève pas
    la demande de nouveau lien ailleurs ; mot de passe changé, accès fermé, fiche effacée ou sauvegarde restaurée :
    plus aucun appareil n'est reconnu.
  - `@security` : une marque finie, inventée ou d'une autre personne vaut une marque absente, avec la même réponse ;
    la marque n'ouvre rien seule ; seule son empreinte est en base ; le cookie est `HttpOnly`, `Secure` et
    `SameSite=Strict`. Défauts à remettre : compter ensemble tous les échecs ; ne pas lier la marque à sa personne ;
    se passer du code sur un appareil reconnu ; garder la marque après un nouveau mot de passe.
- **Preuves** : `appareil_reconnu_garde_son_acces`, `marque_liee_a_sa_personne`,
  `appareil_reconnu_demande_le_code` ; mutants M-FR-003-1, M-FR-003-2, M-FR-003-3.
- **Note** : décidé par délégation du PO. Les dix, quatre-vingt-dix et cent échecs sont à revoir à la première
  mesure.

### 1.35 : Avertir avant un acte discuté
- **En tant que** personne qui agit pour l'ACP, **je veux** être avertie quand la loi ne tranche pas, **afin de**
  décider en le sachant.
- **Exigences** : FR-004, SEC-007, SEC-009, SEC-010, SEC-021, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres` et `GET /acps/{acp}/titres`
- **Après** : 1.6
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : le fait et son risque, puis la phrase qui conseille l'avis d'un professionnel,
  continuer ou renoncer, deux boutons de même poids ; la trace, lue avec l'acte.
- **Critère** : Étant donné un PV qui vote un mandat de quatre ans, quand Sofia l'inscrit, alors l'avertissement se
  rend (`avertissement_a_lire`, exemple « titre_de_syndic » du contrat) et rien n'est inscrit ; quand elle continue,
  le titre s'inscrit avec sa trace : voté pour quatre ans, pouvoir de trois ans.
- **Tests** :
  - `@happy` : quatre ans votés le 12 avril 2028 : premier envoi, 409, chaque situation est dite, avec une
    empreinte, et rien n'est écrit ; second envoi, avec l'empreinte dans `avertissement_lu` : le titre dit « voté
    jusqu'au 11 avril 2032 » et « pouvoir jusqu'au 11 avril 2031 » ; la trace dit le cas, ce qui a été montré et
    l'heure du serveur ; Sofia renonce : rien n'a été inscrit.
  - `@negative` : demande qu'une règle refuse et qui a aussi un fait à lire, un second syndic le même jour (cas 4) :
    le refus seul, avec ou sans `avertissement_lu`, et rien n'est inscrit ; personne sans titre, ou titre clos entre
    les deux envois (cas 1), empreinte juste : le refus ordinaire, sans aucune situation.
  - `@edge` : hors des cas de la liste du [modèle](../../domaine/modele-de-domaine.md#les-avertissements), aucun
    avertissement ; la même clé d'envoi sert avant et après l'avertissement ; deux situations ensemble : un seul
    avertissement, la plus grave en premier ; sur une route qui crée, comme celle-ci, l'avertissement est rendu à
    chaque nouvelle demande, même si la personne a déjà lu ce fait pour un autre acte ; sur un objet qui existe, un
    fait déjà lu par la même personne ne revient que s'il change, et la trace le garde : cela se prouve en 1.38.
  - `@security` : le serveur calcule les situations, l'écran ne les choisit pas ; l'acte ne s'écrit pas, la trace
    non plus, et l'inverse ; le compte de l'application ne modifie ni ne supprime la trace ; qui lit l'acte la lit,
    personne d'autre, et la personne qui a lu l'avertissement n'est montrée à personne ; un mot témoin mis dans un
    nom ou un motif n'est jamais dans la phrase rendue ; acte inscrit, puis même clé : même code, même identifiant,
    et le corps selon les droits du moment ; même clé, autre demande : « cle_deja_servie ». Défauts à remettre :
    inscrire l'acte au premier envoi ; user la clé avec l'avertissement ; garder la liste envoyée ; rendre
    l'avertissement avant de vérifier la règle ou le titre ; écrire la trace hors de la transaction ; composer la
    phrase avec un texte saisi ; garder le corps de la réponse ; ne tracer que ce qui vient d'être montré ; taire un
    avertissement sur une route qui crée, parce qu'il a déjà été lu.
- **Preuves** : `avertissement_rendu_d_abord`, `liste_calculee_par_le_serveur`, `refus_avant_avertissement`,
  `trace_avec_l_acte`, `rejeu_avec_les_droits_du_moment` ; mutants M-SEC-029-1, M-SEC-029-2, M-SEC-029-3,
  M-SEC-029-4.
- **Note** : l'avertissement et sa trace sont décidés par délégation du PO. Cette story porte la règle commune ; ce
  que couvre l'empreinte est en 1.38. Vingt-deux actes avertissent, sur vingt-six routes : chaque autre story y
  renvoie et ne prouve que son cas, avec trois tests.

### 1.36 : Dire de quelle assemblée vient un titre
- **En tant qu'**administratrice, **je veux** lire le jour de l'assemblée et qui l'a convoquée, **afin de** ne pas
  confirmer un titre sans fondement.
- **Exigences** : FR-004, FR-008, SEC-003, SEC-009, SEC-014, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres` et `GET /acps/{acp}/titres`
- **Après** : 1.23, 1.35, 1.41
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : jour de l'assemblée, qui l'a convoquée, à relire sur la pièce avant de confirmer ;
  avertissement avant d'inscrire et avant de confirmer ; une ligne sous un champ vide.
- **Critère** : Étant donné une assemblée que Bruno a convoquée et qui s'est tenue après son dernier jour, sans
  aucun syndic en fonction ce jour-là, quand Sofia inscrit le titre de Claire d'après ce PV, alors l'avertissement
  se rend (`avertissement_a_lire`), dit que cette élection peut être contestée, et, une fois lu, le titre s'inscrit
  avec sa trace.
- **Tests** :
  - `@happy` : titre d'après un PV, avec le jour et le syndic qui a convoqué ; Rosa lit les deux, les renvoie tels
    quels, et confirme.
  - `@negative` : second titre pour la même décision (cas 4, exemple « titre_deja_inscrit ») ; jour ou convocateur
    changé à la confirmation (cas 4, `etat_change`, avant tout avertissement) ; jour de l'assemblée à venir (cas 4,
    `champ_invalide`, exemple « jour_a_venir » du contrat) : à chaque fois, c'est refusé et aucun titre ne change.
  - `@edge` : sans avertissement, un test chacun : assemblée tenue le dernier jour du mandat ; convoquée sans syndic
    par qui la loi le permet, ou par une personne que le juge a nommée ; tenue le lendemain du dernier jour de
    Bruno, qui l'avait convoquée à temps, un syndic provisoire en fonction ce jour-là ; aucun titre de syndic plus
    ancien. Convoquée par Bruno déjà échu, même avec un syndic provisoire ce jour-là : avec avertissement. Jour ou
    convocateur absent : titre inscrit, « convocation non précisée », sans avertissement. Représentant d'une société
    à changer : son titre se clôt à deux (1.41), puis un autre s'inscrit, dès le lendemain. Assemblée tenue le jour
    même : acceptée. Titre sur jugement : ni jour, ni convocateur demandés.
  - `@security` : l'administratrice seule lit le jour et le convocateur ; Nadia, Paul et Karim lisent le titre sans
    eux ; qui les a déclarés reste dans la trace ; mandat de Bruno fini le 31 mars 2028, assemblée du 12 avril : au
    premier envoi, 409 `avertissement_a_lire` (exemple « titre_de_syndic » du contrat) et rien n'est écrit ; au
    second, avec l'empreinte, le titre de Claire et sa trace s'écrivent ensemble ; le jour déclaré change entre les
    deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : ne comparer le jour qu'à
    l'inscription ; inscrire sans avertir une assemblée tenue un jour sans syndic en fonction ; ne regarder que le
    mandat de qui l'a convoquée ; ne plus les montrer à qui confirme ; les rendre à tout lecteur du titre ; taire
    « convocation non précisée » ; avertir à la préparation seule ; croire une empreinte sans tout relire.
- **Preuves** : `assemblee_sans_syndic_avertit`, `syndic_provisoire_ce_jour_la`,
  `convoquee_sans_syndic_ou_par_un_juge`, `jour_et_convocateur_montres`, `chaque_exemple_du_contrat_joue` (0.2) ;
  mutants M-R-M2-1, M-R-M2-2, M-R-M2-3, M-R-T10-3, M-ADR-0068-1.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Un syndic échu n'a plus le droit de convoquer
  (M2), mais l'assemblée tenue quand même donne son titre, après avertissement. L'administratrice relit le jour et
  qui a convoqué, et compare avec le PV. Dans KoproGo, un syndic échu n'envoie rien et n'ouvre pas la séance : 6.1.

### 1.38 : Ne valoir que pour ce qui a été lu
- **En tant que** personne qui agit pour l'ACP, **je veux** relire l'avertissement dès qu'un fait change, **afin
  de** ne jamais accepter ce que je n'ai pas vu.
- **Exigences** : FR-004, SEC-003, SEC-009, SEC-018, SEC-021, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres`
- **Après** : 1.35, 1.36, 1.41
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : `/administration` : l'avertissement revient avec ce qui a changé ; la saisie reste.
- **Critère** : Étant donné l'avertissement que Sofia a lu, quand le jour de l'assemblée change avant le second
  envoi, alors l'avertissement revient et rien n'est inscrit.
- **Tests** :
  - `@happy` : rien n'a changé entre les deux envois : l'acte passe ; la même demande, écrite avec ses champs dans
    un autre ordre, passe aussi.
  - `@negative` : deux seconds envois ensemble, avec deux clés : le premier passe, le second est jugé sur l'état
    neuf et refusé (cas 4, `etat_change`) ; empreinte de forme invalide : c'est refusé (cas 4, `champ_invalide`), et
    rien n'est inscrit.
  - `@edge` : une situation part, une autre arrive, ou une valeur change, un test chacun : l'avertissement revient ;
    la demande seule change : il est rendu pour la demande nouvelle ; deux seconds envois ensemble avec la même
    clé : une seule écriture, le même résultat ; un fait que ce titre ne peut pas lire change : l'empreinte reste
    bonne ; titre préparé, puis confirmé : un avertissement déjà lu par la même personne ne revient pas si rien n'a
    changé, il revient si un de ses faits change, et la trace garde les deux.
  - `@security` : empreinte reçue par une autre personne, sous un autre titre, pour un autre objet, une autre route
    ou une autre ACP, un test chacun : 409 `avertissement_a_lire`, et rien d'écrit ; code de plus de quinze minutes
    au second envoi d'un geste sensible : 403 `code_recent_requis` (cas 5). Défauts à remettre : ne vérifier que la
    présence du champ ; ne comparer que les situations ; oublier la personne, le titre, l'objet, la route ou l'ACP
    dans l'empreinte ; calculer hors du verrou ; calculer l'empreinte sur ce qui est tu ; tenir le premier envoi
    pour une preuve du code récent.
- **Note** : à part de 1.35, déjà pleine. L'empreinte prouve une lecture. Ce n'est ni un droit, ni un secret. Elle
  couvre la route, l'ACP, l'objet, la personne, le titre, le cas, les situations montrées et la demande.

### 1.39 : Dire qui édite et quelle version tourne
- **En tant que** visiteur, **je veux** savoir qui édite KoproGo, sous quelle licence et quelle version tourne,
  **afin de** lire le code exact qui me sert.
- **Exigences** : FR-003, SEC-015, SEC-025, SEC-026
- **Points d'API** : aucun
- **Après** : 0.12, 1.1, 1.43
- **Couches** : écran, CI · **Taille** : S
- **Écran** : `/a-propos`, liée au bas de chaque page : éditeur et mentions légales, « à compléter » tant qu'il n'y
  a rien à écrire ; contact ; licence `AGPL-3.0-only`, droits d'auteur, absence de garantie ; version et lien vers
  le code ; licences tierces ; texte « aide, pas garantie ». Ce texte s'affiche aussi à la première connexion, sans
  case à cocher.
- **Critère** : Étant donné une image construite sur un commit, quand un visiteur sans compte ouvre `/a-propos`,
  alors il lit la version, et le lien mène au code de ce commit exact.
- **Tests** :
  - `@happy` : page lue sans compte, depuis l'accueil puis depuis un écran d'ACP ; première connexion de Nadia, le
    texte « aide, pas garantie » s'affiche et rien n'est à cocher.
  - `@negative` : image construite sans commit : la construction échoue et dit pourquoi, et aucune image ne sort.
  - `@edge` : mentions légales absentes, la page dit « à compléter » ; serveur arrêté, la page s'affiche quand
    même ; seconde connexion de Nadia, le texte ne s'affiche plus d'office et reste sur la page ; 360 px et clavier.
  - `@security` : serveur en marche, puis arrêté, chaque demande du navigateur est relevée : les fichiers de la
    page, aucune vers le serveur d'API, aucune vers un autre site ; le lien vers le code part sans `Referer` ; un
    secret témoin mis dans l'environnement de construction n'est ni dans la page, ni dans l'image. Défauts à
    remettre : mettre une valeur de repli au commit ; charger une ressource d'ailleurs ; laisser partir `Referer` ;
    y écrire l'environnement.
- **Preuves** : `page_publique_sans_reglage`, `page_publique_sans_appel`
- **Note** : la page est décidée par délégation du PO. Le contenu des mentions légales vient de l'ASBL, avant toute
  donnée réelle. Ses deux mutants d'écran sont les premiers : ils se jouent avec le lanceur de 1.43.

### 1.37 : Voir les homonymes avant d'inscrire
- **En tant qu'**administratrice, **je veux** voir les personnes du même nom avant d'en inscrire une, **afin de** ne
  pas créer une seconde fiche.
- **Exigences** : FR-002, SEC-007, SEC-009, SEC-015, SEC-020
- **Points d'API** : aucun nouveau, `POST /personnes`
- **Après** : 1.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : homonymes et leur commune, prendre une fiche ou dire que c'est une autre personne.
- **Critère** : Étant donné une Nadia déjà inscrite, quand Sofia en inscrit une du même nom, alors les homonymes se
  rendent (`homonymes_a_voir`, exemple « homonymes » du contrat) et rien n'est inscrit tant que Sofia n'a pas
  choisi.
- **Tests** :
  - `@happy` : Sofia prend la fiche existante, aucune ne naît ; Sofia dit que c'est une autre personne (exemple
    « une_autre_personne »), une fiche neuve naît.
  - `@negative` : choix qui ne nomme pas tous les homonymes montrés : ils se rendent de nouveau, et rien n'est
    inscrit (cas 4).
  - `@edge` : majuscules, accents et espaces ne distinguent pas deux noms ; homonyme inscrit pendant que Sofia
    choisit : il est montré ; aucun homonyme, l'inscription passe d'un coup ; une fiche effacée ne se montre jamais.
  - `@security` : la commune seule distingue deux homonymes, sans rue, courriel, ni téléphone ; la trace garde les
    identifiants et le choix, sans aucun nom, et s'efface après cinq ans. Défauts à remettre : inscrire sans
    montrer ; montrer une fiche effacée ; écrire le nom dans la trace ; ne pas relire la liste au moment d'inscrire.
- **Preuves** : `homonymes_montres_d_abord` ; mutant M-R-A5-3.
- **Note** : décidé par délégation du PO.

### 1.40 : Préparer la fin d'un titre de syndic
- **En tant qu'**administratrice, **je veux** préparer la fin d'un titre de syndic avant son terme, **afin qu'**une
  autre personne la relise avant qu'elle compte.
- **Exigences** : FR-004, FR-003, FR-008, SEC-003, SEC-009, SEC-014, SEC-018, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres/{titre}/cloture` et `GET /acps/{acp}/titres`
- **Après** : 1.24, 1.33, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` et `/acp/:id/titres` : motif, jour dit par la pièce et sa pièce ; avertissement ;
  fin à confirmer, et depuis quand ; refus d'un seul geste.
- **Critère** : Étant donné Bruno, syndic jusqu'au 31 mars 2028, qui démissionne pour le 30 juin 2027, quand Sofia
  prépare la fin de son titre avec sa lettre, alors la fin attend une autre personne, et Bruno garde tous ses
  pouvoirs.
- **Tests** :
  - `@happy` : fin préparée par Sofia, un test par motif : démission, jugement, décès, dissolution de la société,
    représentant parti, erreur de saisie ; la liste des titres la montre « fin à confirmer » ; Bruno, syndic et
    administrateur, prépare sa propre fin.
  - `@negative` : fin envoyée en un seul geste, un test par motif (cas 5, `titre_insuffisant`, exemple
    « titre_par_une_seule_personne » du contrat) ; syndic nommé par un juge, fin fondée sur une décision d'assemblée
    (cas 1, exemple « seul_le_juge ») ; mandat arrivé à son terme (cas 4) ; démission, puis décès, préparés sans
    pièce, un test chacun (cas 1) ; fin préparée par Nadia (cas 1) : à chaque fois, c'est refusé, aucune fin n'est
    préparée et aucun titre ne change.
  - `@edge` : préparée, pas confirmée : le titre et ses délégations gardent leurs pouvoirs, et l'acte fait
    entre-temps reste ; préparée pour le 30 juin, puis de nouveau pour le 31 juillet : seule la seconde attend ;
    lettre ou jugement qui ne dit aucun jour : préparée sans jour dit ; erreur de saisie : aucun jour demandé ; code
    de quatorze minutes, accepté.
  - `@security` : code de plus de quinze minutes : refusé (`code_recent_requis`), et rien n'est préparé ; le motif
    et la nature du titre se lisent en base, jamais dans ce que l'écran affirme ; aucun autre titre de syndic prêt,
    pour chaque motif, « L'ACP sera sans syndic, et aucun paiement ne partira. » : au premier envoi, 409
    `avertissement_a_lire` (exemple « fin_de_mandat » du contrat) et rien n'est écrit ; au second, avec l'empreinte,
    la fin préparée et sa trace s'écrivent ensemble ; un remplaçant prêt est retiré entre les deux envois :
    l'avertissement revient (règle commune : 1.35) ; un remplaçant prêt aux deux envois : cette phrase n'y est pas.
    Défauts à remettre : tenir une liste de motifs et en oublier un ; clore à la préparation ; ne dire l'ACP sans
    syndic que pour une révocation ; garder deux fins préparées ; ne regarder que le motif, et non d'où vient le
    titre ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `fin_en_un_geste_demission`, `fin_en_un_geste_jugement`, `fin_en_un_geste_deces`,
  `fin_en_un_geste_dissolution`, `fin_en_un_geste_representant_parti`, `fin_en_un_geste_erreur_de_saisie`,
  `rien_avant_la_confirmation`, `syndic_du_juge_intouche`, `acp_sans_syndic_dite`
- **Note** : décidé par délégation du PO : règle T10 du [modèle](../../domaine/modele-de-domaine.md), FR-004.
  « Dissolution » et « représentant parti » sont des motifs à part. Un mandat qui arrive à son terme n'a rien à
  inscrire : 6.1. La révocation par l'assemblée est en 4.21. La confirmation est en 1.41, et l'annonce d'une fin qui
  attend depuis deux jours en 3.17. La lettre et l'acte de décès sont deux natures de pièce toujours privées (3.1).
  Qui peut confirmer les lit : 1.44.

### 1.41 : Confirmer la fin d'un titre de syndic
- **En tant qu'**administratrice, **je veux** confirmer la fin qu'une autre a préparée, **afin que** deux personnes
  l'aient regardée.
- **Exigences** : FR-004, FR-003, FR-008, SEC-003, SEC-009, SEC-014, SEC-018, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 1.23, 1.40
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : motif, jour dit et sorte de pièce, à relire avant de confirmer ; la lettre ou
  l'acte de décès à ouvrir, ou la phrase d'une pièce privée ; avertissement ; ensuite, le titre du remplaçant à
  confirmer ; refus, avec ce qu'il faut faire.
- **Critère** : Étant donné la fin du mandat de Bruno préparée par Sofia le 5 mai 2027 pour le 30 juin, quand Rosa
  la confirme le 7 mai, alors Bruno est syndic jusqu'au 30 juin compris, et plus le lendemain.
- **Tests** :
  - `@happy` : fin confirmée par Rosa, pour chaque motif de 1.40 ; elle lit le motif, le jour dit et la sorte de
    pièce, et peut ouvrir la lettre d'une démission ou l'acte d'un décès ; le titre clos et, au lendemain, celui de
    Claire se lisent côte à côte ; Bruno a préparé sa propre fin, et Rosa la confirme.
  - `@negative` : confirmée par Sofia, qui l'a préparée, tenu la séance, déposé le PV ou la requête, un test chacun
    (cas 5, `titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne » du contrat) ; confirmée par le
    syndic en place, par la personne élue à sa place, ou par le représentant de l'un ou de l'autre, quatre tests
    (cas 5, exemple « titre_pour_soi ») ; confirmée avec un autre motif ou un autre jour que préparé, ou une
    première fin déjà remplacée (cas 4, `etat_change`) : à chaque fois, c'est refusé et le titre ne change pas.
  - `@edge` : sans jour dit, confirmée le 20 mars : syndic jusqu'au 20 compris, heure de Bruxelles, plus le 21 ;
    décès le 10 mai, confirmé le 14 : dernier jour le 14, et le 10 se garde à côté ; jour dit après le terme du
    mandat : le terme ; titre pas encore commencé : il ne commence pas ; deux confirmations ensemble, une seule
    passe ; mandat fini autrement avant : plus rien à confirmer ; un geste du syndic qui attend le verrou pendant la
    confirmation passe le même jour, dans les deux ordres, et le lendemain reçoit 403 `titre_insuffisant` ; accès de
    Bruno fermé par la commande du serveur : son titre reste inscrit.
  - `@security` : la lettre de démission, l'acte de décès et le PV signé s'ouvrent à qui peut confirmer, un test
    chacun ; toute autre pièce de la fin préparée, jugement compris, reste fermée : l'écran dit « Cette pièce est
    privée. Votre titre ne l'ouvre pas. » (exemple « revocation_par_un_juge » de la route `titres`), et le lien
    direct répond 404, comme pour une pièce inconnue ; la base refuse la confirmation par la personne qui a préparé,
    essayée avec le compte de l'application ; la même personne sous un autre titre : même refus ; Rosa prépare, puis
    Sofia prépare de nouveau sous un autre motif : Sofia ne confirme pas, ni comme administratrice, ni comme
    copropriétaire, un test par motif, et une quatrième personne confirme ; code de plus de quinze minutes : refusé
    (`code_recent_requis`) ; session fermée pendant l'attente d'un verrou : 401 `non_connecte`, et le titre reste ;
    aucun autre titre de syndic prêt : au premier envoi, 409 `avertissement_a_lire` (exemple « fin_de_mandat » du
    contrat) et rien n'est écrit ; au second, avec l'empreinte, la fin confirmée et sa trace s'écrivent ensemble ;
    un remplaçant prêt est retiré entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : comparer les titres, et non les personnes ; n'exclure que qui a préparé ; oublier le représentant ;
    ne tenir la règle que dans le code ; ouvrir toute pièce de la fin préparée ; prendre toujours le jour dit ; lire
    l'état avant le verrou ; ne demander le code qu'à la préparation ; ne comparer que l'identifiant de la fin ;
    écrire dès le premier envoi ; croire une empreinte sans tout relire ; garder l'auteur de la première
    préparation.
- **Preuves** : `fin_confirmee_par_une_autre`, `fin_confirmee_par_une_autre_en_base`,
  `syndic_en_place_et_elu_ne_confirment_pas`, `fin_remplacee_non_confirmable`
- **Note** : décidé par délégation du PO, à confirmer par un juriste pour le dernier jour (questions 54 et 57). Le
  premier titre du remplaçant se confirme à part, juste après. L'annonce à tous part dans la même transaction :
  3.17. La passation qui s'ouvre, ou non, se prouve en 6.3, et les délégations qui finissent avec le mandat en 1.9
  et 6.1. Une fin après une décision de l'assemblée se rejoue en 4.21. Que qui peut confirmer lise la lettre ou
  l'acte de décès est décidé par le PO le 2026-12-28 : jusqu'à quand, et avec quelle trace, se prouve en 1.44.

### 1.42 : Relire le compte quand un accès vient de changer
- **En tant que** personne inscrite, **je veux** que rien ne s'ouvre avec un accès qui vient d'être fermé ou changé,
  **afin que** la fermeture vaille aussitôt.
- **Exigences** : FR-002, FR-003, FR-050, SEC-004, SEC-005, SEC-006, SEC-018
- **Points d'API** : aucun
- **Après** : 1.13, 1.14, 1.16, 1.30
- **Couches** : application, adapter · **Taille** : M
- **Écran** : aucun à elle : `/connexion` montre le même refus qu'en 1.1, ou le lien qui ne s'ouvre pas de 1.4.
- **Critère** : Étant donné l'accès de Bruno, fermé pendant qu'une connexion déjà vérifiée attend sa fiche, quand
  elle reprend, alors elle reçoit 401 `connexion_refusee`, et aucune session ne s'ouvre.
- **Tests** :
  - `@happy` : accès de Bruno rouvert par son nouveau lien : il se connecte, et sa session s'ouvre.
  - `@negative` : connexion, et l'autre geste d'abord (cas 5), un test chacun : second facteur retiré, accès fermé :
    c'est refusé, avec la même réponse qu'une connexion ratée, et aucune session ne s'ouvre ; de même pour une
    connexion qui demande un code récent ; usage d'un lien, et les mêmes gestes ou un courriel remplacé d'abord :
    c'est refusé (`champ_invalide`, exemple « lien_inutilisable » du contrat), ni mot de passe, ni session ; second
    facteur préparé, puis activé, et accès fermé d'abord : 401 `non_connecte`, et aucun secret n'est rendu.
  - `@edge` : les mêmes paires, la connexion d'abord : sa session est fermée par l'autre geste ; mot de passe
    oublié, et courriel remplacé, puis accès fermé : le geste d'abord, la réponse reste 202 et aucun lien ne part,
    la demande d'abord, son lien est refusé.
  - `@security` : la règle est celle de 1.30, par la même fonction, un test par état du compte ; la réponse est la
    même pour chaque raison. Défauts à remettre : oublier un des états ; laisser un de ces gestes sans le verrou ;
    créer le lien sans relire ; relire le lien, et pas le compte ; se fier à la session lue avant le verrou ; dire
    pourquoi la connexion est refusée ; écrire ici une seconde règle.
- **Note** : décidé par délégation du PO, à part de 1.30, qui sert dès la première étape. La règle est dans
  l'[architecture, § 4](../architecture.md#ouvrir-une-session-créer-un-lien). Chaque paire se joue à deux
  connexions, dans les deux ordres, sur PostgreSQL. Les mêmes, avec un effacement, se jouent en 3.10.

### 1.43 : Jouer un mutant d'écran
- **En tant que** relecteur, **je veux** qu'un défaut posé dans un écran soit vu par un test, **afin de** savoir que
  les tests d'écran regardent la règle.
- **Exigences** : ADR 0072, SEC-026
- **Points d'API** : aucun
- **Après** : 0.9, 1.1
- **Couches** : CI, harness · **Taille** : S
- **Écran** : aucun, un rapport.
- **Critère** : Étant donné un texte d'écran changé dans une copie du code, quand le gate `mutants` construit les
  pages et joue le test désigné avec Playwright, alors ce test échoue, le mutant est dit tué, et l'arbre de travail
  n'a pas changé.
- **Tests** :
  - `@happy` : un texte changé, que son test voit, puis un texte retiré, un test chacun : le mutant est dit tué, et
    le gate sort en 0 ; le rapport donne le commit et chaque verdict, à côté des mutants du serveur.
  - `@negative` : texte changé que rien ne voit : survivant (code 1) ; pages qui ne se construisent pas, titre de
    test qui n'existe pas, test sans fin, un test chacun : invalide (code 3) : à chaque fois, le gate est rouge et
    nomme le mutant.
  - `@edge` : un mutant désigne un test par son fichier `.spec.ts` et son titre exact : l'extension choisit le
    lanceur ; un mutant qui désigne un test d'écran et un test du serveur : refusé (code 4), tous passent par le même ; deux
    tests désignés, un seul « failed », l'autre « passed » : tué ; un « failed » et un « timedOut » : invalide ;
    texte absent : « failed », et non « timedOut » ; rapport absent, puis illisible : invalide ; passage sans mutant
    d'écran : aucune page construite, aucun navigateur ouvert ; fichier remis après un mutant, pages construites de
    nouveau : le même test est vert.
  - `@security` : le verdict se lit dans le rapport de chaque test, jamais dans le code de sortie de Playwright ; un
    test qui échoue n'est pas rejoué ; les pages et le serveur sont ceux du gate `e2e`. Défauts à remettre : tenir
    tout code de sortie non nul pour un mutant tué ; tenir un test sans fin pour un échec ; rejouer un test jusqu'à
    ce qu'il passe ; jouer les pages d'avant le mutant ; sauter un mutant d'écran sans le dire.
- **Preuves** : `mutant_d_ecran_tue`, `mutant_d_ecran_survivant`, `mutant_d_ecran_invalide`
- **Note** : décidé par délégation du PO, à signer avec l'[ADR 0072](../../adr/0072-mutants-declares.md), § 3. À
  part de 0.9, déjà pleine, et juste avant 1.39, première story qui ancre un mutant d'écran. Les deux lignes d'écran
  de l'autotest de l'ADR se prouvent ici. Qu'un texte absent donne « failed » est déduit de la documentation : cette
  story le mesure. Le catalogue dit quels mutants visent un écran.

### 1.44 : Lire la lettre avant de confirmer la fin d'un mandat
- **En tant qu'**administratrice, **je veux** lire la lettre de démission ou l'acte de décès, **afin de** confirmer
  la fin d'un mandat en sachant ce que dit la pièce.
- **Exigences** : FR-004, FR-040, SEC-001, SEC-003, SEC-009, SEC-012, SEC-014
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/pieces/{piece}` et `GET /acps/{acp}/titres`
- **Après** : 1.41, 3.1
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : lettre ou acte de décès à ouvrir, de la préparation à la confirmation ; ensuite,
  « Cette pièce est privée. Votre titre ne l'ouvre pas. » `/acp/:id/dossier` : la même phrase, pour tous les autres.
- **Critère** : Étant donné la démission de Bruno préparée par Sofia le 5 mai 2027 pour le 30 juin, avec sa lettre,
  quand Rosa ouvre la lettre ce jour-là, alors elle la lit, et sa lecture est tracée ; confirmée le 7 mai, la fin la
  lui ferme dès ce jour.
- **Tests** :
  - `@happy` : Rosa lit la lettre de démission (exemples « demission_a_confirmer » de la route `titres` et
    « lettre_de_demission » de la route `pieces`), puis l'acte de décès de Bruno, déposé par Sofia, un test chacun ;
    elle confirme ensuite ; Claire, syndic depuis le 1er juillet 2027, ouvre la lettre.
  - `@negative` : Rosa rouvre la lettre après sa confirmation ; Paul, du conseil, Lin, puis Karim l'ouvrent, un test
    chacun (cas 3) : à chaque fois, c'est refusé, l'écran dit « Cette pièce est privée. Votre titre ne l'ouvre
    pas. », et le mandat ne change pas.
  - `@edge` : Sofia prépare de nouveau le 6 mai, avec une autre lettre : la première se ferme pour Rosa, la seconde
    s'ouvre ; deux administratrices peuvent confirmer : chacune lit la lettre, et la confirmation de l'une la ferme
    à l'autre ; Rosa confirme, puis renonce, sans l'avoir ouverte, un test chacun : accepté ; mandat arrivé à son
    terme avant la confirmation : la lettre se ferme ; lettre retirée : elle ne s'ouvre plus pour personne, et Rosa
    peut encore confirmer ou renoncer ; Claire demande la lettre le 30 juin : refusé, le 1er juillet, elle l'ouvre ;
    deux lettres déposées, la seconde confirmée : Claire lit les deux ; Bruno, encore syndic, relit sa propre
    lettre.
  - `@security` : chaque lecture de Rosa laisse sa trace : qui, quand, quelle pièce, pour quelle fin, rien du
    contenu, et si la trace ne s'écrit pas, la pièce ne s'ouvre pas ; refusée, la pièce répond 404 `introuvable`,
    mot pour mot comme une pièce inconnue ; une administratrice qui a tenu la séance, qui représente le syndic en
    place, ou qui a préparé la fin sans avoir déposé la lettre, un test chacune : pas de lecture ; une autre pièce
    du dossier, puis une lettre faite pour un litige (donnée d'essai) : fermées à Rosa ; la fin préparée rend
    `piece` à qui peut l'ouvrir et `piece_reservee` aux autres, le titre clos `piece_de_fin` ou
    `piece_de_fin_reservee`, toujours l'un des deux ; accès de Rosa fermé entre deux lectures : la seconde est
    refusée. Défauts à remettre : fermer à la seconde confirmation seulement ; ouvrir toute pièce de la fin
    préparée ; tracer après l'envoi ; ouvrir la lettre au syndic suivant dès la préparation de son titre ; laisser
    ouverte la lettre d'une fin remplacée ; juger le droit une seule fois ; dire que la pièce existe à qui suit le
    lien.
- **Preuves** : `lettre_lue_par_qui_confirme`, `lettre_fermee_a_la_confirmation`, `lettre_tracee_avant_de_s_ouvrir`,
  `lettre_au_syndic_suivant_des_son_titre`
- **Note** : décidé par le PO le 2026-12-28 : qui peut confirmer lit cette pièce, jusqu'à sa confirmation (T10, S1).
  Le détail est décidé par délégation du PO. À part de 1.41, déjà pleine. Lire n'est pas obligatoire, au contraire
  d'un jugement (4.38). Le dépôt de ces deux pièces est en 3.1. Le dossier du syndic suivant, un délégué et un
  dépannage sont en 6.3, la lecture de 90 jours en 6.34, un décès sans successeur en 6.43. Aucune durée de garde
  n'est écrite pour ces pièces : à fixer par l'ASBL (question 61).
