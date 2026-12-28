# Matrice des rôles

- **Statut** : validée par @gilmry le 2026-12-24, dans le texte de `4b9c9277`. Modifiée depuis. Chaque changement et son origine
  sont [en fin de page](#mise-à-jour-du-2026-12-24).
- **Validé par le PO**, le 2026-12-24 :
  - la matrice de ce jour-là, avec [deux corrections du contrat et quatre droits](#ce-que-la-matrice-a-fait-corriger) ;
  - D1 à D14 ;
  - trois droits : l'administratrice confirme une délégation, et lit l'acte de vente à confirmer ; un copropriétaire dépose sa
    requête signée.

  L'accord porte sur ces décisions, pas sur le texte qui les écrit ici.
- **Décidé par le PO**, le 2026-12-26 :
  - [Vingt lectures](#lectures-gardées-par-le-po), gardées ;
  - gardées aussi, [cinq précisions](#précisions-de-lectures-gardées-par-le-po) d'une lecture déjà ouverte, en plus des vingt :
    1. le total dû par les lots, avoirs déduits (C16) ;
    2. le lot, à côté du nom, dans la liste à poster (S4) ;
    3. le rang et la date de la première entrée touchée, si la preuve est rompue (A1) ;
    4. la pièce de son propre remboursement, et la demande écrite qui l'accompagne (C19) ;
    5. le jour de la première inscription, dans une correction des premiers titulaires (C8).
  - gardé : la lecture des pièces des comptes, relevés bancaires compris, par le conseil, le commissaire et le comptable externe
    (T9, M22), à confirmer par un comptable et par un juriste ;
  - gardé : qui prépare un titre ne le confirme pas (T10) ; l'exercice clos jamais rouvert et la reprise figée (C8, C19), à
    confirmer par un comptable ; le remboursement d'un avoir (C19) ; la commande du serveur (S5), dont l'effacement d'une pièce
    reste à confirmer par un juriste ;
  - supprimé : le délai imposé à un nouveau titre de syndic avant son premier constat (C8).
- **Décidé par le PO**, le 2026-12-27 :
  - un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre le dossier ; aucun paiement ne part, même urgent (M2, M3) ;
  - une erreur sur un exercice clos se corrige par une écriture corrective dans l'exercice ouvert (C19) ;
  - tout syndic sortant, échu, révoqué ou démissionnaire, lit le dossier pendant 90 jours après la fin de son mandat, pas au-delà ;
    déclarer la remise reste toujours possible (M3) ;
  - l'effacement de ses données attend une remise complète (A5), à confirmer par l'ASBL avant toute donnée réelle.
- **Décidé par le PO**, le 2026-12-28 : [cinq décisions](#droits-décidés-par-le-po-le-2026-12-28), dont trois droits nouveaux :
  - la trace des corrections de séance s'efface en même temps que les votes (D11, G17) ;
  - l'administratrice qui peut confirmer la fin d'un mandat lit la lettre de démission ou l'acte de décès (T10, S1) ;
  - un devis unique sans motif s'inscrit après avertissement, « motif non donné » (C12) ;
  - le syndic en fonction dépose le PV signé, quand qui a convoqué sans syndic ne peut plus le faire (M21) ;
  - un jugement inscrit par un syndic partie au procès attend l'accord d'une administratrice, qui le lit (C15).
- **Accepté comme base de travail**, le 2026-12-26 : tous les autres changements décidés par délégation. Le PO ne les a pas
  validés un par un, et peut revenir sur chacun. Un juriste et un comptable relisent avant toute donnée réelle.
- **Le passage au code n'est pas accordé.** Il demande un accord séparé.
- **Source** : [modèle de domaine](../domaine/modele-de-domaine.md) (règles T, M, G, S),
  [PRD](prd.md), et la table courte de l'[architecture](architecture.md#qui-peut-quoi), qu'elle
  détaille. En cas d'écart, le modèle signé prime.
- **Contrôle** : le gate `conception` vérifie que chaque point d'API y figure une fois, et que le contrat
  n'accepte l'absence de titre que là où l'administratrice a un droit. Il déroule aussi les
  [parcours](parcours.json) : un appel refusé ici le fait échouer.

Ce qui n'est pas écrit « oui » est refusé.

## Les rôles

| Rôle | D'où il vient | Il voit |
|---|---|---|
| **Copropriétaire** | il détient un lot | la vie de l'ACP, et sa part |
| **Conseil** | élu par l'assemblée | tout, pour contrôler |
| **Commissaire** aux comptes | désigné chaque année par l'assemblée | tout, pour contrôler |
| **Syndic** | nommé par le ROI, l'assemblée ou le juge | tout, pour gérer |
| **Comptable externe** | mandaté par l'ACP, il survit au changement de syndic | les comptes seulement |
| **Délégué** | choisi par le syndic, il part avec lui | ce qui lui est confié |
| **Administratrice** | tient le registre de KoproGo, sans titre dans l'ACP | ce qu'elle inscrit |
| **Dépannage** | l'administratrice, sur motif, quatre heures au plus | l'ACP, en lecture |

Une personne peut avoir plusieurs titres. Elle agit sous un seul à la fois (T3).

## Lire une case

| Mot | Sens |
|---|---|
| oui | permis |
| non | refusé |
| soi | seulement ce qui la concerne |
| confié | seulement si la délégation le dit |
| décision | seulement si une décision d'assemblée le permet, pour une durée |
| partiel | voir la note sous la table |

## Dans une ACP

### Titres et accès

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lire l'ACP | `GET /acps/{acp}` | oui | oui | oui | oui | oui | oui | oui | oui |
| Lire qui peut agir | `GET /acps/{acp}/titres` | partiel | oui | oui | oui | partiel | partiel | oui | oui |
| Inscrire un titre | `POST /acps/{acp}/titres` | non | non | non | non | non | non | oui | non |
| Clore un titre | `POST /acps/{acp}/titres/{titre}/cloture` | non | non | non | partiel | non | non | oui | non |
| Inscrire les preuves du syndic | `PUT /acps/{acp}/preuves-du-syndic` | non | non | non | oui | non | non | oui | non |
| Préparer une délégation | `POST /acps/{acp}/delegations` | non | non | non | partiel | non | non | non | non |
| Lire les dépannages | `GET /acps/{acp}/depannages` | oui | oui | oui | oui | oui | oui | oui | oui |

- **Lire qui peut agir** : tous voient qui agit pour l'ACP. Un copropriétaire, le comptable externe et un
  délégué ne voient pas les titres des autres copropriétaires : ces noms se demandent par la liste des
  participants (B9). L'administratrice seule lit les coordonnées des personnes à inscrire, jusqu'à la
  confirmation du titre.
- **Inscrire un titre** : l'administratrice inscrit, ou confirme un titre préparé par un PV ou par une
  délégation (T10). Jamais à son propre nom, ni par un titre, ni par un lot, ni par une vente, ni
  quand le titre la nomme représentante d'une société (T8) : une autre personne administratrice le fait (S3).
  Pour un syndic nommé par une assemblée, elle lit le jour de l'assemblée et qui l'a convoquée, avant d'inscrire ou de
  confirmer. Elle seule les lit avec le titre : pour tout autre lecteur, ils sont absents (T10). (Décidé par délégation du PO)
  Syndic élu par une décision « sans quorum » ou « adoptée selon le PV » : une administratrice prépare le titre, une autre le confirme, chacune
  après avertissement (T10 ; PO, 2026-12-27). Même route, même case. Titre de syndic seulement. Préparer n'ouvre aucune lecture de plus.
- **Délégué, « confié » et « décision »** : la délégation donne des pouvoirs. Encoder, valider, payer ou appeler
  donne aussi la lecture des comptes : statuts, lots, règles, contrats, charges, appels, exercices, pièces des
  comptes et preuve (T5). Lire les assemblées ou le dossier se confie à part.
- **Mettre fin à un titre de syndic avant son terme**, quel que soit le motif : une administratrice prépare et une autre confirme, par la clôture de son titre.
  Chacune lit l'avertissement, s'il y en a un. D'ici là, il garde tous ses pouvoirs. Qui confirme lit le motif, le jour dit et la sorte de pièce ; de pièce, elle n'ouvre
  que le PV signé, la lettre de démission ou l'acte de décès (S1). Ces deux dernières, jusqu'à la première confirmation, avec une trace de chaque lecture.
  (Décidé par le PO le 2026-12-28 ; les précisions, par délégation du PO) Un syndic nommé par un juge ne se révoque que par un juge (T10, M8).
- **Clore un titre** : le syndic ne retire que ses propres délégations. Tout titre qui n'est pas celui d'un syndic se clôt en un geste. (T10)
- **Inscrire les preuves du syndic** : déclaration à la BCE, assurance, agréation (M12, M19, M20).
- **Second facteur** : exigé de l'administratrice, du syndic, et de tout titre qui valide, paie ou appelle. Sans
  lui, la case « oui », « décision » ou « confié » ne suffit pas (FR-003).
- **Préparer une délégation** : le syndic prépare. Rien ne s'ouvre avant la confirmation de
  l'administratrice (T10). La réponse est la même, que la personne soit déjà inscrite ou non.

### Statuts et lots

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lire l'acte de base | `GET /acps/{acp}/actes-de-base` | oui | oui | oui | oui | oui | confié | oui | oui |
| Préparer un acte de base | `POST /acps/{acp}/actes-de-base` | non | non | non | non | non | non | oui | non |
| Corriger un brouillon | `PUT /acps/{acp}/actes-de-base/{acte}` | non | non | non | non | non | non | oui | non |
| Figer l'acte de base | `POST /acps/{acp}/actes-de-base/{acte}/validation` | non | non | non | non | non | non | oui | non |
| Lire les lots | `GET /acps/{acp}/lots` | partiel | oui | oui | oui | oui | confié | oui | oui |
| Inscrire les titulaires d'un lot | `POST /acps/{acp}/lots/{lot}/detentions` | non | non | non | non | non | non | oui | non |
| Inscrire le mandataire d'un lot | `POST /acps/{acp}/lots/{lot}/mandataire` | non | non | non | non | non | non | oui | non |
| Lire les règles propres | `GET /acps/{acp}/regles` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire les règles propres | `POST /acps/{acp}/regles` | non | non | non | oui | non | non | non | non |
| Demander la liste des participants | `POST /acps/{acp}/participants/demandes` | oui | non | non | oui | non | non | non | non |
| Inscrire la situation de départ | `POST /acps/{acp}/reprise` | non | non | non | oui | non | non | non | non |

Lire les lots : un copropriétaire voit les lots et leurs quotités. Pour les noms des autres, il demande
la liste des participants, et sa demande est inscrite (FR-015). L'administratrice y lit la vente à
confirmer. Avec cette vente, elle confirme l'acte et le nouveau titulaire (C8). Elle seule y lit l'adresse et le
courriel des acquéreurs à inscrire, jusqu'à sa confirmation ou au remplacement du constat, quatre-vingt-dix jours au
plus (S1). Le syndic et elle, et personne d'autre, y lisent :

- `constat`, l'identifiant du dernier constat. Elle le renvoie pour confirmer ;
- `procuration_a_verifier` : la procuration déclarée ne correspond pas à celles inscrites. Elle ne voit ni l'assemblée, ni
  la procuration. Elle demande au syndic, et peut confirmer (C13).

Inscrire les titulaires d'un lot : sans constat, elle n'inscrit que les premiers titulaires d'un lot. Dès que le lot en a,
tout changement passe par un constat du syndic : vente, autre transfert, ou correction des premiers titulaires (C8). Elle
confirme le dernier constat, celui qu'elle a lu. Remplacé entre temps, daté d'avant une reprise corrigée depuis, ou envoyé sans
reprise inscrite, rien n'est confirmé. Une correction, elle, se confirme avant la reprise. Elle en lit la pièce, les bons
titulaires et le jour de la première inscription, jusqu'à sa confirmation, jamais le motif. Le produit calcule ce jour, elle
ne le retape pas (C8).

Confirmer la correction d'une vente confirmée : elle lit les personnes, la pièce, les dates inscrites et les bonnes, et si une
procuration change, par oui ou non. Ni montant, ni motif, ni aperçu du calcul, ni avertissement montré au syndic. Cette lecture
finit à la confirmation (C8, S1). (Décidé par délégation du PO)

- **Qui a inscrit un constat ne le confirme pas**, même remplacé ou « sans suite », quels que soient ses titres au moment de
  confirmer. Une autre administratrice confirme, ajoutée au besoin par la commande du serveur (C8, S5).
- **Elle confirme les personnes du constat**, ni plus, ni moins. Une fiche rattachée à un nom sans fiche porte ce nom (C8).
- **Lot ajouté à l'acte de base**, neuf ou né d'une correction : avant le premier titre de syndic, elle en inscrit les
  titulaires. Pour une correction, tous sont
  prévenus. Après, il garde ceux de son lot d'origine, ou passe par un constat (B2).
- **Titulaires oubliés**, sur un lot qui n'en a jamais eu et était dans l'acte avant ce titre : elle les inscrit, et tous sont
  prévenus.
- **Le courriel de la fiche** est celui du constat, ou aucun (C8).

**Une autre personne administratrice** agit, sans droit de plus pour personne, quand :

| Geste | Qui ne le fait pas | Règle |
|---|---|---|
| Inscrire ou confirmer un titre | qui a tenu la séance, déposé son PV ou la requête, ou préparé le titre ou la délégation. Exceptions : un jugement, toujours ; un PV d'avant l'inscription de l'ACP et le ROI, jusqu'au premier titre de syndic | T10 |
| Confirmer la fin d'un titre de syndic avant son terme, quel que soit le motif | qui l'a préparée, a tenu la séance, déposé le PV ou la requête ; le syndic en place, la personne élue à sa place, et le représentant de chacun. S'il est administrateur, le syndic en place peut la préparer | T10 |
| Donner l'accord à un jugement inscrit par un syndic partie au procès | ce syndic ; une partie adverse de ce litige ; un cotitulaire d'un lot de la personne que le litige cite ; qui n'a pas ouvert la pièce | C15 |
| Figer un acte de base, après le premier titre de syndic | qui a écrit ou corrigé son brouillon | B2 |
| Confirmer un titulaire | qui a inscrit un constat du dossier | C8 |
| Inscrire le mandataire d'un lot | la personne à inscrire | B3, S3 |
| Inscrire ou confirmer un titre ; inscrire un lot dès sa première inscription, une vente, une correction | la personne concernée ; pour un titre de société, aussi celle qu'il nomme représentante | S3, T8 |
| Changer le courriel ou l'adresse d'une administratrice | toute administratrice ; la commande du serveur le fait | A5, S5 |

La case « oui » de la matrice ne suffit pas : le serveur relit qui a agi, sous le verrou de l'ACP.

Inscrire les règles propres : le syndic y inscrit aussi les deux comptes de l'ACP. Un nouveau compte sert sept
jours après son inscription, le premier tout de suite. Tous sont prévenus aussitôt (C1).

Inscrire la situation de départ : le syndic en fonction. Avec un mandat déjà échu, l'ACP nomme d'abord un syndic (M2). Sans elle, aucun transfert ne se confirme et aucun exercice ne se
clôt : elle s'inscrit, même à zéro. Elle ne se corrige plus dès qu'un exercice est clos ou qu'un transfert est confirmé. Une
correction des premiers titulaires ne la fige pas (C8).

### Assemblée

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les assemblées | `GET /acps/{acp}/assemblees` | oui | oui | oui | oui | non | confié | non | oui |
| Lire une assemblée | `GET /acps/{acp}/assemblees/{assemblee}` | oui | oui | oui | oui | non | confié | non | oui |
| Préparer une assemblée | `POST /acps/{acp}/assemblees` | partiel | partiel | non | oui | non | non | non | non |
| Ajouter un point | `POST /acps/{acp}/assemblees/{assemblee}/points` | partiel | partiel | non | oui | non | non | non | non |
| Proposer un point | `POST /acps/{acp}/propositions` | oui | oui | non | non | non | non | non | non |
| Exiger une assemblée | `POST /acps/{acp}/requetes` | oui | non | non | non | non | non | non | non |
| Accepter le courriel | `PUT /acps/{acp}/accord-courriel` | soi | non | non | non | non | non | non | non |
| Convoquer | `POST /acps/{acp}/assemblees/{assemblee}/convocation` | partiel | partiel | non | oui | non | non | non | non |
| Ouvrir la séance | `POST /acps/{acp}/assemblees/{assemblee}/ouverture` | partiel | partiel | non | oui | non | non | non | non |
| Noter une arrivée, un départ, une correction | `POST /acps/{acp}/assemblees/{assemblee}/presences` | partiel | partiel | non | oui | non | non | non | non |
| Noter les votes | `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote` | partiel | partiel | non | oui | non | non | non | non |
| Rédiger le PV | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal` | partiel | partiel | non | oui | non | non | non | non |
| Déposer le PV signé | `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature` | partiel | partiel | non | oui | non | non | non | non |
| Lire le registre des décisions | `GET /acps/{acp}/decisions` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire un jugement | `POST /acps/{acp}/jugements` | non | non | non | oui | non | non | oui | non |
| Lire les litiges | `GET /acps/{acp}/litiges` | partiel | oui | oui | oui | non | non | non | oui |
| Inscrire un litige, ou sa fin sans jugement | `POST /acps/{acp}/litiges` | non | non | non | oui | non | non | non | non |

- **Partiel, pour préparer, convoquer et tenir la séance** : sans syndic, le conseil, à défaut le
  président de la dernière assemblée, à défaut un cinquième des quotités. La personne qui a convoqué
  tient cette séance, et elle seule (M7, M21). Un syndic qui arrive après l'envoi ne la reprend pas : son « oui » ne vaut pas
  pour cette séance. (Décidé par délégation du PO) Une seule exception, le dépôt du PV signé, ci-dessous. Avec un syndic, un signataire d'une requête restée
  trente jours sans suite peut convoquer (G3).
- **Déposer le PV signé à la place de qui a convoqué** : sans syndic au moment de convoquer, la personne qui a convoqué dépose le PV. Si
  elle ne le peut plus, le syndic en fonction le dépose, après avertissement. (Décidé par le PO le 2026-12-28) Ni un délégué, ni un syndic échu, ni
  l'administratrice. Ce dépôt n'ouvre aucune lecture : ni vote noté, ni observation, ni trace de correction. Tous sont prévenus (M21). (Décidé par
  délégation du PO)
- **Partiel, pour ajouter un point** : la même personne, et elle seule. Sans syndic, un seul point : nommer
  un syndic (M7). Après une requête sans suite, les points de la requête, et eux seuls (G3).
- **Proposer un point** : un copropriétaire, ou un membre du conseil au nom du conseil. Seul un
  copropriétaire signe et dépose une requête (G23).
- **Accepter le courriel** : la même route sert à refuser ou à retirer son accord, sans pièce. L'accord, lui, garde sa preuve
  écrite (G2).
- **Exiger une assemblée** : pour nommer les cosignataires, la personne demande la liste des participants (B9). Aucune autre
  recherche ne lui est ouverte (G3).
- **Lire les noms des personnes à convoquer** : sans syndic, la personne qui convoque les lit, pour cette seule assemblée et
  jusqu'au PV transmis. Si la séance ne s'ouvre pas, au plus tard trente jours après le jour prévu (M21).
- **Lire l'adresse pour un recommandé** : sans syndic, la personne qui convoque au nom du conseil, ou qui présidait la
  dernière assemblée, lit l'adresse postale des seules personnes à qui poster un recommandé pour cette assemblée. Une fois la
  convocation envoyée, et jusqu'à ce que l'assemblée soit tenue ou qu'un syndic soit en fonction, au plus tard à la
  fin du jour prévu de l'assemblée. Chaque lecture
  laisse une trace, que la personne concernée voit (M21). Qui convoque au titre du cinquième des quotités, ou après une
  requête, passe par la liste des participants (B9).
- **Lire en tenant la séance** : la personne qui la tient, au moment où elle lit, voit seule les observations des occupants, le résultat avec les voix
  sans droit et la trace d'avertissement qui en dépend, jusqu'au PV transmis. Ensuite personne, même en dépannage, et rien ne le dit (G11, G21).
- **Relire les votes** : la personne qui tient la séance relit les votes qu'elle a notés, jusqu'au PV
  transmis. Ensuite, chacun lit ce que dit le PV : qui a voté contre ou s'est abstenu. Chaque copropriétaire relit
  aussi son propre vote, même donné par son mandataire. Personne d'autre ne lit qui a voté pour, pas même en
  dépannage (G12, G17). Ces lectures finissent quand les votes notés s'effacent, en général cinq mois après l'assemblée. La trace
  des corrections s'efface en même temps (Décidé par le PO le 2026-12-28, D11). Le PV et les résultats restent.
- **Savoir à qui remettre le PV sur papier** : le syndic et le conseil voient le nom et le lot, sans adresse. Sans syndic, la
  personne qui a convoqué aussi, jusqu'au PV transmis, avec la même borne que les noms (S4, M21).
- **Inscrire un jugement** : le syndic, ou l'administratrice. Elle désigne la décision par sa date et son
  rang, ou le litige par son numéro de rôle, sans lire ni l'un ni l'autre (A7). La réponse ne dit pas si le litige avait déjà une fin sans jugement (C15).
  Elle ne corrige qu'un jugement qu'elle a inscrit.
- **Donner l'accord à un jugement** : inscrit par un syndic partie adverse de ce litige, il n'a d'effet qu'après l'accord d'une autre
  administratrice, qui le lit d'abord. (Décidé par le PO le 2026-12-28) Elle lit la pièce de ce jugement et ce qui est inscrit : rôle, jour, texte,
  qui a demandé, issue, décision visée et effet. Rien d'autre du litige. Cette lecture finit à la première confirmation, et chacune laisse une
  trace. D'ici là, les lecteurs du litige lisent seulement qu'un jugement attend (C15). (Décidé par délégation du PO) Aucun point d'API ne porte encore cet accord.
- **Inscrire un litige** : qui l'inscrit peut aussi le corriger, par un second qui le remplace, et inscrire un recours (C15). Il y cite les charges du procès, ou
  en retire (C14). Même route, même case. Remplacer un litige demande un code récent, l'inscrire n'en demande pas (A5).
  **Syndic partie adverse**, cité ou représentant d'une société citée : il inscrit le litige, un recours, une fin et un jugement, sans citer de charge. Son jugement
  attend l'accord ci-dessus. Il ne remplace
  pas ce litige, et une charge qu'il encode ne le cite pas. Un autre syndic en fonction fait ces gestes (C15).
  **Citer un litige en encodant une charge** : seulement sous un titre qui lit les litiges. Un délégué et le comptable externe reçoivent la réponse d'un litige inconnu (C14).
- **Partiel, pour les litiges** : tous savent qu'un litige existe. La correspondance avec l'avocat reste cachée à la partie
  adverse, même membre du conseil, et sous tout autre titre. L'écran le dit à tous par une même phrase. La partie adverse lit la fin du litige et son jour, mais
  ni pièce, ni marque « sans pièce », ni trace d'avertissement : la réponse ne dit pas qu'une pièce existe ou manque (C15).
  Une pièce déjà commune reste ouverte à tous, sans son lien avec le litige. Le lien d'une charge et d'un litige lui est caché aussi, dans les deux sens. Le droit se juge au moment de la lecture, à toute date demandée.
- Voter n'est pas une action de l'écran en 0.1.0. Le vote se donne en séance, et la personne qui la
  tient le note.

### Comptes

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Proposer un budget | `POST /acps/{acp}/budgets` | non | non | non | oui | non | non | non | non |
| Lire les contrats | `GET /acps/{acp}/contrats` | oui | oui | oui | oui | oui | confié | non | oui |
| Inscrire un contrat | `POST /acps/{acp}/contrats` | non | non | non | oui | non | non | non | non |
| Évaluer un contrat | `POST /acps/{acp}/contrats/{contrat}/evaluations` | non | non | non | oui | non | non | non | non |
| Lire les charges | `GET /acps/{acp}/charges` | partiel | oui | oui | oui | oui | confié | non | oui |
| Encoder une charge | `POST /acps/{acp}/charges` | non | non | non | oui | oui | confié | non | non |
| Valider une charge | `POST /acps/{acp}/charges/{charge}/validation` | non | non | non | oui | décision | décision | non | non |
| Annuler une charge | `POST /acps/{acp}/charges/{charge}/annulation` | non | non | non | oui | partiel | partiel | non | non |
| Constater un paiement | `POST /acps/{acp}/charges/{charge}/paiement` | non | non | non | oui | décision | décision | non | non |
| Lire les appels | `GET /acps/{acp}/appels` | soi | oui | oui | oui | oui | confié | non | oui |
| Appeler les fonds | `POST /acps/{acp}/appels` | non | non | non | oui | décision | décision | non | non |
| Encoder un paiement reçu | `POST /acps/{acp}/encaissements` | non | non | non | oui | oui | confié | non | non |
| Corriger un paiement reçu | `POST /acps/{acp}/encaissements/{encaissement}/annulation` | non | non | non | oui | oui | confié | non | non |
| Comprendre sa part | `GET /acps/{acp}/ma-part` | soi | non | non | non | non | non | non | non |
| Lire budgets et comptes | `GET /acps/{acp}/exercices/{exercice}` | partiel | oui | oui | oui | oui | confié | non | oui |
| Déposer un rapport de contrôle | `POST /acps/{acp}/exercices/{exercice}/rapports` | non | oui | oui | non | non | non | non | non |
| Clore un exercice approuvé | `POST /acps/{acp}/exercices/{exercice}/cloture` | non | non | non | oui | non | non | non | non |

- **Partiel, en lecture** : un copropriétaire lit les charges et les totaux, jamais ce que doit un autre. Parmi ces totaux :
  le roulement permanent, les frais extraordinaires, appelés, dépensés et restants, et un seul montant dû par les lots, avoirs
  déduits (C8, C16, C19).
- **Soi, pour les appels et sa part** : ce qui concerne ses lots. Quand un lot a plusieurs titulaires, en indivision
  comme en usufruit, chacun lit les appels, les paiements et l'écart de clôture de ce lot, même au nom d'un autre
  (C5, C19). Rien d'autre de l'autre personne : ni ses autres lots, ni ses coordonnées, ni son compte bancaire.
- **Après une vente**, vendeur et acheteur ne lisent rien l'un de l'autre, même pour un appel passé de l'un à l'autre
  (C8). Chacun lit l'appel qui est à son nom. Tous deux lisent les mêmes dates et les mêmes procurations, celles que le
  calcul a retenues, chacun dans son décompte (C13). Aucun montant de l'autre.
- **Annuler une charge** : le comptable externe et le délégué annulent le brouillon qu'ils ont eux-mêmes encodé
  (A2). Une charge validée demande en plus une décision de l'assemblée, comme pour valider (T4 bis).
- **Constater un paiement** : vaut aussi pour une dette inscrite à la reprise, avec les mêmes droits. Aucune charge
  n'est créée (C19).
- **Appeler les fonds** : vaut aussi pour renvoyer un appel non soldé sur le nouveau compte de l'ACP (C3).
- **Clore un exercice** : les exercices se closent dans l'ordre. La clôture attend toute vente à confirmer dont l'acte ou la
  jouissance tombe au plus tard ce jour-là, et toute correction des premiers titulaires à confirmer. Elle demande une reprise
  inscrite (C8, C20). La correction d'une vente confirmée la retient aussi, tant qu'elle attend sa confirmation (C8).
- **Écriture corrective** : personne ne la saisit. Elle naît d'une confirmation. Pour une vente ou des titulaires, le syndic constate
  et l'administratrice confirme. Pour des quotités, une administratrice écrit l'acte corrigé, une autre le valide. L'administratrice
  lit la pièce, les personnes et les dates, jamais les montants. Chaque personne lit sa ligne, jamais celle d'une autre (C8, C19, S1).
- **Encoder un paiement reçu** : la part d'un copropriétaire, avec son lot ; ou l'argent reçu pour autre chose, d'un
  copropriétaire ou d'un tiers, sans lot, avec le payeur et la nature (C16). C'est aussi le cas d'un fournisseur qui rend l'argent
  d'une charge d'avant la reprise. Un virement entre les deux comptes de
  l'ACP demande le pouvoir de payer.
- **Rembourser un avoir** : même point d'API, mais il demande le pouvoir de payer et une pièce. Impossible sans syndic en
  fonction, mandat échu compris (M2, M7). Vers un autre compte que celui d'où l'argent est venu, il faut une
  demande confirmée. Le conseil voit alors « autre compte » et le lot. La personne remboursée est prévenue à chaque fois (C19).
- **Pièce de nature « remboursement »** : la lisent qui peut rembourser un avoir et, une fois l'avoir rendu, la personne remboursée,
  tant qu'elle a un titre. Le conseil, le commissaire, le comptable externe, un délégué sans le pouvoir de payer et un dépannage
  lisent le montant, la date, le libellé et qu'elle existe, quel que soit le compte (C19, T9). À sa place, tous lisent le même texte : « Cette pièce est
  privée. Votre titre ne l'ouvre pas. » Il en va de même pour la pièce privée d'une charge. Le lien direct répond comme pour une pièce inconnue (C15).
- **Comprendre sa part** : l'ancien copropriétaire garde cette seule lecture, avec son titre clos. Son décompte
  s'arrête au jour de l'acte. Il y voit ensuite ses propres paiements et remboursements, rien du nouveau titulaire,
  et les pièces citées ne s'ouvrent plus (C8).
- **Personne remplacée par une correction des premiers titulaires** : elle n'a pas cette lecture. Sans autre titre, elle n'a plus
  accès à l'ACP. « Toutes mes données » lui rend ses paiements et son avoir, et rien d'autre (C8).
- **Budget et contrat** : une décision prise avant l'inscription de l'ACP est admise avec son PV, et annoncée
  à tous. Elle ne donne aucun pouvoir (A8).

### Dossier

| Action | Point d'API | Copro. | Conseil | Commiss. | Syndic | Compt. ext. | Délégué | Admin. | Dépannage |
|---|---|---|---|---|---|---|---|---|---|
| Lister les pièces | `GET /acps/{acp}/pieces` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Lire une pièce | `GET /acps/{acp}/pieces/{piece}` | partiel | oui | oui | oui | partiel | confié | partiel | oui |
| Déposer une pièce | `POST /acps/{acp}/pieces` | partiel | partiel | partiel | oui | partiel | confié | partiel | non |
| Vérifier la preuve | `GET /acps/{acp}/preuve` | oui | oui | oui | oui | oui | confié | non | oui |
| Lire les annonces | `GET /acps/{acp}/annonces` | oui | oui | oui | oui | oui | confié | non | oui |
| Lire une passation | `GET /acps/{acp}/passations/{passation}` | partiel | oui | oui | oui | non | non | non | oui |
| Remettre le dossier | `POST /acps/{acp}/passations/{passation}/remise` | non | non | non | partiel | non | non | non | non |
| Ouvrir une vente | `POST /acps/{acp}/ventes` | non | non | non | oui | non | non | non | non |
| Lire une vente | `GET /acps/{acp}/ventes/{vente}` | soi | oui | oui | oui | non | non | non | oui |
| Créer le lien du notaire | `POST /acps/{acp}/ventes/{vente}/lien` | non | non | non | oui | non | non | non | non |
| Retirer le lien du notaire | `DELETE /acps/{acp}/ventes/{vente}/lien` | non | non | non | oui | non | non | non | non |
| Constater le transfert | `POST /acps/{acp}/ventes/{vente}/transfert` | non | non | non | oui | non | non | non | non |

- **Pièces en lecture** : le copropriétaire lit les pièces communes ; le comptable externe, celles des
  comptes (T9), facture d'un procès comprise, sauf celles de nature « remboursement ». Partie adverse, il suit la règle de celle-ci (C15). Il ne lit ni le litige,
  ni son lien avec une charge, et ne peut pas en citer un. L'administratrice lit celles qu'elle a déposées, et la seule pièce à confirmer : le PV signé
  qui nomme la personne, l'acte de vente, la lettre de démission, l'acte de décès, ou un jugement qui attend son accord. Une fois la confirmation donnée, elle ne la lit plus. La pièce d'un
  constat remplacé se ferme dès le remplacement. Elle ne lit jamais le document d'une délégation (S1).
- **Pièce d'un acte de base à valider** : l'administratrice appelée à le valider la lit si, à la fois, elle a été déposée par
  une administratrice pour fonder un acte de base, la lectrice n'a ni envoyé ni corrigé ce brouillon, et l'acte attend encore
  sa validation. Chaque lecture laisse une trace. La pièce du jugement ou de la décision qui fonde l'acte reste fermée (S1, B2).
- **Lettre de démission et acte de décès d'un syndic** : toujours privés. Les lisent seulement la personne qui les a déposés ; la personne syndic,
  sa propre lettre ; l'administratrice qui peut confirmer la fin, jusqu'à la confirmation (Décidé par le PO le 2026-12-28) ; le syndic suivant,
  dès qu'il est en fonction (M5) ; qui reçoit le dossier sans successeur (M6). Les deux premières, tant qu'un titre ou la lecture de 90 jours leur ouvre
  l'ACP. Fermés à tous les autres, conseil et dépannage compris : ils lisent « Cette pièce est privée. Votre titre ne l'ouvre pas. » (T10, S1)
- **Pièces en dépôt** : un copropriétaire dépose son accord au courriel (G2) et sa requête signée (G3) ; le
  conseil et le commissaire, leur rapport ; le comptable externe, une facture ; l'administratrice, ce qui
  fonde un titre, un acte de base ou une détention, un jugement (A7), les preuves du syndic (M20). La personne
  qui tient une séance dépose les procurations et le PV de cette séance (G19). Le syndic dépose ce PV à la place de qui a convoqué sans
  syndic et ne le peut plus (M21).
- **Annonces à poster** : le syndic et le conseil voient le nom et le lot de chaque personne à prévenir sur papier, ou son nom
  seul si elle n'a pas de lot. Ni adresse, ni courriel, ni téléphone, ni la raison du papier (S4). Pour la convocation et le
  PV d'une assemblée sans syndic, la personne qui a convoqué la voit aussi, jusqu'au PV transmis (M21). Pour les autres, cette
  liste est absente. Une annonce à une seule personne n'est montrée qu'à elle, et au syndic et au conseil, qui la postent.
  L'administratrice ne lit pas les annonces d'une ACP. Elle reçoit seulement celle qui naît de son geste sur une fiche, dans
  la réponse à ce geste : pour un courriel, si nul autre ne peut la voir ; pour une adresse, toujours.
- **Lire une vente** : le nom des acquéreurs, jamais leur adresse ni leur courriel, pas même pour le syndic qui les a
  envoyés (S1). Il en va de même des personnes citées dans les points d'une requête. Les constats remplacés
  (`constats_remplaces`) ne se lisent que par le syndic : tout autre lecteur du dossier ne voit que le dernier (C8).
- **Constater le transfert** : le syndic. Avant la confirmation, un nouveau constat remplace le précédent. Après, seule
  la correction d'une vente confirmée passe : le syndic la constate, avec la pièce et un motif, et l'administratrice la confirme (C8). La réponse lui dit, assemblée par assemblée, quelle procuration est à vérifier (C13). Il peut aussi dire son constat
  « sans suite », avec un motif que lui seul relit. Un syndic échu ne constate pas (M2). Après la confirmation, le syndic voit
  la fiche retenue, pas avant.
- **Corriger les premiers titulaires** : la même route, le syndic seul, avec la pièce et un motif que lui seul relit. L'administratrice
  confirme. Refusé dès qu'un exercice est clos ou qu'un transfert de ce lot est confirmé, sauf pour un lot sans titulaire né d'une
  correction de l'acte de base (B2, C8).
- **Pièce retirée** : aucun rôle ne retire une pièce. Chacun la voit dans la liste s'il pouvait la lire, avec son empreinte et ses
  dates. Personne ne l'ouvre plus (A1, S5).
- **Avertissement** : il vient après la vérification du titre, n'ouvre aucun droit, et ne dit rien que ce titre ne lit déjà. Sa trace et les mentions
  se lisent avec l'acte, par qui le lit déjà, et par personne d'autre. L'administratrice qui valide des quotités corrigées apprend
  qu'une écriture suivra, sans année, ni réserve, ni montant : son titre n'ouvre pas les comptes. (Décidé par délégation du PO)
- **Preuve rompue** : qui lit la preuve voit le rang et la date de la première entrée touchée, les mêmes pour tous : ni type, ni nom.
  L'administratrice ne lit pas la preuve (A1).
- **Passation après un décès ou une dissolution** : personne ne remet, et rien n'est en retard. Qui reçoit le dossier le lit (M3, M6).
- **Passation** : le syndic sortant remet, que son mandat soit échu, révoqué ou terminé par une démission, ou qu'il ait quitté la représentation de la société (M3, T8). Il lit le dossier,
  pièces et noms compris, jusqu'au quatre-vingt-dixième jour après son dernier jour (PO, 2026-12-27). Ensuite, et jusqu'à la
  remise, il ne lit que la sorte de chaque élément qui manque et la date limite passée. Il peut toujours expliquer, puis déclarer
  la remise, qui ferme la lecture du dossier. Incomplète, elle laisse lire la sorte de ce qui manque encore, qu'il peut expliquer
  jusqu'à la remise complète. Une explication donnée ne se remplace pas. (Détail décidé par délégation du PO) Sans successeur, la personne qui présidait la dernière assemblée reçoit et lit.
  Elle lit aussi la liste des participants, noms, lots et parts, sans coordonnées, de la passation jusqu'à ce qu'un syndic
  soit en fonction (M6).

### Qui poste une annonce

Une annonce part sur papier quand la personne n'a pas de courriel, ou quand il est à confirmer (S4). Cette table est la
seule à dire qui la poste ; les autres documents y renvoient, et le gate la relit.

| Annonce | Qui la poste | À quelle adresse |
|---|---|---|
| `adresse_modifiee` | l'administratrice | l'ancienne et la nouvelle |
| `acces_ferme` | l'exploitant | l'adresse vérifiée |
| `courriel_modifie` | le syndic et le conseil ; l'administratrice, si nul autre ne peut la voir | non montrée au syndic ni au conseil |
| les autres | le syndic et le conseil | non montrée |

`acces_ferme` : il s'agit de l'avis à la personne. Le syndic et le conseil voient les deux premières annonces, sans adresse.

## Hors d'une ACP

| Action | Point d'API | Qui |
|---|---|---|
| Activer son compte | `POST /activation` | toute personne qui a un lien |
| Se connecter | `POST /session` | toute personne inscrite |
| Se déconnecter | `DELETE /session` | soi |
| Activer le second facteur | `POST /moi/second-facteur` | soi |
| Lire ses ACP et ses titres | `GET /moi` | soi |
| Lire ses échéances | `GET /moi/echeances` | soi, comme syndic |
| Lire ses données | `GET /moi/donnees` | soi |
| Corriger ses coordonnées | `PUT /moi/coordonnees` | soi |
| Demander l'effacement | `POST /moi/effacement` | soi, sans titre en cours |
| Lister les ACP | `GET /acps` | soi, ses ACP ; l'administratrice, celles du registre |
| Inscrire une ACP | `POST /acps` | l'administratrice |
| Chercher une personne | `GET /personnes` | l'administratrice |
| Inscrire une personne ; ajouter, remplacer ou retirer son courriel, ou corriger son adresse, tant que son compte n'est pas ouvert | `POST /personnes` | l'administratrice |
| Ouvrir un dépannage | `POST /depannages` | l'administratrice |
| Fermer un dépannage | `POST /depannages/{depannage}/fin` | l'administratrice |
| Lire un dossier de vente par lien | `GET /liens/{jeton}` | le porteur du lien |

**Courriel ou adresse d'une fiche** : ces gestes demandent un motif et un code de moins de quinze minutes. Un geste change une
seule chose. Une fois le compte ouvert, la personne seule change son courriel et son adresse, par `PUT /moi/coordonnees` (A5).

**Code de moins de quinze minutes** : le titre ne suffit pas pour un geste sensible. La liste et ses quinze routes sont dans
[sécurité, § 5](securite.md#5-ce-que-chaque-test-doit-voir).

**Demander l'effacement** : avec un code récent. Réussi, il ferme aussitôt toutes les sessions de la personne ; ses liens, ses
codes et son second facteur ne servent plus. Refusé, il ne ferme rien. Réussi, la réponse dit ce qui reste, et pourquoi (A5).
Représenter une société dans un titre le retient comme un titre en cours (T8).
Être le mandataire désigné d'un lot (B3) le retient aussi, même sans titre en cours. (Décidé par délégation du PO, à confirmer par
un juriste) Un mandat de syndic échu, révoqué ou terminé par une démission n'est plus un titre en cours, mais l'effacement attend la
remise complète du dossier, même si un nouveau syndic est en fonction (A5, M3). (PO, 2026-12-27, à confirmer par l'ASBL avant toute donnée
réelle) La fin de la lecture, après 90 jours, ne le libère pas. (Décidé par délégation du PO) Il en va de même pour qui représentait une société et quitte cette
fonction. Après un décès ou une dissolution, aucune remise n'est attendue : elle ne le retient pas. (Décidé par délégation du PO, à confirmer par l'ASBL)

**Chercher une personne** : entre plusieurs personnes du même nom, l'administratrice, et elle seule, lit la commune de chacune.
Sans homonyme, la commune est absente. Ni rue, ni code postal, ni courriel, ni téléphone, ni date de naissance (A5). Un
courriel déjà pris est refusé à l'inscription, sans dire à qui il est. Une fiche effacée n'est jamais rendue, et aucun geste de cette
table ne la complète, ne la nomme ni ne lui donne un titre (A5). (Décidé par délégation du PO)

**Inscrire une personne dont le nom est déjà porté** : rien n'est inscrit d'abord. L'administratrice voit ce que rend la recherche,
et rien de plus, puis prend la fiche existante ou confirme une autre personne (A5). (Décidé par délégation du PO)

**Dossier de vente par lien** : un lien expiré, retiré ou inconnu donne la même réponse (FR-043).

**Hors de cette matrice** : créer la première administratrice et relancer cette création tant que son compte n'est pas
ouvert, ajouter une autre administratrice, retirer un second facteur perdu, fermer un accès, retirer le contenu d'une pièce
déposée à tort, corriger l'orthographe d'un nom, corriger l'adresse d'une
administratrice dont le compte n'est pas ouvert, rejouer le journal après une restauration. La fermeture de son accès met fin
à la qualité d'administratrice. Aucun rôle ne le peut dans KoproGo.
Seule la personne qui exploite le serveur le fait, par une commande (FR-050,
[ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#neuvième-amendement-du-2026-12-25)).

## Quand la situation change

| Situation | Ce qui reste permis |
|---|---|
| **Mandat à venir** | rien |
| **Syndic échu** | remettre le dossier, rien d'autre (M2, M3). S'il a un lot, il garde tous ses droits de copropriétaire (T3). L'ACP est sans syndic |
| **Syndic sortant**, échu, révoqué ou démissionnaire, jusqu'au jour 90 | lire le dossier, sans rien de postérieur à la fin de son mandat, dire pourquoi un élément manque, désigner une pièce déjà au dossier et qu'il peut lire, sans en déposer, déclarer la remise (M3, M6). S'il a un lot, il garde tous ses droits de copropriétaire (T3) |
| **Syndic sortant**, à partir du jour 91, sans remise déclarée | lire la seule liste de ce qui manque, sans pièce ni nom de pièce, expliquer, puis déclarer la remise (M3). S'il a un lot, il garde tous ses droits de copropriétaire (T3) |
| **Syndic sortant**, remise déclarée incomplète, à tout moment | lire la seule liste de ce qui manque encore, comme au jour 91, et l'expliquer, jusqu'à la remise complète (M3). S'il a un lot, il garde tous ses droits de copropriétaire (T3) |
| **Syndic sortant**, remise complète | plus rien à ce titre (M3). S'il a un lot, il garde tous ses droits de copropriétaire (T3) |
| **Syndic reconduit** | ses droits de syndic. Sa passation non remise se ferme, il n'a rien à déclarer (M3) |
| **ACP sans syndic** | lire, et nommer un syndic : c'est le seul point à l'ordre du jour. Aucun paiement (M7) |
| **Syndic provisoire**, **administrateur provisoire** | les seules missions de la décision ou du jugement (M4, M15) |
| **Copropriétaire qui a vendu son dernier lot** | lire son seul décompte, arrêté au jour de l'acte, et ses mouvements d'après (C8). Rien d'autre dans l'ACP |
| **Personne remplacée par une correction des premiers titulaires**, sans autre titre | lire ses paiements et son avoir, dans « toutes mes données » (C8). Rien dans l'ACP |
| **Nouveau compte de l'ACP**, moins de sept jours | l'ancien sert encore aux appels et aux virements (C1) |
| **Mandat du syndic terminé** | ses délégués perdent leur accès le même jour. Le comptable externe garde le sien (T4) |

## Ce que la matrice a fait corriger

Décidé par @gilmry le 2026-12-24.

1. **L'administratrice n'a pas de titre, et le contrat en exigeait un.** L'en-tête `Titre-Id` est
   facultatif là où une des deux dernières colonnes n'est pas « non ». Sans lui, elle seule passe (S6).
2. **La première ACP ne pouvait pas naître** : il fallait une pièce, qui demande une ACP. Le fichier
   est maintenant joint à l'inscription.
3. **Quatre droits n'étaient écrits nulle part.** Ils sont dans le modèle : déclaration à la BCE (M20),
   mandataire d'un lot (B3), lecture des contrats (C18), assemblées fermées au comptable externe (T9).

## Mise à jour du 2026-12-24

Les lignes sur le courriel ou l'adresse d'une fiche, le code récent, la commande du serveur, et celles apprises des écrans
(adresse d'un recommandé, liste sans successeur, commune, effacement, autre compte) sont du 2026-12-25.

| Changement | Origine |
|---|---|
| Un copropriétaire dépose son accord au courriel ; qui tient la séance dépose procurations et PV | PO, D2 |
| Qui convoque sans syndic, ou après une requête sans suite, écrit l'ordre du jour | PO, D3 |
| L'administratrice confirme le nouveau titulaire après une vente | PO, D4 |
| Le syndic échu ne garde que la remise du dossier. Cela remplace ce que D5 et D10 lui laissaient : la reprise, et l'urgent à encoder, valider et payer | PO, 2026-12-27, M2, M3 |
| L'effacement attend la remise du dossier par tout syndic sortant | PO, 2026-12-27, A5 |
| Tout syndic sortant lit le dossier 90 jours, et peut toujours déclarer la remise | PO, 2026-12-27, M3 |
| Au-delà, il ne lit que la liste de ce qui manque ; un syndic reconduit n'a rien à déclarer | délégation du PO, 2026-12-27, M3 |
| L'administratrice lit le jour de l'assemblée et qui l'a convoquée, avant d'inscrire un syndic | délégation du PO, 2026-12-27, T10 |
| Une administratrice prépare le titre d'un syndic élu « sans quorum » ou « selon le PV », une autre le confirme | PO, 2026-12-27, T10 |
| Elle lit les homonymes avant d'inscrire une personne | délégation du PO, 2026-12-27, A5 |
| Elle lit une vente corrigée sans aucun montant, jusqu'à sa confirmation | délégation du PO, 2026-12-27, C8, S1 |
| Une vente confirmée se corrige : le syndic constate, l'administratrice confirme | PO, 2026-12-27, pour l'écriture corrective ; délégation du PO pour le chemin, C8, C19 |
| Remplacer un litige demande un code récent | délégation du PO, 2026-12-28, A5 |
| Un syndic partie adverse d'un litige n'y cite aucune charge et ne le remplace pas | délégation du PO, 2026-12-28, C15 |
| Relire les votes notés, et son propre vote, finit quand ils s'effacent | délégation du PO, 2026-12-28, G17 |
| L'administratrice lit le PV signé qui nomme | PO, D7 |
| La partie adverse ne lit rien de l'avocat, même membre du conseil | PO, D9 |
| Une arrivée et une correction se notent comme un départ : route renommée | PO, D11 |
| La trace des corrections s'efface en même temps que les votes : D11 est précisée | PO, 2026-12-28, D11, G17 |
| L'administratrice qui peut confirmer lit la lettre de démission ou l'acte de décès | PO, 2026-12-28, T10, S1 |
| Un devis unique sans motif s'inscrit après avertissement, « motif non donné » : D14 est remplacée | PO, 2026-12-28, C12 |
| Le syndic en fonction dépose le PV signé à la place de qui a convoqué sans syndic | PO, 2026-12-28, M21 |
| Un jugement inscrit par un syndic partie au procès attend l'accord d'une administratrice, qui le lit | PO, 2026-12-28, C15 |
| L'administratrice inscrit un jugement | PO, D13 |
| L'administratrice confirme une délégation préparée par le syndic | PO, droit validé |
| Un copropriétaire signataire dépose la requête signée | PO, droit validé |
| L'administratrice lit l'acte de vente à confirmer | PO, droit validé |
| Le conseil propose un point en son nom | délégation du PO, G23 |
| Qui a encodé un brouillon peut l'annuler | délégation du PO, A2 |
| L'administratrice ne lit plus la pièce après sa confirmation | délégation du PO, S1 |
| Une décision antérieure fonde un budget ou un contrat, et ne donne aucun pouvoir | délégation du PO, A8 |
| Qui tient la séance relit les votes jusqu'au PV transmis | délégation du PO, G12 |
| Qui convoque sans syndic lit les noms des personnes à convoquer, sans adresse | délégation du PO, M21, **gardée** |
| L'ancien copropriétaire lit son décompte arrêté à la vente | délégation du PO, C8, **gardée** |
| Qui peut seulement encoder lit les comptes | délégation du PO, T5, **gardée** |
| Chacun relit son propre vote après le PV | délégation du PO, G12, **gardée** |
| Le conseil voit aussi les noms des personnes à prévenir sur papier | délégation du PO, S4, **gardée** |
| Un nouveau compte de l'ACP sert après sept jours | délégation du PO, C1 |
| L'argent reçu pour autre chose qu'une part s'encode sans lot | délégation du PO, C16 |
| Un avoir se rembourse avec le pouvoir de payer ; une dette de reprise se paie ; un appel se renvoie | délégation du PO, C3, C8, C19 |
| La partie adverse est écartée sous tout autre titre | délégation du PO, C15 |
| Les titres des autres copropriétaires ne se lisent pas dans la liste des titres | conséquence de B9 |
| Un virement entre les deux comptes de l'ACP demande le pouvoir de payer | conséquence de T4 bis |
| Tout copropriétaire lit le roulement permanent et les frais extraordinaires | délégation du PO, C8, C19, **gardée** |
| Chaque titulaire d'un lot lit les appels, les paiements et l'écart de ce lot | délégation du PO, C5, C19, **gardée** |
| L'administratrice seule lit l'adresse et le courriel d'un acquéreur à inscrire | délégation du PO, S1 |
| Vendeur et acheteur lisent les dates et les procurations retenues pour leur calcul | délégation du PO, C13, **gardée** |
| Le syndic et l'administratrice lisent qu'une procuration est à vérifier | délégation du PO, C13, **gardée** |
| L'administratrice lit le jour de l'assemblée qui bloque sa confirmation, et rien d'autre | délégation du PO, C8, C13, **gardée** |
| Le syndic remplace un constat avant la confirmation, et relit seul les anciens | délégation du PO, C8 |
| L'administratrice confirme un constat désigné, et ne lit plus la pièce d'un constat remplacé | délégation du PO, C8, S1 |
| Le syndic dit un constat sans suite, et relit seul le motif | délégation du PO, C8 |
| L'administratrice n'inscrit seule que les premiers titulaires d'un lot | délégation du PO, C8 |
| Qui a inscrit un constat ne le confirme pas ; une autre administratrice le fait | délégation du PO, C8 |
| L'administratrice confirme exactement les personnes du constat | délégation du PO, C8 |
| Le syndic voit la fiche retenue après la confirmation seulement | délégation du PO, C8 |
| Qui a préparé un titre ne le confirme pas ; une autre administratrice le fait | délégation du PO, T10, gardé par le PO |
| Après le premier titre de syndic, qui a écrit ou corrigé un acte de base ne le valide pas | délégation du PO, B2 |
| Une administratrice ne s'inscrit pas comme mandataire d'un lot ; chaque titulaire est prévenu | délégation du PO, B3, S3 |
| Le courriel et l'adresse d'une administratrice changent par la commande du serveur, tant que son compte n'est pas ouvert | délégation du PO, A5, S5 |
| Constater, clore un titre, figer un acte de base et inscrire un mandataire demandent un code récent | délégation du PO, A5 |
| Après le premier titre de syndic, un lot corrigé garde ses titulaires ou passe par un constat | délégation du PO, B2 |
| Tous sont prévenus des titulaires inscrits sans constat sur un lot né d'une correction ou oublié | délégation du PO, S4 |
| La commande du serveur corrige un nom sur pièce, orthographe seulement | délégation du PO, S5 |
| La clôture attend les ventes et les corrections à confirmer, et demande une reprise ; la reprise ne se corrige plus après une clôture ou un transfert confirmé | délégation du PO, C8, C20 |
| Le syndic constate une correction des premiers titulaires, et relit seul le motif ; l'administratrice la confirme | délégation du PO, C8 |
| L'administratrice lit d'une correction la pièce et les titulaires, pas le motif | délégation du PO, C8, **gardée** |
| La personne remplacée lit ses paiements et son avoir dans « toutes mes données » | délégation du PO, C8, **gardée** |
| L'argent d'un fournisseur, pour une charge d'avant la reprise, s'encode sans lot | délégation du PO, C16 |
| L'administratrice ajoute, remplace ou retire un courriel tant que le compte n'est pas ouvert | délégation du PO, A5 |
| L'administratrice voit si un courriel est à confirmer, sans le lire | délégation du PO, A5, **gardée** |
| L'administratrice lit l'annonce à poster née de son geste, si nul autre ne peut la voir | délégation du PO, S4, **gardée** |
| L'administratrice corrige l'adresse d'une fiche tant que le compte n'est pas ouvert, et poste elle-même l'annonce | délégation du PO, A5, S4 |
| Le syndic et le conseil voient qu'une adresse a changé, sans la lire | délégation du PO, S4, **gardée** |
| Inscrire un titre ou une détention demande un code récent, comme les confirmer | délégation du PO, A5 |
| La commande du serveur ferme un accès, et relance la création de la première administratrice | délégation du PO, S5, gardé par le PO |
| La commande du serveur retire le contenu d'une pièce, et corrige l'orthographe d'un nom | délégation du PO, A1, A5, S5, gardé par le PO |
| Les copropriétaires lisent qu'une pièce a été retirée, sans motif | délégation du PO, S5, **gardée** |
| La personne appelée à valider un acte de base lit sa pièce, le temps de l'attente | délégation du PO, S1, B2, **gardée** |
| Qui convoque sans syndic pour le conseil, ou en ayant présidé, lit l'adresse des seules personnes à qui poster un recommandé | délégation du PO, M7, M21, **gardée** |
| Sans successeur, la personne qui présidait lit les noms, les lots et les parts des participants | délégation du PO, M6, **gardée** |
| L'administratrice lit la commune entre personnes du même nom | délégation du PO, A5, **gardée** |
| Demander l'effacement de ses données demande un code récent, et ferme toutes les sessions | délégation du PO, A5 |
| Un avoir se rend au compte d'où l'argent est venu, ou à un autre sur demande confirmée | délégation du PO, C19, gardé par le PO |
| Une pièce de remboursement est fermée au conseil, au commissaire et au comptable externe, quel que soit le compte | délégation du PO, C19, T9 |
| La personne à qui un avoir est rendu en est prévenue à chaque fois | délégation du PO, C19, gardé par le PO |
| Refuser ou retirer son accord au courriel se fait sans pièce | délégation du PO, G2 |
| Un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin, par une administratrice | délégation du PO, B2 |
| La commande du serveur ajoute une autre administratrice ; fermer son accès met fin à cette qualité | délégation du PO, S3, S5 |
| Déclaration à la BCE, assurance et agréation sur une seule route, renommée | conséquence de M12, M19, M20 |

### Lectures gardées par le PO

Il y en a vingt, d'abord décidées par délégation. **Le PO les a gardées toutes les vingt le 2026-12-26.** Quatre restent à confirmer
par un juriste, et la table le dit. La dernière colonne dit ce qui changerait si le PO revenait sur une lecture.

| Lecture | Pourquoi | Si le PO dit non |
|---|---|---|
| Noms des personnes à convoquer, pour qui convoque sans syndic | sans eux, l'envoi ne se vérifie pas | la personne demande la liste des participants ; un membre du conseil sans lot ne le peut pas |
| Décompte de l'ancien copropriétaire | il peut encore devoir, ou recevoir | le syndic le lui remet hors de KoproGo |
| Comptes, pour qui peut seulement encoder | une facture ne s'encode pas à l'aveugle | le contrat et T5 changent |
| Son propre vote | un vote mal noté se voit à temps. À confirmer par le juriste | il ne se voit que sur le papier |
| Noms à prévenir sur papier, pour le conseil | un syndic peut oublier de poster | le syndic reste seul à le savoir |
| Roulement permanent et frais extraordinaires de l'ACP, pour tout copropriétaire | des totaux, sans lot ni personne : ils expliquent le roulement rendu à la vente et l'écart de clôture | il lit ces montants sans leur origine ; le contrat les réserve au syndic, au contrôle et aux comptes |
| Appels, paiements et écart d'un lot, pour chacun de ses titulaires | chacun peut devoir la somme ; sans eux, le solde du lot ne se recalcule pas. À confirmer par le juriste | seul le titulaire à qui l'appel s'adresse les lit ; les autres les demandent au syndic, et C5, C19 et le contrat changent |
| Dates et procurations retenues à une vente, pour le vendeur et l'acheteur | elles fondent leur calcul ; sans elles, aucun des deux ne le refait. Aucun montant de l'autre | le décompte ne montre que le résultat ; chacun demande les dates au syndic ; C13, FR-043 et le contrat changent |
| Procuration à vérifier, pour le syndic (l'assemblée) et l'administratrice (oui ou non) | une déclaration différente des procurations inscrites se voit avant la confirmation | l'administratrice confirme sans le savoir, et le syndic seul est averti ; ou personne, et la comparaison disparaît |
| Jour de l'assemblée qui bloque une confirmation, pour l'administratrice | elle sait quoi demander au syndic : un constat qui tient compte de cette assemblée. Ni son contenu, ni une procuration | le refus ne dit pas le jour, elle le demande au syndic ; C8, FR-043 et le contrat changent |
| Courriel à confirmer, oui ou non, pour l'administratrice | elle sait s'il se remplace encore, et qui n'a pas utilisé son lien. Le courriel n'est pas montré | elle l'apprend par un refus ; le contrat change |
| Annonce à poster née de son geste, pour l'administratrice : pour un courriel, si nul autre ne peut la voir ; pour une adresse, toujours | sans elle, la personne ne serait pas prévenue. Elle en connaît déjà le contenu | l'exploitant prévient la personne hors du produit ; S4, FR-046 et le contrat changent |
| Adresse corrigée, sans la lire, pour le syndic et le conseil | ils savent où en est la fiche de la personne. Aucune adresse n'est montrée | l'administratrice seule le sait ; S4, FR-046 et le contrat changent |
| Pièce et bons titulaires d'une correction, pour l'administratrice | elle confirme sur pièce, comme une vente. Le motif reste au syndic | elle confirme sans rien lire, ou une autre personne confirme ; C8, FR-013 et le contrat changent |
| Ses paiements et son avoir, pour la personne remplacée, dans « toutes mes données » | son argent est encore dans l'ACP, et elle n'y a plus de titre | le syndic les lui dit hors de KoproGo ; C8, FR-043 et le contrat changent |
| Pièce retirée et jour du retrait, pour les copropriétaires | un acte cite cette pièce : chacun sait pourquoi elle ne s'ouvre plus. Une pièce privée n'est nommée qu'à qui pouvait la lire. Le motif n'est pas montré | le syndic et le conseil seuls le savent ; S5, FR-046 et le contrat changent |
| Pièce d'un acte de base à valider, pour l'administratrice qui n'a ni envoyé ni corrigé le brouillon | elle compare l'acte et sa pièce avant de valider. Seulement une pièce déposée pour un acte de base, et le temps de l'attente. Chaque lecture laisse une trace | elle valide sans lire la pièce, ou se la fait montrer hors de KoproGo ; S1, FR-011 et le contrat changent |
| Adresse postale des seules personnes à qui poster un recommandé, pour qui convoque sans syndic au nom du conseil ou en ayant présidé la dernière assemblée | sans adresse, la lettre ne part pas, et un membre du conseil sans lot ne peut pas demander la liste. Après l'envoi seulement, avec une trace que la personne voit. À confirmer par le juriste | la personne demande la liste des participants, si elle a un lot ; M21, FR-008 et le contrat changent |
| Noms, lots et parts des participants, pour la personne qui présidait, sans successeur | elle reçoit le dossier et doit savoir qui compose l'ACP. Aucune coordonnée, et rien une fois un syndic en fonction. À confirmer par le juriste | elle ne lit que le reste du dossier ; M6, FR-042 et le contrat changent |
| Commune, pour l'administratrice, entre personnes du même nom | elle choisit la bonne fiche sans lire d'autre donnée | elle vérifie avec le syndic, sur la pièce, hors de l'écran ; A5, FR-002 et le contrat changent |

### Précisions de lectures, gardées par le PO

Il y en a cinq. Elles précisent une lecture que la personne a déjà, et ne comptent pas dans les vingt. D'abord décidées par
délégation, elles sont **gardées par le PO le 2026-12-26**.

| Précision | Qui la lit | Limite |
|---|---|---|
| Total dû par les lots, avoirs déduits (C16) | qui lit déjà les totaux de l'ACP | un seul montant ; ni combien de lots, ni lesquels, ni depuis quand |
| Lot, à côté du nom, dans la liste à poster (S4) | qui lit déjà cette liste | ni adresse, ni courriel, ni téléphone, ni la raison du papier |
| Rang et date de la première entrée touchée, si la preuve est rompue (A1) | qui lit déjà la preuve | ni le type, ni le nom de l'acte |
| Pièce de son propre remboursement, et la demande écrite qui l'accompagne (C19) | la personne remboursée, qui a un titre dans l'ACP | une fois l'avoir rendu ; jamais celle d'une autre personne |
| Jour de la première inscription, dans une correction des premiers titulaires (C8) | l'administratrice qui confirme, avec la pièce et les titulaires | jusqu'à sa confirmation ; jamais le motif |

### Droits décidés par le PO le 2026-12-28

Trois droits nouveaux. Ils ne comptent ni dans les vingt lectures, ni dans les cinq précisions. Les limites sont décidées par
délégation du PO.

| Droit | Qui | Limite |
|---|---|---|
| Lire la lettre de démission ou l'acte de décès qui fonde la fin d'un mandat de syndic (T10, S1) | l'administratrice qui peut confirmer cette fin | cette seule pièce ; jusqu'à la première confirmation ; une trace par lecture |
| Lire, puis accepter, un jugement inscrit par un syndic partie au procès (C15) | une administratrice, ni partie adverse, ni cotitulaire d'un lot de la personne citée | ce jugement et sa pièce, rien d'autre du litige ; lecture obligatoire avant l'accord ; une trace par lecture |
| Déposer le PV signé d'une assemblée convoquée sans syndic (M21) | le syndic en fonction, si qui a convoqué ne le peut plus | ce seul dépôt ; aucune lecture des votes, des observations, ni des corrections |

Les deux autres décisions n'ouvrent aucun droit : la trace des corrections s'efface avec les votes (G17), et un devis unique sans
motif s'inscrit après avertissement (C12).
