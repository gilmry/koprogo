# KoproGo, modèle de l'économie circulaire

- **Statut** : proposé, à valider par le PO, puis à relire par un juriste
- **Date** : 2026-12-24
- **Portée** : une brique après le noyau. Rien ici n'entre dans la 0.1.0.
- **Sources légales** : [normes.md](normes.md), § 4. **Noyau** : [modele-de-domaine.md](modele-de-domaine.md)

Chaque règle porte un numéro `EC-` et son origine : **(Loi, article)**, **(PO)** ou **(Proposé)**.
Une règle sans numéro `EC-` (T1, K2, A5) vient du noyau.

## 1. L'idée

Des voisins se prêtent une échelle, se rendent service et se partagent un savoir. KoproGo les met en
relation et garde la trace de ce qu'ils ont convenu. Il n'est partie à aucun échange, et l'ACP non plus.

**Pourquoi l'ACP reste dehors.** Son objet est « exclusivement » la conservation et l'administration
de l'immeuble, et elle n'a que les meubles nécessaires à cet objet. (Loi, 3.86 § 3) Prêter des
perceuses entre voisins n'en fait pas partie à première vue. Offrir l'outil aux voisins, est-ce déjà
sortir de l'objet ? Question au juriste (§ 10).

## 2. Vocabulaire

| Terme | Sens |
|---|---|
| **Participant** | Une personne qui a un titre dans l'ACP et qui a choisi d'entrer dans la brique |
| **Offre** | Ce qu'un participant propose : un objet, un service, un savoir |
| **Demande** | Ce qu'un participant cherche |
| **Compétence** | Un savoir qu'une personne déclare elle-même. Personne ne le vérifie |
| **Échange** | L'accord entre deux participants, né d'une offre ou d'une demande |
| **Prêt** | Un échange qui porte sur un objet rendu ensuite, sans loyer |
| **Service** | Un échange qui porte sur un travail ou un savoir |
| **Réservation** | Une période demandée sur un objet offert, ou sur un espace commun |
| **Constat** | Ce que les deux disent de l'objet à la remise et au retour, photo comprise |
| **Animateur** | La personne qui traite les signalements dans la brique |

« Annonce » a déjà un sens dans le produit : l'avis d'un fait envoyé aux copropriétaires. La
petite annonce se dit donc **offre** ou **demande**.

## 3. Concepts et cycle de vie

| Concept | Porte |
|---|---|
| Participation | ACP, personne, date du choix, date du retrait |
| Offre, demande | Auteur, nature, texte, disponibilité, date de fin |
| Échange | Les deux personnes, l'objet ou le service, la période, les conditions, la version de la loi |
| Constat | Échange, moment, auteur, état décrit, photo facultative |
| Signalement | Auteur, contenu visé, motif, suite donnée et ses raisons |

Une **offre** : `publiée` → `suspendue` ou `retirée` ou `expirée`.

Un **prêt** : `demandé` → `accepté` → `remis` → `rendu` → `clos`.

| Depuis | Peut aussi devenir | Par qui |
|---|---|---|
| `demandé` | `refusé`, `annulé`, `expiré` | Prêteur, emprunteur, le temps |
| `accepté` | `annulé` | L'un ou l'autre, avant la remise |
| `remis` | `en retard` | Le temps, à la date convenue |
| `remis`, `en retard`, `rendu` | `contesté` | L'un ou l'autre |
| `contesté` | `clos` | Les deux ensemble, ou l'un après constat de désaccord |

Un **service** : `demandé` → `accepté` → `fait` → `clos`. Il se refuse, s'annule ou se conteste de
la même façon.

## 4. Règles

### Qui participe

- **EC-1.** Il faut un titre en cours dans l'ACP. Sans titre, tout est refusé. (PO, par T1)
- **EC-2.** Dans le noyau actuel, seuls les copropriétaires peuvent donc participer. Un locataire
  ou un autre occupant n'a aucun titre. L'ouvrir est une [décision du PO](#9-décisions-à-prendre-par-le-po).
- **EC-3.** Être syndic, comptable ou commissaire n'ouvre rien ici. Une personne qui a aussi un lot
  participe comme copropriétaire. (Proposé, suite de T3)
- **EC-4.** Personne n'est inscrit d'office. Chacun entre et sort par un geste aussi simple.
  (Proposé ; RGPD, art. 7 § 3, si le consentement est la base retenue)
- **EC-5.** Un participant a dix-huit ans. (Proposé) Les parents répondent sans faute de leur part
  du dommage causé par la faute d'un mineur de moins de seize ans. (Loi, 6.12)
- **EC-6.** Un échange reste dans une seule ACP. (Proposé, suite de T2)

### Activer la brique

- **EC-7.** L'assemblée active la brique et peut la fermer. L'acte cite la décision. (Proposé)
- **EC-8.** Sans animateur désigné, la brique n'ouvre pas. (Proposé)
- **EC-9.** Fermer la brique retire les offres. Les objets déjà remis restent suivis jusqu'à leur
  retour. (Proposé)

### Offrir et convenir

- **EC-10.** Une offre dit ce qui est offert, à quelles conditions et jusqu'à quand. (Proposé)
- **EC-11.** L'échange n'est accepté que si les deux ont vu les mêmes conditions. Les changer
  demande un nouvel accord des deux. (Proposé)
- **EC-12.** Un prêt est gratuit. (Loi, ancien Code civil 1876 ; 7.3.40 dès le 1er septembre 2027)
  La brique n'a ni prix, ni loyer, ni paiement. (Proposé) Un objet loué relève du bail, pas du prêt.
- **EC-13.** Un service se rend gratuitement, ou contre un autre service. (Proposé) Dans ce second
  cas, le Livre 7 y voit un contrat à titre onéreux où chacun est prestataire et client. (Loi, 7.4.1
  § 2, dès le 1er septembre 2027)
- **EC-14.** Deux réservations du même objet ne se chevauchent pas. La première acceptée gagne.
  (Proposé)
- **EC-15.** Une compétence est déclarée, jamais certifiée. L'écran le dit. (Proposé) Un travail
  sur les parties communes n'est pas un échange : voir EC-33.

### Prêter : ce que la loi prévoit déjà

Le prêt garde la loi du jour où il est conclu, sauf accord contraire des parties. (Loi, loi du
22 juillet 2026, art. 49)

| Sujet | Prêt conclu jusqu'au 31 août 2027 | Prêt conclu dès le 1er septembre 2027 |
|---|---|---|
| Garder la chose | En bon père de famille, pour l'usage convenu (1880) | Règles du bail, sauf exceptions (7.3.41) |
| Usure normale | Pas due par l'emprunteur sans faute (1884) | Règles du bail (7.3.41), à lire avec le juriste |
| Retard ou autre usage | L'emprunteur répond même du cas fortuit (1881) | Règles du bail, à lire avec le juriste |
| Valeur fixée à la remise | L'emprunteur répond même du cas fortuit, sauf convention contraire (1883) | Pas de règle propre au prêt |
| Défaut caché | Le prêteur répond s'il le connaissait et s'est tu (1891) | Le juge peut modérer la réparation due pour négligence du prêteur, sauf prêt surtout dans son intérêt (7.3.43) |
| Besoin urgent et imprévu du prêteur | Le juge peut ordonner le retour (1889) | Le prêt finit par une notification motivée (7.3.44) |
| Décès de l'emprunteur | Les héritiers sont tenus, sauf prêt fait à la seule personne (1879) | Le prêt s'éteint (7.3.45) |
| Prêter à un tiers | Rien de lu à ce sujet | Interdit (7.3.46) |
| Plusieurs emprunteurs ensemble | Solidaires (1887) | Solidaires (7.3.42) |

- **EC-16.** Chaque prêt retient la version de la loi qui le régit. (Proposé, sur la loi du
  22 juillet 2026, art. 49 et 50)
- **EC-17.** Le produit ne demande jamais la valeur de l'objet. S'il la notait avant septembre 2027,
  l'emprunteur porterait même le cas fortuit. (Proposé ; Loi, 1883)
- **EC-18.** Le prêteur signale les défauts connus avant la remise. L'écran le demande.
  (Proposé ; Loi, 1891)
- **EC-19.** L'emprunteur utilise la chose lui-même et ne la prête pas à un autre. (Proposé pour
  tous les prêts ; Loi, 7.3.46 dès le 1er septembre 2027)
- **EC-20.** Remise et retour ont un constat. Un constat non confirmé par l'autre reste affiché
  comme la parole d'une seule personne. (Proposé)

### Casse, retard, litige

- **EC-21.** Le prêt et le service lient les deux participants, pas l'ACP ni le syndic. (Proposé,
  à confirmer par un juriste)
- **EC-22.** Le produit ne désigne aucun responsable et ne calcule aucune indemnité. Il montre aux
  deux ce qu'ils ont convenu et constaté. (Proposé)
- **EC-23.** Un tiers blessé par l'objet se tourne vers les règles communes : la faute (Loi, 6.5
  et 6.6), et le vice de la chose, dont répond son gardien. Le propriétaire est présumé gardien.
  (Loi, 6.16)
- **EC-24.** À la date convenue, l'emprunteur est prévenu, puis le prêteur. Le retard n'entraîne ni
  pénalité, ni note, ni exclusion automatique. (Proposé)
- **EC-25.** Aucune note ni réputation publique. (Proposé)

### Caution et temps

- **EC-26.** Le produit et l'ACP ne reçoivent aucune caution. Des voisins qui en veulent une la
  règlent entre eux. (Proposé) Si l'ACP l'encaissait, elle aurait une dette envers un
  participant, à inscrire dans ses comptes. (Loi, AR du 12 juillet 2012, art. 2)
- **EC-27.** Le produit ne compte ni heures, ni points, ni dette de temps. (Proposé, voir la
  [décision](#9-décisions-à-prendre-par-le-po))

### Modérer

- **EC-28.** Tout participant peut signaler un contenu. L'animateur le laisse, le masque ou le
  retire. L'auteur reçoit toujours le motif. (Proposé ; règlement (UE) 2022/2065, art. 16 et 17)
- **EC-29.** L'animateur ne lit que les offres publiées et les contenus signalés. Il ne lit ni les
  échanges ni les constats. (Proposé)
- **EC-30.** L'animateur ne juge pas son propre contenu. Le signalement attend un autre animateur.
  (Proposé, même idée que G11)
- **EC-31.** Retirer un contenu ne touche aucun titre. Un copropriétaire garde tous ses droits dans
  l'ACP. (Proposé)

### La frontière avec l'ACP

- **EC-32.** Un espace commun se réserve seulement si une clause des statuts ou du ROI, ou une
  décision, le permet. La réservation la cite. (Proposé) Une décision sur l'usage des parties
  communes demande deux tiers des voix. (Loi, 3.88 § 1er, 1°)
- **EC-33.** Repeindre la cage d'escalier, tailler la haie commune : c'est un acte de l'ACP, avec
  son contrat et ses règles, dont C6, C12 et G11. Ce n'est jamais un échange. (Proposé)
- **EC-34.** Un objet acheté par l'ACP lui appartient, et doit être nécessaire à son objet. (Loi,
  3.86 § 3) Le prêter engage l'ACP comme prêteur : il faut une décision. (Proposé)
- **EC-35.** Un échange n'ouvre aucun droit de vote, ne change aucune charge et ne compense aucune
  dette envers l'ACP. (Proposé)

### Données personnelles

- **EC-36.** L'exception « activité strictement personnelle ou domestique » vise la personne
  physique, pas la plateforme. Le règlement s'applique donc à la brique. (RGPD, art. 2 § 2 c ;
  lecture à confirmer)
- **EC-37.** On montre un nom et un moyen de contact choisi. Jamais l'étage, le solde ni une
  absence. (Proposé ; RGPD, art. 5 § 1 c)
- **EC-38.** Une demande d'aide peut parler de santé. L'écran conseille de ne pas l'écrire, et
  l'animateur la masque si on la signale. (Proposé ; RGPD, art. 9)
- **EC-39.** Un échange n'est pas un acte de l'ACP : A1 ne s'applique pas. Clos sans contestation,
  il s'efface après douze mois. Contesté, il reste jusqu'à la fin du désaccord. (Proposé, durée à
  confirmer)
- **EC-40.** Un échange et ses constats se lisent par ses deux parties seulement. Le syndic, le conseil et l'administrateur ne les lisent pas, sauf dépannage
  motivé (S2). (Proposé)

### Partir ou vendre

- **EC-41.** Quand le titre finit, les offres se retirent et les réservations à venir s'annulent.
  Les autres parties sont prévenues. (Proposé)
- **EC-42.** Un objet déjà remis reste dû. La personne partie garde la lecture de ce seul prêt,
  comme donnée qui la concerne, jusqu'au retour. (Proposé)
- **EC-43.** Rien ne passe à l'acheteur du lot : ni offre, ni prêt, ni promesse de service. Rien de
  la brique n'entre dans le dossier de vente. (Proposé)
- **EC-44.** Vendre un lot sur deux ne change rien : il reste un titre. (Proposé)

## 5. Qui peut faire quoi, et par quel titre

| Geste | Titre |
|---|---|
| Activer, fermer la brique | L'assemblée décide. Le syndic l'exécute |
| Désigner l'animateur | L'assemblée, dans la même décision |
| Entrer, sortir | Copropriétaire, pour soi. Occupant si le PO l'ouvre |
| Publier, demander, accepter, constater, contester | Participant, pour ses propres échanges |
| Signaler | Participant |
| Masquer, retirer un contenu signalé | Animateur, qui est un participant |
| Réserver un espace commun | Participant, selon la clause citée |
| Lire un échange | Ses deux parties |
| Voir combien d'échanges ont eu lieu | Copropriétaires, en nombre seulement |

« Animateur » n'est pas un titre du noyau. C'est une fonction interne à la brique.

## 6. Le lien avec les comptes

L'hypothèse de départ tient, avec deux nuances.

| Cas | Dans les comptes de l'ACP ? | Pourquoi |
|---|---|---|
| Prêt ou service entre voisins | **Non** | Les comptes couvrent les opérations, avoirs et dettes de l'ACP (AR 2012, art. 2). Elle n'est pas partie |
| Achat de groupe entre voisins, payé par eux | **Non** | Même raison |
| Achat voté par l'ACP | **Oui** | Une charge, avec fondement, pièce et fonds. Nuance : le meuble doit être nécessaire à son objet (3.86 § 3) |
| Espace commun prêté sans prix | **Non** | Aucun mouvement. Ses frais courants sont déjà des charges |
| Espace commun loué | **Oui, si l'ACP encaisse** | Nuance : le bien est en indivision entre les copropriétaires. À qui revient le loyer, et peut-elle louer ? Question au juriste |
| Caution reçue par l'ACP | **Oui, comme une dette** | C'est pourquoi EC-26 l'écarte |

- **EC-45.** La brique n'écrit jamais dans les comptes. Ce qui y entre passe par une charge ou un
  encaissement du noyau, avec ses titres et ses règles. (Proposé, suite de K1 et C11)

La suite comptable de la location est dans
[comptabilite-complete.md](comptabilite-complete.md#7-le-lien-avec-léconomie-circulaire).

## 7. Scénarios

```gherkin
Fonctionnalité: Des voisins s'entraident dans leur ACP

  Contexte:
    Étant donné l'ACP « Les Tilleuls », dont l'assemblée a activé l'économie circulaire
    Et Nadia et Omar, copropriétaires et participants

  # Nominal
  Scénario: Nadia prête son échelle
    Étant donné une offre « échelle, trois mètres » de Nadia
    Quand Omar la demande du 3 au 5 mai 2027 et que Nadia accepte
    Et que les deux confirment le constat de remise, puis celui de retour
    Alors le prêt est clos
    Et le registre des mouvements de l'ACP n'a reçu aucune ligne

  # Refus
  Scénario: Deux réservations se chevauchent
    Étant donné l'échelle acceptée pour Omar du 3 au 5 mai
    Quand Rachid la demande du 5 au 6 mai
    Alors la demande est refusée et les dates libres sont montrées

  # Refus
  Scénario: Repeindre les communs n'est pas un échange
    Quand un copropriétaire ouvre l'espace commun « cage d'escalier » à un service
    Alors l'offre est refusée, avec un renvoi vers les contrats de l'ACP

  # Bord
  Scénario: Omar vend son lot avant de rendre l'échelle
    Étant donné un prêt remis à Omar, à rendre le 20 juin
    Quand son titre finit le 15 juin
    Alors ses offres sont retirées
    Et il lit encore ce prêt, et rien d'autre de la brique
    Et l'acheteur du lot n'en voit rien

  # Bord
  Plan du scénario: La loi du prêt dépend de sa date
    Quand un prêt est conclu le <date>
    Alors il retient la version « <version> »

    Exemples:
      | date       | version          |
      | 2027-08-31 | ancien Code civil |
      | 2027-09-01 | Livre 7          |

  # Sécurité
  Scénario: Un échange ne se lit pas depuis un autre titre
    Quand le syndic, sans lot dans l'ACP, demande l'échange de Nadia et Omar
    Alors la réponse est la même que pour un échange qui n'existe pas

  # Sécurité
  Scénario: Un titre dans une ACP n'ouvre pas une autre ACP
    Étant donné Omar, copropriétaire aux « Tilleuls » seulement
    Quand il demande les offres d'une autre ACP
    Alors il est refusé

  # Sécurité
  Scénario: Retirer la brique ne change rien au noyau
    Étant donné les soldes, les titres et les décisions de l'ACP
    Quand la brique est retirée
    Alors ils sont identiques
```

## 8. Ce que ce modèle exige du noyau 0.1.0

| Besoin | Règle ou champ | État |
|---|---|---|
| Un accès par titre, borné à l'ACP | T1, T2, `AccesAcp`, K2 | **Couvert** |
| Un titre qui finit à la vente | Qualité du copropriétaire, vente constatée | **Couvert** |
| Une décision pour activer | Dernière ligne du tableau des majorités : absolue | **Couvert** |
| Une personne citée par un identifiant | A5 | **Couvert** |
| Une personne sans titre lit ses propres données | Accès hors titre, § 3 du noyau | **Couvert** pour ses données. À préciser pour un prêt en cours |
| Un titre pour l'occupant | `Titre.nature`, liste fermée sans occupant | **Manque**, si le PO ouvre aux occupants |
| Activer une brique par ACP | K3 le dit, aucun champ du contrat ne le porte | **Manque**, à ajouter avec la première brique |
| Savoir qu'un titre a fini, sans que le noyau connaisse la brique | K1 | **Manque** : un signal générique, ou une lecture des titres à chaque geste. Au choix de l'architecte |
| Désigner un espace commun | L'acte de base ne connaît que des lots | **Manque**. La brique peut tenir son propre nom d'espace, avec la clause citée |
| Encaisser un loyer d'un espace commun | `EncaissementDemande.lot` est exigé | **Manque**, détaillé dans [le modèle comptable](comptabilite-complete.md#8-ce-que-ce-modèle-exige-du-noyau-010) |

Rien ne bloque la 0.1.0. Aucun de ces manques ne perd une donnée si on l'ajoute plus tard.

## 9. Décisions à prendre par le PO

| Sujet | Options | Recommandation | Ce qui change |
|---|---|---|---|
| **Participants** | A : copropriétaires seuls. B : occupants invités, sans titre. C : un titre « occupant », inscrit par l'administrateur sur la déclaration du copropriétaire du lot, qui n'ouvre que les briques | **C**, au moment de faire la brique. A en attendant | A : les locataires, souvent les premiers intéressés, restent dehors. B casse T1 et K2. C touche le noyau : une nature de titre, une fin de titre, des données de plus |
| **Compter le temps** | A : aucun compteur. B : des heures affichées, sans valeur. C : des crédits qui s'échangent | **A** | B et C créent des dettes à régler quand on part, et rapprochent le service d'un revenu. C est à faire valider par un fiscaliste |
| **Caution** | A : hors produit. B : notée, mais réglée entre voisins. C : tenue par l'ACP | **A** | C met l'argent des voisins dans les comptes de l'ACP |
| **Animateur** | A : le syndic. B : le conseil. C : un participant désigné par l'assemblée | **C** | A alourdit et peut coûter. B mêle contrôle du syndic et vie de voisinage. C demande un volontaire : sans lui, pas de brique |
| **Activer** | A : l'assemblée. B : le syndic seul | **A** | A attend une assemblée, mais tout le monde l'a voulu |
| **Garder un échange clos** | A : douze mois. B : jusqu'à effacement demandé | **A** | B garde longtemps des données que plus personne n'utilise |

## 10. Questions ouvertes

**Pour le juriste**

1. Une ACP peut-elle offrir cet outil à ses occupants, vu son objet ? (3.86 § 3)
2. Qui est responsable du traitement des données : l'ACP, ou celui qui exploite KoproGo ? Le
   consentement est-il la bonne base, ou le contrat ? (RGPD, art. 6)
3. L'ACP ou l'exploitant est-il un hébergeur au sens du règlement (UE) 2022/2065, et avec quels
   devoirs vu sa taille ? L'exclusion de l'article 19 ne vise pas les articles 16 et 17.
4. Qui peut louer un espace commun, et à qui revient le loyer ?
5. Une entraide que l'ACP organise elle-même relève-t-elle de la loi du 3 juillet 2005 sur les
   volontaires, avec son devoir d'assurance ? Le modèle l'évite : l'ACP n'organise rien.
6. Quelles règles du bail s'appliquent au prêt dès septembre 2027 pour l'usure et le retard ?

**Pour le fiscaliste**

7. Des services réciproques et réguliers entre voisins sont-ils un revenu imposable ? **Non lu à la
   source** : la version Justel du Code des impôts sur les revenus n'est plus mise à jour depuis
   2002, et le site du SPF Finances a refusé la lecture automatique. Le modèle n'utilise donc
   aucune règle fiscale. Il écarte l'argent et les crédits, ce qui réduit la question sans y répondre.

**Pour une assurance**

8. L'assurance de l'immeuble ou une assurance familiale couvre-t-elle un accident lors d'un prêt ou
   d'un service ? Non vérifié.
