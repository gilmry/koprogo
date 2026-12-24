---
feature: release-0.1.0-perimetre-elargi
phase: Architecture (BMAD, étape 3 sur 5 — Architecte, Architecte sécurité, DPO)
status: SIGNÉ par @gilmry (PO) le 2026-12-22
date: "2026-12-22"
authors: [Claude (drafting)]
---

# Architecture — impacts de la 0.1.0 élargie

Archétype : full-stack, stateful. L'architecture existante est conservée ; ce
document ne décrit que ce qui change.

## Exigence → couches

| FR | Domaine | Application | Infrastructure | Frontend | IaC / CI |
|---|---|---|---|---|---|
| 001 | `SyndicMandate`, passation | transfert, accès par mandat | table `syndic_mandates` | passation | |
| 002 | `majorites.rs`, seuils | | MCP lit le domaine | libellés | garde des renvois |
| 003 | invariant de somme | second envoi refusé | | écran « Payer » | |
| 004 | matrice rôle × geste | décision d'accès unique | gardes des routes | menus dérivés | garde de CI |
| 005 | | DTO portés par l'ACP | migrations `acp_id` | | |
| 006 | | port de transaction portée | RLS, rôle applicatif | | |
| 007 | | mêmes cas d'usage que l'API | outils MCP | | |
| 008 | échéance de rôle | sessions, premier accès | jetons | premier accès | |
| 009 | | | | | `harness/ci.sh` |
| 010 | | | migration séparée | | sauvegarde, restauration |
| 011 | droits de la personne | export, effacement | purge | écran RGPD | |
| 012 | | | | pages publiques | |
| 013 | | | mesure d'usage | contact | |

## Décisions structurantes

1. **Une seule décision d'accès.** Aujourd'hui, chaque handler choisit sa garde.
   Un port unique reçoit (acteur, geste, ressource), résout l'ACP, puis lit la
   matrice. Les gardes actuelles deviennent ses appelants. ADR à écrire.
2. **Le mandat avant le RLS.** Ordre des lots : 2 (mandat), 3 (accès), 4
   (`acp_id`), 5 (RLS). Le RLS sans `acp_id` complet couperait des accès
   légitimes.
3. **Migrations hors démarrage** (A9), conformes à l'ADR 0060, et restauration
   prouvée avant le lot 2.
4. **Modules désactivés par configuration** (A4), routes absentes et non
   seulement masquées.
5. **Client API généré** depuis OpenAPI, périmètre par périmètre, à l'occasion
   de chaque story. Pas de réécriture en masse.

## Points irréversibles, validation humaine

Migrations des lots 2 et 4, activation du RLS, suppression d'une organisation
(ADR 0058), effacement RGPD, publication du tag.

## Données et flux

| Donnée | Classification | Personnelle | Où |
|---|---|---|---|
| Comptes, sessions, second facteur | confidentiel | oui | PostgreSQL |
| Copropriétaires, lots, quotités | confidentiel | oui | PostgreSQL |
| Votes, procurations, PV | confidentiel | oui | PostgreSQL, stockage objet |
| Comptabilité, paiements | confidentiel | oui | PostgreSQL |
| Documents | confidentiel | souvent | stockage objet |
| Consommations d'énergie | confidentiel | oui | désactivé (A4) |

| Flux externe | Sens | État |
|---|---|---|
| Courriel | sortant | convocations non envoyées (#1084) |
| Assistant via MCP | sortant | désactivé par défaut (A4) |
| Mesure d'audience | sortant | site public seulement `[à valider]` |
| Paiement, SMS, Linky | — | non branchés |

Le chiffrement au repos n'a pas été vérifié sur le serveur.

## Modèle de menaces — exigences

Frontières : navigateur → API, assistant → MCP, lien public → API, API →
PostgreSQL et stockage, CI → serveur. L'état de chaque exigence n'est pas
publié tant que des constats réservés restent ouverts.

| Exigence | Énoncé | Menace (STRIDE) | Preuve due |
|---|---|---|---|
| SEC-001 | Toute ressource demandée est dans le périmètre de l'appelant | fuite, altération | lot 2 |
| SEC-002 | Un identifiant du corps ou d'un filtre subit le même contrôle | fuite, altération | lot 2 |
| SEC-003 | Chaque écriture exige un rôle habilité par la matrice | élévation | lot 2 |
| SEC-004 | Un rôle échu n'est ni listé, ni activable, ni porté par un jeton | élévation | lot 2 |
| SEC-005 | Révoquer un rôle ou un compte coupe ses sessions | élévation | lot 2 |
| SEC-006 | Un jeton de session longue sert une fois, et est haché en base | usurpation | lot 2 |
| SEC-007 | Second facteur exigé des rôles désignés | usurpation | lot 2 |
| SEC-008 | Un code à usage unique ne sert qu'une fois | usurpation | lot 2 |
| SEC-009 | Un outil MCP applique les filtres de sa route équivalente | fuite | lot 2 |
| SEC-010 | Un export applique les contrôles de son écran et est journalisé | fuite | lot 2 |
| SEC-011 | Montants, quotités et quorum viennent du serveur | altération | lot 2 |
| SEC-012 | Un lien public est haché, borné à une ressource et à une durée | usurpation | lot 2 |
| SEC-013 | L'adresse d'un lien envoyé vient de la configuration | usurpation | lot 2 |
| SEC-014 | Aucun prestataire de paiement sans notification signée | altération | lot 4 |
| SEC-015 | Un consentement ne vient que de la personne concernée | répudiation | lot 2 |
| SEC-016 | Une route publique sur une donnée personnelle exige un jeton signé | fuite | lot 2 |
| SEC-017 | Un document n'est lié qu'à une cible de son périmètre | altération | lot 2 |
| SEC-018 | Ressource absente et hors périmètre : même réponse | fuite | lot 2 |
| SEC-019 | La CI distingue contrôle de rôle et contrôle de périmètre | élévation | lot 1 |
| SEC-020 | Refus et gestes sensibles sont journalisés | répudiation | lot 2 |

`scripts/trace-sec.sh` (gate `statique`) le vérifie : un test joué cite
l'exigence, ou son lot n'est pas encore dans la ligne « Lots clos » de
[`RELEASE.md`](../../../RELEASE.md). Le lot dit quand la preuve est due, pas si
l'exigence est tenue. Un test se met à citer une exigence quand il la prouve en
entier. En CI, seul un nombre sort.

## Stratégie de tests

Quatre couches conservées. S'y ajoutent : `trace-sec` (chaque exigence citée
par un test), dix mutants déclarés sur l'AG et l'argent, un cliquet sur les
étapes BDD non définies, et un test « objet d'autrui » par route à identifiant.

## ADR à écrire

Décision d'accès unique · modules désactivés · migrations hors démarrage
(application de l'ADR 0060) · sauvegarde et restauration · durées de
conservation.
