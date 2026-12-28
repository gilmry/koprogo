# Sécurité de la 0.1.0 : flux, exigences et tests

- **Statut** : proposé le 2026-12-24, complété jusqu'au 2026-12-28. Ses choix ont été pris par délégation du PO, sauf ceux que
  [`PROJET.md`](../../PROJET.md) inscrit à son nom. Quatre questions sont au [§ 7](#7-quatre-questions-tranchées).
- **Décidé par le PO le 2026-12-26** :
  - **gardé** : les [vingt lectures](matrice-des-roles.md#lectures-gardées-par-le-po) et les
    [cinq précisions](matrice-des-roles.md#précisions-de-lectures-gardées-par-le-po) ; qui prépare un titre ne le confirme pas (T10) ;
    les pièces des comptes, relevés bancaires compris, lues par le conseil, le commissaire et le comptable externe (T9, M22) ; le
    remboursement d'un avoir (C19) ; la commande du serveur (S5) ;
  - **supprimé** : le délai imposé à un nouveau titre de syndic avant son premier constat (C8) ;
  - **accepté comme base de travail** : tout le reste. Le PO ne l'a pas validé un par un, et peut revenir sur chaque choix.
- **Réserves** : elles suivent le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand), décidé par le PO le
  2026-12-27, qui dit qui répond et avant quel moment. Les numéros cités ici sont ceux des questions du modèle, § 13. Aucune n'a encore
  de réponse. **Le passage au code n'est pas accordé** : il demande un accord séparé.
- **Comptes à jour** : quinze gestes sensibles, 30 exigences, citations relevées dans les 192 stories
  ([§ 5](#de-la-menace-à-la-story)). Les lignes qui suivent sont l'historique : chacune dit l'état de son jour.
- **Corrigé le 2026-12-24 par l'Architecte** : les faits que le modèle, le PRD et le contrat ont changés depuis (§ 5, 6
  et 7). Aucune exigence n'est affaiblie.
- **Repris le 2026-12-24 après la validation croisée, par l'architecte sécurité** : coordonnées à inscrire, titulaires
  d'un même lot, commande du serveur, taille des réponses, séance sans syndic, vente en deux temps. Aucun numéro neuf.
- **Repris le 2026-12-25 par l'architecte sécurité** : courriel à confirmer, accès fermé, textes de ces annonces, table des
  stories. Aucun numéro neuf.
- **Complété le 2026-12-25 par l'Architecte**, au § 5 seulement : table des gestes sensibles, adresse d'une fiche, autre
  administratrice, fermeture d'un accès, restauration, puis correction des premiers titulaires, pièce retirée et nom corrigé.
  Aucune exigence n'est affaiblie.
- **Complété le 2026-12-25 par le Scrum Master**, au § 5 seulement : gestes de la commande refaits avant la réouverture, et
  citations relevées dans les stories (120 alors, 132 depuis), et ce que dit le refus d'une confirmation.
- **Repris le 2026-12-25 par l'architecte sécurité (quatrième passe)** : constat, confirmation, délai d'un nouveau titre de syndic
  (supprimé depuis par le PO), titulaires et acte de base, nom corrigé sur pièce, flux de la commande. Le § 5
  écrit par l'Architecte est relu. Aucun numéro neuf.
- **Repris le 2026-12-25 par l'architecte sécurité (cinquième passe)** : titre préparé, acte de base, mandataire, fiche d'une
  administratrice, courriel d'un syndic, annonces, gestes sensibles (treize alors, quatorze depuis), flux et rejeu. § 2, 3 et 8
  refaits. Aucun numéro neuf, aucune exigence affaiblie. La table des stories a été relevée ensuite, sur les 120 stories d'alors, 132 depuis.
- **Complété le 2026-12-25 par l'architecte sécurité (sixième passe)** : la pièce d'un acte de base, qui la cite et qui la lit (§ 5).
  Lecture gardée depuis par le PO. Aucun numéro neuf.
- **Complété le 2026-12-25 par l'Architecte**, d'après les écrans de la maquette v2 et l'avis de l'architecte sécurité : ce qui
  se lit et ne se lit pas, § 5 et 6. Quatorze gestes sensibles. Aucun numéro neuf, aucune exigence affaiblie.
- **Relu et complété le 2026-12-25 par l'architecte sécurité (septième passe)** : la section de l'Architecte au § 5, pièce d'un
  remboursement, annonce de tout avoir rendu, dossier de vente complété. Toujours quatorze gestes sensibles, aucun numéro neuf.
- **Repris le 2026-12-26 par l'architecte sécurité** : décisions du PO du même jour. Le délai d'un nouveau titre de syndic est retiré des
  § 5 et 6. Aucun numéro neuf, aucune règle ajoutée.
- **Aligné le 2026-12-26 par l'architecte sécurité** sur le modèle, le contrat et l'architecture du même jour : ordre des verrous, fin de la
  désignation d'un mandataire, ce qui retient un effacement, nom et coordonnées, recherche dans toutes les ACP, représentant d'une société, aucun titre pour soi, mandat de syndic échu, ordre des
  titulaires, fiche effacée, sessions et liens relus sous le verrou, signature d'un PV, réponse d'un effacement, liste à refaire, session de qui agit, liens de vente, mot de passe oublié, liste à relire, comptes de l'ACP, gestes de l'assemblée et paiements, titre clos, avoir rendu et effacement. § 4 à 6. Aucun numéro neuf, aucune règle ajoutée ici.
- **Aligné le 2026-12-27 par l'architecte sécurité** sur le tri du même jour : chaque avis attendu porte son groupe et son numéro de
  question. Aucune règle, menace, mesure ni exigence ne change.
- **Repris le 2026-12-27 par l'architecte sécurité (boucle des menaces)** : chaque flux passé aux six familles de menaces (§ 4) ; règles du
  27 décembre (avertissement, écriture corrective, vente confirmée corrigée, dette choisie, titre né d'un PV, remise du dossier, ouverture d'un
  accès) ; un mandat échu ne rend plus aucun pouvoir ; scénarios d'abus par famille (§ 5). Deux exigences neuves, SEC-029 et SEC-030. Aucune
  exigence affaiblie.
- **Complété le 2026-12-27 par AppSec** : la preuve de chaque exigence, son niveau de test et la ligne de code à casser sont dans
  [preuves-securite.md](preuves-securite.md). Les défauts de la table du § 5 y sont relus, et les faibles remplacés. Aucune exigence ne change.
- **Complété le 2026-12-27 par le Pentester** : les scénarios d'abus du § 5 deviennent des essais, avec leur moment et leurs règles, dans
  [tests-intrusion.md](tests-intrusion.md). Depuis le 2026-12-28 : 65 essais, 38 avant toute donnée réelle, 27 avant la release, 26 rejoués à chaque release. Aucune
  exigence ne change.
- **Repris le 2026-12-27 par l'architecte sécurité (passe groupée)** : appareil reconnu, demandes sans session, parts et réserves du quota et du débit,
  jour et convocateur d'une assemblée montrés avant de confirmer, homonymes montrés avant d'inscrire, lecture du dossier fermée après
  quatre-vingt-dix jours ; SEC-006 et SEC-014 rendues mesurables. Aucune exigence neuve, aucune affaiblie.
- **Repris le 2026-12-27 par l'architecte sécurité (finition)** : table des stories sur les 145, titre né d'une assemblée selon T10, délais d'une
  demande lente, § 6 vérifié fichier par fichier. Aucune exigence neuve, aucune affaiblie.
- **Repris le 2026-12-27 par l'architecte sécurité (KoproGo obéit)** : avertissement à empreinte sur vingt et un actes, titre préparé puis confirmé, remise
  incomplète, vos données, page « à propos », données dans l'Union. Les refus devenus avertissements sont retirés du § 5. Chaque refus gardé tient à l'un des
  cinq cas du modèle. Décidé par délégation du PO. Aucune exigence neuve.
- **Repris le 2026-12-27 par l'architecte sécurité, après le contrat et l'architecture** : observations des occupants, lecture en tenant la
  séance, preuve vérifiée au serveur, litige et partie adverse. Aucune exigence neuve : 30.
- **Repris le 2026-12-28 par l'architecte sécurité, d'après le modèle, le PRD et le contrat** : fin d'un titre de syndic à deux, observations effacées avec le
  PV transmis, litige corrigé, charges d'un procès, syndic partie adverse, texte unique d'une pièce privée, preuve sans type ni nom. La règle qui gardait les
  observations pour un litige a disparu du modèle : ses tests sont retirés. Aucune exigence neuve : 30.
- **Repris le 2026-12-28 par l'architecte sécurité, d'après les stories et le contrat** : fin des votes notés et de la trace de séance, politique du coffre, rejeu de
  trente jours, décision attaquée, remplacement d'un litige. Table des stories refaite sur les 189, § 6 vérifié. Aucune exigence neuve, aucune affaiblie : 30.
- **Repris le 2026-12-28 par l'architecte sécurité, d'après le modèle (G17) et l'ADR 0071** : remplacer un litige n'efface plus rien ; fin corrigée, annulée, jugement
  tardif, recours qui cite un litige corrigé. Puis jugement qui citait le mauvais litige, nouvelle fin, et dernier jour lu sur le litige. Aucune exigence neuve, aucune
  affaiblie : 30.
- **Aligné le 2026-12-28 par l'architecte sécurité** sur les stories et les essais d'intrusion : table des stories refaite sur les 192, plus rien « à ajouter ». Qui tient une
  séance convoquée sans syndic, et ce que le PV dit d'un vote sans droit, ont leur ligne au § 5. Aucune exigence neuve, aucune affaiblie : 30.
- **Entrées** : [modèle](../domaine/modele-de-domaine.md), [PRD](prd.md), [matrice des rôles](matrice-des-roles.md),
  [architecture](architecture.md), [contrat d'API](../../openapi/koprogo.openapi.json).
- **La liste des exigences** vit à un seul endroit : la table du
  [§ 10 de l'architecture](architecture.md#10-menaces). Cette page dit quel défaut le test doit voir.
- **Ce que vaut cette page** : une revue de conception. Aucun code n'existe, donc aucune menace n'est avérée et aucune
  parade n'est prouvée.

## 1. Ce qu'on protège

| Actif | Ce qui arrive s'il est atteint |
|---|---|
| Le compte où payer | l'argent de tous part ailleurs. Rarement récupérable |
| Qui peut agir : titres, mandats, délégations | une personne décide à la place de l'ACP |
| Les votes et les décisions | l'ACP applique ce qu'elle n'a pas voulu |
| L'histoire signée | plus personne ne peut prouver ce qui s'est passé |
| Soldes, dettes, litiges | un voisin apprend les difficultés d'un autre |
| Fiches et pièces | adresses, téléphones et signatures circulent |
| Observations des occupants | un texte libre parle d'une personne qui n'a pas de compte et n'en sait rien |
| Clés et secrets | tout ce qui précède, d'un coup |

## 2. Qui accède à quoi

| Acteur | Accès |
|---|---|
| Personne extérieure | l'écran de connexion |
| Personne qui a un lien de notaire | un dossier de vente, le temps du lien |
| Copropriétaire | la vie de l'ACP, et sa part |
| Syndic | presque tous les gestes de l'ACP, le temps de son mandat |
| Syndic sortant : mandat échu, révoqué, terminé par une démission, ou représentant d'une société qui quitte cette fonction | la passation seule, dès le lendemain de son dernier jour : la lire, quatre-vingt-dix jours au plus et pas après la remise ; déclarer la remise, puis expliquer ce qui y manque, sans limite de temps. Et ses droits de copropriétaire s'il a un lot |
| Délégué, comptable externe | une part des gestes du syndic |
| Administratrice | l'inscription des ACP, des personnes et des titres, le dépannage |
| Celui qui administre le serveur | ce que le serveur affiche (S5), et la commande du serveur (FR-050) |

Une même personne peut en cumuler deux. Le détail est dans la [matrice des rôles](matrice-des-roles.md).

## 3. Exigences par parcours

| Parcours | Exigences |
|---|---|
| Se connecter, tenir sa fiche | SEC-004, SEC-005, SEC-006, SEC-016, SEC-018, SEC-020 |
| Entrer dans une ACP, agir avec un titre | SEC-001, SEC-002, SEC-003, SEC-021 |
| Inscrire un titre, déléguer, dépanner | SEC-003, SEC-006, SEC-009, SEC-014, SEC-018, SEC-020, SEC-027, SEC-029 |
| Saisir et corriger l'acte de base, les lots, les titulaires | SEC-009, SEC-014, SEC-018, SEC-027, SEC-029 |
| Tenir une assemblée, voter | SEC-003, SEC-010, SEC-022, SEC-023, SEC-029 |
| Appeler, encaisser, payer | SEC-001, SEC-009, SEC-010, SEC-011, SEC-018, SEC-019, SEC-027, SEC-029 |
| Déposer et lire une pièce | SEC-007, SEC-012, SEC-017, SEC-022 |
| Vendre un lot, corriger une vente confirmée | SEC-001, SEC-003, SEC-009, SEC-010, SEC-013, SEC-014, SEC-018, SEC-020, SEC-029 |
| Passer la main | SEC-001, SEC-002, SEC-003, SEC-009, SEC-013, SEC-014, SEC-022, SEC-029 |
| Prévenir | SEC-022, SEC-027 |
| Exploiter le serveur, restaurer | SEC-007, SEC-008, SEC-015, SEC-024, SEC-025, SEC-026, SEC-028, SEC-030 |

## 4. Segmentation des flux

Des exigences, pas une configuration. L'infrastructure est chez Sluis
([ADR 0071](../adr/0071-livraison-a-sluis.md#sixième-amendement-du-2026-12-25)). **Ce qui n'est pas dans cette table est interdit.**

| De | Vers | Pour | Interdit en particulier |
|---|---|---|---|
| navigateur, notaire | entrée HTTPS | tout | parler directement au serveur, à une base, au coffre ou au stockage |
| entrée HTTPS | serveur | transmettre | atteindre autre chose que le serveur ; ouvrir le port des mesures |
| serveur | base des données | compte **application** | utiliser le compte propriétaire |
| serveur | base des clés | compte **application** de cette base | un même compte pour les deux bases |
| serveur | coffre | faire signer une empreinte, ouvrir et envelopper une clé, calculer l'empreinte d'une demande avec une clé qui reste au coffre | envoyer une donnée ; créer, exporter ou supprimer une clé maîtresse |
| serveur | stockage | déposer et lire des fichiers déjà chiffrés ; effacer un fichier dont le dépôt est refusé | rendre un fichier public, donner une adresse directe |
| serveur | relais de courriel | annonces, convocations, liens d'activation, de mot de passe oublié et de confirmation d'adresse ; SMTP avec TLS, file vidée après la transaction qui l'a écrite | recevoir du courriel ; envoyer avant la fin de la transaction |
| `migrate` | base des données, base des clés | compte **propriétaire**, le temps de la migration | rester lancé, être joignable |
| suppression quotidienne des traces de plus de cinq ans | base des données | compte **propriétaire**, le temps de l'étape | supprimer une ligne plus jeune, être appelée par une route |
| commande d'administration | base des données, base des clés, coffre | compte **application** : administratrices et leur adresse, second facteur perdu, accès fermé, pièce retirée, nom corrigé, rejeu du journal | être appelée par une route ; utiliser le compte propriétaire |
| commande d'administration | stockage | effacer le fichier d'une pièce retirée | lire un fichier |
| commande d'administration | relais de courriel | aucun flux : elle écrit dans la file, et le serveur envoie | appeler le relais |
| serveur, commande d'administration | journal gardé hors de la machine | sortie standard, lue par Sluis : rang, geste, identifiants, moment | y écrire un nom, un courriel, une adresse, un motif ou un secret |
| journal gardé hors de la machine | commande d'administration | un fichier, après une restauration seulement | être lu par le serveur ou par une route |
| horloge de la machine | serveur, commande d'administration | l'heure de chaque délai, code et date | croire une heure venue de l'écran |
| sauvegarde | bases, stockage | lire | passer par le serveur ; garder données et clés au même endroit |
| supervision | santé, mesures, journaux | lire | recevoir un nom, un montant, un courriel |

Le serveur n'appelle que ses cinq voisins : deux bases, coffre, stockage, relais. Il ne suit jamais une adresse écrite
par une personne, dans un texte, un fichier ou un en-tête.

| Garantie | KoproGo | Sluis |
|---|---|---|
| Flux sortants | n'appelle que les adresses de sa configuration | refuse tout le reste, même si le serveur est pris |
| Chiffrement en transit | refuse de démarrer hors développement sans chiffrement vérifié | certificats et leur renouvellement |
| Adresse du client | ne croit l'en-tête de l'entrée que si elle vient d'une entrée déclarée [N2] | l'entrée efface celui du client, puis écrit le sien |
| Journaux de l'entrée | dit quelles adresses portent un jeton ou un nom | les masque |
| Coffre | n'utilise que quatre opérations : signer, envelopper, ouvrir, calculer une empreinte avec clé | une politique qui n'en permet pas d'autre : ni lire, ni créer, ni exporter, ni remplacer, ni supprimer une clé ; une clé par usage ; clés non exportables |
| Lieu des données | n'appelle aucun service hors de sa configuration | proposé : données, clés, sauvegardes, journaux, relais et accès de qui exploite restent dans l'Union ; tout changement est annoncé aux ACP avant |
| Durée des sauvegardes | un effacement qui détruit une clé est complet à la fin de la plus longue garde des clés, et la réponse le dit. Un texte chiffré par la clé de l'ACP, qui sert encore, reste dans les sauvegardes jusqu'à la fin de la garde des **données** | proposé : trente jours au plus pour les clés, quatre-vingt-dix pour les données |
| Violation de données | donne les traces utiles, par identifiants | proposé : prévient l'ASBL sous vingt-quatre heures, sans juger du risque ([plan, § 5](plan-vulnerabilites.md#5-communiquer)) |
| Sauvegardes | fournit la commande qui rejoue le journal des gestes et la liste des clés détruites ([§ 5](#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024)) | deux lieux, deux durées, un essai de restauration daté |
| Journal des gestes | écrit rang, geste, identifiants et moment : effacements, accès fermés, fin d'un titre ou d'une délégation, accès et courriels changés, gestes de la commande, gestes sur les fiches ; une ligne « PV transmis » par assemblée, avec ou sans observation ; « votes notés effacés », « votes notés retenus », « votes notés plus retenus », avec l'assemblée et le moment ; ne se dit pas « prêt » avant le rejeu | le garde hors de la machine, le rend après une restauration |
| Fin de la chaîne | donne chaque jour rang et empreinte, sans donnée personnelle | les garde hors de la machine |
| Horloge | lit la seule horloge de la machine | la règle sur une source de temps, et surveille son écart |
| Accès à la machine, aux bases, au coffre, aux sauvegardes et aux journaux | aucune route n'y mène | un compte par personne, jamais partagé ; chaque accès laisse une trace hors de la machine |
| Alertes | donne trois signaux : chaîne rompue, coffre injoignable, file de courriels bloquée | trois alertes, chacune reçue par une personne nommée, avec un essai daté de chacune |

L'écart d'horloge admis et le délai de chaque alerte restent à fixer avec Sluis. Le lieu, les durées et les vingt-quatre heures viennent de
l'[analyse de protection des données](protection-des-donnees.md#7-partages-et-transferts). Ils sont proposés, à convenir avec Sluis, et aucun n'est tenu
aujourd'hui. SEC-028 porte le lieu, SEC-024 et SEC-025 la garde des clés.

**Au dépôt d'une pièce**, une phrase demande de masquer ce qui n'est pas utile, avant l'envoi. Elle informe et ne bloque rien. Le texte revient à l'UX.

**À convenir avec Sluis** : garder hors de la machine chaque ligne du journal des gestes et chaque ligne de la liste des clés détruites, dans un
délai fixé et mesuré, et rendre les deux avant toute réouverture. Rien n'est encore convenu, ni prouvé.

**Pour les observations des occupants**, à demander à Sluis. Rien n'est convenu :

- une durée de garde des données écrite : proposé, quatre-vingt-dix jours au plus, journaux de la base et copies compris ;
- une copie sortie pour un essai est détruite ensuite, et la date est notée. Personne n'ouvre une sauvegarde pour y lire un texte ;
- le journal des gestes est gardé au moins aussi longtemps que la plus ancienne sauvegarde. Sinon, le rejeu ne referait pas l'effacement ;
- l'étape de chaque jour est lancée, et son échec est une alerte reçue par une personne ;
- la base nettoie vraiment les lignes supprimées, à un rythme fixé ;
- une preuve datée de chaque point, en recette.

**Pour les votes notés et la trace de séance**, les mêmes demandes à Sluis, et une de plus : l'horloge surveillée. Une heure en avance effacerait trop tôt, et rien d'effacé ne
revient.

Comment on le prouve : KoproGo joue SEC-028 dans son gate `integration`, avec un voisin de trop que le serveur ne doit
jamais appeler. Sluis prouve sa part en recette, avant la première donnée réelle.

### Chaque flux, pour les six familles de menaces

Relevé le 2026-12-27. Les flux de la table du haut, et ceux qui restent dans KoproGo mais passent d'une personne ou d'une ACP à une autre.
22 flux, 132 cases : 15 sont sans objet, 9 ne tiennent que par Sluis.

- **S** se faire passer pour un autre, **T** modifier, **R** nier, **I** lire sans droit, **D** bloquer, **E** gagner un pouvoir.
- Un nombre est une exigence : 004 veut dire SEC-004. La menace est **plausible**, sauf « s », **spéculative**. Aucune n'est avérée : il n'y a pas de code.
- **Sluis** : la protection est chez Sluis. Elle reste à convenir, puis à prouver.
- **=** veut dire sans objet, avec sa raison : **a** le flux part de KoproGo ou de sa machine, et celui qui reçoit ne croit aucune identité écrite
  dedans ; **b** il ne porte ni donnée personnelle, ni secret ; **c** aucun droit n'en dépend ; **d** il ne fait que lire ; **f** sa panne
  n'arrête pas KoproGo, et le geste se relance.

| Nᵒ | Flux | S | T | R | I | D | E |
|---|---|---|---|---|---|---|---|
| 1 | navigateur, vers le serveur | 004, 005, 016, 018, 020 | 010, 012, 021, 022 | 007, 027, 029 | 001, 006, 021 | 017 | 003, 012, 014, 018, 022 |
| 2 | personne qui a un lien de notaire, vers le serveur | 013 | = d | 013 | 013, 015 | 017 | 001 s, 013 |
| 3 | entrée, vers le serveur : en-têtes, port des mesures | 028 | 016, 028 | Sluis | 013, 015 | 017 | 028 |
| 4 | une ACP, vers une autre | 001 | 002 | 007 s | 001, 002 | 017 | 001, 003 |
| 5 | syndic, vers administratrice : constat, titre, acte de base | 014, 020 | 009, 014 | 009, 027, 029 | 014, 020 | 009 | 003, 014, 018 |
| 6 | qui encode, vers l'ACP : charge, paiement, pièce | 011 | 011, 012, 019 | 007 | 001, 012, 014 | 017 | 003, 012, 022 |
| 7 | serveur, vers la base des données | 025, 030 | 007, 009, 022 | 007, 008 | 001, 015, 030 | 009, 017 | 001, 007 |
| 8 | serveur, vers la base des clés | 025, 030 | 024 | 024 | 025, 030 | 009 | 025 |
| 9 | serveur, vers le coffre | 025, 030 | 007, 030 | 008 | 025, 028, 030 | 009 | 025 |
| 10 | serveur, vers le stockage | 030 | 007 | 007 | 012, 025, 030 | 009, 017 | 028 |
| 11 | serveur, vers le relais de courriel | 020, 030 | 022, 030 | 027 | 027, 030 | 027 | 018 |
| 12 | `migrate`, vers les deux bases | 025, 030 | 026 | 007 | 015, 030 | = f | 007, 028 |
| 13 | étape de chaque jour, vers la base : vieilles traces, observations, votes notés, empreintes de demandes | 025, 030 | 007, 009 | 007 | = b | = f | 007 |
| 14 | commande du serveur, vers bases, coffre et stockage | 025, 030 | 009, 014 | 007, 027 | 015, 030 | 009 | 014, 018 |
| 15 | personne qui tient le serveur, vers la commande | Sluis | 014 | 007, 027 | 015 | = f | 014 |
| 16 | serveur et commande, vers le journal gardé hors de la machine | = a | 007, 008, Sluis | 024 | 015 | Sluis | = c |
| 17 | journal et clés détruites, vers la commande, après une restauration | 024 | 024 | 024 | 015 | 024 | 024 |
| 18 | horloge, vers le serveur | = a | Sluis | 007 | = b | Sluis | 003 s, 005 s |
| 19 | sauvegarde, vers bases et stockage | Sluis | 008, 024 | Sluis | 024, 025 | Sluis | 024 |
| 20 | supervision, vers santé, mesures et journaux | 028 | = d | = d | 015, 028 | = f | 028 |
| 21 | fin de la chaîne, vers Sluis | = a | 008 | 008 | = b | Sluis | = c |
| 22 | image et dépendances, vers le serveur | 026 | 026 | 026 | 025 | 026 | 026 |

Ce relevé a fait naître SEC-030, et l'empreinte d'une pièce comparée à chaque lecture (SEC-007). SEC-029 vient des règles du 27 décembre.
Un flux neuf ajoute sa ligne ici avant son code.

## 5. Ce que chaque test doit voir

Un test `@security` compte seulement si, la protection retirée, il **échoue**. Voici le défaut à planter.
Plusieurs lignes disent l'essai plutôt que le défaut. Le test, son niveau et le défaut dans le code : [preuves-securite.md](preuves-securite.md).

| Exigence | Précision | Défaut à planter |
|---|---|---|
| **SEC-001** | même réponse et même forme qu'une ACP inconnue ; `Titre-Id` d'une autre personne refusé pareil ; réponses jamais gardées en cache | retirer la politique de lignes ; accepter un titre sans regarder à qui il est. Entre titulaires, et gestes qui écrivent dans plusieurs ACP : voir plus bas |
| **SEC-002** | vaut aussi pour les **personnes**, qui n'ont pas d'ACP : un identifiant est accepté seulement si la personne a ou a eu un titre ici. Sinon, même réponse que pour un inconnu | citer dans un vote une personne d'une autre ACP et lire son nom en retour |
| **SEC-003** | mandat fini pendant la session, délégation dont le mandat est fini, titre à confirmer. Fin d'un titre de syndic préparée : elle ne change rien avant sa [confirmation](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029). Mandat échu : dès le lendemain du dernier jour, à l'heure du serveur, 403, « mandat_echu », pour tout sauf la remise, même un paiement urgent | garder l'état du titre en mémoire ; garder un geste urgent au syndic échu ; croire la date de l'écran |
| **SEC-004** | ralentissement par compte et par origine ; cent échecs de suite au plus, puis un nouveau lien est demandé [N1]. Les dix derniers sont gardés aux [appareils reconnus](#un-appareil-reconnu-sec-004-sec-005-sec-018) ; mot de passe gardé par une fonction lente, réglée au minimum de [N12] ; mots de passe trop connus refusés, sur une liste locale ; un code sert une fois, une période de décalage au plus [N3] | rejouer un code ; ne compter que par compte, puis que par origine ; laisser les échecs venus d'ailleurs fermer l'appareil reconnu |
| **SEC-005** | douze heures au plus ; nouvel identifiant à la connexion ; changer de mot de passe ou de facteur ferme les autres sessions | garder l'ancienne session après le changement |
| **SEC-006** | connexion, activation, délégation, liste des titres, changement de courriel : rien ne dit qu'une personne avait un compte. Même réponse, à l'octet près, et **le même travail avant de répondre** : les mêmes appels, dans le même ordre. La durée elle-même se mesure et se montre, sans seuil : elle dépend de la machine. Seule exception : le refus d'un courriel déjà pris, à l'administratrice, après la vérification de son titre | répondre « déjà utilisé » ; vérifier le courriel avant le titre ; chercher la fiche avant de répondre |
| **SEC-007** | le compte de l'application ne peut ni modifier, ni supprimer un acte, une ligne de `gestes_du_serveur` ou de `gestes_sur_les_fiches`, ni lever le déclencheur. Le fichier d'une pièce est comparé à l'empreinte gardée en base avant d'être rendu : s'il diffère, aucun octet n'est rendu. La fonction d'empreinte est fixée, SHA-256 ou plus forte, et vérifiée sur une valeur connue ; chaque acte a son propre sel, qui ne sort jamais, et la vérification se fait au serveur sans rendre le contenu, ni le type, ni le nom d'un acte : [plus bas](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | modifier une ligne avec le compte propriétaire : la vérification doit le dire ; remplacer un fichier dans le stockage, puis ouvrir la pièce ; donner le même sel à deux actes |
| **SEC-008** | la fin de la chaîne est comparée à une copie gardée hors de la base, et aux documents remis | supprimer la dernière entrée |
| **SEC-009** | coffre lent ou absent : rien n'est écrit. Un constat de vente remplacé et confirmé en même temps : un seul geste passe, l'autre est refusé. Deux gestes de la table de l'[architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre), envoyés ensemble : l'un après l'autre. Les verrous se prennent dans un seul ordre : les fiches triées, puis les ACP triées. Chaque ligne a son test PostgreSQL, à deux connexions : [plus bas](#la-fiche-dabord-lacp-ensuite-sec-009-sec-014-sec-020) | valider l'acte avant la signature ; lire le dernier constat avant de prendre le verrou, ou confirmer sans comparer l'identifiant ; verrouiller la vente au lieu de l'ACP ; prendre l'ACP avant la fiche |
| **SEC-010** | champ inconnu refusé, jamais ignoré ; octet nul refusé dans tout texte, avant la base ; un résultat se recalcule à chaque correction | envoyer une majorité dans le vote |
| **SEC-011** | un IBAN **jamais payé par cette ACP** est signalé (`iban_nouveau`), même pour un fournisseur dit nouveau ; un compte changé l'est aussi (`iban_change`), et le numéro d'entreprise compare mieux que le nom ; un paiement vers un autre compte que celui de la charge, ou de la dette de reprise, est refusé | reprendre un fournisseur connu avec une lettre de plus et un autre IBAN ; payer une dette de reprise sur un autre compte |
| **SEC-012** | types admis : PDF, JPEG, PNG, lus dans le contenu ; nom de fichier neutralisé ; nature de pièce permise par le titre | une page HTML nommée `.pdf` ; un nom avec `../` |
| **SEC-013** | trente jours au plus ; contenu figé à la création ; retrait possible par le syndic suivant ; jeton absent de tout journal et de l'en-tête `Referer` | lien sans fin ; jeton retrouvé dans un journal |
| **SEC-014** | aucun titre pour soi par l'inscription ou la confirmation, à son nom ou comme représentante d'une société, par la détention d'un lot ni par une vente ; qui a inscrit un constat ne le confirme pas ; seules les personnes du constat se confirment ; qui prépare un titre, ou la [fin d'un titre de syndic](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029), ne la confirme pas ; qui écrit un acte de base ne le valide pas, après le premier titre de syndic ; un brouillon d'acte ne cite qu'une pièce déposée à cette fin, et seul qui peut le valider la lit, le temps de l'attente ; aucun mandataire inscrit pour soi ; avant d'inscrire ou de confirmer un titre né d'une assemblée, l'administratrice lit son jour et qui l'a convoquée ; une fiche ne s'inscrit pas sans montrer d'abord ses homonymes ; fiche d'une administratrice changée par la commande seule ; un seul dépannage ouvert par ACP ; pièce de litige fermée à la partie adverse, même en dépannage ; recherche de personnes tracée | s'inscrire titulaire d'un lot ; ouvrir deux dépannages. Le reste : voir plus bas |
| **SEC-015** | noms, courriels, IBAN, jetons, paramètres d'adresse, messages d'erreur de la base ; une valeur reçue ne commence jamais une ligne de journal ; le texte d'une observation, le sel d'un acte et l'empreinte d'une demande | faire échouer une contrainte sur un courriel et chercher ce courriel ; journaliser l'ouverture d'une séance avec son contenu |
| **SEC-016** | cookie strict, `Secure` et `HttpOnly`, **et** origine vérifiée ; aucune page ne s'affiche dans le cadre d'un autre site ; lire ne modifie jamais ; un seul moyen de s'identifier | envoyer un geste depuis une autre origine |
| **SEC-017** | chaque texte, liste et nombre **envoyé** a une borne dans le contrat, et chaque page aussi ; ce que le serveur compose n'en a pas dans le contrat, mais sa taille est mesurée par `mesure` ; débit limité par personne, par ACP, et par origine pour les routes sans session ; quota de pièces ; une part par personne et une réserve, pour l'un et l'autre. Les refus 408, 413, 415, 429 et 503 se jouent sur les routes qui les déclarent (stories 0.2 et 0.7). Chiffres : voir plus bas | un texte de 10 Mo ; une page de 100 000 lignes ; tous les exercices dans une seule réponse |
| **SEC-018** | tout titre qui valide, paie ou appelle demande le second facteur ; un **geste sensible** demande un code de moins de quinze minutes | garder une session d'une heure et changer le compte de l'ACP. Second facteur perdu : voir plus bas |
| **SEC-019** | un nouveau compte ne sert que sept jours après son inscription, et une date d'effet passée n'y change rien ; première inscription annoncée aussi ; l'appel montre depuis quand le compte est inscrit, et le nom de l'ACP comme bénéficiaire | changer le compte et envoyer un appel sans annonce ni mention ; s'en servir le sixième jour, ou avec une date d'effet passée |
| **SEC-020** | un courriel change une fois **confirmé depuis la nouvelle adresse** ; l'ancienne est prévenue ; des coordonnées préparées ne modifient jamais une fiche existante, et l'administratrice seule les lit, jusqu'à la confirmation, au remplacement du constat de vente, ou quatre-vingt-dix jours | préparer un titre pour une personne inscrite, avec un autre courriel. Lecture : voir plus bas |
| **SEC-021** | clé liée à la personne, au titre, à la route et au contenu ; l'accès est vérifié **avant** la clé. Le serveur garde le code et l'identifiant de l'acte, jamais le corps : il le compose de nouveau au rejeu, avec les droits du moment ([ADR 0068](../adr/0068-contrat-d-api-materialise.md), dix-neuvième amendement) ; l'empreinte de la demande est calculée avec une clé du coffre et liée à l'ACP ; elle garde la version de cette clé ; aucune réponse ne la rend ; elle part après trente jours | rejouer la clé d'un autre ; rejouer la sienne une fois le titre clos ; rendre au rejeu le corps de la première réponse ; la calculer sans clé |
| **SEC-022** | paramètres liés, texte échappé, politique de contenu ; dans une recherche, `%` et `_` sont des lettres comme les autres ; documents produits sans réseau ni fichier local ; cellules de CSV neutralisées [N4] | un point nommé `=1+1`, un motif avec une balise, un nom avec un retour à la ligne |
| **SEC-023** | bulletins lisibles par qui tient la séance, jusqu'au PV transmis ; ensuite fermés à tous, dépannage compris, et chacun relit **son seul** vote ; le PV imprimé porte l'empreinte de la chaîne ; corriger un vote laisse une trace ; les observations, le résultat avec les voix sans droit et la trace qui en dépend suivent la même règle : [plus bas](#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029) | lire les bulletins en dépannage ; les lire après le PV ; lire le `mon_vote` d'un autre ; ne fermer que les bulletins ; les garder après [leur terme](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) |
| **SEC-024** | avant la réouverture qui suit une restauration : effacements, accès fermés, fins de titre et accès changés rejoués, puis les autres gestes de la commande refaits ; sessions, liens et jetons annulés, fin de chaîne comparée ; empreinte du courriel effacée avec la fiche ; les observations et les [votes notés](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) effacés le sont de nouveau | restaurer une sauvegarde d'avant l'effacement et chercher la fiche ; ouvrir le service avant l'étape du jour |
| **SEC-025** | un secret par usage ; aucun par défaut ; clé locale refusée hors développement ; clés du coffre non exportables [N5] ; une clé du coffre par usage | démarrer sans secret, ou avec celui de l'essai |
| **SEC-026** | versions figées, composants listés, image désignée par son empreinte ; une faille grave connue bloque | ajouter une dépendance dont la faille est publiée |
| **SEC-027** | l'annonce naît avec l'acte ; un geste sensible est **nommé en premier** dans le courriel groupé ; aucun texte libre dans un courriel ; le titre du destinataire est relu à l'envoi | dix annonces dont un changement de compte : il doit se lire d'abord |
| **SEC-028** | cinq voisins et aucun autre ; port des mesures fermé à l'entrée ; en-tête d'adresse cru seulement d'une entrée déclarée | mettre une adresse dans un document produit et attendre un appel |
| **SEC-029** | un avertissement ne remplace jamais un refus, et ne se saute pas : le serveur le calcule, le rend avec son empreinte, puis attend cette empreinte dans `avertissement_lu` et recalcule tout sous le verrou ; la trace naît avec l'acte et ne se retouche pas. Voir [plus bas](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) ; la trace se lit avec l'acte, sauf deux exceptions : la séance et la partie adverse | inscrire l'acte sans le rendre ; croire l'empreinte reçue sans la recalculer ; dire qu'une trace n'est pas montrée |
| **SEC-030** | hors développement, chaque voisin prouve son identité avant tout échange : les deux bases, le coffre, le stockage, le relais. Voir [plus bas](#un-voisin-qui-prouve-qui-il-est-sec-030) | accepter tout certificat ; repasser en clair |

**SEC-014 porte plusieurs règles sous un seul numéro.** Le numéro reste. Chaque règle a son test et son défaut, qui citent la règle du modèle qu'ils
gardent : S3, T8, T10, B2, B3, A5… L'exigence est tenue quand toutes le sont, et non quand un seul test passe.

**Gestes sensibles.** La liste est celle de FR-003. Le gate `conception` la compare à cette table et au contrat.

| Geste sensible | Route |
|---|---|
| Inscrire ou confirmer un titre, délégation comprise | `POST /acps/{acp}/titres` |
| Inscrire ou confirmer une détention, vente comprise | `POST /acps/{acp}/lots/{lot}/detentions` |
| Ouvrir un dépannage | `POST /depannages` |
| Inscrire ou changer un compte de l'ACP. Le reste des règles propres ne l'est pas | `POST /acps/{acp}/regles` |
| Remettre un lien de vente. Le retirer ne l'est pas | `POST /acps/{acp}/ventes/{vente}/lien` |
| Rembourser un avoir. Encoder un paiement reçu ne l'est pas | `POST /acps/{acp}/encaissements` |
| Changer son courriel | `PUT /moi/coordonnees` |
| Remplacer son second facteur. Préparer le premier ne l'est pas | `POST /moi/second-facteur` |
| Changer le courriel ou l'adresse d'une fiche dont le compte n'est pas ouvert. Inscrire une personne ne l'est pas | `POST /personnes` |
| Constater une vente, un autre transfert ou une correction, ou les dire sans suite | `POST /acps/{acp}/ventes/{vente}/transfert` |
| Clore un titre, retrait d'une délégation compris | `POST /acps/{acp}/titres/{titre}/cloture` |
| Valider un acte de base. En écrire ou en corriger le brouillon ne l'est pas | `POST /acps/{acp}/actes-de-base/{acte}/validation` |
| Inscrire le mandataire d'un lot | `POST /acps/{acp}/lots/{lot}/mandataire` |
| Demander l'effacement de ses données | `POST /moi/effacement` |
| Remplacer un litige, pour ajouter ou retirer une charge aussi. En inscrire un, sa fin ou un jugement ne l'est pas | `POST /acps/{acp}/litiges` |

Un code trop ancien donne un refus qui le dit : on se reconnecte, puis on recommence. Celui qui n'a pas de second facteur
redonne son mot de passe. Corriger soi-même son adresse ou son téléphone n'est pas un geste sensible. Chaque ligne a son
test, avec un code de plus de quinze minutes. Son défaut : oublier le contrôle sur cette route seule.

**Durées, par délégation du PO** : session douze heures ; lien de premier accès sept jours ; lien de mot de passe
oublié une heure ; lien de vente trente jours ; coordonnées jamais confirmées effacées après quatre-vingt-dix jours,
et le titre reste à confirmer ; courriel à confirmer effacé quatre-vingt-dix jours après sa saisie.

Les précisions qui suivent sont décidées **par délégation du PO**. Chaque défaut est à remettre dans un test à part.

### Coordonnées d'une personne à inscrire (SEC-020)

Règles : A5, C8, FR-013, FR-025.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Bruno envoie l'adresse et le courriel d'Ida, puis relit la vente et les lots : il a le nom et le droit, rien d'autre. De même pour Paul, le commissaire et Nadia | rendre `a_inscrire` à tout lecteur de la vente ou des lots |
| Une requête propose Claire. Paul et Bruno relisent la requête et l'assemblée : le nom, sans adresse ni courriel | rendre le point tel qu'il a été envoyé |
| Le dossier du notaire et l'export ne les portent pas non plus. Après la confirmation, un dépannage ne les rouvre pas | les ajouter au dossier du lien |
| Sofia les lit avant de confirmer. Juste après, la même lecture ne les donne plus, et la ligne n'existe plus en base | garder la ligne après la confirmation |
| Bruno remplace son constat : les coordonnées de l'ancien ne se lisent plus, même par Sofia, et leur ligne n'existe plus en base. Celles du nouveau se lisent | garder les coordonnées du constat remplacé jusqu'à la confirmation |
| Sans confirmation : lues au quatre-vingt-dixième jour, effacées au quatre-vingt-onzième. Le titre reste à confirmer, et il faut les redonner | arrêter le travail qui efface |

### Courriel à confirmer (SEC-001, SEC-006, SEC-007, SEC-018, SEC-020, SEC-027)

Règles : A5, FR-002,
[architecture § 4](architecture.md#4-infrastructure-du-serveur) et ADR 0069, cinquième amendement.

- **Code récent** : pour ajouter, remplacer ou retirer. Le contrat ne le demande pas pour une première inscription, avec
  ou sans courriel : une fiche seule ne donne aucun droit. Le second facteur de l'administratrice reste exigé.
- **Motif** : demandé pour ces trois gestes. Il dit qui l'a demandé et comment, par la fonction, sans nommer personne. Absent, le
  geste s'inscrit et la trace dit « motif non donné » (A2). Il reste dans `gestes_sur_les_fiches`. Les gestes de la commande du
  serveur gardent un motif obligatoire (S5, cas 5).
- **Motif libre, non chiffré : il convient.** La table est hors de toute ACP, aucune route ne la rend, et l'exploitant seul la
  lit. La même règle vaut pour `gestes_du_serveur`.
- **Garde des deux tables** : cinq ans, puis suppression par le compte propriétaire, jamais par celui de l'application
  ([architecture, § 9 bis](architecture.md#garder-les-traces-cinq-ans)). Durée en groupe C (modèle, § 13, question 36).
- **Un seul refus dit qu'un courriel est pris** : le 422 `regle_non_respectee` de `POST /personnes`, à l'administratrice, après
  son titre. `PUT /moi/coordonnees` ne le dit pas : le lien du nouveau courriel est alors refusé comme un lien expiré.
- **Deux cas d'usage écrivent dans plusieurs ACP, et aucun autre** : la commande du serveur, qui n'y lit, à une
  fermeture, que ce qui a été fait sous cet accès ; et le geste de l'administratrice sur une fiche, qui y lit un seul oui ou
  non, pour un courriel : quelqu'un d'autre peut-il poster l'annonce ?

**Annonce `courriel_modifie`** : à la personne seule, sur papier, jamais par courriel. Ni courriel, ni motif. Une exception, le
syndic : voir plus bas.

| Geste | Texte |
|---|---|
| Ajouté | « Un courriel a été inscrit sur votre fiche KoproGo le 14 avril 2027 à 9 h, par l'administratrice. Tant que vous n'avez pas ouvert votre compte, vous recevez tout sur papier. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| Remplacé | « Le courriel inscrit sur votre fiche KoproGo a été remplacé le 14 avril 2027 à 9 h, par l'administratrice. Tant que vous n'avez pas ouvert votre compte, vous recevez tout sur papier. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| Retiré | « Le courriel inscrit sur votre fiche KoproGo a été retiré le 14 avril 2027 à 9 h, par l'administratrice. Vous recevez tout sur papier. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |

| Ce que le test montre | Défaut à remettre |
|---|---|
| Avec un code de plus de quinze minutes, Sofia n'ajoute, ne remplace ni ne retire rien : 403 `code_recent_requis` | vérifier le second facteur sans regarder son âge |
| Bruno envoie un courriel connu, puis un inconnu : le même 403 `titre_insuffisant`. L'ordre et la durée se vérifient sur le serveur | vérifier le courriel avant le titre |
| Chacun qui se choisit un courriel déjà pris reçoit la même réponse que pour un courriel libre | répondre « déjà utilisé » |
| Après chaque refus, la fiche, l'ancien lien et la trace sont inchangés, et rien n'est annoncé | annuler l'ancien lien avant de vérifier |
| Remplacer ou retirer : l'ancien lien est refusé aussitôt | laisser vivre l'ancien lien jusqu'à sa fin |
| Le lien sert pendant que Sofia remplace le courriel : un seul des deux gestes passe | lire l'état de la fiche avant de prendre le verrou |
| Le compte ouvert, Sofia ne change plus le courriel | oublier de regarder si le compte est ouvert |
| Courriel à confirmer : seuls le lien et son renvoi y partent. Convocation, appel et annonce sont à poster | tenir tout courriel saisi pour confirmé |
| Présent au quatre-vingt-dixième jour, effacé au quatre-vingt-onzième, son empreinte aussi. Un renvoi ne change rien, un remplacement recommence | compter depuis le dernier lien envoyé |
| Sofia lit l'annonce qu'elle doit poster, une fois, et aucune autre annonce de l'ACP | lui rendre toutes les annonces de la personne |
| Sofia n'apprend de chaque ACP rien de plus que ce oui ou non | rendre la liste des titres pour répondre |
| Le motif contient un mot témoin : il est dans la trace, jamais dans l'annonce, la réponse ni le journal | recopier le motif dans l'annonce |

### Adresse d'une fiche (SEC-001, SEC-007, SEC-018, SEC-020, SEC-027)

Même geste, mêmes conditions et même trace que pour un courriel : titre, code récent, version de la fiche, compte pas ouvert. Le
motif est demandé, pas exigé. Un geste change une seule chose, le courriel ou l'adresse.

**Annonce `adresse_modifiee`** : à la personne seule, sur papier, jamais par courriel. Qui la poste, et où, est dans la
[matrice](matrice-des-roles.md#qui-poste-une-annonce). Le syndic et le conseil voient seulement qu'une adresse a changé, sans
la lire.

| Où | Texte |
|---|---|
| Lettre, aux deux adresses | « L'adresse inscrite sur votre fiche KoproGo a été corrigée le 21 avril 2027 à 9 h, par l'administratrice. Cette lettre part à l'ancienne et à la nouvelle adresse. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| Annonce, pour le syndic et le conseil | « L'adresse d'Omar Exemple a été corrigée sur sa fiche KoproGo le 21 avril 2027 à 9 h, par l'administratrice, qui le lui écrit elle-même. » |

**Limite de la 0.1.0** : aucune réponse ne montre l'ancienne adresse. L'administratrice la reprend de ses propres papiers.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Avec un code de plus de quinze minutes : refusé, la fiche et la trace sont inchangées. Sans motif : l'adresse change, la trace dit « motif non donné » | oublier ce contrôle pour l'adresse ; taire l'absence du motif |
| Un courriel et une adresse dans le même envoi : refusé, rien ne change | appliquer le premier et taire l'autre |
| Le compte ouvert, Sofia ne corrige plus l'adresse. Omar corrige la sienne | regarder l'état du compte pour le courriel seulement |
| Corriger l'adresse ne change ni le courriel, ni son lien, ni le délai de quatre-vingt-dix jours | passer par la même écriture que le courriel |
| La réponse et l'annonce ne montrent ni l'ancienne adresse, ni la nouvelle, ni le motif | citer la nouvelle adresse dans le texte |
| Bruno et Paul voient qu'une adresse a changé, sans la lire. Omar n'est pas dans leur liste de personnes à prévenir. Nadia ne voit rien | ajouter Omar à cette liste ; annoncer à tous les copropriétaires |
| Sofia reçoit toujours l'annonce à poster, même si Bruno a un compte ouvert | garder la règle du courriel |
| Aucun courriel ne part | envoyer au courriel à confirmer |

### Courriel d'un syndic, fiche d'une administratrice (SEC-014, SEC-018, SEC-020, SEC-027)

Règles : A5, S5, C8, FR-002, FR-050.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Le courriel d'un syndic au compte pas ouvert est ajouté, remplacé ou retiré : tous les copropriétaires de chaque ACP où ce titre est inscrit en sont prévenus, sans lire le courriel. De même par la commande du serveur | oublier l'un des trois ; montrer le courriel |
| Le courriel ou l'adresse d'une administratrice, par `POST /personnes` : 422, compte ouvert ou non | regarder l'état du compte avant la qualité |
| Son compte ouvert, elle change elle-même son courriel et son adresse | bloquer aussi ses propres gestes |
| La commande du serveur change l'un et l'autre tant que le compte n'est pas ouvert. Compte ouvert : refusé | ne traiter que le courriel ; accepter un compte ouvert |

### Titulaires d'un même lot, et les deux côtés d'une vente (SEC-001, SEC-003)

La règle a deux bords, donc deux défauts opposés. Un test qui n'en voit qu'un ne suffit pas.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Ève et Marc tiennent C2. L'appel est au nom d'Ève. Marc lit cet appel, les paiements et l'écart de C2 | lire selon la personne nommée sur l'appel : Marc ne voit plus rien |
| Ève a aussi un autre lot, seule. Marc n'en lit ni appel, ni paiement, ni écart, ni solde. Il ne lit ni l'adresse, ni le courriel, ni l'IBAN d'Ève | étendre la lecture à tous les lots du cotitulaire |
| Ida a acheté A2 à Nadia. Ida ne lit ni les appels, ni les paiements, ni l'écart de Nadia, même d'avant l'acte. Nadia ne lit rien d'Ida | lire selon le lot seul, sans regarder le côté de la vente |
| Un appel passe de Nadia à Ida. Nadia lit le sien, à l'état « passe », sans `remplace_par`. Ida lit le nouveau. L'identifiant reçu dans `remplace` lui donne la même réponse qu'un appel inconnu | rendre `remplace_par` au vendeur ; ouvrir à Ida l'appel cité dans `remplace` |
| Une assemblée inscrite après le constat, et pas traitée : l'avertissement dit à Sofia son jour, et rien d'autre. Elle continue : l'assemblée est notée « non traitée ». La séance lui reste fermée | rendre l'assemblée entière, ou une procuration, dans l'avertissement ; confirmer sans avertir |
| Marc cède sa part. Dès la confirmation, sa session ouverte ne lit plus les appels suivants de C2 | garder la liste des titulaires en mémoire |

**Inscrire les titulaires d'un lot** (C8) : l'administratrice n'inscrit seule que les premiers titulaires d'un lot. Ensuite, tout
changement passe par un constat du syndic, qu'une administratrice confirme.

### Constater et confirmer (SEC-001, SEC-009, SEC-014, SEC-020)

Règles : C8, FR-004, FR-013, FR-043. Elles valent pour une vente, un autre transfert et une correction. Après chaque refus, rien
n'a changé et rien n'est annoncé.

**Qui a constaté ne confirme pas.** Refus : 403 `titre_insuffisant`.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sofia a inscrit le dernier constat du dossier : elle ne le confirme pas. Une autre administratrice le confirme | oublier la règle |
| Elle a inscrit une version remplacée, ou un « sans suite » du même dossier : même refus | lire le dernier constat seul |
| Son titre de syndic est clos depuis : même refus | comparer les titres, et non les personnes |
| Elle a agi comme représentante d'une société : même refus | comparer à la société |

**Les personnes du constat, et elles seules.** Refus : 422 `regle_non_respectee`.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Une personne en plus, en moins, ou autre : refusé | comparer leur nombre ; vérifier la première seule |
| Un autre droit, ou une autre part : refusé | comparer les personnes seules |
| Personne citée par sa fiche : une autre fiche au même nom est refusée | comparer le nom quand le constat donne la fiche |
| Personne citée par son nom : la fiche rattachée porte ce nom. Une majuscule, un accent, un espace, un trait d'union ou une apostrophe, droite ou courbe, ne compte pas ; une lettre compte | accepter toute fiche ; comparer à la lettre près |
| Le constat donne un courriel : la fiche confirmée porte celui-là, majuscules mises à part, ou aucun. Un autre courriel : refusé | regarder le nom seul ; comparer les majuscules du courriel |
| Le constat ne donne pas de courriel : la fiche neuve n'en reçoit pas à la confirmation | accepter un courriel envoyé à la confirmation |
| Le refus est le même dans tous ces cas, et ne nomme personne | dire quelle personne diffère |
| Bruno voit la fiche retenue après la confirmation, jamais avant ni dans un refus | la rendre dans le dossier en attente |

**Un nouveau titre de syndic n'attend pas.** Décidé par le PO le 2026-12-26 (C8).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Le titre de Claire est inscrit : elle constate le jour même, et c'est accepté | garder une attente |
| Le jour envoyé par l'écran ne compte pas : le serveur lit son horloge | croire le jour reçu |

Les gestes d'une même ACP passent l'un après l'autre. Chaque ligne de la table de
l'[architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre) est un test à deux connexions.

### La fiche d'abord, l'ACP ensuite (SEC-009, SEC-014, SEC-020)

Règles : A5, B3, C8, T10, [ADR 0070](../adr/0070-petite-comptabilite-derriere-un-port.md), dixième au treizième, quinzième et
seizième amendement. Un geste
prend toutes ses fiches, dans l'ordre de leurs identifiants, puis toutes ses ACP, de même. Il relit tout une fois les verrous pris.
Chaque test se joue sur PostgreSQL, à deux connexions, dans les deux ordres. Après un refus, rien n'est écrit.

| Envoyés ensemble, ce que le test montre | Défaut à remettre |
|---|---|
| Titre de syndic inscrit, puis confirmé, et courriel de la même fiche remplacé, puis retiré. Le titre d'abord : le changement est annoncé à tous dans cette ACP aussi. Le courriel d'abord : le titre lit la fiche d'après, et il est refusé si elle n'a plus de courriel | ne prendre que l'ACP pour le titre ; lire la liste des ACP avant de verrouiller la fiche |
| Les deux mêmes gestes sur deux ACP, avec un acte qui cite la fiche : tous finissent, sans blocage | prendre l'ACP avant la fiche ; faire attendre la fiche à l'acte qui la cite |
| Constat confirmé, vente puis correction, et courriel d'un titulaire nommé changé. La confirmation d'abord : la personne en est prévenue dans cette ACP aussi. Le courriel d'abord : la confirmation compare au nouveau, et refuse (422) s'il n'est pas celui du constat | ne prendre que l'ACP ; comparer une fiche lue avant son verrou |
| Titre ou titulaire inscrit, et effacement de la même personne : un seul passe. L'effacement est refusé (422, « titre_en_cours »), ou l'inscription l'est (422, « fiche_effacee ») | ne prendre que l'ACP ; chercher un titre avant de verrouiller la fiche |
| Mandataire d'un lot inscrit, et effacement de la même personne : un seul passe. L'effacement est refusé (422, « mandataire_de_lot »), ou l'inscription l'est (422, « fiche_effacee ») | ne chercher que les titres ; ne chercher que ce qui a commencé ; ne prendre que l'ACP ; ne pas relire la fiche |
| Constat confirmé, et mandataire du même lot inscrit : ceux qui ont donné la désignation sont les bons dans les deux ordres, et sa fin aussi | lire les titulaires avant le verrou de l'ACP ; prendre ceux du jour d'effet |
| Constat confirmé qui finit une désignation, et effacement de ce mandataire : aucun blocage. L'effacement d'abord est refusé ; refait après la confirmation, il passe | verrouiller la fiche du mandataire après l'ACP |
| Constat remplacé pendant que la confirmation attend une fiche : 409 `etat_change` | relire le constat avant les verrous ; verrouiller les fiches du nouveau constat après l'ACP |
| Constat remplacé, et une fiche qu'il nomme effacée, avant la même confirmation : 422, « fiche_effacee ». De même pour une version dépassée sur une fiche effacée | contrôler la version d'abord |
| Fin d'un titre de syndic confirmée, et effacement de ce syndic : révoqué, puis démissionnaire, un test chacun. L'effacement d'abord : refusé, « titre_en_cours ». La confirmation d'abord : refusé, « titre_en_cours » jusqu'au dernier jour compris, puis « dossier_a_remettre ». Aucun blocage | ne compter que les titres ; lire les titres et les passations en deux requêtes |
| Remise complète déclarée, et effacement du syndic sortant, un test chacun pour un mandat échu, révoqué et terminé par une démission. La remise d'abord : il passe. L'effacement d'abord : 422, « dossier_a_remettre » ; refait après la remise, il passe. Remise incomplète : refusé dans les deux ordres | ne retenir que le mandat échu ; libérer dès qu'une remise est déclarée ; lire la passation avant le verrou de l'ACP |
| Mandat de syndic échu : titre du successeur clos, et, un test chacun, second facteur retiré, accès fermé, nom corrigé. Dans les deux ordres, aucune annonce ne part pour ce mandat, et la clôture passe. Aucun blocage | compter un mandat échu ; ajouter une ACP à la liste une fois un verrou d'ACP pris ; prendre à la clôture la fiche du syndic échu, après l'ACP |
| Deux confirmations, dans deux ACP, nomment les deux mêmes personnes dans l'ordre inverse : les deux passent, sans blocage | verrouiller les fiches dans l'ordre de la demande |
| PV signé, et effacement d'une personne à qui il donne un titre. L'effacement d'abord : la signature passe, ce titre n'est pas préparé, et la réponse le dit. La signature d'abord : le titre est préparé, l'effacement passe, puis la confirmation est refusée (422, « fiche_effacee ») | ne prendre que l'ACP ; lire la fiche avant son verrou |
| PV signé, et vente confirmée dans la même ACP, avec les mêmes personnes : les deux passent, sans blocage | prendre l'ACP avant les fiches ; suivre l'ordre du PV |
| PV rédigé de nouveau, avec une autre personne élue, pendant que la signature attend une fiche : 409 `etat_change` | ne pas relire le PV ; verrouiller la nouvelle fiche après l'ACP |

Cet ordre n'est pas éprouvé : aucun code n'existe. Il l'est avec l'incrément qui l'introduit.

### L'assemblée et les paiements, sous le verrou de l'ACP (SEC-007, SEC-009)

Règles : G17, C16, C19, FR-024, [architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre),
[ADR 0070](../adr/0070-petite-comptabilite-derriere-un-port.md#dix-septième-amendement-du-2026-12-26). Chaque paire se joue sur PostgreSQL, à deux
connexions, dans les deux ordres. Après un refus, rien n'est écrit. Défaut à remettre partout : lire l'état avant le verrou.

| Envoyés ensemble | Ce que le test montre |
|---|---|
| Point ajouté et convocation | la convocation d'abord : le point est refusé. Le point d'abord : elle le porte |
| Présence corrigée, puis vote corrigé, un test chacun, et PV signé | la signature d'abord : la correction est refusée. La correction d'abord : la signature est refusée (409), et le PV se rédige de nouveau |
| PV rédigé de nouveau et PV signé | la signature d'abord : la rédaction est refusée. La rédaction d'abord : la signature est refusée (409) |
| Arrivée, puis départ noté, un test chacun, et vote | la majorité se calcule avec ceux qui étaient là au moment du vote, dans les deux ordres |
| Charge payée et charge annulée | le paiement d'abord : l'annulation est refusée (422). L'annulation d'abord : le paiement est refusé (409) |
| Deux paiements d'une même charge | un seul passe |
| Deux contre-passations d'un même encaissement | une seule passe |

### Ouvrir une session, créer un lien (SEC-004, SEC-005, SEC-006, SEC-018)

Règles : FR-002, FR-003, FR-045, S5, [architecture, § 4](architecture.md#ouvrir-une-session-créer-un-lien),
[ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#quatorzième-amendement-du-2026-12-26). L'état du compte est relu sous le verrou de la
fiche, dans la transaction qui écrit. Chaque paire se joue à deux connexions, dans les deux ordres. Après un refus, rien n'est écrit.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Connexion, et mot de passe posé, second facteur activé, remplacé ou retiré, accès fermé ou effacement, un test chacun. Le geste d'abord : 401 `connexion_refusee`, la même réponse qu'une connexion ratée. La connexion d'abord : le geste ferme sa session | relire avant le verrou ; oublier un des états ; un geste sans le verrou |
| Connexion pour un code récent, et les mêmes gestes : de même. L'ancienne session ne reçoit aucun moment de code | mettre à jour la session ouverte |
| Mot de passe oublié, et courriel remplacé, accès fermé ou effacement, un test chacun. Le geste d'abord : 202, aucun lien. La demande d'abord : son lien est refusé, « lien_inutilisable » | créer le lien sans relire |
| Mot de passe oublié pendant qu'un autre geste tient la fiche, pour ce courriel puis pour un inconnu : 202, après les mêmes appels, avant tout verrou | chercher la fiche, ou attendre le verrou, avant de répondre |
| Cinq demandes de mot de passe oublié, puis une sixième, pour un courriel inscrit, puis pour un inconnu : cinq fois 202, puis 429 `trop_d_essais`, la même réponse, et rien n'est gardé. Quinze minutes après la première : 202 | ne compter que les courriels inscrits ; compter les refus ; compter après avoir gardé la demande |
| Trente demandes d'une même origine, pour trente courriels, puis une autre : la dernière reçoit 429, une autre origine reçoit 202 | ne compter que par courriel |
| Demande gardée, pour un courriel inscrit puis un inconnu : la même forme, l'empreinte et le moment, aucun courriel en clair | n'écrire que pour un courriel inscrit ; garder le courriel |
| Demande qui ne peut pas être gardée : 503, pour un courriel inscrit comme pour un inconnu | répondre 202 sans rien garder |
| Suite en échec, puis serveur arrêté et relancé : un seul lien part, dans l'heure | garder la demande en mémoire ; l'effacer avant de créer le lien |
| Suite en échec plus d'une heure : demande effacée, aucun lien. Une nouvelle demande marche | recommencer sans fin ; envoyer un lien après l'heure |
| Usage d'un lien, et les mêmes gestes. Le geste d'abord : 422 `champ_invalide`, « lien_inutilisable », ni mot de passe, ni session | relire le lien, pas le compte |
| Second facteur préparé, puis activé, ou nouveau courriel demandé, et accès fermé ou effacement. Le geste d'abord : 401 `non_connecte`, ni secret, ni lien | se fier à la session lue avant le verrou |
| Même code de secours, même code de l'application ou même lien, envoyé deux fois ensemble : un seul passe | le marquer utilisé hors de la transaction |
| Fiche tenue par un autre geste : le hachage est fini avant que la connexion attende | hacher sous le verrou |
| Session ouverte depuis douze heures, utilisée sans arrêt : refusée | repousser la fin à chaque appel |

### Un appareil reconnu (SEC-004, SEC-005, SEC-018)

Règles : FR-003, [N1], [N13]. Décidé par délégation du PO. **But** : les échecs venus d'ailleurs ne privent pas une personne de son accès.

- **Reconnu** : un appareil où la personne a réussi une connexion entière, second facteur compris si elle en a un. Il garde une marque : une valeur tirée au
  hasard, dans un cookie à part, `HttpOnly`, `Secure` et `SameSite=Strict`. Le serveur n'en garde que l'empreinte, liée à la personne.
- **Cent échecs de suite au plus, en tout.** Au quatre-vingt-dixième hors d'un appareil reconnu, le mot de passe n'y suffit plus : il faut un nouveau lien. Les
  dix restants sont gardés aux appareils reconnus, tous ensemble. Dix échecs de suite chez eux annulent leurs marques.
- **La marque n'est pas un accès.** Elle n'ouvre rien seule et ne remplace ni le mot de passe, ni le second facteur. Elle ne vaut que pour sa personne.
- **Elle finit** quatre-vingt-dix jours après la dernière connexion entière, et tout de suite si le mot de passe change, si l'accès est fermé, si la fiche est
  effacée ou après une restauration.
- Les chiffres quatre-vingt-dix et dix sont des hypothèses. Leur somme ne dépasse jamais cent.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Quatre-vingt-dix échecs ailleurs : le bon mot de passe est refusé ailleurs, et accepté sur l'appareil reconnu | un seul compteur pour tous les appareils |
| Quatre-vingt-neuf échecs ailleurs : le bon mot de passe passe encore, ralenti | `>=` devient `>` |
| Dix échecs sur un appareil reconnu, puis le bon mot de passe : traité comme un appareil inconnu | ne pas les compter ; un compteur par marque |
| Connexion sur l'appareil reconnu alors que le mot de passe ne suffit plus ailleurs : ailleurs, le nouveau lien reste demandé | remettre tous les compteurs à zéro |
| Marque d'une autre personne, inventée ou finie : traitée comme absente, sans le dire | chercher la marque sans la personne |
| Appareil reconnu, second facteur actif : le code est demandé | s'en passer sur un appareil reconnu |
| Mot de passe changé, accès fermé, effacement, restauration, un test chacun : la marque ne vaut plus | n'annuler que les sessions |
| Compte inscrit ou inconnu, avec ou sans marque : la même réponse | dire que l'appareil est reconnu, ou que l'accès est limité |

### La session de qui agit, et les liens de vente (SEC-005, SEC-009, SEC-013)

Règles : C1, C7, G2, M2, M6, S2, S5, T10, FR-003, FR-043, FR-050, [architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre),
[ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#quinzième-amendement-du-2026-12-26), quinzième au dix-huitième amendement, et
[ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#seizième-amendement-du-2026-12-26), seizième au dix-huitième. Un geste qui ouvre un accès durable, ou un accord,
prend aussi la fiche de qui agit, triée avec les autres, et relit sa session sous les verrous. Clore un titre, délégation retirée comprise,
suit la même règle : la clôture peut ouvrir un accès à qui présidait la dernière assemblée (M6). Sa fiche n'est pas
prise. Elle ne rend rien à un ancien syndic (M2). Un geste sans retour, qui détruit une clé ou une
donnée, suit la même règle. Il y en a cinq : transmettre un PV, l'effacement de sa fiche, un courriel remplacé ou retiré, tout constat, la confirmation. Remplacer un litige
la suit aussi, sans être un geste sans retour : il n'efface rien (G17). Un geste que la fermeture d'un accès
liste à l'exploitant aussi : délégation préparée, compte de l'ACP inscrit ou changé. Les gestes envoyés ensemble se jouent à deux
connexions, dans les deux ordres. Après un refus, rien n'est écrit.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Accès de qui agit fermé, et titre inscrit ou confirmé, titulaires ou transfert confirmés, délégation préparée, dépannage ouvert, `POST /personnes`, accord au courriel, un test chacun. La fermeture d'abord : 401 `non_connecte`. Le geste d'abord : il vaut ; l'accord prend fin et le dépannage ne sert plus à cette personne | oublier un des gestes ; se fier à la session lue avant les verrous |
| Effacement de sa fiche, et accès fermé, puis mot de passe posé, un test chacun. Le geste d'abord : 401 `non_connecte`, rien n'est effacé. L'effacement d'abord : il vaut, et le geste est refusé | se fier à la session lue avant le verrou |
| Premier constat, constat qui en remplace un autre, constat « sans suite », un test chacun, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, rien n'est écrit ; un constat déjà là et ses coordonnées en attente restent. Le constat d'abord : il vaut | ne prendre que l'ACP ; se fier à la session lue avant les verrous |
| Mandat de syndic échu, titre du successeur clos, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, et le successeur reste syndic. La clôture d'abord : elle vaut. Dans les deux ordres, l'ancien syndic ne retrouve aucun pouvoir : il n'a que la remise, si elle n'est pas déclarée | rendre un pouvoir à l'ancien syndic ; ne prendre que l'ACP ; se fier à la session lue avant les verrous |
| Titre du dernier syndic clos, sans aucun autre, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, le titre reste, aucune passation ne s'ouvre, et qui présidait ne lit rien de plus. La clôture d'abord : elle vaut, et la passation s'ouvre | les mêmes |
| Délégation retirée, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, la délégation reste. Le retrait d'abord : il vaut | les mêmes ; oublier qu'une délégation est un titre |
| Compte de l'ACP inscrit, puis changé, un test chacun, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, le compte ne change pas, et la liste à relire ne le porte pas. Le changement d'abord : il vaut, et il est dans la liste | ne prendre que l'ACP ; se fier à la session lue avant les verrous ; lire la liste avant le verrou de la fiche |
| Deux confirmations, où la personne nommée et celle qui agit s'inversent : les deux finissent, sans blocage | verrouiller la fiche de qui agit à part, hors du tri |
| Lien de vente créé, et accès fermé. La fermeture d'abord : 401, aucun lien. Le lien d'abord : il est retiré, 404 | ne prendre que l'ACP ; ne pas relire la session ; lister les liens avant le verrou de la fiche |
| Lien de vente créé, et mot de passe posé. Le mot de passe d'abord : 401, aucun lien. Le lien d'abord : il sert encore | ne pas relire la session ; retirer le lien |
| Lien de vente créé, et titre clos. La clôture d'abord : 403 `titre_insuffisant`, aucun lien. Le lien d'abord : il sert jusqu'à sa fin ou son retrait | ne relire que la session ; retirer le lien |
| Dossier de vente changé pendant que la création du lien attend : 409 `etat_change`, aucun lien | ne pas relire le dossier |
| Lien de vente créé, puis fiche de son auteur effacée : le lien sert jusqu'à sa fin, et son retrait marche encore | le retirer à l'effacement ; perdre le lien vers son dossier |
| Lien de vente créé, titre clos, puis accès fermé : le lien est refusé, sans annonce dans cette ACP | ne parcourir que les ACP où un titre compte |
| Litige remplacé, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, le premier litige reste en vigueur, les votes notés restent retenus, aucun mois ne commence, et aucune ligne « votes notés plus retenus » ne s'écrit. Le remplacement d'abord : il vaut | tenir ce geste pour un geste ordinaire ; se fier à la session lue avant le verrou |
| PV transmis, et accès de qui agit fermé. La fermeture d'abord : 401 `non_connecte`, le PV n'est pas transmis, les observations et les votes notés sont là. La transmission d'abord : elle vaut | les mêmes |

### Chercher une personne dans toutes les ACP (SEC-005, SEC-009, SEC-020, SEC-027)

Règles : A5, S5, T8, [architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre),
[ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#quatorzième-amendement-du-2026-12-26). L'effacement, le courriel d'un
syndic et la commande du serveur appellent la même fonction. Elle pose les ACP une à une et n'ouvre aucun accès. Un parcours incomplet est une panne.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Un titre, puis une désignation, dans la dernière de trois ACP : l'effacement est refusé, avec la raison, sans nommer l'ACP ni le lot | chercher sans ACP posée ; s'arrêter à la première ACP |
| Effacement, une ACP ne répond pas ou sa lecture échoue : 503. La fiche, sa clé et les sessions restent | tenir zéro ligne pour « rien trouvé » ; passer à l'ACP suivante après une erreur |
| Courriel d'un syndic changé, une ACP ne répond pas : 503. Ni le courriel, ni les annonces ne changent. De même par la commande du serveur, pour chacun de ses gestes | annoncer aux seules ACP qui ont répondu |
| Mandat échu, révoqué, puis terminé par une démission, un test chacun, à son nom puis comme représentant, sans successeur puis avec : l'effacement est refusé, « dossier_a_remettre », et aucune des trois annonces ne part pour ce mandat. Représentant parti, la société encore syndic : de même. Remise complète déclarée : il ne retient plus rien | ne retenir que le mandat échu ; libérer dès qu'un successeur est en fonction ; compter ce mandat dans les annonces ; ne regarder que le titre de la société |
| Décès, dissolution, erreur de saisie, un test chacun : aucune remise n'est attendue, et rien ne retient l'effacement, représentant de la société dissoute compris. Un autre titre en cours le retient toujours, « titre_en_cours » | compter toute passation non remise ; ouvrir une passation pour une erreur de saisie |
| Titre de syndic qui finit pendant qu'une ACP est lue : l'effacement est retenu, avant par le titre, après par la passation | lire les titres, les désignations et les passations en plusieurs requêtes |
| Titre clos pendant que le geste attend le verrou de l'ACP : relu clos, aucune annonce pour lui | se fier à la liste sans relire ; figer l'image de la base avant le verrou |
| Geste commencé avant minuit et fini après : un seul jour pour toutes les ACP | relire l'horloge à chaque ACP |
| Pendant le parcours, une pièce, un appel ou un vote est demandé : aucune ligne | poser la portée ordinaire de l'ACP |
| Claire n'a pas de titre à son nom, mais représente la société syndic de deux ACP, compte pas ouvert. Son courriel est changé : une annonce à tous dans chacune | ne chercher que les titres à son nom |
| Second facteur retiré, accès fermé, nom corrigé, un test chacun : une annonce dans chacune des deux ACP. Ce titre clos dans l'une : l'autre seule est prévenue | ne chercher que les titres à son nom ; compter un titre clos |

### Une fiche effacée ne sert plus (SEC-003, SEC-005, SEC-014, SEC-020, SEC-024)

Règles : A5, B3, C8, C19, G19, T8, S5, FR-045, [ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#treizième-amendement-du-2026-12-26), treizième et dix-huitième amendement,
[ADR 0070](../adr/0070-petite-comptabilite-derriere-un-port.md#quinzième-amendement-du-2026-12-26). Une seule fonction du domaine le dit. Le refus est
422 `regle_non_respectee`, raison « fiche_effacee ». Il vient après les 403 et avant le contrôle de version. Rien ne change.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sans le titre, ou sans code récent : 403, que la fiche soit effacée ou non. Une personne que l'appelant ne peut pas citer reste inconnue | regarder la fiche avant le titre ; dire « effacée » d'une personne d'une autre ACP |
| Courriel, adresse, titre, lot, désignation de mandataire, délégation, procuration, personne mise sur une liste, sauf celle des signataires d'un PV, un test chacun : refusé dès la préparation | ne vérifier qu'à la confirmation ; oublier un des gestes |
| Signataire effacé entre la séance et la signature : cité, et le PV passe. Sa fiche ne change pas | appeler la fonction pour un signataire |
| PV signé, qui donne un titre à une personne effacée, puis à une société dont le représentant l'est : 200, le PV et ses décisions sont validés. `titres_non_prepares` donne la nature du titre et le nom écrit dans le PV. Les autres titres sont préparés, et le syndic en place le reste | refuser la signature ; préparer quand même ; ne pas le dire ; ne préparer aucun titre ; clore le titre en place ; ne regarder que la personne |
| Titre, délégation ou constat préparé, fiche effacée, puis confirmation : refusée. Le syndic remplace le constat | ne vérifier qu'à la préparation ; répondre `etat_change` |
| Les deux mêmes tests pour le représentant d'une société | ne regarder que la personne qui a le titre |
| Procuration durable, personne nommée effacée avant l'ouverture : ni au quorum, ni au vote. Le mandant en donne une autre | ne vérifier qu'au dépôt ; ne vérifier qu'au vote |
| La même, effacée entre l'ouverture et un vote : aucune voix par elle, et le quorum reste acquis | ne vérifier qu'à l'ouverture |
| Chaque geste de la commande du serveur qui vise une personne, un test chacun : refusé, et elle dit pourquoi | oublier la commande |
| La recherche du nom ne rend pas la fiche, à l'administratrice non plus | rendre la fiche sans son nom |
| La même personne, même nom et même courriel, est inscrite de nouveau : une fiche neuve. « Toutes mes données » ne montre rien d'avant, et ni une réponse, ni une trace ne relie les deux | garder l'empreinte du courriel ; retrouver l'ancienne fiche ; noter l'ancien identifiant |
| Aucun geste ne crée de clé pour cette fiche. Chiffrer pour elle est une erreur | créer la clé qui manque |
| Lien d'activation, lien de mot de passe oublié, lien d'un nouveau courriel, code de secours et session d'avant l'effacement, un test chacun : refusés. Aucun mot de passe et aucun second facteur ne se posent sur cette fiche | n'annuler que les sessions ; oublier le courriel en attente |
| Sauvegarde d'avant l'effacement restaurée, puis journal rejoué : marque, clé, courriel et empreinte sont comme après l'effacement. Chaque refus de cette table tient encore | ne rejouer que la clé ; garder l'empreinte ; faire refuser le rejeu par la fonction |
| Avoir rendu par virement : accepté. La fiche ne change pas, aucune clé ne naît pour elle, aucune annonce à cette personne. L'IBAN est chiffré avec la clé de la pièce du remboursement, et jamais rendu | appeler la fonction ici ; recréer la clé ; écrire l'IBAN en clair ; prendre la clé de la demande écrite |
| Avoir rendu par virement, et effacement de la même personne, à deux connexions. L'effacement d'abord : le remboursement passe, l'IBAN est chiffré avec la clé de la pièce et se déchiffre encore, aucune annonce à elle. Le remboursement d'abord : l'IBAN est chiffré avec la clé de la personne, elle est prévenue ; l'effacement passe ensuite, et l'IBAN ne se lit plus | ne prendre que l'ACP ; lire l'état de la fiche avant son verrou ; refuser le remboursement |
| Les deux mêmes gestes, avoir rendu en espèces : il passe dans les deux ordres, sans IBAN. L'effacement d'abord : aucune annonce à elle. Le remboursement d'abord : elle est prévenue, puis l'effacement passe | les mêmes |
| La pièce du remboursement est retirée ensuite : l'IBAN ne se lit plus | le chiffrer avec la clé de l'ACP |

**La réponse d'un effacement** (FR-045, [ADR 0071](../adr/0071-livraison-a-sluis.md#neuvième-amendement-du-2026-12-26)) attend que la ligne du
journal soit sortie, et que la clé soit détruite et inscrite dans la liste des clés détruites. Dix secondes au plus.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sortie du journal retenue, puis libérée avant dix secondes : 201 après, jamais avant | répondre dès la transaction validée |
| Sortie retenue plus longtemps, puis base des clés injoignable, un test chacun : 503 `service_indisponible`, « effacement_peut_etre_fait », sans ce qui reste. La fiche est effacée, les sessions sont fermées, la même demande reçoit 401. La ligne et la clé suivent, une seule fois | rendre le 503 commun ; annuler l'effacement ; répondre 201 ; laisser la clé en vie |
| Un autre geste sur la même fiche pendant cette attente : il n'attend pas, « fiche_effacee » | attendre avec le verrou tenu |

### Nom et coordonnées dans une ACP (SEC-001, SEC-002, SEC-003, SEC-020)

Règles : A5, B3, C5, T1, T8, ADR 0065. Une fiche tient en deux lignes : le nom, et les coordonnées. Un titre inscrit ouvre les deux à la
base. Une désignation de mandataire, ou un titre de société qui nomme son représentant, n'ouvre que le nom. Le cas d'usage dit à qui il se montre.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Mandataire de C2 jamais titulaire, désignation en cours, à venir, puis finie : un titulaire de C2 lit son nom | une politique au titre seul ; ne regarder que la désignation en cours |
| Représentant d'une société syndic : titre en cours, puis clos, puis un nouveau titre qui nomme une autre personne. Un copropriétaire lit chaque nom avec son titre | ne regarder que la personne qui a le titre ; ne garder que les titres en cours |
| Les coordonnées de l'un et de l'autre : aucune ligne, pour tout titre dans l'ACP | ouvrir la fiche entière |
| Leur nom, depuis une ACP où rien ne les nomme : aucune ligne | oublier l'ACP dans la condition |
| Un copropriétaire d'un autre lot : le mandataire est absent de sa réponse | rendre tout nom que la base laisse lire |
| Titre de société à confirmer : l'administratrice seule lit le nom du représentant | compter un titre préparé comme inscrit |
| Un acte cite la personne désignée mandataire, sans titre : refusé, comme une personne inconnue | ouvrir aussi `personnes` par la désignation |

### Qui prépare un titre ne le confirme pas (SEC-009, SEC-014)

Règles : T10, S3, FR-004, FR-006. Refus : 403, « titre_prepare_par_la_meme_personne », et rien ne change (cas 5). Une autre administratrice inscrit ou
confirme. Le titre préparé d'après une décision « sans quorum » ou « selon le PV » est [plus bas](#un-titre-né-dun-procès-verbal-sec-003-sec-007-sec-009-sec-014).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Neuf gestes, un test chacun : ouvrir la séance, noter une présence, noter un vote, produire le PV, le signer, le déposer, déposer la requête, préparer la délégation, préparer le titre. Sofia en a fait un : elle n'inscrit ni ne confirme le titre qui en naît. Rosa le fait | oublier l'un des neuf |
| Sofia inscrit le titre sans citer celui qui est préparé, avec la même pièce : même refus | chercher par le titre cité seul |
| Elle a fait le geste sous un autre titre, clos depuis : même refus | comparer les titres, et non les personnes |
| Aucun titre pour soi (S3, T8). Un titre est à son nom, puis la nomme représentante d'une société ; à l'inscription, puis à la confirmation : quatre cas, refusés, « titre_pour_soi », même sur un jugement. Rosa y arrive | ne comparer que la personne du titre ; ne vérifier qu'à l'inscription ; faire exception pour un jugement |
| La pièce est un jugement, et le titre n'est pas pour elle : une administratrice seule l'inscrit, avant comme après le premier titre de syndic | étendre la règle au jugement |
| PV d'avant l'inscription de l'ACP, ou ROI, qu'elle a déposé : accepté avant le premier titre de syndic, refusé après, même si ce titre est clos | une exception sans fin ; regarder le titre en cours seul |

### Titulaires et acte de base corrigé (SEC-009, SEC-014, SEC-027)

Règles : B2, C8, FR-012, FR-013. Elles jouent dès le premier titre de syndic inscrit, provisoire compris, même clos depuis. Un
titre à confirmer ne compte pas.

| Ce que le test montre | Défaut à remettre |
|---|---|
| L'acte est corrigé après ce titre : chaque lot garde ses titulaires, même renuméroté, avec ses montants | créer un lot neuf pour un numéro neuf |
| Un lot retiré sans dire quels lots le remplacent : refusé | accepter, et perdre ses titulaires |
| Un lot déjà inscrit en remplace un autre : accepté avec les mêmes titulaires et les mêmes droits, sinon refusé | comparer les personnes sans leurs droits |
| Un lot neuf, sans lot d'origine : Sofia n'inscrit pas ses titulaires sans constat (422). Par un constat du syndic : accepté, même après une clôture. L'écran le dit avant la validation de l'acte | regarder seulement s'il a des titulaires ; refuser le constat après une clôture |
| Un numéro de l'acte remplacé désigne toujours le même lot : deux lots qui se citent l'un l'autre sont refusés (422). Un lot réuni garde son numéro : accepté | croire `issu_de` avant le numéro |
| Titre clos depuis : mêmes refus. Titre à confirmer : règle d'avant | lire le titre en cours seul ; compter un titre à confirmer |
| Brouillon écrit avant le titre, validé après : la règle d'après s'applique | vérifier à l'envoi seulement |
| Avant ce titre, ou pour les titulaires oubliés d'un lot déjà dans l'acte avant lui : Sofia inscrit, et tous sont prévenus, avec le lot et le jour, sans nom | oublier l'annonce ; y nommer la personne |
| L'annonce de l'acte corrigé échoue : l'acte n'est pas validé | écrire l'annonce après la transaction |

**Qui écrit un acte de base ne le valide pas**, après le premier titre de syndic (B2, FR-011, FR-012). Refus : 403
`titre_insuffisant`, et l'acte reste un brouillon.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sofia envoie le brouillon : elle ne le valide pas. Rosa le valide | oublier la règle |
| Rosa corrige le brouillon de Sofia : ni l'une, ni l'autre ne le valide | garder le dernier auteur seul |
| Seule la date d'effet change : même refus | tenir une liste de champs |
| Brouillon d'avant ce titre, validé après : même refus. Titre clos depuis : même refus | vérifier à l'envoi seulement ; lire le titre en cours seul |
| Toutes ont touché au brouillon : l'une en écrit un nouveau, une autre le valide | garder les auteurs de l'ancien brouillon |
| Le brouillon est corrigé pendant la validation : un seul des deux gestes passe | lire les auteurs avant de prendre le verrou |

**La pièce d'un acte de base** (B2, S1, FR-011, FR-012). Décidé par délégation du PO. La lecture est gardée par le PO le
2026-12-26, le reste accepté comme base de travail. Un brouillon qui cite une autre pièce est refusé :
422 `regle_non_respectee`, et rien ne change. Le reste est dans l'[architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Le brouillon cite des statuts déposés par une administratrice : accepté, à l'envoi comme à la correction | exiger que la pièce soit de la même personne |
| Il cite une pièce d'une autre nature : refusé, à l'envoi et à la correction. Un test par route | vérifier à l'envoi seulement |
| Il cite des statuts déposés par le syndic : refusé. La même personne, syndic et administratrice, qui les dépose comme syndic : refusé | regarder la nature seule ; regarder la personne, et non la qualité employée |
| Une pièce inconnue, une pièce d'une autre ACP et une pièce d'une autre nature : le même refus, mot pour mot | dire que la pièce n'existe pas |
| Une erreur de saisie cite la pièce de l'acte inscrit : acceptée | exiger un nouveau dépôt |
| Rosa lit la pièce du brouillon de Sofia, puis le valide. Validé, elle ne la lit plus | ouvrir sans regarder l'état de l'acte |
| Rosa corrige le brouillon : elle ne lit plus une pièce déposée par Sofia | lire le seul auteur de l'envoi |
| Le brouillon remplace un acte déjà remplacé : la pièce ne se lit plus | regarder l'état du brouillon seul |
| Le jugement ou le PV cité comme fondement ne s'ouvre pas | ouvrir toute pièce citée par l'acte |
| Une pièce retirée répond 404, même citée par un brouillon | oublier le retrait |
| Chaque lecture a sa ligne : personne, pièce, acte, moment, ni nom de fichier, ni contenu. L'écriture échoue : aucun octet n'est rendu | écrire la trace après l'envoi du fichier ; ignorer son échec |

### Mandataire d'un lot (SEC-003, SEC-014, SEC-018, SEC-027)

Règles : B3, S3, T1, C5, C8, FR-013, FR-043. Être désigné n'ouvre aucun accès. La désignation finit au jour d'effet d'un transfert ou
d'une correction, dans les trois cas de B3, et une seule fonction le dit. Cette fin est
en groupe B (modèle, § 13, question 48).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sofia ne s'inscrit pas mandataire d'un lot : 403 `titre_insuffisant`. Une autre administratrice le fait | vérifier les titulaires seulement |
| Chaque titulaire du lot reçoit l'annonce `mandataire_inscrit`. Les autres copropriétaires ne la voient pas | annoncer au seul premier titulaire ; annoncer à tous |
| Une personne sans titre dans l'ACP, désignée mandataire de C2, n'y lit rien et n'y fait rien : la réponse d'une ACP inconnue | ouvrir un accès par la désignation |
| Trois cas, un test chacun : aucun de ceux qui l'ont donnée n'est encore titulaire ; un seul titulaire reste, sans droit partagé ; le mandataire était titulaire et ne l'est plus. La désignation est finie | oublier l'un des trois ; ne regarder que le mandataire |
| Un autre transfert partiel : la désignation continue | finir à tout transfert |
| Finie, elle ne donne plus de vote : le lot resté partagé est suspendu, et le titulaire seul vote sans désignation | laisser voter l'ancien mandataire ; suspendre aussi le lot d'un seul titulaire |
| Finie, elle ne reçoit plus d'appel : l'appel suivant est au premier titulaire inscrit, dans l'ordre écrit en C5 et FR-013, ou au seul. Qui reste titulaire passe avant qui arrive | adresser l'appel à une désignation finie ; trier les titulaires par nom |
| Vente du 15 juin confirmée le 25 : elle est finie au 15. Un appel ordinaire parti le 20 au nom du mandataire passe à la personne que C5 désigne | finir au jour de la confirmation ; laisser l'appel |
| Ève vend sa part, puis la rachète, ou une correction remet les premiers titulaires : la désignation ne reprend pas | calculer sur les titulaires du jour ; ne lire que les détentions en vigueur |
| Une correction remplace tous ceux qui ont donné la désignation : elle est finie, et les votes déjà donnés restent | relire qui l'a donnée dans les détentions corrigées |

### Annonces d'un jugement et d'un paiement contre-passé (SEC-015, SEC-027)

Règles : A7, C16, FR-026, FR-034. Chaque annonce naît dans la transaction du geste.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Une décision annulée, ou réformée, par un jugement : `decision_annulee` part à tous les copropriétaires | oublier la décision réformée |
| Un paiement contre-passé : `paiement_contre_passe` part à la seule personne concernée | annoncer à toute l'ACP |
| Son courriel ne porte aucun montant | recopier le montant dans le courriel |
| L'annonce échoue : le geste n'est pas fait | écrire l'annonce après la transaction |

### Corriger les premiers titulaires d'un lot (SEC-001, SEC-003, SEC-009, SEC-014, SEC-018, SEC-027)

La correction suit le chemin d'une vente : un constat du syndic avec sa pièce, puis une confirmation avec un code récent (C8).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sofia envoie de nouveaux titulaires sans constat, sur un lot qui en a : refusé, rien n'a changé | regarder si le lot a changé de mains, au lieu de regarder s'il a un titulaire |
| Sofia lit la pièce et les bons titulaires d'une correction, jusqu'à sa confirmation. Le motif n'est jamais dans sa réponse | rendre à Sofia le constat entier ; laisser la pièce ouverte après |
| Sofia ne confirme pas une correction pour un lot à elle, ni avec un code de seize minutes | ne vérifier l'un ou l'autre que pour une vente |
| Un constat de correction remplacé et confirmé en même temps : un seul geste passe, l'autre est refusé (409) | lire l'état avant le verrou |
| Correction et clôture en même temps : l'une, puis l'autre. La clôture d'abord : l'avertissement nomme la correction en attente, et, l'exercice clos, elle devient « à refaire » | oublier la correction dans l'avertissement de la clôture ; confirmer la correction sur un exercice clos |
| Dès la confirmation, la session ouverte d'Ida ne lit plus rien de l'ACP, si elle n'a pas d'autre titre | garder son titre jusqu'à la prochaine connexion |
| Ida lit dans « toutes mes données » ses paiements et son avoir. Ni appel, ni pièce, ni nom de Nadia, ni paiement de Nadia | lire selon le lot, sans regarder à qui est le paiement |
| Nadia ne lit ni les paiements, ni l'avoir d'Ida | lui montrer tout le passé du lot |
| Ida et Nadia sont prévenues. Lin et Paul ne le sont pas | annoncer à toute l'ACP ; oublier la personne remplacée |
| Une écriture échoue au milieu : ni titulaire, ni montant, ni annonce n'a changé | une transaction par effet |

### La commande du serveur (FR-050 : SEC-007, SEC-014, SEC-015, SEC-018, SEC-027)

Règles : S3, S5, A5, FR-050.

- **Qui.** La personne qui exploite le serveur. L'accès à la machine est la seule preuve : la commande ne demande pas
  d'autre mot de passe, qui serait gardé au même endroit.
- **Motif.** Obligatoire pour une relance, un ajout, l'adresse d'une administratrice, un retrait, une fermeture, une pièce
  retirée et un nom corrigé. Vide, ou fait d'espaces : refusé. Il dit qui a vérifié l'identité et comment, par la fonction
  (« l'administratrice, en personne »), sans nommer personne. Il reste dans la trace, et nulle part ailleurs.
- **Première administratrice.** Pas de motif à la création : le geste dit déjà pourquoi. Une seule, et c'est la base qui le
  tient. La relancer garde la même fiche, annule l'ancien lien, et se refuse dès qu'un compte d'administratrice est ouvert.
  Une exception : la fiche visée est celle d'une administratrice ajoutée qui n'a pas encore ouvert son compte. Un courriel
  déjà sur la fiche d'une autre personne est refusé, à la création comme à la relance.
- **Autre administratrice.** Une autre commande en ajoute, avec motif et trace, même quand il n'en reste aucune. Elle
  n'est refusée que si aucune n'a jamais été créée. Une fiche existante est visée, jamais doublée. Les administratrices en
  place reçoivent un courriel ; s'il n'en reste pas, personne n'est à prévenir.
- **Administratrice qui part.** La fermeture de son accès met fin à sa qualité d'administratrice. La commande avertit si c'est
  la dernière, et ferme. Pour l'unique, la création relancée la lui rend, sur la même fiche. Ses autres titres ne changent pas.
- **Unique administratrice.** L'exploitant vérifie lui-même et l'écrit dans le motif. L'annonce ne dit pas qu'elle est la
  seule.
- **Trace.** Le compte de l'application peut ajouter une ligne à `gestes_du_serveur`, jamais en modifier ni en supprimer. Le
  geste se lit aussi dans les annonces des ACP, dans le courriel à la personne, et dans le journal que Sluis garde hors de la
  machine.

**Destinataires de `second_facteur_retire`** : tous les copropriétaires de chaque ACP où la personne a un titre qui exige
le second facteur ; de toutes les ACP inscrites, si elle est administratrice ; d'aucune ACP, si aucun titre ne l'exige. Omar
est à prévenir sur papier, comme pour toute annonce (S4). La personne reçoit un courriel à part, dans tous les cas. Un titre où elle
représente une société compte comme un titre à son nom (S5, T8), ici, pour `acces_ferme` et pour `nom_corrige`. Groupe C (modèle, § 13,
question 50).
Pour ces trois annonces, un mandat de syndic échu ne compte jamais : il ne donne plus de pouvoir (M2). Une seule fonction du domaine dit quels
titres sont en cours, pour elles et pour l'effacement. L'effacement regarde en plus les passations non remises au complet (A5).

| Où | Texte |
|---|---|
| Annonce dans KoproGo | « Le second facteur de Bruno Exemple a été retiré le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Bruno Exemple ne peut plus agir pour l'ACP avant d'en avoir préparé un nouveau. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| La même, pour une administratrice | « Le second facteur de Sofia Exemple, administratrice de KoproGo, a été retiré le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Sofia Exemple ne peut plus agir avant d'en avoir préparé un nouveau. » |
| Courriel aux copropriétaires, sans nom | « Le second facteur d'une personne qui agit pour Les Tilleuls a été retiré. Lisez l'annonce dans KoproGo. » Dans un courriel groupé, cette ligne vient en premier, comme un geste sensible |
| Courriel à la personne | « Votre second facteur a été retiré le 12 avril 2027 à 10 h 15. Vos sessions sont fermées. Connectez-vous et préparez-en un nouveau tout de suite. Si vous n'avez rien demandé, changez votre mot de passe et prévenez l'administratrice ou la personne qui tient le serveur. » |

**Courriel aux administratrices en place**, quand une autre est ajoutée, sans nom : « Une administratrice a été ajoutée à KoproGo
le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Si cela vous surprend, demandez-lui, autrement que par
KoproGo. » Rien ne part à un courriel à confirmer.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Aucune route ne crée une administratrice, ni ne retire le second facteur d'une autre personne | ajouter une route de retrait |
| Deux créations en même temps : une réussit, l'autre est refusée et ne laisse aucune fiche | lire « aucune administratrice », puis écrire, sans contrainte en base |
| Deux retraits en même temps : un retrait, une trace, une annonce par ACP | annoncer avant de relire l'état |
| Retrait ou relance sans motif : refusé, rien n'a changé | rendre le motif facultatif |
| Relance : la même fiche, l'ancien lien refusé, une ligne de trace. Compte d'administratrice ouvert : refusée, sauf pour une administratrice ajoutée qui n'a pas ouvert le sien | créer une seconde fiche ; ne pas regarder si un compte est ouvert |
| Une seconde administratrice est ajoutée : motif, trace, et courriel à celles en place. Sans motif : refusé | oublier le courriel ; rendre le motif facultatif |
| Il en existe une : créer la première est refusé, même en même temps qu'un ajout | laisser la création passer si aucun compte n'est ouvert, sur une autre fiche |
| Nadia, copropriétaire, devient administratrice : une seule fiche, ses titres inchangés. Elle n'inscrit ni ne confirme aucun titre pour elle, représentante d'une société comprise (S3, T8) | créer une seconde fiche |
| Le courriel donné est celui d'une autre fiche : refusé, rien n'est créé | créer la fiche avant de vérifier |
| L'accès d'une administratrice sur deux est fermé : elle rouvre un compte, et n'est plus administratrice. Aucun avertissement | garder la qualité avec la fiche |
| L'accès de la dernière est fermé : la commande avertit, et ferme. La création relancée la lui rend, sur la même fiche | refuser la fermeture ; créer une seconde fiche |
| Il n'en reste aucune : une autre personne s'ajoute, avec motif et trace, sans courriel de prévenance. Sans motif : refusé | refuser l'ajout parce qu'il n'en reste aucune |
| Aucune n'a jamais été créée : l'ajout est refusé, rien n'a changé | laisser l'ajout créer la première |
| Après le retrait, la session ouverte de Bruno et ses codes de secours sont refusés | retirer le secret et oublier les sessions, puis oublier les codes |
| Avec son seul mot de passe, Bruno ne convoque pas et n'appelle pas de fonds | traiter « pas de second facteur » comme « second facteur passé » |
| Un motif contenant un mot témoin : ce mot est dans la trace, jamais dans l'annonce, le courriel, le journal ni l'écran | recopier le motif dans l'annonce, puis dans le journal |
| L'écriture d'une annonce échoue dans la deuxième ACP : ni retrait, ni trace, ni première annonce | écrire les annonces après la transaction |
| Le compte de l'application ne peut ni modifier ni supprimer une ligne de `gestes_du_serveur` | lui donner ce droit |
| L'écran de la commande ne montre ni lien, ni courriel, ni secret | afficher le lien d'activation |

**Fermer un accès** (SEC-005, SEC-007, SEC-009, SEC-018, SEC-020, SEC-027). L'identité est vérifiée d'abord, comme pour un
second facteur.

- **Destinataires de `acces_ferme`** : dans les ACP, les mêmes que pour `second_facteur_retire`. Si aucun titre n'exige le
  second facteur, la personne seule. Elle est prévenue sur papier dans tous les cas ; qui poste cet avis est dans
  la [matrice](matrice-des-roles.md#qui-poste-une-annonce). Les ACP voient seulement l'annonce. Rien ne part à l'ancien courriel.
- **Adresse vérifiée** : la commande la reçoit avec le motif, l'inscrit dans la fiche et efface le téléphone. Sans elle, elle refuse.
- **Liens de vente** : ceux qui ont été créés sous cet accès sont retirés, dans chaque ACP. Le syndic en remet un autre.
- **Liste à relire** : les délégations préparées et les changements de compte de l'ACP faits sous cet accès, dans toutes les ACP où la
  personne en a fait, titre clos ou non. L'ACP, l'identifiant de l'acte et son moment ; ni IBAN, ni nom. Rien n'est annulé. Une liste vide
  se dit. Une ACP où aucun de ses titres ne compte n'est pas prévenue
  ([ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#dix-septième-amendement-du-2026-12-26)).
- **Fin de l'accord de convocation** : pas d'entrée de preuve, la trace du serveur suffit. Sans accord, la convocation part en
  recommandé, ce que la loi demande par défaut. Condition : la fin s'ajoute avec sa date, et l'accord déposé ne change pas.

| Où | Texte |
|---|---|
| Annonce dans KoproGo | « L'accès de Bruno Exemple à KoproGo a été fermé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Bruno Exemple ne peut plus agir pour l'ACP dans KoproGo avant d'avoir ouvert un nouvel accès. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| La même, pour une administratrice | « L'accès de Sofia Exemple, administratrice de KoproGo, a été fermé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Sofia Exemple n'est plus administratrice. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| Courriel aux copropriétaires, sans nom | « L'accès d'une personne qui agit pour Les Tilleuls a été fermé. Lisez l'annonce dans KoproGo. » Dans un courriel groupé, cette ligne vient en premier, avec celle du second facteur |
| Papier à la personne | « Votre accès à KoproGo a été fermé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Vos titres et vos actes restent. Vous recevez tout sur papier. Pour ouvrir un nouvel accès, demandez-le à l'administratrice. Si cela vous surprend, demandez à la personne qui tient le serveur, autrement que par KoproGo. » |

Chaque élément retiré a son test, et son défaut est de l'oublier, lui seul.

| Après la fermeture | Défaut à remettre |
|---|---|
| Une session ouverte est refusée | oublier les sessions |
| Un lien d'activation, de mot de passe oublié ou de confirmation d'adresse est refusé | oublier l'un des trois |
| L'ancien mot de passe est refusé, comme un mot de passe faux | garder le mot de passe |
| L'ancien second facteur ne sert plus, même au compte rouvert | garder le secret |
| Un ancien code de secours ne sert plus, même au compte rouvert | garder les codes |
| La fiche n'a plus de courriel, et son empreinte est libre | garder l'empreinte |
| Le nouveau courriel en attente ne se confirme plus | oublier le courriel en attente |
| Dans chaque ACP, la convocation suivante part en recommandé, même une fois le compte rouvert, tant qu'un accord neuf n'est pas déposé | garder l'accord, ou ne le finir que dans la première ACP |
| Un lien de vente créé sous cet accès est refusé, dans chaque ACP. Celui d'une autre personne sert encore | oublier la seconde ACP ; retirer tous les liens de l'ACP |
| L'adresse vérifiée est dans la fiche, le téléphone n'y est plus, l'avis porte cette adresse | garder le téléphone ; adresser l'avis à l'ancienne |
| La liste cite la délégation et le changement de compte de Bruno, et aucun geste d'une autre personne. Les deux restent en vigueur | lister ceux de toute l'ACP ; les annuler |
| Compte changé dans une ACP, délégation préparée dans une autre, les deux titres clos, puis accès fermé : les deux actes sont listés, sans annonce dans ces ACP | ne parcourir que les ACP où un titre compte, ou celles d'un lien ou d'un accord |
| Les deux mêmes actes, faits par une autre personne, puis par Bruno avant l'ouverture de cet accès, un test chacun : absents de la liste | lister ceux de toute l'ACP ; oublier le moment où l'accès s'est ouvert |
| La liste ne contient ni IBAN, ni nom. Vide, elle le dit | recopier l'acte ; ne rien afficher |
| Les titres et les actes validés sont inchangés, et la chaîne se vérifie | clore les titres avec l'accès |
| Sans motif, sans adresse, ou si le compte n'est pas ouvert : refusé, rien n'a changé | rendre l'un des deux facultatif ; accepter un compte jamais ouvert |
| L'écriture échoue dans la deuxième ACP : rien n'est retiré, ni tracé, ni annoncé | une transaction par ACP |
| Deux fermetures en même temps : une seule trace, une annonce par ACP | annoncer avant de relire l'état |

**Retirer le contenu d'une pièce** (SEC-001, SEC-007, SEC-008, SEC-015, SEC-024, SEC-027). La demande est vérifiée d'abord, hors du
produit. Où la pièce se retrouve ensuite est dans l'[architecture](architecture.md#retirer-le-contenu-dune-pièce).

- **Destinataires de `piece_retiree`** : tous les copropriétaires de l'ACP de cette pièce. Qui pouvait la lire voit sa nature et le
  jour de son dépôt. Les autres lisent « une pièce privée ». Le nom du fichier n'est jamais redonné. **Exception** : pour une pièce **faite pour
  un litige**, la partie adverse n'est pas prévenue, car rien ne doit lui dire qu'une pièce existe (C15). Une pièce déjà commune, citée ensuite par un litige, suit
  la règle ordinaire : tous sont prévenus, et l'annonce ne dit rien du litige.

| Où | Texte |
|---|---|
| Annonce, pour qui pouvait la lire | « Le contenu d'une pièce (facture, déposée le 12 mars 2027) a été effacé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. L'acte qui la cite reste valable. Si cela vous surprend, demandez au syndic, autrement que par KoproGo. » |
| Annonce, pour les autres | « Le contenu d'une pièce privée a été effacé le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. L'acte qui la cite reste valable. » |
| Courriel, sans nom | « Le contenu d'une pièce des Tilleuls a été effacé. Lisez l'annonce dans KoproGo. » |

| Ce que le test montre | Défaut à remettre |
|---|---|
| La pièce répond 404 à chaque titre, au dépannage, au lien du notaire et au dossier de passation | ne fermer que la route de lecture |
| Un acte signé la cite : la chaîne se vérifie, et l'acte rend la même empreinte qu'avant | mettre le nom du fichier ou l'état de la pièce dans ce qui est signé |
| Son empreinte et ses dates se lisent encore. Son nom de fichier n'est plus nulle part | garder le nom en clair dans la ligne |
| Clé détruite, fichier effacé, clé dans la liste des clés détruites. Un arrêt entre les trois : la pièce ne s'ouvre déjà plus, et la commande relancée finit, sans seconde annonce | dire « fait » avant la dernière étape ; annoncer à chaque relance |
| Sauvegarde d'avant le retrait, restaurée avec ses clés : la pièce ne s'ouvre pour personne à la réouverture | rejouer les clés des personnes seules |
| Le même fichier est déposé deux fois : la commande donne l'identifiant de l'autre pièce, et n'y touche pas | retirer les deux ; ne rien dire |
| Une pièce privée ordinaire est retirée : qui ne pouvait pas la lire n'en apprend pas la nature | dire la nature à tous |
| Une pièce faite pour un litige est retirée : la partie adverse ne reçoit ni annonce, ni courriel. Le litige, la liste et ses annonces sont les mêmes que si la pièce n'avait jamais existé | lui dire « une pièce privée » ; montrer « pièce retirée » sur le litige |
| Une pièce commune citée par un litige est retirée : la partie adverse est prévenue comme tous, avec les mêmes mots, sans le litige | étendre l'exception à toute pièce citée ; nommer le litige |
| Sans motif, pièce inconnue ou déjà retirée : refusé, ni trace, ni annonce | annoncer avant de relire l'état |
| Aucune route ne retire une pièce | ajouter une route |

**Corriger un nom** (SEC-007, SEC-009, SEC-015, SEC-027). L'orthographe seulement, sur pièce et avec un motif. L'identité est vérifiée
d'abord, comme pour un second facteur.

- **Destinataires de `nom_corrige`** : la personne, dans tous les cas, et tous les copropriétaires de chaque ACP où elle a un titre,
  ou représente une société. Un mandat de syndic échu ne compte pas. L'ancien nom n'est jamais redonné.

| Où | Texte |
|---|---|
| Annonce dans KoproGo | « Le nom d'Omar Exemple a été corrigé sur sa fiche le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Ses titres et ses lots ne changent pas. Les actes déjà validés gardent le nom d'alors. Si cela vous surprend, demandez-lui, autrement que par KoproGo. » |
| Courriel aux copropriétaires, sans nom | « Le nom d'une personne a été corrigé dans Les Tilleuls. Lisez l'annonce dans KoproGo. » |
| À la personne, par courriel ou sur papier | « Votre nom a été corrigé sur votre fiche le 12 avril 2027 à 10 h 15, par la personne qui tient le serveur. Si vous n'avez rien demandé, prévenez-la tout de suite. » |

| Ce que le test montre | Défaut à remettre |
|---|---|
| Titres, lots, soldes, courriel et accès sont inchangés | refaire la fiche au lieu d'y corriger le nom |
| Un PV et un acte validés gardent le nom d'alors, la chaîne se vérifie. Le document suivant porte le bon | recalculer un document déjà produit |
| Omar a un titre dans deux ACP : chacune a son annonce. Il n'en a aucun : lui seul est prévenu | oublier la seconde ACP |
| Ni l'ancien nom, ni le nouveau ne sont dans la trace ou le journal. Le motif est dans la trace seule. L'annonce ne redonne pas l'ancien nom | écrire « de … à … » dans l'annonce ; recopier le nom dans la trace |
| Sans motif, nom vide ou personne inconnue : refusé, rien n'est annoncé | accepter un nom fait d'espaces |
| Sans pièce, pièce inconnue ou pièce effacée : refusé, rien n'est annoncé | rendre la pièce facultative ; ne pas regarder si elle est effacée |
| La trace cite la pièce par son identifiant, sans son nom de fichier | recopier le nom du fichier |
| Aucune route ne corrige un nom, pas même pour Sofia ou pour la personne | l'ajouter à `PUT /moi/coordonnees` |

### Ce que les écrans montrent, et à qui (SEC-001, SEC-003, SEC-011, SEC-014, SEC-018, SEC-020)

Décidé par délégation du PO, puis accepté par le PO comme base de travail le 2026-12-26. Trois lectures y sont entrées : l'adresse d'un
recommandé, la liste sans syndic suivant, la commune. Le PO les a [gardées](matrice-des-roles.md#lectures-gardées-par-le-po). Les
deux premières sont en groupe C (modèle, § 13, questions 46 et 45). Le PO a aussi gardé le remboursement d'un avoir (C19).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sans syndic, Paul a convoqué au nom du conseil : il lit l'adresse d'Omar, à prévenir par recommandé. Aucune adresse dans l'aperçu, ni pour qui reçoit un courriel, ni pour un autre membre du conseil | rendre l'adresse à tout le conseil ; la rendre pour chaque canal |
| L'assemblée est tenue, ou Claire est en fonction : plus aucune adresse | ne pas relire l'état à chaque lecture |
| La séance ne s'ouvre pas. Paul lit encore l'adresse à 23 h 59 le jour prévu, heure de Bruxelles. À minuit, plus aucune adresse | ne fermer que si l'assemblée est tenue ; compter en heure universelle |
| La séance ne s'ouvre pas. Paul lit les noms et la liste à poster le trentième jour après le jour prévu. Le trente et unième, plus rien, ni l'un ni l'autre | n'attendre que le PV transmis ; oublier la liste à poster |
| La séance s'est ouverte : les noms se lisent jusqu'au PV transmis, même après le trentième jour | fermer au trentième jour dans tous les cas |
| Omar voit dans ses données qui a lu son adresse, et quand. La trace ne contient pas l'adresse | tracer après avoir rendu la réponse ; recopier l'adresse |
| Bruno et Paul lisent `a_poster` : des noms et des lots. Nadia lit la même annonce sans ce champ, absent et non vide. Ni adresse, ni courriel, ni raison pour personne | rendre une liste vide ; dire pourquoi le papier est nécessaire |
| Sans syndic suivant, qui présidait lit noms, lots et parts, sans coordonnées. Claire en fonction : plus rien | rendre la fiche entière ; garder la lecture après le nouveau titre |
| Deux personnes du même nom : Sofia lit la commune de chacune. Une seule : la commune est absente. Aucun autre titre ne la reçoit | rendre la commune à chaque recherche |
| Preuve rompue : tous ceux qui lisent la preuve reçoivent la même réponse, le rang et la date de la première entrée touchée. Ni type, ni nom, ni auteur, même pour qui peut ouvrir l'acte | ajouter le nom quand le titre l'ouvre ; dire le type |
| Avoir rendu sur un autre compte : ni sans demande écrite, ni sans confirmation datée. Aucun IBAN dans l'annonce, ni dans la réponse | rendre la date facultative |
| Avoir rendu sur le compte d'où l'argent est venu, sur un autre, ou en espèces : la personne est prévenue les trois fois. Remboursement refusé : aucune annonce | n'annoncer que l'autre compte ; annoncer hors de la transaction |
| Pièce de nature « remboursement », dans les trois cas : Paul, du conseil, Lin, Karim, une personne déléguée sans le pouvoir de payer et un dépannage ne l'ouvrent pas. La liste filtrée est vide pour eux. Là où le remboursement se lit, ils lisent « Cette pièce est privée. Votre titre ne l'ouvre pas. » | ne fermer que l'autre compte ; fermer la lecture et pas la liste |
| Lien direct vers cette pièce, pour tout titre qui ne l'ouvre pas, conseil et comptable externe compris : 404, la réponse d'une pièce inconnue, mot pour mot | répondre qu'elle est réservée |
| Trois charges à pièce privée, dont une seule faite pour un litige, puis un remboursement : chaque lecteur sans titre pour l'ouvrir lit quatre fois ce même texte, sans la raison. La trace qu'il lit est la même | un texte par raison ; ne marquer que la charge du procès |
| Claire, syndic suivante, ouvre la pièce, Bruno sorti ne l'ouvre plus. La personne remboursée ouvre la sienne, après le remboursement, jamais celle d'une autre | lier la lecture à qui a déposé ; ouvrir à tout copropriétaire remboursé |
| Un remboursement ou une demande écrite qui cite une facture : refusé, rien ne part. Une charge, un point ou un dossier de vente qui cite une pièce de remboursement : refus d'une pièce inconnue | ne contrôler que « piece », pas « demande_ecrite » ; ne contrôler que dans un sens |
| Pièce de remboursement déposée comme commune, ou avec des lecteurs choisis : refusée. L'export et le dossier du notaire n'en contiennent aucune | garder la visibilité envoyée |
| Un copropriétaire qui lit un mouvement d'un autre lot ne reçoit ni `piece`, ni `piece_reservee`, ni `autre_compte` d'un remboursement | ne retirer que le lot |
| Un complément au dossier de vente ne change pas ce qu'un lien déjà créé montre. Il garde qui l'a fait et quand | relire le dossier à l'ouverture du lien |
| Remboursement au nom d'une personne jamais inscrite sur ce lot, puis d'une personne inconnue : le même refus | dire que la personne n'existe pas |
| Activation avec un lien usé et un mot de passe trop court : le refus parle du lien seul | juger le mot de passe d'abord |
| Avant le PV transmis, `vote`, avec `exclus` et `plafonnes`, se lit comme les présences | rendre le résultat à tout copropriétaire |
| Un effacement réussi ferme toutes les sessions, liens et codes, celle qui a servi comprise. Refusé, il ne ferme rien. Rejoué, il ferme encore | ne fermer que la session en cours ; fermer avant de savoir si l'effacement passe |
| Un titre ou une désignation de mandataire d'un lot, en cours ou à venir, retient l'effacement, et un dossier pas encore remis au complet aussi, pour tout syndic sortant, représentant parti compris : 422 `regle_non_respectee`, et la raison dit lequel, dans cet ordre, « titre_en_cours », « mandataire_de_lot » ou « dossier_a_remettre ». Ni l'ACP, ni ce qui manque au dossier. La fiche et les sessions restent | ne chercher que les titres ; ne chercher que ce qui a commencé ; donner la même raison aux trois ; nommer l'ACP |
| Le lot est dans une ACP où la personne n'a aucun titre : l'effacement est refusé aussi | ne chercher que dans les ACP où elle a un titre ; tenir zéro ligne pour « rien trouvé » |
| Claire représente une société dans un titre en cours, ou à venir : refusé, « titre_en_cours ». Ce titre clos, et le nouveau nommant une autre personne : le sien passe, celui de l'autre est refusé | ne chercher que les titres à son nom ; compter un titre clos |
| Un autre mandataire est désigné : l'effacement passe au jour où sa désignation prend effet, et reste refusé la veille, « mandataire_de_lot ». Désignation finie : il passe | libérer dès l'inscription du nouveau mandataire ; ignorer la fin d'une désignation |
| Correction confirmée : le jour de la première inscription vient du constat. Un autre jour envoyé est refusé. Le motif reste au syndic | prendre le jour envoyé |
| Sofia, titulaire d'un lot à inscrire, est refusée, pour une première inscription, une vente et une correction | ne le contrôler qu'à la première inscription |
| Cosignataires d'une requête : une personne inconnue et une personne d'une autre ACP reçoivent le même refus | dire laquelle des deux raisons |
| Sur chaque litige, la phrase sur la correspondance avec l'avocat est la même, pour tous ses lecteurs. Le reste, fin et jugement compris : [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029), et [pour les charges](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) | n'écrire la phrase que s'il y a une pièce ; rendre un compte de pièces cachées |
| Nadia lit le total dû par les lots, avoirs déduits, et son propre solde. Aucun autre solde, aucun nombre de lots | rendre le détail à côté du total |

### Après une restauration (SEC-005, SEC-007, SEC-014, SEC-015, SEC-024)

Le journal des gestes est gardé hors de la machine ([ADR 0071](../adr/0071-livraison-a-sluis.md#sixième-amendement-du-2026-12-25)).
Il porte le geste, les identifiants et le moment, jamais le contenu. Ce qu'il rejoue est dans
l'[architecture](architecture.md#après-une-restauration).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Une sauvegarde d'avant un effacement et d'avant une fermeture : les deux sont rejoués avant la réouverture. L'ancien mot de passe, les sessions et les liens d'avant sont refusés | rejouer les effacements seuls |
| La sauvegarde montre encore une désignation remplacée depuis : l'effacement qui a suivi est refait quand même | juger de nouveau l'effacement au rejeu |
| Journal absent, illisible, ou avec un rang manquant : la commande échoue, le dit, et le serveur ne répond pas « prêt » | tenir un journal absent pour un journal vide |
| Un titre ou une délégation a pris fin depuis la sauvegarde : fini de nouveau avant la réouverture | rejouer les accès fermés seuls |
| Mot de passe, second facteur ou codes changés, ou un code utilisé, depuis la sauvegarde : l'ancien ne sert plus. Un test par élément | oublier l'un des quatre |
| Courriel changé depuis la sauvegarde : la fiche n'en a plus, son compte n'est plus ouvert, et rien ne part à l'ancien | garder l'ancien courriel |
| Second facteur retiré par la commande depuis la sauvegarde : retiré de nouveau par le rejeu | l'attendre de l'exploitant |
| Journal rejoué deux fois : même état, aucune annonce de plus | annoncer à chaque rejeu |
| La commande liste les fiches modifiées depuis la sauvegarde : identifiants, geste, moment. Aucune : elle le dit | lister sans regarder le moment de la sauvegarde |
| La même liste porte une administratrice ajoutée, son adresse corrigée, une pièce retirée et un nom corrigé depuis la sauvegarde. L'exploitant les refait avant la réouverture ; d'ici là, le serveur ne répond pas « prêt » | ne lister que les fiches ; oublier l'un des quatre gestes ; retirer la marque dès la fin du rejeu |
| Seule une fiche modifiée est dans la liste : le serveur répond « prêt », et Sofia refait le geste ensuite | attendre aussi les gestes sur les fiches |
| Journal sans la ligne d'un effacement, clé de la personne dans la liste des clés détruites : la fiche est effacée, marque comprise. Courriel, sessions et liens refusés. Rejoué deux fois : même état | ne rendre que la fiche illisible |
| Clé d'une pièce, puis clé d'une fiche que la sauvegarde ne connaît pas : aucune fiche ne change, le rejeu passe | tenir toute clé pour celle d'une personne ; échouer sur une fiche inconnue |
| Administratrice ajoutée, adresse, nom et courriel corrigés, puis effacement de la même personne, tout après la sauvegarde : ces gestes sont signalés à part, et le service rouvre sans eux | les proposer à refaire ; retenir la marque ; faire la liste avant le rejeu |
| Tant que la marque est là, une administratrice ne s'ajoute que pour une ligne à refaire. Pour une personne effacée, avec ou sans sa ligne : refusé, aucune fiche ne naît | ne pas chercher la ligne ; créer une fiche neuve |
| Administratrice ajoutée et jamais effacée : à refaire, puis le service rouvre | tout signaler à part |
| Un nom, un courriel, une adresse, un nom de fichier et un motif témoins ne sont ni dans le journal, ni dans la liste | écrire la fiche, ou la pièce, dans le journal |
| Sauvegarde d'avant le PV transmis, avec un mot témoin : la ligne « PV transmis » se rejoue, l'étape du jour passe, puis la marque est retirée. Le mot n'est lu par personne à la réouverture | retirer la marque avant l'étape ; ne rejouer que les clés détruites |
| PV jamais transmis, sauvegarde de moins de quatre mois après l'assemblée, restaurée plus tard : aucune ligne au journal, et l'étape du jour efface le texte d'après la date de l'assemblée, avant la réouverture | n'effacer que d'après le journal |
| Ce journal rejoué deux fois, puis une ligne d'une assemblée sans observation : même état, aucune erreur | échouer sur une ligne déjà passée |
| Votes notés effacés depuis la sauvegarde : effacés de nouveau avant que le serveur se dise « prêt ». Rejoué deux fois : même état | ne rejouer que les observations ; rouvrir avant l'étape du jour |
| PV transmis depuis la sauvegarde, et à transmettre de nouveau : le terme suit la date du journal | compter depuis le nouveau dépôt |
| Votes retenus par un litige que la sauvegarde ne connaît pas : gardés deux mois après la réouverture, l'assemblée est dans la liste de l'exploitant, et personne ne les lit de plus. Le litige inscrit de nouveau dans ce délai compte à la date de la ligne | les effacer à la première étape ; les montrer à l'exploitant |
| Plusieurs lignes « votes notés retenus » et « votes notés plus retenus » pour une assemblée : la dernière vaut, même si la sauvegarde montre autre chose. « Retenus » : gardés deux mois. « Plus retenus » : le mois part de cette ligne, et une fin ou un remplacement refait garde sa date | s'arrêter à la première ligne ; croire la sauvegarde ; compter depuis le geste refait |
| Fin ou jugement corrigé, fin annulée, jugement déposé après une fin sans jugement, recours dont le litige cité est remplacé, qui ne vise plus l'assemblée ou la vise pour la première fois, un test chacun, sauvegarde d'avant ses lignes : le même dernier jour qu'avant la panne, ou « retenus » de nouveau | écrire une ligne pour une fin corrigée ; en oublier une dans un autre cas |
| Nouvelle fin après une fin annulée, puis jugement corrigé qui citait le mauvais litige, sauvegarde d'avant leurs lignes : pour la nouvelle fin et pour le bon litige, le même dernier jour ; pour le litige cité à tort, « retenus », gardés deux mois | oublier la ligne « retenus » du litige cité à tort ; oublier « plus retenus » |
| Les deux litiges visent la même assemblée : une ligne au plus par geste et par assemblée. Le bon était en cours : aucune ligne, la dernière reste « retenus ». Il était déjà fini : une ligne « retenus » | écrire une ligne par litige, « plus retenus » en dernier |
| Une ligne de trace se lit à cinq ans et n'existe plus le lendemain. Le compte de l'application ne peut pas la supprimer, même passé ce délai | donner la suppression au compte de l'application ; supprimer sans regarder l'âge |

**Limite, pour les votes notés.** Un jugement déposé après une fin sans jugement, perdu avec la machine puis refait, compte à sa nouvelle inscription. Le mois peut être plus
long, jamais plus court ([ADR 0071](../adr/0071-livraison-a-sluis.md#treizième-amendement-du-2026-12-28)).

### Taille, débit et quota (SEC-017)

Tout ce qui s'envoie est borné. Les chiffres sont des hypothèses, à revoir à la première mesure.

| Limite | Chiffre | Au-delà | Se prouve dans |
|---|---|---|---|
| Une réponse composée par le serveur | 1 000 000 octets, avant compression, fichiers des pièces exclus | gate `mesure` rouge. La liste passe alors en pages dans le contrat : on ne relève pas le chiffre pour verdir | 3.5, puis 4.12, 5.11 et 6.7 |
| Usage d'un lien d'activation, et ouverture d'un lien de vente | 30 par quinze minutes pour une même origine, chaque route à part ; non mesuré | refus 429 `trop_d_essais`, le même pour un lien valable ou inconnu, sans effet sur les autres origines | 1.12 et 6.5 |
| Demandes d'une personne connectée | 300 par minute | refus 429, sans effet sur les autres personnes | 1.8 |
| Demandes vers une même ACP | 1 200 par minute, toutes personnes ensemble | refus 429, sans effet sur les autres ACP | 1.8 |
| Réserve de ce débit | dès 960 dans la minute, seules passent les personnes qui en ont fait moins de 60 vers cette ACP | refus 429 aux autres | 1.8 |
| Demandes de mot de passe oublié | 5 par quinze minutes pour un même courriel, inscrit ou non ; 30 pour une même origine ; non mesuré | refus 429, la même réponse, rien n'est gardé | 1.4 |
| Pièces d'une ACP | 5 000 000 000 octets, soit 250 fichiers de la plus grande taille | dépôt refusé, rien n'est gardé, les pièces déjà là se lisent toujours | 3.1 |
| Part d'une personne dans ces pièces | 500 000 000 octets par ACP, sauf pour le syndic en fonction et pour qui tient une séance | dépôt refusé, `quota_atteint` | 3.14 |
| Réserve de ce quota | les 1 000 000 000 derniers octets servent au syndic en fonction et à qui tient une séance | dépôt refusé aux autres, `quota_atteint` | 3.14 |
| Une demande envoyée trop lentement | 5 secondes pour les en-têtes, 30 pour un corps, 300 pour une pièce ; non mesuré ([architecture, § 4](architecture.md#4-infrastructure-du-serveur)) | coupée, 408, et les autres demandes sont servies | 0.2, sur chaque route ; 0.7, sur le serveur réel |

**Où `mesure` se construit** : dans la story 3.5, qui clôt l'incrément 1. Ses mesures y sont un critère. La base est celle du [PRD, § 7](prd.md#7-exigences-non-fonctionnelles) : 100 ACP de 19 lots,
cinq ans d'histoire. À 3.5, elle ne contient que ce qui existe. Les votes s'ajoutent en 4.12, les comptes en 5.11, la vente
en 6.7. Le gate lit chaque lecture du contrat avec chaque titre et garde la plus grande réponse.

Défauts à remettre : rendre tous les exercices quand un seul est demandé ; compter les demandes par adresse du client et
non par personne ; deux dépôts en même temps dépassent ensemble le quota.

**Parts et réserves.** Décidées par délégation du PO. Elles gardent les gestes utiles possibles quand une limite est proche.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Lien d'activation, puis lien de vente : la demande de trop d'une origine reçoit 429, une autre origine est servie. Elle se compte avant de chercher le lien | ne compter que les liens connus ; compter pour toutes les origines ensemble |
| ACP à 960 demandes dans la minute : qui en a fait 60 est refusé, qui n'en a fait aucune est servi, jusqu'à 1 200 | servir dans l'ordre d'arrivée |
| Une personne à sa part juste : acceptée ; un octet de plus : refusée, et une autre dépose encore | ne compter que le total de l'ACP |
| La part se compte par personne, sous tous ses titres dans l'ACP | la compter par titre |
| ACP à 4 000 000 000 octets : le syndic, puis qui tient la séance, déposent encore ; les autres non | ouvrir la réserve à tous |
| Deux dépôts ensemble d'une même personne, au bord de sa part : un seul passe | lire la part avant d'écrire |

Le total, la part et la réserve se jugent dans la même transaction, par la base. Un refus dit « quota atteint », jamais qui a déposé quoi.

### Séance sans syndic (SEC-003, SEC-018)

Règles : M7, M21. La décision est au [§ 7, question D](#7-quatre-questions-tranchées).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Paul, sans second facteur, convoque, note les votes et dépose le PV qui nomme Claire. Claire n'a aucun droit tant que Sofia n'a pas confirmé, avec un code récent | ouvrir le titre dès le dépôt du PV |
| Le PV transmis, Paul ne note plus rien, même avec sa session encore ouverte | garder son droit jusqu'à la fin de la session |

### Un avertissement lu, et sa trace (SEC-009, SEC-010, SEC-029)

Règles : modèle § 1 et [« Les avertissements »](../domaine/modele-de-domaine.md#les-avertissements), déroulé dans
l'[architecture, § 5](architecture.md#5-écran). Vingt-deux actes, vingt-six routes, un seul avertissement par acte. Il touche FR-004, FR-008,
FR-012 à FR-014, FR-016, FR-020 à FR-025, FR-027, FR-030 à FR-036, FR-042 et FR-043.

**Une protection refuse, un avertissement informe.** Ce qui protège tient à l'un des cinq cas du modèle : sans titre, acte validé, données personnelles, saisie
impossible, protection des comptes, de l'argent et du service. Aucune de ces protections n'est devenue un avertissement.

**L'ordre** : session, origine, titre, code récent, forme, règles, état dépassé, puis l'avertissement. Le premier envoi rend 409 `avertissement_a_lire`, avec
une empreinte, et n'écrit rien. Le second la renvoie dans `avertissement_lu`. Le serveur recalcule tout sous le verrou de l'ACP, puis compare. **L'empreinte
prouve une lecture. Ce n'est ni un droit, ni un secret.**

| Ce que le test montre | Défaut à remettre |
|---|---|
| Premier envoi : 409, chaque situation est dite, rien n'est inscrit, et la même clé d'idempotence sert encore | inscrire puis avertir ; user la clé |
| Acte qu'une règle refuse, et qui a aussi un fait à lire : le refus seul, avec ou sans `avertissement_lu` | laisser l'empreinte passer un refus ; avertir avant de juger |
| Personne sans titre, ou titre clos entre les deux envois, empreinte juste : le refus ordinaire, sans aucune situation | avertir avant de vérifier le titre ; ne le vérifier qu'au premier envoi |
| Code de plus de quinze minutes au second envoi d'un geste sensible : 403 `code_recent_requis` | tenir le premier envoi pour une preuve |
| Un montant, un jour ou une situation change entre les deux : 409 de nouveau, rien d'inscrit | ne vérifier que la présence du champ ; ne comparer que les situations |
| Empreinte reçue par une autre personne, sous un autre titre, pour un autre objet, une autre route ou une autre ACP, un test chacun : 409 | en oublier un dans l'empreinte |
| La demande change entre les deux envois : l'avertissement est rendu pour la demande nouvelle | comparer sans la demande |
| Deux seconds envois ensemble. Même clé : une seule écriture, le même résultat. Clés différentes : le second est jugé sur l'état neuf | calculer hors du verrou |
| Acte inscrit, puis même clé avec une autre demande : « cle_deja_servie » | rendre la première réponse sans comparer |
| Acte passé : la trace dit le cas, ce qui a été montré et l'heure du serveur, dans la même transaction. L'écriture de la trace échoue : pas d'acte | tracer après l'acte ; croire l'heure de l'écran |
| Objet qui existe déjà : un fait déjà lu par la même personne ne revient pas, et la trace le garde quand même | ne tracer que ce qui vient d'être montré |
| Route qui crée : l'avertissement est rendu à chaque nouvelle demande, même si la personne a déjà lu ce fait ailleurs ([ADR 0068](../adr/0068-contrat-d-api-materialise.md), vingtième amendement ; [architecture, § 5](architecture.md#5-écran)) | le taire parce qu'il a déjà été lu |
| Le compte de l'application modifie, puis supprime la trace : refusé par la base | la garder dans une table ordinaire |
| La trace se lit avec l'acte, par qui le lit déjà. Aucune réponse ne donne la personne qui a lu ; la base la garde | la rendre dans une route à part ; oublier de la garder |
| Deux exceptions, et elles seules : ce qui se lit [en tenant la séance](#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029), et ce que la [partie adverse](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) ne lit pas. Le reste de la trace se lit comme avant | fermer toute la trace de l'acte ; en ajouter une troisième sans règle |
| « Toutes mes données » : chacun y trouve les avertissements qu'il a lus lui-même. Après le PV transmis, un avertissement de séance n'y garde que l'acte, le cas et le moment | y mettre ceux d'un autre ; y garder les situations |

**Ce que le texte peut dire.** Un test par cas et par titre qui peut agir, sur les phrases rendues.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Les phrases sont celles du contrat. Un mot témoin mis dans un motif, un nom ou une coordonnée n'y est jamais | composer la phrase avec un texte saisi |
| Un montant n'est dit que pour une facture seule : ce dont elle dépasse le budget | dire l'avoir ou la réserve avec leur montant |
| Un fait fermé à ce titre se tait, ou se dit sans ce fait. L'empreinte ne couvre que ce qui a été montré | calculer l'empreinte sur ce qui est tu |
| Une assemblée oubliée est dite à l'administratrice par son seul jour | rendre l'assemblée, ou une procuration |
| Facture à avertir et compte jamais payé : le compte est dit dans le même avertissement (SEC-011) | le laisser à part, ou le taire quand le budget est dépassé |

### Ce qui se lit en tenant la séance (SEC-001, SEC-003, SEC-021, SEC-023, SEC-029)

Règles : G11, G21, modèle § 13 règle 7, [architecture, § 4](architecture.md#4-infrastructure-du-serveur). Décidé par délégation du PO. Quatre éléments : les votes notés,
les observations des occupants, le résultat avec les voix sans droit, et la trace des situations listées par `x-tenue-de-seance` du contrat. La
personne qui tient la séance **au moment de la lecture** les lit, jusqu'au PV transmis. Ensuite, personne. Sans PV transmis, la lecture des votes notés finit à
[leur terme](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Bruno, syndic, a convoqué l'assemblée et tient la séance : il lit les quatre éléments. Claire, syndic en fonction à sa suite, la reprend : elle les lit, et Bruno ne les lit plus, même avec sa session ouverte | garder le droit de qui a ouvert la séance |
| Paul a convoqué sans syndic : il tient cette séance, et lui seul, jusqu'au PV transmis (M21). Un syndic entre en fonction après l'envoi de la convocation, avant ou pendant la séance : il ne la reprend pas. S'il l'ouvre ou y note : 403 `titre_insuffisant`, rien d'écrit. Paul ne convoque plus aucune autre assemblée | tirer ce droit du titre de syndic, au lieu de qui a convoqué |
| Le PV nomme à part un vote sans droit : le nom ou le lot, les voix écartées, la règle. Jamais qu'il était « pour » (G11) | composer la phrase avec le choix noté |
| PV transmis : plus personne ne les lit, ni qui a tenu la séance, ni une administratrice en dépannage, un test chacun | ne fermer que les bulletins ; ouvrir au dépannage |
| Les mêmes éléments, cherchés dans chaque sortie : lecture, lecture à une date passée, réponse rejouée, dossier remis, export. Une seule fonction les compose | filtrer dans une route, et oublier l'export |
| Après le PV, lecture à une date d'avant le PV : absents. Le droit se juge au moment où l'on lit, pas à la date demandée | juger le droit à la date demandée |
| Une clé d'avant le PV est rejouée après : même code, même identifiant, sans ces éléments | rendre le premier corps |
| Le tri regarde le cas **et** la situation. « procuration_en_trop » se retire du résultat du vote, et reste lisible avec un autre cas | trier sur la situation seule |
| Avertissement groupé : seules les situations de la liste s'en vont. S'il n'en reste aucune, l'avertissement entier est absent | retirer tout l'avertissement ; le laisser vide |
| Avec ou sans ces éléments en base, un autre lecteur reçoit une réponse de même forme : le champ manque. Ni valeur nulle, ni marque, ni compte, ni phrase | rendre une liste vide ; dire « élément non montré » |
| Aucun des quatre n'est dans une annonce, un courriel, un journal ou un document, PV compris | composer le PV à partir de la lecture de séance |
| Le contrat gagne une situation qui dépend d'un vote sans entrer dans la liste : le test est rouge | recopier la liste dans le code |

### Les observations des occupants (SEC-007, SEC-009, SEC-015, SEC-023, SEC-024)

Règles : G21, FR-021, [ADR 0071](../adr/0071-livraison-a-sluis.md#dixième-amendement-du-2026-12-27),
[architecture, § 9](architecture.md#effacer-les-observations-des-occupants). Décidé par délégation du PO. L'ASBL confirme ces deux moments (question 61).

**Quand il part.** Avec le PV transmis, dans la même transaction. Sans PV transmis, quatre mois au plus après l'assemblée. Un litige n'y change rien.

**Où vit le texte.** Dans une table à part, sans historique, chiffré par la clé de l'ACP, hors du PV et hors de tout contenu haché. Cette clé sert à d'autres
données : l'effacement supprime la ligne, il ne détruit pas la clé. Une sauvegarde garde donc le texte, chiffré, jusqu'à sa propre fin ([§ 4](#4-segmentation-des-flux)).

| Ce que le test montre | Défaut à remettre |
|---|---|
| La lecture suit la règle de la [séance](#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029) : qui la tient, jusqu'au PV transmis | en faire une lecture à part |
| En base, le texte n'est pas lisible sans la clé de l'ACP. Avec celle d'une autre ACP, il ne se déchiffre pas | l'écrire en clair ; une clé commune |
| Un mot témoin mis dans une observation n'est dans aucun journal, erreur, annonce, courriel, export, PV, dossier remis, ni dans « toutes mes données » de qui l'a noté | journaliser le corps reçu ; joindre le texte au PV |
| Assemblée du 12 mars 2027, PV jamais transmis : lu le 12 juillet à 23 h 59, heure de Bruxelles. À minuit, absent, même si l'étape du jour n'est pas passée | ne compter que sur l'étape ; compter en heure universelle |
| PV transmis le 2 avril : le texte se lit avant, et la ligne n'existe plus après, dans la même transaction. La transmission échoue : le texte est toujours là, et le PV n'est pas transmis | l'effacer à l'étape du jour ; ne le cacher qu'à la lecture ; l'effacer dans une transaction à part |
| PV transmis le 15 juillet : le texte est déjà effacé depuis le 13 | attendre le PV |
| Litige en cours contre une décision de cette assemblée : les mêmes jours | retenir le texte |
| PV remplacé ensuite : le texte ne revient pas, même dans une lecture à une date passée | le relire avec l'ancien PV |
| Texte effacé : la ligne n'existe plus. Aucune table d'historique ne le porte, et la lecture à une date passée ne le rend pas | marquer « effacé » sans supprimer ; garder un historique |
| La preuve de chaque acte de l'assemblée se vérifie avant et après l'effacement | hacher le texte avec l'ouverture de la séance |
| Le journal hors de la machine a une ligne « PV transmis » pour chaque assemblée, avec ou sans observation. Elle porte l'assemblée et le moment, rien d'autre | n'écrire que s'il y avait un texte ; dire s'il y en avait un |
| L'étape du jour échoue : rien n'est dit effacé, l'échec se voit, et la suivante reprend tout. La lecture, elle, compare déjà le jour | la dire réussie avant d'effacer |

Le retour après une restauration est [plus haut](#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024).

### La fin des votes notés et de la trace de séance (SEC-001, SEC-007, SEC-009, SEC-015, SEC-023, SEC-024)

Règles : G12, G17, FR-023, FR-024, FR-045, [architecture, § 9](architecture.md#effacer-les-bulletins-et-la-trace-de-séance),
[ADR 0066](../adr/0066-actes-immuables-et-deux-dates.md#troisième-amendement-du-2026-12-28), [ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#quatrième-amendement-du-2026-12-28),
ADR 0071, [onzième](../adr/0071-livraison-a-sluis.md#onzième-amendement-du-2026-12-28), [douzième](../adr/0071-livraison-a-sluis.md#douzième-amendement-du-2026-12-28) et [treizième](../adr/0071-livraison-a-sluis.md#treizième-amendement-du-2026-12-28) amendements,
puis le [quatorzième](../adr/0071-livraison-a-sluis.md#quatorzième-amendement-du-2026-12-28). Pour le jour lu sur un litige, [ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-septième-amendement-du-2026-12-28).
Décidé par délégation du PO. L'ASBL confirme les durées (questions 19 et 61).

**Deux dangers s'opposent.** Effacé trop tôt, un vote manque au juge, et rien ne revient. Gardé trop longtemps, il dit comment chacun a voté. La **trace de séance** le dit
aussi : heures d'arrivée et de départ, valeur d'avant une correction, motif, auteur. Elle suit donc le même terme.

**Le terme.** Cinq mois après l'assemblée ; le jour de la transmission si le PV part plus tard ; douze mois s'il ne part jamais. Un litige inscrit à temps, qui attaque une
décision de l'assemblée, les retient jusqu'à l'inscription de sa fin, plus un mois. **Une seule fonction** rend ce jour. L'effacement, la lecture, la correction, le PV à tirer, l'annonce et
« toutes mes données » l'appellent. Les cas chiffrés sont dans l'architecture.

**Corriger un litige n'efface jamais un vote sur-le-champ.** Seules l'étape du jour et la transmission du PV effacent. Une correction ne fait pas repartir un mois déjà ouvert.
Rien d'effacé ne revient, quel que soit le geste.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Assemblée du 12 mars 2027, PV du 2 avril : gardés le 12 août à 23 h 59, heure de Bruxelles, finis à minuit. Assemblée du 30 septembre : gardés jusqu'au 29 février 2028 compris | compter en jours ; déborder sur le mois d'après ; compter en heure universelle |
| Un jour avant le terme, la fonction d'effacement est appelée avec le compte de l'application : la base refuse, et les lignes restent. Le lendemain, elle efface | n'écrire la règle que dans le serveur |
| Modifier ou supprimer une ligne autrement que par cette fonction, avec le même compte : refusé, avant et après le terme | donner la suppression à ce compte |
| Étape du jour manquée : au terme, plus rien ne se lit, dans aucune sortie. L'étape suivante efface tout ce qui est échu | attendre l'étape pour fermer la lecture ; ne traiter que les termes de la veille |
| PV transmis le 8 octobre : les lignes n'existent plus à la fin de cette transaction. La transmission échoue : elles sont là, et le PV n'est pas transmis | effacer dans une seconde transaction |
| La trace de séance part avec les votes. La trace d'un avertissement reste avec son acte, et ne nomme personne. Une lecture à une date passée ne rend rien d'effacé | n'effacer que les votes ; garder un historique |
| Votes et trace effacés : la preuve de chaque acte de l'assemblée est « intacte », et le résultat se lit encore | les hacher avec le vote ou le PV ; effacer aussi le résultat |
| Résultat changé en base après l'effacement : preuve rompue, à cette entrée. Avec le compte de l'application, le changement est refusé | sortir le résultat du contenu haché ; ne le garder que tant que les votes sont là |
| Après l'effacement, une arrivée, une heure, un vote, puis un PV à tirer, un test chacun : 422 « votes_effaces », rien ne change. Un PV déjà rédigé se dépose encore | en oublier un ; tirer un PV sans aucun vote |
| Litige inscrit le dernier jour : il retient. Le lendemain, étape pas encore passée : il ne retient pas, et rien ne redevient lisible | se fier à la présence des lignes |
| Litige contre une autre assemblée, puis litige qui ne cite aucune décision : ils ne retiennent rien | retenir pour toute action en cours |
| Jugement inscrit le 10 janvier 2028 : gardés jusqu'au 10 février compris. Recours inscrit ce jour-là : il retient à son tour. Le 11 : sans effet | compter depuis le jour du jugement |
| Litige inscrit pendant l'étape du jour, à deux connexions, dans les deux ordres : l'un attend l'autre ; les votes restent, ou sont déjà effacés | lire les litiges avant le verrou de l'ACP |
| Votes retenus, PV transmis : chacun lit son seul vote. Ni le syndic, ni une administratrice en dépannage, ni la partie adverse n'en lit un autre | les ouvrir pendant le litige |
| Litige **en cours**, remplacé. Le second vise encore l'assemblée : il garde la date du premier. Il la vise pour la première fois : sa propre date. Il ne la vise plus, terme passé : rien n'est effacé ce jour-là. Remplacé le 1er septembre 2027 : gardés jusqu'au 1er octobre compris, effacés le 2 | dater le second du jour de la correction ; effacer dans la transaction du remplacement |
| Remplacé de nouveau pendant ce mois, par un litige qui vise l'assemblée : retenus encore. Après ce mois : rien ne revient | ne regarder que le premier remplacement |
| Litige **déjà fini**, remplacé. Le premier visait l'assemblée, que le second la vise encore ou non : la date de sa fin reste. Fin inscrite le 10 janvier 2028, remplacé le 20 : gardés jusqu'au 10 février compris. Le second la vise pour la première fois : le terme ordinaire | compter un mois depuis le remplacement ; tenir le second pour un litige en cours |
| Fin, ou jugement, corrigé par un second, sur le même litige : le mois part de la première inscription. Fin annulée : retenus de nouveau. Jugement déposé après une fin sans jugement : un mois après son inscription | compter depuis la correction ; tenir une annulation pour une correction ; compter le jugement depuis la fin |
| Nouvelle fin après une fin annulée : le mois part de la nouvelle. Fin du 10 janvier 2028, annulée le 20, nouvelle fin le 1er février : gardés jusqu'au 1er mars compris | compter depuis la fin annulée |
| Jugement du 10 janvier 2028, corrigé le 20, qui citait le mauvais litige. Le litige cité à tort est de nouveau en cours : il retient, si les votes existent encore. Pour le bon, d'une autre assemblée : gardés jusqu'au 20 février compris. S'ils visent la même assemblée, le premier la retient | laisser fini le litige cité à tort ; compter le bon depuis le premier jugement |
| Recours en cours qui cite seulement un litige, en cours ou fini. Ce litige est remplacé et ne vise plus l'assemblée : un mois après le remplacement. Il la vise pour la première fois : le recours retient, à la date du remplacement. Le recours cite aussi la décision : il retient par lui-même | ne pas relire les recours au remplacement ; ne regarder que le litige cité |
| Un mois avant les douze mois, sans PV transmis : « pv_pas_transmis » n'est rendue qu'à une personne. Ni le conseil, ni un autre copropriétaire ne la reçoit | l'envoyer à tous ; suivre la règle des autres annonces à une personne, que le conseil poste |
| Cette annonce ne dit que deux jours. Qui la reçoit sans tenir la séance demande les votes : refusé | ouvrir la lecture à qui la reçoit |
| « Toutes mes données » : rien avant le PV transmis ; ensuite mon vote, avec son dernier jour ou « retenu par un litige », jamais les deux ; rien après le terme, même étape manquée | rendre le vote tant que la ligne existe |
| « Toutes mes données », pour deux titulaires d'un même lot : chacun ses votes. Cette réponse ne dit pas quel litige retient, même à la partie adverse | filtrer sur le lot ; joindre le litige |
| Un litige lu, `votes_retenus` : pour chaque assemblée visée, « en cours » ou le dernier jour où **ce litige seul** retient. Avec, puis sans un autre litige en cours contre la même assemblée : la même valeur, et rien ne dit que l'autre retient. Le champ ne porte aucun vote | rendre le plus tardif des deux jours |
| Ce champ se lit par qui lit le litige, et personne de plus. La partie adverse et le conseil : la même valeur. Le comptable externe : ni litige, ni jour. Le dossier de vente ne l'a pas, pour personne | la cacher à la partie adverse ; servir le litige entier au dossier de vente |
| Avant d'inscrire un jugement, l'administratrice, qui ne lit pas le litige, voit la même ligne d'information, que ce litige soit en cours, fini ou inconnu. L'écran ne demande pas son état et ne le dit pas | ne montrer la ligne que pour un litige en cours |
| Au journal hors de la machine : l'assemblée et le moment. Ni vote, ni nom, ni litige | y écrire le numéro de rôle |

Le retour après une restauration est [plus haut](#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024), et la session relue, [plus haut](#la-session-de-qui-agit-et-les-liens-de-vente-sec-005-sec-009-sec-013).

### La preuve sans rendre le contenu (SEC-007, SEC-008, SEC-015, SEC-021)

Règles : A1, FR-041, [ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27). Décidé par délégation du PO. Le serveur relit le contenu et
son sel, refait l'empreinte, et répond. **Ce que cela prouve** : « intacte » est dit par KoproGo. Hors du serveur, chacun peut vérifier la chaîne, les
signatures et la dernière empreinte imprimée, pas le contenu d'un acte.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Deux actes au contenu identique, puis un acte et sa correction : des empreintes différentes | un sel commun ; reprendre celui de l'acte corrigé ; le calculer depuis l'acte |
| Le sel vient de la source de hasard du système, seize octets au moins. La source échoue, ou en rend quinze : rien n'est inscrit | une valeur de repli ; compléter par des zéros |
| Le sel, cherché dans toutes les réponses, les documents, l'export, les journaux et les messages d'erreur : absent | le rendre avec la preuve |
| Un montant, puis la trace d'un avertissement, puis le sel, changés en base, un test chacun : la même réponse pour tous, le rang et la date de la bonne entrée | nommer la partie touchée ; dire le type ou le nom de l'acte |
| Dernière entrée : son rang, sa date et son empreinte, et rien d'autre, pour tous ses lecteurs, partie adverse comprise | y ajouter le type, le nom ou l'auteur |
| Une partie de l'acte est fermée au lecteur : la preuve dit « intacte », et rien d'autre | ajouter une marque, un compte ou « partiel » |
| Deux contenus différents qui, mis bout à bout, donneraient les mêmes octets : deux empreintes différentes, à sel égal. Un champ vide, puis absent : de même | coller les champs sans leur longueur ; tenir l'absent pour un vide |
| Une entrée écrite dans un format plus ancien se vérifie encore, avec la version gardée à côté d'elle | vérifier avec le format du jour |
| Aucune route n'accepte un contenu ou une empreinte à comparer | répondre « oui » ou « non » à une valeur proposée |
| L'empreinte d'un 409 n'est rendue qu'à qui envoie la demande. Elle n'est ni gardée avec l'acte, ni dans un journal | la garder avec la trace |
| Même demande dans deux ACP, avec `Idempotency-Key` : deux empreintes gardées différentes, aucune rendue | une empreinte sans clé, ou sans l'ACP |
| La clé des empreintes est remplacée : une demande envoyée avant se rejoue encore, comparée avec la clé de sa version. Trente jours passés, l'ancienne clé part | comparer avec la clé du jour ; retirer l'ancienne tout de suite |
| Le serveur demande au coffre un calcul avec cette clé. La lire, l'exporter, en créer, en remplacer ou en supprimer une, un test chacun : refusé par la politique du coffre | donner la clé au serveur ; une politique plus large |
| Avec cette clé, signer, puis envelopper : refusé par le coffre | une seule clé pour tout |
| Demande renvoyée le trentième jour : le même résultat, un seul acte. Le trente et unième : l'empreinte, le code et la clé reçue ne sont plus en base. Étape manquée : la suivante rattrape | ne jamais les effacer |
| Coffre muet : rien n'est écrit, 503 | calculer l'empreinte sans la clé |

### Un litige et sa partie adverse (SEC-001, SEC-002, SEC-009, SEC-014, SEC-021, SEC-029)

Règles : C15, G15, FR-027, [ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-deuxième-amendement-du-2026-12-27). Décidé par délégation du PO, sauf la correspondance avec
l'avocat, fermée par le PO. **La partie adverse** est la personne que le litige cite, et le représentant d'une société citée. Un cotitulaire ne l'est que s'il est cité. La partie adverse ne reçoit aucun des champs de `x-partie-adverse`, sur le litige, sa fin et ses jugements.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Litige, fin et jugement avec pièces, marque « sans pièce » et avertissement, puis les mêmes sans rien : la partie adverse reçoit la même forme, champs absents | rendre une liste vide ; ne filtrer que le litige |
| La même personne copropriétaire, puis membre du conseil, puis syndic qui a inscrit l'acte : la même réponse | ne regarder que le titre de la demande ; excepter l'auteur |
| Une pièce faite pour le litige, sa fin ou son jugement : privée, absente de la liste de la partie adverse, et 404 par le lien direct, comme une pièce inconnue. Envoyée « commune » : 422 `champ_invalide` | répondre qu'elle est réservée ; accepter la visibilité envoyée |
| Une pièce privée citée par la fin ou le jugement, déposée sans le champ `litige` : fermée de même | ne suivre que le champ `litige` de la pièce |
| Une pièce déjà commune, citée ensuite : la partie adverse l'ouvre toujours. Son lien avec le litige manque, sur la pièce, dans la liste et sur le litige | fermer la pièce ; laisser le champ `litige` |
| Liste des pièces en plusieurs pages : chaque page est pleine, et aucun total ne compte ce qui est retiré | filtrer après avoir découpé les pages |
| Lecture à une date passée, réponse rejouée, passation, remise, export : les mêmes champs manquent | ne filtrer que `GET /litiges` |
| Annonces et courriels : aucun ne dit si une pièce existe. Une fin inscrite, annulée ou remplacée n'est pas annoncée, et ne change aucune part | l'annoncer comme une action en justice |
| La preuve lui donne la même réponse qu'à tous, sans type ni nom d'acte | faire une réponse à part pour elle |
| Représentant d'une société citée : les mêmes champs manquent. Cotitulaire pas cité : il lit comme tout copropriétaire | ne comparer que la personne citée ; fermer à tout le lot |
| Litige corrigé par un second, avec `remplace` : la partie adverse du premier **ou** du second ne lit rien de réservé, sur l'un ni sur l'autre. La fin, les jugements et les pièces du premier suivent la même règle | ne regarder que le litige que l'on lit |
| Le droit se juge au moment de la lecture : à une date d'avant la correction, la réponse suit la partie adverse d'aujourd'hui | juger à la date demandée |
| Litige déjà remplacé, remplacé encore ; deux remplacements ensemble : un seul passe, l'autre 409 `etat_change` | lire l'état avant le verrou |
| Remplacer un litige avec un code de plus de quinze minutes : 403 `code_recent_requis`, rien n'est écrit. Inscrire un litige, sa fin ou un jugement avec le même code : accepté | l'exiger sur toute la route ; ne l'exiger que pour une charge |
| Plusieurs refus possibles à la fois : ils se jugent dans l'ordre titre, droit de lire, partie adverse, code récent, puis charges. Le syndic partie adverse dont le code est ancien reçoit « syndic_partie_adverse » | juger le code avant la personne ; lire les charges avant |
| Décision attaquée inconnue, puis d'une autre ACP, seule ou avec une bonne : la même réponse, « decision_inconnue », et aucun litige ne naît | dire que la décision est ailleurs ; garder les bonnes |
| Une décision attaquée garde son effet. La partie adverse lit ce champ, comme tous | l'annuler ; le cacher |
| Dossier de vente : ni partie adverse, ni pièce, ni marque, ni avertissement, pour personne | rendre le litige tel que le syndic le lit |
| Fin sans jugement inscrite par une copropriétaire, puis par une administratrice : 403. Litige d'une autre ACP : 404, comme un inconnu | n'ouvrir le contrôle que pour la forme « litige » |
| Une administratrice remplace le jugement qu'elle a inscrit. Celui d'un autre, puis un identifiant inconnu : le même 404 | dire « ce n'est pas le vôtre » |
| Deux fins ensemble : une seule est en vigueur. Une fin et un jugement ensemble : le jugement est en vigueur, dans les deux ordres | lire l'état avant le verrou de l'ACP |
| Fin annulée ou remplacée : l'ancienne reste lisible, avec son état. Une fin qui n'est plus en vigueur ne s'annule pas : 409 `etat_change` | supprimer la ligne ; ne pas relire l'état |

### Les charges d'un procès, et le syndic partie adverse (SEC-001, SEC-002, SEC-009, SEC-014)

Règles : C14, C15, T3, T5, T9, FR-027, FR-032, [ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-quatrième-amendement-du-2026-12-28). Décidé par délégation du PO.
Une charge cite son litige à l'encodage, ou le litige cite la charge. **Dans les deux sens, ce lien est caché** à la partie adverse et au comptable externe : ce
sont les champs de `x-partie-adverse` et de `x-comptable-externe`. Le montant et la part se lisent toujours.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Aucune charge liée, une, trois, puis un lien retiré : la partie adverse et le comptable externe reçoivent la même forme, sur la charge, la part, le litige, l'écriture corrective et l'export. Un autre copropriétaire lit le lien | rendre un champ vide ou un nombre ; oublier l'écriture corrective |
| Le comptable externe ouvre la facture d'un procès, pièce des comptes, sans rien qui la relie à un litige. Partie adverse, il ne l'ouvre plus : texte de la pièce privée, et 404 par le lien direct | lui laisser le champ `litige` ; ne juger que son titre |
| Le droit de lire un litige se juge sous le **titre utilisé**. Comptable externe, puis personne déléguée, un test chacun : une charge qui cite un vrai litige, un litige d'une autre ACP, puis un identifiant au hasard. Trois réponses égales, « litige_inconnu », et aucun brouillon ne naît. De même s'ils sont partie adverse | dire que le litige est réservé ; prendre les droits d'un autre titre de la même personne |
| Un litige cite une charge inconnue, puis celle d'une autre ACP : la même réponse, « charge_inconnue » | dire que la charge est ailleurs |
| Un brouillon ou une charge annulée, « charge_pas_validee » ; une charge liée à un autre litige, « charge_deja_liee » ; une charge à retirer qui n'est pas liée, « charge_pas_liee » : refusé, et aucun lien ne change | en accepter une partie |
| Deux litiges citent la même charge, à deux connexions : un seul passe. Un recours qui cite le premier litige : accepté | lire les liens hors du verrou |
| Lien ajouté ou retiré après le jugement : l'écriture corrective naît dans la même transaction, somme nulle au centime | la faire dans une seconde transaction |

**Syndic lui-même partie adverse**, cité ou représentant d'une société citée. Il informe l'ACP : il inscrit le litige, sans charge. Les gestes qui touchent les charges et la
correction du litige reviennent à un autre syndic en fonction. Refus du cas 5 : « Vous êtes partie adverse de ce litige. Un autre syndic en fonction peut faire ce geste. »

| Ce que le test montre | Défaut à remettre |
|---|---|
| Inscrire le litige avec une charge, le remplacer, y lier ou en retirer une charge, encoder une charge qui le cite, inscrire un recours avec une charge : un test chacun, refusé, et rien ne change | en oublier un ; ne refuser que l'inscription |
| Le refus vient avant toute lecture des charges : une charge validée, un brouillon, une charge déjà liée, une charge inconnue. Quatre réponses égales, mot pour mot | chercher les charges d'abord |
| Il est cité par le premier litige seul, puis par le second seul : même refus | ne regarder que l'un des deux |
| Ses délégués n'ont pas plus que lui : ils ne citent aucun litige, « litige_inconnu » | juger le délégué sans son syndic |
| Permis : le litige sans charge, un recours sans charge, la fin sans jugement, le jugement. Un syndic provisoire adjoint, ou nommé par un juge dans sa mission, fait les autres gestes | tout refuser ; refuser à tout syndic |

### Écriture corrective, et dette choisie (SEC-001, SEC-009, SEC-010, SEC-014)

Règles : B2, C8, C19, FR-012, FR-034, FR-043, [ADR 0070](../adr/0070-petite-comptabilite-derriere-un-port.md#dix-huitième-amendement-du-2026-12-27).
Un exercice clos ne se rouvre pas : le serveur calcule la différence et l'inscrit dans l'exercice ouvert.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Un montant, une ligne ou un exercice envoyé avec la demande : refusé, comme tout champ inconnu | l'accepter ; l'ignorer sans le dire |
| Aperçu lu au constat, puis un exercice clos avant la confirmation : l'écriture suit l'état lu sous le verrou de l'ACP | garder l'aperçu |
| La somme des lignes est nulle, au centime. L'écriture naît avec l'acte qui corrige, ou pas du tout | arrondir chaque ligne à part ; l'écrire dans une seconde transaction |
| Aucune route ne modifie ni ne supprime une écriture. Une nouvelle erreur en fait naître une autre, qui cite la première | corriger la première |
| Un copropriétaire lit sa ligne, et jamais celle d'un autre lot. Pour un procès, [le lien](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) n'y est pas pour qui ne peut pas le lire | rendre l'écriture entière ; y laisser l'origine |
| L'administratrice qui valide l'acte de base ou confirme la vente ne reçoit aucun montant, ni dans la réponse, ni dans un refus, ni dans l'avertissement | rendre l'écriture dans la réponse |
| Dette choisie déjà éteinte, puis d'un autre lot : refusée, rien n'est inscrit | l'imputer sur la suivante sans le dire |
| Même dette choisie par deux paiements envoyés ensemble : le second est jugé sur la dette relue sous le verrou | lire la dette avant le verrou |
| Le choix est gardé avec le paiement et avec qui l'a encodé. Le lisent la personne qui a payé, et qui tient ou contrôle les comptes | garder l'imputation sans dire qu'elle vient d'un choix ; le montrer à un autre titulaire |

### Corriger une vente confirmée (SEC-001, SEC-009, SEC-014, SEC-018)

Règles : C8, FR-043. Même chemin que la vente : le syndic constate, l'administratrice confirme. Seules une date ou une procuration changent.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Qui a écrit le constat de correction ne le confirme pas, même avec un autre titre ; personne ne corrige pour un lot à soi ; le code est récent | traiter la correction comme une retouche, sans ces contrôles |
| La demande change une personne, un lot ou une part : refusée | rejouer le transfert entier |
| Correction constatée : la clôture et tout autre transfert de ce lot avertissent, puis passent. La correction peut encore se confirmer. « Sans suite » : plus rien à lire | n'avertir que pour l'un des deux ; avertir encore après « sans suite » |
| L'administratrice lit les personnes, la pièce, les dates inscrites et les bonnes dates, et si une procuration change, par oui ou non. Rien de plus, et seulement jusqu'à la confirmation | rendre la vente entière ; laisser le motif, l'aperçu du calcul, ou un avertissement montré au syndic ; garder la lecture après |
| Le vote déjà compté et le PV signé ne changent pas | recompter l'assemblée |

### Un titre né d'un procès-verbal (SEC-003, SEC-007, SEC-009, SEC-014)

Règles : M2, M7, M8, T10, G5, G9, FR-004, FR-006, [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#vingtième-amendement-du-2026-12-27).
Le jour de l'assemblée et qui l'a convoquée se lisent sur le PV. Convoquer reste un droit du titre : un syndic échu ne l'a plus. Mais l'assemblée tenue
quand même donne son titre, après avertissement. (Décidé par délégation du PO)

| Ce que le test montre | Défaut à remettre |
|---|---|
| Sans le jour de l'assemblée, ou sans dire qui l'a convoquée : le titre s'inscrit, « convocation non précisée » se lit avec lui | taire ce qui manque |
| Convoquée par un syndic, et tenue un jour sans syndic en fonction, ou convoquée par un syndic échu : avertissement, puis le titre s'inscrit. Tenue le dernier jour du mandat : rien à lire | inscrire sans avertir ; comparer à la date du PV, à celle de son dépôt, ou au jour de la demande |
| Tenue le lendemain du dernier jour de Bruno, qui l'avait convoquée à temps, un autre syndic, même provisoire, en fonction ce jour-là : rien à lire | ne regarder que le mandat de qui l'a convoquée |
| Aucun titre de syndic plus ancien, assemblée convoquée sans syndic, ou par un juge : rien à lire, un test chacun | avertir pour toute assemblée tenue après un mandat |
| Le jour, qui a convoqué, et la personne qui l'a déclaré sont dans la trace de l'inscription | ne garder que le titre |
| Rosa lit le jour de l'assemblée et qui l'a convoquée avant d'inscrire ou de confirmer. S'ils changent entre-temps : 409 `etat_change`, avant tout avertissement | ne montrer que le nom et le droit ; confirmer sans comparer ce qui a été lu |
| Seule une administratrice les reçoit avec le titre : ni le syndic, ni le conseil, ni la personne nommée | les rendre à tout lecteur du titre |
| Sofia dépose le PV signé avant l'échéance : elle n'inscrit pas le titre. Rosa le fait | ne comparer que qui a tenu la séance |
| Le même PV est signé ensuite dans KoproGo : le titre déjà inscrit d'après cette décision n'est pas préparé une seconde fois | préparer un titre par signature |

**Syndic élu « sans quorum » ou « selon le PV »** (T10 ; PO, 2026-12-27). Une administratrice prépare le titre, une autre le confirme. Le code est récent pour
l'une et pour l'autre, et chacune lit l'avertissement.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Titre préparé : Claire n'a aucun droit et ne lit rien de plus. Confirmé par Rosa : il s'ouvre, et tous les copropriétaires sont prévenus | ouvrir l'accès dès la préparation ; annoncer trop tôt, ou pas du tout |
| Sofia a préparé, tenu la séance ou déposé le PV, un test chacun, sous un titre clos depuis ou au nom d'une société : elle ne confirme pas, 403, « titre_prepare_par_la_meme_personne » | comparer les titres ou les comptes, et non les personnes |
| Un tel titre envoyé en une fois : 403, « titre_par_une_seule_personne ». L'avertissement lu n'y change rien | accepter l'empreinte à la place de la seconde personne |
| La même écriture, essayée en base par le compte de l'application : refusée | ne tenir la règle que dans le code |
| Conseil, commissaire, puis délégation, nés d'une telle décision, un test chacun : refusés, « decision_sans_titre ». « Refusé selon le PV » : aucun titre, et aucun mandat ne finit | ne regarder que la nature « syndic » ; ne contrôler que la préparation |
| PV signé pas déposé : refusé | se fier au résultat proclamé en séance |
| Bruno est en fonction, et aucune décision ne le révoque : élire Claire ne suffit pas. Son mandat court jusqu'à son dernier jour, et le titre de Claire commence au plus tôt le lendemain. Deux syndics le même jour : refusé | clore le mandat de Bruno en confirmant celui de Claire |
| Entre les deux gestes, la fiche de Claire est effacée, le titre de Rosa est clos, ou un autre syndic entre en fonction : la confirmation relit tout, et refuse | juger une seule fois, à la préparation |
| Deux confirmations ensemble : une seule passe | lire l'état avant le verrou |

### Fin d'un titre de syndic avant son terme, à deux (SEC-003, SEC-009, SEC-014, SEC-018, SEC-027, SEC-029)

Règles : T10, M4, M8, FR-004, [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#vingt-et-unième-amendement-du-2026-12-28),
[architecture, § 4](architecture.md#des-gestes-dune-même-acp-lun-après-lautre). Une administratrice prépare, une autre confirme, **quel que soit le motif**. Après une décision « sans
quorum » ou « adoptée selon le PV » : décidé par le PO le 2026-12-27. Le reste : décidé par délégation du PO. Les autres titres se closent en un geste, comme avant.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Envoyée en un seul geste : 403, « titre_par_une_seule_personne ». Rien n'est clos, rien n'est préparé. Un test par motif : révocation avec quorum, sans quorum ou selon le PV, jugement, démission, décès, dissolution, représentant parti, erreur de saisie | tenir une liste de motifs et en oublier un ; croire la nature du titre envoyée par l'écran |
| Qui a préparé la fin, tenu la séance, déposé le PV ou la requête, un test chacun, sous un autre titre aussi : 403, « titre_prepare_par_la_meme_personne » | comparer les titres, et non les personnes |
| Le syndic en place, la personne élue à sa place, le représentant de l'un et de l'autre, quatre tests : ils ne confirment pas, 403, « titre_pour_soi ». Le syndic en place, administrateur, prépare sa propre fin, et Rosa la confirme | n'exclure que qui a préparé ; ne pas regarder le représentant ; lui refuser la préparation |
| La même confirmation, essayée en base par le compte de l'application, par la personne qui a préparé : refusée | ne tenir la règle que dans le code |
| Fin préparée, pas confirmée : le titre et ses délégations gardent leurs pouvoirs. Après deux jours, « fin_de_mandat_a_confirmer » part une fois | clore à la préparation ; annoncer à chaque passage |
| Confirmée le 20 mars : syndic jusqu'au 20 compris, à l'heure de Bruxelles, plus le 21. Jour dit plus tard : ce jour-là. Jamais après le terme, et rien de rétroactif | prendre toujours le jour dit ; finir à l'heure de la confirmation |
| Un paiement attend le verrou pendant la confirmation : le même jour il passe, dans les deux ordres. Le lendemain : 403 `titre_insuffisant`, « mandat_echu », et rien n'est écrit | lire le titre au début de la demande |
| Seconde préparation, puis confirmation de la première : 409 `etat_change`. Deux confirmations ensemble : une seule passe | garder les deux ; lire l'état avant le verrou |
| Révocation par l'assemblée : PV signé pas déposé, « pv_signe_absent » ; aucune décision qui révoque, « sans_decision » ; « refuse_selon_le_pv » : refusé, et rien ne change | tenir l'élection d'un autre pour une révocation |
| Syndic nommé par un juge, révoqué par l'assemblée, avec ou sans quorum : « seul_le_juge », à la préparation et à la confirmation. Son titre ne change pas | ne regarder que le motif, et non d'où vient le titre |
| Qui confirme lit le motif, le jour dit et la sorte de pièce. La lettre de démission : 404. Le PV signé s'ouvre (S1) | ouvrir toute pièce de la fin préparée |
| Aucun autre titre de syndic prêt : l'avertissement dit « L'ACP sera sans syndic, et aucun paiement ne partira. », avant chacun des deux gestes et pour chaque motif. Un remplaçant prêt ou retiré entre-temps : l'avertissement revient | ne le dire que pour une révocation ; comparer sans le remplaçant |
| Code de plus de quinze minutes, à la préparation, puis à la confirmation : 403 `code_recent_requis` | ne le demander qu'une fois |
| Confirmée : l'annonce part à tous et au syndic, et la passation s'ouvre, dans la même transaction. Erreur de saisie : aucune passation | ouvrir la passation ensuite |

### Inscrire une personne qui a un homonyme (SEC-014, SEC-020)

Règles : A5, FR-002. Décidé par délégation du PO. Une personne a une seule fiche.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Une fiche porte déjà ce nom, sans tenir compte des majuscules, des accents ni des espaces : rien n'est inscrit. L'administratrice reçoit d'abord les homonymes et leur commune, comme dans la recherche | inscrire sans le dire ; comparer les noms lettre à lettre |
| Elle confirme que c'est une autre personne : la fiche est inscrite. La trace garde les identifiants montrés, sans aucun nom | ne garder que l'inscription |
| Un homonyme inscrit entre-temps : montré à son tour | croire la liste envoyée par l'écran |
| Une fiche effacée n'est jamais montrée | chercher dans les fiches effacées |

### Le syndic sortant, et la remise du dossier (SEC-001, SEC-002, SEC-003, SEC-009, SEC-014, SEC-022)

Règles : A5, C15, M2, M3, M6, T8, FR-042, FR-045. Échu, révoqué ou démissionnaire : la même règle, décidée par le PO le 2026-12-27. Le représentant qui quitte cette
fonction la suit aussi, même si la société reste syndic. Au décès et à la dissolution, il n'y a pas de syndic sortant : aucune remise n'est attendue de personne.
**Lire** la passation est possible quatre-vingt-dix jours après la fin du mandat, et pas au-delà de la remise. **Déclarer la remise** reste possible sans
limite de temps. Il manque un élément sans explication : elle s'inscrit incomplète, après avertissement. L'effacement de ses données attend une remise
complète. La loi ne dit pas quand la lecture finit : groupe C (modèle, § 13, question 3).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Chaque route d'écriture et de lecture, pour chacune des trois fins de mandat, le lendemain du dernier jour : 403, sauf sa passation | n'essayer que le mandat échu ; oublier une route de lecture |
| Il ne lit rien de postérieur à son départ : pièce, écriture, annonce ou décision. Une pièce de sa passation reste celle de son temps | relire les pièces de l'ACP à chaque ouverture |
| Représentant parti, la société encore syndic avec une autre personne : il lit sa seule passation, quatre-vingt-dix jours au plus, et la remet | ne regarder que le titre de la société |
| Décès, puis dissolution, un test chacun : la passation s'ouvre pour qui reçoit le dossier, `remise_attendue` est faux, sans échéance ni retard. Aucune lecture de quatre-vingt-dix jours ne naît, représentant compris | ouvrir l'accès d'un syndic sortant ; compter trente jours |
| Remise déclarée : il ne lit plus rien du dossier, même avec sa session encore ouverte. Incomplète, il lit seulement la sorte de ce qui manque. Un lot à lui garde ses droits de copropriétaire, et eux seuls | garder l'accès jusqu'à la fin de la session |
| Partie adverse dans un litige, sortant ou président de la dernière assemblée : ni la correspondance avec l'avocat, ni une pièce de la fin ou du jugement, ni marque, ni avertissement n'est dans la passation, la remise ou l'export. Rien n'est compté comme caché | copier le dossier sans repasser par la règle de lecture ; ne filtrer que le litige, pas sa fin |
| Aucune pièce de remboursement dans la passation, pour personne | la prendre avec les comptes |
| Pendant ses quatre-vingt-dix jours, il désigne une pièce déjà au dossier et qu'il a le droit de lire. Il n'en dépose aucune : 403. Ensuite, il explique seulement | lui laisser le dépôt avec la remise |
| La remise cite une pièce d'une autre ACP, puis une pièce qu'il ne peut pas lire : même refus que pour une pièce inconnue | la nommer dans le refus |
| L'explication d'un élément absent contient une balise : elle s'affiche comme du texte | l'afficher telle quelle |
| Deux remises envoyées ensemble : une seule passe. La trace dit qui, et quand | ne pas relire l'état sous le verrou de l'ACP |
| Trente et un jours après la fin : la remise passe, et le retard se lit | la fermer au trentième jour |
| Quatre-vingt-dixième jour, à l'heure de Bruxelles : la passation se lit. Au suivant : 403, par la passation, une pièce ou un export, même sur une page déjà ouverte. Un test chacun pour les trois fins de mandat | ne fermer que pour le mandat échu ; compter depuis l'arrivée du successeur ; se fier à la page ouverte |
| Au quatre-vingt-onzième jour, la remise se déclare encore. S'il manque un élément, l'avertissement nomme sa sorte, sans rouvrir la lecture ni donner un contenu | fermer la remise avec la lecture ; rendre la passation dans l'avertissement |
| Remise incomplète : elle dit ce qui manque, à lui et à qui reçoit le dossier. Il explique encore, jusqu'à ce que rien ne manque. Une explication déjà donnée ne se remplace pas | tenir une remise incomplète pour finie ; remplacer l'explication d'avant |
| Remise incomplète, puis effacement : refusé, « dossier_a_remettre ». Dernier élément expliqué : il passe | libérer dès la première déclaration |
| Au quatre-vingt-onzième jour, sans remise : l'effacement est toujours refusé, « dossier_a_remettre » | le libérer avec la fin de la lecture |

### Le moment où un accès s'ouvre (SEC-005, SEC-007)

Règles : S5, FR-050, [architecture, § 9 bis](architecture.md#9-bis-la-commande-du-serveur). La liste à relire après la fermeture d'un accès part
de ce moment. Un moment trop tardif cacherait des gestes.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Lien d'activation utilisé, compte ouvert : le moment s'inscrit une fois, dans la même transaction | l'inscrire à la création de la fiche ; dans une seconde transaction |
| Mot de passe reposé, second facteur refait, courriel changé, code, session, titre inscrit, un test chacun : le moment ne change pas | le remettre à jour à chaque connexion |
| Accès fermé : la liste est lue, puis le moment s'efface. Accès rouvert : un moment neuf | l'effacer avant de lire la liste |
| Moment absent alors que le compte est ouvert : la liste prend tout, et le dit | rendre une liste vide |

### Un voisin qui prouve qui il est (SEC-030)

Joué dans le gate `integration`, avec un faux voisin. Les certificats sont chez Sluis.

| Ce que le test montre | Défaut à remettre |
|---|---|
| Hors développement, l'adresse d'un voisin est sans chiffrement : le serveur et la commande refusent de démarrer, et disent lequel, sans son adresse ni son secret | avertir et continuer |
| Certificat inconnu, périmé, ou d'un autre nom, un test chacun, pour les deux bases, le coffre, le stockage et le relais : aucun échange, aucun secret envoyé | accepter tout certificat ; ne vérifier que l'autorité, pas le nom |
| Le relais ne propose pas le chiffrement : aucun courriel ne part, la file attend, et le signal « file bloquée » se lève | envoyer en clair |
| Aucun réglage de l'image livrée ne coupe ce contrôle | garder l'option de développement dans l'image |

### Scénarios d'abus, par famille

Pour le Pentester : ce qu'il faut essayer sur le produit qui tourne, et ce qui doit l'arrêter. Des buts, pas des modes d'emploi. Données fictives, serveur
d'essai, jamais une ACP réelle. Le plan des essais, avec qui, quand et la réponse attendue : [tests d'intrusion](tests-intrusion.md).

| Famille | Ce que la personne cherche | Ce qui doit l'arrêter | Exigences |
|---|---|---|---|
| **S** | entrer avec le compte d'un autre | ralentissement, second facteur, code qui sert une fois, session courte et fermée au changement | 004, 005, 018 |
| **S** | recevoir les courriels d'un autre | adresse confirmée par la nouvelle, ancienne prévenue, code récent | 018, 020 |
| **S** | ouvrir un dossier de vente sans l'avoir reçu | jeton imprévisible, fin, retrait, trace | 013 |
| **S** | se faire passer pour un voisin du serveur, ou pour l'entrée | identité vérifiée, en-têtes crus d'une entrée déclarée seulement | 028, 030 |
| **T** | faire payer sur un autre compte | compte neuf signalé, pièce de la banque, attente, annonce à tous | 011, 019 |
| **T** | changer un résultat, une part ou un montant depuis l'écran | calcul au serveur, champ inconnu refusé | 010, 029 |
| **T** | retoucher un acte ou une pièce après coup | base en ajout seul, chaîne signée, empreinte comparée à la lecture | 007, 008 |
| **T** | profiter de deux gestes envoyés ensemble | un verrou par ACP, état relu dessous | 009 |
| **T** | faire agir une personne connectée, ou exécuter un texte | origine vérifiée, texte échappé, fichier jugé sur son contenu | 012, 016, 022 |
| **R** | nier un geste, ou dire qu'on n'a pas été averti | trace née avec l'acte, annonce, preuve qui se vérifie | 007, 027, 029 |
| **R** | cacher un geste grave parmi d'autres | geste sensible nommé en premier, liste à relire après une fermeture | 007, 027 |
| **I** | lire une autre ACP, un autre lot, un vote, un litige | accès typé, politique de lignes, même réponse que pour un inconnu | 001, 002, 023 |
| **I** | apprendre qu'une personne existe ou a un compte | même réponse, même travail avant de répondre | 002, 006 |
| **I** | trouver une donnée dans un journal, une erreur, une réponse rejouée ou une sauvegarde | identifiants seulement, clé liée à la demande, clés gardées à part | 015, 021, 024, 025 |
| **D** | épuiser le serveur, le stockage ou les courriels | tailles, débit et quota bornés | 017 |
| **D** | bloquer une ACP par un geste laissé en attente | un constat se remplace ou se dit sans suite, un dépannage a une fin, l'effacement ne retient pas l'ACP | 009, 014 |
| **E** | agir après la fin d'un titre, ou avant sa confirmation | état relu à chaque appel et sous le verrou | 003, 005 |
| **E** | se donner un titre, un lot ou un mandat, ou se confirmer soi-même | une autre personne, code récent, aucun titre pour soi | 014, 018 |
| **E** | passer par la commande, une dépendance ou un flux non prévu | aucune route n'y mène, versions figées, cinq voisins | 014, 026, 028 |

### Ce que le 27 décembre ajoute, menace par menace

« KoproGo obéit » change des gestes, pas les flux : ceux du [§ 4](#4-segmentation-des-flux) les portent déjà. Aucune exigence neuve : chaque menace a la sienne.
Toutes sont plausibles, aucune n'est avérée : il n'y a pas de code. Les tests et les défauts « voir » sont plus haut dans ce paragraphe.

| Objet | Famille | Menace | Protection | Preuve attendue, et défaut à remettre | Exigences |
|---|---|---|---|---|---|
| Avertissement | T | renvoyer une empreinte d'hier, d'un autre objet ou d'une autre demande | tout est recalculé sous le verrou, puis comparé | [voir](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) | 009, 029 |
| Avertissement | E | faire passer un refus avec une empreinte juste | titre, code et règles jugés de nouveau à chaque envoi, avant elle | [voir](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) | 003, 018, 029 |
| Avertissement | I | apprendre par le texte un fait que le titre n'ouvre pas | phrases fixes ; l'empreinte ne couvre que ce qui est montré | [voir](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) | 001, 015, 029 |
| Avertissement | R | dire qu'on n'a rien lu | trace dans l'acte, en ajout seul ; personne gardée en base | [voir](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) | 007, 029 |
| Avertissement | T, D | envoyer deux fois, ou ensemble | clé non usée tant que rien n'est inscrit, puis même résultat ; un verrou par ACP | [voir](#un-avertissement-lu-et-sa-trace-sec-009-sec-010-sec-029) | 009, 021 |
| Avertissement | T | cacher un fait grave parmi d'autres | un seul message, le plus grave en premier, compte jamais payé compris | l'ordre des situations suit le modèle ; défaut : les rendre dans l'ordre où le code les trouve | 011, 029 |
| Titre préparé | E | se donner un syndic seule, en deux gestes | deux personnes, comparées par le serveur et par la base | [voir](#un-titre-né-dun-procès-verbal-sec-003-sec-007-sec-009-sec-014) | 014, 018 |
| Titre préparé | E | agir avant la confirmation | aucun accès tant qu'elle manque | [voir](#un-titre-né-dun-procès-verbal-sec-003-sec-007-sec-009-sec-014) | 003 |
| Titre préparé | T | écarter le syndic en place en élisant quelqu'un d'autre | élire ne révoque pas : son mandat court jusqu'à son dernier jour | [voir](#un-titre-né-dun-procès-verbal-sec-003-sec-007-sec-009-sec-014) | 003, 014 |
| Fin d'un titre de syndic | E | mettre fin seule à un mandat, ou choisir le motif qui l'éviterait | deux personnes pour tout motif ; la nature du titre se lit au serveur | [voir](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029) | 014, 018 |
| Fin d'un titre de syndic | S, E | la confirmer pour soi, ou pour la société qu'on représente | syndic en place, personne élue et représentants exclus ; des personnes se comparent | [voir](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029) | 014 |
| Fin d'un titre de syndic | T | faire finir un mandat plus tôt que la confirmation, ou deux fois | jour lu une fois sous le verrou, rien de rétroactif | [voir](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029) | 003, 009 |
| Fin d'un titre de syndic | T | révoquer par l'assemblée un syndic nommé par un juge | seul le juge le révoque | [voir](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029) | 014 |
| Fin d'un titre de syndic | R, D | laisser l'ACP sans syndic sans qu'elle le sache | avertissement avant chaque geste, annonce de l'attente, puis de la fin | [voir](#fin-dun-titre-de-syndic-avant-son-terme-à-deux-sec-003-sec-009-sec-014-sec-018-sec-027-sec-029) | 027, 029 |
| Titre préparé | R | confirmer sans que l'ACP le sache | tous prévenus à la confirmation, « sans quorum » ou « adopté selon le PV » lu avec le titre | l'annonce naît avec la confirmation ; défaut : l'écrire après la transaction | 007, 027 |
| Remise incomplète | R | déclarer un dossier vide, puis s'effacer | l'effacement attend une remise complète ; la liste de ce qui manque reste | [voir](#le-syndic-sortant-et-la-remise-du-dossier-sec-001-sec-002-sec-003-sec-009-sec-014-sec-022) | 009, 014 |
| Remise incomplète | I | rouvrir la lecture en complétant | la lecture reste fermée ; la sorte de ce qui manque, sans contenu | [voir](#le-syndic-sortant-et-la-remise-du-dossier-sec-001-sec-002-sec-003-sec-009-sec-014-sec-022) | 001, 003 |
| Remise incomplète | T | retoucher une explication déjà donnée | ajout seul ; le texte s'affiche sans s'exécuter | [voir](#le-syndic-sortant-et-la-remise-du-dossier-sec-001-sec-002-sec-003-sec-009-sec-014-sec-022) | 007, 022 |
| `GET /moi/donnees` | I | lire les données d'une autre personne, ou apprendre qui siège dans une ACP | la personne connectée seule ; « qui la lit » dit des rôles, jamais des noms | aucun identifiant accepté dans la demande, mot témoin d'un autre absent ; défaut : prendre la personne dans la demande | 001, 020 |
| `GET /moi/donnees` | I | retrouver la réponse sur un poste partagé | réponse jamais gardée en cache, session courte | l'en-tête est là, refus compris ; défaut : l'oublier sur cette route | 001, 005 |
| `GET /moi/donnees` | D | demander en boucle la plus grosse réponse d'une personne | taille et débit bornés | la borne, puis un de plus ; défaut : rendre tout d'un coup | 017 |
| Assemblée remplacée avant l'envoi | E | remplacer l'assemblée qu'une autre personne tient | la personne qui la tient, seule | une autre personne : 403 `titre_insuffisant`, rien d'écrit ; défaut : ne regarder que le titre dans l'ACP | 003 |
| Assemblée remplacée avant l'envoi | T | la remplacer et la convoquer ensemble | un verrou par ACP, état relu dessous | les deux gestes ensemble : envoyée ou remplacée, jamais les deux ; défaut : lire l'état avant le verrou | 009 |
| Assemblée remplacée avant l'envoi | T, R | perdre un point, ou faire disparaître l'ancienne | les points suivent une fois, l'ancienne reste lisible avec `remplace_par` | mêmes points, même ordre, les deux assemblées dans la liste ; défaut : effacer l'ancienne | 009 |
| Assemblée remplacée avant l'envoi | I | lire encore les noms par l'ancienne | elle n'ouvre plus aucun droit | sans syndic, l'ancienne ne rend plus aucun nom ; défaut : garder l'accès tiré d'elle | 003, 020 |
| Jour de l'assemblée du seuil | T, R | donner un faux jour à la décision qui fixe le seuil | la marque est calculée par le serveur ; le jour et le PV sont annoncés à tous et restent lisibles ; ce montant ne sert qu'à avertir | après l'inscription de l'ACP : la marque et l'annonce ; PV sans jour, ou jour à venir (« jour_a_venir ») : 422 `champ_invalide`, et le jour même passe ; défaut : inscrire sans annoncer | 007, 027 |
| Réponse rejouée | I | relire par une vieille clé ce que le titre n'ouvre plus | corps composé de nouveau, avec les droits du moment ; le lien de vente n'est rendu qu'une fois | droits réduits, même clé : même code, même identifiant, corps réduit ; lien rejoué sans son adresse ; défaut : garder le corps | 003, 013, 021 |
| Lecture de séance | I | lire après le PV, ou sans tenir la séance, ce qui dit le sens d'un vote | droit calculé au moment de lire ; une seule fonction pour toutes les sorties | [voir](#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029) | 001, 003, 023 |
| Lecture de séance | I | deviner par la forme de la réponse qu'un élément existe | champ absent, sans marque ni compte ; tri par cas et par situation | [voir](#ce-qui-se-lit-en-tenant-la-séance-sec-001-sec-003-sec-021-sec-023-sec-029) | 023, 029 |
| Observations | I | retrouver un occupant ou un voisin dans un texte libre | table à part, chiffrée ; lue en séance seulement ; mot témoin absent partout | [voir](#les-observations-des-occupants-sec-007-sec-009-sec-015-sec-023-sec-024) | 015, 023 |
| Observations | I | garder le texte plus longtemps que dit | jour comparé à la lecture et par l'étape de chaque jour ; effacé dans la transaction qui transmet le PV | [voir](#les-observations-des-occupants-sec-007-sec-009-sec-015-sec-023-sec-024) | 023, 024 |
| Observations | I | le faire revenir par une sauvegarde | journal rejoué et étape du jour avant la réouverture ; durée des sauvegardes à convenir avec Sluis | [voir](#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024) | 024 |
| Observations | T | transmettre le PV sans effacer, ou effacer sans transmettre | une seule transaction | [voir](#les-observations-des-occupants-sec-007-sec-009-sec-015-sec-023-sec-024) | 009, 024 |
| Votes notés | I | savoir comment un voisin a voté, longtemps après | un terme, comparé à chaque lecture ; la trace de séance suit le même | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 015, 023 |
| Votes notés | I | les lire parce qu'un litige les retient, ou après une restauration | garder n'ouvre aucune lecture | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 001, 023 |
| Votes notés | I | apprendre par une annonce ou par ses données qui est en procès | une seule personne prévenue ; « retenu par un litige », sans dire lequel | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 001, 023 |
| Votes notés | I | apprendre par le jour lu sur un litige, ou par la ligne d'information, l'état d'un litige que l'on ne lit pas | un jour par litige, sans regarder les autres ; mêmes lecteurs que le litige ; une ligne qui ne dépend pas de son état | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 001, 002 |
| Votes notés | T | faire disparaître une preuve avant son terme | la base refait le calcul et refuse ; aucun autre moyen d'effacer | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 007, 009 |
| Votes notés | T | les perdre pendant qu'un litige s'inscrit | un verrou par ACP, litiges relus dessous | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 009 |
| Votes notés | T | les perdre parce qu'un litige, ou celui qu'un recours cite, est corrigé | rien n'est effacé par ce geste ; un mois, pendant lequel un nouveau remplacement les retient ; les deux litiges restent lisibles | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 009, 018 |
| Votes notés | I | les garder plus longtemps en corrigeant une fin, un jugement ou un litige déjà fini | le mois part de la première inscription ; une correction n'écrit aucune ligne au journal | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 023, 024 |
| Votes notés | T | les faire effacer en transmettant un PV, ou faire courir leur mois en remplaçant un litige, avec un accès fermé | code récent pour le litige ; session relue sous le verrou pour les deux | [voir](#la-session-de-qui-agit-et-les-liens-de-vente-sec-005-sec-009-sec-013) | 005, 009, 018 |
| Votes notés | T | changer un résultat quand les votes ne sont plus là | le résultat est dans l'acte haché, immuable ; plus aucun vote ne se note | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 007 |
| Votes notés | T | les effacer trop tôt par une horloge en avance | source de temps et écart surveillés | en recette, chez Sluis : à convenir | 007, 028 |
| Votes notés | R | dire qu'ils ont été effacés sans raison, ou pas effacés | trois lignes au journal hors de la machine, sans nom ni litige | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 007, 015 |
| Votes notés | D | empêcher l'effacement en arrêtant l'étape du jour | la lecture se ferme sans elle ; la suivante rattrape ; une alerte sur son échec, à convenir avec Sluis | [voir](#la-fin-des-votes-notés-et-de-la-trace-de-séance-sec-001-sec-007-sec-009-sec-015-sec-023-sec-024) | 023 |
| Votes notés | I | les faire revenir par une sauvegarde | journal rejoué et étape du jour avant la réouverture | [voir](#après-une-restauration-sec-005-sec-007-sec-014-sec-015-sec-024) | 024 |
| Votes notés | E | corriger un vote ou un PV en se servant du litige qui les retient | le PV transmis ferme toute correction, votes gardés ou non | un vote corrigé pendant le litige : 409 `etat_change` ; défaut : rouvrir la correction tant que les lignes sont là | 003, 007 |
| Preuve | I | retrouver un contenu fermé en essayant des valeurs | sel au hasard par acte, qui ne sort jamais ; aucune valeur à proposer | [voir](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | 007, 015 |
| Preuve | T, R | retoucher un acte et dire qu'il est intact | empreinte refaite au serveur, chaîne signée, dernière empreinte gardée ailleurs et imprimée | [voir](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | 007, 008 |
| Preuve | I | apprendre par une entrée le type ou l'auteur d'un acte fermé | rang et date seulement, la même réponse pour tous | [voir](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | 001, 007 |
| Empreinte d'une demande | I | retrouver le contenu d'une demande par son empreinte gardée | calcul avec une clé du coffre, liée à l'ACP ; version gardée ; jamais rendue | [voir](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | 015, 021 |
| Clés du coffre | E | se servir d'une clé pour un autre usage, ou en changer une depuis le serveur | quatre droits, une clé par usage ; créer, remplacer et supprimer sont à Sluis, avec un autre compte | [voir](#la-preuve-sans-rendre-le-contenu-sec-007-sec-008-sec-015-sec-021) | 025 |
| Litige | I | apprendre comme partie adverse ce que l'ACP prépare | champs de `x-partie-adverse` absents, même forme ; pièce en 404 ; suit la personne, pas le titre | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 001, 014, 029 |
| Litige | E | finir un litige, ou remplacer un jugement, sans en avoir le droit | le syndic seul pour une fin ; une administratrice, son propre jugement seulement | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 002, 014 |
| Litige | T | inscrire ensemble une fin et un jugement | un verrou par ACP, état relu dessous ; le jugement l'emporte | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 009 |
| Litige corrigé | I | lire par l'un des deux litiges ce que l'autre ferme | le droit se juge sur les deux, au moment de la lecture | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 001, 014 |
| Litige corrigé | E | le corriger avec une session laissée ouverte | un code de moins de quinze minutes | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 018 |
| Litige | I | savoir qu'une décision existe dans une autre ACP en la citant | même réponse que pour une décision inconnue | [voir](#un-litige-et-sa-partie-adverse-sec-001-sec-002-sec-009-sec-014-sec-021-sec-029) | 002 |
| Charge d'un procès | I | apprendre par une charge qu'elle est liée à un litige | lien absent dans les deux sens et dans toute sortie ; un seul texte pour toute pièce privée | [voir](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) | 001 |
| Charge d'un procès | I | savoir qu'un litige ou une charge existe en le citant | droit jugé sous le titre utilisé ; même réponse que pour un inconnu | [voir](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) | 001, 002 |
| Charge d'un procès | T | lier une même charge à deux procès | un verrou par ACP, un seul lien en vigueur en base | [voir](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) | 009 |
| Syndic partie adverse | E, I | décider des charges de son propre procès, ou les lire par un refus | un autre syndic en fonction ; refus avant toute lecture, toujours le même | [voir](#les-charges-dun-procès-et-le-syndic-partie-adverse-sec-001-sec-002-sec-009-sec-014) | 001, 014 |
| Page « à propos » | I | y lire un secret, une adresse interne ou un réglage | page statique ; elle porte la version, le commit et des textes publics | un secret témoin mis dans l'environnement de construction n'est pas dans l'image ; défaut : y écrire l'environnement | 015, 025 |
| Page « à propos » | I | comparer la version en service aux correctifs publics | correctif **en service** avant de publier l'avis ([plan, § 5](plan-vulnerabilites.md#5-communiquer)) | la date de mise en service est dans l'avis avant sa publication ; un contrôle humain, pas un test | 026 |
| Page « à propos » | T | montrer un autre commit que celui qui tourne | commit posé à la construction ; sans commit, elle échoue ; image nommée par son empreinte | construire sans commit : échec ; défaut : mettre une valeur de repli | 026 |

### Vos données, et la page « à propos » (SEC-001, SEC-015, SEC-017, SEC-026)

Règles : A5, FR-045, [ADR 0069](../adr/0069-identite-et-donnees-personnelles.md#vingt-et-unième-amendement-du-2026-12-27) et
[architecture, § 5](architecture.md#5-écran).

| Ce que le test montre | Défaut à remettre |
|---|---|
| Une personne sans titre reçoit les mêmes textes qu'une personne qui en a un. Ses données seules changent | ne rendre les textes qu'avec un titre |
| Les textes sur l'usage, les lecteurs, la durée et la source sont ceux du contrat, mot pour mot. Aucun nom d'ACP ni de personne n'y est | les composer d'après ses titres |
| Une donnée personnelle s'ajoute à la table de l'architecture sans entrer dans une sorte : le test est rouge | ne pas comparer |
| Effacement refusé, pour chacune des trois raisons : la raison et les deux recours, sans nommer l'ACP | omettre les recours ; nommer l'ACP |
| La page « à propos » s'ouvre sans compte et n'appelle ni le serveur, ni un autre site. Le lien vers le code ne dit pas d'où l'on vient | y charger une ressource ; laisser partir `Referer` |

### De la menace à la story

« À ajouter » : la story doit citer l'exigence, avec le défaut dit plus haut. Le défaut de chaque exigence est dans la
première table de ce paragraphe, et dans les précisions.

| Exigence | Menace, en bref | Stories qui la citent | À ajouter |
|---|---|---|---|
| SEC-001 | lire une autre ACP, ou l'autre titulaire | 0.3, 1.6, 1.8, 1.16, 1.20, 1.33, 2.5, 2.10, 3.2, 3.3, 3.5, 3.6, 3.8, 3.13, 3.15, 3.18, 4.5, 4.9, 4.11, 4.12, 4.15, 4.22, 4.25, 4.26, 4.28, 4.29, 4.30, 4.32, 4.35, 5.1, 5.6, 5.7, 5.8, 5.9, 5.11, 5.14, 5.17, 5.19, 5.22, 5.23, 5.25, 5.29, 6.3, 6.4, 6.6, 6.7, 6.8, 6.11, 6.13, 6.14, 6.17, 6.18, 6.19, 6.21, 6.25, 6.26, 6.27, 6.29, 6.32, 6.37, 6.39, 6.43 | rien |
| SEC-002 | citer l'objet ou la personne d'une autre ACP | 0.3, 1.8, 2.4, 2.5, 3.13, 4.3, 4.5, 4.7, 4.11, 4.24, 4.25, 4.32, 4.35, 5.2, 5.3, 5.15, 5.20, 5.26, 5.27, 5.28, 5.29, 6.4, 6.6, 6.10, 6.16, 6.39 | rien |
| SEC-003 | agir avec un titre fini ou insuffisant | 0.3, 1.6, 1.8, 1.9, 1.11, 1.24, 1.36, 1.38, 1.40, 1.41, 2.5, 2.8, 3.9, 4.2, 4.3, 4.5, 4.7, 4.9, 4.17, 4.18, 4.19, 4.22, 4.29, 5.1, 5.4, 5.5, 5.6, 5.14, 5.21, 5.24, 6.1, 6.2, 6.3, 6.6, 6.8, 6.10, 6.11, 6.12, 6.20, 6.21, 6.29, 6.30, 6.33, 6.34, 6.36, 6.37, 6.43 | rien |
| SEC-004 | prendre un compte par essais | 1.1, 1.2, 1.4, 1.30, 1.34, 1.42 | rien |
| SEC-005 | garder une session volée | 1.1, 1.2, 1.3, 1.4, 1.6, 1.9, 1.10, 1.13, 1.14, 1.16, 1.17, 1.18, 1.23, 1.24, 1.29, 1.30, 1.34, 1.42, 2.4, 2.6, 3.4, 3.7, 3.9, 3.10, 3.11, 3.12, 3.15, 4.9, 4.15, 4.23, 4.25, 4.27, 4.33, 6.1, 6.3, 6.5, 6.10, 6.12, 6.15, 6.33 | rien |
| SEC-006 | savoir qui a un compte | 1.1, 1.3, 1.4, 1.6, 1.9, 1.16, 1.30, 1.31, 1.42, 3.4, 3.10 | rien |
| SEC-007 | retoucher ou supprimer un acte | 0.4, 0.5, 0.6, 1.12, 1.13, 1.14, 1.15, 1.16, 1.17, 1.18, 1.19, 1.20, 1.21, 1.22, 1.25, 1.27, 1.35, 1.37, 2.2, 2.3, 2.9, 2.10, 2.11, 2.12, 3.2, 3.7, 3.12, 3.14, 4.6, 4.9, 4.14, 4.15, 4.22, 4.23, 4.27, 4.31, 5.4, 5.7, 5.9, 5.10, 5.12, 5.17, 5.18, 5.19, 5.20, 5.21, 5.23, 6.7, 6.8, 6.14, 6.15, 6.19, 6.20, 6.21, 6.25, 6.26, 6.28, 6.29, 6.31, 6.32, 6.33, 6.34, 6.36, 6.39, 6.43 | rien |
| SEC-008 | couper la fin de la chaîne | 0.7, 3.2 | rien |
| SEC-009 | valider un acte sans preuve, ou à moitié | 0.5, 1.6, 1.13, 1.14, 1.18, 1.21, 1.22, 1.23, 1.24, 1.26, 1.28, 1.29, 1.32, 1.33, 1.35, 1.36, 1.37, 1.38, 1.40, 1.41, 2.2, 2.3, 2.4, 2.5, 2.6, 2.10, 2.11, 2.12, 2.13, 3.7, 3.10, 3.13, 3.14, 3.17, 3.18, 4.4, 4.6, 4.9, 4.11, 4.16, 4.17, 4.19, 4.20, 4.21, 4.22, 4.23, 4.24, 4.25, 4.26, 4.27, 4.28, 4.32, 4.33, 4.34, 5.4, 5.5, 5.9, 5.14, 5.17, 5.18, 5.19, 5.20, 5.23, 5.25, 5.26, 5.27, 6.1, 6.3, 6.5, 6.12, 6.13, 6.15, 6.16, 6.18, 6.19, 6.20, 6.21, 6.23, 6.24, 6.30, 6.32, 6.33, 6.38, 6.39, 6.43 | rien |
| SEC-010 | envoyer une majorité ou une part calculée ailleurs | 0.2, 1.35, 2.1, 2.5, 4.1, 4.5, 4.7, 4.8, 4.13, 4.20, 5.3, 5.15, 5.16 | rien |
| SEC-011 | changer l'IBAN d'un fournisseur | 5.3, 5.5, 5.14, 5.24 | rien |
| SEC-012 | déposer un fichier piégé | 1.5, 3.1, 3.6 | rien |
| SEC-013 | deviner ou faire suivre un lien | 1.14, 6.4, 6.5, 6.35 | rien |
| SEC-014 | abuser du rôle d'administratrice, ou l'obtenir | 1.3, 1.6, 1.9, 1.10, 1.12, 1.15, 1.17, 1.19, 1.21, 1.23, 1.24, 1.25, 1.26, 1.27, 1.28, 1.29, 1.33, 1.36, 1.40, 1.41, 2.1, 2.3, 2.4, 2.5, 2.10, 2.11, 2.12, 3.1, 3.2, 3.6, 3.9, 4.3, 4.9, 4.10, 4.11, 4.17, 4.18, 4.21, 4.24, 4.25, 4.26, 4.32, 5.9, 5.28, 6.2, 6.4, 6.9, 6.10, 6.12, 6.14, 6.15, 6.16, 6.20, 6.23, 6.24, 6.27, 6.33 | rien |
| SEC-015 | trouver un nom ou un jeton dans un journal | 0.6, 0.13, 1.12, 1.13, 1.14, 1.15, 1.16, 1.17, 1.18, 1.20, 1.21, 1.22, 1.25, 1.27, 1.31, 1.37, 1.39, 2.7, 2.9, 3.2, 3.3, 3.4, 3.6, 3.7, 3.8, 3.15, 3.17, 4.4, 4.5, 4.22, 4.23, 4.27, 4.30, 4.31, 5.10, 5.14, 5.21, 6.2, 6.5, 6.7, 6.28, 6.29 | rien |
| SEC-016 | faire agir une personne à son insu | 0.2, 1.1, 1.34, 6.40 | rien |
| SEC-017 | épuiser le serveur | 0.2, 0.7, 1.4, 1.8, 1.12, 1.31, 3.1, 3.5, 3.14, 3.15, 4.12, 5.11, 6.5, 6.7, 6.40, 6.41 | rien |
| SEC-018 | contourner ou faire tomber le second facteur | 1.2, 1.3, 1.4, 1.5, 1.6, 1.9, 1.10, 1.13, 1.14, 1.15, 1.16, 1.19, 1.20, 1.24, 1.27, 1.28, 1.30, 1.38, 1.40, 1.41, 1.42, 2.2, 2.4, 2.5, 2.6, 3.4, 3.7, 3.10, 4.4, 4.17, 4.21, 4.25, 4.33, 5.6, 5.14, 5.27, 6.2, 6.5, 6.10, 6.12, 6.14, 6.15, 6.20, 6.21, 6.24, 6.33 | rien |
| SEC-019 | changer le compte de l'ACP | 2.6, 5.6, 5.13, 5.22 | rien |
| SEC-020 | prendre l'identité d'une personne par ses coordonnées, ou les lire | 0.3, 1.3, 1.6, 1.9, 1.13, 1.14, 1.15, 1.16, 1.20, 1.22, 1.23, 1.26, 1.27, 1.33, 1.37, 2.4, 2.5, 3.4, 3.7, 3.8, 3.9, 3.11, 3.15, 4.3, 4.9, 4.16, 4.19, 5.14, 5.19, 6.2, 6.10, 6.12, 6.15, 6.16, 6.20, 6.23, 6.24, 6.28, 6.29, 6.33 | rien |
| SEC-021 | rejouer la demande d'un autre | 0.3, 0.13, 1.35, 1.38, 4.22, 4.32, 6.6, 6.8, 6.35 | rien |
| SEC-022 | faire exécuter un texte | 0.2, 1.3, 3.3, 3.16, 4.1, 4.9, 5.9, 6.8, 6.41, 6.42 | rien |
| SEC-023 | falsifier un vote, ou lire celui d'un voisin | 1.10, 4.5, 4.7, 4.9, 4.14, 4.22, 4.23, 4.27, 4.28, 4.29, 4.30, 4.31, 4.33, 4.34, 4.35, 6.6 | rien |
| SEC-024 | faire revenir ce qui était effacé | 0.6, 1.17, 1.25, 3.7, 3.9, 3.11, 3.12, 4.23, 4.31, 4.32, 6.7, 6.34, 6.40 | rien |
| SEC-025 | obtenir un secret ou une clé | 0.5, 0.6, 0.7, 0.10, 0.13, 1.39 | rien |
| SEC-026 | entrer par une dépendance | 0.1, 0.7, 0.8, 0.9, 0.11, 0.12, 1.39 | rien |
| SEC-027 | taire ou noyer une annonce grave | 1.13, 1.14, 1.15, 1.16, 1.19, 1.20, 1.21, 1.22, 1.26, 1.28, 1.32, 2.3, 2.5, 2.6, 2.11, 2.12, 2.13, 3.3, 3.8, 3.17, 4.10, 4.17, 5.12, 5.14, 5.19, 6.20 | rien |
| SEC-028 | ouvrir un flux non prévu | 0.7 | rien |
| SEC-029 | sauter un avertissement, ou en fausser la trace | 1.6, 1.23, 1.35, 1.36, 1.38, 1.40, 1.41, 2.2, 2.8, 2.10, 2.11, 2.12, 2.13, 3.15, 4.3, 4.4, 4.5, 4.7, 4.9, 4.11, 4.13, 4.14, 4.15, 4.17, 4.19, 4.20, 4.21, 4.24, 4.30, 5.1, 5.2, 5.4, 5.6, 5.9, 5.12, 5.14, 5.17, 5.20, 5.24, 5.25, 6.2, 6.4, 6.6, 6.8, 6.9, 6.10, 6.14, 6.16, 6.18, 6.20, 6.21, 6.24, 6.26, 6.27, 6.33, 6.34, 6.35, 6.38 | rien |
| SEC-030 | se faire passer pour un voisin du serveur | 0.10 | rien |

Les règles du 27 décembre ont leur story : appareil reconnu en 1.34, avertissements en 1.35, assemblée dont vient un titre en 1.36, homonymes
en 1.37, part, réserve et pièce comparée à son empreinte en 3.14, dette choisie en 5.23, mandat échu en 6.1, remise en 6.8, écriture corrective en
6.32, vente confirmée corrigée en 6.33, fin de lecture du syndic sortant en 6.34. Les stories coupées
ont pris leurs tests avec elles : acte modificatif en 2.12, montant de mise en concurrence en 2.13, décision sans quorum en 4.17 et 4.18, assemblée
reportée en 4.19, facture à relire en 5.24, lien sans relevé en 6.35, remise incomplète en 6.36. Les motifs interdits sont en 0.8, les mutants en 0.9 et 0.11, les
voisins vérifiés en 0.10. Une story citée n'est pas une preuve : aucun test n'existe encore.

**Les quatre sujets qui manquaient ont leurs stories** : la fin d'un titre de syndic en 1.40, 1.41 et 4.21, avec sa part « annonce » en 3.17, sa passation en 6.43 et l'effacement
retenu en 3.18 ; les observations en 4.22 et 4.23 ; la fin, la correction, l'issue et la partie adverse d'un litige en 4.24, 4.25, 4.26 et 4.32 ; les charges d'un procès en 5.26 à 5.29
et 6.39. La fin des votes notés est en 4.27, le litige qui les retient en 4.28, son remplacement en 4.33, sa fin ou son
jugement qui change en 4.34, le dernier jour lu sur le litige en 4.35, l'annonce en 4.29, « toutes mes données » en 4.30, la restauration en 4.31. La vérification sans
rendre le contenu se joue en 0.5 et 3.2, l'empreinte d'une demande et ses trente jours en 0.13, le rejeu en 1.17, l'annonce d'une pièce de litige retirée en 1.21.

Plus rien n'est « à ajouter ». Les trois points d'avant sont dans leur story : remplacer un litige (4.25) et transmettre un PV (4.9) relisent la session sous le verrou, et la clé des
empreintes a un seul usage (0.13).

Citations relevées dans les 192 stories le 2026-12-28, sur la ligne « Exigences » de chacune. La fin d'une désignation de
mandataire est la story 6.30. La session de qui agit est la story 1.29, le compte relu à la connexion la 1.30 et la 1.42, la demande de mot de passe
gardée la 1.31, les titres relus sous chaque verrou la 1.32. Une fiche effacée est refusée en 3.9, l'effacement envoyé avec un autre geste
est en 3.10, son retour après une restauration en 3.11, sa réponse en 3.12, ce qui le retient en 3.13. Un PV qui nomme une personne effacée
est en 4.16, l'ordre des titulaires en 6.31. La fermeture d'un accès
est la story 1.14, la clôture d'un titre la 1.24, la relecture de ce qu'un accès fermé a fait la 1.18, le départ d'une
administratrice la 1.19 et sa fiche la 1.27. Le courriel d'une fiche est la story 1.16, son adresse la 1.20, son nom la 1.22, le
courriel d'un syndic la 1.26. Une pièce s'efface en 1.21. Après une restauration, le journal se rejoue en 1.17 et les gestes de la
commande se refont en 1.25. Qui prépare un titre ne le confirme pas : 1.23, 4.3, 4.9 et 6.2. L'acte de base est validé par une
autre en 2.10, et le constat confirmé par une autre en 6.12.
Une pièce de remboursement est en 3.6, l'avoir rendu en 5.14, l'effacement des données en 3.7, l'adresse pour un
recommandé en 6.29.

## 6. Ce qui change un flux ou un droit

Relu le 2026-12-24 après le passage du PM et de l'Architecte. « Fait » veut dire écrit dans les documents : aucun code
n'existe.

« Personne » : l'exigence précise le code à venir, sans toucher au contrat ni aux flux décrits.

| Exigence | Change | Où en est-on |
|---|---|---|
| SEC-002, SEC-020, personnes citées | politique de lignes sur `personnes` et `fiches` ; la fiche en deux lignes, nom et coordonnées ; le nom seul visible par une désignation, ou par le titre qui nomme un représentant | fait : architecture § 4, ADR 0065 |
| SEC-005, SEC-009, recherche dans toutes les ACP | les ACP une à une, sans accès délivré ; incomplète, 503 et rien ne change | fait : architecture § 4, ADR 0065. Pas éprouvé |
| SEC-005, SEC-006, sessions et liens | l'état du compte est relu sous le verrou de la fiche ; aucune session ne se prolonge | fait : architecture § 4, ADR 0069. Pas éprouvé |
| SEC-005, SEC-013, session de qui agit et liens de vente | la session est relue sous les verrous pour tout geste qui ouvre un accès durable ou un accord, qui clôt un titre, qui est sans retour, qui remplace un litige, ou que la fermeture d'un accès liste ; un accès fermé retire ses liens de vente dans chaque ACP | fait : architecture § 4 et 9 bis, ADR 0065 et 0069. Pas éprouvé |
| SEC-006, mot de passe oublié | réponse avant toute recherche ; demande gardée par l'empreinte du courriel, une heure au plus ; cinq demandes par quinze minutes et par courriel, trente par origine, chiffres non mesurés | fait : architecture § 4, ADR 0069. Pas éprouvé |
| SEC-009, SEC-020, signature d'un PV | les fiches, puis l'ACP ; le titre d'une personne effacée n'est pas préparé, et la réponse le dit | fait : modèle T10, FR-024, contrat, architecture § 4, ADR 0070. Pas éprouvé |
| SEC-004, longueur du mot de passe | quinze caractères, car le mot de passe est seul quand on le choisit [N1] | fait : contrat, ADR 0069 |
| SEC-006, liste des titres | `Titre.personne` absente d'un titre à confirmer, sauf pour l'administratrice | fait : contrat |
| SEC-008, fin de chaîne | flux : une copie quotidienne vers Sluis | exigence écrite : ADR 0071. À prouver par Sluis |
| SEC-011, IBAN jamais payé | `iban_nouveau`, à côté de `iban_change` | fait : contrat |
| SEC-013, lien | trente jours au plus ; jeton après `#` dans la page | fin bornée, adresse `/lien#jeton`, réponse jamais gardée en cache : fait, contrat. `GET /liens/{jeton}` porte encore le jeton : le serveur et l'entrée doivent le masquer dans leurs journaux. L'entrée dépend de Sluis (ADR 0071). Rien n'est prouvé |
| SEC-014, trois chemins | une autre administratrice inscrit celle qui détient un lot, ou qu'un titre nomme, représentante d'une société comprise (S3, T8) | fait : contrat, matrice |
| SEC-014, constat et confirmation | la confirmation reçoit la personne connectée ; ni l'auteur d'un constat, ni une personne hors du constat | fait : modèle C8, PRD, contrat, architecture § 4 |
| SEC-014, acte de base corrigé | un lot garde ses titulaires et son numéro après le premier titre de syndic ; lot neuf par un constat ; qui écrit l'acte ne le valide pas ; pièce déposée à cette fin, lue par qui valide ; annonce `titulaires_inscrits` | fait : modèle B2 et S1, PRD, contrat, architecture § 4, ADR 0065 et 0070 |
| SEC-014, titre préparé | qui a tenu la séance, déposé le PV ou la requête, ou préparé la délégation n'inscrit ni ne confirme le titre | fait : modèle T10, PRD, contrat, architecture § 4, ADR 0065 |
| SEC-003, SEC-014, mandataire d'un lot | jamais pour soi ; annonce `mandataire_inscrit` à chaque titulaire ; aucun accès ouvert ; la désignation finit dans trois cas et ne reprend pas | fait : modèle B3 et C8, PRD, contrat, architecture § 2 et 4, ADR 0070. La fin est en groupe B (modèle, § 13, question 48) |
| SEC-009, ordre des verrous | les fiches triées, puis les ACP triées ; les gestes de l'assemblée et les paiements sous le verrou de l'ACP ; un avoir rendu prend d'abord la fiche de la personne | fait : architecture § 4 et 9 bis, ADR 0069 et 0070. Pas éprouvé |
| SEC-014, SEC-020, fiche d'une administratrice | courriel et adresse par la commande seule ; ses propres gestes restent | fait : modèle A5 et S5, PRD, contrat, architecture § 9 bis, ADR 0069 |
| SEC-020, courriel d'un syndic | annoncé à tous sans être montré, même si un titre s'inscrit au même moment | fait : modèle A5, PRD, contrat, architecture § 4, ADR 0069 et 0070 |
| SEC-027, jugement et paiement contre-passé | annonces `decision_annulee` et `paiement_contre_passe` | fait : modèle A7 et C16, PRD, contrat |
| SEC-007, pièce retirée et nom corrigé | commande du serveur, aucune route ; flux de la commande vers le stockage | fait : PRD, contrat (natures d'annonce), architecture § 9 bis, ADR 0069. La table du § 4 est à jour |
| SEC-016, un seul moyen | `porteur` retiré | fait : contrat |
| SEC-017, bornes | tout ce qui s'envoie est borné, et les pages | fait : contrat. Quatre chiffres fixés au [§ 5](#5-ce-que-chaque-test-doit-voir). Les refus 408, 413, 415, 429 et 503 des routes et le refus de quota au dépôt y sont aussi. Stories 0.2 et 0.7 |
| SEC-018, gestes sensibles | `second_facteur_requis`, `code_recent_requis` ; comptable externe compris ; changer son courriel et rembourser un avoir aussi | fait : contrat, sur les quinze routes du [§ 5](#5-ce-que-chaque-test-doit-voir), et gate ; ADR 0069 |
| SEC-020, écrans de la maquette v2 | adresse d'un recommandé sans syndic, liste sans syndic suivant, commune entre homonymes, `a_poster` avec les lots | fait : modèle M6, M21, A5 et S4, PRD, matrice, contrat, ADR 0065. Lectures gardées par le PO |
| SEC-001, SEC-007, preuve rompue | rang et date de l'entrée, ni type ni nom, la même réponse pour tous | fait : modèle A1, FR-041, contrat, ADR 0067. Pas éprouvé |
| SEC-011, avoir rendu | autre compte : demande écrite et confirmation datée ; annonce `avoir_rendu` à chaque fois | fait : modèle C19, FR-034 et FR-046, contrat. Gardé par le PO |
| SEC-003, SEC-020, pièce d'un remboursement | nature « remboursement », toujours privée, fermée à qui contrôle les comptes ; texte unique d'une pièce privée, 404 par le lien direct | fait : modèle C19 et T9, FR-034, FR-035 et FR-040, matrice, contrat, gate. Accepté comme base de travail |
| SEC-013, SEC-018, dossier de vente complété | pas un geste sensible : rien ne sort de KoproGo, aucun argent ni aucun lot ne bouge. Le lien, lui, demande un code récent, et son contenu ne change plus | fait : modèle C7, FR-043, contrat |
| SEC-005, SEC-018, effacement | quatorzième geste sensible ; ferme toutes les sessions ; retenu par un titre, une société représentée ou une désignation, en cours ou à venir, et, pour tout syndic sortant, représentant parti compris, par une passation dont la remise n'est pas complète (décidé par le PO le 2026-12-27) ; ni décès, ni dissolution, ni erreur de saisie ne le retiennent ; définitif, la fiche ne sert plus | fait : modèle A5, B3, M2 et T8, FR-003 et FR-045, contrat, matrice, architecture § 4. Groupe C (modèle, § 13, questions 47, 50 et 51) |
| SEC-029, avertissement | 409 `avertissement_a_lire`, empreinte renvoyée dans `avertissement_lu`, trace dans l'acte | fait : modèle, PRD, contrat, architecture § 5, ADR 0066 et 0068, story 1.35. Vingt-deux actes, vingt-six routes. Les stories de ces actes citent l'exigence ([§ 5](#de-la-menace-à-la-story)). Pas éprouvé |
| SEC-030, voisins | aucun flux neuf : ceux du [§ 4](#4-segmentation-des-flux) sont chiffrés et vérifiés | fait : architecture § 9 (flux internes) et § 10, story 0.10. Pas éprouvé. Certificats à convenir avec Sluis : l'ADR 0071 ne les nomme pas encore |
| SEC-007, fichier d'une pièce | aucun flux neuf : l'empreinte gardée est comparée à chaque lecture | fait : 409 `piece_alteree`, contrat, architecture § 4, ADR 0067, story 3.14. Pas éprouvé |
| SEC-003, SEC-014, titre né d'un PV | le jour de l'assemblée et qui l'a convoquée, gardés dans la trace ; un avertissement, et non un refus | fait : modèle M2 et T10, FR-004, contrat, ADR 0065, story 1.36. Pas éprouvé |
| SEC-003, SEC-014, syndic élu sans quorum ou selon le PV | préparé par une administratrice, confirmé par une autre ; aucun droit avant | décidé par le PO le 2026-12-27. Fait : modèle T10, FR-004, matrice, contrat, architecture § 4, ADR 0065, stories 4.17 et 4.18. Pas éprouvé |
| SEC-003, SEC-014, fin d'un titre de syndic avant son terme | deux personnes pour tout motif ; syndic en place, personne élue et représentants exclus ; rien ne change avant la confirmation ; aucun droit de plus | décidé par le PO le 2026-12-27 pour une décision « sans quorum » ou « selon le PV », le reste par délégation. Fait : modèle T10, FR-004, contrat, architecture § 4, ADR 0065 et 0068, stories 1.40, 1.41, 3.17 et 4.21. Pas éprouvé |
| SEC-001, SEC-017, vos données | textes fixes sur l'usage, les lecteurs, la durée et la source ; recours nommés dans un refus | fait : contrat, ADR 0069. Pas éprouvé |
| SEC-026, page « à propos » | statique, version et commit posés à la construction | fait : architecture § 5, ADR 0064. Pas éprouvé |
| SEC-003, syndic sortant | la passation seule : lue quatre-vingt-dix jours au plus, remise sans limite de temps, même incomplète ; l'effacement attend une remise complète | décidé par le PO le 2026-12-27. Fait : modèle M3, FR-042 et FR-045, matrice, contrat, architecture § 4, ADR 0065, story 6.34, pour les trois fins de mandat. Pas éprouvé. Groupe C (modèle, § 13, question 3) |
| SEC-004, appareil reconnu | une marque et son empreinte ; quatre-vingt-dix échecs ailleurs, dix sur les appareils reconnus | fait : FR-003, architecture § 4 et 10, ADR 0069, story 1.34. Pas éprouvé |
| SEC-004, réglage du mot de passe | minimum d'Argon2id [N12] | fait : architecture § 4, ADR 0069. À mesurer sur la machine |
| SEC-017, parts et réserves | limite par origine pour deux routes sans session ; part et réserve du quota et du débit | fait : FR-002, FR-040, FR-043 et § 7 du PRD, architecture § 4, contrat, stories 1.8, 1.12, 3.14 et 6.5. Chiffres à mesurer |
| SEC-014, jour et convocateur | rendus avec le titre, à l'administratrice seule | fait : contrat (`Titre`), matrice, architecture § 4, ADR 0065, story 1.36. Pas éprouvé |
| SEC-014, homonymes | un avertissement avant d'inscrire, puis une trace | fait : modèle A5, FR-002, contrat (`POST /personnes`), story 1.37. Pas éprouvé |
| SEC-007, fonction d'empreinte | SHA-256 ou plus forte | fait : ADR 0067, architecture § 4. Pas éprouvé |
| SEC-009, SEC-014, écriture corrective et vente corrigée | calcul au serveur, dans l'exercice ouvert ; l'administratrice lit les dates et la pièce, aucun montant | fait : modèle C8 et C19, PRD, contrat, ADR 0070, stories 6.32 et 6.33. Pas éprouvé |
| SEC-019 | annonce dès la première inscription, sept jours, mentions sur l'appel | fait : contrat, C1 et C3 |
| SEC-001, titulaires d'un même lot | la lecture suit le lot, coupée par la vente | fait : contrat, matrice, ADR 0065 |
| SEC-018, second facteur perdu | commande du serveur, aucune route (FR-050) | fait : PRD, architecture § 9 bis, ADR 0069. Textes fixés au [§ 5](#5-ce-que-chaque-test-doit-voir) |
| SEC-020, lecture | `a_inscrire` pour l'administratrice seule ; `PointDeRequete` sans coordonnées | fait : contrat, matrice |
| SEC-020 | confirmation par l'ancienne route d'activation, et courriel à l'ancienne adresse | fait : contrat, architecture § 4. Le lien seul confirme : ni mot de passe, ni session ouverte |
| SEC-018, SEC-020, courriel d'une fiche | à confirmer jusqu'au lien, code récent, motif demandé et non exigé, annonce `courriel_modifie`, effacement à quatre-vingt-dix jours | fait : modèle A5, PRD, contrat (`POST /personnes`), architecture § 4, ADR 0069. Textes fixés au [§ 5](#5-ce-que-chaque-test-doit-voir) |
| SEC-018, SEC-020, accès fermé | commande du serveur, annonce `acces_ferme`, aucune route ; liste à relire dans toutes les ACP, titre clos ou non | fait : PRD, contrat (nature de l'annonce), architecture § 9 bis, ADR 0065 et 0069. Textes fixés au [§ 5](#5-ce-que-chaque-test-doit-voir) |
| SEC-023, SEC-029, lecture en tenant la séance | aucun droit neuf ; une lecture qui finit au PV transmis, composée par une seule fonction | fait : modèle G11 et § 13, PRD, contrat (`x-tenue-de-seance`), architecture § 4, stories 4.5, 4.7, 4.9 et 4.22. Pas éprouvé |
| SEC-015, SEC-023, SEC-024, observations des occupants | table à part ; effacement avec le PV transmis, ou à l'étape de chaque jour ; une sorte de ligne de plus au journal hors de la machine | fait : modèle G21, FR-021, contrat, architecture § 9, ADR 0071, stories 4.22 et 4.23. Moments à confirmer (question 61), garde des sauvegardes à convenir avec Sluis. Pas éprouvé |
| SEC-007, SEC-021, preuve et empreinte d'une demande | un sel par acte, vérification au serveur ; une clé du coffre pour l'empreinte d'une demande, avec sa version ; une opération de plus demandée au coffre | fait : modèle A1, contrat, architecture, ADR 0067. L'ADR attend la signature du PO. Pas éprouvé |
| SEC-001, SEC-014, litige et partie adverse | champs absents pour elle ; litige corrigé jugé sur les deux ; fin sans jugement par le syndic seul ; aucun droit de plus | fait : modèle C15, FR-027, contrat (`x-partie-adverse`), architecture § 4, ADR 0068, stories 4.24, 4.25, 4.26 et 4.32. Pas éprouvé |
| SEC-001, SEC-002, charges d'un procès | lien caché dans les deux sens à la partie adverse et au comptable externe ; « litige_inconnu » sous tout titre qui ne lit pas les litiges | fait : modèle C14 et T9, FR-027 et FR-032, contrat (`x-comptable-externe`), architecture § 4, ADR 0065 et 0068, stories 5.26 à 5.29 et 6.39. Pas éprouvé |
| SEC-014, syndic partie adverse | gestes sur les charges et correction du litige laissés à un autre syndic en fonction, délégués compris | fait : modèle C15, FR-027, contrat (« syndic_partie_adverse », 403 `titre_insuffisant`, sur les litiges et les charges), ADR 0068, stories 4.25 et 5.28. Pas éprouvé |
| SEC-018, litige corrigé | remplacer un litige est le quinzième geste sensible, car il change qui le lit, peut déplacer des charges, et fait courir le dernier mois des votes gardés. Il n'efface rien. L'inscrire, sa fin ou un jugement n'en est pas un | décidé par délégation du PO. Fait : modèle A5 et C15, FR-003, FR-027, contrat, matrice, gate, ADR 0068, stories 4.25, 4.33 et 5.27. Pas éprouvé |
| SEC-007, SEC-009, SEC-015, SEC-023, SEC-024, votes notés et trace de séance | deux tables à part, hors de tout contenu haché ; un terme, calculé par une seule fonction et tenu aussi par la base ; un litige les retient, et le corriger n'efface rien ; aucun lecteur de plus ; trois sortes de lignes de plus au journal | décidé par délégation du PO. Fait : modèle G17, FR-023, FR-024 et FR-045, contrat, matrice, architecture § 9, ADR 0066, 0067 et 0071, stories 4.27 à 4.31 et 4.33 à 4.35. Durées à confirmer (questions 19 et 61). Pas éprouvé |
| SEC-015, SEC-021, SEC-025, clé d'envoi et politique du coffre | rejeu pendant trente jours, puis plus rien n'est gardé ; une clé du coffre par usage, que le serveur ne crée, ne remplace ni ne supprime | décidé par délégation du PO. Fait : FR-005, contrat, architecture § 9, ADR 0067, story 0.13. Politique à poser par Sluis, à convenir. Pas éprouvé |
| SEC-002, décision attaquée | un litige cite les décisions qu'il attaque ; celle d'une autre ACP reçoit la réponse d'une décision inconnue | décidé par délégation du PO. Fait : FR-027, contrat, architecture § 4, ADR 0068, stories 4.11 et 4.25. Pas éprouvé |
| SEC-022, 025, 026 | rien | sans objet |
| SEC-023 | chacun relit son propre vote (`mon_vote`) | fait : contrat, matrice |
| SEC-024 | flux : liste des clés détruites et journal des gestes, gardés à part ; le rejeu porte aussi la fin d'un titre et les accès changés ; une clé de personne détruite vaut effacement | exigence écrite : ADR 0069 et 0071. Délai de garde à convenir avec Sluis ([§ 4](#4-segmentation-des-flux)), puis à prouver |
| SEC-027 | geste sensible nommé en premier dans le courriel groupé | fait : PRD |
| SEC-028 | flux de la commande, du journal et de l'horloge écrits au [§ 4](#4-segmentation-des-flux) | exigence écrite : architecture § 9, ADR 0071. À prouver par Sluis |

## 7. Quatre questions tranchées

Tranchées le 2026-12-24 **par délégation du PO**, chaque fois pour l'option recommandée. Le 2026-12-26, le PO a gardé les deux
[lectures](matrice-des-roles.md#lectures-gardées-par-le-po) ouvertes par B et C. Il a accepté A et D comme base de travail, sans les
valider une à une.

**A. Un délai avant d'utiliser un nouveau compte de l'ACP.** Il retarde un geste du syndic. Règle C1.

| Option | Conséquence |
|---|---|
| Aucun délai | l'annonce peut arriver après les premiers paiements |
| **Sept jours, compte annoncé tout de suite (retenu)** | le temps de réagir. Un vrai changement de banque se prépare une semaine avant. Le premier compte n'attend pas |
| Une seconde personne confirme | plus sûr, mais un droit nouveau, et souvent personne dans une petite ACP |

**B. Chacun relit son propre vote après le PV.** C'est un droit nouveau. Règle G12, en groupe C
(modèle, § 13, question 19).

| Option | Conséquence |
|---|---|
| Personne ne le relit | un vote mal noté ne se voit que sur le papier |
| **Chacun voit le sien, et lui seul (retenu)** | l'absent représenté peut contester dans les délais. C'est aussi une donnée que la personne peut demander [N6] |
| Tous voient tout | contraire à la règle de lecture des votes |

**C. Le conseil voit aussi les annonces à poster.** C'est un droit nouveau. Règle S4.

| Option | Conséquence |
|---|---|
| Le syndic seul | Omar, sans courriel, ne dépend que d'une personne |
| **Le syndic et le conseil (retenu)** | un membre du conseil peut prévenir Omar. Il voit qui n'a pas de courriel, sans voir d'adresse |

**D. Un second facteur pour qui tient la séance sans syndic.** Remarque 14 du Validateur, tranchée après les trois autres,
par délégation du PO. Règles M7, M21.

| Option | Conséquence |
|---|---|
| **Ne pas l'exiger (retenu)** | un copropriétaire peu à l'aise peut sortir son ACP du blocage |
| L'exiger | la personne doit installer une application avant de convoquer, et l'ACP reste sans syndic si elle renonce |

Ce droit ne vaut que pour une assemblée et s'éteint au PV transmis. Il ne donne ni paiement, ni compte, ni adresse. Le PV
signé sur papier fait foi, et Sofia le lit, avec son second facteur et un code récent, avant que le titre de Claire s'ouvre.
Celui qui a déjà un second facteur doit toujours le passer.

## 8. Limites utiles aux ACP

- **Une pièce** : KoproGo en vérifie la forme, jamais le fond. Une personne la lit.
- **Un paiement** : KoproGo ne paie pas. Il se fait à la banque, qui compare le nom et le compte dans la zone euro [N7]. L'appel
  montre donc le nom exact de l'ACP.
- **Celui qui administre le serveur** peut lire ce qu'il affiche (S5).
- **Une ACP de plus de 19 lots** n'est pas mesurée : la 0.1.0 s'arrête là.
- **Un nom écrit dans un PV numérisé** ne s'efface pas seul. Un identifiant qui reste dans un acte après l'effacement
  est encore une donnée personnelle tant qu'on peut le relier à quelqu'un [N8].
- **Ce qui a été téléchargé** ne se reprend pas, même si la pièce est retirée ensuite.
- **Conseils** : lire les annonces, relire son propre vote, et préparer un second facteur, même sans y être tenu.

## 9. Sources

Lues le 2026-12-24. N12 et N13 le 2026-12-27.

| Repère | Source | Ce qu'elle dit |
|---|---|---|
| N1 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), § 3.1.1.2, 3.1.4, 3.2.2 | quinze caractères si le mot de passe est seul, huit avec un second facteur ; liste de refus ; cent échecs de suite au plus ; un code à usage unique ne résiste pas à l'hameçonnage |
| N2 | [actix-web, `ConnectionInfo`](https://docs.rs/actix-web/latest/actix_web/dev/struct.ConnectionInfo.html) | ne pas se fier à `realip_remote_addr` si le client peut écrire l'en-tête |
| N3 | [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238), § 5.2 | un code accepté ne l'est pas deux fois ; une période de décalage au plus |
| N4 | [OWASP, CSV Injection](https://community.owasp.org/attacks/CSV_Injection) | caractères qui lancent une formule. Aucune parade n'est sûre partout : une cellule neutralisée peut redevenir active une fois réenregistrée |
| N5 | [OpenBao, API Transit](https://github.com/openbao/openbao/blob/main/website/content/docs/api/secret/transit.mdx) | `exportable` et `allow_plaintext_backup` valent faux par défaut, et ne se retirent plus une fois posés |
| N6 | [RGPD](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679), articles 15 et 17 | accès, copie et effacement. L'application au vote est notre lecture, en groupe C (modèle, § 13, question 19) |
| N7 | [Règlement (UE) 2024/886](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R0886), article 5 quater | vérification du bénéficiaire, due dans la zone euro depuis le 9 octobre 2025 |
| N8 | [RGPD](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32016R0679), considérant 26 | une donnée pseudonymisée reste une information sur une personne identifiable |
| N9 | [PostgreSQL, Row Security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | clés étrangères et unicité ignorent les politiques de lignes, et peuvent révéler une ligne cachée. Fonde SEC-002 et SEC-006 |
| N10 | [OWASP, Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | même réponse, même durée, jeton à usage unique, adresse du lien jamais tirée de l'en-tête `Host`, `no-referrer`. Fonde SEC-006 et SEC-013 |
| N11 | [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html), § 8 | un UUID n'est jamais un droit d'accès. Le jeton d'un lien n'en est donc pas un |
| N12 | [OWASP, Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Argon2id : 19 Mio de mémoire, deux passages et un fil au moins, ou un réglage équivalent |
| N13 | [OWASP, Device Cookies](https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies) | compter à part les échecs des appareils déjà connectés ; une marque qui échoue trop est traitée comme absente. Notre règle est plus stricte : cent échecs en tout |
