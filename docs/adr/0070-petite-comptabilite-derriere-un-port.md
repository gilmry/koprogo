# ADR 0070 : une petite comptabilité en centimes, remplaçable

- **Status**: Accepted, signé par @gilmry le 2026-12-24. Amendé le même jour, voir en fin de page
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

### TVA (proposé, à confirmer par un comptable)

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

Le texte signé reste tel quel au-dessus. Les règles vont maintenant de C1 à C20.

**Décidé par le PO, à confirmer par un comptable**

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

Décidé **par délégation du PO**, à confirmer par un comptable avant l'incrément 3.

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
est au comptable.
