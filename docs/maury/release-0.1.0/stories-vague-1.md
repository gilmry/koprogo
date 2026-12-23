---
feature: release-0.1.0-perimetre-elargi
phase: Epics & Stories (BMAD, étape 4 sur 5 — Scrum Master), vague 1
status: SIGNÉ par @gilmry (PO) le 2026-12-23, les 34 stories
date: "2026-12-22"
authors: [Claude (drafting)]
---

# Stories de la vague 1 — le filet

34 stories, **24.50 jours**, 98 tours. S'y ajoutent #1093, #880 et #432,
déjà prêtes. #954, #955, #957, #958 et #959 semblent corrigées : elles
attendent une fermeture sur preuve.

Le backlog lit ce fichier pour compter les stories prêtes. Le fan-out, lui,
lit le corps des issues : il faudra les y recopier avant de le lancer.

**Fini, pour toutes** : test rouge d'abord, quatre classes vertes, défaut remis
et test qui échoue, `harness/ci.sh` vert dès qu'il existe, registre à jour.

**Ordre** : A, puis RET-01. B, C et D peuvent alors avancer en parallèle, E
ferme la vague.

## A. D'abord : corriger ce qui est connu

### EXP-14 — Livrer les mises à jour de sécurité en attente

- **En tant que** mainteneur **je veux** les correctifs de sécurité livrés malgré le gel des versions **afin de** ne pas laisser ouvert un avis déjà corrigé en amont.
- Étant donné les avis de sécurité ouverts, **cargo et npm**, quand la suite complète passe sur leur correction, alors les deux audits ne relèvent plus aucun avis corrigeable.
- `@happy` PR cargo fusionnées, montées npm faites, suite complète verte, deux audits relus · `@negative` une montée qui casse un test n'est pas fusionnée · `@edge` avis qu'aucune PR ne corrige : montée faite à la main ; deux PR sur le même verrou ; version majeure laissée au gel · `@security` aucun avis haut ou critique atteignable ne reste sans échéance écrite.
- **Couche(s)** : IaC / CI (dépendances)
- **Taille** : L · **Tours** : 4 · **Dépend de** : aucune

### EXP-02 — Borner la mémoire prise par un corps compressé

- **En tant que** exploitant **je veux** un serveur qui borne la mémoire d'un corps compressé **afin de** ne pas perdre le service sur une seule requête.
- Étant donné un corps brotli à grande fenêtre sur une route publique, quand il est reçu, alors la réponse est 4xx et la mémoire du processus reste bornée.
- `@happy` requête ordinaire, compressée ou non, inchangée · `@negative` corps à grande fenêtre refusé · `@edge` plusieurs requêtes à la fois ; taille limite exacte · `@security` limite mémoire posée sur le conteneur ; joué contre une pile jetable, jamais la démo.
- **Couche(s)** : Infra
- **Taille** : S · **Tours** : 2 · **Dépend de** : EXP-14

### EXP-03 — Refuser un JSON trop imbriqué

- **En tant que** exploitant **je veux** un serveur qui refuse un JSON piégé **afin de** ne pas perdre le service sur une seule requête.
- Étant donné un JSON imbriqué au-delà de la limite, quand il est posté sur la route du lien prestataire, alors la réponse est 400 et le processus n'a pas redémarré.
- `@happy` rapport valide accepté · `@negative` imbrication excessive : 400 · `@edge` profondeur limite exacte ; champ absent · `@security` la route sans compte lit un DTO typé, sans valeur JSON libre.
- **Couche(s)** : Infra
- **Taille** : S · **Tours** : 2 · **Dépend de** : EXP-14

### EXP-10 — Constat réservé : registre des risques acceptés

- **En tant que** mainteneur **je veux** des exceptions exactes et datées **afin de** ne pas accepter un risque pour une raison périmée.
- Étant donné une exception d'audit, quand la garde tourne, alors le paquet existe dans le verrou et la date de réexamen est à venir.
- `@happy` exception valide · `@negative` paquet absent du verrou : rouge · `@edge` réexamen échu le jour même · `@security` aucune exception sans justification.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : EXP-14

### #1053 — Rendre verts les audits et le lint IaC

- **En tant que** mainteneur **je veux** des audits verts sur `feature/dev` **afin de** rouvrir la promotion vers `main`.
- Étant donné `feature/dev`, quand les audits cargo et npm et le lint IaC tournent, alors les trois passent.
- `@happy` trois gates verts · `@negative` rôle Ansible introuvable : rouge et nommé · `@edge` avis sans correctif amont : exception datée · `@security` aucun niveau d'audit abaissé pour passer.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : EXP-14, EXP-10

## B. L'entrée unique

### RET-01 — Une commande unique et un AGENTS.md

- **En tant que** agent **je veux** une commande qui rejoue tous les gates **afin de** savoir si un commit est bon sans lire trois listes.
- Étant donné un commit, quand je lance `bash harness/ci.sh`, alors chaque gate bloquant d'AGENTS.md est joué, et le premier rouge arrête tout.
- `@happy` tout vert : sortie 0 · `@negative` gate rouge : sortie non nulle et gate nommé · `@edge` gate long déclaré « hors `ci.sh` », avec sa raison · `@security` aucun gate contourné par `|| true` ; `ci-complet.sh` de Foyer est vert.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : aucune

### #999 — Conduire la 0.1.0 par le pilote Foyer

- **En tant que** PO **je veux** un registre qui dit la prochaine étape **afin de** reprendre le projet sans l'auteur.
- Étant donné `RELEASE.md`, quand un agent neuf lance `/foyer-next`, alors il exécute l'étape inscrite et met le registre à jour.
- `@happy` une étape complète conduite · `@negative` gate rouge : l'étape ne se conclut pas · `@edge` deux arbitrages ouverts en même temps · `@security` aucun point irréversible franchi sans le PO.
- **Couche(s)** : IaC / CI
- **Taille** : L · **Tours** : 4 · **Dépend de** : RET-01

### #1149 — Jouer les gates scriptés avant la fusion

- **En tant que** contributeur **je veux** les scripts du barrage sur ma PR **afin de** voir l'écart avant la fusion.
- Étant donné une PR qui ajoute une route non annotée, quand la CI tourne, alors la PR est refusée.
- `@happy` PR conforme acceptée · `@negative` route non annotée refusée · `@edge` plafond atteint exactement · `@security` PR d'un fork : aucun secret exposé.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01, EXP-01

### #983 — Brancher ou retirer la garde des assistants locaux

- **En tant que** mainteneur **je veux** qu'aucune garde ne dorme **afin de** ne pas croire protégé ce qui ne l'est pas.
- Étant donné un script `check-*`, quand la suite tourne, alors il est appelé, sinon une garde le nomme.
- `@happy` script branché et vert · `@negative` script orphelin : rouge · `@edge` script cité seulement en commentaire : compté absent · `@security` les deux connexions écrites à la main sont remplacées, pas exemptées.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : RET-01

### TST-07 — Jouer les quatre harnais d'intégration oubliés

- **En tant que** mainteneur **je veux** tous les harnais déclarés exécutés **afin de** voir une régression d'isolation entre ACP.
- Étant donné une cible `[[test]]` absente des workflows, quand la garde tourne, alors elle la nomme et échoue.
- `@happy` les quatre cibles tournent · `@negative` cible absente : rouge · `@edge` cible déclarée par chemin · `@security` l'isolation entre cabinets fait partie des tests joués.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : RET-01, EXP-01

### TST-14 — Jouer les suites MCP et grille, ou les retirer

- **En tant que** mainteneur **je veux** un sort décidé pour chaque suite **afin de** ne pas entretenir un test que rien ne lance.
- Étant donné une suite hors CI, quand la revue passe, alors elle est branchée ou retirée avec sa raison.
- `@happy` suite branchée et verte · `@negative` suite rouge : cause établie d'abord · `@edge` suite sans code encore utilisé · `@security` aucun droit du MCP perdu avec un retrait.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : RET-01

### #940 — Rejouer toute la campagne e2e sur `feature/dev`

- **En tant que** PO **je veux** la campagne complète rejouée chaque nuit **afin de** ne pas découvrir les défauts à la promotion.
- Étant donné la tête de `feature/dev`, quand la nuit passe, alors la campagne a tourné et son verdict porte ce commit.
- `@happy` campagne complète verte · `@negative` échec : alerte le jour même · `@edge` aucun commit nouveau : pas de campagne · `@security` jamais jouée contre les données de la démo.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01, EXP-01

### #1142 — Alerter quand le barrage est rouge

- **En tant que** PO **je veux** être prévenu le jour même **afin de** ne plus perdre sept jours.
- Étant donné un barrage rouge, ou une révision déployée en retard de 24 h, quand le contrôle passe, alors une alerte me parvient.
- `@happy` alerte reçue · `@negative` canal indisponible : l'échec se voit · `@edge` dix échecs de suite : une seule alerte · `@security` aucun secret ni journal brut dans l'alerte.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : EXP-01

### EXP-01 — Réactiver GitHub Actions

- **En tant que** PO **je veux** une CI qui tourne **afin de** prouver un commit et le déployer.
- Étant donné Actions réactivé, quand un commit arrive sur `feature/dev`, alors le barrage tourne sur lui.
- `@happy` push suivi d'un run · `@negative` worker indisponible : commit marqué non vérifié · `@edge` pushs passés : relance à la main de la tête · `@security` aucun déploiement : il est suspendu tant que les failles d'accès de #1173 sont ouvertes.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : geste du PO

## C. Des hooks qui disent vrai

### #1039 — Vérifier le commit poussé, pas l'arbre voisin

- **En tant que** contributeur **je veux** que le hook lise mon code **afin de** ne pas être jugé sur une autre branche.
- Étant donné un défaut présent dans mon seul worktree, quand je pousse, alors le hook rougit.
- `@happy` push depuis l'arbre principal inchangé · `@negative` arbre monté différent : refus clair · `@edge` deux worktrees poussent ensemble · `@security` aucun besoin de `--no-verify`.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01

### #1140 — Isoler les volumes de build par worktree

- **En tant que** contributeur **je veux** un binaire issu de mes sources **afin de** ne pas chercher une dérive inexistante.
- Étant donné des sources plus anciennes que le dernier build voisin, quand je pousse, alors l'export OpenAPI vient de mon worktree.
- `@happy` export conforme · `@negative` binaire étranger détecté : rouge · `@edge` premier build, volume vide · `@security` aucun artefact d'une autre branche publié.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : #1039

### #1141 — Ne committer que ce que l'auteur a choisi

- **En tant que** contributeur **je veux** un pre-commit sans ajout caché **afin de** ne pas publier un fichier par accident.
- Étant donné un lien symbolique non suivi, quand je committe, alors il n'entre pas dans le commit.
- `@happy` fichier reformaté réindexé · `@negative` fichier non suivi laissé dehors · `@edge` fichier indexé en partie · `@security` un secret non suivi n'est jamais indexé.
- **Couche(s)** : IaC / CI
- **Taille** : S · **Tours** : 2 · **Dépend de** : aucune

### #1144 — Ne pas repayer une vérification réussie

- **En tant que** contributeur **je veux** repousser un commit déjà vérifié **afin de** ne pas perdre une heure sur une coupure.
- Étant donné un commit vérifié, quand la connexion coupe, alors le second push ne rejoue pas les gates.
- `@happy` second push immédiat · `@negative` commit modifié : tout est rejoué · `@edge` même contenu, autre base · `@security` la preuve est liée au SHA et ne s'écrit pas à la main.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : #1039

### #938 — Compter toutes les routes appelées

- **En tant que** mainteneur **je veux** un compteur qui voit chaque gabarit d'URL **afin de** lire un nombre exact.
- Étant donné une URL à deux interpolations sans route serveur, quand la garde tourne, alors elle est comptée.
- `@happy` ligne de base remesurée et expliquée · `@negative` route absente relevée · `@edge` zéro, une et trois interpolations · `@security` aucune exception ajoutée pour rester vert.
- **Couche(s)** : Frontend
- **Taille** : S · **Tours** : 2 · **Dépend de** : aucune

## D. Des tests qui prouvent

### TST-03 — Faire échouer un scénario BDD sans étape

- **En tant que** mainteneur **je veux** qu'une étape non définie rougisse **afin de** ne pas prendre un saut pour une preuve.
- Étant donné un scénario dont une étape manque, quand le BDD tourne, alors il échoue en nommant l'étape.
- `@happy` scénario complet vert · `@negative` étape absente : rouge · `@edge` plafond de dette qui ne peut que baisser · `@security` les scénarios de cloisonnement sont écrits en premier.
- **Couche(s)** : Application
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01

### TST-04 — Remplacer les étapes qui n'affirment rien

- **En tant que** mainteneur **je veux** des étapes qui interrogent le produit **afin de** voir une régression sur l'argent ou les droits.
- Étant donné une étape `Then` sans assertion, quand la garde tourne, alors elle nomme fichier et ligne, et leur nombre ne peut que baisser. Mesuré le 2026-12-23 : 123 sur 862, dont 117 au corps vide.
- `@happy` les 29 étapes de `bdd.rs` et `bdd_acp.rs` (droits, RGPD, audit) relisent l'état · `@negative` résultat fabriqué par le test : refusé · `@edge` assertion dans une fonction appelée ; étape d'une fonction absente du produit : scénario retiré, avec sa raison · `@security` les refus de rôle passent par la vraie route.
- **Couche(s)** : Application
- **Taille** : L · **Tours** : 4 · **Dépend de** : TST-03

- **Hors de cette story** : les 94 autres étapes, réparties dans REL-17, REL-18 et REL-19.
### TST-06 — Rendre décisifs les tests d'API permissifs

- **En tant que** mainteneur **je veux** un statut exact attendu **afin de** voir une route supprimée.
- Étant donné une facture soumise, quand un syndic l'approuve, alors la réponse est 200 et l'état relu vaut `approved`.
- `@happy` cycle réel d'une facture · `@negative` test acceptant 2xx et 4xx : refusé par la garde · `@edge` identifiant inexistant : 404 exact · `@security` autre cabinet : refus exact.
- **Couche(s)** : Infra
- **Taille** : L · **Tours** : 4 · **Dépend de** : RET-01

### SEC-04 — Séparer contrôle de rôle et contrôle de périmètre

- **En tant que** mainteneur **je veux** deux relevés distincts **afin de** ne pas croire cloisonnée une route qui ne l'est pas.
- Étant donné une route à identifiant qui ne contrôle que le rôle, quand le cliquet tourne, alors elle est comptée non cloisonnée.
- `@happy` route aux deux contrôles · `@negative` rôle seul : comptée · `@edge` exception sans raison vérifiable refusée · `@security` liste fermée des gardes de périmètre ; la CI publique n'affiche qu'un nombre, la liste des routes s'obtient en local.
- **Couche(s)** : Infra
- **Taille** : M · **Tours** : 3 · **Dépend de** : aucune

### TST-15 — Déclarer dix mutants sur l'AG et l'argent

- **En tant que** mainteneur **je veux** savoir quel test garde quelle règle **afin de** voir une preuve disparaître.
- Étant donné un mutant déclaré tué, quand aucun test ne rougit, alors le gate le nomme et échoue.
- `@happy` dix mutants tués · `@negative` mutant survivant : rouge · `@edge` bornes exactes des majorités et du quorum double (A11) ; le contrôle à l'ouverture des votes entre avec TST-10, qui le corrige · `@security` un mutant retire une garde de rôle.
- **Couche(s)** : Domain
- **Taille** : M · **Tours** : 3 · **Dépend de** : TST-03, TST-06

### TST-12 — Donner un motif vivant à chaque test sauté

- **En tant que** mainteneur **je veux** que chaque saut cite une issue ouverte **afin de** ne pas oublier un test désactivé.
- Étant donné un `test.skip`, quand la garde tourne, alors il cite une issue et une raison, sinon elle échoue.
- `@happy` chaque saut a son issue et sa raison · `@negative` saut sans issue : rouge · `@edge` issue citée mais fermée : signalée par la campagne de nuit, sans rougir un commit inchangé ; module désactivé par A4 (clés API) : saut admis, avec ce motif · `@security` consentement et incidents gardent une preuve.
- **Couche(s)** : Frontend
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01

### #1048 — Rendre Playwright bloquant dans `make ci`

- **En tant que** contributeur **je veux** un hook qui n'annonce que ce qu'il tient **afin de** me fier à son vert.
- Étant donné un échec Playwright, quand `make ci` tourne, alors il échoue.
- `@happy` campagne verte · `@negative` échec : hook rouge · `@edge` échec dû au réseau Docker : cause mesurée · `@security` aucun `|| echo` sur un gate.
- **Couche(s)** : Frontend
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01

### #1088 — Établir la cause des trois scénarios filmés rouges

- **En tant que** PO **je veux** savoir qui a tort, produit ou scénario **afin de** ne pas filmer un défaut.
- Étant donné les trois scénarios rouges, quand la cause est écrite, alors le fautif seul est corrigé et l'étape devient bloquante.
- `@happy` treize scénarios verts · `@negative` régression du produit : le produit est corrigé · `@edge` titre changé volontairement : scénario mis à jour · `@security` chaque scénario garde ses rôles distincts.
- **Couche(s)** : Frontend
- **Taille** : M · **Tours** : 3 · **Dépend de** : #1048

### #942 — Trancher les deux derniers échecs e2e

- **En tant que** PO **je veux** une décision par échec **afin de** fermer la campagne sans la maquiller.
- Étant donné chaque échec restant, quand sa décision est écrite, alors le test suit la décision.
- `@happy` campagne sans échec · `@negative` ACP non conforme : code d'erreur attendu fixé · `@edge` écart d'une seule quotité · `@security` un comptable ne contourne pas le blocage.
- **Couche(s)** : Frontend
- **Taille** : S · **Tours** : 2 · **Dépend de** : #1048

### #966 — Retrouver la régression du gate de caractérisation

- **En tant que** mainteneur **je veux** le commit fautif identifié **afin de** rétablir le gate sur sa vraie cause.
- Étant donné le parcours de clôture de vote, quand il tourne, alors il rend l'état qu'il rendait au dernier vert, ou l'écart est décidé.
- `@happy` parcours vert · `@negative` référence réécrite sans décision : refusé · `@edge` écart dû aux données d'amorçage · `@security` seul le syndic clôture.
- **Couche(s)** : Frontend
- **Taille** : M · **Tours** : 3 · **Dépend de** : #1048

## E. Le plancher et les menaces

### RET-02 — Poser le plancher : secrets, SBOM, réversibilité

- **En tant que** mainteneur **je veux** trois contrôles de base bloquants **afin de** savoir ce que je livre et revenir en arrière.
- Étant donné une nouvelle migration, quand le gate tourne, alors elle est montée, descendue et remontée.
- `@happy` SBOM produit, secrets triés · `@negative` migration sans retour : rouge · `@edge` les 93 anciennes : dette plafonnée · `@security` un secret avéré se révoque avant de se retirer.
- **Couche(s)** : IaC / CI
- **Taille** : L · **Tours** : 4 · **Dépend de** : RET-01

### RET-03 — Relier chaque exigence de sécurité à un test

- **En tant que** mainteneur **je veux** chaque `SEC-xxx` cité par un test **afin de** voir une menace sans preuve.
- Étant donné une exigence, quand `trace-sec` tourne, alors un test la cite, ou le lot où sa preuve est due est écrit et encore ouvert.
- `@happy` vingt exigences, chacune avec son test ou son lot · `@negative` ni l'un ni l'autre : rouge · `@edge` lot clos sans la preuve due : rouge · `@security` les vingt reçoivent un lot selon le plan, sans dire laquelle est tenue ; la CI publique n'affiche qu'un nombre.
- **Couche(s)** : Application
- **Taille** : L · **Tours** : 4 · **Dépend de** : SEC-04

### RET-04 — Lancer SAST et fuzz du contrat en rapport trié

- **En tant que** mainteneur **je veux** un premier rapport trié **afin de** décider du seuil bloquant sur des faits.
- Étant donné le contrat OpenAPI, quand le fuzz tourne sur une pile jetable, alors chaque 5xx est relevé.
- `@happy` rapport trié · `@negative` 5xx inattendu : relevé · `@edge` champs vides et maximaux · `@security` rapport privé, jamais lancé contre la démo.
- **Couche(s)** : IaC / CI
- **Taille** : L · **Tours** : 4 · **Dépend de** : RET-01

### EXP-11 — Compléter la politique de divulgation

- **En tant que** chercheur en sécurité **je veux** un canal privé et des délais **afin de** signaler sans exposer personne.
- Étant donné un avis reçu, quand il est trié, alors sévérité, échéance et responsable sont écrits.
- `@happy` `SECURITY.md` complété · `@negative` version annoncée inexistante : retirée · `@edge` responsable absent : suppléant · `@security` aucun détail avant correction.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : aucune

### EXP-13 — Épingler images et actions, scanner l'image

- **En tant que** exploitant **je veux** le même binaire pour le même commit **afin de** ne pas dépendre d'un tiers compromis.
- Étant donné une image ou une action sans empreinte, quand le barrage tourne, alors il est rouge.
- `@happy` tout épinglé, image scannée · `@negative` repli `latest` refusé · `@edge` image multi-architecture · `@security` une action tierce épinglée par SHA.
- **Couche(s)** : IaC / CI
- **Taille** : M · **Tours** : 3 · **Dépend de** : RET-01
