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
| `protege` | oui | oui | une seule exigence : `SEC-012`, `FR-035`, `ADR-0072`, ou `R-` et le nom d'une règle, tel que le modèle l'écrit : `R-C19`, `R-G7 bis` |
| `note` | oui | oui | la règle que le défaut casse, puis « Tue : » et la valeur qui le tue |
| `attendu` | `"prévu"` | `"tué"` par défaut, ou `"survivant"` | ce que le gate doit constater |
| `story` | oui | si survivant | la story qui l'ancre, ou qui comblera le trou ; `"à placer"` si aucune ne la porte encore, à l'état prévu seulement |
| `fichier`, `avant`, `apres` | non | oui | le défaut : `avant` se trouve une seule fois dans `fichier` |
| `tests` | non | oui | `chemin/du/fichier.rs#nom::complet::du_test`, ou, pour un écran, `chemin/du/fichier.spec.ts#titre exact du test` ; un ou plusieurs |
| `test_prevu` | oui | non | le nom du test attendu. À l'ancrage, il passe dans `tests` |
| `cwe`, `capec` | facultatif | facultatif | lus par la veille de Foyer, pas par le gate |

```toml
[[mutant]]
id = "M-R-C19-1"
protege = "R-C19"
attendu = "prévu"
story = "6.5"
note = "Une écriture corrective dont la somme n'est pas nulle serait inscrite. Tue : une somme de 1 centime, refusée ; 0, admise."
test_prevu = "ecriture_corrective_somme_nulle"
```

Cet exemple montre la forme. Il ne fait pas partie du catalogue.

- **Cinq au plus par exigence `SEC` ou `FR`, et par ADR**, comme chez Foyer. Une règle `R-` du modèle n'a pas cette limite : elle a un mutant par défaut écrit.
  (Décidé par délégation du PO, story 0.11)
- **Dans un `id`, l'espace devient un tiret** : la règle G7 bis donne `protege = "R-G7 bis"` et `id = "M-R-G7-bis-1"`. Le gate lit la liste des règles
  dans le modèle : une règle inconnue est une erreur de forme.
- **`test_prevu` est exigé** de tout « prévu ». Aucun commentaire n'en tient lieu.
- **Toute note finit par « Tue : » et sa valeur**, quel que soit le mutant : la règle, puis la valeur qui le tue et le résultat juste. Par exemple :
  « Le quatorzième jour serait admis. Tue : 14 jours, refusé ; 15, admis. » Une valeur que le défaut traite comme la règle ne tue rien : elle se choisit là où les deux
  résultats diffèrent. Le test ancré joue cette valeur.
  Le champ reste celui de Foyer, aucun ne s'ajoute. Le gate refuse une note sans « Tue : », ou sans valeur après. Il ne juge pas la valeur : c'est la relecture.
- **Le catalogue fait foi** pour la story d'un mutant, par son champ `story`. Les stories ne recopient pas les identifiants. Si l'une en cite encore un, et
  qu'elle dit autre chose, le catalogue l'emporte.
- **« À placer » se voit.** Le gate compte ces mutants et les nomme à chaque passage, sans bloquer une PR. Il est rouge avant une étiquette de version, et dès que le
  mutant est ancré.
- **Un mutant peut viser une migration SQL** : politique de lignes, déclencheur, droit d'un compte. Ses tests sont ceux d'`integration`, sur un PostgreSQL jetable.
- **Un mutant peut viser un écran** : un texte, ou ce que le navigateur demande. Son test ouvre la page dans un vrai navigateur (§ 3). Quatre le font aujourd'hui :
  M-R-C15-28, M-R-G17-42, M-ADR-0064-1 et M-ADR-0064-2. Un mutant d'écran suit toutes les règles d'ici : aucun n'est dispensé.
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
- **Une story est faite** quand elle porte, sous son titre, la ligne `- **Fait** : 2027-02-03, #1234`, le jour et la PR. La PR qui la finit ajoute la ligne : le gate
  juge donc cette PR avec elle. Le gate ne lit rien d'autre, ni GitHub, ni un tableau. Une ligne mal formée est une erreur de forme.
- **Une exigence `SEC` est tenue** si un test la cite et si au moins un de ses mutants est tué. Le rapport donne le commit où il l'a été.
- **Un délai dépassé n'est pas un mutant tué.** Il peut venir d'une machine lente.

### 3. La commande

`bash harness/mutants.sh`, comme les autres gates : bash, git et Docker. `MUTANTS_BASE=<commit>` restreint la sélection à ce que la PR touche (§ 4).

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

**Les tests d'écran se lancent par Playwright**, celui du gate `e2e`, avec les mêmes pages et le même serveur. L'extension du fichier de test choisit le lanceur, et tous
les tests d'un mutant passent par le même : un mutant qui désigne un test d'écran et un test du serveur est une erreur de forme, code 4, vue sans compiler. Le mutant se pose dans le code de l'écran, puis les pages se construisent. Un échec de Playwright ne dit pas lequel par son
code : une sélection vide rend 1 aussi [7]. Le gate lit donc son rapport JSON, qui donne l'état de chaque test [8] :

| Constat | Verdict |
|---|---|
| tous les tests désignés sont « passed » | survivant |
| au moins un est « failed », aucun n'est dans la dernière ligne | tué |
| les pages ne se construisent pas ; rapport absent ou illisible ; test absent du rapport ; tout autre état, dont « timedOut » | invalide |

Aucun test n'est rejoué après un échec. Une vérification qui attend un texte a son propre délai, distinct de celui du test [9] : un texte absent doit donc donner « failed »,
et non « timedOut ». C'est déduit de la documentation, pas essayé : l'autotest le prouve.

Codes du gate, ceux de Foyer : 0 vert ; 1 verdict contraire à la déclaration ; 2 orphelin ; 3 invalide ; 4 catalogue mal formé, « prévu » en retard compris ; 5 Docker absent.

### 4. Quand il se joue, et ce qui bloque

| Moment | Où | Ce qui se joue | Ce qu'un rouge bloque |
|---|---|---|---|
| **Chaque PR** | GitHub | la forme et les orphelins de tout le catalogue, sans compiler | la fusion |
| **Chaque PR qui touche une story** | le poste | les mutants de cette story ; et ceux d'une autre story, si un de leurs fichiers de tests ou leur ligne du catalogue a changé | la fusion : la PR porte le rapport, avec son commit, et qui relit le vérifie |
| **Avant une étiquette de version** | le poste | tout le catalogue, sur le commit étiqueté | l'étiquette. Un responsable et une date sont notés sous deux jours ouvrés |

- **Une story est touchée** quand la PR change une ligne d'un de ses mutants, ou ajoute sa ligne « Fait ».
- **Pourquoi une exception à la story touchée** : un test affaibli ne se voit pas autrement. Le code n'a pas changé, tous les tests sont verts, et le mutant d'une autre
  story survivrait jusqu'à la version. Un code changé, lui, garde ses tests, et un défaut qui ne s'y pose plus se voit sans compiler : orphelin.
- **GitHub ne joue aucun mutant.** Les PR n'y ont que les gates rapides. Le catalogue compte 464 mutants. À trois minutes l'un, durée supposée et pas mesurée, tout
  rejouer prend environ vingt-trois heures et quart. Un travail de GitHub s'arrête à six heures [6]. Le passage complet n'est donc pas planifié chaque semaine.
- **Une mise à jour** de Rust, de `Cargo.lock` ou de l'image de PostgreSQL passe les gates ordinaires. Elle ne rejoue pas le catalogue : le passage d'avant la version le fait.
- **Trente minutes au plus par passage sur une PR**, et rien n'est sauté en silence. Au-delà, le gate est rouge et nomme les mutants non joués. Relancé sur le même commit,
  il reprend où il s'est arrêté. Il n'est vert que quand tous sont joués. À trois minutes l'un, un passage en joue dix : une story qui en porte plus demande deux passages.
- **Le passage complet n'a pas cette limite.** Il reprend aussi après un arrêt, sur le même commit seulement. Un commit de plus le recommence : le code de la version est figé avant.
- **Ces durées sont des hypothèses.** Aucune mesure n'existe sans code. La première story qui joue dix mutants mesure la durée et corrige ces chiffres ici.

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
| écran : texte changé, que son test voit ; texte retiré ; texte changé que rien ne voit | tué, 0, deux fois ; survivant, 1 |
| écran : pages qui ne se construisent pas ; titre de test qui n'existe pas ; test sans fin | invalide, 3 |
| `avant` absent, puis présent deux fois | orphelin, 2 |
| « prévu » dont la story est faite | 4 |
| « prévu » sans `test_prevu` ; règle inconnue du modèle ; ligne « Fait » mal formée | 4 |
| note sans « Tue : », puis « Tue : » sans valeur | 4 |
| un test d'écran et un test du serveur pour le même mutant | 4 |
| six mutants pour une règle `R-` ; six pour une exigence `SEC`, une exigence `FR` ou un ADR | 0 ; 4 |
| passage arrêté puis relancé, sur le même commit, puis sur un autre | il reprend ; il recommence |
| « à placer » dans une PR, puis avant une étiquette, puis sur un mutant ancré | 0 et nommé, puis 4, puis 4 |
| faiblesse sans objet qu'un mutant cite, ou sans `finit_si` | 4 |
| test affaibli dans une PR, code inchangé | le mutant est rejoué, 1 |
| fichier remis après un mutant | la sélection est de nouveau verte |

### 6. Une faiblesse sans objet pour le projet

La veille de Foyer compare le catalogue à une liste de faiblesses (CWE). Certaines ne concernent pas KoproGo. Elles se disent dans
`tests/mutants/cwe-sans-objet.toml`, une entrée par faiblesse :

| Champ | Contenu |
|---|---|
| `cwe` | une seule, par exemple `CWE-601` |
| `raison` | le choix qui la rend sans objet, avec un lien vers l'ADR ou la règle |
| `decide_par`, `le` | le rôle et le jour |
| `finit_si` | le fait qui remet la question : « un programme externe est lancé » |

- **Sans objet ne veut pas dire couverte.** Le rapport la compte à part.
- **Refusée** si une exigence `SEC` porte cette faiblesse, si un mutant la cite, ou si un champ manque.
- **Relue** à chaque version, et par la PR qui rend vrai son `finit_si`.
- Une faiblesse tenue autrement que par un essai, par clippy ou par la compilation, n'est pas sans objet : elle reste dans le
  [plan, § 8](../conception/plan-vulnerabilites.md#8-mutants-et-faiblesses-connues).
- L'outil de Foyer ne lit pas encore ce fichier. Le lui apprendre est une demande à Foyer. D'ici là, la table du plan fait foi, et le fichier n'est pas créé.

## Alternatives écartées

| Option | Pour | Contre |
|---|---|---|
| cargo-mutants comme gate | rien à écrire ; sait se limiter à un diff [1] | ses défauts sont généraux : il ne dit pas quelle règle est tenue. Il reste un indicateur possible, jamais bloquant |
| Tout le catalogue à chaque PR | le plus sûr | une compilation par mutant : environ vingt-trois heures et quart, supposées |
| Tout le catalogue chaque semaine | un écart se voit entre deux versions | les mêmes vingt-trois heures et quart chaque semaine, plus qu'un travail de GitHub ne permet |
| Seulement avant une version | le moins cher | un test affaibli se découvre des semaines plus tard |
| Tous les mutants dans un seul programme, choisis au lancement | une seule compilation | du code de défaut dans le programme livré, ou deux programmes à garder égaux |
| « Story faite » lue sur GitHub | rien à écrire | le gate dépend du réseau et d'un état hors du dépôt |
| La valeur qui tue dans un champ à part | plus facile à lire par un outil | un écart de plus au format de Foyer, vide pour la plupart des mutants |
| Écran : les textes dans un fichier que le test Rust lit | un seul lanceur, rapide | il prouve que le texte existe, pas qu'il se montre : M-R-G17-42 survivrait, sa ligne cachée hors d'un litige en cours |
| Écran : Vitest | plus rapide qu'un navigateur | un outil de plus ; il ne voit pas ce qu'un vrai navigateur demande, comme le veut M-ADR-0064-1 |
| **Écran : Playwright, celui du gate `e2e` (retenu)** | voit ce que la personne voit ; aucun outil de plus au projet | second lanceur et second tableau de verdicts dans le gate ; plus lent, durée non mesurée |
| **Mutants de la story touchée et des tests changés en PR, tout avant une version (retenu)** | bloque là où le risque change ; rien de lourd sur GitHub | l'effet d'une dépendance ou d'un code partagé n'est vu qu'avant la version ; le rapport d'une PR se vérifie par une personne |

## Conséquences

- **Rien n'est joué aujourd'hui** : il n'y a pas de code. Tous les mutants naîtront « prévus » et ne couvrent rien.
- Une story de l'incrément 0 écrit le gate et son autotest. Avant elle, aucun contrôle automatique ne lit le catalogue.
- Chaque story qui tient une exigence ancre ses mutants dans la même PR. Cela fait partie de « fini ».
- cargo-nextest s'ajoute aux outils, à une version figée, dans l'image des gates seulement.
- La première story qui ancre un mutant d'écran a besoin du lanceur Playwright dans ce gate, avec les deux lignes d'écran de l'autotest. Un passage sans mutant d'écran
  ne construit pas les pages et n'ouvre pas de navigateur.
- La règle des mutants d'écran est décidée par délégation du PO. Cet ADR reste à signer.

## Sources

Lues le 2026-12-27, sauf les sources 6 à 9, le 2026-12-28.

1. cargo-mutants : [coût par mutant](https://github.com/sourcefrog/cargo-mutants/blob/main/book/src/shards.md) et
   [limite à un diff](https://github.com/sourcefrog/cargo-mutants/blob/main/book/src/pr-diff.md)
2. Cargo : [codes de sortie de `cargo test`](https://doc.rust-lang.org/cargo/commands/cargo-test.html)
3. nextest : [codes de sortie](https://docs.rs/nextest-metadata/latest/nextest_metadata/enum.NextestExitCode.html)
4. nextest : [choisir des tests](https://nexte.st/docs/filtersets/reference/)
5. nextest : [lancer les tests](https://nexte.st/docs/running/)
6. GitHub : [limites d'Actions](https://docs.github.com/en/actions/reference/limits)
7. Playwright : [sélection vide](https://github.com/microsoft/playwright/blob/main/packages/playwright/src/runner/tasks.ts)
8. Playwright : [états d'un test](https://github.com/microsoft/playwright/blob/main/docs/src/test-reporter-api/class-testresult.md) et
   [forme du rapport JSON](https://github.com/microsoft/playwright/blob/main/packages/playwright/types/testReporter.d.ts)
9. Playwright : [délais](https://github.com/microsoft/playwright/blob/main/docs/src/test-timeouts-js.md)
