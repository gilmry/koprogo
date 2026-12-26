# Validation croisée de la 0.1.0

- **Date** : 2026-12-26, sur le commit `6d267a14`. Relecture ciblée de tout ce qui a changé depuis `acbe7fef`
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Une réfutation ouverte, R8. Ce n'est pas l'accord du PO
- **Score de traçabilité** : 96 sur 100. Le seuil est 80, avec aucune réfutation
- **Avant ce rapport** : FAIL sur `4b9c9277`, CONCERNS sur `3b30a7a2` (92), sur `5b1d113c` (96, rapport au commit `b4561dfa`)
  et sur `b5d5b400` (97, rapport au commit `fa0bd361`), PASS sur `9fe26224` (98, rapport au commit `a3f2d596`), sur `6c0693bb`
  (97, rapport au commit `4ca04c90`) et sur `acbe7fef` (99, rapport au commit `607f8bbc`). Celui-ci les remplace.
  L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Pas encore.** Un point est à accorder entre l'architecture et le PRD : R8. Il
est court, et ne rouvre aucune décision du PO. Aucun code ne commence avant l'accord écrit du PO.

Le PASS sur `acbe7fef` était trop favorable : il n'avait pas vu des cas de gestes simultanés, trouvés ensuite et corrigés
depuis.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | les 39 FR et les 28 SEC y sont citées. FR-050 n'y est pas suivie en entier (R8) | 23 |
| PRD vers stories | aucune des 39 FR et des 28 SEC sans story, aucune inconnue | 25 |
| Quatre classes de tests | présentes dans les 132 stories, avec un défaut à remettre. Aucun test ne voit R8 | 23 |

Les points retirés sont un jugement, pas une mesure. Le score mesure des liens, pas la justesse des règles.

## Réfutations

| | Où | Constat | Persona |
|---|---|---|---|
| R8 | FR-050 et S5, face à `architecture.md`, § 4 et § 9 bis, et à l'ADR 0065 ; stories 1.18, 1.29 et 2.6 | À la fermeture d'un accès, la liste à relire n'a pas la même étendue dans le PRD et dans l'architecture. À accorder sur le PRD, puis à prouver par un test. Le détail est remis à l'agent qui conduit la phase A | Architecte, puis architecte sécurité et Scrum Master |

R1 à R7 restent fermées.

## Les dix remarques d'avant

| | Sort |
|---|---|
| 1. Ordre des titulaires | fermée : C5, FR-013, architecture, story 6.31 et maquette disent la même règle |
| 2. Page de la vitrine | fermée : les règles y sont dites acceptées comme base de travail, et cinq choix en attente |
| 3. Statut de la maquette dans `PROJET.md` et `ROADMAP.md` | revient : elle y est encore à ajuster, alors que `6d267a14` l'ajuste (remarque 1) |
| 4. Choix venus après la réponse du PO | fermée pour ce que le PO lit : `PROJET.md` les nomme, et dit que les autres documents ne les distinguent pas |
| 5 et 6. ADR 0065 | fermées |
| 7. Un autre mandataire désigné | fermée |
| 8. Liste qui ne peut que raccourcir | fermée |
| 9. Stories 3.7 et 1.6 | fermée |
| 10. Date de la conception | fermée |

## Ce qui a changé depuis

| Sujet | Jugement |
|---|---|
| Ordre des titulaires (C5, FR-013) | la même règle partout. Les cas de vente, de rachat et de correction donnent un seul premier titulaire |
| Fiche effacée, définitive (A5, T8, B3, C8, S5, FR-045) | la même règle partout. Titre, lot, désignation, procuration, avoir et PV signé sont couverts |
| Session relue sous les verrous | la même règle dans l'architecture, la sécurité et les stories. Tout constat est compris |
| Mandataire (2.5) et convocation (4.4), hors de cette règle | justifié : ces gestes n'ouvrent aucun accès et ne détruisent rien. La raison n'est écrite nulle part (remarque 3) |
| Lien de vente | retiré à la fermeture de l'accès de qui l'a créé, même son titre clos. Il reste borné dans les autres cas |
| Effacement et 503 | une seule route a sa propre phrase, la même au contrat, à l'écran et dans la story 3.12 |
| Restauration, mot de passe oublié | les mêmes règles de l'architecture aux stories |
| Parcours de toutes les ACP | la même garantie partout, ACP par ACP. Voir R8 pour la liste à relire |
| Ordre des verrous | les fiches triées, puis les ACP. Aucun blocage trouvé dans les paires déroulées |
| Douze stories neuves | lues entières. Quatre classes, un défaut à remettre, un ordre tenable |
| Statuts | aucun choix par délégation trouvé comme validé par le PO. Son refus de prévenir le vendeur dès le constat est respecté |

## Remarques

Aucune ne bloque l'accord du PO.

| | Où | Constat | Persona |
|---|---|---|---|
| 1 | `PROJET.md`, lignes 48 et 208 ; `ROADMAP.md`, ligne 20 | La maquette y est encore à ajuster. Elle l'est | agent qui conduit la phase A |
| 2 | `PROJET.md`, ligne 140 | « Les quatre derniers sont venus après », alors que cinq choix attendent. Le cinquième, l'effacement définitif (A5), n'a pas sa ligne dans le tableau | agent qui conduit la phase A |
| 3 | `architecture.md`, § 4 | Écrire pourquoi la désignation d'un mandataire et la convocation ne relisent pas la session | Architecte |
| 4 | `architecture.md`, § 4 ; stories 4.1, 4.2, 4.4, 4.7 et 4.9 | La liste des gestes d'une même ACP ne nomme pas ceux de l'assemblée avant la signature du PV. À écrire, avec un test à deux connexions, avant l'epic 4 | Architecte, puis Scrum Master |
| 5 | `architecture.md`, § 4 | La même liste ne dit pas si contre-passer un encaissement et payer une charge sont compris dans « inscrire un paiement » | Architecte |
| 6 | table des liens de vente | Elle ne dit rien de l'effacement de qui a créé le lien. Le lien garde sa fin | Architecte |

À traiter après :

- `navigation.js` ne lit pas comme une page fermée un refus qui porte l'état `effacement_peut_etre_fait`. L'exception tient
  au nom de l'état, pas à la page. Un seul écran le porte aujourd'hui. Ce script ne fait pas partie du gate.
- Le gate ne compare pas le total des stories écrit dans leur `README.md`, ni le sens de la phrase du 503, ni la liste des
  gestes de la story 1.29.
- `couverture.py` ne lit pas les états demandés par la ligne « Écran » des stories. `attendus.json`, tenu à la main, les
  remplace.
- 61 stories sont de taille L, contre 54 avant.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. L'ordre des titulaires est maintenant codable |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète par les liens. Un écart de contenu, R8 |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, douze parcours |
| 7. TDD et 7 bis | Quatre classes par story, un défaut à remettre partout |
| 7 ter. Contrat | 80 routes. Chacune a sa story, aucune story n'en appelle une autre |
| 7 quater. Données et flux | Présents dans la sécurité. Rien d'éprouvé, faute de code |
| 8. Readiness | 132 stories dans l'ordre, sans doublon. Aucune n'attend une plus tardive |
| 9. Agent IA Ready | Oui, sauf 1.18, 1.29 et 2.6 tant que R8 est ouverte. Tailles : 4 S, 67 M, 61 L |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `6d267a14` : code 0, dernière ligne « tous les gates : vert ».
- Lu : le diff depuis `acbe7fef`, hors trace générée. Les douze stories neuves et les § 4 et 9 bis de l'architecture, en entier.
- Refait par script, sur l'ensemble : routes et stories dans les deux sens, exigences, ordre, dépendances, tailles, 113,25 jours.
- Maquette v2 construite. `navigation.js` : 473 scènes, 50 vues, aucun défaut. Trois captures regardées : effacement
  incertain, PV signé avec une personne effacée, titre préparé sur une fiche effacée. Textes conformes.
- Dix-huit défauts remis un par un dans une copie, supprimée depuis, témoin vert avant et après. Quinze refusés, trois
  acceptés, dits plus haut.
- Quatre défauts remis dans les écrans, pour `navigation.js` : page sans sortie, page jamais atteinte et état mal écrit sont vus.
  L'état donné à une page fermée ordinaire ne l'est pas : c'est la limite dite plus haut.

## Non vérifié

- Les documents inchangés depuis `acbe7fef` n'ont pas été relus en entier cette fois.
- Les gestes simultanés sont déroulés à la lecture, paire par paire. Rien ne prouve que toutes les paires ont été vues.
- La loi n'a pas été relue à la source. Rien n'est relu par un juriste ni par un comptable.
- Les autres scènes de la maquette n'ont pas été regardées, ni les films, ni la vitrine en ligne.
- Rien n'est éprouvé en marche : verrou, concurrence, délais, performance, restauration, courriels. Il n'y a pas de code.
- Kongruenz et Sluis n'ont pas été relus.

## Ce que le PO relit avant tout code

1. Les cinq choix faits par délégation après ses réponses, dans [`PROJET.md`](../../PROJET.md) : mandataire d'un lot (B3),
   représentant d'une société (T8), mandat échu sans successeur (M2), titre pour soi (S3), effacement définitif d'une fiche
   (A5).
2. Leur effet : une ACP a souvent besoin de deux personnes administratrices (T10, S3) ; un lot partagé peut perdre son vote
   jusqu'à une nouvelle désignation (B3) ; une personne effacée qui revient a une fiche neuve, sans lien avec l'ancienne (A5).
3. L'accord écrit pour passer au code. Il est séparé de l'acceptation comme base de travail.

Avant toute donnée réelle, un juriste et un comptable relisent les points que `PROJET.md` leur confie.

## Recommandations

1. Fermer R8, puis relire ce seul point, avant de demander l'accord du PO.
2. Corriger les remarques 1 et 2 en même temps : elles touchent ce que le PO lit.
3. Écrire la remarque 4 avant l'epic 4.
4. Un « non » du PO rouvre les documents cités et cette validation.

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
