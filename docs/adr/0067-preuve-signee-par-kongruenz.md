# ADR 0067 : la preuve est signée avec Kongruenz, dans la même transaction

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ». Les trois amendements du
  2026-12-27 sont décidés par délégation. Le troisième attend encore la signature du PO. Le quatrième, du 2026-12-28, est décidé
  par délégation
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
| Contenu haché | la trace, sans identifiant de lecteur | l'y mettre |
| Fiche effacée, puis preuve vérifiée | intacte, et aucun nom | hacher le nom ou le courriel |
| Identifiant du lecteur changé par le compte de l'application | refusé par la base | n'interdire la modification que sur l'acte |

## Troisième amendement du 2026-12-27

Décidé **par délégation du PO**. Il précise le point 4 de la décision signée et le second amendement, et fixe la forme de ce qui est haché, avant toute donnée
réelle (modèle, § 13, règle 7). **À signer par le PO.**

1. **Un sel par acte**, tiré au hasard par la source du système, seize octets, soit 128 bits, au moins. Jamais commun à deux actes, ni calculé depuis l'un
   d'eux. Une correction
   est un acte neuf : elle a le sien.
2. **Le sel ne sort pas.** Aucune route, aucun document, aucun export, aucun journal ne le porte.
3. **La vérification se fait dans le serveur.** Il relit le contenu entier et le sel, refait l'empreinte, et rend « intacte » ou le rang et la date de la
   première entrée touchée. Il ne
   rend jamais le contenu vérifié. Cela remplace « montrer ce qui est haché », au point 3 du second amendement : rien n'est à montrer.
4. **Une entrée touchée se dit de la même façon**, quelle que soit la partie de l'acte qui a changé. La réponse ne dit pas qu'un élément n'est pas montré. C'est la
   même pour tous ses lecteurs, sans type ni nom (A1).
5. **Hors du serveur**, on vérifie la chaîne, les signatures et la dernière empreinte imprimée. Pas le contenu d'un acte. **Un expert ou un juge** le vérifie par une
   procédure hors des routes, décidée par le PO : une copie de l'acte et son sel, remis pour ce seul acte. L'écran dit que c'est KoproGo qui vérifie.
   Qui remet cette copie, à qui et avec quelle trace : à décider par le PO avant toute donnée réelle.
6. **Aucune entrée propre à un avertissement.** Sa trace suit l'acte, dans la même entrée.
7. **Deux autres empreintes suivent la même règle.** Celle du 409 n'est rendue qu'à qui envoie la demande, et n'est ni gardée avec l'acte, ni écrite dans un journal.
   Celle qui accompagne `Idempotency-Key` est calculée avec une clé du coffre, et rien ne la rend.
   - **Version** : chaque empreinte garde la version de sa clé. Une clé remplacée reste au coffre le temps des rejeux, puis part. Une empreinte se compare
     toujours avec la
     clé de sa version.
   - **Politique du coffre** : elle couvre cette clé. Le serveur peut demander un calcul avec elle, jamais la lire ni l'exporter.
   - **Coffre muet** : 503, et rien n'est écrit. Jamais une empreinte sans clé.
8. **Les observations des occupants n'entrent dans aucun contenu haché** (G21). Les effacer ne rompt rien.
9. **Ce qui est haché se lit d'une seule façon.** Dans l'ordre : la version du format, le sel, puis chaque champ. Chacun est précédé de sa longueur en octets,
   sur une taille
   fixe. Un champ absent se distingue d'un champ vide. La version du format est écrite avec l'entrée : un format neuf ne change pas la lecture des anciennes.

| Comment signer une trace que peu de personnes lisent ? | Pour | Contre |
|---|---|---|
| La sortir du contenu haché | rien à cacher | un changement ne se verrait plus |
| Lui donner sa propre empreinte | chaque partie se vérifie seule | la réponse montrerait qu'une partie manque |
| **Tout dans le contenu, un sel qui ne sort pas (retenu)** | un seul mécanisme, déjà signé ; rien ne le dit | un tiers ne vérifie pas le contenu sans le serveur |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Deux actes au contenu identique | deux empreintes différentes | un sel commun, ou aucun sel |
| Toutes les réponses, les documents, l'export et le journal, cherchés pour le sel | absent partout | le rendre avec la preuve |
| La trace, puis un montant, changés en base, chacun son tour | la même forme de réponse, à la bonne entrée | nommer la partie touchée |
| Acte dont la trace n'est pas montrée au lecteur, preuve lue | « intacte », et rien d'autre | ajouter une marque ou un compte |
| Même vote demandé dans deux ACP, avec `Idempotency-Key` | deux empreintes gardées différentes, aucune rendue | SHA-256 seul, sans clé ni ACP |
| Deux contenus dont les champs, mis bout à bout, donnent les mêmes octets ; un champ vide, puis absent | des empreintes différentes | joindre les champs sans leur longueur |
| Sel de quinze octets, puis source du hasard en panne | refusé ; rien n'est écrit | compléter par des zéros |
| Une entrée au format d'avant, vérifiée après un format neuf | « intacte » | relire tout avec le dernier format |
| Clé des empreintes remplacée, puis la même demande renvoyée avec sa clé d'idempotence | le même résultat, rien d'inscrit de plus | ne garder que la dernière version |
| Coffre muet, demande avec `Idempotency-Key` | 503, rien d'écrit | inscrire sans empreinte ; calculer sans clé |
| Observations effacées, puis preuve de chaque acte de l'assemblée | intacte | les hacher avec l'ouverture |

## Quatrième amendement du 2026-12-28

Décidé **par délégation du PO**. Le format de la chaîne ne change pas. Rien n'est encore signé : aucune entrée n'est à refaire.

1. **Les bulletins et la trace de séance n'entrent dans aucun contenu haché** (G17). Aucun texte ne le disait jusqu'ici, et l'ADR 0066 rangeait les votes parmi les
   lignes d'un acte. C'est corrigé des deux côtés. Les effacer ne rompt rien.
2. **Ce qui est haché** : le résultat de chaque vote, et le PV rédigé avec ce qu'il nomme. Aucun des deux ne contient une empreinte ou un compte tiré des bulletins de
   chacun.
3. **Le temps des rejeux est de trente jours** (troisième amendement, point 7). C'est un choix, sans source. L'empreinte d'une demande part après ce délai. Une clé
   remplacée part trente jours après son remplacement.
4. **Le coffre calcule cette empreinte.** Le serveur lui envoie l'empreinte simple de la demande et reçoit le résultat, avec la version de la clé. C'est le quatrième
   droit de son compte, après signer, envelopper et ouvrir ([politique du coffre](../conception/architecture.md#flux-internes)). Il ne crée, n'exporte ni ne supprime
   aucune clé du coffre.

| Combien de temps rejouer une demande ? | Pour | Contre |
|---|---|---|
| Un jour | peu de traces | un appareil éteint une semaine renvoie, et l'acte s'inscrit deux fois |
| **Trente jours (retenu)** | couvre une absence ordinaire | une trace par geste, un mois |
| Toujours | jamais de doublon | une donnée personnelle sans fin, et des clés jamais retirées |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Bulletins et trace effacés, puis preuve de chaque acte de l'assemblée | intacte | les hacher avec le vote ou avec le PV |
| Résultat d'un vote changé en base, bulletins effacés | preuve rompue, à cette entrée | sortir aussi le résultat du contenu haché |
| Demande renvoyée le trentième jour, puis le trente et unième | le même résultat ; puis l'empreinte n'est plus là | ne jamais l'effacer |
| Clé remplacée, demande d'avant renvoyée le trentième jour | le même résultat | retirer l'ancienne clé tout de suite |
| Le compte du serveur demande au coffre de lire, créer, exporter ou supprimer une clé : un test chacun | refusé par le coffre | une politique plus large |
| La clé des empreintes sert à signer ou à envelopper | refusé par le coffre | une seule clé pour tout |
