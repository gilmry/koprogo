# État Foyer : KoproGo

> Registre d'état du **nouveau** KoproGo. Tout agent le lit avant d'agir et le met à
> jour à chaque étape. L'ancien produit est sur la branche `legacy` : il n'est ni la
> base ni la référence du nouveau.

- **Porte active** : `nouveau`
- **Parcours** : `pilote/journeys/nouveau-projet.md` (Foyer @ 826bfda)
- **Archétype** : stateful full-stack (défaut annoncé)
- **Niveau CyFun® visé** : Essential (défaut : données personnelles et financières)
- **Substrat d'exécution** : conteneur (Docker)
- **Kit d'origine** : aucun pour l'instant. `kit-actix` proposé (ADR 0064), lu à `dc4aa91`, à poser en phase B
- **Démarré le** : 2026-12-24
- **Dernière mise à jour** : 2026-12-24 (par : agent, rôle architecte)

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

- **Phase / étape** : A, conception. Étape 4, epics et stories.
- **Prochaine action attendue** : le PO tranche D1 à D14, l'agent corrige,
  puis on revalide. Aucun code avant.
- **Rôle à jouer** : `pilote/roles/conception-bmad.md`

## Livrables de la phase A

| Livrable | État |
|---|---|
| [Registre des normes](docs/domaine/normes.md) | rédigé, à relire par un juriste |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | signé le 2026-12-24, à relire par un juriste |
| [Product brief](docs/conception/product-brief.md) | version 2 validée le 2026-12-24 |
| [PRD de la 0.1.0](docs/conception/prd.md) | validé le 2026-12-24 |
| [Contrat d'API](openapi/koprogo.openapi.json) | rédigé, 80 points d'API, suit le PRD |
| [ADR 0062, ACP souveraine](docs/adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) | signé le 2026-12-24 |
| [ADR 0063, reprise de l'ancien KoproGo](docs/adr/0063-reprise-de-l-ancien-koprogo.md) | signé le 2026-12-24 |
| [Architecture](docs/conception/architecture.md) | acceptée le 2026-12-24 |
| [ADR 0064 à 0071](docs/adr/README.md) | signés le 2026-12-24 |
| Plan de gestion des vulnérabilités | à faire avant la première recette |
| [Matrice des rôles](docs/conception/matrice-des-roles.md) | validée le 2026-12-24 |
| [Epics et stories](docs/conception/stories/README.md) | 61 stories proposées, à valider |
| [Validation croisée](docs/conception/validation.md) | FAIL le 2026-12-24, quatorze décisions attendues |

## Gates

Phase A : `bash harness/ci.sh` joue `secrets` et `conception` (contrat, traçabilité,
stories, matrice des rôles, liens). Les gates du code arrivent avec le kit, en phase B.

## Cible de déploiement

- **Cible** : pas encore demandée. Sluis portera l'infrastructure.

## Arbitrages

### 🔴 En attente

- **Point** : quatorze décisions de la validation croisée (D1 à D14).
  - **Question** : suivre les recommandations du [rapport](docs/conception/validation.md) ?

- **Point** : branches de l'ancien produit et publication du site.
  - **Question** : à montrer sur liste, accord séparé.

### ✅ Tranchés

| Point | Décision | Par | Le |
|---|---|---|---|
| Départ | Tout recommencer avec Foyer, porte `nouveau`, en gardant l'historique Git | @gilmry | 2026-12-24 |
| Souveraineté | L'ACP est la seule frontière. Ni organisation, ni SaaS | @gilmry | 2026-12-24 |
| Première release | Entièrement neuve, sans regarder l'ancien code | @gilmry | 2026-12-24 |
| Ancien code | Consulté issue par issue, à partir de la deuxième release | @gilmry | 2026-12-24 |
| Infrastructure | Hors du produit, gérée par Sluis | @gilmry | 2026-12-24 |
| Écosystème | KoproGo utilise Foyer, Sluis et Kongruenz | @gilmry | 2026-12-24 |
| Brief version 1, puis version 2 | Validés | @gilmry | 2026-12-24 |
| PRD de la 0.1.0 | Validé | @gilmry | 2026-12-24 |
| Comptable du cabinet | Il encode librement. Valider ou payer demande l'accord de l'assemblée | @gilmry | 2026-12-24 |
| Publics | 0.1.0 : moins de vingt lots, minimum légal, petite comptabilité simplifiée. 0.2.0 : vingt lots et plus, module comptable à elles | @gilmry | 2026-12-24 |
| Syndics | Bénévoles et professionnels, mêmes règles. Le bénévole est défrayé, assuré, déclaré à la BCE | @gilmry | 2026-12-24 |
| BCE | L'ACP y est inscrite et l'on sait qui y est déclaré syndic | @gilmry | 2026-12-24 |
| Passage en `legacy` | Plan accepté. Branche et étiquette poussées | @gilmry | 2026-12-24 |
| Bascule de `main` | PR #1174 fusionnée, `Gates` seul contrôle obligatoire | @gilmry | 2026-12-24 |
| PR et issues de l'ancien produit | 12 PR fermées. 202 issues étiquetées `legacy` et fermées. #1046 et #1175 restent ouvertes | @gilmry | 2026-12-24 |
| Séance sans syndic | La personne qui a convoqué la tient, pour cette seule assemblée (M21) | @gilmry | 2026-12-24 |
| Contrat d'API | Secret du second facteur montré une fois, nouveau lien par courriel (ADR 0068) | @gilmry | 2026-12-24 |
| Trois droits précisés | Lecture du comptable externe (T9), point et requête aux copropriétaires (G23), rapport de contrôle jamais du syndic (M22) | @gilmry | 2026-12-24 |
| Choix difficiles à défaire | ADR 0066 (actes immuables), 0067 (preuve signée) et 0069 (identité, une clé par personne) signés | @gilmry | 2026-12-24 |
| Matrice des rôles | Validée, avec deux corrections du contrat et quatre droits (M20, B3, C18, T9, S6) | @gilmry | 2026-12-24 |
| Modèle de domaine, architecture, ADR 0062 à 0071 | Signés. La TVA et les points de droit restent à confirmer par un comptable et un juriste | @gilmry | 2026-12-24 |

## Journal

- 2026-12-24 : porte `nouveau` ouverte, normes relues à la source, brief rédigé.
- 2026-12-24 : loi relue article par article, règles ajoutées au modèle. Brief version 2,
  PRD et contrat d'API rédigés. Contrat ramené de 84 à 80 points d'API.
- 2026-12-24 : ancien code mis à l'abri sur `legacy`. Branche de départ préparée : documents
  validés, ADR de reprise, enseignement, feuille de route, gates de conception.
- 2026-12-24 : `main` basculée, enseignement publié (#1175), fermeture des anciennes issues
  lancée. Architecture et ADR 0064 à 0071 rédigés.
- 2026-12-24 : modèle, architecture et ADR 0062 à 0071 signés. Étape 4 ouverte.
- 2026-12-24 : epics et stories rédigées. Matrice des rôles ajoutée à la demande du PO.
