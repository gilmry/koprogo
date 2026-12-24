# ADR 0070 : une petite comptabilité en centimes, remplaçable

- **Status**: Accepted, signé par @gilmry le 2026-12-24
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
