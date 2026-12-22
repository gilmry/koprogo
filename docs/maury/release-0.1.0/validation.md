---
feature: release-0.1.0-perimetre-elargi
phase: Validation croisée (BMAD, étape 5 sur 5 — Validateur)
status: CONCERNS
date: "2026-12-22"
authors: [Claude (même session que la rédaction : pas une relecture indépendante)]
---

# Rapport de validation croisée — KoproGo 0.1.0 élargie

## Statut global : **CONCERNS**

**Fidelity score : 79/100**, sous le seuil de 80. La fabrication ne démarre pas.

| Terme | Mesure | Points sur 25 |
|---|---|---:|
| Brief → PRD | 46 capacités sur 50 (C14.1 à C14.4 sans exigence) | 23 |
| PRD → Architecture | 13 exigences sur 13 | 25 |
| PRD → Stories | 13 exigences sur 13 ont issues ou constats | 25 |
| Quatre classes | 64 stories sur 288 portent les huit éléments | 5,6 |

## Contrôles

| Contrôle | Verdict |
|---|---|
| Glossaire et contextes bornés stables | oui |
| Invariants présents et codables | oui |
| Hexagonale : dépendances vers l'intérieur | partiel : 10 fichiers d'`application/` (ADR 0061) |
| Quatre classes par exigence du PRD | oui |
| Quatre classes par story | non |
| Fichier OpenAPI présent et gardé | oui |
| Un exemple par réponse | non : 1 sur 217 |
| Flux critiques filmés | partiel : 3 scénarios rouges (#1088) |
| Points irréversibles marqués | oui |

## Incohérences détectées

1. Le [Gantt](../../GANTT_PASSES_v0_1_0.md), le WBS et le RICE portent sur
   l'ancien périmètre. Ils se refont après signature (phase A bis).
2. #1155 réserve la création de comptes au superadmin ; le PRD propose que le
   syndic invite (A7).
3. L'ADR 0060 sort les migrations du démarrage ; le code les y applique (A9).

## Pour passer à PASS

1. Le PO tranche A1 à A11 et signe brief, PRD et architecture.
2. Les stories de la **vague 1** sont écrites aux huit éléments, et elles
   seules. Les écrire toutes d'avance produirait des stories creuses.
3. Si A1 sort la longue portée du tag, la couverture Brief → PRD devient
   complète, et le score passe à 81. Les stories de la vague 1 restent
   nécessaires.
