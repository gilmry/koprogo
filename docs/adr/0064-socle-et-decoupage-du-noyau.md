# ADR 0064 : un seul programme, sur le kit Rust de Foyer

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  L'amendement du même jour est décidé par délégation, sauf D4 et D13, acceptées par le PO. Le PO l'a accepté le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le second et le troisième amendement, du 2026-12-27, sont décidés par délégation
- **Date**: 2026-12-24
- **Track**: Software
- **Related**: #1046, [architecture](../conception/architecture.md), [PRD](../conception/prd.md) § 5, § 7 et § 10

## Contexte

KoproGo repart sans code. Foyer fournit `kit-actix`, un squelette Rust complet : couches
séparées, contrat contrôlé, identité, chiffrement par personne et gates. Lu le 2026-12-24 à la
révision `dc4aa91`, il n'a **ni séparation par ligne en base, ni second facteur**.

La cible est petite : une centaine d'ACP de moins de vingt lots, 128 Mo au repos.

## Décision

1. **On part de `kit-actix`**, à une révision notée dans `PROJET.md` : actix-web, PostgreSQL,
   Astro et Svelte. Le domaine d'exemple est retiré à la première story.
2. **SQL écrit à la main avec `sqlx`**, sans ORM. Les règles d'accès et d'immutabilité vivent
   aussi dans la base : on doit lire exactement ce qui lui est demandé. Le second adaptateur
   du kit (`sea-orm`) est retiré.
3. **Un programme, un crate, cinq modules** : `titres`, `statuts`, `assemblee`, `comptes`,
   `dossier`. Chacun a sa part dans `domain`, `application`, `adapter` et `http`.
4. **Les dépendances entre modules vont dans un seul sens**, contrôlé par un gate :

   ```
   comptes ──► assemblee ──► statuts ──► titres
   dossier ──► les quatre autres, en lecture
   ```

   L'assemblée ne connaît pas les comptes. Un budget voté est pour elle une décision comme une
   autre, que les comptes viennent lire.
5. **Une brique future dépend du noyau, jamais l'inverse** (K1). Le même gate le vérifie.
6. **Ce qui manque au kit et sert à d'autres** (second facteur, séparation par ligne) est proposé
   à Foyer après avoir servi ici, pas avant.

## Alternatives écartées

- **Plusieurs services.** Une validation touche l'acte, la preuve et l'annonce. Les séparer
  casse la transaction unique, pour une charge qui n'existe pas.
- **Un crate par module.** La frontière serait plus dure, mais les gates du kit attendent un seul
  crate. À reprendre si le gate de sens des dépendances ne suffit pas.
- **Bâtir comme un module de Kongruenz.** KoproGo dépendrait alors de tout son cadre. On n'en
  prend que la preuve ([ADR 0067](0067-preuve-signee-par-kongruenz.md)).

## Conséquences

- La première story pose le squelette et ses gates, sans aucune règle métier.
- Une mise à jour du kit se fait à la main, révision par révision.
- Réversible tant qu'aucune donnée réelle n'existe. Ensuite, changer de base coûte une migration.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Ce qui suit le complète, **par délégation du PO** pour les choix
techniques.

1. **Le litige et le jugement vont dans `assemblee`**, pas dans `dossier`. Les comptes doivent lire l'issue d'un
   procès pour dispenser qui l'a gagné (C14), et `comptes` ne dépend pas de `dossier`. Le jugement produit les
   effets d'une décision (A7) : il est donc à côté d'elle.
2. **`dossier` lit les quatre autres, et leur demande deux actes** pour une vente : le décompte à `comptes` (C8,
   C13), le nouveau titulaire à `statuts`, une fois confirmé. Chaque module écrit ses actes. Le sens ne change
   pas : aucun des quatre ne connaît `dossier`.
3. **`PieceId` et `Avis` deviennent communs.** Tous les modules citent une pièce et annoncent quelque chose. Sans
   cela, chacun dépendrait de `dossier`, et le schéma tournerait en rond.
4. **Le service d'accès est au-dessus des modules.** Il lit les titres, et l'assemblée pour savoir qui a convoqué
   (M21). `titres` ne dépend donc pas d'`assemblee`.

Le PO a décidé que l'administratrice inscrit un jugement (D13) et confirme le titulaire après une vente (D4). Ces
deux décisions ont montré les points 1 et 2.

## Second amendement du 2026-12-27

Décidé **par délégation du PO**. Il ne change pas la décision signée.

1. **Les documents se fabriquent dans le serveur**, par une bibliothèque Rust. Aucun programme externe n'est lancé, aucune commande n'est composée,
   aucune ressource distante n'est lue. Candidats : [Typst](https://docs.rs/typst) pour le PDF, [rust_xlsxwriter](https://docs.rs/rust_xlsxwriter) pour le
   tableur. La story qui fait le premier document les essaie, et note le choix ici.
2. **Un texte reçu entre comme une donnée**, jamais comme du code du modèle de document, ni comme une formule.
3. **`unsafe` est interdit** dans tout le code de KoproGo : `unsafe_code = "forbid"`, qu'aucun fichier ne peut lever [1]. Le code repris du kit suit la même
   règle : effacer un secret de la mémoire passe par [zeroize](https://docs.rs/zeroize). Si une exception devient nécessaire, la règle passe à `deny`,
   avec une seule exception, sa raison à côté, et un amendement ici.
4. **Trois outils lisent le code.** clippy bloque pour les règles de [codage sûr](../conception/preuves-securite.md#5-règles-de-codage-sûr), le reste montre.
   Opengrep joue les règles locales du dépôt et bloque : `--error` le fait sortir en erreur [2]. CodeQL lit le Rust [3] et montre, sans bloquer.
5. **Une demande lente est coupée**, 408 : cinq secondes pour les en-têtes, trente pour un corps, trois cents pour une pièce [hypothèse à valider]. Le premier
   délai est `client_request_timeout` d'actix-web, qui ne couvre que les en-têtes [4]. Il s'écrit en toutes lettres. Les deux autres s'écrivent
   dans la lecture du corps.

| Avec quoi fabriquer un document ? | Pour | Contre |
|---|---|---|
| Un programme externe lancé par le serveur | outils connus, rendu riche | une commande à composer, un programme de plus à surveiller et à livrer |
| Un navigateur sans écran | le même rendu que l'écran | lourd en mémoire ; peut charger une adresse |
| **Une bibliothèque Rust, dans le serveur (retenu)** | rien à lancer, une seule image | rendu à essayer ; dépendances de plus à suivre |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Un nom de fournisseur qui a la forme d'une formule, puis d'une instruction du modèle de document | le texte tel quel | écrire la cellule comme une formule ; coller le texte dans le modèle |
| Un bloc `unsafe` dans un module | `lint` rouge | remettre `allow` |
| En-têtes, puis corps, envoyés trop lentement | 408, et une autre demande est servie pendant ce temps | retirer le délai du corps |

Sources, lues le 2026-12-27 : [1] [niveaux de rustc](https://doc.rust-lang.org/rustc/lints/levels.html) ;
[2] [Opengrep](https://github.com/opengrep/opengrep) ;
[3] [langages de CodeQL](https://codeql.github.com/docs/codeql-overview/supported-languages-and-frameworks/) ;
[4] [`HttpServer` d'actix-web 4.11](https://docs.rs/actix-web/4.11.0/actix_web/struct.HttpServer.html).
**Pas vérifié** : ce que le support de Rust par Opengrep couvre au juste ; si actix-web a un réglage pour le délai du corps.

## Troisième amendement du 2026-12-27

Décidé **par délégation du PO**. Il suit la [fiche de conformité](../conception/conformite.md), M2 et M7.

1. **Licence** : `AGPL-3.0-only`, écrite ainsi dans le contrat, l'architecture et les ADR. Le choix de la version seule reste à confirmer par le PO (V-1).
2. **Page « à propos »** : statique, construite avec l'écran, sans route d'API. Elle donne la version qui tourne et un lien vers le code de ce commit exact.
   Sans commit connu, la construction de l'image échoue.
3. **Licences tierces** : un fichier, textes compris, est livré dans l'image et lié à la page. `kit-actix` est sous MIT : sa mention y est.
4. **Un gate `licences`** refuse une licence hors de la liste admise. Pour Rust, cargo-deny refuse par défaut ce qui n'est pas dans la liste [1], et cargo-about
   écrit le fichier avec le texte de chaque licence [2]. Pour l'écran, l'outil se choisit et s'éprouve dans la story qui écrit le gate.

| Comment donner la version qui tourne ? | Pour | Contre |
|---|---|---|
| Une route d'API | toujours celle du serveur | une route de plus, publique |
| Un numéro écrit à la main | simple | faux dès le premier oubli |
| **Le commit, posé à la construction de l'image (retenu)** | exact, aucune route | écran et serveur doivent sortir de la même image |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Image construite d'un commit | la page montre ce commit, et le lien mène à lui | un lien vers la branche |
| Construction sans commit | échec | écrire « inconnu » |
| Dépendance ajoutée sous une licence hors de la liste | `licences` rouge | tout admettre |
| Dépendance ajoutée, fichier non refait | `licences` rouge | ne pas comparer |

Sources, lues le 2026-12-27 : [1] [cargo-deny, `allow`](https://github.com/embarkstudios/cargo-deny/blob/main/docs/src/checks/licenses/cfg.md) ;
[2] [cargo-about](https://github.com/embarkstudios/cargo-about/blob/main/docs/src/cli/generate/output.md).
