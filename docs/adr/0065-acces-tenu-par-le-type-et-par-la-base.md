# ADR 0065 : l'accès est tenu par le type, puis par la base

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences »,
  avec la règle S6 ajoutée au § 2 le même jour. Les douze amendements, jusqu'au 2026-12-25, sont décidés par
  délégation, sauf les points 1 à 5 du premier, décidés par le PO. Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le treizième dit ce que le PO a gardé et ce qu'il a retiré. Les quatorzième, quinzième, seizième et dix-septième, du 2026-12-26,
  sont décidés par délégation. Le dix-huitième, du 2026-12-27, suit deux décisions du PO.
  Le dix-neuvième, du même jour, est décidé par délégation. Le vingtième suit deux autres décisions du PO, **à signer par lui**.
  Le vingt et unième, du 2026-12-28, est décidé par délégation.
  Le vingt-deuxième, du même jour, porte trois décisions du PO, **à signer par lui**
- **Date**: 2026-12-24
- **Track**: Software / Security
- **Related**: #1046, [ADR 0062](0062-acp-souveraine-acces-par-qualite-ou-mandat.md),
  [modèle](../domaine/modele-de-domaine.md) règles T, M et S

## Contexte

L'ADR 0062 décide que le contrôle est dans la signature du cas d'usage. Le PRD demande un refus
dans l'application **et** dans la base. Il faut dire comment, et qui peut quoi.

## Décision

### 1. Six accès, et aucun autre

| Type | Pour qui | Ouvre |
|---|---|---|
| `AccesAcp` | une personne et un de ses titres | une ACP |
| `AccesPersonne` | la personne connectée | ses propres données et la liste de ses titres |
| `AccesRegistre` | l'administratrice | ce qu'elle inscrit : ACP, personnes, titres, acte de base |
| `AccesDepannage` | l'administratrice, sur motif | une ACP, en lecture, quatre heures au plus |
| `AccesLien` | le porteur d'un lien signé | un dossier de vente |
| `AccesPlanificateur` | le travail de fond | prévenir et envoyer les courriels, une ACP à la fois |

Leurs champs sont privés et chacun naît dans un seul service. Un cas d'usage reçoit l'un des six.
Un test qui **ne doit pas compiler** prouve qu'on ne peut pas en fabriquer un ailleurs.

L'activation et la connexion sont les seuls cas d'usage sans accès. Leur liste est fermée.

### 2. Le service d'accès lit la base à chaque appel

Il reçoit la personne, l'ACP du chemin et l'en-tête `Titre-Id`. Il lit le titre, calcule son état
à la date de Bruxelles, et délivre l'accès. L'état « échu » se **calcule** : aucun travail de nuit
n'a besoin de passer pour qu'un mandat s'arrête.

Sans `Titre-Id`, il ne délivre qu'un `AccesRegistre` ou un `AccesDepannage`, à l'administratrice
seule, sur les routes que la [matrice des rôles](../conception/matrice-des-roles.md) lui ouvre. Toute
autre personne reçoit la réponse d'une ACP inconnue. (Règle S6, accord de @gilmry le 2026-12-24)

Une délégation exige aussi que le mandat qui la porte soit en cours.

### 3. Une seule table dit qui peut quoi

Elle est dans le domaine, écrite une fois, et reproduite dans
l'[architecture](../conception/architecture.md#qui-peut-quoi). Un `match` sans cas par défaut
oblige à décider pour chaque nouveau titre.

### 4. La base refuse à son tour

- Chaque lecture ou écriture passe par une transaction ouverte **avec un accès**. Elle pose
  l'ACP et la portée, pour cette transaction seulement.
- Chaque table d'ACP a une politique de lignes (`ROW LEVEL SECURITY`) sur `acp_id`. Sans
  réglage posé, aucune ligne n'est visible.
- PostgreSQL n'applique pas ces politiques au propriétaire d'une table. Il y a donc **deux
  comptes** : l'un possède les tables et joue les migrations, l'autre sert l'application et ne
  possède rien. `FORCE ROW LEVEL SECURITY` est posé en plus.
- PostgreSQL ne les applique pas non plus aux clés étrangères. Chaque clé entre deux tables
  d'ACP est donc **composée** : `(acp_id, id)`. Citer la pièce d'une autre ACP est impossible.
- Un gate échoue si une table d'ACP n'a pas sa politique, ou si le compte de l'application a
  un privilège de trop.

### 5. Une séance sans syndic

Décidé par @gilmry le 2026-12-24, règle M21 du modèle : la personne qui a convoqué tient la séance,
pour cette assemblée seulement. Le service d'accès le lit sur la convocation validée. Ce n'est ni un
nouveau titre, ni une délégation : rien n'est à inscrire, rien n'est à clore.

## Alternatives écartées

- **Filtrer seulement en SQL dans l'application.** Un filtre oublié ne se voit pas.
- **Compter seulement sur la base.** Elle ne distingue pas un comptable d'un syndic.
- **Un schéma ou une base par ACP.** Cent migrations à chaque release, et une personne inscrite
  une seule fois n'y a plus de place.
- **Mettre les titres dans le jeton de session.** Un titre clos resterait actif.
- **Confier la séance sans syndic à l'administratrice.** Elle entrerait dans la vie de l'ACP, alors
  qu'elle ne voit que ce qu'elle inscrit.

## Conséquences

- « Mes échéances » ouvre un accès par ACP. Pour trente ACP, c'est trente transactions courtes,
  à mesurer.
- **Limite** : la base protège d'un filtre oublié, pas d'un attaquant qui exécute du SQL à la place
  de l'application. Contre lui, il reste les paramètres liés, le chiffrement et la preuve.
- Réversible côté code. Ajouter `acp_id` après coup sur des données réelles serait coûteux : il est
  présent dès la première migration.

Source : [PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html).

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Il est complété ainsi.

**Décidé par le PO**

1. **Rien ne s'ouvre avant la confirmation** (T10). Un titre préparé par un PV, ou une délégation préparée par le
   syndic, a l'état « à confirmer ». Le service d'accès ne délivre rien pour lui.
2. **Une séance sans syndic** (§ 5) : la personne qui convoque écrit un seul point, nommer un syndic (D3), et dépose
   procurations et PV (D2). Un signataire d'une requête restée sans suite convoque sur les points de la requête, et
   sur eux seuls (G3).
3. **Le syndic échu** fait la reprise des comptes (D5), et encode, valide et paie une facture urgente
   nouvelle, avec un motif visible de tous (D10).
4. **`AccesRegistre` lit une seule pièce** : le PV signé qui nomme la personne (D7), ou l'acte de vente. Il permet aussi
   d'inscrire un jugement (D13), sans lire ni décisions, ni litiges.
5. **La partie adverse** ne lit pas la correspondance avec l'avocat, même comme membre du conseil (D9).

**Décidé par délégation du PO**

6. Cette lecture **s'arrête à la confirmation** (S1). Le document d'une délégation ne se lit pas.
7. La partie adverse est écartée **sous tous ses titres** : la règle porte sur la personne, pas sur le titre (C15).
8. Chacun annule **son propre brouillon** (A2). Un membre du conseil propose un point au nom du conseil (G23).
9. **`droits`** : la réponse liste les gestes permis. Elle sort de la table du § 3, par le même code que
   l'autorisation. Le serveur ne la relit jamais. Un test la compare à la matrice, pour chaque rôle.
10. **Une délégation répond la même chose**, que la personne soit inscrite ou non.

## Second amendement du 2026-12-24

Après la revue de sécurité. Tout est décidé **par délégation du PO**. Les points 1 à 5 ouvrent une lecture :
[gardées par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

1. **Convoquer sans syndic** : la personne lit les noms des personnes à convoquer, sans adresse, jusqu'au PV transmis. Cet
   accès vient de l'assemblée qu'elle tient (§ 5), pas de son titre. (Note du 2026-12-27 : si la séance ne s'ouvre pas, cette
   lecture finit au plus tard le trentième jour après le jour prévu, modèle M21.)
2. **L'ancien copropriétaire** : un titre clos par une vente délivre un accès à un seul cas d'usage, son décompte arrêté à
   l'acte (C8). Tout autre appel est refusé.
3. **Encoder donne la lecture des comptes** (T5).
4. **Chacun relit son propre vote** après le PV (G12). La requête filtre sur la personne connectée, jamais sur un
   identifiant reçu. En dépannage, ce champ est absent.
5. **Le conseil voit à qui remettre un papier**, sans adresse (S4).
6. **`personnes` et `fiches` ont leur politique de lignes**, sans `acp_id`. Dans une ACP : la personne y a, ou y a eu, un
   titre inscrit. Hors d'une ACP : soi, ou l'administratrice. La même règle décide quelle personne un corps peut citer
   (SEC-002). Une clé étrangère et une contrainte d'unicité ignorent les politiques de lignes : le cas d'usage vérifie
   donc avant d'écrire, et une erreur de la base ne sort jamais telle quelle.
7. **Second facteur** : exigé de l'administratrice, du syndic, et de tout titre qui valide, paie ou appelle, comptable
   externe compris.
8. **Geste sensible** : le service d'accès refuse si le dernier code a plus de quinze minutes. L'accès délivré le dit
   dans son type : un cas d'usage sensible ne compile pas avec un accès ordinaire.

## Troisième amendement du 2026-12-24

Décidé **par délégation du PO**. Le point 1 ouvre une lecture,
[gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

1. **La portée d'un copropriétaire est son lot, pas son nom.** Il lit les appels, les paiements et l'écart de ses lots
   actuels, même au nom d'un autre titulaire (C5, C19). La requête part des détentions de la personne connectée. Les
   autres lots, les coordonnées et le compte bancaire de l'autre titulaire n'y sont pas.
2. **Une vente coupe cette portée.** Une ligne au nom du vendeur n'est pas dans la portée de l'acheteur, ni l'inverse,
   même pour un appel passé de l'un à l'autre (C8).
3. **Un seul cas d'usage écrit dans plusieurs ACP** : la commande du serveur, pour ses annonces. Elle ouvre les ACP une à
   une, dans une seule transaction, et n'y lit rien.

## Quatrième amendement du 2026-12-24

Décidé **par délégation du PO**. Les points 1 et 2 ouvrent chacun une lecture,
[gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

1. **Vendeur et acheteur lisent les mêmes dates et les mêmes procurations**, chacun dans son décompte : ce que le calcul a
   retenu (C13). Aucun montant de l'autre. Le reste de la coupure du troisième amendement ne bouge pas.
2. **Une procuration à vérifier** se lit chez le syndic, avec l'assemblée, et chez l'administratrice, par oui ou non. Personne
   d'autre, ni au dossier, ni aux lots.
3. **La pièce qu'une administratrice peut lire est celle du dernier constat** non confirmé. Un remplacement la ferme.
4. **La limite de demandes de la personne passe avant l'accès, celle de l'ACP après.** Sans accès, la réponse reste 404 et
   la limite de l'ACP n'est pas entamée.

## Cinquième amendement du 2026-12-25

Décidé **par délégation du PO**. Il remplace le point 3 du troisième amendement.

1. **Deux cas d'usage écrivent dans plusieurs ACP**, et leur liste est fermée. Ils ouvrent les ACP une à une, dans une seule
   transaction.

| Cas d'usage | Écrit dans chaque ACP | Y lit |
|---|---|---|
| La commande du serveur | l'annonce ; pour une fermeture, aussi la fin de l'accord de convocation | rien |
| Le geste de l'administratrice sur le courriel d'une fiche | l'annonce | par oui ou non : une autre personne, au syndic ou au conseil, a-t-elle un compte ouvert ? |

2. **`AccesRegistre` n'ouvre pas les annonces d'une ACP.** La réponse au geste rend celle qui en naît, et aucune autre. Cette
   lecture est [gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

## Sixième amendement du 2026-12-25

Décidé **par délégation du PO**. Il remplace la table du cinquième amendement. La liste reste fermée à deux cas d'usage.

| Cas d'usage | Écrit dans chaque ACP | Y lit |
|---|---|---|
| La commande du serveur, pour fermer un accès | l'annonce, la fin de l'accord de convocation, le retrait des liens de vente créés sous cet accès | ces liens ; les délégations et les changements de compte faits sous cet accès : identifiant et moment |
| La commande du serveur, pour ses autres gestes | l'annonce, s'il y en a une | rien |
| Le geste de l'administratrice sur une fiche | l'annonce | pour un courriel, par oui ou non : une autre personne, au syndic ou au conseil, a-t-elle un compte ouvert ? Pour une adresse, rien |

1. **La liste à relire va à l'exploitant**, à l'écran de la commande, sans IBAN ni nom. Aucune route ne la rend.
2. **Le syndic et le conseil voient qu'une adresse a changé**, sans la lire. Cette lecture est
   [gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).
3. **Geste sensible** : la liste est celle de FR-003. Le contrat porte le refus sur chacune de ses neuf routes.

## Septième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le sixième amendement. La liste des cas d'usage qui écrivent dans plusieurs ACP ne
change pas.

1. **Retirer le contenu d'une pièce** est un geste de la commande. Il n'ouvre que l'ACP de cette pièce. Il y écrit le jour du
   retrait, le total des pièces et l'annonce. Il n'y lit que l'empreinte et la taille de la pièce, et les identifiants de celles
   qui ont la même empreinte.
2. **Corriger un nom** écrit l'annonce dans chaque ACP où la personne a un titre, et n'y lit rien.
3. **La personne remplacée par une correction** des premiers titulaires n'a plus de titre pour ce lot. « Toutes mes données » lui
   rend ses paiements et son avoir par un seul cas d'usage, ACP par ACP, borné aux mouvements à son nom. Aucun accès à l'ACP n'est
   délivré. Cette lecture est [gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

## Huitième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le premier point de la décision : ce que le type porte, et ce que le domaine vérifie
en plus (C8).

1. **Confirmer** reçoit l'`AccesRegistre` avec l'identifiant de la personne connectée. Sous le verrou de l'ACP, le cas d'usage relit
   les auteurs de tous les constats du dossier. Si cette personne en est, il refuse, quels que soient ses titres.
2. **Constater** reçoit un `AccesAcp` : la personne, son titre, la société qu'elle représente. Le jour vient de l'`Horloge`. Le premier
   jour permis se calcule sous le verrou, à partir des titres et des annonces. L'accès ne le porte pas.
3. **L'auteur gardé** avec un constat est la personne qui a agi, jamais la société ni le titre seuls.

| Où tenir « qui constate ne confirme pas » | Pour | Contre |
|---|---|---|
| Un droit retiré à l'ouverture de l'accès | refusé tôt | lu hors du verrou, donc dépassé si un constat arrive entre-temps |
| **Dans le geste, sous le verrou (retenu)** | juste au moment de l'écriture | un test par cas d'usage, le type ne suffit pas |

## Neuvième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le huitième amendement, et remplace le point 3 du sixième (T10, B2, B3, A5).

1. **Inscrire ou confirmer un titre** reçoit l'`AccesRegistre` avec la personne connectée. Sous le verrou de l'ACP, le cas d'usage relit
   qui a tenu la séance, déposé son PV ou la requête, ou préparé la délégation. Si cette personne en est, il refuse. Le lien se cherche
   par le titre préparé et par la pièce.
2. **Exceptions** : un jugement, toujours. Un PV d'avant l'inscription de l'ACP et le ROI, jusqu'au premier titre de syndic.
3. **Valider un acte de base** reçoit le même accès. Après le premier titre de syndic, une personne qui a écrit ou corrigé le brouillon ne
   le valide pas, quel que soit le changement. Les auteurs du brouillon se relisent sous le verrou.
4. **Inscrire un mandataire** : jamais la personne connectée elle-même.
5. **La fiche d'une administratrice** : aucune route n'en change le courriel ni l'adresse, sauf ceux de la personne elle-même. La
   commande du serveur le fait.
6. **Geste sensible** : la liste est celle de FR-003. Le contrat porte le refus sur chacune de ses treize routes.

L'auteur gardé est une personne, jamais un titre ni une société.

| Quels actes de base une autre personne valide | Pour | Contre |
|---|---|---|
| Ceux qui changent les lots, leur nature, leurs quotités ou le total | moins de gestes à deux | une liste de champs à tenir à jour |
| **Tous, après le premier titre de syndic (retenu)** | une seule règle, sans liste | un geste à deux pour une simple date |

## Dixième amendement du 2026-12-25

Décidé **par délégation du PO**, accepté le 2026-12-26 comme base de travail. Il complète le neuvième amendement (B2, S1).

1. **Lire la pièce d'un acte de base à valider** reçoit l'`AccesRegistre` avec la personne connectée. Le cas d'usage la rend si, à la
   fois, une administratrice l'a déposée pour fonder un acte de base, cette personne n'a ni envoyé ni corrigé le brouillon, et l'acte
   attend encore sa validation. Cette lecture est
   [gardée par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).
2. **Chaque lecture laisse une trace** dans le journal des gestes, écrite avant de rendre le fichier. Au rejeu, il n'y a rien à refaire.
3. **Un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin** : nature « statuts », déposée par une administratrice
   agissant comme telle.

| Dire qu'une pièce fonde un acte de base | Pour | Contre |
|---|---|---|
| Une nature de plus | un mot propre | deux natures pour un même document |
| **La nature « statuts » et la qualité de qui dépose (retenu)** | rien à ajouter au contrat | deux faits à garder au dépôt |

## Onzième amendement du 2026-12-25

Décidé **par délégation du PO**, accepté le 2026-12-26 comme base de travail. Il complète le dixième amendement, d'après les écrans de la maquette v2 et
l'avis de l'architecte sécurité. Les lectures ouvertes sont alors vingt : le PO les a gardées le 2026-12-26.

1. **L'adresse pour un recommandé, sans syndic** (M21). Le cas d'usage reçoit l'accès de l'ACP avec la personne connectée. Il la rend
   si cette personne a convoqué au nom du conseil, ou après avoir présidé la dernière assemblée, si la convocation est partie, si
   l'assemblée n'est ni tenue ni annulée, et si aucun syndic n'est en fonction. Elle ne porte que sur les destinataires d'un
   recommandé de cette assemblée. Chaque lecture laisse une trace, écrite avant la réponse, sans l'adresse.
   (Note du 2026-12-27 : cette lecture finit au plus tard à la fin du jour prévu, heure de Bruxelles, modèle M21. Une assemblée
   convoquée ne s'annule pas dans la version 0.1.0 : « annulée » n'a plus d'objet.)
2. **La liste des participants, sans syndic suivant** (M6). Noms, lots et parts, sans coordonnées, pour la personne qui présidait et que
   la passation désigne. Elle se ferme dès qu'un syndic est en fonction.
3. **La commune entre homonymes** (A5). Pour l'administratrice seule, et seulement si la recherche rend plusieurs personnes du même
   nom.
4. **Le nom d'un acte dont la preuve est rompue** (A1). **Remplacé** le 2026-12-27 : la preuve ne rend plus aucun nom,
   seulement le rang et la date ([ADR 0068](0068-contrat-d-api-materialise.md#vingt-troisième-amendement-du-2026-12-27)).
5. **La pièce d'un remboursement vers un autre compte** (C19). Elle montre un IBAN : ni le conseil, ni le commissaire ne l'ouvrent. Ils
   lisent qu'elle existe, et que le syndic dit avoir confirmé la demande.
6. **L'effacement réussi ferme les accès** de la personne dans la même transaction. **Geste sensible** : la liste est celle de
   FR-003. Le contrat porte le refus sur chacune de ses quatorze routes.

Les trois premières sont des lectures nouvelles,
[gardées par le PO le 2026-12-26](../conception/matrice-des-roles.md#lectures-gardées-par-le-po).

| Nommer l'acte d'une preuve rompue | Pour | Contre |
|---|---|---|
| Toujours | on trouve l'acte tout de suite | un titre lirait le nom d'un acte qui lui est fermé |
| Jamais | une seule réponse pour tous | le syndic cherche avec un rang |
| **Selon la règle qui ouvre l'acte (retenu)** | aucun droit nouveau | deux réponses à dessiner |

## Douzième amendement du 2026-12-25

Décidé **par délégation du PO**, accepté le 2026-12-26 comme base de travail. Il remplace le point 5 du onzième amendement (C19, T9).

1. **La pièce d'un remboursement a sa nature**, « remboursement », choisie au dépôt et jamais changée. Elle est toujours privée. La
   lisent qui peut rembourser un avoir et, une fois l'avoir rendu, la personne remboursée, tant qu'elle a un titre. Une seule
   fonction le décide, pour la lecture, la liste et les lecteurs montrés.
2. **Un remboursement ne cite que cette nature, et aucun autre acte ne la cite.** Qui lit les comptes voit qu'une pièce existe. Pour
   tout autre lecteur, elle est inconnue.
3. **Tout avoir rendu est annoncé** à la personne remboursée, dans la même transaction.

| Dire qu'une pièce de remboursement est réservée | Pour | Contre |
|---|---|---|
| Une case à cocher au dépôt | rien à ajouter aux natures | un choix de plus à faire |
| Selon le compte dit au remboursement | moins de pièces fermées | deux règles pour un même geste |
| **La nature de la pièce (retenu)** | une règle, vraie dès le dépôt | une nature de plus ; qui contrôle demande la pièce au syndic |

## Treizième amendement du 2026-12-26

Décidé **par le PO**.

1. **Retiré** : le délai imposé à un nouveau titre de syndic avant son premier constat est supprimé (C8). Dans le point 2 du
   huitième amendement, le premier jour permis n'existe plus. Constater reçoit toujours un `AccesAcp`, et le jour vient toujours de
   l'`Horloge`. Un syndic en fonction constate dès que son titre est inscrit.
2. **Gardé** : qui prépare un titre ne le confirme pas (T10) ; les vingt lectures et les cinq précisions de la
   [matrice](../conception/matrice-des-roles.md#lectures-gardées-par-le-po). Quatre de ces lectures
   attendent la réponse de l'ASBL (groupe C : modèle, § 13, questions 19, 45 et 46 ; les appels d'un lot, sans question).
3. **Gardé** : les pièces des comptes, relevés bancaires compris, lues par le conseil, le commissaire et le comptable externe (T9, M22),
   en groupe C, sans question au modèle.

Qui constate une vente ou une correction ne la confirme toujours pas (C8).

## Quatorzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il précise le point 4 de la décision, pour le mandataire d'un lot (B3, C5), le représentant d'une
société (T8) et l'effacement (A5). Il porte ici des règles du modèle qui sont nouvelles : ce qui retient un effacement (A5), représentant et
mandat échu compris (T8, M2), et aucun titre pour soi (S3). Aucun droit de lire ou d'agir ne s'ajoute. Ces choix, avec la fin d'une
désignation (B3), sont venus après l'acceptation du PO : ils attendent sa réponse.

1. **Une fiche tient en deux lignes**, sous la même clé : le nom, et les coordonnées. Une politique filtre des lignes, pas des colonnes.
   Dans une ACP, le nom est visible si la personne y a, ou y a eu, un titre, ou si elle y est désignée mandataire d'un lot : désignation en
   cours, à venir ou finie. Les coordonnées restent au titre seul. La politique de `personnes` ne change pas.
2. **Qui lit ce nom** ne change pas : le cas d'usage le rend à qui lit déjà les titulaires de ce lot, ou l'appel. La personne désignée
   n'obtient aucun accès.
3. **Chercher une personne dans toutes les ACP** : une seule fonction du port `Depots` les parcourt une à une, dans la transaction du geste.
   La commande du serveur et « Toutes mes données » vont déjà d'une ACP à l'autre ainsi. La portée posée n'ouvre que les titres, les
   détentions, qui disent si une désignation est finie, et les désignations. Aucun `AccesAcp` n'est délivré.
4. **Elle rend le moins possible** : pour l'effacement, retenu ou non, et la raison. Pour le geste sur un courriel et pour la commande,
   qui lisaient « la liste des ACP » sans dire comment, les ACP où écrire. Cette liste reste dans le serveur.
5. **Un parcours incomplet est une panne.** Chaque ACP relit sa propre ligne et répond. S'il en manque une, ou si une lecture
   échoue, la transaction s'annule : 503, rien n'est effacé ni fermé. Rejoué après une restauration, un effacement n'est pas jugé
   de nouveau et ne parcourt rien.
6. **Le représentant d'une société** n'a pas de titre à son nom : le titre de la société le nomme. Son nom est visible dans l'ACP si un titre
   inscrit, même clos, le nomme, et se montre avec ce titre, à qui le lit. Ses coordonnées restent fermées. Un titre inscrit ne change pas de
   représentant : il se clôt, puis un nouveau s'inscrit.
7. **Le parcours cherche un titre par deux côtés** : qui l'a, et qui y est nommé comme représentant. L'effacement du représentant
   est retenu, « titre_en_cours » : un titre est ce qui permet à une personne d'agir, et il agit par celui-là (T8, A5). Ce titre clos,
   il passe. Ces titres comptent aussi pour annoncer un second facteur retiré, un accès fermé et un nom corrigé (S5) : cela précise le
   point 2 du septième amendement. Groupe C (modèle, § 13, question 50).
   **Une seule fonction du domaine** dit si un titre compte, pour l'effacement et pour ces trois annonces. Un mandat de syndic échu compte
   comme un titre en cours tant que le syndic garde des pouvoirs (M2) ; clos, ou un nouveau syndic en fonction, il ne compte plus.
8. **Aucun titre pour soi** (S3, T8) : complète le point 1 du neuvième amendement. Le cas d'usage qui inscrit et confirme un titre compare
   la personne de l'`AccesRegistre` à celle du titre et à son représentant. L'une des deux : refusé, rien n'est écrit.

| Chercher une personne dans toutes les ACP | Pour | Contre |
|---|---|---|
| Une fonction de la base qui échappe aux politiques | une seule requête | un passage à côté des politiques, à surveiller pour toujours |
| Une politique qui montre à chacun ses propres lignes | rapide | ne dit pas si une désignation est finie : il faut les détentions des autres ; zéro ligne reste muet |
| **Les ACP une à une (retenu)** | aucune politique contournée ; un manque se voit | une lecture par ACP, à mesurer |

**Tests à écrire** avec l'incrément, sur PostgreSQL, avec le compte de l'application.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Mandataire d'un lot jamais titulaire dans l'ACP : désignation en cours, à venir, puis finie | un titulaire du lot lit son nom | une politique au titre seul ; ne regarder que la désignation en cours |
| La même personne, ligne des coordonnées | aucune ligne, pour tout titre | ouvrir la fiche entière par la désignation |
| Un copropriétaire d'un autre lot | le mandataire est absent de sa réponse | rendre tout nom que la base laisse lire |
| La même personne se connecte et demande l'ACP | la réponse d'une ACP inconnue | ouvrir un accès par la désignation |
| Représentant d'une société syndic, sans titre à son nom : titre en cours, puis clos, puis un nouveau titre qui nomme une autre personne | un copropriétaire lit chaque nom avec son titre | ne regarder que la personne qui a le titre ; ne garder que les titres en cours |
| Le même, ligne des coordonnées, puis son nom depuis une ACP dont aucun titre ne le nomme | aucune ligne | ouvrir la fiche entière ; oublier l'ACP dans la condition |
| Représentant d'une société, titre à confirmer | son nom n'est lu que par l'administratrice | compter un titre préparé comme inscrit |
| Effacement d'un représentant, titre de la société en cours, puis à venir | refusé, « titre_en_cours » ; ce titre clos et le nouveau nommant une autre personne, il passe, et celui de cette personne est refusé | ne chercher que les titres à son nom ; compter un titre clos |
| Mandat de syndic échu, titre du successeur clos pendant l'effacement de la personne, ou pendant qu'un second facteur lui est retiré, dans les deux ordres | chacun finit, sans blocage, comme si l'un était passé après l'autre. Clôture validée avant la lecture : effacement refusé, « titre_en_cours », ou annonce dans cette ACP | lire les titres avant de verrouiller la fiche ; ajouter une ACP à la liste une fois un verrou d'ACP pris |
| Courriel changé du représentant d'une société syndic de deux ACP, compte pas ouvert | une annonce à tous dans chacune | ne chercher que les titres à son nom |
| Second facteur retiré, accès fermé, nom corrigé : le même représentant, dans deux ACP | une annonce dans chacune ; ce titre clos dans l'une, l'autre seule est prévenue | ne chercher que les titres à son nom ; compter un titre clos |
| Mandat de syndic échu, à son nom puis comme représentant, sans successeur ; puis clos ; puis, à part, un nouveau syndic en fonction | effacement refusé, « titre_en_cours », et les trois annonces partent ; dans les deux autres cas, il passe et aucune ne part | ne compter que les titres en cours ; compter tout mandat échu ; oublier le successeur ; une seconde règle dans un des quatre gestes |
| L'administratrice est nommée par un titre, à son nom puis comme représentante d'une société ; à l'inscription, puis à la confirmation | 403, « titre_pour_soi », dans les quatre cas ; rien n'est inscrit, et une autre administratrice y arrive | ne comparer que la personne du titre ; ne vérifier qu'à l'inscription |
| Un acte de l'ACP cite une personne désignée mandataire, sans titre | refusé, comme une personne inconnue | ouvrir aussi `personnes` par la désignation |
| Son nom, demandé depuis une ACP où elle n'est rien | aucune ligne | oublier l'ACP dans la condition |
| Effacement, avec un titre puis une désignation dans la dernière de trois ACP | refusé, avec la raison, sans nommer l'ACP ni le lot | chercher sans ACP posée ; s'arrêter à la première ACP ; ne chercher que là où la personne a un titre |
| Une des ACP ne répond pas, ou la lecture y échoue | 503 ; la fiche, sa clé et les sessions restent | tenir zéro ligne pour « rien trouvé » ; passer à l'ACP suivante après une erreur |
| Pendant le parcours, une pièce, un appel ou un vote est demandé | aucune ligne | poser la portée ordinaire de l'ACP |
| Courriel d'un syndic changé, une ACP ne répond pas | 503 ; ni le courriel ni les annonces ne changent | annoncer aux seules ACP qui ont répondu |

**Limite de la 0.1.0** : rien n'est éprouvé. Le temps du parcours se mesure avec l'incrément qui l'introduit.

Source : [PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html).

## Quinzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il précise les points 3 et 7 du quatorzième amendement : ce que garantit le parcours de toutes les ACP.

1. **La garantie vaut ACP par ACP.** Le parcours vient après le verrou de la fiche. Aucun titre ni aucune désignation ne s'ajoute donc pour cette
   personne pendant qu'il lit. Mais deux ACP se lisent à deux moments : l'ensemble ne décrit pas forcément un même instant.
2. **Dans une ACP, une seule requête** rend le titre échu et celui du successeur. Le même jour, lu une fois, sert pour tout le geste.
3. **La transaction reste en « Read Committed »**, le niveau par défaut de PostgreSQL. Une requête y voit ce qui était validé quand elle
   commence : la relecture faite après un verrou voit donc le geste qui le tenait.

| Lire toutes les ACP | Pour | Contre |
|---|---|---|
| Sur une seule image de la base (« Repeatable Read ») | un même instant pour toutes | l'image se fige à la première requête : un verrou pris ensuite ne la rafraîchit pas, et les relectures sous le verrou d'une ACP verraient l'état d'avant |
| Avec le verrou de toutes les ACP | un même instant, à jour | un geste rare arrête tout le serveur |
| **Une à une, garantie dite ACP par ACP (retenu)** | l'ordre des verrous et les relectures ne changent pas | l'ensemble ne vaut pas pour un seul instant |

**Tests à écrire**, sur PostgreSQL, à deux connexions.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Titre du successeur clos et nouveau successeur inscrit, en un va-et-vient, pendant qu'une ACP est lue | la réponse est celle d'un état qui a existé dans cette ACP | lire le titre échu et celui du successeur en deux requêtes |
| Titre clos pendant que le geste attend le verrou de cette ACP | la relecture le voit clos : aucune annonce pour lui | passer la transaction en « Repeatable Read » ; se fier à la liste sans relire |
| Geste commencé avant minuit et fini après, titre qui finit ce jour-là | un seul jour pour toutes les ACP | relire l'`Horloge` à chaque ACP |

**Limite de la 0.1.0** : rien n'est éprouvé.

Sources : PostgreSQL, [Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) et
[Data Consistency Checks](https://www.postgresql.org/docs/current/applevel-consistency.html).

## Seizième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le point 3 du quatorzième amendement, pour la fermeture d'un accès (S5, FR-050). La portée du parcours ouvre
aussi les accords au courriel de cette personne et les liens de vente qu'elle a créés : l'ACP et l'identifiant, rien de plus. Ils se retirent dans chaque
ACP, même là où son titre est clos. L'annonce ne part que là où un titre compte. Aucun `AccesAcp` n'est délivré.

**Test à écrire** : lien de vente créé, titre clos, puis accès fermé : le lien est refusé, sans annonce dans cette ACP. Défaut à remettre : ne parcourir
que les ACP où un titre compte.

## Dix-septième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le seizième, pour la liste rendue à l'exploitant à la fermeture d'un accès (S5, FR-050).

1. **La liste porte sur toutes les ACP** où la personne a changé un compte de l'ACP ou préparé une délégation sous cet accès, que son titre y soit clos ou non.
   La portée du parcours ouvre donc aussi ces deux sortes d'actes, par leur auteur : l'ACP, l'identifiant et le moment. Ni IBAN, ni nom.
2. **L'auteur d'un changement de compte** est gardé avec sa version, par personne, comme celui d'une délégation.
3. Ces ACP ne reçoivent pas d'annonce si aucun titre de la personne n'y compte. Aucun acte n'est annulé.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Compte changé dans une ACP, délégation préparée dans une autre, les deux titres clos, puis accès fermé | les deux actes sont listés, sans annonce dans ces ACP | ne parcourir que les ACP où un titre compte, ou celles d'un lien ou d'un accord |
| Les mêmes actes faits par une autre personne, ou avant l'ouverture de cet accès | absents de la liste | lister ceux de toute l'ACP ; oublier le moment d'ouverture |

## Dix-huitième amendement du 2026-12-27

La fin des pouvoirs du syndic échu et l'effacement qui attend la remise sont décidés **par le PO** le 2026-12-27 (M2, M3, A5). Leur forme, et le
reste, sont décidés **par délégation du PO**. Ce qui suit remplace, dans les amendements d'avant, tout ce qu'un syndic échu gardait encore.

1. **Mandat échu** : dès le lendemain du dernier jour, `AccesAcp` ne porte plus qu'un droit, remettre le dossier. Tout autre geste est
   refusé, 403 « mandat_echu », même urgent. Le droit de remettre dure jusqu'à la remise.
2. **Il ne revient jamais.** Clore le titre du successeur ne rend plus rien à l'ancien syndic. L'ordre des verrous reste le même : clore un titre
   peut encore rendre un accès à qui présidait la dernière assemblée (M6).
3. **La portée du parcours des ACP** ouvre aussi les passations non remises, pour l'effacement seulement : l'ACP, l'identifiant, l'état.
4. **Assemblée et fin du mandat.** Inscrire un titre de syndic depuis un PV compare deux jours : celui de l'assemblée et la fin du dernier mandat.
   Convoquée par un syndic en fonction le jour de l'envoi, elle s'est tenue un jour où un syndic, même provisoire, était en fonction ; sinon 422,
   raison « assemblee_apres_le_mandat ». Un syndic échu ne convoque pas. Convoquée sans syndic (M7) ou par
   un juge (M8) : elle passe. La demande dit donc le jour de l'assemblée et qui l'a convoquée ; la trace le garde.
5. **PV signé avant la fin du mandat, déposé après** : une administratrice dépose la pièce, une autre confirme le titre. Aucun droit nouveau. Un titre déjà
   inscrit d'après la même décision n'est pas préparé une seconde fois à la signature.
6. **Ouverture d'un accès** : le moment où le lien d'activation sert et où le compte s'ouvre. Il s'inscrit une fois. Un mot de passe reposé, un
   second facteur refait, un courriel changé ou une session ouverte ne le changent pas. Seule la fermeture de l'accès y met fin. La liste du
   dix-septième amendement part de ce moment.

| Quel contrôle entre l'assemblée et la fin du mandat ? | Pour | Contre |
|---|---|---|
| Aucun | rien à saisir | une règle du modèle que rien ne tient |
| Refuser toute assemblée tenue après la fin du mandat | simple | bloque M7 et M8, qui servent à sortir de là |
| **Comparer les jours, selon qui a convoqué (retenu)** | tient M2 sans bloquer M7 ni M8 | deux champs de plus ; la réponse est une déclaration, relue par la seconde administratrice |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Chaque route d'écriture, le dernier jour, puis le lendemain | permise, puis 403 « mandat_echu », sauf la remise | garder un geste urgent ; compter le dernier jour comme fini |
| Remise déclarée trente et un jours après la fin | permise ; ensuite plus rien | borner la remise à trente jours |
| Titre du successeur clos | l'ancien syndic n'a que la remise, si elle reste à faire | faire recompter le mandat échu |
| Assemblée convoquée par le syndic, tenue le dernier jour, puis le lendemain sans syndic en fonction | titre préparé, puis 422 | comparer avec le jour du dépôt ; se tromper d'un jour |
| Même assemblée, convoquée selon M7, puis par un juge | titre préparé | refuser sans regarder qui convoque |
| Assemblée tenue sous un syndic provisoire | titre préparé | ne regarder que le dernier titre |
| PV déposé après l'échéance, titre confirmé, puis PV signé dans KoproGo | un seul titre | en préparer un second |
| Second facteur refait, puis accès fermé | la liste part de l'ouverture de l'accès | prendre le dernier changement du compte |

Note du 2026-12-28 : dans cette table, « titre préparé, puis 422 » est périmé depuis le [vingtième amendement](#vingtième-amendement-du-2026-12-27), point 2. Tenue le
lendemain, sans syndic en fonction, l'assemblée avertit : le titre se prépare après l'avertissement.

## Dix-neuvième amendement du 2026-12-27

Décidé **par délégation du PO**, pour suivre le modèle (M3, M6, T8, T10). Il remplace, **pour la lecture seulement**, « Le droit de remettre dure
jusqu'à la remise » du dix-huitième. Déclarer la remise reste sans limite de temps.

1. **Lecture du dossier : quatre-vingt-dix jours** après le dernier jour, à l'heure de Bruxelles, pour tout syndic sortant. Le quatre-vingt-dixième jour
   compte encore. Un successeur en fonction n'y change rien. La remise déclarée ferme la lecture plus tôt.
2. **Ensuite, une forme réduite** : la sorte de chaque élément manquant et la date limite. Ni pièce, ni nom de fichier, ni contenu. Une pièce demandée
   directement : 403 `titre_insuffisant`, « lecture_finie », la même réponse qu'elle existe ou non.
3. **Remise incomplète** : 422 `regle_non_respectee`, avec la sorte de chaque élément sans pièce ni explication. Rien n'est écrit. La lecture ne se rouvre pas.
   (Remplacé par le vingtième amendement, point 3 : elle avertit, puis s'inscrit incomplète. La lecture ne se rouvre toujours pas.)
4. **Aucune pièce déposée par une personne sortante** pour sa remise. Elle explique ce qui manque.
5. **Reconduit** : sa passation non remise passe à « fermée » avec la confirmation du titre. Rien ne reste à déclarer pour elle.
6. **Une société** : la passation porte sur la personne qui la représentait. Aucun geste ne change le représentant d'un titre.
7. **Jour et convocateur relus** (T10). Le titre à confirmer porte `assemblee_le` et `convoquee_par`, pour l'administratrice seule. Elle les renvoie en
   confirmant. Changés depuis : 409 `etat_change`. La trace les garde, avec la personne qui les a donnés.
8. **Un titre par décision** : même personne, même nature, même jour d'assemblée. Le second : 422, « titre_deja_inscrit ».

| Que lit une personne sortante après quatre-vingt-dix jours ? | Pour | Contre |
|---|---|---|
| Tout, jusqu'à la remise | rien à calculer | une lecture sans fin |
| Rien | simple | elle ne sait plus ce qu'il reste à expliquer, et l'effacement l'attend |
| **La sorte de ce qui manque (retenu)** | elle peut toujours finir | une seconde forme de réponse à tenir |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Fin le 31 mars 2028 : lecture le 29 juin à 23 h 59, puis le 30 | le dossier, puis la forme réduite | compter depuis la remise attendue ; compter en heure universelle |
| Mandat échu, révoqué, terminé par une démission, un test chacun | les mêmes quatre-vingt-dix jours | ne borner que le mandat échu |
| Successeur en fonction au dixième jour | l'ancien lit encore son dossier | fermer avec le nouveau titre |
| Forme réduite | aucune pièce, aucun nom, aucun texte | rendre la forme entière sans les fichiers |
| Une pièce du dossier, le 91e jour, puis une pièce inconnue | la même réponse 403 | chercher la pièce d'abord |
| Remise à qui manque une explication, avant puis après le 90e jour | 422, les sortes, rien d'écrit (remplacé par le vingtième, point 3) | accepter une remise partielle |
| Rien ne manque, liste vide | remise déclarée | exiger un élément |
| Ancien syndic reconduit, puis effacement demandé | passation fermée ; 422 « titre_en_cours » | laisser la passation ouverte |
| Jour ou convocateur changé entre la lecture et la confirmation | 409 `etat_change` | ne comparer que la personne |
| Le même titre lu par le syndic, puis par l'administratrice | les deux champs pour elle seule | les rendre à tous |
| Second titre depuis la même décision | 422, « titre_deja_inscrit » | comparer la pièce, et non la décision |

## Vingtième amendement du 2026-12-27

Le PO a décidé le 2026-12-27 que KoproGo obéit, et qu'un syndic élu « selon le PV » ou « sans quorum » reçoit son titre avec avertissement et second
administrateur (T10). La forme est décidée **par délégation du PO**. La décision du § 2 ne change pas : aucun geste sans titre.

1. **L'accès se vérifie avant l'avertissement.** Un `AccesAcp` se construit d'abord, à chaque envoi. L'accusé de lecture n'entre pas dans sa construction.
2. **Le dix-huitième, point 4, est remplacé.** Une assemblée tenue sans syndic en fonction, ou convoquée par un syndic échu, n'est plus refusée : elle
   avertit. Le syndic échu ne peut toujours pas convoquer : c'est son titre qui manque.
3. **Le dix-neuvième, sur la remise, est remplacé** : ce qui manque sans explication avertit, puis s'inscrit comme manquant. La remise reste ouverte et
   l'effacement attend, jusqu'à ce que rien ne manque (A5).
4. **Préparer un titre de syndic** : la même route, avec `preparer`. Le titre préparé n'ouvre aucun `AccesAcp`. Il garde la personne qui l'a préparé.
5. **Deux personnes différentes** : la confirmation compare des personnes, dans la transaction. Celle qui a préparé, tenu la séance ou déposé le PV est
   refusée, quel que soit le titre sous lequel elle revient. La base porte la même règle : la personne qui confirme n'est pas celle qui a préparé.
6. **Aucune lecture nouvelle.** Un autre titre qu'un titre de syndic, né d'une telle décision, est refusé.

| Comment préparer sans route neuve ? | Pour | Contre |
|---|---|---|
| Une route « préparer un titre » | explicite | une route de plus, au plafond de 80 |
| Préparer d'office à la signature du PV | rien à faire | un titre contesté naîtrait sans que personne l'ait demandé |
| **Un champ sur l'inscription (retenu)** | même droit, même code récent, même trace | deux gestes sur une route, à distinguer dans les tests |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Décision « sans quorum », préparée par une administratrice, confirmée par une autre | deux avertissements, puis le titre en cours | ouvrir l'accès dès la préparation |
| La même personne confirme, puis sous un autre titre | 403, « titre_prepare_par_la_meme_personne » | comparer le titre, et non la personne |
| Le même titre, envoyé en une fois | refusé, « titre_par_une_seule_personne » | ne vérifier qu'à la confirmation |
| Membre du conseil élu « sans quorum » | refusé, « decision_sans_titre » | admettre toute nature |
| Accusé valable, titre clos entre les deux envois | 403, rien d'écrit | lire l'accusé avant le titre |
| Assemblée tenue après la fin du mandat | avertissement, puis titre inscrit avec sa trace | remettre le refus |

## Vingt et unième amendement du 2026-12-28

Décidé **par délégation du PO**, d'après le modèle (T9, T10, M3, A5, C14, C15). La décision du § 2 ne change pas : aucun geste sans titre. **Aucun droit nouveau.**

1. **La fin d'un titre de syndic avant son terme** se fait à deux, pour tout motif. L'`AccesRegistre` ne suffit pas à la confirmer : le cas d'usage compare aussi
   des personnes, dans la transaction, comme au vingtième. La base porte la règle : qui confirme n'est pas qui a préparé.
2. **La fin préparée n'ouvre aucune pièce.** Qui confirme lit le motif, le jour dit et la sorte de pièce. Le PV signé s'ouvre comme avant (S1).
3. **Le lien d'une charge et d'un litige** n'est rendu ni à la partie adverse, ni au comptable externe, dans aucune sortie. L'accès le retire avant de composer
   la réponse : le cas d'usage ne le reçoit pas. Citer un litige qu'on ne lit pas : la réponse d'un litige inconnu.
4. **Une pièce que le titre n'ouvre pas** répond comme une pièce inconnue, 404. L'acte dit seulement qu'elle est privée, par un texte unique.
5. **Décès et dissolution** : aucun accès réduit de syndic sortant ne naît. L'effacement ne cherche que les passations dont la remise est attendue.

| Où cacher le lien ? | Pour | Contre |
|---|---|---|
| Dans l'écran | rien à changer au serveur | la réponse le porte encore |
| Par un message « lien réservé » | dit pourquoi | dit que le lien existe |
| **Dans l'accès, le champ manque (retenu)** | une seule fonction, toutes les sorties | un test par sortie |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Démission, décès, dissolution, représentant parti, erreur de saisie, en un geste : un test chacun | 403, « titre_par_une_seule_personne », rien n'est clos | ne tester que la révocation |
| La même personne prépare et confirme, sous deux titres | 403, « titre_prepare_par_la_meme_personne » | comparer le titre, et non la personne |
| Qui confirme ouvre la lettre de démission, puis le PV signé | 404 ; ouvert | ouvrir toute pièce de la fin préparée |
| Charge liée, lue par la partie adverse et par le comptable externe : charge, part, écriture corrective, export | le lien manque, la réponse a la même forme qu'une charge sans lien | rendre le champ vide ; oublier une sortie |
| Le comptable externe cite un vrai litige, puis un identifiant au hasard | deux réponses égales | répondre 403 au premier |
| Pièce privée, par le lien direct, pour chaque titre qui lit la charge sans l'ouvrir | 404, comme une pièce inconnue | répondre 403 |
| Représentant d'une société dissoute, sans autre titre, demande l'effacement | il passe | compter toute passation non remise |
| Représentant parti, société encore syndic, remise pas complète | refusé, « dossier_a_remettre » | ne regarder que le titre de la société |

## Vingt-deuxième amendement du 2026-12-28

**À signer par le PO.** Décidé par le PO le 2026-12-28 : la lettre de démission et l'acte de décès lus par qui confirme, l'accord sur un jugement, le dépôt du PV signé par le
syndic (T10, S1, C15, M21). La forme est décidée par délégation du PO. La décision du § 2 ne change pas : aucun geste sans titre.

1. **Le vingt et unième, point 2, est remplacé.** La fin préparée ouvre une pièce de plus : la lettre pour une démission, l'acte pour un décès. Elle s'ouvre à qui peut
   confirmer, jusqu'à la première confirmation. Toute autre pièce reste fermée.
2. **Un jugement qui attend un accord** s'ouvre de la même façon, avec sa pièce, à l'administratrice qui peut le donner. Rien d'autre du litige.
3. **Le droit se juge à chaque lecture**, dans la transaction qui écrit la trace. Pas de trace, pas d'ouverture. Refusée, la pièce répond comme une inconnue, 404.
4. **Donner l'accord** compare des personnes, comme au vingtième. Une seule réponse pour toutes celles qui ne le peuvent pas : elle ne dit pas pourquoi.
5. **Le syndic en fonction dépose un PV signé** à la place de la personne qui a convoqué. Son `AccesAcp` ouvre ce seul geste, et aucune lecture de la séance.

| Comment savoir que le jugement est lu ? | Pour | Contre |
|---|---|---|
| Une case à cocher dans la demande | rien à relire | la demande le dit, le serveur ne le sait pas |
| **La trace de lecture, relue par le serveur (retenu)** | un fait, déjà écrit | l'accord dépend du journal des gestes |

**Tests à écrire** avec l'incrément. Dans la table du vingt et unième, la ligne « Qui confirme ouvre la lettre de démission, puis le PV signé » est remplacée par la première.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Qui peut confirmer ouvre la lettre, l'acte de décès, puis le PV signé, avant et après la première confirmation | ouverts ; puis 404 pour les deux premiers | fermer à la seconde confirmation seulement |
| Une autre pièce de cette fin ; la lettre d'une fin remplacée ; qui a préparé sans l'avoir déposée | trois fois 404 | ouvrir toute pièce de la fin préparée |
| La trace ne s'écrit pas | la pièce ne s'ouvre pas | tracer après l'envoi |
| Le syndic suivant, la veille de son titre, puis le premier jour | 404, puis ouverte | ouvrir dès la préparation de son titre |
| Accord sans lecture ; lecture par une autre personne ; lecture d'avant une nouvelle inscription | refusé trois fois, rien n'est écrit | croire la demande ; ne pas comparer la personne |
| Accord par qui a inscrit, par une partie adverse, par un cotitulaire de son lot | trois réponses égales | dire la raison |
| Jugement en attente : part, décision, fin du litige, votes retenus | rien ne change ; tout suit le jour de l'accord | compter depuis l'inscription |
| Le syndic dépose le PV, puis lit les votes, les observations et la trace des corrections | déposé ; trois lectures fermées | ouvrir la séance avec le dépôt |
