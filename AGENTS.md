# AGENTS.md : travailler sur KoproGo

Lisez d'abord [PROJET.md](PROJET.md) : il dit l'étape en cours et ce qui attend le PO.

## Le modèle

- **L'ACP est la seule frontière.** Toute donnée de copropriété lui appartient.
- On y accède par un **titre** : qualité, mandat ou délégation. Le cas d'usage reçoit cet
  accès dans sa signature.
- Le mot « organisation » n'existe pas dans le produit. Aucune offre payante, aucun SaaS.
- Un acte validé ne se modifie jamais. On l'annule ou on le remplace.
- Les règles sont dans le [modèle de domaine](docs/domaine/modele-de-domaine.md). Un défaut
  de règle se corrige là d'abord, puis dans le PRD, le contrat et le test.

## L'ordre

Phase A : aucun code avant des stories reprises, une validation croisée PASS et l'accord du PO. L'infrastructure est
hors du dépôt, chez Sluis.

**N'ouvrez pas la branche `legacy` pour la 0.1.0**
([ADR 0063](docs/adr/0063-reprise-de-l-ancien-koprogo.md)).

## Gates

```bash
bash harness/ci.sh
```

| Gate | Ce qu'il prouve |
|---|---|
| `secrets` | aucun secret dans les fichiers ; un secret planté est vu |
| `conception` | contrat valide, exemples conformes, champs inconnus refusés, 80 points d'API au plus ; chaque règle suivie jusqu'à une exigence, quatre classes de tests et un point d'API ; chaque exigence et chaque point d'API a sa story ; chaque point d'API a sa ligne dans la matrice des rôles ; douze parcours se déroulent sur le contrat et la matrice, chacun n'envoyant que ce qu'il a reçu ; les calculs des exemples sont refaits ; aucun lien interne cassé |

## Règles de l'agent

- Test rouge d'abord. Quatre classes par story : `@happy`, `@negative`, `@edge`,
  `@security`. N'affaiblissez jamais un test pour qu'il passe.
- Ne dites « vert » que pour ce que vous avez lancé, avec le commit. Dites aussi ce que
  vous n'avez pas lancé.
- Distinguez ce que le PO a validé de ce qui est « décidé par délégation du PO ». Un droit
  nouveau revient au PO.
- Une personne décide des issues, des fusions, des suppressions, des publications et de
  tout ce qui touche à la production ([règles critiques](.claude/rules/CRITICAL.md)).
- Une faille se signale au PO en privé. Le dépôt est public.
- Le travail d'agent se note dans [`docs/agent-activity/`](docs/agent-activity/README.md).
