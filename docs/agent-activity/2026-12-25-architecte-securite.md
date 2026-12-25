# 2026-12-25 : revue de sécurité de la passe commune

- **Rôle** : architecte sécurité (Foyer)
- **Autorisé par** : la session de coordination, par délégation du PO. Rien n'est validé par le PO. Base : `10d1ec32`

## Relu

- Le contrat, le modèle, le PRD, la matrice, la sécurité et les ADR 0065 et 0068, depuis `346b8721`.
- Chaque champ qui porte un nom : à poster, lecteurs d'une pièce, déposant, bulletins, exclus, plafonnés, preuve rompue, mandataire.
  Deux précisions écrites : le résultat d'un vote se lit comme les présences avant le PV transmis ; un copropriétaire ne lit d'un avoir
  rendu à un autre ni la pièce, ni le compte dit.
- Les quatorze routes sensibles : chacune porte le refus `code_recent_requis`.
- Les refus nouveaux : une personne inconnue et une personne jamais inscrite sur un lot reçoivent le même ; à l'activation, le lien est
  vérifié avant le mot de passe.

## Décidé par délégation du PO, à relire par le PO

- **Pièce d'un remboursement** : une nature « remboursement », quel que soit le compte dit. Toujours privée, fermée au conseil, au
  commissaire et au comptable externe. Un remboursement ne cite que cette nature, aucun autre acte ne la cite (C19, T9).
- **La personne remboursée lit la pièce de son propre remboursement**, une fois l'avoir rendu : une précision de lecture. Les lectures à
  relire restent vingt.
- **Tout avoir rendu est annoncé** à la personne : `avoir_rendu` remplace `remboursement_autre_compte`.
- **Compléter un dossier de vente** n'est pas un geste sensible : rien ne sort de KoproGo, aucun argent ni aucun lot ne bouge. Un lien
  déjà créé ne change pas. Les gestes sensibles restent quatorze.

## Fait

- Modèle, PRD, matrice, contrat, architecture, [sécurité](../conception/securite.md) § 5 et 6,
  [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md) et [ADR 0068](../adr/0068-contrat-d-api-materialise.md), douzièmes
  amendements. Toujours 80 points d'API, aucun numéro d'exigence neuf.
- Gate `conception` : un contrôle des pièces de remboursement, avec dix défauts plantés, et quatre exemples exigés de plus.

## Pas fait

- Les stories : au Scrum Master. Les écrans : au Chercheur UX. Ni juriste, ni comptable. Rien n'est poussé.
- Aucune parade n'est prouvée : il n'y a pas de code.

## Vérifié

- `bash harness/ci.sh`, code 0, avant le commit : `secrets` et `conception` verts, 254 tests. `maquette` rouge, pas encore
  obligatoire : 52 trous et 2 écarts, dont deux refus et l'annonce `avoir_rendu`, nouveaux pour les écrans.
