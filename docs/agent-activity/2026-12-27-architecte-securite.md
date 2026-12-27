# 2026-12-27 : Architecte sécurité, `securite.md` suit le tri en trois groupes

- **Rôle** : architecte sécurité (Foyer)
- **Autorisé par** : la session principale, sur la décision du PO du 2026-12-27 (« Avis sur les règles », `PROJET.md`). Base : `7c7d32d7`

## Fait

- [Sécurité](../conception/securite.md) : les réserves renvoient au tri. Huit autres mentions d'un avis de juriste donnent maintenant le
  groupe et le numéro de question du modèle, § 13.
- **Groupe B** : la fin de la désignation d'un mandataire (48), au § 5 et au § 6.
- **Groupe C** : garde des traces (36), annonces pour qui représente une société (50), adresse pour un recommandé (46), participants sans
  successeur (45), ce qui retient un effacement (47, 50 et 51), relire son propre vote (19).

## Pas fait

- Aucune règle, menace, mesure ni exigence SEC n'a changé. Aucune question n'a reçu de réponse.
- Contrat, matrice, modèle et `validation.md` : pas touchés.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Seconde passe : la boucle des menaces, flux par flux

- **Autorisé par** : la session principale. Base : `3b1bfc8d`

## Fait

- [Sécurité](../conception/securite.md), § 4 : 22 flux passés aux six familles de menaces, 132 cases. 15 sont sans objet, avec leur raison ; 9 ne
  tiennent que par Sluis, à convenir.
- § 5 : avertissement, écriture corrective, dette choisie, vente confirmée corrigée, titre né d'un PV, remise du dossier, ouverture d'un accès, voisins
  du serveur ; scénarios d'abus par famille, pour le Pentester.
- Mandat échu : § 2, 3, 5 et 6 relus. Clore le titre du successeur ne rend plus aucun pouvoir.
- [Architecture](../conception/architecture.md), § 10 seulement : SEC-029 et SEC-030 neuves ; SEC-003, SEC-007 et SEC-009 précisées. Aucune affaiblie.
- [Plan de gestion des vulnérabilités](../conception/plan-vulnerabilites.md) : § 1 (suppléance), 3, 4 et 5.

## Décidé par le PO

- L'effacement attend la remise pour tout syndic sortant, révoqué et démissionnaire compris (2026-12-27).

## Décidé par délégation du PO

- L'administratrice qui confirme la correction d'une vente lit les dates et la pièce, sans montant.
- Les deux exigences neuves, l'échelle de gravité et les règles du § 4 du plan. À relire par AppSec.

## Pas fait

- Modèle, PRD, contrat, matrice, ADR et stories : pas touchés. SEC-029 et SEC-030 n'ont pas encore de story.
- § 2, 6, 7 et 8 du plan : AppSec, Pentester et Veilleur mutants.
- Sluis et l'ASBL n'ont rien confirmé. La date du CRA pour les intendants n'est pas vérifiée.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Troisième passe : corrections groupées

- **Autorisé par** : la session principale. Base : `d6675869`

## Fait

- [Sécurité](../conception/securite.md), § 5 : appareil reconnu ; limite par origine pour l'activation et le lien de vente ; part et réserve du quota de
  pièces et du débit ; jour et convocateur d'une assemblée lus avant de confirmer ; homonymes montrés avant d'inscrire. Aucune exigence neuve.
- Syndic sortant : § 2, 5 et 6 alignés sur les quatre-vingt-dix jours de lecture et la remise sans limite de temps.
- SEC-006 demande le même travail avant de répondre. SEC-014 garde son numéro, et chaque règle a son test.
- [Catalogue](../../tests/mutants/catalogue.toml) : 115 mutants SEC relus. Six notes corrigées, un mutant déplacé sous FR-035, vingt ajoutés : 200 en tout.
  Trois tests corrigés sans changer leur mutant, dans [les preuves](../conception/preuves-securite.md).
- Treize faiblesses arbitrées : une sans objet, douze portées par une exigence ([plan, § 8](../conception/plan-vulnerabilites.md)).
- [Tests d'intrusion](../conception/tests-intrusion.md) : TI-02, 17, 39 et 40 précisés. Toujours 55 scénarios.

## Décidé par le PO

- Lecture du dossier par tout syndic sortant fermée quatre-vingt-dix jours après la fin du mandat, remise toujours ouverte, effacement retenu jusqu'à la
  remise (2026-12-27).

## Décidé par délégation du PO

- Les protections ci-dessus et leurs chiffres. Ce sont des hypothèses, aucune n'est mesurée.

## Pas fait

- Modèle, PRD, matrice, contrat, architecture, ADR, stories et maquette : pas touchés. Ce que chacun doit reprendre est au § 6 de `securite.md`.
- 26 mutants n'ont pas de story. Aucun n'est joué : il n'y a pas de code.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. Rien n'est poussé.

## Quatrième passe : finition avant la validation

- **Autorisé par** : la session principale. Base : `5d3cd450`

## Fait

- [Sécurité](../conception/securite.md), § 5 : table des exigences relevée sur les 145 stories ; un titre né d'une assemblée suit T10 ; le syndic
  sortant désigne une pièce, sans en déposer ; délais d'une demande lente.
- § 6 : neuf lignes passées à « fait », chacune vérifiée dans le fichier visé. Ce qui revient à Sluis ou à une mesure reste ouvert.
- [Preuves](../conception/preuves-securite.md), § 3 : le délai d'une demande trop lente n'est plus un flou.
- [Tests d'intrusion](../conception/tests-intrusion.md) : § 7 allégé de trois lignes faites ; un scénario de la série A dont l'écran n'existe pas
  encore se joue avant qu'une donnée réelle y entre, comme le disent les stories.
- [Plan](../conception/plan-vulnerabilites.md), § 8 : mutants recomptés par incrément, plus aucun à placer. Toujours 200 mutants et 55 scénarios.

## Décidé par délégation du PO

- La règle de la série A. Aucune autre.

## Pas fait

- Story 0.2 : elle porte un test et un mutant de SEC-016 sans citer l'exigence. Au Scrum Master.
- ADR 0071 : les certificats des voisins, à la charge de Sluis selon la story 0.10, n'y sont pas nommés. À l'Architecte.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Cinquième passe : KoproGo obéit

- **Autorisé par** : la session principale. Base : `f7026842`

## Fait

- [Sécurité](../conception/securite.md), § 5 : l'avertissement passe à l'empreinte, sur vingt et un actes et vingt-cinq routes. Les refus devenus
  avertissements sont retirés : assemblée après le mandat, clôture, assemblée oubliée, remise, motif absent.
- Même paragraphe : table des menaces neuves, avec protection, preuve et défaut, pour l'avertissement, le titre préparé, la remise incomplète,
  `GET /moi/donnees` et la page « à propos ». Aucune exigence neuve : 30.
- § 4 : données dans l'Union, durée des sauvegardes et des clés, alerte de Sluis, phrase au dépôt d'une pièce. Proposés, à convenir.
- [Preuves](../conception/preuves-securite.md) : trois tests de SEC-029 précisés sans changer leur nom, neuf tests proposés.
- [SECURITY.md](../../SECURITY.md) : ce que demande la loi belge du 26 avril 2024, lue à la source, et ce qui reste à confirmer.
- [Plan](../conception/plan-vulnerabilites.md), § 5 et 6 : chaîne d'alerte, date des intendants, raison du niveau Essential, visé et non acquis.

## Décidé par le PO

- Les cinq cas de refus, et le titre d'un syndic élu « selon le PV » ou « sans quorum » (2026-12-27).

## Décidé par délégation du PO

- Les tests et les défauts ci-dessus. Un avis se publie quand le correctif est en service.

## Pas fait

- Modèle, PRD, contrat, architecture, ADR, stories, catalogue, essais et maquette : pas touchés. Les reprises sont dans le compte rendu de la remise.
- La page du CCB n'a pas pu être lue. La date des intendants vient d'un cabinet, par résumé.
- Au PO : niveau Essential, conduite d'intendant, cible d'essai et engagement de ne pas poursuivre.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Sixième passe : accord avec le contrat et le modèle

- **Autorisé par** : la session principale. Base : `efe5816e`

## Fait

- [Sécurité](../conception/securite.md) : SEC-021 suit l'ADR 0068, la réponse est composée au rejeu avec les droits du moment. Un test et un défaut
  pour chaque borne de M21. SEC-029 porte aussi FR-008 et FR-031, et trente-cinq stories restent à compléter. Remarque périmée retirée.
- Même page : menaces de l'assemblée remplacée, du jour de l'assemblée du seuil et de la réponse rejouée. Aucune exigence neuve : 30.
- [Preuves](../conception/preuves-securite.md) : quatre tests proposés, un pour SEC-021 et trois pour M21.
- Bornes de M21 accordées, en descriptions seulement : contrat, architecture, et deux notes dans l'ADR 0065. Ni schéma, ni route, ni exemple changé.

## Décidé par délégation du PO

- Les tests et les défauts ci-dessus.

## Pas fait

- Modèle, PRD, stories, catalogue, essais et maquette : pas touchés. Les listes sont dans le compte rendu de la remise.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Septième passe : accord avec les stories coupées

- **Autorisé par** : la session principale. Base : `ed5697b3`

## Fait

- [Sécurité](../conception/securite.md), § 5 : la table « De la menace à la story » est refaite depuis le texte des 162 stories. Plus rien à ajouter.
- Même page et [preuves](../conception/preuves-securite.md) : un fait déjà lu ne se tait que sur un objet qui existe. Une route qui crée avertit à
  chaque fois.
- Mêmes pages : les refus 408, 413, 415, 429 et 503 renvoient aux stories 0.2 et 0.7. Le jour d'assemblée à venir est cité une fois.
- Aucune exigence, aucun nom de test ajoutés : 30 exigences.

## Décidé par délégation du PO

- Le défaut de la route qui crée : taire l'avertissement parce qu'il a déjà été lu.

## Pas fait

- Stories, contrat, architecture, ADR, catalogue et plan : pas touchés. Les demandes aux autres rôles sont dans le compte rendu de la remise.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.

## Huitième passe : observations, séance, preuve et litige

- **Autorisé par** : la session principale. Base : `7db4125a`

## Fait

- [Sécurité](../conception/securite.md), § 5 : quatre parties neuves, une par sujet. Chacune dit le test et le défaut. Douze menaces de plus dans la table du 27 décembre.
- Même page, § 4 : ce qu'il faut demander à Sluis pour les sauvegardes, le journal et l'étape de chaque jour. Rien n'est convenu.
- Même page : une pièce de litige retirée n'est pas annoncée à la partie adverse, comme le veut C15. L'ancienne ligne disait autre chose.
- Même page, table des stories : citations à ajouter, et deux sujets sans story.
- [Preuves](../conception/preuves-securite.md) : quinze tests proposés, chacun avec son défaut. Aucune exigence neuve : 30.

## Décidé par délégation du PO

- Les tests et les défauts ci-dessus.

## Pas fait

- L'ADR 0067 attend la signature du PO. L'avis est dans le compte rendu de la remise.
- Modèle, PRD, stories, contrat, architecture, ADR et catalogue : pas touchés. Les demandes aux autres rôles sont dans le même compte rendu.
- Aucun test n'est joué, aucun code n'existe. Rien n'est poussé.
