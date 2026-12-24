# Contribuer à KoproGo

Le projet est en conception. Aujourd'hui, l'aide la plus utile porte sur les règles et
le terrain, pas sur le code.

## Dire ce qui ne va pas

- **Une règle vous semble fausse ?** Ouvrez une issue avec le numéro de la règle dans le
  [modèle](docs/domaine/modele-de-domaine.md) et l'article de loi.
- **Une situation réelle manque ?** Racontez-la dans une
  [discussion](https://github.com/gilmry/koprogo/discussions), sans nom, adresse ni
  document d'une vraie copropriété.
- **Une faille ?** Jamais en public : [SECURITY.md](SECURITY.md).

Une issue neuve décrit un besoin. Si elle reprend un sujet de l'ancien KoproGo, elle cite
l'issue `legacy` concernée.

## Proposer un changement

1. Partez de `main`, sur une branche `story/<numéro de l'issue>`.
2. Lancez les contrôles. Il faut bash, git et Docker :

   ```bash
   bash harness/ci.sh
   ```

3. Nommez les commits `type(portée): titre`, 70 caractères au plus, avec `Refs: #issue`.
4. Signez-les (`git commit -s`) : vous certifiez pouvoir publier ce travail sous
   [AGPL-3.0](LICENSE).
5. Ouvrez une PR en brouillon et remplissez son modèle.

## Trois règles

- Le modèle d'abord, puis le test rouge, puis le code.
- Remettez le défaut après l'avoir corrigé : le test doit échouer.
- Données fictives seulement.

Le [code de conduite](CODE_OF_CONDUCT.md) s'applique partout.
