# PRD : KoproGo 0.1.0

- **Statut** : validé par @gilmry le 2026-12-24, puis précisé le même jour par les décisions D1 à D14
  ([validation.md](validation.md)) et par trois droits : l'administratrice confirme une délégation (FR-006),
  un copropriétaire dépose sa requête signée (FR-025), l'administratrice lit l'acte de vente qu'elle
  confirme (FR-013, FR-043). D'autres choix sont décidés par délégation du PO (FR-006, 020, 030, 032, 036,
  043). Le même jour, neuf autres choix sont décidés par délégation du PO : FR-006, 008, 014, 024, 034, 035,
  043 et 046. Cinq ouvrent un droit de lecture : FR-006, 008, 024, 043 et 046. Cinq précisions comptables le
  sont aussi : FR-016, 032, 033, 034 et 043. Après la validation croisée, d'autres le sont encore : FR-002,
  003, 004, 006, 008, 012, 013, 016, 021, 025, 026, 030 à 035, 040, 043, 045, 046 et 050. Le 2026-12-25,
  après les écrans, d'autres choix sont décidés par délégation du PO : FR-002 à 004, 008, 010, 011, 013,
  015, 016, 021 à 023, 025, 027, 034, 040 à 043, 045 et 046. Trois ouvrent une lecture : FR-002, 008 et 042.
- **Décidé par le PO le 2026-12-26** :
  - **Gardé** : qui prépare un titre ne le confirme pas (FR-004) ;
    [vingt lectures](matrice-des-roles.md#lectures-gardées-par-le-po) et
    [cinq précisions](matrice-des-roles.md#précisions-de-lectures-gardées-par-le-po), dont la matrice tient la
    liste ; la lecture des pièces des comptes, relevés bancaires compris, par le conseil, le commissaire et le
    comptable externe (FR-035) ; un exercice clos ne se rouvre jamais (FR-035), et la reprise se fige après une
    première clôture ou une vente confirmée (FR-016) ; le remboursement d'un avoir (FR-034) ; la commande du
    serveur (FR-050).
  - **Supprimé** : le délai imposé à un nouveau titre de syndic avant son premier constat (FR-004, FR-043).
  - **Le reste des choix décidés par délégation** est accepté comme base de travail. Le PO ne les a pas validés
    un par un, et peut revenir sur chacun.
  - **Réserves** : elles suivent le [tri en trois
    groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand), décidé par le PO le 2026-12-27, qui dit
    qui répond et avant quel moment. Elles portent sur quatre lectures (son propre vote, les appels d'un
    lot, l'adresse pour un recommandé, les participants sans successeur), la lecture des relevés bancaires,
    l'effacement d'une pièce, l'exercice clos et la reprise figée.
  - **Partout dans ce PRD**, « à confirmer par un juriste » ou « par un comptable » se lit selon ce tri. Les
    questions sont rangées en section 12.
  - **Le passage au code n'est pas accordé.** Il demande un accord séparé.
- **Décidé par le PO le 2026-12-27** :
  - **KoproGo obéit.** Il avertit, garde la trace, puis exécute. Il ne refuse que dans cinq cas (section 3).
    C'est une aide à la conformité, sans garantie.
  - Les [dix points](../domaine/modele-de-domaine.md) de la tête du modèle. Le classement des autres refus
    est décidé par délégation du PO.
  - Un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre le dossier. Une alerte part avant.
    Aucun paiement ne part, même urgent (FR-008, FR-042).
  - Une erreur sur un exercice clos se corrige par une écriture corrective dans l'exercice ouvert (FR-035).
  - Tout syndic sortant, échu, révoqué ou démissionnaire, lit le dossier pendant 90 jours après la fin de
    son mandat, pas au-delà. Déclarer la remise reste toujours possible (FR-042). L'effacement de ses
    données attend cette remise (FR-045).
  - Une assemblée tombée après l'échéance n'ouvre aucun droit nouveau (FR-008).
  - Ce qui complète ces décisions est décidé par délégation du PO.
- **Décidé par le PO le 2026-12-28** :
  - La trace des corrections de séance s'efface en même temps que les votes (FR-023). Cela précise D11.
  - Le second administrateur lit la lettre de démission ou l'acte de décès, jusqu'à sa confirmation (FR-004,
    FR-040).
  - Un devis unique sans motif s'inscrit après avertissement, « motif non donné » (FR-036). Cela remplace le
    motif obligatoire de D14.
  - Le syndic en fonction dépose le PV signé, quand la personne qui a convoqué sans syndic ne peut plus le
    faire (FR-008).
  - Un jugement inscrit par un syndic partie au procès n'a d'effet qu'après l'accord d'un administrateur, qui
    le lit (FR-026, FR-027).
  - Ce qui précise ces décisions est décidé par délégation du PO.
- **Date** : 2026-12-24
- **Vient de** : [product-brief.md](product-brief.md), version 2
- **S'appuie sur** : [modele-de-domaine.md](../domaine/modele-de-domaine.md) (règles
  T, M, A, B, G, C, S) et [normes.md](../domaine/normes.md) (articles)
- **Contrat d'API** : [koprogo.openapi.json](../../openapi/koprogo.openapi.json)

## 1. Résumé

La 0.1.0 tient la vie complète d'une ACP de **moins de vingt lots** : elle existe, elle
décide, elle compte, et elle dure quand son syndic change. Elle couvre le minimum légal,
rien de plus. Elle est entièrement neuve. L'infrastructure est chez Sluis.

Le périmètre est petit, le domaine ne l'est pas : le modèle porte aussi les règles que
la 0.1.0 ne montre pas encore. Les releases suivantes l'étendent sans le refaire.

## 2. Objectifs

| Objectif | Mesure |
|---|---|
| Une ACP est un jumeau exact de ses statuts | Quotités égales au total de l'acte, à l'unité |
| Aucune action sans titre | 0 cas d'usage d'ACP sans `AccesAcp`, 0 lecture croisée entre ACP |
| Une assemblée valable de bout en bout | De la convocation au registre, sans calcul fait à la main |
| Des comptes justes | Somme des parts égale à la charge, au centime, dans tous les cas |
| Aucun acte perdu ou retouché | Chaîne de preuve vérifiée, 0 donnée changée au départ du syndic |
| Chaque règle prouvée par le produit | 100 % des règles de la section 6 ont un parcours réel |

## 3. Périmètre

### Dans la 0.1.0

- Une ACP de moins de vingt lots, sans compter caves, garages et parkings.
- Ses statuts, ses lots, ses titulaires, ses mandats.
- Ses assemblées, avec présence sur place ou à distance, notée au bureau de séance.
- Une petite comptabilité autonome et simplifiée (C16).
- Ses contrats, devis, litiges, ventes de lots et changements de syndic.
- L'envoi par courriel, ou un document prêt pour le recommandé.
- Le PV imprimé, signé sur papier, puis déposé.

### Plus tard

| Quand | Quoi |
|---|---|
| **0.2.0** | Module comptable des grandes ACP : plan comptable normalisé, vingt lots et plus |
| **0.2.0** | Conseil obligatoire et associations partielles, qui viennent avec ces ACP |
| **0.2.0** | Saisie d'un grand nombre de lots, situation de départ comprise. En 0.1.0, un champ par lot |
| Ensuite, à ordonner | Décision écrite unanime (G20), signature électronique, vote en ligne, relances, lecture des extraits bancaires, néerlandais, dissolution (B10) |
| Après le noyau | Briques : travaux, voisinage, énergie, objets connectés |

### Quand une ACP atteint vingt lots

- À l'inscription : le produit refuse de figer l'acte et dit pourquoi. La 0.1.0 ne sait pas tenir ses comptes (cas 4).
- Par division de lots, plus tard : l'acte modificatif s'inscrit, car c'est la réalité.
  L'exercice en cours se termine et s'exporte. Aucun nouvel exercice simplifié ne
  s'ouvre.

### Ce que la loi demande et que le produit ne fait pas

Il le dit au syndic, qui le fait lui-même : mettre à jour la fiche BCE de l'ACP, poster les
recommandés, afficher les documents à l'entrée, tenir le registre au siège, et suivre
les actes notariés.

### Une aide à la conformité, sans garantie

KoproGo aide à respecter la loi. Il ne garantit pas la conformité. **Il obéit** : il avertit, garde la
trace, puis exécute. Il ne refuse que dans [cinq
cas](../domaine/modele-de-domaine.md#une-aide-pas-une-garantie), que le modèle définit. (PO, 2026-12-27)

| Cas | Ce qui est refusé |
|---|---|
| 1 | Agir sans titre |
| 2 | Modifier un acte validé |
| 3 | Enfreindre la loi sur les données personnelles |
| 4 | Saisir l'impossible : calcul faux, doublon, ordre impossible, état dépassé |
| 5 | Se passer d'une protection des comptes, de l'argent ou du service |

- **Un seul avertissement par acte**, avec deux boutons : corriger, ou continuer. La liste des situations
  est fermée, et le modèle la tient : [« Les
  avertissements »](../domaine/modele-de-domaine.md#les-avertissements). Ce PRD ne la recopie pas. (Décidé
  par délégation du PO)
- **Ce qu'il dit** : le fait, puis le risque. Il ne montre jamais plus que le titre n'ouvre. Un oubli sans
  risque légal donne une ligne sous le champ, sans avertissement. (Décidé par délégation du PO)
- **Ce qu'il ne change pas** : l'acte ne devient pas valable pour autant, et un calcul reste ce qu'il est.
  (PO, 2026-12-27, pour les votes)
- **Sa trace** dit tout ce qui a été montré, et que la personne a continué. Elle se lit avec l'acte, par qui
  le lit déjà, et par personne d'autre. (Décidé par délégation du PO) Deux exceptions : certains votes
  (FR-023), et la partie adverse d'un litige (FR-027).
- **Le texte « aide, pas garantie »** s'affiche au premier usage, et reste sur la page « à propos » (section
  8). (Décidé par délégation du PO)

**Comment le lire dans les tests.** « Après avertissement » se prouve toujours en quatre points :
l'avertissement est montré, avec le fait et le risque ; la personne continue, et l'acte est exécuté ; la
trace existe, avec ce qui a été montré ; si la personne renonce, rien n'est écrit. « Sans avertissement » se
prouve aussi : aucun message ne s'affiche. Un scénario `@negative` contient toujours un refus d'un des cinq
cas. (Décidé par délégation du PO)

### Trois limites de la comptabilité

Décidé par délégation du PO. L'écran de la reprise les dit au syndic.

- **Le roulement permanent ne s'augmente pas.** Aucun geste ne l'appelle en 0.1.0. Il vaut ce que
  la reprise a inscrit, ou ce que laisse la dernière clôture. Une ACP neuve part du montant donné à
  la reprise, zéro au besoin : une vente n'y rend alors aucun roulement.
- **Des travaux appelés avant la reprise et pas encore facturés ne se suivent pas à part.** Leur
  argent entre dans la différence entre le roulement du jour et le permanent. La première clôture
  le rendrait aux lots. L'écran conseille de faire la reprise une fois ces travaux facturés. (À
  confirmer par un comptable)
- **La reprise se fige.** Elle ne se corrige plus dès qu'un exercice est clos ou qu'un transfert est
  confirmé (FR-016). Corriger les premiers titulaires d'un lot ne la fige pas (FR-043). (À confirmer par
  un comptable)

### Ce qui ne se corrige pas au démarrage

Décidé par délégation du PO. Toute autre saisie du démarrage a son geste de correction : voir le
[modèle](../domaine/modele-de-domaine.md), section 5.

- **Une ACP inscrite en trop** reste, vide et sans syndic (FR-001).
- **Le début d'exercice** ne se change plus après le premier appel ou la première charge (FR-014).
- **Un premier compte bancaire mal saisi** se remplace comme les autres, sept jours après. L'écran
  conseille de ne rien appeler pendant ces sept jours (FR-014).
- **Les premiers titulaires d'un lot** ne se corrigent plus après une clôture, ou après un transfert
  confirmé de ce lot. Un transfert rectificatif inscrit alors la bonne personne, et l'argent d'avant passe à
  elle par une écriture corrective. Si le lot a changé de mains depuis la reprise, il se règle entre les
  personnes (FR-043). (À confirmer par un comptable)
- **Un lot saisi en trop** ne se retire plus dès qu'un montant est inscrit à son nom (FR-012, cas 4).

### Une erreur après une clôture, ou après une vente confirmée

Un exercice clos ne se rouvre jamais. Une **écriture corrective** s'ajoute dans le plus ancien exercice ouvert,
personne par personne, et cite l'erreur d'origine (FR-035). (PO, 2026-12-27, à confirmer par un comptable) Elle
sert dans ces cas :

- une vente apprise après une clôture, ou une vente confirmée avec une erreur de date ou de procuration
  (FR-043) ;
- des quotités mal recopiées (FR-012) ;
- un mauvais acheteur, ou de mauvais premiers titulaires (FR-043) (Décidé par délégation du PO) ;
- l'issue d'un procès, connue ou corrigée après la clôture, ou une charge liée à un litige déjà jugé, ou qui
  ne l'est plus (FR-027) (Décidé par délégation du PO) ; inscrit par un syndic partie au procès, le jugement
  compte au jour de l'accord (FR-027) (Décidé par délégation du PO) ;
- un litige corrigé, sur le rôle de l'ACP ou la partie adverse (FR-027). (Décidé par délégation du PO)

Elle ne couvre ni une reprise figée, ni un acte plus ancien oublié, ni l'accord entre un vendeur et un acheteur.
(Décidé par délégation du PO)

### Des ventes que la 0.1.0 ne traite pas

Décidé par délégation du PO.

- **Sans syndic en fonction**, mandat échu compris, personne ne constate une vente. Elle attend qu'un
  syndic, même provisoire, soit désigné. Elle vaut au jour de l'acte (FR-043). (À confirmer par un juriste)
- **Un acte daté du jour de la reprise des comptes, ou d'avant**, est refusé. L'acheteur est alors le
  premier titulaire, inscrit ou corrigé comme tel (FR-043).
- **Un acte plus ancien, oublié**, ne s'inscrit plus une fois qu'un acte plus récent du même lot est
  confirmé. Les personnes le règlent entre elles (FR-043).
- **Une vente apprise après la division du lot** se constate sur chaque lot né de lui, au plus tôt au jour
  de la division (FR-012).

## 4. Mots

Le glossaire du brief (section 8) est figé. S'y ajoutent :

| Mot | Sens |
|---|---|
| **Détention** | Le droit d'une personne sur un lot : propriété, indivision, usufruit, nue-propriété |
| **Mandataire de lot** | La personne désignée par les titulaires d'un lot partagé |
| **Représentant** | La personne physique par qui agit une société mandataire |
| **Clé de répartition** | La règle des statuts qui partage une charge |
| **Présence** | Le fait d'être présent ou représenté, noté au début de la séance |
| **Passation** | La remise du dossier d'un syndic sortant |
| **Mandat échu** | Un mandat dont le dernier jour est passé. Il ne permet plus que de remettre le dossier |
| **Syndic sortant** | Une personne dont le mandat de syndic est fini : échu, révoqué ou terminé par une démission. Un titre clos pour « erreur de saisie » ne rend personne sortant, un syndic reconduit non plus. Après un décès ou une dissolution, il n'y a pas de syndic sortant |
| **Écriture corrective** | Des lignes ajoutées dans l'exercice ouvert, qui corrigent une erreur sur un exercice clos |
| **Annonce** | L'avis d'un fait envoyé aux copropriétaires |
| **Avertissement** | Un message, juste avant de confirmer un acte, qui dit un fait et son risque. La personne corrige ou continue |
| **Ligne sous le champ** | Une mention qui signale un oubli sans risque légal, comme un motif. Elle n'arrête rien |

## 5. Modules

| Module | Exigences | Incrément |
|---|---|---|
| Titres et accès | FR-001 à FR-009 | 1, sauf FR-008 au 4 |
| Statuts et lots | FR-010 à FR-016 | 1, sauf les soldes de FR-016 au 3 |
| Assemblée | FR-020 à FR-027 | 2 |
| Comptes | FR-030 à FR-036 | 3 |
| Dossier | FR-040, FR-041, FR-045, FR-046 | 1 |
| Dossier | FR-042, FR-043, FR-044 | 4 |
| Serveur | FR-050 | 1, avant FR-001 |

## 6. Exigences fonctionnelles

### Les données d'essai

Toutes fictives. Les scénarios les réutilisent.

**Les Tilleuls**, 1 000 quotités, 8 lots, dont 6 comptent pour les seuils légaux.

| Lot | Quotités | Titulaire |
|---|---|---|
| A1 | 160 | Bruno, aussi syndic |
| A2 | 160 | Nadia |
| B1 | 160 | Paul, membre du conseil |
| B2 | 160 | Lin |
| C1 | 150 | Omar |
| C2 | 150 | Ève et Marc, en indivision |
| G1, garage | 30 | Bruno |
| G2, garage | 30 | Lin |

**Le Parc**, 1 000 quotités, 11 copropriétaires : un promoteur en a 800, dix autres
en ont 20 chacun, un lot par personne, soit onze lots. Elle sert au quorum par trois
quarts et au plafonnement des voix.

**Les Bornes**, 1 000 quotités, 11 copropriétaires, un lot chacun : L1 a 199, L2 a 1, L3 a
241, L4 a 220, L5 a 240, L6 a 49, et L7 à L11 ont 10 chacun. Elle sert aux bornes exactes,
que Les Tilleuls ne peuvent pas atteindre :

| Borne | Qui | Résultat |
|---|---|---|
| Un cinquième | L1 et L2, 200 ; L1 seul, 199 | Atteint ; « sous le seuil » |
| Quorum par quotités | L3, L4, L5 et L6 : 750, et 4 têtes sur 11 | Manqué : il faut plus de 750 |
| Quorum par têtes et moitié | L4, L5, L7 à L10 : 6 têtes sur 11, 500 quotités | Atteint : la moitié des quotités suffit |
| Quorum, une quotité de moins | L1, L2, L4, L6, L7 à L9 : 7 têtes sur 11, 499 quotités | Manqué |
| Plus de trois procurations | L6 porte L2 et L7 à L11 : 100 voix, la sienne comprise | Permis : 10 % juste |
| Moitié des voix | L3 pour, 241 ; L5 et L2 contre, 241 | Refusé |
| Deux tiers | L3 et L1 pour, 440 ; L4 contre, 220 | Adopté : 440 sur 660 |
| Deux tiers, une voix de moins | L5 et L1 pour, 439 ; L4 et L2 contre, 221 | Refusé |
| Deux tiers, à une fraction près | L5 et L1 pour, 439 ; L4 contre, 220 | Refusé : il en faut 440 sur 659 |
| Quatre cinquièmes | L3 à L11 pour, 800 ; L1 et L2 contre, 200 | Adopté : 800 sur 1 000 |
| Quatre cinquièmes, de peu | L3 à L10 pour, 790 ; L1 et L2 contre, 200 | Refusé : il faut 792 sur 990 |

Dans les lignes de vote, les autres présents s'abstiennent.

### Module : Titres et accès

#### FR-001 : Inscrire une ACP
- **En tant qu'**administratrice, **je veux** inscrire une ACP sur pièce, **afin
  qu'**elle existe avant toute autre donnée.
- **Règles** : A2, B7, S1, S4. **Loi** : 3.86 § 1. **Brief** : capacité 1.
- **Critères** :
  - Étant donné les statuts transcrits, quand Sofia inscrit « Les Tilleuls » avec son
    numéro d'entreprise, alors l'ACP existe, sans syndic.
  - **Numéro d'entreprise.** Quand un document de l'ACP sort du produit, alors il porte son nom légal et ce
    numéro : convocation, PV, appel de fonds, décompte, dossier de vente, liste, export, inventaire de la
    remise, lettre et courriel. Personne ne le retape : il vient de l'inscription. (Loi, 3.86 § 1er) S'il
    manque encore, le document sort avec « numéro à compléter ». Corrigé, il vaut pour les documents
    suivants. (Décidé par délégation du PO)
  - Le fichier de la preuve de transcription des statuts est joint à l'inscription et devient la première
    pièce de l'ACP. Sans lui, l'ACP s'inscrit, marquée « preuve à joindre », avec une ligne sous le champ.
    (Décidé par délégation du PO)
  - Nom, situation, numéro ou dates mal saisis : Sofia envoie une nouvelle inscription, qui cite celle
    qu'elle remplace, avec sa pièce. L'écran demande le motif ; sans réponse, elle se marque « motif non
    donné ». Le dossier de l'ACP ne change pas, les deux inscriptions restent lisibles, et tous les
    copropriétaires sont prévenus. Les documents déjà sortis restent. (Décidé par délégation du PO)
  - Limite de la 0.1.0 : une ACP inscrite en trop reste, vide et sans syndic. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : inscription complète avec sa pièce ; nom corrigé par une nouvelle inscription, le document
    suivant porte le bon nom et tous sont prévenus ; chaque sorte de document de la liste ci-dessus porte le
    numéro d'entreprise.
  - `@negative` : numéro d'entreprise invalide, refusé et l'ACP n'existe pas ; Sofia connectée sans second
    facteur, le refus demande son code.
  - `@edge` : même numéro inscrit deux fois en même temps, une seule ACP créée ; numéro corrigé vers celui
    d'une autre ACP, refusé ; ACP inscrite sans la preuve : elle existe, « preuve à joindre », la ligne
    disparaît une fois le fichier déposé ; ACP inscrite sans numéro, sa liste des participants sort avec
    « numéro à compléter », sans avertissement ; remplacement sans motif, il passe, « motif non donné » ;
    numéro corrigé, l'appel suivant porte le nouveau et l'appel déjà parti garde l'ancien ; inscription
    corrigée deux fois, la dernière compte et les trois se lisent.
  - `@security` : une personne non administratrice est refusée, pour inscrire comme pour remplacer.

#### FR-002 : Inscrire une personne
- **En tant qu'**administratrice, **je veux** inscrire une personne une seule fois,
  **afin qu'**elle retrouve toutes ses ACP avec un seul compte.
- **Règles** : A5, G2, S1, S4. **Brief** : capacité 2.
- **Critères** :
  - Quand Sofia inscrit Claire avec un courriel, alors Claire reçoit un lien d'activation à usage unique.
  - Étant donné Claire déjà inscrite, quand on l'inscrit de nouveau, alors le produit propose de chercher la
    fiche existante, ou de l'inscrire sans courriel.
  - Omar n'a pas de courriel : il est inscrit sans compte et reçoit tout sur papier.
  - **Une seule règle pour tout courriel saisi par Sofia.** Il est « à confirmer » jusqu'à l'usage du
    lien d'activation, à l'inscription comme après. D'ici là, seuls le lien et son renvoi partent à
    cette adresse. Tout le reste part sur papier. (Décidé par délégation du PO)
    - Un syndic s'inscrit avec un courriel, même à confirmer. Il n'agit qu'une fois son compte ouvert.
    - **Ajouter, remplacer ou retirer**, tant que le lien n'a pas servi : Omar le demande, et Sofia passe
      par l'inscription, en visant sa fiche. Il faut un code de moins de quinze minutes. L'écran demande un
      motif ; sans réponse, le geste passe et la trace dit « motif non donné ». Une trace garde le geste et
      son motif.
    - **Adresse postale** : tant que le compte n'est pas ouvert, Sofia la corrige aussi, à la demande
      d'Omar, par le même geste et aux mêmes conditions. Un geste change une seule chose : le courriel
      ou l'adresse. Sofia poste elle-même l'annonce, à l'ancienne et à la nouvelle adresse (FR-046).
      Limite de la 0.1.0 : le produit ne lui montre pas l'ancienne, elle la reprend de ses papiers.
    - Remplacer ou retirer annule aussitôt l'ancien lien et efface l'ancien courriel. Un nouveau lien
      part au nouveau courriel, s'il y en a un.
    - Chacun de ces gestes est annoncé à Omar sur papier, et à lui seul s'il n'est ni syndic, ni
      représentant d'une société syndic. Pour une adresse, le syndic et le conseil voient seulement qu'elle
      a changé, sans la lire (FR-046). La première inscription ne demande ni ce motif, ni cette annonce,
      mais la personne est informée, comme dit plus bas.
    - **Syndic dont le compte n'est pas ouvert**, ou représentant d'une société syndic : un courriel ajouté,
      remplacé ou retiré, par Sofia ou par la commande du serveur, est annoncé à tous les copropriétaires de
      chaque ACP où son titre est inscrit. L'annonce ne montre pas le courriel. (Décidé par délégation du
      PO)
    - **Fiche d'une administratrice** : aucune autre administratrice n'en change le courriel ni l'adresse,
      compte ouvert ou non. Seule la commande du serveur le fait (FR-050). La personne garde ses propres
      gestes sur son compte ouvert (FR-045). (Décidé par délégation du PO)
    - **Lien utilisé** : le compte est ouvert. Sofia ne peut plus ajouter, remplacer ni retirer : c'est
      refusé et rien ne change. Seul Omar change son courriel et son adresse (FR-045). Un accès fermé
      rouvre la saisie (FR-050).
    - **Lien expiré** : le courriel reste à confirmer, et Omar demande un nouveau lien (FR-003). Jamais
      confirmé, le courriel s'efface quatre-vingt-dix jours après sa saisie. Un renvoi du lien ne
      prolonge pas ce délai, un remplacement le recommence. La fiche reste, sans courriel, et Sofia peut
      en saisir un autre.
    - **Essais limités** : trente ouvertures d'un lien d'activation par quinze minutes et par origine.
      Ensuite, la réponse est « trop d'essais », la même pour un lien valable ou inconnu. Les autres
      origines n'en souffrent pas. (Décidé par délégation du PO) `[hypothèse à valider]`
    - **Une autre fiche porte déjà ce courriel**, confirmé ou à confirmer : c'est refusé. Sofia remplace ou
      retire d'abord celui de la fiche fausse. Les deux fiches ne se fusionnent pas. Sofia ne l'apprend
      qu'en inscrivant une personne ou en changeant sa fiche, et le refus ne dit pas à qui est ce courriel.
      Partout ailleurs, la réponse est la même pour tous : « Si ce courriel peut servir, un lien part. »
      (Décidé par délégation du PO)
    - Limite de la 0.1.0 : un courriel ne sert qu'à une personne. Si deux époux le partagent, l'un des
      deux reste sur papier.
    - Un courriel confirmé ne vaut pas accord pour être convoqué par courriel. Omar dépose cet accord
      lui-même (FR-021). D'ici là, sa convocation part en recommandé.
  - Un fournisseur n'est pas inscrit : la personne qui encode la facture écrit son nom.
  - **Informer la personne inscrite.** Une personne inscrite par une autre apprend qui tient ses données,
    lesquelles, d'où elles viennent, pourquoi, combien de temps, et ses droits : à son premier message, et
    un mois au plus après son inscription. Sans courriel confirmé, elle le reçoit sur papier. (Loi, RGPD,
    article 14, § 3) Le moyen et les textes sont en attente (section 12).
  - **Homonymes.** Quand la recherche rend plusieurs personnes du même nom, Sofia lit la commune de chacune,
    et rien d'autre de leur adresse. Ni code postal, ni courriel, ni téléphone, ni date de naissance. Sans
    homonyme, la commune est absente. (Gardé par le PO le 2026-12-26)
  - Même nom et même commune : l'écran dit de vérifier avec le syndic, sur la pièce, hors de l'écran. (Gardé
    par le PO le 2026-12-26)
  - **Avant d'inscrire.** Si une fiche porte déjà ce nom, sans compter majuscules, accents ni espaces, rien
    n'est inscrit d'abord. Sofia voit ce que rend la recherche, et rien de plus. Elle prend la fiche
    existante, ou confirme qu'il s'agit d'une autre personne. Un homonyme inscrit entre-temps lui est montré
    à son tour. (Décidé par délégation du PO)
    - Une trace garde les identifiants des fiches montrées et sa confirmation, sans aucun nom. (Décidé par
      délégation du PO)
    - Une fiche effacée n'est jamais montrée. (Décidé par délégation du PO)
  - Une fiche effacée ne se complète ni ne se corrige : c'est refusé. Sofia inscrit la personne de nouveau
    (FR-045). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : un humain, puis une société ; fiche d'Omar, sans courriel ni compte, complétée par Sofia : le
    lien part à la nouvelle adresse et ouvre un compte, et le reste de la fiche ne change pas ; courriel mal
    saisi à l'inscription, remplacé avant l'usage du lien, le nouveau lien ouvre le compte ; adresse d'Omar
    corrigée à sa demande, rien d'autre ne change dans sa fiche ; courriel de Claire, syndic au compte pas
    ouvert, remplacé : tous les copropriétaires de ses deux ACP sont prévenus ; deux personnes du même nom,
    Sofia lit la commune de chacune et choisit la bonne fiche ; nom déjà porté par une fiche, Sofia confirme
    une autre personne, elle est inscrite et la trace le dit.
  - `@negative` : courriel mal formé ; un syndic inscrit sans courriel ; courriel saisi sur la fiche de
    Nadia, qui a un compte, refusé et rien ne change ; courriel de Nadia, confirmé, saisi pour Omar,
    refusé ; de même si ce courriel est encore à confirmer sur la fiche de Nadia : les deux fiches restent
    telles quelles et aucun lien ne part ; adresse de Nadia, qui a un compte, refusée ; Sofia change le
    courriel ou l'adresse de Rosa, seconde administratrice, compte ouvert ou non, refusé et rien ne change ;
    courriel déjà pris à l'inscription : refusé, le refus propose de chercher la fiche ou d'inscrire sans
    courriel ; courriel ou adresse envoyés sur la fiche de Nadia, effacée : refusé, rien ne change, et le
    refus dit de l'inscrire de nouveau ; nom déjà porté et envoyé sans confirmation : rien n'est inscrit, et
    les homonymes sont montrés.
  - `@edge` : lien d'activation expiré, ou déjà utilisé : refusé, et la personne en demande un nouveau ;
    après un remplacement ou un retrait, l'ancien lien est refusé ; courriel de Nadia saisi par erreur pour
    Omar, retiré, puis accepté pour Nadia ; lien renvoyé au quatre-vingtième jour, le courriel s'efface
    quand même au quatre-vingt-onzième ; remplacé, le délai repart ; courriel jamais confirmé, présent au
    quatre-vingt-dixième jour, effacé au quatre-vingt-onzième, la fiche reste et Sofia en saisit un autre ;
    courriel à confirmer, une annonce est à poster et aucun courriel ne part, sauf le lien ; courriel
    confirmé sans accord déposé : la convocation suivante part en recommandé ; Omar dépose son accord, celle
    d'après part par courriel ; deux ajouts en même temps sur sa fiche, un seul passe et un seul lien part ;
    deux ajouts l'un après l'autre, le second remplace le premier ; adresse corrigée, Sofia voit qu'elle
    doit poster l'annonce aux deux adresses, l'ancienne et la nouvelle ; adresse corrigée pendant qu'un
    courriel est à confirmer, le lien envoyé reste bon ; courriel de Claire ajouté, puis retiré, chaque
    geste a son annonce à tous ; première inscription de Claire avec un courriel, aucune annonce de
    courriel ; un seul résultat, la commune est absente ; même nom et même commune, l'écran dit de vérifier
    avec le syndic, et rien de plus n'est montré ; le même nom écrit sans accent ou avec deux espaces est
    reconnu ; un homonyme inscrit pendant que Sofia confirme : il lui est montré, et rien n'est encore
    inscrit ; seule une fiche effacée portait ce nom, rien n'est montré ; trentième ouverture d'un lien en
    quinze minutes, acceptée, la suivante refusée ; courriel ou adresse changés sans motif, le geste passe,
    une ligne s'affiche sous le champ et la trace dit « motif non donné ».
  - `@security` : l'activation ne révèle pas si un courriel est connu ; Bruno, syndic, ne complète pas la
    fiche d'Omar ; ajouter, remplacer ou retirer un courriel avec un code de plus de quinze minutes est
    refusé ; après l'ajout, Bruno et Paul voient qu'il faut poster l'annonce à Omar, sans lire ni son
    adresse, ni son courriel ; un geste qui envoie à la fois un courriel et une adresse, ou un autre nom,
    est refusé et rien ne change ; avec un code de plus de quinze minutes, Sofia ne corrige pas une adresse,
    mais inscrit encore une personne ; l'annonce à tous d'un courriel de syndic changé ne montre pas ce
    courriel ; seule Sofia, comme administratrice, reçoit la commune ; ni rue, ni code postal, ni courriel,
    ni téléphone, ni date de naissance ne la suit ; le refus d'un courriel déjà pris ne nomme personne ; la
    trace d'une confirmation d'homonyme ne contient aucun nom ; passé la limite d'ouvertures, la réponse ne
    dit pas si le lien existe, et une autre origine ouvre encore le sien.

#### FR-003 : Se connecter et choisir son titre
- **En tant que** personne inscrite, **je veux** choisir l'ACP et le titre sous lequel
  j'agis, **afin que** chaque acte dise à quel titre il est fait.
- **Règles** : T3, T6. **Brief** : capacité 2.
- **Critères** :
  - Étant donné Bruno, copropriétaire et syndic, quand il convoque, alors l'acte porte
    son titre de syndic.
  - Étant donné une administratrice ou un syndic, alors le second facteur est exigé. Il l'est
    aussi de tout titre qui valide, paie ou appelle, comme Karim ou un délégué.
  - Un mot de passe compte quinze caractères au moins. Un mot de passe trop connu est refusé, sur une liste
    locale. Un **geste sensible** demande un code de moins de quinze minutes, ou le mot de passe pour qui
    n'a pas de second facteur. Sinon le refus le dit : on se reconnecte, puis on recommence.
  - Les gestes sensibles : inscrire ou confirmer un titre ou une détention, confirmer une délégation ou une
    vente, ouvrir un dépannage, changer le compte de l'ACP, remettre un lien de vente, rembourser un avoir
    (FR-034), changer son courriel (FR-045), remplacer son second facteur, changer le courriel ou l'adresse
    d'une fiche (FR-002), constater un transfert ou une correction ou les dire sans suite (FR-043), clore un
    titre ou retirer une délégation, valider un acte de base, inscrire le mandataire d'un lot (FR-013),
    remplacer un litige (FR-027), et demander l'effacement de ses données (FR-045). L'inscription simple
    d'une personne n'en est pas un, ni inscrire un litige, sa fin ou un jugement. (Décidé par délégation du
    PO)
  - Téléphone et codes de secours perdus : seule la commande du serveur rend l'accès (FR-050).
  - **Page « à propos »** (section 8). Elle se lit sans compte, depuis chaque écran : l'éditeur et ses
    mentions légales, le contact, la licence `AGPL-3.0-only`, l'absence de garantie, la version qui tourne
    et un lien vers le code de cette version exacte. (AGPL, articles 5 et 13 ; Code de droit économique,
    XII.6 ; la page est décidée par délégation du PO)
  - **Texte « aide, pas garantie »** (section 8) : il s'affiche à la première connexion, sans case à cocher,
    et reste sur la page « à propos ». (Décidé par délégation du PO)
  - Quand Bruno prépare son second facteur, alors il voit le secret une seule fois. Il
    l'active avec un code, puis reçoit ses codes de secours, une seule fois.
  - Bruno a oublié son mot de passe, ou son lien a expiré : il donne son courriel et
    reçoit un nouveau lien à usage unique. Ses sessions sont fermées et le second facteur
    reste exigé.
  - Un nouveau lien ne prolonge pas la garde d'un courriel à confirmer : elle compte depuis sa saisie.
    Une fois ce courriel effacé, aucun lien ne part, et la réponse reste la même (FR-002).
  - Un lien ne sert qu'à son usage : premier accès, mot de passe oublié, ou courriel à confirmer.
    Les deux premiers posent un mot de passe. Le troisième n'en demande pas, n'en pose pas et
    n'ouvre pas de session. (Décidé par délégation du PO)
  - Une connexion refusée donne toujours le même message : vérifier le courriel, le mot de passe
    et, si on en a un, le code. Il ne dit pas lequel est faux.
  - **Essais limités.** Les essais sont ralentis, par compte et par origine. Cent échecs de suite au plus,
    en tout. Au quatre-vingt-dixième, le mot de passe ne suffit plus hors d'un appareil reconnu : il faut un
    nouveau lien. Les dix derniers sont gardés aux appareils reconnus, tous ensemble. (Décidé par délégation
    du PO) `[hypothèse à valider]`
  - **Appareil reconnu** : un appareil où la personne a réussi une connexion entière, second facteur compris
    si elle en a un. Il n'ouvre rien à lui seul, ne remplace ni le mot de passe, ni le second facteur, et ne
    vaut que pour cette personne. (Décidé par délégation du PO)
    - Il cesse de l'être 90 jours après sa dernière connexion entière, après dix échecs sur les appareils
      reconnus, et aussitôt si le mot de passe change, si l'accès est fermé, si la fiche est effacée ou
      après une restauration. (Décidé par délégation du PO) `[hypothèse à valider]`
    - Une connexion réussie sur un appareil reconnu ne lève pas la demande de nouveau lien ailleurs. (Décidé
      par délégation du PO)
- **Tests** :
  - `@happy` : connexion, puis choix d'un titre parmi deux ; second facteur préparé, puis activé ; mot de
    passe oublié, puis changé ; après quatre-vingt-dix échecs venus d'ailleurs, Bruno entre encore depuis
    son appareil reconnu, avec son mot de passe et son code.
  - `@negative` : mauvais mot de passe, mauvais code, code absent ; mot de passe trop connu, refusé ; après
    quatre-vingt-dix échecs, le bon mot de passe est refusé hors d'un appareil reconnu, et un nouveau lien
    rend l'accès.
  - `@edge` : aucun titre en cours, la personne ne voit que ses propres données ; un code de secours sert
    une fois, le second essai est refusé ; un nouveau lien annule le précédent ; code de quatorze minutes,
    le geste sensible passe ; de seize minutes, il est refusé, puis passe après une nouvelle connexion ;
    avec ce même code de seize minutes, Bruno inscrit un litige, puis sa fin sans jugement, puis un
    jugement : trois fois accepté ; sans second facteur, Nadia redonne son mot de passe, puis demande son
    effacement ; après quatre-vingt-neuf échecs, le bon mot de passe passe encore, ralenti ; dixième échec
    sur les appareils reconnus, plus aucun n'est reconnu ; appareil reconnu au quatre-vingt-dixième jour,
    plus au quatre-vingt-onzième.
  - `@security` : essais répétés ralentis, session révoquée inutilisable ; même réponse et même durée pour
    un courriel inconnu, un mot de passe faux ou un code absent ; envois limités ; après un nouveau mot de
    passe, agir comme syndic ou remplacer le second facteur sans l'avoir passé est refusé ; Karim, qui paie,
    est refusé sans second facteur ; un lien de confirmation d'un courriel ne pose aucun mot de passe ; pour
    chaque geste sensible de la liste, un code de plus de quinze minutes est refusé, le refus dit quoi
    faire, et rien ne change ; de même pour Bruno qui remplace un litige avec un code de seize minutes : le
    premier litige reste seul en vigueur ; sur un appareil reconnu, le code reste demandé ; une marque
    d'appareil finie, inventée ou d'une autre personne compte comme absente ; la réponse est la même avec ou
    sans marque, pour un courriel connu ou inconnu ; mot de passe changé, accès fermé ou fiche effacée :
    l'appareil n'est plus reconnu.

#### FR-004 : Inscrire et clore un titre
- **En tant qu'**administratrice, **je veux** inscrire un titre sur pièce, **afin que**
  la personne agisse pour cette ACP, et pour elle seule.
- **Règles** : A1, M1, M4, M8, M10, M11, M14, M15, M16, M17, M18, M19, M20, T7, T8, T10, S1,
  S3, S4, S6.
  **Loi** : 3.89 §§ 1, 2, 3, 7, 8 et 9, 3.90 § 3, 3.91, 3.92 § 2. **Brief** : capacité 2.
- **Critères** :
  - Étant donné un PV validé qui nomme Claire, quand le mandat est préparé, alors Sofia
    lit ce PV, et lui seul, le confirme, et les copropriétaires en sont avertis. Avant
    cela, Claire ne peut rien. Après deux jours d'attente, l'ACP est prévenue.
  - Dans la liste de ses ACP, Sofia voit combien de confirmations l'attendent, et depuis quand
    chaque titre est prêt.
  - **Mandat voté pour plus de trois ans.** Le titre s'inscrit avec la durée votée, après avertissement. Le
    pouvoir s'arrête au bout de trois ans, et le syndic est alors échu (FR-008). (PO, 2026-12-27) L'écran
    montre les deux dates. L'alerte avant l'échéance suit la fin du pouvoir. (Décidé par délégation du PO, à
    confirmer par un juriste)
    - Exemple : quatre ans votés le 12 avril 2028, avec effet ce jour. Durée votée jusqu'au 11 avril 2032,
      pouvoir jusqu'au 11 avril 2031 compris. L'alerte part le 11 janvier 2031. Le 12 avril 2031, le syndic
      est échu.
  - **Syndic nommé par une assemblée.** Qui inscrit son titre d'après un PV dit le jour de l'assemblée et
    qui l'a convoquée : un syndic, les personnes qui le peuvent sans syndic (FR-008), ou un juge. Sans l'un
    des deux, le titre s'inscrit, « convocation non précisée », avec une ligne sous le champ. (Décidé par
    délégation du PO)
    - L'administratrice lit les deux avant d'inscrire ou de confirmer. S'ils ont changé depuis, rien n'est
      inscrit, et elle relit. Elle seule les lit avec le titre. La trace les garde, avec la personne qui les
      a déclarés. (Décidé par délégation du PO)
    - **Assemblée contestable** : tenue un jour sans syndic en fonction, alors qu'un syndic l'avait
      convoquée, ou convoquée par un syndic déjà échu. Le titre s'inscrit après avertissement, montré avant
      l'inscription et avant la confirmation. (Décidé par délégation du PO, à confirmer par un juriste)
    - Exemple : le mandat de Bruno finit le 31 mars 2028. L'assemblée qu'il avait convoquée se tient le 12
      avril et élit Claire. « Le mandat du syndic qui a convoqué a pris fin le 31 mars 2028, avant
      l'assemblée du 12 avril. Cette élection peut être contestée. » Le titre de Claire s'inscrit.
      Entre-temps, Bruno reste sans pouvoir. (Décidé par délégation du PO)
    - **Sans avertissement** : assemblée tenue le dernier jour du mandat ; tenue un jour où un autre syndic,
      même provisoire, était en fonction, si celui qui l'a convoquée l'était le jour de l'envoi ; convoquée
      sans syndic, ou par un juge. Le jour de l'assemblée compte, ni celui du PV, ni celui du dépôt. (Décidé
      par délégation du PO)
    - Une décision donne un seul titre : déjà inscrit, il ne se prépare pas une seconde fois quand le PV est
      signé ou déposé ensuite. Ce serait un doublon (cas 4). (Décidé par délégation du PO)
  - **Un seul syndic à la fois.** Le dernier jour d'un mandat compte en entier : le suivant commence au plus
    tôt le lendemain. Le mandat de Bruno finit le 31 mars 2028 : Claire commence le 31 mars, refusé ; le 1er
    avril, accepté. Un syndic provisoire adjoint est à part. (Décidé par délégation du PO)
  - **Syndic nommé par un juge.** L'assemblée ne le révoque pas : clore ce titre sur une décision
    d'assemblée est refusé (cas 1). (PO, 2026-12-27)
  - **Syndic élu au conseil ou commissaire.** Le titre s'inscrit après avertissement. Il n'ouvre rien de
    plus que ce titre, et le syndic ne dépose pas le rapport de contrôle. (Décidé par délégation du PO)
  - **Syndic élu par une décision « adoptée selon le PV » ou « sans quorum »** (FR-022, FR-024). Il reçoit
    son titre, avec avertissement et second administrateur. (PO, 2026-12-27) Ce point est écrit ici, et
    nulle part ailleurs : FR-006, FR-022 et FR-024 y renvoient.
    - Le PV signé est déposé. Une administratrice prépare le titre, une autre le confirme. Aucune ne
      l'inscrit seule, et la règle « qui prépare un titre ne le confirme pas » s'applique aussi. (PO,
      2026-12-27)
    - L'avertissement se montre avant la préparation, puis avant la confirmation : « Cette décision est sans
      quorum. Cette élection peut être contestée. » ou « Le PV dit cette décision adoptée, le calcul la dit
      refusée. Cette élection peut être contestée. » Si les deux jouent, un seul avertissement dit les deux.
      La trace le garde, et les copropriétaires sont avertis du titre comme de tout autre. (PO, 2026-12-27 ;
      les phrases sont décidées par délégation du PO)
    - Le titre suit les autres règles, dont un seul syndic à la fois. (Décidé par délégation du PO)
    - **Le mandat de syndic seulement.** Une telle décision n'ouvre ni délégation, ni siège au conseil, ni
      titre de commissaire : c'est refusé (cas 1). (Décidé par délégation du PO)
    - Une décision « refusée selon le PV » ne prépare aucun titre, et ne met fin à aucun mandat. (Déduit du
      modèle, G9)
  - **Fin d'un titre de syndic avant son dernier jour : à deux.** Une seule voie, quel que soit le motif :
    révocation avec ou sans quorum, jugement, démission, décès, dissolution de la société syndic, erreur de
    saisie ou autre. « Dissolution » se choisit comme un motif à part. Une administratrice prépare la fin,
    une autre la confirme. Inscrite par une seule personne, ou envoyée en un seul geste, elle est refusée
    (cas 5). Un mandat qui arrive à son terme n'a rien à inscrire (FR-008). La fin des autres titres ne
    change pas : Sofia les clôt seule. (Décidé par délégation du PO)
    - **Qui ne confirme pas** (cas 5) : qui a préparé la fin, tenu la séance, déposé son PV ou la requête ;
      le syndic en place, même administrateur ; la personne élue à sa place ; le représentant de l'un ou de
      l'autre. Le syndic en place, s'il est administrateur, peut préparer sa propre fin : une autre personne
      la confirme. (PO, 2026-12-27, pour le second administrateur et le syndic en place, après une décision
      « sans quorum » ou « adoptée selon le PV » ; le reste est décidé par délégation du PO)
    - **Ce que lit qui confirme** : le motif, le jour dit et la sorte de pièce. Le PV signé se lit comme
      pour un titre. (Décidé par délégation du PO) La lettre de démission et l'acte de décès se lisent
      aussi, comme suit.
    - **Lettre de démission, acte de décès.** Rosa, qui peut confirmer cette fin, lit cette pièce, et elle
      seule, jusqu'à sa confirmation. (Décidé par le PO le 2026-12-28) Le reste est décidé par délégation du
      PO :
      - **Qui** : toute administratrice qui peut confirmer cette fin. Si elles sont plusieurs, chacune la
        lit. Pour qui a préparé la fin, ou ne peut pas la confirmer, rien ne s'ouvre : elle garde ce que ses
        titres lui donnent.
      - **Quoi** : la pièce que cite la fin préparée, déposée comme lettre de démission ou comme acte de
        décès. Aucune autre pièce ne s'ouvre ainsi. Sans pièce, aucune fin ne se prépare pour ces deux
        motifs.
      - **Quand** : de la préparation à la première confirmation, même si le dernier jour vient plus tard.
        Le droit se juge à chaque lecture. Il cesse aussi quand une préparation neuve remplace celle qui
        attend, quand le mandat finit autrement, ou quand Rosa ne peut plus confirmer.
      - **Pièce remplacée** : il faut une préparation neuve. L'ancienne pièce se ferme, la nouvelle s'ouvre.
      - **Pièce qui ne s'ouvre pas** : faite pour un litige, elle reste privée, et l'écran dit : « Cette
        pièce est privée. Votre titre ne l'ouvre pas. » Son lien direct répond comme pour une pièce
        inconnue. Retirée (FR-050), elle ne s'ouvre plus pour personne.
      - **Lire n'est pas obligatoire** : sans l'avoir ouverte, Rosa peut confirmer ou renoncer.
      - **Trace** : chaque lecture en laisse une. Elle dit qui, quand, quelle pièce et pour quelle fin, rien
        du contenu. Si elle ne s'écrit pas, la pièce ne s'ouvre pas.
      - Les autres lecteurs de ces deux pièces sont dans FR-040.
      - Exemple : Bruno démissionne pour le 30 juin 2027. Sofia prépare la fin le 5 mai, avec sa lettre :
        Rosa peut la lire dès ce jour. Le 6 mai, Sofia prépare de nouveau, avec une autre lettre : la
        première se ferme, la seconde s'ouvre. Rosa confirme le 7 mai et ne la lit plus, alors que Bruno
        reste syndic jusqu'au 30 juin compris.
    - **Dernier jour** : celui de la confirmation, compté en entier, ou le jour dit par la pièce s'il vient
      plus tard. Si la pièce ne dit aucun jour, jugement et lettre compris, c'est celui de la confirmation.
      (Décidé par délégation du PO) Jamais après le terme du mandat. Rien n'est rétroactif : d'ici là, le
      titre et ses délégations gardent leurs pouvoirs, et ce qui a été fait reste. Le jour dit par la pièce
      se garde à côté. (Décidé par délégation du PO, à confirmer par un juriste : questions 54 et 57)
    - **Jour dit par la pièce**, selon le motif. Révocation par l'assemblée, avec ou sans quorum : le jour
      voté. Révocation par un juge : le jour fixé par le jugement. Démission : le jour où elle prend effet,
      selon la lettre. Décès, dissolution : le jour du décès, de la dissolution. Erreur de saisie : aucun,
      c'est le jour de la confirmation. (Décidé par délégation du PO, à confirmer par un juriste)
    - **Titre pas encore commencé** : si sa fin est confirmée avant son premier jour, il ne commence pas.
      (Décidé par délégation du PO)
    - **Décès.** Jusqu'à la confirmation, KoproGo ne change rien de lui-même : le titre reste inscrit, et
      personne n'agit au nom de la personne décédée. (Décidé par délégation du PO)
    - **Jugement.** Une seule personne l'inscrit (FR-026), sauf un syndic partie au procès (FR-027). La fin
      du titre qu'il décide se prépare et se confirme à deux. (Décidé par délégation du PO)
    - **Sans confirmation**, le mandat continue. L'ACP est prévenue de l'attente au bout de deux jours,
      comme pour un titre. Une autre administratrice peut confirmer. Une fin préparée ne se retouche pas :
      une préparation neuve remplace celle qui attend. Si le mandat finit autrement entre-temps, il n'y a
      plus rien à confirmer. (Décidé par délégation du PO)
    - **Sans remplaçant**, le mandat finit de même, et l'ACP est sans syndic (FR-008). Si aucun autre titre
      de syndic n'est prêt, un avertissement le dit, quel que soit le motif, avant la préparation, puis
      avant la confirmation : « L'ACP sera sans syndic, et aucun paiement ne partira. » (Décidé par
      délégation du PO)
    - **Avec un remplaçant**, la fin du mandat et le nouveau titre sont deux confirmations distinctes.
      L'écran propose la seconde juste après la première. Faites le même jour, elles ne laissent aucun
      vide : le nouveau titre commence le lendemain. (Décidé par délégation du PO)
    - Fermer l'accès d'une personne reste la voie de la commande du serveur (FR-050), et ne clôt pas son
      titre. (Déduit du modèle, S5)
    - Exemple : le mandat de Bruno court jusqu'au 31 mars 2028. Sa lettre de démission prend effet le 30
      juin 2027. Sofia prépare la fin le 5 mai, Rosa la confirme le 7 : Bruno est syndic jusqu'au 30 juin
      compris. Confirmée le 2 juillet, elle vaudrait jusqu'au 2 juillet compris.
  - **Syndic en place révoqué par une telle décision.** Elle peut mettre fin à son mandat aux mêmes
    conditions : PV signé déposé, avertissement lu, second administrateur, annonce à tous. Jamais un syndic
    nommé par un juge (cas 1). (PO, 2026-12-27) Le reste suit la voie à deux, ci-dessus. (Décidé par
    délégation du PO)
    - **Il faut une décision qui révoque.** Élire un autre syndic ne suffit pas : le mandat en place court
      alors jusqu'à son dernier jour, et le nouveau commence au plus tôt le lendemain. (Décidé par
      délégation du PO)
    - **Avertissement**, avant la préparation, puis avant la confirmation : « Cette décision est sans
      quorum. » ou « Le PV dit cette décision adoptée, le calcul la dit refusée. » Puis : « Elle met fin au
      mandat du syndic en place, et peut être contestée. » Cette phrase ne vaut que pour ces deux cas. Avec
      « L'ACP sera sans syndic », c'est un seul avertissement, et la trace le garde. (Les phrases sont
      décidées par délégation du PO)
    - **Révocation annulée ensuite par un juge** : le titre revient comme tout titre fondé sur un jugement,
      sans règle à part. (Décidé par délégation du PO, à confirmer par un juriste)
    - **Ensuite**, Bruno est un syndic révoqué comme un autre : il remet le dossier, et le lit encore 90
      jours (FR-042). L'annonce « Titre terminé » va à tous les copropriétaires et à lui (FR-046). (Décidé
      par délégation du PO)
    - Exemple : le mandat de Bruno court jusqu'au 31 mars 2028. Le 12 mars 2027, une séance sans quorum le
      révoque et élit Claire. Le PV signé est déposé. Sofia prépare la fin du mandat le 16 mars, Rosa la
      confirme le 20. Bruno est syndic jusqu'au 20 mars compris. Claire peut commencer le 21, une fois son
      propre titre confirmé. Bruno lit le dossier jusqu'au 18 juin 2027.
  - Un titre préparé se confirme tel quel, ou ne se confirme pas. Sofia n'en change rien. (Décidé par
    délégation du PO)
  - Étant donné une société syndic, alors son mandat nomme son représentant. Pour en changer, ce titre se
    clôt à deux, avec une pièce, comme toute fin d'un titre de syndic avant son terme : Sofia prépare, Rosa
    confirme. Un autre titre, avec sa pièce, nomme la nouvelle personne. Il peut prendre effet dès le
    lendemain. Entre les deux, l'ACP est sans syndic (FR-008). La remise du dossier et l'effacement retenu
    portent sur la personne partie (FR-042, FR-045). Limite de la 0.1.0 : aucun geste ne change le
    représentant d'un titre. (Décidé par délégation du PO)
  - Sofia n'inscrit ni ne confirme aucun titre pour elle : ni à son nom, ni quand il la nomme représentante
    d'une société. Une autre administratrice, Rosa par exemple, le fait. (Décidé par délégation du PO)
  - Une fiche effacée ne reçoit aucun titre, ni comme représentante d'une société, ni par une délégation
    (FR-045). (Décidé par délégation du PO)
  - Le mandat de Bruno est gratuit, celui de Claire est rémunéré : tous deux demandent
    preuve d'assurance et déclaration à la BCE. Claire joint son agréation.
  - Claire remplace Bruno, mais la fiche BCE des Tilleuls nomme encore Bruno : l'écart
    est affiché à tous jusqu'à la preuve de la mise à jour.
  - Une preuve manquante n'empêche pas le syndic d'agir, mais elle est signalée à tous
    jusqu'à son dépôt. Le syndic l'ajoute quand il l'a.
  - Le titre d'un syndic ou d'un administrateur provisoire dit sa mission.
  - **Extrait à afficher.** L'extrait de la nomination du syndic est prêt dès l'inscription du titre : il
    porte le nom du syndic, la date et l'ACP, avec son échéance. Titre pris le 1er avril 2028 : à afficher
    au plus tard le 9 avril, huit jours après. Le 10, il est en retard, et l'écran le dit au syndic. (Loi,
    3.89 § 2)
  - **Conseil élu un par un.** Chaque membre du conseil a son point, son vote et son titre. Un point ne
    nomme qu'une personne : en envoyer deux est refusé (cas 4). (Loi, 3.90 § 3) Les membres du conseil et le
    commissaire aux comptes perdent leur titre à la prochaine assemblée ordinaire, sauf nouvelle élection.
  - Si l'administratrice détient un lot, une autre personne administratrice, ajoutée par la commande du
    serveur (FR-050), inscrit ce titre. (Décidé par délégation du PO)
  - **Qui prépare un titre ne le confirme pas.** La personne qui a tenu la séance, déposé son PV ou la
    requête de convocation, ou préparé la délégation n'inscrit ni ne confirme le titre qui en naît. C'est
    refusé aussi quand elle l'inscrit sans citer le titre préparé. Une autre administratrice, Rosa par
    exemple, le fait ; au besoin, la commande du serveur l'ajoute (FR-050). (Gardé par le PO le 2026-12-26)
    - Déposer un jugement n'est pas préparer un titre : Sofia seule peut inscrire ce titre, à tout moment.
      (Décidé par délégation du PO)
    - Il en va de même d'un PV d'avant l'inscription de l'ACP, jusqu'au premier titre de syndic (FR-012).
      Ensuite, qui dépose un tel PV n'inscrit ni ne confirme le titre qui en naît. Seule, Sofia inscrit
      donc d'abord le conseil, le commissaire et le comptable de ce PV, puis le syndic. (Décidé par
      délégation du PO)
    - Le ROI n'ouvre pas de titre par lui-même. Qui l'a déposé suit la même limite que pour un PV
      antérieur. (Décidé par délégation du PO)
  - Clore un titre est un geste sensible, retirer une délégation aussi (FR-003). (Décidé par délégation du
    PO)
  - Un titre mal saisi se clôt pour « erreur de saisie », à deux pour un syndic, puis Sofia inscrit le bon.
    Les actes faits sous ce titre restent. Cette clôture ne lance pas la passation (FR-042). (Décidé par
    délégation du PO)
- **Tests** :
  - `@happy` : mandat issu d'un PV, puis syndic provisoire sur jugement ; titre de Paul clos pour « erreur
    de saisie », puis inscrit avec la bonne date ; Sofia, seule, inscrit un syndic sur un jugement qu'elle a
    déposé, et le premier syndic sur un PV antérieur qu'elle a déposé ; PV du 12 avril 2028 qui vote quatre
    ans : titre inscrit après avertissement, voté jusqu'au 11 avril 2032, pouvoir jusqu'au 11 avril 2031 ;
    assemblée convoquée par Bruno et tenue le 12 avril 2028, après son dernier jour, sans syndic en
    fonction : titre de Claire inscrit après avertissement ; conseil de deux membres, deux votes, deux
    titres ; extrait de la nomination de Claire prêt, avec son échéance ; Sofia lit le jour de l'assemblée
    et qui l'a convoquée, puis confirme le titre de Claire ; représentante d'une société syndic partie :
    Sofia prépare la fin du titre, Rosa la confirme, puis un autre titre s'inscrit au nom d'une nouvelle
    personne, dès le lendemain ; ACP sans syndic, Claire élue « sans quorum », PV signé déposé par Paul :
    Sofia prépare après avertissement, Rosa confirme après avertissement, le titre est inscrit, la trace
    garde les deux et les copropriétaires en sont avertis ; de même pour une élection « adoptée selon le
    PV » ; Bruno révoqué et Claire élue « sans quorum » le 12 mars 2027 : Sofia prépare la fin du mandat le
    16, Rosa la confirme le 20, puis confirme le titre de Claire ; chaque avertissement est lu et gardé,
    Bruno paie encore le 20, Claire est syndic le 21, et tous les copropriétaires et Bruno sont prévenus ;
    de même pour une révocation « adoptée selon le PV » ; démission de Bruno au 30 juin 2027, préparée par
    Sofia le 5 mai, confirmée par Rosa le 7 : dernier jour le 30 juin, et tous sont prévenus ; de même, à
    deux, pour une révocation votée avec le quorum, un jugement que Sofia a inscrit seule, un décès, une
    dissolution et une erreur de saisie ; titre de Paul, conseiller : Sofia le clôt seule, comme avant ;
    démission de Bruno préparée par Sofia le 5 mai 2027 avec sa lettre : Rosa la lit ce jour-là, puis
    confirme le 7 ; décès de Bruno, acte déposé par Sofia : Rosa le lit, puis confirme.
  - `@negative` : titre sans pièce, refusé (cas 1) ; motif de clôture inconnu ; après le premier titre de
    syndic, Sofia dépose un PV antérieur et inscrit le conseiller qu'il nomme, refusé, puis Rosa l'inscrit ;
    titre préparé puis envoyé avec une autre date ou une autre durée, refusé et rien n'est inscrit ; titre
    de conseillère inscrit pour Nadia, effacée, refusé ; de même si un titre préparé se confirme sur sa
    fiche, ou si le titre d'une société la nomme représentante ; mandat judiciaire clos sur une décision
    d'assemblée, refusé, et le syndic garde son titre (cas 1) ; un seul point qui nomme deux membres du
    conseil, refusé, et aucun titre n'est préparé ; séance sans quorum qui élit Claire syndic et Paul au
    conseil : le titre de Paul, refusé (cas 1) ; de même un commissaire ou une délégation nés d'une décision
    « sans quorum » ou « adoptée selon le PV » ; titre de Claire né d'une telle décision, PV signé pas
    encore déposé, refusé (cas 1) ; élection de Claire « refusée selon le PV », aucun titre préparé, et
    l'inscrire est refusé (cas 1) ; titre de Claire, élue « sans quorum », inscrit par Sofia seule, sans
    préparation, refusé (cas 5) ; révocation de Bruno « sans quorum », PV signé pas encore déposé, refusée
    (cas 1) ; révocation « refusée selon le PV », rien ne se prépare, et clore le mandat est refusé (cas
    1) ; syndic nommé par un juge, révoqué « sans quorum » ou « adopté selon le PV », refusé et son titre ne
    change pas (cas 1) ; Claire élue « sans quorum », sans décision qui révoque Bruno : mettre fin à son
    mandat est refusé (cas 1) ; fin du mandat envoyée en un seul geste par Sofia, sans préparation, refusée
    (cas 5), « titre_par_une_seule_personne », et de même pour chaque motif, un test chacun : révocation
    avec ou sans quorum, jugement, démission, décès, dissolution, erreur de saisie, représentante d'une
    société partie ; à chaque fois, le titre ne change pas et aucune fin n'est préparée ; fin préparée, puis
    envoyée avec un autre motif ou un autre jour, refusée et rien ne change ; fin pour démission ou décès
    préparée sans pièce, refusée (cas 1), et aucune fin n'est préparée ; après sa confirmation, Rosa rouvre
    la lettre : refusé (cas 3), avec la réponse d'une pièce inconnue.
  - `@edge` : mandat de Bruno fini le 31 mars 2028, celui de Claire refusé le 31 mars, accepté le 1er
    avril ; trois ans jour pour jour, sans avertissement, un jour de plus, inscrit après avertissement, et
    le pouvoir s'arrête à trois ans ; mandat de quatre ans voté le 12 avril 2028 : alerte le 11 janvier
    2031, pas la veille, Claire paie encore le 11 avril 2031, et plus rien le 12 ; un syndic nommé par le
    ROI cesse à la première assemblée ; ACP sans syndic alors que la BCE en nomme un, l'écart est affiché à
    tous ; Claire, syndic, n'a pas encore utilisé son lien : son titre est inscrit, elle ne peut rien faire,
    et ses annonces sont à poster ; titre de Bruno clos à deux pour « erreur de saisie », le jour de la
    confirmation compté en entier : aucune passation ne s'ouvre, et la charge qu'il a validée reste ;
    assemblée convoquée par Bruno et tenue son dernier jour, sans avertissement, même si le PV se dépose
    après ; même assemblée, tenue le lendemain, un syndic provisoire en fonction ce jour-là : sans
    avertissement ; convoquée par Bruno déjà échu, un syndic provisoire en fonction le jour de l'assemblée :
    après avertissement ; titre sans le jour de l'assemblée, ou sans qui l'a convoquée : inscrit,
    « convocation non précisée », une ligne sous le champ et aucun avertissement ; extrait affiché le
    huitième jour, à temps, le neuvième, en retard ; tenue après ce jour, mais convoquée par Paul sans
    syndic, ou par une personne nommée par le juge, sans avertissement ; jour ou convocateur changé pendant
    la lecture, rien n'est inscrit et Sofia relit ; titre de Claire inscrit sur le PV, puis Claire dépose ce
    PV dans l'assemblée : aucun second titre n'est préparé ; élection sans quorum, Sofia renonce devant
    l'avertissement : aucun titre n'est préparé ; Rosa renonce à son tour : le titre reste préparé, et
    Claire ne peut rien ; élection à la fois « sans quorum » et « adoptée selon le PV » : un seul
    avertissement ; seconde séance tenue au quinzième jour : sa décision ne porte pas la mention, et Claire
    est inscrite sans cet avertissement ; révocation de Bruno préparée, pas confirmée : il convoque et paie
    encore, et au bout de deux jours l'ACP est prévenue de l'attente ; Rosa renonce devant l'avertissement :
    le mandat continue, et une autre administratrice peut confirmer ; fin votée pour le 30 juin 2027,
    confirmée le 20 mars : dernier jour le 30 juin ; fin votée pour le 12 mars, confirmée le 20 : dernier
    jour le 20, et ce que Bruno a fait entre les deux reste ; mandat fini autrement avant la confirmation,
    il n'y a plus rien à confirmer ; aucun autre titre de syndic prêt : le même avertissement dit que l'ACP
    sera sans syndic et qu'aucun paiement ne partira, puis le lendemain rien ne part ; titre de Claire
    prêt : cette phrase n'y est pas ; décision à la fois « sans quorum » et « adoptée selon le PV » : un
    seul avertissement ; Claire élue sans décision qui révoque Bruno : elle commence le 1er avril 2028 ;
    Bruno lit le dossier le 18 juin 2027, plus le 19 ; révocation annulée par un juge : le titre de Bruno
    s'inscrit de nouveau sur ce jugement ; démission au 30 juin 2027, confirmée le 2 juillet : dernier jour
    le 2 juillet, et le 30 juin se garde à côté ; jugement qui fixe le 15 mai 2027, confirmé le 12 : dernier
    jour le 15 ; lettre de démission, ou jugement, qui ne dit aucun jour, fin confirmée le 12 mai 2027 :
    dernier jour le 12 ; décès le 10 mai 2027, confirmé le 14 : dernier jour le 14, rien ne change entre les
    deux, et le 10 se garde à côté ; jour dit après le 31 mars 2028, terme du mandat : dernier jour le 31
    mars 2028 ; titre de Claire qui commence le 1er avril 2028, sa fin confirmée le 31 mars : il ne commence
    pas ; démission préparée pour le 30 juin, puis préparée de nouveau pour le 31 juillet : seule la seconde
    se confirme ; mandat arrivé à son terme : rien à inscrire ; démission, décès ou erreur de saisie sans
    autre titre de syndic prêt : le même avertissement dit que l'ACP sera sans syndic, sans dire que la
    décision peut être contestée ; accès de Bruno fermé par la commande du serveur : son titre reste
    inscrit ; Sofia prépare de nouveau le 6 mai avec une autre lettre : la première se ferme pour Rosa, la
    seconde s'ouvre ; confirmée le 7 mai pour le 30 juin : dès le 7, la lettre est fermée ; deux
    administratrices peuvent confirmer : chacune lit la lettre, et la confirmation de l'une la ferme à
    l'autre ; Rosa confirme sans l'avoir ouverte : accepté ; mandat arrivé à son terme avant la
    confirmation : la lettre se ferme ; lettre retirée par la commande du serveur : elle ne s'ouvre plus, et
    Rosa peut encore confirmer ou renoncer.
  - `@security` : sans titre, une personne non administratrice reçoit la même réponse que pour une ACP
    inconnue ; l'administratrice ne s'inscrit aucun titre ; un titre de société syndic qui nomme Sofia comme
    représentante : elle ne l'inscrit pas, ni ne le confirme s'il est préparé, le refus le dit, rien n'est
    inscrit, et Rosa le fait ; Claire, syndic, élue au conseil ou commissaire de la même ACP : titre inscrit
    après avertissement, et elle ne dépose toujours pas le rapport de contrôle ; Sofia, copropriétaire, a
    tenu la séance sans syndic : elle ne confirme pas le titre de Claire, ni ne l'inscrit directement, et
    Rosa le confirme ; Sofia prépare le titre d'une élection « sans quorum », puis le confirme elle-même :
    refusé, et Claire ne peut rien ; de même si Sofia a déposé le PV, ou la requête de convocation ;
    révocation « sans quorum » de Bruno : la personne qui l'a préparée ne la confirme pas ; Bruno,
    administrateur, ne la confirme pas, ni le représentant d'une société syndic en place ; Claire, élue à sa
    place et administratrice, ne la confirme pas, ni le représentant d'une société élue ; Bruno,
    administrateur, prépare sa propre fin, et Rosa la confirme ; de même quand la fin vient d'une révocation
    avec quorum, d'un jugement, d'une démission, d'un décès, d'une dissolution ou d'une erreur de saisie ;
    Sofia a tenu la séance qui révoque Bruno, déposé son PV ou la requête, et Rosa a préparé la fin : Sofia
    ne la confirme pas ; Rosa, qui peut confirmer une démission, lit le motif, le jour dit, la sorte de
    pièce et la lettre, et de même l'acte de décès pour un décès ; elle n'ouvre aucune autre pièce du
    dossier ; une administratrice qui a tenu la séance ou qui représente le syndic en place, et ne peut donc
    pas confirmer, ne reçoit pas cette lecture ; chaque lecture de Rosa laisse sa trace, sans rien du
    contenu, et si la trace ne s'écrit pas, la lettre ne s'ouvre pas ; lettre faite pour un litige : Rosa
    lit « Cette pièce est privée. Votre titre ne l'ouvre pas. », et le lien direct répond comme pour une
    pièce inconnue ; à chaque refus, le mandat ne change pas ; clore un titre avec un code de plus de quinze
    minutes est refusé ; la trace d'un avertissement ne se modifie ni ne se supprime, et ne se lit que par
    qui lit l'acte ; Nadia, Paul et Karim lisent le titre de Claire sans le jour de l'assemblée ni qui l'a
    convoquée.

#### FR-005 : Accéder à une ACP
- **En tant que** titulaire d'un titre, **je veux** agir dans mon ACP, **afin de**
  remplir mon rôle, sans rien voir des autres ACP.
- **Règles** : T1, T2. **Brief** : capacité 2.
- **Critères** :
  - Étant donné Claire, syndic des Tilleuls seulement, quand elle demande Le Parc,
    alors la réponse est la même que pour une ACP qui n'existe pas.
  - L'ACP dit à chaque personne ce que son titre permet : l'écran ne montre que ces gestes.
    C'est une aide à l'affichage. Le serveur vérifie l'accès à chaque appel, sans la croire.
- **Tests** :
  - `@happy` : lecture de l'ACP avec un titre en cours ; Bruno, copropriétaire puis syndic,
    n'y lit pas les mêmes gestes.
  - `@negative` : geste sous un titre à venir, refusé (cas 1) ; sous un titre clos, refusé (cas 1).
  - `@edge` : titre qui se termine pendant la session, le geste suivant est refusé.
  - `@security` : pour chaque route, objet d'une autre ACP passé dans le chemin, dans
    le corps ou en pièce jointe ; un geste absent de la liste est refusé même appelé
    directement ; un geste de la liste est refusé si le titre a changé depuis.

#### FR-006 : Déléguer
- **En tant que** syndic, **je veux** confier une part de mon travail à mon comptable,
  **afin qu'**il encode sans partager mon compte.
- **Règles** : C14, C15, T4, T4 bis, T5, T6, T10. **Loi** : 3.89 § 6. **Brief** : capacité 2.
- **Critères** :
  - Sans décision d'assemblée, Anne encode une facture mais ne la valide pas. Une délégation de pouvoir sans
    cette décision est refusée : la personne n'aurait pas de titre (cas 1). (PO, 2026-12-27)
  - Bruno ne délègue que les pouvoirs de son propre titre. Déléguer un pouvoir qu'il n'a pas, comme
    confirmer un titre, est refusé, et aucune délégation ne naît. (Déduit de T4)
  - Avec une décision qui l'autorise pour un an, Anne valide jusqu'à cette date.
  - Bruno prépare la délégation d'Anne. Elle n'ouvre rien tant que Sofia, administratrice,
    ne l'a pas confirmée. Après deux jours d'attente, l'ACP est prévenue.
  - Sofia confirme sur ce que montre le titre : personne, pouvoirs, dates. Elle ne lit pas le
    document.
  - La personne qui a préparé la délégation ne la confirme pas, même si elle est aussi administratrice :
    une autre le fait (FR-004). (Décidé par délégation du PO)
  - Bruno retire une délégation avec un code de moins de quinze minutes (FR-003). (Décidé par délégation du
    PO)
  - Bruno ne sait jamais si Anne avait déjà un compte. Dans la liste des titres, une délégation
    à confirmer ne montre pas à quelle fiche elle mène. Seule Sofia le voit.
  - Anne, qui peut seulement encoder, lit aussi les comptes. (Décidé par délégation du PO)
  - Anne ne lit pas les litiges. Elle encode donc la charge d'un procès sans le citer, et Bruno la lie
    ensuite par le litige (FR-027, FR-032). (Décidé par délégation du PO)
  - Si Bruno est lui-même partie adverse d'un litige, ses délégués ne le citent pas non plus (FR-027).
    (Déduit du modèle, T5)
  - La décision qui nomme Karim dit ses pouvoirs : encoder, valider, payer, appeler. Une décision « adoptée
    selon le PV » ou « sans quorum » n'ouvre aucune délégation (FR-004).
  - Karim, mandaté par l'ACP, garde son accès au départ de Bruno. Anne perd le sien.
  - Si le mandat de Bruno finit avant son terme, la délégation d'Anne garde ses pouvoirs jusqu'au dernier
    jour de ce mandat, compté en entier, et s'éteint avec lui. Une fin préparée et pas confirmée n'y change
    rien (FR-004). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : délégation d'encodage préparée par Bruno, confirmée par Sofia ; puis de validation, avec la
    décision citée ; Anne lit l'état des comptes ; elle encode une facture d'avocat de 1 000,00 € sans citer
    de litige : acceptée ; démission de Bruno confirmée le 7 mai pour le 30 juin : Anne encode encore le 30
    juin.
  - `@negative` : délégation de validation sans décision, ou avec un PV d'avant l'inscription de l'ACP
    (A8) : refusée, aucune délégation ne naît, et Anne qui valide ensuite une facture est refusée ;
    délégation d'un pouvoir que Bruno n'a pas, celui de confirmer un titre : refusée, aucune délégation ne
    naît, et Anne qui tente de confirmer ce titre est refusée ; Anne encode avant la confirmation, refusé ;
    Anne encode le lendemain du dernier jour de Bruno, refusé (cas 1) ; Anne encode une charge qui cite un
    litige de l'ACP : refusée, « litige_inconnu », et aucun brouillon ne naît.
  - `@edge` : le mandat du syndic finit avant la délégation, qui s'éteint avec lui ; il finit avant la
    confirmation, qui est alors refusée ; fin du mandat de Bruno préparée, pas confirmée : Anne encode
    encore ; ce qu'elle a encodé avant le dernier jour reste.
  - `@security` : redéléguer est refusé ; appartenir au cabinet n'ouvre rien ; Bruno ne confirme pas la
    délégation qu'il a préparée, même s'il est aussi administrateur, et Sofia la confirme ; avec un code de
    plus de quinze minutes, il ne la retire pas ; Sofia n'ouvre pas son document ; Sofia prépare la fin du
    mandat de Bruno, puis la confirme elle-même : refusé (cas 5), et la délégation d'Anne ne change pas ;
    Anne cite un vrai litige, puis un litige qui n'existe pas : deux réponses égales, mot pour mot, que
    Bruno soit partie adverse ou non.

#### FR-007 : Dépanner une ACP
- **En tant qu'**administratrice, **je veux** un accès court et motivé, **afin d'**aider
  sans détenir un accès permanent.
- **Règles** : S1, S2, S5. **Brief** : capacité 2.
- **Critères** :
  - Quand Sofia ouvre un dépannage d'une heure avec son motif, alors l'ACP est prévenue
    et chaque lecture est inscrite.
  - Une ACP n'a qu'un dépannage ouvert à la fois.
- **Tests** :
  - `@happy` : ouverture, lecture, fin.
  - `@negative` : motif vide, durée de plus de quatre heures, second dépannage pendant le premier : chaque
    fois refusé, aucun accès ne s'ouvre et rien n'est annoncé.
  - `@edge` : expiration pendant une lecture, la lecture suivante est refusée.
  - `@security` : toute écriture est refusée ; hors dépannage, elle ne voit ni compte,
    ni vote, ni pièce, sauf celles que S1 lui ouvre. Aucune autre pièce ne s'ouvre.

#### FR-008 : Vivre avec un mandat échu, ou sans syndic
- **En tant que** copropriétaire, **je veux** que l'ACP continue sans syndic valable,
  **afin de** pouvoir en nommer un.
- **Règles** : A8, G3, G9, G15, G17, G19, G21, M2, M3, M4, M7, M8, M9, M21, T3, T4, T10. **Loi** : 3.87 §§
  2, 5 et 10, 3.90 § 4. **Brief** : capacité 6.
- **Critères** :
  - **Mandat échu.** Dès le lendemain de son dernier jour, Bruno, syndic, n'a plus aucun pouvoir, sauf
    remettre le dossier (FR-042). L'ACP est alors sans syndic, et tout ce qui suit s'applique. (PO,
    2026-12-27)
  - Bruno ne peut donc plus convoquer, tenir une séance, encoder, valider, payer, appeler, rembourser, clore
    un exercice, constater une vente ou une correction, ni faire la reprise. Le refus dit que le mandat est
    échu, et depuis quand. Les délégations de Bruno finissent le même jour. (Déduit de M2)
  - Une chaudière casse pendant ce temps : aucun paiement ne part, même urgent. Il faut un syndic nommé par
    l'assemblée, ou un syndic provisoire désigné par le juge. (PO, 2026-12-27)
  - Nadia paie quand même son appel. Claire, une fois syndic, ou Karim, comptable externe dont le mandat
    direct continue, inscrit ce paiement à sa vraie date. Karim ne paie rien. Claire constate aussi les
    ventes en attente. (Déduit de M2, M7 et T4)
  - **Alerte avant l'échéance** (PO, 2026-12-27). Bruno et les copropriétaires sont prévenus 90 jours avant
    le dernier jour, ou à l'inscription d'un mandat plus court. L'alerte dit de tenir l'assemblée avant ce
    jour. Elle ne part pas si le titre du syndic suivant est déjà inscrit. Le lendemain du dernier jour, les
    copropriétaires sont prévenus que le mandat est échu (FR-046). (Décidé par délégation du PO)
  - **Assemblée tombée après le dernier jour** : limite de la 0.1.0. Bruno ne la tient pas dans KoproGo. Un
    autre syndic en fonction ce jour-là la tient, avec les pouvoirs de son propre titre. Sans syndic en
    fonction, personne ne la tient dans KoproGo. Si elle s'est tenue quand même, son PV signé prouve le
    titre du syndic qu'elle élit, inscrit après avertissement (FR-004). Ses autres décisions se citent,
    « assemblée tenue hors de KoproGo » (FR-030). Sinon, une nouvelle assemblée se convoque comme sans
    syndic, ou le juge désigne un syndic provisoire. Aucun droit nouveau ne s'ouvre. (PO, 2026-12-27, pour
    l'absence de droit nouveau ; le reste est décidé par délégation du PO)
  - **Assemblée tenue avant, PV signé pas encore déposé** : une administratrice dépose ce PV comme preuve du
    titre de Claire, et une autre inscrit ce titre. Une fois en fonction, Claire dépose le PV dans
    l'assemblée, sans préparer un second titre (FR-004). (Déduit de T10, S1 et G19)
  - Bruno a un lot : ses droits de copropriétaire restent, dont celui de convoquer avec un cinquième des
    quotités, comme ci-dessous. (Déduit de T3 et M7)
  - Sans syndic, aucun paiement ne part.
  - Sans syndic, Paul convoque au nom du conseil. KoproGo propose un seul point : nommer un syndic. Un autre
    point s'ajoute après avertissement : la décision prise dessus peut être contestée. (Décidé par
    délégation du PO)
  - Avant l'envoi, Paul lit le nom des personnes à convoquer, sans leur adresse, pour cette seule assemblée.
    Une fois la séance ouverte, il les lit jusqu'au PV transmis. Si elle ne s'ouvre pas, il ne les lit plus
    après le trentième jour qui suit le jour prévu. (Décidé par délégation du PO)
  - **Adresse pour un recommandé.** Une fois la convocation envoyée, Paul lit l'adresse postale des seules
    personnes à qui poster un recommandé pour cette assemblée. Ni leur courriel, ni leur téléphone, ni
    l'adresse des autres. La personne qui présidait la dernière assemblée a la même lecture, quand c'est
    elle qui convoque. (Gardé par le PO le 2026-12-26, à confirmer par un juriste)
    - **Sur le papier.** Sans syndic, la convocation postée dit qui a convoqué, et que cette personne a lu
      l'adresse pour l'envoyer. Une personne sans compte l'apprend ainsi. (Décidé par délégation du PO)
    - L'adresse n'est ni dans l'aperçu, ni dans le brouillon. Elle disparaît quand l'assemblée est tenue,
      ou dès qu'un syndic est en fonction. Une nouvelle convocation la rouvre pour ses seuls
      destinataires. (Gardé par le PO le 2026-12-26) Si rien ne l'a fermée avant, elle finit à la fin du jour
      prévu de l'assemblée, à l'heure de Bruxelles. (Décidé par délégation du PO)
    - Chaque lecture laisse une trace : qui, quand, pour quelle assemblée, sans l'adresse. Omar, dont
      l'adresse a été lue, le voit dans ses données (FR-045). L'adresse n'est ni dans une annonce, ni dans
      la pièce de la convocation, ni dans l'export, ni dans un journal. (Gardé par le PO le 2026-12-26)
    - Qui convoque au titre du cinquième des quotités, ou après une requête (FR-025), passe par la liste des
      participants (FR-015). (Décidé par délégation du PO)
  - Ni conseil, ni président connu : des copropriétaires ayant un cinquième des quotités déposent leur
    requête signée, et l'un d'eux convoque, avec la même règle pour les points. Sous un cinquième, personne
    ne convoque ainsi : c'est refusé (cas 1).
  - Paul tient cette séance : il note présences et votes, puis dépose le PV signé. Le PV
    transmis, ce droit s'éteint.
  - **Un syndic arrive après l'envoi de cette convocation**, avant ou pendant la séance : il ne la reprend
    pas. Paul la tient jusqu'au PV transmis. Le syndic fait tous ses autres gestes, et ne note rien dans
    cette séance : c'est refusé (cas 1). Une seule exception, le dépôt du PV signé, ci-dessous. (Décidé par
    délégation du PO)
  - **Paul ne peut plus déposer le PV signé** : le syndic en fonction le dépose, sans lire ni noter aucun
    vote. (Décidé par le PO le 2026-12-28) Le reste est décidé par délégation du PO :
    - **Qui** : le syndic en fonction ce jour-là, provisoire compris, dans sa mission. Ni ses délégués, ni
      un syndic échu, ni une administratrice. Sans syndic en fonction, rien ne change.
    - **Quoi** : le PV signé de cette assemblée, tant qu'il n'est pas déposé, et ce seul dépôt. Il ne tient
      pas la séance, ne corrige rien et ne rédige pas le PV. Aucun vote noté, aucune observation, aucune
      trace de correction ne lui est montré, ni avant, ni après.
    - **Avertissement** : « Vous déclarez que la personne qui a convoqué ne peut plus déposer ce PV, et vous
      le déposez à sa place. Ensuite, aucune erreur de séance ne se corrige plus. » La phrase ne nomme
      personne. Il ne donne ni raison, ni preuve. La trace garde sa déclaration.
    - **Le bon texte** : le PV signé porte le dernier texte rédigé (FR-024), et le syndic recopie le repère
      imprimé dessus. Texte corrigé depuis, rédigé de nouveau ou jamais rédigé, la réponse est la même :
      « Ce PV signé ne porte pas un texte à déposer. Rien n'est déposé. » (cas 4) Elle vient avant
      l'avertissement et ne dit pas lequel de ces cas joue.
    - **Contenu** : KoproGo ne compare pas la pièce avec les votes notés, et n'en dit rien. Un écart entre
      le calcul et le résultat proclamé est déjà dans le texte rédigé (FR-024).
    - **Refusé, et personne pour rédiger de nouveau** : le PV reste une preuve. Une administratrice le
      dépose pour le titre qu'il donne (FR-004). Les autres décisions se citent, « assemblée tenue hors de
      KoproGo » (FR-030).
    - **Annonce** : tous lisent que le syndic a déposé ce PV à la place de la personne qui a convoqué
      (FR-046). Paul la reçoit aussi, même sans titre, tant que son compte est ouvert. Chacun peut lire le
      PV et le contester (FR-026).
    - **Paul revient** : son droit reste entier jusqu'au dépôt. Le premier dépôt compte. Le second, même
      avec un autre PV, est refusé : « Le PV signé de cette assemblée est déjà déposé. » (cas 2)
    - **Syndic nommé par ce PV** : il attend que son titre soit confirmé (FR-004). Il dépose ensuite le PV,
      et aucun second titre ne se prépare. S'il est aussi administrateur, il ne confirme aucun titre né de
      ce PV.
    - **Syndic partie adverse d'un litige sur cette assemblée** : il peut déposer, aux mêmes conditions. Le
      litige retient les votes comme avant (FR-023), et le dépôt ne dit rien de lui.
    - **Effets** : ceux de tout PV transmis. La séance se ferme pour Paul, les observations s'effacent
      (FR-021), les votes à leur terme (FR-023), et l'annonce « PV pas transmis » quitte la tête (FR-024).
    - Exemple : Paul convoque sans syndic. Le 12 mars 2027, l'assemblée élit Claire, et le PV rédigé est
      signé. Paul s'en va sans le déposer. Sofia dépose ce PV comme preuve, Rosa inscrit le titre, et Claire
      est en fonction le 22 mars. Le 24, Claire dépose le PV signé dans l'assemblée. Les observations
      s'effacent ce jour-là, les votes le 13 août 2027.
  - Qui a tenu cette séance, déposé son PV ou la requête ne confirme pas le titre du syndic nommé, même
    administratrice (FR-004). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : alerte 90 jours avant la fin du mandat de Bruno, puis mandat échu, tous sont prévenus, puis
    Claire est nommée ; PV signé avant l'échéance : Sofia le dépose comme preuve, Rosa inscrit le titre de
    Claire, et Claire dépose le PV dans l'assemblée ; sans syndic, Paul convoque, tient la séance et dépose
    le PV qui nomme Claire ; Paul ajoute un second point, inscrit après avertissement ; assemblée convoquée
    par Bruno et tenue hors de KoproGo après l'échéance : Sofia dépose le PV signé, et Rosa inscrit le titre
    de Claire après avertissement ; convocation envoyée par Paul, l'adresse d'Omar, convoqué par recommandé,
    se lit ; sa lettre dit que Paul a convoqué, au nom du conseil, et a lu son adresse pour l'envoyer ; Paul
    ne peut plus déposer le PV signé du 12 mars 2027 : Claire, en fonction le 22, le dépose le 24 après
    avertissement, et tous sont prévenus, Paul compris.
  - `@negative` : le lendemain du dernier jour, Bruno convoque, tient une séance, encode, valide, paie la
    réparation urgente de la chaudière, appelle, rembourse, clôt, constate une vente ou fait la reprise :
    chaque geste est refusé, règle M2, et rien ne change ; Anne, sous une délégation de Bruno, encode :
    refusé ; Nadia, qui n'a pas convoqué, ne note pas la séance ; assemblée convoquée avant l'échéance et
    tombée après, sans syndic en fonction : ni Bruno, ni Paul ne la tient ; Claire en fonction ce jour-là :
    elle la tient, avec son propre titre ; PV de la séance de Paul déposé par Claire le 24 mars 2027, puis
    Paul en dépose un autre le 26 : refusé (cas 2), « Le PV signé de cette assemblée est déjà déposé. » ; ce
    PV déposé dans l'assemblée par Anne, déléguée de Claire, par Bruno, échu, ou par Sofia,
    administratrice : refusé (cas 1) ; Claire dépose un PV signé sur un texte corrigé depuis, rédigé de
    nouveau, ou jamais rédigé : refusé à chaque fois (cas 4), et rien n'est déposé.
  - `@edge` : dernier jour du mandat, Bruno paie encore, le lendemain non ; mandat inscrit pour 60 jours,
    l'alerte part à l'inscription ; titre de Claire déjà inscrit pour le lendemain de l'échéance, aucune
    alerte ; syndic provisoire désigné par le juge, les paiements repartent ; Karim inscrit le paiement de
    Nadia à sa vraie date ; aux Bornes, sans conseil ni président connu, L1 et L2 ont 200 quotités et
    convoquent ; L1 seul, à 199, est refusé ; Claire inscrit en mai un paiement reçu en avril, le mouvement
    est daté d'avril ; première assemblée jamais tenue, puis une seconde convoquée : l'adresse d'Omar se
    ferme, puis se rouvre s'il est encore à convoquer par recommandé ; le jour prévu à 23 h 59 à Bruxelles,
    l'adresse se lit encore ; Claire en fonction, convocation postée par elle : la phrase sur la lecture de
    l'adresse n'y est pas ; Claire renonce devant l'avertissement : rien n'est déposé, et Paul peut encore
    le faire ; Paul dépose le PV avant elle : le dépôt de Claire est refusé (cas 2) ; Claire nommée par ce
    PV : son dépôt ne prépare aucun second titre ; Claire partie adverse d'un litige sur cette assemblée :
    elle dépose, et les votes restent retenus ; votes de cette séance, sans litige : lus par chacun pour le
    sien le 12 août 2027, effacés le 13 ; Paul n'a plus de titre et son compte est ouvert : il reçoit
    l'annonce ; refusé, et personne pour rédiger de nouveau : Sofia dépose ce PV comme preuve du titre de
    Claire.
  - `@security` : une session de Bruno ouverte avant l'échéance ne permet plus rien le lendemain, sauf la
    remise ; ni Paul, ni la personne qui présidait ne reçoit un pouvoir de Bruno ; Paul a convoqué sans
    syndic, puis un juge nomme Claire, avant la séance ou pendant : Paul note encore présences et votes et
    dépose le PV, sans convoquer d'autre assemblée ; Claire encode et paie, mais une note de sa part dans
    cette séance est refusée (cas 1), et rien n'est inscrit ; de même si elle ouvre la séance, corrige une
    présence ou rédige le PV ; elle peut seulement déposer le PV signé, si elle déclare que Paul ne le peut
    plus : avant comme après ce dépôt, elle ne reçoit aucun vote noté, aucune observation, ni aucune trace
    de correction ; texte corrigé, rédigé de nouveau ou jamais rédigé : trois fois la même réponse, mot pour
    mot, avant tout avertissement ; sa déclaration reste dans la trace, qui ne se modifie ni ne se
    supprime ; le PV transmis, Paul n'a plus ni nom, ni geste, même avec sa session encore ouverte ; Karim
    ne paie rien ; le conseil ne reçoit aucun pouvoir du syndic par défaut ; Paul ne tient pas une autre
    assemblée, et plus rien une fois le PV transmis ; avant l'envoi, Paul ne voit aucune adresse ; après,
    celle d'Omar seule, jamais celle de Nadia, convoquée par courriel ; un autre membre du conseil n'en voit
    aucune ; Paul ne lit plus l'adresse une fois l'assemblée tenue, ou Claire en fonction, puis plus aucun
    nom une fois le PV transmis ; assemblée jamais tenue, sans syndic : le lendemain du jour prévu,
    l'adresse ne se lit plus, et le trente et unième jour, aucun nom ; Omar voit qui a lu son adresse, et
    quand ; la lettre d'Omar ne nomme aucun autre destinataire du recommandé ; aux Bornes, qui convoque au
    titre du cinquième ne lit aucune adresse par la convocation ; Sofia, copropriétaire, a signé et déposé
    la requête aux Bornes : elle ne confirme pas le syndic nommé, Rosa le confirme.

#### FR-009 : Savoir ce qui m'attend
- **En tant que** syndic, **je veux** voir mes prochaines échéances légales, **afin de**
  ne rien oublier, que j'aie une ACP ou trente.
- **Règles** : M2, M16. **Loi** : 3.87 § 2, 3.89 §§ 1, 2 et 5. **Brief** : capacités 4 et 6.
- **Critères** :
  - Bruno voit la prochaine étape, pourquoi, avant quand, et un modèle prêt.
  - Claire voit les échéances de toutes ses ACP, la plus proche d'abord.
  - La fin du mandat est une échéance : Bruno la voit 90 jours avant, avec sa date et l'étape proposée,
    tenir l'assemblée avant ce jour (FR-008). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : Bruno, puis Claire avec trois ACP.
  - `@negative` : Omar, sans titre dans Le Parc, demande les échéances du Parc : refusé, avec la même
    réponse que pour une ACP inconnue (cas 1) ; Bruno, mandat échu, demande les échéances du syndic :
    refusé.
  - `@edge` : une échéance tenue disparaît de la liste, les autres restent ; mandat qui finit avant la
    prochaine assemblée ordinaire, sa fin est affichée 90 jours avant, pas 91, avec sa date, et l'étape
    proposée est de tenir l'assemblée avant.
  - `@security` : une ACP perdue par Claire disparaît aussitôt de sa liste.

### Module : Statuts et lots

#### FR-010 : Préparer l'acte de base
- **En tant qu'**administratrice, **je veux** saisir les lots et leurs quotités,
  **afin de** reproduire l'acte authentique.
- **Règles** : B2, B5, B11. **Loi** : 3.84, 3.85 § 1, 3.89 § 5, 15°. **Brief** : capacité 1.
- **Critères** :
  - Chaque lot porte un numéro, une nature et des quotités entières.
  - Un brouillon s'enregistre même si la somme n'égale pas le total. Le produit calcule la somme et l'écart
    à l'enregistrement, et l'écran les montre alors. (Décidé par délégation du PO)
  - Un acte qui prévoit des associations partielles est refusé. En dessous de vingt lots, tous comptés, la
    loi ne les permet pas : l'acte s'inscrit sans elles. À partir de vingt, c'est une limite de la 0.1.0. Le
    refus dit lequel des deux. (3.84) (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : les huit lots des Tilleuls ; brouillon à 999 sur 1 000, enregistré, l'écran montre qu'il
    manque 1.
  - `@negative` : quotité nulle, négative ou décimale ; numéro en double.
  - `@edge` : 19 appartements et 10 garages comptent pour 19 lots, donc acceptés ; 20 appartements, refusés
    avec la raison ; 15 appartements et 10 garages acceptés, sauf si l'acte crée des associations
    partielles ; associations partielles avec 19 lots en tout, refusées et le refus cite la loi ; avec 25
    lots en tout, refusées et le refus dit la limite de la 0.1.0.
  - `@security` : un syndic ne saisit pas l'acte de base.

#### FR-011 : Figer l'acte de base
- **En tant qu'**administratrice, **je veux** valider l'acte, **afin que** plus personne
  ne le change en silence.
- **Règles** : B1, B2, A1, A3, S1. **Loi** : 3.85 § 1. **Brief** : capacités 1 et 3.
- **Critères** :
  - Avec un total de 999 sur 1 000, la validation est refusée et dit qu'il manque 1.
  - Une fois validé, l'acte est en lecture seule, et la preuve est inscrite. Une erreur vue ensuite se
    corrige par un autre acte (FR-012). Valider est un geste sensible (FR-003).
  - Après le premier titre de syndic, Sofia ne valide pas l'acte dont elle a écrit ou corrigé le
    brouillon : Rosa le fait (FR-012). Avant ce titre, Sofia écrit et valide seule. (Décidé par délégation
    du PO)
  - Rosa, appelée à valider, lit la pièce de l'acte si, à la fois, une administratrice l'a déposée pour
    fonder un acte de base, Rosa n'a ni envoyé ni corrigé ce brouillon, et l'acte attend encore sa
    validation. Chaque lecture laisse une trace. (Gardé par le PO le 2026-12-26)
  - Un brouillon sans écart compte dans les confirmations en attente de chaque administratrice qui peut le
    valider. Qui l'a écrit ou corrigé, et ne peut pas le valider, voit qu'il attend une autre personne.
    (Décidé par délégation du PO)
  - Un acte validé dit le jour et la personne. Si sa date d'effet est à venir, il est « validé, pas encore
    en effet », et l'ancien vaut jusque-là. L'ancien devient « remplacé » quand le nouveau prend effet.
    (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : 1 000 sur 1 000 ; Rosa lit la pièce de l'acte écrit par Sofia, puis le valide.
  - `@negative` : lots qui font 999 pour un total de 1 000, validation refusée (cas 4) ; de même 1 001.
  - `@edge` : total de 10 000, accepté si les lots font 10 000, refusé s'ils font 9 999 ; deux validations
    en même temps, une seule passe, l'autre dit que l'acte a changé ; acte validé le 1er mars avec effet au
    1er avril : l'ancien vaut jusqu'au 31 mars, puis il est « remplacé ».
  - `@security` : une écriture directe en base sur un acte validé échoue ; valider avec un code de plus de
    quinze minutes est refusé et l'acte reste un brouillon ; après le premier titre de syndic, valider
    l'acte qu'on a écrit ou corrigé est refusé et l'acte reste un brouillon ; Rosa n'ouvre plus la pièce
    déposée par Sofia dès qu'elle a corrigé le brouillon, ni une fois l'acte validé ; elle n'ouvre pas la
    pièce du jugement qui le fonde ; chaque lecture a sa trace, et sans trace rien n'est rendu.

#### FR-012 : Remplacer l'acte de base
- **En tant qu'**administratrice, **je veux** inscrire un acte modificatif, **afin de**
  suivre une division de lot ou une correction.
- **Règles** : B2, A2, A6, A7, A8, C13, C19. **Loi** : 3.85 §§ 1 et 2, 3.88 § 3, 3.92 § 7. **Brief** :
  capacités 1 et 3.
- **Critères** :
  - Quand le lot A1 est divisé, alors un nouvel acte remplace l'ancien à sa date
    d'effet et dit que A1a et A1b viennent de A1. Les deux restent lisibles.
  - L'acte modificatif cite la décision ou le jugement qui le fonde. Sans fondement cité, il s'inscrit et se
    valide après avertissement, marqué « fondement à préciser » : les nouvelles quotités peuvent être
    contestées. (Décidé par délégation du PO) Si la décision est antérieure à KoproGo, tous les
    copropriétaires sont prévenus quand l'acte est figé. Si l'assemblée s'est tenue hors de KoproGo après
    l'inscription (FR-030), une ligne sous le champ le dit, sans avertissement ; l'acte en porte la marque
    et tous en sont prévenus. (Décidé par délégation du PO)
  - **Lots nés d'une division** : leurs premiers titulaires sont ceux du lot divisé, avec les mêmes droits
    et le même mandataire. Personne ne les inscrit, et tout changement est un transfert (FR-043). Corriger
    les premiers titulaires du lot divisé corrige aussi les leurs, sauf ceux d'un lot dont les titulaires
    ont été constatés à part : il les garde. C'est refusé si l'un de ces lots a déjà changé de mains.
    (Décidé par délégation du PO)
  - **Leurs comptes** : le solde, les appels et les paiements d'avant restent à l'ancien lot, au nom de son
    titulaire. Les charges ordinaires se partagent au jour de l'effet, entre l'ancien lot et les nouveaux,
    selon leurs quotités. (Décidé par délégation du PO)
  - Exemple : A2 est divisé le 1er juillet 2027 en A2a, 100 quotités, et A2b, 60. L'appel de juillet à
    septembre est parti le 20 juin, au nom de A2. Le suivant est de 315,00 € pour A2a et de 189,00 € pour
    A2b. Nadia vend A2b à Ida le 15 septembre : 180,00 € de roulement changent de main. Avec 11 000,00 € de
    charges sur l'année, la clôture rend 175,29 € à Nadia et réclame 15,29 € à Ida, soit 160,00 € en tout.
  - **Constat en attente.** Un lot se divise même si une vente ou une correction l'attend, après
    avertissement : il conseille de confirmer d'abord. Le constat ne se confirme plus tel quel. Il se marque
    « à refaire », et Bruno le refait sur chaque lot né de la division. (Décidé par délégation du PO)
    - Exemple : A2 est vendu à Ida, acte et jouissance le 15 juin 2027. Avant la confirmation, il est divisé
      au 1er juillet en A2a, 100 quotités, et A2b, 60. Refaite sur les deux lots, la vente vaut au 1er
      juillet : 300,00 € et 180,00 € de roulement changent de main, soit 480,00 €. Les charges du 15 au 30
      juin, 77,15 € sur 11 000,00 € de l'année, restent à Nadia et se règlent entre elles. (Décidé par
      délégation du PO, à confirmer par un comptable)
  - **Vente et réunion.** Apprise après la division, une vente se constate sur chaque lot né de lui, au plus
    tôt au jour de la division : limite de la 0.1.0. Des lots ne se réunissent que s'ils ont les mêmes
    titulaires, avec les mêmes droits. (Décidé par délégation du PO)
  - **Premier titre de syndic** : le premier inscrit pour l'ACP, provisoire compris, même clos depuis. Un
    titre à confirmer ne compte pas. (Décidé par délégation du PO)
  - **Lot neuf, qui ne vient d'aucun autre.** Après ce premier titre, ses premiers titulaires passent par
    un constat de correction de Bruno, que Sofia confirme (FR-043). Ce constat reste possible après une
    clôture. L'écran le dit avant la validation de l'acte. Avant ce titre, Sofia les inscrit (FR-013).
    (Décidé par délégation du PO)
  - **Qui écrit un acte ne le valide pas.** Après ce premier titre, tout acte de base est validé par une
    autre personne que celle qui a écrit ou corrigé son brouillon, même si seule la date d'effet change.
    Cela vaut pour l'acte modificatif et pour l'erreur de saisie. Sofia écrit, Rosa valide. Si toutes ont
    touché au brouillon, l'une en écrit un nouveau et une autre le valide. (Décidé par délégation du PO)
  - **La pièce d'un brouillon.** Un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin : la
    pièce de nature « statuts », déposée par une administratrice, à ce titre. Sinon, l'envoi ou la
    correction est refusé, et le refus dit quoi déposer. Il est le même si la pièce n'existe pas. (Décidé
    par délégation du PO)
  - **Un numéro, un lot.** Un numéro de l'acte remplacé désigne le même lot dans l'acte qui le remplace.
    Dire d'où vient un lot ne donne jamais ce numéro à un autre. Un lot réuni à un autre peut garder le
    sien. Si deux numéros étaient échangés, on corrige la nature et les quotités, puis les titulaires par
    un constat. (Décidé par délégation du PO)
  - **Erreur de saisie** : l'acte inscrit ne dit pas ce que dit sa pièce. Sofia en inscrit un autre, avec la
    même pièce, sans décision ni nouvel acte authentique. L'écran demande un motif ; sans réponse, l'acte se
    marque « motif non donné ». Tous les copropriétaires sont prévenus. Il vaut depuis le premier jour du
    plus ancien exercice ouvert. Les appels envoyés, les transferts confirmés et les votes restent. (Décidé
    par délégation du PO, à confirmer par un juriste) Les montants se corrigent ainsi :
    - **Exercice clos** : il ne bouge pas. Une écriture corrective rend ou réclame à chacun la différence
      (FR-035). (PO, 2026-12-27, à confirmer par un comptable)
    - **Exercice ouvert** : la clôture corrige la part ordinaire hors réserve. La part de réserve et les
      frais extraordinaires déjà appelés passent par la même écriture, dès la validation. (Décidé par
      délégation du PO, à confirmer par un comptable)
    - **Limite de la 0.1.0** : le roulement rendu et appelé à une vente déjà confirmée ne se recalcule pas.
      (Décidé par délégation du PO, à confirmer par un comptable)
    - **Avertissement** à la personne qui valide, si les quotités changent et qu'un exercice est clos ou
      qu'une part de réserve a déjà été appelée. Une seule phrase, la même dans tous ces cas : « Les
      anciennes quotités ont déjà servi à des calculs. Une écriture les corrigera, et elle peut être
      contestée. » Elle ne dit ni l'année, ni la réserve, ni un montant. Le syndic lit le détail dans
      l'écriture corrective (FR-035). (Décidé par délégation du PO)
  - **Décision votée, en attente de l'acte.** L'assemblée a changé les quotités ou la répartition des
    charges, et l'acte modificatif n'est pas encore inscrit. KoproGo calcule sur l'acte inscrit, et montre
    la décision « votée, en attente de l'acte ». Un avertissement s'affiche avant l'envoi d'un appel
    (FR-033). (Décidé par délégation du PO, à confirmer par un juriste)
  - **Titulaires et erreur de saisie**, après le premier titre de syndic :
    - un lot garde ses titulaires, même s'il change de numéro. Il reste le même lot, avec ses montants ;
    - un lot ne se retire pas sans dire quels lots le remplacent. Un lot déjà inscrit peut le remplacer,
      s'il a les mêmes titulaires, avec les mêmes droits. Sinon, un constat corrige d'abord les
      titulaires ;
    - un lot né de la correction a les titulaires de son lot d'origine. S'ils sont autres, ou s'il n'a pas
      de lot d'origine, ils passent par un constat de correction de Bruno, que Sofia confirme (FR-043).

    Avant ce premier titre, Sofia inscrit elle-même les titulaires, et tous les copropriétaires en sont
    prévenus. (Décidé par délégation du PO)
  - Exemple : A2 est saisi à 106 quotités au lieu de 160. Après le premier appel de 2027, Sofia écrit l'acte
    corrigé et Rosa le valide. La clôture remet la part ordinaire juste : A2 porte 1 760,00 € sur
    11 000,00 €. Pour la réserve, le premier appel a demandé 15,90 € à A2 au lieu de 24,00 € : l'écriture
    corrective lui réclame 8,10 €, et rend 8,10 € aux lots saisis trop haut. A2 porte ainsi 96,00 € de
    réserve sur l'année. (Décidé par délégation du PO, à confirmer par un comptable)
  - La même erreur, vue après la clôture de 2027 : A2 a porté 1 166,00 € de charges et 63,60 € de réserve,
    au lieu de 1 760,00 € et 96,00 €. L'écriture corrective lui réclame 626,40 €, et rend 626,40 € aux lots
    saisis trop haut. (PO, 2026-12-27, pour l'écriture, à confirmer par un comptable)
  - Un lot saisi en trop ne se retire plus dès qu'un montant est inscrit à son nom : limite de la 0.1.0.
    Un changement de numéro n'est pas un retrait. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : division d'un lot avec sa pièce ; puis sur une décision antérieure, annoncée ; A2 divisé,
    Nadia est titulaire de A2a et de A2b sans autre saisie ; quotités mal recopiées, corrigées sur la même
    pièce avec un motif, et tous sont prévenus ; A2 renuméroté A3 après le titre de Bruno, Nadia en reste
    titulaire et son solde ne change pas ; après le titre de Bruno, chacun de ces actes est écrit par Sofia
    et validé par Rosa ; lot neuf ajouté, ses titulaires sont constatés par Bruno puis confirmés par Sofia ;
    quotités de A2 corrigées après une clôture : validées par Rosa après avertissement, l'écriture
    corrective réclame 626,40 € à A2 ; acte modificatif sans fondement cité, validé après avertissement,
    « fondement à préciser » ; A2 divisé alors que sa vente à Ida attend : validé après avertissement, le
    constat est « à refaire », puis la vente refaite sur A2a et A2b donne 300,00 € et 180,00 € de roulement,
    et 77,15 € restent à Nadia.
  - `@negative` : pas de pièce, ou total faux ; erreur de saisie avec une autre pièce ; constat « à
    refaire » après la division de A2, confirmé tel quel, refusé et Nadia reste titulaire ; réunion de deux
    lots qui n'ont pas les mêmes titulaires ; retrait d'un lot déjà appelé ; premiers titulaires inscrits
    sur A2a, refusé : il en a déjà ; après le titre de Bruno, lot retiré sans dire lequel le remplace, ou
    remplacé par un lot qui a d'autres titulaires ou d'autres droits, refusé et rien ne change ; après ce
    titre, Sofia valide l'acte qu'elle a écrit, ou dont elle a corrigé le brouillon, même pour la seule date
    d'effet, refusé et le brouillon reste ; Sofia inscrit seule les titulaires d'un lot neuf, refusé ;
    numéro A2 donné à un lot qui vient de B1, refusé ; brouillon envoyé, puis corrigé, avec un PV, un
    jugement, des statuts déposés par Bruno ou une pièce inconnue : même refus, et rien ne change ; montant
    d'écriture corrective envoyé avec la validation, refusé : KoproGo seul le calcule .
  - `@edge` : effet pendant une assemblée convoquée : elle garde les quotités du jour de la séance ; les
    trois exemples, chacun avec ses montants ; correction des premiers titulaires de A2 après la division,
    A2a et A2b sont corrigés aussi ; la même après la vente de A2b, refusée ; A2b corrigé à part, puis A2 :
    A2a change, A2b garde les siens ; correction des quotités, l'exercice déjà clos ne change pas,
    l'écriture est dans l'exercice ouvert et ses lignes font zéro au centime ; erreur de saisie corrigée
    sans motif, « motif non donné », une ligne sous le champ et aucun avertissement ; A2 divisé sans constat
    en attente, aucun avertissement ; numéro de lot corrigé seul, ni avertissement, ni écriture ; quotités
    corrigées sans exercice clos, une part de réserve déjà appelée : la même phrase que pour un exercice
    clos ; ni l'un ni l'autre, aucun avertissement ; acte modificatif fondé sur une assemblée tenue hors de
    KoproGo après l'inscription : une ligne sous le champ, aucun avertissement, la marque et l'annonce à
    tous ; décision votée le 12 mars, montrée « votée, en attente de l'acte », puis plus une fois l'acte en
    effet ; même renumérotation avant le premier titre de syndic, Sofia inscrit les titulaires et tous sont
    prévenus ; lot oublié, ajouté après ce titre, ses titulaires sont constatés par Bruno puis confirmés ;
    lot remplacé par un lot déjà inscrit, de mêmes titulaires et de mêmes droits, accepté ; titre de Bruno
    clos depuis, les mêmes règles valent ; avant ce titre, Sofia écrit et valide seule, et inscrit les
    titulaires d'un lot neuf ; brouillon écrit avant ce titre, validé après : une autre personne le valide ;
    Sofia et Rosa ont toutes deux touché au brouillon, Sofia en écrit un nouveau et Rosa le valide ; seule
    la date d'effet change, Sofia l'a écrit, Rosa le valide ; numéros G1 et G2 échangés : nature et quotités
    corrigées, puis les titulaires de chacun par un constat ; A1 et A2 réunis sous le numéro A1, accepté ;
    lot neuf constaté après une clôture, accepté ; mandat de Bruno échu, le lot neuf attend le constat du
    syndic suivant.
  - `@security` : l'ancien acte ne peut être ni supprimé ni redaté ; un syndic n'inscrit pas une erreur de
    saisie ; elle n'entre jamais sans son annonce à tous ; qui a écrit un acte ne le valide pas, quels que
    soient ses titres dans l'ACP ; Rosa, qui valide, ne lit ni année, ni réserve, ni montant, dans
    l'avertissement comme ailleurs ; chacun lit sa seule ligne de l'écriture.

#### FR-013 : Suivre qui détient un lot
- **En tant qu'**administratrice, **je veux** inscrire les titulaires d'un lot, **afin
  de** savoir qui vote et qui paie.
- **Règles** : B3, B4, C5, C8, S1. **Loi** : 3.86 § 3, 3.87 § 1, 3.94 § 5. **Brief** :
  capacités 1 et 2.
- **Critères** :
  - Ève et Marc n'ont désigné personne : la participation du lot C2 est suspendue.
  - Ils désignent Ève par écrit : elle est convoquée et vote pour C2. Ève et Marc sont prévenus de cette
    inscription, comme de toute autre qui suit (FR-046). (Décidé par délégation du PO)
  - Sofia ne s'inscrit jamais comme mandataire d'un lot : une autre administratrice le fait. Inscrire un
    mandataire est un geste sensible (FR-003). (Décidé par délégation du PO)
  - **Fin de la désignation.** Elle finit d'elle-même au jour d'effet d'un transfert ou d'une correction
    (FR-043), dans trois cas : aucun de ceux qui l'ont donnée n'est encore titulaire ; un seul titulaire
    reste, sans droit partagé ; le mandataire était titulaire du lot et ne l'est plus. Sinon, elle ne change
    pas. Si le lot reste partagé, sa participation est suspendue jusqu'à une nouvelle désignation. (Décidé
    par délégation du PO, à confirmer par un juriste) Une désignation finie ne reprend jamais, même si un
    ancien titulaire revient : il en faut une nouvelle. (Décidé par délégation du PO)
  - **Limites de la 0.1.0** : un mandataire sans titre dans l'ACP n'y a aucun accès, et un mandataire ne
    renonce pas dans le produit. Les titulaires en désignent un autre. (Décidé par délégation du PO, à
    confirmer par un juriste)
  - L'appel de C2 est au nom de la personne désignée. Sans désignation, il est au nom d'Ève, première
    titulaire inscrite. Il en va de même pour tout lot à plusieurs titulaires, usufruit compris. Cela dit à
    qui l'appel s'adresse, pas qui doit la somme. (Décidé par délégation du PO, à confirmer par un juriste)
    L'ordre des titulaires inscrits est celui du jour depuis lequel chacun est titulaire de ce lot sans
    interruption ; le même jour, l'ordre des noms dans l'inscription. Qui reste titulaire garde donc son
    rang quand un autre vend ou que sa part change ; qui vend tout puis rachète repart à la fin. Si le
    constat et la confirmation donnent les noms dans un ordre différent, celui de la confirmation compte ;
    les noms se comparent toujours comme un ensemble. À la correction des premiers titulaires, qui reste
    garde son rang et passe avant les nouveaux. Le serveur garde cet ordre, et un lot rend ses titulaires
    dans cet ordre. (Décidé par délégation du PO)
  - Un lot en usufruit : ses titulaires sont tous tenus de la charge entière.
  - Le lot A2 est vendu : Bruno constate l'acte. Sofia lit cet acte, et lui seul, puis
    confirme le nouveau titulaire.
  - Sofia n'inscrit seule que les premiers titulaires d'un lot. Dès que le lot en a, c'est refusé : en
    ajouter, en ôter ou en changer un passe par un constat de Bruno, vente, autre transfert ou correction
    des premiers titulaires (FR-043). Le mandataire d'un lot se désigne comme avant. (Décidé par délégation
    du PO)
  - **Titulaires oubliés.** Après le premier titre de syndic, Sofia inscrit encore seule les titulaires
    d'un lot qui n'en a jamais eu, s'il était déjà dans l'acte de base avant ce titre. Tous les
    copropriétaires sont prévenus. Pour un lot ajouté depuis, neuf ou né d'une correction, c'est refusé :
    ses titulaires viennent de son lot d'origine ou d'un constat (FR-012). (Décidé par délégation du PO)
  - **Qui constate ne confirme pas.** La personne qui a inscrit un constat ne le confirme pas, quels que
    soient ses titres au moment de confirmer. Cela vaut aussi pour qui a inscrit une version remplacée, ou
    un constat sans suite de la même vente. Une autre administratrice confirme, ajoutée au besoin par la
    commande du serveur (FR-050). (Décidé par délégation du PO)
  - **Les personnes du constat.** Sofia confirme les personnes que le constat nomme. Une de plus, une de
    moins ou une autre : c'est refusé, et Bruno remplace son constat. Pour un nom sans fiche citée, la
    fiche rattachée, nouvelle ou existante, porte ce nom. Majuscules, accents, espaces, traits d'union et
    apostrophes, droites ou courbes, ne comptent pas. (Décidé par délégation du PO)
  - **Le courriel du constat.** Si le constat en donne un, la fiche confirmée porte le même, ou aucun. Un
    autre courriel est refusé comme une autre personne, et Bruno remplace son constat, au besoin sans
    courriel. Les majuscules ne comptent pas. Si le constat n'en donne pas, une fiche inscrite depuis ce
    constat n'en porte pas à la confirmation. Il s'ajoute ensuite selon FR-002. (Décidé par délégation du
    PO)
  - Une fois la confirmation faite, et pas avant, Bruno voit la fiche retenue parmi les titulaires du lot.
    (Décidé par délégation du PO)
  - Si la fiche a un nom mal écrit, il se corrige d'abord (FR-050), ou la personne est inscrite sur une autre
    fiche, sans courriel. Si c'est le constat qui est mal écrit, Bruno le remplace.
  - Les premiers titulaires portent tout depuis la reprise, et les charges datées d'avant elle, quelle que
    soit la date d'effet saisie. Pour un lot créé ensuite, c'est depuis l'effet de l'acte qui le crée
    (FR-012). (Décidé par délégation du PO)
  - Un premier titulaire faux, ou de mauvais droits, se corrigent par un constat de correction (FR-043).
    Sofia en lit la pièce, les bons titulaires et le jour de la première inscription, jusqu'à sa
    confirmation. Elle ne lit pas le motif. Sans pièce, elle l'apprend par un avertissement, et la
    correction se marque « sans pièce » (FR-043). Ce jour, le produit le calcule : personne ne le saisit, et
    Sofia ne le retape pas. Envoyé et différent, la confirmation est refusée. (Décidé par délégation du PO)
  - Le courriel d'Ida, inscrit à la confirmation, est à confirmer (FR-002). D'ici l'usage de son lien, ce
    qui s'adresse à elle part sur papier.
  - Si ce courriel est déjà sur une autre fiche, la vente se confirme quand même. Si c'est la même
    personne, Sofia vise la fiche existante, si elle porte le nom du constat. Sinon, Ida est inscrite sans
    courriel.
  - Sofia n'inscrit ni ne confirme un lot à son propre nom : ni une première inscription, ni une vente, ni
    une correction. Le refus dit qu'une autre personne administratrice le fait, ajoutée au besoin par la
    commande du serveur (FR-050). (Décidé par délégation du PO)
  - Inscrire une détention, comme la confirmer, est un geste sensible (FR-003).
  - Une fiche effacée ne devient ni titulaire, ni mandataire (FR-045). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : premiers titulaires inscrits, un propriétaire unique sur un lot, une indivision avec
    mandataire sur un autre ; titulaire confirmé après lecture de l'acte de vente ; Sofia achète un lot, une
    seconde administratrice est ajoutée, puis confirme ; Ida, sans fiche au constat, est inscrite sous ce
    nom puis confirmée, et Bruno voit sa fiche ; Sofia a inscrit le constat, une autre administratrice le
    confirme ; titulaires oubliés d'un lot du premier acte de base, inscrits par Sofia après le titre de
    Bruno, et tous sont prévenus ; mandataire de C2 inscrit par Sofia, Ève et Marc sont prévenus ;
    correction confirmée par Sofia, qui lit le jour de la première inscription sans le saisir.
  - `@negative` : parts d'indivision qui ne font pas un entier ; vente dont l'acte n'est pas encore
    constaté ; Sofia achète un lot et reste seule administratrice, la vente n'est pas confirmée ; nouveaux
    titulaires inscrits sans constat sur un lot qui en a déjà, refusé et rien ne change ; Lin confirmée à la
    place d'Ida, Lin en plus d'Ida, ou une seule des deux personnes du constat, refusé chaque fois et Nadia
    reste titulaire ; après le titre de Bruno, titulaires d'un lot neuf ou né d'une correction inscrits par
    Sofia sans constat, refusé ; fiche d'Ida avec un autre courriel que celui du constat, refusé et Nadia
    reste titulaire ; constat sans courriel, fiche neuve inscrite avec un courriel, refusé ; correction
    confirmée avec un autre jour que celui du constat, refusée et rien ne change ; première inscription de
    Sofia sur un lot, par Sofia, refusée, et le refus dit qu'une autre personne administratrice le fait ;
    Nadia, effacée, inscrite titulaire ou mandataire d'un lot, refusé et rien ne change.
  - `@edge` : mandataire changé après la convocation, le nouveau vote et la convocation reste valable ; un
    même titulaire pour deux lots compte pour une tête, avec les quotités des deux ; Ève et Marc sans
    mandataire, l'appel de C2 est au nom d'Ève ; Marc désigné, le suivant est au nom de Marc ; lot en
    usufruit sans mandataire, l'appel est au nom du premier titulaire inscrit, et tous restent tenus de la
    charge entière ; Ida confirmée comme titulaire, lien pas encore utilisé : son appel est à envoyer sur
    papier ; courriel d'Ida déjà sur la fiche d'une autre personne, la vente se confirme et Ida est inscrite
    sans courriel ; une détention inscrite avec un code de quatorze minutes, acceptée ; Nadia inscrite avec
    effet au 1er mars, reprise au 1er janvier : elle porte les charges de janvier et février ; fiche
    existante au nom du constat, à un accent près, la vente se confirme ; fiche au nom mal écrit, refusée,
    puis corrigée par la commande du serveur, la même confirmation passe ; fiche avec le courriel du
    constat, sans courriel, ou avec le même à une majuscule près, la vente se confirme ; fiche au nom du
    constat, à une apostrophe droite ou courbe près, elle se confirme ; constat sans courriel, fiche d'avant
    ce constat qui en porte un, elle se confirme ; mandataire remplacé, chaque titulaire est prévenu de
    nouveau ; correction confirmée sans envoyer ce jour, acceptée ; avec le même jour, acceptée aussi ; Ève,
    mandataire de C2, et Marc vendent tout à Ida et Lin : la désignation est finie, C2 est suspendu et
    l'appel suivant est au nom d'Ida, nommée la première à la confirmation ; constat au nom d'Ida puis Lin,
    confirmation au nom de Lin puis Ida : elle passe, le lot rend Lin puis Ida, et l'appel suivant est au
    nom de Lin ; Marc rachète la part d'Ève, mandataire : il est seul titulaire, vote sans désignation et
    l'appel suivant est à son nom ; Ève, mandataire, vend sa part à Lin : la désignation est finie, C2 est
    suspendu et l'appel suivant est au nom de Marc, titulaire depuis plus longtemps que Lin ; Marc vend sa
    part à Lin : Ève reste mandataire ; mandataire jamais titulaire, Marc seul vend sa part à Lin, il le
    reste, puis Ève vend la sienne, la désignation est finie ; vente du 15 juin confirmée le 25, la
    désignation est finie au 15 juin ; correction des premiers titulaires, Ève et Marc remplacés par Ida et
    Lin, leur mandataire jamais titulaire ne l'est plus, et les votes déjà donnés restent ; C2 sans
    mandataire, correction qui remplace Ève par Ida et garde Marc : le lot rend Marc puis Ida, et l'appel
    suivant est au nom de Marc ; Ève, mandataire, vend sa part à Lin puis la rachète : sa désignation ne
    reprend pas, C2 reste suspendu jusqu'à une nouvelle, et l'appel suivant est au nom de Marc : Ève repart
    à la fin.
  - `@security` : un titulaire ne se désigne pas seul contre les autres sans pièce ; Sofia ne lit aucune
    autre pièce de la vente ; d'une correction, elle lit la pièce et les titulaires, jamais le motif ; Sofia
    ne s'inscrit titulaire d'aucun lot ; avant la confirmation, Sofia lit l'adresse et le courriel d'Ida,
    Bruno et Paul ne lisent que son nom et son droit ; après la confirmation, Sofia ne les lit plus par la
    vente ; la personne qui a inscrit le constat ne le confirme pas, ni si elle n'en a inscrit qu'une
    version remplacée, ni si elle n'est plus syndic, et chaque fois rien ne change ; avant la confirmation,
    Bruno ne voit pas la fiche retenue ; avec un code de plus de quinze minutes, Sofia n'inscrit ni ne
    confirme une détention, et n'inscrit aucun mandataire ; Sofia, titulaire de C2 avec Ève, ne s'inscrit
    pas comme mandataire, et Rosa l'inscrit sur l'écrit des deux ; une personne sans titre dans l'ACP,
    désignée mandataire de C2, n'y lit rien et n'y fait rien.

#### FR-014 : Inscrire les règles propres à l'ACP
- **En tant que** syndic, **je veux** inscrire le ROI et les clés de répartition, **afin
  que** le produit les applique.
- **Règles** : A8, B6, B8, C1, C12, C20, A2. **Loi** : 3.85, 3.86 § 3, 3.93 § 3, 3.100.
  **Brief** : capacité 1.
- **Critères** :
  - La clé « ascenseur » exclut les garages : seuls les lots concernés paient.
  - Le seuil de mise en concurrence cite la décision qui le fixe. Si elle est antérieure à KoproGo, son PV
    est joint et tous les copropriétaires sont prévenus. Sans décision citée, il s'inscrit après
    avertissement, et tous lisent « décision à préciser ». Il ne sert qu'à avertir. Si l'assemblée s'est
    tenue hors de KoproGo après l'inscription (FR-030), une ligne sous le champ le dit, sans avertissement ;
    le seuil en porte la marque et tous en sont prévenus. (Décidé par délégation du PO)
  - Bruno inscrit les deux comptes bancaires de l'ACP, avec un document de la banque. Tous les
    copropriétaires sont prévenus aussitôt, dès la première inscription.
  - Le premier compte sert tout de suite. Un nouveau compte inscrit le 3 mars sert à partir du
    10 mars. D'ici là, appels et virements gardent l'ancien. (Décidé par délégation du PO)
  - Limite de la 0.1.0 : un premier compte mal saisi se remplace aussi en sept jours. L'écran conseille de
    ne rien appeler d'ici là. Un appel déjà parti se renvoie ensuite (FR-033). (Décidé par délégation du PO)
  - Le ROI fixe le début de l'exercice, sinon c'est le 1er janvier. Il se corrige par de nouvelles règles,
    avant le premier appel ou la première charge. Ensuite, c'est refusé : limite de la 0.1.0. (Décidé par
    délégation du PO)
  - Une clause qui fixe la seconde assemblée à 25 % de présence n'est pas appliquée, et
    l'article 3.87 § 5 est affiché.
- **Tests** :
  - `@happy` : période annuelle et deux clés ; seuil sans décision, inscrit après avertissement, et Nadia
    lit « décision à préciser ».
  - `@negative` : clé sans aucun lot, ou lot inconnu, refusée (cas 4) ; seuil qui cite une décision d'une
    autre ACP, refusé (cas 4) ; seuil inscrit par Nadia, refusé (cas 1) ; compte sans document de la banque,
    refusé (cas 5) ; IBAN invalide, ou même compte pour les deux fonds, refusé (cas 4) ; début d'exercice
    changé après le premier appel, refusé et rien ne change.
  - `@edge` : seuil avec sa décision, aucun avertissement ; décision d'une assemblée tenue hors de KoproGo
    après l'inscription : une ligne sous le champ, aucun avertissement, la marque et l'annonce à tous ;
    règle remplacée en cours d'année, chaque charge suit celle de sa date ; nouveau compte au sixième jour,
    l'ancien sert, au septième, le nouveau ; un second changement pendant l'attente repart pour sept jours ;
    premier compte remplacé le lendemain, le nouveau sert au septième jour, comme les autres ; début
    d'exercice changé avant tout appel et toute charge, accepté.
  - `@security` : un comptable ne change ni une clé, ni un compte de l'ACP ; un compte ne
    change jamais sans annonce ; une date d'effet passée ne raccourcit pas les sept jours.

#### FR-015 : Donner la liste des participants
- **En tant que** copropriétaire, **je veux** la liste des autres copropriétaires,
  **afin de** pouvoir les joindre, par exemple pour demander une assemblée.
- **Règles** : B9. **Loi** : 3.89 § 5, 14°. **Brief** : capacités 1 et 2.
- **Critères** :
  - Nadia demande la liste : elle reçoit noms, adresses, quotités et lots. Sa demande est inscrite. Avant,
    l'écran dit : « Votre demande sera inscrite. Les personnes de la liste la verront. » (Décidé par
    délégation du PO)
  - Le courriel et le téléphone n'y sont pas : la loi ne les cite pas.
- **Tests** :
  - `@happy` : demande de Nadia, puis du notaire dans un dossier de vente.
  - `@negative` : demande d'un ancien copropriétaire, refusée (cas 1).
  - `@edge` : ACP sans syndic, la liste reste disponible.
  - `@security` : un comptable ne l'obtient pas ; la liste n'est jamais montrée sans
    demande.

#### FR-016 : Reprendre une ACP déjà en vie
- **En tant que** syndic, **je veux** inscrire la situation de départ, **afin de** ne pas
  attendre un dossier parfait.
- **Règles** : A3, A4, C2, C8, C19, C20, M2. **Loi** : 3.86 § 3, 3.89 § 5, 7°. **Brief** : capacités 1 et 6.
- **Critères** :
  - Soldes, deux fonds, derniers PV et mandat en cours s'inscrivent à une date de
    reprise, avec leurs pièces.
  - Aux Tilleuls : 14 975,00 € en banque et 25,00 € dus par Nadia font 3 000,00 € de
    roulement et 12 000,00 € de réserve. L'ACP ne doit rien.
  - La reprise dit deux montants : le roulement du jour et, dedans, le roulement permanent, lu dans
    les derniers comptes approuvés. Ils sont égaux si elle suit une clôture. (Décidé par délégation
    du PO, à confirmer par un comptable)
  - Autre cas, reprise le 1er juillet 2027 : 3 400,00 € de roulement, dont 3 000,00 € permanents. De
    juillet à décembre, 6 000,00 € sont appelés hors réserve et 5 500,00 € validés. Si Nadia vend A2
    en décembre, on lui rend 480,00 €, pas 544,00 €. La première clôture rend 144,00 € à A2 : 64,00 €
    d'avant la reprise, à qui avait le lot le 1er juillet, donc Nadia, et 80,00 € d'après, selon les
    appels et les charges de chacune (FR-043). Le roulement revient à 3 000,00 €. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - La reprise demande les charges ordinaires de l'exercice précédent, avec leur pièce : 12 000,00 € pour
    2026. En cours d'exercice, elle demande aussi celles de l'exercice entamé, d'avant la reprise. Elles
    fixent la réserve minimum des budgets suivants (FR-030). Un montant sans pièce s'inscrit après
    avertissement, « sans pièce », et sert de base : l'écran le dit à côté du minimum. Il ne change aucun
    solde. Si elles manquent, elles sont listées comme manquantes et la reprise passe. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - Sans syndic, ou avec un mandat déjà échu, la reprise attend : l'ACP nomme d'abord un syndic, qui la fait
    (FR-008). (Déduit de M2) Sofia ne voit jamais les comptes.
  - Ce que l'ACP doit s'inscrit créancier par créancier, avec sa facture. La somme des lignes
    fait le total des dettes. (Décidé par délégation du PO, à confirmer par un comptable)
  - Ce qui manque est listé comme manquant. Rien d'antérieur n'est reconstitué. La saisie se fait lot par
    lot : un moyen pour un grand nombre de lots vient en 0.2.0 (section 3). (Décidé par délégation du PO)
  - Chaque copropriétaire voit son solde de départ et la pièce qui le fonde. S'il est faux,
    une nouvelle reprise remplace la première, et les deux restent lisibles.
  - Limite de la 0.1.0 : la reprise ne se corrige plus dès qu'un exercice est clos ou qu'un transfert est
    confirmé. (Gardé par le PO le 2026-12-26, à confirmer par un comptable) Corriger les premiers titulaires
    d'un lot ne la fige pas. (Décidé par délégation du PO, à confirmer par un comptable)
  - **La reprise d'abord.** Tant qu'elle n'est pas inscrite, aucun transfert ne se confirme (FR-043) et
    aucun exercice ne se clôt (FR-035). Le refus dit de l'inscrire, même à zéro. Une ACP neuve inscrit une
    reprise à zéro. (Décidé par délégation du PO)
  - Sa date n'est jamais après celle d'un appel, d'une charge ou d'un paiement déjà inscrit. (Décidé par
    délégation du PO)
  - Un fournisseur rend l'argent d'une charge d'avant la reprise : Bruno l'encode comme de l'argent reçu
    sans lot, au nom du fournisseur (FR-034). Il va au plus ancien exercice ouvert. Aucun solde ne bouge.
    (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : reprise des Tilleuls au 1er janvier ; puis un solde corrigé ; puis une reprise avec deux
    créanciers ; ACP neuve, reprise à zéro ; 12 000,00 € de charges ordinaires de 2026 sans pièce, inscrites
    après avertissement, « sans pièce » : le minimum de 2027 est de 600,00 €, la mention est à côté, et
    aucun solde ne change.
  - `@negative` : trésorerie et sommes dues à l'ACP différentes des deux fonds et des dettes, l'écart est
    montré et bloque la validation ; dettes sans ligne, ou dont la somme est fausse ; roulement permanent
    absent ou négatif ; deux lignes de charges ordinaires pour le même exercice, refusé (cas 4) ; reprise
    corrigée après une clôture, refusée ; après un transfert confirmé, refusée ; reprise datée du 1er avril
    alors qu'un paiement du 12 mars est inscrit, refusée et rien ne change ; reprise envoyée par Bruno sous
    un mandat échu, refusée.
  - `@edge` : ACP inscrite avec un mandat déjà échu : la reprise attend, puis Claire, une fois syndic, la
    fait ; la reprise qui corrige garde les dettes déjà payées ; reprise au 1er juillet, les 400,00 €
    d'écart d'avant sont rendus une seule fois, à la première clôture ; roulement du jour de 2 800,00 € pour
    3 000,00 € permanents, la première clôture réclame 200,00 €, dont 32,00 € pour A2 ; ACP neuve, roulement
    permanent à zéro, la vente ne rend et n'appelle rien ; charges de 2026 absentes, la reprise est validée
    et le budget suivant montre un repère ; reprise corrigée alors qu'un constat de vente attend sa
    confirmation, acceptée ; première reprise inscrite alors qu'un constat de vente attend sa confirmation,
    acceptée ; reprise corrigée après une correction confirmée des premiers titulaires, acceptée ; reprise
    datée du jour même du premier paiement inscrit, acceptée ; 120,00 € rendus par un fournisseur pour une
    facture de 2026, encodés sans lot, dans le plus ancien exercice ouvert.
  - `@security` : une reprise validée ne se refait pas, elle se corrige par un acte qui la
    remplace ; Nadia n'y lit pas l'IBAN d'un créancier.

### Module : Assemblée

#### FR-020 : Préparer l'ordre du jour
- **En tant que** syndic, **je veux** composer l'ordre du jour, **afin que** chaque
  point porte la bonne majorité.
- **Règles** : G0, G4, G9, G22, G23, M7. **Loi** : 3.87 §§ 2 à 4, 3.88, 3.89 § 5, 12°, 3.92 §§ 1 et 9.
  **Brief** : capacité 4.
- **Critères** :
  - Une assemblée ordinaire propose d'office les points que la loi demande chaque année :
    comptes, deux budgets, commissaire aux comptes, évaluation des contrats.
  - **Période du ROI proche.** Elle l'est 90 jours avant son premier jour, comme l'alerte de fin de mandat
    (FR-008). Tant que l'assemblée ordinaire n'est pas tenue, le syndic lit dans ses échéances (FR-009)
    l'assemblée à tenir, le dernier jour de la période et l'étape proposée. C'est une information. Elle
    n'arrête rien. (Décidé par délégation du PO)
    - Exemple, avec une période du 1er au 15 mars 2027 : Bruno la lit dès le 1er décembre 2026. Il lui reste
      le temps de recevoir les propositions, jusqu'au 8 février, puis de convoquer quinze jours avant.
  - « Refaire la toiture » est de nature « travaux aux parties communes » : le produit
    affiche deux tiers, et personne ne peut le changer.
  - **La nature donne la majorité.** La liste fermée des natures et la majorité de chacune sont dans le
    [modèle, § 7](../domaine/modele-de-domaine.md#la-nature-décide-de-la-majorité). Ce PRD ne la recopie
    pas. Une décision hors de la liste est de nature « autre », à la majorité absolue. (Loi, 3.87 § 8)
  - **Quotités changées par une autre décision.** Si des travaux, une division, une réunion ou une
    disposition l'exigent, la majorité de cette décision suffit. (Loi, 3.88 § 3) Le point prend alors la
    nature de la décision qui l'exige. La nature « quotités » garde l'unanimité de tous. (Décidé par
    délégation du PO, à confirmer par un juriste)
  - **Démolition motivée.** Là où cette nature se choisit, une ligne sous le champ dit : « Sauf accord de
    tous, l'ACP doit saisir le juge de paix dans les quatre mois de l'assemblée. D'ici le jugement
    définitif, la décision ne s'exécute pas. Les copropriétaires visés ne paient aucun frais de ce procès :
    KoproGo ne le calcule pas. » C'est une information : rien n'est à confirmer, et le point se vote et
    s'inscrit comme tout autre. (Décidé par délégation du PO)
    - **Limite de la 0.1.0.** KoproGo ne suit pas ce délai et ne calcule pas cette dispense. (Décidé par
      délégation du PO)
  - « Évaluation des contrats réguliers » est un point d'information : il n'a pas de majorité,
    et l'écran dit qu'il ne se vote pas.
  - Une proposition de Nadia reçue trois semaines avant la période y figure. Reçue trop
    tard, elle passe à l'assemblée suivante, et Nadia le sait.
  - Paul, membre du conseil, propose un point au nom du conseil. L'ordre du jour le dit.
  - **Point ajouté après l'envoi**, même en séance : il s'ajoute après avertissement, se marque « ajouté
    après l'envoi » et peut se voter. Les copropriétaires ne l'ont pas reçu, et la décision peut être
    contestée. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : comptes, budgets, toiture, nomination du syndic ; proposition du conseil ; point « repeindre
    le hall » ajouté en séance, après avertissement, marqué « ajouté après l'envoi », puis voté.
  - `@negative` : point sans nature, refusé ; proposition envoyée par Omar, sans titre dans l'ACP visée,
    refusée.
  - `@edge` : proposition reçue exactement trois semaines avant, elle est à l'ordre du jour ; reçue un jour
    plus tard, elle passe à l'assemblée suivante ; deux budgets annexés, l'ordinaire et l'extraordinaire,
    chacun a son point ; chaque nature de la table du modèle, un test par ligne, avec sa majorité ; A1 et A2
    réunis, ce qui change les quotités : le point est de nature « division ou réunion de lots », aux quatre
    cinquièmes ; quotités changées sans autre décision, l'unanimité des 1 000 voix ; nature « démolition
    motivée » choisie : la ligne se lit sous le champ, sans avertissement à confirmer, et le point
    s'inscrit ; une autre nature choisie : la ligne n'y est pas ; période du 1er au 15 mars 2027 : rien le
    30 novembre 2026, l'échéance se lit le 1er décembre, encore le 12 mars avant la séance, et plus une fois
    l'assemblée tenue ; période passée sans assemblée, l'échéance reste, en retard dès le 16 mars ; point
    ajouté avant l'envoi, aucun avertissement ni mention.
  - `@security` : une majorité envoyée par l'écran est refusée ; Nadia, qui n'est pas
    au conseil, ne propose pas en son nom ; ni le commissaire, ni un délégué ne proposent.

#### FR-021 : Convoquer
- **En tant que** syndic, **je veux** convoquer dans les formes, **afin que**
  l'assemblée soit valable.
- **Règles** : A1, A4, G1, G2, G15, G21, M2, M21. **Loi** : 3.87 §§ 1 et 3, 3.89 § 5, 6°. **Brief** :
  capacité 4.
- **Critères** :
  - Nadia a déposé elle-même son accord écrit : elle est convoquée par courriel. Omar n'en a pas donné : son
    document est prêt pour le recommandé. Un accord sans son écrit s'inscrit après avertissement, marqué
    « accord écrit à joindre ». (Décidé par délégation du PO) Une personne dont le courriel est à confirmer
    est convoquée par recommandé (FR-002). Un accès fermé retire l'accord : il faut en déposer un nouveau
    (FR-050).
  - L'affiche pour les occupants sans droit de vote est prête, avec la date de l'assemblée. Le syndic la
    pose lui-même. (Loi, 3.89 § 5, 6°)
  - **Observations des occupants.** Ce sont des demandes ou observations écrites, sur les parties communes.
    (Loi, 3.89 § 5, 6°) La personne qui tient la séance note à l'ouverture celles qu'elle a reçues. L'écran
    les montre à elle seule, et elle les lit à voix haute. Une observation n'est ni un point, ni un vote :
    elle ne change ni l'ordre du jour, ni le quorum, ni un résultat. Sans observation, la séance s'ouvre de
    même. (Décidé par délégation du PO)
    - **Qui les lit dans KoproGo.** La personne qui tient la séance, jusqu'au PV transmis. Ensuite,
      personne, même en dépannage. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Combien de temps.** Le texte s'efface dès que le PV est transmis. Si le PV ne l'est jamais, il
      s'efface au plus tard quatre mois après l'assemblée. Effacé, il ne revient pas, ni dans une lecture à
      une date passée (FR-044), ni si une autre pièce remplace le PV. (Décidé par délégation du PO, à
      confirmer par l'ASBL)
    - **Hors de l'acte.** Le texte n'est ni dans le PV, ni dans le contenu haché d'un acte. L'effacer ne
      change aucun acte validé et ne rompt aucune preuve (FR-041). (Décidé par délégation du PO)
    - **Conseil sous le champ** : « Écrivez le fait et l'endroit : « Le hall est mal éclairé. » Ne nommez ni
      l'occupant, ni un voisin. N'écrivez rien sur la santé, une dette ou une plainte. » C'est un conseil,
      pas un avertissement : il ne demande rien et n'arrête rien. (Décidé par délégation du PO)
  - La convocation dit si l'on peut participer à distance.
  - Avant l'envoi, Bruno lit la convocation telle qu'elle partira, et qui la recevra par
    courriel ou par recommandé. Rien ne part à ce moment.
  - L'assemblée préparée tombe après le dernier jour du mandat de Bruno : la préparation montre la date de
    fin du mandat, et dit que Bruno ne pourra plus la tenir. C'est une information. Elle n'arrête rien, et
    n'est pas un avertissement. (Décidé par délégation du PO)
  - Après l'envoi, l'assemblée garde sa convocation : chacun la retrouve, avec sa date.
  - Limite de la 0.1.0 : une assemblée déjà convoquée ne se reporte pas et ne s'annule pas. On en convoque
    une autre, et les deux restent lisibles. (Décidé par délégation du PO)
  - **Moins de quinze jours.** La convocation part après avertissement : ce que l'assemblée décide peut être
    contesté. « Pourquoi c'est urgent » n'apparaît que dans ce cas. Donnée, l'urgence est notée dans la
    convocation. Sans réponse, la convocation part quand même. (Décidé par délégation du PO)
  - **Autres situations du même avertissement** : un seul des deux budgets à l'ordre du jour de l'assemblée
    ordinaire ; un point hors de la requête (FR-025) ; un autre point que nommer un syndic, sans syndic
    (FR-008) ; une seconde séance trop proche (FR-022, FR-023). Il les regroupe toutes. (Décidé par
    délégation du PO)
  - Nadia refuse le courriel, ou retire son accord, sans pièce. Le jour et l'auteur sont gardés. Cela vaut
    pour les envois suivants : une convocation déjà partie reste valable. (Décidé par délégation du PO, à
    confirmer par un juriste)
- **Tests** :
  - `@happy` : aperçu, puis envoi vingt jours avant ; affiche prête, avec le 12 mars 2027 ; observation « Le
    hall est mal éclairé. » notée à l'ouverture par Bruno, qui tient la séance : il la lit à l'écran, le
    conseil est sous le champ, et le PV ne la contient pas ; accord de Nadia retiré, sa convocation suivante
    part en recommandé ; assemblée le 12 avril, mandat jusqu'au 31 mars : la préparation montre le 31 mars,
    et l'envoi passe ; envoi quatorze jours avant : la convocation part après avertissement ; accord de Lin
    inscrit sans écrit, après avertissement, « accord écrit à joindre ».
  - `@negative` : envoi par Bruno le lendemain de la fin de son mandat, refusé et rien ne part (cas 1) ;
    seconde convocation de la même assemblée déjà partie, refusée (cas 4) ; accord au courriel déposé par
    Bruno au nom de Nadia, refusé (cas 1).
  - `@edge` : exactement quinze jours, aucun avertissement, quatorze, l'avertissement ; urgence dite, elle
    est dans la convocation, non dite, la convocation part sans elle ; quatorze jours et un seul des deux
    budgets, un seul avertissement dit les deux faits ; seconde séance quatorze jours après la première,
    l'avertissement se montre à l'envoi, et si Bruno renonce, rien ne part et la séance reste préparée ; les
    deux budgets y sont, aucun avertissement ; aucune observation d'occupant, la séance s'ouvre sans
    avertissement ; une observation notée, le quorum et l'ordre du jour sont les mêmes que sans elle ;
    assemblée du 12 mars 2027, PV jamais transmis : Bruno lit encore l'observation le 12 juillet 2027,
    dernier jour, et le 13 elle est effacée ; PV transmis le 2 avril : effacée le 2 avril ; PV transmis le
    15 juillet : effacée le 13 déjà ; procès sur une décision de cette assemblée, inscrit en mai 2027 : les
    deux moments ne changent pas ; une autre pièce remplace le PV : le texte effacé ne revient pas ; texte
    effacé, l'état du 12 mars ne le montre pas, et la preuve de chaque acte de l'assemblée se vérifie comme
    avant ; courriel refusé par le serveur, le document papier est proposé ; quinze jours juste, l'écran ne
    demande pas pourquoi c'est urgent ; accord retiré le lendemain de l'envoi, la convocation partie reste
    valable ; assemblée le dernier jour du mandat, rien ne s'affiche ; le lendemain de ce jour, la date de
    fin s'affiche.
  - `@security` : un comptable ne convoque pas ; Omar, qui ne tient pas la séance, n'y note aucune
    observation ; Nadia, copropriétaire, ouvre l'assemblée avant, puis après le PV transmis : la réponse ne
    contient ni l'observation, ni qu'il en existe une ; de même pour Paul au conseil, et pour Sofia en
    dépannage ; après le PV transmis, Bruno non plus ne la reçoit ; le PV, l'export et les journaux ne la
    contiennent pas ; une observation avec une balise s'affiche telle quelle ; aucune adresse d'un autre
    n'est visible ; la date de fin du mandat n'est montrée qu'à qui prépare la convocation, pas dans le
    document envoyé.

#### FR-022 : Constater les présences et le quorum
- **En tant que** secrétaire de séance, **je veux** noter présents et procurations,
  **afin de** savoir si l'assemblée peut délibérer.
- **Règles** : G5, G6, G8, G17, G18, G19. **Loi** : 3.87 §§ 1, 5, 7 et 10. **Brief** :
  capacité 4.
- **Critères** :
  - La séance s'ouvre avec un président copropriétaire et un secrétaire désigné. Si la personne qui préside
    n'est pas copropriétaire, elle s'ouvre après avertissement. (Décidé par délégation du PO)
  - Aux Tilleuls, Bruno, Nadia, Paul et Omar sont là : 4 sur 6 et 660 quotités. Le
    quorum est atteint.
  - Bruno, Lin et Nadia sont seuls : 540 quotités mais 3 sur 6. Il est manqué.
  - **Quorum manqué.** Le calcul ne change pas. La séance peut se tenir, après avertissement : « Le quorum
    manque. Ce que cette séance vote peut être contesté. » Le PV et chaque décision portent « sans quorum ».
    (PO, 2026-12-27) Ce que cette décision peut fonder comme titre, ou comme fin du mandat du syndic en
    place, se lit dans FR-004.
  - Au Parc, le promoteur est seul avec 800 quotités : il est atteint par trois quarts.
  - **Seconde séance.** KoproGo la propose dès que le quorum manque, et donne la première date possible,
    quinze jours après au moins. Elle délibère sans quorum. Plus proche, elle s'inscrit quand même, et le
    quorum y reste nécessaire. À la préparation, la première date possible se lit comme une information. Le
    seul avertissement vient avant l'envoi de la convocation (FR-021). (Décidé par délégation du PO)
  - Le résultat s'explique en une phrase, avec les nombres. L'assemblée garde le nom du
    président et du secrétaire.
  - Lin arrive à 20 h 20, après le vote de la toiture : son arrivée est notée, et Lin vote les
    points suivants. Le quorum ne change pas.
  - Une présence notée par erreur se corrige, et se corrige à nouveau, jusqu'au dépôt du PV signé. Le
    produit montre d'abord l'effet, sans rien inscrire : le quorum, et les votes qui prennent ou perdent la
    mention « sans quorum ». Bruno confirme ensuite. L'écran demande un motif ; sans réponse, « motif non
    donné ». (Décidé par délégation du PO)
  - Aucun vote ne tombe. Les bulletins notés sont gardés, avec ou sans quorum, jusqu'à leur fin (FR-023).
    Les résultats restent. Si une seconde correction ramène le quorum, la mention disparaît, et la trace la
    garde. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Avertissement** à l'ouverture, ou à la correction de la présence, seulement si : le quorum manque, se
    perd ou revient ; un lot suspendu ou une indivision le change ; une personne porte plus de trois
    procurations, au-delà de 10 % des voix ; la personne qui préside n'est pas copropriétaire. (Décidé par
    délégation du PO)
  - Une heure d'arrivée ou de départ se corrige de même. Chaque vote se recalcule avec les personnes
    présentes à ce moment. (Décidé par délégation du PO)
  - Une présence, une heure ou un vote corrigé garde l'ancienne valeur, le motif, le jour et l'auteur. Bruno
    les relit jusqu'au PV transmis. (Décidé par délégation du PO) Ces valeurs font partie de la trace de
    séance, et s'effacent avec les bulletins (FR-023). (Décidé par le PO le 2026-12-28)
  - La personne qui tient la séance dépose les procurations. Le nom du mandataire suffit.
  - **Plus de trois procurations.** Permis sans avertissement si les voix du mandataire et de ses mandants
    ne dépassent pas ensemble 10 % du total. (Loi, 3.87 § 7) Aux Bornes, L6 porte L2 et L7 à L11 : 49 + 1 +
    50 = 100 voix sur 1 000, permis. Avec 101, la quatrième s'inscrit après avertissement, et ses voix
    comptent. (Décidé par délégation du PO, à confirmer par un juriste)
  - **Procuration donnée au syndic.** Elle se note, et ses voix ne comptent pas (FR-023). (Décidé par
    délégation du PO)
  - Une procuration encore valable qui nomme une fiche effacée ne sert plus : personne ne vote par elle, et
    le mandant en donne une autre (FR-045). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : les trois cas ci-dessus ; présence corrigée : l'effet est montré, puis confirmé ; Bruno, Lin
    et Nadia seuls, 540 quotités et trois têtes : séance tenue après avertissement, le PV et chaque décision
    portent « sans quorum » ; correction qui fait perdre le quorum : inscrite après avertissement, les votes
    gardent leur résultat et prennent la mention ; Omar porte Nadia, Paul, Lin, puis Ève et Marc : la
    quatrième procuration s'inscrit après avertissement.
  - `@negative` : Nadia, qui ne tient pas la séance, corrige une présence, refusé (cas 1) ; présence
    corrigée après le dépôt du PV signé, refusée et rien ne change (cas 2) ; même lot noté présent deux
    fois, refusé (cas 4) ; résultat du quorum envoyé par l'écran, refusé : KoproGo seul le calcule (cas 4).
  - `@edge` : exactement la moitié des têtes, le quorum est manqué ; aux Bornes, exactement 750 quotités
    avec quatre têtes sur onze, manqué, car il en faut plus des trois quarts ; L4, L5, L7 à L10, six têtes
    et 500 quotités, atteint ; L1, L2, L4, L6, L7 à L9, sept têtes et 499 quotités, manqué ; L6 porte L2 et
    L7 à L11, 100 voix, aucun avertissement ; la même séance, L1 ayant 198 quotités et L2 en ayant 2, 101
    voix : l'avertissement ; trois procurations au-delà de 10 %, aucun avertissement ; procuration donnée à
    Bruno, syndic : notée, ses voix ne comptent ni au vote, ni pour changer un résultat ; présidente non
    copropriétaire, séance ouverte après avertissement ; seconde séance le quinzième jour, sans
    avertissement et sans quorum exigé ; le quatorzième, elle se prépare sans avertissement, avec la
    première date possible, sa convocation part après avertissement, et le quorum y est nécessaire ; une
    procuration vaut aussi pour la seconde séance ; une procuration notariée durable vaut pour l'assemblée
    suivante ; si la personne qu'elle nomme a été effacée entre-temps, elle ne compte ni au quorum, ni au
    vote, et le mandant en donne une autre ; départ après l'ouverture, le quorum reste acquis ; correction
    sans motif, « motif non donné », une ligne sous le champ ; effet montré, puis abandonné, rien ne
    change ; seconde correction qui ramène le quorum, la mention « sans quorum » disparaît, et la trace la
    garde ; départ de Lin avancé avant un vote, son bulletin n'y compte plus ; PV transmis le 2 avril 2027 :
    le 13 août 2027, l'heure d'avant, le motif et l'auteur de cette correction sont effacés, et le résultat
    du vote est le même ; lot suspendu qui ne change pas le quorum, aucun avertissement, qui le change,
    l'avertissement ; correction qui ne change pas le quorum, aucun avertissement.
  - `@security` : une présence ne change plus après l'ouverture sans mouvement tracé, ni après le PV signé ;
    la trace de l'avertissement ne se modifie ni ne se supprime.

#### FR-023 : Voter
- **En tant que** copropriétaire, **je veux** que mon vote compte pour ma quote-part,
  **afin que** la décision soit juste.
- **Règles** : G7, G7 bis, G9, G10, G11, G14, G16, G17, C15. **Loi** : 3.87 §§ 6 à 9, 3.88. **Brief** :
  capacité 4.
- **Critères** :
  - Toiture, aux Tilleuls : Bruno, Nadia et Paul pour, 510 voix. Omar contre, 150. Deux
    tiers des 660 voix font 440 : adopté.
  - Une abstention n'entre pas dans le calcul.
  - Au Parc, le promoteur a 800 voix et les autres présents 120 : il vote pour 120.
  - L'ascenseur ne concerne pas les garages : seuls les lots concernés votent.
  - Changer les quotités demande les 1 000 voix des Tilleuls, pas seulement celles des présents. Si une
    autre décision l'exige, sa majorité suffit (FR-020).
  - Après les lignes, Bruno peut « Mettre les lignes encore vides à : Pour, Contre, S'abstient ». Les trois
    choix ont le même poids, et aucun n'est coché d'avance. Une ligne déjà notée ne change pas. Une personne
    qui ne vote pas reste vide. « Blanc ou nul » n'est pas parmi eux : il se note ligne par ligne. (Décidé
    par délégation du PO)
  - Un bulletin blanc ou nul n'est pas une abstention. (Loi, 3.87 § 8) Il se note à part, « Blanc ou nul »,
    à côté de « Pour », « Contre » et « S'abstient ». Comme une abstention, il n'entre pas dans le calcul.
    Le PV ne nomme personne pour lui (FR-024). (Décidé par délégation du PO)
  - **Vote sans droit.** Le bulletin d'un prestataire sur sa propre mission, d'un lot suspendu ou d'une
    procuration donnée au syndic se note, et ses voix ne comptent pas. KoproGo montre les deux résultats,
    avec et sans ces voix. (PO, 2026-12-27) Le résultat avec ces voix se montre à la seule personne qui
    tient la séance, jusqu'au PV transmis. Ensuite, à personne, même en dépannage. Les autres lisent le
    résultat calculé, qui seul compte, et ce que dit le PV. Le PV nomme ces votes à part, sans dire « pour »
    (FR-024). (Décidé par délégation du PO, à confirmer par un juriste)
    - Exemple, aux Tilleuls : le contrat de Nadia, à la majorité absolue. Bruno, 190, et Nadia, 160, votent
      pour. Paul, 160, et Omar, 150, votent contre. Avec Nadia, 350 contre 310. Sans elle, 190 contre 310 :
      refusé.
  - **Unanimité avant trente jours.** Une absence a fait manquer l'unanimité : une nouvelle assemblée,
    trente jours après au moins, décide à l'unanimité des présents et représentés. (Loi, 3.88 § 4) Plus
    proche, elle s'inscrit quand même, et l'unanimité s'y compte encore sur tous. À la préparation, la
    première date possible se lit comme une information. L'avertissement vient avant l'envoi de la
    convocation (FR-021). Aux Tilleuls, tous sauf Lin font 810 voix : refusé avant trente jours, adopté
    ensuite. (Décidé par délégation du PO)
  - **Avertissement** au moment d'inscrire un résultat, seulement si ce résultat en dépend : des voix sans
    droit ; une procuration en trop ; le plafonnement, à l'unanimité ou avec une seule personne présente ;
    deux tiers exactement ; une unanimité avant trente jours, si la personne n'en a pas déjà été avertie à
    l'envoi de la convocation. (Décidé par délégation du PO)
    - **Qui lit sa trace.** Pour des voix sans droit, une procuration en trop ou le plafonnement dans ces
      deux situations : la seule personne qui tient la séance, jusqu'au PV transmis. Ensuite, personne, même
      en dépannage. Rien ne dit aux autres qu'elle existe. (Décidé par délégation du PO, à confirmer par un
      juriste) Ses phrases ne nomment personne : elle suit l'acte, et ne s'efface pas avec les bulletins.
      (Décidé par délégation du PO)
    - « Deux tiers exactement » et « unanimité avant trente jours » se lisent avec l'acte, par qui le lit
      déjà. Si un avertissement regroupe les deux sortes, les autres ne lisent que ces phrases-ci. (Décidé
      par délégation du PO)
  - Un vote envoyé deux fois, après une coupure par exemple, ne compte qu'une fois. (Décidé par délégation
    du PO)
  - **Fin des bulletins et de la trace de séance.** La trace de séance est ce qui nomme quelqu'un sans être
    au PV : heures d'arrivée et de départ, valeur d'avant une correction, motif, auteur. Les deux s'effacent
    cinq mois après l'assemblée. Si le PV est transmis plus tard, ils s'effacent à sa transmission. Sans PV
    transmis, ils s'effacent au plus tard douze mois après l'assemblée. Si le jour manque dans le mois
    d'arrivée, c'est le dernier jour de ce mois. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **La trace des corrections s'efface en même temps que les votes.** (Décidé par le PO le 2026-12-28)
      Elle reste jusque-là, et pas au-delà. Les durées sont à confirmer par l'ASBL avant toute donnée réelle
      (question 61).
    - Une décision s'attaque pendant quatre mois. (Loi, 3.92 § 3) Le mois de plus et les douze mois sont des
      choix, sans source. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - Exemples, assemblée du 12 mars 2027. PV transmis le 2 avril 2027 : gardés jusqu'au 12 août 2027
      compris, effacés le 13. PV transmis le 8 octobre 2027 : effacés ce jour-là. PV jamais transmis :
      gardés jusqu'au 12 mars 2028 compris, effacés le 13.
    - **Litige.** Un litige inscrit avant l'effacement, et qui attaque une décision de cette assemblée
      (FR-027), les retient jusqu'à sa fin, recours compris, même au-delà des douze mois. Un litige contre
      une autre assemblée, ou inscrit après, est sans effet : rien ne revient. (Décidé par délégation du PO,
      à confirmer par l'ASBL)
      - **Fin du litige.** Ils restent encore un mois après l'inscription du jugement, quelle que soit sa
        réponse (FR-027), ou de la fin sans jugement. Un recours inscrit pendant ce mois, qui cite ce litige
        ou la même décision, les retient à son tour. Le terme ordinaire vaut s'il est plus tard. Ce mois est
        un choix, sans source. (Décidé par délégation du PO, à confirmer par l'ASBL)
      - **Jugement qui attend un accord** (FR-027) : il compte comme inscrit le jour de cet accord. D'ici
        là, le litige est en cours et retient les votes et la trace. (Décidé par délégation du PO, à
        confirmer par l'ASBL)
      - **Litige corrigé.** Le second prend la place du premier, à la date du premier. S'il est encore en
        cours et vise cette assemblée pour la première fois, il compte à sa propre date. (Décidé par
        délégation du PO, à confirmer par l'ASBL)
      - **Litige corrigé qui ne vise plus cette assemblée.** Encore en cours, il compte, pour elle, comme
        fini le jour du remplacement : les votes et la trace restent un mois après ce jour, ou jusqu'au
        terme ordinaire s'il est plus tard. Un nouveau remplacement qui vise de nouveau l'assemblée pendant
        ce mois les retient encore. Remplacer un litige n'efface donc jamais rien sur-le-champ. (Décidé par
        délégation du PO, à confirmer par l'ASBL)
        - Exemple, PV transmis le 2 avril 2027. Litige inscrit le 1er août, remplacé le 1er septembre par un
          litige qui ne vise plus l'assemblée : gardés jusqu'au 1er octobre 2027 compris, effacés le 2.
          Remplacé de nouveau le 20 septembre par un litige qui la vise : ils restent. Le 2 octobre : trop
          tard, rien ne revient.
      - **Litige déjà fini, puis corrigé.** Pour une assemblée que le premier visait, il garde la date
        d'inscription de sa fin, que le second la vise encore ou non. Le mois déjà ouvert court jusqu'au
        bout, et ne repart pas. Pour une assemblée que le second vise pour la première fois, il ne retient
        rien lui-même : le terme ordinaire vaut, sauf si un recours en cours le cite, ci-dessous. (Décidé
        par délégation du PO, à confirmer par l'ASBL)
        - Exemple : fin inscrite le 10 janvier 2028, litige remplacé le 20 : gardés jusqu'au 10 février
          compris, effacés le 11.
      - **Fin ou jugement corrigé** par un second, sur le même litige : le mois part de la première
        inscription. Une correction ne prolonge jamais la garde. (Décidé par délégation du PO, à confirmer
        par l'ASBL)
        - **Fin annulée** : le litige est de nouveau en cours, et retient les votes s'ils existent encore.
          (Décidé par délégation du PO, à confirmer par l'ASBL)
        - **Nouvelle fin après une fin annulée** : le mois part de la nouvelle. Ce n'est pas une correction.
          (Décidé par délégation du PO, à confirmer par l'ASBL)
        - **Jugement corrigé qui citait le mauvais litige** (FR-027) : le litige cité à tort est de nouveau
          en cours. Il retient les votes, comme après une fin annulée, s'ils existent encore. Pour le bon
          litige, le mois part de l'inscription du second jugement. (Décidé par délégation du PO, à
          confirmer par l'ASBL)
        - **Jugement déposé après une fin sans jugement** (FR-027) : c'est un acte nouveau, pas une
          correction. Le mois part de l'inscription du jugement, si les votes existent encore ce jour-là.
          (Décidé par délégation du PO, à confirmer par l'ASBL)
      - **Recours qui cite seulement un litige**, quand ce litige est corrigé : il suit le litige cité, en
        cours ou fini. Si le second ne vise plus l'assemblée, le recours encore en cours compte, pour elle,
        comme fini le jour du remplacement. Si le second la vise pour la première fois, le recours en cours
        la retient, à la date du remplacement, si les votes existent encore ce jour-là. Un recours qui cite
        aussi la décision retient par lui-même. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Qui lit d'ici là** : personne de plus. La personne qui tient la séance, jusqu'au PV transmis.
      Ensuite, chacun son seul vote (FR-024). (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Ce qui reste** : le PV et le résultat de chaque vote. Sans bulletins, une erreur de séance ne se
      corrige plus. Les effacer ne change aucun acte validé et ne rompt aucune preuve (FR-041). Effacés, ils
      ne reviennent pas, ni dans une lecture à une date passée (FR-044). (Décidé par délégation du PO, à
      confirmer par l'ASBL)
- **Tests** :
  - `@happy` : une décision par majorité, absolue, deux tiers, quatre cinquièmes, unanimité ; Omar noté
    contre, puis les lignes vides mises à « Pour » : Omar reste contre ; bulletin de Lin noté « Blanc ou
    nul », il se relit ainsi ; aux Bornes, 440 voix sur 660, résultat inscrit après avertissement ; contrat
    de Nadia, 350 contre 310 avec elle et 190 contre 310 sans elle : résultat « refusé » inscrit après
    avertissement, et Bruno, qui tient la séance, lit les deux lignes ; assemblée du 12 mars 2027, PV
    transmis le 2 avril : Nadia relit son vote le 12 août 2027, plus le 13, et le résultat, 510 voix contre
    150 pour la toiture, reste ; PV transmis le 8 octobre 2027 : les bulletins sont là la veille, effacés ce
    jour-là ; vote d'Omar corrigé pendant la séance du 12 mars 2027, PV transmis le 2 avril : la valeur
    d'avant, le motif et l'auteur sont gardés jusqu'au 12 août compris, et effacés le 13, le même jour que
    les votes.
  - `@negative` : vote sur un point d'information, refusé et rien n'est noté (cas 4) ; vote sur un point qui
    n'est pas à l'ordre du jour, refusé ; vote noté pour une personne sans titre dans l'ACP, refusé (cas
    1) ; résultat envoyé par l'écran à la place du calcul, refusé (cas 4) ; PV jamais transmis, vote corrigé
    le 13 mars 2028, bulletins effacés : refusé (cas 4), et le résultat ne change pas ; trace d'une
    correction demandée par Nadia, qui ne tient pas la séance : refusé (cas 3).
  - `@edge` : aux Bornes, égalité à 241, refusée ; 440 contre 220, adopté ; 439 contre 221, refusé ; 439
    contre 220, refusé, car il en faut 440 ; 800 contre 200, adopté aux quatre cinquièmes, 790 contre 200,
    refusé, car il faut 792 ; aucune voix émise, refusé ; unanimité manquée par l'absence de Lin, 810 voix
    pour à la séance suivante : le trentième jour, adopté sans avertissement ; le vingt-neuvième, la séance
    se prépare sans avertissement, avec la première date possible, Bruno envoie la convocation après
    avertissement, puis le résultat, refusé, s'inscrit sans second avertissement ; vote de C2, suspendu,
    noté : ses 150 voix ne comptent pas, et aucun avertissement si le résultat reste le même ; Omar porte
    810 voix face aux 190 de Bruno : il vote pour 190, avec ou sans la quatrième procuration ; départ d'Omar
    entre deux votes, le second se calcule sans son vote ; promoteur seul présent, zéro voix, rien n'est
    adopté ; ligne laissée vide, la personne n'a pas voté et n'entre dans aucun compte ; même envoi rejoué,
    un seul vote ; Omar « Blanc ou nul » au lieu de « S'abstient », le résultat est le même ; 510 voix sur
    660, aucun avertissement ; promoteur seul présent au Parc, l'avertissement s'affiche ; contrat de
    Nadia : la personne qui tient la séance relit le résultat avec ces voix et la trace de l'avertissement
    juste avant le PV transmis, et ne les reçoit plus juste après ; aux Bornes, L3 et L1 pour, 440, L4
    contre, 220, et L5, suspendu, contre, 240 : 440 sur 660, adopté, 440 sur 900 avec ces voix, refusé ; un
    seul avertissement regroupe « voix sans droit » et « deux tiers exactement », et les autres ne lisent
    que la seconde phrase ; PV jamais transmis : bulletins et trace lus par la personne qui tient la séance
    le 12 mars 2028, effacés le 13 ; assemblée du 30 septembre 2027, PV transmis en octobre : gardés
    jusqu'au 29 février 2028 compris, effacés le 1er mars ; assemblée du 12 mars 2027, PV transmis le 2
    avril, dans tous les cas qui suivent ; litige contre la toiture inscrit le 12 août 2027 : ils restent ;
    inscrit le 13 : effacés, et rien ne revient ; litige inscrit le 1er août contre une décision d'une autre
    assemblée, ou sans décision citée : effacés le 13 ; litige du 1er août, jugement inscrit le 10 janvier
    2028 : gardés jusqu'au 10 février compris, effacés le 11 ; de même s'il dit « Ce jugement ne change rien
    à la demande de départ » ; recours inscrit le 10 février, qui cite ce litige, ou la seule décision sur
    la toiture : ils restent jusqu'à sa fin, plus un mois ; inscrit le 11 : sans effet ; désistement inscrit
    le 1er juillet 2027 : le terme ordinaire vaut, effacés le 13 août ; litige du 1er août corrigé le 1er
    septembre, et le second attaque encore la toiture : ils restent ; il ne vise plus cette assemblée : rien
    n'est effacé ce jour-là, gardés jusqu'au 1er octobre compris, effacés le 2 ; remplacé de nouveau le 20
    septembre par un litige qui la vise : ils restent ; le 2 octobre : rien ne revient ; litige du 1er juin
    contre la toiture, remplacé le 1er juillet par un litige qui ne vise plus l'assemblée : le terme
    ordinaire vaut, effacés le 13 août ; fin inscrite le 10 janvier 2028, litige remplacé le 20, que le
    second vise encore l'assemblée ou non : gardés jusqu'au 10 février compris, effacés le 11 ; litige du
    1er août, en cours, qui ne visait pas l'assemblée, remplacé le 10 août par un litige qui la vise : ils
    restent ; remplacé le 1er septembre : rien ne revient ; litige fini le 1er juillet 2027, qui ne la
    visait pas, remplacé le 20 juillet par un litige qui la vise : effacés le 13 août ; fin sans jugement
    inscrite le 10 janvier 2028, sur un litige contre la toiture, corrigée le 20 : gardés jusqu'au 10
    février compris ; annulée le 20 : ils restent, puis nouvelle fin le 1er février : gardés jusqu'au 1er
    mars compris ; jugement du 10 janvier corrigé le 20, car il visait un autre litige, en cours, contre une
    autre assemblée : les votes du 12 mars sont de nouveau retenus, et ceux de l'autre assemblée gardés
    jusqu'au 20 février compris ; après la fin sans jugement du 10 janvier, jugement déposé le 5 février :
    gardés jusqu'au 5 mars compris ; déposé le 11 février : rien ne revient ; ce litige fini le 10 janvier,
    recours du 1er février qui ne cite que lui, litige remplacé le 20 février sans viser l'assemblée :
    gardés jusqu'au 20 mars compris ; ce recours cite aussi la décision : ils restent ; litige contre une
    autre assemblée, avec un recours en cours qui ne cite que lui, remplacé le 1er août 2027 par un litige
    qui vise celle-ci : ils restent ; PV jamais transmis, litige contre la toiture inscrit le 12 mars 2028 :
    ils restent au-delà des douze mois ; litige contre la toiture inscrit le 1er août 2027, jugement inscrit
    par Bruno, syndic partie adverse, le 10 janvier 2028 et confirmé par Rosa le 24 : gardés jusqu'au 24
    février compris, effacés le 25 ; pas encore confirmé le 11 février : ils restent.
  - `@security` : les voix de Bruno ne comptent jamais sur son contrat de syndic, même après avertissement ;
    un même lot ne vote pas deux fois ; un avertissement ne change jamais un calcul ; sa trace ne se modifie
    ni ne se supprime ; bulletin sans droit de Nadia, « pour » : aucune réponse faite à un autre
    copropriétaire ne porte le sens de son bulletin ; Omar, copropriétaire, et Sofia en dépannage, avant
    comme après le PV transmis, ne reçoivent ni le résultat avec les voix sans droit, ni la trace d'un
    avertissement pour voix sans droit, procuration en trop ou plafonnement, ni un signe qu'ils existent ;
    bulletins retenus par un litige : Nadia ne lit que son vote, et ni Bruno, ni Sofia en dépannage n'en
    lisent un autre ; bulletins effacés : personne ne les lit plus, ni en séance, ni à une date passée, ni
    la personne qui les a donnés, la preuve reste intacte, et la trace d'un avertissement reste avec son
    acte ; trace des corrections effacée : ni l'ancienne valeur, ni le motif, ni l'auteur ne se lisent plus,
    pour personne, même à une date passée, et la preuve reste intacte.

#### FR-024 : Rédiger et transmettre le PV
- **En tant que** syndic, **je veux** un PV tiré des votes, **afin qu'**il soit exact.
- **Règles** : G9, G11, G12, G13, G17, A1, A3. **Loi** : 3.87 §§ 10 et 12. **Brief** : capacités 3 et 4.
- **Critères** :
  - Le PV reprend présences, quorum, la mention « sans quorum », majorités et noms des opposants et des
    abstenus. (Loi, 3.87 § 10) Il ne nomme personne pour un bulletin blanc ou nul (FR-023). (Décidé par
    délégation du PO)
  - **Vote sans droit.** Le PV dit le nom ou le lot, les voix écartées et la règle. Il ne dit jamais le sens
    du vote s'il est « pour ». Un vote contre ou une abstention se nomme comme les autres. (Décidé par
    délégation du PO, à confirmer par un juriste)
    - Ni le PV, ni sa lecture dans KoproGo ne portent le résultat avec ces voix, ni l'avertissement montré
      pour elles (FR-023). (Décidé par délégation du PO, à confirmer par un juriste)
    - Exemple, aux Tilleuls : Nadia vote « pour » sur son propre contrat. Le PV dit « Nadia, 160 voix
      écartées : un prestataire ne vote pas sur sa propre mission », et rien de plus.
  - **Le président a proclamé autre chose que le calcul.** Bruno le note en rédigeant le PV, après
    avertissement, qui montre l'écart. Le calcul ne change jamais. Le PV porte les deux avant d'être signé :
    le calcul, et « adopté selon le PV » ou « refusé selon le PV ». (PO, 2026-12-27, pour les deux ; le
    moment est décidé par délégation du PO) Cet écart est celui du calcul et du PV, jamais celui du résultat
    avec les voix sans droit. (Décidé par délégation du PO)
    - Une fois le PV signé déposé, budgets, travaux, contrats et appels suivent le PV, et gardent la
      mention. Avant ce dépôt, ils suivent le calcul. Le délai de quatre mois pour l'attaquer se lit à côté
      de l'écart (FR-026). (Décidé par délégation du PO, à confirmer par un juriste)
    - Ce que cette décision peut fonder comme titre, ou comme fin du mandat du syndic en place, se lit dans
      FR-004.
    - Exemple, aux Bornes : 10 000,00 € de travaux, 439 voix pour et 221 contre. Il en faut 440. Le calcul
      dit « refusé », le président proclame « adopté ». Le PV signé porte les deux. Déposé, l'appel peut
      partir, dont 100,00 € pour L11.
  - Il est imprimé, signé, puis déposé signé. Les décisions entrent au registre et
    partent à tous sous trente jours.
  - **Personne effacée depuis le vote** (FR-045) : la signature passe, le PV et ses décisions restent
    valables. Seul le titre de cette personne n'est pas préparé, et la réponse le dit. Si c'est le syndic
    désigné, l'ACP reste dans l'état d'avant : sans syndic, ou avec le syndic en place. (Décidé par
    délégation du PO)
  - Une personne effacée entre la séance et la signature du PV peut encore être citée comme signataire.
    C'est un fait passé, et cela ne lui donne rien. (Décidé par délégation du PO)
  - Avant le PV transmis, Bruno, qui tient la séance, relit les votes notés pour corriger une erreur, tant
    que le PV signé n'est pas déposé. Ensuite, chaque vote ne montre à tous que ses totaux et les noms que
    dit le PV. (Décidé par délégation du PO)
  - **PV corrigé.** Une correction faite avant la signature périme le PV déjà rédigé : il se rédige de
    nouveau, puis se signe. Une signature sur l'ancien texte ne compte pas, et un PV signé sur l'ancien
    texte est refusé au dépôt (cas 4). (PO, 2026-12-27)
  - Une fois le PV signé déposé, aucune erreur de séance ne se corrige plus. (Décidé par délégation du PO)
  - Après le PV transmis, Nadia relit son propre vote à chaque point, et lui seul. (Décidé par délégation du
    PO, à confirmer par l'ASBL) Cette lecture finit quand les bulletins s'effacent (FR-023). Si le PV part
    après cinq mois sans litige, personne ne relit son vote dans KoproGo. (Décidé par délégation du PO, à
    confirmer par l'ASBL)
  - **PV pas transmis.** Un mois avant les douze mois, la personne qui tient la séance est prévenue, elle
    seule : « Le procès-verbal de l'assemblée du 12 mars 2027 n'est pas transmis. Les votes notés s'effacent
    le 13 mars 2028. Après, ce procès-verbal ne pourra plus se tirer des votes. » Ici, c'est le 12 février
    2028. L'annonce reste en tête jusqu'à la transmission du PV, un litige qui retient les votes, ou
    l'effacement. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - Si cette personne n'a plus de titre ce jour-là, c'est le syndic en fonction qui la reçoit, à défaut
      l'administratrice. L'annonce ne dit aucun vote et n'ouvre aucune lecture. Pour une séance convoquée
      sans syndic, elle n'ouvre au syndic que le dépôt du PV signé (FR-008). Rien n'est bloqué. Si un litige
      retient les votes, elle ne part pas. Inscrit après elle, ce litige la retire de la tête. Un litige de
      nouveau en cours (FR-023) la retire aussi. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Litige qui cesse de retenir les votes**, sans PV transmis : sa fin est inscrite, ou il est corrigé
      et ne vise plus l'assemblée, et aucun autre litige ne les retient. S'il reste ce jour-là un mois ou
      moins avant l'effacement, l'annonce part aussitôt, avec le nouveau jour. S'il reste plus d'un mois,
      elle part un mois avant, comme ci-dessus. Un recours qui cesse de les retenir avec le litige qu'il
      cite (FR-023) compte de même. (Décidé par délégation du PO, à confirmer par l'ASBL)
      - Exemples. Fin inscrite le 1er mars 2028 : gardés jusqu'au 1er avril compris, l'annonce part le 1er
        mars et dit le 2 avril. Fin inscrite le 1er mai 2028 : gardés jusqu'au 1er juin compris, l'annonce
        part le 1er mai et dit le 2 juin.
      - Un jugement déposé après une fin sans jugement change le jour de l'effacement (FR-023) : une annonce
        neuve remplace l'ancienne. (Décidé par délégation du PO, à confirmer par l'ASBL)
  - **Après l'effacement**, un PV ne se tire plus des votes : c'est refusé (cas 4). Le résultat de chaque
    vote et la preuve restent (FR-041). (Décidé par délégation du PO, à confirmer par l'ASBL)
- **Tests** :
  - `@happy` : votes relus, puis PV complet, signé et transmis ; Nadia relit son vote « pour » ; Omar contre
    et Lin « Blanc ou nul » : le PV nomme Omar, pas Lin ; contrat de Nadia, qui vote « pour » : le PV dit
    son nom, 160 voix écartées et la règle, sans le mot « pour » à côté de son nom ; vote d'Omar corrigé
    après la rédaction, le PV est rédigé de nouveau, signé, puis déposé ; aux Bornes, 439 contre 221
    proclamé « adopté » : noté après avertissement, le PV signé porte le calcul et « adopté selon le PV »,
    puis l'appel de 10 000,00 € part, dont 100,00 € pour L11 ; assemblée du 12 mars 2027 sans PV transmis :
    Bruno, qui a tenu la séance, est prévenu le 12 février 2028, avec le 13 mars 2028 dans le texte, puis
    transmet le PV : l'annonce quitte la tête.
  - `@negative` : validation sans la pièce signée, refusée ; aux Bornes, appel de travaux avant le dépôt du
    PV signé, alors que le calcul dit « refusé », refusé ; PV signé sur le texte d'avant la correction,
    refusé et rien n'est déposé ; vote corrigé après le dépôt du PV signé, refusé ; PV à tirer des votes le
    13 mars 2028, bulletins effacés : refusé (cas 4), aucun PV ne naît, et le résultat de la toiture se lit
    encore, 510 voix contre 150.
  - `@edge` : trentième jour, aucune alerte, trente et unième, le retard est signalé ; Nadia vote contre son
    propre contrat, ou s'abstient : le PV la nomme parmi les votes contre, ou les abstentions, et dit ses
    voix écartées ; lot C2 suspendu qui vote « pour » : le PV peut dire le lot au lieu du nom ;
    copropriétaire parti avant la fin, le PV se dépose sans sa signature ; Claire, élue syndic, est effacée
    avant la signature : le PV passe, la réponse dit que son titre n'est pas préparé, celui de Paul au
    conseil l'est, et Bruno reste syndic ; Nadia a signé en fin de séance, puis est effacée avant le dépôt :
    Bruno la cite comme signataire, le PV passe, et sa fiche reste effacée ; deux corrections de suite, seul
    le dernier texte rédigé se signe ; aucune correction, le premier texte se signe ; résultat proclamé égal
    au calcul, aucun avertissement ni mention ; « refusé selon le PV » alors que le calcul dit « adopté » :
    aucun appel ne part sur cette décision ; décision « adoptée selon le PV » le 12 mars 2027 : le délai
    pour l'attaquer se lit, jusqu'au 12 juillet 2027 ; PV transmis le 2 avril 2027 : Nadia relit son vote le
    12 août, plus le 13 ; transmis le 8 octobre, sans litige : Nadia ne le relit pas ; PV à tirer des votes
    le 12 mars 2028 : accepté ; PV pas transmis : aucune annonce le 11 février 2028, une le 12, aucune si le
    PV est transmis avant, ou si un litige retient les votes ; litige contre la toiture inscrit le 20
    février 2028, après l'annonce : elle quitte la tête ; sa fin inscrite le 1er mars : l'annonce part ce
    jour-là et dit le 2 avril ; jugement déposé le 20 mars, après cette fin sans jugement : une annonce
    neuve dit le 21 avril, et l'ancienne n'est plus en tête ; fin du 1er mars annulée le 10 : le litige est
    de nouveau en cours, et l'annonce quitte la tête ; fin inscrite le 1er mai : elle part ce jour-là et dit
    le 2 juin ; litige corrigé le 1er mars, qui ne vise plus l'assemblée : comme une fin du 1er mars ; un
    autre litige les retient encore : aucune annonce ; fin inscrite le 1er décembre 2027 : aucune annonce ce
    jour-là, une le 12 février 2028, qui dit le 13 mars ; Bruno n'a plus de titre ce jour-là : Claire,
    syndic en fonction, la reçoit ; sans syndic, Sofia.
  - `@security` : un PV validé ne se modifie pas, même par le syndic ; aucune signature ne passe d'un ancien
    texte au nouveau ; Nadia ne lit aucun vote nommé avant le PV transmis ; ni le PV, ni sa lecture par
    l'API ne disent qu'un vote sans droit était « pour », ni ne portent le résultat avec ces voix, ou un
    signe qu'il existe ; ensuite, personne ne lit qui d'autre a voté pour, ni le syndic, ni Sofia en
    dépannage ; annonce du PV pas transmis reçue par Claire, puis par Sofia : aucun vote n'y est, et aucun
    vote noté ne s'ouvre à elles ; Nadia et Paul ne la reçoivent pas.

#### FR-025 : Demander une assemblée
- **En tant que** copropriétaire, **je veux** demander une assemblée avec d'autres,
  **afin de** ne pas dépendre du syndic.
- **Règles** : B9, G3, G23. **Loi** : 3.87 § 2. **Brief** : capacité 4.
- **Critères** :
  - Nadia et Paul ont 320 quotités, plus d'un cinquième : la requête oblige Bruno à convoquer.
  - **Sous un cinquième.** La requête est transmise à Bruno après avertissement, marquée « sous le seuil ».
    Bruno n'est pas obligé d'y répondre, et aucun signataire ne peut convoquer à sa place (cas 1). (Décidé
    par délégation du PO)
  - Nadia dépose elle-même la requête signée, avec la date où le syndic a reçu le recommandé. Le délai de
    trente jours part de cette date. (3.87 § 2) Bruno le voit comme une échéance. Les signataires voient le
    jour où l'un d'eux pourra convoquer. (Décidé par délégation du PO)
  - Trente jours passent sans convocation : Nadia convoque, sur les points de la requête. Un autre point
    s'ajoute après avertissement : la décision prise dessus peut être contestée. (Décidé par délégation du
    PO)
  - Pour nommer les cosignataires, Nadia demande d'abord la liste des participants (FR-015). Aucune autre
    recherche de personnes ne lui est ouverte. La liste déjà reçue sert pour toute cette requête. (Décidé
    par délégation du PO)
  - Un nom inconnu et un nom étranger à l'ACP reçoivent le même refus, sans dire lequel des deux. (Décidé
    par délégation du PO)
- **Tests** :
  - `@happy` : requête signée déposée par Nadia, puis convocation par le syndic ; Paul nommé par Nadia
    depuis la liste des participants ; Nadia seule, 160 quotités sur les 200 demandées : requête transmise
    après avertissement, « sous le seuil » ; Nadia convoque après trente jours et ajoute un point hors de la
    requête, après avertissement.
  - `@negative` : requête à 160 quotités, trente et un jours passés : Nadia convoque, refusé et rien ne part
    (cas 1) ; requête sans sa pièce signée ; cosignataire inconnu, refusé et la requête n'est pas déposée.
  - `@edge` : aux Bornes, exactement 200, la requête part sans avertissement, à 199, après avertissement,
    « sous le seuil » ; trentième jour, Nadia ne convoque pas encore, trente et unième, Nadia convoque ;
    requête reçue par Bruno le 1er avril et déposée le 5 : l'échéance se compte depuis le 1er ; liste déjà
    reçue, elle n'est pas redemandée.
  - `@security` : un copropriétaire qui n'a pas signé ne dépose pas la requête et ne convoque pas ; la
    requête déposée ne se modifie pas ; la requête nomme Claire comme syndic avec son adresse et son
    courriel : Paul et Bruno relisent la requête sans eux ; même refus pour un nom inconnu et pour une
    personne d'une autre ACP ; qui n'a pas demandé la liste ne cherche aucune personne ; Lin, qui n'a pas
    signé, ne voit pas le jour où convoquer.

#### FR-026 : Suivre une décision contestée
- **En tant que** copropriétaire, **je veux** connaître le délai de recours, **afin
  d'**agir à temps.
- **Règles** : G15, A2, A7, C15. **Loi** : 3.92 §§ 3 et 8. **Brief** : capacités 3 et 4.
- **Critères** :
  - Chaque décision affiche la fin du délai de quatre mois.
  - Un jugement qui annule s'inscrit avec sa pièce, par le syndic ou par l'administratrice. La décision
    visée est désignée par la date de l'assemblée et son rang au PV. Elle reste lisible, marquée annulée.
    Une décision annulée ou réformée par un jugement est annoncée à tous les copropriétaires, avec la
    décision et le jour du jugement (FR-046). Si elle reprend ensuite son effet, par un jugement corrigé ou
    un recours (FR-027), c'est annoncé à tous de la même façon. (Décidé par délégation du PO)
  - **Inscrit par un syndic partie adverse** d'un litige qui attaque cette décision, le jugement attend
    l'accord d'un administrateur, qui le lit (FR-027). (Décidé par le PO le 2026-12-28) D'ici là, la
    décision reste en vigueur et rien ne s'annonce. Elle est annulée ou réformée, et annoncée, le jour de
    l'accord, avec le jour du jugement. Le délai des recours est celui de la loi : l'attente n'y change
    rien. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : jugement inscrit ; décision annulée, tous les copropriétaires sont prévenus ; décision
    réformée, de même ; jugement corrigé par un second, qui cite une autre décision : la décision citée à
    tort reprend son effet, et tous en sont prévenus ; jugement du 1er mars 2028 qui annule la toiture,
    inscrit le 10 par Bruno, partie adverse, confirmé le 24 par Rosa : la décision est annulée et annoncée
    le 24, avec le 1er mars comme jour du jugement.
  - `@negative` : jugement sans pièce, refusé et rien n'est annoncé ; ce jugement de Bruno, confirmé par
    Bruno, aussi administrateur : refusé (cas 5), et la toiture reste en vigueur.
  - `@edge` : assemblée du 31 octobre, le délai finit le 28 février, ou le 29 d'une année bissextile ;
    jugement qui rejette la demande, aucune annonce d'annulation ; jugement qui annule une décision et
    rejette le reste de la demande : la décision est annulée, et l'issue du litige est « fondée en
    partie » ; jugement de Bruno en attente depuis le 10 mars : le 23, la décision est en vigueur et aucune
    annulation n'est annoncée ; le même jugement inscrit par Sofia, qui n'est pas partie adverse : il vaut
    tout de suite, sans accord.
  - `@security` : une décision annulée ne permet plus aucun paiement nouveau ; l'administratrice inscrit un
    jugement sans lire les décisions ; l'annonce n'ouvre pas la pièce du jugement à qui ne peut pas la
    lire ; jugement en attente : ni l'effet dit sur la décision, ni la pièce ne se lisent, sauf par qui peut
    donner l'accord.

#### FR-027 : Suivre un litige
- **En tant que** copropriétaire, **je veux** savoir si l'ACP est en procès, **afin de**
  connaître le risque.
- **Règles** : A2, A3, A5, A7, C14, C15, C19, G17, S1, S5, T10. **Loi** : 3.92 §§ 1 et 9, 3.94 § 1, 4°.
  **Brief** : capacités 3 et 6.
- **Critères** :
  - Quand Bruno inscrit une action, avec son numéro de rôle, les copropriétaires sont prévenus. Sans pièce,
    elle s'inscrit après avertissement, « sans pièce », et ils sont prévenus aussi. Elle ne change la part
    de personne : seul un jugement le fait, avec sa pièce. (Décidé par délégation du PO) Une charge liée à
    un litige déjà jugé suit ce jugement. (Déduit du modèle, C14)
  - **Qui est dispensé des frais.** Nadia ne porte aucune part des honoraires et dépens dans deux cas, et
    eux seuls. (Loi, 3.92 § 9)
    - **Elle demande**, et sa demande contre l'ACP est totalement fondée.
    - **Elle se défend**, et la demande de l'ACP contre elle est totalement non fondée.
    - **Fondée en partie** : elle participe comme les autres, qu'elle demande ou se défende. (Loi, 3.92 § 9)
    - **Pour qui** : le copropriétaire que le litige cite, pour tous ses lots. (Déduit du modèle, C14) Une
      société citée est dispensée, pas la personne qui la représente. (Décidé par délégation du PO)
      - **Un seul cotitulaire cité, et dispensé** : tout le lot l'est, parce que KoproGo compte par lot. Cela
        vaut pour chaque lot de la personne citée, seule ou avec d'autres. L'autre cotitulaire, non cité,
        n'est pas partie adverse pour autant : ses droits de lecture ne changent pas, et les lots qu'il a
        sans elle paient leur part. (Décidé par délégation du PO, base de travail, à confirmer par un juriste
        avant tout usage réel : question 66)
      - **Aucun lot pour payer** : si la dispense ne laisse aucun lot pour porter une charge liée, elle ne
        s'applique pas à cette charge, et ses parts sont celles d'avant le jugement. C'est le cas quand la
        personne citée est titulaire, seule ou avec d'autres, de tous les lots de l'ACP, ou de tous ceux que
        vise la clé de la charge. Les autres charges liées suivent la règle ordinaire. Rien n'est refusé ni
        averti, aucun texte ne s'affiche, et aucune écriture corrective ne naît pour cette charge. (Décidé
        par délégation du PO, à confirmer par un juriste) Pour un lot vendu, cela se juge avec ceux qui
        portent la charge selon FR-043. (Décidé par délégation du PO, à confirmer par un juriste et par un
        comptable)
      - **Lot vendu** : la dispense suit la personne citée, pas le lot. Elle vaut pour ce que cette personne
        porterait selon FR-043. L'acheteur non cité paie sa part. Un lot acheté par la personne citée est
        dispensé pour ce qu'elle en porterait. Pour une charge partagée au jour près, les quotités du lot,
        ou sa part de clé, se partagent d'abord selon les jours de chacun. Celles de la personne dispensée
        ne comptent plus, et la charge se répartit entre toutes les autres, au plus grand reste. Sans
        dispense, le partage de FR-043 ne change pas. (Décidé par délégation du PO, à confirmer par un
        juriste et par un comptable)
        - **Un seul lot dans la clé, vendu pendant la période** : si l'acheteur, non cité, porte une partie
          de la charge, il reste une personne pour payer. La dispense s'applique donc, et il la porte seul.
          (Décidé par délégation du PO, à confirmer par un juriste et par un comptable) Ce cas est à montrer
          au juriste et au comptable avant tout usage réel : question 66.
    - **Partie adverse qui n'est pas copropriétaire**, un fournisseur par exemple : l'issue ne change la
      part de personne. (Déduit du modèle, C14)
    - **Demande en retour**, faite dans le même procès par la partie qui se défend : la 0.1.0 ne suit que la
      demande de départ. (Décidé par délégation du PO ; question 67, ouverte)
    - **La dispense se calcule** avec deux données du litige : qui a fait la demande de départ, et ce
      qu'elle devient. Elle ne se saisit pas, et aucune liste de personnes dispensées ne se lit : la part de
      chacun le montre déjà. (Décidé par délégation du PO)
  - Exemple, aux Tilleuls : 1 000,00 € d'honoraires et de dépens. Nadia attaque l'ACP et gagne entièrement,
    ou l'ACP l'attaque et perd entièrement. A2, le lot de Nadia, porte 0,00 €. Les 840 autres quotités
    portent tout : A1, B1 et B2 190,48 € chacun, C1 et C2 178,57 €, G1 et G2 35,71 €. Le total fait
    1 000,00 €. (Loi, 3.92 § 9)
  - L'inverse : l'ACP attaque Nadia et gagne, ou Nadia attaque et perd. A2 et A1 portent 160,00 € chacun.
    (Déduit du modèle, C14)
  - **Avant le jugement**, Nadia participe aux provisions pour ces frais comme les autres. (Loi, 3.92 § 9)
    La part d'une charge liée au litige, validée avant le jugement, se corrige ensuite : les comptes ouverts
    se recalculent, et un exercice clos reçoit une écriture corrective (FR-035). (Décidé par délégation du
    PO)
    - Exemple : Nadia attaque l'ACP. Les mêmes 1 000,00 € sont validés en 2027, avant le jugement. A2, A1,
      B1 et B2 portent 160,00 € chacun, C1 et C2 150,00 €, G1 et G2 30,00 €. Nadia gagne entièrement après
      la clôture de 2027. L'écriture rend 160,00 € à A2, et demande 30,48 € à A1, B1 et B2, 28,57 € à C1 et
      C2, 5,71 € à G1 et G2. Les lignes font zéro ensemble. Ces 1 000,00 € sont liés au litige.
  - **Charge d'un procès.** Seules les charges liées au litige suivent la règle ci-dessus. Il y a deux
    façons de les lier, avec le même effet. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Charge encodée après le litige** : elle le cite elle-même, à l'encodage (FR-032). Une fois validée,
      sa citation ne change plus. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Charge validée avant le litige, ou sans le citer** : le litige la cite, à son inscription ou à son
      remplacement. Elle peut être payée ou non, dans un exercice ouvert ou clos. Ni la charge, ni son
      montant, ni son paiement ne changent. (Décidé par délégation du PO, à confirmer par un comptable)
      - Exemple : en 2027, les 1 000,00 € sont validés, puis payés, et l'exercice est clos. En 2028, le
        litige de Nadia s'inscrit et cite cette charge : rien ne bouge. Puis Nadia gagne entièrement. Les
        lignes sont celles de l'exemple ci-dessus : 160,00 € d'un côté, 91,44 €, 57,14 € et 11,42 € de
        l'autre. Elles font zéro. La charge reste payée ; la trésorerie, le roulement et la réserve ne
        bougent pas.
    - **Ajouter ou retirer une charge ensuite** : le litige se remplace par un second, comme un litige mal
      cité. Le second reprend toutes les charges liées au premier, d'une façon ou de l'autre, sauf celles
      qu'on retire. Une charge retirée reste telle qu'elle a été validée, mais ne suit plus ce litige.
      (Décidé par délégation du PO, à confirmer par un comptable)
    - **Jugement déjà inscrit** quand un lien naît ou disparaît : les parts se corrigent à ce moment. Les
      comptes ouverts se recalculent, et un exercice clos reçoit une écriture corrective (FR-035). (Décidé
      par délégation du PO, à confirmer par un comptable)
    - **Un seul litige à la fois.** Une charge déjà liée à un litige ne se lie pas à un autre, sauf à un
      recours qui cite le premier. Un brouillon, une charge annulée, inconnue ou d'une autre ACP ne se cite
      pas non plus. Dans tous ces cas, le litige est refusé et rien ne change (cas 4). Le refus dit laquelle
      de ces raisons joue : charge inconnue, pas validée, ou déjà liée. Une charge d'une autre ACP reçoit la
      réponse d'une charge inconnue. (Décidé par délégation du PO)
    - **Note de crédit** : elle suit la charge qu'elle corrige, sans se citer à part (FR-032). (Déduit du
      modèle, C19)
    - Dans les deux sens, ce lien est caché à la partie adverse et au comptable externe. Rien ne leur dit
      combien de charges sont liées, ni qu'un lien a changé. La pièce de la charge, si elle est faite pour
      ce litige, est privée (FR-040). La partie adverse voit toujours le montant de la charge et sa propre
      part, comme tout copropriétaire. (Décidé par délégation du PO) Après un procès gagné, comme
      demanderesse ou en défense, cette part peut tomber à 0,00 €, et se lit telle quelle. (Loi, 3.92 § 9)
  - Sur chaque litige, l'écran dit à tous ses lecteurs, qu'il y ait ou non une telle correspondance : « La
    correspondance avec l'avocat n'est pas ouverte à la partie adverse. » (Décidé par délégation du PO)
  - **Qui a fait la demande de départ.** Chaque litige dit le rôle de l'ACP : elle demande, ou elle se
    défend. L'écran demande : « Qui a fait la demande de départ ? L'ACP, ou l'autre partie ». (Décidé par
    délégation du PO)
    - **Rôle repris en recours.** L'ACP qui se défendait, perd et fait appel garde le rôle de défenderesse.
      Un recours qui cite le litige d'avant en a toujours le rôle, même si ce litige est corrigé ensuite. Un
      autre rôle envoyé avec lui est refusé (cas 4). (Décidé par délégation du PO)
    - **Rôle inscrit par erreur** : il se corrige comme un litige mal cité, ci-dessous, et les parts
      suivent. (Décidé par délégation du PO)
  - **Jugement et issue.** Un jugement termine le litige qu'il cite. Qui l'inscrit dit ce que devient la
    demande de départ après ce jugement : fondée, fondée en partie ou non fondée. C'est l'issue du litige.
    Avec le rôle de l'ACP, elle donne les parts, comme dit ci-dessus. (Décidé par délégation du PO)
    - **Quatrième réponse** : « Ce jugement ne change rien à la demande de départ. » Elle sert à un pourvoi
      rejeté, à une décision cassée ou à un recours irrecevable. Le litige est terminé, mais ce n'est pas
      une issue : la précédente tient, s'il y en a une, et aucune part ne change. Qui inscrit le jugement
      n'a pas à connaître l'issue d'avant. (Décidé par délégation du PO)
      - **Ce qu'on lit** : le litige se lit toujours « terminé, sans issue », qu'il y ait ou non une issue
        d'avant. Cet état n'apprend donc rien, à lui seul, sur le litige d'avant. L'issue qui tient se lit sur
        le litige d'avant, qu'il cite, pour qui a un titre qui l'ouvre. Dans une suite de recours, c'est le
        dernier litige qui a une issue. (Décidé par délégation du PO)
      - **Avec une issue d'avant**, les parts la suivent. **Sans issue d'avant**, parce qu'il n'y a pas de
        recours, ou que le litige d'avant n'est pas cité ou n'a pas d'issue, personne n'est dispensé pour ses
        charges. (Décidé par délégation du PO)
      - **Elle vaut un jugement pour le reste.** Elle remplace une fin sans jugement. Elle se corrige par un
        second jugement, et une issue se corrige aussi par elle : les parts suivent alors l'issue qui tient.
        Les votes notés restent un mois après son inscription (FR-023). (Déduit du modèle, C15)
    - **La demande de départ, jamais l'appel.** Une ligne sous le champ le dit : « Répondez pour la demande
      de départ, celle du premier procès, et non pour l'appel. » KoproGo ne déduit rien des mots « appel
      fondé » ou « non fondé ». (Décidé par délégation du PO)
    - **Demande rejetée sans être examinée**, irrecevable par exemple : elle se dit « non fondée ». (Décidé
      par délégation du PO, à confirmer par un juriste)
    - **S'il annule ou réforme une décision**, il la cite et le dit à part (FR-026). KoproGo ne déduit pas
      l'issue de cette annulation, ni l'inverse. (Décidé par délégation du PO)
      - Exemple : Nadia demande d'annuler une décision et de lui verser une somme. Le juge annule la
        décision et rejette le reste : la demande est « fondée en partie », et non « non fondée ». A2 garde
        sa part. (Déduit du modèle, C15)
    - **S'il ne cite que la décision**, il ne termine aucun litige. Un second jugement, qui cite aussi le
      litige, le remplace. (Décidé par délégation du PO)
    - **Jugement corrigé.** Un jugement mal inscrit, ou qui cite le mauvais litige ou la mauvaise décision,
      se remplace par un second. Les deux restent visibles, seul le second a un effet. La décision citée à
      tort reprend le sien, et tous en sont prévenus. Le litige cité à tort est de nouveau en cours. Les
      parts déjà faites se corrigent comme ci-dessus. (Décidé par délégation du PO)
  - **Appel, opposition et cassation** : chacun s'inscrit comme un nouveau litige. Citer le litige d'avant
    est possible, jamais obligatoire. (Décidé par délégation du PO)
    - **Ce qui compte** : ce que devient la demande de départ à la fin, et non qui a fait le recours.
      (Déduit du modèle, C15)
    - S'il est cité, la dernière issue vaut pour toute la suite des recours, et les parts déjà faites se
      corrigent comme ci-dessus. Tant que le recours n'a pas d'issue, la précédente tient. Une fin sans
      jugement n'est pas une issue. (Décidé par délégation du PO, à confirmer par un juriste)
    - S'il n'est pas cité, chaque litige garde son issue, pour ses seules charges. (Déduit du modèle, C14)
    - **Cassation.** La Cour ne juge pas la demande. Pourvoi rejeté ou décision cassée, la réponse est la
      quatrième, et aucune part ne change. Après une cassation, le nouveau procès s'inscrit comme un litige
      de plus, qui cite celui-ci : son issue corrige alors les parts, une seule fois. (Décidé par délégation
      du PO, à confirmer par un juriste)
    - **Recours irrecevable** : la quatrième réponse aussi, et l'issue d'avant tient. (Décidé par délégation
      du PO, à confirmer par un juriste)
  - **Litige mal cité.** Un litige inscrit avec une erreur, sur la partie adverse ou le rôle de l'ACP, est
    remplacé par un second. Les deux restent visibles, dans les limites de cette exigence, et seul le second
    a un effet. La fin, les jugements et les pièces du premier se lisent avec lui, et l'issue de ces
    jugements vaut pour lui. Qui peut inscrire un litige peut le corriger, sauf le syndic qui en est partie
    adverse, ci-dessous. (Décidé par délégation du PO)
    - **Code récent.** Remplacer un litige est un geste sensible : il demande un code de moins de quinze
      minutes (FR-003), aussi quand on ajoute ou retire une charge. Inscrire un litige, sa fin ou un
      jugement ne demande rien de plus. (Décidé par délégation du PO)
    - **Effet sur les votes gardés.** Le second litige prend la place du premier, à la date du premier. S'il
      ne vise plus une assemblée, ses votes restent encore un mois, ou jusqu'au terme ordinaire s'il est
      plus tard : rien ne s'efface le jour du remplacement. Si le premier était déjà fini, la date de sa fin
      reste, et le mois ne repart pas. S'il vise une assemblée pour la première fois, il compte à sa propre
      date s'il est encore en cours ; déjà fini, il ne retient rien lui-même. Les autres cas, recours
      compris, sont en FR-023. (Décidé par délégation du PO, à confirmer par l'ASBL)
  - **Décision attaquée.** Un litige qui attaque une décision de l'assemblée la cite, ou les cite s'il y en
    a plusieurs. C'est facultatif : sans elle, une ligne sous le champ dit que les votes de cette assemblée
    ne seront pas retenus (FR-023). La citer n'annule rien : seul un jugement le fait (FR-026). (Déduit du
    modèle, G17)
  - **Dernier jour des votes gardés.** Il se lit sur le litige, par qui peut lire ce litige, partie adverse
    comprise, et personne de plus. Pour chaque assemblée visée, le litige dit « en cours » ou, après sa fin
    ou son remplacement, le dernier jour où il retient les votes (FR-023). S'il ne les retient pas, aucun
    jour ne s'affiche. Aucun vote n'est montré. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Ce litige seul.** Le jour ne dit jamais qu'un autre litige retient aussi les votes. La même phrase
      l'accompagne toujours : « Le terme ordinaire vaut s'il est plus tard. » (Décidé par délégation du PO,
      à confirmer par l'ASBL)
    - **Avant de corriger un litige en cours, ou d'inscrire sa fin**, jugement compris, une ligne à l'écran
      le dit : « Si ce litige prend fin ou ne vise plus une assemblée, il ne retient ses votes notés qu'un
      mois de plus. » C'est une information : ni refus, ni avertissement à confirmer, ni second accord, ni
      annonce. (Décidé par délégation du PO, à confirmer par l'ASBL)
  - **Qui est partie adverse** : la personne que le litige cite, et le représentant d'une société citée. Un
    cotitulaire ne l'est que s'il est cité. (Décidé par délégation du PO)
    - L'écran propose d'abord les participants connus de l'ACP. Un nom libre qui ressemble à l'un d'eux
      donne une ligne sous le champ, sans avertissement. (Décidé par délégation du PO)
  - **Syndic lui-même partie adverse**, cité ou représentant d'une société citée. Il inscrit le litige, car
    l'ACP doit en être informée sans délai, mais sans y citer de charge. Il ne remplace pas ce litige, n'y
    lie et n'en retire aucune charge, et une charge qu'il encode ne le cite pas (FR-032). (Décidé par
    délégation du PO)
    - **Refus** (cas 5), avant toute lecture des charges, avec la même phrase pour tous ces gestes : « Vous
      êtes partie adverse de ce litige. Un autre syndic en fonction peut faire ce geste. » (Décidé par
      délégation du PO)
    - **Qui fait ces gestes** : un autre syndic en fonction, provisoire adjoint compris, ou nommé par un
      juge, dans sa mission. (Décidé par délégation du PO)
    - **Litige corrigé.** Le refus vaut si le premier litige ou le second le cite. Pour informer l'ACP d'un
      procès qui le cite, il inscrit un nouveau litige, sans charge. Si un autre syndic corrige un litige et
      l'y cite, les liens déjà faits restent, et la règle vaut pour ses gestes suivants. (Décidé par
      délégation du PO)
    - **Ce qui ne change pas** : il peut inscrire un recours, sans y citer de charge, et la fin sans
      jugement, qui ne change la part de personne. Aucun accord n'est demandé. (Déduit du modèle, A7 et C15)
    - **Jugement qu'il inscrit : à deux.** Il n'a d'effet qu'après l'accord d'un administrateur, qui lit ce
      jugement avant de confirmer. (Décidé par le PO le 2026-12-28) Le reste est décidé par délégation du
      PO :
      - **Quand** : le jugement cite un litige dont il est partie adverse, ou une décision que ce litige
        attaque. Cela vaut pour les quatre réponses, pour un jugement corrigé, et sous tout titre qu'il
        utilise. Cela se juge à l'inscription.
      - **En attente** : rien ne change, ni part, ni écriture corrective, ni décision, ni fin du litige. Un
        jugement à corriger garde son effet. Les lecteurs du litige lisent : « Un jugement attend l'accord
        d'un administrateur. » Ni l'issue, ni la pièce. Au bout de deux jours, l'ACP est prévenue (FR-046).
      - **Qui donne l'accord** : un administrateur autre que lui. Jamais une partie adverse de ce litige, ni
        un cotitulaire d'un lot de la personne que le litige cite. La réponse est la même pour tous : « Un
        autre administrateur doit donner cet accord. » (cas 5) S'il n'y en a pas d'autre, il s'ajoute par la
        commande du serveur (FR-050).
      - **Ce qu'il lit** : la pièce de ce jugement, et ce qui est inscrit : numéro de rôle, jour, texte, qui
        a fait la demande de départ, issue, et, s'il y en a une, la décision visée et l'effet dit sur elle.
        L'écran dit que le jugement est inscrit par un syndic partie au procès. Rien d'autre du litige : ni
        autre pièce, ni autre jugement, ni charge, ni montant, ni part, ni correspondance.
      - **Jusqu'à quand** : de l'inscription à la première confirmation. Le droit se juge à chaque lecture.
        Chaque lecture laisse une trace, et rien ne s'ouvre si elle ne s'écrit pas (FR-004). C'est la seule
        pièce privée d'un litige qui s'ouvre ainsi.
      - **Lire est obligatoire** : sans lecture tracée de la pièce, l'accord est refusé (cas 5). Si le rôle,
        l'issue ou la pièce ont changé depuis sa lecture, rien ne se confirme et il relit.
      - **Pas d'accord** : rien ne change, et il ne corrige rien lui-même. Le syndic inscrit de nouveau, et
        cette inscription remplace celle qui attend. Pour un rôle de l'ACP mal inscrit, un autre syndic en
        fonction remplace d'abord le litige.
      - **Inscrit par une autre personne** qui n'est pas partie adverse (FR-026) : aucun accord. Un jugement
        en attente ne l'empêche pas. S'il porte sur le même litige ou la même décision, il n'y a plus rien à
        confirmer.
      - **Jour qui compte** : pour toute autre règle, le jugement est inscrit le jour de l'accord. Les parts
        se corrigent ce jour-là, et un exercice clos entre-temps reçoit une écriture corrective (FR-035).
      - **Fin sans jugement pendant l'attente** : elle vaut tout de suite. L'accord donné ensuite, le
        jugement la remplace, et les deux restent visibles.
      - **Il perd son titre pendant l'attente** : le jugement attend toujours, et l'accord reste possible.
      - Exemple : Bruno, syndic, a 190 quotités et demande contre l'ACP. En 2027, Claire, syndic provisoire,
        lie 1 000,00 € de frais au litige : Bruno en porte 190,00 €. Le 10 mars 2028, il inscrit le
        jugement, « fondée ». L'exercice 2027 se clôt le 15. Rosa lit le jugement et confirme le 24. Ce
        jour-là, une écriture corrective ramène Bruno à 0,00 €, et les autres se partagent ses 190,00 €.
        Avant le 24, rien n'a changé.
    - **Limite de la 0.1.0.** S'il est le seul syndic en fonction, personne ne lie de charge à ce litige.
      L'assemblée peut lui adjoindre un syndic provisoire. Un syndic suivant peut aussi le faire plus tard :
      les parts se corrigent alors. Sans syndic, personne n'inscrit de litige. Aucun autre titre ne reçoit
      ce droit. (Déduit du modèle, M4, M7 et C15)
  - **Ce que la partie adverse ne lit pas.** Rien ne lui dit qu'une pièce existe, ou qu'il en manque une :
    ni pièce liée, ni marque « sans pièce », ni trace d'avertissement. Cela vaut pour le litige, sa fin et
    ses jugements, sous tous ses titres. Les pièces d'un litige suivent FR-040. (Décidé par délégation du
    PO)
  - **Fin sans jugement.** Qui peut inscrire un litige peut en inscrire la fin sans jugement : désistement
    ou accord, et son jour. Le litige d'origine ne change pas, la fin s'y ajoute. Elle ne change la part de
    personne. Les lecteurs du litige la lisent, dans les mêmes limites. (Décidé par délégation du PO)
    - Sans pièce, elle s'inscrit après le même avertissement que l'action, marquée « sans pièce ». (Décidé
      par délégation du PO)
    - Un litige déjà terminé, par jugement ou non, ne reçoit pas de fin sans jugement. Une fin inscrite par
      erreur se corrige par un second acte, qui l'annule ou la remplace. Annulée, le litige est de nouveau
      en cours. Les deux restent visibles. (Décidé par délégation du PO)
    - **Un jugement déposé ensuite est toujours accepté**, même sur un litige marqué « terminé sans
      jugement », avec l'accord ci-dessus si un syndic partie adverse l'inscrit. Il remplace cette fin, et
      les deux restent visibles. La fin d'un litige ne s'annonce pas : elle se lit sur le litige. (Décidé
      par délégation du PO)
- **Tests** :
  - `@happy` : Nadia attaque l'ACP, action inscrite, puis jugement : Nadia gagne entièrement, « fondée »,
    1 000,00 € de frais, A2 porte 0,00 € et A1 190,48 € ; l'ACP attaque Nadia et perd, « non fondée » :
    A2 0,00 € et A1 190,48 € ; l'ACP attaque Nadia et gagne, « fondée » : A2 et A1 portent 160,00 € chacun ;
    Nadia attaque et perd, « non fondée » : de même, 160,00 € chacun ; action inscrite sans pièce, après
    avertissement, « sans pièce » : les copropriétaires sont prévenus, et aucune part ne change ;
    désistement du 3 novembre 2027 inscrit par Bruno avec sa pièce : le litige se lit « terminé sans
    jugement », avec ce jour, aucune part ne change et rien ne s'annonce ; charge de 1 000,00 € qui cite le
    litige de Nadia contre l'ACP, validée en 2027 avant le jugement, puis Nadia gagne entièrement après la
    clôture de 2027 : l'écriture de 2028 rend 160,00 € à A2, demande 30,48 € à A1, B1 et B2, 28,57 € à C1 et
    C2, 5,71 € à G1 et G2, et chacun est prévenu de sa ligne ; charge de 1 000,00 € validée et payée en
    2027, exercice clos, puis litige inscrit en 2028 qui la cite, où Nadia demande : aucune part ne bouge ;
    Nadia gagne entièrement : mêmes lignes, 160,00 € pour A2 et -30,48 € pour A1, la charge reste payée et
    la trésorerie ne bouge pas ; l'ACP fait appel et gagne, dans un recours qui cite ce litige : le rôle
    reste « l'autre partie », la demande de Nadia devient « non fondée », et une seconde écriture demande
    160,00 € à A2 et rend 30,48 €, 28,57 € et 5,71 € aux mêmes lots ; facture d'avocat de 1 000,00 € encodée
    par Karim, comptable externe, sans citer de litige, validée par Bruno, qui remplace ensuite le litige et
    l'y lie : Nadia gagne entièrement dans le même exercice, A2 0,00 € et A1 190,48 € ; Nadia, élue syndic
    et partie adverse, inscrit le litige sans charge : il est inscrit et les copropriétaires sont prévenus ;
    Claire, syndic provisoire adjointe, le remplace et y lie la charge de 1 000,00 € : le lien naît ; litige
    qui cite deux décisions du 12 mars 2027 : les deux se lisent sur lui, et les deux restent en vigueur ;
    ce litige dit « en cours » pour l'assemblée du 12 mars 2027, puis, fini le 15 novembre, le 15 décembre
    2027, avec « Le terme ordinaire vaut s'il est plus tard. » ; Bruno, syndic et demandeur, inscrit le 10
    mars 2028 le jugement « fondée », l'exercice 2027 se clôt le 15, Rosa lit la pièce et confirme le 24 :
    ce jour-là, une écriture corrective ramène sa part des 1 000,00 € de 2027 de 190,00 € à 0,00 €, et ces
    lignes font zéro ensemble.
  - `@negative` : Nadia inscrit elle-même le jugement, refusé et aucune part ne change (cas 1) ; montant des
    parts, ou nom d'une personne dispensée, envoyé par l'écran, refusé (cas 4) ; appel de l'ACP qui cite le
    litige où Nadia demande, envoyé avec « L'ACP » comme auteur de la demande de départ : refusé (cas 4), et
    aucun recours n'est inscrit ; jugement sans pièce, refusé (cas 4) ; désistement daté de demain, refusé
    (cas 4) ; seconde fin sans jugement, ou fin sans jugement après un jugement, refusée (cas 4) ; fin
    inscrite par Nadia, copropriétaire, ou par Sofia, administratrice, refusée (cas 1) ; litige corrigé par
    Nadia ou par Sofia, refusé (cas 1) ; écriture corrective du procès envoyée à la main, refusée (cas 5) ;
    charge qui cite le litige, encodée par Nadia, refusée (cas 1) ; litige qui cite un brouillon ou une
    charge annulée, « charge_pas_validee », une charge inconnue, « charge_inconnue », ou une charge déjà
    liée à un autre litige, « charge_deja_liee », refusé à chaque fois (cas 4), et aucun lien ne naît ;
    litige remplacé qui retire une charge que le premier ne liait pas, refusé, « charge_pas_liee » (cas 4) ;
    Nadia, syndic et partie adverse, inscrit le litige avec une charge, le remplace, y ajoute une charge, en
    retire une, encode une charge qui le cite, ou inscrit un recours avec une charge : refusé à chaque fois
    (cas 5), avec la phrase « Vous êtes partie adverse de ce litige. Un autre syndic en fonction peut faire
    ce geste. », et aucun lien ne change ; elle remplace un litige contre Omar par un litige qui la cite :
    même refus ; Bruno remplace un litige, puis y ajoute une charge, puis en retire une, avec un code de
    plus de quinze minutes : refusé à chaque fois (cas 5), et aucun lien ne change ; citation d'une charge
    validée, changée ou retirée sur la charge, refusée (cas 2) ; jugement inscrit par Bruno, syndic et
    partie adverse, puis confirmé par lui-même, aussi administrateur, ou par une administratrice cotitulaire
    d'un de ses lots : refusé (cas 5), avec « Un autre administrateur doit donner cet accord. » ; confirmé
    par Rosa sans avoir ouvert la pièce : refusé (cas 5) ; confirmé une seconde fois, refusé. À chaque
    refus, le litige ne change pas.
  - `@edge` : demande de Nadia fondée en partie, elle participe : A2 porte 160,00 € des mêmes 1 000,00 €, et
    une charge validée avant ne bouge pas ; demande de l'ACP contre Nadia fondée en partie : A2 et A1
    portent aussi 160,00 € chacun ; l'ACP attaque Nadia et perd, puis fait appel et perd : la demande de
    départ reste « non fondée », A2 0,00 € et A1 190,48 €, et aucune part ne bouge ; ce même appel gagné :
    « fondée », A2 et A1 160,00 € chacun ; l'ACP attaque et gagne, puis Nadia fait appel et gagne : « non
    fondée », A2 0,00 € et A1 190,48 € ; ce même appel perdu : « fondée », 160,00 € chacun ; Nadia attaque
    et gagne, puis l'ACP fait appel et perd : « fondée », A2 garde 0,00 € et A1 190,48 € ; Nadia attaque et
    perd, puis fait appel et gagne : « fondée », A2 0,00 € et A1 190,48 € ; ce même appel perdu : « non
    fondée », 160,00 € chacun ; opposition : mêmes parts que l'appel ; procès contre un fournisseur, fondé,
    en partie ou non, que l'ACP demande ou se défende : A2 et A1 portent 160,00 € chacun ; Nadia attaque et
    gagne, l'ACP fait appel et gagne, puis la décision est cassée : l'arrêt s'inscrit avec la quatrième
    réponse, « Ce jugement ne change rien à la demande de départ », « non fondée » tient, et A2 et A1
    gardent 160,00 € ; le nouveau procès, qui cite celui-ci, dit la demande de Nadia « fondée » : A2 0,00 €
    et A1 190,48 €, en une seule correction ; Nadia attaque et gagne, puis le pourvoi de l'ACP est rejeté,
    quatrième réponse : le pourvoi se lit « terminé, sans issue », le litige d'avant garde « fondée »,
    A2 0,00 € et A1 190,48 € ; l'ACP attaque et gagne, puis l'appel de Nadia est irrecevable, quatrième
    réponse : « fondée » tient, 160,00 € chacun ; l'ACP attaque et perd, puis son appel est irrecevable,
    quatrième réponse : « non fondée » tient, A2 garde 0,00 € ; quatrième réponse sur un premier litige, que
    l'ACP demande ou se défende : il se lit « terminé, sans issue », A2 et A1 portent 160,00 € chacun, et
    une fin sans jugement ne s'y ajoute plus ; quatrième réponse sur un recours qui cite un litige sans
    issue : de même ; Nadia attaque et gagne, puis l'appel de l'ACP, qui ne cite pas ce litige et a sa
    propre charge de 1 000,00 €, reçoit la quatrième réponse : cet appel se lit « terminé, sans issue », A2
    porte 160,00 € de sa charge, et garde 0,00 € de celle du premier litige ; Nadia attaque, et « fondée »
    s'inscrit par erreur, puis se corrige par la quatrième réponse : A2 et A1 reviennent à 160,00 € chacun ;
    l'inverse, quatrième réponse corrigée en « fondée » : A2 0,00 € et A1 190,48 € ; Nadia attaque et gagne,
    et l'appel irrecevable de l'ACP est inscrit « non fondée » par erreur, puis corrigé par la quatrième
    réponse : « fondée » tient de nouveau, A2 0,00 € et A1 190,48 € ; à chaque correction, les deux
    jugements se lisent ; quatrième réponse déposée sur un litige « terminé sans jugement » : elle remplace
    cette fin, et les deux se lisent ; litige contre la toiture, quatrième réponse inscrite le 15 novembre
    2027 : le 15 décembre se lit comme dernier jour des votes gardés ; demande de l'ACP contre Nadia rejetée
    comme irrecevable : « non fondée », A2 0,00 € et A1 190,48 € ; litige où l'ACP demande, inscrit par
    erreur « l'autre partie », puis jugé « non fondée » : A2 porte 160,00 € ; rôle corrigé dans le même
    exercice : A2 0,00 € et A1 190,48 €, et les deux litiges se lisent ; rôle corrigé après la clôture :
    l'écriture rend 160,00 € à A2 et demande 30,48 € à A1 ; un recours qui citait ce litige prend le rôle
    corrigé ; copropriétaire de deux lots, cité et dispensé : ses deux lots portent 0,00 € ; Ève et Marc
    sont cotitulaires de C2, Ève seule attaque l'ACP et gagne entièrement : de la charge liée de 1 000,00 €,
    C2 porte 0,00 €, A1, A2 et B1 188,24 € chacun, B2 188,23 €, C1 176,47 €, G1 et G2 35,29 € chacun, soit
    1 000,00 € en tout, et Marc lit les mêmes choses qu'avant ; la même, si Ève a aussi C1 à elle seule : C1
    et C2 portent 0,00 €, A1, A2, B1 et B2 228,57 € chacun, G1 et G2 42,86 € chacun ; si c'est Marc, non
    cité, qui a C1 à lui seul : C1 paie ses 176,47 € ; ACP de deux lots, l'un de 600 quotités à Ève seule,
    l'autre de 400 à Ève et Marc : Ève l'attaque et gagne entièrement, le jugement s'inscrit sans
    avertissement, et les deux lots gardent 600,00 € et 400,00 € de la charge liée de 1 000,00 € ; deux
    charges liées au litige de Nadia, l'une de 200,00 € dont la clé ne vise que A2, l'autre de 1 000,00 €
    selon les quotités, puis Nadia gagne entièrement : A2 garde ses 200,00 € de la première, et porte 0,00 €
    de la seconde, dont A1 porte 190,48 € ; les mêmes, exercice clos : une seule écriture, qui rend 160,00 €
    à A2 pour la seconde, et rien pour la première ; charge ordinaire de 1 000,00 € pour juin 2027, liée au
    litige de Nadia, qui vend A2 à Ida, jouissance le 16 juin, puis gagne entièrement : Nadia porte 0,00 €,
    Ida 86,96 €, A1, B1 et B2 173,91 € chacun, C1 163,05 €, C2 163,04 €, G1 et G2 32,61 € chacun, soit
    1 000,00 € en tout ; la même, gagnée après la clôture : l'écriture rend 80,00 € à Nadia, et demande
    6,96 € à Ida, 13,91 € à A1, B1 et B2, 13,05 € à C1, 13,04 € à C2, 2,61 € à G1 et G2 ; la même charge de
    juin 2027, jouissance le 15 juin : quatorze jours pour Nadia, seize pour Ida, donc 85,333 quotités pour
    Ida sur 925,333, sans arrondir avant la fin ; Nadia gagne et porte 0,00 €, Ida 92,22 €, A1, B1 et
    B2 172,91 € chacun, C1 162,11 €, C2 162,10 €, G1 et G2 32,42 € chacun, soit 1 000,00 € en tout ; charge
    ordinaire de 200,00 € pour juin 2027, liée au même litige, dont la clé ne vise que A2, jouissance le 16
    juin : Nadia gagne et porte 0,00 €, Ida 200,00 € ; charge extraordinaire de 1 000,00 € liée au même
    litige, décidée le 12 mars, avant le compromis, acte le 15 juin 2027 : appelée le 1er juin, Nadia seule
    la porterait, A2 0,00 €, A1, B1 et B2 190,48 € chacun, C1 et C2 178,57 €, G1 et G2 35,71 €, soit
    1 000,00 € ; appelée le 20 juin, Ida seule la porte, A2 160,00 €, A1, B1 et B2 160,00 € chacun, C1 et
    C2 150,00 €, G1 et G2 30,00 €, soit 1 000,00 € ; société citée et dispensée : les lots de la personne
    qui la représente paient leur part ; charge de 1 000,00 € liée au litige de Nadia, validée avant le
    jugement, et le procès gagné dans un exercice encore ouvert : A2 0,00 € et A1 190,48 €, sans écriture
    corrective ; deux charges de 1 000,00 €, dont une seule est liée au litige, puis Nadia gagne
    entièrement : A2 porte 0,00 € de celle-ci et garde ses 160,00 € de l'autre ; charge validée avant le
    litige et pas encore payée, dans un exercice ouvert : le litige la cite, puis Nadia gagne, A2 0,00 € et
    A1 190,48 €, sans écriture corrective ; litige déjà gagné, remplacé par un second qui ajoute une charge
    de 1 000,00 € de 2027, exercice clos : l'écriture naît à ce moment, 160,00 € pour A2 ; ce second
    remplacé par un troisième qui retire cette charge : une autre écriture demande 160,00 € à A2, et la
    charge reste telle que validée ; litige remplacé sans rien retirer : le second garde les deux charges
    liées au premier, celle qui le citait et celle qu'il citait ; recours qui cite le premier litige et la
    même charge : accepté ; note de crédit de 84,00 € sur la charge liée, après le procès gagné : 0,00 €
    pour A2, 16,00 € pour A1, B1 et B2, 15,00 € pour C1 et C2, 3,00 € pour G1 et G2 ; désistement daté
    d'aujourd'hui, accepté ; accord sans pièce, un avertissement, puis « sans pièce » ; si Bruno renonce,
    rien n'est inscrit ; fin annulée par un second acte, le litige est de nouveau en cours, les deux actes
    se lisent, et une nouvelle fin est acceptée ; jour du désistement corrigé, les deux se lisent ; jugement
    déposé par Sofia sur un litige « terminé sans jugement » : accepté, il remplace cette fin, les deux se
    lisent, et les parts suivent le jugement ; Nadia attaque, et le jugement annule une décision et rejette
    le reste, « fondée en partie » : la décision est annulée, et A2 garde ses 160,00 € ; l'inverse : Nadia
    attaque une décision et gagne, « fondée », dans un jugement qui ne cite pas cette décision : elle reste
    en vigueur, et A2 porte 0,00 € ; jugement qui ne cite que la décision : le litige reste en cours et
    aucune part ne change, puis un second le remplace, cite aussi le litige, et le termine ; jugement qui
    cite le mauvais litige, puis corrigé : ce litige est de nouveau en cours, les parts faites pour lui sont
    défaites, et les deux jugements se lisent ; jugement qui cite la mauvaise décision, puis corrigé : elle
    reprend son effet, et tous en sont prévenus ; appel en cours, ou terminé par un désistement : l'issue
    d'avant tient ; appel qui ne cite pas le litige d'avant : inscrit sans avertissement pour cela, et
    chacun garde son issue ; mauvaise partie adverse, litige remplacé : les deux se lisent, et la fin, les
    jugements et les pièces du premier se lisent avec lui ; nom libre proche de celui de Nadia, une ligne
    sous le champ et aucun avertissement ; Ève citée, et non Marc, l'autre titulaire de C2 : elle seule est
    partie adverse ; Nadia, seul syndic et partie adverse, gagne entièrement, jugement inscrit par Sofia :
    la charge de 1 000,00 € de 2027, pas liée, laisse 160,00 € à A2 ; 2027 clos, Claire, syndic suivante,
    remplace le litige et y lie cette charge : l'écriture rend 160,00 € à A2 et demande 30,48 € à A1 ;
    Claire, syndic provisoire adjointe, corrige un litige et y cite Nadia, syndic : les charges déjà liées
    le restent, puis Nadia en retire une, refusé (cas 5) ; Nadia, syndic, inscrit ensuite un recours sans
    charge, puis le désistement de ce recours : acceptés, et aucune part ne change ; litige qui attaque la
    toiture sans la citer : inscrit, une ligne sous le champ, aucun avertissement, et les votes du 12 mars
    2027 s'effacent à leur terme ; ce litige remplacé avant ce terme par un second qui la cite : ils
    restent ; Bruno, avec un code trop vieux pour remplacer, inscrit un litige, sa fin, puis un jugement :
    acceptés ; litige fini le 15 novembre 2027, lu le 16 décembre : aucun jour ; fini le 1er juillet 2027,
    PV transmis le 2 avril : le 1er août se lit, même si le terme ordinaire est le 12 ; litige remplacé le
    1er septembre par un second qui ne vise plus l'assemblée : le 1er octobre se lit sur le premier ; le
    second la vise encore : « en cours » se lit sur lui seul ; Bruno corrige un litige en cours, inscrit la
    fin d'un autre, puis un jugement sur un troisième : la ligne s'affiche à chaque fois, et rien n'est à
    confirmer pour elle ; jugement de Bruno, partie adverse, en attente du 10 au 24 mars 2028 : le 23, ses
    190,00 € et ceux des autres n'ont pas bougé, et le litige est en cours ; au bout de deux jours, l'ACP
    est prévenue ; de même pour la quatrième réponse, et pour un jugement qu'il corrige : le premier garde
    son effet jusqu'à l'accord ; Bruno inscrit de nouveau avec une autre pièce après la lecture de Rosa :
    rien ne se confirme, et elle relit ; Rosa ne confirme pas : rien ne change ; Sofia, qui n'est pas partie
    adverse, inscrit le jugement du même litige : il vaut tout de suite, et il n'y a plus rien à confirmer ;
    désistement inscrit pendant l'attente : il vaut ce jour-là, puis l'accord fait valoir le jugement, et
    les deux se lisent ; Bruno n'est plus syndic : Rosa peut encore confirmer ; Bruno inscrit un recours ou
    un désistement : aucun accord ; jugement sur un litige où il n'est pas partie adverse : aucun accord.
  - `@security` : la correspondance avec l'avocat reste cachée à la partie adverse, même copropriétaire, et
    même membre du conseil ; la phrase est la même pour tous, et la réponse ne dit ni qu'une pièce manque,
    ni combien, ni quand, ni de quelle nature ; Nadia, partie adverse, lit la fin sans jugement et son jour,
    mais pas la correspondance ; le même litige, avec puis sans pièce, sa fin et ses jugements de même : la
    réponse à Nadia a la même forme, sans pièce liée, ni marque « sans pièce », ni trace d'avertissement, y
    compris à une date passée et sous chacun de ses titres ; de même pour le représentant d'une société
    citée ; litige corrigé qui cite Nadia à la place d'une autre personne : Nadia ne lit plus aucune de ces
    choses, sur l'un comme sur l'autre ; Nadia lit la charge qui cite ce litige : 1 000,00 € et sa part de
    160,00 €, comme pour toute charge, sans le lien, ni sur la charge, ni sur le litige, puis 0,00 € une
    fois le procès gagné, qu'elle ait demandé ou se soit défendue ; ni le litige, ni le jugement, ni la
    charge ne donne à quiconque une liste de personnes dispensées ; une charge liée ou trois, ou un lien
    retiré : la réponse a la même forme pour Nadia et pour Karim, comptable externe ; la pièce faite pour ce
    litige est fermée à Nadia, même membre du conseil ; Sofia inscrit le jugement sans lire aucun montant ;
    elle inscrit un pourvoi rejeté avec la quatrième réponse, sans que l'issue d'avant lui soit demandée ;
    charge, jugement, ou recours, qui cite une décision ou un litige d'une autre ACP, refusé comme un
    inconnu, et la réponse ne dit pas qu'il existe ; de même un litige qui cite une charge d'une autre ACP ;
    Nadia, syndic et partie adverse, lie une charge validée, un brouillon, une charge déjà liée, puis une
    charge inconnue : quatre fois la même réponse, mot pour mot ; de même pour le syndic qui représente une
    société citée ; litige qui cite une décision d'une autre ACP : refusé comme une décision inconnue, mot
    pour mot ; litige fini, avec puis sans un autre litige en cours contre la même assemblée : le même
    dernier jour, et rien ne dit que l'autre retient les votes ; Nadia, partie adverse, et Paul, du conseil,
    lisent ce même jour, et aucun vote ; Karim, comptable externe, ne lit ni le litige, ni ce jour ;
    jugement de Bruno en attente : Rosa lit sa pièce et ce qui est inscrit, sans autre pièce, charge,
    montant, part, ni correspondance, puis plus rien dès la première confirmation ; chaque lecture laisse sa
    trace, et si elle ne s'écrit pas, la pièce ne s'ouvre pas ; Lin lit qu'un jugement attend, sans l'issue
    ni la pièce ; Bruno, sous un autre titre, est tenu au même accord ; administratrice partie adverse,
    cotitulaire, ou qui a inscrit le jugement : la même réponse, mot pour mot, sans dire pourquoi.

### Module : Comptes

Une petite comptabilité, autonome et simplifiée. Elle est un module à part, derrière un
port : celui des grandes ACP viendra à côté en 0.2.0, sans toucher aux assemblées ni aux
lots.

#### FR-030 : Préparer les budgets
- **En tant que** syndic, **je veux** proposer deux budgets, **afin que** l'assemblée
  les vote.
- **Règles** : A2, A8, C2, C9, C10. **Loi** : 3.86 § 3, 3.89 § 5, 15° et 16°. **Brief** :
  capacité 5.
- **Critères** :
  - Budgets ordinaire et extraordinaire sont joints à l'ordre du jour. Si un seul y est, à l'assemblée
    ordinaire, la convocation part après avertissement (FR-021).
  - Réserve minimum : 5 % des charges ordinaires validées de l'exercice précédent, payées ou non,
    arrondis au centime du dessus. Une réserve plus basse est signalée, sauf renonciation votée aux
    quatre cinquièmes. Elle ne bloque pas la proposition. (Décidé par délégation du PO, arrondi à
    confirmer par un comptable)

    | Budget proposé | Base | Minimum | L'écran dit |
    |---|---|---|---|
    | 2027, 12 000,00 € | 12 000,00 € de charges en 2026, lus à la reprise | 600,00 € | minimum légal |
    | 2028, 12 000,00 € | 11 000,00 € validés en 2027, dont 600,00 € impayés | 550,00 € | minimum légal |
    | 2028, proposé en novembre 2027 | 12 000,00 € de charges en 2026 | 600,00 € | minimum calculé sur 2026, dernier exercice fini |
    | 2027, charges de 2026 inconnues | 12 000,00 € du budget proposé | 600,00 € | repère, pas le minimum légal |

  - La base est toujours montrée, avec son origine. Le repère est décidé par délégation du PO, à
    confirmer par un comptable.
  - Une ACP a cinq ans après sa réception provisoire pour avoir une réserve. Un exercice qui finit
    avant ce cinquième anniversaire montre le minimum ou le repère, sans signaler de manquement.
    (Décidé par délégation du PO, à confirmer par un juriste)
  - Un budget extraordinaire n'a pas de réserve minimum.
  - À la reprise, le budget 2027 a été voté avant l'inscription de l'ACP : Bruno l'inscrit avec
    le PV. Il est voté dès son inscription, affiché « décision antérieure », et permet
    d'appeler. Tous les copropriétaires en sont prévenus.
  - **Assemblée tenue hors de KoproGo après l'inscription.** Bruno peut citer sa décision, après
    avertissement : « Cette assemblée s'est tenue après l'arrivée de l'ACP. KoproGo n'a pas son vote. » Elle
    se marque « assemblée tenue hors de KoproGo », et tous en sont prévenus avec son PV (FR-046). Comme une
    décision antérieure, elle ne fonde ni délégation, ni pouvoir de valider, de payer ou d'appeler.
    L'avertissement vaut pour un budget et pour un contrat (FR-036). Pour le seuil de mise en concurrence
    (FR-014) et l'acte modificatif (FR-012), une ligne sous le champ suffit. La marque et l'annonce à tous
    restent dans les quatre cas. (Décidé par délégation du PO)
  - Ce budget antérieur est mal recopié : avant son premier appel, Bruno en inscrit un autre, qui le
    remplace, avec le même PV. Sans motif, il se marque « motif non donné ». Tous sont prévenus. Après cet
    appel, c'est refusé : la clôture corrige l'écart (FR-035). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : deux budgets votés ; un budget antérieur, avec son PV, annoncé à tous ; ce budget remplacé
    avant tout appel, l'appel suivant part du nouveau ; budget voté par une assemblée tenue hors de KoproGo
    après l'inscription, inscrit après avertissement, marqué et annoncé à tous.
  - `@negative` : budget antérieur remplacé après son premier appel, refusé et rien ne change ; budget voté
    dans KoproGo remplacé de cette façon, refusé (cas 2) ; budget antérieur sans PV, refusé : rien ne dit
    qui l'a voté (cas 4) ; budget inscrit par Nadia, refusé (cas 1).
  - `@edge` : 10 000,05 € de charges, 5 % font 500,0025 € et le minimum est de 500,01 €, pas 500,00 € ; avec
    10 000,10 €, il est aussi de 500,01 € ; budget antérieur remplacé sans motif, « motif non donné » ;
    assemblée tenue la veille de l'inscription, aucun avertissement ; réception provisoire le 31 décembre
    2022, un budget 2027 à 0,00 € de réserve est signalé ; réception le 1er janvier 2023, le même budget ne
    l'est pas ; première année sans exercice précédent, l'écran montre 600,00 € comme repère et ne signale
    aucun manquement ; réserve de 550,00 € pour un minimum de 550,00 €, rien n'est signalé, à 549,99 € elle
    l'est ; renonciation votée, rien n'est signalé.
  - `@security` : une décision datée d'après l'inscription ne se montre jamais comme antérieure : elle porte
    « assemblée tenue hors de KoproGo » ; elle n'ouvre ni délégation, ni pouvoir ; le PV est lisible de
    tous ; un tel budget n'est jamais inscrit sans son annonce ; un budget non voté se lit « non voté » sur
    l'appel (FR-033).

#### FR-031 : Encoder et répartir une charge
- **En tant que** comptable, **je veux** encoder une facture, **afin que** chacun
  connaisse sa part.
- **Règles** : C4, C5, C13, C19, T4 bis. **Loi** : 3.85 § 1, 2°. **Brief** : capacité 5.
- **Critères** :
  - 100,01 € répartis sur 1 000 quotités : A1 doit 16,01 €, A2, B1 et B2 16,00 € chacun,
    C1 et C2 15,00 €, G1 et G2 3,00 €. Le total fait 100,01 €.
  - 100,07 € : A1, A2, B1 et B2 doivent 16,01 € chacun, C1 et C2 15,01 €, G1 3,01 € et G2 3,00 €. Le centime
    restant va au plus grand reste. G1 et G2 sont à égalité, l'ordre des lots de l'acte les départage.
    (Décidé par délégation du PO, à confirmer par un comptable)
  - **Sans pièce.** La facture se valide après avertissement, marquée « sans pièce ». La pièce se joint
    ensuite, et la marque disparaît. (Décidé par délégation du PO)
  - Chaque part montre son calcul, sa clé et sa pièce.
  - Une note de crédit a un montant négatif et cite la charge qu'elle corrige. Elle en garde la clé, la
    date et la période. Les notes d'une charge ne dépassent jamais son montant. (Décidé par délégation du
    PO)
- **Tests** :
  - `@happy` : charge générale, puis clé « ascenseur » ; facture sans pièce, validée après avertissement,
    « sans pièce ».
  - `@negative` : montant nul, refusé (cas 4) ; montant négatif sans charge citée ; note de 100,02 € sur une
    charge de 100,01 €, ou seconde note qui fait dépasser ce montant, refusée et rien ne change.
  - `@edge` : 0,01 €, tout va au lot A1, les autres à 0,00 € ; 100,07 €, le centime va à G1 : 3,01 €, et A1
    reste à 16,01 € ; pièce jointe après coup, la marque disparaît ; égalité des restes, départagée par
    l'ordre des lots de l'acte ; note de crédit de -100,01 €, mêmes parts avec le signe inversé ; vente du
    lot en cours de période, la part d'A2 se partage au jour de la jouissance (FR-043).
  - `@security` : la part se calcule sur le serveur, jamais reçue de l'écran ; une note ne cite pas la
    charge d'une autre ACP.

#### FR-032 : Valider et payer
- **En tant que** syndic, **je veux** valider puis faire payer, **afin qu'**aucune
  dépense ne parte sans titre.
- **Règles** : A1, A2, A3, A5, A6, C1, C11, C13, C14, C15, C19, M2, M7, M17, T4 bis. **Loi** : 3.86 § 3,
  3.89 § 5, 1° à 3°. **Brief** : capacité 5.
- **Critères** :
  - Bruno valide la facture. Le produit prépare le virement depuis le bon compte.
  - La charge cite son fondement, un parmi cinq : budget, contrat régulier, décision, acte conservatoire ou
    jugement. Sans aucun, elle se valide après avertissement. (PO, 2026-12-27)
  - Une charge encodée après l'inscription d'un litige peut le citer, si elle en est un frais. Une charge
    validée avant est citée par le litige lui-même, et ne change pas (FR-027). (Décidé par délégation du PO,
    à confirmer par un comptable)
    - **Qui ne lit pas les litiges** n'en cite pas. Le droit de les lire se juge sous le titre utilisé. En
      0.1.0, ni Karim, comptable externe, ni un délégué ne les lit : ils encodent donc sans citation. S'ils
      en citent un, ils reçoivent la réponse d'un litige inconnu. (Déduit du modèle, T3, T9 et C15) Seul un
      syndic cite un litige. Une fois la charge validée, Bruno la lie par le litige (FR-027). (Décidé par
      délégation du PO)
    - **Avant la validation**, aucun geste ne change un brouillon de charge. Bruno peut l'annuler, puis
      encoder lui-même la charge avec sa citation. (Déduit du modèle, A2)
    - **Qui est partie adverse d'un litige ne le cite pas** en encodant, quel que soit son titre, délégation
      comprise. Cela vaut pour le représentant d'une société citée, et pour les délégués d'un syndic partie
      adverse. La charge s'encode sans citation, et un syndic en fonction qui n'est pas partie adverse la
      lie ensuite par le litige. (Décidé par délégation du PO)
      - **Réponse.** Le syndic partie adverse est refusé (cas 5), avec la phrase de FR-027. Tous les autres
        reçoivent la réponse d'un litige inconnu, partie adverse ou non. (Décidé par délégation du PO)
  - **Sans fondement.** La charge porte cette mention et compte comme extraordinaire. Elle a sa propre
    ligne, et son écart se fait à la clôture (FR-035). Une décision prise ensuite se note à côté, sans
    changer le calcul. (Décidé par délégation du PO, à confirmer par un comptable)
    - Exemple : une toiture de 8 000,00 €, que personne n'a votée, validée le 20 mai 2027. Le roulement
      passe de 3 000,00 € à -5 000,00 €. La clôture réclame 1 280,00 € pour A2. Avec un compromis du 10
      avril et un acte du 15 juin, Ida les doit : aucun appel n'était parti avant l'acte.
  - **Budget dépassé.** L'avertissement part quand les charges validées sur un budget passent son montant,
    et dit de combien. Budget de 12 000,00 €, 12 600,00 € de factures : 600,00 € de trop, dont 96,00 € pour
    A2, réclamés à la clôture. Pour les factures suivantes, une ligne met le dépassement à jour. (Décidé par
    délégation du PO)
  - **Contrat du syndic.** Une prestation absente de son contrat se paie après avertissement. (Loi, 3.89 §
    1 ; l'avertissement est décidé par délégation du PO)
  - **Autres situations** du même avertissement : aucune pièce (FR-031) ; contrat remplacé, est-elle encore
    due ? ; facture déjà dans les dettes de la reprise, avec un lien vers cette dette, car la même somme
    compte alors deux fois jusqu'à son annulation ; compte que l'ACP n'a jamais payé. (Décidé par délégation
    du PO)
  - Bruno se fait rembourser des timbres : la dépense a sa pièce, et le conseil ou le
    commissaire la voit marquée « syndic ».
  - Une charge compte dès sa validation : le roulement ou la réserve baisse, et l'ACP doit cette
    somme. La payer éteint la dette, sans toucher un fonds. L'annuler, possible seulement avant de la
    payer, défait les deux. (Décidé par délégation du PO, à confirmer par un comptable) Exemple à
    part, avec une facture de 600,00 € :

    | En € | Trésorerie | Dû par les lots | Roulement | Réserve | Dettes | Égalité |
    |---|---|---|---|---|---|---|
    | Avant la validation | 17 200,00 | 0,00 | 4 600,00 | 12 600,00 | 0,00 | 17 200,00 |
    | Validée | 17 200,00 | 0,00 | 4 000,00 | 12 600,00 | 600,00 | 17 200,00 |
    | Payée | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 0,00 | 16 600,00 |
    | Ou annulée, au lieu d'être payée | 17 200,00 | 0,00 | 4 600,00 | 12 600,00 | 0,00 | 17 200,00 |
  - Une charge payée ne s'annule pas. Si le fournisseur rend l'argent, Bruno encode sa note de crédit.
    (Décidé par délégation du PO, à confirmer par un comptable) Sans pièce, elle suit la règle de la
    facture : elle se valide après avertissement, marquée « sans pièce ». C'est le même avertissement,
    « aucune pièce », jamais un second. La pièce se joint ensuite, et la marque disparaît. (Décidé par
    délégation du PO)
  - **Note de crédit ou charge tardive sur un exercice clos.** Elle s'inscrit dans le plus ancien exercice
    ouvert. La note revient à qui avait porté la charge qu'elle corrige, telle que la clôture l'a partagée
    ou telle qu'une écriture corrective l'a corrigée (FR-035), même si le lot est vendu depuis. Une charge
    tardive garde sa vraie date ou sa vraie période (FR-043). (Décidé par délégation du PO, à confirmer par
    un comptable)
  - Une note sur une charge de la réserve remonte la réserve, et ne va à personne. (Décidé par délégation
    du PO)
  - Une charge est ordinaire ou extraordinaire selon son fondement. Personne ne le choisit. Des
    travaux payés par un budget extraordinaire citent ce budget, pas la décision. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - Avant le paiement, une erreur se corrige par une annulation, puis une nouvelle charge. Anne annule
    seule le brouillon qu'elle a encodé. Bruno, lui, peut annuler tout brouillon.
  - Au paiement, le produit montre l'IBAN validé. S'il a changé, il refuse : on annule la
    charge et on en encode une nouvelle.
  - Une dette inscrite à la reprise se paie sans charge : le paiement la cite, et elle s'éteint.
    (Décidé par délégation du PO, à confirmer par un comptable) Si Les Tilleuls devaient 300,00 €
    au chauffagiste au départ, avec 300,00 € de plus en banque :

    | En € | Trésorerie | Dû par les lots | Roulement | Réserve | Dettes | Égalité |
    |---|---|---|---|---|---|---|
    | Reprise | 15 275,00 | 25,00 | 3 000,00 | 12 000,00 | 300,00 | 15 300,00 |
    | Bruno paie le chauffagiste | 14 975,00 | 25,00 | 3 000,00 | 12 000,00 | 0,00 | 15 000,00 |

    Personne ne reçoit de part de ces 300,00 €.
  - Avant la validation, un IBAN que l'ACP n'a jamais payé est signalé, dans le même avertissement que le
    reste. Un fournisseur au nom presque pareil n'y échappe donc pas. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : validation, virement préparé, paiement constaté ; dette de reprise payée, aucune charge
    créée ; toiture de 8 000,00 € sans fondement, validée après avertissement, « sans fondement », le
    roulement passe à -5 000,00 € ; factures de 12 600,00 € sur un budget de 12 000,00 €, la dernière
    validée après avertissement qui dit 600,00 € de trop ; note de crédit de 50,00 € sans pièce, validée
    après avertissement, « sans pièce » ; contrat de Bruno, forfait et supplément « assemblée de plus » à
    150,00 € : ce supplément se paie sans avertissement, une prestation « suivi de chantier » à 90,00 €,
    absente du contrat, après avertissement ; facture d'avocat de 1 000,00 €, encodée par Bruno après le
    litige et qui le cite : validée, A2 porte 160,00 € jusqu'au jugement ; la même encodée par Karim sans
    citation, validée, puis liée par Bruno au litige remplacé : A2 porte aussi 160,00 € jusqu'au jugement.
  - `@negative` : dépense de réserve payée par le roulement, refusée et rien ne part (cas 5) ; dette de
    reprise déjà payée, refusée ; annulation d'une charge payée, refusée (cas 2) ; charge qui cite un budget
    d'une autre ACP, refusée (cas 1) ; citation du litige ajoutée à une charge validée, refusée et rien ne
    change (cas 2) ; charge de Karim qui cite un litige : refusée, « litige_inconnu », et aucun brouillon ne
    naît ; charge qui cite un litige, encodée par Nadia, déléguée de Bruno et partie adverse, qui lit les
    litiges comme copropriétaire : refusée, « litige_inconnu », aucun brouillon ne naît, et la même sans
    citation est acceptée ; la même, encodée par un syndic partie adverse : refusée (cas 5), avec la phrase
    « Vous êtes partie adverse de ce litige. Un autre syndic en fonction peut faire ce geste. », et la même
    sans citation est acceptée.
  - `@edge` : validation le dernier jour du mandat, acceptée ; 12 000,00 € de charges sur un budget de
    12 000,00 €, aucun avertissement, un centime de plus, l'avertissement dit 0,01 € ; facture suivante sur
    le même budget, une ligne et aucun avertissement ; toiture sans fondement et A2 vendu, la clôture
    réclame 1 280,00 € à Ida et rien à Nadia ; facture sans fondement, sans pièce, vers un compte jamais
    payé : un seul avertissement dit les trois faits ; facture déjà dans les dettes de la reprise, ou sur un
    contrat remplacé, validée après avertissement ; deux validations simultanées, une seule passe et la
    dette ne naît qu'une fois ; deux paiements simultanés de la même dette de reprise, un seul passe ;
    charge de 600,00 € validée puis annulée, le roulement revient à 4 600,00 € et les dettes à 0,00 € ; note
    de crédit de 50,00 € validée, le roulement monte de 50,00 € et les dettes baissent de 50,00 € ; la même
    sans pièce : un seul avertissement, mêmes montants, et la marque disparaît une fois la pièce jointe ;
    avec sa pièce, aucun avertissement pour elle ; note de 500,00 € reçue en 2028 sur la prime de 2027, A2
    vendu le 15 juin 2028 : les 80,00 € de A2 vont à Nadia, à la clôture de 2028 ; note de 50,00 € sur une
    charge payée par la réserve : la réserve monte de 50,00 € et aucun solde ne change ; note de 500,00 €
    sur 2027, après une écriture corrective de 2027 : elle suit les parts corrigées, 36,16 € à Nadia et
    43,84 € à Ida ; charge payée, puis citée par un litige : montant, paiement et date inchangés, 0,00 € de
    dette ; brouillon de Karim sans citation, annulé par Bruno, qui encode la même charge en citant le
    litige : un seul brouillon reste, il cite le litige, et aucune dette n'est née.
  - `@security` : Anne, sans décision d'assemblée, ne valide pas, n'annule ni une charge validée, ni le
    brouillon d'une autre personne ; sans syndic, ou le lendemain d'un mandat échu, rien ne se paie, même en
    urgence ; un IBAN de fournisseur changé demande une nouvelle validation ; un avertissement n'ouvre
    jamais le pouvoir de valider ou de payer ; « Ascenseurs Dupond » au lieu de « Ascenseurs Dupont » est
    signalé comme jamais payé ; une dette de reprise ne se paie pas sur un autre IBAN que celui de sa ligne,
    ni sans le pouvoir de payer ; Karim cite un vrai litige, un litige d'une autre ACP, puis un litige qui
    n'existe pas : trois réponses égales, mot pour mot, et de même s'il est lui-même partie adverse du
    premier ; de même pour Nadia, déléguée, partie adverse du premier ou non.

#### FR-033 : Appeler les fonds
- **En tant que** syndic, **je veux** envoyer à chacun sa part, **afin de** financer le
  budget voté.
- **Règles** : B2, B3, B4, C1, C2, C3, C4, C5, C13. **Loi** : 3.86 § 3. **Brief** : capacité 5.
- **Critères** :
  - Budget de 12 000 €, et 600 € de réserve : l'appel du trimestre dit à Nadia 504,00 €, dont
    24,00 € pour la réserve.
  - L'appel montre son calcul : (12 000,00 € + 600,00 €) × 3 / 12 × 160 / 1 000 = 504,00 €.
  - **Le reste d'un budget.** Roulement et réserve se comptent à part. La part d'un appel se tronque au
    centime. L'appel qui prend les derniers mois encore à appeler porte le reste : les appels d'un budget
    font ce budget, au centime. Chaque appel se répartit ensuite entre les lots (FR-031). (Décidé par
    délégation du PO, à confirmer par un comptable)
    - Exemple, aux Tilleuls : 12 000,01 € de budget et 600,00 € de réserve, en quatre trimestres. Trois
      appels de 3 000,00 €, puis un de 3 000,01 €, et quatre fois 150,00 € de réserve. Au quatrième, A1, A2,
      B1 et B2 ont le même reste : l'ordre des lots de l'acte donne le centime à A1, 480,01 €. A2 reste à
      480,00 €. Chacun a 24,00 € de réserve en plus.
  - Il dit à Nadia où payer : le compte de roulement de l'ACP, son nom, la date où ce compte a
    été inscrit, et une communication qui ne sert qu'à cet appel et à son lot.
  - Il dit ce qui reste dû, dont la part de réserve.
  - Un appel envoyé garde le compte qu'il portait, même si l'ACP en change.
  - L'ACP a changé de compte : une fois le nouveau utilisable, Bruno annule les appels non soldés
    et les renvoie. Chacun est prévenu, avec la raison. (Décidé par délégation du PO, à confirmer
    par un comptable) Rien ne change dans les comptes, car on ne redemande que le reste :

    | En € | Ancien appel | Payé | Nouvel appel | Dont réserve |
    |---|---|---|---|---|
    | Omar n'a rien payé | 472,50 | 0,00 | 472,50 | 22,50 |
    | Nadia a payé une partie (FR-034) | 504,00 | 479,00 | 25,00 | 24,00 |

    Avant et après ces renvois : 15 378,99 € de trésorerie et 2 671,00 € dus font 5 899,99 € de
    roulement et 12 150,00 € de réserve, soit 18 049,99 €.
  - Un appel de travaux envoyé le jour de l'acte ou après est au nom de l'acheteur. Une seule
    exception : le budget a été voté par une assemblée tenue entre le compromis et l'acte, sans
    procuration de l'acheteur. L'appel est alors au nom du vendeur. Le tableau complet est dans
    FR-043. (Décidé par délégation du PO, à confirmer par un juriste)
  - Un lot à plusieurs titulaires, en indivision ou en usufruit par exemple, reçoit un seul appel, au nom de
    son mandataire, à défaut de son premier titulaire inscrit (FR-013). C2 est à Ève et Marc, qui ont
    désigné Ève : 472,50 € au nom d'Ève. Cela dit à qui l'appel s'adresse, pas qui doit la somme. Chaque
    titulaire du lot le lit, Marc aussi. (Décidé par délégation du PO, à confirmer par un juriste)
  - Un appel ordinaire envoyé au nom du vendeur le jour de l'acte ou après, avant la confirmation, passe à
    l'acheteur à la confirmation, si son exercice est encore ouvert. Sinon, l'écriture corrective en tient
    compte (FR-043).
  - Dès qu'un lot a changé de mains, ou a plusieurs titulaires, chacun de ses appels dit à qui il est
    adressé. Les titulaires du lot de ce côté de la vente le lisent, ainsi que les titres qui tiennent
    ou contrôlent les comptes. Après une vente, l'autre partie ne le lit pas.
  - **Lot sans titulaire.** L'appel part pour les autres lots, après avertissement qui nomme ce lot. Sa part
    reste « à appeler » : ni due, ni comptée dans les soldes. Un titulaire inscrit, Bruno l'appelle, à la
    date de cet envoi. Si C2 n'a pas de titulaire, un trimestre de 3 150,00 € part pour 2 677,50 €, et
    472,50 € restent à appeler. (Décidé par délégation du PO)
  - **Budget pas encore voté.** L'appel part après avertissement, et l'avis porte « budget non voté ». La
    clôture corrige l'écart. Un trimestre appelé sur 12 000,00 € demande 480,00 € à A2, hors réserve. Le
    budget voté est de 11 400,00 €, soit 456,00 € : les 24,00 € de trop reviennent à la clôture. (Décidé par
    délégation du PO)
  - **Acte modificatif attendu.** Une décision votée change les quotités ou la répartition des charges, et
    l'acte n'est pas encore inscrit : l'appel part après avertissement. Il se calcule sur l'acte inscrit, et
    l'écran montre la décision « votée, en attente de l'acte » (FR-012). La décision lie peut-être déjà les
    copropriétaires (section 12, question 52). (Décidé par délégation du PO, à confirmer par un juriste)
  - Une correction confirmée des premiers titulaires fait passer les appels à la bonne personne (FR-043).
  - Personne ne reçoit le total comme somme due.
- **Tests** :
  - `@happy` : appel trimestriel ; appel d'Omar renvoyé sur le nouveau compte ; quotités changées par un
    vote, acte pas encore inscrit : l'appel part après avertissement, les montants suivent l'acte inscrit ;
    budget pas encore voté : l'appel de 480,00 € part après avertissement, l'avis dit « budget non voté » ;
    C2 sans titulaire : 2 677,50 € partent après avertissement, 472,50 € restent « à appeler ».
  - `@negative` : appel sans compte inscrit pour l'ACP, refusé et aucun ne part (cas 4) ; mois déjà appelé,
    refusé ; appel envoyé par Nadia, refusé (cas 1) ; renvoi d'un appel soldé, d'un appel déjà renvoyé, ou
    dont le compte sert encore, refusé.
  - `@edge` : budget de 12 000,01 € et 600,00 € de réserve : les quatre appels font 12 000,01 € et 600,00 €,
    ni plus ni moins, et au quatrième A1 a 480,01 €, A2 480,00 € ; juillet à septembre appelé en dernier,
    c'est cet appel qui fait 3 000,01 € ; lot vendu entre deux appels, le premier reste à Nadia et le second
    est à Ida ; usufruit, un seul appel, au nom du mandataire ou du premier inscrit, et chaque titulaire est
    averti et le lit ; C2 en indivision sans mandataire, un seul appel de 472,50 €, au nom d'Ève, et non
    deux de 236,25 € ; appel envoyé pendant les sept jours d'un nouveau compte, il porte l'ancien ; renvoi
    refusé au sixième jour, accepté au septième ; appel de Nadia renvoyé pour 25,00 €, qui garde son rang ;
    elle paie avec l'ancienne communication, son lot est reconnu ; acte modificatif en effet, l'appel
    suivant ne montre plus l'avertissement ; décision votée qui ne touche ni quotités, ni répartition, aucun
    avertissement ; budget voté à 11 400,00 € après l'appel, la clôture rend 24,00 € à A2 ; C2 reçoit un
    titulaire, les 472,50 € sont appelés ce jour-là, une seule fois ; budget non voté et lot sans titulaire,
    un seul avertissement dit les deux faits.
  - `@security` : Nadia ne voit pas l'appel d'Omar ; elle lit le compte de l'ACP, jamais l'IBAN d'un
    fournisseur ; un renvoi sans le pouvoir d'appeler est refusé, et aucun ne part sans annonce ; la trace
    de l'avertissement ne se modifie ni ne se supprime.

#### FR-034 : Constater les paiements reçus
- **En tant que** comptable, **je veux** inscrire un paiement reçu, **afin que** les
  soldes soient à jour.
- **Règles** : C1, C15, C16, C19, A2. **Loi** : 3.89 § 5, 15°, 5.208 à 5.210. **Brief** : capacité 5.
- **Critères** :
  - Un paiement partiel laisse un solde exact. Un trop-perçu devient un avoir.
  - Deux paiements de même lot, même date et même montant : le second est accepté et signalé.
  - Le solde se recalcule à la main : départ, plus payé, moins appelé.
  - Un appel va à l'exercice de son budget, une charge à celui de sa date, un paiement à celui du jour où il
    est fait. Un exercice clos ne se rouvre pas et ne reçoit plus rien : ce qui arrive après va sur le plus
    ancien exercice encore ouvert. (Gardé par le PO le 2026-12-26, à confirmer par un comptable)
  - **La dette choisie.** En payant, Nadia peut dire quelle dette elle éteint. Son choix est suivi, sauf
    s'il est contraire à la loi ou à un contrat. (Loi, 5.208) Qui inscrit le paiement note ce choix en même
    temps. La communication du lot, seule, n'est pas un choix. La dette choisie est encore due, de ce lot et
    de ce titulaire : éteinte ou d'un autre lot, elle est refusée. Si le paiement la dépasse, le reste suit
    l'ordre sans choix. (Décidé par délégation du PO)
  - **Sans choix**, l'ordre légal s'applique. (Loi, 5.209) KoproGo ne mesure pas l'intérêt à éteindre une
    dette : il éteint d'abord la dette échue la plus ancienne. Un appel est une seule dette, le roulement
    avant la réserve. Un solde de départ dû est la dette la plus ancienne. Un avoir s'impute dans le même
    ordre. KoproGo ne calcule aucun intérêt de retard. (Décidé par délégation du PO, à confirmer par un
    comptable)
  - L'argent d'un assureur, de la banque ou d'un locataire s'encaisse sans lot, avec son payeur
    et sa nature. Il ne change le solde de personne. (Décidé par délégation du PO)

    | Aux Tilleuls, en € | Trésorerie | Dû par les lots | Roulement | Réserve | Égalité |
    |---|---|---|---|---|---|
    | Appel d'avril à juin envoyé, une facture payée | 14 874,99 | 3 175,00 | 5 899,99 | 12 150,00 | 18 049,99 |
    | Nadia paie 504,00 | 15 378,99 | 2 671,00 | 5 899,99 | 12 150,00 | 18 049,99 |
    | L'assureur verse 350,00 au roulement | 15 728,99 | 2 671,00 | 6 249,99 | 12 150,00 | 18 399,99 |
    | La banque verse 12,34 d'intérêt sur la réserve | 15 741,33 | 2 671,00 | 6 249,99 | 12 162,34 | 18 412,33 |

    Trésorerie et sommes dues font toujours les deux fonds, car l'ACP ne doit rien ici.
  - Nadia devait 25,00 € au départ, puis 504,00 € d'appel. Elle paie 504,00 € sans rien choisir : ils
    éteignent les 25,00 €, puis 479,00 € du roulement de l'appel. Il reste 25,00 € : 1,00 € de roulement et
    24,00 € de réserve. Rien n'est à virer à la réserve tant que ces 24,00 € ne sont pas payés.
  - Si Nadia écrit que ces 504,00 € paient l'appel, l'appel est soldé, réserve comprise, et les 25,00 € de
    départ restent dus. Son solde est le même : 25,00 € à payer. (Décidé par délégation du PO, à confirmer
    par un comptable)
  - Une somme due à l'ACP avant KoproGo par un tiers, par exemple 200,00 €, s'encaisse de même :
    la trésorerie monte de 200,00 €, la créance baisse d'autant, les fonds ne bougent pas.
  - Lin loue le jardin de l'ACP : ce loyer s'encaisse sans lot, Lin comme payeur. Il n'éteint pas
    ses appels. (Décidé par délégation du PO, à confirmer par un comptable) Dès que l'argent n'est
    pas la part d'un lot, le payeur est nommé : un tiers par son nom, Lin par son identifiant.
  - Dès qu'un lot a changé de mains, chacun de ses paiements et remboursements dit à qui il
    appartient, même ceux d'avant l'acte. L'acte n'en déplace aucun. Pour un lot à plusieurs
    titulaires, usufruit compris, ils suivent la même règle que l'appel (FR-033) : elle dit au nom de
    qui, pas qui doit la somme. (Décidé par délégation du PO, à confirmer par un juriste)
  - Paul paie 600,00 € pour un appel de 504,00 € : son avoir est de 96,00 €. Bruno peut le rembourser, sur
    pièce, au compte d'où l'argent est venu. Sinon, l'appel suivant de 504,00 € ne laisse que 408,00 € à
    payer. (Décidé par délégation du PO, à confirmer par un comptable)

    | En €, après le paiement de Nadia | Trésorerie | Dû par les lots, avoirs déduits | Roulement | Réserve | Égalité |
    |---|---|---|---|---|---|
    | Avant | 15 378,99 | 2 671,00 | 5 899,99 | 12 150,00 | 18 049,99 |
    | Paul paie 600,00 | 15 978,99 | 2 071,00 | 5 899,99 | 12 150,00 | 18 049,99 |
    | Bruno rembourse 96,00 | 15 882,99 | 2 167,00 | 5 899,99 | 12 150,00 | 18 049,99 |
  - Rembourser un avoir est un geste sensible : Bruno donne un code de moins de quinze minutes. (Gardé par
    le PO le 2026-12-26) Le conseil voit ce remboursement dans les comptes, avec le lot, sans le compte de
    Paul. (Décidé par délégation du PO)
  - **Plus que l'avoir.** Le remboursement s'inscrit après avertissement, et le surplus devient une dette de
    la personne. Ida a un avoir de 529,00 €. Remboursée de 600,00 €, elle doit 71,00 €. La trésorerie baisse
    de 600,00 €, et ce que doivent les lots monte d'autant. (Décidé par délégation du PO, à confirmer par un
    comptable)
  - **Vers un autre compte**, il faut une demande écrite de Paul. Bruno la confirme avec Paul par un autre
    moyen que celui de la demande, et avec des coordonnées connues avant elle. La demande est la pièce, ou
    lui est jointe. Bruno déclare avoir confirmé, et quand. (Gardé par le PO le 2026-12-26) Si la demande et
    sa confirmation manquent toutes les deux, un seul refus nomme les deux. (Décidé par délégation du PO)
    - Le conseil voit « autre compte » et le lot. (Décidé par délégation du PO)
    - Compte d'origine inconnu ou fermé, ou paiement en espèces : la même demande confirmée suffit. (Décidé
      par délégation du PO)
  - Paul est prévenu chaque fois qu'un avoir lui est rendu : sur le compte d'où l'argent est venu, sur un
    autre compte ou en espèces. L'annonce dit lequel des trois, sans montant ni IBAN (FR-046). (Gardé par le
    PO le 2026-12-26)
  - **La pièce de remboursement.** Bruno la dépose avec la nature « remboursement », quel que soit le compte
    dit, et en espèces aussi. La demande écrite de Paul a la même nature. Un remboursement ne cite que des
    pièces de cette nature, et aucun autre acte n'en cite une. Bruno la lit, puis Paul une fois l'avoir
    rendu. Ni le conseil, ni le commissaire, ni le comptable externe ne l'ouvrent. Là où le remboursement se
    lit, ils lisent à sa place « Cette pièce est privée. Votre titre ne l'ouvre pas. » Le lien direct leur
    répond comme pour une pièce inconnue (FR-035, FR-040). (Décidé par délégation du PO) Sa lecture par Paul
    est gardée par le PO le 2026-12-26.
  - **Personne effacée** : son avoir se rembourse encore, aux mêmes conditions. Le remboursement garde son
    identifiant et rien ne s'écrit sur sa fiche (FR-045). (Décidé par délégation du PO) Sans adresse ni
    courriel, l'annonce ne lui part pas. (Déduit de A5)
  - **Somme due sans appel.** Un solde de départ, un écart de clôture, le roulement appelé à l'acheteur ou
    une ligne d'écriture corrective (FR-035) se paie tout de suite. La part montre le compte de roulement de
    l'ACP et une communication propre au lot et à son titulaire. Aucune date limite n'est inventée. Pas
    payée avant, elle apparaît à part dans l'appel suivant, jamais fondue dans son montant, jamais comptée
    deux fois. L'ordre des dettes ne change pas. (Décidé par délégation du PO, à confirmer par un comptable)
  - **Total dû.** L'écran peut montrer un seul montant pour toute l'ACP, « dû par les lots, avoirs
    déduits », à côté de la part du lecteur, à qui lit déjà les totaux. Il ne dit ni combien de lots
    doivent, ni lesquels, ni depuis quand. Aucun filtre, tri ou découpage ne s'y applique. (Décidé par
    délégation du PO)
  - Un paiement inscrit au mauvais nom ou au mauvais lot se contre-passe, puis s'inscrit de nouveau au bon.
    Les deux lignes restent visibles : celle qui annule cite le paiement d'origine et porte son motif, ou
    « motif non donné ». Le copropriétaire au nom de qui le paiement était inscrit en est prévenu, même s'il
    n'a plus de lot. Le courriel ne dit pas le montant. Un payeur sans fiche n'est pas prévenu (FR-046).
    (Décidé par délégation du PO)
  - Une personne remplacée par une correction des premiers titulaires garde ce qu'elle a payé, et peut en
    être remboursée (FR-043). Avant de rembourser, Bruno regarde de quel compte l'argent est venu : s'il
    venait de la bonne personne, il contre-passe le paiement et l'inscrit à son nom. (Décidé par
    délégation du PO)
- **Tests** :
  - `@happy` : paiement exact, avec la communication de l'appel ; paiement partiel de Nadia ; indemnité
    d'assurance sans lot ; loyer payé par Lin ; avoir de Paul remboursé ; paiement de Nadia contre-passé,
    elle en est prévenue ; avoir de Paul rendu sur le compte d'où l'argent est venu, sur un autre compte,
    demande confirmée le 3 mai, puis en espèces : Paul est prévenu les trois fois ; Paul ouvre la pièce de
    son remboursement ; Nadia paie ses 25,00 € de départ avant tout appel, avec leur propre communication ;
    Nadia choisit de payer l'appel, Karim note ce choix avec le paiement : l'appel est soldé et les 25,00 €
    restent dus ; Ida, avoir de 529,00 €, remboursée de 600,00 € après avertissement : elle doit 71,00 €.
  - `@negative` : montant nul, date future ; argent sans lot, sans payeur ou sans nature ; lot et payeur
    ensemble ; remboursement sans pièce, refusé (cas 5), ou sans IBAN pour un virement, refusé (cas 4) ;
    autre compte sans demande écrite, ou sans confirmation déclarée et datée, refusé et rien ne part ; sans
    l'une ni l'autre, un seul refus nomme les deux ; paiement déjà annulé, annulé une seconde fois, refusé ;
    remboursement ou demande écrite qui cite une facture, refusé et rien ne part ; facture encodée avec une
    pièce de remboursement, refusée comme avec une pièce inconnue ; choix d'une dette déjà éteinte, ou d'un
    autre lot que celui du paiement, refusé et rien n'est inscrit.
  - `@edge` : même paiement encodé deux fois, signalé ; paiement mal attribué, corrigé par contre-passation,
    qui refait l'ordre des dettes éteintes ; un avoir s'impute sur l'appel suivant ; l'avoir exact est
    remboursé sans avertissement, un centime de plus, après avertissement, et la personne doit 0,01 € ;
    après la vente du 15 juin, le paiement de Nadia du 12 avril porte son nom ; un paiement du 10 juin
    encodé le 20, sans titulaire, est à Nadia ; un appel envoyé entre-temps réduit l'avoir : le
    remboursement du montant d'avant demande l'avertissement, qui montre l'avoir du moment ; paiement annulé
    sans motif, « motif non donné » ; Nadia, effacée, avait un avoir : Bruno le rembourse, et sa fiche reste
    effacée ; Ida, remplacée sur A2 par une correction, est remboursée de ses 529,00 € ; paiement de Nadia
    contre-passé après la vente de son seul lot, elle en est prévenue ; indemnité de l'assureur, qui n'a pas
    de fiche, contre-passée : personne n'est prévenu ; paiement d'origine en espèces, la demande confirmée
    suffit ; 25,00 € de départ pas payés, l'appel suivant montre 504,00 € et, à part, 25,00 € ; payés avant,
    il ne les montre plus ; communication de l'appel sans autre mot, ce n'est pas un choix : la dette la
    plus ancienne s'éteint d'abord ; paiement plus grand que la dette choisie, le reste suit l'ordre sans
    choix ; paiement contre-passé, puis inscrit de nouveau, le choix se note de nouveau.
  - `@security` : le solde d'un autre reste caché, sauf aux titres qui tiennent ou contrôlent les comptes ;
    Anne, qui encode, ne rembourse pas ; sans syndic, aucun remboursement ; avec un code de plus de quinze
    minutes, non plus ; l'IBAN de Paul ne sort ni à l'écran d'un autre, ni dans l'export ; le courriel d'un
    paiement contre-passé ne dit aucun montant, et ni Lin ni Ida n'en sont prévenues ; le conseil lit
    « autre compte » et le lot ; Lin, commissaire, et Karim, comptable externe, n'ouvrent aucune pièce de
    remboursement, compte d'origine, autre compte ou espèces, ni par la liste, ni par un lien direct, qui
    répond comme pour une pièce inconnue ; sur ce remboursement, chacun des deux lit « Cette pièce est
    privée. Votre titre ne l'ouvre pas. » ; Paul n'ouvre pas celle d'un autre, même comme membre du
    conseil : il lit le même texte, mot pour mot, et le lien direct lui répond de même ; Claire, syndic
    suivante, l'ouvre ; l'annonce à Paul ne dit ni montant, ni IBAN ; Nadia lit le total dû par les lots et
    son propre solde, aucun autre ; le choix de Nadia ne se lit que chez Nadia et chez qui tient ou contrôle
    les comptes.

#### FR-035 : Rendre les comptes
- **En tant que** commissaire aux comptes, **je veux** un état simplifié complet,
  **afin de** contrôler avant l'assemblée.
- **Règles** : A1, A3, C1, C8, C9, C13, C14, C15, C16, C17, C19, C20, M9, M22. **Loi** : 3.89 § 5, 15°, 3.90
  § 4, 3.91. **Brief** : capacité 5.
- **Critères** :
  - L'état montre recettes et dépenses, trésorerie, mouvements en espèces et en compte,
    les deux fonds, créances et dettes de chacun.
    - Exemple, si Paul paie ses 600,00 € en espèces (FR-034) : 600,00 € en espèces et 15 378,99 € en compte,
      soit 15 978,99 € de trésorerie ; 5 899,99 € de roulement et 12 150,00 € de réserve ; 2 167,00 € dus
      par les lots et 96,00 € d'avoir pour Paul ; aucune dette. Lin lit chacun de ces montants. (Loi, 3.89 §
      5, 15°)
  - Il s'exporte en entier, dans un format ouvert, pour changer d'outil. Chaque mouvement y
    garde son origine : lot, charge, appel, nature, fondement. (Décidé par délégation du PO)
  - Le conseil, le commissaire et le comptable externe lisent les pièces des comptes, relevés bancaires
    compris. (Gardé par le PO le 2026-12-26, à confirmer par un comptable et par un juriste) Celles de
    nature « remboursement » leur sont fermées (FR-034). Le commissaire et le comptable externe en lisent le
    montant, la date, le libellé et qu'une pièce existe. Pour un autre compte, ils lisent aussi que la
    demande écrite a été confirmée. (Décidé par délégation du PO, à confirmer par un comptable) À la place
    de la pièce, tous trois lisent « Cette pièce est privée. Votre titre ne l'ouvre pas. » (FR-040). (Décidé
    par délégation du PO)
  - L'export dit qu'une pièce de remboursement existe, sans son contenu. (Décidé par délégation du PO)
  - Trésorerie et sommes dues à l'ACP égalent les deux fonds et les dettes, à toute date. Les dettes
    sont celles de la reprise et les charges validées, pas encore payées.
  - L'état montre à part le roulement permanent et les frais extraordinaires pas encore terminés.
    Tout le monde les lit comme les autres totaux. (Décidé par délégation du PO)
  - Entre la fin d'un exercice et sa clôture, deux exercices sont ouverts. L'écran dit dans lequel on
    est, et rappelle celui qui reste à clore. Les exercices se closent dans l'ordre.
  - Le commissaire dépose son rapport, l'assemblée approuve, l'exercice se ferme. Chacun se
    voit rendre ou réclamer l'écart entre ses appels ordinaires hors réserve et sa part des charges
    ordinaires validées, prises sur le roulement, payées ou non. Cet écart entre dans son solde le
    jour de la clôture, pas avant. (Décidé par délégation du PO, à confirmer par un comptable)
  - Exemple à part, avec l'année entière : 12 000,00 € appelés hors réserve et 600,00 € pour la
    réserve, 11 000,00 € de charges, tout est payé. La clôture rend 1 000,00 € aux lots, et le
    roulement revient à ses 3 000,00 €.

    | En €, exercice 2027 entier | Trésorerie | Dû par les lots, avoirs déduits | Roulement | Réserve | Égalité |
    |---|---|---|---|---|---|
    | Avant la clôture | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 16 600,00 |
    | Après la clôture | 16 600,00 | -1 000,00 | 3 000,00 | 12 600,00 | 15 600,00 |
    | Bruno rembourse à Nadia ses 164,38 (FR-043) | 16 435,62 | -835,62 | 3 000,00 | 12 600,00 | 15 600,00 |
  - Une facture validée et impayée n'empêche pas de clore. Même année, avec 600,00 € encore dus au 31
    décembre. (Décidé par délégation du PO, à confirmer par un comptable)

    | En € | Trésorerie | Dû par les lots, avoirs déduits | Roulement | Réserve | Dettes | Égalité |
    |---|---|---|---|---|---|---|
    | Avant la validation de la facture | 17 200,00 | 0,00 | 4 600,00 | 12 600,00 | 0,00 | 17 200,00 |
    | 31 décembre, validée, impayée | 17 200,00 | 0,00 | 4 000,00 | 12 600,00 | 600,00 | 17 200,00 |
    | Clôture le 15 mars 2028 | 17 200,00 | -1 000,00 | 3 000,00 | 12 600,00 | 600,00 | 16 200,00 |
    | Payée le 20 mars 2028 | 16 600,00 | -1 000,00 | 3 000,00 | 12 600,00 | 0,00 | 15 600,00 |

    La clôture rend 1 000,00 €, jamais 1 600,00 €. Le paiement de mars va à l'exercice 2028.
  - **Clore avec un acte en attente.** L'exercice se clôt après avertissement, qui donne en une seule liste
    ce qui attend. (Décidé par délégation du PO, à confirmer par un comptable)
    - Un brouillon de facture : validé ensuite, il va au plus ancien exercice ouvert.
    - Une vente à confirmer, nommée par son lot et ses dates, si son acte ou sa jouissance tombe dans cet
      exercice ou avant, ou si son acte tombe au plus tard le jour de la clôture. Elle suit ensuite « Acte
      appris après une clôture » (FR-043).
    - Une correction des premiers titulaires, ou d'une vente confirmée, nommée par son lot. La première se
      marque alors « à refaire », la seconde peut encore se confirmer (FR-043).
    - Après cette clôture, une écriture corrective remet chacun au solde qu'il aurait eu.
  - Seul un constat inscrit entre dans cette liste. Une vente constatée ensuite suit « Acte appris après une
    clôture » (FR-043). (Décidé par délégation du PO)
  - Sans reprise inscrite, aucun exercice ne se clôt. Le refus dit d'inscrire la reprise, même à zéro
    (FR-016) : après la clôture, elle ne pourrait plus s'inscrire (cas 4). (Décidé par délégation du PO)
  - Une note de crédit ou une charge tardive sur un exercice clos entre dans l'écart du plus ancien exercice
    ouvert. La note va à qui avait porté la charge, écriture corrective comprise (FR-032). (Décidé par
    délégation du PO, à confirmer par un comptable)
  - **Écriture corrective.** Une erreur découverte après une clôture ne rouvre pas l'exercice. Une écriture
    s'ajoute dans le plus ancien exercice ouvert, personne par personne, et cite l'erreur d'origine. Les cas
    sont dans la section 3. (PO, 2026-12-27, à confirmer par un comptable)
    - **Qui** : KoproGo calcule, personne ne saisit de montant. Pour une vente ou des titulaires, Bruno
      constate et Sofia confirme (FR-043). Pour des quotités, Sofia écrit l'acte corrigé et Rosa le valide
      (FR-012). L'écriture naît de cette confirmation. Pour l'issue d'un procès, elle naît de l'inscription
      du jugement, de celui qui le corrige, ou du litige qui en remplace un autre, pour corriger le rôle de
      l'ACP ou la partie adverse, ou pour lier ou retirer une charge (FR-027). Inscrit par un syndic partie
      au procès, le jugement compte au jour de l'accord (FR-027). Qui confirme lit la pièce, les personnes
      et les dates, jamais les montants. (Décidé par délégation du PO)
    - **Calcul** : pour chaque exercice clos, ce que chacun aurait porté avec les bonnes données, moins ce
      que les comptes lui ont laissé : charges, frais extraordinaires et part de réserve. Le roulement d'une
      vente se recalcule aussi si sa date change. Rien ne remonte avant la reprise. (Décidé par délégation
      du PO, à confirmer par un comptable)
    - **Effet** : une ligne par personne et par lot. Les lignes font zéro ensemble, au centime. Seuls les
      soldes changent : ni la trésorerie, ni le roulement, ni la réserve. Une ligne en moins est une somme
      due sans appel (FR-034). Une ligne en plus se déduit de ce que la personne doit, et le reste est un
      avoir. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Vendeur parti** : sa ligne entre dans son solde, et se lit dans son décompte. On rembourse Nadia, ou
      on lui réclame, sans passer par Ida. Une fiche effacée garde sa ligne, sous son identifiant. (Décidé
      par délégation du PO, à confirmer par un comptable)
    - **Prévenir** : chaque personne qui a une ligne est prévenue (FR-046). Elle lit l'exercice, l'erreur
      citée et sa ligne, jamais celle d'une autre. (Décidé par délégation du PO) Pour un procès, l'écriture
      ne montre pas la charge liée à qui ne peut pas lire ce lien. (Déduit du modèle, C15)
    - **Écriture fausse** : elle reste. Une nouvelle correction, par le même chemin, en ajoute une autre qui
      la cite. (Décidé par délégation du PO)
    - **Quand elle ne naît pas** : l'erreur ne touche aucun exercice clos, ou seuls des droits étaient faux
      et la personne à qui les appels s'adressent reste titulaire. Dans ce second cas, aucun montant ne
      bouge. (Décidé par délégation du PO)
  - Les frais extraordinaires pris sur le roulement ont leur propre écart, par budget extraordinaire
    ou par décision. À la clôture, Bruno cite ceux qui sont terminés. Les autres restent dans le
    roulement, comme une avance. Un surplus revient à ceux qui ont été appelés, en proportion. Un
    manque est demandé à qui porterait un appel ce jour-là. (Décidé par délégation du PO, à confirmer
    par un comptable) Exemple : 10 000,00 € de toiture appelés, rien d'autre n'est montré.

    | En € | Trésorerie | Dû par les lots | Roulement | Réserve | Dettes | Égalité |
    |---|---|---|---|---|---|---|
    | Travaux appelés | 15 000,00 | 10 000,00 | 13 000,00 | 12 000,00 | 0,00 | 25 000,00 |
    | Appels payés | 25 000,00 | 0,00 | 13 000,00 | 12 000,00 | 0,00 | 25 000,00 |
    | Facture validée | 25 000,00 | 0,00 | 3 000,00 | 12 000,00 | 10 000,00 | 25 000,00 |
    | Facture payée, puis clôture | 15 000,00 | 0,00 | 3 000,00 | 12 000,00 | 0,00 | 15 000,00 |
  - Une charge fondée sur un acte conservatoire ou un jugement, ou sans fondement, a sa propre ligne. Son
    écart se fait seul, à la clôture de son exercice. (Décidé par délégation du PO, à confirmer par un
    comptable)
  - Les rapports déposés se lisent avec les comptes de l'exercice : qui, quand, quel avis.
- **Tests** :
  - `@happy` : exercice complet approuvé, 1 000,00 € rendus aux lots ; Paul a payé 600,00 € en espèces : Lin
    lit 600,00 € en espèces, 15 378,99 € en compte, 2 167,00 € dus par les lots et 96,00 € d'avoir ; export
    dont chaque ligne dit son origine ; toiture terminée à 10 000,00 €, son écart est nul ; vente apprise
    après la clôture de 2027, l'écriture corrective s'ajoute en 2028, Nadia et Ida lisent chacune leur
    ligne, et le montant de chaque fonds ne bouge pas ; clôture de 2027, le 15 mars 2028, avec un brouillon,
    la vente du 15 juin 2027 et une correction en attente : un seul avertissement les liste, Bruno continue,
    l'exercice est clos ; la vente confirmée ensuite, l'écriture corrective donne à Nadia et à Ida les
    soldes qu'elles auraient eus.
  - `@negative` : clôture de 2028 avant celle de 2027, refusée (cas 4) ; clôture sans reprise inscrite,
    refusée (cas 4) ; travaux terminés qui citent un budget ordinaire, un budget d'une autre ACP ou des
    travaux déjà terminés, refusés ; facture inscrite dans un exercice clos, refusée : il ne se rouvre pas
    (cas 2) ; écriture corrective envoyée à la main, par Bruno ou par Karim, refusée (cas 5) ; clôture faite
    par Karim, refusée (cas 1).
  - `@edge` : 12 000,00 € appelés et 12 000,00 € de charges, l'écart est nul et le roulement ne bouge pas ;
    12 500,00 € de charges, A2 doit 80,00 € ; facture de 600,00 € impayée à la clôture, payée ensuite : la
    clôture rend 1 000,00 €, puis le paiement ne change ni un fonds, ni un solde ; la même payée le 10
    janvier, avant la clôture : même dernier état ; facture datée de décembre 2027, encodée après la
    clôture : elle est sur 2028 ; toiture appelée en 2027 et facturée en 2028 : la clôture de 2027 n'en rend
    rien, celle de 2028 fait son écart ; toiture à 9 500,00 €, A2 reçoit 80,00 € ; à 10 500,00 €, A2 doit
    80,00 € ; chaudière réparée sur acte conservatoire pour 500,00 € sans aucun appel, A2 doit 80,00 € à la
    clôture ; l'ACP atteint vingt lots en cours d'exercice, il se termine en régime simplifié et aucun autre
    ne s'ouvre ; le 15 mars 2028, l'avertissement nomme aussi la vente dont la jouissance est le 1er
    décembre 2027 et l'acte le 15 janvier 2028, et celle dont l'acte est le 15 février 2028 ; il ne nomme
    pas celle dont l'acte et la jouissance sont le 16 mars 2028 ; la vente confirmée, ou son constat
    remplacé par un constat sans suite, la même clôture passe sans avertissement ; brouillon validé après la
    clôture, il est sur 2028 ; clôture et constat envoyés en même temps, un seul passe d'abord : si c'est le
    constat, la clôture montre l'avertissement avant de passer, si c'est la clôture, le constat est inscrit
    et 2027 ne change plus ; reprise inscrite à zéro, puis la même clôture passe ; note de 500,00 € sur
    2027, inscrite en 2028 : la clôture de 2028 la rend à qui avait porté la charge, et 2027 ne change pas ;
    deux exercices clos, une écriture par exercice, dans le même exercice ouvert ; écriture fausse, une
    seconde la cite et les deux se lisent ; ligne en plus pour une personne qui doit déjà, sa dette baisse
    d'abord ; Nadia, effacée, a une ligne en plus : elle garde son identifiant et se rembourse ; correction
    sans effet sur un exercice clos, aucune ligne ; procès gagné par Nadia après la clôture de 2027 :
    l'écriture naît de l'inscription du jugement, et ses lignes font zéro ensemble (FR-027) ; ce jugement
    corrigé, une seconde écriture la cite ; corrigé par « Ce jugement ne change rien à la demande de
    départ », sans issue d'avant : cette seconde écriture demande 160,00 € à A2 et rend 30,48 € à A1 ;
    pourvoi rejeté inscrit après la clôture, avec cette même réponse : aucune écriture ; charge de 2027 liée
    ensuite à un litige déjà gagné : l'écriture naît du litige remplacé, 160,00 € pour A2, et ses lignes
    font zéro ; l'ACP a attaqué Nadia et perdu, 2027 est clos, puis le rôle de l'ACP, mal inscrit, est
    corrigé : l'écriture naît du second litige, 160,00 € pour A2 et -30,48 € pour A1, et ses lignes font
    zéro ; jugement « fondée » inscrit par Bruno, syndic et demandeur, le 10 mars 2028, exercice 2027 clos
    le 15 : aucune écriture avant l'accord de Rosa, le 24, puis une seule, de 190,00 € pour Bruno, dont les
    lignes font zéro.
  - `@security` : le conseil et le commissaire lisent les pièces que leur titre ouvre (FR-034, FR-040) et
    n'écrivent que leur rapport ; le syndic n'en dépose pas ; Lin, commissaire, lit les 96,00 € rendus à
    Paul sur un autre compte et la demande confirmée le 3 mai, sans ouvrir la pièce ; à sa place, il lit
    « Cette pièce est privée. Votre titre ne l'ouvre pas. » ; il lit de même les 529,00 € rendus à Ida sur
    le compte d'où l'argent est venu ; l'export ne contient aucune pièce de remboursement ; Ida ne lit pas
    la ligne de Nadia, ni Nadia celle d'Ida ; Sofia et Rosa, qui confirment, ne lisent aucun montant ; une
    écriture corrective ne se modifie ni ne se supprime ; écriture née du procès gagné : Nadia lit
    l'exercice 2027, l'issue du procès et sa ligne de 160,00 €, sans la charge liée, et Karim ne lit pas non
    plus cette charge.

#### FR-036 : Inscrire un contrat
- **En tant que** syndic, **je veux** inscrire les contrats de l'ACP, **afin de**
  rattacher les factures et de montrer les liens d'intérêt.
- **Règles** : A2, A8, C6, C11, C12, C18, G22, M12, M13. **Loi** : 3.89 § 1 et § 5, 8° et 11° à 13°.
  **Brief** : capacité 5.
- **Critères** :
  - Au-dessus du seuil voté, le contrat cite plusieurs devis et leur cahier des charges. Avec un seul devis,
    l'écran demande pourquoi, et tous les copropriétaires le lisent. Sans motif, le contrat s'inscrit après
    avertissement, et tous lisent « motif non donné ». (Décidé par le PO le 2026-12-28) Sans cahier des
    charges, il s'inscrit de même, et tous lisent « sans cahier des charges ». (Décidé par délégation du PO)
  - Le contrat du syndic liste forfait et suppléments, avec la preuve de son assurance. Une prestation qui
    n'y est pas donne un avertissement à la validation de sa facture (FR-032).
  - Chaque contrat régulier reçoit une évaluation, jointe à l'assemblée ordinaire.
  - Un contrat avec un proche du syndic cite la décision qui l'autorise. Sans elle, il s'inscrit après
    avertissement, et tous lisent « sans accord de l'assemblée ». (Décidé par délégation du PO)
  - Un contrat plus long que le mandat demande une décision expresse. Sans elle, il s'inscrit après
    avertissement. (Décidé par délégation du PO)
  - Une décision d'avant l'inscription de l'ACP est acceptée avec son PV, et affichée comme antérieure. Tous
    les copropriétaires en sont prévenus. Une décision d'une assemblée tenue hors de KoproGo après
    l'inscription se cite après avertissement, avec sa marque et l'annonce à tous (FR-030).
  - Tout copropriétaire lit les contrats.
  - Un contrat mal saisi se corrige par un nouveau, qui le remplace, avec sa pièce. Sans motif, « motif non
    donné ». L'ancien reste lisible. Une facture ne s'y inscrit plus qu'après avertissement (FR-032). Les
    charges déjà validées restent. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : contrat d'entretien d'un an ; contrat fondé sur une décision antérieure, annoncé à tous ;
    contrat remplacé, la charge suivante cite le nouveau ; contrat avec un proche de Bruno, sans décision,
    inscrit après avertissement, « sans accord de l'assemblée » ; contrat fondé sur une assemblée tenue hors
    de KoproGo après l'inscription, inscrit après avertissement, marqué et annoncé à tous ; un seul devis
    au-dessus du seuil, sans motif ni cahier des charges, inscrit après un seul avertissement, et Nadia lit
    les deux mentions ; un seul devis avec son cahier des charges, sans motif : inscrit après avertissement,
    et Nadia lit « motif non donné ».
  - `@negative` : contrat qui cite une décision d'une autre ACP, ou une décision annulée, refusé et rien
    n'est inscrit (cas 4) ; contrat inscrit par Paul, membre du conseil, refusé (cas 1) ; contrat déjà
    remplacé, remplacé une seconde fois, refusé (cas 2) ; motif ajouté après coup sur le contrat inscrit,
    refusé (cas 2) : un nouveau contrat le remplace.
  - `@edge` : fin du contrat le jour de la fin du mandat, inscrit sans avertissement, le lendemain, après
    avertissement ; un seul devis avec son motif et son cahier des charges, aucun avertissement ; Bruno
    renonce devant l'avertissement du motif, rien n'est inscrit ; montant égal au seuil, un devis suffit ;
    remplacement sans motif, « motif non donné », une ligne sous le champ ; charge validée sous l'ancien
    contrat, elle reste telle quelle.
  - `@security` : la décision citée doit être de la même ACP, et non annulée ; une décision datée d'après
    l'inscription ne se montre jamais comme antérieure ; les mentions « sans accord de l'assemblée » et
    « motif non donné » ne s'effacent pas ; la trace de l'avertissement ne se modifie ni ne se supprime.

### Module : Dossier

#### FR-040 : Garder les pièces
- **En tant que** copropriétaire, **je veux** lire les pièces de l'ACP, **afin de**
  vérifier par moi-même.
- **Règles** : A1, A3, C15, M5, M6, S1, T9, T10. **Loi** : 3.89 § 5, 9°, 3.90 § 4. **Brief** : capacité 3.
- **Critères** :
  - Une pièce est soit commune, soit privée. Une pièce privée dit qui peut la lire.
  - **Pièce d'un litige** (FR-027). Faite pour un litige, elle se dépose privée. Déjà commune et citée par
    un litige, elle reste lisible par tous : seul son lien avec le litige est caché à la partie adverse. La
    pièce d'une charge suit la même règle. Le lien entre une charge et un litige est caché dans les deux
    sens, à la partie adverse et au comptable externe (FR-027). (Décidé par délégation du PO)
  - **Facture d'un procès.** Le comptable externe la lit, parce qu'elle est une pièce des comptes. Il ne lit
    ni le litige, ni le lien, ni la correspondance avec l'avocat. (Déduit du modèle, T9) S'il est lui-même
    la partie adverse, elle lui est fermée. (Déduit du modèle, C15)
  - **Lettre de démission et acte de décès d'un syndic.** Ces deux pièces sont toujours privées, avant comme
    après la fin du mandat. (Décidé par délégation du PO) Les lisent seulement :
    - la personne qui l'a déposée, et la personne syndic pour sa propre lettre, tant qu'un titre ou la
      lecture de 90 jours leur ouvre l'ACP (FR-042) ; (Décidé par délégation du PO)
    - l'administratrice qui peut confirmer cette fin, jusqu'à la confirmation (FR-004) ; (Décidé par le PO
      le 2026-12-28)
    - le syndic suivant, dès qu'il est en fonction, pas avant ; (PO, M5)
    - la personne qui reçoit le dossier sans successeur, avec lui (FR-042). (Loi, 3.89 § 5, 7°)
    - Tous les autres, conseil et dépannage compris, lisent l'annonce « Titre terminé », le nom et le
      dernier jour. À la place de la pièce, ils lisent : « Cette pièce est privée. Votre titre ne l'ouvre
      pas. » Un délégué ou un suppléant n'a que ce que les autres règles lui donnent. (Décidé par délégation
      du PO)
    - Aucune durée de garde n'est écrite pour les pièces d'un titre (question 61).
  - **Jugement qui attend un accord** (FR-027) : sa pièce s'ouvre à l'administratrice qui peut donner cet
    accord, jusqu'à la première confirmation. (Décidé par le PO le 2026-12-28)
  - **Pièce privée d'une charge.** Là où la charge se lit, qui n'a pas de titre pour ouvrir sa pièce lit
    toujours « Cette pièce est privée. Votre titre ne l'ouvre pas. » Le lien direct vers la pièce répond
    comme pour une pièce inconnue. Les mots sont les mêmes, quelle que soit la raison pour laquelle elle est
    privée. Ils ne disent pas cette raison, et la trace n'en dit pas plus. Chacun garde le droit de lire les
    pièces ordinaires. (Décidé par délégation du PO)
    - **Pièce d'un remboursement** : même texte, là où le remboursement se lit, et même réponse au lien
      direct, pour qui lit les comptes sans pouvoir l'ouvrir, conseil compris (FR-034). (Décidé par
      délégation du PO)
  - Le conseil lit les pièces de gestion ; le syndic en est avisé. Trois pièces lui restent fermées : celle
    d'un remboursement, quel que soit le compte (FR-034), la lettre de démission ou l'acte de décès d'un
    syndic et, pour un membre qui est partie adverse, la correspondance avec l'avocat (FR-027).
  - Une pièce de nature « remboursement » est toujours privée, et KoproGo fixe qui la lit. Demander qu'elle
    soit commune, ou choisir ses lecteurs, est refusé. Aucune route ne change la nature d'une pièce. (Décidé
    par délégation du PO)
  - La traduction d'un document, demandée par un copropriétaire, se dépose à côté de
    l'original. (3.96)
  - Une ACP garde 5 Go de pièces au plus, soit 5 000 000 000 octets. Au-delà, le dépôt est refusé, rien
    n'en est gardé, et les pièces déjà là se lisent toujours. (Décidé par délégation du PO)
    `[hypothèse à valider]`
  - **Part de chacun.** Une personne dépose 500 000 000 octets au plus par ACP, sous tous ses titres
    ensemble. Le syndic en fonction et la personne qui tient une séance n'ont pas cette limite. (Décidé par
    délégation du PO) `[hypothèse à valider]`
  - **Réserve.** Le dernier milliard d'octets leur est gardé : à partir de 4 000 000 000 octets, eux seuls
    déposent encore. (Décidé par délégation du PO) `[hypothèse à valider]`
  - Le total, la part et la réserve se jugent ensemble, au moment du dépôt. Le refus dit que la place
    manque, sans dire qui a déposé quoi. (Décidé par délégation du PO)
  - Le contenu d'une pièce déposée à tort s'efface par la seule commande du serveur (FR-050). La pièce est
    alors dite « retirée » : son empreinte et sa date se lisent encore, son contenu ne s'ouvre plus. L'acte
    qu'elle prouvait reste et la cite. Une nouvelle pièce peut être déposée à côté. (Décidé par délégation
    du PO, à confirmer par un juriste)
  - La liste se filtre par nature. Chaque pièce dit qui l'a déposée, et sous quel titre. Le filtre ne montre
    que ce que le lecteur peut déjà lire. (Décidé par délégation du PO)
  - Un dépôt refusé dit pourquoi : le type du fichier ou sa taille, avec ce qui est accepté. (Décidé par
    délégation du PO)
- **Tests** :
  - `@happy` : dépôt et lecture d'un devis ; liste filtrée sur les devis, avec le nom et le titre de qui a
    déposé ; lettre à l'avocat déposée par Bruno pour un litige : elle est privée ; devis déjà commun, cité
    par ce litige : Lin et Nadia, partie adverse, l'ouvrent toujours ; facture d'avocat de 1 000,00 €, faite
    pour ce litige : Karim, comptable externe, l'ouvre ; lettre de démission de Bruno, fin confirmée le 7
    mai 2027 pour le 30 juin : Claire, syndic dès le 1er juillet, l'ouvre.
  - `@negative` : pièce de remboursement déposée comme commune, ou avec des lecteurs choisis, refusée et
    rien n'est gardé ; type de fichier refusé ; 20 000 001 octets, refusé ; chaque refus dit s'il s'agit du
    type ou de la taille ; lettre de démission ou acte de décès déposé comme pièce commune, ou avec des
    lecteurs choisis, refusé, et rien n'est gardé ; Paul, du conseil, ouvre la lettre de Bruno, refusé (cas
    3).
  - `@edge` : même fichier déposé deux fois, deux pièces de même empreinte ; 20 Mo juste, soit 20 000 000
    octets, accepté ; dépôt de Bruno, syndic, qui amène l'ACP à 5 000 000 000 octets juste, accepté, un
    octet de plus, refusé ; dépôt de Nadia qui amène sa part à 500 000 000 octets juste, accepté, un octet
    de plus, refusé ; dépôt de Nadia qui amène l'ACP à 4 000 000 000 octets juste, accepté, un octet de
    plus, refusé, et Bruno dépose encore ; deux dépôts en même temps, dont un seul tient, un accepté et
    l'autre refusé ; pièce retirée, la liste la montre avec sa date de retrait, et l'ouvrir répond 404 ;
    nature sans aucune pièce, la liste est vide et le dit ; pièce commune citée par un litige, puis ce
    litige corrigé : elle reste commune ; lettre de Bruno, fin au 30 juin 2027 : Claire ne l'ouvre pas le 30
    juin, et l'ouvre le 1er juillet ; Bruno, sans lot, relit sa propre lettre jusqu'au 28 septembre 2027
    compris, plus le 29 ; deux lettres déposées, la seconde confirmée : Claire lit les deux.
  - `@security` : fichier déguisé refusé ; aucune route n'efface une pièce ; lien direct vers une pièce
    privée : rien ne s'ouvre, et la réponse est celle d'une pièce inconnue, mot pour mot ; Karim, comptable
    externe, ouvre une facture et lit les soldes, mais pas un litige ; il ouvre la facture d'un procès, et
    rien ne lui dit qu'elle est liée à un litige, ni la lettre à l'avocat, qui lui est fermée ; Karim,
    partie adverse de ce litige : la facture lui est fermée aussi ; Nadia filtre sur une nature qui lui est
    fermée : la réponse est la même que s'il n'y en avait aucune ; Nadia, avec deux titres dans l'ACP, n'a
    qu'une part, et deux dépôts en même temps au bord de cette part n'en font passer qu'un ; un refus faute
    de place ne nomme personne et ne donne la part de personne d'autre ; Lin filtre sur « remboursement » :
    la liste est vide ; Nadia, partie adverse, ouvre le devis commun : rien ne dit qu'un litige le cite, ni
    sur la pièce, ni dans la liste, ni sur le litige ; pièce faite pour ce litige : absente de sa liste, et
    le lien direct répond comme pour une pièce inconnue ; de même pour la facture d'une charge, faite pour
    ce litige ; trois charges à pièce privée, dont une seule pour un litige : Nadia, et Omar qui n'est pas
    partie adverse, lisent trois fois « Cette pièce est privée. Votre titre ne l'ouvre pas. », mot pour mot,
    sans la raison, le lien direct répond trois fois comme pour une pièce inconnue, et la trace que chacun
    lit est la même ; pièce d'un remboursement : un membre du conseil, Lin et Karim lisent ce même texte sur
    le remboursement, et le lien direct leur répond comme pour une pièce inconnue ; lettre de démission et
    acte de décès : Paul, du conseil, Lin, Karim et un dépannage lisent ce même texte, et le lien direct
    leur répond de même ; Rosa, une fois la fin confirmée, aussi ; Anne, déléguée de Claire, ne les ouvre
    pas par sa délégation.

#### FR-041 : Prouver l'histoire
- **En tant que** copropriétaire, **je veux** vérifier que rien n'a été retouché,
  **afin de** faire confiance aux actes.
- **Règles** : A1, A2, A3, C15. **Loi** : 3.93 § 4. **Brief** : capacité 3.
- **Critères** :
  - Chaque acte validé ajoute une entrée signée à la chaîne (Kongruenz).
  - **Vérifier le contenu d'un acte** se fait dans KoproGo. KoproGo relit le contenu entier de chaque acte
    et refait son empreinte. Il répond « intacte », ou montre la première entrée touchée. « Intacte » est
    donc la réponse de KoproGo. Il ne montre pas le contenu vérifié, et ne dit pas qu'un élément n'est pas
    montré. (Décidé par délégation du PO)
  - **Hors de KoproGo**, un tiers vérifie seul la chaîne, les signatures et la dernière empreinte imprimée,
    et rien d'autre : pas le contenu d'un acte. (Décidé par délégation du PO ; la signature du troisième
    amendement de l'[ADR
    0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27) est attendue du PO)
  - Le registre des décisions s'imprime pour être consulté au siège.
  - **Preuve rompue.** Qui lit la preuve voit le rang et la date de la première entrée touchée, et rien
    d'autre : ni le type, ni le nom de l'acte. C'est la même réponse pour tous ses lecteurs. (Décidé par
    délégation du PO)
  - **Dernière entrée.** La preuve en donne le rang, la date et l'empreinte à comparer. Ni le type, ni le
    nom, ni l'auteur de l'acte. (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : chaîne vérifiée après un exercice complet, KoproGo répond « intacte » ; chaîne, signatures et
    dernière empreinte imprimée vérifiées hors de KoproGo ; preuve rompue sur une charge, Paul, du conseil,
    lit le rang et la date de l'entrée, et rien d'autre.
  - `@negative` : signature indisponible : l'acte n'est pas validé.
  - `@edge` : deux actes validés à la même seconde, deux entrées qui se suivent dans la chaîne, et la
    vérification passe ; pièce retirée (FR-050), la vérification passe encore ; deux entrées touchées, la
    première seule est montrée ; acte dont un élément n'est pas montré au lecteur : la réponse est
    « intacte », sans dire qu'il manque quelque chose ; contenu d'un acte changé en base, chaîne et
    signatures intactes : KoproGo montre l'entrée touchée, et la vérification faite hors de KoproGo ne la
    voit pas.
  - `@security` : une ligne changée en base est détectée, à la bonne entrée ; aucun nom ni texte libre dans
    la chaîne ; preuve rompue : Karim, comptable externe, la partie adverse et Paul, dont le titre ouvre
    l'acte, reçoivent la même réponse, rang et date, sans type ni nom, quel que soit l'acte touché ; le nom
    n'entre jamais dans la chaîne ; la dernière entrée ne dit à personne, partie adverse comprise, ni type,
    ni nom, ni auteur ; Sofia ne lit pas la preuve ; la réponse ne contient jamais le contenu vérifié, et
    une entrée touchée se dit de la même façon quelle que soit la partie changée.

#### FR-042 : Changer de syndic
- **En tant qu'**ACP, **je veux** que le nouveau syndic trouve tout, **afin que** rien
  ne se perde.
- **Règles** : B9, M2, M3, M5, M6, M21, T3, T4. **Loi** : 3.89 § 5, 7°. **Brief** : capacité 6.
- **Critères** :
  - Le scénario « Les Tilleuls changent de syndic sans perdre une donnée » passe en
    entier.
  - **Mandat fini.** La passation s'ouvre à la fin du mandat, échu, révoqué ou terminé par une démission.
    (Déduit de M6) Remettre le dossier est le seul pouvoir qui reste à Bruno. (PO, 2026-12-27) Bruno lit la
    passation, voit ce qui manque, dit pourquoi un élément manque, puis déclare la remise. Rien de ce qui
    suit la fin du mandat ne se lit. (Déduit de M6)
  - **Représentant parti.** Quand le représentant d'une société quitte cette fonction, une passation s'ouvre
    pour lui, même si la société reste syndic. (Déduit de T8)
  - **Lettre de démission, acte de décès.** Claire, une fois en fonction, les lit avec le dossier, et de
    même la personne qui le reçoit sans successeur. Bruno relit sa propre lettre pendant sa lecture de 90
    jours, pas au-delà (FR-040). (Décidé par délégation du PO)
  - **Décès ou dissolution.** Au décès de la personne syndic, ou du représentant de la société, et à la
    dissolution de la société, la passation s'ouvre quand même : qui reçoit le dossier lit ce qui s'y
    trouve. KoproGo n'attend de remise de personne et n'affiche aucun retard. Il n'y a pas de syndic
    sortant, donc ni lecture de 90 jours, ni remise à déclarer. (Décidé par délégation du PO, à confirmer
    par un juriste)
    - Limite de la 0.1.0 : aucun geste ne permet au nouveau syndic de noter dans la passation ce qui manque.
      Il dépose les pièces retrouvées comme toute pièce. (Déduit de M3 et M5)
  - Déclarer la remise reste toujours possible. (PO, 2026-12-27) Trente jours sont le délai du devoir :
    ensuite, le retard s'affiche. Tant qu'elle n'est pas complète, les données de Bruno ne s'effacent pas
    (FR-045).
  - **Lecture de 90 jours.** Tout syndic sortant lit le dossier pendant 90 jours après la fin de son mandat,
    pas au-delà. (PO, 2026-12-27) Les jours se comptent depuis son dernier jour, à l'heure de Bruxelles : le
    quatre-vingt-dixième se lit, le quatre-vingt-onzième non. Mandat fini le 31 mars 2028, le dossier se lit
    jusqu'au 29 juin. Un successeur n'y change rien. La remise déclarée ferme cette lecture plus tôt.
    (Décidé par délégation du PO)
  - **Pièce désignée.** Pendant ces 90 jours, Bruno peut désigner, pour un élément, une pièce déjà au
    dossier et qu'il a le droit de lire. Il n'en dépose aucune : une pièce qui manque se dépose par une
    personne qui en a encore le droit, sinon il explique. Ensuite, il explique seulement. (Décidé par
    délégation du PO)
  - **À partir du jour 91, sans remise**, Bruno ne lit plus que la liste de ce qui manque : la sorte de
    chaque élément sans pièce ni explication, comme « contrats » ou « assurances », et la date limite
    passée. Ni pièce, ni nom de pièce, ni élément complet, ni explication déjà écrite. Il peut encore
    expliquer, puis déclarer. Rien ne rouvre la lecture. (Décidé par délégation du PO)
  - **Remise incomplète**, avant ou après ce jour : elle s'inscrit après avertissement. Il nomme la sorte de
    chaque élément qui manque, sans aucun contenu, et propose de l'expliquer. La remise garde cette liste,
    et la lecture se ferme comme pour toute remise. Seule se relit la sorte de ce qui manque : Bruno peut
    encore l'expliquer, jusqu'à ce que plus rien ne manque. (Décidé par délégation du PO)
  - **Remise complète** : une pièce ou une explication pour chaque élément. Une explication donnée ne se
    remplace pas : l'élément ne manque plus (cas 4). Une remise incomplète devient complète avec la dernière
    explication, sans nouvelle déclaration. Le jour de la remise reste celui de la déclaration. (Décidé par
    délégation du PO)
  - **Prendre sa copie.** Pendant sa lecture, l'écran rappelle à Bruno de prendre une copie de ce qu'il doit
    garder, et lui donne son dernier jour de lecture. Un syndic agréé garde dix ans après sa décharge les
    pièces des décomptes et l'état du patrimoine. (AR du 20 juillet 2026, article 88) Le rappel dit que
    cette durée le lie, lui, et pas l'ACP, et que sa copie est sous sa responsabilité. Il n'ouvre rien de
    plus et n'allonge pas les 90 jours. (Décidé par délégation du PO, à confirmer par l'ASBL avant toute
    donnée réelle)
  - **Inventaire à imprimer.** La passation s'imprime : chaque élément, le nom de ses pièces, l'explication
    de ce qui manque, le jour de la remise. Elle sert d'inventaire des pièces transmises, que deux syndics
    agréés se doivent. (AR du 20 juillet 2026, article 89) L'imprime qui la lit déjà, avec ce qu'il lit
    déjà. (Décidé par délégation du PO)
  - **Syndic reconduit.** Il n'est pas sortant. Si la même personne reprend un titre de syndic de l'ACP, sa
    passation non remise se ferme et n'est plus à déclarer. (Décidé par délégation du PO)
  - Ce qui manque au dossier est listé. L'échéance de trente jours est affichée. Une remise incomplète nomme
    chaque élément manquant. Les pièces d'un élément se lisent avec leur nom, tant que la lecture est
    ouverte. Le jour de la remise est gardé, et son retard se lit encore après. (Décidé par délégation du
    PO)
  - **Sans successeur**, la personne qui présidait la dernière assemblée reçoit le dossier et lit la liste
    des participants : noms, lots et parts. Ni adresse, ni courriel, ni téléphone. Cette lecture s'ouvre
    avec la passation et se ferme dès qu'un syndic est en fonction. Elle ne donne aucun autre pouvoir.
    (Gardé par le PO le 2026-12-26, à confirmer par un juriste)
  - L'écran dit que les adresses n'y sont pas, et comment les obtenir : en convoquant (FR-008), ou par la
    liste des participants pour qui a un lot (FR-015). (Décidé par délégation du PO)
  - Un titre clos pour « erreur de saisie » n'ouvre aucune passation (FR-004). (Décidé par délégation du PO)
- **Tests** :
  - `@happy` : de Bruno à Claire ; mandat de Bruno échu : la passation s'ouvre le lendemain, Bruno dit
    pourquoi un élément manque, puis déclare la remise ; sans successeur, la personne qui présidait lit
    noms, lots et parts ; Bruno révoqué, puis Bruno démissionnaire : la même passation s'ouvre, et il la
    remet ; remise sans contrats ni assurances, inscrite après avertissement qui nomme les deux sortes : la
    lecture se ferme, la liste reste, Bruno explique les deux et plus rien ne manque ; Bruno lit le rappel
    de copie, avec le 29 juin 2028 comme dernier jour ; Claire imprime l'inventaire ; décès de Bruno, fin
    confirmée le 14 mai 2027 : la passation s'ouvre, Claire, nouveau syndic, y lit les pièces qui s'y
    trouvent et dépose un contrat retrouvé ; de même après la dissolution d'une société syndic ;
    représentante partie le 20 mars 2027, la société reste syndic : sa passation s'ouvre, elle lit le
    dossier jusqu'au 18 juin 2027 et déclare la remise ; Bruno démissionne au 30 juin 2027 : Claire, syndic
    le 1er juillet, lit sa lettre dans le dossier.
  - `@negative` : Bruno, échu, ajoute une facture ou un paiement au dossier, refusé, règle M2 (cas 1) ; au
    jour 91, il désigne une pièce pour un élément, refusé et rien ne change (cas 1) ; remise déclarée par
    Nadia, refusée (cas 1) ; remise complète déclarée une seconde fois, refusée (cas 4) ; explication déjà
    donnée pour les contrats, remplacée par une autre, refusé et la première reste (cas 4) ; après le décès
    de Bruno, Claire explique dans la passation un contrat qui manque, ou déclare la remise : refusé et rien
    ne change.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit ; trente et unième jour, le
    retard est affiché ; titre de Bruno clos pour « erreur de saisie », aucune échéance de trente jours ;
    remise faite le trente-cinquième jour, le retard de cinq jours se lit encore après ; Claire en fonction
    avant la remise, Bruno, échu, peut encore la déclarer ; quatre-vingt-dixième jour à 23 h 59 à Bruxelles,
    le dossier se lit, le lendemain, seule la liste de ce qui manque ; au jour 120, Bruno explique les
    éléments manquants, puis déclare la remise ; Bruno reconduit après l'échéance : sa passation se ferme,
    rien n'est à déclarer ; rien ne manque au jour 91 : la liste est vide, le dit, et la remise se déclare
    sans avertissement ; remise incomplète au jour 91, inscrite après avertissement, la lecture ne se rouvre
    pas ; dernier élément expliqué après la remise, la liste disparaît ; remise incomplète déclarée le
    dixième jour et complétée le quarantième : le jour de la remise reste le dixième, sans retard ;
    quatre-vingt-dixième jour, le rappel de copie se lit, le lendemain il n'y est plus ; inventaire imprimé
    avec un élément qui manque, il porte son explication ; décès ou dissolution, trente et unième jour, puis
    jour 91 : aucun retard affiché, aucune échéance, aucune remise attendue ; décès sans successeur : la
    personne qui présidait lit ce qui se trouve au dossier, acte de décès compris.
  - `@security` : Bruno, comme syndic sortant, échu, révoqué ou démissionnaire, ne lit rien de ce qui suit
    son départ, et ne lit plus la passation une fois la remise déclarée ; incomplète, il ne relit que la
    sorte de ce qui manque, ni pièce, ni nom de pièce, ni explication déjà donnée. À partir du jour 91,
    aucune pièce du dossier ne s'ouvre pour lui, même par son lien direct, et ni la liste, ni
    l'avertissement n'en donnent le nom ; il n'imprime plus l'inventaire. Comme copropriétaire, il garde
    tous ses droits ; la liste lue sans successeur ne contient aucune coordonnée, et se ferme dès que Claire
    est en fonction ; avec un successeur, la personne qui présidait ne la lit pas ; société dissoute : la
    personne qui la représentait n'a aucune lecture de 90 jours, dès le lendemain du dernier jour, même par
    lien direct.

#### FR-043 : Vendre un lot
- **En tant que** syndic, **je veux** répondre au notaire dans les délais, **afin que**
  la vente se passe bien.
- **Règles** : A2, B2, B9, C5, C7, C8, C11, C13, C15, C16, C19, C20, S1, S3. **Loi** : 3.94, 3.95.
  **Brief** : capacité 6.
- **Critères** :
  - Avant la vente : les six informations, sous quinze jours. Chacune est donnée par un montant, une pièce
    ou une explication. Bruno complète ce qui manque dans le dossier de la vente, sans créer de lien de
    notaire. Remis sans lien, à un intermédiaire ou au copropriétaire, le dossier est donné au jour que
    Bruno dit. S'il manque une information, il part après avertissement, et nomme ce qui manque. Le retard
    se lit chez Bruno et chez qui lit déjà les dates de ce dossier, et chez personne d'autre. (Décidé par
    délégation du PO) Un complément ne change pas un lien déjà créé : le notaire le reçoit par un nouveau
    lien. Le dossier garde qui l'a complété et quand. (Décidé par délégation du PO)
  - À l'acte : les quatre relevés, sous trente jours, par lien signé, qui vit trente jours au plus. Le
    notaire reçoit aussi la liste des participants s'il la demande. Un lien expiré, retiré ou inconnu donne
    le même texte, écrit pour le notaire : « Ce lien ne s'ouvre pas, ou plus. Demandez un nouveau lien au
    syndic. » (Décidé par délégation du PO)
  - **Un litige dans le dossier de vente.** Le dossier ne montre ni la partie adverse, ni une pièce du
    litige, ni la marque « sans pièce », ni un avertissement, à personne : ni au notaire, ni au vendeur, ni
    à l'acheteur. (FR-027) (Décidé par délégation du PO) Il ne donne pas non plus le dernier jour des votes
    gardés. (Décidé par délégation du PO, à confirmer par l'ASBL)
  - Trente ouvertures d'un lien par quinze minutes et par origine, au plus. Ensuite, la réponse est « trop
    d'essais », la même pour un lien valable ou inconnu. Les autres origines n'en souffrent pas. (Décidé par
    délégation du PO) `[hypothèse à valider]`
  - Deux jours comptent, et le décompte montre les deux. Au jour de l'acte : le roulement et le
    changement de solde. Au jour de la jouissance : les charges ordinaires. (Décidé par délégation
    du PO, à confirmer par un juriste)
  - L'acheteur porte les charges ordinaires dès le jour où il jouit des parties communes, ce jour compris.
    Une charge avec une période est partagée au jour près sur cette période : la part du vendeur s'arrondit
    au centime le plus proche, l'acheteur a le reste. Un demi-centime juste s'arrondit au-dessus pour le
    vendeur : 16,01 € partagés par moitié font 8,01 € au vendeur et 8,00 € à l'acheteur. Une note de crédit
    se partage de même, avec le signe inversé : -16,01 € font -8,01 € et -8,00 €. Une charge sans période va
    à qui jouissait du lot à sa date. (Décidé par délégation du PO, à confirmer par un comptable) Un
    exercice déjà clos à la confirmation ne change pas : une écriture corrective fait ce partage, voir
    « Acte appris après une clôture ».
  - Bruno note la date du compromis et, pour chaque assemblée tenue du compromis à l'acte, si Ida
    avait procuration. Un décès n'a pas de compromis. (Décidé par délégation du PO, à confirmer par un
    juriste)
  - Les frais extraordinaires ne se partagent pas au jour près. Qui les porte dépend du jour de leur
    décision, et du jour de l'appel. Une assemblée tenue le jour même du compromis ou de l'acte compte
    comme tenue entre les deux. (Décidé par délégation du PO, à confirmer par un juriste)

    | Décidés | Appelés avant le jour de l'acte | Appelés ce jour-là ou après |
    |---|---|---|
    | Avant le compromis | vendeur | acheteur |
    | Par une assemblée entre compromis et acte, avec procuration de l'acheteur | vendeur, puis acheteur le jour de l'acte | acheteur |
    | Par une assemblée entre compromis et acte, sans procuration | vendeur | vendeur |
    | Par un acte conservatoire ou un jugement, ou sans fondement, entre compromis et acte | vendeur | acheteur |
    | Après le jour de l'acte | sans objet | acheteur |
    | Transfert sans compromis, au plus tard le jour du transfert | ancien titulaire | nouveau titulaire |
    | Transfert sans compromis, après ce jour | sans objet | nouveau titulaire |

  - Dans la 0.1.0, un appel cite un budget. Un acte conservatoire ou un jugement n'a donc pas d'appel à
    lui : la clôture demande sa part à qui porterait un appel ce jour-là. (Décidé par délégation du PO, à
    confirmer par un juriste et par un comptable)
  - Un appel parti au nom de Nadia le jour de l'acte ou après, avant que Sofia confirme, passe à Ida à la
    confirmation, s'il est à Ida selon ce tableau et si son exercice est encore ouvert. Sinon, l'écriture
    corrective en tient compte.
  - Il en va de même d'un appel ordinaire parti au nom de Nadia le jour de l'acte ou après : il passe à Ida
    à la confirmation, si son exercice est encore ouvert. Sinon, l'écriture corrective en tient compte. Si
    Nadia l'avait payé, cela devient son avoir. (Décidé par délégation du PO, à confirmer par un comptable)
    Exemple : acte le 15 juin, appel de 504,00 € pour juillet à septembre envoyé le 20, vente confirmée le
    25. Nadia ne devait plus rien avant cet appel.

    | En € | Nadia, avant la confirmation | Nadia, après | Ida, après |
    |---|---|---|---|
    | Nadia n'a pas payé cet appel | -504,00 | 480,00 | -984,00 |
    | Nadia l'a payé le 22 juin | 0,00 | 984,00 | -984,00 |

    Après : les 480,00 € de roulement vont à Nadia et sont dus par Ida, qui doit aussi les 504,00 €.
  - Un cas de test par case. Sauf mention contraire, compromis le 10 avril 2027 et acte le 15 juin.
    L'assemblée vote 5 000,00 €, soit 800,00 € pour A2. L'acte conservatoire et le jugement coûtent
    500,00 € chacun, soit 80,00 €. Pour la donation, Nadia donne A2 à Ida le 15 juin, sans compromis.

    | Cas | Décidé | Appelé | Résultat |
    |---|---|---|---|
    | 1 | assemblée du 12 mars | le 14 juin | Nadia doit 800,00 € |
    | 2 | assemblée du 12 mars | le 15 juin, jour de l'acte | Ida doit 800,00 € |
    | 3 | assemblée du 20 mai, avec procuration | le 1er juin | Nadia est appelée, puis les 800,00 € passent à Ida le 15 juin |
    | 4 | assemblée du 20 mai, avec procuration | le 1er juillet | Ida doit 800,00 € |
    | 5 | assemblée du 20 mai, sans procuration | le 1er juin | Nadia doit 800,00 € |
    | 6 | assemblée du 20 mai, sans procuration | le 1er juillet | Nadia doit 800,00 € |
    | 7 | acte conservatoire du 20 mai | à la clôture, le 15 mars 2028 | Ida doit 80,00 € |
    | 8 | jugement du 20 mai | à la clôture, le 15 mars 2028 | Ida doit 80,00 € |
    | 9 | acte conservatoire du 20 décembre 2027, compromis le 1er décembre, acte le 10 avril 2028 | à la clôture, le 15 mars 2028 | Nadia doit 80,00 € |
    | 10 | assemblée du 16 juin | le 1er juillet | Ida doit 800,00 € |
    | 11 | donation, assemblée du 20 mai | le 1er juin | Nadia doit 800,00 € |
    | 12 | donation, assemblée du 15 juin | le 15 juin | Ida doit 800,00 € |
    | 13 | donation, assemblée du 16 juin | le 1er juillet | Ida doit 800,00 € |

    Dans le cas 3, si Nadia avait déjà payé, ces 800,00 € deviennent son avoir : avec ses 480,00 €
    de roulement, son solde est de 1 280,00 €, et celui d'Ida de -1 280,00 €.
  - Vendeur et acheteur peuvent convenir d'autre chose. Le dossier le note, les comptes de l'ACP ne
    changent pas : ils le règlent entre eux. (Décidé par délégation du PO, à confirmer par un juriste)
  - Vendeur et acheteur peuvent refaire leur calcul. Dans sa part, chacun lit les dates retenues, compromis,
    acte et jouissance, et, pour chaque assemblée tenue entre le compromis et l'acte, son jour et la
    procuration retenue. Les deux lisent la même chose. Aucun ne lit ce que l'autre doit ou a payé. (Gardé
    par le PO le 2026-12-26)
  - Chaque part de charge montre la date de la charge, et sa période si elle en a une : c'est ce qui sert
    au partage. (Décidé par délégation du PO)
  - Au constat, KoproGo compare la procuration déclarée par Bruno à celles inscrites pour cette
    assemblée, avec une procuration notariée encore valable. Un écart, dans un sens ou dans l'autre,
    est signalé et ne bloque rien : le constat est inscrit et le calcul suit la déclaration.
  - Bruno voit l'assemblée en cause. Sofia voit seulement, avec la vente à confirmer, qu'une procuration est
    à vérifier : ni l'assemblée, ni la procuration, ni le dossier. Elle demande à Bruno, et peut confirmer.
    Personne d'autre ne voit ce signalement. (Gardé par le PO le 2026-12-26)

    | Assemblée du 20 mai : Bruno déclare | Inscrit à la séance | Signalement | Les 800,00 € de travaux |
    |---|---|---|---|
    | Ida avait procuration | procuration de Nadia à Ida | aucun | à Ida |
    | Ida avait procuration | aucune | oui | à Ida |
    | Ida n'avait pas procuration | procuration de Nadia à Ida | oui | à Nadia |
    | Ida n'avait pas procuration | aucune | aucun | à Nadia |
  - **Avertissement** au constat, avant l'envoi, dans un de ces cas. Bruno décide, et la trace reste avec le
    constat (section 3). (Décidé par délégation du PO)
    - une assemblée ou un appel tombe le jour même du compromis ou de l'acte ;
    - une assemblée tenue entre le compromis et l'acte est oubliée : elle est nommée par son jour, et se
      note « non traitée » ;
    - aucune pièce n'est jointe : le constat se marque « sans pièce » ;
    - une dépense extraordinaire a été votée entre le compromis et l'acte, sans procuration de l'acheteur ;
    - l'acte ou la jouissance tombe dans un exercice clos ;
    - c'est un acte rectificatif, une correction de titulaires ou la correction d'une vente confirmée.
  - Bruno constate l'acte avec sa pièce. Sofia lit cet acte, et lui seul, puis confirme le
    nouveau titulaire. Elle ne voit ni les six informations, ni les relevés.
  - La confirmation peut finir la désignation du mandataire du lot, au jour d'effet du transfert et non au
    jour de la confirmation (FR-013). (Décidé par délégation du PO, à confirmer par un juriste)
  - **Corriger avant la confirmation.** Bruno envoie un nouveau constat, qui remplace le précédent. Lui
    seul relit les anciens, sans adresse ni courriel : ces coordonnées s'effacent au remplacement.
    Sofia confirme le constat qu'elle a lu, avec les personnes qu'il nomme, si elle n'en a inscrit aucune
    version (FR-013). S'il a été remplacé, c'est refusé et rien ne change. Nadia et
    Ida sont prévenues à la confirmation, pas à chaque constat. (Décidé par délégation du PO)
  - **Vente confirmée avec une erreur** sur la date de l'acte, le compromis, la jouissance ou la
    procuration. Le transfert confirmé ne se modifie pas. Bruno constate la correction, avec la pièce. Sans
    elle, elle s'inscrit après avertissement, « sans pièce ». Sans motif, « motif non donné ». Sofia la
    confirme, avec les mêmes limites que pour tout constat. Les montants d'un exercice clos changent par une
    écriture corrective (FR-035). (PO, 2026-12-27, pour l'écriture ; le chemin est décidé par délégation du
    PO, à confirmer par un comptable)
    - Les titulaires, les votes et les actes déjà faits restent. La bonne date se lit à côté de l'ancienne.
      (Décidé par délégation du PO, à confirmer par un juriste)
    - **Ce que Sofia lit** : les personnes, la pièce, les dates inscrites et les bonnes, et si une
      procuration change, par oui ou non. Ni montant, ni motif, ni aperçu du calcul, ni avertissement montré
      au syndic. Cette lecture finit à la confirmation. (Décidé par délégation du PO)
    - Elle ne change ni une personne, ni le lot, ni une part : une telle correction est refusée. Dite « sans
      suite », elle n'attend plus rien. (Décidé par délégation du PO)
    - Si aucun exercice clos n'est touché, il n'y a pas d'écriture corrective : les comptes ouverts se
      recalculent. (Décidé par délégation du PO, à confirmer par un comptable)
    - Les bonnes dates tombent après la reprise, après le transfert précédent du lot et avant le suivant.
      Sinon, la correction est refusée. (Décidé par délégation du PO)
    - Pendant qu'elle attend, clore l'exercice ou confirmer un transfert du même lot reste possible, après
      avertissement. Elle peut encore se confirmer ensuite, dans les dates admises. (Décidé par délégation
      du PO)
    - Exemple : la vente du 15 juin 2027 est confirmée avec une jouissance au 15 juin. C'était le 1er
      juillet. L'erreur est vue après la clôture de 2027. Nadia devait porter 872,77 € de charges, et non
      795,62 €. L'écriture corrective réclame 77,15 € à Nadia et rend 77,15 € à Ida. (Décidé par délégation
      du PO, à confirmer par un comptable)
  - **Mauvais acheteur, ou mauvais droits**, vus après la confirmation : Bruno constate un nouveau transfert
    sans compromis, avec l'acte rectificatif comme pièce, et Sofia le confirme. Il part des titulaires
    inscrits et, une fois confirmé, prend effet au jour de l'acte rectificatif : le roulement change de main
    comme pour tout transfert. Les votes d'avant ce jour restent. (Décidé par délégation du PO, à confirmer
    par un juriste)
    - Les charges et les appels depuis l'acte d'origine passent à la bonne personne, par une écriture
      corrective (FR-035). Si la personne à qui les appels s'adressent reste titulaire, aucun montant ne
      bouge. (Décidé par délégation du PO, à confirmer par un juriste et par un comptable)
    - Si l'acte est juste et que seule la fiche retenue est mauvaise, Bruno envoie la même pièce. Ce
      transfert rectificatif prend effet au jour de son constat, et suit les règles de tout constat. (Décidé
      par délégation du PO)
  - **Constat sans suite.** Avant la confirmation, Bruno peut remplacer son constat par un constat « sans
    suite ». Sans motif, « motif non donné ». Plus rien n'est à confirmer, les coordonnées d'Ida s'effacent,
    et la vente ne se lit plus dans l'avertissement d'une clôture. La vente reste ouverte : il peut envoyer
    un nouveau constat. Lui seul relit le motif. (Décidé par délégation du PO)
  - **Acte appris après une clôture.** Bruno le constate et Sofia le confirme quand même. Ida est titulaire
    au jour de l'acte. (Décidé par délégation du PO) L'exercice clos ne change pas. Ce qu'Ida devait pour
    cet exercice passe de Nadia à elle par une écriture corrective (FR-035). (PO, 2026-12-27, à confirmer
    par un comptable) Nadia et Ida arrivent ainsi aux mêmes soldes que si la vente avait été connue à temps.
    - Dans les exercices ouverts, les appels et les charges se partagent comme pour toute vente. Les
      480,00 € de roulement changent de main une seule fois, dans le plus ancien exercice ouvert, en citant
      la date de l'acte. Cela vaut aussi quand la jouissance et l'acte tombent dans deux exercices. (Décidé
      par délégation du PO, à confirmer par un juriste et par un comptable)
  - Une charge inscrite dans un exercice ouvert suit sa vraie date, ou sa vraie période, même d'avant le
    début de cet exercice. Exemple : acte et jouissance le 15 juin 2027, facture de 500,00 € du 10 décembre
    2027 inscrite en 2028, après la clôture. Les 80,00 € d'A2 sont à Ida. (Décidé par délégation du PO, à
    confirmer par un comptable)
  - Exemple : acte et jouissance le 15 juin 2027, 11 000,00 € de charges sur l'année, clôture de 2027 le
    15 mars 2028. Nadia ne devait rien avant 2027. Tous les appels sont partis à son nom et elle les a
    payés, celui de janvier à mars 2028 compris : 504,00 €, partis le 20 décembre.

    | En €, le soir du 20 mars 2028 | Confirmée le 10 mars, avant la clôture | Confirmée le 20 mars, après la clôture |
    |---|---|---|
    | Écart de 2027, Nadia | 164,38 | 160,00 |
    | Écart de 2027, Ida | -4,38 | 0,00 |
    | Roulement rendu à Nadia et appelé à Ida | 480,00 | 480,00 |
    | Appels qui passent de Nadia à Ida | 1 512,00 | 504,00 |
    | Écriture corrective de 2027, Nadia | aucune | 1 012,38 |
    | Écriture corrective de 2027, Ida | aucune | -1 012,38 |
    | Solde de Nadia | 2 156,38 | 2 156,38 |
    | Solde d'Ida | -1 996,38 | -1 996,38 |

    L'écriture compte deux appels de 2027 partis après l'acte, 1 008,00 €, et 4,38 € d'écart de charges.
    Avant elle, le solde de Nadia est de 1 144,00 € et celui d'Ida de -984,00 €.

    Les totaux de l'ACP finissent pareils dans les deux cas :

    | En €, confirmée le 20 mars | Trésorerie | Dû par les lots | Roulement | Réserve | Égalité |
    |---|---|---|---|---|---|
    | Avant la clôture | 19 750,00 | 0,00 | 7 000,00 | 12 750,00 | 19 750,00 |
    | Clôture de 2027 le 15 mars | 19 750,00 | -1 000,00 | 6 000,00 | 12 750,00 | 18 750,00 |
    | Confirmation et écriture corrective le 20 mars | 19 750,00 | -1 000,00 | 6 000,00 | 12 750,00 | 18 750,00 |

    Le roulement contient encore les 3 000,00 € appelés pour janvier à mars 2028.
  - Six cas de test, avec les mêmes appels et les mêmes charges chaque année. Un appel part le 20 du
    mois qui précède son trimestre, et la personne appelée le paie. Une clôture a lieu le 15 mars. Le 20
    mars, la confirmation passe avant l'appel du jour.

    | Cas | Acte | Jouissance | Confirmation |
    |---|---|---|---|
    | 1 | 15 juin 2027 | 15 juin 2027 | 10 mars 2028, 2027 encore ouvert |
    | 2 | 15 juin 2027 | 15 juin 2027 | 20 mars 2028, 2027 clos |
    | 3a | 15 janvier 2028 | 1er décembre 2027 | 20 mars 2028, 2027 clos |
    | 3b | 15 janvier 2028 | 1er décembre 2027 | 10 mars 2028, 2027 encore ouvert |
    | 4 | rectificatif du 1er septembre 2027, d'Ida à Lin | 1er septembre 2027 | 20 mars 2028, 2027 clos. Nadia avait vendu à Ida le 15 juin 2027, vente confirmée le 25 |
    | 5 | 15 juin 2027 | 15 juin 2027 | 20 mars 2029, 2027 et 2028 clos |

    « Lignes » : l'écriture corrective, comprise dans les soldes juste après la confirmation.

    | Cas | Écart de 2027, en € | Lignes, en € | Soldes juste après la confirmation, en € | Soldes après la clôture qui suit, en € |
    |---|---|---|---|---|
    | 1 | Nadia 164,38 ; Ida -4,38 | aucune | Nadia 1 992,00 ; Ida -1 992,00 | 2027 : Nadia 2 156,38 ; Ida -1 996,38 |
    | 2 | Nadia 160,00 | Nadia 1 012,38 ; Ida -1 012,38 | Nadia 2 156,38 ; Ida -1 996,38 | 2028 : Nadia 2 156,38 ; Ida -1 836,38 |
    | 3a | Nadia 160,00 | Nadia 149,48 ; Ida -149,48 | Nadia 789,48 ; Ida -629,48 | 2028 : Nadia 1 269,48 ; Ida -949,48 |
    | 3b | Nadia 309,48 ; Ida -149,48 | aucune | Nadia 480,00 ; Ida -480,00 | 2027 : Nadia 789,48 ; Ida -629,48. 2028 : Nadia 1 269,48 ; Ida -949,48 |
    | 4 | Nadia 164,38 ; Ida -4,38 ; Lin rien | Ida 1 012,38 ; Lin -1 012,38 | Nadia 1 148,38 ; Ida 1 008,00 ; Lin -1 996,38 | 2028 : Nadia 1 148,38 ; Ida 1 008,00 ; Lin -1 836,38 |
    | 5 | Nadia 160,00, puis 160,00 pour 2028 | 2027 : Nadia 1 012,38 ; Ida -1 012,38. 2028 : Nadia 1 856,00 ; Ida -1 856,00 | Nadia 4 172,38 ; Ida -3 852,38 | 2029 : Nadia 4 172,38 ; Ida -3 692,38 |

    En 3a et 3b, l'appel du 20 décembre est parti avant l'acte : il reste à Nadia, et la clôture de 2028
    lui rend 480,00 €. Avec 12 500,00 € de charges, l'écart de 2027 devient : cas 1 et 4, Nadia 55,89 €
    et Ida -135,89 € ; cas 2, 3a et 5, Nadia -80,00 € ; cas 3b, Nadia 89,86 € et Ida -169,86 €. Les lignes
    passent alors à 1 143,89 € dans les cas 2 et 4, à 169,86 € dans le cas 3a et, dans le cas 5, à 1 143,89 €
    pour 2027 et 2 096,00 € pour 2028.
  - Dans leur part, Nadia et Ida lisent l'exercice déjà clos, et chacune sa ligne d'écriture corrective.
    Aucune ne lit un montant de l'autre. (Décidé par délégation du PO)
  - **Limite de la 0.1.0** : sans syndic en fonction, mandat échu compris, personne ne constate une vente.
    Elle attend qu'un syndic, même provisoire, soit désigné. Elle vaut au jour de l'acte. (Décidé par
    délégation du PO, à confirmer par un juriste)
  - Constater un transfert ou une correction, comme les dire sans suite, est un geste sensible (FR-003).
    (Décidé par délégation du PO)
  - **La reprise d'abord.** Sans reprise inscrite, Bruno constate un transfert, mais Sofia ne peut pas le
    confirmer. Le refus dit d'inscrire la reprise, même à zéro (FR-016). Après une reprise à zéro, la même
    confirmation passe : 0,00 € de roulement est rendu et appelé. (Décidé par délégation du PO)
  - **Acte daté du jour de la reprise, ou d'avant** : refusé, au constat et à la confirmation. L'acheteur
    est alors le premier titulaire, inscrit ou corrigé comme tel. L'acte du lendemain est accepté. La
    confirmation revérifie toutes les dates : si la reprise a été corrigée et tombe désormais ce jour-là ou
    après, même refus qu'au constat. (Décidé par délégation du PO)
  - **Dans l'ordre des actes.** Un transfert daté d'avant le début de la détention en cours est refusé, au
    constat et à la confirmation. Le même jour, il est accepté. Pour les premiers titulaires, c'est la date
    de la reprise qui compte ou, pour un lot créé ensuite, l'effet de l'acte qui le crée. (Décidé par
    délégation du PO)
  - **Corriger les premiers titulaires d'un lot.** Bruno ouvre un dossier de correction et envoie un constat
    de cette nature, avec la pièce, et les bons titulaires avec leurs droits et leurs parts. Sans pièce, il
    s'inscrit après avertissement, « sans pièce ». Sans motif, « motif non donné ». Il n'a ni compromis, ni
    date d'acte, ni jouissance, ni procuration. Sofia lit la pièce et le confirme, comme une vente. Avant
    cela, il se remplace ou se laisse sans suite comme tout constat. (Décidé par délégation du PO, à
    confirmer par un comptable)
    - Il vaut depuis la première inscription. Solde de départ, roulement permanent, appels et charges
      passent à la bonne personne. Rien n'est rendu ni réclamé au titre du roulement. (Décidé par
      délégation du PO, à confirmer par un comptable)
    - Ce qu'une personne a payé ou reçu reste à son nom : si la dette est partie, c'est son avoir (FR-034).
      Les votes et les actes validés restent. Les deux personnes sont prévenues. (Décidé par délégation du
      PO, à confirmer par un comptable)
    - Plusieurs titulaires : si la personne à qui les appels s'adressent reste titulaire, aucun montant ne
      bouge, et elle le reste. Sinon, tout passe à celle qui la remplace selon FR-033. Un mandataire retiré
      des titulaires perd aussi ce rôle. (Décidé par délégation du PO)
    - Ce n'est pas un transfert : il peut précéder la reprise, et ne la fige pas (FR-016).
    - Il sert aussi à inscrire les premiers titulaires d'un lot ajouté à l'acte de base après le premier
      titre de syndic, neuf ou né d'une correction, et qui n'en a pas (FR-012), même après une clôture.
      (Décidé par délégation du PO)
    - Pour un lot qui a des titulaires, il est refusé dès qu'un exercice est clos, ou qu'un transfert de ce
      lot est confirmé. Avant, il peut se refaire. Pour un lot inscrit plus tard, seul compte un exercice
      clos depuis son inscription. (Décidé par délégation du PO, à confirmer par un comptable)
    - **Ensuite, limite de la 0.1.0** : Bruno constate un transfert rectificatif, comme pour un mauvais
      acheteur. Il vaut au jour de son acte ou, si cet acte n'est pas après la reprise, au jour du constat.
      Le roulement change alors de main. Le solde de départ, les charges et les appels d'avant passent à la
      bonne personne par une écriture corrective (FR-035). Si le lot a changé de mains depuis la reprise,
      ils ne passent pas, et se règlent entre les personnes. (Décidé par délégation du PO, à confirmer par
      un comptable)
    - Pendant qu'il attend, clore l'exercice ou confirmer un transfert du même lot reste possible, après
      avertissement. Ensuite, il ne se confirme plus tel quel : il se marque « à refaire », et suit la
      limite ci-dessus. (Décidé par délégation du PO)
    - Sans autre titre, la personne remplacée n'a plus accès à l'ACP. Elle lit ses paiements et son avoir
      dans « toutes mes données » (FR-045), et rien d'autre. (Décidé par délégation du PO)
  - Cas de test de la correction, des dates et des notes de crédit. L'appel est de 504,00 € par trimestre,
    chacun le paie, et les charges de l'année sont de 11 000,00 €. (Décidé par délégation du PO, à confirmer
    par un comptable)

    | Situation | Montants attendus |
    |---|---|
    | a. A2 est à Ida, corrigé pour Nadia avant la reprise | aucun montant ne bouge. La reprise inscrit ensuite -25,00 € à Nadia |
    | b. La même après la reprise : départ de -25,00 €, un appel de 504,00 €, Ida a payé 529,00 € | Ida +529,00 € ; Nadia -529,00 € ; roulement inchangé, 6 000,00 € |
    | c. Suite de b. Ida est remboursée, Nadia paie, puis 2027 se clôt | Nadia a porté 1 881,00 € : 25,00 € de départ, 1 760,00 € de charges et 96,00 € de réserve. Ida : 0,00 € |
    | d. Comme b, mais les 529,00 € venaient du compte de Nadia | paiement contre-passé, puis inscrit à son nom : 0,00 € chacune, sans nouveau versement |
    | e. Avoir de départ de 200,00 €, déjà remboursé à Ida | Nadia +200,00 € ; Ida doit rendre 200,00 € |
    | f. Ève et Marc, 1/2 chacun, deviennent 3/4 et 1/4 | aucun montant ne bouge, l'appel de C2 reste au nom d'Ève |
    | g. ACP neuve, reprise à zéro, A2 vendu à Ida le 15 juin 2027 | 0,00 € de roulement rendu et appelé. À la clôture : Nadia +164,38 €, Ida -4,38 € ; roulement 0,00 €, réserve 600,00 € |
    | h. Note de 500,00 € reçue en 2028 sur la prime de 2027, A2 vendu le 15 juin 2028 | les 80,00 € de A2 vont à Nadia, à la clôture de 2028 |
    | i. Même note, vente du 15 juin 2027 confirmée avant la clôture de 2027 | Nadia 36,16 € ; Ida 43,84 € |
    | j. Même note, même vente, apprise après la clôture de 2027 | Nadia 36,16 € ; Ida 43,84 €, selon l'écriture corrective |

    Dans le cas b, les totaux de l'ACP ne bougent qu'avec l'argent :

    | En € | Trésorerie | Dû par les lots, avoirs déduits | Roulement | Réserve | Égalité |
    |---|---|---|---|---|---|
    | Avant la correction | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |
    | Après la correction | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |
    | Bruno rembourse 529,00 à Ida | 17 621,00 | 529,00 | 6 000,00 | 12 150,00 | 18 150,00 |
    | Nadia paie 529,00 | 18 150,00 | 0,00 | 6 000,00 | 12 150,00 | 18 150,00 |
  - **Assemblée oubliée, ou inscrite après le constat.** L'assemblée du 20 mai s'est tenue entre le
    compromis et l'acte, et le constat de Bruno ne dit rien de la procuration pour elle. Sofia confirme
    après avertissement. Il lui donne le jour de cette assemblée, et rien d'autre d'elle, et conseille de
    demander à Bruno un nouveau constat. Confirmée ainsi, la vente note l'assemblée « non traitée », et le
    calcul fait comme sans procuration : ce qu'elle a voté reste à Nadia. Une correction de la vente
    confirmée le change ensuite. Une assemblée tenue avant le compromis ou après l'acte n'avertit pas. Un
    transfert sans compromis n'attend aucune assemblée. (Décidé par délégation du PO)
  - La pièce peut être l'avis du notaire, ou l'acte avec le prix masqué. L'écran le conseille à
    Bruno avant le dépôt.
  - Après l'acte : la part du lot A2 dans le roulement permanent de 3 000,00 €, soit 480,00 €, est
    remboursée à Nadia et appelée chez l'acheteur. La réserve ne bouge pas. Ni l'écart d'un exercice
    pas encore clos, ni une avance de travaux, ni un loyer reçu n'entrent dans cette base. (Décidé par
    délégation du PO, à confirmer par un comptable)
  - Nadia n'a plus de lot, mais relit son seul décompte, arrêté au jour de l'acte. (Décidé par
    délégation du PO)
  - Ses charges ordinaires s'arrêtent à la jouissance. Ce que Nadia paie ou reçoit ensuite s'y
    ajoute, comme ses 480,00 € de roulement. (Décidé par délégation du PO, à confirmer par un
    comptable)
  - Ida achète A2. Son solde part de zéro au jour de l'acte. « Ma part » lui montre les 480,00 €
    appelés à l'entrée, le compte où les payer et ce qu'il en reste dû. C'est sa dette la plus
    ancienne. (Décidé par délégation du PO, à confirmer par un comptable)
  - À la clôture, Nadia et Ida ont chacune leur écart. Suite de l'exemple de FR-035 : 11 000,00 € de
    charges sur l'année, soit 1 760,00 € pour A2. Nadia en porte 165 jours sur 365, soit 795,62 €,
    et Ida 964,38 €. Chacune a été appelée de deux trimestres : 960,00 € hors réserve. (Décidé par
    délégation du PO, à confirmer par un comptable)

    | En € | Départ | Appelé | Payé, moins remboursé | Roulement rendu ou appelé | Écart de clôture | Solde |
    |---|---|---|---|---|---|---|
    | Nadia, au jour de l'acte | -25,00 | 1 008,00 | 1 033,00 | 480,00 | 0,00 | 480,00 |
    | Nadia, remboursée de 480,00 | -25,00 | 1 008,00 | 553,00 | 480,00 | 0,00 | 0,00 |
    | Nadia, après la clôture | -25,00 | 1 008,00 | 553,00 | 480,00 | 164,38 | 164,38 |
    | Ida, au jour de l'acte | 0,00 | 0,00 | 0,00 | -480,00 | 0,00 | -480,00 |
    | Ida, fin décembre | 0,00 | 1 008,00 | 1 488,00 | -480,00 | 0,00 | 0,00 |
    | Ida, après la clôture | 0,00 | 1 008,00 | 1 488,00 | -480,00 | -4,38 | -4,38 |

    Solde : départ, moins appelé, plus payé, plus roulement, plus écart. Les deux écarts font les
    160,00 € du lot, soit 1 920,00 € appelés moins 1 760,00 € de charges.
  - Autre cas : Nadia vend le 15 février 2028, avant la clôture de 2027. La base est la même, et
    l'écart de 2027 revient à Nadia, une seule fois. (Décidé par délégation du PO, à confirmer par
    un comptable)

    | En € | Trésorerie | Dû par les lots | Roulement | Réserve | Égalité | Nadia | Ida |
    |---|---|---|---|---|---|---|---|
    | Avant la vente | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 16 600,00 | 0,00 | 0,00 |
    | Vente : 3 000,00 × 160 / 1 000 | 16 600,00 | 0,00 | 4 000,00 | 12 600,00 | 16 600,00 | 480,00 | -480,00 |
    | Clôture de 2027 le 15 mars | 16 600,00 | -1 000,00 | 3 000,00 | 12 600,00 | 15 600,00 | 640,00 | -480,00 |
  - Autre cas : 10 000,00 € de travaux appelés en mars, dont 1 600,00 € payés par Nadia, et facturés en
    septembre, après la vente du 15 juin. Le roulement rendu reste de 480,00 €. (Décidé par délégation
    du PO, à confirmer par un comptable)

    | Les travaux coûtent | Part d'A2 | À la clôture |
    |---|---|---|
    | 10 000,00 € | 1 600,00 € | rien, ni pour Nadia, ni pour Ida |
    | 9 500,00 € | 1 520,00 € | Nadia reçoit 80,00 € |
    | 10 500,00 € | 1 680,00 € | Ida doit 80,00 € |
- **Tests** :
  - `@happy` : vente du lot A2 par Nadia, de la demande du notaire à la confirmation, sur l'avis du
    notaire ; Nadia retrouve ensuite son remboursement de 480,00 € ; Ida voit les 480,00 € appelés ;
    premiers titulaires de A2 corrigés avant la reprise, puis la reprise s'inscrit (cas a) ; corrigés après
    elle (cas b) ; constat de Bruno, confirmé par Sofia alors que Claire est déjà syndic ; jouissance
    corrigée au 1er juillet après la clôture de 2027 : inscrite après avertissement, Sofia confirme, et
    l'écriture réclame 77,15 € à Nadia et les rend à Ida ; assemblée du 20 mai oubliée, constat puis
    confirmation après avertissement : elle est « non traitée », et Nadia doit les 800,00 € ; dossier donné
    à l'intermédiaire sans le procès en cours, après avertissement qui nomme cette information ; information
    manquante complétée par une explication, à la demande de Nadia, sans lien de notaire.
  - `@negative` : transfert sans date d'acte, refusé (cas 4) ; vente sans date de compromis, ou compromis
    daté d'après l'acte ; décès avec un compromis ; donation sans compromis, avec une assemblée « entre les
    deux » ; assemblée d'une autre ACP ; paiement après l'acte au nom d'une personne qui n'a jamais été
    inscrite sur ce lot ; confirmation d'un constat remplacé, refusée, Nadia reste titulaire ; confirmation
    d'une vente sans dire quel constat, refusée ; nouveau constat de la même vente après la confirmation,
    autre qu'une correction, refusé, et les montants ne changent pas ; correction d'une vente confirmée à
    une date d'avant la reprise, ou d'après le transfert suivant du lot, refusée et rien ne change ; constat
    sans suite, sans aucun constat à remplacer, refusé ; après la confirmation, refusé ; confirmation d'un
    constat remplacé par un constat sans suite, refusée ; constat envoyé sous un mandat échu, refusé ; acte
    daté de la veille de la reprise, ou du jour même, refusé ; reprise corrigée au jour de l'acte après le
    constat, confirmation refusée ; transfert daté de la veille du début de la détention en cours, refusé ;
    ACP sans reprise inscrite, la vente se constate, sa confirmation est refusée et le refus dit d'inscrire
    la reprise ; correction des premiers titulaires après une clôture, ou après un transfert confirmé de ce
    lot, refusée et rien ne change ; correction de titulaires « à refaire », confirmée telle quelle,
    refusée ; information sans montant, ni pièce, ni explication : elle reste à compléter ; constat qui cite
    la fiche de Nadia, effacée, refusé ; constat inscrit avant son effacement, la confirmation est refusée,
    le refus dit que la fiche est effacée et le syndic remplace le constat (FR-045).
  - `@edge` : les treize cas du tableau, chacun avec son résultat ; assemblée le jour même du compromis ou
    de l'acte, elle compte comme tenue entre les deux et le dossier la demande ; appel du 20 juin pour des
    travaux du 12 mars, acte confirmé le 25, les 800,00 € partis au nom de Nadia passent à Ida ; appel
    ordinaire de 504,00 € du 20 juin, acte confirmé le 25 : impayé, Nadia a 480,00 € et Ida doit 984,00 €,
    payé par Nadia, elle a 984,00 € et Ida doit 984,00 € ; le même appel envoyé le 14 juin reste à Nadia,
    envoyé le 15 juin, il passe à Ida ; acte le 15 juin et jouissance le 1er juillet, 11 000,00 € de charges
    sur l'année : 181 jours sur 365, 872,77 € pour Nadia et 887,23 € pour Ida, le roulement restant dû au 15
    juin ; facture sans période datée du 30 juin, elle est à Nadia, datée du 1er juillet, à Ida ; facture de
    100,07 € pour juin 2027 et jouissance le 16 juin, quinze jours chacune : 8,01 € pour Nadia et 8,00 €
    pour Ida ; note de crédit de -100,07 € sur cette facture, -8,01 € et -8,00 € ; vente le 15 février 2028,
    Nadia a 480,00 € puis 640,00 € après la clôture, Ida reste à -480,00 € ; travaux à 9 500,00 €, Nadia
    reçoit 80,00 €, à 10 500,00 €, Ida doit 80,00 € ; décès au lieu d'une vente, aucun compromis demandé,
    travaux votés avant ce jour : appelés la veille, ils restent à la succession, appelés le jour même, ils
    sont à l'héritier ; accord contraire noté, aucun montant ne change ; lien demandé pour trente jours,
    accepté, puis trente et un, refusé ; Nadia paie une dette après l'acte, son solde bouge, celui d'Ida
    non ; clôture après la vente, Nadia a 164,38 € et Ida doit 4,38 € ; Ida avait déjà un lot, son départ
    reste celui de ce lot à la reprise ; les quatre lignes du tableau des procurations, chacune avec son
    signalement ; procuration inscrite à « Ida Exemples », le nom diffère, l'écart est signalé et l'acte est
    constaté ; donation sans compromis, ni date de compromis ni procuration dans le décompte ; acte confirmé
    malgré un écart, les montants suivent la déclaration ; constat sans procuration le 16 juin, corrigé le
    17 avec procuration, puis confirmé : les 800,00 € appelés le 1er juin passent à Ida, et Nadia n'en doit
    rien ; remplacement et confirmation envoyés en même temps, un seul passe et l'autre est refusé ; le bon
    acheteur était Lin, acte rectificatif du 1er septembre : Ida reçoit 480,00 € de roulement et Lin en doit
    480,00 €, et l'appel de 504,00 € envoyé le 20 juin passe à Lin ; Ida n'avait que l'usufruit et Lin la
    nue-propriété, et les appels s'adressent toujours à Ida : aucun montant ne bouge ; les six cas, avec
    11 000,00 € puis 12 500,00 € de charges, chacun avec ses écarts et ses lignes, et ses soldes pour
    11 000,00 € ; cas 7 des treize confirmé après la clôture de 2027 : l'écriture corrective fait passer les
    80,00 € de Nadia à Ida ; travaux du 12 mars appelés en 2027 au nom de Nadia après l'acte, exercice clos,
    travaux non terminés : l'appel de 800,00 € passe à Ida par l'écriture corrective, puis, à la clôture de
    2028, un surplus va à Ida et un manque lui est demandé ; Ida a payé l'appel de 2028 avant la
    confirmation, et ce paiement est inscrit au nom de Nadia : Bruno le contre-passe et le réinscrit au nom
    d'Ida, qui ne paie pas deux fois ; facture sans période du 10 décembre 2027, inscrite après la clôture,
    elle est à Ida, datée du 14 juin 2027, à Nadia ; constat sans suite, puis nouveau constat, qui se
    confirme ; acte daté du lendemain de la reprise, accepté ; transfert daté du jour même où la détention
    en cours commence, accepté ; assemblée du 20 mai inscrite après le constat, constat remplacé avec sa
    procuration, la vente se confirme ; assemblée du 12 mars, ou du 16 juin, inscrite après le constat, la
    vente se confirme ; les mêmes, aucun avertissement ; assemblée tenue le jour du compromis ou de l'acte,
    inscrite après le constat, la confirmation passe après avertissement ; reprise inscrite à zéro après un
    refus, la même confirmation passe et 0,00 € de roulement est rendu et appelé ; les cas a à j, chacun
    avec son résultat ; transfert confirmé d'un autre lot, la correction de A2 passe ; correction de A2
    refaite avant la clôture, la dernière compte ; constat de correction et clôture envoyés en même temps,
    un seul passe d'abord : si c'est la clôture, le constat est refusé, si c'est le constat, la clôture
    passe après avertissement et la correction se marque « à refaire » ; vente de A2 confirmée pendant que
    la correction de ses premiers titulaires attend, après avertissement, puis « à refaire » ; vente de A2
    par Ida confirmée pendant que la correction de la vente précédente attend, après avertissement, et la
    correction se confirme encore dans les dates admises ; constat, ou correction, sans pièce ni motif : un
    avertissement pour la pièce, une ligne pour le motif ; jugement du 20 décembre 2027 pour 500,00 €, aux
    dates du cas 9 : la clôture du 15 mars 2028 les demande avant l'acte, et Nadia doit 80,00 € ; correction
    après une clôture d'avant l'inscription du lot, acceptée ; mandataire de C2 retiré des titulaires,
    l'appel suivant est au premier titulaire inscrit ; Ève, mandataire de C2, vend sa part à Lin le 15 juin,
    un appel ordinaire part à son nom le 20 et la vente est confirmée le 25 : cet appel passe à Marc,
    premier titulaire inscrit ; correction trop tardive, transfert rectificatif sans acte après la reprise,
    il vaut au jour du constat, 480,00 € de roulement changent de main, et le départ, les charges et les
    appels d'avant passent par l'écriture corrective ; le même, alors que A2 a été vendu depuis la reprise :
    l'argent d'avant ne bouge pas ; compromis, acte et assemblée tombent trois jours différents, dans un
    exercice ouvert, avec procuration et avec la pièce : aucun avertissement ; appel parti le jour de
    l'acte, l'avertissement s'affiche ; procuration déclarée par erreur, corrigée après la clôture :
    800,00 € de travaux reviennent d'Ida à Nadia, qui les doit ; vente corrigée, l'ancienne date et la bonne
    se lisent ; facture sans période du 30 juin et facture de l'année, chaque part montre sa date, et la
    seconde sa période ; titre de Claire inscrit le 1er avril, constat de vente du même jour accepté ;
    constat de Bruno dit sans suite par Claire, syndic après lui, accepté, et la clôture passe sans
    avertissement ; acte juste mais mauvaise fiche retenue, transfert rectificatif sur la même pièce, il
    vaut au jour du constat et 480,00 € de roulement changent de main ; lot sans titulaire, neuf ou né d'une
    correction, constaté après une clôture, accepté ; seizième jour sans réponse complète, le retard se lit
    chez Bruno ; date corrigée alors que l'exercice est encore ouvert : aucune écriture corrective, les
    comptes ouverts se recalculent ; trentième ouverture d'un lien en quinze minutes, acceptée, la suivante
    refusée.
  - `@security` : la personne qui a inscrit un constat, une version remplacée ou un constat sans suite de
    cette vente ne confirme pas, même si elle n'est plus syndic ; le lien donne ce dossier seul, expire, se
    révoque, et chaque ouverture est inscrite ; Sofia lit l'acte de vente, mais ni un relevé, ni une autre
    pièce, et plus rien une fois le titulaire confirmé ; après l'acte, Nadia ne lit ni les pièces, ni les
    comptes, ni ce que doit ou paie l'acheteur, même pour un appel passé de l'une à l'autre, et Ida ne lit
    ni les paiements, ni l'écart de Nadia ; le jeton du lien ne se retrouve dans aucun journal ; l'adresse
    et le courriel d'Ida, envoyés par Bruno, ne reviennent que chez Sofia, jusqu'à sa confirmation, et
    jamais dans le dossier de vente ; Nadia et Ida lisent les mêmes dates et la même procuration, sans aucun
    montant de l'autre ; le signalement ne se lit que chez Bruno et Sofia, pas chez Nadia, Paul ni le
    commissaire, et il n'ouvre à Sofia ni la séance, ni le dossier ; après un remplacement, Sofia ne lit
    plus ni la pièce, ni les coordonnées de l'ancien constat, et Nadia et Paul ne voient pas qu'il a existé,
    constat sans suite et motif compris ; après une clôture, Nadia et Ida lisent le même exercice clos, et
    chacune sa seule ligne d'écriture ; Sofia ne confirme pas la correction d'une vente qu'elle a constatée,
    ni n'en lit un montant, le motif, l'aperçu du calcul ou l'avertissement montré à Bruno, et ne relit plus
    rien une fois la correction confirmée ; la trace de l'avertissement ne se modifie ni ne se supprime ;
    l'avertissement dit à Sofia le jour de l'assemblée oubliée, sans son contenu ni aucune procuration, et
    qu'une correction attend sur le lot, sans montant ni motif ; Sofia ne corrige aucun titulaire sans
    constat, ne confirme pas une correction pour un lot à elle, ni avec un code de plus de quinze minutes ;
    après une correction, la personne remplacée n'ouvre plus l'ACP, ne lit que ses paiements et son avoir
    dans « toutes mes données », et la bonne personne ne lit pas ces paiements ; avec un code de plus de
    quinze minutes, Bruno ne constate ni vente, ni correction, d'une vente ou de titulaires, ni « sans
    suite » ; lien expiré, retiré ou inconnu, la réponse est la même et ne nomme ni l'ACP, ni le lot, ni une
    personne ; Lin ne voit pas le retard d'une vente ; passé la limite d'ouvertures, la réponse ne dit pas
    si le lien existe, et une autre origine ouvre encore le sien ; dossier de la vente de A2, avec un litige
    contre Nadia, puis un litige contre une autre personne, avec et sans pièce : il a la même forme, sans
    partie adverse, ni pièce, ni marque, ni avertissement, pour le notaire, Nadia et Ida ; litige en cours
    ou fini, qui retient des votes : le dossier ne donne ni « en cours » pour ces votes, ni leur dernier
    jour.

#### FR-044 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était,
  **afin de** comprendre une décision ancienne.
- **Règles** : A4. **Brief** : capacité 3.
- **Critères** :
  - À la date de l'assemblée, je vois les lots, les titulaires et les titres de ce jour.
  - Une correction faite depuis est signalée.
- **Tests** :
  - `@happy` : état du 12 mars 2027, lu en juillet : Nadia est titulaire de A2, 160 quotités, et Bruno est
    syndic, alors que A2 est à Ida depuis le 15 juin.
  - `@negative` : date future, refusée et rien ne s'affiche (cas 4).
  - `@edge` : date avant l'inscription, rien à montrer et l'écran le dit ; jour d'un changement de
    syndic, les deux titres sont montrés avec leurs dates.
  - `@security` : la lecture passée suit les droits d'aujourd'hui.

#### FR-045 : Gérer ses données personnelles
- **En tant que** personne, **je veux** lire, corriger et faire effacer mes données,
  **afin d'**exercer mes droits.
- **Règles** : A5, G12, G17, M2, M3, M21, S5. **Loi** : RGPD, articles 12, 15 à 18 ([fiche des données
  personnelles](protection-des-donnees.md)). **Brief** : capacité 3.
- **Critères** :
  - Corriger mon adresse ne change aucun acte.
  - **Toutes mes données** donne mes données, et dit pour chaque sorte : à quoi elle sert, qui la lit,
    combien de temps elle est gardée, sur quelle base, et d'où elle vient si je ne l'ai pas donnée. La page
    dit aussi mes droits, et comment se plaindre à l'Autorité de protection des données. (RGPD, articles 13
    à 15 ; la forme est décidée par délégation du PO)
    - **La base de chaque sorte** est celle du
      [registre](protection-des-donnees.md#1-registre-des-traitements). Elle y est proposée : elle se valide
      avant toute donnée réelle. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Avertissements.** Une sorte à part : ceux que j'ai lus avant de continuer, avec leurs phrases,
      l'acte et le moment. Ils sont gardés comme l'acte. Qui lit l'acte lit ces phrases, jamais que c'est
      moi, sauf l'exception des votes (FR-023). (Décidé par délégation du PO)
      - **Exception des votes** (FR-023). J'ai tenu la séance et lu un tel avertissement : une fois le PV
        transmis, ma page dit encore l'acte, le cas et le moment, sans la phrase. (Décidé par délégation du
        PO, à confirmer par l'ASBL)
    - **Mes votes.** Une fois le PV transmis, la page donne mon vote noté à chaque point, et dit jusqu'à
      quand il est gardé : cinq mois après l'assemblée, ou la fin d'un litige qui attaque une de ses
      décisions, plus un mois (FR-023). Effacé, il n'est plus rendu. (Décidé par délégation du PO, à
      confirmer par l'ASBL)
    - **Lecteurs de mon identité.** La personne qui convoque sans syndic en fait partie : mon nom, et mon
      adresse si un recommandé m'est posté (FR-008). (Décidé par délégation du PO)
  - **Sans compte**, je m'adresse par écrit à mon syndic, ou au contact de la page « à propos » (section 8).
    La réponse vient sous un mois. (RGPD, article 12) Qui répond, au nom de qui, attend l'ASBL.
  - Un nouveau courriel sert une fois confirmé par le lien qu'il a reçu, sans mot de passe à
    poser. L'ancien est prévenu.
  - Cette règle vaut pour qui a un compte. Avant l'usage du premier lien, c'est l'administratrice qui
    remplace le courriel et corrige l'adresse (FR-002).
  - Changer de courriel est un geste sensible : il faut s'être connecté depuis moins de quinze
    minutes. Corriger une adresse ou un téléphone ne le demande pas. (Décidé par délégation du PO)
  - Nadia voit qui a demandé la liste où elle figure, par son nom, et quand. De même pour qui a lu son
    adresse afin de poster une convocation (FR-008). (Décidé par délégation du PO)
  - Un effacement est refusé tant qu'un titre est en cours. Refusé, il ne ferme rien. Ensuite, la fiche est
    effacée et les actes gardent l'identifiant.
    - Être le mandataire désigné d'un lot (FR-013) le retient aussi, même sans en être titulaire.
      L'effacement passe au jour où la désignation d'un autre mandataire prend effet, ou une fois la
      désignation finie (FR-013). Un titre ou une désignation dont le jour d'effet est à venir le retient
      comme s'il était en cours. Représenter une société dans un titre en cours ou à venir le retient comme
      un titre à son nom ; une fois ce titre fini, il passe (FR-004), sauf pour une société syndic,
      ci-dessous. Le refus dit laquelle des trois raisons joue : un titre, y compris de représentant, une
      désignation comme mandataire d'un lot, ou un dossier à remettre. Il dit aussi quoi faire, quel
      événement y met fin, et les deux recours : l'Autorité de protection des données, et le juge. (RGPD,
      article 12, § 4) (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Dossier à remettre.** Un mandat de syndic échu, révoqué ou terminé par une démission n'est plus un
      titre en cours. Mais l'effacement attend que Bruno ait remis un dossier complet : remise déclarée, et
      une pièce ou une explication pour chaque élément (FR-042). Il attend même si Claire est déjà en
      fonction. (PO, 2026-12-27, à confirmer par l'ASBL avant toute donnée réelle) La fin de sa lecture,
      après 90 jours, ne le libère pas non plus. Un syndic reconduit n'a plus de dossier à remettre : son
      titre en cours retient l'effacement. (Décidé par délégation du PO) Le refus dit que l'effacement
      passera une fois la remise complète, avec une pièce ou une explication pour chaque élément. (Décidé
      par délégation du PO, à confirmer par l'ASBL) Pour une société syndic, cela vaut pour la personne qui
      la représentait, même si la société reste syndic et qu'une autre personne est nommée à sa place.
      (Déduit du modèle, T8 et M3) Un titre clos pour « erreur de saisie » n'ouvre aucune passation : aucune
      remise ne retient l'effacement. (Déduit du modèle, M3)
    - **Titre fini par un décès ou une dissolution** : aucune remise n'est attendue (FR-042), donc aucune ne
      retient l'effacement, y compris pour la personne qui représentait la société dissoute. Les deux autres
      raisons gardent leur effet. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - Le demander est un geste sensible (FR-003). (Décidé par délégation du PO)
    - Réussi, il ferme aussitôt toutes les sessions de la personne, sur tous ses appareils. Ses liens, ses
      codes et son second facteur ne servent plus. Tout se fait d'un seul coup, et la réponse est la
      dernière rendue. Rejoué après une restauration, il ferme aussi les sessions. (Décidé par délégation du
      PO)
    - Il répond « Réussi » une fois sûr de survivre à une panne. Si cette attente échoue, la réponse est
      503, avec sa propre phrase : « Votre effacement est peut-être déjà fait. Si vous ne pouvez plus vous
      connecter, il l'est. » (Décidé par délégation du PO)
    - Réussi, la réponse dit ce qui reste, et pourquoi. Le nom écrit dans un PV reste : le PV est un acte
      validé. (Décidé par délégation du PO, à confirmer par l'ASBL)
    - **Il est définitif.** La fiche effacée ne reçoit plus ni courriel, ni adresse, ni nom corrigé, ni
      lien, ni titre, ni lot, ni désignation : mandataire, délégation, représentant, procuration, personne
      mise sur une liste, sauf celle des signataires d'un PV (FR-024). Cela vaut à la préparation comme à la
      confirmation. Un geste qui la vise ainsi est refusé et rien ne change. La réponse dit que la fiche est
      effacée, et quoi faire. (Décidé par délégation du PO)
    - La personne qui revient est inscrite de nouveau : une fiche neuve, sans lien avec l'ancienne. La
      recherche ne rend jamais une fiche effacée. (Décidé par délégation du PO)
    - L'avoir déjà dû à une personne effacée se rembourse encore (FR-034). Une procuration encore valable
      qui nomme une fiche effacée ne sert plus (FR-022). (Décidé par délégation du PO)
  - **Avant de rouvrir le service** après une restauration, sont rejoués les effacements, les accès fermés
    (FR-050), la fin des titres et des délégations, et les changements de mot de passe, de second facteur,
    de codes de secours et de courriel. Ils viennent d'un journal gardé hors de la machine ([ADR
    0071](../adr/0071-livraison-a-sluis.md)). Ce journal note aussi les gestes sur les fiches (FR-002) et
    les autres gestes de la commande (FR-050). Il garde le geste, les identifiants et le moment, jamais le
    contenu : il dit qu'un mot de passe ou un courriel a changé, sans le donner. Un code de secours utilisé
    compte comme un changement. S'il est absent, illisible, ou s'il y manque un rang, le service ne rouvre
    pas. (Décidé par délégation du PO)
    - **Titre ou délégation** : sa fin est rejouée. Un titre que la sauvegarde ne connaît pas s'inscrit de
      nouveau, comme tout titre (FR-004). Pour un copropriétaire qui n'avait plus de lot, seul son accès à
      l'ACP se ferme : le lot et les comptes attendent un nouveau constat, confirmé (FR-043). (Décidé par
      délégation du PO)
    - **Mot de passe, second facteur, codes de secours, courriel** : l'ancien ne sert plus, et l'ancien
      courriel ne reçoit plus rien. L'accès se rouvre par « mot de passe oublié » ou par un nouveau second
      facteur (FR-003). Un second facteur retiré par la commande est rejoué aussi. (Décidé par délégation
      du PO)
    - **Courriel changé** : la fiche n'en a plus et son compte n'est plus ouvert. Sofia en saisit un autre
      (FR-002) ; pour une administratrice, c'est la commande (FR-050). (Décidé par délégation du PO)
  - **Après une restauration** : la commande liste à l'exploitant les fiches modifiées depuis la sauvegarde
    (identifiants, geste, moment) ; il les transmet à l'administratrice, qui refait les gestes utiles, au
    besoin après la réouverture. La même liste porte les gestes de la commande qui ne se rejouent pas
    (FR-050) : administratrice ajoutée, son adresse corrigée, pièce effacée, nom corrigé. L'exploitant les
    refait **avant** la réouverture, et le confirme à la commande, sauf les gestes qui visent une personne
    effacée depuis : la liste les signale à part, et il n'y a rien à refaire. (Décidé par délégation du PO)
  - Un nom mal écrit se corrige par la commande du serveur (FR-050), pas par la personne ni par Sofia. Les
    actes validés et les PV gardent le nom d'alors. (Décidé par délégation du PO)
  - **En attente** : six points attendent le PO, et rien ne change d'ici là. Ils sont listés en [section
    12](#en-attente-du-po).
- **Tests** :
  - `@happy` : lecture, correction ; nouveau courriel confirmé ; adresse corrigée par la personne, une fois
    son compte ouvert ; sauvegarde restaurée, journal rejoué, puis service rouvert ; Nadia, sans titre en
    cours, demande son effacement : la réponse s'affiche, et c'est la dernière ; Bruno, sans lot, mandat
    échu, révoqué ou terminé par une démission, et remise complète, demande le sien : il passe ; société
    syndic dissoute, aucune remise déclarée : Claire, qui la représentait, sans lot, demande le sien, il
    passe ; titre de Bruno, sans lot, clos pour « erreur de saisie » : le sien passe, sans remise ; Nadia
    ouvre « toutes mes données » : chaque sorte dit son usage, ses lecteurs, sa durée, sa base et sa
    source ; Bruno y lit l'avertissement « aucune pièce » lu avant de valider une facture, avec son moment ;
    Omar y lit, parmi les lecteurs de son identité, la personne qui convoque sans syndic ; Nadia y lit, le
    12 août 2027, son vote « pour » la toiture du 12 mars, PV transmis le 2 avril, avec sa fin, le 12 août.
  - `@negative` : effacement par un copropriétaire en titre ; journal absent, illisible ou avec un rang
    manquant après une restauration, le rejeu échoue, le dit, et le service ne rouvre pas ; un geste de la
    commande est dans la liste et n'est pas confirmé : le service ne rouvre pas ; effacement refusé, les
    sessions restent ouvertes ; Nadia, sans titre en cours mais mandataire désignée du lot C2, demande son
    effacement : c'est refusé, et le refus dit qu'un autre mandataire est à désigner ; Bruno, sans lot,
    mandat échu, révoqué ou terminé par une démission, et dossier pas remis, ou remis incomplet : c'est
    refusé (cas 3), le refus nomme le dossier à remettre, l'événement qui y met fin et les deux recours, et
    rien ne change ; Claire ne représente plus la société, qui reste syndic avec une autre personne, et son
    dossier n'est pas remis, ou l'est incomplet : même refus (cas 3), qui nomme le dossier à remettre ;
    Claire représentait la société dissoute et reste mandataire désignée du lot C2 : refusé (cas 3), et le
    refus nomme cette désignation, sans aucun dossier à remettre.
  - `@edge` : avertissement montré, puis geste abandonné : rien n'est inscrit et la sorte « avertissements »
    ne le montre pas ; aucun avertissement lu, la sorte est vide et le dit ; le 13 août 2027, le vote de
    Nadia n'y est plus ; retenu par un litige, il y est encore, et la page le dit ; Bruno a lu
    l'avertissement « voix sans droit » en tenant la séance : avant le PV transmis, sa page montre la
    phrase, l'acte, le cas et le moment, après, l'acte, le cas et le moment, sans la phrase ; nom présent
    dans un PV, l'effacement passe et la réponse dit que ce nom reste, et pourquoi ; sauvegarde d'avant un
    effacement et d'avant une fermeture, les deux sont rejoués ; journal rejoué deux fois, même résultat ;
    adresse d'Omar corrigée après la sauvegarde, sa fiche est dans la liste, le service rouvre, puis Sofia
    refait le geste ; Rosa ajoutée comme administratrice et son adresse corrigée après la sauvegarde : les
    deux gestes sont dans la liste, l'exploitant les refait et les confirme, puis le service rouvre ; pièce
    effacée et nom d'Omar corrigé après la sauvegarde : même liste, même suite ; Rosa ajoutée, puis effacée,
    après la sauvegarde : l'ajout est signalé à part, et le service rouvre sans lui ; effacement de Nadia
    qui n'est pas encore sûr de survivre à une panne : 503, avec sa phrase, sans dire ce qui reste ; rien
    depuis la sauvegarde, la liste est vide et le dit ; sauvegarde d'avant la clôture du titre de Bruno, son
    titre est clos à la réouverture ; de même pour la délégation d'Anne ; titre de Claire inscrit depuis, il
    s'inscrit de nouveau ; Nadia n'avait plus de lot, son accès à l'ACP est fermé, et A2 attend un nouveau
    constat ; mot de passe de Paul changé depuis, il passe par « mot de passe oublié » ; second facteur de
    Bruno retiré ou remplacé depuis, il en prépare un nouveau ; courriel de Nadia changé depuis, sa fiche
    n'en a plus, Sofia en saisit un autre et le nouveau lien ouvre le compte ; courriel de Sofia changé
    depuis, la commande le ressaisit ; Ève désignée ensuite mandataire de C2 à la place de Nadia : la même
    demande d'effacement passe au jour où cette désignation prend effet, et reste refusée la veille ; de
    même si Ève et Marc, qui avaient désigné Nadia, vendent C2 ; titre inscrit, ou désignation, qui commence
    le mois suivant, l'effacement est refusé dès aujourd'hui ; Claire, sans titre à son nom, représente la
    société syndic des Tilleuls : son effacement est refusé, « titre_en_cours », de même si ce titre
    commence le mois suivant ; ce titre clos à deux (FR-004), et le nouveau nommant une autre personne,
    l'effacement de Claire attend la remise complète de son dossier, puis passe, et celui de cette personne
    est refusé ; société dissoute la veille, sans successeur : l'effacement de Claire passe, sans pièce ni
    explication demandée ; Bruno, sans lot, a son mandat de syndic échu : son effacement est refusé, même
    une fois Claire en fonction, puis passe dès la remise complète, au trente-cinquième jour comme au
    dixième ; remise incomplète déclarée, il est encore refusé, et passe une fois le dernier élément
    expliqué ; au quatre-vingt-onzième jour sans remise, il est encore refusé ; Bruno reconduit, le refus
    nomme le titre en cours ; Claire représentait la société dont le mandat est échu : même refus, jusqu'à
    la remise ; Nadia, effacée, achète un autre lot : Sofia l'inscrit de nouveau, avec le même courriel,
    c'est accepté, et « toutes mes données » ne montre rien d'avant l'effacement.
  - `@security` : personne n'agit sur la fiche d'un autre sans y avoir droit ; Nadia, qui lit la facture,
    lit les phrases de son avertissement, sans savoir qui les a lues avant de continuer ; « toutes mes
    données » de Nadia ne montre aucun avertissement lu par Bruno, ni le vote d'une autre personne ; après
    le PV transmis, aucune réponse, même à Bruno, ne porte la phrase d'un avertissement de l'exception des
    votes ; un courriel non confirmé ne remplace pas l'ancien ; changer de courriel avec une session d'une
    heure est refusé ; après une restauration, un accès fermé reste fermé : mot de passe, sessions et liens
    d'avant sont refusés ; un ancien mot de passe, un ancien second facteur, un code de secours déjà utilisé
    et un ancien lien sont refusés ; un ancien courriel ne reçoit rien ; un titre clos n'ouvre rien ; une
    pièce effacée après la sauvegarde ne s'ouvre pour personne à la réouverture ; le journal et la liste ne
    contiennent ni secret, ni nom, ni courriel, ni adresse, ni motif, ni contenu de pièce ; demander son
    effacement avec un code de plus de quinze minutes est refusé et rien ne change ; après un effacement,
    une seconde session, un ancien lien et un ancien code sont refusés ; la recherche du nom de Nadia,
    effacée, ne rend pas sa fiche ; le refus fait à Bruno ne dit rien du contenu du dossier, au jour 91
    comme avant, ni rien de postérieur à la fin de son mandat.

#### FR-046 : Prévenir les copropriétaires
- **En tant que** copropriétaire, **je veux** être prévenu de ce qui change qui peut
  agir, **afin de** réagir.
- **Règles** : A1, A2, A5, A7, A8, B2, B3, C1, C8, C15, C16, C19, M2, M21, S2, S4, S5, T10. **Brief** :
  capacités 2 et 3.
- **Critères** :
  - Titre inscrit, clos ou en attente depuis deux jours, fin de mandat en attente depuis deux jours
    (FR-004), jugement en attente depuis deux jours (FR-027), mandat bientôt échu, mandat échu, action en
    justice, dépannage, second facteur retiré ou accès fermé par la commande du serveur (FR-050) : une
    annonce est visible dans le produit et part par courriel. Une annonce importante reste en tête jusqu'à
    sa date utile ; les autres suivent, la plus récente d'abord. KoproGo ne note pas qui l'a lue. (Décidé
    par délégation du PO)
  - **Textes.** Le texte de chaque annonce, et jusqu'à quand elle reste en tête, sont fixés dans le modèle,
    sous [« Ce que disent les annonces »](../domaine/modele-de-domaine.md#ce-que-disent-les-annonces).
    L'écran les reprend mot pour mot. Quand un motif s'annonce et manque, l'annonce dit « Motif non donné ».
    Le courriel ne reprend ni montant, ni IBAN, ni nom. (Décidé par délégation du PO)
  - **Mandat bientôt échu**, 90 jours avant le dernier jour, au syndic et à tous les copropriétaires : « Le
    mandat de syndic de Bruno Exemple se termine le 31 mars 2028. Sans nouveau syndic, plus aucun paiement
    ne partira ensuite. L'assemblée doit se tenir et en nommer un avant cette date. » Elle reste en tête
    jusqu'au dernier jour, ou jusqu'à l'inscription du syndic suivant (FR-008). (PO, 2026-12-27, pour
    l'alerte ; le reste est décidé par délégation du PO)
  - **Mandat échu**, le lendemain du dernier jour, à tous les copropriétaires : « Le mandat de syndic de
    Bruno Exemple s'est terminé le 31 mars 2028, sans successeur. Aucun paiement ne peut partir avant qu'un
    syndic soit en fonction. » Elle reste en tête jusqu'à l'entrée en fonction d'un syndic. (Décidé par
    délégation du PO)
  - **Écriture corrective** (FR-035), à chaque personne qui a une ligne, et à elle seule, même si elle n'a
    plus de lot : « Vos comptes ont été corrigés le 20 mars 2028 pour l'exercice 2027, déjà clos. Le détail
    se lit dans vos comptes. » Elle ne reste pas en tête. (Décidé par délégation du PO)
  - Décision antérieure à KoproGo, ou d'une assemblée tenue hors de KoproGo, inscrite : tous les
    copropriétaires sont prévenus, à chaque fois. L'annonce dit la date de l'assemblée, ce que la décision
    fonde (budget, contrat, seuil ou acte modificatif), et mène au PV.
  - Compte bancaire de l'ACP inscrit ou changé : tous sont prévenus aussitôt. Dans un courriel
    groupé, ce geste vient en premier, nommé.
  - Second facteur retiré, ou accès fermé : cette ligne vient avant toutes les autres dans un courriel
    groupé, même un changement de compte. Le courriel ne nomme personne. L'annonce, dans le produit, dit
    qui et quand, jamais pourquoi. Le texte se fixe dans
    [securite.md, § 5](securite.md#5-ce-que-chaque-test-doit-voir). (Décidé par délégation du PO)
  - Pièce retirée (FR-050) : les ACP concernées sont prévenues. L'annonce dit quelle pièce et quand, jamais
    pourquoi. Exception : la partie adverse d'un litige n'est pas prévenue du retrait d'une pièce faite pour
    ce litige (FR-027). Une pièce déjà commune suit la règle ordinaire. (Décidé par délégation du PO)
  - Nom corrigé (FR-050) : la personne et ses ACP sont prévenues. L'annonce ne redonne pas l'ancien nom.
    (Décidé par délégation du PO)
  - Pour ces annonces, second facteur retiré, accès fermé et nom corrigé, un titre où la personne représente
    une société compte comme un titre à son nom. (Décidé par délégation du PO, à confirmer par l'ASBL) Un
    mandat de syndic échu n'est plus un titre en cours, et ne compte pas (FR-050). (Déduit de M2)
  - Premiers titulaires d'un lot corrigés (FR-043) : seules la personne remplacée et la bonne personne sont
    prévenues, à la confirmation. (Décidé par délégation du PO)
  - Mandataire d'un lot inscrit (FR-013) : chaque titulaire du lot est prévenu, à chaque inscription.
    L'annonce dit le lot, la personne désignée et le jour. Le courriel ne nomme personne. (Décidé par
    délégation du PO)
  - Décision annulée ou réformée par un jugement (FR-026) : tous les copropriétaires sont prévenus.
    L'annonce dit la décision et le jour du jugement, sans ouvrir la pièce à qui ne peut pas la lire. Si la
    décision reprend ensuite son effet, tous sont prévenus de la même façon. (Décidé par délégation du PO)
  - **Un jugement attend** (FR-027), au bout de deux jours, à l'ACP : « Un jugement inscrit par le syndic
    attend l'accord d'un administrateur depuis deux jours. D'ici là, il ne change rien. » L'annonce reste en
    tête jusqu'à l'accord, ou jusqu'à un autre jugement qui le remplace. (Décidé par délégation du PO)
  - Paiement contre-passé (FR-034) : le copropriétaire au nom de qui il était inscrit est prévenu, même
    s'il n'a plus de lot. Le courriel ne dit pas le montant. Un payeur sans fiche n'est pas prévenu.
    (Décidé par délégation du PO)
  - Avoir rendu (FR-034) : la personne à qui il est rendu est prévenue, elle seule, même si elle n'a plus de
    lot. L'annonce dit si c'est sur le compte d'où l'argent est venu, sur un autre ou en espèces, sans
    montant ni IBAN. (Gardé par le PO le 2026-12-26)
  - Titulaires inscrits par Sofia sur un lot né d'une correction, avant le premier titre de syndic (FR-012),
    ou titulaires oubliés, inscrits après lui (FR-013) : tous les copropriétaires sont prévenus. L'annonce
    dit le lot et le jour, sans nommer personne. (Décidé par délégation du PO)
  - Inscription de l'ACP remplacée (FR-001), acte de base corrigé pour erreur de saisie (FR-012), budget
    antérieur remplacé (FR-030) : tous les copropriétaires sont prévenus. (Décidé par délégation du PO)
  - Convocation, PV et appel de fonds ont aussi leur annonce. Elle mène au document, sans second
    courriel.
  - **PV déposé par le syndic** à la place de la personne qui a convoqué (FR-008) : l'annonce du PV ajoute
    « Le syndic l'a déposé à la place de la personne qui a convoqué. » Cette personne la reçoit aussi, même
    sans titre, tant que son compte est ouvert. (Décidé par délégation du PO)
  - Omar n'a pas de courriel, ou le sien est à confirmer (FR-002) : l'annonce se poste. Dans chaque ACP où
    Omar a un titre, le syndic et le conseil voient qu'il faut la lui poster, chacun pour son ACP : son nom
    et son lot, ou son nom seul s'il n'a pas de lot. Ni adresse, ni courriel, ni téléphone, ni la raison du
    papier. Pour la convocation et le PV d'une assemblée sans syndic, la personne qui a convoqué le voit
    aussi, jusqu'au PV transmis. Deux lettres font exception, dites plus bas : adresse corrigée et accès
    fermé. (Décidé par délégation du PO)
  - Courriel ajouté, remplacé ou retiré sur la fiche d'Omar (FR-002) : cette annonce n'est que pour Omar,
    sauf s'il est syndic ou représentant d'une société syndic, et se poste, comme ci-dessus. Elle ne montre
    pas ce courriel. Si personne d'autre qu'Omar, au syndic ou au conseil, n'a de compte ouvert dans l'ACP,
    ou s'il n'a de titre dans aucune ACP, Sofia voit qu'il faut la poster. Elle ne voit aucune autre
    annonce de l'ACP. (Décidé par délégation du PO)
  - Le même geste sur la fiche d'un syndic au compte pas ouvert, ou du représentant d'une société syndic :
    tous les copropriétaires de chaque ACP où son titre est inscrit sont prévenus, sans lire le courriel.
    (Décidé par délégation du PO)
  - Limite de la 0.1.0 : les autres annonces à poster de cette ACP attendent qu'un compte de syndic ou de
    membre du conseil y soit ouvert.
  - **Qui poste quand l'adresse change** : l'administratrice poste elle-même l'annonce d'une adresse
    corrigée, aux deux adresses, qu'elle connaît. Le syndic et le conseil voient seulement qu'une
    adresse a changé, sans la lire. L'avis de fermeture d'un accès est posté par l'exploitant, à
    l'adresse vérifiée ; les ACP voient seulement l'annonce. (Décidé par délégation du PO)
  - Ces deux lettres se postent toujours ainsi, même si un syndic ou un membre du conseil a un compte
    ouvert, et même si Omar n'a aucun titre. Aucune annonce ne montre une adresse.
- **Tests** :
  - `@happy` : mandat bientôt échu, 90 jours avant, puis mandat échu ; écriture corrective, Nadia et Ida
    sont prévenues ; budget antérieur inscrit par Bruno, Nadia et Lin sont prévenus ; Paul, du conseil, voit
    qu'il faut poster l'annonce à Omar ; pièce retirée, l'ACP est prévenue ; nom d'Omar corrigé, Omar et ses
    ACP sont prévenus ; acte de base corrigé, tous le sont ; adresse d'Omar corrigée, Sofia voit qu'elle
    doit lui poster l'annonce, et le syndic et le conseil voient seulement qu'une adresse a changé ;
    mandataire de C2 inscrit, Ève et Marc sont prévenus ; décision annulée, tous le sont ; cette décision
    reprend son effet, tous le sont encore ; mandat de Bruno fini par une révocation « sans quorum », tous
    le sont, et lui aussi ; de même par une révocation avec quorum, un jugement ou une démission ; fin de ce
    mandat préparée et pas confirmée depuis deux jours, l'ACP est prévenue, quel que soit le motif ;
    paiement de Nadia contre-passé, elle l'est ; courriel de Claire, syndic au compte pas ouvert, remplacé,
    tous le sont ; avoir de Paul rendu, sur le compte d'où l'argent est venu, sur un autre ou en espèces,
    Paul est prévenu ; chaque annonce porte le texte du modèle ; décision d'une assemblée tenue hors de
    KoproGo, tous sont prévenus ; ACP corrigée sans motif, l'annonce dit « Motif non donné » ; jugement
    inscrit par Bruno, partie adverse, le 10 mars 2028 et pas confirmé : l'annonce part au bout de deux
    jours ; PV du 12 mars 2027 déposé par Claire à la place de Paul : l'annonce le dit, à tous et à Paul.
  - `@negative` : annonce écrite ou retirée par Bruno, refusée : KoproGo seul les fait naître (cas 4) ;
    mandataire refusé, ou contre-passation refusée, rien n'est annoncé ; remboursement refusé, rien n'est
    annoncé ; correction abandonnée ou refusée, aucune écriture n'est annoncée ; fin du mandat de Bruno
    inscrite par une seule personne, refusée (cas 5), et rien n'est annoncé ; PV refusé au dépôt de Claire,
    rien n'est annoncé.
  - `@edge` : dix annonces le même jour, un seul courriel ; courriel en échec, l'annonce reste visible ;
    adresse d'Omar corrigée, aucun courriel ne part ; Omar, sans courriel, est à prévenir sur papier ; un
    même PV cité par deux budgets donne deux annonces ; le même jour, un second facteur retiré, un compte
    changé et un titre inscrit : un seul courriel, dans cet ordre ; courriel d'Omar à confirmer : ses
    annonces restent à poster ; une fois le lien utilisé, les suivantes partent par courriel ; Omar a un
    titre dans deux ACP : chaque syndic voit qu'il faut poster, pour son ACP ; courriel ajouté pour Omar,
    sans aucun titre, ou dans une ACP où nul autre, syndic ou conseil, n'a de compte ouvert : Sofia voit
    qu'il faut poster cette annonce ; adresse corrigée alors que Bruno, syndic, a un compte ouvert : Sofia
    poste quand même l'annonce, aux deux adresses ; accès d'Omar fermé : l'exploitant poste l'avis à
    l'adresse vérifiée, pas à l'ancienne, et ni le syndic, ni le conseil, ni Sofia ne le voient à poster ;
    Claire est syndic de deux ACP, compte pas ouvert, et son courriel est retiré : chaque ACP a son annonce
    à tous ; paiement contre-passé de Nadia, qui n'a plus de lot, elle est prévenue ; décision réformée,
    tous sont prévenus ; convocation du 12 mars, en tête jusqu'à ce jour, puis à sa date parmi les autres ;
    Omar sans lot, son nom seul est à poster ; syndic suivant inscrit 40 jours avant l'échéance, l'alerte
    quitte la tête et l'annonce de mandat échu ne part pas ; Nadia n'a plus de lot, et reçoit l'annonce de
    l'écriture corrective ; fin de mandat en attente, confirmée ou mandat fini autrement : l'annonce
    d'attente quitte la tête ; devis commun cité par un litige contre Nadia, puis retiré : Nadia est
    prévenue comme les autres, et rien ne lui dit qu'un litige le citait ; jugement confirmé avant deux
    jours, aucune annonce d'attente ; confirmé après, ou remplacé par un autre jugement, l'annonce quitte la
    tête ; Paul, sans titre et compte ouvert, reçoit l'annonce du PV, compte fermé, non.
  - `@security` : le courriel ne contient ni montant, ni IBAN, ni donnée d'un autre ; une décision
    antérieure n'entre jamais sans son annonce, même si le courriel échoue ; une annonce ne mène qu'à ce que
    la personne peut lire ; Nadia ne voit pas à qui poster ; le courriel sur le second facteur de Bruno ne
    contient pas son nom ; l'annonce d'un courriel ajouté ne va ni à Nadia, ni à Lin, et ne montre pas ce
    courriel ; dans une ACP où nul autre n'a de compte ouvert, Sofia ne voit que l'annonce née de son
    geste ; l'annonce d'une adresse corrigée ne montre ni l'ancienne, ni la nouvelle ; Bruno et Paul voient
    qu'une adresse a changé, sans la lire, et Nadia ne voit rien ; l'annonce d'une pièce retirée ne dit ni
    le motif, ni son contenu ; pièce faite pour un litige contre Nadia, retirée : Nadia n'a ni annonce, ni
    courriel, et rien ne change pour elle sur le litige ni dans sa liste ; une correction de titulaires
    n'est annoncée ni à Lin, ni à Paul ; l'annonce d'un mandataire de C2 ne va qu'à Ève et Marc ; le
    courriel d'un paiement contre-passé ne dit aucun montant ; l'annonce sur le courriel d'un syndic ne le
    montre pas ; la liste à poster est absente pour Nadia, et ne donne à Paul ni adresse, ni courriel, ni
    raison ; sans syndic, qui a convoqué ne la lit plus une fois le PV transmis ; aucun lecteur n'apprend
    qui a lu une annonce ; l'annonce d'une écriture corrective ne dit aucun montant et ne va ni à Lin, ni à
    Paul ; le courriel sur le mandat de Bruno ne contient pas son nom ; l'annonce d'un jugement en attente
    ne dit ni l'issue, ni le litige, ni qui est partie adverse ; l'annonce du PV déposé par Claire ne nomme
    pas Paul et ne dit aucune raison.

### Module : Serveur

#### FR-050 : Créer les administratrices, rendre ou fermer un accès, réparer une saisie
- **En tant que** personne qui tient le serveur, **je veux** une commande pour ces gestes,
  **afin que** personne ne puisse les faire depuis le réseau.
- **Règles** : A1, A5, M2, S3, S5, T3. **Décision** : [ADR
  0069](../adr/0069-identite-et-donnees-personnelles.md).
- **Critères** : (Décidé par délégation du PO)
  - Retirer un second facteur, fermer un accès, effacer une pièce et corriger un nom passent par cette
    commande, toujours avec un motif et une trace, et les ACP concernées sont prévenues. (Gardé par le PO le
    2026-12-26) Ici, et ici seulement, le motif reste obligatoire : il protège les comptes (cas 5).
  - KoproGo démarre sans aucun compte, ni mot de passe par défaut. La commande se lance sur le
    serveur. Aucune route ne la joint, et le contrat d'API n'en a pas.
  - **Première administratrice.** La commande reçoit le nom, l'adresse et le courriel de Sofia, et
    crée sa fiche. Sofia reçoit un lien d'activation à usage unique, choisit son mot de passe, puis
    prépare son second facteur (FR-003). Avant cela, aucun geste d'administratrice ne passe.
  - Le courriel de Sofia est à confirmer (FR-002). Tant que son compte n'est pas ouvert, la commande se
    relance avec un autre courriel et un motif. Elle garde la fiche, annule l'ancien lien et en envoie un
    nouveau. Une fois le compte ouvert, elle refuse. Elle ne crée jamais une seconde fiche.
  - Si le courriel donné est déjà sur la fiche d'une autre personne, c'est refusé et rien ne change.
  - **Courriel et adresse d'une administratrice** (FR-002). Tant que son compte n'est pas ouvert, la
    création relancée remplace le courriel, et un geste de la commande corrige l'adresse, avec un motif et
    une trace. L'exploitant poste l'avis à l'ancienne et à la nouvelle adresse. Une fois le compte ouvert,
    la personne les change elle-même (FR-045). Si elle ne le peut plus, son accès se ferme, avec l'adresse
    vérifiée, puis la commande lui rend sa qualité avec un autre courriel. (Décidé par délégation du PO)
  - Si cette personne est aussi syndic, son courriel changé avant l'ouverture du compte est annoncé à tous
    (FR-046). (Décidé par délégation du PO)
  - **Autre administratrice.** S'il en existe une, la création de la première est refusée. Une seule
    exception : la personne ajoutée n'a pas encore ouvert son compte, et son courriel est à remplacer. La
    création relancée, avec un motif, remplace le courriel de la fiche visée et n'en crée pas d'autre. Une
    autre commande en ajoute, avec un motif et une trace. Elle marche aussi quand il n'en reste aucune.
    Elle n'est refusée que si aucune n'a jamais été créée : c'est alors la commande de création. Si la
    personne a déjà une fiche, la commande la vise et n'en crée pas d'autre. Sinon elle en crée une, avec
    un courriel à confirmer (FR-002). Les administratrices en place sont prévenues par courriel. S'il n'en
    reste pas, personne n'est à prévenir.
  - **Administratrice qui part** : la commande ferme son accès, comme ci-dessous. Si c'est la dernière,
    elle avertit, et ferme. La fermeture de son accès met fin à sa qualité d'administratrice.
    Pour l'unique, la commande de création relancée la lui rend, sur la même fiche. Ses autres
    titres ne changent pas. (Décidé par délégation du PO)
  - Il est conseillé, pas obligatoire, d'ajouter la remplaçante avant de fermer l'accès de la dernière. La
    commande le rappelle dans son avertissement.
  - Sofia inscrit ensuite une ACP, et n'y a aucun titre.
  - **Second facteur perdu.** Bruno a perdu son téléphone et ses codes de secours. Une administratrice
    vérifie son identité hors du produit, puis demande le retrait à l'exploitant du serveur, qui seul
    peut lancer la commande. Le motif est obligatoire. La commande retire le second facteur, annule
    les codes de secours et ferme toutes les sessions de Bruno. Son mot de passe ne change pas.
  - **Unique administratrice.** Sofia est seule administratrice et a perdu le sien. L'exploitant
    vérifie lui-même son identité hors du produit, et le dit dans le motif. La trace est la même, et
    toutes les ACP inscrites sont prévenues.
  - **Fermer un accès.** Après la même vérification d'identité, et avec un motif, la commande ferme
    l'accès d'une personne. Elle retire tout ce qui en dépend : sessions, liens, mot de passe, second
    facteur, codes de secours, courriel, et accord à être convoqué par courriel (FR-021).
    - La commande reçoit l'adresse postale, vérifiée avec l'identité. Elle l'inscrit dans la fiche et
      efface le téléphone. L'exploitant poste lui-même l'avis sur papier, à cette adresse.
    - Les liens de vente créés sous cet accès sont retirés aussi (FR-043).
    - Elle liste à l'exploitant les délégations et les changements de compte bancaire faits sous cet accès,
      à relire. Elle ne les annule pas. La liste part de l'ouverture de l'accès.
    - **Ouverture d'un accès** : le moment où le lien d'activation est utilisé et où le compte s'ouvre. Il
      s'inscrit une seule fois. Mot de passe reposé, second facteur refait, courriel changé ou titre inscrit
      ne le changent pas. L'accès fermé, la liste est donnée, puis ce moment s'efface. Un accès rouvert en a
      un nouveau. S'il manque, la liste prend tout, et le dit. (Décidé par délégation du PO)
    - Après une restauration, la fermeture est rejouée (FR-045).
    - La fiche revient sans courriel. Sofia peut ensuite en saisir un autre (FR-002). Pour
      l'unique administratrice, la commande de création se relance, comme ci-dessus.
    - Ses ACP sont prévenues comme pour un second facteur retiré. Elles voient seulement l'annonce, et
      n'ont rien à poster à la personne (FR-046).
    - Les actes validés restent, et se corrigent par leurs voies ordinaires.
  - **Effacer une pièce déposée à tort.** Après une demande vérifiée hors du produit, et avec un motif, la
    commande reçoit l'identifiant de la pièce et en efface le contenu. Restent son empreinte, sa date et la
    trace. L'acte qu'elle prouvait reste et cite une pièce retirée. Une nouvelle pièce peut être déposée
    (FR-040). Les ACP concernées sont prévenues, sans le motif (FR-046). (À confirmer par un juriste)
  - **Corriger l'orthographe d'un nom.** Après la même vérification, sur pièce et avec un motif, la commande
    corrige l'orthographe du nom sur la fiche, et elle seule. Rien d'autre n'y change. Les
    actes validés et les PV gardent le nom d'alors. La personne et ses ACP sont prévenues. Changer de
    personne reste un constat (FR-043) ou un autre titre (FR-004), jamais cette commande.
  - La commande refuse tout geste sur une fiche effacée, et le dit (FR-045). (Décidé par délégation du PO)
  - Après une restauration, l'exploitant refait ces deux gestes avant la réouverture, comme l'ajout d'une
    administratrice et son adresse corrigée, sauf les gestes qui visent une personne effacée depuis :
    signalés à part, rien à refaire. Un second facteur retiré est rejoué (FR-045).
  - KoproGo conseille d'avoir deux administratrices, sans l'imposer. La commande le rappelle quand elle
    crée la première, et quand elle retire le second facteur de l'unique administratrice.
  - Bruno ne peut plus agir comme syndic tant qu'il n'a pas préparé un nouveau second facteur. Il lit
    encore sa part, comme copropriétaire.
  - Chaque ACP où Bruno a un titre qui exige le second facteur en est prévenue, dans la même
    transaction. L'annonce dit qui et quand, jamais pourquoi. Pour une administratrice, toutes les
    ACP inscrites sont prévenues. Bruno reçoit aussi un courriel.
  - **Représentant d'une société.** Claire n'a pas de titre à son nom, mais représente une société dans une
    ACP : ce titre compte comme le sien pour prévenir cette ACP d'un second facteur retiré, d'un accès fermé
    ou d'un nom corrigé. (Décidé par délégation du PO, à confirmer par l'ASBL)
  - **Mandat échu.** Il n'est plus un titre en cours, et ne compte pas pour ces mêmes annonces. (Déduit de
    M2) Si Bruno a un lot, son titre de copropriétaire suit la règle de tout copropriétaire.
  - Les textes de l'annonce et des courriels, leurs destinataires et le contenu du motif sont fixés dans
    [securite.md, § 5](securite.md#5-ce-que-chaque-test-doit-voir). Le motif nomme une fonction, jamais
    une personne.
  - Chaque usage de la commande laisse une trace : quel geste, sur quel identifiant de personne ou de
    pièce, quand, et le motif donné. Ni nom, ni courriel, ni adresse, ni secret, ni lien n'y figurent. La
    trace s'ajoute, et l'application ne peut ni la modifier, ni la supprimer. Cette trace, celle des
    gestes sur les fiches (FR-002) et le journal (FR-045) se gardent cinq ans. (Durée à confirmer par
    l'ASBL, question 36)
- **Tests** :
  - `@happy` : serveur neuf, Sofia est créée, active son accès, puis inscrit Les Tilleuls ; second facteur
    de Bruno retiré, Bruno en prépare un autre et convoque ; accès de Bruno fermé, Sofia saisit un
    courriel, le nouveau lien ouvre son compte ; seconde administratrice ajoutée, elle active son accès et
    Sofia en est prévenue par courriel ; accès de Bruno fermé, l'adresse vérifiée est dans sa fiche, et son
    téléphone n'y est plus ; pièce effacée, son empreinte et sa date restent ; nom d'Omar corrigé, le
    document suivant porte le bon ; adresse de Rosa corrigée avant l'ouverture de son compte, l'avis part
    aux deux adresses.
  - `@negative` : relancer la création alors que le compte de Sofia est ouvert, refusé et rien ne change ;
    relance sans motif ; fermeture sans motif ; courriel mal formé ; personne inconnue ; retrait sans
    motif ; retrait pour une personne qui n'a pas de second facteur, refusé et rien n'est annoncé ;
    fermeture pour une personne dont le compte n'est pas ouvert, refusée et rien n'est annoncé : son
    courriel se remplace selon FR-002 ; créer une première administratrice alors qu'il en existe une autre,
    refusé ; première création, ou relance, avec un courriel déjà sur la fiche d'une autre personne, refusée
    et rien ne change ; ajout sans motif, même quand il n'en reste aucune ; ajout alors qu'aucune n'a jamais
    été créée, refusé et rien ne change ; fermeture sans adresse postale ; courriel de la nouvelle
    administratrice déjà sur la fiche d'une autre personne, refusé ; effacement ou nom corrigé sans motif,
    nom corrigé sans pièce, pièce ou personne inconnue, nom vide, refusé et rien n'est annoncé ; pièce déjà
    effacée, refusé et rien n'est annoncé ; adresse de Rosa corrigée sans motif, ou une fois son compte
    ouvert, refusé et rien ne change ; nom corrigé, ou qualité d'administratrice donnée, sur la fiche
    effacée de Nadia, refusé et rien ne change.
  - `@edge` : lien d'activation expiré, Sofia en demande un autre par « mot de passe oublié » et y arrive ;
    commande lancée deux fois en même temps, une seule administratrice existe ; relais de courriel en panne,
    la fiche existe et le lien se redemande ; Bruno est syndic de deux ACP, chacune a son annonce ; Claire,
    sans titre à son nom, représente la société syndic de deux ACP : second facteur retiré, accès fermé ou
    nom corrigé, chacune a son annonce ; ce titre clos dans l'une, l'autre seule est prévenue ; mandat de
    Bruno échu dans une ACP, avec ou sans successeur : elle n'est pas prévenue ; Omar, simple
    copropriétaire, a un second facteur : il est retiré, et aucune ACP n'est prévenue ; Sofia, unique
    administratrice, perd son second facteur : retiré avec un motif qui dit qui a vérifié son identité, les
    deux ACP inscrites reçoivent l'annonce, sans le motif, la trace le garde, et la commande conseille une
    seconde administratrice ; commande relancée avec un autre courriel, l'ancien lien est refusé, le nouveau
    ouvre le compte, et une seule fiche existe ; courriel de Sofia effacé après quatre-vingt-dix jours,
    commande relancée, Sofia active son compte ; accès de Bruno fermé, chacune de ses deux ACP a son annonce
    et l'exploitant lui poste son avis ; accès d'Omar, simple copropriétaire, fermé, aucune ACP n'est
    prévenue et l'exploitant lui poste son avis ; un PV signé par Bruno avant la fermeture reste tel quel ;
    une administratrice sur deux part, son accès est fermé sans avertissement, et, son compte rouvert, elle
    n'est plus administratrice ; la dernière part, la commande avertit et ferme, puis la création relancée
    lui rend sa qualité sur la même fiche, ses autres titres inchangés ; la dernière est partie, une autre
    personne est ajoutée avec un motif : elle active son accès, la trace existe et aucun courriel de
    prévenance ne part ; création relancée après un ajout pas encore activé, le courriel de la fiche visée
    est remplacé, l'ancien lien est refusé, et aucune autre fiche n'est créée ; Nadia, copropriétaire,
    devient administratrice, sa fiche reste la seule ; Bruno avait confié une délégation et changé le compte
    de l'ACP, la commande les liste, et les deux restent ; mot de passe de Bruno reposé entre les deux, la
    liste les porte encore ; accès de Bruno fermé, rouvert, puis fermé de nouveau, la seconde liste part de
    la réouverture ; moment d'ouverture absent, la liste prend tout et le dit ; Bruno n'en a fait aucun, la
    liste est vide et le dit ; pièce qui prouve un titre, effacée : le titre reste et cite une pièce
    retirée, puis une nouvelle pièce se dépose ; nom d'Omar corrigé, le PV du 12 mars garde le nom d'alors ;
    Omar n'a aucun titre, lui seul est prévenu ; trace présente à cinq ans, supprimée le lendemain ; Rosa,
    compte ouvert, ne peut plus y entrer : accès fermé avec l'adresse vérifiée, puis ajoutée de nouveau avec
    un autre courriel, sur la même fiche.
  - `@security` : aucune route ne crée une administratrice, ni ne retire le second facteur d'une autre
    personne ; un serveur neuf refuse toute connexion ; Sofia ne peut pas agir avec le seul mot de passe ;
    les sessions ouvertes de Bruno sont refusées dès la demande suivante ; la commande n'affiche ni mot de
    passe, ni secret, et le journal ne contient ni nom, ni courriel, ni lien ; après une fermeture, les
    sessions, le mot de passe, le second facteur, les codes de secours et les liens d'avant sont refusés ;
    l'accord d'avant ne vaut plus, même une fois le nouveau courriel confirmé : la convocation suivante part
    en recommandé ; aucune route ne ferme l'accès d'une autre personne ; la trace ne contient pas le
    courriel ; après une fermeture, un lien de vente créé par Bruno est refusé, celui de Claire sert
    encore ; la liste donnée à l'exploitant ne montre ni IBAN, ni nom ; ni la trace ni le journal ne
    contiennent l'adresse, l'ancien nom ou le nouveau, ni le contenu d'une pièce ; aucune route n'efface une
    pièce ni ne corrige un nom, ni ne change le courriel ou l'adresse d'une autre administratrice ; le
    contenu effacé ne s'ouvre plus, pour aucun titre ; corriger un nom ne change ni un titre, ni un lot, ni
    un solde.

## 7. Exigences non fonctionnelles

| Domaine | Exigence | Preuve |
|---|---|---|
| Performance | 95 % des lectures sous 300 ms, pour 100 ACP de 19 lots et cinq ans d'histoire `[hypothèse à valider]` | Mesure sur base remplie |
| Sobriété | Application sous 128 Mo de mémoire au repos. Page sous 300 Ko, hors pièces `[hypothèse à valider]` | Mesure en CI |
| Taille des réponses | 1 000 000 octets au plus par réponse, avant compression, fichiers des pièces exclus. Au-delà, la liste passe en pages : on ne relève pas le chiffre pour verdir `[hypothèse à valider]` | Gate `mesure`, construit en 3.5, rejoué quand la base s'enrichit |
| Débit | 300 demandes par minute et par personne, 1 200 par ACP. Au-delà, refus 429, sans effet sur les autres. Dès 960 pour une ACP, seules passent les personnes qui lui ont fait moins de 60 demandes dans la minute `[hypothèse à valider]` | Tests de sécurité |
| Essais par origine | Par quinze minutes : 30 ouvertures d'un lien d'activation, 30 ouvertures d'un lien de vente, chaque route à part (FR-002, FR-043) ; mot de passe oublié, 30 par origine et 5 par courriel. Au-delà, refus 429 `[hypothèse à valider]` | Tests de sécurité |
| Quota | 5 000 000 000 octets de pièces par ACP, 500 000 000 par personne. Le dernier milliard est gardé au syndic en fonction et à qui tient une séance (FR-040) `[hypothèse à valider]` | Tests de sécurité |
| Accès fermé | Aucun délai : toute session de la personne est refusée dès sa demande suivante (FR-050). De même après un effacement ou un nouveau mot de passe (FR-045, FR-003) | Tests de sécurité |
| Séparation | Refus dans l'application **et** dans la base | Tests de sécurité sur chaque route |
| Authentification | Second facteur pour administratrice, syndic et tout titre qui valide, paie ou appelle. Mot de passe de quinze caractères au moins. Session révocable | Tests du squelette, puis scénarios |
| Confidentialité | Données d'une personne chiffrées par sa clé. Journaux sans donnée personnelle | Contrôle des journaux et de la base |
| Intégrité | Acte validé non modifiable, chaîne signée | FR-041 |
| Accessibilité | WCAG 2.1 AA. Tout au clavier, et à 360 px de large | Contrôle automatique et relecture |
| Conformité | CyFun Essential. Chaque règle légale cite son article | Revue de release |
| Exploitation par Sluis | Image unique, migrations séparées, point de santé, configuration par variables | Contrat de Sluis vérifié |
| Transmission | Un développeur neuf lance tout avec une commande | Essai par une autre personne |

Les chiffres de taille, de débit, d'essais et de quota sont des chiffres de départ, décidés par délégation du PO. Ils
se revoient à la première mesure.

## 8. Écrans

### Parcours

| Persona | Parcours |
|---|---|
| Sofia | Inscrire l'ACP → saisir les lots → figer l'acte → inscrire personnes et titres |
| Bruno | Ordre du jour → convoquer → tenir la séance → PV → appel de fonds |
| Nadia | Lire la convocation → voir la décision → comprendre sa part |
| Paul | Lire les pièces → vérifier un paiement → signaler dans son rapport |
| Anne, Karim | Encoder → répartir → soumettre au syndic |
| Claire | Reprendre l'ACP → voir ce qui manque → continuer |

### Pages

```
/connexion
/moi                     mes ACP, mes titres, mes données
/acp/:id                 ce qui m'attend, annonces, état du mandat
  /titres                qui peut agir, depuis quand
  /lots                  acte de base, titulaires
  /assemblees/:id        ordre du jour, séance, votes, PV
  /registre              décisions, délais de recours, preuve
  /comptes               budgets, charges, appels, soldes, exercice
  /ma-part               mon décompte expliqué
  /dossier               pièces, passation, ventes
/administration          ACP, personnes, titres, dépannage
/lien#jeton              dossier de vente pour le notaire
/a-propos                éditeur, contact, licence, version et code, texte « aide, pas garantie »
```

**« À propos »** se lit sans compte (FR-003). C'est une page fixe, construite avec l'écran. L'éditeur est l'ASBL, une
fois constituée : d'ici là, la page dit « à compléter » et aucune donnée réelle n'entre. Le texte « aide, pas
garantie », à relire par un professionnel :

> KoproGo aide à gérer une copropriété. Il ne remplace ni un juriste, ni un comptable, ni un notaire, et ne garantit
> pas la conformité de vos actes. Un message d'avertissement vous informe : la décision reste la vôtre. Le logiciel est
> libre et fourni sans garantie, dans les limites de la loi. Vos droits sur vos données restent entiers.

L'ACP et le titre en cours restent visibles en haut de chaque page. Un avertissement dit le fait et le risque,
avec deux boutons : corriger, ou continuer (section 3). Un refus dit la
règle, son article quand la loi en a un, et ce qu'on peut faire. Un champ refusé est désigné.
L'écran cache les gestes que le titre ne permet pas, mais ce n'est jamais une protection : le
serveur vérifie toujours.

**Mots** : l'écran et ses refus parlent comme un copropriétaire, pas comme un comptable. Les refus du contrat
prennent les mêmes mots. (Décidé par délégation du PO)

| On écrit | Et non |
|---|---|
| année | exercice |
| facture | charge |
| situation de départ | reprise |
| compte | IBAN |
| clore l'année, année close | « clôt » |

Ces mots changent à l'écran et dans les refus. Les règles, le contrat et les noms de champs gardent les leurs.

**Langue** : français. Les textes vivent dans des fichiers à part, prêts pour le
néerlandais.

## 9. Documentation vivante

Chaque flux est à la fois un scénario, un test de bout en bout et une vidéo.

| Flux | Exigences | Incrément |
|---|---|---|
| 1. Une ACP naît | FR-001 à 005, 010, 011, 013 | 1 |
| 2. Une assemblée décide | FR-020 à 024 | 2 |
| 3. Un quorum manqué | FR-022, puis seconde séance | 2 |
| 4. Une charge devient ma part | FR-030 à 034 | 3 |
| 5. Les Tilleuls changent de syndic | FR-004, 006, 042 | 4 |
| 6. L'ACP n'a plus de syndic | FR-008, 021, 004 | 4 |
| 7. Un lot est vendu | FR-013, 043 | 4 |

Un gate déroule ces sept flux sur le contrat et la matrice
([parcours.json](parcours.json)) : à chaque étape, la personne a le droit d'agir et
connaît déjà les identifiants qu'elle envoie.

## 9 bis. Contrat d'API

Le fichier [koprogo.openapi.json](../../openapi/koprogo.openapi.json) fait foi. Il est
écrit avant le code et contient toutes les routes, avec un exemple par réponse.

- **Annotation** : `utoipa`, sur chaque route et chaque type, dans le code Rust.
- **Client de l'écran** : généré par le script du squelette. Aucun appel écrit à la main.
- **Lecture stricte** : un champ inconnu est refusé (`deny_unknown_fields`).
- **Contrôle** : la CI compare le contrat produit par le code à ce fichier.
- **Version** : préfixe `/api/v1`. Une rupture demande une décision écrite.
- **Titre** : l'en-tête `Titre-Id` dit sous quel titre on agit. Il est vérifié à
  chaque appel. Il est facultatif sur les seules routes ouvertes à l'administratrice dans la
  [matrice des rôles](matrice-des-roles.md) : absent, elle seule passe.
- **Refus** : 401 non connecté, 403 titre insuffisant, 404 pour un objet absent **ou
  d'une autre ACP**, 409 pour un état qui a changé, 422 pour une règle non respectée,
  avec son numéro et son article, 429 pour trop de demandes. Un 403 cite aussi sa règle. Un 404 ne
  dit jamais pourquoi.
- **Champ refusé** : `champ` donne son chemin dans l'envoi, jamais sa valeur.
- **Droits** : `droits`, dans l'ACP, liste les opérations que le titre permet. Il aide à
  l'affichage et ne donne aucun accès : le serveur vérifie chaque appel.

## 10. Données

| Entité | Table | Remarque |
|---|---|---|
| Personne, Fiche | `personnes`, `fiches` | La fiche est chiffrée et effaçable |
| ACP | `acps` | Aucune colonne d'organisation |
| Preuve du syndic | `preuves_du_syndic` | BCE, assurance, agréation : date et pièce |
| Titre, Délégation | `titres`, `delegations` | Dates, nature, pièce, représentant |
| Dépannage | `depannages` | |
| Acte de base, Lot | `actes_de_base`, `lots` | Un acte validé est immuable |
| Détention, Mandataire de lot | `detentions`, `mandataires_de_lot` | Datées |
| Règle propre, Clé, Compte de l'ACP | `regles_acp`, `cles_repartition`, `comptes_acp` | Datés |
| Assemblée, Point | `assemblees`, `points` | |
| Requête, Proposition | `requetes`, `propositions` | |
| Convocation | `convocations` | Une ligne par destinataire |
| Présence, Mouvement de séance | `presences`, `mouvements_de_seance` | Arrivée, départ, correction |
| Procuration, Vote | `procurations`, `votes` | |
| PV, Décision | `proces_verbaux`, `decisions` | |
| Contrat, Évaluation | `contrats`, `evaluations` | |
| Litige | `litiges` | |
| Consultation de la liste | `consultations` | Qui, quand |
| Budget, Exercice | `budgets`, `exercices` | Dont les travaux que le syndic dit terminés |
| Charge, Part | `charges`, `parts` | Centimes entiers. Une note de crédit cite la charge qu'elle corrige |
| Appel, Encaissement, Mouvement | `appels`, `encaissements`, `mouvements` | Deux comptes. Un encaissement garde la dette choisie, s'il y en a une |
| Écriture corrective | nom fixé par l'architecture | Une ligne par personne et par lot. Cite l'exercice clos et l'erreur d'origine (FR-035) |
| Pièce | `pieces` | Le fichier passe par un port. Une pièce retirée garde son empreinte et ses dates (FR-050) |
| Passation, Vente, Lien | `passations`, `ventes`, `liens` | |
| Constat de vente | `constats_de_vente` | Un par envoi, constat sans suite, correction des premiers titulaires et correction d'une vente confirmée compris, avec leur motif. Seul le dernier se confirme, les autres restent |
| Assemblée avant l'acte | `assemblees_avant_acte` | Pour une vente : l'acheteur avait-il procuration ? |
| Coordonnées en attente | `coordonnees_en_attente` | Hors de l'acte, effacées à la confirmation |
| Annonce, Échéance | `annonces`, calculée | |
| Reprise | `reprises` | Situation de départ, datée, avec les charges ordinaires connues |
| Geste du serveur | `gestes_du_serveur` | Hors de toute ACP. Ajout seul, non signé : geste, identifiant de la personne ou de la pièce, moment, motif (FR-050) |
| Geste sur une fiche | `gestes_sur_les_fiches` | Hors de toute ACP. Ajout seul : geste, identifiants, moment, motif, homonymes montrés avant une inscription (FR-002). Gardé cinq ans, comme `gestes_du_serveur` |
| Journal des gestes | `journal_des_gestes` | Table technique, hors de toute ACP. Ajout seul : rang, geste, identifiants, moment, jamais le contenu ni le motif (FR-045, FR-050). Porte aussi chaque lecture de la pièce d'un acte de base à valider (FR-011), d'une lettre de démission ou d'un acte de décès à confirmer (FR-004), et d'un jugement qui attend un accord (FR-027). Copie gardée hors de la machine. Gardé cinq ans. [Architecture, § 9 bis](architecture.md#9-bis-la-commande-du-serveur), [ADR 0071](../adr/0071-livraison-a-sluis.md#second-amendement-du-2026-12-25) |
| Entrée de preuve | `audit_entrees` | Forme donnée par Kongruenz |

Toute table d'ACP porte `acp_id`, et la base filtre dessus. Aucun acte validé ne se
met à jour ni ne se supprime en SQL.

## 11. Ce qui vient d'ailleurs

| Besoin | Fourni par | Dans KoproGo |
|---|---|---|
| Chaîne de preuve signée | Kongruenz | Un port et une version de test |
| Clés de chiffrement | Coffre géré par Sluis | Un port |
| Fichiers | Stockage géré par Sluis | Un port |
| Courriel | Relais géré par Sluis | Un port |
| Mise en ligne | Sluis, avec accord humain par Kongruenz | Rien |
| Banque, recommandé, BCE | Personne dans cette release | Fait à la main, constaté dans le produit |

## 12. Contraintes et hypothèses

### Trois choix de cette release

| Choix | Pourquoi | Ce qu'on y perd |
|---|---|---|
| Les votes sont notés par le bureau de séance | Un vote en ligne sûr est un produit à lui seul | À distance, on vote de vive voix |
| Le PV se signe sur papier, puis se dépose | La loi veut une signature en fin de séance, et le papier suffit | Un scan à faire |
| Une administratrice qui ne l'a pas préparé confirme un titre né d'un PV ou une délégation | C'est elle qui affecte les personnes aux ACP | Un délai. S'il dépasse deux jours, l'ACP est prévenue |

### Questions de droit

Les numéros sont ceux du [modèle de domaine](../domaine/modele-de-domaine.md#13-questions-de-droit), section
13. Le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) dit qui répond et avant
quel moment. « Sans question » : le modèle n'en pose pas, le point suit le groupe de son objet. Aucune
question n'est en A : ce groupe reçoit ce que les utilisateurs remonteront pendant le pilote.

Un mot dit ce que fait l'outil en attendant : « Avertir », il affiche un avertissement, garde la trace, puis exécute
(section 3) ; « Refuser », l'acte relève d'un des cinq cas ; sans mot, il donne au plus une ligne d'aide. Le groupe
dit qui répond : l'un ne remplace pas l'autre. Une question « répondue » a une source, donnée
dans le modèle, sans relecture d'un professionnel. Les autres restent ouvertes.

**Groupe B, avant l'usage réel de la règle**

- **Question 5** : en attendant, un lot suspendu compte dans le total du quorum (FR-022, B3, G5). Avertir.
- **Question 8** : en attendant, deux tiers exactement suffisent (FR-023, G9). Avertir.
- **Question 16** : une correction de présence donne ou retire aux votes la mention « sans quorum », avant
  le dépôt du PV signé. Ils ne tombent pas (FR-022, G17). Avertir.
- **Question 20**, répondue le 2026-12-27 : un copropriétaire peut choisir la dette que son paiement éteint.
  Sans choix, l'ordre légal s'applique (FR-034, C19).
- **Questions 24 et 28** : des travaux votés entre le compromis et l'acte, sans procuration de l'acheteur,
  sont au vendeur. Une assemblée tenue le jour même du compromis ou de l'acte compte comme tenue entre les
  deux. Un appel déjà envoyé au vendeur passe à l'acheteur s'il avait procuration (FR-043, C13). Avertir.
- **Question 25**, répondue le 2026-12-27 : un accord contraire entre vendeur et acheteur ne change pas les
  comptes de l'ACP (FR-043, C13).
- **Question 27**, répondue le 2026-12-27 : le roulement et le solde changent au jour de l'acte, les charges
  ordinaires au jour de la jouissance (FR-043, C8).
- **Question 30** : l'appel d'un lot à plusieurs titulaires, en indivision comme en usufruit, est au nom du
  mandataire, à défaut du premier titulaire inscrit. Il ne dit pas qui doit la somme. Les paiements suivent
  la même règle (FR-013, 033 et 034, C5, C19).
- **Question 31** : un appel envoyé le jour même de l'acte est à l'acheteur. Pour un acte conservatoire ou
  un jugement entre le compromis et l'acte, la procuration ne joue pas : seul compte le jour de l'appel
  (FR-043, C13). Avertir.
- **Question 32** : le premier exercice où la réserve est due est celui qui contient le cinquième
  anniversaire de la réception provisoire (FR-030, C2).
- **Questions 33 et 35** : une erreur sur la date de l'acte, le compromis, la jouissance ou la procuration
  d'une vente confirmée se corrige par un constat de correction et une écriture corrective. Un mauvais
  acheteur ou de mauvais droits se corrigent par un nouveau transfert, au jour de l'acte rectificatif, et
  les montants depuis l'acte d'origine par une écriture corrective. Les votes restent (FR-035, FR-043, C8,
  C19). Avertir.
- **Question 37** : un acte appris après la clôture : l'acheteur est titulaire au jour de l'acte, l'exercice
  clos ne change pas, et une écriture corrective corrige les comptes du vendeur et de l'acheteur (FR-035,
  FR-043, C8, C19). Avertir.
- **Question 38** : sans syndic en fonction, une vente attend d'être constatée, et vaut quand même au jour
  de l'acte (FR-043, C8).
- **Question 39** : les premiers titulaires d'un lot corrigés : les votes émis et les actes validés restent.
  Après une clôture, l'argent d'avant passe par une écriture corrective (FR-043, C8, C19). Avertir.
- **Question 40** : une erreur de recopie de l'acte de base se corrige sur la même pièce, sans décision
  (FR-012, B2).
- **Question 42** : l'accord au courriel se retire sans écrit, et la convocation déjà partie reste valable
  (FR-021, G2).
- **Question 43**, répondue le 2026-12-27 : un bulletin blanc ou nul n'est pas une abstention. Il se note à
  part, et le PV ne nomme personne pour lui (FR-023, FR-024, G10).
- **Question 44** : un mandat voté pour plus de trois ans s'inscrit pour la durée votée, et le pouvoir
  s'arrête à trois ans (FR-004, M1, T10). Avertir.
- **Question 48** : la désignation d'un mandataire finit d'elle-même dans trois cas, quand le lot change de
  mains (FR-013, B3). La procuration qu'il a donnée avant l'assemblée : aucune règle n'est encore écrite.
- **Question 49** : le vote donné entre l'acte et la confirmation d'une vente : aucune règle n'est encore
  écrite (FR-043).
- **Question 52** : une décision votée change les quotités ou la répartition des charges, et l'acte
  modificatif n'est pas encore inscrit. En attendant, les fonds s'appellent sur l'acte inscrit (FR-012,
  FR-033, B2). Avertir.
- **Question 53** : un syndic élu par une assemblée convoquée après la fin du mandat : son titre s'inscrit
  après avertissement (FR-004, T10, M2). Avertir.
- **Question 54** : le PV signé dit autre chose que le calcul : il porte les deux, et les comptes suivent le
  PV (FR-024, G9). Le syndic ainsi élu a son titre, et le syndic en place ainsi révoqué perd le sien
  (FR-004, T10). Si un juge annule la révocation, son titre revient sur ce jugement : depuis quel jour, et
  que devient celui du remplaçant ? Avertir.
- **Question 55** : un vote donné sans droit se note, et ses voix ne comptent pas (FR-023, G11, B3, G8). Le PV
  le nomme sans dire « pour » (FR-024). Le résultat avec ces voix et la trace de l'avertissement restent à la
  seule personne qui tient la séance, jusqu'au PV transmis. La même règle vaut pour la trace d'une procuration
  en trop ou du plafonnement (FR-023). Avertir.
- **Question 56** : une procuration au-delà de la limite s'inscrit, et ses voix comptent (FR-022, G8).
  Avertir.
- **Question 57** : une séance sans quorum se tient et porte la mention ; une seconde séance trop proche
  garde le quorum ou l'unanimité sur tous (FR-022, FR-023, G5, G6, G14). Le syndic élu sans quorum a son
  titre, et le syndic en place révoqué sans quorum perd le sien (FR-004, T10). Avertir.
- **Question 58** : convocation tardive, point ajouté après l'envoi ou hors de la requête, présidence par
  une personne non copropriétaire (FR-020 à 022, FR-025). Avertir.
- **Question 59** : un appel part avant le vote du budget, et la clôture corrige l'écart (FR-033, C10).
  Avertir.
- **Question 65** : la personne qui est syndic, élue au conseil ou comme commissaire (FR-004, T7). Avertir.
- **Question 66** : un seul cotitulaire d'un lot est partie au procès contre l'ACP, et gagne : tout le lot
  est-il dispensé des frais, ou sa part seulement ? (FR-027, C14) Base de travail : tout le lot. À confirmer
  avant tout usage réel. À montrer aussi au juriste et au comptable avant tout usage réel : la clé d'une
  charge liée ne vise qu'un lot, vendu pendant la période, et la personne citée gagne. L'acheteur, non cité,
  porte alors seul la charge : 200,00 € pour Ida dans l'exemple de FR-027.
- **Question 67** : dans le même procès, la partie qui se défend fait aussi une demande en retour : qui est
  dispensé des frais, si chacun gagne ou perd la sienne ? (FR-027, C14, C15) Proposé : la 0.1.0 ne suit que
  la demande de départ.
- **Sans question** : un transfert sans compromis : une décision prise au plus tard ce jour-là suit la règle
  « avant le compromis » (FR-043, C13).
- **Sans question** : les délais se comptent en jours calendrier, à l'heure de Bruxelles.
- **Les autres questions du groupe B** se lisent dans le modèle : 1 et 23, répondues le 2026-12-27, 6 et 7,
  au niveau « avertir », puis 2, 9, 12, 13, 14, 17, 22, 26 et 29. Les questions 13 et 14, contrat lié au
  syndic et requête sous un cinquième, donnent aussi un avertissement (FR-036, FR-025).

**Groupe C, avant toute donnée réelle**

- **Question 4** : ce qu'il faut dire à une personne dont le nom reste dans un PV après son effacement, et
  combien de temps ce nom reste (FR-045, A5, G12).
- **Question 10**, répondue le 2026-12-27 : le notaire reçoit la liste des participants s'il la demande,
  avec les six informations et les quatre relevés (FR-043, C7, B9).
- **Question 19** : garder le vote noté au nom de chacun après le PV transmis, et le montrer à cette seule
  personne, jusqu'à l'effacement des bulletins, en général cinq mois après l'assemblée (FR-023, FR-024, G12,
  G17).
- **Question 21** : l'accès de l'ancien copropriétaire à son décompte (FR-043, C8).
- **Question 36** : les traces de la commande du serveur et des gestes sur les fiches, et le journal des
  gestes, se gardent cinq ans (FR-050, A5, S5).
- **Question 41** : le contenu d'une pièce déposée à tort s'efface, même si un acte validé la cite (FR-050,
  A1, S5). La valeur de cet acte est en B.
- **Question 45** : le dossier remis ne contient pas les adresses des participants (FR-042, M6).
- **Question 46** : sans syndic, qui convoque lit l'adresse des seules personnes à qui poster un recommandé
  (FR-008, M21). La convocation par recommandé est en B.
- **Question 47** : être le mandataire désigné d'un lot retient l'effacement, même sans titre en cours
  (FR-045, A5, B3). La fin de la désignation est en B.
- **Question 50** : représenter une société dans un titre retient l'effacement, et compte pour prévenir une
  ACP d'un second facteur retiré, d'un accès fermé ou d'un nom corrigé (FR-045, FR-050, A5, S5, T8).
- **Question 51** : l'effacement des données de tout syndic sortant attend une remise complète du dossier
  (FR-045, A5, M3). Refuser, cas 3. Reste à trancher : un syndic déjà sortant décède avant la remise, ou sa
  société est dissoute avant elle. Aucun geste ne l'inscrit, et la remise reste attendue. Proposé : ne plus
  l'attendre dans ces deux cas ; aucun geste ne le permet en 0.1.0.
- **Question 3** : tout syndic sortant lit le dossier 90 jours après la fin de son mandat, pas au-delà
  (FR-042, M3).
- **Questions 60 à 63** : informer une personne inscrite par une autre, durée de garde d'une fiche sans
  titre, données d'une ACP qui part, limitation et motif d'effacement : voir [En attente du
  PO](#en-attente-du-po).
- **Question 64** : le rappel de copie au syndic agréé sortant (FR-042, M3).
- **Les autres questions du groupe C** se lisent dans le modèle : 11, 15, 18 et 34.

### Questions de comptes

Les numéros sont ceux du [modèle de domaine](../domaine/modele-de-domaine.md#14-questions-de-comptes),
section 14.

**Groupe B, avant l'usage réel de la règle**

- **Question 1**, répondue le 2026-12-27 : une charge compte dès sa validation, et l'exercice se clôt avec
  un impayé (C19).
- **Question 2** : la base du roulement rendu à la vente : le roulement permanent, sans l'écart d'un
  exercice pas encore clos, ni avance de travaux, ni argent reçu sans lot (C8).
- **Question 3** : la reprise en cours d'exercice : deux montants de roulement, et leur différence rendue à
  la première clôture à qui avait le lot le jour de la reprise (C8). Que faire de travaux appelés avant la
  reprise et pas encore facturés ? (section 3)
- **Questions 4 et 9** : les frais extraordinaires ont leur propre écart, à la clôture où le syndic les dit
  terminés. Ceux d'un acte conservatoire ou d'un jugement, à la clôture de leur exercice (C19).
- **Questions 5 et 8** : l'exercice d'un appel, d'une charge ou d'un paiement : après une clôture, le plus
  ancien encore ouvert (FR-034, C19).
- **Question 6**, répondue le 2026-12-27 : la nature d'une charge, ordinaire ou extraordinaire, lue dans son
  fondement (FR-032, C13).
- **Question 7** : la réserve minimum : sa base, son arrondi au centime du dessus, et le repère quand cette
  base manque (C2).
- **Question 8** : les autres règles des comptes :
  - l'égalité de la reprise et de l'état des comptes, et le solde d'un lot (C19) ;
  - l'ordre des dettes qu'un paiement éteint sans choix : la dette échue la plus ancienne, puis le roulement
    avant la réserve (C19) ;
  - l'argent reçu sans lot reste dans le fonds à la clôture, il n'est pas rendu aux lots (C19) ;
  - la dette de reprise payée sans charge, l'avoir remboursé, le solde du vendeur tenu à part et l'appel
    renvoyé pour son reste (C3, C8, C16, C19) ;
  - l'écart de clôture entre dans le solde à la clôture. Vendeur et acheteur ont chacun le leur, et
    l'acheteur part de zéro, moins le roulement appelé (C8, C19) ;
  - l'avoir d'un lot se rembourse-t-il quand la même personne doit pour un autre lot ? (C19) ;
  - l'exercice : douze mois, début fixé par le ROI, ouverture sans acte (C20).
- **Question 9** : une charge payée ne s'annule pas, elle se corrige par une note de crédit (FR-032).
- **Question 10** : une vente confirmée avec une erreur sur la date de l'acte, le compromis, la jouissance
  ou la procuration : une écriture corrective change les comptes de l'ACP (FR-035, FR-043, C8, C19).
  Avertir.
- **Question 11** : un acte appris après la clôture : une écriture corrective fait passer à l'acheteur ce
  qu'il devait pour l'exercice clos, et le roulement change de main dans le plus ancien exercice ouvert
  (FR-035, FR-043, C8, C19). Avertir. Une vente, une correction ou un brouillon en attente n'empêche pas de
  clore, après avertissement (FR-035, C20). La reprise ne se corrige plus après une clôture ou un transfert
  confirmé (FR-016, C8).
- **Question 12** : les premiers titulaires corrigés : solde de départ, appels et charges passent à la bonne
  personne, sans toucher au roulement. Après une clôture, ils passent par une écriture corrective (FR-043,
  C8, C19). Avertir.
- **Question 13** : une note de crédit sur un exercice clos revient à qui avait porté la charge, écriture
  corrective comprise (FR-032, C13, C19).
- **Question 14** : des quotités mal recopiées se corrigent depuis le plus ancien exercice ouvert. Les
  exercices clos et la part de réserve déjà appelée passent par une écriture corrective (FR-012, B2, C19).
  Avertir.
- **Question 15** : une somme due sans appel est payable tout de suite, sans date limite, et se montre à
  part dans l'appel suivant (FR-034, C19).
- **Question 17** : une charge sans fondement compte comme extraordinaire, avec son écart à la clôture
  (FR-032, C11, C13, C19). Avertir.
- **Question 18** : un remboursement plus grand que l'avoir devient une dette de la personne (FR-034, C19).
  Avertir.
- **Question 19** : les centimes restants vont aux plus grands restes, puis suivent l'ordre des lots
  (FR-031, C4).
- **Question 20** : un lot divisé alors qu'une vente attendait : le vendeur porte les charges entre l'acte
  et la division (FR-012, B2, C8). Avertir.
- **Sans question** : le partage d'une charge ordinaire au jour de la jouissance, au centime, et une charge
  sans période à sa date (C13).
- **Sans question** : un appel ordinaire envoyé au vendeur le jour de l'acte ou après passe à l'acheteur, et
  ce que le vendeur avait payé devient son avoir (FR-043, C8).
- **Sans question** : une charge datée d'un exercice clos, inscrite dans un exercice ouvert, se partage à sa
  vraie date (FR-043, C8, C13).
- **Sans question** : la TVA sur les factures : la 0.1.0 encode des montants TVA comprise. (Groupe B :
  décidé par délégation du PO)

**Groupe C, avant toute donnée réelle**

- **Question 16** : un avoir se rend au compte d'où l'argent est venu, et à un autre sur demande confirmée
  (FR-034, C19). Le compte où rendre l'avoir est en B.
- **Question 61**, pour deux fins déjà choisies par délégation. Les observations des occupants s'effacent
  quand le PV est transmis, ou au plus tard quatre mois après l'assemblée, même si un litige est ouvert
  (FR-021, G21). Les bulletins et la trace de séance s'effacent cinq mois après l'assemblée, ou quand le PV
  est transmis s'il l'est plus tard, et douze mois au plus après elle ; un litige qui attaque une de ses
  décisions les retient jusqu'à sa fin, plus un mois (FR-023, G17). L'ASBL dit si ces moments conviennent.
  La trace des corrections s'efface avec les votes. (Décidé par le PO le 2026-12-28) Aucune durée de garde
  n'est écrite pour les pièces d'un titre, lettre de démission et acte de décès compris (FR-040) : l'ASBL
  tranche. Limite connue : un litige dont la fin n'est jamais inscrite retient les votes sans borne. Aucune
  règle n'est écrite, l'ASBL tranche. Le reste de la question attend le PO (P-3) et l'ASBL.
- **Sans question** : la lecture des relevés bancaires par le conseil, le commissaire et le comptable
  externe (FR-035, T9, M22).

### En attente du PO

La [fiche des données personnelles](protection-des-donnees.md#à-décider-par-le-po) pose six points. Le PO n'a répondu
à aucun, et ce PRD ne tranche rien. Aucun ne bloque la conception. Chacun bloque l'entrée d'une donnée réelle :

| Point | Question ouverte | Ce qui manque avant une donnée réelle |
|---|---|---|
| P-1 | Comment informer une personne, avec ou sans compte | le moyen de l'informer |
| P-2 | Le refus d'effacer un syndic sortant qui ne complète jamais sa remise a-t-il une fin | la réponse, avec l'avis de l'ASBL |
| P-3 | Que devient la fiche d'une personne qui n'a plus de titre | la durée de garde, à dire à la personne |
| P-4 | Comment une ACP part avec ses données | la procédure de départ, écrite et essayée |
| P-5 | Comment traiter une demande de limitation | la procédure, écrite |
| P-6 | Le motif reste-t-il exigé pour demander un effacement | la réponse |

### Encore ouvert

- Aucun professionnel n'est encore nommé pour le groupe B. Aucun juriste, aucune ACP pilote, aucun des trois
  entretiens prévus.
- Le groupe B est relu avant l'usage réel de chaque règle, par un syndic professionnel ou un comptable du
  pilote. Un juriste ne répond que s'il reste un doute.
- Le groupe C attend la réponse de l'ASBL, avant toute donnée réelle. L'état de l'ASBL est à vérifier.
- L'ACP pilote est exigée avant d'ouvrir l'incrément 3.

## 13. Critères de succès

- Les sept flux passent, de bout en bout, sur données fictives.
- Chaque règle du tableau ci-dessous est prouvée par un parcours du produit.
- Un syndic bénévole tient l'assemblée des Tilleuls sans aide.
- Un professionnel relit un PV et un décompte, et n'y trouve aucune erreur de droit.

### Traçabilité

| Règles | Exigences |
|---|---|
| T1, T2 | FR-005 |
| T3 | FR-003 |
| T4, T4 bis, T5, T6 | FR-006 |
| T7, T8 | FR-004 |
| T9 | FR-040 |
| T10 | FR-006 |
| M1, M4, M8, M10, M11, M14, M15 | FR-004 |
| M2, M7, M9, M21 | FR-008 |
| M3 | FR-042 |
| M5, M6 | FR-042 |
| M12, M13 | FR-036 |
| M16, M17, M18, M19, M20 | FR-004 |
| M22 | FR-035 |
| A1, A2, A3 | FR-041 |
| A4 | FR-044 |
| A5 | FR-045 |
| A6 | FR-032 |
| A7 | FR-026 |
| A8 | FR-030 |
| B1 | FR-011 |
| B2 | FR-012 |
| B3, B4 | FR-013 |
| B5, B11 | FR-010 |
| B6, B8 | FR-014 |
| B7 | FR-001 |
| B9 | FR-015 |
| G0, G4, G9, G22, G23 | FR-020 |
| G1, G2, G21 | FR-021 |
| G3 | FR-025 |
| G5, G6, G8, G17, G18, G19 | FR-022 |
| G7, G7 bis, G10, G11, G14, G16 | FR-023 |
| G12, G13 | FR-024 |
| G15 | FR-026 |
| C1, C11 | FR-032 |
| C2, C10 | FR-030 |
| C3 | FR-033 |
| C4, C5 | FR-031 |
| C6, C12, C18 | FR-036 |
| C7, C8, C13 | FR-043 |
| C9, C16, C17 | FR-035 |
| C14, C15 | FR-027 |
| C19 | FR-034 |
| C20 | FR-035 |
| S1 | FR-013 |
| S2, S5 | FR-007 |
| S3, S4, S6 | FR-004 |

Hors de la 0.1.0 : B10 (liquidation), G20 (décision écrite), K1 à K4 (briques), et reporter ou annuler une
assemblée déjà convoquée (G1).
