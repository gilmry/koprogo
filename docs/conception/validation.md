# Validation croisée de la 0.1.0

- **Date** : 2026-12-28, sur le commit `09915cfd`
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Une réfutation ouverte, R10. R9 est fermée
- **Score de traçabilité** : 100 sur 100. Il compte des liens, pas la justesse des règles : le même score cache R10
- **Remplace** le CONCERNS du 2026-12-27, sur `169e4f1c`. L'historique git garde les rapports d'avant

**Peut-on coder la 0.1.0 sans rien inventer ? Pas encore.** Après un procès, les textes ne disent pas qui a gagné quand c'est l'ACP qui
a attaqué. Qui code devrait l'inventer, et les tests écrits le mènent à un montant contraire à la loi. La correction est petite. Elle ne touche
aucune story des incréments 0 et 1. Le reste de ce qui a été lu se code.

Aucun code ne commence avant un PASS, puis l'accord écrit du PO.

**Critères.** Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque. PASS demande 80 points et aucune réfutation.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | 39 FR sur 39, et 30 SEC sur 30 | 25 |
| PRD vers stories | 39 FR sur 39, et 30 SEC sur 30 | 25 |
| Quatre classes de tests | présentes pour chaque FR et dans les 192 stories | 25 |

Comptés par des scripts jetables, hors du dépôt :

| Quoi | Résultat |
|---|---|
| Stories | 192, toutes dans l'ordre de travail. Aucune n'attend une plus tardive. Aucun cycle. 155,5 jours : la somme est juste |
| Contrat | 80 points d'API, chacun avec sa story et sa ligne dans la matrice. Aucune réponse JSON sans exemple |
| Avertissements | 22 cas au contrat, 22 lignes au modèle |
| Refus | chaque raison du contrat est rangée dans l'un des cinq cas |
| Preuves | 231 noms uniques, chacun cité par une story |
| Mutants | 362, uniques, tous « prévu ». SEC-026 n'en a pas, et le plan des vulnérabilités dit pourquoi : un gate la tient |
| Intrusion | 65 scénarios, 38 et 27. Aucun ne nomme une preuve ou une story inconnue |
| Règles | 107 au modèle. K2 et K3 ne sont pas au PRD : elles sont hors de la 0.1.0 |

## Réfutation

### R10 : après un procès, les parts suivent l'issue sans regarder qui a attaqué

**La loi**, relue à la source le 28 décembre (Code civil, 3.92 § 9). Deux personnes sont dispensées des honoraires et dépens :

- le copropriétaire **demandeur**, si sa demande contre l'ACP est totalement **fondée** ;
- le copropriétaire **défendeur**, si la demande de l'ACP contre lui est totalement **non fondée**.

**Les textes.** L'issue dit « ce que le juge fait de la demande ». Un champ `role` existe, mais rien ne le relie à l'issue.

| Où | Ce qui est écrit |
|---|---|
| Modèle, C14 (l. 1565) et C15 (l. 1618) | « gagne entièrement », puis « C'est l'issue du litige, et C14 la suit » |
| PRD, FR-027 (l. 2055) | « C'est l'issue du litige, et les parts la suivent » |
| Contrat, `LitigeDemande` et `Litige` | `role` : « demandeur » ou « defendeur », sans description. Seul un exemple, « contre l'ACP », laisse voir que c'est le rôle de l'ACP |
| Stories 5.3, 5.26, 6.39, 4.26 | Nadia attaque toujours. 5.26 (l. 871) : « non fondée », A2 garde ses 160,00 € |
| Mutants M-R-C14 et M-R-C15 | aucun ne remet « issue lue sans le rôle » |

**Cas 1, le plus courant : des arriérés.** L'ACP attaque Nadia. L'avocat coûte 1 000,00 €, liés au litige. Le juge dit la demande de l'ACP
« non fondée » : Nadia a gagné.

| Lot | Selon la loi | En suivant les tests écrits |
|---|---|---|
| A2 (Nadia) | 0,00 € | 160,00 € |
| A1 | 190,48 € | 160,00 € |

L'inverse est faux aussi. La demande de l'ACP est « fondée », Nadia a perdu, et elle serait dispensée.

**Cas 2, un recours.** Nadia attaque et gagne : « fondée », elle porte 0,00 €. L'ACP fait appel : c'est un nouveau litige, où l'ACP demande.
L'appel est « non fondé » : Nadia a encore gagné. Mais « la dernière issue vaut pour les deux ». Une écriture lui redemande 160,00 €.

**Un champ sans règle, à côté.** `dispenses_des_frais` s'envoie avec le jugement (contrat, l. 29640), sans être obligatoire, et se lit sur le litige (l. 29990). Il n'a pas
de description, il est vide dans tous les exemples du contrat, et aucune story ne le cite. L'architecture (l. 127) dit que `comptes` lit « les personnes dispensées ». Qui les
désigne, et qui l'emporte si l'issue dit autre chose ? Le modèle dit que la part se calcule et ne se saisit pas.

**Correction proposée.**

1. Écrire la règle au modèle, avec les deux rôles. La partie adverse copropriétaire est dispensée si elle demande et que c'est totalement fondé, ou
   si elle se défend et que c'est totalement non fondé.
2. Dire ce qu'un recours change : qui a gagné à la fin, et non le mot de la dernière issue. Un arrêt de cassation ne juge pas la demande : le dire à
   part.
3. Décrire `role` au contrat. Retirer `dispenses_des_frais` de ce qui s'envoie, et le calculer à la lecture, ou le retirer partout.
4. Ajouter quatre cas de test : l'ACP attaque et perd ; elle attaque et gagne ; elle fait appel et perd ; elle fait appel et gagne. Un mutant :
   « issue lue sans le rôle ».

**Rôles** : Analyste (C14, C15, normes l. 156), Product manager (FR-027), Architecte (contrat, ADR 0068), Scrum master (5.3, 5.26, 6.39, 4.26),
Testing engineer (C14 est notée « Prouvée » l. 156 et 184) et Veilleur mutants.

## R9, d'hier : fermée

KoproGo refusait le titre d'un syndic élu par une assemblée tombée après le mandat. Le PO a décidé d'avertir. Les documents suivent :

| Document | Preuve |
|---|---|
| Décision | `PROJET.md`, « KoproGo ne bloque rien, il obéit » et « Syndic élu selon le PV ou sans quorum » |
| PRD | FR-004 et FR-008 : titre inscrit après avertissement, par deux administratrices |
| ADR 0065 | le vingtième amendement remplace le refus du dix-huitième |
| Contrat | `assemblee_apres_le_mandat` et `convoquee_par_un_syndic_echu` sont des situations de l'avertissement sur le titre de syndic |
| Architecture | l. 704 |
| Stories, preuve, mutants | 1.36, 4.17, 4.18, 4.21 ; `assemblee_sans_syndic_avertit` ; M-R-M2-1 à 3 |

Reste un détail : la table de tests du dix-huitième amendement dit encore « 422 », sans renvoi. R1 à R8 restent fermées.

## Les douze remarques d'hier

| N° | Sujet | État |
|---|---|---|
| 1 | Livrable du DPO | **fermée** : registre, analyse d'impact projetée, durées, droits. Reste à valider par un délégué qualifié |
| 2 | Informer la personne inscrite | **suivie** : 3.15 et 6.42. La 6.42 attend le PO (P-1), puis l'ASBL |
| 3 | Fiche de conformité | **fermée** : textes, niveau CyFun et sa raison. Sept choix attendent le PO |
| 4 | Testing engineer | **fermée** pour le livrable. Les 13 derniers mutants ne sont pas relus |
| 5 | Estimation contre brief | **ouverte** : voir « Estimation » |
| 6 | Incrément 1 trop gros | **suivie** : huit étapes proposées. Le PO n'a pas répondu |
| 7 | `PROJET.md` en retard | **fermée**. `AGENTS.md` (l. 32) dit encore douze parcours, il y en a treize |
| 8 | Rôles manquants non nommés | **ouverte** : ni stratège, ni chef de projet, ni estimateur dans `PROJET.md` |
| 9 | Signatures humaines | **ouverte** |
| 10 | Représentant changé, ACP sans syndic | **fermée** : T8 l'écrit, avec sa limite |
| 11 | Il faut deux administratrices | **règle voulue**. À dire à toute ACP qui entre |
| 12 | Qui répond si l'ASBL n'existe pas | **ouverte** |

## Règles neuves, cas déroulés à la main

| Sujet | Jugement |
|---|---|
| Fin d'un titre avant terme (T10) | concorde. Fin au 20/03/2027 : lecture jusqu'au 18/06. Qui prépare ne confirme pas |
| Litiges et jugements (C14, C15) | **R10**. Le reste concorde : fin sans jugement, litige corrigé, partie adverse |
| Montants d'un procès | justes quand Nadia attaque : 190,48 €, 178,57 €, 35,71 €. L'écriture d'un exercice clos fait zéro |
| Fin des bulletins et de la trace (G17) | concorde. Assemblée du 12/03/2027, PV transmis le 02/04 : effacés après le 12/08 |
| Séance sans syndic (M21) | concorde, sauf une phrase de l'architecture (remarque 1) |
| Passation (M3) | concorde. Fin au 31/03/2028 : lue le 29/06, fermée le 30/06. Remise incomplète le dixième jour, complétée le quarantième : pas de retard |
| Effacement (A5) | concorde. Trois raisons de refus, chacune avec sa sortie. Une attente peut ne jamais finir (question 51, P-2) |
| Avertissements | mêmes 22 cas partout |
| Cinq cas de refus | concordent, sauf une phrase du brief (remarque 5) |

## Remarques, par rôle

**Architecte**

1. L. 246 : sans syndic, la personne « écrit un seul point ». Le modèle, le PRD et le contrat en permettent un autre après avertissement
   (`autre_point_sans_syndic`).
2. ADR 0065, dix-huitième amendement, et ADR 0071, onzième : une ligne de test périmée chacun. Ajouter un renvoi.

**Analyste**

3. **Démolition motivée** (4/5). La loi suspend la décision et oblige l'ACP à saisir le juge de paix dans les quatre mois, sauf unanimité (3.92 § 1er).
   Les copropriétaires visés ne paient aucun frais de cette procédure, provisions comprises (3.92 § 9). Le modèle (l. 1179) offre cette majorité
   sans rien en dire. Rare, mais touche l'argent. Le plus simple : le dire dans un avertissement, ou retirer cette nature de la 0.1.0.
4. **ACP sans syndic et votes notés.** Sans syndic, personne n'inscrit de litige (C15, l. 1664). Une action introduite en juillet ne retient donc rien,
   et les votes du 12 mars s'effacent après le 12 août. C'est une perte de preuve. À poser au PO et à l'ASBL, avec la question 61.
5. **Brief**, § 5 (l. 91) : « Quand la règle est claire, il bloque ». Le PO a remplacé cela le 27 décembre.
6. Un seul cotitulaire attaque et gagne : tout le lot est-il dispensé, ou sa part ? Rare. À joindre aux questions du groupe B.

**Product manager, puis PO**

7. **D14 est adoucie par délégation.** Le PO voulait un motif obligatoire pour un devis unique. Il devient facultatif (C12). Le modèle le dit bien. Le PO doit
   répondre.

**Scrum master**

8. **0.9, 4.9 et 6.2 ne tiennent sans doute pas en une session.** Coupes proposées, sans jour gagné :

   | Story | Deux parts possibles |
   |---|---|
   | 0.9 | jouer les mutants d'une story ; puis la reprise, la limite de temps et la table de rejeu |
   | 4.9 | rédiger et imprimer le PV ; puis le signer, le transmettre et fermer les bulletins |
   | 6.2 | convoquer et tenir sans syndic ; puis un syndic qui arrive pendant ce temps, et la fin de lecture des noms |

9. D'autres sont aussi pleines ou plus : 4.7, 5.14, 6.10, 5.9 et 1.6. La 4.17, notée S, porte quatre classes et une double confirmation.

**Testing engineer**

10. Relire les 13 derniers mutants, et C14 après R10.

**Agent qui conduit la phase A**

11. Nommer dans `PROJET.md` les rôles sans livrable, même « sans objet ». Y dire que l'alerte du brief est dépassée. Corriger `AGENTS.md`.

**À traiter après** : personne ne peut déposer dans l'assemblée le PV du dernier jour d'un mandat avant un nouveau syndic ; la personne qui a convoqué sans
syndic disparaît avant la séance.

## Rôles que Foyer prévoit

| Rôle | Livrable | État | Avant le code ? |
|---|---|---|---|
| Analyste, Product manager, Architecte, Architecte sécurité, Scrum master | modèle, PRD, contrat, sécurité, stories | rendus. À reprendre pour R10 | oui, pour R10 |
| Chercheur UX | maquette, parcours | en retard, connu. Aucun utilisateur vu | la maquette, oui. Les entretiens, avant l'incrément 2 |
| DPO | [protection des données](protection-des-donnees.md) | rendu | le livrable, oui. Les réponses de l'ASBL, avant toute donnée réelle |
| Veilleur réglementaire | [conformité](conformite.md) | rendu | oui. Sa fiche demande au PO de confirmer la licence, `AGPL-3.0-only`, avant le code |
| Testing engineer | [pertinence des tests](pertinence-des-tests.md) | rendu, CONCERNS, rien de bloquant | oui, C14 à reprendre |
| AppSec, Pentester, Veilleur mutants | preuves, essais, catalogue | rendus en avance | non : Foyer les attend en phase G |
| **Stratège produit-marché** | marché, test du besoin | brief, § 5 bis. Rien n'est vendu | une ligne « sans objet » suffit |
| **Chef de projet** | plan et jalons | **manque** | **oui**, entre le PASS et le code. Les huit étapes et les incréments en font déjà la base |
| **Estimateur** | coût et capacité | **manque** : jours comptés, ni rythme, ni date, ni coût | **oui**, avec les coupes. Il se corrige après l'epic 0 |
| Juriste contrats | sous-traitance, réversibilité | manque | non : avant toute donnée réelle |
| Platform engineer | objectif de service | pas chiffré, chez Sluis | non : avant la première recette |

Il faut aussi, avant la 0.1 : la signature de l'ADR 0072, dont 0.9 et 0.11 dépendent ; la réponse du PO sur les amendements des 27 et 28 décembre ; la
révision de `kit-actix` à figer ; l'endroit où compiler et jouer les mutants.

## Stories

- **Ordre et dépendances** : justes.
- **« Agent IA Ready »** : oui pour ce qui a été lu, sauf 4.26, 5.3, 5.26 et 6.39, à cause de R10. La 5.27 en dépend.
- **En attente d'une réponse** : 6.40, 6.41 et 6.42. C'est écrit chez elles.
- **Incrément 0** : prêt, une fois levées les conditions ci-dessus. Aucun outil n'a encore tourné, Opengrep sur du Rust compris.
- Les stories ne recopient pas tous leurs mutants : le catalogue fait foi. C'est un choix écrit.

## Estimation

**L'unité est la même par story.** Le brief compte « une demi-journée à une journée par story », en jours de supervision humaine. Les stories comptent 0,5, 0,75
ou 1 jour, sans dire de qui : c'est à préciser. Le brief dit 38 à 75 jours, avec une alerte à 60 : « Au seuil, on revoit le périmètre ».

| | Jours |
|---|---|
| Haut du brief | 75 |
| Alerte du brief | 60 |
| Stories | 155,5, soit 2,6 fois l'alerte |
| Avec un cinquième de réserve | 186,6 |

Les incréments 0 et 1 font à eux seuls 71 jours. Les 65 essais d'intrusion ne sont pas comptés, et leur durée n'est estimée nulle part.

### Coupes possibles

Le PO choisit. Rien n'est tranché ici. Jours sans réserve. Le PRD, le contrat et les tests des stories voisines sont à reprendre à chaque coupe : ce travail
n'est pas compté.

| | Ce qu'on retire | Stories | Jours | Ce qu'on perd | Risque légal |
|---|---|---|---|---|---|
| A | Jouer les mutants déclarés | 0.9, 0.11 | 1,75 | la preuve automatique que les tests voient un défaut. Le défaut se remet à la main, story par story | aucun. Plus de risque de défaut caché |
| B | Lire l'ACP à une date passée | 6.6 | 0,75 | une vue. Les actes et leurs dates restent lisibles | faible |
| C | Garder les observations des occupants dans KoproGo | 4.22, 4.23 | 1,5 | la note à l'écran. L'observation se lit en séance, sur papier | faible, si un rappel le dit : la loi demande de les communiquer à l'assemblée (3.89 § 5, 6°). Moins de données gardées |
| D | Adapter la durée des votes à chaque litige | 4.28, 4.33 à 4.35 | 3 | une durée fixe, plus longue, remplace le calcul. Un procès plus long perd la preuve | moyen : durée à justifier devant l'ASBL |
| E | Calculer les frais d'un procès | 5.26 à 5.29, 6.39 | 3,75 | les parts ne suivent plus le jugement. R10 sort du code, pas de la loi | **élevé** : qui gagne ne doit rien payer (3.92 § 9). Il faudrait un autre moyen de le dispenser |
| F | Les corrections rares d'une vente ou d'un lot | 6.14, 6.24, 6.25, 6.26, 6.33, 6.38 | 5 | une vente mal confirmée, un lot divisé ou un lot neuf ne se corrigent plus dans KoproGo | **élevé** : mauvais titulaire ou mauvaise part, donc convocation et argent faux |
| G | Le dossier du notaire dans KoproGo | 6.4, 6.5, 6.35, 6.9 | 3,25 | le syndic rassemble et envoie lui-même | moyen : ses délais restent, de quinze et trente jours (3.94). La 6.10 part de ce dossier : à réécrire |

- **Les coupes A, B et C** sont les moins risquées : 4 jours. Avec D, 7 jours.
- **Toutes ensemble** : 19 jours. Il en reste 136,5. **Aucune coupe ne ramène au brief.**
- Des stories gardées attendent des stories coupées : 4.12, 4.29, 4.30, 4.31, 6.4 et 6.39 pour C et D ; 5.11 et 6.7 pour E, F et G. Leurs textes changent aussi.

**Livrer en plusieurs fois** fait plus que couper :

| Livraison | Jours cumulés | Ce qui manque alors | Risque |
|---|---|---|---|
| Incréments 0 et 1 | 71 | assemblées, comptes, ventes | aucun acte de gestion : un essai, pas un outil de syndic |
| Avec l'incrément 2 | 98,25 | comptes et ventes, tenus ailleurs | deux outils, donc des écarts. À dire à l'ACP |
| Avec l'incrément 3 | 121 | fin de mandat, ventes, ACP sans syndic | **élevé** dès qu'un mandat finit ou qu'un lot se vend |
| Tout | 155,5 | rien | |

**Repousser toutes les ventes** retire 26 stories et 22,5 jours. Mais un lot vendu garderait l'ancien titulaire : convocations, votes et appels partiraient à la mauvaise
personne. À ne faire qu'avec un pilote sans vente en vue, et un retour prévu.

**L'autre choix** est d'accepter 155,5 jours, de changer le seuil d'alerte par écrit, et de mesurer après l'epic 0.

## Questions pour le PO

1. Quelles coupes, ou quel nouveau seuil d'alerte ?
2. La coupe de l'incrément 1 en huit étapes convient-elle ?
3. Devis unique sans motif : avertir, ou garder D14 ?
4. ACP sans syndic : comment retenir les votes quand une action est introduite ?
5. Démolition motivée : avertir, ou retirer cette nature de la 0.1.0 ?
6. P-1 à P-6 du DPO et V-1 à V-7 de la conformité. Seule V-1, la licence, est demandée avant le code.
7. Qui répond pour l'ASBL si elle n'existe pas encore ?
8. ADR 0072 et amendements des 27 et 28 décembre : signer, changer ou refuser.

R10 n'est pas une question : la loi est claire.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. « Gagner » reste à définir (R10) |
| 2. SOLID | Rien à redire dans ce qui a été lu |
| 3. Traçabilité | Complète |
| 4. Hexagonale | Sens des modules tenu |
| 5. Glossaire vers code | Présent. `role` et `dispenses_des_frais` ne sont pas définis |
| 6. BDD | Treize parcours |
| 7 et 7 bis. Tests | Quatre classes partout, relues par le Testing engineer. Un trou : R10 |
| 7 ter. Contrat | Écrit, 80 routes, exemples présents |
| 8. Readiness | Scrum : oui, une fois R10 fermée. Nexus et SAFe : sans objet. ITIL : objectif de service pas chiffré |
| 9. Agent IA Ready | Oui, sauf les stories de R10. Trois stories trop pleines |

## Gates

Joués par la session principale sur une copie propre de `09915cfd`, pas par le Validateur : `secrets` et `conception`, code 0 aux deux, 303 tests. Le gate
`maquette` n'a pas été joué ici. `PROJET.md` le dit rouge, et c'est attendu.

## Non vérifié

- Lus par extraits : sécurité, matrice, preuves, tests d'intrusion, plan des vulnérabilités, ADR 0064 à 0070, PRD hors FR-004, 008, 023, 026, 027, 042 et 045, et la plupart des
  stories. Les scripts ont compté toutes les stories, mais ne jugent pas leur sens.
- Les 362 mutants et les 231 preuves n'ont pas été jugés un à un.
- La loi : seuls les articles 3.88 et 3.92 ont été relus à la source. Le reste vient du registre.
- La maquette, Kongruenz, Sluis et `kit-actix` n'ont pas été relus.
- Les tailles des stories sont jugées à la lecture. Rien n'est mesuré, rien n'est éprouvé en marche.

## Pour arriver au PASS

1. Fermer R10 dans les documents cités.
2. Dire « sans objet » pour le stratège. Prévoir le plan et l'estimation, avec les coupes que le PO choisit.
3. Une relecture limitée à R10 et aux coupes choisies suffit. La maquette suit, puis l'accord écrit du PO.

## Décisions du PO, D1 à D14

Reprises du premier rapport, car d'autres documents y renvoient. Le PO a suivi toutes ces recommandations le
2026-12-24.

**Remplacées depuis.** Le 2026-12-27, le PO a décidé qu'un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre
le dossier (M2, M3). Cette décision remplace D10, et la première phrase de D5. D14 est adoucie par délégation : le PO ne l'a pas encore
confirmé (remarque 7). La table garde le texte du 2026-12-24.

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
