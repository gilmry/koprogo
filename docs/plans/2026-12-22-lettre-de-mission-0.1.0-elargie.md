# Lettre de mission — KoproGo 0.1.0 élargie

*Écrite le 2026-12-22 pour l'agent qui reprend. Mandant et superviseur :
@gilmry, PO. L'état courant est dans [`RELEASE.md`](../../RELEASE.md) : si les
deux divergent, le registre a raison.*

## La mission

Conduire la 0.1.0 élargie jusqu'au tag, vague par vague, en commençant par le
filet de contrôles. Le but : pouvoir accueillir une première copropriété réelle.

**Dans le tag** : toutes les issues ouvertes sauf 16, le rétrofit Foyer et les
constats des personas. **Après le tag** : ces 16 issues de longue portée,
C14.1 à C14.4. Il n'y a plus de 0.1.1.

## Où on en est

| Étape | État |
|---|---|
| Intégration de #1152, #1162 et Foyer `826bfda` sur `feature/dev` | fait |
| Diagnostic du rétrofit ([ADR 0061](../adr/0061-diagnostic-retrofit-foyer.md)) | fait, ADR encore « Proposed » |
| Revue par six équipes de personas | faite, 88 constats |
| Cadrage BMAD, onze arbitrages | **signé** le 2026-12-22 |
| [34 stories de la vague 1](../maury/release-0.1.0/stories-vague-1.md) | écrites, **non signées** |
| Relecture indépendante du cadrage | à faire |
| Gantt sur le nouveau périmètre | à faire |
| Code de la 0.1.0 élargie | rien n'est commencé |

Dernier code vérifié : `ebe1a962`. Verts : fmt, clippy, tests unitaires et
gardes, `e2e_auth`, `e2e_two_factor`, `e2e_mcp_sse`, svelte-check, Vitest,
build, banc mobile, export OpenAPI. **Pas joués** : les autres suites
d'intégration, le BDD, la campagne Playwright complète. Depuis, seuls des
documents et `scripts/backlog-structure.py` ont changé.

## À lire, dans cet ordre

1. `CLAUDE.md`, puis `.claude/rules/CRITICAL.md`.
2. `RELEASE.md`, section « Position courante ».
3. [Le brief](../maury/release-0.1.0/brief.md) : périmètre et décisions.
4. [Les stories de la vague 1](../maury/release-0.1.0/stories-vague-1.md).
5. Au besoin : [PRD](../maury/release-0.1.0/prd.md),
   [architecture](../maury/release-0.1.0/architecture.md),
   [backlog](../BACKLOG_STRUCTURE_v0_1_0.md).

## Les prochaines étapes

1. **Obtenir la signature** des 34 stories. #1093, #880 et #432 portaient déjà
   les huit éléments dans leur issue.
2. **Faire relire le cadrage** par un agent qui ne l'a pas écrit. Lui donner les
   fichiers, pas cette conclusion : il doit pouvoir dire non.
3. **Refaire le pilotage.** `scripts/gantt-passes.py` ne connaît pas les
   nouvelles capacités. À faire :
   - `RANGS` : suivre la section « Ordre » du backlog ; toute la vague 1 en
     barrière, C7.4 comprise ;
   - `DEPS` : #1056 (lot 1), puis lot 2, lot 3, lot 4, lot 5, dans cet ordre ;
   - `DOMAINES_EPOPEE` : ajouter T7, T8, T9 ;
   - corriger le texte qui ne nomme que C7.3 comme barrière ;
   - remettre la signature du Gantt à « non signé » : elle date de l'ancien
     périmètre. Les constats sans issue n'y figurent pas, le dire.
4. **Fabriquer le bloc A** : d'abord EXP-14, les mises à jour de sécurité
   (#1165 puis #1166), avec la suite complète jouée localement si la CI est
   toujours coupée.
5. **Puis RET-01**, `harness/ci.sh` et `AGENTS.md`. Le contrôle est
   `bash .foyer/pilote/gates/ci-complet.sh .`. Un modèle existe dans
   `.foyer/kit-actix/harness/`.
6. **#1093** est petite et indépendante. Dans le `Makefile`, `openapi-export` et
   `openapi-export-conteneur` redirigent vers le fichier suivi avec
   `2>/dev/null` : écrire dans un fichier temporaire, montrer l'erreur, ne
   remplacer qu'en cas de succès. Rien n'est commencé.

## Ce que le PO doit faire lui-même

- Signer les stories.
- Réactiver GitHub Actions, puis relancer `vps-feature-dev.yml` sur la tête de
  `feature/dev` : les anciens push ne sont pas rejoués.
- Demander les avis qualifiés : base légale et entité signataire (A10). Le quorum
  (A11) est tranché depuis le 2026-12-23.
- Nommer une ACP pilote (A3).

## À lui soumettre, sans agir avant son accord

- Fermer les 29 issues marquées « à fermer ? » : lui présenter la liste avec le
  commit et le test qui prouvent chacune.
- Supprimer des branches : liste d'abord. Rien n'a été supprimé.
- Porter les constats réservés en avis de sécurité privés GitHub.
- Recopier les stories dans les issues avant tout fan-out, qui ne lit que leur
  corps.
- Ouvrir la PR de promotion vers `main`.
- Fermer #1161.

## Règles qui ont compté

- **Le dépôt est public.** Un constat réservé n'y porte qu'un numéro. Le rapport
  complet, `koprogo-0.1.0-constats-reserves.md`, a été remis au PO et n'est
  nulle part ailleurs : **le lui demander** avant la vague 2.
- Pas de story codée sans signature, pas de code sans test rouge.
- Jamais de push forcé, de `--no-verify`, ni de push sur `main`. L'intégration
  se fait sur `feature/dev`.
- Pas de PR, de fermeture ni de commentaire GitHub sans demande du PO.
- Un vert ne se déclare que mesuré, avec son commit.
- Aucune donnée réelle de copropriété avant la fin de la vague 4 (A12).

## Pièges rencontrés

- `gh issue` et `gh pr` peuvent être refusés dans un conteneur distant :
  utiliser `gh api`. `backlog-pret.py` lancé seul et `backlog-structure.py
  --appliquer` passent encore par les premiers.
- Régénérer le backlog **vers un fichier temporaire**, puis copier : une
  redirection directe viderait le fichier avant que le script y relise la
  signature.

  ```bash
  python3 scripts/backlog-structure.py > /tmp/b.md && cp /tmp/b.md docs/BACKLOG_STRUCTURE_v0_1_0.md
  python3 scripts/backlog-structure.py --verifier
  ```

- Chromium est déjà installé en conteneur distant ; le banc mobile échoue si
  Playwright cherche une autre version que celle-là.
- Un push sans run ne veut pas dire que le commit est en cause : la CI est
  coupée.

## Le deck de roadmap

Le PO veut qu'il soit **mis à jour à chaque étape conclue** :
<https://claude.ai/artifact/GXVfiTYL8Q9BQVecrQzLMm>. Il est privé. Diapositives
à tenir : `cover`, `chemin`, `decisions`, `journal`, et `charge` si les chiffres
bougent. Relire la version en ligne avant d'écrire : le PO peut l'avoir changée.

## Fini quand

Les invariants 1 à 5 du brief ont chacun un test qui rougit si on les viole,
`harness/ci.sh` est vert sur le commit du tag, une restauration complète a été
chronométrée, et une personne invitée se connecte, vote et règle un appel de
fonds sans aide.
