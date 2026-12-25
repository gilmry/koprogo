# Validation croisée de la 0.1.0

- **Date** : 2026-12-25, sur le commit `b5d5b400`. Validation limitée : R6, les remarques d'avant, et tout ce qui a changé
  depuis `5b1d113c`
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Pas de PASS : R6 est fermée, une nouvelle réfutation est ouverte, R7
- **Score de traçabilité** : 97 sur 100. Le seuil est 80
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92, cinq réfutations), CONCERNS sur `5b1d113c` (96,
  R6, rapport au commit `b4561dfa`). Celui-ci les remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Presque.** Il manque une règle : comment corriger une erreur sur les premiers
titulaires d'un lot. Elle touche les stories 2.4, 2.8 et 6.16.

Pourquoi CONCERNS et non FAIL : la fiche réserve FAIL au contrat absent. Il est présent et lisible.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | exigences toutes citées ; la correction des titulaires manque (R7) | 24 |
| PRD vers stories | exigences toutes citées, même réserve | 24 |
| Quatre classes de tests | présentes dans les 90 stories, les refus sont dits ; le cas de R7 manque | 24 |

Les citations sont complètes. Les points retirés sont un jugement, pas une mesure.

## Réfutation

### R7. Une erreur sur les premiers titulaires d'un lot ne se corrige pas

- **Preuve** : l'administratrice n'inscrit que les premiers titulaires d'un lot. Ensuite, tout changement passe par un
  constat du syndic, vente ou transfert (C8, FR-013, exemple « lot_deja_detenu » du contrat). Aucun document ne dit comment
  corriger une erreur de saisie. « Mauvais acheteur » ne traite que l'après-vente. Reste donc un transfert, qui n'est pas
  fait pour cela.
- **Avant la reprise** : c'est l'ordre des stories, 2.4 puis 2.8. Le transfert confirmé compte comme une vente. La première
  reprise est alors refusée pour toujours (exemple « premiere_vente_confirmee »), et l'ACP part de zéro. Les Tilleuls ne peuvent
  plus inscrire leurs 15 000,00 €.
- **Après la reprise** : la vraie date d'acquisition est refusée (exemple « avant_la_reprise »). Avec une date plus récente, le
  roulement du lot, 480,00 € pour A2, est rendu à la personne inscrite par erreur et réclamé à la vraie titulaire, qui
  l'a déjà payé. Le solde de départ reste à la mauvaise personne. La reprise ne se corrige plus.
- **Effet** : une faute de saisie ordinaire, au premier jour, fait payer la mauvaise personne ou prive l'ACP de ses
  comptes de départ. L'égalité de C19 tient : aucun contrôle ne le voit.
- **Même mécanisme** : une vraie vente confirmée avant la première reprise la rend impossible. C'est décidé, mais rien ne
  l'annonce avant la confirmation.
- **Correction la plus simple** : un constat « premiers titulaires à corriger », avec pièce et motif, confirmé par
  l'administratrice. Il prend effet à la date de la première inscription, ne bouge pas le roulement, emporte le solde de
  départ et ne fige pas la reprise. Il est refusé après une clôture ou une vraie vente. Et l'écran annonce, avant la
  confirmation d'un transfert, que la première reprise ne sera plus possible.
- **À corriger par** : Analyste (C8), Product Manager (FR-013, FR-016, contrat), Architecte (architecture, gate), Scrum
  Master (2.4, 2.8, 6.16). À confirmer par un comptable.

## R6 est fermée

La règle est la même dans C8, C20, FR-035, FR-043, l'architecture, l'ADR 0070, le contrat et les stories 5.9, 5.17 et 6.10
à 6.19. Les six cas et l'exemple chiffré ont été refaits à la main : tout est juste, égalité de C19 comprise.

Quatre cas que personne n'avait écrits tiennent aussi, sur le lot A2 :

| Cas | Résultat en € |
|---|---|
| Deux ventes du même lot, Nadia, Ida, puis Lin, apprises après la clôture | Nadia 1 144,00 ; Ida -504,00 ; Lin -480,00 ; somme 160,00 |
| Exercice en déficit, 13 000,00 € de charges | même total, -160,00, que la vente soit confirmée avant ou après la clôture |
| Acte en décembre 2027, jouissance en février 2028, 2027 clos | après la clôture de 2028 : Nadia 994,93 ; Ida -674,93 ; somme 320,00 |
| Facture tardive | elle suit sa vraie date ou sa période |

R1 à R5 étaient déjà fermées sur `5b1d113c`. Rien dans ce qui a changé ne les rouvre.

## Les huit remarques d'avant

Sept sont fermées : 1, 2, 4, 5, 6, 7 et 8. La 3, le gate, l'est en grande partie. Sur ses huit défauts, il en refuse six.
Les deux autres sont de la prose de C8. Relue à l'œil, elle est juste.

## Remarques

| | Constat | Persona |
|---|---|---|
| 1 | Acte daté du jour même de la reprise : il est accepté, mais rien ne dit à qui vont le solde de départ et l'écart d'avant | Analyste, Product Manager, un comptable |
| 2 | Second transfert daté d'avant le début de la détention en cours : aucun refus écrit | Analyste, Product Manager |
| 3 | Charge d'un exercice clos corrigée l'année suivante : l'avoir profite à l'acheteur, alors que le vendeur l'a payée. À dire | Product Manager, un comptable |
| 4 | Lots nés d'une division : qui en est le premier titulaire n'est pas dit en toutes lettres | Product Manager |
| 5 | Le gate laisse passer quatre défauts neufs de prose (liste plus bas). Celui de C20 rouvrirait R6 dans le modèle seul | Architecte |
| 6 | README des stories : « corriger la courriel ». Story 1.16 : « ou mon adresse », alors que l'adresse est en 1.20 | Scrum Master |

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables, sauf la correction des titulaires (R7) |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète en citations |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, sauf R7 |
| 7. TDD et 7 bis | Quatre classes par exigence et par story. Un défaut à remettre partout |
| 7 ter. Contrat | Fichier présent, 80 routes, exemples conformes. Il manque le geste de R7 |
| 8. Readiness | Ordre et prérequis tenus. Rien de perdu dans la découpe, 82 devenues 90 |
| 9. Agent IA Ready | Oui, sauf 2.4, 2.8 et 6.16 |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `b5d5b400` : vert, 212 tests du gate.
- Tout le diff depuis `5b1d113c`, et les stories découpées, comparées test par test.
- Vingt-deux défauts remis un par un dans une copie, supprimée depuis, témoin vert d'abord. Seize refusés, six acceptés :
  - les huit d'avant : six refusés. Acceptés : le roulement permanent « contient » l'écart non clos ; C8 « à la fin de
    l'exercice » ;
  - quatorze neufs : dix refusés. Acceptés : une lecture à relire par le PO retirée de la matrice ; le modèle dit qu'un
    exercice clos « se refait » ; C20 ne regarde que l'acte ; l'architecture oublie la jouissance à la clôture.

## Non vérifié

La loi n'a pas été relue à la source. Aucune mesure, aucun code. Les tests du gate ont été survolés. La maquette, le début
du brief, le registre des normes et les ADR 0062 à 0067 n'ont pas été relus en entier. Ce qui attend un comptable, un
juriste ou le PO n'est pas compté comme défaut quand le document tranche en attendant.

## Recommandations

1. Corriger R7 dans l'ordre : modèle, PRD, contrat, architecture, stories.
2. Ajouter au gate un exemple chiffré de cette correction, avant et après la reprise.
3. Rejouer une validation limitée à R7. L'accord du PO vient après un PASS.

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
