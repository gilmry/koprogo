# Epics et stories de la 0.1.0

- **Statut** : reprises une dix-neuvième fois le 2026-12-28, après les cinq décisions du PO de ce jour. Elles
  suivent les entrées ci-dessous et le modèle, dans leur texte du commit `18ababe0`. Cette reprise n'est pas encore
  relue par le [Validateur](../validation.md), dont le dernier avis porte sur un texte plus ancien. Le PO garde tout
  le périmètre de la 0.1.0, livré en quatre étapes : [Estimation](#estimation). Il accepte les choix faits par
  délégation comme base de travail. Il n'a pas accordé le passage au code.
- **Entrées** : [PRD](../prd.md), [architecture](../architecture.md),
  [matrice des rôles](../matrice-des-roles.md), [contrat d'API](../../../openapi/koprogo.openapi.json),
  [sécurité](../securite.md), [preuves](../preuves-securite.md), [tests d'intrusion](../tests-intrusion.md),
  [mutants](../../../tests/mutants/catalogue.toml), [parcours](../parcours.json).

| Epic | Incrément | Stories | S | M | L |
|---|---|---|---|---|---|
| [0. Fondations](0-fondations.md) | avant 1 | 13 | 1 | 5 | 7 |
| [1. Titres et accès](1-titres-et-acces.md) | 1 | 44 | 2 | 29 | 13 |
| [2. Statuts et lots](2-statuts-et-lots.md) | 1 | 13 | 3 | 3 | 7 |
| [3. Dossier](3-dossier.md) | 1 | 18 | 4 | 6 | 8 |
| [4. Assemblée](4-assemblee.md) | 2 | 38 | 4 | 26 | 8 |
| [5. Comptes](5-comptes.md) | 3 | 31 | 1 | 25 | 5 |
| [6. L'ACP dure](6-l-acp-dure.md) | 4 | 45 | 6 | 21 | 18 |
| **Total** | | **202** | 21 | 115 | 66 |

Cent quarante-deux stories se sont ajoutées aux 61 premières, et une, la 6.22, est retirée. Elles prennent un numéro libre à la fin de
leur epic : aucun autre numéro n'a bougé.

- Première reprise, neuf découpes : 2.9, 4.13, 5.12, 5.13, 5.14, 6.8, 6.9, 6.10 et 6.11.
- Seconde reprise, huit stories : 1.12 (première administratrice), 1.13 (accès sans second facteur), 5.15 (clore des
  travaux), 5.16 (réserve trop basse), 5.17 (première clôture après une reprise), 6.12 (confirmer la vente), 6.13
  (frais extraordinaires) et 6.14 (corriger un acheteur ou des droits).
- Troisième reprise, quatre stories : 1.14 (fermer un accès), 1.15 (ajouter une administratrice), 1.16 (corriger le
  courriel d'une personne sans compte) et 1.17 (rouvrir après une restauration).
- Quatrième reprise, huit stories : 1.18 (relire ce qu'un accès fermé a fait), 1.19 (faire partir une administratrice),
  1.20 (corriger l'adresse d'une personne sans compte), 6.15 (remplacer un constat, ou le dire sans suite), 6.16
  (revérifier un constat), 6.17 (partager les charges au jour de la jouissance), 6.18 (clore quand une vente attend) et
  6.19 (confirmer un acte appris après une clôture).
- Cinquième reprise, vingt-deux stories, dont vingt et une restent : 1.21 (effacer une pièce), 1.22 (corriger un nom), 1.23
  (faire confirmer un titre par une autre), 1.24 (clore un titre), 1.25 (refaire les gestes de la commande), 1.26 (courriel
  d'un syndic sans compte), 1.27 (fiche d'une administratrice), 1.28 (corriger l'inscription d'une ACP), 2.10 (faire valider
  l'acte de base par une autre), 2.11 (erreur de saisie de l'acte de base), 5.18 (note ou facture d'un exercice clos), 5.19
  (paiement mal attribué), 5.20 (note de crédit), 6.20 et 6.21 (corriger les premiers titulaires, avant puis après la
  reprise), 6.23 (personnes du constat), 6.24 (titulaires d'un lot neuf), 6.25 (note tardive après une vente), 6.26 (comptes
  d'un lot divisé ou corrigé), 6.27 (procuration à vérifier) et 6.28 (coordonnées de l'acheteur).
- Sixième reprise, huit stories : 3.6 (pièce de remboursement privée), 3.7 (faire effacer ses données), 3.8 (l'essentiel
  d'abord, et à qui poster), 4.14 (corriger une présence ou une heure), 4.15 (accord au courriel), 5.21 (encaisser sans
  lot), 5.22 (payer une somme due sans appel) et 6.29 (adresse pour un recommandé).
- Septième reprise, une story : 6.30 (finir la désignation d'un mandataire), à part de 6.12, déjà pleine. La 6.22 est retirée,
  car le PO a supprimé le délai qu'elle prouvait. Son numéro ne resservira pas.
- Huitième reprise, douze stories : 1.29 (agir avec un accès toujours ouvert), 1.30 (relire le compte avant d'ouvrir une
  session), 1.31 (garder une demande de mot de passe oublié), 1.32 (relire les titres sous chaque verrou), 1.33 (titre d'une
  société, à part de 1.6), 3.9 (refuser une fiche effacée), 3.10 (effacer pendant qu'un autre geste avance), 3.11 (fiche effacée
  après une restauration), 3.12 (attendre avant de répondre à un effacement), 3.13 (ce qui retient un effacement, à part de 3.7),
  4.16 (PV qui nomme une personne effacée) et 6.31 (ordre des titulaires).
- Neuvième reprise, treize stories : 0.8 (motifs interdits), 0.9 (mutants déclarés), 0.10 (voisins vérifiés), 0.11 (forme du
  catalogue des mutants, à part de 0.9), 1.34 (appareil
  reconnu), 1.35 (avertissements), 1.36 (assemblée dont vient un titre), 1.37 (homonymes), 3.14 (quota et pièce altérée), 5.23
  (dette choisie), 6.32 (écriture corrective), 6.33 (corriger une vente confirmée) et 6.34 (fin de lecture du syndic
  sortant). La 6.1 dit maintenant qu'un syndic échu ne fait plus rien, sauf remettre le dossier.
- Dixième reprise, dix-sept stories. KoproGo avertit au lieu de refuser, et les stories trop pleines se coupent : 0.12
  (licences des dépendances), 1.38 (relire ce qui a été montré, à part de 1.35), 1.39 (page « à propos »), 2.12 (ce qui fonde
  un acte modificatif, à part de 2.3), 2.13 (montant de mise en concurrence, à part de 2.6), 3.15 (à quoi servent mes
  données), 3.16 (numéro de l'ACP sur chaque document), 4.17 et 4.18 (préparer, puis confirmer un syndic élu sans quorum ou
  selon le PV), 4.19 (point ajouté et assemblée remplacée, à part de 4.1), 4.20 (résultat proclamé), 5.24 (facture à relire
  avant de la valider, à part de 5.4), 5.25 (appel sans budget voté, à part de 5.6), 6.35 (lien avec un relevé qui manque),
  6.36 (compléter une remise), 6.37 (copie et inventaire) et 6.38 (diviser un lot qu'un constat attend).
- Onzième reprise, aucune story neuve : les valeurs qui manquaient aux tests ([pertinence des tests](../pertinence-des-tests.md)),
  la 0.2 passe de M à L, et l'incrément 1 se coupe en huit étapes.
- Douzième reprise, vingt-sept stories. Avant l'incrément 1 : 0.13 (la clé d'un envoi, trente jours). Titres : 1.40
  et 1.41 (préparer, puis confirmer la fin d'un titre de syndic), 1.42 (compte relu quand un accès vient de changer,
  à part de 1.30). Dossier : 3.17 (annoncer la fin d'un titre), 3.18 (effacement d'un représentant parti).
  Assemblée : 4.21 (révoquer un syndic), 4.22 et 4.23 (observations des occupants, puis leur fin), 4.24 à 4.26 et
  4.32 (litige : fin sans jugement, correction, issue, partie adverse), 4.27 à 4.31 (votes notés : leur fin, un
  litige, un PV pas transmis, mes données, une restauration). Comptes : 5.26 à 5.29 (frais d'un procès). L'ACP
  dure : 6.39 (exercice clos après un procès), 6.40 et 6.41 (procédures de départ et de limitation), 6.42 (informer
  une personne), 6.43 (représentant parti, décès). La 1.21 suit l'annonce d'une pièce de litige, et la 1.30 passe de
  L à M.
- Treizième reprise, trois stories, à part de 4.28 : 4.33 (votes gardés quand un litige est remplacé), 4.34 (quand
  une fin ou un jugement change) et 4.35 (jusqu'à quand un litige les retient). La 4.29 passe de S à M, la 4.27 et
  la 4.31 de M à L. Chaque preuve de sécurité du 28 décembre est nommée dans sa story.
- Quatorzième reprise, aucune story neuve, aucune taille changée : quatre preuves demandées par les [essais
  d'intrusion](../tests-intrusion.md) entrent en 1.39, 2.12, 2.13, 4.9 et 6.2, et trois se complètent en 1.41, 4.25
  et 4.28.
- Quinzième reprise, aucune story neuve, aucune taille changée : six textes précisés (0.5, 4.10, 4.26, 4.28, 4.31 et 4.33),
  treize tests nommés, et la limite de cinq mutants dite en 0.11. La 0.2 joue
  chaque exemple du contrat, et la 0.9 suit la table de rejeu de l'[ADR 0072](../../adr/0072-mutants-declares.md).
- Seizième reprise, trois stories : 4.36 (recours, à part de 4.26), 5.30 (parts après un recours ou une correction, à
  part de 5.26) et 6.44 (de même après une clôture, à part de 6.39). Un litige dit qui a fait la demande de départ, un
  jugement a quatre réponses, et la dispense des frais se calcule. La démolition motivée a sa ligne en 4.1 et 4.19. Aucune
  autre taille ne change.
- Dix-septième reprise, deux stories : 5.31 (pour qui vaut la dispense, et la charge sans autre payeur, à part de 5.26) et
  6.45 (lot vendu, à part de 6.13, 6.17, 6.19 et 6.39). Aucune autre taille ne change.
- Dix-huitième reprise, aucune story neuve, aucune taille changée : des essais précisés en 4.26, 4.36, 5.30, 5.31 et 6.45,
  et quatre preuves nommées en 4.11 et 4.26, après la [relecture des tests](../pertinence-des-tests.md).
- Dix-neuvième reprise, cinq stories, après les décisions du PO du 2026-12-28 : 1.44 (lire la lettre de démission ou
  l'acte de décès, à part de 1.41), 4.37 et 4.38 (jugement d'un syndic partie au procès : l'attente, puis l'accord,
  à part de 4.26 et 4.36), 6.46 (PV signé déposé par le syndic, à part de 4.9 et 6.2), et 1.43 (mutants d'écran, à
  part de 0.9). La trace des corrections est en 4.27, le devis unique sans motif en 5.2. Aucune autre taille ne
  change.

Quatre de ces stories portent un test commun et la liste des gestes ou des cas qu'il couvre : 1.29, 1.32, 1.35 et 3.9.
Une story plus tardive y ajoute son geste, chez elle, en une ligne.

## Ordre de travail

Les numéros rangent les sujets, pas le travail. Voici un ordre où chaque story vient après toutes celles qu'elle attend.

| Incrément | Ordre |
|---|---|
| Avant 1 | 0.1, 0.8, 0.11, 0.12, 0.2, 0.3, 0.4, 0.9, 0.5, 0.6, 0.7, 0.13, 0.10 |
| 1. L'ACP existe | 1.12, 1.1, 1.2, 1.3, 1.37, 1.15, 1.4, 1.34, 1.43, 1.39, 1.31, 1.30, 1.5, 3.1, 1.6, 1.35, 1.24, 1.33, 1.23, 1.40, 1.41, 1.44, 1.36, 1.38, 1.8, 3.14, 1.7, 2.1, 2.2, 2.10, 2.4, 3.3, 3.17, 3.8, 1.28, 2.5, 2.7, 3.16, 3.2, 1.16, 1.20, 1.26, 1.27, 1.9, 1.10, 3.6, 1.13, 1.14, 1.42, 1.32, 1.19, 1.29, 2.3, 2.12, 2.11, 2.6, 2.13, 1.18, 1.11, 2.8, 2.9, 1.21, 1.22, 1.17, 1.25, 3.4, 3.15, 3.7, 3.13, 3.18, 3.9, 3.10, 3.11, 3.12, 3.5 |
| 2. L'ACP décide | 4.1, 4.2, 4.15, 4.4, 4.19, 4.5, 4.22, 4.7, 4.6, 4.14, 4.8, 4.13, 4.9, 4.16, 4.23, 4.10, 4.20, 4.27, 4.17, 4.18, 4.21, 4.11, 4.24, 4.26, 4.32, 4.25, 4.36, 4.28, 4.33, 4.34, 4.35, 4.37, 4.38, 4.29, 4.30, 4.31, 4.3, 4.12 |
| 3. L'ACP compte | 5.1, 5.12, 5.2, 5.3, 5.4, 5.26, 5.31, 5.24, 5.20, 5.5, 5.27, 5.28, 5.30, 5.16, 5.6, 5.25, 5.7, 5.19, 5.8, 5.10, 5.21, 5.22, 5.13, 5.14, 5.9, 5.29, 5.15, 5.17, 5.18, 5.23, 5.11 |
| 4. L'ACP dure | 6.1, 6.2, 6.46, 6.29, 6.3, 6.8, 6.36, 6.34, 6.37, 6.43, 6.4, 6.9, 6.5, 6.35, 6.10, 6.27, 6.15, 6.12, 6.28, 6.23, 6.30, 6.16, 6.11, 6.17, 6.20, 6.21, 6.31, 6.24, 6.18, 6.32, 6.39, 6.44, 6.19, 6.25, 6.26, 6.38, 6.13, 6.45, 6.33, 6.14, 6.6, 6.40, 6.41, 6.42, 6.7 |

L'annonce (3.3) vient avant les actes qui préviennent, et les comptes de l'ACP (2.6) avant le premier appel (5.6). La
relecture de ce qu'un accès fermé a fait (1.18) vient après les actes qu'elle liste (1.9 et 2.6).
Clore un titre (1.24) vient avant d'en confirmer un autre (1.23). Les gestes de la commande se refont (1.25) après la
dernière story qui en ajoute un. Une correction de titulaires (6.20) suit le constat, sa confirmation et la fin d'une
désignation de mandataire (6.30). Chercher une personne dans toutes les ACP naît en 1.26 : 1.13, 1.14, 1.22 et 3.13 s'en servent.
L'effacement (3.7) ne s'ouvre à personne avant 3.13, qui dit ce qui le retient.
La fin d'un titre de syndic se prépare (1.40), puis se confirme (1.41), lettre lue (1.44), avant l'assemblée dont vient un titre (1.36). Le compte se relit
d'abord à la connexion (1.30), puis quand un accès vient de changer (1.42). Les titres se relisent sous chaque verrou (1.32) dès
l'étape 5, et un nom corrigé (1.22) vient après. Un litige se termine, se juge et se corrige (4.24 à 4.26 et 4.32), puis ses
recours se suivent (4.36), avant que ses frais se lient (5.26 à 5.31). L'écriture d'un exercice clos suit (6.39, 6.44),
puis le lot vendu (6.45). Les votes
gardés viennent après : un litige (4.28), son remplacement (4.33), sa fin qui change (4.34), puis le jour lu (4.35), le jugement
qui attend un accord (4.37), l'accord (4.38), l'annonce (4.29) et la restauration (4.31). Le PV signé déposé par le syndic (6.46) suit
la séance convoquée sans syndic (6.2).
Les gates de motifs interdits (0.8) et de mutants (0.11, puis 0.9) viennent tôt : ils servent à toutes les stories suivantes.
Le lanceur des mutants d'écran (1.43) vient juste avant la première story qui en ancre un (1.39).
L'avertissement commun (1.35) vient avant chaque acte qui en rend un, et l'écriture corrective (6.32) avant les corrections qui
s'en servent. Le numéro de l'ACP (3.16) arrive juste après les premiers documents, et chaque sorte ajoutée ensuite le porte. La
pièce de remboursement (3.6) vient bien avant l'avoir rendu (5.14), et l'accord au courriel (4.15) avant de
convoquer (4.4).

## Les étapes de l'incrément 1

Soixante-quinze stories font trop pour un seul lot. Voici une coupe en huit étapes, dans l'ordre de travail ci-dessus. Chacune se
montre à une personne, qui y fait quelque chose. C'est une **proposition décidée par délégation du PO** : le PO ne l'a pas validée.
Toutes les démonstrations se font avec des données fictives.

| Étape | On la montre à | Ce que cette personne y fait | Stories | Nombre | Jours | Attend |
|---|---|---|---|---|---|---|
| 1. Entrer | Sofia et Rosa, administratrices | se connecter avec un second facteur, inscrire une personne, voir un homonyme, retrouver un accès perdu | 1.12, 1.1, 1.2, 1.3, 1.37, 1.15, 1.4, 1.34, 1.43, 1.39, 1.31, 1.30 | 12 | 9,25 | incrément 0 |
| 2. Un syndic en titre | Bruno, syndic | entrer dans Les Tilleuls, une fois son titre inscrit par Sofia et confirmé par Rosa, déposer une pièce et la lire, tenir les preuves de son mandat ; Sofia prépare la fin d'un titre, Rosa lit la lettre et la confirme | 1.5, 3.1, 1.6, 1.35, 1.24, 1.33, 1.23, 1.40, 1.41, 1.44, 1.36, 1.38, 1.8, 3.14, 1.7 | 15 | 12 | étape 1 |
| 3. Chacun son lot | Nadia, copropriétaire | lire ses quotités dans l'acte de base validé, recevoir une annonce, demander la liste des participants, vérifier que rien n'a été retouché | 2.1, 2.2, 2.10, 2.4, 3.3, 3.17, 3.8, 1.28, 2.5, 2.7, 3.16, 3.2 | 12 | 9,25 | étapes 1 et 2 |
| 4. Confier et corriger | Bruno, puis Anne, déléguée | déléguer une tâche et la reprendre, voir un dépannage s'ouvrir avec son motif, faire corriger une adresse | 1.16, 1.20, 1.26, 1.27, 1.9, 1.10, 3.6 | 7 | 5,75 | étapes 1, 2 et 3 |
| 5. Fermer un accès | Sofia et Rosa | fermer un accès pendant qu'il sert, voir qu'il n'ouvre plus rien, en rendre un sans second facteur, faire partir une administratrice | 1.13, 1.14, 1.42, 1.32, 1.19, 1.29 | 6 | 5,25 | étapes 1, 2, 3 et 4 |
| 6. Des règles et un passé | Bruno, syndic | inscrire les règles, les comptes et la situation de départ, corriger l'acte de base, voir ses échéances | 2.3, 2.12, 2.11, 2.6, 2.13, 1.18, 1.11, 2.8, 2.9 | 9 | 7,25 | étapes 2, 3, 4 et 5 |
| 7. Réparer et rouvrir | la personne qui tient le serveur (Sluis) | effacer une pièce déposée à tort, corriger un nom, rejouer le journal après une restauration, refaire les gestes, puis rouvrir | 1.21, 1.22, 1.17, 1.25 | 4 | 3,75 | étapes 1, 2, 3, 4 et 5 |
| 8. Mes données, et tout le flux | Nadia, puis le PO | lire, corriger et faire effacer ses données ; le PO voit le flux 1 en entier et juge l'incrément | 3.4, 3.15, 3.7, 3.13, 3.18, 3.9, 3.10, 3.11, 3.12, 3.5 | 10 | 8,5 | étapes 1, 2, 3, 4, 5, 6 et 7 |
| **Total** | | | | **75** | **61** | |

- Chaque étape attend aussi l'incrément 0 en entier.
- Aucune story n'attend une story d'une étape plus tardive, et aucune n'est retirée.
- Une étape montrée n'ouvre pas le produit à une vraie personne : « Avant de commencer » et la 3.5 restent entières.
- L'effacement (3.7) reste fermé à tous jusqu'à la 3.13, dans la même étape 8.

## Ce que dit une story

- **Exigences** : les `FR` du PRD et les `SEC` de l'architecture qu'elle sert.
- **Points d'API** : ceux qu'elle crée. Chacun est créé par une seule story.
- **Après** : les stories à finir avant. Elles sont du même incrément ou d'un précédent, et toujours avant elle dans
  l'ordre de travail. Leur numéro peut être plus grand.
- **Écran** : la page du PRD, § 8, où la story se voit, puis les états, les refus et les attentes à montrer. La maquette
  part de cette ligne.
- **Refus** : chacun tient à l'un des cinq cas du modèle, § 1. Dans `@negative`, il est écrit « (cas 1) » à « (cas 5) ». Dans
  `@edge` et `@security`, le code du contrat donne le cas (`x-cas-de-refus`). Hors de ces cas, KoproGo avertit, garde la trace
  et exécute.
- **Taille** : une story tient en une session de travail. S, M ou L, jamais plus.
- **`@security`** : la protection visée, puis le **défaut à remettre**. Le défaut remis, ce test doit échouer, sinon il
  ne compte pas ([sécurité, § 5](../securite.md)).
- **Preuves** : les tests nommés dans [preuves-securite.md](../preuves-securite.md) et dans le
  [catalogue](../../../tests/mutants/catalogue.toml), et des mutants.
- **Mutants** : le catalogue fait foi, son champ `story` dit la story de chaque mutant, et les stories ne recopient pas les
  identifiants neufs. Ceux d'une story, ici la 4.7, se lisent ainsi :
  `grep -B3 '^story = "4.7"$' tests/mutants/catalogue.toml | grep '^id'`.
- **Note** : qui a décidé et qui doit relire. « Validé par le PO » vaut pour D1 à D14 et trois droits. « Gardé par
  le PO » vaut pour ce qu'il a relu le 2026-12-26 : le modèle en tient la liste, en tête. « Décidé par le PO », avec
  sa date, vaut pour ses choix du 2026-12-27 et ses cinq décisions du 2026-12-28 : lettre ou acte de décès lus par
  qui confirme (1.44), PV signé déposé par le syndic (6.46), accord sur un jugement (4.38), trace des corrections
  (4.27), devis unique sans motif (5.2). Le reste est « décidé par délégation du PO ». Il l'accepte comme base de
  travail, et peut revenir sur chaque choix.

## Estimation

Ce n'est qu'une estimation : rien n'a encore été mesuré. Avec le gabarit de Foyer (S = 0,5 jour, M = 0,75 jour,
L = 1 jour), les 202 stories font 162,75 jours, et 195,3 jours avec un cinquième de réserve. On corrigera après l'epic 0,
avec les durées réelles.

| Epic | 0 | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|---|
| Jours, sans réserve | 11,25 | 35,75 | 10,75 | 14,5 | 29,5 | 24,25 | 36,75 | 162,75 |

**Décidé par le PO le 2026-12-28** : tout le périmètre de la 0.1.0 reste, et il se livre en quatre étapes, une par incrément.
L'accord pour le code n'est pas donné.

| Livraison | Stories | Jours | Cumul | Cumul avec la réserve |
|---|---|---|---|---|
| 1. L'ACP existe, avec l'incrément 0 | 88 | 72,25 | 72,25 | 86,7 |
| 2. L'ACP décide | 38 | 29,5 | 101,75 | 122,1 |
| 3. L'ACP compte | 31 | 24,25 | 126 | 151,2 |
| 4. L'ACP dure | 45 | 36,75 | 162,75 | 195,3 |

- **L'incrément 0 reste tenable** : treize stories et 11,25 jours, 13,5 avec la réserve. Il en faisait sept et 6,5. La plus incertaine est 0.9.
- **L'incrément 1 est trop gros pour un seul lot** : soixante-quinze stories et 61 jours, 73,2 avec la réserve. Il
  en faisait soixante-treize et 59,75. Il ne tient que coupé en étapes montrées une à une : [la coupe
  proposée](#les-étapes-de-lincrément-1) attend le PO.
- **L'incrément 2 grossit aussi** : trente-huit stories et 29,5 jours, 35,4 avec la réserve. Il en faisait
  trente-six et 28.

## Finie, pour toute story

1. Les tests des quatre classes ont d'abord échoué, puis passent.
2. Le défaut remis fait échouer le test.
3. Les droits suivent la matrice des rôles, avec un refus prouvé pour chaque « non ».
4. `bash harness/ci.sh` est vert, sur un commit nommé.
5. Le contrat, le code et l'écran concordent.
6. La documentation touchée est à jour.
7. Une personne a relu.
8. Chaque mutant que le catalogue donne à la story est ancré dans la même PR, et tué ([ADR 0072](../../adr/0072-mutants-declares.md)). La
   story porte alors une ligne « Fait », avec la date et le numéro de la PR.
9. Les [règles de codage](../preuves-securite.md#5-règles-de-codage-sûr) sont suivies : 0.8 les pose, chaque story les garde.

## Avant de commencer

| Quand | Il faut |
|---|---|
| Première donnée réelle | le format de preuve fixé chez Kongruenz, et les réponses de l'ASBL aux questions du groupe C |
| Première donnée réelle | la réponse du PO, puis de l'ASBL, à P-1, P-4 et P-5 de la [protection des données](../protection-des-donnees.md#à-décider-par-le-po), puis 6.40, 6.41 et 6.42 : aucune n'est accordée à ce jour |
| Première donnée réelle | la série A des [tests d'intrusion](../tests-intrusion.md) : TI-02, 03, 04, 05, 08, 09, 10, 12, 13, 14, 16, 17, 18, 19, 20, 29, 30, 31, 32, 34, 35, 40, 41, 42, 43, 46, 47, 48, 49, 50, 51, 52, 53, 56, 57, 58, 60 et 62, soit 38 ; un scénario dont l'écran n'existe pas encore se joue avant qu'une donnée réelle y entre |
| La release 0.1.0 | la série B : TI-01, 06, 07, 11, 15, 21, 22, 23, 24, 25, 26, 27, 28, 33, 36, 37, 38, 39, 44, 45, 54, 55, 59, 61, 63, 64 et 65, soit 27 ; et les scénarios de la série A à rejouer (6.7) : 26 des 65 se rejouent à chaque release, dont 19 de la série A |
| Première recette | le [plan de gestion des vulnérabilités](../plan-vulnerabilites.md) appliqué |
| Usage réel d'une règle du groupe B, TVA comprise | la relecture d'un syndic professionnel ou d'un comptable du pilote ; un juriste seulement si un doute reste |
| Ouvrir l'incrément 2 | trois entretiens |
| Ouvrir l'incrément 3 | une ACP pilote |

## Ce qui attend une personne

Le PO a trié les avis en trois groupes le 2026-12-27. Le [modèle](../../domaine/modele-de-domaine.md#qui-répond-et-quand) dit le
groupe de chaque question, qui répond et avant quoi. Aucune question numérotée n'est dans le groupe A.

- **Groupe B** : un syndic professionnel ou un comptable du pilote, avant l'usage réel de la règle. Un juriste
  seulement si un doute reste.
- **Groupe C** : l'ASBL, avant toute donnée réelle.
- **Dans une story**, « à confirmer par un juriste » ou « par un comptable » se lit selon ce tri. Une question à cheval
  sur deux groupes a une ligne dans chacun.
- Neuf questions ont une réponse depuis le 2026-12-27 : 1, 10, 20, 23, 25, 27 et 43 en droit, 1 et 6 en comptes. Aucun
  professionnel ne les a relues. Les autres sont ouvertes, et personne n'est encore nommé pour le groupe B.
- Le modèle, § 13, tient la [liste fermée des avertissements](../../domaine/modele-de-domaine.md#les-avertissements), un par acte,
  avec la question de chacun. La règle commune est en 1.35.

### Questions de droit

Numéros du [modèle](../../domaine/modele-de-domaine.md#13-questions-de-droit), § 13.

| Groupe | Question | Quoi | Stories |
|---|---|---|---|
| C | 3 | ce que lit un syndic sortant, et combien de temps | 6.3, 6.8, 6.34, 6.43 |
| B | 8, 14, 5 | deux tiers exactement, cinquième prouvé par requête, lot suspendu dans le quorum | 4.7, 4.3, 4.5 |
| B | 6, 7 | plafonnement à l'unanimité ; une seule personne présente | 4.7, 4.8 |
| C | 19, 4 | son propre vote, nom dans un PV | 4.9, 3.7, 4.27, 4.28, 4.29, 4.30, 4.31, 4.33, 4.34, 4.35, 4.38, 6.46 |
| B | 30, 32 | appel au nom du mandataire ou du premier inscrit ; premier exercice où la réserve est due | 5.6, 5.16, 6.31 |
| C | 21 | décompte de l'ancien copropriétaire | 6.11 |
| C | 34 | dates et procurations lues par le vendeur et par l'acheteur | 6.11 |
| B | 34 | procuration déclarée ou inscrite, laquelle fait foi | 6.27 |
| B | 24 | qui porte les frais extraordinaires | 6.13 |
| B | 28, 31 | assemblée ou appel le jour même du compromis ou de l'acte | 6.10 |
| B | 33, 35 | erreur vue après la confirmation, acte rectificatif | 6.12, 6.14, 6.16, 6.33 |
| B | 37 | acte appris après une clôture | 6.19, 6.32 |
| B | 38 | vente qui attend, sans syndic en fonction | 6.10 |
| C | 36 | traces gardées cinq ans | 1.15 |
| B | 39 | premiers titulaires corrigés, votes et actes d'entre-temps | 6.20, 6.21 |
| B | 40 | erreur de recopie de l'acte de base, sur la même pièce | 2.11, 2.12 |
| C | 41 | pièce effacée alors qu'un acte la cite | 1.21 |
| B | 41 | valeur de l'acte qui cite la pièce effacée | 1.21 |
| C | 15 | ce qui se ferme à la partie adverse d'un litige | 4.32, 5.29, 6.3, 6.8 |
| B | 16 | votes recalculés après une correction | 4.14 |
| B | 42 | accord au courriel retiré sans écrit | 4.15 |
| B | 44 | mandat voté pour plus de trois ans | 1.6, 1.35, 4.9 |
| C | 45, 46 | liste sans coordonnées, sans syndic suivant ; adresse pour un recommandé | 6.3, 6.29 |
| B | 46 | convocation par recommandé, sans syndic | 6.29 |
| C | 47 | effacement retenu par une désignation de mandataire | 3.13 |
| B | 47, 48 | fin de cette désignation, renonciation comprise, et procuration déjà donnée | 6.30, 2.5, 6.14, 6.20, 6.21 |
| B | 49 | vote entre l'acte et la confirmation | 6.12, 6.30 |
| C | 50 | représentant d'une société, son effacement et ses annonces | 3.13, 1.13, 1.14, 1.22, 1.33 |
| C | 51 | effacement d'un syndic sortant retenu jusqu'à la remise | 3.13, 3.18, 6.34, 6.36 |
| B | 52 | appel après une décision qui attend l'acte modificatif | 4.10, 5.6 |
| B | 53 | syndic élu par une assemblée tenue après la fin du mandat | 1.36 |
| B | 54, 57 | syndic élu selon le PV ou sans quorum ; résultat proclamé autre que le calcul | 1.40, 1.41, 4.17, 4.18, 4.20, 4.21 |
| B | 55 | voix données sans en avoir le droit | 4.7, 4.9 |
| B | 56 | plus de trois procurations et plus de 10 % des voix | 4.5, 4.7 |
| B | 57 | seconde séance ou séance d'unanimité tenue trop tôt | 4.13 |
| B | 58 | convocation tardive, point ajouté, point hors de la requête, qui préside | 4.3, 4.4, 4.5, 4.19, 6.2 |
| B | 59 | appel parti avant le vote du budget | 5.25 |
| C | 60, 61, 63 | informer une personne inscrite par une autre, durées de garde, limiter l'usage de ses données | 1.44, 3.4, 3.7, 3.15, 4.23, 4.27, 4.28, 4.29, 4.30, 4.31, 4.33, 4.34, 4.35, 4.38, 6.41, 6.42, 6.46 |
| C | 62 | départ d'une ACP avec ses données | 6.40 |
| C | 64 | rappel de la copie au syndic sortant | 6.37 |
| B | 65 | syndic élu aussi au conseil ou comme commissaire | 1.6 |
| B | 66 | frais d'un procès : un seul cotitulaire y est partie ; base de travail, tout le lot | 5.31, 6.45 |
| B | 67 | frais d'un procès : demande en retour | 5.26 |

Sans ligne ici, à lire dans le modèle : 2, 9, 12, 13, 17, 22, 26 et 29 en B ; 11 et 18 en C.

### Questions de comptes

Numéros du [modèle](../../domaine/modele-de-domaine.md#14-questions-de-comptes), § 14.

| Groupe | Question | Quoi | Stories |
|---|---|---|---|
| B | 3, 8 | égalité et dettes de la reprise, première clôture | 2.8, 2.9, 5.17 |
| B | 7, 8, TVA sans question | début d'exercice, réserve minimum, TVA | 5.1, 5.16, 5.3 |
| B | 8 | ordre des dettes, renvoi, argent sans lot, avoir | 5.5, 5.7, 5.8, 5.13, 5.14, 5.21, 5.23 |
| B | 4, 8, 9 | écart de clôture, écart des travaux | 5.9, 5.15 |
| B | 2, 8, 10 | partage de la vente, appel passé, erreur après la confirmation | 6.11, 6.12, 6.13, 6.14, 6.17, 6.33, 6.45 |
| B | 11 | acte appris après une clôture, charge à sa vraie date | 6.19, 6.32 |
| B | 11 | clôture avec une vente en attente ; reprise figée après une clôture ou une vente | 6.18, 2.9, 5.17, 6.16 |
| B | 12 | premiers titulaires corrigés, sans toucher au roulement | 6.20, 6.21 |
| B | 9, 13 | note de crédit, avant et après une clôture | 5.20, 5.18, 6.25 |
| B | 14 | quotités mal recopiées, depuis l'exercice ouvert | 6.26 |
| B | 15 | somme due payée sans appel | 5.22 |
| C | 16 | pièce d'un avoir rendu, contrôlée sans l'ouvrir | 3.6, 5.9, 5.14 |
| B | 16 | compte où rendre l'avoir | 5.14 |
| B | 17 | dépense sans décision, sans budget et sans contrat | 5.4, 5.24 |
| B | 18 | remboursement plus grand que l'avoir | 5.14 |
| B | 19 | centimes restants d'une répartition | 5.3 |
| B | 20 | lot divisé alors qu'une vente attendait | 6.38 |

Sans ligne ici, à lire dans le modèle : 5 en B. La lecture des relevés bancaires, sans numéro, est en C.

Le PO a gardé les vingt lectures et les cinq précisions le 2026-12-26 : aucune ne l'attend plus. Leur liste est dans la
[matrice des rôles](../matrice-des-roles.md#lectures-gardées-par-le-po).

## Contrôle

Le gate `conception` refuse une story incomplète, une exigence, un risque ou un point d'API sans story,
un prérequis inconnu, en boucle ou d'un incrément suivant.
Il contrôle aussi l'ordre de travail, les routes créées par une seule story et les montants cités. Il ne voit pas un
résultat attendu absent, ni un montant juste mis au mauvais endroit : cela se relit.
