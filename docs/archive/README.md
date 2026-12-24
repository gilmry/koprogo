# Documents périmés, conservés comme trace

Ce répertoire garde ce qui a été vrai un jour et ne l'est plus. On ne les supprime
pas : ils portent le journal de ce qui a été vérifié, quand, et par qui — c'est la
seule chose qui permette de refaire le chemin.

**Aucun de ces documents ne décrit l'état courant.** La seule vérité courante pour la
0.1.0 est [`docs/WBS_v0_1_0.md`](../WBS_v0_1_0.md), et le suivi vivant est l'issue
[#736](https://github.com/gilmry/koprogo/issues/736).

| Document | Ce qu'il était | Périmé par |
|---|---|---|
| `WBS_v0_1_0_r5.md` | WBS par provenance, 2026-09-02 au 2026-10-20 | `WBS_v0_1_0.md` r6, par capacité |
| `WBS_GO_LIVE_v0.1.0.md` | WBS de mise en ligne, 2026-05-16 au 2026-08-29 | `WBS_v0_1_0.md`, qui a repris ses items ouverts (D1, F3, G1, G2, cascade `AppError`, reliquat `f64`) |
| `WBS_RELEASE_0_1_0.md` | premier WBS de release, 2026-03-30 | `WBS_GO_LIVE_v0.1.0.md` |
| `WBS_BUGFIX_UI_v0.1.0.md` | 16 bugs de la revue humaine du 2026-04-01 | `WBS_GO_LIVE_v0.1.0.md` (correctifs livrés ou vérifiés déjà corrigés) |
| `WBS_CORRECTIONS_v0.1.0.md` | variante du précédent | idem |

Le journal de sessions de `WBS_GO_LIVE_v0.1.0.md` (2026-08-21, 08-26, 08-29) reste la
référence de ce qui a été réellement exécuté et constaté à ces dates.
