# 2026-12-24 : exigences et contrat après le FAIL

- **Rôle** : Product Manager (Foyer, persona 02, phase A)
- **Autorisé par** : @gilmry, décisions D1 à D14, puis trois droits validés le même jour

## Fait

- Modèle, normes et PRD corrigés : D1 à D14, délégation confirmée par l'administratrice (T10), requête
  déposée par un copropriétaire (G3), lecture du seul acte de vente (S1).
- Contrat réécrit, toujours en 80 points d'API. Deux routes renommées : `departs` devient `presences`,
  `declaration-bce` devient `preuves-du-syndic`.
- Les sept flux du PRD § 9 déroulés contre le contrat : tout identifiant envoyé a été rendu avant à la
  personne qui agit. Le contrôle est un script jetable, hors du dépôt.
- 26 égalités recalculées sur les exemples du contrat : parts, appel, budget, soldes, vote, vente.

## Trouvé en route

- L'exemple d'une arrivée en séance gardait le quorum d'avant. Corrigé : cinq personnes, 850 quotités.
- Le contrat laissait l'administratrice lire le document d'une délégation. Aucune règle ne le permet.
  Retiré : le titre à confirmer montre déjà la personne, les pouvoirs et les dates.
- La loi admet aussi les propositions écrites du conseil (3.87 § 3), que G23 refusait.

## Décidé par délégation du PO

- Le conseil propose en son nom (G23). Chacun annule le brouillon qu'il a encodé (A2).
- Une décision d'avant l'inscription, avec son PV, fonde un budget ou un contrat, jamais une
  délégation ni un pouvoir (A8, règle nouvelle).
- Une délégation se confirme sans lire son document. L'écran conseille l'avis du notaire, ou l'acte
  avec le prix masqué (S1).
- M7, C8, C15, S1, B2, A5, G17, C19 et C20 : acceptées. Sept questions de plus pour le juriste.

## Pas fait

- Le gate `conception` reste rouge : matrice, stories et `parcours.json` ne suivent pas encore.
- Aucun juriste, aucun comptable n'a relu. Aucun code. `legacy` n'a pas été ouverte.

## Suite du même jour : les 23 demandes de la maquette v1

- **Autorisé par** : la mission reçue du coordinateur. Les choix de conception sont décidés par
  délégation du PO. Aucun droit nouveau n'est écrit comme acquis.

### Fait

- Garde-fou de la règle A8 : chaque décision antérieure à KoproGo inscrite est annoncée à tous les
  copropriétaires, dans la même transaction. Budget, contrat, seuil et acte modificatif.
- Modèle complété, sans règle nouvelle : A8, G4, G12, C1, C3, table des majorités.
- PRD, puis contrat. Toujours 80 points d'API, 145 schémas. Des champs, aucune route.
- Appel de fonds : calcul, compte de l'ACP et communication. L'ACP inscrit ses deux comptes.
- `droits` aide à l'affichage. Le contrat dit que le serveur vérifie toujours l'accès.
- Chaque refus 403 lié à un titre cite sa règle. Chaque champ refusé est désigné.

### Laissé au PO

- Les noms à convoquer pour qui convoque sans syndic. Le décompte lu après une vente. Ce que
  le pouvoir d'encoder permet de lire.
- Les trois choix de l'Analyste sur les comptes : pas écrits, réponse pas encore reçue.

### Contrôles

- Sept flux déroulés, sans défaut. Calculs des exemples revérifiés, avec les IBAN, les
  communications, les règles citées et les champs refusés. Scripts jetables, hors du dépôt.
- Le gate `conception` est rouge comme avant : stories 4, matrice 5, liens 1. Aucun écart nouveau.

## Seconde passe : neuf choix, et les retours de sécurité

- **Autorisé par** : la mission reçue du coordinateur. Les neuf choix sont décidés par délégation
  du PO. Le PO doit relire les cinq qui ouvrent une lecture : noms à convoquer, décompte de
  l'ancien copropriétaire, comptes lus par qui encode, propre vote, annonces à poster.

### Fait

- Modèle : T5, M21, G12, C1, C3, C7, C8, C11, C16, C19, S2, S3, S4. Aucune règle nouvelle. Trois
  questions de plus pour le juriste.
- PRD : deux exemples chiffrés en FR-034, le paiement partiel et l'argent sans lot.
- Contrat : 80 points d'API, 147 schémas. Tout ce qui est envoyé a une borne.
- L'ancien exemple contredisait l'ordre des dettes : l'appel de Nadia passait pour soldé, et sa
  réserve était déjà virée, alors qu'il restait 25,00 € dus. Il est corrigé.

### Contrôles

- Gate `conception` rouge comme avant : 14 écarts, tous dans `stories`. Les autres sont verts.
- 157 égalités recalculées par un script jetable, hors du dépôt.

### Pas fait

- Aucun juriste, aucun comptable n'a relu. Aucun code. Les règles d'accès sont écrites, pas prouvées.
- La maquette v1 ne se reconstruit pas sur ce contrat. C'était déjà le cas avant cette passe.

## Troisième passe : cinq trous comptables fermés

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO, à confirmer par un
  comptable.
- **Fait** : dette de reprise payée sans charge, loyer d'un copropriétaire, avoir remboursé, solde du
  vendeur tenu à part, appel renvoyé après un changement de compte. Règles C3, C8, C16 et C19.
  Exigences FR-016, 032, 033, 034 et 043. Toujours 80 points d'API.
- **Contrôles** : gate `conception` rouge comme avant, 14 écarts, tous dans `stories`. Les exemples
  chiffrés sont recalculés par un script jetable.
- **Pas fait** : aucun comptable n'a relu. Aucun code.

## Quatrième passe : six défauts du contrat

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO. Les points comptables sont
  à confirmer par un comptable.
- **Fait** : règles A5, C8 et C19 complétées, aucune règle nouvelle. Exigences FR-003, 034, 035, 040,
  043 et 045. Changer de courriel demande une connexion récente, et le confirmer ne demande pas de mot
  de passe. « Ma part » montre le roulement appelé à l'acheteur. L'écart de clôture entre dans le solde,
  celui du vendeur aussi. Fichiers de 20 Mo au plus. Toujours 80 points d'API, 152 schémas.
- **Déjà en place** : le conseil lit le remboursement d'un avoir dans les comptes. Rien d'ajouté.
- **Lien du notaire** : la route garde sa forme. L'adresse de la page mettait le jeton dans le chemin, il
  est maintenant après « # ». Seuls le serveur et l'entrée voient encore le jeton, et tous deux doivent
  le masquer (SEC-013, ADR 0071). À prouver en recette.
- **Contrôles** : gate `conception` rouge comme avant, 14 écarts, tous dans `stories`. Exemples
  recalculés par un script jetable.
- **Pas fait** : aucun comptable n'a relu. Aucun code. Le gate `exemples` ne connaît pas encore le
  roulement appelé à l'entrée, ni l'écart de clôture.

## Cinquième passe : réfutations et remarques du Validateur

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO. Les points comptables sont
  à confirmer par un comptable, la vente et la procuration par un juriste.
- **Fait** :
  - Coordonnées d'une personne à inscrire : rendues à la seule administratrice.
  - Reprise : roulement permanent et charges ordinaires connues. Réserve minimum sur l'exercice précédent.
  - Charge comptée dès sa validation, clôture avec un impayé, écart des travaux à part.
  - Vente : compromis, procuration, jour de jouissance, appel qui passe à l'acheteur.
  - FR-050, la commande du serveur, sans route HTTP. Chaque cas limite dit son résultat.
  - Toujours 80 points d'API. Deux limites de la 0.1.0 écrites en section 3.
- **Contrôles** : 168 égalités des exemples et des tableaux du PRD recalculées par un script jetable, aucun
  écart. `harness/ci.sh` est rouge. Trois causes, toutes dans le gate `conception` : `exemples` applique
  les anciens calculs et n'admet pas un refus de second facteur sans règle ; `tracabilite` n'admet pas
  une exigence sans route ; `stories` attend la story de FR-050. Aucun exemple n'a été adapté.
- **À relire par le PO** : tout copropriétaire lit le roulement permanent et les frais extraordinaires, comme
  les autres totaux des comptes.
- **Pas fait** : aucun juriste, aucun comptable n'a relu. Aucun code. Le gate revient à l'Architecte.

## Passe courte : écarts trouvés par l'Analyste

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO, à confirmer par un juriste
  ou par un comptable, comme le modèle le dit.
- **Fait** :
  - FR-030, 032, 034 : cinq fondements, annulation avant paiement seulement, plus ancien exercice encore
    ouvert, mentions de relecture ajoutées.
  - FR-050 : l'unique administratrice, dont l'exploitant vérifie l'identité ; conseil d'en avoir deux.
  - FR-013, 033 : l'appel d'un lot en indivision, au nom du mandataire ou du premier inscrit.
    `titulaire` est rendu même sans vente. Un exemple d'appel pour C2 est ajouté.
  - FR-043 : tableau complet de C13 et treize cas avec leur résultat. Dans le contrat, un appel parti au
    nom du vendeur depuis le jour de l'acte passe aussi à l'acheteur.
  - Modèle : trois mentions de statut, rien d'autre.
- **Contrôles** : toujours 80 points d'API. 170 égalités recalculées par un script jetable, aucun écart. Les
  montants des treize cas sont calculés à la main. `harness/ci.sh` reste rouge, pour les mêmes lignes qu'avant.
- **Limite** : un acte conservatoire ou un jugement n'a pas d'appel à lui dans la 0.1.0, car un appel
  demande un budget voté. Sa part se demande à la clôture.
- **Pas fait** : aucun juriste, aucun comptable n'a relu. Aucun code.

## Dernière passe avant l'Architecte : C5 et C8

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO, à confirmer par un juriste
  (C5) et par un comptable (C8).
- **Fait** :
  - FR-033, 043 : un appel ordinaire envoyé au vendeur le jour de l'acte ou après passe à l'acheteur à la
    confirmation. Cas chiffré, payé et impayé. Un exemple de 504,00 € est ajouté au contrat.
  - FR-013, 033, 034 : la règle du titulaire vaut pour tout lot à plusieurs titulaires, usufruit compris.
  - Relecture de C5, C8, C13 et C19 : la note de crédit porte sa pièce ; un appel passé compte dans l'écart
    de l'acheteur seul ; « Ma part » montre à chaque titulaire les paiements et l'écart de son lot.
- **À relire par le PO** : cette lecture des paiements et de l'écart, entre titulaires d'un même lot. Sans
  elle, leur solde ne se recalcule pas.
- **Contrôles** : toujours 80 points d'API. 171 égalités recalculées par un script jetable, aucun écart.
- **Pas fait** : aucun juriste, aucun comptable n'a relu. Aucun code.

## Passe courte : suites de l'architecte sécurité

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO.
- **Fait** :
  - FR-043 : vendeur et acheteur lisent chacun, dans leur part, les dates et les procurations retenues pour
    leur calcul. Au constat, un écart avec les procurations inscrites est signalé, sans rien bloquer.
  - Contrat : 429 sur les 77 routes connectées, `quota_atteint` au dépôt d'une pièce, ordre et texte du
    courriel de `second_facteur_retire`, lecture de l'appel cité dans `remplace`.
  - PRD : § 7 (taille, débit, quota), § 10 (`gestes_du_serveur`), FR-040, FR-046, FR-050.
- **À relire par le PO** : la procuration lue par le vendeur et l'acheteur ; le signalement, lu par le syndic
  avec l'assemblée, et par l'administratrice comme un simple oui ou non.
- **Question ouverte** : aucune règle ne dit comment corriger un constat avant la confirmation.
- **Contrôles** : toujours 80 points d'API. 172 égalités recalculées par un script jetable, aucun écart.
- **Pas fait** : aucun juriste n'a relu. Aucun code.

## Passe courte : corriger un constat de vente

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO, à confirmer par un juriste et par
  un comptable.
- **Fait** :
  - FR-043 : un nouveau constat remplace le précédent avant la confirmation. Après elle, plus rien ne se modifie.
  - Contrat : identifiant de constat, exigé à la confirmation. Un constat remplacé se refuse par un 409.
    Seul le syndic relit les constats remplacés, sans coordonnées.
- **Vérifié** : par les routes existantes, un nouveau transfert remet le bon acheteur ou les bons droits. Il ne
  corrige pas la date de l'acte, car il part des titulaires inscrits. C'est écrit comme limite, § 3.
- **Pas fait** : la phrase prévue pour C8 n'est pas écrite dans le modèle, car elle promet aussi de corriger la
  date. Aucun juriste, aucun comptable n'a relu. Aucun code.
- **Contrôles** : toujours 80 points d'API. 172 égalités recalculées par un script jetable, aucun écart.

## Passe 10 : courriel ajouté à une fiche, et mots de la vente confirmée

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO.
- **Fait** :
  - FR-002 et FR-046 : l'administratrice ajoute un courriel à une fiche sans courriel et sans compte.
    Refus dans les autres cas, annonce sur papier, aucun accord à être convoqué par courriel.
  - § 3, § 12 et FR-043 : après la confirmation, une erreur sur la date de l'acte, le compromis, la
    jouissance ou la procuration se règle entre les parties. Un nouveau transfert corrige l'acheteur ou
    les droits, et prend effet au jour de l'acte rectificatif.
- **Relu** : FR-020, FR-021 (accord) et FR-045 ne contredisent pas la règle. C8 du modèle et le PRD
  disent la même chose sur la vente.
- **Question ouverte** : une faute de frappe dans le courriel ajouté. La fiche a alors un courriel, donc
  Sofia ne peut plus la compléter, et Omar n'a pas de compte pour la corriger.
- **Contrôles** : `bash harness/ci.sh` vert avant les commits.
- **Pas fait** : le modèle ne dit pas qu'une administratrice peut ajouter un courriel (A5, G2). Le
  contrat, l'architecture et les stories suivent.

## Passe 11 : une seule règle pour le courriel saisi, et fermer un accès

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO.
- **Fait** :
  - FR-002 porte la règle du courriel saisi par l'administratrice. FR-003, 004, 013, 021, 045 et 046 y
    renvoient. FR-046 dit qui poste une annonce.
  - FR-050 : la commande de création se relance tant que le compte n'est pas ouvert, et une commande
    ferme un accès. Le test couvre tout ce que la fermeture retire.
  - Modèle, S5 seulement : la règle « Fermer un accès ».
- **Précisé par le PM, à relire** : fermer un accès est refusé si le compte n'est pas ouvert ; pour
  l'unique administratrice, la commande de création se relance ensuite.
- **Limites de la 0.1.0, écrites** : un courriel ne sert qu'à une personne ; une annonce à poster peut
  attendre qu'un compte de syndic ou du conseil soit ouvert.
- **Contrôles** : `bash harness/ci.sh` vert avant les commits.
- **Pas fait** : le contrat, l'architecture, la sécurité, la matrice et les stories suivent.

## Passe 12 : adresse, administratrices, code récent et restauration

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO.
- **Fait** :
  - Modèle, A5, S3, S5 et § 13 : adresse postale d'une personne sans compte, code de moins de quinze
    minutes, autre administrateur, fermeture d'un accès, garde des traces (question 36).
  - PRD : FR-003 porte la liste des gestes sensibles. FR-002, 013, 045, 046 et 050 ont leurs quatre
    classes de tests. La restauration est dans FR-045, faute d'exigence à elle.
  - Chaque « autre personne administratrice » renvoie à la commande qui l'ajoute (FR-050, S5).
- **Précisé par le PM, à relire** : une personne qui a déjà une fiche devient administratrice sur cette
  fiche ; une fermeture sans adresse postale est refusée.
- **Contrôles** : `bash harness/ci.sh` vert avant les commits.
- **Pas fait** : le contrat, l'architecture, la sécurité, la matrice et les stories suivent.

## Passe 13 : qui poste, administratrice qui part, journal des gestes

- **Autorisé par** : la mission du coordinateur. Décidé par délégation du PO.
- **Fait**, PRD seulement :
  - FR-002 et FR-046 : l'administratrice poste toujours l'annonce d'une adresse corrigée. Le syndic et le
    conseil voient seulement qu'une adresse a changé.
  - FR-046 et FR-050 : l'exploitant poste l'avis d'accès fermé. La limite de la 0.1.0 qui en parlait tombe.
  - FR-045 : un rang manquant empêche aussi la réouverture. La liste des fiches modifiées a ses tests.
  - FR-050 : la qualité d'administratrice, perdue puis rendue, a ses tests.
  - § 10 : `journal_des_gestes`.
- **Relu** : FR-002, 003, 045, 046 et 050, avec A5, S3, S4 et S5. FR-003 ne change pas.
- **Contrôles** : `bash harness/ci.sh` avant les commits.
- **Pas fait** : le modèle n'est pas touché. Les stories suivent.

## Passe 14 : ajouter une administratrice, et la liste après une restauration

- **Autorisé par** : la mission du coordinateur, qui ouvre par exception le modèle, l'architecture, la sécurité
  et les ADR. Décidé par délégation du PO.
- **Fait** :
  - S3, S5, FR-050, architecture § 9 bis, securite.md § 5 et ADR 0069 : la commande ajoute une
    administratrice même quand il n'en reste aucune.
  - S5, FR-045, architecture § 9 bis, securite.md § 5 et ADR 0071 : la liste porte aussi les gestes de la
    commande qui ne se rejouent pas, et l'exploitant les refait.
  - Modèle : A5 renvoie à la liste de FR-003. S5 dit le rejeu avant la réouverture. Un seul mot,
    « administrateur ».
- **Contrôles** : `bash harness/ci.sh` avant les commits.
- **Pas fait** : les stories suivent.

## Passe 15 : la clôture et la vente

- **Autorisé par** : la mission du coordinateur, qui ouvre le contrat et, par exception, deux points du
  modèle. Décidé par délégation du PO.
- **Fait** :
  - FR-035 : la clôture attend une vente à confirmer. FR-043 : constat sans suite, acte appris après une
    clôture, exemple chiffré et cinq cas.
  - FR-013 : premiers titulaires seulement. FR-016 : la reprise se fige.
  - FR-008 et section 3 : deux ventes que la 0.1.0 ne traite pas.
  - FR-045 : « confirmé ». FR-050 : courriel déjà pris, et création relancée.
  - Contrat : les mêmes règles, un exemple par refus, toujours 80 routes.
  - Modèle : C8 et C20, « Décidé par délégation du PO », et la limite d'un acte d'avant la reprise.
- **Précisé par le PM, à relire** : le constat d'un acte d'avant la reprise est refusé ; un constat sans
  suite répond 200 ; son motif n'est lu que par le syndic.
- **Relu** : FR-032 à FR-043, aucune phrase contraire à la règle.
- **Contrôles** : les cinq cas et l'exemple recalculés à part, égalité C19 comprise, sans écart.
  `bash harness/ci.sh` est **rouge** : le gate partage encore une charge d'un exercice clos. C'est sa seule
  erreur. L'Architecte doit suivre.
- **Pas fait** : le gate, l'architecture, les ADR, la sécurité, la matrice et les stories suivent.

## Passe 16 : quatre réponses sur la vente, la reprise et la relance

- **Autorisé par** : la mission du coordinateur, qui ouvre par exception C8 et S5 du modèle, et une ligne de
  l'architecture § 4. Décidé par délégation du PO.
- **Fait** :
  - C8, FR-043, contrat et architecture § 4 : une assemblée inscrite après le constat, tenue entre le
    compromis et l'acte, fait refuser la confirmation. Le refus dit son jour.
  - C8, FR-016, FR-043 et contrat : sans reprise, l'ACP part de zéro. Une première reprise est refusée après
    une vente confirmée ou un exercice clos.
  - C13, FR-043 et contrat : une part de charge porte sa date.
  - S5 : l'exception de la relance, déjà dans FR-050. FR-050 ne change pas.
- **Précisé par le PM, à relire** : une part montre aussi la période de la charge, quand elle en a une.
- **Contrôles** : `bash harness/ci.sh` avant les commits. 191 égalités du contrat recalculées à part.
- **Pas fait** : les stories, la matrice et la sécurité suivent.

## Passe 17 : corriger une saisie ratée du démarrage

- **Autorisé par** : la mission du coordinateur, qui ouvre par exception des points du modèle : les « Proposé »
  de l'Analyste, et deux règles neuves en A1, A5 et S5. Décidé par délégation du PO.
- **Fait** :
  - Modèle : les « Proposé, pas encore accepté » deviennent « Décidé par délégation du PO ». Une pièce déposée
    à tort perd son contenu, et un nom mal écrit se corrige, par la commande du serveur.
  - PRD : premiers titulaires corrigés par un constat (FR-043), reprise exigée avant un transfert et avant une
    clôture (FR-016, FR-035), ordre des actes, notes de crédit (FR-031, FR-032), lots divisés et erreur de
    recopie (FR-012), inscriptions qui remplacent (FR-001, FR-030, FR-036), titre clos pour erreur (FR-004),
    gestes du serveur (FR-050), restauration (FR-045), annonces (FR-046). Limites en section 3.
  - Retiré : « sans reprise, l'ACP part de zéro », et le refus d'une première reprise.
  - Contrat : 80 routes, aucune neuve. Constat de correction, `corrige`, `remplace`, `erreur_de_saisie`,
    remboursement d'une personne remplacée, refus neufs avec leur exemple.
- **Précisé par le PM, à relire** :
  - une correction se fait dans son propre dossier, et son motif n'est lu que par le syndic ;
  - l'ACP garde son identifiant quand son inscription est corrigée ;
  - une pièce retirée reste dans la liste, sous le nom « pièce retirée », et l'ouvrir répond 404 ;
  - seules les deux personnes concernées sont prévenues d'une correction de titulaires.
- **Relu** : FR-008 à FR-016 et FR-031 à FR-046.
- **Contrôles** : les cas chiffrés et l'égalité C19 refaits à part, sans écart. 191 égalités du contrat aussi.
  Le gate `conception` est rouge : il exige encore deux exemples de la règle retirée. L'Architecte les enlève.
- **Pas fait** : l'architecture, les ADR, la sécurité, la matrice, les stories et le gate suivent.

## Passe 18 : constat, confirmation, titre de syndic, correction de l'acte de base

- **Autorisé par** : la mission du coordinateur, qui ouvre par exception des points du modèle. Décidé par
  délégation du PO.
- **Fait** :
  - Modèle : les « Proposé, pas encore accepté » de B2 et C8 deviennent « Décidé par délégation du PO ».
    Ajoutés : représentant d'une société syndic, syndic provisoire élu, titulaires oubliés, clôture pendant
    le délai.
  - PRD : qui constate ne confirme pas, et personnes du constat (FR-013, FR-043) ; quinze jours pour un
    nouveau titre de syndic (FR-004, FR-008, FR-035, FR-043) ; titulaires et erreur de saisie de l'acte de
    base (FR-012, FR-013) ; annonces (FR-046) ; orthographe d'un nom, sur pièce (FR-050).
  - Corrigé : deux phrases sur la vente sans syndic (section 3, FR-043), une sur le lot qui ne vient d'aucun
    autre (FR-012), une question au juriste (section 12).
  - Contrat : 80 routes, aucune neuve. Six refus, une demande d'exemple et une annonce.
- **Précisé par le PM, à relire** :
  - le refus du délai est un 403, comme le mandat échu, et dit le jour possible ;
  - ouvrir un dossier de vente n'est pas un constat ;
  - un ancien lot cité par un seul lot, au numéro neuf, est ce même lot ;
  - l'annonce de titulaires inscrits dit le lot et le jour, sans nom.
- **Dates relues** : les constats de juin 2027 conviennent. À revoir avec le gate : l'exemple
  `correction_avant_la_reprise`, daté du 29 décembre 2026. Les parcours n'ont pas de date.
- **Contrôles** : `bash harness/ci.sh` avant les commits.
- **Pas fait** : le gate, l'architecture, les ADR, la matrice, la sécurité, les parcours et les stories
  suivent.

## Passe 19 : préparer et confirmer, acte de base, fiches, code récent, restauration

- **Autorisé par** : la mission du coordinateur, qui ouvre par exception trois points du modèle, la table des
  gestes sensibles de securite.md et leur liste dans le gate. Décidé par délégation du PO.
- **Fait** :
  - Modèle : limite pour un PV d'avant l'inscription de l'ACP et pour le ROI (T10), décision réformée annoncée
    (A7), quinze jours après une restauration (S5).
  - PRD : FR-002, 003, 004, 006, 008, 011, 012, 013, 026, 034, 043, 045, 046 et 050, avec leurs tests.
  - Contrat : 80 routes, aucune neuve. Cinq refus, trois annonces, et un code récent sur quatre routes de plus.
  - Code récent : FR-003, le contrat, la table et le gate changent ensemble, treize routes au lieu de neuf.
  - Rosa, seconde administratrice fictive, entre dans les exemples du PRD.
- **Précisé par le PM, à relire** :
  - le ROI suit la même limite qu'un PV antérieur ;
  - Sofia, seule, inscrit d'abord le conseil, le commissaire et le comptable d'un PV antérieur, puis le syndic ;
  - un acte dont seule la date d'effet change ne demande pas une autre personne ;
  - une fiche d'avant le constat peut porter un courriel quand le constat n'en donne pas ;
  - l'annonce d'un mandataire dit le lot, la personne et le jour ; son courriel ne nomme personne ;
  - le contrat ne rend pas qui a écrit un brouillon d'acte : le refus le dit.
- **Contrôles** : `bash harness/ci.sh` avant les commits, vert.
- **Pas fait** : les parcours, la matrice, l'architecture, les ADR, le reste de la sécurité, la maquette et les
  stories suivent. Le gate n'exige pas encore les refus et les annonces neufs.
