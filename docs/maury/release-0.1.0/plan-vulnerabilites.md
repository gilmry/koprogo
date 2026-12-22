---
feature: release-0.1.0-perimetre-elargi
phase: Plan de gestion des vulnérabilités (Architecte, Mainteneur sécurité)
status: SIGNÉ par @gilmry (PO) le 2026-12-22
date: "2026-12-22"
authors: [Claude (drafting)]
---

# Plan de gestion des vulnérabilités — KoproGo

## 1. Périmètre

Code, dépendances Rust et npm, images, workflows. Responsable : le PO, seul
porteur. Suppléant à nommer `[à compléter par le PO]`.

## 2. Identifier

| Source | Mécanisme | État au 2026-12-22 |
|---|---|---|
| Dépendances | `cargo audit`, `npm audit`, Dependabot | alertes actives, workflows arrêtés |
| Code | CodeQL ; SAST à venir (RET-04) | arrêté avec la CI |
| Secrets | gitleaks | hook local |
| Image | scan à ajouter | absent |
| Signalement externe | signalement privé GitHub | à activer par le PO |

## 3. Trier

Atteignable, exposé, exploité : ces trois questions fixent la sévérité retenue.
Un constat qui touche les données d'un tiers monte d'un cran. Décision écrite :
issue pour corriger, ADR daté pour accepter.

## 4. Délais `[à valider]`

Critique ou exploitée : 7 jours. Haute : 30 jours. Moyenne : 90 jours. Basse :
gate review. Le gel des versions ne suspend pas ces délais (A2).

## 5. Communiquer

Une correction de sécurité se dit dans les notes de version. Tant qu'elle n'est
pas livrée, le dépôt public ne porte qu'un numéro de constat. Applicabilité du
CRA : avis qualifié.

## 6. Divulgation coordonnée

Canal privé, jamais une issue publique. Accusé sous 5 jours ouvrés. Divulgation
après correction, ou à 90 jours d'un commun accord. Recours : le CCB.

## 7. Suivi

24 constats réservés sont ouverts. Leur détail a été remis au PO ; il est
recommandé de les porter en avis de sécurité privés GitHub.
