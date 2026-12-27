# La maquette de KoproGo

Une maquette à essayer sur un téléphone. Données fictives, aucun logiciel derrière : un simulateur, dans le navigateur,
répond aux vraies routes du contrat d'API.

La version 1 est dans [`site-vitrine/`](../../../site-vitrine/vitrine/index.html). La version 2 est dans
[`site/vitrine/`](../../../site/vitrine/index.html), à côté de l'accueil du site. Ce dossier-ci contient de quoi les refaire.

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

La version 2 a ses propres outils, dans `v2/`. Seul `evolution.py` sert aux deux.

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

## La version 2

Elle est dans [`v2/`](v2/), et repart du contrat, pas des écrans de la version 1. La version 1 en ligne ne bouge pas.
Le socle et les cinq lots sont faits : accès, titres et administratrices ; acte de base, lots, vente et
correction ; assemblée, votes, procès-verbal et décisions ; ma part et comptes ; dossier, annonces, passation et mes données.
Les écrans suivent la conception du 26 décembre 2026.

| Commande, dans `v2/` | Ce qu'elle fait |
|---|---|
| `python3 -B construire.py <site>` | vérifie chaque réponse contre le contrat, puis écrit le site |
| `node jouer.js <site>` | reconstruit le site, joue chaque écran, chaque geste et chaque refus à 360 et 1280 px, et écrit `joue.json` (environ une demi-heure ; `--sans-refus` ou `--scene <id>,<id>` pour aller vite, sans trace) |
| `python3 -B couverture.py [--lot 5]` | compare `joue.json` au contrat, à la matrice, aux parcours et aux stories ; liste chaque trou |
| `node navigation.js <site>` | va partout par les seuls liens : chaque écran s'atteint depuis « Mon compte », mène ailleurs, et chaque parcours se suit du premier au dernier écran ; `--defaut lien`, `vue` ou `impasse` plante un défaut, et doit le faire rougir |
| `python3 -B -m unittest test_couverture` | retire une chose à la fois et vérifie que le contrôle rougit |
| `node captures.js <site> <dossier> 360 <scène>…` | prend l'écran entier, sans la consigne de la maquette ; `<scène>+@<geste>` ouvre un formulaire, `<scène>+<geste>` l'envoie, `<scène>+!<bouton>` clique un bouton, `<scène>+=<geste>\|<champ>\|<valeur>` corrige un champ |
| `bash filmer.sh <site> <dossier> [parcours…]` | joue un parcours, et s'arrête au premier défaut ; écrit le film, son image et son commentaire (environ une minute et demie par film) |
| `python3 -B vitrine.py <site> <dossier vitrine> 940/940` | écrit les pages de la version 2, l'évolution du contrat (`../evolution-v2.json`), et la fiche de l'accueil |
| `node pages.js <site assemblé> [captures]` | va de lien en lien à 360 et 1280 px, lit les douze films, essaie les douze boutons ; `--defaut lien`, `large` ou `film` doit le faire rougir |

Les mots des films sont dans `films.js`. Une phrase au plus par geste, un refus quand le parcours en a un, une variante au plus.

`couverture.py` sans `--lot` contrôle tout. Il refuse aussi une trace plus vieille que les écrans.

`navigation.js` admet trois entrées de l'extérieur : la première page, la connexion et un lien reçu par courriel. Il lit les liens
de l'écran dessiné ; il ne clique vraiment que le menu et « Suite ». Il ne passe pas par les écrans « panne » et « refus ». Il ne dit
pas si une personne trouve son chemin.
L'ordre des écrans d'un parcours est écrit à la main, dans `source/scenes5.js`, d'après `parcours.json`.

`construire.py` refuse aussi des comptes inégaux (ce que l'ACP a, et à quoi c'est destiné) et un solde de « Ma part » qui n'est pas
la somme de ses lignes. Ces montants sont écrits à la main : l'écran ne les calcule pas à la place du serveur.

Quatre limites. Une story est comptée par écran, pas clause par clause. Une branche ou une story portée par plusieurs scènes
reste verte tant qu'il en reste une : retirer « convocation trop tardive » n'a rien fait rougir. Les réponses sont choisies
par la scène : la saisie n'est pas vérifiée. Un refus provoqué par le menu de la maquette peut s'afficher chez une personne
qui ne le recevrait pas.

Le gate `maquette` de `harness/ci.sh` joue `test_couverture` et `couverture.py` à chaque passage, et il est obligatoire : un contrat,
une story ou un écran qui bouge sans une trace neuve le fait rougir. `jouer.js`, `navigation.js` et les films demandent un navigateur :
ils se lancent à la main.

## Ce que la maquette ne prouve pas

- Personne ne l'a encore essayée. Ni vrai téléphone, ni lecteur d'écran.
- Rien n'est gardé : recharger la page recommence l'étape.
- Les règles restent à relire par un juriste et un comptable.
