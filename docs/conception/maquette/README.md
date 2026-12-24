# La maquette de KoproGo

Une maquette à essayer sur un téléphone. Données fictives, aucun logiciel derrière : un simulateur, dans le navigateur,
répond aux vraies routes du contrat d'API.

Le résultat est dans [`site-vitrine/`](../../../site-vitrine/vitrine/index.html). Ce dossier-ci contient de quoi le refaire.

## La voir

Le site est statique, mais il se lit par HTTP, pas en ouvrant le fichier :

```bash
python3 -m http.server -d site-vitrine 8000   # puis http://localhost:8000/vitrine/
```

## La refaire

Il faut bash, git et Docker. Les étapes 2 à 4 demandent aussi node, Playwright (`NODE_PATH`) et un navigateur (`CHROME`).
Playwright n'est pas encore dans un conteneur : ces étapes ne sont donc pas dans `harness/ci.sh`.

| Étape | Commande | Ce qu'elle prouve |
|---|---|---|
| 1 | `bash construire.sh` | chaque situation écrite à la main obéit au schéma de sa route ; la copie du contrat est identique |
| 2 | `node derouler.js dist/captures` | les douze parcours vont au bout à 360 et 1280 px, sans erreur, débordement, champ sans nom ni contraste sous AA |
| 3 | `bash prism.sh dist/captures/journal.json` | un simulateur écrit par d'autres accepte et refuse les mêmes formes |
| 4 | `bash filmer.sh` | les films viennent du même joueur que le test |
| 5 | `bash vitrine.sh dist/captures/journal.json` | couverture des opérations, évolution du contrat, pages |
| 6 | `node pages.js` | les pages de la vitrine, sous un sous-chemin : liens, lecture des films, clavier |

La vidéo du pivot et son affiche sont dans `pivot/`, à côté de `vitrine/`, et viennent de la publication. L'étape 6 les cite comme
non essayées. Pour les essayer aussi : `SITE=<dossier du site assemblé> node pages.js`, qui ne tolère alors aucun manque.

Pour une version 2 : ajouter une entrée à `versions.json`, écrire `evolution-v2.json`, et passer le nom du dossier aux scripts.

## Ce qui est écrit à la main

- **`situations.py`** : 231 réponses que les exemples du contrat ne montrent pas (autres personnes, autres dates, autres
  refus). Un champ inconnu du contrat fait échouer la construction.
- **`source/parcours.js`** : l'histoire. C'est elle qui choisit la réponse à donner. Ni l'écran ni le simulateur ne calculent
  une règle, une part, une majorité ou un droit.
- **Les droits** viennent de la [matrice des rôles](../matrice-des-roles.md). Cinq lignes en retard sur le modèle et le PRD
  sont complétées dans `construire.py` (`COMPLEMENTS`), et les routes sans ACP y sont nommées pour l'administratrice.
- **Le contenu des pièces** (factures, PV) est un dessin.
- **`commentaires.py`** et **`evolution-v1.json`** : les mots des films, et les raisons de chaque changement du contrat. Une
  raison inconnue s'affiche « raison à préciser ».

## Ce que la maquette ne prouve pas

- Personne ne l'a encore essayée. Ni vrai téléphone, ni lecteur d'écran.
- Rien n'est gardé : recharger la page recommence l'étape.
- Les règles restent à relire par un juriste et un comptable.
