# Epic 6 : L'ACP dure

Incrément 4. Les moments où tout se perd d'habitude.

### 6.1 : Vivre avec un mandat échu
- **En tant que** copropriétaire, **je veux** qu'un syndic échu garde le strict nécessaire, **afin que** l'ACP
  continue sans le laisser s'installer.
- **Exigences** : FR-008, SEC-003
- **Points d'API** : aucun nouveau
- **Après** : 5.11
- **Couches** : domain, application, écran · **Taille** : M
- **Critère** : Le lendemain de l'échéance, Bruno convoque, paie l'urgent avec un motif et transmet. Tout le reste
  lui est refusé.
- **Tests** :
  - `@happy` : mode restreint, copropriétaires prévenus, puis renouvellement.
  - `@negative` : paiement non urgent ; urgence sans motif.
  - `@edge` : échéance pendant une séance ouverte ; mandat échu dès la reprise.
  - `@security` : la délégation d'Anne s'éteint le même jour.

### 6.2 : Sortir d'une absence de syndic
- **En tant que** copropriétaire, **je veux** que l'ACP nomme un syndic elle-même, **afin de** ne pas rester
  bloquée.
- **Exigences** : FR-008, SEC-003
- **Points d'API** : aucun nouveau, ceux de l'assemblée
- **Après** : 6.1
- **Couches** : domain, application, écran · **Taille** : L
- **Critère** : Étant donné une ACP sans syndic, quand Paul convoque au nom du conseil, alors il tient la séance et
  dépose le PV qui nomme Claire.
- **Tests** :
  - `@happy` : Paul convoque, tient la séance, dépose le PV ; Sofia confirme Claire.
  - `@negative` : un autre objet que la nomination ; Nadia, qui n'a pas convoqué, ne note rien.
  - `@edge` : ni conseil, ni président connu, 200 quotités convoquent ; à 199, refus ; quorum manqué, seconde
    séance.
  - `@security` : aucun paiement ; Paul ne tient aucune autre assemblée, et plus rien une fois le PV transmis.

### 6.3 : Changer de syndic
- **En tant qu'**ACP, **je veux** que le nouveau syndic trouve tout, **afin que** rien ne se perde.
- **Exigences** : FR-042
- **Points d'API** : `GET /acps/{acp}/passations/{passation}`, `POST /acps/{acp}/passations/{passation}/remise`
- **Après** : 5.11
- **Couches** : toutes · **Taille** : L
- **Critère** : Quand le mandat de Bruno est clos, alors Claire voit toute l'histoire, ce qui manque et l'échéance
  de trente jours.
- **Tests** :
  - `@happy` : de Bruno à Claire ; Karim garde son accès.
  - `@negative` : remise déclarée complète avec une pièce obligatoire absente.
  - `@edge` : pas de successeur, le président de la dernière assemblée reçoit ; trente et unième jour.
  - `@security` : Bruno ne lit rien de ce qui suit son départ.

### 6.4 : Vendre un lot
- **En tant que** syndic, **je veux** répondre au notaire dans les délais, **afin que** la vente se passe bien.
- **Exigences** : FR-043
- **Points d'API** : `POST /acps/{acp}/ventes`, `GET /acps/{acp}/ventes/{vente}`, `POST /acps/{acp}/ventes/{vente}/transfert`
- **Après** : 5.11
- **Couches** : toutes · **Taille** : L
- **Critère** : Après l'acte, le roulement est remboursé à Nadia et appelé chez l'acheteur. La réserve ne bouge pas.
- **Tests** :
  - `@happy` : vente du lot A2, dossier, puis transfert.
  - `@negative` : transfert sans date d'acte.
  - `@edge` : charge à cheval, partagée au jour près et au centime ; appel voté entre le compromis et l'acte ;
    décès au lieu d'une vente.
  - `@security` : Nadia perd son titre à la date de l'acte ; l'acheteur ne voit rien avant.

### 6.5 : Ouvrir un dossier au notaire
- **En tant que** notaire, **je veux** un lien vers le dossier, **afin de** préparer l'acte sans compte.
- **Exigences** : FR-043, FR-015, SEC-013
- **Points d'API** : `POST /acps/{acp}/ventes/{vente}/lien`, `DELETE /acps/{acp}/ventes/{vente}/lien`, `GET /liens/{jeton}`
- **Après** : 6.4
- **Couches** : toutes · **Taille** : M
- **Critère** : Quand le notaire ouvre le lien, alors il voit ce dossier seul, et l'ouverture est inscrite.
- **Tests** :
  - `@happy` : lien créé, ouvert, retiré.
  - `@negative` : lien expiré ou retiré, même réponse que pour un lien inconnu.
  - `@edge` : nouveau lien, l'ancien s'éteint.
  - `@security` : jeton deviné ou modifié ; aucune autre donnée de l'ACP ; jeton absent des journaux.

### 6.6 : Lire l'ACP à une date passée
- **En tant que** membre du conseil, **je veux** voir l'ACP telle qu'elle était, **afin de** comprendre une
  décision ancienne.
- **Exigences** : FR-044
- **Points d'API** : aucun nouveau, les lectures acceptent une date
- **Après** : 6.3, 2.3
- **Couches** : application, adapter, écran · **Taille** : M
- **Critère** : À la date de l'assemblée, Paul voit les lots, les titulaires et les titres de ce jour, et les
  corrections faites depuis sont signalées.
- **Tests** :
  - `@happy` : état du 12 mars.
  - `@negative` : date future.
  - `@edge` : avant l'inscription ; jour d'un changement de syndic.
  - `@security` : la lecture passée suit les droits d'aujourd'hui.

### 6.7 : Montrer que l'ACP dure
- **En tant que** PO, **je veux** voir les flux 5, 6 et 7 en entier, **afin de** juger la 0.1.0.
- **Exigences** : FR-004, FR-006, FR-008, FR-021, FR-042, FR-043
- **Points d'API** : aucun
- **Après** : 6.2, 6.5, 6.6
- **Couches** : écran, tests · **Taille** : M
- **Critère** : Les Tilleuls changent de syndic sans perdre une donnée, et les sept flux passent.
- **Tests** :
  - `@happy` : les flux 5, 6 et 7 filmés, avec un compte par rôle.
  - `@negative` : chaque règle du modèle visée par la 0.1.0 a son parcours, sinon la release est refusée.
  - `@edge` : une sauvegarde restaurée rend la même ACP et une chaîne intacte.
  - `@security` : les 18 exigences SEC ont leur test ; revue par un agent neuf, sans contexte.
- **Attention** : publier la 0.1.0 reste une décision du PO.
