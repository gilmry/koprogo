---
livrable: Epics & User Stories (BMAD phase E — TOGAF Solutions)
projet: KoproGo
jalon: v0.1.0
genere_par: scripts/backlog-structure.py
signature_humaine:
  date: null
  nom: null
  role: null
  etat: >-
    NON SIGNÉ. Périmètre élargi le 2026-12-22 à la demande du PO : toutes les
    issues ouvertes, le rétrofit et les constats des personas. La signature du
    2026-10-20 (107 issues) ne couvre pas cet ajout ; elle reste lisible dans
    l'historique git.
---

# Backlog structuré — v0.1.0

*Épopées et capacités. Généré par `scripts/backlog-structure.py` : ne pas
éditer à la main, la prochaine génération écraserait la correction.*

**202 issues ouvertes et 86 constats sans issue**, 13 épopées, 50 capacités. Classement exhaustif et exclusif : chaque issue appartient à exactement
une capacité, et une issue non classée fait échouer la génération.

## Comment lire ce document

Le WBS classe par **provenance** — d'où vient le ticket. Celui-ci classe
par **capacité** — ce que le produit saura faire quand elle sera tenue.
Les deux servent : le WBS dit le périmètre, celui-ci dit l'ordre et le
coût.

Les épopées de domaine ne sont pas inventées ici : ce sont les **quatre**
**contextes bornés** que `backend/tests/architecture.rs` déclare et dont
il interdit les dépendances croisées. Le backlog dit donc ce que le code
dit déjà.

**Must / Should / Could ordonne, et ne retire rien.** La décision du
2026-12-22 met toutes les issues ouvertes au périmètre du tag ; seul le
superviseur peut la défaire. Un `Could` ici veut dire « en dernier », pas
« hors release ».

Les constats `SEC`, `TST`, `CNF`, `UX`, `EXP`, `MAR` viennent de la revue
des personas du 2026-12-22, et `RET` du rétrofit (ADR 0061). Un constat
**réservé** décrit une faille non corrigée : son détail n'est pas ici.

Taille `P` : issue chapeau, comptée dans ses filles. Taille `X` : à
découper, **non chiffrée**. « à fermer ? » : un commit la cite comme
corrigée ; le PO ferme, sur preuve.

Une capacité est **tenue** quand ses issues sont fermées *et* qu'un test
la traverse de bout en bout. Une fonctionnalité codée n'est pas une
capacité disponible.

## Préparation des stories

Une capacité **structurée** n'est pas une capacité **prête**. La Méthode
Foyer pose huit éléments sans lesquels une story n'entre pas en
fabrication ; le Scrum Master de conception l'écrit sans détour :
« aucune story n'est prête sans elles ».

| Élément | Ce qu'il pré-engage |
|---|---|
| Récit *En tant que… je veux… afin de…* | à qui ça sert, donc ce qu'on peut retirer |
| Critères Gherkin | le critère, **avant** la génération |
| `@happy` | le chemin nominal |
| `@negative` | les entrées invalides et les échecs attendus |
| `@edge` | les bornes : vide, max, concurrence |
| `@security` | abus, injection, autorisation |
| Couche(s) | où le code atterrit, donc quelles gardes s'appliquent |
| Taille + tours | le coût, sur les deux axes |

**64 issues sur 202** portent les huit. Le relevé
d'origine, avant ce travail, donnait **zéro**.

Le chiffre n'est pas écrit à la main : `scripts/backlog-pret.py` le relève
à chaque exécution, et cette page est générée. Un taux de préparation
recopié vieillit en trois jours sans que personne s'en aperçoive — c'est
arrivé à la section « Ordre d'exécution » du WBS, dont les quatre
premières étapes désignent des issues toutes fermées.

Le script cherche des marqueurs de **forme**, pas du sens : une issue qui
écrit `@security` au-dessus d'un critère creux est comptée. C'est une
**borne haute**, jamais un verdict.

### Le neuvième élément, propre à ce dépôt : le témoin

Un test écrit après coup peut ne rien garder. Une assertion du banc
mobile comparait `document.scrollWidth` à `window.innerWidth`, deux
valeurs qui grandissent ensemble : elle **ne pouvait pas échouer**, et
cachait un vrai débordement. Toute story livrée ici porte donc : **le
défaut est remis, et le test doit échouer.**

### La règle de préparation

Une story est mise au gabarit **quand elle devient la prochaine étape**,
pas trois semaines avant. Préparer les 84 d'un coup serait une correction
de masse — ce que la méthode range parmi les gestes qui retirent à
l'humain les moyens d'assumer — et produirait 84 stories creuses.

### Sprint 0 : la story habilitante est fermée

BMAD pose que pour un archétype *full-stack*, le Sprint 0 inclut
**obligatoirement** le harnais de contrat API, et que sur un projet
existant qui en manque, c'est une story de correction structurelle qui
**bloque le reste du backlog**.

Vérifié : #765 est fermée. Les dix-sept routes `/expenses` et `/invoices`
hors contrat OpenAPI — celles qui avaient laissé `line_items` se perdre en
silence — y sont. Le backlog n'est pas bloqué à ce titre.

## E1 — Copropriété — le jumeau juridique

`epic:copropriete` · 34 issues · 29.25 j · 117 tours

Le contexte borné qui ne dépend de rien : ce que la loi belge dit d'une assemblée, d'un lot, d'une voix. Une erreur ici n'est pas un défaut d'affichage, c'est une décision annulable.

### C1.1 — Une assemblée générale aboutit, de la convocation au PV

**Must** · `cap:C1.1` · 8 issues, 5 constats · 10.00 j · 40 tours · **3/8 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#576](https://github.com/gilmry/koprogo/issues/576) | [Story 4.1] [cluster-coord] Meeting.mode hybrid + quorum agrégé Decimal | L | oui |
| [#577](https://github.com/gilmry/koprogo/issues/577) | [Story 4.2] Vote distant auth_method strong (itsme/eID) — closes #48 | L | oui |
| [#581](https://github.com/gilmry/koprogo/issues/581) | [Story 4.6] Résolution EvaluationContractors AGO auto non retirable | M | oui |
| [#1004](https://github.com/gilmry/koprogo/issues/1004) | Aucun vote n'est possible en AG, ni par le copropriétaire ni encodé par le sy… | L | manque 8/8 |
| [#1005](https://github.com/gilmry/koprogo/issues/1005) | Une convocation envoyée disparaît au rechargement (404) | M | manque 8/8 |
| [#1006](https://github.com/gilmry/koprogo/issues/1006) | Impossible de saisir l'ordre du jour avant la validation du quorum : la convo… | M | manque 8/8 |
| [#1015](https://github.com/gilmry/koprogo/issues/1015) | La checklist de clôture d'AG affiche des clés brutes et n'est pas rafraîchie | S | manque 8/8 |
| [#1084](https://github.com/gilmry/koprogo/issues/1084) | Les emails de convocation ne partent pas : mark_email_sent() sans envoi | M | manque 6/8 |
| TST-09 | Aligner les contrôles de procuration faits au vote et à la clôture | M | à écrire |
| TST-10 | Trancher le quorum à 50 % pile, traité différemment à l'ouverture et à la clôture | S | à écrire |
| UX-07 | Conserver l'heure quand le syndic reporte une assemblée | S | à écrire |
| UX-08 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| UX-10 | Permettre aux copropriétaires de demander une assemblée extraordinaire (1/5 des quotités) | L | à écrire |

### C1.2 — Le procès-verbal fait foi

**Should** · `cap:C1.2` · 2 issues, 0 constats · 2.00 j · 8 tours · **2/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#578](https://github.com/gilmry/koprogo/issues/578) | [Story 4.3] Minutes (PV) + 2 signatures eIDAS qualifiées | L | oui |
| [#579](https://github.com/gilmry/koprogo/issues/579) | [Story 4.4] Adapter ElectronicSignatureProvider (port + 3 adapters eID/itsme/… | L | oui |

### C1.3 — Le registre légal atteste ce qu'il déclare

**Must** · `cap:C1.3` · 1 issues, 0 constats · 0.75 j · 3 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#846](https://github.com/gilmry/koprogo/issues/846) | Onze tables et une vue existent en base et ne sont lues par aucun code, dont … | M | oui |

### C1.4 — Les organes de contrôle existent

**Could** · `cap:C1.4` · 4 issues, 0 constats · 3.00 j · 12 tours · **2/4 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#582](https://github.com/gilmry/koprogo/issues/582) | [Story 4.7] CdC membre élu + action create_alert | M | oui |
| [#583](https://github.com/gilmry/koprogo/issues/583) | [Story 4.8] [cluster-coord] CommissaireAuxComptes + VerificationCertificate | L | oui |
| [#980](https://github.com/gilmry/koprogo/issues/980) | Élection du conseil : la règle d'un an n'est annoncée nulle part, son refus s… | M | manque 8/8 |
| [#1019](https://github.com/gilmry/koprogo/issues/1019) | L'élection d'un conseil de copropriété est refusée sous 20 lots, alors que l'… | S | manque 8/8 |

### C1.5 — L'état daté a un destinataire identifié

**Should** · `cap:C1.5` · 1 issues, 1 constats · 1.75 j · 7 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#855](https://github.com/gilmry/koprogo/issues/855) | Le notaire n'a pas d'identité : l'état daté est servi à qui connaît la référe… | L | oui |
| TST-05 | Contrôler la complétude de l'état daté avant de le marquer généré | M | à écrire |

### C1.6 — Un incident se signale, se confie et se clôt avec son rapport

**Should** · `cap:C1.6` · 2 issues, 1 constats · 2.00 j · 8 tours · **0/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#977](https://github.com/gilmry/koprogo/issues/977) | Trois des cinq transitions d'un incident sont mortes : resolve, cancel et reo… | M | manque 8/8 |
| [#1017](https://github.com/gilmry/koprogo/issues/1017) | Le rapport saisi à la résolution d'un ticket n'apparaît pas sur sa fiche | S | manque 8/8 |
| UX-12 | Rendre atteignable le dépôt de plainte (témoins, preuves) depuis les tickets | M | à écrire |

### C1.7 — La copropriété survit au changement de syndic

**Must** · `cap:C1.7` · 11 issues, 1 constats · 7.25 j · 29 tours · **0/11 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1046](https://github.com/gilmry/koprogo/issues/1046) | v0.1.0 : l'ACP au centre, portabilité et isolation | P | manque 4/8 |
| [#1056](https://github.com/gilmry/koprogo/issues/1056) | Lot 1 — Filet de caractérisation du transfert d'ACP (tests rouges d'abord) | P | manque 8/8 |
| [#1057](https://github.com/gilmry/koprogo/issues/1057) | Lot 2 — Mandat persistant du syndic | P | manque 8/8 |
| [#1058](https://github.com/gilmry/koprogo/issues/1058) | Lot 3 — Accès par mandat actif | P | manque 8/8 |
| [#1068](https://github.com/gilmry/koprogo/issues/1068) | Aucun test ne prouve le transfert d'une ACP entre syndics | M | manque 4/8 |
| [#1069](https://github.com/gilmry/koprogo/issues/1069) | Le mandat du syndic n'existe pas en base | L | manque 8/8 |
| [#1070](https://github.com/gilmry/koprogo/issues/1070) | Le transfert écrase l'organisation de l'ACP sans historique ni date d'effet | L | manque 7/8 |
| [#1071](https://github.com/gilmry/koprogo/issues/1071) | Supprimer un syndic efface la comptabilité de ses ACP (ON DELETE CASCADE) | M | manque 7/8 |
| [#1072](https://github.com/gilmry/koprogo/issues/1072) | L'accès à une ACP ignore le mandat : seule l'organisation est comparée | L | manque 7/8 |
| [#1073](https://github.com/gilmry/koprogo/issues/1073) | Les copropriétaires perdent l'accès après un transfert : leur accès passe par… | L | manque 6/8 |
| [#1074](https://github.com/gilmry/koprogo/issues/1074) | Une ACP auto-gérée n'est accessible qu'au SuperAdmin | M | manque 6/8 |
| CNF-15 | Livrer un export complet et réutilisable par copropriété | L | à écrire |

### C1.8 — Le produit dit le droit belge tel qu'il est

**Must** · `cap:C1.8` · 5 issues, 0 constats · 2.50 j · 10 tours · **0/5 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1054](https://github.com/gilmry/koprogo/issues/1054) | docs(droit): renvois 577-x à renuméroter en Livre 3, table de correspondance … | M | manque 8/8 |
| [#1062](https://github.com/gilmry/koprogo/issues/1062) | Lot 7 — Exactitude fonctionnelle et juridique | P | manque 8/8 |
| [#1067](https://github.com/gilmry/koprogo/issues/1067) | Le MCP affirme des règles de droit fausses (majorité absolue au-delà de 5 000… | S | à fermer ? |
| [#1085](https://github.com/gilmry/koprogo/issues/1085) | Le taux de pénalité diverge : 8 % dans la doc, 4,5 % dans le code | S | manque 6/8 |
| [#1086](https://github.com/gilmry/koprogo/issues/1086) | Quatre scénarios de legal_compliance.feature sont erronés, et la matrice publ… | M | manque 8/8 |

## E2 — Comptabilité — la charge et sa répartition

`epic:comptabilite` · 11 issues · 11.50 j · 46 tours

Connaît `copropriete` : une charge se répartit sur des quotités, elle ne peut pas les ignorer. L'inverse est faux.

### C2.3 — Les fonds affectés sont une entité, pas une convention

**Could** · `cap:C2.3` · 1 issues, 0 constats · 1.00 j · 4 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#635](https://github.com/gilmry/koprogo/issues/635) | Fonds affectés / thésaurisation : entité Fund dédiée aux travaux d'ampleur (v… | L | oui |

### C2.4 — Le budget appliqué est celui qu'une AG a adopté, fonds de réserve compris

**Must** · `cap:C2.4` · 2 issues, 0 constats · 1.50 j · 6 tours · **0/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1007](https://github.com/gilmry/koprogo/issues/1007) | Un budget peut être « approuvé » en citant une AG future dont la résolution n… | M | manque 8/8 |
| [#1011](https://github.com/gilmry/koprogo/issues/1011) | Le budget n'a pas de fonds de réserve | M | manque 8/8 |

### C2.5 — La comptabilité d'une ACP est juste et lisible

**Must** · `cap:C2.5` · 8 issues, 2 constats · 8.00 j · 32 tours · **0/8 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1003](https://github.com/gilmry/koprogo/issues/1003) | Les montants décimaux renvoyés en chaîne s'affichent comme un tiret | M | manque 8/8 |
| [#1008](https://github.com/gilmry/koprogo/issues/1008) | La TVA des factures d'une ACP est comptée « récupérable » (411) au lieu d'êtr… | L | manque 8/8 |
| [#1009](https://github.com/gilmry/koprogo/issues/1009) | L'émission d'un appel de fonds ne génère aucune écriture comptable | L | manque 8/8 |
| [#1010](https://github.com/gilmry/koprogo/issues/1010) | Le bilan suit un modèle de société, pas le PCMN des copropriétés ; pas de bal… | L | manque 8/8 |
| [#1012](https://github.com/gilmry/koprogo/issues/1012) | Un paiement de copropriétaire ne peut pas être partiel | M | manque 8/8 |
| [#1013](https://github.com/gilmry/koprogo/issues/1013) | « Marquer payée » est proposé sur une facture non approuvée, et le refus est … | S | manque 8/8 |
| [#1016](https://github.com/gilmry/koprogo/issues/1016) | Le tableau de bord du syndic affiche un taux d'encaissement de 100 % au lieu … | M | manque 8/8 |
| [#1018](https://github.com/gilmry/koprogo/issues/1018) | Le taux de TVA d'une réparation reste à 21 % par défaut, sans tenir compte de… | M | manque 8/8 |
| TST-02 | Refuser le second envoi d'un appel de fonds et l'envoi d'un appel annulé | M | à écrire |
| TST-08 | Vérifier que la somme des quotes-parts générées égale l'appel de fonds | M | à écrire |

### C2.6 — Un copropriétaire peut régler ce qu'on lui demande

**Must** · `cap:C2.6` · 0 issues, 1 constats · 1.00 j · 4 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| UX-05 | Donner au copropriétaire un vrai moyen de régler ce que « Payer » annonce | L | à écrire |

## E3 — Économie circulaire — les modules communautaires

`epic:economie-circulaire` · 8 issues · 6.50 j · 26 tours

Connaît `copropriete`. SEL, sondages, objets partagés, énergie : la partie du produit qui distingue KoproGo d'un logiciel de syndic.

### C3.1 — Les modules communautaires sont atteignables

**Should** · `cap:C3.1` · 1 issues, 0 constats · 1.00 j · 4 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#779](https://github.com/gilmry/koprogo/issues/779) | Rebrancher les six modules communautaires : 111 points d'entrée servis que le… | L | oui |

### C3.2 — Le syndic a un rôle dans la communauté

**Could** · `cap:C3.2` · 3 issues, 0 constats · 2.00 j · 8 tours · **3/3 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#587](https://github.com/gilmry/koprogo/issues/587) | [Story 5.3] Syndic = community.moderator (RBAC Community SEL/Poll/Notice/Shar… | M | oui |
| [#588](https://github.com/gilmry/koprogo/issues/588) | [Story 5.4] Reservation.on_behalf_of_acp (exception syndic) | M | oui |
| [#589](https://github.com/gilmry/koprogo/issues/589) | [Story 5.5] Comptable (encodeur ET émetteur) 403 sur /community/* | S | oui |

### C3.3 — Une ACP active les modules qu'elle veut

**Could** · `cap:C3.3` · 4 issues, 0 constats · 3.50 j · 14 tours · **4/4 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#585](https://github.com/gilmry/koprogo/issues/585) | [Story 5.1] Table acp_enabled_modules + ModuleGuard middleware + ModuleDisabl… | L | oui |
| [#586](https://github.com/gilmry/koprogo/issues/586) | [Story 5.2] UI ModuleGate.svelte + store enabled_modules | M | oui |
| [#590](https://github.com/gilmry/koprogo/issues/590) | [Story 5.6] Activation/désactivation modules audité + archivage data (jamais … | M | oui |
| [#591](https://github.com/gilmry/koprogo/issues/591) | [Story 5.7] Onboarding modulaire wizard ≤ 5 min | L | oui |

## E4 — Plateforme — identité, périmètre, droits

`epic:plateforme` · 51 issues · 48.00 j · 192 tours

Ne dépend de rien. Qui est l'appelant, ce qu'il a le droit de voir, et ce qu'il peut exiger qu'on efface.

### C4.1 — Toute route décide de l'identité qu'elle reçoit

**Must** · `cap:C4.1` · 13 issues, 10 constats · 14.50 j · 58 tours · **1/13 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#864](https://github.com/gilmry/koprogo/issues/864) | 87 routes prennent une identité sans s'en servir pour décider : supprimer le … | L | oui |
| [#962](https://github.com/gilmry/koprogo/issues/962) | Le modérateur communauté ne peut modérer aucun module : permissions.ts et gua… | S | manque 8/8 |
| [#972](https://github.com/gilmry/koprogo/issues/972) | /legal-rules exige une session alors que sa source est publique : un article … | S | manque 8/8 |
| [#976](https://github.com/gilmry/koprogo/issues/976) | Deux routes lisent les devis et évaluations de n'importe quel prestataire, to… | M | manque 8/8 |
| [#1042](https://github.com/gilmry/koprogo/issues/1042) | Un copropriétaire peut déclarer payée la quote-part de n'importe quel copropr… | M | manque 6/8 |
| [#1113](https://github.com/gilmry/koprogo/issues/1113) | Vote en AG : seul l'auteur d'une voix la modifie | S | à fermer ? |
| [#1118](https://github.com/gilmry/koprogo/issues/1118) | Paiements : l'encaissement revient au syndic et au comptable mandatés par l'ACP | S | à fermer ? |
| [#1120](https://github.com/gilmry/koprogo/issues/1120) | Vote par procuration : la procuration doit être enregistrée pour l'assemblée | S | à fermer ? |
| [#1126](https://github.com/gilmry/koprogo/issues/1126) | Titularité des lots : réservée au syndic du cabinet et au superadmin | S | à fermer ? |
| [#1129](https://github.com/gilmry/koprogo/issues/1129) | Cloisonnement des écritures : résolutions, documents, dépenses, sondages | S | à fermer ? |
| [#1131](https://github.com/gilmry/koprogo/issues/1131) | Émission des liens magiques : périmètre du cabinet | S | à fermer ? |
| [#1134](https://github.com/gilmry/koprogo/issues/1134) | Paiements : saisie par l'encodeur comptable | S | à fermer ? |
| [#1136](https://github.com/gilmry/koprogo/issues/1136) | Convocations : suivi d'ouverture par jeton signé | S | à fermer ? |
| SEC-03 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| SEC-05 | Constat réservé (détail remis au PO hors dépôt) | L | à écrire |
| SEC-06 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-07 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| SEC-08 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-09 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| SEC-10 | Constat réservé (détail remis au PO hors dépôt) | L | à écrire |
| SEC-11 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-12 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| UX-04 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |

### C4.2 — Le périmètre est l'ACP, et il survit à la navigation

**Must** · `cap:C4.2` · 9 issues, 0 constats · 7.25 j · 29 tours · **4/9 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#694](https://github.com/gilmry/koprogo/issues/694) | Scoping user↔ACP absent : un syndic/comptable voit toute l'organisation, pas … | L | oui |
| [#798](https://github.com/gilmry/koprogo/issues/798) | Refonte UX — le périmètre devient l'ACP dans le modèle de données et permissi… | L | oui |
| [#841](https://github.com/gilmry/koprogo/issues/841) | Le périmètre d'immeuble ne survit à aucune navigation : douze écrans le lisen… | M | oui |
| [#868](https://github.com/gilmry/koprogo/issues/868) | Deux sélecteurs d'immeuble coexistent, et partagent un ancrage de recette | S | oui |
| [#969](https://github.com/gilmry/koprogo/issues/969) | Tout 401 déconnecte globalement : ouvrir /booking-detail suffit à perdre sa s… | M | manque 8/8 |
| [#1001](https://github.com/gilmry/koprogo/issues/1001) | La fiche copropriétaire n'est reliée à aucun compte utilisateur : tout l'espa… | L | manque 7/8 |
| [#1021](https://github.com/gilmry/koprogo/issues/1021) | Le bandeau de contexte boucle à environ 95 requêtes par seconde dès qu'un imm… | M | manque 8/8 |
| [#1024](https://github.com/gilmry/koprogo/issues/1024) | L'espace copropriétaire /owner charge indéfiniment | S | manque 8/8 |
| [#1027](https://github.com/gilmry/koprogo/issues/1027) | Un copropriétaire voit les lots et les fiches (emails compris) de tous les co… | L | manque 8/8 |

### C4.4 — Un prestataire reçoit un seul lien

**Should** · `cap:C4.4` · 2 issues, 1 constats · 2.50 j · 10 tours · **1/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#835](https://github.com/gilmry/koprogo/issues/835) | Deux systèmes de liens magiques parallèles : le prestataire reçoit deux liens… | L | oui |
| [#1002](https://github.com/gilmry/koprogo/issues/1002) | Pas de rôle ni d'annuaire de prestataires : devis et assignation d'un ticket … | L | manque 8/8 |
| UX-06 | Accepter la date de validité saisie à l'encodage d'un devis | S | à écrire |

### C4.5 — Les erreurs sont typées, pas classées par sous-chaînes

**Should** · `cap:C4.5` · 2 issues, 0 constats · 2.00 j · 8 tours · **2/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#555](https://github.com/gilmry/koprogo/issues/555) | EPIC: migrer Result<_, String> → Result<_, AppError> (1263 violations, CRITIC… | L | oui |
| [#762](https://github.com/gilmry/koprogo/issues/762) | Typer les erreurs applicatives au lieu de les classer par sous-chaînes | L | oui |

### C4.6 — Chaque donnée métier est rattachée à son ACP

**Must** · `cap:C4.6` · 6 issues, 0 constats · 5.00 j · 20 tours · **0/6 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1059](https://github.com/gilmry/koprogo/issues/1059) | Lot 4 — acp_id sur toutes les tables métier | P | manque 8/8 |
| [#1075](https://github.com/gilmry/koprogo/issues/1075) | Comptabilité rattachée à l'organisation : accounts, journal_entry_lines, paym… | L | manque 8/8 |
| [#1076](https://github.com/gilmry/koprogo/issues/1076) | Copropriétaires rattachés à l'organisation : owners sans acp_id | L | manque 7/8 |
| [#1077](https://github.com/gilmry/koprogo/issues/1077) | Exploitation rattachée à l'organisation : tickets, work_reports, technical_in… | L | manque 7/8 |
| [#1078](https://github.com/gilmry/koprogo/issues/1078) | Communautaire rattaché à l'organisation : energy_campaigns, challenges, achie… | L | manque 7/8 |
| [#1079](https://github.com/gilmry/koprogo/issues/1079) | Traçabilité rattachée à l'organisation : audit_logs, notifications sans acp_id | L | manque 7/8 |

### C4.7 — L'isolation entre ACP est tenue par la base

**Must** · `cap:C4.7` · 4 issues, 0 constats · 2.75 j · 11 tours · **0/4 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1060](https://github.com/gilmry/koprogo/issues/1060) | Lot 5 — RLS par ACP (après la gate review du 3/12) | P | manque 8/8 |
| [#1080](https://github.com/gilmry/koprogo/issues/1080) | Le RLS est désactivé depuis la migration 20250103000002 | L | manque 7/8 |
| [#1081](https://github.com/gilmry/koprogo/issues/1081) | L'application se connecte avec le rôle propriétaire du schéma, ce qui contour… | M | manque 7/8 |
| [#1082](https://github.com/gilmry/koprogo/issues/1082) | Cadrage : les ports reçoivent un &PgPool au lieu d'une transaction de portée | L | manque 8/8 |

### C4.8 — Le MCP applique les mêmes droits que l'API

**Must** · `cap:C4.8` · 6 issues, 2 constats · 4.00 j · 16 tours · **0/6 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1055](https://github.com/gilmry/koprogo/issues/1055) | Lot 0 — Sécurité et exactitude du MCP | P | manque 8/8 |
| [#1063](https://github.com/gilmry/koprogo/issues/1063) | Le MCP ne vérifie pas le périmètre de l'appelant | S | manque 6/8 |
| [#1065](https://github.com/gilmry/koprogo/issues/1065) | Des outils MCP répondent « enregistré » sans rien écrire (ag_vote, appel_de_f… | S | à fermer ? |
| [#1066](https://github.com/gilmry/koprogo/issues/1066) | Des outils MCP renvoient des données codées en dur (energie_campagne_list, al… | S | à fermer ? |
| [#1124](https://github.com/gilmry/koprogo/issues/1124) | Outils MCP : mêmes gardes de périmètre que les routes HTTP | S | à fermer ? |
| [#1151](https://github.com/gilmry/koprogo/issues/1151) | MCP : list_owners rend les copropriétaires de l'immeuble demandé | S | à fermer ? |
| SEC-13 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| CNF-12 | Encadrer l'accès des assistants IA aux données personnelles et mener une analyse d'impact | M | à écrire |

### C4.9 — Compte, rôle et session sont sûrs de bout en bout

**Must** · `cap:C4.9` · 9 issues, 8 constats · 10.00 j · 40 tours · **0/9 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#960](https://github.com/gilmry/koprogo/issues/960) | Le rôle « admin » existe côté frontend et n'existe pas côté backend : aucun c… | S | à fermer ? |
| [#961](https://github.com/gilmry/koprogo/issues/961) | Le message « aucun écran pour ce rôle » est inatteignable : sept rôles atterr… | S | à fermer ? |
| [#1064](https://github.com/gilmry/koprogo/issues/1064) | Un admin sans organisation est traité comme SuperAdmin | S | à fermer ? |
| [#1108](https://github.com/gilmry/koprogo/issues/1108) | Inscription publique : créer uniquement un compte copropriétaire | S | à fermer ? |
| [#1122](https://github.com/gilmry/koprogo/issues/1122) | Rôles : un syndic n'attribue que les rôles de sa copropriété | S | à fermer ? |
| [#1135](https://github.com/gilmry/koprogo/issues/1135) | Connexion : second facteur en deux étapes, réinitialisation par le superadmin | S | à fermer ? |
| [#1145](https://github.com/gilmry/koprogo/issues/1145) | Réglages : activer et désactiver son second facteur | S | à fermer ? |
| [#1146](https://github.com/gilmry/koprogo/issues/1146) | Rôles : ne plus reconnaître « admin », qui n'existe pas | S | à fermer ? |
| [#1155](https://github.com/gilmry/koprogo/issues/1155) | Fermer l'inscription publique : comptes créés par l'administrateur uniquement | S | à fermer ? |
| SEC-01 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-02 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-14 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| SEC-15 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |
| UX-01 | Ouvrir sans session « Mot de passe oublié » et la politique de confidentialité | S | à écrire |
| UX-02 | Définir le premier accès après création du compte : invitation, mot de passe, réinitialisation | L | à écrire |
| UX-03 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| UX-14 | Revenir à l'élément demandé après la connexion | S | à écrire |

## T1 — Refonte UX — épopée habilitante

`epic:ux` · 22 issues · 19.50 j · 78 tours

Ne livre aucune capacité métier : elle rend les autres atteignables. BMAD la range parmi les stories transverses, pas parmi les épopées de domaine, et l'ordre compte.

### C5.1 — Le socle visuel : jetons, icônes, libellés traduits

**Should** · `cap:C5.1` · 11 issues, 4 constats · 9.25 j · 37 tours · **2/11 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#797](https://github.com/gilmry/koprogo/issues/797) | Refonte UX — jetons de design et jeu d'icônes SVG : remplacer les émojis qui … | L | oui |
| [#834](https://github.com/gilmry/koprogo/issues/834) | 362 libellés de gabarit écrits en dur : les quatre langues s'arrêtent aux toasts | L | oui |
| [#968](https://github.com/gilmry/koprogo/issues/968) | Balayage du syndic : /legal-rules jette each_key_duplicate, /contractor et /c… | M | manque 8/8 |
| [#971](https://github.com/gilmry/koprogo/issues/971) | Le lien « Voir la règle → » ne s'affiche jamais : aucun appelant de CadreLega… | S | manque 8/8 |
| [#975](https://github.com/gilmry/koprogo/issues/975) | 24 contradictions entre menus et routes, pas seulement pour le modérateur | M | manque 8/8 |
| [#1014](https://github.com/gilmry/koprogo/issues/1014) | La bannière de conformité d'un immeuble n'est pas rafraîchie après l'ajout d'… | S | manque 8/8 |
| [#1020](https://github.com/gilmry/koprogo/issues/1020) | Des UUID s'affichent à la place des noms (organisation, immeuble) | S | manque 8/8 |
| [#1022](https://github.com/gilmry/koprogo/issues/1022) | Menus superadmin et syndic incohérents selon le contexte (404 et redirections) | M | manque 8/8 |
| [#1023](https://github.com/gilmry/koprogo/issues/1023) | Le formulaire copropriétaire affiche adresse, code postal et ville comme opti… | S | manque 8/8 |
| [#1025](https://github.com/gilmry/koprogo/issues/1025) | L'invite d'installation PWA revient à chaque page et masque les boutons des d… | S | manque 8/8 |
| [#1026](https://github.com/gilmry/koprogo/issues/1026) | Le panneau des notifications du copropriétaire est coupé à gauche de l'écran | S | manque 8/8 |
| UX-09 | Dégager l'onglet « Plus » du bouton d'aide qui le recouvre sur mobile | S | à écrire |
| UX-11 | Montrer au copropriétaire les coordonnées de son syndic | S | à écrire |
| UX-13 | Réparer les liens vers le détail d'un paiement et vers la fiche d'un copropriétaire relancé | S | à écrire |
| UX-15 | Rebrancher trois boutons sans effet : ticket supprimé, offre SEL annulée, décision démarrée | S | à écrire |

### C5.2 — Le contrat de tests tient la refonte

**Must** · `cap:C5.2` · 1 issues, 0 constats · 1.00 j · 4 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#802](https://github.com/gilmry/koprogo/issues/802) | Refonte UX — adapter les tests sans en supprimer les règles produit qu'ils en… | L | oui |

### C5.3 — Les huit maquettes sont implémentées

**Could** · `cap:C5.3` · 10 issues, 0 constats · 9.25 j · 37 tours · **10/10 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#556](https://github.com/gilmry/koprogo/issues/556) | [EPIC] Refonte UX multi-rôle + modèle ACP — pipeline Maury (39 stories, 7 sli… | L | oui |
| [#818](https://github.com/gilmry/koprogo/issues/818) | Refonte UX — importer et implémenter la maquette Claude Design « Koprogo Revi… | L | oui |
| [#820](https://github.com/gilmry/koprogo/issues/820) | Refonte UX — importer et implémenter la maquette Claude Design « Roles Mobile… | L | oui |
| [#821](https://github.com/gilmry/koprogo/issues/821) | Refonte UX — importer et implémenter la maquette Claude Design « Admin Dashbo… | M | oui |
| [#822](https://github.com/gilmry/koprogo/issues/822) | Refonte UX — importer et implémenter la maquette Claude Design « Accountant D… | M | oui |
| [#823](https://github.com/gilmry/koprogo/issues/823) | Refonte UX — importer et implémenter la maquette Claude Design « KoproSidebar… | L | oui |
| [#824](https://github.com/gilmry/koprogo/issues/824) | Refonte UX — importer et implémenter la maquette Claude Design « Owner Mobile… | L | oui |
| [#825](https://github.com/gilmry/koprogo/issues/825) | Refonte UX — importer et implémenter la maquette Claude Design « Mobile First… | L | oui |
| [#826](https://github.com/gilmry/koprogo/issues/826) | Refonte UX — importer et implémenter la maquette Claude Design « Syndic Dashb… | L | oui |
| [#827](https://github.com/gilmry/koprogo/issues/827) | Refonte UX — importer et implémenter la maquette Claude Design « Lists (moder… | M | oui |

## T2 — Accessibilité et mobile

`epic:accessibilite` · 1 issues · 0.75 j · 3 tours

La cible est mobile-first et l'application est écrite desktop-first. L'écart n'est pas cosmétique : il rend des capacités inatteignables.

### C6.1 — L'audit d'accessibilité voit les écrans authentifiés

**Should** · `cap:C6.1` · 1 issues, 0 constats · 0.75 j · 3 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#592](https://github.com/gilmry/koprogo/issues/592) | [Story 5.8] Gate CI a11y axe-core + data-testid + Lighthouse | M | oui |

## T3 — Harnais de recette

`epic:recette` · 24 issues · 25.75 j · 103 tours

Sprint 0 continué. Ce qui permet de BOUCLER : sans lui, aucune autre capacité ne peut être déclarée tenue.

### C7.1 — La recette peut se connecter et s'exécuter

**Must** · `cap:C7.1` · 6 issues, 0 constats · 3.50 j · 14 tours · **1/6 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#880](https://github.com/gilmry/koprogo/issues/880) | Le gate e2e mesure contre un backend en hot reload : une recompilation en cou… | M | oui |
| [#942](https://github.com/gilmry/koprogo/issues/942) | Campagne e2e : 2 échecs restants, tous deux des décisions | S | manque 6/8 |
| [#954](https://github.com/gilmry/koprogo/issues/954) | La base de recette grossit de ~640 organisations par campagne : le gate se dé… | S | à fermer ? |
| [#955](https://github.com/gilmry/koprogo/issues/955) | 630 lignes de monde de scénario que personne n'importe, et dont le message d'… | S | à fermer ? |
| [#966](https://github.com/gilmry/koprogo/issues/966) | Characterization E2E Gate rouge depuis le 2026-09-14 | M | manque 8/8 |
| [#983](https://github.com/gilmry/koprogo/issues/983) | check-no-local-helpers.sh est rouge depuis quatre mois et rien ne l'exécute | S | manque 8/8 |

### C7.2 — La taxonomie des tests est la gate de release

**Should** · `cap:C7.2` · 3 issues, 0 constats · 2.25 j · 9 tours · **2/3 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#427](https://github.com/gilmry/koprogo/issues/427) | Validation — taxonomie tests 4 catégories + revue humaine+Cowork comme gate r… | L | oui |
| [#875](https://github.com/gilmry/koprogo/issues/875) | Mesurer le coût d'un arbitrage de promotion : sans ce chiffre, l'arbitre uniq… | M | manque 8/8 |
| [#913](https://github.com/gilmry/koprogo/issues/913) | Relire une promotion à l'envers de la pyramide : la vitrine d'abord, les test… | S | oui |

### C7.3 — La boucle d'agents peut tourner

**Must** · `cap:C7.3` · 1 issues, 0 constats · 1.00 j · 4 tours · **0/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#999](https://github.com/gilmry/koprogo/issues/999) | Rétrofit de KoproGo avec l'autopilote Foyer (porte rétrofit du jalon zéro) | L | manque 7/8 |

### C7.4 — Un même jeu de gates en local, sur feature/dev et sur main

**Must** · `cap:C7.4` · 14 issues, 13 constats · 19.00 j · 76 tours · **1/14 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#938](https://github.com/gilmry/koprogo/issues/938) | garde-chemins-api sous-compte : les gabarits à deux interpolations lui échappent | S | manque 8/8 |
| [#940](https://github.com/gilmry/koprogo/issues/940) | La branche déployée n'exécute jamais la campagne e2e : 7 specs sur 113 | M | manque 8/8 |
| [#957](https://github.com/gilmry/koprogo/issues/957) | Le gate integration est inscrit vert et rouge en CI : sept tests de vote en A… | S | à fermer ? |
| [#958](https://github.com/gilmry/koprogo/issues/958) | garde_paniques_en_production compte les commentaires : expliquer un correctif… | S | à fermer ? |
| [#959](https://github.com/gilmry/koprogo/issues/959) | Aucune garde ne confronte les ancres des personas au code : journal-entry-for… | S | à fermer ? |
| [#1039](https://github.com/gilmry/koprogo/issues/1039) | fix(hooks): le pre-push vérifie l'arbre des conteneurs de dev, pas le commit … | M | manque 8/8 |
| [#1048](https://github.com/gilmry/koprogo/issues/1048) | ci(make): le Playwright de make ci n'est pas bloquant, 155 échecs passent en … | M | manque 8/8 |
| [#1088](https://github.com/gilmry/koprogo/issues/1088) | test(e2e): 3 scénarios Documentation Vivante rouges dans une étape non bloquante | M | manque 8/8 |
| [#1093](https://github.com/gilmry/koprogo/issues/1093) | fix(hooks): l'export OpenAPI vide openapi.json quand il échoue et cache l'erreur | S | oui |
| [#1140](https://github.com/gilmry/koprogo/issues/1140) | ci(build): binaires périmés entre worktrees qui partagent un volume de build | M | manque 8/8 |
| [#1141](https://github.com/gilmry/koprogo/issues/1141) | fix(hooks): le pre-commit indexe aussi les liens symboliques non suivis | S | manque 8/8 |
| [#1142](https://github.com/gilmry/koprogo/issues/1142) | ci: un barrage rouge sur feature/dev ne prévient personne | S | manque 8/8 |
| [#1144](https://github.com/gilmry/koprogo/issues/1144) | fix(hooks): un push coupé après un hook vert d'une heure et demie | M | manque 8/8 |
| [#1149](https://github.com/gilmry/koprogo/issues/1149) | ci: les gates scriptés du barrage ne tournent ni au pre-push ni sur les PR | M | manque 8/8 |
| SEC-04 | Rendre la garde automatique de cloisonnement plus précise | M | à écrire |
| TST-03 | Faire échouer les scénarios BDD dont une étape n'est pas définie | M | à écrire |
| TST-04 | Remplacer les étapes BDD qui n'affirment rien | L | à écrire |
| TST-06 | Rendre décisifs les tests d'API sans assertion ou trop permissifs | L | à écrire |
| TST-07 | Exécuter en CI les 4 harnais d'intégration que la garde ne voit pas | S | à écrire |
| TST-12 | Réactiver ou retirer les tests Playwright désactivés | M | à écrire |
| TST-14 | Faire tourner les suites MCP et grille, ou les retirer | S | à écrire |
| TST-15 | Installer un catalogue de mutants déclarés | M | à écrire |
| EXP-01 | Réactiver GitHub Actions : aucun commit n'est construit ni déployé depuis le gel du 16-12 | S | à écrire |
| RET-01 | Entrée unique harness/ci.sh et AGENTS.md, sous les noms de gates Foyer | M | à écrire |
| RET-02 | Plancher : secrets triés, SBOM, réversibilité exécutée des nouvelles migrations | L | à écrire |
| RET-03 | Modèle de menaces SEC-xxx et gate trace-sec sur les frontières de confiance | L | à écrire |
| RET-04 | SAST et fuzz du contrat, d'abord en rapport trié | L | à écrire |

## T4 — Documentation vivante multi-persona

`epic:doc-vivante` · 19 issues · 13.25 j · 53 tours

Vient après que les parcours fonctionnent : filmer un écran qui casse produit une documentation périmée le jour de sa livraison.

### C8.1 — Les six parcours par persona sont filmés

**Could** · `cap:C8.1` · 5 issues, 0 constats · 4.00 j · 16 tours · **4/5 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#805](https://github.com/gilmry/koprogo/issues/805) | Documentation vivante multi-persona : expliquer le logiciel par rôle, sur le … | M | oui |
| [#806](https://github.com/gilmry/koprogo/issues/806) | Documentation vivante — parcours du SYNDIC, de la première connexion à la clô… | L | oui |
| [#808](https://github.com/gilmry/koprogo/issues/808) | Documentation vivante — parcours du COMPTABLE, le rôle le mieux cadré du produit | M | oui |
| [#809](https://github.com/gilmry/koprogo/issues/809) | Documentation vivante — parcours de l'ADMINISTRATEUR : ce qu'il crée, et ce q… | M | oui |
| [#974](https://github.com/gilmry/koprogo/issues/974) | Cinq parcours filmés sur sept ne cliquent jamais : ils regardent des écrans | M | manque 8/8 |

### C8.2 — Les quatre workflows transverses sont filmés

**Could** · `cap:C8.2` · 4 issues, 0 constats · 3.25 j · 13 tours · **4/4 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#810](https://github.com/gilmry/koprogo/issues/810) | Workflow multi-persona — le cycle de vie d'une assemblée générale, du syndic … | L | oui |
| [#811](https://github.com/gilmry/koprogo/issues/811) | Workflow multi-persona — le circuit d'une facture, du fournisseur au copropri… | M | oui |
| [#812](https://github.com/gilmry/koprogo/issues/812) | Workflow multi-persona — la naissance d'une copropriété, de l'administrateur … | M | oui |
| [#817](https://github.com/gilmry/koprogo/issues/817) | Workflow multi-persona — le ticket, du copropriétaire qui signale au prestata… | M | oui |

### C8.3 — Les cent specs e2e racontent le produit par persona

**Could** · `cap:C8.3` · 1 issues, 0 constats · 1.00 j · 4 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#813](https://github.com/gilmry/koprogo/issues/813) | Documentation vivante — restructurer les 100 tests e2e par persona pour que l… | L | oui |

### C8.4 — La documentation est rangée et publiée

**Could** · `cap:C8.4` · 9 issues, 0 constats · 5.00 j · 20 tours · **2/9 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#595](https://github.com/gilmry/koprogo/issues/595) | [Story Tx.3] Documentation docs/agent-activity/ (Tier 2 log) | S | oui |
| [#854](https://github.com/gilmry/koprogo/issues/854) | Ranger la documentation avant la release : 29 markdown à la racine de docs/, … | M | oui |
| [#963](https://github.com/gilmry/koprogo/issues/963) | La vitrine expire au bout de 7 jours alors que la doc est permanente | S | manque 8/8 |
| [#970](https://github.com/gilmry/koprogo/issues/970) | Tri du Gantt v0.1.0 : l'état des issues ne reflète pas l'état du code | S | manque 8/8 |
| [#1030](https://github.com/gilmry/koprogo/issues/1030) | Le tableau d'ordonnancement du backlog structuré est écrit en dur et ignore l… | S | manque 7/8 |
| [#1049](https://github.com/gilmry/koprogo/issues/1049) | docs: doc.koprogo.com décrit comme acquis ce qui ne l'est pas encore | M | manque 8/8 |
| [#1061](https://github.com/gilmry/koprogo/issues/1061) | Lot 6 — Documentation alignée sur le modèle ACP | P | manque 8/8 |
| [#1083](https://github.com/gilmry/koprogo/issues/1083) | La documentation décrit l'ancien modèle par organisation ou un RLS actif | M | manque 8/8 |
| [#1087](https://github.com/gilmry/koprogo/issues/1087) | Les chiffres d'endpoints et de scénarios varient d'une page à l'autre : aucun… | M | manque 8/8 |

## T5 — Ops et infrastructure

`epic:ops` · 15 issues · 20.25 j · 81 tours

Le déploiement, l'IaC, les vulnérabilités, et les garde-fous des agents.

### C9.1 — Le déploiement tient la charge et le partage du réseau

**Should** · `cap:C9.1` · 7 issues, 1 constats · 5.75 j · 23 tours · **3/7 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#453](https://github.com/gilmry/koprogo/issues/453) | Pipeline TLS dispatch dev/integration/staging via OVH DNS-01 | M | oui |
| [#515](https://github.com/gilmry/koprogo/issues/515) | infra: ArgoCD GitOps fresh-cluster deployment fails on 5 gaps (dry-run Docker… | L | oui |
| [#731](https://github.com/gilmry/koprogo/issues/731) | Collision d'alias DNS sur le réseau partagé ecosolva-web : 4 projets exposent… | M | oui |
| [#943](https://github.com/gilmry/koprogo/issues/943) | /organizations ignore per_page et rend toute la table : 8,2 s sur /admin/acps | S | à fermer ? |
| [#953](https://github.com/gilmry/koprogo/issues/953) | GET /users rend la table entière : 2,4 Mo et 667 ms pour un écran d'administr… | S | à fermer ? |
| [#973](https://github.com/gilmry/koprogo/issues/973) | /mcp-chat appelle quatre points d'entrée qui n'existent pas, et Traefik ne ro… | M | manque 8/8 |
| [#1143](https://github.com/gilmry/koprogo/issues/1143) | deploy: chaque déploiement coupe le backend | L | manque 8/8 |
| EXP-08 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |

### C9.2 — L'IaC est testée et relue

**Could** · `cap:C9.2` · 3 issues, 0 constats · 2.50 j · 10 tours · **2/3 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#354](https://github.com/gilmry/koprogo/issues/354) | refactor(infra): Tests IaC manquants — terraform validate, ansible-lint, mole… | L | oui |
| [#355](https://github.com/gilmry/koprogo/issues/355) | refactor(infra): Restructuration IaC — repo séparé, tests, policy-as-code | L | oui |
| [#967](https://github.com/gilmry/koprogo/issues/967) | IaC lint : les rôles backup, hardening et security sont introuvables depuis m… | S | manque 8/8 |

### C9.3 — Les vulnérabilités connues sont fermées

**Should** · `cap:C9.3` · 2 issues, 6 constats · 5.25 j · 21 tours · **1/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#432](https://github.com/gilmry/koprogo/issues/432) | Security — 14 dependabot vulnerabilities sur main (5 high / 3 moderate / 6 low) | M | oui |
| [#1053](https://github.com/gilmry/koprogo/issues/1053) | ci(security): audits et lint IaC rouges, la promotion sur main est bloquée | M | manque 8/8 |
| EXP-02 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| EXP-03 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| EXP-10 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| EXP-11 | Écrire le plan de gestion des vulnérabilités et compléter la politique de divulgation | M | à écrire |
| EXP-13 | Épingler images de base et actions par empreinte, et scanner l'image publiée | M | à écrire |
| EXP-14 | Constat réservé (détail remis au PO hors dépôt) | M | à écrire |

### C9.4 — Les garde-fous des agents sont audités

**Could** · `cap:C9.4` · 2 issues, 0 constats · 2.00 j · 8 tours · **2/2 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#425](https://github.com/gilmry/koprogo/issues/425) | Méta — Garde-fous IA: audit qualité+sécurité IaC, cause racine, plan de reméd… | L | oui |
| [#429](https://github.com/gilmry/koprogo/issues/429) | Méta — Operations runtime: deploy IaC en prod + agents DevOps/SRE/Support/CSI… | L | oui |

### C9.5 — La 0.1.0 est taguée et déployée par Sluis

**Must** · `cap:C9.5` · 1 issues, 0 constats · 0.75 j · 3 tours · **0/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#1000](https://github.com/gilmry/koprogo/issues/1000) | Taguer v0.1.0 et la déployer via Sluis, RELEASE.md à jour | M | manque 7/8 |

### C9.6 — Une donnée réelle se sauvegarde et se restaure

**Must** · `cap:C9.6` · 0 issues, 5 constats · 4.00 j · 16 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| EXP-04 | Installer une sauvegarde automatique hors machine avant d'accueillir une donnée réelle | M | à écrire |
| EXP-05 | Corriger le rôle de sauvegarde : chemin absent, documents non copiés, alerte aveugle | M | à écrire |
| EXP-06 | Rendre le retour arrière possible après migration, et trancher la migration au démarrage | L | à écrire |
| EXP-07 | Versionner le script et le compose réellement déployés, et corriger le runbook | M | à écrire |
| EXP-12 | Mesurer les SLO et recevoir une alerte : aujourd'hui aucune source ne les alimente | M | à écrire |

## T6 — Arbitrages produit en attente

`epic:arbitrage` · 1 issues · 0.50 j · 2 tours

Des questions ouvertes, pas des défauts. La Méthode Foyer les veut en RFC, discutées avant d'être tranchées — jamais tranchées en silence dans le code.

### C10.1 — Le groupe « Communauté » du comptable est tranché

**Must** · `cap:C10.1` · 1 issues, 0 constats · 0.50 j · 2 tours · **1/1 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#856](https://github.com/gilmry/koprogo/issues/856) | Décision produit : le comptable doit-il voir un groupe « Communauté » réduit … | S | oui |

## T7 — Conformité — données personnelles et engagements

`epic:conformite` · 0 issues · 9.00 j · 36 tours

Ce que la personne concernée peut exiger, et ce que les documents publiés affirment. Un avis qualifié valide les points de droit.

### C12.1 — Une personne exerce ses droits sur ses données

**Must** · `cap:C12.1` · 0 issues, 7 constats · 5.00 j · 20 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| CNF-01 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| CNF-02 | Constat réservé (détail remis au PO hors dépôt) | S | à écrire |
| CNF-03 | Étendre l'effacement à toutes les données personnelles, de façon atomique | L | à écrire |
| CNF-04 | Limiter les motifs de refus d'effacement à la situation propre de la personne | M | à écrire |
| CNF-05 | Compléter l'export des données personnelles | M | à écrire |
| CNF-06 | Définir et appliquer les durées de conservation | M | à écrire |
| CNF-07 | Donner un effet réel aux droits de limitation et d'opposition | M | à écrire |

### C12.2 — Les documents publiés disent ce que le produit fait

**Must** · `cap:C12.2` · 0 issues, 6 constats · 4.00 j · 16 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| CNF-08 | Établir un registre des traitements et des sous-traitants fidèle aux flux réels | M | à écrire |
| CNF-09 | Corriger la politique de confidentialité publiée | M | à écrire |
| CNF-10 | Publier les conditions d'utilisation et tracer leur acceptation | M | à écrire |
| CNF-11 | Mettre à jour la procédure de violation de données | M | à écrire |
| CNF-13 | Contrôler les licences des dépendances et clarifier la licence du projet | S | à écrire |
| MAR-11 | Aligner ce que les pages disent de la mesure d'audience et des hébergeurs | S | à écrire |

## T8 — Marché — dire vrai et trouver un premier client

`epic:marche` · 0 issues · 7.00 j · 28 tours

Un besoin non réfuté reste une hypothèse. Rien dans le dépôt ne prouve encore un pilote.

### C13.1 — Les pages publiques disent vrai et ouvrent une entrée

**Must** · `cap:C13.1` · 0 issues, 9 constats · 5.00 j · 20 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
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

### C13.2 — Un premier client est nommé et suivi

**Should** · `cap:C13.2` · 0 issues, 3 constats · 2.00 j · 8 tours · **0/0 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| MAR-06 | Nommer un premier client : rien dans le dépôt ne prouve un pilote, un entretien ou un paiement | M | à écrire |
| MAR-09 | Déclarer le mode de diffusion : communauté ou commerce | S | à écrire |
| MAR-10 | Mesurer l'entonnoir : seules des pages vues existent, aucun événement ni seuil | M | à écrire |

## T9 — Longue portée — au périmètre, en dernier

`epic:longue-portee` · 16 issues · 0.00 j · 0 tours

Issues prévues en 0.5 à 0.7, ramenées dans la 0.1.0 par la décision du 2026-12-22. Trop grosses pour S, M ou L : à découper avant chiffrage.

### C14.1 — Exploiter sur un cluster K3s

**Could** · `cap:C14.1` · 3 issues, 0 constats · 0.00 j · 0 tours · **0/3 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#266](https://github.com/gilmry/koprogo/issues/266) | feat(infra): Provisionning cluster K3s sur OVH avec Terraform + OpenStack | X | manque 8/8 |
| [#267](https://github.com/gilmry/koprogo/issues/267) | feat(infra): Provisionning K3s avec Ansible (installation + hardening) | X | manque 8/8 |
| [#268](https://github.com/gilmry/koprogo/issues/268) | feat(infra): GitOps pipeline avec ArgoCD sur K3s | X | manque 8/8 |

### C14.2 — Fonctionner hors ligne et en application installée

**Could** · `cap:C14.2` · 6 issues, 0 constats · 0.00 j · 0 tours · **0/6 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#98](https://github.com/gilmry/koprogo/issues/98) | feat: Native Mobile App (iOS/Android) with Biometric Auth | X | manque 8/8 |
| [#295](https://github.com/gilmry/koprogo/issues/295) | Tauri Shell: Application desktop (Windows/macOS/Linux) | X | manque 8/8 |
| [#296](https://github.com/gilmry/koprogo/issues/296) | Tauri Mobile: Application iOS & Android | X | manque 8/8 |
| [#297](https://github.com/gilmry/koprogo/issues/297) | Adapters SQLite: Implémentation Repository traits pour mode local | X | manque 8/8 |
| [#298](https://github.com/gilmry/koprogo/issues/298) | Sync bidirectionnelle SQLite ↔ PostgreSQL (mode offline/online) | X | manque 8/8 |
| [#299](https://github.com/gilmry/koprogo/issues/299) | Workspace Cargo: Extraire crate partagé koprogo-core (Domain + Application) | X | manque 8/8 |

### C14.3 — Objets connectés, IA et API publique

**Could** · `cap:C14.3` · 3 issues, 0 constats · 0.00 j · 0 tours · **0/3 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#94](https://github.com/gilmry/koprogo/issues/94) | feat: AI Features (OCR, Predictions, Anomaly Detection, Chatbot) | X | manque 8/8 |
| [#109](https://github.com/gilmry/koprogo/issues/109) | feat: IoT Integration Platform (MQTT Broker + TimescaleDB) | X | manque 8/8 |
| [#111](https://github.com/gilmry/koprogo/issues/111) | feat: Public API v2 + SDK Multi-langages + Marketplace | X | manque 8/8 |

### C14.4 — Explorations et gouvernance

**Could** · `cap:C14.4` · 4 issues, 0 constats · 0.00 j · 0 tours · **0/4 prêtes**

| Issue | Titre | Taille | Prête |
|---|---|---|---|
| [#48](https://github.com/gilmry/koprogo/issues/48) | feat: Implement strong authentication for voting (itsme, eID) | X | manque 8/8 |
| [#344](https://github.com/gilmry/koprogo/issues/344) | RFC: Test-Driven Emergence + RACE Adoption (Privacy-First, Graph Social) | X | manque 8/8 |
| [#353](https://github.com/gilmry/koprogo/issues/353) | R&D: Crowdlending ACP — financement participatif pour travaux de copropriété | X | manque 8/8 |
| [#428](https://github.com/gilmry/koprogo/issues/428) | Méta — Simulation organisation produit complète multi-cadres (TOGAF + Essenti… | X | manque 8/8 |

## Estimation

| Épopée | Issues | Constats | Jours | Tours |
|---|---:|---:|---:|---:|
| E1 — Copropriété | 34 | 8 | 29.25 | 117 |
| E2 — Comptabilité | 11 | 3 | 11.50 | 46 |
| E3 — Économie circulaire | 8 | 0 | 6.50 | 26 |
| E4 — Plateforme | 51 | 21 | 48.00 | 192 |
| T1 — Refonte UX | 22 | 4 | 19.50 | 78 |
| T2 — Accessibilité et mobile | 1 | 0 | 0.75 | 3 |
| T3 — Harnais de recette | 24 | 13 | 25.75 | 103 |
| T4 — Documentation vivante multi-persona | 19 | 0 | 13.25 | 53 |
| T5 — Ops et infrastructure | 15 | 12 | 20.25 | 81 |
| T6 — Arbitrages produit en attente | 1 | 0 | 0.50 | 2 |
| T7 — Conformité | 0 | 13 | 9.00 | 36 |
| T8 — Marché | 0 | 12 | 7.00 | 28 |
| T9 — Longue portée | 16 | 0 | 0.00 | 0 |
| **Total** | **202** | **86** | **191.25** | **765** |

Le total **ne compte pas** les 16 issues de taille `X`.

`S` = 0,5 j · `M` = 0,75 j · `L` = 1 j — wall-clock du superviseur, pas
temps machine. Les tours mesurent l'autre axe, le coût en tokens.

**Ce sont des bornes hautes de première passe.** La méthode prévoit
qu'elles soient resserrées story après story par le CSI, à partir du réel
observé. Les publier non resserrées est le seul moyen d'avoir un point de
départ falsifiable ; les publier comme un engagement serait une faute.

## Ordre

| Rang | Capacités | Pourquoi ce rang |
|---|---|---|
| 1 | C7.4, C7.3, C7.1, C9.3 | Le filet : une commande rejoue tous les gates, et la CI tourne. Sans lui, aucun vert ne prouve rien. |
| 2 | C4.1, C4.8, C4.9, C12.1, C9.6 | Ce qui expose ou perd la donnée d'autrui. Préalable à toute copropriété réelle. |
| 3 | C1.7, C4.6, C4.7, C4.2 | L'ACP au centre : mandat, accès, rattachement, puis isolation en base. |
| 4 | C1.1, C1.3, C1.8, C2.4, C2.5, C2.6 | L'assemblée aboutit et les comptes sont justes. |
| 5 | C5.2, C5.1, puis les autres `Should` et `Could` de E1 à T8 | Écrans, communauté, documents, parcours filmés. |
| 6 | C14.1 à C14.4 | Longue portée. |
| 7 | C9.5 | La revue humaine signée, puis le tag. |

C12.2 et C13.1 corrigent des textes publics faux : sans dépendance, elles peuvent partir dès la signature.

---

*Dérivé du Manifeste Maury (CC BY-SA 4.0). Gabarit BMAD phase E :
`foyer/bmad/livrables/epics-stories.template.md`.*
