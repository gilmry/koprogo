# KoproGo

Le jumeau numérique de l'association des copropriétaires (ACP) belge : ce que le Code
civil dit d'elle, l'application le sait, l'applique et le prouve.

> [!IMPORTANT]
> **KoproGo repart de zéro depuis le 24 décembre 2026.** Il n'y a pas encore
> d'application à installer : le projet est en conception. L'ancien code est conservé sur
> la branche [`legacy`](https://github.com/gilmry/koprogo/tree/legacy). Il ne doit pas
> être déployé. [Pourquoi nous recommençons](docs/enseignement/mode-yolo.md).

## Ce que ce sera

- **L'ACP est souveraine.** Ses données lui appartiennent. Le syndic, le comptable et les
  autres sont ses mandataires : ils passent, le dossier reste.
- **On accède à une ACP par un titre** : on y est copropriétaire, on y exerce une fonction
  ou on a reçu un mandat. Sans titre, on ne voit rien.
- **Pour les syndics bénévoles et professionnels**, avec les mêmes règles.
- **Un logiciel libre, pas un service vendu.** Aucune offre payante.

La première version vise les ACP de **moins de vingt lots**. La suite est dans la
[feuille de route](ROADMAP.md).

## Où en est-on

| Document | À lire pour |
|---|---|
| [Product brief](docs/conception/product-brief.md) | comprendre le produit et ses limites |
| [PRD de la 0.1.0](docs/conception/prd.md) | connaître chaque exigence et ses tests |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | lire les règles, article par article |
| [Registre des normes](docs/domaine/normes.md) | savoir quels textes ont été lus, et quand |
| [Contrat d'API](openapi/koprogo.openapi.json) | voir ce que l'application saura faire |
| [Décisions d'architecture](docs/adr/README.md) | savoir ce qui est décidé, et pourquoi |
| [État du projet](PROJET.md) | connaître l'étape en cours et ce qui attend une décision |

Aucun juriste n'a encore relu les règles. Elles ne remplacent pas un avis juridique.

## Fabriqué avec

KoproGo est un produit de la méthode [Foyer](https://github.com/gilmry/foyer). Son
infrastructure est gérée par Sluis, hors de ce dépôt.

## Participer

Les règles sont dans [CONTRIBUTING.md](CONTRIBUTING.md). Vous êtes syndic, bénévole ou
professionnel, copropriétaire, juriste ou comptable ? Votre expérience du terrain est ce
qui nous manque le plus : [ouvrez une discussion](https://github.com/gilmry/koprogo/discussions).

Une faille ? Ne l'écrivez pas en public, suivez [SECURITY.md](SECURITY.md).

Licence : [AGPL-3.0](LICENSE).
