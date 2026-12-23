# AGENTS.md : les gates de KoproGo

Une seule commande dit si un commit est bon, en local comme en CI :

```bash
bash harness/ci.sh
```

Il faut bash, git et Docker, rien d'autre. Les images sont figées par empreinte,
les artefacts vont dans des volumes `koprogo-harness-*`. Sur une petite machine :
`HARNESS_MEM=4g HARNESS_JOBS=2` (valeurs par défaut) ; sur une grande, montez-les.

Les règles du projet sont dans [`CLAUDE.md`](CLAUDE.md), l'état dans
[`RELEASE.md`](RELEASE.md).

## Gates

Sortie 0 : vert. Tout autre code : rouge, et la suite n'est pas jouée.

| Gate | Commande | Ce qu'il prouve |
|---|---|---|
| `secrets` | `bash harness/secrets.sh` | aucun secret dans les fichiers ; un secret planté est bien vu |
| `statique` | `bash harness/statique.sh` | pas d'argent en `f64`, routes au contrat, garde-fous et scripts éprouvés |
| `format` | `bash harness/format.sh` | rustfmt et prettier |
| `gardes` | `bash harness/gardes.sh` | architecture hexagonale et tous les cliquets `garde_*.rs` |
| `audit` | `bash harness/audit.sh` | aucune vulnérabilité connue hors risques acceptés et datés |
| `lint` | `bash harness/lint.sh` | clippy sur toutes les cibles, harnais compris |
| `unit` | `bash harness/unit.sh` | tests unitaires backend et frontend |
| `contrat` | `bash harness/contrat.sh` | source Rust, `openapi.json`, types TypeScript et écrans d'accord |
| `frontend` | `bash harness/frontend.sh` | build de production, puis banc mobile à 393 px |
| `integration` | job `test-e2e` de `ci.yml` | hors `ci.sh` : exige PostgreSQL et 59 binaires à lier, plus d'une demi-heure sur un runner |
| `bdd` | job `test-bdd` de `ci.yml` | hors `ci.sh` : exige PostgreSQL et plus de vingt minutes sur un runner |
| `playwright` | job `playwright` de `ci.yml` | hors `ci.sh` : exige la pile complète et des données semées |
| `iac` | `ci-infra.yml` | hors `ci.sh` : outils Terraform, Ansible et Helm, utile seulement si `infrastructure/` change |
| **tous** | `bash harness/ci.sh` | les neuf premiers, dans cet ordre |

Un vert de `ci.sh` ne dit rien des quatre gates « hors `ci.sh` » : ils se lisent
dans le run GitHub du commit.

## Ajouter un gate

Écrire `harness/<nom>.sh`, l'appeler dans `ci.sh`, l'ajouter au tableau.
`harness/ci.test.sh` rougit si l'un des trois manque.
