# 2026-12-28 : Architecte sécurité

## Fin d'un titre de syndic à deux, charges d'un procès, observations

- **Autorisé par** : la session principale. Base : `57f5db0a`. Choix décidés par délégation du PO.
- **`securite.md`** : deux parties neuves, la fin d'un titre de syndic à deux et les charges d'un procès avec le syndic partie adverse. Repris d'après le modèle :
  observations effacées avec le PV transmis, litige corrigé, pièce faite pour un litige, texte unique d'une pièce privée, preuve sans type ni nom, représentant parti.
  Vingt-deux actes et vingt-six routes avec avertissement. Aucune exigence neuve : 30.
- **`preuves-securite.md`** : 31 preuves de plus, reliées à une règle et à une exigence. Une retirée, `litige_retient_le_texte`, car le modèle ne garde plus les
  observations pour un litige. Huit reprises, dont `autre_nature_sans_titre` et `syndic_en_place_garde_son_mandat`.
- **Proposé, pas inscrit comme règle** : un code récent pour corriger un litige. À écrire d'abord dans FR-003, le contrat et la matrice.
- **Pas fait** : modèle, PRD, contrat, architecture, stories et catalogue des mutants. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Fin des votes notés, coffre, litige remplacé

- **Autorisé par** : la session principale. Base : `0e81baf5`. Choix décidés par délégation du PO.
- **`securite.md`** : une partie neuve, la fin des votes notés et de la trace de séance, passée aux six familles de menaces. Complétés : session relue, restauration, politique
  du coffre, rejeu de trente jours, litige remplacé, décision attaquée. Quinze gestes sensibles. Table des stories refaite sur les 189. § 6 : plus aucun « sans story » sur ces sujets.
  Aucune exigence neuve : 30.
- **`preuves-securite.md`** : 31 preuves de plus, chacune avec sa story. Trois reprises : `quatorze_gestes_code_recent`, `cle_des_empreintes_remplacee`, `cle_des_empreintes_au_coffre`.
  Aucune retirée, aucune affaiblie.
- **Reste à d'autres** : inscrire les noms neufs dans les stories (Scrum Master), puis au catalogue (Veilleur mutants).
- **Pas fait** : modèle, PRD, contrat, architecture, stories et catalogue. Maquette pas rejouée. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Votes gardés : corriger un litige n'efface rien

- **Autorisé par** : la session principale. Base : `d2e4a436`. D'après le modèle (G17) et l'ADR 0071, douzième et treizième amendements. Décidé par délégation du PO.
- **`securite.md`** : litige en cours et litige déjà fini séparés, fin corrigée ou annulée, jugement tardif, recours qui cite un litige corrigé, restauration et sa limite. Cinq
  gestes sans retour. Raison du geste sensible refaite. L'ASBL seule confirme les durées. Deux lignes de menace de plus, une reprise. Aucune exigence neuve : 30.
- **`preuves-securite.md`** : neuves, `fin_corrigee_ne_prolonge_pas` et `recours_suit_le_litige_cite` (4.28). Reprises, `litige_remplace_garde_sa_date` (4.28),
  `remplacer_un_litige_relit_la_session` (4.25) et `votes_retenus_apres_restauration` (4.31). Un essai change de sens, car sa règle a disparu.
- **À traiter après** : une fin annulée, puis une nouvelle fin. Le modèle ne dit pas si le mois part de la première ou de la nouvelle.
- **Reste à d'autres** : stories (Scrum Master) et catalogue (Veilleur mutants).
- **Pas fait** : maquette pas rejouée. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Votes gardés : mauvais litige, nouvelle fin, jour lu sur le litige

- **Autorisé par** : la session principale. Base : `16e93017`. D'après G17, l'ADR 0071, quatorzième amendement, et l'ADR 0068, vingt-septième. Décidé par délégation du PO.
- **`securite.md`** : nouvelle fin, jugement qui citait le mauvais litige, une ligne au plus par geste et par assemblée, `votes_retenus` et ses lecteurs, ligne d'information
  sans état. Une ligne de menace de plus. Aucune exigence neuve : 30. Le point « à traiter après » de la passe d'avant est tranché : le mois part de la nouvelle fin.
- **`preuves-securite.md`** : neuves, `jour_des_votes_de_ce_litige_seul` et `ligne_avant_jugement_sans_etat` (4.28). Complétées, `fin_corrigee_ne_prolonge_pas` (4.28) et
  `votes_retenus_apres_restauration` (4.31).
- **Pas fait** : stories, catalogue et maquette. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Stories recomptées, preuves demandées par les essais d'intrusion

- **Autorisé par** : la session principale. Base : `83390110`. D'après les 192 stories et les 65 essais d'intrusion. Décidé par délégation du PO.
- **`securite.md`** : table des stories refaite par script sur les 192, plus rien « à ajouter » (SEC-005, SEC-025). Essais : 65, dont 38, 27 et 26. Deux lignes de plus pour la
  séance, un exemple corrigé d'après M21. Aucune exigence neuve : 30.
- **`preuves-securite.md`** : 231 preuves. Quatre neuves : `syndic_nomme_pendant_la_seance` (6.2), `vote_sans_droit_nomme_sans_son_sens` (4.9),
  `jour_d_assemblee_juge_par_le_serveur` (2.12, 2.13), `page_publique_sans_appel` (1.39). Trois complétées : `fin_confirmee_par_une_autre` (1.41),
  `litige_corrige_ferme_les_deux` (4.25), `etape_et_litige_ensemble` (4.28). Six changent de story : vers 4.33, 4.34 et 4.35. Aucune retirée, aucune affaiblie.
- **`plan-vulnerabilites.md`** : les nombres des essais.
- **Reste à d'autres** : inscrire les quatre noms neufs dans les stories (Scrum Master), puis au catalogue (Veilleur mutants).
- **Pas fait** : modèle, contrat, stories, catalogue et maquette. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Qui a convoqué sans syndic garde la séance

- **Autorisé par** : la session principale. Base : `465949c7`. D'après M21 du modèle et l'architecture, § 4. Décidé par délégation du PO.
- **`preuves-securite.md`** : `syndic_nomme_pendant_la_seance` couvre aussi le syndic entré en fonction après l'envoi et avant l'ouverture. Même nom, même défaut, 231 preuves.
- **`securite.md`** : deux lignes de la séance précisées. La séance que Claire reprend a été convoquée par Bruno, syndic.
- **Pas fait** : contrôles longs, laissés à la session principale. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.

## Votes gardés après une restauration, page publique, passages des mutants

- **Autorisé par** : la session principale. Base : `ae7ae19f`. D'après l'ADR 0071, onzième à quatorzième amendements, l'ADR 0064 et l'ADR 0072. Décidé par délégation du PO.
- **`preuves-securite.md`** : `votes_retenus_apres_restauration`, chaque cas repris contre les tables de l'ADR 0071. Fin annulée et recours dont le litige cité vise l'assemblée pour
  la première fois : gardés deux mois, puis selon le litige inscrit de nouveau. Ajoutés, déjà dans l'ADR : litige déjà fini puis remplacé, jugement tardif refait.
  `page_publique_sans_appel` protège l'ADR 0064 (SEC-015), comme au catalogue. `cookie_strict` : trois défauts d'une seule preuve, rien à corriger. Toujours 231 preuves.
- **`plan-vulnerabilites.md`** : 361 mutants, recomptés. La story 0.3 se joue en deux passages. Le gate `mutants` ne passe pas chaque semaine.
- **Pas fait** : catalogue et stories. Le gate long est laissé à la session principale. Rien n'est poussé, rien n'est éprouvé : aucun code n'existe.
