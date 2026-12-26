# 2026-12-26 : Chercheur UX, des textes d'écran qui promettaient trop

- **Base** : `d1452b67`. **Demande** : corriger la remarque 2 de la [validation](../conception/validation.md).

## Fait

- L'écran du dépannage disait « Vous pouvez tout lire, sauf les votes ». Il dit : « Vous pouvez lire l'ACP, mais pas qui a voté pour, ni la
  pièce d'un remboursement. » Ce sont les deux limites que la matrice nomme pour un dépannage. « Tout » a disparu : d'autres
  détails sont réservés au syndic.
- La même promesse, ailleurs dans la maquette :

| Où | Avant | Après |
|---|---|---|
| Accueil d'un copropriétaire | Vous lisez tout ce qui concerne l'immeuble, et votre part. | Vous lisez les charges, les pièces communes, les assemblées et votre part. |
| Dossier, comptable externe | Vous voyez les pièces des comptes. | Vous voyez les pièces des comptes, sauf celles d'un remboursement. |
| Comptes, titre de la liste | Tout lire | Lire les comptes |
| Consigne, les lots en dépannage | Tout se lit, rien ne s'écrit. | Les lots se lisent, rien ne s'écrit. |
| Consigne, l'assemblée lue par le conseil | Il lit tout, sans rien modifier. | Il lit, sans rien modifier. |
| Consigne, le dossier lu par le commissaire | Lin lit tout le dossier | Lin lit le dossier |

- `maquette/README.md` : 917/917, au lieu de 916/916.
- `maquette/v2/joue.json` : trace rejouée. Seule son empreinte change.

Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- `jouer.js`, complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut.
- `navigation.js` : 451 scènes, 49 vues, 0 défaut.
- `couverture.py` : 13 + 227 + 174 + 159 + 224 + 120, soit 917 sur 917.
- Les douze films, rejoués sans être encodés sur la maquette en ligne : seul le film 12 montre un des quatre textes d'écran remplacés, celui
  du dépannage, vers 1 min 03, pendant environ deux secondes, et un instant vers 1 min 13.

## Pas fait

- La vitrine de la version 2 est figée : sa maquette et son film 12 gardent l'ancien texte. Le commentaire du film reste juste. À refaire
  à la prochaine version de la vitrine.
- Les films n'ont pas été rejoués sur les nouveaux écrans.
- Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran.
- Rien n'est poussé.

# 2026-12-26 : textes d'écran imposés par le modèle et le PRD

- **Base** : `027b9257`. **Demande** : deux phrases imposées manquaient à la maquette v2. Chercher aussi les autres.

## Fait

| Où | Texte ajouté | Source |
|---|---|---|
| Chaque action en justice, pour chaque lecteur, au dossier et dans le dossier du notaire | La correspondance avec l'avocat n'est pas ouverte à la partie adverse. | C15, FR-027 |
| Avant le bouton « Demander la liste » : lots, requête, convocation par des copropriétaires | Votre demande est inscrite. Les personnes de la liste la verront. (au lieu de « Votre demande sera inscrite. ») | B9, FR-015 |
| Passation reçue sans syndic suivant | Les adresses n'y sont pas. Vous les lirez en convoquant une assemblée, pour chaque recommandé à poster. Si vous avez un lot, vous pouvez aussi demander la liste des participants. | M6, FR-042 |
| Situation de départ, travaux pas encore facturés | Mieux vaut attendre qu'ils soient facturés pour inscrire ce départ. | PRD, « Trois limites de la comptabilité » |
| Situation de départ, avant la première inscription | Cette situation ne se corrige plus dès qu'une année est close ou qu'une vente est confirmée. | même section |

Les deux premiers sont mot pour mot. Les trois autres rendent une consigne que le PRD donne sans guillemets.
Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- Toutes les citations entre guillemets du modèle et du PRD, de trois mots ou plus, cherchées par script dans la maquette et le contrat. Les
  absentes sont lues une à une. Les consignes « l'écran dit », « montre » ou « conseille » du PRD sont relues à la main.
- Dans un navigateur : les cinq scènes qui montrent une action au dossier portent la phrase sur chacune.
- `jouer.js`, en un seul passage complet : 453 scènes, 2678 refus joués, 8846 écrans contrôlés à 360 et 1280 px, 0 défaut. Dans
  `joue.json`, seule l'empreinte change. `navigation.js` : 451 scènes, 49 vues, 0 défaut. `couverture.py` : 917 sur 917.

## Pas fait

- « Dû par les lots, avoirs déduits », que la story 5.7 place dans `ma-part`, n'y est pas. Ce n'est pas du pur texte : il faut un montant,
  que le contrat donne à calculer depuis l'exercice. Le modèle dit que l'écran « peut » le montrer. À trancher.
- Quand le notaire demande la liste, le syndic lit « Cette demande sera inscrite. » : la phrase imposée s'adresse à qui demande.
- Des annonces du modèle n'ont pas d'exemple dans la maquette : titre clos pour erreur de saisie, titulaires corrigés à la personne
  remplacée. Leur texte vient du serveur.
- La maquette v1 et la vitrine v2 sont figées. Les films ne sont pas rejoués et gardent les anciens textes.
- Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran. Rien n'est poussé.

# 2026-12-26 : maquette v2 ajustée aux règles du 26 décembre

- **Base** : `a515ec04`. **Demande** : remarques 3 à 5 de la [validation](../conception/validation.md), règles du 26 décembre, puis un seul
  rejeu complet.

## Fait

| Où | Avant | Après |
|---|---|---|
| Ma part, sous le solde (story 5.7) | rien | « Dû par les lots, avoirs déduits », pour toute l'ACP. Absent après un départ, quand le compte est arrêté |
| Demander la liste des participants | Votre demande est inscrite. | Votre demande sera inscrite. |
| Situation de départ, lots | « vente » | « transfert » |
| Titre et constat d'un nouveau syndic | quinze jours à attendre | plus rien : le délai est supprimé, avec sa scène |
| Mes données, effacement (v1 et v2) | un titre en cours refuse | un titre en cours ou à venir refuse, et être le mandataire désigné d'un lot aussi |
| Lot dont le mandataire a fini (story 6.30) | rien | participation suspendue, avec les deux causes et ce qui la rétablit |
| Inscrire le mandataire d'un lot | les seuls titulaires | aussi une personne qui n'est pas titulaire, comme le modèle le permet |

- Story 6.30 au lot 2, avec quatre scènes : la part vendue, le lot suspendu, le nouveau mandataire, le lot revenu à une seule personne.
  Story 6.22 ôtée.
- Trois scènes neuves pour les refus : un titre à son propre nom, un constat avec un mandat échu, l'effacement d'un mandataire de lot.
- Pourquoi « mandat échu » manquait : le refus était bien joué, mais avec l'ancien texte d'action. La couverture compare le texte entier du
  contrat, qui avait changé.

Aucune règle, aucun droit, aucune route ne change.

## Prouvé

- `jouer.js`, en un seul passage complet : 459 scènes, 2676 refus joués, 8858 écrans contrôlés à 360 et 1280 px, 0 défaut.
- `navigation.js` : 457 scènes, 49 vues, 0 défaut. `couverture.py` : 13 + 228 + 172 + 159 + 225 + 121, soit 918 sur 918.
- Défaut remis : chacun des quatre refus, ôté à son tour d'une copie de la trace, donne un trou à son nom et le code 1.

## Pas fait

- La vitrine de la version 2 est figée : sa maquette et ses films gardent les anciens textes, dont le délai supprimé.
- La couverture ne lit toujours pas la ligne « Écran » des stories. Le total de la story 5.7 y est entré à la main, dans `attendus.json`.
- Aucun essai avec de vraies personnes, ni vrai téléphone, ni lecteur d'écran. Rien n'est poussé.
