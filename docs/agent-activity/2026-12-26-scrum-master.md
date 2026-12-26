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
