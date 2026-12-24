# Validation croisée de la 0.1.0

- **Date** : 2026-12-24, sur le commit `3b30a7a2`
- **Par** : un agent neuf, chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Pas de PASS : il reste cinq réfutations
- **Score de traçabilité** : 92 sur 100. Le seuil est 80
- **Avant ce rapport** : un premier rapport, FAIL sur `4b9c9277`. Celui-ci le remplace. L'historique git le garde

**Peut-on coder la 0.1.0 sans rien inventer ? Pas encore.** Quatre réfutations touchent les comptes et la
vente (epics 5 et 6). La cinquième touche des coordonnées trop montrées (epics 2, 4 et 6). Les droits, l'assemblée
et la chaîne de preuve tiennent.

Pourquoi CONCERNS et non FAIL : la fiche réserve FAIL au contrat absent. Ici il est présent et lisible, mais
il lui manque des champs et des règles. L'effet est le même : retour aux personas, puis nouvelle validation.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | 38 exigences citées ; budget, comptes, vente et requête butent sur R1 à R5 | 22 |
| PRD vers stories | 38 exigences citées, mêmes réserves | 22 |
| Quatre classes de tests | présentes partout, des cas `@edge` sans résultat attendu (FR-030, FR-043, 5.1, 6.11) | 23 |

Les citations sont complètes. Les points retirés sont un jugement, pas une mesure.

## Réfutations

### R1. Une facture validée mais impayée : quand compte-t-elle ?

- **Preuve** : C19 veut l'égalité « à tout moment » avec « ce que l'ACP doit ». Mais l'écart de clôture porte sur
  les charges **payées** par le roulement. `MaPart.regularisation_centimes` dit de même.
  `EtatComptes.dettes_centimes` ne parle que des dettes de la reprise. FR-035 et la story 5.9 refusent de clôturer avec
  un brouillon, pas avec une charge validée impayée. Tous les exemples disent « tout est payé ».
- **Conséquence** : reprenons FR-035, avec 600,00 € validés mais impayés au 31 décembre. La clôture rend 1 000,00 €
  ou 1 600,00 € selon la lecture. L'exercice qui porte le paiement de janvier n'est pas dit non plus.
- **Essai de démolition** : la 0.2.0 pose la règle (CN-18, « une dette dès sa validation »), mais son document dit que
  rien n'en entre dans la 0.1.0. La question n'est pas posée au comptable.
- **À corriger par** : Analyste (C19), puis Product Manager.

### R2. Une vente entre la fin de l'exercice et sa clôture compte l'excédent deux fois

- **Preuve** : C8 calcule la part de roulement « au début de l'exercice ». C20 ouvre le suivant seul. C19 ne rend
  l'écart qu'à la clôture. Dans le contrat, 2027 se clôture le 15 mars 2028.
- **Conséquence** : au 1er janvier 2028, le roulement est de 4 000,00 €, dont 1 000,00 € à rendre. Nadia vend A2 en
  février. Elle reçoit 640,00 €, puis 160,00 € à la clôture. L'acheteur paie 640,00 € une part qui en vaut 480,00
  après la clôture. L'égalité de C19 tient : aucun contrôle ne voit l'erreur.
- **Cas voisin** : une reprise en cours d'exercice. Le roulement « au début de l'exercice » est alors inconnu, et aucune
  règle ne le remplace.
- **Essai de démolition** : la question au comptable porte sur la base du roulement, sans citer ce double compte.
- **À corriger par** : Analyste (C8), puis Product Manager, avec un exemple chiffré.

### R3. À la vente, C13 ne peut pas s'appliquer

- **Preuve** : C13 dépend du compromis, de la procuration de l'acheteur et d'un accord contraire. FR-043 et la story 6.11
  testent « entre le compromis et l'acte, avec puis sans procuration ». Ni `VenteDemande`, ni `TransfertDemande`, ni
  `Vente` ne portent la date du compromis ou la procuration. `accord_contraire` est obligatoire, mais rien ne dit ce
  qu'il change. `MaPart.arrete_le` dit qu'aucun appel ne s'ajoute au vendeur : le cas « sans procuration » est donc
  impossible.
- **Second défaut** : C8 partage **toutes** les charges au jour de la jouissance. C13 ne le dit que des charges
  **ordinaires**. Des travaux de 10 000,00 € sont appelés à Nadia en mars, 1 600,00 € pour A2, et facturés après la
  vente. À la clôture, Nadia récupère 1 600,00 € et Ida les paie.
- **À corriger par** : Analyste (C8 et C13), Product Manager (champs), puis Scrum Master (6.11).

### R4. Des coordonnées réservées à l'administratrice sont montrées à d'autres

- **Preuve, vente** : `VenteDuLot.acquereurs` (`GET /lots`) et `Vente.acquereurs` (`GET /ventes/{vente}`) portent l'adresse
  et le courriel de l'acheteur. Le vendeur, le conseil, le commissaire et le syndic lisent la vente.
- **Preuve, requête** : `Requete.points` est une liste de `PointDemande`, dont le champ `a_inscrire` porte les mêmes
  coordonnées. `PageAssemblee.requetes` est montré aux signataires, au syndic et au contrôle.
- **Contredit** : la matrice, « l'administratrice seule lit les coordonnées des personnes à inscrire » ; B9 ; la description
  de `Titre.a_inscrire`, « montré à la seule administratrice ».
- **Conséquence** : un agent qui suit le contrat donne ces adresses hors de la liste demandée et tracée. Aucun test
  `@security` ne le verrait. Rien n'est en ligne : c'est un défaut de conception.
- **À corriger par** : Product Manager (contrat), architecte sécurité (test), Scrum Master (4.3 et 6.10).

### R5. La réserve minimum n'a pas de donnée pour se calculer

- **Preuve** : C2 et FR-030 demandent 5 % des charges ordinaires de l'**année précédente**. Ni `RepriseDemande` ni
  `BudgetDemande` ne les portent. `Budget.reserve_minimum_centimes` est pourtant obligatoire. Le cas « première année sans
  exercice précédent » est cité sans résultat attendu.
- **Conséquence** : toute ACP est dans ce cas la première année, Les Tilleuls compris. L'agent doit inventer un champ ou
  un repli. Le gate prend 5 % du **budget proposé**, donc une autre règle que C2.
- **À corriger par** : Product Manager (champ et repli), Analyste (C2), Architecte (gate).

## Remarques

| | Constat | Persona |
|---|---|---|
| 1 | Architecture § 3, « Annonce » : la liste papier est donnée au seul syndic. La matrice, FR-046 et la story 3.3 disent aussi le conseil | Architecte |
| 2 | ADR 0068, second amendement : la limite est périmée pour l'ancien titulaire, qui a ses exemples. Elle reste vraie pour l'appel renvoyé | Architecte |
| 3 | Story 1.5 : le refus sans second facteur n'est plus testé sur `POST /acps`, et le contrat n'en a pas l'exemple | Scrum Master |
| 4 | Story 1.1 : le centième échec et son lien ne se prouvent qu'avec 1.4 ; l'origine de confiance se prouve en 0.7 | Scrum Master |
| 5 | La commande du serveur crée la première administratrice et retire un second facteur perdu (ADR 0069). Elle n'a ni exigence, ni story, ni test. À traiter avant la story 1.1 | Product Manager, Scrum Master |
| 6 | `Mouvement.payeur`, « si ce n'est pas un copropriétaire », contredit C16 et le loyer de Lin | Product Manager |
| 7 | Aucun exemple d'exercice clos avec `regularisations` | Product Manager |
| 8 | « Ma part » ne dit pas le jour de jouissance. Dans le gate, `charge()` prend le jour de l'acte et `vente()` celui de la jouissance | Product Manager, Architecte |
| 9 | `Mouvement.titulaire` manque aux paiements faits avant l'acte, contre sa description | Product Manager |
| 10 | `Acp.exercice` est au singulier, alors que deux exercices sont ouverts entre janvier et la clôture | Product Manager |
| 11 | Le gate laisse passer onze défauts (liste plus bas) | Architecte |
| 12 | SEC-017 : `mesure` n'a ni seuil de taille, ni story nommée | Architecte sécurité |
| 13 | Mandat échu : un paiement reçu ne s'encode pas par le syndic. Cela se déduit, à dire | Analyste |
| 14 | Sans syndic, la personne qui tient la séance n'a pas de second facteur exigé | Architecte sécurité |
| 15 | Le brief § 13 annonce environ 75 stories. Il y en a 70 | Analyste |

## Avis demandés

- **SEC-017** : suffisante pour commencer. Tous les textes, listes et entiers **envoyés** sont bornés, et les pages à
  100, vérifié par script. Une soixantaine de listes rendues n'ont ni borne ni page, comme `EtatComptes.mouvements`. Il
  faut un seuil chiffré et une story pour `mesure`.
- **Stories 1.1, 1.3 et 1.5** : 1.1 sans 0.7 est juste, elle n'envoie aucun courriel, et 0.7 passe avant dans l'ordre.
  1.3 avec 0.7 est juste. 1.5 sans SEC-018 est une perte légère (remarque 3). Le gate n'imposait aucun de ces
  changements : ce n'est pas un affaiblissement pour le contenter.
- **`GET /liens/{jeton}`** : acceptable. Le risque est écrit et réduit : 256 bits, trente jours, retrait, ouvertures
  inscrites, journaux masqués. Le masquage à l'entrée se prouve en recette. Un jeton hors du chemin serait plus sûr.
- **Trois questions du Product Manager** : trois remarques (7, 8, 9). R2 et R3 touchent la même zone et sont, elles,
  bloquantes.
- **Deux passages périmés** : le premier l'est, le second à moitié (remarques 1 et 2).
- **Attributions** : justes dans le modèle, la matrice, les stories et les ADR lus. Les ADR 0065 et 0070 n'ont pas été
  confrontés ligne à ligne à la liste des décisions.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables, sauf C2, C8, C13 et C19 |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète en citations |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, sauf la vente entre deux exercices |
| 7. TDD et 7 bis | Quatre classes par exigence et par story. Un défaut à remettre partout |
| 7 ter. Contrat | Fichier présent, 80 routes, exemples conformes. Couverture partielle : R3 et R5 |
| 8. Readiness | Ordre des stories tenu. Une seule équipe : Nexus et SAFe hors sujet |
| 9. Agent IA Ready | Oui pour les incréments sans comptes ni vente, une fois R4 et la remarque 5 traitées. Non pour les epics 5 et 6 |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `3b30a7a2` : vert, 109 tests du gate.
- Les flux, rôle par rôle, contrat et matrice en main, à la lecture. Aucun serveur n'existe.
- Les calculs du PRD et des stories, à la main : justes là où la règle existe.
- Les 70 stories, par script : tailles, quatre classes, défaut à remettre, ordre et prérequis.
- Vingt-cinq défauts plantés un par un dans une copie. Quatorze refusés, onze acceptés à tort :
  - contrat : `jouissance_le` facultatif ; `maxLength` retiré ; acquéreurs « montré à tous » ;
  - matrice : un copropriétaire lit tous les appels ; le commissaire crée le lien du notaire ;
  - PRD et modèle : 504 devenu 505 ; 164,38 devenu 174,38 ; C8 « fin de l'exercice » ;
  - stories : montant faux ; défaut à remettre retiré ; ordre inversé.

## Anciens constats

Les 34 constats sur `4b9c9277` sont fermés dans les documents eux-mêmes. Deux reviennent sous une autre forme : le 8
(vente, voir R3) et le 18 (budget, voir R5).

## Non vérifié

La loi n'a pas été relue. Aucune mesure, aucun code. La maquette n'a pas été relue. Ce qui attend un comptable, un
juriste ou la relecture du PO n'a pas été compté comme défaut quand le document tranche en attendant.

## Recommandations

1. Corriger dans l'ordre : modèle, PRD, contrat, matrice, stories.
2. Ajouter au gate les exemples chiffrés de R1, R2, R3 et R5.
3. Rejouer une validation ciblée. L'accord du PO vient après un PASS.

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
