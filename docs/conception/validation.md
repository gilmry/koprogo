# Validation croisée de la 0.1.0

- **Date** : 2026-12-26, sur le commit `6c0693bb`. Validation relancée à la demande du PO, après la correction des six remarques
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **PASS**. Aucune réfutation ouverte. Ce n'est pas l'accord du PO
- **Score de traçabilité** : 97 sur 100. Le seuil est 80
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92), sur `5b1d113c` (96, rapport au commit `b4561dfa`)
  et sur `b5d5b400` (97, rapport au commit `fa0bd361`), PASS sur `9fe26224` (98, rapport au commit `a3f2d596`). Celui-ci les
  remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Oui, d'après cette lecture.** Mais aucun code ne commence avant l'accord du PO :
beaucoup de règles sont décidées par délégation, et le PO ne les a pas validées une à une.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | les 28 SEC y sont ; 9 FR sur 39 n'y sont pas citées (remarque 2) | 23 |
| PRD vers stories | aucune des 39 FR et des 28 SEC sans story, aucune inconnue | 25 |
| Quatre classes de tests | présentes dans les 120 stories, avec un défaut à remettre ; leur contenu n'est jugé que par lecture | 24 |

Le score perd un point sans que la conception ait reculé : le rapport d'avant disait à tort que l'architecture citait toutes les
exigences. Les points retirés sont un jugement, pas une mesure.

## Réfutations

Aucune. R1 à R7 restent fermées : aucune règle, aucun droit, aucune route n'a changé depuis `9fe26224`. Le diff le montre.

## Les six remarques d'avant

| | Sort | Vérifié |
|---|---|---|
| 1. Ce que l'accord couvre | fermée | sections de `architecture.md` comparées par script de `e2252b45` à `9fe26224` : la table est exacte. En-têtes des sept ADR comparés à leurs amendements, et à `PROJET.md` |
| 2. Écran du dépannage | fermée | les deux limites de la matrice y sont |
| 3. Cinq précisions | fermée | l'en-tête et la table en comptent cinq |
| 4. `PROJET.md` et `ROADMAP.md` | fermée sur la maquette et la validation | un manque du même genre reste : remarque 1 |
| 5. `securite.md` | fermée | quatorze gestes, quatre questions ; les 28 lignes de la table égales aux stories, par script |
| 6. Stories | fermée | la phrase de 4.10 est juste. Le commit cité a de nouveau un pas de retard : remarque 6 |

Rien de décidé par délégation n'est dit « validé par le PO » dans les textes corrigés. Ce qui est dit « accepté » est inscrit
dans `PROJET.md`.

## Trois écarts signalés par le Chercheur UX

| Écart | Jugement |
|---|---|
| « Dû par les lots, avoirs déduits » absent de `ma-part` | remarque 3. La story 5.7 dit où l'afficher, le contrat dit comment le calculer : on peut coder juste |
| Deux annonces absentes de la maquette | rien. Le modèle donne leur texte, et le contrat leur nature |
| Demande de liste du notaire, lue par le syndic | rien. « Cette demande sera inscrite » est vrai, et la phrase imposée s'adresse à qui demande |

## Remarques

Aucune ne bloque. La première est à corriger avant la relecture du PO.

| | Où | Constat | Persona |
|---|---|---|---|
| 1 | `PROJET.md`, lignes 56 et 58, et « En attente » ; `ROADMAP.md`, ligne 11 | Le modèle et le PRD y sont « complétés après D1 à D14 », ou « validés ». Leurs propres en-têtes disent plus : beaucoup de règles ajoutées par délégation. La liste d'attente du PO nomme l'architecture et les ADR, pas le modèle, le PRD, ni le contrat | agent qui conduit la phase A |
| 2 | `architecture.md` | FR-001, 009, 010, 015, 016, 022, 026, 027 et 030 n'y sont pas citées. Leurs routes et leurs modules y sont : rien ne manque pour coder, mais le lien ne se suit pas | Architecte |
| 3 | `maquette/v2`, `ma-part` | Le total de la story 5.7 manque. Le contrôle de couverture affiche pourtant 917 sur 917 : il ne lit pas la ligne « Écran » des stories | Chercheur UX |
| 4 | modèle B9, ligne 452 ; `lot2.js`, ligne 63 | Avant le geste, l'écran dit « Votre demande est inscrite ». Elle ne l'est pas encore. « Sera inscrite » était plus juste | Analyste, puis Chercheur UX |
| 5 | `lot4.js`, ligne 306 | « Dès qu'une vente est confirmée » : le PRD dit un transfert, donc aussi une succession | Chercheur UX |
| 6 | `stories/README.md`, ligne 4 | Il cite `d1452b67`. Le contrat a changé ensuite d'une phrase, dans `027b9257` | Scrum Master |
| 7 | `harness/conception/verifier.py`, contrôle de la matrice | Il compare les droits d'écrire à une liste décidée, pas les droits de lire. Une lecture ajoutée dans la matrice peut passer | Architecte |

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète du PRD aux stories et au contrat, dans les deux sens. Incomplète dans l'architecture (remarque 2) |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, douze parcours |
| 7. TDD et 7 bis | Quatre classes par story, un défaut à remettre partout |
| 7 ter. Contrat | 80 routes. Chacune a sa story, aucune story n'en appelle une autre |
| 7 quater. Données et flux | Présents dans la sécurité. Rien d'éprouvé, faute de code |
| 8. Readiness | 120 stories dans l'ordre, sans doublon. Aucune n'attend une plus tardive |
| 9. Agent IA Ready | Oui. Tailles : 4 S, 67 M, 49 L. Les L sont à surveiller |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `6c0693bb` : code 0. Secrets, conception et maquette sont verts.
- Lu : tout le diff depuis `9fe26224`, hors trace générée.
- Refait par script, sur l'ensemble : routes et stories dans les deux sens, exigences, ordre, tailles, classes, articles de loi et
  numéros de règle cités, table des exigences de sécurité, phrases entre guillemets de cinq mots ou plus du modèle et du PRD
  cherchées dans le contrat et la maquette. Onze sont absentes, lues une à une : seules celles des trois écarts comptent.
- Dix défauts remis un par un dans une copie, supprimée depuis, témoin vert avant et après. Quatre refusés, six acceptés : quatre de prose
  ou de statut, une précision retirée de sa table, une lecture ouverte en plus (remarque 7).

## Non vérifié

- Les documents inchangés depuis `9fe26224` n'ont pas été relus en entier cette fois. Ils l'avaient été pour le rapport d'avant.
- La loi n'a pas été relue à la source, seulement contre le registre des normes. Les questions au juriste et au comptable
  restent ouvertes.
- La maquette n'a pas été rejouée dans un navigateur : le gate lit une trace. Les textes des scènes et des films n'ont pas été
  relus un à un. La vitrine en ligne garde les anciens textes.
- Les accords du PO sont vérifiés contre `PROJET.md` et l'historique git. Aucune question ne lui a été posée à nouveau.
- Rien n'est éprouvé en marche : verrou, concurrence, délais, performance, restauration, courriels. Il n'y a pas de code.
- Kongruenz et Sluis n'ont pas été relus.

## Ce que le PO relit avant tout code

1. Les [vingt lectures](matrice-des-roles.md#lectures-à-relire-par-le-po) et les
   [cinq précisions](matrice-des-roles.md#précisions-de-lectures-à-relire-par-le-po).
2. Le modèle et le PRD, pour ce qui est marqué « décidé par délégation du PO » : ces règles commandent tout le reste.
3. Qui prépare ou constate ne confirme pas, et le délai de quinze jours (T10, B2, C8). Une ACP a donc souvent besoin de deux
   personnes administratrices.
4. L'argent : reprise exigée même à zéro, exercice clos jamais rouvert, partage à la vente, avoir remboursé (C8, C13, C19). Avec
   un comptable.
5. La commande du serveur : ce qu'elle peut retirer, corriger ou fermer, et ses traces (S5).
6. L'assemblée sans syndic : qui convoque, et l'adresse postale que cette personne lit (M7, M21). Avec un juriste.
7. L'architecture, [section par section](architecture.md#ce-que-laccord-du-po-couvre), les amendements des ADR, et la sécurité, que
   le PO n'a pas signée.

## Recommandations

1. Corriger la remarque 1 avant la relecture du PO : elle touche la liste de ce qui l'attend.
2. Faire relire la liste ci-dessus. Un « non » rouvre les documents cités et cette validation.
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
