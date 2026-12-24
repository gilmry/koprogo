---
livrable: WBS (Foyer, rôle pilotage)
projet: KoproGo
jalon: v0.1.0
revision: r6
date: "2026-12-23"
base: feature/dev à 9576ef44
signature_humaine:
  date: null
  nom: null
  etat: NON SIGNÉ, en attente du PO
---

# WBS v0.1.0 — seule vérité courante

Le découpage du travail jusqu'au tag, par capacité. Il remplace la
[révision r5](archive/WBS_v0_1_0_r5.md) du 2026-10-20, qui classait par
provenance et ignorait 95 des 202 issues ouvertes ce jour-là.

**D'où il vient.** Le [backlog signé](BACKLOG_STRUCTURE_v0_1_0.md) donne les
capacités et les tailles ; la revue des personas du 2026-12-22, ses constats ;
la [relecture du 2026-12-23](maury/release-0.1.0/paquets-relecture.json), les
paquets `REL` et `REC`. Le [Gantt](GANTT_PASSES_v0_1_0.md) donne
l'ordre et les créneaux.

**La méthode.** Gabarits BMAD et personas de Foyer `826bfda`. Le projet BMAD
d'origine a publié sa v7.3.0 le 2026-12-23. Il n'est pas installé : Foyer tient
déjà ces rôles, et deux méthodes feraient deux registres. Trois idées en sont
reprises : relier chaque capacité à son exigence et à son lot (v7.2), garder le
même identifiant du besoin à la preuve (v7.2), écrire « non vérifié » quand un
contrôle n'a pas tourné (v7.3).

**Le tenir à jour.** `python3 scripts/wbs-capacites.py && python3
scripts/inventaire-wbs.py`. Les deux échouent si une issue ouverte n'est pas
classée.

<!-- WBS:DEBUT — engendré par scripts/wbs-capacites.py, ne pas éditer à la main -->

## 1. Vue d'ensemble

**313 paquets de travail** : 203 issues ouvertes, 86 constats de la revue des personas et du rétrofit, 24 paquets ajoutés par la relecture du 2026-12-23.

| Lot | Contenu | Paquets | Prêts | Jours | Tours | Sortie |
|---|---|---:|---:|---:|---:|---|
| **0** | Reprendre le cadrage | 14 | 0 | 1.25 | 5 | Les corrections sont faites et le PO signe les stories du lot 1. |
| **1** | Le filet | 43 | 37 | 29.00 | 116 | `harness/ci.sh` est vert sur le commit, et Actions tourne. |
| **2** | Protéger la donnée d'autrui | 62 | 1 | 39.25 | 157 | Les invariants 1 et 2 ont un test qui rougit ; une restauration a réussi. |
| **3** | L'ACP au centre | 31 | 4 | 22.25 | 89 | Une ACP change de syndic sans perte, et l'ancien ne voit plus rien. |
| **4** | L'assemblée et les comptes | 34 | 4 | 26.00 | 104 | Une AG va de la convocation au PV ; les quotes-parts tombent au centime. |
| **5** | Écrans, communauté, parcours filmés | 89 | 52 | 68.00 | 272 | Les six parcours du PRD sont filmés, sans scénario rouge. |
| **6** | Dire vrai et trouver un pilote | 18 | 0 | 11.00 | 44 | Aucune affirmation publique sans source ; une ACP pilote nommée. |
| **7** | Recevoir et taguer | 6 | 0 | 4.50 | 18 | Aucun no-go ouvert, revue humaine signée, tag posé par le PO. |
| **8** | Longue portée, après le tag | 16 | 0 | non chiffré | — | Chaque issue a son brief. Ce lot ne retient pas le tag (A1). |
| | **Total** | **313** | **98** | **201.25** | **805** | |

- **Déjà au backlog signé** : 191.75 jours. **Ajoutés ici, non signés** : 9.50 jours.
- **À retrancher sans doute** : 29 issues marquées « à fermer ? », soit 14.50 jours. Le PO ferme, sur preuve.
- Les jours mesurent le temps du superviseur (S 0,5 · M 0,75 · L 1), les tours le coût des agents. Première passe. Un premier coût réel, mesuré en septembre, est au [Gantt](GANTT_PASSES_v0_1_0.md). Le temps des gardiens et du pentester **n'est pas compté** : il n'a jamais été mesuré.

**Enchaînement.** 0 → 1 → 2 → 3 → 4 → 5 → 7 → 8. Le lot 6 avance en parallèle dès la fin du lot 0. Dans le lot 1 : EXP-14, puis le reste du bloc A, puis RET-01. C9.6 passe avant le lot 3, dont les migrations ne se défont pas.

## 2. Décisions du PO

| # | Question | Proposition | Bloque |
|---|---|---|---|
| D1 | Quand accepter une donnée réelle ? | **Tranché le 2026-12-23** : fin du lot 4 (A12) | — |
| D2 | Réactiver GitHub Actions (EXP-01, A2) | **Fait le 2026-12-23**, contrôles seulement | — |
| D3 | Signer les 34 stories du lot 1 | **Signées le 2026-12-23**, toutes | — |
| D4 | Avancer la recherche du pilote | **Tranché le 2026-12-23** : dès maintenant (A13) | — |
| D5 | Fusionner foyer#123 : pentester à chaque story, chasse avant livraison | Après deux corrections : le rôle qui livre ignore la phase R, et le test par story n'est pas borné | lots 2 et 7 |
| D6 | Quorum à 50 % (A11) | **Tranché le 2026-12-23** : plus de la moitié des personnes et au moins la moitié des quotités | — |
| D7 | Base légale de l'identité partagée (A10) | Avis qualifié, demande du PO à envoyer | donnée réelle |
| D8 | Quand redéployer la démo ? | **Suspendu le 2026-12-23** : après EXP-02, EXP-03, les failles d'accès de #1173 et le changement du mot de passe superadmin | démo |

## 3. Où chaque promesse est prouvée

| Invariant du brief | Capacités | Lot |
|---|---|---|
| 1. Un identifiant reçu ne donne jamais accès hors périmètre | C4.1, C4.7 | 2, puis 3 |
| 2. Le rôle décide du geste | C4.1, REL-15 | 2 |
| 3. Montants, quotités et quorum calculés par le serveur | C1.1, C2.5 | 4 |
| 4. Un transfert d'ACP ne perd rien | C1.7 | 3 |
| 5. La somme des quotes-parts égale l'appel | C2.5 (TST-08) | 4 |

## 4. Qui tient, qui relit

Personas de `.foyer`, appelables par les agents `foyer-*` de `.claude/agents/`. Celui qui tient n'est jamais celui qui relit. Le product owner relit `@happy` partout et décide seul des points irréversibles.

| Persona | Tient | Relit |
|---|---|---|
| analyste | C14.3, C14.4 | — |
| appsec | — | C9.3, C4.1, C4.8, C4.9, C12.1, C1.7, C4.7, C4.2, C1.1, C2.6, C1.2, C1.5, C1.6, C3.1, C4.4 |
| architecte | C14.2, REL-16 | — |
| architecte-securite | REL-03, REL-12, REL-15 | C4.1, C4.8, C4.9, C9.6, C1.7, C4.6, C4.7, C10.1, C3.2, C3.3, C9.1, C9.4, C14.3 |
| chasseur-de-failles *(foyer#123)* | REC-02 | — |
| chef-de-projet | C7.3, C9.5, REL-10, REL-13 | — |
| chercheur-ux | C2.6, C5.1, C1.6, C5.3, C6.1, REC-04 | C4.9, C4.2, C4.4, C8.1, C8.2, C13.2, C14.2 |
| csi-engineer | C9.4 | C7.3, C7.2, C8.4 |
| dpo | C12.1, C12.2 | C4.8, C4.6, C14.3 |
| estimateur-capacite-cout | REL-09 | C14.1 |
| growth-engineer | — | C13.2 |
| juriste-contrats | — | C12.2, C13.1 |
| lead-developer | C4.1, C4.8, C4.9, C1.7, C4.6, C4.7, C4.2, C1.1, C1.3, C2.4, C2.5, C1.2, C1.4, C1.5, C2.3, C3.1, C3.2, C3.3, C4.4, C4.5 | — |
| mainteneur-securite | C9.3, REL-02 | — |
| platform-engineer | C7.4, C7.1, C9.6, C9.1, C9.2, C14.1, REL-14, REC-01, REC-03 | C9.5 |
| product-manager | C10.1, REL-01, REL-05 | — |
| scrum-master | REL-07 | — |
| stratege-produit-marche | C13.1, C13.2 | C14.4 |
| support-engineer | C8.4 | — |
| testeur-exploratoire | C8.1, C8.2, C8.3 | C5.2, C5.1, C1.6, C3.1, C5.3 |
| testing-engineer | C5.2, C7.2, REL-04, REL-06, REL-08, REL-17, REL-18, REL-19, REC-05 | C7.4, C7.1, C12.1, C1.1, C1.3, C1.8, C2.4, C2.5, C2.6, C1.2, C1.4, C1.5, C2.3, C3.2, C3.3, C4.5, C6.1, C8.3, C9.2 |
| validateur | REL-11 | — |
| veilleur-mutants | — | C7.4, C2.5 |
| veilleur-reglementaire | C1.8 | C1.7, C1.1, C1.3, C2.4, C2.5, C1.2, C1.4, C1.5, C2.3, C12.2 |
| pentester *(foyer#123)* | — | 115 paquets des 23 capacités exposées, au sixième temps de la story |

## 5. Les paquets, lot par lot

État : **prête** (les huit éléments BMAD sont présents, contrôle de forme), **à écrire**, **à signer** (ajouté par la relecture), **fait**, **chapeau** (compté dans ses filles), **à fermer ?**. *Réservé* : le détail est dans #1173.

### Lot 0 — Reprendre le cadrage

*14 paquets, 1.25 jours. Sortie : Les corrections sont faites et le PO signe les stories du lot 1.*

| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |
|---|---|---|---|---|---|---|---|
| REL-01 | Fixer une seule date d'entrée des données réelles | Trois versions : brief §14 « avant la vague 2 », RELEASE.md « fin de la vague 2 », brief §11 « vagues 1 à 4 ». | product-manager | S | fait | — | signature |
| REL-02 | Étendre EXP-14 aux dépendances npm | La lettre ne nomme que deux PR cargo ; #1053 exige aussi un audit npm vert. | mainteneur-securite | S | fait | — | EXP-14 |
| REL-03 | Rendre RET-03 et SEC-04 tenables et discrets | Vingt exigences vertes en vague 1 alors que leurs correctifs sont en vague 2 ; la sortie d'une CI publique ne doit pas lister les manques. | architecte-securite | S | fait | — | RET-03, SEC-04 |
| REL-04 | Sortir le quorum à 50 % de TST-15 jusqu'à l'avis juridique | TST-15 exige des bornes exactes en vague 1 ; A11 attend un avis et TST-10 est en vague 4. | testing-engineer | S | fait | — | TST-15 |
| REL-05 | Compléter la matrice rôle × geste | Absents : superadmin, encodeur et émetteur, transfert d'ACP, invitation, procurations. L'appel de fonds est validé par le syndic au brief §10bis, émis par le comptable seul au PRD. | product-manager | M | à signer | — | lot 2 |
| REL-06 | Dire ce que « vert » couvre au tag | Un gate long peut sortir de ci.sh, et ci-complet.sh ne contrôle que les déclarations. Exiger intégration, BDD et Playwright sur le commit du tag. | testing-engineer | S | à signer | — | REC-05 |
| REL-07 | Déclarer la dépendance à GitHub Actions | #940, #1149 et TST-07 ont besoin d'Actions ; seule #1142 le déclare. | scrum-master | S | fait | — | signature |
| REL-08 | Revoir TST-12 | Réactive les tests des clés API, désactivées par A4 ; et une issue fermée ferait rougir un commit inchangé. | testing-engineer | S | fait | — | TST-12 |
| REL-09 | Rechiffrer et découper TST-04 | 123 étapes Then sur 862 sans assertion, dont 117 au corps vide, pour une journée prévue. Découpé : TST-04, REL-17 à REL-19. | estimateur-capacite-cout | S | fait | — | TST-04 |
| REL-10 | Donner un rang à C10.1 et avancer C13.2 | C10.1 est un Must sans rang. C13.2 est au rang 5 alors que A3 exige un pilote pour le GO. | chef-de-projet | S | fait | — | signature |
| REL-11 | Refaire la validation sur le contenu | 84/100 : trois termes sur quatre comptent une présence ; 98 stories sur 272 portent les huit éléments. | validateur | S | fait | — | signature |
| REL-12 | Séparer les identifiants SEC-01 et SEC-001 | Fausse alerte de la relecture : trace-sec ne lit que les identifiants à trois chiffres. | architecte-securite | S | sans objet | — | RET-03 |
| REL-13 | Refaire le Gantt et le RICE sur ce périmètre | Rangs, dépendances et domaines datent de l'ancien périmètre ; l'hôte décrit (4 cœurs, 14 Go) n'est plus celui du projet. | chef-de-projet | M | fait | — | lot 1 |
| REL-14 | Rendre les personas Foyer appelables dans KoproGo | .claude/agents ne contient aucun agent Foyer : les gardiens de tags ne sont appelés par rien. | platform-engineer | S | fait | — | lot 1 |

### Lot 1 — Le filet

*43 paquets, 29.00 jours. Sortie : `harness/ci.sh` est vert sur le commit, et Actions tourne.*

#### 1.C7.4 — Un même jeu de gates en local, sur feature/dev et sur main

**Must** · exigence : FR-009 · 19.00 j · tient : platform-engineer · relisent : testing-engineer, veilleur-mutants

| Paquet | Intitulé | Taille | État | Dépend de |
|---|---|---|---|---|
| #938 | garde-chemins-api sous-compte : les gabarits à deux interpolations lui échappent | S | prête | — |
| #940 | La branche déployée n'exécute jamais la campagne e2e : 7 specs sur 113 | M | prête | RET-01, EXP-01 |
| #957 | Le gate integration est inscrit vert et rouge en CI : sept tests de vote en AG refusés en 403 | S | à fermer ? | — |
| #958 | garde_paniques_en_production compte les commentaires : expliquer un correctif fait monter le c… | S | à fermer ? | — |
| #959 | Aucune garde ne confronte les ancres des personas au code : journal-entry-form a survécu à son… | S | à fermer ? | — |
| #1039 | fix(hooks): le pre-push vérifie l'arbre des conteneurs de dev, pas le commit poussé | M | prête | RET-01 |
| #1048 | ci(make): le Playwright de make ci n'est pas bloquant, 155 échecs passent en vert | M | prête | RET-01 |
| #1088 | test(e2e): 3 scénarios Documentation Vivante rouges dans une étape non bloquante | M | prête | #1048 |
| #1093 | fix(hooks): l'export OpenAPI vide openapi.json quand il échoue et cache l'erreur | S | prête | — |
| #1140 | ci(build): binaires périmés entre worktrees qui partagent un volume de build | M | prête | #1039 |
| #1141 | fix(hooks): le pre-commit indexe aussi les liens symboliques non suivis | S | prête | — |
| #1142 | ci: un barrage rouge sur feature/dev ne prévient personne | S | prête | EXP-01 |
| #1144 | fix(hooks): un push coupé après un hook vert d'une heure et demie | M | prête | #1039 |
| #1149 | ci: les gates scriptés du barrage ne tournent ni au pre-push ni sur les PR | M | prête | RET-01, EXP-01 |
| #1173 | [Chapeau] 88 constats de la revue des personas — release 0.1.0 | P | chapeau | — |
| SEC-04 | Rendre la garde automatique de cloisonnement plus précise | M | prête | — |
| TST-03 | Faire échouer les scénarios BDD dont une étape n'est pas définie | M | prête | RET-01 |
| TST-04 | Remplacer les étapes BDD qui n'affirment rien | L | prête | TST-03 |
| TST-06 | Rendre décisifs les tests d'API sans assertion ou trop permissifs | L | prête | RET-01 |
| TST-07 | Exécuter en CI les 4 harnais d'intégration que la garde ne voit pas | S | prête | RET-01, EXP-01 |
| TST-12 | Réactiver ou retirer les tests Playwright désactivés | M | prête | RET-01 |
| TST-14 | Faire tourner les suites MCP et grille, ou les retirer | S | prête | RET-01 |
| TST-15 | Installer un catalogue de mutants déclarés | M | prête | TST-03, TST-06 |
| EXP-01 | Réactiver GitHub Actions : aucun commit n'est construit ni déployé depuis le gel du 16-12 | S | prête | geste du PO |
| RET-01 | Entrée unique harness/ci.sh et AGENTS.md, sous les noms de gates Foyer | M | prête | — |
| RET-02 | Plancher : secrets triés, SBOM, réversibilité exécutée des nouvelles migrations | L | prête | RET-01 |
| RET-03 | Modèle de menaces SEC-xxx et gate trace-sec sur les frontières de confiance | L | prête | SEC-04 |
| RET-04 | SAST et fuzz du contrat, d'abord en rapport trié | L | prête | RET-01 |

#### 1.C7.3 — La boucle d'agents peut tourner

**Must** · exigence : ses issues · 1.00 j · tient : chef-de-projet · relisent : csi-engineer

| Paquet | Intitulé | Taille | État | Dépend de |
|---|---|---|---|---|
| #999 | Rétrofit de KoproGo avec l'autopilote Foyer (porte rétrofit du jalon zéro) | L | prête | RET-01 |

#### 1.C7.1 — La recette peut se connecter et s'exécuter

**Must** · exigence : ses issues · 3.50 j · tient : platform-engineer · relisent : testing-engineer

| Paquet | Intitulé | Taille | État | Dépend de |
|---|---|---|---|---|
| #880 | Le gate e2e mesure contre un backend en hot reload : une recompilation en cours de campagne pr… | M | prête | — |
| #942 | Campagne e2e : 2 échecs restants, tous deux des décisions | S | prête | #1048 |
| #954 | La base de recette grossit de ~640 organisations par campagne : le gate se dégrade tout seul | S | à fermer ? | — |
| #955 | 630 lignes de monde de scénario que personne n'importe, et dont le message d'erreur envoie dan… | S | à fermer ? | — |
| #966 | Characterization E2E Gate rouge depuis le 2026-09-14 | M | prête | #1048 |
| #983 | check-no-local-helpers.sh est rouge depuis quatre mois et rien ne l'exécute | S | prête | RET-01 |

#### 1.C9.3 — Les vulnérabilités connues sont fermées

**Should** · exigence : ses issues · 5.50 j · tient : mainteneur-securite · relisent : appsec

| Paquet | Intitulé | Taille | État | Dépend de |
|---|---|---|---|---|
| #432 | Security — 14 dependabot vulnerabilities sur main (5 high / 3 moderate / 6 low) | M | prête | — |
| #1053 | ci(security): audits et lint IaC rouges, la promotion sur main est bloquée | M | prête | EXP-14, EXP-10 |
| EXP-02 | Constat réservé (détail remis au PO hors dépôt) | S | prête, réservé | EXP-14 |
| EXP-03 | Constat réservé (détail remis au PO hors dépôt) | S | prête, réservé | EXP-14 |
| EXP-10 | Constat réservé (détail remis au PO hors dépôt) | S | prête, réservé | EXP-14 |
| EXP-11 | Écrire le plan de gestion des vulnérabilités et compléter la politique de divulgation | M | prête | — |
| EXP-13 | Épingler images de base et actions par empreinte, et scanner l'image publiée | M | prête | RET-01 |
| EXP-14 | Constat réservé (détail remis au PO hors dépôt) | L | prête, réservé | — |

### Lot 2 — Protéger la donnée d'autrui

*62 paquets, 39.25 jours. Sortie : Les invariants 1 et 2 ont un test qui rougit ; une restauration a réussi.*

| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |
|---|---|---|---|---|---|---|---|
| REL-15 | Écrire la décision d'accès unique (ADR, puis port) | Première décision structurante de l'architecture, sans issue ni story. Le lot 3 en change la source : du cabinet au mandat. | architecte-securite | L | à signer | REL-05 | C4.1 |
| REL-16 | Écrire les ADR restants : modules désactivés, migrations, sauvegarde, conservation | Listés dans l'architecture, sans paquet. Celui des migrations et celui des sauvegardes précèdent le lot 3. | architecte | M | à signer | — | lot 3 |

#### 2.C4.1 — Toute route décide de l'identité qu'elle reçoit

**Must** · exigence : FR-004 · 14.50 j · tient : lead-developer · relisent : architecte-securite, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #864 | 87 routes prennent une identité sans s'en servir pour décider : supprimer le budget d'une autr… | L | prête |
| #962 | Le modérateur communauté ne peut modérer aucun module : permissions.ts et guards.ts se contred… | S | à écrire |
| #972 | /legal-rules exige une session alors que sa source est publique : un article cité que nul ne p… | S | à écrire |
| #976 | Deux routes lisent les devis et évaluations de n'importe quel prestataire, toutes organisation… | M | à écrire |
| #1042 | Un copropriétaire peut déclarer payée la quote-part de n'importe quel copropriétaire | M | à écrire |
| #1113 | Vote en AG : seul l'auteur d'une voix la modifie | S | à fermer ? |
| #1118 | Paiements : l'encaissement revient au syndic et au comptable mandatés par l'ACP | S | à fermer ? |
| #1120 | Vote par procuration : la procuration doit être enregistrée pour l'assemblée | S | à fermer ? |
| #1126 | Titularité des lots : réservée au syndic du cabinet et au superadmin | S | à fermer ? |
| #1129 | Cloisonnement des écritures : résolutions, documents, dépenses, sondages | S | à fermer ? |
| #1131 | Émission des liens magiques : périmètre du cabinet | S | à fermer ? |
| #1134 | Paiements : saisie par l'encodeur comptable | S | à fermer ? |
| #1136 | Convocations : suivi d'ouverture par jeton signé | S | à fermer ? |
| SEC-03 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| SEC-05 | Constat réservé (détail remis au PO hors dépôt) | L | à écrire, réservé |
| SEC-06 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-07 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| SEC-08 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-09 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| SEC-10 | Constat réservé (détail remis au PO hors dépôt) | L | à écrire, réservé |
| SEC-11 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-12 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| UX-04 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |

#### 2.C4.8 — Le MCP applique les mêmes droits que l'API

**Must** · exigence : FR-007 · 4.00 j · tient : lead-developer · relisent : architecte-securite, appsec, dpo · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1055 | Lot 0 — Sécurité et exactitude du MCP | P | chapeau |
| #1063 | Le MCP ne vérifie pas le périmètre de l'appelant | S | à écrire |
| #1065 | Des outils MCP répondent « enregistré » sans rien écrire (ag_vote, appel_de_fonds) | S | à fermer ? |
| #1066 | Des outils MCP renvoient des données codées en dur (energie_campagne_list, alertes_list) | S | à fermer ? |
| #1124 | Outils MCP : mêmes gardes de périmètre que les routes HTTP | S | à fermer ? |
| #1151 | MCP : list_owners rend les copropriétaires de l'immeuble demandé | S | à fermer ? |
| SEC-13 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| CNF-12 | Encadrer l'accès des assistants IA aux données personnelles et mener une analyse d'impact | M | à écrire |

#### 2.C4.9 — Compte, rôle et session sont sûrs de bout en bout

**Must** · exigence : FR-008 · 10.00 j · tient : lead-developer · relisent : architecte-securite, appsec, chercheur-ux · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #960 | Le rôle « admin » existe côté frontend et n'existe pas côté backend : aucun compte ne peut le … | S | à fermer ? |
| #961 | Le message « aucun écran pour ce rôle » est inatteignable : sept rôles atterrissent sur la pag… | S | à fermer ? |
| #1064 | Un admin sans organisation est traité comme SuperAdmin | S | à fermer ? |
| #1108 | Inscription publique : créer uniquement un compte copropriétaire | S | à fermer ? |
| #1122 | Rôles : un syndic n'attribue que les rôles de sa copropriété | S | à fermer ? |
| #1135 | Connexion : second facteur en deux étapes, réinitialisation par le superadmin | S | à fermer ? |
| #1145 | Réglages : activer et désactiver son second facteur | S | à fermer ? |
| #1146 | Rôles : ne plus reconnaître « admin », qui n'existe pas | S | à fermer ? |
| #1155 | Fermer l'inscription publique : comptes créés par l'administrateur uniquement | S | à fermer ? |
| SEC-01 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-02 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-14 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| SEC-15 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| UX-01 | Ouvrir sans session « Mot de passe oublié » et la politique de confidentialité | S | à écrire |
| UX-02 | Définir le premier accès après création du compte : invitation, mot de passe, réinitialisation | L | à écrire |
| UX-03 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| UX-14 | Revenir à l'élément demandé après la connexion | S | à écrire |

#### 2.C12.1 — Une personne exerce ses droits sur ses données

**Must** · exigence : FR-011 · 5.00 j · tient : dpo · relisent : appsec, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| CNF-01 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| CNF-02 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |
| CNF-03 | Étendre l'effacement à toutes les données personnelles, de façon atomique | L | à écrire |
| CNF-04 | Limiter les motifs de refus d'effacement à la situation propre de la personne | M | à écrire |
| CNF-05 | Compléter l'export des données personnelles | M | à écrire |
| CNF-06 | Définir et appliquer les durées de conservation | M | à écrire |
| CNF-07 | Donner un effet réel aux droits de limitation et d'opposition | M | à écrire |

#### 2.C9.6 — Une donnée réelle se sauvegarde et se restaure

**Must** · exigence : FR-010 · 4.00 j · tient : platform-engineer · relisent : architecte-securite

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| EXP-04 | Installer une sauvegarde automatique hors machine avant d'accueillir une donnée réelle | M | à écrire |
| EXP-05 | Corriger le rôle de sauvegarde : chemin absent, documents non copiés, alerte aveugle | M | à écrire |
| EXP-06 | Rendre le retour arrière possible après migration, et trancher la migration au démarrage | L | à écrire |
| EXP-07 | Versionner le script et le compose réellement déployés, et corriger le runbook | M | à écrire |
| EXP-12 | Mesurer les SLO et recevoir une alerte : aujourd'hui aucune source ne les alimente | M | à écrire |

### Lot 3 — L'ACP au centre

*31 paquets, 22.25 jours. Sortie : Une ACP change de syndic sans perte, et l'ancien ne voit plus rien.*

#### 3.C1.7 — La copropriété survit au changement de syndic

**Must** · exigence : FR-001 · 7.25 j · tient : lead-developer · relisent : architecte-securite, appsec, veilleur-reglementaire · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1046 | v0.1.0 : l'ACP au centre, portabilité et isolation | P | chapeau |
| #1056 | Lot 1 — Filet de caractérisation du transfert d'ACP (tests rouges d'abord) | P | chapeau |
| #1057 | Lot 2 — Mandat persistant du syndic | P | chapeau |
| #1058 | Lot 3 — Accès par mandat actif | P | chapeau |
| #1068 | Aucun test ne prouve le transfert d'une ACP entre syndics | M | à écrire |
| #1069 | Le mandat du syndic n'existe pas en base | L | à écrire |
| #1070 | Le transfert écrase l'organisation de l'ACP sans historique ni date d'effet | L | à écrire |
| #1071 | Supprimer un syndic efface la comptabilité de ses ACP (ON DELETE CASCADE) | M | à écrire |
| #1072 | L'accès à une ACP ignore le mandat : seule l'organisation est comparée | L | à écrire |
| #1073 | Les copropriétaires perdent l'accès après un transfert : leur accès passe par l'organisation, … | L | à écrire |
| #1074 | Une ACP auto-gérée n'est accessible qu'au SuperAdmin | M | à écrire |
| CNF-15 | Livrer un export complet et réutilisable par copropriété | L | à écrire |

#### 3.C4.6 — Chaque donnée métier est rattachée à son ACP

**Must** · exigence : FR-005 · 5.00 j · tient : lead-developer · relisent : architecte-securite, dpo · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1059 | Lot 4 — acp_id sur toutes les tables métier | P | chapeau |
| #1075 | Comptabilité rattachée à l'organisation : accounts, journal_entry_lines, payments, payment_met… | L | à écrire |
| #1076 | Copropriétaires rattachés à l'organisation : owners sans acp_id | L | à écrire |
| #1077 | Exploitation rattachée à l'organisation : tickets, work_reports, technical_inspections, servic… | L | à écrire |
| #1078 | Communautaire rattaché à l'organisation : energy_campaigns, challenges, achievements sans acp_… | L | à écrire |
| #1079 | Traçabilité rattachée à l'organisation : audit_logs, notifications sans acp_id | L | à écrire |

#### 3.C4.7 — L'isolation entre ACP est tenue par la base

**Must** · exigence : FR-006 · 2.75 j · tient : lead-developer · relisent : architecte-securite, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1060 | Lot 5 — RLS par ACP (après la gate review du 3/12) | P | chapeau |
| #1080 | Le RLS est désactivé depuis la migration 20250103000002 | L | à écrire |
| #1081 | L'application se connecte avec le rôle propriétaire du schéma, ce qui contournerait le RLS | M | à écrire |
| #1082 | Cadrage : les ports reçoivent un &PgPool au lieu d'une transaction de portée | L | à écrire |

#### 3.C4.2 — Le périmètre est l'ACP, et il survit à la navigation

**Must** · exigence : ses issues · 7.25 j · tient : lead-developer · relisent : appsec, chercheur-ux · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #694 | Scoping user↔ACP absent : un syndic/comptable voit toute l'organisation, pas seulement ses ACPs | L | prête |
| #798 | Refonte UX — le périmètre devient l'ACP dans le modèle de données et permissions.ts | L | prête |
| #841 | Le périmètre d'immeuble ne survit à aucune navigation : douze écrans le lisent, il est toujour… | M | prête |
| #868 | Deux sélecteurs d'immeuble coexistent, et partagent un ancrage de recette | S | prête |
| #969 | Tout 401 déconnecte globalement : ouvrir /booking-detail suffit à perdre sa session | M | à écrire |
| #1001 | La fiche copropriétaire n'est reliée à aucun compte utilisateur : tout l'espace copropriétaire… | L | à écrire |
| #1021 | Le bandeau de contexte boucle à environ 95 requêtes par seconde dès qu'un immeuble est sélecti… | M | à écrire |
| #1024 | L'espace copropriétaire /owner charge indéfiniment | S | à écrire |
| #1027 | Un copropriétaire voit les lots et les fiches (emails compris) de tous les copropriétaires | L | à écrire |

### Lot 4 — L'assemblée et les comptes

*34 paquets, 26.00 jours. Sortie : Une AG va de la convocation au PV ; les quotes-parts tombent au centime.*

| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |
|---|---|---|---|---|---|---|---|
| REL-17 | Donner une assertion aux étapes BDD de l'argent | 35 étapes de bdd_financial.rs n'affirment rien : total, quote-part, pénalité, budget. | testing-engineer | L | à signer | TST-04 | sortie du lot 4 |
| REL-18 | Donner une assertion aux étapes BDD d'assemblée et d'état daté | 31 étapes de bdd_governance.rs n'affirment rien : votes, sondages, état daté. | testing-engineer | L | à signer | TST-04 | sortie du lot 4 |

#### 4.C1.1 — Une assemblée générale aboutit, de la convocation au PV

**Must** · exigence : ses issues · 10.25 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #576 | [Story 4.1] [cluster-coord] Meeting.mode hybrid + quorum agrégé Decimal | L | prête |
| #577 | [Story 4.2] Vote distant auth_method strong (itsme/eID) — closes #48 | L | prête |
| #581 | [Story 4.6] Résolution EvaluationContractors AGO auto non retirable | M | prête |
| #1004 | Aucun vote n'est possible en AG, ni par le copropriétaire ni encodé par le syndic | L | à écrire |
| #1005 | Une convocation envoyée disparaît au rechargement (404) | M | à écrire |
| #1006 | Impossible de saisir l'ordre du jour avant la validation du quorum : la convocation part sans … | M | à écrire |
| #1015 | La checklist de clôture d'AG affiche des clés brutes et n'est pas rafraîchie | S | à écrire |
| #1084 | Les emails de convocation ne partent pas : mark_email_sent() sans envoi | M | à écrire |
| TST-09 | Aligner les contrôles de procuration faits au vote et à la clôture | M | à écrire |
| TST-10 | Appliquer le quorum légal (A11) à l'ouverture des votes, et sa dispense à la clôture d'une deu… | M | à écrire |
| UX-07 | Conserver l'heure quand le syndic reporte une assemblée | S | à écrire |
| UX-08 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire, réservé |
| UX-10 | Permettre aux copropriétaires de demander une assemblée extraordinaire (1/5 des quotités) | L | à écrire |

#### 4.C1.3 — Le registre légal atteste ce qu'il déclare

**Must** · exigence : ses issues · 0.75 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #846 | Onze tables et une vue existent en base et ne sont lues par aucun code, dont celle qui devait … | M | prête |

#### 4.C1.8 — Le produit dit le droit belge tel qu'il est

**Must** · exigence : FR-002 · 2.50 j · tient : veilleur-reglementaire · relisent : testing-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1054 | docs(droit): renvois 577-x à renuméroter en Livre 3, table de correspondance à valider | M | à écrire |
| #1062 | Lot 7 — Exactitude fonctionnelle et juridique | P | chapeau |
| #1067 | Le MCP affirme des règles de droit fausses (majorité absolue au-delà de 5 000 €, trois devis o… | S | à fermer ? |
| #1085 | Le taux de pénalité diverge : 8 % dans la doc, 4,5 % dans le code | S | à écrire |
| #1086 | Quatre scénarios de legal_compliance.feature sont erronés, et la matrice publiée (67 %) ne cor… | M | à écrire |

#### 4.C2.4 — Le budget appliqué est celui qu'une AG a adopté, fonds de réserve compris

**Must** · exigence : ses issues · 1.50 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1007 | Un budget peut être « approuvé » en citant une AG future dont la résolution n'est pas votée | M | à écrire |
| #1011 | Le budget n'a pas de fonds de réserve | M | à écrire |

#### 4.C2.5 — La comptabilité d'une ACP est juste et lisible

**Must** · exigence : FR-003 · 8.00 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer, veilleur-mutants · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1003 | Les montants décimaux renvoyés en chaîne s'affichent comme un tiret | M | à écrire |
| #1008 | La TVA des factures d'une ACP est comptée « récupérable » (411) au lieu d'être une charge | L | à écrire |
| #1009 | L'émission d'un appel de fonds ne génère aucune écriture comptable | L | à écrire |
| #1010 | Le bilan suit un modèle de société, pas le PCMN des copropriétés ; pas de balance ni de compte… | L | à écrire |
| #1012 | Un paiement de copropriétaire ne peut pas être partiel | M | à écrire |
| #1013 | « Marquer payée » est proposé sur une facture non approuvée, et le refus est en anglais | S | à écrire |
| #1016 | Le tableau de bord du syndic affiche un taux d'encaissement de 100 % au lieu de 16,67 % | M | à écrire |
| #1018 | Le taux de TVA d'une réparation reste à 21 % par défaut, sans tenir compte de l'âge de l'immeu… | M | à écrire |
| TST-02 | Refuser le second envoi d'un appel de fonds et l'envoi d'un appel annulé | M | à écrire |
| TST-08 | Vérifier que la somme des quotes-parts générées égale l'appel de fonds | M | à écrire |

#### 4.C2.6 — Un copropriétaire peut régler ce qu'on lui demande

**Must** · exigence : FR-003 · 1.00 j · tient : chercheur-ux · relisent : testing-engineer, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| UX-05 | Donner au copropriétaire un vrai moyen de régler ce que « Payer » annonce | L | à écrire |

### Lot 5 — Écrans, communauté, parcours filmés

*89 paquets, 68.00 jours. Sortie : Les six parcours du PRD sont filmés, sans scénario rouge.*

| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |
|---|---|---|---|---|---|---|---|
| REL-19 | Donner une assertion aux étapes BDD communautaires, ou retirer les scénarios | 28 étapes de bdd_community.rs et bdd_iot.rs ; l'IoT est désactivé (A4). | testing-engineer | M | à signer | TST-04 | sortie du lot 5 |

#### 5.C5.2 — Le contrat de tests tient la refonte

**Must** · exigence : ses issues · 1.00 j · tient : testing-engineer · relisent : testeur-exploratoire

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #802 | Refonte UX — adapter les tests sans en supprimer les règles produit qu'ils encodent | L | prête |

#### 5.C5.1 — Le socle visuel : jetons, icônes, libellés traduits

**Should** · exigence : ses issues · 9.25 j · tient : chercheur-ux · relisent : testeur-exploratoire

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #797 | Refonte UX — jetons de design et jeu d'icônes SVG : remplacer les émojis qui collisionnent | L | prête |
| #834 | 362 libellés de gabarit écrits en dur : les quatre langues s'arrêtent aux toasts | L | prête |
| #968 | Balayage du syndic : /legal-rules jette each_key_duplicate, /contractor et /contractor-report … | M | à écrire |
| #971 | Le lien « Voir la règle → » ne s'affiche jamais : aucun appelant de CadreLegal ne passe ruleRef | S | à écrire |
| #975 | 24 contradictions entre menus et routes, pas seulement pour le modérateur | M | à écrire |
| #1014 | La bannière de conformité d'un immeuble n'est pas rafraîchie après l'ajout d'un lot | S | à écrire |
| #1020 | Des UUID s'affichent à la place des noms (organisation, immeuble) | S | à écrire |
| #1022 | Menus superadmin et syndic incohérents selon le contexte (404 et redirections) | M | à écrire |
| #1023 | Le formulaire copropriétaire affiche adresse, code postal et ville comme optionnels, mais le s… | S | à écrire |
| #1025 | L'invite d'installation PWA revient à chaque page et masque les boutons des dialogues | S | à écrire |
| #1026 | Le panneau des notifications du copropriétaire est coupé à gauche de l'écran | S | à écrire |
| UX-09 | Dégager l'onglet « Plus » du bouton d'aide qui le recouvre sur mobile | S | à écrire |
| UX-11 | Montrer au copropriétaire les coordonnées de son syndic | S | à écrire |
| UX-13 | Réparer les liens vers le détail d'un paiement et vers la fiche d'un copropriétaire relancé | S | à écrire |
| UX-15 | Rebrancher trois boutons sans effet : ticket supprimé, offre SEL annulée, décision démarrée | S | à écrire |

#### 5.C10.1 — Le groupe « Communauté » du comptable est tranché

**Must** · exigence : ses issues · 0.50 j · tient : product-manager · relisent : architecte-securite

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #856 | Décision produit : le comptable doit-il voir un groupe « Communauté » réduit ? La remise de de… | S | prête |

#### 5.C1.2 — Le procès-verbal fait foi

**Should** · exigence : ses issues · 2.00 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #578 | [Story 4.3] Minutes (PV) + 2 signatures eIDAS qualifiées | L | prête |
| #579 | [Story 4.4] Adapter ElectronicSignatureProvider (port + 3 adapters eID/itsme/Universign) | L | prête |

#### 5.C1.4 — Les organes de contrôle existent

**Could** · exigence : ses issues · 3.00 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #582 | [Story 4.7] CdC membre élu + action create_alert | M | prête |
| #583 | [Story 4.8] [cluster-coord] CommissaireAuxComptes + VerificationCertificate | L | prête |
| #980 | Élection du conseil : la règle d'un an n'est annoncée nulle part, son refus s'efface, et l'élu… | M | à écrire |
| #1019 | L'élection d'un conseil de copropriété est refusée sous 20 lots, alors que l'AG peut en instit… | S | à écrire |

#### 5.C1.5 — L'état daté a un destinataire identifié

**Should** · exigence : ses issues · 1.75 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #855 | Le notaire n'a pas d'identité : l'état daté est servi à qui connaît la référence, et le suivi … | L | prête |
| TST-05 | Contrôler la complétude de l'état daté avant de le marquer généré | M | à écrire |

#### 5.C1.6 — Un incident se signale, se confie et se clôt avec son rapport

**Should** · exigence : ses issues · 2.00 j · tient : chercheur-ux · relisent : testeur-exploratoire, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #977 | Trois des cinq transitions d'un incident sont mortes : resolve, cancel et reopen envoient un c… | M | à écrire |
| #1017 | Le rapport saisi à la résolution d'un ticket n'apparaît pas sur sa fiche | S | à écrire |
| UX-12 | Rendre atteignable le dépôt de plainte (témoins, preuves) depuis les tickets | M | à écrire |

#### 5.C2.3 — Les fonds affectés sont une entité, pas une convention

**Could** · exigence : ses issues · 1.00 j · tient : lead-developer · relisent : veilleur-reglementaire, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #635 | Fonds affectés / thésaurisation : entité Fund dédiée aux travaux d'ampleur (v0.2.0) | L | prête |

#### 5.C3.1 — Les modules communautaires sont atteignables

**Should** · exigence : ses issues · 1.00 j · tient : lead-developer · relisent : testeur-exploratoire, appsec · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #779 | Rebrancher les six modules communautaires : 111 points d'entrée servis que le frontend n'appel… | L | prête |

#### 5.C3.2 — Le syndic a un rôle dans la communauté

**Could** · exigence : ses issues · 2.00 j · tient : lead-developer · relisent : architecte-securite, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #587 | [Story 5.3] Syndic = community.moderator (RBAC Community SEL/Poll/Notice/SharedObject) | M | prête |
| #588 | [Story 5.4] Reservation.on_behalf_of_acp (exception syndic) | M | prête |
| #589 | [Story 5.5] Comptable (encodeur ET émetteur) 403 sur /community/* | S | prête |

#### 5.C3.3 — Une ACP active les modules qu'elle veut

**Could** · exigence : ses issues · 3.50 j · tient : lead-developer · relisent : architecte-securite, testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #585 | [Story 5.1] Table acp_enabled_modules + ModuleGuard middleware + ModuleDisabledError | L | prête |
| #586 | [Story 5.2] UI ModuleGate.svelte + store enabled_modules | M | prête |
| #590 | [Story 5.6] Activation/désactivation modules audité + archivage data (jamais delete) | M | prête |
| #591 | [Story 5.7] Onboarding modulaire wizard ≤ 5 min | L | prête |

#### 5.C4.4 — Un prestataire reçoit un seul lien

**Should** · exigence : ses issues · 2.50 j · tient : lead-developer · relisent : appsec, chercheur-ux · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #835 | Deux systèmes de liens magiques parallèles : le prestataire reçoit deux liens, sur deux PWA, p… | L | prête |
| #1002 | Pas de rôle ni d'annuaire de prestataires : devis et assignation d'un ticket impossibles | L | à écrire |
| UX-06 | Accepter la date de validité saisie à l'encodage d'un devis | S | à écrire |

#### 5.C4.5 — Les erreurs sont typées, pas classées par sous-chaînes

**Should** · exigence : ses issues · 2.00 j · tient : lead-developer · relisent : testing-engineer · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #555 | EPIC: migrer Result<_, String> → Result<_, AppError> (1263 violations, CRITICAL.md rule 4) | L | prête |
| #762 | Typer les erreurs applicatives au lieu de les classer par sous-chaînes | L | prête |

#### 5.C5.3 — Les huit maquettes sont implémentées

**Could** · exigence : ses issues · 9.25 j · tient : chercheur-ux · relisent : testeur-exploratoire

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #556 | [EPIC] Refonte UX multi-rôle + modèle ACP — pipeline Maury (39 stories, 7 slices) | L | prête |
| #818 | Refonte UX — importer et implémenter la maquette Claude Design « Koprogo Review » | L | prête |
| #820 | Refonte UX — importer et implémenter la maquette Claude Design « Roles Mobile First » | L | prête |
| #821 | Refonte UX — importer et implémenter la maquette Claude Design « Admin Dashboard (modernisé) » | M | prête |
| #822 | Refonte UX — importer et implémenter la maquette Claude Design « Accountant Dashboard (moderni… | M | prête |
| #823 | Refonte UX — importer et implémenter la maquette Claude Design « KoproSidebarV2 » | L | prête |
| #824 | Refonte UX — importer et implémenter la maquette Claude Design « Owner Mobile First » | L | prête |
| #825 | Refonte UX — importer et implémenter la maquette Claude Design « Mobile First (modernisé) » | L | prête |
| #826 | Refonte UX — importer et implémenter la maquette Claude Design « Syndic Dashboard (modernisé) » | L | prête |
| #827 | Refonte UX — importer et implémenter la maquette Claude Design « Lists (modernisé) » | M | prête |

#### 5.C6.1 — L'audit d'accessibilité voit les écrans authentifiés

**Should** · exigence : ses issues · 0.75 j · tient : chercheur-ux · relisent : testing-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #592 | [Story 5.8] Gate CI a11y axe-core + data-testid + Lighthouse | M | prête |

#### 5.C7.2 — La taxonomie des tests est la gate de release

**Should** · exigence : ses issues · 2.25 j · tient : testing-engineer · relisent : csi-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #427 | Validation — taxonomie tests 4 catégories + revue humaine+Cowork comme gate release | L | prête |
| #875 | Mesurer le coût d'un arbitrage de promotion : sans ce chiffre, l'arbitre unique est une intuit… | M | à écrire |
| #913 | Relire une promotion à l'envers de la pyramide : la vitrine d'abord, les tests unitaires en de… | S | prête |

#### 5.C8.1 — Les six parcours par persona sont filmés

**Could** · exigence : ses issues · 4.00 j · tient : testeur-exploratoire · relisent : chercheur-ux

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #805 | Documentation vivante multi-persona : expliquer le logiciel par rôle, sur le modèle de klaar | M | prête |
| #806 | Documentation vivante — parcours du SYNDIC, de la première connexion à la clôture d'une assemb… | L | prête |
| #808 | Documentation vivante — parcours du COMPTABLE, le rôle le mieux cadré du produit | M | prête |
| #809 | Documentation vivante — parcours de l'ADMINISTRATEUR : ce qu'il crée, et ce qu'il ne doit pas … | M | prête |
| #974 | Cinq parcours filmés sur sept ne cliquent jamais : ils regardent des écrans | M | à écrire |

#### 5.C8.2 — Les quatre workflows transverses sont filmés

**Could** · exigence : ses issues · 3.25 j · tient : testeur-exploratoire · relisent : chercheur-ux

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #810 | Workflow multi-persona — le cycle de vie d'une assemblée générale, du syndic au copropriétaire | L | prête |
| #811 | Workflow multi-persona — le circuit d'une facture, du fournisseur au copropriétaire qui la paie | M | prête |
| #812 | Workflow multi-persona — la naissance d'une copropriété, de l'administrateur au premier coprop… | M | prête |
| #817 | Workflow multi-persona — le ticket, du copropriétaire qui signale au prestataire qui est payé | M | prête |

#### 5.C8.3 — Les cent specs e2e racontent le produit par persona

**Could** · exigence : ses issues · 1.00 j · tient : testeur-exploratoire · relisent : testing-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #813 | Documentation vivante — restructurer les 100 tests e2e par persona pour que les vidéos raconte… | L | prête |

#### 5.C8.4 — La documentation est rangée et publiée

**Could** · exigence : ses issues · 5.00 j · tient : support-engineer · relisent : csi-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #595 | [Story Tx.3] Documentation docs/agent-activity/ (Tier 2 log) | S | prête |
| #854 | Ranger la documentation avant la release : 29 markdown à la racine de docs/, aucun publié par … | M | prête |
| #963 | La vitrine expire au bout de 7 jours alors que la doc est permanente | S | à écrire |
| #970 | Tri du Gantt v0.1.0 : l'état des issues ne reflète pas l'état du code | S | à écrire |
| #1030 | Le tableau d'ordonnancement du backlog structuré est écrit en dur et ignore le reclassement du… | S | à écrire |
| #1049 | docs: doc.koprogo.com décrit comme acquis ce qui ne l'est pas encore | M | à écrire |
| #1061 | Lot 6 — Documentation alignée sur le modèle ACP | P | chapeau |
| #1083 | La documentation décrit l'ancien modèle par organisation ou un RLS actif | M | à écrire |
| #1087 | Les chiffres d'endpoints et de scénarios varient d'une page à l'autre : aucun script ne les pr… | M | à écrire |

#### 5.C9.1 — Le déploiement tient la charge et le partage du réseau

**Should** · exigence : ses issues · 5.75 j · tient : platform-engineer · relisent : architecte-securite · exposée

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #453 | Pipeline TLS dispatch dev/integration/staging via OVH DNS-01 | M | prête |
| #515 | infra: ArgoCD GitOps fresh-cluster deployment fails on 5 gaps (dry-run Docker Desktop 2026-05-… | L | prête |
| #731 | Collision d'alias DNS sur le réseau partagé ecosolva-web : 4 projets exposent tous `backend` e… | M | prête |
| #943 | /organizations ignore per_page et rend toute la table : 8,2 s sur /admin/acps | S | à fermer ? |
| #953 | GET /users rend la table entière : 2,4 Mo et 667 ms pour un écran d'administration | S | à fermer ? |
| #973 | /mcp-chat appelle quatre points d'entrée qui n'existent pas, et Traefik ne route pas /mcp | M | à écrire |
| #1143 | deploy: chaque déploiement coupe le backend | L | à écrire |
| EXP-08 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire, réservé |

#### 5.C9.2 — L'IaC est testée et relue

**Could** · exigence : ses issues · 2.50 j · tient : platform-engineer · relisent : testing-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #354 | refactor(infra): Tests IaC manquants — terraform validate, ansible-lint, molecule, conftest IS… | L | prête |
| #355 | refactor(infra): Restructuration IaC — repo séparé, tests, policy-as-code | L | prête |
| #967 | IaC lint : les rôles backup, hardening et security sont introuvables depuis molecule | S | à écrire |

#### 5.C9.4 — Les garde-fous des agents sont audités

**Could** · exigence : ses issues · 2.00 j · tient : csi-engineer · relisent : architecte-securite

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #425 | Méta — Garde-fous IA: audit qualité+sécurité IaC, cause racine, plan de remédiation | L | prête |
| #429 | Méta — Operations runtime: deploy IaC en prod + agents DevOps/SRE/Support/CSI (Tier 1 humain /… | L | prête |

### Lot 6 — Dire vrai et trouver un pilote

*18 paquets, 11.00 jours. Sortie : Aucune affirmation publique sans source ; une ACP pilote nommée.*

#### 6.C12.2 — Les documents publiés disent ce que le produit fait

**Must** · exigence : FR-012 · 4.00 j · tient : dpo · relisent : juriste-contrats, veilleur-reglementaire

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| CNF-08 | Établir un registre des traitements et des sous-traitants fidèle aux flux réels | M | à écrire |
| CNF-09 | Corriger la politique de confidentialité publiée | M | à écrire |
| CNF-10 | Publier les conditions d'utilisation et tracer leur acceptation | M | à écrire |
| CNF-11 | Mettre à jour la procédure de violation de données | M | à écrire |
| CNF-13 | Contrôler les licences des dépendances et clarifier la licence du projet | S | à écrire |
| MAR-11 | Aligner ce que les pages disent de la mesure d'audience et des hébergeurs | S | à écrire |

#### 6.C13.1 — Les pages publiques disent vrai et ouvrent une entrée

**Must** · exigence : FR-012 · 5.00 j · tient : stratege-produit-marche · relisent : juriste-contrats

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| MAR-01 | Retirer les témoignages et cas d'usage d'utilisateurs qui n'existent pas | S | à écrire |
| MAR-02 | Ouvrir une entrée aux prospects : aucune page commerciale ne permet de demander un accès | S | à écrire |
| MAR-03 | Remplacer « 200 000 copropriétés belges » : les ACP inscrites sont environ 113 500 | S | à écrire |
| MAR-04 | Retirer l'économie promise de 200 à 500 €/mois : aucun relevé de prix ne la soutient | M | à écrire |
| MAR-05 | Déclarer un seul prix et une seule entité : gratuit, 1 €, 5 €, « non commercial », SCRL, ASBL | M | à écrire |
| MAR-07 | Corriger les projections de revenus : multipliées par dix, puis par quatre | S | à écrire |
| MAR-12 | Retirer de l'accueil « P99 < 5 ms » : la mesure publiée est de 752 ms | S | à écrire |
| MAR-13 | Rendre la page publique lisible en néerlandais, ou limiter la cible au marché francophone | S | à écrire |
| MAR-14 | Relier les plans d'abonnement à une facturation, ou les retirer de l'écran d'administration | S | à écrire |

#### 6.C13.2 — Un premier client est nommé et suivi

**Should** · exigence : FR-013 · 2.00 j · tient : stratege-produit-marche · relisent : growth-engineer, chercheur-ux

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| MAR-06 | Nommer un premier client : rien dans le dépôt ne prouve un pilote, un entretien ou un paiement | M | à écrire |
| MAR-09 | Déclarer le mode de diffusion : communauté ou commerce | S | à écrire |
| MAR-10 | Mesurer l'entonnoir : seules des pages vues existent, aucun événement ni seuil | M | à écrire |

### Lot 7 — Recevoir et taguer

*6 paquets, 4.50 jours. Sortie : Aucun no-go ouvert, revue humaine signée, tag posé par le PO.*

| Paquet | À faire | Pourquoi | Tient | Taille | État | Dépend de | Bloque |
|---|---|---|---|---|---|---|---|
| REC-01 | Monter une fausse production éphémère | Toutes les briques, vrai script de déploiement, données fictives, aucune sortie. Aucun outil ne la garde en vie aujourd'hui. | platform-engineer | L | à signer | — | REC-02 |
| REC-02 | Chasser les failles sur l'ensemble, puis trier | Phase R de Foyer. L'AppSec rejoue et trie, l'humain décide. Suppose foyer#123 fusionnée. | chasseur-de-failles | L | à signer | REC-01, foyer#123 | #1000 |
| REC-03 | Chronométrer une restauration complète | Métrique de succès du brief (§17), sans paquet. | platform-engineer | S | à signer | C9.6 | #1000 |
| REC-04 | Observer une personne invitée : connexion, vote, règlement | Métrique du brief (§17), sans paquet. Dire ce que « régler » prouve quand le virement se fait hors de l'application. | chercheur-ux | M | à signer | C4.9, C1.1, C2.6 | #1000 |
| REC-05 | Jouer la suite entière sur le commit du tag | Chaque gate long y est joué ou marqué NON VÉRIFIÉ, jamais omis. | testing-engineer | S | à signer | REL-06 | #1000 |

#### 7.C9.5 — La 0.1.0 est taguée et déployée par Sluis

**Must** · exigence : ses issues · 0.75 j · tient : chef-de-projet · relisent : platform-engineer

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #1000 | Taguer v0.1.0 et la déployer via Sluis, RELEASE.md à jour | M | à écrire |

### Lot 8 — Longue portée, après le tag

*16 paquets, 0.00 jours. Sortie : Chaque issue a son brief. Ce lot ne retient pas le tag (A1).*

#### 8.C14.1 — Exploiter sur un cluster K3s

**Could** · exigence : ses issues · 0.00 j · tient : platform-engineer · relisent : estimateur-capacite-cout

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #266 | feat(infra): Provisionning cluster K3s sur OVH avec Terraform + OpenStack | X | à découper |
| #267 | feat(infra): Provisionning K3s avec Ansible (installation + hardening) | X | à découper |
| #268 | feat(infra): GitOps pipeline avec ArgoCD sur K3s | X | à découper |

#### 8.C14.2 — Fonctionner hors ligne et en application installée

**Could** · exigence : ses issues · 0.00 j · tient : architecte · relisent : chercheur-ux

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #98 | feat: Native Mobile App (iOS/Android) with Biometric Auth | X | à découper |
| #295 | Tauri Shell: Application desktop (Windows/macOS/Linux) | X | à découper |
| #296 | Tauri Mobile: Application iOS & Android | X | à découper |
| #297 | Adapters SQLite: Implémentation Repository traits pour mode local | X | à découper |
| #298 | Sync bidirectionnelle SQLite ↔ PostgreSQL (mode offline/online) | X | à découper |
| #299 | Workspace Cargo: Extraire crate partagé koprogo-core (Domain + Application) | X | à découper |

#### 8.C14.3 — Objets connectés, IA et API publique

**Could** · exigence : ses issues · 0.00 j · tient : analyste · relisent : dpo, architecte-securite

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #94 | feat: AI Features (OCR, Predictions, Anomaly Detection, Chatbot) | X | à découper |
| #109 | feat: IoT Integration Platform (MQTT Broker + TimescaleDB) | X | à découper |
| #111 | feat: Public API v2 + SDK Multi-langages + Marketplace | X | à découper |

#### 8.C14.4 — Explorations et gouvernance

**Could** · exigence : ses issues · 0.00 j · tient : analyste · relisent : stratege-produit-marche

| Paquet | Intitulé | Taille | État |
|---|---|---|---|
| #48 | feat: Implement strong authentication for voting (itsme, eID) | X | à découper |
| #344 | RFC: Test-Driven Emergence + RACE Adoption (Privacy-First, Graph Social) | X | à découper |
| #353 | R&D: Crowdlending ACP — financement participatif pour travaux de copropriété | X | à découper |
| #428 | Méta — Simulation organisation produit complète multi-cadres (TOGAF + Essential SAFe + Nexus +… | X | à découper |

<!-- WBS:FIN -->

<!-- INVENTAIRE:DEBUT — engendré par scripts/inventaire-wbs.py, ne pas éditer à la main -->

## Inventaire complet du périmètre 0.1.0

**203 issues ouvertes** portent le périmètre de la 0.1.0. Elles sont
toutes ci-dessous, classées par **provenance** : comment on les a trouvées.
L'ordre, le coût et les personas sont dans les sections précédentes.

Le tableau est engendré depuis GitHub par `scripts/inventaire-wbs.py`, et un
test refuse qu'une issue du périmètre n'y figure pas. Il ne peut donc pas
se désynchroniser en silence, comme l'a fait `docs/api/openapi.json` pendant
cinq jours.

| Priorité | Nombre |
|---|---|
| critical | 5 |
| high | 40 |
| medium | 27 |
| low | 15 |
| — | 116 |

### Track R — Défauts de recette navigateur (11)

Six recettes menées au navigateur entre le 2026-09-04 et le 2026-09-06. Le
motif dominant, confirmé six fois : **une capacité écrite, testée, et
inatteignable**. Nos tests prouvent que le code marche tout en masquant qu'on
ne peut pas y arriver.

Deux entrées neuves du 2026-09-19 viennent du **balayage** des 95 écrans, pas
d'une recette humaine : #968 (sept écrans s'ouvrent sans rebondir et ne
montrent rien) et #969 (tout 401 déconnecte globalement — ouvrir
`/booking-detail` suffit à perdre sa session). Même motif, source nouvelle.
Conformément à l'arbitrage du PO du 2026-09-20, ce que le balayage ou la
vitrine trouve entre au périmètre.

| Issue | Prio | Intitulé |
|---|---|---|
| #779 | high | Rebrancher les six modules communautaires : 111 points d'entrée servis que le frontend n'appelle pa… |
| #969 | high | Tout 401 déconnecte globalement : ouvrir /booking-detail suffit à perdre sa session |
| #977 | high | Trois des cinq transitions d'un incident sont mortes : resolve, cancel et reopen envoient un corps … |
| #980 | medium | Élection du conseil : la règle d'un an n'est annoncée nulle part, son refus s'efface, et l'élu s'af… |
| #968 | — | Balayage du syndic : /legal-rules jette each_key_duplicate, /contractor et /contractor-report s'ouv… |
| #971 | — | Le lien « Voir la règle → » ne s'affiche jamais : aucun appelant de CadreLegal ne passe ruleRef |
| #972 | — | /legal-rules exige une session alors que sa source est publique : un article cité que nul ne peut l… |
| #973 | — | /mcp-chat appelle quatre points d'entrée qui n'existent pas, et Traefik ne route pas /mcp |
| #974 | — | Cinq parcours filmés sur sept ne cliquent jamais : ils regardent des écrans |
| #975 | — | 24 contradictions entre menus et routes, pas seulement pour le modérateur |
| #976 | — | Deux routes lisent les devis et évaluations de n'importe quel prestataire, toutes organisations con… |

### Track U — Refonte UX/UI (15)

Revue de design du 2026-09-06. Entrée en 0.1.0 le même jour : un financeur ne
lit pas du code, et l'ASBL se fonde sur ce que le produit montre. **U2 ne
commençait qu'une fois #772 fermée. **Elle l'est depuis le 2026-09-08** : la
dette de cloisonnement est passée de 109 routes imbriquées sans identité à
trois, et un test end-to-end prouve qu'aucune donnée ne traverse d'une
organisation à l'autre, en lecture comme en écriture. U2 n'est plus bloquée.

Les quatre maquettes U0a à U0d dépendaient de #803. **Sa dette est à zéro
depuis le 2026-09-08** : les 755 éléments interactifs sans ancrage relevés au
départ sont tous ancrés, et le cliquet est devenu une interdiction. La
refonte peut désormais déplacer n'importe quel écran sans qu'on perde le
moyen de vérifier qu'il a survécu — ce qui était l'argument entier de
l'issue. Le seul critère de fin qu'elle porte encore est une règle de
processus pour les lots à venir, qu'aucun commit ne peut satisfaire.

| Issue | Prio | Intitulé |
|---|---|---|
| #556 | high | [EPIC] Refonte UX multi-rôle + modèle ACP — pipeline Maury (39 stories, 7 slices) |
| #798 | high | Refonte UX — le périmètre devient l'ACP dans le modèle de données et permissions.ts |
| #802 | high | Refonte UX — adapter les tests sans en supprimer les règles produit qu'ils encodent |
| #818 | high | Refonte UX — importer et implémenter la maquette Claude Design « Koprogo Review » |
| #820 | high | Refonte UX — importer et implémenter la maquette Claude Design « Roles Mobile First » |
| #823 | high | Refonte UX — importer et implémenter la maquette Claude Design « KoproSidebarV2 » |
| #824 | high | Refonte UX — importer et implémenter la maquette Claude Design « Owner Mobile First » |
| #825 | high | Refonte UX — importer et implémenter la maquette Claude Design « Mobile First (modernisé) » |
| #826 | high | Refonte UX — importer et implémenter la maquette Claude Design « Syndic Dashboard (modernisé) » |
| #834 | high | 362 libellés de gabarit écrits en dur : les quatre langues s'arrêtent aux toasts |
| #841 | high | Le périmètre d'immeuble ne survit à aucune navigation : douze écrans le lisent, il est toujours nul… |
| #797 | medium | Refonte UX — jetons de design et jeu d'icônes SVG : remplacer les émojis qui collisionnent |
| #821 | medium | Refonte UX — importer et implémenter la maquette Claude Design « Admin Dashboard (modernisé) » |
| #822 | medium | Refonte UX — importer et implémenter la maquette Claude Design « Accountant Dashboard (modernisé) » |
| #827 | medium | Refonte UX — importer et implémenter la maquette Claude Design « Lists (modernisé) » |

### Track D — Documentation vivante multi-persona (12)

Six personas, quatre workflows transverses, et la restructuration des cent
specs e2e pour que les vidéos racontent le produit plutôt que ses modules.
**Tout le track vient après #803 et après Track U** : filmer des écrans qui
vont changer produit une documentation périmée le jour de sa livraison.

| Issue | Prio | Intitulé |
|---|---|---|
| #805 | high | Documentation vivante multi-persona : expliquer le logiciel par rôle, sur le modèle de klaar |
| #806 | high | Documentation vivante — parcours du SYNDIC, de la première connexion à la clôture d'une assemblée |
| #810 | high | Workflow multi-persona — le cycle de vie d'une assemblée générale, du syndic au copropriétaire |
| #835 | high | Deux systèmes de liens magiques parallèles : le prestataire reçoit deux liens, sur deux PWA, pour u… |
| #808 | medium | Documentation vivante — parcours du COMPTABLE, le rôle le mieux cadré du produit |
| #809 | medium | Documentation vivante — parcours de l'ADMINISTRATEUR : ce qu'il crée, et ce qu'il ne doit pas pouvo… |
| #811 | medium | Workflow multi-persona — le circuit d'une facture, du fournisseur au copropriétaire qui la paie |
| #812 | medium | Workflow multi-persona — la naissance d'une copropriété, de l'administrateur au premier copropriéta… |
| #813 | medium | Documentation vivante — restructurer les 100 tests e2e par persona pour que les vidéos racontent le… |
| #817 | medium | Workflow multi-persona — le ticket, du copropriétaire qui signale au prestataire qui est payé |
| #595 | — | [Story Tx.3] Documentation docs/agent-activity/ (Tier 2 log) |
| #963 | — | La vitrine expire au bout de 7 jours alors que la doc est permanente |

### Track M — Modularité par ACP et RBAC communautaire (10)

Slice 5 de l'épopée #556. Une ACP active les modules dont elle a besoin ; le
reste répond 403, pas 404. Ce track porte aussi les deux arbitrages ouverts
sur les droits communautaires — le syndic peut-il réserver au nom de l'ACP
(#781, #588), et le comptable doit-il être exclu du communautaire (#589).

| Issue | Prio | Intitulé |
|---|---|---|
| #856 | medium | Décision produit : le comptable doit-il voir un groupe « Communauté » réduit ? La remise de design … |
| #585 | — | [Story 5.1] Table acp_enabled_modules + ModuleGuard middleware + ModuleDisabledError |
| #586 | — | [Story 5.2] UI ModuleGate.svelte + store enabled_modules |
| #587 | — | [Story 5.3] Syndic = community.moderator (RBAC Community SEL/Poll/Notice/SharedObject) |
| #588 | — | [Story 5.4] Reservation.on_behalf_of_acp (exception syndic) |
| #589 | — | [Story 5.5] Comptable (encodeur ET émetteur) 403 sur /community/* |
| #590 | — | [Story 5.6] Activation/désactivation modules audité + archivage data (jamais delete) |
| #591 | — | [Story 5.7] Onboarding modulaire wizard ≤ 5 min |
| #592 | — | [Story 5.8] Gate CI a11y axe-core + data-testid + Lighthouse |
| #694 | — | Scoping user↔ACP absent : un syndic/comptable voit toute l'organisation, pas seulement ses ACPs |

### Track S — Gouvernance d'assemblée avancée (8)

Slice 4 de #556 : assemblée hybride, vote à distance authentifié fort,
procès-verbal signé eIDAS, conseil de copropriété élu, commissaire aux
comptes. C'est le track dont dépend la crédibilité juridique du produit
au-delà du strict Art. 3.87.

S'y ajoute depuis le 2026-09-08 un défaut qui, lui, porte sur le strict
Art. 3.87 § 1er : **un lot détenu à deux ne peut jamais voter** (#848). La
suspension du vote d'une indivision est implémentée et câblée au portique ;
la désignation d'un représentant, qui est le remède prévu par la loi, n'existe
nulle part — `is_voting_representative` n'est écrite par aucun code. Un couple
propriétaire de son appartement ne peut voter à aucune assemblée, et une
décision prise sans son vote est attaquable.

| Issue | Prio | Intitulé |
|---|---|---|
| #576 | — | [Story 4.1] [cluster-coord] Meeting.mode hybrid + quorum agrégé Decimal |
| #577 | — | [Story 4.2] Vote distant auth_method strong (itsme/eID) — closes #48 |
| #578 | — | [Story 4.3] Minutes (PV) + 2 signatures eIDAS qualifiées |
| #579 | — | [Story 4.4] Adapter ElectronicSignatureProvider (port + 3 adapters eID/itsme/Universign) |
| #581 | — | [Story 4.6] Résolution EvaluationContractors AGO auto non retirable |
| #582 | — | [Story 4.7] CdC membre élu + action create_alert |
| #583 | — | [Story 4.8] [cluster-coord] CommissaireAuxComptes + VerificationCertificate |
| #635 | — | Fonds affectés / thésaurisation : entité Fund dédiée aux travaux d'ampleur (v0.2.0) |

### Track T — Dette d'infrastructure de test (4)

Ce qui empêche la CI de dire la vérité. Les quatre jobs rouges en continu du
2026-09-04 — `prettier`, le contrat OpenAPI, `oasdiff` et la suite BDD — sont
verts depuis le 2026-09-06. Ce qui reste est plus insidieux : **un job qui
n'est ni vert ni rouge**, Playwright s'exécutant en `skipped` (#828), et **un
garde-fou qui affiche sans bloquer**, `svelte-check --threshold warning` dont
la CLI dit qu'il « filtre les diagnostics à AFFICHER » là où le commentaire
de la CI prétendait qu'il bloquait. Sa référence de 0 warning avait dérivé à
29 sans que rien ne l'annonce, masquant quinze variables non réactives et
trois modals qui ne pouvaient pas s'ouvrir (#832). Corrigé en
`--fail-on-warnings` le 2026-09-07.

Une CI rouge en permanence n'apprend qu'à ne plus la regarder ; une CI qui
affiche sans bloquer apprend à croire qu'on regarde.

S'y ajoute depuis le 2026-09-08 ce qui empêche la RECETTE de dire la vérité :
soixante dialogues natifs du navigateur (#844). Un navigateur piloté les
supprime, et l'action prend alors la forme exacte d'une panne. C'est ce qui a
fait déclarer mort le bouton « Reporter » d'une assemblée pendant deux
recettes, alors que sa source était correcte.

Et le cas le plus retors du track : **une attestation qui ne vérifie rien**
(#847). Le registre légal déclare l'Art. 3.89 § 1er couvert et cite un test
à l'appui ; la citation désignait une méthode de production, un mot courant
et un module `tests`, pas une vérification de la durée de mandat. La garde
constatait que la preuve EXISTE, jamais qu'elle est PERTINENTE. C'est la
forme la plus coûteuse du motif : non pas un test absent, mais un test
présent qui atteste d'autre chose que ce qu'il prétend.

| Issue | Prio | Intitulé |
|---|---|---|
| #880 | high | Le gate e2e mesure contre un backend en hot reload : une recompilation en cours de campagne produit… |
| #868 | medium | Deux sélecteurs d'immeuble coexistent, et partagent un ancrage de recette |
| #983 | medium | check-no-local-helpers.sh est rouge depuis quatre mois et rien ne l'exécute |
| #966 | — | Characterization E2E Gate rouge depuis le 2026-09-14 |

### Track K — Dette de code et de contrat (5)

Les erreurs typées plutôt que classées par sous-chaîne, le contrat OpenAPI
complet, et la suppression du repli qui fabrique une ACP inexistante.

Deux constats du 2026-09-08 s'y ajoutent, et ils portent plus loin que le
confort d'écriture. **Trente routes sur 604 ne vérifiaient aucune identité**
(#845) — ni `AuthenticatedUser`, ni jeton lu à la main : supprimer une
assemblée générale ne demandait qu'un UUID. Et **onze tables existent en base
que rien ne lit** (#846), dont celle dont la vue se déclare outil de
vérification des procurations et renvoie toujours zéro ligne.

S'y ajoute le 2026-09-08 une confusion d'identifiants qui rendait une
fonctionnalité entière inatteignable : **aucun copropriétaire ne pouvait
voter à une consultation** (#849), parce que le handler comparait un
`users.id` à des `owners.id`. Le commentaire du code avouait le provisoire
— « for now, we use the authenticated user's ID » — et il n'a jamais été
remplacé.

La même question posée au vote d'ASSEMBLÉE a trouvé pire : le handler y
accepte `owner_id`, `unit_id` et `voting_power` **depuis le corps de la
requête**, sans les vérifier (#850). On peut donc voter au nom d'autrui, et
déclarer soi-même son poids de vote — alors que la puissance d'un lot est sa
quotité dans l'acte de base (Art. 3.87 § 2 et § 8). La limite de trois
procurations n'est vérifiée que pour qui se déclare mandataire.

Et une divergence de contrat que rien ne pouvait voir : **la table de
comparaison de devis n'a jamais affiché une ligne** (#851), parce qu'aucun
nom de champ du frontend ne correspond au DTO servi. `svelte-check` n'avait
rien à dire, une annotation inopérante — `let x: T | null = $state(null)`,
que l'outil réduit à `never` — ayant chassé le type hors du bloc script, où
il aurait mordu.

Et un contrat qui ment sur lui-même : `unit_id` est déclaré `Option` sur la
création d'une quote-part, et refusé quand il manque (#852). La règle est
juste — le lot porte son ACP depuis l'acte de base, et une quote-part due à
personne n'est pas une quote-part — c'est sa déclaration qui l'ignore.

Et une recherche qui ment sur son résultat : sur `/buildings`, chercher un
immeuble absent de la première page rend « Aucun immeuble trouvé pour cette
recherche » (#853). Le composant filtrait les vingt éléments chargés alors
que le serveur offre `?search=` en ILIKE — capacité écrite EN RÉPONSE à ce
problème, et que le frontend n'appelait pas.

| Issue | Prio | Intitulé |
|---|---|---|
| #864 | critical | 87 routes prennent une identité sans s'en servir pour décider : supprimer le budget d'une autre cop… |
| #855 | high | Le notaire n'a pas d'identité : l'état daté est servi à qui connaît la référence, et le suivi des r… |
| #555 | medium | EPIC: migrer Result<_, String> → Result<_, AppError> (1263 violations, CRITICAL.md rule 4) |
| #846 | medium | Onze tables et une vue existent en base et ne sont lues par aucun code, dont celle qui devait valid… |
| #762 | — | Typer les erreurs applicatives au lieu de les classer par sous-chaînes |

### Track F — Ops et infrastructure (9)

Sauvegardes, TLS, GitOps, et les vulnérabilités de dépendances. F3 a été joué
le 2026-09-04 et son résultat est **négatif sur deux volets sur trois** : le
rollback échoue dès qu'une version a migré, et les sauvegardes GPG+S3 du
runbook n'existent pas sur la machine.

| Issue | Prio | Intitulé |
|---|---|---|
| #425 | critical | Méta — Garde-fous IA: audit qualité+sécurité IaC, cause racine, plan de remédiation |
| #429 | critical | Méta — Operations runtime: deploy IaC en prod + agents DevOps/SRE/Support/CSI (Tier 1 humain / Tier… |
| #354 | high | refactor(infra): Tests IaC manquants — terraform validate, ansible-lint, molecule, conftest ISO 270… |
| #355 | high | refactor(infra): Restructuration IaC — repo séparé, tests, policy-as-code |
| #432 | high | Security — 14 dependabot vulnerabilities sur main (5 high / 3 moderate / 6 low) |
| #515 | high | infra: ArgoCD GitOps fresh-cluster deployment fails on 5 gaps (dry-run Docker Desktop 2026-05-12) |
| #731 | high | Collision d'alias DNS sur le réseau partagé ecosolva-web : 4 projets exposent tous `backend` et `fr… |
| #453 | medium | Pipeline TLS dispatch dev/integration/staging via OVH DNS-01 |
| #967 | — | IaC lint : les rôles backup, hardening et security sont introuvables depuis molecule |

### Track G — Gate humain et gouvernance documentaire (6)

Les deux actes non délégables — la revue humaine et la pose du tag — et ce
qui les prépare : la taxonomie des tests comme gate de release, et le
désencombrement de la documentation.

| Issue | Prio | Intitulé |
|---|---|---|
| #427 | critical | Validation — taxonomie tests 4 catégories + revue humaine+Cowork comme gate release |
| #913 | high | Relire une promotion à l'envers de la pyramide : la vitrine d'abord, les tests unitaires en dernier |
| #854 | low | Ranger la documentation avant la release : 29 markdown à la racine de docs/, aucun publié par le si… |
| #1030 | low | Le tableau d'ordonnancement du backlog structuré est écrit en dur et ignore le reclassement du 2026… |
| #999 | — | Rétrofit de KoproGo avec l'autopilote Foyer (porte rétrofit du jalon zéro) |
| #1000 | — | Taguer v0.1.0 et la déployer via Sluis, RELEASE.md à jour |

### Track C — Recette métier du cycle de vie complet (2026-10-20) (27)

Une copropriété jouée de bout en bout par l'interface, avec tous les rôles :
organisation, ACP, immeuble, quatre lots et quatre copropriétaires, AG avec
votes de tous les types et PV, budget voté, appels de fonds, factures et leur
workflow d'approbation, comptabilité, incident de plomberie pris sur devis,
SEL, prêt d'objets et annonces. Jouée par Cowork sur `feature/dev` au commit
`600e4169`, celui de la démo.

**Trois défauts bloquent le cycle** : la fiche copropriétaire n'est reliée à
aucun compte (#1001), ce qui vide tout l'espace copropriétaire ; aucun vote
n'est possible en AG (#1004), donc aucun PV ; il n'existe ni rôle ni annuaire
de prestataires (#1002). **La comptabilité est fausse sur cinq points** :
TVA comptée récupérable (#1008), appels de fonds non comptabilisés (#1009),
bilan de société (#1010), fonds de réserve absent (#1011), encaissement
affiché à 100 % (#1016). Ce qui tient : la répartition des appels au
centime, la séparation des rôles du workflow des factures, des écritures
équilibrées.

Même motif que les recettes de septembre, à une échelle plus grande : des
capacités présentes des deux côtés dont le raccordement manque. Entrées au
périmètre selon l'arbitrage du PO du 2026-09-20.

| Issue | Prio | Intitulé |
|---|---|---|
| #1001 | high | La fiche copropriétaire n'est reliée à aucun compte utilisateur : tout l'espace copropriétaire est … |
| #1002 | high | Pas de rôle ni d'annuaire de prestataires : devis et assignation d'un ticket impossibles |
| #1003 | high | Les montants décimaux renvoyés en chaîne s'affichent comme un tiret |
| #1004 | high | Aucun vote n'est possible en AG, ni par le copropriétaire ni encodé par le syndic |
| #1006 | high | Impossible de saisir l'ordre du jour avant la validation du quorum : la convocation part sans ordre… |
| #1007 | high | Un budget peut être « approuvé » en citant une AG future dont la résolution n'est pas votée |
| #1008 | high | La TVA des factures d'une ACP est comptée « récupérable » (411) au lieu d'être une charge |
| #1009 | high | L'émission d'un appel de fonds ne génère aucune écriture comptable |
| #1011 | high | Le budget n'a pas de fonds de réserve |
| #1016 | high | Le tableau de bord du syndic affiche un taux d'encaissement de 100 % au lieu de 16,67 % |
| #1021 | high | Le bandeau de contexte boucle à environ 95 requêtes par seconde dès qu'un immeuble est sélectionné |
| #1027 | high | Un copropriétaire voit les lots et les fiches (emails compris) de tous les copropriétaires |
| #1005 | medium | Une convocation envoyée disparaît au rechargement (404) |
| #1010 | medium | Le bilan suit un modèle de société, pas le PCMN des copropriétés ; pas de balance ni de comptes ind… |
| #1012 | medium | Un paiement de copropriétaire ne peut pas être partiel |
| #1017 | medium | Le rapport saisi à la résolution d'un ticket n'apparaît pas sur sa fiche |
| #1018 | medium | Le taux de TVA d'une réparation reste à 21 % par défaut, sans tenir compte de l'âge de l'immeuble |
| #1019 | medium | L'élection d'un conseil de copropriété est refusée sous 20 lots, alors que l'AG peut en instituer un |
| #1022 | medium | Menus superadmin et syndic incohérents selon le contexte (404 et redirections) |
| #1023 | medium | Le formulaire copropriétaire affiche adresse, code postal et ville comme optionnels, mais le serveu… |
| #1024 | medium | L'espace copropriétaire /owner charge indéfiniment |
| #1013 | low | « Marquer payée » est proposé sur une facture non approuvée, et le refus est en anglais |
| #1014 | low | La bannière de conformité d'un immeuble n'est pas rafraîchie après l'ajout d'un lot |
| #1015 | low | La checklist de clôture d'AG affiche des clés brutes et n'est pas rafraîchie |
| #1020 | low | Des UUID s'affichent à la place des noms (organisation, immeuble) |
| #1025 | low | L'invite d'installation PWA revient à chaque page et masque les boutons des dialogues |
| #1026 | low | Le panneau des notifications du copropriétaire est coupé à gauche de l'écran |

### Track A — L'ACP au centre (lettre du 2026-10-31, #1046) (35)

Le syndic n'est qu'un délégataire, par mandat daté et révocable. Sept lots,
issus de l'audit du 2026-11-03.

| Issue | Prio | Intitulé |
|---|---|---|
| #1042 | high | Un copropriétaire peut déclarer payée la quote-part de n'importe quel copropriétaire |
| #1046 | high | v0.1.0 : l'ACP au centre, portabilité et isolation |
| #1055 | — | Lot 0 — Sécurité et exactitude du MCP |
| #1056 | — | Lot 1 — Filet de caractérisation du transfert d'ACP (tests rouges d'abord) |
| #1057 | — | Lot 2 — Mandat persistant du syndic |
| #1058 | — | Lot 3 — Accès par mandat actif |
| #1059 | — | Lot 4 — acp_id sur toutes les tables métier |
| #1060 | — | Lot 5 — RLS par ACP (après la gate review du 3/12) |
| #1061 | — | Lot 6 — Documentation alignée sur le modèle ACP |
| #1062 | — | Lot 7 — Exactitude fonctionnelle et juridique |
| #1063 | — | Le MCP ne vérifie pas le périmètre de l'appelant |
| #1064 | — | Un admin sans organisation est traité comme SuperAdmin |
| #1065 | — | Des outils MCP répondent « enregistré » sans rien écrire (ag_vote, appel_de_fonds) |
| #1066 | — | Des outils MCP renvoient des données codées en dur (energie_campagne_list, alertes_list) |
| #1067 | — | Le MCP affirme des règles de droit fausses (majorité absolue au-delà de 5 000 €, trois devis obliga… |
| #1068 | — | Aucun test ne prouve le transfert d'une ACP entre syndics |
| #1069 | — | Le mandat du syndic n'existe pas en base |
| #1070 | — | Le transfert écrase l'organisation de l'ACP sans historique ni date d'effet |
| #1071 | — | Supprimer un syndic efface la comptabilité de ses ACP (ON DELETE CASCADE) |
| #1072 | — | L'accès à une ACP ignore le mandat : seule l'organisation est comparée |
| #1073 | — | Les copropriétaires perdent l'accès après un transfert : leur accès passe par l'organisation, pas p… |
| #1074 | — | Une ACP auto-gérée n'est accessible qu'au SuperAdmin |
| #1075 | — | Comptabilité rattachée à l'organisation : accounts, journal_entry_lines, payments, payment_methods … |
| #1076 | — | Copropriétaires rattachés à l'organisation : owners sans acp_id |
| #1077 | — | Exploitation rattachée à l'organisation : tickets, work_reports, technical_inspections, service_pro… |
| #1078 | — | Communautaire rattaché à l'organisation : energy_campaigns, challenges, achievements sans acp_id |
| #1079 | — | Traçabilité rattachée à l'organisation : audit_logs, notifications sans acp_id |
| #1080 | — | Le RLS est désactivé depuis la migration 20250103000002 |
| #1081 | — | L'application se connecte avec le rôle propriétaire du schéma, ce qui contournerait le RLS |
| #1082 | — | Cadrage : les ports reçoivent un &PgPool au lieu d'une transaction de portée |
| #1083 | — | La documentation décrit l'ancien modèle par organisation ou un RLS actif |
| #1084 | — | Les emails de convocation ne partent pas : mark_email_sent() sans envoi |
| #1085 | — | Le taux de pénalité diverge : 8 % dans la doc, 4,5 % dans le code |
| #1086 | — | Quatre scénarios de legal_compliance.feature sont erronés, et la matrice publiée (67 %) ne correspo… |
| #1087 | — | Les chiffres d'endpoints et de scénarios varient d'une page à l'autre : aucun script ne les produit |

### Track H — Harnais, hooks et CI, relevés de septembre à novembre (20)

Ce qui fait mentir un vert : gates absents d'une branche, hooks qui vérifient
le mauvais arbre, campagnes non bloquantes.

| Issue | Prio | Intitulé |
|---|---|---|
| #875 | — | Mesurer le coût d'un arbitrage de promotion : sans ce chiffre, l'arbitre unique est une intuition |
| #938 | — | garde-chemins-api sous-compte : les gabarits à deux interpolations lui échappent |
| #940 | — | La branche déployée n'exécute jamais la campagne e2e : 7 specs sur 113 |
| #942 | — | Campagne e2e : 2 échecs restants, tous deux des décisions |
| #954 | — | La base de recette grossit de ~640 organisations par campagne : le gate se dégrade tout seul |
| #955 | — | 630 lignes de monde de scénario que personne n'importe, et dont le message d'erreur envoie dans le … |
| #957 | — | Le gate integration est inscrit vert et rouge en CI : sept tests de vote en AG refusés en 403 |
| #958 | — | garde_paniques_en_production compte les commentaires : expliquer un correctif fait monter le clique… |
| #959 | — | Aucune garde ne confronte les ancres des personas au code : journal-entry-form a survécu à son prop… |
| #970 | — | Tri du Gantt v0.1.0 : l'état des issues ne reflète pas l'état du code |
| #1039 | — | fix(hooks): le pre-push vérifie l'arbre des conteneurs de dev, pas le commit poussé |
| #1048 | — | ci(make): le Playwright de make ci n'est pas bloquant, 155 échecs passent en vert |
| #1053 | — | ci(security): audits et lint IaC rouges, la promotion sur main est bloquée |
| #1088 | — | test(e2e): 3 scénarios Documentation Vivante rouges dans une étape non bloquante |
| #1093 | — | fix(hooks): l'export OpenAPI vide openapi.json quand il échoue et cache l'erreur |
| #1140 | — | ci(build): binaires périmés entre worktrees qui partagent un volume de build |
| #1141 | — | fix(hooks): le pre-commit indexe aussi les liens symboliques non suivis |
| #1142 | — | ci: un barrage rouge sur feature/dev ne prévient personne |
| #1144 | — | fix(hooks): un push coupé après un hook vert d'une heure et demie |
| #1149 | — | ci: les gates scriptés du barrage ne tournent ni au pre-push ni sur les PR |

### Track P — Droits, comptes et exploitation, relevés de septembre à novembre (25)

Droits par rôle, second facteur, cloisonnement des écritures, listes non
paginées et textes publiés. Plusieurs semblent corrigées : le PO ferme sur
preuve.

| Issue | Prio | Intitulé |
|---|---|---|
| #943 | — | /organizations ignore per_page et rend toute la table : 8,2 s sur /admin/acps |
| #953 | — | GET /users rend la table entière : 2,4 Mo et 667 ms pour un écran d'administration |
| #960 | — | Le rôle « admin » existe côté frontend et n'existe pas côté backend : aucun compte ne peut le porter |
| #961 | — | Le message « aucun écran pour ce rôle » est inatteignable : sept rôles atterrissent sur la page com… |
| #962 | — | Le modérateur communauté ne peut modérer aucun module : permissions.ts et guards.ts se contredisent |
| #1049 | — | docs: doc.koprogo.com décrit comme acquis ce qui ne l'est pas encore |
| #1054 | — | docs(droit): renvois 577-x à renuméroter en Livre 3, table de correspondance à valider |
| #1108 | — | Inscription publique : créer uniquement un compte copropriétaire |
| #1113 | — | Vote en AG : seul l'auteur d'une voix la modifie |
| #1118 | — | Paiements : l'encaissement revient au syndic et au comptable mandatés par l'ACP |
| #1120 | — | Vote par procuration : la procuration doit être enregistrée pour l'assemblée |
| #1122 | — | Rôles : un syndic n'attribue que les rôles de sa copropriété |
| #1124 | — | Outils MCP : mêmes gardes de périmètre que les routes HTTP |
| #1126 | — | Titularité des lots : réservée au syndic du cabinet et au superadmin |
| #1129 | — | Cloisonnement des écritures : résolutions, documents, dépenses, sondages |
| #1131 | — | Émission des liens magiques : périmètre du cabinet |
| #1134 | — | Paiements : saisie par l'encodeur comptable |
| #1135 | — | Connexion : second facteur en deux étapes, réinitialisation par le superadmin |
| #1136 | — | Convocations : suivi d'ouverture par jeton signé |
| #1143 | — | deploy: chaque déploiement coupe le backend |
| #1145 | — | Réglages : activer et désactiver son second facteur |
| #1146 | — | Rôles : ne plus reconnaître « admin », qui n'existe pas |
| #1151 | — | MCP : list_owners rend les copropriétaires de l'immeuble demandé |
| #1155 | — | Fermer l'inscription publique : comptes créés par l'administrateur uniquement |
| #1173 | — | [Chapeau] 88 constats de la revue des personas — release 0.1.0 |

### Track L — Longue portée (16)

Issues prévues en 0.5 à 0.7, ramenées au périmètre le 2026-12-22. Elles ne
retiennent pas le tag (A1).

| Issue | Prio | Intitulé |
|---|---|---|
| #428 | critical | Méta — Simulation organisation produit complète multi-cadres (TOGAF + Essential SAFe + Nexus + Scru… |
| #109 | medium | feat: IoT Integration Platform (MQTT Broker + TimescaleDB) |
| #48 | low | feat: Implement strong authentication for voting (itsme, eID) |
| #94 | low | feat: AI Features (OCR, Predictions, Anomaly Detection, Chatbot) |
| #98 | low | feat: Native Mobile App (iOS/Android) with Biometric Auth |
| #111 | low | feat: Public API v2 + SDK Multi-langages + Marketplace |
| #266 | low | feat(infra): Provisionning cluster K3s sur OVH avec Terraform + OpenStack |
| #267 | low | feat(infra): Provisionning K3s avec Ansible (installation + hardening) |
| #268 | low | feat(infra): GitOps pipeline avec ArgoCD sur K3s |
| #295 | — | Tauri Shell: Application desktop (Windows/macOS/Linux) |
| #296 | — | Tauri Mobile: Application iOS & Android |
| #297 | — | Adapters SQLite: Implémentation Repository traits pour mode local |
| #298 | — | Sync bidirectionnelle SQLite ↔ PostgreSQL (mode offline/online) |
| #299 | — | Workspace Cargo: Extraire crate partagé koprogo-core (Domain + Application) |
| #344 | — | RFC: Test-Driven Emergence + RACE Adoption (Privacy-First, Graph Social) |
| #353 | — | R&D: Crowdlending ACP — financement participatif pour travaux de copropriété |

<!-- INVENTAIRE:FIN -->
