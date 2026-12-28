# État Foyer : KoproGo

> Registre d'état du **nouveau** KoproGo. Tout agent le lit avant d'agir et le met à
> jour à chaque étape. L'ancien produit est sur la branche `legacy` : il n'est ni la
> base ni la référence du nouveau.

- **Porte active** : `nouveau`
- **Parcours** : `pilote/journeys/nouveau-projet.md` (Foyer @ 826bfda)
- **Archétype** : stateful full-stack (défaut annoncé)
- **Niveau CyFun® visé** : Essential (défaut : données personnelles et financières)
- **Substrat d'exécution** : conteneur (Docker)
- **Kit d'origine** : aucun pour l'instant. `kit-actix` proposé (ADR 0064), lu à `dc4aa91`, à poser en phase B
- **Démarré le** : 2026-12-24
- **Dernière mise à jour** : 2026-12-28 (par : agent, session principale)

## En-tête machine

```foyer-etat
portes: nouveau
phase: A
gates-rouges: maquette
rouge-depuis: 2026-12-27
version: —
version-precedente: —
precedente-sur-serveur: —
budget-erreur: —
echeance-vulnerabilite: —
echeance-export: —
echeance-destruction: —
kit-origine: —
```

## Répartition des rôles

| Rôle | Qui | Depuis |
|---|---|---|
| **PO** (tranche, valide sur preuve, signe) | @gilmry | 2026-12-24 |
| **Dev** (exécute, assemble la preuve, ne tranche pas) | agent | 2026-12-24 |
| **Relecteur du droit** | à nommer | — |

## Position courante

- **Phase / étape** : A, conception, étape 5 : validation croisée, à rejouer.
- **En pause depuis le 2026-12-28**, sur décision du PO. La reprise se fait depuis une autre machine : tout est sur la branche
  `story/1046-stories`.
- **Dernière validation** : CONCERNS, sur `09915cfd`. Sa réfutation R10 est corrigée depuis, et cinq décisions du PO sont entrées :
  ces textes ne sont pas relus par le Validateur.
- **L'accord pour le code n'est pas donné.** Il demande un accord écrit du PO, après la validation.
- **La passe sécurité de Foyer est faite** : AppSec ([preuves](docs/conception/preuves-securite.md)), Pentester
  ([essais](docs/conception/tests-intrusion.md)) et Veilleur mutants ([catalogue](tests/mutants/catalogue.toml)), puis tri par
  l'Architecte sécurité. Elle est à compléter pour les trois droits du 2026-12-28. Rien n'est joué : il n'y a pas de code.
- **Durée estimée** : 162,75 jours de travail, 195,3 avec une réserve de 20 %. Le brief disait 38 à 75, avec une alerte à 60. Le PO garde
  tout le périmètre et le livre en [quatre étapes](docs/conception/stories/README.md#estimation).
- **Gate rouge, attendu** : `maquette`. Sa trace est à rejouer, car le contrat et la matrice ont changé.
- **Prochaine action attendue**, dans l'ordre : Architecte sécurité (trois droits neufs, preuves manquantes, comptes), Testing engineer
  (mutants et stories du 28 décembre), preuves à nommer dans cinq stories, puis validation croisée et maquette. L'ADR 0072 et des
  amendements attendent la signature du PO.
- **Rôle à jouer** : `pilote/roles/conception-bmad.md`

## Livrables de la phase A

| Livrable | État |
|---|---|
| [Registre des normes](docs/domaine/normes.md) | rédigé, à relire par un juriste |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | signé le 2026-12-24. Complété ensuite par des règles décidées par délégation, acceptées par le PO comme base de travail le 2026-12-26. Modifié les 27 et 28 décembre sur ses décisions, puis par délégation |
| [Product brief](docs/conception/product-brief.md) | version 2 validée le 2026-12-24 |
| [PRD de la 0.1.0](docs/conception/prd.md) | validé le 2026-12-24. Complété par délégation, accepté par le PO comme base de travail le 2026-12-26. Repris les 27 et 28 décembre d'après le modèle |
| [Contrat d'API](openapi/koprogo.openapi.json) | rédigé, 80 points d'API, accepté par le PO comme base de travail le 2026-12-26. Repris les 27 et 28 décembre d'après le PRD |
| [ADR 0062, ACP souveraine](docs/adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) | signé le 2026-12-24 |
| [ADR 0063, reprise de l'ancien KoproGo](docs/adr/0063-reprise-de-l-ancien-koprogo.md) | signé le 2026-12-24 |
| [Architecture](docs/conception/architecture.md) | texte du 2026-12-24 accepté, modifié depuis par délégation. Modifications acceptées par le PO comme base de travail le 2026-12-26. [Ce que l'accord couvre](docs/conception/architecture.md#ce-que-laccord-du-po-couvre) |
| [Sécurité](docs/conception/securite.md) | proposée le 2026-12-24, complétée par délégation, acceptée par le PO comme base de travail le 2026-12-26. 30 exigences depuis le 2026-12-27 |
| [Preuves de sécurité](docs/conception/preuves-securite.md) | AppSec, repris le 2026-12-28 : 231 preuves nommées pour les 30 exigences, chacune citée par une story. Aucune n'est jouée. Celles des dernières stories restent à y ajouter |
| [Tests d'intrusion](docs/conception/tests-intrusion.md) | Pentester, repris le 2026-12-28 : 65 scénarios, dont 38 avant toute donnée réelle et 27 avant la release. Aucun n'est joué |
| [Catalogue de mutants](tests/mutants/catalogue.toml) | Veilleur mutants, repris le 2026-12-28 : 464 mutants, tous prévus, chacun avec sa story. Aucun n'est joué. Les 52 derniers ne sont pas relus par le Testing engineer |
| [Parcours](docs/conception/parcours.json) | treize, joués par le gate `conception` |
| [ADR 0064 à 0071](docs/adr/README.md) | signés le 2026-12-24, puis amendés par délégation du PO. Amendements acceptés comme base de travail le 2026-12-26. Ceux des 27 et 28 décembre ne le sont pas encore, dont le troisième de l'ADR 0067 et le vingtième de l'ADR 0065 |
| [ADR 0072, mutants déclarés](docs/adr/0072-mutants-declares.md) | proposé le 2026-12-27, réécrit le 2026-12-28, par délégation du PO. À signer. Le catalogue est écrit, pas le gate |
| [Plan de gestion des vulnérabilités](docs/conception/plan-vulnerabilites.md) | proposé le 2026-12-27 : parts de l'architecte, de l'architecte sécurité, d'AppSec, du Pentester et du Veilleur mutants. Reste ce qui se convient avec Sluis et l'ASBL, avant la première recette |
| [Protection des données](docs/conception/protection-des-donnees.md) | proposé par le DPO, accordé au modèle le 2026-12-28 : registre, responsables, projet d'analyse d'impact, information, droits, durées. À valider par un délégué qualifié. Quatorze questions à l'ASBL avant toute donnée réelle |
| [Fiche de conformité](docs/conception/conformite.md) | proposée le 2026-12-27 par le Veilleur réglementaire : textes applicables et à qui, niveau CyFun et pourquoi, calendrier. À valider par un professionnel. Sept choix attendent le PO |
| [Pertinence des tests](docs/conception/pertinence-des-tests.md) | relu le 2026-12-28 par le Testing engineer : CONCERNS, plus rien de bloquant. 88 règles prouvées sur 103, aucune sans test, 13 lues à l'œil, 2 hors de la 0.1.0 |
| [Matrice des rôles](docs/conception/matrice-des-roles.md) | validée le 2026-12-24, mise à jour ensuite. Vingt lectures et cinq précisions gardées par le PO le 2026-12-26. Reprise les 27 et 28 décembre |
| [Epics et stories](docs/conception/stories/README.md) | 202 stories, reprises le 2026-12-28. Pas encore relues par le Validateur |
| [Validation croisée](docs/conception/validation.md) | CONCERNS sur `09915cfd`. À rejouer sur les textes écrits ensuite |
| [Économie circulaire](docs/domaine/economie-circulaire.md), [comptabilité complète](docs/domaine/comptabilite-complete.md) | modélisées pour la suite, hors de la 0.1.0 |
| [Vitrine](https://doc.koprogo.com/vitrine/) | v1 en ligne le 2026-12-24 (PR #1177), v2 le 2026-12-26 (PR #1179) |

## Gates

Phase A : `bash harness/ci.sh` joue `secrets`, `conception` (contrat, traçabilité,
stories, matrice des rôles, parcours, calculs des exemples, montants des documents, liens) et `maquette`
(couverture de la maquette v2). Les trois sont obligatoires. Les gates du code arrivent avec le kit, en phase B.

## Cible de déploiement

- **Cible** : pas encore demandée. Sluis portera l'infrastructure.

## Arbitrages

### 🔴 En attente

- **Point** : passer au code.
  - **Question** : accord écrit. La [validation](docs/conception/validation.md) est à rejouer d'abord. Avec elle viendra où
    compiler le code et jouer les mutants.

- **Point** : [ADR 0072](docs/adr/0072-mutants-declares.md), mutants déclarés.
  - **Question** : le signer, le changer ou le refuser. Il est proposé.

- **Point** : qui relit les règles du deuxième groupe (voir « Avis sur les règles », plus bas).
  - **Question** : un syndic professionnel ou un comptable du pilote, à nommer. Avant l'usage réel de ces règles.

- **Point** : branches de l'ancien produit et publication du site.
  - **Question** : à montrer sur liste, accord séparé.

### ✅ Tranchés

| Point | Décision | Par | Le |
|---|---|---|---|
| Départ | Tout recommencer avec Foyer, porte `nouveau`, en gardant l'historique Git | @gilmry | 2026-12-24 |
| Souveraineté | L'ACP est la seule frontière. Ni organisation, ni SaaS | @gilmry | 2026-12-24 |
| Première release | Entièrement neuve, sans regarder l'ancien code | @gilmry | 2026-12-24 |
| Ancien code | Consulté issue par issue, à partir de la deuxième release | @gilmry | 2026-12-24 |
| Infrastructure | Hors du produit, gérée par Sluis | @gilmry | 2026-12-24 |
| Écosystème | KoproGo utilise Foyer, Sluis et Kongruenz | @gilmry | 2026-12-24 |
| Brief version 1, puis version 2 | Validés | @gilmry | 2026-12-24 |
| PRD de la 0.1.0 | Validé | @gilmry | 2026-12-24 |
| Comptable du cabinet | Il encode librement. Valider ou payer demande l'accord de l'assemblée | @gilmry | 2026-12-24 |
| Publics | 0.1.0 : moins de vingt lots, minimum légal, petite comptabilité simplifiée. 0.2.0 : vingt lots et plus, module comptable à elles | @gilmry | 2026-12-24 |
| Syndics | Bénévoles et professionnels, mêmes règles. Le bénévole est défrayé, assuré, déclaré à la BCE | @gilmry | 2026-12-24 |
| BCE | L'ACP y est inscrite et l'on sait qui y est déclaré syndic | @gilmry | 2026-12-24 |
| Passage en `legacy` | Plan accepté. Branche et étiquette poussées | @gilmry | 2026-12-24 |
| Bascule de `main` | PR #1174 fusionnée, `Gates` seul contrôle obligatoire | @gilmry | 2026-12-24 |
| PR et issues de l'ancien produit | 12 PR fermées. 202 issues étiquetées `legacy` et fermées. #1046 et #1175 restent ouvertes | @gilmry | 2026-12-24 |
| Séance sans syndic | La personne qui a convoqué la tient, pour cette seule assemblée (M21) | @gilmry | 2026-12-24 |
| Contrat d'API | Secret du second facteur montré une fois, nouveau lien par courriel (ADR 0068) | @gilmry | 2026-12-24 |
| Trois droits précisés | Lecture du comptable externe (T9), point et requête aux copropriétaires (G23), rapport de contrôle jamais du syndic (M22) | @gilmry | 2026-12-24 |
| Choix difficiles à défaire | ADR 0066 (actes immuables), 0067 (preuve signée) et 0069 (identité, une clé par personne) signés | @gilmry | 2026-12-24 |
| Matrice des rôles | Validée, avec deux corrections du contrat et quatre droits (M20, B3, C18, T9, S6) | @gilmry | 2026-12-24 |
| D1 à D14 | Toutes les recommandations de la [validation](docs/conception/validation.md) sont suivies | @gilmry | 2026-12-24 |
| Trois droits | L'administratrice confirme une délégation, et lit l'acte de vente à confirmer. Un copropriétaire dépose sa requête signée | @gilmry | 2026-12-24 |
| Modèle de domaine, architecture, ADR 0062 à 0071 | Signés. La TVA et les points de droit restent à confirmer par un comptable et un juriste | @gilmry | 2026-12-24 |
| Qui prépare ne confirme pas (T10) | Gardé | @gilmry | 2026-12-26 |
| Délai de quinze jours d'un nouveau syndic avant un constat (C8) | Supprimé. Les quinze jours de la loi restent | @gilmry | 2026-12-26 |
| [Vingt lectures](docs/conception/matrice-des-roles.md#lectures-gardées-par-le-po) et [cinq précisions](docs/conception/matrice-des-roles.md#précisions-de-lectures-gardées-par-le-po) | Gardées. Quatre à confirmer par un juriste | @gilmry | 2026-12-26 |
| Relevés bancaires lus par le conseil, le commissaire et le comptable externe | Gardé, à confirmer par un comptable et un juriste | @gilmry | 2026-12-26 |
| Exercice clos jamais rouvert, reprise figée (C8, C19) | Gardé, à confirmer par un comptable | @gilmry | 2026-12-26 |
| Remboursement d'un avoir (C19) | Gardé | @gilmry | 2026-12-26 |
| Commande du serveur (S5), effacement d'une pièce compris | Gardée. L'effacement est à confirmer par un juriste | @gilmry | 2026-12-26 |
| Prévenir le vendeur dès le constat d'une vente | Non. Il est prévenu à la confirmation | @gilmry | 2026-12-26 |
| Autres choix faits par délégation | Acceptés comme base de travail, sous réserve du juriste et du comptable avant toute donnée réelle. Le code demande un accord séparé | @gilmry | 2026-12-26 |
| Cinq choix venus ensuite : mandataire d'un lot (B3), représentant d'une société (T8), mandat de syndic échu (M2), titre pour soi (S3), fiche effacée définitive (A5) | Acceptés comme base de travail, sous réserve du juriste. Le choix sur le mandat échu (M2) est remplacé plus bas | @gilmry | 2026-12-27 |
| Avis sur les règles | La relecture obligatoire par un juriste et un comptable avant toute donnée réelle est remplacée par un tri. **Usages du métier** : les utilisateurs les remontent pendant le pilote. **Ce qui peut faire annuler une assemblée ou un acte** : un syndic professionnel ou un comptable du pilote relit avant usage réel, un juriste seulement s'il reste un doute. **Effacement, durées de garde, hébergement** : l'ASBL, avant toute donnée réelle. Là où un document dit encore « à confirmer par un juriste » ou « par un comptable », ce tri s'applique | @gilmry | 2026-12-27 |
| Une aide à la conformité, sans garantie | Trois niveaux : l'outil bloque, avertit ou aide | @gilmry | 2026-12-27 |
| Mandat de syndic échu (M2, M3) | Plus aucun pouvoir, sauf remettre le dossier. Une alerte part avant. Aucun paiement, même urgent. Remplace D10 et une partie de D5 | @gilmry | 2026-12-27 |
| Assemblée qui tombe après l'échéance | Aucun droit nouveau | @gilmry | 2026-12-27 |
| Erreur sur un exercice clos (C8, C19, B2) | Écriture corrective dans l'exercice ouvert. L'exercice clos ne se rouvre pas | @gilmry | 2026-12-27 |
| Lecture du dossier par un syndic sortant : échu, révoqué ou démissionnaire (M3) | 90 jours après la fin de son mandat, pas au-delà. Déclarer la remise reste toujours possible | @gilmry | 2026-12-27 |
| Effacement demandé par un syndic sortant : mandat échu, révoqué ou démissionnaire (A5) | Attend la remise du dossier. À confirmer par l'ASBL avant toute donnée réelle | @gilmry | 2026-12-27 |
| KoproGo ne bloque rien, il obéit | Cinq cas de refus seulement : agir sans titre ; modifier un acte validé ; données personnelles ; saisie impossible ; protéger les comptes, l'argent et le service. Partout ailleurs, il avertit une fois, garde la trace et exécute. Remplace les trois niveaux | @gilmry | 2026-12-27 |
| Syndic élu « selon le PV » ou sans quorum | Il reçoit son titre, avec avertissement et seconde administratrice. Une telle décision peut aussi mettre fin au mandat du syndic en place, jamais à celui d'un syndic nommé par un juge | @gilmry | 2026-12-27 |
| Périmètre de la 0.1.0 | Tout est gardé, livré en quatre étapes. Ce n'est pas l'accord pour le code | @gilmry | 2026-12-28 |
| Trace des corrections de séance (D11, G17) | S'efface en même temps que les votes notés | @gilmry | 2026-12-28 |
| Lettre de démission et acte de décès (T10, S1) | La seconde administratrice lit cette pièce jusqu'à sa confirmation, avec trace | @gilmry | 2026-12-28 |
| Plafond de dépannages | Non. Les règles du dépannage ne changent pas | @gilmry | 2026-12-28 |
| Devis unique sans motif (C12) | S'inscrit après un avertissement, avec « motif non donné ». Remplace une partie de D14 | @gilmry | 2026-12-28 |
| PV signé d'une séance convoquée sans syndic (M21) | Le syndic en fonction le dépose quand la personne qui a convoqué ne le peut plus, sans lire aucun vote | @gilmry | 2026-12-28 |
| Jugement inscrit par un syndic partie au procès (C15) | Sans effet avant l'accord d'une administratrice qui lit ce jugement | @gilmry | 2026-12-28 |

### 🟡 Tranchés par délégation du PO

Le PO a délégué ces choix. Il les a acceptés comme base de travail le 2026-12-26, sans les valider un à un, sauf les
lectures, qu'il a gardées. Cinq autres sont venus après, de « Mandataire d'un lot » à « Fiche effacée » : il les a acceptés de même le
2026-12-27. Ceux marqués « 27/12 » sont venus ensuite, et il ne les a pas encore vus un à un. Il peut revenir sur chacun.

| Point | Choix | À confirmer par |
|---|---|---|
| Argent reçu pour autre chose qu'une part | encaissé sans lot, avec le payeur et la nature | un comptable |
| Paiement partiel (27/12) | la dette que la personne choisit ; sans choix, la dette échue la plus ancienne, le roulement avant la réserve (C19) | un comptable |
| Origine de chaque mouvement | gardée et exportée | — |
| Dette de reprise, avoir, vendeur après l'acte, appel renvoyé | voir l'[ADR 0070](docs/adr/0070-petite-comptabilite-derriere-un-port.md) | un comptable |
| Nouveau compte de l'ACP | sert après sept jours, sauf le premier ; annonce immédiate | — |
| Convoquer sans syndic | lire les noms ; après l'envoi, l'adresse des seules personnes à qui poster un recommandé | un juriste |
| Avoir rendu | pièce fermée, sauf à qui rembourse et à la personne ; annonce sans montant | un comptable |
| Ancien copropriétaire | lire son seul décompte, arrêté à la vente | — |
| Qui peut seulement encoder | lire les comptes | — |
| Son propre vote après le PV | chacun relit le sien | un juriste |
| Annonces à poster | vues aussi par le conseil | — |
| Brouillon, décision antérieure, point du conseil, fin de lecture d'une pièce | A2, A8, G23, S1 du modèle | — |
| Sécurité | quinze caractères, code récent, une clé par pièce ([ADR 0069](docs/adr/0069-identite-et-donnees-personnelles.md)) | — |
| Mandataire d'un lot (B3) | sa désignation retient l'effacement, et finit seule dans trois cas | un juriste |
| Représenter une société dans un titre | retient l'effacement et compte pour les annonces (T8) | un juriste |
| Titre pour soi (S3) | l'administratrice n'en inscrit ni n'en confirme aucun, même comme représentante d'une société | — |
| Fiche effacée (A5) | définitif : elle ne reçoit plus rien, et qui revient a une fiche neuve | un juriste |
| Alerte de fin de mandat (27/12) | 90 jours avant le dernier jour ; la convocation montre la date de fin du mandat (M2) | — |
| Avertissements (27/12) | 22 actes, liste fermée, avec une trace gardée avec l'acte | — |
| Écriture corrective (27/12) | qui la prépare et la confirme, son calcul, ses effets, la correction d'une vente confirmée (C8, C19, B2) | un comptable |
| Bulletin blanc ou nul (27/12) | noté à part de l'abstention, et le PV ne nomme personne pour lui (G10) | — |
| Syndic sortant, détail (27/12) | au-delà des 90 jours, la seule liste de ce qui manque ; un syndic reconduit n'a rien à remettre (M3) | — |
| Syndic nommé par une assemblée (27/12) | son jour et qui l'a convoquée, dits et lus avant d'inscrire ; un seul titre par décision (T10) | — |
| Homonymes (27/12) | montrés avant d'inscrire, avec une trace sans nom (A5) | — |
| PV corrigé avant la signature (27/12) | rédigé et signé de nouveau (G17) | un juriste, si un signataire est parti |
| Vente confirmée puis corrigée (27/12) | l'administratrice la lit sans aucun montant (C8, S1) | — |
| Appareil reconnu, limites d'essais (27/12) | [sécurité, § 5](docs/conception/securite.md#5-ce-que-chaque-test-doit-voir) | — |
| Place des pièces (27/12) | une part par personne, et une réserve pour le syndic en fonction et qui tient une séance | — |
| Ouverture d'un accès (27/12) | le moment où le compte s'ouvre ; la liste donnée à une fermeture part de là (S5) | — |
| Fin d'un mandat de syndic avant son terme (28/12) | préparée et confirmée à deux, quel que soit le motif (T10) | — |
| Fin des bulletins et de la trace de séance (28/12) | cinq mois après l'assemblée en règle générale ; un litige sur une décision les retient (G17) | l'ASBL |
| Litiges (28/12) | corrigés par remplacement ; le syndic partie adverse inscrit, mais ne remplace ni ne lie (C14, C15) | un juriste |
| Séance convoquée sans syndic (28/12) | qui l'a convoquée la tient jusqu'au PV transmis, même si un syndic entre en fonction (M21) | — |
| Mutants (28/12) | sur une PR, GitHub vérifie la forme ; ceux de la story se jouent sur un poste ; tous avant une version (ADR 0072) | — |

## Journal

- 2026-12-24 : porte `nouveau` ouverte, normes relues à la source, brief rédigé.
- 2026-12-24 : loi relue article par article, règles ajoutées au modèle. Brief version 2,
  PRD et contrat d'API rédigés. Contrat ramené de 84 à 80 points d'API.
- 2026-12-24 : ancien code mis à l'abri sur `legacy`. Branche de départ préparée : documents
  validés, ADR de reprise, enseignement, feuille de route, gates de conception.
- 2026-12-24 : `main` basculée, enseignement publié (#1175), fermeture des anciennes issues
  lancée. Architecture et ADR 0064 à 0071 rédigés.
- 2026-12-24 : modèle, architecture et ADR 0062 à 0071 signés. Étape 4 ouverte.
- 2026-12-24 : epics et stories rédigées. Matrice des rôles ajoutée à la demande du PO.
- 2026-12-24 : validation croisée FAIL. Le PO accepte D1 à D14 et trois droits, et délègue les
  choix techniques.
- 2026-12-24 : vitrine v1 en ligne. Économie circulaire et comptabilité complète modélisées pour
  la suite.
- 2026-12-24 : modèle, PRD, contrat, matrice, architecture, ADR et sécurité repris. Il reste les
  stories, puis la revalidation.
- 2026-12-24 : stories reprises, 61 devenues 70 par découpe. Il reste la revalidation, puis
  l'accord du PO.
- 2026-12-24 : validation croisée rejouée sur `3b30a7a2`, CONCERNS. Modèle, PRD et contrat corrigés, puis gate,
  matrice, architecture et ADR. Il reste la sécurité, les stories et une relecture ciblée.
- 2026-12-24 : sécurité, puis stories reprises : 70 devenues 78. Le gate `conception` est vert. Il
  reste la relecture ciblée, puis l'accord du PO.
- 2026-12-25 : courriel et adresse d'une fiche, accès fermé, administratrices et restauration : modèle, PRD,
  contrat, architecture, sécurité, puis stories, 78 devenues 82. Il reste la relecture ciblée, puis l'accord du PO.
- 2026-12-25 : validation croisée rejouée sur `5b1d113c`, CONCERNS. Les cinq réfutations d'avant sont fermées, une
  nouvelle est ouverte : R6, une vente confirmée après la clôture de son exercice.
- 2026-12-25 : R6 corrigée dans le modèle, le PRD, le contrat et l'architecture, puis dans les stories, 82 devenues 90.
  Il reste la validation limitée à R6, puis l'accord du PO.
- 2026-12-25 : validation limitée sur `b5d5b400`, CONCERNS, 97 sur 100. R6 est fermée. R7 est ouverte : une erreur sur les
  premiers titulaires d'un lot ne se corrige pas.
- 2026-12-25 : R7 et la suite corrigées dans le modèle, le PRD et le contrat, puis dans les stories, 90 devenues 112. Il
  reste la maquette de tous les écrans, puis la validation complète et l'accord du PO.
- 2026-12-25 : maquette v2 de tous les écrans, puis passe commune : retours des écrans portés dans le modèle, le PRD, le
  contrat, l'architecture et la sécurité, puis dans les stories, 112 devenues 120. Il reste à ajuster la maquette, puis la
  validation complète et l'accord du PO.
- 2026-12-26 : maquette v2 ajustée et mise en ligne. Validation complète sur `9fe26224` : PASS, 98 sur 100, aucune
  réfutation. Ses six remarques sont corrigées. Il reste leur relecture, puis celle du PO et son accord.
- 2026-12-26 : validation croisée rejouée sur `6c0693bb` : PASS, 97 sur 100, aucune réfutation, sept remarques. Il reste la
  relecture du PO et son accord.
- 2026-12-26 : le PO répond aux points ouverts. Le délai d'un nouveau syndic est supprimé, le reste est gardé. Modèle, PRD,
  contrat, matrice, architecture, ADR, sécurité et stories repris : 6.22 retirée, 6.30 créée, 120 stories. Il reste la
  maquette, la validation complète et l'accord du PO.
- 2026-12-26 : maquette ajustée, validation croisée complète sur `acbe7fef` : PASS, 99 sur 100, aucune réfutation, dix
  remarques. Il reste la réponse du PO sur quatre choix et son accord.
- 2026-12-26 : après cette validation, ordre des titulaires, fiche effacée et sessions sous verrou écrits par délégation.
  120 stories deviennent 132. Il reste la maquette, la relecture ciblée, la réponse du PO sur cinq choix et son accord.
- 2026-12-26 : maquette ajustée. Relecture ciblée sur `6d267a14` : CONCERNS, 96 sur 100, une réfutation. L'architecture est
  corrigée, et le gate contrôle les verrous de chaque route qui écrit. Il reste la sécurité, les stories et la relecture.
- 2026-12-26 : réfutation fermée. Relecture ciblée sur `fd08707e` : PASS, 98 sur 100, aucune réfutation. Il reste la réponse
  du PO sur cinq choix et son accord.
- 2026-12-27 : le PO accepte les cinq choix comme base de travail, sous réserve du juriste. Il reste son accord pour le code.
- 2026-12-27 : le PO remplace la relecture par un juriste et un comptable par un tri des questions en trois groupes.
- 2026-12-27 : le PO décide les trois niveaux, le blocage du syndic échu, l'écriture corrective et l'attente de la remise. Modèle,
  puis PRD, brief et matrice repris. Il reste les autres documents, la passe sécurité et la validation à rejouer.
- 2026-12-27 : passe sécurité complétée par AppSec, le Pentester et le Veilleur mutants, puis triée : 30 exigences. Le PO décide que
  tout syndic sortant lit le dossier 90 jours. Modèle, PRD, matrice et registre des normes repris. Il reste le contrat,
  l'architecture, les stories, la maquette, la validation et l'accord pour le code.
- 2026-12-27 : le PO décide que KoproGo avertit au lieu de bloquer, sauf cinq cas. Tous les documents repris. Validation croisée sur
  `169e4f1c` : CONCERNS.
- 2026-12-28 : remarques reprises par chaque rôle. Fin d'un mandat, litiges, fin des votes notés et séance sans syndic réécrits. 192 stories,
  231 preuves, 65 scénarios d'intrusion, 362 mutants. Il reste la validation, la maquette, puis l'accord du PO.
- 2026-12-28 : validation croisée sur `09915cfd` : CONCERNS, réfutation R10, corrigée ensuite. Le PO garde tout le périmètre et rend cinq décisions
  sur les règles. Modèle, PRD, matrice, contrat, stories, mutants et protection des données repris : 202 stories, 464 mutants. Travaux en
  pause avant la passe de l'Architecte sécurité.
