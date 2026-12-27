# 2026-12-27 : Architecte, l'architecture et les ADR suivent le tri en trois groupes

- **Rôle** : architecte (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `b61a164f`

## Fait

- [Architecture](../conception/architecture.md) : le statut, les réserves, le retrait d'une pièce, la garde des traces et le § 15 donnent le
  groupe et le numéro de question. L'avis d'un juriste ne ferme plus l'incrément 2, celui d'un comptable n'ouvre plus l'incrément 3.
- ADR 0064, 0065, 0066, 0068, 0069, 0070 et 0071 : l'en-tête renvoie au tri. Dans 0065, 0069 et 0070, chaque « à confirmer par un juriste »
  ou « par un comptable » devient un groupe et un numéro.
- **Ces ADR gardent leur décision.** Seule la mention de l'avis attendu change, y compris à deux endroits du texte d'origine, du 2026-12-24 : la
  limite sur les noms d'un PV numérisé (0069) et le titre de la partie TVA (0070).

## Décidé par délégation du PO

- § 15 : une question à cheval sur deux groupes a une ligne dans chacun, pour l'avoir (comptes 16) et pour la pièce effacée (droit 41).
- La lecture des appels d'un lot n'a pas de question au modèle. Elle est en C, comme les autres lectures de données de personnes.

## Pas fait

- Aucune règle, aucun droit, aucun choix technique n'a changé. Aucune question n'a reçu de réponse.
- `securite.md` : à l'architecte sécurité. Contrat, matrice et modèle : pas touchés. `validation.md` est un historique, laissé.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Seconde passe : les règles du jour, et les mutants déclarés

- **Autorisé par** : la session principale. Base : `d48e9630`. Le modèle et le PRD font foi

### Fait

- **Contrat** : 80 points d'API. Mandat échu sans pouvoir sauf la remise, dette choisie, écriture corrective, correction d'une vente confirmée,
  une seule forme pour les six avertissements, « blanc ou nul », alerte à 90 jours, effacement à trois raisons.
- **Gate `conception`** : quatre contrôles de plus, et leurs défauts posés dans les tests. Un treizième parcours : un PV signé avant la fin du mandat, déposé après.
- **Architecture et ADR** : 0065, 0068, 0069 et 0070 amendés. [ADR 0072](../adr/0072-mutants-declares.md) proposée, pour les mutants déclarés.
- **[Plan de gestion des vulnérabilités](../conception/plan-vulnerabilites.md)** : la structure, les composants et les dépendances.

### Décidé par le PO

- L'effacement attend la remise du dossier pour tout syndic sortant : échu, révoqué ou démissionnaire. À confirmer par l'ASBL avant toute donnée réelle.

### Décidé par délégation du PO

- Aucun exercice clos touché : pas d'écriture corrective. Mauvais droits corrigés : aucun montant ne bouge. Trace d'un avertissement : lue par qui lit déjà l'acte.
- « Mettre les lignes encore vides à » : trois choix, sans « Blanc ou nul ».
- Le jour de l'assemblée se compare à la fin du mandat selon qui l'a convoquée. L'ouverture d'un accès est définie, et ne change pas avec un mot de passe reposé.

### Pas fait

- Le modèle, le PRD et la matrice ne disent pas encore ces points. La sécurité, la maquette et les stories suivent les anciennes règles.
- Le gate `mutants` est décidé, pas écrit. Le catalogue n'existe pas.
- Le résultat de `harness/ci.sh` sur ce commit est dans le compte rendu de la remise. Rien n'est poussé.

## Troisième passe : la sécurité portée dans le contrat, l'architecture et les ADR

- **Autorisé par** : la session principale. Base : `63dbf07a`. Le modèle et le PRD font foi

### Fait

- **Contrat** : toujours 80 points d'API. Lecture du dossier fermée après quatre-vingt-dix jours et forme réduite, jour et convocateur relus, homonymes,
  PV périmé, pièce altérée, part et réserve, origine, limites par origine.
- **Gate `conception`** : trois contrôles de plus, et leurs défauts posés dans les tests. Le parcours du PV nomme le document signé.
- **Architecture** : § 2, 4, 5, 7 à 10 et 15. **ADR** amendés : 0064, 0065, 0067, 0068 et 0069. **ADR 0072** complétée, toujours proposée.
- **Feuille de route et `PROJET.md`** : 30 exigences, validation à rejouer. **Plan des vulnérabilités** : trois faiblesses sans objet, avec leur décision.

### Décidé par délégation du PO

- Une personne sortante ne dépose aucune pièce pour sa remise. La personne qui a lu un avertissement est gardée, et montrée à personne.
- Aucune adresse de retour après la connexion. Documents fabriqués dans le serveur, sans programme externe.
- AES-256-GCM pour les pièces, SHA-256 ou plus forte pour les empreintes, minimum d'OWASP pour Argon2id, quinze caractères.
- `unsafe` interdit. clippy et Opengrep bloquent pour leurs règles, CodeQL montre.
- ADR 0072 : `test_prevu`, « à placer » compté, ligne « Fait » dans la story, liste des faiblesses sans objet.

### Pas vérifié

- Ce que le support de Rust par Opengrep couvre au juste ; un réglage d'actix-web pour le délai du corps ; le rendu de Typst et de rust_xlsxwriter.
- Les délais, parts, réserves et seuils sont des hypothèses : rien ne se mesure sans code.

### Pas fait

- Stories et maquette suivent encore les anciennes règles. Le tableau de `securite.md`, § 6, dit encore « à reprendre » : à l'architecte sécurité.
- L'ADR 0072 attend la signature du PO. Le catalogue garde ses commentaires « # test : » : à reprendre par le Veilleur mutants.
- Le résultat de `harness/ci.sh` sur ce commit est dans le compte rendu de la remise. Rien n'est poussé.

## Quatrième passe : finition avant la validation

- **Autorisé par** : la session principale. Base : `978c7e1f`
- **Fait** : le refus d'une remise incomplète n'invite plus à joindre une pièce. Il dit d'expliquer, ou de choisir une pièce déjà au dossier. L'architecture, § 4,
  dit d'où vient une pièce. Toujours 80 points d'API.
- **Relu** : les douze stories neuves, comparées à l'architecture et au contrat. Les écarts sont dans le compte rendu de la remise ; aucune story n'est modifiée.
- **Pas fait** : la maquette. Rien n'est poussé.

## Cinquième passe : KoproGo obéit

- **Autorisé par** : la session principale. Base : `8989d5ab`
- **Contrat** : un avertissement par acte, vingt et un cas sur vingt-cinq routes, avec une empreinte à renvoyer. Vingt mentions. Chaque refus classé dans l'un des cinq
  cas. `preparer` et `fin_votee` pour un titre de syndic. 408, 413 et 415 déclarés. `GET /moi/donnees` dit usages et droits. Toujours 80 points d'API.
- **Gate `conception`** : un contrôle de plus, « avertissements », éprouvé d'abord rouge sur l'ancien contrat, puis par les défauts remis dans les tests.
- **Architecture** : § 4, 5, 7, 11 et 15. **Matrice** : le titre décidé par le PO, aucune lecture de plus. **ADR** amendés : 0064, 0065, 0066, 0068 et 0069. **ADR 0072**
  complétée, toujours proposée.
- **À signer par le PO** : l'ADR 0072 ; le vingtième amendement de l'ADR 0065.
- **Pas tranché** : P-1 à P-6, les mentions légales, la licence « version 3 seulement ».
- **Pas fait** : stories, `securite.md`, catalogue des mutants et maquette suivent encore les anciens refus. README et CONTRIBUTING disent « AGPL-3.0 ».
  Le résultat de `harness/ci.sh` est dans le compte rendu de la remise. Rien n'est poussé.

## Sixième passe : écarts relevés par la sécurité

- **Autorisé par** : la session principale. Base : `61b0e1e5`
- **Empreinte** : elle couvre aussi la demande, mise en forme, et seulement les faits montrés. La clé d'idempotence compare sous la même forme.
- **Remise incomplète** : architecture, contrat et matrice disent la même chose. Elle se relit et se complète par les routes déjà là. Toujours 80 points d'API.
- **Preuve** : la personne qui a lu un avertissement n'entre pas dans ce qui est signé (ADR 0067).
- **Quotités corrigées** : une situation neutre pour l'administratrice, à la place de deux.
- **Gate `conception`** : quatre contrôles précisés, éprouvés par des défauts remis : la remise incomplète relue, la remise complétée, son retard, et un fait fermé à
  l'administratrice.
- **Pas tranché** : P-6. **À accorder** : FR-012 donne encore l'année close dans l'avertissement ; le modèle, A5, dit encore « remise déclarée ».
- **Pas fait** : stories et maquette. Rien n'est poussé.

## Septième passe : dernières retouches avant le Scrum Master

- **Autorisé par** : la session principale. Base : `7f879b27`
- **Décision prise hors de KoproGo** : le seuil dit le jour de l'assemblée, l'acte modificatif la cite aussi après l'inscription, la marque se lit sur l'acte.
- **Réponse rejouée** : elle ne rend jamais plus que ce que la personne peut lire au moment du rejeu. Règle, test et défaut à remettre écrits (ADR 0068).
- **SEC-029** : FR-008 et FR-031 ajoutés. **Raison d'une seconde séance** : G6 et G14.
- **Assemblée préparée** : elle se remplace avant l'envoi, par la route qui la prépare. Toujours 80 points d'API, aucun droit de plus.
- **Gate `conception`** : deux contrôles de plus, éprouvés d'abord rouges : assemblée remplacée, décision prise hors de KoproGo.
- **Pas couvert** : reporter ou annuler une assemblée déjà convoquée ; retirer un point.
- **Pas fait** : stories, `securite.md`, catalogue et maquette. Rien n'est poussé.

## Huitième passe : contrat accordé au modèle et au PRD

- **Autorisé par** : la session principale. Base : `cf3c98dd`
- **Contrat** : reste d'un budget, nature du point qui change les quotités, échéance des 90 jours, note de crédit sans pièce, jour d'assemblée à venir, fait déjà lu,
  constat en attente. Détail : ADR 0068, vingtième amendement. Toujours 80 points d'API, aucun droit de plus.
- **Classement** : « deja_remise » passe au cas 4, « deja_convoquee » reste au cas 2.
- **Gate `conception`** : `arrondi()` traite un montant négatif comme le positif (C13). Test vu rouge, puis vert ; défaut remis, rouge de nouveau.
- **Déjà réglé** : la règle des exemples de réussite cités par leur nom (architecture, § 11) et la note « Tue : » (ADR 0072).
- **Pas fait** : modèle, PRD, stories, `securite.md`, catalogue et maquette. Rien n'est poussé.

## Neuvième passe : ce qui se lit en tenant la séance, et « toutes mes données »

- **Autorisé par** : la session principale. Base : `351e27b6`. Choix décidés par délégation du PO.
- **Contrat** : l'observation d'un occupant n'est plus dans l'exemple montré après le PV transmis. `VoixSansDroit`, `MonAvertissement`, `decision_attaquee` et la base de
  chaque sorte de données sont neufs. Toujours 80 points d'API.
- **Preuve** : un sel par acte, qui ne sort pas ; vérification dans le serveur ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27)).
- **Observations** : effacées par l'étape du jour, et de nouveau après une restauration ([ADR 0071](../adr/0071-livraison-a-sluis.md#dixième-amendement-du-2026-12-27)).
- **Gate** : deux contrôles, `seance_mal_gardee` et `mes_donnees_mal_dites`, écrits rouges d'abord. Le calcul d'un vote couvre aussi la majorité absolue.
- **Pas fait** : le PO n'a pas répondu à P-1 à P-6. Ni modèle, ni PRD, ni story, ni maquette touchés. Rien n'est poussé.

## Dixième passe : la fin d'un litige et le délai de trois mois

- **Autorisé par** : la session principale. Base : `c99168f6`. Choix décidés par délégation du PO.
- **Contrat** : la fin sans jugement s'inscrit, se remplace et s'annule par la route des litiges. Un jugement remplace une fin, et se corrige avec `remplace`. `fins` et
  `jugements` se lisent avec le litige ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-deuxième-amendement-du-2026-12-27)). Toujours 80 points d'API, aucun droit de plus.
- **Partie adverse** : ni pièce, ni marque, ni avertissement, dans toutes les sorties. Le dossier de vente ne les montre à personne.
- **Observations** : la plus tardive des échéances, et le bon délai après une restauration ([ADR 0071](../adr/0071-livraison-a-sluis.md#dixième-amendement-du-2026-12-27)).
- **ADR 0067** : le statut dit que le troisième amendement attend la signature du PO.
- **Gate** : un contrôle, `litiges_mal_dits`, écrit rouge d'abord, puis éprouvé par onze défauts remis.
- **Pas fait** : ni modèle, ni PRD, ni story, ni maquette, ni fiche des données personnelles touchés. Rien n'est poussé.

## Onzième passe : fin de mandat, litiges corrigés et effacement simple

- **Autorisé par** : la session principale. Base : `b790bf34`. La fin du mandat par deux administratrices suit une décision du PO ; le reste est décidé par
  délégation.
- **Contrat** : la clôture d'un titre se prépare et se confirme ; un jugement dit à part l'issue et l'effet ; un litige se corrige et peut citer celui d'avant
  ; la preuve
  ne dit que rang, date et empreinte ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-troisième-amendement-du-2026-12-27)). Toujours 80 points d'API.
- **Retiré** : la décision attaquée, l'échéance liée aux litiges et sa table. Les observations s'effacent au PV transmis, au plus tard quatre mois après
  l'assemblée. Une
  ligne « PV transmis » au journal suffit ([ADR 0071](../adr/0071-livraison-a-sluis.md#dixième-amendement-du-2026-12-27)).
- **Modèle** : une seule ligne ajoutée, dans la table des avertissements.
- **ADR 0067**, troisième amendement : forme de ce qui est haché, version de la clé des empreintes, vérification par un expert ou un juge. **À signer par le PO.**
- **Gate** : `litiges_mal_dits` et `dossiers_mal_montres` suivent la règle neuve, écrits rouges d'abord, puis éprouvés par des défauts remis.
- **Pas fait** : PRD, `securite.md`, stories et maquette. Rien n'est poussé.
