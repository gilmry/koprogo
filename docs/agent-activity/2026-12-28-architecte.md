# 2026-12-28 : Architecte

## Fin d'un titre de syndic à deux, charges d'un procès

- **Autorisé par** : la session principale. Base : `c38f50df`. Choix décidés par délégation du PO.
- **Contrat** : tout titre de syndic qui finit avant son terme se prépare puis se confirme ; un litige cite ses charges ; le lien est caché à la partie adverse et au
  comptable externe ; une pièce privée a un seul texte ; décès et dissolution n'attendent aucune remise
  ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-quatrième-amendement-du-2026-12-28),
  [ADR 0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#vingt-et-unième-amendement-du-2026-12-28)). Toujours 80 points d'API, aucun droit de plus.
- **Gate** : deux contrôles neufs, `liens_et_pieces_mal_caches` et `fins_de_mandat_mal_dites`, écrits rouges d'abord ; `litiges_mal_dits`, `dossiers_mal_montres` et le
  calcul des parts suivent la règle neuve. Éprouvés par des défauts remis.
- **Question au PO** : la seconde administratrice doit-elle ouvrir la pièce qu'elle confirme ? Aujourd'hui, elle n'en lit que la sorte, sauf le PV signé.
- **Pas fait** : modèle, PRD, `securite.md`, stories et maquette. Rien n'est poussé.

## Fin des votes notés, code et décision attaquée d'un litige

- **Autorisé par** : la session principale. Base : `0f5d0823`. Choix décidés par délégation du PO.
- **Contrat** : code récent pour remplacer un litige ; syndic partie adverse refusé avant toute charge ; décisions attaquées ; votes notés effacés à leur terme, avec leur
  annonce et leur date dans « toutes mes données »
  ([ADR 0068](../adr/0068-contrat-d-api-materialise.md#vingt-cinquième-amendement-du-2026-12-28)). Toujours 80 points d'API, aucun droit de plus.
- **Base, preuve, exploitation** : bulletins et trace de séance hors de tout contenu haché, dans deux tables à part ; politique du coffre ; rejeux de trente jours ;
  rejeu après une restauration (ADR [0066](../adr/0066-actes-immuables-et-deux-dates.md#troisième-amendement-du-2026-12-28),
  [0067](../adr/0067-preuve-signee-par-kongruenz.md#quatrième-amendement-du-2026-12-28), [0071](../adr/0071-livraison-a-sluis.md#onzième-amendement-du-2026-12-28)).
- **Gate** : trois contrôles neufs, `partie_adverse_mal_refusee`, `decisions_attaquees_mal_dites` et `fin_des_votes_mal_dite` ; `verifier_gestes_sensibles` dit aussi ce qui
  ne demande pas de code. Éprouvés par des défauts remis.
- **Pas fait** : modèle, PRD, stories, preuves de sécurité et maquette. Rien n'est poussé.

## Litige corrigé : les votes restent un mois

- **Autorisé par** : la session principale. Base : `473e3a3e`. Choix décidés par délégation du PO.
- **Architecture** : remplacer un litige n'efface plus rien ; il quitte la liste des gestes sans retour, et sa session se relit toujours. Annonce du PV, lignes du journal et
  restauration accordées.
- **ADR et contrat** : [0068](../adr/0068-contrat-d-api-materialise.md#vingt-sixième-amendement-du-2026-12-28) et
  [0071](../adr/0071-livraison-a-sluis.md#douzième-amendement-du-2026-12-28), par un amendement chacun. Deux descriptions du contrat. Toujours 80 points d'API.
- **Pas fait** : modèle, PRD, stories, `securite.md`, preuves et maquette. Rien n'est poussé.

## Votes gardés : cinq cas rares

- **Autorisé par** : la session principale. Base : `7aec9c27`. Choix décidés par délégation du PO.
- **Architecture, § 9** : table du dernier jour, annonce, lignes du journal et rejeu accordés au modèle (G17).
- **ADR** : [0071](../adr/0071-livraison-a-sluis.md#treizième-amendement-du-2026-12-28), treizième amendement, avec deux tests neufs et deux complétés. Dates de l'index à jour.
- **Contrat** : relu, aucune description ne contredit ces cas. Rien n'y change.
- **Pas fait** : modèle, PRD, stories, `securite.md`, preuves et maquette. Rien n'est poussé.

## Votes gardés : jugement sur le mauvais litige, et jour lu sur le litige

- **Autorisé par** : la session principale. Base : `8f0bb634`. Choix décidés par délégation du PO.
- **Architecture, § 9** : nouvelle fin, jugement corrigé qui citait le mauvais litige, une ligne au plus par geste et par assemblée, lecture d'un litige.
- **ADR** : [0071](../adr/0071-livraison-a-sluis.md#quatorzième-amendement-du-2026-12-28), deux tests complétés, et
  [0068](../adr/0068-contrat-d-api-materialise.md#vingt-septième-amendement-du-2026-12-28).
- **Contrat** : « votes_retenus » sur un litige lu, absent du dossier de vente. Un exemple de plus. Le numéro de rôle de l'appel passe en 2027, pour qu'il s'inscrive dans le
  mois. Toujours 80 points d'API, aucun droit de plus.
- **Gate** : un contrôle neuf, `votes_retenus_mal_dits`, éprouvé par des défauts remis.
- **Pas fait** : modèle, PRD, stories, `securite.md`, preuves et maquette. Rien n'est poussé.

## Un syndic arrive après une convocation faite sans syndic

- **Autorisé par** : la session principale. Base : `6ea8f2c0`. Choix décidé par délégation du PO.
- **Architecture, § 2, et matrice** : le syndic ne reprend pas la séance. Le service d'accès le vérifie sur la convocation (M21, FR-008).
- **Contrat** : une phrase de « votes_retenus ». Les refus des routes de séance disaient déjà la règle. Toujours 80 points d'API.
- **Pas fait** : modèle, PRD, stories, `securite.md` et maquette. Rien n'est poussé.

## Mutants déclarés : limites, notes et rejeu

- **Autorisé par** : la session principale. Base : `3b3895c3`. Choix décidés par délégation du PO.
- **[ADR 0072](../adr/0072-mutants-declares.md)**, toujours proposé : cinq au plus sauf pour une règle `R-` ; « Tue : » dans toute note ; `test_prevu` seul admis ; le
  catalogue fait foi pour la story ; en PR, la story touchée et les tests changés, sur le poste ; tout avant une version ; plus de passage par semaine.
- **Architecture, § 7** : la ligne du gate `mutants` suit.
- **Durées** : supposées, rien n'est mesuré.
- **Pas fait** : stories, catalogue, plan de vulnérabilités. Le gate `conception` complet n'est pas lancé. Rien n'est poussé.

## Qui est dispensé des frais d'un procès

- **Autorisé par** : la session principale. Base : `40e2e6a6`. Choix décidés par délégation du PO.
- **Contrat** : rôle de l'ACP décrit, « sans_changement » à l'envoi, « termine_sans_issue » à la lecture, refus « role_different ». Le champ des dispenses est retiré partout.
  `role` est facultatif quand le litige d'avant est cité. Cinq exemples de plus, deux corrigés. Toujours 80 points d'API, aucun droit de plus.
- **Gate** : quatre contrôles neufs sur les litiges, un cinquième complété, éprouvés par des défauts remis. Un exemple exigé, écrasé par une clé en double, est de nouveau exigé.
- **Architecture et ADR** : [0068](../adr/0068-contrat-d-api-materialise.md#vingt-huitième-amendement-du-2026-12-28), vingt-huitième amendement ; une note datée dans les ADR 0065
  et 0071.
- **Pas fait** : modèle, PRD, stories, catalogue de mutants, `securite.md` et maquette. La suite complète du gate n'est pas lancée. Rien n'est poussé.

## Mutants d'écran, et comptes à jour

- **Autorisé par** : la session principale. Base : `6ed1d3d4`. Choix décidé par délégation du PO.
- **[ADR 0072](../adr/0072-mutants-declares.md)**, toujours proposé : un mutant d'écran se joue par Playwright, dans le même gate. Quatre mutants sont concernés, aucun
  n'est dispensé. Les comptes suivent : 412 mutants, environ vingt heures et demie, durée supposée.
- **[ADR 0068](../adr/0068-contrat-d-api-materialise.md)** : le vingt-huitième amendement renvoie aux stories 5.30, 5.31 et 6.45 pour les autres cas de parts.
- **Pas fait** : stories, catalogue, relecture des tests. La suite complète du gate n'est pas lancée. Rien n'est poussé.

## Cinq décisions du PO au contrat

- **Autorisé par** : la session principale. Base : `fb51a3c8`. Décisions du PO du 2026-12-28 ; formes décidées par délégation du PO.
- **Contrat** : accord sur un jugement, deux natures de pièce toujours privées, dépôt du PV signé par le syndic en fonction. Devis unique précisé. Toujours 80 points d'API.
- **Modèle** : une seule ligne, à la table des avertissements (§ 13), que le gate compare au contrat.
- **Gate** : contrôles neufs sur les pièces d'une fin de mandat et sur les jugements qui attendent ; le contrôle de la fin préparée et celui des avertissements suivent
  la nouvelle règle. Éprouvés par des défauts remis.
- **Architecture, matrice et ADR** : [0065](../adr/0065-acces-tenu-par-le-type-et-par-la-base.md#vingt-deuxième-amendement-du-2026-12-28),
  [0068](../adr/0068-contrat-d-api-materialise.md#vingt-neuvième-amendement-du-2026-12-28) et
  [0071](../adr/0071-livraison-a-sluis.md#quinzième-amendement-du-2026-12-28), à signer par le PO. La clôture avertit d'une vente à confirmer, elle ne l'attend plus.
- **Pas fait** : reste du modèle, PRD, stories, catalogue de mutants, `securite.md` et maquette. La suite complète du gate n'est pas lancée. Rien n'est poussé.

## Aucun nom dans la phrase d'un avertissement

- **Autorisé par** : la session principale. Base : `379dfc89`. Choix décidés par délégation du PO.
- **Modèle, PRD, contrat, story 6.46** : l'avertissement du PV déposé par le syndic dit « la personne qui a convoqué ». Note dans l'[ADR 0068](../adr/0068-contrat-d-api-materialise.md).
- **Gate** : un contrôle neuf, `phrases_qui_nomment`, vu rouge avant la correction et éprouvé par des défauts remis.
- **Contrat** : « Mes données » dit que la durée des pièces d'un titre n'est pas encore fixée (question 61).
- **Durée des traces** : à confirmer par l'ASBL (question 36), dans le modèle, le PRD et la story 1.15.
- **[ADR 0072](../adr/0072-mutants-declares.md)**, toujours proposé : 464 mutants, durée supposée. Un mutant qui mêle un test d'écran et un test du serveur : code 4. La story 1.43 suit.
- **Pas fait** : catalogue, `securite.md`, preuves, fiche des données personnelles et maquette. La suite complète du gate n'est pas lancée. Rien n'est poussé.
