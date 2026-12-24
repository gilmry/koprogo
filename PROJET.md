# État Foyer : KoproGo

> Registre d'état du **nouveau** KoproGo. Tout agent le lit avant d'agir et le met à
> jour à chaque étape. Le code présent dans cette branche est l'ancien produit : il
> n'est ni la base ni la référence du nouveau.

- **Porte active** : `nouveau`
- **Parcours** : `pilote/journeys/nouveau-projet.md` (Foyer @ 826bfda)
- **Archétype** : stateful full-stack (défaut annoncé)
- **Niveau CyFun® visé** : Essential (défaut : données personnelles et financières)
- **Substrat d'exécution** : conteneur (Docker)
- **Kit d'origine** : aucun pour l'instant. `kit-actix` pressenti, à poser en phase B
- **Démarré le** : 2026-12-24
- **Dernière mise à jour** : 2026-12-24 (par : agent, rôle analyste)

## En-tête machine

```foyer-etat
portes: nouveau
phase: A
gates-rouges: aucun
rouge-depuis: —
version: —
version-precedente: —
precedente-sur-serveur: —
budget-erreur: —
echeance-vulnerabilite: —
echeance-export: —
echeance-destruction: —
kit-origine: —
```

## Répartition des rôles

| Rôle | Qui | Depuis |
|---|---|---|
| **PO** (tranche, valide sur preuve, signe) | @gilmry | 2026-12-24 |
| **Dev** (exécute, assemble la preuve, ne tranche pas) | agent | 2026-12-24 |
| **Relecteur du droit** | à nommer | — |

## Position courante

- **Phase / étape** : A, conception. Étape 1, product brief, rédigé.
- **Prochaine action attendue** : le PO valide ou corrige le brief. Ensuite, le PRD.
- **Rôle à jouer** : `pilote/roles/conception-bmad.md`

## Livrables de la phase A

| Livrable | État |
|---|---|
| [Registre des normes](docs/domaine/normes.md) | rédigé, à relire par un juriste |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | rédigé, à signer |
| [Product brief](docs/conception/product-brief.md) | rédigé, à valider |
| PRD, contrat d'API, epics et stories | à faire |
| Architecture et ADR | à faire |
| Validation des stories | à faire |

## Gates

Aucun gate du nouveau produit n'existe avant la phase B.

## Cible de déploiement

- **Cible** : pas encore demandée. Sluis portera l'infrastructure.

## Arbitrages

### 🔴 En attente

- **Point** : validation du product brief.
  - **Preuve jointe** : le brief, le registre des normes, le modèle de domaine.
  - **Question** : ce brief décrit-il le KoproGo voulu ?
  - **Options** : valider ; corriger une section ; revoir le périmètre.
- **Point** : passage de l'ancien dépôt en `legacy` (branches, étiquettes, issues).
  - **Preuve jointe** : plan à présenter après la validation du brief.
  - **Question** : quand, et dans quel ordre ?

### ✅ Tranchés

| Point | Décision | Par | Le |
|---|---|---|---|
| Départ | Tout recommencer avec Foyer, porte `nouveau`, en gardant l'historique Git | @gilmry | 2026-12-24 |
| Souveraineté | L'ACP est la seule frontière. Ni organisation, ni SaaS | @gilmry | 2026-12-24 |
| Première release | Entièrement neuve, sans regarder l'ancien code | @gilmry | 2026-12-24 |
| Ancien code | Consulté issue par issue, à partir de la deuxième release | @gilmry | 2026-12-24 |
| Infrastructure | Hors du produit, gérée par Sluis | @gilmry | 2026-12-24 |
| Écosystème | KoproGo utilise Foyer, Sluis et Kongruenz | @gilmry | 2026-12-24 |

## Journal

- 2026-12-24 : porte `nouveau` ouverte, normes relues à la source, brief rédigé.
