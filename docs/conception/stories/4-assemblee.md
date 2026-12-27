# Epic 4 : Assemblée

Incrément 2. Avant de l'ouvrir : trois entretiens. Le quorum, les majorités et le PV se relisent avant leur
usage réel : voir le [README](README.md#avant-de-commencer).

Le module `assemblee` porte aussi les jugements et les litiges.

### 4.1 : Composer l'ordre du jour
- **En tant que** syndic, **je veux** composer l'ordre du jour, **afin que** chaque point porte la bonne majorité.
- **Exigences** : FR-020, SEC-010, SEC-022
- **Points d'API** : `POST /acps/{acp}/assemblees`, `GET /acps/{acp}/assemblees`, `GET /acps/{acp}/assemblees/{assemblee}`, `POST /acps/{acp}/assemblees/{assemblee}/points`
- **Après** : 3.5
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id` et `/acp/:id/assemblees/:id` : assemblées à venir et passées, sans leurs points, puis les
  points à l'ouverture de l'une d'elles, brouillon, points d'office, majorité affichée et pas modifiable ; aucune
  assemblée encore.
- **Critère** : Étant donné « Refaire la toiture », de nature « travaux aux parties communes », alors le produit
  affiche deux tiers, et personne ne peut le changer.
- **Tests** :
  - `@happy` : assemblée ordinaire avec ses points d'office : comptes, deux budgets, commissaire aux comptes,
    évaluation des contrats ; puis la toiture et la nomination du syndic.
  - `@negative` : point sans nature (cas 4) ; point sans texte (cas 4) : à chaque fois, c'est refusé et l'ordre du
    jour ne change pas.
  - `@edge` : un test par nature de la liste fermée du contrat, sa majorité écrite à la main dans le test : plus de
    la moitié des voix pour les comptes, les deux budgets, nommer ou révoquer le syndic, nommer le conseil ou le
    commissaire, le mandat du comptable, les travaux imposés ou conservatoires, le contrat lié au syndic, une
    délégation du syndic, un engagement au-delà du mandat et toute autre décision ; deux tiers pour les statuts sur
    la jouissance, les travaux aux parties communes, le seuil de mise en concurrence, les travaux aux parties
    privatives et une mission du conseil ; quatre cinquièmes pour les autres statuts, la répartition des charges, la
    destination, la reconstruction partielle, l'achat ou la vente d'un immeuble commun, la division ou la réunion de
    lots, la démolition motivée et la renonciation à la réserve ; l'accord de tous pour les quotités, la démolition
    sans motif légal et la dissolution ; deux budgets annexés, l'ordinaire et l'extraordinaire, chacun a son point ;
    l'évaluation des contrats est un point d'information, sans majorité, et l'écran dit qu'il ne se vote pas ;
    période du ROI proche sans assemblée : Bruno lit l'assemblée ordinaire à tenir, la fin de cette période et
    l'étape proposée, puis, l'assemblée tenue, plus rien.
  - `@security` : une majorité envoyée par l'écran est refusée ; Karim ne compose rien ; un point nommé `=1+1`, puis
    un point avec une balise, s'affichent tels quels. Défauts à remettre : ignorer le champ inconnu ; afficher
    l'intitulé sans l'échapper ; ranger une nature dans une autre majorité.
- **Note** : `convocation`, `president` et `secretaire` se lisent dans l'assemblée une fois écrits par 4.4 et 4.5.
  Reporter une assemblée avant l'envoi, ou ajouter un point après, est en 4.19. Le nombre de jours qui rend la
  période « proche » n'est écrit nulle part : le Product manager le donne avant cette story.

### 4.2 : Proposer un point
- **En tant que** copropriétaire ou membre du conseil, **je veux** proposer un point, **afin que** l'assemblée en parle.
- **Exigences** : FR-020, SEC-003
- **Points d'API** : `POST /acps/{acp}/propositions`
- **Après** : 4.1
- **Couches** : toutes · **Taille** : S
- **Écran** : `/acp/:id` : proposer un point ; proposition reçue, ou reportée à l'assemblée suivante, avec la raison
  et la date limite dépassée.
- **Critère** : Étant donné une proposition de Nadia reçue trop tard, alors elle passe à l'assemblée suivante et
  Nadia le sait.
- **Tests** :
  - `@happy` : proposition de Nadia inscrite à l'ordre du jour ; Paul, sous son titre du conseil, propose au nom du
    conseil, et l'ordre du jour le dit.
  - `@negative` : proposition sans texte (cas 4) ; proposition d'Omar dans une ACP où aucun titre ne le place (cas
    1) : c'est refusé et rien n'est inscrit.
  - `@edge` : reçue exactement trois semaines avant la période, elle est à l'ordre du jour ; reçue un jour plus
    tard, elle passe à l'assemblée suivante, et la réponse dit la date limite (exemple « assemblee_suivante » du
    contrat).
  - `@security` : Nadia, qui n'est pas au conseil, ne propose pas en son nom ; ni le commissaire, ni un délégué ne
    proposent. Défaut à remettre : croire le « au nom du conseil » envoyé par l'écran, sans regarder le titre.

### 4.3 : Demander une assemblée
- **En tant que** copropriétaire, **je veux** demander une assemblée avec d'autres, **afin de** ne pas dépendre
  du syndic.
- **Exigences** : FR-025, FR-004, SEC-002, SEC-003, SEC-014, SEC-020, SEC-029
- **Points d'API** : `POST /acps/{acp}/requetes`
- **Après** : 4.9, 2.7, 1.35, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id` et `/acp/:id/assemblees/:id` : choisir les cosignataires dans la liste des participants ;
  quotités réunies et ce qui manque ; avertissement sous un cinquième, puis « sous le seuil » ; échéance de trente
  jours chez Bruno ; jour où l'on peut convoquer, chez les signataires.
- **Critère** : Étant donné la requête de Nadia et Paul, 320 quotités, restée trente jours sans convocation, alors
  Nadia convoque sur les points de la requête, tient la séance et dépose le PV.
- **Tests** :
  - `@happy` : requête signée déposée par Nadia, avec la date où le syndic a reçu le recommandé, puis convocation par
    le syndic.
  - `@negative` : requête sans sa pièce signée (cas 4) ; requête à 160 quotités, trente et un jours passés : Nadia
    convoque (cas 1, exemple « requete_sous_le_seuil » du contrat) : à chaque fois, c'est refusé, aucune requête
    n'est inscrite et rien ne part.
  - `@edge` : aux Bornes, L1 et L2 à 200 juste, sans avertissement, puis L1 à 199, avec, et « sous le seuil » ;
    trentième jour, Nadia ne convoque pas encore, trente et unième, Nadia convoque ; titre voté à cette assemblée et
    préparé pour confirmation : Sofia a déposé la requête, Rosa le confirme ; recommandé reçu par Bruno le 1er
    avril, requête déposée le 5 : les trente jours courent depuis le 1er ; liste des participants déjà demandée pour
    cette requête, elle n'est pas demandée une seconde fois.
  - `@security` : une personne qui n'a pas signé ne dépose pas la requête et ne convoque pas ; la requête déposée ne
    se modifie pas ; la requête nomme Claire comme syndic, avec son adresse et son courriel : Paul et Bruno relisent
    la requête et l'assemblée sans eux ; Nadia ne lit pas les noms à convoquer, mais demande la liste des
    participants ; le PV transmis, ce droit s'éteint ; Sofia, qui a déposé la requête, ne confirme pas ce titre
    (`titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne » du contrat) ; cosignataire inconnu et
    cosignataire d'une autre ACP reçoivent le même refus (`regle_non_respectee`, exemple « cosignataire_refuse ») ;
    Bruno lit son échéance, les signataires le jour où ils peuvent convoquer, et Lin ni l'une ni l'autre ; Nadia
    seule, 160 quotités sur 200 : au premier envoi, 409 `avertissement_a_lire` (exemple « requete » du contrat) et
    rien n'est écrit ; au second, avec l'empreinte, la requête, « sous le seuil », et sa trace s'écrivent ensemble ;
    ses quotités changent entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : laisser convoquer tout copropriétaire dès le trente et unième jour ; rendre le point tel qu'il a été
    envoyé ; ne pas garder qui a déposé la requête ; dire laquelle des deux raisons ; rendre ces dates à tout
    copropriétaire ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : que la personne qui a signé dépose elle-même la requête est validé par le PO. La preuve du cinquième
  par la requête signée est à confirmer par un juriste. Un point hors de la requête, ajouté par qui convoque,
  avertit à l'envoi : 6.2.

### 4.15 : Donner ou retirer son accord au courriel
- **En tant que** copropriétaire, **je veux** dire si l'on peut me convoquer par courriel, **afin de** choisir et de
  changer d'avis.
- **Exigences** : FR-021, FR-004, SEC-001, SEC-005, SEC-007, SEC-029
- **Points d'API** : `PUT /acps/{acp}/accord-courriel`
- **Après** : 3.5, 1.14, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/moi` : accord au courriel, par ACP, sa pièce, le jour ; retrait ; accord sans pièce, avertissement,
  puis « accord écrit à joindre ».
- **Critère** : Étant donné Nadia, sans accord, quand elle dépose son accord écrit, alors il est inscrit avec le
  jour et son nom, et il vaut pour les convocations suivantes de cette ACP.
- **Tests** :
  - `@happy` : accord déposé avec sa pièce, puis retiré sans pièce ; le jour et l'auteur de chaque choix restent
    lisibles par Nadia.
  - `@negative` : accord sans dire oui ou non (cas 4, `champ_invalide`, exemple « accepte_absent » du contrat) ;
    accord déposé par Bruno au nom de Nadia (cas 1) : à chaque fois, c'est refusé et l'accord d'avant ne change pas.
  - `@edge` : refus déposé sans avoir jamais accepté, inscrit sans pièce ni avertissement ; accord avec sa pièce,
    sans avertissement ; accord « accord écrit à joindre », puis sa pièce : la mention part ; accord donné aux
    Tilleuls, rien ne change au Parc ; retrait, puis nouvel accord avec une nouvelle pièce, le dernier choix vaut ;
    courriel à confirmer, l'accord s'inscrit et l'écran dit que la convocation part en recommandé d'ici là.
  - `@security` : personne ne dépose ni ne retire l'accord d'une autre, pas même Bruno ; Omar ne lit pas l'accord de
    Nadia ; accord donné et accès de Nadia fermé, à deux connexions : la fermeture d'abord, 401 `non_connecte` et
    rien n'est écrit, l'accord d'abord, il s'inscrit, puis prend fin avec l'accès ; accord de Lin sans son écrit :
    au premier envoi, 409 `avertissement_a_lire` (exemple « accord_courriel » du contrat) et rien n'est écrit ; au
    second, avec l'empreinte, l'accord, « accord écrit à joindre », et sa trace s'écrivent ensemble ; un accord avec
    sa pièce est inscrit entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : accepter une personne envoyée par l'écran ; remplacer l'ancien choix au lieu d'en ajouter un ; se
    fier à la session lue avant les verrous ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : décidé par délégation du PO. Que l'accord se retire sans écrit est à confirmer par un juriste.

### 4.4 : Convoquer
- **En tant que** syndic, **je veux** convoquer dans les formes, **afin que** l'assemblée soit valable.
- **Exigences** : FR-021, FR-046, FR-050, SEC-009, SEC-015, SEC-018, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/convocation`
- **Après** : 4.1, 4.15, 1.14, 1.35, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : aperçu avec le canal de chacun, envoi, ce qui est à poster ;
  avertissement, qui regroupe tout ; « Pourquoi c'est urgent », montré seulement sous quinze jours ; courriel
  refusé ; assemblée prévue après la fin du mandat, dit à Bruno.
- **Critère** : Étant donné Nadia, qui a déposé son accord au courriel, et Omar non, quand Bruno demande l'aperçu, alors
  il lit la convocation et le canal de chaque personne, et rien ne part. Quand il l'envoie, Nadia a son courriel et le
  recommandé d'Omar est prêt à poster.
- **Tests** :
  - `@happy` : aperçu, puis envoi vingt jours avant ; affiche pour les occupants prête, avec la date ; la convocation
    dit si l'on participe à distance et reste lisible par chacun, avec sa date d'envoi.
  - `@negative` : convocation par Bruno, son mandat échu la veille (cas 1, `titre_insuffisant`, exemple
    « mandat_echu » du contrat) ; seconde convocation de la même assemblée (cas 4) ; motif d'urgence envoyé vide
    (cas 4) : à chaque fois, c'est refusé, rien ne part, et ni la convocation, ni l'ordre du jour ne changent.
  - `@edge` : exactement quinze jours et les deux budgets, aucun avertissement ; quatorze jours et un seul des deux
    budgets : un seul avertissement dit les deux faits ; assemblée prévue après le dernier jour du mandat : l'aperçu
    le dit (exemple « apres_le_mandat »), sans bloquer, et ce n'est pas un avertissement ; urgence dite, elle est
    dans la convocation, non dite, la convocation part sans elle ; courriel refusé par le serveur, le document
    papier est proposé ; lot en indivision, son mandataire est convoqué ; courriel à confirmer, ou confirmé sans
    accord déposé, la convocation part en recommandé ; accord déposé, la suivante part par courriel ; accord retiré
    après l'envoi, la convocation partie reste valable ; délai respecté, l'urgence n'est pas demandée ; accès de
    Nadia fermé puis rouvert avec un nouveau courriel confirmé, elle est convoquée en recommandé dans chacune de ses
    ACP, jusqu'à un nouvel accord dans chacune ; point ajouté et convocation, à deux connexions, dans les deux
    ordres : la convocation d'abord, le point demande l'avertissement de 4.19, le point d'abord, elle le porte.
  - `@security` : Karim ne convoque pas ; après un retrait de son second facteur, Bruno ne convoque pas avec son
    seul mot de passe, puis convoque une fois le nouveau préparé ; aucune adresse d'une autre personne n'est
    visible ; envoi quatorze jours avant : au premier envoi, 409 `avertissement_a_lire` (exemple « convocation » du
    contrat) et rien n'est écrit ; au second, avec l'empreinte, la convocation et sa trace s'écrivent ensemble ;
    l'ordre du jour change entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : rendre l'adresse dans la liste des destinataires de l'aperçu ; traiter « pas de second facteur »
    comme « second facteur passé » ; garder l'accord après une fermeture, ou ne le finir que dans la première ACP ;
    tenir un courriel confirmé pour un accord ; lire l'ordre du jour, ou l'état de l'assemblée, avant le verrou ;
    écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `convocation_quinze_jours` ; mutant M-R-G1-1.
- **Note** : convoquer et ajouter un point prennent le verrou de l'ACP. La convocation ne relit pas la session de
  qui agit : elle n'ouvre qu'une lecture bornée, ou à qui a déjà un titre, et ne détruit rien. Donner ou retirer son
  accord est en 4.15. Les noms à convoquer, lus par qui convoque sans syndic, se prouvent en 6.2, et l'adresse pour
  un recommandé en 6.29. Une seconde séance trop proche est en 4.13, un point hors de la requête ou sans syndic en
  6.2.

### 4.19 : Reporter une assemblée, ou ajouter un point tard
- **En tant que** syndic, **je veux** changer une assemblée déjà préparée ou déjà convoquée, **afin de** ne pas en
  recommencer une autre.
- **Exigences** : FR-020, FR-008, SEC-003, SEC-009, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees` et `POST
  /acps/{acp}/assemblees/{assemblee}/points`
- **Après** : 4.4, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : reporter, avec les points repris ; ancienne assemblée, « remplacée », avec
  un lien vers la nouvelle ; point ajouté après l'envoi : avertissement, puis « ajouté après l'envoi ».
- **Critère** : Étant donné une assemblée préparée et pas encore convoquée, quand Bruno la reporte au 20 avril,
  alors ses points passent dans la nouvelle, dans le même ordre, et l'ancienne reste lisible, marquée remplacée.
- **Tests** :
  - `@happy` : assemblée reportée avant l'envoi ; point « repeindre le hall » ajouté en séance, après avertissement,
    marqué « ajouté après l'envoi », puis voté.
  - `@negative` : report d'une assemblée déjà convoquée (exemple « deja_convoquee » du contrat, cas 2) ; report
    d'une assemblée déjà remplacée (cas 4, `etat_change`) ; report par Nadia, qui ne la tient pas (cas 1,
    `titre_insuffisant`) : à chaque fois, c'est refusé et aucune assemblée ne change.
  - `@edge` : point ajouté avant l'envoi, ni avertissement, ni mention ; report, ni avertissement, ni annonce ;
    aucun point n'est perdu ni doublé ; reporter et convoquer, à deux connexions, dans les deux ordres : un seul des
    deux passe.
  - `@security` : sans syndic, Paul reporte l'assemblée qu'il avait préparée : l'ancienne n'ouvre plus aucun nom ni
    aucune adresse, la nouvelle les ouvre ; point ajouté après l'envoi : au premier envoi, 409
    `avertissement_a_lire` (exemple « point_ajoute » du contrat) et rien n'est écrit ; au second, avec l'empreinte,
    le point et sa trace s'écrivent ensemble ; le texte du point change entre les deux envois : l'avertissement
    revient (règle commune : 1.35). Défauts à remettre : garder l'accès tiré de l'ancienne ; laisser reporter toute
    personne qui lit l'assemblée ; lire son état avant le verrou de l'ACP ; ajouter le point sans la mention ;
    croire une empreinte sans tout relire.
- **Preuves** : `assemblee_remplacee_n_ouvre_rien`.
- **Note** : décidé par délégation du PO. Une assemblée convoquée ne se reporte pas dans la 0.1.0 : on en convoque
  une autre. Les noms lus sans syndic se prouvent en 6.2, l'adresse en 6.29.

### 4.5 : Ouvrir la séance
- **En tant que** secrétaire de séance, **je veux** que présents et procurations soient notés, **afin de** savoir
  si l'assemblée peut délibérer.
- **Exigences** : FR-022, SEC-002, SEC-003, SEC-010, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/ouverture`
- **Après** : 4.4, 2.3, 2.5, 1.35, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : présences, procurations, quorum en têtes et en quotités ; quorum manqué et
  première date possible ; avertissement, puis séance tenue « sans quorum » ; procuration en trop, ou donnée au
  syndic.
- **Critère** : Étant donné Bruno, Lin et Nadia seuls, avec 540 quotités mais trois têtes sur six, alors le quorum
  est manqué, la phrase le dit avec ces nombres, le produit donne la première date possible d'une seconde séance, et
  celle du jour peut se tenir après avertissement, « sans quorum ».
- **Tests** :
  - `@happy` : Bruno, Nadia, Paul et Omar, quatre sur six et 660 quotités, atteint ; Le Parc, le promoteur seul avec
    800 quotités, atteint par trois quarts ; président et secrétaire gardés ; Bruno, Lin et Nadia seuls : la séance
    s'ouvre après avertissement, et ses décisions portent « sans quorum ».
  - `@negative` : personne notée présente et représentée (cas 4) ; même lot noté deux fois (cas 4) ; ouverture par
    Nadia, qui ne tient pas la séance (cas 1) : à chaque fois, c'est refusé et la séance n'est pas ouverte.
  - `@edge` : exactement la moitié des têtes, avec 540 quotités, manqué ; aux Bornes, L4, L5 et L7 à L10, six têtes
    sur onze et 500 quotités tout juste, atteint ; L1, L2, L4, L6 et L7 à L9, sept têtes et 499 quotités, manqué ;
    aux Bornes, exactement 750 quotités et quatre têtes sur onze, manqué, car il en faut plus des trois quarts ;
    après un acte modificatif, les quotités sont celles du jour de la séance ; mandataire du lot C2 changé après la
    convocation, le nouveau est noté présent et la convocation reste valable ; procuration notariée durable, elle
    vaut encore à l'assemblée suivante ; mandataire d'un absent sans compte, son nom suffit ; plus de trois
    procurations, les voix du mandataire comprises : aux Bornes, L6 porte L2 et L7 à L11, 49, 1 et 50, soit 100 voix
    sur 1 000, aucun avertissement ; L1 à 198 et L2 à 2, 101 voix, avertissement, et ces voix comptent ; trois
    procurations au-delà de 10 %, aucun ; procuration donnée à Bruno, syndic : notée, ses voix ne comptent pas ;
    personne qui préside sans être copropriétaire, avertissement ; lot suspendu, compté dans le quorum ; ce lot, ou
    une indivision, change le quorum : l'avertissement se rend (`avertissement_a_lire`, exemple « quorum » du
    contrat), puis la séance s'ouvre avec sa trace, et s'il n'y change rien, aucun ; procuration durable à une
    personne effacée avant l'ouverture : elle ne compte pas au quorum, et le mandant en donne une autre, acceptée.
  - `@security` : une personne d'une autre ACP citée parmi les présents est refusée comme une personne inconnue ; un
    quorum envoyé par l'écran est refusé (cas 4) ; quorum manqué : au premier envoi, rien n'est écrit, au second,
    avec l'empreinte, la séance et sa trace s'écrivent ensemble, une présence changée entre les deux,
    l'avertissement revient (règle commune : 1.35) ; la personne qui ouvre la séance est gardée avec elle : 4.9 s'en
    sert ; procuration, puis présence notée, pour une fiche effacée : c'est refusé, « fiche_effacee », et rien ne
    change. Défauts à remettre : chercher la personne citée sans regarder l'ACP ; garder le titre employé sans la
    personne ; ne regarder la fiche qu'au dépôt de la procuration ; ne la regarder qu'au vote ; ouvrir sans la
    mention « sans quorum » ; compter les voix portées par le syndic ; oublier les voix du mandataire dans les dix
    pour cent.
- **Preuves** : `moitie_des_tetes_ne_suffit_pas`, `moitie_des_quotites_suffit`, `trois_quarts_exactement_manque`,
  `tetes_et_quotites_ensemble`, `quatrieme_procuration_au_dela_de_dix_pour_cent`, `dix_pour_cent_exactement_permis`,
  `syndic_sans_procuration` ; mutants M-R-G5-1, M-R-G5-2, M-R-G5-3, M-R-G5-4, M-R-G8-1, M-R-G8-2, M-R-G8-3.
- **Note** : le lot suspendu compté dans le quorum est à confirmer par un juriste. Ce qu'une décision « sans
  quorum » donne comme titre est en 4.17 et 4.18.

### 4.6 : Noter une arrivée ou un départ
- **En tant que** secrétaire de séance, **je veux** noter qui arrive et qui part, **afin que** la majorité reste
  juste.
- **Exigences** : FR-022, FR-023, SEC-007, SEC-009
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/presences`
- **Après** : 4.5, 4.7
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : arrivée, départ, et les voix présentes après chacun.
- **Critère** : Quand Lin arrive à 20 h 20, après le vote de la toiture, alors 5 personnes et 850 quotités sont là, Lin
  vote les points suivants, et le quorum constaté à l'ouverture ne change pas.
- **Tests** :
  - `@happy` : arrivée de Lin ; départ d'Omar entre deux votes, le second se calcule sans son vote.
  - `@negative` : arrivée d'une personne déjà là (cas 4) ; départ d'une personne absente (cas 4) ; mouvement après
    le PV signé (cas 2) : à chaque fois, c'est refusé et les présences ne changent pas.
  - `@edge` : départ du mandataire de trois absents, le quorum reste acquis et les votes suivants se calculent sans
    leurs voix ; arrivée avec une procuration, les voix de l'absent comptent dès le vote suivant ; arrivée, puis
    départ noté, un test chacun, et vote, à deux connexions, dans les deux ordres : la majorité se calcule avec ceux
    qui étaient là au moment du vote.
  - `@security` : une présence ne change jamais sans mouvement tracé, même en base ; la personne qui note chaque
    mouvement est gardée avec lui. Défauts à remettre : remplacer la ligne de présence au lieu d'ajouter un
    mouvement ; garder le dernier auteur seul ; lire les présences avant le verrou de l'ACP.
- **Preuves** : `quorum_constate_une_fois`, `majorite_de_ceux_qui_sont_la` ; mutants M-R-G17-1, M-R-G17-2.
- **Note** : une présence ou une heure mal notée se corrige en 4.14.

### 4.7 : Voter
- **En tant que** copropriétaire, **je veux** que mon vote compte pour ma quote-part, **afin que** la décision
  soit juste.
- **Exigences** : FR-023, SEC-002, SEC-003, SEC-010, SEC-023, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote`
- **Après** : 4.5, 1.35, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : vote par point ; « Mettre les lignes encore vides à : Pour, Contre,
  S'abstient », trois boutons de même poids, aucun choisi d'avance ; voix comptées, adopté ou refusé avec le
  calcul ; « Blanc ou nul », ligne par ligne ; avertissement avant d'inscrire le résultat ; vote sans droit, avec
  les deux résultats ; vote corrigé.
- **Critère** : Étant donné la toiture, Bruno, Nadia et Paul pour, 510 voix, et Omar contre, 150, alors elle est
  adoptée, car deux tiers de 660 font 440.
- **Tests** :
  - `@happy` : majorité absolue, deux tiers, puis quatre cinquièmes aux Bornes, 800 contre 200, adopté.
  - `@negative` : point absent de l'ordre du jour (cas 4) ; point d'information (cas 4, exemple
    « point_d_information » du contrat) ; vote d'une personne sans titre dans l'ACP (cas 1) ; vote d'une personne
    absente (cas 4) : à chaque fois, c'est refusé et aucune voix n'est notée.
  - `@edge` : aux Bornes, égalité à 241, refusée ; L3 pour, 241, et L5 contre, 240, adopté d'une voix ; 440 contre
    220, adopté ; 439 contre 221, refusé ; L1 et L5 pour, 439, et L4 contre, 220, refusé, car deux tiers de 659 font
    439 et un tiers, et il faut 440 ; quatre cinquièmes, L3 à L10 pour, 790, et L1 et L2 contre, 200, refusé, car il
    faut 792 ; abstentions ignorées ; aucune voix émise, refusé ; bulletin « Blanc ou nul », noté à part et hors du
    calcul, comme une abstention, et le résultat est le même ; deux tiers exactement, ou le plafonnement en décide
    (4.8) : l'avertissement se rend (exemple « resultat_du_vote »), puis le résultat s'inscrit avec sa trace ; Omar
    noté contre, puis les lignes vides mises à pour : Omar reste contre, et un lot suspendu reste vide ; contrat de
    Nadia : 350 voix contre 310 avec elle, 190 contre 310 sans elle : « refusé », après avertissement, et les deux
    résultats se lisent ; vote de C2, suspendu : noté, ses 150 voix ne comptent pas, et aucun avertissement si le
    résultat reste le même ; 510 voix sur 660, aucun ; quatrième procuration : avertissement seulement si le
    résultat en dépend ; vote corrigé sans motif : inscrit, « motif non donné » ; envoi rejoué après une coupure, un
    seul vote ; même envoi avec d'autres votes, refusé (`etat_change`, exemple « cle_deja_servie » du contrat) ;
    vote corrigé avant le PV signé, la trace reste ; désignation du mandataire de C2 finie, le lot resté partagé est
    suspendu ; C2 à un seul titulaire, sans droit partagé, il vote sans désignation.
  - `@security` : une majorité ou un résultat envoyé avec le vote est refusé (cas 4) ; les voix de Bruno ne comptent
    jamais sur son contrat de syndic, même après avertissement ; le résultat change entre les deux envois :
    l'avertissement revient ; un lot ne vote pas deux fois ; seule la personne qui tient la séance relit les
    bulletins et le nom des votants, jusqu'au PV transmis, ni Nadia, ni Paul au titre du conseil, ni Sofia en
    dépannage ; avant le PV transmis, le résultat d'un point se lit comme les présences, par les mêmes personnes ;
    la personne qui note chaque vote est gardée avec lui, même si le vote est corrigé ensuite ; une fois sa
    désignation finie, l'ancien mandataire de C2 ne vote plus pour ce lot ; procuration durable à une personne
    effacée entre l'ouverture et un vote : aucune voix par elle, et le quorum reste acquis ; pendant la recherche
    d'un effacement (3.13), un vote est demandé : aucune ligne. Défauts à remettre : citer dans un vote une personne
    d'une autre ACP et lire son nom en retour ; rendre les bulletins en dépannage ; les rendre au conseil ; rendre
    le résultat à tout copropriétaire avant le PV transmis ; remplacer l'auteur d'un vote par celui de sa
    correction ; laisser voter l'ancien mandataire ; suspendre aussi le lot d'un seul titulaire ; ne regarder la
    fiche qu'à l'ouverture ; ouvrir les votes à la portée de cette recherche ; compter des voix sans droit parce que
    l'avertissement est lu ; arrondir un seuil vers le bas ; mettre trois quarts à la place de quatre cinquièmes.
- **Preuves** : `resultat_vient_des_bulletins`, `depannage_sans_bulletins`, `correction_laisse_une_trace`,
  `lot_sans_mandataire_suspendu`, `egalite_refusee`, `deux_tiers_exactement_adoptes`, `deux_tiers_sans_arrondi`,
  `abstention_hors_du_calcul`, `prestataire_ecarte_de_sa_mission` ; mutants M-SEC-010-2, M-SEC-023-2, M-SEC-023-4,
  M-R-B3-1, M-R-G9-1, M-R-G9-2, M-R-G9-3, M-R-G10-1, M-R-G11-1.
- **Note** : deux tiers exactement suffisent, à confirmer par un juriste. Noter à part le blanc ou nul est décidé
  par délégation du PO. La désignation finie vient ici de données d'essai : sa fin se prouve en 6.30. Un vote et un
  mouvement envoyés ensemble sont en 4.6, un vote corrigé et le PV signé en 4.9. Un vote sans droit se note et ne
  compte pas (PO, 2026-12-27).

### 4.8 : Compter les votes particuliers
- **En tant que** petit copropriétaire, **je veux** que la loi me protège du plus gros, **afin que** ma voix compte.
- **Exigences** : FR-023, SEC-010
- **Points d'API** : aucun nouveau, celui de 4.7
- **Après** : 4.7, 2.6
- **Couches** : domain, écran · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : voix plafonnées et pourquoi ; vote réservé à certains lots ; unanimité
  manquée.
- **Critère** : Étant donné le promoteur du Parc, 800 voix contre 120 aux autres présents, alors il vote pour 120.
- **Tests** :
  - `@happy` : plafonnement ; vote réservé aux lots qui paient l'ascenseur : aux Tilleuls, G1 et G2 n'y votent pas,
    et Bruno y compte pour 160 voix sur 940, pas 190 sur 1 000 ; unanimité des 1 000 voix des Tilleuls.
  - `@negative` : unanimité des seuls présents pour changer les quotités : le calcul dit « refusé » et les quotités
    ne changent pas ; voix plafonnées envoyées par l'écran (cas 4) : c'est refusé et rien n'est noté.
  - `@edge` : promoteur seul présent, zéro voix, rien n'est adopté, et l'avertissement de 4.7 se rend ; après un
    départ, le plafond du vote suivant se calcule avec ceux qui restent.
  - `@security` : le plafond s'applique aussi aux voix reçues par procuration : au Parc, le promoteur, 800, porte un
    absent de 20, six autres sont présents, 120, et il vote pour 120, pas 140 ; avant le PV transmis, `exclus` et
    `plafonnes` se lisent comme les présences, par les mêmes personnes. Défauts à remettre : plafonner avant
    d'ajouter les procurations ; rendre les voix plafonnées à tout copropriétaire ; compter les garages dans le vote
    de l'ascenseur.
- **Preuves** : `plafond_apres_les_procurations`, `plafond_compte_les_autres_seuls`, `vote_reserve_a_qui_paie`,
  `unanimite_absents_compris` ; mutants M-R-G7-1, M-R-G7-2, M-R-G7-bis-1, M-R-G16-1.

### 4.9 : Rédiger et transmettre le PV
- **En tant que** syndic, **je veux** un PV tiré des votes, **afin qu'**il soit exact.
- **Exigences** : FR-024, FR-004, FR-046, SEC-007, SEC-009, SEC-014, SEC-020, SEC-022, SEC-023, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal`, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.7, 4.14, 1.23, 1.35, 1.36, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : PV à relire, à imprimer, à signer, transmis et quel jour ; retard ; PV
  périmé par une correction, à rédiger de nouveau ; mon vote ; à remettre sur papier. `/titres` : titre à confirmer,
  refusé à qui l'a préparé.
- **Critère** : Quand le PV signé est déposé, alors les décisions entrent au registre et partent à tous, et les bulletins
  se ferment : chacun lit les totaux, les noms des votes contre et des abstentions, et son seul vote.
- **Tests** :
  - `@happy` : votes relus par Bruno, PV complet, imprimé avec l'empreinte de la chaîne, signé, transmis ; Nadia relit
    son vote « pour » ; Bruno et Paul voient qu'il faut remettre le PV à Omar sur papier, sans son adresse.
  - `@negative` : signature sans la pièce signée (cas 4, exemple « pv_absent » du contrat) ; PV signé déposé avant
    d'avoir été rédigé (cas 4) ; signature d'un texte qu'une correction a périmé (cas 4, `etat_change`, exemple
    « pv_perime ») ; correction d'une présence ou d'un vote après le dépôt (cas 2) ; second titre pour une
    nomination déjà inscrite (cas 4, exemple « titre_deja_inscrit » de la route `titres`) : à chaque fois, c'est
    refusé et le PV reste comme il était.
  - `@edge` : la signature nomme le document signé : après deux corrections, seul le dernier texte se signe ; vote
    blanc ou nul, le PV ne nomme personne ; mandat voté pour plus de trois ans, l'avertissement se rend à la
    signature, puis le PV et sa trace s'écrivent ensemble (exemple « titre_de_syndic » de la route `signature`) ; PV
    resté sans dépôt au départ de Bruno : une administratrice le dépose, une autre inscrit Claire, puis Claire
    dépose le PV dans l'assemblée, sans second titre ; trentième jour, aucune alerte, trente et unième, le retard
    est signalé ; copropriétaire parti avant la fin, le PV se dépose sans sa signature ; Nadia relit le vote donné
    par son mandataire ; une nomination votée prépare le titre, que Sofia confirme en lisant ce seul PV ; Sofia a
    déposé le PV, Rosa confirme le titre ; nom d'Omar corrigé après la signature (1.22), le PV garde le nom
    d'alors ; PV rédigé de nouveau, avec une autre personne élue, pendant que la signature attend une fiche : 409
    `etat_change`, et rien n'est signé ; présence corrigée, puis vote corrigé, un test chacun, et PV signé, à deux
    connexions, dans les deux ordres : la signature d'abord, la correction est refusée, la correction d'abord, la
    signature est refusée (409 `etat_change`) et le PV se rédige de nouveau ; PV rédigé de nouveau et PV signé, de
    même : la signature d'abord, la rédaction est refusée, la rédaction d'abord, la signature l'est (409
    `etat_change`).
  - `@security` : un PV validé ne se modifie pas, même par le syndic ; avant le PV transmis, Nadia ne lit aucun vote
    nommé ; ensuite, ni Bruno, ni Sofia en dépannage ne lisent qui d'autre a voté pour ; une balise dans un point ne
    change pas le document imprimé et n'appelle rien ; qui a ouvert la séance, noté une présence ou un vote, produit
    le PV, l'a signé ou a déposé sa pièce ne confirme pas le titre qu'il prépare (`titre_insuffisant`, exemple
    « titre_prepare_par_la_meme_personne » du contrat), un test par geste ; inscrire ce titre sans citer sa
    préparation reçoit le même refus ; le PV transmis, aucun bulletin ne se lit plus, par personne, même avec une
    page de séance restée ouverte ; signataire effacé entre la séance et la signature : il est cité, le PV passe et
    sa fiche ne change pas. Défauts à remettre : laisser les bulletins ouverts après le PV ; rendre le `mon_vote`
    d'une autre personne ; ne regarder que le dépôt du PV ; ne chercher le lien que par le titre cité ; ne pas
    relire l'état de l'assemblée ; refuser un signataire effacé ; ne pas relire le PV sous les verrous ; verrouiller
    la nouvelle fiche après l'ACP ; lire l'état du PV avant le verrou, pour une correction, puis pour une
    rédaction ; signer sans comparer le document ; nommer un blanc parmi les abstentions.
- **Preuves** : `bulletins_fermes_apres_le_pv`, `mon_vote_est_le_mien`, `document_echappe`, `blanc_nomme_personne`,
  `deposer_le_pv_c_est_preparer`, `ancien_texte_refuse_au_depot`, `un_seul_titre_par_decision` ; mutants
  M-SEC-023-1, M-SEC-023-3, M-SEC-022-2, M-R-G10-2, M-R-G17-3, M-R-T10-2, M-R-T10-4.
- **Note** : relire son propre vote est gardé par le PO le 2026-12-26, et à confirmer par un juriste. Que le conseil
  voie à qui remettre le PV sur papier est gardé aussi. Signer prend les fiches de qui reçoit un titre, puis l'ACP.
  Une personne élue puis effacée est en 4.16. La sortie d'un PV non déposé est le treizième parcours, rejoué en 6.7.
  Un résultat proclamé autre que le calcul est en 4.20.

### 4.20 : Noter ce que le président a proclamé
- **En tant que** syndic, **je veux** que le PV dise le résultat proclamé et le résultat calculé, **afin que**
  chacun voie l'écart.
- **Exigences** : FR-024, FR-026, SEC-009, SEC-010, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal`
- **Après** : 4.9, 4.10, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : résultat proclamé, point par point ; avertissement, avec l'écart ;
  `/acp/:id/registre` : « adopté selon le PV » ou « refusé selon le PV », à côté du calcul et de la fin du délai de
  recours.
- **Critère** : Étant donné, aux Bornes, 10 000,00 € de travaux, 439 voix pour et 221 contre, quand le président
  proclame « adopté » et que Bruno le note après avertissement, alors le PV porte le calcul, « refusé », et la
  mention « adopté selon le PV ».
- **Tests** :
  - `@happy` : écart noté, PV signé puis déposé : la décision vaut comme adoptée, avec sa mention et son délai de
    recours.
  - `@negative` : résultat proclamé sur un point sans vote (cas 4, `champ_invalide`) ; calcul changé par l'écran
    (cas 4) ; écart noté après le dépôt du PV signé (cas 2) : à chaque fois, c'est refusé et le PV ne change pas.
  - `@edge` : proclamé égal au calcul, ni avertissement, ni mention ; « refusé selon le PV » alors que le calcul dit
    « adopté » : la décision ne fonde aucun acte nouveau ; avant le dépôt du PV signé, la décision suit le calcul ;
    décision du 12 mars 2027 : le délai pour l'attaquer se lit, jusqu'au 12 juillet 2027 ; séance sans quorum et
    écart, les deux mentions se lisent.
  - `@security` : le calcul ne change jamais, même en base ; au premier envoi, 409 `avertissement_a_lire` (exemple
    « resultat_proclame » du contrat) et rien n'est écrit ; au second, avec l'empreinte, le PV et sa trace
    s'écrivent ensemble ; un vote corrigé entre les deux envois : l'avertissement revient (règle commune : 1.35).
    Défauts à remettre : écrire le résultat proclamé à la place du calcul ; suivre le PV avant son dépôt ; taire la
    mention au registre ; croire une empreinte sans tout relire.
- **Preuves** : `calcul_garde_a_cote_du_pv`.
- **Note** : que le PV et le calcul se lisent tous les deux est décidé par le PO (2026-12-27). Que les comptes
  suivent le PV déposé est décidé par délégation, à confirmer par un juriste : l'appel qui en part est en 5.25. Le
  titre d'un syndic élu ainsi est en 4.17.

### 4.10 : Tenir le registre et suivre un recours
- **En tant que** copropriétaire, **je veux** lire les décisions et leur délai de recours, **afin d'**agir à temps.
- **Exigences** : FR-026, FR-041, FR-012, FR-046, SEC-014, SEC-027
- **Points d'API** : `GET /acps/{acp}/decisions`, `POST /acps/{acp}/jugements`
- **Après** : 4.9, 3.2, 3.3, 2.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/registre` : décisions, fin du délai de recours, annulée ou réformée ; votée, en attente de
  l'acte ; jugement inscrit, par Bruno puis par Sofia, qui ne lit pas la décision ; registre vide.
- **Critère** : Étant donné un jugement qui annule une décision, alors elle reste lisible, marquée annulée, et tous
  les copropriétaires sont prévenus, avec la décision et le jour du jugement.
- **Tests** :
  - `@happy` : registre imprimé avec l'empreinte ; jugement inscrit par Bruno, puis un autre par Sofia, qui désigne
    la décision par la date de l'assemblée et son rang au PV ; décision réformée, tous sont prévenus de même ;
    décision qui fonde un acte de base modificatif, écrit par Sofia et validé par Rosa.
  - `@negative` : jugement sans pièce (cas 4) ; décision visée inconnue (cas 4) : à chaque fois, c'est refusé, le
    registre ne change pas et rien n'est annoncé.
  - `@edge` : assemblée du 31 octobre, le délai finit le 28 février, ou le 29 une année bissextile ; décision qui
    change les quotités ou la répartition, sans acte modificatif inscrit : elle se lit « votée, en attente de
    l'acte », et plus une fois l'acte validé ; un même jugement qui vise deux décisions, les deux sont marquées
    annulées ; jugement qui rejette la demande, aucune annonce d'annulation ; Sofia dépose un jugement qui nomme un
    syndic, puis inscrit ce titre, accepté.
  - `@security` : une décision annulée ne fonde plus aucun acte nouveau ; Sofia inscrit le jugement sans que la
    réponse lui montre la décision ; l'annonce n'ouvre pas la pièce du jugement à qui ne peut pas la lire ; si
    l'annonce ne peut pas s'écrire, le jugement n'est pas inscrit. Défauts à remettre : rendre à Sofia le texte de
    la décision visée ; annoncer un jugement qui rejette ; écrire l'annonce hors de la transaction.
- **Note** : l'effet d'une annulation sur un paiement se prouve en 5.5. L'avertissement avant un appel, tant que
  l'acte manque, est en 5.6.

### 4.11 : Suivre un litige
- **En tant que** copropriétaire, **je veux** savoir si l'ACP est en procès, **afin de** connaître le risque.
- **Exigences** : FR-027, FR-046, SEC-014, SEC-029
- **Points d'API** : `POST /acps/{acp}/litiges`, `GET /acps/{acp}/litiges`
- **Après** : 4.10, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : litiges en cours et terminés ; avertissement avant une action sans pièce, puis
  « sans pièce » ; sur chacun, la même phrase : « La correspondance avec l'avocat n'est pas ouverte à la partie
  adverse. » ; pièce retirée.
- **Critère** : Quand Bruno inscrit une action, avec son numéro de rôle, alors les copropriétaires sont prévenus.
- **Tests** :
  - `@happy` : action inscrite, puis jugement inscrit par Sofia avec le seul numéro de rôle.
  - `@negative` : jugement sans pièce (cas 4) ; jugement sur un numéro de rôle inconnu (cas 4) ; action inscrite par
    Nadia (cas 1) : à chaque fois, c'est refusé et aucun litige ne change.
  - `@edge` : action sans pièce : les copropriétaires sont prévenus, aucune part ne change, et la pièce s'ajoute
    ensuite ; deux litiges en cours, un seul contre Nadia : elle lit la correspondance de l'autre, pas celle du
    sien ; litige terminé, il reste lisible ; issue « gagné en partie », elle est gardée ; pièce du litige effacée
    par la commande (1.21), le litige reste et dit que sa pièce est retirée.
  - `@security` : Paul, partie adverse, ne lit pas la correspondance avec l'avocat, ni comme copropriétaire, ni
    comme membre du conseil ; Karim non plus ; en dépannage, elle reste fermée si la personne est partie ; la phrase
    est la même sur chaque litige et pour chaque lecteur ; rien ne dit qu'une pièce est cachée, ni combien, ni
    quand, ni laquelle ; action sans pièce : au premier envoi, 409 `avertissement_a_lire` (exemple
    « action_en_justice » du contrat) et rien n'est écrit ; au second, avec l'empreinte, l'action, « sans pièce »,
    et sa trace s'écrivent ensemble ; la partie adverse change entre les deux envois : l'avertissement revient
    (règle commune : 1.35). Défauts à remettre : ne regarder que le titre présenté, pas la personne ; rendre un
    compte de pièces cachées ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : l'effet sur les frais se prouve en 5.3.

### 4.12 : Montrer que l'ACP décide
- **En tant que** PO, **je veux** voir les flux 2 et 3 en entier, **afin de** juger l'incrément 2.
- **Exigences** : FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 4.2, 4.3, 4.11, 4.13, 4.16, 4.17, 4.18, 4.19, 4.20
- **Couches** : écran, tests · **Taille** : M
- **Écran** : ceux de l'epic 4, enchaînés, à 360 px de large, avec une connexion coupée puis reprise.
- **Critère** : Quand Bruno tient l'assemblée des Tilleuls, alors Nadia lit la décision et son délai de recours.
- **Tests** :
  - `@happy` : les parcours 2, 3 et 11 de [parcours.json](../parcours.json), sans le budget, avec un compte par rôle ;
    les flux 2 et 3 sont filmés.
  - `@negative` : Nadia, qui ne tient pas la séance, note un vote (cas 1) : c'est refusé et aucune voix n'est
    notée ; la réponse et l'écran portent le code du contrat, `titre_insuffisant`, son message, et ce qu'elle peut
    faire.
  - `@edge` : quorum manqué, la séance se tient après avertissement, chaque décision porte « sans quorum », puis une
    seconde séance se tient ; séance tenue sur un écran de 360 px, connexion coupée puis reprise sans vote perdu ni
    compté deux fois ; base de `mesure` complétée des assemblées et des votes, aucune réponse ne dépasse 1 000 000
    octets.
  - `@security` : Karim, comptable externe, n'atteint aucune page de séance. Défauts à remettre : cacher le lien de
    l'écran sans refuser l'appel ; rendre toutes les assemblées avec leurs votes dans une seule réponse.
- **Attention** : le quorum, les majorités et le PV sont dans le groupe B. Un syndic professionnel ou un
  comptable du pilote les relit avant leur usage réel. L'incrément se ferme sans attendre cette relecture. Le nom d'une
  personne dans un PV est dans le groupe C.

### 4.13 : Tenir une seconde séance
- **En tant que** copropriétaire présent, **je veux** qu'une seconde séance puisse décider, **afin que** les absents ne
  bloquent pas l'ACP.
- **Exigences** : FR-022, FR-021, FR-023, SEC-010, SEC-029
- **Points d'API** : aucun nouveau, ceux de 4.1, 4.4 et 4.5
- **Après** : 4.6, 4.8, 1.35, 1.38
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : seconde séance, sa raison et la première date possible, montrée comme une
  information ; avertissement à l'envoi si elle est trop proche.
- **Critère** : Étant donné un quorum manqué, quand quinze jours ont passé, alors une seconde séance délibère sans
  quorum.
- **Tests** :
  - `@happy` : quorum manqué, puis seconde séance ; unanimité manquée par absence, puis seconde séance trente jours
    après, à l'unanimité des présents et représentés.
  - `@negative` : seconde séance sans dire laquelle est la première, ou sans sa raison (cas 4) : à chaque fois,
    c'est refusé et aucune séance ne s'ouvre ; après une unanimité manquée par absence, 810 voix pour au
    vingt-neuvième jour : la décision est refusée, faute des 1 000 voix ; après un quorum manqué, séance au
    quatorzième jour : le quorum y est exigé, et non levé.
  - `@edge` : après un quorum manqué, quinze jours : ni avertissement, ni quorum exigé, quatorze : la séance se
    prépare sans avertissement, avec la première date possible, et le quorum y reste nécessaire ; après une
    unanimité manquée par absence, 810 voix pour : le trentième jour, adopté, le vingt-neuvième, refusé, sans second
    avertissement au résultat ; une procuration de la première séance vaut encore si le quorum manquait.
  - `@security` : une unanimité manquée par un vote contre ne permet jamais de compter les seuls présents ; la
    raison envoyée par l'écran est vérifiée contre la première séance ; seconde séance quatorze jours après la
    première, à l'envoi : au premier envoi, 409 `avertissement_a_lire` (exemple « convocation » du contrat) et rien
    n'est écrit ; au second, avec l'empreinte, la convocation et sa trace s'écrivent ensemble ; le jour de la séance
    change entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : croire la
    raison envoyée ; croire que l'avertissement lu dispense du quorum ; avertir dès la préparation.
- **Preuves** : `seconde_seance_quinze_jours`, `unanimite_trente_jours` ; mutants M-R-G6-1, M-R-G14-1.

### 4.14 : Corriger une présence ou une heure
- **En tant que** secrétaire de séance, **je veux** corriger une présence mal notée après avoir vu l'effet, **afin
  de** savoir ce que ma correction change.
- **Exigences** : FR-022, FR-023, SEC-007, SEC-023, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/presences`
- **Après** : 4.6, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : corriger, l'effet montré d'abord, votes qui prennent ou perdent « sans
  quorum », nommés un par un ; motif, facultatif ; avertissement si le quorum se perd ou revient, puis
  confirmation ; ce qui était noté avant.
- **Critère** : Étant donné une présence notée à l'ouverture par erreur, quand Bruno demande l'effet de sa
  correction, alors l'écran nomme les votes qui deviennent « sans quorum » et rien n'est inscrit ; quand il
  confirme, la correction s'inscrit et ces votes gardent leur résultat, avec la mention.
- **Tests** :
  - `@happy` : correction qui garde le quorum, aucune mention ni avertissement ; heure d'une arrivée corrigée, les
    votes se recalculent.
  - `@negative` : correction par Nadia, qui ne tient pas la séance (cas 1) ; correction après le PV signé (cas 2) ;
    correction d'une personne jamais notée (cas 4) : à chaque fois, c'est refusé, et ni les présences, ni les votes
    ne changent.
  - `@edge` : correction de l'ouverture qui fait perdre le quorum, les votes gardent résultat et bulletins, prennent
    la mention, et l'avertissement se rend avant (exemple « quorum » de la route `presences`) ; seconde correction
    qui le ramène, la mention disparaît et la trace la garde ; correction sans motif : inscrite, « motif non
    donné », une ligne sous le champ ; départ avancé avant un vote, le bulletin de la personne partie ne compte
    plus.
  - `@security` : l'effet demandé n'écrit rien, même en base ; quorum perdu : au premier envoi, rien n'est écrit, au
    second, avec l'empreinte, la correction et sa trace s'écrivent ensemble, un vote changé entre les deux,
    l'avertissement revient (règle commune : 1.35) ; l'ancienne valeur, le motif, le jour et l'auteur restent, lus
    par qui tient la séance, jusqu'au PV transmis, et par personne d'autre. Défauts à remettre : inscrire dès la
    demande de l'effet ; remplacer l'ancienne heure ; faire tomber les votes ; perdre la trace de la mention ;
    rendre l'ancienne valeur à tout copropriétaire.
- **Note** : décidé par délégation du PO. Que la mention disparaisse avec le quorum revenu est à confirmer par un
  juriste. Une présence corrigée et le PV signé, envoyés ensemble, sont en 4.9.

### 4.16 : Signer un PV qui nomme une personne effacée
- **En tant que** secrétaire de séance, **je veux** signer le PV même si une personne élue est effacée depuis,
  **afin que** les décisions votées valent.
- **Exigences** : FR-024, FR-004, FR-045, SEC-009, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.9, 3.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : PV signé, titres à confirmer, et titres non préparés, avec la nature, le
  nom et quoi faire.
- **Critère** : Étant donné Claire élue syndic, Paul élu au conseil, et Claire effacée depuis le vote, quand le PV
  signé est déposé, alors il est validé, le titre de Paul est à confirmer, et la réponse dit que celui de Claire
  n'est pas préparé.
- **Tests** :
  - `@happy` : PV validé, décisions au registre, `titres_non_prepares` donne la nature du titre et le nom écrit dans
    le PV (exemple « personne_effacee » du contrat) ; Paul est dans `titres_a_confirmer` ; Bruno reste syndic.
  - `@negative` : titre de Claire préparé par la signature, puis Claire effacée : la confirmation est refusée (cas
    3, `regle_non_respectee`, « fiche_effacee ») et aucun titre ne naît.
  - `@edge` : société élue syndic, son représentant effacé : le PV passe, et la réponse donne le nom de la société
    écrit dans le PV ; signature et effacement de Claire, à deux connexions : l'effacement d'abord, son titre n'est
    pas préparé et la réponse le dit, la signature d'abord, il est préparé, puis l'effacement passe.
  - `@security` : la fiche effacée ne change pas, et le nom rendu est celui du PV. Défauts à remettre : refuser la
    signature ; préparer le titre quand même ; ne préparer aucun titre ; ne pas le dire ; clore le titre de Bruno ;
    ne regarder que la personne, et pas le représentant ; ne prendre que l'ACP ; lire la fiche avant son verrou.
- **Note** : décidé par délégation du PO. La signature et une vente confirmée ensemble se jouent en 6.23.

### 4.17 : Donner son titre à un syndic élu sans quorum
- **En tant qu'**administratrice, **je veux** préparer ce titre et qu'une autre le confirme, **afin que** l'ACP ait
  un syndic, en connaissant le risque.
- **Exigences** : FR-004, FR-022, FR-024, SEC-003, SEC-009, SEC-014, SEC-018, SEC-027, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres`
- **Après** : 4.9, 4.20, 1.23, 1.36, 1.38
- **Couches** : toutes · **Taille** : S
- **Écran** : `/administration` : préparer le titre, après avertissement ; titre à confirmer, son PV, le même
  avertissement ; refusé à qui l'a préparé.
- **Critère** : Étant donné Claire, élue syndic « sans quorum », et le PV signé déposé par Paul, quand Sofia prépare
  le titre puis que Rosa le confirme, chacune après avertissement, alors le titre s'inscrit et les copropriétaires
  en sont avertis.
- **Tests** :
  - `@happy` : élection « sans quorum », puis élection « adoptée selon le PV » : préparée, confirmée, annoncée ; la
    trace garde les deux avertissements.
  - `@negative` : PV signé pas encore déposé (cas 1, exemple « pv_signe_absent » du contrat) ; titre envoyé en une
    fois, sans préparation (cas 5, exemple « titre_par_une_seule_personne ») ; élection « refusée selon le PV » (cas
    1, exemple « refuse_selon_le_pv ») : à chaque fois, c'est refusé et aucun titre n'est préparé ni inscrit.
  - `@edge` : les deux mentions ensemble, un seul avertissement dit les deux ; Sofia renonce, rien n'est préparé ;
    Rosa renonce, le titre reste préparé et Claire ne peut rien ; seconde séance au quinzième jour, pas de mention :
    le titre suit 4.9, sans cet avertissement ; deux confirmations à deux connexions, une seule passe.
  - `@security` : préparé, le titre n'ouvre rien à Claire ; Sofia ne confirme pas ce qu'elle a préparé, même sous un
    autre titre, et la base le refuse aussi ; ni qui a tenu la séance, déposé le PV ou la requête ; code récent
    demandé aux deux gestes ; la confirmation relit tout : fiche de Claire effacée, titre de Rosa clos ou autre
    syndic inscrit depuis, c'est refusé ; à la préparation, puis à la confirmation : au premier envoi, 409
    `avertissement_a_lire` (exemple « titre_de_syndic » du contrat) et rien n'est écrit ; au second, avec
    l'empreinte, l'acte et sa trace s'écrivent ensemble ; à la préparation, une autre fin de mandat au second
    envoi : l'avertissement revient (règle commune : 1.35). Défauts à remettre : ouvrir l'accès à la préparation ;
    comparer les titres au lieu des personnes ; n'avertir qu'à la préparation ; confirmer sans relire la fiche.
- **Preuves** : `preparation_sans_acces`, `deux_personnes_pour_ce_titre`.
- **Note** : le titre et ses deux personnes sont décidés par le PO (2026-12-27). Que ce titre tienne tant que
  personne n'attaque est à confirmer par un juriste.

### 4.18 : Borner ce qu'une telle décision peut fonder
- **En tant que** copropriétaire, **je veux** qu'une décision « sans quorum » ou « adoptée selon le PV » ne donne
  que le titre de syndic, **afin que** les autres titres gardent leur fondement.
- **Exigences** : FR-004, FR-006, FR-022, FR-024, SEC-003, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres` et `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 4.17, 1.9, 1.24
- **Couches** : toutes · **Taille** : S
- **Écran** : `/administration` et `/titres` : titre refusé, avec sa raison ; fin du mandat du syndic en place,
  inchangée.
- **Critère** : Étant donné une séance sans quorum qui élit Claire syndic et Paul au conseil, quand le PV signé est
  déposé, alors seul le titre de Claire peut se préparer.
- **Tests** :
  - `@happy` : ACP sans syndic, titre de Claire inscrit ; Paul garde ses autres titres, et la décision qui l'élit
    reste au registre avec sa mention.
  - `@negative` : membre du conseil, commissaire, délégation, puis révocation du syndic en place, nés d'une décision
    « sans quorum », puis « adoptée selon le PV », un test chacun (cas 1, exemple « decision_sans_titre » du
    contrat) : c'est refusé et aucun titre ne change.
  - `@edge` : mandat de Bruno jusqu'au 31 mars 2028 : le titre de Claire commence le 31 mars, refusé (cas 4, exemple
    « deux_syndics »), le 1er avril, accepté ; à la confirmation du titre de Claire, Bruno agit encore jusqu'au 31
    mars compris.
  - `@security` : la base refuse aussi ces titres et cette clôture ; la nature envoyée par l'écran se compare au
    point voté. Défauts à remettre : ne regarder que la mention, pas la nature ; clore l'ancien titre à la
    confirmation du nouveau ; croire la nature envoyée.
- **Preuves** : `autre_nature_sans_titre`, `syndic_en_place_garde_son_mandat`.
- **Note** : titre de syndic seulement (PO, 2026-12-27). Mettre fin par une telle décision au mandat du syndic en
  place est une question posée au PO, non admis d'ici là.
