# ADR 0070 : une petite comptabilité en centimes, remplaçable

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  Les huit amendements, jusqu'au 2026-12-25, sont décidés par délégation, sauf le point 1 du premier (D6), décidé par le PO.
  Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le neuvième dit ce que le PO a gardé et ce qu'il a retiré. Les huit suivants, du même jour,
  sont décidés par délégation du PO. Le dix-huitième, du 2026-12-27, suit une décision du PO
- **Date**: 2026-12-24
- **Track**: Software / Legal-compliance
- **Related**: #1046, #1008, FR-030 à FR-036, règles C1 à C17

## Contexte

La 0.1.0 a une comptabilité simplifiée, pour moins de vingt lots. La 0.2.0 ajoutera, à côté, le
module des grandes ACP. L'assemblée et les lots ne doivent rien en savoir.

Le PRD ne parle pas de TVA. L'issue #1008 l'avait signalée.

## Décision

1. **Des centimes entiers**, sur 64 bits, en euros seulement. Aucun nombre à virgule. Un
   dépassement est une erreur, jamais un résultat faux.
2. **Répartir** : chaque part est arrondie vers le bas, puis les centimes restants vont aux plus
   grands restes. À égalité, l'ordre des lots dans l'acte décide. La somme est donc
   toujours exacte, et chaque part montre son calcul.
3. **Un registre de mouvements en ajout seul**, avec deux comptes : roulement et réserve. Un
   solde se calcule, il ne se stocke pas. Une correction est un mouvement contraire.
4. **Un port `Comptabilite`** entre le module et le reste. Il reçoit des faits (charge validée, appel,
   encaissement, exercice clos) et rend des états (soldes, état simplifié, export). Le
   régime est choisi à l'ouverture de l'exercice et ne change pas avant sa fin (C17).
5. **Le produit ne paie pas.** Il prépare un virement, une personne l'exécute à la banque, puis on
   constate le paiement.
6. **Export complet** en CSV et JSON, pour changer d'outil.

### TVA (proposé, groupe B, sans question au modèle)

7. **On répartit ce que l'ACP doit payer, TVA comprise.** L'ACP doit au fournisseur le total de la
   facture. Si elle ne récupère pas la TVA, ce total est sa charge.
8. **Hors de la 0.1.0** : l'ACP elle-même assujettie, et le décompte qui permettrait à un
   copropriétaire assujetti de récupérer sa part de TVA. La facture reste au dossier, donc
   rien n'est perdu pour l'ajouter ensuite.

Aucune source officielle belge n'a été trouvée le 2026-12-24 sur ces deux cas. C'est une hypothèse,
pas une règle lue dans la loi.

## Alternatives écartées

- **Un plan comptable dès maintenant.** Il n'est obligatoire qu'à partir de vingt lots (C9).
- **Demander le montant de TVA à chaque facture.** Un champ de plus pour le bénévole, que rien
  n'utilise encore.
- **Une bibliothèque de nombres décimaux.** Elle ne règle pas l'arrondi : il faut répartir des
  centimes entiers de toute façon.

## Conséquences

- Le port est écrit pour un seul usage. La 0.2.0 le fera bouger, et c'est accepté.
- L'exemple du PRD (100,01 € pour 1 000 quotités) est le premier test.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus, sauf la mention de l'avis attendu dans le titre sur la TVA, changée le 2026-12-27. Les règles vont maintenant de C1 à C20.

**Décidé par le PO** (groupe B : modèle, § 14, question 8)

1. **Une égalité tient à tout moment** (D6, C19) : trésorerie + ce qu'on doit à l'ACP = roulement + réserve + ce que
   l'ACP doit. Le domaine la vérifie à la reprise et après chaque mouvement. Un écart est une erreur, jamais une
   ligne d'ajustement.

**Décidé par délégation du PO**

2. **Le solde d'un lot** : son départ, plus ce qu'il a payé, moins ce qu'on lui a appelé (C19).
3. **Une reprise fausse se remplace** par une autre. Elle ne se modifie pas.
4. **Les deux comptes de l'ACP** sont inscrits avec un document de la banque, datés, et tout changement est annoncé à
   tous (C1). Un appel envoyé garde le compte qu'il portait.
5. **Un appel montre son calcul**, le compte et la communication à recopier. Il couvre des mois entiers (C3).
6. **Un exercice dure douze mois** et le suivant s'ouvre seul, sauf à vingt lots (C20).

**Ce que la comptabilité complète demandera** est dit dans
l'[architecture](../conception/architecture.md#14-ce-que-la-suite-demandera). Rien n'est ajouté à la 0.1.0.

## Second amendement du 2026-12-24

Décidé **par délégation du PO**. Groupe B, avant l'usage réel de ces règles : modèle, § 13, question 20, et § 14, questions 8
et 16. La pièce d'un avoir est en groupe C (§ 14, question 16).

1. **L'argent reçu pour autre chose qu'une part** s'encode sans lot, avec le payeur et la nature. Il ne change le solde
   d'aucun lot (C16).
2. **Un paiement partiel éteint la dette la plus ancienne**, le roulement avant la réserve (C19). C'est calculé, jamais
   saisi, et montré.
3. **L'origine de chaque mouvement** (lot, charge, appel, nature, fondement) est gardée et exportée dès la 0.1.0. Un
   passé sans origine ne se reconstruit pas toujours.
4. **Un nouveau compte de l'ACP sert sept jours après son inscription**, sauf le premier (C1). Cela complète le point 4 de
   l'amendement précédent.
5. **Une dette de reprise se paie sans créer de charge.** Elle a sa ligne et son identifiant. La payer baisse la trésorerie
   et la dette du même montant : l'égalité C19 tient, aucun fonds ne bouge.
6. **Un avoir se déduit, ou se rembourse sur pièce.** Le mouvement est négatif. Il demande le pouvoir de payer.
7. **Le vendeur garde un solde à lui après l'acte**, à part de celui de l'acheteur (C8). Ses paiements d'après s'y
   ajoutent. Un solde se tient donc par lot **et** par titulaire.
8. **Un appel non soldé se renvoie** quand l'ACP change de compte. Le nouvel appel prend le reste à payer et garde le rang
   de l'ancien dans l'ordre des dettes. Rien n'est dû deux fois.

**Ouvert** : la même personne a un avoir sur un lot et une dette sur un autre. Aucune compensation automatique. La question
est en groupe B (modèle, § 14, question 8).

## Troisième amendement du 2026-12-24

Après la validation croisée. Décidé **par délégation du PO**. Groupe B, avant l'usage réel de ces
règles : modèle, § 14, questions 1 à 4, 7 et 9 ; pour les points 5 à 7, § 13, questions 23, 24, 25, 28, 30 et 31.

1. **Une dette naît à la validation d'une charge**, pas à son paiement (C19). Valider écrit deux effets en une transaction :
   le fonds baisse, ce que l'ACP doit monte. Payer éteint la dette et baisse la trésorerie. On peut donc clore avec un
   impayé.
2. **Le roulement permanent est un second montant**, contenu dans le roulement (C8). La reprise le donne, chaque clôture le
   recalcule. Lui seul sert de base au remboursement du vendeur. Un écart non clos n'est jamais rendu deux fois.
3. **La réserve minimum** est 5 % des charges ordinaires validées de l'exercice précédent, au centime du dessus (C2). La
   reprise donne ce que KoproGo ne connaît pas. À défaut, un repère est pris sur le budget proposé, et dit comme tel.
4. **Les frais extraordinaires ont leur propre écart** (C19), par budget ou par décision, à la clôture où le syndic les dit
   terminés. Avant, le reste est une avance, gardée dans le roulement. Une charge sur acte conservatoire ou jugement est
   réglée à la clôture de son exercice.
5. **Après une vente, une seule fonction dit qui porte des frais extraordinaires** (C13). La vente et la clôture appellent
   la même. Ses tests sont les treize cas de FR-043.
6. **Des appels changent de mains à la confirmation**, dans la même transaction qu'elle. L'appel du vendeur devient
   « passé » et compte pour zéro. Un appel neuf, du même montant, naît chez l'acheteur et cite l'ancien. Les paiements ne
   bougent pas.
7. **Un appel s'adresse à une personne** : le mandataire du lot, à défaut le premier titulaire inscrit (C5), dans l'ordre
   du quatorzième amendement. Un seul appel par lot. Paiements et remboursements suivent la même règle.

### Pourquoi remplacer l'appel, et pas changer son nom

| Option | Pour | Contre |
|---|---|---|
| Changer le nom sur l'appel | une ligne | un appel envoyé est un acte : il ne se modifie pas. Le vendeur ne comprendrait plus son paiement |
| Un mouvement entre les deux soldes | peu de lignes | l'acheteur n'a ni échéance, ni communication à recopier |
| **Un appel passé, un appel neuf (retenue)** | chacun lit le sien, rien n'est dû deux fois | deux appels à lire ensemble dans les comptes |

**Limites de la 0.1.0** : aucun geste n'augmente le roulement permanent. Des travaux appelés avant la reprise et pas encore
facturés ne se suivent pas à part. L'écran de la reprise dit les deux.

## Quatrième amendement du 2026-12-24

Décidé **par délégation du PO**. Il précise les points 5 et 6 du troisième amendement : un constat de vente se corrige avant
la confirmation (C8).

1. **Chaque envoi est une ligne neuve** de `constats_de_vente`, en ajout seul. « Remplacé » se déduit du rang.
2. **Une ligne par constat et par assemblée** dans `assemblees_avant_acte`. La déclaration d'un constat remplacé reste lisible
   du syndic, et n'entre dans aucun calcul.
3. **Le signalement de procuration est gardé avec cette ligne**, tel que calculé au constat. Les montants suivent la
   déclaration, jamais le signalement (C13).
4. **Confirmer désigne un constat.** Remplacer et confirmer prennent le même verrou, **celui de l'ACP** depuis le
   [cinquième amendement](#cinquième-amendement-du-2026-12-25) (d'abord celui de la vente) : l'un passe, l'autre reçoit un 409
   et ne change rien.
5. **Aucun montant ne naît d'un constat.** Tout naît à la confirmation, depuis le dernier. Remplacer ne défait donc rien.

| Option | Pour | Contre |
|---|---|---|
| Modifier le constat | une seule ligne | on ne sait plus ce qui avait été déclaré, ni ce que l'administratrice a lu |
| Un état « remplacé » écrit sur l'ancien | se lit d'un coup | un acte se modifie, et deux vérités peuvent se contredire |
| **Une ligne de plus, l'état se déduit (retenue)** | rien ne se modifie | il faut toujours chercher la dernière |

**Limite de la 0.1.0** : après la confirmation, une erreur sur la date de l'acte, le compromis, la jouissance ou la procuration
se règle hors du produit. Un mauvais acheteur ou de mauvais droits se corrigent par un nouveau transfert, au jour de l'acte
rectificatif. Groupe B (modèle, § 13, questions 33 et 35, et § 14, question 10).

## Cinquième amendement du 2026-12-25

Décidé **par délégation du PO**. Groupe B (modèle, § 13, question 37, et § 14, questions 5 et 11). Il complète les points 5 et 6 du troisième
amendement, et remplace le verrou sur la vente du quatrième par un verrou sur l'ACP (C8, C13, C20).

1. **La clôture attend les ventes.** Elle est refusée tant qu'un constat est à confirmer et que son acte ou sa jouissance
   tombe au plus tard le jour de la clôture.
2. **Un exercice clos ne change jamais.** Un acte appris après la clôture se constate et se confirme quand même. Les
   charges, l'écart et les appels de l'exercice clos restent à qui était inscrit à la clôture.
3. **Le partage commence** au plus tardif de deux jours : la jouissance, et le premier jour du plus ancien exercice ouvert.
   Seuls les appels des exercices ouverts passent à l'acheteur.
4. **Une charge inscrite dans un exercice ouvert** suit sa vraie date ou sa vraie période, même d'avant ce jour.
5. **Le roulement permanent change de main une seule fois**, dans le plus ancien exercice ouvert. L'écriture cite la date de
   l'acte.
6. **Constat « sans suite »** : une ligne de plus dans `constats_de_vente`, avec son motif. Plus rien n'est à confirmer.
7. **La reprise ne s'inscrit ni ne se corrige plus** dès qu'un exercice est clos ou qu'une vente est confirmée. La
   confirmation revérifie les dates : l'acte peut se trouver d'avant une reprise corrigée depuis le constat.
8. **Un seul verrou, celui de l'ACP**, pour tous les gestes qui écrivent dans un exercice ou changent un titulaire.

| Un acte appris après la clôture | Pour | Contre |
|---|---|---|
| Rouvrir l'exercice | chacun a sa part exacte | des comptes approuvés par l'assemblée changent |
| Corriger par une écriture dans l'exercice ouvert | parts exactes, sans rouvrir | une charge de l'année passée entre dans un écart qui n'est pas le sien |
| Refuser la vente | rien à calculer | l'acheteur, titulaire par l'acte, n'existe pas dans KoproGo |
| **Garder l'exercice clos, partager ensuite (retenue)** | aucun compte approuvé ne bouge | vendeur et acheteur règlent la partie close entre eux |

| Le verrou | Pour | Contre |
|---|---|---|
| Sur la vente | n'arrête que cette vente | une clôture regarde toutes les ventes : une neuve lui échappe |
| Sur la vente et l'exercice | plus fin | deux verrous, un ordre à tenir partout, et une charge peut changer d'exercice |
| **Sur l'ACP (retenue)** | un ordre certain, un seul verrou | deux gestes d'une même ACP s'attendent. La preuve les mettait déjà l'un après l'autre |

**Limite de la 0.1.0** : l'attente sous ce verrou n'est pas mesurée. Elle l'est avec l'incrément qui l'introduit.

## Sixième amendement du 2026-12-25

Décidé **par délégation du PO**. Groupe B (modèle, § 14, questions 8, 11, 12 et 13). Il remplace le point 7 du cinquième amendement et complète son
point 1 (C8, C16, C19, C20, B2).

1. **Seule la correction de la reprise se fige**, dès qu'un exercice est clos ou qu'un transfert est confirmé. La première reprise
   s'inscrit à tout moment. Sa date n'est jamais après celle d'un appel, d'une charge ou d'un paiement déjà inscrit.
2. **La reprise est exigée**, même à zéro, pour confirmer un transfert et pour clore un exercice. Sans reprise, le roulement
   permanent n'a pas de valeur : zéro se dit, il ne se devine pas.
3. **Corriger les premiers titulaires** n'est pas un transfert. Le solde de départ, le roulement permanent, les appels et les
   charges changent de porteur. Rien n'est rendu ni appelé. Ce que chacun a payé reste à son nom. Refusé dès qu'un exercice est
   clos ou qu'un transfert de ce lot est confirmé.
4. **La clôture attend aussi** une correction à confirmer.
5. **Une note de crédit cite sa charge** et en garde la date ou la période. Si l'exercice de cette charge est clos, elle reprend les
   parts gardées à la clôture, sans nouveau calcul. La somme des notes ne dépasse jamais la charge.
6. **Un fournisseur qui rend l'argent** d'une charge d'avant la reprise paie sans lot, dans le plus ancien exercice ouvert.
7. **Le même verrou, celui de l'ACP**, vaut pour ces gestes et pour les saisies remplacées : acte de base, budget antérieur,
   inscription de l'ACP.

| Les parts d'une note sur un exercice clos | Pour | Contre |
|---|---|---|
| Recalculer avec les titulaires connus aujourd'hui | suit la vérité apprise depuis | la note rend de l'argent à qui n'a pas porté la charge |
| Partager entre les titulaires du jour | rien à garder | idem, à chaque vente |
| **Reprendre les parts de la clôture (retenu)** | l'argent revient à qui a payé | il faut garder ces parts avec la clôture |

| Une ACP sans reprise | Pour | Contre |
|---|---|---|
| Partir de zéro sans le dire | rien à saisir | un oubli passe pour un zéro, et ne se rattrape plus après la clôture |
| **Exiger une reprise, même à zéro (retenu)** | l'oubli se voit au premier refus | un geste de plus pour une ACP neuve |

## Septième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète les points 3, 4 et 7 du sixième amendement (B2, C8, C20).

1. **Un lot renuméroté** garde son identifiant, donc ses titulaires et ses montants. Rien ne se recalcule.
2. **Après le premier titre de syndic**, une correction de l'acte de base ne retire pas un lot sans dire lequel le remplace. Un lot
   déjà inscrit le remplace s'il a les mêmes titulaires, avec les mêmes droits.
3. **Un lot sans titulaire**, né d'une correction, reçoit les siens par un constat, même après une clôture. Aucun montant ne passe.
4. **Le délai d'un nouveau syndic** ne retient pas la clôture. Seul un constat inscrit la retient. Une vente constatée ensuite suit la
   règle d'un acte appris après une clôture.
5. **Le verrou de l'ACP** vaut aussi pour inscrire, confirmer ou clore un titre de syndic, et pour changer le représentant d'une
   société syndic.

| Le premier jour où un syndic constate | Pour | Contre |
|---|---|---|
| Un jour stocké avec le titre | une lecture simple | faux dès qu'un titre est clos pour erreur, ou que les premiers titulaires arrivent |
| **Un jour calculé sous le verrou (retenu)** | toujours celui des titres et des annonces inscrits | relire la suite des titres à chaque constat |

**Limite de la 0.1.0** : ce verrou n'est pas éprouvé. Il l'est avec l'incrément qui l'introduit.

## Huitième amendement du 2026-12-25

Décidé **par délégation du PO**. Il complète le septième amendement (B2, C8, T10).

1. **Un numéro de l'acte remplacé garde l'identifiant de son lot**, dans tout acte qui le remplace, donc ses titulaires et ses montants.
   `issu_de` ne donne pas ce numéro à un autre lot. Un lot réuni à un autre peut garder le sien.
2. **Un lot neuf**, ajouté après le premier titre de syndic, reçoit ses titulaires par un constat, comme un lot né d'une correction, même après
   une clôture. Aucun montant ne passe.
3. **Un lot déjà dans l'acte avant ce titre**, et sans titulaire, s'inscrit encore sans constat.
4. **Le verrou de l'ACP** vaut aussi pour écrire ou corriger un brouillon d'acte de base, signer un PV, inscrire, confirmer ou clore
   tout titre, et changer le courriel d'un syndic dont le compte n'est pas ouvert. Ce dernier geste prend d'abord le verrou de la fiche,
   puis celui de chaque ACP, dans l'ordre de leurs identifiants.

**Limite de la 0.1.0** : ces verrous ne sont pas éprouvés. Ils le sont avec l'incrément qui les introduit.

## Neuvième amendement du 2026-12-26

Décidé **par le PO**.

1. **Retiré** : le délai imposé à un nouveau titre de syndic avant son premier constat est supprimé (C8). Le point 4 du septième
   amendement et sa table, « Le premier jour où un syndic constate », n'ont plus d'objet. Reste la règle de C20 : seul un constat inscrit
   retient la clôture.
2. **Gardé** : un exercice clos ne se rouvre jamais, et la reprise se fige après une première clôture ou une vente confirmée (C8, C19).
   Groupe B (modèle, § 13, question 37, et § 14, question 11).
3. **Gardé** : le remboursement d'un avoir, par le syndic, avec une pièce et un code récent (C19). Vers un autre compte que celui d'origine,
   une demande écrite et confirmée. La personne est prévenue à chaque fois, après le paiement.

## Dixième amendement du 2026-12-26

Décidé **par délégation du PO**. Il complète le point 5 du septième amendement et le point 4 du huitième (A5, T10). Aucune règle métier ne
change.

1. **Inscrire ou confirmer un titre** prend d'abord le verrou de la fiche de la personne et, pour une société, de son représentant, puis
   celui de l'ACP. Clore un titre ne prend que l'ACP.
2. **Un seul ordre** pour tout geste qui prend les deux : ses fiches, dans l'ordre de leurs identifiants, puis ses ACP, de même. Aucune
   fiche ne se verrouille après une ACP. La commande du serveur suit le même ordre.
3. **Changer le courriel d'une fiche** lit la liste des ACP une fois la fiche verrouillée, puis relit chaque titre sous le verrou de son ACP.
4. **Citer une fiche** dans un acte n'attend pas son verrou.

| Tenir ensemble un titre et le courriel de sa fiche | Pour | Contre |
|---|---|---|
| Le verrou de l'ACP seul | rien à ajouter | un titre qui s'inscrit n'est pas dans la liste des ACP que lit l'autre geste |
| Verrouiller toutes les ACP pour changer un courriel | un seul genre de verrou | un geste rare arrête tout le serveur |
| **La fiche, puis l'ACP (retenue)** | les deux gestes passent l'un après l'autre, sans attente croisée | deux titres d'une même personne, dans deux ACP, s'attendent |

**Test à écrire** avec l'incrément, sur PostgreSQL, à deux connexions. Un titre de syndic s'inscrit, puis se confirme, pendant que le courriel
de la même fiche est remplacé, puis retiré, dans les deux ordres. Attendu : le titre d'abord, l'annonce part dans cette ACP ; le courriel
d'abord, le titre lit la fiche d'après. Défauts à remettre : ne prendre que l'ACP pour le titre ; lire la liste des ACP avant de verrouiller
la fiche. Un second test croise les deux gestes sur deux ACP, avec un acte qui cite la fiche : tous finissent, sans blocage. Défauts à
remettre : prendre l'ACP avant la fiche ; faire attendre la fiche à l'acte qui la cite.

**Limite de la 0.1.0** : cet ordre n'est pas éprouvé. Il l'est avec l'incrément qui l'introduit.

## Onzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il étend l'ordre du dixième amendement aux autres gestes qui font naître un titre (A5, B3, C8). Aucune
règle métier ne change.

1. **Inscrire les premiers titulaires** d'un lot, **confirmer** une vente, un autre transfert ou une correction : d'abord la fiche de
   chaque titulaire que la demande nomme, dans l'ordre de leurs identifiants, puis l'ACP. **Inscrire le mandataire** d'un lot : sa fiche,
   puis l'ACP. Une délégation et un syndic ou administrateur provisoire s'inscrivent comme tout titre : le dixième amendement les couvre.
2. **Tout se relit sous les verrous** : le constat et les fiches. Fiche effacée : « fiche_effacee ». Constat remplacé : `etat_change`. Sans
   verrou de plus (quinzième amendement). Un nom ou un courriel changé se compare tel qu'il est alors, selon C8.
3. **L'effacement** prend le verrou de la fiche, puis cherche un titre en cours.
4. **Constater**, préparer une délégation, signer un PV (remplacé par le seizième amendement) ou valider un acte de base ne prend que l'ACP : aucun titre n'y naît pour une
   personne qui n'en avait pas dans cette ACP. Un lot né d'une division garde les titulaires du lot divisé.

**Tests à écrire** avec l'incrément, sur PostgreSQL, à deux connexions, chaque fois dans les deux ordres.

| Envoyés ensemble | Attendu | Défaut à remettre |
|---|---|---|
| Constat confirmé, vente puis correction, et courriel de l'acheteur changé | l'un après l'autre : l'annonce part dans cette ACP aussi, ou la confirmation compare au nouveau courriel | ne prendre que l'ACP ; comparer une fiche lue avant son verrou |
| Titulaire ou titre inscrit, et effacement de la même personne | un seul passe | ne prendre que l'ACP ; chercher un titre en cours avant de verrouiller la fiche |
| Mandataire inscrit après l'effacement de sa fiche | refusé, « fiche_effacee » | ne prendre que l'ACP ; ne pas relire la fiche |
| Constat remplacé pendant que la confirmation attend une fiche | `etat_change`, rien n'est écrit | relire le constat avant les verrous ; verrouiller les fiches du nouveau constat après l'ACP |
| Deux confirmations, dans deux ACP, qui nomment les deux mêmes personnes dans l'ordre inverse | les deux passent, sans blocage | verrouiller les fiches dans l'ordre de la demande |

**Limite de la 0.1.0** : la même que pour le dixième amendement.

## Douzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il porte dans l'architecture la fin d'une désignation de mandataire et ce qui retient un effacement (A5, B3,
C8). Retenir l'effacement est en groupe C, la fin d'une désignation en groupe B (modèle, § 13, questions 47 et 48).
Il précise le point 7 de la décision et le point 3 du onzième amendement.

1. **Un appel s'adresse** au mandataire dont la désignation est en cours, à défaut au premier titulaire inscrit (C5), dans l'ordre du
   quatorzième amendement.
2. **Qui a donné la désignation** est écrit avec elle : les titulaires du lot au jour de l'inscription, lus sous le verrou de l'ACP. Ce
   sont eux qui ont signé l'écrit. Une correction n'y touche pas.
3. **La fin se calcule**, au jour d'effet du premier transfert ou de la première correction confirmé depuis l'inscription, et
   qui remplit un cas de B3. Finie, une désignation ne reprend pas.
4. **L'effacement** prend le verrou de la fiche, puis cherche un titre **ou une désignation**, en cours ou à venir : 422, avec la raison. Un autre
   mandataire désigné ne libère qu'au jour où sa désignation prend effet. Un mandat de
   syndic échu compte tant que le syndic garde des pouvoirs (M2) : la règle est dans l'[ADR 0065](0065-acces-tenu-par-le-type-et-par-la-base.md),
   quatorzième amendement, point 7.
5. **La confirmation ne prend pas la fiche du mandataire qu'elle fait finir.** Elle ne lui ajoute rien, et ne lit pas sa fiche. L'effacement ne
   passe que s'il lit une fin déjà validée. La demande ne nomme pas cette personne : la verrouiller après l'ACP renverserait l'ordre.

| La fin d'une désignation | Pour | Contre |
|---|---|---|
| Écrite par la confirmation | se lit sans calcul | un acte validé change, ou une seconde vérité à tenir |
| **Calculée depuis les détentions (retenue)** | un seul fait, le jour d'effet est toujours le bon | relire les détentions du lot ; une seule fonction, à appeler partout |

**Tests à écrire**, en plus de ceux du onzième amendement. Les trois premiers sur PostgreSQL, à deux connexions, dans les deux ordres.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Mandataire inscrit et effacement de la même personne, ensemble | inscrit d'abord, l'effacement est refusé, `regle_non_respectee`, raison « mandataire_de_lot » ; effacé d'abord, l'inscription est refusée, raison « fiche_effacee » | ne chercher que les titres ; ne chercher que ce qui a commencé ; chercher avant de verrouiller la fiche |
| Constat confirmé et mandataire du même lot inscrit, ensemble | qui a donné la désignation est juste dans les deux ordres, et la fin aussi | lire les titulaires avant le verrou de l'ACP ; prendre ceux du jour d'effet |
| Constat confirmé qui finit une désignation, et effacement de ce mandataire, ensemble | l'un après l'autre, sans blocage ; l'effacement est refusé, puis passe une fois refait | verrouiller la fiche du mandataire après l'ACP |
| Correction, puis correction qui remet les premiers titulaires | la désignation finie ne reprend pas | calculer sur les seules détentions en vigueur |
| Correction qui remplace tous ceux qui ont donné la désignation | elle est finie | relire qui l'a donnée dans les détentions corrigées |

## Treizième amendement du 2026-12-26

Décidé **par délégation du PO**. Il corrige le point 5 du septième amendement (T8).

**Changer le représentant d'une société syndic n'est pas un geste.** Un titre inscrit garde le sien. Pour en nommer un autre, le titre se clôt,
puis un nouveau s'inscrit : deux gestes, chacun sous les verrous déjà dits au dixième amendement. Le verrou de l'ACP vaut donc pour
inscrire, confirmer ou clore un titre de syndic, et rien de plus.

## Quatorzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il dit qui est « le premier titulaire inscrit » (C5, FR-013), et précise le point 7 de la décision et le
point 1 du douzième amendement. Le contrat ne change pas.

1. **Chaque détention garde deux valeurs**, écrites avec elle et jamais modifiées : le jour depuis lequel la personne est titulaire de ce lot
   sans interruption, et son rang.
2. **Qui reste titulaire** après un acte garde les deux, même si sa part change. **Qui arrive**, ou revient après avoir tout vendu, prend le
   jour d'effet de l'acte, et un rang après tous ceux qui restent, dans l'ordre des noms de l'inscription ou de la confirmation. L'ordre du
   constat ne sert pas : les noms s'y comparent comme un ensemble (C8).
3. **Une seule fonction du domaine** trie par ce jour, puis par ce rang. Le lot rend ses titulaires dans cet ordre. Appel, paiement et
   remboursement prennent le premier, s'il n'y a pas de mandataire.

| L'ordre des titulaires | Pour | Contre |
|---|---|---|
| Calculé depuis la suite des détentions | rien à garder de plus que le rang | deux actes du même jour ne disent pas s'il y a eu interruption |
| **Gardé sur chaque détention (retenu)** | se lit sans calcul, juste aussi à une date passée | deux valeurs à recopier à chaque acte, à tenir par un test |

**Tests à écrire** avec l'incrément. Sans mandataire, sauf mention.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Vente à Ida et Lin. Constat : Ida puis Lin. Confirmation : Lin puis Ida | elle passe ; le lot rend Lin puis Ida ; appel à Lin | trier par nom ; prendre l'ordre du constat |
| C2 à Ève et Marc, Ève vend sa part à Lin | Marc puis Lin ; appel à Marc | trier par nom |
| Marc, premier de deux, vend une partie de sa part à Lin | Marc reste premier | faire perdre son rang à qui change de part |
| Ève, première, vend tout à Lin, puis rachète | Marc, puis Ève ; appel à Marc | rendre son ancien rang à qui rachète |
| Correction qui remplace Ève par Ida et garde Marc, nommés Ida puis Marc | Marc puis Ida ; appel à Marc | faire passer un nouveau premier titulaire avant qui reste |
| Ève et Marc inscrits, puis Marc rachète une partie de la part d'Ève | Ève puis Marc | trier par dernière inscription |
| Le même lot, lu à une date d'avant la vente | l'ordre de ce jour-là | ne garder que l'ordre d'aujourd'hui |

## Quinzième amendement du 2026-12-26

Décidé **par délégation du PO**. Il corrige le refus dit au point 2 du onzième amendement et porte ici la règle « une fiche effacée ne sert plus »
(A5, C8, C19, G19). La fonction qui le dit est dans l'[ADR 0069](0069-identite-et-donnees-personnelles.md#treizième-amendement-du-2026-12-26).

1. **Fiche effacée entre-temps** : 422, raison « fiche_effacee », et non plus 409. Relire ne sert à rien : il faut une autre fiche. Ce refus passe
   avant celui de la version.
2. **Vérifié deux fois** : à la préparation, sous le seul verrou de l'ACP, puis à la confirmation, sous celui de la fiche. L'ordre des verrous ne
   change pas.
3. **Une procuration** au nom d'une fiche effacée est vérifiée à l'ouverture de la séance et à chaque vote. Elle ne compte ni au quorum, ni au vote.
4. **Un avoir** se rembourse encore, sans rien écrire sur la fiche et sans annonce à cette personne.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Titre, délégation ou constat préparé sur une fiche effacée ; de même pour le représentant d'une société | refusé, « fiche_effacee », rien n'est écrit | ne vérifier qu'à la confirmation ; oublier le représentant |
| Préparé, puis fiche effacée, puis confirmé | refusé, « fiche_effacee » ; pour un constat, le syndic le remplace | ne vérifier qu'à la préparation ; répondre `etat_change` |
| Constat remplacé et fiche nommée effacée, à la même confirmation | « fiche_effacee » | contrôler la version d'abord |
| Procuration durable, personne effacée avant l'ouverture | hors du quorum et du vote ; le mandant en donne une autre | ne vérifier qu'au dépôt ; ne vérifier qu'au vote |
| La même, personne effacée entre l'ouverture et un vote | aucune voix par elle ; le quorum reste acquis | ne vérifier qu'à l'ouverture |

## Seizième amendement du 2026-12-26

Décidé **par délégation du PO**. Pour la signature d'un PV, il remplace le point 4 du onzième amendement et le point 2 du quinzième (A5, T10, FR-024).

1. **Signer un PV** prend d'abord la fiche de chaque personne à qui le PV donne un titre, et celle du représentant d'une société, dans l'ordre de
   leurs identifiants, puis l'ACP. La liste se lit dans le PV rédigé avant les verrous, et se relit dessous. Changée : `etat_change`, sans verrou de plus.
2. **Une fiche effacée ne refuse pas la signature.** La même fonction le dit, mais seul ce titre n'est pas préparé, et `titres_non_prepares` le
   dit. Le PV, ses décisions et les autres titres passent, dans la même transaction.
3. **Un titre préparé juste avant l'effacement** ne se confirme pas : « fiche_effacee », comme au quinzième amendement.

| Quels verrous à la signature ? | Pour | Contre |
|---|---|---|
| L'ACP seule | rien ne change | la réponse peut dire préparé le titre d'une personne déjà effacée |
| L'ACP, puis les fiches | la liste ne peut plus changer | l'ordre inverse des autres gestes : deux gestes peuvent s'attendre |
| **Les fiches, puis l'ACP (retenu)** | un seul ordre partout | une liste changée entre-temps fait recommencer |

**Tests à écrire** avec l'incrément, sur PostgreSQL ; les gestes envoyés ensemble, à deux connexions, dans les deux ordres.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Claire élue syndic, Paul au conseil, Claire effacée avant la signature | 200 ; PV validé ; Claire dans `titres_non_prepares`, Paul dans `titres_a_confirmer` ; Bruno reste syndic | refuser la signature ; préparer quand même ; ne préparer aucun titre ; ne pas le dire ; clore le titre de Bruno |
| Société élue syndic, son représentant effacé | de même, avec le nom de la société écrit dans le PV | ne relire que la personne |
| Signature et effacement de Claire ensemble | l'effacement d'abord : titre non préparé, et dit. La signature d'abord : titre préparé, l'effacement passe, puis la confirmation est refusée, « fiche_effacee » | ne prendre que l'ACP ; lire la fiche avant son verrou |
| Signature, et confirmation d'une vente dans la même ACP qui nomme les mêmes personnes | les deux passent, sans blocage | prendre l'ACP avant les fiches ; suivre l'ordre du PV |
| PV rédigé de nouveau, avec une autre personne élue, pendant que la signature attend une fiche | 409 `etat_change`, rien n'est écrit | ne pas relire le PV ; verrouiller la nouvelle fiche après l'ACP |

## Dix-septième amendement du 2026-12-26

Décidé **par délégation du PO**. Il dit deux choses que la liste des gestes sous le verrou de l'ACP laissait à deviner (G17, C16, C19).

1. **L'assemblée** : ajouter un point, convoquer, ouvrir la séance, noter ou corriger une présence ou un vote, rédiger un PV et le signer prennent tous le
   verrou de l'ACP. La signature prend d'abord les fiches, comme au seizième amendement.
2. **Inscrire un paiement** comprend l'avoir remboursé, le virement entre les deux comptes, la contre-passation et le paiement d'une charge ou d'une dette
   de la reprise.

**Tests à écrire** avec l'incrément, à deux connexions, dans les deux ordres. Défaut à remettre partout : lire l'état avant le verrou.

| Cas | Attendu |
|---|---|
| Point ajouté et convocation | la convocation d'abord : point refusé. Le point d'abord : elle le porte |
| Présence ou vote corrigé, et PV signé | la signature d'abord : correction refusée. La correction d'abord : 409, le PV se rédige de nouveau |
| Départ noté et vote | la majorité se calcule avec ceux qui étaient là au moment du vote, dans les deux ordres |
| Charge payée et charge annulée | le paiement d'abord : annulation refusée, 422. L'annulation d'abord : paiement refusé, 409 |
| Deux paiements d'une charge ; deux contre-passations d'un encaissement | un seul passe |

## Dix-huitième amendement du 2026-12-27

L'écriture corrective est décidée **par le PO** le 2026-12-27 : un exercice clos ne se rouvre pas, la différence s'inscrit dans l'exercice ouvert (C8,
C19, B2). Sa forme et le reste sont décidés **par délégation du PO**. Ce qui suit remplace ce que les amendements d'avant disaient d'une vente apprise après
une clôture.

1. **Une fonction pure la calcule** : ce que l'exercice clos a laissé à chacun, moins ce qu'il aurait porté avec les bonnes données. Une ligne par
   personne et par lot, somme nulle au centime, renvoi à l'erreur d'origine. Personne ne saisit de montant.
2. **Elle naît avec l'acte qui corrige**, dans sa transaction et sous le verrou de l'ACP. Le constat en montre l'aperçu ; la confirmation recalcule.
3. **Seuls les soldes changent.** Ni la trésorerie, ni le roulement, ni la réserve ne bougent. Une ligne réclamée est une dette sans appel. Une
   ligne rendue éteint d'abord les dettes de la personne.
4. **Aucun exercice clos touché : pas d'écriture.** L'appel passe à la bonne personne.
5. **Une correction de mauvais droits** ne bouge aucun montant.
6. **Corriger une vente confirmée** ne porte que sur une date ou une procuration. Le transfert, les titulaires et les votes restent. L'administratrice
   qui confirme lit les dates et la pièce, aucun montant.
7. **Dette choisie** : la personne qui paie peut dire laquelle elle éteint. Sans choix, et pour ce qui dépasse, l'ordre reste celui de C19. Une dette éteinte ou
   d'un autre lot est refusée.

| Comment corriger un exercice clos ? | Pour | Contre |
|---|---|---|
| Le rouvrir | les vieux comptes deviennent justes | écarté par le PO : des comptes approuvés changeraient |
| Laisser saisir un montant au syndic | souple | un montant sans preuve |
| **Calculer la différence dans l'exercice ouvert (retenu)** | refait depuis les données, vérifiable | il faut garder ce que l'exercice clos avait calculé |

**Tests à écrire** avec l'incrément. Défaut à remettre partout, en plus : une somme qui n'est pas nulle.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Vente apprise après la clôture, puis confirmée | une écriture, dans le plus ancien exercice ouvert | toucher l'exercice clos ; ne rien inscrire |
| Vente dont tout tombe dans un exercice ouvert | aucune écriture, l'appel change de personne | en inscrire une, vide |
| Deux exercices clos touchés | deux écritures | une seule, qui les mêle |
| Seconde correction de la même vente | une écriture neuve, qui cite la première | modifier la première |
| Montant envoyé avec la demande | refusé, comme tout champ inconnu | l'accepter |
| Mauvais droits corrigés, titulaire à qui l'appel s'adresse inchangé | aucun montant ne bouge | refaire le partage |
| Clôture et confirmation envoyées ensemble, dans les deux ordres | l'écriture suit l'état des exercices sous le verrou | garder l'aperçu du constat |
| Dette choisie éteinte par un paiement concurrent | un seul passe | lire la dette avant le verrou |
