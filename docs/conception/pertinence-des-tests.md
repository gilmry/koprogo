# Pertinence des tests de la 0.1.0

Relu le 2026-12-28 par le Testing engineer, sur `52f0a364`. Première lecture le 2026-12-27, sur `5d77126f`.
Proposé, décidé par délégation du PO. Aucun code produit n'existe : on juge ici le texte des tests, pas leur résultat.

## 1. Verdict : CONCERNS, plus rien de bloquant

Les sept trous bloquants et les dix trous importants du 27 décembre sont fermés dans les textes. Tous les calculs refaits
sont justes. Il restait trois cas de story à préciser, un test à écrire, cinq notes de mutants à corriger et deux noms de test
à changer. Aucun ne remettait une règle en cause. Côté mutants, c'est fait le même jour (§ 7).

- **Aujourd'hui** : les 143 mutants neufs, un par un, sur les 349 d'alors. Les huit règles récrites, T9, T10, M3, A5, G17, C14, C15 et M21.
  Les tests de 61 stories sur 192.
- **Le 27 décembre** : tous les tests d'alors, 156 lignes de test du PRD, 206 notes de mutants, dont 72 jugées à fond.
- **Repères** : `4:308` veut dire ligne 308 du fichier de l'epic 4, dans [stories](stories/README.md). La colonne « modele » donne
  la ligne du [modèle](../domaine/modele-de-domaine.md). Tous valent sur `52f0a364`.

### Remarques bloquantes du 27 décembre : toutes fermées

| N° | Trou d'alors | Fermé par |
|---|---|---|
| B1 | Deux tiers arrondis vers le bas | 4.7 (4:308) : 439 contre 220, refusé, il en faut 440 |
| B2 | Quorum sans cas à 500 quotités | 4.5 (4:231) : 500 et six têtes, atteint ; 499 et sept têtes, manqué |
| B3 | Procurations sans cas à dix pour cent | 4.5 (4:236) : 100 voix, sans avertissement ; 101, avec. G8 dit que les voix du mandataire comptent |
| B4 | Quatre cinquièmes sans cas manqué | 4.7 (4:309) : 790 contre 200, refusé, il en faut 792 |
| B5 | Réserve : les deux arrondis se valaient | 5.16 (5:695) : 10 000,05 € donne 500,01 € |
| B6 | Déléguer un pouvoir que le syndic n'a pas | 1.9 (1:381) : refusé, aucune délégation ne naît |
| B7 | Reste d'une répartition au premier lot | 5.3 (5:101) : 100,07 €, le centime va à G1 |

### Remarques importantes : toutes fermées

| N° | Trou d'alors | Fermé par |
|---|---|---|
| I1 | Demi-centime d'une vente | 6.17 (6:764) : 8,01 € et 8,00 €, note de crédit comprise |
| I2 | Deux syndics, borne non dite | 1.6 (1:199) : 31 mars refusé, 1er avril accepté. M4 dit la borne |
| I3 | Table des natures absente | 4.1 (4:24) : un test par nature, majorité écrite à la main |
| I4 | Votes particuliers sans nombre | 4.8 (4:364, 4:370), 4.7 (4:313) |
| I5 | Ordre des dettes éteintes | 5.7 (5:356) : 1,00 € de roulement, 24,00 € de réserve |
| I6 | Quatre trimestres sans reste | 5.6 (5:276) : 12 000,01 €, le quatrième appel fait 3 000,01 € |
| I7 | 408, 413 et 415 non déclarés | Contrat : 408 sur les 80 opérations, 413 et 415 sur 49. Joués en 0.2 (0:39, 0:43) et 0.7 (0:200) |
| I8 | Exemple « vente_pas_confirmee » | 6.33 (6:1266) |
| I9 | Cinq règles sans test | M11 : 1.7 (1:326). M12 : 5.24 (5:174). M14 : 1.6 (1:196). C16 : 5.9 (5:444). C14 : charge pas liée en 5.3 (5:104), payée avant en 5.27 (5:896) et 6.39 (6:1364) |
| I10 | Rien ne liait un test à sa valeur | ADR 0072 (ligne 59) : la note finit par « Tue : » |

### Mineures

- **Fermées** : m1 (période en 4:34, observations en 4.22, 4.23), m2 et m4 (chaque refus donne son cas), m3 (la phrase est passée au
  @edge, prd:981), m5 (jugement du 20 décembre 2027, 80,00 € à Nadia, 6.13), m6 (241 contre 240, 4:307).
- **Fermée, m7** : 42 exemples de réussite du contrat, sur 117, et 13 exemples de refus, sur 144, n'étaient cités par leur nom nulle part.
  Le test générique de 0.2 joue maintenant chaque exemple (0:38-41, « chaque_exemple_du_contrat_joue »), et compte ceux des routes « à venir ».

## 2. Couverture du domaine

103 règles jugées. Les quatre règles des briques, K1 à K4, sont hors de la 0.1.0 et de la table.

- **Prouvée**, 88 : un cas échoue si la règle est retirée.
- **Trou**, 0. Il y en avait 15.
- **Lue**, 13 : un scénario existe, sa force n'a pas été jugée à fond.
- Deux règles sont hors de la 0.1.0.

« Où » cite les stories principales, pas toutes. « FR » donne les quatre premières exigences qui citent la règle ; cette colonne
date du 27 décembre.

| Règle | modele | FR | Où | État | Trou ou borne vue |
|---|---|---|---|---|---|
| T1 | 134 | 005 | 1.8, 0.3 | Prouvée |  |
| T2 | 135 | 005 | 1.8, 0.3 | Prouvée |  |
| T3 | 136 | 003 008 042 050 | 1.8 | Lue |  |
| T4 | 143 | 006 008 042 | 1.9 | Prouvée |  |
| T4 bis | 146 | 006 031 032 | 1.9 | Prouvée |  |
| T5 | 150 | 006 | 1.9 (1:381) | Prouvée | Pouvoir que le syndic n'a pas : refusé |
| T6 | 153 | 003 006 | 1.9 | Prouvée |  |
| T7 | 154 | 004 | 1.6 | Prouvée |  |
| T8 | 158 | 004 045 | 0.3, 1.23 | Prouvée |  |
| T9 | 174 | 040 | 3.1, 5.26 (5:871), 5.29 | Prouvée | Trois réponses égales, mot pour mot |
| T10 | 182 | 004 006 008 046 | 1.40, 1.41, 4.17, 4.18, 4.21 | Prouvée | Dernier jour compris, puis le lendemain |
| M1 | 316 | 004 | 1.6 | Prouvée | Trois ans, puis un jour de plus |
| M2 | 322 | 008 009 016 021 … | 6.1, 1.36 | Prouvée |  |
| M3 | 349 | 008 042 045 | 6.3, 6.34, 3.17 | Prouvée | 90 et 91 jours |
| M4 | 392 | 004 | 1.6 (1:199) | Prouvée | 31 mars refusé, 1er avril accepté |
| M5 | 401 | 042 | 6.3 | Prouvée |  |
| M6 | 403 | 042 | 6.8 | Prouvée | 30 et 31 jours |
| M10 | 415 | 004 | 1.6 | Prouvée |  |
| M11 | 417 | 004 | 1.7 (1:326) | Prouvée | Le 9 à temps, le 10 en retard |
| M12 | 419 | 036 | 5.24 (5:174) | Prouvée | Prestation absente : avertissement, puis payée |
| M13 | 423 | 036 | 5.2 | Prouvée | Dernier jour, puis le lendemain |
| M14 | 426 | 004 | 1.6 (1:196) | Prouvée | Un point qui nomme deux membres : refusé |
| M15 | 429 | 004 | 1.6 | Lue |  |
| M16 | 434 | 004 009 | 1.6 | Lue |  |
| M17 | 437 | 004 032 | 1.7 | Prouvée |  |
| M18 | 440 | 004 | 1.7 | Prouvée |  |
| M20 | 443 | 004 | 1.7 | Prouvée |  |
| M19 | 448 | 004 | 1.7 | Prouvée |  |
| M7 | 457 | 008 020 032 | 6.2 | Prouvée |  |
| M21 | 464 | 008 042 045 | 6.2, 3.18 | Prouvée |  |
| M8 | 499 | 004 008 | 1.6, 6.2 | Prouvée |  |
| M9 | 502 | 008 035 | 5.9 | Prouvée |  |
| M22 | 505 | 035 | 5.9 | Prouvée |  |
| A1 | 514 | 004 011 012 024 … | 0.4, 2.3 | Prouvée |  |
| A2 | 524 | 001 012 013 014 … | 2.3, 5.15, 5.17 | Prouvée |  |
| A3 | 531 | 011 012 016 024 … | 0.4, 5.3 | Lue |  |
| A4 | 542 | 016 044 | 2.11, 3.x | Lue |  |
| A5 | 544 | 002 032 034 045 … | 3.13, 3.18, 6.34 | Prouvée | Remise incomplète : retenu ; dernier élément expliqué : accepté |
| A6 | 659 | 012 032 | 5.3, 5.2 | Prouvée |  |
| A7 | 662 | 012 026 046 | 4.10, 1.23 | Prouvée |  |
| A8 | 669 | 006 012 014 030 … | 1.23, 5.2 | Prouvée |  |
| B1 | 717 | 011 012 031 | 2.1, 2.2 | Prouvée | 999, 1 000 |
| B2 | 724 | 010 011 012 031 … | 2.4 | Prouvée |  |
| B3 | 803 | 013 033 046 | 2.5, 4.7 | Prouvée |  |
| B4 | 820 | 013 033 | 2.4, 5.6 | Prouvée |  |
| B5 | 822 | 010 | 2.1 | Prouvée |  |
| B11 | 824 | 010 | 2.1 | Prouvée | 19 et 20, 25 en tout |
| B6 | 832 | 014 | 2.1 | Prouvée |  |
| B7 | 835 | 001 | 2.2, 2.4 | Prouvée |  |
| B8 | 846 | 014 | 2.6 | Lue |  |
| B9 | 849 | 015 025 042 043 | 3.3, 4.3 | Prouvée |  |
| B10 | 854 | - | - | Hors 0.1.0 | prd:87 |
| G0 | 859 | 020 | 4.1 (4:34) | Prouvée | 30 novembre, 1er décembre, 16 mars |
| G1 | 866 | 012 021 031 | 4.4 | Prouvée | 14 et 15 jours |
| G2 | 870 | 002 012 021 031 | 4.4 | Prouvée |  |
| G3 | 880 | 008 025 | 4.3 | Prouvée | 200, 199 ; 30e, 31e jour |
| G4 | 895 | 020 | 4.7 | Prouvée |  |
| G5 | 901 | 022 | 4.5 (4:231) | Prouvée | 500 et six têtes, 499 et sept têtes |
| G6 | 909 | 022 | 4.13 | Prouvée | 14 et 15 jours |
| G7 | 915 | 023 | 4.8 (4:370) | Prouvée | 120, et non 140, avec procuration |
| G7 bis | 917 | 023 | 4.8 (4:364) | Prouvée | 160 sur 940 |
| G8 | 919 | 022 | 4.5 (4:236) | Prouvée | 100 voix, puis 101 |
| G9 | 928 | 020 023 | 4.7 (4:308), 4.1 (4:24) | Prouvée | 439 et 440, 790 et 792, chaque nature |
| G10 | 946 | 023 | 4.7 | Prouvée |  |
| G11 | 954 | 023 | 4.7 (4:313) | Prouvée | Syndic, puis autre prestataire |
| G12 | 971 | 024 | 4.9 | Prouvée |  |
| G13 | 978 | 024 | 4.9 | Prouvée |  |
| G14 | 981 | 023 | 4.13 | Prouvée | 29 et 30 jours |
| G15 | 986 | 026 | 4.10 (4:498) | Prouvée | 31 octobre. Ce jour ne distingue pas quatre mois de 120 jours, sauf année bissextile : § 3.5 |
| G16 | 991 | 023 | 4.8 | Prouvée |  |
| G17 | 994 | 022 023 024 | 4.5, 4.6, 4.27 à 4.34 | Prouvée | Dates refaites, justes. Trois cas à préciser : § 3.4 |
| G18 | 1097 | 022 | 4.5 | Prouvée |  |
| G19 | 1100 | 008 022 | 4.5 | Prouvée |  |
| G20 | 1105 | - | - | Hors 0.1.0 | prd:87 |
| G21 | 1107 | 021 | 4.4, 4.22, 4.23 | Prouvée | 12 et 13 juillet |
| G22 | 1129 | 020 036 | 4.1, 5.2 | Lue |  |
| G23 | 1132 | 020 025 | 4.2 | Prouvée | Trois semaines, un jour de moins |
| C1 | 1197 | 014 031 032 033 … | 5.5 | Lue |  |
| C2 | 1206 | 013 016 030 031 … | 5.16 (5:695) | Prouvée | 10 000,05 € donne 500,01 € |
| C3 | 1230 | 033 | 5.6 | Prouvée | 24,00 € sur 504,00 € |
| C4 | 1246 | 031 | 5.3 (5:101) | Prouvée | 100,07 € : le centime va à G1 |
| C5 | 1255 | 013 031 033 043 | 5.6 | Prouvée | 472,50 €, un seul appel |
| C6 | 1265 | 036 | 5.2 | Prouvée |  |
| C7 | 1268 | 043 | 6.4 | Prouvée | 15 et 16 jours |
| C8 | 1285 | 013 016 035 043 … | 6.13, 6.19, 5.18 | Prouvée |  |
| C9 | 1469 | 030 035 | 2.1, 5.9 | Lue |  |
| C10 | 1471 | 030 | 5.1, 5.16 | Prouvée |  |
| C11 | 1478 | 032 036 043 | 5.3 | Prouvée |  |
| C12 | 1496 | 014 036 | 5.2 | Prouvée |  |
| C13 | 1508 | 012 031 032 033 … | 6.17 (6:764) | Prouvée | 8,01 € et 8,00 € |
| C14 | 1565 | 027 | 5.3 (5:104), 5.26 à 5.29, 6.39 | Prouvée | Charge liée, pas liée, payée avant, exercice clos |
| C15 | 1599 | 027 041 046 | 4.11, 4.24 à 4.26, 4.32, 5.28 | Prouvée | Jugement qui ne cite rien : aucun test, § 3.5 |
| C16 | 1686 | 034 035 043 046 | 5.9 (5:444) | Prouvée | 600,00 € en espèces, 15 378,99 € en compte |
| C17 | 1707 | 035 | 5.9 | Lue | Un seul cas, vingt lots en cours d'exercice |
| C18 | 1709 | 036 | 5.2, 3.1 | Lue |  |
| C19 | 1710 | 012 016 031 032 … | 5.18, 5.20, 6.32 | Prouvée |  |
| C20 | 1848 | 014 016 035 043 | 5.1, 5.9 | Prouvée |  |
| S1 | 2019 | 001 002 004 007 … | 1.8, 1.10 | Prouvée |  |
| S2 | 2030 | 007 046 | 1.10 | Prouvée | Quatre heures |
| S3 | 2033 | 004 043 050 | 1.6, 1.23 | Prouvée |  |
| S4 | 2046 | 001 002 004 046 | 1.6, 1.13 | Prouvée |  |
| S5 | 2076 | 007 045 046 050 | 1.17, 1.21 | Lue |  |
| S6 | 2151 | 004 | 1.8 | Lue |  |

Bornes bien tenues, des deux côtés : convocation, seconde séance, unanimité reportée, cinquième des quotités, mandat
de trois ans, remise du dossier, dossier de vente, réserve de 550,00 € et 549,99 €, avoir de 96,00 € et 96,01 €,
note de 100,01 € et 100,02 €, votes gardés jusqu'au 12 août et effacés le 13.

### Les huit règles récrites

| Règle | Jugement | Preuve |
|---|---|---|
| T9 | Prouvée | Vrai litige, litige d'une autre ACP, identifiant au hasard : même réponse, pour quatre personnes (5:871) |
| T10 | Prouvée | Sans jour dit, confirmée le 20 mars : syndic jusqu'au 20 compris. Révocation : lecture jusqu'au 18 juin 2027, plus le 19 (90 jours après le 20 mars) |
| M3 | Prouvée | Mandat fini le 31 mars 2028 : lecture jusqu'au 29 juin compris, plus le 30 (6:1296) |
| M21 | Prouvée | Un seul point, PV signé, puis confirmation. Qui a convoqué garde la séance, un test par geste (6:77) |
| A5 | Prouvée | Titre, désignation, dossier à remettre : un test par raison, et le représentant parti (3:260) |
| G17 | Prouvée | Dates ci-dessous. Trois cas à préciser, § 3.4 |
| C14 | Prouvée | 190,48 €, 178,57 € et 35,71 € pour 1 000,00 € sans A2. Exercice clos : 160,00 € rendus, 30,48 €, 28,57 € et 5,71 € demandés, total zéro |
| C15 | Prouvée | Issue et effet jamais déduits l'un de l'autre (4:907). Un jugement qui ne cite rien : § 3.5 |

**Dates de G17, refaites**, assemblée du 12 mars 2027. Toutes justes, et les stories disent la même chose que la règle.

| Cas | Gardés jusqu'au | Effacés |
|---|---|---|
| Cinq mois, PV transmis le 2 avril | 12 août 2027 | 13 août |
| Cinq mois, assemblée du 30 septembre 2027 | 29 février 2028 | 1er mars |
| PV transmis le 8 octobre 2027 | la transmission | 8 octobre |
| Douze mois, PV jamais transmis | 12 mars 2028 | 13 mars |
| Jugement inscrit le 10 janvier 2028, un mois de plus | 10 février | 11 février |
| Recours inscrit le 10 février ; le 11, trop tard | sa fin, plus un mois | |
| Litige remplacé le 1er septembre 2027, ne vise plus l'assemblée | 1er octobre | 2 octobre |
| Jugement corrigé, même litige | le mois de la première inscription | |
| Jugement du 20 mars 2028 après une fin du 1er mars, sans PV | 20 avril | 21 avril |

## 3. Relecture ligne à ligne

### 3.1 Votes et majorités

Les 24 mutants du 27 décembre meurent, avec les valeurs passées depuis dans les stories. Aux Bornes, L1 a 199 quotités, L2 1, L3 241,
L4 220, L5 240, L6 49, et L7 à L11 10 chacun :

| Cas | Voix | Calcul | Attendu | Avec le défaut |
|---|---|---|---|---|
| Deux tiers, B1 | L1 et L5 pour, 439 ; L4 contre, 220 ; les autres présents s'abstiennent | 2/3 de 659 = 439,33 | Refusé | Adopté |
| Quorum atteint, B2 | L4, L5, L7, L8, L9, L10 | 6 têtes sur 11, 500 quotités | Séance ouverte | Manqué |
| Quorum manqué, B2 | L1, L2, L4, L6, L7, L8, L9 | 7 têtes sur 11, 499 quotités | Manqué | Ouverte, si seules les têtes comptent |
| Procurations, B3 | L6 porte L2 et L7 à L11 | 49 + 1 + 50 = 100 sur 1 000 | Aucun avertissement | Avertissement |
| Quatre cinquièmes, B4 | L3 à L10 pour, 790 ; L1 et L2 contre, 200 ; L11 s'abstient | 4/5 de 990 = 792 | Refusé | Adopté, si le seuil est à trois quarts |
| Absolue, m6 | L3 pour, 241 ; L5 contre, 240 ; les autres s'abstiennent | 241 sur 481 | Adopté | Refusé, si l'on exige plus d'une voix |
| Plafond, I4 | Au Parc, le promoteur, 800, porte un absent de 20 ; six autres présents, 120 | Plafond après la procuration | Vote pour 120 | 140 |
| Ascenseur, I4 | Aux Tilleuls, vote des seuls lots qui paient | Bruno a A1 et G1 | Bruno compte 160, sur 940 | 190, sur 1 000 |
| Prestataire, I4 | Un copropriétaire, pas syndic, vote sur le contrat de sa société | Exclu, nommé dans `exclus` | Ses voix ne comptent pas | Elles comptent |

### 3.2 Argent

Les 26 mutants du 27 décembre meurent, avec les valeurs passées depuis dans les stories.

**Reste d'une répartition, B7.** Une charge de 100,07 € aux Tilleuls :

| Lot | Part exacte | Part attendue |
|---|---|---|
| A1, A2, B1, B2 | 16,0112 | 16,01 € chacun |
| C1, C2 | 15,0105 | 15,01 € chacun |
| G1 | 3,0021 | 3,01 € |
| G2 | 3,0021 | 3,00 € |

Total : 100,07 €. G1 et G2 ont le plus grand reste, l'ordre des lots les départage. Avec le défaut, A1 aurait 16,02 €.
C4 dit maintenant ce partage, avec cet exemple.

**Demi-centime d'une vente, I1.** Facture de 100,07 € pour juin 2027. Part de A2 : 16,01 €. Jouissance le 16 juin :
quinze jours chacun, soit 8,005 €. Nadia porte 8,01 €, Ida a le reste, 8,00 €. Avec le défaut, 8,01 € chacune :
un centime de trop.

**Paiement de Nadia, I5.** Elle doit 25,00 € de départ, 480,00 € de roulement et 24,00 € de réserve. Elle paie 504,00 €. Le
départ est éteint, il reste 1,00 € de roulement et 24,00 € de réserve. Si le plus récent passe d'abord, il reste aussi
25,00 €, mais ce sont ceux du départ. Le total seul ne prouve rien.

**Calculs refaits.** Les tables de FR-032, FR-034 et FR-043, les treize cas de travaux, les deux ventes après clôture et
l'écriture corrective. Aucun écart.

### 3.3 Titres et mandats

Les 22 mutants du 27 décembre meurent. T5 et M4 ont leur valeur en 1.9 et 1.6.

### 3.4 Les 143 mutants neufs

*Repris le 28 décembre par le Veilleur mutants : les cinq notes ambiguës portent la valeur ci-dessous, et le catalogue compte 406 mutants.
Les douze de cette reprise, M-ADR-0068-1 et les 44 des frais d'un procès, ajoutés ensuite, ne sont pas relus. Les notes de M-R-C14-3 et
M-R-C14-4 ont changé depuis.*

| Résultat | Nombre |
|---|---|
| Meurt avec la valeur écrite | 138 |
| Survit à coup sûr | 0 |
| Ambigu : selon la façon d'écrire le test, le défaut passe | 5 |

Les dates et les montants des notes sont refaits. Aucune erreur. Les cinq ambigus :

| Mutant | Pourquoi il peut survivre | Valeur qui le tue |
|---|---|---|
| M-R-G17-19 (4.28) | La note ne dit pas le jour du jugement. Rendu et inscrit le même jour, les deux calculs se valent | Rendu le 20 décembre 2027, inscrit le 10 janvier 2028 : gardés jusqu'au 10 février. Avec le défaut, jusqu'au 20 janvier |
| M-R-G17-29 (4.33) | Si le litige remplacé est encore en cours, le second retient les votes lui-même | Litige déjà fini, recours en cours qui ne cite que lui, remplacé le 1er août 2027 par un litige qui vise l'assemblée : gardés le 13 août. Avec le défaut, effacés |
| M-R-G17-46 (4.31) | Aucune date. Transmis de nouveau avant le 12 août, le terme est le même | Sauvegarde du 1er août 2027, PV transmis le 5, restauration le 10, PV transmis de nouveau le 20 : effacés le 13. Avec le défaut, le 20 |
| M-R-A1-1 (0.5) | Dans deux ACP, les empreintes diffèrent même avec un sel par ACP. Et deux entrées de la chaîne diffèrent toujours | Deux actes identiques **dans la même ACP** : comparer l'empreinte du contenu, pas celle de l'entrée |
| M-R-C14-3 (5.29) | Le défaut est dans l'écriture corrective, la valeur ne la cite pas | 2027 clos, procès gagné : la partie adverse lit 160,00 €, l'exercice et l'issue, sans la charge ; le comptable externe, champ absent. Ce cas est en 6.39 (6:1383) |

Deux noms de test n'allaient pas : M-R-G9-4 et M-R-G9-5 attendaient « deux_tiers_sans_arrondi », qui dit autre chose. Ils attendent
maintenant les deux premiers noms du § 3.5.

### 3.5 Tests sans nom

Sans nom, un test ne peut pas porter de mutant. Douze cas sur treize existent déjà dans une story : il manque leur nom. Un seul est à
écrire. « Faux » dit ce que rend le défaut.

| Sujet | Existe ? | Nom proposé | Story, classe | Juste | Faux |
|---|---|---|---|---|---|
| Quatre cinquièmes | Oui, 4:309 | « quatre_cinquiemes_pas_trois_quarts » | 4.7 @edge | 790 contre 200, refusé : il en faut 792 | Adopté : trois quarts font 742,5 |
| Nature de décision | Oui, 4:24 | « nature_donne_sa_majorite » | 4.1 @edge | Travaux aux parties communes, 439 contre 220 : refusé | Adopté à la majorité absolue |
| Reste du budget au dernier appel | Oui, 5:276 | « quatre_trimestres_font_l_annee » | 5.6 @edge | 12 000,01 € : trois appels de 3 000,00 €, puis 3 000,01 € | 12 000,00 €, un centime perdu |
| Note de crédit sans pièce | Oui, 5:211 et 5:217 | « note_sans_piece_avertit » | 5.20 @security | -50,00 € sans pièce : 409, rien d'écrit ; puis validée « sans pièce » | Validée au premier envoi, ou refusée |
| Trop-perçu rendu deux fois | Oui, 5:725 | « ecart_d_avant_la_reprise_rendu_une_fois » | 5.17 @edge | A2 reçoit 144,00 € en 2027, puis 0,00 € en 2028 si l'écart est nul | 64,00 € de nouveau en 2028 |
| Un cinquième exactement | Oui, 4:84 | « un_cinquieme_exactement_suffit » | 4.3 @edge | 200 sur 1 000 : aucun avertissement ; 199 : avertissement | 200 avertit |
| Recours en mois | Oui, 4:498, mais la valeur est faible | « recours_en_mois_pas_en_jours » | 4.10 @edge | Assemblée du 12 mars 2027 : fin le 12 juillet | 120 jours : le 10 juillet |
| Échéance de l'assemblée ordinaire | Oui, 4:34 | « echeance_de_l_assemblee_ordinaire » | 4.1 @edge | Période du 1er au 15 mars 2027 : rien le 30 novembre, lue le 1er décembre, en retard le 16 mars | En retard le 15 mars, ou lue le 30 novembre |
| Charge liée après la clôture | Oui, 6:1370 et 6:1376 | « lien_tardif_ecrit_la_correction » | 6.39 @edge | Charge de 1 000,00 € de 2027 liée en 2028, procès gagné : 160,00 € rendus à A2 | Aucune écriture, A2 garde ses 160,00 € |
| Jugement sans litige ni décision | **Non** | « jugement_sans_objet_refuse » | 4.26 @negative | Jour, pièce et texte seuls : refusé (cas 4, `champ_invalide`), rien n'est annoncé | Inscrit, sans effet sur rien |
| Fin annulée puis refaite | Oui, 4:1102 | « fin_annulee_puis_refaite » | 4.34 @edge | Fin du 10 janvier 2028 annulée le 20, nouvelle le 1er février : gardés jusqu'au 1er mars | Jusqu'au 10 février |
| Nouveau jour de l'annonce « PV pas transmis » | Oui, 4:1178 | « annonce_dit_le_nouveau_jour » | 4.29 @edge | Fin du 1er mars 2028, jugement du 20 : l'annonce dit le 21 avril | Elle dit encore le 2 avril |
| Phrase d'un avertissement après le PV | Oui, 4:1209 | « phrase_absente_apres_le_pv » | 4.30 @security | PV transmis : « toutes mes données » ne rend plus la phrase | La phrase y est encore |

Pour le recours : du 31 octobre, 120 jours mènent aussi au 28 février. Les deux calculs ne se séparent qu'une année bissextile. Le cas
du 12 mars les sépare toujours.

### 3.6 Le reste, par échantillon

Des 206 mutants du 27 décembre, 134 ont eu leur note et leur nom de test lus, sans juger leur force. Leurs notes ont changé depuis : elles
n'ont pas été relues une à une.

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

Le contrat a 80 opérations. La story 0.2 (0:37-48) prouve maintenant : champ en trop, en moins ou d'un autre type ; code déclaré sans
test ; code rendu sans être déclaré ; 408, 413, 415, 429 et 503 joués sur la liste des routes ; route servie sans être au contrat ; client
régénéré sans changement. Il reste à dire :

1. **Chaque exemple** du contrat est valide pour son schéma, et le serveur rend le même `code` et la même `regle` (m7).
2. **401, 403 et 404** : un tableau tiré de la matrice des rôles, route par route et titre par titre. Une ACP inconnue et
   une ACP d'autrui donnent la même réponse.
3. **Clé rejouée** : même envoi, même réponse et un seul acte ; autre envoi, 409.

Reprennent : l'architecte pour le contrat, le Scrum master pour 0.2.

## 6. Avertir au lieu de refuser : appliqué

Le PO a décidé le 27 décembre que le produit avertit, garde la trace, puis exécute. Il ne refuse que dans cinq cas : sans titre, acte validé,
données personnelles, saisie impossible, protection des comptes et de l'argent. Les stories, le PRD et le catalogue suivent cette
décision. Chaque refus d'un @negative dit son cas. Dans les stories relues ce jour, un acte averti a la même forme de test :

1. Premier envoi : 409 `avertissement_a_lire`, et rien n'est écrit.
2. Second envoi, avec l'empreinte : l'acte et sa trace s'écrivent ensemble.
3. Un fait change entre les deux : l'avertissement revient.

Une borne reste une borne : au quatorzième jour l'avertissement se montre, au quinzième il ne se montre pas.

## 7. À reprendre

### À écrire par le Scrum master

1. **4.28**, Critère : « quand le jugement rendu le 20 décembre 2027 s'inscrit le 10 janvier 2028 ».
2. **4.33** @edge : « litige **déjà fini** contre une autre assemblée, avec un recours en cours qui ne cite que lui, remplacé le 1er août 2027
   par un litige qui vise celle-ci : ils restent ».
3. **4.31** @edge : « sauvegarde du 1er août 2027, PV transmis le 5, restauration le 10, PV transmis de nouveau le 20 : effacés le 13 ».
4. **4.26** @negative, seul test à écrire : « jugement qui ne cite ni litige, ni décision (cas 4, `champ_invalide`) ».
5. **4.10** @edge, à ajouter : « assemblée du 12 mars 2027, le délai finit le 12 juillet, pas le 10 ».
6. **0.5** @security : « deux actes identiques **dans la même ACP** : l'empreinte de leur contenu diffère ».
7. **Preuves** : inscrire les treize noms du § 3.5, chacun dans sa story.

### À corriger par le Veilleur mutants : fait le 28 décembre

1. Notes de M-R-G17-19, M-R-G17-29, M-R-G17-46, M-R-A1-1 et M-R-C14-3 : la valeur du § 3.4. M-R-C14-3 passe en 6.39.
2. `test_prevu` de M-R-G9-4 et de M-R-G9-5 : les deux premiers noms du § 3.5. M-R-G9-5 passe en 4.1.
3. Un mutant pour chacun des onze autres cas du § 3.5, avec sa colonne « Faux ». Douze sont neufs : l'échéance et la note sans pièce en
   ont deux, un par défaut. La fin annulée puis refaite avait déjà le sien, M-R-G17-33 : il attend maintenant ce test.

## 8. Pas lu, ou lu en partie

- Le 28 décembre : 131 stories n'ont pas été relues. Leurs lignes de la table § 2 gardent le jugement du 27 décembre.
- Les 231 preuves de sécurité : cherchées par nom, leur texte n'est pas jugé.
- La matrice des rôles, les tests d'intrusion, la fiche de conformité, la protection des données : cherchés par mot.
- PRD : tests lus le 27 décembre. Le 28, cherché par valeur seulement.
- Contrat : codes, exemples et schéma d'un jugement lus. Les autres schémas, non.
- Les tests `@security` ont été lus ; leur force revient à AppSec et au Pentester.
