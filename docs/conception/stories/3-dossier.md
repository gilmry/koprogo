# Epic 3 : Dossier

Incrément 1. Les pièces, la preuve, les annonces et les données personnelles.

### 3.1 : Déposer et lire une pièce
- **En tant que** copropriétaire, **je veux** lire les pièces de l'ACP, **afin de** vérifier par moi-même.
- **Exigences** : FR-040, SEC-012, SEC-014, SEC-017
- **Points d'API** : `POST /acps/{acp}/pieces`, `GET /acps/{acp}/pieces`, `GET /acps/{acp}/pieces/{piece}`
- **Après** : 1.5, 0.6
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id/dossier` : liste avec qui a déposé et sous quel titre, filtre par nature, dépôt, envoi en
  cours ; pièce privée, pièce retirée ; type refusé, fichier trop grand, limite de l'ACP atteinte ; dossier vide.
- **Critère** : Étant donné une pièce privée, quand une personne la cherche, alors elle la voit seulement si la pièce
  la désigne.
- **Tests** :
  - `@happy` : dépôt et lecture d'un devis ; liste filtrée sur les devis, avec le nom et le titre de qui a déposé ;
    traduction à côté de l'original ; le conseil lit une pièce de gestion et le syndic en est avisé.
  - `@negative` : type refusé (cas 5, `champ_invalide`, exemple « type_refuse » du contrat) ; 20 000 001 octets (cas
    5, exemple « trop_lourd ») : le refus dit lequel, et ce qui est accepté ; correspondance d'avocat sans son
    litige (cas 4) ; dépôt sous un mandat échu (cas 1, `titre_insuffisant`, exemple « mandat_echu ») ; lettre de
    démission, puis acte de décès d'un syndic, déposés comme pièce commune, puis avec des lecteurs choisis, quatre
    tests (cas 4, `champ_invalide`, exemple « piece_de_fin_privee ») ; nature `convocation`, que seul KoproGo
    produit (cas 4) : à chaque fois, c'est refusé et rien n'est gardé.
  - `@edge` : 20 000 000 octets acceptés ; même fichier déposé deux fois, deux pièces de même empreinte ; stockage
    injoignable, aucune pièce inscrite ; dépôt qui amène l'ACP à 5 000 000 000 octets juste, accepté ; un octet de
    plus, refusé avec sa raison, rien n'est gardé et les pièces déjà là se lisent toujours ; nature sans aucune
    pièce, la liste est vide et le dit.
  - `@security` : une page HTML nommée `.pdf` et un nom avec `../` sont refusés ou neutralisés ; lien direct vers
    une pièce privée que le titre n'ouvre pas : rien ne s'ouvre, et la réponse est celle d'une pièce inconnue, mot
    pour mot, sans dire pourquoi ; Karim lit une facture, pas un litige ; chaque rôle ne dépose que les natures de
    la matrice ; deux dépôts en même temps, dont un seul tient dans la limite, un accepté et l'autre refusé ; la
    nature d'une pièce et la qualité de qui l'a déposée sont gardées au dépôt et ne changent plus ; Bruno, syndic et
    administrateur, dépose sous un seul titre, et la pièce le dit ; `lisible_par` n'est rendu qu'au syndic, au
    conseil et à qui a déposé la pièce ; le filtre sur une nature fermée répond comme s'il n'y en avait aucune.
    Défauts à remettre : croire l'extension ; accepter une facture déposée par Nadia ; lire le total des pièces,
    puis écrire, sans tenir les deux ensemble ; garder la personne sans la qualité employée ; rendre `lisible_par` à
    tout lecteur de la pièce ; dire que des pièces fermées existent ; répondre qu'une pièce privée est réservée.
- **Preuves** : `type_lu_dans_le_contenu`, `nom_jamais_dans_le_chemin`, `telechargement_seul`,
  `nature_permise_par_le_titre`, `quota_tranche_par_la_base` ; mutants M-SEC-012-1, M-SEC-012-2, M-SEC-012-3,
  M-SEC-012-4, M-SEC-017-4.
- **Note** : ce que chaque titre dépose, selon la matrice. Copropriétaire : accord au courriel, requête signée.
  Conseil et commissaire : leur rapport. Comptable externe : une facture. Administratrice : ce qui fonde un titre,
  un acte de base ou une détention, un jugement, les preuves du syndic. Qui tient une séance : procurations et PV de
  cette séance. Les titres n'existent pas encore : la règle s'écrit ici avec des accès d'essai, et se rejoue en 1.8.
  La pièce d'un remboursement est en 3.6, celle d'un litige en 4.11, la facture d'un procès en 5.26. Une pièce
  déposée à tort s'efface en 1.21, par la commande du serveur. La limite de 5 000 000 000 octets par ACP est décidée
  par délégation du PO. La part de chaque personne, la réserve et la pièce altérée sont en 3.14. Une lettre de
  démission et un acte de décès sont toujours privés : qui les lit est en 1.44.

### 3.2 : Vérifier que rien n'a été retouché
- **En tant que** copropriétaire, **je veux** vérifier la chaîne moi-même, **afin de** faire confiance aux actes.
- **Exigences** : FR-041, SEC-001, SEC-007, SEC-008, SEC-014, SEC-015
- **Points d'API** : `GET /acps/{acp}/preuve`
- **Après** : 1.8, 2.2
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id/registre` : chaîne intacte, « vérifié par KoproGo » ; chaîne rompue : rang et date de la
  première entrée touchée ; dernière empreinte à comparer ; vérification en cours.
- **Critère** : Étant donné une ligne changée en base, quand Paul, du conseil, vérifie, alors l'écran montre le rang
  et la date de la première entrée touchée, et rien d'autre.
- **Tests** :
  - `@happy` : chaîne intacte, « intacte » dit par KoproGo, dernière empreinte affichée et imprimée ; chaîne,
    signatures et dernière empreinte imprimée vérifiées hors de KoproGo ; preuve rompue sur une charge : Paul lit le
    rang et la date (exemple « rompue » du contrat).
  - `@negative` : une entrée changée, une entrée retirée au milieu : la vérification échoue à partir de cet acte, et
    elle ne répare ni ne change rien.
  - `@edge` : deux actes validés à la même seconde, deux entrées qui se suivent et la vérification passe ; ACP qui
    n'a que son inscription, une seule entrée et la vérification passe ; mille entrées, toutes vérifiées ; deux
    entrées touchées, la première seule est montrée ; acte dont un élément n'est pas montré au lecteur :
    « intacte », et rien n'en dit plus ; contenu d'un acte changé en base, chaîne et signatures intactes : KoproGo
    montre l'entrée touchée, la vérification faite hors de KoproGo ne la voit pas.
  - `@security` : dernières entrées supprimées, l'empreinte imprimée et celle gardée dans les journaux ne se
    retrouvent plus ; un montant, puis la trace d'un avertissement, puis le sel, changés en base, un test chacun :
    Paul, Karim et une partie adverse d'essai reçoivent la même réponse, le rang et la date de la bonne entrée, sans
    type, ni nom ; la dernière entrée donne son rang, sa date et son empreinte, et rien d'autre, à tous ses
    lecteurs ; ni le contenu vérifié, ni le sel ne sont dans une réponse, un document ou un journal ; aucune route
    n'accepte un contenu ou une empreinte à comparer ; le coffre ne répond pas : 503 `service_indisponible`, jamais
    « intacte » ; le nom n'entre jamais dans la chaîne ; Sofia, administratrice, ne lit pas la preuve. Défauts à
    remettre : ne vérifier que la suite des entrées, sans comparer la fin ; ajouter le type de l'acte, son nom ou
    son auteur ; dire la partie touchée ; ajouter une marque ou « partiel » quand un élément est fermé ; rendre le
    sel avec la preuve.
- **Preuves** : `verification_voit_la_retouche`, `fin_coupee_se_voit`, `document_porte_la_fin`,
  `rupture_dite_de_la_meme_facon`, `sel_jamais_rendu` ; mutants M-SEC-007-1, M-SEC-008-1, M-SEC-008-2.
- **Note** : le registre des décisions, à imprimer pour le siège, vient en 4.10. La chaîne d'un exercice complet se
  vérifie en 5.11, et celle d'un acte dont la pièce est retirée en 1.21.

### 3.3 : Prévenir les copropriétaires
- **En tant que** copropriétaire, **je veux** être prévenu quand change qui peut agir, **afin de** réagir.
- **Exigences** : FR-046, FR-004, FR-002, SEC-001, SEC-015, SEC-022, SEC-027
- **Points d'API** : `GET /acps/{acp}/annonces`
- **Après** : 1.6, 2.4
- **Couches** : toutes · **Taille** : L
- **Écran** : `/acp/:id` : annonces, chacune avec son texte ; aucune annonce.
- **Critère** : Quand un titre est inscrit ou clos, alors une annonce est visible de tous les copropriétaires et
  part par courriel, sauf à Omar, sans courriel, à qui rien ne part.
- **Tests** :
  - `@happy` : mandat inscrit ; alerte quatre-vingt-dix jours avant sa fin, au syndic et à tous les
    copropriétaires ; mandat échu, annoncé le lendemain de son dernier jour ; titre qui attend sa confirmation
    depuis deux jours ; preuve du syndic manquante ; titulaires oubliés d'un lot du premier acte, inscrits par Sofia
    après le titre de Bruno (2.4) : tous sont prévenus, avec le lot et le jour, sans nom.
  - `@negative` : Sofia, administratrice, demande les annonces de l'ACP : c'est refusé (cas 1) et rien n'est lu ;
    courriel en échec, l'annonce reste visible et inchangée ; second courriel pour une convocation, un PV ou un
    appel, aucun ne part.
  - `@edge` : dix annonces le même jour, un seul courriel ; courriel d'Omar à confirmer, rien ne lui part ; son lien
    utilisé, les suivantes partent par courriel ; un accès fermé, un second facteur retiré, un compte changé et un
    titre inscrit le même jour, un seul courriel, où les deux premiers viennent avant le compte, et le titre en
    dernier ; titre qui attend depuis un jour, aucune annonce ; mandat plus court que quatre-vingt-dix jours,
    l'alerte part à son inscription ; mandat suivant déjà inscrit, aucune alerte ; un même PV cité par deux actes
    donne deux annonces.
  - `@security` : dans un courriel groupé de dix annonces, l'accès fermé et le second facteur retiré, puis le
    changement de compte, se lisent d'abord ; le courriel ne nomme personne, et l'annonce de ces deux gestes dit qui
    et quand, jamais pourquoi ; ni montant, ni IBAN, ni texte libre, ni donnée d'un autre ; un nom d'ACP avec un
    retour à la ligne n'ajoute aucun en-tête ; `objet` n'apparaît que si la personne peut le lire ; le syndic du
    Parc ne voit rien des annonces des Tilleuls ; le titre du destinataire est relu à l'envoi ; aucune réponse ne
    dit qui a lu une annonce ; l'annonce des titulaires oubliés échoue, alors ils ne sont pas inscrits. Défauts à
    remettre : ranger les annonces par heure seulement ; tenir un courriel à confirmer pour un courriel qui sert ;
    oublier cette annonce ; y nommer la personne.
- **Preuves** : `annonce_avec_l_acte`, `geste_sensible_en_premier`, `titre_relu_a_l_envoi`, `aucun_texte_libre`,
  `entete_sur_une_ligne` ; mutants M-SEC-027-1, M-SEC-027-2, M-SEC-027-3, M-SEC-027-4, M-SEC-022-3.
- **Note** : cette story porte l'annonce de tous les titres de 1.6. Les actes qui préviennent (2.3, 2.6, 5.1 et la
  suite) viennent après elle et n'ajoutent que leur nature d'annonce. Le changement de compte, le second facteur
  retiré et l'accès fermé viennent ici de données d'essai : les vrais gestes sont en 2.6, en 1.13 et en 1.14. Les
  autres annonces naissent avec leur geste : courriel corrigé en 1.16, adresse en 1.20, courriel d'un syndic en
  1.26, inscription remplacée en 1.28, pièce retirée en 1.21, nom corrigé en 1.22, mandataire en 2.5, acte corrigé
  en 2.11, décision annulée ou rétablie en 4.10 et 4.26, PV pas transmis en 4.29, fin d'un mandat en 3.17, budget
  remplacé en 5.12, paiement contre-passé en 5.19, titulaires corrigés en 6.20, écriture corrective en 6.32. Avoir
  rendu en 5.14. L'ordre des annonces et la liste à poster sont en 3.8. Chaque texte est celui du
  [modèle](../../domaine/modele-de-domaine.md#ce-que-disent-les-annonces), mot pour mot.

### 3.17 : Annoncer la fin d'un mandat de syndic
- **En tant que** copropriétaire, **je veux** être prévenu quand un mandat de syndic prend fin, ou quand sa fin
  attend, **afin de** savoir qui agit pour l'ACP.
- **Exigences** : FR-046, FR-004, SEC-009, SEC-015, SEC-027
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/annonces`
- **Après** : 1.41, 3.3
- **Couches** : application, adapter, écran · **Taille** : S
- **Écran** : `/acp/:id` : fin de mandat en attente, en tête jusqu'à sa confirmation ; « Titre terminé », avec le
  dernier jour.
- **Critère** : Étant donné la fin du mandat de Bruno confirmée par Rosa, quand le geste est écrit, alors tous les
  copropriétaires et Bruno lisent « Titre terminé », avec le dernier jour.
- **Tests** :
  - `@happy` : fin confirmée, un test par motif : l'annonce naît avec elle, pour tous et pour Bruno ; fin préparée
    depuis deux jours : l'ACP est prévenue (exemple « fin_de_mandat » du contrat), quel que soit le motif.
  - `@negative` : fin envoyée par une seule personne (cas 5), ou confirmation refusée (cas 5) : aucune annonce ne
    naît et le titre ne change pas.
  - `@edge` : fin qui attend depuis un jour, aucune annonce ; dix jours d'attente, une seule ; préparation
    remplacée, le compte repart d'elle ; confirmée, ou mandat fini autrement : l'annonce d'attente quitte la tête ;
    erreur de saisie : l'annonce dit que le titre était mal saisi et que ses actes restent ; Omar, sans courriel :
    elle est à lui poster.
  - `@security` : l'annonce ne peut pas s'écrire : la fin n'est pas confirmée ; elle dit le nom et le dernier jour,
    jamais le motif, ni la pièce, à tous, conseil compris ; le courriel ne contient pas le nom de Bruno ; le syndic
    du Parc ne la voit pas. Défauts à remettre : écrire l'annonce après la transaction ; oublier Bruno parmi qui est
    prévenu ; annoncer à chaque passage du travail de fond ; annoncer pour une révocation seulement.
- **Preuves** : `fin_annoncee_et_passation_ouverte`, pour sa part « annonce ».
- **Note** : décidé par délégation du PO, à part de 3.3, déjà pleine. Les deux textes sont ceux du
  [modèle](../../domaine/modele-de-domaine.md#ce-que-disent-les-annonces), mot pour mot. La révocation par
  l'assemblée se rejoue en 4.21, et la passation née avec la fin en 6.3. Qui lit la lettre de démission ou l'acte de
  décès est en 1.44.

### 3.4 : Lire et corriger ses données personnelles
- **En tant que** personne, **je veux** lire et corriger mes données, **afin d'**exercer mes droits.
- **Exigences** : FR-045, SEC-005, SEC-006, SEC-015, SEC-018, SEC-020
- **Points d'API** : `GET /moi/donnees`, `PUT /moi/coordonnees`
- **Après** : 1.4, 1.14, 2.7
- **Couches** : toutes · **Taille** : L
- **Écran** : `/moi` : mes données, qui a demandé la liste ; courriel en attente de confirmation, relu à chaque
  visite.
- **Critère** : Étant donné Nadia qui change son courriel, quand elle ouvre le lien reçu à la nouvelle adresse, alors ce
  courriel sert, sans mot de passe à poser. Avant cela, l'ancien reste en usage et il est prévenu.
- **Tests** :
  - `@happy` : lecture, avec qui a demandé la liste, par son nom, et quand ; adresse corrigée par la personne, son
    compte ouvert ; courriel changé, son attente se relit à chaque visite, puis il est confirmé.
  - `@negative` : lien de confirmation expiré ou déjà utilisé (cas 5) ; accès fermé pendant qu'un nouveau courriel
    attend : ce lien est refusé (cas 5) et aucun courriel n'est remplacé ; Nadia demande à changer son nom : aucune
    route ne le fait, et l'écran dit à qui s'adresser.
  - `@edge` : session de quatorze minutes acceptée pour changer de courriel, de seize refusée ; adresse et téléphone
    corrigés avec une session d'une heure ; coordonnées jamais confirmées effacées après quatre-vingt-dix jours, le
    titre reste à confirmer.
  - `@security` : personne n'agit sur la fiche d'un autre ; changer de courriel avec une session d'une heure est
    refusé (`code_recent_requis`) ; le lien de confirmation ne pose aucun mot de passe et n'ouvre aucune session ;
    un courriel déjà pris donne la même réponse ; un accès fermé après la sauvegarde reste fermé ; nouveau courriel
    demandé et accès fermé, à deux connexions : la fermeture d'abord, 401 `non_connecte` et aucun lien ne part, la
    demande d'abord, son lien est refusé. Défauts à remettre : écrire le nouveau courriel avant sa confirmation ;
    oublier le courriel en attente à la fermeture d'un accès ; se fier à la session lue avant le verrou.
- **Preuves** : `courriel_pris_reste_tu`, `courriel_confirme_par_la_nouvelle_adresse`,
  `effacees_apres_quatre_vingt_dix_jours` ; mutants M-SEC-006-3, M-SEC-020-2, M-SEC-020-5.
- **Note** : le code récent pour changer de courriel est décidé par délégation du PO. Avant l'ouverture du compte,
  l'administratrice corrige la fiche (1.16 et 1.20). La restauration en entier est en 1.17 et en 1.25. Un nom mal
  écrit se corrige par la commande du serveur (1.22). L'effacement est en 3.7. Qui a lu son adresse pour poster un
  recommandé se lit en 6.29. Ce que lit une personne remplacée par une correction se prouve en 6.21. La même paire
  avec un effacement se joue en 3.10. Les textes qui disent l'usage, les lecteurs, la durée et la source sont en
  3.15.

### 3.15 : Savoir à quoi servent mes données
- **En tant que** personne, **je veux** savoir à quoi sert chaque sorte de donnée, qui la lit et combien de temps,
  **afin d'**exercer mes droits.
- **Exigences** : FR-045, SEC-001, SEC-005, SEC-015, SEC-017, SEC-020, SEC-029
- **Points d'API** : aucun nouveau, `GET /moi/donnees`
- **Après** : 3.4, 1.35, 1.39
- **Couches** : application, http, écran · **Taille** : S
- **Écran** : `/moi` : pour chaque sorte, son usage, ses lecteurs, sa durée et sa source ; « Pas encore fixée. »
  quand la durée ne l'est pas ; mes droits et à qui me plaindre ; sans compte, à qui écrire.
- **Critère** : Étant donné Nadia connectée, quand elle ouvre « toutes mes données », alors chaque sorte dit son
  usage, ses lecteurs, sa durée et sa source, mot pour mot comme le contrat.
- **Tests** :
  - `@happy` : les textes de Nadia sont ceux de l'exemple « nadia » du contrat ; ses droits et l'Autorité de
    protection des données sont dits ; Sofia y lit un avertissement lu avant de continuer, avec ses phrases, l'acte
    et le moment (exemple « avertissements_lus » du contrat).
  - `@negative` : demande sans session : c'est refusé (cas 1, 401 `non_connecte`) et rien ne sort ; l'identifiant
    d'une autre personne ajouté à la demande ne change rien : Nadia ne reçoit que ses données.
  - `@edge` : personne sans titre, puis avec un titre clos : les mêmes textes, seules ses données changent ; aucune
    donnée d'une sorte, le texte reste ; 360 px ; avertissement montré, puis geste abandonné : la sorte
    « avertissements » ne le montre pas ; aucun avertissement lu : la sorte est vide et le dit.
  - `@security` : un mot témoin écrit dans la fiche d'une autre personne du même lot n'est pas dans la réponse ;
    aucun nom d'ACP ni de personne n'est dans les textes ; une donnée personnelle ajoutée à la table de
    l'architecture, sans sorte : le test est rouge ; la réponse, refus compris, n'est jamais gardée en cache ; sa
    taille est bornée ; un avertissement lu par Rosa n'est pas dans les données de Sofia ; qui lit l'acte lit ses
    phrases, jamais qui les a lues. Défauts à remettre : chercher par le lot, sans la personne ; ne rendre les
    textes qu'avec un titre ; les composer d'après les titres ; ne pas comparer à la table ; rendre les
    avertissements de l'acte, sans regarder la personne.
- **Preuves** : `donnees_de_soi_seulement`.
- **Note** : décidé par délégation du PO, à part de 3.4, déjà pleine. Les durées et la personne qui répond sans
  compte attendent l'ASBL, avant toute donnée réelle. L'écran affiche ces textes et n'en écrit aucun.
  L'avertissement d'un vote, avant puis après le PV transmis, et mes votes se prouvent en 4.30.

### 3.16 : Porter le numéro de l'ACP sur chaque document
- **En tant que** syndic, **je veux** que chaque document de l'ACP porte son numéro d'entreprise, **afin que** la
  mention voulue par la loi y soit sans que je la retape.
- **Exigences** : FR-001, FR-021, FR-024, FR-046, SEC-022
- **Points d'API** : aucun nouveau
- **Après** : 1.5, 2.7, 3.3
- **Couches** : domain, infrastructure, écran · **Taille** : S
- **Écran** : haut de chaque document et pied de chaque courriel : nom légal et numéro ; « numéro à compléter » s'il
  manque encore.
- **Critère** : Étant donné Les Tilleuls inscrits avec leur numéro, quand KoproGo produit un document ou un courriel
  en leur nom, alors le nom légal et ce numéro s'y lisent.
- **Tests** :
  - `@happy` : la liste des participants et le courriel d'une annonce portent les deux.
  - `@negative` : sorte de document ajoutée sans cet en-tête : le test, qui parcourt la liste fermée des sortes, est
    rouge ; numéro envoyé avec la demande d'un document (cas 4, `champ_invalide`) : c'est refusé et rien n'est
    produit.
  - `@edge` : numéro absent de l'inscription : le document sort avec « numéro à compléter », sans avertissement ;
    numéro corrigé : les documents suivants portent le nouveau, ceux déjà sortis ne changent pas.
  - `@security` : deux ACP dans la même file d'envoi, chaque document porte le numéro de la sienne ; un nom légal
    avec une balise s'imprime tel quel. Défauts à remettre : garder l'en-tête du document d'avant ; recomposer un
    ancien document ; imprimer le nom sans l'échapper.
- **Preuves** : `numero_sur_chaque_document`.
- **Note** : décidé par délégation du PO, d'après la règle B7. Convocation, PV, appel, décompte, dossier de vente,
  liste, export, lettre et courriel : chaque story qui en crée une sorte l'ajoute à la liste fermée, et ce test la
  couvre alors.

### 3.18 : Retenir l'effacement d'un représentant parti
- **En tant qu'**ACP, **je veux** que la personne qui représentait une société syndic rende le dossier avant son
  effacement, **afin que** rien ne se perde.
- **Exigences** : FR-045, FR-004, SEC-001, SEC-009
- **Points d'API** : aucun nouveau, `POST /moi/effacement`
- **Après** : 3.13, 1.41
- **Couches** : domain, application, écran · **Taille** : S
- **Écran** : `/moi` : effacement refusé, le dossier à remettre, ce qui y met fin et les deux recours.
- **Critère** : Étant donné Claire, qui ne représente plus la société restée syndic, et son dossier pas remis, quand
  elle demande son effacement, alors c'est refusé, et le refus nomme le dossier à remettre.
- **Tests** :
  - `@happy` : dossier de Claire remis au complet : l'effacement passe ; société dissoute, aucune remise déclarée :
    celui de Claire, qui la représentait, passe.
  - `@negative` : représentante partie, dossier pas remis, puis remis incomplet (cas 3, `regle_non_respectee`,
    exemple « dossier_a_remettre » du contrat) ; société dissoute, et Claire encore mandataire désignée du lot C2
    (cas 3, exemple « mandataire_de_lot ») : à chaque fois, c'est refusé, et la fiche et sa clé ne changent pas.
  - `@edge` : décès et dissolution, un test chacun : aucune remise n'est attendue, et ni pièce, ni explication n'est
    demandée ; au quatre-vingt-onzième jour sans remise, la représentante partie est encore retenue ; titre clos
    pour « erreur de saisie » : rien ne la retient ; Claire représente encore une autre société syndic : le refus
    nomme le titre en cours.
  - `@security` : le refus ne nomme ni l'ACP, ni un élément du dossier ; il est le même au jour 91 qu'avant ; il dit
    les deux recours. Défauts à remettre : ne chercher que les passations de la société ; retenir pour toute
    passation non remise ; libérer parce que la société reste syndic ; libérer à la fin des quatre-vingt-dix jours.
- **Preuves** : `representant_parti_retient`, `deces_dissolution_ne_retiennent_pas`.
- **Note** : décidé par délégation du PO, à confirmer par l'ASBL. La passation vient ici de données d'essai : elle
  s'ouvre avec la fin du titre en 6.43, et la remise est en 6.8. Un décès inscrit après une fin déjà confirmée ne
  change pas la remise attendue : la question 51 du modèle reste ouverte, et aucun geste ne le fait en 0.1.0.

### 3.5 : Montrer que l'ACP existe
- **En tant que** PO, **je veux** voir le flux 1 en entier, **afin de** juger l'incrément 1.
- **Exigences** : FR-001, FR-002, FR-003, FR-004, FR-005, FR-010, FR-011, FR-013, FR-050, SEC-001, SEC-017
- **Points d'API** : aucun
- **Après** : 1.7, 1.10, 1.11, 1.18, 1.25, 1.28, 1.29, 1.31, 2.6, 2.7, 2.9, 2.11, 1.35, 1.36, 1.37, 1.34, 3.2, 3.6,
  3.8, 3.10, 3.11, 3.12, 3.14, 1.38, 1.39, 1.42, 2.12, 2.13, 3.15, 3.16, 3.17, 3.18
- **Couches** : écran, tests · **Taille** : L
- **Écran** : tous ceux des epics 1 à 3, enchaînés, au clavier et à 360 px de large.
- **Critère** : Étant donné un serveur neuf, quand Sofia, créée par la commande, inscrit Les Tilleuls, alors Nadia y
  entre, et une personne sans titre ne voit rien. Sur 100 ACP de 19 lots et cinq ans d'histoire, 95 % des lectures
  répondent en moins de 300 ms, et aucune réponse ne dépasse 1 000 000 octets avant compression, fichiers des pièces
  exclus.
- **Tests** :
  - `@happy` : le parcours 1 de [parcours.json](../parcours.json) en entier, où Sofia inscrit Paul, Lin et Karim
    avant Bruno, le 8 sans l'accord au courriel, puis la reprise, les règles, la délégation et la liste du 9, avec
    un compte par rôle ; le flux 1 est filmé.
  - `@negative` : chaque geste refusé pendant le parcours rend le code, la règle et l'action que le contrat donne
    pour ce refus, avec l'article quand la loi en a un ; l'écran les montre tous, et le refus tient à l'un des cinq
    cas du modèle, et rien n'a changé dans l'ACP ; un avertissement où la personne renonce n'écrit rien.
  - `@edge` : tout au clavier et à 360 px, le parcours se termine sans rien perdre ; application au repos sous 128
    Mo, pages sous 300 Ko hors pièces ; l'attente sous le verrou de l'ACP est mesurée et notée, aucun seuil n'est
    fixé.
  - `@security` : une personne sans titre, puis avec un titre du Parc, essaie chaque page et chaque route : elle
    reçoit la réponse d'une ACP inconnue ; le gate `mesure` lit chaque lecture déjà construite avec chaque titre et
    garde la plus grande réponse. Défauts à remettre : retirer la politique de lignes d'une table ; rendre une liste
    entière sans la couper en pages.
- **Note** : cette story construit le gate `mesure` et sa base remplie, qui ne contient que ce qui existe à ce jour.
  La série A de [tests-intrusion.md](../tests-intrusion.md) se joue avant toute donnée réelle, et un scénario dont
  l'écran n'existe pas encore, avant qu'une donnée réelle y entre. Les votes s'ajoutent en 4.12, les comptes en
  5.11, la vente en 6.7. Si une réponse dépasse, sa liste passe en pages dans le contrat, on ne relève pas le
  chiffre. Tous ces chiffres sont des hypothèses à revoir à la première mesure.

### 3.8 : Lire l'essentiel d'abord et savoir à qui poster
- **En tant que** membre du conseil, **je veux** l'annonce importante en tête et la liste des personnes sans
  courriel, **afin que** personne ne soit oublié.
- **Exigences** : FR-046, FR-002, SEC-001, SEC-015, SEC-020, SEC-027
- **Points d'API** : aucun nouveau, `GET /acps/{acp}/annonces`
- **Après** : 3.3
- **Couches** : toutes · **Taille** : M
- **Écran** : `/acp/:id` : annonce importante en tête et jusqu'à quand, les autres par date ; liste « à poster »,
  nom et lot, pour le syndic et le conseil.
- **Critère** : Étant donné Omar, sans courriel, quand une annonce naît, alors Bruno et Paul lisent qu'il faut la
  lui poster, avec son nom et son lot, et Nadia ne voit pas cette liste.
- **Tests** :
  - `@happy` : convocation du 12 mars, en tête jusqu'à ce jour, puis à sa date parmi les autres ; Paul lit le nom et
    le lot d'Omar (exemple « conseil » du contrat), Nadia ses annonces sans cette liste (exemple
    « coproprietaire »).
  - `@negative` : Karim, comptable externe, demande les annonces : c'est refusé (cas 1), il ne lit ni annonce, ni
    liste, et rien ne change.
  - `@edge` : deux annonces importantes, la plus récente d'abord ; Omar sans lot, son nom seul est à poster ;
    courriel d'Omar à confirmer, ses annonces restent à poster, puis son lien utilisé, les suivantes ne le sont
    plus ; Claire, syndic, n'a pas utilisé son lien, ses annonces sont à poster ; Omar a un titre dans deux ACP,
    chaque syndic voit à poster les annonces de la sienne.
  - `@security` : `a_poster` est présent pour Bruno et Paul, absent, et non vide, pour Nadia ; il ne porte ni
    adresse, ni courriel, ni téléphone, ni la raison du papier ; aucun lecteur n'apprend qui a lu une annonce.
    Défauts à remettre : rendre une liste vide à Nadia ; rendre l'adresse avec le nom ; rendre à un syndic les
    annonces à poster des autres ACP d'Omar.
- **Note** : KoproGo ne note pas qui a lu une annonce. La personne qui a convoqué sans syndic lit cette liste pour
  la convocation et le PV, jusqu'au PV transmis : cela se prouve en 6.29. Limite de la 0.1.0 : sans compte ouvert au
  syndic ni au conseil, ce qui est à poster attend. Décidé par délégation du PO. Que le conseil voie à qui poster,
  avec le lot, est gardé par le PO le 2026-12-26.

### 3.7 : Faire effacer ses données
- **En tant que** personne sans titre en cours, **je veux** faire effacer mes données, **afin que** KoproGo n'en
  garde que ce que la loi demande.
- **Exigences** : FR-045, FR-003, SEC-005, SEC-007, SEC-009, SEC-015, SEC-018, SEC-020, SEC-024
- **Points d'API** : `POST /moi/effacement`
- **Après** : 3.4, 1.9, 1.17
- **Couches** : toutes · **Taille** : L
- **Écran** : `/moi` : demander l'effacement, refusé tant qu'un titre est en cours, avec quoi faire ; code trop
  ancien ; la dernière page : ce qui reste, et pourquoi.
- **Critère** : Étant donné Nadia, sans titre en cours, quand elle demande son effacement avec un code récent, alors
  sa fiche est effacée, toutes ses sessions se ferment, et la réponse, la dernière rendue, dit ce qui reste et
  pourquoi.
- **Tests** :
  - `@happy` : fiche effacée, les actes restent valables et gardent l'identifiant ; Nadia, sans second facteur,
    redonne son mot de passe, puis demande son effacement.
  - `@negative` : effacement par un copropriétaire en titre : c'est refusé (cas 3, `regle_non_respectee`, exemple
    « titre_en_cours » du contrat), la fiche et sa clé ne changent pas, et les sessions restent ouvertes.
  - `@edge` : code de quatorze minutes, accepté ; nom présent dans un PV, l'effacement passe et la réponse dit que
    ce nom reste, car le PV est un acte validé ; sauvegarde d'avant l'effacement, le journal rejoué efface de
    nouveau et ferme aussi les sessions.
  - `@security` : réussi, il ferme d'un seul coup toutes les sessions, sur tous les appareils, les liens, les codes
    et le second facteur ; refusé, il ne ferme rien ; avec un code de plus de quinze minutes, c'est refusé
    (`code_recent_requis`, exemple « code_recent » du contrat) et rien n'est effacé ; personne ne demande
    l'effacement d'une autre ; après l'effacement, la recherche du nom ou du courriel ne rend pas la fiche, à Sofia
    non plus ; une sauvegarde restaurée ne rend ni la fiche, ni les sessions, ni les liens. Défauts à remettre : ne
    fermer que la session en cours ; fermer avant de savoir si l'effacement passe ; oublier l'âge du code ; rendre
    la fiche effacée sans son nom ; restaurer sans rejouer les effacements.
- **Preuves** : `effacement_rejoue` ; mutant M-SEC-024-2.
- **Note** : décidé par délégation du PO. Le nom gardé dans un PV, et ce qu'il faut en dire, sont à confirmer par un
  juriste. Tout ce qui retient un effacement est en 3.13 : l'effacement ne s'ouvre à personne avant elle. Une fiche
  effacée ne sert plus : 3.9. L'effacement envoyé avec un autre geste est en 3.10, la restauration en 3.11,
  l'attente avant de répondre en 3.12.

### 3.6 : Garder une pièce de remboursement privée
- **En tant que** personne à qui un avoir sera rendu, **je veux** que la pièce qui le prouve reste fermée, **afin
  que** seul qui rembourse la lise.
- **Exigences** : FR-040, FR-034, SEC-001, SEC-012, SEC-014, SEC-015
- **Points d'API** : aucun nouveau, ceux de 3.1
- **Après** : 3.1, 1.8, 1.9, 1.10
- **Couches** : domain, application, écran · **Taille** : M
- **Écran** : `/acp/:id/dossier` : dépôt d'une pièce de remboursement, qui dit d'avance qui la lira ; refus d'une
  pièce commune ; liste sans elle.
- **Critère** : Étant donné une pièce de nature « remboursement » déposée par Bruno, quand Paul, du conseil, lit la
  liste des pièces, alors elle n'y est pas, et Bruno l'ouvre.
- **Tests** :
  - `@happy` : pièce déposée par Bruno, privée sans qu'il le demande (exemple « remboursement » du contrat), puis
    relue par Bruno.
  - `@negative` : pièce de remboursement déposée comme commune, ou avec des lecteurs choisis (cas 3,
    `champ_invalide`, exemple « remboursement_prive ») : à chaque fois, c'est refusé et rien n'est gardé.
  - `@edge` : Lin filtre sur « remboursement », la liste est vide, comme s'il n'y en avait aucune ; Claire, syndic
    suivante, ouvre la pièce déposée par Bruno, et Bruno, son titre clos, ne l'ouvre plus.
  - `@security` : Paul au titre du conseil, Lin, Karim, une personne déléguée sans le pouvoir de payer et un
    dépannage n'ont la pièce ni dans la liste, ni par un lien direct : la réponse est celle d'une pièce inconnue,
    mot pour mot, un test par titre ; aucune route ne change la nature d'une pièce. Défauts à remettre : garder la
    visibilité envoyée ; ne fermer que la pièce d'un autre compte ; fermer la lecture et pas la liste ; répondre que
    la pièce est réservée, à qui lit les comptes ou non ; lier la lecture à qui a déposé.
- **Note** : décidé par délégation du PO, accepté comme base de travail. Que le commissaire et le comptable externe
  contrôlent sans l'ouvrir est à confirmer par un comptable. Seul un remboursement cite ces pièces : le refus se
  prouve en 5.3 pour une charge, en 5.14 pour un avoir et en 6.4 pour un dossier de vente. La personne remboursée
  lit la sienne en 5.14. Là où le remboursement se lit, le texte « Cette pièce est privée. Votre titre ne l'ouvre
  pas. » se prouve en 5.14 et 5.9.

### 3.13 : Dire ce qui retient un effacement
- **En tant que** copropriétaire, **je veux** que l'effacement attende la fin d'un titre ou d'une désignation,
  **afin que** mon ACP ne perde pas qui agit pour elle.
- **Exigences** : FR-045, SEC-001, SEC-002, SEC-009
- **Points d'API** : aucun nouveau, `POST /moi/effacement`
- **Après** : 3.7, 1.26, 1.33, 2.5
- **Couches** : toutes · **Taille** : L
- **Écran** : `/moi` : effacement refusé tant qu'un titre est en cours, ou à venir, que la personne est le
  mandataire désigné d'un lot, ou qu'elle a un dossier de syndic à remettre, avec la raison, ce qui y met fin et les
  deux recours.
- **Critère** : Étant donné une personne sans aucun titre, mandataire désignée du lot C2, quand elle demande son
  effacement, alors c'est refusé, et l'écran dit qu'une désignation le retient et quoi faire.
- **Tests** :
  - `@happy` : dernier titre clos et désignation finie, dans toutes les ACP : l'effacement passe.
  - `@negative` : mandataire désigné d'un lot, sans aucun titre (cas 3, `regle_non_respectee`, exemple
    « mandataire_de_lot » du contrat) ; représentante d'une société, titre en cours ou à venir (cas 3, exemple
    « titre_en_cours ») ; titre ou désignation dont le jour est à venir (cas 3) ; remise déclarée, un élément sans
    pièce ni explication (cas 3, exemple « dossier_a_remettre ») ; une ACP ne répond pas, ou sa lecture échoue (503
    `service_indisponible`, avec la phrase de cette route, « effacement_peut_etre_fait ») : à chaque fois, c'est
    refusé, la fiche et sa clé ne changent pas, et les sessions restent ouvertes.
  - `@edge` : un autre mandataire désigné à sa place, l'effacement passe au jour où cette désignation prend effet,
    et reste refusé la veille, « mandataire_de_lot » ; lot dans une ACP où la personne n'a aucun titre, refusé
    aussi ; titre de société clos et un nouveau qui nomme une autre personne : le sien passe, celui de l'autre est
    refusé ; mandat de syndic échu, révoqué ou fini par une démission, un test chacun, à son nom, puis comme
    représentant, dossier pas remis : refusé (exemple « dossier_a_remettre »), avec ou sans successeur ; dernier
    élément expliqué, dossier remis en entier, ou titre clos pour « erreur de saisie » : il passe ; plusieurs
    raisons ensemble, une seule se dit : le titre, puis la désignation, puis le dossier ; chaque refus nomme
    l'événement qui y met fin, un test par raison.
  - `@security` : un titre, puis une désignation, dans la dernière de trois ACP : refusé, avec la raison, sans
    nommer l'ACP ni le lot ; chacun des trois refus dit les deux recours, l'Autorité de protection des données et le
    juge ; pendant cette recherche, une pièce est demandée : aucune ligne ; sauvegarde qui montre une désignation
    remplacée depuis : l'effacement est refait. Défauts à remettre : ne chercher que les titres ; ne chercher que
    les titres à son nom ; ne chercher que dans les ACP où la personne a un titre ; ne chercher que ce qui a
    commencé ; ignorer la fin d'une désignation ; libérer l'ancien mandataire dès l'inscription du nouveau ; compter
    un titre clos pour « erreur de saisie » ; tenir un mandat échu pour un titre en cours ; ne retenir que le mandat
    échu ; donner la même raison aux trois causes ; omettre les recours ; libérer dès qu'une remise est déclarée ;
    chercher sans ACP posée ; s'arrêter à la première ACP ; tenir zéro ligne pour « rien trouvé » ; passer à l'ACP
    suivante après une erreur ; poser la portée ordinaire de l'ACP ; juger de nouveau l'effacement au rejeu.
- **Preuves** : `remise_incomplete_retient`.
- **Note** : décidé par délégation du PO. Ce qui retient l'effacement est à confirmer par un juriste : la
  désignation, la société représentée et le dossier à remettre. Le dossier et sa remise viennent ici de données
  d'essai : les vrais sont en 6.34. La recherche dans toutes les ACP est celle de 1.26. Sa portée se rejoue avec un
  vote en 4.7, puis avec un appel en 5.6 : ils n'existent pas encore. Le représentant parti, le décès et la
  dissolution sont en 3.18. Une désignation finie par une vente ne retient plus rien : cela se prouve en 6.30, avec
  l'effacement et la confirmation envoyés ensemble.

### 3.9 : Refuser une fiche effacée
- **En tant que** personne effacée, **je veux** que mon ancienne fiche ne serve plus jamais, **afin que**
  l'effacement soit définitif.
- **Exigences** : FR-002, FR-045, SEC-003, SEC-005, SEC-014, SEC-020, SEC-024
- **Points d'API** : aucun
- **Après** : 1.22, 1.27, 1.42, 3.13
- **Couches** : toutes · **Taille** : L
- **Écran** : `/administration` : fiche effacée, et quoi faire : inscrire la personne de nouveau. La recherche ne la
  montre pas.
- **Critère** : Étant donné Nadia, effacée, quand Sofia vise son ancienne fiche pour un nouveau titre, alors c'est
  refusé, « fiche_effacee », et l'écran dit de l'inscrire de nouveau : elle aura une fiche neuve.
- **Tests** :
  - `@happy` : Nadia inscrite de nouveau, même nom et même courriel : une fiche neuve, un nouvel identifiant ;
    « toutes mes données » ne montre rien d'avant.
  - `@negative` : après un vrai effacement, un test par geste : adresse et courriel (`regle_non_respectee`, exemple
    « fiche_effacee » de la route `personnes`), titre à son nom, puis comme représentante d'une société, titulaire
    d'un lot, mandataire d'un lot, délégation : à chaque fois, c'est refusé (cas 3) dès la préparation, et rien ne
    change ; titre, puis délégation préparés avant l'effacement, à son nom, puis comme représentante : la
    confirmation est refusée (cas 3), avec la même raison ; chaque geste de la commande qui vise une personne (1.12,
    1.13, 1.14, 1.15, 1.22, 1.27) : refusé (cas 3), et elle dit pourquoi.
  - `@edge` : sans le titre, ou sans code récent : 403, que la fiche soit effacée ou non ; personne que l'appelant
    ne peut pas citer : elle reste inconnue, effacée ou non ; version dépassée et fiche effacée ensemble :
    « fiche_effacee ».
  - `@security` : lien d'activation, lien de mot de passe oublié, lien d'un nouveau courriel, code de secours et
    session d'avant l'effacement, un test chacun : refusés, et ni mot de passe, ni second facteur ne se pose sur
    cette fiche ; aucun geste ne crée de clé pour elle, et chiffrer pour elle est une erreur ; ni une réponse, ni
    une trace ne relie l'ancienne fiche à la neuve. Défauts à remettre : ne vérifier qu'à la confirmation, puis qu'à
    la préparation ; oublier un des gestes, ou la commande ; ne regarder que la personne qui a le titre ; répondre
    `etat_change` ; regarder la fiche avant le titre ; dire « effacée » d'une personne d'une autre ACP ; contrôler
    la version d'abord ; garder l'empreinte du courriel ; retrouver l'ancienne fiche ; noter l'ancien identifiant ;
    créer la clé qui manque ; n'annuler que les sessions ; oublier le courriel en attente.
- **Note** : décidé par délégation du PO. Cette story tient le test commun, avec un vrai effacement, et la liste des
  gestes. Chaque geste plus tardif ajoute le sien : procuration et présence en 4.5, vote en 4.7, PV en 4.9 et 4.16,
  avoir en 5.14, constat en 6.10, sa confirmation en 6.16.

### 3.10 : Effacer pendant qu'un autre geste avance
- **En tant que** personne qui demande son effacement, **je veux** qu'il passe en entier ou pas du tout, **afin
  qu'**aucun autre geste ne le défasse.
- **Exigences** : FR-045, SEC-005, SEC-006, SEC-009, SEC-018
- **Points d'API** : aucun
- **Après** : 1.32, 1.42, 3.13
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun à elle : `/moi` montre le refus et sa raison, ou renvoie à `/connexion`.
- **Critère** : Étant donné Nadia qui demande son effacement pendant que Sofia lui inscrit un titre, quand les deux
  gestes finissent, alors un seul est passé, et l'autre dit pourquoi.
- **Tests** :
  - `@happy` : effacement, puis inscription d'une autre personne : les deux passent.
  - `@negative` : titre, puis titulaire d'un lot, inscrit et effacement de la même personne : l'effacement est
    refusé (cas 3, `regle_non_respectee`, « titre_en_cours »), ou l'inscription l'est (cas 3, `regle_non_respectee`,
    « fiche_effacee ») ; mandataire d'un lot inscrit : de même, avec « mandataire_de_lot » ; accès fermé, puis mot
    de passe posé, un test chacun, et effacement : le geste d'abord, l'effacement est refusé (cas 1, 401
    `non_connecte`) et rien n'est effacé, l'effacement d'abord, il vaut et le geste est refusé (cas 1).
  - `@edge` : mandat de syndic de Bruno échu, dossier d'essai remis, titre de son successeur clos et effacement de
    Bruno : dans les deux ordres, les deux passent, sans blocage ; recherche commencée avant minuit et finie après :
    un seul jour pour toutes les ACP.
  - `@security` : effacement d'abord, un test chacun : une connexion, puis une connexion pour un code récent, reçoit
    401 `connexion_refusee` ; un mot de passe oublié reçoit 202 et aucun lien ne part ; l'usage d'un lien est
    refusé, « lien_inutilisable » ; un second facteur préparé, puis activé, et un nouveau courriel demandé reçoivent
    401 `non_connecte` ; l'autre geste d'abord : sa session se ferme et son lien est refusé. Défauts à remettre : ne
    prendre que l'ACP ; chercher un titre avant de verrouiller la fiche ; ne pas relire la fiche à l'inscription ;
    ne chercher que les titres ; ne chercher que ce qui a commencé ; se fier à la session lue avant le verrou ;
    oublier l'effacement parmi les états relus à la connexion ; créer le lien sans relire ; relire l'horloge à
    chaque ACP.
- **Note** : décidé par délégation du PO. Chaque paire se joue à deux connexions, dans les deux ordres, sur
  PostgreSQL. La fin d'une désignation et l'effacement envoyés ensemble se jouent en 6.30, la signature d'un PV en
  4.16, un avoir remboursé en 5.14, la remise d'un dossier en 6.34.

### 3.11 : Garder une fiche effacée après une restauration
- **En tant que** personne effacée, **je veux** qu'une sauvegarde ne rende pas ma fiche, **afin que** l'effacement
  tienne.
- **Exigences** : FR-045, FR-050, SEC-005, SEC-020, SEC-024
- **Points d'API** : aucun, une commande sur le serveur
- **Après** : 1.17, 1.25, 3.9
- **Couches** : application, adapter, commande · **Taille** : M
- **Écran** : aucun, une commande sur le serveur.
- **Critère** : Étant donné une sauvegarde d'avant l'effacement de Nadia, quand l'exploitant rejoue le journal,
  alors sa fiche est comme après l'effacement : la marque, la clé, le courriel et son empreinte.
- **Tests** :
  - `@happy` : sauvegarde restaurée, journal rejoué, fiche effacée ; son courriel est libre, et une autre fiche peut
    le porter.
  - `@negative` : après le rejeu, chaque geste de la liste de 3.9 est refusé (cas 3), « fiche_effacee », et rien ne
    change.
  - `@edge` : journal sans la ligne de l'effacement, clé de Nadia dans la liste des clés détruites : la fiche est
    effacée, marque comprise ; rejoué deux fois, même état ; clé d'une pièce dans la liste, puis clé d'une fiche que
    la sauvegarde ne connaît pas : aucune fiche ne change et le rejeu passe.
  - `@security` : après chaque rejeu, avec la ligne, puis par la seule liste des clés : son courriel, ses sessions
    et ses liens d'avant sont refusés. Défauts à remettre : ne rejouer que la clé, sans la marque ; garder
    l'empreinte ; faire refuser le rejeu par la fonction qui refuse une fiche effacée ; ne rendre que la fiche
    illisible ; tenir toute clé pour celle d'une personne ; échouer sur une fiche inconnue.
- **Note** : décidé par délégation du PO. Les gestes à refaire pour une personne effacée sont en 1.25. Garder le
  journal et la liste des clés détruites hors de la machine dépend de Sluis, dans un délai encore à convenir (ADR
  0071) : cela se prouve en recette, pas ici.

### 3.12 : Attendre avant de répondre à un effacement
- **En tant que** personne qui demande son effacement, **je veux** une réponse qui ne promet que ce qui est fait,
  **afin de** savoir où j'en suis.
- **Exigences** : FR-045, SEC-005, SEC-007, SEC-024
- **Points d'API** : aucun nouveau, `POST /moi/effacement`
- **Après** : 3.9
- **Couches** : toutes · **Taille** : M
- **Écran** : `/moi`, dernière page : réponse attendue ; « Votre effacement est peut-être déjà fait. Si vous ne
  pouvez plus vous connecter, il l'est. », sans ce qui reste.
- **Critère** : Étant donné l'effacement de Nadia, dont la ligne du journal tarde, quand dix secondes passent, alors
  la réponse dit qu'il est peut-être déjà fait, et comment le savoir.
- **Tests** :
  - `@happy` : ligne du journal sortie, clé détruite et inscrite dans la liste des clés détruites : 201, avec ce qui
    reste et pourquoi.
  - `@negative` : sortie du journal retenue plus de dix secondes, puis base des clés injoignable, un test chacun :
    503 `service_indisponible` (exemple « effacement_peut_etre_fait » du contrat), sans ce qui reste ; la fiche est
    effacée, les sessions sont fermées, et la même demande est refusée (cas 1, 401 `non_connecte`).
  - `@edge` : sortie retenue, puis libérée avant dix secondes : 201 après, jamais avant ; après un 503, la ligne et
    la clé suivent, une seule fois.
  - `@security` : un autre geste sur la même fiche pendant cette attente n'attend pas, et reçoit « fiche_effacee ».
    Défauts à remettre : répondre dès la transaction validée ; rendre le 503 commun ; annuler l'effacement ;
    répondre 201 sans attendre la clé ; laisser la clé en vie ; attendre avec le verrou tenu.
- **Note** : décidé par délégation du PO. Les dix secondes sont à revoir à la première mesure.

### 3.14 : Garder de la place et des pièces entières
- **En tant que** copropriétaire, **je veux** qu'une personne ne remplisse pas l'espace de l'ACP, et qu'une pièce
  altérée ne me soit jamais rendue, **afin de** me fier au dossier.
- **Exigences** : FR-040, SEC-007, SEC-009, SEC-017
- **Points d'API** : aucun nouveau, `POST /acps/{acp}/pieces` et `GET /acps/{acp}/pieces/{piece}`
- **Après** : 3.1, 1.8
- **Couches** : domain, application, adapter, écran · **Taille** : M
- **Écran** : `/acp/:id/dossier` : ma part atteinte, réserve gardée au syndic, limite de l'ACP atteinte, trois
  phrases ; pièce altérée : elle ne s'ouvre pas, l'exploitant est prévenu.
- **Critère** : Étant donné Nadia, qui a déjà déposé 500 000 000 octets, quand elle dépose encore une pièce, alors
  c'est refusé (`quota_atteint`, exemple « part » du contrat), et le syndic dépose toujours.
- **Tests** :
  - `@happy` : dépôts jusqu'à la part exacte d'une personne, puis jusqu'à la limite de l'ACP par le syndic ; pièce
    déchiffrée, comparée à son empreinte, puis rendue.
  - `@negative` : un octet de plus que sa part (exemple « part ») ; à 4 000 000 000 octets déjà gardés, dépôt de
    Nadia (exemple « reserve ») ; un octet de plus que la limite de l'ACP, par le syndic (exemple « quota ») : à
    chaque fois, c'est refusé (cas 5), la raison est dite, et rien n'est gardé.
  - `@edge` : la part compte tous les titres de la personne dans l'ACP, et pas ceux d'une autre ACP ; qui tient une
    séance dépose encore dans la réserve ; deux dépôts ensemble, dont un seul tient, un seul passe.
  - `@security` : pièce changée d'un octet dans le stockage : 409 `piece_alteree`, aucun octet n'est rendu, le
    journal et l'alerte le disent, et une autre pièce s'ouvre toujours ; le refus d'un dépôt ne nomme personne.
    Défauts à remettre : rendre la pièce sans comparer son empreinte ; ne plus tenir la part d'une personne ; ouvrir
    la réserve à tous ; juger la part hors de la transaction.
- **Preuves** : `piece_comparee_avant_d_etre_rendue`, `part_d_une_personne`, `reserve_du_quota` ; mutants
  M-SEC-007-2, M-FR-040-1, M-FR-040-2.
- **Note** : décidé par délégation du PO : 500 000 000 octets par personne, et la réserve dès 4 000 000 000, à
  revoir à la première mesure.
