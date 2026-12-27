# KoproGo, modèle de la comptabilité complète

- **Statut** : proposé, à valider par le PO, puis à relire par un comptable
- **Date** : 2026-12-24
- **Portée** : la 0.2.0, pour les ACP de vingt lots et plus. Rien ici n'entre dans la 0.1.0.
- **Sources légales** : [normes.md](normes.md), § 4. **Noyau** : [modele-de-domaine.md](modele-de-domaine.md)

Chaque règle porte un numéro `CN-` et son origine : **(Loi, article)**, **(PO)** ou **(Proposé)**.
« AR » désigne l'arrêté royal du 12 juillet 2012. **(CNC)** désigne l'avis 2012/14 de la Commission
des normes comptables : un avis, pas une loi. Une règle sans `CN-` (C9, C19) vient du noyau.

## 1. L'idée

La petite comptabilité répond à « qui doit combien ? ». La comptabilité complète répond aussi à
« d'où vient chaque euro, et où est-il ? ». Chaque opération s'écrit deux fois, au débit et au crédit,
dans des comptes dont l'arrêté royal fixe le numéro. Le syndic continue de valider des factures : le
module traduit.

## 2. Vocabulaire

| Terme | Sens |
|---|---|
| **Compte** | Une case numérotée du plan : 440 Fournisseurs, 551 Fonds de roulement |
| **Classe** | Le premier chiffre. Pour une ACP : 1 dettes à plus d'un an, 2 biens durables, 4 créances et dettes, 5 argent, 6 charges, 7 produits |
| **Écriture** | Une opération : une date, une pièce, des lignes dont débits et crédits sont égaux |
| **Journal** | Les écritures par ordre de dates. Unique, ou divisé en journaux spécialisés |
| **Grand livre** | Les mêmes lignes, rangées par compte |
| **Balance** | Le total de chaque compte. Débits et crédits y sont égaux |
| **Exercice** | Douze mois (C20) |
| **Clôture** | Le report des fonds, puis le gel de l'exercice |
| **Bilan** | Ce que l'ACP a, et ce qu'elle doit, à une date |
| **Compte de résultats** | Les charges et les produits de l'exercice |
| **Compte de tiers** | Le détail d'un compte par lot ou par fournisseur |

On écrit « 440 à 551 » : débit 440, crédit 551.

Le plan n'a ni classe 3, ni capital, ni bénéfice. Ce qui reste appartient aux copropriétaires et se
présente comme une dette envers eux. (CNC)

## 3. Concepts et cycle de vie

| Concept | Porte |
|---|---|
| Plan | Les comptes utiles à l'ACP, leur version, leur origine (arrêté ou ajout) |
| Écriture | Numéro, journal, date comptable, pièce, fait d'origine, auteur, titre |
| Ligne | Compte, débit ou crédit, centimes, lot ou fournisseur |
| Exercice | Début, fin, régime, état |
| Correspondance | Pour une ligne de budget ou une charge : le compte 6 à utiliser |

Une **écriture** : `brouillon` → `passée`. Une écriture passée ne change plus : on la contre-passe.

Un **exercice** : `ouvert` → `à approuver` → `clos`. Le suivant s'ouvre avec les reports.

## 4. Règles

### Qui est concerné

- **CN-1.** Vingt lots ou plus, sans compter caves, garages et parkings : le plan normalisé est
  obligatoire. (Loi, AR art. 1er ; 3.89 § 5, 15°)
- **CN-2.** Une ACP plus petite peut le choisir. La loi l'autorise à tenir une comptabilité
  simplifiée, elle ne l'y oblige pas. (Proposé, sur 3.89 § 5, 15°)

### Partie double et journaux

- **CN-3.** Débits et crédits d'une écriture sont égaux, au centime. Sinon elle est refusée. (Loi,
  AR art. 3, « règles usuelles de la partie double »)
- **CN-4.** Les comptes couvrent toutes les opérations, avoirs, créances, dettes et engagements de
  l'ACP. (Loi, AR art. 2)
- **CN-5.** Les opérations s'inscrivent sans retard et par ordre de dates, dans un journal unique
  ou divisé en journaux spécialisés. (Loi, AR art. 3) Quatre journaux : achats, appels, banque et
  caisse, opérations diverses. (Proposé)
- **CN-6.** Chaque écriture s'appuie sur une pièce datée et en porte la référence. (Loi, AR art. 4)
  Un appel cite sa décision, un encaissement son relevé bancaire. (Proposé)
- **CN-7.** Une écriture passée ne s'efface pas. Sa correction la laisse lisible. (Loi, AR art. 5
  et 6 ; même idée que A1 et A2)
- **CN-8.** Les écritures passées portent un numéro continu par journal. (Proposé, pour prouver « ni
  blancs ni lacunes » ; Loi, AR art. 6)
- **CN-9.** Chaque journal et chaque livre porte sa fonction, sa place dans la série et le nom de
  l'ACP. (Loi, AR art. 5)
- **CN-10.** Livres : sept ans, dès le 1er janvier qui suit leur clôture. (Loi, AR art. 6) Pièces :
  sept ans, ou trois si elles ne prouvent rien à l'égard de tiers. (Loi, AR art. 4) Dans le doute,
  sept. (Proposé)

### Le plan

- **CN-11.** Les numéros et les intitulés sont ceux de l'annexe. Un compte inutile ne figure pas.
  (Loi, AR annexe et art. 8)
- **CN-12.** L'ACP peut diviser un compte de l'annexe. Le produit marque cet ajout comme tel.
  (Proposé, à confirmer par un comptable)
- **CN-13.** Le plan est une donnée datée. Un exercice garde le plan de son jour. (Proposé)
- **CN-14.** Le syndic ne voit pas les numéros en validant. Il choisit une nature de dépense, qui
  mène à un compte. Le comptable peut le corriger avant validation. (Proposé)

| Sujet | Comptes de l'annexe utilisés ici |
|---|---|
| Appels aux copropriétaires | 4100 réserve, 4101 roulement |
| Appels comme produits | 700 réserve, 701 roulement |
| Banque et caisse | 550 réserve, 551 roulement, 552 autres, 57 caisses, 58 virements internes |
| Fournisseurs | 440, et 444 pour une facture à recevoir |
| Fonds reportés | 693 à la clôture, 489 au bilan |
| Autres | 416 créances diverses, 417 créances douteuses, 490 à 493 régularisation, 499 attente |
| Biens durables | 23, 24, et la dotation en 6302 |
| Charges de cet exemple | 61011 ascenseur, 61050 nettoyage, 61201 eau, 61210 électricité, 61300 syndic, 6140 incendie, 6111 rénovation, 650 frais bancaires |
| Produits financiers, exceptionnels | 75, 76 |

### Fonds, créances et dettes

- **CN-15.** Un appel est un produit et une créance : 4101 à 701 pour le roulement, 4100 à 700 pour
  la réserve. (CNC)
- **CN-16.** Le paiement d'un lot diminue sa créance, dans le fonds appelé. (CNC) Un paiement
  partiel sans précision se répartit selon une règle fixe et affichée. (Proposé, voir les
  [décisions](#9-décisions-à-prendre-par-le-po))
- **CN-17.** Chaque ligne en 4100 ou 4101 cite un lot, chaque ligne en 440 un fournisseur. (Proposé ;
  la CNC conseille de subdiviser les créances et les dettes)
- **CN-18.** Une facture est une dette dès sa validation, pas au paiement. (Décidé par délégation du PO
  pour le noyau, C19 ; sur AR art. 2)
- **CN-19.** Le bilan ne compense pas une créance et une dette. Un lot en avance figure au passif,
  un lot en retard à l'actif. (CNC pour l'interdit)
- **CN-20.** Deux comptes bancaires, un par fonds. Une dépense de réserve ne sort pas du compte
  roulement. (Loi, 3.86 § 3 ; C1)
- **CN-21.** Un intérêt va au fonds dont le compte l'a produit. (Proposé, suite de la CNC)
- **CN-22.** Un bien durable de valeur significative va en classe 2 et s'amortit. Sinon, c'est une
  charge. (CNC ; Loi, AR art. 10) La réserve reportée comprend alors la valeur nette du bien
  qu'elle a payé. (CNC)

### Clôture et inventaire

- **CN-23.** Une fois par an au moins, un inventaire complet : avoirs, droits, dettes, engagements.
  Il suit l'ordre du plan. (Loi, AR art. 7)
- **CN-24.** À la clôture, l'écart entre appels de roulement et charges validées, payées ou non,
  revient à chaque lot, ou lui est réclamé (C19). L'écriture va de 701 à 4101. Une avance pour des
  travaux non terminés ne se rend pas : elle reste dans le roulement reporté. (Proposé, à confirmer
  par un comptable)
- **CN-25.** Puis 693 reporte les deux fonds en 489. Le compte de résultats tombe à zéro. (CNC)
- **CN-26.** L'ouverture suivante rend 489 à 700 et 701, chaque fonds pour son montant. (CNC ; note
  de l'annexe sur 489)
- **CN-27.** Un exercice clos n'accepte aucune écriture. Une facture tardive va sur l'exercice
  ouvert. (Proposé, comme FR-035)

**Un écart à trancher.** Dans l'exemple de la CNC, l'excédent de roulement reste à l'ACP et se reporte.
C19 le rend à chacun. Les deux s'équilibrent, mais les copropriétaires ne lisent pas le même solde.

### Vente d'un lot

- **CN-28.** La part du vendeur dans le roulement lui est due, et l'acheteur la doit. (Loi, 3.94
  § 5 ; C8) 701 à 4101 pour le vendeur, 4101 à 701 pour l'acheteur, du même montant. (Proposé)
  La base est le roulement permanent, sans écart d'un exercice non clos ni avance de travaux (C8).
  La réserve ne bouge pas. (Loi, 3.94 § 5)

### Associations partielles

- **CN-29.** Elles demandent vingt lots, tous lots comptés, et une clause de l'acte de base. (Loi,
  3.84 ; B11)
- **CN-30.** Les articles 3.84 et suivants s'y appliquent : elles ont donc leurs organes, leurs
  fonds et leurs comptes, une fois la personnalité acquise. L'association principale doit l'avoir
  d'abord. (Loi, 3.84 et 3.86 § 2 ; déduction à confirmer par un juriste)
- **CN-31.** Dans KoproGo, une association partielle est une ACP comme une autre, avec un lien vers la
  principale. Aucun compte ne mélange les deux. (Proposé ; l'ACP reste la seule frontière)
- **CN-32.** Le seuil de vingt lots pour les comptes se calcule sur les lots de chaque association.
  (Proposé, à confirmer par un juriste)

### Passer du régime simplifié au régime complet

- **CN-33.** Le passage se fait au premier jour d'un exercice, l'exercice d'avant étant clos.
  (Proposé, C17) L'exercice où l'on atteint vingt lots finit en simplifié. (PRD, FR-035, à confirmer :
  l'arrêté ne prévoit aucun délai)
- **CN-34.** L'écriture d'ouverture reprend l'état simplifié clos, ligne à ligne. Son total est
  contrôlé par C19. Une différence d'un centime refuse le passage. (Proposé)
- **CN-35.** Le passé simplifié n'est pas réécrit. Il reste lisible à côté. (Proposé, A1)
- **CN-36.** Le passage ne change le solde d'aucun lot. (Proposé)
- **CN-37.** Revenir au simplifié demande d'être repassé sous vingt lots, au début d'un exercice.
  (Proposé)

| État simplifié | Écriture d'ouverture |
|---|---|
| Compte de réserve, compte de roulement, caisse | 550, 551, 57 au débit |
| Lot qui doit | 4100 ou 4101 au débit, selon le fonds |
| Lot en avance | 4100 ou 4101 au crédit |
| Autre créance | 416 au débit |
| Fournisseur à payer | 440 au crédit |
| Fonds de réserve, fonds de roulement | 489 au crédit, puis 700 et 701 |

### Qui peut faire quoi

| Geste | Titre |
|---|---|
| Préparer une écriture, proposer un compte | Comptable délégué ou externe, syndic |
| Valider la charge, qui passe l'écriture | Syndic, ou délégué avec l'accord de l'assemblée (T4 bis) |
| Écriture d'opérations diverses | Syndic, ou comptable externe si sa décision le dit (T4) |
| Dresser l'inventaire, préparer la clôture | Syndic ou comptable |
| Approuver les comptes | Assemblée, majorité absolue |
| Contrôler | Commissaire et conseil : ils lisent tout et n'écrivent que leur rapport |
| Lire bilan et résultats | Tout copropriétaire. Le détail par lot : le sien seulement |

## 5. Un exemple qui s'équilibre

Tout est fictif. L'ACP « Les Érables » a 20 appartements de 45 quotités et 10 garages de 10, soit
1 000. Elle a atteint vingt lots en 2027. Elle passe au régime complet le 1er janvier 2028.

**Situation simplifiée au 31 décembre 2027**

| L'ACP a | € | L'ACP doit ou garde | € |
|---|---:|---|---:|
| Compte de réserve | 18 000,00 | Fonds de réserve | 18 000,00 |
| Compte de roulement | 6 240,50 | Fonds de roulement | 5 900,00 |
| Caisse | 120,00 | Fournisseur à payer | 1 285,25 |
| Dû par A3 (540,00) et A7 (360,00) | 900,00 | Avance de A5 | 75,25 |
| **Total** | **25 260,50** | **Total** | **25 260,50** |

**L'année 2028**

| Opération | Débit | Crédit | € |
|---|---|---|---:|
| Ouverture : la réserve, puis le roulement | 489 | 700 | 18 000,00 |
| | 489 | 701 | 5 900,00 |
| Quatre appels de roulement | 4101 | 701 | 36 000,00 |
| Quatre appels de réserve | 4100 | 700 | 3 600,00 |
| Nettoyage | 61050 | 440 | 9 680,00 |
| Électricité | 61210 | 440 | 4 215,37 |
| Eau | 61201 | 440 | 3 118,46 |
| Ascenseur | 61011 | 440 | 2 904,00 |
| Assurance incendie | 6140 | 440 | 5 230,19 |
| Syndic | 61300 | 440 | 6 000,00 |
| Frais bancaires | 650 | 551 | 84,00 |
| Peinture, sur la réserve | 6111 | 440 | 7 950,00 |
| Paiement de la peinture | 440 | 550 | 7 950,00 |
| Autres factures payées | 440 | 551 | 32 020,47 |
| Reçu des copropriétaires, part roulement | 551 | 4101 | 36 419,75 |
| Reçu des copropriétaires, part réserve | 551 | 4100 | 3 559,50 |
| Part réserve virée sur son compte | 550 | 551 (par 58) | 3 559,50 |
| Intérêts du compte de réserve | 550 | 75 | 210,40 |
| Eau de décembre, facture non reçue | 61201 | 444 | 260,00 |
| Excédent de roulement rendu aux lots | 701 | 4101 | 4 507,98 |
| Report de la réserve | 693 | 489 | 13 860,40 |
| Report du roulement | 693 | 489 | 5 900,00 |

A3 n'a pas payé le quatrième trimestre : 405,00 € de roulement et 40,50 € de réserve. Une facture
d'électricité de 412,80 € reste à payer.

**L'excédent.** Appels de roulement 36 000,00, moins charges 31 492,02 : 4 507,98 €. A1 a été appelé
de 1 620,00 €, sa part des charges est de 1 417,14 € : on lui rend 202,86 €. A20 reçoit 202,87 €, car
les centimes d'arrondi des charges vont d'abord aux premiers lots de l'acte. La somme des trente
lots fait 4 507,98 €.

**Compte de résultats 2028**

| Charges | € | Produits | € |
|---|---:|---|---:|
| Charges du roulement (610, 612, 613, 614, 650) | 31 492,02 | 700, report et appels de réserve | 21 600,00 |
| 6111 Rénovation | 7 950,00 | 701, report et appels, moins l'excédent rendu | 37 392,02 |
| 693 Valeurs à reporter | 19 760,40 | 75 Produits financiers | 210,40 |
| **Total** | **59 202,42** | **Total** | **59 202,42** |

**Bilan au 31 décembre 2028**

| Actif | € | Passif | € |
|---|---:|---|---:|
| 550 Fonds de réserve | 13 819,90 | 489 Réserve reportée | 13 860,40 |
| 551 Fonds de roulement | 10 555,78 | 489 Roulement reporté | 5 900,00 |
| 57 Caisses | 120,00 | 440 Fournisseurs | 412,80 |
| 4100 dû par A3 | 40,50 | 444 Factures à recevoir | 260,00 |
| 4101 dû par A3 (405,00 moins 202,86) | 202,14 | 4101 dû à 29 lots | 4 305,12 |
| **Total** | **24 738,32** | **Total** | **24 738,32** |

**Trois contrôles**

- C19 : trésorerie 24 495,68 + dû à l'ACP 242,64 = 24 738,32. Fonds 19 760,40 + dettes 4 977,92 =
  24 738,32.
- Réserve : 18 000,00 + 3 600,00 + 210,40 − 7 950,00 = 13 860,40. Le compte 550 a 40,50 de moins :
  c'est l'impayé de A3.
- Roulement : 5 900,00 au début comme à la fin, puisque l'excédent est rendu. Si A1 vend en 2029, sa
  part est de 5 900,00 × 45 / 1 000 = 265,50 €.

L'exemple chiffré publié par la CNC contient des totaux qui ne concordent pas. Celui-ci ne le recopie
pas : il est recalculé, lot par lot, en centimes entiers.

## 6. Scénarios

```gherkin
Fonctionnalité: Tenir les comptes d'une ACP de vingt lots et plus

  Contexte:
    Étant donné l'ACP « Les Érables », 20 appartements et 10 garages, en régime complet pour 2028

  # Nominal
  Scénario: Une charge validée devient une écriture
    Quand le syndic valide la facture d'eau de 3 118,46 €, avec sa pièce
    Alors l'écriture porte 61201 au débit et 440 au crédit, pour 3 118,46 €
    Et elle cite la pièce et le numéro suivant du journal des achats

  # Nominal
  Scénario: Le bilan s'équilibre à la clôture
    Étant donné les opérations de 2028 de l'exemple
    Quand l'assemblée a approuvé les comptes et que le syndic clôt l'exercice
    Alors l'actif et le passif font chacun 24 738,32 €
    Et la réserve reportée est de 13 860,40 €

  # Refus
  Scénario: Une écriture déséquilibrée
    Quand le comptable prépare 100,00 € au débit et 99,99 € au crédit
    Alors elle est refusée et l'écart de 0,01 € est montré

  # Refus
  Scénario: Changer de régime en cours d'année
    Étant donné une ACP qui atteint vingt lots le 15 juin 2027
    Quand on demande le régime complet au 1er juillet 2027
    Alors c'est refusé
    Et le passage est annoncé pour le début de l'exercice suivant

  # Bord
  Scénario: Le passage ne change le solde de personne
    Étant donné l'état simplifié clos au 31 décembre 2027
    Quand l'exercice 2028 s'ouvre en régime complet
    Alors A3 doit toujours 540,00 € et A5 a toujours une avance de 75,25 €
    Et l'état de 2027 se lit comme avant

  # Bord
  Scénario: Les garages ne comptent pas
    Étant donné une ACP de 19 appartements et 10 garages
    Alors le régime complet n'est pas obligatoire

  # Sécurité
  Scénario: Le détail d'un autre lot reste caché
    Quand le copropriétaire de A1 lit le bilan
    Alors il lit 202,14 € dus sur le compte 4101, sans savoir par quel lot

  # Sécurité
  Scénario: Un exercice clos ne s'écrit plus
    Quand quiconque passe une écriture datée du 30 décembre 2028 après la clôture
    Alors elle est refusée, quel que soit son titre
```

## 7. Le lien avec l'économie circulaire

Le détail des cas est dans [economie-circulaire.md](economie-circulaire.md#6-le-lien-avec-les-comptes).

- **CN-38.** Un échange entre voisins ne produit aucune écriture : l'ACP n'y est pas partie. (Proposé,
  sur AR art. 2)
- **CN-39.** Un achat voté par l'ACP suit le chemin d'une charge, ou de la classe 2 selon CN-22. Le
  bien doit être nécessaire à l'objet de l'ACP. (Loi, 3.86 § 3)
- **CN-40.** Un loyer encaissé par l'ACP entre dans ses comptes. (Loi, AR art. 2) L'annexe n'a **aucun
  compte de loyer** : la classe 7 connaît les acomptes (70), les produits financiers (75) et les
  produits exceptionnels (76). Le compte à utiliser est une question au comptable.

## 8. Ce que ce modèle exige du noyau 0.1.0

Les champs cités sont ceux du contrat, relu le 2026-12-24.

| Besoin | Règle ou champ | État |
|---|---|---|
| Centimes entiers, répartition exacte | C4, ADR 0070 | **Couvert** |
| Registre en ajout seul, contre-passation | A1, A2, ADR 0070 | **Couvert** |
| Régime fixé par exercice | C17, `EtatComptes.regime` | **Couvert** |
| Réserve distincte dans l'appel | `Appel.dont_reserve_centimes` | **Couvert** |
| Pièce et fondement de chaque charge | `Charge.piece`, `Charge.fondement` | **Couvert** |
| Date de dette et date de paiement séparées | `Charge.date`, `PaiementDemande.execute_le` | **Couvert** |
| Nombre de lots calculé | B11, `Acp.lots_comptes` | **Couvert** |
| **1.** Argent reçu d'un autre que d'un copropriétaire : intérêt, indemnité d'assurance, loyer | `EncaissementDemande.lot` est exigé, sauf virement interne | **Manque**, et gêne déjà la 0.1.0 |
| **2.** Solde d'un lot par fonds | `SoldeLot.centimes`, un seul montant | **Manque** à la reprise. Calculable ensuite, avec le point 3 |
| **3.** Répartir un paiement partiel entre les deux fonds | `EncaissementDemande.fonds` dit le compte qui reçoit, pas la dette éteinte | **Manque** |
| **4.** Relier un mouvement à son origine : lot, charge, appel, nature, fondement | `Mouvement` n'a ni lot, ni nature, ni fondement. Le brief, § 12, les promet | **Manque** à l'export |
| **5.** Pièce d'un encaissement | `Mouvement.piece` est facultative, `EncaissementDemande` n'en demande pas | **Manque** : une référence, pas une pièce |
| **6.** Nature de la dépense, pour trouver le compte 6 | `Charge.libelle`, texte libre | **Manque** |
| **7.** Dette par fournisseur | Fournisseur cité par son nom (A5), numéro d'entreprise facultatif. `Reprise.dettes_centimes`, un seul total | **Manque** en partie |
| **8.** Garder pièces et livres sept ans | Aucune règle de durée dans le noyau. L'arrêté ne vise que les vingt lots et plus | **Manque** pour ces ACP |
| Numéro continu, inventaire, amortissement, factures à recevoir | CN-8, CN-22, CN-23 | **À faire en 0.2.0**, rien à prévoir avant |
| Lien entre association principale et partielle | Aucun | **À faire en 0.2.0** |

**Pourquoi le point 1 presse.** Une petite ACP dont la banque verse un intérêt n'a pas de geste pour
l'inscrire, sauf à détourner une note de crédit. Sans cela, le relevé de banque dépasse la trésorerie
de KoproGo.
De même, la reprise accepte d'« autres créances », et aucun geste ne permet ensuite de les encaisser.

**Ce qui se rattrape, et ce qui se perd.** Les points 4 à 6 se complètent à la main au passage, en
relisant les pièces. Un paiement mal réparti (3) ne se devine plus : il faut une règle dès le premier
paiement.

## 9. Décisions à prendre par le PO

| Sujet | Options | Recommandation | Ce qui change |
|---|---|---|---|
| **Argent reçu hors copropriétaires** (point 1) | A : `lot` facultatif avec un payeur et une nature, dans la 0.1.0. B : attendre la 0.2.0. C : le noter comme une note de crédit, possible aujourd'hui | **A** | A change un champ d'une route existante, sans route nouvelle. B laisse un écart avec la banque dès le premier intérêt. C fausse les dépenses, et la réserve minimale de 5 % qui s'en déduit |
| **Paiement partiel** (point 3) | A : la dette la plus ancienne d'abord, puis le roulement avant la réserve. B : au prorata. C : le payeur choisit | **A**, sauf choix écrit du payeur, à valider par un comptable | A : la réserve attend quand quelqu'un paie mal. B : chaque impayé touche les deux fonds. C : plus de saisie |
| **Origine des mouvements** (point 4) | A : la garder en base dès la 0.1.0 et l'ajouter à l'export. B : la reconstruire au passage | **A** | B demande un travail à la main pour chaque ACP qui grandit |
| **Nature de la dépense** (point 6) | A : une courte liste dès la 0.1.0. B : classer au passage | **B** | A ajoute un choix à chaque facture pour des bénévoles qui n'en ont pas besoin |
| **Excédent de roulement** (CN-24) | A : rendu à chaque lot, comme C19. B : reporté, comme l'exemple de la CNC | **A**, à confirmer par un comptable | B garde l'argent dans l'ACP, et C19 devrait changer |
| **Association partielle** (CN-31) | A : une ACP à part, liée. B : une partie de la principale | **A** | B casse la frontière unique et mélange les comptes |

## 10. Questions ouvertes

**Pour le comptable**

1. L'article 9 de l'AR renvoie à des articles de l'arrêté du 30 janvier 2001. Celui-ci est abrogé
   depuis le 1er mai 2019 par l'arrêté du 29 avril 2019. Quels articles s'appliquent maintenant ?
2. Dans quel compte inscrire un loyer, une indemnité d'assurance ? (CN-40)
3. L'excédent de roulement se rend-il ou se reporte-t-il ? À quelle date : le 31 décembre, ou le jour de
   l'approbation ? (CN-24)
4. Un lot en avance reste-t-il en 4101 au passif, ou va-t-il en 48 ? Rendre l'excédent à un lot en
   retard, est-ce une compensation interdite ? (CN-19)
5. À partir de quelle valeur un bien va-t-il en classe 2, et sur combien d'années ? (CN-22)
6. Au passage, faut-il inscrire les biens durables achetés avant ?
7. Peut-on subdiviser librement un compte de l'annexe ? L'avis de la CNC le fait pour 489 et 75.
8. Les frais du compte de réserve se prennent-ils sur la réserve ou sur le roulement ?

**Pour le juriste**

9. Une ACP qui atteint vingt lots en cours d'exercice peut-elle attendre l'exercice suivant ? (CN-33)
10. Une association partielle de moins de vingt lots peut-elle tenir des comptes simplifiés ? (CN-32)
11. Effacer une personne et garder sept ans les livres : l'identifiant suffit-il ? (A5, CN-10)
