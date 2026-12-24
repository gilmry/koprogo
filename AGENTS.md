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
| `secrets` | `bash harness/secrets.sh` | aucun secret dans les fichiers ; un secret planté est vu, même là où des valeurs de démonstration sont tolérées |
| `statique` | `bash harness/statique.sh` | pas d'argent en `f64`, routes au contrat, exigences de sécurité suivies, garde-fous et scripts éprouvés |
| `format` | `bash harness/format.sh` | rustfmt et prettier |
| `sbom` | `bash harness/sbom.sh [fichier]` | la nomenclature CycloneDX cite chaque paquet des deux verrous |
| `gardes` | `bash harness/gardes.sh` | architecture hexagonale et tous les cliquets `garde_*.rs` |
| `migrations` | `bash harness/migrations.sh` | chaque migration dotée d'un retour monte, descend et remonte sur le même schéma (base vide) |
| `audit` | `bash harness/audit.sh` | aucune vulnérabilité connue hors risques acceptés et datés |
| `lint` | `bash harness/lint.sh` | clippy sur toutes les cibles, harnais compris |
| `unit` | `bash harness/unit.sh` | tests unitaires backend et frontend |
| `contrat` | `bash harness/contrat.sh` | source Rust, `openapi.json`, types TypeScript et écrans d'accord |
| `frontend` | `bash harness/frontend.sh` | build de production, puis banc mobile à 393 px |
| `mutants` | `bash harness/mutants.sh` | une règle d'assemblée, d'argent ou de rôle cassée fait rougir un test ; hors `ci.sh` : une compilation du backend par mutant |
| `integration` | job `test-e2e` de `ci.yml` | hors `ci.sh` : exige PostgreSQL et 59 binaires à lier, plus d'une demi-heure sur un runner |
| `bdd` | job `test-bdd` de `ci.yml` | hors `ci.sh` : exige PostgreSQL et plus de vingt minutes sur un runner |
| `playwright` | `bash harness/playwright.sh`, job `playwright` de `ci.yml` | hors `ci.sh` : exige la pile complète et des données semées ; `make ci` joue les deux |
| `image` | `bash harness/scan-image.sh <image> [fichier]` | aucune faille haute ou critique déjà corrigée dans l'image, et sa nomenclature ; hors `ci.sh` : exige une image construite, joué avant tout envoi au registre |
| `iac` | `ci-infra.yml` | hors `ci.sh` : outils Terraform, Ansible et Helm, utile seulement si `infrastructure/` change |
| **tous** | `bash harness/ci.sh` | les onze premiers, dans cet ordre |

Un vert de `ci.sh` ne dit rien des six gates « hors `ci.sh` » : ils se lisent
dans le run GitHub du commit.

## Ajouter un gate

Écrire `harness/<nom>.sh`, l'appeler dans `ci.sh`, l'ajouter au tableau.
`harness/ci.test.sh` rougit si l'un des trois manque.

## Un secret est trouvé

1. **Révoquer d'abord**, chez celui qui l'a émis. Le retirer du fichier ne sert à
   rien : l'historique est public, et déjà copié.
2. Prévenir le PO en privé, jamais dans une issue.
3. Le remplacer par une variable, puis retirer la valeur.
4. S'il doit rester dans l'historique, son empreinte va dans `.gitleaksignore`,
   sous une ligne `# révoqué le AAAA-MM-JJ : quoi, remplacé par quoi`. Sans cette
   ligne, `secrets` reste rouge.

Une valeur de démonstration se tolère par sa valeur exacte dans `.gitleaks.toml`,
jamais par son dossier.

## Ajouter une migration

Elle vient avec son `.down.sql`, qui rend exactement le schéma d'avant. La liste
des anciennes sans retour (`backend/tests/migrations_sans_retour.txt`) ne fait que
raccourcir.

## Changer une image ou une action

Tout est épinglé au contenu, `statique` y veille (`scripts/check-epingles.sh`) :

- action : `uses: a/b@<SHA> # v1.2.3`, SHA lu par `gh api repos/a/b/commits/v1.2.3 -q .sha` ;
- image : `nom:version@sha256:…`, lue par `docker buildx imagetools inspect nom:version`.
  Prendre l'empreinte de l'index, pas celle d'une architecture :
  `bash scripts/check-epingles.sh --registre` le vérifie auprès des registres ;
- nos images : `IMAGE_TAG`, sans repli. `latest` n'est admis nulle part, et les
  étiquettes `<env>-latest` seulement en dev, integration et local.

`image` rouge : avancer `CORRECTIFS_DU` dans le Dockerfile, sinon l'empreinte de
la base. Dependabot propose les empreintes nouvelles.

## Déclarer un mutant

Une ligne dans `backend/tests/mutants/catalogue.toml` : la règle protégée, le
texte à casser, les tests qui doivent rougir, écrits dans le même fichier. Une
règle modifiée rend sa ligne orpheline : `gardes` rougit aussitôt, sans attendre
le job `mutants`. Un trou connu se déclare `attendu = "survivant"`, avec sa story.
