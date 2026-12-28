# Preuves de sécurité : un test et un défaut par protection

- **Statut** : proposé le 2026-12-27 par AppSec. Choix décidés par délégation du PO. Aucun code n'existe : **rien ici n'est prouvé**
- **Entrées** : [exigences](architecture.md#10-menaces), [ce que chaque test doit voir](securite.md#5-ce-que-chaque-test-doit-voir),
  [niveaux de test](architecture.md#11-tests), [ADR 0072](../adr/0072-mutants-declares.md)
- **Repris le 2026-12-27 par l'architecte sécurité** : protections neuves, défauts qui ne prouvaient rien, faiblesses à arbitrer ; puis avertissement à
  empreinte, titre préparé, remise incomplète, vos données et page « à propos » ; puis observations, lecture de séance, preuve et partie adverse
- **Repris le 2026-12-28 par l'architecte sécurité** : fin d'un titre de syndic à deux, charges d'un procès, syndic partie adverse, litige corrigé, observations
  effacées avec le PV. Une preuve retirée, `litige_retient_le_texte` : le modèle ne garde plus les observations pour un litige
- **Complété le 2026-12-28 par l'architecte sécurité** : fin des votes notés et de la trace de séance, politique du coffre, rejeu de trente jours, décision attaquée, litige remplacé.
  Chaque preuve neuve nomme sa story. Aucune preuve retirée ni affaiblie
- **Repris le 2026-12-28 par l'architecte sécurité, d'après G17 et l'ADR 0071** : remplacer un litige n'efface plus rien. Deux preuves neuves, trois reprises. Un seul essai change
  de sens, car sa règle a disparu : « effacés dans la même transaction », dans `litige_remplace_garde_sa_date`. Puis deux preuves neuves pour le jour lu
  sur un litige, et deux complétées : nouvelle fin, jugement qui citait le mauvais litige
- **Complété le 2026-12-28 par l'architecte sécurité, d'après les stories et les [essais d'intrusion](tests-intrusion.md)** : quatre preuves neuves, trois complétées, six
  qui changent de story. Aucune retirée ni affaiblie : 231 preuves
- **Suite** : le Veilleur mutants écrit le catalogue, le Scrum Master place les tests dans les stories, le Pentester essaie le reste

**Pourquoi un fichier à part.** `securite.md` dit la règle et le cas à voir. Il dépasse déjà 1 200 lignes. Cette page dit où le test se joue, ce
qu'il observe, et la ligne de code à casser. Elle renvoie aux précisions du § 5 et ne les recopie pas. En cas d'écart, `securite.md` a raison.

## 1. Lire les tables

- **Une ligne = un test, un défaut.** Le test qui doit rougir est celui de la ligne. S'il reste vert une fois le défaut posé, il ne prouve rien.
- Les noms de tests sont proposés. Chaque test cite son exigence, pour le gate `trace-sec`.
- **Cinq lignes au plus par exigence**, la limite du catalogue. La première est la plus utile si une seule est gardée.
- **« Aussi »** : ce qui se teste sans entrer au catalogue.

| Niveau | Où il se joue |
|---|---|
| **U** | unitaire : domaine, sans base ni réseau |
| **CU** | cas d'usage : application, avec de faux voisins qui notent les appels |
| **I** | intégration : vrai PostgreSQL jetable, avec les deux comptes |
| **C** | contrat : serveur réel, par HTTP |
| **E** | bout en bout : navigateur |

Quatre règles pour que le défaut se voie :

1. **Une couche à la fois.** La base et le code protègent souvent la même chose. Si l'un tombe, l'autre cache le défaut. Le test de la base parle
   donc SQL, sans filtre. Celui du code observe le code.
2. **La raison, pas seulement l'échec.** Le test compare le code de refus, ou le code d'erreur de PostgreSQL. Un refus venu d'ailleurs ne compte pas.
3. **Le cas permis d'abord.** Chaque test de refus montre aussi le même geste accepté. Sinon, un serveur qui refuse tout passerait.
4. **Une course se force.** La première connexion tient le verrou. Le test attend de voir la seconde bloquée, puis libère. Jamais de pause au hasard.

## 2. Les preuves

### SEC-001 : une autre ACP, ou le titre d'un autre

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `base_sans_filtre_une_seule_acp` | I | compte de l'application, portée posée sur A : lire chaque table sans condition ne rend que A | politique remplacée par `USING (true)` |
| `titre_d_une_autre_personne` | C | sur chaque route d'une ACP, même statut et même corps que pour une ACP inconnue : 404 | retirer la comparaison entre la personne du titre et celle de la session |
| `portee_finie_avec_la_transaction` | I | la même connexion, réutilisée sans portée, ne lit aucune ligne | portée posée pour la session : `set_config(…, false)` au lieu de `true` [1] |
| `chaque_table_a_sa_politique` | I | toute table qui a une colonne `acp_id` a la politique activée **et** forcée [2] | retirer `FORCE ROW LEVEL SECURITY` d'une table |
| `lecture_selon_le_cote_de_la_vente` | I | l'acquéreur ne lit aucun appel du vendeur | filtrer sur le lot seul |

**Aussi** : accès typé qui ne se fabrique pas ailleurs. Ce test est une compilation qui doit
échouer : il se joue dans `unit`, sans mutant ([§ 4](#4-relecture-des-défauts-de-securitemd)).
Détails : [titulaires](securite.md#titulaires-dun-même-lot-et-les-deux-côtés-dune-vente-sec-001-sec-003).

### SEC-002 : citer l'objet ou la personne d'une autre ACP

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `cle_etrangere_composee` | I | inscrire dans A une ligne qui cite un objet de B : erreur 23503, pour chaque lien entre tables d'une ACP | clé étrangère sur `id` seul. La politique de lignes ne rattrape pas : PostgreSQL ne l'applique pas à ce contrôle [2] |
| `personne_d_ailleurs_comme_inconnue` | C | une personne de B et un identifiant au hasard : même réponse, pour chaque champ qui cite une personne | retirer la condition « a ou a eu un titre ici » |

**Aussi** : le test tire sa liste de champs du contrat. Un champ neuf sans cas est rouge.

### SEC-003 : un titre clos, échu, à confirmer ou insuffisant

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `mandat_echu_des_le_lendemain` | U | dernier jour accepté, jour suivant refusé | fin de mandat comparée avec un jour de plus |
| `jour_de_bruxelles` | U | à minuit et demi à Bruxelles, le jour a changé | prendre le jour en temps universel |
| `echu_rien_que_la_remise` | C | paiement urgent : 403, « mandat_echu ». Remise du dossier : acceptée | ajouter le paiement urgent aux gestes permis |
| `titre_clos_pendant_la_session` | I | même cookie, titre clos entre deux appels : le second est refusé | ne plus regarder si le titre est clos |
| `titre_a_confirmer_sans_droit` | CU | table de tous les états et de tous les gestes, comparée à la matrice | traiter « à confirmer » comme « en cours » |

### SEC-004 : un compte pris par essais

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `code_sert_une_fois` | I | le même code, deux fois : la seconde est refusée | ne pas garder la dernière période utilisée |
| `dernier_echec_ailleurs` | CU | hors d'un appareil reconnu : après 89 échecs, le bon mot de passe passe. Après 90, il faut un nouveau lien | `>= 90` devient `> 90` |
| `ralenti_par_origine` | CU | trop d'échecs d'une même origine, sur des comptes différents : 429 | ne compter que par compte |
| `ralenti_par_compte` | CU | trop d'échecs sur un compte, depuis des origines différentes : 429 | ne compter que par origine |
| `decalage_du_code` | U | une période de décalage acceptée, deux refusées | élargir la fenêtre à deux |

**Aussi** : l'appareil reconnu, la liste locale et le réglage du mot de passe sont [plus bas](#portées-par-une-exigence-du-produit-ou-une-règle).

### SEC-005 : une session volée

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `autres_sessions_fermees` | I | mot de passe ou second facteur changé : les autres cookies reçoivent 401 | retirer la suppression des autres sessions |
| `douze_heures_quoi_qu_il_arrive` | CU | session utilisée sans arrêt : refusée à douze heures | repousser la fin à chaque appel |
| `identifiant_neuf_a_la_connexion` | C | le cookie présenté avant la connexion n'est jamais celui d'après | reprendre l'identifiant reçu |
| `session_gardee_en_empreinte` | I | la valeur du cookie ne se trouve dans aucune table | garder le jeton lui-même |
| `session_relue_sous_les_verrous` | I | accès de qui agit fermé pendant que son geste attend le verrou : 401, rien d'écrit | se fier à la session lue avant les verrous |

### SEC-006 : savoir si une personne a un compte

La durée ne se prouve pas bien par un chronomètre. Le test regarde **l'ordre et la liste des appels** aux voisins.

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `oubli_repond_avant_de_chercher` | CU | courriel connu ou inconnu : les mêmes appels avant la réponse, aucun vers les fiches | chercher la fiche avant de répondre |
| `connexion_inconnue_calcule_aussi` | CU | courriel inconnu : une vérification de mot de passe est faite quand même | répondre dès que le compte manque |
| `courriel_pris_reste_tu` | C | changer son courriel pour un pris, puis un libre : réponses égales, à l'octet près | rendre un refus propre au doublon |
| `titre_avant_courriel` | C | sans titre : même 403 pour un courriel connu ou non | inverser les deux contrôles |

**Aussi** : l'écart de durée est mesuré et montré. Il ne bloque pas : la règle est le même travail avant de répondre.

### SEC-007 : un acte ou une pièce retouchés

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `verification_voit_la_retouche` | I | ligne changée avec le compte propriétaire, déclencheur levé : la vérification nomme son rang | vérifier les liens de la chaîne, sans recalculer l'empreinte du contenu |
| `piece_comparee_avant_d_etre_rendue` | I | fichier remplacé par un autre, qui se déchiffre avec la clé de cette pièce : aucun octet rendu | retirer la comparaison des empreintes |
| `application_sans_droit_de_retouche` | I | modifier, supprimer ou vider une table immuable : erreur 42501, table par table | donner `UPDATE` au compte de l'application |
| `declencheur_refuse_au_proprietaire` | I | modifier, supprimer, vider : le refus du déclencheur | oublier `TRUNCATE`, qui a son propre déclencheur [3] |
| `empreinte_d_une_valeur_connue` | U | l'empreinte d'un acte d'essai est celle écrite dans le test, calculée par un autre outil | employer une fonction plus faible |

Le droit et le déclencheur se cachent l'un l'autre. Leurs deux tests comparent donc le **code** de l'erreur. De
même, un fichier qui ne se déchiffre pas serait refusé sans la comparaison : le test en met un qui se déchiffre.

### SEC-008 : la fin de la chaîne coupée

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `fin_coupee_se_voit` | I | dernière entrée retirée : la comparaison avec la copie dit quel rang manque | ne vérifier que la suite des entrées présentes |
| `document_porte_la_fin` | CU | le document remis porte le rang et l'empreinte du moment | imprimer l'empreinte précédente |
| `fin_sortie_chaque_jour` | CU | une ligne par ACP et par jour, même sans acte neuf | ne sortir que les chaînes changées |

**Hors du code** : la copie gardée hors de la machine. Sluis la prouve en recette. À convenir.

### SEC-009 : un acte à moitié écrit, ou deux gestes ensemble

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `coffre_muet_rien_d_ecrit` | I | signature refusée, puis trop lente : 503, et aucune ligne neuve, ni acte, ni annonce, ni courriel | valider la transaction avant la signature |
| `verrou_de_l_acp` | I | constat confirmé et mandataire du même lot, par deux administratrices, sans aucune fiche en commun : l'un après l'autre, dans les deux ordres | verrouiller la vente au lieu de l'ACP |
| `etat_relu_sous_le_verrou` | I | constat remplacé pendant l'attente : 409 `etat_change` | lire le constat avant le verrou |
| `fiches_triees` | I | deux confirmations dans deux ACP, mêmes personnes, ordre inverse : les deux finissent | verrouiller dans l'ordre de la demande |
| `fiche_avant_acp` | I | titre inscrit et courriel changé : aucun blocage, un état juste | prendre l'ACP avant la fiche |

Toutes les paires sont au [§ 5](securite.md#la-fiche-dabord-lacp-ensuite-sec-009-sec-014-sec-020). Elles ont chacune leur test, sans mutant.

### SEC-010 : un résultat envoyé par l'écran

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `champ_inconnu_refuse` | C | un champ de plus dans chaque corps du contrat : 422, rien d'écrit | retirer `deny_unknown_fields` d'un corps |
| `resultat_vient_des_bulletins` | CU | un bulletin corrigé avant le PV fait basculer la décision enregistrée | garder le résultat d'avant la correction |
| `octet_nul_refuse` | C | un octet nul dans chaque texte du contrat : 422, jamais une erreur de la base | retirer ce contrôle |

Prendre le résultat dans la demande n'est pas un mutant : le type de la demande n'a pas ce champ, donc le code ne compilerait pas.

### SEC-011 : le compte d'un fournisseur

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `paiement_vers_le_compte_de_la_charge` | CU | autre compte : refusé, pour une charge puis une dette de reprise | retirer la comparaison |
| `jamais_paye_est_signale` | I | un compte déjà encodé, mais jamais payé, est signalé `iban_nouveau` | chercher dans les charges, et non dans les paiements |
| `nouveau_fournisseur_signale_aussi` | CU | fournisseur dit nouveau : `iban_nouveau` | ne signaler que pour un fournisseur connu |
| `meme_entreprise_autre_compte` | CU | même numéro d'entreprise, nom écrit autrement : `iban_change` | comparer les noms |

### SEC-012 : un fichier piégé

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `type_lu_dans_le_contenu` | C | contenu qui n'est pas du type annoncé : 422, rien dans le stockage | croire l'extension ou le type envoyé |
| `nom_jamais_dans_le_chemin` | CU | la clé de stockage est un identifiant tiré par le serveur | y mettre le nom reçu |
| `telechargement_seul` | C | `Content-Disposition: attachment` et `X-Content-Type-Options: nosniff` | rendre la pièce `inline` |
| `nature_permise_par_le_titre` | CU | nature non permise : refusée | retirer ce contrôle |

### SEC-013 : le lien de vente

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `lien_a_une_fin` | CU | accepté jusqu'à la fin, refusé juste après | retirer la condition de fin |
| `jeton_garde_en_empreinte` | I | trente-deux octets demandés au hasard du système ; la base ne contient que l'empreinte | garder le jeton |
| `lien_retire_ne_sert_plus` | I | retiré par le syndic suivant : même réponse qu'un lien inconnu | oublier l'état « retiré » dans la recherche |
| `jeton_absent_des_journaux` | C | jeton témoin introuvable dans toute la sortie ; `Referrer-Policy: no-referrer` | journaliser l'adresse complète |
| `contenu_fige` | I | une pièce ajoutée après la création n'y est pas | lire le dossier du jour |

**Hors du code** : les journaux de l'entrée masquent l'adresse. Sluis, à convenir.

### SEC-014 : le rôle d'administratrice

Trop large pour cinq mutants : elle porte plusieurs règles, et garde son numéro ([§ 5](securite.md#5-ce-que-chaque-test-doit-voir)). **Une ligne par famille ici.** Les autres défauts du § 5 protègent la règle du
modèle qu'ils cassent (S3, T8, T10…), comme l'ADR 0072 le permet. Aucun ne se perd, et chaque règle a ses propres mutants.

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `aucun_titre_pour_soi` | CU | refusé à l'inscription et à la confirmation, à son nom et comme représentante | ne comparer que la personne du titre |
| `qui_constate_ne_confirme_pas` | I | même personne, sous un autre titre clos depuis : refusée. Une autre administratrice : acceptée | comparer les titres, et non les personnes |
| `qui_ecrit_ne_valide_pas` | I | acte de base : tout auteur du brouillon est refusé | ne garder que le dernier auteur |
| `un_seul_depannage` | I | deux ouvertures ensemble, par deux administratrices : une seule passe | chercher le dépannage ouvert avant de prendre le verrou de l'ACP |
| `fiche_d_administratrice_par_la_commande` | C | `POST /personnes` : 422, « fiche_d_une_administratrice », compte ouvert ou jamais ouvert | regarder l'état du compte avant la qualité |

### SEC-015 : une donnée dans un journal ou une erreur

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `erreur_de_base_sans_detail` | I | contrainte violée sur une valeur témoin : absente de la réponse **et** du journal | journaliser l'erreur sqlx avec `{:?}`, qui écrit le détail de PostgreSQL [4] |
| `temoins_absents_des_journaux` | C | tout le contrat joué au niveau de journal le plus bavard, avec un mot témoin par champ personnel : aucun n'en sort | journaliser le corps reçu |
| `secret_masque_a_l_affichage` | U | `{:?}` d'un jeton, d'un mot de passe ou d'une clé ne montre pas la valeur | dériver `Debug` sur ce type |
| `une_valeur_une_ligne` | U | valeur témoin avec un retour à la ligne : une seule ligne de journal, qui se relit | écrire la valeur telle quelle |

**Hors du code** : PostgreSQL écrit aussi son propre journal. **À convenir avec Sluis** : `log_error_verbosity = terse`, qui tait le détail, et
`log_parameter_max_length_on_error` laissé à 0 [5]. Le gate `integration` prend les mêmes réglages.

### SEC-016 : agir à l'insu d'une personne

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `origine_verifiee` | C | chaque route qui écrit : origine absente ou autre, avec un cookie valable, refusée | retirer le contrôle d'origine |
| `cookie_strict` | C | `HttpOnly`, `Secure`, `SameSite=Strict`, comparés un par un, pour chaque cookie | `SameSite=Lax` |
| `cookie_strict` | C | le même | retirer `Secure` |
| `cookie_strict` | C | le même | retirer `HttpOnly` |
| `jamais_dans_un_cadre` | C | `frame-ancestors 'none'` sur chaque page | retirer cette directive |

L'origine et le cookie ont chacun leur test, car un client de test envoie le cookie de toute façon : il ne voit jamais l'attribut. **Aussi** : après chaque `GET` du contrat, seules
les tables de trace ont changé.

### SEC-017 : épuiser le serveur

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `borne_exacte_du_contrat` | C | chaque texte, liste et nombre : la borne passe, **un de plus** est refusé | retirer une borne dans le code |
| `debit_par_personne` | C | 300 demandes depuis deux adresses, la suivante : 429 | compter par adresse |
| `debit_par_acp` | C | 1 200 demandes, de personnes qui restent chacune sous 60, la suivante : 429, et l'autre ACP répond | retirer le compteur de l'ACP |
| `quota_tranche_par_la_base` | I | deux dépôts ensemble au bord du quota : un seul passe | lire le total avant d'écrire |
| `reserve_du_debit` | C | ACP à 960 demandes : qui en a fait 60 reçoit 429, qui n'en a fait aucune est servi | servir dans l'ordre d'arrivée |

L'exercice seul, les liens et les parts du quota sont [plus bas](#portées-par-une-exigence-du-produit-ou-une-règle). Le gate `mesure` garde la taille des réponses. Son autotest lui donne une réponse trop grande.

Le test de la story 0.2 joue 408, 429 et 503 sur chaque route du contrat, 413 et 415 sur chaque route qui reçoit un corps. La story 0.7 prouve 408 et 413
sur le serveur réel.

### SEC-018 : le second facteur

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `quatorze_gestes_code_recent` | C | la liste vient du contrat, quinze routes aujourd'hui : à quinze minutes et une seconde, 403 `code_recent_requis`, un essai par route. Sur `POST …/litiges`, seul le remplacement le demande. Le nom du test garde l'ancien compte | retirer un geste de la liste du serveur |
| `quinze_minutes` | U | juste avant : accepté. Juste après : refusé | la limite passe à une heure |
| `second_facteur_exige_par_le_titre` | CU | un titre qui valide, paie ou appelle, sans second facteur : 403 `second_facteur_requis` | oublier un de ces titres |
| `nouveau_lien_garde_le_second_facteur` | I | mot de passe refait : le second facteur est toujours demandé | l'effacer avec l'ancien mot de passe |
| `remplacer_exige_l_ancien` | CU | sans l'avoir passé : refusé | ne vérifier que le mot de passe |

### SEC-019 : le compte de l'ACP

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `sept_jours_depuis_l_inscription` | CU | date d'effet passée : refusé avant la fin des sept jours, accepté ensuite | compter depuis la date d'effet |
| `borne_des_sept_jours` | U | dernier jour d'attente refusé, suivant accepté | six au lieu de sept |
| `premier_compte_annonce_aussi` | I | une annonce par titre concerné, dans la même transaction | n'annoncer qu'un changement |
| `appel_dit_l_age_du_compte` | CU | l'appel porte la date d'inscription et le nom de l'ACP | retirer la mention |

### SEC-020 : les coordonnées d'une personne

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `titre_prepare_ne_touche_pas_la_fiche` | I | personne déjà inscrite, autre courriel : la fiche ne change pas | mettre la fiche à jour en cas de doublon |
| `courriel_confirme_par_la_nouvelle_adresse` | I | l'ancien sert jusqu'à la confirmation, et il est prévenu | écrire le nouveau dès la demande |
| `coordonnees_lues_par_une_seule` | C | chaque autre rôle a le nom et le droit, rien d'autre | rendre ces champs à tout lecteur |
| `effacees_a_la_confirmation` | I | la ligne n'existe plus en base | garder la ligne |
| `effacees_apres_quatre_vingt_dix_jours` | I | présente au quatre-vingt-dixième jour, absente au suivant | retirer la condition de date du travail de fond |

### SEC-021 : la demande d'un autre, rejouée

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `acces_avant_la_reponse_gardee` | I | titre clos, puis même clé : 403, rien du premier résultat | chercher la clé avant de vérifier l'accès |
| `cle_d_une_autre_personne` | I | même clé, autre personne : elle ne reçoit rien de la première | retirer la personne de la clé d'unicité |
| `meme_cle_autre_contenu` | C | refusée, rien d'écrit | ne pas comparer le contenu |
| `meme_cle_deux_fois_ensemble` | I | un geste d'essai que rien d'autre n'empêche de se faire deux fois : un seul acte, le même résultat | chercher puis inscrire, sans contrainte unique |
| `rejeu_avec_les_droits_du_moment` | I | droits réduits entre les deux envois : même code, même identifiant, corps réduit ; lien de vente rejoué sans son adresse | garder le corps de la première réponse, et le rendre |

### SEC-022 : un texte qui s'exécute

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `cellule_neutralisee` | U | chaque premier caractère de la liste N4 est neutralisé | retirer un caractère de la liste |
| `document_echappe` | CU | une balise dans un motif reste du texte dans le document | insérer le texte sans l'échapper |
| `entete_sur_une_ligne` | CU | un retour à la ligne dans un nom n'ajoute aucun en-tête au courriel | assembler l'en-tête à la main |
| `politique_de_contenu` | C | l'en-tête est sur chaque page, sans `unsafe-inline` pour les scripts | l'ajouter |
| `joker_pris_comme_une_lettre` | I | chercher `%`, puis `_` : seuls les noms qui les contiennent | passer le texte tel quel au motif de recherche |

La base se garde par une [règle de codage](#5-règles-de-codage-sûr), pas par un essai : un test ne prouve pas l'absence d'une requête assemblée.
**Aussi** : un essai dans le navigateur (E) montre que l'écran affiche le texte sans l'exécuter.

### SEC-023 : le secret et la justesse d'un vote

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `bulletins_fermes_apres_le_pv` | I | qui tenait la séance les lit avant le PV transmis, plus après | retirer la condition sur l'état du PV |
| `depannage_sans_bulletins` | C | dépannage ouvert : les autres lectures passent, les bulletins non | ajouter le dépannage à cette lecture |
| `mon_vote_est_le_mien` | C | chacun lit le sien, deux titulaires d'un même lot compris | filtrer sur le lot |
| `correction_laisse_une_trace` | I | l'ancien vote reste lisible dans la trace | remplacer la ligne |
| `seance_lue_au_moment_de_lire` | I | la séance change de main : la nouvelle personne lit votes, observations et résultat avec ces voix, l'ancienne non ; après le PV, une lecture à une date d'avant ne rend rien | comparer à qui a ouvert la séance, ou à la date demandée |

L'empreinte sur le PV imprimé se prouve avec SEC-008.

### SEC-024 : ce qu'une sauvegarde ramène

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `pas_pret_avant_le_rejeu` | I | base restaurée : le serveur ne se dit pas prêt et refuse tout | ne pas lire la marque de restauration |
| `effacement_rejoue` | I | ni clé, ni courriel, ni empreinte de courriel | ne rejouer que la clé |
| `sessions_et_liens_annules` | I | cookie, lien et jeton d'avant : refusés | n'annuler que les sessions |
| `fins_de_titre_rejouees` | I | un titre clos après la sauvegarde l'est encore | sauter ce type de geste |
| `observations_effacees_apres_restauration` | I | sauvegarde d'avant le PV transmis : texte témoin absent avant que le serveur se dise prêt ; PV jamais transmis, quatre mois passés : de même, par l'étape du jour ; journal rejoué deux fois : même état | retirer la marque avant l'étape du jour |

**Hors du code** : journal gardé hors de la machine, clés gardées à part, essai de restauration daté. Sluis, à convenir.

### SEC-025 : un secret ou une clé

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `aucun_secret_par_defaut` | I | chaque secret retiré, un par un : refus de démarrer, qui nomme le réglage et jamais sa valeur | une valeur de repli |
| `cle_locale_refusee` | I | hors développement : refus de démarrer | avertir et continuer |
| `secret_d_essai_refuse` | I | hors développement : refus de démarrer | retirer la comparaison |

**Hors du code** : clés maîtresses non exportables, et politique du coffre. Un essai sur un coffre jetable le montre pour nos réglages. Sluis le prouve
sur le sien. À convenir.

### SEC-026 : une dépendance ou une image modifiée

**Aucun mutant** : il n'y a pas de code du produit à casser. La preuve est l'autotest du gate `plancher`, sur un petit projet d'essai.

| Essai | Attendu |
|---|---|
| dépendance dont une faille grave est publiée | rouge |
| verrou qui ne suit plus sa déclaration | rouge |
| source hors de la liste permise | rouge |
| image nommée par une étiquette, sans empreinte | rouge |
| base de failles absente ou trop vieille | rouge, jamais vert par défaut |

`trace-sec` demande alors une ligne motivée, ou un autotest qui cite l'exigence. Le second est préféré.

### SEC-027 : une annonce tue ou noyée

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `annonce_avec_l_acte` | I | l'annonce échoue : l'acte n'existe pas | l'écrire après la transaction |
| `geste_sensible_en_premier` | U | dix annonces dans tous les ordres : il est toujours la première ligne | trier par date seule |
| `titre_relu_a_l_envoi` | I | titre clos entre l'acte et l'envoi : aucun courriel | garder la liste faite à l'acte |
| `aucun_texte_libre` | CU | motif témoin absent du courriel | ajouter le motif |

### SEC-028 : un flux non prévu

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `entree_non_declaree` | C | en-tête d'adresse venu d'ailleurs : ignoré, c'est l'adresse de la connexion qui compte | prendre `realip_remote_addr` sans regarder qui parle [6] |
| `mesures_fermees_a_l_entree` | C | la route des mesures n'existe pas sur le port public : 404 | l'inscrire sur les deux ports |
| `adresse_jamais_suivie` | I | adresse d'un témoin local dans un texte, un nom et un document : le témoin n'est jamais appelé | laisser l'outil de documents charger une ressource |

**Hors du code** : le refus de tout autre flux sortant. Sluis, à convenir.

### SEC-029 : un avertissement sauté

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `avertissement_rendu_d_abord` | C | sans `avertissement_lu`, sur chacune des vingt-six routes : l'avertissement et son empreinte, aucune ligne écrite, clé non usée | inscrire quand même |
| `liste_calculee_par_le_serveur` | CU | un montant montré change entre les deux envois, puis la personne, l'objet et la demande, un essai chacun : l'avertissement est rendu de nouveau, et la trace ne garde que ce que le serveur a calculé | accepter toute empreinte présente, sans la comparer |
| `refus_avant_avertissement` | CU | acte refusé **et** à avertir, sans `avertissement_lu` : le refus, jamais l'avertissement. De même pour une personne sans titre | chercher l'avertissement avant les règles |
| `trace_avec_l_acte` | I | la trace échoue : l'acte n'existe pas | l'écrire après la transaction |
| `situation_retiree_avec_son_cas` | CU | « procuration_en_trop » : retirée de la trace du résultat, lisible avec un autre cas ; il ne reste rien : l'avertissement entier est absent | trier sur la situation, sans le cas |

Les noms des quatre premiers tests ne changent pas : la story 1.35 et le catalogue les citent. La liste des vingt-six routes se lit dans le contrat, pas dans le test.
Sur une route qui crée, `avertissement_rendu_d_abord` est joué deux fois par la même personne : la seconde demande, neuve, rend encore l'avertissement.
Un fait déjà lu ne se tait que sur un objet qui existe, et la trace le garde.
La trace est une table immuable de plus dans les tests de SEC-007. Détails : [§ 5](securite.md#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029).

### SEC-030 : un faux voisin

| Test | Niveau | Réussite | Défaut |
|---|---|---|---|
| `nom_du_voisin_verifie` | I | certificat d'une autorité connue, mais d'un autre nom : aucun échange, pour chacun des cinq | base : `VerifyFull` devient `VerifyCa` [7] |
| `certificat_inconnu_refuse` | I | autorité inconnue, puis certificat périmé : aucun échange, aucun secret reçu par le faux voisin | accepter tout certificat |
| `sans_chiffrement_refus_de_demarrer` | I | serveur et commande, hors développement : arrêt, qui nomme le voisin | base : garder `Prefer`, la valeur par défaut de sqlx, qui repasse en clair [7] |
| `relais_sans_chiffrement` | I | aucun courriel ne part, la file attend | chiffrer seulement si le relais le propose |

**Hors du code** : les certificats et leur renouvellement. Sluis, à convenir. **Aussi** : l'image livrée n'a pas l'option de développement.

### Portées par une exigence du produit, ou une règle

SEC-001, 004, 014 et 017 ont déjà leurs cinq mutants. Ces défauts protègent donc l'exigence du PRD ou la règle du modèle qu'ils cassent.

| Test | Protège | Niveau | Réussite | Défaut |
|---|---|---|---|---|
| `appareil_reconnu_garde_son_acces` | FR-003 | CU | 90 échecs ailleurs : le bon mot de passe passe sur l'appareil reconnu, et là seulement | un seul compteur pour tous les appareils |
| `marque_liee_a_sa_personne` | FR-003 | I | marque d'une autre personne : traitée comme absente | la chercher sans la personne |
| `appareil_reconnu_demande_le_code` | FR-003 | CU | second facteur actif : le code est demandé | s'en passer si la marque est bonne |
| `mot_de_passe_connu_refuse` | FR-003 | CU | un mot de la liste locale est refusé, à l'activation et au changement | retirer la comparaison à la liste |
| `mot_de_passe_bien_garde` | FR-003 | U | l'empreinte dit Argon2id, et au moins le réglage de [N12](securite.md#9-sources) | baisser la mémoire ou le nombre de passages |
| `activation_limitee_par_origine` | FR-002 | C | la demande de trop : 429, lien connu ou non ; une autre origine est servie | retirer ce compteur |
| `lien_de_vente_limite_par_origine` | FR-043 | C | de même | retirer ce compteur |
| `part_d_une_personne` | FR-040 | I | un octet de trop dans sa part : refusé, sous tous ses titres ; une autre dépose | ne regarder que le total de l'ACP |
| `reserve_du_quota` | FR-040 | I | dans la réserve : le syndic et la séance déposent, les autres non | l'ouvrir à tous |
| `un_seul_exercice` | FR-035 | C | la réponse ne porte que l'exercice demandé | retirer le filtre sur l'exercice |
| `rien_en_cache` | FR-005 | C | `Cache-Control: no-store` sur chaque réponse, refus compris | retirer cet en-tête |
| `jour_et_convocateur_montres` | R-T10 | C | la seconde administratrice les reçoit avec le titre à confirmer ; tout autre lecteur, non | les ôter de la réponse |
| `assemblee_sans_syndic_avertit` | R-M2 | CU | tenue sans syndic en fonction, ou convoquée par un syndic échu : avertissement, puis le titre est inscrit | inscrire sans avertir |
| `preparation_sans_acces` | R-T10 | I | titre préparé d'après une décision « sans quorum » : aucune ligne pour la personne nommée | ouvrir l'accès à la préparation |
| `deux_personnes_pour_ce_titre` | R-T10 | I | qui a préparé ne confirme pas, sous un autre titre non plus ; la base refuse aussi | comparer les titres au lieu des personnes |
| `autre_nature_sans_titre` | R-T10 | CU | conseil, commissaire, délégation nés d'une telle décision : refusés, « decision_sans_titre », un essai chacun | ne regarder que la mention, pas la nature |
| `syndic_en_place_garde_son_mandat` | R-T10 | CU | un autre est élu, aucune décision ne révoque : le mandat en cours finit à son dernier jour, pas avant ; y mettre fin par l'assemblée : refusé, « sans_decision » | clore l'ancien titre à la confirmation du nouveau |
| `remise_incomplete_retient` | R-A5 | I | remise déclarée, un élément sans explication : l'effacement est refusé ; dernier élément expliqué, il passe | libérer dès qu'une remise est déclarée |
| `remise_incomplete_sans_relecture` | R-M3 | I | remise incomplète : ni pièce, ni nom de pièce ; la sorte de ce qui manque seulement | rouvrir la passation tant qu'elle est incomplète |
| `donnees_de_soi_seulement` | FR-045 | I | mot témoin d'une autre personne absent de la réponse ; textes mot pour mot ceux du contrat, avec ou sans titre | chercher par le lot, sans la personne |
| `page_publique_sans_reglage` | SEC-015 | C | secret témoin dans l'environnement de construction : absent de la page ; sans commit, la construction échoue | valeur de repli pour le commit |
| `adresse_fermee_apres_le_jour_prevu` | R-M21 | I | séance jamais ouverte : l'adresse se lit à 23 h 59 le jour prévu, heure de Bruxelles, plus à minuit | ne fermer que si l'assemblée est tenue |
| `noms_fermes_apres_trente_jours` | R-M21 | I | séance jamais ouverte : noms et liste à poster lus le trentième jour, plus rien le trente et unième ; séance ouverte : lus jusqu'au PV transmis | n'attendre que le PV transmis |
| `assemblee_remplacee_n_ouvre_rien` | R-M21 | I | sans syndic, assemblée remplacée avant l'envoi : plus aucun nom par l'ancienne | garder l'accès tiré de l'ancienne |
| `homonymes_montres_d_abord` | R-A5 | C | nom déjà porté : rien d'inscrit, les homonymes sont rendus ; confirmé, c'est inscrit avec sa trace | inscrire sans le dire |
| `observations_fermees_au_pv` | R-G21 | I | qui tient la séance lit le texte ; PV transmis : la ligne n'existe plus, dès la fin de cette transaction ; transmission en échec : la ligne est là, le PV n'est pas transmis | effacer après la transaction |
| `observations_effacees_a_leur_jour` | R-G21 | I | PV jamais transmis, étape du jour pas passée : lu à 23 h 59 le dernier jour, heure de Bruxelles, plus à minuit ; puis l'étape supprime la ligne ; un litige en cours n'y change rien | ne pas comparer le jour à la lecture |
| `temoin_d_observation_absent` | R-G21 | C | mot témoin noté : absent des journaux, annonces, courriels, export, PV et dossier remis | joindre le texte à l'export |
| `sel_propre_a_chaque_acte` | R-A1 | CU | deux actes identiques, puis un acte et sa correction : empreintes différentes ; hasard en échec : rien n'est inscrit | tirer le sel une fois par ACP |
| `sel_jamais_rendu` | R-A1 | C | sel lu en base, cherché dans chaque réponse, document, export et journal : absent | l'ajouter à la réponse de la preuve |
| `rupture_dite_de_la_meme_facon` | R-A1 (SEC-007) | I | montant, puis trace fermée au lecteur, changés en base : la même réponse pour tous, rang et date de la bonne entrée, ni type, ni nom | ajouter le type de l'acte |
| `empreinte_de_demande_avec_cle` | FR-005 | I | même demande dans deux ACP : deux empreintes gardées, aucune égale à un SHA-256 simple, aucune rendue ; coffre muet : 503, rien d'écrit | calculer l'empreinte sans la clé |
| `partie_adverse_meme_forme` | R-C15 | C | litige, fin et jugement, avec puis sans pièces : même forme, sans champ de `x-partie-adverse`, sous chaque titre ; un autre copropriétaire lit la marque | rendre une liste vide |
| `piece_d_une_fin_fermee` | R-C15 | I | pièce privée citée par une fin, déposée sans `litige` : absente de la liste, 404 ; un lecteur permis l'ouvre ; une pièce déjà commune reste ouverte à tous, sans son lien | ne suivre que le champ `litige` de la pièce |
| `partie_adverse_dans_chaque_sortie` | R-C15 | I | passation, remise, export, réponse rejouée, date passée : les mêmes champs manquent | composer l'export sans la fonction commune |
| `fin_et_jugement_ensemble` | R-C15 | I | deux connexions, dans les deux ordres : le jugement est en vigueur ; deux fins : une seule passe | lire l'état avant le verrou de l'ACP |
| `fin_en_un_geste_revocation_avec_quorum` | R-T10 (SEC-014) | C | révocation, vote avec quorum, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_revocation_sans_quorum` | R-T10 (SEC-014) | C | révocation, décision « sans quorum », puis « adoptée selon le PV », en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_jugement` | R-T10 (SEC-014) | C | jugement, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_demission` | R-T10 (SEC-014) | C | démission, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_deces` | R-T10 (SEC-014) | C | décès, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_dissolution` | R-T10 (SEC-014) | C | dissolution de la société, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_representant_parti` | R-T10 (SEC-014) | C | représentant qui quitte cette fonction, la société reste syndic, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_en_un_geste_erreur_de_saisie` | R-T10 (SEC-014) | C | erreur de saisie, en un seul geste : 403, « titre_par_une_seule_personne » ; ni titre clos, ni fin préparée. En deux gestes, par deux personnes : accepté | laisser ce motif hors de la règle à deux |
| `fin_confirmee_par_une_autre` | R-T10 (SEC-014) | CU | qui a préparé, tenu la séance, déposé le PV ou la requête, sous un autre titre aussi, un essai chacun : « titre_prepare_par_la_meme_personne » ; Rosa prépare, Sofia prépare de nouveau sous un autre motif : Sofia ne confirme pas, comme administratrice ni comme copropriétaire, un essai par motif ; une quatrième personne confirme | comparer les titres au lieu des personnes ; garder l'auteur de la première préparation |
| `fin_confirmee_par_une_autre_en_base` | R-T10 (SEC-014) | I | la même personne dans les deux colonnes, écrite par le compte de l'application : refusée par la base | retirer la contrainte |
| `syndic_en_place_et_elu_ne_confirment_pas` | R-T10 (SEC-014) | CU | syndic en place, personne élue à sa place, représentant de chacun, quatre essais : « titre_pour_soi » ; le syndic en place prépare sa propre fin, une autre la confirme | ne comparer que la personne du titre, sans la personne élue ni le représentant |
| `rien_avant_la_confirmation` | R-T10 (SEC-003) | I | fin préparée : le syndic et sa déléguée agissent encore ; confirmée : jusqu'au dernier jour compris, heure de Bruxelles, puis « mandat_echu » | clore le titre à la préparation |
| `fin_remplacee_non_confirmable` | R-T10 (SEC-009) | I | seconde préparation, puis confirmation de la première : 409 `etat_change` ; deux confirmations ensemble : une seule passe | lire l'état avant le verrou de l'ACP |
| `syndic_du_juge_intouche` | R-T10 (SEC-014) | CU | syndic nommé par un juge, révoqué par l'assemblée, avec puis sans quorum : « seul_le_juge », titre inchangé ; par un jugement, à deux : accepté | ne pas lire d'où vient le titre |
| `acp_sans_syndic_dite` | R-T10 (SEC-029) | C | sans remplaçant prêt, avant la préparation puis la confirmation : l'avertissement le dit ; remplaçant retiré entre-temps : il revient | ne pas compter les autres titres dans l'empreinte |
| `fin_annoncee_et_passation_ouverte` | R-M3 (SEC-027) | I | confirmation : annonce et passation naissent avec elle ; écriture de la passation en échec : rien n'est confirmé ; erreur de saisie : aucune passation | ouvrir la passation après la transaction |
| `representant_parti_retient` | R-A5 (SEC-009) | I | représentant parti, société encore syndic, dossier pas remis : effacement refusé, « dossier_a_remettre » ; remis au complet, il passe | ne chercher que les passations de la société |
| `deces_dissolution_ne_retiennent_pas` | R-A5 (SEC-009) | I | décès, puis dissolution : passation ouverte, `remise_attendue` faux, aucune lecture de quatre-vingt-dix jours, effacement accepté | retenir pour toute passation non remise |
| `pv_transmis_rejoue` | R-G21 (SEC-024) | I | assemblée avec, puis sans observation : une ligne « PV transmis » au journal chacune, de même forme ; rejouée sur une base d'avant le PV, le texte part | n'écrire la ligne que s'il y avait un texte |
| `champs_haches_sans_confusion` | R-A1 (SEC-007) | U | deux découpages d'un même texte, puis champ vide et champ absent : empreintes différentes ; une entrée d'un ancien format se vérifie | coller les champs sans leur longueur |
| `cle_des_empreintes_remplacee` | FR-005 (SEC-021) | I | clé remplacée au coffre : la demande d'avant se rejoue encore au trentième jour, même résultat, un seul acte ; autre contenu, même clé d'idempotence : refusé | comparer avec la clé du jour, sans lire la version |
| `cle_des_empreintes_au_coffre` | FR-005 (SEC-015) | I | avec le jeton du serveur, sur un vrai coffre jetable : calculer passe ; lire, créer, exporter, remplacer ou supprimer une clé, un essai chacun, refusé par le coffre | élargir la politique du coffre |
| `litige_corrige_ferme_les_deux` | R-C15 (SEC-001) | I | partie adverse du premier seul, puis du second seul : aucun champ réservé, sur les deux litiges, leurs fins, jugements et pièces, à une date passée aussi ; mot témoin dans chaque champ réservé des deux : absent de leurs annonces, de leurs courriels et de leurs propres données ; pièce faite pour l'un des deux, retirée : ni annonce, ni courriel pour l'une ni pour l'autre, et les autres sont prévenus | ne juger que le litige que l'on lit ; choisir les destinataires d'après le seul litige que la pièce cite |
| `syndic_partie_adverse_sans_charge` | R-C15 (SEC-014) | CU | syndic cité, puis représentant d'une société citée : litige avec charge, remplacement, ajout, retrait, charge qui cite le litige, recours avec charge, un essai chacun, refusés ; litige sans charge et jugement : acceptés ; un autre syndic en fonction fait tout | ne contrôler que l'inscription du litige |
| `syndic_partie_adverse_meme_refus` | R-C15 (SEC-002) | C | charge validée, brouillon, déjà liée, inconnue : quatre réponses égales, mot pour mot ; cité par le premier litige seul, puis par le second seul : de même | lire les charges avant de juger la personne |
| `litige_inconnu_sous_ce_titre` | R-T9 (SEC-002) | C | comptable externe, partie adverse ou non, puis déléguée, puis déléguée d'un syndic partie adverse : vrai litige, litige d'une autre ACP, identifiant au hasard, trois réponses égales, « litige_inconnu » ; aucun brouillon ne naît ; le syndic, lui, cite ce litige | juger la personne, et non le titre utilisé |
| `charge_d_une_autre_acp_inconnue` | R-C14 (SEC-002) | C | un litige cite une charge inconnue, puis celle d'une autre ACP : même réponse, « charge_inconnue » | rendre une raison à part |
| `charge_liee_une_seule_fois` | R-C14 (SEC-009) | I | deux litiges citent la même charge, à deux connexions : un seul passe, l'autre « charge_deja_liee » | lire les liens avant le verrou de l'ACP |
| `lien_charge_litige_cache` | R-C14 (SEC-001) | C | zéro, une, trois charges liées, puis un lien retiré : même forme sur charge, part, pièce, écriture corrective, litige et export, pour la partie adverse et le comptable externe ; un autre copropriétaire lit le lien | oublier l'écriture corrective |
| `piece_faite_pour_un_litige_404` | R-C15 (SEC-001) | C | partie adverse, par le lien direct : même réponse que pour un identifiant au hasard ; pièce retirée : ni annonce, ni courriel pour elle ; pièce commune retirée : prévenue comme tous | répondre qu'elle est réservée |
| `piece_privee_meme_texte` | R-T9 (SEC-001) | C | charge ordinaire, charge d'un procès, remboursement, pour qui ne les ouvre pas : « Cette pièce est privée. Votre titre ne l'ouvre pas. », trace égale ; lien direct : 404 | un texte par raison |

**`R-T10 (SEC-014)`** : la ligne protège la règle du modèle, et cette exigence tombe avec elle. L'exigence a déjà ses cinq lignes, ou en garde une place : elle n'est donc pas
comptée une fois de plus. La règle à deux personnes a une ligne par motif, car un motif oublié ne se voit pas dans les autres.

Pour les observations, la partie adverse, les charges d'un procès et la séance, le cas permis se joue d'abord : une réponse vide pour tous passerait sinon. SEC-007, 015 et 021 ont déjà cinq
lignes : le sel, le mot témoin et l'empreinte d'une demande protègent donc la règle ou l'exigence du produit. SEC-023, 024 et 029 en ont cinq maintenant.
Détails : [séance](securite.md#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029), [observations](securite.md#les-observations-des-occupants-sec-007-sec-009-sec-015-sec-023-sec-024),
[preuve](securite.md#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021), [litige](securite.md#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029),
[charges d'un procès](securite.md#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014),
[fin d'un titre de syndic](securite.md#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029).

**Hors du code**, pour les observations : la durée des sauvegardes, le journal gardé au moins aussi longtemps, et l'alerte si l'étape du jour échoue. Sluis, à convenir.

La marque annulée par un mot de passe changé, un accès fermé, un effacement ou une restauration a ses tests, sans mutant.

### Votes notés, litige remplacé, clé d'envoi : preuves du 28 décembre, avec leur story

Même lecture que la table d'avant : la règle ou l'exigence du produit d'abord, puis l'exigence de sécurité qui tombe avec elle. La règle est dans `securite.md` :
[votes notés](securite.md#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024), [restauration](securite.md#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024),
[session](securite.md#la-session-de-qui-agit-et-les-liens-de-vente-sec-005-sec-009-sec-013), [litige](securite.md#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029).

| Test | Protège | Story | Niveau | Réussite | Défaut |
|---|---|---|---|---|---|
| `terme_des_votes_au_jour_pres` | R-G17 (SEC-023) | 4.27 | U | assemblée du 12 mars 2027 : 12 août, jour de la transmission si elle est plus tard, ou 12 mars 2028 ; assemblée du 30 septembre 2027 : 29 février 2028 ; jours comptés à l'heure de Bruxelles | déborder sur le mois d'après quand le jour manque |
| `base_refuse_d_effacer_avant_le_terme` | R-G17 (SEC-007) | 4.27 | I | fonction appelée avec le compte de l'application, le dernier jour : refusée, lignes là ; le lendemain : effacées | retirer le calcul de la fonction de la base |
| `votes_effaces_par_la_fonction_seule` | R-G17 (SEC-007) | 4.27 | I | modifier ou supprimer une ligne des deux tables, avec le compte de l'application, avant puis après le terme : erreur 42501 | lui donner la suppression |
| `votes_illisibles_des_le_terme` | R-G17 (SEC-023) | 4.27 | I | étape du jour pas passée : lus à 23 h 59 le dernier jour, plus à minuit, par qui les lisait, à une date passée non plus | ne pas comparer le jour à la lecture |
| `etape_manquee_rattrapee` | R-G17 (SEC-023) | 4.27 | I | étape manquée deux jours : la suivante efface tout ce qui est échu, et rien d'autre | ne chercher que les termes de la veille |
| `transmission_tardive_efface_les_votes` | R-G17 (SEC-009) | 4.27 | I | PV transmis le 8 octobre : aucune ligne à la fin de la transaction ; écriture en échec : lignes là, PV pas transmis | effacer après la transaction |
| `trace_de_seance_effacee_aussi` | R-G17 (SEC-015) | 4.27 | I | heures, valeur d'avant, motif et auteur : plus une ligne, dans aucune table ; la trace d'un avertissement reste, sans nom | n'effacer que les votes notés |
| `preuve_intacte_sans_les_votes` | R-G17 (SEC-007) | 4.27 | I | votes et trace effacés : chaque acte de l'assemblée est « intacte », et le résultat se lit | hacher les votes notés avec l'acte |
| `resultat_reste_dans_la_preuve` | R-G17 (SEC-007) | 4.27 | I | votes effacés, puis résultat changé avec le compte propriétaire : preuve rompue, à cette entrée | sortir le résultat du contenu haché |
| `rien_ne_se_note_apres_l_effacement` | R-G17 (SEC-007) | 4.27 | C | arrivée, heure, vote, PV à tirer, un essai chacun : accepté le dernier jour, puis 422, « votes_effaces », résultat inchangé ; un PV déjà rédigé se dépose | oublier le PV à tirer |
| `transmettre_un_pv_relit_la_session` | FR-024 (SEC-005) | 4.9 | I | accès fermé pendant que la transmission attend le verrou : 401, PV pas transmis, observations et votes là | se fier à la session lue avant le verrou |
| `remplacer_un_litige_relit_la_session` | R-C15 (SEC-005) | 4.25 ; 4.33 pour les votes | I | accès fermé pendant que le remplacement attend le verrou : 401, premier litige en vigueur, votes toujours retenus, aucun mois commencé, aucune ligne au journal | se fier à la session lue avant le verrou |
| `litige_a_temps_retient_les_votes` | R-G17 (SEC-009) | 4.28 | I | inscrit le dernier jour : l'étape ne les efface pas ; inscrit le lendemain, étape pas passée : effacés, jamais relus | ne pas lire les litiges dans le calcul |
| `litige_d_ailleurs_ne_retient_rien` | R-G17 (SEC-023) | 4.28 | I | litige contre une autre assemblée, puis sans décision citée : effacés à leur terme | retenir pour toute action en cours |
| `un_mois_apres_l_inscription` | R-G17 (SEC-009) | 4.28 | U | jugement inscrit le 10 janvier 2028 : 10 février compris ; recours inscrit ce jour-là : il retient ; le 11 : sans effet | compter depuis le jour du jugement |
| `etape_et_litige_ensemble` | R-G17 (SEC-009) | 4.28 | I | deux connexions, dans les deux ordres : l'un attend l'autre ; tout reste, ou tout est effacé. Le dernier jour, avec la transmission du PV en plus, trois connexions, dans les six ordres : de même ; litige passé le premier : tout reste | lire les litiges avant le verrou de l'ACP, à l'étape du jour ; de même, à la transmission du PV |
| `votes_retenus_sans_lecteur_de_plus` | R-G17 (SEC-023) | 4.28 | C | litige en cours, PV transmis : chacun lit son vote ; syndic, dépannage et partie adverse, un essai chacun, aucun autre ; vote à corriger : 409 `etat_change` | ouvrir la lecture tant que le litige dure |
| `litige_remplace_garde_sa_date` | R-G17 (SEC-009) | 4.33 | I | litige du 1er août 2027, en cours, remplacé le 1er septembre : le second vise encore l'assemblée, retenus à la date du premier ; il ne la vise plus, rien d'effacé ce jour-là, gardés jusqu'au 1er octobre, effacés le 2 ; remplacé de nouveau le 20 septembre et la vise, retenus. Le second la vise pour la première fois : sa propre date. Litige fini le 10 janvier 2028, remplacé le 20 : 10 février. Fini le 1er juillet 2027, remplacé le 20 juillet et la vise pour la première fois : effacés le 13 août | dater le second du jour du remplacement ; effacer dans la transaction du remplacement ; ouvrir un mois au remplacement d'un litige fini ; compter ce second comme en cours |
| `fin_corrigee_ne_prolonge_pas` | R-G17 (SEC-023) | 4.34 | I | fin sans jugement du 10 janvier 2028 : corrigée le 20, gardés jusqu'au 10 février ; annulée le 20, retenus de nouveau ; jugement déposé le 5 février, gardés jusqu'au 5 mars ; annulée le 20, nouvelle fin le 1er février, gardés jusqu'au 1er mars. Jugement du 10 janvier sur le litige A, corrigé le 20 vers le litige B, d'une autre assemblée : A de nouveau retenus, B gardés jusqu'au 20 février ; un essai chacun | compter depuis la correction ; tenir une annulation pour une correction ; compter le jugement depuis la fin ; compter depuis la fin annulée ; laisser A fini ; compter B depuis le premier jugement |
| `recours_suit_le_litige_cite` | R-G17 (SEC-009) | 4.33 | I | litige fini le 10 janvier 2028, recours du 1er février qui ne cite que lui, litige remplacé le 20 février sans viser l'assemblée : gardés jusqu'au 20 mars ; le même recours cite aussi la décision : retenus ; litige d'une autre assemblée, recours en cours, remplacé le 1er août 2027 et vise celle-ci : retenus depuis ce jour | laisser le recours retenir ; ne regarder que le litige cité ; ne pas relire les recours au remplacement |
| `jour_des_votes_de_ce_litige_seul` | R-G17 (SEC-001) | 4.35 | C | litige fini le 15 novembre 2027 : le 15 décembre, avec puis sans un autre litige en cours contre la même assemblée ; même valeur pour la partie adverse et le conseil, aucun vote ; comptable externe : ni litige, ni jour ; dossier de vente : champ absent | rendre le plus tardif des deux jours ; la cacher à la partie adverse ; servir le litige entier au dossier de vente |
| `ligne_avant_jugement_sans_etat` | R-G17 (SEC-001) | 4.35 | E | l'administratrice, sans titre, cite par son numéro de rôle un litige en cours, puis fini, puis inconnu : avant l'envoi, la même ligne, mot pour mot, et aucune demande sur l'état du litige | ne montrer la ligne que pour un litige en cours |
| `pv_pas_transmis_a_une_seule_personne` | R-G17 (SEC-001) | 4.29 | C | qui tient la séance la reçoit ; sans titre ce jour-là, le syndic ; à défaut, une administratrice ; conseil et autre copropriétaire, un essai chacun : absente | la rendre aussi au conseil, comme les autres annonces à une personne |
| `pv_pas_transmis_n_ouvre_rien` | R-G17 (SEC-003) | 4.29 | C | le texte ne porte que deux jours ; qui la reçoit sans tenir la séance demande les votes : refusé, et rien n'est rendu | ouvrir les votes à qui la reçoit |
| `mes_votes_finissent_au_terme` | FR-045 (SEC-023) | 4.30 | C | avant le PV transmis : vide ; le dernier jour : mon vote ; le lendemain, étape manquée : vide | rendre le vote tant que la ligne existe |
| `litige_qui_retient_jamais_nomme` | FR-045 (SEC-001) | 4.30 | C | deux litiges possibles : la réponse dit « retenu par un litige », la même pour la partie adverse et pour un autre, sans dernier jour, ni identifiant, ni numéro | joindre le litige à la réponse |
| `votes_effaces_apres_restauration` | R-G17 (SEC-024) | 4.31 | I | sauvegarde d'avant l'effacement : aucune ligne avant que le serveur se dise prêt ; rejoué deux fois : même état | retirer la marque avant l'étape du jour |
| `transmission_datee_par_le_journal` | R-G17 (SEC-024) | 4.31 | I | PV transmis depuis la sauvegarde, puis transmis de nouveau : le terme suit la première date | compter depuis le nouveau dépôt |
| `votes_retenus_apres_restauration` | R-G17 (SEC-024) | 4.31 | I | litige inconnu de la sauvegarde : gardés deux mois, l'assemblée dans la liste de l'exploitant, aucun lecteur de plus ; litige réinscrit dans ce délai : il retient. Litige remplacé ou fini depuis la sauvegarde, qui le montre en cours : le même dernier jour qu'avant la panne. Le même dernier jour aussi, un essai chacun : fin ou jugement corrigé sur le même litige ; litige déjà fini, remplacé, qui vise l'assemblée pour la première fois, sans aucune ligne ; recours dont le litige cité est remplacé et ne la vise plus ; jugement déposé après une fin sans jugement ; nouvelle fin après une fin annulée ; bon litige d'un jugement corrigé. Gardés deux mois, puis selon le litige inscrit de nouveau, un essai chacun : fin annulée ; recours dont le litige cité est remplacé et la vise pour la première fois ; litige cité à tort par un jugement corrigé. Jugement tardif perdu, puis refait : il compte à sa nouvelle inscription, jamais plus court. Plusieurs lignes : la dernière vaut. Le mauvais et le bon litige visent la même assemblée : aucune ligne si le bon était en cours, une ligne « retenus » s'il était fini | les effacer à la première étape ; croire la sauvegarde ; s'arrêter à la première ligne ; écrire une ligne pour une fin corrigée ; oublier « retenus » dans un autre cas ; oublier « plus retenus » dans un autre cas ; écrire une ligne par litige, « plus retenus » en dernier |
| `journal_des_votes_sans_nom` | R-G17 (SEC-015) | 4.31 | I | votes effacés, retenus, plus retenus : l'assemblée et le moment ; nom, vote et numéro de rôle témoins absents | y écrire le numéro de rôle |
| `demande_oubliee_apres_trente_jours` | FR-005 (SEC-015) | 0.13 | I | trentième jour : même résultat, un seul acte ; trente et unième : ni empreinte, ni code, ni clé reçue en base ; étape manquée : la suivante rattrape | ne jamais les effacer |
| `cle_des_empreintes_a_un_seul_usage` | ADR 0067 (SEC-025) | 0.13 | I | vrai coffre jetable, jeton du serveur : signer, puis envelopper avec cette clé, refusé par le coffre ; chaque clé fait son propre usage | une seule clé pour tout |
| `decision_d_une_autre_acp_inconnue` | FR-027 (SEC-002) | 4.11 | C | décision attaquée inconnue, puis d'une autre ACP, seule ou avec une bonne : même réponse, « decision_inconnue », aucun litige ; une bonne seule : inscrit, et elle garde son effet | rendre une raison à part |
| `refus_d_un_litige_dans_l_ordre` | R-C15 (SEC-014) | 4.25, 5.27 | C | syndic partie adverse, code ancien, charge inconnue : « syndic_partie_adverse » ; un autre syndic, code ancien, charge inconnue : `code_recent_requis` ; code récent : « charge_inconnue » | juger le code avant la personne |
| `rien_apres_la_fin_du_mandat` | R-M3 (SEC-003) | 6.3, 6.43 | I | syndic sortant, puis représentante partie d'une société encore syndic : rien de ce qui suit leur départ, lien direct compris ; ce qui précède se lit tant que leur lecture dure | ne pas comparer la date de l'acte à la fin du titre |

**Plusieurs défauts sur une ligne** : un mutant par défaut. Chacun, posé seul, fait rougir ce test. C'est le cas de `litige_remplace_garde_sa_date`, `fin_corrigee_ne_prolonge_pas`,
`recours_suit_le_litige_cite`, `jour_des_votes_de_ce_litige_seul`, `votes_retenus_apres_restauration`, `etape_et_litige_ensemble`, `fin_confirmee_par_une_autre`,
`litige_corrige_ferme_les_deux`, `jour_d_assemblee_juge_par_le_serveur` et `page_publique_sans_appel`.

**La base et le serveur calculent tous deux le terme.** Le test de la base parle SQL, sans le serveur. Celui de la lecture laisse les lignes en place, étape pas passée. Sinon, l'un
cache le défaut de l'autre. Les votes et la trace d'essai existent avant chaque test d'effacement : une table vide passerait sinon.

**Hors du code** : la durée des sauvegardes, l'alerte si l'étape du jour échoue, l'écart d'horloge et la politique posée au coffre. Sluis, à convenir.

### Preuves demandées par les essais d'intrusion, avec leur story

Même lecture. Un [essai](tests-intrusion.md#4-les-scénarios) joué par une personne ne remplace pas un test, et l'inverse non plus. Règles : M21, G11, G12 et A8 du
[modèle](../domaine/modele-de-domaine.md), troisième amendement de l'[ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md). Décidé par délégation du PO.

| Test | Protège | Story | Niveau | Réussite | Défaut |
|---|---|---|---|---|---|
| `syndic_nomme_pendant_la_seance` | R-M21 (SEC-003) | 6.2 | I | Paul a convoqué sans syndic, puis un syndic nommé par un juge entre en fonction. Deux cas, un test chacun. Après l'envoi et avant l'ouverture : Paul ouvre et tient quand même la séance. Pendant la séance : Paul y note encore. Dans les deux cas, Paul ne convoque aucune autre assemblée ; le syndic fait ses propres gestes, mais une ouverture ou une note de sa part dans cette séance : 403 `titre_insuffisant`, rien d'écrit ; PV transmis : ni nom, ni geste pour Paul, session ouverte comprise | tirer le droit de tenir la séance du titre de syndic, au lieu de qui a convoqué |
| `vote_sans_droit_nomme_sans_son_sens` | R-G11 (SEC-023) | 4.9 | C | contrat de Nadia, lot suspendu, procuration au syndic, un essai chacun, vote « pour » : le PV, la décision, le document et l'annonce disent au plus le nom ou le lot, les voix écartées et la règle ; ni « pour », ni le résultat avec ces voix ; vote contre ou abstention : nommé comme les autres | composer la phrase du PV avec le choix noté |
| `jour_d_assemblee_juge_par_le_serveur` | R-A8 (SEC-027) | 2.12, 2.13 | C | montant de mise en concurrence, puis acte modificatif : assemblée de demain, refusée, « jour_a_venir » ; d'aujourd'hui, heure de Bruxelles, acceptée ; tenue la veille de l'inscription de l'ACP : aucune marque ; tenue après, hors de KoproGo : la marque, le jour et le PV se lisent par tous, et l'annonce à tous dit la marque ; marque envoyée par l'écran : jamais gardée, seul le calcul du serveur compte | croire la marque envoyée ; taire la marque dans l'annonce |
| `page_publique_sans_appel` | ADR 0064 (SEC-015) | 1.39 | E | page « à propos » ouverte sans compte, serveur en marche, puis arrêté : elle s'affiche ; chaque demande du navigateur est relevée : ses propres fichiers, aucune vers l'API, aucune vers un autre site ; le lien vers le code part sans `Referer` | charger une ressource d'ailleurs ; laisser partir `Referer` |

Chaque preuve du § 2 est citée par une story au moins, ces quatre comprises, relevé le 2026-12-28 sur les 192 stories.

**Aussi, sans preuve ici** : ce que le navigateur garde d'une observation, et les journaux tenus par Sluis. Une personne les cherche (TI-62).

## 3. Le compte

| Comment | Exigences | Nombre |
|---|---|---|
| par des tests seulement | 001 à 007, 009 à 012, 014, 016 à 023, 027, 029 | 22 |
| par des tests, et par Sluis pour une part | 008, 013, 015, 024, 025, 028, 030 | 7 |
| par l'autotest d'un gate | 026 | 1 |

**Aucune n'est prouvée aujourd'hui.** Aucune n'est impossible à tester, mais des morceaux restent flous :

| Exigence | Ce qui manque | Qui |
|---|---|---|
| SEC-024, SEC-028, SEC-030 | la part de Sluis n'a ni date, ni forme de preuve | Architecte, avec Sluis |

Levés le 2026-12-27 : SEC-017, une demande trop lente est coupée, 408, après cinq secondes pour les en-têtes, trente pour un corps, trois cents pour
une pièce ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md)), chiffres à mesurer ; SEC-006 demande le même travail, et la durée n'est qu'un indicateur ; SEC-014 garde son numéro, et chaque défaut nomme sa règle.

**Liste pour le Pentester** : ce qu'aucun test ne voit tout à fait. Les durées (006), l'enchaînement de gestes permis (014), le navigateur réel (016,
022), la part de Sluis (les sept exigences de la deuxième ligne).

## 4. Relecture des défauts de `securite.md`

La table du § 5 mêle deux choses : **l'essai**, ce qu'on envoie, et **le défaut**, ce qu'on casse. Un essai ne se plante pas dans le code. Il reste
utile : c'est l'entrée du test. Le défaut à planter est celui du § 2 de cette page.

| Exigence | Le défaut écrit | Pourquoi il est faible | Remplacé par |
|---|---|---|---|
| SEC-001 | retirer la politique de lignes | le filtre du code le cache si le test passe par une route | un test en SQL, sans filtre |
| SEC-002, 008, 010 à 012, 015, 016, 020 à 023, 026, 028 | citer, envoyer, déposer, rejouer, lire… | un essai, pas un défaut | la ligne de code du § 2 |
| SEC-007 | modifier avec le compte propriétaire | un essai ; et le droit cache le déclencheur | codes d'erreur comparés, empreinte recalculée |
| SEC-009 | verrouiller la vente au lieu de l'ACP | deux gestes sur la même vente s'attendent quand même : le test reste vert | une paire qui ne partage que l'ACP |
| SEC-013 | jeton retrouvé dans un journal | un constat | journaliser l'adresse complète |
| SEC-017 | un texte de 10 Mo | actix-web refuse déjà un corps JSON de plus de 2 Mo [8] : le test reste vert sans notre borne | la borne exacte, et un de plus |
| SEC-018 | garder une session d'une heure | un seul geste est essayé, sur quinze | la liste du contrat, et la limite à la seconde |
| SEC-019 | envoyer sans annonce ni mention | trois défauts en un : le premier vu cache les autres | un par test |
| SEC-024, 025 | restaurer, démarrer sans secret | un essai | marque non lue, valeur de repli |
| SEC-030 | accepter tout certificat | ne voit pas un contrôle qui oublie le nom | y ajouter `VerifyCa` |

**Cette page aussi avait des défauts qui ne prouvaient rien.** Relus le 2026-12-27 par l'architecte sécurité, et corrigés au § 2 :

| Exigence | Ce qui le rendait vain | Corrigé par |
|---|---|---|
| SEC-003, état dans la session | demande de réécrire la session, pas de casser une ligne | ne plus regarder si le titre est clos |
| SEC-007, fichier remplacé | un fichier quelconque ne se déchiffre pas : refusé sans la comparaison | un fichier qui se déchiffre |
| SEC-009, vente verrouillée | une fiche commune, ou la même administratrice, fait attendre les deux gestes | deux personnes, aucune fiche commune |
| SEC-010, résultat de la demande | ne compile pas | le résultat d'avant une correction |
| SEC-014, index du dépannage | un dépannage finit à une heure, et un index ne lit pas l'heure ; le verrou de l'ACP cache son absence | la lecture faite avant le verrou |
| SEC-021, même clé | un geste qui ne peut se faire qu'une fois cache la contrainte retirée | un geste d'essai répétable |
| SEC-029, ordre | avec l'avertissement déjà lu, les règles refusent dans les deux ordres | le même acte, sans l'avoir lu |

**Doublons** : l'annonce après la transaction (009, 027, 029) et la session relue trop tôt (003, 005, 009). On garde un mutant par **fonction
commune**, et un test par geste.

**Une compilation qui doit échouer** (accès typé, SEC-001 et SEC-003) ne porte pas de mutant : l'ADR 0072 dit « invalide » d'un code qui ne compile pas.
trybuild la joue dans un test ordinaire, et rougit si le code interdit compile [9]. Il compare aussi le message du compilateur : une nouvelle
version de Rust peut le changer. Un test de documentation ne convient pas : nextest ne le joue pas.

## 5. Règles de codage sûr

Une règle sans outil s'oublie. **Bloque** : un oui ou un non, sans jugement. **Montre** : à trier.

| Nᵒ | Règle | Outil | Effet |
|---|---|---|---|
| 1 | Une requête SQL est un texte fixe, vérifié à la compilation contre le schéma : `query!` et sa famille [10] | compilation, puis `cargo sqlx prepare --check` en CI [10] | bloque |
| 2 | Aucun SQL assemblé. `sqlx::query`, `raw_sql` et `QueryBuilder` hors de la liste permise sont refusés. À partir de sqlx 0.9, `AssertSqlSafe` aussi : il fait accepter un texte fabriqué, sans rien nettoyer [11] | clippy, `disallowed-methods` [12], et une règle locale | bloque |
| 3 | Toute table qui a `acp_id` a sa politique, forcée, et ses clés composées | test `integration` sur `pg_class` : `relrowsecurity`, `relforcerowsecurity` [13] | bloque |
| 4 | L'application ne se connecte ni en propriétaire, ni en superutilisateur, ni avec `BYPASSRLS` : tous passent outre [2] | test `integration` | bloque |
| 5 | La portée se pose par une seule fonction, pour la transaction : `set_config(…, true)` [1] | règle locale | bloque |
| 6 | Une politique qui lit une autre table peut voir un état ancien pendant une écriture [2]. Un geste qui écrit relit donc sous le verrou | relecture, et tests de SEC-009 | montre |
| 7 | Une contrainte unique ou étrangère passe outre la politique [2]. Son erreur ne sort jamais telle quelle | test de SEC-015 | bloque |
| 8 | Chaque corps reçu refuse un champ inconnu, sans `flatten` : serde ne permet pas les deux ensemble [14] | test de contrat, règle locale | bloque |
| 9 | Une erreur sqlx ne s'écrit jamais avec `{:?}` : son affichage porte le détail de la ligne [4]. Le code et le nom de la contrainte suffisent | règle locale, test de SEC-015 | bloque |
| 10 | Un secret vit dans un type qui se masque, comme ceux de `secrecy` [15], ou un type du kit fait de même | test unitaire, relecture | bloque |
| 11 | Pas de `unwrap`, `expect` ni `panic!` hors des tests | clippy, `unwrap_used`, `expect_used`, `panic`, réglés dans `[lints]` de `Cargo.toml` [16] | bloque |
| 12 | Pas de code `unsafe`. Le kit en a un, pour effacer une clé de la mémoire : le remplacer par `zeroize`, ou l'admettre seul, avec sa raison | `unsafe_code` dans `[lints]` [16] | bloque |
| 13 | L'état d'un titre, un geste et un rôle se lisent par un `match` complet, sans `_` | clippy, `wildcard_enum_match_arm` (non vérifié) | bloque dans `domain` |
| 14 | L'heure et le hasard passent par leurs ports | clippy, `disallowed-methods` sur `Utc::now`, `SystemTime::now` et le hasard direct [12] | bloque |
| 15 | Un jeton se cherche par son empreinte. Une comparaison de secret se fait à durée constante, par la bibliothèque qui le calcule, ou par `subtle`, qui ne promet que son mieux [17] | relecture | montre |
| 16 | Un montant est un nombre entier de centimes : ni `f32`, ni `f64` dans `domain` | règle locale | bloque |
| 17 | sqlx est construit **avec** TLS, et la connexion vérifie le nom : `VerifyFull` [7] | cargo-deny sur les options (non vérifié), test de SEC-030 | bloque |
| 18 | L'adresse du client vient d'une seule fonction, qui connaît les entrées déclarées [6] | clippy, `disallowed-methods` sur `realip_remote_addr` [12] | bloque |

- **Règle locale** : un motif Opengrep, écrit dans ce dépôt. Il lit un dossier de règles sans réseau et sort en erreur s'il trouve [18]. Chaque règle a
  un exemple qui la viole et un qui la respecte : l'autotest joue les deux.
- **Une exception** s'écrit à côté de la ligne, avec sa raison. Le gate compte les exceptions et montre le nombre.
- **clippy bloque** pour ces règles seulement. Le reste de clippy montre, comme dans le kit.
- Ces outils sont **prévus**. Aucun n'a été essayé ici.

## 6. Non vérifié

- `panic` et `wildcard_enum_match_arm` de clippy, dans la version de Rust du projet ; que `disallowed-methods` voie aussi ce que les macros de sqlx écrivent.
- La capacité de cargo-deny à exiger ou interdire une option de sqlx.
- Ce que sqlx fait d'un `VerifyFull` quand il est construit sans TLS. Le test de SEC-030 le dira.
- Le comportement des certificats pour le coffre, le stockage et le relais : leurs bibliothèques ne sont pas toutes choisies.

## Sources

Lues le 2026-12-27.

1. PostgreSQL : [`set_config`](https://www.postgresql.org/docs/current/functions-admin.html)
2. PostgreSQL : [politiques de lignes](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
3. PostgreSQL : [déclencheurs](https://www.postgresql.org/docs/current/sql-createtrigger.html). `TRUNCATE` est un événement à part, par instruction
4. sqlx : [affichage d'une erreur PostgreSQL](https://github.com/launchbadge/sqlx/blob/main/sqlx-postgres/src/error.rs), branche `main`
5. PostgreSQL : [journal des erreurs](https://www.postgresql.org/docs/current/runtime-config-logging.html)
6. actix-web : [`ConnectionInfo`](https://docs.rs/actix-web/latest/actix_web/dev/struct.ConnectionInfo.html)
7. sqlx : [`PgSslMode`](https://docs.rs/sqlx/latest/sqlx/postgres/enum.PgSslMode.html)
8. actix-web : [`JsonConfig`](https://docs.rs/actix-web/latest/actix_web/web/struct.JsonConfig.html)
9. [trybuild](https://docs.rs/trybuild/latest/trybuild/)
10. sqlx 0.9.1 : [`query!`](https://docs.rs/sqlx/latest/sqlx/macro.query.html)
11. sqlx 0.9.1 : [`AssertSqlSafe`](https://docs.rs/sqlx/latest/sqlx/struct.AssertSqlSafe.html)
12. clippy : [réglages](https://doc.rust-lang.org/clippy/lint_configuration.html)
13. PostgreSQL : [`pg_class`](https://www.postgresql.org/docs/current/catalog-pg-class.html)
14. serde : [`deny_unknown_fields`](https://serde.rs/container-attrs.html)
15. [`secrecy` 0.10.3](https://docs.rs/secrecy/latest/src/secrecy/lib.rs.html)
16. Cargo : [`[lints]`](https://doc.rust-lang.org/cargo/reference/manifest.html)
17. [`subtle`](https://docs.rs/subtle/latest/subtle/)
18. Opengrep : [options de `scan`](https://github.com/opengrep/opengrep/blob/main/src/osemgrep/cli_scan/Scan_CLI.ml) et [Rust](https://github.com/opengrep/opengrep/blob/main/OPENGREP.md)
