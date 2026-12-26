# 2026-12-25 : le contrat relu d'après les écrans

- **Rôle** : architecte (Foyer)
- **Autorisé par** : la session principale, par délégation du PO. Rien n'est validé par le PO. Base : `346b8721`

## Fait

- [Contrat](../../openapi/koprogo.openapi.json), toujours 80 points d'API :
  - chaque refus du domaine porte sa raison et son champ (`65fa061a`) ; titres, fiches, lots et actes disent leur état (`4ca994d9`) ;
  - une assemblée se lit en entier, avec des noms ; la liste des assemblées est courte (`71e70b89`) ;
  - une somme due sans appel se paie, un paiement annulé est relié à son annulation, un avoir se rend sur un autre compte sur
    demande écrite et confirmée (`1a06b28c`) ;
  - preuve, annonces, pièces, passation et vente disent leur état (`b30f5cea`).
- **E1** : la preuve rompue rend le rang, le type et le jour, et le nom si le titre ouvre l'acte. **E2** : la remise refusée nomme chaque
  élément qui manque.
- **Pièce d'un remboursement vers un autre compte** : ni le conseil, ni le commissaire ne l'ouvrent. Modèle, FR-034, FR-035, matrice
  et contrat dans le même commit (`1a06b28c`).
- **Élément à compléter** (C7, FR-043) : sans lien de notaire, le syndic dit le jour où le dossier est donné. Règle neuve, décidée
  par délégation du PO.
- [Architecture](../conception/architecture.md), [sécurité](../conception/securite.md),
  [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md) et [ADR 0068](../adr/0068-contrat-d-api-materialise.md) : vingt
  lectures à relire, quatorze gestes sensibles (`b7e03cf2`).
- Gate `conception` : noms, champs fermés, états d'assemblée, comptes, dossiers, et les nombres écrits de lectures et de gestes. Chaque
  contrôle a son défaut planté.
- Gate `maquette`, dans `harness/ci.sh`. **Il est rouge et pas encore obligatoire** : il s'affiche à chaque passage, et la dernière
  ligne le dit. Le Chercheur UX met `OBLIGATOIRE = True` dans `harness/maquette/gate.py` avec ses écrans. Devenu vert sans cela, le
  gate bloque.

## Refusé, et pourquoi

| Point | Raison |
|---|---|
| Un champ pour le total dû (L4-3) | l'écran l'obtient des totaux déjà rendus |
| Annonce lue ou non lue (L5-1) | un suivi de lecture en plus. L'annonce importante est en tête, avec sa date de fin |
| Vote blanc et vote nul à part (L3-19) | comptés comme l'abstention (G10) |
| Une clé dans le corps du vote (L3-1) | l'en-tête `Idempotency-Key` la porte déjà |
| Dire qu'une pièce manque dans un litige (L3-20) | une phrase fixe de l'écran, la même pour tous (C15) |

## Ce qui casse dans la maquette v2, pour le Chercheur UX

Aucun écran n'est touché. Le compte de départ est celui de `4ca994d9`, qui cassait déjà `construire.py`.

- `couverture.py` : 50 refus jamais montrés, contre 42 au départ. Le gate les liste un à un. Deux écarts : la nature d'annonce
  `remboursement_autre_compte` n'est pas dans `attendus.json`, et la trace est périmée. Le premier fait échouer trois des huit tests
  de `test_couverture.py`.
- `construire.py` s'arrête sur le premier de ces exemples uniques, devenus nommés. À choisir par leur nom dans `situations.py` :

| Réponse | Noms |
|---|---|
| GET titres 200 | `liste`, `mandat_ramene_a_trois_ans` |
| GET une ACP 200 | `nadia`, `administratrice` |
| GET personnes 200 | `liste`, `homonymes` |
| GET annonces 200 | `conseil`, `coproprietaire`, `remboursement` |
| GET actes de base 200 | `liste`, `pas_encore_en_effet` |
| GET une assemblée 200 | `close`, `seance_ouverte`, `sans_syndic` |
| POST convocation 201 | `avec_syndic`, `sans_syndic` |
| POST présences 201 | `arrivee`, `correction_d_une_heure` |
| POST propositions 201 | `prochaine_assemblee`, `assemblee_suivante` |
| POST activation 422 | `lien_inutilisable`, `mot_de_passe_trop_court`, `mot_de_passe_trop_connu` |
| PUT accord au courriel 200 | `accepte`, `retire` |
| GET une passation 200 | `ouverte`, `remise`, `remise_en_retard`, `sans_syndic_suivant` |
| GET preuve 200 | `intacte`, `rompue`, `rompue_sans_nom` |

- Deux valeurs ont changé de place : les points d'une assemblée ne sont plus dans la liste, mais dans la lecture d'une assemblée ; le
  rapport de contrôle est dans l'exemple `clos_avec_impaye`, plus dans `en_cours`.
- Une fois ces noms choisis, 130 situations sur 487 sortent du schéma :

| Où | Ce qui change |
|---|---|
| `moi_*` | `second_facteur` obligatoire |
| `annonces_*` | `en_tete` obligatoire ; `a_poster` : personne, nom et lots |
| `lots_*` | `mandataire` : une personne avec son nom |
| `assemblees_*` | plus de points, présences ni votes ; `tenue_par`, `par_moi`, `nombre_de_points` obligatoires |
| `as_*`, `vote_*` | un bulletin porte `personne` et `nom`, plus `coproprietaire` ; `exclus` et `plafonnes` avec le nom |
| `presence_tombee` | `votes_revenus` et `votes_recalcules` obligatoires ; `votes_annules` : des objets |
| `as_*_transmis*` | `a_poster` du PV : personne, nom et lots |
| `comptes_*`, `reprise_zero` | `numero` du lot dans chaque solde et régularisation |
| `pieces_*`, `depot_avocat` | `lisible_par` : des personnes avec leur nom |
| `passation_piece_retiree` | une pièce est un objet, plus un identifiant |
| `preuve_rompue` | `premiere_rupture` est un objet |

- `REFUS_CONNUS` de `commun.js` reconnaît six refus à un texte qui a changé : exercice clos (premiers titulaires, reprise), transfert
  confirmé (reprise), charge en brouillon, exercice encore ouvert, reprise pas inscrite. À remplacer par `raison`.

## Vérifié

- `bash harness/ci.sh`, code 0, sur l'arbre de `b7e03cf2` : `secrets` et `conception` verts, 253 tests ; `maquette` rouge, comme dit.
- La liste des 130 situations vient d'une copie hors du dépôt, où chaque exemple perdu est remplacé par le plus proche. Une fois
  les noms choisis à la main, le nombre peut bouger un peu.

## Pas fait

- Les stories : au Scrum Master. Les écrans : au Chercheur UX.
- Aucun code, donc aucune règle d'accès n'est prouvée. Ni juriste, ni comptable. Rien n'est poussé.
- La section ajoutée au § 5 de la sécurité est à relire par l'architecte sécurité.

# 2026-12-26 : sept défauts trouvés par les écrans

- **Base** : `dd78c410`. **Demande** : les corriger avant la validation complète. Choix décidés par délégation du PO, à relire par le PO.

## Fait

| Défaut | Correction |
|---|---|
| Bruno déposait une pièce et rendait un avoir en mai, après la fin de son mandat | dans l'exemple, c'est Claire, syndic depuis le 1er avril. Aucune date, aucun montant, aucune règle ne change |
| `recu_le` ambigu pour un remboursement | sa description dit : la date du mouvement, reçu ou rendu |
| Le dossier ouvert et la remise refusée ne nommaient pas les mêmes manques | les deux nomment les sinistres et les litiges ; la remise acceptée explique les deux |
| Accès fermé, courriel changé : textes différents de `securite.md` | ceux de `securite.md`, aux dates près |
| Demande écrite et confirmation absentes ensemble | un seul refus, `autre_compte_sans_preuve`, nomme les deux : C19, FR-034, story 5.14, contrat |
| Gate `maquette` encore dit facultatif | ADR 0068, treizième amendement ; architecture, `PROJET.md` et commentaires de `harness/` |

- Trois contrôles de plus dans le gate `conception`, chacun avec son défaut planté : geste hors mandat, remise contredite, texte d'annonce.
- La maquette v2 a une scène de plus, « Il manque deux preuves à la fois ». Claire y retrouve une pièce que Bruno a déposée en mars.

## Prouvé

- Avant correction, le gate était rouge sur six écarts nommés, plus l'exemple exigé absent. Après : 257 tests et tous les contrôles verts.
- `jouer.js`, complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut. `couverture.py` : 917 sur 917.
- `navigation.js` : 451 scènes, 49 vues, 0 défaut.

## Pas fait

- Les films et `site/vitrine/v2-apres-conception` ne bougent pas : ils montrent encore les anciens exemples.
- `champ` ne désigne qu'un champ. Le refus nomme les deux preuves dans son texte, et l'écran n'entoure que la demande écrite.
- Dans la maquette, le parcours 10 se passe sans changement de syndic : Bruno, en mandat jusqu'en 2028, y rend l'avoir en mai.
- Rien n'est poussé.
