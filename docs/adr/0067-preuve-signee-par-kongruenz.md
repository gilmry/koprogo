# ADR 0067 : la preuve est signée avec Kongruenz, dans la même transaction

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ». Les deux amendements du
  2026-12-27 sont décidés par délégation
- **Date**: 2026-12-24
- **Irréversible** : oui, le format de la chaîne, dès la première donnée réelle
- **Track**: Software / Security
- **Related**: #1046, FR-041, [ADR 0066](0066-actes-immuables-et-deux-dates.md),
  [Kongruenz](https://github.com/gilmry/kongruenz) ADR-011

## Contexte

Chaque acte validé ajoute une entrée signée à une chaîne. Kongruenz a cette chaîne : chaque
entrée contient l'empreinte de la précédente et une signature Ed25519. Lu à `3a8f54a` :

- son adaptateur PostgreSQL ouvre **sa propre transaction**. Utilisé tel quel, un acte pourrait
  être validé sans preuve, ou l'inverse ;
- il ne voit pas la suppression des **dernières** entrées ;
- son format d'octets, son schéma et son registre des clés publiques attendent encore une
  décision dans son dépôt (points A-3, A-9 et A-11).

## Décision

1. **KoproGo dépend du noyau de Kongruenz** par une révision Git fixe. Il en prend le format, le
   scellement et la vérification, derrière un port `Preuve`. Il n'invente aucune cryptographie.
2. **Une chaîne par ACP.** Le flux porte l'identifiant de l'ACP, son rang est la version. Les
   validations d'une même ACP se suivent, celles de deux ACP ne se gênent pas.
3. **Acte et preuve dans la même transaction.** KoproGo verrouille la fin de la chaîne, scelle,
   signe, insère et valide ensemble. Si la signature échoue ou dépasse deux secondes, rien n'est
   validé. On propose à Kongruenz une écriture qui accepte la transaction de l'appelant.
4. **Ce que contient une entrée** : type et identifiant de l'acte, titre, dates, acte remplacé, et
   l'empreinte du contenu. **Ni nom, ni montant, ni texte libre.** Le contenu est haché avec un
   sel aléatoire gardé à côté de lui : le sel effacé, l'empreinte ne permet plus de deviner le contenu.
5. **La fin de la chaîne est ancrée dehors.** Le registre des décisions, l'état des comptes et le
   dossier de passation portent le rang et l'empreinte de la dernière entrée. Un
   copropriétaire qui garde son papier peut prouver qu'on a coupé la suite.
6. **Clés** : en production, la clé reste dans le coffre géré par Sluis et n'en sort pas. En essai,
   une clé locale, refusée hors développement. Les clés publiques sont gardées avec la chaîne.

## Alternatives écartées

- **Signer plus tard, par une file.** Plus rapide, mais FR-041 exige qu'un acte sans signature ne soit
  pas validé.
- **Une chaîne unique pour toutes les ACP.** Elle mêle des ACP qui ne doivent rien savoir l'une de
  l'autre, et fait attendre tout le monde.
- **Écrire notre propre chaîne.** Deux formats à maintenir et à faire relire.

## Conséquences

- Coffre indisponible : on lit, on prépare, on ne valide pas. L'écran le dit.
- Le format doit être tranché chez Kongruenz **avant la première donnée réelle**. Le développement,
  sur données fictives, n'attend pas.
- La preuve montre qu'on n'a pas retouché. Elle ne dit pas que l'acte était juste.

## Amendement du 2026-12-27

Décidé **par délégation du PO**. Il précise la décision signée, sans la changer.

1. **Toute empreinte qui prouve quelque chose est SHA-256 ou plus forte** : le contenu d'un acte, chaque entrée de la chaîne, le fichier d'une pièce. Kongruenz
   emploie déjà SHA-256 pour sa chaîne (`crates/kongruenz-kernel/src/event_store.rs`, commit `3a8f54a`).
2. **Le nom de la fonction est gardé avec l'empreinte.** En changer plus tard n'oblige pas à refaire les anciennes.
3. **Elle se vérifie sur une valeur connue**, publiée avec la norme, et non sur ce que le programme calcule lui-même.

| Cas, à écrire avec l'incrément | Attendu | Défaut à remettre |
|---|---|---|
| Un texte dont l'empreinte est publiée | la valeur publiée | une fonction plus faible, ou une empreinte coupée |
| Le fichier d'une pièce changé d'un octet dans le stockage | 409 `piece_alteree`, aucun octet rendu | comparer la taille ; comparer après avoir commencé à rendre |

## Second amendement du 2026-12-27

Décidé **par délégation du PO**. Il dit ce qui est signé de la trace d'un avertissement ([ADR 0066](0066-actes-immuables-et-deux-dates.md)).

1. **Entrent dans le contenu haché de l'acte** : le cas, les situations montrées avec leurs phrases, et le moment. Une phrase ne cite jamais un nom.
2. **N'y entre pas : l'identifiant de la personne qui a lu.** Il reste dans la ligne `avertissements_lus`, en ajout seul comme l'acte.
3. **Pourquoi.** Vérifier la preuve demande de montrer ce qui est haché, et cet identifiant n'est montré à personne. L'entrée porte déjà le titre sous lequel
   l'acte est fait. Et rien de ce qui désigne une personne n'est scellé sans nécessité, puisque la chaîne ne s'efface pas.
4. **Ce que la preuve dit alors** : cet avertissement a été montré avant cet acte, fait sous ce titre. L'identifiant, lui, est gardé par la base seule.

| Où garder l'identifiant de la personne qui a lu ? | Pour | Contre |
|---|---|---|
| Dans l'entrée signée | tout au même endroit | une personne de plus dans une chaîne qui ne s'efface pas |
| Dans le contenu haché | un changement se verrait | à montrer pour vérifier, alors que personne ne le lit |
| **En base seulement (retenu)** | rien à montrer, rien de scellé | la chaîne ne le prouve pas |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Phrase ou moment d'une trace changé en base | la preuve est rompue, à cet acte | laisser la trace hors du contenu haché |
| Contenu rendu pour vérifier | la trace, sans identifiant de lecteur | l'y mettre |
| Fiche effacée, puis preuve vérifiée | intacte, et aucun nom | hacher le nom ou le courriel |
| Identifiant du lecteur changé par le compte de l'application | refusé par la base | n'interdire la modification que sur l'acte |
