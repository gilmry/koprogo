# Epic 0 : Fondations

Rien de visible pour une copropriété, mais aucune autre story ne peut tourner sans elles.

### 0.1 : Lancer le squelette
- **En tant que** développeur neuf, **je veux** tout lancer avec une commande, **afin de** contribuer
  sans rien installer d'autre que bash, git et Docker.
- **Exigences** : ADR 0064, SEC-026
- **Points d'API** : aucun
- **Après** : rien
- **Couches** : toutes · **Taille** : L
- **Écran** : la page d'accueil, seule, sans donnée.
- **Critère** : Étant donné un clone neuf, quand je lance la commande, alors l'écran d'accueil répond et
  les gates passent.
- **Tests** :
  - `@happy` : clone, lancement, page d'accueil, gates verts.
  - `@negative` : une variable absente : le démarrage est refusé, la variable est nommée, et rien n'est écrit en
    base.
  - `@edge` : second lancement sur une base déjà migrée, rien ne se rejoue et l'écran d'accueil répond ; port déjà
    pris, le lancement s'arrête et nomme le port.
  - `@security` : une dépendance dont une faille grave est publiée bloque les gates ; une version non figée
    aussi. Défaut à remettre : ajouter une telle dépendance.
- **Note** : `kit-actix` à une révision fixe, domaine d'exemple retiré. Le gate `architecture` refuse un module qui
  dépend dans le mauvais sens et un cas d'usage sans accès. Son autotest pose un défaut de chaque sorte dans un
  projet d'essai, et le voit. Les gates de motifs interdits sont en 0.8, ceux des mutants en 0.11 et en 0.9.

### 0.2 : Tenir le contrat d'API
- **En tant que** développeur de l'écran, **je veux** que serveur, écran et fichier disent la même chose,
  **afin de** ne jamais coder contre un contrat périmé.
- **Exigences** : ADR 0068, SEC-010, SEC-016, SEC-017, SEC-022
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : http, écran, CI · **Taille** : L
- **Écran** : aucun à elle ; le client généré sert à tous. Un refus désigne le champ, à côté de lui.
- **Critère** : Étant donné une route qui rend un champ absent du fichier, quand les gates tournent, alors
  ils sont rouges et nomment le champ.
- **Tests** :
  - `@happy` : serveur, client généré et fichier concordent ; le client régénéré ne change pas ; un même test lit
    chaque exemple du contrat, demande, réponse et refus, sans liste à part : chacun passe dans les types du serveur
    et en ressort identique, et chaque refus est rendu avec le même `code`, la même `raison` et la même `regle` ; le
    nombre d'exemples joués est celui du contrat, moins ceux des routes « à venir », comptés et nommés.
  - `@negative` : sur chaque route qui reçoit un corps, un corps d'un autre format : 415 `format_refuse`, sans être
    lu ; champ en trop, en moins, ou d'un autre type : la demande est refusée (cas 4) et rien ne change en base.
  - `@edge` : route « à venir » absente du serveur, acceptée ; la même, déjà servie mais encore dans la liste,
    refusée ; route servie sans être au contrat, rouge ; code déclaré sans test, rouge ; code rendu sans être
    déclaré, rouge ; un même test joue 408, 413, 415, 429 et 503 sur la liste des routes du contrat, chacune quand
    elle est servie ; un refus désigne le champ, jamais sa valeur.
  - `@security` : le serveur refuse un champ inconnu, un texte de 10 Mo et une page de plus de cent éléments ; un
    texte avec une balise s'affiche tel quel, sans s'exécuter ; aucune page ne s'affiche dans le cadre d'un autre
    site. Défauts à remettre : retirer la règle du cadre ; ignorer le champ inconnu ; retirer une borne ; afficher
    le texte sans l'échapper ; rendre un code que le contrat ne déclare pas ; servir une route absente du contrat ;
    sauter un exemple ; rendre un refus avec une autre `regle`.
- **Preuves** : `champ_inconnu_refuse`, `octet_nul_refuse`, `jamais_dans_un_cadre`, `politique_de_contenu`,
  `borne_exacte_du_contrat`, `chaque_exemple_du_contrat_joue` ; mutants M-SEC-010-1, M-SEC-010-3, M-SEC-016-5,
  M-SEC-022-4, M-SEC-017-1.
- **Note** : une réponse que le serveur compose n'a pas de borne dans le contrat : sa taille est mesurée par le gate
  `mesure`, construit en 3.5.
  Aucun point d'API n'est servi ici : les trois mutants M-SEC-010-1, M-SEC-010-3 et M-SEC-017-1 se jouent sur une
  route d'essai, présente dans les seuls tests, jamais dans l'image à livrer. Chaque story qui sert une route la fait
  entrer dans les mêmes tests.

### 0.3 : Exiger un accès, dans le code et dans la base
- **En tant qu'**ACP, **je veux** que nul n'entre sans titre, **afin d'**être la seule maîtresse de mes
  données.
- **Exigences** : FR-005, ADR 0065, SEC-001, SEC-002, SEC-003, SEC-020, SEC-021
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : domain, application, adapter · **Taille** : L
- **Écran** : aucun à elle ; une page sans droit et une page inconnue se ressemblent.
- **Critère** : Étant donné deux ACP, quand une requête écrite sans filtre tourne avec l'accès des
  Tilleuls, alors elle ne rend que les lignes des Tilleuls.
- **Tests** :
  - `@happy` : lecture et écriture avec l'accès de la bonne ACP ; pour chaque rôle, `droits` égale la
    matrice.
  - `@negative` : aucun accès posé, aucune ligne n'est visible et toute écriture est refusée (cas 1), sans rien
    changer ; citer une personne qui n'a, et n'a eu, aucun titre dans l'ACP est refusé (cas 1), avec la même réponse
    que pour une personne inconnue, et rien ne s'écrit.
  - `@edge` : deux demandes de deux ACP sur la même connexion réutilisée, chacune ne reçoit que ses lignes ; titre
    qui finit aujourd'hui, il vaut jusqu'à minuit, heure de Bruxelles, et plus rien ensuite ; titre clos par une
    vente, accès réduit à « ma part ».
  - `@security` : fabriquer un accès hors de son service ne compile pas, ni appeler un geste sensible avec un accès
    ordinaire ; citer l'objet d'une autre ACP échoue en base ; une demande rejouée avec la clé d'une autre personne,
    ou avec la sienne une fois le titre clos, ne rend rien ; un droit perdu entre les deux envois : même code, même
    identifiant, et un corps recomposé, sans ce qui n'est plus permis ; la fiche tient en deux lignes, le nom et les
    coordonnées : pour un mandataire de lot jamais titulaire, désignation en cours, à venir ou finie, et pour le
    représentant d'une société, titre en cours ou clos, la base laisse lire le nom dans l'ACP, et aucune ligne de
    coordonnées, quel que soit le titre de qui lit ; ce même nom, depuis une ACP où rien ne nomme la personne,
    aucune ligne. Défauts à remettre : retirer la politique de lignes d'une table d'ACP, puis celle de `personnes` ;
    garder l'état du titre en mémoire ; rendre la réponse gardée avant de vérifier l'accès ; garder le corps de la
    réponse ; une politique du nom au titre seul ; ne regarder que la désignation en cours ; ne garder que les
    titres en cours ; ouvrir la fiche entière ; oublier l'ACP dans la condition.
- **Preuves** : `base_sans_filtre_une_seule_acp`, `titre_d_une_autre_personne`, `portee_finie_avec_la_transaction`,
  `chaque_table_a_sa_politique`, `cle_etrangere_composee`, `personne_d_ailleurs_comme_inconnue`,
  `mandat_echu_des_le_lendemain`, `jour_de_bruxelles`, `titre_clos_pendant_la_session`,
  `titre_a_confirmer_sans_droit`, `acces_avant_la_reponse_gardee`, `cle_d_une_autre_personne`,
  `meme_cle_autre_contenu`, `meme_cle_deux_fois_ensemble`, `rejeu_avec_les_droits_du_moment`, `rien_en_cache` ;
  mutants M-SEC-001-1, M-SEC-001-2, M-SEC-001-3, M-SEC-001-4, M-SEC-002-1, M-SEC-002-2, M-SEC-003-1, M-SEC-003-2,
  M-SEC-003-4, M-SEC-003-5, M-SEC-021-1, M-SEC-021-2, M-SEC-021-3, M-SEC-021-4, M-FR-005-1.
- **Note** : la table « Qui peut quoi » de l'architecture est écrite ici, en entier. `personnes` et `fiches` n'ont
  pas d'`acp_id` : elles ont leur propre politique. L'identifiant d'une personne est tiré au hasard (v4). Les
  désignations et les titres de société viennent ici de données d'essai : à qui chaque nom se montre se prouve en
  1.33 et en 2.5. Le temps d'un rejeu et la clé qui calcule l'empreinte d'une demande sont en 0.13.

### 0.4 : Rendre un acte immuable
- **En tant que** copropriétaire, **je veux** qu'un acte validé ne bouge plus, **afin de** m'y fier.
- **Exigences** : FR-041, ADR 0066, SEC-007
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : domain, adapter · **Taille** : M
- **Écran** : aucun.
- **Critère** : Étant donné un acte validé, quand on tente de le modifier en SQL, alors la base refuse.
- **Tests** :
  - `@happy` : brouillon, validé, puis remplacé par un second acte ; l'acte et son annonce s'écrivent
    ensemble.
  - `@negative` : modifier ou supprimer un acte validé ou l'une de ses lignes : c'est refusé (cas 2), et l'acte et
    ses lignes restent tels quels ; annonce impossible à écrire, l'acte est refusé et rien n'est écrit.
  - `@edge` : deux validations en même temps, une seule réussit ; deux remplaçants, le second est refusé.
  - `@security` : le compte de l'application ne peut ni vider la table, ni retirer le déclencheur. Défaut à
    remettre : lui rendre le droit de modifier la table.
- **Preuves** : `application_sans_droit_de_retouche`, `declencheur_refuse_au_proprietaire`,
  `empreinte_d_une_valeur_connue` ; mutants M-SEC-007-3, M-SEC-007-4, M-SEC-007-5.
- **Note** : deux types communs naissent ici, avec le premier acte : `PieceId`, la pièce que cite un acte, et
  `Avis`, l'annonce écrite dans la même transaction. La lecture et l'envoi des annonces viennent en 3.3.

### 0.5 : Signer la preuve avec l'acte
- **En tant que** copropriétaire, **je veux** une preuve pour chaque acte, **afin de** voir toute retouche.
- **Exigences** : FR-041, ADR 0067, SEC-007, SEC-009, SEC-025
- **Points d'API** : aucun
- **Après** : 0.4
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun.
- **Critère** : Étant donné une signature indisponible, quand on valide un acte, alors ni l'acte ni la
  preuve ne sont écrits.
- **Tests** :
  - `@happy` : trois actes, trois entrées qui se suivent, chaîne vérifiée ; chaque acte a son sel, de seize octets
    au moins, et le contenu relu redonne la même empreinte ; une entrée écrite sous un format plus ancien se vérifie
    encore.
  - `@negative` : signature en panne, ou plus de deux secondes : l'acte est refusé et rien n'est écrit ; coffre qui
    ne répond pas pendant une vérification : 503 `service_indisponible`, et rien n'est dit intact.
  - `@edge` : deux actes à la même seconde, deux entrées qui se suivent et la vérification passe ; deux ACP valident
    ensemble, aucune n'attend l'autre.
  - `@security` : une ligne changée avec le compte propriétaire de la base est trouvée, à la bonne entrée ; aucun
    nom, montant ni texte libre dans la chaîne ; la clé de signature ne s'exporte pas, et la clé locale est refusée
    hors développement ; deux contenus découpés autrement donnent deux empreintes ; le compte du serveur au coffre a
    quatre droits, signer, envelopper, ouvrir et calculer l'empreinte d'une demande ; lire, créer, exporter ou
    supprimer une clé : refusé, un test chacun ; une clé ne sert qu'à son usage ; deux actes identiques dans la même
    ACP, puis un acte et sa correction : à chaque fois, les empreintes de leur contenu diffèrent ; hasard en échec :
    rien n'est inscrit. Défauts à remettre : valider l'acte avant la signature ; démarrer avec la clé de l'essai ;
    élargir la politique du coffre ; une seule clé pour tout ; coller les champs sans leur longueur ; tirer le sel
    une fois par ACP.
- **Preuves** : `coffre_muet_rien_d_ecrit`, `cle_locale_refusee`, `champs_haches_sans_confusion`,
  `sel_propre_a_chaque_acte` ; mutants M-SEC-009-1, M-SEC-025-2.
- **Attention** : le format doit être fixé chez Kongruenz avant toute donnée réelle.

### 0.6 : Protéger les fiches et les fichiers
- **En tant que** personne, **je veux** que mes données soient chiffrées, **afin qu'**une base volée ne dise
  rien de moi.
- **Exigences** : FR-040, FR-045, ADR 0069, ADR 0071, SEC-007, SEC-015, SEC-024, SEC-025
- **Points d'API** : aucun
- **Après** : 0.3
- **Couches** : application, adapter · **Taille** : L
- **Écran** : aucun à elle ; une fiche effacée se dit « effacée », partout où son nom se lirait.
- **Critère** : Étant donné la clé d'une personne détruite, quand on lit sa fiche, y compris dans une
  sauvegarde, alors elle est illisible.
- **Tests** :
  - `@happy` : écrire puis lire une fiche et un fichier ; chaque pièce a sa clé, enveloppée par celle de l'ACP ; le
    même texte chiffré deux fois donne deux résultats (AES-256-GCM) ; un effacement écrit sa ligne dans le journal
    des gestes : rang, geste, identifiants, moment ; une sauvegarde restaurée est marquée, le journal est rejoué,
    l'effacement revient.
  - `@negative` : coffre injoignable, lire un nom est refusé, aucune fiche ne change, et les dates et les montants
    se lisent encore ; journal absent, illisible ou avec un rang manquant : le rejeu est refusé, le dit, ne change
    rien et laisse la marque.
  - `@edge` : deux personnes au même nom, deux fiches et deux clés : effacer l'une laisse l'autre lisible ; clé
    détruite pendant une lecture, la lecture suivante dit que la fiche est effacée ; journal rejoué deux fois, même
    résultat ; geste refusé, aucune ligne et aucun rang sauté.
  - `@security` : un fichier chiffré mis à la place d'un autre ne se déchiffre pas ; une contrainte qui échoue sur
    un courriel ne l'écrit ni dans les journaux, ni dans l'erreur ; une sauvegarde d'avant l'effacement est
    restaurée, la commande est jouée, la fiche et l'empreinte du courriel restent introuvables ; un nom, un
    courriel, une adresse et un motif témoins ne sont pas dans le journal des gestes ; le compte de l'application
    ajoute une ligne au journal, sans pouvoir la modifier ni la supprimer. Défauts à remettre : laisser passer
    l'erreur brute de la base ; ne pas rejouer la liste des clés détruites ; tenir un journal absent pour un journal
    vide ; écrire la fiche dans le journal ; donner à l'application le droit de le modifier.
- **Preuves** : `erreur_de_base_sans_detail`, `temoins_absents_des_journaux`, `secret_masque_a_l_affichage`,
  `une_valeur_une_ligne`, `pas_pret_avant_le_rejeu`, `sessions_et_liens_annules` ; mutants M-SEC-015-1, M-SEC-015-2,
  M-SEC-015-3, M-SEC-015-4, M-SEC-024-1, M-SEC-024-3.
- **Note** : les clés vivent dans leur propre base, avec la liste des clés détruites. Cette liste et le journal se
  rejouent ensemble. Leur garde hors du serveur dépend de Sluis (ADR 0071) : elle se prouve en recette, pas ici. La
  marque empêche le serveur de se dire « prêt » : cela se voit en 0.7. Les autres gestes, et la réouverture en
  entier, sont en 1.17.

### 0.7 : Livrer une image
- **En tant qu'**exploitant (Sluis), **je veux** une image unique et ses besoins écrits, **afin de** la
  mettre en service sans lire le code.
- **Exigences** : ADR 0071, SEC-008, SEC-017, SEC-025, SEC-026, SEC-028
- **Points d'API** : aucun
- **Après** : 0.2, 0.5, 0.6
- **Couches** : CI, livraison · **Taille** : L
- **Écran** : aucun, une image et des commandes sur le serveur. Une page dit « service indisponible » tant qu'il
  n'est pas prêt.
- **Critère** : Étant donné l'image et une base vide, quand je joue les migrations puis lance le serveur,
  alors il se dit « prêt ».
- **Tests** :
  - `@happy` : migrations, démarrage, « vivant », puis « prêt » ; la fin de chaque chaîne et le dernier rang du
    journal des gestes s'écrivent chaque jour dans les journaux.
  - `@negative` : schéma d'une autre version, secret absent, ou base restaurée encore marquée : le service est
    refusé, le serveur ne se dit pas prêt et nomme ce qui manque, et la base ne change pas.
  - `@edge` : image précédente sur le nouveau schéma, elle marche ; deux serveurs, un seul courriel envoyé.
  - `@security` : aucun outil superflu ni secret dans l'image, désignée par son empreinte, avec la liste de ses
    composants ; une demande plus grosse que la limite de sa route est refusée (413 `demande_trop_lourde`), et la
    lecture s'arrête à cette limite ; trop lente, elle est coupée (408) : cinq secondes pour les en-têtes, trente
    pour le corps, trois cents pour une pièce ; seuls les cinq voisins prévus sont appelés, et les mesures ne
    répondent pas à l'entrée. Défauts à remettre : démarrer avec le secret de l'essai ; mettre une adresse dans un
    document produit et attendre un appel ; croire l'en-tête d'adresse d'une entrée non déclarée.
- **Preuves** : `fin_sortie_chaque_jour`, `aucun_secret_par_defaut`, `secret_d_essai_refuse`, `entree_non_declaree`,
  `mesures_fermees_a_l_entree`, `adresse_jamais_suivie` ; mutants M-SEC-008-3, M-SEC-025-1, M-SEC-025-3,
  M-SEC-028-1, M-SEC-028-2, M-SEC-028-3.
- **Note** : la boucle qui envoie les courriels en file est écrite ici. Le [plan de gestion des
  vulnérabilités](../plan-vulnerabilites.md) est un document à part, à appliquer avant la première recette. Le
  chiffrement vers les cinq voisins est en 0.10. Ce que Sluis garantit est dans l'ADR 0071 et se prouve en recette,
  pas dans cette story. Les limites de demandes par personne et par ACP viennent en 1.8, et la commande du serveur
  s'ajoute à cette image en 1.12. Aucune mise en ligne.

### 0.8 : Refuser les motifs interdits
- **En tant que** développeur, **je veux** que les gates refusent une écriture dangereuse, **afin que** la règle ne
  dépende pas de ma mémoire.
- **Exigences** : ADR 0064, ADR 0072, SEC-026
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : CI, harness · **Taille** : M
- **Écran** : aucun.
- **Critère** : Étant donné une branche qui assemble une requête SQL à la main, quand les gates tournent, alors
  `opengrep` est rouge et nomme la règle, le fichier et la ligne.
- **Tests** :
  - `@happy` : les gates `lint` et `opengrep` passent sur le squelette ; `codeql` se joue sur `main` et montre ses
    résultats, sans bloquer.
  - `@negative` : pour chacune des dix-huit règles de [preuves-securite.md,
    § 5](../preuves-securite.md#5-règles-de-codage-sûr) qui bloque par un outil de ces gates, un exemple qui la
    viole : le gate est rouge, et rien ne se fusionne.
  - `@edge` : pour chaque règle locale, un exemple qui la respecte passe ; la règle 8 a la sienne, un corps reçu qui
    accepte un champ inconnu ou qui emploie `flatten` ; une exception écrite à côté de la ligne, avec sa raison,
    passe et se compte, sans raison, elle est refusée ; les règles 6 et 15 montrent sans bloquer.
  - `@security` : l'autotest joue les deux exemples de chaque règle avant le gate ; un outil absent ou qui échoue
    rend le gate rouge, jamais vert. Défauts à remettre : retirer une règle locale ; lire un code d'erreur de
    l'outil comme un succès ; accepter une exception sans raison.
- **Note** : décidé par délégation du PO. Cette story porte les règles de codage de toutes les suivantes. Seules les
  règles de cette liste bloquent : le reste de clippy montre. Les règles tenues par un test de la base ou du contrat
  (3, 4, 7, 10) se prouvent en 0.3 et 0.6, la règle 8 ici par sa règle locale et en 0.2 par le contrat, et la règle
  17 en 0.10. Les outils sont prévus, aucun n'a été essayé.

### 0.9 : Jouer les mutants déclarés
- **En tant que** relecteur, **je veux** qu'un défaut posé exprès soit vu par un test, **afin de** savoir que les
  tests regardent la règle.
- **Exigences** : ADR 0072, SEC-026
- **Points d'API** : aucun
- **Après** : 0.4, 0.8, 0.11
- **Couches** : CI, harness · **Taille** : L
- **Écran** : aucun, un rapport.
- **Critère** : Étant donné un défaut du catalogue posé dans une copie du code, quand le gate `mutants` joue ses
  tests, alors l'un d'eux échoue, le mutant est dit tué, et l'arbre de travail n'a pas changé.
- **Tests** :
  - `@happy` : les mutants de 0.3 et de 0.4 sont ancrés et tués, dont un sur une migration SQL ; le rapport donne le
    commit et chaque verdict.
  - `@negative` : survivant non déclaré (code 1) ; texte à remplacer absent, ou présent deux fois (2) ; mutant qui
    ne compile pas, test inconnu, déjà rouge ou sans fin (3) ; catalogue que 0.11 refuse, et alors rien ne se
    compile (4) ; Docker absent (5) : à chaque fois, le gate est rouge et nomme le mutant.
  - `@edge` : fichier remis après un mutant, les mêmes tests sont de nouveau verts ; survivant déclaré, mais tué,
    rouge ; PR qui ne touche ni story, ni fichier de tests désigné, ni ligne du catalogue : la forme et les textes à
    remplacer de tout le catalogue sont vérifiés, sans rien compiler ; PR qui change une ligne d'un mutant d'une
    story, ou ajoute sa ligne « Fait » : tous les mutants de cette story sont joués, et eux seuls ; ligne du
    catalogue changée pour une autre story : ses mutants sont joués aussi ; avant une étiquette de version : tout le
    catalogue est joué, sans limite de temps ; plus de trente minutes sur une PR, rouge, et les mutants non joués
    sont nommés ; passage arrêté, puis relancé sur le même commit : il reprend où il s'est arrêté, et n'est vert que
    quand tous sont joués ; relancé sur un autre commit : il recommence.
  - `@security` : un test affaibli dans une PR, code inchangé, story d'un mutant pas touchée : ce mutant est rejoué
    et survit, le gate est rouge. Défauts à remettre : tenir un mutant qui ne compile pas pour tué ; laisser le
    défaut dans le fichier après le passage ; sauter un mutant sans le dire ; reprendre sur un autre commit les
    verdicts du précédent ; dire vert un passage incomplet ; ne jouer que la story touchée quand un test d'une autre
    a changé.
- **Note** : décidé par délégation du PO. L'autotest de l'[ADR 0072](../../adr/0072-mutants-declares.md) est
  complété ici, et joué avant le gate : la forme du catalogue est en 0.11. Les mutants des stories 0.1 à 0.8 déjà
  faites s'ancrent avec elle. Chaque story suivante ancre les siens dans sa propre PR. Les mutants se jouent sur le
  poste, jamais sur GitHub : la PR porte le rapport, avec son commit, et qui relit le vérifie. Les trente minutes
  sont une hypothèse : cette story en fait la première mesure. Les mutants posés dans un écran, et leurs lignes
  d'autotest, sont en 1.43 : ici, tout test se lance par cargo-nextest.

### 0.10 : Parler à des voisins vérifiés
- **En tant qu'**exploitant (Sluis), **je veux** que le serveur vérifie chaque voisin avant de lui parler, **afin
  que** rien ne circule en clair entre eux.
- **Exigences** : ADR 0071, SEC-030, SEC-025
- **Points d'API** : aucun
- **Après** : 0.7, 0.13
- **Couches** : adapter, CI, livraison · **Taille** : M
- **Écran** : aucun, un refus de démarrer dans les journaux.
- **Critère** : Étant donné une base jointe sans chiffrement, hors du développement, quand le serveur démarre, alors
  il refuse, nomme ce voisin, et ne se dit pas prêt.
- **Tests** :
  - `@happy` : les cinq voisins, base des données, base des clés, coffre, stockage et relais de courriel, sont
    joints chiffrés, et le nom de chacun est vérifié.
  - `@negative` : pour chaque voisin, certificat au nom d'un autre, d'une autorité inconnue, ou périmé : la liaison
    est refusée et rien n'est envoyé ; un voisin réglé sans chiffrement : le serveur et la commande refusent de
    démarrer, et nomment le voisin.
  - `@edge` : relais qui n'offre pas le chiffrement : aucun courriel ne part, la file attend et l'alerte sort ; il
    l'offre de nouveau, la file part ; certificat renouvelé, la liaison reprend sans nouvelle image ; en
    développement, l'option déclarée laisse passer, et le journal le dit.
  - `@security` : l'image livrée ne contient pas l'option de développement ; le message de refus ne montre ni
    secret, ni adresse avec mot de passe. Défauts à remettre : accepter tout certificat ; vérifier l'autorité sans
    le nom ; retomber sur une liaison en clair ; ne vérifier qu'une des deux bases.
- **Preuves** : `nom_du_voisin_verifie`, `certificat_inconnu_refuse`, `sans_chiffrement_refus_de_demarrer`,
  `relais_sans_chiffrement` ; mutants M-SEC-030-1, M-SEC-030-2, M-SEC-030-3, M-SEC-030-4.
- **Note** : décidé par délégation du PO. Les documents se fabriquent dans le serveur (ADR 0064) : ce n'est pas un
  voisin. Fournir et renouveler les certificats revient à Sluis (ADR 0071) : cela se prouve en recette.

### 0.11 : Vérifier la forme du catalogue des mutants
- **En tant que** relecteur, **je veux** qu'un catalogue faux ou en retard soit refusé sans rien compiler, **afin
  de** le savoir tout de suite.
- **Exigences** : ADR 0072, SEC-026
- **Points d'API** : aucun
- **Après** : 0.1
- **Couches** : CI, harness · **Taille** : M
- **Écran** : aucun, un rapport.
- **Critère** : Étant donné une story qui porte la ligne « Fait » et un de ses mutants encore « prévu », quand le
  gate lit le catalogue, alors il est rouge (code 4) et nomme ce mutant.
- **Tests** :
  - `@happy` : le catalogue du dépôt passe ; les mutants non joués, et ceux « à placer », sont comptés et nommés ;
    dans le projet d'essai, six mutants pour une règle `R-` du modèle, un par défaut écrit : vert.
  - `@negative` : un cas chacun, dans un petit projet d'essai : « prévu » sans `test_prevu` ; règle inconnue du
    modèle ; ligne « Fait » mal formée ; « à placer » sur un mutant ancré ; identifiant en double ; sixième mutant
    d'une exigence `SEC`, d'une exigence `FR`, puis d'un ADR ; note qui ne finit pas par « Tue : » et sa valeur : à
    chaque fois, le gate est rouge (4) et nomme la ligne.
  - `@edge` : « à placer » dans une PR, vert et nommé, avant une étiquette de version, rouge (4) ; règle au nom
    composé, comme G7 bis, reconnue ; aucun fichier des faiblesses sans objet, vert ; ce fichier présent et juste,
    ses faiblesses se comptent à part, jamais comme couvertes.
  - `@security` : dans `cwe-sans-objet.toml`, une faiblesse qu'un mutant cite, qu'une exigence `SEC` porte, ou sans
    `finit_si` ni un autre champ, est refusée (4). Défauts à remettre : tenir une ligne « Fait » mal formée pour une
    story pas faite ; sauter une règle inconnue ; accepter une faiblesse sans objet qu'un mutant cite ; compter la
    limite de cinq pour une règle `R-` ; ne plus la compter pour une exigence `SEC` ; accepter une note sans
    « Tue : », ou « Tue : » sans valeur.
- **Note** : décidé par délégation du PO, à part de 0.9. L'autotest de la forme est écrit ici, et joué avant le
  gate. Le fichier des faiblesses sans objet n'est pas créé ici : l'[ADR 0072](../../adr/0072-mutants-declares.md)
  attend l'outil de Foyer, et ses cas se jouent dans le projet d'essai. La limite de cinq mutants vaut pour les
  exigences `SEC` et `FR` et pour les ADR, pas pour une règle du modèle, comme le dit cet ADR.

### 0.12 : Refuser une licence qui ne convient pas
- **En tant que** développeur, **je veux** qu'une licence hors de la liste soit refusée, **afin de** livrer KoproGo
  sous sa licence, avec les mentions dues.
- **Exigences** : ADR 0064, SEC-026
- **Points d'API** : aucun
- **Après** : 0.1, 0.8
- **Couches** : CI, harness · **Taille** : S
- **Écran** : aucun.
- **Critère** : Étant donné une dépendance sous une licence hors de la liste admise, quand les gates tournent, alors
  `licences` est rouge et nomme la dépendance et sa licence.
- **Tests** :
  - `@happy` : chaque dépendance du squelette, Rust et écran, a une licence admise ; le fichier des licences tierces
    porte le texte de chacune, et la mention de `kit-actix`, sous MIT.
  - `@negative` : dépendance d'essai sous une licence hors de la liste, puis sans licence, côté Rust puis côté
    écran : le gate est rouge chaque fois, et rien ne se fusionne.
  - `@edge` : dépendance sous deux licences au choix, dont une admise : elle passe ; dépendance ajoutée ou changée
    de version, fichier non refait : rouge.
  - `@security` : un outil absent ou qui échoue rend le gate rouge ; le fichier livré dans l'image est celui que le
    gate vient de refaire. Défauts à remettre : tout admettre ; ne pas comparer le fichier ; lire un échec de
    l'outil comme un succès.
- **Note** : décidé par délégation du PO. Pour Rust, l'ADR 0064 nomme les outils. Pour l'écran, l'outil se choisit
  et s'éprouve ici. Aucun n'a été essayé. La page qui mène au fichier est en 1.39.

### 0.13 : Garder une clé d'envoi trente jours
- **En tant que** personne qui envoie une demande, **je veux** la renvoyer après une coupure sans l'inscrire deux
  fois, **afin de** retrouver le même résultat.
- **Exigences** : FR-005, ADR 0067, ADR 0068, SEC-015, SEC-021, SEC-025
- **Points d'API** : aucun
- **Après** : 0.3, 0.5, 0.6, 0.7
- **Couches** : application, adapter · **Taille** : M
- **Écran** : aucun à elle : une demande renvoyée montre le même résultat.
- **Critère** : Étant donné une demande déjà acceptée, quand la même personne la renvoie au trentième jour avec la
  même clé d'envoi, alors elle reçoit le même code et le même identifiant, et un seul acte existe.
- **Tests** :
  - `@happy` : demande renvoyée au trentième jour : même code, même identifiant, un seul acte ; l'étape de chaque
    jour efface ensuite l'empreinte, le code et la clé reçue.
  - `@negative` : même clé, autre contenu (cas 4) : c'est refusé, « cle_deja_servie », et rien n'est écrit ; coffre
    qui ne répond pas : 503 `service_indisponible`, et aucun acte ne naît.
  - `@edge` : au trente et unième jour, ni l'empreinte, ni le code, ni la clé reçue n'existent plus en base ; clé du
    coffre remplacée : une demande d'avant se rejoue encore pendant trente jours, avec la version de clé qui l'a
    calculée, puis l'ancienne clé part ; étape du jour manquée : la suivante rattrape.
  - `@security` : l'empreinte est calculée par le coffre, jamais par le serveur ; ni le contenu, ni la clé reçue
    n'est dans un journal ; avec le jeton du serveur, sur un vrai coffre jetable, lire, créer, exporter, remplacer
    ou supprimer une clé, un test chacun : refusé par le coffre ; avec la clé des empreintes, signer, puis
    envelopper : refusé par le coffre, et chaque clé fait son propre usage ; même demande dans deux ACP : deux
    empreintes gardées, aucune égale à un SHA-256 simple, aucune rendue. Défauts à remettre : ne jamais effacer
    l'empreinte ; retirer l'ancienne clé tout de suite ; comparer avec la clé du jour, sans lire la version ;
    calculer l'empreinte sans clé ; élargir la politique du coffre ; une seule clé pour tout.
- **Preuves** : `empreinte_de_demande_avec_cle`, `cle_des_empreintes_remplacee`, `cle_des_empreintes_au_coffre`,
  `demande_oubliee_apres_trente_jours`, `cle_des_empreintes_a_un_seul_usage`
- **Note** : décidé par délégation du PO : [ADR 0067](../../adr/0067-preuve-signee-par-kongruenz.md), quatrième
  amendement. À part de 0.3 et de 0.5, déjà pleines. Le corps rendu à un rejeu suit les droits du moment : 0.3.
