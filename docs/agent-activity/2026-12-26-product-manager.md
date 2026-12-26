# 2026-12-26 : Product Manager, ce que le PO a validé dans la matrice

- **Base** : `1e44f97b`. **Demande** : corriger la remarque 3 de la [validation](../conception/validation.md).

## Fait

- `matrice-des-roles.md` : l'en-tête sépare ce que le PO a validé le 2026-12-24 de ce qui est décidé par délégation, à relire par le PO.
  Il annonce vingt lectures et cinq précisions, et nomme les cinq. Il disait quatre.
- Même fichier : le texte au-dessus de la table des précisions dit qu'il y en a cinq, et que le PO ne les a pas validées une à une.
- `prd.md` : l'en-tête renvoie aux deux listes, avec le compte et les exigences des cinq précisions.
- `maquette/v2/joue.json` : trace rejouée, car le gate la lie au texte de la matrice. Aucun écran ne change.

Aucune règle, aucun droit, aucune route ne change. Les tables de la matrice ne bougent pas.

## Comment c'est mesuré

- Tables de la matrice comptées par script : 20 lectures, 5 précisions, 20 changements marqués « à relire ».
- Table des changements : 75 lignes, dont 11 décidées par le PO, 61 par délégation et 3 qui sont des conséquences d'une règle.
- « Vingt lectures » est aussi le compte de `PROJET.md`, `ROADMAP.md`, `architecture.md`, l'ADR 0068, `validation.md` et du sommaire des
  stories. Seul l'en-tête de la matrice avait un compte faux.
- `jouer.js`, complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut.

## Pas fait

- Le PO n'a pas relu les vingt lectures ni les cinq précisions. Ce qui est dit « validé par le PO » vient de `PROJET.md` et de la
  matrice de `4b9c9277`, pas d'une question posée à nouveau.
- `PROJET.md` et `ROADMAP.md` citent les vingt lectures, pas les cinq précisions.
- Les autres remarques : à d'autres personas.
- Rien n'est poussé.

# 2026-12-26 : Product Manager, les huit décisions du PO

- **Base** : `a61da794`. **Demande** : porter les réponses de @gilmry du 2026-12-26 dans le modèle, le PRD, le contrat, la matrice
  et les parcours.

## Fait

- **Délai supprimé.** Un nouveau titre de syndic n'attend plus avant son premier constat. Retiré du modèle (M5, M8, A5, C8, C20, S5,
  table des corrections, question 38), du PRD (FR-002, 004, 008, 035, 043, 045, 046, 050 et listes de la fin), du contrat (textes,
  refus `titre_recent`, champ `constate_des_le`), de la matrice et de `parcours.json` (« quand »).
- **Gate `conception`** : le contrôle du délai part, avec `test_parcours_quinze_jours` et `test_exemples_quinze_jours`. Leur règle est
  supprimée par le PO. Aucun autre test n'est retiré.
- **B9** : l'écran dit « Votre demande sera inscrite. Les personnes de la liste la verront. », dans le modèle et le PRD. Le contrat ne
  porte pas cette phrase.
- **Statuts** : le modèle, le PRD et la matrice disent ce que le PO a gardé, ce qu'il accepte comme base de travail, les réserves du juriste et du
  comptable, et que le passage au code n'est pas accordé. Les règles gardées portent « Gardé par le PO le 2026-12-26 ».
- **Matrice** : les vingt lectures sont marquées « gardée », et non plus « à relire ». Le gate suit ce mot. Les titres des deux
  sections ne changent pas, car d'autres pages y renvoient.

## Comment c'est mesuré

- Chaque « quinze jours » restant a été lu : convocation, seconde séance, période annuelle du ROI, informations avant une vente. Ils
  viennent de la loi ou d'une autre règle.
- Les dates `constate_le` des exemples restent valables : aucune n'avait à changer.
- `bash harness/ci.sh` : `secrets` et `conception` verts. `maquette` rouge pour sa seule trace, périmée : elle porte encore
  l'ancien texte du refus `mandat_echu`.

## Pas fait

- `architecture.md`, les ADR, `securite.md`, les stories (dont 6.22), la maquette et le site citent encore le délai. Les personas
  suivants s'en chargent. La trace de la maquette n'est pas rejouée.
- Un juriste et un comptable n'ont rien confirmé.
- Rien n'est poussé.

# 2026-12-26 : Product Manager, effacement et mandataire d'un lot

Base : `6138553f`. Demande de la coordination, par délégation du PO : être le mandataire désigné d'un lot retient l'effacement, comme un
titre en cours. À confirmer par un juriste.

## Fait

- **Modèle** : A5, B3 et question 47 au juriste. **PRD** : FR-045 (règle, un `@negative`, un `@edge`) et la liste à confirmer.
- **Contrat** : le refus 422 de `POST /moi/effacement` a deux exemples nommés, `titre_en_cours` (texte inchangé) et `mandataire_de_lot`.
  Aucune route, aucun droit nouveau.
- **Gate `conception`** : ces deux exemples sont exigés. **Matrice** : le texte sous la table le dit.

## Comment c'est mesuré

- Ni le modèle ni le PRD ne disaient le contraire : chaque « mandataire » et chaque « effacement » ont été relus.
- Le contrôle a été ajouté d'abord : rouge, deux exemples attendus. Puis le contrat.
- `bash harness/ci.sh` : `secrets` et `conception` verts. `maquette` rouge pour sa trace périmée, qui ne connaît pas encore le nouveau
  refus.

## Pas fait

- La fin d'une désignation n'est écrite que pour deux cas : un autre mandataire désigné (B3), et un mandataire retiré des titulaires par
  une correction (C8). Rien ne dit ce qu'elle devient à la vente du lot, ni quand un seul titulaire reste. À trancher.
- Stories, `architecture.md`, `securite.md`, maquette et site : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, fin de la désignation d'un mandataire de lot

Base : `0e5ecee2`. Tranché par la coordination, par délégation du PO, à confirmer par un juriste.

## Fait

- **Règle** (B3, C8, FR-013, FR-043) : la désignation finit au jour d'effet d'un transfert ou d'une correction, dans trois cas : plus aucun
  désignant titulaire, un seul titulaire sans droit partagé, mandataire qui était titulaire et ne l'est plus.
- **PRD** : un `@edge` par cas, l'appel parti trop tard au nom d'un mandataire qui a vendu, un `@security` sur l'accès, et l'effacement
  après la vente (FR-045).
- **Limites de la 0.1.0** : être désigné n'ouvre aucun accès, et un mandataire ne renonce pas dans le produit.
- **Juriste** : question 47 complétée, questions 48 (fin et procuration) et 49 (vote avant la confirmation).
- **Contrat** : la description de la route du mandataire. Aucune route, aucun droit, aucune annonce nouvelle.

## Comment c'est mesuré

- La règle a été comparée aux appels, votes, procurations, paiements, divisions et corrections. Le cas du mandataire qui vend sa part
  contredisait C8 : il a été tranché avant d'écrire.
- `bash harness/ci.sh` : `secrets` et `conception` verts. `maquette` rouge pour sa trace périmée. Pas de nouveau contrôle : la règle se
  prouve dans le code, pas dans la forme du contrat.

## Pas fait

- Aucune règle écrite ne dit comment un appel parvient à un mandataire sans titre dans l'ACP.
- Stories, `architecture.md`, ADR, `securite.md`, maquette et site : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, titre à venir et désignation finie

Base : `30c32457`. Tranché par la coordination, par délégation du PO. Le premier point est à confirmer par un juriste.

## Fait

- **A5, FR-045** : un titre ou une désignation dont le jour d'effet est à venir retient l'effacement. Un `@edge`.
- **B3, FR-013** : une désignation finie ne reprend jamais. Un `@edge`.
- **Contrat** : le refus `titre_en_cours` disait « encore en cours », faux pour un titre à venir. Il dit « Un titre est en cours, ou à venir. »

## Comment c'est mesuré

- Un titre à venir existe : le modèle (§ 4) et l'état `a_venir` du contrat. Pour une désignation, aucun texte ne refuse un jour à venir.
- `bash harness/ci.sh` : `secrets` et `conception` verts. `maquette` rouge : trace périmée, et refus dont elle n'a pas encore le texte.

## Pas fait

- Architecture, sécurité, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, représentant d'une société

Base : `391ff1c0`. Décidé par délégation du PO. Effacement et annonces sont à confirmer par un juriste (question 50).

## Fait

- **A5, FR-045** : représenter une société dans un titre en cours ou à venir retient l'effacement, comme un titre à son nom. Un `@edge`.
- **S5, FR-046, FR-050** : ces titres comptent pour un second facteur retiré, un accès fermé et un nom corrigé. Un `@edge`.
- **T8, FR-004** : un titre inscrit ne change pas de représentant. Il se clôt, puis un nouveau titre nomme l'autre personne.

## Comment c'est mesuré

- Le contrat a été relu : `representant` se donne à l'inscription du titre, et aucune route ne le change ensuite. Le texte du refus « titre_en_cours »
  reste vrai pour un représentant. Le contrat ne change pas.
- `bash harness/ci.sh` : code 1. `secrets` vert. `conception` rouge sur `codes`, pour les seuls noms d'exemple de `securite.md`. `maquette`
  rouge pour sa trace périmée et trois refus pas encore joués.

## Pas fait

- Aucun motif de clôture ne nomme le changement de représentant. Rien n'est ajouté : c'est signalé à la coordination.
- `architecture.md`, ADR 0070, `securite.md`, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, titre pour soi et mandat échu

Base : `ae34f7e8`. Décidé par délégation du PO. Ce qui retient l'effacement est à confirmer par un juriste (question 51).

## Fait

- **S3, FR-004, matrice** : l'administratrice n'inscrit ni ne confirme aucun titre pour elle, ni à son nom, ni en étant nommée représentante
  d'une société. Un `@security`.
- **A5, S5, FR-045, FR-046, FR-050** : un mandat de syndic échu compte comme un titre en cours tant que le syndic garde des pouvoirs (M2).
  Clos, ou un nouveau syndic en fonction, il ne compte plus. Deux `@edge`.
- **Contrat** : aucune route, aucun code nouveau. Le refus `titre_insuffisant` gagne l'exemple « titre_pour_soi ». L'action du refus
  « titre_en_cours » dit aussi le cas du mandat échu.

## Comment c'est mesuré

- M2 et la table du § 4 ont été relus : les pouvoirs d'un mandat échu durent tant qu'il n'y a pas de successeur. Pas de conflit.
- `bash harness/ci.sh` : code 1, dernière ligne « ROUGE : maquette ». Trace périmée et quatre refus pas encore joués, dont « titre_pour_soi ».
- L'exemple « titre_pour_soi » est exigé par `harness/conception/verifier.py`, comme ceux des autres refus de ce type.

## Pas fait

- Architecture, sécurité, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, remarques 1 et 7 de la validation

Base : `1db3792c`. Texte seul. L'ordre des titulaires est décidé par délégation du PO.

## Fait

- **C5, FR-013** : l'ordre des titulaires inscrits est écrit. Trois exemples `@edge` nomment la personne à qui l'appel s'adresse. FR-033 renvoie
  à FR-013.
- **A5, FR-045** : la désignation d'un autre mandataire libère au jour où elle prend effet. Le refus dit laquelle des deux raisons joue, un titre
  ou une désignation, et la phrase nomme ce que chacune couvre. Un `@edge` dit la veille et le jour.

## Comment c'est mesuré

- Le contrat a été relu : les titulaires s'envoient en liste, donc dans un ordre. Aucun texte ne dit que cet ordre est gardé. Aucun exemple ne
  contredit la règle. Le contrat ne change pas.
- Les cas de FR-043 qui citent le premier titulaire inscrit suivent déjà la règle.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise.

## Pas fait

- Architecture, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, ordre des titulaires, suite

Base : `ab37b909`. Décidé par délégation du PO. Texte seul.

## Fait

- **C5, FR-013** : l'ordre des noms de la confirmation compte. À la correction des premiers titulaires, qui reste passe avant les nouveaux.
  Le serveur garde l'ordre, et un lot rend ses titulaires dans cet ordre. Deux `@edge`.

## Comment c'est mesuré

- Les textes du contrat sur les titulaires et la confirmation ont été relus : aucun ne devient faux. Le contrat ne change pas.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise.

## Pas fait

- Architecture, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, une fiche effacée ne sert plus

Base : `9b2277c1`. Décidé par délégation du PO.

## Fait

- **A5** : l'effacement est définitif. Ce que la fiche ne reçoit plus, le refus, la personne qui revient, la recherche, le constat qui cite une
  fiche effacée depuis. T8, B3, C8 et S5 y renvoient.
- **FR-045**, et un exemple par classe dans FR-002, FR-004, FR-013, FR-043 et FR-050. La matrice dit que la recherche ne rend pas cette fiche.
- **Contrat** : aucune route, aucun code nouveau. Raison « fiche_effacee », sous `regle_non_respectee`, montrée par trois refus : personnes,
  titres, titulaires d'un lot. Le refus d'un mandat trop long prend un nom, « plus_de_trois_ans », car cette route a maintenant deux causes.
- `harness/conception/verifier.py` exige ces quatre exemples.

## Comment c'est mesuré

- Ce qui retient un effacement a été relu : un titre préparé ou un constat en attente n'y est pas. La confirmation vérifie donc la fiche.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. `maquette` y est attendu rouge.

## Pas fait

- Architecture, sécurité, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, fiche effacée, avoir et procuration

Base : `3a8bb115`. Décidé par délégation du PO. Texte seul.

## Fait

- **C19, FR-034** : l'avoir déjà dû à une personne effacée se rembourse encore. Un `@edge`.
- **G19, FR-022** : une procuration encore valable qui nomme une fiche effacée ne sert plus. Un `@edge`. A5 et FR-045 renvoient aux deux.

## Comment c'est mesuré

- C19 et le contrat ont été relus : le remboursement cite la personne par son identifiant et porte l'IBAN lui-même. Rien ne s'écrit sur la fiche.
- Le modèle ne disait rien d'une procuration déjà donnée. Le contrat ne change pas.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. `maquette` y est attendu rouge.

## Pas fait

- Architecture, sécurité, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, PV signé, restauration et effacement

Base : `e9b256cc`. Décidé par délégation du PO.

## Fait

- **A5, T10, FR-024** : un PV signé nomme une personne effacée depuis le vote. Le PV vaut, seul le titre de cette personne n'est pas préparé.
- **S5, FR-045, FR-050** : après une restauration, un geste qui vise une personne effacée depuis est signalé à part. Rien à refaire.
- **A5, FR-045** : « Réussi » se répond une fois l'effacement sûr de survivre à une panne. Sinon 503, avec sa propre phrase. Ce qui reste ne se
  dit que pour une réussite. La matrice le dit aussi.
- **Contrat** : aucune route, aucun code nouveau. La réponse à la signature ne pouvait pas dire un titre non préparé : un champ facultatif,
  `titres_non_prepares`, et un exemple. Le 503 de l'effacement a son exemple.
- `harness/conception/verifier.py` exige ces deux exemples. Le 503 commun reste exigé de toutes les autres routes.

## Comment c'est mesuré

- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. `maquette` y est attendu rouge.

## Pas fait

- Architecture, sécurité, stories et maquette : aux personas suivants. Rien n'est poussé.

# 2026-12-26 : Product Manager, signataire d'un PV effacé depuis

Base : `02569ada`. Décidé par délégation du PO. Texte seul.

## Fait

- **A5, FR-024** : une personne effacée entre la séance et la signature du PV peut encore être citée comme signataire. Un `@edge`.
- **A5, FR-045** : « mise sur une liste » excepte la liste des signataires d'un PV.

## Comment c'est mesuré

- Le contrat a été relu : aucun texte n'y devient faux. Il ne change pas.
- Le gate `harness/ci.sh` est lancé sur ce commit. Son résultat est dans le compte rendu de la remise. `maquette` y est attendu rouge.

## Pas fait

- Architecture et sécurité : la même exception est à écrire. Rien n'est poussé.
