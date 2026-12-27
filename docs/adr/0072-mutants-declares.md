# ADR 0072 : des mutants déclarés, dès la conception

- **Status**: Proposed. Le PO a demandé le 2026-12-27 que les mutants soient prévus dès la conception. Les choix ci-dessous sont
  décidés par délégation du PO
- **Date**: 2026-12-27
- **Track**: Software / Security
- **Related**: #1046, [ADR 0064](0064-socle-et-decoupage-du-noyau.md), [ADR 0068](0068-contrat-d-api-materialise.md),
  Foyer `skills/ADR-mutants-declares.md` et `skills/ADR-veille-cwe.md`

## Contexte

Un test vert ne prouve pas qu'il verrait le défaut. Un **mutant déclaré** est un défaut précis, écrit d'avance, qui casse une seule règle.
On le pose sur une copie du code, on joue les tests désignés, et l'un d'eux doit échouer.

Foyer a ce gate pour Python (`kit-fastapi`). Le kit Rust, dont KoproGo part, ne l'a pas. Deux choses changent en Rust :

- **Chaque mutant demande une compilation.** La documentation de cargo-mutants compte, par mutant, une compilation incrémentale et un passage des tests,
  après une compilation complète [1].
- **`cargo test` rend 101 pour tout échec** [2]. Une erreur de compilation y ressemble à un test qui échoue : un mutant mal écrit passerait pour tué.

Autre manque : le format de Foyer suppose que le code existe. Ici, on déclare avant le code.

## Décision

### 1. Le catalogue

Un fichier, `tests/mutants/catalogue.toml`, au format de Foyer, avec un état de plus : **prévu**.

| Champ | Prévu | À jouer | Contenu |
|---|---|---|---|
| `id` | oui | oui | `M-…`, unique, jamais réutilisé |
| `protege` | oui | oui | une seule exigence : `SEC-012`, `FR-035`, `R-C19` pour une règle du modèle, `ADR-0072` |
| `note` | oui | oui | la règle que le défaut casse, en une phrase |
| `attendu` | `"prévu"` | `"tué"` par défaut, ou `"survivant"` | ce que le gate doit constater |
| `story` | oui | si survivant | la story qui l'ancre, ou qui comblera le trou |
| `fichier`, `avant`, `apres` | non | oui | le défaut : `avant` se trouve une seule fois dans `fichier` |
| `tests` | non | oui | `chemin/du/fichier.rs#nom::complet::du_test`, un ou plusieurs |
| `cwe`, `capec` | facultatif | facultatif | lus par la veille de Foyer, pas par le gate |

```toml
[[mutant]]
id = "M-R-C19-1"
protege = "R-C19"
attendu = "prévu"
story = "6.5"
note = "Une écriture corrective dont la somme n'est pas nulle serait inscrite."
```

Cet exemple montre la forme. Il ne fait pas partie du catalogue.

- **Cinq au plus par exigence**, comme chez Foyer.
- **Un mutant peut viser une migration SQL** : politique de lignes, déclencheur, droit d'un compte. Ses tests sont ceux d'`integration`, sur un PostgreSQL jetable.
- **Qui écrit** : le Veilleur mutants propose, l'architecte sécurité ou AppSec relit pour `SEC`, l'ingénieur de test pour le reste. La story **ancre**
  seulement : `fichier`, `avant`, `apres` fidèle à la note, `tests`. Retirer un mutant ou changer son sens repasse par qui l'a relu.
- **Dépôt public** : la note dit la règle, jamais une façon d'en abuser. Un survivant qui serait une vraie faille du produit suit
  [SECURITY.md](../../SECURITY.md), en privé, et n'entre au catalogue qu'une fois corrigé.

### 2. Les verdicts

| Verdict | Sens | Couvre l'exigence ? |
|---|---|---|
| **tué** | le mutant compile, et au moins un test désigné échoue | oui |
| **survivant** | il compile, et tous les tests désignés passent | non |
| **invalide** | il ne compile pas, dépasse le délai, ou sa sélection est vide ou déjà rouge sans lui | non |
| **orphelin** | `avant` absent du fichier, ou présent plusieurs fois | non |
| **non joué** | prévu, ou hors de la sélection de ce passage | non |

- **Le gate compare avec la déclaration, dans les deux sens.** Un survivant non déclaré est rouge. Un survivant déclaré qui est tué est rouge aussi : la ligne est à mettre à jour.
- **Un « prévu » dont la story est faite est rouge.** C'est ce qui empêche de l'oublier.
- **Une exigence `SEC` est tenue** si un test la cite et si au moins un de ses mutants est tué. Le rapport donne le commit où il l'a été.
- **Un délai dépassé n'est pas un mutant tué.** Il peut venir d'une machine lente.

### 3. La commande

`bash harness/mutants.sh`, comme les autres gates : bash, git et Docker. `MUTANTS_BASE=<commit>` restreint la sélection.

1. Lire le catalogue et en vérifier la forme, puis les orphelins, **sans compiler**.
2. Copier le dépôt hors de l'arbre de travail. Tout se joue sur la copie. Le dossier de compilation est un volume Docker, gardé d'un passage à l'autre.
3. Jouer les tests désignés sur le code intact : ils doivent être verts et non vides.
4. Pour chaque mutant : le poser, jouer ses tests seuls, remettre le fichier.
5. Écrire `harness/rapports/mutants/rapport.md` et `mutants.json`, au format que lit la veille de Foyer.

Les mutants passent **l'un après l'autre** : ils partagent le dossier de compilation, et la mémoire d'une petite machine.

**Les tests se lancent par cargo-nextest**, dont les codes séparent ce que `cargo test` confond [3] :

| Code de nextest | Sens | Verdict |
|---|---|---|
| 0 | tout passe | survivant |
| 100 | un test échoue | tué |
| 101 | la compilation échoue | invalide |
| 4 | aucun test choisi | invalide |
| tout autre | | invalide |

Un test se choisit par son nom exact, `test(=nom)` [4]. nextest ne joue pas les tests de documentation [5] : aucun mutant ne s'y appuie.

Codes du gate, ceux de Foyer : 0 vert ; 1 verdict contraire à la déclaration ; 2 orphelin ; 3 invalide ; 4 catalogue mal formé, « prévu » en retard compris ; 5 Docker absent.

### 4. Quand il se joue, et ce qui bloque

| Moment | Ce qui se joue | Ce qu'un rouge bloque |
|---|---|---|
| **Chaque PR** | la forme et les orphelins de tout le catalogue ; puis les mutants dont le fichier, un fichier de tests ou la ligne du catalogue a changé | la fusion |
| **Chaque semaine**, sur `main` | tout le catalogue | la prochaine étiquette de version. Un responsable et une date sont notés sous deux jours ouvrés |
| **Avant une étiquette de version** | tout le catalogue, sur le commit étiqueté | l'étiquette |
| **Mise à jour de Rust, de `Cargo.lock` ou de l'image de PostgreSQL** | tout le catalogue | la fusion |

- **Rien n'est sauté en silence.** Trente minutes au plus sur une PR. Au-delà, le gate est rouge et nomme les mutants non joués : on découpe la PR, ou on joue la
  commande sur le poste et on joint le rapport, avec son commit.
- **Ces trente minutes sont une hypothèse.** Aucune mesure n'existe sans code. La première story qui joue dix mutants mesure la durée et corrige ce chiffre ici.
- **Un job à part**, à côté des gates rapides. Les machines standard de GitHub sont gratuites pour un dépôt public [6].
- **Le passage de la semaine ne se croit pas sur parole.** GitHub ne lance un travail planifié que depuis la branche par défaut, peut le retarder, et l'arrête après
  soixante jours sans activité dans un dépôt public [7]. L'étiquette exige donc un rapport complet sur son propre commit.

### 5. Où vit le gate

**Dans KoproGo d'abord**, puis reversé à `kit-actix`, comme le veut le point 6 de l'ADR 0064. Le reversement se propose quand le gate a tué au moins dix mutants
d'une règle réelle, dont un sur une migration SQL. Le format reste celui de Foyer : seuls « prévu » et la forme de `tests` s'y ajoutent.

**Le gate est éprouvé comme les autres**, par son autotest, joué avant lui :

| Défaut posé dans un petit projet d'essai | Attendu |
|---|---|
| mutant que son test voit ; mutant que rien ne voit | tué, 0 ; survivant, 1 |
| survivant déclaré, mais tué | 1 |
| mutant qui ne compile pas | invalide, 3, et surtout pas « tué » |
| nom de test qui n'existe pas ; test déjà rouge ; test sans fin | invalide, 3 |
| `avant` absent, puis présent deux fois | orphelin, 2 |
| « prévu » dont la story est faite | 4 |
| test affaibli dans une PR, code inchangé | le mutant est rejoué, 1 |
| fichier remis après un mutant | la sélection est de nouveau verte |

## Alternatives écartées

| Option | Pour | Contre |
|---|---|---|
| cargo-mutants comme gate | rien à écrire ; sait se limiter à un diff [1] | ses défauts sont généraux : il ne dit pas quelle règle est tenue. Il reste un indicateur possible, jamais bloquant |
| Tout le catalogue à chaque PR | le plus sûr | une compilation par mutant : la PR attendrait trop |
| Seulement avant une version | le moins cher | un test affaibli se découvre des semaines plus tard |
| Tous les mutants dans un seul programme, choisis au lancement | une seule compilation | du code de défaut dans le programme livré, ou deux programmes à garder égaux |
| **Mutants touchés en PR, tout chaque semaine et avant une version (retenu)** | bloque là où le risque change | un test partagé modifié n'est vu qu'au passage complet |

## Conséquences

- **Rien n'est joué aujourd'hui** : il n'y a pas de code. Tous les mutants naîtront « prévus » et ne couvrent rien.
- Une story de l'incrément 0 écrit le gate et son autotest. Avant elle, aucun contrôle automatique ne lit le catalogue.
- Chaque story qui tient une exigence ancre ses mutants dans la même PR. Cela fait partie de « fini ».
- cargo-nextest s'ajoute aux outils, à une version figée, dans l'image des gates seulement.

## Sources

Lues le 2026-12-27.

1. cargo-mutants : [coût par mutant](https://github.com/sourcefrog/cargo-mutants/blob/main/book/src/shards.md) et
   [limite à un diff](https://github.com/sourcefrog/cargo-mutants/blob/main/book/src/pr-diff.md)
2. Cargo : [codes de sortie de `cargo test`](https://doc.rust-lang.org/cargo/commands/cargo-test.html)
3. nextest : [codes de sortie](https://docs.rs/nextest-metadata/latest/nextest_metadata/enum.NextestExitCode.html)
4. nextest : [choisir des tests](https://nexte.st/docs/filtersets/reference/)
5. nextest : [lancer les tests](https://nexte.st/docs/running/)
6. GitHub : [facturation d'Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
7. GitHub : [travaux planifiés](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
