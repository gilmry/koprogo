# 2026-12-26 : Architecte, ce que l'accord du PO couvre

- **Base** : `a3f2d596`. **Demande** : corriger la remarque 1 de la [validation](../conception/validation.md).

## Fait

- `architecture.md` : le statut dit que l'accord du 2026-12-24 porte sur le texte de `e2252b45`. Une section neuve liste ce que le PO a
  accepté ensuite, et les sections changées depuis, décidées par délégation, à relire par le PO.
- ADR 0064, 0065, 0066, 0068, 0069, 0070 et 0071 : l'en-tête sépare le texte signé des amendements, et nomme les points décidés par le PO.
- ADR 0062, 0063 et 0067 : non amendées depuis leur signature, donc inchangées.

Aucune règle, aucun droit, aucune route ne change. Le texte des amendements ne bouge pas.

## Comment c'est mesuré

- Chaque section de `e2252b45` comparée à la même dans `9fe26224`, puis commit par commit avec `git log`.
- Hors de l'en-tête et des amendements, deux ADR ont changé après la signature, dans `4b9c9277` : la 0065 (§ 2, règle S6) et la 0068
  (« Quatre trous corrigés »). `PROJET.md` inscrit l'accord du PO sur les deux.

## Pas fait

- Les remarques 2 à 6 : à d'autres personas.
- Le PO n'a pas relu ces changements. Ce qui est dit « décidé par le PO » vient de `PROJET.md` et des amendements, pas d'une question
  posée à nouveau.
- Rien n'est poussé.

# 2026-12-26 : deux phrases du contrat reprises du modèle

- **Base** : `5b4a032a`. **Demande** : un écart de texte trouvé par le Scrum Master. Décidé par délégation du PO : le modèle fait foi.

## Fait

| Où, dans le contrat | Avant | Après |
|---|---|---|
| Nouveau lien demandé, exemple de la réponse et du schéma | Si ce courriel est inscrit, un lien vient d'y être envoyé. | Si ce courriel peut servir, un lien part. |
| Annonce d'une décision annulée, exemple `conseil` | …, point 6 de l'assemblée du 12 mars 2027, a été annulée… | …, prise le 12 mars 2027, a été annulée… |

- Maquette v2 : aucune source ne portait ces deux phrases. L'écran prend la première au contrat. Pour la seconde, la situation avait déjà
  le texte du modèle. `joue.json` est rejoué.
- Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- `jouer.js`, en un seul passage complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut. Il ne sait pas
  écrire une trace à partir de lots joués à part. Dans `joue.json`, seule l'empreinte change.
- Par script, hors du dépôt : les 134 citations entre guillemets du modèle (75) et du PRD (59), cherchées mot pour mot dans le contrat. Les
  absentes sont lues une à une : annonces que le contrat ne montre pas en exemple, titres, noms, textes d'écran. Le refus du lien de notaire
  est au contrat en deux champs, `message` et `action`. L'avoir rendu ne diffère que par la date de l'exemple.

## Pas fait

- Deux textes d'écran imposés par le modèle manquent à la maquette v2, au Chercheur UX : « La correspondance avec l'avocat n'est pas ouverte
  à la partie adverse. », absent des actions en justice ; « Votre demande est inscrite. Les personnes de la liste la verront. », où l'écran dit
  seulement « Votre demande sera inscrite. »
- La maquette v1 et les vitrines gardent les anciennes phrases : elles sont figées. Les films ne sont pas rejoués.
- Rien n'est poussé.

# 2026-12-26 : les décisions du PO dans l'architecture et les ADR

- **Base** : `f887944e`. **Demande** : porter les huit décisions de @gilmry, et corriger les remarques 2 et 7 de la
  [validation](../conception/validation.md).

## Fait

- **Délai d'un nouveau titre de syndic, supprimé.** Retiré d'`architecture.md` : ce qui se garde, gestes simultanés, clôture, courriel d'un
  syndic, constat, commande du serveur, restauration, SEC-014. Un amendement du 2026-12-26 le dit dans les ADR 0065, 0068, 0069, 0070 et
  0071. Les amendements d'avant ne sont pas réécrits.
- **Statuts** : `architecture.md` et les ADR 0064, 0065, 0066, 0068 à 0071 disent « accepté comme base de travail », les réserves du juriste et du
  comptable, et que le passage au code n'est pas accordé. Ce que le PO a gardé est nommé.
- **Remarque 2** : FR-001, 009, 010, 015, 016, 022, 026, 027 et 030 sont citées là où l'architecture les porte. FR-009 ne l'était nulle part : une
  ligne dit que les échéances se calculent à la lecture, ACP par ACP.
- **Remarque 7** : le gate compare aussi les droits de lire de la matrice à une liste décidée, `LECTURES`, pour ses 27 routes qui lisent.
- **Matrice** : les deux titres « à relire par le PO » deviennent « gardées par le PO ». Tous les liens suivent. Rien d'autre n'y change.

Le verrou pris pour changer le courriel d'un syndic reste : il ne tient pas au délai. L'annonce doit partir dans chaque ACP où le titre est
inscrit à ce moment-là.

## Prouvé

- Par script : les 39 FR du PRD et les 28 SEC sont dans `architecture.md`.
- Tests d'abord : deux tests neufs, rouges avec l'ancien contrôle, verts avec le nouveau.
- Défaut remis dans une copie, supprimée depuis : la matrice ouvre le registre des décisions à l'administratrice. L'ancien contrôle l'accepte, le
  nouveau le refuse.

## Pas fait

- `securite.md`, les stories (dont 6.22), la maquette, `PROJET.md` et `ROADMAP.md` citent encore le délai ou « à relire ». Les personas
  suivants s'en chargent. Seules leurs ancres ont changé ici.
- La trace de la maquette n'est pas rejouée.
- Un juriste et un comptable n'ont rien confirmé.
- Rien n'est poussé.

# 2026-12-26 : l'ordre des verrous, fiche puis ACP

- **Base** : `82acfb58`. **Demande** : vérifier un constat de l'Architecte sécurité sur `architecture.md`, § 4, et le corriger s'il est juste.

## Fait

- **Constat juste.** Inscrire un titre ne prenait que le verrou de l'ACP. Changer un courriel prenait la fiche, puis les ACP où le titre est
  déjà inscrit. Les deux gestes ne s'attendaient donc pas toujours.
- **Corrigé** dans `architecture.md`, § 4 et § 9 bis : un ordre unique, une table des gestes, une ligne de plus dans « Envoyés ensemble ».
- **ADR 0070**, dixième amendement, décidé par délégation du PO. Le test à écrire et ses défauts y sont.

Aucune règle métier, aucun droit et aucune route ne change.

Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` et `conception` verts, `maquette` rouge pour la trace périmée et `mandat_echu`, déjà connus.

## Pas fait

- Les gestes du constat, de sa confirmation et de l'inscription des titulaires (C8) gardent le verrou de l'ACP seul : hors de cette étape.
- Les stories 1.6 et 1.26 et `securite.md` ne citent pas encore ce test : aux personas suivants.
- Aucun verrou n'est éprouvé : il n'y a pas de code. Rien n'est poussé.

# 2026-12-26 : le même ordre pour les titulaires et le mandataire

- **Base** : `c9a051cd`. **Demande** : étendre l'ordre « fiche, puis ACP » à tous les gestes qui font naître un titre.

## Fait

- `architecture.md`, § 4 : premiers titulaires, confirmation d'une vente, d'un transfert ou d'une correction, mandataire d'un lot, effacement.
  La demande nomme déjà les fiches : rien n'est à lire dans le constat avant les verrous. Il se relit dessous.
- **ADR 0070**, onzième amendement, décidé par délégation du PO, avec cinq tests de concurrence et leurs défauts.
- Relus et laissés à l'ACP seule : constater, préparer une délégation, signer un PV, valider un acte de base.

Aucune règle métier, aucun droit et aucune route ne change. Le PO n'a rien changé à C8 ni à S3.

Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` et `conception` verts, `maquette` rouge pour la trace périmée et `mandat_echu`, déjà connus.

## Pas fait

- Les stories et `securite.md` ne citent pas encore ces tests : aux personas suivants. La liste est dans le rapport au coordinateur.
- Aucun verrou n'est éprouvé : il n'y a pas de code. Rien n'est poussé.

# 2026-12-26 : la désignation d'un mandataire, sa fin et l'effacement

- **Base** : `3413e919`. **Demande** : aligner l'architecture sur les deux règles du Product Manager (`0e5ecee2`, `3413e919`).

## Fait

- `architecture.md`, § 2 et § 4 : appel, ce qui se garde, effacement, gestes envoyés ensemble, inscription et fin d'une désignation.
- **Choix techniques, par délégation du PO** : qui a donné la désignation est écrit avec elle, sa fin se calcule. Aucun acte validé ne change.
- **Verrous** : l'ordre tient. La confirmation ne prend pas la fiche du mandataire qu'elle fait finir.
- **ADR 0070**, douzième amendement, avec ses tests et leurs défauts.

Aucune règle métier, aucun droit et aucune route ne change ici.

Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` et `conception` verts, `maquette` rouge pour la trace périmée, `mandat_echu`, et le
refus neuf « mandataire_de_lot », pas encore joué.

## Pas fait

- Stories, `securite.md` et maquette : aux personas suivants.
- Rien n'est éprouvé : il n'y a pas de code. Un juriste n'a rien confirmé. Rien n'est poussé.

# 2026-12-26 : ce qui est à venir, et qui donne une désignation

- **Base** : `9088eddd`. `architecture.md` et le douzième amendement de l'ADR 0070, écrit le même jour et pas encore poussé, sont alignés.
- L'effacement cherche un titre ou une désignation en cours **ou à venir** (A5).
- Ceux qui ont donné une désignation sont les titulaires au jour de l'**inscription**, lus sous le verrou de l'ACP. Seul un transfert ou une
  correction confirmé depuis peut la finir. Choix technique, par délégation du PO.
- Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` et `conception` verts, `maquette` rouge pour la trace périmée et trois
  refus pas encore joués. Rien n'est poussé.

# 2026-12-26 : le nom d'un mandataire, et chercher une personne dans toutes les ACP

- **Base** : `f6ef063c`. **Demande** : deux endroits où l'architecture contredisait une règle écrite, signalés par l'architecte sécurité.

## Fait

- Les deux constats sont justes. `architecture.md`, § 4 et 9 bis, et quatorzième amendement de l'ADR 0065, avec tests et défauts.
- **Nom d'un mandataire** : visible dans l'ACP par la désignation, sans ses coordonnées. La fiche tient pour cela en deux lignes.
- **Effacement** : les ACP se parcourent une à une. La réponse est « retenu ou non, et la raison ». Un parcours incomplet est une panne.
- Le geste sur le courriel et la commande lisaient « la liste des ACP » sans dire comment : ils prennent le même parcours.
- Choix techniques, par délégation du PO. Aucune règle, aucun droit et aucune route ne change.

Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` vert. `conception` **rouge**, pour une seule cause, déjà dans `f6ef063c` :
`securite.md` écrit deux noms d'exemple, « mandataire_de_lot » et « titre_en_cours », comme des codes. Ses autres contrôles sont verts.
`maquette` rouge pour la trace périmée et trois refus pas encore joués.

## Pas fait

- `securite.md` et stories : aux personas suivants. Rien n'est éprouvé : il n'y a pas de code. Rien n'est poussé.

# 2026-12-26 : le représentant d'une société

- **Base** : `c4bd58d6`. **Demande** : vérifier que « y a un titre inscrit » couvre le représentant d'une société.
- Il n'était pas couvert : le titre est à la société. Le contrat montre pourtant son nom avec ce titre, et la matrice le donne à tous.
- `architecture.md`, § 4, et quatorzième amendement de l'ADR 0065, écrit le même jour et pas encore poussé : nom visible, sans coordonnées ; le
  parcours des ACP cherche aussi les titres qui le nomment. Tests et défauts ajoutés. Aucun accès de plus.
- **Déduit, pas écrit dans le modèle** : son effacement est retenu tant qu'un titre le nomme. Au Product Manager de l'écrire en A5.
- Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` vert, `conception` rouge pour les seuls noms d'exemple de `securite.md`,
  `maquette` rouge pour la trace périmée et trois refus pas encore joués. Rien n'est poussé.

# 2026-12-26 : un titre ne change pas de représentant

- **Base** : `e5647ece`, règles du Product Manager (T8, A5, S5).
- **Retiré** : le geste « changer le représentant d'une société syndic ». `architecture.md`, § 4, et ADR 0070 : dixième amendement, du jour,
  corrigé sur place ; treizième amendement pour le septième, plus ancien.
- **Annonces** d'un second facteur retiré, d'un accès fermé et d'un nom corrigé : les titres où la personne représente une société comptent.
- « Remplacé » veut dire titre clos : `architecture.md`, § 4, et ADR 0065, quatorzième amendement, points 6 et 7, avec ses tests.
- Gate, `bash harness/ci.sh`, avant commit : code 1. `secrets` vert, `conception` rouge pour les seuls noms d'exemple de `securite.md`,
  `maquette` rouge pour la trace périmée et trois refus pas encore joués. Rien n'est poussé.

# 2026-12-26 : mandat de syndic échu, et aucun titre pour soi

- **Base** : `6b1fdbf1`, règles du Product Manager (A5, S5, S3, M2).
- **Mandat échu** : une seule fonction du domaine dit si un titre compte, pour l'effacement et les trois annonces. `architecture.md`, § 4 et
  9 bis ; ADR 0065, quatorzième amendement, point 7 ; ADR 0070, douzième, point 4.
- **Aucun titre pour soi** : vérifié dans le cas d'usage qui inscrit et confirme, pas par le type d'accès seul. ADR 0065, point 8. Tests et
  défauts ajoutés.
- Gate, `bash harness/ci.sh`, avant commit : code 1, dernière ligne « ROUGE : maquette ». Trace périmée et quatre refus
  pas encore joués. Rien n'est poussé.

# 2026-12-26 : Architecte, remarques 1, 5, 6, 7 et 8 de la validation

Base : `bcc0eadc`. Texte seul. Les choix techniques sont décidés par délégation du PO.

## Fait

- **1, ordre des titulaires** (C5, FR-013) : le jour sans interruption et le rang se gardent sur chaque détention. Une seule fonction trie, et le
  lot rend ses titulaires dans cet ordre. `architecture.md`, § 4 ; ADR 0070, quatorzième amendement, avec ses tests et ses défauts. Le contrat
  ne change pas.
- **5** : l'ADR 0065 dit gardées les lectures que le PO a gardées, et acceptés comme base de travail les amendements qu'il a acceptés.
- **6** : le quatorzième amendement de l'ADR 0065 dit quelles règles sont nouvelles, et que B3, T8, M2 et S3 attendent la réponse du PO.
- **7** : l'effacement est libéré au jour d'effet, et le refus dit laquelle des deux raisons joue.
- **8** : la phrase fausse est retirée. L'ordre des verrous tient sans elle ; le cas du mandat échu qui recommence à compter est écrit, avec
  son test dans l'ADR 0065.

## Pas fait

- Stories et maquette : aux personas suivants. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la remise. Rien n'est
  poussé.

# 2026-12-26 : Architecte, une fiche effacée ne sert plus

Base : `aec1b64d`. Texte seul. Décidé par délégation du PO.

## Fait

- **Fiche effacée** : 422 « fiche_effacee », avant le contrôle de version, par une seule fonction. `architecture.md`, § 4 et 9 bis ; ADR 0069,
  treizième amendement ; ADR 0070, quinzième. Procuration et avoir y sont.
- **IBAN d'un avoir rendu à une personne effacée** : chiffré avec la clé de la pièce, car celle de la personne n'existe plus.
- **Parcours des ACP** : la garantie est dite ACP par ACP. Une image unique de la base casserait les relectures sous verrou. ADR 0065, quinzième
  amendement, d'après la documentation de PostgreSQL.

## Pas fait

- Sécurité, stories et maquette : aux personas suivants. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la remise. Rien
  n'est poussé.

# 2026-12-26 : Architecte, sessions, liens, effacement et restauration

Base : `3efcab12`. Texte seul. Décidé par délégation du PO.

## Fait

- **Sessions et liens** : verrou de la fiche, état du compte relu dans la transaction qui écrit. `architecture.md`, § 4 ; ADR 0069, quatorzième
  amendement.
- **Effacement** : la réponse attend la ligne du journal et la clé détruite ; au rejeu, une clé de personne détruite vaut effacement. § 4 et 9 bis ;
  ADR 0071, neuvième amendement.
- **IBAN d'un avoir, fiche effacée** : la clé est celle de la pièce du remboursement. ADR 0069, treizième amendement corrigé.
- **« Saisir le courriel ou l'adresse d'une fiche »** : « fiche_effacee » passe avant la version.
- **Liste à refaire** : les gestes qui visent une personne effacée depuis sont signalés à part. § 9 bis ; ADR 0071, neuvième.

## Pas fait

- Modèle, PRD, contrat, sécurité, stories et maquette : non modifiés. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la
  remise. Rien n'est poussé.

# 2026-12-26 : Architecte, 503 de l'effacement et signature d'un PV

Base : `ab14aa04`. Texte seul. Décidé par délégation du PO.

## Fait

- **Effacement** : son seul 503 est celui du contrat, « effacement_peut_etre_fait ». `architecture.md`, § 4 ; ADR 0071, neuvième amendement.
- **Signature d'un PV** : fiches des personnes à qui il donne un titre, puis ACP ; une fiche effacée ne refuse pas, son titre n'est pas préparé.
  `architecture.md`, § 4 ; ADR 0070, seizième amendement.

## Pas fait

- Sécurité, stories et maquette : aux personas suivants. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la remise. Rien
  n'est poussé.

# 2026-12-26 : Architecte, liens de vente, mot de passe oublié et garde hors de la machine

Base : `1b6407b5`. Texte seul. Décidé par délégation du PO.

## Fait

- **Lien de vente** : fiche de qui le crée, puis ACP ; session, titre et dossier relus. Même règle pour tout geste qui ouvre un accès durable ou un accord.
  `architecture.md`, § 4 ; ADR 0069, quinzième amendement.
- **Fermer un accès** retire ses liens de vente même là où son titre est clos. § 4 et 9 bis ; ADR 0065, seizième amendement.
- **Mot de passe oublié** : 202 avant tout verrou, demande gardée, suite par le travail de fond. § 4 et données ; ADR 0069, quinzième.
- **Effacement « Réussi »** : sa survie à la perte de la machine dépend d'un délai à convenir avec Sluis. § 9 bis ; ADR 0071, neuvième.

## Pas fait

- Modèle, PRD, contrat, sécurité, stories et maquette : non modifiés. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la
  remise. Rien n'est poussé.

# 2026-12-26 : Architecte, gestes sans retour et limite du mot de passe oublié

Base : `de19925e`. Texte seul. Décidé par délégation du PO.

## Fait

- **Geste sans retour** : session relue sous le verrou, pour l'effacement et pour tout constat. Table des verrous alignée, délégation comprise.
- **Mot de passe oublié** : cinq demandes par quinze minutes pour un courriel, trente pour une origine. Non mesuré.
- `architecture.md`, § 4 et données ; ADR 0069, seizième amendement ; `securite.md`, une ligne de test et une ligne de limite.

## Pas fait

- Modèle, PRD, contrat, stories et maquette : non modifiés. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la remise. Rien n'est
  poussé.

# 2026-12-26 : Architecte, tout constat relit la session

Base : `639240ce`. Texte seul. Décidé par délégation du PO.

## Fait

- `architecture.md`, § 4 : la phrase sur les gestes sans retour dit « tout constat », comme l'ADR 0069, seizième amendement. La table des verrous le disait
  déjà. Le compte reste de quatre.
- Même section, le schéma « Constater » : fiche de qui agit, puis ACP, et session relue avant le titre.

## Pas fait

- Stories lues, non modifiées. Le gate est lancé sur ce commit, son résultat est dans le compte rendu de la remise. Rien n'est poussé.

# 2026-12-26 : Architecte, liste à relire et verrous de chaque route

Base : `d4aa8e77`. Décidé par délégation du PO. Aucun droit neuf.

## Fait

- **R8** : la liste rendue à la fermeture d'un accès porte sur toutes les ACP où la personne a changé un compte ou préparé une délégation sous cet accès,
  titre clos ou non. Changer un compte prend la fiche de qui agit, puis l'ACP, session relue. § 4 et 9 bis ; ADR 0065 et 0069, dix-septièmes amendements.
- **Une ligne de verrou par route qui écrit**, 53 routes. Seul le changement de compte manquait à la relecture de la session.
- **Gate** : `verifier.py`, contrôle « verrous », vu rouge avant la table. Il voit une route absente ou une raison absente, pas une raison fausse.
- **Remarques 3 à 6** : raison du mandataire et de la convocation ; gestes de l'assemblée sous le verrou de l'ACP ; ce qu'est inscrire un paiement ; lien de
  vente quand son auteur est effacé. ADR 0070, dix-septième amendement.

## Pas fait

- Modèle, PRD, contrat, matrice, sécurité, stories et maquette : non modifiés. Le gate complet est lancé sur ce commit, son résultat est dans le compte
  rendu de la remise. Rien n'est poussé.

# 2026-12-26 : Architecte, clôture d'un titre et remboursement d'un avoir

Base : `f88890a8`, après la relecture de l'architecte sécurité. Décidé par délégation du PO. Aucune règle neuve.

## Fait

- **Clore un titre** relit la session sous les verrous : la clôture peut rendre un accès à quelqu'un d'autre. Aucune autre route n'en rend ainsi hors de la règle.
- **Rembourser un avoir** prend la fiche de la personne remboursée, puis l'ACP, et choisit la clé de l'IBAN sous les verrous.
- **Table des routes** : raison plus exacte pour neuf routes, et ce que veut dire « ouvrir un accès ». Convocation alignée.
- `architecture.md`, § 4 ; ADR 0069, dix-huitième amendement.

## Pas fait

- Modèle, PRD, contrat, matrice, sécurité, stories et maquette : non modifiés. Le gate complet est lancé sur ce commit, son résultat est dans le compte rendu
  de la remise. Rien n'est poussé.
