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
  points à l'ouverture de l'une d'elles, brouillon, points d'office, majorité affichée et pas modifiable ; sous la
  nature « démolition motivée », une ligne : « Sauf accord de tous, l'ACP doit saisir le juge de paix dans les
  quatre mois de l'assemblée. D'ici le jugement définitif, la décision ne s'exécute pas. Les copropriétaires visés
  ne paient aucun frais de ce procès : KoproGo ne le calcule pas. » ; aucune assemblée encore.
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
    sans motif légal et la dissolution ; « démolition motivée » choisie : la ligne se lit sous le champ, mot pour
    mot, rien n'est à confirmer, et le point s'inscrit ; une autre nature choisie : la ligne n'y est pas ; travaux
    aux parties communes, 439 voix contre 220, comptées avec la majorité de cette nature : refusé, alors que la
    majorité absolue l'adopterait ; deux budgets annexés, l'ordinaire et l'extraordinaire, chacun a son point ;
    l'évaluation des contrats est un point d'information, sans majorité, et l'écran dit qu'il ne se vote pas ;
    période du ROI du 1er au 15 mars 2027 : rien le 30 novembre 2026 ; le 1er décembre, Bruno lit l'assemblée
    ordinaire à tenir, la fin de cette période et l'étape proposée ; encore le 12 mars avant la séance, plus rien
    une fois l'assemblée tenue ; sans assemblée, l'échéance reste, en retard dès le 16 mars.
  - `@security` : une majorité envoyée par l'écran est refusée ; Karim ne compose rien ; un point nommé `=1+1`, puis
    un point avec une balise, s'affichent tels quels. Défauts à remettre : ignorer le champ inconnu ; afficher
    l'intitulé sans l'échapper ; ranger une nature dans une autre majorité ; faire de la ligne un avertissement ou
    un refus.
- **Preuves** : `nature_donne_sa_majorite`, `echeance_de_l_assemblee_ordinaire`
- **Note** : `convocation`, `president` et `secretaire` se lisent dans l'assemblée une fois écrits par 4.4 et 4.5.
  Reporter une assemblée avant l'envoi, ou ajouter un point après, est en 4.19. La période du ROI est proche
  quatre-vingt-dix jours avant son premier jour : c'est une information, elle n'arrête rien (décidé par délégation
  du PO). La démolition motivée se vote et s'inscrit comme toute décision : ni ce délai, ni cette dispense ne se
  suit en 0.1.0 (décidé par délégation du PO).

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
  - `@edge` : aux Bornes, L1 et L2 à 200 juste sur 1 000, sans avertissement, puis L1 à 199, avec, et « sous le
    seuil » ; trentième jour, Nadia ne convoque pas encore, trente et unième, Nadia convoque ; titre voté à cette
    assemblée et préparé pour confirmation : Sofia a déposé la requête, Rosa le confirme ; recommandé reçu par Bruno
    le 1er avril, requête déposée le 5 : les trente jours courent depuis le 1er ; liste des participants déjà
    demandée pour cette requête, elle n'est pas demandée une seconde fois.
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
- **Preuves** : `un_cinquieme_exactement_suffit`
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
    aucun point n'est perdu ni doublé ; point de nature « démolition motivée » ajouté : la même ligne qu'en 4.1 sous
    le champ, et aucun avertissement pour elle ; reporter et convoquer, à deux connexions, dans les deux ordres : un
    seul des deux passe.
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
- **Exigences** : FR-022, SEC-001, SEC-002, SEC-003, SEC-010, SEC-015, SEC-023, SEC-029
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
    change ; avant le PV transmis, l'avertissement « procuration en trop » se relit comme l'acte, par qui lit déjà
    les présences ; le nom d'un mandataire ou d'une personne présente n'est ni dans un journal, ni dans un message
    d'erreur ; séance convoquée par un syndic, qui change de main : la nouvelle personne lit ce que cette lecture
    réserve à qui la tient, l'ancienne ne le reçoit plus, même avec sa session ouverte. Défauts à remettre :
    chercher la personne citée sans regarder l'ACP ; garder le titre employé sans la personne ; ne regarder la fiche
    qu'au dépôt de la procuration ; ne la regarder qu'au vote ; ouvrir sans la mention « sans quorum » ; compter les
    voix portées par le syndic ; oublier les voix du mandataire dans les dix pour cent ; garder le droit de qui a
    ouvert la séance ; écrire la demande reçue dans un journal.
- **Preuves** : `moitie_des_tetes_ne_suffit_pas`, `moitie_des_quotites_suffit`, `trois_quarts_exactement_manque`,
  `tetes_et_quotites_ensemble`, `quatrieme_procuration_au_dela_de_dix_pour_cent`, `dix_pour_cent_exactement_permis`,
  `syndic_sans_procuration`, `seance_lue_au_moment_de_lire` ; mutants M-R-G5-1, M-R-G5-2, M-R-G5-3, M-R-G5-4,
  M-R-G8-1, M-R-G8-2, M-R-G8-3.
- **Note** : le lot suspendu compté dans le quorum est à confirmer par un juriste. Ce qu'une décision « sans
  quorum » donne comme titre est en 4.17 et 4.18, et comme fin d'un mandat en 4.21. Les observations des occupants
  se notent en 4.22. Une séance convoquée sans syndic ne change pas de main : 6.2.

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
    Nadia : 350 voix contre 310 avec elle, 190 contre 310 sans elle : « refusé », après avertissement, et Bruno, qui
    tient la séance, lit les deux résultats ; vote de C2, suspendu : noté, ses 150 voix ne comptent pas, et aucun
    avertissement si le résultat reste le même ; 510 voix sur 660, aucun ; quatrième procuration : avertissement
    seulement si le résultat en dépend ; vote corrigé sans motif : inscrit, « motif non donné » ; envoi rejoué après
    une coupure, un seul vote ; même envoi avec d'autres votes, refusé (`etat_change`, exemple « cle_deja_servie »
    du contrat) ; vote corrigé avant le PV signé, la trace reste ; désignation du mandataire de C2 finie, le lot
    resté partagé est suspendu ; C2 à un seul titulaire, sans droit partagé, il vote sans désignation ; aux Bornes,
    L3 et L1 pour, 440, L4 contre, 220, et L5, suspendu, contre, 240 : 440 sur 660, adopté, 440 sur 900 avec ces
    voix, refusé : un seul avertissement dit « voix sans droit » et « deux tiers exactement », et les autres
    personnes ne lisent que la seconde phrase ; unanimité à moins de trente jours, déjà dite à l'envoi de la
    convocation : aucun second avertissement au résultat.
  - `@security` : une majorité ou un résultat envoyé avec le vote est refusé (cas 4) ; les voix de Bruno ne comptent
    jamais sur son contrat de syndic, même après avertissement ; le résultat change entre les deux envois :
    l'avertissement revient ; un lot ne vote pas deux fois ; seule la personne qui tient la séance relit les
    bulletins et le nom des votants, jusqu'au PV transmis, ni Nadia, ni Paul au titre du conseil, ni Sofia en
    dépannage ; avant le PV transmis, le résultat d'un point se lit comme les présences, par les mêmes personnes ;
    la personne qui note chaque vote est gardée avec lui, même si le vote est corrigé ensuite ; une fois sa
    désignation finie, l'ancien mandataire de C2 ne vote plus pour ce lot ; procuration durable à une personne
    effacée entre l'ouverture et un vote : aucune voix par elle, et le quorum reste acquis ; pendant la recherche
    d'un effacement (3.13), un vote est demandé : aucune ligne ; Omar, copropriétaire, puis Sofia en dépannage ne
    reçoivent ni le résultat avec les voix sans droit, ni la trace d'un avertissement pour voix sans droit,
    procuration en trop ou plafonnement, ni un signe qu'ils existent : la réponse a la même forme, avec ou sans
    eux ; de même à une date passée et pour une réponse rejouée. Défauts à remettre : citer dans un vote une
    personne d'une autre ACP et lire son nom en retour ; rendre les bulletins en dépannage ; les rendre au conseil ;
    rendre le résultat à tout copropriétaire avant le PV transmis ; remplacer l'auteur d'un vote par celui de sa
    correction ; laisser voter l'ancien mandataire ; suspendre aussi le lot d'un seul titulaire ; ne regarder la
    fiche qu'à l'ouverture ; ouvrir les votes à la portée de cette recherche ; compter des voix sans droit parce que
    l'avertissement est lu ; arrondir un seuil vers le bas ; mettre trois quarts à la place de quatre cinquièmes ;
    rendre une liste vide au lieu d'ôter le champ ; retirer tout l'avertissement groupé ; trier sur la situation,
    sans le cas.
- **Preuves** : `resultat_vient_des_bulletins`, `depannage_sans_bulletins`, `correction_laisse_une_trace`,
  `lot_sans_mandataire_suspendu`, `egalite_refusee`, `deux_tiers_exactement_adoptes`, `deux_tiers_sans_arrondi`,
  `quatre_cinquiemes_pas_trois_quarts`, `abstention_hors_du_calcul`, `prestataire_ecarte_de_sa_mission`,
  `situation_retiree_avec_son_cas` ; mutants M-SEC-010-2, M-SEC-023-2, M-SEC-023-4, M-R-B3-1, M-R-G9-1, M-R-G9-2,
  M-R-G9-3, M-R-G10-1, M-R-G11-1.
- **Note** : deux tiers exactement suffisent, à confirmer par un juriste. Noter à part le blanc ou nul est décidé
  par délégation du PO. La désignation finie vient ici de données d'essai : sa fin se prouve en 6.30. Un vote et un
  mouvement envoyés ensemble sont en 4.6, un vote corrigé et le PV signé en 4.9. Un vote sans droit se note et ne
  compte pas (PO, 2026-12-27). Qui lit le résultat avec ces voix est décidé par délégation du PO, à confirmer par un
  juriste. La fin des votes notés est en 4.27.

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
- **Exigences** : FR-024, FR-004, FR-046, SEC-001, SEC-003, SEC-005, SEC-007, SEC-009, SEC-014, SEC-020, SEC-022,
  SEC-023, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal`, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.7, 4.14, 1.23, 1.29, 1.35, 1.36, 1.38
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : PV à relire, à imprimer, à signer, transmis et quel jour ; retard ; PV
  périmé par une correction, à rédiger de nouveau ; mon vote ; à remettre sur papier. `/titres` : titre à confirmer,
  refusé à qui l'a préparé.
- **Critère** : Quand le PV signé est déposé, alors les décisions entrent au registre et partent à tous, et les bulletins
  se ferment : chacun lit les totaux, les noms des votes contre et des abstentions, et son seul vote.
- **Tests** :
  - `@happy` : votes relus par Bruno, PV complet, imprimé avec l'empreinte de la chaîne, signé, transmis ; Nadia
    relit son vote « pour » ; Bruno et Paul voient qu'il faut remettre le PV à Omar sur papier, sans son adresse ;
    contrat de Nadia, qui vote « pour » : le PV dit « Nadia, 160 voix écartées : un prestataire ne vote pas sur sa
    propre mission », sans dire « pour ».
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
    `etat_change`) ; Nadia vote contre son propre contrat, puis s'abstient : le PV la nomme comme les autres, et dit
    ses voix écartées ; lot C2 suspendu qui vote « pour » : le PV peut dire le lot au lieu du nom ; juste avant le
    PV transmis, Bruno relit le résultat avec les voix sans droit et la trace de cet avertissement, juste après, il
    ne les reçoit plus.
  - `@security` : un PV validé ne se modifie pas, même par le syndic ; avant le PV transmis, Nadia ne lit aucun vote
    nommé ; ensuite, ni Bruno, ni Sofia en dépannage ne lisent qui d'autre a voté pour ; une balise dans un point ne
    change pas le document imprimé et n'appelle rien ; qui a ouvert la séance, noté une présence ou un vote, produit
    le PV, l'a signé ou a déposé sa pièce ne confirme pas le titre qu'il prépare (`titre_insuffisant`, exemple
    « titre_prepare_par_la_meme_personne » du contrat), un test par geste ; inscrire ce titre sans citer sa
    préparation reçoit le même refus ; le PV transmis, aucun bulletin ne se lit plus, par personne, même avec une
    page de séance restée ouverte ; signataire effacé entre la séance et la signature : il est cité, le PV passe et
    sa fiche ne change pas ; ni le PV, ni sa lecture, ni un document ne disent qu'un vote sans droit était « pour »,
    ni ne portent le résultat avec ces voix, ou un signe qu'il existe ; le PV transmis, personne ne le lit plus,
    même en dépannage, à une date d'avant le PV, ou en rejouant une demande d'avant. PV transmis et accès de qui
    agit fermé, à deux connexions, dans les deux ordres : la fermeture d'abord, 401 `non_connecte` et le PV n'est
    pas transmis, la transmission d'abord, elle vaut (règle commune : 1.29) ; contrat de Nadia, lot suspendu, puis
    procuration au syndic, un test chacun, vote « pour » : le PV, la décision, le document et l'annonce disent au
    plus le nom ou le lot, les voix écartées et la règle ; de même, vote contre ou abstention : nommé comme les
    autres. Défauts à remettre : laisser les bulletins ouverts après le PV ; rendre le `mon_vote` d'une autre
    personne ; ne regarder que le dépôt du PV ; ne chercher le lien que par le titre cité ; ne pas relire l'état de
    l'assemblée ; refuser un signataire effacé ; ne pas relire le PV sous les verrous ; verrouiller la nouvelle
    fiche après l'ACP ; lire l'état du PV avant le verrou, pour une correction, puis pour une rédaction ; signer
    sans comparer le document ; nommer un blanc parmi les abstentions ; composer le PV depuis la lecture de la
    séance ; juger le droit à la date demandée ; rendre le premier corps au rejeu ; se fier à la session lue avant
    le verrou ; composer la phrase du PV avec le choix noté.
- **Preuves** : `bulletins_fermes_apres_le_pv`, `mon_vote_est_le_mien`, `document_echappe`, `blanc_nomme_personne`,
  `deposer_le_pv_c_est_preparer`, `ancien_texte_refuse_au_depot`, `un_seul_titre_par_decision`,
  `transmettre_un_pv_relit_la_session`, `vote_sans_droit_nomme_sans_son_sens` ; mutants M-SEC-023-1, M-SEC-023-3,
  M-SEC-022-2, M-R-G10-2, M-R-G17-3, M-R-T10-2, M-R-T10-4.
- **Note** : relire son propre vote est gardé par le PO le 2026-12-26, et à confirmer par un juriste. Que le conseil
  voie à qui remettre le PV sur papier est gardé aussi. Signer prend les fiches de qui reçoit un titre, puis l'ACP.
  Une personne élue puis effacée est en 4.16. La sortie d'un PV non déposé est le treizième parcours, rejoué en 6.7.
  Un résultat proclamé autre que le calcul est en 4.20. La lecture de son vote finit avec les votes notés : 4.27 et
  4.30. Un PV resté sans transmission s'annonce en 4.29. Que rien ne s'efface quand la session est fermée se prouve
  en 4.23 et 4.27. Le PV signé d'une séance convoquée sans syndic, que le syndic en fonction dépose à la place de
  qui a convoqué, est en 6.46.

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
  titre d'un syndic élu ainsi est en 4.17, la fin d'un mandat en 4.21.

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
    registre ne change pas et rien n'est annoncé ; jugement qui vise une assemblée du lendemain (cas 4,
    `champ_invalide`, exemple « jour_a_venir » du contrat).
  - `@edge` : assemblée du 31 octobre, le délai finit le 28 février, ou le 29 une année bissextile ; assemblée du 12
    mars 2027, il finit le 12 juillet, pas le 10 ; décision qui change les quotités ou la répartition, sans acte
    modificatif inscrit : elle se lit « votée, en attente de l'acte », et plus une fois l'acte validé ; un même
    jugement qui vise deux décisions, les deux sont marquées annulées ; jugement qui rejette la demande, aucune
    annonce d'annulation ; Sofia dépose un jugement qui nomme un syndic, puis inscrit ce titre, accepté ; jugement
    sur une assemblée d'aujourd'hui, accepté.
  - `@security` : une décision annulée ne fonde plus aucun acte nouveau ; Sofia inscrit le jugement sans que la
    réponse lui montre la décision ; l'annonce n'ouvre pas la pièce du jugement à qui ne peut pas la lire ; si
    l'annonce ne peut pas s'écrire, le jugement n'est pas inscrit. Défauts à remettre : rendre à Sofia le texte de
    la décision visée ; annoncer un jugement qui rejette ; écrire l'annonce hors de la transaction ; compter cent
    vingt jours au lieu de quatre mois.
- **Preuves** : `recours_en_mois_pas_en_jours`
- **Note** : l'effet d'une annulation sur un paiement se prouve en 5.5. L'avertissement avant un appel, tant que
  l'acte manque, est en 5.6. L'issue d'un litige et un jugement corrigé sont en 4.26, un recours en 4.36. Le
  jugement inscrit par un syndic partie adverse attend un accord : 4.37 et 4.38.

### 4.11 : Inscrire un litige
- **En tant que** copropriétaire, **je veux** savoir si l'ACP est en procès, **afin de** connaître le risque.
- **Exigences** : FR-027, FR-046, SEC-001, SEC-002, SEC-009, SEC-014, SEC-029
- **Points d'API** : `POST /acps/{acp}/litiges`, `GET /acps/{acp}/litiges`
- **Après** : 4.10, 1.35, 1.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : litiges en cours et terminés ; partie adverse, choisie d'abord parmi les
  personnes connues de l'ACP ; la question « Qui a fait la demande de départ ? L'ACP, ou l'autre partie » ;
  décisions attaquées, facultatif ; avertissement avant une action sans pièce, puis « sans pièce » ; sur chacun, la
  même phrase : « La correspondance avec l'avocat n'est pas ouverte à la partie adverse. » ; pièce retirée.
- **Critère** : Quand Bruno inscrit une action, avec son numéro de rôle, alors les copropriétaires sont prévenus.
- **Tests** :
  - `@happy` : action de l'ACP inscrite avec sa pièce : l'ACP a fait la demande de départ ; action de Nadia contre
    l'ACP : l'autre partie l'a faite ; Omar lit ce rôle sur chacune ; litige qui cite deux décisions du 12 mars
    2027 : les deux se lisent sur lui, et les deux restent en vigueur ; Nadia, élue syndic et partie adverse,
    inscrit le litige sans charge : il est inscrit et les copropriétaires sont prévenus.
  - `@negative` : action inscrite par Nadia, copropriétaire (cas 1, `titre_insuffisant`) ; décision citée inconnue
    (cas 4, `regle_non_respectee`, exemple « decision_inconnue » du contrat) ; litige sans rôle et sans litige
    d'avant (cas 4, `champ_invalide`) ; montant des parts, puis liste de personnes dispensées, envoyés par l'écran
    (cas 4, `champ_invalide`) : à chaque fois, c'est refusé, aucun litige ne naît et rien n'est annoncé.
  - `@edge` : action sans pièce : les copropriétaires sont prévenus, aucune part ne change, et la pièce s'ajoute
    ensuite ; litige contre la toiture sans la citer : inscrit, une ligne sous le champ dit que les votes de cette
    assemblée ne seront pas retenus, et aucun avertissement ; nom libre proche de celui de Nadia : une ligne sous le
    champ, aucun avertissement ; litige inscrit avec un code de seize minutes : accepté ; pièce du litige effacée
    par la commande (1.21), le litige reste et dit que sa pièce est retirée.
  - `@security` : une décision d'une autre ACP, seule ou avec une bonne, reçoit le refus d'une décision inconnue,
    mot pour mot, et aucun litige ne naît ; une bonne seule : le litige est inscrit, et elle garde son effet ; un
    litige d'une autre ACP : 404, comme un inconnu ; un litige inscrit ne se modifie pas, même en base ; action sans
    pièce : au premier envoi, 409 `avertissement_a_lire` (exemple « action_en_justice » du contrat) et rien n'est
    écrit ; au second, avec l'empreinte, l'action, « sans pièce », et sa trace s'écrivent ensemble ; la partie
    adverse change entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : dire
    que la décision est ailleurs ; annuler la décision citée ; annoncer hors de la transaction ; écrire dès le
    premier envoi ; croire une empreinte sans tout relire ; remplir le rôle à la place de la personne quand il
    manque.
- **Preuves** : `decision_d_une_autre_acp_inconnue`, `role_manquant_refuse`
- **Note** : décidé par délégation du PO. Ce que la partie adverse ne lit pas est en 4.32, la fin du litige en 4.24
  et 4.26, sa correction, rôle compris, en 4.25, un recours en 4.36, les votes qu'il retient en 4.28, jusqu'à quand
  en 4.35, et ses frais en 5.3, 5.26, 5.27, 5.30, 6.39 et 6.44.

### 4.12 : Montrer que l'ACP décide
- **En tant que** PO, **je veux** voir les flux 2 et 3 en entier, **afin de** juger l'incrément 2.
- **Exigences** : FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-027, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 4.2, 4.3, 4.13, 4.16, 4.17, 4.18, 4.19, 4.20, 4.21, 4.23, 4.29, 4.30, 4.31, 4.32, 4.35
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
  personne n'attaque est à confirmer par un juriste. La fin du mandat en place, par une telle décision, est en 4.21.

### 4.18 : Borner les titres qu'une telle décision peut donner
- **En tant que** copropriétaire, **je veux** qu'une décision « sans quorum » ou « adoptée selon le PV » ne donne
  que le titre de syndic, **afin que** les autres titres gardent leur fondement.
- **Exigences** : FR-004, FR-006, FR-022, FR-024, SEC-003, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres`
- **Après** : 4.17, 1.9, 1.24
- **Couches** : toutes · **Taille** : S
- **Écran** : `/administration` et `/titres` : titre refusé, avec sa raison.
- **Critère** : Étant donné une séance sans quorum qui élit Claire syndic et Paul au conseil, quand le PV signé est
  déposé, alors seul le titre de Claire peut se préparer.
- **Tests** :
  - `@happy` : ACP sans syndic, titre de Claire inscrit ; Paul garde ses autres titres, et la décision qui l'élit
    reste au registre avec sa mention.
  - `@negative` : membre du conseil, commissaire, puis délégation, nés d'une décision « sans quorum », puis
    « adoptée selon le PV », un test chacun (cas 1, exemple « decision_sans_titre » du contrat) : c'est refusé et
    aucun titre ne change.
  - `@edge` : mandat de Bruno jusqu'au 31 mars 2028 : le titre de Claire commence le 31 mars, refusé (cas 4, exemple
    « deux_syndics »), le 1er avril, accepté ; à la confirmation du titre de Claire, Bruno agit encore jusqu'au 31
    mars compris.
  - `@security` : la base refuse aussi ces titres ; la nature envoyée par l'écran se compare au point voté. Défauts
    à remettre : ne regarder que la mention, pas la nature ; clore l'ancien titre à la confirmation du nouveau ;
    croire la nature envoyée.
- **Preuves** : `autre_nature_sans_titre`, `syndic_en_place_garde_son_mandat`.
- **Note** : titre de syndic seulement (PO, 2026-12-27). Une telle décision peut aussi mettre fin au mandat du
  syndic en place, à deux : 4.21.

### 4.21 : Révoquer un syndic par une décision
- **En tant qu'**administratrice, **je veux** préparer la fin d'un mandat que l'assemblée a révoqué, et qu'une autre
  la confirme, **afin que** la décision s'applique.
- **Exigences** : FR-004, FR-022, FR-024, SEC-009, SEC-014, SEC-018, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/titres/{titre}/cloture`
- **Après** : 4.17, 4.18, 1.41
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : révocation à préparer, avec le PV signé ; avertissement, puis fin à confirmer ; à
  côté, le titre du remplaçant, à confirmer à part ; refus, avec ce qu'il faut faire.
- **Critère** : Étant donné l'assemblée du 12 mars 2027 qui révoque Bruno et élit Claire, quand Sofia prépare la fin
  le 16 et que Rosa la confirme le 20, alors Bruno est syndic jusqu'au 20 compris, et Claire l'est le 21, une fois
  son titre confirmé.
- **Tests** :
  - `@happy` : révocation avec quorum, puis « sans quorum », puis « adoptée selon le PV » : préparée, confirmée,
    annoncée ; Bruno paie encore le 20 mars, plus le 21 ; il lit le dossier jusqu'au 18 juin 2027 compris, plus le
    19.
  - `@negative` : PV signé pas encore déposé (cas 1, exemple « pv_signe_absent » du contrat) ; assemblée qui élit
    Claire sans révoquer Bruno (cas 1, exemple « sans_decision ») ; révocation « refusée selon le PV » (cas 1,
    exemple « refuse_selon_le_pv ») ; syndic nommé par un juge (cas 1, exemple « seul_le_juge ») ; fin envoyée en un
    seul geste (cas 5, `titre_insuffisant`, exemple « titre_par_une_seule_personne ») : à chaque fois, c'est refusé,
    le mandat continue et aucune fin n'est préparée.
  - `@edge` : Claire élue sans révocation : le mandat de Bruno court jusqu'au 31 mars 2028, et le titre de Claire
    commence le 1er avril ; fin votée pour le 30 juin 2027, confirmée le 20 mars : dernier jour le 30 juin ;
    décision « sans quorum » et « adoptée selon le PV » à la fois, sans remplaçant prêt : un seul avertissement dit
    tout ; révocation avec quorum et remplaçant prêt : aucun avertissement ; Rosa renonce : le mandat continue ;
    révocation annulée par un juge : le titre de Bruno s'inscrit de nouveau sur ce jugement.
  - `@security` : la personne élue à la place de Bruno, Bruno lui-même, qui a tenu la séance, déposé le PV ou
    préparé la fin ne confirme pas, un test chacun ; le serveur cherche la décision dans l'ACP, sans croire
    l'écran ; révocation « sans quorum », à la préparation puis à la confirmation : au premier envoi, 409
    `avertissement_a_lire` (exemple « fin_de_mandat » du contrat) et rien n'est écrit ; au second, avec l'empreinte,
    l'acte et sa trace s'écrivent ensemble ; le titre du remplaçant est retiré entre les deux envois :
    l'avertissement revient (règle commune : 1.35). Défauts à remettre : tenir l'élection d'un autre pour une
    révocation ; oublier ce motif dans la règle à deux ; clore Bruno en confirmant Claire ; accepter la révocation
    d'un syndic nommé par un juge ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `fin_en_un_geste_revocation_avec_quorum`, `fin_en_un_geste_revocation_sans_quorum`
- **Note** : que la révocation « sans quorum » ou « selon le PV » vaille, avec une seconde administratrice et un
  avertissement, est décidé par le PO (2026-12-27), et à confirmer par un juriste. Le reste est décidé par
  délégation du PO. Les autres motifs sont en 1.40 et 1.41, l'annonce en 3.17, la passation en 6.3.

### 4.22 : Noter les observations des occupants
- **En tant qu'**occupant sans droit de vote, **je veux** que mon observation écrite arrive à la séance, **afin
  qu'**elle y soit lue.
- **Exigences** : FR-021, SEC-001, SEC-003, SEC-007, SEC-009, SEC-015, SEC-021, SEC-023
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/ouverture` et `GET
  /acps/{acp}/assemblees/{assemblee}`
- **Après** : 4.5
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : observations à l'ouverture, avec sous le champ : « Écrivez le fait et
  l'endroit : « Le hall est mal éclairé. » Ne nommez ni l'occupant, ni un voisin. N'écrivez rien sur la santé, une
  dette ou une plainte. » ; puis leur texte, à lire à voix haute.
- **Critère** : Étant donné « Le hall est mal éclairé. » noté à l'ouverture par Bruno, qui tient la séance, alors
  Bruno le relit à l'écran, et aucune autre personne ne le reçoit.
- **Tests** :
  - `@happy` : observation notée puis relue par Bruno ; le conseil est sous le champ, et ne demande rien.
  - `@negative` : observation notée par Omar, qui ne tient pas la séance (cas 1, `titre_insuffisant`) ; observation
    envoyée une fois la séance ouverte (cas 4, `etat_change`) : à chaque fois, c'est refusé et rien n'est noté.
  - `@edge` : aucune observation : la séance s'ouvre, sans avertissement ; avec une observation, le quorum et
    l'ordre du jour sont les mêmes que sans elle ; séance convoquée par un syndic, qui change de main : la nouvelle
    personne la lit, l'ancienne non.
  - `@security` : Nadia, copropriétaire, Paul, au conseil, et Sofia en dépannage ouvrent l'assemblée : la réponse ne
    contient ni l'observation, ni qu'il en existe une ; en base, le texte est chiffré par la clé de l'ACP, et ne se
    déchiffre pas avec celle d'une autre ; un mot témoin n'est dans aucun journal, erreur, annonce, courriel,
    export, PV, ni dans « toutes mes données » de Bruno ; il n'est dans aucun contenu haché ; une observation avec
    une balise s'affiche telle quelle. Défauts à remettre : rendre une liste vide aux autres ; écrire le texte en
    clair ; journaliser le corps reçu ; le joindre au PV ; le hacher avec l'ouverture ; garder un historique.
- **Preuves** : `temoin_d_observation_absent`, `seance_lue_au_moment_de_lire`
- **Note** : l'affiche et la lecture en séance viennent de la loi (3.89 § 5, 6°). Le reste est décidé par délégation
  du PO, et qui lit est à confirmer par l'ASBL. L'effacement est en 4.23.

### 4.23 : Effacer les observations à leur jour
- **En tant qu'**occupant, **je veux** que mon observation s'efface une fois le PV transmis, **afin qu'**elle ne
  reste pas dans KoproGo.
- **Exigences** : FR-021, FR-041, FR-044, SEC-005, SEC-007, SEC-009, SEC-015, SEC-023, SEC-024
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.9, 4.22, 0.13, 1.17
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : une fois le PV transmis, plus d'observation, sans rien à la place.
- **Critère** : Étant donné l'assemblée du 12 mars 2027 et une observation notée, quand le PV est transmis le 2
  avril, alors le texte n'existe plus, et la preuve de chaque acte se vérifie comme avant.
- **Tests** :
  - `@happy` : PV transmis le 2 avril : effacé ce jour-là ; PV jamais transmis : effacé le 13 juillet 2027 par
    l'étape du jour.
  - `@negative` : transmission du PV qui échoue parce que la pièce signée manque (cas 4, exemple « pv_absent » du
    contrat) : c'est refusé, le texte est toujours là et le PV n'est pas transmis.
  - `@edge` : PV jamais transmis : lu le 12 juillet à 23 h 59, heure de Bruxelles, plus à minuit, même si l'étape du
    jour n'est pas passée ; PV transmis le 15 juillet : effacé depuis le 13 ; litige en cours contre une décision de
    cette assemblée : les mêmes jours ; une autre pièce remplace le PV : rien ne revient ; étape du jour en échec :
    l'échec se voit et la suivante reprend.
  - `@security` : après l'effacement, la ligne n'existe plus en base, et ni Bruno, ni Sofia en dépannage, ni une
    lecture à une date passée ne rend le texte ; le journal a une ligne « PV transmis », avec l'assemblée et le
    moment, pour chaque assemblée, avec ou sans observation ; sauvegarde d'avant le PV restaurée : le texte est
    effacé avant que le serveur se dise « prêt » ; journal rejoué deux fois, même état. accès de qui transmet le PV
    fermé pendant l'attente du verrou : 401 `non_connecte`, et le texte est toujours là. Défauts à remettre :
    effacer dans une transaction à part ; ne cacher qu'à la lecture ; ne compter que sur l'étape ; compter en heure
    universelle ; retenir le texte pour un litige ; n'écrire la ligne que s'il y avait un texte ; rouvrir avant
    l'étape du jour ; se fier à la session lue avant le verrou.
- **Preuves** : `observations_fermees_au_pv`, `observations_effacees_a_leur_jour`,
  `observations_effacees_apres_restauration`, `pv_transmis_rejoue`, `transmettre_un_pv_relit_la_session` (part des
  observations)
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (question 61).

### 4.24 : Terminer un litige sans jugement
- **En tant que** syndic, **je veux** inscrire un désistement ou un accord, **afin que** le litige se lise terminé.
- **Exigences** : FR-027, SEC-002, SEC-009, SEC-014, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges`
- **Après** : 4.11
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : désistement ou accord, son jour, sa pièce ; « terminé sans jugement » ; fin
  annulée ou remplacée, encore lisible ; avertissement sans pièce.
- **Critère** : Quand Bruno inscrit le désistement du 3 novembre 2027 avec sa pièce, alors le litige se lit
  « terminé sans jugement », avec ce jour, aucune part ne change et rien ne s'annonce.
- **Tests** :
  - `@happy` : désistement, puis accord sur un autre litige ; jour du désistement corrigé par une nouvelle fin : les
    deux se lisent.
  - `@negative` : fin datée de demain (cas 4, exemple « jour_a_venir » du contrat) ; seconde fin, ou fin après un
    jugement (cas 4, `etat_change`, exemple « litige_termine ») ; fin inscrite par Nadia, copropriétaire, puis par
    Sofia, administratrice (cas 1, `titre_insuffisant`) : à chaque fois, c'est refusé et le litige ne change pas.
  - `@edge` : désistement daté d'aujourd'hui, accepté ; fin annulée : le litige est de nouveau en cours, les deux
    actes se lisent, et une nouvelle fin est acceptée ; fin qui n'est plus en vigueur, annulée encore : 409
    `etat_change` ; Nadia, syndic et partie adverse, inscrit la fin : acceptée ; code de seize minutes : accepté.
  - `@security` : deux fins ensemble, à deux connexions : une seule est en vigueur ; une fin n'est ni annoncée, ni
    envoyée par courriel ; accord sans pièce : au premier envoi, 409 `avertissement_a_lire` (exemple
    « action_en_justice » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la fin, « sans pièce », et
    sa trace s'écrivent ensemble ; le jour de la fin change entre les deux envois : l'avertissement revient (règle
    commune : 1.35). Défauts à remettre : supprimer l'ancienne fin ; lire l'état avant le verrou de l'ACP ; annoncer
    la fin ; changer une part ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `fin_et_jugement_ensemble` (part des deux fins)
- **Note** : décidé par délégation du PO. Un jugement déposé ensuite remplace cette fin : 4.26. La ligne
  d'information avant d'inscrire une fin est en 4.35, l'effet d'une fin corrigée ou annulée sur les votes gardés en
  4.34.

### 4.25 : Corriger un litige
- **En tant que** syndic, **je veux** remplacer un litige mal inscrit, **afin que** chacun lise le bon.
- **Exigences** : FR-027, FR-003, SEC-001, SEC-002, SEC-005, SEC-009, SEC-014, SEC-018
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges`
- **Après** : 4.24, 4.32, 1.29, 1.32
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : corriger, tout le litige à relire ; « remplacé par » et « remplace », les deux
  lisibles ; code demandé ; avant de corriger un litige en cours, une ligne : « Si ce litige prend fin ou ne vise
  plus une assemblée, il ne retient ses votes notés qu'un mois de plus. » ; refus au syndic partie adverse.
- **Critère** : Étant donné un litige inscrit avec la mauvaise partie adverse, quand Bruno le remplace avec un code
  récent, alors les deux se lisent et seul le second a un effet.
- **Tests** :
  - `@happy` : partie adverse corrigée ; rôle inscrit par erreur, corrigé : le second dit que l'ACP a fait la
    demande de départ, et le premier garde ce qu'il disait ; décision attaquée ajoutée ; la fin, les jugements et
    les pièces du premier se lisent avec le second.
  - `@negative` : remplacé par Nadia, copropriétaire, puis par Sofia, administratrice (cas 1, `titre_insuffisant`) ;
    code de plus de quinze minutes (cas 5, `code_recent_requis`) ; Nadia, syndic et partie adverse (cas 5,
    `titre_insuffisant`, exemple « syndic_partie_adverse » du contrat) ; litige déjà remplacé (cas 4,
    `etat_change`) : à chaque fois, c'est refusé et aucun litige ne change.
  - `@edge` : la liste des décisions attaquées se redonne en entier : une décision omise n'est plus attaquée ;
    Claire, syndic provisoire adjointe, remplace un litige qui cite Nadia, syndic : accepté ; Nadia, syndic,
    remplace un litige contre Omar par un litige qui la cite : même refus ; litige en cours à corriger : la ligne
    s'affiche, rien n'est à confirmer pour elle, aucun second accord n'est demandé et rien ne s'annonce ; litige
    déjà fini à corriger : elle ne s'affiche pas.
  - `@security` : le refus vaut si le premier litige ou le second cite le syndic, ou la société que le syndic
    représente ; les refus se jugent dans l'ordre : titre, droit de lire, partie adverse, code récent : le syndic
    partie adverse, avec un code ancien, reçoit « syndic_partie_adverse », un autre syndic, avec le même code,
    `code_recent_requis` ; deux remplacements ensemble : un seul passe, l'autre 409 `etat_change` ; remplacement et
    accès de qui agit fermé, à deux connexions, dans les deux ordres : la fermeture d'abord, 401 `non_connecte`,
    rien n'est écrit et le premier litige reste en vigueur, le remplacement d'abord, il vaut (règle commune :
    1.29) ; la partie adverse du premier ou du second ne reçoit aucun champ réservé, sur l'un ni sur l'autre, à une
    date passée non plus ; un mot témoin dans chaque champ réservé des deux litiges : après la correction, il n'est
    ni dans les annonces, ni dans les courriels, ni dans « toutes mes données » de l'une ou de l'autre partie
    adverse ; pièce faite pour l'un des deux, puis retirée : ni annonce, ni courriel pour elles, et les autres sont
    prévenus. Défauts à remettre : modifier le premier ; ne regarder que le litige que l'on lit ; demander le code
    avant de juger la personne ; lire l'état avant le verrou ; juger le droit à la date demandée ; se fier à la
    session lue avant le verrou ; faire de la ligne un avertissement à confirmer ; choisir les destinataires d'après
    le seul litige que la pièce cite.
- **Preuves** : `litige_corrige_ferme_les_deux`, `remplacer_un_litige_relit_la_session`,
  `refus_d_un_litige_dans_l_ordre` (part du litige)
- **Note** : décidé par délégation du PO. Un recours qui cite un litige corrigé, et la place du rôle dans l'ordre
  des refus, sont en 4.36. Les parts après un rôle corrigé sont en 5.30 et 6.44. Les charges à lier ou à retirer
  sont en 5.27 et 5.28, l'effet sur les votes gardés en 4.33, le dernier jour lu sur le litige en 4.35. Un jugement
  en attente sur ce litige est en 4.37.

### 4.26 : Dire l'issue d'un litige
- **En tant que** copropriétaire, **je veux** lire ce que le juge a décidé, **afin de** connaître la suite.
- **Exigences** : FR-026, FR-027, FR-046, SEC-001, SEC-009, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements` et `POST /acps/{acp}/litiges`
- **Après** : 4.10, 4.24
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : « Ce que devient la demande de départ », quatre réponses : « fondée », « fondée
  en partie », « non fondée », ou « Ce jugement ne change rien à la demande de départ. » ; sous le champ, une
  ligne : « Répondez pour la demande de départ, celle du premier procès, et non pour l'appel. » ; la quatrième
  réponse se lit « terminé, sans issue » ; à part, la décision annulée ou réformée ; jugement remplacé.
- **Critère** : Étant donné un jugement qui annule une décision et rejette le reste de la demande, quand Bruno
  l'inscrit « fondée en partie », alors la décision est annulée, le litige est terminé, et son issue est « fondée en
  partie ».
- **Tests** :
  - `@happy` : jugement inscrit par Sofia avec le seul numéro de rôle ; jugement corrigé par un second : la décision
    citée à tort reprend son effet, et tous en sont prévenus (exemple « decision_retablie » de la route
    `annonces`) ; quatrième réponse (`sans_changement`) sur un premier litige : il est terminé et se lit « terminé,
    sans issue » (`termine_sans_issue`).
  - `@negative` : jugement sans pièce (cas 4, `champ_invalide`) ; numéro de rôle inconnu (cas 4) ; jugement inscrit
    par Nadia, copropriétaire (cas 1) ; second jugement sur un litige déjà jugé, quatrième réponse comprise, sans le
    remplacer (cas 4, `etat_change`) ; fin sans jugement après la quatrième réponse (cas 4, `etat_change`) ;
    jugement qui ne cite ni litige, ni décision, avec son jour, sa pièce et son texte seuls (cas 4,
    `champ_invalide`) : à chaque fois, c'est refusé, aucun litige ne change et rien n'est annoncé.
  - `@edge` : issues « fondée » et « non fondée », un test chacune : elles sont gardées ; « fondée », dans un
    jugement qui cite le litige, mais pas la décision attaquée : la décision reste en vigueur ; sous le champ, la
    ligne se lit mot pour mot : « Répondez pour la demande de départ, celle du premier procès, et non pour
    l'appel. » ; demande rejetée sans être examinée : « non fondée » ; litige terminé, il reste lisible ; jugement
    qui ne cite que la décision : le litige reste en cours, puis un second le remplace, cite aussi le litige, et le
    termine ; jugement qui cite le mauvais litige, puis corrigé : ce litige est de nouveau en cours, et les deux
    jugements se lisent ; jugement sur un litige « terminé sans jugement » : accepté, il remplace cette fin, et les
    deux se lisent ; quatrième réponse sur un tel litige : de même, et il se lit « terminé, sans issue », non plus
    « terminé sans jugement » ; cette réponse corrigée par « non fondée », puis « fondée » corrigée par cette
    réponse : l'état suit le second jugement, et les deux se lisent ; jugement inscrit avec un code de seize
    minutes : accepté.
  - `@security` : une fin et un jugement ensemble : le jugement est en vigueur, dans les deux ordres ; Sofia
    remplace le jugement qu'elle a inscrit ; celui d'un autre, puis un identifiant inconnu : le même 404 ; la
    réponse faite à Sofia ne dit rien du litige, même s'il était terminé, et la quatrième réponse reçoit la même que
    les trois autres ; un jugement qui cite un litige d'une autre ACP : refusé comme un inconnu. Défauts à
    remettre : déduire l'issue de l'annulation, puis l'inverse ; dire « ce n'est pas le vôtre » ; tenir une fin sans
    jugement pour une issue ; oublier d'annoncer la décision rétablie ; lire l'état avant le verrou ; inscrire un
    jugement sans objet ; refuser la quatrième réponse après une fin sans jugement ; la lire comme cette fin ; ôter
    la ligne sous le champ.
- **Preuves** : `fin_et_jugement_ensemble`, `jugement_sans_objet_refuse`, `sans_changement_remplace_la_fin`,
  `issue_jamais_deduite_de_l_annulation`, `ligne_demande_de_depart_lue`
- **Note** : décidé par délégation du PO. Qu'une demande rejetée sans être examinée soit « non fondée » est à
  confirmer par un juriste. Un recours, et l'issue qui tient dans toute la suite, sont en 4.36. L'effet sur les
  parts est en 5.26, 5.30, 6.39 et 6.44. L'effet d'un jugement corrigé ou tardif sur les votes gardés est en 4.34,
  la ligne d'information avant de l'inscrire en 4.35. Ici, qui inscrit n'est pas partie adverse. Sinon, le jugement
  attend l'accord d'un administrateur, quelle que soit la réponse : 4.37 et 4.38.

### 4.32 : Fermer un litige à la partie adverse
- **En tant que** copropriétaire, **je veux** que la partie adverse ne lise pas ce que l'ACP prépare, **afin que**
  l'ACP se défende.
- **Exigences** : FR-027, FR-040, FR-045, SEC-001, SEC-002, SEC-009, SEC-014, SEC-021, SEC-024
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/litiges`, `GET /acps/{acp}/pieces` et `GET
  /acps/{acp}/pieces/{piece}`
- **Après** : 4.24, 4.26, 3.6
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : le litige lu par la partie adverse, avec la même phrase que pour tous et sans
  rien d'autre.
- **Critère** : Étant donné Nadia, partie adverse, quand elle ouvre le litige, sa fin et ses jugements, alors aucun
  champ réservé n'est dans la réponse, et la phrase sur la correspondance est la même que pour chacun.
- **Tests** :
  - `@happy` : Omar lit le litige, sa fin, ses jugements et leurs pièces permises ; Nadia, partie adverse, lit
    l'objet, le numéro de rôle, la fin et son jour.
  - `@negative` : Paul, partie adverse, demande la correspondance avec l'avocat, comme copropriétaire, puis comme
    membre du conseil (cas 1, 404 `introuvable`) : c'est refusé et rien n'est rendu ; pièce faite pour un litige
    envoyée « commune » (cas 4, `champ_invalide`) : c'est refusé et aucune pièce n'est gardée.
  - `@edge` : deux litiges en cours, un seul contre Nadia : elle lit la correspondance de l'autre, pas celle du
    sien ; Ève citée, et non Marc, l'autre titulaire de C2 : elle seule est partie adverse ; société citée : son
    représentant l'est ; pièce déjà commune, citée ensuite : elle reste ouverte à Nadia, sans son lien avec le
    litige ; liste des pièces en plusieurs pages : chaque page est pleine.
  - `@security` : litige, fin et jugement avec, puis sans pièce : la même forme, champs absents, sous chacun des
    titres de Nadia, même syndic qui a inscrit l'acte ; Karim non plus ne lit pas la correspondance ; en dépannage,
    elle reste fermée si la personne est partie ; une pièce privée citée par la fin ou le jugement, déposée sans le
    champ `litige`, est fermée de même ; par le lien direct, même réponse que pour un identifiant au hasard ; rien
    ne dit qu'une pièce est cachée, ni combien, ni quand, ni laquelle ; lecture à une date passée et réponse
    rejouée : les mêmes champs manquent, et le droit se juge au moment où l'on lit. Défauts à remettre : rendre une
    liste vide ; ne filtrer que le litige ; ne regarder que le titre présenté, pas la personne ; excepter l'auteur ;
    rendre un compte de pièces cachées ; filtrer après avoir découpé les pages ; répondre que la pièce est réservée.
- **Preuves** : `partie_adverse_meme_forme`, `partie_adverse_dans_chaque_sortie`, `piece_d_une_fin_fermee`,
  `piece_faite_pour_un_litige_404`
- **Note** : la correspondance avec l'avocat est fermée par le PO, le reste est décidé par délégation. La passation,
  la remise et l'export suivent la même règle : 6.3, 6.8 et 5.9.

### 4.27 : Effacer les votes notés à leur terme
- **En tant que** copropriétaire, **je veux** que mon vote noté s'efface quand il ne sert plus, **afin que** KoproGo
  ne le garde pas toujours.
- **Exigences** : FR-022, FR-023, FR-024, FR-041, FR-044, SEC-005, SEC-007, SEC-009, SEC-015, SEC-023
- **Points d'API** : aucun nouveau, ceux de 4.6, 4.7 et 4.9
- **Après** : 4.9, 4.14, 4.20, 0.13
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : résultat de chaque vote, toujours là ; votes effacés, et depuis quel
  jour ; corriger ou tirer un PV, refusé.
- **Critère** : Étant donné l'assemblée du 12 mars 2027 et son PV transmis le 2 avril, quand le 13 août arrive,
  alors les votes notés et la trace de séance n'existent plus, et le résultat de la toiture, 510 voix contre 150, se
  lit encore.
- **Tests** :
  - `@happy` : PV transmis le 2 avril : gardés jusqu'au 12 août 2027 compris, effacés le 13 ; vote d'Omar corrigé
    pendant la séance : la valeur d'avant, le motif et l'auteur sont gardés jusqu'au 12 août 2027 compris, et
    effacés le 13, le même jour que les votes ; PV transmis le 8 octobre 2027 : là la veille, effacés ce jour, dans
    la même transaction ; PV jamais transmis : gardés jusqu'au 12 mars 2028 compris, effacés le 13.
  - `@negative` : le 13 mars 2028, sans PV transmis : arrivée notée, heure corrigée, vote corrigé, puis PV à tirer
    des votes, un test chacun (cas 4, `regle_non_respectee`, exemple « votes_effaces » du contrat) ; trace d'une
    correction demandée par Nadia, qui ne tient pas la séance (cas 3) : à chaque fois, c'est refusé, et ni le
    résultat, ni le PV ne changent.
  - `@edge` : assemblée du 30 septembre 2027, PV transmis en octobre : gardés jusqu'au 29 février 2028 compris,
    effacés le 1er mars ; PV à tirer le 12 mars 2028 : accepté ; PV rédigé avant l'effacement, déposé après :
    accepté ; étape du jour manquée deux jours : la suivante efface tout ce qui est échu et rien d'autre, et rien ne
    se lit après le terme, même sans elle ; trace d'une correction, dernier jour du terme : encore là, le lendemain,
    plus rien ; heure de Bruxelles ; transmission en échec : rien n'est effacé et le PV n'est pas transmis.
  - `@security` : la trace de séance s'efface avec les votes : heures d'arrivée et de départ, valeur d'avant une
    correction, motif, auteur, que plus personne ne lit, même à une date passée ; la trace d'un avertissement reste
    avec son acte et ne nomme personne ; une lecture à une date passée ne rend rien d'effacé ; la preuve de chaque
    acte reste intacte ; la fonction qui efface, appelée le dernier jour avec le compte de l'application : la base
    refuse, et les lignes restent ; ce compte ne modifie, ni ne supprime une ligne autrement, avant comme après le
    terme ; votes effacés, puis résultat changé avec le compte propriétaire : preuve rompue, à cette entrée ; accès
    de qui transmet le PV fermé pendant l'attente du verrou : 401 `non_connecte`, et les votes sont là. Défauts à
    remettre : compter en jours ; déborder sur le mois d'après ; effacer dans une seconde transaction ; effacer hors
    du verrou de l'ACP ; garder un historique ; hacher les votes notés avec le PV ; n'écrire la règle que dans le
    serveur ; attendre l'étape pour fermer la lecture ; effacer aussi le résultat ; ne chercher que les termes de la
    veille ; n'effacer que les votes, sans la trace ; garder la trace d'une correction un jour de plus que les
    votes ; donner la suppression à ce compte ; sortir le résultat du contenu haché ; oublier le PV à tirer ; se
    fier à la session lue avant le verrou.
- **Preuves** : `terme_des_votes_au_jour_pres`, `base_refuse_d_effacer_avant_le_terme`,
  `votes_effaces_par_la_fonction_seule`, `votes_illisibles_des_le_terme`, `etape_manquee_rattrapee`,
  `transmission_tardive_efface_les_votes`, `trace_de_seance_effacee_aussi`, `preuve_intacte_sans_les_votes`,
  `resultat_reste_dans_la_preuve`, `rien_ne_se_note_apres_l_effacement`, `transmettre_un_pv_relit_la_session` (part
  des votes notés)
- **Note** : que la trace des corrections s'efface en même temps que les votes est décidé par le PO le 2026-12-28 :
  cela précise D11. Le reste est décidé par délégation du PO. Les durées sont à confirmer par l'ASBL (questions 19
  et 61) : [ADR 0066](../../adr/0066-actes-immuables-et-deux-dates.md), troisième amendement. Un litige qui les
  retient est en 4.28, 4.33 et 4.34, la restauration en 4.31.

### 4.28 : Garder les votes pendant un litige
- **En tant que** partie à un procès, **je veux** que les votes d'une décision attaquée restent, **afin que** le
  juge puisse les demander.
- **Exigences** : FR-023, FR-024, FR-027, SEC-001, SEC-009, SEC-023
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges` et `POST /acps/{acp}/jugements`
- **Après** : 4.24, 4.26, 4.27
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : votes gardés pour un litige, sans dire à la partie adverse plus qu'aux
  autres.
- **Critère** : Étant donné l'assemblée du 12 mars 2027, son PV transmis le 2 avril, et un litige contre la toiture
  inscrit le 1er août, quand le jugement rendu le 20 décembre 2027 s'inscrit le 10 janvier 2028, alors les votes
  restent jusqu'au 10 février compris, et s'effacent le 11.
- **Tests** :
  - `@happy` : litige inscrit le 12 août 2027 : ils restent ; recours inscrit le 10 février 2028, qui cite ce
    litige, puis la seule décision sur la toiture : ils restent jusqu'à sa fin, plus un mois.
  - `@negative` : vote corrigé pendant que le litige les retient, PV signé déposé (cas 2, `etat_change`) : c'est
    refusé et aucun vote ne change ; litige inscrit le 13 août, puis vote à corriger (cas 4, exemple
    « votes_effaces » du contrat) : c'est refusé, et rien ne revient.
  - `@edge` : litige contre une autre assemblée, ou sans décision citée : effacés le 13 août ; recours inscrit le 11
    février : sans effet ; désistement inscrit le 1er juillet 2027 : le terme ordinaire vaut, effacés le 13 août ;
    deux litiges, un seul prend fin : ils restent ; vote corrigé en séance, puis litige qui retient les votes : la
    trace de cette correction reste avec eux, et s'efface le même jour ; PV jamais transmis, litige inscrit le 12
    mars 2028 : ils restent au-delà des douze mois.
  - `@security` : votes retenus, PV transmis : Nadia ne lit que le sien, et ni Bruno, ni Sofia en dépannage, ni la
    partie adverse n'en lisent un autre ; litige inscrit le 13 août, étape du jour pas encore passée : rien ne
    redevient lisible ; un litige inscrit pendant l'étape du jour, à deux connexions, dans les deux ordres : l'un
    attend l'autre, et les votes restent ou sont déjà effacés ; le dernier jour, l'étape du jour, la transmission du
    PV et le litige ensemble, à trois connexions, dans les six ordres : tout reste, ou tout est effacé, et si le
    litige passe le premier, tout reste. Défauts à remettre : oublier le litige ; retenir pour toute action en
    cours ; compter le mois depuis le jour du jugement, et non de son inscription ; oublier le terme ordinaire quand
    il est plus tard ; ne regarder qu'un litige ; ouvrir les votes pendant le litige ; lire les litiges avant le
    verrou ; les lire avant le verrou, à la transmission du PV.
- **Preuves** : `litige_a_temps_retient_les_votes`, `litige_d_ailleurs_ne_retient_rien`,
  `un_mois_apres_l_inscription`, `etape_et_litige_ensemble`, `votes_retenus_sans_lecteur_de_plus`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61). Le mois de plus est un choix,
  sans source. Un litige remplacé est en 4.33, une fin ou un jugement qui change en 4.34, le dernier jour lu sur le
  litige en 4.35. Un jugement qui attend un accord compte au jour de cet accord : 4.38.

### 4.33 : Garder les votes quand un litige est remplacé
- **En tant que** partie à un procès, **je veux** qu'une erreur corrigée dans un litige n'efface aucun vote, **afin
  que** la preuve ne se perde pas.
- **Exigences** : FR-023, FR-027, SEC-005, SEC-009, SEC-018, SEC-023
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges`
- **Après** : 4.25, 4.28
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : la ligne d'information est en 4.25, le dernier jour en 4.35.
- **Critère** : Étant donné l'assemblée du 12 mars 2027, son PV transmis le 2 avril, et un litige contre la toiture
  inscrit le 1er août, quand Bruno le remplace le 1er septembre par un litige qui ne vise plus l'assemblée, alors
  rien n'est effacé ce jour-là, les votes restent jusqu'au 1er octobre compris, et s'effacent le 2.
- **Tests** :
  - `@happy` : litige en cours remplacé le 1er septembre, le second attaque encore la toiture : ils restent, à la
    date du premier ; remplacé sans viser l'assemblée, puis remplacé de nouveau le 20 septembre par un litige qui la
    vise : ils restent.
  - `@negative` : remplacement envoyé par Nadia, copropriétaire (cas 1, `titre_insuffisant`), puis par Bruno avec un
    code de seize minutes (cas 5, `code_recent_requis`) : à chaque fois, c'est refusé, le premier litige retient
    encore, et aucun mois ne commence.
  - `@edge` : second remplacement le 2 octobre : trop tard, rien ne revient ; litige du 1er juin, remplacé le 1er
    juillet sans viser l'assemblée : le terme ordinaire vaut, effacés le 13 août ; litige en cours qui la vise pour
    la première fois le 10 août : ils restent, le 1er septembre : rien ne revient ; litige déjà fini, sa fin
    inscrite le 10 janvier 2028, remplacé le 20, que le second vise encore l'assemblée ou non, un test chacun :
    gardés jusqu'au 10 février compris, effacés le 11 ; litige fini le 1er juillet 2027, remplacé le 20 par un
    litige qui la vise pour la première fois : il ne retient rien, effacés le 13 août ; ce litige fini le 10 janvier
    2028, recours du 1er février qui ne cite que lui, puis litige remplacé le 20 février sans viser l'assemblée :
    gardés jusqu'au 20 mars compris ; le même recours cite aussi la décision : ils restent ; litige déjà fini contre
    une autre assemblée, avec un recours en cours qui ne cite que lui, remplacé le 1er août 2027 par un litige qui
    vise celle-ci : ils restent, encore là le 13 août ; deux litiges, un seul remplacé : ils restent.
  - `@security` : accès de Bruno fermé pendant que le remplacement attend le verrou : 401 `non_connecte`, les votes
    restent retenus et aucun mois ne commence ; remplacement et étape du jour ensemble, à deux connexions, dans les
    deux ordres : l'un attend l'autre, et l'étape n'efface jamais avant le nouveau jour. Défauts à remettre :
    effacer le jour du remplacement ; dater le second du jour de la correction ; faire repartir le mois d'un litige
    déjà fini ; compter ce second comme en cours ; oublier le terme ordinaire quand il est plus tard ; ignorer un
    second remplacement pendant le mois ; oublier un autre litige qui retient encore ; laisser le recours retenir ;
    ne regarder que le litige cité ; ne pas relire les recours au remplacement ; se fier à la session lue avant le
    verrou.
- **Preuves** : `litige_remplace_garde_sa_date`, `recours_suit_le_litige_cite`,
  `remplacer_un_litige_relit_la_session` (part des votes notés)
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61). À part de 4.28, déjà pleine.
  Seules l'étape du jour et la transmission du PV effacent : la table des cas est dans l'[architecture, §
  9](../architecture.md#effacer-les-bulletins-et-la-trace-de-séance). Les lignes au journal sont en 4.31.

### 4.34 : Garder les votes quand une fin ou un jugement change
- **En tant que** partie à un procès, **je veux** que le dernier mois se compte juste quand une fin ou un jugement
  change, **afin que** les votes ne s'effacent ni trop tôt, ni trop tard.
- **Exigences** : FR-023, FR-026, FR-027, SEC-009, SEC-023
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges` et `POST /acps/{acp}/jugements`
- **Après** : 4.24, 4.26, 4.28
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : le dernier jour se lit en 4.35.
- **Critère** : Étant donné l'assemblée du 12 mars 2027, son PV transmis le 2 avril, et la fin sans jugement d'un
  litige contre la toiture inscrite le 10 janvier 2028, quand Bruno la corrige le 20 par une seconde fin, alors les
  votes restent jusqu'au 10 février compris, et non jusqu'au 20.
- **Tests** :
  - `@happy` : fin annulée le 20 janvier : le litige est de nouveau en cours, et ils restent ; jugement déposé le 5
    février, après la fin du 10 janvier : gardés jusqu'au 5 mars compris.
  - `@negative` : seconde fin envoyée le 20 janvier sans remplacer la première (cas 4, `etat_change`, exemple
    « litige_termine » du contrat) : c'est refusé, et les votes s'effacent toujours le 11 février ; fin annulée le
    11 février, votes effacés ce jour-là, puis vote à corriger (cas 4, exemple « votes_effaces ») : c'est refusé, et
    rien ne revient.
  - `@edge` : jugement du 10 janvier corrigé le 20, sur le même litige : gardés jusqu'au 10 février compris ;
    jugement du 10 janvier qui « ne change rien à la demande de départ » : gardés jusqu'au 10 février compris,
    effacés le 11 ; cette réponse, inscrite le 10 et corrigée le 20 par « fondée », puis l'inverse : le 10 février
    encore ; fin du 10 janvier 2028 annulée le 20, puis nouvelle fin le 1er février : gardés jusqu'au 1er mars
    compris ; jugement déposé le 11 février, après la fin du 10 janvier : rien ne revient ; jugement du 10 janvier
    corrigé le 20, car il citait le mauvais litige, le bon étant en cours contre une autre assemblée : les votes du
    12 mars sont de nouveau retenus, et ceux de l'autre assemblée gardés jusqu'au 20 février compris ; les deux
    litiges visent la même assemblée : celui de nouveau en cours la retient ; fin corrigée quand le terme ordinaire
    est plus tard : le terme ordinaire vaut.
  - `@security` : fin annulée et étape du jour ensemble, à deux connexions, dans les deux ordres : l'un attend
    l'autre, et les votes restent ou sont déjà effacés ; dix corrections de suite de la même fin : le dernier jour
    ne bouge pas. Défauts à remettre : compter depuis la correction ; tenir une annulation pour une correction ;
    compter le jugement depuis la fin sans jugement ; compter la nouvelle fin depuis la fin annulée ; laisser fini
    le litige cité à tort ; compter le bon litige depuis le premier jugement ; faire revenir des votes effacés ;
    lire les fins avant le verrou ; tenir la quatrième réponse pour un litige encore en cours.
- **Preuves** : `fin_corrigee_ne_prolonge_pas`, `fin_annulee_puis_refaite`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61). À part de 4.28, déjà pleine.
  Une correction ne prolonge jamais la garde. Les lignes au journal sont en 4.31.

### 4.35 : Lire jusqu'à quand un litige retient les votes
- **En tant que** personne qui peut lire un litige, **je veux** savoir jusqu'à quand il retient les votes notés,
  **afin de** les demander à temps pour un recours.
- **Exigences** : FR-023, FR-027, FR-046, SEC-001, SEC-002, SEC-023
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/litiges`, `POST /acps/{acp}/litiges` et `POST
  /acps/{acp}/jugements`
- **Après** : 4.32, 4.33, 4.34
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : sur un litige, pour chaque assemblée visée, « en cours » ou le dernier jour où il
  retient les votes, toujours avec « Le terme ordinaire vaut s'il est plus tard. » ; avant d'inscrire une fin ou un
  jugement, la ligne « Si ce litige prend fin ou ne vise plus une assemblée, il ne retient ses votes notés qu'un
  mois de plus. »
- **Critère** : Étant donné un litige qui attaque une décision du 12 mars 2027, quand sa fin est inscrite le 15
  novembre 2027, alors il ne dit plus « en cours », mais le 15 décembre 2027, avec la phrase sur le terme ordinaire.
- **Tests** :
  - `@happy` : litige en cours : « en cours » pour l'assemblée du 12 mars 2027 ; litige qui vise deux assemblées :
    une ligne pour chacune ; Bruno inscrit la fin d'un litige, puis un jugement sur un autre : la ligne s'affiche à
    chaque fois, et rien n'est à confirmer pour elle.
  - `@negative` : Karim, comptable externe, demande les litiges (cas 1) : c'est refusé, et ni le litige, ni ce jour
    n'est rendu.
  - `@edge` : litige fini le 15 novembre 2027, lu le 15 décembre : le jour se lit, le 16 : aucun jour ; jugement du
    15 novembre qui « ne change rien à la demande de départ » : le 15 décembre aussi ; fini le 1er juillet 2027, PV
    transmis le 2 avril : le 1er août se lit, même si le terme ordinaire est le 12 ; litige remplacé le 1er
    septembre, le second ne vise plus l'assemblée : le 1er octobre se lit sur le premier ; le second la vise
    encore : « en cours » se lit sur lui seul ; recours en cours qui ne cite que ce litige : « en cours » se lit sur
    le recours ; litige sans décision citée, ou votes déjà effacés : aucun jour.
  - `@security` : litige fini, avec, puis sans un autre litige en cours contre la même assemblée : la même valeur,
    et rien ne dit que l'autre retient ; Nadia, partie adverse, et Paul, au conseil, lisent ce même jour ; aucun
    vote n'est dans la réponse ; Sofia, administratrice sans titre, inscrit un jugement en citant un numéro de rôle
    en cours, puis fini, puis inconnu : avant l'envoi, la même ligne, mot pour mot, et l'écran ne demande pas l'état
    du litige ; la ligne n'ajoute ni refus, ni avertissement à confirmer, ni second accord, ni annonce. Défauts à
    remettre : rendre le plus tardif des deux jours ; rendre un jour passé ; rendre le terme ordinaire ; cacher ce
    jour à la partie adverse ; le dire sur les deux litiges après un remplacement ; oublier la phrase ; ne montrer
    la ligne à Sofia que pour un litige en cours.
- **Preuves** : `jour_des_votes_de_ce_litige_seul`, `ligne_avant_jugement_sans_etat`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61). À part de 4.28, déjà pleine.
  Aucun droit de plus : ce jour se lit par qui lit le litige. Le champ est `votes_retenus` du contrat ([ADR
  0068](../../adr/0068-contrat-d-api-materialise.md), vingt-septième amendement). La ligne avant de corriger un
  litige est en 4.25. Le dossier d'une vente ne donne pas ce jour : 6.4.

### 4.29 : Prévenir d'un PV pas transmis
- **En tant que** personne qui tient la séance, **je veux** savoir que le PV n'est pas transmis, **afin de** le
  faire avant l'effacement des votes.
- **Exigences** : FR-024, FR-046, SEC-001, SEC-003, SEC-023
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/annonces`
- **Après** : 4.33, 4.34, 3.3
- **Couches** : application, adapter, écran · **Taille** : M
- **Écran** : `/acp/:id` : l'annonce en tête, avec le jour de l'assemblée et celui de l'effacement, jusqu'au PV
  transmis.
- **Critère** : Étant donné l'assemblée du 12 mars 2027 sans PV transmis, quand le 12 février 2028 arrive, alors
  Bruno, qui tient la séance, reçoit l'annonce « pv_pas_transmis » du contrat, avec le 13 mars 2028.
- **Tests** :
  - `@happy` : Bruno transmet le PV : l'annonce quitte la tête.
  - `@negative` : Nadia, puis Paul au conseil, ouvrent les annonces : l'annonce n'y est pas ; Claire, qui l'a reçue
    sans avoir tenu la séance, demande les votes notés (cas 1) : c'est refusé, et rien n'est rendu.
  - `@edge` : aucune annonce le 11 février ; une seule à partir du 12 ; aucune si le PV est transmis avant, ou si un
    litige retient les votes ; litige contre la toiture inscrit le 20 février, après elle : elle quitte la tête ; sa
    fin inscrite le 1er mars : l'annonce part ce jour-là et dit le 2 avril ; litige corrigé le 1er mars, qui ne vise
    plus l'assemblée : de même ; recours qui cesse de les retenir ce jour-là, avec le litige qu'il cite : de même ;
    fin du 1er mars, puis litige remplacé le 10 : aucune autre annonce, le même jour ; fin du 1er mars annulée le
    10 : le litige est de nouveau en cours, et elle quitte la tête ; jugement déposé le 20 mars, après la fin sans
    jugement du 1er : une annonce neuve dit le 21 avril, et l'ancienne n'est plus en tête ; fin inscrite le 1er mai
    2028 : elle part ce jour-là et dit le 2 juin ; fin inscrite le 1er décembre 2027 : aucune ce jour-là, une le 12
    février 2028, qui dit le 13 mars ; un autre litige les retient encore : aucune ; Bruno sans titre ce jour-là :
    Claire, syndic en fonction, la reçoit ; sans syndic, Sofia ; jour de l'effacement passé, elle quitte la tête.
  - `@security` : l'annonce ne dit que deux jours, aucun vote, ni aucun litige, et n'ouvre aucune lecture ; reçue
    par le syndic pour une séance convoquée sans syndic, elle n'ouvre que le dépôt du PV signé, prouvé en 6.46 ; une
    seule personne la reçoit. Défauts à remettre : l'envoyer à tous les copropriétaires ; l'envoyer à qui a tenu la
    séance, même sans titre ; ouvrir les votes à qui la reçoit ; l'envoyer pendant un litige qui retient ; la
    laisser en tête sous un litige ; attendre la date d'un mois avant, déjà passée ; l'envoyer le jour de la fin
    alors qu'il reste plus d'un mois ; oublier un autre litige qui retient encore ; n'écouter que la fin, et pas le
    remplacement ; garder l'ancien jour ; tenir une correction pour une seconde fin.
- **Preuves** : `pv_pas_transmis_a_une_seule_personne`, `pv_pas_transmis_n_ouvre_rien`,
  `annonce_dit_le_nouveau_jour`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61). Rien n'est bloqué.

### 4.30 : Relire mes votes dans mes données
- **En tant que** copropriétaire, **je veux** lire mes votes notés et jusqu'à quand ils sont gardés, **afin
  d'**exercer mes droits.
- **Exigences** : FR-045, FR-023, FR-024, SEC-001, SEC-015, SEC-023, SEC-029
- **Points d'API** : aucun nouveau, `GET /moi/donnees`
- **Après** : 4.28, 3.15
- **Couches** : application, http, écran · **Taille** : S
- **Écran** : `/moi` : mon vote par point, avec son dernier jour, ou « retenu par un litige » ; avertissement lu en
  tenant une séance, avec, puis sans sa phrase.
- **Critère** : Étant donné le PV du 12 mars 2027 transmis le 2 avril, quand Nadia ouvre « toutes mes données » le
  12 août, alors elle lit son vote « pour » la toiture, gardé jusqu'à ce jour ; le 13, il n'y est plus.
- **Tests** :
  - `@happy` : les votes de Nadia, point par point ; votes retenus par un litige : ils y sont encore, et la page le
    dit.
  - `@negative` : demande sans session (cas 1, 401 `non_connecte`) : c'est refusé, et rien ne sort ; avant le PV
    transmis, la sorte ne rend aucun vote.
  - `@edge` : PV transmis le 8 octobre 2027, sans litige : aucun vote ne se relit ; un vote porte son dernier jour
    ou « retenu par un litige », jamais les deux ; avertissement « voix sans droit » lu par Bruno en tenant la
    séance : avant le PV transmis, sa page dit la phrase, l'acte, le cas et le moment, après, l'acte, le cas et le
    moment.
  - `@security` : le vote d'une autre personne du même lot n'y est jamais ; deux litiges possibles : la réponse dit
    « retenu par un litige », la même pour la partie adverse et pour un autre, sans jour, ni identifiant, ni numéro
    de rôle ; après le PV transmis, « toutes mes données » ne rend plus la phrase de l'avertissement, même à Bruno,
    et aucune autre réponse ne la porte. Défauts à remettre : filtrer sur le lot ; rendre un vote passé son terme,
    parce que l'étape du jour manque ; garder la phrase après le PV transmis ; retirer toute la ligne de
    l'avertissement ; joindre le litige à la réponse.
- **Preuves** : `mon_vote_est_le_mien`, `mes_votes_finissent_au_terme`, `litige_qui_retient_jamais_nomme`,
  `phrase_absente_apres_le_pv`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61).

### 4.31 : Garder l'effacement des votes après une restauration
- **En tant que** personne qui tient le serveur, **je veux** que les votes effacés le restent, **afin de** rouvrir
  sans rien faire revenir.
- **Exigences** : FR-023, FR-045, FR-050, SEC-007, SEC-015, SEC-023, SEC-024
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 4.23, 4.33, 4.34, 1.17
- **Couches** : application, adapter, commande · **Taille** : L
- **Écran** : aucun, une commande sur le serveur.
- **Critère** : Étant donné une sauvegarde du 1er août 2027 restaurée le 20, et des votes effacés le 13, quand
  l'exploitant rejoue le journal, alors ils sont effacés avant la réouverture.
- **Tests** :
  - `@happy` : journal rejoué : « PV transmis », « votes notés effacés », « votes notés retenus » et « votes notés
    plus retenus », un test chacun.
  - `@negative` : ligne manquante au journal (cas 4) : la réouverture est refusée, et la marque reste.
  - `@edge` : PV transmis depuis la sauvegarde : la date de transmission suit le journal, même si le PV est à
    transmettre de nouveau : sauvegarde du 1er août 2027, PV transmis le 5, restauration le 10, PV transmis de
    nouveau le 20 : effacés le 13 ; litige que la sauvegarde ne connaît pas : les votes sont gardés deux mois après
    la réouverture, l'assemblée est dans la liste, et un litige inscrit de nouveau dans ce délai compte à la date de
    la ligne ; plusieurs lignes « retenus » et « plus retenus » : la dernière vaut, même si la sauvegarde montre
    autre chose ; litige du 1er août 2027, remplacé le 1er septembre sans viser l'assemblée, sauvegarde restaurée le
    10 qui le montre en cours, remplacement refait le 12 : effacés le 2 octobre ; remplacé de nouveau le 20
    septembre par un litige qui la vise, restauré le 25 : gardés ; fin inscrite le 10 janvier 2028, litige remplacé
    le 20, restauré le 25 : gardés jusqu'au 10 février compris ; un test chacun, sauvegarde d'avant ses lignes, le
    même dernier jour qu'avant la panne : fin ou jugement corrigé, jugement déposé après une fin sans jugement,
    recours dont le litige cité est remplacé et ne vise plus l'assemblée, nouvelle fin après une fin annulée, bon
    litige d'un jugement corrigé ; un test chacun, gardés deux mois, puis selon le litige inscrit de nouveau : fin
    annulée, recours dont le litige cité vise l'assemblée pour la première fois, litige cité à tort par un jugement
    corrigé ; jugement tardif perdu avec la machine, puis refait : il compte à sa nouvelle inscription, le mois peut
    être plus long, jamais plus court ; journal rejoué deux fois, même état.
  - `@security` : les votes gardés deux mois ne s'ouvrent à personne de plus ; une ligne porte l'assemblée et le
    moment, ni vote, ni nom, ni litige ; un geste écrit une ligne au plus par assemblée : jugement corrigé dont le
    mauvais et le bon litige visent la même assemblée, aucune ligne si le bon était en cours, une ligne « retenus »
    s'il était déjà fini ; aucune ligne pour une fin ou un jugement corrigé sur le même litige, pour un litige déjà
    fini et remplacé, tant qu'un autre litige retient, ni après l'effacement ; geste en échec : aucune ligne ; aucun
    vote effacé n'est lisible avant que le serveur se dise « prêt ». Défauts à remettre : rouvrir avant l'étape du
    jour ; effacer quand même ce qu'un litige inconnu retient ; compter la transmission depuis le nouveau dépôt ;
    écrire le numéro de rôle au journal ; croire la sauvegarde ; s'arrêter à la première ligne ; compter depuis le
    geste refait ; écrire une ligne pour une fin corrigée ; oublier « retenus » ou « plus retenus » dans un autre
    cas ; écrire une ligne par litige, « plus retenus » en dernier.
- **Preuves** : `votes_effaces_apres_restauration`, `transmission_datee_par_le_journal`,
  `votes_retenus_apres_restauration`, `journal_des_votes_sans_nom`
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL (questions 19 et 61) : [ADR
  0071](../../adr/0071-livraison-a-sluis.md), onzième à quatorzième amendements. Un jugement qui attend un accord
  n'écrit aucune ligne « votes notés plus retenus » : elle s'écrit à l'accord, 4.38.

### 4.36 : Suivre un recours
- **En tant que** copropriétaire, **je veux** suivre un procès d'un recours à l'autre, **afin de** savoir ce que
  devient la demande de départ.
- **Exigences** : FR-026, FR-027, SEC-001, SEC-002, SEC-009, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/litiges`, `POST /acps/{acp}/jugements` et `GET
  /acps/{acp}/litiges`
- **Après** : 4.25, 4.26
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : recours, avec le litige d'avant, facultatif ; celui-ci choisi, le rôle est repris
  et ne se demande plus ; sur le recours, un lien vers le litige d'avant ; refus d'un autre rôle, qui dit de
  corriger d'abord le premier litige.
- **Critère** : Étant donné Nadia qui a attaqué l'ACP et gagné, quand l'ACP fait appel et que Bruno inscrit ce
  recours en citant le premier litige, alors le recours dit toujours que l'autre partie a fait la demande de départ.
- **Tests** :
  - `@happy` : recours sans rôle, puis avec le même rôle : inscrit deux fois, avec le rôle du litige d'avant ; appel
    de l'ACP rejeté, la demande de départ reste « fondée » : le recours se lit « fondée ».
  - `@negative` : recours avec un autre rôle, un test pour chacun des deux (cas 4, `regle_non_respectee`, exemple
    « role_different » du contrat) ; litige d'avant déjà remplacé (cas 4, `etat_change`) ; litige corrigé qui cite,
    comme litige d'avant, celui qu'il corrige, puis un recours qui en vient (cas 4, `champ_invalide`) ; recours
    inscrit par Nadia, copropriétaire (cas 1, `titre_insuffisant`) : à chaque fois, c'est refusé, aucun litige ne
    naît et rien n'est annoncé.
  - `@edge` : appel, opposition et cassation, un test chacun ; Nadia gagne, le pourvoi « ne change rien à la demande
    de départ », puis un troisième litige, qui cite ce pourvoi, dit « non fondée » : « fondée » tient jusqu'à ce
    jugement, « non fondée » ensuite, pour les frais des trois, et chacun se lit toujours avec son propre jugement ;
    décision cassée : la quatrième réponse, et l'issue d'avant tient jusqu'au nouveau jugement ; recours
    irrecevable : de même ; appel en cours, ou terminé par un désistement : l'issue d'avant tient ; appel qui ne
    cite pas le litige d'avant : son rôle se demande, il s'inscrit sans avertissement pour cela, et chacun garde son
    issue ; rôle du premier litige corrigé, alors qu'un recours le cite, puis un recours de ce recours : tous deux
    ont le nouveau rôle.
  - `@security` : litige d'avant inconnu, puis d'une autre ACP, chacun avec un rôle juste, puis faux : quatre fois
    le même 404 `introuvable`, mot pour mot, et rien n'est écrit ; quatrième réponse sur un litige sans litige
    d'avant, puis sur un recours dont le litige d'avant est déjà jugé : la même réponse à l'acte, et la même
    lecture, « terminé, sans issue » ; Sofia l'inscrit avec le seul numéro de rôle, sans que l'issue d'avant lui
    soit demandée ni rendue ; recours remplacé avec un code ancien et un autre rôle : `code_recent_requis`, puis,
    avec un code récent, « role_different » ; le même par le syndic partie adverse : « syndic_partie_adverse » ;
    rôle du premier litige corrigé et recours inscrit ensemble, à deux connexions, un test par ordre ; correction
    d'abord : le recours reçoit `etat_change`, et aucun recours ne naît ; recours d'abord : il est inscrit, puis il
    a le rôle corrigé. Défauts à remettre : croire le rôle envoyé ; comparer le rôle avant le droit de lire ; le
    comparer avant l'âge du code ; recopier le rôle sur le recours ; compter la quatrième réponse comme une issue ;
    s'arrêter à deux litiges ; rendre l'issue d'avant sur le recours ; lire le litige d'avant avant le verrou.
- **Preuves** : `recours_garde_le_role`, `issue_qui_tient_dans_la_suite`, `sans_changement_meme_lecture`,
  `refus_d_un_litige_dans_l_ordre` (part du rôle)
- **Note** : décidé par délégation du PO. À part de 4.26, déjà pleine. Que la dernière issue vaille pour toute la
  suite des recours est à confirmer par un juriste. Le rôle se lit du premier litige de la suite, il ne se recopie
  pas ([ADR 0068](../../adr/0068-contrat-d-api-materialise.md), vingt-huitième amendement). Les parts sont en 5.30,
  et en 6.44 si l'exercice est clos. Les votes qu'un recours retient sont en 4.28 et 4.33. Inscrire un recours ne
  demande aucun accord, même au syndic partie adverse. Son jugement en demande un : 4.37.

### 4.37 : Faire attendre le jugement d'un syndic partie au procès
- **En tant que** copropriétaire, **je veux** que le jugement inscrit par un syndic partie au procès attende, **afin
  que** personne ne change seul sa propre part.
- **Exigences** : FR-026, FR-027, FR-046, SEC-001, SEC-002, SEC-009, SEC-014
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `GET /acps/{acp}/litiges` et `GET
  /acps/{acp}/annonces`
- **Après** : 4.25, 4.26, 4.28, 4.36, 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : pour qui inscrit, « à confirmer » ; pour les lecteurs du litige, « Un jugement
  attend l'accord d'un administrateur. » `/acp/:id` : l'annonce au bout de deux jours, en tête jusqu'à l'accord.
- **Critère** : Étant donné Bruno, syndic, qui a attaqué l'ACP, quand il inscrit le 10 mars 2028 le jugement qui lui
  donne raison, alors le jugement attend, le litige reste en cours, et rien d'autre ne change.
- **Tests** :
  - `@happy` : jugement « fondée » inscrit par Bruno : la réponse est « a_confirmer » (exemple
    « syndic_partie_adverse » de la route `jugements`), et le litige dit qu'un jugement attend (exemple
    « en_attente » de la route `litiges`) ; le 12 mars, l'ACP est prévenue : « Un jugement inscrit par le syndic
    attend l'accord d'un administrateur depuis deux jours. D'ici là, il ne change rien. » (exemple
    « jugement_a_confirmer » de la route `annonces`).
  - `@negative` : jugement inscrit par Bruno sans pièce (cas 4, `champ_invalide`) ; jugement sur un litige inconnu
    (cas 4) ; jugement inscrit par Nadia, copropriétaire (cas 1) : à chaque fois, c'est refusé, rien n'attend et
    rien n'est annoncé.
  - `@edge` : les quatre réponses, un test chacune : elles attendent ; jugement qui annule la toiture, attaquée par
    ce litige, et ne cite que la décision : il attend, la toiture reste en vigueur le 23 mars et aucune annulation
    n'est annoncée ; jugement corrigé par Bruno : le premier garde son effet ; le 11 mars, aucune annonce, le 20,
    toujours une seule ; Bruno inscrit de nouveau : le second remplace celui qui attend ; Sofia, qui n'est pas
    partie adverse, inscrit le jugement du même litige : il vaut tout de suite, et il n'y a plus rien à confirmer ;
    recours, puis désistement, inscrits par Bruno : aucun accord ; désistement pendant l'attente : il vaut ce
    jour-là ; jugement sur un litige où Bruno n'est pas partie adverse : aucun accord ; Bruno n'est plus syndic : le
    jugement attend toujours.
  - `@security` : part, écriture corrective, décision, fin du litige et votes retenus, un test chacun : rien ne
    change tant que le jugement attend ; la partie adverse se lit en base, jamais dans la demande, et la règle vaut
    sous tout titre de Bruno, et pour la personne qui représente une société citée ; Lin lit qu'un jugement attend,
    sans l'issue, la pièce, l'effet dit sur la décision, ni qui l'a inscrit ; l'annonce et son courriel ne donnent
    ni l'issue, ni un nom ; le dossier de vente n'en dit rien (rejoué en 6.4) ; écriture du jugement en échec : rien
    n'attend et rien ne s'annonce. Défauts à remettre : donner effet dès l'inscription ; n'écarter que la réponse
    « fondée » ; oublier le jugement qui ne cite que la décision ; ne regarder que le titre de syndic ; oublier la
    société représentée ; faire perdre son effet au jugement à corriger ; rendre l'issue ou la pièce aux lecteurs du
    litige ; retenir aussi le jugement inscrit par une autre personne.
- **Preuves** : `jugement_du_syndic_partie_attend`, `rien_ne_change_en_attente`, `attente_dite_sans_l_issue`
- **Note** : décidé par le PO le 2026-12-28 : ce jugement n'a d'effet qu'après l'accord d'un administrateur (C15).
  Le détail est décidé par délégation du PO. À part de 4.26 et de 4.36, déjà pleines. L'accord est en 4.38. Les
  parts se prouvent en 5.28, l'exercice clos en 6.39.

### 4.38 : Donner l'accord à un jugement
- **En tant qu'**administratrice, **je veux** lire le jugement inscrit par un syndic partie au procès avant de le
  confirmer, **afin qu'**une autre personne l'ait regardé.
- **Exigences** : FR-026, FR-027, FR-023, SEC-001, SEC-002, SEC-003, SEC-009, SEC-014, SEC-023
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `GET /acps/{acp}` et `GET
  /acps/{acp}/pieces/{piece}`
- **Après** : 4.37, 4.28, 1.44
- **Couches** : toutes · **Taille** : M
- **Écran** : `/administration` : jugements à confirmer, avec « inscrit par un syndic partie au procès » ; numéro de
  rôle, jour, texte, qui a fait la demande de départ, issue, décision visée et effet dit sur elle ; pièce à ouvrir
  avant de confirmer ; refus, et ce qu'il faut faire.
- **Critère** : Étant donné le jugement du 1er mars 2028 qui annule la toiture, inscrit le 10 par Bruno, partie
  adverse, quand Rosa ouvre sa pièce et le confirme le 24, alors la décision est annulée et annoncée le 24, avec le
  1er mars comme jour du jugement.
- **Tests** :
  - `@happy` : Rosa voit le jugement dans la liste à confirmer, ouvre la pièce, confirme : le litige est terminé,
    avec son issue, et l'annonce d'attente quitte la tête ; de même pour la quatrième réponse : « terminé, sans
    issue ».
  - `@negative` : confirmé par Bruno, aussi administrateur (cas 5, exemple « accord_d_un_autre_administrateur » du
    contrat) ; confirmé par Rosa sans avoir ouvert la pièce (cas 5, exemple « jugement_pas_lu ») ; confirmé une
    seconde fois (cas 4, `etat_change`, exemple « accord_a_relire ») ; confirmé par Nadia, copropriétaire (cas 1) :
    à chaque fois, c'est refusé, ni le litige, ni la décision ne changent, et rien n'est annoncé.
  - `@edge` : code de seize minutes : accepté, aucun code récent n'est demandé ; Bruno inscrit de nouveau avec une
    autre pièce, puis avec une autre issue, après la lecture de Rosa, un test chacun : rien ne se confirme, et elle
    relit ; désistement inscrit pendant l'attente, puis accord : le jugement le remplace, et les deux se lisent ;
    Bruno n'est plus syndic : l'accord vaut encore ; Rosa ne confirme pas : rien ne change ; litige contre la
    toiture inscrit le 1er août 2027, PV transmis le 2 avril, jugement inscrit par Bruno le 10 janvier 2028 et
    confirmé le 24 : votes gardés jusqu'au 24 février compris, effacés le 25 ; pas confirmé le 11 février : ils
    restent ; deux accords ensemble, à deux connexions : un seul passe ; accord et nouvelle inscription ensemble, un
    test par ordre : l'accord d'abord, il vaut, l'inscription d'abord, l'accord reçoit `etat_change`.
  - `@security` : administratrice qui a inscrit le jugement, partie adverse, puis cotitulaire d'un lot de la
    personne que le litige cite : trois fois « Un autre administrateur doit donner cet accord. », mot pour mot, sans
    dire pourquoi, et ni la liste, ni la pièce ne s'ouvrent à elles ; Rosa ne lit ni autre pièce, ni autre jugement,
    ni charge, ni montant, ni part, ni correspondance d'avocat ; la première confirmation faite, la pièce répond
    404, comme une pièce inconnue ; chaque lecture laisse sa trace, et si elle ne s'écrit pas, la pièce ne s'ouvre
    pas ; la lecture se cherche dans la trace, pour cette personne, cette pièce et ce jugement : lecture d'une autre
    administratrice, puis lecture d'avant une nouvelle inscription, refusées ; les refus se jugent dans l'ordre :
    jugement inconnu, autre administrateur, état changé, pas lu ; accès de Rosa fermé et accord ensemble, dans les
    deux ordres : la fermeture d'abord, 401 `non_connecte` et rien n'est écrit (règle commune : 1.29). Défauts à
    remettre : croire la demande qui dit « lu » ; ne pas comparer la personne qui a lu ; dire la raison du refus ;
    compter le mois depuis l'inscription ; ouvrir tout le litige ; laisser la pièce ouverte après l'accord ;
    confirmer ce qui a changé depuis la lecture ; annoncer le jour de l'accord comme jour du jugement ; oublier le
    cotitulaire.
- **Preuves** : `accord_par_une_autre_personne`, `accord_refuse_sans_lecture_tracee`,
  `accord_relu_apres_un_changement`, `jugement_compte_au_jour_de_l_accord`, `accord_n_ouvre_que_ce_jugement`
- **Note** : décidé par le PO le 2026-12-28 : l'accord est donné par un administrateur qui lit le jugement (C15,
  S1). Le détail est décidé par délégation du PO. Le mois de plus est à confirmer par l'ASBL (questions 19 et 61).
  La liste des gestes à code récent ne change pas (FR-003). S'il n'y a pas d'autre administrateur, il s'ajoute par
  la commande du serveur (1.15). Après une restauration, un accord perdu se redonne, et la pièce se relit si le
  jugement a été inscrit de nouveau ([ADR 0071](../../adr/0071-livraison-a-sluis.md), quinzième amendement).
