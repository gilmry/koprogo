# Validation croisée de la 0.1.0

- **Date** : 2026-12-26, sur le commit `acbe7fef`. Validation complète, après les réponses du PO du même jour
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **PASS**. Aucune réfutation ouverte. Ce n'est pas l'accord du PO
- **Score de traçabilité** : 99 sur 100. Le seuil est 80
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92), sur `5b1d113c` (96, rapport au commit `b4561dfa`)
  et sur `b5d5b400` (97, rapport au commit `fa0bd361`), PASS sur `9fe26224` (98, rapport au commit `a3f2d596`) et sur `6c0693bb`
  (97, rapport au commit `4ca04c90`). Celui-ci les remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Oui, d'après cette lecture**, avec un ordre à préciser avant la story 5.6
(remarque 1). Mais aucun code ne commence avant l'accord écrit du PO. Il accepte les choix faits par délégation comme base de
travail, sans les avoir validés un à un.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | les 39 FR et les 28 SEC y sont citées | 25 |
| PRD vers stories | aucune des 39 FR et des 28 SEC sans story, aucune inconnue | 25 |
| Quatre classes de tests | présentes dans les 120 stories, avec un défaut à remettre ; leur contenu n'est jugé que par lecture | 24 |

Les points retirés sont un jugement, pas une mesure. Le score mesure des liens, pas la justesse des règles.

## Réfutations

Aucune. R1 à R7 restent fermées.

## Les sept remarques d'avant

| | Sort | Vérifié |
|---|---|---|
| 1. Statuts de `PROJET.md` et `ROADMAP.md` | fermée | modèle, PRD, architecture et ADR y sont dits acceptés comme base de travail, par délégation |
| 2. Exigences dans l'architecture | fermée | 39 FR sur 39, par script |
| 3. Total de la story 5.7 dans `ma-part` | fermée | affiché sur les deux scènes ouvertes |
| 4. « Votre demande sera inscrite » | fermée | modèle B9 et écran ouvert |
| 5. « Transfert », pas « vente » | fermée | trois endroits de `lot4.js` |
| 6. Commit cité par les stories | fermée | `41b86be7` contient le dernier changement du contrat, `6b1fdbf1` |
| 7. Droits de lire dans le gate | fermée | une lecture ouverte en plus dans une copie : le gate la refuse |

## Ce qui a changé depuis

| Règle | Jugement |
|---|---|
| Délai de quinze jours d'un nouveau syndic, supprimé | plus aucun effet. Il ne reste que dans l'historique des ADR 0068 et 0071, où il est dit annulé. Les quinze jours de la loi sont intacts (G1, G6, C7) |
| Fin d'une désignation de mandataire (B3) | juste sur les cas déroulés : départ du mandataire, d'un autre indivisaire, de tous ; titulaire seul ; mandataire jamais titulaire ; rachat ; correction |
| Effacement (A5), titres à venir, représentant d'une société (T8), mandat échu (M2) | mêmes causes de refus dans le modèle, le PRD, le contrat et les stories |
| Titre pour soi (S3) | refusé à l'inscription et à la confirmation, partout |
| Ordre des verrous | le même partout : les fiches, puis les ACP |
| Recherche dans toutes les ACP | une ACP muette fait refuser le geste, partout |
| Story 6.22 retirée | aucune preuve perdue : elles sont en 6.10 et 6.20. Le numéro n'est pas réutilisé |
| Story 6.30 ajoutée | suffisante, avec 6.14, 6.20 et 6.21 pour les corrections. Elle vient après tout ce qu'elle attend |
| Statuts | « gardé par le PO » et « accepté comme base de travail » conformes à `PROJET.md` |

## Remarques

Aucune ne bloque l'accord du PO.

| | Où | Constat | Persona |
|---|---|---|---|
| 1 | modèle C5, ligne 652 ; `architecture.md`, ligne 156 | « Premier titulaire inscrit » : aucun texte ne dit l'ordre entre deux personnes inscrites le même jour, ni si une personne restée titulaire garde son rang. L'exemple du PRD donne Marc, resté, avant Lin. La maquette affiche Lin avant Marc. Cela change à qui l'appel s'adresse, pas qui doit la somme. À écrire avant la story 5.6 | Analyste, puis Architecte |
| 2 | `maquette/v2/vitrine.py`, ligne 140 | La page dit les règles « à relire par le PO ». Il les a acceptées comme base de travail. À corriger avant une mise en ligne | Chercheur UX |
| 3 | `PROJET.md` et `ROADMAP.md`, ligne 17 et « Reste, dans l'ordre » | La maquette y est encore à ajuster. Elle l'est | agent qui conduit la phase A |
| 4 | `PROJET.md`, ligne 135, face au modèle, au PRD et aux ADR | Quatre choix par délégation sont venus après l'acceptation du PO. Seul `PROJET.md` le dit | agent qui conduit la phase A |
| 5 | ADR 0065, une dizaine d'endroits entre les lignes 124 et 298 | « À relire par le PO » pour des lectures qu'il a gardées | Architecte |
| 6 | ADR 0065, ligne 330 | « Aucune règle et aucun droit ne s'ajoute », alors que l'amendement précise ce qui retient l'effacement | Architecte |
| 7 | modèle, lignes 326 et 331 ; PRD, lignes 2160 et 2165 ; `architecture.md`, ligne 428 | « Une fois un autre mandataire désigné » : dire que c'est au jour où sa désignation prend effet. « Laquelle des deux causes » suit une liste plus longue | Analyste, Product Manager, Architecte |
| 8 | `architecture.md`, ligne 406 | « La liste ne peut que raccourcir » : pas pour un mandat échu, si le titre du successeur est clos entre-temps | Architecte |
| 9 | story 3.7, `@security`, et story 1.6 | 3.7 parle d'un appel et d'un vote, qui viennent aux incréments 2 et 3 : dire quand le test se rejoue. 1.6 demande un titre clos et un courriel retiré, à préparer en données d'essai | Scrum Master |
| 10 | `maquette/README.md`, ligne 53 | « La conception du 25 décembre » : c'est celle du 26 | Chercheur UX |

À traiter après :

- `couverture.py` ne lit pas les états demandés par la ligne « Écran » des stories. La liste tenue à la main, `attendus.json`,
  les remplace. Le refus d'un constat par un syndic au mandat échu peut quitter la trace sans que le gate le voie.
- Une désignation qui finit ne crée pas d'annonce : les titulaires l'apprennent sur l'écran des lots.
- 54 stories sont de taille L, contre 49 avant.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables, un ordre à préciser (remarque 1) |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète, du PRD à l'architecture, aux stories et au contrat |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, douze parcours |
| 7. TDD et 7 bis | Quatre classes par story, un défaut à remettre partout |
| 7 ter. Contrat | 80 routes. Chacune a sa story, aucune story n'en appelle une autre |
| 7 quater. Données et flux | Présents dans la sécurité. Rien d'éprouvé, faute de code |
| 8. Readiness | 120 stories dans l'ordre, sans doublon. Aucune n'attend une plus tardive |
| 9. Agent IA Ready | Oui. Tailles : 4 S, 62 M, 54 L. Les L sont à surveiller |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `acbe7fef` : code 0, dernière ligne « tous les gates : vert ».
- Lu : tout le diff depuis `6c0693bb`, hors trace générée.
- Refait par script, sur l'ensemble : routes et stories dans les deux sens, exigences, ordre, tailles, classes, table des
  exigences de sécurité.
- Maquette v2 construite, onze captures prises dans un navigateur, neuf regardées : lots, vente, titres, effacement,
  `ma-part`. Textes conformes, et les soldes affichés se recalculent.
- Treize défauts remis un par un dans une copie, supprimée depuis, témoin vert avant et après. Huit refusés : un droit de lire, un droit
  d'écrire, une raison de refus, une classe de tests, un défaut à remettre, une exigence, un ordre, une scène changée sans être
  rejouée. Cinq acceptés : deux de prose ou de statut, une exigence retirée de l'architecture, une route retirée d'une story
  quand une autre la porte, une scène retirée de la trace.

## Non vérifié

- Les documents inchangés depuis `6c0693bb` n'ont pas été relus en entier cette fois.
- La loi n'a pas été relue à la source, seulement contre le registre des normes. Les questions au juriste et au comptable
  restent ouvertes.
- Les autres scènes de la maquette et les films n'ont pas été ouverts. La vitrine en ligne non plus.
- Les réponses du PO sont vérifiées contre `PROJET.md` et l'historique git. Aucune question ne lui a été posée à nouveau.
- Rien n'est éprouvé en marche : verrou, concurrence, délais, performance, restauration, courriels. Il n'y a pas de code.
- Kongruenz et Sluis n'ont pas été relus.

## Ce que le PO relit avant tout code

Déjà répondu le 2026-12-26, donc sorti de cette liste : les vingt lectures, les cinq précisions, qui prépare ne confirme pas
(T10), l'exercice clos, l'avoir remboursé, la commande du serveur (S5), et le délai d'un nouveau syndic, supprimé.

1. Les quatre choix venus après sa réponse, dans [`PROJET.md`](../../PROJET.md) : mandataire d'un lot (B3), représentant d'une
   société (T8), mandat échu sans successeur (M2), titre pour soi (S3).
2. L'effet de deux de ces règles : une ACP a souvent besoin de deux personnes administratrices (T10, S3), et un lot partagé peut
   perdre son vote jusqu'à une nouvelle désignation (B3).
3. L'accord écrit pour passer au code. Il est séparé de l'acceptation comme base de travail.

Avant toute donnée réelle, un juriste et un comptable relisent les points que `PROJET.md` leur confie.

## Recommandations

1. Corriger les remarques 1 à 4 avant l'accord du PO : une touche une règle, trois touchent ce qu'il lit.
2. Un « non » du PO rouvre les documents cités et cette validation.
3. Commencer le code par le lot 0, dans l'ordre des stories, après l'accord écrit du PO.

## Décisions du PO, D1 à D14

Reprises du premier rapport, car d'autres documents y renvoient. Le PO a suivi toutes ces recommandations le
2026-12-24.

| | Question | Recommandation suivie |
|---|---|---|
| D1 | Qui inscrit un fournisseur, un délégué, un acheteur ? | Fournisseur : écrit par qui encode, sans compte. Toute personne qui aura un accès : l'administratrice. Mandataire d'un vote : son nom suffit |
| D2 | Qui dépose une pièce, en plus de la matrice ? | Un copropriétaire, pour son accord au courriel. La personne qui tient une séance, pour les procurations et le PV de cette séance |
| D3 | Sans syndic, qui écrit l'ordre du jour ? | La personne qui convoque, avec un seul point : nommer un syndic. Après une requête restée sans suite, les points de cette requête |
| D4 | À la vente, qui change le titulaire du lot ? | Le syndic constate l'acte, avec sa pièce. L'administratrice confirme le nouveau titulaire. Le contenu du dossier est à relire par un juriste |
| D5 | Qui reprend une ACP dont le mandat est échu ? | Le syndic échu peut. Sans syndic, l'ACP en nomme d'abord un, qui fait la reprise. L'administratrice ne voit donc jamais les comptes |
| D6 | Quelle égalité pour les soldes de départ ? | Trésorerie + ce qu'on doit à l'ACP = roulement + réserve + ce que l'ACP doit. À confirmer par un comptable |
| D7 | Que lit l'administratrice pour confirmer un syndic élu ? | Le PV signé qui le nomme, et lui seul |
| D8 | Le seuil de mise en concurrence | Il cite la décision qui le fixe |
| D9 | Un membre du conseil en procès contre l'ACP | Il ne lit pas la correspondance avec l'avocat de l'ACP |
| D10 | Mandat échu et nouvelle facture urgente | Le syndic l'encode, la valide et la paie, avec un motif visible de tous |
| D11 | Retardataire, ou erreur pendant la séance | L'arrivée se note comme un départ. Une erreur se corrige avant le PV signé, et la trace reste |
| D12 | Copropriétaire sans courriel | Il est inscrit sans compte et reçoit tout sur papier |
| D13 | Qui inscrit un jugement ? | Le syndic ou l'administratrice, sur pièce. Un syndic ne bloque pas celui qui l'écarte |
| D14 | Un seul devis au-dessus du seuil | Accepté avec un motif obligatoire et visible de tous. Le PRD dit aujourd'hui « refusé » |
