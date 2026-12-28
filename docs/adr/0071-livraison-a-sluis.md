# ADR 0071 : KoproGo livre une image, Sluis l'exploite

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  Les sept amendements, jusqu'au 2026-12-25, sont décidés par délégation. Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le huitième dit ce que le PO a retiré. Le neuvième, du même jour, est décidé par délégation.
  Le dixième aussi, le 2026-12-27, et du onzième au quatorzième, le 2026-12-28.
  Le douzième corrige le onzième : remplacer un litige n'efface rien. Les deux suivants complètent le douzième.
  Le quinzième suit deux décisions du PO du même jour, **à signer par lui**
- **Date**: 2026-12-24
- **Irréversible** : le lien entre branches et environnements, une fois un environnement réel ouvert
- **Track**: Infrastructure
- **Related**: #1046, [PRD](../conception/prd.md) § 7 et § 11, [Sluis](https://github.com/gilmry/sluis)
  ADR-045 et ADR-048

## Contexte

L'infrastructure est hors du produit. Mais le contrat de Sluis (version 2) attend dans le dépôt qu'il
déploie un dossier `deploiement/`, avec des manifestes par cellule. Il faut dire où vit ce dossier.

## Décision

1. **Ce que KoproGo livre** : une image unique, sans outil superflu, désignée par son empreinte. Elle
   contient le serveur, l'écran, `migrate` et la commande d'administration.
2. **Ce qu'elle attend**, décrit dans un seul fichier du dépôt :

   | Besoin | Forme |
   |---|---|
   | Configuration | variables d'environnement. Une variable absente empêche le démarrage et est nommée |
   | Migrations | `migrate up`, étape séparée, avec le compte propriétaire. Le serveur n'en joue aucune |
   | Santé | « vivant » et « prêt ». Le second vérifie la base et la version du schéma |
   | Voisins | deux bases PostgreSQL, un coffre OpenBao, un stockage S3, un relais SMTP |
   | Journaux | une ligne JSON par fait, sur la sortie standard |

3. **Le dossier `deploiement/` vit dans un dépôt de déploiement à part**, tenu avec Sluis. Ce dépôt-ci
   n'a ni manifeste, ni adresse, ni secret, même chiffré.
4. **Branches et environnements** :

   | Dans Git | Donne | Accord |
   |---|---|---|
   | une PR | des gates, aucun environnement | aucun |
   | `main` | une image, puis la recette sur données fictives | première ouverture : le PO |
   | une étiquette `vX.Y.Z` | la **même** image en production | le PO, à chaque fois |

5. **Revenir en arrière** : une migration reste compatible avec la version précédente. On remet
   l'image d'avant, sans défaire la base.
6. **En local**, une commande lance tout avec des voisins de test. Bash, git et Docker suffisent.

## Alternatives écartées

- **Manifestes dans ce dépôt.** Plus direct pour Sluis, mais c'est l'infrastructure qui revient dans
  le produit, dans un dépôt public.
- **Une branche par environnement.** Trois branches qui divergent, et une image différente à
  chacune.

## Conséquences

- Aucun environnement n'est ouvert par cet ADR.
- Aucune donnée réelle avant le socle de sécurité de Sluis (ADR-045) : sauvegarde restaurée,
  journaux hors de la machine, supervision depuis une autre.
- Un dépôt de plus à tenir. Il n'est créé qu'à la première mise en recette.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Décidé **par délégation du PO**. Ce que Sluis doit garantir de plus, avant la
première donnée réelle. Ce sont des exigences : rien n'est encore en place, ni prouvé.

| KoproGo donne | Sluis garantit | Pourquoi |
|---|---|---|
| chaque jour, dans ses journaux, le rang et l'empreinte de fin de chaque chaîne, sans donnée personnelle | les garder hors de la machine, hors de portée du compte de l'application | la vérification compare la fin de la chaîne à cette copie (SEC-008) |
| la liste des clés détruites | la garder à part des sauvegardes des clés | une restauration ferait revenir ce qui était effacé (SEC-024) |
| deux bases séparées, données et clés | deux lieux et deux durées de sauvegarde, les clés moins longtemps | des clés gardées avec les données ne protègent plus rien |
| la commande qui rejoue les effacements, et annule sessions, liens et jetons | ne rouvrir le service qu'après l'avoir jouée ; un essai de restauration daté | idem |
| la liste des adresses qui portent un jeton ou un nom | les masquer dans les journaux de l'entrée | un lien de vente s'y lirait (SEC-013) |

Le partage complet est dans [sécurité, § 4](../conception/securite.md#4-segmentation-des-flux). Les durées de sauvegarde
restent à fixer avec Sluis.

## Second amendement du 2026-12-25

Décidé **par délégation du PO** (FR-045, FR-050). Ce sont des exigences : rien n'est encore en place, ni prouvé.

| KoproGo donne | Sluis garantit | Pourquoi |
|---|---|---|
| un journal des gestes, sur la sortie standard : effacements, gestes de la commande du serveur, gestes sur les fiches. Rang, geste, identifiants, moment | le garder hors de la machine, hors de portée du compte de l'application, aussi longtemps que la plus ancienne sauvegarde, et cinq ans au plus | une sauvegarde ne sait rien de ce qui l'a suivie |
| une marque dans la base restaurée, et la commande qui rejoue le journal puis la retire | poser la marque avant de démarrer le serveur, donner le journal à la commande | tant que la marque y est, le serveur ne se dit pas « prêt » |
| une étape qui supprime les traces de plus de cinq ans | la lancer chaque jour, avec le compte propriétaire | la durée se tient sans droit de plus pour le serveur |

1. **Avant la réouverture**, la commande rejoue les effacements et les accès fermés. Journal absent, illisible, ou avec un rang
   manquant : elle échoue, le dit, et le service ne rouvre pas.
2. **La commande liste à l'exploitant les fiches modifiées depuis la sauvegarde** : identifiants, geste, moment. Il les transmet
   à l'administratrice, qui refait les gestes utiles. Le service peut rouvrir avant.
3. **Le journal ne porte jamais le contenu** : ni nom, ni courriel, ni adresse, ni motif.
4. **La liste des clés détruites reste gardée à part** (premier amendement). Les deux se rejouent ensemble.

| D'où rejouer | Pour | Contre |
|---|---|---|
| La base restaurée seule | rien à garder ailleurs | elle ignore ce qui a suivi la sauvegarde |
| Un journal complet, avec le contenu | tout revient seul | des données personnelles de plus, hors de la machine |
| **Un journal d'identifiants (retenu)** | aucun contenu hors de la base | les gestes sur les fiches se refont à la main |

**Limite de la 0.1.0** : une ligne pas encore sortie au moment de la panne est perdue. Chaque jour, le journal dit son dernier
rang, à côté de la fin des chaînes : une fin coupée se voit au jour près.

## Troisième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le point 2 du second amendement (FR-045, FR-050).

La même liste porte aussi les gestes de la commande qui ne se rejouent pas, comme un second facteur retiré ou une
administratrice ajoutée : identifiants, geste, moment. L'exploitant les refait lui-même.

## Quatrième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le troisième amendement et précise le point 2 du second.

1. **Les gestes de la commande se refont avant la réouverture.** La marque ne se retire qu'une fois ces gestes refaits, ce que
   l'exploitant confirme à la commande. S'il n'y en a aucun, elle se retire après le rejeu.
2. **Les gestes sur les fiches** peuvent se refaire après la réouverture.

## Cinquième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le point 1 du quatrième amendement (FR-045, FR-050).

1. **Quatre gestes de la commande se refont avant la réouverture** : un second facteur retiré, une administratrice ajoutée, une
   pièce retirée, un nom corrigé. L'exploitant le confirme à la commande, qui retire alors la marque.
2. **Pièce retirée** : la clé détruite est dans la liste des clés détruites, rejouée avec le journal. La pièce ne s'ouvre donc déjà
   plus quand l'exploitant refait le geste. Le refaire remet la date, la trace et l'annonce.
3. **Le journal ne porte ni nom, ni nom de fichier, ni motif** : l'exploitant les redonne.
4. **Ce que Sluis garantit ne change pas** : clés sauvegardées à part et moins longtemps, liste des clés détruites et journal gardés
   hors de la machine. Une pièce retirée reste chiffrée dans les sauvegardes, jusqu'à la fin de celles de sa clé.

## Sixième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète les amendements précédents, et remplace la liste du point 1 du cinquième (FR-003, FR-041,
FR-045, FR-050). Ce sont des exigences : rien n'est encore en place, ni prouvé.

| KoproGo donne | Sluis garantit |
|---|---|
| des délais, des codes et des dates lus sur la seule horloge de la machine, jamais sur l'écran | cette horloge est réglée sur une source de temps, et son écart est surveillé |
| une commande du serveur et une étape de migration, sans route | l'accès à la machine, aux bases, au coffre, aux sauvegardes et aux journaux est nominatif : un compte par personne, jamais partagé, et chaque accès laisse une trace hors de la machine |
| trois signaux : chaîne rompue, coffre injoignable, file de courriels bloquée | trois alertes, chacune reçue par une personne nommée ; un essai daté de chacune |

**Ce que porte le journal hors de la machine**, par geste, identifiants et moment, jamais le contenu :

1. effacements, accès fermés, autres gestes de la commande et gestes sur les fiches, comme avant ;
2. la fin d'un titre ou d'une délégation ;
3. un mot de passe, un second facteur, des codes de secours ou un courriel changés. Un code de secours utilisé compte comme un changement.

**Au rejeu, avant la réouverture** :

1. la fin d'un titre ou d'une délégation est refaite. Un titre que la sauvegarde ne connaît pas s'inscrit de nouveau ;
2. l'ancien mot de passe, l'ancien second facteur et les anciens codes ne servent plus. Une fiche dont le courriel avait changé n'en a
   plus, et son compte n'est plus ouvert ;
3. **un second facteur retiré par la commande est rejoué.** Il sort de la liste que l'exploitant refait. Cette liste garde quatre
   gestes : une administratrice ajoutée, son adresse corrigée, une pièce retirée, un nom corrigé ;
4. les quinze jours repartent pour un syndic dont le titre est inscrit de nouveau, ou dont le courriel est ressaisi (C8).

L'écart d'horloge admis et le délai de chaque alerte restent à fixer avec Sluis.

## Septième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le sixième amendement. Le journal hors de la machine porte aussi chaque lecture de la pièce
d'un acte de base à valider : rang, personne, pièce, acte, moment, jamais le contenu. Au rejeu, il n'y a rien à refaire. Ce que Sluis
garantit ne change pas.

## Huitième amendement du 2026-12-26

Décidé **par le PO**. Le délai imposé à un nouveau titre de syndic avant son premier constat est supprimé (C8). Le point 4 du
sixième amendement est retiré : après une restauration, aucun délai ne repart. Le reste du rejeu ne change pas, et ce que Sluis garantit non
plus.

## Neuvième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète les second, quatrième et sixième amendements (FR-045, FR-050). Il demande à Sluis un délai de garde, encore à convenir.

1. **L'effacement attend avant de répondre** que sa ligne soit sortie et que la clé de la personne soit détruite et inscrite dans la liste des clés
   détruites, dix secondes au plus. Attente dépassée : 503 `service_indisponible`, avec la phrase propre à
   cette route, exemple « effacement_peut_etre_fait » du contrat. C'est son seul 503. L'effacement reste fait, et le travail de fond finit.
2. **Au rejeu, une clé de personne détruite vaut effacement**, même si la ligne du journal manque. La fiche garde l'identifiant de sa clé : la
   liste ne nomme donc toujours personne.
3. **La liste à refaire se fait après le rejeu.** Elle signale à part les gestes qui visent une personne effacée depuis, et ne les propose pas à
   refaire. Ils ne retiennent pas la marque.
4. **Refaire un geste cite sa ligne.** Tant que la marque est là, une administratrice ne s'ajoute que pour une ligne à refaire. Aucune fiche, neuve ou
   non, ne reçoit cette qualité pour une personne effacée.

« Sortie » veut dire écrite sur la sortie standard, avec sa position gardée. La garder ensuite hors de la machine reste à Sluis.
**Un effacement qui a répondu « Réussi » ne survit donc à la perte de la machine que si Sluis garde le journal et la liste des clés détruites hors
de la machine, dans un délai convenu et mesuré.** Rien n'est encore convenu, ni prouvé. D'ici là, la limite du second amendement vaut aussi pour lui.

| Attente dépassée : que répondre ? | Pour | Contre |
|---|---|---|
| « Réussi » quand même | la personne sait que c'est fait | la réponse promet plus que ce qui est gardé |
| Attendre sans fin | une seule réponse | une requête bloquée tant que le journal l'est |
| **503, avec sa phrase (retenu)** | ne promet rien, et dit comment savoir si c'est fait | une route dont le 503 n'est pas le 503 commun |

**À prouver en recette, avec Sluis** : machine perdue une fois le délai convenu passé après un « Réussi », puis restauration : l'effacement est refait. Défaut
à remettre : ne pas garder la liste des clés détruites.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Effacement, sortie du journal retenue, puis libérée avant dix secondes | 201 après la sortie, jamais avant | répondre dès la transaction validée |
| Effacement, sortie retenue plus de dix secondes, puis base des clés injoignable : un test chacun | 503, exemple « effacement_peut_etre_fait », sans ce qui reste ; fiche effacée, sessions fermées, la même demande reçoit 401 ; la ligne et la clé suivent, une seule fois | rendre le 503 commun ; annuler l'effacement ; répondre 201 ; laisser la clé en vie |
| Attente en cours, autre geste sur la même fiche | il n'attend pas, et reçoit « fiche_effacee » | attendre avec le verrou tenu |
| Sauvegarde d'avant l'effacement, journal sans sa ligne, clé dans la liste des clés détruites | fiche effacée, marque comprise ; courriel, sessions et liens refusés ; rejoué deux fois, même état | ne rendre que la fiche illisible |
| Clé d'une pièce dans la liste, puis clé d'une fiche que la sauvegarde ne connaît pas | aucune fiche ne change ; le rejeu passe | tenir toute clé pour celle d'une personne ; échouer sur une fiche inconnue |
| Administratrice ajoutée, adresse et nom corrigés, courriel d'une fiche changé, puis effacement de la même personne, tout après la sauvegarde | quatre gestes signalés à part ; le service rouvre sans eux | les proposer à refaire ; retenir la marque ; faire la liste avant le rejeu |
| Le même ajout refait quand même, avec ou sans sa ligne, tant que la marque est là | refusé, aucune fiche ne naît | ne pas chercher la ligne ; créer une fiche neuve |
| Administratrice ajoutée et jamais effacée | à refaire, puis le service rouvre | tout signaler à part |

## Dixième amendement du 2026-12-27

Décidé **par délégation du PO**. L'ASBL confirme les durées (question 61). Il ajoute l'effacement des observations des occupants (G21, FR-021).

1. **Le texte s'efface avec la transmission du PV**, dans la même transaction. Sans PV transmis, l'étape que Sluis lance chaque jour l'efface quatre mois après
   l'assemblée ([architecture, § 9](../conception/architecture.md#effacer-les-observations-des-occupants)). Un litige n'y change rien.
2. **Le journal hors de la machine** porte une ligne « PV transmis » par assemblée, avec ou sans observation : l'assemblée et le moment. Elle suffit : les quatre
   mois se recalculent depuis la date de l'assemblée.
3. **Après une restauration**, ces lignes se rejouent, puis l'étape du jour passe. Ensuite seulement, la marque est retirée. Un texte effacé ne se lit donc plus.
4. **Limite** : une ligne pas encore sortie au moment de la panne est perdue, comme dans le second amendement.
5. **Les sauvegardes elles-mêmes** gardent le texte, chiffré, jusqu'à leur propre fin. Leur durée reste à fixer.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Assemblée du 12 mars 2027, PV transmis le 2 avril | le texte avant ; absent de la base après, dans la même transaction | l'effacer à l'étape du jour ; ne le cacher qu'à la lecture |
| La transmission du PV échoue en route | le texte est toujours là, le PV n'est pas transmis | effacer dans une transaction à part |
| PV jamais transmis, lu par qui tient la séance le 12 juillet, puis le 13 avant l'étape du jour | le texte ; puis absent | n'effacer qu'à l'étape, sans comparer à la lecture |
| PV transmis le 15 juillet | déjà effacé le 13 | attendre le PV |
| Litige en cours contre une décision de cette assemblée | les mêmes jours | retenir le texte |
| Sauvegarde du 1er avril, restaurée le 10 | effacé avant la réouverture | n'appliquer que les quatre mois ; retirer la marque avant le rejeu |
| Le même journal rejoué deux fois | le même état | échouer sur une ligne déjà passée |
| Assemblée sans observation, PV transmis | la même ligne au journal | n'écrire que s'il y avait un texte |
| Texte effacé, lecture au 12 mars ; PV remplacé ensuite | absent, sans le dire | garder un historique de la table |

## Onzième amendement du 2026-12-28

Décidé **par délégation du PO**. L'ASBL confirme les durées (questions 19 et 61). Il ajoute l'effacement des bulletins et de la trace de séance (G17).

1. **L'étape que Sluis lance chaque jour** les efface à leur terme, ACP par ACP, sous le verrou de l'ACP
   ([architecture, § 9](../conception/architecture.md#effacer-les-bulletins-et-la-trace-de-séance)). Deux gestes les effacent aussi, dans leur transaction : la
   transmission tardive du PV, et un litige remplacé qui ne les retient plus. La même étape efface les empreintes de demandes de plus de trente jours.
2. **Trois lignes de plus au journal**, l'assemblée et le moment : « votes notés effacés », « votes notés retenus », « votes notés plus retenus ». « PV transmis » sert
   aussi. Aucune ne dit quel litige, ni qui.
3. **Après une restauration**, ces lignes se rejouent avant l'étape du jour, donc avant la réouverture. Ce qui était effacé l'est de nouveau.
4. **Un litige que la sauvegarde ne connaît pas** : l'assemblée reste gardée deux mois après la réouverture, le temps de l'inscrire de nouveau. L'exploitant la lit dans
   sa liste et prévient le syndic. Ce délai est un choix, sans source.
5. **Limite** : une ligne pas encore sortie au moment de la panne est perdue, comme dans le second amendement.
6. **Les sauvegardes elles-mêmes** les gardent, chiffrés, jusqu'à leur propre fin. Leur durée reste à fixer.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Assemblée du 12 mars 2027, PV transmis le 2 avril : étape du 12 août, puis du 13 | gardés ; effacés | compter en jours ; effacer au dernier jour |
| Assemblée du 30 septembre 2027 | gardés jusqu'au 29 février 2028 compris | déborder sur mars |
| PV transmis le 8 octobre ; la transmission échoue en route | effacés avec elle ; rien d'effacé, PV pas transmis | deux transactions |
| Litige inscrit le 12 août, puis le 13, étape pas encore passée | retient ; ne retient pas | se fier à la présence des lignes |
| Litige inscrit pendant l'étape du jour | l'un attend l'autre, un seul des deux résultats | effacer hors du verrou |
| Jugement inscrit le 10 janvier 2028 ; recours le 10 février, puis le 11 | gardés jusqu'au 10 février ; retient ; sans effet | compter depuis le jour du jugement |
| Litige remplacé, terme passé, qui ne vise plus l'assemblée ; le geste échoue en route | effacés aussitôt ; rien ne change | attendre l'étape |
| Sauvegarde du 1er août, restaurée le 20, effacement du 13 au journal | effacés avant la réouverture | ne rejouer que les observations |
| Sauvegarde d'avant un litige, restaurée après le terme | gardés deux mois ; litige inscrit de nouveau : retient | effacer à la première étape |
| Le même journal rejoué deux fois | le même état | échouer sur une ligne déjà passée |
| Étape manquée deux jours | rien ne se lit après le terme ; effacés au passage suivant | ne traiter que le jour même |

Note du 2026-12-28 : le point 1 et la ligne « Litige remplacé, terme passé » de cette table sont périmés depuis le
[douzième amendement](#douzième-amendement-du-2026-12-28), point 1. Remplacer un litige n'efface rien : l'étape du jour le fait.

## Douzième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL (questions 19 et 61). Il corrige le onzième, points 1 à 3, et sa ligne de test « Litige remplacé, terme passé ».

1. **Remplacer un litige n'efface rien.** Un seul geste efface encore les votes notés dans sa transaction : la transmission tardive du PV. Le reste attend l'étape du jour.
2. **Litige en cours, remplacé, qui ne vise plus l'assemblée** : il compte, pour elle, comme fini ce jour-là. « Votes notés plus retenus » s'écrit, comme pour une fin.
3. **Litige déjà fini, puis remplacé** : aucune ligne ne s'écrit. La date de sa fin reste.
4. **Après une restauration**, la dernière des deux lignes « retenus » et « plus retenus » vaut, même contre l'état du litige dans la sauvegarde. Un acte refait garde
   la date de sa ligne.

**Tests à écrire** avec l'incrément. Assemblée du 12 mars 2027, PV transmis le 2 avril. Sauvegarde d'avant les lignes du journal.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Litige du 1er août, remplacé le 1er septembre, ne vise plus l'assemblée | rien d'effacé ce jour-là ; gardés jusqu'au 1er octobre compris, effacés le 2 | effacer dans la transaction |
| Le même, restauré le 10 septembre, litige encore en cours dans la sauvegarde ; remplacement refait le 12 | effacés le 2 octobre | croire la sauvegarde ; compter depuis le 12 |
| Remplacé de nouveau le 20 septembre, vise l'assemblée ; restauré le 25 | gardés ; la dernière ligne est « retenus » | s'arrêter à la première ligne « plus retenus » |
| Fin inscrite le 10 janvier 2028, litige remplacé le 20 ; restauré le 25 | gardés jusqu'au 10 février compris, effacés le 11 | écrire une ligne au remplacement |
| Deux litiges, un seul remplacé | gardés, aucune ligne | écrire une ligne par litige |

## Treizième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL (questions 19 et 61), d'après le modèle (G17). Il complète le douzième, points 2 à 4, pour cinq cas rares. La table
entière est dans l'[architecture, § 9](../conception/architecture.md#effacer-les-bulletins-et-la-trace-de-séance). Une ligne ne s'écrit que si les votes existent encore.

| Cas, pour une assemblée | Mois | Ligne au journal |
|---|---|---|
| 1. Fin ou jugement corrigé par un second, sur le même litige | depuis la première inscription | aucune |
| 1 bis. Fin annulée | le litige est de nouveau en cours | « retenus », si rien d'autre ne les retenait |
| 2. Litige déjà fini, remplacé, qui la vise pour la première fois | aucun : terme ordinaire | aucune |
| 3. Recours en cours qui cite seulement un litige, remplacé et qui ne la vise plus | depuis le remplacement | « plus retenus », même si le litige cité était fini, si rien d'autre ne les retient |
| 4. Jugement déposé après une fin sans jugement | depuis l'inscription du jugement | « plus retenus », une fois de plus, si rien ne les retient |
| 5. Recours en cours, litige cité remplacé, qui la vise pour la première fois | le recours les retient, à la date du remplacement | « retenus », si rien d'autre ne les retenait |

**Après une restauration**, la dernière ligne donne le bon jour dans les cinq cas. **Limite** : un jugement du cas 4 perdu avec la machine, puis refait, compte à sa
nouvelle inscription. Rien ne le distingue d'un jugement neuf : le mois peut être plus long, jamais plus court.

**Tests à écrire** avec l'incrément : deux neufs, deux complétés. Assemblée du 12 mars 2027, PV transmis le 2 avril.

| Test | Cas | Attendu | Défaut à remettre |
|---|---|---|---|
| `fin_corrigee_ne_prolonge_pas`, neuf | fin sans jugement du 10 janvier 2028, corrigée le 20 ; annulée le 20 ; jugement déposé le 5 février | gardés jusqu'au 10 février ; de nouveau retenus ; gardés jusqu'au 5 mars | compter depuis la correction ; tenir une annulation pour une correction ; compter le jugement depuis la fin |
| `recours_suit_le_litige_cite`, neuf | litige fini le 10 janvier 2028, recours du 1er février, litige remplacé le 20 février sans viser l'assemblée ; le même recours cite aussi la décision ; litige d'une autre assemblée, son recours en cours, remplacé le 1er août 2027 et vise celle-ci | gardés jusqu'au 20 mars ; retenus ; retenus depuis le 1er août | laisser le recours retenir ; ne regarder que le litige cité ; ne pas relire les recours |
| `litige_remplace_garde_sa_date`, complété | litige fini le 1er juillet 2027, remplacé le 20 juillet, vise l'assemblée pour la première fois | effacés le 13 août | lui ouvrir un mois ; le compter en cours |
| `votes_retenus_apres_restauration`, complété | chaque cas de la première table, sauvegarde d'avant ses lignes | le même dernier jour qu'avant la panne ; retenus, cas 1 bis et 5 : gardés deux mois, puis selon le litige inscrit de nouveau | écrire une ligne au cas 1 ; l'oublier au cas 3, 4 ou 5 ; s'arrêter à la première ligne |

## Quatorzième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL (questions 19 et 61), d'après le modèle (G17). Il complète la table du treizième. Une ligne ne s'écrit toujours que
si les votes existent encore.

| Cas, pour une assemblée | Mois | Ligne au journal |
|---|---|---|
| 6. Nouvelle fin après une fin annulée | depuis la nouvelle fin | « plus retenus », si rien d'autre ne les retient |
| 7. Jugement corrigé qui citait le mauvais litige, pour le litige cité à tort | le litige est de nouveau en cours | « retenus », si rien d'autre ne les retenait |
| 7 bis. Le même, pour le bon litige | depuis l'inscription du second jugement | « plus retenus », si rien d'autre ne les retient |

**Le cas 1 ne vaut que sur le même litige.** Un geste écrit une ligne au plus par assemblée : l'état se compare avant et après tout le geste. Quand le mauvais et le bon
litige visent la même assemblée, le premier la retient. La ligne est « retenus » si rien ne la retenait avant. Sinon il n'y en a aucune, et la dernière reste « retenus ».

**Tests à écrire** avec l'incrément : aucun neuf, deux complétés. Assemblée du 12 mars 2027, PV transmis le 2 avril.

| Test | Cas ajoutés | Attendu | Défaut à remettre |
|---|---|---|---|
| `fin_corrigee_ne_prolonge_pas` | fin du 10 janvier 2028, annulée le 20, nouvelle fin le 1er février | gardés jusqu'au 1er mars | compter depuis la fin annulée |
| `fin_corrigee_ne_prolonge_pas` | jugement du 10 janvier 2028 sur le litige A, corrigé le 20 : il visait le litige B, d'une autre assemblée | A : de nouveau retenus ; B : gardés jusqu'au 20 février | laisser A fini ; compter B depuis le premier jugement |
| `votes_retenus_apres_restauration` | cas 6, 7 et 7 bis, sauvegarde d'avant leurs lignes | cas 6 et 7 bis : le même dernier jour ; cas 7 : gardés deux mois, puis selon le litige inscrit de nouveau | oublier la ligne « retenus » ; oublier « plus retenus » |
| `votes_retenus_apres_restauration` | cas 7, A et B visent la même assemblée ; B était en cours, puis B était déjà fini | aucune ligne, la dernière est « retenus » ; une ligne « retenus » | écrire une ligne par litige, « plus retenus » en dernier |

## Quinzième amendement du 2026-12-28

**À signer par le PO.** Suite de ses décisions du 2026-12-28 (FR-004, FR-027). Forme décidée par délégation du PO.

1. **Deux lectures de plus au journal des gestes** : une lettre de démission ou un acte de décès à confirmer, et un jugement qui attend un accord. Mêmes champs qu'avant :
   le geste, les identifiants, le moment. Jamais le contenu, ni le motif.
2. **Un jugement qui attend n'écrit aucune ligne « plus retenus ».** Elle s'écrit à l'accord, et le mois compte depuis ce jour (G17).
3. **Après une restauration**, un accord perdu se redonne : la lecture tracée se rejoue avec le journal, et l'administratrice relit si le jugement a été inscrit de nouveau.
