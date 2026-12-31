# Feuille de route

Mise à jour le 31 décembre 2026. Elle se lit aussi en image sur [doc.koprogo.com](https://doc.koprogo.com/#feuille-de-route).
Le détail est dans le [product brief](docs/conception/product-brief.md).

## Le principe

- **Une capacité**, c'est ce que l'on pourra faire. Elle a un contour : ce qu'elle fait, et ce qu'elle ne fait pas.
- **Un horizon** s'ouvre quand un fait est arrivé, pas à une date. Ce fait est son **déclencheur**.
- Pas de date promise. Une étape est finie quand sa preuve existe, et rien ne se construit avant d'être utile.

KoproGo est un outil souple. Il avertit, puis suit la décision de la personne. Il n'impose que ce qui est très grave,
et il ne garantit pas la conformité d'un acte.

## Les horizons et leurs déclencheurs

| Horizon | S'ouvre quand | Ce qu'on y fait |
|---|---|---|
| **H0. Concevoir** | maintenant | Règles, écrans et contrat d'API, avant le code. Une démonstration jetable, de bout en bout et sur des données fictives, est à l'étude |
| **H1. Les petites ACP** (0.1.0) | la conception est validée, et une personne donne son accord pour coder | Les ACP de moins de vingt lots, en quatre étapes |
| **H2. Voisins et cabinets** | la 0.1.0 est terminée | Le partage entre voisins, dès les petites ACP, et le module cabinet |
| **H3. Vingt lots et plus** (0.2.0) | une vraie petite ACP a tenu une assemblée et clos un exercice avec la 0.1.0 ; l'arrêté royal du plan comptable est lu avec un comptable ; une ACP pilote de vingt lots ou plus est trouvée | La comptabilité complète et ce qui vient avec |
| **H4. Confort et briques** | le noyau tient, et un besoin réel le demande | Des ajouts, un à la fois. L'ordre reste à décider |

**Où nous en sommes.** H0 est ouvert. La conception est en validation, et aucun code n'est écrit.

## Les quatre étapes de H1

| Étape | On pourra | La preuve |
|---|---|---|
| **1. L'ACP existe** | inscrire une ACP, figer son acte de base, rattacher copropriétaires et mandataires | une personne sans titre ne voit rien |
| **2. L'ACP décide** | convoquer, compter le quorum, voter, tenir le registre | une assemblée entière, puis une seconde séance après un quorum manqué |
| **3. L'ACP compte** | voter un budget, appeler les provisions, faire le décompte | chaque part se recalcule à la main et tombe juste au centime |
| **4. L'ACP dure** | changer de syndic, vendre un lot, sortir d'une absence de syndic | l'ACP change de syndic sans perdre une donnée |

Deux conditions extérieures. Une vraie petite ACP pilote est trouvée avant l'étape 3. Les règles qui peuvent faire annuler une
assemblée ou un acte sont relues par un syndic professionnel ou un comptable du pilote avant leur usage réel.

## Les capacités et leur contour

| # | Capacité | Horizon | Dedans | Dehors |
|---|---|---|---|---|
| 1 | **Faire exister l'ACP** | H1, étape 1 | Inscrire l'ACP, son acte de base, ses lots et leurs quotités, et les actes qui les modifient. | Les ACP de vingt lots et plus, et les associations partielles : horizon 3. |
| 2 | **Dire qui peut agir** | H1, étape 1 | Les personnes, leurs titres, les mandats, les délégations et les accès. | Les équipes et les remplaçants d'un cabinet : horizon 2. |
| 3 | **Garder la preuve** | H1, étape 1 | Les pièces, le registre des actes et une chaîne que chacun peut vérifier. | La signature électronique : horizon 4. Au début, le procès-verbal se signe sur papier, puis se dépose. |
| 4 | **Décider** | H1, étape 2 | Convoquer, compter les présents, voter et tenir le procès-verbal. En séance, on vote avec son téléphone, ou la personne qui tient la séance note le vote. | Le vote en dehors d'une séance : horizon 4. |
| 5 | **Tenir les comptes** | H1, étape 3 | Le budget, les charges, les appels de fonds, les paiements, les deux fonds et le décompte. | Le paiement en ligne n'est pas prévu. Les relances et la lecture des extraits bancaires : horizon 4. |
| 6 | **Passer la main** | H1, étape 4 | Changer de syndic, vendre un lot, ou rester un temps sans syndic, sans perdre le dossier. | La dissolution d'une ACP : plus tard. |
| 7 | **Partager entre voisins** | H2 | Les échanges de services, le prêt d'objets et les compétences. C'est la première brique : elle est facultative. | Ni prix ni paiement. KoproGo met les voisins en relation, et l'ACP n'est pas partie à l'échange. |
| 8 | **Travailler en cabinet** | H2 | Un portefeuille d'immeubles par équipe, un remplaçant, le suivi des demandes et une réponse automatique aux courriels. | Aucun document envoyé par la réponse automatique : elle part vers l'adresse déjà inscrite, avec un lien. |
| 9 | **Gérer vingt lots et plus** | H3 | Le plan comptable normalisé, le conseil de copropriété obligatoire, les associations partielles et la saisie de nombreux lots. | Un second logiciel : les assemblées, le syndic et les ventes gardent les mêmes règles. |
| 10 | **Rendre l'outil plus confortable** | H4 | La signature électronique, le vote hors séance, les relances, les extraits bancaires et le néerlandais. | Rien de tout cela n'est nécessaire pour commencer. |
| 11 | **Suivre les travaux** | H4 | Les chantiers, les prestataires et les demandes d'intervention. | Voir la règle des briques, plus bas |
| 12 | **Gérer l'énergie** | H4 | Les achats groupés et les relevés. | Voir la règle des briques, plus bas |
| 13 | **Relier des objets** | H4 | Les capteurs et les compteurs. | Voir la règle des briques, plus bas |

Une brique (7 et 11 à 13) est facultative. Elle dépend du noyau, jamais l'inverse : chaque ACP l'active ou non, et la retirer ne
change rien au reste. Avant d'ouvrir le partage entre voisins, un juriste doit dire si une ACP peut l'offrir.

L'ancien code peut être consulté à partir de la 0.2.0, une issue à la fois
([ADR 0063](docs/adr/0063-reprise-de-l-ancien-koprogo.md)).

## À côté du logiciel

Une documentation avec les conseils et les recommandations du moment. Elle guide, elle n'oblige pas.

## Ce qui n'est pas prévu dans la 0.1.0

Un service payant, un paiement en ligne et un vote en dehors d'une séance. L'infrastructure relève de Sluis.
