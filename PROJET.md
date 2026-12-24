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

- **Phase / étape** : A, conception. Étape 3, architecture, rédigée et à valider.
- **Prochaine action attendue** : le PO relit l'architecture et tranche les points en attente
  ci-dessous. Les stories viennent ensuite.
- **Rôle à jouer** : `pilote/roles/conception-bmad.md`

## Livrables de la phase A

| Livrable | État |
|---|---|
| [Registre des normes](docs/domaine/normes.md) | rédigé, à relire par un juriste |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | rédigé, à signer |
| [Product brief](docs/conception/product-brief.md) | version 2 validée le 2026-12-24 |
| [PRD de la 0.1.0](docs/conception/prd.md) | validé le 2026-12-24 |
| [Contrat d'API](openapi/koprogo.openapi.json) | rédigé, 80 points d'API, suit le PRD |
| [ADR 0062, ACP souveraine](docs/adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) | rédigé, à signer |
| [ADR 0063, reprise de l'ancien KoproGo](docs/adr/0063-reprise-de-l-ancien-koprogo.md) | rédigé, à signer |
| [Architecture](docs/conception/architecture.md) | rédigée, à valider |
| [ADR 0064 à 0071](docs/adr/README.md) | rédigés, à signer |
| Plan de gestion des vulnérabilités | à faire avant la première recette |
| Epics et stories | à faire |
| Validation des stories | à faire |

## Gates

Phase A : `bash harness/ci.sh` joue `secrets` et `conception` (contrat, traçabilité,
liens). Les gates du code arrivent avec le kit, en phase B.

## Cible de déploiement

- **Cible** : pas encore demandée. Sluis portera l'infrastructure.

## Arbitrages

### 🔴 En attente

- **Point** : choix difficiles à défaire après la première donnée réelle.
  - **Preuve jointe** : ADR 0066 (actes immuables), 0067 (preuve signée), 0069 (données
    personnelles).
  - **Question** : signer ces trois choix ?
- **Point** : deux trous dans le contrat d'API, second facteur et mot de passe oublié.
  - **Preuve jointe** : ADR 0068. La correction tient dans les 80 points d'API.
  - **Question** : corriger le contrat ainsi ?
- **Point** : tenir une séance quand il n'y a pas de syndic.
  - **Preuve jointe** : ADR 0065, point 5. La loi dit qui convoque, pas qui note la séance.
  - **Question** : celui qui a convoqué, pour cette seule assemblée ?
- **Point** : droits déduits du modèle, sans y être écrits.
  - **Preuve jointe** : architecture, « Qui peut quoi ».
  - **Question** : confirmer la table ?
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
| PR et issues de l'ancien produit | 12 PR fermées. 202 issues à étiqueter `legacy` et à fermer, en cours. #1046 et #1175 restent ouvertes | @gilmry | 2026-12-24 |

## Journal

- 2026-12-24 : porte `nouveau` ouverte, normes relues à la source, brief rédigé.
- 2026-12-24 : loi relue article par article, règles ajoutées au modèle. Brief version 2,
  PRD et contrat d'API rédigés. Contrat ramené de 84 à 80 points d'API.
- 2026-12-24 : ancien code mis à l'abri sur `legacy`. Branche de départ préparée : documents
  validés, ADR de reprise, enseignement, feuille de route, gates de conception.
- 2026-12-24 : `main` basculée, enseignement publié (#1175), fermeture des anciennes issues
  lancée. Architecture et ADR 0064 à 0071 rédigés.
