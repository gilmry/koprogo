# Validation croisée de la 0.1.0

- **Date** : 2026-12-26, sur le commit `9fe26224`. Validation complète
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **PASS**. Aucune réfutation ouverte. Ce n'est pas l'accord du PO
- **Score de traçabilité** : 98 sur 100. Le seuil est 80
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92), sur `5b1d113c` (96, rapport au commit `b4561dfa`)
  et sur `b5d5b400` (97, rapport au commit `fa0bd361`). Celui-ci les remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Oui, d'après cette lecture.** Mais aucun code ne commence avant l'accord du PO :
beaucoup de règles sont décidées par délégation, et le PO ne les a pas validées une à une.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | exigences toutes citées ; l'en-tête de l'architecture ne dit pas ce que son acceptation couvre (remarque 1) | 24 |
| PRD vers stories | aucune exigence FR ou SEC sans story, aucune inconnue | 25 |
| Quatre classes de tests | présentes dans les 120 stories, avec un défaut à remettre ; leur contenu n'est jugé que par lecture | 24 |

Les citations sont comptées par script. Les points retirés sont un jugement, pas une mesure.

## Réfutations

Aucune.

R7, la correction des premiers titulaires d'un lot, est fermée. La règle est la même dans le modèle (C8), le PRD (FR-013,
FR-016), la matrice, l'architecture, l'ADR 0070, le contrat et les stories. La reprise est exigée avant une clôture ou un
transfert, même à zéro : la première reprise ne peut plus devenir impossible. R1 à R6 restent fermées.

Les remarques d'avant sur l'acte daté du jour de la reprise, le transfert antérieur à la détention en cours, la note de crédit
sur un exercice clos, les lots d'une division et la story 1.16 sont fermées.

## Remarques

Aucune ne bloque. Ordre conseillé : de haut en bas.

| | Où | Constat | Persona |
|---|---|---|---|
| 1 | `architecture.md`, ligne 3 | Acceptée par le PO le 2026-12-24. Beaucoup de sections ont changé depuis, par délégation : l'accord ne les couvre pas. Même chose pour les amendements des ADR | Architecte |
| 2 | `maquette/v2/source/lot1.js`, ligne 248 | L'écran du dépannage dit « Vous pouvez tout lire, sauf les votes ». La matrice, ligne 239, ferme aussi la pièce d'un remboursement. Le texte promet trop, le droit est juste ailleurs | Chercheur UX |
| 3 | `matrice-des-roles.md`, lignes 6 à 8 | L'en-tête annonce quatre précisions de lectures. La table en porte cinq : le PO pourrait en manquer une | Product Manager |
| 4 | `PROJET.md`, lignes 14, 43, 48, 70 et 72 ; `ROADMAP.md`, lignes 16 à 20 | La maquette y est encore à ajuster et la validation à refaire. Les deux sont faites | agent qui conduit la phase A |
| 5 | `securite.md`, lignes 19 et 20, et ligne 764 | L'historique parle de treize gestes sensibles et d'une table à recompter. Le titre dit trois questions, il y en a quatre | Architecte sécurité |
| 6 | `stories/README.md`, ligne 3 ; `stories/4-assemblee.md`, ligne 285 | Commit de départ dépassé. Virgule manquante dans un refus de 4.10 | Scrum Master |

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète en citations, dans les deux sens |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, douze parcours |
| 7. TDD et 7 bis | Quatre classes par story, un défaut à remettre partout |
| 7 ter. Contrat | 80 routes. Chacune a sa story. Chaque corps et chaque réponse a un exemple |
| 7 quater. Données et flux | Présents dans la sécurité. Rien d'éprouvé, faute de code |
| 8. Readiness | 120 stories dans l'ordre, sans doublon. Aucune ne dépend d'une plus tardive ; les renvois vers l'avant sont des notes |
| 9. Agent IA Ready | Oui. Tailles : 4 S, 67 M, 49 L. Les L sont à surveiller |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `9fe26224` : code 0. Secrets, conception (257 tests, puis le contrôle) et maquette (13 tests, puis la
  couverture) sont verts.
- Lu en entier : modèle, brief, PRD, matrice, architecture, sécurité, ADR 0062 à 0071, 120 stories, parcours, `PROJET.md`,
  `ROADMAP.md`, descriptions du contrat, textes d'écran de la maquette.
- Comptés par script : routes et stories dans les deux sens, exigences, ordre, tailles, exemples cités.
- Montants du PRD refaits à la main.

## Non vérifié

- La loi n'a pas été relue à la source, seulement contre le registre des normes. Les questions au juriste et au comptable
  restent ouvertes. Elles ne comptent pas comme défaut quand le document tranche en attendant.
- La maquette n'a pas été rejouée dans un navigateur : le gate lit une trace. Les textes des scènes et des films n'ont pas été
  relus un à un.
- Aucun défaut n'a été remis dans une copie cette fois. Le gate ne juge ni la prose, ni les droits, ni le contenu d'un test.
- Rien n'est éprouvé en marche : verrou, concurrence, délais, performance, restauration, courriels. Il n'y a pas de code.
- Kongruenz et Sluis n'ont pas été relus.

## Ce que le PO relit avant tout code

1. Les [vingt lectures](matrice-des-roles.md#lectures-à-relire-par-le-po) et les cinq précisions qui les suivent.
2. Qui prépare ou constate ne confirme pas, et le délai de quinze jours (T10, B2, C8). Une ACP a donc souvent besoin de deux
   personnes administratrices.
3. L'argent : reprise exigée même à zéro, exercice clos jamais rouvert, partage à la vente, avoir remboursé (C8, C13, C19). Avec
   un comptable.
4. La commande du serveur : ce qu'elle peut retirer, corriger ou fermer, et ses traces (S5).
5. L'assemblée sans syndic : qui convoque, et l'adresse postale qu'iel lit (M7, M21). Avec un juriste.
6. L'architecture et les amendements des ADR faits après le 2026-12-24.

## Recommandations

1. Corriger les remarques 1 à 3 avant la relecture du PO : elles touchent ce qu'iel va lire.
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
