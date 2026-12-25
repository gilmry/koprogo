# 2026-12-24 : architecture

- **Rôle** : architecte (Foyer, phase A)
- **Autorisé par** : @gilmry, « commence l'architecture et les ADR »

## Fait

- Lu : gabarit de Foyer, `kit-actix` à `dc4aa91`, Kongruenz à `3a8f54a`, contrats de Sluis à
  `e3ea2c0`, documentation de PostgreSQL sur les politiques de lignes.
- Rédigé : architecture et ADR 0064 à 0071, tous proposés.

## Trouvé en route

- Le kit n'a ni second facteur, ni séparation par ligne en base.
- Le magasin de preuve de Kongruenz ouvre sa propre transaction et ne voit pas la suppression des
  dernières entrées. L'ADR 0067 répond aux deux.
- Le contrat d'API ne donne jamais le secret du second facteur, et ne prévoit pas le mot de passe
  oublié. Corrigé avec l'accord du PO (ADR 0068), toujours en 80 points d'API.
- Le modèle ne disait pas qui note une séance sans syndic. Le PO a tranché : la personne qui a
  convoqué. Règle M21 ajoutée au modèle, au PRD (FR-008) et à l'ADR 0065.

## Pas fait

- Aucun code, aucun test de code, aucune mesure. Les choix techniques n'ont pas été essayés.
- La règle de TVA est une hypothèse, sans source officielle belge.
- `legacy` n'a pas été ouverte.

## Suite du même jour : décisions D1 à D14, parcours et calculs

- **Autorisé par** : @gilmry, décisions D1 à D14, trois droits validés, choix techniques délégués

### Fait

- Matrice des rôles à jour, avec l'origine de chaque changement.
- `parcours.json` : douze parcours, les sept du PRD et les cinq de la maquette. Deux contrôles neufs dans le
  gate `conception`, `parcours` et `exemples`.
- Architecture à jour. Amendements datés aux ADR 0064, 0065, 0066, 0068, 0069 et 0070, sans toucher au texte signé.
- Faits réunis pour l'architecte sécurité : données, frontières, compte de l'ACP.

### Trouvé en route

- Le litige était dans `dossier`, alors que les comptes doivent en lire l'issue. Il passe dans `assemblee`.
- Une vente demandait à `statuts` et à `comptes` de connaître `dossier`. Le sens des modules est précisé.
- Karim lisait un exercice dont il n'avait jamais reçu le numéro : le contrôle l'a vu, le parcours est corrigé.
- Le premier contrôle des calculs ne regardait qu'une route par calcul. Un vote faussé ailleurs est passé. Il lit
  maintenant tous les exemples, et cinq tests les faussent un par un.

### Prouvé, et pas prouvé

- Chaque test neuf plante un défaut et exige qu'il soit vu. Trois défauts ont aussi été plantés dans une copie des
  vrais fichiers, et vus.
- `bash harness/ci.sh` reste rouge pour quatre écarts de stories, qui reviennent au Scrum Master.
- Les parcours ne jouent ni l'état d'un mandat, ni les dates, ni les refus. La phrase et les nombres du quorum ne sont
  pas recalculés.
- Aucun code produit, aucune mesure. `legacy` n'a pas été ouverte.

## Seconde passe du même jour : sécurité et neuf choix

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `56530544`

### Fait

- Gate `exemples` : le solde de « ma part » connaît l'appel renvoyé et le vendeur après l'acte. Il le fallait : le contrat
  les définit, et le premier exemple juste aurait été refusé. Sept tests neufs, dont cinq rouges avant la correction.
- `parcours.json` : dix-neuf étapes de plus, toujours douze parcours.
- Matrice, architecture, ADR 0065, 0068, 0069, 0070 et 0071 alignés. Une clé par pièce retenue.
- `securite.md` : faits dépassés corrigés et datés. Menaces inchangées. SEC-011, 019 et 023 sont plus précises. SEC-017 dit
  ce que le contrat borne (tout ce qui s'envoie, les pages) et ce que `mesure` surveille (les réponses).
- `PROJET.md`, `ROADMAP.md`, `AGENTS.md` : validé par le PO d'un côté, tranché par délégation de l'autre.

### Trouvé en route, pour le PM

- `PUT /moi/coordonnees` ne prévoit pas le refus 403 `code_recent_requis`, alors que changer son courriel est un geste
  sensible.
- `POST /activation` exige un mot de passe et dit le poser. Pour confirmer un courriel, rien ne dit lequel envoyer.
- « Ma part » ne montre pas le roulement appelé chez l'acheteur, ni ne définit son solde de départ. Le contrat ne dit pas si
  la régularisation entre dans le solde, ni ce que devient l'écart du vendeur après la vente.
- Rembourser un avoir n'est ni annoncé, ni un geste sensible : à voir avec l'architecte sécurité.

### Prouvé, et pas prouvé

- Un vote faussé a été planté à chacun des trois endroits du contrat, dans des copies jetables : vu les trois fois.
- Aucun exemple du contrat ne montre encore un appel renvoyé ni un ancien titulaire : seuls les tests du gate le prouvent.
  La part de réserve d'un appel renvoyé et le départ de l'acheteur ne sont pas recalculés.
- Les parcours ne jouent pas les dates : ni les sept jours, ni les quinze minutes.
- Le gate `stories` reste rouge pour quatorze écarts, qui reviennent au Scrum Master.
- Ce que Sluis doit garantir est écrit, pas prouvé. Aucun code produit, aucune mesure.

## Troisième passe du même jour : vendeur et acheteur dans le gate

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `530d3610`

### Fait

- Gate `exemples` : le solde de « ma part » retire le roulement appelé à l'entrée et ajoute l'écart de clôture. Il refait
  aussi cet écart, le roulement rendu ou appelé, son reste, le départ (montant, jour, pièces) et les affectations.
- Contrat : `GET /acps/{acp}/ma-part` montre trois exemples nommés au lieu d'un. Les deux neufs sont Nadia et Ida après la
  clôture, avec les nombres de FR-043. Aucun schéma ne change.
- Une charge partagée par une vente est recalculée au jour près. Une charge inconnue du contrat est refusée.
- Le gate `contrat` contrôle chaque exemple nommé, et refuse `example` avec `examples`.
- `securite.md` : rembourser un avoir est un geste sensible. Les manques de SEC-018 et de SEC-020 sont fermés par le contrat.
- Matrice et parcours relus : rien de faux, rien de changé.

### Prouvé, et pas prouvé

- Onze tests neufs, rouges avant la correction pour ceux qui touchent aux calculs. Neuf défauts remis dans le contrat :
  refusés. Sept défauts remis dans le gate : ses tests les voient.
- Ces deux exemples sont comparés à leurs propres lignes, pas aux comptes de l'ACP : le contrat ne montre aucun exercice clos.
- Le partage suppose que l'acte et la jouissance sont du même jour : « ma part » ne montre pas la jouissance.
- Le masquage du jeton dans les journaux dépend du code à venir et de Sluis. Rien n'est prouvé.
- Le gate `stories` reste rouge pour les quatorze mêmes écarts.

## Quatrième passe du même jour : après la validation croisée

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `473cedbb`

### Fait

- Gate `exemples` : la dette naît à la validation, la réserve minimum part de l'exercice précédent, le roulement permanent
  sert de base à la vente, l'appel passé compte pour zéro, les treize cas de FR-043 sont rejoués. Tout est calculé depuis la
  règle. Aucun exemple du contrat n'a été trouvé faux.
- Gate `montants`, neuf : les tables du PRD et du modèle se recalculent.
- FR-050 est la seule exigence admise sans route. Ses critères, ses quatre classes et sa story restent exigés.
- Contrôles neufs : bornes de tout ce qui s'envoie, champs obligatoires, coordonnées montrées, droits de lecture, ordre des
  stories, défaut à remettre, montants des stories.
- Architecture, ADR 0065, 0068, 0069 et 0070 : dette, vente en deux jours, appels passés, commande du serveur et sa trace.
- Matrice et parcours : lectures entre titulaires d'un lot. Sept lectures sont à relire par le PO.

### Prouvé, et pas prouvé

- Vingt-huit défauts remis un par un dans une copie. Vingt-sept refusés. Parmi les onze que le Validateur avait vus passer,
  dix sont refusés.
- Le onzième est laissé à la relecture : une phrase de C8 changée en « à la fin de l'exercice ». Un contrôle de mots casserait à chaque
  reformulation.
- Le gate ne voit pas un montant isolé dans une phrase, ni un montant connu mis à la place d'un autre dans une story.
- Tests changés parce que le contrat a changé : un décompte peut n'avoir aucune part, et l'écart et le roulement rendu ont
  leur détail. Les tests des stories ne dépendent plus d'une phrase.
- Le gate `stories` reste rouge pour FR-050, sans story. Les autres reprises de stories ne se voient pas dans le gate.
- Transactions, concurrence et trace de la commande sont écrites, pas éprouvées. Aucun code produit, aucune mesure.

## Cinquième passe du même jour : suites de la sécurité et constat de vente

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `e85980ed`

### Fait

- Gate : une réponse 429 sur chaque route, avec son code et son attente si la route est connectée ; les réponses partagées du
  contrat sont contrôlées comme les autres ; vendeur et acheteur lisent les mêmes dates et procurations ; le signalement
  reprend la déclaration envoyée ; un champ « exigé avec » un autre ne s'oublie plus dans un parcours.
- Parcours 7 : l'administratrice reçoit `constat`, puis le renvoie.
- Architecture, ADR 0065, 0068, 0069 et 0070 : constats en ajout seul, remplacement et confirmation l'un après l'autre,
  coordonnées effacées au remplacement, signalement gardé avec le constat, ordre des limites de demandes, quota tenu à
  l'écriture, trace du serveur en ajout seul.
- Matrice : neuf lectures à relire par le PO, avec l'effet d'un refus.
- `securite.md` : deux lignes pour SEC-009, deux pour SEC-020, à la demande du coordinateur.

### Prouvé, et pas prouvé

- Seize tests neufs, rouges avant le code. Treize défauts remis un par un dans une copie : tous refusés. L'ancien gate en
  laissait passer douze.
- Un test changé, parce que la règle a changé : la date de l'acte se modifie maintenant des deux côtés de la vente.
- Aucun exemple du contrat n'a été trouvé faux.
- Choix à connaître : les quatre-vingt-dix jours comptent depuis le constat qui porte les coordonnées.
- Verrou, quota, limites de demandes et droits de la base sont écrits, pas éprouvés. Aucun code produit, aucune mesure.
- Le gate `stories` reste rouge pour FR-050, sans story.

## Sixième passe : courriel à confirmer et accès fermé

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `f91599b9`, le 2026-12-25

### Fait

- Contrat : `POST /personnes` inscrit, ajoute, remplace ou retire un courriel. Une réponse 200, huit exemples de refus, deux
  natures d'annonce. Toujours 80 points d'API.
- Un constat remplacé se refuse avec `etat_change`, partout.
- Architecture, ADR 0065, 0068 et 0069 : état du courriel, unicité, trace, relance de la création, fermeture d'un accès.
- Matrice : onze lectures à relire par le PO, deux de plus. Parcours 12 : un courriel ajouté, puis son annonce lue par le syndic.
- Gate : cinq contrôles de plus.

### Prouvé, et pas prouvé

- Tests neufs rouges avant le code et avant le contrat. Dix-sept défauts remis un à un dans une copie, tous refusés.
  L'ancien gate en laissait passer treize. Aucun test existant changé.
- Verrou, unicité, délai, trace et fermeture sont écrits, pas éprouvés. Aucun code produit, aucune mesure.

## Septième passe : gestes sensibles, adresse, administratrices et restauration

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `e9a8697d`, le 2026-12-25

### Fait

- Contrat : `code_recent_requis`, avec son exemple, sur les neuf routes des gestes sensibles de FR-003. `POST /personnes`
  corrige aussi une adresse. Une nature d'annonce de plus. Toujours 80 points d'API. Parcours 12 : une adresse corrigée.
- Gate : un contrôle de plus, `sensibles`, qui compare FR-003, le contrat et `securite.md`.
- Architecture, ADR 0065, 0068, 0069 et 0071 : fermeture d'un accès, autre administratrice, journal gardé hors de la
  machine, restauration, garde de cinq ans.
- `securite.md`, § 5 : table des gestes sensibles, textes d'annonce manquants, tests et défauts.
- Matrice : douze lectures à relire par le PO, une de plus.
- Modèle (S3, S4, S5) et PRD (FR-045, 046, 050) : trois règles, telles que décidées, et rien d'autre.

### Prouvé, et pas prouvé

- Onze tests neufs, rouges avant le code. Vingt-six défauts remis un à un dans une copie, tous refusés. L'ancien gate en
  laissait passer vingt-quatre. Un test existant renforcé, aucun affaibli.
- Choix à connaître : une table technique de plus, `journal_des_gestes` ; une ligne pas encore sortie au moment d'une panne
  est perdue ; aucune réponse ne montre l'ancienne adresse.
- Journal, rejeu, suppression à cinq ans et fermeture sont écrits, pas éprouvés. Sluis n'a rien garanti encore. Aucun code
  produit, aucune mesure. Les stories et la maquette ne sont pas reprises.

## Huitième passe : exercice clos, clôture et vente

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `122ce24c`, le 2026-12-25

### Fait

- Gate : une charge d'un exercice clos ne se partage plus ; celle d'un exercice ouvert se partage toujours (C8, C13, C20).
  L'exemple du contrat était juste, le gate était faux.
- Gate : droits d'écrire de chaque point d'API, qui poste une annonce, durée de garde des traces, exemples de refus exigés,
  montants de la story 5.9, tables d'une vente apprise après une clôture. Un contrôle de plus, `conservation`.
- Contrat : deux exemples de refus de plus, `avant_la_reprise` et `dans_l_ordre`. Toujours 80 points d'API.
- Architecture, ADR 0069 et 0070 : un seul verrou par ACP, clôture qui attend une vente, acte appris après, constat sans
  suite, reprise figée, première administratrice. Il remplace le verrou par vente.
- Matrice, parcours 7 et `securite.md` : mêmes règles. Modèle (C8) et PRD (FR-043) : une phrase, telle que décidée.

### Prouvé, et pas prouvé

- Vingt tests neufs. Trente-huit défauts remis un à un dans une copie : trente-six refusés. L'ancien gate en laissait passer
  vingt-six.
- **Deux défauts passent encore** : dans la prose de C8, ce que contient le roulement permanent, et le jour où il se lit.
  Les voir demanderait une recherche de mots, fragile. Seuls les montants qui en découlent sont recalculés.
- Un test changé, `test_reserve_minimum_repere` : il supposait qu'aucun exemple ne montre un appel de 2028. Le contrat en
  montre. Il prend maintenant l'année 2029. Aucune vérification retirée.
- Verrou, transactions et ordre des gestes sont écrits, pas éprouvés. Aucun code produit, aucune mesure. Les stories et la
  maquette ne sont pas reprises. Le juriste et le comptable n'ont rien confirmé.

## Neuvième passe : comptes périmés, verrou et date d'une part

- **Autorisé par** : délégation du PO sur les choix techniques. Base : `5ece8f59`, le 2026-12-25
- Gate : trois exemples de refus exigés de plus. Une part de charge montre la date et la période de sa charge, partout les
  mêmes, et le partage se refait sur elles, plus sur l'année entière.
- Architecture : treize lectures à relire. Inscrire une assemblée prend aussi le verrou de l'ACP, puisque la confirmation la lit.
- ADR 0070 : le quatrième amendement dit le verrou de l'ACP. PRD (FR-043) : six cas de test, aux deux endroits.
- Six tests neufs, rouges avant le code. Aucun test existant changé. Le verrou est écrit, pas éprouvé.

## Dixième passe : premiers titulaires corrigés, pièce retirée, nom corrigé

- **Autorisé par** : délégation du PO. Base : `8a708925`, le 2026-12-25. Le gate y était rouge : deux exemples d'une règle retirée.
- Gate : les exemples de la règle en vigueur sont exigés ; cas b, g, h, i et j de FR-043 refaits ; liste fermée des seize lectures à
  relire par le PO, avec leur nombre ; dix annonces. Six tests neufs, rouges avant le contrat et l'architecture.
- Par exception : C8, C16, FR-013, FR-016, FR-043 et le contrat. Un constat de correction répond 201. Toujours 80 points d'API.
- Architecture, matrice et sécurité : correction des premiers titulaires, reprise exigée, note reliée à sa charge, saisies
  remplacées, pièce retirée de bout en bout, nom corrigé, restauration.
- ADR 0065 (septième amendement), 0068 (septième), 0069 (neuvième), 0070 (sixième), 0071 (cinquième).
- Parcours 9 : le syndic constate une correction, l'administratrice la lit et la confirme.
- Écrit, pas éprouvé : verrou, transactions, destruction d'une clé et restauration. Un juriste et un comptable restent à consulter.

## Onzième passe : constat, confirmation, délai du syndic et lots corrigés

- **Autorisé par** : délégation du PO. Base : `aacfb9b2`, le 2026-12-25.
- Contrat, par exception : la date du constat d'avant la reprise, et un exemple pour un lot sans titulaire. Toujours 80 points
  d'API.
- Gate : six refus, une demande, un constat et une annonce exigés de plus ; situation d'une correction lue dans une liste fermée ;
  acte de base corrigé, quinze jours, et confirmation dans les parcours. Neuf tests neufs, rouges avant le code. Aucun test
  existant changé.
- Architecture, matrice, ADR 0065 (huitième amendement), 0068 (huitième), 0069 (dixième) et 0070 (septième) : les règles B2, C8,
  C20 et S5 décidées, leur ordre sous le verrou de l'ACP, et ce que reçoivent « constater » et « confirmer ».
- Parcours 7 et 9 : les quinze jours sont passés. Le constat du parcours 7 nomme l'acheteur.
- Écrit, pas éprouvé : verrou, transactions, calcul du délai. `securite.md`, stories et maquette ne sont pas repris. Un juriste et un
  comptable restent à consulter.

## Douzième passe : préparer et confirmer, écrire et valider, journal et horloge

- **Autorisé par** : délégation du PO. Base : `4211e05a`, le 2026-12-25.
- Par exception, dans le modèle (B2), le PRD (FR-011, FR-012) et le contrat : après le premier titre de syndic, tout acte de base est
  validé par une autre personne que celle qui a écrit ou corrigé son brouillon. Toujours 80 points d'API.
- Gate : cinq refus et trois annonces exigés de plus ; un contrôle neuf, `validation` ; dans les parcours, qui prépare un titre et qui écrit
  un acte de base. Dix tests neufs, rouges avant les documents. Un test existant change : `test_exemples_exiges` lisait le corps
  de la demande de chaque route, et la validation d'un acte n'en a pas. Il vérifie autant qu'avant.
- Parcours : une seconde administratrice, Rosa. Parcours 1, le titre du syndic en dernier. Parcours 12, Rosa valide.
- Architecture (§ 4, § 8, § 9, § 9 bis), matrice, ADR 0065 (neuvième amendement), 0068 (neuvième), 0069 (onzième), 0070 (huitième) et
  0071 (sixième).
- Écrit, pas éprouvé : verrous, transactions, rejeu du journal, horloge, alertes. `securite.md`, stories et maquette ne sont pas
  repris. Un juriste et un comptable restent à consulter.
