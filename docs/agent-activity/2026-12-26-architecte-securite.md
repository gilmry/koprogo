# 2026-12-26 : Architecte sécurité, comptes et statut de la sécurité

- **Base** : `381a0a75`. **Demande** : corriger la remarque 5 de la [validation](../conception/validation.md).

## Fait, dans `securite.md`

- Statut : la page n'est pas signée par le PO. Ses choix sont décidés par délégation, à relire par le PO, sauf ceux que `PROJET.md`
  inscrit à son nom. La phrase « rien ici n'ajoute ni ne retire un droit » est retirée : des lectures ont été ouvertes par délégation.
- Historique : treize gestes sensibles alors, quatorze depuis. La table des stories a été relevée sur les 120 stories.
- § 7 : quatre questions, A à D. Titre, introduction et les deux liens suivent.
- § 6, SEC-017 : quatre chiffres, et non trois.

Aucune règle, aucun droit, aucune route ne change.

## Recompté

- Gestes sensibles : quatorze lignes au § 5, quatorze routes du contrat qui portent `code_recent_requis`.
- Citations : les 28 exigences, comparées par script aux 120 stories. Aucun écart.
- Lectures à relire : vingt dans la matrice, dont les trois dites nouvelles au § 5.

## Pas fait

- Les ADR 0065 et 0068 disent treize routes dans un amendement du 2026-12-25, puis quatorze dans un amendement suivant. Texte daté,
  laissé tel quel.
- Les autres remarques : à d'autres personas. Le PO n'a rien relu. Rien n'est poussé.

# 2026-12-26 : les décisions du PO dans la sécurité

- **Base** : `f503dfa9`. **Demande** : porter dans `securite.md` les décisions de @gilmry du 2026-12-26.

## Fait

- **Délai d'un nouveau titre de syndic, supprimé.** Retiré de SEC-014, de sa table de tests au § 5, du rejeu après une restauration et des lignes du
  § 6. Une table de deux lignes dit ce qui reste à prouver : le constat est accepté le jour même, et le serveur lit son horloge.
- **Story 6.22** : plus citée. Le Scrum Master la retire à l'étape suivante.
- **Statuts** : ce que le PO a gardé, supprimé, et accepté comme base de travail. Les réserves du juriste et du comptable y sont, et le
  passage au code n'est pas accordé.
- La « Liste à relire » d'un accès fermé est une sortie de la commande du serveur. Elle ne change pas.

Aucune règle, aucun droit et aucun contrôle ne s'ajoute.

## Pas fait

- Les stories, la maquette, `PROJET.md` et `ROADMAP.md` : aux personas suivants. La trace de la maquette n'est pas rejouée.
- Un juriste et un comptable n'ont rien confirmé. Rien n'est poussé.

# 2026-12-26 : verrous, désignation d'un mandataire et effacement

- **Base** : `29ceb3df`. **Demande** : aligner `securite.md` sur les règles et l'architecture écrites depuis `82acfb58`.

## Fait

- **SEC-009** : les fiches triées, puis les ACP triées. Une table neuve au § 5 reprend les tests de concurrence de l'ADR 0070 et leurs défauts,
  dont ceux du courriel (SEC-020).
- **Mandataire d'un lot** : aucun accès ouvert, fin dans trois cas, plus de vote ni d'appel ensuite, jamais de reprise.
- **Effacement** : retenu par un titre ou une désignation, en cours ou à venir. Au rejeu après une restauration, il est refait sans être jugé.
- § 6 : trois lignes mises à jour, une ligne pour l'ordre des verrous.
- Citations à ajouter par le Scrum Master, dites dans la table du § 5 : SEC-003 en 2.5, 4.7 et 5.6 ; SEC-009 en 1.6 et 3.7.

Aucune règle, aucun droit et aucun contrôle ne s'ajoute.

## Pas fait

- Stories et maquette : aux personas suivants. Un juriste n'a rien confirmé.
- Aucun test n'est joué : il n'y a pas de code. Rien n'est poussé.

# 2026-12-26 : contrôle `codes` réparé, nom, représentant et recherche dans toutes les ACP

- **Base** : `e4428818`. **Demande** : réparer `conception`, rouge depuis `f6ef063c`, et aligner `securite.md` sur l'ADR 0065.

## Erreur de l'étape précédente

`conception` était rouge au moment du commit `f6ef063c`, contrôle `codes`. Le message de ce commit le dit vert : c'est faux. Le gate le
disait, et l'architecte sécurité a lu sa sortie à travers un filtre qui cachait cette ligne. Rien n'a été changé après le gate.

## Fait

- « titre_en_cours » et « mandataire_de_lot » : noms d'exemple, entre guillemets.
- § 5, deux tables neuves : chercher une personne dans toutes les ACP, une panne n'est jamais un « rien trouvé » ; nom et coordonnées dans une ACP.
- Représentant d'une société : effacement retenu, et destinataires d'un second facteur retiré, d'un accès fermé et d'un nom corrigé.
- § 6 : deux lignes mises à jour, une ligne neuve.
- Citations à ajouter par le Scrum Master, en plus des précédentes : SEC-001 en 1.6 et 2.5, SEC-002 en 2.5, SEC-020 en 0.3 et 2.5.

Aucune règle, aucun droit et aucun contrôle ne s'ajoute.

## Pas fait

- Stories et maquette : aux personas suivants. Un juriste n'a rien confirmé. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : aucun titre pour soi, et mandat de syndic échu

- **Base** : `fb717098`. **Demande** : aligner `securite.md` sur S3, A5, S5 et M2.
- **Aucun titre pour soi** : représentante d'une société comprise, à l'inscription et à la confirmation. Un test de quatre cas, avec ses défauts.
- **Mandat de syndic échu** : compte tant que le syndic garde des pouvoirs, pour l'effacement et pour les trois annonces. Un test, avec ses défauts.
- **Citation à ajouter** en plus des précédentes : SEC-009 en 1.13.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Un juriste n'a rien confirmé. Rien n'est poussé.

# 2026-12-26 : ordre des titulaires, jour d'effet, titre du successeur clos

- **Base** : `3ce2a9cf`. **Demande** : aligner `securite.md` sur C5, FR-013, A5 et l'architecture, § 4.
- **Ordre des titulaires** : l'appel qui suit une désignation finie s'adresse selon l'ordre écrit en C5 et FR-013.
- **Effacement** : un autre mandataire désigné libère au jour d'effet, pas la veille. La ligne sur les deux raisons était déjà juste.
- **Mandat échu** : un test neuf dans la table des verrous, titre du successeur clos en même temps qu'un des quatre gestes, avec ses défauts.
- **Citations à ajouter** : aucune.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Un juriste n'a rien confirmé. Rien n'est poussé.

# 2026-12-26 : une fiche effacée ne sert plus

- **Base** : `404d90c6`. **Demande** : aligner `securite.md` sur A5, FR-045 et les ADR 0065, 0069 et 0070.
- **Refus** : 422 « fiche_effacee » à la place de 409, après les 403 et avant le contrôle de version.
- **Tests** : une table neuve au § 5, avec ses défauts. Trois tests de plus pour la recherche dans toutes les ACP.
- **Citations à ajouter** : SEC-003 en 4.5 ; SEC-020 en 1.9, 1.13, 1.15, 1.22, 1.23, 3.7 et 6.16.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : sessions et liens, PV signé, réponse d'un effacement

- **Base** : `319aa74e`. **Demande** : relire quatre commits et aligner `securite.md` sur les ADR 0069, 0070 et 0071.
- **Sessions et liens** : une table neuve au § 5, avec ses défauts. Une ligne précise « même réponse, même durée ».
- **Signature d'un PV** : ordre des verrous, titre non préparé, signataire admis. Mêmes mots ajoutés dans l'architecture, § 4.
- **Effacement et restauration** : réponse, rejeu par la liste des clés détruites, liste à refaire. Un délai de garde est à convenir avec Sluis.
- **Citations à ajouter** en plus des précédentes : SEC-005 en 3.4, SEC-009 et SEC-020 en 4.9, SEC-014 en 1.25.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : session de qui agit, liens de vente, mot de passe oublié

- **Base** : `9223dab0`. **Demande** : relire ce commit et aligner `securite.md` sur les ADR 0065 et 0069.
- **Session de qui agit et liens de vente** : une table neuve au § 5, avec ses défauts.
- **Mot de passe oublié** : réponse, limite, demande gardée, suite. Tests ajoutés à la table des sessions et des liens.
- **Citations à ajouter** en plus des précédentes : SEC-005 en 1.3, 1.6, 1.9, 1.10, 1.16, 2.4, 4.15, 6.5 et 6.12 ; SEC-009 en 6.5.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : gestes sans retour, limites de demande, 132 stories

- **Base** : `88aec7c1`. **Demande** : aligner `securite.md` sur le seizième amendement de l'ADR 0069 et sur les stories.
- **Gestes sans retour** : dits au § 5 et au § 6. Le test du constat remplacé est ajouté, avec ses défauts.
- **Mot de passe oublié** : les deux tests de limite portent maintenant leurs chiffres.
- **Citations** : relevées dans les 132 stories. La table du § 5 dit vrai, et il n'y a plus rien à ajouter.
- **Historique** : les lignes du 2026-12-25 gardent « 120 », le compte de ce jour, et disent « 132 depuis ».
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : premier constat et constat sans suite

- **Base** : `b2a691b5`. **Demande** : deux lignes de `securite.md` à aligner sur 6.10, 6.15 et l'architecture, § 4.
- **Test du constat et de l'accès fermé** : il couvre aussi le premier constat et « sans suite ».
- **Citations** : 6.10 ajoutée à SEC-005. Relevé refait dans les 132 stories pour les 28 exigences : la table dit vrai.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : liste à relire, comptes de l'ACP, assemblée et paiements

- **Base** : `5900a96e`. **Demande** : porter dans `securite.md` les dix-septièmes amendements des ADR 0065, 0069 et 0070.
- **Liste à relire** : toutes les ACP où la personne a fait un tel acte, titre clos ou non. Deux tests neufs.
- **Session de qui agit et liens de vente** : compte de l'ACP et accès fermé ; lien dont l'auteur a effacé sa fiche.
- **Assemblée et paiements** : une table neuve au § 5, à deux connexions.
- **Table des routes de l'architecture, § 4** : relue route par route. Les remarques sont remises à l'Architecte.
- **Citations à ajouter** : SEC-005 en 1.18 et 2.6 ; SEC-009 en 1.18, 2.6, 4.4, 4.6, 5.5 et 5.19.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.

# 2026-12-26 : titre clos, avoir rendu et effacement, citations

- **Base** : `80a77038`. **Demande** : porter dans `securite.md` le dix-huitième amendement de l'ADR 0069, et réaligner les citations.
- **Session de qui agit** : clore un titre et retirer une délégation, dans la règle et dans trois tests.
- **Avoir rendu et effacement de la même personne** : deux tests, virement et espèces, dans les deux ordres.
- **Citations** : relevées par script dans les 132 stories pour les 28 exigences. La table dit vrai, « À ajouter » vaut « rien ».
- **Table des routes de l'architecture, § 4** : raisons corrigées relues.
- Aucune règle ne s'ajoute ici. Aucun test n'est joué. Rien n'est poussé.
