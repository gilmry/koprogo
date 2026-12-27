# ADR 0071 : KoproGo livre une image, Sluis l'exploite

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  Les sept amendements, jusqu'au 2026-12-25, sont décidés par délégation. Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le huitième dit ce que le PO a retiré. Le neuvième, du même jour, est décidé par délégation.
  Le dixième aussi, le 2026-12-27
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

Décidé **par délégation du PO**. L'ASBL confirme les durées, un juriste les trois mois (question 61). Il ajoute l'effacement des observations des occupants (G21, FR-021).

1. **L'étape que Sluis lance chaque jour** pour les traces efface aussi ces textes, à leur jour ([architecture, § 9](../conception/architecture.md#effacer-les-observations-des-occupants)).
2. **Le journal hors de la machine** porte une ligne par assemblée arrivée à ce jour, avec ou sans observation : l'assemblée et le moment.
3. **Après une restauration**, ces lignes se rejouent, puis l'étape du jour passe. Ensuite seulement, la marque est retirée. Un texte effacé ne se lit donc plus.
4. **Le jour vient de la plus tardive des échéances** : quatre mois après l'assemblée ; trois mois après le dépôt de l'acte de fin en vigueur, pour chaque litige qui
   attaque une de ses décisions. Un litige en cours, ou remis en cours, retient le texte, sauf s'il est déjà effacé.
5. **Le journal porte aussi** l'inscription d'un tel litige, le dépôt de sa fin ou de son jugement, l'annulation et la correction : les identifiants de l'assemblée, du litige et
   de l'acte, la sorte de ligne et le moment. Ni partie, ni objet, ni pièce, ni jour de l'acte.
6. **Au rejeu, ces lignes refont l'échéance**, même quand l'acte manque dans la base. Cet acte est signalé à l'exploitant, à part, pour que le syndic l'inscrive de nouveau. Il
   reprend alors sa ligne, et le premier dépôt compte. Tant qu'il manque, l'étape du jour le redit.
7. **Limite** : une ligne pas encore sortie au moment de la panne est perdue, comme dans le second amendement. La commande demande donc, après toute restauration, que le syndic relise ses litiges.
8. **Les sauvegardes elles-mêmes** gardent le texte, chiffré, jusqu'à leur propre fin. Leur durée reste à fixer.

| Sauvegarde d'avant l'appel : comment retenir le texte ? | Pour | Contre |
|---|---|---|
| Garder tous les textes jusqu'à la relecture du syndic | rien ne s'efface à tort | des textes dont le délai est passé restent, sans limite |
| Recréer le litige | la base est complète | le journal devrait porter les parties et l'objet |
| **Rejouer des identifiants et des moments (retenu)** | le bon délai, sans contenu au journal | le syndic inscrit l'acte de nouveau |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Assemblée du 12 mars 2027, lue par qui tient la séance le 12 juillet, puis le 13 avant l'étape du jour | le texte ; puis absent | n'effacer qu'à l'étape, sans comparer à la lecture |
| Litige en cours qui attaque une décision de cette assemblée, puis jugement déposé le 15 novembre 2027 | gardé le 13 juillet ; gardé le 15 février 2028 ; effacé le 16 | ne pas lire `decision_attaquee` ; effacer à l'étape qui suit le jugement |
| À la place du jugement, désistement du 3 novembre déposé le 15 | les mêmes jours | compter depuis le jour du désistement |
| Jugement déposé le 1er avril, puis le 1er juin 2027 : un test chacun | dernier jour le 12 juillet ; le 1er septembre | oublier les quatre mois ; prendre la première échéance |
| Appel inscrit le 10 janvier 2028, son jugement déposé le 2 octobre | gardé le 2 janvier 2029 ; effacé le 3 | ne regarder que le premier litige |
| Appel inscrit le 15, puis le 16 février 2028, avant l'étape du jour : un test chacun | retenu ; puis effacé quand même | ne comparer qu'à l'étape |
| Fin corrigée le 1er décembre 2027 ; fin annulée avant, puis après l'effacement | dernier jour le 1er mars 2028 ; retenu ; ne revient pas | garder le premier dépôt ; ne pas retenir un litige remis en cours |
| Jugement déposé le 30 novembre 2027 | dernier jour le 29 février 2028 | déborder sur mars |
| Litige contre une décision d'une autre assemblée | effacé le 13 juillet | retenir pour tout litige de l'ACP |
| Sauvegarde d'avant l'effacement, restaurée après | effacé avant la réouverture | n'appliquer que la date ; retirer la marque avant l'étape |
| Sauvegarde d'avant l'appel, restaurée après le premier délai | texte gardé, appel signalé pour le syndic ; inscrit de nouveau, il reprend sa ligne | n'écrire au journal que l'effacement ; ajouter une seconde ligne qui retient toujours |
| Sauvegarde d'avant la fin, puis d'avant sa correction, puis d'avant son annulation | délai du premier dépôt ; de la correction ; retenu ; l'acte manquant est signalé chaque fois | repartir du nouveau dépôt ; suivre la base seule |
| Acte manquant, jamais inscrit de nouveau | redit chaque jour, par ses identifiants, sans nom ni objet | ne le dire qu'une fois |
| Le même journal rejoué deux fois | les mêmes échéances | ajouter les lignes sans les comparer |
| Assemblée sans observation arrivée à ce jour | la même ligne au journal | n'écrire que s'il y avait un texte |
| Texte effacé, lecture au 12 mars | absent, sans le dire | garder un historique de la table |
