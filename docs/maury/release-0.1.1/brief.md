---
feature: release-0.1.1-retrofit-foyer
phase: Product Brief (BMAD, étape 1 sur 5 — Analyste)
status: DRAFT, en attente du découpage par le PO
date: "2026-12-22"
authors: [Claude (drafting)]
related_issues: [1046, 1088, 1140, 1142, 1149, 1155]
related_adr: [0049, 0061]
parent_maury: .foyer/pilote/journeys/planification-release.md, phase A
---

# Product Brief — KoproGo 0.1.1

Les points non confirmés par le PO sont marqués `[hypothèse à valider]`.

## 1. Vision

Quand un gate est vert sur KoproGo, il l'est pour tout le monde, au même
endroit et avec la même commande.

## 2. Stakeholders

PO et relecteur : @gilmry. Utilisateurs directs : les agents et le
développeur. Bénéficiaires indirects : syndics et copropriétaires, dont les
données dépendent de ces contrôles.

## 3. Drivers

- Les gates de `feature/dev` et de `main` divergent : un défaut fusionné en
  novembre est resté invisible trois semaines ([ADR 0061](../../adr/0061-diagnostic-retrofit-foyer.md)).
- Foyer a posé en décembre des contrôles de sécurité que KoproGo n'a pas.
- Les lots 2 à 5 (#1046) toucheront le schéma et l'accès aux données. Mieux
  vaut un filet complet avant.

## 4. Problème

On ne peut pas dire, pour un commit donné, si tous les contrôles bloquants
sont passés : leur liste dépend de la branche et de l'outil qui les lance.

## 5. Proposition de valeur

Une entrée unique, `bash harness/ci.sh`, jouée à l'identique en local, sur
`feature/dev` et avant promotion.

## 5bis. Marché et besoin

Sans objet : release technique, sans nouvelle fonction vendue.

## 6. Personas

- **PO** : juge une promotion sur preuve, sans relire le diff.
- **Agent de développement** : sait quoi lancer sans lire trois fichiers.
- **Mainteneur sécurité** : relie chaque exigence `SEC-xxx` à un test.

## 7. Capacités requises

| # | Capacité | Preuve attendue | Taille |
|---|---|---|---|
| C1 | Entrée unique `harness/ci.sh` et `AGENTS.md`, sous les noms de gates Foyer | `ci-complet.sh` 🟢 | M |
| C2 | Même liste de gates en local, sur `feature/dev` et sur `main` ; un rouge prévient (#1142, #1149) | une garde compare les listes | M |
| C3 | Plancher : secrets triés, SBOM, réversibilité des nouvelles migrations exécutée | `run-plancher.sh` 🟢 | L |
| C4 | Modèle de menaces et `trace-sec`, à commencer par auth, MCP et cloisonnement | `trace-sec` 🟢 | L |
| C5 | Filet du transfert d'ACP (#1068) | `acp_transfer.feature` joué, rouge attendu et daté | M |
| C6 | Scénarios filmés de nouveau bloquants (#1088) | plus de `continue-on-error` | S |
| C7 | SAST et fuzz du contrat, d'abord en rapport | rapports triés en gate review | L |

Tailles de l'abaque Foyer (S 0,5 j, M 0,75 j, L 1 j de supervision) : soit
5 jours environ `[hypothèse à valider]`, à resserrer à l'étape stories.

## 8. Glossaire

- **Gate** : commande dont le code de sortie bloque ou non.
- **Plancher** : gates qui protègent ce qu'on ne récupère pas (secret, donnée).
- **Rétrofit** : amener un projet existant au moule Foyer sans l'arrêter.

## 9. Bounded contexts

Aucun changement : copropriété, comptabilité, économie circulaire, plateforme.

## 10. Invariants

- Aucun test n'est affaibli pour passer au vert.
- Aucun changement de comportement externe, hors correctif tracé.
- Un gate absent se dit « non joué », jamais « vert ».

## 10bis. Flux multi-acteurs

| Capacité | Initiateur | Validateur | Consommateur |
|---|---|---|---|
| Promotion vers `main` | agent (preuve) | PO | déploiement |

## 11. MVP

C1, C2, C3, C5 et C6.

## 12. Post-MVP

C4 au-delà des trois périmètres cités, C7 bloquant, client API généré, pureté
de `application/`, erreurs typées, goldens visuels.

## 13. Dimensionnement

Aucune entité ni route nouvelle. Micro.

## 14. Contraintes

Aucune migration de données. Production et tags restent des gestes du PO.
Le gel des montées de version (#1164) est respecté.

## 15. Risques

| Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|
| CI trop longue, donc contournée | haute | fort | gates parallèles ; les longs en CI seulement, déclarés comme tels |
| Copier le kit au lieu de l'adapter | moyenne | moyen | chaque reprise : adopter, adapter ou refuser, avec sa raison |
| Le harnais retarde les lots ACP | moyenne | fort | MVP borné ; C5 sert directement le lot 2 |

## 16. Principes

Hexagonale, DDD, TDD et BDD en quatre classes : inchangés.

## 17. Métriques de succès

- `ci-complet.sh` et `harness/ci.sh` rendent 0 sur le commit du tag.
- Écart entre les gates de `feature/dev` et ceux de `main` : zéro.
- Le diagnostic rejoué ne montre aucune dimension dégradée.

## 18. Budget

Voir §7. Coût modèle non estimé : aucune télémétrie relevée pour ce périmètre.

## Décision attendue du PO : le découpage

La 0.1.0 n'a pas de tag, et 141 issues portent `release:0.1.0`. L'ADR 0049 la
veut intégrale, et #1046 exige trois critères ACP qui ne sont pas codés.

| Option | 0.1.0 | 0.1.1 | Conséquence |
|---|---|---|---|
| **A (recommandée)** | l'état promu sur `main` | le rétrofit seul | Les lots ACP passent en 0.2.0 avec leurs trois critères. Remplace l'ADR 0049 et la condition de maturité de #1046 |
| B | l'état promu sur `main` | le rétrofit et les lots ACP 2 à 4 | Une seule grosse release, avec des migrations structurelles |
| C | inchangée, intégrale | le rétrofit, après la 0.1.0 | Rien à réviser, mais le harnais arrive après le métier |

A suit la règle du parcours, « le harnais précède le métier », et garde la
0.1.1 petite.

## Suite

Après la décision : PRD, architecture, stories puis validation « Agent IA
Ready ». Aucun code de la 0.1.1 avant la signature des stories.
