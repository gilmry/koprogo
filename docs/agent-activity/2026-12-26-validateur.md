# 2026-12-26 : validation croisée complète

- **Rôle** : Validateur (Foyer, phase A)
- **Autorisé par** : l'agent qui conduit la phase A. Base : `9fe26224`

## Fait

- Relu le modèle, le brief, le PRD, la matrice, l'architecture, la sécurité, les ADR 0062 à 0071, les 120 stories, les
  parcours, les descriptions du contrat et les textes d'écran de la maquette.
- Compté par script : routes, exigences, ordre des stories, exemples cités.
- Lancé `bash harness/ci.sh` sur `9fe26224` : code 0.
- Remplacé le [rapport de validation](../conception/validation.md), tableau D1 à D14 gardé. Verdict : PASS, 98 sur 100,
  aucune réfutation, six remarques. Ce n'est pas l'accord du PO.

## Trouvé en route

- `PROJET.md` et `ROADMAP.md` sont en retard sur la maquette et sur ce verdict.
- L'en-tête de la matrice annonce quatre précisions de lectures. Il y en a cinq.

## Pas fait

- Aucun autre document corrigé, `PROJET.md` et `ROADMAP.md` compris.
- Aucun défaut remis dans une copie. La maquette n'a pas été rejouée dans un navigateur.
- La loi n'a pas été relue à la source. `legacy` n'a pas été ouverte.

# 2026-12-26 : validation relancée sur `6c0693bb`

- **Autorisé par** : l'agent qui conduit la phase A, à la demande du PO

## Fait

- Lu tout le diff depuis `9fe26224`. Les six remarques sont fermées. Aucune règle, aucun droit, aucune route n'a changé.
- Comparé ce qui est dit « accepté par le PO » à `PROJET.md` et à l'historique git, section par section pour l'architecture.
- Refait par script la traçabilité, l'ordre des stories, les articles et les règles cités, les phrases imposées.
- Remis dix défauts dans une copie, supprimée depuis : quatre refusés, six acceptés.
- Lancé `bash harness/ci.sh` sur `6c0693bb` : code 0.
- Remplacé le [rapport](../conception/validation.md), tableau D1 à D14 gardé. Verdict : PASS, 97 sur 100, aucune réfutation, sept
  remarques. Ce n'est pas l'accord du PO.

## Erreur corrigée

- Le rapport d'avant disait que l'architecture citait toutes les exigences. Neuf FR sur 39 n'y sont pas citées.

## Pas fait

- Aucun autre document corrigé. `PROJET.md` et `ROADMAP.md` donnent encore le verdict d'avant.
- Les documents inchangés n'ont pas été relus en entier. Ni navigateur, ni loi relue à la source.
