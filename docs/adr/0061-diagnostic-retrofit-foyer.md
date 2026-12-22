# ADR 0061 : état initial du rétrofit de KoproGo sur Foyer `826bfda`

- **Status**: Proposed (diagnostic de phase 0 ; à relire par @gilmry)
- **Date**: 2026-12-22
- **Track**: Software / Method
- **Authors**: @gilmry (demande) + Claude (mesure et rédaction)
- **Related**: #1161, #1155, #1046, ADR 0049, [brief de la 0.1.0 élargie](../maury/release-0.1.0/brief.md)

## Contexte

Le PO demande de rétrofiter KoproGo sur la dernière version de Foyer. Le
sous-module passe de `f6fe69c` à `826bfda` (259 commits). La phase 0 du
parcours `retrofit` mesure l'écart sans rien extraire. **Snapshot** : commit
`ebe1a962` de `feature/dev`. La phase 4 refera ces mesures pour prouver la
convergence.

KoproGo n'est dérivé d'aucun kit : l'en-tête « Kit d'origine » du registre
vaut `aucun`. Le moule comparable est `kit-actix` (Rust hexagonal, sqlx,
Astro et Svelte).

## Mesures

| Dimension | Statut | Mesure |
|---|---|---|
| 1. Architecture | 🟡 | `domain/` n'importe ni `sqlx`, ni `actix`, ni `reqwest`, ni `tokio`. `application/` dépend en revanche de `crate::infrastructure` ou d'`actix_web` dans 10 fichiers (audit, TOTP, stockage, `error.rs`), tests compris |
| 2. Contrat API | 🟡 | 217 opérations, spec identique au code. Sur 217 réponses 2xx, 82 ont un schéma et **1** un exemple. Les types sont générés, pas le client |
| 3. Frontend D1 (découplage) | 🟡 | 27 lignes appellent `fetch(` hors de `lib/api`, dans 14 fichiers ; 166 appels `api.get/post/…` avec URL écrite à la main dans des composants Svelte |
| 4. Frontend D2 (rendu) | 🟢 | Astro et îlots Svelte : 247 composants, 106 pages. Pas de goldens visuels |
| 5. Persistance | 🟡 | sqlx, SQL surtout dans les repositories ; 3 fichiers font exception, dont `api_key_handlers.rs`. **93** migrations montantes sans `.down.sql` |
| 6. Tests | 🟢 | 2 272 tests unitaires, 66 suites `e2e_*.rs`, BDD, 139 fichiers Playwright. Réserve : les scénarios « Documentation Vivante » sont en `continue-on-error`, et 3 sur 13 y sont rouges (#1088) |
| 7. Secrets | 🟡 | gitleaks 8.28.0 sur l'arbre : 11 signalements dans la doc, trois workflows et `docker-compose.yml`, **non triés**. L'historique n'a pas été analysé |

Hors grille, `Result<_, String>` reste la forme dominante : environ 2 360
lignes dans `application/`.

## Écart de harnais

`pilote/gates/ci-complet.sh` est 🔴 : KoproGo n'a ni `harness/ci.sh`, ni
`AGENTS.md`. Les gates existent, mais répartis entre `Makefile`, `ci.yml` et
`vps-feature-dev.yml`, avec des listes différentes.

| Gate Foyer | KoproGo |
|---|---|
| `verify`, `contrat`, `unit`, `integration`, `bdd`, `e2e` | présents, sous d'autres noms |
| `plancher` | partiel : pas de SBOM ; migrations non réversibles |
| `trace-sec`, modèle de menaces | absents |
| `sast`, `dast`, fuzz, mutation | absents du dépôt sous une forme bloquante (CodeQL tourne à part) |
| `visuel` | absent |
| `promotion` | absent |

**Illustration.** Depuis l'allègement de la CI de `feature/dev`, les suites
d'intégration n'y tournent plus. Un défaut du second facteur, présent depuis
le 2026-11-14, n'a été vu que le 2026-12-09, par une CI complète lancée à la
main sur une autre branche. `svelte-check`, non épinglé, aurait fait échouer
le barrage au push suivant sans qu'une ligne du projet ait changé.

## Séquencement proposé

Le harnais précède le métier. Ordre : entrée unique et `AGENTS.md`, puis
plancher, puis caractérisation du transfert d'ACP, puis menaces et `trace-sec`,
puis client généré par périmètre, et enfin pureté de `application/`.
L'ordre des périmètres reste à trancher par le PO.

## Conséquences

- La porte active reste `release` : le registre Foyer n'admet qu'une porte de
  construction à la fois. Le rétrofit entre dans la 0.1.0 élargie
  (décision du PO, 2026-12-22), sans ouvrir une seconde porte.
- Le diagnostic ne corrige rien. Les défauts relevés deviennent des stories.
