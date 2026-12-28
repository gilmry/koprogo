# Pertinence des tests de la 0.1.0

Relu le 2026-12-27 par le Testing engineer, sur `5d77126f`. Proposé, décidé par délégation du PO.
Aucun code produit n'existe : on juge ici le texte des tests, pas leur résultat.

## 1. Verdict : CONCERNS

Les tests sont solides sur les dates, les titres et les montants. Tous les calculs refaits sont justes.
Mais, à sept endroits, un défaut de vote, d'argent ou de titre passerait sans être vu. Il faut écrire ces sept cas
avant le code de leur story. Aucun ne remet une règle en cause.

- **Relu** : les 580 lignes de test des stories, les 156 scénarios du PRD, les 206 notes de mutants du 27 décembre.
  Le [catalogue](../../tests/mutants/catalogue.toml) compte 349 mutants depuis le 28 décembre. Les 143 neufs ne sont pas relus ici.
- **Jugé un par un** : 72 mutants, 24 sur les votes, 26 sur l'argent, 22 sur les titres.
- **Repères** : `4:224` veut dire ligne 224 du fichier de l'epic 4, dans [stories](stories/README.md).
  `prd:252` veut dire ligne 252 du [PRD](prd.md). `modele:687` renvoie au [modèle](../domaine/modele-de-domaine.md).

### Bloquants, avant le code de la story

| N° | Où | Trou constaté | À écrire | Qui reprend |
|---|---|---|---|---|
| B1 | 4:224-227, prd:250, prd:1302, M-R-G9-3 | Deux tiers : tous les totaux font 660, et 440 tombe juste. Un seuil arrondi vers le bas passe | 439 pour, 220 contre, refusé (§ 3.1) | Scrum master, Product manager |
| B2 | 4:168-175, prd:1257, M-R-G5-2 | Quorum : aucun cas à 500 quotités exactement | 500 et six têtes, atteint ; 499 et sept têtes, manqué (§ 3.1) | Scrum master, Product manager |
| B3 | 4:166, prd:1254, M-R-G8-2 | Procurations : aucun cas à dix pour cent exactement | 100 voix sur 1 000, permis (§ 3.1). Dire d'abord si les voix du mandataire comptent | Analyste pour G8, puis Scrum master |
| B4 | 4:224, prd:252 | Quatre cinquièmes : un seul cas, adopté. Mettre trois quarts à la place passe | 790 pour, 200 contre, refusé (§ 3.1). Mutant écrit : M-R-G9-4 | Scrum master |
| B5 | 5:552, prd:1465, M-R-C2-1 | 10 000,10 € donne 500,01 € par les deux arrondis | 10 000,05 € donne 500,01 € ; au plus proche, 500,00 € | Scrum master, Product manager |
| B6 | 1:353-383, prd:608-617, M-R-T5-2 | T5 : aucun test ne délègue un pouvoir que le syndic n'a pas | Refusé, et aucune délégation ne naît (§ 3.3) | Scrum master, Product manager |
| B7 | 5:73, 5:84, prd:1479, prd:1489 | Reste d'une répartition : A1 est à la fois le premier lot et le plus grand reste. Donner tout le reste au premier lot passe | 100,07 € aux Tilleuls : le centime va à G1 (§ 3.2). Mutant écrit : M-R-C4-2 | Scrum master |

### Importants, avant la release

| N° | Où | Trou constaté | À écrire | Qui reprend |
|---|---|---|---|---|
| I1 | 6:634-642, M-R-C13-3 | Sur 365 jours, arrondir chaque part à part donne toujours le bon total. Le mutant ne meurt que si le tirage au hasard prend une période d'un nombre pair de jours | Une période de trente jours, avec un demi-centime (§ 3.2). La note de M-R-C13-3 porte la valeur | Scrum master |
| I2 | 1:199-200, M-R-M4-1 | « Deux syndics à la même date » ne dit pas la borne. La phrase de 6:94, mandat clos le jour où l'autre commence, est à accorder avec elle | Claire commence le dernier jour de Bruno, puis le lendemain | Analyste pour la borne, puis Scrum master |
| I3 | 4:24 | « Chaque nature donne sa majorité », sans la table des natures. Une nature mal rangée passe | Un test par nature de la liste fermée, avec la majorité attendue écrite à la main. Mutant écrit : M-R-G9-5 | Scrum master |
| I4 | 4:236, 4:266, 4:272, M-R-G7-1, M-R-G7-bis-1, M-R-G11-1 | Trois mutants meurent seulement si le test porte un nombre, et le texte n'en donne pas. G11 n'est testé que pour le syndic | Les valeurs du § 3.1 | Scrum master |
| I5 | 5:244-250, 5:683, M-FR-034-1 à 3 | « Il reste 25,00 € » est vrai dans tous les ordres de paiement. Seul le PRD donne le détail (prd:1661) | 1,00 € de roulement, 24,00 € de réserve, départ éteint | Scrum master |
| I6 | 5:204 | « Quatre trimestres font l'année au centime », sans budget qui force un reste | Budget de 12 000,01 € : la somme des quatre appels fait 12 000,01 € | Scrum master |
| I7 | 0:188, contrat | Le 408 est promis dans la description, mais aucune route ne le déclare. Trop gros et mauvais type de fichier n'ont pas de code (413 et 415 absents) | Déclarer les codes, ou dire lequel les remplace | Architecte |
| I8 | 6:1083-1101, contrat | Exemple « vente_pas_confirmee » (`regle_non_respectee`) : corriger une vente pas confirmée. Aucun test ne l'exerce | Un @negative en 6.33 | Scrum master |
| I9 | prd:511, 5:50, prd:1769, prd:1415, 1:200 | Cinq règles ont un critère, sans test qui le lise : extrait sous huit jours (M11), prestation absente du contrat (M12), conseil élu un par un (M14), contenu de l'état simplifié (C16), frais du procès gagné (C14) | Un test par règle, avec une valeur. C14 : les montants sont écrits (FR-027, 5.3) ; il reste, dans une story, la charge qui n'est pas liée au litige et celle que le litige cite, payée avant lui | Product manager, puis Scrum master |
| I10 | `tests/mutants/catalogue.toml` | Un `test_prevu` est un nom. Rien ne le lie à la valeur qui tue le mutant : c'est la cause de B1 à B3 et B5 | Fait le 28 décembre : chaque note finit par « Tue : » et sa valeur. Reste à l'écrire dans l'ADR 0072 | Architecte |

### Mineurs

- **m1. « Alors » vague.** « Chaque refus dit la règle et quoi faire » (3:164, 4:390) ; « période proche » (4:24) ;
  état du 12 mars sans montant (prd:2542) ; observations des occupants (4:125). Scrum master : écrire l'attendu.
- **m2. @negative à côté de la règle.** Il prouve un droit ou un champ refusé, pas la règle de la story : 5:549, 6:634,
  6:819, 6:92, 4:414. Le cas vrai est souvent au @edge : déplacer suffit. Scrum master.
- **m3. Un @negative qui ne refuse rien** : « une échéance tenue disparaît » (prd:728). Product manager.
- **m4. « Refusé » sans dire si l'objet est « introuvable »** : 5:303, 5:659, 6:133. Scrum master : 403 ou 404.
- **m5. Jugement appelé avant l'acte, vendeur** : la ligne existe dans la table de FR-043, son cas chiffré ne joue que
  l'acte conservatoire. Product manager.
- **m6. Majorité absolue gagnée d'une voix** : 241 contre 240, adopté, manque à côté de 241 contre 241. Scrum master.
- **m7. Exemples de réussite** : 36 du contrat ne sont cités par leur nom dans aucun document. Architecte.

## 2. Couverture du domaine

103 règles trouvées dans le modèle. Le gate vérifie que les quatre classes sont là. Ici, on dit si un cas prouve la
règle citée.

- **Prouvée**, 69 : un cas échoue si la règle est retirée.
- **Trou**, 15 : une partie de la règle peut changer sans qu'un test tombe. Le numéro renvoie au § 1.
- **Lue**, 17 : un scénario existe, sa force n'a pas été jugée à fond.
- Deux règles sont hors de la 0.1.0.

« Où » cite les stories principales, pas toutes. « FR » donne les quatre premières exigences qui citent la règle.

| Règle | modele | FR | Où | État | Trou ou borne vue |
|---|---|---|---|---|---|
| T1 | 110 | 005 | 1.8, 0.3 | Prouvée |  |
| T2 | 111 | 005 | 1.8, 0.3 | Prouvée |  |
| T3 | 112 | 003 008 042 050 | 1.8 | Lue |  |
| T4 | 119 | 006 008 042 | 1.9 | Prouvée |  |
| T4 bis | 122 | 006 031 032 | 1.9 (1:366) | Prouvée |  |
| T5 | 125 | 006 | 1.9 (1:371) | Trou | Redéléguer est refusé. Déléguer un pouvoir hors du sien ne l'est nulle part. B6 |
| T6 | 128 | 003 006 | 1.9 (1:371) | Prouvée |  |
| T7 | 129 | 004 | 1.6 (1:206) | Prouvée |  |
| T8 | 131 | 004 045 | 0.3, 1.23 | Prouvée |  |
| T9 | 147 | 040 | 3.1, 5.9 | Lue |  |
| T10 | 152 | 004 006 008 046 | 1.23, 1.36 | Prouvée |  |
| M1 | 203 | 004 | 1.6 (1:198) | Prouvée | Trois ans, puis un jour de plus |
| M2 | 204 | 008 009 016 021 … | 6.1, 1.36 | Prouvée |  |
| M3 | 231 | 008 042 045 | 6.3, 6.34 | Prouvée | 90 et 91 jours |
| M4 | 259 | 004 | 1.6 (1:200) | Trou | Même date seulement, pas le jour en commun. I2 |
| M5 | 262 | 042 | 6.3 | Prouvée |  |
| M6 | 264 | 042 | 6.8 | Prouvée | 30 et 31 jours |
| M10 | 276 | 004 | 1.6 | Prouvée |  |
| M11 | 278 | 004 | aucun test | Trou | Le critère existe (prd:511), aucun test ne lit l'échéance de huit jours. I9 |
| M12 | 280 | 036 | 5.2 (5:50) | Trou | Forfait lu au @happy. « Une prestation absente ne se paie pas » n'a pas de test. I9 |
| M13 | 283 | 036 | 5.2 (5:57) | Prouvée | Dernier jour, puis le lendemain |
| M14 | 285 | 004 | 1.6 (1:200) | Trou | Fin du titre prouvée. « Élus un par un » n'a pas de test. I9 |
| M15 | 288 | 004 | 1.6 | Lue |  |
| M16 | 293 | 004 009 | 1.6 | Lue |  |
| M17 | 296 | 004 032 | 1.7 (1:313) | Prouvée |  |
| M18 | 299 | 004 | 1.7 (1:309) | Prouvée |  |
| M20 | 302 | 004 | 1.7 (1:313) | Prouvée |  |
| M19 | 307 | 004 | 1.7 (1:313) | Prouvée |  |
| M7 | 315 | 008 020 032 | 6.2 | Prouvée |  |
| M21 | 321 | 008 042 045 | 6.2 | Prouvée |  |
| M8 | 342 | 004 008 | 1.6, 6.2 | Prouvée |  |
| M9 | 344 | 008 035 | 5.9 (5:345) | Prouvée |  |
| M22 | 347 | 035 | 5.9 (5:345) | Prouvée |  |
| A1 | 356 | 004 011 012 024 … | 0.4, 2.3 | Prouvée |  |
| A2 | 367 | 001 012 013 014 … | 2.3, 5.15, 5.17 | Prouvée |  |
| A3 | 370 | 011 012 016 024 … | 0.4, 5.3 | Lue |  |
| A4 | 372 | 016 044 | 2.11, 3.x | Lue | L'« état du 12 mars » du PRD (prd:2542) n'a pas de valeur. m1 |
| A5 | 374 | 002 032 034 045 … | 1.21 | Lue |  |
| A6 | 480 | 012 032 | 5.3, 5.2 | Prouvée |  |
| A7 | 483 | 012 026 046 | 4.10, 1.23 | Prouvée |  |
| A8 | 488 | 006 012 014 030 … | 1.23, 5.2 | Prouvée |  |
| B1 | 529 | 011 012 031 | 2.1, 2.2 | Prouvée | 999, 1 000 |
| B2 | 536 | 010 011 012 031 … | 2.4 | Prouvée |  |
| B3 | 604 | 013 033 046 | 2.5, 4.7 | Prouvée |  |
| B4 | 621 | 013 033 | 2.4, 5.6 | Prouvée |  |
| B5 | 623 | 010 | 2.1 | Prouvée |  |
| B11 | 625 | 010 | 2.1 (2:24) | Prouvée | 19 et 20, 25 en tout |
| B6 | 633 | 014 | 2.1 (2:24) | Prouvée |  |
| B7 | 636 | 001 | 2.2, 2.4 | Prouvée |  |
| B8 | 639 | 014 | 2.6 | Lue |  |
| B9 | 642 | 015 025 042 043 | 3.3, 4.3 | Prouvée |  |
| B10 | 647 | - | - | Hors 0.1.0 | prd:87 |
| G0 | 652 | 020 | 4.1 (4:24) | Lue | « Période proche » sans date. m1 |
| G1 | 654 | 012 021 031 | 4.4 | Prouvée | 14 et 15 jours |
| G2 | 655 | 002 012 021 031 | 4.4 (4:131) | Prouvée |  |
| G3 | 664 | 008 025 | 4.3 (4:69) | Prouvée | 200, 199 ; 30e, 31e jour |
| G4 | 675 | 020 | 4.7 (4:225) | Prouvée |  |
| G5 | 678 | 022 | 4.5 (4:168) | Trou | Moitié des têtes et 750 : oui. 500 quotités : non. B2 |
| G6 | 681 | 022 | 4.13 | Prouvée | 14 et 15 jours |
| G7 | 683 | 023 | 4.8 (4:264) | Prouvée | Avec procuration, pas de valeur. I4 |
| G7 bis | 685 | 023 | 4.8 (4:266) | Trou | Aucun nombre. I4 |
| G8 | 687 | 022 | 4.5 (4:166) | Trou | Dix pour cent exactement : aucun cas. B3 |
| G9 | 689 | 020 023 | 4.7 (4:224), 4.1 (4:24) | Trou | Deux tiers arrondis, quatre cinquièmes manqués, table des natures. B1, B4, I3 |
| G10 | 691 | 023 | 4.7 (4:227) | Prouvée |  |
| G11 | 699 | 023 | 4.7 (4:236) | Trou | Syndic seulement, pas un autre prestataire. I4 |
| G12 | 701 | 024 | 4.9 | Prouvée |  |
| G13 | 707 | 024 | 4.9 | Prouvée |  |
| G14 | 710 | 023 | 4.13 | Prouvée | 29 et 30 jours |
| G15 | 712 | 026 | 4.10 (4:344) | Prouvée | 31 octobre, puis 28 ou 29 février |
| G16 | 717 | 023 | 4.8 (4:268) | Prouvée |  |
| G17 | 720 | 022 023 024 | 4.6 | Prouvée |  |
| G18 | 742 | 022 | 4.5 (4:166) | Prouvée |  |
| G19 | 744 | 008 022 | 4.5 (4:168) | Prouvée |  |
| G20 | 749 | - | - | Hors 0.1.0 | prd:87 |
| G21 | 751 | 021 | 4.4 (4:125) | Lue | Affiche prête ; la lecture des observations n'a pas de test. m1 |
| G22 | 753 | 020 036 | 4.1, 5.2 | Lue |  |
| G23 | 756 | 020 025 | 4.2 | Prouvée | Trois semaines, un jour de moins |
| C1 | 775 | 014 031 032 033 … | 5.5 | Lue |  |
| C2 | 784 | 013 016 030 031 … | 5.16 (5:552) | Trou | 550,00 € : oui. Arrondi vers le haut : non. B5 |
| C3 | 805 | 033 | 5.6 | Prouvée | 24,00 € sur 504,00 € |
| C4 | 814 | 031 | 5.3 (5:73, 5:84) | Trou | Le reste va au premier lot dans les deux cas. B7 |
| C5 | 816 | 013 031 033 043 | 5.6 (5:204) | Prouvée | 472,50 €, un seul appel |
| C6 | 826 | 036 | 5.2 (5:54) | Prouvée |  |
| C7 | 828 | 043 | 6.4 | Prouvée | 15 et 16 jours |
| C8 | 841 | 013 016 035 043 … | 6.13, 6.19, 5.18 | Prouvée |  |
| C9 | 1017 | 030 035 | 2.1, 5.9 | Lue |  |
| C10 | 1019 | 030 | 5.1, 5.16 | Prouvée |  |
| C11 | 1021 | 032 036 043 | 5.3 (5:79) | Prouvée |  |
| C12 | 1027 | 014 036 | 5.2 | Prouvée |  |
| C13 | 1031 | 012 031 032 033 … | 6.17 (6:634) | Trou | Montants justes. Demi-centime : non. I1 |
| C14 | 1087 | 027 | 5.3 (5:102) | Trou | Montants écrits. Aucune story ne teste une charge qui n'est pas liée au litige, ni une charge payée avant lui et citée par lui. I9 |
| C15 | 1089 | 027 041 046 | 4.11 | Prouvée |  |
| C16 | 1096 | 034 035 043 046 | 5.9 | Trou | Le contenu de l'état (espèces, compte) n'est lu par aucun test. I9 |
| C17 | 1117 | 035 | 5.9 (5:338) | Lue | Un seul cas, vingt lots en cours d'exercice |
| C18 | 1119 | 036 | 5.2, 3.1 | Lue |  |
| C19 | 1120 | 012 016 031 032 … | 5.18, 5.20, 6.32 | Prouvée |  |
| C20 | 1249 | 014 016 035 043 | 5.1, 5.9 | Prouvée |  |
| S1 | 1383 | 001 002 004 007 … | 1.8, 1.10 | Prouvée |  |
| S2 | 1394 | 007 046 | 1.10 | Prouvée | Quatre heures |
| S3 | 1397 | 004 043 050 | 1.6, 1.23 | Prouvée |  |
| S4 | 1410 | 001 002 004 046 | 1.6, 1.13 | Prouvée |  |
| S5 | 1431 | 007 045 046 050 | 1.17, 1.21 | Lue |  |
| S6 | 1505 | 004 | 1.8 | Lue |  |

Bornes bien tenues, des deux côtés : convocation, seconde séance, unanimité reportée, cinquième des quotités, mandat
de trois ans, remise du dossier, dossier de vente, réserve de 550,00 € et 549,99 €, avoir de 96,00 € et 96,01 €,
note de 100,01 € et 100,02 €.

## 3. Relecture ligne à ligne

### 3.1 Votes et majorités : 24 mutants

18 meurent. 3 survivent : M-R-G9-3, M-R-G5-2 et M-R-G8-2. 3 dépendent d'une valeur absente du texte : M-R-G7-1,
M-R-G7-bis-1 et M-R-G11-1. Ce compte est celui du 27 décembre : les six notes portent maintenant leur valeur. Valeurs à écrire, toutes possibles aux Bornes, où
L1 a 199 quotités, L2 1, L3 241, L4 220, L5 240, L6 49, et L7 à L11 10 chacun :

| Cas | Voix | Calcul | Attendu | Avec le défaut |
|---|---|---|---|---|
| Deux tiers, B1 | L1 et L5 pour, 439 ; L4 contre, 220 ; les autres présents s'abstiennent | 2/3 de 659 = 439,33 | Refusé | Adopté |
| Quorum atteint, B2 | L4, L5, L7, L8, L9, L10 | 6 têtes sur 11, 500 quotités | Séance ouverte | Manqué |
| Quorum manqué, B2 | L1, L2, L4, L6, L7, L8, L9 | 7 têtes sur 11, 499 quotités | Manqué | Ouverte, si seules les têtes comptent |
| Procurations, B3 | L6 porte L2 et L7 à L11 | 49 + 1 + 50 = 100 sur 1 000 | Permis | Refusé |
| Quatre cinquièmes, B4 | L3 à L10 pour, 790 ; L1 et L2 contre, 200 ; L11 s'abstient | 4/5 de 990 = 792 | Refusé | Adopté, si le seuil est à trois quarts |
| Absolue, m6 | L3 pour, 241 ; L5 contre, 240 ; les autres s'abstiennent | 241 sur 481 | Adopté | Refusé, si l'on exige plus d'une voix |
| Plafond, I4 | Au Parc, le promoteur, 800, porte un absent de 20 ; six autres présents, 120 | Plafond après la procuration | Vote pour 120 | 140 |
| Ascenseur, I4 | Aux Tilleuls, vote des seuls lots qui paient | Bruno a A1 et G1 | Bruno compte 160, sur 940 | 190, sur 1 000 |
| Prestataire, I4 | Un copropriétaire, pas syndic, vote sur le contrat de sa société | Exclu, nommé dans `exclus` | Ses voix ne comptent pas | Elles comptent |

Pour B3, la valeur suppose que les voix propres du mandataire comptent dans les dix pour cent. G8 (modele:687) parle du
« total des voix » sans le dire. C'est une question pour l'analyste, avec sa source.

### 3.2 Argent : 26 mutants

M-R-C2-1 survit. M-R-C13-3 est presque impossible à tuer avec les cas écrits. M-FR-034-1 à 3 survivent aux tests de la story
qui les porte. Les vingt et un autres meurent. Compte du 27 décembre : la valeur est depuis dans la note de chacun.

**Reste d'une répartition, B7.** Une charge de 100,07 € aux Tilleuls :

| Lot | Part exacte | Part attendue |
|---|---|---|
| A1, A2, B1, B2 | 16,0112 | 16,01 € chacun |
| C1, C2 | 15,0105 | 15,01 € chacun |
| G1 | 3,0021 | 3,01 € |
| G2 | 3,0021 | 3,00 € |

Total : 100,07 €. G1 et G2 ont le plus grand reste, l'ordre des lots les départage. Avec le défaut, A1 aurait 16,02 €.
La règle C4 dit seulement que la somme est exacte ; le partage du reste vient du PRD (prd:1489). L'analyste peut l'écrire
dans C4.

**Demi-centime d'une vente, I1.** Facture de 100,07 € pour juin 2027. Part de A2 : 16,01 €. Jouissance le 16 juin :
quinze jours chacun, soit 8,005 €. Nadia porte 8,01 €, Ida a le reste, 8,00 €. Avec le défaut, 8,01 € chacune :
un centime de trop.

**Paiement de Nadia, I5.** Elle doit 25,00 € de départ, 480,00 € de roulement et 24,00 € de réserve. Elle paie 504,00 €. Le
départ est éteint, il reste 1,00 € de roulement et 24,00 € de réserve. Si le plus récent passe d'abord, il reste aussi
25,00 €, mais ce sont ceux du départ. Le total seul ne prouve rien.

**Calculs refaits.** Les tables de FR-032, FR-034 et FR-043, les treize cas de travaux, les deux ventes après clôture et
l'écriture corrective. Aucun écart.

### 3.3 Titres et mandats : 22 mutants

M-R-T5-2 et M-R-M4-1 survivent au texte. Les vingt autres meurent. Compte du 27 décembre : la valeur est depuis dans la note de chacun.

- **T5, B6.** Bruno délègue à Anne un pouvoir hors du sien, refusé, aucune délégation ne naît. Puis Anne, déléguée,
  tente cet acte : refusé aussi.
- **M4, I2.** Le mandat de Bruno finit le 31 mars 2028. Claire commence le 31 mars, refusé. Le 1er avril, accepté.
- Le syndic provisoire à côté du syndic en titre (modele:259) n'a pas de cas vu.

### 3.4 Mutants évidents qui manquent

Tranché par le Veilleur mutants le 28 décembre. Une règle du modèle peut avoir plus de cinq mutants ; une exigence SEC ou FR, non.

- Quatre cinquièmes remplacés par trois quarts : M-R-G9-4. Nature rangée dans une autre majorité : M-R-G9-5.
- Tout le reste au premier lot : M-R-C4-2. Nature de charge mal rangée : M-R-C13-6.
- Pas inscrits, faute d'un test qui porte un nom dans les stories : un cinquième des quotités exactement (G3, 4.3) ; délai de
  recours compté en jours (G15, 4.10) ; trop-perçu rendu deux fois à la première clôture (C8, C20).

### 3.5 Le reste, par échantillon

Les 134 autres mutants du 27 décembre : note et nom de test lus, force non jugée. Leurs stories ont été lues.

## 4. Scénarios d'acceptation

À lire par le PO, à rejouer de bout en bout. Personnes et montants sont fictifs. « P2 » renvoie au
[parcours](parcours.json) 2.

1. **Une ACP naît (P1).** Sofia saisit huit lots qui font 999 quotités. Elle valide : c'est refusé, il
   en manque 1. Elle corrige à 1 000 et valide. L'ACP existe.
2. **La toiture est votée (P2).** Bruno réunit les Tilleuls. 510 voix pour, 150 contre. Il en fallait 440. C'est
   adopté. Le PV nomme Omar, qui a voté contre.
3. **Pas assez de monde (P3).** Trois copropriétaires sur six, 540 quotités. Le quorum est manqué. Une seconde séance
   est possible dès le quinzième jour, pas le quatorzième.
4. **Une facture devient ma part (P4).** Facture de 100,01 €. Nadia lit sa part, 16,00 €, et son calcul. Le total
   des huit parts fait 100,01 €.
5. **Je paie mon trimestre (P4).** Nadia reçoit un appel de 504,00 €, dont 24,00 € pour la réserve. Elle devait déjà
   25,00 €. Elle paie 504,00 €. Il reste 1,00 € de roulement et 24,00 € de réserve.
6. **J'ai trop payé (P10).** Paul paie 600,00 € pour 504,00 €. Il a un avoir de 96,00 €. Son appel suivant de
   504,00 € ne lui laisse que 408,00 € à payer.
7. **L'année se clôt (P10).** 12 000,00 € appelés, 11 000,00 € dépensés. L'ACP rend 1 000,00 €. Nadia reçoit 160,00 €.
8. **On change de syndic (P5).** Le mandat de Bruno finit le 31 mars 2028. Claire commence le 1er avril. Ce jour-là,
   Bruno ne peut plus inscrire un paiement. Il lit encore son dossier jusqu'au 29 juin.
9. **Plus de syndic (P6).** Personne ne succède à Bruno. Paul, du conseil, convoque et tient la séance. Claire est élue. Sofia
   confirme son titre. Les paiements repartent.
10. **Un lot est vendu (P7).** Nadia vend A2 à Ida, le 15 juin 2027. Les 480,00 € de roulement sont rendus à Nadia et
    demandés à Ida. À la clôture, Nadia reçoit 164,38 € et Ida doit 4,38 €.
11. **Les copropriétaires exigent une assemblée (P11).** Deux d'entre eux, 320 quotités, la demandent. Il en fallait 200.
    Bruno ne fait rien pendant trente jours. Le trente et unième, ils convoquent eux-mêmes.
12. **Chacun chez soi (P8).** Nadia ouvre l'adresse d'une autre ACP. La réponse est la même que pour une ACP qui n'existe
    pas. Elle ne lit pas non plus le détail du compte de Paul.
13. **On efface mes données (P8).** Paul a quitté l'ACP et demande l'effacement. Son compte et son courriel partent. Son
    nom reste au PV signé.
14. **Le PV arrive tard (P13).** L'assemblée s'est tenue avant la fin du mandat de Bruno. Son PV est déposé après.
    Il est accepté, et Sofia peut confirmer le titre de Claire.

Non repris : le parcours 9, préparer l'année, et le 12, tenir le registre. Leurs effets se lisent aux scénarios 5 et 9.

## 5. Tests de contrat

Le contrat a 80 opérations. La story 0.2 (0:27-45) prouve déjà un champ en trop, en moins ou d'un autre type. À ajouter :

1. **Chaque exemple** du contrat est valide pour son schéma, et le serveur rend le même `code` et la même `regle`.
2. **Chaque code déclaré** par une route a un test. **Chaque code rendu** et non déclaré est rouge.
3. **429 et 503** sont déclarés sur les 80 routes. Les stories les exercent sur quelques-unes. Un test générique,
   joué sur la liste des routes, suffit.
4. **401, 403 et 404** : un tableau tiré de la matrice des rôles, route par route et titre par titre. Une ACP inconnue et
   une ACP d'autrui donnent la même réponse.
5. **Clé rejouée** : même envoi, même réponse et un seul acte ; autre envoi, 409.
6. **Le client généré** ne change pas quand on le régénère.
7. **Une route servie sans être au contrat**, ou l'inverse, est rouge.

Réponses qu'aucun scénario n'exerce :

- L'exemple « vente_pas_confirmee » (I8). C'est la seule parmi les 130 exemples de refus. 17 autres ne sont pas nommés, mais un
  scénario les joue en toutes lettres.
- 408, 413 et 415 (I7).
- 204, sur la fermeture de session et le retrait d'un lien de vente : le geste est testé, le code n'est pas nommé.

Reprennent : l'architecte pour le contrat, le Scrum master pour 0.2.

## 6. Change si le PO suit l'inventaire

Le PO a décidé le 27 décembre que le produit avertit au lieu de bloquer, sauf quatre refus. Le classement attend sa réponse.
Rien n'est appliqué ici. Pour chaque ligne, le test prouvera alors trois choses : **l'acte est exécuté,
l'avertissement est montré, la trace existe**. Et une quatrième : si la personne renonce, rien n'est écrit.

| Sujet | Stories | Tests ou mutants touchés |
|---|---|---|
| Convocation de moins de quinze jours, seconde séance trop tôt, unanimité avant trente jours | 4.4, 4.13 | M-R-G1-1, M-R-G6-1, M-R-G14-1 |
| Quorum manqué, quatrième procuration, vote sans droit | 4.5, 4.7 | M-R-G5-1 et 2, M-R-G8-1 et 2, M-R-G11-1, M-R-B3-1 |
| « Adopté » au PV contre le calcul | 4.7, 4.9 | M-R-G9-1 à 3 : le calcul reste, son effet change |
| Requête sous un cinquième | 4.3 | 199 quotités (4:69) |
| Mandat de plus de trois ans, assemblée après le mandat | 1.6, 1.23, 1.36 | M-R-M1-1, M-R-M2-1 à 3 |
| Acte modificatif sans fondement, correction en attente | 2.4, 2.5, 2.10 | Leurs @negative |
| Facture sans décision, de départ ou d'un contrat remplacé ; budget non voté | 5.1 à 5.4, 5.6 | 5:79, 5:202 |
| Clôture avec un acte en attente, assemblée oubliée | 5.12, 6.18, 6.20, 6.21 | M-R-C20-2 |
| Dossier de vente ou remise incomplets | 6.4, 6.8, 6.10 | Leurs @negative |
| Pièce ou motif absents | 1.33, 4.15, 5.2, 6.2, 6.12, 6.15, 6.16, 6.34 | Leurs @negative |
| Avoir dépassé | 5.14 et sa suite | M-FR-034-4, M-SEC-029-3 |

Une borne reste une borne : au quatorzième jour l'avertissement se montre, au quinzième il ne se montre pas. Les
valeurs de B1 à B5 restent donc utiles. T5 (B6) ne change pas : agir sans titre reste refusé.

L'inventaire est hors du dépôt. Les mutants touchés sont repris au catalogue depuis le 28 décembre :
leur note parle d'avertissement là où l'acte n'est plus refusé.

## 7. Pas lu, ou lu en partie

- Pas lus en entier : la matrice des rôles, les preuves de sécurité, les tests d'intrusion, la fiche de conformité, la
  protection des données. Cherchés par mot seulement.
- PRD : tous les tests lus. Les critères de FR-020 à FR-036 lus ; FR-043 lue jusqu'à la ligne 2330 ; ceux des autres, par
  extraits.
- Contrat : codes et exemples lus par script. Les schémas, non.
- Le gate `conception` : liste de ses contrôles lue, pas tout son code ni ses tests. Maquette : non ouverte.
- Foyer, phases B et G de la gouvernance : non lues dans le détail.
- Les tests `@security` ont été lus ; leur force revient à AppSec et au Pentester.
