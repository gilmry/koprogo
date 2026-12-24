# KoproGo, modèle de domaine

- **Statut** : à relire et à signer par @gilmry. Rien ne se code avant.
- **Date** : 2026-12-24
- **Objet** : le jumeau numérique d'une association de copropriétaires belge.

Chaque règle porte sa source :

- **PO** : décidée par @gilmry le 2026-12-24.
- **Proposé** : ajoutée à la rédaction, à accepter ou à refuser.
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

## 3. Qui peut agir

| Titre | Pouvoir tiré de | Prend fin |
|---|---|---|
| Qualité | Le lot détenu ou l'élection | Vente du lot, fin de fonction |
| Mandat | Une décision de l'ACP, ou un jugement | Échéance, révocation, démission, décès |
| Délégation | Le mandat du syndic | Avec ce mandat, ou plus tôt sur retrait |

- **T1.** Sans titre dans l'ACP, tout est refusé, quel que soit le métier. (PO)
- **T2.** Un titre ne vaut que pour son ACP. (PO)
- **T3.** Une personne peut cumuler des titres. Elle agit sous un seul à la fois,
  et l'acte dit lequel. (Proposé)
- **T4.** Le comptable du cabinet agit par délégation du syndic. Le comptable
  externe a un mandat direct, qui survit au changement de syndic. (PO)
- **T4 bis.** Le syndic ne délègue un **pouvoir** qu'avec l'accord de l'assemblée,
  pour une durée ou des fins déterminées. (Loi, 3.89 § 6) Sans cet accord, son
  comptable **prépare** : il encode, et le syndic valide. (Proposé)
- **T5.** On ne délègue pas plus que ce qu'on a. Une délégation ne se redélègue
  pas. (Proposé)
- **T6.** Appartenir à un cabinet n'ouvre aucun droit. (Proposé)
- **T7.** Le syndic n'est ni membre du conseil, ni commissaire aux comptes de la
  même ACP. (Loi, 3.89 § 9)

Deux accès existent hors titre, tous deux bornés : le **lien signé**, qui donne
une seule pièce à un notaire ou à un prestataire, et la **personne** qui consulte
ses propres données. (Proposé)

## 4. La vie d'un mandat

| État | Le mandataire peut |
|---|---|
| À venir | Rien |
| En cours | Ce que prévoit la nature du mandat |
| Échu, sans successeur | Convoquer l'assemblée, payer l'urgent, transmettre le dossier |
| Clos | Transmettre le dossier pendant la passation, puis rien |

- **M1.** Le mandat de syndic dure trois ans au plus. (Loi, 3.89 § 1er)
- **M2.** Un mandat échu passe en mode restreint et les copropriétaires sont
  prévenus. (PO ; étendue à confirmer par un juriste)
- **M3.** L'urgent : factures des contrats déjà en cours et réparations
  conservatoires. Chaque paiement est motivé et visible. (Proposé)
- **M4.** Une ACP a au plus un syndic à la fois. (Proposé) L'assemblée peut lui
  adjoindre un syndic provisoire, pour une durée ou des fins déterminées. (Loi, 3.89
  § 7)
- **M5.** Changer de syndic, c'est clore un mandat et en ouvrir un autre. Aucune
  donnée ne bouge. Le nouveau voit toute l'histoire. (PO)
- **M6.** Le dossier complet est transmis sous trente jours au successeur ou, sans
  successeur, au président de la dernière assemblée. (Loi, 3.89 § 5, 7°)

### L'ACP sans syndic

- **M7.** Les copropriétaires lisent tout ce qui les concerne et peuvent nommer un
  syndic en assemblée. Aucun paiement n'est possible. (PO) Convoquent, dans cet
  ordre : le conseil, à défaut le président de la dernière assemblée, à défaut des
  copropriétaires ayant un cinquième des quotités. Le seul objet est de nommer un
  syndic. (Loi, 3.87 § 2)
- **M8.** Un syndic provisoire désigné par un juge est inscrit sur présentation du
  jugement. (PO) Seul le juge le révoque. (Loi, 3.89 § 7)
- **M9.** Le conseil de copropriété contrôle, il ne remplace pas le syndic. (PO)
  L'assemblée peut lui confier, aux deux tiers, des actes déterminés, pour un an.
  (Loi, 3.90 § 4)

## 5. La vie d'un acte

**Brouillon → Validé → éventuellement Annulé, ou Remplacé par un autre acte**

- **A1.** Un acte validé ne se modifie jamais. Cela vaut pour l'acte de base, les
  votes, les PV, les mandats et les comptes. (PO)
- **A2.** On corrige par un second acte qui annule ou remplace. Les deux restent
  visibles. (PO)
- **A3.** Un acte porte son auteur, son titre, sa date d'effet et sa date de
  validation. (Proposé)
- **A4.** On peut lire l'ACP telle qu'elle était connue à une date passée. Une
  correction postérieure est signalée. (Proposé)
- **A5.** Un acte désigne une personne par un identifiant. Nom et adresse vivent
  dans sa fiche, qu'on peut corriger ou effacer. (Proposé)

## 6. L'acte de base et les lots

- **B1.** L'acte de base se valide si la somme des quotités des lots égale son
  total, quel qu'il soit : 1 000, 10 000 ou autre. (Loi, 3.85 § 1er)
- **B2.** Il ne change que par un acte modificatif, qui cite sa pièce. (PO)
- **B3.** Un lot en indivision ou démembré (usufruit, emphytéose, superficie, usage,
  habitation) désigne un seul mandataire. Sinon sa participation est suspendue.
  (Loi, 3.87 § 1er)
- **B4.** En cas d'usufruit, les titulaires répondent ensemble des charges.
  (Loi, 3.86 § 3)
- **B5.** Chaque lot dit s'il est une cave, un garage ou un parking : la loi ne les
  compte pas dans les seuils de vingt lots. (Loi, 3.89 § 5, 15° ; 3.90)
- **B6.** Une clause des statuts contraire à la loi ne s'applique pas. Le produit
  applique la loi et le signale. (Loi, 3.100)

## 7. L'assemblée générale

- **G1.** Convocation quinze jours avant au moins, sauf urgence. (Loi, 3.87 § 3)
- **G2.** Par recommandé, sauf accord individuel, explicite et écrit. (Loi, 3.87 § 3)
- **G3.** Un cinquième des quotités peut exiger une assemblée. Le syndic convoque
  sous trente jours, sinon un cosignataire convoque. (Loi, 3.87 § 2)
- **G4.** On ne vote que sur un point de l'ordre du jour. (Loi, 3.87 § 2)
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
  abstenus. (Loi, 3.87 § 10)
- **G13.** Le PV est signé en fin de séance par le président, le secrétaire et les
  copropriétaires encore présents, puis transmis à tous sous trente jours.
  (Loi, 3.87 §§ 10 et 12)
- **G14.** Unanimité manquée par absence : nouvelle assemblée trente jours après au
  moins, à l'unanimité des présents et représentés. (Loi, 3.88 § 4)
- **G15.** Une décision se conteste en justice pendant quatre mois. Le produit
  affiche ce délai. (Loi, 3.92 § 3) Un jugement qui annule s'inscrit comme un acte,
  avec sa pièce. (Proposé)

## 8. Les charges et les comptes

- **C1.** Fonds de roulement et fonds de réserve ont chacun leur compte, au nom de
  l'ACP. (Loi, 3.86 § 3)
- **C2.** La réserve est due cinq ans après la réception provisoire, pour au moins
  5 % des charges ordinaires de l'année précédente. L'assemblée peut y renoncer aux
  quatre cinquièmes. (Loi, 3.86 § 3)
- **C3.** Chaque appel de fonds dit la part qui va à la réserve. (Loi, 3.86 § 3)
- **C4.** Une charge est répartie selon les quotités ou la clé de l'acte de base.
  La somme des parts égale la charge, au centime. (Proposé)
- **C5.** On réclame à chacun sa part, jamais le total. (Proposé)
- **C6.** Tout contrat entre l'ACP et le syndic ou ses proches exige l'accord
  préalable de l'assemblée. (Loi, 3.89 § 5, 13°)
- **C7.** À la vente d'un lot, le relevé des dettes est donné au notaire sous
  trente jours. (Loi, 3.89 § 5, 5°)
- **C8.** Le roulement du vendeur lui est remboursé et il est appelé auprès de
  l'acheteur. La réserve reste à l'ACP. (Loi, 3.94 § 5)
- **C9.** Sous vingt lots, la comptabilité simplifiée suffit. À partir de vingt, le
  plan comptable normalisé est obligatoire. (Loi, 3.89 § 5, 15°)
- **C10.** Deux budgets sont votés chaque année : ordinaire et extraordinaire.
  (Loi, 3.89 § 5, 16°)

## 9. L'administrateur

- **S1.** Il ne voit que ce qu'il inscrit : ACP, personnes, titres. (PO)
- **S2.** Pour dépanner, il ouvre un accès motivé, limité dans le temps, visible de
  l'ACP et en lecture seule. (PO)
- **S3.** Il n'inscrit aucun titre à son propre nom. (Proposé)
- **S4.** Chaque inscription cite sa pièce et est annoncée aux copropriétaires.
  (Proposé)
- **S5.** Celui qui administre le serveur peut techniquement lire la base. On le
  dit aux ACP. (Proposé)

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
| Économie circulaire | Échanges, prêt d'objets, compétences, annonces, réservations |
| Énergie | Achats groupés, relevés |
| Objets connectés | Capteurs, compteurs |
| Travaux et prestataires | Devis, tickets, rapports, évaluations |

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
7. Les règles marquées « Loi » sont-elles exactes et complètes ?
