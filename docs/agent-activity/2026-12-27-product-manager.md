# 2026-12-27 : Product Manager, le PRD suit le tri en trois groupes

- **Rôle** : product manager (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `4b69c590`

## Fait

- [PRD](../conception/prd.md) : les réserves renvoient au tri. Une phrase, au début, dit comment lire « à confirmer par un juriste » ou « par un
  comptable » dans tout le PRD. Les mentions des FR restent.
- Section 12 : « Questions de droit » et « Questions de comptes », par groupe, avec le numéro du modèle.
- « Encore ouvert » : l'avis d'un juriste ne ferme plus l'incrément 2. Le groupe B attend l'usage réel, le groupe C toute donnée réelle. L'ACP
  pilote reste exigée avant l'incrément 3.

## Décidé par délégation du PO

- La TVA est en B.
- Les points du PRD sans question au modèle suivent le groupe de leur objet, et le disent.

## Relu, sans changement

- Brief : le test de vérité (section 5bis) et l'arrêté royal du plan comptable, avant la 0.2.0, ne contredisent pas le tri.

## Pas fait

- FR-024 et G17, remarque 2 de la validation : le modèle ne dit pas qu'un PV corrigé se rédige et se signe de nouveau. Rien n'est écrit, le point
  est signalé.
- Aucune règle n'a changé, aucune question n'a reçu de réponse. Stories, architecture, sécurité, matrice et ADR 0069 : aux personas suivants.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Seconde passe : le PRD suit le modèle du 27 décembre

- **Autorisé par** : la session principale, sur les décisions du PO du 2026-12-27 (`PROJET.md`). Base : `0d039c9d`

### Fait

- [PRD](../conception/prd.md) : une aide à la conformité, sans garantie, avec six avertissements ; mandat de syndic échu réduit à la remise
  du dossier, et son alerte ; écriture corrective ; correction d'une vente confirmée ; dette choisie par la personne ; bulletin blanc ou nul à
  part ; troisième raison de refuser un effacement ; décision votée en attente de l'acte ; question 52.
- FR reprises : 004, 008, 009, 012, 016, 021 à 024, 032 à 036, 042, 043, 045, 046 et 050. Les tests des quatre classes suivent.
- [Brief](../conception/product-brief.md) : sections 5 et 10. [Matrice](../conception/matrice-des-roles.md) : le syndic échu ne garde que la
  remise. [Validation](../conception/validation.md) : D10 et une partie de D5 sont remplacées, le verdict ne change pas. `PROJET.md` : décisions et état.

- Gate `conception` : il recalcule l'écriture corrective des exemples, dans les tables et dans les phrases. Ses tests lui plantent des montants faux.

### Décidé par délégation du PO

- Un paiement plus grand que la dette choisie : le reste suit l'ordre sans choix. Choisir une dette éteinte ou d'un autre lot est refusé.
- Le refus d'effacement dit laquelle des trois raisons joue, et quoi faire.

### Pas fait

- FR-024 : le modèle, G17, ne dit toujours pas qu'un PV corrigé se rédige et se signe de nouveau. Rien n'est écrit, le point est signalé.
- Contrat, architecture, ADR, sécurité, maquette et stories : aux rôles suivants. Le résultat du gate est dans le compte rendu. Rien n'est poussé.
