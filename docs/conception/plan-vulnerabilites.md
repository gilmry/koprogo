# Plan de gestion des vulnérabilités

- **Statut** : structure et part de l'architecte écrites le 2026-12-27. **Le reste est à remplir** : chaque partie nomme sa persona
- **Attendu avant** : la première recette
- **Modèle** : `bmad/livrables/plan-vulnerabilites.template.md` du dépôt Foyer
- **Voir aussi** : [architecture](architecture.md), [sécurité](securite.md), [SECURITY.md](../../SECURITY.md),
  [ADR 0072](../adr/0072-mutants-declares.md)

Les gates trouvent les failles. Ce plan dit qui décide, dans quel délai, et comment on le dit. **Le dépôt est public** : aucune faille ouverte ne se décrit ici.

## 1. Périmètre

*Rempli par l'architecte. Aucun code n'existe : cette liste est celle qui est prévue, pas une mesure. Le squelette la remplacera par la liste produite par le gate `plancher`.*

### Ce que KoproGo livre, et doit surveiller

| Composant | D'où il vient | Ce qui le fige | Incrément |
|---|---|---|---|
| Programme Rust : domaine, cas d'usage, routes | ce dépôt | le commit | 0 |
| Dépendances Rust : actix-web, sqlx, et ce qu'elles tirent | `kit-actix` à la révision notée dans `PROJET.md`, puis ce dépôt | `Cargo.lock` | 0 |
| Chiffrement, mots de passe, jetons : dépendances Rust à part, car une faille y touche des secrets | `kit-actix` | `Cargo.lock` | 0 |
| Kongruenz, pour la preuve signée ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md)) | son dépôt | `Cargo.lock`, à une révision | 0 |
| Écrans : Astro, Svelte et leurs outils de construction, dont une part finit dans la page | `kit-actix` | le verrou npm | 0 |
| Migrations SQL : politiques de lignes, déclencheurs, droits des comptes | ce dépôt | le commit | 0 |
| Image livrée à Sluis : programme et système de base | ce dépôt | l'empreinte de l'image ([ADR 0071](../adr/0071-livraison-a-sluis.md)) | 0 |
| Chaîne de construction : version de Rust, images des gates, actions GitHub | ce dépôt | version ou empreinte écrite | déjà |
| Outils des gates : bibliothèques Python du gate `conception`, bientôt cargo-nextest | ce dépôt | version et empreinte | déjà |

### Ce que KoproGo utilise, et que Sluis tient

| Composant | Ce que KoproGo en attend | Qui corrige |
|---|---|---|
| Les deux bases PostgreSQL | une version encore corrigée par ses auteurs | Sluis |
| Le coffre des clés, le stockage des pièces, le relais de courriel | de même | Sluis |
| L'entrée HTTPS, le système et les machines | de même | Sluis |

KoproGo dit à Sluis quelles versions il a éprouvées. Une faille chez un voisin qui oblige à changer KoproGo entre dans ce plan.

**Hors périmètre** : la branche `legacy`, archivée et jamais corrigée ([SECURITY.md](../../SECURITY.md)) ; les postes des utilisateurs.

**Responsable** : la personne qui maintient KoproGo. Elle est seule. **À remplir par l'architecte sécurité** : la personne qui la remplace, ou ce qui compense.

## 2. Identifier

*Dépendances, image et secrets : rempli par l'architecte. Le reste est à remplir.*

| Source | Moyen | Quand | État |
|---|---|---|---|
| Dépendances Rust et npm | gate `plancher` : liste des composants et recherche de failles, par Trivy, depuis les verrous [1] | chaque PR | prévu, squelette |
| Provenance, licences, dépendances Rust retirées ou abandonnées | cargo-deny : `sources`, `licenses`, `bans`, `advisories` [3] | chaque PR, et chaque semaine | prévu, squelette |
| Nouvelles failles sans aucun commit | alertes et PR de sécurité de Dependabot, pour Cargo et npm [4] | en continu | actif pour les actions GitHub et Python ; Cargo et npm s'ajoutent avec leurs verrous |
| Image livrée | Trivy sur l'image construite | chaque image, puis chaque semaine sur la dernière livrée | prévu, squelette |
| Secrets | gate `secrets` | chaque PR | **déjà** |
| Exigences dont la preuve manque | gate `mutants` ([ADR 0072](../adr/0072-mutants-declares.md)) | PR, semaine, version | décidé, à écrire |
| Code | *à remplir par AppSec* | | |
| Produit qui tourne | *à remplir par le Pentester* | | |
| Faiblesses connues (CWE) reliées aux exigences | *à remplir par le Veilleur mutants* | | |
| Signalement d'une personne | [SECURITY.md](../../SECURITY.md) | à réception | **déjà** |

- **Une analyse par semaine, même sans commit.** Une faille publiée ne prévient pas le dépôt.
- Dependabot ne propose pas de PR **de sécurité** pour les images Docker, seulement de version [4]. L'image dépend donc du passage hebdomadaire de Trivy.
- Pas de cargo-audit en plus : il ne lit que `Cargo.lock` et une base d'avis [2], ce que Trivy et cargo-deny font déjà. Pour Rust, Trivy lit la
  base OSV de crates.io [5].

### Règles pour une dépendance

1. **Figée** : par un verrou, une version ou une empreinte. Le verrou part avec le commit, et la construction refuse de le changer.
2. **Justifiée** : une dépendance neuve dit dans sa PR à quoi elle sert et ce qu'elle tire avec elle.
3. **D'une source connue** : crates.io et le dépôt de Kongruenz, rien d'autre sans décision.
4. **Retirée** quand plus rien ne l'appelle. Le second adaptateur du kit part dès le squelette ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md)).
5. **Une faille grave connue bloque la livraison** (SEC-026). Seule sortie : une acceptation écrite, avec une date.

## 3. Analyser et évaluer

*À remplir par l'architecte sécurité, avec AppSec.* Trois questions, dans cet ordre : le code en cause est-il appelé ici ? D'où peut-on l'atteindre ? Est-ce déjà exploité ?

Attendu : l'échelle retenue, ce qui monte d'un cran, où la décision s'écrit sans décrire une faille ouverte.

## 4. Atténuer

*À remplir par l'architecte sécurité.* [SECURITY.md](../../SECURITY.md) promet déjà des délais : critique, 7 jours ; haute, 30 ; moyenne, 90 ; basse, à la revue suivante.
Ce plan ne peut pas être moins strict.

Part de l'architecte : une dépendance se corrige par son verrou, une image par une nouvelle construction. Si l'auteur n'a rien publié, on retire la fonction, on
remplace la dépendance, ou on accepte par écrit avec une date.

## 5. Communiquer

*À remplir par l'architecte sécurité* : les ACP et l'exploitant à prévenir, par qui, et les obligations légales, avec l'ASBL.

## 6. Divulgation coordonnée

La partie publique est [SECURITY.md](../../SECURITY.md). *À relire par le Pentester* : canal, délais, recours.

## 7. Automatiser

*À remplir par AppSec* : le suivi des délais et des acceptations à revoir.

## 8. Mutants et faiblesses connues

*À remplir par le Veilleur mutants* : la couverture par exigence, une fois le catalogue écrit. Un mutant prévu, non joué ou survivant ne couvre rien.

## Sources

Lues le 2026-12-27.

1. Trivy : [Rust](https://trivy.dev/docs/latest/guide/coverage/language/rust/)
2. RustSec : [cargo-audit](https://github.com/rustsec/rustsec/blob/main/cargo-audit/README.md)
3. cargo-deny : [les contrôles](https://embarkstudios.github.io/cargo-deny/checks/index.html)
4. GitHub : [ce que Dependabot sait lire](https://docs.github.com/en/code-security/dependabot/ecosystems-supported-by-dependabot/supported-ecosystems-and-repositories)
5. Trivy : [sources des failles](https://trivy.dev/docs/latest/guide/scanner/vulnerability/)
