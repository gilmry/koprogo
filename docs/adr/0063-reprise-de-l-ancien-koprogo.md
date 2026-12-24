# ADR 0063 : ce qu'on reprend de l'ancien KoproGo, et comment

- **Status**: Proposed (décidé dans son principe par @gilmry le 2026-12-24, texte à relire et à signer)
- **Date**: 2026-12-24
- **Track**: Software / Process
- **Authors**: @gilmry (décision) + Claude (rédaction)
- **Related**: #1046, #1173, [ADR 0062](0062-acp-souveraine-acces-par-qualite-ou-mandat.md),
  [ce que le mode YOLO nous a appris](../enseignement/mode-yolo.md)

## Contexte

L'ancien KoproGo est arrêté : son modèle plaçait l'organisation au centre, et ses tests
figeaient cette erreur. Il contient pourtant du travail utile, surtout ses 722 scénarios
de test écrits, qui décrivent des situations de copropriété.

Tout jeter perd ce travail. Le copier ramène l'erreur, car un scénario vert de l'ancien
produit peut prouver une règle fausse.

## Décision

### 1. L'ancien code est gardé, à part

La branche `legacy` et l'étiquette `legacy-2026-12-24` le conservent en entier. `main`
garde tout l'historique. Rien n'est corrigé ni déployé depuis `legacy`.

### 2. La 0.1.0 n'ouvre pas `legacy`

Elle part de la loi, du modèle et du PRD. Aucun fichier, scénario ou schéma n'en vient.

### 3. À partir de la deuxième release, on consulte une issue à la fois

1. Une issue neuve décrit un besoin. Elle cite l'issue `legacy` qui la justifie, s'il y
   en a une.
2. On regarde comment l'ancien produit traitait ce point, scénarios d'abord.
3. On classe chaque scénario :

| Verdict | Quand | Suite |
|---|---|---|
| **Garder l'intention** | la situation est réelle et une règle du modèle la couvre | un scénario neuf, qui passe par le cas d'usage |
| **Compléter le modèle** | la situation est réelle, mais aucune règle ne la couvre | la règle d'abord, avec son article ou sa décision, puis le scénario |
| **Écarter** | il prouve l'organisation, un détail technique ou une règle fausse | une ligne dans l'issue dit pourquoi |

4. L'issue note le chemin du fichier consulté et ce qu'on en a tiré.

### 4. Rien ne se copie

Le texte d'un scénario se réécrit avec les mots du modèle, et le test est rouge avant le
code. Un scénario repris vise l'ACP et un titre, jamais une organisation.

### 5. Les anciennes décisions ne s'appliquent plus

Les ADR 0001 à 0061 restent sur `legacy`. Celles qui restent justes se réécrivent et se
signent à neuf, avec l'architecture.

## Conséquences

- La 0.1.0 peut redécouvrir un cas que l'ancien produit connaissait. C'est accepté : la
  loi et le terrain passent avant lui.
- Toutes les issues ouvertes de l'ancien produit seront triées, étiquetées `legacy` et
  fermées. Aucune n'est transférée telle quelle.
- `legacy` garde ses défauts connus. Son README dit de ne pas la déployer.

## Alternatives écartées

- **Corriger l'ancien code.** Le défaut est au centre du modèle : il touche le schéma,
  les routes, l'accès et les tests à la fois.
- **Reprendre les scénarios d'abord, le code ensuite.** Ils portent le même modèle.
- **Un dépôt neuf.** Il cacherait l'erreur et couperait les liens vers les issues.
- **Tout oublier.** Les situations décrites viennent en partie du terrain.
