# KoproGo, modèle de domaine

- **Statut** : signé par @gilmry le 2026-12-24, puis précisé le même jour par quatorze
  décisions du PO (D1 à D14, dans [validation.md](../conception/validation.md)) et par
  trois droits (T10, G3, S1). D'autres choix sont décidés par délégation du PO. La
  relecture par un juriste reste à faire.
- **Date** : 2026-12-24
- **Objet** : le jumeau numérique d'une association de copropriétaires belge.

Chaque règle porte sa source :

- **PO** : décidée par @gilmry le 2026-12-24.
- **Décidé par délégation du PO** : tranchée le 2026-12-24 par la session principale, à qui
  le PO a délégué ces choix. Celles qui touchent au droit ou aux comptes restent à confirmer.
- **Proposé** : ajoutée à la rédaction, acceptée avec la signature.
- **Loi** : lue dans le Code civil, Livre 3, version du 16 février 2026. Le détail
  et les sources sont dans [normes.md](normes.md). À confirmer par un juriste ou un
  syndic en exercice avant d'être codée.

## 1. L'idée

L'ACP est souveraine. Elle possède son acte de base, ses lots, ses assemblées,
ses comptes et ses contrats. Personne d'autre ne possède de donnée de
copropriété. On n'y agit qu'à un titre reconnu, et chaque acte validé reste.

KoproGo n'a ni organisation cliente, ni abonnement. (PO)

## 2. Les mots

| Mot | Sens | Ne pas dire |
|---|---|---|
| **ACP** | L'association des copropriétaires, personne morale, racine de tout | organisation, client |
| **Acte de base** | Le texte qui fixe les lots et leurs quotités | |
| **Lot** | Une part de l'immeuble, avec ses quotités | unité |
| **Quotité** | La part d'un lot dans les parties communes, entière, sur le total de l'acte | pourcentage |
| **Personne** | Un être humain ou une société, inscrit une seule fois pour toutes les ACP | utilisateur |
| **Titre** | Ce qui permet à une personne d'agir dans une ACP : qualité, mandat ou délégation | rôle |
| **Qualité** | Titulaire d'un lot, membre du conseil, commissaire aux comptes | |
| **Mandat** | Le pouvoir donné par l'ACP à un mandataire, daté et fondé sur une pièce | |
| **Mandataire** | La personne qui reçoit un mandat : syndic, comptable externe, avocat | organisation, cabinet |
| **Délégation** | Une part du mandat du syndic, confiée à une personne nommée | |
| **Acte** | Tout ce qui est fait dans l'ACP : vote, facture, PV, nomination | enregistrement |
| **Pièce** | Le document qui fonde un acte ou une inscription | |
| **Administrateur** | Celui qui inscrit les ACP, les personnes et les titres | superadmin |
| **Administrateur provisoire** | Celui que le juge met à la place des organes de l'ACP. Rien à voir avec le précédent | administrateur |
| **ROI** | Le règlement d'ordre intérieur, sous signature privée | |

## 3. Qui peut agir

| Titre | Pouvoir tiré de | Prend fin |
|---|---|---|
| Qualité | Le lot détenu ou l'élection | Vente du lot, fin de fonction |
| Mandat | Une décision de l'ACP, ou un jugement | Échéance, révocation, démission, décès |
| Délégation | Le mandat du syndic | Avec ce mandat, ou plus tôt sur retrait |

- **T1.** Sans titre dans l'ACP, tout est refusé, quel que soit le métier. (PO)
- **T2.** Un titre ne vaut que pour son ACP. (PO)
- **T3.** Une personne peut cumuler des titres. Elle agit sous un seul à la fois,
  et l'acte dit lequel. (Proposé) Perdre un titre ne touche pas les autres : un syndic
  sortant qui a un lot reste copropriétaire. (Proposé)
- **T4.** Le comptable du cabinet agit par délégation du syndic. Le comptable
  externe a un mandat direct, qui survit au changement de syndic. (PO) La décision qui
  le nomme dit ses pouvoirs. (Proposé)
- **T4 bis.** Le syndic ne délègue un **pouvoir** qu'avec l'accord de l'assemblée,
  pour une durée ou des fins déterminées. (Loi, 3.89 § 6) Sans cet accord, son
  comptable **prépare** : il encode, et le syndic valide. (PO)
- **T5.** On ne délègue pas plus que ce qu'on a. Une délégation ne se redélègue
  pas. (Proposé) Qui peut encoder, valider, payer ou appeler peut aussi lire les comptes.
  (Décidé par délégation du PO)
- **T6.** Appartenir à un cabinet n'ouvre aucun droit. (Proposé)
- **T7.** Le syndic n'est ni membre du conseil, ni commissaire aux comptes de la
  même ACP. (Loi, 3.89 § 9)
- **T8.** Une société mandataire agit par une personne nommée dans le mandat, son
  représentant. Les autres personnes du cabinet n'agissent que par délégation.
  (Proposé)
- **T9.** Le comptable externe lit les pièces des comptes et les soldes de tous. Les
  autres pièces de gestion lui sont fermées. Il lit les décisions, pas les assemblées.
  (PO)
- **T10.** Toute personne qui reçoit un accès est inscrite par l'administrateur. Un titre
  préparé par un PV attend sa confirmation, et n'ouvre rien avant elle. De même, le syndic
  prépare une délégation et l'administrateur la confirme. Au bout de deux jours, l'ACP est
  prévenue de l'attente. (PO)

Trois accès existent hors titre en cours, tous bornés : le **lien signé**, qui donne
une seule pièce à un notaire ou à un prestataire, la **personne** qui consulte
ses propres données (Proposé), et l'**ancien copropriétaire**, qui relit son décompte
arrêté à la vente (C8). (Décidé par délégation du PO)

## 4. La vie d'un mandat

| État | Le mandataire peut |
|---|---|
| À venir | Rien |
| En cours | Ce que prévoit la nature du mandat |
| Échu, sans successeur | Convoquer l'assemblée, payer l'urgent, reprendre les comptes, transmettre le dossier |
| Clos | Transmettre le dossier pendant la passation, puis rien |

- **M1.** Le mandat de syndic dure trois ans au plus. (Loi, 3.89 § 1er)
- **M2.** Un mandat échu passe en mode restreint et les copropriétaires sont
  prévenus. (PO ; étendue à confirmer par un juriste) Le syndic échu peut encore faire la
  reprise des comptes. (PO)
- **M3.** L'urgent : factures des contrats déjà en cours et réparations
  conservatoires. (Proposé) Une facture urgente nouvelle s'encode, se valide et se paie
  pendant le mandat échu, avec un motif visible de tous les copropriétaires. (PO)
- **M4.** Une ACP a au plus un syndic à la fois. (Proposé) L'assemblée peut lui
  adjoindre un syndic provisoire, pour une durée ou des fins déterminées. (Loi, 3.89
  § 7)
- **M5.** Changer de syndic, c'est clore un mandat et en ouvrir un autre. Aucune
  donnée ne bouge. Le nouveau voit toute l'histoire. (PO)
- **M6.** Le dossier complet est transmis sous trente jours au successeur ou, sans
  successeur, au président de la dernière assemblée. (Loi, 3.89 § 5, 7°)

- **M10.** Un syndic est nommé par le ROI, par l'assemblée ou par le juge. Nommé par
  le ROI, son mandat finit à la première assemblée. (Loi, 3.89 § 1er)
- **M11.** L'extrait de sa nomination est affiché sous huit jours à l'entrée de
  l'immeuble. (Loi, 3.89 § 2)
- **M12.** Son contrat est écrit. Il liste ce que couvre le forfait et ce qui se paie
  en plus. Une prestation absente ne se paie pas, sauf décision de l'assemblée. (Loi,
  3.89 § 1er) La preuve de son assurance est au dossier. (Loi, 3.89 § 5, 8°)
- **M13.** Il n'engage pas l'ACP au-delà de son mandat, sauf décision expresse.
  (Loi, 3.89 § 1er)
- **M14.** Les membres du conseil sont élus un par un, jusqu'à la prochaine assemblée
  ordinaire. Un commissaire aux comptes est désigné chaque année, même dans une
  petite ACP. (Loi, 3.90 § 3 ; 3.91)
- **M15.** Un administrateur provisoire nommé par le juge remplace les organes de
  l'ACP, pour les seules missions du jugement. (Loi, 3.92 § 2)

### Bénévole ou professionnel

- **M16.** La loi ne connaît qu'un syndic. Bénévole ou professionnel, il a les mêmes
  missions, les mêmes limites et la même responsabilité. (Loi, 3.89) Le produit ne
  retire donc aucune règle au bénévole : il l'aide davantage. (PO)
- **M17.** Le mandat dit s'il est gratuit ou rémunéré. Gratuit, le syndic est seulement
  défrayé, sur pièces, et l'ACP paie son assurance. Rémunéré, il suit le forfait de son
  contrat. (PO ; Loi, 3.89 § 1er et § 5, 8°)
- **M18.** L'ACP est inscrite à la Banque-Carrefour des Entreprises (BCE), et sa fiche
  dit qui est son syndic, bénévole compris. (PO ; Loi, 3.86 § 1er et 3.89 § 3, arrêté
  royal à lire à la source)
- **M20.** KoproGo garde le syndic déclaré à la BCE à côté du syndic en titre, avec la
  date et la preuve. S'ils diffèrent, l'écart est visible de toute l'ACP jusqu'à sa
  correction. Le titre vient de la décision ou du jugement, pas de la BCE. (PO pour le
  suivi, Proposé pour l'effet) Le syndic ou l'administrateur inscrit cette déclaration.
  (PO)
- **M19.** Un professionnel prouve en plus son agréation et suit sa déontologie. (À lire
  à la source)

Un défraiement est une dépense comme une autre : il a une pièce et un fondement, et le
syndic ne vote pas sur ce qui le concerne (G11, C11).

### L'ACP sans syndic

- **M7.** Les copropriétaires lisent tout ce qui les concerne et peuvent nommer un
  syndic en assemblée. Aucun paiement n'est possible. (PO) Convoquent, dans cet
  ordre : le conseil, à défaut le président de la dernière assemblée, à défaut des
  copropriétaires ayant un cinquième des quotités. Le seul objet est de nommer un
  syndic. (Loi, 3.87 § 2) La personne qui convoque écrit ce seul point. (PO) Le cinquième
  se prouve par une requête signée (G3). (Décidé par délégation du PO)
- **M21.** Sans syndic, la personne qui a convoqué (M7) tient la séance dans KoproGo :
  elle note présences et votes, puis dépose le PV signé. Ce droit vaut pour cette seule
  assemblée et s'éteint quand le PV est transmis. Il ne donne aucun autre pouvoir du
  syndic. (PO) Le président et le secrétaire restent désignés par l'assemblée (G18), et
  le PV signé fait foi. (Loi, 3.87 §§ 5 et 10) Cette personne lit aussi le nom des personnes
  à convoquer, sans leur adresse, pour cette seule assemblée et jusqu'au PV transmis. Pour
  poster un recommandé, elle demande la liste des participants sous son titre de
  copropriétaire (B9). (Décidé par délégation du PO)
- **M8.** Un syndic provisoire désigné par un juge est inscrit sur présentation du
  jugement. (PO) Seul le juge le révoque. (Loi, 3.89 § 7) Son titre dit sa mission.
  (Proposé)
- **M9.** Le conseil de copropriété contrôle, il ne remplace pas le syndic. (PO)
  L'assemblée peut lui confier, aux deux tiers, des actes déterminés, pour un an.
  (Loi, 3.90 § 4)
- **M22.** Le rapport de contrôle est déposé par le conseil ou par le commissaire aux
  comptes, jamais par le syndic. (PO)

## 5. La vie d'un acte

**Brouillon → Validé → éventuellement Annulé, ou Remplacé par un autre acte**

- **A1.** Un acte validé ne se modifie jamais. Cela vaut pour l'acte de base, les
  votes, les PV, les mandats et les comptes. (PO)
- **A2.** On corrige par un second acte qui annule ou remplace. Les deux restent
  visibles. (PO) Un brouillon s'annule aussi, par la personne qui l'a encodé ou par le
  syndic. (Décidé par délégation du PO)
- **A3.** Un acte porte son auteur, son titre, sa date d'effet et sa date de
  validation. (Proposé)
- **A4.** On peut lire l'ACP telle qu'elle était connue à une date passée. Une
  correction postérieure est signalée. (Proposé)
- **A5.** Un acte désigne une personne inscrite par un identifiant. Nom et adresse vivent
  dans sa fiche, qu'on peut corriger ou effacer. (Proposé) Une personne sans accès, comme
  un fournisseur, un mandataire d'un jour ou une partie adverse, est citée par son nom, par
  la personne qui encode. (PO) Un copropriétaire est toujours cité par son identifiant,
  sinon G11 et l'accès aux litiges ne jouent pas. (Décidé par délégation du PO) Chacun corrige
  ses coordonnées. Changer son courriel est un geste sensible : il demande de s'être connecté
  depuis moins de quinze minutes, avec le code, ou avec le mot de passe pour qui n'a pas de second
  facteur. Le nouveau courriel sert une fois confirmé, et l'ancien est prévenu. (Décidé par
  délégation du PO)

- **A6.** Un acte cite ce qui le fonde : une décision de l'assemblée, un acte
  authentique, un jugement, un contrat, ou un pouvoir que la loi donne au syndic.
  (Proposé)
- **A7.** Un jugement peut nommer, révoquer, annuler, réformer ou décider à la place de
  l'assemblée. Il s'inscrit avec sa pièce et produit les effets d'une décision.
  (Loi, 3.89 § 8 ; 3.92) Le syndic ou l'administrateur l'inscrit : un syndic ne bloque pas
  le jugement qui l'écarte. (PO)
- **A8.** Une décision prise avant l'inscription de l'ACP se prouve par son PV, déposé comme
  pièce. Elle peut fonder un budget, un contrat, le montant de mise en concurrence (C12) ou un
  acte modificatif (B2), et se montre partout comme antérieure. Elle ne fonde ni une
  délégation, ni un pouvoir de valider, de payer ou d'appeler : il faut alors une décision
  prise dans KoproGo. Chaque inscription d'une telle décision est annoncée à tous les
  copropriétaires, avec ce qu'elle fonde et son PV : chacun peut réagir si elle est fausse.
  (Décidé par délégation du PO)

## 6. L'acte de base et les lots

- **B1.** L'acte de base se valide si la somme des quotités des lots égale son
  total, quel qu'il soit : 1 000, 10 000 ou autre. (Loi, 3.85 § 1er)
- **B2.** Il ne change que par un acte modificatif, qui cite sa pièce. (PO) Cet acte
  est authentique. Il suit une décision de l'assemblée, un jugement ou, avant la
  réception provisoire, le droit des premiers signataires. (Loi, 3.85 §§ 1er et 2) Il dit
  de quels lots viennent les lots nouveaux. (Décidé par délégation du PO)
- **B3.** Un lot en indivision ou démembré (usufruit, emphytéose, superficie, usage,
  habitation) désigne un seul mandataire. Sinon sa participation est suspendue.
  (Loi, 3.87 § 1er) L'administrateur l'inscrit, sur l'écrit des titulaires. (PO)
- **B4.** En cas d'usufruit, les titulaires répondent ensemble des charges.
  (Loi, 3.86 § 3)
- **B5.** Chaque lot dit s'il est une cave, un garage ou un parking : la loi ne les
  compte pas dans les seuils de vingt lots. (Loi, 3.89 § 5, 15° ; 3.90)
- **B11.** Il y a deux seuils de vingt lots. Pour les comptes et le conseil, on exclut
  caves, garages et parkings. Pour les associations partielles, on compte tout. Les
  nombres viennent de l'acte de base, jamais d'une saisie. (Loi, 3.84 ; 3.89 § 5, 15° ;
  3.90 § 1er)
- **B6.** Une clause des statuts contraire à la loi ne s'applique pas. Le produit
  applique la loi et le signale. (Loi, 3.100)

- **B7.** L'ACP naît quand un lot est cédé et que les statuts sont transcrits. Son nom
  est « association des copropriétaires », suivi de la situation de l'immeuble. Son
  siège est dans l'immeuble. (Loi, 3.86 § 1er)
- **B8.** Le ROI fixe au moins la convocation et le fonctionnement de l'assemblée, la
  nomination du syndic, et la période annuelle de quinze jours. Le syndic le tient à
  jour, et tout intéressé peut le lire. (Loi, 3.85 § 3 ; 3.93 § 3)
- **B9.** Le syndic tient la liste des participants. Il donne aux copropriétaires qui
  la demandent les noms, adresses, quotités et lots des autres, et au notaire qui la
  demande pour une vente. (Loi, 3.89 § 5, 14°) Chaque demande laisse une trace. (Proposé)
- **B10.** Une ACP vit, puis est en liquidation, puis close. La destruction de
  l'immeuble ne suffit pas à la dissoudre. (Loi, 3.97 ; 3.98)

## 7. L'assemblée générale

- **G0.** Une assemblée ordinaire se tient chaque année, dans la période du ROI. Une
  autre se tient en cas d'urgence. (Loi, 3.87 § 2)
- **G1.** Convocation quinze jours avant au moins, sauf urgence. (Loi, 3.87 § 3)
- **G2.** Par recommandé, sauf accord individuel, explicite et écrit. (Loi, 3.87 § 3)
  Le copropriétaire dépose lui-même son accord. Sans courriel, il est inscrit sans compte
  et reçoit tout sur papier. (PO)
- **G3.** Un cinquième des quotités peut exiger une assemblée. La requête va au syndic par
  recommandé. Il convoque sous trente jours, sinon un cosignataire convoque. (Loi, 3.87
  § 2) Un copropriétaire signataire dépose lui-même la requête signée. S'il convoque
  ensuite, c'est sur les points de la requête, et sur eux seuls. (PO)
- **G4.** On ne vote que sur un point de l'ordre du jour. (Loi, 3.87 § 2) Un point
  d'information, comme l'évaluation des contrats ou un rapport (G22), ne se vote pas : il n'a
  ni majorité, ni résultat. (Décidé par délégation du PO)
- **G5.** Quorum : plus de la moitié des copropriétaires **et** au moins la moitié
  des quotités, ou bien plus des trois quarts des quotités. Il se constate au début
  de la séance. Un seul calcul sert partout. (Loi, 3.87 § 5)
- **G6.** Quorum manqué : une seconde assemblée, quinze jours après au moins,
  délibère sans quorum. (Loi, 3.87 § 5)
- **G7.** Les voix suivent les quotités. Nul ne vote pour plus de voix que tous les
  autres présents ou représentés réunis. (Loi, 3.87 §§ 6 et 7)
- **G7 bis.** Si une charge ne concerne que certains copropriétaires, eux seuls
  votent, selon leur part dans cette charge. (Loi, 3.87 § 6)
- **G8.** Trois procurations au plus, sauf si le total des voix ne dépasse pas
  10 %. Le syndic n'en reçoit pas. (Loi, 3.87 § 7)
- **G9.** La nature de la décision fixe la majorité. Personne ne la choisit.
  (Loi, 3.88)
- **G10.** Abstentions, blancs et nuls ne comptent pas. (Loi, 3.87 § 8)
- **G11.** Un prestataire de l'ACP ne vote pas sur sa propre mission.
  (Loi, 3.87 § 9)
- **G12.** Le PV dit les majorités et nomme ceux qui ont voté contre ou se sont
  abstenus. (Loi, 3.87 § 10) Pour corriger une erreur (G17), la personne qui tient la séance
  relit les votes qu'elle a notés, jusqu'au PV transmis. Ensuite, le produit montre à tous ce
  que dit le PV, et rien de plus. (Décidé par délégation du PO) Chacun relit alors, en plus, le
  vote noté à son nom, et lui seul. Personne d'autre ne le lit, même en dépannage. (Décidé par
  délégation du PO, à confirmer par un juriste)
- **G13.** Le PV est signé en fin de séance par le président, le secrétaire et les
  copropriétaires encore présents, puis transmis à tous sous trente jours.
  (Loi, 3.87 §§ 10 et 12)
- **G14.** Unanimité manquée par absence : nouvelle assemblée trente jours après au
  moins, à l'unanimité des présents et représentés. (Loi, 3.88 § 4)
- **G15.** Une décision se conteste en justice pendant quatre mois. Le produit
  affiche ce délai. (Loi, 3.92 § 3) Un jugement qui annule s'inscrit comme un acte,
  avec sa pièce. (Proposé)

- **G16.** L'unanimité se compte sur les voix de **tous** les copropriétaires, absents
  compris. Les autres majorités se comptent sur les voix émises. (Loi, 3.87 § 8 ;
  3.88 § 3)
- **G17.** Le quorum se constate une fois, à l'ouverture. La majorité se calcule avec
  ceux qui sont là **au moment du vote**. Un départ change donc la seconde, jamais le
  premier. (Loi, 3.87 §§ 5 et 8) L'arrivée d'un retardataire se note comme un départ. Une
  erreur de séance se corrige avant le PV signé, et la trace reste. Si la présence à
  l'ouverture était fausse, le quorum est recalculé, et sans quorum les votes tombent.
  (PO pour la correction ; l'effet est décidé par délégation du PO)
- **G18.** L'assemblée est présidée par un copropriétaire. Le secrétaire est désigné à
  l'ouverture. (Loi, 3.87 §§ 5 et 10)
- **G19.** Une procuration nomme son mandataire et vaut pour une assemblée, et pour la
  seconde si le quorum manque. Une procuration notariée peut durer. (Loi, 3.87 § 7) Le nom
  du mandataire suffit : il n'a pas besoin de compte. La personne qui tient la séance
  dépose les procurations et le PV signé. (PO)
- **G20.** Les membres peuvent tout décider par écrit, à l'unanimité, sauf ce qui
  demande un acte authentique. Le syndic en dresse le PV. (Loi, 3.87 § 11)
- **G21.** Le syndic fait connaître par affichage la date de l'assemblée aux occupants
  sans droit de vote. Leurs observations sont lues à l'assemblée. (Loi, 3.89 § 5, 6°)
- **G22.** À l'assemblée ordinaire, le syndic remet une évaluation des contrats
  réguliers, et le conseil, s'il existe, son rapport. (Loi, 3.89 § 5, 12° ; 3.90 § 4)

- **G23.** Un copropriétaire propose un point. Le conseil aussi, par écrit. (Loi, 3.87 § 3)
  Un membre du conseil propose alors en son nom, sous ce titre. (Décidé par délégation du PO)
  Seul un copropriétaire signe une requête. Le syndic, lui, compose l'ordre du jour. (PO)

### La nature décide de la majorité

Liste fermée. Une décision qui n'y est pas relève de la dernière ligne.

| Majorité | Natures |
|---|---|
| Absolue | Comptes, budgets, syndic, conseil, commissaire. Travaux imposés par la loi, conservatoires ou d'administration provisoire |
| Deux tiers | Statuts sur la jouissance, l'usage ou l'administration des parties communes. Autres travaux aux parties communes. Seuil de mise en concurrence. Travaux à des parties privatives. Mission confiée au conseil |
| Quatre cinquièmes | Autres statuts, dont la répartition des charges. Destination. Reconstruction partielle. Achat ou disposition d'immeubles communs. Division ou réunion de lots. Démolition motivée. Renoncer à la réserve |
| Unanimité de tous | Quotités. Démolition sans motif légal. Dissolution |
| Absolue | Toute autre décision |
| Aucune | Point d'information : il ne se vote pas (G4) |

## 8. Les charges et les comptes

- **C1.** Fonds de roulement et fonds de réserve ont chacun leur compte, au nom de
  l'ACP. (Loi, 3.86 § 3) Le syndic inscrit ces deux comptes, avec un document de la banque au
  nom de l'ACP. Chaque inscription d'un compte, la première comprise, est annoncée aussitôt à
  tous les copropriétaires. Le premier compte d'un fonds sert tout de suite. Un nouveau compte
  sert sept jours après son inscription, jamais plus tôt, même avec une date d'effet passée.
  D'ici là, l'ancien reste en usage. (Décidé par délégation du PO)
- **C2.** La réserve est due cinq ans après la réception provisoire, pour au moins
  5 % des charges ordinaires de l'année précédente. L'assemblée peut y renoncer aux
  quatre cinquièmes. (Loi, 3.86 § 3)
- **C3.** Chaque appel de fonds dit la part qui va à la réserve. (Loi, 3.86 § 3) Il dit aussi
  son calcul, le nom de l'ACP, le compte à créditer, la date où ce compte a été inscrit et la
  communication à recopier. Il garde le compte qu'il portait à l'envoi. Il couvre des mois
  entiers de l'exercice : trois mois valent trois douzièmes du budget et de la réserve. Un mois
  ne s'appelle qu'une fois par budget. (Décidé par délégation du PO) Si le compte d'un appel a
  été remplacé, le syndic peut annuler cet appel et le renvoyer, une fois le nouveau compte
  utilisable. L'appel d'origine ne change pas. Le nouvel appel ne demande que ce qui reste dû et
  garde le rang de l'ancien. L'annonce dit pourquoi. (Décidé par délégation du PO, à confirmer
  par un comptable)
- **C4.** Une charge est répartie selon les quotités ou la clé de l'acte de base.
  La somme des parts égale la charge, au centime. (Proposé)
- **C5.** On réclame à chacun sa part, jamais le total. (Proposé)
- **C6.** Tout contrat entre l'ACP et le syndic ou ses proches exige l'accord
  préalable de l'assemblée. (Loi, 3.89 § 5, 13°)
- **C7.** Avant la vente d'un lot, six informations sont données sous quinze jours, sur
  simple demande. À l'acte ou au décès, quatre relevés sont donnés au notaire sous trente
  jours. (Loi, 3.89 § 5, 5° ; 3.94 §§ 1er et 2) Le lien remis au notaire vit trente jours au
  plus. (Décidé par délégation du PO)
- **C8.** La part du vendeur dans le roulement lui est remboursée et elle est appelée auprès
  de l'acheteur. La réserve reste à l'ACP. (Loi, 3.94 § 5) Cette part se calcule sur le
  roulement constitué au début de l'exercice, selon les quotités du lot.
  (Décidé par délégation du PO, à confirmer par un comptable) Le syndic constate l'acte de
  vente avec sa pièce, et l'administrateur confirme le nouveau titulaire du lot. (PO) Le
  vendeur qui n'a plus de lot lit encore son seul décompte, arrêté au jour de l'acte. Le reste
  de l'ACP lui est fermé. (Décidé par délégation du PO) Ses charges s'arrêtent à la vente, mais
  ses propres paiements et remboursements s'y ajoutent encore. Son solde reste le sien, à part de
  celui du nouveau titulaire. (Décidé par délégation du PO, à confirmer par un comptable) Le solde
  de l'acheteur pour ce lot part de zéro au jour de l'acte. La part du roulement qu'on lui appelle
  s'en déduit aussitôt : c'est sa dette la plus ancienne pour ce lot. À la clôture, vendeur et
  acheteur ont chacun leur écart (C19) : ses propres appels hors réserve, moins sa propre part des
  charges, partagées au jour de la jouissance. Celui du vendeur entre dans son solde, même après la
  vente. (Décidé par délégation du PO, à confirmer par un comptable)
- **C9.** Sous vingt lots, la comptabilité simplifiée suffit. À partir de vingt, le
  plan comptable normalisé est obligatoire. (Loi, 3.89 § 5, 15°)
- **C10.** Deux budgets sont votés chaque année : ordinaire et extraordinaire.
  (Loi, 3.89 § 5, 16°)
- **C11.** Toute dépense dit ce qui la fonde : un budget voté, une décision, ou un acte
  conservatoire que le syndic peut faire seul. (Loi, 3.89 § 5, 1° à 3°) Un compte que l'ACP
  n'a jamais payé est signalé avant la validation, même pour un nouveau fournisseur. Un
  fournisseur se reconnaît à son numéro d'entreprise, à défaut à son nom. (Décidé par
  délégation du PO)
- **C12.** Au-dessus du montant fixé par l'assemblée, plusieurs devis sont présentés,
  sur un même cahier des charges. (Loi, 3.88 § 1er, 1° c ; 3.89 § 5, 11°) Le montant cite
  la décision qui le fixe. Un seul devis est accepté avec un motif obligatoire, visible de
  tous les copropriétaires. (PO)
- **C13.** Lors d'une vente, l'acheteur porte les charges ordinaires dès qu'il jouit
  des parties communes. Il porte aussi ce qui a été décidé avant la vente et appelé
  après, sauf accord contraire des parties. Ce qui est décidé entre le compromis et l'acte
  est pour lui s'il avait procuration pour voter à cette assemblée. (Loi, 3.94 § 2)
- **C14.** Un copropriétaire qui gagne entièrement son procès contre l'ACP ne paie
  aucune part des honoraires et dépens. Les autres la portent. (Loi, 3.92 § 9)
- **C15.** Le syndic informe sans délai les copropriétaires des actions en justice, par
  ou contre l'ACP. (Loi, 3.92 § 1er) La partie adverse ne lit pas la correspondance avec
  l'avocat de l'ACP, ni comme copropriétaire, ni comme membre du conseil. (PO) Il en va de
  même sous tout autre titre. (Décidé par délégation du PO)
- **C16.** La comptabilité simplifiée montre au moins : recettes et dépenses,
  trésorerie, mouvements en espèces et en compte, les deux fonds, créances et dettes
  de chacun. (Loi, 3.89 § 5, 15°) L'argent reçu d'un autre que d'un copropriétaire s'encaisse
  sans lot, avec son payeur et sa nature : intérêt, loyer, indemnité, subside. Chaque
  mouvement garde son origine, et l'export la donne : lot, charge, appel, nature, fondement.
  (Décidé par délégation du PO) Un copropriétaire qui paie autre chose que sa part, un loyer par
  exemple, est un payeur comme un autre : sans lot, avec sa nature. (Décidé par délégation du PO,
  à confirmer par un comptable)
- **C17.** Une ACP change de régime comptable au début d'un exercice, jamais au milieu.
  (Proposé)
- **C18.** Tout copropriétaire peut lire les contrats de l'ACP. (PO ; Loi, 3.89 § 5, 9°)
- **C19.** À tout moment : trésorerie + ce qu'on doit à l'ACP = roulement + réserve + ce que
  l'ACP doit. (PO, à confirmer par un comptable) Le solde d'un lot est son solde de départ,
  plus ce qu'il a payé, moins ce qu'on lui a appelé. À la clôture, l'écart entre les appels
  hors réserve et sa part des charges payées par le roulement lui est rendu ou réclamé. Cet écart
  entre dans son solde le jour de la clôture, pas avant, et le roulement bouge d'autant : l'égalité
  tient. Lors d'une vente, la part de roulement rendue ou appelée y entre aussi (C8). Un paiement
  éteint d'abord la dette la plus ancienne du lot et, dans un même appel, le roulement avant la
  réserve. Un solde de départ dû est la plus ancienne, et compte comme du roulement. Un avoir
  s'impute de même sur l'appel suivant. L'argent reçu sans lot ne touche aucun solde : il augmente
  le fonds dont le compte le reçoit, ou éteint une autre créance de la reprise. La reprise
  garde une ligne par créancier, avec sa pièce. Payer cette dette l'éteint, sans créer de charge ni toucher un
  fonds : le paiement la cite à la place d'une charge. Le syndic peut rembourser l'avoir d'un
  lot, sur pièce, avec le pouvoir de payer, sur le compte de la personne, et jamais plus que cet
  avoir. C'est un geste sensible, comme en A5, et le conseil le voit dans les comptes. (Décidé par
  délégation du PO, à confirmer par un comptable)
- **C20.** Un exercice dure douze mois. Le ROI fixe son début, sinon c'est le 1er janvier.
  Le suivant s'ouvre seul quand le précédent finit, sauf si l'ACP a atteint vingt lots
  (C17). Seule la clôture demande un acte. (Décidé par délégation du PO, à confirmer par un
  comptable)

## 9. L'administrateur

- **S1.** Il ne voit que ce qu'il inscrit : ACP, personnes, titres. (PO) Pour confirmer un
  titre ou un titulaire, il lit la seule pièce qui le prouve : le PV signé qui nomme la
  personne, ou l'acte de vente du lot. La confirmation donnée, il ne la lit plus. (PO,
  puis décidé par délégation du PO pour la fin de lecture) Pour une vente, l'avis du notaire
  suffit, ou l'acte avec le prix masqué : l'écran le conseille au syndic. Une délégation se
  confirme sur ce que montre le titre, sans lire son document. (Décidé par délégation du PO)
- **S2.** Pour dépanner, il ouvre un accès motivé, limité dans le temps, visible de
  l'ACP et en lecture seule. (PO) Une ACP n'en a qu'un ouvert à la fois. (Décidé par
  délégation du PO)
- **S3.** Il n'inscrit aucun titre à son propre nom. (Proposé) Cela vaut aussi pour un lot
  qu'il détient et pour une vente qu'il devrait confirmer : une autre personne administratrice
  le fait. (Décidé par délégation du PO)
- **S4.** Chaque inscription cite sa pièce et est annoncée aux copropriétaires.
  (Proposé) L'annonce faite à une personne sans courriel se poste : le syndic et le conseil
  voient à qui, sans son adresse. (Décidé par délégation du PO)
- **S5.** Celui qui administre le serveur peut techniquement lire la base. On le
  dit aux ACP. (Proposé)
- **S6.** Il agit sans titre, puisqu'il n'en a pas. Cela ne vaut que pour ce qu'il
  inscrit, ou pendant un dépannage. Sans titre, toute autre personne est refusée. (PO)

## 10. Dans le code

Un cas d'usage qui touche une ACP reçoit un `AccesAcp` : l'ACP, la personne, son
titre et l'état de ce titre. Seul le service d'accès le délivre. L'oublier ne
compile pas. Les scénarios BDD passent par les cas d'usage, donc par cet accès. (PO)

Une règle de ce document n'est « faite » que si un scénario la prouve **par un cas
d'usage appelé par le produit**. Un module testé que rien n'appelle ne compte pas.

## 11. Le premier scénario

```gherkin
Scénario: Les Tilleuls changent de syndic sans perdre une donnée
  Étant donné l'ACP « Les Tilleuls », dont Bruno est syndic
  Et Anne, comptable par délégation de Bruno
  Et Karim, comptable mandaté par l'ACP
  Quand l'assemblée du 12 mars nomme Claire à la place de Bruno, avec effet le 1er avril
  Alors le 1er avril Claire lit toute l'histoire de l'ACP
  Et Bruno ne peut plus que transmettre le dossier
  Et Anne n'a plus accès
  Et Karim continue comme avant
  Et aucune donnée de l'ACP n'a été modifiée
```

## 12. Le noyau et les briques

Le **noyau** est le jumeau numérique du Code civil : les sections 3 à 9. Il vient
en premier et se suffit à lui-même. (PO)

Les rôles du noyau restent simples : copropriétaire, membre du conseil,
commissaire aux comptes, syndic, comptable, administrateur. L'avocat,
l'architecte et les autres métiers viendront avec un besoin prouvé. (PO pour la
simplicité, liste proposée)

Les **briques** viennent après, une par une :

| Brique | Contenu |
|---|---|
| [Économie circulaire](economie-circulaire.md) | Échanges, prêt d'objets, compétences, annonces, réservations |
| Énergie | Achats groupés, relevés |
| Objets connectés | Capteurs, compteurs |
| Travaux et prestataires | Devis, tickets, rapports, évaluations |

L'économie circulaire est modélisée à part, pour après la 0.1.0. La
[comptabilité complète](comptabilite-complete.md) n'est pas une brique : c'est le régime de la
0.2.0, derrière le port comptable.

- **K1.** Une brique dépend du noyau. Le noyau ne connaît aucune brique. (Proposé)
- **K2.** Une brique passe par le même `AccesAcp`. (Proposé)
- **K3.** Chaque ACP active les briques qu'elle veut. (Proposé)
- **K4.** Retirer une brique ne change rien au noyau, et un test le prouve.
  (Proposé)

## 13. Pour le juriste

La loi répond à qui convoque sans syndic (M7). Elle ne répond pas à ceci :

1. Que peut faire un syndic dont le mandat est échu ? (M2, M3)
2. L'encodage par un comptable du cabinet est-il une délégation au sens de
   l'article 3.89, § 6 ? (T4 bis)
3. Que peut encore consulter un syndic sortant, et combien de temps ? (M5)
4. Combien de temps garder dans un PV le nom de ceux qui ont voté contre, malgré une
   demande d'effacement ? (A5, G12)
5. Un lot dont la participation est suspendue compte-t-il dans le total du quorum ?
   Des indivisaires comptent-ils pour une tête ? (B3, G5)
6. Le plafonnement des voix joue-t-il quand l'unanimité est requise ? (G7)
7. Un copropriétaire seul présent, avec plus de trois quarts des quotités, atteint le
   quorum. Mais nul autre n'est là : le plafonnement lui laisse zéro voix. Peut-on
   décider quelque chose ? (G5, G7)
8. « Majorité des deux tiers » : deux tiers exactement suffisent-ils ? (G9)
9. Sans syndic, la personne qui a convoqué peut-elle noter la séance et transmettre le
   PV, même si elle est candidate ? (M21)
10. Le dossier de vente contient-il les six informations et les quatre relevés attendus,
    et la liste des participants pour le notaire ? (C7, B9)
11. L'administrateur lit l'acte de vente pour confirmer le titulaire. L'écran conseille de
    masquer le prix. Faut-il l'imposer, et l'avis du notaire suffit-il ? (S1)
12. Une proposition « du conseil » demande-t-elle une décision du conseil, ou un membre
    suffit-il ? (G23)
13. Une décision prise avant l'inscription, prouvée par son PV, suffit-elle pour appeler des
    fonds sur un budget ou signer un contrat ? (A8)
14. Le cinquième des quotités se prouve-t-il par une requête signée ? (M7)
15. Peut-on fermer à la partie adverse, même syndic ou commissaire, tout ce qui touche à son
    procès ? (C15)
16. Quand la présence à l'ouverture était fausse, les votes tombent-ils avec le quorum ? (G17)
17. L'acte modificatif doit-il dire de quels lots viennent les nouveaux ? (B2)
18. Citer les copropriétaires par un identifiant suffit-il dans un acte ? (A5)
19. Peut-on garder et montrer à chacun le vote noté à son nom, après la transmission du PV ?
    Combien de temps ? (G12, A5)
20. Un copropriétaire qui doit plusieurs sommes peut-il choisir celle que son paiement
    éteint ? Le modèle impose la plus ancienne. (C19)
21. L'ancien copropriétaire garde-t-il l'accès à son décompte, et jusqu'à quand ? (C8)
22. Les règles marquées « Loi » sont-elles exactes et complètes ?
