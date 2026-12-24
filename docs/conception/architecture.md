# Architecture : KoproGo 0.1.0

- **Statut** : acceptée par @gilmry le 2026-12-24. Mise à jour le même jour après les décisions D1 à D14, les
  trois droits validés par le PO et les choix faits par délégation. Les ADR 0064 à 0066 et 0068 à 0070
  portent chacune leur amendement daté
- **Date** : 2026-12-24
- **Vient de** : [PRD](prd.md), [modèle de domaine](../domaine/modele-de-domaine.md),
  [contrat d'API](../../openapi/koprogo.openapi.json)
- **Archétype** : application complète (écran et serveur) qui garde un état
- **Décisions** : ADR [0062](../adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) à
  [0071](../adr/0071-livraison-a-sluis.md), résumées en section 13

## 1. Vue d'ensemble

Un seul programme, une base, cinq modules. Les dépendances vont vers le centre.

```
 navigateur ──► http ──► application ──► domain
                              ▲
                adapter ──────┘   PostgreSQL · preuve · clés · fichiers · courriel · horloge
```

Une demande suit toujours le même chemin :

```
 1. session          qui êtes-vous ?                         401
 2. service d'accès  quel titre, dans quel état, aujourd'hui ?  404 ou 403
 3. cas d'usage      ce titre permet-il cette action ?       403
 4. domaine          la règle est-elle respectée ?           422, avec l'article
 5. transaction      ouverte pour cette ACP seulement
 6. preuve           signée et écrite avec l'acte
 7. annonce          mise en file dans la même transaction
```

Si une étape échoue, rien n'est écrit.

## 2. Domaine

Rust pur : ni web, ni base, ni horloge, ni hasard. Les règles sont dans les constructeurs : un
objet invalide ne peut pas exister.

| Module | Objets principaux | Règles |
|---|---|---|
| `titres` | Personne, Titre, Mandat, Délégation, Preuve du syndic, Dépannage, table des capacités | T, M, S |
| `statuts` | ACP, ActeDeBase, Lot, Quotité, Détention, RèglePropre, Clé | B |
| `assemblee` | Assemblée, Point, Requête, Quorum, Majorité, Vote, PV, Décision, Jugement, Litige | G, A7, A8, C15 |
| `comptes` | Centimes, Compte de l'ACP, Budget, Contrat, Charge, Part, Appel, Mouvement, Exercice, Décompte de vente | C, sauf C7 et C15 |
| `dossier` | Pièce, Passation, Vente, Lien, lecture des annonces | A, C7, M5, M6 |

Sont communs aux cinq : `Acte` (brouillon, puis validé), `Fondement`, `PieceId`, `Avis` (ce qu'il faut
annoncer, et à qui), `Jour` (calendrier de Bruxelles) et `Refus` (numéro de règle, article, action possible).

Le sens des dépendances ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md)) :

```
 comptes ──► assemblee ──► statuts ──► titres
 dossier ──► les quatre autres
```

- **Le litige est dans `assemblee`.** Un jugement y produit les effets d'une décision (A7). `comptes` y lit
  l'issue du procès et les personnes dispensées des frais (C14) ; `dossier` y lit la partie adverse, à qui il
  cache la correspondance (C15).
- **Une vente se joue dans `dossier`**, qui demande deux actes : à `comptes` le décompte (C8, C13), à
  `statuts` le nouveau titulaire, une fois l'acte confirmé. Chaque module écrit ses propres actes. Aucun
  ne connaît la vente.
- **Une décision antérieure** (A8) se reconnaît à une seule chose : la date de son assemblée, comparée à celle
  de l'inscription de l'ACP. Le type qui fonde un pouvoir ou une délégation ne peut pas en contenir une.

Trois calculs n'existent qu'à un seul endroit : le **quorum**, la **majorité** et la **répartition
au centime**.

### Qui peut quoi

Table unique, écrite dans le domaine ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md)).
Ce qui n'y est pas est refusé. La [matrice des rôles](matrice-des-roles.md) la détaille, point
d'API par point d'API.

| Capacité | Copro. | Conseil | Commiss. | Syndic | Comptable externe | Délégué |
|---|---|---|---|---|---|---|
| Lire statuts, décisions, pièces communes | oui | oui | oui | oui | oui | selon délégation |
| Lire toutes les pièces de gestion | non | oui | oui | oui | celles des comptes | selon délégation |
| Lire sa propre part | oui | non | non | non | non | non |
| Lire les soldes de tous | non | oui | oui | oui | oui | selon délégation |
| Demander la liste des participants | oui | non | non | oui | non | non |
| Proposer un point | oui | au nom du conseil | non | non | non | non |
| Signer et déposer une requête | oui | non | non | non | non | non |
| Composer, convoquer, tenir la séance, déposer le PV | s'il convoque | s'il convoque | non | oui | non | non |
| Inscrire règles, contrats, litiges, budgets, ventes | non | non | non | oui | non | non |
| Encoder une charge ou un encaissement, annuler son propre brouillon | non | non | non | oui | oui | si confié |
| Valider une charge, préparer un paiement, appeler | non | non | non | oui | si une décision le dit | si une décision le dit |
| Déposer un rapport de contrôle | non | oui | oui | non | non | non |
| Préparer une délégation | non | non | non | oui | non | non |

À lire avec six précisions :

- **Un titre à la fois.** Paul, copropriétaire et membre du conseil, choisit. Son titre de conseil ne
  lui montre pas sa propre part.
- **Syndic échu** : convoquer, faire la reprise des comptes, encoder, valider et payer l'urgent avec un
  motif visible de tous, transmettre. **Syndic sortant** : transmettre, et ne rien lire de postérieur à son
  départ. S'il a un lot, son titre de copropriétaire ne change pas (T3).
- **Sans syndic** : le conseil convoque pour en nommer un. À défaut, le président de la dernière
  assemblée, puis des copropriétaires ayant un cinquième des quotités. La personne qui a convoqué tient
  la séance, pour cette assemblée seulement (M21). Elle écrit un seul point, nommer un syndic, et dépose
  procurations et PV. Aucun paiement.
- **Requête restée trente jours sans suite** : un signataire convoque, sur les points de la requête et sur eux
  seuls (G3).
- **Syndic provisoire, administrateur provisoire** : les seules missions de la décision ou du jugement.
- **Administratrice** : aucune ligne ici. Elle agit sans titre (S6), pour ce qu'elle inscrit : titres,
  statuts, titulaires, jugements, preuves du syndic. Elle confirme un titre préparé par un PV, une délégation
  préparée par le syndic, le titulaire après une vente. Pour cela elle lit une seule pièce, et plus après. Le
  reste d'une ACP ne se lit qu'en dépannage.

Le PO a décidé ce que lit un comptable externe (T9), qui signe une requête (G23), qui dépose un rapport de
contrôle (M22). Que le conseil propose un point en son nom (G23) et que chacun annule son propre brouillon (A2)
est décidé par délégation du PO. La [matrice](matrice-des-roles.md#mise-à-jour-du-2026-12-24) dit
l'origine de chaque changement.

La liste `droits` d'une réponse vient de cette table, par le même code que l'autorisation. Elle aide l'écran à
cacher un geste. Le serveur ne la relit jamais : chaque appel est contrôlé de nouveau.

## 3. Application

Un cas d'usage par action du contrat. Chacun reçoit un accès, jamais un identifiant d'ACP nu.

| Port | Rôle | En production | En essai |
|---|---|---|---|
| `Depots` | lire et écrire, dans une transaction ouverte par un accès | PostgreSQL | PostgreSQL jetable, mémoire |
| `Preuve` | sceller et vérifier | Kongruenz, clé dans OpenBao | Kongruenz, clé locale |
| `Chiffreur`, `CoffreDeCles` | protéger une fiche ou une pièce | OpenBao, base de clés | clé locale |
| `Fichiers` | garder un fichier chiffré | stockage S3 | dossier temporaire |
| `Courriel` | envoyer | relais SMTP | boîte de capture |
| `Horloge`, `Hasard` | dates, identifiants, sels | système | valeurs fixées |
| `Comptabilite` | tenir les comptes d'un exercice | régime simplifié | le même |

Une version d'essai est refusée hors développement : le serveur ne démarre pas.

**Travail de fond** : une boucle dans le serveur envoie les courriels en file et prévient d'un
mandat échu ou d'un titre qui attend sa confirmation depuis deux jours. Elle ne décide rien : l'état d'un
titre se calcule à chaque lecture. Deux serveurs peuvent tourner sans envoyer deux fois.

**Annonce** : l'acte, sa preuve et son annonce sont dans la même transaction. Le courriel part après. Un
courriel en échec n'annule ni l'acte, ni l'annonce : elle reste à lire dans KoproGo, et la liste des personnes
à prévenir sur papier est donnée au syndic.

## 4. Infrastructure du serveur

- **SQL à la main** (`sqlx`), paramètres toujours liés, lecture et écriture séparées.
- **Tables** : celles du [PRD](prd.md), section 10. Chacune a `acp_id`, sauf `personnes`, `fiches`,
  les comptes et sessions, et la preuve, dont le flux est l'ACP.
- **Datés, jamais modifiés** : `comptes_acp`, `preuves_du_syndic`, `mouvements_de_seance`. Une correction est une
  ligne de plus.
- **Clés composées** `(acp_id, id)` entre tables d'ACP.
- **Deux bases** : les données, et les clés enveloppées.
- **Deux comptes par base** : propriétaire pour les migrations, application sans privilège.
- **Erreurs typées** jusqu'à l'écran. Un refus dit la règle, l'article et quoi faire. Une panne dit un
  numéro à communiquer, et rien de l'intérieur.
- **Fichiers** : type vérifié sur le contenu, 20 Mo au plus, chiffrés avant l'envoi, servis en
  téléchargement et jamais affichés par le serveur.

## 5. Écran

- Pages Astro statiques, îlots Svelte pour ce qui bouge. Un dossier par module.
- Client généré depuis le contrat. Aucune adresse écrite à la main.
- L'écran n'applique aucune règle : ni majorité, ni part, ni droit. Il affiche ce que le serveur dit.
- Textes français dans des fichiers à part. Clavier, 360 px, WCAG 2.1 AA, page sous 300 Ko.
- Aucune ressource chargée d'un autre site : ni police, ni mesure d'audience.
- Politique de contenu stricte, sans script en ligne non signé.

## 6. Infrastructure d'exploitation

Hors de ce dépôt ([ADR 0071](../adr/0071-livraison-a-sluis.md)). KoproGo livre une image et dit ce
qu'elle attend. Correspondance avec l'annexe A d'ISO 27001:2022 :

| Contrôle | KoproGo | Sluis |
|---|---|---|
| A.5.9 inventaire | composants listés à chaque image (SBOM) | machines et services |
| A.5.15 contrôle d'accès | titres, second facteur, comptes de base séparés | accès aux machines |
| A.8.8 vulnérabilités | analyse des dépendances | correctifs du système |
| A.8.13 sauvegardes | essai de restauration du schéma et des clés | sauvegarder et restaurer |
| A.8.15 journaux | faits sans donnée personnelle | garder hors de la machine |
| A.8.24 cryptographie | une clé par personne et par ACP, preuve signée | le coffre et sa clé maîtresse |
| A.8.32 changements | gates, étiquette, migrations compatibles | accord humain, retour arrière |

## 7. Intégration continue

Une commande, la même partout : `bash harness/ci.sh`. Bash, git et Docker suffisent.

| Gate | Prouve | Quand |
|---|---|---|
| `secrets` | aucun secret dans le dépôt | déjà |
| `conception` | contrat, règles, stories, matrice et liens tenus ensemble ; douze parcours joués sur le contrat et la matrice ; calculs des exemples refaits | déjà |
| `architecture` | couches, sens des modules, aucun cas d'usage sans accès | squelette |
| `unit` | domaine et cas d'usage | squelette |
| `contrat`, `conformite` | code, écran et serveur suivent le contrat | squelette |
| `integration` | politiques de lignes, actes immuables, compte sans privilège | squelette |
| `trace-sec` | chaque exigence de la section 10 a son test | squelette |
| `plancher` | dépendances connues et sans faille grave non traitée | squelette |
| `scenarios` | les scénarios BDD passent par les cas d'usage | incrément 1 |
| `e2e`, `visuel` | les flux du PRD, dans un vrai navigateur | incrément 1 |
| `mesure` | latence, mémoire, poids des pages | incrément 1 |

En PR, GitHub joue les gates rapides. Les plus lourds se jouent sur le poste, puis sur `main`.

## 8. Surveillance

- « Vivant » et « prêt », hors du contrat public.
- Mesures sur un port interne : durée des réponses, refus par règle, courriels en attente, âge de la
  dernière preuve, résultat de la vérification quotidienne des chaînes.
- Trois alertes à donner à Sluis : chaîne rompue, coffre injoignable, file de courriels bloquée.
- Le plan de gestion des vulnérabilités est un livrable à part, à écrire avant la première recette.

## 9. Données et flux

### Données gardées

| Donnée | Niveau | Personnelle | Où | Chiffrée par l'application |
|---|---|---|---|---|
| Fiche : nom, adresse, courriel, téléphone | confidentiel | oui | base | oui, clé de la personne |
| Mot de passe, session, codes de secours | confidentiel | oui | base | empreintes seulement |
| Secret du second facteur | confidentiel | oui | base | oui, clé de la personne |
| Votes, présences, soldes, titres | confidentiel | oui, par identifiant | base | non : il faut les calculer |
| Statuts, lots, budgets, décisions | interne à l'ACP | peu | base | non |
| Textes libres : points, motifs, PV | interne à l'ACP | possible | base | non, l'écran déconseille d'y mettre un nom |
| IBAN d'un fournisseur | confidentiel | parfois | base | oui, clé de l'ACP |
| Comptes de l'ACP (`comptes_acp`) | confidentiel, montré à qui doit payer | non | base | oui, clé de l'ACP |
| Compte copié sur un appel envoyé | confidentiel, montré à qui doit payer | non | base | oui, clé de l'ACP |
| Coordonnées à inscrire, d'un titre ou d'une vente à confirmer | confidentiel | oui | base | oui, clé de l'ACP ; effacées à la confirmation |
| Noms cités sans compte : fournisseur, mandataire d'un jour, partie adverse | interne à l'ACP | oui | base | oui, clé de l'ACP |
| Bulletins notés en séance | confidentiel | oui, par identifiant | base | non ; montrés à qui tient la séance jusqu'au PV transmis |
| Annonces | interne à l'ACP | identifiants | base | non |
| Pièces | confidentiel | oui | stockage | oui, clé de l'ACP |
| Preuve | interne à l'ACP | identifiants | base | non, signée |
| Clés enveloppées | secret | non | base de clés | oui, clé maîtresse |

### Flux internes

| De → vers | Protocole | Porte | Chiffré en transit | Autorisé par |
|---|---|---|---|---|
| navigateur → serveur | HTTPS | ce que le titre permet | oui | contrat d'API |
| serveur → bases | PostgreSQL | toutes les données | oui, exigé hors développement | ADR 0065 |
| serveur → coffre | HTTPS | clés enveloppées, empreintes à signer | oui | ADR 0067, 0069 |
| serveur → fichiers | HTTPS (S3) | pièces déjà chiffrées | oui | ADR 0069 |

### Flux externes

| Tiers | Sens | Protocole | Porte | Chiffré | Autorisé par |
|---|---|---|---|---|---|
| Relais de courriel, choisi par Sluis dans l'Union | sortant | SMTP avec TLS | adresse, convocation ou annonce. Ni montant, ni IBAN, ni donnée d'un autre | oui | FR-021, FR-046 |
| Notaire, par lien signé | entrant | HTTPS | un dossier de vente | oui | FR-043 |

Rien d'autre ne sort. Ni banque, ni BCE, ni mesure d'audience, ni intelligence artificielle. Un flux
absent de ces tables n'est pas autorisé.

### Frontières de confiance

| Passage | Ce qui entre | Ce qui est cru sans autre contrôle |
|---|---|---|
| navigateur → serveur | tout corps, tout en-tête, tout fichier | rien : session, titre, règle et forme sont vérifiés à chaque appel |
| une ACP → une autre | aucun passage | rien : `AccesAcp`, puis politique de lignes |
| syndic → administratrice | un titre, une délégation ou une vente à confirmer, avec sa pièce | la pièce : c'est une personne qui la lit |
| personne qui encode → ACP | nom d'un tiers, IBAN, date et contenu d'une pièce | la vérité de la pièce : KoproGo vérifie la forme, jamais le fond |
| lien de notaire → dossier de vente | un jeton | sa possession, jusqu'à sa fin ou son retrait |
| serveur → base, coffre, fichiers | actes, clés enveloppées, fichiers chiffrés | celui qui administre le serveur (S5) |

### Segmentation

Le serveur n'appelle que ses cinq voisins : deux bases, coffre, stockage, relais. L'entrée HTTPS n'atteint que le
serveur. `migrate` et la commande d'administration ne sont joignables par aucune route. Les données et les clés se
sauvegardent à deux endroits. Le détail, et le partage entre KoproGo et Sluis, sont dans
[sécurité, § 4](securite.md#4-segmentation-des-flux).

### Le compte de l'ACP : les faits

Le compte où payer figure sur chaque appel. Le changer change où va l'argent de tous. L'analyse de cette menace
est dans [sécurité](securite.md) (SEC-019). Ce que l'architecture en dit :

- **Qui** : le syndic en cours, par `POST /acps/{acp}/regles`. Ni un délégué, ni le comptable externe, ni
  l'administratrice.
- **Avec quoi** : un document de la banque au nom de l'ACP (C1), et le second facteur exigé du syndic. Personne
  d'autre ne confirme.
- **Ce que le serveur vérifie** : la forme de l'IBAN et sa clé, deux comptes différents, la présence de la pièce.
  Il ne sait pas à qui est le compte.
- **Ce qui reste** : chaque version est datée et signée. L'ancienne se lit toujours.
- **Qui est prévenu** : tous les copropriétaires, dans la même transaction. Le courriel dit qu'un compte a
  changé, sans IBAN. L'IBAN se lit dans KoproGo.
- **Appels déjà envoyés** : ils gardent le compte qu'ils portaient. Seuls les suivants prennent le nouveau.
- **Qui lit les deux comptes** : aujourd'hui, tous ceux qui lisent les règles propres.
- **Délai** : aucun, entre le changement et le premier appel qui s'en sert.

C'est l'inverse de SEC-011, qui parle du compte d'un **fournisseur** : là, `iban_change` prévient, et un
paiement vers un autre compte que celui de la charge validée est refusé.

## 10. Menaces

**Frontières** : le navigateur, chaque ACP envers les autres, le serveur envers la base, le produit
envers ceux qui l'exploitent.

Le modèle de menaces, le défaut que chaque test doit voir et les sources sont dans [sécurité](securite.md). Cette
table fait foi pour la liste. Aucune menace n'est avérée, puisqu'il n'y a pas de code. Chaque exigence est citée par
au moins un test `@security`, qui échoue quand la protection manque.

| Exigence | Menace (STRIDE) | Réponse | Vérifiée par |
|---|---|---|---|
| **SEC-001** | Lire une autre ACP en changeant un identifiant, ou avec le titre d'un autre (I) | accès typé, titre lié à la personne, politique de lignes, 404 | FR-005, chaque route |
| **SEC-002** | Citer l'objet ou la personne d'une autre ACP dans un corps (T, I) | clé étrangère composée ; une personne n'est citée que si elle a ou a eu un titre ici | FR-005, FR-036 |
| **SEC-003** | Agir avec un titre clos, échu, à confirmer ou insuffisant (E) | état calculé à chaque appel, table unique | FR-004, FR-006, FR-008 |
| **SEC-004** | Prendre un compte par essais ou vol de mot de passe (S) | ralentissement, mots de passe connus refusés, second facteur, code à usage unique | FR-003 |
| **SEC-005** | Garder une session volée (S) | révocation immédiate, cookie strict, douze heures au plus | FR-003 |
| **SEC-006** | Savoir si une personne a un compte (I) | même réponse, même durée, sur toutes les routes | FR-002, FR-003, FR-006 |
| **SEC-007** | Retoucher ou supprimer un acte en base (T, R) | déclencheur, puis chaîne signée | FR-011, FR-041 |
| **SEC-008** | Couper la fin de la chaîne (T, R) | dernière empreinte imprimée sur les documents remis, et gardée hors de la base | FR-041 |
| **SEC-009** | Valider un acte sans preuve (R) | une seule transaction | FR-041 |
| **SEC-010** | Envoyer une majorité, une part ou une ACP depuis l'écran (T) | champ inconnu refusé, calcul au serveur | FR-020, FR-031 |
| **SEC-011** | Détourner un paiement en changeant l'IBAN d'un fournisseur (T) | nouvelle validation, montrée au conseil ; tout IBAN jamais payé est signalé | FR-032 |
| **SEC-012** | Déposer un fichier piégé (T, E) | types admis lus dans le contenu, nom neutralisé, téléchargement seul | FR-040 |
| **SEC-013** | Deviner, retrouver ou faire suivre un lien de notaire (S, I) | 256 bits de hasard, empreinte gardée, trente jours au plus, retrait, trace, jeton absent des journaux | FR-043 |
| **SEC-014** | Abuser du rôle d'administratrice (E, I) | aucun titre pour soi, par aucun chemin ; un dépannage à la fois, motivé et annoncé | FR-004, FR-007, FR-013 |
| **SEC-015** | Trouver un nom, un IBAN ou un jeton dans un journal ou une erreur (I) | identifiants seulement, contrôle automatique | FR-041, FR-045 |
| **SEC-016** | Faire agir une personne connectée à son insu (T) | cookie `SameSite=Strict`, origine vérifiée, un seul moyen de s'identifier | FR-003 |
| **SEC-017** | Épuiser le serveur (D) | tailles, listes et nombres bornés, délais, débit et volume limités | contrat, `mesure` |
| **SEC-018** | Contourner le second facteur, ou agir avec une session volée (S, E) | un nouveau lien ne le lève pas, le remplacer exige de l'avoir passé, un geste sensible exige un code récent | FR-003 |
| **SEC-019** | Détourner les appels en changeant le compte de l'ACP (T) | pièce de la banque, second facteur récent, jamais dans le passé, annonce à tous, compte neuf signalé sur l'appel | FR-014, FR-033, FR-046 |
| **SEC-020** | Prendre l'identité d'une personne par ses coordonnées (S) | courriel confirmé depuis la nouvelle adresse, ancienne prévenue, fiche existante jamais modifiée par un titre préparé | FR-002, FR-045 |
| **SEC-021** | Rejouer la demande d'un autre pour lire sa réponse (I, T) | clé liée à la personne, au titre et au contenu ; accès vérifié avant | FR-005, contrat |
| **SEC-022** | Faire exécuter un texte : base, écran, document, tableur, courriel (T, E) | paramètres liés, texte échappé, politique de contenu, cellules neutralisées | FR-020, FR-035, FR-046 |
| **SEC-023** | Falsifier un vote, ou lire celui d'un voisin (T, I) | bulletins relus avant le PV, fermés ensuite à tous, correction tracée, empreinte sur le PV imprimé | FR-023, FR-024 |
| **SEC-024** | Faire revenir par une sauvegarde ce qui était effacé ou révoqué (I, E) | effacements rejoués, sessions et liens annulés, clés gardées à part et moins longtemps | FR-045, A.8.13 |
| **SEC-025** | Obtenir un secret ou une clé, ou signer à la place du produit (I, S) | un secret par usage, aucun par défaut, clés non exportables | FR-041, squelette |
| **SEC-026** | Entrer par une dépendance ou une image modifiée (T, E) | versions figées, composants listés, empreinte, faille grave bloquante | `plancher` |
| **SEC-027** | Taire ou noyer l'annonce d'un geste grave (R) | annonce écrite avec l'acte, geste sensible nommé en premier | FR-046 |
| **SEC-028** | Ouvrir un flux non prévu, entrant ou sortant (I, E) | cinq voisins, aucune adresse suivie, mesures fermées à l'entrée | `integration`, Sluis |

**Risques acceptés, à dire aux ACP** : celui qui administre le serveur peut lire ce qu'il affiche (S5).
Une fausse pièce bien imitée peut tromper la personne qui la lit. Un code à six chiffres peut être relayé par une fausse
page. La liste complète est dans [sécurité, § 8](securite.md#8-risques-qui-restent-à-dire-aux-acp).

## 11. Tests

| Niveau | Où | Sur quoi |
|---|---|---|
| Unitaire | domaine | chaque règle, bornes comprises. Répartition et votes éprouvés par tirage au hasard |
| Cas d'usage | application | les quatre classes de chaque exigence |
| BDD | application, par les cas d'usage et un vrai service d'accès | les scénarios du PRD, en français |
| Intégration | PostgreSQL jetable | séparation, immutabilité, concurrence |
| Contrat | serveur réel | les 80 points d'API |
| Bout en bout | navigateur, avec un compte par rôle | les sept flux du PRD |

- Quatre classes par story : `@happy`, `@negative`, `@edge`, `@security`.
- Test rouge d'abord. Une fois corrigé, on remet le défaut : le test doit échouer.
- Une règle est faite quand un cas d'usage appelé par le produit la prouve.
- Pas d'objectif de couverture en pour cent. La mesure est : règles du modèle prouvées, sur toutes celles que lit
  le gate `conception`, moins celles qui sont hors de la 0.1.0 (B10, G20, K1 à K4).
- Un test compare la liste `droits` à la matrice, pour chaque rôle.

## 12. Du mot au code

Le code parle la langue du [modèle](../domaine/modele-de-domaine.md), en français, sans accent.

| Mot | Code | Table |
|---|---|---|
| ACP | `Acp`, `AcpId` | `acps` |
| Titre, mandat, délégation | `Titre`, `Mandat`, `Delegation` | `titres`, `delegations` |
| Acte de base, lot, quotité | `ActeDeBase`, `Lot`, `Quotite` | `actes_de_base`, `lots` |
| Détention | `Detention` | `detentions` |
| Assemblée, point, décision | `Assemblee`, `Point`, `Decision` | `assemblees`, `points`, `decisions` |
| Jugement, litige | `Jugement`, `Litige` | `decisions`, `litiges` |
| Compte de l'ACP | `CompteAcp` | `comptes_acp` |
| Charge, part | `Charge`, `Part` | `charges`, `parts` |
| Pièce | `Piece` | `pieces` |
| Preuve | `Preuve` | `audit_entrees`, nom donné par Kongruenz |

Un gate refuse les mots écartés par le modèle : organisation, client, unité, superadmin.

## 13. Décisions

| ADR | Décision | Difficile à défaire |
|---|---|---|
| [0064](../adr/0064-socle-et-decoupage-du-noyau.md) | un programme, sur le kit Rust de Foyer | non |
| [0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md) | accès tenu par le type, puis par la base | non |
| [0066](../adr/0066-actes-immuables-et-deux-dates.md) | actes immuables, deux dates | **oui** |
| [0067](../adr/0067-preuve-signee-par-kongruenz.md) | preuve signée avec Kongruenz, même transaction | **oui** |
| [0068](../adr/0068-contrat-d-api-materialise.md) | contrat écrit d'abord, tenu par des contrôles | en partie |
| [0069](../adr/0069-identite-et-donnees-personnelles.md) | comptes propres, second facteur, une clé par personne | **oui** |
| [0070](../adr/0070-petite-comptabilite-derriere-un-port.md) | centimes entiers, comptabilité remplaçable, TVA comprise | non |
| [0071](../adr/0071-livraison-a-sluis.md) | une image livrée à Sluis, déploiement dans un dépôt à part | en partie |

« Oui » vaut à partir de la première donnée réelle. D'ici là, tout se change.

## 14. Ce que la suite demandera

Vérifié le 2026-12-24 : rien ici n'empêche la comptabilité complète de la 0.2.0, ni une brique. Aucun de ces
points n'est ajouté à la 0.1.0.

**Comptabilité complète.** Elle se branche derrière le port `Comptabilite`, qui reçoit des faits, et change au
début d'un exercice (C17). Pour des écritures en partie double, il faudra en plus la nature de chaque dépense, la
dette par fournisseur et le solde de départ par fonds. Ils se complètent après coup, pièces en main.

**Une brique.** Elle dépend du noyau et passe par le même `AccesAcp` (K1, K2). Le noyau n'en nomme aucune : ni
module, ni table, ni champ. Deux manques à traiter avec la première brique, pas avant :

- l'activation par ACP (K3) n'a pas de place. Elle ira dans le module qui accueille les briques, pas dans `Acp` ;
- une brique doit savoir qu'un titre a pris fin. Elle le lit à chaque geste par `AccesAcp`, comme le noyau. Aucun
  signal n'est émis vers elle.

## 15. Ce qui reste ouvert

| Point | Qui | Avant |
|---|---|---|
| Format de preuve, schéma et registre des clés chez Kongruenz | PO | la première donnée réelle |
| TVA comprise dans la charge | un comptable | l'incrément 3 |
| Questions de droit du modèle, § 13 | un juriste | la fin de l'incrément 2 |
| Mémoire, latence, trente ACP pour un syndic | mesure | la fin de l'incrément 1 |
| Plan de gestion des vulnérabilités | agent, puis PO | la première recette |
