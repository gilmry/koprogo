# 2026-12-28 : Product manager

## Représentant parti, citation d'un litige, texte de la pièce privée, syndic partie adverse

- **Autorisé par** : la session principale, par délégation du PO. Base : `cf1847fa`
- **FR-004** : toute fin d'un titre de syndic envoyée en un seul geste est refusée, quel que soit le motif. « Dissolution » est un motif (T10).
- **FR-006, FR-032** : qui ne lit pas les litiges n'en cite pas. Le syndic lie la charge ensuite, par le litige (C14, T9).
- **FR-027, FR-032** : syndic ou autre personne partie adverse, avec les deux phrases du modèle, et la limite de la 0.1.0 (C14, C15).
  Les raisons de refus du contrat sont citées dans les tests.
- **FR-034, FR-035, FR-040** : un seul texte pour la pièce privée d'une charge ou d'un remboursement. Lien direct : pièce inconnue (C15, C19).
- **FR-045** : le représentant parti d'une société syndic attend la remise complète. Après une erreur de saisie, aucune remise n'est attendue (A5, M3).
- **pertinence-des-tests.md** : inchangé, C14 reste un trou tant que les stories ne suivent pas.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Fin des bulletins, code pour corriger un litige, décision attaquée

- **Autorisé par** : la session principale, par délégation du PO. Base : `7978a799`
- **FR-003, FR-027** : remplacer un litige demande un code récent. Inscrire un litige, sa fin ou un jugement n'en demande pas (A5, C15).
- **FR-022, FR-023** : les bulletins et la trace de séance ont une fin, avec l'effet d'un litige, de sa fin, d'un recours et d'une correction (G17).
- **FR-024** : la relecture de son propre vote a une fin. Annonce « Procès-verbal pas transmis ». Après l'effacement, un PV ne se tire plus des votes.
- **FR-027** : un litige cite la décision qu'il attaque, ou plusieurs. C'est facultatif.
- **FR-032** : seul un syndic cite un litige. Toute autre personne reçoit la réponse d'un litige inconnu, partie adverse ou non.
  L'essai de l'ancienne phrase reste, et attend cette réponse.
- **FR-045** : « toutes mes données » dit la durée des votes notés, puis ne les rend plus.
- **FR-024, FR-045, FR-046, FR-050** : « à confirmer par l'ASBL » là où le tri des questions le range dans le groupe C.
- **Section 12** : questions 19, 51 et 61.
- **Gate `conception`** : rouge sur le contrôle `sensibles`, tant que le contrôle et le contrat ne portent pas le code récent du remplacement d'un litige.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Litige corrigé, annonce du PV pas transmis, qui confirme les durées

- **Autorisé par** : la session principale, par délégation du PO. Base : `59ca5959`
- **FR-023, FR-027** : remplacer un litige n'efface plus rien sur-le-champ. En cours, il compte comme fini ce jour-là. Déjà fini, il garde la date de sa fin (G17).
- **FR-024** : l'annonce quitte la tête quand un litige retient les votes. Elle part aussitôt quand il cesse, s'il reste un mois ou moins.
- **Essais de FR-023 et FR-024** (`@edge`). Un seul change : « effacés le 1er septembre » devient « gardés jusqu'au 1er octobre compris ». Les autres s'ajoutent.
  Défauts à remettre :
  - effacer le jour du remplacement ;
  - faire repartir le mois d'un litige déjà fini ;
  - oublier le terme ordinaire quand il est plus tard ;
  - ignorer un second remplacement pendant le mois ;
  - laisser l'annonce en tête sous un litige ;
  - attendre la date d'un mois avant, déjà passée ;
  - envoyer l'annonce le jour de la fin alors qu'il reste plus d'un mois ;
  - oublier un autre litige qui retient encore.
- **FR-021 à FR-024, FR-027, FR-045, question 61** : durées et données personnelles à confirmer par l'ASBL seule. La validité d'un acte reste au juriste.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Votes gardés, cinq cas rares

- **Autorisé par** : la session principale, par délégation du PO. Base : `2ca34780`
- **FR-023** : première visée par un litige déjà fini ; fin ou jugement corrigé ; fin annulée ; jugement après une fin sans jugement ; recours qui suit le litige cité (G17).
- **FR-024** : ce jugement change le jour, une annonce neuve remplace l'ancienne.
- **FR-027** : une première visée ne compte à sa propre date que si le litige est en cours.
- **Essais** (`@edge` de FR-023 et FR-024) : ajoutés, avec les dates de l'ADR 0071, treizième amendement. Aucun n'est retiré ni affaibli.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Votes gardés, le dernier jour se lit sur le litige

- **Autorisé par** : la session principale, par délégation du PO. Base : `38b137c4`
- **FR-023** : nouvelle fin après une fin annulée ; jugement corrigé qui citait le mauvais litige (G17).
- **FR-024** : un litige de nouveau en cours retire l'annonce de la tête.
- **FR-027** : le dernier jour se lit sur le litige, pour ce litige seul. Une ligne d'information avant de corriger un litige en cours ou d'inscrire sa fin.
- **FR-043** : le dossier d'une vente ne donne pas ce jour. La règle est là, et non en FR-040, car c'est là que vit déjà « Un litige dans le dossier de vente ».
- **Essais** : ajoutés en FR-023, FR-024, FR-027 et FR-043, avec les dates des ADR 0068 et 0071. Aucun n'est retiré ni affaibli.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Syndic arrivé après une convocation faite sans syndic

- **Autorisé par** : la session principale, par délégation du PO. Base : `7542e939`
- **FR-008** : le syndic qui arrive après l'envoi ne reprend pas la séance. Qui a convoqué la tient jusqu'au PV transmis (M21).
- **Essai** : ajouté en `@security`, cohérent avec la preuve `syndic_nomme_pendant_la_seance` et la story 6.2. Aucun n'est retiré ni affaibli.
- **Autres exigences** : relues sur la séance, les votes et le PV. Aucune ne dit que le syndic tient toute séance, rien à corriger.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Frais d'un procès : qui a demandé, et ce que devient la demande

- **Autorisé par** : la session principale, par délégation du PO. Base : `bf2afd40`. Ferme R10 côté PRD.
- **FR-027** : dispense selon la demande de départ et son issue (C14) ; rôle de l'ACP, repris en recours ; cassation ; recours et demande irrecevables ; rôle corrigé (C15). La dispense se calcule, elle ne se saisit pas et ne se lit pas.
- **FR-035 et section 3** : l'écriture corrective naît aussi d'un litige qui en remplace un autre (C19).
- **FR-020** : une ligne sous le champ pour la démolition motivée, et la limite de la 0.1.0.
- **Question 66** : reportée du modèle, pas tranchée.
- **Essais** : ajoutés en FR-020, FR-027 et FR-035, avec les montants du modèle. Les anciens disent maintenant qui demande. Aucun n'est retiré ni affaibli.
- Modèle, contrat, matrice et stories ne changent pas. Rien n'est poussé.

## Un jugement qui ne change rien à la demande de départ

- **Autorisé par** : la session principale, par délégation du PO. Base : `77aa5e9e`
- **FR-027** : quatrième réponse à l'issue (pourvoi rejeté, décision cassée, recours irrecevable) ; « terminé, sans issue » ; décision annulée et reste rejeté : « fondée en partie » (C15).
- **FR-026** : le même essai dit « fondée en partie ». **FR-023** : le mois des votes gardés court aussi après cette réponse (G17). **FR-035** : deux essais.
- **Question 67** : reportée du modèle. La 0.1.0 ne suit que la demande de départ.
- **Essais** : ajoutés, et accordés au modèle là où il a changé. Aucun n'est retiré ni affaibli.
- Modèle, contrat, architecture et stories ne changent pas. Rien n'est poussé.

## Frais d'un procès et lot vendu : deux exemples de plus

- **Autorisé par** : la session principale, par délégation du PO. Base : `c5a1991a`
- **FR-027** : jouissance le 15 juin, quatorze et seize jours ; clé qui ne vise que le lot vendu (C14). La règle ne change pas.
- **FR-027, deux précisions** : la quatrième réponse sur un premier litige donne le même résultat dans les deux rôles ; « fondée » sans citer la décision la laisse en vigueur.
- **Question 66** : le cas de la clé d'un seul lot vendu est à montrer au juriste et au comptable avant tout usage réel.
- Aucun essai n'est retiré ni affaibli. Rien n'est poussé.

## Cinq décisions du PO du 28 décembre

- **Autorisé par** : la session principale, selon les décisions du PO du 2026-12-28. Base : `e144e4a3`
- **FR-022, FR-023** : la trace des corrections s'efface avec les votes (D11, G17). Un jugement en attente retient les votes jusqu'à l'accord, plus un mois.
- **FR-004, FR-040, FR-042** : lettre de démission et acte de décès, toujours privés ; qui les lit, et jusqu'à quand (T10, S1, M5, M6).
- **FR-036** : devis unique sans motif, avertissement puis « motif non donné » (C12). Le motif obligatoire de D14 disparaît.
- **FR-008, FR-024** : le syndic en fonction dépose le PV signé à la place de qui a convoqué sans syndic (M21).
- **FR-026, FR-027, FR-035** : jugement inscrit par un syndic partie au procès, sans effet avant l'accord (C15, A7, C19).
- **FR-046, sections 3, 10 et 12** : deux annonces, l'écriture corrective au jour de l'accord, les lectures tracées, la question 61.
- **Matrice** : notes, une ligne pour l'accord sans point d'API, et les trois droits nouveaux. Aucune case ne change.
- **Essai inversé** : FR-004, Rosa lit maintenant la lettre. Les autres sont ajoutés ou précisés, aucun n'est retiré.
- Modèle, contrat et stories ne changent pas. Rien n'est poussé.
