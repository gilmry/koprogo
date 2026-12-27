# 2026-12-27 : Architecte, l'architecture et les ADR suivent le tri en trois groupes

- **Rôle** : architecte (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `b61a164f`

## Fait

- [Architecture](../conception/architecture.md) : le statut, les réserves, le retrait d'une pièce, la garde des traces et le § 15 donnent le
  groupe et le numéro de question. L'avis d'un juriste ne ferme plus l'incrément 2, celui d'un comptable n'ouvre plus l'incrément 3.
- ADR 0064, 0065, 0066, 0068, 0069, 0070 et 0071 : l'en-tête renvoie au tri. Dans 0065, 0069 et 0070, chaque « à confirmer par un juriste »
  ou « par un comptable » devient un groupe et un numéro.
- **Ces ADR gardent leur décision.** Seule la mention de l'avis attendu change, y compris à deux endroits du texte d'origine, du 2026-12-24 : la
  limite sur les noms d'un PV numérisé (0069) et le titre de la partie TVA (0070).

## Décidé par délégation du PO

- § 15 : une question à cheval sur deux groupes a une ligne dans chacun, pour l'avoir (comptes 16) et pour la pièce effacée (droit 41).
- La lecture des appels d'un lot n'a pas de question au modèle. Elle est en C, comme les autres lectures de données de personnes.

## Pas fait

- Aucune règle, aucun droit, aucun choix technique n'a changé. Aucune question n'a reçu de réponse.
- `securite.md` : à l'architecte sécurité. Contrat, matrice et modèle : pas touchés. `validation.md` est un historique, laissé.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.
