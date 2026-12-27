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

# 2026-12-26 : validation complète sur `acbe7fef`

- **Autorisé par** : l'agent qui conduit la phase A, après les réponses du PO

## Fait

- Lu tout le diff depuis `6c0693bb`. Les sept remarques sont fermées. Le délai d'un nouveau syndic n'a plus d'effet.
- Déroulé les règles neuves sur des cas concrets, du modèle aux stories.
- Refait par script la traçabilité, l'ordre et les tailles des stories.
- Construit la maquette v2 et regardé neuf captures.
- Remis treize défauts dans une copie, supprimée depuis : huit refusés, cinq acceptés.
- Lancé `bash harness/ci.sh` sur `acbe7fef` : code 0.
- Remplacé le [rapport](../conception/validation.md), tableau D1 à D14 gardé. Verdict : PASS, 99 sur 100, aucune réfutation, dix
  remarques. Ce n'est pas l'accord du PO.

## Pas fait

- Aucun autre document corrigé. `PROJET.md` et `ROADMAP.md` donnent encore le verdict d'avant.
- Les documents inchangés n'ont pas été relus en entier. La loi n'a pas été relue à la source. `legacy` n'a pas été ouverte.

# 2026-12-26 : relecture ciblée sur `6d267a14`

- **Autorisé par** : l'agent qui conduit la phase A

## Fait

- Lu le diff depuis `acbe7fef`, et les douze stories neuves en entier. Des dix remarques, neuf sont fermées, une revient.
- Déroulé les gestes simultanés du contrat, paire par paire, contre l'ordre des verrous.
- Refait par script la traçabilité, l'ordre, les dépendances et les tailles des 132 stories.
- Construit la maquette v2, joué `navigation.js`, regardé trois captures.
- Remis dix-huit défauts dans une copie, supprimée depuis : quinze refusés, trois acceptés. Quatre autres pour
  `navigation.js` : trois vus, un non.
- Lancé `bash harness/ci.sh` sur `6d267a14` : code 0.
- Remplacé le [rapport](../conception/validation.md), tableau D1 à D14 gardé. Verdict : CONCERNS, 96 sur 100, une réfutation
  (R8), six remarques. Ce n'est pas l'accord du PO.

## Erreur corrigée

- Le PASS sur `acbe7fef` était trop favorable : il n'avait pas vu des cas de gestes simultanés, corrigés depuis.

## Pas fait

- Aucun autre document corrigé. Le détail de R8 est remis à l'agent qui conduit la phase A.
- Les documents inchangés n'ont pas été relus en entier. La loi n'a pas été relue à la source. `legacy` n'a pas été ouverte.

# 2026-12-26 : relecture ciblée sur `fd08707e`

- **Autorisé par** : l'agent qui conduit la phase A

## Fait

- Lu le diff depuis `6d267a14`. R8 est fermée. Les six remarques sont fermées.
- Repris une à une les raisons de la table des routes. Aucune fausse trouvée.
- Déroulé la clôture d'un titre, l'avoir remboursé et la signature du PV avec les gestes qu'ils croisent.
- Refait par script la traçabilité, l'ordre, les dépendances et les tailles des 132 stories.
- Remis dix-sept défauts dans une copie, supprimée depuis : douze refusés, cinq acceptés.
- Lancé `bash harness/ci.sh` sur `fd08707e` : code 0.
- Remplacé le [rapport](../conception/validation.md), tableau D1 à D14 gardé. Verdict : PASS, 98 sur 100, aucune réfutation,
  trois remarques. Ce n'est pas l'accord du PO.

## Pas fait

- Aucun autre document corrigé. `PROJET.md` et `ROADMAP.md` donnent encore le verdict d'avant.
- Les documents inchangés n'ont pas été relus en entier. La loi n'a pas été relue à la source. `legacy` n'a pas été ouverte.
