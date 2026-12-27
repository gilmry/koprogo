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
  - `@negative` : point sans nature ; point sans texte : à chaque fois, c'est refusé et l'ordre du jour ne change
    pas.
  - `@edge` : chaque nature de la liste fermée donne sa majorité ; deux budgets annexés, l'ordinaire et
    l'extraordinaire, chacun a son point ; l'évaluation des contrats est un point d'information, sans majorité, et
    l'écran dit qu'il ne se vote pas ; période du ROI proche sans assemblée, le syndic est prévenu.
  - `@security` : une majorité envoyée par l'écran est refusée ; Karim ne compose rien ; un point nommé `=1+1`, puis
    un point avec une balise, s'affichent tels quels. Défauts à remettre : ignorer le champ inconnu ; afficher
    l'intitulé sans l'échapper.
- **Note** : `convocation`, `president` et `secretaire` se lisent dans l'assemblée une fois écrits par 4.4 et 4.5.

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
  - `@negative` : proposition sans texte : c'est refusé et rien n'est inscrit.
  - `@edge` : reçue exactement trois semaines avant la période, elle est à l'ordre du jour ; reçue un jour plus
    tard, elle passe à l'assemblée suivante, et la réponse dit la date limite (exemple « assemblee_suivante » du
    contrat).
  - `@security` : Nadia, qui n'est pas au conseil, ne propose pas en son nom ; ni le commissaire, ni un délégué ne
    proposent. Défaut à remettre : croire le « au nom du conseil » envoyé par l'écran, sans regarder le titre.

### 4.3 : Demander une assemblée
- **En tant que** copropriétaire, **je veux** demander une assemblée avec d'autres, **afin de** ne pas dépendre
  du syndic.
- **Exigences** : FR-025, FR-004, SEC-002, SEC-003, SEC-014, SEC-020
- **Points d'API** : `POST /acps/{acp}/requetes`
- **Après** : 4.9, 2.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id` et `/acp/:id/assemblees/:id` : choisir les cosignataires dans la liste des participants ;
  quotités réunies et ce qui manque ; échéance de trente jours chez Bruno ; jour où l'on peut convoquer, chez les
  signataires.
- **Critère** : Étant donné la requête de Nadia et Paul, 320 quotités, restée trente jours sans convocation, alors Nadia
  convoque sur ses points et sur eux seuls, tient la séance et dépose le PV.
- **Tests** :
  - `@happy` : requête signée déposée par Nadia, avec la date où le syndic a reçu le recommandé, puis convocation par
    le syndic.
  - `@negative` : 160 quotités seulement (`regle_non_respectee`, exemple « quotites_insuffisantes » du contrat) ;
    requête sans sa pièce signée : à chaque fois, c'est refusé et aucune requête n'est inscrite.
  - `@edge` : aux Bornes, L1 et L2 à 200 juste, recevable, puis L1 à 199, refusée ; trentième jour, Nadia ne
    convoque pas encore, trente et unième, Nadia convoque ; titre voté à cette assemblée et préparé pour
    confirmation : Sofia a déposé la requête, Rosa le confirme ; recommandé reçu par Bruno le 1er avril, requête
    déposée le 5 : les trente jours courent depuis le 1er ; liste des participants déjà demandée pour cette requête,
    elle n'est pas demandée une seconde fois.
  - `@security` : une personne qui n'a pas signé ne dépose pas la requête et ne convoque pas ; un point ajouté à la
    requête est refusé ; la requête nomme Claire comme syndic, avec son adresse et son courriel : Paul et Bruno
    relisent la requête et l'assemblée sans eux ; Nadia ne lit pas les noms à convoquer, mais demande la liste des
    participants ; le PV transmis, ce droit s'éteint ; Sofia, qui a déposé la requête, ne confirme pas ce titre
    (`titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne » du contrat) ; cosignataire inconnu et
    cosignataire d'une autre ACP reçoivent le même refus (`regle_non_respectee`, exemple « cosignataire_refuse ») ;
    Bruno lit son échéance, les signataires le jour où ils peuvent convoquer, et Lin ni l'une ni l'autre. Défauts à
    remettre : laisser convoquer tout copropriétaire dès le trente et unième jour ; rendre le point tel qu'il a été
    envoyé ; ne pas garder qui a déposé la requête ; dire laquelle des deux raisons ; rendre ces dates à tout
    copropriétaire.
- **Note** : que la personne qui a signé dépose elle-même la requête est validé par le PO. La preuve du cinquième par
  la requête signée est à confirmer par un juriste.

### 4.15 : Donner ou retirer son accord au courriel
- **En tant que** copropriétaire, **je veux** dire si l'on peut me convoquer par courriel, **afin de** choisir et de
  changer d'avis.
- **Exigences** : FR-021, FR-004, SEC-001, SEC-005, SEC-007
- **Points d'API** : `PUT /acps/{acp}/accord-courriel`
- **Après** : 3.5, 1.14
- **Couches** : toutes · **Taille** : M
- **Écran** : `/moi` : accord au courriel, par ACP, sa pièce, le jour ; retrait ; accord sans pièce, refusé.
- **Critère** : Étant donné Nadia, sans accord, quand elle dépose son accord écrit, alors il est inscrit avec le
  jour et son nom, et il vaut pour les convocations suivantes de cette ACP.
- **Tests** :
  - `@happy` : accord déposé avec sa pièce, puis retiré sans pièce ; le jour et l'auteur de chaque choix restent
    lisibles par Nadia.
  - `@negative` : accord sans pièce (`regle_non_respectee`, exemple « accord_ecrit_absent » du contrat) ; accord
    sans dire oui ou non (`champ_invalide`, exemple « accepte_absent ») : à chaque fois, c'est refusé et l'accord
    d'avant ne change pas.
  - `@edge` : refus déposé sans avoir jamais accepté, accepté sans pièce ; accord donné aux Tilleuls, rien ne change
    au Parc ; retrait, puis nouvel accord avec une nouvelle pièce, le dernier choix vaut ; courriel à confirmer,
    l'accord s'inscrit et l'écran dit que la convocation part en recommandé d'ici là.
  - `@security` : personne ne dépose ni ne retire l'accord d'une autre, pas même Bruno ; Omar ne lit pas l'accord de
    Nadia ; accord donné et accès de Nadia fermé, à deux connexions : la fermeture d'abord, 401 `non_connecte` et
    rien n'est écrit, l'accord d'abord, il s'inscrit, puis prend fin avec l'accès. Défauts à remettre : accepter une
    personne envoyée par l'écran ; remplacer l'ancien choix au lieu d'en ajouter un ; se fier à la session lue avant
    les verrous.
- **Note** : décidé par délégation du PO. Que l'accord se retire sans écrit est à confirmer par un juriste.

### 4.4 : Convoquer
- **En tant que** syndic, **je veux** convoquer dans les formes, **afin que** l'assemblée soit valable.
- **Exigences** : FR-021, FR-046, FR-050, SEC-009, SEC-015, SEC-018
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/convocation`
- **Après** : 4.1, 4.15, 1.14
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : aperçu avec le canal de chacun, envoi, ce qui est à poster ; délai trop
  court ; urgence et son motif ; courriel refusé ; assemblée prévue après la fin du mandat, dit à Bruno.
- **Critère** : Étant donné Nadia, qui a déposé son accord au courriel, et Omar non, quand Bruno demande l'aperçu, alors
  il lit la convocation et le canal de chaque personne, et rien ne part. Quand il l'envoie, Nadia a son courriel et le
  recommandé d'Omar est prêt à poster.
- **Tests** :
  - `@happy` : aperçu, puis envoi vingt jours avant ; affiche pour les occupants prête, avec la date ; la convocation
    dit si l'on participe à distance et reste lisible par chacun, avec sa date d'envoi.
  - `@negative` : quatorze jours avant, sans urgence : le refus dit qu'il en faut quinze ; délai trop court avec une
    urgence, mais sans son motif ; point ajouté après l'envoi ; convocation par Bruno, son mandat échu
    (`titre_insuffisant`, exemple « mandat_echu » du contrat) : à chaque fois, c'est refusé, et ni la convocation,
    ni l'ordre du jour ne changent.
  - `@edge` : exactement quinze jours, accepté ; assemblée prévue après le dernier jour du mandat : l'aperçu le dit
    (exemple « apres_le_mandat »), sans bloquer, et ce n'est pas un avertissement ; urgence motivée, un délai plus
    court est accepté et le motif est dans la convocation ; courriel refusé par le serveur, le document papier est
    proposé ; lot en indivision, son mandataire est convoqué ; courriel à confirmer, ou confirmé sans accord déposé,
    la convocation part en recommandé ; accord déposé, la suivante part par courriel ; accord retiré après l'envoi,
    la convocation partie reste valable ; délai respecté, aucun motif n'est demandé ; accès de Nadia fermé puis
    rouvert avec un nouveau courriel confirmé, elle est convoquée en recommandé dans chacune de ses ACP, jusqu'à un
    nouvel accord dans chacune ; point ajouté et convocation, à deux connexions, dans les deux ordres : la
    convocation d'abord, le point est refusé, le point d'abord, elle le porte.
  - `@security` : Karim ne convoque pas ; après un retrait de son second facteur, Bruno ne convoque pas avec son
    seul mot de passe, puis convoque une fois le nouveau préparé ; aucune adresse d'une autre personne n'est
    visible. Défauts à remettre : rendre l'adresse dans la liste des destinataires de l'aperçu ; traiter « pas de
    second facteur » comme « second facteur passé » ; garder l'accord après une fermeture, ou ne le finir que dans
    la première ACP ; tenir un courriel confirmé pour un accord ; lire l'ordre du jour, ou l'état de l'assemblée,
    avant le verrou.
- **Preuves** : `convocation_quinze_jours` ; mutant M-R-G1-1.
- **Note** : convoquer et ajouter un point prennent le verrou de l'ACP. La convocation ne relit pas la session de
  qui agit : elle n'ouvre qu'une lecture bornée, ou à qui a déjà un titre, et ne détruit rien. Donner ou retirer son
  accord est en 4.15. Les noms à convoquer, lus par qui convoque sans syndic, se prouvent en 6.2, et l'adresse pour
  un recommandé en 6.29.

### 4.5 : Ouvrir la séance
- **En tant que** secrétaire de séance, **je veux** que présents et procurations soient notés, **afin de** savoir
  si l'assemblée peut délibérer.
- **Exigences** : FR-022, SEC-002, SEC-003, SEC-010, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/ouverture`
- **Après** : 4.4, 2.3, 2.5, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : présences, procurations, quorum en têtes et en quotités ; quorum manqué et
  première date possible ; avertissement avant de l'inscrire ; procuration refusée.
- **Critère** : Étant donné Bruno, Lin et Nadia seuls, avec 540 quotités mais trois têtes sur six, alors le
  quorum est manqué, la phrase le dit avec ces nombres, et le produit donne la première date possible.
- **Tests** :
  - `@happy` : Bruno, Nadia, Paul et Omar, quatre sur six et 660 quotités, atteint ; Le Parc, le promoteur seul avec 800
    quotités, atteint par trois quarts ; président copropriétaire et secrétaire gardés.
  - `@negative` : président qui n'est pas copropriétaire ; quatrième procuration au-delà de 10 % des voix ; le
    syndic reçoit une procuration : à chaque fois, c'est refusé et la séance n'est pas ouverte.
  - `@edge` : exactement la moitié des têtes, avec 540 quotités, manqué ; aux Bornes, exactement 750 quotités et
    quatre têtes sur onze, manqué, car il en faut plus des trois quarts ; après un acte modificatif, les quotités
    sont celles du jour de la séance ; mandataire du lot C2 changé après la convocation, le nouveau est noté présent
    et la convocation reste valable ; procuration notariée durable, elle vaut encore à l'assemblée suivante ;
    mandataire d'un absent sans compte, son nom suffit ; lot suspendu, compté dans le quorum ; ce lot, ou une
    indivision, change le quorum : l'avertissement se rend (`avertissement_a_lire`, exemple « quorum » du contrat),
    puis la séance s'ouvre avec sa trace, et s'il n'y change rien, aucun ; procuration durable à une personne
    effacée avant l'ouverture : elle ne compte pas au quorum, et le mandant en donne une autre, acceptée.
  - `@security` : une personne d'une autre ACP citée parmi les présents est refusée comme une personne inconnue ; un
    quorum envoyé par l'écran est refusé ; la personne qui ouvre la séance est gardée avec elle : 4.9 s'en sert ;
    procuration, puis présence notée, pour une fiche effacée : c'est refusé, « fiche_effacee », et rien ne change.
    Défauts à remettre : chercher la personne citée sans regarder l'ACP ; garder le titre employé sans la personne ;
    ne regarder la fiche qu'au dépôt de la procuration ; ne la regarder qu'au vote.
- **Preuves** : `moitie_des_tetes_ne_suffit_pas`, `moitie_des_quotites_suffit`, `trois_quarts_exactement_manque`,
  `tetes_et_quotites_ensemble`, `quatrieme_procuration_au_dela_de_dix_pour_cent`, `dix_pour_cent_exactement_permis`,
  `syndic_sans_procuration` ; mutants M-R-G5-1, M-R-G5-2, M-R-G5-3, M-R-G5-4, M-R-G8-1, M-R-G8-2, M-R-G8-3.
- **Note** : le lot suspendu compté dans le quorum est à confirmer par un juriste.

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
  - `@negative` : arrivée d'une personne déjà là ; départ d'une personne absente ; mouvement après le PV signé : à
    chaque fois, c'est refusé et les présences ne changent pas.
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
- **Après** : 4.5, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : vote par point ; « Mettre les lignes encore vides à : Pour, Contre,
  S'abstient », trois boutons de même poids, aucun choisi d'avance ; voix comptées, adopté ou refusé avec le
  calcul ; « Blanc ou nul », ligne par ligne ; avertissement avant d'inscrire le résultat ; lot suspendu ; Bruno
  écarté de son propre contrat ; vote corrigé.
- **Critère** : Étant donné la toiture, Bruno, Nadia et Paul pour, 510 voix, et Omar contre, 150, alors elle est
  adoptée, car deux tiers de 660 font 440.
- **Tests** :
  - `@happy` : majorité absolue, deux tiers, puis quatre cinquièmes aux Bornes, 800 contre 200.
  - `@negative` : point absent de l'ordre du jour ; point d'information ; vote d'un lot suspendu ; vote d'une
    personne absente : à chaque fois, c'est refusé et aucune voix n'est notée.
  - `@edge` : aux Bornes, égalité à 241, refusée ; 440 contre 220, adopté ; 439 contre 221, refusé ; abstentions
    ignorées ; aucune voix émise, refusé ; bulletin « Blanc ou nul », noté à part et hors du calcul, comme une
    abstention, et le résultat est le même ; deux tiers exactement, ou le plafonnement décide seul (4.8) :
    l'avertissement se rend (exemple « resultat_du_vote »), puis le résultat s'inscrit avec sa trace ; Omar noté
    contre, puis les lignes vides mises à pour : Omar reste contre, et un lot suspendu reste vide ; envoi rejoué
    après une coupure, un seul vote ; même envoi avec d'autres votes, refusé (`etat_change`, exemple
    « cle_deja_servie » du contrat) ; vote corrigé avant le PV signé, la trace reste ; désignation du mandataire de
    C2 finie, le lot resté partagé est suspendu ; C2 à un seul titulaire, sans droit partagé, il vote sans
    désignation.
  - `@security` : une majorité envoyée avec le vote est refusée ; Bruno ne vote pas sur son contrat de syndic ; un
    lot ne vote pas deux fois ; seule la personne qui tient la séance relit les bulletins et le nom des votants,
    jusqu'au PV transmis, ni Nadia, ni Paul au titre du conseil, ni Sofia en dépannage ; avant le PV transmis, le
    résultat d'un point se lit comme les présences, par les mêmes personnes ; la personne qui note chaque vote est
    gardée avec lui, même si le vote est corrigé ensuite ; une fois sa désignation finie, l'ancien mandataire de C2
    ne vote plus pour ce lot ; procuration durable à une personne effacée entre l'ouverture et un vote : aucune voix
    par elle, et le quorum reste acquis ; pendant la recherche d'un effacement (3.13), un vote est demandé : aucune
    ligne. Défauts à remettre : citer dans un vote une personne d'une autre ACP et lire son nom en retour ; rendre
    les bulletins en dépannage ; les rendre au conseil ; rendre le résultat à tout copropriétaire avant le PV
    transmis ; remplacer l'auteur d'un vote par celui de sa correction ; laisser voter l'ancien mandataire ;
    suspendre aussi le lot d'un seul titulaire ; ne regarder la fiche qu'à l'ouverture ; ouvrir les votes à la
    portée de cette recherche.
- **Preuves** : `resultat_vient_des_bulletins`, `depannage_sans_bulletins`, `correction_laisse_une_trace`,
  `lot_sans_mandataire_suspendu`, `egalite_refusee`, `deux_tiers_exactement_adoptes`, `deux_tiers_sans_arrondi`,
  `abstention_hors_du_calcul`, `prestataire_ecarte_de_sa_mission` ; mutants M-SEC-010-2, M-SEC-023-2, M-SEC-023-4,
  M-R-B3-1, M-R-G9-1, M-R-G9-2, M-R-G9-3, M-R-G10-1, M-R-G11-1.
- **Note** : deux tiers exactement suffisent, à confirmer par un juriste. Noter à part le blanc ou nul est décidé
  par délégation du PO. La désignation finie vient ici de données d'essai : sa fin se prouve en 6.30. Un vote et un
  mouvement envoyés ensemble sont en 4.6, un vote corrigé et le PV signé en 4.9.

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
  - `@happy` : plafonnement ; vote réservé aux lots qui paient l'ascenseur, les garages n'y votent pas ; unanimité des
    1 000 voix des Tilleuls.
  - `@negative` : unanimité des seuls présents pour changer les quotités : l'adoption est refusée et les quotités ne
    changent pas.
  - `@edge` : promoteur seul présent, zéro voix, rien n'est adopté, et l'avertissement de 4.7 se rend ; après un
    départ, le plafond du vote suivant se calcule avec ceux qui restent.
  - `@security` : le plafond s'applique aussi aux voix reçues par procuration ; avant le PV transmis, `exclus` et
    `plafonnes` se lisent comme les présences, par les mêmes personnes. Défauts à remettre : plafonner avant
    d'ajouter les procurations ; rendre les voix plafonnées à tout copropriétaire.
- **Preuves** : `plafond_apres_les_procurations`, `plafond_compte_les_autres_seuls`, `vote_reserve_a_qui_paie`,
  `unanimite_absents_compris` ; mutants M-R-G7-1, M-R-G7-2, M-R-G7-bis-1, M-R-G16-1.

### 4.9 : Rédiger et transmettre le PV
- **En tant que** syndic, **je veux** un PV tiré des votes, **afin qu'**il soit exact.
- **Exigences** : FR-024, FR-004, FR-046, SEC-007, SEC-009, SEC-014, SEC-020, SEC-022, SEC-023, SEC-029
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal`, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.7, 4.14, 1.23, 1.35, 1.36
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/assemblees/:id` : PV à relire, à imprimer, à signer, transmis et quel jour ; retard ; PV
  périmé par une correction, à rédiger de nouveau ; mon vote ; à remettre sur papier. `/titres` : titre à confirmer,
  refusé à qui l'a préparé.
- **Critère** : Quand le PV signé est déposé, alors les décisions entrent au registre et partent à tous, et les bulletins
  se ferment : chacun lit les totaux, les noms des votes contre et des abstentions, et son seul vote.
- **Tests** :
  - `@happy` : votes relus par Bruno, PV complet, imprimé avec l'empreinte de la chaîne, signé, transmis ; Nadia relit
    son vote « pour » ; Bruno et Paul voient qu'il faut remettre le PV à Omar sur papier, sans son adresse.
  - `@negative` : signature sans la pièce signée ; PV signé déposé avant d'avoir été rédigé ; signature d'un texte
    qu'une correction a périmé (`etat_change`, exemple « pv_perime » du contrat) ; correction d'une présence ou d'un
    vote après le dépôt ; second titre pour une nomination déjà inscrite (exemple « titre_deja_inscrit » de la route
    `titres`) : à chaque fois, c'est refusé et le PV reste comme il était.
  - `@edge` : la signature nomme le document signé : après deux corrections, seul le dernier texte se signe ; vote
    blanc ou nul, le PV ne nomme personne ; mandat voté pour plus de trois ans, l'avertissement se rend à la
    signature (exemple « titre_de_syndic » de la route `signature`) ; PV resté sans dépôt au départ de Bruno : une
    administratrice le dépose, une autre inscrit Claire, puis Claire dépose le PV dans l'assemblée, sans second
    titre ; trentième jour, aucune alerte, trente et unième, le retard est signalé ; copropriétaire parti avant la
    fin, le PV se dépose sans sa signature ; Nadia relit le vote donné par son mandataire ; une nomination votée
    prépare le titre, que Sofia confirme en lisant ce seul PV ; Sofia a déposé le PV, Rosa confirme le titre ; nom
    d'Omar corrigé après la signature (1.22), le PV garde le nom d'alors ; PV rédigé de nouveau, avec une autre
    personne élue, pendant que la signature attend une fiche : 409 `etat_change`, et rien n'est signé ; présence
    corrigée, puis vote corrigé, un test chacun, et PV signé, à deux connexions, dans les deux ordres : la signature
    d'abord, la correction est refusée, la correction d'abord, la signature est refusée (409 `etat_change`) et le PV
    se rédige de nouveau ; PV rédigé de nouveau et PV signé, de même : la signature d'abord, la rédaction est
    refusée, la rédaction d'abord, la signature l'est (409 `etat_change`).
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
  - `@negative` : jugement sans pièce ; décision visée inconnue : à chaque fois, c'est refusé, le registre ne
    change pas et rien n'est annoncé.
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
- **Exigences** : FR-027, FR-046, SEC-014
- **Points d'API** : `POST /acps/{acp}/litiges`, `GET /acps/{acp}/litiges`
- **Après** : 4.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : litiges en cours et terminés ; sur chacun, la même phrase : « La correspondance
  avec l'avocat n'est pas ouverte à la partie adverse. » ; pièce retirée.
- **Critère** : Quand Bruno inscrit une action, avec son numéro de rôle, alors les copropriétaires sont prévenus.
- **Tests** :
  - `@happy` : action inscrite, puis jugement inscrit par Sofia avec le seul numéro de rôle.
  - `@negative` : action sans pièce ; jugement sur un numéro de rôle inconnu : à chaque fois, c'est refusé et aucun
    litige ne change.
  - `@edge` : deux litiges en cours, un seul contre Nadia : elle lit la correspondance de l'autre, pas celle du
    sien ; litige terminé, il reste lisible ; issue « gagné en partie », elle est gardée ; pièce du litige effacée
    par la commande (1.21), le litige reste et dit que sa pièce est retirée.
  - `@security` : Paul, partie adverse, ne lit pas la correspondance avec l'avocat, ni comme copropriétaire, ni
    comme membre du conseil ; Karim non plus ; en dépannage, elle reste fermée si la personne est partie ; la phrase
    est la même sur chaque litige et pour chaque lecteur ; rien ne dit qu'une pièce est cachée, ni combien, ni
    quand, ni laquelle. Défauts à remettre : ne regarder que le titre présenté, pas la personne ; rendre un compte
    de pièces cachées.
- **Note** : l'effet sur les frais se prouve en 5.3.

### 4.12 : Montrer que l'ACP décide
- **En tant que** PO, **je veux** voir les flux 2 et 3 en entier, **afin de** juger l'incrément 2.
- **Exigences** : FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 4.2, 4.3, 4.11, 4.13, 4.16
- **Couches** : écran, tests · **Taille** : M
- **Écran** : ceux de l'epic 4, enchaînés, à 360 px de large, avec une connexion coupée puis reprise.
- **Critère** : Quand Bruno tient l'assemblée des Tilleuls, alors Nadia lit la décision et son délai de recours.
- **Tests** :
  - `@happy` : les parcours 2, 3 et 11 de [parcours.json](../parcours.json), sans le budget, avec un compte par rôle ;
    les flux 2 et 3 sont filmés.
  - `@negative` : quorum manqué, le vote est refusé et aucune voix n'est notée, puis une seconde séance se tient ;
    chaque refus dit la règle et quoi faire.
  - `@edge` : séance tenue sur un écran de 360 px, connexion coupée puis reprise sans vote perdu ni compté deux
    fois ; base de `mesure` complétée des assemblées et des votes, aucune réponse ne dépasse 1 000 000 octets.
  - `@security` : Karim, comptable externe, n'atteint aucune page de séance. Défauts à remettre : cacher le lien de
    l'écran sans refuser l'appel ; rendre toutes les assemblées avec leurs votes dans une seule réponse.
- **Attention** : le quorum, les majorités et le PV sont dans le groupe B. Un syndic professionnel ou un
  comptable du pilote les relit avant leur usage réel. L'incrément se ferme sans attendre cette relecture. Le nom d'une
  personne dans un PV est dans le groupe C.

### 4.13 : Tenir une seconde séance
- **En tant que** copropriétaire présent, **je veux** qu'une seconde séance puisse décider, **afin que** les absents ne
  bloquent pas l'ACP.
- **Exigences** : FR-022, FR-023, SEC-010
- **Points d'API** : aucun nouveau, ceux de 4.1, 4.4 et 4.5
- **Après** : 4.6, 4.8
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : seconde séance, sa raison et la première date permise ; trop tôt ; pas
  permise.
- **Critère** : Étant donné un quorum manqué, quand quinze jours ont passé, alors une seconde séance délibère sans
  quorum.
- **Tests** :
  - `@happy` : quorum manqué, puis seconde séance ; unanimité manquée par absence, puis seconde séance trente jours
    après, à l'unanimité des présents et représentés.
  - `@negative` : seconde séance sans dire laquelle est la première, ou sans sa raison : à chaque fois, c'est refusé
    et aucune séance ne s'ouvre.
  - `@edge` : quatorze jours refusés, quinze acceptés après un quorum manqué ; vingt-neuf refusés, trente acceptés
    après une unanimité manquée par absence ; une procuration de la première séance vaut encore si le quorum
    manquait.
  - `@security` : une unanimité manquée par un vote contre n'ouvre aucune seconde séance ; la raison envoyée par l'écran
    est vérifiée contre la première séance. Défaut à remettre : croire la raison envoyée.
- **Preuves** : `seconde_seance_quinze_jours`, `unanimite_trente_jours` ; mutants M-R-G6-1, M-R-G14-1.

### 4.14 : Corriger une présence ou une heure
- **En tant que** secrétaire de séance, **je veux** corriger une présence mal notée après avoir vu l'effet, **afin
  de** ne faire tomber aucun vote par surprise.
- **Exigences** : FR-022, FR-023, SEC-007, SEC-023, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/presences`
- **Après** : 4.6, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : corriger, l'effet montré d'abord, votes qui tombent ou reviennent, nommés
  un par un ; motif, avertissement si des votes tombent ou reviennent, puis confirmation ; ce qui était noté avant.
- **Critère** : Étant donné une présence notée à l'ouverture par erreur, quand Bruno demande l'effet de sa
  correction, alors l'écran nomme les votes qui tombent et rien n'est inscrit ; quand il confirme avec un motif, la
  correction s'inscrit et ces votes tombent.
- **Tests** :
  - `@happy` : correction qui garde le quorum, aucun vote ne tombe ; heure d'une arrivée corrigée, les votes se
    recalculent.
  - `@negative` : correction sans motif ; correction après le PV signé ; correction d'une personne jamais notée : à
    chaque fois, c'est refusé, et ni les présences, ni les votes ne changent.
  - `@edge` : correction de l'ouverture qui fait perdre le quorum, les votes tombent et sont nommés, leurs bulletins
    sont gardés, et l'avertissement se rend avant (exemple « quorum » de la route `presences`) ; seconde correction
    qui le rend, ces votes se recalculent ; départ avancé avant un vote, le bulletin de la personne partie ne compte
    plus.
  - `@security` : l'effet demandé n'écrit rien, même en base ; l'ancienne valeur, le motif, le jour et l'auteur
    restent, lus par qui tient la séance, jusqu'au PV transmis, et par personne d'autre. Défauts à remettre :
    inscrire dès la demande de l'effet ; remplacer l'ancienne heure ; effacer les bulletins des votes tombés ;
    rendre l'ancienne valeur à tout copropriétaire.
- **Note** : décidé par délégation du PO. Que les votes reviennent avec le quorum est à confirmer par un juriste.
  Une présence corrigée et le PV signé, envoyés ensemble, sont en 4.9.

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
  - `@negative` : titre de Claire préparé par la signature, puis Claire effacée : la confirmation est refusée
    (`regle_non_respectee`, « fiche_effacee ») et aucun titre ne naît.
  - `@edge` : société élue syndic, son représentant effacé : le PV passe, et la réponse donne le nom de la société
    écrit dans le PV ; signature et effacement de Claire, à deux connexions : l'effacement d'abord, son titre n'est
    pas préparé et la réponse le dit, la signature d'abord, il est préparé, puis l'effacement passe.
  - `@security` : la fiche effacée ne change pas, et le nom rendu est celui du PV. Défauts à remettre : refuser la
    signature ; préparer le titre quand même ; ne préparer aucun titre ; ne pas le dire ; clore le titre de Bruno ;
    ne regarder que la personne, et pas le représentant ; ne prendre que l'ACP ; lire la fiche avant son verrou.
- **Note** : décidé par délégation du PO. La signature et une vente confirmée ensemble se jouent en 6.23.
