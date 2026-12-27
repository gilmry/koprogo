# ADR 0069 : identité propre, second facteur, une clé par personne

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  Les onze amendements, jusqu'au 2026-12-25, sont décidés par délégation. Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le douzième dit ce que le PO a gardé et ce qu'il a retiré. Du treizième au dix-huitième, du
  2026-12-26, ils sont décidés par délégation. Le dix-neuvième, du 2026-12-27, suit deux décisions du PO.
  Le vingtième et le vingt et unième, du même jour, sont décidés par délégation
- **Date**: 2026-12-24
- **Irréversible** : le format chiffré et la séparation des clés, dès la première donnée réelle
- **Track**: Security / Legal-compliance
- **Related**: #1046, FR-002, FR-003, FR-045, [Sluis](https://github.com/gilmry/sluis) ADR-018 et
  ADR-019, `kit-actix` ADR-002

## Contexte

Une personne est inscrite une fois pour toutes ses ACP. Le PRD exige un second facteur pour
l'administratrice et le syndic, des fiches chiffrées par personne, et un droit à l'effacement.
Le kit a les comptes, les sessions et le chiffrement par personne. Il n'a pas le second facteur.

## Décision

### Se connecter

1. **KoproGo tient ses comptes.** Mot de passe haché par Argon2id, douze caractères au moins,
   essais ralentis. Aucun fournisseur d'identité externe en 0.1.0.
2. **Session en base**, dans un cookie `HttpOnly`, `Secure`, `SameSite=Strict`. Seule son empreinte
   est gardée. Se déconnecter ou changer de mot de passe la révoque aussitôt.
3. **Second facteur par code à six chiffres** (TOTP, RFC 6238) et codes de secours à usage unique.
   Un code ne sert qu'une fois.
4. **Il est exigé par le titre, pas par le compte.** Bruno se connecte sans code pour lire sa part.
   Pour agir comme syndic, le service d'accès refuse tant que la session n'a pas ce facteur.
   Même règle pour une délégation de validation et pour l'administratrice.
5. **La première administratrice** est créée par une commande sur le serveur, jamais par une route.
   Il n'y a aucun compte ni mot de passe par défaut.

### Protéger et effacer

6. **Une clé par personne** pour sa fiche (nom, adresse, courriel, téléphone) et son secret de second
   facteur. **Une clé par ACP** pour ses pièces. Les clés, enveloppées, sont dans une base à
   part. La clé maîtresse reste dans le coffre géré par Sluis.
7. **Retrouver par courriel** passe par une empreinte à clé, jamais par le courriel en clair.
8. **Effacer, c'est détruire la clé.** C'est refusé tant qu'un titre est en cours. Les actes gardent
   l'identifiant et restent valables. Les sauvegardes deviennent illisibles pour cette fiche.
9. **Les journaux ne portent que des identifiants.** Un test y cherche les noms des données d'essai.

## Alternatives écartées

- **Un fournisseur d'identité (Keycloak).** Un service de plus à exploiter, plus lourd que
  l'application. Le kit garde cette porte ouverte.
- **Clés d'accès (passkeys).** Plus sûres contre l'hameçonnage, mais à éprouver avec des syndics
  bénévoles. À étudier ensuite.
- **Code par courriel.** Il ne protège plus rien si la boîte est prise.

## Conséquences

- Téléphone et codes de secours perdus : l'administratrice vérifie la personne hors du produit,
  puis la commande du serveur retire le second facteur. L'ACP en est prévenue.
- Coffre indisponible : les noms ne s'affichent plus, les chiffres et les dates oui.
- **Limites** : le serveur voit en clair ce qu'il affiche. Un PV signé et numérisé contient des noms
  qu'on ne peut pas effacer un par un : la question est ouverte, en groupe C (modèle, § 13, question 4).

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Ces précisions sont décidées **par délégation du PO**.

1. **La clé de l'ACP** protège aussi les comptes bancaires, les noms cités sans compte (A5) et les coordonnées qui
   attendent une confirmation. Une personne pas encore inscrite n'a pas de clé à elle.
2. **Ces coordonnées en attente vivent hors de l'acte**, comme une fiche. L'acte, immuable, n'en garde que la
   référence. À la confirmation, la fiche de la personne est créée et elles sont effacées.

**Limite** : un nom cité sans compte partage la clé de toute l'ACP. On ne peut pas l'effacer en détruisant une clé.
Des coordonnées jamais confirmées n'ont pas encore de durée de garde : à fixer par l'architecte sécurité.

## Second amendement du 2026-12-24

Après la revue de sécurité. Tout est décidé **par délégation du PO**.

### Se connecter

1. **Quinze caractères au moins**, au lieu de douze (point 1). Le NIST les demande quand le mot de passe est seul
   ([SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), § 3.1.1.2). Il l'est toujours au moment où on le choisit.
   Les mots de passe trop connus sont refusés, sur une liste locale.
2. **Second facteur** (point 4) : aussi pour le comptable externe qui valide, paie ou appelle.
3. **Un geste sensible demande un code de moins de quinze minutes.**
4. **Un courriel change après confirmation** depuis la nouvelle adresse. L'ancienne est prévenue. Des coordonnées
   préparées avec un titre ne modifient jamais une fiche existante.
5. **L'identifiant d'une personne est aléatoire** (UUID version 4), pas daté.

### Protéger et effacer

6. **Les clés se sauvegardent à part des données, et moins longtemps.** Sinon une vieille sauvegarde rend lisible ce qui a
   été effacé.
7. **La liste des clés détruites est gardée à part** et rejouée après toute restauration, avant d'ouvrir le service. Elle
   porte des identifiants de clés, aucun nom.
8. **Des coordonnées jamais confirmées sont effacées après quatre-vingt-dix jours.** Le titre reste « à confirmer ». Cela
   ferme la limite de l'amendement précédent.
9. **L'IBAN d'une personne remboursée** est chiffré avec sa clé, comme sa fiche, et jamais rendu.

### Une clé par pièce

10. **Chaque fichier a sa propre clé**, tirée au hasard et enveloppée par la clé de l'ACP. Elle vit dans la base des clés.
    Cela remplace, au point 6 du texte signé, la clé unique de l'ACP pour les fichiers.

| Option | Pour | Contre |
|---|---|---|
| Une clé par ACP | le plus simple | aucune pièce ne s'efface seule |
| **Une clé par pièce (retenue)** | une pièce s'efface seule ; changer la clé de l'ACP ne rechiffre aucun fichier | une ligne de clé par pièce, une ouverture de clé par lecture |

- **Pourquoi maintenant** : après la première donnée réelle, il faudrait rechiffrer tous les fichiers.
- **Coût** : une ligne par pièce et une étape par lecture. La base des clés devient aussi nécessaire que le stockage : la
  perdre, c'est perdre toutes les pièces. Rien n'est encore mesuré.
- **Ce que cela change à l'effacement** : détruire cette clé rend cette seule pièce illisible, y compris dans les
  sauvegardes, une fois passée la garde des anciennes clés. L'acte, son empreinte et la chaîne restent valables : on sait
  qu'une pièce a existé, on ne la lit plus.
- **Ce que cela ne fait pas** : effacer un seul nom dans un PV numérisé. C'est toute la pièce, ou rien.
- **Aucun geste ne le permet en 0.1.0.** L'ouvrir créerait un droit nouveau, et une pièce peut devoir être gardée. C'est au
  PO, après la réponse de l'ASBL (groupe C : modèle, § 13, question 41).

## Troisième amendement du 2026-12-24

Décidé **par délégation du PO**. Il précise le point 5 du texte signé et la première conséquence : la commande du serveur
([FR-050](../conception/prd.md), [architecture](../conception/architecture.md#9-bis-la-commande-du-serveur)).

1. **Deux gestes, et pas d'autre** : créer la première administratrice, retirer un second facteur perdu. Ni titre, ni mot
   de passe, ni lecture d'une ACP.
2. **La commande est dans l'image unique** (ADR 0071). Elle passe par les mêmes cas d'usage que le serveur.
3. **Seule la personne qui exploite le serveur la lance.** Un motif est obligatoire pour un retrait. L'administratrice
   vérifie d'abord l'identité, hors du produit. Si l'unique administratrice perd le sien, l'exploitant vérifie lui-même et
   le dit dans le motif.
4. **Une seule première administratrice**, même si la commande est lancée deux fois en même temps. C'est la base qui le
   garantit, pas une lecture faite avant d'écrire.
5. **Tout tient dans une transaction** : retrait, codes de secours annulés, sessions fermées, trace et annonces.
6. **Qui est prévenu** : la personne, par courriel, et chaque ACP où son titre exige un second facteur. Pour une
   administratrice, toutes les ACP inscrites. L'annonce dit qui et quand, jamais le motif.
7. **La trace** va dans une table à part, en ajout seul : geste, identifiant de la personne, moment, motif. Le journal du
   serveur reçoit la même ligne sans le motif, qui est un texte libre.

| Où garder la trace | Pour | Contre |
|---|---|---|
| Le journal du serveur seul | rien à ajouter | il part après coup : le geste peut exister sans sa trace |
| La chaîne signée d'une ACP | déjà signée | le geste ne concerne aucune ACP en particulier |
| **Une table à part, dans la même transaction (retenue)** | jamais de geste sans trace | elle n'est pas signée |

**Copie** : le journal, gardé hors de la machine par Sluis, se compare à cette table. Il ne dit pas le motif.

## Quatrième amendement du 2026-12-24

Décidé **par délégation du PO**.

1. **La trace de la commande est en ajout seul dans la base.** Le compte de l'application ajoute une ligne à
   `gestes_du_serveur`. La base lui refuse de la modifier ou de la supprimer. La limite du troisième amendement reste : celui
   qui administre le serveur le peut.
2. **Les coordonnées d'un acquéreur suivent le constat qui les porte.** Un constat remplacé perd les siennes dans la
   transaction du remplacement. Les quatre-vingt-dix jours comptent depuis le constat qui les porte : un nouveau constat
   redonne les coordonnées, donc un nouveau délai.

## Cinquième amendement du 2026-12-25

Décidé **par délégation du PO**. Il remplace le point 1 du troisième amendement et complète le point 4 du deuxième
(FR-002, FR-050, règles A5, S4 et S5).

### Le courriel saisi par l'administratrice

1. **Il est « à confirmer » jusqu'à l'usage de son lien d'activation.** D'ici là, la fiche compte comme sans courriel. Seuls
   le lien et son renvoi y partent.
2. **Avant l'usage du lien**, l'administratrice l'ajoute, le remplace ou le retire, avec un motif et un code récent. Rien
   d'autre ne change dans la fiche. L'ancien lien est annulé aussitôt. **Après**, la personne seule change son courriel.
3. **Un courriel, une fiche**, confirmé ou non. La base le garantit sur une empreinte avec clé, puisque la fiche est chiffrée.
   Seule l'administratrice apprend qu'un courriel est pris, et sa route vérifie le titre avant tout le reste.
4. **Jamais confirmé, il s'efface quatre-vingt-dix jours après sa saisie.** Un renvoi du lien ne prolonge pas ce délai, un
   remplacement le recommence.
5. **Chaque geste a sa trace**, dans une table à part, en ajout seul, hors de toute ACP. L'exploitant seul la lit.

| Comment refuser le second de deux gestes simultanés | Pour | Contre |
|---|---|---|
| Le dernier gagne | rien à envoyer de plus | deux liens partent, et personne ne sait lequel compte |
| Une clé d'idempotence | protège aussi d'une réponse perdue | elle ne voit pas deux gestes différents |
| **La version de la fiche (retenue)** | un seul passe, l'autre relit | une réponse perdue se refait à la main |

### La commande du serveur

6. **Trois gestes** : créer la première administratrice, retirer un second facteur perdu, fermer un accès.
7. **La création se relance** avec un autre courriel et un motif, tant qu'aucun compte d'administratrice n'est ouvert. Elle
   garde la même fiche. S'il y a plusieurs administratrices, toutes sans compte ouvert, la commande demande l'identifiant.
8. **Fermer un accès** retire sessions, liens, mot de passe, second facteur, codes de secours, courriel, et l'accord à être
   convoqué par courriel. C'est refusé si le compte n'est pas ouvert. L'identité est vérifiée d'abord, comme pour un second
   facteur. Les titres et les actes validés restent.
9. **Qui est prévenu** : ses ACP comme pour un second facteur retiré, et la personne sur papier. L'annonce ne dit pas le motif.

**Limites** : l'annonce rendue à l'administratrice ne l'est qu'une fois. L'avis d'une fermeture peut n'être montré à personne
dans le produit : l'exploitant prévient alors la personne lui-même.

## Sixième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète les points 2, 5, 6 et 8 du cinquième amendement, et remplace son point 9.

1. **Adresse d'une fiche** : tant que le compte n'est pas ouvert, l'administratrice la corrige aussi, aux mêmes conditions
   qu'un courriel. Un geste change une seule chose. Elle poste elle-même l'annonce, à l'ancienne et à la nouvelle adresse.
2. **Autre administratrice** : la commande l'ajoute, avec motif et trace. Une fiche existante est visée, jamais doublée. Les
   administratrices en place sont prévenues par courriel. La création de la première refuse toujours s'il en existe une.
3. **Fermer un accès** : la commande reçoit l'adresse vérifiée avec l'identité, l'inscrit et efface le téléphone. Elle retire
   aussi les liens de vente créés sous cet accès. Elle liste à l'exploitant les délégations et les changements de compte
   bancaire faits sous cet accès, sans les annuler.
4. **Administratrice qui part** : la fermeture met fin à sa qualité. La commande avertit si c'est la dernière. Pour l'unique, la
   création relancée la lui rend, sur la même fiche. Ses autres titres ne changent pas.
5. **Qui est prévenu d'une fermeture** : ses ACP comme pour un second facteur retiré, et la personne sur papier. L'exploitant
   poste cet avis, à l'adresse vérifiée. L'annonce ne dit pas le motif.
6. **Garde des traces** : cinq ans, en groupe C (modèle, § 13, question 36). Le compte propriétaire supprime ensuite, par
   une étape quotidienne à côté de `migrate`. La base refuse la suppression d'une ligne plus jeune.

| Qui supprime les traces | Pour | Contre |
|---|---|---|
| Le serveur | rien à lancer de plus | son compte pourrait supprimer une trace |
| L'exploitant, à la main | rien à construire | un oubli, et la durée n'est pas tenue |
| **Une étape quotidienne, compte propriétaire (retenue)** | le serveur garde l'ajout seul | une étape de plus à lancer par Sluis |

**Limites** : aucune réponse ne montre l'ancienne adresse, l'administratrice la reprend de ses papiers. L'annonce rendue ne
l'est qu'une fois.

## Septième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète les points 2 et 4 du sixième amendement.

1. **Ajouter une administratrice marche aussi quand il n'en reste aucune.** Le motif et la trace restent obligatoires.
   Personne n'est à prévenir. L'ajout n'est refusé que si aucune n'a jamais été créée : c'est alors la commande de
   création.
2. **Ajouter la remplaçante avant de fermer l'accès de la dernière** est conseillé, pas obligatoire.
3. **Après une restauration**, l'exploitant refait les gestes de la commande qui ne se rejouent pas
   ([ADR 0071](0071-livraison-a-sluis.md#troisième-amendement-du-2026-12-25)).

## Huitième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le point 7 du cinquième amendement et le point 2 du sixième.

1. **Créer la première administratrice** est refusé si le courriel est déjà sur la fiche d'une autre personne. Rien ne
   change.
2. **La création se relance aussi après un ajout**, tant que la personne ajoutée n'a pas ouvert son compte, même si une autre
   administratrice a ouvert le sien. Elle remplace le courriel de la fiche visée, avec un motif, et n'en crée pas d'autre.
3. **Dans tous les autres cas**, elle est refusée dès qu'un compte d'administratrice est ouvert. Une fiche dont le compte est
   ouvert n'est jamais visée.

## Neuvième amendement du 2026-12-25

Décidé **par délégation du PO**. Il ouvre, par la commande du serveur seule, ce que le second amendement laissait fermé : effacer
une pièce. Groupe C (modèle, § 13, question 41) : l'ASBL répond avant toute donnée réelle.

1. **Retirer le contenu d'une pièce déposée à tort**, même citée par un acte validé (A1, S5). Demande vérifiée hors du produit,
   motif, trace, journal hors de la machine, annonce à l'ACP sans le motif. Restent l'empreinte et les dates. Le nom du fichier,
   qui peut nommer quelqu'un, est chiffré avec la clé de la pièce et disparaît avec elle.
2. **Détruire la clé de la pièce** est ce qui l'efface. Elle rejoint la liste des clés détruites. Le fichier est effacé du
   stockage ensuite.
3. **La preuve tient** ([ADR 0067](0067-preuve-signee-par-kongruenz.md)) : un acte porte l'identifiant et l'empreinte de ses pièces,
   jamais leur nom de fichier ni leur état. Retirer une pièce ne change donc rien de ce qui est signé.
4. **Corriger l'orthographe d'un nom** (A5, S5) : même vérification d'identité que pour un second facteur, motif, trace, journal. Le
   nom de la fiche change, et rien d'autre. Actes et PV gardent le nom d'alors.
5. **Personne remplacée** par une correction des premiers titulaires : elle lit ses paiements et son avoir dans « toutes mes
   données ». Aucun accès à l'ACP.

| Que faire d'une pièce déposée à tort | Pour | Contre |
|---|---|---|
| Ne rien permettre | rien à construire | une donnée déposée par erreur reste pour toujours |
| Une route, pour le syndic ou l'administratrice | rapide | un droit neuf, et une preuve s'efface depuis l'écran |
| Effacer la ligne entière | plus rien ne reste | l'acte cite une pièce qui n'a jamais existé |
| **La commande du serveur, contenu seul (retenu)** | l'acte et la chaîne tiennent, le geste se voit | il faut passer par l'exploitant |

**Limites** : une copie déjà téléchargée est hors d'atteinte. Dans les sauvegardes, la pièce devient illisible quand la dernière
sauvegarde de sa clé disparaît, pas avant. Qui possède le fichier peut encore montrer, par l'empreinte, que c'était lui.

## Dixième amendement du 2026-12-25

Décidé **par délégation du PO**. Il précise le point 4 du neuvième amendement (A5, C8, S5).

1. **Corriger un nom** se fait sur pièce, avec un motif, et ne touche que l'orthographe. La trace cite la pièce par son identifiant.
   Une pièce inconnue ou effacée est refusée.
2. **Comparer un nom** : une seule fonction du domaine, employée à la confirmation d'un constat. Majuscules, accents, espaces et
   traits d'union ne comptent pas. Tout autre écart compte.
3. **Un nom mal écrit** se corrige avant la confirmation : la fiche par la commande, le constat par un constat qui le remplace.

## Onzième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le dixième amendement, et remplace la liste du point 3 du septième (A5, C8, S5).

1. **La fiche d'une administratrice** : son courriel et son adresse ne changent que par la commande du serveur, tant que son compte
   n'est pas ouvert. Compte ouvert, la personne les change elle-même. L'adresse est un geste de plus de la commande, avec motif et
   trace. L'exploitant poste l'avis à l'ancienne et à la nouvelle adresse.
2. **Le courriel d'un syndic**, ou du représentant d'une société syndic, au compte pas ouvert : ajouté, remplacé ou retiré, il est annoncé à
   tous les copropriétaires de chaque ACP où ce titre est inscrit, sans être montré. Le délai du syndic repart (C8).
3. **Comparer un nom** : les apostrophes, droites ou courbes, ne comptent pas non plus.
4. **Comparer un courriel** : sans majuscules. La fiche confirmée porte celui du constat, ou aucun. Si le constat n'en donne pas, une fiche
   inscrite depuis ce constat n'en porte pas à la confirmation.
5. **Après une restauration**, un second facteur retiré est rejoué. L'exploitant refait à la main : une administratrice ajoutée, son
   adresse corrigée, une pièce retirée, un nom corrigé
   ([ADR 0071](0071-livraison-a-sluis.md#sixième-amendement-du-2026-12-25)).
6. **Un mot de passe, un second facteur, des codes de secours ou un courriel changés depuis la sauvegarde** : l'ancien ne sert plus. L'accès se
   rouvre par les voies ordinaires.

## Douzième amendement du 2026-12-26

Décidé **par le PO**.

1. **Retiré** : le délai imposé à un nouveau titre de syndic avant son premier constat est supprimé (C8). Dans le point 2 du
   onzième amendement, plus aucun délai ne repart quand le courriel d'un syndic change. L'annonce à tous les copropriétaires reste.
2. **Gardé** : la commande du serveur (S5). Elle retire un second facteur perdu, ferme un accès, efface une pièce déposée à tort et corrige
   l'orthographe d'un nom, toujours avec un motif, une trace et une annonce aux ACP concernées. L'effacement d'une pièce est en groupe C
   (modèle, § 13, question 41).

## Treizième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le point 8 de la décision et précise, pour une fiche effacée, le point qui chiffre l'IBAN d'une personne
remboursée (A5, C19, S5).

1. **L'effacement est définitif.** La fiche garde son identifiant et la marque « effacée ». Une clé naît avec sa fiche, jamais après : une clé détruite
   n'est **jamais recréée** pour la même fiche. Chiffrer pour une fiche effacée est une erreur, pas une clé neuve.
2. **Une seule fonction du domaine** dit si une fiche peut encore servir. La préparation, la confirmation et la commande du serveur l'appellent, pour
   la personne et pour le représentant d'une société. Refus : `regle_non_respectee`, raison « fiche_effacee ».
3. **La recherche** ne rend jamais une fiche effacée.
4. **Un courriel identique** à celui d'une fiche effacée crée une fiche neuve : son empreinte est partie avec lui. Aucune réponse, aucune trace et
   aucune donnée ne relie les deux.
5. **Un avoir déjà dû** se rembourse encore. La clé de la personne n'existe plus : l'IBAN est chiffré avec la clé de la pièce du
   remboursement, pas avec celle de la demande écrite.
   Rien ne s'écrit sur la fiche.

| L'IBAN rendu à une personne effacée | Pour | Contre |
|---|---|---|
| Une clé neuve pour la fiche | rien d'autre ne change | l'effacement n'est plus définitif |
| La clé de l'ACP | simple | il ne s'efface plus seul |
| **La clé de la pièce du remboursement (retenu)** | ce remboursement a toujours sa pièce ; retirer la pièce efface aussi l'IBAN | un second cas dans le chiffrement |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Courriel, adresse ou nom envoyé sur une fiche effacée, par la route puis par la commande | refusé, « fiche_effacee », rien ne change, aucune clé ne naît | créer la clé qui manque ; oublier la commande |
| Personne inscrite de nouveau, même nom et même courriel | une fiche neuve ; « toutes mes données » ne montre rien d'avant | retrouver l'ancienne fiche ; garder l'empreinte |
| Recherche du nom d'une personne effacée | elle n'est pas rendue | rendre la fiche sans son nom |
| Avoir rendu par virement à une personne effacée | accepté ; la fiche ne change pas, aucune clé, aucune annonce à cette personne ; syndic et conseil prévenus | appeler la fonction ici ; recréer la clé ; écrire l'annonce |
| Restauration d'une sauvegarde d'avant l'effacement, puis rejeu | la fiche est de nouveau effacée, et refusée | ne rejouer que la clé, sans la marque |

## Quatorzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le point 2 de la décision et le treizième amendement (FR-002, FR-003, FR-045, S5). La table des verrous
est dans l'[architecture, § 4](../conception/architecture.md#ouvrir-une-session-créer-un-lien).

1. **Ouvrir une session ou créer un lien prend le verrou de la fiche**, dans la transaction qui écrit, et relit l'état du compte : fiche effacée, accès
   fermé, version du mot de passe, second facteur, courriel. Changé depuis la vérification : refus, comme une connexion ratée.
2. **Tout geste qui ferme des sessions ou annule des liens prend ce même verrou** : mot de passe posé, second facteur activé, remplacé ou retiré,
   accès fermé, effacement, courriel changé.
3. **Le hachage du mot de passe se calcule avant le verrou**, jamais dessous.
4. **Aucune session ne se prolonge.** Un code récent demande une nouvelle connexion, avec les mêmes relectures.
5. **Préparer ou activer un second facteur, demander un nouveau courriel** : la session est relue sous le verrou. Fermée : 401.

| Relire l'état du compte | Pour | Contre |
|---|---|---|
| Une transaction « Serializable » | aucune règle à écrire | des gestes à recommencer, et les relectures sous verrou des autres gestes à revoir |
| Le hachage sous le verrou | une seule lecture | le verrou est tenu pendant un calcul long |
| **Une version de l'accès, relue sous le verrou (retenu)** | un seul nombre à comparer, verrou bref | chaque geste qui change l'accès doit la faire avancer |

**Tests à écrire** avec l'incrément. Chaque paire se joue à deux connexions, dans les deux ordres.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Connexion, et mot de passe posé, second facteur activé, remplacé ou retiré, accès fermé ou effacement : un test par geste | le geste d'abord : 401 `connexion_refusee`, aucune session. La connexion d'abord : sa session est fermée par le geste | relire avant le verrou ; ne pas relire ; oublier un des états ; un geste sans le verrou |
| Connexion pour un code récent, et les mêmes gestes | de même ; l'ancienne session ne reçoit aucun moment de code | mettre à jour la session ouverte |
| Mot de passe oublié, et courriel remplacé, accès fermé ou effacement | le geste d'abord : 202, aucun lien. La demande d'abord : son lien est refusé, « lien_inutilisable » | créer le lien sans relire |
| Usage d'un lien, et les mêmes gestes | le geste d'abord : « lien_inutilisable », aucun mot de passe, aucune session | ne relire que le lien, pas le compte |
| Nouveau courriel demandé, ou second facteur préparé puis activé, et accès fermé ou effacement | le geste d'abord : 401 `non_connecte`, aucun lien, aucun secret | se fier à la session lue avant le verrou |
| Même code de secours, ou même lien, envoyé deux fois ensemble | un seul passe | le marquer utilisé hors de la transaction |
| Verrou de la fiche tenu par un autre geste | le hachage est déjà fini quand la connexion attend | hacher après le verrou |
| Session ouverte depuis douze heures, utilisée sans arrêt | refusée | repousser la fin à chaque appel |

## Quinzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le quatorzième amendement (C7, G2, S2, S5, T10, FR-003, FR-043). Il s'ajoute aux verrous de
l'[ADR 0070](0070-petite-comptabilite-derriere-un-port.md#onzième-amendement-du-2026-12-26), sans en changer l'ordre.

1. **Un geste qui ouvre un accès durable, ou un accord, prend aussi la fiche de qui agit** et relit sa session sous les verrous : lien de vente, titre, titulaires
   et transfert, délégation, dépannage, lien de premier accès, accord au courriel. Session fermée : 401 `non_connecte`, rien n'est écrit.
2. **Un lien de vente** relit aussi le titre et le dossier. Seule la fermeture de l'accès de qui l'a créé le retire. Un mot de passe posé ou un titre clos ne le
   retirent pas : aucune règle ne le dit.
3. **Mot de passe oublié** : 202 avant toute recherche et tout verrou. La demande est gardée par l'empreinte du courriel, la même ligne dans tous les cas. Le travail
   de fond crée le lien, recommence une heure au plus en cas d'échec, puis l'abandonne : la personne demande de nouveau.

| Faire suivre la demande | Pour | Contre |
|---|---|---|
| En mémoire, après la réponse | rien à garder | perdue si le serveur s'arrête |
| Le courriel en clair, en file | simple | une donnée personnelle de plus, même pour qui n'est pas inscrit |
| **L'empreinte, en file (retenu)** | survit à un arrêt, rien en clair | une table de plus, à vider |

**Tests à écrire** avec l'incrément. Les gestes envoyés ensemble se jouent à deux connexions, dans les deux ordres.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Lien de vente créé, et accès fermé | la fermeture d'abord : 401, aucun lien. Le lien d'abord : retiré, 404 | ne prendre que l'ACP ; ne pas relire la session ; lister les liens avant le verrou de la fiche |
| Lien de vente créé, et mot de passe posé | le mot de passe d'abord : 401, aucun lien. Le lien d'abord : il sert encore | ne pas relire la session ; retirer le lien |
| Lien de vente créé, et titre clos | la clôture d'abord : 403, aucun lien. Le lien d'abord : il sert encore, jusqu'à sa fin | ne relire que la session ; retirer le lien |
| Titre confirmé, titulaires ou transfert confirmés, délégation préparée, dépannage ouvert, courriel d'une fiche saisi, accord donné ; et accès de qui agit fermé : un test par geste | la fermeture d'abord : 401, rien n'est écrit. Le geste d'abord : il vaut, sauf l'accord et le dépannage, qui ne servent plus à cette personne | oublier un des gestes ; se fier à la session lue avant les verrous |
| Deux confirmations, où la personne nommée et celle qui agit s'inversent | les deux se terminent, sans blocage | verrouiller la fiche de qui agit à part, hors du tri |
| Mot de passe oublié, fiche tenue par un autre geste, puis courriel inconnu | 202, même durée, avant tout verrou | chercher la fiche avant de répondre |
| Suite en échec, puis serveur arrêté et relancé | un seul lien part, dans l'heure | garder la demande en mémoire ; effacer la demande avant de créer le lien |
| Suite en échec pendant plus d'une heure | demande effacée, aucun lien ; une nouvelle demande marche | recommencer sans fin ; envoyer un lien après l'heure |
| Contenu de la file, pour un courriel inscrit et un inconnu | la même forme, aucun courriel en clair | n'écrire que pour un courriel inscrit |

## Seizième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le quinzième amendement (A5, C8, FR-002, FR-045).

1. **Un geste sans retour**, qui détruit une clé ou une donnée, prend aussi la fiche de qui agit et relit sa session sous le verrou. L'effacement de sa fiche, et tout
   constat, rejoignent donc la règle ; remplacer un courriel et confirmer y étaient déjà. Session fermée : 401 `non_connecte`, rien n'est effacé.
2. **Mot de passe oublié** : cinq demandes par quinze minutes pour un même courriel, trente pour une même origine, comme les connexions ratées se comptent par
   compte et par origine. Même réponse pour un courriel inscrit et un inconnu : 429 `trop_d_essais`. Le seuil de cent échecs de suite ne change pas. Chiffres
   **non mesurés**, à revoir à la première mesure.

**Tests à écrire** avec l'incrément, à deux connexions et dans les deux ordres pour les deux premiers.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Effacement de sa fiche, et accès fermé, puis mot de passe posé | le geste d'abord : 401, rien n'est effacé. L'effacement d'abord : il vaut, et le geste est refusé | se fier à la session lue avant le verrou |
| Constat qui en remplace un autre, et accès de qui agit fermé | la fermeture d'abord : 401, le constat et les coordonnées en attente restent. Le constat d'abord : il vaut | ne prendre que l'ACP ; se fier à la session lue avant les verrous |
| Cinq demandes, puis une sixième, pour un courriel inscrit et pour un inconnu | cinq fois 202, puis 429, la même réponse. Quinze minutes après la première : 202 | ne compter que les inscrits ; compter les refus |
| Trente demandes d'une même origine, pour trente courriels, puis une autre | la dernière reçoit 429, une autre origine reçoit 202 | ne compter que par courriel |

## Dix-septième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète les quinzième et seizième amendements (C1, S5, FR-050).

1. **Inscrire ou changer un compte de l'ACP** prend la fiche de qui agit, puis l'ACP, et relit la session sous les verrous. La fermeture d'un accès liste ces
   changements : chacun est donc dans la liste, ou refusé, 401 `non_connecte`. La délégation suivait déjà cette règle.
2. **Chaque route qui écrit a sa ligne** dans `architecture.md`, § 4 : fiches, ACP, session relue ou non, et pourquoi non. Le gate la compare au contrat.
3. **Le mandataire d'un lot et la convocation** ne relisent pas la session : ils n'ouvrent aucun accès et ne détruisent rien.
4. **Un lien de vente dont l'auteur est effacé** vit jusqu'à sa fin ou son retrait. C'est ce que donnent les règles actuelles : aucune ne le retire.

| Qui garantit que chaque geste a ses verrous ? | Pour | Contre |
|---|---|---|
| Une table des seuls gestes à part | courte | un oubli ne se voit pas |
| **Une ligne par route, comparée au contrat (retenu)** | une route neuve sans ligne fait échouer le gate | une table longue ; le gate voit l'absence, pas une raison fausse |

**Tests à écrire** avec l'incrément, à deux connexions et dans les deux ordres pour le premier.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Compte de l'ACP changé, et accès de qui agit fermé | la fermeture d'abord : 401, le compte ne change pas. Le changement d'abord : il vaut, et il est dans la liste | ne prendre que l'ACP ; se fier à la session lue avant les verrous ; lire la liste avant le verrou de la fiche |
| Lien de vente créé, puis fiche de son auteur effacée | le lien sert jusqu'à sa fin, et son retrait marche encore | le retirer à l'effacement ; perdre le lien vers son dossier |

## Dix-huitième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète les treizième et quinzième amendements, et précise le point 3 du dix-septième (M2, M6, A5, C19).

1. **Clore un titre**, délégation retirée comprise, prend la fiche de qui agit, puis l'ACP, et relit la session sous les verrous. La clôture peut rendre un accès à
   quelqu'un d'autre : l'ancien syndic échu (M2), ou qui présidait la dernière assemblée (M6). Leur fiche n'est pas prise.
2. **Rembourser un avoir** prend la fiche de la personne remboursée, puis l'ACP, et relit sous les verrous si elle est effacée. Non : IBAN sous sa clé. Oui : sous la clé
   de la pièce du remboursement, sans annonce à elle. Le remboursement n'est jamais refusé pour cette raison.
3. **La convocation** ne relit toujours pas la session, pour une raison plus exacte : elle n'ouvre qu'une lecture bornée, ou à qui a déjà un titre, et ne détruit rien.
   D'autres routes ont la même raison : `architecture.md`, § 4.

**Tests à écrire** avec l'incrément, à deux connexions et dans les deux ordres.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Titre du successeur clos, et accès de qui agit fermé ; de même sans aucun autre syndic, puis pour une délégation retirée | la fermeture d'abord : 401, le titre reste, aucun accès n'est rendu. La clôture d'abord : elle vaut | ne prendre que l'ACP ; se fier à la session lue avant les verrous |
| Clôture et geste qui prend la fiche de l'ancien syndic | les deux passent, sans blocage | prendre la fiche de l'ancien syndic après l'ACP |
| Avoir remboursé par virement, et effacement de la même personne | l'effacement d'abord : IBAN sous la clé de la pièce, aucune annonce à elle, il se déchiffre encore. Le remboursement d'abord : IBAN sous la clé de la personne, elle est prévenue ; l'effacement passe ensuite et l'IBAN ne se lit plus | ne prendre que l'ACP ; lire l'état de la fiche avant son verrou ; refuser le remboursement |

## Dix-neuvième amendement du 2026-12-27

Les deux premiers points sont décidés **par le PO** le 2026-12-27, d'abord pour le mandat échu, puis pour « le syndic révoqué ou démissionnaire ». **À confirmer
par l'ASBL avant toute donnée réelle.** Le reste est décidé **par délégation du PO** (A5, M3).

1. **L'effacement attend la remise du dossier**, pour tout syndic sortant : mandat échu, révoqué ou terminé par une démission.
2. **Il n'attend que cela** : la remise déclarée, l'effacement passe, si rien d'autre ne le retient.
3. **Trois raisons de refus**, dans cet ordre : « titre_en_cours », « mandataire_de_lot », « dossier_a_remettre ». Le refus est général : ni l'ACP, ni
   ce qui manque au dossier.
4. **Personne n'est retenu sans pouvoir y mettre fin** : la remise reste ouverte au syndic sortant dans les trois cas, sans limite de temps. Un
   élément sans pièce se remet avec une explication. Un titre clos pour « erreur de saisie » n'a pas de passation : il ne retient pas.
5. Pour une société, la passation retient la personne qui la représentait à la fin du mandat.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Mandat échu, révoqué, puis terminé par une démission, dossier non remis, un test chacun | 422, « dossier_a_remettre » | ne retenir que le mandat échu |
| Le même, remise déclarée, puis effacement | 201 | retenir encore ; demander une pièce pour chaque élément |
| Titre encore en cours et passation non remise ailleurs | « titre_en_cours » | dire la raison suivante, ou les deux |
| Titre de syndic clos pour « erreur de saisie » | 201 | ouvrir une passation pour ce titre |
| Dossier non remis dans deux ACP, remis dans une | 422, sans nommer d'ACP | s'arrêter à la première ACP |

## Vingtième amendement du 2026-12-27

Décidé **par délégation du PO**. Il remplace « douze caractères au moins » dans la décision signée, § « Se connecter », point 1. Le reste la précise.

1. **Quinze caractères au moins**, pour tous, avec ou sans second facteur.
2. **Argon2id réglé au moins à** 19 456 Kio de mémoire, deux passes, un fil : le minimum d'OWASP [1]. Le réglage est gardé avec chaque empreinte. La
   première story qui mesure la machine peut l'augmenter, jamais le baisser. Un mot de passe gardé avec un réglage plus faible est haché de
   nouveau à la connexion suivante.
3. **Appareil reconnu** : une marque tirée au hasard, dans un cookie à part, `HttpOnly`, `Secure`, `SameSite=Strict`. Le serveur n'en garde que l'empreinte, liée à
   la personne. Cent échecs de suite au plus : quatre-vingt-dix ailleurs, dix gardés aux appareils reconnus, tous ensemble. La marque n'ouvre rien
   seule. Règles et fin : [sécurité, § 5](../conception/securite.md#un-appareil-reconnu-sec-004-sec-005-sec-018).
4. **Chaque pièce est chiffrée en AES-256-GCM**, avec sa propre clé de 256 bits et un nombre aléatoire de 96 bits, neuf à chaque chiffrement. L'identifiant de la pièce et
   celui de l'ACP sont liés au chiffrement : un fichier mis à la place d'un autre ne s'ouvre pas. La norme limite le nombre d'usages d'une même
   clé [2] : une clé par pièce en reste très loin.
5. **Homonymes** (A5) : la trace garde les identifiants montrés et la confirmation, jamais un nom, cinq ans comme les autres gestes sur une fiche.
6. **Origine** : toute route qui écrit refuse une autre origine, 403 `origine_refusee`, avant de lire la session. Le cookie strict reste : l'un ne remplace
   pas l'autre.
7. **Aucune adresse de retour** n'est reçue à la connexion.

| Comment limiter les échecs sans fermer la porte à la personne ? | Pour | Contre |
|---|---|---|
| Un seul compteur | simple | des échecs venus d'ailleurs privent la personne de son accès |
| Ralentir seulement | personne n'est bloqué | aucune borne au nombre d'essais |
| **Dix essais gardés aux appareils reconnus (retenu)** | une borne, et un accès gardé | un cookie et deux compteurs de plus |

Les tests de l'appareil reconnu, des homonymes et de l'origine sont dans [sécurité, § 5](../conception/securite.md). **À écrire en plus** avec l'incrément :

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Quatorze, puis quinze caractères, avec et sans second facteur | refusé, puis accepté | garder douze avec un second facteur |
| L'empreinte d'un mot de passe neuf | elle porte au moins le réglage minimal | baisser la mémoire ou les passes |
| Le fichier d'une pièce mis à la place d'une autre de la même ACP | 409 `piece_alteree` | ne pas lier l'identifiant |
| Deux pièces au même contenu | deux fichiers chiffrés différents | une clé et un nombre fixes |

Sources, lues le 2026-12-27 : [1] [OWASP, garder un mot de passe](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) ;
[2] [NIST SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), § 8.3 : 2^32 usages au plus par clé avec un nombre
aléatoire. La forme de la clé et du nombre : [`aes-gcm`](https://docs.rs/aes-gcm).

## Vingt et unième amendement du 2026-12-27

Décidé **par délégation du PO**, d'après l'[analyse de protection des données](../conception/protection-des-donnees.md), § 8.

1. **`GET /moi/donnees` informe**, en plus de rendre les données : douze sortes, chacune avec son usage, ses lecteurs, sa durée et sa source ; puis six droits,
   dont ceux de se plaindre et de saisir un juge. Même réponse pour une personne sans titre.
2. **Ces textes sont fixes**, dans le contrat, relus comme le reste. Aucun n'est composé d'après une ACP ou une autre personne.
3. **Une durée non décidée se dit** : « Pas encore fixée. » Aucune n'est inventée.
4. **Un refus d'effacement nomme les deux recours.**
5. **Rien n'est tranché** des choix P-1 à P-6. **Le motif de l'effacement reste exigé, en attente du PO (P-6).** Ailleurs, un motif absent n'arrête plus
   rien : l'acte porte « motif non donné ». L'effacement est la seule demande laissée à part, parce que ce choix est posé au PO et qu'il n'a pas répondu.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Personne sans aucun titre | les douze sortes et les six droits | ne les rendre qu'avec un titre |
| Une donnée personnelle ajoutée au § 9 de l'architecture | elle entre dans une sorte, ou le test est rouge | ne pas comparer |
| Effacement refusé, pour chacune des trois raisons | la raison et les deux recours | les omettre |
