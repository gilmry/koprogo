# Architecture : KoproGo 0.1.0

- **Statut** : acceptée par @gilmry le 2026-12-24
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
| `titres` | Personne, Titre, Mandat, Délégation, Dépannage, table des capacités | T, M, S |
| `statuts` | ACP, ActeDeBase, Lot, Quotité, Détention, RèglePropre, Clé | B |
| `assemblee` | Assemblée, Point, Quorum, Majorité, Vote, PV, Décision | G |
| `comptes` | Centimes, Budget, Charge, Part, Appel, Mouvement, Exercice | C |
| `dossier` | Pièce, Passation, Vente, Lien, Annonce, Litige | A, C7, C8, C13 à C15, M5, M6 |

Sont communs aux cinq : `Acte` (brouillon, puis validé), `Fondement`, `Jour` (calendrier de
Bruxelles) et `Refus` (numéro de règle, article, action possible).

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
| Proposer un point, signer une requête | oui | non | non | non | non | non |
| Composer, convoquer, tenir la séance, déposer le PV | non | sans syndic | non | oui | non | non |
| Inscrire règles, contrats, litiges, budgets, ventes | non | non | non | oui | non | non |
| Encoder une charge ou un encaissement | non | non | non | oui | oui | si confié |
| Valider une charge, préparer un paiement, appeler | non | non | non | oui | si une décision le dit | si une décision le dit |
| Déposer un rapport de contrôle | non | oui | oui | non | non | non |
| Déléguer | non | non | non | oui | non | non |

À lire avec cinq précisions :

- **Un titre à la fois.** Paul, copropriétaire et membre du conseil, choisit. Son titre de conseil ne
  lui montre pas sa propre part.
- **Syndic échu** : convoquer, payer l'urgent avec un motif, transmettre. **Syndic sortant** :
  transmettre, et ne rien lire de postérieur à son départ.
- **Sans syndic** : le conseil convoque pour en nommer un. À défaut, le président de la dernière
  assemblée, puis des copropriétaires ayant un cinquième des quotités. La personne qui a convoqué tient
  la séance, pour cette assemblée seulement (M21). Aucun paiement.
- **Syndic provisoire, administrateur provisoire** : les seules missions de la décision ou du jugement.
- **Administratrice** : aucune ligne ici. Elle agit sans titre (S6), pour ce qu'elle inscrit. Elle ne
  lit le reste d'une ACP qu'en dépannage.

Trois lignes viennent d'une décision du PO du 2026-12-24 : ce que lit un comptable externe (T9), qui
propose un point ou signe une requête (G23), qui dépose un rapport de contrôle (M22).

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
mandat échu. Elle ne décide rien : l'état d'un titre se calcule à chaque lecture. Deux serveurs peuvent
tourner sans envoyer deux fois.

## 4. Infrastructure du serveur

- **SQL à la main** (`sqlx`), paramètres toujours liés, lecture et écriture séparées.
- **Tables** : celles du [PRD](prd.md), section 10. Chacune a `acp_id`, sauf `personnes`, `fiches`,
  les comptes et sessions, et la preuve, dont le flux est l'ACP.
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
| `secrets`, `conception` | en place | déjà |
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
| Relais de courriel, choisi par Sluis dans l'Union | sortant | SMTP avec TLS | adresse, convocation ou annonce. Ni montant, ni donnée d'un autre | oui | FR-021, FR-046 |
| Notaire, par lien signé | entrant | HTTPS | un dossier de vente | oui | FR-043 |

Rien d'autre ne sort. Ni banque, ni BCE, ni mesure d'audience, ni intelligence artificielle. Un flux
absent de ces tables n'est pas autorisé.

## 10. Menaces

**Frontières** : le navigateur, chaque ACP envers les autres, le serveur envers la base, le produit
envers ceux qui l'exploitent.

Toutes ces menaces sont plausibles : aucune n'est avérée, puisqu'il n'y a pas de code. Chaque
exigence est citée par au moins un test `@security`.

| Exigence | Menace (STRIDE) | Réponse | Vérifiée par |
|---|---|---|---|
| **SEC-001** | Lire une autre ACP en changeant un identifiant (I) | accès typé, politique de lignes, 404 | FR-005, chaque route |
| **SEC-002** | Citer l'objet d'une autre ACP dans un corps (T, I) | clé étrangère composée | FR-005, FR-036 |
| **SEC-003** | Agir avec un titre clos, échu ou insuffisant (E) | état calculé à chaque appel, table unique | FR-004, FR-006, FR-008 |
| **SEC-004** | Prendre un compte par essais ou vol de mot de passe (S) | ralentissement, second facteur, code à usage unique | FR-003 |
| **SEC-005** | Garder une session volée (S) | révocation immédiate, cookie strict | FR-003 |
| **SEC-006** | Savoir si un courriel est inscrit (I) | même réponse, même durée | FR-002, FR-003 |
| **SEC-007** | Retoucher ou supprimer un acte en base (T, R) | déclencheur, puis chaîne signée | FR-011, FR-041 |
| **SEC-008** | Couper la fin de la chaîne (T, R) | dernière empreinte imprimée sur les documents remis | FR-041 |
| **SEC-009** | Valider un acte sans preuve (R) | une seule transaction | FR-041 |
| **SEC-010** | Envoyer une majorité, une part ou une ACP depuis l'écran (T) | champ inconnu refusé, calcul au serveur | FR-020, FR-031 |
| **SEC-011** | Détourner un paiement en changeant l'IBAN (T) | nouvelle validation, montrée au conseil | FR-032 |
| **SEC-012** | Déposer un fichier piégé (T, E) | contenu vérifié, téléchargement seul | FR-040 |
| **SEC-013** | Deviner ou faire suivre un lien de notaire (S, I) | 256 bits de hasard, empreinte gardée, fin, retrait, trace | FR-043 |
| **SEC-014** | Abuser du rôle d'administratrice (E, I) | aucun titre pour soi, dépannage motivé et annoncé | FR-004, FR-007 |
| **SEC-015** | Trouver un nom dans un journal ou une erreur (I) | identifiants seulement, contrôle automatique | FR-041, FR-045 |
| **SEC-016** | Faire agir une personne connectée à son insu (T) | cookie `SameSite=Strict`, origine vérifiée | FR-003 |
| **SEC-017** | Épuiser le serveur (D) | tailles et pages bornées, délais, débit limité | contrat, `mesure` |
| **SEC-018** | Contourner le second facteur par une boîte de courriel volée (S, E) | un nouveau lien ne le lève pas, le remplacer exige de l'avoir passé | FR-003 |

**Risques acceptés, à dire aux ACP** : celui qui administre le serveur peut lire ce qu'il affiche (S5).
Une fausse pièce bien imitée peut tromper l'administratrice.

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
- Pas d'objectif de couverture en pour cent. La mesure est : règles du modèle prouvées, sur 103, moins
  celles qui sont hors de la 0.1.0.

## 12. Du mot au code

Le code parle la langue du [modèle](../domaine/modele-de-domaine.md), en français, sans accent.

| Mot | Code | Table |
|---|---|---|
| ACP | `Acp`, `AcpId` | `acps` |
| Titre, mandat, délégation | `Titre`, `Mandat`, `Delegation` | `titres`, `delegations` |
| Acte de base, lot, quotité | `ActeDeBase`, `Lot`, `Quotite` | `actes_de_base`, `lots` |
| Détention | `Detention` | `detentions` |
| Assemblée, point, décision | `Assemblee`, `Point`, `Decision` | `assemblees`, `points`, `decisions` |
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
| [0068](../adr/0068-contrat-d-api-materialise.md) | contrat écrit d'abord, tenu par quatre contrôles | en partie |
| [0069](../adr/0069-identite-et-donnees-personnelles.md) | comptes propres, second facteur, une clé par personne | **oui** |
| [0070](../adr/0070-petite-comptabilite-derriere-un-port.md) | centimes entiers, comptabilité remplaçable, TVA comprise | non |
| [0071](../adr/0071-livraison-a-sluis.md) | une image livrée à Sluis, déploiement dans un dépôt à part | en partie |

« Oui » vaut à partir de la première donnée réelle. D'ici là, tout se change.

## 14. Ce qui reste ouvert

| Point | Qui | Avant |
|---|---|---|
| Format de preuve, schéma et registre des clés chez Kongruenz | PO | la première donnée réelle |
| TVA comprise dans la charge | un comptable | l'incrément 3 |
| Questions de droit du modèle, § 13 | un juriste | la fin de l'incrément 2 |
| Mémoire, latence, trente ACP pour un syndic | mesure | la fin de l'incrément 1 |
| Plan de gestion des vulnérabilités | agent, puis PO | la première recette |
