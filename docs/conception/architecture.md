# Architecture : KoproGo 0.1.0

- **Statut** : texte du 2026-12-24 (`e2252b45`) signé par @gilmry ce jour-là. Modifié depuis, surtout par délégation. Le
  2026-12-26, @gilmry a accepté ces changements **comme base de travail**. Les avis attendus
  suivent le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas
  accordé. Voir [ce que l'accord couvre](#ce-que-laccord-du-po-couvre)
- **Date** : 2026-12-24
- **Vient de** : [PRD](prd.md), [modèle de domaine](../domaine/modele-de-domaine.md),
  [contrat d'API](../../openapi/koprogo.openapi.json)
- **Archétype** : application complète (écran et serveur) qui garde un état
- **Décisions** : ADR [0062](../adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) à
  [0071](../adr/0071-livraison-a-sluis.md), résumées en section 13

## Ce que l'accord du PO couvre

**Accepté par le PO le 2026-12-24** :

- le texte de cette page au commit `e2252b45`, le seul que le PO a signé ;
- ensuite, des décisions, inscrites dans [`PROJET.md`](../../PROJET.md) : la matrice des rôles avec ses quatre droits et la règle
  S6, D1 à D14, et trois droits (l'administratrice confirme une délégation, et lit l'acte de vente à confirmer ; un copropriétaire
  dépose sa requête signée). L'accord porte sur ces décisions, pas sur le texte qui les écrit ici.

**Décidé par le PO le 2026-12-26** :

- **gardé** : qui prépare un titre ne le confirme pas (T10) ; les
  [vingt lectures](matrice-des-roles.md#lectures-gardées-par-le-po) et les
  [cinq précisions](matrice-des-roles.md#précisions-de-lectures-gardées-par-le-po) ; les pièces des comptes, relevés bancaires
  compris, lues par le conseil, le commissaire et le comptable externe (T9, M22) ; l'exercice clos jamais rouvert et la reprise
  figée (C8, C19) ; le remboursement d'un avoir (C19) ; la commande du serveur (S5) ;
- **supprimé** : le délai imposé à un nouveau titre de syndic avant son premier constat (C8). Un syndic en fonction constate dès que
  son titre est inscrit ;
- **accepté comme base de travail** : tout le reste des changements décidés par délégation, dans cette page et dans les ADR. Le PO ne
  les a pas validés un par un, et peut revenir sur chacun.

**Réserves** : elles suivent le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand), décidé par le PO le
2026-12-27, qui dit qui répond et avant quel moment. Les points sont au [§ 15](#15-ce-qui-reste-ouvert).
**Le passage au code n'est pas accordé** : il demande un accord séparé.

**Changé le 2026-12-27**, après cet accord : fin des pouvoirs du syndic échu, écriture corrective, dette choisie, avertissements, effacement après la
remise (§ 2, 4, 5, 7, 9 bis et 12). Les règles sont du PO, leur forme est décidée par délégation.
Puis KoproGo obéit : avertissements groupés, mentions, cinq cas de refus, titre d'un syndic élu « sans quorum » ou « selon le PV » (§ 4, 5, 7 et 11). Le principe et
ce titre sont du PO, la forme est décidée par délégation.
Puis, par délégation : lecture du dossier fermée après quatre-vingt-dix jours, jour et convocateur relus, homonymes, PV périmé, appareil reconnu,
origine, délais, parts et réserves, chiffrement des pièces, documents (§ 2, 4, 5, 7 à 10).

Sections changées par délégation, de `e2252b45` à `9fe26224` :

| Section | Depuis l'accord | Commits |
|---|---|---|
| 2. Domaine | changée | `6e26b186`, `51479420` |
| 2. Quand l'argent compte | nouvelle | `51479420`, `b281dd2c`, `fc63849d` |
| 2. Qui peut quoi | changée ; porte aussi des décisions du PO | de `4b9c9277` à `346b8721` |
| 3. Application | changée | de `6e26b186` à `b7e03cf2` |
| 4. Infrastructure du serveur | changée | de `6e26b186` à `67d95f2f` |
| 4. Des gestes d'une même ACP, l'un après l'autre | nouvelle | de `b281dd2c` à `bc79f12d` |
| 4. Six chemins particuliers | nouvelle | de `56d3c648` à `03a0b4ca` |
| 5. Écran | changée | `56d3c648`, `b7e03cf2` |
| 6. Infrastructure d'exploitation | changée | `56d3c648`, `d8746038` |
| 7. Intégration continue | changée | de `6e26b186` à `9fe26224` |
| 8. Surveillance | changée | `f5fd2473` |
| 9. Données gardées | changée | de `6e26b186` à `d8746038` |
| 9. Flux internes | changée | `f5fd2473` |
| 9. Flux externes | changée | `6e26b186`, `56d3c648`, `d8746038` |
| 9. Frontières de confiance | nouvelle | `6e26b186` |
| 9. Segmentation | nouvelle | `24d299f0` |
| 9. Le compte de l'ACP : les faits | nouvelle | de `6e26b186` à `03a0b4ca` |
| 9 bis. La commande du serveur, et ses six parties | nouvelle | de `51479420` à `bc79f12d` |
| 10. Menaces | changée | de `24d299f0` à `bc79f12d` |
| 11. Tests | changée | `4b9c9277`, `6e26b186` |
| 12. Du mot au code | changée | de `6e26b186` à `fc63849d` |
| 13. Décisions | changée | `6e26b186`, `56d3c648` |
| 14. Ce que la suite demandera | nouvelle | `6e26b186`, `56d3c648` |
| 15. Ce qui reste ouvert | changée ; c'était la section 14 | de `6e26b186` à `346b8721` |

Seules la section 1 et l'introduction de la section 9 sont restées telles quelles. Pour les voir :
`git diff e2252b45 9fe26224 -- docs/conception/architecture.md`. Le retrait du délai et les renvois aux exigences sont venus
après. Chaque ADR dit dans son en-tête ce que sa signature couvre.

## 1. Vue d'ensemble

Un seul programme, une base, cinq modules. Les dépendances vont vers le centre.

```
 navigateur ──► http ──► application ──► domain
                              ▲
                adapter ──────┘   PostgreSQL · preuve · clés · fichiers · courriel · horloge
```

Une demande suit toujours le même chemin :

```
 1. session          qui êtes-vous ?                         401
 2. service d'accès  quel titre, dans quel état, aujourd'hui ?  404 ou 403
 3. cas d'usage      ce titre permet-il cette action ?       403
 4. domaine          la règle est-elle respectée ?           422, avec l'article
 5. transaction      ouverte pour cette ACP seulement
 6. preuve           signée et écrite avec l'acte
 7. annonce          mise en file dans la même transaction
```

Si une étape échoue, rien n'est écrit.

## 2. Domaine

Rust pur : ni web, ni base, ni horloge, ni hasard. Les règles sont dans les constructeurs : un
objet invalide ne peut pas exister.

| Module | Objets principaux | Règles |
|---|---|---|
| `titres` | Personne, Titre, Mandat, Délégation, Preuve du syndic, Dépannage, table des capacités | T, M, S |
| `statuts` | ACP, ActeDeBase, Lot, Quotité, Détention, RèglePropre, Clé | B |
| `assemblee` | Assemblée, Point, Requête, Quorum, Majorité, Vote, PV, Décision, Jugement, Litige | G, A7, A8, C15 |
| `comptes` | Centimes, Compte de l'ACP, Budget, Contrat, Charge, Part, Appel, Mouvement, Exercice, Décompte de vente | C, sauf C7 et C15 |
| `dossier` | Pièce, Passation, Vente, Lien, lecture des annonces | A, C7, M5, M6 |

Sont communs aux cinq : `Acte` (brouillon, puis validé), `Fondement`, `PieceId`, `Avis` (ce qu'il faut
annoncer, et à qui), `Jour` (calendrier de Bruxelles) et `Refus` (numéro de règle, article, action possible).

Le sens des dépendances ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md)) :

```
 comptes ──► assemblee ──► statuts ──► titres
 dossier ──► les quatre autres
```

- **Le litige est dans `assemblee`.** Un jugement y produit les effets d'une décision (A7, FR-026). `comptes` y lit
  la partie adverse, le rôle de l'ACP dans la demande de départ et l'issue qui tient (C14, FR-027). Il en calcule la dispense : elle ne
  se saisit pas, ne se stocke pas et ne se lit pas ; `dossier` y lit la partie adverse, à qui il
  cache la correspondance (C15).
  - **Ce qui met fin à un litige** : un jugement, ou une fin sans jugement, désistement ou accord. Un seul acte en vigueur au plus. `issue` s'en
    déduit et ne s'écrit jamais à part. Un acte annulé ou remplacé reste lisible (A2).
  - **L'issue du litige et l'effet sur une décision se disent à part** (A7, C15). Aucun ne se déduit de l'autre. Un jugement qui ne cite que la décision
    ne termine aucun litige.
  - **Un jugement inscrit par un syndic partie adverse attend** l'accord d'une administratrice (Décidé par le PO le 2026-12-28, C15). `assemblee` le garde « à confirmer » :
    ni `issue`, ni une part, ni une décision, ni les votes retenus ne le lisent avant l'accord. Le détail est au § 4.
  - **Un litige mal inscrit se corrige par un second**, qui le remplace. Sa fin, ses jugements, ses pièces et ses frais se lisent avec le second.
  - **Le rôle et la réponse** (C15) : le rôle dit qui a fait la demande de départ, la réponse ce qu'elle devient. « sans_changement » termine le litige sans issue : il se
    lit toujours « termine_sans_issue », et la réponse à l'acte ne dit rien d'un litige d'avant.
  - **Un recours est un nouveau litige.** S'il cite celui d'avant, la dernière issue vaut pour toute la suite des recours ; tant que le recours n'en a pas, la précédente
    tient (C14). Ni une fin sans jugement, ni « sans_changement » n'est une issue. Son rôle est celui du premier litige de la suite, lu et jamais recopié : si ce litige est
    corrigé, il suit.
  - **Les charges d'un procès** (C14) : le lien est une ligne à part, entre une charge validée et un litige. La charge ne change pas. Il naît par la charge, à
    l'encodage, ou par le litige, à son inscription ou à son remplacement. Le second litige reprend toutes les charges du premier, sauf celles qu'il retire.
    Une charge n'a qu'un litige à la fois, sauf un recours qui cite le premier.
  - **Une décision attaquée** (C15, G17) : le lien est une ligne à part, entre une décision et un litige, facultative. La citer n'annule rien. Le second litige
    redonne sa liste entière : rien n'est repris du premier. `assemblee` y lit ce qui retient les votes notés.
  - **Une fin sans jugement** ne change la part de personne : `comptes` ne suit que l'issue d'un jugement (C14).
- **Une vente se joue dans `dossier`**, qui demande deux actes : à `comptes` le décompte (C8, C13) et les appels qui
  changent de mains, à `statuts` le nouveau titulaire, une fois l'acte confirmé. Chaque module écrit ses propres actes. Aucun
  ne connaît la vente.
- **Une décision antérieure** (A8) se reconnaît à une seule chose : la date de son assemblée, comparée à celle
  de l'inscription de l'ACP. Le type qui fonde un pouvoir ou une délégation ne peut pas en contenir une.

Quatre calculs n'existent qu'à un seul endroit : le **quorum** (FR-022), la **majorité** (FR-023), la
**répartition au centime** (FR-031) et **qui porte des frais extraordinaires** (C13).

### Quand l'argent compte

- **Une charge compte à sa validation** (C19). Au même instant, son fonds baisse et une dette naît. Le paiement éteint la
  dette et baisse la trésorerie. Il ne touche aucun fonds. Une charge payée ne s'annule pas : une note de crédit la corrige.
- **Le roulement permanent** est une part du roulement (C8). Il vaut ce que la reprise a inscrit, puis ce que laisse la
  dernière clôture. Lui seul sert de base à une vente. Un écart non clos, une avance de travaux ou un loyer reçu n'y
  entrent jamais. Aucun geste ne l'augmente en 0.1.0.
- **Ordinaire ou extraordinaire** se lit dans le fondement de la charge (C11, C13). Personne ne le choisit.
- **Deux jours dans une vente** : le roulement et le solde changent au jour de l'acte, les charges ordinaires se partagent
  au jour de la jouissance.
- **Une note de crédit suit la charge qu'elle cite** (C19). Elle en garde la date ou la période. Si cette charge est dans un
  exercice clos, la note reprend les parts gardées à la clôture : rien n'est recalculé, même si une vente a été apprise depuis.
  La somme des notes d'une charge ne dépasse jamais son montant. C'est vérifié sous le verrou de l'ACP.
- **Un fournisseur rend l'argent d'une charge d'avant la reprise** : de l'argent reçu sans lot, dans le plus ancien exercice
  ouvert (C16). Aucune charge n'est citée, aucun solde ne bouge.
- **Un exercice clos ne change jamais** (C8, C20). Ses charges, son écart et ses appels restent à qui était inscrit à la
  clôture. Le roulement change de main une seule fois, dans le plus ancien exercice ouvert.
- **L'écriture corrective fait la différence** (C19, FR-035). Une fonction pure du domaine la calcule : ce que l'exercice clos a laissé
  à chacun, moins ce qu'il aurait porté avec les bonnes données. Une écriture par exercice clos touché, une ligne par personne et par
  lot, somme nulle au centime. Elle s'inscrit dans le plus ancien exercice ouvert et cite l'erreur d'origine.
  - Elle naît dans la transaction qui confirme l'acte qui corrige : la vente, la correction, l'acte de base ; ou qui inscrit un jugement, ou un litige qui en
    corrige un autre déjà jugé, sur le rôle ou la partie adverse, ou qui lie ou retire une charge d'un procès déjà jugé. Aucune route ne la crée, et
    aucun montant ne s'envoie. Le constat montre l'aperçu ; la confirmation recalcule, sous le verrou de l'ACP.
  - Seuls les soldes changent : ni la trésorerie, ni le roulement, ni la réserve. Une ligne réclamée est une dette sans appel ; une
    ligne rendue éteint d'abord ce que la personne doit.
  - **Issue d'un procès**, connue ou corrigée après la clôture (C14, C15) : seules bougent les parts des charges qui citent ce litige, ou un litige de la même
    suite de recours. La réponse au jugement n'en dit rien. Un exercice ouvert se recalcule, sans écriture.
  - Elle ne se modifie ni ne se supprime. Une seconde erreur en fait naître une autre, qui cite la première.
  - Aucun exercice clos touché, ou aucun montant changé : pas d'écriture. L'appel d'un exercice ouvert passe à la bonne personne. Une
    correction de droits qui garde la personne à qui les appels s'adressent ne bouge aucun montant. (Décidé par délégation du PO)
  - Une correction de quotités fait de même pour la part de réserve et les frais extraordinaires déjà appelés dans un exercice ouvert (B2).
- **Corriger une vente confirmée** (C8) : une date ou une procuration. Le transfert, les titulaires et les votes restent. C'est un constat,
  dans un dossier ouvert par `POST /ventes` et confirmé par `detentions` : aucune route neuve. Le partage suit les bonnes dates dans un
  exercice ouvert ; dans un exercice clos, l'écriture corrective règle la différence.
- **La dette choisie** (C19) : la personne qui paie peut dire laquelle elle éteint. Le choix se note avec le paiement et le calcul des dettes
  le relit. Ce qui dépasse suit l'ordre sans choix : la plus ancienne, puis le roulement avant la réserve. Une dette éteinte ou d'un autre
  lot est refusée, sous le verrou.
- **Ce qui dit si une charge se partage**, c'est l'exercice où elle est inscrite. Inscrite dans un exercice ouvert, elle suit sa vraie date ou
  sa vraie période, même plus ancienne.
- **Qui porte des frais extraordinaires** : une seule fonction du domaine, avec cinq entrées. Le jour et le genre de la
  décision, le jour de l'appel, le compromis s'il existe, le jour de l'acte, la procuration. Les treize cas de FR-043
  sont ses tests. La vente et la clôture appellent la même.
- **Acte conservatoire ou jugement** : pas d'appel en 0.1.0. La clôture demande la part à qui porterait un appel ce
  jour-là.
- **Les écarts de clôture se tiennent à part** : un pour l'exercice ordinaire, un par budget extraordinaire, décision ou
  charge isolée. Un appel passé à l'acheteur ne compte que dans l'écart de l'acheteur.
- **À qui s'adresse un appel** : au mandataire dont la désignation est en cours (B3), à défaut au premier titulaire inscrit (C5), dans
  l'ordre du § 4. Un paiement et un remboursement suivent la même règle. Cela ne dit pas qui doit la somme.

### Qui peut quoi

Table unique, écrite dans le domaine ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md)).
Ce qui n'y est pas est refusé. La [matrice des rôles](matrice-des-roles.md) la détaille, point
d'API par point d'API.

| Capacité | Copro. | Conseil | Commiss. | Syndic | Comptable externe | Délégué |
|---|---|---|---|---|---|---|
| Lire statuts, décisions, pièces communes | oui | oui | oui | oui | oui | selon délégation |
| Lire toutes les pièces de gestion | non | oui | oui | oui | celles des comptes | selon délégation |
| Lire sa propre part, relire son propre vote après le PV | oui | non | non | non | non | non |
| Lire les soldes de tous | non | oui | oui | oui | oui | selon délégation |
| Demander la liste des participants (FR-015) | oui | non | non | oui | non | non |
| Proposer un point | oui | au nom du conseil | non | non | non | non |
| Signer et déposer une requête | oui | non | non | non | non | non |
| Composer, convoquer, tenir la séance, déposer le PV | s'il convoque | s'il convoque | non | oui, sauf une séance convoquée sans syndic | non | non |
| Inscrire règles, contrats, litiges, budgets, ventes | non | non | non | oui | non | non |
| Encoder une charge ou un encaissement, annuler son propre brouillon | non | non | non | oui | oui | si confié |
| Voir à qui remettre un papier : noms, sans adresse | s'il tient la séance | oui | non | oui | non | non |
| Valider une charge, constater un paiement, rembourser un avoir, appeler ou renvoyer un appel | non | non | non | oui | si une décision le dit | si une décision le dit |
| Déposer un rapport de contrôle | non | oui | oui | non | non | non |
| Préparer une délégation | non | non | non | oui | non | non |

À lire avec neuf précisions :

- **Un titre à la fois.** Paul, copropriétaire et membre du conseil, choisit. Son titre de conseil ne
  lui montre pas sa propre part.
- **Syndic sortant**, mandat échu, révoqué ou terminé par une démission, ou représentant qui a quitté cette fonction (M2, M3, T8) : remettre le dossier, et rien d'autre. Dès le
  lendemain du dernier jour, aucun autre geste ne passe, même urgent. Il lit la passation, dit ce qui manque et déclare la
  remise, sans rien lire de postérieur à son départ. Il lit le dossier quatre-vingt-dix jours au plus, et déclare la remise sans
  limite de temps (§ 4, « La remise du dossier »). Il ne dépose aucune pièce pour elle. Ses délégations finissent avec le mandat.
  S'il a un lot, son titre de copropriétaire ne change pas (T3). Après un décès ou une dissolution, il n'y a pas de syndic sortant.
- **Assemblée et fin du mandat** (M2) : une assemblée que le syndic a convoquée et qui tombe après son dernier jour n'est pas tenue par lui.
  Un autre syndic en fonction ce jour-là la tient, avec son propre titre ; sans syndic en fonction, personne. Convoquée sans syndic (M7) ou par un juge (M8), elle reste valable. Règle de contrôle au § 4.
- **Assemblée dont la date ne convient plus** (A2, G6, G14). Avant l'envoi de la convocation, la personne qui la tient en prépare une autre, avec
  `remplace`, par la même route. (Décidé par délégation du PO)
  - Les points suivent, dans le même ordre ; ceux que la loi demande chaque année ne sont pas doublés. La nature, le lieu, la première séance et la requête se
    redonnent. Rien n'est envoyé : aucun avertissement, aucune annonce.
  - L'ancienne passe à « remplacee », avec `remplace_par`. Elle reste dans la liste, lisible comme avant, sans aucun bouton. Tout geste sur elle rend
    409 `etat_change`. Elle n'ouvre plus aucun droit à qui la tenait.
  - Sous le verrou de l'ACP : une assemblée est envoyée ou remplacée, jamais les deux. Déjà convoquée : 409 `etat_change`, « deja_convoquee ». Tenue par une
    autre personne : 403 `titre_insuffisant` (M21).
  - **Limites de la 0.1.0.** Un point ne se retire pas : pour s'en passer, on prépare une assemblée neuve, sans `remplace`, et l'ancienne reste « en
    préparation », sans effet. Une assemblée déjà convoquée ne se reporte ni ne s'annule dans KoproGo : on en convoque une autre, et les deux restent lisibles.
- **Sans syndic** : le conseil convoque pour en nommer un. À défaut, le président de la dernière
  assemblée, puis des copropriétaires ayant un cinquième des quotités. La personne qui a convoqué tient
  la séance, pour cette assemblée seulement (M21). KoproGo propose un seul point, nommer un syndic. Un autre point
  est permis après l'avertissement « autre_point_sans_syndic ». Elle dépose procurations et PV. Aucun paiement.
  Avant l'envoi et jusqu'au PV transmis, elle lit les noms des personnes à convoquer, sans adresse. Si la séance ne
  s'ouvre pas, cette lecture finit au plus tard le trentième jour après le jour prévu. L'adresse pour un recommandé finit au
  plus tard avec le jour prévu, heure de Bruxelles. Le service d'accès tire ce droit de l'assemblée qu'elle tient, pas d'un titre.
  La lettre postée dit qui a convoqué, et que cette personne a lu l'adresse pour l'envoyer, si elle l'a lue à ce titre. Elle ne nomme aucun autre
  destinataire. Convoquée par un syndic en fonction, la lettre n'a pas cette phrase (FR-008).
  - **Un syndic arrive après l'envoi de cette convocation**, avant ou pendant la séance : il ne la reprend pas. La personne qui a convoqué la tient jusqu'au PV
    transmis. Le syndic fait tous ses autres gestes et ne note rien dans cette séance. (Décidé par délégation du PO)
  - **Où la règle se vérifie** : dans le service d'accès, à chaque appel. Il lit qui a convoqué sur la convocation validée, pas les titres de syndic du jour. Ouvrir,
    noter une présence ou un vote, rédiger le PV : le syndic reçoit 403 `titre_insuffisant` (M21), et rien n'est écrit.
  - **Une seule exception, le dépôt du PV signé** (Décidé par le PO le 2026-12-28, M21, FR-008) : si la personne qui a convoqué ne le peut plus, le syndic en fonction le
    dépose, provisoire compris. L'ordre est fixe : son titre ; un PV déjà déposé, 409 ; un `document` qui n'est pas le dernier texte rédigé, 422, une seule réponse
    pour les trois cas ; puis l'avertissement. Le cas d'usage ne lit aucun vote ni aucune observation pour lui répondre.
- **Ce qui se lit en tenant la séance**, et par personne d'autre (G11, G21, § 13 du modèle). (Décidé par délégation du PO)
  - Quatre éléments : les votes notés, les observations des occupants, le résultat avec les voix sans droit, et la trace des avertissements qui en
    dépendent, listée par `x-tenue-de-seance` du contrat. Le cas et la situation y comptent ensemble.
  - **Quand** : tant que le PV n'est pas transmis. Ensuite, personne, même en dépannage.
  - **Qui** : la personne qui tient la séance **au moment de la lecture**, calculée comme `par_moi`. Qui ne la tient plus ne les lit plus.
  - **Une seule fonction** compose ces éléments, pour toutes les sorties : lecture, lecture à une date passée, réponse rejouée, dossier remis, export.
    Ils n'entrent dans aucune annonce, aucun journal, aucun document.
  - **Absent, sans le dire** : le champ manque, comme s'il n'y avait rien. Ni marque, ni compte, ni phrase.
  - **Après** : ils restent en base jusqu'à leur effacement, sans lecteur de plus. Chacun relit son seul vote ([§ 9](#effacer-les-bulletins-et-la-trace-de-séance)).
- **Ce que la partie adverse d'un litige ne lit pas** (C15, § 13, règle 7 du modèle). (Décidé par délégation du PO)
  - Elle lit la décision attaquée : elle est au procès-verbal.
  - Les pièces, la marque « sans pièce » et la trace d'avertissement, sur le litige, sa fin et ses jugements. La liste est `x-partie-adverse` du contrat.
  - **Le lien entre une charge et un litige**, dans les deux sens, et dans l'écriture corrective. Ni nombre, ni changement ne se dit. La partie adverse lit le
    montant de la charge et sa propre part, telle quelle.
  - **Qui** : la personne, sous tous ses titres, même si elle a inscrit l'acte : la personne citée, et le représentant d'une société citée. Un cotitulaire,
    seulement s'il est cité. Cela vaut pour le litige corrigé et pour celui qui le corrige.
  - **Quand** : le droit se juge au moment de la lecture, à toute date demandée.
  - **Pièce faite pour un litige** : privée, qu'elle ait été déposée avec le champ `litige` ou citée ensuite par le litige, sa fin ou son jugement. Son retrait
    ne s'annonce pas à la partie adverse.
  - **Pièce déjà commune, citée par un litige** : elle reste lisible par tous, et son retrait s'annonce à tous. Seul son champ `litige` manque à la partie adverse.
  - **Une seule fonction** compose un litige, pour toutes les sorties : lecture, lecture à une date passée, réponse rejouée, dossier remis, export. La liste
    des pièces et l'ouverture d'une pièce suivent la même règle. Une pièce faite pour ce litige : absente de la liste, et 404.
  - **Dossier de vente** : ces champs et `partie_adverse` y manquent pour tous, comme les pièces faites pour un litige et le champ `litige` des autres (C7).
  - **Preuve** : le rang et la date de la première entrée touchée, les mêmes pour tous (A1).
  - **« Toutes mes données »** : chacun y lit les avertissements que lui-même a lus, et aucun autre (FR-045).
  - **Annonces** : aucune ne dit si une pièce existe. La fin d'un litige ne s'annonce pas.
- **Ce que le comptable externe ne lit pas d'un procès** (T9, C15) : ni le litige, ni son lien avec une charge. La liste est `x-comptable-externe` du
  contrat. Il ouvre la facture, pièce des comptes, sauf s'il est lui-même la partie adverse. Il ne peut pas citer un litige : la réponse est celle d'un litige inconnu.
- **Pièce privée d'une charge ou d'un remboursement** (C15, C19) : là où l'acte se lit, `piece_reservee`, avec un seul texte, « Cette pièce est privée. Votre titre
  ne l'ouvre pas. » Le même pour tous et pour toute raison. Le lien direct répond 404, comme une pièce inconnue. Une seule fonction dit qui ouvre, pour les deux.
- **Copropriétaire qui a vendu** : son titre est clos. Il n'ouvre plus qu'une lecture, son décompte arrêté à l'acte
  (C8). Le service d'accès délivre un accès réduit à ce seul cas d'usage.
- **Personne remplacée par une correction des premiers titulaires** : elle n'a plus de titre pour ce lot, donc aucun accès par
  lui. Elle lit ses paiements et son avoir dans « toutes mes données » (C8). Un seul cas d'usage les rend, ACP par ACP, sur les
  seuls mouvements à son nom. Ni appel, ni pièce, ni nom d'une autre personne.
- **Pouvoirs d'une délégation** : encoder, valider, payer ou appeler donne la lecture des comptes (T5). Tout titre qui
  valide, paie ou appelle demande le second facteur.
- **Requête restée trente jours sans suite** : un signataire convoque, sur les points de la requête et sur eux
  seuls (G3).
- **Syndic provisoire, administrateur provisoire** : les seules missions de la décision ou du jugement.
- **Administratrice** : aucune ligne ici. Elle agit sans titre (S6), pour ce qu'elle inscrit : titres,
  statuts, titulaires, jugements, preuves du syndic. Elle confirme un titre préparé par un PV, une délégation
  préparée par le syndic, le titulaire après une vente. Pour cela elle lit une seule pièce, et plus après. Elle lit de même
  la pièce d'un acte de base à valider (§ 4, « La pièce d'un acte de base »). Le
  reste d'une ACP ne se lit qu'en dépannage.

Le PO a décidé ce que lit un comptable externe (T9), qui signe une requête (G23), qui dépose un rapport de
contrôle (M22). Est décidé **par délégation du PO** : que le conseil propose un point en son nom (G23), que chacun
annule son propre brouillon (A2). Décidées ainsi elles aussi, vingt lectures sont
[gardées par le PO](matrice-des-roles.md#lectures-gardées-par-le-po) depuis le 2026-12-26. La
[matrice](matrice-des-roles.md#mise-à-jour-du-2026-12-24) dit l'origine de chaque changement.

La liste `droits` d'une réponse vient de cette table, par le même code que l'autorisation. Elle aide l'écran à
cacher un geste. Le serveur ne la relit jamais : chaque appel est contrôlé de nouveau.

## 3. Application

Un cas d'usage par action du contrat. Chacun reçoit un accès, jamais un identifiant d'ACP nu.

| Port | Rôle | En production | En essai |
|---|---|---|---|
| `Depots` | lire et écrire, dans une transaction ouverte par un accès | PostgreSQL | PostgreSQL jetable, mémoire |
| `Preuve` | sceller et vérifier | Kongruenz, clé dans OpenBao | Kongruenz, clé locale |
| `Chiffreur`, `CoffreDeCles` | protéger une fiche ou une pièce | OpenBao, base de clés | clé locale |
| `Fichiers` | garder un fichier chiffré | stockage S3 | dossier temporaire |
| `Courriel` | envoyer | relais SMTP | boîte de capture |
| `Horloge`, `Hasard` | dates, identifiants, sels | système | valeurs fixées |
| `Comptabilite` | tenir les comptes d'un exercice | régime simplifié | le même |

Une version d'essai est refusée hors développement : le serveur ne démarre pas.

**Travail de fond** : une boucle dans le serveur envoie les courriels en file et prévient d'un
mandat qui finit dans nonante jours, d'un mandat échu ou d'un titre qui attend sa confirmation depuis deux jours. Elle ne décide rien : l'état d'un
titre se calcule à chaque lecture. Elle efface aussi un courriel jamais confirmé, quatre-vingt-dix jours après sa
saisie. Passé ce délai, il ne compte plus, même si la boucle n'est pas encore passée.
Deux serveurs peuvent tourner sans envoyer deux fois.

**Annonce** : l'acte, sa preuve et son annonce sont dans la même transaction. Le courriel part après. Un
courriel en échec n'annule ni l'acte, ni l'annonce : elle reste à lire dans KoproGo, et la liste des personnes
à prévenir sur papier est donnée au syndic et au conseil : courriel absent, ou encore à confirmer. Elle donne
le nom et les lots de chacun, jamais l'adresse ni la raison (S4). Pour la convocation et le PV d'une assemblée sans
syndic, la personne qui a convoqué la lit aussi, jusqu'au PV transmis ou, si la séance ne s'ouvre pas, au plus tard
jusqu'au trentième jour après le jour prévu (M21). Pour tout autre lecteur, le champ est absent, pas vide. Le serveur
dit aussi si l'annonce est en tête, et jusqu'à quel jour : l'écran ne le calcule pas.

**Un nom, seulement si le titre l'ouvre** : le cas d'usage rend un nom à côté de chaque identifiant qu'il montre. Il le
lit au moment de la réponse. La preuve n'en rend aucun : pour une première entrée touchée, le rang et la date ; pour la dernière
entrée, le rang, la date et l'empreinte. Ni type, ni nom, ni auteur (A1). Le nom n'entre jamais dans la chaîne.

## 4. Infrastructure du serveur

- **SQL à la main** (`sqlx`), paramètres toujours liés, lecture et écriture séparées.
- **Tables** : celles du [PRD](prd.md), section 10. Chacune a `acp_id`, sauf `personnes`, `fiches`,
  les comptes et sessions, et la preuve, dont le flux est l'ACP.
- **Datés, jamais modifiés** : `comptes_acp`, `preuves_du_syndic`, `mouvements_de_seance`, `constats_de_vente`. Une
  correction est une ligne de plus.
- **Calculé, jamais saisi ni stocké** : le jour où un compte de l'ACP devient utilisable, tiré de `inscrits_le` ; la
  dette qu'un paiement éteint ; un solde, par lot et par titulaire, l'ancien à part du nouveau ; le roulement
  permanent, tiré de la reprise et des clôtures ; ce qu'un budget extraordinaire a appelé, dépensé et laissé ; la
  réserve minimum et sa base (FR-030) ; la somme des quotités d'un brouillon d'acte de base, et ce qui manque au total
  (FR-010) ; la fin du délai de recours d'une décision (FR-026).
- **Mes échéances** (FR-009) : calculées à la lecture, jamais stockées. Un seul cas d'usage les rend, pour la personne connectée, ACP
  par ACP, à partir de ses titres de syndic du jour. Un titre clos n'en donne plus aucune.
- **Gardé avec la clôture** : les travaux que le syndic dit terminés. Leur écart se fait ce jour-là, une seule fois.
- **`constats_de_vente`** : une ligne par constat, avec son rang dans la vente, ses dates, ses acquéreurs et sa pièce.
  Ajout seul. Un constat est « remplacé » dès qu'un autre le suit : cela se déduit, rien n'est modifié. Le moment du
  remplacement est celui du suivant (C8).
- **Un constat « sans suite »** est une ligne de plus dans cette table, avec son motif, sans date, acquéreur ni pièce. S'il
  est le dernier, rien n'est à confirmer. Dans la même transaction, les coordonnées en attente s'effacent et la pièce se
  ferme à l'administratrice. Le motif n'est lu que par le syndic.
- **Un constat de correction** est une ligne de cette même table, avec sa nature, son motif et les bons titulaires, sans
  compromis, ni jour d'acte, ni jouissance. Le syndic seul relit son motif, et les corrections qu'il a remplacées
  (`corrections_remplacees`).
- **L'auteur d'un constat** est gardé sur sa ligne, « sans suite » compris : la personne qui a agi, avec le titre employé. Pour
  une société, c'est son représentant. Cette personne ne confirme pas (C8).
- **« Un premier titre de syndic a été inscrit »** se déduit des titres de l'ACP, même clos. Un titre préparé et pas encore
  confirmé ne compte pas. Un titre ne s'efface jamais : la réponse ne repasse jamais à non (B2).
- **L'auteur de chaque préparation** est gardé, par personne et non par titre : chaque envoi et chaque correction d'un brouillon
  d'acte de base ; chaque geste de la séance ; le dépôt du PV et celui de la requête ; la délégation. Ces lignes ne se corrigent
  pas (B2, T10). **L'auteur d'un changement de compte de l'ACP** se garde de même, avec sa version (C1, S5).
- **Un lot renuméroté** garde son identifiant : titulaires, montants et constats le suivent. Un numéro déjà dans l'acte remplacé
  désigne toujours le même lot. **Un lot ajouté**, neuf ou né d'une correction, se reconnaît dans la chaîne des actes de base :
  absent de l'acte remplacé, présent dans le nouveau. Le jour de validation de cet acte se compare au premier titre de syndic (B2).
- **Une détention corrigée** reste, close et citée par celle qui la corrige (`corrige`). Une lecture à une date passée montre la
  bonne personne, et dit qu'une correction a été faite depuis (FR-044).
- **L'ordre des titulaires d'un lot** (C5, FR-013) se garde sur chaque détention, en deux valeurs écrites avec elle et jamais modifiées :
  le jour depuis lequel la personne est titulaire de ce lot **sans interruption**, et son **rang**. Le geste les écrit sous le verrou de l'ACP :
  - la personne était titulaire juste avant l'acte et le reste : sa nouvelle détention reprend les deux valeurs de l'ancienne, même si sa
    part change ;
  - sinon, c'est le jour d'effet de l'acte, et un rang qui suit celui de tous ceux qui restent, dans l'ordre des noms de l'inscription ou de la
    **confirmation**. Celui du constat ne sert pas. Qui a tout vendu puis rachète est dans ce cas.
- **Une seule fonction du domaine** trie les détentions en vigueur au jour demandé, par ce jour puis par ce rang. `Lot.titulaires` est rendu dans
  cet ordre, et le premier titulaire inscrit est le premier de cette liste. Le contrat ne change pas.
- **Une désignation de mandataire** garde la personne, le jour d'effet, la pièce, et **qui l'a donnée** : les titulaires du lot
  au jour de l'inscription, lus sous le verrou de l'ACP et écrits avec elle. Ce sont eux qui ont signé l'écrit. Une correction des titulaires ne change pas cette liste (B3).
- **La fin d'une désignation se calcule**, elle ne s'écrit pas : l'acte validé reste tel quel (A1). Une seule fonction du domaine la
  donne, à partir de la désignation, de la suivante et de toutes les détentions du lot, closes et corrigées comprises. Le premier
  transfert ou la première correction confirmé depuis l'inscription, et qui remplit un des trois cas de B3, la finit, à son jour d'effet. Finie, elle ne reprend jamais,
  même si un ancien titulaire revient. Appel, vote, participation et effacement appellent la même fonction.
- **Une saisie remplacée** (inscription de l'ACP, FR-001 ; acte de base ; budget antérieur ; reprise, FR-016) est une ligne de
  plus, qui cite l'ancienne (`remplace`). L'ACP garde son identifiant : elle a une version de plus, et ses anciennes inscriptions se relisent
  (`inscriptions_remplacees`).
- **Les exercices clos à la confirmation** ne se stockent pas. Ils se déduisent de l'ordre des clôtures et de la
  confirmation, que le verrou de l'ACP rend certain. Vendeur et acheteur lisent la même liste.
- **`assemblees_avant_acte`** : une ligne par constat et par assemblée tenue du compromis à l'acte, avec la réponse
  « l'acheteur avait procuration ». Écrites avec le constat, jamais modifiées : celles d'un constat remplacé restent. Une
  assemblée connue et oubliée est refusée avec sa date. Sans compromis, toute ligne est refusée (C13).
- **Le signalement de procuration** est dans cette même ligne. Il est calculé au constat, sur les procurations inscrites
  pour cette assemblée, puis gardé tel quel : chacun relit ce qui a été signalé ce jour-là. Aucun calcul ne le lit.
- **`coordonnees_en_attente`** : adresse et courriel d'une personne à inscrire, chiffrés par la clé de l'ACP, hors de
  l'acte. Celles d'un acquéreur vont avec un constat. L'administratrice seule les lit. Elles s'effacent à la confirmation,
  ou quand un constat, même « sans suite », remplace celui qui les porte, dans la même transaction. Sinon, le travail de
  fond les efface quatre-vingt-dix jours après ce constat (S1, SEC-020).
- **Pièce retirée** : la ligne reste, avec son empreinte, ses dates et le jour du retrait (`retiree_le`). Son nom de fichier est
  chiffré avec la clé de la pièce : il disparaît avec elle. Suite au [§ 9 bis](#retirer-le-contenu-dune-pièce).
- **Quota de pièces** : le total de chaque ACP est une ligne. Le dépôt l'augmente dans sa transaction, à condition de
  rester sous le quota. La base tranche entre deux dépôts simultanés, pas une lecture faite avant d'écrire. Refusé, le
  fichier déjà envoyé au stockage est effacé (SEC-017).
- **Part d'une personne et réserve** : une ligne par personne et par ACP, à côté du total. Quota, part et réserve sont jugés ensemble, dans la même
  transaction, par l'écriture de ces lignes. La part se compte par personne, sous tous ses titres. Le syndic en fonction et qui tient une séance n'ont pas
  de part et vont seuls dans la réserve. Refus : 422 `quota_atteint`. Chiffres : [sécurité, § 5](securite.md#taille-débit-et-quota-sec-017).
- **`gestes_du_serveur`** : le compte de l'application peut ajouter une ligne, jamais la modifier ni la supprimer.
- **`journal_des_gestes`**, table technique qui s'ajoute à celles du PRD : une ligne par geste de la commande, par geste sur une fiche, par effacement, et par lecture de la pièce d'un acte de base à valider, d'une lettre de démission ou d'un acte de décès à confirmer (FR-004), ou d'un jugement qui attend un accord (FR-027) (§ 4), écrite dans la
  transaction du geste. Un rang sans trou, le geste, les identifiants, le moment. Jamais le contenu, jamais le motif. En ajout
  seul. Le travail de fond la sort sur la sortie standard, au moins une fois ; sa position est gardée à part (§ 9 bis).
- **`effet` d'une correction** : le jour de la première inscription se calcule au constat et se rend avec lui. À la
  confirmation d'un constat, ce jour n'est plus demandé. Envoyé et différent, il est refusé (C8).
- **L'adresse pour un recommandé, sans syndic** : lue à la demande, jamais gardée avec la convocation. Elle est absente de
  l'aperçu, de la pièce, de l'annonce et de l'export. Chaque lecture laisse une trace, sans l'adresse, écrite avant de rendre
  la réponse ; chaque personne la voit dans ses données (M21, FR-008).
- **Le remboursement d'un avoir** garde le compte dit par le syndic et, pour un autre compte, la demande écrite et le jour où il
  l'a confirmée. L'annonce à la personne remboursée s'écrit dans la même transaction, quel que soit le compte dit, et en espèces
  aussi, sauf si sa fiche est effacée (C19, FR-034).
- **La pièce d'un remboursement** est de nature « remboursement ». La nature est gardée au dépôt et ne change plus. Une seule fonction
  dit qui l'ouvre, pour la lecture, la liste et les lecteurs montrés : qui peut rembourser un avoir et, une fois l'avoir rendu, la
  personne remboursée, tant qu'elle a un titre. « Commune » est refusé. Un remboursement qui cite une autre nature est refusé avec
  422 `regle_non_respectee`, comme avec une pièce inconnue. Tout autre acte qui cite cette nature reçoit le refus d'une pièce
  inconnue. Qui lit les comptes sans pouvoir l'ouvrir voit `piece_reservee`, et le lien direct répond 404 (C15, C19, FR-035, FR-040).
- **L'effacement** ferme, dans sa transaction, toutes les sessions de la personne, ses liens, ses codes et son second facteur.
  La réponse est la dernière rendue. Refusé, il ne ferme rien. Rejoué après une restauration, il les ferme aussi (A5).
  - **Après la transaction**, sans verrou tenu : la clé de la personne est détruite et rejoint la liste des clés détruites. Un arrêt entre
    les deux : le travail de fond finit.
  - **La réponse attend** cette étape et la sortie de la ligne du journal, comme la commande (§ 9 bis), dix secondes au plus. Ensuite
    seulement, elle dit « Réussi » (201).
  - **Un seul 503 sur cette route**, avec sa propre phrase : `service_indisponible`, exemple « effacement_peut_etre_fait » du contrat. Il sert
    à l'attente dépassée comme à toute panne, et ne dit pas ce qui reste.
  - **Attente dépassée** : l'effacement est fait et ne s'annule pas ; la ligne et la clé suivent par le travail de fond. Les sessions sont fermées : la même demande renvoyée reçoit 401.
- **Un lien de vente** garde l'identifiant de la personne qui l'a créé : fermer son accès le retire.
- **Courriel « à confirmer »** : la fiche garde son état et le moment de sa saisie. Il devient confirmé à l'usage du
  lien d'activation, dans la même transaction. Un renvoi du lien ne touche pas au moment de la saisie, un remplacement le
  recommence. Tant qu'il est à confirmer, le reste du produit reçoit « sans courriel » : une seule fonction le dit, et
  l'annonce, la convocation et l'appel l'appellent (A5).
- **Un courriel, une fiche** : la base l'exige sur l'empreinte du courriel, confirmé ou non. L'empreinte est calculée avec
  une clé du coffre, sur le courriel sans espace et en minuscules : la fiche, elle, reste chiffrée. Le nouveau courriel
  qu'une personne se choisit n'y entre qu'une fois confirmé. S'il est pris d'ici là, son lien est refusé comme un lien
  expiré.
- **`gestes_sur_les_fiches`** : la trace d'un courriel ajouté, remplacé ou retiré, ou d'une adresse corrigée. Hors de toute ACP, en ajout seul comme
  `gestes_du_serveur`. Le geste, l'identifiant de la fiche, celui de l'administratrice, le moment, le motif. Ni nom, ni
  courriel, ni adresse. Aucune route ne la rend : l'exploitant seul la lit.
- **Homonymes** (A5, FR-002) : `POST /personnes` cherche le nom sans majuscules, accents ni espaces. Trouvé : 409 `homonymes_a_voir`, avec les fiches,
  montrées comme dans la recherche, et rien n'est inscrit. L'administratrice confirme : la même demande revient avec `homonymes_vus`. Un homonyme
  apparu entre-temps ramène le 409. Une fiche effacée n'est jamais montrée. Les identifiants montrés et la confirmation vont dans
  `gestes_sur_les_fiches`, dans la transaction de l'inscription, sans aucun nom.
- **Une ligne par dette de reprise**, avec son créancier, sa pièce et son identifiant. La payer l'éteint, sans créer
  de charge.
- **Renvoyer un appel** : l'ancien passe à « renvoyé », le nouveau naît et l'annonce part, en une transaction. Le
  compte est copié dans l'appel à l'envoi.
- **Clés composées** `(acp_id, id)` entre tables d'ACP.
- **`personnes` et `fiches`** n'ont pas d'`acp_id`, mais ont leur politique de lignes. Dans une ACP, une ligne est
  visible si la personne y a, ou y a eu, un titre inscrit. Hors d'une ACP, chacun voit la sienne, et
  l'administratrice celles du registre. La connexion lit un compte par l'empreinte du courriel, jamais une fiche.
- **Une fiche tient en deux lignes**, sous la même clé : le nom, et les coordonnées. Dans une ACP, la ligne du nom est visible aussi
  si la personne y est désignée mandataire d'un lot, que la désignation soit en cours, à venir ou finie (B3, C5). Celle des
  coordonnées reste au titre seul. La base permet de lire ce nom, elle ne dit pas à qui le montrer : le cas d'usage le rend comme celui
  des titulaires, selon la [matrice](matrice-des-roles.md). La personne désignée n'en reçoit aucun accès (T1).
  La politique de `personnes` ne change pas : être désignée ne rend pas une personne citable dans les actes de l'ACP.
- **Le représentant d'une société** (T8) n'a pas de titre à son nom : le titre est à la société, et le nomme. Dans une ACP, la ligne de son
  nom est visible si un titre inscrit, même clos, le nomme comme représentant. Ce nom ne change jamais dans un titre : pour nommer une autre
  personne, le titre se clôt, puis un nouveau s'inscrit. Le cas d'usage le montre avec ce titre, à qui lit
  ce titre. Ses coordonnées ne s'ouvrent pas ainsi. S'il inscrit un acte, son identifiant vient de l'accès, jamais de la demande.
- **Identifiant d'une personne** : aléatoire (UUID version 4). Une version datée dirait à toutes les ACP quand la
  personne a été inscrite. Les autres objets gardent un identifiant daté. Aucun identifiant ne donne un droit
  ([RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html), § 8).
- **Deux bases** : les données, et les clés enveloppées.
- **Deux comptes par base** : propriétaire pour les migrations, application sans privilège.
- **Erreurs typées** jusqu'à l'écran. Un refus dit la règle, l'article et quoi faire. Une panne dit un
  numéro à communiquer, et rien de l'intérieur.
- **Fichiers** : type vérifié sur le contenu, 20 Mo au plus, chiffrés avant l'envoi, servis en
  téléchargement et jamais affichés par le serveur. **Une clé par pièce**, enveloppée par la clé de l'ACP
  ([ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#second-amendement-du-2026-12-24)). Chiffrement : AES-256-GCM.
- **Fichier comparé avant d'être rendu** (SEC-007) : le serveur déchiffre tout le fichier, calcule son empreinte et la compare à celle gardée en base. Si
  elle diffère, ou si le déchiffrement échoue : 409 `piece_alteree`, aucun octet, une ligne au journal du serveur et une alerte (§ 8). Même règle par un
  lien de vente. L'empreinte est SHA-256 ou plus forte ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#amendement-du-2026-12-27)).

### Des gestes d'une même ACP, l'un après l'autre

Constater une vente ou une correction des premiers titulaires, la dire sans suite, la confirmer, inscrire les titulaires d'un
lot, écrire, corriger, valider ou remplacer un acte de base, clore un exercice, inscrire ou corriger la reprise, remplacer un budget antérieur ou
l'inscription de l'ACP, inscrire ou changer un compte de l'ACP, inscrire une assemblée ou la remplacer, ajouter un point, convoquer, ouvrir la séance, noter ou
corriger une présence ou un vote, rédiger un PV, le signer, valider ou annuler une charge, inscrire une note de crédit,
envoyer des appels, inscrire un paiement, inscrire ou remplacer un litige, inscrire un jugement, inscrire, confirmer ou clore un titre, changer le courriel d'un syndic dont le compte n'est pas ouvert : chacun lit ce qu'un autre écrit. Ils prennent donc tous le même verrou, celui de
l'ACP.

**Inscrire un paiement**, c'est tout mouvement d'argent constaté (C16, C19) : un paiement reçu, un avoir remboursé, un virement entre les deux comptes, la
contre-passation d'un encaissement, le paiement d'une charge ou d'une dette de la reprise.

```
 titre ──► code récent ──► forme ──► verrou de l'ACP ──► état relu ──► règles ──► écriture ──► preuve, annonce
 403        403             422                          409           422
```

- **Un seul verrou, pris avant de lire l'état.** Un verrou par vente ne suffit pas : une clôture regarde toutes les ventes,
  et deux verrous pris dans un ordre différent se bloqueraient. La fin de la chaîne de preuve se tient déjà ACP par ACP
  ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md)) : ces gestes passaient déjà l'un après l'autre à la fin.
- **La fiche d'abord, l'ACP ensuite.** Un geste qui prend les deux verrous suit toujours cet ordre : toutes ses fiches, dans l'ordre
  de leurs identifiants, puis toutes ses ACP, de même. Une fois un verrou d'ACP obtenu, il n'en demande plus sur une fiche. Aucun
  geste ne les prend dans l'autre sens : aucun n'attend donc un geste qui l'attend.

| Geste | Fiches | ACP |
|---|---|---|
| Inscrire ou confirmer un titre (T10) | la personne, et le représentant d'une société, tels que la demande les nomme | celle du titre |
| Inscrire les premiers titulaires d'un lot, confirmer une vente, un autre transfert ou une correction (C8) | chaque titulaire que la demande nomme | celle du lot |
| Inscrire le mandataire d'un lot (B3) | le mandataire | celle du lot |
| Signer et transmettre un PV (T10, G17, G21, FR-024) | qui agit, chaque personne à qui le PV donne un titre, et le représentant d'une société | celle du geste |
| Constater, « sans suite » et correction compris ; préparer une délégation | qui agit seulement : aucun titre ne naît pour une personne qui n'en avait pas dans cette ACP | celle du geste |
| Valider un acte de base | aucune, pour la même raison | celle du geste |
| Clore un titre, préparer ou confirmer la fin d'un mandat (T10) | qui agit | celle du titre |
| Courriel ajouté, remplacé ou retiré, par la route ou par la commande | la fiche | pour un syndic ou le représentant d'une société syndic, chaque ACP où ce titre est inscrit |
| Retirer un second facteur, fermer un accès, corriger un nom (§ 9 bis) | la fiche | chaque ACP où un titre de la personne compte, plus bas |
| Adresse corrigée, usage d'un lien, courriel jamais confirmé qui s'efface, effacement | la fiche | aucune |
| Ouvrir une session, y compris pour un code récent ; utiliser un code de secours | la fiche | aucune |
| Créer un lien : premier accès, mot de passe oublié, courriel à confirmer | la fiche | aucune de plus que le geste qui le crée |
| Préparer, activer ou remplacer son second facteur ; demander un nouveau courriel | la fiche | aucune |
| Créer un lien de vente (C7, FR-043) ; donner, refuser ou retirer son accord au courriel (G2) | qui agit | celle du geste |
| Ouvrir un dépannage (S2) | qui agit | celle du geste |
| Inscrire ou changer un compte de l'ACP (C1, S5) | qui agit | celle du geste |
| Rembourser un avoir (C19) | la personne remboursée | celle du geste |
| Remplacer un litige (C15, G17) | qui agit | celle du geste |
| Effacer les votes notés à l'étape du jour (G17) | aucune | celle de l'assemblée |

- **Un geste qui ouvre un accès durable, ou un accord, prend aussi la fiche de qui agit**, triée avec les autres, et relit sa session sous les verrous.
  Fermée : 401 `non_connecte`, rien n'est écrit. En plus du lien de vente, de l'accord et du dépannage : inscrire ou confirmer un titre, les titulaires d'un lot ou un
  transfert, préparer une délégation, et `POST /personnes`. La commande du serveur n'a pas de session.
- **Clore un titre, préparer ou confirmer la fin d'un mandat suivent la même règle**, délégation retirée comprise : la clôture peut rendre un accès à quelqu'un d'autre. Ainsi pour qui présidait la dernière assemblée, quand il n'y a plus de syndic (M6). La fiche de ces personnes n'est pas prise.
- **Un geste sans retour suit la même règle.** Est sans retour ce qui détruit une clé ou une donnée. Par une session, il y en a cinq : transmettre un PV, qui efface les
  observations et, après cinq mois, les votes notés que rien ne retient ; l'effacement de sa fiche ; remplacer ou retirer un courriel ; tout constat, le premier, « sans suite » et correction compris, car celui qui en remplace un autre efface les
  coordonnées en attente ; la confirmation, qui les efface aussi. Retirer une pièce ne se fait que par la commande du serveur.
- **Remplacer un litige suit la même règle**, sans être un geste sans retour : il n'efface rien (G17). C'est un geste sensible (A5) : la session, et son code récent,
  se relisent sous les verrous. Il change aussi qui lit les pièces du litige (C15), et fait courir le dernier mois des votes gardés.
- **Un geste que la fermeture d'un accès liste à l'exploitant suit la même règle** (S5, FR-050) : préparer une délégation, inscrire ou changer un compte de
  l'ACP. Passé avant la fermeture, il est dans la liste. Passé après, il est refusé, 401 `non_connecte`.
- **Les autres gestes ne relisent pas la session**, et c'est voulu : ils n'ouvrent aucun accès, ou seulement une lecture bornée, ou à qui a déjà un titre, et
  ne détruisent rien. Commencé avant la fermeture, un tel geste vaut, et se corrige par sa voie ordinaire (S5). C'est le cas du mandataire d'un lot, que sa
  désignation ne laisse rien lire de plus (B3), et de la convocation : elle s'ouvre à qui est convoqué et, sans syndic, elle montre l'adresse des seules
  personnes à qui poster un recommandé, jusqu'à l'assemblée (M21).
- **Ouvrir un accès**, ici, c'est donner ou rendre un titre, un lien, un dépannage ou un pouvoir à qui ne l'avait pas. Un acte que lisent, une fois inscrit,
  ceux dont le titre lit déjà ces actes n'en ouvre pas.

**Chaque route qui écrit**, une à une. Le gate compare cette table au contrat : une route qui manque le fait échouer. « La sienne » : l'ACP de la
route. La commande du serveur et le travail de fond n'ont pas de route : leurs verrous sont dans la table d'avant.

| Route | Fiches | ACP | Session relue |
|---|---|---|---|
| `POST /activation` | celle du lien | aucune | non : pas encore de session. Le lien et l'état de la fiche sont relus. Mot de passe oublié : réponse avant tout verrou |
| `POST /session` | celle du compte | aucune | non : il l'ouvre. L'état de la fiche est relu |
| `DELETE /session` | aucune | aucune | non : il ne ferme que la sienne |
| `POST /moi/second-facteur` | qui agit | aucune | oui |
| `PUT /moi/coordonnees` | qui agit | aucune | oui |
| `POST /moi/effacement` | qui agit | aucune | oui |
| `POST /acps` | aucune | celle qui est inscrite ou corrigée | non : n'ouvre aucun accès, ne détruit rien |
| `POST /personnes` | la fiche visée et qui agit | pour le courriel d'un syndic : chaque ACP où ce titre est inscrit | oui |
| `POST /acps/{acp}/titres` | la personne, le représentant d'une société, et qui agit | la sienne | oui |
| `POST /acps/{acp}/titres/{titre}/cloture` | qui agit | la sienne | oui |
| `PUT /acps/{acp}/preuves-du-syndic` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/delegations` | qui agit | la sienne | oui |
| `POST /depannages` | qui agit | celle du dépannage | oui |
| `POST /depannages/{depannage}/fin` | aucune | celle du dépannage | non : il enlève un accès |
| `POST /acps/{acp}/actes-de-base` | aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `PUT /acps/{acp}/actes-de-base/{acte}` | aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `POST /acps/{acp}/actes-de-base/{acte}/validation` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/lots/{lot}/detentions` | chaque titulaire nommé, et qui agit | la sienne | oui |
| `POST /acps/{acp}/lots/{lot}/mandataire` | le mandataire | la sienne | non : être désigné n'ouvre aucun accès (B3), et rien n'est détruit |
| `POST /acps/{acp}/regles` | avec « comptes » : qui agit. Sinon aucune | la sienne | oui, avec « comptes ». Sinon non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/participants/demandes` | aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `POST /acps/{acp}/reprise` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/assemblees` | aucune | la sienne | non : n'ouvre qu'un droit borné à cette assemblée, à qui peut déjà convoquer (M21) ; ne détruit rien |
| `POST /acps/{acp}/assemblees/{assemblee}/points` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/propositions` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/requetes` | aucune | la sienne | non : n'ouvre le droit de convoquer qu'à qui a déjà un titre (M7, G3) ; ne détruit rien |
| `PUT /acps/{acp}/accord-courriel` | qui agit | la sienne | oui |
| `POST /acps/{acp}/assemblees/{assemblee}/convocation` | aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien. L'assemblée garde sa convocation |
| `POST /acps/{acp}/assemblees/{assemblee}/ouverture` | aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `POST /acps/{acp}/assemblees/{assemblee}/presences` | aucune | la sienne | non : n'ouvre aucun accès, et la valeur corrigée reste (G17) |
| `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote` | aucune | la sienne | non : n'ouvre aucun accès, et la valeur corrigée reste (G17) |
| `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature` | qui agit, chaque personne à qui le PV donne un titre, et le représentant d'une société | la sienne | oui, transmettre le PV efface les observations, et les votes notés après cinq mois (G17, G21) |
| `POST /acps/{acp}/jugements` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/litiges` | pour un remplacement : qui agit. Sinon aucune | la sienne | oui, pour un remplacement : geste sensible, qui change qui lit les pièces (A5, C15). Sinon non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/budgets` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/contrats` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/contrats/{contrat}/evaluations` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/charges` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/charges/{charge}/validation` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/charges/{charge}/annulation` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/charges/{charge}/paiement` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/appels` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/encaissements` | avoir remboursé : la personne remboursée. Sinon aucune | la sienne | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `POST /acps/{acp}/encaissements/{encaissement}/annulation` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/exercices/{exercice}/rapports` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/exercices/{exercice}/cloture` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/pieces` | aucune | la ligne de son total, qui tranche entre deux dépôts | non : n'ouvre qu'une lecture bornée, ou à qui a déjà un titre ; ne détruit rien |
| `POST /acps/{acp}/passations/{passation}/remise` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/ventes` | aucune | la sienne | non : n'ouvre aucun accès, ne détruit rien |
| `POST /acps/{acp}/ventes/{vente}/lien` | qui agit | la sienne | oui |
| `DELETE /acps/{acp}/ventes/{vente}/lien` | aucune | la sienne | non : il enlève un accès |
| `POST /acps/{acp}/ventes/{vente}/transfert` | qui agit | la sienne | oui |

- **La liste des ACP se lit une fois la fiche verrouillée**, jamais avant. Aucun titre ne s'inscrit alors pour
  cette personne. Chaque titre est relu sous le verrou de son ACP. Clos entre-temps, il ne compte plus.
- **Un mandat échu ne recommence jamais à compter** (M2), même si le titre du successeur est clos. Il ne reste que la passation, ouverte à
  la fin du mandat. Un titre de syndic en cours devient un titre fini avec une passation ouverte : les deux se lisent dans la même requête, donc l'effacement
  est retenu avant comme après. Déclarer la remise ne prend pas la fiche : ce geste ne fait que libérer.
- **Ce que le parcours garantit, et ce qu'il ne garantit pas.** Chaque ACP répond au moment où elle est lue, en **une seule requête** : les titres,
  les désignations et les passations viennent ensemble. Deux ACP se lisent à deux moments : la garantie vaut ACP par ACP, pas pour toutes au même
  instant. Le **jour** se lit une fois dans l'`Horloge` et sert pour tout le geste. La transaction reste en « Read Committed » : après un verrou,
  la requête suivante voit ce qui vient d'être validé, et les relectures en dépendent
  ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#quinzième-amendement-du-2026-12-26)).
- **La demande nomme les fiches**, constat ou titre préparé compris : l'écran les a lues avant. Les verrous pris, le geste relit le
  constat, le titre préparé et les fiches. Fiche effacée : 422 `regle_non_respectee`, raison « fiche_effacee ». Puis constat remplacé : 409
  `etat_change`. Dans cet ordre : si les deux sont vrais, le refus dit la fiche effacée. Rien n'est écrit, et aucun autre verrou n'est pris. Une
  fiche qui a changé de nom ou de courriel se compare telle qu'elle est alors.
- **Une fiche effacée ne sert plus** (A5, FR-045). Une seule fonction du domaine le vérifie. L'appelle tout geste qui donnerait à une personne un
  courriel, une adresse, un nom, un lien, un titre, un lot ou une désignation, ou qui la mettrait sur une liste, sauf celle
  des signataires d'un PV :
  - à la préparation **et** à la confirmation, pour la personne et pour le représentant d'une société. La préparation ne prend pas le verrou de
    la fiche, sauf la signature d'un PV : la confirmation, qui le tient, vérifie de nouveau ;
  - par la route comme par la commande du serveur (§ 9 bis) ;
  - après les contrôles de titre et de code récent (403), avant celui de la version. Une personne que l'appelant ne peut pas citer reste inconnue.
- **La signature d'un PV appelle la même fonction, sans refuser** (A5, T10, FR-024). Elle lit dans le PV rédigé les personnes à qui il donne un titre,
  représentants compris, verrouille leurs fiches, triées, puis l'ACP. Elle relit alors le PV et les fiches :
  - le PV donne un titre à d'autres personnes que celles lues : 409 `etat_change`, rien n'est écrit et aucun autre verrou n'est pris ;
  - une fiche est effacée, celle de la personne ou de qui la représente : le PV et ses décisions sont validés, ce titre n'est pas préparé, et
    `titres_non_prepares` donne sa nature et le nom écrit dans le PV. Les autres titres se préparent, dans la même transaction. Aucun titre en
    place ne change : le syndic en place le reste ;
  - l'effacement passe après la signature : le titre préparé ne se confirme pas, « fiche_effacee ».
- **La personne qui revient** a une fiche neuve, même avec un courriel identique : l'empreinte de l'ancien est partie avec lui. Rien ne
  relie les deux fiches. La recherche ne rend jamais une fiche effacée
  ([ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#treizième-amendement-du-2026-12-26)).
- **Une procuration qui nomme une fiche effacée** ne sert plus (G19, FR-022). La même fonction le dit à l'ouverture de la séance, où elle ne compte
  pas au quorum, et de nouveau à chaque vote, où elle ne porte aucune voix. Un quorum acquis à l'ouverture le reste.
- **Un avoir déjà dû** à une personne effacée se rembourse (C19, FR-034). Ce geste n'appelle pas la fonction : il cite l'identifiant, n'écrit rien sur
  la fiche et ne crée aucune annonce à cette personne. Celles du syndic et du conseil restent.
- **Tout remboursement d'un avoir prend la fiche de la personne remboursée**, puis l'ACP, et relit sous les verrous si elle est effacée. Non : l'IBAN est chiffré
  avec sa clé, et elle est prévenue. Oui : avec la clé de la pièce du remboursement, sans annonce à elle. Effacée ensuite, l'IBAN part avec sa clé, comme le
  reste de sa fiche ([ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#dix-huitième-amendement-du-2026-12-26)).
- **Chercher une personne dans toutes les ACP.** Sans ACP posée, la base ne rend aucune ligne, et zéro ligne ne prouve rien. Une seule
  fonction du port `Depots` parcourt donc toutes les ACP inscrites. Elle pose chacune à son tour, dans la transaction du geste, avec une
  portée qui n'ouvre que les titres, les détentions, les désignations et, pour l'effacement, les passations non remises ; pour un accès à fermer, aussi les accords au courriel de cette personne et les
  liens de vente qu'elle a créés, les changements de compte de l'ACP qu'elle a faits et les délégations qu'elle a préparées, titre clos ou non : l'ACP,
  l'identifiant et le moment, ni IBAN, ni nom ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#dix-septième-amendement-du-2026-12-26)). Aucun
  accès à une ACP n'est délivré
  ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#quatorzième-amendement-du-2026-12-26)).
- **Un titre se cherche par deux côtés** : la personne qui l'a, et celle qu'il nomme comme représentant. L'effacement
  du représentant est donc retenu, « titre_en_cours », tant qu'un titre en cours ou à venir le nomme : c'est par ce titre qu'il agit (T8,
  A5). Le courriel d'un représentant de société syndic s'annonce dans chacune de ces ACP. Les annonces
  d'un second facteur retiré, d'un accès fermé et d'un nom corrigé comptent aussi ces titres (S5). Un titre clos ne compte plus.
- **« Ce titre compte-t-il ? »** : une seule fonction du domaine le dit, à partir du titre, des titres de syndic de la même ACP et du jour. Un
  titre en cours compte. Un mandat de syndic échu ne compte plus (M2). L'effacement et ces trois annonces l'appellent ; l'effacement y ajoute les
  titres à venir et les passations dont la remise n'est pas complète (A5, S5). Rien n'est stocké.
- **Une passation dont la remise est attendue et pas complète retient l'effacement** (A5), que le mandat soit échu, révoqué ou terminé par une démission, ou que
  le représentant ait quitté cette fonction. Décidé par le PO le 2026-12-27, à
  confirmer par l'ASBL avant toute donnée réelle. Elle compte pour le syndic sortant et, pour une société, pour la personne qui la représentait à la fin du
  mandat, même si la société reste syndic. Un titre clos pour « erreur de saisie » n'ouvre pas de passation : rien ne retient. Après un décès ou une dissolution,
  la passation s'ouvre sans remise attendue : elle ne retient personne, ni qui représentait la société dissoute. Les deux autres raisons gardent leur effet. La remise reste toujours ouverte à qui est retenu, un élément
  sans pièce se remettant avec une explication : personne n'est retenu sans pouvoir y mettre fin.
- **Ce que ce parcours rend** : pour l'effacement, retenu ou non, et la raison. Pour la liste des ACP d'un courriel ou de la commande du
  serveur, les ACP où écrire, et rien de plus. Aucun lot, aucune date, aucun nom.
- **Un parcours incomplet est une panne**, jamais un « rien trouvé ». Chaque ACP inscrite doit avoir répondu. S'il en manque une, la
  transaction s'annule et la réponse est 503, pour l'effacement avec la phrase de sa route : rien n'est effacé, aucune session n'est fermée,
  rien n'est annoncé.
- **L'effacement** cherche ainsi, dans toutes les ACP, un titre qui compte ou une désignation en cours, et ce qui est à venir, une fois la fiche verrouillée. S'il en trouve : 422
  `regle_non_respectee`, et `raison` dit laquelle des trois raisons joue : « titre_en_cours », pour un titre, y compris de représentant ;
  « mandataire_de_lot », pour une désignation ; « dossier_a_remettre », pour une remise pas encore complète. Dans cet ordre si plusieurs jouent. Ni l'ACP, ni
  le contenu du dossier ne sont dits (A5). Un autre mandataire désigné ne libère qu'au jour où sa désignation prend
  effet : la veille, l'effacement est encore refusé.
- **La remise du dossier** (M3, M6), pour tout syndic sortant. Après un décès ou une dissolution, il n'y en a pas : aucune remise, aucune échéance, aucun retard.
  Qui reçoit le dossier le lit aussitôt, et dépose une pièce retrouvée comme toute pièce. Les jours se comptent à l'heure de Bruxelles.

  | Quand | Ce qu'il lit par `GET /acps/{acp}/passations/{passation}` | Ce qu'il peut faire |
  |---|---|---|
  | jusqu'au 90e jour après son dernier jour, remise non déclarée | le dossier jusqu'à son départ | dire ce qui manque, déclarer la remise |
  | dès le 91e jour, remise non déclarée | la forme réduite : la sorte de chaque élément manquant, et la date limite | expliquer chaque élément, déclarer la remise |
  | remise déclarée incomplète, à tout moment | la même forme réduite : la sorte de ce qui manque encore, et la date limite | expliquer ce qui manque encore |
  | remise complète : une pièce ou une explication pour chaque élément | plus rien à ce titre | rien |

  - **D'où vient une pièce** : tant qu'il lit, il peut désigner une pièce déjà dans l'ACP et qu'il a le droit de lire. Il n'en dépose aucune. Une pièce qui
    manque se dépose par une personne qui en a encore le droit, par la route ordinaire. Sinon, il explique.
  - Trente jours est le délai du devoir : passé ce jour, le retard s'affiche et rien ne se ferme.
  - Un élément qui manque sans pièce ni explication : l'avertissement « remise » le nomme par sa sorte (§ 5). La personne continue : la remise
    s'inscrit incomplète, et nomme ce qui manque. Rien ne manque : la liste envoyée est vide.
  - **Une remise incomplète ne libère pas l'effacement** (A5) : elle se complète par la même route, `POST /acps/{acp}/passations/{passation}/remise`,
    avec une explication, jusqu'à ce que rien ne manque. La lecture ne se rouvre pas. Le jour de la remise reste celui de la déclaration.
  - **Une explication donnée ne se remplace pas** : ajout seul. Un élément qui ne manque plus rend 409 `etat_change`, et rien n'est inscrit.
  - Un successeur en fonction n'y change rien. **Reconduit**, l'ancien syndic retrouve son titre : la passation non remise passe à « fermée », dans la
    transaction qui confirme le titre. C'est alors ce titre qui retient l'effacement.
  - Aucune tâche de fond ne ferme la lecture : le serveur compare le jour à chaque appel.
- **Un titre de syndic inscrit depuis un PV compare deux jours** (M2, M7, M8). La demande dit le jour de l'assemblée et qui l'a
  convoquée : le syndic, les personnes de la règle M7, ou un juge. Tenue un jour sans syndic en fonction, ou convoquée par un syndic échu : le titre
  s'inscrit après l'avertissement « titre_de_syndic » (§ 5). Convoquée sans syndic ou par un juge, rien n'est à lire. Réponse absente : le titre
  s'inscrit avec la mention « convocation non précisée ». Pour un titre préparé dans KoproGo, le serveur connaît déjà l'assemblée. Ces deux réponses
  se gardent dans la trace, avec la personne qui les a données. Convoquer reste un droit du titre : un syndic échu ne l'a plus.
- **Préparer le titre d'un syndic élu « sans quorum » ou « adopté selon le PV »** (T10 ; PO, 2026-12-27). Le PV signé est déposé. Une administratrice
  envoie l'inscription du titre avec `preparer` : il naît « à confirmer » et n'ouvre rien. Une autre le confirme par la même route, avec
  `a_confirmer`. Chacune lit l'avertissement.
  - **Le serveur compare des personnes, pas des comptes ni des titres.** Celle qui a préparé, tenu la séance ou déposé le PV est refusée à la
    confirmation : 403, « titre_prepare_par_la_meme_personne ». Un tel titre envoyé en une fois : « titre_par_une_seule_personne ».
  - Seul le titre de **syndic** suit cette voie. Un conseil, un commissaire, une délégation ou une révocation nés d'une telle décision sont refusés,
    « decision_sans_titre ».
  - Une seule administratrice ne suffit donc pas : l'ACP en fait ajouter une seconde (S5).
- **Un mandat de syndic voté pour plus de trois ans** se prépare avec la durée votée, `fin_votee`. `fin`, le dernier jour du pouvoir, reste à trois ans
  au plus (M1). L'avertissement montre les deux jours.
- **Relues par qui confirme** (T10) : `assemblee_le` et `convoquee_par` sont dans le titre à confirmer, pour l'administratrice seule. Elle les
  renvoie en confirmant. Changées depuis : 409 `etat_change`. Une décision ne donne qu'un titre : même personne, même nature, même jour d'assemblée.
- **Un PV signé avant l'échéance, déposé après** (T10, S1, G19) : une administratrice le dépose, une autre inscrit le titre, le nouveau syndic
  dépose le PV dans l'assemblée. La signature ne prépare pas une seconde fois ce titre : même personne, même nature, même jour d'assemblée. Le parcours
  13 le joue.
- **Finir une désignation ne prend pas la fiche du mandataire.** La confirmation ne lit ni n'écrit cette fiche, et elle ne fait que
  libérer. L'effacement qui la croise voit la désignation encore en cours et il est refusé, ou finie et il passe. Une fiche ne se
  verrouille que si le geste peut y ajouter un titre ou une désignation.
- **Citer une fiche n'attend pas son verrou.** Un acte écrit sous le verrou de l'ACP nomme souvent une personne. S'il attendait la
  fiche, l'ordre serait renversé sans qu'on le voie. Le moyen se choisit et s'éprouve avec l'incrément qui introduit ce verrou.
- **Une transaction par geste.** Refusé, rien n'a changé. Aucun appel vers l'extérieur sous ce verrou, sauf la signature.

| Envoyés ensemble | Qui passe d'abord | Ce qui arrive |
|---|---|---|
| Clôture et constat | la clôture | elle passe. Le constat est inscrit, et l'exercice clos ne change pas |
| | le constat | la clôture avertit, et nomme la vente. Continuée, elle passe (C20) |
| Clôture et confirmation | la clôture | elle avertit : la vente est à confirmer. Continuée, elle passe, et la confirmation donne ensuite une écriture corrective (C19, C20) |
| | la confirmation | la clôture passe, et partage l'exercice |
| Confirmation et constat, même « sans suite » | la confirmation | le constat est refusé (409) |
| | le constat | la confirmation est refusée (409) |
| Reprise corrigée et confirmation | la reprise | la confirmation revérifie les dates : l'acte est refusé s'il est d'avant elle (422) |
| | la confirmation | la reprise ne se corrige plus (422) |
| Reprise corrigée et clôture | la reprise | la clôture compte depuis elle |
| | la clôture | la reprise ne se corrige plus (422) |
| Première reprise et confirmation d'un transfert | la reprise | la confirmation passe, si l'acte est après elle |
| | la confirmation | elle est refusée : la reprise manque (422). La reprise s'inscrit ensuite |
| Clôture et constat de correction | la clôture | elle passe. La correction est refusée : un exercice est clos (422) |
| | le constat | la clôture avertit : la correction est à confirmer. Continuée, elle passe (C20) |
| Correction et transfert du même lot, à confirmer | la correction | elle passe. Le transfert est vérifié ensuite, sur les bons titulaires |
| | le transfert | il est refusé : la correction attend (422) |
| Correction confirmée et appel envoyé | la correction | l'appel part au nom de la bonne personne |
| | l'appel | il passe à elle avec les autres |
| Deux notes de crédit sur une charge | l'une | l'autre est refusée si leur somme dépasse la charge (422) |
| Lot retiré de l'acte de base et premier montant à son nom | l'acte de base | le montant est refusé : le lot n'y est plus |
| | le montant | le lot ne se retire plus (422) |
| Deux inscriptions de titulaires sur un lot | l'une | l'autre est refusée : le lot a déjà un titulaire (422) |
| Titre de syndic inscrit ou confirmé, et courriel de la même fiche changé | le titre | le changement est annoncé à tous dans cette ACP aussi |
| | le courriel | le titre lit la fiche d'après. Courriel retiré, il est refusé (A5). Remplacé, le titre s'inscrit, et le changement n'est pas annoncé à tous dans cette ACP |
| Titulaires inscrits, ou constat confirmé, et courriel d'une de ces fiches changé | les titulaires | le changement est annoncé dans cette ACP aussi, à la personne |
| | le courriel | la confirmation compare au nouveau courriel : autre que celui du constat, elle est refusée (422) |
| Titre ou titulaire inscrit, et effacement de la même personne | le titre | l'effacement est refusé : un titre compte, ou est à venir (A5) |
| | l'effacement | le titre est refusé, raison « fiche_effacee » (422) |
| Mandataire d'un lot inscrit et effacement de la même personne | l'inscription | l'effacement est refusé, raison « mandataire_de_lot » (422) |
| | l'effacement | l'inscription est refusée, raison « fiche_effacee » (422) |
| Constat confirmé et mandataire du même lot inscrit | la confirmation | l'inscription relit les titulaires : ceux d'après la confirmation ont donné la désignation |
| | l'inscription | la confirmation en tient compte : la désignation finit, ou continue, selon B3 |
| Constat confirmé qui finit une désignation, et effacement de ce mandataire | la confirmation | l'effacement passe, si rien d'autre ne le retient |
| | l'effacement | il est refusé (422). Refait après la confirmation, il passe |
| Titre de syndic clos et constat | la clôture du titre | le constat est refusé : le titre ne le permet plus (403) |
| | le constat | il est inscrit, et se confirme |
| Constat remplacé et confirmation par la même personne | l'un ou l'autre | la confirmation est refusée : cette personne a inscrit un constat du dossier (403) |
| Premier titre de syndic et validation d'un acte de base | le titre | l'acte suit la règle d'après ce titre (B2) : qui l'a écrit ou corrigé ne le valide pas (403) |
| | la validation | elle suit la règle d'avant. Le titre s'inscrit ensuite |
| Validation d'un acte de base et correction de son brouillon | la validation | la correction est refusée : l'acte n'est plus un brouillon (409) |
| | la correction | la validation est refusée : le brouillon a changé (409). Relu, il se valide par une personne qui n'y a pas touché |
| Premier titre de syndic et titulaires d'un lot déjà dans l'acte | le titre | l'inscription passe, et tous sont prévenus |
| | l'inscription | elle passe. Le titre s'inscrit ensuite |
| Acte de base corrigé et constat sur un lot | l'acte | le constat est vérifié sur les lots du nouvel acte |
| | le constat | le lot ne se divise pas (422). Renuméroté, il reste le même lot : le constat se confirme ensuite |
| Deux corrections de l'acte de base | l'une | l'autre remplace un acte qui n'est plus le dernier : refusée (409) |
| Point ajouté et convocation | la convocation | le point est refusé : elle est partie |
| | le point | la convocation le porte |
| Vote, et arrivée ou départ de la même séance | l'un ou l'autre | la majorité se calcule avec ceux qui étaient là au moment du vote, quel que soit l'ordre d'arrivée (G17) |
| Présence ou vote corrigé, et PV signé | la signature | la correction est refusée : le PV signé est déposé (G17) |
| | la correction | la signature relit le PV : il ne dit plus ce qui est inscrit. Refusée (409), il se rédige de nouveau (FR-024) |
| Présence ou vote corrigé, et PV signé sur l'ancien texte | la correction | le PV rédigé est périmé. La signature nomme le document signé (`document`) : ce n'est plus le dernier, 409 `etat_change`, « pv_perime » |
| PV rédigé de nouveau et PV signé | la signature | la rédaction est refusée : le PV est validé |
| | la rédaction | la signature est refusée (409) |
| Deux dépôts du même PV, par la personne qui a convoqué et par le syndic (M21) | l'un ou l'autre | le second est refusé, 409 « pv_deja_depose ». Une seule annonce, et les titres ne se préparent qu'une fois |
| Charge payée et charge annulée | le paiement | l'annulation est refusée : la charge est payée (422) |
| | l'annulation | le paiement est refusé (409) |
| Deux litiges qui citent la même charge | l'un | l'autre est refusé : la charge est déjà liée (422), sauf un recours qui cite le premier |
| Litige remplacé et jugement qui le cite | le remplacement | le jugement qui cite le premier est refusé (409) ; il se refait sur le second |
| | le jugement | le second litige le reprend, et les parts suivent. Un jugement qui attend un accord aussi, sans effet d'ici là (C15) |
| Accord sur un jugement, et jugement inscrit de nouveau | l'accord | le premier vaut. Le second le corrige, et attend à son tour s'il vient du même syndic |
| | l'inscription | l'accord est refusé, 409 `etat_change` : elle relit |
| Deux paiements d'une même charge, ou deux contre-passations d'un même encaissement | l'un | l'autre est refusé |
| Compte de l'ACP changé et accès de qui agit fermé | le changement | il vaut, et la fermeture le liste |
| | la fermeture | le changement est refusé (401), et la liste ne le porte pas |
| Titre clos et accès de qui agit fermé | la clôture | elle vaut |
| | la fermeture | la clôture est refusée (401) : le titre reste, et aucun accès n'est rendu à personne |
| Avoir remboursé et effacement de la même personne | le remboursement | il passe, l'IBAN sous la clé de la personne. L'effacement passe ensuite, si rien ne le retient |
| | l'effacement | le remboursement passe, l'IBAN sous la clé de la pièce, sans annonce à cette personne |
| Nom corrigé et confirmation | l'un ou l'autre | la confirmation compare au nom inscrit quand elle le lit. Refusée, elle se refait |

**Inscrire des titulaires sans vente** : pour un lot sans titulaire, et lui seul. L'administratrice n'inscrit que les
premiers. Ensuite, tout changement passe par un constat du syndic : vente, autre transfert, ou correction des premiers
titulaires (C8). Un lot né d'une division a déjà les siens : ceux du lot divisé (B2). Aucun appel ne part tant qu'un lot n'a pas
de titulaire (C8). Après le premier titre de syndic :

- un lot qui n'en a jamais eu, et qui était déjà dans l'acte de base avant ce titre, s'inscrit encore ainsi ;
- un lot ajouté par un acte validé depuis, né d'une correction, prend les titulaires de son lot d'origine. S'ils sont autres, ou
  si le lot est neuf et ne vient d'aucun autre, il passe par un constat de correction, même après une clôture. L'inscription
  directe est refusée (422). L'écran le dit avant la validation de l'acte.

Dans le premier cas, et pour un lot né d'une correction avant ce titre, l'annonce `titulaires_inscrits` part à tous. Elle dit le
lot et le jour, sans nommer personne (S4).

**Valider un acte de base** : le premier acte, un acte modificatif ou une erreur de saisie.

- **L'auteur de chaque écriture** est gardé avec le brouillon : qui l'a envoyé, puis qui l'a corrigé. C'est la personne, jamais son
  titre. Corriger ajoute un auteur, n'en retire aucun.
- **Après le premier titre de syndic**, tout acte de base est validé par une personne qui n'est pas dans cette liste, même si seule
  la date d'effet change (B2). Sinon 403 `titre_insuffisant`, et l'acte reste un brouillon. Un brouillon écrit avant ce titre et
  validé après suit la même règle. Un nouveau brouillon part d'une liste vide.
- **Un numéro de l'acte remplacé garde l'identifiant de son lot**, dans tout acte qui le remplace. Si `issu_de` donne ce numéro à un
  autre lot : 422 `regle_non_respectee`. Un lot réuni à un autre peut garder le sien.
- **Ce que le cas d'usage reçoit** : l'`AccesRegistre`, avec la personne connectée, l'acte et la version lue. **Ce qu'il relit sous le
  verrou** : la version du brouillon, ses auteurs, l'existence d'un premier titre de syndic, l'acte remplacé et ses lots, les
  constats qui attendent.

**La pièce d'un acte de base** (B2, S1) :

- **À l'envoi et à la correction** d'un brouillon, la pièce citée est de nature « statuts », déposée par une administratrice agissant
  comme telle. Sinon 422 `regle_non_respectee`. Une pièce inconnue reçoit le même refus. La nature et la qualité de qui dépose sont
  gardées au dépôt et ne changent plus. La pièce du fondement, jugement ou décision, n'est pas concernée.
- **La lire avant de valider** : la route qui lit une pièce, avec l'`AccesRegistre`. Le cas d'usage relit quatre faits dans une même
  transaction : la nature de la pièce, la qualité de qui l'a déposée, un brouillon qui la cite et peut encore être validé, l'absence
  de la lectrice parmi ses auteurs. S'il en manque un, la réponse est celle d'une pièce qu'elle ne peut pas lire. Un brouillon qui
  remplace un acte déjà remplacé n'attend plus.
- **Trace** : une ligne dans `journal_des_gestes`, écrite avant d'envoyer le fichier : la lecture, la personne, la pièce, l'acte, le
  moment. Si elle ne s'écrit pas, rien n'est rendu.

**Corriger l'acte de base** (« erreur de saisie ») : les règles sur les lots se vérifient à l'envoi, puis de nouveau à la
**validation**, sous le verrou. Après le premier titre de syndic (B2) :

1. chaque lot de l'acte remplacé est repris, ou cité par un autre (`issu_de`) : sinon 422, et le lot est nommé ;
2. un seul lot cite l'ancien, sous un numéro neuf : c'est le même lot. Il garde identifiant, titulaires et montants ;
3. un lot déjà inscrit en remplace un autre s'il a les mêmes titulaires, avec les mêmes droits : sinon 422, et les deux
   lots sont nommés.

**Inscrire ou confirmer un titre** (T10) :

```
 administratrice ──► code récent ──► forme ──► verrou des fiches nommées ──► verrou de l'ACP
   0. est-ce un titre pour elle-même, à son nom ou comme représentante ? 403 titre_insuffisant
      a-t-elle préparé ce titre ? 403 titre_insuffisant
      un syndic a-t-il encore un courriel, même à confirmer ? sinon refusé (A5)
   1. le titre, sa pièce ; preuve
   2. annonce
```

| D'où vient le titre | Qui l'a préparé |
|---|---|
| une assemblée tenue dans KoproGo | qui a tenu la séance, déposé son PV, ou déposé la requête de convocation |
| une délégation | qui l'a préparée |
| un PV d'avant l'inscription de l'ACP, ou le ROI | personne, jusqu'au premier titre de syndic ; ensuite, qui l'a déposé |
| un jugement | personne |

- **Ouvrir la séance, noter une présence, un vote, produire le PV ou le signer** : chacun de ces gestes, c'est tenir la séance.
- **Ce que le cas d'usage reçoit** : l'`AccesRegistre`, avec la personne connectée, la pièce, et le titre préparé s'il est cité.
- **Aucun titre pour soi** (S3, T8) : l'`AccesRegistre` dit qui est connecté, il ne tient pas cette règle à lui seul. Le cas d'usage, le même
  pour inscrire et pour confirmer, compare cette personne à celle du titre **et** à son représentant, dans la demande et dans le titre
  préparé. L'une des deux : 403, raison « titre_pour_soi », rien n'est écrit. Un jugement ne fait pas exception.
- **Les fiches à verrouiller** sont celles de la demande : la personne et, pour une société, son représentant. Si le titre préparé en
  nomme d'autres, le geste est refusé, sans prendre un verrou de plus : un titre préparé se confirme tel quel (T10).
- **Ce qu'il relit sous les deux verrous** : les fiches, le titre préparé, l'assemblée ou la délégation dont il vient, la pièce et sa nature, les
  auteurs de chacun, et l'existence d'un premier titre de syndic. Le lien se cherche par le titre cité **et** par la pièce : ne pas
  citer le titre préparé ne change rien.
- **L'auteur est une personne**, gardée avec le geste. Le titre sous lequel elle a agi ne compte pas. Les auteurs d'une séance, d'un
  dépôt et d'une délégation sont écrits avec eux, et ne se corrigent pas.

**Mettre fin à un titre de syndic avant son terme** (T10) : la clôture, en deux gestes, `preparer` puis `a_confirmer`, quel que soit le motif : révocation,
démission, décès, dissolution, représentant parti, erreur de saisie. (PO, 2026-12-27, pour une révocation « sans quorum » ou « adoptée selon le PV » ; le reste, forme comprise,
décidé par délégation)

- **En un seul geste** : 403 « titre_par_une_seule_personne ». Le serveur lit la nature du titre, il ne la demande pas. Tout autre titre se clôt en un geste.
- **Ce qu'elle relit sous le verrou de l'ACP** : le titre, la pièce, les auteurs de chaque geste, la personne élue à sa place, le représentant de chacun, et s'il y a
  un autre titre de syndic prêt. Pour une révocation par l'assemblée, aussi la décision qui révoque ce syndic et le PV signé.
- **Qui ne confirme pas** : qui a préparé, tenu la séance, déposé le PV ou la requête, 403 « titre_prepare_par_la_meme_personne » ; le syndic en place, la
  personne élue, et leur représentant, 403 « titre_pour_soi ». Des personnes se comparent, jamais des titres.
- **Ce que lit qui confirme** : `motif`, `effet`, le jour dit par la pièce, et `nature_de_la_piece`. S'ouvrent aussi : le PV signé d'une révocation, la lettre d'une
  démission, l'acte de décès (Décidé par le PO le 2026-12-28, S1). Les deux dernières passent par la route qui lit une pièce, comme celle d'un acte de base : sous une même
  transaction, le cas d'usage relit la nature, la fin préparée qui la cite et attend encore, et le droit de confirmer. La trace s'écrit d'abord. Lire n'est pas
  obligatoire. Toute autre pièce est dite « réservée ».
- **Une préparation ne se retouche pas** : une neuve remplace celle qui attend. Confirmer l'ancienne : 409 `etat_change`.
- **Le jour se lit une fois**, dans l'`Horloge`, sous le verrou. Le dernier jour est celui de la confirmation, compté en entier, ou le jour dit s'il vient plus tard.
  Jamais après le terme. Le jour dit, facultatif, se garde à côté. Un titre pas encore commencé ne commence pas.
- **Jugement** : une personne l'inscrit (A7), et un syndic partie adverse attend un accord (C15). La fin du titre qu'il décide se prépare et se confirme comme les autres.
- **Un paiement du syndic part en même temps** : le verrou les range. Le jour de la confirmation, le paiement vaut dans les deux ordres, car le mandat court
  encore. Il relit le titre sous le verrou, et non au début de la demande : le lendemain, il est refusé, 403 `titre_insuffisant`, « mandat_echu », et rien
  n'est écrit.
- **Deux confirmations, ou un mandat fini autrement** : la seconde reçoit 409 `etat_change`. Rien n'est écrit deux fois.
- **Un titre de remplaçant prêt ou retiré entre l'avertissement et la confirmation** change les situations, donc l'empreinte : l'avertissement revient.
  « Sans syndic ensuite » se dit pour tous les motifs.
- **Sans confirmation**, le mandat continue. Après deux jours, le travail de fond écrit « fin_de_mandat_a_confirmer », une seule fois par préparation.
- **La passation s'ouvre dans la même transaction**, avec le dernier jour. Aucune pour une erreur de saisie.

**Donner l'accord à un jugement** (Décidé par le PO le 2026-12-28, C15, FR-027). La forme est décidée par délégation du PO : la même route `POST /acps/{acp}/jugements`,
avec `a_confirmer` et l'`empreinte` lue.

- **Quand il attend** : à l'inscription, si la personne qui agit est syndic et partie adverse du litige cité, ou d'un litige qui attaque la décision citée. Le serveur le
  juge une fois. Le titre perdu ensuite n'y change rien.
- **Ce que lit l'administratrice** : `jugements_a_confirmer`, avec l'ACP, puis la pièce. Une seule fonction dit qui peut donner l'accord ; la liste, la pièce et
  l'accord l'appellent. Pour les autres administratrices, la liste manque et la pièce répond comme une inconnue.
- **La lecture se cherche dans `journal_des_gestes`** : même personne, même pièce, même jugement. Rien n'est cru de la demande. Aucune : 403 « jugement_pas_lu ».
- **L'empreinte** porte tout ce qu'elle a lu, pièce comprise. Le serveur la recalcule sous le verrou de l'ACP. Différente : 409 `etat_change`.
- **À l'accord**, dans une transaction : l'issue, la décision, les parts, l'écriture corrective et l'annonce, au jour de l'`Horloge`. Le jour du jugement se dit, il ne compte pas.
- **Sans accord**, rien ne change. Après deux jours, le travail de fond écrit « jugement_a_confirmer », à tous les copropriétaires, une seule fois par inscription.

**Lier des charges à un litige** (C14, C15, FR-027, FR-032) : `charges` et `charges_retirees`, à l'inscription du litige ou à son remplacement. (Décidé par délégation du PO)

- **Sous le verrou de l'ACP**, le geste relit chaque charge et ses liens. La base porte la même règle : une charge n'a qu'un lien en vigueur par suite de recours.
- **Deux gestes simultanés sur une même charge** : le premier la lie, le second est refusé, 422 « charge_deja_liee », et rien de lui n'est écrit.
- **Refusés** : un brouillon ou une charge annulée, « charge_pas_validee » ; une charge inconnue ou d'une autre ACP, « charge_inconnue », même réponse ; retirer une
  charge qui n'est pas liée au premier litige, « charge_pas_liee ».
- **Le procès est déjà jugé** : dans la même transaction, les exercices ouverts se recalculent et chaque exercice clos touché reçoit son écriture corrective.
- **Une note de crédit** suit la charge qu'elle corrige. Elle ne se cite pas.
- **Syndic partie adverse**, cité ou représentant d'une société citée : 403 `titre_insuffisant`, « syndic_partie_adverse », s'il cite une charge en inscrivant un
  litige ou un recours, remplace le litige, ou encode une charge qui le cite. Une seule phrase pour tous ces gestes. Le premier litige ou le second suffit.
  - **Restent permis** : inscrire le litige ou un recours sans charge, la fin sans jugement, le jugement, une charge sans litige. Les liens déjà faits restent.
- **Ordre des refus**, sur `POST /acps/{acp}/litiges` : titre, droit de lire le litige, partie adverse, code récent si le litige en remplace un autre, le
  rôle, puis les charges. Sur `POST /acps/{acp}/charges` : titre, droit de lire le litige sous ce titre, sinon « litige_inconnu », partie adverse, puis le reste.
  - Aucune charge ne se lit avant. Partie adverse et droit de lire se relisent sous le verrou.
  - Un délégué et le comptable externe ne lisent aucun litige sous ce titre : « litige_inconnu », même si un autre de leurs titres l'ouvre. Aucun brouillon ne naît.
- **Litige d'avant** : inconnu, d'une autre ACP ou illisible sous ce titre, 404, la même réponse. Le rôle ne se compare qu'ensuite, sous le même verrou : différent, 422
  « role_different », et rien ne s'inscrit. Absent, il est celui du litige d'avant.
- **Décision attaquée** : relue sous le même verrou. Inconnue ou d'une autre ACP : 422 « decision_inconnue », mêmes mots. Sans elle, l'écran montre une ligne sous
  le champ, et le serveur ne dit rien.

**Inscrire le mandataire d'un lot** (B3) : le cas d'usage reçoit l'`AccesRegistre`, avec la personne connectée. Si elle est la
mandataire à inscrire : 403. Il verrouille la fiche du mandataire, puis l'ACP, et relit la fiche et les titulaires du lot. Ils sont
écrits avec la désignation, quel que soit son jour d'effet : ce sont eux qui l'ont donnée. L'annonce `mandataire_inscrit` part à chacun des titulaires.

**Finir une désignation** (B3, C8) : aucun geste à part. La confirmation d'un transfert ou d'une correction écrit les détentions, et la
fin s'en déduit dans la même transaction, au jour d'effet et non au jour de la confirmation. Un appel ordinaire parti au nom de ce
mandataire depuis ce jour passe, dans cette transaction, à la personne que C5 désigne. Aucune annonce de plus.

**Annoncer aux personnes concernées** : `decision_annulee` part à tous les copropriétaires, pour une décision annulée ou réformée par
un jugement (A7). `decision_retablie` aussi, quand elle reprend son effet, par un jugement corrigé ou un recours (C15). `paiement_contre_passe` part à la
seule personne concernée, et le courriel n'a pas de montant (C16). Chacune est
écrite dans la transaction du geste.

**Clore un exercice**, sous ce verrou, dans l'ordre ci-dessous. Un constat inscrit retient la clôture. Une vente pas encore
constatée ne la retient pas (C20) :

1. un exercice plus ancien est ouvert : refusé (C20) ;
2. aucune reprise n'est inscrite : refusé (C8). Elle s'inscrit, même à zéro ;
3. une charge de l'exercice est en brouillon : refusé (A1) ;
4. une correction de premiers titulaires est à confirmer : refusé (C20) ;
5. le dernier constat d'une vente est à confirmer, et son acte **ou** sa jouissance tombe au plus tard le jour de la
   clôture : refusé, et la vente est nommée (C20). Un constat « sans suite » ne retient rien ;
6. l'écart de chaque titulaire, puis le roulement permanent ; les parts de chaque charge sont gardées ; preuve et annonce.

**La première reprise** (FR-016) s'inscrit à tout moment, si sa date n'est pas après celle d'un appel, d'une charge ou d'un paiement déjà
inscrit. Sans elle, aucun transfert ne se confirme et aucun exercice ne se clôt : rien ne peut donc la figer avant qu'elle
existe. **La corriger** suit la même règle de date. C'est refusé, en plus, dès qu'un exercice est clos ou qu'un transfert est
confirmé. Une correction des premiers titulaires n'est pas un transfert : elle ne la fige pas (C8).

### Ouvrir une session, créer un lien

```
 état lu, avec sa version ──► vérification ──► verrou de la fiche ──► état relu ──► écriture
                              mot de passe,                          changé : refus
                              code, sans verrou
```

- **Relu sous le verrou, dans la transaction qui écrit** : fiche effacée, accès fermé, version du mot de passe, second facteur, courriel. Un
  numéro sur la fiche, la **version de l'accès**, avance à chaque changement de l'un d'eux. Un code de secours, un code de l'application et un
  lien sont relus aussi : chacun ne sert qu'une fois.
- **Le hachage ne se calcule jamais sous le verrou**, ni pour vérifier un mot de passe, ni pour en poser un. Pour un lien : lien vérifié, mot de
  passe jugé puis haché, verrou pris, lien et état relus.

| Geste | Si l'état a changé depuis la vérification |
|---|---|
| `POST /session` | la même réponse qu'une connexion ratée : 401 `connexion_refusee` |
| `POST /activation`, avec un jeton | 422 `champ_invalide`, « lien_inutilisable » |
| `POST /activation`, courriel seul | 202, déjà rendu avant tout verrou ; aucun lien n'est créé |
| `POST /moi/second-facteur`, `PUT /moi/coordonnees`, `POST /moi/effacement` | la session est relue aussi. Fermée : 401 `non_connecte` |

Dans les quatre cas, rien n'est écrit ni effacé : ni session, ni lien, ni secret, ni mot de passe, ni fiche.

**Un appareil reconnu** (SEC-004, SEC-005, SEC-018) : règles et tests dans
[sécurité, § 5](securite.md#un-appareil-reconnu-sec-004-sec-005-sec-018).

- La marque est tirée au hasard et posée après une connexion entière, dans un cookie à part, `HttpOnly`, `Secure`, `SameSite=Strict`. La base n'en garde que l'empreinte, liée à la personne.
- **Deux compteurs par personne**, écrits sous le verrou de sa fiche : les échecs hors d'un appareil reconnu, quatre-vingt-dix au plus, et ceux des
  appareils reconnus ensemble, dix au plus. Le premier plein, un nouveau lien est demandé ailleurs. Le second plein, les marques sont annulées.
- La marque n'ouvre rien seule : le mot de passe et le code restent demandés. Une réussite sur un appareil reconnu ne remet pas l'autre compteur à zéro.
- Elle finit quatre-vingt-dix jours après la dernière connexion entière, et tout de suite avec un mot de passe posé, un accès fermé, une fiche effacée ou
  une restauration, dans la transaction de ce geste.
- La réponse est la même avec ou sans marque, courriel connu ou non. Le même travail se fait avant de répondre, hachage compris (SEC-006).

**Réglage du mot de passe** : Argon2id, 19 456 Kio, deux passes, un fil, au moins. Quinze caractères au moins
([ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#vingtième-amendement-du-2026-12-27)).

**L'origine d'une demande** (SEC-016) : toute route qui écrit compare l'en-tête `Origin` à l'adresse du produit, avant de lire la session. Autre origine, ou
en-tête absent : 403 `origine_refusee`, et rien n'est écrit. Une route qui lit ne modifie jamais rien. **Aucune adresse de retour** n'est reçue à la
connexion : l'écran ouvre toujours la même page.

**Mot de passe oublié** : la réponse part avant toute recherche de la fiche et tout verrou.

```
 courriel ──► forme, limite ──► demande gardée ──► 202      puis, par le travail de fond :
              422, 429          échec : 503                 fiche cherchée ──► verrou, état relu ──► lien et courriel en file, demande effacée
```

- **Limite** : cinq demandes par quinze minutes pour un même courriel, trente pour une même origine. Au-delà : 429 `trop_d_essais`, la même réponse pour un
  courriel inscrit et un inconnu, et rien n'est gardé. Une demande refusée ne compte pas ; une connexion ratée non plus. Chiffres décidés par délégation, non
  mesurés.
- **La demande gardée** est la même ligne dans tous les cas : l'empreinte du courriel et le moment. Jamais le courriel en clair.
- **Pas de fiche, ou un état qui ne permet pas de lien** : la demande est effacée, sans lien.
- **Si la suite échoue** : rien n'est écrit et la demande reste. Le travail de fond recommence, une heure au plus après la demande, puis l'efface. Un
  arrêt du serveur ne la perd pas. Lien et effacement de la demande sont dans la même transaction : jamais deux liens pour une demande.
- **Ce que la personne voit** : aucun courriel n'arrive, et elle demande de nouveau. Le journal du serveur compte les demandes abandonnées, sans dire
  pour qui.

**Créer un lien de vente** : session, titre et code récent, forme, puis verrou de la fiche de qui le crée, verrou de l'ACP. Session, titre et
dossier sont alors relus, dans cet ordre : 401 `non_connecte`, 403 `titre_insuffisant`, 409 `etat_change`.

| Geste | Ce qu'il fait des liens de vente déjà créés par cette personne |
|---|---|
| Accès fermé | il les retire, dans chaque ACP, même là où son titre est clos (S5, FR-050) |
| Mot de passe posé | rien : il ferme les sessions et annule les liens d'activation |
| Titre clos | rien : le lien vit jusqu'à sa fin, trente jours au plus, ou son retrait |
| Fiche effacée | rien de plus : aucune règle ne le retire. Le lien vit jusqu'à sa fin, trente jours au plus, ou son retrait |

**Ce qui ferme des sessions**, et prend ce même verrou :

| Geste | Ce qui se ferme |
|---|---|
| Mot de passe posé par un lien | toutes les sessions, tous les autres liens |
| Second facteur activé ou remplacé | les autres sessions |
| Second facteur retiré par la commande | toutes les sessions, les codes de secours |
| Accès fermé, effacement | toutes les sessions, tous les liens d'activation, le mot de passe, le second facteur, les codes |

- **Un courriel changé** ne ferme pas de session. Il annule les liens partis à l'ancien, sous le même verrou.
- **Se déconnecter** ne ferme que sa propre session, sans ce verrou. **Le rejeu du journal** annule tout, service fermé.
- **Aucune session ne se prolonge** : douze heures au plus, depuis son ouverture. Un code récent demande une nouvelle connexion, avec les mêmes
  relectures. Aucune session ouverte ne reçoit un nouveau moment de code.

### Six chemins particuliers

**Un geste sensible** (la liste est dans [sécurité, § 5](securite.md#5-ce-que-chaque-test-doit-voir)) :

```
 geste ──► session de moins de quinze minutes ? ── oui ──► suite normale
                      │ non
                      └──► 403 code_recent_requis ──► POST /session, avec le code ──► on recommence
```

Le moment du dernier code est gardé avec la session. Le geste n'est ni gardé, ni rejoué par le serveur : la personne
le refait. Qui n'a pas de second facteur redonne son mot de passe.

**Changer son courriel** : `PUT /moi/coordonnees` garde la nouvelle adresse à part et y envoie un lien. L'ancienne
adresse reste en service et reçoit un avertissement. `POST /activation`, avec le jeton du lien et son usage, fait le
changement. Aucun mot de passe n'est demandé, aucune session n'est ouverte. Un jeton ne sert qu'à son usage. Sans
confirmation, rien ne change. La réponse ne dit jamais que l'adresse est déjà celle d'une autre personne.

**Saisir le courriel ou l'adresse d'une fiche** : `POST /personnes`, à l'administratrice. Sans fiche visée, il inscrit. Avec
une fiche visée, il ajoute, remplace ou retire le courriel, ou corrige l'adresse postale : une seule chose à la fois.

```
 titre ──► code récent ──► forme et motif ──► verrou sur la fiche ──► fiche effacée ? ──► version ──► règles ──► écriture
 403        403             422                                       422                 409         422
```

- **L'ordre compte.** Le titre passe avant tout : une autre personne reçoit le même refus, que le courriel soit connu ou
  non. Dire qu'une fiche le porte déjà n'est permis qu'à l'administratrice, et seulement ici.
- **Règles relues sous le verrou**, dans cet ordre : la fiche est-elle effacée ? alors 422 `regle_non_respectee`, « fiche_effacee ». La version
  lue est-elle la bonne ? sinon 409 `etat_change`. Le compte est-il encore fermé ? Le courriel est-il libre ? C'est la contrainte de la base qui tranche, pas une lecture faite avant.
- **Fiche d'une administratrice** : refusé (422), compte ouvert ou non. Le cas d'usage reçoit l'`AccesRegistre` et relit sous le verrou
  de la fiche si la personne visée est administratrice. La commande du serveur fait ce geste (§ 9 bis).
- **Fiche d'un syndic**, ou du représentant d'une société syndic, compte pas ouvert : un courriel ajouté, remplacé ou retiré est annoncé
  à tous les copropriétaires de chaque ACP où ce titre est inscrit, sans montrer le courriel (A5). La première
  inscription n'est pas un ajout. Ces ACP se lisent sous le verrou de la fiche, puis se verrouillent dans l'ordre dit plus haut.
- **Écriture** : courriel, ancien lien annulé, nouveau lien, trace, annonces et courriel en file, en une transaction.
  Refusé, rien n'a changé : ni la fiche, ni l'ancien lien, ni la trace.
- **L'usage du lien prend le même verrou.** Le lien d'abord, le compte est ouvert et le geste est refusé. Le geste d'abord,
  l'ancien lien est refusé.
- **Corriger l'adresse** suit le même ordre et le même verrou. Ni le courriel, ni son lien, ni son délai ne changent.
- **Annonces d'une adresse corrigée** : l'administratrice la reçoit toujours dans la réponse. Dans chaque ACP où la
  personne a un titre, le syndic et le conseil voient seulement qu'une adresse a changé, sans la lire. Qui poste est dans
  la [matrice](matrice-des-roles.md#qui-poste-une-annonce). Limite de la 0.1.0 : aucune réponse ne montre l'ancienne
  adresse.
- **Annonces d'un courriel** : une par ACP où la personne a un titre, à elle seule. Le syndic et le conseil voient qu'il faut la poster.
  Si la personne n'a aucun titre, ou si dans une de ses ACP nul autre au syndic ou au conseil n'a de compte ouvert, la
  réponse la rend à l'administratrice (`annonce_a_poster`). Le serveur ne lit dans l'ACP que ce oui ou non.
- **Limite** : cette annonce n'est rendue qu'une fois. Si la réponse se perd, l'administratrice refait le geste.

**Constater** une vente, un autre transfert ou une correction (C8) :

```
 titre de syndic en fonction ──► code récent ──► forme ──► verrou de la fiche de qui agit ──► verrou de l'ACP
   0. la session est relue : fermée ? 401 non_connecte ; puis le titre : clos ou échu depuis ? 403
   1. le dossier, le lot et les dates
   2. le constat, avec la personne qui agit ; preuve
```

- **Ce que le cas d'usage reçoit** : un `AccesAcp`, qui porte la personne, son titre et la société représentée, et le `Jour` de
  l'`Horloge`. Jamais un jour envoyé par l'écran.
- **Aucune attente** : un syndic en fonction constate dès que son titre est inscrit (C8).
- **« Sans suite »** passe par la même route. Il ne nomme personne.

**Confirmer le nouveau titulaire** : un seul geste, une seule transaction. Tout passe, ou rien.

```
 verrou des fiches nommées ──► verrou de l'ACP
   0. la personne a-t-elle inscrit un constat de ce dossier, même remplacé ou « sans suite » ? 403 titre_insuffisant
      une fiche nommée est-elle effacée ? 422 regle_non_respectee, « fiche_effacee ». Le syndic remplace le constat
      le constat envoyé est-il le dernier ? sinon 409 etat_change, et rien ne change
      les titulaires envoyés sont-ils ceux du constat ? sinon 422 regle_non_respectee
      la reprise est-elle inscrite ? une correction de ce lot attend-elle ? sinon, ou si oui, 422
      ses dates tiennent-elles encore ? l'acte est après la reprise, et pas avant la détention en cours
      sinon 422, le même refus qu'au constat
      une assemblée tenue entre le compromis et l'acte manque-t-elle au constat ? 422, et son jour est dit
   1. nouvelle détention, fin de l'ancienne au jour de l'acte
   2. roulement permanent : part rendue au vendeur, appelée à l'acheteur, dans le plus ancien exercice ouvert
   3. appels d'un exercice ouvert qui changent de mains : « passé » chez le vendeur, neuf chez l'acheteur, même montant
   4. coordonnées en attente effacées
   5. preuve, puis annonce
```

- **Ce que le cas d'usage reçoit** : l'`AccesRegistre`, qui porte l'identifiant de la **personne** connectée, pas seulement sa
  qualité d'administratrice. Il relit sous le verrou les auteurs de tous les constats du dossier. Le type ne tient pas cette
  règle à lui seul : le domaine compare, et rend le refus. Les titres de la personne ne comptent pas.
- **Les personnes du constat** : une comparaison d'ensembles, personne, droit et part. Ni une de plus, ni une de moins. Une fiche
  citée au constat se compare par son identifiant. Un nom sans fiche se compare au nom de la fiche rattachée, par une seule
  fonction du domaine : sans majuscules, accents, espaces, traits d'union ni apostrophes, droites ou courbes. Le refus est le même dans tous les cas. Il ne dit pas
  quelle personne diffère.
- **Le courriel** : si le constat en donne un, la fiche rattachée porte le même, ou aucun. Les majuscules ne comptent pas. Un autre
  courriel : le même refus que pour une autre personne. Si le constat n'en donne pas, une fiche inscrite depuis ce constat n'en
  porte pas à la confirmation. Il s'ajoute ensuite (A5). Fiche et constat se relisent sous les deux verrous.
- **La fiche retenue** se lit par le syndic parmi les titulaires du lot, après la confirmation. Avant, aucune réponse ne la montre.
- **Quels appels changent de mains** : un appel ordinaire parti au nom du vendeur le jour de l'acte ou après (C8), et un
  appel extraordinaire que C13 donne à l'acheteur. Un appel d'un exercice clos reste où il est. Un appel « passé »
  que le vendeur avait payé devient son avoir : son paiement reste à lui.
- **Les dates se revérifient** par la même fonction qu'au constat. La reprise a pu être corrigée entre les deux (C8).
- **Un appel envoyé au même moment** prend le même verrou. Il part donc au bon nom, ou change de mains, jamais ni l'un ni
  l'autre.
- **Confirmer deux fois** : la seconde demande reçoit un 409. Aucun appel ne passe deux fois.
- **Remplacer un constat** prend le même verrou d'ACP : les deux gestes passent l'un après l'autre. Le remplacement d'abord, la
  confirmation de l'ancien est refusée. La confirmation d'abord, le nouveau constat est refusé. Le code est le même,
  `etat_change`. L'état se relit une fois le verrou obtenu, jamais avant.
- **La pièce d'un constat remplacé** se ferme aussitôt à l'administratrice, sauf si le nouveau constat cite la même.
- **L'acheteur a sa fiche avant la confirmation**, par `POST /personnes`. Si son courriel est déjà sur la fiche d'une autre
  personne, il est inscrit sans courriel. S'il a déjà une fiche, on la cite. La vente se confirme dans les deux cas (A5).
- **Après la confirmation**, plus aucun constat sur cette vente. Un mauvais acheteur ou de mauvais droits se corrigent par
  un nouveau transfert. Il part des titulaires inscrits et prend effet au jour de l'acte rectificatif : ce qui a été voté ou
  appelé avant ne se refait pas (FR-043, C8).

**Confirmer une correction des premiers titulaires** : la même route, les mêmes verrous, une seule transaction (C8).

```
 verrou des fiches nommées ──► verrou de l'ACP
   0. même auteur ? 403 ; fiche effacée ? 422 ; constat dépassé ? 409 ; autres titulaires que ceux du constat ? 422 : comme ci-dessus
      le lot a des titulaires, et un exercice clos depuis son inscription ou un transfert confirmé ? 422
   1. la bonne détention commence à la première inscription ; l'autre est close et citée
      lot sans titulaire : elle commence à l'effet de l'acte qui le crée, et l'étape 2 est sans objet
   2. la personne à qui les appels s'adressent est-elle encore titulaire ? alors aucun montant ne bouge
      sinon passent à celle qui la remplace : solde de départ, roulement permanent, appels, charges
   3. ce que chacun a payé ou reçu reste à son nom : avoir, ou somme à rendre
   4. titre clos s'il ne porte plus aucun lot ; coordonnées en attente effacées
   5. preuve, puis annonce aux deux personnes seules
```

- **Rien n'est rendu ni appelé** au titre du roulement : la base du calcul ne change pas, seul son porteur change.
- **Elle peut précéder la reprise.** Celle-ci s'inscrit alors au nom de la bonne personne.
- **Un lot sans titulaire**, ajouté à l'acte de base après le premier titre de syndic, neuf ou né d'une correction, se constate par la même route, même après une clôture (C8).
- **Lots nés d'une division** : corriger le lot divisé corrige aussi les leurs, sauf ceux d'un lot constaté à part : il les
  garde. Refusé si l'un d'eux a changé de mains (B2).
- **Un constat de correction répond 201**, comme tout constat créé. Seul « sans suite » répond 200.

**Limiter les demandes** (SEC-017) : l'ordre compte.

```
 session ──► limite de la personne ──► accès à l'ACP ──► limite de l'ACP ──► geste
                   │ 429                    │ 404              │ 429
```

Une personne sans accès reçoit 404 et n'entame pas la limite de l'ACP : elle n'apprend pas
qu'elle existe. Une fois connecté, on compte par personne et par ACP, jamais par adresse du client.

- **Réserve** : dès 960 demandes vers une ACP dans la minute, seules passent les personnes qui en ont fait moins de 60 vers elle, jusqu'à 1 200.
- **Sans session**, on compte par origine : l'usage d'un lien d'activation et l'ouverture d'un lien de vente, trente par quinze minutes, chaque
  route à part. La demande se compte avant de chercher le lien : la réponse est la même pour un lien connu ou inconnu.
- **Une demande lente est coupée** : 408. Cinq secondes pour les en-têtes, trente pour un corps, trois cents pour une pièce [hypothèse à valider]. Le premier
  délai est un réglage d'actix-web, écrit en toutes lettres ; les deux autres s'écrivent dans la lecture du corps.
- **Trois refus se disent avant de lire la demande**, et le contrat les déclare : 408 partout ; 413, corps plus grand que la limite de la route, et 415, corps
  d'un autre format, sur chaque route qui reçoit un corps. Une fois la demande lue, un fichier trop lourd ou d'un type refusé reste un 422,
  « trop_lourd » ou « type_refuse », avec la phrase de sa route.

**La commande du serveur** : elle est au § 9 bis.

## 5. Écran

- Pages Astro statiques, îlots Svelte pour ce qui bouge. Un dossier par module.
- Client généré depuis le contrat. Aucune adresse écrite à la main.
- L'écran n'applique aucune règle : ni majorité, ni part, ni droit. Il affiche ce que le serveur dit.
- **Un refus se lit en trois champs** : `code`, puis `raison`, un mot fixe, et `champ`, l'endroit de la demande. L'écran place
  le message et choisit sa suite par ces mots, jamais en lisant la phrase.
- **`Idempotency-Key`** : l'écran tire une clé par geste et la garde jusqu'à la réponse. Un envoi repris, vote compris, porte la
  même clé : même demande, même résultat, et rien d'inscrit de plus. La clé reste dans l'en-tête, elle n'est pas dans le corps.
- **Une réponse rejouée ne rend jamais plus que ce que la personne peut lire au moment du rejeu.** (Décidé par délégation du PO) Avec la clé, le serveur garde
  l'empreinte de la demande, le code et l'identifiant de l'acte, jamais le corps. Cette empreinte est calculée avec une
  clé du coffre, et rien ne la rend. Elle garde la version de cette clé : après un changement, l'ancienne sert encore le temps des rejeux. Coffre muet : 503, et
  rien n'est écrit ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27)).
  **Le temps des rejeux est de trente jours**, un choix sans source. (Décidé par délégation du PO) Ensuite, l'étape du jour efface l'empreinte, le code et la clé reçue. Au rejeu : session, titre et accès d'abord,
  puis la clé, puis le corps est composé de nouveau par la lecture ordinaire, avec les droits du moment. Il peut donc être plus court que le premier. Lecture
  fermée : le refus de cette lecture.
  Une valeur montrée une seule fois, comme l'adresse d'un lien de vente, ne revient pas : on en demande une neuve.
- **Un avertissement a une seule forme**, pour les vingt-deux actes du modèle ([« Les avertissements »](../domaine/modele-de-domaine.md#les-avertissements)),
  sur vingt-six routes. Un seul par acte : il regroupe toutes les situations, la plus grave en premier.
  1. **Premier envoi, sans accusé.** Le serveur vérifie dans cet ordre : session, origine, titre, code récent, forme, règles, état dépassé. Un refus
     s'arrête là. Ensuite seulement, si un fait est à lire : 409 `avertissement_a_lire`, avec le cas, les situations et une empreinte. Rien n'est écrit.
  2. **Second envoi, avec l'accusé.** La même demande revient avec `avertissement_lu`, l'empreinte reçue. Le serveur recalcule tout, dans la
     transaction et sous le verrou de l'ACP. Même empreinte : l'acte et sa trace s'inscrivent ensemble. Autre empreinte : un fait montré ou la demande a changé,
     le 409 revient, pour la demande reçue.
  3. **L'empreinte** couvre la route, l'ACP, l'objet, la personne et son titre, le cas, les situations montrées avec leurs valeurs, et **le contenu de la
     demande, sans `avertissement_lu`**. Elle accuse lecture. Elle n'ouvre aucun droit et ne passe aucun refus : le titre se vérifie de nouveau à chaque envoi.
     - **Mise en forme avant le calcul** : la demande déjà lue et acceptée selon le contrat, jamais les octets reçus. Le tout forme un seul objet JSON en
       UTF-8, sans espace, champs rangés par nom, à chaque niveau. Une liste garde son ordre. Un champ absent reste absent. Montants, jours et identifiants
       ont la forme du contrat ; un texte n'est pas retouché. Puis SHA-256.
     - **Seulement ce qui est montré** : un fait tu parce que le titre ne l'ouvre pas n'entre pas dans le calcul. Il peut changer sans changer l'empreinte.
  4. **Clé d'idempotence** : tant que rien n'est inscrit, la clé n'est pas usée. Les deux envois portent la même. Une fois l'acte inscrit, le même
     envoi rend le même résultat, selon la règle du rejeu ci-dessus ; un autre contenu rend « cle_deja_servie ». Les contenus se comparent sous la forme du point 3, `avertissement_lu` mis à
     part : renvoyer la demande avec ou sans lui, c'est la même demande.
  5. **État dépassé** : 409 `etat_change` passe avant l'avertissement. La personne relit l'acte, puis renvoie.
  6. **Deux envois simultanés** : le verrou les range. Le second recalcule : même clé, il reçoit le résultat du premier ; autre clé, il est jugé sur
     l'état neuf, avec un refus ou un avertissement à relire.
  7. **Jamais plus que le titre n'ouvre** : une situation qui tient à un fait fermé à ce titre se dit sans ce fait, ou ne se dit pas.
  8. **Un fait déjà lu** par la même personne sur le même objet ne revient pas, sauf s'il change. La trace le garde quand même. Ainsi, une unanimité avant
     trente jours, lue à l'envoi de la convocation, ne revient pas au résultat ; qui ne l'a pas lue la lit là (G14).
     **Sur une route qui crée**, l'objet n'existe pas encore : l'avertissement est toujours rendu. (Décidé par délégation du PO)
  9. **La trace** est dans l'acte, `avertissements` : le cas, ce qui a été montré, le moment. Elle se lit par qui lit déjà l'acte, sauf quatre
     situations du résultat d'un vote, et sauf la partie adverse d'un litige ([« Qui peut quoi »](#qui-peut-quoi)). D'un avertissement groupé, elles seules se retirent ; s'il n'en reste
     aucune, l'avertissement entier est absent. La personne qui a lu est gardée en base et montrée à personne d'autre qu'elle,
     dans « toutes mes données ». Le cas, ce qui a été montré et le moment entrent dans le contenu haché de l'acte. L'identifiant de la personne
     n'y entre pas ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#second-amendement-du-2026-12-27)). (Décidé par délégation du PO)
  10. **La vérification se fait dans le serveur.** Il rend « intacte », ou le rang et la date de la première entrée touchée. L'écran dit que c'est KoproGo qui
      vérifie. Il ne rend ni le contenu vérifié, ni le sel de
      l'acte, et ne dit pas qu'un élément n'est pas montré. L'empreinte d'un 409 n'est ni gardée avec l'acte, ni écrite dans un journal
      ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27)). (Décidé par délégation du PO)
- **Un oubli sans risque ne fait pas d'avertissement.** L'acte s'inscrit avec une **mention**, un mot d'une liste fermée de vingt : « sans pièce »,
  « motif non donné », « à refaire »… L'écran la montre sous le champ et avec l'acte. Elle part quand ce qui manquait est donné.
- **Chaque refus tient à l'un des cinq cas** du modèle (§ 1). Le contrat les classe dans `x-cas-de-refus`, et le gate refuse un code non classé.
- **La page « à propos »**, `/a-propos`, est statique : aucun compte, aucun appel au serveur, aucune route d'API. Elle est construite avec l'écran, et un lien
  y mène au bas de chaque page. Elle porte :
  - l'éditeur et ses mentions légales, « à compléter » tant qu'il n'y a rien à écrire, et un contact ;
  - la licence, `AGPL-3.0-only`, les droits d'auteur et l'absence de garantie ;
  - **la version qui tourne et un lien vers le code de ce commit exact.** Les deux entrent à la construction de l'image. Sans commit, la construction échoue ;
  - le fichier des licences tierces, et le texte « aide, pas garantie » du PRD.
- **Vos données** : l'écran affiche les textes de `GET /moi/donnees`. Il n'en écrit aucun.
- Le texte « La correspondance avec l'avocat n'est pas ouverte à la partie adverse » est une phrase fixe de l'écran, sur
  chaque litige. La réponse ne dit jamais qu'une pièce existe ou manque : ni pièce, ni marque, ni avertissement, fin et jugements compris (C15).
  L'écran n'ajoute rien quand ces champs manquent.
- Textes français dans des fichiers à part. Clavier, 360 px, WCAG 2.1 AA, page sous 300 Ko.
- Le jeton d'un lien (activation, vente) est après `#` dans l'adresse de la page : le navigateur ne l'envoie ni au
  serveur, ni dans `Referer`. Le contrat le porte encore dans `GET /liens/{jeton}` : le serveur et l'entrée le masquent
  dans leurs journaux.
- Aucune ressource chargée d'un autre site : ni police, ni mesure d'audience.
- Politique de contenu stricte, sans script en ligne non signé, et `frame-ancestors 'none'` : aucune page ne s'affiche dans un autre site.
- **Aucune adresse de retour après la connexion** : la page d'arrivée est fixe, et rien dans l'adresse ne la change.
- **Les documents se fabriquent dans le serveur**, par une bibliothèque Rust. Aucun programme externe, aucune commande, aucune ressource distante
  ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md#second-amendement-du-2026-12-27)).

## 6. Infrastructure d'exploitation

Hors de ce dépôt ([ADR 0071](../adr/0071-livraison-a-sluis.md)). KoproGo livre une image et dit ce
qu'elle attend. Correspondance avec l'annexe A d'ISO 27001:2022 :

| Contrôle | KoproGo | Sluis |
|---|---|---|
| A.5.9 inventaire | composants listés à chaque image (SBOM) | machines et services |
| A.5.15 contrôle d'accès | titres, second facteur, comptes de base séparés | accès aux machines |
| A.8.8 vulnérabilités | analyse des dépendances | correctifs du système |
| A.8.13 sauvegardes | essai de restauration du schéma et des clés, commande qui rejoue effacements et accès fermés | sauvegarder données et clés à deux endroits, les clés moins longtemps ; restaurer |
| A.8.15 journaux | faits sans donnée personnelle, fin de chaque chaîne une fois par jour, journal des gestes | garder hors de la machine, sans jeton ; rendre le journal des gestes après une restauration |
| A.8.24 cryptographie | une clé par personne, par ACP et par pièce, preuve signée | le coffre et sa clé maîtresse, la liste des clés détruites |
| A.8.32 changements | gates, étiquette, migrations compatibles | accord humain, retour arrière |

## 7. Intégration continue

Une commande, la même partout : `bash harness/ci.sh`. Bash, git et Docker suffisent.

| Gate | Prouve | Quand |
|---|---|---|
| `secrets` | aucun secret dans le dépôt | déjà |
| `conception` | contrat, règles, stories, matrice et liens tenus ensemble ; droits de lire et d'écrire de la matrice comparés à une liste décidée ; codes de refus cités par les documents ; raison et champ de chaque refus ; un nom à côté de chaque personne, et rien de plus ; états montrés d'une assemblée, des comptes, d'une vente, d'une passation et de la preuve ; la fin d'un titre de syndic, toujours en deux gestes ; le lien d'une charge et d'un litige, absent pour la partie adverse et le comptable externe ; code récent sur chacune des quinze routes des gestes sensibles de FR-003, et sur un litige remplacé seulement ; la phrase au syndic partie adverse, avant toute charge ; la décision attaquée d'un litige ; la fin des votes notés, dans l'annonce et dans « toutes mes données » ; bornes de tout ce qui s'envoie ; limite de demandes sur chaque route ; les avertissements du modèle, sur leurs vingt-six routes et nulle part ailleurs, avec leurs phrases, leur ordre et leur trace ; les mentions, liste fermée ; chaque refus classé dans l'un des cinq cas ; 408, 413 et 415 déclarés ; chaque écriture corrective refaite, à somme nulle ; treize parcours joués sur le contrat et la matrice, où qui prépare un titre ne le confirme pas et qui écrit un acte de base ne le valide pas ; calculs des exemples et des tables du PRD et du modèle refaits depuis les règles | déjà |
| `maquette` | la maquette v2 montre chaque point d'API, refus, rôle, état et étape du contrat, sans navigateur. **Obligatoire** depuis que les écrans suivent la conception finale ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#treizième-amendement-du-2026-12-25)) | déjà |
| `architecture` | couches, sens des modules, aucun cas d'usage sans accès | squelette |
| `unit` | domaine et cas d'usage | squelette |
| `contrat`, `conformite` | code, écran et serveur suivent le contrat | squelette |
| `integration` | politiques de lignes, actes immuables, compte sans privilège | squelette |
| `trace-sec` | chaque exigence de la section 10 a son test | squelette |
| `mutants` | chaque défaut du catalogue `tests/mutants/catalogue.toml` est vu par ses tests. En PR, GitHub vérifie la forme ; le poste joue ceux de la story touchée et des tests changés. Tout, sur le poste, avant une version ([ADR 0072](../adr/0072-mutants-declares.md)) | squelette |
| `lint` | clippy : les règles de [codage sûr](preuves-securite.md#5-règles-de-codage-sûr) bloquent, le reste montre ; `unsafe` interdit | squelette |
| `opengrep` | les règles locales du dépôt, sans réseau, chacune avec son exemple refusé et son exemple admis. Bloque | squelette |
| `codeql` | analyse du code Rust, sur `main`. Montre, ne bloque pas | squelette |
| `plancher` | dépendances connues et sans faille grave non traitée | squelette |
| `licences` | chaque dépendance, Rust et écran, a une licence de la liste admise avec `AGPL-3.0-only` ; toute autre est refusée. Le fichier des licences tierces, textes compris, est refait et comparé à celui de l'image. Bloque | squelette |
| `scenarios` | les scénarios BDD passent par les cas d'usage | incrément 1 |
| `e2e`, `visuel` | les flux du PRD, dans un vrai navigateur | incrément 1 |
| `mesure` | latence, mémoire, poids des pages, taille de la plus grande réponse : 1 000 000 octets au plus avant compression, hors fichiers | incrément 1, story 3.5 |

En PR, GitHub joue les gates rapides. Les plus lourds se jouent sur le poste, puis sur `main`, sauf `mutants` : le poste seul.

## 8. Surveillance

- « Vivant » et « prêt », hors du contrat public.
- Mesures sur un port interne : durée des réponses, refus par règle, courriels en attente, âge de la
  dernière preuve, résultat de la vérification quotidienne des chaînes.
- Quatre alertes à donner à Sluis : chaîne rompue, coffre injoignable, file de courriels bloquée, pièce altérée. Chacune arrive à une personne
  nommée ([ADR 0071](../adr/0071-livraison-a-sluis.md#sixième-amendement-du-2026-12-25)).
- Le [plan de gestion des vulnérabilités](plan-vulnerabilites.md) est un livrable à part, à finir avant la première recette.

## 9. Données et flux

### Données gardées

| Donnée | Niveau | Personnelle | Où | Chiffrée par l'application |
|---|---|---|---|---|
| Fiche : nom, adresse, courriel, téléphone | confidentiel | oui | base | oui, clé de la personne |
| Nouveau courriel qu'une personne se choisit | confidentiel | oui | base | oui, clé de la personne ; effacé à la fin du lien |
| Courriel saisi par l'administratrice, à confirmer | confidentiel | oui | base | oui, clé de la personne ; effacé au remplacement, au retrait, ou quatre-vingt-dix jours après sa saisie |
| Empreinte d'un courriel | confidentiel | oui | base | empreinte avec une clé du coffre ; effacée avec le courriel |
| Demande de mot de passe oublié : empreinte du courriel, moment | confidentiel | oui | base | même empreinte ; effacée une fois traitée, une heure au plus après la demande |
| Compteur des demandes de mot de passe oublié : courriel, origine, moments | confidentiel | oui | base | empreintes avec une clé du coffre ; effacé après quinze minutes |
| Marque d'un appareil reconnu, et son dernier usage | confidentiel | oui | base | empreinte seulement ; effacée quand elle finit |
| Compteurs d'échecs de connexion | confidentiel | oui, par identifiant | base | non ; remis à zéro par une réussite ou un nouveau mot de passe, chacun selon sa règle (§ 4) |
| Compteurs des liens, par origine | confidentiel | oui | base | empreinte avec une clé du coffre ; effacés après quinze minutes |
| Part des pièces, par personne et par ACP | interne à l'ACP | un identifiant | base | non |
| IBAN d'une personne remboursée d'un avoir | confidentiel, jamais rendu | oui | base | oui, clé de la personne ; fiche effacée : clé de la pièce du remboursement, pas de la demande écrite |
| Mot de passe, session, codes de secours | confidentiel | oui | base | empreintes seulement |
| Secret du second facteur | confidentiel | oui | base | oui, clé de la personne |
| Présences au procès-verbal, soldes, titres | confidentiel | oui, par identifiant | base | non : il faut les calculer |
| Statuts, lots, budgets, décisions | interne à l'ACP | peu | base | non |
| Textes libres : points, motifs, PV | interne à l'ACP | possible | base | non, l'écran déconseille d'y mettre un nom |
| IBAN d'un fournisseur | confidentiel | parfois | base | oui, clé de l'ACP |
| Comptes de l'ACP (`comptes_acp`) | confidentiel, montré à qui doit payer | non | base | oui, clé de l'ACP |
| Compte copié sur un appel envoyé | confidentiel, montré à qui doit payer | non | base | oui, clé de l'ACP |
| Coordonnées à inscrire, d'un titre ou d'une vente à confirmer | confidentiel | oui | base | oui, clé de l'ACP ; effacées à la confirmation, au remplacement du constat, ou après quatre-vingt-dix jours |
| Noms cités sans compte : fournisseur, mandataire d'un jour, partie adverse | interne à l'ACP | oui | base | oui, clé de l'ACP |
| Bulletins (`votes_notes`) | confidentiel | oui, par identifiant | base, table à part, sans historique, hors de tout contenu haché | non ; montrés à qui tient la séance jusqu'au PV transmis, puis à chacun le sien ; effacés cinq mois après l'assemblée, à la transmission du PV si elle vient plus tard, douze mois au plus sans PV, sauf litige (G17) |
| Trace de séance (`trace_de_seance`) : heures d'arrivée et de départ, valeur d'avant une correction, motif, auteur | confidentiel, à qui tient la séance jusqu'au PV transmis | oui, par identifiant ; motif libre | base, table à part, sans historique, hors de tout contenu haché | non ; effacée avec les bulletins |
| Résultat de chaque vote | interne à l'ACP | non | base, dans l'acte haché | non ; gardé comme l'acte |
| Empreinte d'une demande envoyée deux fois, avec le code et l'identifiant de la réponse | confidentiel | oui, par identifiant | base | empreinte avec une clé du coffre ; effacée après trente jours |
| Observations des occupants (`observations_des_occupants`) | confidentiel, à qui tient la séance jusqu'au PV transmis | possible : texte libre | base, table à part, sans historique | oui, clé de l'ACP ; effacées au PV transmis, au plus tard quatre mois après l'assemblée |
| Résultat avec les voix sans droit | confidentiel, à qui tient la séance jusqu'au PV transmis | non | calculé, jamais gardé | sans objet |
| Annonces | interne à l'ACP | identifiants | base | non |
| Écritures correctives et leurs lignes (`ecritures_correctives`, `lignes_correctives`) | confidentiel | oui, par identifiant | base | non : il faut les calculer |
| Avertissements lus (`avertissements_lus`) | comme l'acte qui les porte, sauf quatre situations d'un vote et la partie adverse d'un litige ; l'identifiant n'est montré à personne d'autre | un identifiant, hors de la preuve | base | non |
| Moment d'ouverture d'un accès (`acces_ouvert_le`) | interne à l'exploitation | oui | base | non |
| Trace de la commande du serveur (`gestes_du_serveur`) | interne à l'exploitation | un identifiant ; motif libre | base | non ; lue par l'exploitant seul |
| Trace des gestes sur une fiche (`gestes_sur_les_fiches`) | interne à l'exploitation | deux identifiants, et ceux des homonymes montrés ; motif libre | base | non ; lue par l'exploitant seul |
| Journal des gestes (`journal_des_gestes`) | interne à l'exploitation | identifiants | base, et copie hors de la machine | non ; lu par l'exploitant seul |
| Pièces | confidentiel | oui | stockage | oui, une clé par pièce, enveloppée par celle de l'ACP |
| Preuve | interne à l'ACP | identifiants | base | non, signée |
| Sel de chaque acte | secret, jamais rendu ni journalisé | non | base, à côté du contenu | non |
| Clés enveloppées | secret | non | base de clés | oui : clé maîtresse, ou clé de l'ACP pour une pièce |
| Liste des clés détruites | interne | un identifiant de clé, sans personne | base de clés, et copie gardée à part | non |

### Flux internes

| De → vers | Protocole | Porte | Chiffré en transit | Autorisé par |
|---|---|---|---|---|
| navigateur → serveur | HTTPS | ce que le titre permet | oui | contrat d'API |
| serveur → bases | PostgreSQL | toutes les données | oui, exigé hors développement | ADR 0065 |
| serveur → coffre | HTTPS | clés à envelopper ou à ouvrir, empreintes à signer, empreinte d'une demande à refaire avec une clé qui reste au coffre. Jamais une donnée | oui | politique du coffre, plus bas ; ADR 0067, 0069 |
| serveur → fichiers | HTTPS (S3) | pièces déjà chiffrées | oui | ADR 0069 |
| serveur → relais de courriel | SMTP avec TLS | la file des courriels, vidée par le travail de fond, après la transaction qui l'a écrite | oui | FR-046 |
| commande du serveur → bases, coffre, fichiers | comme le serveur | ce que le geste change, et sa trace | oui | FR-050, ADR 0069 |
| commande du serveur → relais de courriel | aucun : elle écrit dans la file, le serveur envoie | lien d'activation, annonces | sans objet | FR-050 |
| serveur et commande → journal hors de la machine | sortie standard, lue par Sluis | rang, geste, identifiants, moment | selon Sluis | FR-045, ADR 0071 |
| journal hors de la machine → commande | fichier, après une restauration seulement | les mêmes lignes | selon Sluis | FR-045, ADR 0071 |
| horloge de la machine → serveur et commande | appel du système | l'heure. Aucune heure ne vient de l'écran | sans objet | FR-003, C8, ADR 0071 |

**Politique du coffre.** Le compte du serveur a quatre droits : signer une empreinte, envelopper une clé, ouvrir une clé, calculer l'empreinte d'une demande.
(Décidé par délégation du PO)

- **Refusé par le coffre** : lire ou exporter une clé qui y reste, en créer, en remplacer ou en supprimer une. Ces gestes sont à Sluis, avec un autre compte.
- **Calculer l'empreinte d'une demande** : le serveur envoie l'empreinte simple de la demande, jamais la demande. Il reçoit le résultat et la version de la clé, et
  garde les deux. Il compare toujours avec la clé de cette version.
- **Clé remplacée** : l'ancienne reste trente jours, le temps des rejeux, puis part.
- **Une clé par usage** : celle des empreintes de demandes ne signe rien et n'enveloppe rien.

### Flux externes

| Tiers | Sens | Protocole | Porte | Chiffré | Autorisé par |
|---|---|---|---|---|---|
| Relais de courriel, choisi par Sluis dans l'Union | sortant | SMTP avec TLS | adresse, convocation, annonce ; lien d'activation, de mot de passe oublié ou de confirmation d'adresse ; avertissement à l'ancienne adresse. Ni montant, ni IBAN, ni donnée d'un autre dans le courriel | oui | FR-002, FR-003, FR-021, FR-045, FR-046 |
| Notaire, par lien signé | entrant | HTTPS | un dossier de vente | oui | FR-043 |
| Sluis, journaux | sortant | sortie standard, lue par Sluis | faits sans donnée personnelle ; chaque jour, rang et empreinte de fin de chaque chaîne | selon Sluis | FR-041, SEC-008 |
| Sluis, journal des gestes | sortant | sortie standard, lue par Sluis | rang, geste, identifiants, moment. Ni nom, ni contenu, ni motif | selon Sluis | FR-045, FR-050, SEC-024 |
| Sluis, journal des gestes, après une restauration | entrant | fichier donné à la commande du serveur | les mêmes lignes | selon Sluis | FR-045, ADR 0071 |
| Sluis, sauvegarde des clés détruites | sortant | lecture de la base de clés | identifiants de clés détruites | selon Sluis | FR-045, SEC-024 |

Un lien reçu par courriel ouvre un compte : c'est la donnée la plus sensible que le relais voit passer. D'où sa durée
courte, son usage unique, et un second facteur qu'il ne lève jamais.

Rien d'autre ne sort. Ni banque, ni BCE, ni mesure d'audience, ni intelligence artificielle. Un flux
absent de ces tables n'est pas autorisé.

### Frontières de confiance

| Passage | Ce qui entre | Ce qui est cru sans autre contrôle |
|---|---|---|
| navigateur → serveur | tout corps, tout en-tête, tout fichier | rien : session, titre, règle et forme sont vérifiés à chaque appel |
| une ACP → une autre | aucun passage | rien : `AccesAcp`, puis politique de lignes |
| syndic → administratrice | un titre, une délégation ou une vente à confirmer, avec sa pièce | la pièce : c'est une personne qui la lit |
| personne qui encode → ACP | nom d'un tiers, IBAN, date et contenu d'une pièce | la vérité de la pièce : KoproGo vérifie la forme, jamais le fond |
| lien de notaire → dossier de vente | un jeton | sa possession, jusqu'à sa fin ou son retrait |
| serveur → base, coffre, fichiers | actes, clés enveloppées, fichiers chiffrés | celui qui administre le serveur (S5) |

### Segmentation

Le serveur n'appelle que ses cinq voisins : deux bases, coffre, stockage, relais. L'entrée HTTPS n'atteint que le
serveur. `migrate` et la commande d'administration ne sont joignables par aucune route. Les données et les clés se
sauvegardent à deux endroits. Le détail, et le partage entre KoproGo et Sluis, sont dans
[sécurité, § 4](securite.md#4-segmentation-des-flux).

### Le compte de l'ACP : les faits

Le compte où payer figure sur chaque appel. Le changer est un geste sensible
([sécurité](securite.md), SEC-019). Ce que l'architecture en dit :

- **Qui** : le syndic en cours, par `POST /acps/{acp}/regles`. Ni un délégué, ni le comptable externe, ni
  l'administratrice.
- **Avec quoi** : un document de la banque au nom de l'ACP (C1), et un second facteur donné depuis moins de quinze
  minutes. Personne d'autre ne confirme.
- **Ce que le serveur vérifie** : la forme de l'IBAN et sa clé, deux comptes différents, la présence de la pièce.
  Il ne sait pas à qui est le compte.
- **Sous quels verrous** : la fiche de qui agit, puis l'ACP, et la session relue dessous (§ 4). Fermée : 401 `non_connecte`, rien n'est écrit.
- **Ce qui reste** : chaque version est datée et signée, et garde la personne qui l'a inscrite. L'ancienne se lit toujours.
- **Qui est prévenu** : tous les copropriétaires, dans la même transaction, dès la première inscription. Le courriel dit qu'un compte a
  changé, sans IBAN. L'IBAN se lit dans KoproGo.
- **Délai** : sept jours entre l'inscription et le premier usage. D'ici là, l'ancien sert. Le premier compte d'un fonds
  sert tout de suite. Une date d'effet passée ne raccourcit rien (C1, décidé par délégation du PO).
- **Appels déjà envoyés** : ils gardent le compte qu'ils portaient. Si l'ancien compte est fermé, le syndic les renvoie
  sur le nouveau, avec une annonce (C3).
- **Ce que l'appel montre** : le compte, le jour de son inscription et le nom de l'ACP comme bénéficiaire.
- **Qui lit les deux comptes** : tous ceux qui lisent les règles propres.

C'est l'inverse de SEC-011, qui parle du compte d'un **fournisseur** : là, `iban_change` dit que le compte n'est plus le
même, `iban_nouveau` que l'ACP ne l'a jamais payé. Un paiement vers un autre compte que celui de la charge validée, ou de
la dette de reprise, est refusé.

## 9 bis. La commande du serveur

Ces gestes n'ont pas de route (FR-050,
[ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#neuvième-amendement-du-2026-12-25)) :

| Geste | Motif | Refusé si |
|---|---|---|
| Créer la première administratrice | non | il en existe une ; le courriel est sur la fiche d'une autre personne |
| Relancer cette création, avec un autre courriel | oui | le compte de la fiche visée est ouvert ; une autre administratrice a un compte ouvert, et la fiche visée n'est pas celle d'une administratrice ajoutée qui n'a pas encore ouvert le sien ; le courriel est sur la fiche d'une autre personne |
| Ajouter une autre administratrice | oui | aucune n'a jamais été créée ; le courriel est sur la fiche d'une autre personne |
| Retirer un second facteur perdu | oui | la personne n'en a pas |
| Fermer un accès, avec l'adresse vérifiée | oui | le compte de la personne n'est pas ouvert ; l'adresse manque |
| Retirer le contenu d'une pièce déposée à tort | oui | la pièce est inconnue, ou déjà retirée |
| Corriger l'adresse d'une administratrice | oui | son compte est ouvert ; la fiche n'est pas celle d'une administratrice |
| Corriger l'orthographe d'un nom, sur pièce | oui | la personne ou la pièce est inconnue ; la pièce est effacée ; la pièce manque ; le nom est vide |
| Rejouer le journal après une restauration | non | le journal est absent, illisible, ou un rang manque |

- **Fiche effacée** : tout geste de cette table qui vise une personne est refusé, et la commande dit pourquoi. C'est la fonction du § 4. Le rejeu
  du journal ne l'appelle pas : il refait l'effacement.
- **Relancer** : la même fiche, jamais une seconde, et la commande remplace le courriel de la fiche visée. L'ancien lien
  est annulé, un nouveau part. Cela vaut aussi quand le courriel a été effacé après quatre-vingt-dix jours, et pour
  l'unique administratrice dont l'accès a été fermé.
- **Ajouter une administratrice** : si la personne a déjà une fiche, la commande la vise et n'en crée pas d'autre. Sinon elle
  en crée une, avec un courriel à confirmer. Les administratrices en place sont prévenues par courriel. La commande marche
  aussi quand il n'en reste aucune : motif et trace restent obligatoires, et personne n'est à prévenir.
- **Courriel et adresse d'une administratrice** : cette commande seule les change, tant que le compte n'est pas ouvert. Le courriel, par
  la création relancée. L'adresse, par son propre geste : l'exploitant poste l'avis à l'ancienne et à la nouvelle. Compte
  ouvert, la personne les change elle-même. Si elle ne le peut plus, son accès se ferme, puis la commande lui rend sa qualité avec un
  autre courriel (A5, S5).
- **Courriel d'un syndic au compte pas ouvert**, changé par la commande : même annonce que par la route (§ 4).
- **Administratrice qui part** : la fermeture de son accès met fin à sa qualité d'administratrice. Ses autres titres ne
  changent pas. Si c'est la dernière, la commande avertit, et ferme. La création se relance alors, et rend la qualité sur
  la même fiche. Si elle ne revient pas, une autre personne s'ajoute. Ajouter la remplaçante avant de fermer est conseillé,
  pas obligatoire : la commande le rappelle.

### Fermer un accès

En une transaction :

1. **Fiche** : l'adresse vérifiée y est inscrite, le téléphone et le courriel sont effacés, et le nouveau courriel en attente.
2. **Accès** : sessions, liens, mot de passe, second facteur et codes de secours retirés.
3. **Dans chaque ACP** : fin de l'accord de convocation, retrait des liens de vente que cette personne a créés, annonce.
4. **Liste rendue à l'exploitant** : les délégations et les changements de compte bancaire faits depuis l'ouverture de cet
   accès. L'ACP, l'identifiant de l'acte, son moment. Ni IBAN, ni nom. Rien n'est annulé. Une liste vide se dit. Si le moment
   d'ouverture manque, la liste prend tout, et le dit.
5. **Trace et journal**.

**L'ouverture d'un accès**, c'est le moment où le lien d'activation sert pour la première fois et où le compte s'ouvre. Il s'inscrit une fois, sur
la fiche (`acces_ouvert_le`), dans la transaction de l'activation. Ne le changent pas : un mot de passe oublié ou reposé, un second facteur refait,
remplacé ou retiré, un code de secours utilisé, un courriel changé, une session ouverte, un titre de plus. Seul « fermer un accès » finit un accès : le moment
s'efface, après la lecture de la liste, et la prochaine activation en inscrit un neuf. Un compte rouvert après une restauration garde le moment de la
sauvegarde ; sans ce moment, la liste part du début. Dans le doute, la liste est donc plus longue, jamais plus courte.

La fiche reste, sans courriel. Les titres et les actes validés ne bougent pas. L'administratrice peut ensuite saisir un
courriel, comme au § 4. La commande attend que la ligne du journal soit sortie, et dit si elle ne l'est pas encore.

**L'avis sur papier** : qui le poste, et où, est dans la [matrice](matrice-des-roles.md#qui-poste-une-annonce). Les ACP voient
seulement l'annonce, dans les mêmes cas que pour un second facteur retiré. Pour ces deux gestes et pour un nom corrigé,
la fonction du § 4 dit quels titres comptent : ceux où la personne représente une société compris, un mandat de
syndic échu jamais (S5, T8, M2).

### Retirer le contenu d'une pièce

Après une demande vérifiée hors du produit (A1, S5). Groupe C (modèle, § 13, question 41).

1. **Dans la base**, en une transaction : le jour du retrait, le total de l'ACP baissé de la taille du fichier, la trace, la ligne
   du journal, l'annonce. Dès cet instant, la pièce répond 404 à tous.
2. **Puis** la clé de la pièce est détruite et rejoint la liste des clés détruites, et le fichier est effacé du stockage. Les trois
   lieux ne partagent pas de transaction. Si une étape échoue, la commande le dit. Relancée, elle finit le travail, sans seconde
   trace ni seconde annonce. Une fois tout fait, la relancer est refusé.
3. **À l'exploitant**, elle dit si une autre pièce de l'ACP a la même empreinte : le même fichier a pu être déposé deux fois. Elle
   donne l'identifiant, et ne retire rien de plus.

| Où la pièce se retrouve | Ce qui arrive |
|---|---|
| Un acte validé qui la cite | il ne change pas. Il porte l'identifiant et l'empreinte de la pièce, jamais son nom de fichier ni son état. Son empreinte à lui reste donc juste |
| La chaîne de preuve | elle se vérifie comme avant. La vérification lit l'empreinte gardée, elle n'ouvre jamais le fichier |
| Le dossier de vente et le dossier de passation | ils citent des pièces, ils n'en gardent pas de copie. Le lien ouvert ensuite dit « pièce retirée » |
| L'export | empreinte, dates, « pièce retirée », pas de fichier |
| Ce qui manque à une passation | une pièce obligatoire retirée y est listée, tant qu'une autre n'est pas déposée (FR-042) |
| Les sauvegardes | le fichier y reste chiffré. Il devient illisible quand la dernière sauvegarde de sa clé disparaît |
| Une restauration | la liste des clés détruites est rejouée : la pièce ne s'ouvre pas. L'exploitant refait le geste avant la réouverture, pour la date, la trace et l'annonce |
| Une copie déjà téléchargée ou remise | hors d'atteinte. On le dit à qui demande |

### Corriger un nom

Après la même vérification d'identité que pour un second facteur, sur pièce et avec un motif (A5, S5). L'orthographe seulement.
En une transaction : le nom de la fiche, la trace, la ligne du journal, l'annonce dans chaque ACP où un titre de la personne compte (§ 4), et l'avis à elle-même. Rien d'autre ne change dans la
fiche : ni titre, ni lot, ni accès, ni courriel. Un document déjà produit et un acte validé gardent le nom d'alors ; le suivant
porte le bon. La trace cite la pièce par son identifiant. Changer de personne n'est pas corriger un nom : c'est un constat,
ou un autre titre.

### Règles communes

- **Où** : dans l'image du produit, à côté de `migrate`. Elle utilise les mêmes cas d'usage, le même domaine et le même
  compte de base que le serveur, sans privilège de plus.
- **Qui** : la personne qui exploite le serveur, et elle seule. KoproGo ne peut pas vérifier qui elle est : c'est l'accès
  à la machine qui le dit (S5).
- **Une transaction par geste** : la fiche, tout ce qui est retiré, la fin des accords, la trace, les annonces et les
  courriels en file. Si une étape échoue, rien n'a changé.
- **Deux lancements en même temps** : la base n'accepte qu'une seule « première administratrice ». Le second est refusé et
  ne laisse aucune fiche. Pour un retrait, le second trouve un second facteur déjà retiré : refusé, rien n'est annoncé. Pour
  une fermeture, il trouve un compte qui n'est plus ouvert : de même.
- **Dans plusieurs ACP** : la transaction prend le verrou de la fiche, puis lit la liste des ACP, par le parcours du § 4. Une fermeture y ajoute celles
  où cette personne a encore un lien de vente ou un accord, et celles où elle a changé un compte de l'ACP ou préparé une délégation sous cet accès, que son
  titre soit clos ou non. Pas d'annonce là où aucun de ses titres ne compte. Elle ouvre l'accès à une ACP, la
  verrouille, y écrit, puis passe à la suivante, dans l'ordre de leurs identifiants (§ 4). Une fermeture y écrit
  trois choses, et rien d'autre : l'annonce, la fin de l'accord de convocation, le retrait des liens de vente. Elle n'y lit
  que ces liens et la liste à relire. Retirer une pièce n'ouvre que l'ACP de cette pièce, et n'y lit que son empreinte, sa taille et
  celles qui lui sont égales. Les autres gestes n'y écrivent que l'annonce, et n'y lisent rien.
- **Trace** : une ligne dans `gestes_du_serveur`, en ajout seul, que la base refuse de modifier ou de supprimer au compte
  de l'application. Le geste, l'identifiant de la personne ou de la pièce, le moment, le
  motif. Ni nom, ni courriel, ni secret, ni lien. La commande demande de ne nommer personne dans le motif.
- **Journal** : le geste, l'identifiant et le moment. Jamais le motif, qui est un texte libre. Ce que le journal porte en tout est
  plus bas, « Après une restauration ».
- **À l'écran de la commande** : l'issue, l'identifiant et les listes dites ici. Le lien d'activation part par courriel
  seulement.

### Garder les traces cinq ans

Durées en groupe C (modèle, § 13, question 36). Une ligne se lit encore le jour où sa durée finit, et disparaît le lendemain.

| Trace | Gardée |
|---|---|
| `gestes_du_serveur` | cinq ans |
| `gestes_sur_les_fiches` | cinq ans |
| `journal_des_gestes` | cinq ans |

- **Qui supprime** : le compte propriétaire, par une étape à part, à côté de `migrate`, que Sluis lance chaque jour. Le
  serveur ne le fait pas : son compte ne peut rien supprimer dans ces tables.
- **Ce que la base tient** : un déclencheur refuse toute suppression d'une ligne avant la fin de sa durée, même à ce
  compte, et toute modification.

### Effacer les observations des occupants

G21, FR-021. (Décidé par délégation du PO, à confirmer par l'ASBL : question 61)

- **PV transmis** : le texte s'efface dans la transaction qui transmet le PV. PV transmis le 2 avril 2027 : effacé le 2 avril.
- **PV jamais transmis** : quatre mois au plus après l'assemblée. Assemblée du 12 mars 2027 : lisible le 12 juillet, effacé le 13, à l'heure de Bruxelles.
  L'étape que Sluis lance chaque jour l'efface, d'après la date de l'assemblée. La lecture compare aussi le jour : elle n'attend pas l'étape.
- **Un litige n'y change rien.** Un PV remplacé ensuite non plus : le texte ne revient pas, même dans une lecture à une date passée.
- **Ce qui part** : la ligne entière. Elle n'est dans aucun acte, aucun PV, aucun contenu haché : aucune preuve ne change.
- **La trace** : une ligne « PV transmis » au journal des gestes pour chaque assemblée, qu'elle ait eu une observation ou non. L'assemblée et le moment, rien
  d'autre. Elle suffit pour refaire l'effacement après une restauration : les quatre mois se recalculent depuis la date de l'assemblée.

### Effacer les bulletins et la trace de séance

G17, FR-023, FR-024. (Décidé par délégation du PO, à confirmer par l'ASBL : questions 19 et 61)

- **Où ils vivent** : deux tables à part, `votes_notes` et `trace_de_seance`. Ils n'entrent dans aucun contenu haché
  ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#quatrième-amendement-du-2026-12-28)). Leur table est en ajout seul jusqu'à leur fin.
- **Ce qui reste** : le résultat de chaque vote, écrit dans l'acte à sa clôture : voix pour, contre, abstentions, base, voix requises, résultat. Le PV rédigé garde
  aussi ce qu'il nomme : contre, abstentions, voix sans droit. Aucune lecture ne les refait depuis les bulletins.
- **Une seule fonction** rend le dernier jour où ils sont gardés, d'après l'assemblée, le PV et les litiges. L'effacement, la lecture, la correction, le PV à tirer,
  l'annonce et « toutes mes données » l'appellent. Elle compare des jours, à l'heure de Bruxelles : rien n'attend l'étape.
- **La lecture d'un litige l'appelle aussi**, pour ce litige seul. Pour chaque assemblée visée, « votes_retenus » dit « en cours », ou le dernier jour où ce litige
  retient les votes. Il ne regarde ni le terme ordinaire, ni un autre litige. Le champ est absent quand ce litige ne retient rien, et du dossier de vente. Remplacé,
  un litige ne le donne que pour les assemblées que le second ne vise plus. Le second le donne pour les siennes
  ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-septième-amendement-du-2026-12-28)).

| Situation | Dernier jour gardé, assemblée du 12 mars 2027 |
|---|---|
| PV transmis dans les cinq mois | cinq mois après l'assemblée : le 12 août 2027. Le jour manque : le dernier du mois |
| PV transmis plus tard | la transmission. L'effacement est dans la même transaction |
| PV jamais transmis | douze mois après l'assemblée : le 12 mars 2028 |
| Un litige inscrit à temps attaque une décision de l'assemblée | tant qu'il est en cours, même au-delà des douze mois |
| Ce litige a pris fin, par un jugement ou sans | un mois après l'inscription de cette fin, ou le terme ordinaire s'il est plus tard |
| Cette fin, ou ce jugement, est corrigé par un second, sur le même litige | le mois part toujours de la première inscription |
| Cette fin est annulée | le litige est de nouveau en cours : il les retient, s'ils existent encore |
| Une nouvelle fin est inscrite après une fin annulée | un mois après l'inscription de la nouvelle : ce n'est pas une correction |
| Un jugement corrigé citait le mauvais litige : pour le litige cité à tort | il est de nouveau en cours : il les retient, s'ils existent encore |
| Ce même jugement corrigé : pour le bon litige | un mois après l'inscription du second jugement, ou le terme ordinaire s'il est plus tard |
| Un jugement est déposé après une fin sans jugement | acte nouveau : un mois après l'inscription du jugement, si les votes existent encore |
| Un recours inscrit pendant ce mois cite la même décision | il retient par lui-même, avec la même règle |
| Un recours inscrit pendant ce mois cite seulement ce litige | il retient aussi, et suit le litige cité : voir les remplacements |
| Ce litige, en cours, est remplacé, et le second vise encore l'assemblée | le second compte à la date du premier |
| Ce litige, en cours, est remplacé, et le second ne la vise plus | un mois après le remplacement, ou le terme ordinaire s'il est plus tard. Remplacé le 1er septembre 2027 : le 1er octobre |
| Un nouveau remplacement la vise de nouveau pendant ce mois | il les retient encore. Après ce mois, rien ne revient |
| Ce litige, déjà fini, est remplacé ; le premier visait l'assemblée, que le second la vise encore ou non | la date d'inscription de sa fin reste : le mois ouvert ne change pas. Fin inscrite le 10 janvier 2028, remplacé le 20 : le 10 février |
| Un litige en cours est remplacé, et le second vise l'assemblée pour la première fois | il compte à sa propre date |
| Un litige déjà fini est remplacé, et le second vise l'assemblée pour la première fois | il ne retient rien lui-même : le terme ordinaire |
| Un recours en cours cite seulement un litige, en cours ou fini, remplacé et qui ne vise plus l'assemblée | le recours compte, pour elle, comme fini ce jour-là : un mois après le remplacement |
| Un recours en cours cite un litige, en cours ou fini, remplacé et qui vise l'assemblée pour la première fois | le recours la retient, à la date du remplacement, si les votes existent encore |

Le dernier jour est le plus tardif de ceux que donnent le terme ordinaire et chaque litige ou recours. Rien d'effacé ne revient.

- **Remplacer un litige n'efface jamais rien sur-le-champ.** Seules l'étape du jour et la transmission du PV effacent.
- **L'étape du jour**, celle que Sluis lance, prend le verrou de l'ACP, relit le PV et les litiges, puis efface. Un litige inscrit au même moment passe avant ou après,
  jamais entre les deux. Une étape manquée se rattrape le lendemain.
- **La base tient la même règle** : elle n'efface que par une fonction, qui refait le calcul et refuse avant le terme. Personne d'autre n'y supprime une ligne.
- **Après** : ni présence, ni heure, ni vote ne se note ou ne se corrige, et aucun PV ne se tire des votes : 422 « votes_effaces ». Un PV déjà rédigé se dépose encore.
- **Avant les douze mois** : un mois avant l'effacement, sans PV transmis, le travail de fond écrit « pv_pas_transmis », une fois par jour d'effacement. À une seule personne : celle qui
  tient la séance ; sans titre ce jour-là, le syndic en fonction ; à défaut, l'administratrice.
  - Un litige qui retient les votes : aucune annonce. Inscrit après elle, ou de nouveau en cours, il la retire de la tête.
  - Un litige ou un recours cesse de les retenir, par sa fin ou par un remplacement qui ne vise plus l'assemblée, et aucun autre ne les retient : le dernier jour se recalcule. Un
    mois ou moins : l'annonce part aussitôt, avec le nouveau jour. Plus d'un mois : elle part un mois avant. Corriger une fin ou un litige déjà fini
    n'en écrit pas d'autre, sauf si un recours cesse alors de les retenir. Un jugement après une fin sans jugement change le jour : une neuve remplace l'ancienne.
    Fin inscrite le 1er mars 2028 : elle part ce jour-là et dit le 2 avril.
- **La trace d'un avertissement** ne nomme personne : elle suit l'acte et ne s'efface pas ici (§ 13, règle 7 du modèle).
- **Au journal des gestes**, l'assemblée et le moment, rien d'autre : « PV transmis », « votes notés effacés », « votes notés retenus », « votes notés plus retenus ».
  - **« Retenus »** s'écrit quand plus rien ne les retenait et qu'un litige ou un recours en cours les retient : inscription, fin annulée, jugement corrigé qui le
    citait à tort, ou remplacement qui vise l'assemblée, aussi quand seul un recours les retient par le litige cité.
  - **« Plus retenus »** s'écrit quand le dernier qui les retenait cesse : sa fin, même nouvelle après une fin annulée, le second jugement qui le cite, son
    remplacement ou, pour un recours, le remplacement du litige cité, même déjà fini. Il s'écrit une fois de plus pour un jugement déposé après une fin sans jugement,
    si rien ne les retient.
  - **Aucune des deux** pour une fin ou un jugement corrigé sur le même litige, ni pour un litige déjà fini et remplacé, si aucun recours en cours ne change : le mois
    repartirait. Aucune non plus tant qu'un autre litige les retient, ni après l'effacement.
  - **Un geste, une ligne au plus par assemblée.** L'état se compare avant et après tout le geste, dans la même transaction. Un jugement corrigé remet un litige en cours et
    en finit un autre. S'ils visent la même assemblée, le premier la retient : « retenus » si rien ne la retenait avant, sinon aucune ligne. Jamais « plus retenus ».

### Après une restauration

Une sauvegarde rend l'état du jour où elle a été faite. Le journal, gardé hors de la machine
([ADR 0071](../adr/0071-livraison-a-sluis.md#second-amendement-du-2026-12-25)), dit ce qui s'est passé depuis.

```
 base restaurée, marquée ──► rejeu du journal ── échec ──► le service reste fermé, la commande dit pourquoi
        « pas prêt »               │ réussi
                                   └──► liste ──► gestes de la commande refaits ──► marque retirée ──► réouverture
```

| Ce que le journal note, par geste, identifiants et moment | Au rejeu |
|---|---|
| effacement, accès fermé | refait. Une clé de personne dans la liste des clés détruites vaut effacement, même sans ligne |
| fin d'un titre ou d'une délégation | refaite. Un titre que la sauvegarde ne connaît pas s'inscrit de nouveau (FR-004). Pour un copropriétaire qui n'avait plus de lot, seul son accès à l'ACP se ferme |
| mot de passe, second facteur, codes de secours changés ; code de secours utilisé | l'ancien ne sert plus. L'accès se rouvre par « mot de passe oublié » ou par un nouveau second facteur |
| courriel changé | la fiche n'en a plus, et son compte n'est plus ouvert. L'administratrice en saisit un autre ; pour une administratrice, la commande |
| second facteur retiré par la commande | refait |
| PV transmis | les observations de cette assemblée s'effacent de nouveau. L'étape du jour passe aussi, pour les quatre mois, avant que la marque soit retirée. Pour les votes notés, cette ligne fixe la date de transmission, même si le PV est à transmettre de nouveau |
| votes notés effacés | effacés de nouveau, avec la trace de séance |
| votes notés retenus, si c'est la dernière des deux lignes | gardés deux mois après la réouverture, sans être montrés à personne de plus. L'assemblée est dans la liste, pour le syndic. Un litige, un recours, un remplacement, une fin annulée ou un jugement corrigé, inscrit de nouveau dans ce délai, compte à la date de la ligne |
| votes notés plus retenus, si c'est la dernière des deux lignes | le mois de plus compte depuis cette ligne, même si la sauvegarde montre encore le litige en cours. Sa fin ou son remplacement inscrit de nouveau garde cette date. Un litige ou un recours neuf, inscrit à temps, les retient. Un jugement déposé après une fin sans jugement compte toujours à son inscription, même refait : le mois peut être plus long, jamais plus court |
| administratrice ajoutée, son adresse corrigée, pièce retirée, nom corrigé | dans la liste de l'exploitant |
| geste sur une fiche | dans la liste, pour l'administratrice |
| lecture de la pièce d'un acte de base à valider | rien à refaire : la ligne reste |

Les lignes sont écrites dans la transaction du geste, par la route comme par la commande. Aucune ne porte de contenu : un courriel
changé se note, il ne se lit pas.

1. **Marque** : la restauration la pose avant de démarrer le serveur. Tant qu'elle y est, il ne se dit pas « prêt ».
2. **Lecture** : le journal reprend au rang qui suit le dernier de la base. Absent, illisible ou troué : tout s'arrête.
3. **Rejeu** : la table ci-dessus, dans l'ordre des rangs, en une transaction, sans nouvelle annonce. Une ligne déjà dans la base est
   passée : rejouer deux fois donne le même état. La liste des clés détruites se rejoue dans la même étape : la fiche qui porte l'identifiant
   d'une de ces clés est effacée comme par le geste, marque, courriel et empreinte compris. Sessions, liens et jetons de la sauvegarde sont annulés.
4. **Liste rendue à l'exploitant**, avec le geste, les identifiants et le moment :
   - les gestes de la commande qui ne se rejouent pas : administratrice ajoutée, son adresse corrigée, pièce retirée,
     nom corrigé. L'exploitant les refait **avant** la réouverture. Le journal ne dit ni le nom, ni le motif : il les redonne ;
   - les fiches modifiées depuis la sauvegarde : il les transmet à l'administratrice, qui refait les gestes utiles, au
     besoin après la réouverture ;
   - **à part, les gestes qui visent une personne effacée depuis** : « personne effacée, rien à refaire ». Ils ne sont proposés ni à
     l'exploitant, ni à l'administratrice. La liste se fait après le rejeu, donc avec tous les effacements connus.
5. **Marque retirée** : aussitôt, si la liste ne porte aucun geste de la commande à refaire. Sinon, l'exploitant les refait, puis le
   confirme à la commande, qui retire la marque. Un geste signalé à part ne la retient pas.
6. **Refaire un geste cite sa ligne dans la liste.** Tant que la marque est là, la commande n'ajoute une administratrice que pour une ligne à
   refaire. Une ligne signalée à part est refusée, « fiche_effacee » : aucune fiche, neuve ou non, n'y reçoit cette qualité.

Une fermeture rejouée efface l'accès et le téléphone. L'adresse vérifiée n'est pas dans le journal : la fiche est donc dans
la liste. **Limite de la 0.1.0** : une ligne pas encore sortie au moment de la panne est perdue avec la machine. Un effacement qui a répondu « Réussi »
n'échappe à cette perte que si Sluis garde le journal et la liste des clés détruites hors de la machine, dans un délai convenu et mesuré. Ce délai n'est
pas encore convenu ([ADR 0071](../adr/0071-livraison-a-sluis.md#neuvième-amendement-du-2026-12-26)). Chaque jour, le
journal du serveur dit le dernier rang : une fin coupée se voit au jour près.

## 10. Menaces

**Frontières** : le navigateur, chaque ACP envers les autres, le serveur envers la base, le produit
envers ceux qui l'exploitent.

Les exigences par parcours, le défaut que chaque test doit voir et les sources sont dans [sécurité](securite.md). Cette
table fait foi pour la liste. Aucune menace n'est avérée, puisqu'il n'y a pas de code. Chaque exigence est citée par
au moins un test `@security`, qui échoue quand la protection manque.

| Exigence | Menace (STRIDE) | Réponse | Vérifiée par |
|---|---|---|---|
| **SEC-001** | Lire une autre ACP en changeant un identifiant, ou avec le titre d'un autre (I) | accès typé, titre lié à la personne, politique de lignes, 404 | FR-005, chaque route |
| **SEC-002** | Citer l'objet ou la personne d'une autre ACP dans un corps (T, I) | clé étrangère composée ; une personne n'est citée que si elle a ou a eu un titre ici | FR-005, FR-036 |
| **SEC-003** | Agir avec un titre clos, échu, à confirmer ou insuffisant (E) | état calculé à chaque appel, table unique ; fin d'un titre de syndic avant son terme, par deux personnes ; mandat fini : la remise du dossier seule, lue quatre-vingt-dix jours au plus, puis la liste de ce qui manque | FR-004, FR-006, FR-008, FR-042 |
| **SEC-004** | Prendre un compte par essais ou vol de mot de passe (S) | Argon2id réglé au moins au minimum d'OWASP, quinze caractères, mots de passe connus refusés, ralentissement, cent échecs de suite au plus dont dix gardés aux appareils reconnus, second facteur, code à usage unique | FR-003 |
| **SEC-005** | Garder une session volée (S) | révocation immédiate, cookie strict, douze heures au plus | FR-003 |
| **SEC-006** | Savoir si une personne a un compte (I) | même réponse, mêmes appels et même travail avant de répondre, sur toutes les routes ; durée mesurée et montrée | FR-002, FR-003, FR-006 |
| **SEC-007** | Retoucher ou supprimer un acte en base, ou remplacer le fichier d'une pièce (T, R) | déclencheur, puis chaîne signée ; traces des gestes en ajout seul, gardées cinq ans ; fichier comparé avant d'être rendu à l'empreinte gardée, SHA-256 ou plus forte, aucun octet si elle diffère | FR-011, FR-040, FR-041, FR-050 |
| **SEC-008** | Couper la fin de la chaîne (T, R) | dernière empreinte imprimée sur les documents remis, et gardée hors de la base | FR-041 |
| **SEC-009** | Valider un acte sans preuve, à moitié, ou sur un constat remplacé (R, T) | une seule transaction, un seul verrou par ACP ; écriture corrective et dette choisie calculées dessous | FR-034, FR-041, FR-043 |
| **SEC-010** | Envoyer une majorité, une part ou une ACP depuis l'écran (T) | champ inconnu refusé, calcul au serveur | FR-020, FR-031 |
| **SEC-011** | Détourner un paiement en changeant l'IBAN d'un fournisseur (T) | nouvelle validation, montrée au conseil ; tout IBAN jamais payé est signalé | FR-032 |
| **SEC-012** | Déposer un fichier piégé (T, E) | types admis lus dans le contenu, nom neutralisé, téléchargement seul | FR-040 |
| **SEC-013** | Deviner, retrouver ou faire suivre un lien de notaire (S, I) | 256 bits de hasard, empreinte gardée, trente jours au plus, retrait, trace, jeton absent des journaux | FR-043 |
| **SEC-014** | Abuser du rôle d'administratrice (E, I) | aucun titre pour soi, par aucun chemin ; un dépannage à la fois, motivé et annoncé ; première administratrice par la commande seule ; les premiers titulaires se corrigent par un constat du syndic ; qui constate ne confirme pas ; seules les personnes du constat se confirment ; un lot garde ses titulaires quand l'acte de base est corrigé ; qui prépare un titre ne le confirme pas ; jour et convocateur de l'assemblée relus avant de confirmer ; homonymes montrés avant d'inscrire une fiche ; après le premier titre de syndic, qui écrit un acte de base ne le valide pas ; un brouillon d'acte ne cite qu'une pièce déposée à cette fin, lue le temps de l'attente et avec une trace ; aucun mandataire inscrit pour soi ; fiche d'une administratrice par la commande seule | FR-002, FR-004, FR-006, FR-007, FR-011, FR-012, FR-013, FR-043, FR-050 |
| **SEC-015** | Trouver un nom, un IBAN ou un jeton dans un journal ou une erreur (I) | identifiants seulement, contrôle automatique | FR-041, FR-045, FR-050 |
| **SEC-016** | Faire agir une personne connectée à son insu (T) | cookie `SameSite=Strict`, `Secure` et `HttpOnly`, et origine vérifiée avant la session ; aucune lecture ne modifie ; aucune page affichée dans un autre site ; un seul moyen de s'identifier | FR-003 |
| **SEC-017** | Épuiser le serveur (D) | tailles, listes et nombres bornés ; délais ; débit par personne, par ACP et par origine ; quota, part par personne et réserves. Chiffres : [sécurité, § 5](securite.md#taille-débit-et-quota-sec-017) | contrat, FR-040, `mesure` |
| **SEC-018** | Contourner le second facteur, ou agir avec une session volée (S, E) | un nouveau lien ne le lève pas, le remplacer exige de l'avoir passé, un geste sensible exige un code récent, la commande seule le retire | FR-003, FR-050 |
| **SEC-019** | Détourner les appels en changeant le compte de l'ACP (T) | pièce de la banque, second facteur récent, sept jours avant usage même avec une date passée, annonce à tous, compte neuf signalé sur l'appel | FR-014, FR-033, FR-046 |
| **SEC-020** | Prendre l'identité d'une personne par ses coordonnées, ou les lire (S, I) | courriel confirmé depuis la nouvelle adresse, ancienne prévenue, fiche existante jamais modifiée par un titre préparé, coordonnées à inscrire lues par l'administratrice seule puis effacées | FR-002, FR-013, FR-025, FR-043, FR-045 |
| **SEC-021** | Rejouer la demande d'un autre pour lire sa réponse (I, T) | clé liée à la personne, au titre et au contenu ; accès vérifié avant ; réponse composée avec les droits du moment, jamais gardée | FR-005, contrat |
| **SEC-022** | Faire exécuter un texte : base, écran, document, tableur, courriel (T, E) | paramètres liés, texte échappé, politique de contenu, cellules neutralisées | FR-020, FR-035, FR-046 |
| **SEC-023** | Falsifier un vote, ou lire celui d'un voisin (T, I) | bulletins relus avant le PV, fermés ensuite à tous, chacun relisant le sien seul ; résultat avec les voix sans droit et sa trace à qui tient la séance, jusqu'au PV ; correction tracée, empreinte sur le PV imprimé | FR-023, FR-024 |
| **SEC-024** | Faire revenir par une sauvegarde ce qui était effacé ou révoqué (I, E) | effacements, accès fermés, fins de titre et accès changés rejoués avant la réouverture, sessions et liens annulés, clés gardées à part et moins longtemps | FR-045, FR-050, A.8.13 |
| **SEC-025** | Obtenir un secret ou une clé, ou signer à la place du produit (I, S) | un secret par usage, aucun par défaut, clés non exportables | FR-041, squelette |
| **SEC-026** | Entrer par une dépendance ou une image modifiée (T, E) | versions figées, composants listés, empreinte, faille grave bloquante | `plancher` |
| **SEC-027** | Taire ou noyer l'annonce d'un geste grave (R) | annonce écrite avec l'acte, geste sensible nommé en premier | FR-046, FR-050 |
| **SEC-028** | Ouvrir un flux non prévu, entrant ou sortant (I, E) | cinq voisins, aucune adresse suivie, mesures fermées à l'entrée | `integration`, Sluis |
| **SEC-029** | Passer un acte sans que son avertissement soit rendu, ou en fausser la trace (R, T) | les règles d'abord ; avertissement recalculé au serveur, sous le verrou, à chaque envoi ; trace dans la transaction de l'acte, en ajout seul | FR-004, FR-008, FR-012, FR-013, FR-014, FR-016, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-027, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-042, FR-043 |
| **SEC-030** | Se faire passer pour un voisin du serveur : base, coffre, stockage, relais (S, T, I) | chiffrement et identité vérifiés, sinon refus de démarrer hors développement | `integration`, squelette |

**Limites utiles aux ACP** : celui qui administre le serveur peut lire ce qu'il affiche (S5). KoproGo vérifie la forme d'une
pièce, jamais le fond. La liste est dans [sécurité, § 8](securite.md#8-limites-utiles-aux-acp).

## 11. Tests

| Niveau | Où | Sur quoi |
|---|---|---|
| Unitaire | domaine | chaque règle, bornes comprises. Répartition et votes éprouvés par tirage au hasard |
| Cas d'usage | application | les quatre classes de chaque exigence |
| BDD | application, par les cas d'usage et un vrai service d'accès | les scénarios du PRD, en français |
| Intégration | PostgreSQL jetable | séparation, immutabilité, concurrence |
| Contrat | serveur réel | les 80 points d'API |
| Bout en bout | navigateur, avec un compte par rôle | les sept flux du PRD |

- Quatre classes par story : `@happy`, `@negative`, `@edge`, `@security`.
- Test rouge d'abord. Une fois corrigé, on remet le défaut : le test doit échouer.
- Une règle est faite quand un cas d'usage appelé par le produit la prouve.
- Pas d'objectif de couverture en pour cent. La mesure est : règles du modèle prouvées, sur toutes celles que lit
  le gate `conception`, moins celles qui sont hors de la 0.1.0 (B10, G20, K1 à K4).
- Un test compare la liste `droits` à la matrice, pour chaque rôle.

**Les sept tests de contrat** de [pertinence des tests, § 5](pertinence-des-tests.md#5-tests-de-contrat) :

| Test | Où il vit | Quand |
|---|---|---|
| 1. Chaque exemple suit son schéma | gate `conception` | déjà |
| 1. Le serveur rend le même `code` et la même `regle` | gate `contrat` | la story de la route |
| 2. Chaque code déclaré a un test ; un code rendu et non déclaré est rouge | gate `contrat` : le client de test note chaque réponse reçue et la compare | story 0.2, puis chaque route |
| 3. 429 et 503, puis 408, 413 et 415 | gate `contrat` : un test générique sur la liste des routes | story 0.2 |
| 4. 401, 403 et 404, par route et par titre | gate `contrat` : un tableau tiré de la matrice. ACP inconnue et ACP d'autrui, même réponse | dès la première route d'une ACP |
| 5. Clé rejouée, avec les mêmes droits puis avec une lecture réduite ; accusé rejoué, changé, ou envoyé sans titre | gate `contrat`, sur PostgreSQL jetable | la première route qui l'exige |
| 6. Le client régénéré ne change pas | gate `conformite` | story 0.2 |
| 7. Route servie hors du contrat, ou l'inverse | gate `conformite` | story 0.2 |

Un exemple de réussite n'a pas à être cité par son nom dans un document : le test 1 les prend tous.

## 12. Du mot au code

Le code parle la langue du [modèle](../domaine/modele-de-domaine.md), en français, sans accent.

| Mot | Code | Table |
|---|---|---|
| ACP | `Acp`, `AcpId` | `acps` |
| Titre, mandat, délégation | `Titre`, `Mandat`, `Delegation` | `titres`, `delegations` |
| Acte de base, lot, quotité | `ActeDeBase`, `Lot`, `Quotite` | `actes_de_base`, `lots` |
| Détention | `Detention` | `detentions` |
| Assemblée, point, décision | `Assemblee`, `Point`, `Decision` | `assemblees`, `points`, `decisions` |
| Jugement, litige, fin sans jugement | `Jugement`, `Litige`, `FinDeLitige` | `decisions`, `litiges` |
| Compte de l'ACP | `CompteAcp` | `comptes_acp` |
| Roulement permanent, frais extraordinaires | `RoulementPermanent`, `FraisExtraordinaires` | calculés |
| Constat de vente, ou de correction des premiers titulaires | `ConstatDeVente`, `ConstatDeCorrection` | `constats_de_vente` |
| Écriture corrective, sa ligne | `EcritureCorrective`, `LigneCorrective` | `ecritures_correctives`, `lignes_correctives` |
| Correction d'une vente confirmée | `CorrectionDeVente` | `constats_de_vente` |
| Dette choisie | `DetteChoisie` | `encaissements` |
| Avertissement lu | `AvertissementLu` | `avertissements_lus` |
| Assemblée avant l'acte | `AssembleeAvantActe` | `assemblees_avant_acte` |
| Coordonnées en attente | `CoordonneesEnAttente` | `coordonnees_en_attente` |
| Charge, part | `Charge`, `Part` | `charges`, `parts` |
| Pièce | `Piece` | `pieces` |
| Courriel à confirmer | `CourrielAConfirmer` | `fiches` |
| Preuve | `Preuve` | `audit_entrees`, nom donné par Kongruenz |

Un gate refuse les mots écartés par le modèle : organisation, client, unité, superadmin.

## 13. Décisions

| ADR | Décision | Difficile à défaire |
|---|---|---|
| [0064](../adr/0064-socle-et-decoupage-du-noyau.md) | un programme, sur le kit Rust de Foyer | non |
| [0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md) | accès tenu par le type, puis par la base | non |
| [0066](../adr/0066-actes-immuables-et-deux-dates.md) | actes immuables, deux dates | **oui** |
| [0067](../adr/0067-preuve-signee-par-kongruenz.md) | preuve signée avec Kongruenz, même transaction | **oui** |
| [0068](../adr/0068-contrat-d-api-materialise.md) | contrat écrit d'abord, tenu par des contrôles | en partie |
| [0069](../adr/0069-identite-et-donnees-personnelles.md) | comptes propres, second facteur, une clé par personne et par pièce | **oui** |
| [0070](../adr/0070-petite-comptabilite-derriere-un-port.md) | centimes entiers, comptabilité remplaçable, TVA comprise | non |
| [0071](../adr/0071-livraison-a-sluis.md) | une image livrée à Sluis, déploiement dans un dépôt à part | en partie |
| [0072](../adr/0072-mutants-declares.md) | mutants déclarés, joués par un gate | non |

« Oui » vaut à partir de la première donnée réelle. D'ici là, tout se change.

## 14. Ce que la suite demandera

Vérifié le 2026-12-24 : rien ici n'empêche la comptabilité complète de la 0.2.0, ni une brique. Aucun de ces
points n'est ajouté à la 0.1.0.

**Comptabilité complète.** Elle se branche derrière le port `Comptabilite`, qui reçoit des faits, et change au
début d'un exercice (C17). Pour des écritures en partie double, il faudra en plus la nature de chaque dépense et
le solde de départ par fonds. Ils se complètent après coup, pièces en main. L'origine de chaque mouvement et chaque dette
de reprise, avec son créancier, sont déjà gardées et exportées.

**Une brique.** Elle dépend du noyau et passe par le même `AccesAcp` (K1, K2). Le noyau n'en nomme aucune : ni
module, ni table, ni champ. Deux manques à traiter avec la première brique, pas avant :

- l'activation par ACP (K3) n'a pas de place. Elle ira dans le module qui accueille les briques, pas dans `Acp` ;
- une brique doit savoir qu'un titre a pris fin. Elle le lit à chaque geste par `AccesAcp`, comme le noyau. Aucun
  signal n'est émis vers elle.

## 15. Ce qui reste ouvert

Les groupes sont ceux du [tri](../domaine/modele-de-domaine.md#qui-répond-et-quand) décidé par le PO le 2026-12-27. **B** : un syndic
professionnel ou un comptable du pilote relit, un juriste seulement s'il reste un doute. **C** : l'ASBL répond. Les numéros sont ceux
des questions du modèle : « droit » pour le § 13, « comptes » pour le § 14. Aucune n'a encore de réponse.

| Point | Qui | Avant |
|---|---|---|
| Format de preuve, schéma et registre des clés chez Kongruenz | PO | la première donnée réelle |
| TVA comprise dans la charge (sans question au modèle) | groupe B | l'usage réel de la règle |
| Ordre des dettes éteintes, avoir, dette de reprise, vendeur après l'acte, appel renvoyé, dette née à la validation, roulement permanent, écart des frais extraordinaires (droit 20 ; comptes 1 à 4, 8, 9 et 16) | groupe B | l'usage réel de la règle |
| La pièce d'un avoir, et ce qu'en lisent le commissaire et le comptable externe (comptes 16) | groupe C | toute donnée réelle |
| Qui porte des frais extraordinaires après une vente ; correction par un nouveau transfert ; à qui s'adresse l'appel d'un lot à plusieurs titulaires (droit 23, 24, 25, 28, 30, 31 et 35) | groupe B | l'usage réel de la règle |
| Le passage au code | PO | la première ligne de code |
| Quatre des vingt lectures : son propre vote (droit 19), les appels d'un lot (sans question), l'adresse pour un recommandé (droit 46), les participants sans successeur (droit 45) | groupe C | toute donnée réelle |
| Lecture des pièces des comptes, relevés bancaires compris (sans question) | groupe C | toute donnée réelle |
| Exercice clos jamais rouvert, reprise figée (droit 37 ; comptes 11) | groupe B | l'usage réel de la règle |
| Effacer le contenu d'une pièce : une demande vérifiée suffit-elle, et peut-on garder l'empreinte, la date et la trace ? (droit 41) | groupe C | toute donnée réelle |
| La valeur de l'acte qui cite une pièce effacée (droit 41) | groupe B | l'usage réel de la règle |
| Les autres questions du modèle, § 13 et 14 | le groupe de chacune | l'usage réel de la règle en B, toute donnée réelle en C |
| Lecture du dossier fermée au 91e jour (droit 3) | groupe C | toute donnée réelle |
| [P-1](protection-des-donnees.md#à-décider-par-le-po) : comment informer une personne, avec ou sans compte. Manque : le moyen de l'informer | PO, puis l'ASBL | toute donnée réelle |
| P-2 : le refus d'effacer un syndic sortant qui ne complète jamais sa remise a-t-il une fin ? Manque : la réponse, avec l'avis de l'ASBL | PO, puis l'ASBL | toute donnée réelle |
| P-3 : que devient la fiche d'une personne qui n'a plus de titre ? Manque : la durée de garde, à dire dans `GET /moi/donnees` | PO, puis l'ASBL | toute donnée réelle |
| P-4 : comment une ACP part avec ses données. Manque : la procédure de départ, écrite et essayée | PO, puis l'ASBL | toute donnée réelle |
| P-5 : comment traiter une demande de limitation. Manque : la procédure, écrite | PO, puis l'ASBL | toute donnée réelle |
| P-6 : le motif reste-t-il exigé pour demander un effacement ? Manque : la réponse. Il est exigé d'ici là | PO, puis l'ASBL | toute donnée réelle |
| Les autres durées non fixées de `GET /moi/donnees`, la base de chaque sorte, la durée des observations des occupants | l'ASBL | toute donnée réelle |
| Bulletins et trace de séance : cinq mois, douze sans PV transmis, un mois après un litige. Ces durées conviennent-elles ? (G17, questions 19 et 61) Décidé d'ici là par délégation du PO | l'ASBL | toute donnée réelle |
| Observations des occupants : effacées au PV transmis, au plus tard quatre mois après l'assemblée. Ces deux moments conviennent-ils ? (G21, question 61) Décidé d'ici là par délégation du PO | l'ASBL | toute donnée réelle |
| Mentions légales de la page « à propos » | l'ASBL | toute donnée réelle |
| Délais d'une demande lente, parts, réserves, débit, seuils de l'appareil reconnu, réglage d'Argon2id au-dessus du minimum | mesure | la première recette |
| Bibliothèques des documents : Typst et rust_xlsxwriter, à essayer | l'essai dans la story qui fait le premier document | cette story |
| Mémoire, latence, trente ACP pour un syndic | mesure | la fin de l'incrément 1 |
| [Plan de gestion des vulnérabilités](plan-vulnerabilites.md) : part de l'architecte sécurité, d'AppSec, du Pentester et du Veilleur mutants | ces personas, puis PO | la première recette |
| L'effacement attend la remise du dossier, pour tout syndic sortant (décidé par le PO le 2026-12-27) | l'ASBL | toute donnée réelle |
