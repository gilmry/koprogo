# 2026-12-26 : Scrum Master, le commit de départ et un refus de 4.10

- **Base** : `850341bc`. **Demande** : corriger la remarque 6 de la [validation](../conception/validation.md).

## Fait

- `stories/README.md` : le statut cite `d1452b67`, le dernier commit qui change un document dont les stories découlent. Il citait
  `2cd18f54`. Il dit aussi que le Validateur a relu les stories, et qu'elles restent à accepter par le PO.
- `stories/4-assemblee.md`, 4.10 : « c'est refusé, le registre ne change pas ». La virgule manquait.

Aucune règle, aucun droit, aucune route ne change. Aucune story n'est ajoutée ou retirée.

## Comparé, de `2cd18f54` à `850341bc`

| Document | Ce qui change | Les stories |
|---|---|---|
| Modèle, PRD | un seul refus quand la demande écrite et sa confirmation manquent | 5.14 le dit depuis `61b1a853` |
| Contrat | un exemple de refus neuf, des personnes, des pièces et des textes d'exemple corrigés | l'exemple neuf est cité en 5.14 ; aucun des autres textes changés n'est recopié |
| Matrice | l'en-tête et les comptes, pas les tables | rien à changer |
| Architecture, ADR | ce que l'accord du PO couvre, le gate `maquette` obligatoire | rien à changer |
| Sécurité | les comptes, et la table des stories par exigence | 28 lignes sur 28 égales aux stories, par script |
| Parcours | rien | rien |
| Écrans (`850341bc`) | sept textes | aucune story ne les cite |

## Trouvé en route

- La phrase du lien demandé a deux textes. Modèle, PRD et story 1.4 : « Si ce courriel peut servir, un lien part. » Contrat : « Si ce
  courriel est inscrit, un lien vient d'y être envoyé. » La story suit le PRD. À l'Architecte, qui tient le contrat, avec le
  Product Manager.
- Le refus de 4.10 est une phrase de la story. Le contrat n'a pas ce texte : seule la ponctuation est corrigée.

## Vérifié

- Par script, hors du dépôt : 107 citations d'exemples, toutes au contrat, avec le code écrit à côté ; 49 phrases citées, dont 28 au
  contrat mot pour mot. Les 21 autres sont lues une à une : des textes du modèle ou du PRD, des noms, des libellés propres à la story. Seul écart :
  la phrase du lien demandé.
- Aucun autre « refusé » sans ponctuation dans les stories.
- `bash harness/ci.sh` : code 0, les trois gates verts.

## Pas fait

- Les 120 stories n'ont pas été relues une à une : seulement ce que les changements touchent.
- La remarque 4 : à la coordination. Rien n'est poussé.

# 2026-12-26 : Scrum Master, les règles du 26 décembre dans les stories

- **Base** : `41b86be7`. **Demande** : porter dans les stories, en une passe, les règles changées ce jour.

## Fait

- **6.22 retirée** : le PO a supprimé le délai qu'elle prouvait. Son numéro ne resservira pas. Ses preuves encore vraies sont en
  6.10 : constat et clôture d'un titre envoyés ensemble, constat le jour même de l'inscription, heure du serveur. Celles d'un
  exercice clos (6.19) et d'une clôture retenue (6.18) y étaient déjà.
- **6.30 ajoutée** : finir la désignation d'un mandataire, dans les trois cas de B3. Elle est à part de 6.12, déjà pleine.
- **Représentant d'une société** : 0.3, 1.6, 1.13, 1.14, 1.22, 1.26, 3.7. **Titre pour soi** : 1.6, 1.23.
- **Mandataire de lot** : 0.3, 2.5, 3.7, 4.7, 5.6, 6.30.
- **La fiche d'abord, l'ACP ensuite** : 1.6, 1.26, 3.7, 6.23, 6.30, une note en 2.4, des renvois en 6.12 et 6.20.
- **Chercher une personne dans toutes les ACP** : la fonction naît en 1.26. 1.13, 1.14, 1.22 et 3.7 s'en servent et viennent après.
- **Tailles** : 1.13, 1.26, 2.5, 3.7 et 6.23 passent de M à L.
- **Mots du PO** : « gardé par le PO » ou « accepté comme base de travail ». Plus rien n'est « à relire par le PO ».
- `stories/README.md` : commit de départ, 120 stories, 102,5 jours, 123 avec la réserve, ordre de travail, questions 47 à 51.
- `securite.md`, § 5 : citations relevées de nouveau, colonne « À ajouter » à « rien », phrase de date.

## Vérifié

- Par script, hors du dépôt : 120 stories dans l'ordre, aucun « Après » plus tardif, aucun cycle ; 111 citations d'exemples,
  toutes au contrat.
- Les quinze jours qui restent dans les stories sont ceux de la loi.

## Pas fait

- Les 120 stories n'ont pas été relues une à une : seulement ce que les règles touchent.
- La maquette cite encore 6.22 et ne connaît pas 6.30 : au Chercheur UX.
- Les comptes et les dates de `PROJET.md` et de `ROADMAP.md` : à la coordination.
- Les stories changées sont à valider de nouveau. Rien n'est poussé.

# 2026-12-26 : Scrum Master, fiches, sessions et ordre des titulaires dans les stories

- **Base** : `7266a661`. **Demande** : porter dans les stories, en une passe, les règles et l'architecture corrigées depuis `d17ac1ce`.

## Fait

- **Douze stories ajoutées**, 132 en tout, sans renuméroter :
  - 1.29 agir avec un accès toujours ouvert ; 1.30 relire le compte avant d'ouvrir une session ; 1.31 garder une demande de mot de
    passe oublié ; 1.32 relire les titres sous chaque verrou ; 1.33 titre d'une société, sortie de 1.6 ;
  - 3.9 refuser une fiche effacée ; 3.10 effacer pendant qu'un autre geste avance ; 3.11 fiche effacée après une restauration ;
    3.12 attendre avant de répondre à un effacement ; 3.13 ce qui retient un effacement, sortie de 3.7 ;
  - 4.16 PV qui nomme une personne effacée ; 6.31 ordre des titulaires.
- **Tests communs** : 1.29, 1.32 et 3.9 portent le test et la liste des gestes. Une story plus tardive ajoute son seul geste.
- **3.7** : une fiche effacée répond 422, « fiche_effacee », plus jamais 409.
- **Remarque 9 de la validation** : la recherche de 3.13 se rejoue avec un vote en 4.7, avec un appel en 5.6. 1.6 ne demande plus ni
  titre clos, ni courriel retiré en données d'essai.
- **Lien de vente** (6.5), **avoir d'une personne effacée** (5.14), **liste des gestes à refaire** (1.25), **deux limites du mot de
  passe oublié** (1.4) : dans leur story.
- **Tailles** : 1.25 et 6.5 passent de M à L.
- `stories/README.md` : commit de départ, ordre de travail, 113,25 jours, 135,9 avec la réserve, questions à un juriste.
- `securite.md`, § 5 : citations relevées de nouveau, colonne « À ajouter » à « rien », phrase de date.

## Vérifié

- Par script, hors du dépôt : 132 stories dans l'ordre, aucun « Après » plus tardif, aucun cycle ; 121 citations d'exemples, toutes au
  contrat ; les 59 lignes de test ajoutées à `securite.md` depuis `d17ac1ce` ont chacune leur story, retrouvée par mots clés.

## Pas fait

- Les 132 stories n'ont pas été relues une à une : seulement ce que les règles touchent.
- La maquette ne connaît pas les douze stories neuves : au Chercheur UX.
- Les comptes de `PROJET.md`, de `validation.md` et de l'en-tête de `securite.md` disent encore 120 : à leurs auteurs.
- Les stories changées sont à valider de nouveau. Rien n'est poussé.

# 2026-12-26 : Scrum Master, tout constat relit la session de qui agit

- **Base** : `7f47894a`. **Demande** : suivre l'ADR 0069, seizième amendement, et l'architecture, § 4.

## Fait

- **1.29** : la règle dit « tout constat compris ». La note renvoie au premier constat (6.10) et au constat remplacé ou sans suite (6.15).
- **6.10** : un test du premier constat et d'un accès fermé, dans les deux ordres, avec ses deux défauts à remettre. SEC-005 est ajoutée.
- **6.15** : le même test vaut aussi pour « sans suite ».
- **6.14, 6.20, 6.21, 6.24** : un renvoi, sans recopier le test. 6.27 passe par le constat de 6.10 : rien à changer.
- `stories/README.md` : commit de départ `7f47894a`. Les limites du mot de passe oublié, changées depuis, étaient déjà en 1.4.

Aucune story neuve, aucune règle neuve : 132 stories, mêmes tailles, même ordre.

## Pas fait

- `securite.md`, table « De la menace à la story » : 6.10 reste à ajouter à SEC-005. À l'architecte sécurité.

# 2026-12-26 : Scrum Master, liste à relire, clôture d'un titre, assemblée et paiements

- **Base** : `97f1af31`. **Demande** : porter dans les stories les corrections de R8 : ADR 0065, 0069 et 0070, dix-septièmes amendements,
  ADR 0069, dix-huitième, et l'architecture, § 4 et 9 bis.

## Fait

- **Liste à relire** (1.18) : toutes les ACP où la personne a agi, titre clos ou non, sous cet accès seulement.
- **Session relue** : clore un titre (1.24) et retirer une délégation (1.9) entrent dans la liste de 1.29. Un compte de l'ACP joue le sien
  en 2.6, qui vient après. L'ancien syndic est en 6.1, qui présidait en 6.3.
- **Session non relue** : la raison est écrite en 2.5, 2.6 et 4.4.
- **Gestes envoyés ensemble** : point et convocation en 4.4 ; mouvement et vote en 4.6 ; présence ou vote corrigé, PV rédigé de nouveau, et
  PV signé en 4.9, avec un renvoi en 4.7 et 4.14 ; charge payée et annulée en 5.5, avec un renvoi en 5.4 ; deux contre-passations en 5.19.
- **Avoir et effacement** (5.14), avec un renvoi en 3.10. **Lien de vente dont l'auteur est effacé** (6.5).
- **Taille** : 1.18 passe de S à M. Aucune story neuve : 132, soit 113,5 jours, 136,2 avec la réserve.
- `stories/README.md` : commits cités, tailles, jours.

## Vérifié

- Par script, hors du dépôt : les douze lignes de test des quatre amendements ont chacune leur story, avec leurs défauts à remettre ; ordre,
  « Après » et exemples cités.

## Pas fait

- `securite.md`, table « De la menace à la story » : les listes de SEC-005 et de SEC-009 sont à reprendre. À l'architecte sécurité.
- Les stories changées sont à valider de nouveau. Rien n'est poussé.
