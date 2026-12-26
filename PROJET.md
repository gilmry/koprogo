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
- **Dernière mise à jour** : 2026-12-26 (par : agent, coordination de la phase A)

## En-tête machine

```foyer-etat
portes: nouveau
phase: A
gates-rouges: aucun
rouge-depuis: —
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

- **Phase / étape** : A, conception. Étape 5, validation croisée. La dernière écrite est PASS, 97 sur 100, sur `6c0693bb`,
  sans réfutation. Les six remarques d'avant sont fermées. Sept nouvelles, aucune ne bloque.
- **Fait depuis** : maquette v2 de tous les écrans, ajustée aux 120 stories et mise en ligne dans la vitrine. L'architecture, les
  ADR, la sécurité et la matrice disent ce que l'accord du PO couvre, et ce qui reste à relire.
- **Prochaine action attendue** : relire les points ouverts (PO). Aucun code avant son accord écrit.
- **Rôle à jouer** : `pilote/roles/conception-bmad.md`

## Livrables de la phase A

| Livrable | État |
|---|---|
| [Registre des normes](docs/domaine/normes.md) | rédigé, à relire par un juriste |
| [Modèle de domaine](docs/domaine/modele-de-domaine.md) | signé le 2026-12-24. Complété après D1 à D14, puis par des règles décidées par délégation, à relire par le PO, un juriste et un comptable |
| [Product brief](docs/conception/product-brief.md) | version 2 validée le 2026-12-24 |
| [PRD de la 0.1.0](docs/conception/prd.md) | validé le 2026-12-24. Complété après D1 à D14, puis par délégation, à relire par le PO |
| [Contrat d'API](openapi/koprogo.openapi.json) | rédigé, 80 points d'API, suit le PRD, à relire par le PO avec lui |
| [ADR 0062, ACP souveraine](docs/adr/0062-acp-souveraine-acces-par-qualite-ou-mandat.md) | signé le 2026-12-24 |
| [ADR 0063, reprise de l'ancien KoproGo](docs/adr/0063-reprise-de-l-ancien-koprogo.md) | signé le 2026-12-24 |
| [Architecture](docs/conception/architecture.md) | texte du 2026-12-24 accepté, modifié depuis par délégation. [Sections à relire par le PO](docs/conception/architecture.md#ce-que-laccord-du-po-couvre) |
| [Sécurité](docs/conception/securite.md) | proposée le 2026-12-24, complétée par délégation, 28 exigences, à relire par le PO |
| [Parcours](docs/conception/parcours.json) | douze, joués par le gate `conception` |
| [ADR 0064 à 0071](docs/adr/README.md) | signés le 2026-12-24, puis amendés par délégation du PO, sauf 0067 |
| Plan de gestion des vulnérabilités | à faire avant la première recette |
| [Matrice des rôles](docs/conception/matrice-des-roles.md) | validée le 2026-12-24, mise à jour ensuite. Vingt lectures et cinq précisions à relire par le PO |
| [Epics et stories](docs/conception/stories/README.md) | 120 stories, reprises le 2026-12-25, relues par le Validateur, à accepter par le PO |
| [Validation croisée](docs/conception/validation.md) | PASS le 2026-12-26, 97 sur 100, sur `6c0693bb`. Sept remarques, aucune ne bloque |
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

- **Point** : vingt lectures ouvertes par délégation du PO, et
  [cinq précisions](docs/conception/matrice-des-roles.md#précisions-de-lectures-à-relire-par-le-po).
  - **Question** : les garder ?
    La [liste](docs/conception/matrice-des-roles.md#lectures-à-relire-par-le-po) dit ce que
    change un non.

- **Point** : règles ajoutées par délégation au modèle, au PRD et au contrat depuis l'accord du 2026-12-24.
  - **Question** : les accepter ? Dans le modèle et le PRD, elles portent « décidé par délégation du PO ». La
    [validation](docs/conception/validation.md) dit lesquelles relire d'abord.

- **Point** : architecture, sécurité et ADR 0064, 0065, 0066, 0068 à 0071, modifiés depuis l'accord du 2026-12-24.
  - **Question** : accepter ces changements ? La
    [liste](docs/conception/architecture.md#ce-que-laccord-du-po-couvre) les donne section par section.

- **Point** : passer au code.
  - **Question** : accord écrit, après la relecture demandée par la [validation](docs/conception/validation.md).

- **Point** : effacer une seule pièce. Une commande de l'exploitant le fait (story 1.21), décidée par délégation du PO.
  - **Question** : à relire par le PO après l'avis du juriste, avant la première donnée réelle.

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

### 🟡 Tranchés par délégation du PO

Le PO a délégué ces choix. Il ne les a pas validés un à un, et peut revenir sur chacun.

| Point | Choix | À confirmer par |
|---|---|---|
| Argent reçu pour autre chose qu'une part | encaissé sans lot, avec le payeur et la nature | un comptable |
| Paiement partiel | la dette la plus ancienne, le roulement avant la réserve | un comptable |
| Origine de chaque mouvement | gardée et exportée | — |
| Dette de reprise, avoir, vendeur après l'acte, appel renvoyé | voir l'[ADR 0070](docs/adr/0070-petite-comptabilite-derriere-un-port.md) | un comptable |
| Nouveau compte de l'ACP | sert après sept jours, sauf le premier ; annonce immédiate | — |
| Convoquer sans syndic | lire les noms ; après l'envoi, l'adresse des seules personnes à qui poster un recommandé | le PO, le juriste |
| Avoir rendu | pièce fermée, sauf à qui rembourse et à la personne ; annonce sans montant | le PO, un comptable |
| Ancien copropriétaire | lire son seul décompte, arrêté à la vente | le PO |
| Qui peut seulement encoder | lire les comptes | le PO |
| Son propre vote après le PV | chacun relit le sien | le PO, le juriste |
| Annonces à poster | vues aussi par le conseil | le PO |
| Brouillon, décision antérieure, point du conseil, fin de lecture d'une pièce | A2, A8, G23, S1 du modèle | — |
| Sécurité | quinze caractères, code récent, une clé par pièce ([ADR 0069](docs/adr/0069-identite-et-donnees-personnelles.md)) | — |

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
