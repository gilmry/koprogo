# Validation croisée de la 0.1.0

- **Date** : 2026-12-24, sur le commit `4b9c9277`
- **Par** : un agent neuf, chargé de réfuter (persona 05 de Foyer)
- **Verdict** : **FAIL**. Retour au contrat, à la matrice et aux stories. Aucun code avant un PASS.
- **Score de traçabilité** : 100 sur 100 en citations, 85,5 en jugeant si chaque exigence est réalisable.
  Le seuil est 80, mais le score ne dit pas si un parcours va au bout. Quatre des sept flux ne vont pas
  au bout (4, 5, 6 et 7), et le flux 2 en partie seulement.

Le modèle et l'architecture tiennent, sauf un point (n° 25).
L'auteur des stories a revérifié dans le contrat les champs cités aux constats 1, 2, 4 à 7, 14, 19 et
22, et tous les calculs du 32. Les autres constats sont ceux de l'agent, avec leurs preuves.

## Décisions attendues du PO

| | Question | Recommandation | Constats |
|---|---|---|---|
| D1 | Qui inscrit un fournisseur, un délégué, un acheteur ? | Fournisseur : écrit par qui encode, sans compte. Toute personne qui aura un accès : l'administratrice. Mandataire d'un vote : son nom suffit | 1 |
| D2 | Qui dépose une pièce, en plus de la matrice ? | Un copropriétaire, pour son accord au courriel. La personne qui tient une séance, pour les procurations et le PV de cette séance | 2 |
| D3 | Sans syndic, qui écrit l'ordre du jour ? | La personne qui convoque, avec un seul point : nommer un syndic. Après une requête restée sans suite, les points de cette requête | 3 |
| D4 | À la vente, qui change le titulaire du lot ? | Le syndic constate l'acte, avec sa pièce. L'administratrice confirme le nouveau titulaire. Le contenu du dossier est à relire par un juriste | 8 |
| D5 | Qui reprend une ACP dont le mandat est échu ? | Le syndic échu peut. Sans syndic, l'ACP en nomme d'abord un, qui fait la reprise. L'administratrice ne voit donc jamais les comptes | 9 |
| D6 | Quelle égalité pour les soldes de départ ? | Trésorerie + ce qu'on doit à l'ACP = roulement + réserve + ce que l'ACP doit. À confirmer par un comptable | 10, 18 |
| D7 | Que lit l'administratrice pour confirmer un syndic élu ? | Le PV signé qui le nomme, et lui seul | 11 |
| D8 | Le seuil de mise en concurrence | Il cite la décision qui le fixe | 13 |
| D9 | Un membre du conseil en procès contre l'ACP | Il ne lit pas la correspondance avec l'avocat de l'ACP | 14 |
| D10 | Mandat échu et nouvelle facture urgente | Le syndic l'encode, la valide et la paie, avec un motif visible de tous | 20 |
| D11 | Retardataire, ou erreur pendant la séance | L'arrivée se note comme un départ. Une erreur se corrige avant le PV signé, et la trace reste | 21 |
| D12 | Copropriétaire sans courriel | Il est inscrit sans compte et reçoit tout sur papier | 22 |
| D13 | Qui inscrit un jugement ? | Le syndic ou l'administratrice, sur pièce. Un syndic ne bloque pas celui qui l'écarte | 23 |
| D14 | Un seul devis au-dessus du seuil | Accepté avec un motif obligatoire et visible de tous. Le PRD dit aujourd'hui « refusé » | 30 |

## Constats

### Bloquants

1. Un identifiant de personne est exigé pour un fournisseur, un prestataire, un délégué, un cosignataire,
   un mandataire et un acheteur. Seule l'administratrice peut l'obtenir. « Lire qui peut agir » ne rend
   ni personne, ni nom.
2. L'accord au courriel et le PV signé exigent une pièce que leur auteur n'a pas le droit de déposer.
3. Sans syndic, personne ne peut écrire le point qui nomme le syndic.
4. Une charge en brouillon ne se corrige pas et ne se supprime pas. Elle bloque la clôture.
5. L'IBAN n'est ni redonné au paiement, ni montré. SEC-011 n'a donc pas de support.
6. Un encaissement n'a pas d'identifiant lisible. Il ne peut pas être annulé.
7. L'identifiant d'une passation n'est rendu nulle part. Celui d'une vente, à son seul créateur.
8. Le dossier de vente ne peut pas être rempli, et le transfert change un titulaire, geste réservé à
   l'administratrice.
9. Un syndic échu ne peut pas faire la reprise, que le PRD prévoit pourtant.
10. La reprise n'a ni trésorerie, ni acte de correction. Le solde de départ n'est pas montré.

### Majeurs

11. Un titre né d'un PV n'a pas d'état « à confirmer ».
12. Une preuve d'assurance ou d'agréation manquante ne peut pas être ajoutée après coup.
13. Le ROI n'a pas de champ pour une clause, et le seuil de concurrence ne cite pas sa décision.
14. La partie adverse est un texte libre. Le serveur ne peut rien lui cacher.
15. Les propositions et les requêtes ne se relisent pas.
16. Les pouvoirs délégués oublient l'appel de fonds et les lectures. Le comptable externe n'en a aucun.
17. Rien ne dit la mission d'un syndic ou d'un administrateur provisoire.
18. Un budget n'est pas relié à son vote, et ses lignes n'ont pas de clé de répartition.
19. Une part ne montre ni sa charge, ni sa clé, ni sa pièce.
20. Mandat échu : une facture urgente nouvelle ne peut pas être encodée.
21. Une arrivée après l'ouverture et une correction de séance n'ont pas de route.
22. Le courriel est obligatoire pour inscrire une personne.
23. Seul le syndic inscrit un jugement, y compris celui qui l'écarte.
24. Diviser un lot ne dit pas d'où viennent les nouveaux lots.
25. Les comptes doivent connaître le gagnant d'un procès, que `dossier` garde. Le sens des modules
    l'interdit.

### Critères, ordre, calculs

26. Sept critères n'ont pas de support : modèle prêt, forfait du syndic, participants pour le notaire,
    avis au syndic, associations partielles, participation à distance, observations des occupants.
27. Les stories 1.6 et 1.7 se servent des annonces et d'une lecture livrées après elles.
28. Unanimité manquée : le contrat ne connaît que la seconde séance du quorum.
29. Un syndic sortant qui reste copropriétaire doit garder ses droits de copropriétaire.
30. Un seul devis : refusé dans le PRD, accepté avec alerte dans le contrat.
31. Les stories 6.3, 6.4, 5.1 et 2.8 sont trop vagues ou trop grosses.
32. Aux Tilleuls, 440 voix contre 220 et 439 contre 221 sont impossibles. Vrai exemple : Bruno, Nadia et
    Paul, 510 pour, Omar, 150 contre, 440 requises. Les bornes exactes demandent une ACP d'essai.
33. L'exemple d'appel à 495,00 € ne sort d'aucun calcul.
34. Quatre exemples du contrat sont faux : la part de A2, l'état du PV, l'encaissement, le budget.

## Non vérifié

La loi n'a pas été relue. Le contrat est à son plafond de 80 points d'API : les corrections passent
par des champs, ou demandent de fusionner des routes.
