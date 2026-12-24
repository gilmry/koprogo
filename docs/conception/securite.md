# Sécurité de la 0.1.0 : menaces, flux et exigences

- **Statut** : proposé le 2026-12-24. Les choix techniques sont pris **par délégation du PO**. Rien ici n'ajoute ni ne
  retire un droit. Les trois questions qui en demandaient un sont au [§ 7](#7-trois-questions-tranchées).
- **Corrigé le 2026-12-24 par l'Architecte** : les faits que le modèle, le PRD et le contrat ont changés depuis (§ 3, 5, 6
  et 7). Les menaces n'ont pas bougé, et aucune exigence n'est affaiblie.
- **Entrées** : [modèle](../domaine/modele-de-domaine.md), [PRD](prd.md), [matrice des rôles](matrice-des-roles.md),
  [architecture](architecture.md), [contrat d'API](../../openapi/koprogo.openapi.json).
- **La liste des exigences** vit à un seul endroit : la table du
  [§ 10 de l'architecture](architecture.md#10-menaces). Cette page dit pourquoi, et quel défaut le test doit voir.
- **Ce que vaut cette page** : une revue de conception. Aucun code n'existe, donc aucune menace n'est avérée et aucune
  parade n'est prouvée. « Plausible » : un acteur a le moyen et l'intérêt. « Spéculatif » : il lui faut en plus une
  faille encore inconnue. Aucun score n'est donné : il serait inventé.

## 1. Ce qu'on protège

| Actif | Ce qui arrive s'il est atteint |
|---|---|
| Le compte où payer | l'argent de tous part ailleurs. Rarement récupérable |
| Qui peut agir : titres, mandats, délégations | une personne décide à la place de l'ACP |
| Les votes et les décisions | l'ACP applique ce qu'elle n'a pas voulu |
| L'histoire signée | plus personne ne peut prouver ce qui s'est passé |
| Soldes, dettes, litiges | un voisin apprend les difficultés d'un autre |
| Fiches et pièces | adresses, téléphones et signatures circulent |
| Clés et secrets | tout ce qui précède, d'un coup |

## 2. Qui pourrait nuire

| Acteur | Ce qu'il a | Ce qu'il pourrait vouloir |
|---|---|---|
| Personne extérieure | un écran de connexion, parfois un mot de passe volé ailleurs | entrer, compter les inscrits, bloquer le service |
| Personne qui reçoit un lien de notaire, ou à qui on le fait suivre | un jeton | lire plus que la vente, ou plus longtemps |
| Copropriétaire envers un autre | un titre dans la même ACP | lire un solde, un vote, une adresse |
| Syndic malhonnête | presque tous les gestes de l'ACP | détourner un appel, noter un faux vote, taire une annonce |
| Syndic sortant | des habitudes, des sessions, des liens créés | garder un accès, gêner la suite |
| Délégué, comptable externe | une part des gestes du syndic | faire plus que confié, changer un IBAN |
| Administratrice trop curieuse | l'inscription des titres, le dépannage | lire sans raison, se donner un accès |
| Celui qui vole le compte de l'administratrice | tout ce qu'elle peut, dans toutes les ACP | se faire inscrire syndic |
| Celui qui administre le serveur | ce que le serveur affiche (S5) | lire. Il ne peut pas retoucher sans que la chaîne le montre |

Une même personne peut en cumuler deux. Dans une petite ACP, c'est même courant.

## 3. Chemins d'abus, par parcours

Tous sont plausibles, sauf mention.

| Parcours | Abus | Ce qui l'arrête | Ce qui reste |
|---|---|---|---|
| **Se connecter** | Essayer des mots de passe volés ailleurs | ralentissement, liste de mots de passe connus, second facteur (SEC-004) | un copropriétaire sans second facteur n'a que son mot de passe |
| | Imiter la page de connexion et relayer le code | geste sensible : code récent, annonce (SEC-018, SEC-027) | un code à six chiffres ne résiste pas à cette imitation [N1] |
| | Voler la boîte de courriel | le second facteur reste exigé (SEC-018) | idem, sans second facteur |
| **Tenir sa fiche** | Depuis une session volée, changer le courriel, puis demander un nouveau mot de passe | nouvelle adresse confirmée, ancienne prévenue (SEC-020) | la personne doit lire son courriel |
| | Préparer un titre pour Omar, sans courriel, avec une adresse à soi : on devient Omar | des coordonnées préparées ne modifient jamais une fiche (SEC-020) | l'administratrice trompée par une fausse preuve |
| **Entrer dans une ACP** | Changer un identifiant, citer l'objet ou la personne d'une autre ACP | SEC-001, SEC-002 | rien de connu |
| | Garder un accès après la fin de son mandat | état calculé à chaque appel (SEC-003) | ce qui a été téléchargé avant |
| **Inscrire un titre** | L'administratrice se fait copropriétaire d'un lot par une autre route | interdit par les trois chemins (SEC-014) | deux administratrices qui s'entendent |
| | Confirmer sur une fausse pièce | une personne lit la pièce, tous sont prévenus (SEC-027) | une pièce bien imitée |
| **Déléguer** | Savoir si une personne a un compte | même réponse partout, y compris dans la liste des titres (SEC-006) | rien de connu |
| **Dépanner** | Enchaîner des dépannages pour lire sans fin | un seul ouvert, chacun annoncé (SEC-014) | la lecture elle-même : elle est visible, pas empêchée |
| **Voter** | Noter un faux vote | relecture avant le PV, PV signé sur papier (SEC-023) | une personne qui ne relit pas son vote dans KoproGo ne le voit pas (B, [§ 7](#7-trois-questions-tranchées)) |
| | Relire qui a voté quoi, plus tard | bulletins fermés à la transmission du PV, chacun ne relit que le sien (SEC-023) | la mémoire de ceux qui étaient là |
| **Appeler des fonds** | Le syndic, ou celui qui a pris son compte, met son propre IBAN | second facteur récent, annonce nommée, compte neuf signalé sur l'appel (SEC-019) | sept jours pour réagir, si quelqu'un lit l'annonce. Le premier compte n'attend pas (A, [§ 7](#7-trois-questions-tranchées)) |
| **Payer une facture** | Changer l'IBAN d'un fournisseur, ou inscrire « un nouveau fournisseur » au nom presque pareil | nouvelle validation ; tout IBAN jamais payé est signalé (SEC-011) | une fausse facture acceptée par tous |
| **Déposer une pièce** | Fichier piégé, ou très gros | contenu vérifié, téléchargement seul, quotas (SEC-012, SEC-017) | un piège que le lecteur ouvre sur son poste |
| **Écrire un texte** | Y glisser du code, une formule, un en-tête de courriel | un texte reste un texte (SEC-022) | un texte trompeur, lu par une personne |
| **Vendre un lot** | Deviner ou faire suivre le lien, le trouver dans un journal | SEC-013 | celui à qui on le fait suivre lit ce dossier jusqu'au retrait |
| **Prévenir** | Noyer une annonce grave sous neuf banales, ou ne pas la poster à Omar | annonce grave nommée en premier (SEC-027) | Omar dépend du syndic ou du conseil, qui savent qu'il faut lui poster (C, [§ 7](#7-trois-questions-tranchées)). Sans conseil, du syndic seul |
| **Passer la main** | Le sortant garde une session, un lien, une délégation | tout suit le mandat, les liens se retirent (SEC-003, SEC-013) | rien de connu |
| **Renvoyer une demande** | Réutiliser la clé d'une demande déjà faite pour lire sa réponse | clé liée à la personne, au titre et au contenu (SEC-021) | rien de connu |
| **Exploiter** | Restaurer une sauvegarde et faire revenir ce qui était effacé | liste des clés détruites rejouée (SEC-024) | jusqu'à la fin de garde des anciennes sauvegardes |
| | Bibliothèque piégée ou en retard (spéculatif) | SEC-026 et flux sortants fermés (SEC-028) | une faille que personne ne connaît |

## 4. Segmentation des flux

Des exigences, pas une configuration. L'infrastructure est chez Sluis
([ADR 0071](../adr/0071-livraison-a-sluis.md)). **Ce qui n'est pas dans cette table est interdit.**

| De | Vers | Pour | Interdit en particulier |
|---|---|---|---|
| navigateur, notaire | entrée HTTPS | tout | parler directement au serveur, à une base, au coffre ou au stockage |
| entrée HTTPS | serveur | transmettre | atteindre autre chose que le serveur ; ouvrir le port des mesures |
| serveur | base des données | compte **application** | utiliser le compte propriétaire |
| serveur | base des clés | compte **application** de cette base | un même compte pour les deux bases |
| serveur | coffre | signer, ouvrir et envelopper une clé | créer, exporter ou supprimer une clé maîtresse |
| serveur | stockage | déposer et lire des fichiers déjà chiffrés | rendre un fichier public, donner une adresse directe |
| serveur | relais de courriel | annonces, convocations, liens d'activation, de mot de passe oublié et de confirmation d'adresse | recevoir du courriel |
| `migrate` | base des données, base des clés | compte **propriétaire**, le temps de la migration | rester lancé, être joignable |
| commande d'administration | base des données, base des clés, coffre | première administratrice, second facteur perdu | être appelée par une route |
| sauvegarde | bases, stockage | lire | passer par le serveur ; garder données et clés au même endroit |
| supervision | santé, mesures, journaux | lire | recevoir un nom, un montant, un courriel |

Le serveur n'appelle que ses cinq voisins : deux bases, coffre, stockage, relais. Il ne suit jamais une adresse écrite
par une personne, dans un texte, un fichier ou un en-tête.

| Garantie | KoproGo | Sluis |
|---|---|---|
| Flux sortants | n'appelle que les adresses de sa configuration | refuse tout le reste, même si le serveur est pris |
| Chiffrement en transit | refuse de démarrer hors développement sans chiffrement vérifié | certificats et leur renouvellement |
| Adresse du client | ne croit l'en-tête de l'entrée que si elle vient d'une entrée déclarée [N2] | l'entrée efface celui du client, puis écrit le sien |
| Journaux de l'entrée | dit quelles adresses portent un jeton ou un nom | les masque |
| Coffre | n'utilise que trois opérations | une politique qui n'en permet pas d'autre ; clés non exportables |
| Sauvegardes | fournit la commande qui rejoue les effacements | deux lieux, deux durées, un essai de restauration daté |
| Fin de la chaîne | donne chaque jour rang et empreinte, sans donnée personnelle | les garde hors de la machine |

Comment on le prouve : KoproGo joue SEC-028 dans son gate `integration`, avec un voisin de trop que le serveur ne doit
jamais appeler. Sluis prouve sa part en recette, avant la première donnée réelle.

## 5. Ce que chaque test doit voir

Un test `@security` compte seulement si, la protection retirée, il **échoue**. Voici le défaut à planter.

| Exigence | Précision | Défaut à planter |
|---|---|---|
| **SEC-001** | même réponse et même forme qu'une ACP inconnue ; `Titre-Id` d'une autre personne refusé pareil ; réponses jamais gardées en cache | retirer la politique de lignes ; accepter un titre sans regarder à qui il est |
| **SEC-002** | vaut aussi pour les **personnes**, qui n'ont pas d'ACP : un identifiant est accepté seulement si la personne a ou a eu un titre ici. Sinon, même réponse que pour un inconnu | citer dans un vote une personne d'une autre ACP et lire son nom en retour |
| **SEC-003** | mandat fini pendant la session, délégation dont le mandat est fini, titre à confirmer | garder l'état du titre en mémoire |
| **SEC-004** | ralentissement par compte et par origine ; au centième échec de suite, un nouveau lien est demandé [N1] ; mots de passe trop connus refusés, sur une liste locale ; un code sert une fois, une période de décalage au plus [N3] | rejouer un code ; répartir les essais entre deux adresses |
| **SEC-005** | douze heures au plus ; nouvel identifiant à la connexion ; changer de mot de passe ou de facteur ferme les autres sessions | garder l'ancienne session après le changement |
| **SEC-006** | connexion, activation, délégation, liste des titres, changement de courriel : rien ne dit qu'une personne avait un compte | répondre « déjà utilisé » ; envoyer le courriel avant de répondre |
| **SEC-007** | le compte de l'application ne peut ni modifier, ni supprimer un acte, ni lever le déclencheur | modifier une ligne avec le compte propriétaire : la vérification doit le dire |
| **SEC-008** | la fin de la chaîne est comparée à une copie gardée hors de la base, et aux documents remis | supprimer la dernière entrée |
| **SEC-009** | coffre lent ou absent : rien n'est écrit | valider l'acte avant la signature |
| **SEC-010** | champ inconnu refusé, jamais ignoré | envoyer une majorité dans le vote |
| **SEC-011** | un IBAN **jamais payé par cette ACP** est signalé (`iban_nouveau`), même pour un fournisseur dit nouveau ; un compte changé l'est aussi (`iban_change`), et le numéro d'entreprise compare mieux que le nom ; un paiement vers un autre compte que celui de la charge, ou de la dette de reprise, est refusé | reprendre un fournisseur connu avec une lettre de plus et un autre IBAN ; payer une dette de reprise sur un autre compte |
| **SEC-012** | types admis : PDF, JPEG, PNG, lus dans le contenu ; nom de fichier neutralisé ; nature de pièce permise par le titre | une page HTML nommée `.pdf` ; un nom avec `../` |
| **SEC-013** | trente jours au plus ; contenu figé à la création ; retrait possible par le syndic suivant ; jeton absent de tout journal et de l'en-tête `Referer` | lien sans fin ; jeton retrouvé dans un journal |
| **SEC-014** | aucun titre pour soi par l'inscription, par la détention d'un lot ni par une vente ; un seul dépannage ouvert par ACP ; pièce de litige fermée à la partie adverse, même en dépannage ; recherche de personnes tracée | s'inscrire titulaire d'un lot ; ouvrir deux dépannages |
| **SEC-015** | noms, courriels, IBAN, jetons, paramètres d'adresse, messages d'erreur de la base | faire échouer une contrainte sur un courriel et chercher ce courriel |
| **SEC-016** | cookie strict **et** origine vérifiée ; lire ne modifie jamais ; un seul moyen de s'identifier | envoyer un geste depuis une autre origine |
| **SEC-017** | chaque texte, liste et nombre **envoyé** a une borne dans le contrat, et chaque page aussi ; ce que le serveur compose n'en a pas dans le contrat, mais sa taille est mesurée par `mesure` ; débit limité par personne et par ACP ; quota de pièces | un texte de 10 Mo ; une page de 100 000 lignes |
| **SEC-018** | tout titre qui valide, paie ou appelle demande le second facteur ; un **geste sensible** demande un code de moins de quinze minutes | garder une session d'une heure et changer le compte de l'ACP |
| **SEC-019** | un nouveau compte ne sert que sept jours après son inscription, et une date d'effet passée n'y change rien ; première inscription annoncée aussi ; l'appel montre depuis quand le compte est inscrit, et le nom de l'ACP comme bénéficiaire | changer le compte et envoyer un appel sans annonce ni mention ; s'en servir le sixième jour, ou avec une date d'effet passée |
| **SEC-020** | un courriel change une fois **confirmé depuis la nouvelle adresse** ; l'ancienne est prévenue ; des coordonnées préparées ne modifient jamais une fiche existante | préparer un titre pour une personne inscrite, avec un autre courriel |
| **SEC-021** | clé liée à la personne, au titre, à la route et au contenu ; l'accès est vérifié **avant** de rendre la réponse gardée | rejouer la clé d'un autre ; rejouer la sienne une fois le titre clos |
| **SEC-022** | paramètres liés, texte échappé, politique de contenu ; documents produits sans réseau ni fichier local ; cellules de CSV neutralisées [N4] | un point nommé `=1+1`, un motif avec une balise, un nom avec un retour à la ligne |
| **SEC-023** | bulletins lisibles par qui tient la séance, jusqu'au PV transmis ; ensuite fermés à tous, dépannage compris, et chacun relit **son seul** vote ; le PV imprimé porte l'empreinte de la chaîne ; corriger un vote laisse une trace | lire les bulletins en dépannage ; les lire après le PV ; lire le `mon_vote` d'un autre |
| **SEC-024** | après une restauration : effacements rejoués, sessions, liens et jetons annulés, fin de chaîne comparée ; empreinte du courriel effacée avec la fiche | restaurer une sauvegarde d'avant l'effacement et chercher la fiche |
| **SEC-025** | un secret par usage ; aucun par défaut ; clé locale refusée hors développement ; clés du coffre non exportables [N5] | démarrer sans secret, ou avec celui de l'essai |
| **SEC-026** | versions figées, composants listés, image désignée par son empreinte ; une faille grave connue bloque | ajouter une dépendance dont la faille est publiée |
| **SEC-027** | l'annonce naît avec l'acte ; un geste sensible est **nommé en premier** dans le courriel groupé ; aucun texte libre dans un courriel ; le titre du destinataire est relu à l'envoi | dix annonces dont un changement de compte : il doit se lire d'abord |
| **SEC-028** | cinq voisins et aucun autre ; port des mesures fermé à l'entrée ; en-tête d'adresse cru seulement d'une entrée déclarée | mettre une adresse dans un document produit et attendre un appel |

**Gestes sensibles** : changer le compte de l'ACP, confirmer un titre, une délégation ou une vente, ouvrir un
dépannage, créer un lien de vente, rembourser un avoir, changer son courriel, remplacer son second facteur. Un code
trop ancien donne un refus qui le dit : on se reconnecte, puis on recommence. Celui qui n'a pas de second facteur
redonne son mot de passe. Corriger son adresse ou son téléphone n'est pas un geste sensible.

**Durées, par délégation du PO** : session douze heures ; lien de premier accès sept jours ; lien de mot de passe
oublié une heure ; lien de vente trente jours ; coordonnées jamais confirmées effacées après quatre-vingt-dix jours,
et le titre reste à confirmer.

## 6. Ce qui change un flux ou un droit

Relu le 2026-12-24 après le passage du PM et de l'Architecte. « Fait » veut dire écrit dans les documents : aucun code
n'existe.

« Personne » : l'exigence précise le code à venir, sans toucher au contrat ni aux flux décrits.

| Exigence | Change | Où en est-on |
|---|---|---|
| SEC-002, personnes citées | politique de lignes sur `personnes` et `fiches` | fait : architecture § 4, ADR 0065 |
| SEC-004, longueur du mot de passe | quinze caractères, car le mot de passe est seul quand on le choisit [N1] | fait : contrat, ADR 0069 |
| SEC-006, liste des titres | `Titre.personne` absente d'un titre à confirmer, sauf pour l'administratrice | fait : contrat |
| SEC-008, fin de chaîne | flux : une copie quotidienne vers Sluis | exigence écrite : ADR 0071. À prouver par Sluis |
| SEC-011, IBAN jamais payé | `iban_nouveau`, à côté de `iban_change` | fait : contrat |
| SEC-013, lien | trente jours au plus ; jeton après `#` dans la page | fin bornée, adresse `/lien#jeton`, réponse jamais gardée en cache : fait, contrat. `GET /liens/{jeton}` porte encore le jeton : le serveur et l'entrée doivent le masquer dans leurs journaux. L'entrée dépend de Sluis (ADR 0071). Rien n'est prouvé |
| SEC-014, trois chemins | une autre administratrice inscrit celle qui détient un lot (S3) | fait : contrat, matrice |
| SEC-016, un seul moyen | `porteur` retiré | fait : contrat |
| SEC-017, bornes | tout ce qui s'envoie est borné, et les pages | fait : contrat. Réponses à mesurer |
| SEC-018, gestes sensibles | `second_facteur_requis`, `code_recent_requis` ; comptable externe compris ; changer son courriel et rembourser un avoir aussi | fait : contrat (`PUT /moi/coordonnees`, `POST /encaissements`), ADR 0069 |
| SEC-019 | annonce dès la première inscription, sept jours, mentions sur l'appel | fait : contrat, C1 et C3 |
| SEC-020 | confirmation par l'ancienne route d'activation, et courriel à l'ancienne adresse | fait : contrat, architecture § 4. Le lien seul confirme : ni mot de passe, ni session ouverte |
| SEC-021, 022, 025, 026 | rien | sans objet |
| SEC-023 | chacun relit son propre vote (`mon_vote`) | fait : contrat, matrice |
| SEC-024 | flux : liste des clés détruites, gardée à part | exigence écrite : ADR 0069 et 0071. À prouver par Sluis |
| SEC-027 | geste sensible nommé en premier dans le courriel groupé | fait : PRD |
| SEC-028 | rien de neuf : rend vérifiable le § 9 | sans objet |

## 7. Trois questions tranchées

Tranchées le 2026-12-24 **par délégation du PO**, chaque fois pour l'option recommandée. Le PO ne les a pas validées une à
une. B et C ouvrent une lecture : elles sont
[à relire par le PO](matrice-des-roles.md#cinq-lectures-à-relire-par-le-po).

**A. Un délai avant d'utiliser un nouveau compte de l'ACP.** Il retarde un geste du syndic. Règle C1.

| Option | Conséquence |
|---|---|
| Aucun délai | l'annonce peut arriver après les premiers paiements |
| **Sept jours, compte annoncé tout de suite (retenu)** | le temps de réagir. Un vrai changement de banque se prépare une semaine avant. Le premier compte n'attend pas |
| Une seconde personne confirme | plus sûr, mais un droit nouveau, et souvent personne dans une petite ACP |

**B. Chacun relit son propre vote après le PV.** C'est un droit nouveau. Règle G12, à confirmer par
le juriste.

| Option | Conséquence |
|---|---|
| Personne ne le relit | un vote mal noté ne se voit que sur le papier |
| **Chacun voit le sien, et lui seul (retenu)** | l'absent représenté peut contester dans les délais. C'est aussi une donnée que la personne peut demander [N6] |
| Tous voient tout | contraire à la règle de lecture des votes |

**C. Le conseil voit aussi les annonces à poster.** C'est un droit nouveau. Règle S4.

| Option | Conséquence |
|---|---|
| Le syndic seul | s'il est malhonnête, Omar, sans courriel, n'apprend rien |
| **Le syndic et le conseil (retenu)** | un membre du conseil peut prévenir Omar. Il voit qui n'a pas de courriel, sans voir d'adresse |

## 8. Risques qui restent, à dire aux ACP

- **Une fausse pièce bien imitée** trompe la personne qui la lit. KoproGo vérifie la forme, jamais le fond.
- **Le vol à la banque** se fait hors de KoproGo, qui ne paie pas. Au virement, la banque compare le nom et le compte
  dans la zone euro [N7]. C'est pour cela que l'appel montre le nom exact de l'ACP.
- **L'administratrice** concentre le risque. Son second facteur se laisse imiter. Une clé d'accès la protégerait
  mieux : à étudier avant d'ouvrir à beaucoup d'ACP.
- **Celui qui administre le serveur** peut lire ce qu'il affiche (S5).
- **Un nom écrit dans un PV numérisé** ne s'efface pas seul. Un identifiant qui reste dans un acte après l'effacement
  est encore une donnée personnelle tant qu'on peut le relier à quelqu'un [N8].
- **Ce qui a été téléchargé** ne se reprend pas.

## 9. Sources

Lues le 2026-12-24.

| Repère | Source | Ce qu'elle dit |
|---|---|---|
| N1 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), § 3.1.1.2, 3.1.4, 3.2.2 | quinze caractères si le mot de passe est seul, huit avec un second facteur ; liste de refus ; cent échecs de suite au plus ; un code à usage unique ne résiste pas à l'hameçonnage |
| N2 | [actix-web, `ConnectionInfo`](https://docs.rs/actix-web/latest/actix_web/dev/struct.ConnectionInfo.html) | ne pas se fier à `realip_remote_addr` si le client peut écrire l'en-tête |
| N3 | [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238), § 5.2 | un code accepté ne l'est pas deux fois ; une période de décalage au plus |
| N4 | [OWASP, CSV Injection](https://community.owasp.org/attacks/CSV_Injection) | caractères qui lancent une formule. Aucune parade n'est sûre partout : une cellule neutralisée peut redevenir active une fois réenregistrée |
| N5 | [OpenBao, API Transit](https://github.com/openbao/openbao/blob/main/website/content/docs/api/secret/transit.mdx) | `exportable` et `allow_plaintext_backup` valent faux par défaut, et ne se retirent plus une fois posés |
| N6 | [RGPD](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679), articles 15 et 17 | accès, copie et effacement. L'application au vote est notre lecture, à confirmer par le juriste |
| N7 | [Règlement (UE) 2024/886](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R0886), article 5 quater | vérification du bénéficiaire, due dans la zone euro depuis le 9 octobre 2025 |
| N8 | [RGPD](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679), considérant 26 | une donnée pseudonymisée reste une information sur une personne identifiable |
| N9 | [PostgreSQL, Row Security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | clés étrangères et unicité ignorent les politiques de lignes, et peuvent révéler une ligne cachée. Fonde SEC-002 et SEC-006 |
| N10 | [OWASP, Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | même réponse, même durée, jeton à usage unique, adresse du lien jamais tirée de l'en-tête `Host`, `no-referrer`. Fonde SEC-006 et SEC-013 |
| N11 | [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html), § 8 | un UUID n'est jamais un droit d'accès. Le jeton d'un lien n'en est donc pas un |
