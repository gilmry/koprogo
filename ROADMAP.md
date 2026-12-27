# Feuille de route

Pas de date promise. Une étape est finie quand sa preuve existe. Le détail est dans le
[product brief](docs/conception/product-brief.md).

## Maintenant : la conception

| Étape | État |
|---|---|
| Règles de la loi relues à la source | fait ; les questions ouvertes sont triées en trois groupes ([`PROJET.md`](PROJET.md), « Avis sur les règles ») |
| Brief et PRD de la 0.1.0 | validés le 24 décembre 2026 ; le PRD est complété depuis par délégation, accepté comme base de travail le 26 décembre |
| Architecture et décisions | signées le 24 décembre 2026, acceptées comme base de travail le 26 décembre, modifiées depuis par délégation, dernière fois le 27 décembre |
| [Sécurité](docs/conception/securite.md) | menaces et 30 exigences écrites, complétées le 27 décembre 2026 ; rien à éprouver avant le code |
| [Matrice des rôles](docs/conception/matrice-des-roles.md) | validée le 24 décembre 2026, mise à jour jusqu'au 27 décembre ; vingt lectures et cinq précisions gardées par le PO le 26 décembre |
| [Stories](docs/conception/stories/README.md) | 132, reprises le 26 décembre 2026 ; à reprendre d'après les règles du 27 décembre |
| [Validation croisée](docs/conception/validation.md) | à rejouer : le PASS du 26 décembre 2026 portait sur `fd08707e`, et des règles ont changé depuis |
| Maquette v2 | tous les écrans dessinés, ajustés aux règles du 26 décembre ; à reprendre d'après le contrat du 27 décembre |
| [Vitrine](https://doc.koprogo.com/vitrine/) | v1 et v2 en ligne, avec des données fictives |

Restent les stories, la maquette, la validation croisée, puis l'accord du PO pour le code.
Aucun code avant la fin de cette étape.

## 0.1.0 : les ACP de moins de vingt lots

Le minimum légal, complet, avec une petite comptabilité simplifiée. Quatre incréments,
chacun montré seul sur une ACP fictive.

| Incrément | On pourra | La preuve |
|---|---|---|
| **1. L'ACP existe** | inscrire une ACP, figer son acte de base, rattacher copropriétaires et mandataires | une personne sans titre ne voit rien |
| **2. L'ACP décide** | convoquer, compter le quorum, voter, tenir le registre | une assemblée entière, puis une seconde séance après un quorum manqué |
| **3. L'ACP compte** | voter un budget, appeler les provisions, faire le décompte | chaque part se recalcule à la main et tombe juste au centime |
| **4. L'ACP dure** | changer de syndic, vendre un lot, sortir d'une absence de syndic | l'ACP change de syndic sans perdre une donnée |

Deux conditions extérieures : les règles qui peuvent faire annuler
une assemblée ou un acte sont relues par un syndic professionnel ou un comptable du pilote avant leur usage réel, et une vraie petite ACP pilote est trouvée avant l'incrément 3.

## 0.2.0 : vingt lots et plus

Un module comptable à elles (plan comptable normalisé), le conseil de copropriété
obligatoire, les associations partielles. Elle commence quand une petite ACP a tenu une
assemblée et clos un exercice avec la 0.1.0.

C'est aussi à partir d'ici que l'ancien code peut être consulté, une issue à la fois
([ADR 0063](docs/adr/0063-reprise-de-l-ancien-koprogo.md)).

## Ensuite : les briques, une à la fois

Travaux, voisinage et partage, énergie, objets connectés. Une brique dépend du noyau,
jamais l'inverse. Chaque ACP l'active ou non.

## Ce qui n'est pas prévu

Un service payant, un paiement en ligne ou un vote en ligne dans la 0.1.0, et
l'infrastructure, qui relève de Sluis.
