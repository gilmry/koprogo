# 2026-12-25 : le PRD suit les règles apprises des écrans

- **Rôle** : product manager (Foyer), passe 20
- **Autorisé par** : la mission du coordinateur, par délégation du PO. Rien n'est validé par le PO. Base : `f136d21f`

## Fait

- [PRD](../conception/prd.md) : FR-002, 003, 004, 008, 010, 011, 013, 015, 016, 021 à 023, 025, 027, 034, 035, 040 à 043,
  045 et 046. Les quatre classes de tests suivent là où la règle change. FR-046 renvoie aux textes d'annonces du modèle.
- Section 3 : la saisie d'un grand nombre de lots attend la 0.2.0. Section 8 : les mots de l'écran. Section 12 : les
  questions 42 à 46 et les compléments 4 et 16 du juriste, 15 et 16 du comptable.
- [Matrice](../conception/matrice-des-roles.md) : vingt lectures à relire par le PO, au lieu de dix-sept, et quatre
  précisions à part, sans numéro.
- L'effacement devient un geste sensible : quatorze routes au lieu de treize.

## Touché au strict nécessaire, pour le gate

- Contrat : description et refus « code récent » de `POST /moi/effacement`. 80 routes, aucune neuve.
- `verifier.py` : trois lectures et un geste. `test_verifier.py` : le compte des routes.
- securite.md : une ligne dans la table des gestes sensibles. Architecture et stories/README : le compte des lectures.

## Précisé par le PM, à relire

- Le texte du lien de notaire qui ne s'ouvre pas : le même pour un lien expiré, retiré ou inconnu.
- Aucun des trois choix pour les lignes vides n'est coché d'avance.
- Avant de confirmer un mandat voté pour plus de trois ans, l'écran dit la durée votée, la durée inscrite et l'article.
- « Clore l'année » reste, « clôt » disparaît.
- Un filtre sur une nature fermée au lecteur répond comme s'il n'y avait aucune pièce.

## Contrôles

- `bash harness/ci.sh`.

## Pas fait

- Les autres champs et refus du contrat, l'architecture, les ADR et le reste de la sécurité : à l'Architecte. ADR 0065,
  ADR 0068 et securite.md disent encore treize gestes ou dix-sept lectures.
- Les stories, dont 2.1 et 3.3 : au Scrum Master.
- Ni juriste, ni comptable.
