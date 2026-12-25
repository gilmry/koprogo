# Validation croisée de la 0.1.0

- **Date** : 2026-12-25, sur le commit `5b1d113c`
- **Par** : un agent neuf, chargé de réfuter (persona 05 de Foyer). Il n'a rien écrit de ce qu'il relit
- **Statut global** : **CONCERNS**. Pas de PASS : il reste une réfutation, R6
- **Score de traçabilité** : 96 sur 100. Le seuil est 80
- **Avant ce rapport** : FAIL sur `4b9c9277`, puis CONCERNS sur `3b30a7a2`, 92 sur 100, cinq réfutations. Celui-ci les
  remplace. L'historique git les garde

**Peut-on coder la 0.1.0 sans rien inventer ? Presque.** Les cinq réfutations d'avant sont fermées. Il en reste une : une
vente confirmée après la clôture de l'exercice où elle a eu lieu. Elle touche les stories 5.9, 6.11, 6.12, 6.13 et 6.14.

Pourquoi CONCERNS et non FAIL : la fiche réserve FAIL au contrat absent. Il est présent et lisible.

## Score

| Passage | Compte | Points sur 25 |
|---|---|---|
| Brief vers PRD | 6 capacités sur 6 | 25 |
| PRD vers architecture | exigences toutes citées ; vente et clôture butent sur R6 | 24 |
| PRD vers stories | exigences toutes citées, même réserve | 24 |
| Quatre classes de tests | présentes dans les 82 stories ; le cas de R6 manque, quelques `@negative` ne disent pas « refusé » | 23 |

Les citations sont complètes. Les points retirés sont un jugement, pas une mesure.

## Réfutation

### R6. Une vente confirmée après la clôture de son exercice

- **Preuve** : seul un brouillon empêche de clore (C19, FR-035, refus 422 de la clôture). Un exercice clos ne reçoit plus
  rien (contrat, même route). Or les effets d'une vente confirmée « sont datés de l'acte » (contrat, route des
  détentions), et les charges ordinaires se partagent au jour de la jouissance (C8, C13). Rien ne dit quoi faire si ce
  jour est dans un exercice déjà clos. Ni le modèle, ni le PRD, ni l'architecture, ni l'ADR 0070, ni les stories ne citent
  ce cas. Ils traitent un autre cas : un acte du 15 février 2028, avant la clôture de 2027.
- **Exemple** : lot A2, 160 quotités sur 1 000. En 2027, 1 920,00 € appelés hors réserve et 1 760,00 € de charges, tout est
  payé. Acte et jouissance le 15 juin 2027. Le syndic clôt le 15 mars 2028. La vente est confirmée le 20 mars.

  | En € | Nadia porte | Ida porte |
  |---|---:|---:|
  | Ce que veut C13 : 165 et 200 jours sur 365 | 795,62 | 964,38 |
  | Ce qui arrive : l'écart de 160,00 € va tout entier à Nadia, puis 960,00 € d'appels passent à Ida | 800,00 | 960,00 |

  L'écart est petit ici, parce que les charges suivent les appels. Il grandit avec un excédent plus fort ou une grosse
  facture d'un seul semestre. Au cas 7 de FR-043, un acte conservatoire du 20 mai après un compromis, les 80,00 € sont
  réclamés à Nadia au lieu d'Ida.
- **Effet** : la mauvaise personne paie, contre C13. L'égalité de C19 tient : aucun contrôle ne le voit. Après la
  confirmation et la clôture, plus rien ne se corrige dans le produit.
- **Même trou** : un acte rectificatif daté dans un exercice clos (6.14). Et une jouissance d'un autre exercice que
  l'acte : aucun texte ne dit si elle peut venir avant.
- **Correction la plus simple** : refuser de clore tant qu'un constat attend sa confirmation, si son acte ou sa jouissance
  tombe dans cet exercice ou avant. Puis dire ce que devient un acte appris seulement après la clôture : refus dit, ou
  effet porté dans le plus ancien exercice ouvert.
- **À corriger par** : Analyste (C8, C19, C20), Product Manager (FR-035, FR-043, contrat, exemple chiffré), Architecte
  (architecture, ADR 0070, gate), Scrum Master (5.9, 6.11, 6.12, 6.14). À confirmer par un comptable.

## Les cinq réfutations d'avant

| | Sujet | État | Où |
|---|---|---|---|
| R1 | Facture validée mais impayée | fermée | C19, FR-032, FR-035, ADR 0070, stories 5.4, 5.5 et 5.9, `dettes_centimes` |
| R2 | Vente entre la fin de l'exercice et sa clôture | fermée | C8, FR-043, ADR 0070, stories 5.17 et 6.11, `roulement_permanent_centimes` |
| R3 | Frais extraordinaires à la vente | fermée | C13, treize cas de FR-043, stories 6.10 et 6.13, `compromis_le`, `assemblees_avant_acte` |
| R4 | Coordonnées trop montrées | fermée | schémas `Acquereur` et `PointDeRequete`, matrice, sécurité, stories 2.4, 4.3, 6.10 et 6.12 |
| R5 | Base de la réserve minimum | fermée | C2, FR-016, FR-030, story 5.16, `reserve_minimum_origine` |

## Les quinze remarques d'avant

Quatorze sont fermées. La 11 l'est en partie : sur les onze défauts que le gate laissait passer, il en refuse dix.
Reste C8, « après la dernière clôture » changé en « à la fin de l'exercice ».

## Remarques

| | Constat | Persona |
|---|---|---|
| 1 | Mandat échu ou pas de syndic : personne ne peut constater un acte de vente. L'acheteur n'est donc pas inscrit pour l'assemblée qui nomme le syndic. La limite n'est écrite nulle part | Analyste, Product Manager, un juriste |
| 2 | Reprise corrigée après une vente ou une clôture : rien ne dit ce que devient le roulement déjà rendu | Analyste, Product Manager |
| 3 | Le gate laisse passer huit défauts de prose ou de droit (liste plus bas). Le premier à fermer : un rôle de trop sur une écriture de la matrice | Architecte |
| 4 | FR-045 : « un geste n'est pas refait : le service ne rouvre pas ». L'architecture repose sur ce que l'exploitant déclare. Écrire « n'est pas confirmé » | Product Manager |
| 5 | Première administratrice : un courriel déjà pris, ou une création relancée après un ajout pas encore activé, n'ont pas de résultat écrit | Product Manager, Architecte |
| 6 | Stories 1.14, 1.16 et 6.11 très chargées, 6.12 chargée. Une découpe est conseillée. 5.6 et 6.13 tiennent | Scrum Master |
| 7 | Quelques `@negative` citent un cas sans écrire « refusé » | Scrum Master |
| 8 | « Seconde validation » désigne deux rapports selon le document. Citer le commit | Scrum Master |

## Grille de la fiche

| Section | Avis |
|---|---|
| 1. DDD | Glossaire et contextes stables. Invariants codables, sauf C8 et C19 dans le cas de R6 |
| 2. SOLID | Rien à redire dans l'architecture |
| 3. Traçabilité | Complète en citations |
| 4. Hexagonale | Sens des modules tenu, serveur et écran |
| 5. Glossaire vers code | Présent |
| 6. BDD | Flux critiques couverts, sauf R6 |
| 7. TDD et 7 bis | Quatre classes par exigence et par story. Un défaut à remettre partout |
| 7 ter. Contrat | Fichier présent, 80 routes, exemples conformes. Il manque un refus à la clôture (R6) |
| 8. Readiness | Ordre et prérequis tenus. Une seule équipe : Nexus et SAFe hors sujet |
| 9. Agent IA Ready | Oui, sauf 5.9, 6.11, 6.12, 6.13 et 6.14 |

## Ce qui a été rejoué

- `bash harness/ci.sh` sur `5b1d113c` : vert, 186 tests du gate.
- Les montants du modèle, du PRD et des stories, à la main : tous justes.
- Les 82 stories, lues une par une : tailles, quatre classes, résultat des `@edge`, ordre et prérequis.
- Vingt-sept défauts remis un par un dans une copie, supprimée depuis, témoin vert d'abord. Dix-neuf refusés, huit
  acceptés à tort :
  - matrice : un copropriétaire inscrit les titulaires d'un lot ; le syndic poste l'adresse corrigée ;
  - architecture : le syndic poste l'avis d'un accès fermé ; une trace gardée deux ans au lieu de cinq ;
  - modèle : le roulement permanent « contient » l'écart non clos ; C8 « à la fin de l'exercice » ;
  - contrat : l'exemple de refus « constat absent » retiré ;
  - story 5.9 : 1 000,00 € et 1 600,00 € échangés.

## Non vérifié

La loi n'a pas été relue à la source. Aucune mesure, aucun code. La maquette, le début du brief (§ 1 à 9), les parcours,
le registre des normes et les ADR 0062 à 0067 n'ont pas été relus en entier. Ce qui attend un comptable, un juriste ou le
PO n'est pas compté comme défaut quand le document tranche en attendant.

## Recommandations

1. Corriger R6 dans l'ordre : modèle, PRD, contrat, architecture, stories.
2. Ajouter son exemple chiffré au gate.
3. Rejouer une validation limitée à R6 et à ce qu'elle change. L'accord du PO vient après un PASS.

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
