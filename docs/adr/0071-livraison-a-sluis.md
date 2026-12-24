# ADR 0071 : KoproGo livre une image, Sluis l'exploite

- **Status**: Accepted, signé par @gilmry le 2026-12-24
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
