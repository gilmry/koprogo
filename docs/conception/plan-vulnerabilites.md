# Plan de gestion des vulnérabilités

- **Statut** : structure, parts de l'architecte, de l'architecte sécurité (§ 1, 3, 4 et 5), d'AppSec (« Code » au § 2, relecture du § 3, § 7)
  du Pentester (« Produit qui tourne » au § 2, § 6) et du Veilleur mutants (ligne CWE du § 2, § 8) écrites le 2026-12-27, proposées. Ce qui dépend de Sluis ou de l'ASBL est « à convenir »
- **Repris le 2026-12-27 par l'architecte sécurité** : alerte et règlement européen au § 5, loi belge et niveau Essential au § 6
- **Attendu avant** : la première recette
- **Modèle** : `bmad/livrables/plan-vulnerabilites.template.md` du dépôt Foyer
- **Voir aussi** : [architecture](architecture.md), [sécurité](securite.md), [SECURITY.md](../../SECURITY.md),
  [ADR 0072](../adr/0072-mutants-declares.md), [preuves de sécurité](preuves-securite.md),
  [tests d'intrusion](tests-intrusion.md)

Les gates trouvent les failles. Ce plan dit qui décide, dans quel délai, et comment on le dit. **Le dépôt est public** : aucune faille ouverte ne se décrit ici.

## 1. Périmètre

*Rempli par l'architecte. Aucun code n'existe : cette liste est celle qui est prévue, pas une mesure. Le squelette la remplacera par la liste produite par le gate `plancher`.*

### Ce que KoproGo livre, et doit surveiller

| Composant | D'où il vient | Ce qui le fige | Incrément |
|---|---|---|---|
| Programme Rust : domaine, cas d'usage, routes | ce dépôt | le commit | 0 |
| Dépendances Rust : actix-web, sqlx, et ce qu'elles tirent | `kit-actix` à la révision notée dans `PROJET.md`, puis ce dépôt | `Cargo.lock` | 0 |
| Chiffrement, mots de passe, jetons : dépendances Rust à part, car une faille y touche des secrets | `kit-actix` | `Cargo.lock` | 0 |
| Kongruenz, pour la preuve signée ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md)) | son dépôt | `Cargo.lock`, à une révision | 0 |
| Écrans : Astro, Svelte et leurs outils de construction, dont une part finit dans la page | `kit-actix` | le verrou npm | 0 |
| Migrations SQL : politiques de lignes, déclencheurs, droits des comptes | ce dépôt | le commit | 0 |
| Image livrée à Sluis : programme et système de base | ce dépôt | l'empreinte de l'image ([ADR 0071](../adr/0071-livraison-a-sluis.md)) | 0 |
| Chaîne de construction : version de Rust, images des gates, actions GitHub | ce dépôt | version ou empreinte écrite | déjà |
| Outils des gates : bibliothèques Python du gate `conception`, bientôt cargo-nextest | ce dépôt | version et empreinte | déjà |

### Ce que KoproGo utilise, et que Sluis tient

| Composant | Ce que KoproGo en attend | Qui corrige |
|---|---|---|
| Les deux bases PostgreSQL | une version encore corrigée par ses auteurs | Sluis |
| Le coffre des clés, le stockage des pièces, le relais de courriel | de même | Sluis |
| L'entrée HTTPS, le système et les machines | de même | Sluis |

KoproGo dit à Sluis quelles versions il a éprouvées. Une faille chez un voisin qui oblige à changer KoproGo entre dans ce plan.

**Hors périmètre** : la branche `legacy`, archivée et jamais corrigée ([SECURITY.md](../../SECURITY.md)) ; les postes des utilisateurs.

**Responsable** : la personne qui maintient KoproGo. Elle est seule, et personne n'est nommé pour la remplacer.

Ce qui compense aujourd'hui, *par l'architecte sécurité* :

- les gates et les alertes tournent sans elle ;
- un signalement sans réponse a un recours, dit dans [SECURITY.md](../../SECURITY.md) ;
- rien n'est livré, et seules des données fictives sont permises.

Cela ne suffit plus avec une donnée réelle. **À convenir avant** : une seconde personne, nommée par le PO, qui reçoit les signalements et peut publier un
correctif ; avec Sluis, qui peut isoler ou arrêter le service si aucune des deux ne répond.

## 2. Identifier

*Dépendances, image et secrets : rempli par l'architecte. Code : par AppSec. Produit qui tourne : par le Pentester. Faiblesses connues : par le Veilleur mutants.*

| Source | Moyen | Quand | État |
|---|---|---|---|
| Dépendances Rust et npm | gate `plancher` : liste des composants et recherche de failles, par Trivy, depuis les verrous [1] | chaque PR | prévu, squelette |
| Provenance, licences, dépendances Rust retirées ou abandonnées | cargo-deny : `sources`, `licenses`, `bans`, `advisories` [3] | chaque PR, et chaque semaine | prévu, squelette |
| Nouvelles failles sans aucun commit | alertes et PR de sécurité de Dependabot, pour Cargo et npm [4] | en continu | actif pour les actions GitHub et Python ; Cargo et npm s'ajoutent avec leurs verrous |
| Image livrée | Trivy sur l'image construite | chaque image, puis chaque semaine sur la dernière livrée | prévu, squelette |
| Secrets | gate `secrets` | chaque PR | **déjà** |
| Exigences dont la preuve manque | gate `mutants` ([ADR 0072](../adr/0072-mutants-declares.md)) | PR, et avant une version | décidé, à écrire |
| Code : règles propres à KoproGo | clippy sur une liste courte, requêtes vérifiées à la compilation, motifs Opengrep de ce dépôt ([les dix-huit règles](preuves-securite.md#5-règles-de-codage-sûr)). Un écart bloque | chaque PR | prévu, squelette |
| Code : défauts généraux | CodeQL pour Rust, qui connaît actix-web et sqlx [12] : base, journaux, TLS, chemins, appels sortants [13]. À trier, ne bloque pas | chaque semaine, et avant une version | prévu, squelette |
| Code : exigences | un test par protection, et son défaut ([preuves](preuves-securite.md#2-les-preuves)) | chaque PR | prévu, avec chaque story |
| Code : ce qu'aucun outil ne voit | relecture AppSec d'une PR qui touche un accès, un secret, l'argent, une politique de lignes ou un voisin | ces PR | à convenir : une seule personne maintient KoproGo |
| Produit qui tourne : contrat | gate `conformite` du kit : Schemathesis joue le contrat contre le serveur réel | sur le poste, puis sur `main` | prévu, squelette |
| Produit qui tourne : analyse dynamique | OWASP ZAP, depuis le contrat et les parcours. Il n'attaque que la cible jetable. À trier | chaque semaine, et avant une version | à convenir : pas encore dans `kit-actix` |
| Produit qui tourne : essais d'une personne | les [65 scénarios](tests-intrusion.md#4-les-scénarios), sur une préproduction isolée à données fictives | 38 avant toute donnée réelle dans l'écran visé, 27 avant la release, 26 rejoués à chaque release | écrits, aucun joué |
| Produit qui tourne : part de Sluis | flux, certificats, journaux, alertes, restauration (TI-46 à TI-55) | huit avant toute donnée réelle, deux avant la release, dont quatre rejoués à chaque release | à convenir avec Sluis |
| Faiblesses connues (CWE) reliées aux exigences | [catalogue des mutants](../../tests/mutants/catalogue.toml), lu par `veille.py` de Foyer : CWE 4.21, CAPEC 3.9 [20] (§ 8) | à chaque mutant neuf, et avant une version | écrit : 412 mutants prévus, **aucun joué** |
| Signalement d'une personne | [SECURITY.md](../../SECURITY.md) | à réception | **déjà** |

- **Une analyse par semaine, même sans commit.** Une faille publiée ne prévient pas le dépôt.
- **CodeQL** : sa licence permet l'analyse automatique d'un code libre tenu sur GitHub [14]. Qui voit ses alertes sur un dépôt public n'est **pas
  vérifié**. Jusque-là, il se lance sur le poste, et son rapport ne quitte pas le poste.
- Un constat confirmé suit le § 3. Un faux positif s'écrit avec sa raison, à côté de la ligne.
- Dependabot ne propose pas de PR **de sécurité** pour les images Docker, seulement de version [4]. L'image dépend donc du passage hebdomadaire de Trivy.
- Pas de cargo-audit en plus : il ne lit que `Cargo.lock` et une base d'avis [2], ce que Trivy et cargo-deny font déjà. Pour Rust, Trivy lit la
  base OSV de crates.io [5].

### Règles pour une dépendance

1. **Figée** : par un verrou, une version ou une empreinte. Le verrou part avec le commit, et la construction refuse de le changer.
2. **Justifiée** : une dépendance neuve dit dans sa PR à quoi elle sert et ce qu'elle tire avec elle.
3. **D'une source connue** : crates.io et le dépôt de Kongruenz, rien d'autre sans décision.
4. **Retirée** quand plus rien ne l'appelle. Le second adaptateur du kit part dès le squelette ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md)).
5. **Une faille grave connue bloque la livraison** (SEC-026). Seule sortie : une acceptation écrite, avec une date.

## 3. Analyser et évaluer

*Rempli par l'architecte sécurité. Relu et complété par AppSec le 2026-12-27.*

**Point de départ : CVSS version 4** [6]. La note de l'avis publié, ou la nôtre si la faille est dans KoproGo.

| Gravité | Note |
|---|---|
| Critique | 9,0 à 10,0 |
| Haute | 7,0 à 8,9 |
| Moyenne | 4,0 à 6,9 |
| Basse | 0,1 à 3,9 |

La note mesure la gravité, pas le risque ici. Trois questions la corrigent, dans cet ordre.

| Question | Ce qu'on regarde | Effet |
|---|---|---|
| Le code en cause est-il appelé ici ? | la fonction visée, dans le produit livré | jamais appelé : la gravité peut baisser |
| D'où peut-on l'atteindre ? | sans compte, avec un titre, depuis un voisin, depuis la machine | sans compte : jamais de baisse |
| Est-ce déjà exploité ? | d'abord la liste des failles exploitées de la CISA (KEV), puis EPSS | dans la liste : la gravité monte |

EPSS est une probabilité d'exploitation dans les trente jours [7]. Ce n'est pas un risque : on ne la multiplie pas par la note CVSS.
Elle sert à choisir par quoi commencer, à gravité égale.

**Monte d'un cran**, un seul : une exploitation connue ; une donnée d'une autre ACP, d'un autre lot ou d'un vote ; l'argent, un titre, la preuve ou
une clé.

**Une faille déjà exploitée a sept jours, quelle que soit sa gravité.** [SECURITY.md](../../SECURITY.md) le promet. Monter d'un cran ne suffit pas : une
moyenne deviendrait haute, avec trente jours.

**Une faille de notre code** n'a pas de note publiée. On écrit le vecteur CVSS et sa raison dans l'avis privé, avant de choisir le délai.

**Une protection manquante** se juge par ce qu'elle laisse faire. Une exigence sans test n'est pas une faille : c'est un manque de preuve, suivi au § 8.

**Baisse d'un cran** seulement par écrit, avec la preuve que le code n'est pas atteint. Dans le doute, la gravité ne baisse pas.

**Où la décision s'écrit** :

- faille ouverte : dans un avis de sécurité privé du dépôt GitHub. Dans une issue, une PR ou un commit, au plus son numéro ;
- faille corrigée : l'avis est publié, avec la version corrigée ;
- faille acceptée : un ADR daté qui dit la décision, sa raison et la date de revue, sans décrire la faille.

## 4. Atténuer

*Rempli par l'architecte sécurité et l'architecte.* [SECURITY.md](../../SECURITY.md) promet déjà des délais : critique, 7 jours ; haute, 30 ; moyenne, 90 ; basse, à la revue suivante.
Ce plan ne peut pas être moins strict.

- **Le délai part** du jour où la faille est confirmée. Il finit quand le correctif est **livré**, pas quand il est écrit.
- **Quatre réponses** : corriger ; mitiger, en fermant la fonction ou le flux en attendant ; éviter, en retirant ce qui est en cause ; accepter.
- **Accepter** revient au PO. L'ADR porte une date de revue. Proposé au PO, pas encore décidé : six mois au plus, et jamais pour une faille
  déjà exploitée.
- **Délai dépassé** : on le dit à qui a signalé et à qui exploite, avec une nouvelle date et ce qui protège en attendant.
- **Un correctif** commence par un test `@security` qui échoue. Son défaut est proposé au Veilleur mutants pour le catalogue ([ADR 0072](../adr/0072-mutants-declares.md)).
- **À convenir avec Sluis** : le temps entre une image corrigée et sa mise en service, et qui la décide la nuit ou un jour férié.

Part de l'architecte : une dépendance se corrige par son verrou, une image par une nouvelle construction. Si l'auteur n'a rien publié, on retire la fonction, on
remplace la dépendance, ou on accepte par écrit avec une date.

## 5. Communiquer

*Rempli par l'architecte sécurité. Lecture de non-juriste : l'ASBL la fait confirmer avant la première donnée réelle.*

### Qui prévenir

| Qui | Quand | Par qui | Quoi |
|---|---|---|---|
| La personne qui a signalé | aux délais de [SECURITY.md](../../SECURITY.md) | qui maintient KoproGo | reçu, confirmé ou non, corrigé |
| Qui exploite : Sluis | dès qu'une faille haute ou critique est confirmée | qui maintient KoproGo, par un canal privé à convenir | la version touchée, ce qui protège en attendant, la date du correctif |
| Les ACP | quand leurs données ou leurs gestes ont pu être touchés | à convenir avec l'ASBL | ce qui s'est passé, ce qui est touché, quoi faire. Une annonce dans KoproGo, et un papier pour qui n'a pas de courriel |
| Tout le monde | une fois le correctif **en service** chez qui exploite, et pas seulement livré : la page « à propos » montre à tous le commit qui tourne | qui maintient KoproGo | les notes de version et l'avis publié |
| Le projet | chaque revue | qui maintient KoproGo | le nombre de failles par gravité, les délais tenus ou non, les acceptations à revoir. Aucune faille ouverte n'est décrite |

### Une fuite de données personnelles (RGPD) [8]

| Devoir | Texte |
|---|---|
| Le responsable du traitement prévient l'autorité, si possible dans les 72 heures après en avoir pris connaissance, sauf si la fuite ne crée probablement pas de risque pour les personnes | article 33, § 1 |
| Le sous-traitant prévient le responsable dans les meilleurs délais | article 33, § 2 |
| Le responsable garde une trace de chaque fuite, même sans la notifier | article 33, § 5 |
| Le responsable prévient les personnes, si le risque pour elles est élevé | article 34, § 1 |
| Le sous-traitant aide le responsable à tenir ces devoirs | article 28, § 3, f |

**À convenir avec l'ASBL, avant la première donnée réelle** : qui est responsable du traitement et qui est sous-traitant, entre chaque ACP, l'ASBL et Sluis ; qui
notifie ; où se tient le registre ; un essai de l'alerte. L'état de l'ASBL est à vérifier. En Belgique, l'autorité est l'Autorité de protection des
données : sa page de notification reste à relire.

**La chaîne d'alerte**, proposée par l'[analyse de protection des données](protection-des-donnees.md#une-violation-de-données). À mettre au contrat, à essayer
avant la première donnée réelle. Rien n'est tenu aujourd'hui.

| De | Vers | Quand | Quoi |
|---|---|---|---|
| Sluis | l'ASBL | vingt-quatre heures au plus (proposé, à convenir) | le fait, sans juger du risque |
| l'ASBL | chaque ACP touchée | vingt-quatre heures au plus (proposé, à convenir) | les faits, un projet de notification, qui appeler |
| l'ACP, ou l'ASBL en son nom si le contrat le dit | l'Autorité de protection des données | 72 heures après l'avoir su (article 33) | sauf si le risque est peu probable |
| l'ACP, avec l'ASBL | les personnes | meilleurs délais, si le risque est élevé (article 34) | ce qui s'est passé, quoi faire, par papier au besoin |

### Le règlement européen sur la cyberrésilience (CRA)

- Un logiciel libre que son fabricant ne monétise pas est hors du règlement, selon la Commission [9].
- Une personne morale qui soutient durablement un logiciel libre destiné à des activités commerciales peut être « intendant de logiciels ouverts », avec des devoirs plus
  légers (article 24) [10].
- Les fabricants signalent les failles exploitées et les incidents graves depuis le 11 septembre 2026 : alerte sous 24 heures, détail sous 72 heures [11].
- **Les intendants auront ces devoirs à partir du 11 décembre 2027**, avec le reste du règlement (articles 24 et 71 [21]). La Commission et l'ENISA le lisent
  ainsi, d'après un cabinet [22]. D'autres commentaires donnent la date des fabricants : à reposer si un avis officiel change.
- Aucune amende ne vise un intendant (article 64, § 10) [21].
- **Proposé au PO, à confirmer (V-6)** : se conduire déjà comme un intendant. Ce plan, le canal privé et les délais en sont l'essentiel.
- **Aujourd'hui** : rien n'est livré et rien n'est vendu, donc aucun de ces devoirs ne semble s'appliquer. À reposer avec l'ASBL avant la première
  version, et dès qu'un service payant s'ajoute autour de KoproGo.

## 6. Divulgation coordonnée

*Relu par le Pentester le 2026-12-27.* La partie publique est [SECURITY.md](../../SECURITY.md) : elle seule fait foi pour qui signale.

| Point | Constat | À faire |
|---|---|---|
| Canal préféré | le signalement privé de GitHub est **ouvert** sur le dépôt, vérifié le 27/12/2026 | régler les notifications : GitHub ne prévient que qui suit le dépôt et a activé les alertes de sécurité [18] |
| Autre canal | le courriel d'alerte est donné | envoyer un message d'essai et noter le jour. **Pas vérifié** |
| Délais | clairs, et les mêmes qu'au § 4 | rien |
| Recours | le Centre pour la cybersécurité Belgique (CCB) est nommé | rien |
| Publication | la loi demande à qui cherche une faille l'accord du CCB avant toute divulgation publique [24] | fait : écrit dans `SECURITY.md`, avec les délais de 24 et 72 heures |
| Ce qu'on a le droit d'essayer | rien n'est à essayer aujourd'hui | avant la première release : dire la cible permise, ou qu'il n'y en a aucune, et qu'une personne de bonne foi qui suit ces règles ne sera pas poursuivie. **Au PO** |

**Ce que demande la loi du 26 avril 2024, articles 22 et 23**, lue à la source le 2026-12-27 [24]. Lecture de non-juriste. Qui cherche une faille :

- agit sans intention frauduleuse ni volonté de nuire ;
- signale en bref, sans délai et au plus tard **24 heures** après la découverte, au responsable du système **et** au CCB, le CSIRT national ;
- donne le rapport complet au plus tard **72 heures** après la découverte ;
- ne va pas au-delà du nécessaire et du proportionné ;
- ne publie rien sans l'accord du CCB.

Certains systèmes, comme ceux de la justice, demandent en plus un accord écrit d'avance. La page du CCB n'a pas pu être lue par l'outil : à relire par une personne.

Un signalement confirmé suit la même suite qu'un constat d'essai : [règles d'engagement](tests-intrusion.md#après-pour-chaque-constat).

### Pourquoi viser CyberFundamentals « Essential »

Une **cible**, pas un acquis. Le PO la confirme (V-5). L'analyse complète est dans la [conformité](conformite.md#niveau-cyberfundamentals).

- **Ce n'est pas une obligation.** Aucun acteur connu n'entre dans NIS2 à ce jour.
- **La menace le justifie** : comptes bancaires, votes, dettes, adresses de voisins, plusieurs ACP sur un même service, preuves qui servent en justice. Une
  attaque réussie toucherait l'argent de personnes qui n'ont pas choisi l'outil.
- **Ce qui manque** : une seule personne maintient KoproGo. Essential porte aussi sur des personnes et des procédures. Le niveau ne s'annonce donc pas.
- **Le chemin** : les mesures clés avant toute donnée réelle ; le reste avant la release, écart par écart, chacun avec sa raison écrite.
- **Trois parts**, à convenir : Sluis pour la plateforme, le projet pour le produit, l'ASBL pour les personnes et les règles. Personne ne coche pour un autre.
- L'autoévaluation remplie reste **hors du dépôt public**. On n'écrit jamais « conforme » ni « certifié ».
- Partir de la version 2025 : celle de 2023 s'arrête le 18 avril 2027, d'après un organisme de certification [23].

## 7. Automatiser

*Rempli par AppSec le 2026-12-27. Rien n'est encore en place.*

**Le registre est l'ensemble des avis de sécurité privés du dépôt.** Pas de tableau, pas d'issue : le dépôt est public. Seuls ses propriétaires et administrateurs,
et les personnes invitées, lisent un avis en brouillon [15]. Chaque avis porte :

| Champ | Contenu |
|---|---|
| Gravité | le vecteur, la note, et ce qui l'a fait monter ou baisser (§ 3) |
| Confirmée le | le jour où le délai part (§ 4) |
| Échéance | calculée : 7, 30 ou 90 jours ; 7 si la faille est exploitée |
| Responsable | une personne, jamais un rôle |
| Réponse | corriger, mitiger, éviter ou accepter |
| Preuve | le test qui échouait, puis le commit livré |

**Ce qui se fait seul**

| Quand | Quoi | Ce qui sort en public |
|---|---|---|
| chaque semaine, sans commit | Trivy sur les verrous et sur la dernière image livrée ; la liste KEV, publiée en JSON par la CISA [16], croisée avec nos composants | rien. Une faille grave d'une dépendance rend le gate rouge, sans phrase sur ce qu'elle permet chez nous |
| chaque semaine, sur le poste | un script lit les avis privés : échéance passée, échéance dans sept jours, champ vide | rien |
| chaque PR | acceptations relues : un ADR d'acceptation dont la date de revue est passée rend le gate `plancher` rouge | le numéro de l'ADR |
| chaque revue | comptes par gravité, délais tenus ou non (§ 5) | des nombres |

- **Une acceptation a une fin.** Elle est une ligne dans la liste d'exceptions de l'outil, avec l'ADR et sa date. Sans ADR ou sans date, le gate est rouge.
- **Le correctif se prépare en privé.** GitHub ne joue aucun contrôle sur la copie privée temporaire d'un avis [17]. On lance donc `bash harness/ci.sh` sur le
  poste, on garde son code de sortie dans l'avis, et les gates passent une seconde fois à la fusion.
- **Le silence n'est pas un vert.** Une analyse qui n'a pas pu lire sa base de failles est rouge. Un passage de la semaine manqué se voit à la revue, et bloque
  l'étiquette de version.
- **Peu d'alertes.** Ne prévient tout de suite que : une faille exploitée, une critique, une échéance passée. Le reste attend le passage de la semaine.
- **À convenir** : qui reçoit ces alertes quand la personne qui maintient KoproGo est absente (§ 1), et par quel canal Sluis est prévenu.

## 8. Mutants et faiblesses connues

*Rempli par le Veilleur mutants. L'architecte sécurité a relu les 206 premiers, sauf six. Le Testing engineer a relu les 143 suivants,
puis 57 autres ([pertinence des tests, § 3.4 et § 3.7](pertinence-des-tests.md)). Les six derniers, et quatre notes récrites depuis, restent à
relire. Tous les chiffres sont du 2026-12-28.*

**Aucune exigence n'est couverte aujourd'hui.** Il n'y a pas de code : les 412 mutants du [catalogue](../../tests/mutants/catalogue.toml) sont « prévu ». Un mutant
prévu, non joué ou survivant ne couvre rien ([ADR 0072](../adr/0072-mutants-declares.md)).

### Ce que le catalogue prévoit

| Thème | Avant 1 | Incrément 1 | 2 | 3 | 4 | Total |
|---|---|---|---|---|---|---|
| Sécurité (SEC) | 41 | 62 | 9 | 6 | 10 | 128 |
| Sécurité, portée par une exigence du produit | 6 | 11 | 6 | 1 | 1 | 25 |
| Votes | 0 | 0 | 32 | 0 | 0 | 32 |
| Argent | 0 | 2 | 0 | 25 | 23 | 50 |
| Titres et mandats | 0 | 30 | 8 | 0 | 10 | 48 |
| Séance, observations et assemblée hors de KoproGo | 0 | 4 | 6 | 0 | 3 | 13 |
| Votes notés et trace de séance : leur fin | 0 | 0 | 53 | 0 | 0 | 53 |
| Litiges, partie adverse et pièces privées | 0 | 0 | 24 | 31 | 3 | 58 |
| Preuve d'un acte | 2 | 2 | 0 | 0 | 0 | 4 |
| Contrat d'API | 0 | 1 | 0 | 0 | 0 | 1 |
| **Total** | **49** | **112** | **138** | **63** | **50** | **412** |

- Comptés par un script jetable, hors du dépôt, sur le numéro d'epic de chaque story. `grep -c '^\[\[mutant\]\]' tests/mutants/catalogue.toml` redonne le total.
- **Chaque mutant a sa story** : `grep -c '^story = "à placer"' tests/mutants/catalogue.toml` rend 0. Un mutant sans story ne se jouerait jamais.
- **Durée du rejeu : à mesurer.** Rien n'a été compilé. Le total est le nombre de mutants multiplié par la durée d'un seul, puisqu'ils passent l'un
  après l'autre. À titre de calcul, trois minutes chacun feraient un peu plus de vingt heures. Sur une PR, un
  passage dure trente minutes au plus : dix mutants, à cette durée. La story 0.3 en porte 16 : il lui faut deux passages. Le second reprend où le premier s'est arrêté,
  sur le même commit seulement. Le gate n'est vert que quand les 16 sont joués ([ADR 0072, § 4](../adr/0072-mutants-declares.md#4-quand-il-se-joue-et-ce-qui-bloque)).

### Exigence, faiblesse, attaque, mutant

« Tués » compte les mutants tués sur les mutants prévus.

| Exigence | CWE | CAPEC | Mutants | Tués |
|---|---|---|---|---|
| SEC-001 | 284, 639, 862, 863 | aucune | `M-SEC-001-1` à `-5` | 0 sur 5 |
| SEC-002 | 204, 639 | aucune | `M-SEC-002-1` à `-2` | 0 sur 2 |
| SEC-003 | 862, 863 | aucune | `M-SEC-003-1` à `-5` | 0 sur 5 |
| SEC-004 | 307 | 49, 565 | `M-SEC-004-1` à `-5` | 0 sur 5 |
| SEC-005 | 312, 362, 384, 1463, 1464 | 29, 37, 61 | `M-SEC-005-1` à `-5` | 0 sur 5 |
| SEC-006 | 204, 208 | aucune | `M-SEC-006-1` à `-4` | 0 sur 4 |
| SEC-007 | 284, 328, 345 | aucune | `M-SEC-007-1` à `-5` | 0 sur 5 |
| SEC-008 | 345, 778 | aucune | `M-SEC-008-1` à `-3` | 0 sur 3 |
| SEC-009 | 362 | 29 | `M-SEC-009-1` à `-5` | 0 sur 5 |
| SEC-010 | 20, 158 | 52 | `M-SEC-010-1` à `-3` | 0 sur 3 |
| SEC-011 | aucune | aucune | `M-SEC-011-1` à `-4` | 0 sur 4 |
| SEC-012 | 22, 79, 434, 862 | 126 | `M-SEC-012-1` à `-4` | 0 sur 4 |
| SEC-013 | 200, 312, 532, 598, 863 | 37 | `M-SEC-013-1` à `-5` | 0 sur 5 |
| SEC-014 | 362, 863 | 29 | `M-SEC-014-1` à `-5` | 0 sur 5 |
| SEC-015 | 117, 200, 209, 532 | 93 | `M-SEC-015-1` à `-5` | 0 sur 5 |
| SEC-016 | 352, 614, 1004, 1021, 1275 | 62, 102, 103 | `M-SEC-016-1` à `-5` | 0 sur 5 |
| SEC-017 | 20, 362, 770, 799 | 29, 125 | `M-SEC-017-1` à `-4`, `-6` | 0 sur 5 |
| SEC-018 | 306, 308, 640, 1463 | 50 | `M-SEC-018-1` à `-5` | 0 sur 5 |
| SEC-019 | 778 | aucune | `M-SEC-019-1` à `-4` | 0 sur 4 |
| SEC-020 | 200, 345, 863 | aucune | `M-SEC-020-1` à `-5` | 0 sur 5 |
| SEC-021 | 362, 639, 863 | 29 | `M-SEC-021-1` à `-5` | 0 sur 5 |
| SEC-022 | 79, 155, 693, 1236 | 592 | `M-SEC-022-1` à `-5` | 0 sur 5 |
| SEC-023 | 639, 778, 863 | aucune | `M-SEC-023-1` à `-5` | 0 sur 5 |
| SEC-024 | 863, 1464 | aucune | `M-SEC-024-1` à `-5` | 0 sur 5 |
| SEC-025 | 489, 1188 | aucune | `M-SEC-025-1` à `-3` | 0 sur 3 |
| SEC-026 | sans objet | sans objet | aucun : c'est un gate, pas une règle du code (ADR 0072) | sans objet |
| SEC-027 | 200, 778, 863 | aucune | `M-SEC-027-1` à `-4` | 0 sur 4 |
| SEC-028 | 200, 345, 918 | 664 | `M-SEC-028-1` à `-3` | 0 sur 3 |
| SEC-029 | 200, 345, 778 | aucune | `M-SEC-029-1` à `-5` | 0 sur 5 |
| SEC-030 | aucune | aucune | `M-SEC-030-1` à `-4` | 0 sur 4 |

Une exigence de sécurité qui a déjà ses cinq mutants fait porter le reste par l'exigence du produit qu'elle protège :

| Exigence du produit | Protège aussi | CWE | CAPEC | Mutants | Tués |
|---|---|---|---|---|---|
| FR-002 | SEC-017 | 770, 799 | 125 | `M-FR-002-1` | 0 sur 1 |
| FR-003 | SEC-004 | 308, 521, 565, 645, 916 | 2, 16, 39, 55 | `M-FR-003-1` à `-5` | 0 sur 5 |
| FR-005 | SEC-001, SEC-015, SEC-021 | 328, 525 | 37 | `M-FR-005-1` à `-5` | 0 sur 5 |
| FR-024 | SEC-005 | 1464 | aucune | `M-FR-024-1` | 0 sur 1 |
| FR-027 | SEC-002 | 204 | aucune | `M-FR-027-1` à `-2` | 0 sur 2 |
| FR-035 | SEC-017 | 770 | aucune | `M-FR-035-1` | 0 sur 1 |
| FR-040 | SEC-017 | 770 | 130 | `M-FR-040-1` à `-2` | 0 sur 2 |
| FR-043 | SEC-017 | 770, 799 | 125 | `M-FR-043-1` | 0 sur 1 |
| FR-045 | SEC-001, SEC-023 | 200, 639 | aucune | `M-FR-045-1` à `-4` | 0 sur 4 |
| ADR 0064 | SEC-015 | 200 | aucune | `M-ADR-0064-1` à `-2` | 0 sur 2 |
| ADR 0067 | SEC-025 | aucune | aucune | `M-ADR-0067-1` | 0 sur 1 |

La limite de cinq vaut pour une exigence SEC ou FR et pour un ADR, pas pour une règle `R-` du modèle.

La plupart des mutants des votes, de l'argent et des titres n'ont pas de CWE : ce sont des règles métier. Chacun de ces mutants nomme sa règle du
[modèle](../domaine/modele-de-domaine.md) ou son exigence du [PRD](prd.md).

### Faiblesses connues

`python3 -I tools/cwe/veille.py statut <KoproGo> --kit actix`, lancé depuis une copie de l'outil de Foyer : **0 faiblesse sur 55 couverte par un mutant tué**. 46 ont
au moins un mutant prévu. Les 9 autres :

| CWE | Pourquoi aucun mutant |
|---|---|
| 1427 | sans objet : aucun modèle d'IA dans KoproGo |
| 94, 502 | sans objet tant qu'aucun code reçu ne s'exécute et que chaque corps se lit dans un type fermé |
| 77, 78 | sans objet : aucun programme externe n'est lancé, les documents se fabriquent dans le serveur ([ADR 0064](../adr/0064-socle-et-decoupage-du-noyau.md#second-amendement-du-2026-12-27)) |
| 601 | sans objet : aucune adresse de retour n'est reçue à la connexion ([ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#vingtième-amendement-du-2026-12-27)) |
| 89 | tenue par la compilation et une règle locale ([règles 1 et 2](preuves-securite.md#5-règles-de-codage-sûr)), pas par un essai |
| 248 | tenue par clippy ([règle 11](preuves-securite.md#5-règles-de-codage-sûr)) |
| 1007 | sans objet : rien ne se reconnaît à la seule forme d'un nom. Un fournisseur se compare par son numéro et son compte (SEC-011), une personne par sa fiche, et KoproGo n'affiche aucune adresse web saisie par une personne comme un lien |

Les douze autres faiblesses à arbitrer ont une exigence qui les porte : 614, 1004 et 1021 (SEC-016), 117 (SEC-015), 155 (SEC-022), 158 (SEC-010),
328 (SEC-007, et FR-005), 525 (SEC-001, par FR-005), 521, 565, 645 et 916 (SEC-004, par FR-003).

- **L'outil ne lit pas « prévu »**. Il range ces mutants avec les « non joués » et compte toute faiblesse sans mutant tué comme orpheline. Les 46 et les 9 sont donc
  comptés à part.
- **27 mutants SEC n'ont pas de CWE.** Pour certains, la faiblesse existe chez MITRE, mais l'index de Foyer ne la suit pas : 93, 294, 295, 319, 833.

## Sources

Lues le 2026-12-27.

1. Trivy : [Rust](https://trivy.dev/docs/latest/guide/coverage/language/rust/)
2. RustSec : [cargo-audit](https://github.com/rustsec/rustsec/blob/main/cargo-audit/README.md)
3. cargo-deny : [les contrôles](https://embarkstudios.github.io/cargo-deny/checks/index.html)
4. GitHub : [ce que Dependabot sait lire](https://docs.github.com/en/code-security/dependabot/ecosystems-supported-by-dependabot/supported-ecosystems-and-repositories)
5. Trivy : [sources des failles](https://trivy.dev/docs/latest/guide/scanner/vulnerability/)
6. FIRST : [CVSS version 4.0](https://www.first.org/cvss/v4.0/specification-document)
7. FIRST : [questions sur EPSS](https://www.first.org/epss/faq)
8. RGPD, articles 28, 33 et 34 : [chapitre IV, copie de la CNIL](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4)
9. Commission européenne : [CRA et logiciel libre](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source), mise à jour du 30 novembre 2026
10. CRA, [article 24](https://www.european-cyber-resilience-act.com/Cyber_Resilience_Act_Article_24.html) : copie du texte, pas la source officielle
11. Travers Smith : [signalements du CRA](https://www.traverssmith.com/knowledge/knowledge-container/the-eu-cyber-resilience-acts-vulnerability-and-incident-reporting-requirements-are-now-live/), avis d'un cabinet
12. CodeQL : [langages et bibliothèques](https://codeql.github.com/docs/codeql-overview/supported-languages-and-frameworks/)
13. CodeQL : [contrôles pour Rust](https://codeql.github.com/codeql-query-help/rust/)
14. CodeQL : [licence](https://github.com/github/codeql-cli-binaries/blob/main/LICENSE.md)
15. GitHub : [qui lit un avis privé](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/permission-levels-for-repository-security-advisories)
16. CISA : [failles exploitées](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
17. GitHub : [copie privée temporaire](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/collaborating-in-a-temporary-private-fork-to-resolve-a-repository-security-vulnerability)
18. GitHub : [signalement privé, et qui est prévenu](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository)
19. Remplacée par la source 24. DLA Piper : [recherche de failles et droit belge](https://www.dlapiper.com/en-br/insights/publications/2023/06/ethical-hacking-is-now-allowed-under-belgian-law), avis d'un cabinet, 2023
20. MITRE : [CWE](https://cwe.mitre.org/) et [CAPEC](https://capec.mitre.org/), par l'index de Foyer (`tools/cwe/donnees/index.json`)
21. CRA, [règlement (UE) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj), articles 24, 64 et 71, d'après la [conformité](conformite.md)
22. [Date des signalements pour les intendants](https://www.anwalt.de/rechtstipps/cyber-resilience-act-reporting-for-open-source-software-stewards-11-september-2026-or-11-december-2027-282162.html), avis d'un cabinet, lu par résumé
23. Brand Compliance : [passage de CyberFundamentals 2023 à 2025](https://brandcompliance.com/en/docs/transition-cyberfundamentals-2023-2025/), lu par résumé
24. Belgique : [loi du 26 avril 2024](https://www.ejustice.just.fgov.be/eli/loi/2024/04/26/2024202344/justel), articles 22 et 23, texte officiel
