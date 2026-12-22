---
feature: release-0.1.0-perimetre-elargi
phase: Validation croisée (BMAD, étape 5 sur 5 — Validateur)
status: CONCERNS
date: "2026-12-22"
authors: [Claude (même session que la rédaction : pas une relecture indépendante)]
---

# Rapport de validation croisée — KoproGo 0.1.0 élargie

## Statut global : **CONCERNS**

**Fidelity score : 84/100** après signature (79 avant), au-dessus du seuil de
80. Le statut reste CONCERNS tant que les stories de la vague 1 ne sont pas
signées et qu'une relecture indépendante n'a pas eu lieu.

| Terme | Mesure | Points sur 25 |
|---|---|---:|
| Brief → PRD | 46 capacités sur 46 retenues au tag (A1) | 25 |
| PRD → Architecture | 13 exigences sur 13 | 25 |
| PRD → Stories | 13 exigences sur 13 ont issues ou constats | 25 |
| Quatre classes | 98 stories sur les 272 du tag portent les huit éléments | 9 |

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

1. ~~Le PO tranche A1 à A11 et signe brief, PRD et architecture.~~ Fait le
   2026-12-22.
2. Le PO signe les [34 stories de la vague 1](stories-vague-1.md), écrites.
3. Une relecture indépendante de ce dossier, par un agent qui ne l'a pas écrit.
