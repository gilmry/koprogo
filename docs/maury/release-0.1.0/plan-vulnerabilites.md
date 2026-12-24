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
| Secrets | gitleaks, un leurre par dossier toléré (`harness/secrets.sh`) | bloquant dans `ci.sh` (RET-02) |
| Composants livrés | nomenclature CycloneDX (`harness/sbom.sh`), publiée par la CI | bloquant dans `ci.sh` (RET-02) ; celle de l'image Docker est un artefact de la publication (EXP-13) |
| Image | `harness/scan-image.sh` : failles hautes et critiques déjà corrigées | bloque l'envoi au registre (EXP-13) ; rien ne relit encore une image déjà publiée |
| Actions et images tierces | empreinte exigée (`scripts/check-epingles.sh`) | bloquant dans `ci.sh` (EXP-13) |
| Signalement externe | [signalement privé GitHub](https://github.com/gilmry/koprogo/security/advisories/new), à défaut abuse@koprogo.com | actif, vérifié le 2026-12-24 |

## 3. Trier

Atteignable, exposé, exploité : ces trois questions fixent la sévérité retenue.
Un constat qui touche les données d'un tiers monte d'un cran. Décision écrite :
issue pour corriger, ADR daté pour accepter.

Chaque avis reçu a sa fiche, dans l'avis privé GitHub, jamais dans une issue :

| Champ | Contenu |
|---|---|
| Reçu le, accusé le | deux dates ; l'écart ne dépasse pas 5 jours ouvrés |
| Sévérité | critique, haute, moyenne ou basse, avec les trois réponses ci-dessus |
| Échéance | date calculée depuis le §4, à compter de la confirmation |
| Responsable | une personne nommée |
| Suppléant | qui reprend si le responsable est absent `[à nommer par le PO]` |
| Décision | corrigé dans quel commit, ou accepté par quel ADR |
| Publié le | après la correction |

Sans responsable joignable, le suppléant prend la fiche. Sans suppléant, la
personne qui signale s'adresse au CCB, comme `SECURITY.md` le lui dit.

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

Les constats de la revue du 2026-12-22 sont dans #1173, détail compris. Le PO
a décidé cette publication le 2026-12-23, faute de système en production.
L'exception vaut pour cette revue ; la règle du §5 reste pour la suite.
