# ADR 0071 : KoproGo livre une image, Sluis l'exploite

- **Status**: Accepted, signé par @gilmry le 2026-12-24. Amendé le même jour, voir en fin de page
- **Date**: 2026-12-24
- **Irréversible** : le lien entre branches et environnements, une fois un environnement réel ouvert
- **Track**: Infrastructure
- **Related**: #1046, [PRD](../conception/prd.md) § 7 et § 11, [Sluis](https://github.com/gilmry/sluis)
  ADR-045 et ADR-048

## Contexte

L'infrastructure est hors du produit. Mais le contrat de Sluis (version 2) attend dans le dépôt qu'il
déploie un dossier `deploiement/`, avec des manifestes par cellule. Il faut dire où vit ce dossier.

## Décision

1. **Ce que KoproGo livre** : une image unique, sans outil superflu, désignée par son empreinte. Elle
   contient le serveur, l'écran, `migrate` et la commande d'administration.
2. **Ce qu'elle attend**, décrit dans un seul fichier du dépôt :

   | Besoin | Forme |
   |---|---|
   | Configuration | variables d'environnement. Une variable absente empêche le démarrage et est nommée |
   | Migrations | `migrate up`, étape séparée, avec le compte propriétaire. Le serveur n'en joue aucune |
   | Santé | « vivant » et « prêt ». Le second vérifie la base et la version du schéma |
   | Voisins | deux bases PostgreSQL, un coffre OpenBao, un stockage S3, un relais SMTP |
   | Journaux | une ligne JSON par fait, sur la sortie standard |

3. **Le dossier `deploiement/` vit dans un dépôt de déploiement à part**, tenu avec Sluis. Ce dépôt-ci
   n'a ni manifeste, ni adresse, ni secret, même chiffré.
4. **Branches et environnements** :

   | Dans Git | Donne | Accord |
   |---|---|---|
   | une PR | des gates, aucun environnement | aucun |
   | `main` | une image, puis la recette sur données fictives | première ouverture : le PO |
   | une étiquette `vX.Y.Z` | la **même** image en production | le PO, à chaque fois |

5. **Revenir en arrière** : une migration reste compatible avec la version précédente. On remet
   l'image d'avant, sans défaire la base.
6. **En local**, une commande lance tout avec des voisins de test. Bash, git et Docker suffisent.

## Alternatives écartées

- **Manifestes dans ce dépôt.** Plus direct pour Sluis, mais c'est l'infrastructure qui revient dans
  le produit, dans un dépôt public.
- **Une branche par environnement.** Trois branches qui divergent, et une image différente à
  chacune.

## Conséquences

- Aucun environnement n'est ouvert par cet ADR.
- Aucune donnée réelle avant le socle de sécurité de Sluis (ADR-045) : sauvegarde restaurée,
  journaux hors de la machine, supervision depuis une autre.
- Un dépôt de plus à tenir. Il n'est créé qu'à la première mise en recette.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Décidé **par délégation du PO**. Ce que Sluis doit garantir de plus, avant la
première donnée réelle. Ce sont des exigences : rien n'est encore en place, ni prouvé.

| KoproGo donne | Sluis garantit | Pourquoi |
|---|---|---|
| chaque jour, dans ses journaux, le rang et l'empreinte de fin de chaque chaîne, sans donnée personnelle | les garder hors de la machine, hors de portée du compte de l'application | sans cela, couper la fin de la chaîne ne se voit pas (SEC-008) |
| la liste des clés détruites | la garder à part des sauvegardes des clés | une restauration ferait revenir ce qui était effacé (SEC-024) |
| deux bases séparées, données et clés | deux lieux et deux durées de sauvegarde, les clés moins longtemps | des clés gardées avec les données ne protègent plus rien |
| la commande qui rejoue les effacements, et annule sessions, liens et jetons | ne rouvrir le service qu'après l'avoir jouée ; un essai de restauration daté | idem |
| la liste des adresses qui portent un jeton ou un nom | les masquer dans les journaux de l'entrée | un lien de vente s'y lirait (SEC-013) |

Le partage complet est dans [sécurité, § 4](../conception/securite.md#4-segmentation-des-flux). Les durées de sauvegarde
restent à fixer avec Sluis.
