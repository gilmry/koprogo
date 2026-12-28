# 2026-12-28 : Architecte

## Fin d'un titre de syndic à deux, charges d'un procès

- **Autorisé par** : la session principale. Base : `c38f50df`. Choix décidés par délégation du PO.
- **Contrat** : tout titre de syndic qui finit avant son terme se prépare puis se confirme ; un litige cite ses charges ; le lien est caché à la partie adverse et au
  comptable externe ; une pièce privée a un seul texte ; décès et dissolution n'attendent aucune remise
  ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-quatrième-amendement-du-2026-12-28),
  [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#vingt-et-unième-amendement-du-2026-12-28)). Toujours 80 points d'API, aucun droit de plus.
- **Gate** : deux contrôles neufs, `liens_et_pieces_mal_caches` et `fins_de_mandat_mal_dites`, écrits rouges d'abord ; `litiges_mal_dits`, `dossiers_mal_montres` et le
  calcul des parts suivent la règle neuve. Éprouvés par des défauts remis.
- **Question au PO** : la seconde administratrice doit-elle ouvrir la pièce qu'elle confirme ? Aujourd'hui, elle n'en lit que la sorte, sauf le PV signé.
- **Pas fait** : modèle, PRD, `securite.md`, stories et maquette. Rien n'est poussé.
