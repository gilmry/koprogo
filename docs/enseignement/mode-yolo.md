# Ce que le mode YOLO nous a appris

Le premier KoproGo a été écrit très vite, avec des agents d'IA, sans modèle du domaine
signé. Nous l'arrêtons et nous recommençons. **C'était notre erreur, pas celle de
l'outil.** Voici ce qui s'est passé, pour que d'autres l'évitent.

## Ce qui avait l'air d'aller bien

Les chiffres étaient flatteurs. Relevés sur l'état archivé, l'étiquette
[`legacy-2026-12-24`](https://github.com/gilmry/koprogo/tree/legacy-2026-12-24) :

| Ce qu'on comptait | Combien |
|---|---|
| Commits | 2 635 |
| Routes d'API | 626 |
| Scénarios de test écrits | 722 |

## Ce que ces chiffres cachaient

- Sur 30 obligations légales suivies, **19 n'étaient appelées par aucun parcours** du
  produit.
- Le quorum et des majorités d'assemblée étaient faux.
- Une revue a trouvé [88 constats](https://github.com/gilmry/koprogo/issues/1173), dont 7
  critiques.
- Aucune version n'avait été publiée.

## L'erreur d'origine

Le code a commencé par l'immeuble et l'« organisation », le 22 octobre 2025, comme pour
un logiciel vendu à des entreprises. L'ACP, la personne morale que la loi place au
centre, est arrivée le 25 mai 2026. Le mandat du syndic, le 2 septembre 2026, sans table
pour le garder.

L'isolement des données suivait donc le client du logiciel, pas la copropriété : 137
filtres de requête portaient sur l'organisation, 16 sur l'ACP. Le contrôle d'accès
s'ajoutait au cas par cas, et s'oubliait de même.

## Pourquoi les tests n'ont rien vu

Un test vérifie que le code fait ce qu'on lui demande. Si la demande est fausse, il
**fige l'erreur**. Les consignes données aux agents réclamaient une organisation sur
chaque table : ils l'ont écrite, puis testée, partout.

Un agent rapide sur un mauvais modèle produit vite beaucoup de mauvais code. Ajouter des
tests, des contrôles et des relectures n'y change rien.

## Ce que nous faisons maintenant

| Avant | Maintenant |
|---|---|
| Le code d'abord | Aucune ligne avant un modèle signé |
| L'organisation cloisonne | L'ACP est la seule frontière |
| L'accès contrôlé au cas par cas | L'accès est dans la signature du cas d'usage : l'oublier ne compile pas |
| La loi recopiée de mémoire | Chaque règle cite l'article lu à la source, et sa date |
| On compte les tests | On compte les règles prouvées par un parcours réel |
| On corrige le symptôme | On corrige d'abord le modèle |
| Tout avance de front | Le noyau légal, puis une brique à la fois |

## Si vous construisez avec des agents

1. Demandez-vous qui possède les données. Écrivez la réponse avant tout le reste.
2. Faites signer les règles par quelqu'un qui connaît le métier.
3. Méfiez-vous d'un tableau de bord vert. Demandez quelle règle de la vie réelle chaque
   test prouve.
4. Relisez ce que vous dites à l'agent autant que ce qu'il écrit.
5. Quand le modèle est faux, arrêtez-vous tôt. Nous avons mis quatorze mois.

L'ancien code reste [consultable](https://github.com/gilmry/koprogo/tree/legacy) pour
apprendre. **Ne le déployez pas** : ses défauts connus ne seront pas corrigés.
