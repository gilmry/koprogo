# Epic 6 : L'ACP dure

Incrément 4. Les moments où tout se perd d'habitude.

### 6.1 : Vivre avec un mandat échu
- **En tant que** copropriétaire, **je veux** que le mandat de mon syndic s'arrête au jour dit, **afin que**
  l'assemblée décide de la suite.
- **Exigences** : FR-008, FR-032, FR-033, FR-034, FR-035, SEC-003, SEC-005, SEC-009
- **Points d'API** : aucun nouveau
- **Après** : 5.11, 1.29, 1.41
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id` et `/acp/:id/comptes` : mandat fini et depuis quand, plus aucun geste proposé à Bruno, qui
  peut convoquer ; chaque refus dit la règle.
- **Critère** : Étant donné le mandat de Bruno échu la veille, quand Bruno veut payer la réparation de la chaudière,
  alors c'est refusé, même urgent, le refus dit que son mandat est fini, et aucun paiement ne part.
- **Tests** :
  - `@happy` : le lendemain du dernier jour, tous les copropriétaires sont prévenus que l'ACP n'a plus de syndic ;
    Nadia paie son appel, et Karim, comptable au mandat direct, inscrit ce paiement à sa vraie date, sans rien
    payer.
  - `@negative` : Bruno, le lendemain, un test par geste : convoquer, tenir la séance, encoder, valider, payer, même
    urgent, appeler, rembourser, clore, inscrire un encaissement, déposer une pièce : à chaque fois, c'est refusé
    (cas 1, `titre_insuffisant`, exemple « mandat_echu » du contrat, règle M2), et ni l'assemblée, ni les comptes,
    ni les pièces ne changent.
  - `@edge` : dernier jour du mandat, à Bruxelles, tout passe, le lendemain, non ; assemblée convoquée à temps et
    tombée le lendemain : Bruno ne l'ouvre pas ; Claire, syndic en fonction ce jour-là, la tient avec son propre
    titre ; sans syndic en fonction, personne ne la tient dans KoproGo : la suite est en 6.2 ; ACP inscrite avec un
    mandat déjà échu, rien ne s'ouvre à Bruno, reprise comprise ; alerte quatre-vingt-dix jours avant, pas
    quatre-vingt-onze, et aucune si le mandat suivant est déjà inscrit ; terme atteint : aucune fin ne se prépare ni
    ne se confirme, et le mandat échu s'affiche seul.
  - `@security` : la session de Bruno, ouverte avant l'échéance, ne permet plus rien ; la délégation d'Anne s'éteint
    le même jour, même si sa session est ouverte ; ni Karim, ni le conseil ne reçoivent un pouvoir de Bruno ; mandat
    de Bruno échu, titre de Claire, qui lui succède, dont Rosa a préparé la fin, confirmée par Sofia, et accès de
    Sofia fermé, à deux connexions, dans les deux ordres : la fermeture d'abord, 401 `non_connecte` et Claire reste
    syndic, la confirmation d'abord, elle vaut, et dans les deux cas Bruno ne retrouve rien. Défauts à remettre :
    garder l'état du titre en mémoire pendant la session ; laisser passer un paiement urgent ; faire de nouveau
    compter le mandat échu quand le titre suivant se clôt ; ne prendre que l'ACP pour clore ; se fier à la session
    lue avant les verrous.
- **Preuves** : `echu_rien_que_la_remise` ; mutant M-SEC-003-3.
- **Note** : qu'un syndic échu ne fasse plus rien, sauf remettre le dossier, est décidé par le PO le 2026-12-27, à
  confirmer par un juriste. La remise est en 6.8. Il ne constate ni vente, ni correction de titulaires : cela se
  prouve en 6.10 et en 6.20.

### 6.2 : Sortir d'une absence de syndic
- **En tant que** copropriétaire, **je veux** que l'ACP nomme un syndic elle-même, **afin de** ne pas rester
  bloquée.
- **Exigences** : FR-008, FR-004, FR-021, FR-022, FR-034, SEC-003, SEC-014, SEC-015, SEC-018, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, ceux de l'assemblée
- **Après** : 6.1, 1.23, 4.9, 1.35, 4.5
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id` et `/acp/:id/assemblees/:id` : aucun syndic, qui peut convoquer, un seul point proposé, un
  autre après avertissement ; noms à convoquer, sans adresse avant l'envoi. `/titres` : Claire à confirmer, refusée
  à qui a tenu la séance.
- **Critère** : Étant donné une ACP sans syndic, quand Paul convoque au nom du conseil, alors KoproGo propose un
  seul point, nommer un syndic, et Paul tient la séance, puis dépose les procurations et le PV signé qui nomme
  Claire.
- **Tests** :
  - `@happy` : Paul lit les noms à convoquer, convoque, tient la séance sans second facteur, dépose le PV ; Sofia
    confirme Claire, avec un code récent ; Claire inscrit en mai un paiement reçu en avril, daté d'avril ; un syndic
    provisoire nommé par le juge est inscrit de même, et les paiements repartent.
  - `@negative` : Nadia, qui n'a pas convoqué, note un vote ; aux Bornes, L1 seul, à 199 quotités, convoque ;
    assemblée convoquée par Bruno à temps et tombée après son mandat, sans syndic en fonction ce jour-là : ni Bruno,
    ni Paul ne la tient : à chaque fois, c'est refusé (cas 1) et rien n'est inscrit.
  - `@edge` : la même assemblée, tenue quand même hors de KoproGo : son PV signé donne le titre de Claire après
    avertissement (1.36), sinon Paul en convoque une autre ; pas de conseil, le président de la dernière assemblée
    convoque ; aux Bornes, ni conseil, ni président connu, L1 et L2 ont 200 quotités et convoquent ; quorum manqué,
    une seconde séance se tient quinze jours après ; séance jamais ouverte : Paul lit les noms jusqu'au trentième
    jour après le jour prévu, plus aucun le trente et unième ; séance ouverte, il les lit jusqu'au PV transmis ;
    Sofia, copropriétaire, a tenu la séance, ou déposé le PV ou la requête : Rosa confirme Claire.
  - `@security` : aucun paiement ne part ; le PV déposé, Claire n'a aucun droit tant que Sofia n'a pas confirmé ;
    avant l'envoi, Paul ne voit aucune adresse parmi les destinataires ; il ne voit plus aucun nom une fois le PV
    transmis, et ne note plus rien, même avec sa session encore ouverte ; il ne tient aucune autre assemblée ; le
    conseil ne reçoit aucun autre pouvoir du syndic ; Sofia, qui a tenu cette séance, ne confirme pas Claire et
    n'inscrit pas son titre directement (`titre_insuffisant`, exemple « titre_prepare_par_la_meme_personne » du
    contrat) ; second point à côté de la nomination d'un syndic : au premier envoi, 409 `avertissement_a_lire`
    (exemple « convocation » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la convocation et sa
    trace s'écrivent ensemble ; un autre point ajouté entre les deux envois : l'avertissement revient (règle
    commune : 1.35) ; Paul a convoqué sans syndic, puis un syndic nommé par un juge entre en fonction, deux cas, un
    test chacun : après l'envoi et avant l'ouverture, Paul ouvre et tient quand même la séance, pendant la séance,
    Paul y note encore ; dans les deux cas, Paul dépose le PV signé et ne convoque aucune autre assemblée ; ce
    syndic fait ses propres gestes, mais ouvrir, noter ou corriger une présence ou un vote, ou rédiger le PV de
    cette séance lui est refusé, un test par geste (403 `titre_insuffisant`), et rien n'est écrit ; il peut
    seulement en déposer le PV signé, après avertissement, si Paul ne le peut plus : 6.46 ; le PV transmis, Paul n'a
    plus ni nom, ni geste, session ouverte comprise. Défauts à remettre : laisser ouverte la lecture des noms après
    le PV transmis ; ouvrir le titre de Claire dès le dépôt du PV ; garder le droit de Paul jusqu'à la fin de sa
    session ; ne regarder que les gestes faits comme syndic ; fermer les noms à la seule transmission du PV ; écrire
    dès le premier envoi ; croire une empreinte sans tout relire ; tirer le droit de tenir la séance du titre de
    syndic, et non de qui a convoqué.
- **Preuves** : `noms_fermes_apres_trente_jours`, `syndic_nomme_pendant_la_seance`
- **Note** : que la personne qui convoque lise ces noms est gardé par le PO le 2026-12-26. Que Paul n'ait pas besoin
  d'un second facteur est voulu : son droit ne vaut que pour cette séance. Claire constate une vente dès que son
  titre est inscrit : cela se prouve en 6.10. L'adresse pour poster un recommandé se lit en 6.29. Un syndic élu sans
  quorum ou selon le PV est en 4.17 et en 4.18. Qu'un syndic entré en fonction après l'envoi de la convocation,
  avant ou pendant la séance, ne la reprenne pas (M21) est décidé par délégation du PO. Une seule exception, décidé
  par le PO le 2026-12-28 : le syndic en fonction dépose le PV signé, 6.46.

### 6.3 : Ouvrir la passation
- **En tant que** nouveau syndic, **je veux** trouver le dossier et ce qui lui manque, **afin que** rien ne se perde.
- **Exigences** : FR-042, SEC-001, SEC-003, SEC-005, SEC-009
- **Points d'API** : `GET /acps/{acp}/passations/{passation}`
- **Après** : 6.1, 1.21, 1.24, 1.29, 1.41, 4.21, 4.32
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/dossier` : passation ouverte, douze éléments, présents avec le nom de leurs pièces,
  manquants, pièce retirée ; pour Bruno, jusqu'à quel jour il lit ; sans syndic suivant, noms, lots et parts, et
  comment obtenir les adresses ; jours restants, retard ; aucune passation.
- **Critère** : Quand le mandat de Bruno finit, à son terme ou par une fin confirmée à deux, alors une passation
  s'ouvre à son nom, Claire y lit les douze éléments déjà remplis avec ce que KoproGo possède, ce qui manque, et
  l'échéance de trente jours.
- **Tests** :
  - `@happy` : de Bruno à Claire, sans qu'aucune donnée bouge : statuts, ROI, PV, registre, comptes, relevés
    bancaires, contrats, assurances, sinistres, litiges, participants, affectation des sommes ; Karim garde son
    accès ; mandat échu, révoqué ou fini par une démission, un test chacun : la même passation s'ouvre ; Bruno
    reprend un titre de syndic avant la remise : la passation se ferme avec la confirmation de ce titre (exemple
    « fermee » du contrat).
  - `@negative` : Karim, comptable externe, demande la passation (cas 1) : c'est refusé et rien n'en est lu ;
    passation demandée pour une ACP dont le mandat est en cours, refusée comme un objet inconnu (cas 1), et aucune
    ne s'ouvre ; fin du titre de Bruno préparée par Sofia, pas encore confirmée : aucune ne s'ouvre ; titre de Bruno
    clos à deux pour « erreur de saisie » : aucune passation ne s'ouvre et aucune échéance ne s'affiche.
  - `@edge` : trentième jour, aucune alerte, trente et unième, le retard est affiché ; mandat de Bruno fini le 31
    mars 2028 et celui de Claire commencé le 1er avril, une seule passation s'ouvre ; élément vide, listé comme
    manquant ; pièce obligatoire retirée par la commande (1.21), elle est listée comme manquante ; Bruno démissionne
    au 30 juin 2027 : Claire, syndic le 1er juillet, lit sa lettre dans le dossier ; aucun syndic ne suit, Nadia,
    qui présidait la dernière assemblée, lit la passation (exemple « sans_syndic_suivant » du contrat).
  - `@security` : Bruno, comme syndic sortant, ne lit rien de ce qui suit son départ, et lit le reste tant que sa
    lecture dure (6.34) ; comme copropriétaire, il garde tous ses droits ; une pièce retirée ne s'ouvre pas depuis
    la passation ; sans syndic suivant, qui présidait lit les noms, les lots et les parts, sans adresse, ni
    courriel, ni téléphone ; Claire en fonction, plus rien ; Claire ouvre la pièce de remboursement déposée par
    Bruno, et Bruno, sorti, ne l'ouvre plus ; lettre de démission de Bruno : ni Anne, déléguée de Claire, ni un
    dépannage ne l'ouvrent, et le lien direct répond comme pour une pièce inconnue ; fin du titre du dernier syndic,
    préparée par Rosa, confirmée par Sofia, et accès de Sofia fermé, à deux connexions, dans les deux ordres : la
    fermeture d'abord, 401 `non_connecte`, le titre reste, aucune passation ne s'ouvre et Nadia, qui présidait, n'en
    lit rien, la confirmation d'abord, elle vaut et la passation s'ouvre ; écriture de la passation en échec : la
    fin n'est pas confirmée et aucune annonce ne part ; Nadia, partie adverse, qui présidait la dernière assemblée :
    ni la partie adverse, ni une pièce du litige, ni une marque ne sont dans la passation, champs absents et non
    vides, et rien ne dit qu'il en manque. Défauts à remettre : filtrer sur la personne au lieu du titre présenté ;
    garder dans la passation une copie de la pièce ; rendre la fiche entière ; lier la lecture à qui a déposé ; ne
    prendre que l'ACP pour clore ; se fier à la session lue avant les verrous ; laisser ouverte la passation d'un
    syndic reconduit ; ouvrir la passation après la transaction ; copier le dossier sans repasser par la règle de
    lecture.
- **Preuves** : `rien_apres_la_fin_du_mandat`, `reconduction_ferme_la_passation`,
  `fin_annoncee_et_passation_ouverte` (part de la passation) ; mutants M-R-M3-1, M-R-M3-5.

### 6.4 : Répondre avant la vente
- **En tant que** syndic, **je veux** donner les six informations dans les délais, **afin que** la vente se passe bien.
- **Exigences** : FR-043, FR-027, SEC-001, SEC-002, SEC-013, SEC-014, SEC-029
- **Points d'API** : `POST /acps/{acp}/ventes`, `GET /acps/{acp}/ventes/{vente}`
- **Après** : 5.11, 1.35, 4.32, 4.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : vente ouverte, six informations, chacune par un montant, une pièce ou une
  explication, qui l'a donnée et quand ; ce qui manque ; avertissement avant de donner un dossier incomplet ;
  dossier remis sans lien et quel jour ; quinze jours, retard.
- **Critère** : Étant donné la demande reçue pour le lot A2, quand Bruno ouvre la vente, alors le produit remplit ce
  qu'il sait des six informations et affiche l'échéance de quinze jours.
- **Tests** :
  - `@happy` : fonds de roulement et de réserve, arriérés et frais, appels pour la réserve, procédures en cours, PV
    et décomptes, dernier bilan ; Bruno complète, sans lien et sans code récent, et Nadia lit son dossier (exemple
    « complement » du contrat) ; tout est donné, Bruno le dit remis à Nadia le jour qu'il inscrit.
  - `@negative` : lot inconnu (cas 1) ; dossier demandé par le notaire, dit remis sans lien (cas 5,
    `regle_non_respectee`, exemple « par_lien ») : à chaque fois, c'est refusé et aucun dossier de vente n'est
    ouvert ni complété.
  - `@edge` : quinzième jour, aucune alerte, seizième, le retard est affiché à Bruno et à qui lit déjà ces dates
    (exemple « en_retard ») ; information sans montant, ni pièce, ni explication : elle reste à compléter ; dossier
    donné à l'intermédiaire sans le procès en cours, après avertissement : il part et nomme ce qui manque ; tout est
    donné, aucun avertissement ; vente sans aucun arriéré, le dossier dit 0,00 € ; lot sans procès en cours, le
    dossier le dit.
  - `@security` : Omar, copropriétaire, ne lit pas la vente de Nadia : 403 `titre_insuffisant` ; Sofia, sans titre
    dans l'ACP, ne voit ni la vente, ni les six informations : 404 `introuvable` ; la correspondance d'avocat
    n'entre jamais dans le dossier ; chaque complément garde qui et quand, et un lien déjà créé ne change pas ; un
    élément qui cite une pièce de remboursement reçoit le refus d'une pièce inconnue ; Lin ne lit ni l'échéance, ni
    le retard ; dossier dit remis alors que le dernier bilan manque : au premier envoi, 409 `avertissement_a_lire`
    (exemple « dossier_de_vente » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la remise à Nadia
    et sa trace s'écrivent ensemble ; une autre information devenue manquante entre les deux envois :
    l'avertissement revient (règle commune : 1.35) ; dossier de A2 pendant un litige contre Nadia, puis contre une
    autre personne, avec et sans pièce : la même forme pour le notaire, Nadia et Ida, sans partie adverse, sans
    pièce du litige, sans marque « sans pièce » et sans avertissement ; litige qui retient des votes, en cours, puis
    fini : le dossier ne donne ni « en cours » pour ces votes, ni leur dernier jour, à personne. Défauts à
    remettre : rendre à Sofia la vente en cours avant l'acte ; relire le dossier à l'ouverture du lien ; ne
    contrôler que les charges ; rendre le retard à tout copropriétaire ; écrire dès le premier envoi ; croire une
    empreinte sans tout relire ; nommer la partie adverse ; montrer à une seule personne qu'une pièce manque au
    litige ; servir le litige entier au dossier de vente.
- **Preuves** : `jour_des_votes_de_ce_litige_seul` (part du dossier de vente)
- **Note** : le module `dossier` conduit la vente. Il demande les montants à `comptes`. Compléter sans lien et dire
  le jour de la remise est décidé par délégation du PO, accepté comme base de travail. Le contenu du dossier est à
  confirmer par un juriste. Le lien déjà créé se prouve avec 6.5.

### 6.5 : Ouvrir un dossier au notaire
- **En tant que** notaire, **je veux** un lien vers le dossier, **afin de** préparer l'acte sans compte.
- **Exigences** : FR-043, FR-015, FR-050, SEC-005, SEC-009, SEC-013, SEC-015, SEC-017, SEC-018
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/lien`, `DELETE /acps/{acp}/ventes/{vente}/lien`, `GET /liens/{jeton}`
- **Après** : 6.9, 2.7, 1.14, 1.21, 3.10, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : créer, montrer une fois, retirer un lien. `/lien#jeton` : dossier du notaire ; lien
  fini, retiré ou inconnu, même page : « Ce lien ne s'ouvre pas, ou plus. Demandez un nouveau lien au syndic. » ;
  pièce retirée.
- **Critère** : Quand le notaire ouvre le lien, alors il voit ce dossier seul, tel qu'il était à la création, et
  l'ouverture est inscrite.
- **Tests** :
  - `@happy` : lien créé pour les informations, ouvert, une pièce téléchargée, puis retiré ; second lien pour les
    relevés, avec la liste des participants que le notaire a demandée, et cette demande est inscrite.
  - `@negative` : lien expiré, retiré ou inconnu (cas 5) : c'est refusé, avec la même réponse, rien du dossier ne se
    lit et il ne change pas.
  - `@edge` : lien demandé pour trente jours, accepté, pour trente et un, refusé ; nouveau lien, l'ancien s'éteint ;
    pièce ajoutée ou information complétée après la création, absente du dossier ; trente ouvertures en quinze
    minutes depuis une origine passent, la trente et unième est refusée (429 `trop_d_essais`), une autre origine est
    servie, et la réponse est la même que le lien existe ou non ; accès de Bruno fermé, les liens créés sous cet
    accès sont refusés dans chacune de ses ACP, et celui de Claire sert encore ; lien créé et un autre geste, à deux
    connexions, dans les deux ordres : accès de Bruno fermé d'abord, 401 `non_connecte` et aucun lien, le lien
    d'abord, il est retiré et reçoit 404 ; mot de passe posé d'abord, 401, le lien d'abord, il sert encore ; titre
    clos d'abord, 403 `titre_insuffisant`, le lien d'abord, il sert jusqu'à sa fin ou son retrait ; dossier changé
    pendant que la création attend : 409 `etat_change`, et aucun lien ; lien créé, titre de Bruno clos, puis sa
    fiche effacée : le lien sert jusqu'à sa fin, et Claire peut encore le retirer.
  - `@security` : jeton deviné ou modifié ; pièce d'un autre dossier refusée ; sans demande du notaire, aucun nom de
    participant ; après une ouverture, puis une erreur, le jeton est cherché dans tous les journaux et n'y est pas ;
    un code de plus de quinze minutes ne crée aucun lien ; une pièce retirée par la commande (1.21) ne s'ouvre plus
    par un lien créé avant ; une pièce altérée ne se rend pas, par un lien non plus (3.14) ; lien créé, titre de
    Bruno clos, puis son accès fermé : le lien est refusé, sans annonce dans cette ACP. Défauts à remettre : écrire
    le chemin entier dans le journal des erreurs ; accepter un lien sans fin ; distinguer un lien expiré, retiré ou
    inconnu ; créer un lien sans regarder l'âge du code ; relire le dossier à l'ouverture ; ne retirer les liens
    d'un accès fermé que dans la première ACP ; retirer tous les liens de l'ACP ; servir la pièce depuis le contenu
    figé ; ne prendre que l'ACP ; ne pas relire la session, le titre, puis le dossier ; lister les liens avant le
    verrou de la fiche ; retirer un lien pour un mot de passe posé ou un titre clos ; ne parcourir que les ACP où un
    titre compte ; retirer un lien à l'effacement de son auteur ; perdre alors le lien vers son dossier ; compter
    les ouvertures sans regarder l'origine.
- **Preuves** : `lien_a_une_fin`, `jeton_garde_en_empreinte`, `lien_retire_ne_sert_plus`,
  `jeton_absent_des_journaux`, `contenu_fige`, `lien_de_vente_limite_par_origine` ; mutants M-SEC-013-1,
  M-SEC-013-2, M-SEC-013-3, M-SEC-013-4, M-SEC-013-5, M-FR-043-1.
- **Note** : la page lit le jeton après « # ». Le masquage par l'entrée dépend de Sluis (ADR 0071) : il se prouve en
  recette, pas ici. Créer un lien quand un relevé manque, et recevoir deux fois la même demande, sont en 6.35.

### 6.35 : Créer un lien quand il manque un relevé
- **En tant que** syndic, **je veux** donner au notaire ce que j'ai, en sachant ce qui manque, **afin de** ne pas
  retarder l'acte.
- **Exigences** : FR-043, SEC-013, SEC-021, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/lien`
- **Après** : 6.5, 1.35
- **Couches** : application, adapter, écran · **Taille** : S
- **Écran** : `/acp/:id/lots` : ce qui manque, avant de créer le lien ; lien déjà créé, son adresse ne se montre
  plus. `/lien#jeton` : le dossier nomme ce qui manque.
- **Critère** : Étant donné un relevé des litiges absent, quand Bruno crée le lien après l'avertissement, alors le
  notaire ouvre le dossier et y lit que ce relevé manque.
- **Tests** :
  - `@happy` : lien créé après l'avertissement, puis relevé ajouté et nouveau lien, sans avertissement.
  - `@negative` : même clé, avec un autre contenu (cas 4, exemple « cle_deja_servie » du contrat) : c'est refusé et
    aucun lien n'est créé.
  - `@edge` : même demande rejouée avec la même clé : 201, le même lien, sans son adresse, et aucun second lien ;
    Bruno renonce devant l'avertissement : aucun lien n'est créé et l'ancien sert encore.
  - `@security` : demande rejouée une fois le titre de Bruno clos : `titre_insuffisant` (cas 1), et rien du lien
    n'est rendu ; relevé des litiges manquant : au premier envoi, 409 `avertissement_a_lire` (exemple
    « dossier_de_vente » du contrat) et rien n'est écrit ; au second, avec l'empreinte, le lien et sa trace
    s'écrivent ensemble ; un autre relevé devenu manquant entre les deux envois : l'avertissement revient (règle
    commune : 1.35). Défauts à remettre : garder l'adresse du lien pour la rendre au rejeu ; répondre au rejeu sans
    relire le titre ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `rejeu_avec_les_droits_du_moment`.
- **Note** : à part de 6.5, déjà pleine. La règle du rejeu est en 0.3.

### 6.6 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était, **afin de** comprendre une
  décision ancienne.
- **Exigences** : FR-044, FR-027, SEC-001, SEC-002, SEC-003, SEC-021, SEC-023, SEC-029
- **Points d'API** : aucun nouveau, les lectures acceptent une date
- **Après** : 6.3, 6.21, 6.31, 2.11, 4.31, 4.32
- **Couches** : application, adapter, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` et `/titres` : choisir une date, bandeau « état du », corrections signalées ; date
  d'avant l'inscription.
- **Critère** : À la date de l'assemblée, Paul voit les lots, les titulaires et les titres de ce jour, et les
  corrections faites depuis sont signalées.
- **Tests** :
  - `@happy` : état du 12 mars, lu avant puis après la vente de A2 : le même, et Nadia y détient A2.
  - `@negative` : date future (cas 4) : c'est refusé et aucun état n'est rendu ni changé.
  - `@edge` : date d'avant l'inscription, rien à montrer, et l'écran le dit ; jour d'un changement de syndic, les
    deux titres se lisent avec leurs dates ; premiers titulaires corrigés depuis, l'état du 12 mars montre la bonne
    personne et signale la correction ; lot lu à une date d'avant une vente, ses titulaires sont dans l'ordre de ce
    jour-là.
  - `@security` : la lecture passée suit les droits d'aujourd'hui : Nadia, qui a vendu, ne lit pas l'ACP à une date
    où elle détenait A2 ; le droit se juge au moment où l'on lit, à toute date demandée : votes effacés,
    observations effacées, voix données sans droit et partie adverse d'un litige ne reviennent pas à une date
    passée, champs absents ; les avertissements de la tenue de séance ne se lisent plus après le PV, même à la date
    de la séance. Défauts à remettre : chercher le titre à la date demandée au lieu d'aujourd'hui ; ne garder que
    l'ordre d'aujourd'hui ; rendre à une date passée ce qui est effacé ou fermé aujourd'hui.

### 6.7 : Montrer que l'ACP dure
- **En tant que** PO, **je veux** voir les flux 5, 6 et 7 en entier, **afin de** juger la 0.1.0.
- **Exigences** : FR-004, FR-006, FR-008, FR-021, FR-042, FR-043, FR-045, FR-050, SEC-001, SEC-007, SEC-015,
  SEC-017, SEC-024
- **Points d'API** : aucun
- **Après** : 6.2, 6.5, 6.6, 6.8, 6.13, 6.14, 6.18, 6.24, 6.25, 6.26, 6.27, 6.28, 6.29, 6.33, 6.34, 6.35, 6.36,
  6.37, 6.38, 6.30, 6.31, 6.39, 6.44, 6.45, 6.40, 6.41, 6.43
- **Couches** : écran, tests · **Taille** : L
- **Écran** : tous, avec les treize parcours, un compte par rôle, à 360 px de large.
- **Critère** : Les Tilleuls changent de syndic sans perdre une donnée, et les sept flux passent.
- **Tests** :
  - `@happy` : les treize parcours de [parcours.json](../parcours.json), avec un compte par rôle ; les flux 5, 6 et
    7 sont filmés.
  - `@negative` : une règle du modèle visée par la 0.1.0 sans son test : la release est refusée et rien n'est
    publié ; journal absent après une restauration, ou geste de la commande listé que l'exploitant n'a pas confirmé
    avoir refait : la réouverture est refusée et la marque reste.
  - `@edge` : une sauvegarde des Tilleuls restaurée rend la même ACP et une chaîne intacte ; les effacements et les
    accès fermés depuis sont rejoués avant la réouverture ; un second facteur retiré et une administratrice ajoutée
    sont dans la liste, l'exploitant les refait avant de rouvrir ; une fiche modifiée est dans la même liste, le
    service rouvre, puis Sofia refait le geste ; rien depuis la sauvegarde, la liste est vide et le dit ; le
    catalogue des mutants est joué en entier sur le commit de la release, et aucun n'est « à placer » ; base de
    `mesure` complétée des ventes et des passations, aucune réponse ne dépasse 1 000 000 octets.
  - `@security` : les 30 exigences SEC ont leur test, et chacune a au moins un mutant tué (sécurité, § 5) ; la série
    B des scénarios de [tests-intrusion.md](../tests-intrusion.md) est jouée, avec les scénarios de la série A à
    rejouer ; ni le journal, ni la liste ne contiennent un nom, un courriel, une adresse ou un motif ; revue par un
    agent neuf, sans contexte. Défaut à remettre : retirer un seul de ces tests, la release est refusée.
- **Attention** : publier la 0.1.0 reste une décision du PO.

### 6.8 : Remettre le dossier
- **En tant que** syndic sortant, **je veux** remettre le dossier en disant ce qui manque, **afin de** finir mon
  mandat en règle.
- **Exigences** : FR-042, SEC-001, SEC-003, SEC-007, SEC-021, SEC-022, SEC-029
- **Points d'API** : `POST /acps/{acp}/passations/{passation}/remise`
- **Après** : 6.3, 4.9, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : expliquer un manque, ou choisir une pièce déjà au dossier, remettre ;
  avertissement avant une remise incomplète, chaque sorte d'élément nommée ; dossier remis, dossier reçu, retard ;
  passation fermée.
- **Critère** : Étant donné le dossier des sinistres absent, quand Bruno remet le vingtième jour sans l'expliquer,
  alors un avertissement nomme les sinistres, et si Bruno continue, la remise s'inscrit incomplète avec cette liste.
- **Tests** :
  - `@happy` : Bruno explique ce qu'il n'a jamais reçu, désigne pour un autre élément une pièce déjà au dossier,
    puis remet ; Claire lit tout, explications comprises.
  - `@negative` : pièce désignée que Bruno ne peut pas lire (cas 4, exemple « piece_inconnue » du contrat) ; remise
    complète déclarée une seconde fois (cas 4, exemple « deja_remise ») ; remise d'une passation fermée par une
    reconduite (cas 2, `etat_change`, exemple « passation_fermee ») ; pièce déposée par Bruno (cas 1,
    `titre_insuffisant`) ; remise déclarée par Nadia (cas 1) : à chaque fois, c'est refusé et la passation ne change
    pas.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit et lit ; remise faite le
    trente-cinquième jour, acceptée, et son retard de cinq jours se lit encore après ; ni contrats, ni assurances :
    un seul avertissement nomme les deux sortes ; Bruno renonce, rien n'est remis et sa lecture continue ; rien ne
    manque, la remise passe sans avertissement.
  - `@security` : une fois le dossier remis, Bruno ne peut plus rien sous ce titre ; Claire ne remet pas à la place
    de Bruno ; la remise ne se modifie pas en base ; le dossier remis ne contient aucune pièce de remboursement ;
    une explication qui contient du code s'affiche comme du texte ; deux remises ensemble, une seule s'inscrit ;
    même demande rejouée avec la même clé après la remise : le même résultat, composé avec ce que Bruno lit encore ;
    rien n'est joint ni expliqué pour les sinistres : au premier envoi, 409 `avertissement_a_lire` (exemple
    « remise » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la remise, la liste de ce qui manque
    et sa trace s'écrivent ensemble ; une autre pièce retirée entre les deux envois : l'avertissement revient (règle
    commune : 1.35) ; Bruno, partie adverse d'un litige, remet : ni l'avertissement, ni la liste de ce qui manque,
    ni la remise ne portent la partie adverse, une pièce du litige ou une marque. Défauts à remettre : laisser le
    titre clos agir après la remise ; joindre toutes les pièces des comptes ; refuser une remise tardive ; garder la
    réponse du premier envoi et la rendre telle quelle ; nommer une pièce dans l'avertissement ; écrire dès le
    premier envoi ; croire une empreinte sans tout relire ; compter comme manquante une pièce que Bruno ne peut pas
    lire.
- **Preuves** : `remise_sans_delai`, `plus_rien_apres_la_remise`, `rejeu_avec_les_droits_du_moment` ; mutants
  M-R-M3-3, M-R-M3-4.

### 6.36 : Compléter une remise incomplète
- **En tant que** syndic sortant, **je veux** expliquer après coup ce qui manquait, **afin de** finir ma remise.
- **Exigences** : FR-042, SEC-003, SEC-007
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/passations/{passation}/remise`
- **Après** : 6.8
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/acp/:id/dossier` : pour Bruno, la sorte de ce qui manque et une explication pour chacune ; plus rien
  ne manque.
- **Critère** : Étant donné une remise incomplète déclarée le dixième jour, quand Bruno explique le dernier élément
  le quarantième, alors elle devient complète, et le jour de la remise reste le dixième, sans retard.
- **Tests** :
  - `@happy` : remise sans contrats ni assurances ; Bruno explique les contrats, la liste ne nomme plus que les
    assurances, puis il les explique et elle disparaît (exemple « completee » du contrat).
  - `@negative` : explication déjà donnée pour les contrats, remplacée par une autre (cas 4, `etat_change`) ; pièce
    désignée après la remise (cas 1) ; Claire explique à la place de Bruno (cas 1) : à chaque fois, c'est refusé et
    la première explication reste.
  - `@edge` : aucune seconde déclaration n'est demandée ; remise déclarée le trente-cinquième jour, puis complétée :
    son retard de cinq jours reste ; la dernière explication envoyée deux fois ensemble, une seule s'inscrit.
  - `@security` : l'avertissement lu à la remise et sa trace ne changent pas quand elle devient complète ; Bruno ne
    relit pas l'explication qu'il a déjà donnée. Défauts à remettre : dater la remise du jour où elle devient
    complète ; laisser remplacer une explication ; rendre la passation entière avec la liste.
- **Note** : décidé par délégation du PO, à part de 6.8, déjà pleine.

### 6.9 : Donner les relevés à l'acte
- **En tant que** syndic, **je veux** donner les quatre relevés au notaire, **afin que** l'acte partage bien les dettes.
- **Exigences** : FR-043, FR-027, SEC-014, SEC-029
- **Points d'API** : aucun nouveau, ceux de 6.4
- **Après** : 6.4, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : quatre relevés, de quoi chaque montant est fait ; trente jours, retard ; relevé
  manquant, nommé avant la remise.
- **Critère** : Étant donné la demande des relevés sur la même vente, quand Bruno la note, alors le produit prépare les
  quatre relevés, dit de quoi chaque montant est fait, et affiche l'échéance de trente jours.
- **Tests** :
  - `@happy` : dépenses décidées avant, appels approuvés et urgents, acquisitions de parties communes, dettes de litiges.
  - `@negative` : relevés demandés pour un lot d'une autre ACP (cas 1) ; relevé qui cite une pièce inconnue (cas 4,
    `champ_invalide`) : à chaque fois, c'est refusé et les relevés déjà donnés ne changent pas.
  - `@edge` : relevés demandés sans que les informations l'aient été, la vente s'ouvre avec eux seuls ; décès au
    lieu d'une vente, les mêmes relevés se donnent ; appel voté entre la première demande et l'acte, il figure dans
    les relevés ; relevé sans montant, ni pièce, ni explication : il reste à compléter ; trentième jour, aucune
    alerte, trente et unième, le retard est affiché.
  - `@security` : une seconde demande complète la vente ouverte et ne montre rien d'un autre lot ; la partie adverse
    d'un litige n'en lit pas les pièces par ce chemin ; relevés dits remis à Nadia alors que celui des litiges
    manque : au premier envoi, 409 `avertissement_a_lire` (exemple « dossier_de_vente » du contrat) et rien n'est
    écrit ; au second, avec l'empreinte, la remise et sa trace s'écrivent ensemble ; un autre relevé devenu manquant
    entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre : joindre toutes les
    pièces du litige au relevé ; écrire dès le premier envoi ; croire une empreinte sans tout relire.

### 6.10 : Constater l'acte de vente
- **En tant que** syndic, **je veux** noter l'acte de vente et ses dates, **afin que** chacun puisse refaire son calcul.
- **Exigences** : FR-043, FR-004, FR-008, FR-012, SEC-002, SEC-003, SEC-005, SEC-014, SEC-018, SEC-020, SEC-029
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.9, 6.2, 4.5, 2.3, 1.24, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : constater l'acte, dates, procuration par assemblée, acheteurs ; conseil avant le
  dépôt ; avertissement avant l'envoi ; assemblée oubliée, nommée, puis « non traitée » ; constat « sans pièce » ;
  acte trop ancien.
- **Critère** : Étant donné le compromis du 10 avril 2027 et l'assemblée du 20 mai, quand Bruno constate l'acte du
  15 juin et dit qu'Ida avait procuration, alors le dossier garde ces dates et cette procuration, et rien ne change
  encore : Nadia reste titulaire de A2.
- **Tests** :
  - `@happy` : acte constaté avec sa pièce, le jour de la jouissance et un accord contraire noté ; l'écran conseille
    à Bruno l'avis du notaire, ou l'acte avec le prix masqué, et lui dit qu'une fois la vente confirmée, une erreur
    de date ou de procuration se corrige par un nouveau constat (6.33) ; acte dans un exercice clos :
    l'avertissement se rend (`avertissement_a_lire`, exemple « vente_ou_correction » de la route `transfert`), Bruno
    confirme, le constat est inscrit et la trace reste avec lui.
  - `@negative` : sans date d'acte ; vente sans compromis, ou compromis daté d'après l'acte ; décès avec un
    compromis ; donation sans compromis, avec une assemblée « entre les deux » (cas 4 à chaque fois) ; assemblée
    d'une autre ACP (cas 1) ; acte daté de la veille de la reprise, ou du jour même (cas 4, `regle_non_respectee`,
    exemple « avant_la_reprise » de la route `transfert`) ; acte daté de la veille du début de la détention en cours
    (cas 4, exemple « avant_la_detention ») ; constat envoyé par Bruno, son mandat échu (cas 1, `titre_insuffisant`,
    exemple « mandat_echu », règle M2) : à chaque fois, c'est refusé, aucun constat n'est inscrit et Nadia reste
    titulaire ; constat qui cite une fiche effacée (cas 3, `regle_non_respectee`, « fiche_effacee ») : c'est refusé,
    et aucun constat n'est inscrit.
  - `@edge` : assemblée tenue le jour du compromis ou de l'acte, le dossier la demande et l'avertissement se rend ;
    dépense extraordinaire votée entre les deux, sans procuration, l'avertissement se rend ; assemblée du 20 mai
    oubliée, l'avertissement la nomme par son jour, puis le constat la note « non traitée » ; ni pièce, ni motif :
    un avertissement pour la pièce, le constat se marque « sans pièce », et la pièce s'ajoute ensuite ; compromis,
    acte et assemblée trois jours différents, exercice ouvert, procuration et pièce : aucun avertissement ; deux
    acquéreurs, leurs droits se notent ; acte daté du lendemain de la reprise, accepté ; acte daté du jour même où
    la détention en cours commence, accepté ; ACP sans reprise, l'acte se constate et l'écran dit que la
    confirmation attendra la reprise ; un syndic provisoire est désigné après l'acte, il le constate à sa vraie
    date ; titre de Claire inscrit le 1er avril, elle constate le jour même, accepté ; constat et clôture du titre
    de qui constate, envoyés ensemble, à deux connexions : l'un passe après l'autre, et la clôture d'abord, le
    constat est refusé ; vente apprise après la division de A2, elle se constate sur A2a et sur A2b, au plus tôt au
    jour de la division.
  - `@security` : Bruno envoie l'adresse et le courriel d'Ida, puis ne relit que son nom et son droit, comme le
    notaire par son lien ; avec un code de plus de quinze minutes, Bruno ne constate pas (`code_recent_requis`) ; un
    jour envoyé par l'écran ne compte pas, le serveur lit son horloge ; l'avertissement ne se montre pas à Sofia ;
    premier constat et accès de Bruno fermé, à deux connexions, dans les deux ordres : la fermeture d'abord, 401
    `non_connecte` et rien n'est écrit, le constat d'abord, il vaut. Défauts à remettre : garder une attente après
    un nouveau titre de syndic ; croire le jour reçu ; lire le titre avant de prendre le verrou de l'ACP ; rendre à
    Bruno l'adresse d'Ida ; accepter le constat d'un syndic échu ; oublier l'âge du code sur cette route ; ne
    regarder si une fiche est effacée qu'à la confirmation ; ne prendre que l'ACP ; se fier à la session lue avant
    les verrous.
- **Note** : le module `dossier` conduit la vente. Comparer les procurations est en 6.27. Deux limites de la 0.1.0,
  décidées par délégation du PO : un acte daté du jour de la reprise ou d'avant n'est pas une vente à constater,
  l'acheteur est le premier titulaire (6.20) ; sans syndic en fonction, personne ne constate une vente, elle attend
  qu'un syndic, même provisoire, soit désigné, et vaut au jour de l'acte, à confirmer par un juriste. Qu'un nouveau
  syndic constate dès que son titre est inscrit est décidé par le PO. Tout constat relit la session de qui agit : la
  règle est en 1.29. Remplacer un constat est en 6.15, la confirmation en 6.12, ce que la procuration change aux
  montants en 6.13. La règle commune des avertissements est en 1.35. Diviser un lot qu'un constat attend est en
  6.38.

### 6.27 : Signaler une procuration à vérifier
- **En tant que** copropriétaire, **je veux** que la procuration déclarée soit comparée à celles inscrites, **afin
  qu'**un écart se voie avant la confirmation.
- **Exigences** : FR-043, SEC-001, SEC-014, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et la lecture du constat
- **Après** : 6.10, 4.5, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : chez Bruno, l'assemblée et l'écart. `/administration` : chez Sofia, « une
  procuration est à vérifier », et rien d'autre.
- **Critère** : Étant donné Bruno qui déclare qu'Ida avait procuration le 20 mai, quand la séance n'en a aucune,
  alors l'écart est signalé à Bruno et à Sofia, et l'acte est constaté quand même.
- **Tests** :
  - `@happy` : procuration déclarée et inscrite, ou ni l'une ni l'autre : aucun signalement.
  - `@negative` : signalement effacé ou caché par l'écran (cas 4) : c'est refusé, et le signalement reste.
  - `@edge` : les quatre lignes du tableau des procurations de FR-043, un test par ligne ; inscrite sans être
    déclarée, signalée ; procuration notariée encore valable, elle compte comme inscrite ; procuration inscrite à
    « Ida Exemples », le nom diffère et l'écart est signalé ; constat remplacé avec la bonne déclaration, le
    signalement disparaît.
  - `@security` : Bruno voit l'assemblée en cause, Sofia voit seulement qu'une procuration est à vérifier, et ce
    signalement ne lui ouvre ni la séance, ni le dossier ; ni Nadia, ni Paul, ni le commissaire ne le voient ; acte
    dans un exercice clos, avec une procuration à vérifier : au premier envoi, 409 `avertissement_a_lire` (exemple
    « vente_ou_correction » du contrat) et rien n'est écrit ; au second, avec l'empreinte, le constat, son
    signalement et sa trace s'écrivent ensemble ; une autre assemblée inscrite entre les deux envois :
    l'avertissement revient (règle commune : 1.35). Défauts à remettre : refuser le constat en cas d'écart ; rendre
    le signalement à tout lecteur des lots ; rendre l'assemblée à Sofia ; écrire dès le premier envoi ; croire une
    empreinte sans tout relire.
- **Note** : comparer les procurations et signaler l'écart sans bloquer sont décidés par délégation du PO, la
  comparaison à confirmer par un juriste. Que Bruno et Sofia voient chacun leur part du signalement est gardé par le
  PO le 2026-12-26.

### 6.15 : Remplacer un constat, ou le dire sans suite
- **En tant que** syndic, **je veux** corriger ou retirer mon constat avant sa confirmation, **afin que**
  l'administratrice ne confirme que le bon.
- **Exigences** : FR-043, SEC-005, SEC-007, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 6.10
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/lots` : remplacer, dire sans suite, avec un motif ou « motif non donné » ; anciens constats,
  pour Bruno seul ; rien à confirmer, chez Sofia.
- **Critère** : Étant donné le constat du 15 juin qui attend sa confirmation, quand Bruno le dit sans suite, alors
  plus rien n'est à confirmer, Nadia reste titulaire, et la vente reste ouverte.
- **Tests** :
  - `@happy` : un second constat remplace le premier, personne n'est prévenu, et Bruno relit l'ancien ; un constat
    sans suite, puis un nouveau constat, accepté.
  - `@negative` : sans suite alors qu'aucun constat n'attend, ou une seconde fois (cas 4, `regle_non_respectee`,
    exemple « aucun_constat » du contrat) ; motif envoyé vide (cas 4, `champ_invalide`) : à chaque fois, c'est
    refusé, et ni la vente, ni le constat en cours ne changent.
  - `@edge` : sans suite sans motif : accepté, « motif non donné », une ligne sous le champ et aucun avertissement ;
    deux constats envoyés ensemble, l'un après l'autre, et le dernier seul est à confirmer ; la même pièce citée par
    les deux constats, elle reste lisible à Sofia ; constat de Bruno, son mandat fini, dit sans suite par Claire,
    accepté.
  - `@security` : le constat remplacé ou dit sans suite, les coordonnées d'Ida n'existent plus en base et sa pièce
    est fermée à Sofia ; Bruno seul relit les anciens constats et le motif, sans adresse ni courriel ; Sofia, Nadia
    et Paul ne voient pas qu'ils ont existé ; l'ancien constat ne se modifie pas en base ; avec un code de plus de
    quinze minutes, ni remplacement, ni constat sans suite ; l'auteur de chaque version est gardé, 6.12 s'en sert ;
    second constat, puis constat sans suite, un test chacun, et accès de Bruno fermé, à deux connexions : la
    fermeture d'abord, 401 `non_connecte`, le premier constat et ses coordonnées restent, le constat d'abord, il
    vaut. Défauts à remettre : garder les coordonnées du constat remplacé ; montrer les constats remplacés, ou le
    motif, à tout lecteur de la vente ; laisser la pièce ouverte à Sofia après un constat sans suite ; ne demander
    un code récent que pour le premier constat ; garder l'auteur de la dernière version seule ; ne prendre que l'ACP
    pour un constat ; se fier à la session lue avant les verrous.
- **Preuves** : `auteur_d_une_version_remplacee` ; mutant M-R-C8-3.
- **Note** : décidé par délégation du PO. Confirmer un constat remplacé se refuse en 6.12, la clôture qui n'en
  avertit plus se prouve en 6.18.

### 6.11 : Séparer les comptes du vendeur et de l'acheteur
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** mon seul décompte, **afin de** savoir ce que je dois ou
  ce qu'on me doit.
- **Exigences** : FR-043, FR-034, FR-033, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, ceux de 5.7 et 5.8
- **Après** : 6.16, 5.8, 5.14, 5.19
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : décompte de Nadia arrêté à l'acte, décompte d'Ida qui part de zéro ; appel passé
  de l'une à l'autre, vu de chaque côté.
- **Critère** : Quand la vente de A2 est confirmée, alors Nadia lit 480,00 € de roulement rendus, soit 160 millièmes
  des 3 000,00 € permanents, et Ida, partie de zéro, 480,00 € appelés à l'entrée, avec le compte où les payer et le
  reste dû. La réserve ne bouge pas.
- **Tests** :
  - `@happy` : les quatre premières lignes de la table de FR-043 : Nadia, au jour de l'acte puis remboursée, finit à
    0,00 € ; Ida, au jour de l'acte puis fin décembre, finit à 0,00 €.
  - `@negative` : paiement après l'acte au nom d'une personne qui n'a jamais détenu ce lot (cas 4) : c'est refusé et
    aucun solde ne change.
  - `@edge` : appel ordinaire de 504,00 € envoyé le 20 juin, vente confirmée le 25 : impayé, Nadia a 480,00 € et Ida
    doit 984,00 €, payé par Nadia, elle a 984,00 € et Ida doit 984,00 € ; le même envoyé le 14 juin reste à Nadia,
    envoyé le 15, il passe à Ida ; paiement du 10 juin encodé le 20, il est à Nadia ; appel payé par Ida avant la
    confirmation et inscrit au nom de Nadia, Bruno le contre-passe et le réinscrit au nom d'Ida, qui ne paie pas
    deux fois ; Nadia paie une dette après l'acte, son solde bouge, celui d'Ida non ; Ida avait déjà un lot, le
    départ de ce lot ne change pas ; donation, ni date de compromis ni procuration dans les deux décomptes ; ACP
    neuve, reprise à zéro, A2 vendu à Ida le 15 juin 2027 : 0,00 € de roulement est rendu et appelé ; paiement de
    Nadia contre-passé après la vente de son seul lot, elle en est prévenue.
  - `@security` : après l'acte, Nadia ne lit ni les pièces, ni les comptes, ni ce que doit ou paie Ida ; Ida ne lit
    pas les paiements de Nadia, et l'identifiant de l'appel de Nadia lui répond comme un appel inconnu ; Nadia lit
    son appel passé, pour zéro, sans rien qui mène au nouveau ; toutes deux lisent les mêmes dates et les mêmes
    procurations, sans aucun montant de l'autre ; toute autre lecture sous le titre clos est refusée. Défauts à
    remettre : filtrer le décompte sur le lot et non sur la personne titulaire ; ajouter à ces dates un montant de
    l'autre ; rendre `remplace_par` à Nadia ; ouvrir à Ida l'appel cité dans `remplace`.
- **Preuves** : `lecture_selon_le_cote_de_la_vente`, `roulement_permanent_seul` ; mutants M-SEC-001-5, M-R-C8-1.
- **Note** : les exemples du contrat `vendeur_appel_passe`, `acheteur_appel_passe` et `appel_ordinaire_tardif`
  servent de données de test. Le décompte de l'ancien copropriétaire, et la lecture par les deux des dates et des
  procurations retenues, sont gardés par le PO le 2026-12-26. Le décompte est à confirmer par un juriste. Le
  roulement au jour de l'acte est à confirmer par un juriste. La base du roulement rendu, l'appel tardif et le
  départ à zéro sont à confirmer par un comptable. Les charges et les écarts sont dans 6.17, une vente apprise après
  une clôture dans 6.19, les frais extraordinaires dans 6.13, l'acte rectificatif dans 6.14.

### 6.12 : Confirmer la vente
- **En tant qu'**administratrice, **je veux** confirmer l'acte que j'ai lu, **afin que** le lot change de mains une
  seule fois.
- **Exigences** : FR-043, FR-013, FR-004, FR-033, SEC-003, SEC-005, SEC-009, SEC-014, SEC-018, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.15, 2.4, 1.6, 1.15, 5.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : vente à confirmer, l'acte à lire ; constat changé depuis la lecture ; constat
  « sans pièce » ; refusé à qui a constaté ; lot pour soi ; code trop ancien. `/acp/:id` : l'annonce aux deux.
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté par Bruno, quand Sofia le lit et confirme ce constat,
  alors Ida est titulaire de A2 à cette date, le titre de Nadia se clôt, et toutes deux sont prévenues.
- **Tests** :
  - `@happy` : acte lu puis confirmé, par la route de 2.4 ; l'écran dit à Sofia, avant sa confirmation, qu'une
    erreur vue plus tard demandera un nouveau constat du syndic ; un appel ordinaire envoyé à Nadia après l'acte
    passe à Ida au même instant.
  - `@negative` : vente sans acte constaté (cas 4) ; vente sans dire quel constat est confirmé (cas 4) ; constat
    remplacé depuis la lecture, par un autre constat ou par un constat sans suite (cas 4, `etat_change`) ; Sofia
    achète le lot (cas 5, `titre_insuffisant`, exemple « lot_a_son_nom » de la route `detentions`) et reste seule
    administratrice : à chaque fois, c'est refusé, rien n'est confirmé et Nadia reste titulaire ; nouveau constat de
    Bruno, autre qu'une correction (6.33), ou constat sans suite, après la confirmation (cas 2, `etat_change`) :
    c'est refusé, Ida reste titulaire et les montants ne changent pas.
  - `@edge` : Ida n'a pas utilisé son lien, ce qui s'adresse à elle est à envoyer sur papier ; Sofia achète le lot,
    une autre administratrice, ajoutée en 1.15, confirme ; décès, avec deux héritiers en indivision, les deux
    deviennent titulaires ; Nadia détient un autre lot, elle garde son titre ; une procuration à vérifier est
    signalée, Sofia confirme quand même et les montants suivent la déclaration ; deux confirmations en même temps,
    une seule passe ; remplacement et confirmation en même temps, un seul passe et l'autre est refusé.
  - `@security` : Sofia lit cet acte et lui seul, puis plus rien une fois la confirmation donnée ; elle ne confirme
    pas une vente dont elle est l'acquéreuse ; avec un code de plus de quinze minutes, elle ne confirme pas ; un
    appel qui ne peut pas passer, rien n'est confirmé ; Ida ne voit rien avant ; Marc cède sa part de C2, sa session
    déjà ouverte ne lit plus les appels suivants ; qui a inscrit le constat, une version remplacée ou un constat
    sans suite de ce dossier ne le confirme pas (`titre_insuffisant`, exemple « constat_par_la_meme_personne » du
    contrat), même son titre clos, même comme représentante d'une société : une autre administratrice le confirme ;
    confirmation et accès de Sofia fermé, à deux connexions : la fermeture d'abord, 401 `non_connecte` et Nadia
    reste titulaire, la confirmation d'abord, elle vaut. Défauts à remettre : ne contrôler le lot à son nom qu'à la
    première inscription ; confirmer le dernier constat sans comparer l'identifiant ; lire le dernier constat avant
    de prendre le verrou de l'ACP ; faire passer les appels hors de la transaction ; garder l'état du titre en
    mémoire pendant la session ; laisser l'acte lisible après la confirmation ; lire le dernier constat seul ;
    comparer les titres, et non les personnes ; comparer à la société ; se fier à la session lue avant les verrous.
- **Preuves** : `verrou_de_l_acp`, `etat_relu_sous_le_verrou`, `qui_constate_ne_confirme_pas`,
  `la_personne_et_non_la_societe` ; mutants M-SEC-009-2, M-SEC-009-3, M-SEC-014-2, M-R-T8-1.
- **Note** : que l'administratrice lise l'acte de vente est validé par le PO. Confirmer un constat précis est décidé
  par délégation du PO. Une erreur de date ou de procuration vue ensuite se corrige en 6.33, un mauvais acheteur en
  6.14. Le module `statuts` inscrit le titulaire. Les personnes confirmées sont celles du constat (6.23). Ce que la
  confirmation revérifie est dans 6.16, les montants de chacune dans 6.11. Ce que la vente fait à la désignation
  d'un mandataire est en 6.30, et les gestes sur les fiches envoyés avec la confirmation en 6.23. L'ordre des
  titulaires après une vente est en 6.31. Les avertissements de cette route, et leurs trois tests, sont en 6.16.

### 6.28 : Effacer les coordonnées de l'acheteur
- **En tant qu'**acheteuse, **je veux** que mes coordonnées ne servent qu'à m'inscrire, **afin qu'**elles ne restent
  pas dans le dossier.
- **Exigences** : FR-043, FR-045, SEC-007, SEC-015, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.12
- **Couches** : domain, application, adapter, écran · **Taille** : M
- **Écran** : `/administration` : coordonnées de l'acheteur, le temps de confirmer ; effacées après quatre-vingt-dix
  jours, et à qui les redemander ; courriel déjà pris.
- **Critère** : Étant donné l'adresse et le courriel d'Ida envoyés avec le constat, quand Sofia confirme, alors ils
  sont dans la fiche d'Ida et leur ligne préparée n'existe plus en base.
- **Tests** :
  - `@happy` : coordonnées lues par Sofia jusqu'à la confirmation, puis plus du tout.
  - `@negative` : lecture de ces coordonnées par Bruno, Nadia ou le notaire (cas 1) : c'est refusé, et rien ne
    change.
  - `@edge` : sans confirmation, elles se lisent au quatre-vingt-dixième jour du constat qui les porte et sont
    effacées au quatre-vingt-onzième ; courriel d'Ida déjà sur la fiche d'une autre personne, la vente se confirme
    et Ida est inscrite sans courriel ; Ida est cette personne, Sofia vise sa fiche et la vente se confirme.
  - `@security` : un courriel préparé ne remplace pas celui d'une personne déjà inscrite ; aucun journal ne contient
    ces coordonnées. Défauts à remettre : garder les coordonnées après la confirmation ; compter les
    quatre-vingt-dix jours depuis l'ouverture de la vente ; écrire le courriel préparé dans la fiche existante.
- **Note** : décidé par délégation du PO. Un constat remplacé ou dit sans suite les efface aussi (6.15).

### 6.23 : Confirmer les personnes du constat
- **En tant que** copropriétaire, **je veux** que seules les personnes du constat deviennent titulaires, **afin
  que** la confirmation dise la même chose que l'acte.
- **Exigences** : FR-013, FR-043, SEC-009, SEC-014, SEC-020
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.28, 1.22
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/administration` : personnes du constat à confirmer, fiche neuve ou connue ; refus qui ne dit pas qui
  diffère et renvoie au syndic.
- **Critère** : Étant donné un constat qui nomme Ida, avec son courriel, quand Sofia confirme une autre personne, un
  autre droit ou un autre courriel, alors c'est refusé et Nadia reste titulaire.
- **Tests** :
  - `@happy` : Ida confirmée avec sa fiche neuve ; Ida déjà connue, sa fiche citée par le constat ; Bruno lit
    ensuite la fiche retenue.
  - `@negative` : une personne en plus, en moins, ou autre ; une autre part ; un usufruit au lieu de la pleine
    propriété ; une autre fiche au même nom ; un autre courriel (cas 4, `regle_non_respectee`, exemple
    « autre_personne » de la route `detentions`) : à chaque fois, c'est le même refus, rien n'est confirmé et
    personne n'est prévenu.
  - `@edge` : majuscule, accent, espace, trait d'union ou apostrophe, droite ou courbe, qui diffère dans le nom,
    accepté, une lettre, refusé ; majuscules du courriel, acceptées ; courriel du constat déjà pris par une autre
    personne, fiche neuve sans courriel acceptée ; constat sans courriel, la fiche neuve n'en reçoit pas ; fiche
    déjà inscrite sans courriel, acceptée ; nom corrigé par la commande pendant la confirmation, l'un passe après
    l'autre et la confirmation relit le nom ; constat confirmé et courriel d'une personne nommée changé, à deux
    connexions : la confirmation d'abord, la personne en est prévenue dans cette ACP aussi ; le courriel d'abord, la
    confirmation compare au nouveau, et refuse s'il n'est pas celui du constat ; constat remplacé pendant que la
    confirmation attend une fiche, refusé (409 `etat_change`) ; deux confirmations, dans deux ACP, nomment les deux
    mêmes personnes dans l'ordre inverse : les deux passent, sans blocage ; vente confirmée et PV signé dans la même
    ACP, avec les mêmes personnes : les deux passent, sans blocage.
  - `@security` : le refus ne dit pas quelle personne diffère ; Bruno ne lit pas la fiche retenue avant la
    confirmation, ni dans un refus ; Sofia parmi les personnes du constat, elle ne le confirme pas, même avec
    d'autres acheteurs. Défauts à remettre : comparer le nombre de personnes ; vérifier la première seule ; comparer
    les personnes sans leurs droits ni leurs parts ; accepter toute fiche au même nom ; comparer à la lettre près ;
    accepter un courriel envoyé à la confirmation ; nommer la personne dans le refus ; ne regarder que la première
    personne pour savoir si le lot est à elle ; ne prendre que l'ACP ; comparer une fiche lue avant son verrou ;
    relire le constat avant les verrous ; verrouiller les fiches du nouveau constat après l'ACP ; verrouiller les
    fiches dans l'ordre de la demande ; prendre l'ACP avant les fiches à la signature d'un PV ; y suivre l'ordre du
    PV.
- **Note** : décidé par délégation du PO. La même règle vaut pour un transfert rectificatif et pour une correction
  (6.14, 6.20). Le gate ne compare ni les droits, ni les parts, ni l'écriture d'un nom : ces tests le prouvent.
  Après un refus, rien n'est écrit : chaque test à deux connexions se joue dans les deux ordres, sur PostgreSQL.

### 6.30 : Finir la désignation d'un mandataire
- **En tant qu'**indivisaire, **je veux** que la désignation de notre mandataire finisse quand le lot change de
  mains, **afin que** le lot suive ses titulaires.
- **Exigences** : FR-013, FR-043, FR-033, FR-045, SEC-003, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.23, 3.13, 4.7, 5.6
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/lots` : participation de nouveau suspendue, et comment la rétablir ; titulaire seul, sans
  mandataire.
- **Critère** : Étant donné C2 détenu par Ève et Marc, avec Ève pour mandataire, quand Sofia confirme le 25 juin la
  vente de la part d'Ève à Lin, faite le 15, alors la désignation est finie au 15 juin, et la participation de C2
  est suspendue jusqu'à une nouvelle désignation.
- **Tests** :
  - `@happy` : Ève et Marc vendent tout C2 à Ida et Lin : la désignation est finie ; Marc rachète la part d'Ève :
    elle est finie, et Marc, seul titulaire, vote sans désignation ; une nouvelle désignation s'inscrit ensuite pour
    le lot resté partagé.
  - `@negative` : la désignation d'Ève finie et C2 resté partagé, Ève vote pour ce lot, puis Marc sans être désigné
    (cas 1) : à chaque fois, c'est refusé et aucune voix n'est notée.
  - `@edge` : Marc vend sa part et Ève, mandataire, reste : la désignation continue ; mandataire jamais titulaire :
    elle continue tant qu'un de ceux qui l'ont donnée reste titulaire d'un lot partagé, et finit avec le dernier ;
    un appel ordinaire parti le 20 juin au nom d'Ève passe à Marc, premier titulaire inscrit, à la confirmation du
    25 ; Ève vend sa part, puis la rachète : la désignation ne reprend pas ; constat confirmé et mandataire du même
    lot inscrit, envoyés ensemble : ceux qui ont donné la désignation sont les titulaires au jour de l'inscription,
    dans les deux ordres, et sa fin est juste ; constat confirmé qui finit une désignation, et effacement de ce
    mandataire, envoyés ensemble : aucun blocage, l'effacement d'abord est refusé (exemple « mandataire_de_lot » du
    contrat), et refait après la confirmation, il passe.
  - `@security` : la vente confirmée, l'ancien mandataire ne vote plus et ne reçoit plus d'appel pour C2, même si
    personne ne l'a remplacé. Défauts à remettre : oublier l'un des trois cas ; ne regarder que le mandataire ;
    finir à tout transfert ; finir au jour de la confirmation ; laisser l'appel à une désignation finie ; calculer
    sur les titulaires du jour ; ne lire que les détentions en vigueur ; prendre pour auteurs de la désignation les
    titulaires du jour d'effet ; lire les titulaires avant le verrou de l'ACP ; verrouiller la fiche du mandataire
    après l'ACP.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Trois cas finissent une désignation : aucun de
  ceux qui l'ont donnée n'est encore titulaire ; un seul titulaire reste, sans droit partagé ; le mandataire était
  titulaire et ne l'est plus. Une seule fonction le calcule. Un vote émis entre l'acte et la confirmation, et une
  procuration donnée par ce mandataire, sont deux questions ouvertes du groupe B. La même fin après une correction se
  prouve en 6.20 et en 6.21, après un acte rectificatif en 6.14. L'ordre des titulaires est en 6.31.

### 6.16 : Revérifier un constat avant de le confirmer
- **En tant qu'**administratrice, **je veux** que ma confirmation relise le constat, **afin de** savoir s'il tient
  encore.
- **Exigences** : FR-043, FR-016, FR-013, SEC-002, SEC-009, SEC-014, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions` et `POST /acps/{acp}/reprise`
- **Après** : 6.12, 2.8, 2.9, 4.5, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/administration` : avertissement : assemblée oubliée et son jour, correction qui attend sur le lot,
  aucune pièce ; confirmation refusée, avec sa raison et qui doit agir : reprise absente, reprise corrigée,
  détention plus récente.
- **Critère** : Étant donné le constat du 15 juin et une assemblée du 20 mai inscrite après lui, quand Sofia
  confirme, alors un avertissement dit le jour de cette assemblée, et si Sofia continue, Ida est titulaire,
  l'assemblée se note « non traitée » et le calcul se fait comme sans procuration.
- **Tests** :
  - `@happy` : assemblée du 20 mai « non traitée », les 800,00 € qu'elle a votés restent à Nadia ; constat remplacé
    par Bruno, avec la procuration pour le 20 mai, puis confirmé ; reprise corrigée, ou première reprise inscrite,
    pendant qu'un constat attend, acceptée, puis la vente se confirme ; reprise inscrite à zéro après un refus, la
    même confirmation passe, 0,00 € de roulement est rendu et appelé.
  - `@negative` : reprise corrigée après le constat, l'acte est désormais du même jour ou d'avant (cas 4,
    `regle_non_respectee`, exemple « avant_la_reprise » de la route `detentions`) ; ACP sans reprise, le refus dit
    de l'inscrire, même à zéro (cas 4, exemple « reprise_absente ») ; transfert daté d'avant la détention en cours,
    inscrite depuis le constat (cas 4, exemple « avant_la_detention ») : à chaque fois, la confirmation est refusée
    et Nadia reste titulaire ; vente confirmée, puis reprise corrigée (cas 2, `regle_non_respectee`, exemple
    « vente_confirmee » du contrat) : c'est refusé, et ni la reprise, ni les soldes ne changent ; Ida, citée par le
    constat, effacée depuis : la confirmation est refusée (cas 3, `regle_non_respectee`, exemple « fiche_effacee »
    de la route `detentions`), Nadia reste titulaire, et Bruno remplace le constat.
  - `@edge` : assemblée inscrite après le constat et tenue le jour même du compromis ou de l'acte, l'avertissement
    se rend ; tenue le 12 mars ou le 16 juin, aucun ; donation sans compromis, aucun pour une assemblée ; constat
    sans pièce, l'avertissement le dit ; Sofia renonce, Nadia reste titulaire et Bruno peut refaire le constat ;
    détention commencée le jour même de l'acte, la vente se confirme ; reprise corrigée et confirmation envoyées
    ensemble : la reprise d'abord, la confirmation relit les dates, la confirmation d'abord, la correction est
    refusée.
  - `@security` : l'avertissement dit à Sofia le jour de l'assemblée, et rien d'autre : ni son contenu, ni une
    procuration, et la séance lui reste fermée ; constat remplacé et fiche d'Ida effacée avant la même
    confirmation : le refus est « fiche_effacee » ; assemblée du 20 mai pas traitée : au premier envoi, 409
    `avertissement_a_lire` (exemple « confirmation » du contrat) et rien n'est écrit ; au second, avec l'empreinte,
    la vente confirmée et sa trace s'écrivent ensemble ; une autre assemblée inscrite entre les deux envois :
    l'avertissement revient (règle commune : 1.35). Défauts à remettre : ne vérifier les dates et les assemblées
    qu'au constat ; confirmer sans reprise en comptant zéro ; relire la reprise avant de prendre le verrou de
    l'ACP ; rendre à Sofia l'assemblée entière dans l'avertissement ; ne regarder la fiche qu'au constat ; répondre
    `etat_change` ; contrôler la version d'abord ; écrire dès le premier envoi ; croire une empreinte sans tout
    relire.
- **Note** : décidé par délégation du PO. Que Sofia lise le jour de cette assemblée est gardé par le PO le
  2026-12-26. Qu'une reprise ne se corrige plus après une vente est gardé aussi, à confirmer par un comptable.

### 6.17 : Partager les charges au jour de la jouissance
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** ne porter que les charges de mes jours, **afin que**
  mon écart de clôture soit le mien.
- **Exigences** : FR-043, FR-035, FR-031, SEC-001
- **Points d'API** : aucun nouveau, ceux de 5.8 et 5.9
- **Après** : 6.11, 5.9, 5.17
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : chaque charge, sa date ou sa période, les jours portés ; écart de Nadia, écart
  d'Ida.
- **Critère** : Étant donné 1 760,00 € de charges pour A2 en 2027 et la jouissance le 15 juin, quand l'exercice se
  ferme, alors Nadia porte 165 jours sur 365, soit 795,62 €, et Ida 964,38 € : leurs écarts, 164,38 € et -4,38 €,
  font les 160,00 € du lot.
- **Tests** :
  - `@happy` : les deux lignes « après la clôture » de la table de FR-043 ; chacune lit dans sa part les dates, la
    période et le calcul de chaque charge.
  - `@negative` : part de vendeur ou d'acheteur envoyée par l'écran (cas 4, `champ_invalide`) : c'est refusé et le
    partage calculé ne change pas ; jouissance le 1er juillet : une facture sans période du 30 juin ne va pas à Ida,
    une facture du 1er juillet ne va pas à Nadia.
  - `@edge` : jouissance le 1er juillet, Nadia porte 181 jours sur 365, 872,77 €, et Ida 887,23 €, le roulement
    restant dû au 15 juin ; la facture du 30 juin est entière à Nadia, celle du 1er juillet entière à Ida ; facture
    de 100,07 € pour juin 2027, jouissance le 16 juin : la part de A2 est de 16,01 €, quinze jours chacune, soit un
    demi-centime à partager ; Nadia porte 8,01 €, le demi-centime arrondi au-dessus, et Ida le reste, 8,00 € ; note
    de crédit de -100,07 € sur cette facture : -8,01 € pour Nadia et -8,00 € pour Ida, et la facture et sa note
    ensemble font 0,00 € pour chacune ; vente le 15 février 2028, avant la clôture de 2027, Nadia a 480,00 € puis
    640,00 €, Ida reste à -480,00 € ; reprise en cours d'année, puis vente en décembre, Nadia reçoit 480,00 € et non
    544,00 €, et à la clôture les 64,00 € d'avant la reprise sont à Nadia. Au hasard : la part du vendeur et celle
    de l'acheteur font toujours celle du lot ; ACP neuve, reprise à zéro (cas g de FR-043) : à la clôture, Nadia
    reçoit 164,38 €, Ida doit 4,38 €, le roulement est à 0,00 € et la réserve à 600,00 €.
  - `@security` : Ida ne lit pas l'écart de Nadia, ni Nadia celui d'Ida ; toutes deux lisent les mêmes dates.
    Défauts à remettre : rendre l'écart du lot entier aux deux ; partager au jour de l'acte au lieu du jour de la
    jouissance ; ignorer une part envoyée au lieu de la refuser ; arrondir les deux parts, chacune de son côté.
- **Preuves** : `jour_de_jouissance_compris`, `partage_au_jour_de_la_jouissance`, `acheteur_a_le_reste` ; mutants
  M-R-C13-1, M-R-C13-2, M-R-C13-3.
- **Note** : les exemples du contrat `vendeur_apres_cloture`, `acheteur_apres_cloture`,
  `vendeur_vente_avant_cloture` et `acheteur_vente_avant_cloture` servent de données de test. Les frais d'un procès,
  quand le lot est vendu, sont en 6.45. Décidé par délégation du PO. Le jour de la jouissance est à confirmer par un
  juriste, l'arrondi du partage et les deux écarts par un comptable.

### 6.20 : Corriger les premiers titulaires avant la reprise
- **En tant que** copropriétaire, **je veux** que le bon titulaire soit inscrit depuis le début, **afin que** la
  reprise se fasse à son nom.
- **Exigences** : FR-043, FR-004, FR-013, FR-046, SEC-003, SEC-007, SEC-009, SEC-014, SEC-018, SEC-020, SEC-027,
  SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes`, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.30, 2.8, 3.3, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : dossier de correction, motif ou « motif non donné », pièce ou « sans pièce », bons
  titulaires et parts ; en attente, remplacée, sans suite. `/administration` : correction à confirmer, avec le jour
  de la première inscription, calculé et pas à retaper, sans le motif.
- **Critère** : Étant donné A2 inscrit à Ida au lieu de Nadia, avant la reprise, quand Bruno constate la correction
  avec sa pièce, et que Sofia la confirme, alors Nadia détient A2 depuis la première inscription, aucun montant ne
  bouge, et toutes deux sont prévenues (cas a de FR-043).
- **Tests** :
  - `@happy` : dossier de correction, sans compromis, ni acte, ni jouissance, ni procuration ; puis la reprise
    inscrit -25,00 € à Nadia ; l'avertissement se rend à Bruno (1.35), qui confirme ; correction remplacée, dite
    sans suite, puis constatée de nouveau.
  - `@negative` : une date d'acte ou un compromis en plus (cas 4, `champ_invalide`) ; un autre jour d'effet envoyé à
    la confirmation (cas 4, exemple « effet_different » de la route `detentions`) ; titulaires changés par Sofia
    sans constat (cas 4, `regle_non_respectee`, exemple « lot_deja_detenu » du contrat) ; constat de Bruno, son
    mandat échu (cas 1) : à chaque fois, c'est refusé, Ida reste titulaire et personne n'est prévenu.
  - `@edge` : sans pièce ni motif : le même avertissement dit aussi qu'aucune pièce n'est jointe, une ligne sous le
    champ dit le motif absent, et le constat porte « sans pièce » et « motif non donné » ; Ève et Marc, une demie
    chacun, deviennent trois quarts et un quart : aucun montant ne bouge et C2 reste au nom d'Ève (cas f) ;
    mandataire de C2 retiré des titulaires, il perd ce rôle et l'appel suivant est au premier titulaire inscrit ;
    mandataire jamais titulaire, tous ceux qui l'ont désigné remplacés, il perd ce rôle aussi ; une seconde
    correction remet les premiers titulaires, la désignation ne reprend pas ; correction refaite, la dernière
    compte ; le même jour d'effet envoyé, ou aucun, accepté ; correction de A2 après sa division, A2a et A2b
    suivent ; A2b corrigé à part, puis A2 : A2a change, A2b garde les siens ; remplacement et confirmation envoyés
    ensemble, un seul passe et l'autre reçoit `etat_change` ; correction confirmée et courriel d'un titulaire nommé
    changé, à deux connexions, même résultat qu'en 6.23.
  - `@security` : Sofia lit la pièce et les bons titulaires jusqu'à sa confirmation, jamais le motif ; elle ne
    confirme ni une correction pour un lot à elle, ni celle qu'elle a constatée, ni avec un code de plus de quinze
    minutes ; ni Lin, ni Paul ne sont prévenus ; une écriture échoue au milieu, rien n'a changé ; constat de
    correction et accès de Bruno fermé, envoyés ensemble : comme en 6.10. Défauts à remettre : regarder si le lot a
    changé de mains, au lieu de regarder s'il a un titulaire ; rendre à Sofia le constat entier ; prendre le jour
    envoyé ; laisser la pièce ouverte après ; ne vérifier le code que pour une vente ; oublier de prévenir la
    personne remplacée ; une transaction par effet ; ne regarder que le mandataire ; relire ceux qui l'ont désigné
    dans les détentions corrigées ; calculer la fin d'une désignation sur les seules détentions en vigueur ; ne
    prendre que l'ACP à la confirmation.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Que Sofia lise la pièce et les titulaires
  d'une correction est gardé par le PO le 2026-12-26. Une correction ne fige pas la reprise. Les montants d'après la
  reprise sont en 6.21. L'ordre des titulaires après une correction est en 6.31.

### 6.21 : Corriger les premiers titulaires après la reprise
- **En tant que** copropriétaire inscrite trop tard, **je veux** que le solde, les appels et les charges me
  reviennent, **afin de** porter ma part et elle seule.
- **Exigences** : FR-043, FR-034, FR-033, FR-045, SEC-001, SEC-003, SEC-007, SEC-009, SEC-018, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`, `GET /moi/donnees`
- **Après** : 6.20, 6.11, 5.9, 3.4, 6.16, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/comptes` : avoir de la personne remplacée, à rembourser, et la question du compte d'où
  l'argent venait. `/moi` : Ida lit ses paiements et son avoir, sans plus d'accès à l'ACP. `/acp/:id/ma-part` :
  Nadia, sa dette et pourquoi. `/acp/:id/lots` : trop tard, et quoi faire.
- **Critère** : Étant donné 25,00 € dus au départ, un appel de 504,00 € et 529,00 € payés par Ida, quand la
  correction pour Nadia est confirmée, alors Ida a 529,00 € d'avoir, Nadia doit 529,00 €, et le roulement reste à
  6 000,00 € (cas b de FR-043).
- **Tests** :
  - `@happy` : suite du cas b : Bruno rembourse 529,00 € à Ida, la trésorerie passe de 18 150,00 € à 17 621,00 €,
    Nadia paie, puis 2027 se ferme : Nadia a porté 1 881,00 €, soit 25,00 € de départ, 1 760,00 € de charges et
    96,00 € de réserve, et Ida est à 0,00 € (cas c).
  - `@negative` : correction après la clôture (cas 2, exemple « correction_exercice_clos » de la route `transfert`),
    ou après un transfert confirmé de A2 ou de A2b né de lui (cas 2, exemple « correction_transfert_confirme ») ;
    correction constatée avant une clôture, confirmée après (cas 2, exemple « correction_trop_tard » de la route
    `detentions`) ; correction « à refaire » confirmée telle quelle (cas 4, exemple « a_refaire ») : à chaque fois,
    c'est refusé et ni les titulaires, ni un solde ne changent.
  - `@edge` : 529,01 € remboursés à Ida, après avertissement (5.14) : Ida doit 0,01 € ; vente de A2 confirmée
    pendant qu'une correction de A2 attend, après avertissement : la correction est « à refaire » ; les 529,00 €
    venaient du compte de Nadia : Bruno contre-passe et réinscrit, 0,00 € chacune (cas d) ; avoir de départ de
    200,00 € déjà remboursé à Ida : Nadia a 200,00 € et Ida doit rendre 200,00 € (cas e) ; transfert confirmé d'un
    autre lot, la correction de A2 passe ; clôture d'avant l'inscription du lot, la correction passe ; numéros G1 et
    G2 échangés, chacun a son constat ; les votes et les actes déjà validés restent ; tous ceux qui ont désigné le
    mandataire de C2 remplacés, sa désignation est finie, même s'il n'a jamais été titulaire, et les votes qu'il a
    donnés restent.
  - `@security` : dès la confirmation, la session ouverte d'Ida, sans autre titre, ne lit plus l'ACP ; Ida lit dans
    « toutes mes données » ses paiements et son avoir, ni appel, ni pièce, ni nom, ni paiement de Nadia ; Nadia ne
    lit pas ceux d'Ida ; Anne, qui encode, ne rembourse pas Ida ; Ida, remplacée puis remboursée, sans titre, est
    prévenue, et elle n'ouvre pas la pièce ; vente de A2 à confirmer pendant qu'une correction de A2 attend : au
    premier envoi, 409 `avertissement_a_lire` (exemple « confirmation » du contrat) et rien n'est écrit ; au second,
    avec l'empreinte, la vente confirmée, la correction « à refaire » et sa trace s'écrivent ensemble ; un autre
    constat de correction inscrit entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : garder le titre d'Ida jusqu'à la prochaine connexion ; lire les paiements selon le lot ; faire passer
    les paiements avec les appels ; rendre ou réclamer du roulement ; oublier l'un des effets hors de la
    transaction ; exiger un titre pour prévenir ; ne regarder que le mandataire pour finir une désignation ; écrire
    dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Que la personne remplacée lise ses paiements
  et son avoir est gardé par le PO le 2026-12-26. L'exemple « personne_remplacee » du contrat sert de donnée de
  test. Le gate ne refait que le cas b : les cas a, c, d, e et f se prouvent ici et en 6.20. Trop tard pour
  corriger, on passe par 6.14, et une écriture corrective fait suivre les montants. Le constat relit la session de
  qui agit, comme en 6.20.

### 6.24 : Constater les titulaires d'un lot neuf
- **En tant que** copropriétaire, **je veux** que les titulaires d'un lot ajouté passent par un constat, **afin
  que** deux personnes les aient lus.
- **Exigences** : FR-012, FR-013, FR-043, SEC-009, SEC-014, SEC-018, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST
  /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.21, 2.11, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/lots` : lot sans titulaire, qui attend le constat du syndic. `/administration` : ses
  titulaires à confirmer, et le jour d'effet de l'acte, calculé et pas à retaper.
- **Critère** : Étant donné un lot neuf ajouté à l'acte de base après le premier titre de syndic, quand Bruno
  constate ses titulaires et que Sofia les confirme, alors le lot a ses titulaires depuis l'effet de l'acte, et
  l'appel suivant peut partir.
- **Tests** :
  - `@happy` : lot oublié, ajouté par une correction de l'acte (exemple « correction_lot_sans_titulaire » du
    contrat) ; lot neuf d'un acte modificatif.
  - `@negative` : titulaires inscrits par Sofia sans constat (cas 4, `regle_non_respectee`, exemple
    « lot_ne_d_une_correction » de la route `detentions`) : c'est refusé, et le lot reste sans titulaire.
  - `@edge` : constat sans pièce, inscrit après avertissement, « sans pièce » ; après une clôture, accepté, et
    l'exercice clos ne change pas ; mandat de Bruno échu, le lot attend le constat du syndic suivant ; titre de
    Bruno clos depuis, la même règle vaut ; lot qui a reçu ses titulaires, une seconde correction suit les limites
    de 6.21, comptées depuis son inscription.
  - `@security` : Sofia ne confirme pas un lot neuf pour elle, ni avec un code de plus de quinze minutes ; le
    constat et l'acte qui retire ce lot envoyés ensemble, l'un passe après l'autre ; titulaires d'un lot neuf
    constatés sans pièce : au premier envoi, 409 `avertissement_a_lire` (exemple « vente_ou_correction » du contrat)
    et rien n'est écrit ; au second, avec l'empreinte, le constat et sa trace s'écrivent ensemble ; la pièce retirée
    ou une autre personne nommée entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à
    remettre : regarder seulement si le lot a des titulaires ; refuser ce constat après une clôture ; lire le titre
    de syndic en cours seul ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : décidé par délégation du PO. Ce constat relit la session de qui agit, comme tout constat : 6.10.

### 6.18 : Clore quand une vente attend
- **En tant que** syndic, **je veux** savoir ce qui attend encore avant de clore, **afin de** choisir de le régler
  d'abord ou de fermer l'exercice ainsi.
- **Exigences** : FR-035, FR-043, SEC-001, SEC-009, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/exercices/{exercice}/cloture`
- **Après** : 6.15, 6.16, 6.17, 6.21, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/comptes` : avertissement avant de clore, une seule liste : brouillon, vente, correction,
  chacune nommée, avec quoi faire.
- **Critère** : Étant donné l'acte du 15 juin 2027 constaté et pas confirmé, quand Bruno clôt 2027 le 15 mars 2028,
  alors un avertissement nomme la vente, avec son lot et ses deux dates, et si Bruno continue, 2027 se ferme et la
  vente attend toujours.
- **Tests** :
  - `@happy` : la vente confirmée, la clôture passe sans avertissement et partage l'exercice ; close après
    avertissement, puis vente confirmée : l'écriture corrective remet chacune au solde qu'elle aurait eu (6.19) ;
    constat dit sans suite, la clôture passe sans avertissement avec Nadia pour seule titulaire.
  - `@negative` : correction des premiers titulaires marquée « à refaire » par la clôture, confirmée telle quelle
    (cas 4, exemple « a_refaire » de la route `detentions`) ; constat de correction envoyé après la clôture (cas 2,
    exemple « correction_exercice_clos » de la route `transfert`) ; clôture d'un exercice alors que le précédent est
    ouvert (cas 4, exemple « dans_l_ordre ») : à chaque fois, c'est refusé et aucun solde ne change.
  - `@edge` : clôture du 15 mars 2028, la vente est nommée : acte du 15 juin 2027 ; jouissance le 1er décembre 2027
    et acte le 15 janvier 2028 ; acte du 15 février 2028 ; elle ne l'est pas : acte et jouissance le 16 mars 2028 ;
    vente ouverte sans aucun constat ; brouillon, vente et deux corrections : un seul avertissement, quatre lignes ;
    correction d'une vente confirmée, elle se confirme encore après la clôture ; clôture et constat envoyés
    ensemble : la clôture d'abord, elle passe et 2027 ne change plus, le constat d'abord, l'avertissement le nomme ;
    clôture et confirmation envoyées ensemble : la confirmation d'abord, la clôture partage l'exercice, la clôture
    d'abord, la confirmation ajoute son écriture ; correction de titulaires et clôture envoyées ensemble : la
    clôture d'abord, le constat est refusé, le constat d'abord, la clôture avertit et le marque « à refaire » ; cent
    essais de chaque paire, aucun blocage et jamais un autre résultat.
  - `@security` : une vente d'une autre ACP n'est jamais nommée ; vente de A2 à confirmer : au premier envoi, 409
    `avertissement_a_lire` (exemple « cloture » du contrat) et rien n'est écrit ; au second, avec l'empreinte, la
    clôture et sa trace s'écrivent ensemble ; un autre constat inscrit entre les deux envois : l'avertissement
    revient (règle commune : 1.35). Défauts à remettre : prendre un verrou sur la vente au lieu de l'ACP ; lire les
    constats avant de prendre le verrou ; ne regarder que le jour de l'acte ; chercher les ventes sans regarder
    l'ACP ; oublier les corrections dans la liste ; garder une correction de titulaires confirmable après la
    clôture ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `cloture_attend_la_jouissance` ; mutant M-R-C20-2.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Les autres gestes envoyés ensemble se
  prouvent là où ils naissent : deux inscriptions en 2.4, reprise et clôture en 5.17, constat et confirmation en
  6.12, reprise et confirmation en 6.16. La correction d'une vente confirmée est en 6.33.

### 6.19 : Confirmer un acte appris après une clôture
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** qu'une vente apprise tard donne les mêmes soldes
  qu'une vente connue à temps, **afin que** chacun porte sa part sans rouvrir un exercice clos.
- **Exigences** : FR-043, FR-035, FR-033, SEC-001, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions` et `GET /acps/{acp}/ma-part`
- **Après** : 6.18, 6.32
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : exercice déjà clos, jour où le partage commence, les deux côtés.
- **Critère** : Étant donné l'acte et la jouissance du 15 juin 2027, 11 000,00 € de charges et 2027 clos le 15 mars
  2028, quand Sofia confirme le 20 mars, alors Ida est titulaire au 15 juin 2027, l'écart de 2027 reste de 160,00 €
  à Nadia, l'appel de 504,00 € de 2028 passe à Ida, et l'écriture corrective de 1 012,38 € s'ajoute : Nadia a
  2 156,38 € et Ida doit 1 996,38 €.
- **Tests** :
  - `@happy` : l'exemple chiffré de FR-043, ses deux colonnes et ses totaux : confirmée le 10 mars, 1 512,00 €
    d'appels passent et aucune écriture ne naît ; confirmée le 20, 504,00 € passent et l'écriture fait le reste ;
    les soldes sont les mêmes, et les totaux de l'ACP restent à 18 750,00 € des deux côtés.
  - `@negative` : facture de 500,00 € sans période, datée du 10 décembre 2027 et inscrite en 2028 : ses 80,00 € ne
    vont pas à Nadia, et datée du 14 juin 2027, pas à Ida ; confirmation du 20 mars qui citerait un partage ou un
    exercice choisi par l'écran (cas 4, `champ_invalide`) : c'est refusé, Nadia reste titulaire et 2027 ne change
    pas ; après la confirmation, nouvelle clôture de 2027, refusée (cas 2), et son écart reste le même.
  - `@edge` : les cas 1, 2, 3a, 3b et 5 du tableau de FR-043, avec 11 000,00 € de charges : écarts, lignes
    d'écriture, soldes juste après la confirmation et après la clôture qui suit ; les mêmes avec 12 500,00 €, leurs
    écarts : cas 1, Nadia 55,89 € et Ida -135,89 €, cas 2, 3a et 5, Nadia -80,00 €, cas 3b, Nadia 89,86 € et Ida
    -169,86 €, et leurs lignes : 1 143,89 € au cas 2, 169,86 € au cas 3a, 1 143,89 € puis 2 096,00 € au cas 5 ; dans
    chaque cas, les 480,00 € de roulement changent de main une seule fois, dans le plus ancien exercice ouvert ;
    facture de 500,00 € sans période, inscrite en 2028 : datée du 10 décembre 2027, ses 80,00 € sont à Ida, datée du
    14 juin 2027, à Nadia.
  - `@security` : Nadia et Ida lisent toutes deux l'exercice déjà clos et le jour où le partage commence, et chacune
    sa ligne d'écriture, sans aucun montant de l'autre ; la clôture de 2027 et ses appels ne se modifient pas en
    base. Défauts à remettre : refaire l'écart d'un exercice clos ; faire passer un appel d'un exercice clos ;
    rendre le roulement une fois par exercice ; dater une charge du jour où elle est inscrite ; montrer à l'une
    l'écart ou la ligne de l'autre ; laisser à la vendeuse ce que l'acheteuse devait.
- **Preuves** : `roulement_change_une_seule_fois` ; mutant M-R-C8-2.
- **Note** : les exemples du contrat `vendeur_acte_appris` et `acheteur_acte_appris` servent de données de test. Les
  tableaux entiers restent dans le PRD. Décidé par délégation du PO, à confirmer par un juriste et par un comptable,
  sauf l'écriture corrective, décidée par le PO le 2026-12-27 et à confirmer par un comptable ; la charge à sa vraie
  date, par un comptable. L'écriture elle-même est construite en 6.32. Le cas 4 est en 6.14, les frais
  extraordinaires en 6.13. Une vente apprise après un procès gagné est en 6.45.

### 6.25 : Rendre une note tardive à qui avait payé
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** qu'une note de crédit revienne à qui a porté la
  charge, **afin que** la vente n'y change rien.
- **Exigences** : FR-032, FR-043, FR-035, SEC-001, SEC-007
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/charges` et la clôture
- **Après** : 5.18, 6.19, 6.32
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : note tardive, sa charge d'origine, la part de chacune.
- **Critère** : Étant donné une note de 500,00 € reçue en 2028 sur la prime de 2027, et A2 vendu le 15 juin 2028,
  quand 2028 se ferme, alors les 80,00 € de A2 vont à Nadia, qui avait porté la prime (cas h de FR-043).
- **Tests** :
  - `@happy` : vente du 15 juin 2027 confirmée avant la clôture de 2027 : Nadia reçoit 36,16 € et Ida 43,84 € (cas
    i).
  - `@negative` : partage envoyé par l'écran ; note qui dépasse la charge de 2027 (cas 4 à chaque fois) : à chaque
    fois, c'est refusé et aucun solde ne change.
  - `@edge` : même vente, apprise après la clôture de 2027 : l'écriture corrective a refait le partage, Nadia reçoit
    36,16 € et Ida 43,84 € (cas j) ; note sur une charge de la réserve, personne ne reçoit rien ; Nadia n'a plus de
    lot, son avoir se lit et se rembourse ; note de -100,07 € sur la facture de juin 2027 de 100,07 €, jouissance le
    16 juin : -8,01 € à Nadia et -8,00 € à Ida, le même partage que la facture, au signe près.
  - `@security` : Ida ne lit pas la part de Nadia, ni Nadia celle d'Ida ; l'écart de 2027 ne se modifie pas en base.
    Défauts à remettre : rendre la note aux titulaires du jour ; lire le partage de la clôture sans l'écriture
    corrective qui l'a suivie ; montrer à l'une la part de l'autre.
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Une facture tardive suit sa vraie date :
  cela se prouve en 6.19.

### 6.26 : Suivre les comptes d'un lot divisé ou corrigé
- **En tant que** copropriétaire d'un lot divisé, **je veux** que chaque nouveau lot porte sa part, **afin que** le
  total du lot d'origine reste juste.
- **Exigences** : FR-004, FR-012, FR-033, FR-035, FR-043, SEC-001, SEC-007, SEC-029
- **Points d'API** : aucun nouveau, ceux de 2.1, 5.6, 5.8 et 5.9
- **Après** : 6.17, 6.21, 6.32, 2.11, 1.35
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` et `/acp/:id/lots` : lot d'origine et lots nés de lui, ce qui reste à l'un et
  commence aux autres ; quotités corrigées et ligne d'écriture. `/administration` : avertissement avant de valider
  l'acte corrigé.
- **Critère** : Étant donné A2 divisé le 1er juillet 2027 en A2a, 100 quotités, et A2b, 60, quand le trimestre
  suivant est appelé, alors A2a reçoit 315,00 € et A2b 189,00 €, et l'appel déjà parti reste à A2, au nom de Nadia.
- **Tests** :
  - `@happy` : Nadia vend A2b à Ida le 15 septembre, 180,00 € de roulement changent de main ; à la clôture, 175,29 €
    sont rendus à Nadia et 15,29 € réclamés à Ida, soit 160,00 € en tout ; quotités de A2 corrigées après une
    clôture : l'avertissement se rend (exemple « quotites_corrigees » du contrat), Rosa confirme, et la trace reste
    avec l'acte.
  - `@negative` : constat de la vente de A2b daté d'avant la division (cas 4) ; correction des premiers titulaires
    de A2 après la vente de A2b (cas 2) ; montant d'écriture envoyé par l'écran (cas 4, `champ_invalide`) : à chaque
    fois, c'est refusé et ni un titulaire, ni un solde ne changent.
  - `@edge` : A2 saisi à 106 quotités au lieu de 160, corrigé après le premier appel de 2027, qui demandait 15,90 €
    de réserve au lieu de 24,00 € : dès la validation, l'écriture corrective réclame 8,10 € à A2 et rend 8,10 € aux
    lots saisis trop haut ; à la clôture, A2 porte 1 760,00 € sur 11 000,00 €, et 96,00 € de réserve sur l'année ;
    la même erreur vue après la clôture de 2027 : A2 a porté 1 166,00 € et 63,60 €, l'écriture lui réclame 626,40 €
    et les rend aux lots saisis trop haut, et l'exercice clos ne change pas ; numéro de lot corrigé seul : ni
    avertissement, ni écriture ; A2 renuméroté A3, le solde de Nadia ne change pas ; les appels, les transferts
    confirmés et les votes d'avant restent.
  - `@security` : Ida lit le décompte de A2b depuis son acte, et rien de A2, ni de A2a ; les appels d'avant ne se
    modifient pas en base. Défauts à remettre : partager l'année entière selon les nouvelles quotités ; faire passer
    le solde de A2 aux nouveaux lots ; ouvrir A2 à qui détient un lot né de lui ; laisser fausse la part de réserve
    déjà appelée.
- **Note** : décidé par délégation du PO. L'écriture après une clôture est décidée par le PO le 2026-12-27. Les deux
  exemples de la saisie corrigée sont à confirmer par un comptable. Le roulement d'une vente déjà confirmée ne se
  recalcule pas : c'est une limite de la 0.1.0.

### 6.38 : Diviser un lot qu'un constat attend
- **En tant que** syndic, **je veux** savoir qu'un constat sera à refaire avant que le lot soit divisé, **afin que**
  la vente suive les nouveaux lots.
- **Exigences** : FR-012, FR-043, SEC-009, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/actes-de-base/{acte}/validation` et `POST
  /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.26, 6.16
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/administration` : avertissement avant de valider la division, qui conseille de confirmer d'abord.
  `/acp/:id/lots` : constat « à refaire », sur chaque lot né de la division.
- **Critère** : Étant donné A2 vendu à Ida le 15 juin 2027 et pas confirmé, quand Rosa valide après avertissement sa
  division au 1er juillet, alors A2a et A2b naissent au nom de Nadia, et le constat est « à refaire ».
- **Tests** :
  - `@happy` : vente refaite sur A2a, 100 quotités, et A2b, 60 : elle vaut au 1er juillet, 300,00 € et 180,00 € de
    roulement changent de main, et les 77,15 € de charges du 15 au 30 juin restent à Nadia.
  - `@negative` : constat « à refaire » confirmé tel quel (cas 4, exemple « a_refaire » de la route `detentions`) :
    c'est refusé et Nadia reste titulaire.
  - `@edge` : vente confirmée d'abord, la division passe sans cet avertissement et les nouveaux lots sont à Ida ;
    constat dit sans suite avant la division, aucun avertissement ; correction qui attend sur le lot divisé, la même
    règle vaut ; division et confirmation envoyées ensemble : l'une passe après l'autre, sans blocage.
  - `@security` : l'avertissement dit le lot, sans personne, ni montant ; constat en attente sur le lot divisé : au
    premier envoi, 409 `avertissement_a_lire` (exemple « quotites_corrigees » du contrat) et rien n'est écrit ; au
    second, avec l'empreinte, l'acte figé, sa trace et la marque du constat et sa trace s'écrivent ensemble ; un
    autre constat inscrit sur ce lot entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts
    à remettre : confirmer le constat sur un lot qui n'existe plus ; faire suivre le constat aux nouveaux lots sans
    le refaire ; écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Note** : décidé par délégation du PO, l'exemple à confirmer par un comptable. À part de 6.26, déjà pleine.

### 6.13 : Partager les frais extraordinaires
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** savoir qui porte les travaux votés autour de la
  vente, **afin de** ne payer que ma part.
- **Exigences** : FR-043, FR-033, FR-035, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, ceux de 5.6, 5.8 et 5.9
- **Après** : 6.19, 6.32, 5.15
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : travaux votés autour de la vente, qui les porte et pourquoi. `/acp/:id/comptes` :
  l'appel qui a changé de personne.
- **Critère** : Étant donné 800,00 € de travaux votés le 20 mai, entre le compromis et l'acte, et appelés à Nadia le
  1er juin, quand la vente est confirmée et qu'Ida avait procuration, alors les 800,00 € passent à Ida le 15 juin ;
  sans procuration, ils restent à Nadia.
- **Tests** :
  - `@happy` : les treize cas du tableau de FR-043, un test par case, chacun avec son résultat ; Nadia avait déjà
    payé ces 800,00 € : son solde est de 1 280,00 €, celui d'Ida de -1 280,00 €.
  - `@negative` : travaux partagés au jour près comme une charge ordinaire, demandés par l'écran (cas 4,
    `champ_invalide`) : c'est refusé, et le calcul ne change pas.
  - `@edge` : assemblée tenue le jour même du compromis ou de l'acte, elle compte comme tenue entre les deux ; appel
    du 20 juin pour des travaux du 12 mars, acte confirmé le 25, les 800,00 € passent de Nadia à Ida ; constat sans
    procuration le 16 juin, corrigé le 17 avec procuration, puis confirmé, les 800,00 € passent à Ida et Nadia n'en
    doit rien ; décès, travaux appelés la veille, ils restent à la succession, appelés le jour même, ils sont à
    l'héritier ; travaux appelés avant la vente et facturés après : à 9 500,00 €, Nadia reçoit 80,00 €, à
    10 500,00 €, Ida doit 80,00 €, et le roulement rendu reste de 480,00 € ; jugement du 20 décembre 2027 pour 500,00 €, sans
    appel : la clôture du 15 mars 2028 demande 80,00 € à Nadia ; accord contraire noté, aucun montant ne change ;
    cas 7 du tableau, vente confirmée après la clôture de 2027 : l'écriture corrective fait passer les 80,00 € de
    Nadia à Ida ; travaux de 800,00 € appelés en 2027 au nom de Nadia après l'acte, exercice clos, travaux pas
    terminés : l'écriture corrective le fait passer à Ida, et à la clôture de 2028 un surplus est à Ida, un manque
    lui est demandé.
  - `@security` : après un appel passé de l'une à l'autre, Nadia lit le sien pour zéro et rien de ce que doit ou
    paie Ida ; Ida lit le sien, sans savoir si Nadia avait payé ; un des appels ne peut pas passer, aucun ne passe.
    Défauts à remettre : lire l'appel selon le lot seul ; faire passer les appels un par un, hors d'une transaction.
- **Preuves** : `appel_du_jour_de_l_acte`, `procuration_de_l_acheteur` ; mutants M-R-C13-4, M-R-C13-5.
- **Note** : les données `vendeur_travaux` et `avec_procuration` du contrat servent de base. Le partage selon la
  décision et l'appel est décidé par délégation du PO, à confirmer par un juriste ; la part demandée à la clôture,
  par un juriste et par un comptable. Les frais d'un procès, quand le lot est vendu, sont en 6.45. Les cas 7 à 9 se
  jouent à la clôture du 15 mars 2028.

### 6.14 : Corriger un acheteur ou des droits après la vente
- **En tant que** syndic, **je veux** suivre un acte rectificatif, **afin que** le bon titulaire soit inscrit et
  porte ce qui lui revient.
- **Exigences** : FR-043, FR-013, FR-035, SEC-001, SEC-007, SEC-014, SEC-018, SEC-029
- **Points d'API** : aucun nouveau, ceux de 6.4, 6.10 et 2.4
- **Après** : 6.19, 6.21, 6.23, 6.30, 6.32, 1.35
- **Couches** : domain, application, écran · **Taille** : L
- **Écran** : `/acp/:id/lots` : transfert rectificatif, depuis la vente confirmée ou une correction trop tardive ;
  avertissement avant l'envoi. `/acp/:id/ma-part` : ce qui passe de l'une à l'autre, chacune sa ligne.
- **Critère** : Étant donné Ida inscrite à la place de Lin, quand Bruno constate l'acte rectificatif du 1er
  septembre et que Sofia le confirme, alors Lin détient A2 à partir de ce jour, 480,00 € de roulement sont rendus à
  Ida et 480,00 € sont dus par Lin, et les charges et les appels depuis l'acte d'origine passent à Lin.
- **Tests** :
  - `@happy` : nouveau transfert sans compromis, avec l'acte rectificatif comme pièce ; la vente d'origine reste
    lisible, inchangée ; Ida et Lin sont prévenues ; l'avertissement « acte rectificatif » se rend à Bruno, qui
    confirme.
  - `@negative` : nouveau constat envoyé sur la vente déjà confirmée (cas 2, `etat_change`), hors correction de
    6.33 ; montant d'écriture envoyé par l'écran (cas 4, `champ_invalide`) : à chaque fois, c'est refusé, Ida reste
    titulaire et la vente d'origine ne change pas.
  - `@edge` : l'appel de 504,00 € envoyé le 20 juin passe à Lin ; acte rectificatif sans sa pièce : le même
    avertissement le dit aussi, et le constat se marque « sans pièce » ; cas 4 du tableau de FR-043, acte
    rectificatif du 1er septembre 2027 confirmé le 20 mars 2028, 2027 clos : les écarts de 2027 restent de 164,38 €
    à Nadia et de -4,38 € à Ida, Lin n'en a pas ; l'écriture corrective rend 1 012,38 € à Ida et les réclame à Lin ;
    Nadia a 1 148,38 €, Ida 1 008,00 € et Lin doit 1 996,38 €, puis 1 836,38 € après la clôture de 2028 ; Ida
    n'avait que l'usufruit et Lin la nue-propriété, et les appels s'adressent toujours à Ida : aucun montant ne
    bouge ; acte juste mais mauvaise fiche retenue : Bruno envoie la même pièce, le transfert vaut au jour de son
    constat et 480,00 € de roulement changent de main ; premiers titulaires faux, trop tard pour les corriger
    (6.21) : transfert rectificatif, au jour de son acte ou, si cet acte n'est pas après la reprise, au jour du
    constat, 480,00 € changent de main, et le solde de départ, les charges et les appels d'avant suivent par
    l'écriture corrective, sauf si le lot a été vendu depuis la reprise ; C2 change de titulaires par un acte
    rectificatif : la désignation de son mandataire finit, ou continue, comme en 6.30.
  - `@security` : la vente confirmée ne se modifie pas en base ; Lin ne lit rien de ce qu'a payé Ida ; chacune lit
    sa ligne d'écriture, jamais celle de l'autre ; Sofia ne lit que l'acte rectificatif, et ne le confirme ni si
    elle est l'acquéreuse, ni avec un code de plus de quinze minutes (`code_recent_requis`) ; qui a constaté cet
    acte ne le confirme pas ; une autre personne que celle du constat ne se confirme pas ; Bruno, avec un code de
    plus de quinze minutes, ne constate pas. Défauts à remettre : oublier l'âge du code quand la pièce est un acte
    rectificatif ; lire selon le lot sans regarder la date ; changer le titulaire dans la vente d'origine au lieu
    d'ajouter un transfert ; n'appliquer ces règles qu'à la première vente ; n'appliquer la fin d'une désignation
    qu'à une vente.
- **Note** : décidé par délégation du PO, à confirmer par un juriste. Le passage des charges et des appels par une
  écriture corrective est à confirmer aussi par un comptable. Une erreur de date ou de procuration se corrige en
  6.33. Le constat de l'acte rectificatif relit la session de qui agit, comme tout constat : 6.10.

### 6.29 : Lire l'adresse pour un recommandé
- **En tant que** membre du conseil qui convoque sans syndic, **je veux** l'adresse des personnes à qui poster un
  recommandé, **afin que** chacune soit convoquée.
- **Exigences** : FR-008, FR-021, FR-045, SEC-001, SEC-003, SEC-007, SEC-015, SEC-020
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/assemblees/{assemblee}` et `GET /moi/donnees`
- **Après** : 6.2, 3.4, 3.8, 4.19
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : après l'envoi, l'adresse à recopier pour chaque recommandé, et jusqu'à
  quand. `/moi` : qui a lu mon adresse, et quand.
- **Critère** : Étant donné l'ACP sans syndic et la convocation envoyée par Paul, quand il ouvre l'assemblée, alors
  il lit l'adresse postale d'Omar, convoqué par recommandé, et Omar lit dans ses données qui l'a lue, et quand.
- **Tests** :
  - `@happy` : Paul lit l'adresse d'Omar jusqu'au jour prévu de la séance, 23 h 59, heure de Bruxelles (exemple
    « sans_syndic » du contrat) ; Nadia, qui présidait la dernière assemblée et convoque faute de conseil, a la même
    lecture ; Paul lit la liste à poster pour la convocation, puis pour le PV.
  - `@negative` : Lin demande l'adresse d'Omar (cas 1) : c'est refusé, aucune adresse n'est rendue et aucune trace
    ne naît.
  - `@edge` : séance jamais ouverte : l'adresse se lit le jour prévu à 23 h 59, plus à minuit ; assemblée remplacée
    par une autre (4.19), l'adresse se ferme, puis la nouvelle convocation la rouvre pour ses seuls destinataires ;
    Omar convoqué par courriel cette fois, son adresse reste fermée ; Claire en fonction avant la séance, elle se
    ferme pour Paul ; deux lectures, deux traces.
  - `@security` : ni l'aperçu, ni le brouillon ne la portent ; après l'envoi, Paul lit celle d'Omar, jamais celle de
    Nadia, convoquée par courriel, ni un courriel, ni un téléphone ; un autre membre du conseil n'en voit aucune ;
    qui convoque au titre du cinquième, ou après une requête, non plus ; la séance tenue, elle se ferme, même avec
    une page restée ouverte ; la trace, l'annonce, la pièce de la convocation, l'export et les journaux ne la
    contiennent pas. Défauts à remettre : la rendre à tout le conseil ; ne pas relire l'état de l'assemblée ; ne
    fermer que si l'assemblée est tenue ; compter le jour sans l'heure de Bruxelles ; recopier l'adresse dans la
    trace.
- **Preuves** : `adresse_fermee_apres_le_jour_prevu`.
- **Note** : décidé par délégation du PO, puis gardé par le PO le 2026-12-26, à confirmer par un juriste. Qui
  convoque au titre du cinquième, ou après une requête, passe par la liste des participants (2.7).

### 6.31 : Garder l'ordre des titulaires
- **En tant que** cotitulaire, **je veux** que l'ordre des titulaires de mon lot suive une règle écrite, **afin de**
  savoir à qui l'appel s'adresse.
- **Exigences** : FR-013, FR-033, FR-043, SEC-007
- **Points d'API** : aucun
- **Après** : 6.12, 6.21, 6.23, 6.30
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : `/acp/:id/lots` : les titulaires, dans leur ordre ; `/acp/:id/comptes` : à qui l'appel s'adresse.
- **Critère** : Étant donné C2 détenu par Ève et Marc, sans mandataire, quand Ève vend sa part à Lin, alors le lot
  rend Marc, puis Lin, et l'appel suivant est à Marc.
- **Tests** :
  - `@happy` : vente à Ida et Lin, le constat nomme Ida puis Lin, la confirmation Lin puis Ida : elle passe, le lot
    rend Lin puis Ida, et l'appel suivant est à Lin.
  - `@negative` : la confirmation oublie Lin : c'est refusé (cas 4, exemple « autre_personne »), et l'ordre du lot
    ne change pas.
  - `@edge` : Marc, premier de deux, vend une partie de sa part : il reste premier ; Marc, second, rachète une
    partie de la part d'Ève : Ève puis Marc ; Ève vend tout, puis rachète : Marc puis Ève, et l'appel est à Marc ;
    correction, avant puis après la reprise, qui remplace Ève par Ida et garde Marc, nommés Ida puis Marc : Marc
    puis Ida, et l'appel est à Marc.
  - `@security` : le jour et le rang gardés avec une détention ne se modifient pas en base ; l'appel, le paiement et
    l'avoir prennent le même premier titulaire. Défauts à remettre : trier par nom ; prendre l'ordre du constat ;
    faire perdre son rang à qui change de part ; trier par dernière inscription ; rendre son ancien rang à qui
    rachète ; faire passer un nouveau titulaire avant qui reste ; laisser changer le rang en base.
- **Note** : décidé par délégation du PO, et à confirmer par un juriste pour la personne à qui l'appel s'adresse.
  L'ordre à une date passée est en 6.6.

### 6.32 : Corriger un exercice clos par une écriture
- **En tant que** copropriétaire, **je veux** qu'une erreur sur une année close soit corrigée dans l'année ouverte,
  **afin que** je porte ma part et que les comptes approuvés restent.
- **Exigences** : FR-035, FR-043, FR-034, FR-046, SEC-001, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/lots/{lot}/detentions`, `GET /acps/{acp}/exercices/{exercice}` et `GET /acps/{acp}/ma-part`
- **Après** : 6.18, 5.22, 5.14
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/ma-part` : l'exercice corrigé, l'erreur citée, ma ligne et le compte où la payer.
  `/acp/:id/comptes` : écritures correctives de l'exercice, aucune saisie. `/administration` : aucun montant.
- **Critère** : Étant donné la vente de A2 du 15 juin 2027 apprise après la clôture de 2027, quand Sofia la confirme
  le 20 mars 2028, alors une écriture naît en 2028 : 1 012,38 € rendus à Nadia et 1 012,38 € réclamés à Ida, et 2027
  ne change pas (cas 2 de FR-043).
- **Tests** :
  - `@happy` : l'écriture compte deux appels, 1 008,00 €, et 4,38 € d'écart de charges ; Nadia et Ida sont
    prévenues, sans montant, et chacune lit sa ligne ; Ida la paie sans appel ; celle de Nadia baisse ce qu'elle
    doit, puis devient un avoir.
  - `@negative` : montant d'écriture envoyé avec la confirmation, par Bruno ou par Karim (cas 4, `champ_invalide`) :
    c'est refusé, la vente n'est pas confirmée et aucun solde ne change ; demande de changer ou de supprimer une
    écriture : aucune route n'existe.
  - `@edge` : deux exercices clos touchés, une écriture pour chacun, toutes deux dans le plus ancien exercice
    ouvert ; aucun exercice clos touché, aucune écriture ; écriture elle-même fausse, une seconde correction en
    ajoute une autre qui la cite ; Nadia effacée, sa ligne reste sous son identifiant ; Nadia sans lot, son avoir se
    rembourse comme en 5.14 ; après l'écriture, la trésorerie, le roulement et la réserve n'ont pas bougé ; clôture
    et confirmation envoyées ensemble, dans les deux ordres : l'écriture suit l'état des exercices lu sous le
    verrou.
  - `@security` : une écriture échoue au milieu, ni la vente, ni une ligne ne sont inscrites ; une écriture ne se
    modifie, ni ne se supprime en base ; Nadia ne lit pas la ligne d'Ida, ni Ida celle de Nadia ; Sofia ne lit aucun
    montant. Défauts à remettre : inverser le sens des lignes ; arrondir chaque ligne à part, sans que le total
    fasse zéro ; écrire dans l'exercice clos ; ajouter l'écriture hors de la transaction qui confirme ; accepter un
    montant de l'écran ; montrer toutes les lignes à chacun.
- **Preuves** : `ecriture_corrective_a_somme_nulle`, `ecriture_corrective_au_bon_signe` ; mutants M-R-C19-4,
  M-R-C19-5.
- **Note** : décidé par le PO le 2026-12-27, à confirmer par un comptable ; le calcul est décidé par délégation du
  PO. Les autres cas du tableau sont en 6.19, les frais extraordinaires en 6.13, l'acheteur ou les titulaires en
  6.14, les quotités en 6.26, une date ou une procuration en 6.33.

### 6.33 : Corriger une vente déjà confirmée
- **En tant que** syndic, **je veux** corriger une date ou une procuration d'une vente confirmée, **afin que**
  chacun porte sa part sans toucher aux titulaires ni aux votes.
- **Exigences** : FR-043, FR-004, FR-035, SEC-003, SEC-005, SEC-007, SEC-009, SEC-014, SEC-018, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/ventes`, `POST /acps/{acp}/ventes/{vente}/transfert` et `POST /acps/{acp}/lots/{lot}/detentions`
- **Après** : 6.19, 6.13, 6.16, 1.35
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/lots` : corriger une vente confirmée, bonnes dates, procurations, motif ou « motif non
  donné », pièce ou « sans pièce », avertissement ; l'ancienne date à côté de la bonne. `/administration` : dates
  inscrites, bonnes dates, procuration changée ou non, sans montant ni motif.
- **Critère** : Étant donné la vente du 15 juin 2027 confirmée avec une jouissance au 15 juin, et 2027 clos, quand
  Bruno constate que la jouissance était au 1er juillet et que Sofia confirme, alors l'écriture corrective réclame
  77,15 € à Nadia et rend 77,15 € à Ida.
- **Tests** :
  - `@happy` : date de l'acte, compromis, jouissance, puis procuration, une correction chacun ; Ida n'avait pas
    procuration, vu après la clôture : les 800,00 € de travaux reviennent d'Ida à Nadia, qui les doit ; correction
    remplacée, puis dite sans suite : plus rien n'attend.
  - `@negative` : vente du 15 juin pas encore confirmée (cas 4, `regle_non_respectee`, exemple
    « vente_pas_confirmee » du contrat), et le refus dit de remplacer son constat ; une autre personne, un autre lot
    ou une autre part (cas 4, `champ_invalide`) ; date hors des dates admises (cas 4, `regle_non_respectee`, exemple
    « correction_hors_des_dates » de la route `transfert`) : à chaque fois, c'est refusé, et ni la vente, ni un
    solde ne changent.
  - `@edge` : aucun exercice clos touché, les comptes ouverts se recalculent et aucune écriture ne naît ; bonne date
    le lendemain du transfert précédent, acceptée, la veille du suivant aussi ; sans pièce ni motif : inscrite après
    avertissement, « sans pièce » et « motif non donné » ; clôture, puis vente suivante de A2 confirmée pendant que
    la correction attend, chacune après avertissement : la correction se confirme encore, dans les dates admises ;
    correction d'une correction, la dernière compte et les deux se lisent ; l'avertissement se rend toujours à
    Bruno, qui confirme (`avertissement_a_lire`).
  - `@security` : titulaires, votes et actes déjà faits ne changent pas ; la vente confirmée ne se modifie pas en
    base ; Sofia lit la pièce, les personnes et les dates, et si une procuration change, par oui ou non, puis plus
    rien une fois la confirmation donnée ; ni elle, ni une autre ne confirme avec un code de plus de quinze minutes,
    ou une correction qu'elle a constatée. Défauts à remettre : changer la vente d'origine ; rendre à Sofia le
    motif, l'aperçu ou l'avertissement ; oublier la correction dans l'avertissement d'une clôture ou d'un
    transfert ; laisser changer l'acheteur par ce chemin ; comparer les titres, et non les personnes.
- **Note** : l'écriture est décidée par le PO le 2026-12-27, le chemin par délégation du PO, à confirmer par un
  comptable et par un juriste. Un mauvais acheteur ou de mauvais droits sont en 6.14. Ce constat relit la session de
  qui agit, comme tout constat : 6.10.

### 6.34 : Finir la lecture du syndic sortant
- **En tant que** copropriétaire, **je veux** que la lecture d'un syndic sortant ait une fin, et que ses données
  attendent la remise, **afin que** le dossier passe en entier.
- **Exigences** : FR-042, FR-045, SEC-003, SEC-007, SEC-024, SEC-029
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/passations/{passation}`, `POST /acps/{acp}/passations/{passation}/remise`, `GET /acps/{acp}/pieces/{piece}` et `POST /moi/effacement`
- **Après** : 6.8, 3.13, 6.36, 1.35
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/dossier` : pour Bruno, jusqu'à quel jour il lit ; ensuite, ce qui manque encore et la
  remise, rien d'autre. `/moi` : dossier à remettre avant l'effacement, et où aller.
- **Critère** : Étant donné le mandat de Bruno fini le 31 mars 2028, quand Bruno ouvre le dossier le 29 juin à 23 h
  59, alors il le lit, et le 30 juin il ne lit plus que la sorte de ce qui manque et la date limite.
- **Tests** :
  - `@happy` : mandat échu, révoqué, puis fini par une démission, un test chacun : lecture au quatre-vingt-dixième
    jour, forme réduite au quatre-vingt-onzième (exemple « apres_la_lecture » du contrat) ; Bruno remet encore
    après, avec ses explications, puis fait effacer ses données.
  - `@negative` : au quatre-vingt-onzième jour, pièce demandée par Bruno (cas 1, `titre_insuffisant`, exemple
    « lecture_finie » du contrat, règle M3) : c'est refusé et rien ne s'ouvre ; effacement demandé avant la remise,
    ou alors qu'elle est incomplète (cas 3, `regle_non_respectee`, exemple « dossier_a_remettre ») : c'est refusé,
    et la fiche ne change pas.
  - `@edge` : Claire inscrite entre-temps, la lecture de Bruno garde la même fin ; remise faite avant, la lecture
    finit aussitôt ; rien ne manque après la lecture, la liste est vide et la remise passe ; pièce désignée pour un
    élément au quatre-vingt-dixième jour, acceptée, au quatre-vingt-onzième, refusée comme une pièce inconnue, et
    une explication suffit ; effacement encore refusé au quatre-vingt-onzième jour, accepté dès que la remise est
    complète ; remise incomplète, puis dernier élément expliqué : l'effacement passe ; remise et effacement envoyés
    ensemble, à deux connexions : l'effacement passe après la remise, ou il est refusé ; Bruno, sans lot,
    démissionne au 30 juin 2027 : il relit sa propre lettre jusqu'au 28 septembre 2027 compris, plus le 29 ; syndic
    qui est une société, la même règle vaut pour la personne qui la représentait ; Bruno reconduit, ou titre clos
    pour « erreur de saisie » : il n'a pas de dossier à remettre.
  - `@security` : une pièce inconnue reçoit la même réponse qu'une pièce fermée ; remise incomplète après la
    lecture, inscrite après avertissement : la lecture ne se rouvre pas, et Bruno ne relit que la sorte de ce qui
    manque, ni pièce, ni nom de pièce ; le refus d'effacement ne nomme ni l'ACP, ni ce qui manque ; jour 91, rien
    d'expliqué pour les contrats : au premier envoi, 409 `avertissement_a_lire` (exemple « remise » du contrat) et
    rien n'est écrit ; au second, avec l'empreinte, la remise incomplète et sa trace s'écrivent ensemble ; une autre
    pièce retirée entre les deux envois : l'avertissement revient (règle commune : 1.35). Défauts à remettre :
    compter les jours sans l'heure de Bruxelles ; rendre la forme entière après la fin ; ne retenir l'effacement que
    pour un mandat échu ; le laisser passer dès la fin de la lecture ; rouvrir la lecture tant que la remise est
    incomplète ; libérer l'effacement dès qu'une remise est déclarée ; nommer une pièce dans l'avertissement ;
    écrire dès le premier envoi ; croire une empreinte sans tout relire.
- **Preuves** : `lecture_fermee_apres_quatre_vingt_dix_jours`, `effacement_attend_la_remise`,
  `effacement_retenu_sans_delai`, `remise_incomplete_retient`, `remise_incomplete_sans_relecture` ; mutants
  M-R-M3-2, M-R-A5-1, M-R-A5-2.
- **Note** : les quatre-vingt-dix jours de lecture, et la remise sans limite de temps, sont décidés par le PO le
  2026-12-27, à confirmer par l'ASBL avant toute donnée réelle. Bruno désigne une pièce, il n'en dépose jamais :
  décidé par délégation du PO. Qu'un syndic sortant remette avant d'être effacé est à confirmer par un juriste.

### 6.37 : Prendre sa copie et imprimer l'inventaire
- **En tant que** syndic sortant, **je veux** savoir quoi copier avant de ne plus lire, **afin de** garder ce que je
  dois garder.
- **Exigences** : FR-042, SEC-001, SEC-003
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/passations/{passation}`
- **Après** : 6.34
- **Couches** : domain, écran · **Taille** : S
- **Écran** : `/acp/:id/dossier` : rappel de prendre une copie, dernier jour de lecture ; inventaire à imprimer.
- **Critère** : Étant donné le mandat de Bruno fini le 31 mars 2028, quand Bruno ouvre la passation, alors un rappel
  lui dit de prendre sa copie, avec le 29 juin 2028 comme dernier jour.
- **Tests** :
  - `@happy` : le rappel dit qu'un syndic agréé garde dix ans les pièces des décomptes et l'état du patrimoine, que
    cette durée le lie, lui, et pas l'ACP, et que sa copie est sous sa responsabilité ; Claire imprime
    l'inventaire : chaque élément, le nom de ses pièces, l'explication de ce qui manque, le jour de la remise.
  - `@negative` : Karim, comptable externe, demande l'inventaire (cas 1) : c'est refusé et rien ne s'imprime.
  - `@edge` : quatre-vingt-dixième jour, le rappel se lit, le lendemain il n'y est plus ; remise déclarée avant, il
    disparaît avec la lecture ; élément qui manque, l'inventaire porte son explication, ou dit qu'elle manque.
  - `@security` : à partir du quatre-vingt-onzième jour, ou une fois la remise déclarée, Bruno n'imprime plus
    l'inventaire ; l'inventaire ne montre à chacun que ce que chacun lit déjà. Défauts à remettre : allonger la
    lecture à cause du rappel ; imprimer avec les droits d'un autre ; laisser le rappel après la fin.
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL avant toute donnée réelle (règles M4 et M5 de la
  [conformité](../conformite.md)).

### 6.39 : Corriger un exercice clos après un procès
- **En tant que** copropriétaire, **je veux** que l'issue d'un procès corrige aussi une année close, **afin que**
  chacun porte sa part sans rouvrir les comptes.
- **Exigences** : FR-027, FR-035, FR-046, SEC-001, SEC-002, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `POST /acps/{acp}/litiges`, `GET
  /acps/{acp}/exercices/{exercice}` et `GET /acps/{acp}/ma-part`
- **Après** : 6.32, 5.27, 5.28, 5.29, 5.31, 4.28, 4.38
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/ma-part` : l'exercice corrigé, l'issue du procès, ma ligne et le compte où la payer.
  `/acp/:id/comptes` : l'écriture, sans aucune saisie.
- **Critère** : Étant donné Nadia qui a attaqué l'ACP, une charge de 1 000,00 € de 2027, payée et liée au litige, et
  2027 clos, quand sa demande est dite « fondée », alors une écriture rend 160,00 € à A2, et demande 30,48 € à A1,
  B1 et B2, 28,57 € à C1 et C2, 5,71 € à G1 et G2.
- **Tests** :
  - `@happy` : l'ACP attaque Nadia et perd, « non fondée » : la même écriture naît ; les lignes font zéro ensemble :
    160,00 € d'un côté, 91,44 €, 57,14 € et 11,42 € de l'autre ; la charge reste payée, et la trésorerie, le
    roulement et la réserve ne bougent pas ; chacun est prévenu, sans montant, et lit sa ligne.
  - `@negative` : écriture envoyée à la main par Bruno ou par Karim (cas 5) ; montant envoyé avec le jugement (cas
    4, `champ_invalide`) : à chaque fois, c'est refusé, ni jugement, ni écriture ne s'inscrivent, et aucun solde ne
    change.
  - `@edge` : charge d'un exercice encore ouvert : les parts se recalculent et aucune écriture ne naît ; « fondée en
    partie » dans chacun des deux rôles, l'ACP demande et gagne, Nadia demande et perd, un test chacun : aucune
    écriture ; charge de 1 000,00 € de 2027, pas liée à la clôture : Claire, syndic suivante, lie la charge en 2028
    à un litige que Nadia, seule syndic, avait inscrit et gagné, par un jugement inscrit par Sofia : l'écriture naît
    à ce moment, et rend 160,00 € à A2 ; litige déjà gagné, remplacé par un second qui ajoute une charge de
    1 000,00 € de 2027 : l'écriture naît à ce moment, 160,00 € pour A2 ; ce second, remplacé par un troisième qui
    retire la charge : une autre écriture demande 160,00 € à A2, et la charge reste telle que validée ; Nadia, seule
    syndic, qui a attaqué l'ACP, gagne, jugement inscrit par Sofia, et la charge n'est pas liée : A2 garde ses
    160,00 € ; deux charges liées de 2027, 200,00 € dont la clé ne vise que A2, et 1 000,00 € selon les quotités,
    puis Nadia gagne : une seule écriture, 160,00 € pour A2, et rien pour les 200,00 €. Accord sur un jugement :
    Bruno, syndic et demandeur, 190 quotités, charge de 1 000,00 € de 2027 liée par Claire, syndic provisoire,
    jugement « fondée » inscrit par Bruno le 10 mars 2028, exercice 2027 clos le 15, accord de Rosa le 24 : aucune
    écriture le 23, une seule le 24, qui ramène Bruno de 190,00 € à 0,00 €, et ses lignes font zéro ensemble.
  - `@security` : jugement, jugement corrigé et litige remplacé, un test chacun : l'écriture échoue au milieu, et ni
    l'acte, ni une ligne ne s'inscrivent ; jugement et clôture envoyés ensemble, dans les deux ordres : l'écriture
    suit l'état des exercices lu sous le verrou ; Nadia lit l'exercice 2027, l'issue du procès et sa ligne de
    160,00 €, sans la charge liée ; Karim ne lit pas non plus cette charge, champ absent et non vide ; Sofia, qui
    dépose le jugement, ne lit aucun montant ; l'écriture ne se modifie, ni ne se supprime en base. Défauts à
    remettre : écrire hors de la transaction du jugement ; écrire dans l'exercice clos ; nommer la charge dans
    l'écriture ; arrondir sans que le total fasse zéro ; changer la première écriture au lieu d'en ajouter une ;
    lire l'issue sans le rôle ; écrire pour la charge sans autre payeur ; écrire dès l'inscription d'un jugement qui
    attend un accord.
- **Preuves** : `lien_charge_litige_cache` (part de l'écriture corrective), `lien_tardif_ecrit_la_correction`,
  `correction_au_jour_de_l_accord`
- **Note** : décidé par délégation du PO, à confirmer par un comptable. Le calcul commun des écritures est en 6.32.
  Une charge d'un exercice ouvert est en 5.3, 5.26 et 5.27. Un recours, un jugement corrigé et un rôle corrigé sont
  en 6.44. Un lot vendu est en 6.45. L'accord sur le jugement d'un syndic partie au procès est décidé par le PO le
  2026-12-28 : 4.37 et 4.38.

### 6.40 : Écrire la procédure de départ d'une ACP
- **En tant qu'**ACP, **je veux** savoir comment partir avec mes données, **afin de** rester libre de changer
  d'outil.
- **Exigences** : FR-045, FR-050, SEC-016, SEC-017, SEC-024
- **Points d'API** : aucun
- **Après** : 5.11, 3.13
- **Couches** : livraison · **Taille** : S
- **Écran** : aucun : la procédure est un document de l'exploitant.
- **Critère** : Étant donné une ACP fictive qui part, quand l'exploitant suit la procédure écrite, alors chaque
  étape se fait telle qu'elle est écrite, et le compte rendu de l'essai dit ce qui a été rendu et effacé.
- **Tests** :
  - `@happy` : la procédure dit qui demande pour l'ACP et avec quelle pièce ; ce qui est rendu, sous quelle forme,
    dans quel délai et par quelle voie ; ce qui s'efface, et ce que la loi fait garder, où et par qui ; quand les
    copies de secours s'effacent et qui l'atteste par écrit ; le préavis si le service s'arrête. L'essai la suit en
    entier.
  - `@negative` : demande sans la pièce prévue, à l'essai : la procédure s'arrête à cette étape, rien n'est rendu,
    ni effacé.
  - `@edge` : personne qui a aussi un titre dans une seconde ACP fictive : sa fiche reste, et la seconde ACP ne
    change pas ; étape qu'aucune commande du serveur ne fait : le compte rendu la nomme.
  - `@security` : à l'essai, le dossier n'est jamais remis par un courriel ouvert ; après l'essai, aucune donnée de
    l'ACP partie ne se lit dans la base, ni dans le dépôt de fichiers ; le compte rendu ne contient aucune donnée
    personnelle. Défauts à remettre : effacer la fiche d'une personne d'une autre ACP ; laisser un vote ou un solde
    en base.
- **Note** : attend l'accord du PO (P-4 de la [protection des données](../protection-des-donnees.md)), puis la
  réponse de l'ASBL : ne commence pas avant. Écrite et essayée avant toute donnée réelle. Aucun écran, ni export
  complet, n'est promis en 0.1.0.

### 6.41 : Écrire la procédure de limitation
- **En tant que** personne inscrite, **je veux** une réponse quand je demande de limiter l'usage de mes données,
  **afin de** savoir ce qui est fait.
- **Exigences** : FR-045, SEC-017, SEC-022
- **Points d'API** : aucun
- **Après** : 3.13, 3.15
- **Couches** : livraison · **Taille** : S
- **Écran** : aucun nouveau : `/moi` dit déjà à qui écrire (3.15).
- **Critère** : Étant donné une demande fictive de Nadia, quand l'ASBL suit la procédure écrite, alors la demande
  est reçue, notée et reçoit une réponse dans le délai écrit.
- **Tests** :
  - `@happy` : la procédure dit qui reçoit, qui répond, dans quel délai et où la demande se note ; un essai la suit
    de la lettre à la réponse, avec et sans compte.
  - `@negative` : demande refusée, à l'essai : la réponse dit la raison et les deux recours, et rien ne change dans
    KoproGo.
  - `@edge` : demande accordée : la procédure et la réponse disent toutes deux qu'aucun geste ne gèle une donnée
    dans KoproGo en 0.1.0 ; personne sans compte : la voie écrite suffit.
  - `@security` : la note d'une demande ne garde que ce que la procédure prévoit, et se lit par les seules personnes
    qu'elle nomme ; la réponse part à la seule personne qui demande. Défauts à remettre : promettre un gel dans la
    réponse ; oublier les recours.
- **Note** : attend l'accord du PO (P-5 de la [protection des données](../protection-des-donnees.md)), puis la
  réponse de l'ASBL : ne commence pas avant. Écrite avant toute donnée réelle. Aucun geste n'est promis dans le
  produit en 0.1.0.

### 6.42 : Informer une personne inscrite
- **En tant que** personne inscrite par une autre, **je veux** savoir qui garde mes données et pourquoi, **afin de**
  faire valoir mes droits.
- **Exigences** : FR-045, SEC-022
- **Points d'API** : aucun nouveau, l'envoi de l'annonce et de l'activation
- **Après** : 3.3, 3.15, 3.16
- **Couches** : toutes · **Taille** : M
- **Écran** : à dire après la réponse du PO. Proposé par le DPO : une page lisible sans compte, deux phrases au
  premier courriel, une feuille à imprimer.
- **Critère** : Étant donné Omar, inscrit par Sofia, quand le premier message part, alors Omar y trouve comment lire
  qui garde ses données, pourquoi et quels sont ses droits.
- **Tests** :
  - `@happy` : personne avec un courriel : informée au premier message ; personne sans compte : la même information,
    sur papier, avec les mêmes mots.
  - `@negative` : texte d'information absent ou vide : le contrôle est rouge et rien n'est publié.
  - `@edge` : personne inscrite dans deux ACP : l'information vaut pour les deux ; courriel corrigé avant le premier
    message : l'information part à la bonne adresse.
  - `@security` : l'information se lit sans dire si une personne est inscrite ; elle ne nomme ni l'ACP, ni un lot,
    ni une autre personne. Défauts à remettre : ouvrir l'information aux seules personnes connectées ; y mettre le
    nom de l'ACP.
- **Note** : en attente du PO (P-1 de la [protection des données](../protection-des-donnees.md)), puis de l'ASBL.
  Rien n'est accordé : la story ne commence pas avant, et se réécrit selon la réponse. 6.7 ne l'attend pas, mais
  toute donnée réelle l'attend.

### 6.43 : Recevoir le dossier d'un représentant parti ou d'un décès
- **En tant que** nouveau syndic, **je veux** recevoir le dossier quand la personne qui le tenait est partie ou
  décédée, **afin que** rien ne se perde.
- **Exigences** : FR-042, FR-004, SEC-001, SEC-003, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/passations/{passation}`
- **Après** : 6.34, 6.36, 6.37, 1.41, 3.18
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/dossier` : pour un représentant parti, la passation, son dernier jour de lecture et la
  remise ; après un décès ou une dissolution, ce qui se trouve au dossier, sans échéance, ni retard, ni remise à
  déclarer.
- **Critère** : Étant donné le décès de Bruno, dont la fin du titre est confirmée le 14 mai 2027, quand Claire
  devient syndic, alors Claire lit les pièces du dossier, dépose un contrat retrouvé, et aucune remise n'est
  attendue.
- **Tests** :
  - `@happy` : société syndic dissoute : la même passation s'ouvre ; représentante partie le 20 mars 2027, la
    société reste syndic : une passation s'ouvre pour elle, elle lit le dossier jusqu'au 18 juin 2027 et déclare la
    remise.
  - `@negative` : après le décès de Bruno, Claire explique dans la passation un contrat qui manque, puis déclare la
    remise (cas 1, `titre_insuffisant`) ; représentante partie qui dépose une pièce (cas 1) : à chaque fois, c'est
    refusé et la passation ne change pas.
  - `@edge` : décès et dissolution, un test chacun : au trente et unième jour, puis au jour 91, aucun retard, aucune
    échéance, et `remise_attendue` est faux ; décès sans successeur : la personne qui présidait la dernière
    assemblée lit ce qui se trouve au dossier, acte de décès compris ; un nouveau représentant prend son titre avant
    la remise : la passation de l'ancienne reste ouverte et à remettre ; titre de l'ancienne clos pour « erreur de
    saisie » : aucune passation.
  - `@security` : société dissoute : la personne qui la représentait ne lit plus rien dès le lendemain du dernier
    jour, même par lien direct ; représentante partie : elle ne lit rien de ce qui suit son départ, même si la
    société est encore syndic. Défauts à remettre : ne regarder que le titre de la société ; ouvrir quatre-vingt-dix
    jours de lecture après une dissolution ; compter trente jours après un décès ; fermer la passation parce que la
    société est reconduite avec une autre personne.
- **Preuves** : `deces_dissolution_ne_retiennent_pas` (part de la passation), `rien_apres_la_fin_du_mandat`
  (représentant parti)
- **Note** : décidé par délégation du PO, à confirmer par un juriste. À part de 6.3, déjà pleine. Aucun geste ne
  permet au nouveau syndic de noter ce qui manque en 0.1.0. L'effacement retenu est en 3.18.

### 6.44 : Corriger un exercice clos après un recours ou une erreur
- **En tant que** copropriétaire, **je veux** qu'un recours ou une erreur réparée corrige aussi une année close,
  **afin que** l'écriture d'avant ne reste pas seule.
- **Exigences** : FR-027, FR-035, SEC-001, SEC-002, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `POST /acps/{acp}/litiges` et `GET
  /acps/{acp}/exercices/{exercice}`
- **Après** : 6.39, 5.30
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : les écritures se lisent où 6.39 les montre, chacune avec celle qu'elle corrige.
- **Critère** : Étant donné une charge de 1 000,00 € de 2027, liée au litige, 2027 clos, et l'écriture née quand
  Nadia, qui attaquait l'ACP, a gagné, quand l'ACP fait appel et que la demande de Nadia devient « non fondée »,
  alors une seconde écriture demande 160,00 € à A2, et rend 30,48 €, 28,57 € et 5,71 € aux mêmes lots.
- **Tests** :
  - `@happy` : l'ACP demandait, mais « l'autre partie » est inscrite, le litige est jugé « non fondée », puis rôle
    corrigé : l'écriture naît du second litige, rend 160,00 € à A2, demande 30,48 € à A1, et ses lignes font zéro.
  - `@negative` : litige remplacé pour corriger le rôle, avec un code de plus de quinze minutes (cas 5,
    `code_recent_requis`), puis par Nadia, syndic et partie adverse (cas 5, exemple « syndic_partie_adverse » du
    contrat) : à chaque fois, c'est refusé, et ni un litige, ni une écriture ne s'inscrivent.
  - `@edge` : pourvoi rejeté, décision cassée, puis recours irrecevable, un test chacun, avec la quatrième réponse :
    aucune écriture ; appel de l'ACP perdu, la demande reste « fondée » : aucune écriture ; après la cassation, le
    nouveau jugement dit « non fondée » : une seule écriture ; « fondée », corrigée par la quatrième réponse : une
    seconde écriture défait la première et la cite ; quatrième réponse, corrigée en « fondée » : l'écriture naît,
    160,00 € pour A2 ; jugement qui citait le mauvais litige, puis corrigé : de même, l'écriture faite pour lui est
    défaite et citée ; rôle du premier litige corrigé, alors qu'un recours jugé le cite : une seule écriture, à
    somme nulle, et non une par litige ; deux charges liées de 2027, 200,00 € dont la clé ne vise que A2, et
    1 000,00 € selon les quotités : le rôle corrigé rend 160,00 € à A2, puis l'ACP gagne en appel et une autre
    écriture les lui redemande, et jamais rien pour les 200,00 € ; ACP dont tous les lots sont à la personne citée,
    qui gagne : aucune écriture.
  - `@security` : rôle corrigé, puis jugement corrigé, un test chacun, l'écriture échoue au milieu : ni l'acte, ni
    une ligne ne s'inscrivent ; la réponse à l'acte est la même, qu'une écriture naisse ou non ; rôle corrigé et
    clôture envoyés ensemble, dans les deux ordres : l'écriture suit l'état des exercices lu sous le verrou. Défauts
    à remettre : recopier le rôle sur le recours ; garder les parts d'avant ; écrire une ligne par litige de la
    suite ; écrire pour un pourvoi rejeté ; changer la première écriture au lieu d'en ajouter une ; dire dans la
    réponse qu'une écriture est née ; écrire une ligne à zéro pour la charge sans autre payeur ; ne rien écrire pour
    la charge générale.
- **Preuves** : `role_corrige_ecrit_la_correction`, `sans_changement_n_ecrit_rien`
- **Note** : décidé par délégation du PO, à confirmer par un comptable. À part de 6.39, déjà pleine. Le calcul
  commun des écritures est en 6.32.

### 6.45 : Partager les frais d'un procès quand un lot se vend
- **En tant qu'**ancien ou nouveau copropriétaire, **je veux** que la dispense suive la personne citée, **afin de**
  ne payer que ma part des frais d'un procès.
- **Exigences** : FR-027, FR-043, FR-035, FR-031, SEC-001, SEC-007, SEC-009
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/jugements`, `POST /acps/{acp}/lots/{lot}/detentions` et `GET
  /acps/{acp}/ma-part`
- **Après** : 5.26, 5.31, 6.13, 6.17, 6.19, 6.39
- **Couches** : domain, application, adapter · **Taille** : M
- **Écran** : aucun à elle : chaque part se lit dans `/acp/:id/ma-part`, comme en 6.17, et l'écriture comme en 6.39.
- **Critère** : Étant donné une charge ordinaire de 1 000,00 € pour juin 2027, liée au litige de Nadia contre
  l'ACP, et A2 vendu à Ida, jouissance le 16 juin, quand Nadia gagne, alors Nadia porte 0,00 €, Ida 86,96 €, A1, B1
  et B2 173,91 € chacun, C1 163,05 €, C2 163,04 €, G1 et G2 32,61 € chacun, soit 1 000,00 €.
- **Tests** :
  - `@happy` : la même charge, Nadia perd : Nadia et Ida portent 80,00 € chacune ; Ida citée et gagnante, à la place
    de Nadia : Ida porte 0,00 € et Nadia 86,96 €.
  - `@negative` : personne à dispenser envoyée avec la confirmation de la vente (cas 4, `champ_invalide`) : c'est
    refusé, la vente n'est pas confirmée et aucune part ne change.
  - `@edge` : la charge du Critère, jouissance le 15 juin, Nadia gagne : Nadia porte 0,00 €, Ida 92,22 €, A1, B1 et
    B2 172,91 € chacun, C1 162,11 €, C2 162,10 €, G1 et G2 32,42 € chacun, soit 1 000,00 € ; charge ordinaire de
    200,00 € pour juin 2027, liée au même litige, dont la clé ne vise que A2, jouissance le 16 juin, Nadia gagne :
    Nadia porte 0,00 € et Ida 200,00 € ; charge extraordinaire de 1 000,00 € liée, décidée le 12 mars, avant le
    compromis, acte le 15 juin, Nadia gagne : appelée le 1er juin, Nadia seule la porterait, A2 0,00 €, A1, B1 et
    B2 190,48 € chacun, C1 et C2 178,57 €, G1 et G2 35,71 € ; appelée le 20 juin, Ida la porte, 160,00 €, et
    A1 160,00 € ; charge ordinaire du Critère, 2027 clos, puis Nadia gagne : l'écriture rend 80,00 € à Nadia, et
    demande 6,96 € à Ida, 13,91 € à A1, B1 et B2, 13,05 € à C1, 13,04 € à C2, 2,61 € à G1 et G2 ; procès déjà gagné
    et 2027 clos, puis vente apprise : l'écriture demande 86,96 € à Ida, rend à chaque autre lot l'écart entre sa
    part d'avant, 190,48 € pour A1, B1 et B2, 178,57 € pour C1 et C2, 35,71 € pour G1 et G2, et sa part du Critère,
    et ses lignes font zéro ; dans les deux ordres, les mêmes parts à la fin.
  - `@security` : Ida lit sa part et sa ligne, sans aucun montant de Nadia, et Nadia les siennes, sans aucun montant
    d'Ida ; jugement et confirmation de la vente ensemble, à deux connexions, dans les deux ordres : les mêmes
    parts ; l'écriture échoue au milieu : ni la vente, ni une ligne ne s'inscrivent. Défauts à remettre : lire la
    dispense sur le lot, sans regarder qui porte la charge ; dispenser le lot entier ; faire payer à l'acheteur la
    part du vendeur ; arrondir les quotités avant la répartition ; n'écrire que pour le vendeur et l'acheteur ;
    garder les parts d'avant alors que l'acheteur reste pour payer.
- **Preuves** : `dispense_suit_la_personne_citee`
- **Note** : décidé par délégation du PO, à confirmer par un juriste et par un comptable. À part de 6.13, 6.17, 6.19
  et 6.39, déjà pleines. Sans dispense, le partage de FR-043 ne change pas. Charge dont la clé ne vise que le lot
  vendu, où Ida paie tout : cas à montrer au juriste et au comptable avant tout usage réel (question 66).

### 6.46 : Déposer le PV à la place de qui a convoqué
- **En tant que** syndic en fonction, **je veux** déposer le PV signé quand la personne qui a convoqué sans syndic
  ne peut plus le faire, **afin que** les décisions partent à tous.
- **Exigences** : FR-008, FR-021, FR-023, FR-024, FR-046, SEC-001, SEC-003, SEC-009, SEC-014, SEC-023, SEC-029
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 6.2, 4.9, 4.23, 4.27, 4.29, 1.35
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/assemblees/:id` : pour le syndic, le seul dépôt du PV signé, avec le repère imprimé dessus ;
  avertissement ; déposé ; refus. Aucun vote, aucune observation, aucune trace.
- **Critère** : Étant donné l'assemblée du 12 mars 2027 convoquée sans syndic par Paul, qui a élu Claire, et Claire
  en fonction le 22, quand elle dépose le PV signé le 24, après avertissement, alors il est transmis, et tous lisent
  que le syndic l'a déposé à la place de la personne qui a convoqué.
- **Tests** :
  - `@happy` : Sofia dépose d'abord ce PV comme preuve, Rosa inscrit le titre de Claire, puis Claire dépose le PV
    dans l'assemblée : aucun second titre ne se prépare ; observations effacées le 24 mars, votes lus par chacun
    pour le sien le 12 août 2027, effacés le 13 ; l'annonce « PV pas transmis », quand elle est en tête, la quitte.
  - `@negative` : Paul dépose un autre PV le 26 mars (cas 2, `etat_change`, exemple « pv_deja_depose » du contrat) :
    « Le PV signé de cette assemblée est déjà déposé. » ; Paul dépose avant Claire : le dépôt de Claire reçoit la
    même réponse ; dépôt par Anne, déléguée de Claire, par Bruno, échu (exemple « mandat_echu »), puis par Sofia,
    administratrice, un test chacun (cas 1, `titre_insuffisant`) ; PV signé sur un texte corrigé depuis, rédigé de
    nouveau, ou jamais rédigé, un test chacun (cas 4, exemple « pv_sans_texte ») : à chaque fois, c'est refusé et
    rien n'est déposé.
  - `@edge` : Claire renonce devant l'avertissement : rien n'est déposé, et Paul peut encore le faire ; syndic
    provisoire, dans sa mission : accepté ; Paul n'a plus de titre et son compte est ouvert : il reçoit l'annonce ;
    Claire partie adverse d'un litige sur cette assemblée : elle dépose, les votes restent retenus, et rien ne dit
    qu'un litige les retient ; Claire, aussi administratrice : elle ne confirme aucun titre né de ce PV ; mandat
    voté pour plus de trois ans : les deux avertissements se rendent ensemble, celui du dépôt d'abord ; texte refusé
    et personne pour rédiger de nouveau : Sofia dépose ce PV comme preuve du titre de Claire ; dépôts de Paul et de
    Claire ensemble, à deux connexions, dans les deux ordres : un seul passe, une seule annonce part.
  - `@security` : avant, puis après le dépôt, Claire demande les votes notés, les observations et la trace des
    corrections : refusé, un test chacun ; texte corrigé, rédigé de nouveau ou jamais rédigé : trois fois « Ce PV
    signé ne porte pas un texte à déposer. Rien n'est déposé. », mot pour mot, avant tout avertissement ; les refus
    se jugent dans l'ordre : titre, PV déjà déposé, texte ; au premier envoi, 409 `avertissement_a_lire` (exemple
    « pv_a_la_place ») : « Vous déclarez que la personne qui a convoqué ne peut plus déposer ce PV, et vous le
    déposez à sa place. Ensuite, aucune erreur de séance ne se corrige plus. », mot pour mot, à l'écran comme dans la
    trace, et rien n'est écrit ; au second, avec l'empreinte, le PV
    et la déclaration s'écrivent ensemble, et cette trace ne se modifie, ni ne se supprime ; PV rédigé de nouveau
    entre les deux envois : refusé, « pv_sans_texte » (règle commune : 1.35) ; l'annonce ne nomme pas Paul ; le PV
    transmis, Paul n'a plus ni nom, ni geste, session ouverte comprise ; dépôt et accès de Claire fermé ensemble,
    dans les deux ordres : la fermeture d'abord, 401 `non_connecte` et rien n'est déposé (règle commune : 1.29).
    Défauts à remettre : ouvrir la séance avec le dépôt ; dire lequel des trois cas joue ; avertir avant de
    refuser ; garder les droits de Paul sur la séance ; laisser une déléguée déposer ; préparer un second titre ;
    écrire dès le premier envoi ; croire une empreinte sans tout relire ; nommer la personne dans la phrase (preuve
    `depot_a_la_place_trace_et_annonce`).
- **Preuves** : `syndic_depose_le_pv_sans_lire_la_seance`, `pv_sans_texte_meme_reponse`,
  `premier_depot_du_pv_compte`, `depot_a_la_place_trace_et_annonce`
- **Note** : décidé par le PO le 2026-12-28 : le syndic en fonction dépose le PV signé, sans lire ni noter aucun
  vote (M21). Le détail est décidé par délégation du PO. À part de 4.9 et de 6.2, déjà pleines, et ici plutôt que
  dans l'incrément 2 : une séance convoquée sans syndic n'existe qu'avec 6.2. Claire ne donne ni raison, ni preuve.
  KoproGo ne compare pas la pièce avec les votes notés, et n'en dit rien. La durée de garde des votes est à
  confirmer par l'ASBL (questions 19 et 61).
