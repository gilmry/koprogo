# KoproGo, modèle de domaine

- **Statut** : signé par @gilmry le 2026-12-24, puis précisé le même jour par quatorze décisions du PO (D1 à
  D14, dans [validation.md](../conception/validation.md)) et par trois droits (T10, G3, S1). Le 2026-12-26,
  @gilmry a relu huit points : voir « Décidé par le PO le 2026-12-26 », ci-dessous. Le 2026-12-27, il a
  décidé qui relit quoi, et quand : voir le [tri en trois groupes](#qui-répond-et-quand). Aucun
  professionnel et aucun juriste n'a encore relu ces règles.
- **Date** : 2026-12-24
- **Objet** : le jumeau numérique d'une association de copropriétaires belge.

Chaque règle porte sa source :

- **PO** : décidée par @gilmry le 2026-12-24.
- **Décidé par délégation du PO** : tranchée le 2026-12-24 ou le 2026-12-25 par la session principale, à qui
  le PO a délégué ces choix. Celles qui touchent au droit ou aux comptes restent à confirmer. Depuis le
  2026-12-26, le PO les accepte comme base de travail.
- **Gardé par le PO le 2026-12-26** : décidée d'abord par délégation, puis relue et gardée par @gilmry.
- **Proposé** : ajoutée à la rédaction, acceptée avec la signature.
- **Proposé après la signature** : ajoutée ensuite, pour qu'une règle décidée puisse se
  calculer. Acceptée par délégation du PO le 2026-12-24. Chacune dit qui doit encore la confirmer,
  un comptable ou un juriste.
- **Loi** : lue dans le Code civil, Livre 3, version du 16 février 2026. Le détail
  et les sources sont dans [normes.md](normes.md). Lue ne veut pas dire relue : la
  question 22 du § 13 reste posée.

Partout dans ce modèle, « à confirmer par un juriste » ou « par un comptable » se lit selon le
[tri en trois groupes](#qui-répond-et-quand) du § 13, qui dit qui répond et avant quel moment.

**Décidé par le PO le 2026-12-26** :

- **Gardé** : qui prépare un titre ne le confirme pas (T10) ; vingt lectures et cinq précisions, dont la
  [matrice des rôles](../conception/matrice-des-roles.md#lectures-gardées-par-le-po) tient la liste ; la
  lecture des pièces des comptes, relevés bancaires compris, par le conseil, le commissaire et le comptable
  externe (T9, M22) ; un exercice clos ne se rouvre jamais, et la reprise se fige après une première clôture
  ou une vente confirmée (C8, C19) ; le remboursement d'un avoir (C19) ; la commande du serveur (S5).
- **Supprimé** : le délai imposé à un nouveau titre de syndic avant son premier constat (C8). Un syndic en
  fonction constate dès que son titre est inscrit.
- **Le reste des choix décidés par délégation** est accepté comme base de travail. Le PO ne les a pas validés
  un par un, et peut revenir sur chacun.
- **Réserves** : elles suivent depuis le 2026-12-27 le [tri en trois groupes](#qui-répond-et-quand). Points
  réservés le 2026-12-26, pour le juriste : quatre lectures (son propre vote, les appels d'un lot, l'adresse
  pour un recommandé, les participants sans successeur), la lecture des relevés bancaires et l'effacement d'une pièce ; pour le comptable : la lecture
  des relevés bancaires, l'exercice clos et la reprise figée.
- **Le passage au code n'est pas accordé.** Il demande un accord séparé.

**Décidé par le PO le 2026-12-27** :

- KoproGo aide à la conformité et ne la garantit pas. L'outil bloque, avertit ou aide : voir les
  [trois niveaux](#une-aide-pas-une-garantie).
- Un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre le dossier (M2, M3).
- Tout syndic sortant, échu, révoqué ou démissionnaire, lit le dossier pendant 90 jours après la fin de son
  mandat, pas au-delà. Déclarer la remise reste toujours possible (M3).
- L'effacement de ses données attend la remise du dossier (A5), à confirmer par l'ASBL avant toute donnée réelle.
- Une erreur découverte après une clôture ne rouvre pas l'exercice : une écriture corrective s'ajoute dans
  l'exercice ouvert (C19).

## 1. L'idée

L'ACP est souveraine. Elle possède son acte de base, ses lots, ses assemblées,
ses comptes et ses contrats. Personne d'autre ne possède de donnée de
copropriété. On n'y agit qu'à un titre reconnu, et chaque acte validé reste.

KoproGo n'a ni organisation cliente, ni abonnement. (PO)

### Une aide, pas une garantie

KoproGo est un outil d'aide à la conformité. Il ne garantit pas la conformité. (PO, 2026-12-27) Face à une
règle, il fait une de ces trois choses :

| Niveau | Quand | Ce que fait l'outil |
|---|---|---|
| **Bloquer** | La règle est claire et sourcée | Il l'applique, refuse l'acte si nécessaire et cite l'article |
| **Avertir** | La règle est incertaine, et l'acte pourrait être annulé ou une dette faussée | Il affiche : « Ce point n'est pas tranché, demandez l'avis d'un professionnel. » La personne décide, et l'outil en garde la trace |
| **Aide** | La règle est incertaine, sans conséquence grave | Une ligne dans l'aide, sans alerte |

(PO, 2026-12-27) Trois limites :

- Un avertissement ne remplace jamais une règle connue.
- Les alertes restent peu nombreuses. Le § 13 en tient la [liste fermée](#les-avertissements).
- Les obligations sur les données personnelles restent entières. Un avertissement ne les remplace pas.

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
  sortant qui a un lot reste copropriétaire. (Proposé) Le **second facteur** est exigé de
  l'administrateur, du syndic, et de tout titre qui valide, paie ou appelle, comme un comptable
  externe ou un délégué. Sans lui, on n'agit pas sous ce titre. Les autres peuvent s'en passer. Les
  gestes sensibles suivent A5. Un second facteur perdu se retire selon S5. (Décidé par délégation
  du PO)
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
- **T8.** Une société mandataire agit par une personne nommée dans le mandat, son représentant. Les autres
  personnes du cabinet n'agissent que par délégation. (Proposé) Un titre inscrit ne change pas de
  représentant : il se clôt, puis un nouveau titre, avec sa pièce, nomme l'autre personne (A1, T10). (Décidé
  par délégation du PO) Une fiche effacée ne reçoit aucun titre et ne représente personne (A5). (Décidé par
  délégation du PO)
  - **Quand le représentant part et que la société reste syndic**, la règle donne ceci. Son titre se clôt, avec une
    pièce. Un autre titre, avec sa pièce, nomme la nouvelle personne ; il peut prendre effet dès le lendemain, et
    l'ACP garde alors un syndic. Si ce titre manque, l'ACP est sans syndic en fonction dans KoproGo : M7
    s'applique, et aucun paiement ne part. La passation, la lecture de 90 jours et l'effacement retenu portent sur
    la personne partie (M3, A5). (Déduit de T8, M2, M4 et M6)
  - **Ce que la règle ne dit pas** : quelle pièce suffit pour nommer un autre représentant sans nouvelle décision de
    l'assemblée, et qui remet le dossier à la place de la personne partie. Pour la personne morale qui administre
    une autre personne morale, le Code des sociétés et des associations veut un successeur désigné en même temps
    ([article 2:55](https://ibr-ire.be/docs/default-source/fr/Documents/actualites/nouveau-CSA/Nouveau-CSA-compilation-textes.pdf),
    loi, lue dans une compilation). Rien trouvé qui l'étende au syndic d'une ACP. Limite de la 0.1.0 : aucun geste
    ne change le représentant d'un titre. (Décidé par délégation du PO)
- **T9.** Le comptable externe lit les pièces des comptes et les soldes de tous. Les autres pièces de
  gestion lui sont fermées. Il lit les décisions, pas les assemblées. (PO) Cette lecture comprend les
  relevés bancaires. (Gardé par le PO le 2026-12-26, à confirmer par un comptable et par un juriste) Une
  pièce de remboursement ne lui est pas ouverte (C19). (Décidé par délégation du PO, à confirmer par un
  comptable)
- **T10.** Toute personne qui reçoit un accès est inscrite par l'administrateur. Un titre
  préparé par un PV attend sa confirmation, et n'ouvre rien avant elle. De même, le syndic
  prépare une délégation et l'administrateur la confirme. Au bout de deux jours, l'ACP est
  prévenue de l'attente. (PO)
  - **Qui prépare ne confirme pas.** La personne qui a tenu la séance, déposé son PV ou la requête de
    convocation (G3), ou préparé la délégation, n'inscrit ni ne confirme le titre qui en naît. Un autre
    administrateur le fait ; au besoin, il est ajouté selon S5. (Gardé par le PO le 2026-12-26)
  - Déposer un jugement comme pièce n'est pas préparer un titre : un administrateur seul peut l'inscrire.
    (Décidé par délégation du PO)
  - Il en va de même d'un PV d'avant l'inscription de l'ACP, jusqu'au premier titre de syndic (B2).
    Ensuite, qui dépose un tel PV n'inscrit ni ne confirme le titre qui en naît. (Décidé par délégation du
    PO)
  - Le ROI n'ouvre pas de titre par lui-même. Un titre qu'il fonde (M10) s'inscrit comme tout titre, et
    qui a déposé le ROI suit la même limite que pour un PV antérieur. (Décidé par délégation du PO)
  - **Un titre préparé ne se retouche pas à la confirmation.** L'administrateur le confirme tel quel, ou ne le
    confirme pas. Un mandat de syndic de plus de trois ans est refusé (M1) : le titre se prépare à nouveau, et
    le texte du refus le dit. (Décidé par délégation du PO) Si la pièce elle-même dit plus de trois ans, le
    titre se prépare pour trois ans. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Le PV nomme une personne effacée depuis le vote** (A5), ou représentée par elle : son titre n'est pas
    préparé. Les autres titres du PV le sont. Si c'est le syndic désigné, l'ACP reste dans l'état d'avant :
    sans syndic, ou avec le syndic en place. (Décidé par délégation du PO)
  - **Titre de syndic né d'une assemblée : le jour, et qui a convoqué.** Qui l'inscrit d'après un PV dit le jour de
    l'assemblée et qui l'a convoquée : le syndic, les personnes de M7, ou un juge. L'administrateur lit les deux
    avant d'inscrire ou de confirmer. S'ils ont changé depuis sa lecture, rien ne s'inscrit et il relit. La trace
    les garde, avec la personne qui les a déclarés. Seul un administrateur les lit avec le titre. (Décidé par
    délégation du PO)
    - **Refus.** L'assemblée convoquée par un syndic, et tenue un jour où aucun syndic n'était en fonction, ne donne
      pas de titre : « assemblee_apres_le_mandat ». Le dernier jour du mandat passe. L'assemblée passe aussi si un
      autre syndic, même provisoire, était en fonction ce jour-là. Convoquée selon M7, ou par un juge ou la personne
      qu'il a nommée, elle passe (M8). C'est le jour de l'assemblée qui compte, pas celui du PV ni de son dépôt.
      Sans titre de syndic plus ancien, il n'y a rien à comparer. (Décidé par délégation du PO)
    - **« Convoquée par un syndic »** veut dire : par un syndic en fonction le jour de l'envoi. Un syndic échu ne
      convoque pas (M2). Une assemblée qu'il convoque après son dernier jour ne donne pas de titre, même si un autre
      syndic est en fonction le jour où elle se tient. (Déduit de M2)
    - **Une décision, un seul titre.** Un titre déjà inscrit d'après une décision n'est pas préparé une seconde fois
      quand le PV de cette assemblée est signé ou déposé ensuite. (Décidé par délégation du PO)

Trois accès existent hors titre en cours, tous bornés : le **lien signé**, qui donne
une seule pièce à un notaire ou à un prestataire, la **personne** qui consulte
ses propres données (Proposé), et l'**ancien copropriétaire**, qui relit son décompte
arrêté à la vente (C8). (Décidé par délégation du PO)

## 4. La vie d'un mandat

| État | Le mandataire peut |
|---|---|
| À venir | Rien |
| En cours | Ce que prévoit la nature du mandat |
| Échu | Remettre le dossier (M3), rien d'autre |
| Clos | Remettre le dossier (M3), rien d'autre |

- **M1.** Le mandat de syndic dure trois ans au plus. (Loi, 3.89 § 1er)
- **M2.** Un mandat de syndic échu ne donne plus aucun pouvoir, dès le lendemain de son dernier jour. Seule
  exception : remettre le dossier (M3). (PO, 2026-12-27) L'ACP est alors sans syndic : M7 et ses lectures
  s'appliquent. Aucun paiement ne part, même urgent, avant qu'un nouveau syndic, ou un syndic provisoire
  désigné par le juge (M8), soit en fonction. (PO, 2026-12-27)
  - **Ce qui s'arrête** : convoquer, tenir une séance, encoder, valider, payer, appeler, rembourser, clore,
    constater une vente et faire la reprise des comptes. Les délégations finissent avec le mandat. Le mandat
    direct d'un comptable externe continue (T4), sans aucun paiement (M7). (Déduit de M2, M7 et T4)
  - **Ce qui attend** : un paiement reçu entre-temps s'inscrit à sa vraie date, par une personne qui en a le
    pouvoir. Une ACP inscrite avec un mandat déjà échu attend un syndic pour sa reprise. (Déduit de M2)
  - **Alerte avant l'échéance.** Le syndic et les copropriétaires sont prévenus avant la fin du mandat. (PO,
    2026-12-27, pour l'alerte) Elle part 90 jours avant le dernier jour, ou à l'inscription d'un mandat
    plus court. Elle ne part pas si le titre du syndic suivant est déjà inscrit. Le lendemain du dernier
    jour, les copropriétaires sont prévenus que le mandat est échu. (Décidé par délégation du PO)
  - **Tenir l'assemblée avant le dernier jour.** Le mandat ne se prolonge pas jusqu'à l'assemblée suivante : il
    faut un renouvellement exprès. (Loi, 3.89 § 1er) L'alerte dit donc de tenir l'assemblée avant le dernier jour.
    Si le syndic prépare une assemblée qui tombe après, la préparation de la convocation montre la date de fin de
    son mandat. C'est une information : elle ne bloque rien et n'est pas un des avertissements du § 13. (Décidé
    par délégation du PO)
  - **Limite de la 0.1.0, assemblée tombée après le dernier jour.** Le syndic échu ne la tient pas dans KoproGo.
    Un autre syndic en fonction ce jour-là la tient, avec les pouvoirs de son propre titre (M5, M8). Sans syndic en
    fonction, personne ne la tient, et elle ne donne pas de titre (T10). Une nouvelle assemblée se convoque selon M7, ou le juge désigne un syndic
    provisoire (M8). (Décidé par délégation du PO)
  - **Assemblée tenue avant, PV signé pas encore déposé.** Un administrateur dépose ce PV comme preuve du titre
    qu'il donne, et un autre administrateur inscrit ce titre. Une fois en fonction, le nouveau syndic dépose le PV
    dans l'assemblée, sans préparer un second titre (T10). (Déduit de T10, S1 et G19)
  - **S'il a un lot**, il garde ses droits de copropriétaire (T3), et peut convoquer à ce titre selon M7.
    (Déduit de T3 et M7)
- **M3.** **Remettre le dossier** est un devoir, dans les trente jours de la fin du mandat. (Loi, 3.89 § 5,
  7°) Pour un mandat échu comme pour un mandat clos, la passation s'ouvre à la fin du mandat. (Déduit de M6)
  - **Syndic sortant** : celui dont le mandat est échu, révoqué ou fini par démission. La même règle vaut pour les
    trois. (PO, 2026-12-27) Un titre clos pour « erreur de saisie » n'ouvre aucune passation. Un syndic reconduit
    n'est pas sortant : si la même personne reprend un titre de syndic de l'ACP, sa passation non remise se ferme,
    et n'a plus à être déclarée. (Décidé par délégation du PO)
  - **Ce que cela permet** : lire la passation, voir ce qui manque, dire pourquoi un élément manque, puis
    déclarer la remise. Rien de ce qui suit la fin du mandat ne se lit. (Déduit de M6)
  - **Désigner une pièce, sans en déposer.** Pendant ses 90 jours, il peut désigner, pour un élément de sa remise,
    une pièce déjà au dossier et qu'il a le droit de lire. Il n'en dépose aucune. Une pièce qui manque se dépose par
    une personne qui en a encore le droit ; sinon, il explique. Après le 90e jour, il explique seulement. (Décidé par
    délégation du PO)
  - **Lire, 90 jours.** La lecture du dossier se ferme 90 jours après la fin du mandat. (PO, 2026-12-27, à confirmer
    par l'ASBL avant toute donnée réelle : question 3 du § 13) Les jours se comptent depuis le dernier jour du
    mandat, à l'heure de Bruxelles : le 90e se lit, le 91e non. L'arrivée d'un successeur n'y change rien. La
    remise déclarée ferme la lecture plus tôt. (Décidé par délégation du PO)
  - **Déclarer, sans limite.** La déclaration de remise reste toujours possible. (PO, 2026-12-27) Les trente jours
    sont le délai du devoir : passés, le retard s'affiche (M6).
  - **Après le 90e jour, avant la remise**, il voit la seule liste de ce qui manque : la sorte de chaque élément
    encore sans pièce ni explication, comme « contrats » ou « assurances », et la date limite passée. Il ne voit ni
    pièce, ni nom de pièce, ni élément déjà complet, ni explication déjà écrite. Il peut encore dire pourquoi un
    élément manque, puis déclarer la remise. (Décidé par délégation du PO)
  - **Remise incomplète après ce jour** : elle est refusée, et rien n'est déclaré. Le refus nomme la sorte de chaque
    élément qui manque et dit quoi faire : l'expliquer. Il ne rend aucun contenu et ne rouvre pas la lecture.
    (Décidé par délégation du PO)
  - **Une fois la remise déclarée**, il ne voit plus rien à ce titre. S'il a un lot, il garde ses droits de
    copropriétaire (T3). (Déduit de M6 et T3)
  - **L'effacement** de ses données attend la remise (A5).
- **M4.** Une ACP a au plus un syndic à la fois. (Proposé) L'assemblée peut lui
  adjoindre un syndic provisoire, pour une durée ou des fins déterminées. (Loi, 3.89
  § 7)
- **M5.** Changer de syndic, c'est clore un mandat et en ouvrir un autre. Aucune donnée ne bouge. Le nouveau
  voit toute l'histoire. (PO)
- **M6.** Le dossier complet est transmis sous trente jours au successeur ou, sans
  successeur, au président de la dernière assemblée. (Loi, 3.89 § 5, 7°)
  - **Remise.** Une remise refusée nomme chaque élément qui manque. Les pièces d'un élément se lisent avec
    leur nom ; pour le syndic sortant, tant que sa lecture est ouverte (M3). Le jour de la remise est gardé, et
    son retard se lit encore après. (Décidé par délégation du PO)
  - **Liste des participants, sans successeur.** La personne qui présidait la dernière assemblée, et qui
    reçoit le dossier, lit la liste des participants : noms, lots et parts. Ni adresse, ni courriel, ni
    téléphone. Cette lecture s'ouvre avec la passation qui la désigne et se ferme dès qu'un syndic est en
    fonction. Elle ne donne aucun autre pouvoir, ni aucune autre lecture que ce dossier. L'écran dit que les
    adresses n'y sont pas, et comment les obtenir : M21 pour poster une convocation, B9 pour qui a un lot.
    (Gardé par le PO le 2026-12-26, à confirmer par un juriste)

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
  à convoquer, pour cette seule assemblée et jusqu'au PV transmis. Si elle est aussi
  administratrice, elle ne confirme pas les titres nés de cette assemblée (T10). (Décidé par délégation du PO)
  - **Adresse pour un recommandé.** Sans syndic, la personne qui convoque au nom du conseil lit l'adresse
    postale des seules personnes à qui poster un recommandé pour cette assemblée. Le président de la
    dernière assemblée qui convoque selon M7 a la même lecture. Ni courriel, ni téléphone, ni adresse des
    autres destinataires. (Gardé par le PO le 2026-12-26, à confirmer par un juriste)
  - **Quand.** L'adresse apparaît une fois la convocation envoyée, jamais dans l'aperçu ni le brouillon.
    Elle disparaît quand l'assemblée est tenue ou annulée, ou dès qu'un syndic est en fonction. Une nouvelle
    convocation rouvre cette lecture pour ses propres destinataires, et pour eux seuls. (Gardé par le PO le
    2026-12-26)
  - **Trace.** Chaque lecture en laisse une : qui, quand, pour quelle assemblée. Elle ne contient pas
    l'adresse. Chaque personne dont l'adresse a été lue le voit, comme pour la liste des participants (B9).
    L'adresse n'est ni dans une annonce, ni dans la pièce de la convocation, ni dans l'export, ni dans un
    journal. (Gardé par le PO le 2026-12-26)
  - Un copropriétaire qui convoque au titre du cinquième des quotités (M7), ou après une requête (G3), passe
    par la liste des participants (B9). (Décidé par délégation du PO)
- **M8.** Un syndic provisoire désigné par un juge est inscrit sur présentation du jugement. (PO) Seul le
  juge le révoque. (Loi, 3.89 § 7) Son titre dit sa mission. (Proposé)
- **M9.** Le conseil de copropriété contrôle, il ne remplace pas le syndic. (PO)
  L'assemblée peut lui confier, aux deux tiers, des actes déterminés, pour un an.
  (Loi, 3.90 § 4)
- **M22.** Le rapport de contrôle est déposé par le conseil ou par le commissaire aux comptes, jamais par le
  syndic. (PO) Tous deux lisent les pièces des comptes, relevés bancaires compris. (Gardé par le PO le
  2026-12-26, à confirmer par un comptable et par un juriste) Celles de nature « remboursement » leur sont
  fermées (C19). (Décidé par délégation du PO)

## 5. La vie d'un acte

**Brouillon → Validé → éventuellement Annulé, ou Remplacé par un autre acte**

- **A1.** Un acte validé ne se modifie jamais. Cela vaut pour l'acte de base, les
  votes, les PV, les mandats et les comptes. (PO) Une pièce déposée à tort peut perdre son contenu, par la
  commande du serveur seule (S5). Restent son empreinte, sa date et la trace du geste. L'acte qu'elle
  prouvait reste et cite une pièce retirée. Une nouvelle pièce peut être déposée. (Décidé par délégation
  du PO, à confirmer par un juriste)
  - **Preuve rompue.** Quand la vérification des actes trouve une rupture, qui lit déjà cette preuve voit le
    rang, le type et la date de la première entrée touchée. Le type vient d'une liste fixe ; pour une pièce,
    c'est « pièce », sans sa nature. Le nom de l'acte ne se lit que si le titre du lecteur ouvre cet acte
    aujourd'hui, selon la même règle que pour l'ouvrir (C15 comprise). Sinon l'écran dit : « Votre titre
    n'ouvre pas cet acte. » Ce nom n'entre jamais dans la preuve. L'administrateur ne lit pas la preuve.
    (Décidé par délégation du PO)
- **A2.** On corrige par un second acte qui annule ou remplace. Les deux restent
  visibles. (PO) Un brouillon s'annule aussi, par la personne qui l'a encodé ou par le
  syndic. (Décidé par délégation du PO) Une charge payée se corrige par une note de crédit (C19).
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
  - **Code de moins de quinze minutes** : exigé pour chaque geste sensible. La liste du PRD (FR-003)
    fait foi. L'inscription simple d'une personne n'en est pas un. En font aussi partie : constater une
    vente, un autre transfert ou une correction, dire un constat sans suite, clore un titre, valider un
    acte de base, inscrire le mandataire d'un lot et demander l'effacement de ses données. (Décidé par
    délégation du PO)
  - **Tout courriel saisi par l'administrateur est « à confirmer » jusqu'à l'usage de son lien
    d'activation**, à l'inscription comme après. D'ici là, la fiche compte comme sans courriel : seuls
    le lien et son renvoi partent à cette adresse, le reste part sur papier (G2, S4). Un syndic
    s'inscrit avec un courriel, même à confirmer.
  - **Avant l'usage du lien**, l'administrateur ajoute, remplace ou retire le courriel, à la demande
    de la personne : motif, code de moins de quinze minutes, trace, annonce sur papier. Rien d'autre
    ne change dans la fiche. Remplacer ou retirer annule aussitôt l'ancien lien et efface l'ancien
    courriel. La première inscription ne demande ni ce motif, ni cette annonce.
  - **Adresse postale** : avant l'usage du lien, ou sans courriel, l'administrateur la corrige à la demande
    de la personne, par le même geste et aux mêmes conditions. Un geste change une seule chose. L'annonce
    sur papier part à l'ancienne et à la nouvelle adresse.
  - **Fiche d'un syndic**, ou du représentant d'une société syndic, dont le compte n'est pas ouvert : un
    courriel ajouté, remplacé ou retiré, par l'administrateur ou par la commande du serveur, est annoncé à
    tous les copropriétaires de chaque ACP où ce titre est inscrit. L'annonce ne montre pas le courriel. La
    première inscription n'est pas un ajout. (Décidé par délégation du PO)
  - **Fiche d'un administrateur** : aucun autre administrateur n'en change le courriel ni l'adresse, compte
    ouvert ou non. Seule la commande du serveur le fait (S5). La personne garde ses propres gestes sur son
    compte ouvert. (Décidé par délégation du PO)
  - **Après**, le compte est ouvert : seule la personne change son courriel et son adresse.
  - **Lien expiré** : la personne en demande un autre. Jamais confirmé, le courriel s'efface
    quatre-vingt-dix jours après sa saisie. Un renvoi du lien ne prolonge pas ce délai, un remplacement
    le recommence. La fiche reste, et l'administrateur peut saisir un autre courriel.
  - **Un courriel, une fiche** : si une autre fiche le porte, confirmé ou non, il est refusé.
    L'administrateur remplace ou retire d'abord celui de la fiche fausse. Les fiches ne se fusionnent
    pas. Une vente se confirme quand même : on vise la fiche existante si l'acheteur est la même
    personne et que cette fiche porte le nom du constat (C8), sinon il est inscrit sans courriel.
  - **Limite de la 0.1.0.** Un courriel ne sert qu'à une personne. Si deux époux le partagent, l'un des
    deux reste sur papier. (Ces huit points : décidé par délégation du PO)
  - **Un nom mal écrit** se corrige sur la fiche, par la commande du serveur seule, sur pièce (S5). Cela ne
    touche que l'orthographe. Les actes validés
    et les PV gardent le nom d'alors. Changer de personne n'est pas corriger un nom : c'est un constat
    (C8) ou un autre titre. (Décidé par délégation du PO)

  - **Courriel déjà pris** : l'administrateur ne l'apprend qu'en inscrivant une personne, sans lire à qui il
    est. L'écran propose de chercher la fiche existante, ou d'inscrire la personne sans courriel. Partout
    ailleurs, la réponse est la même pour tous : « Si ce courriel peut servir, un lien part. » (Décidé par
    délégation du PO)
  - **Homonymes** : quand la recherche rend plusieurs personnes du même nom, l'administrateur, et lui seul,
    lit la commune de chacune. Sans homonyme, elle est absente. Ni rue, ni code postal, ni courriel, ni
    téléphone, ni date de naissance. Même nom et même commune : l'écran dit de vérifier avec le syndic, sur
    la pièce, hors de l'écran. (Gardé par le PO le 2026-12-26)
    - **Avant d'inscrire une fiche.** Si une fiche porte déjà ce nom, sans tenir compte des majuscules, des accents
      ni des espaces, rien n'est inscrit d'abord. L'administrateur voit ce que rend la recherche, rien de plus. Il
      prend la fiche existante, ou confirme que c'est une autre personne. Un homonyme inscrit entre-temps est montré
      à son tour. (Décidé par délégation du PO)
    - **Trace.** Elle garde les identifiants montrés et la confirmation, sans aucun nom. (Décidé par délégation du
      PO)
  - **Effacement** : réussi, il ferme aussitôt toutes les sessions de la personne, sur tous ses appareils. Ses
    liens, ses codes et son second facteur ne servent plus. Tout se fait d'un seul coup, et la réponse est la
    dernière rendue. Refusé, il ne ferme rien. Rejoué après une restauration (S5), il ferme aussi les
    sessions. (Décidé par délégation du PO)
  - **« Réussi »** : l'effacement le répond une fois sûr de survivre à une panne. Si cette attente échoue,
    la réponse dit : « Votre effacement est peut-être déjà fait. Si vous ne pouvez plus vous connecter, il
    l'est. » (Décidé par délégation du PO)
  - **Ce qui retient un effacement** : un titre en cours. Être le mandataire désigné d'un lot (B3) le
    retient aussi, même sans en être titulaire. L'effacement passe au jour où la désignation d'un autre
    mandataire prend effet, ou une fois la désignation finie (B3). Un titre ou une désignation dont le jour
    d'effet est à venir le retient comme s'il était en cours. Représenter une société (T8) dans un titre en
    cours ou à venir le retient comme un titre à son nom ; une fois ce titre fini, ou une autre personne
    nommée à sa place, il passe. (Décidé par délégation du PO, à confirmer par un juriste)
    - **Syndic sortant**, échu, révoqué ou démissionnaire : il n'a plus de titre en cours, mais l'effacement attend
      qu'il ait déclaré la remise du dossier (M3). Ni un nouveau syndic en fonction, ni la fin de sa lecture au 90e
      jour ne le libèrent. (PO, 2026-12-27, à confirmer par l'ASBL
      avant toute donnée réelle) Pour une société, cela vaut pour la personne qui la représentait. (Déduit de T8)
    - **Le refus** dit laquelle des trois raisons joue : un titre, y compris de représentant ; une désignation
      comme mandataire d'un lot ; un dossier à remettre. Pour la troisième, il dit aussi que l'effacement passera
      une fois la remise déclarée. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Ce qui reste après un effacement** : réussi, la réponse le dit, avec la raison. Le nom écrit dans un
    PV reste : le PV est un acte validé (A1), et la question est posée au juriste. (Décidé par délégation du
    PO, à confirmer par un juriste)
  - **Un effacement est définitif.** Une fiche effacée ne reçoit plus ni courriel, ni adresse, ni nom
    corrigé, ni lien, ni titre, ni lot, ni désignation : mandataire, délégation, représentant, procuration,
    personne mise sur une liste, sauf celle des signataires d'un PV. Cela vaut à la préparation comme à la
    confirmation, et pour la commande du serveur (S5). Les actes passés gardent son identifiant. (Décidé par
    délégation du PO)
    - **Refus** : un geste qui la vise ainsi est refusé et rien ne change. La réponse dit que la fiche est
      effacée, et quoi faire. (Décidé par délégation du PO)
    - **La personne revient** : elle est inscrite de nouveau. C'est une fiche neuve, sans lien avec
      l'ancienne. (Décidé par délégation du PO)
    - **Recherche** : elle ne rend jamais une fiche effacée. (Décidé par délégation du PO)
    - **Constat qui cite une fiche effacée depuis** (C8) : il ne se confirme pas. Le syndic le remplace, et
      nomme la personne comme dans la pièce. (Décidé par délégation du PO)
    - **Avoir déjà dû** : il se rembourse encore (C19). C'est une dette passée, pas un titre ni une
      désignation. (Décidé par délégation du PO)
    - **Procuration encore valable** : elle ne sert plus si elle nomme une fiche effacée (G19). (Décidé par
      délégation du PO)
    - **PV signé qui nomme une personne effacée depuis le vote** : la signature passe, le PV et ses
      décisions restent valables. Seul le titre de cette personne n'est pas préparé, et la réponse le dit
      (T10). (Décidé par délégation du PO)
    - **Signataire d'un PV** (G13) : une personne effacée entre la séance et la signature du PV peut encore
      être citée comme signataire. C'est un fait passé, et cela ne lui donne rien. (Décidé par délégation du
      PO)
- **A6.** Un acte cite ce qui le fonde : une décision de l'assemblée, un acte
  authentique, un jugement, un contrat, ou un pouvoir que la loi donne au syndic.
  (Proposé)
- **A7.** Un jugement peut nommer, révoquer, annuler, réformer ou décider à la place de l'assemblée. Il
  s'inscrit avec sa pièce et produit les effets d'une décision. (Loi, 3.89 § 8 ; 3.92) Le syndic ou
  l'administrateur l'inscrit : un syndic ne bloque pas le jugement qui l'écarte. (PO) Une décision annulée
  ou réformée par un jugement est annoncée à tous les copropriétaires. L'annonce dit la décision et le
  jour du jugement, sans ouvrir sa pièce à qui ne peut pas la lire (C15). (Décidé par délégation du PO)
- **A8.** Une décision prise avant l'inscription de l'ACP se prouve par son PV, déposé comme
  pièce. Elle peut fonder un budget, un contrat, le montant de mise en concurrence (C12) ou un
  acte modificatif (B2), et se montre partout comme antérieure. Elle ne fonde ni une
  délégation, ni un pouvoir de valider, de payer ou d'appeler : il faut alors une décision
  prise dans KoproGo. Chaque inscription d'une telle décision est annoncée à tous les
  copropriétaires, avec ce qu'elle fonde et son PV : chacun peut réagir si elle est fausse.
  (Décidé par délégation du PO)

### Une saisie ratée au démarrage

Toute saisie validée du démarrage a un chemin de correction ou une limite écrite. À défaut d'une règle
propre, elle se corrige par une nouvelle inscription de même nature, qui cite celle qu'elle remplace, sa
pièce et un motif (A2). Un exercice clos n'en change jamais. (Gardé par le PO le
2026-12-26, à confirmer par un comptable) Pour les quotités et les titulaires, une écriture corrective
s'ajoute dans l'exercice ouvert (C19).

| Saisie | Chemin | Jusqu'à quand | Règle |
|---|---|---|---|
| Nom, situation, numéro ou dates de l'ACP | nouvelle inscription, annoncée à tous | toujours ; les documents déjà sortis restent | A2 |
| ACP inscrite en trop | aucun : elle reste, vide et sans syndic | limite de la 0.1.0 | A1 |
| Courriel ou adresse d'une personne | l'administrateur, puis la personne | avant, puis après l'ouverture du compte | A5 |
| Nom d'une personne, mal écrit | la commande du serveur corrige l'orthographe sur la fiche | toujours ; les actes validés et les PV gardent le nom d'alors | A5, S5 |
| Mauvaise personne, ou nature fausse | une autre fiche, puis son titre ou son lot corrigé | comme ce titre ou ce lot | A5, C8 |
| Lot, nature, quotités, total, date d'effet | le brouillon se corrige ; validé, un autre acte de base, même pièce, qu'un autre administrateur valide après le premier titre de syndic ; les titulaires restent | toujours, depuis le plus ancien exercice ouvert ; avant, par une écriture corrective | B2, C19 |
| Premiers titulaires, droits, parts | constat de correction | première clôture ou premier transfert du lot, puis transfert rectificatif et écriture corrective | C8, C19 |
| Titulaires oubliés sur un lot | l'administrateur les inscrit, annoncé à tous après le premier titre de syndic ; pour un lot ajouté à l'acte de base depuis ce titre, un constat du syndic ; aucun appel ne part avant | toujours | B2, C8 |
| Mandataire d'un lot | nouvelle désignation, sur l'écrit des titulaires, annoncée à chacun d'eux | toujours ; les appels déjà envoyés restent | B3 |
| Titre d'un syndic, d'un conseiller, d'un commissaire ou d'un comptable | le clore pour « erreur de saisie », puis inscrire le bon | toujours ; les actes faits sous ce titre restent | A1, T10 |
| Preuve du syndic | nouvelle preuve | toujours | M12 |
| Compte bancaire de l'ACP | nouveau compte, qui sert sept jours après | toujours | C1 |
| Début d'exercice | nouvelles règles | avant le premier appel ou la première charge ; ensuite, limite de la 0.1.0 | C20 |
| Clé, montant de mise en concurrence | nouvelles règles, à leur date | toujours ; une charge déjà validée suit C19 | C4, C12 |
| Reprise : date, soldes, fonds, dettes | nouvelle reprise | première clôture ou premier transfert confirmé ; ensuite, limite de la 0.1.0 | C8 |
| Budget antérieur | nouveau budget, même PV | avant son premier appel ; ensuite, la clôture corrige l'écart | A8, C19 |
| Contrat | nouveau contrat ; l'ancien ne fonde plus de charge | toujours ; les charges validées restent | A8, C11 |
| Pièce déposée à tort | la commande du serveur en efface le contenu ; la bonne se dépose à côté | toujours ; l'acte reste et cite une pièce retirée | A1, S5 |

(Ce tableau : décidé par délégation du PO)

## 6. L'acte de base et les lots

- **B1.** L'acte de base se valide si la somme des quotités des lots égale son
  total, quel qu'il soit : 1 000, 10 000 ou autre. (Loi, 3.85 § 1er)
  - Un brouillon s'enregistre même si la somme n'égale pas le total. Le produit calcule la somme et l'écart à
    l'enregistrement, jamais l'écran. L'écart se lit alors. (Décidé par délégation du PO)
  - **Acte à valider.** Un brouillon sans écart compte dans les confirmations en attente de chaque
    administrateur qui peut le valider (B2). Qui l'a écrit ou corrigé, et ne peut donc pas le valider, voit
    qu'il attend une autre personne. (Décidé par délégation du PO)
- **B2.** Il ne change que par un acte modificatif, qui cite sa pièce. (PO) Cet acte
  est authentique. Il suit une décision de l'assemblée, un jugement ou, avant la
  réception provisoire, le droit des premiers signataires. (Loi, 3.85 §§ 1er et 2) Il dit
  de quels lots viennent les lots nouveaux. (Décidé par délégation du PO)
  - **Lots nés d'une division** : leurs premiers titulaires sont ceux du lot divisé, avec les mêmes
    droits. Tout changement est un transfert. (Décidé par délégation du PO) Le mandataire reste le même.
    Corriger les premiers titulaires du lot divisé (C8) corrige aussi ceux des lots nés de lui. C'est refusé
    si l'un d'eux a déjà changé de mains. (Décidé par délégation du PO)
  - **Leurs comptes** : le solde, les appels et les paiements d'avant restent à l'ancien lot, au nom de son
    titulaire. Les charges ordinaires se partagent au jour de l'effet, entre l'ancien lot et les nouveaux,
    selon leurs quotités. (Décidé par délégation du PO)
  - **Attente et réunion** : un lot ne se divise pas tant qu'un constat l'attend. Apprise après la division,
    une vente se constate sur chaque lot né de lui, au plus tôt au jour de la division : limite de la
    0.1.0. Des lots ne se réunissent que s'ils ont les mêmes titulaires, avec les mêmes droits : sinon, un
    transfert d'abord. (Décidé par délégation du PO)
  - **Lot neuf, qui ne vient d'aucun autre** : dès qu'un premier titre de syndic a été inscrit, ses premiers
    titulaires passent par un constat de correction du syndic, que l'administrateur confirme (C8). L'écran
    le dit avant la validation de l'acte. Ce constat reste possible après une clôture. Avant ce titre,
    l'administrateur les inscrit. (Décidé par délégation du PO)
  - **Premier titre de syndic** : le premier inscrit pour l'ACP, provisoire compris, même clos depuis. Un
    titre à confirmer ne compte pas. (Décidé par délégation du PO)
  - **Qui écrit un acte ne le valide pas.** Après ce premier titre, tout acte de base est validé par une
    autre personne que celle qui a écrit ou corrigé son brouillon, même si seule la date d'effet change. Un
    autre administrateur le fait ; au besoin, il est ajouté selon S5. Cela vaut pour l'acte modificatif et
    pour l'erreur de saisie. Si tous ont touché au brouillon, l'un d'eux en écrit un nouveau et un autre le
    valide. (Décidé par délégation du PO)
  - **La pièce d'un brouillon.** Un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin : la
    pièce de nature « statuts », déposée par un administrateur, à ce titre. Sinon, il est refusé. Pour une
    erreur de saisie, la pièce de l'acte inscrit l'a déjà été. Qui valide l'acte lit cette pièce (S1).
    (Décidé par délégation du PO)
  - **Un numéro, un lot** : un numéro présent dans l'acte remplacé désigne toujours le même lot dans l'acte
    qui le remplace. Dire d'où vient un lot ne donne jamais ce numéro à un autre. Un lot réuni à un autre
    peut garder le sien. Si deux numéros étaient échangés, on corrige la nature et les quotités, puis les
    titulaires par un constat. (Décidé par délégation du PO)
  - **Erreur de saisie** : si l'acte inscrit ne dit pas ce que dit sa pièce, l'administrateur en inscrit un
    autre, avec la même pièce et un motif, sans décision ni nouvel acte authentique. Tous les
    copropriétaires en sont prévenus. Il vaut depuis le premier jour du plus ancien exercice ouvert. Les
    appels envoyés, les transferts confirmés et les votes restent. Un lot saisi en trop ne se retire plus dès
    qu'un montant est inscrit à son nom. (Décidé par délégation du PO)
    - **Exercices clos** : ils ne bougent pas. Si les quotités étaient mal recopiées, une écriture corrective
      rend ou réclame à chacun la différence (C19). (PO, 2026-12-27, à confirmer par un comptable)
    - **Exercices ouverts** : la clôture corrige la part ordinaire hors réserve. La part de réserve et les frais
      extraordinaires déjà appelés se corrigent par la même écriture corrective. (Décidé par délégation du PO, à
      confirmer par un comptable)
    - **Roulement** rendu et appelé à une vente déjà confirmée : il ne se recalcule pas, limite de la 0.1.0.
      (Décidé par délégation du PO, à confirmer par un comptable)
  - **Décision votée, acte pas encore inscrit.** Quand l'assemblée change les quotités ou la répartition des
    charges, le produit calcule sur l'acte de base inscrit. La décision se montre « votée, en attente de l'acte ».
    Tant que l'acte modificatif manque, un avertissement s'affiche avant l'envoi d'un appel (§ 13). (Décidé par
    délégation du PO, à confirmer par un juriste)
  - **États.** Un acte validé dit le jour de sa validation et la personne qui l'a validé, à qui lit cet acte
    (A3). Si sa date d'effet est à venir, il est « validé, pas encore en effet », et l'ancien acte vaut
    jusque-là. L'ancien devient « remplacé » le jour où le nouveau prend effet, ou à la validation si ce jour
    est déjà passé. (Décidé par délégation du PO)
  - **Titulaires et erreur de saisie** : dès qu'un premier titre de syndic a été inscrit pour l'ACP, même
    clos depuis, un lot qui a des titulaires les garde quand l'acte est corrigé, même s'il change de
    numéro. Il ne se retire pas sans dire quels lots le remplacent. Un lot né de la correction a les
    titulaires de son lot d'origine. S'ils sont autres, ou s'il n'a pas de lot d'origine, ils passent par
    un constat de correction du syndic, que l'administrateur confirme (C8). Avant ce premier titre,
    l'administrateur les inscrit, et tous les copropriétaires en sont prévenus. (Décidé par délégation du
    PO)
    - Un lot qui change de numéro reste le même lot, avec ses montants. (Décidé par délégation du PO)
    - Le lot qui en remplace un autre peut être déjà inscrit, s'il a les mêmes titulaires, avec les mêmes
      droits. Sinon, un constat corrige d'abord les titulaires. (Décidé par délégation du PO)
    - Pour un lot encore sans titulaire, ce constat reste possible après une clôture. (Décidé par
      délégation du PO)
    - Un lot dont les titulaires ont été constatés à part les garde quand ceux de son lot d'origine sont
      corrigés. (Décidé par délégation du PO)
- **B3.** Un lot en indivision ou démembré (usufruit, emphytéose, superficie, usage, habitation) désigne un
  seul mandataire. Sinon sa participation est suspendue. (Loi, 3.87 § 1er) L'administrateur l'inscrit, sur
  l'écrit des titulaires. (PO) S'il change après la convocation, le nouveau vote et la convocation reste
  valable. (Décidé par délégation du PO, à confirmer par un juriste) Chaque inscription d'un mandataire est
  annoncée à chaque titulaire du lot. L'administrateur ne s'inscrit jamais lui-même comme mandataire : un
  autre le fait (S3). (Décidé par délégation du PO) Une fiche effacée ne se désigne pas (A5). (Décidé par
  délégation du PO) Tant que cette désignation est en cours, les données du mandataire ne s'effacent pas
  (A5). (Décidé par délégation du PO, à confirmer par un juriste)
  - **Fin de la désignation.** Elle finit d'elle-même au jour d'effet d'un transfert ou d'une correction,
    dans trois cas : aucun de ceux qui l'ont donnée n'est encore titulaire ; un seul titulaire reste, sans
    droit partagé ; le mandataire était titulaire du lot et ne l'est plus. Sinon, elle ne change pas. Si le
    lot reste partagé, sa participation est suspendue jusqu'à une nouvelle désignation, et l'appel suit C5.
    (Décidé par délégation du PO, à confirmer par un juriste) Une désignation finie ne reprend jamais, même
    si un ancien titulaire revient : il en faut une nouvelle. (Décidé par délégation du PO)
  - **Limites de la 0.1.0.** Un mandataire sans titre dans l'ACP n'y a aucun accès (T1) : être désigné n'en
    ouvre pas. Un mandataire ne renonce pas dans le produit : les titulaires en désignent un autre. (Décidé
    par délégation du PO, à confirmer par un juriste)
- **B4.** En cas d'usufruit, les titulaires répondent ensemble des charges.
  (Loi, 3.86 § 3)
- **B5.** Chaque lot dit s'il est une cave, un garage ou un parking : la loi ne les
  compte pas dans les seuils de vingt lots. (Loi, 3.89 § 5, 15° ; 3.90)
- **B11.** Il y a deux seuils de vingt lots. Pour les comptes et le conseil, on exclut
  caves, garages et parkings. Pour les associations partielles, on compte tout. Les
  nombres viennent de l'acte de base, jamais d'une saisie. (Loi, 3.84 ; 3.89 § 5, 15° ;
  3.90 § 1er)
  - **Associations partielles.** L'acte de base ne peut en prévoir qu'à partir de vingt lots, tous comptés.
    (Loi, 3.84) En dessous, un acte saisi avec elles est refusé, et le refus le dit : l'acte s'inscrit sans
    elles (B6). À partir de vingt lots, l'acte qui en crée est refusé aussi : limite de la 0.1.0. (Décidé par
    délégation du PO)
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
  - Avant la demande, l'écran dit : « Votre demande sera inscrite. Les personnes de la liste la verront. »
    (Décidé par délégation du PO)
- **B10.** Une ACP vit, puis est en liquidation, puis close. La destruction de
  l'immeuble ne suffit pas à la dissoudre. (Loi, 3.97 ; 3.98)

## 7. L'assemblée générale

- **G0.** Une assemblée ordinaire se tient chaque année, dans la période du ROI. Une
  autre se tient en cas d'urgence. (Loi, 3.87 § 2)
- **G1.** Convocation quinze jours avant au moins, sauf urgence. (Loi, 3.87 § 3)
- **G2.** Par recommandé, sauf accord individuel, explicite et écrit. (Loi, 3.87 § 3)
  Le copropriétaire dépose lui-même son accord. Sans courriel, il est inscrit sans compte
  et reçoit tout sur papier. (PO) Un courriel à confirmer ne compte pas encore
  (A5). Confirmé, il ne vaut pas accord : tant que la personne n'a pas déposé le sien, sa
  convocation part par recommandé. (Décidé par délégation du PO)
  - **Refuser ou retirer son accord** se fait sans pièce. Le jour et l'auteur sont gardés. Cela vaut pour les
    envois suivants ; une convocation déjà partie reste valable. L'accord, lui, garde sa preuve écrite.
    (Décidé par délégation du PO ; la loi ne demande un écrit que pour accepter, 3.87 § 3, et ne dit rien du
    retrait : à confirmer par un juriste)
- **G3.** Un cinquième des quotités peut exiger une assemblée. La requête va au syndic par
  recommandé. Il convoque sous trente jours, sinon un cosignataire convoque. (Loi, 3.87
  § 2) Un copropriétaire signataire dépose lui-même la requête signée. S'il convoque
  ensuite, c'est sur les points de la requête, et sur eux seuls. (PO)
  - **Trente jours** courent de la réception de la requête par le syndic. (Loi, 3.87 § 2) Le produit montre ce
    délai au syndic comme une échéance, et aux signataires le jour où l'un d'eux pourra convoquer. (Décidé par
    délégation du PO)
  - **Nommer les cosignataires.** La personne demande d'abord la liste des participants (B9). Aucune autre
    recherche de personnes ne lui est ouverte. Si elle a déjà la liste, elle ne la redemande pas pour la même
    requête. Un nom inconnu et un nom étranger à l'ACP reçoivent le même refus, sans dire lequel des deux.
    (Décidé par délégation du PO)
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
  - La loi veut dans le PV le nom de ceux qui ont voté contre ou se sont abstenus. Elle n'y demande pas les
    votes blancs et nuls. (Loi, 3.87 § 10)
  - Un bulletin blanc ou nul n'est pas une abstention : la loi distingue les trois. (Loi, 3.87 § 8) Il se note
    donc à part, « Blanc ou nul », à côté de « Pour », « Contre » et « S'abstient ». Le PV ne nomme personne pour
    cela, et le résultat est le même. (Décidé par délégation du PO)
  - Pour noter d'un coup les lignes encore vides, trois choix seulement : « Pour », « Contre » et « S'abstient ». « Blanc
    ou nul » se note ligne par ligne. (Décidé par délégation du PO)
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
  avec sa pièce. (Proposé) Ce délai vise les votes. Il ne rend pas exacte une dette mal calculée ou inscrite à
  la mauvaise personne. ([normes.md, § 7](normes.md#7-recherches-du-27-décembre-2026))

- **G16.** L'unanimité se compte sur les voix de **tous** les copropriétaires, absents
  compris. Les autres majorités se comptent sur les voix émises. (Loi, 3.87 § 8 ;
  3.88 § 3)
- **G17.** Le quorum se constate une fois, à l'ouverture. La majorité se calcule avec
  ceux qui sont là **au moment du vote**. Un départ change donc la seconde, jamais le
  premier. (Loi, 3.87 §§ 5 et 8) L'arrivée d'un retardataire se note comme un départ. Une
  erreur de séance se corrige avant le PV signé, et la trace reste. Si la présence à
  l'ouverture était fausse, le quorum est recalculé, et sans quorum les votes tombent.
  (PO pour la correction ; l'effet est décidé par délégation du PO)
  - **Corriger la présence à l'ouverture.** Le produit montre d'abord l'effet, sans rien inscrire : le quorum
    et les votes qui tombent. La personne qui tient la séance confirme ensuite. La présence se corrige à
    nouveau jusqu'au dépôt du PV signé. (Décidé par délégation du PO)
  - **Si le quorum revient.** Les bulletins notés sont gardés, même quand les votes tombent. Le quorum revenu,
    les votes se recalculent avec eux. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Corriger une heure** d'arrivée ou de départ suit le même chemin, avec un motif. Chaque vote se recalcule
    avec ceux qui étaient là à ce moment. Le bulletin d'une personne qui n'y était pas ne compte plus. Une
    personne qui y était, sans bulletin noté, n'a pas voté : son bulletin peut encore se noter. (Décidé par
    délégation du PO)
  - **Ce qui reste.** Une présence, une heure ou un vote corrigé garde l'ancienne valeur, avec le motif, le
    jour et l'auteur. Pour un vote, c'est l'ancien résultat. La personne qui tient la séance les relit
    jusqu'au PV transmis. Ensuite, chacun lit ce que dit le PV (G12). (Décidé par délégation du PO)
  - **PV déjà rédigé.** Une correction, avant la signature, périme le PV rédigé. Il se rédige de nouveau, puis se
    signe : une signature donnée sur l'ancien texte ne compte pas pour le nouveau. Le PV signé
    sur l'ancien texte est refusé au dépôt. Une fois le PV signé déposé, aucune erreur de séance ne se
    corrige plus. (Décidé par délégation du PO, à confirmer par un juriste si un signataire est parti)
- **G18.** L'assemblée est présidée par un copropriétaire. Le secrétaire est désigné à
  l'ouverture. (Loi, 3.87 §§ 5 et 10)
- **G19.** Une procuration nomme son mandataire et vaut pour une assemblée, et pour la seconde si le quorum
  manque. Une procuration notariée peut durer. (Loi, 3.87 § 7) Le nom du mandataire suffit : il n'a pas
  besoin de compte. La personne qui tient la séance dépose les procurations et le PV signé. (PO) Une
  procuration encore valable qui nomme une fiche effacée (A5) ne sert plus : personne ne vote par elle, et
  le mandant en donne une autre. (Décidé par délégation du PO)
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
  D'ici là, l'ancien reste en usage. (Décidé par délégation du PO) Un premier compte mal saisi ne fait
  pas exception. Limite de la 0.1.0 : l'écran conseille de ne rien
  appeler pendant ces sept jours. Un appel déjà parti se renvoie ensuite (C3). (Décidé par délégation
  du PO)
- **C2.** La réserve est due au plus tard cinq ans après la réception provisoire. Chaque année,
  elle reçoit au moins 5 % des charges ordinaires de l'exercice précédent. L'assemblée peut y
  renoncer aux quatre cinquièmes. (Loi, 3.86 § 3)
  - **Base.** Les charges ordinaires (C13) validées de l'exercice qui précède celui du budget,
    qu'elles soient payées ou non. (Loi pour l'exercice précédent ; C19 pour « validées ») Le
    minimum s'arrondit au centime du dessus. (Proposé après la signature, accepté par délégation du PO,
    à confirmer par un comptable)
  - **Reprise.** Elle demande les charges ordinaires de l'exercice précédent, avec leur pièce.
    (Décidé par délégation du PO, à confirmer par un comptable) Faite en cours d'exercice, elle
    demande aussi celles de l'exercice entamé, d'avant la reprise : le budget suivant en a besoin.
    (Proposé après la signature, accepté par délégation du PO, à confirmer par un comptable)
  - **Repli.** Si ce montant n'existe pas, ou manque, le produit prend 5 % des charges ordinaires du
    budget proposé. L'écran dit que c'est un repère et non le minimum légal. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - Si l'exercice précédent n'est pas fini le jour où le budget est proposé, le produit prend le
    dernier exercice fini, et dit lequel. (Proposé après la signature, accepté par délégation du PO,
    à confirmer par un comptable)
  - Une ACP neuve n'a pas encore cette obligation : la loi lui laisse cinq ans. Le produit montre le
    repère, sans signaler de manquement. (Loi, 3.86 § 3) L'exercice qui contient le cinquième
    anniversaire de la réception provisoire est le premier où un manquement est signalé. (Décidé par
    délégation du PO, à confirmer par un juriste)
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
- **C5.** On réclame à chacun sa part, jamais le total. (Proposé) Pour tout lot à plusieurs titulaires, en
  indivision ou en usufruit par exemple, l'appel est au nom du mandataire (B3), à défaut du premier
  titulaire inscrit. Cela dit à qui l'appel s'adresse, pas qui doit la somme : B4 ne change pas. (Décidé par
  délégation du PO, à confirmer par un juriste) L'ordre des titulaires inscrits est celui du jour depuis
  lequel chacun est titulaire de ce lot sans interruption ; le même jour, l'ordre des noms dans
  l'inscription. Qui reste titulaire garde donc son rang quand un autre vend ou que sa part change ; qui
  vend tout puis rachète repart à la fin. Si le constat et la confirmation donnent les noms dans un ordre
  différent, celui de la confirmation compte ; les noms se comparent toujours comme un ensemble (C8). À la
  correction des premiers titulaires, qui reste garde son rang et passe avant les nouveaux. Le serveur garde
  cet ordre, et un lot rend ses titulaires dans cet ordre. (Décidé par délégation du PO)
- **C6.** Tout contrat entre l'ACP et le syndic ou ses proches exige l'accord
  préalable de l'assemblée. (Loi, 3.89 § 5, 13°)
- **C7.** Avant la vente d'un lot, six informations sont données sous quinze jours, sur
  simple demande. À l'acte ou au décès, quatre relevés sont donnés au notaire sous trente
  jours. (Loi, 3.89 § 5, 5° ; 3.94 §§ 1er et 2) Le lien remis au notaire vit trente jours au
  plus. (Décidé par délégation du PO)
  - **Élément à compléter.** Chaque information est donnée par un montant, une pièce ou une explication. Le
    syndic complète ce qui manque dans le dossier de la vente, que la demande vienne du notaire, d'un
    intermédiaire ou du copropriétaire. Il n'a pas à créer un lien de notaire pour cela. Remis sans lien, à
    un intermédiaire ou au copropriétaire, le dossier est donné au jour que le syndic dit, une fois que rien
    n'y manque. Au notaire, il se donne par le lien. (Décidé par délégation du PO) Compléter le dossier ne
    change pas un lien déjà créé : le notaire reçoit le complément par un nouveau lien. Le dossier garde qui
    l'a complété et quand. (Décidé par délégation du PO)
  - **Retard.** L'échéance s'affiche au syndic. Le retard se lit aussi chez qui lit déjà les dates de ce
    dossier, et chez personne d'autre. (Décidé par délégation du PO)
- **C8.** À la vente, la part du lot dans le roulement est remboursée au vendeur et appelée
  auprès de l'acheteur. La réserve reste à l'ACP. (Loi, 3.94 § 5)
  - **Base.** Cette part se calcule sur le **roulement permanent**, selon les quotités du lot :
    le roulement qui reste après la dernière clôture ou, à défaut, celui de la reprise, plus ce
    qui a été appelé depuis pour l'augmenter. Elle ne contient jamais l'écart d'un exercice non
    clos. (Décidé par délégation du PO, à confirmer par un comptable) Elle ne contient pas non
    plus une avance pour des travaux, ni l'argent reçu sans lot depuis la dernière clôture. Une
    somme appelée pour augmenter le roulement permanent est décidée comme telle par l'assemblée,
    et n'entre dans aucun écart. (Proposé après la signature, accepté par délégation du PO,
    à confirmer par un comptable)
  - **Entre deux exercices.** Si le lot se vend après la fin d'un exercice et avant sa clôture, la
    base est la même. L'écart de l'exercice fini revient au vendeur à la clôture, une seule fois.
    (Décidé par délégation du PO, à confirmer par un comptable)
  - **Reprise en cours d'exercice.** Elle dit deux montants : le roulement du jour et, dedans, le
    roulement permanent, lu dans les derniers comptes approuvés. (Décidé par délégation du PO, à
    confirmer par un comptable) Leur différence est l'écart d'avant la reprise. À la première
    clôture, il est rendu ou réclamé selon les quotités, à qui avait le lot le jour de la
    reprise. (Proposé après la signature, accepté par délégation du PO, à confirmer par un comptable)
  - **Corriger la reprise.** Une nouvelle reprise la remplace. Limite de la 0.1.0 : elle ne se corrige plus
    dès qu'un exercice est clos ou qu'un transfert est confirmé. (Gardé par le PO le 2026-12-26, à confirmer
    par un comptable) Corriger les premiers titulaires n'est pas un transfert : cela ne la fige pas. (Décidé
    par délégation du PO, à confirmer par un comptable) Sa date n'est jamais après celle d'un appel, d'une
    charge ou d'un paiement déjà inscrit : ils compteraient deux fois. (Décidé par délégation du PO)
  - **La reprise d'abord.** Un transfert se constate sans elle, mais ne se confirme qu'une fois la reprise
    inscrite, même à zéro. Le refus le dit. Une ACP neuve inscrit une reprise à zéro : une vente n'y rend
    et n'y appelle alors aucun roulement. (Décidé par délégation du PO) Un exercice ne se clôt pas non
    plus sans elle : elle ne pourrait plus s'inscrire ensuite, et plus aucun transfert ne se
    confirmerait. (Décidé par délégation du PO)
  - **Deux jours.** Le roulement et le changement de solde se jouent au jour de l'acte. Les charges
    ordinaires se partagent au jour de la jouissance (C13). Le décompte montre les deux dates.
    (Proposé après la signature, accepté par délégation du PO, à confirmer par un juriste)
  - Le syndic constate l'acte de vente avec sa pièce, et l'administrateur confirme le nouveau
    titulaire du lot. (PO) L'administrateur n'inscrit seul que les premiers titulaires d'un lot. Pour un lot
    ajouté à l'acte de base, neuf ou né d'une correction, B2 dit quand il ne le peut plus. Dès que le lot en a, en ajouter,
    en ôter ou en changer un passe par un constat du syndic : vente, autre transfert, ou correction des
    premiers titulaires. (Décidé par délégation du PO)
  - **Mandataire du lot.** Un transfert ou une correction peut finir sa désignation, au jour d'effet et non
    au jour de la confirmation (B3). (Décidé par délégation du PO, à confirmer par un juriste)
  - **Titulaires oubliés.** Après le premier titre de syndic, l'administrateur inscrit encore seul les
    titulaires d'un lot qui n'en a jamais eu, s'il était déjà dans l'acte de base avant ce titre. Tous les
    copropriétaires en sont prévenus. (Décidé par délégation du PO)
  - **Qui constate ne confirme pas.** La personne qui a inscrit un constat ne le confirme pas, quels que
    soient ses titres au moment de confirmer. Cela vaut aussi pour qui a inscrit une version remplacée de ce
    constat, ou l'a dit sans suite. Un autre administrateur confirme ; au besoin, il est ajouté selon S5.
    (Décidé par délégation du PO) Pour une société, c'est la personne qui a agi qui compte. (Déduit de T8)
  - **Les personnes du constat.** Le constat nomme chaque acquéreur ou titulaire : sa fiche, s'il est déjà
    copropriétaire dans l'ACP, sinon le nom et l'adresse lus dans la pièce. La confirmation reprend ces
    personnes. Toute autre personne, en plus, en moins ou à la place, est refusée : le syndic remplace le
    constat. Pour un nom sans fiche citée, la fiche rattachée, nouvelle ou existante, porte ce nom. Une fois
    la confirmation faite, le syndic voit la fiche retenue parmi les titulaires du lot. (Décidé par
    délégation du PO)
    - Majuscules, accents, espaces, traits d'union et apostrophes ne comptent pas dans cette comparaison.
      (Décidé par délégation du PO)
    - **Courriel** : si le constat en donne un, la fiche confirmée porte le même, ou aucun. Un autre courriel
      est refusé, comme une autre personne, et le syndic remplace le constat, au besoin sans courriel. Les
      majuscules ne comptent pas. Si le constat n'en donne pas, une fiche inscrite depuis ce constat n'en
      porte pas à la confirmation. Il s'ajoute ensuite selon A5. (Décidé par délégation du PO)
    - **Fiche au nom mal écrit** : son nom se corrige d'abord (S5), ou la personne est inscrite sur une autre
      fiche, sans courriel (A5). Si c'est le constat qui est mal écrit, le syndic le remplace. (Déduit de A5
      et S5)
    - **Mauvaise fiche retenue, alors que l'acte est juste** : un transfert rectificatif, avec la même pièce,
      prend effet au jour de son constat. Il suit les règles de tout constat. (Décidé par délégation du PO)
    - **Fiche effacée** : elle ne se cite pas, ni au constat, ni à la confirmation (A5). (Décidé par
      délégation du PO)
  - **Corriger les premiers titulaires.** Le syndic envoie un constat de cette nature, avec pièce et motif.
    L'administrateur le confirme, comme une vente. La correction vaut depuis la première inscription : la
    bonne personne prend la place de l'autre. Elle corrige aussi les droits et les parts. (Décidé par
    délégation du PO, à confirmer par un comptable)
    - **Ce qui passe à elle** : le solde de départ, le roulement permanent, les appels et les charges.
      Rien n'est rendu ni réclamé au titre du roulement. (Décidé par délégation du PO, à confirmer par un
      comptable)
    - **Ce qui reste** : ce qu'une personne a réellement payé ou reçu reste à son nom. Si la dette est
      partie, son paiement devient un avoir. Les votes et les actes validés restent. Les deux personnes
      sont prévenues. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Qui a payé ?** Avant de rembourser cet avoir, le syndic regarde de quel compte l'argent est venu.
      Un paiement inscrit au mauvais nom se corrige selon C16. Sinon la bonne personne paierait deux
      fois. L'avoir se rend selon C19. (Décidé par délégation du PO)
    - **Plusieurs titulaires.** Si la personne à qui les appels s'adressent (C5) reste titulaire, aucun
      montant ne bouge et elle le reste. Sinon, tout passe à celle qui la remplace selon C5. Un mandataire
      retiré des titulaires perd aussi ce rôle. (Décidé par délégation du PO)
    - **Jusqu'à quand.** Elle est refusée dès qu'un exercice est clos ou qu'un transfert de ce lot est
      confirmé. Avant, elle peut se refaire. (Décidé par délégation du PO, à confirmer par un comptable)
      Pour un lot inscrit plus tard, seul compte un exercice clos depuis son inscription. (Décidé par
      délégation du PO)
    - **Ensuite, limite de la 0.1.0.** Un transfert rectificatif, comme pour un mauvais acheteur, inscrit
      la bonne personne au jour de son acte ou, si cet acte n'est pas après la reprise, au jour du
      constat. Le roulement change alors de main. (Décidé par délégation du PO) Le solde de départ, les
      charges et les appels d'avant passent à elle par une écriture corrective (C19). Si le lot a changé de
      mains depuis la reprise, ils ne passent pas : ils se règlent entre les personnes. (Décidé par délégation du
      PO, à confirmer par un comptable)
    - **Pendant l'attente.** Une correction à confirmer retient la clôture (C20) et tout transfert du même
      lot. (Décidé par délégation du PO)
    - **Ce que lit la personne remplacée.** Sans autre titre, elle n'a plus accès à l'ACP. Elle lit ses
      paiements et son avoir dans « toutes mes données », et rien d'autre. (Décidé par délégation du PO)
    - **Ce que lit l'administrateur.** La pièce et les bons titulaires, jusqu'à sa confirmation. Pas le
      motif : seul le syndic le relit. (Décidé par délégation du PO)
    - **Le jour de la première inscription.** Le constat de correction le porte. Le produit le calcule,
      personne ne le saisit. L'administrateur le lit avec la pièce et les titulaires, jusqu'à sa confirmation,
      et ne le retape pas. S'il est envoyé et qu'il diffère, la confirmation est refusée. (Décidé par
      délégation du PO)
  - **Depuis quand.** Les premiers titulaires portent tout depuis la reprise, et les charges datées
    d'avant elle, quelle que soit la date d'effet saisie. Pour un lot créé ensuite, c'est depuis l'effet
    de l'acte qui le crée (B2). Aucun appel ne part tant qu'un lot n'a pas de titulaire. (Décidé par
    délégation du PO)
  - **Limite de la 0.1.0, sans syndic en fonction.** Personne ne constate une vente. Elle se constate une
    fois un syndic, même provisoire, en fonction. Elle vaut au jour de l'acte.
    (Décidé par délégation du PO, à confirmer par un juriste)
  - **Corriger un constat.** Avant cette confirmation, le syndic peut envoyer un nouveau constat, qui
    remplace le précédent. L'ancien reste dans la trace (A2). L'administrateur ne confirme que le
    dernier : confirmer un constat remplacé est refusé. Vendeur et acheteur sont prévenus à la
    confirmation. (Décidé par délégation du PO) Après elle, l'acte est validé et ne se modifie pas
    (A1).
  - **Constat sans suite.** Avant la confirmation, le syndic peut aussi le remplacer par un constat « sans
    suite », avec un motif. Plus rien n'est à confirmer, et la clôture n'attend plus (C20). La vente reste
    ouverte : un nouveau constat reste possible. (Décidé par délégation du PO)
  - **Acte appris après une clôture.** Il se constate et se confirme quand même, et l'acheteur est
    titulaire au jour de l'acte. (Décidé par délégation du PO) L'exercice clos ne change pas. Ce que
    l'acheteur devait pour cet exercice, selon C13, passe du vendeur à lui par une écriture corrective
    (C19). (PO, 2026-12-27, à confirmer par un comptable) Le vendeur et l'acheteur arrivent ainsi au même solde
    que si la vente avait été connue à temps. Dans les exercices ouverts, les appels et le partage suivent C13.
    Le roulement permanent change de main une seule fois : l'écriture va dans le plus ancien exercice ouvert
    et cite la date de l'acte. Cela vaut aussi quand la jouissance et l'acte tombent dans deux exercices.
    (Décidé par délégation du PO, à confirmer par un juriste et par un comptable)
  - **Charge datée d'un exercice clos, inscrite dans un exercice ouvert (C19).** Elle suit C13 à sa vraie
    date ou sur sa vraie période, même si elle est d'avant ce premier jour. Une note de crédit suit la
    charge qu'elle corrige (C19). (Décidé par délégation du PO, à confirmer par un comptable)
  - **Acte daté du jour de la reprise ou d'avant.** Il est refusé : l'acheteur est alors le premier
    titulaire, inscrit ou corrigé comme tel. La confirmation revérifie toutes les dates : si la reprise a
    été corrigée et tombe désormais ce jour-là ou après, même refus qu'au constat. (Décidé par délégation
    du PO)
  - **Dans l'ordre des actes.** Un transfert daté d'avant le début de la détention en cours est refusé.
    (Décidé par délégation du PO) Un acte plus ancien, oublié, ne s'inscrit donc plus, même par une écriture
    corrective : limite de la 0.1.0, réglée entre les personnes. Pour les premiers titulaires, c'est
    la date de la reprise qui compte ou, pour un lot créé ensuite, l'effet de l'acte qui le crée. (Décidé par délégation du PO)
  - **Assemblée inscrite après le constat.** Si elle s'est tenue entre le compromis et l'acte (C13), le
    constat ne dit rien de la procuration pour elle. La confirmation est refusée et nomme l'assemblée par
    son jour. Le syndic remplace le constat. Toute autre assemblée ne bloque pas. (Décidé par délégation
    du PO)
  - **Mauvais acheteur ou mauvais droits, après la confirmation.** Le syndic constate un nouveau
    transfert sans compromis, avec l'acte rectificatif comme pièce, et l'administrateur le confirme.
    Il part des titulaires inscrits et prend effet au jour de cet acte rectificatif, comme tout
    transfert. Les votes d'avant ce jour restent. (Décidé par délégation du PO, à confirmer par un juriste)
    Les charges et les appels depuis l'acte d'origine passent à la bonne personne, par une écriture corrective
    (C19). Si la personne à qui les appels s'adressent (C5) reste titulaire, aucun montant ne bouge. (Décidé par
    délégation du PO, à confirmer par un juriste et par un comptable)
  - **Vente confirmée avec une erreur** sur la date de l'acte, le compromis, la jouissance ou la procuration. Le
    transfert confirmé ne se modifie pas (A1). Le syndic constate la correction, avec la pièce et un motif. Un
    administrateur la confirme, avec les mêmes limites que pour tout constat. Les montants changent par une
    écriture corrective (C19). (PO, 2026-12-27, pour l'écriture ; le chemin est décidé par délégation du PO, à
    confirmer par un comptable)
    - **Ce qui reste** : les titulaires, les votes et les actes déjà faits. La bonne date se lit à côté de
      l'ancienne. (Décidé par délégation du PO, à confirmer par un juriste)
    - **Dates admises** : après la reprise, après le transfert précédent du lot et avant le suivant. Sinon, la
      correction est refusée. (Décidé par délégation du PO)
    - **Pendant l'attente**, elle retient la clôture (C20) et tout transfert du même lot. (Décidé par délégation
      du PO)
    - **Ce que lit l'administrateur** : les personnes, la pièce, les dates inscrites et les bonnes dates, et si une
      procuration change, par oui ou non. Aucun montant, ni le motif, ni l'aperçu du calcul, ni un avertissement
      affiché au syndic. Cette lecture finit à la confirmation (S1). (Décidé par délégation du PO)
    - **Ce qu'elle ne change pas** : une personne, un lot ou une part. Un constat « sans suite » libère l'attente.
      (Décidé par délégation du PO)
    - **Aucun exercice clos touché** : pas d'écriture corrective. Les comptes ouverts se recalculent avec les bonnes
      dates. (Décidé par délégation du PO, à confirmer par un comptable)
  - **Le vendeur** qui n'a plus de lot lit encore son seul décompte. Le reste de l'ACP lui est
    fermé. (Décidé par délégation du PO) Son solde reste le sien, à part de celui du nouveau
    titulaire. S'y ajoutent encore ses paiements, ses remboursements et, à la clôture, son écart
    (C19). (Décidé par délégation du PO, à confirmer par un comptable) S'y ajoute aussi un appel
    pour des frais extraordinaires que la loi laisse à sa charge (C13).
  - **L'acheteur** part de zéro pour ce lot, au jour de l'acte. La part du roulement qu'on lui
    appelle s'en déduit aussitôt : c'est sa dette la plus ancienne pour ce lot. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - **Un appel ordinaire parti trop tard au nom du vendeur.** Envoyé le jour de l'acte ou après,
    parce que la vente n'était pas encore confirmée, il passe à l'acheteur à la confirmation, si son
    exercice est encore ouvert. Sinon, l'écriture corrective en tient compte (C19). Si le
    vendeur l'avait payé, cela devient son avoir. (Décidé par délégation du PO, à
    confirmer par un comptable) Pour des frais extraordinaires, voir C13.
- **C9.** Sous vingt lots, la comptabilité simplifiée suffit. À partir de vingt, le
  plan comptable normalisé est obligatoire. (Loi, 3.89 § 5, 15°)
- **C10.** Deux budgets sont votés chaque année : ordinaire et extraordinaire.
  (Loi, 3.89 § 5, 16°)
- **C11.** Toute dépense dit ce qui la fonde : un budget voté, une décision, ou un acte
  conservatoire que le syndic peut faire seul. (Loi, 3.89 § 5, 1° à 3°) Un contrat régulier et un
  jugement la fondent aussi. Ces cinq fondements sont ceux de C13. (Décidé par délégation du PO) Un compte que l'ACP
  n'a jamais payé est signalé avant la validation, même pour un nouveau fournisseur. Un
  fournisseur se reconnaît à son numéro d'entreprise, à défaut à son nom. (Décidé par
  délégation du PO)
- **C12.** Au-dessus du montant fixé par l'assemblée, plusieurs devis sont présentés,
  sur un même cahier des charges. (Loi, 3.88 § 1er, 1° c ; 3.89 § 5, 11°) Le montant cite
  la décision qui le fixe. Un seul devis est accepté avec un motif obligatoire, visible de
  tous les copropriétaires. (PO)
- **C13.** Lors d'une vente, une charge **ordinaire** se partage au jour où l'acheteur peut jouir
  des parties communes. Une charge **extraordinaire** ne se partage pas ainsi : elle suit la date
  de sa décision et celle de son appel. (Loi, 3.94 § 2)
  - **Laquelle ?** Une charge est ordinaire si elle se fonde sur le budget ordinaire ou sur un
    contrat régulier. Toute autre est extraordinaire : budget extraordinaire, décision, acte
    conservatoire, jugement. Cela se lit dans son fondement (C11), personne ne le choisit.
    (Proposé après la signature, sur 3.89 § 5, 16°, accepté par délégation du PO, à confirmer par
    un comptable)
  - **Ordinaire.** L'acheteur la porte dès le jour de la jouissance, ce jour compris. (Loi, 3.94
    § 2) Une charge qui couvre une période se partage au jour près sur cette période. Une charge
    sans période va à celui qui jouissait du lot à sa date. (Proposé après la signature,
    accepté par délégation du PO, à confirmer par un comptable) La part du vendeur s'arrondit au
    centime le plus proche, l'acheteur a le reste. (Décidé par délégation du PO, à confirmer par un
    comptable) Une note de crédit garde la date ou la période de la charge qu'elle corrige, jamais la
    sienne (C19). (Décidé par délégation du PO, à confirmer par un comptable)
  - **Extraordinaire, décidée avant le compromis.** Appelée avant le jour de l'acte, elle reste au
    vendeur. Appelée ce jour-là ou après, elle est à l'acheteur. (Loi, 3.94 § 2, 1° à 4° ; le premier
    cas s'en déduit. « Avant le compromis » : décidé par délégation du PO. Le jour même :
    décidé par délégation du PO, à confirmer par un juriste)
  - **Extraordinaire, décidée par une assemblée tenue entre le compromis et l'acte.** Elle est à
    l'acheteur s'il avait procuration pour y assister. (Loi, 3.94 § 2) Sinon, elle est au
    vendeur. (Lecture du même texte, qui ne le dit pas en toutes lettres, à confirmer par un
    juriste) Cela vaut quelle que soit la date de l'appel. Avec procuration, un appel déjà envoyé au vendeur
    passe au solde de l'acheteur le jour de l'acte, pour le même montant. Si le vendeur l'avait
    payé, cela devient son avoir. Sans procuration, un appel envoyé après l'acte va au vendeur.
    (Proposé après la signature, accepté par délégation du PO, à confirmer par un juriste) Une
    assemblée tenue le jour même du compromis ou de l'acte compte comme tenue entre les deux. (Décidé par
    délégation du PO, à confirmer par un juriste)
  - **Extraordinaire, décidée sans assemblée**, par un acte conservatoire ou un jugement, du
    compromis à l'acte, ces deux jours compris. La procuration ne joue pas : elle suit la même règle
    qu'avant le compromis. Sans appel, c'est la clôture qui la demande (C19). (Lu dans 3.94 § 2,
    décidé par délégation du PO, à confirmer par un juriste)
  - **Extraordinaire, décidée après le jour de l'acte.** Elle est à l'acheteur.
  - **Le dossier de vente** porte la date du compromis et dit, pour chaque assemblée tenue entre
    le compromis et l'acte, si l'acheteur avait procuration. (Décidé par délégation du PO, à
    confirmer par un juriste) Un décès n'a pas de compromis : seule la date du transfert compte.
    (Proposé après la signature, accepté par délégation du PO, à confirmer par un juriste) Pour tout
    autre transfert qu'une vente, une donation par exemple, la date du compromis est facultative.
    (Décidé par délégation du PO) Sans compromis, une décision prise au plus tard le jour du
    transfert suit la règle « avant le compromis ». (Décidé par délégation du PO, à
    confirmer par un juriste)
  - **Ce que chacun lit.** Vendeur et acheteur lisent, chacun dans son décompte, les dates retenues
    pour leur calcul et, pour chaque assemblée tenue entre le compromis et l'acte, la procuration
    retenue. Si un exercice était déjà clos à la confirmation, ils lisent aussi lequel, et chacun lit sa ligne
    d'écriture corrective (C19). Pour les dates et les procurations, les deux lisent la même
    chose. Chaque part de charge porte la date de la charge, et sa période si elle en a une. (Décidé par délégation du PO) Aucun ne lit ce que
    l'autre doit ou a payé. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Procuration à vérifier.** Au constat, le produit compare la procuration déclarée à celles
    inscrites pour cette assemblée (G19). Un écart est signalé et ne bloque rien : le calcul suit la
    déclaration. Le syndic voit l'assemblée en cause. L'administrateur voit seulement qu'une
    procuration est à vérifier (S1), et peut confirmer. Personne d'autre ne voit ce signalement.
    (Décidé par délégation du PO, à confirmer par un juriste)
  - **Accord contraire.** Vendeur et acheteur peuvent convenir d'autre chose sur ces dettes. (Loi,
    3.94 § 2, « contribution à la dette ») Le dossier le note, mais les comptes de l'ACP ne
    changent pas : ils le règlent entre eux. (Décidé par délégation du PO, à confirmer par un
    juriste)
- **C14.** Un copropriétaire qui gagne entièrement son procès contre l'ACP ne paie
  aucune part des honoraires et dépens. Les autres la portent. (Loi, 3.92 § 9)
- **C15.** Le syndic informe sans délai les copropriétaires des actions en justice, par
  ou contre l'ACP. (Loi, 3.92 § 1er) La partie adverse ne lit pas la correspondance avec
  l'avocat de l'ACP, ni comme copropriétaire, ni comme membre du conseil. (PO) Il en va de
  même sous tout autre titre. (Décidé par délégation du PO)
  - Sur chaque litige, l'écran dit à tous ses lecteurs, qu'il y ait ou non une telle correspondance : « La
    correspondance avec l'avocat n'est pas ouverte à la partie adverse. » La réponse ne dit ni qu'une pièce
    manque, ni combien, ni quand, ni de quelle nature. (Décidé par délégation du PO)
- **C16.** La comptabilité simplifiée montre au moins : recettes et dépenses,
  trésorerie, mouvements en espèces et en compte, les deux fonds, créances et dettes
  de chacun. (Loi, 3.89 § 5, 15°) L'argent reçu d'un autre que d'un copropriétaire s'encaisse
  sans lot, avec son payeur et sa nature : intérêt, loyer, indemnité, subside. Chaque
  mouvement garde son origine, et l'export la donne : lot, charge, appel, nature, fondement.
  (Décidé par délégation du PO) Un copropriétaire qui paie autre chose que sa part, un loyer par
  exemple, est un payeur comme un autre : sans lot, avec sa nature. (Décidé par délégation du PO,
  à confirmer par un comptable) Le payeur est donc toujours nommé : une personne extérieure à
  l'ACP par son nom, un copropriétaire par son identifiant (A5). Un paiement inscrit au mauvais nom ou
  au mauvais lot se contre-passe, puis s'inscrit de nouveau au bon : les deux lignes restent visibles
  (A2). (Décidé par délégation du PO) Le copropriétaire au nom de qui il était inscrit en est prévenu, même
  s'il n'a plus de lot. Le courriel ne dit pas le montant. (Décidé par délégation du PO) Un fournisseur qui rend l'argent d'une charge d'avant la reprise
  paie sans lot lui aussi : aucune charge n'est à citer. Ce remboursement va au plus ancien exercice
  ouvert. (Décidé par délégation du PO)
  - **Paiement annulé.** La ligne qui l'annule cite le paiement d'origine et porte son motif. Les deux se
    lisent ensemble. (Décidé par délégation du PO)
  - **Total dû.** L'écran peut montrer un seul montant : « dû par les lots, avoirs déduits », pour toute
    l'ACP, à côté de la part du lecteur. Il ne dit ni « dû par les autres », ni combien de lots doivent, ni
    lesquels, ni depuis quand. Aucun filtre, tri ou découpage ne s'y applique. Il se montre à qui lit déjà les
    totaux de l'ACP, et à personne d'autre. Le détail par lot garde ses lecteurs. (Décidé par délégation du
    PO)
- **C17.** Une ACP change de régime comptable au début d'un exercice, jamais au milieu.
  (Proposé)
- **C18.** Tout copropriétaire peut lire les contrats de l'ACP. (PO ; Loi, 3.89 § 5, 9°)
- **C19.** À tout moment : trésorerie + ce qu'on doit à l'ACP = roulement + réserve + ce que
  l'ACP doit. (PO, à confirmer par un comptable)
  - **Une charge compte dès sa validation**, pas à son paiement. Elle diminue son fonds et devient,
    au même instant, une dette de l'ACP. La payer diminue la dette et la trésorerie, sans créer de
    charge ni toucher un fonds. L'annuler avant de la payer défait les deux. (Décidé par délégation
    du PO, à confirmer par un comptable) Une charge payée ne s'annule pas : une note de crédit la
    corrige, avec sa pièce. (Décidé par délégation du PO, à confirmer par un comptable) Ce que l'ACP
    doit est donc la somme des dettes de la reprise et des charges validées, pas encore payées.
  - **À quel exercice ?** Un appel va à l'exercice de son budget, une charge à celui de sa date, un paiement
    à celui du jour où il est fait. Un exercice clos ne reçoit plus rien : ce qui arrive après va sur le
    plus ancien exercice encore ouvert. (Gardé par le PO le 2026-12-26, à confirmer par un comptable)
  - **Note de crédit ou charge tardive sur un exercice clos.** Elle s'inscrit dans le plus ancien exercice
    ouvert. La note cite la charge qu'elle corrige et en garde la date ou la période : elle revient à qui
    avait porté cette charge. (Décidé par délégation du PO, à confirmer par un comptable) Si cette charge
    est dans un exercice clos, la note reprend donc ses parts telles que la clôture les a faites, ou telles
    qu'une écriture corrective les a corrigées. Une note sur une charge de la réserve remonte la réserve et
    ne va à personne. Les notes d'une charge ne dépassent jamais son montant. (Décidé par délégation
    du PO)
  - **Écriture corrective.** Une erreur découverte après une clôture ne rouvre pas l'exercice. Une écriture de
    correction s'ajoute, personne par personne, dans le plus ancien exercice ouvert. Elle cite l'erreur
    d'origine. (PO, 2026-12-27, à confirmer par un comptable)
    - **Quand** : une vente apprise après une clôture, une vente confirmée avec une erreur (C8), des quotités mal
      recopiées (B2). (PO, 2026-12-27) Aussi un mauvais acheteur, ou de mauvais premiers titulaires (C8). (Décidé
      par délégation du PO)
    - **Qui** : le produit calcule, personne ne saisit de montant. Pour une vente ou des titulaires, le syndic
      prépare par son constat et un administrateur confirme (C8). Pour des quotités, un administrateur écrit l'acte
      corrigé et un autre le valide (B2). L'écriture naît de cette confirmation. L'administrateur lit la pièce, les
      personnes et les dates, jamais les montants (S1). (Décidé par délégation du PO)
    - **Calcul** : pour chaque exercice clos, ce que chacun aurait porté avec les bonnes données (C4, C13), moins
      ce que les comptes lui ont laissé. Cela couvre les charges, les frais extraordinaires et la part de réserve.
      Pour une vente, le roulement rendu et appelé se recalcule aussi si sa date change. Rien ne remonte avant la
      reprise. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Effet** : une ligne par personne et par lot, en plus ou en moins. Les lignes font zéro ensemble, au centime
      (C4, C13). Seuls les soldes changent : ni la trésorerie, ni le roulement, ni la réserve. L'égalité tient.
      Une ligne en moins est une somme due sans appel. Une ligne en plus se déduit de ce que la personne doit ; le
      reste est un avoir. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Vendeur parti** : sa ligne entre dans son solde, à part de celui de l'acheteur, et il la lit dans son
      décompte (C8). S'il lui revient de l'argent, il est remboursé comme pour tout avoir. S'il doit, l'ACP le lui
      réclame, à lui. Une fiche effacée garde sa ligne, sous son identifiant (A5). (Décidé par délégation du PO, à
      confirmer par un comptable)
    - **Prévenir** : chaque personne qui a une ligne est prévenue. Elle lit l'exercice, l'erreur citée et sa ligne,
      jamais celle d'une autre. (Décidé par délégation du PO)
    - **Écriture elle-même fausse** : elle reste. Une nouvelle correction, par le même chemin, en ajoute une autre
      qui la cite (A1). (Décidé par délégation du PO)
    - **Ce qu'elle ne couvre pas** : une reprise figée et un acte plus ancien oublié (C8). L'accord contraire entre
      vendeur et acheteur reste entre eux (C13). (Décidé par délégation du PO)
    - **Quand elle ne naît pas** : si l'erreur ne touche aucun exercice clos, ou si seuls des droits étaient faux et
      que la personne à qui les appels s'adressent (C5) reste titulaire (C8). Dans ce second cas, aucun montant ne bouge. (Décidé par délégation du PO)
  - **Le solde d'un lot** est son solde de départ, plus ce qu'il a payé, moins ce qu'on lui a
    appelé. Il se tient par lot et par titulaire. (Décidé par délégation du PO, à confirmer par un
    comptable) Quand un lot a changé de mains, chacun de ses paiements et remboursements dit
    auquel des titulaires il appartient, même s'il date d'avant l'acte. L'acte n'en déplace
    aucun. (Déduit de C8) Pour un lot à plusieurs titulaires, ils suivent la même règle de titulaire que
    l'appel (C5). (Décidé par délégation du PO, à confirmer par un juriste)
  - **L'écart de clôture.** À la clôture, chacun se voit rendre ou réclamer l'écart entre ses appels
    ordinaires hors réserve et sa part des charges ordinaires **validées** de l'exercice, prises
    sur le roulement. Il entre dans son solde ce jour-là, pas avant, et le roulement bouge
    d'autant. (Décidé par délégation du PO, à confirmer par un comptable)
  - **Clore avec un impayé.** Une charge validée et impayée n'empêche pas la clôture : elle reste
    une dette de l'ACP. Son paiement, l'année suivante, éteint cette dette. Un brouillon
    empêche de clore, une vente à confirmer aussi (C20). (Décidé par délégation du PO, à
    confirmer par un comptable)
  - **Les frais extraordinaires** pris sur le roulement ont leur propre écart, par budget
    extraordinaire ou par décision. Il se fait à la clôture où le syndic les dit terminés. D'ici là,
    ce qui est appelé et pas dépensé reste dans le roulement, comme une avance. S'il en reste, le
    surplus d'un lot va à ceux qui ont été appelés, en proportion. S'il en manque, le reste est
    demandé à celui qui porterait un appel ce jour-là (C13). (Proposé après la signature,
    accepté par délégation du PO, à confirmer par un comptable) Une charge fondée sur un acte conservatoire ou un jugement a son
    propre écart. Il se fait à la clôture de l'exercice de cette charge, sans que le syndic la dise
    terminée. (Décidé par délégation du PO, à confirmer par un comptable)
  - **À la vente**, la part de roulement rendue ou appelée entre aussi dans les soldes (C8). Vendeur
    et acheteur ont ensuite chacun leur écart : ses propres appels, moins sa propre part des
    charges (C13). (Décidé par délégation du PO, à confirmer par un comptable)
  - **L'ordre des dettes.** En payant, la personne peut dire quelle dette elle éteint. Son choix est suivi,
    sauf s'il est contraire à la loi ou à un contrat. (Loi, 5.208) Qui inscrit le paiement note ce choix en
    même temps. La communication du lot, seule, n'est pas un choix. (Décidé par délégation du PO)
    - **Choix possible** : une dette encore due, de ce lot et de ce titulaire. Une dette éteinte ou d'un autre lot est
      refusée. Si le paiement dépasse la dette choisie, le reste suit l'ordre sans choix. (Décidé par délégation du PO)
    - **Sans choix**, la loi donne l'ordre : les dettes échues ; parmi elles, celle que la personne a le plus
      intérêt à éteindre ; à intérêt égal, la plus ancienne ; toutes choses égales, chacune en proportion.
      (Loi, 5.209) Le produit ne mesure pas cet intérêt : il éteint d'abord la dette échue la plus ancienne.
      (Décidé par délégation du PO, à confirmer par un comptable)
    - **Intérêts.** Si une dette en porte, un paiement partiel va d'abord aux intérêts. (Loi, 5.210) Le
      produit n'en calcule aucun.
    - Un appel est une seule dette : dans un même appel, le roulement passe avant la réserve. Un solde de
      départ dû est la dette la plus ancienne, et compte comme du roulement. Un avoir s'impute sur l'appel
      suivant, dans le même ordre. (Décidé par délégation du PO, à confirmer par un comptable)
  - **Une somme due sans appel** se paie tout de suite. C'est un solde de départ dû, un écart réclamé à la
    clôture, ou la part de roulement appelée à l'acheteur (C8). Sa part montre alors le compte de l'ACP pour
    le roulement, et une communication propre à ce lot et à ce titulaire. Aucune date limite n'est inventée.
    Si elle n'est pas payée avant, elle apparaît à part dans l'appel suivant : jamais fondue dans son montant,
    jamais comptée deux fois. L'ordre des dettes ne change pas. (Décidé par délégation du PO, à confirmer par
    un comptable)
  - **L'argent reçu sans lot** ne touche aucun solde : il augmente le fonds dont le compte le
    reçoit, ou éteint une autre créance de la reprise.
  - **Les dettes de la reprise** gardent une ligne par créancier, avec sa pièce. En payer une
    l'éteint, sans créer de charge ni toucher un fonds : le paiement la cite à la place d'une
    charge.
  - **Rembourser un avoir.** Le syndic peut le faire, sur pièce, avec le pouvoir de payer, et jamais plus
    que cet avoir. C'est un geste sensible, comme en A5, et le conseil le voit dans les comptes. (Gardé par
    le PO le 2026-12-26) (L'argent reçu sans lot et les dettes de la reprise : décidé par délégation du
    PO, à confirmer par un comptable)
    - **Sur quel compte.** L'avoir se rend au compte d'où l'argent est venu. (Gardé par le PO le 2026-12-26,
      à confirmer par un comptable)
    - **Vers un autre compte**, il faut une demande écrite de la personne titulaire de l'avoir. Le syndic la
      confirme avec elle par un autre moyen que celui de la demande, et avec des coordonnées connues avant
      elle. La demande est la pièce du remboursement, ou est jointe à elle. Le syndic déclare avoir
      confirmé, et quand. (Gardé par le PO le 2026-12-26) Si la demande et sa confirmation manquent toutes
      les deux, un seul refus nomme les deux. (Décidé par délégation du PO)
    - **Qui le sait.** La personne à qui un avoir est rendu en est prévenue à chaque fois, même si elle n'a
      plus de lot. L'annonce dit si c'est sur le compte d'où l'argent est venu, sur un autre compte ou en
      espèces, sans montant ni IBAN. (Gardé par le PO le 2026-12-26) Le conseil voit le lot et, le cas
      échéant, qu'il s'agit d'un autre compte. (Décidé par délégation du PO)
    - **La pièce de remboursement.** Tout ce qui prouve un avoir à rendre, demande écrite comprise, se
      dépose avec la nature « remboursement », quel que soit le compte dit, et en espèces aussi. Cette
      nature se choisit au dépôt et ne change plus. Un remboursement ne cite que des pièces de cette nature,
      et aucun autre acte n'en cite une. La pièce est toujours privée. La lisent : qui peut rembourser un
      avoir et, une fois l'avoir rendu, la personne remboursée, tant qu'elle a un titre dans l'ACP. Personne
      d'autre, ni le conseil, ni le commissaire. Elle n'entre ni dans le dossier du notaire, ni dans
      l'export. (Décidé par délégation du PO) La lecture par la personne remboursée est gardée par le PO le
      2026-12-26.
    - **Contrôler sans l'ouvrir.** Qui lit les comptes lit le montant, la date, le libellé et qu'une pièce
      existe. Pour un autre compte, il lit aussi que la demande écrite existe et a été confirmée. (Décidé par
      délégation du PO, à confirmer par un comptable)
    - **Compte d'origine inconnu ou fermé, ou paiement en espèces** : la même demande confirmée suffit.
      (Décidé par délégation du PO)
    - **Personne effacée** (A5) : son avoir se rend encore, aux mêmes conditions. Le remboursement garde son
      identifiant et rien ne s'écrit sur sa fiche. (Décidé par délégation du PO) Sans adresse ni courriel,
      l'annonce ne lui part pas. (Déduit de A5)
- **C20.** Un exercice dure douze mois. Le ROI fixe son début, sinon c'est le 1er janvier.
  Le suivant s'ouvre seul quand le précédent finit, sauf si l'ACP a atteint vingt lots
  (C17). Seule la clôture demande un acte. (Décidé par délégation du PO, à confirmer par un
  comptable) Entre la fin d'un exercice et sa clôture, deux exercices sont donc ouverts, et
  l'écran dit dans lequel on est. Les exercices se closent dans l'ordre. (Décidé par délégation du
  PO, à confirmer par un comptable) Vendre un lot pendant ce temps est permis (C8). (Déduit de C8 et
  C19)
  - **La clôture attend les ventes.** On ne clôt pas un exercice tant qu'un constat de vente attend sa
    confirmation et que son acte ou sa jouissance tombe dans cet exercice ou avant. Le refus nomme la
    vente. (Décidé par délégation du PO, à confirmer par un comptable)
  - Un constat dont l'acte tombe après la fin de l'exercice, mais au plus tard le jour de la clôture, la
    retient aussi : un manque de travaux se demande au titulaire de ce jour-là (C19). (Décidé par
    délégation du PO, à confirmer par un comptable)
  - Une correction des premiers titulaires, ou d'une vente confirmée, qui attend sa confirmation la retient
    aussi (C8). Sans reprise inscrite, on ne clôt pas non plus (C8). (Décidé par délégation
    du PO)
  - Seul un constat inscrit la retient. Une vente connue, mais pas encore constatée, ne la retient pas.
    (Déduit de C8)

### Exemples chiffrés

Les Tilleuls : le lot A2 a 160 quotités sur 1 000. Nadia le vend à Ida. Au départ, 15 000,00 € en
banque, 3 000,00 € de roulement permanent et 12 000,00 € de réserve. Sauf mention contraire, chaque
appel est payé. « Lots » est ce que les lots doivent, avoirs déduits. Dans chaque ligne, trésorerie +
lots = roulement + réserve + dettes.

**Une facture impayée à la clôture (C19).** En 2027, 12 000,00 € appelés hors réserve, 600,00 € pour
la réserve, 11 000,00 € de charges validées, dont 600,00 € impayés au 31 décembre.

| En € | Trésorerie | Lots | Roulement | Réserve | Dettes | Égalité |
|---|---:|---:|---:|---:|---:|---:|
| Avant la validation de la facture de 600,00 | 17 200,00 | 0,00 | 4 600,00 | 12 600,00 | 0,00 | 17 200,00 |
| 31 décembre, validée, impayée | 17 200,00 | 0,00 | 4 000,00 | 12 600,00 | 600,00 | 17 200,00 |
| Clôture le 15 mars 2028, toujours impayée | 17 200,00 | -1 000,00 | 3 000,00 | 12 600,00 | 600,00 | 16 200,00 |
| Payée le 20 mars 2028 | 16 600,00 | -1 000,00 | 3 000,00 | 12 600,00 | 0,00 | 15 600,00 |

La clôture rend 1 000,00 €, jamais 1 600,00 €. Payée le 10 janvier, avant la clôture, la facture mène
au même dernier état. Les appels de 2028 ne sont pas montrés.

**Une vente en février 2028, avant la clôture de 2027 (C8).** Même année, tout est payé.

| En € | Trésorerie | Lots | Roulement | Réserve | Égalité | Nadia | Ida |
|---|---:|---:|---:|---:|---:|---:|---:|
| Avant la vente | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 16 600,00 | 0,00 | 0,00 |
| Vente : 3 000,00 × 160 / 1 000 = 480,00 | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 16 600,00 | 480,00 | -480,00 |
| Clôture de 2027 le 15 mars | 16 600,00 | -1 000,00 | 3 000,00 | 12 600,00 | 15 600,00 | 640,00 | -480,00 |

Nadia reçoit 480,00 €, puis 160,00 € une seule fois : 1 920,00 € d'appels moins 1 760,00 € de charges.
Ida paie 480,00 €, ce que vaut la part de A2 après la clôture.

**Un acte appris après la clôture (C8).** Acte et jouissance le 15 juin 2027, clôture de 2027 le 15
mars, confirmation le 20 mars 2028. L'appel de 504,00 € du premier trimestre 2028 est parti le 20
décembre au nom de Nadia, qui l'a payé.

| En € | Trésorerie | Lots | Roulement | Réserve | Égalité |
|---|---:|---:|---:|---:|---:|
| Avant la clôture | 19 750,00 | 0,00 | 7 000,00 | 12 750,00 | 19 750,00 |
| Clôture de 2027 | 19 750,00 | -1 000,00 | 6 000,00 | 12 750,00 | 18 750,00 |
| Confirmation | 19 750,00 | -1 000,00 | 6 000,00 | 12 750,00 | 18 750,00 |

| Solde, en € | Nadia | Ida |
|---|---:|---:|
| Clôture de 2027 | 160,00 | 0,00 |
| Confirmation | 1 144,00 | -984,00 |

À la confirmation, Nadia reçoit 480,00 € de roulement et 504,00 € pour l'appel de 2028, qu'Ida doit à sa
place. L'écriture corrective de 2027 (C19) s'ajoute aussitôt :

| Écriture corrective, en € | Nadia | Ida |
|---|---:|---:|
| Deux appels de 2027 partis après l'acte, payés par Nadia | 1 008,00 | -1 008,00 |
| Écart de charges de 2027 | 4,38 | -4,38 |
| Solde après l'écriture | 2 156,38 | -1 996,38 |

Ses lignes font zéro : trésorerie, lots, roulement et réserve ne bougent pas. Confirmée le 10 mars, avant la
clôture, la vente aurait donné 164,38 € à Nadia et 4,38 € à payer à Ida pour 2027 (C13), et les mêmes soldes à
la fin.

**Les premiers titulaires corrigés (C8).** À la reprise, 14 975,00 € en banque et 25,00 € dus pour A2. Ida
est inscrite par erreur à la place de Nadia. L'appel du premier trimestre est parti, et Ida a tout payé :
529,00 €.

| En € | Trésorerie | Lots | Roulement | Réserve | Égalité |
|---|---:|---:|---:|---:|---:|
| Avant la correction | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |
| Correction confirmée | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |
| Ida est remboursée | 17 621,00 | 529,00 | 6 000,00 | 12 150,00 | 18 150,00 |
| Nadia paie | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |

À la correction, Ida a un avoir de 529,00 € et Nadia doit 529,00 € : 25,00 € de départ et 504,00 €
d'appel. À la fin, chacune est à 0,00 €. Aucun roulement n'a changé de main. Si l'argent venait du compte
de Nadia, le paiement passe à son nom et personne ne verse plus rien.

**Une note de crédit sur l'année close (C19).** En 2028, l'assureur rend 500,00 € sur une prime qui couvre
2027, soit 80,00 € pour A2. Nadia vend le 15 juin 2028. À la clôture de 2028, les 80,00 € sont à elle.

**Un lot divisé, puis vendu (B2).** Le 1er juillet 2027, A2 devient A2a, 100 quotités, et A2b, 60. Nadia
vend A2b à Ida le 15 septembre. Le roulement rendu à Nadia et appelé à Ida est de 180,00 €. À la clôture,
11 000,00 € de charges sur l'année donnent 175,29 € à Nadia, ses lots ensemble, et 15,29 € à payer à
Ida : 160,00 € en tout, comme sans division.

**Une reprise le 1er juillet 2027 (C8).** Le roulement est de 3 400,00 €, dont 3 000,00 € permanents.
De juillet à décembre, 6 000,00 € sont appelés hors réserve et 5 500,00 € validés. Si Nadia vend en
décembre, sa part est de 480,00 €, pas de 544,00 €. À la clôture, A2 reçoit 144,00 € : 80,00 €
d'écart depuis la reprise, et 64,00 € d'avant. Le roulement revient à 3 000,00 €. Sur ces 144,00 €,
les 64,00 € vont à Nadia. Les 80,00 € se partagent selon les appels et les charges de chacune (C13).

**Des travaux appelés avant la vente, facturés après (C13).** En mars, 10 000,00 € sont appelés, dont
1 600,00 € à Nadia. La vente est du 15 juin, la facture de septembre. Rien d'autre n'est montré.

| En € | Trésorerie | Lots | Roulement | Réserve | Dettes | Égalité |
|---|---:|---:|---:|---:|---:|---:|
| Travaux appelés | 15 000,00 | 10 000,00 | 13 000,00 | 12 000,00 | 0,00 | 25 000,00 |
| Appels payés, puis vente | 25 000,00 | 0,00 | 13 000,00 | 12 000,00 | 0,00 | 25 000,00 |
| Facture validée | 25 000,00 | 0,00 | 3 000,00 | 12 000,00 | 10 000,00 | 25 000,00 |
| Facture payée, puis clôture | 15 000,00 | 0,00 | 3 000,00 | 12 000,00 | 0,00 | 15 000,00 |

Le roulement rendu à la vente reste de 480,00 €. À la clôture, l'écart de ces travaux est nul pour
Nadia et pour Ida. S'ils coûtent 9 500,00 €, Nadia récupère 80,00 €. S'ils coûtent 10 500,00 €, Ida
paie 80,00 €. Si la facture arrive l'année suivante, la clôture entre les deux ne rend rien.

**Des travaux votés entre le compromis et l'acte (C13).** Compromis le 10 avril, assemblée le 20 mai,
acte le 15 juin. L'assemblée vote 5 000,00 €, soit 800,00 € pour A2.

| L'appel part | Ida avait procuration | Ida n'en avait pas |
|---|---|---|
| Le 1er juillet, après l'acte | Ida doit 800,00 € | Nadia doit 800,00 € |
| Le 1er juin, avant l'acte | Nadia est appelée, puis les 800,00 € passent à Ida le jour de l'acte | Nadia doit 800,00 € |

**La réserve minimum (C2).** Charges ordinaires de l'an passé : 12 000,00 €, donc 600,00 €. L'année
d'après, avec 11 000,00 € de charges validées, dont 600,00 € impayés : 550,00 €. Sans année
précédente, un budget ordinaire de 12 000,00 € donne un repère de 600,00 €.
## 9. L'administrateur

- **S1.** Il ne voit que ce qu'il inscrit : ACP, personnes, titres. (PO) Pour confirmer un
  titre ou un titulaire, il lit la seule pièce qui le prouve : le PV signé qui nomme la
  personne, ou l'acte de vente du lot. La confirmation donnée, il ne la lit plus. (PO,
  puis décidé par délégation du PO pour la fin de lecture) Pour une vente, l'avis du notaire
  suffit, ou l'acte avec le prix masqué : l'écran le conseille au syndic. Pour corriger une vente
  confirmée, il lit aussi les dates (C8). Une délégation se
  confirme sur ce que montre le titre, sans lire son document. (Décidé par délégation du PO)
  - **Pièce d'un acte de base à valider** : l'administrateur appelé à valider l'acte lit sa pièce si, à la
    fois, elle a été déposée par un administrateur pour fonder un acte de base (B2), il n'a ni envoyé ni
    corrigé ce brouillon, et l'acte attend encore sa validation. Chaque lecture laisse une trace. La pièce
    du jugement ou de la décision qui fonde l'acte ne s'ouvre pas ainsi. (Gardé par le PO le 2026-12-26)
- **S2.** Pour dépanner, il ouvre un accès motivé, limité dans le temps, visible de
  l'ACP et en lecture seule. (PO) Une ACP n'en a qu'un ouvert à la fois. (Décidé par
  délégation du PO)
- **S3.** Il n'inscrit ni ne confirme aucun titre pour lui-même : ni à son propre nom (Proposé), ni en étant
  nommé représentant d'une société (T8). (Décidé par délégation du PO) Cela vaut aussi pour un lot qu'il
  détient et pour une vente qu'il devrait confirmer : une autre personne administratrice, ajoutée selon S5,
  le fait. Il en va de même d'un constat qu'il a lui-même inscrit (C8), d'un titre qu'il a préparé (T10),
  d'un acte de base qu'il a écrit (B2) et d'un lot dont il serait le mandataire (B3). (Décidé par délégation
  du PO)
  - **Administrateur qui part** : la fermeture de son accès met fin à sa qualité d'administrateur.
    Pour l'unique, la commande de création relancée la lui rend, sur la même fiche. Ses autres
    titres ne changent pas. S'il ne revient pas, la commande en ajoute un autre (S5). (Décidé par
    délégation du PO)
  - **Lot à son propre nom.** Le refus vaut pour une première inscription, comme pour la confirmation d'une
    vente ou d'une correction. Il dit qu'une autre personne administratrice doit le faire. (Décidé par
    délégation du PO)
- **S4.** Chaque inscription cite sa pièce et est annoncée aux copropriétaires.
  (Proposé) L'annonce faite à une personne sans courriel, ou dont le courriel est à confirmer
  (A5), se poste. Dans chaque ACP où elle a un titre, le syndic et le conseil voient à qui, sans son
  adresse. Un courriel ajouté, remplacé ou retiré cite un motif à la place d'une pièce. Seule la
  personne en est prévenue, sauf pour un syndic (A5), et l'annonce ne montre pas ce courriel. Si personne d'autre qu'elle, au
  syndic ou au conseil, n'a de compte ouvert dans l'ACP, ou si elle n'a de titre dans aucune ACP,
  l'administrateur voit qu'il faut poster cette annonce, née de son geste, et aucune autre (S1).
  (Décidé par délégation du PO) Limite de la 0.1.0 : les autres annonces à poster de cette ACP
  attendent qu'un compte de syndic ou de membre du conseil y soit ouvert.
  - **Qui poste quand l'adresse change** : l'administrateur poste lui-même l'annonce d'une adresse
    corrigée, aux deux adresses, qu'il connaît. Le syndic et le conseil voient seulement qu'une
    adresse a changé, sans la lire. L'avis de fermeture d'un accès est posté par l'exploitant, à
    l'adresse vérifiée ; les ACP voient seulement l'annonce. (Décidé par délégation du PO)
  - **Liste à poster.** Elle donne le nom et le lot de chaque personne à prévenir sur papier, ou son nom seul
    si elle n'a pas de lot. Jamais l'adresse, le courriel, le téléphone, ni la raison du papier. Le syndic et
    le conseil la lisent. Pour la convocation et le PV d'une assemblée sans syndic, la personne qui a convoqué
    la lit aussi, jusqu'au PV transmis (M21). Pour tout autre lecteur, elle est absente. Elle n'est jamais
    dans le texte d'une annonce. (Décidé par délégation du PO)
  - **Lire une annonce.** KoproGo ne note pas qui a lu une annonce. Une annonce importante reste en tête tant
    que sa date utile n'est pas passée ; les autres suivent, la plus récente d'abord. (Décidé par délégation
    du PO ; la loi demande d'informer et de transmettre, 3.87 § 12 et 3.92 § 1er, pas de suivre la lecture)
- **S5.** Celui qui administre le serveur peut techniquement lire la base. On le dit aux ACP. (Proposé)
  Quand une personne a perdu son second facteur et ses codes de secours, lui seul le retire, par une
  commande lancée sur le serveur, avec un motif obligatoire. Retirer un second facteur, fermer un accès,
  effacer une pièce et corriger l'orthographe d'un nom : toujours avec un motif et une trace, et les ACP
  concernées sont prévenues. (Gardé par le PO le 2026-12-26)
  - Un administrateur vérifie d'abord l'identité de la personne, hors du produit. Si l'unique
    administrateur a perdu le sien, celui qui exploite le serveur la vérifie et le dit dans le motif.
  - Le mot de passe ne change pas, et les sessions ouvertes se ferment. La personne n'agit de
    nouveau sous un titre qui exige le second facteur qu'après en avoir préparé un autre (T3).
  - Il en reste une trace. Chaque ACP où elle a un tel titre est prévenue, et toutes les ACP s'il s'agit
    d'un administrateur. L'annonce dit qui et quand, jamais le motif.
  - **Représentant d'une société** (T8) : pour les annonces d'un second facteur retiré, d'un accès fermé et
    d'un nom corrigé, un titre où la personne représente une société compte comme un titre à son nom.
    (Décidé par délégation du PO, à confirmer par un juriste)
  - **Mandat de syndic échu** : ce n'est plus un titre en cours (M2). Il ne compte pas pour ces trois
    annonces. (Déduit de M2)
  - Le produit conseille d'avoir deux administrateurs, sans l'imposer.
  - La commande crée aussi le premier administrateur, avec un courriel à confirmer (A5). Tant que son
    compte n'est pas ouvert, elle se relance avec un autre courriel : même fiche, ancien lien annulé,
    motif et trace. S'il existe déjà un administrateur, elle refuse d'en créer un premier. Une seule
    exception : la personne ajoutée n'a pas encore ouvert son compte. La création relancée, avec un motif,
    remplace alors le courriel de cette fiche et n'en crée pas d'autre. (Décidé par délégation du PO)
  - **Autre administrateur** : la commande l'ajoute, avec motif et trace, et les administrateurs en place
    sont prévenus par courriel. Aucune route ne le fait. Quand un administrateur part, son accès est
    fermé, et la commande avertit si c'est le dernier.
  - **Courriel et adresse d'un administrateur** (A5). Compte pas encore ouvert : la création relancée
    remplace le courriel, et la commande corrige l'adresse, avec motif et trace. L'exploitant poste l'avis
    à l'ancienne et à la nouvelle adresse. Compte ouvert : la personne les change elle-même. Si elle ne le
    peut plus, son accès se ferme, avec l'adresse vérifiée, puis la commande lui rend sa qualité avec un
    autre courriel. (Décidé par délégation du PO)
  - **Quand il n'en reste aucun**, la même commande en ajoute un, avec motif et trace. Personne n'est
    alors à prévenir. Elle n'est refusée que si aucun n'a jamais été créé : c'est la commande de création
    qui sert. Ajouter le remplaçant avant de fermer l'accès du dernier est conseillé, pas obligatoire.
  - **Fermer un accès**, après la même vérification, avec motif et trace, retire tout ce qui en
    dépend : sessions, liens, mot de passe, second facteur, codes de secours, courriel, et l'accord à
    être convoqué par courriel. Elle retire aussi les liens de vente créés sous cet accès. Elle reçoit
    l'adresse postale vérifiée avec l'identité, l'inscrit dans la fiche et efface le téléphone. La
    personne est prévenue sur papier, à cette adresse, et ses ACP comme pour un second facteur retiré.
    La commande liste à l'exploitant les délégations et les changements de compte bancaire faits sous
    cet accès, à relire ; elle ne les annule pas. Les actes validés restent et se corrigent par leurs
    voies ordinaires.
    - **D'où part cette liste** : de l'ouverture de l'accès. C'est le moment où le lien d'activation est utilisé et où
      le compte s'ouvre. Il s'inscrit une seule fois. Ni un mot de passe reposé, ni un second facteur refait, ni un
      courriel changé, ni un titre inscrit ne le changent. (Décidé par délégation du PO)
    - **Accès fermé** : la liste est lue, puis ce moment s'efface. Un accès rouvert a un nouveau moment. Si le moment
      manque, la liste prend tout et le dit. (Décidé par délégation du PO)
  - **Effacer une pièce déposée à tort**, après une demande vérifiée hors du produit, avec motif et trace :
    la commande en efface le contenu (A1). Les ACP concernées sont prévenues, sans le motif. (Gardé par le
    PO le 2026-12-26, à confirmer par un juriste)
  - **Corriger l'orthographe d'un nom**, après la même vérification d'identité, sur pièce, avec motif et
    trace : seul le nom de la fiche change (A5), et jamais pour désigner quelqu'un d'autre. La personne et
    ses ACP sont prévenues. (Gardé par le PO le 2026-12-26) La commande refuse tout geste sur une fiche
    effacée (A5). (Décidé par délégation du PO)
  - **Garde des traces** : celles de la commande et des gestes sur les fiches se gardent cinq ans, à
    confirmer par un juriste. (Ces points : décidé par délégation du PO)
  - **Avant de rouvrir après une restauration**, les effacements et les accès fermés depuis la sauvegarde
    sont rejoués. Si le journal des gestes manque ou n'est pas complet, le service ne rouvre
    pas. (Décidé par délégation du PO)
    - **Fin d'un titre ou d'une délégation** : le journal en garde les identifiants et le moment. Elle est
      rejouée. Un titre que la sauvegarde ne connaît pas s'inscrit de nouveau, comme tout titre. Pour un
      copropriétaire qui n'avait plus de lot, seul son accès à l'ACP se ferme : le lot et les comptes
      attendent que le transfert soit constaté et confirmé de nouveau. (Décidé par délégation du PO)
    - **Mot de passe, second facteur, codes de secours, courriel** : le journal dit qu'ils ont changé, jamais
      leur contenu. Un code de secours utilisé compte comme un changement. Au rejeu, l'ancien ne sert plus,
      et l'ancien courriel d'une fiche ne reçoit plus rien. (Décidé par délégation du PO)
    - **Rouvrir l'accès** : mot de passe oublié, ou nouveau second facteur, comme d'ordinaire (T3). Une fiche
      dont le courriel avait changé n'en a plus, et son compte n'est plus ouvert : l'administrateur en saisit
      un autre (A5) ou, pour un administrateur, la commande. (Décidé par délégation du PO)
  - **Après une restauration** : la commande liste à l'exploitant les fiches modifiées depuis la sauvegarde
    (identifiants, geste, moment) ; il les transmet à l'administrateur, qui refait les gestes utiles. Ces
    gestes sur les fiches peuvent se refaire après la réouverture. La même liste porte les gestes de la
    commande qui ne se rejouent pas : un administrateur ajouté, son adresse corrigée, une pièce effacée, un
    nom corrigé. L'exploitant les refait avant la réouverture, sauf les gestes qui visent une personne
    effacée depuis : la liste les signale à part, et il n'y a rien à refaire. (Décidé par délégation du PO)
- **S6.** Il agit sans titre, puisqu'il n'en a pas. Cela ne vaut que pour ce qu'il
  inscrit, ou pendant un dépannage. Sans titre, toute autre personne est refusée. (PO)

### Ce que disent les annonces

Un texte par cas, avec les noms et les dates des exemples. Le motif cité est celui que la personne a écrit pour
être lu de tous. Le courriel ne reprend ni montant, ni IBAN, ni nom, même quand l'annonce les dit. Qui reçoit
chaque annonce est dans sa règle. Sans date dans la dernière colonne, l'annonce ne reste pas en tête (S4).
(Décidé par délégation du PO)

| Annonce | Texte | En tête jusqu'à |
|---|---|---|
| Un titre attend | « Le titre de syndic de Claire Exemple attend sa confirmation depuis deux jours. » | la confirmation du titre |
| Titre inscrit | « Claire Exemple est syndic à partir du 1er avril 2027. » | aucune |
| Titre inscrit, à l'acheteur | « Vous êtes titulaire du lot A2 depuis le 15 juin 2027. » | aucune |
| Titre terminé, au vendeur | « Vous n'êtes plus titulaire du lot A2 depuis le 15 juin 2027. Votre décompte reste à lire. » | aucune |
| Titre terminé | « Le mandat de syndic de Bruno Exemple a pris fin le 31 mars 2027. » | aucune |
| Titre terminé, erreur de saisie | « Le titre de syndic de Bruno Exemple a été clos le 12 avril 2027 : il était mal saisi. Les actes faits sous ce titre restent. » | aucune |
| Mandat bientôt échu | « Le mandat de syndic de Bruno Exemple se termine le 31 mars 2028. Sans nouveau syndic, plus aucun paiement ne partira ensuite. L'assemblée doit se tenir et en nommer un avant cette date. » | le dernier jour du mandat, ou l'inscription du syndic suivant |
| Mandat échu | « Le mandat de syndic de Bruno Exemple s'est terminé le 31 mars 2028, sans successeur. Aucun paiement ne peut partir avant qu'un syndic soit en fonction. » | l'entrée en fonction d'un syndic |
| Preuve manquante | « Il manque l'assurance de Claire Exemple, syndic. » | la preuve déposée |
| Preuve manquante, Banque-Carrefour | « La Banque-Carrefour des Entreprises nomme encore Bruno Exemple. Le syndic en titre est Claire Exemple. » | la fin de l'écart (M20) |
| Dépannage | « L'administratrice a ouvert un dépannage jusqu'à 20 h 05. Motif : le syndic ne voit plus un PV. » | la fin du dépannage |
| Courriel changé, pour un syndic | « Le courriel inscrit sur la fiche KoproGo de Claire Exemple, syndic, a été remplacé le 14 avril 2027 à 9 h, par l'administratrice. » Le verbe suit le geste : ajouté, remplacé ou retiré | aucune |
| Inscription corrigée | « L'administratrice a corrigé l'inscription de l'ACP. Motif : le nom usuel était mal écrit. » | aucune |
| Acte de base corrigé | « L'administratrice a corrigé la saisie de l'acte de base. Motif : les quotités de A2 et de C2 étaient mal recopiées. » | aucune |
| Titulaires inscrits | « Les premiers titulaires du lot C2 ont été inscrits le 10 janvier 2027. » | aucune |
| Titulaires corrigés, à la bonne personne | « Les premiers titulaires du lot A2 ont été corrigés le 21 avril 2027. Vous en êtes titulaire depuis le 1er janvier 2027. » | aucune |
| Titulaires corrigés, à la personne remplacée | « Les premiers titulaires du lot A2 ont été corrigés le 21 avril 2027. Vous n'en êtes plus titulaire. Ce que vous avez payé reste à votre nom. » | aucune |
| Mandataire inscrit | « Ève Exemple est mandataire du lot C2 à partir du 10 janvier 2027. » | aucune |
| Convocation | « L'assemblée se tient le 12 mars 2027 à 19 h, salle communale. » | le jour de l'assemblée |
| Procès-verbal | « Le procès-verbal de l'assemblée du 12 mars 2027 est à lire. » | aucune |
| Décision annulée | « La décision « Refaire la toiture », prise le 12 mars 2027, a été annulée par un jugement du 1er septembre 2027. » Ou : réformée | aucune |
| Action en justice | « Une action en justice est introduite par l'ACP. Objet : une malfaçon en toiture. » Ou : contre l'ACP. Ni montant, ni nom | aucune |
| Consultation du conseil, au syndic seul | « Paul Exemple, du conseil, a lu les pièces de la reprise. » | aucune |
| Décision d'avant KoproGo | « Le syndic a inscrit le budget ordinaire 2027, voté le 10 décembre 2026, avant KoproGo. Le PV est joint. S'il est faux, dites-le au syndic et au conseil. » Le texte suit ce que la décision fonde : budget, contrat, montant de mise en concurrence ou acte modificatif | aucune |
| Budget corrigé | « Le budget ordinaire 2027 a été corrigé. Motif : le nettoyage était mal recopié. » | aucune |
| Premier compte bancaire | « Le syndic a inscrit les comptes bancaires de l'ACP, avec un document de la banque. Si vous avez un doute, demandez ce document au syndic ou au conseil. » | aucune |
| Nouveau compte bancaire | « L'ACP change de compte bancaire. Le nouveau servira à partir du 10 mars 2027. D'ici là, rien ne change. Si vous avez un doute, demandez le document de la banque au syndic ou au conseil. » | le jour où le nouveau compte sert |
| Appel de fonds | « Un appel de 504,00 € est parti pour le lot A2. À payer avant le 15 avril 2027. » | le dernier jour pour payer |
| Appel renvoyé | « Votre appel du 1er avril 2027 a été annulé, puis renvoyé : l'ACP a changé de compte. Seul le nouveau est à payer. » | le dernier jour pour payer |
| Écriture corrective | « Vos comptes ont été corrigés le 20 mars 2028 pour l'exercice 2027, déjà clos. Le détail se lit dans vos comptes. » | aucune |
| Paiement corrigé | « Un paiement de 504,00 € inscrit à votre nom a été annulé. Le motif se lit dans vos comptes. » | aucune |
| Avoir rendu, compte d'où l'argent est venu | « Le syndic a inscrit le 26 avril 2027 que votre avoir vous est rendu, sur le compte d'où l'argent est venu. Si vous ne le recevez pas, prévenez le syndic et le conseil. » | aucune |
| Avoir rendu, autre compte | « Votre avoir est rendu sur un autre compte que celui d'où l'argent est venu. Le syndic dit avoir confirmé votre demande avec vous le 3 mai 2027. Si vous n'avez rien demandé, prévenez tout de suite le syndic et le conseil. » | aucune |
| Avoir rendu, en espèces | « Le syndic a inscrit le 26 avril 2027 que votre avoir vous est rendu en espèces. Si vous ne l'avez pas reçu, prévenez le syndic et le conseil. » | aucune |

Les textes sur un second facteur retiré, un accès fermé, un courriel ou une adresse changés, une pièce retirée et
un nom corrigé sont dans [securite.md, § 5](../conception/securite.md#5-ce-que-chaque-test-doit-voir). Leurs titres
sont : « Second facteur retiré », « Accès fermé », « Courriel changé », « Adresse corrigée », « Pièce retirée » et
« Nom corrigé ». (Décidé par délégation du PO)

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

## 13. Questions de droit

### Qui répond, et quand

Le PO a remplacé le 2026-12-27 la relecture obligatoire par un juriste et un comptable par ce tri
([PROJET.md](../../PROJET.md), « Avis sur les règles »).

| Groupe | Ce qu'il contient | Qui répond | Avant quoi |
|---|---|---|---|
| **A** | Les usages du métier | Les utilisateurs, pendant le pilote | Rien ne bloque |
| **B** | Ce qui peut faire annuler une assemblée ou un acte, ou fausser la dette d'une personne | Un syndic professionnel ou un comptable du pilote ; un juriste seulement s'il reste un doute | L'usage réel de la règle |
| **C** | L'effacement, les durées de garde, l'hébergement, les données personnelles | L'ASBL | Toute donnée réelle |

- **Dans le doute**, une question va au groupe le plus prudent : C avant B, B avant A. Si elle touche à deux
  groupes, sa ligne le dit, et chaque part attend sa réponse.
- **L'argent.** Une question qui change ce qu'une personne doit, ou à qui l'argent revient, n'est pas un simple
  usage : elle est en B. La décision du PO ne nomme pas ce cas. C'est un choix de l'Analyste, que le PO peut
  revoir.
- **Aucune question numérotée n'est en A** : toutes touchent à un droit, à l'argent ou à des données
  personnelles. Le groupe A reçoit ce que les utilisateurs remonteront.
- **Une mention sans question** suit le groupe de son objet. La lecture des relevés bancaires (T9, M22) est
  en C.
- Être classée ne répond à aucune question. Une question marquée **Répondue** a une source, sans relecture d'un
  professionnel. Les autres sont ouvertes.

### Ce que fait l'outil en attendant

Le groupe dit qui répond. Le [niveau](#une-aide-pas-une-garantie), écrit sous chaque question ouverte, dit ce que
fait l'outil. L'un ne remplace pas l'autre : une question en B attend toujours sa réponse avant l'usage réel de la
règle, même au niveau « Aide ». (Classement décidé par délégation du PO)

- **En groupe C**, « Aide » veut dire que l'outil n'alerte pas, rien de plus. L'obligation reste entière, et
  l'ASBL répond avant toute donnée réelle.
- **Les sources**, leur force et leur lien sont dans [normes.md, § 7](normes.md#7-recherches-du-27-décembre-2026).
  « Rien trouvé » veut dire : cherché le 27/12/2026, par thème.

### Les avertissements

Liste fermée. Le message ne s'affiche que dans le cas dit, sur l'écran de l'acte, avant de confirmer. La trace, gardée
avec l'acte, dit que le message a été montré et que la personne a continué. Elle se lit avec l'acte, par qui le lit
déjà, et par personne d'autre. (Décidé par délégation du PO)

| Acte où le message s'affiche | Seulement si | Questions |
|---|---|---|
| Constater le quorum, ou corriger la présence à l'ouverture | Un lot suspendu ou une indivision change le quorum, ou la correction fait tomber ou revenir des votes | § 13 : 5, 16 |
| Inscrire le résultat d'un vote | Le plafonnement décide seul du résultat, à l'unanimité ou parce qu'une seule personne est présente, ou les voix font deux tiers exactement | § 13 : 6, 7, 8 |
| Préparer un titre de syndic | La pièce dit plus de trois ans | § 13 : 44 |
| Constater une vente ou une correction de titulaires | Une assemblée ou un appel tombe le jour même du compromis ou de l'acte ; une dépense extraordinaire a été votée entre les deux, sans procuration ; l'acte ou la jouissance tombe dans un exercice clos ; ou c'est un acte rectificatif, une correction de titulaires ou la correction d'une vente confirmée | § 13 : 24, 28, 31, 33, 35, 37, 39 ; § 14 : 10, 11, 12 |
| Valider la correction d'une erreur de saisie de l'acte de base | Les quotités changent, et un exercice est clos ou une part de réserve a déjà été appelée | § 14 : 14 |
| Envoyer un appel de fonds | Une décision votée change les quotités ou la répartition des charges, et l'acte modificatif n'est pas encore inscrit | § 13 : 52 |

### Les questions

La loi répond à qui convoque sans syndic (M7). Voici les autres questions, avec leur état :

1. Que peut faire un syndic dont le mandat est échu ? (M2, M3)
   - **B.** Les actes faits après l'échéance, convocation comprise, en dépendent.
   - **Répondue le 27/12/2026.** Rien, sauf remettre le dossier. (PO, 2026-12-27 ; juges de paix, lus par
     résumés)
2. L'encodage par un comptable du cabinet est-il une délégation au sens de
   l'article 3.89, § 6 ? (T4 bis)
   - **B.** Un acte préparé sans l'accord requis pourrait être contesté.
   - **Aide.** Déléguer un pouvoir demande l'accord de l'assemblée (3.89 § 6). Rien ne dit que préparer une
     écriture en soit un.
3. Que peut encore consulter un syndic sortant, et combien de temps ? (M3, M5)
   - **C.** C'est une durée d'accès à des données de personnes.
   - **Aide.** La loi fixe la remise à trente jours (3.89 § 5, 7°), pas la fin de l'accès. Le PO a décidé le
     27/12/2026 : lecture fermée 90 jours après la fin du mandat, remise toujours possible. L'ASBL le confirme avant
     toute donnée réelle. Cherché de nouveau ce jour : aucune source belge sur cette durée.
4. Combien de temps garder dans un PV le nom de ceux qui ont voté contre, malgré une
   demande d'effacement ? Que faut-il en dire à la personne qui a demandé l'effacement ? (A5, G12)
   - **C.** C'est un effacement et une durée de garde.
   - **Bloquer.** Le nom reste dans le PV, que la loi veut nominatif (3.87 § 10). La durée reste ouverte : rien
     trouvé.
5. Un lot dont la participation est suspendue compte-t-il dans le total du quorum ?
   Des indivisaires comptent-ils pour une tête ? (B3, G5)
   - **B.** Le quorum en dépend.
   - **Avertir.** Pour le lot suspendu, une source de pratique seulement. Pour les indivisaires, rien trouvé.
6. Le plafonnement des voix joue-t-il quand l'unanimité est requise ? (G7)
   - **B.** Le résultat d'un vote en dépend.
   - **Avertir.** Le texte ne prévoit pas d'exception (3.87 § 7). Aucune décision trouvée.
7. Un copropriétaire seul présent, avec plus de trois quarts des quotités, atteint le
   quorum. Mais nul autre n'est là : le plafonnement lui laisse zéro voix. Peut-on
   décider quelque chose ? (G5, G7)
   - **B.** Le quorum et le résultat d'un vote en dépendent.
   - **Avertir.** Zéro voix se déduit du texte (3.87 §§ 5 et 7). Aucune décision trouvée.
8. « Majorité des deux tiers » : deux tiers exactement suffisent-ils ? (G9)
   - **B.** La majorité atteinte ou non en dépend.
   - **Avertir.** À la lettre, deux tiers suffisent (3.88 § 1er). Aucune source ne le dit expressément.
9. Sans syndic, la personne qui a convoqué peut-elle noter la séance et transmettre le
   PV, même si elle est candidate ? (M21)
   - **B.** La validité de la séance et du PV en dépend.
   - **Aide.** La loi confie le PV au syndic (3.87 § 10). Le cas sans syndic n'est pas écrit.
10. Le dossier de vente contient-il les six informations et les quatre relevés attendus,
    et la liste des participants pour le notaire ? (C7, B9)
    - **C.** La liste des participants donne des données personnelles. Le contenu du dossier est en B.
    - **Répondue le 27/12/2026.** Oui : six informations, quatre relevés, et la liste des participants si le
      notaire la demande. (Loi, 3.94 §§ 1er et 2 ; 3.89 § 5, 14°)
11. L'administrateur lit l'acte de vente pour confirmer le titulaire. L'écran conseille de
    masquer le prix. Faut-il l'imposer, et l'avis du notaire suffit-il ? (S1)
    - **C.** L'acte de vente porte des données personnelles. La preuve par l'avis du notaire est en B.
    - **Aide.** L'avis du notaire donne la date, le lot et les personnes (3.94 § 3). Imposer le masquage : rien
      trouvé.
12. Une proposition « du conseil » demande-t-elle une décision du conseil, ou un membre
    suffit-il ? (G23)
    - **B.** Un point mal proposé peut fragiliser la décision prise.
    - **Aide.** Un membre peut proposer en son propre nom (3.87 § 3). Aucune règle de vote interne au conseil
      trouvée.
13. Une décision prise avant l'inscription, prouvée par son PV, suffit-elle pour appeler des
    fonds sur un budget ou signer un contrat ? (A8)
    - **B.** Un appel de fonds ou un contrat reposerait sur cette décision.
    - **Aide.** Une décision non annulée reste valable. Rien trouvé sur sa preuve dans un logiciel.
14. Le cinquième des quotités se prouve-t-il par une requête signée ? (M7)
    - **B.** La convocation demandée par requête en dépend.
    - **Aide.** Avec un syndic, la requête part par recommandé (3.87 § 2). Sans syndic, aucune forme n'est
      écrite.
15. Peut-on fermer à la partie adverse, même syndic ou commissaire, tout ce qui touche à son
    procès ? (C15)
    - **C.** Les pièces d'un procès parlent de personnes. Le droit de les fermer à un syndic ou à un commissaire est
      en B.
    - **Aide.** La loi ouvre les documents « à caractère non privé » (3.89 § 5, 9°). Rien de sûr sur les lettres
      d'avocat.
16. Quand la présence à l'ouverture était fausse, les votes tombent-ils avec le quorum ? Une seconde
    correction peut-elle les faire revenir, avant le dépôt du PV signé ? (G17)
    - **B.** Le quorum et les votes en dépendent.
    - **Avertir.** Sans jugement, les votes tiennent (3.92 § 3). Sur la seconde correction, rien trouvé.
17. L'acte modificatif doit-il dire de quels lots viennent les nouveaux ? (B2)
    - **B.** La validité de l'acte modificatif en dépend.
    - **Aide.** L'acte décrit les parties et fixe les quotes-parts (3.85 § 1er). L'origine des lots n'y est pas
      citée.
18. Citer les copropriétaires par un identifiant suffit-il dans un acte ? (A5)
    - **C.** Il s'agit de nommer ou non une personne dans un acte gardé. La validité de l'acte est en B.
    - **Aide.** Rien trouvé. Le PV, lui, demande des noms (3.87 § 10).
19. Peut-on garder et montrer à chacun le vote noté à son nom, après la transmission du PV ?
    Combien de temps ? (G12, A5)
    - **C.** C'est une donnée personnelle, et une durée de garde.
    - **Aide.** La loi ne demande que les votes contre et les abstentions (3.87 § 10). Durée : rien trouvé.
20. Un copropriétaire qui doit plusieurs sommes peut-il choisir celle que son paiement
    éteint ? (C19)
    - **B.** La dette éteinte change ce que la personne doit encore.
    - **Répondue le 27/12/2026.** Oui. Sans choix, la loi donne l'ordre. (Loi, 5.208 à 5.210) C19 est corrigée.
21. L'ancien copropriétaire garde-t-il l'accès à son décompte, et jusqu'à quand ? (C8)
    - **C.** C'est une durée d'accès à des données de personnes.
    - **Aide.** Rien trouvé.
22. Les règles marquées « Loi » sont-elles exactes et complètes ?
    - **B.** Elle couvre surtout l'assemblée, les actes et l'argent. Une règle sur des données personnelles est en C.
    - **Aide.** Les articles 3.85 à 3.94 ont été relus pour ces questions, pas chaque règle du modèle.
23. La « date certaine du transfert » est-elle celle du compromis ou celle de l'acte ? Le modèle
    prend l'acte. (C13)
    - **B.** Qui vote et qui paie en dépend.
    - **Répondue le 27/12/2026.** Le plus souvent, celle de l'acte, comme le modèle. (Doctrine)
24. Des travaux votés entre le compromis et l'acte, sans procuration de l'acheteur, sont-ils bien
    au vendeur ? L'appel peut-il partir au nom du vendeur après l'acte ? Avec procuration, peut-on faire passer à
    l'acheteur un appel déjà envoyé au vendeur ? (C13)
    - **B.** Elle dit qui, du vendeur ou de l'acheteur, doit payer.
    - **Avertir.** Une source soutient C13 : l'acheteur supporte ces charges seulement s'il avait une procuration
      (3.94 § 2 ; doctrine). Elle laisse un doute : ailleurs, elle met à sa charge ce qui est décidé avant le
      transfert et demandé après, sans réserver ce cas. C13 ne change pas.
25. L'ACP peut-elle ignorer l'accord contraire entre vendeur et acheteur ? Que peut-elle réclamer,
    et à qui, si l'un d'eux ne paie pas ? (C13)
    - **B.** Elle dit à qui l'ACP peut réclamer.
    - **Répondue le 27/12/2026.** L'accord ne s'impose pas à l'ACP, comme dans le modèle. (Doctrine)
26. La part de réserve d'un appel ordinaire suit-elle celui qui a été appelé, même si le budget a
    été voté entre le compromis et l'acte ? (C13)
    - **B.** Elle dit qui doit la part de réserve.
    - **Aide.** Un appel approuvé avant l'acte et demandé après est à l'acheteur (3.94 § 2). Rien de propre à la
      part de réserve.
27. La loi rend au vendeur la part de roulement de la période où il ne jouit plus du lot. Rendre
    toute sa part permanente à l'acte, puis partager les charges à la clôture, y répond-il ? (C8)
    - **B.** Elle change le décompte du vendeur et de l'acheteur.
    - **Répondue le 27/12/2026.** Oui : la part est remboursée au vendeur et appelée à l'acheteur. (Loi, 3.94 § 5
      ; doctrine)
28. Une assemblée tenue le jour du compromis ou de l'acte compte-t-elle comme tenue entre les deux,
    même si l'acte a été signé avant elle ce jour-là ? (C13)
    - **B.** Elle dit qui paie ce que cette assemblée a voté.
    - **Avertir.** La loi dit « entre », sans plus (3.94 § 2).
29. Le mandataire d'un lot change après la convocation. Le nouveau vote-t-il sans être convoqué
    lui-même ? (B3)
    - **B.** La convocation et le vote en dépendent.
    - **Aide.** Une convocation à la dernière adresse connue est réputée régulière (3.87 § 3). Le changement de
      mandataire n'est pas traité.
30. Un appel au nom du seul mandataire, ou du premier titulaire inscrit, engage-t-il les autres
    titulaires, en indivision comme en usufruit ? (C5, B4)
    - **B.** Elle dit qui est tenu de payer l'appel.
    - **Aide.** Usufruit : tous sont tenus du tout (3.86 § 3). Indivision : les sources se contredisent.
31. Un appel envoyé le jour même de l'acte est-il à l'acheteur ? Un acte conservatoire du syndic ou un
    jugement, entre le compromis et l'acte, suit-il la seule date de la demande de paiement ? (C13)
    - **B.** Elle dit qui, du vendeur ou de l'acheteur, doit payer.
    - **Avertir.** Urgence ou litige né avant, paiement demandé après : à l'acheteur (3.94 § 2). Le jour même :
      rien trouvé.
32. L'exercice qui contient le cinquième anniversaire de la réception provisoire est-il bien le premier
    où la réserve est due ? (C2)
    - **B.** L'obligation de la réserve, et donc le montant appelé, en dépend.
    - **Aide.** « Au plus tard » cinq ans après (3.86 § 3). L'exercice précis n'est pas dit.
33. Une vente a été confirmée avec une erreur de date ou de procuration. L'ACP peut-elle corriger le décompte
    du vendeur et de l'acheteur par une écriture corrective, sans toucher aux votes ? (C8, C19)
    - **B.** Elle change ce que vendeur et acheteur doivent.
    - **Avertir.** L'écriture est décidée par le PO le 27/12/2026. Aucune source trouvée sur ce cas.
34. Vendeur et acheteur peuvent-ils lire tous deux les dates et les procurations retenues ? Quand la
    procuration déclarée diffère de celles inscrites, laquelle fait foi ? (C13)
    - **C.** Chacun lirait des données de l'autre. La procuration qui fait foi est en B.
    - **Aide.** Rien trouvé.
35. Quand l'acheteur inscrit ou ses droits étaient faux, le transfert peut-il ne valoir qu'au jour de
    l'acte rectificatif ? Les votes d'avant restent-ils valables ? Les charges et les appels depuis l'acte
    d'origine passent-ils à la bonne personne ? (C8, C19)
    - **B.** Des votes et des dettes en dépendent.
    - **Avertir.** Les votes suivent les quatre mois (3.92 § 3). Les dettes : rien trouvé.
36. Garder cinq ans la trace des gestes de la commande du serveur et des gestes sur les fiches, est-ce la
    bonne durée ? (A5, S5)
    - **C.** C'est une durée de garde.
    - **Aide.** Aucune durée légale trouvée. Elle se justifie par son but.
37. Une vente est apprise après la clôture. L'ACP peut-elle rendre au vendeur et réclamer à l'acheteur, dans
    l'exercice ouvert, la part de l'exercice clos ? (C8, C19)
    - **B.** Elle change ce que vendeur et acheteur doivent.
    - **Avertir.** L'écriture corrective est décidée par le PO le 27/12/2026. Aucune source trouvée sur ce cas.
38. Sans syndic en fonction, une vente attend d'être constatée. Qui convoquer entre-temps, et les votes émis
    avant ce constat restent-ils valables ? (C8)
    - **B.** La convocation et les votes en dépendent.
    - **Aide.** La dernière adresse connue suffit pour convoquer (3.87 § 3). Les votes suivent les quatre mois
      (3.92 § 3).
39. Les premiers titulaires d'un lot étaient mal inscrits. Les votes émis et les actes validés entre-temps
    restent-ils valables ? Après une clôture, l'argent d'avant peut-il passer à la bonne personne par une
    écriture corrective ? (C8, C19)
    - **B.** Des votes, des actes et des dettes en dépendent.
    - **Avertir.** Les votes suivent les quatre mois (3.92 § 3). L'argent : rien trouvé.
40. Une erreur de recopie de l'acte de base peut-elle se corriger sur la même pièce, sans décision de
    l'assemblée ? (B2)
    - **B.** La validité de l'acte de base et les parts de chacun en dépendent.
    - **Aide.** Changer les quotités demande l'unanimité ou le juge (3.88 § 3 ; 3.92 § 7). Revenir à ce que dit
      l'acte ne les change pas : c'est une déduction.
41. Le contenu d'une pièce déposée à tort peut-il s'effacer, quand un acte validé la cite ? Suffit-il d'en
    garder l'empreinte, la date et la trace ? (A1, S5)
    - **C.** C'est un effacement. La valeur de l'acte qui cite la pièce est en B.
    - **Aide.** Rien trouvé.
42. Un copropriétaire peut-il retirer sans écrit son accord pour être convoqué autrement que par recommandé ?
    Une convocation déjà partie reste-t-elle valable ? (G2)
    - **B.** La validité de la convocation en dépend.
    - **Aide.** L'accord doit être écrit (3.87 § 3). La forme du retrait n'est pas dite.
43. Un bulletin blanc ou nul peut-il se noter comme une abstention, alors que le PV nomme ceux qui se sont
    abstenus ? Le PV doit-il les distinguer ? (G10, G12)
    - **B.** Le contenu du PV en dépend.
    - **Répondue le 27/12/2026.** Non : la loi distingue les trois, et le PV ne nomme que les votes contre et les
      abstentions. (Loi, 3.87 §§ 8 et 10) G10 est corrigée.
44. L'assemblée a voté un mandat de syndic de plus de trois ans. Le titre vaut-il pour trois ans, ou faut-il une
    nouvelle décision ? (M1, T10)
    - **B.** Le mandat du syndic, et ce qu'il fait ensuite, en dépendent.
    - **Avertir.** Plus de trois ans est refusé (3.89 § 1er). Aucune source ne dit si le vote vaut alors pour
      trois ans.
45. Le dossier remis au successeur ou au président de la dernière assemblée doit-il contenir les adresses des
    participants ? La loi parle de l'ensemble du dossier de la gestion, sans citer cette liste. (M6)
    - **C.** Les adresses sont des données personnelles.
    - **Aide.** « L'ensemble du dossier », et la liste est un devoir du syndic (3.89 § 5, 7° et 14°) : elle
      semble en faire partie.
46. Sans syndic, la personne qui convoque au nom du conseil, ou le président de la dernière assemblée, peut-elle
    lire l'adresse de ceux à qui poster un recommandé ? (M7, M21)
    - **C.** Les adresses sont des données personnelles. La convocation par recommandé est en B.
    - **Aide.** Tout copropriétaire obtient cette liste du syndic (3.89 § 5, 14°). Le cas sans syndic n'est pas
      écrit.
47. Une personne n'a plus de titre, mais reste le mandataire désigné d'un lot. Peut-on refuser d'effacer ses
    données tant que cette désignation dure ? Et si aucun autre mandataire n'est désigné ? Peut-elle
    renoncer seule, et comment ? (A5, B3)
    - **C.** C'est un refus d'effacement. La fin de la désignation est en B.
    - **Aide.** Rien trouvé, sauf le droit commun : un mandataire peut renoncer en prévenant.
48. La désignation d'un mandataire finit-elle d'elle-même quand le lot change de mains, dans les trois cas de
    B3 ? La procuration qu'il a donnée avant vaut-elle encore à l'assemblée ? (B3, G19)
    - **B.** La convocation et la procuration en dépendent.
    - **Aide.** À la vente, le notaire communique le mandataire désigné (3.94 § 3). La fin automatique n'est pas
      écrite.
49. Le vendeur, ou le mandataire du lot, a voté entre le jour de l'acte et la confirmation de la vente. Ce vote
    est-il valable ? Le PV signé, lui, ne change pas. (A1, B3, C8)
    - **B.** La validité du vote en dépend.
    - **Aide.** Le vote suit les quatre mois (3.92 § 3).
50. Une personne n'a pas de titre à son nom, mais représente une société dans un titre en cours ou à venir. Peut-on
    refuser d'effacer ses données jusqu'à la fin de ce titre ? Les copropriétaires peuvent-ils être prévenus de son
    accès fermé ou de son nom corrigé, comme pour un syndic en personne ? (A5, S5, T8)
    - **C.** C'est un refus d'effacement, et une annonce sur une personne.
    - **Aide.** Rien trouvé.
51. Peut-on refuser d'effacer les données d'un syndic sortant, échu, révoqué ou démissionnaire, tant qu'il n'a pas
    déclaré la remise du dossier ? (A5, M3)
    - **C.** C'est un refus d'effacement.
    - **Aide.** Le PO a décidé le 27/12/2026 d'attendre la remise du dossier, sans limite de temps. L'ASBL le
      confirme avant toute donnée réelle. Une obligation légale peut limiter l'effacement (autorité de protection
      des données) ; ce cas précis : rien trouvé.
52. L'assemblée a voté un changement des quotités ou de la répartition des charges, et l'acte authentique manque
    encore. Sur quoi appeler les fonds : l'acte inscrit, ou la décision ? (B2)
    - **B.** Elle dit ce que chacun doit.
    - **Avertir.** Le vote lierait déjà les copropriétaires du moment (Cour de cassation, lue par commentaire). Le
      produit calcule sur l'acte inscrit.

## 14. Questions de comptes

Mêmes groupes et mêmes niveaux qu'au § 13. Presque toutes changent ce qu'une personne doit : elles sont en B.

1. Une charge compte-t-elle dès sa validation, et peut-on clore avec une charge impayée ? (C19)
   - **B.** L'écart de clôture réclamé à chacun en dépend.
   - **Répondue le 27/12/2026.** Oui : une charge compte sans regarder la date de paiement. (Avis CNC 2012/14,
     repère sous vingt lots)
2. Le roulement permanent est-il la bonne base à la vente ? Faut-il en exclure l'argent reçu sans
   lot depuis la dernière clôture ? (C8)
   - **B.** Le montant rendu au vendeur et appelé à l'acheteur en dépend.
   - **Aide.** Oui pour la base (3.94 § 5 ; pratique). L'argent reçu sans lot : rien trouvé.
3. À la reprise, où lire le roulement permanent, et à qui rendre l'écart d'avant ? Que faire des
   travaux déjà appelés et pas encore facturés ? (C8)
   - **B.** Les montants rendus ou réclamés après la reprise en dépendent.
   - **Aide.** Rien trouvé.
4. L'écart des travaux peut-il attendre leur fin, sur plusieurs exercices ? Le surplus va-t-il à ceux
   qui ont été appelés, et le manque au titulaire du jour ? (C19)
   - **B.** Elle dit qui reçoit le surplus et qui paie le manque.
   - **Aide.** Rien trouvé de belge.
5. Une charge va-t-elle à l'exercice de sa date, ou à celui de la période qu'elle couvre ? (C19)
   - **B.** L'exercice choisi change qui paie, surtout après une vente.
   - **Aide.** L'avis CNC 2012/14 retient la période, pour vingt lots et plus. Le modèle prend la date, choix
     gardé par le PO le 2026-12-26.
6. Où passe la limite entre charge ordinaire et extraordinaire, surtout pour une réparation
   urgente ? (C13)
   - **B.** La limite dit qui, du vendeur ou de l'acheteur, paie.
   - **Répondue le 27/12/2026.** Ordinaire : les dépenses périodiques. Extraordinaire : conservation, entretien,
     réparation et réfection décidés par l'assemblée ou le syndic, et travaux urgents. (Loi, 3.94 § 2 ; doctrine)
7. Pour la réserve minimum, le repli sur le budget proposé convient-il, et que prendre quand
   l'exercice précédent n'est pas fini ? (C2)
   - **B.** Le montant appelé pour la réserve en dépend.
   - **Aide.** 5 % des charges ordinaires de l'exercice précédent (3.86 § 3). Aucun repli n'est prévu.
8. Les autres règles marquées « à confirmer par un comptable » sont-elles exactes ? (C3, C16, C19,
   C20)
   - **B.** Ces règles tiennent les soldes. La lecture des pièces des comptes est en C.
   - **Aide.** Le minimum sous vingt lots est dans la loi (3.89 § 5, 15°). Le reste n'est pas contrôlé.
9. L'écart d'une charge née d'un acte conservatoire ou d'un jugement se fait-il à la clôture de son
   exercice ? Une charge payée se corrige-t-elle par une note de crédit, à la date de celle-ci ? (C19)
   - **B.** L'écart réclamé à chacun en dépend.
   - **Aide.** Une écriture corrigée doit rester lisible (AR du 12 juillet 2012, art. 6). Le reste : rien trouvé.
10. Une vente confirmée avec une erreur se corrige par une écriture dans le plus ancien exercice ouvert. Est-ce
    la bonne date, et le bon calcul ? (C8, C19)
    - **B.** Le décompte du vendeur et de l'acheteur en dépend.
    - **Avertir.** Le PO a décidé l'écriture le 27/12/2026. Une erreur de calcul peut se corriger même après quatre
      mois (doctrine). La date de l'écriture : rien trouvé.
11. Une vente confirmée après une clôture peut-elle se corriger par une écriture dans le plus ancien exercice
    ouvert ? Faut-il la clôture bloquée tant qu'une vente attend, et une reprise figée dès la première
    clôture ou la première vente ? (C8, C20)
    - **B.** Le partage entre vendeur et acheteur en dépend.
    - **Avertir.** Rien trouvé.
12. Quand les premiers titulaires sont corrigés, le solde de départ, les appels et les charges peuvent-ils
    passer à la bonne personne, sans toucher au roulement ? (C8)
    - **B.** Elle déplace des dettes d'une personne à une autre.
    - **Avertir.** Rien trouvé.
13. Une note de crédit reçue après la clôture revient-elle bien à qui avait porté la charge, même s'il a
    vendu ? (C19)
    - **B.** Elle dit à qui l'argent revient.
    - **Aide.** Rien trouvé.
14. Des quotités mal recopiées peuvent-elles se corriger, pour les exercices clos et la part de réserve déjà
    appelée, par une écriture dans le plus ancien exercice ouvert ? Jusqu'où remonter ? (B2, C19)
    - **B.** La part de chacun en dépend.
    - **Avertir.** Faire corriger un calcul n'est pas limité à quatre mois (3.92 § 7 ; doctrine). Le produit
      remonte jusqu'à la reprise. La forme de l'écriture : rien trouvé.
15. Une somme due sans appel, comme un solde de départ ou un écart de clôture, est-elle payable tout de suite,
    sans date limite ? Suffit-il de la montrer à part dans l'appel suivant ? (C19)
    - **B.** Elle dit quand la dette est à payer. La façon de la montrer, seule, serait en A.
    - **Aide.** Les délais viennent des statuts ou de l'assemblée. Prescription : cinq ans (juge de paix, lu par
      résumé).
16. Un avoir se rend-il au compte d'où l'argent est venu, et à un autre sur demande confirmée ? Que garder comme
    pièce ? Pour contrôler, suffit-il au commissaire et au comptable externe de lire le montant, la date, le
    libellé, qu'une pièce existe et, pour un autre compte, que la demande a été confirmée ? (C19, T9)
    - **C.** La pièce porte un compte bancaire, donnée personnelle. Le compte où rendre l'avoir est en B.
    - **Aide.** La pièce se garde sept ans, repère sous vingt lots. Le compte à créditer et le contrôle : rien
      trouvé.
