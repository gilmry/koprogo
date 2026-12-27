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
