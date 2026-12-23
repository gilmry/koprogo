---
livrable: Gantt en tours d'agent (pilotage — persona chef de projet)
projet: KoproGo
jalon: v0.1.0
genere_par: scripts/gantt-passes.py
signature_humaine:
  date: null
  nom: null
  role: null
  etat: NON SIGNÉ — périmètre refait le 2026-12-23, en attente du PO
---

# Gantt de la v0.1.0 — en tours d'agent

*Généré par `scripts/gantt-passes.py --ecrire` : ne pas éditer à la main.*

**246 paquets à planifier, 747 tours de travail, 371 tours de bout en bout** à 3 chantiers de front.

Un *tour* est une boucle supervisée : l'agent produit, l'humain relit. Ce n'est **pas un calendrier**, et aucune date n'en découle. Le contenu des lots est au [WBS](WBS_v0_1_0.md).

## Le diagramme

Une colonne vaut 6 tours. `█` : des paquets de cette ligne sont en cours.

```text
LOT 0  Reprendre le cadrage
  relecture   2  █·····························································
LOT 1  Le filet
  C7.4       24  ██·█████████··················································
  C7.3        1  ······██······················································
  C7.1        4  ·······███····················································
  C9.3        8  ████·······██·················································
LOT 2  Protéger la donnée d'autrui
  relecture   2  ············██················································
  C4.1       15  ············████████··········································
  C4.8        3  ···················███········································
  C4.9        8  ·············███·····███······································
  C12.1       7  ··············████············································
  C9.6        5  ···············████···········································
LOT 3  L'ACP au centre
  C1.7        8  ·······················██████·································
  C4.6        5  ··························████································
  C4.7        3  ·························██··██·······························
  C4.2        9  ·······················███·····█······························
LOT 4  L'assemblée et les comptes
  relecture   2  ·······························███····························
  C1.1       13  ·······························███████························
  C1.3        1  ······································█·······················
  C1.8        3  ······································██······················
  C2.4        2  ·································██···························
  C2.5       10  ··································██████······················
  C2.6        1  ·································██···························
LOT 5  Écrans, communauté, parcours filmés
  relecture   1  ··········································█···················
  C5.2        1  ·······································██·····················
  C5.1       15  ········································███████████···········
  C10.1       1  ···················································█··········
  C1.2        2  ········································██·█··················
  C1.4        4  ···········································███················
  C1.5        2  ··············································██··············
  C1.6        3  ···············································██··██·········
  C2.3        1  ·············································██···············
  C3.1        1  ··············································█···············
  C3.2        3  ········································█·····██··············
  C3.3        4  ·······································███·····██·············
  C4.4        3  ·········································█······██··█·········
  C4.5        2  ·········································██······█············
  C5.3       10  ·················································█···██████···
  C6.1        1  ·················································██···········
  C7.2        3  ·················································███··········
  C8.1        5  ·······································████·······█···········
  C8.2        4  ···········································███················
  C8.3        1  ···················································█··········
  C8.4        8  ···················································██████·····
  C9.1        6  ···················································█████······
  C9.2        3  ·········································██············██·····
  C9.4        2  ·························································██···
LOT 6  Dire vrai et trouver un pilote
  C12.2       6  ████··························································
  C13.1       9  ···████·······················································
  C13.2       3  ······███·····················································
LOT 7  Recevoir et taguer
  relecture   5  ··························································████
  C9.5        1  ·····························································█
```

## Lot par lot

| Lot | Paquets | Tours de travail | Durée en tours | Créneaux | Domaine le plus chargé |
|---|---:|---:|---:|---:|---|
| **0** Reprendre le cadrage | 2 | 5 | 5 | 2 | `pilotage`, 5 tours |
| **1** Le filet | 37 | 106 | 72 | 23 | `tests`, 34 tours |
| **2** Protéger la donnée d'autrui | 40 | 115 | 62 | 21 | `back/plateforme`, 60 tours |
| **3** L'ACP au centre | 25 | 89 | 52 | 14 | `back/plateforme`, 51 tours |
| **4** L'assemblée et les comptes | 32 | 102 | 48 | 14 | `back/copropriete`, 43 tours |
| **5** Écrans, communauté, parcours filmés | 86 | 268 | 114 | 30 | `front/composants`, 81 tours |
| **6** Dire vrai et trouver un pilote | 18 | 44 | 44 *(en parallèle)* | 18 | `site-public`, 28 tours |
| **7** Recevoir et taguer | 6 | 18 | 18 | 6 | `pilotage`, 15 tours |

**Ce qui fixe la durée.** Aux lots 2, 3, 4, 5, un seul domaine d'écriture occupe l'essentiel du temps : ajouter des agents n'y raccourcit rien, sauf à découper ce domaine.

## Ce qui tient une file

Les paquets qui en débloquent le plus dans leur graphe, barrières du lot 1 comprises.

| Paquet | Lot | Débloque |
|---|---|---:|
| EXP-14 | 1 | 37 |
| EXP-10 | 1 | 34 |
| #1053 | 1 | 33 |
| #432 | 1 | 33 |
| EXP-01 | 1 | 33 |
| EXP-02 | 1 | 33 |
| EXP-03 | 1 | 33 |
| RET-01 | 1 | 32 |
| #1068 | 3 | 14 |
| #1069 | 3 | 13 |

## Les barrières

1. **Entre les lots** : un lot s'ouvre quand le précédent a sa sortie. Le lot 6 fait exception, il avance à côté dès la fin du lot 0.
2. **Dans le lot 1** : EXP-01 et le bloc A, puis **RET-01**, puis B, C et D de front, puis E. RET-01 livre la commande unique : sans elle, aucun vert ne prouve rien.
3. **Dans le lot 3** : filet, mandat, accès, `acp_id`, puis RLS.
4. **Par domaine** : deux paquets du même domaine ne sont jamais de front.

## Les créneaux

### Lot 0 — Reprendre le cadrage

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 0.1 | REL-05 | pilotage | 3 |
| 0.2 | REL-06 | pilotage | 2 |

### Lot 1 — Le filet

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 1.1 | EXP-14, EXP-01 | dependances, ci | 4 |
| 1.2 | EXP-10 | dependances | 2 |
| 1.3 | #1053 | dependances | 3 |
| 1.4 | #432 | dependances | 3 |
| 1.5 | EXP-02 | dependances | 2 |
| 1.6 | EXP-03 | dependances | 2 |
| 1.7 | RET-01 | ci | 3 |
| 1.8 | TST-03, #1039, #1149 | tests, hooks, ci | 3 |
| 1.9 | TST-04, #1140, #940 | tests, hooks, ci | 4 |
| 1.10 | #1048, #1144, #1142 | tests, hooks, ci | 3 |
| 1.11 | TST-06, #1093, TST-07 | tests, hooks, ci | 4 |
| 1.12 | #1088, #1141, TST-14 | tests, hooks, ci | 3 |
| 1.13 | SEC-04, #938, #999 | tests, hooks, ci | 4 |
| 1.14 | TST-12, #983 | tests, ci | 3 |
| 1.15 | TST-15 | tests | 3 |
| 1.16 | #880 | tests | 3 |
| 1.17 | #966 | tests | 3 |
| 1.18 | #942 | tests | 2 |
| 1.19 | RET-02 | plancher | 4 |
| 1.20 | RET-03 | plancher | 4 |
| 1.21 | RET-04 | plancher | 4 |
| 1.22 | EXP-11 | plancher | 3 |
| 1.23 | EXP-13 | plancher | 3 |

### Lot 2 — Protéger la donnée d'autrui

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 2.1 | REL-15, SEC-05, UX-04 | decision, back/plateforme, front/composants | 4 |
| 2.2 | REL-16, #864, UX-02 | decision, back/plateforme, front/composants | 4 |
| 2.3 | SEC-10, UX-01, CNF-03 | back/plateforme, front/composants, conformite | 4 |
| 2.4 | #1042, UX-03, CNF-04 | back/plateforme, front/composants, conformite | 3 |
| 2.5 | #976, UX-14, CNF-05 | back/plateforme, front/composants, conformite | 3 |
| 2.6 | SEC-06, CNF-06, EXP-06 | back/plateforme, conformite, iac | 4 |
| 2.7 | SEC-08, CNF-07, EXP-04 | back/plateforme, conformite, iac | 3 |
| 2.8 | SEC-11, CNF-01, EXP-05 | back/plateforme, conformite, iac | 3 |
| 2.9 | SEC-12, CNF-02, EXP-07 | back/plateforme, conformite, iac | 3 |
| 2.10 | #962, EXP-12 | back/plateforme, iac | 3 |
| 2.11 | #972 | back/plateforme | 2 |
| 2.12 | SEC-03 | back/plateforme | 2 |
| 2.13 | SEC-07 | back/plateforme | 2 |
| 2.14 | SEC-09 | back/plateforme | 2 |
| 2.15 | CNF-12 | back/plateforme | 3 |
| 2.16 | SEC-13 | back/plateforme | 3 |
| 2.17 | #1063 | back/plateforme | 2 |
| 2.18 | SEC-01 | back/plateforme | 3 |
| 2.19 | SEC-02 | back/plateforme | 3 |
| 2.20 | SEC-14 | back/plateforme | 3 |
| 2.21 | SEC-15 | back/plateforme | 3 |

### Lot 3 — L'ACP au centre

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 3.1 | #1068, #694, #798 | back/copropriete, back/plateforme, front/composants | 4 |
| 3.2 | #1069, #1001, #841 | back/copropriete, back/plateforme, front/composants | 4 |
| 3.3 | #1070, #1027, #868 | back/copropriete, back/plateforme, front/composants | 4 |
| 3.4 | #1072, #1021 | back/copropriete, back/plateforme | 4 |
| 3.5 | #1082, #1073 | back/plateforme, back/copropriete | 4 |
| 3.6 | #1075, CNF-15 | back/plateforme, back/copropriete | 4 |
| 3.7 | #1076, #1071 | back/plateforme, back/copropriete | 4 |
| 3.8 | #1077, #1074 | back/plateforme, back/copropriete | 4 |
| 3.9 | #1078 | back/plateforme | 4 |
| 3.10 | #1079 | back/plateforme | 4 |
| 3.11 | #1081 | back/plateforme | 3 |
| 3.12 | #1080 | back/plateforme | 4 |
| 3.13 | #969 | back/plateforme | 3 |
| 3.14 | #1024 | back/plateforme | 2 |

### Lot 4 — L'assemblée et les comptes

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 4.1 | #576, REL-17, UX-10 | back/copropriete, decision, front/composants | 4 |
| 4.2 | REL-18, #1004, UX-08 | decision, back/copropriete, front/composants | 4 |
| 4.3 | #577, UX-07, #1007 | back/copropriete, front/composants, back/comptabilite | 4 |
| 4.4 | #1005, #1011, UX-05 | back/copropriete, back/comptabilite, front/composants | 4 |
| 4.5 | #1006, #1008 | back/copropriete, back/comptabilite | 4 |
| 4.6 | #1084, #1009 | back/copropriete, back/comptabilite | 4 |
| 4.7 | #581, #1010 | back/copropriete, back/comptabilite | 4 |
| 4.8 | TST-09, #1003 | back/copropriete, back/comptabilite | 3 |
| 4.9 | TST-10, #1012 | back/copropriete, back/comptabilite | 3 |
| 4.10 | #1015, #1016 | back/copropriete, back/comptabilite | 3 |
| 4.11 | #846, #1018 | back/copropriete, back/comptabilite | 3 |
| 4.12 | #1054, TST-02 | back/copropriete, back/comptabilite | 3 |
| 4.13 | #1086, TST-08 | back/copropriete, back/comptabilite | 3 |
| 4.14 | #1085, #1013 | back/copropriete, back/comptabilite | 2 |

### Lot 5 — Écrans, communauté, parcours filmés

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 5.1 | #802, #805, #585 | front/composants, docs-vivante, back/communaute | 4 |
| 5.2 | #797, #579, #587 | front/composants, back/copropriete, back/communaute | 4 |
| 5.3 | #835, #586, #806 | back/plateforme, back/communaute, docs-vivante | 4 |
| 5.4 | #762, #808, #354 | back/plateforme, docs-vivante, iac | 4 |
| 5.5 | #809, REL-19, #834 | docs-vivante, decision, front/composants | 4 |
| 5.6 | #810, #1022, #578 | docs-vivante, front/composants, back/copropriete | 4 |
| 5.7 | #811, #968, #583 | docs-vivante, front/composants, back/copropriete | 4 |
| 5.8 | #812, #975, #582 | docs-vivante, front/composants, back/copropriete | 3 |
| 5.9 | #817, #1014, #980 | docs-vivante, front/composants, back/copropriete | 3 |
| 5.10 | #1020, #1019, #635 | front/composants, back/copropriete, back/comptabilite | 4 |
| 5.11 | #1023, #855, #779 | front/composants, back/copropriete, back/communaute | 4 |
| 5.12 | #1025, TST-05, #588 | front/composants, back/copropriete, back/communaute | 3 |
| 5.13 | #1026, #977, #589 | front/composants, back/copropriete, back/communaute | 3 |
| 5.14 | #971, #1017, #591 | front/composants, back/copropriete, back/communaute | 4 |
| 5.15 | UX-09, #590, #1002 | front/composants, back/communaute, back/plateforme | 4 |
| 5.16 | UX-11, #555, #556 | front/composants, back/plateforme, meta | 4 |
| 5.17 | UX-13, #592, #427 | front/composants, front/mobile-a11y, harnais | 4 |
| 5.18 | UX-15, #875, #974 | front/composants, harnais, docs-vivante | 3 |
| 5.19 | #856, #913, #813 | front/composants, harnais, docs-vivante | 4 |
| 5.20 | UX-12, #1049, #1143 | front/composants, docs-vivante, iac | 4 |
| 5.21 | UX-06, #1083, #515 | front/composants, docs-vivante, iac | 4 |
| 5.22 | #818, #1087, #453 | front/composants, docs-vivante, iac | 4 |
| 5.23 | #820, #854, #731 | front/composants, docs-vivante, iac | 4 |
| 5.24 | #823, #1030, #973 | front/composants, docs-vivante, iac | 4 |
| 5.25 | #824, #595, EXP-08 | front/composants, docs-vivante, iac | 4 |
| 5.26 | #825, #963, #355 | front/composants, docs-vivante, iac | 4 |
| 5.27 | #826, #970, #967 | front/composants, docs-vivante, iac | 4 |
| 5.28 | #821, #425 | front/composants, meta | 4 |
| 5.29 | #822, #429 | front/composants, meta | 4 |
| 5.30 | #827 | front/composants | 3 |

### Lot 6 — Dire vrai et trouver un pilote

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 6.1 | CNF-08 | conformite | 3 |
| 6.2 | CNF-09 | conformite | 3 |
| 6.3 | CNF-10 | conformite | 3 |
| 6.4 | CNF-11 | conformite | 3 |
| 6.5 | CNF-13 | conformite | 2 |
| 6.6 | MAR-11 | conformite | 2 |
| 6.7 | MAR-04 | site-public | 3 |
| 6.8 | MAR-05 | site-public | 3 |
| 6.9 | MAR-01 | site-public | 2 |
| 6.10 | MAR-02 | site-public | 2 |
| 6.11 | MAR-03 | site-public | 2 |
| 6.12 | MAR-07 | site-public | 2 |
| 6.13 | MAR-12 | site-public | 2 |
| 6.14 | MAR-13 | site-public | 2 |
| 6.15 | MAR-14 | site-public | 2 |
| 6.16 | MAR-06 | site-public | 3 |
| 6.17 | MAR-10 | site-public | 3 |
| 6.18 | MAR-09 | site-public | 2 |

### Lot 7 — Recevoir et taguer

| Créneau | Paquets | Domaines | Tours |
|---|---|---|---:|
| 7.1 | REC-01 | pilotage | 4 |
| 7.2 | REC-02 | pilotage | 4 |
| 7.3 | REC-04 | pilotage | 3 |
| 7.4 | REC-03 | pilotage | 2 |
| 7.5 | REC-05 | pilotage | 2 |
| 7.6 | #1000 | iac | 3 |

## Ce que coûte un passage d'agent

Médianes sur 75 passages réels du fan-out (`docs/telemetrie/passes.jsonl`, septembre 2026) :

| Taille | Passages | Coût | Durée |
|---|---:|---:|---:|
| S | 5 | 0.63 $ | 3 min |
| M | 30 | 1.59 $ | 7 min |
| L | 40 | 1.97 $ | 7 min |

À **un seul passage par paquet**, le plan coûterait environ **357 $** de modèle. C'est un plancher : ni reprise, ni gardien, ni pentester n'y sont, et les modèles et leurs prix ont pu changer. Les passages ratés sont comptés.

## Où l'exécuter

La machine actuelle a 2 cœurs et 3,7 Go de mémoire (relevé du 2026-12-23) : pas assez pour compiler et tester 3 chantiers de front. Le plan suppose donc **GitHub Actions réactivé** (EXP-01) ou des agents distants.

Le fan-out (`fanout-stories.yml`) lit ce plan, mais **seulement les issues**. 98 paquets n'ont pas d'issue et se mènent en session. Il ne vérifie pas non plus qu'ils sont faits avant de lancer la suite : lancer un créneau à la fois, dans l'ordre.

## Ce qui n'est pas planifié

- **à fermer ?** (29) : le PO ferme sur preuve, sinon elles reviennent au plan. #943, #953, #954, #955, #957, #958, #959, #960, #961, #1064, #1065, #1066, #1067, #1108, #1113, #1118, #1120, #1122, #1124, #1126, #1129, #1131, #1134, #1135, #1136, #1145, #1146, #1151, #1155.
- **chapeau** (9) : comptées dans leurs filles. #1046, #1055, #1056, #1057, #1058, #1059, #1060, #1061, #1062.
- **longue portée** (16) : après le tag (A1). #48, #94, #98, #109, #111, #266, #267, #268, #295, #296, #297, #298, #299, #344, #353, #428.

## Cadre de travail

À 3 de front, **une seule équipe suffit** : Scrum, pas Nexus. La largeur est à confirmer par le PO : son amendement du 2026-09-12 ne la plafonnait plus, les règles d'agents de fin octobre la ramènent à trois ou quatre.

---

*Dérivé du Manifeste Maury (CC BY-SA 4.0). Persona `chef-de-projet` de Foyer.*
