# Validation croisée de la 0.1.0

- **Date** : 2026-12-27, sur le commit `169e4f1c`
- **Par** : un agent chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Une réfutation ouverte, R9. Trois rôles que Foyer demande avant le code n'ont pas rendu
  leur livrable
- **Score de traçabilité** : 100 sur 100. Il compte des liens. Il ne dit pas que les règles sont justes : le même score cache R9
- **Remplace** le PASS du 2026-12-26 (98, sur `fd08707e`), qui ne vaut plus. L'historique git garde les rapports d'avant

**Peut-on coder la 0.1.0 sans rien inventer ? Presque.** Une règle ferait construire un refus que la loi ne porte pas (R9). Le
reste se code. Aucun code ne commence avant un PASS, puis l'accord écrit du PO.

Une réfutation est un défaut qui ferait construire un comportement faux, illégal, dangereux ou impossible. Le reste est une
remarque.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | 39 FR sur 39, et 30 SEC sur 30 | 25 |
| PRD vers stories | 39 FR sur 39, et 30 SEC sur 30 | 25 |
| Quatre classes de tests | 156 sur 156 au PRD ; présentes dans les 145 stories | 25 |

Aussi comptés, par un script jetable qui n'est pas dans le dépôt :

- 145 stories dans l'ordre de travail, sans doublon ni manque. Aucune n'attend une plus tardive. Aucun cycle ;
- 80 points d'API, chacun avec une story et une ligne dans la matrice. Aucune réponse JSON sans exemple ;
- 206 mutants, tous « prévu ». Chacun est cité par sa story, avec son test. Cinq au plus par exigence. SEC-026 seule n'en a pas : un
  gate la tient (0.8) ;
- 107 règles au modèle. K2 et K3 ne sont pas citées seules au PRD, qui les met hors de la 0.1.0. 78 règles n'ont pas de mutant à leur
  numéro : c'est une indication, un mutant FR ou SEC peut les toucher.

## Réfutation

### R9 : KoproGo refuse le syndic élu par une assemblée tombée après le mandat

**Où** : modèle, T10 (l. 178 à 185) et M2 (l. 222 à 225) ; PRD, FR-004 (l. 486 à 490 et 546) ; architecture (l. 629) ; sécurité
(l. 1036) ; ADR 0065 (l. 460 à 464) ; contrat, `POST /acps/{acp}/titres`, exemple « assemblee_apres_le_mandat » (l. 2286) ; story 1.36.

**Le cas.** Le mandat de Bruno finit le 31 mars 2028. Il a convoqué à temps, en fonction. L'assemblée se tient le 12 avril et élit
Claire. Personne n'attaque. KoproGo refuse le titre de Claire. Il le refuse encore un an plus tard.

**Pourquoi c'est un défaut :**

1. **Le registre dit le contraire.** « Elle reste valable si nul ne l'attaque dans les quatre mois » : Cour de cassation, 18 septembre
   2017 ([normes](../domaine/normes.md), l. 287). Même irrégulière, la décision vaut jusqu'à ce qu'un juge l'annule. G15 et les questions
   16 et 49 du modèle suivent cette règle. Celle-ci, non.
2. **La règle n'a pas de source.** Le modèle réserve « Bloquer » à une règle « claire et sourcée », et l'outil cite l'article (l. 72).
   Ici, l'exemple du contrat ne cite aucun article. L'Analyste écrit n'avoir trouvé aucune source, ni pour, ni contre. Ma recherche du
   27 décembre donne le même résultat. La loi interdit au syndic échu d'agir. Elle ne dit pas que l'assemblée ne peut plus siéger.
3. **L'effet est grave.** Une ACP qui a élu son syndic reste sans syndic dans KoproGo : ni paiement, ni appel. Il lui faut une seconde
   assemblée ou un juge.
4. **Le refus pousse à une fausse déclaration.** Il suffit de dire que d'autres ont convoqué, et le titre passe.

**La même question touche la phrase voisine** (T10, « Déduit de M2 ») : l'assemblée convoquée par un syndic déjà échu. Là, des juges
de paix ont annulé, mais sur demande. Le doute est plus fort, la conséquence est la même : avertir, pas bloquer.

**Ce choix n'est pas du PO.** Il a décidé que le syndic échu n'a plus de pouvoir. Le refus du titre est « décidé par délégation ». Aucune
question du § 13 ne le porte, donc aucun professionnel ne le verra.

**Correction proposée** : passer les deux cas au niveau « Avertir », dans le cas « titre_de_syndic » qui existe déjà, avec sa trace.
Ajouter une question du groupe B. Le jour et le convocateur restent demandés et relus. La tenue de la séance dans KoproGo par un syndic
échu reste refusée : cela suit la loi. **Le PO tranche.** Rôles : Analyste, puis Product Manager, Architecte, Architecte sécurité,
Scrum Master, Veilleur mutants (M-R-M2-1 à 3).

R1 à R8 restent fermées.

## Rôles que Foyer prévoit

Liste dressée depuis `Gouvernance-emboitee.md`, `personas/` et `bmad/`, sans suivre `PROJET.md`.

### Demandés avant le code

| Rôle (phase) | Livrable attendu | Fichier | État |
|---|---|---|---|
| Analyste (A) | brief | `product-brief.md`, modèle, normes | rendu |
| Chercheur UX (A, B) | parcours, maquette, retours d'utilisateurs | maquette, `parcours.json` | **en partie** : aucun utilisateur réel vu. Trois entretiens sont prévus avant l'incrément 2 |
| **DPO** (A, C) | registre des traitements ; analyse d'impact, ou la raison de ne pas en faire | aucun | **manque** |
| **Veilleur réglementaire** (A) | fiche de conformité : textes applicables, niveau CyFun et pourquoi | aucun. `normes.md` couvre la copropriété seulement | **manque** |
| Stratège produit-marché (A) | marché, test du besoin | brief, § 5 bis | sans objet si rien n'est vendu. **À écrire** : personne ne le dit |
| Product Manager (B) | PRD | `prd.md` | rendu |
| **Testing engineer** (B) | scénarios d'acceptation, vus par un autre que leur auteur | aucun, ni journal | **manque** : les quatre classes existent, écrites par le Product Manager et le Scrum Master |
| Architecte (C, D) | architecture, contrat, ADR | `architecture.md`, OpenAPI, ADR 0062 à 0072 | rendu. L'ADR 0072 attend la signature du PO |
| Architecte sécurité (C, D) | menaces, flux, exigences | `securite.md` | rendu |
| Platform engineer (D) | objectif de service | aucun chiffre. L'ADR 0071 dit ce que Sluis garantit | **en partie** : chez Sluis, pas chiffré ici |
| Scrum Master | stories | `stories/` | rendu |
| Validateur (F) | ce rapport | `validation.md` | rendu |

AppSec, Pentester et Veilleur mutants ont rendu leur plan, plus tôt que Foyer ne le demande. Le plan de vulnérabilités garde des points
« à convenir » avec Sluis et l'ASBL.

### Entre le PASS et le code (E, F)

| Rôle | Livrable | État |
|---|---|---|
| Chef de projet | plan et jalons, validés par le PO | pas fait, attendu à ce moment |
| Estimateur | coût et capacité | un budget d'avant les 145 stories (remarque 5) |
| Juriste contrats | conditions, réversibilité, sous-traitance | pour un produit vendu. À trancher aussi pour un hébergement par l'ASBL, avant toute donnée réelle |

### Plus tard (G, H)

Lead developer, testeur exploratoire, mainteneur sécurité, support, growth, CSI. Nexus et RTE seulement avec plusieurs équipes.

## Règles suivies de bout en bout

| Sujet | Jugement |
|---|---|
| Syndic échu, révoqué ou démissionnaire | concorde partout. Fin le 31/03/2028 : lecture jusqu'au 29/06, fermée le 30/06. Fin le 31/03/2027 : remise due le 30/04, lecture jusqu'au 29/06 |
| Effacement retenu, reconduction | concorde. La personne peut toujours se libérer : elle explique ce qui manque |
| Titre né d'une assemblée | les textes concordent entre eux. La règle est R9 |
| PV corrigé | concorde : ancien texte refusé, 409 `etat_change`, « pv_perime » |
| Trois niveaux | six avertissements, mêmes routes partout. R9 bloque sans source |
| Écriture corrective | montants refaits, tous justes. Vente du 15/06/2027 apprise après la clôture : 1 012,38 € (1 008,00 et 4,38) |
| Dette choisie | juste : 504,00 € payés sur l'appel, 25,00 € restent dus ; sans choix, 25,00 et 479,00 |
| Vente corrigée | juste : jouissance au 1er juillet, 872,77 moins 795,62 font 77,15 € |
| Homonymes, quota et débit, appareil reconnu | concordent dans ce qui a été lu. 90 et 10 échecs font bien 100 |

## Remarques, par rôle

**DPO, à faire tenir avant le PASS suivant**

1. Aucun texte ne dit la finalité, la base légale, le responsable du traitement ou s'il faut une analyse d'impact. Le PRD dit de sa règle
   d'effacement « RGPD, à relire à la source » (l. 2551). Des morceaux existent : durées dans l'architecture, partage avec Sluis dans le
   plan de vulnérabilités, qui laisse le responsable « à convenir ».
2. **Aucune story, aucun écran n'informe la personne inscrite** : qui garde ses données, pourquoi, combien de temps, quels droits. Le RGPD
   le demande (articles 13 et 14), et c'est l'administratrice qui inscrit les gens, pas eux. L'ACP peut le faire hors du produit : ce n'est
   donc pas compté comme réfutation. Mais il faut le décider avant de figer les écrans.

**Veilleur réglementaire**

3. Écrire la fiche : RGPD, NIS2, Cyber Resilience Act, accessibilité, règlement sur l'IA. Dire pour chacun s'il s'applique, et pourquoi.
   « Essential » est posé sans raison écrite.

**Testing engineer**

4. Relire les scénarios du PRD et les règles sans mutant à leur numéro. L'ADR 0072 compte déjà sur ce rôle.

**Estimateur, puis PO**

5. Le brief (l. 434 à 436) prévoit 38 à 75 jours, avec une alerte à 60. Les 145 stories font 124 jours, 148,8 avec la réserve. Les deux
   mesures ne comptent peut-être pas la même chose (supervision, travail) : le dire. Si c'est la même, l'alerte est déjà dépassée.
6. L'incrément 1 fait 62 stories. Une coupe plus petite, montrable plus tôt, est à proposer.

**Agent qui conduit la phase A**

7. `PROJET.md` est en retard : il dit les stories à reprendre, 132 stories, le contrat à reprendre, deux exigences sans story. C'est fait :
   145 stories, SEC-029 et SEC-030 placées. `AGENTS.md` (l. 32) dit douze parcours, il y en a treize.
8. Les rôles qui manquent ne sont nommés nulle part. Les ajouter à la liste des livrables, même « sans objet ».
9. Chaque livrable doit porter une signature humaine : date, nom, rôle, version. Sécurité, preuves, essais et plan de vulnérabilités ne
   l'ont pas encore.

**Architecte**

10. Changer le représentant d'une société syndic laisse l'ACP sans syndic entre deux gestes. La limite est écrite. Le PO doit savoir que,
    pendant ce temps, rien ne se paie.
11. Une seule administratrice ne suffit pas à sortir d'un PV signé et pas déposé au départ du syndic. C'est écrit. À dire à toute ACP
    qui s'inscrit.

**PO**

12. Le groupe C attend les réponses de l'ASBL. Son état est « à vérifier ». Rien ne dit qui répond si elle n'existe pas encore.

La maquette est en retard, c'est connu. Ses trous n'ont pas été relus un par un ici.

## Droits et lectures que le PO n'a pas vus un par un

Les textes distinguent bien « PO » et « délégation du PO ». Trois lectures lui seront déjà posées : jour et convocateur, homonymes, vente
corrigée. Il reste, par délégation :

| Quoi | Où |
|---|---|
| Le syndic sortant lit, après 90 jours, la sorte de ce qui manque ; pendant 90 jours, il désigne des pièces de l'ACP | M3 |
| La trace d'un avertissement se lit par tout lecteur de l'acte | matrice, l. 331 |
| Vendeur et acheteur lisent l'exercice clos corrigé, leur ligne, les anciennes et les bonnes dates | C8, C19 |
| Ce que doivent les lots, avoirs déduits, à qui lit les totaux | FR-034 |
| Le retard d'un dossier de vente, à qui en lit les dates | FR-043 |
| Syndic en fonction et qui tient la séance : dépôt sans part, et réserve de place | FR-040 |
| La liste donnée à la fermeture d'un accès part de l'ouverture de cet accès | S5 |

Plus anciennes, acceptées comme base de travail mais pas marquées « gardée » dans la matrice : l'administratrice lit l'adresse et le
courriel d'un acquéreur ; le syndic voit la fiche retenue après confirmation ; il relit seul les anciens constats et les motifs ; qui
tient la séance relit les votes jusqu'au PV transmis.

## Stories de l'incrément 0

Prêtes, dans cet ordre : 0.1, 0.8, 0.11, 0.2, 0.3, 0.4, 0.9, 0.5, 0.6, 0.7, 0.10. Critères, dépendances et quatre classes sont là. Il
manque à qui commence la 0.1 :

1. un PASS, puis l'accord écrit du PO ;
2. la signature de l'ADR 0072, dont 0.8, 0.9 et 0.11 dépendent ;
3. la révision de `kit-actix` à figer : `PROJET.md` note `dc4aa91` comme « lu », pas comme choisi ;
4. un essai des outils : aucun n'a tourné. Si Opengrep ne tient pas une règle en Rust, 0.8 change.

Le format de preuve de Kongruenz n'est pas fixé. 0.5 peut commencer, mais aucune donnée réelle n'entre avant.

## Ce que les textes disent de l'état

Vrai : rien n'est codé, aucun test, essai ni mutant n'est joué, aucun professionnel n'a relu, l'accord pour le code n'est pas donné.
Aucun texte trouvé ne dit l'ASBL fondée. Le mot « organisation » n'est ni dans le contrat, ni dans les stories, ni dans les parcours. Il
ne sert ailleurs qu'à l'interdire.

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Une règle non sourcée bloque (R9) |
| 2. SOLID | Rien à redire dans ce qui a été lu |
| 3. Traçabilité | Complète |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent, noms neufs compris |
| 6. BDD | Treize parcours |
| 7 et 7 bis. Tests | Quatre classes partout. Pas relues par un testing engineer |
| 7 ter. Contrat | Écrit, 80 routes, exemples présents, jamais renvoyé à la génération |
| 8. Readiness | Scrum : oui. Nexus et SAFe : sans objet. ITIL : objectif de service pas chiffré |
| 9. Agent IA Ready | Oui, sauf 1.36, et ce qui en dépend, jusqu'à la réponse à R9 |

## Non vérifié

- Pas lus en entier : PRD (FR-010 à 033, 041, 046 et 050 par extraits), architecture et sécurité (parties changées et extraits),
  preuves, tests d'intrusion, plan de vulnérabilités, ADR 0066 à 0070, la plupart des stories des epics 1 à 6.
- `bash harness/ci.sh` n'a pas été lancé ici : la session principale le joue à part.
- La loi n'est pas relue à la source, sauf la recherche faite pour R9. L'arrêt de 2017 est cité d'après le registre, pas relu. Les
  articles 13 et 14 du RGPD sont cités de mémoire.
- La maquette, la vitrine, Kongruenz et Sluis n'ont pas été relus. Rien n'est éprouvé en marche.

## Pour arriver au PASS

1. Le PO tranche R9, puis les documents cités suivent.
2. Le DPO, le veilleur réglementaire et le testing engineer rendent leur livrable. Le stratège est dit « sans objet », ou fait.
3. `PROJET.md` dit l'état réel.
4. Une relecture ciblée suffit ensuite. Viennent alors le plan, l'estimation et l'accord écrit du PO.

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
