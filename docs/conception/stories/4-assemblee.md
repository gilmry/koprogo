# Epic 4 : Assemblée

Incrément 2. Avant de l'ouvrir : trois entretiens. Avant de le fermer : l'avis d'un juriste.

### 4.1 : Composer l'ordre du jour
- **En tant que** syndic, **je veux** composer l'ordre du jour, **afin que** chaque point porte la bonne majorité.
- **Exigences** : FR-020, SEC-010
- **Points d'API** : `POST /acps/{acp}/assemblees`, `GET /acps/{acp}/assemblees`, `GET /acps/{acp}/assemblees/{assemblee}`, `POST /acps/{acp}/assemblees/{assemblee}/points`
- **Après** : 3.5
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné « Refaire la toiture », de nature « travaux aux parties communes », alors le produit
  affiche deux tiers, et personne ne peut le changer.
- **Tests** :
  - `@happy` : assemblée ordinaire avec ses points obligatoires, toiture, nomination du syndic.
  - `@negative` : point sans nature ; point ajouté après la convocation.
  - `@edge` : chaque nature de la liste fermée donne sa majorité ; période du ROI proche, le syndic est
    prévenu.
  - `@security` : une majorité envoyée par l'écran est refusée ; un comptable ne compose rien.

### 4.2 : Proposer un point
- **En tant que** copropriétaire, **je veux** proposer un point, **afin que** l'assemblée en parle.
- **Exigences** : FR-020
- **Points d'API** : `POST /acps/{acp}/propositions`
- **Après** : 4.1
- **Couches** : toutes · **Taille** : S
- **Critère** : Étant donné une proposition de Nadia reçue trop tard, alors elle passe à l'assemblée suivante et
  Nadia le sait.
- **Tests** :
  - `@happy` : proposition reçue à temps, inscrite.
  - `@negative` : proposition sans texte.
  - `@edge` : exactement trois semaines avant la période.
  - `@security` : Paul propose comme copropriétaire, pas sous son titre de membre du conseil.

### 4.3 : Demander une assemblée
- **En tant que** copropriétaire, **je veux** demander une assemblée avec d'autres, **afin de** ne pas dépendre
  du syndic.
- **Exigences** : FR-025
- **Points d'API** : `POST /acps/{acp}/requetes`
- **Après** : 4.4
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné une requête de Nadia et Paul restée trente jours sans convocation, alors Nadia peut
  convoquer.
- **Tests** :
  - `@happy` : requête, puis convocation par le syndic.
  - `@negative` : 160 quotités seulement.
  - `@edge` : exactement 200 ; trentième jour, puis trente et unième.
  - `@security` : un non-signataire ne convoque pas.

### 4.4 : Convoquer
- **En tant que** syndic, **je veux** convoquer dans les formes, **afin que** l'assemblée soit valable.
- **Exigences** : FR-021
- **Points d'API** : `PUT /acps/{acp}/accord-courriel`, `POST /acps/{acp}/assemblees/{assemblee}/convocation`
- **Après** : 4.1
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné Nadia qui a accepté le courriel et Omar non, alors elle le reçoit et le recommandé
  d'Omar est prêt à poster.
- **Tests** :
  - `@happy` : envoi vingt jours avant ; affiche pour les occupants prête.
  - `@negative` : quatorze jours avant, sans urgence.
  - `@edge` : exactement quinze jours ; urgence motivée ; courriel refusé, le papier est proposé ; lot en
    indivision, son mandataire est convoqué.
  - `@security` : un comptable ne convoque pas ; aucune adresse d'un autre n'est visible.

### 4.5 : Ouvrir la séance
- **En tant que** secrétaire de séance, **je veux** que présents et procurations soient notés, **afin de** savoir
  si l'assemblée peut délibérer.
- **Exigences** : FR-022
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/ouverture`
- **Après** : 4.4
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné Bruno, Lin et Nadia seuls, avec 540 quotités mais trois têtes sur six, alors le
  quorum est manqué.
- **Tests** :
  - `@happy` : quatre sur six et 660 quotités ; Le Parc, atteint par trois quarts.
  - `@negative` : quatrième procuration au-delà de 10 % des voix ; le syndic reçoit une procuration.
  - `@edge` : exactement la moitié des têtes ; exactement 750 quotités ; quotités du jour de la séance ;
    procuration notariée durable.
  - `@security` : une présence ne change plus après l'ouverture sans acte correctif.

### 4.6 : Noter un départ, tenir une seconde séance
- **En tant que** secrétaire de séance, **je veux** noter un départ, **afin que** la majorité reste juste.
- **Exigences** : FR-022, FR-023
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/departs`
- **Après** : 4.5, 4.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Omar part entre deux votes, alors le quorum reste acquis et le second vote se compte sans lui.
- **Tests** :
  - `@happy` : un départ ; quorum manqué, puis seconde séance qui délibère sans quorum.
  - `@negative` : seconde séance quatorze jours après.
  - `@edge` : exactement quinze jours ; une procuration vaut pour la seconde séance ; départ du mandataire de
    trois absents.
  - `@security` : un vote déjà noté ne change pas après un départ.

### 4.7 : Voter
- **En tant que** copropriétaire, **je veux** que mon vote compte pour ma quote-part, **afin que** la décision
  soit juste.
- **Exigences** : FR-023, SEC-010
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote`
- **Après** : 4.5
- **Couches** : toutes · **Taille** : L
- **Critère** : Étant donné la toiture, 440 voix pour et 220 contre, alors elle est adoptée aux deux tiers.
- **Tests** :
  - `@happy` : majorité absolue, deux tiers, quatre cinquièmes.
  - `@negative` : point absent de l'ordre du jour ; vote d'un lot suspendu.
  - `@edge` : égalité refusée ; 439 contre 221 ; aucune voix émise ; abstentions ignorées.
  - `@security` : Bruno ne vote pas sur son contrat ; un lot ne vote pas deux fois.

### 4.8 : Compter les votes particuliers
- **En tant que** petit copropriétaire, **je veux** que la loi me protège du plus gros, **afin que** ma voix compte.
- **Exigences** : FR-023
- **Points d'API** : aucun nouveau, celui de 4.7
- **Après** : 4.7, 2.6
- **Couches** : domain, écran · **Taille** : M
- **Critère** : Étant donné le promoteur du Parc, 800 voix contre 120 aux autres présents, alors il vote pour 120.
- **Tests** :
  - `@happy` : plafonnement ; vote réservé aux lots qui paient l'ascenseur ; unanimité de tous.
  - `@negative` : unanimité des seuls présents pour changer les quotités.
  - `@edge` : promoteur seul présent, zéro voix ; unanimité manquée par absence, seconde séance après trente
    jours.
  - `@security` : le plafond s'applique aussi aux voix reçues par procuration.

### 4.9 : Rédiger et transmettre le PV
- **En tant que** syndic, **je veux** un PV tiré des votes, **afin qu'**il soit exact.
- **Exigences** : FR-024
- **Points d'API** : `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal`, `POST /acps/{acp}/assemblees/{assemblee}/proces-verbal/signature`
- **Après** : 4.7
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand le PV signé est déposé, alors les décisions entrent au registre et partent à tous.
- **Tests** :
  - `@happy` : PV complet, imprimé, signé, transmis.
  - `@negative` : validation sans la pièce signée.
  - `@edge` : trentième jour, puis alerte ; copropriétaire parti avant la fin.
  - `@security` : un PV validé ne se modifie pas, même par le syndic.
- **Note** : une nomination votée prépare le titre, que Sofia confirme.

### 4.10 : Tenir le registre et suivre un recours
- **En tant que** copropriétaire, **je veux** lire les décisions et leur délai de recours, **afin d'**agir à temps.
- **Exigences** : FR-026, FR-041
- **Points d'API** : `GET /acps/{acp}/decisions`, `POST /acps/{acp}/jugements`
- **Après** : 4.9
- **Couches** : toutes · **Taille** : M
- **Critère** : Étant donné un jugement qui annule une décision, alors elle reste lisible, marquée annulée.
- **Tests** :
  - `@happy` : registre imprimé avec l'empreinte ; jugement inscrit.
  - `@negative` : jugement sans pièce.
  - `@edge` : assemblée du 31 octobre, délai au 28 ou 29 février.
  - `@security` : une décision annulée ne fonde plus aucun acte nouveau.

### 4.11 : Suivre un litige
- **En tant que** copropriétaire, **je veux** savoir si l'ACP est en procès, **afin de** connaître le risque.
- **Exigences** : FR-027
- **Points d'API** : `POST /acps/{acp}/litiges`, `GET /acps/{acp}/litiges`
- **Après** : 4.10
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand Bruno inscrit une action, alors les copropriétaires sont prévenus.
- **Tests** :
  - `@happy` : action inscrite, puis jugement.
  - `@negative` : action sans pièce.
  - `@edge` : Nadia gagne en partie, elle n'est pas dispensée des frais.
  - `@security` : la correspondance avec l'avocat reste cachée à la partie adverse, même copropriétaire.
- **Note** : l'effet sur les frais se prouve en 5.3.

### 4.12 : Montrer que l'ACP décide
- **En tant que** PO, **je veux** voir les flux 2 et 3 en entier, **afin de** juger l'incrément 2.
- **Exigences** : FR-020, FR-021, FR-022, FR-023, FR-024
- **Points d'API** : aucun
- **Après** : 4.2, 4.3, 4.6, 4.8, 4.11
- **Couches** : écran, tests · **Taille** : M
- **Critère** : Quand Bruno tient l'assemblée des Tilleuls, alors Nadia lit la décision et son délai de recours.
- **Tests** :
  - `@happy` : une assemblée entière, filmée, avec un compte par rôle.
  - `@negative` : quorum manqué, puis seconde séance.
  - `@edge` : séance tenue sur un écran de 360 px, connexion coupée puis reprise sans vote perdu.
  - `@security` : Karim, comptable externe, n'atteint aucune page de séance.
- **Attention** : l'incrément se ferme avec l'avis écrit d'un juriste sur le quorum, les majorités et le PV.
