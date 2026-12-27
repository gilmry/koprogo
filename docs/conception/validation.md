# Validation croisée de la 0.1.0

- **Date** : 2026-12-26, sur le commit `fd08707e`. Relecture ciblée de R8 et de tout ce qui a changé depuis `6d267a14`
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **PASS**. Aucune réfutation ouverte. Ce n'est pas l'accord du PO
- **Score de traçabilité** : 98 sur 100. Le seuil est 80, avec aucune réfutation
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92), sur `5b1d113c` (96, rapport au commit `b4561dfa`)
  et sur `b5d5b400` (97, rapport au commit `fa0bd361`), PASS sur `9fe26224` (98, rapport au commit `a3f2d596`), sur `6c0693bb`
  (97, rapport au commit `4ca04c90`) et sur `acbe7fef` (99, rapport au commit `607f8bbc`), CONCERNS sur `6d267a14` (96, rapport
  au commit `d4aa8e77`). Celui-ci les remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Oui, avec deux précisions à écrire avant les stories concernées** (remarques 1
et 2). Aucun code ne commence avant l'accord écrit du PO.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | les 39 FR et les 28 SEC y sont citées. Le début d'un accès n'est pas défini (remarque 1) | 24 |
| PRD vers stories | aucune des 39 FR et des 28 SEC sans story, aucune inconnue | 25 |
| Quatre classes de tests | présentes dans les 132 stories, avec un défaut à remettre. Un refus testé en 4.9 n'est pas écrit au PRD (remarque 2) | 24 |

Les points retirés sont un jugement, pas une mesure. Le score mesure des liens, pas la justesse des règles.

## Réfutations

Aucune. R1 à R7 restent fermées.

| | Sort |
|---|---|
| R8 | fermée. L'architecture (§ 4 et 9 bis), l'ADR 0065, la sécurité (§ 5) et les stories 1.18 et 2.6 suivent FR-050 et S5, qui n'ont pas changé : la liste porte sur toutes les ACP où la personne a agi sous cet accès, titre clos ou non |

## Les six remarques d'avant

| | Sort |
|---|---|
| 1. Statut de la maquette | fermée |
| 2. Cinq choix en attente | fermée : l'effacement définitif (A5) a sa ligne dans `PROJET.md` |
| 3. Mandataire et convocation | fermée : la raison est dans l'architecture, l'ADR 0069 et les stories 2.5 et 4.4 |
| 4. Gestes de l'assemblée | fermée : sous le verrou de l'ACP, avec leurs tests en 4.4, 4.6 et 4.9 |
| 5. « Inscrire un paiement » | fermée : l'architecture dit ce que ces mots couvrent |
| 6. Lien de vente dont l'auteur est effacé | fermée : le lien vit jusqu'à sa fin ou son retrait, prouvé en 6.5 |

## Ce qui a changé depuis

| Sujet | Jugement |
|---|---|
| Une ligne de verrou par route qui écrit | chaque « non » et sa raison repris un à un, contre le modèle, la matrice, le PRD et le contrat. Aucune raison fausse trouvée |
| Clore un titre | la fiche de qui agit, puis l'ACP, session relue. Prouvé en 1.24, 1.29, 6.1 et 6.3. Aucun blocage croisé trouvé |
| Rembourser un avoir | la fiche de la personne remboursée, puis l'ACP. Prouvé en 5.14, par virement et en espèces, dans les deux ordres |
| Présence ou vote corrigé après la rédaction du PV | la signature est refusée, 409 `etat_change`. Cela découle de G17 et de FR-024, sans droit neuf. Mais aucun des deux ne le dit (remarque 2) |
| Contrôle « verrous » du gate | il voit une route ou une raison absente, une ligne double, une route inconnue, une fiche qui manque. Il ne voit pas une raison fausse, et l'ADR 0069 le dit |
| Statuts | les choix neufs sont dits par délégation. Aucun n'est dit validé par le PO. Cinq choix attendent sa réponse |

## Remarques

Aucune ne bloque l'accord du PO.

| | Où | Constat | Persona |
|---|---|---|---|
| 1 | `architecture.md`, § 4 et 9 bis ; story 1.18 | La liste part de « l'ouverture de cet accès ». Définir ce moment, dire où il se garde, et quels gestes ne le changent pas. À écrire avant la story 1.18 | Architecte, puis Scrum Master |
| 2 | FR-024 et G17 | Écrire qu'un PV rédigé avant une correction se rédige et se signe de nouveau. Que faire si des signataires sont partis est à confirmer par un juriste. À écrire avant la story 4.9 | Product Manager, avec l'expert du domaine |
| 3 | `PROJET.md`, `ROADMAP.md` et `stories/README.md` | Ils donnent encore le verdict d'avant, et R8 à corriger | agent qui conduit la phase A |

À traiter après :

- Le contrôle « verrous » accepte « oui, » suivi de n'importe quoi. Une raison se relit à chaque changement de la table.
- Le gate ne compare ni les tailles ni le total écrits dans le `README.md` des stories, ni la liste des gestes de la 1.29, et ne
  voit pas un défaut à remettre retiré d'une story qui en garde d'autres.
- `navigation.js` ne lit pas comme une page fermée un refus qui porte l'état `effacement_peut_etre_fait`. Ce script ne fait
  pas partie du gate.
- `couverture.py` ne lit pas les états demandés par la ligne « Écran » des stories. `attendus.json`, tenu à la main, les
  remplace.
- 61 stories sont de taille L.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète. Deux précisions à écrire |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, douze parcours |
| 7. TDD et 7 bis | Quatre classes par story, un défaut à remettre partout |
| 7 ter. Contrat | 80 routes, inchangées. Chacune a sa story. Les 53 qui écrivent ont leur ligne de verrou |
| 7 quater. Données et flux | Présents dans la sécurité. Rien d'éprouvé, faute de code |
| 8. Readiness | 132 stories dans l'ordre, sans doublon. Aucune n'attend une plus tardive |
| 9. Agent IA Ready | Oui. 1.18 et 4.9 après les remarques 1 et 2. Tailles : 3 S, 68 M, 61 L |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `fd08707e` : code 0, dernière ligne « tous les gates : vert ».
- Lu : tout le diff depuis `6d267a14`, et les stories 1.18, 1.24, 1.29, 2.6, 4.9, 4.14, 5.14, 6.1 et 6.3 en entier.
- Refait par script, sur l'ensemble : routes, exigences, ordre, dépendances, tailles, 113,5 jours, 136,2 avec la réserve.
- Dix-sept défauts remis un par un dans une copie, supprimée depuis, témoin vert avant et après. Douze refusés. Cinq acceptés :
  une raison fausse sur deux routes, « oui, » suivi d'un mot, un défaut à remettre retiré, une taille changée.

## Non vérifié

- Les documents inchangés depuis `6d267a14` n'ont pas été relus en entier cette fois. La maquette n'a pas changé : ses scènes
  n'ont pas été rejouées à la main, seul le gate l'a contrôlée.
- Les gestes simultanés sont déroulés à la lecture, paire par paire. Rien ne prouve que toutes les paires ont été vues.
- La loi n'a pas été relue à la source. Rien n'est relu par un juriste ni par un comptable.
- Rien n'est éprouvé en marche : verrou, concurrence, délais, performance, restauration, courriels. Il n'y a pas de code.
- La vitrine en ligne, Kongruenz et Sluis n'ont pas été relus.

## Ce que le PO relit avant tout code

1. Les cinq choix faits par délégation après ses réponses, dans [`PROJET.md`](../../PROJET.md) : mandataire d'un lot (B3),
   représentant d'une société (T8), mandat échu sans successeur (M2), titre pour soi (S3), effacement définitif d'une fiche
   (A5).
2. Leur effet : une ACP a souvent besoin de deux personnes administratrices (T10, S3) ; un lot partagé peut perdre son vote
   jusqu'à une nouvelle désignation (B3) ; une personne effacée qui revient a une fiche neuve, sans lien avec l'ancienne (A5).
3. L'accord écrit pour passer au code. Il est séparé de l'acceptation comme base de travail.

Avant toute donnée réelle, un juriste et un comptable relisent les points que `PROJET.md` leur confie.

## Recommandations

1. Corriger la remarque 3 avant de demander l'accord du PO : c'est ce que le PO lit.
2. Écrire la remarque 1 avant la story 1.18, et la remarque 2 avant la 4.9.
3. Un « non » du PO rouvre les documents cités et cette validation.

## Décisions du PO, D1 à D14

Reprises du premier rapport, car d'autres documents y renvoient. Le PO a suivi toutes ces recommandations le
2026-12-24.

**Remplacées depuis.** Le 2026-12-27, le PO a décidé qu'un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre
le dossier (M2, M3). Cette décision remplace D10, et la première phrase de D5. La table garde le texte du 2026-12-24.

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
