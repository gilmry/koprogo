# Protection des données de KoproGo 0.1.0

**État** : projet du DPO, le 2026-12-27. Tout choix écrit ici est **décidé par délégation du PO, à valider par un délégué
qualifié**. Ce texte n'est pas un avis juridique. Aucun code n'existe : les mesures citées sont prévues, aucune n'est prouvée.

**Règle** : tant que l'ASBL n'a pas répondu aux questions du [§ 9](#9-questions-à-lasbl) et du groupe C du
[modèle, § 13](../domaine/modele-de-domaine.md#13-questions-de-droit), aucune donnée réelle n'entre dans KoproGo.

Que l'ASBL existe déjà en droit est **à confirmer**. Sans personne morale, nul ne peut signer les contrats du § 2.

## En bref

| Question | Réponse proposée |
|---|---|
| Qui est responsable ? | Chaque ACP, pour ses propres données. L'ASBL, pour les comptes, la fiche commune à plusieurs ACP et la sécurité du service |
| Faut-il une analyse d'impact ? | Aucune liste ne l'impose. Un critère de risque est rempli, trois le sont en partie. On la fait, par prudence : projet au [§ 3](#3-analyse-dimpact) |
| Qui informe les personnes ? | Personne aujourd'hui. Il faut une page lisible sans compte, une phrase dans le premier courriel, et la même feuille sur papier |
| Les droits sont-ils tenus ? | Rectification : oui. Accès et effacement : en partie. Limitation et opposition : non. Portabilité : presque sans objet |
| Le refus d'effacer le syndic sortant tient-il ? | Oui au début. Pas sans limite de temps |

## 1. Registre des traitements

Le registre est un devoir du responsable et du sous-traitant (article 30, §§ 1 et 2). L'exception des moins de 250 employés ne joue pas : ces
traitements ne sont pas occasionnels (article 30, § 5) [1]. Chaque ACP doit donc avoir le sien. **Proposé** : l'ASBL leur remet celui-ci,
déjà rempli, et tient le sien.

**À lire ainsi** :

- **Base** : proposée, à valider. « 6.1.c » : obligation légale. « 6.1.f » : intérêt légitime. Ce sont les points de l'article 6, § 1 [1].
- **Durée** : « écrit » si le modèle ou l'architecture la fixe. « proposé » si elle vient d'ici. Les sources sont au [§ 6](#6-durées-de-garde).
- **Où** : la base, le stockage et le coffre sont chez Sluis. Le détail de ce qui est chiffré est dans
  l'[architecture, § 9](architecture.md#9-données-et-flux).
- **Mesures** : les [exigences SEC](architecture.md#10-menaces). SEC-001, 003, 005, 015, 016, 022, 024, 025, 028 et 030 valent pour tous.
- **Hors de l'Union** : aucun transfert prévu. Voir le [§ 7](#7-partages-et-transferts).

### Données de chaque ACP

| N° | Finalité | Personnes | Données | Base proposée | Destinataires | Durée | Mesures propres |
|---|---|---|---|---|---|---|---|
| TR-01 | Savoir qui a un droit ou un mandat dans l'ACP, et tenir la liste des participants (FR-002, 004, 006, 013) | copropriétaires, usufruitiers, mandataires de lot, syndic, délégués, conseil, commissaire, comptable externe | nom, adresse, lots, quotités, titres et dates, pièce qui prouve | 6.1.c : 3.89 § 5, 14° [2]. Pour un délégué ou un contrôleur : 6.1.f | qui a un titre dans l'ACP, selon la [matrice](matrice-des-roles.md) ; administratrice, pour ce qu'elle inscrit | la vie du titre, puis § 6 | 002, 014, 020 |
| TR-02 | Donner la liste des participants (FR-015) | copropriétaires | nom, adresse, quotité, lots. Ni courriel, ni téléphone | 6.1.c : 3.89 § 5, 14° [2] | copropriétaire qui demande ; notaire, par le syndic | trace de la demande : § 6 | 001, 007 |
| TR-03 | Convoquer (FR-021, FR-008) | participants | adresse, ou courriel avec accord écrit ; preuve d'envoi | 6.1.c : 3.87 § 3 [2]. L'accord pour le courriel est celui de cette loi, pas un consentement du RGPD | relais de courriel ; poste | comme le PV | 020, 027 |
| TR-04 | Tenir l'assemblée et rédiger le PV (FR-020 à 026) | participants, mandataires d'un jour | présences, procurations, votes, noms des votes contre et des abstentions, signatures | 6.1.c : 3.87 §§ 10 et 12 [2] | copropriétaires ; **tout intéressé**, pour le registre des décisions tenu au siège (3.93 § 4) [2] | PV : vie de l'ACP. Vote de chacun : § 6 | 023 |
| TR-05 | Tenir les comptes, répartir, appeler, encaisser, rembourser (FR-030 à 035) | copropriétaires, anciens copropriétaires, payeurs | parts, dettes, paiements, IBAN d'une personne remboursée | 6.1.c : 3.89 § 5, 3° et 15° [2] | chacun pour sa part ; syndic, conseil, commissaire, comptable externe | sept ans, § 6 | 009, 019 |
| TR-06 | Suivre contrats et fournisseurs (FR-032, FR-036) | fournisseurs personnes physiques | nom, numéro d'entreprise, IBAN | 6.1.c : 3.89 § 5, 12° et 15° [2] ; 6.1.f pour le reste | syndic, conseil, commissaire, comptable externe | sept ans, § 6 | 011 |
| TR-07 | Garder les pièces (FR-040) | toute personne nommée dans une pièce | ce que la pièce contient. KoproGo ne lit pas le fond | celle du traitement que la pièce sert | selon la nature de la pièce | § 6 | 007, 012 |
| TR-08 | Suivre les litiges et les jugements (FR-026, FR-027) | parties, copropriétaires | nom, objet, montant, décision | 6.1.c : informer des actions (3.92 § 1er) [2] ; 6.1.f pour se défendre | copropriétaires, sauf la partie adverse | jusqu'à la fin du litige, puis § 6 | 001 |
| TR-09 | Remettre le dossier d'une vente (FR-043) | vendeur, acheteur, copropriétaires nommés dans les PV | dettes du vendeur, PV, décomptes, coordonnées de l'acheteur | 6.1.c : 3.94 [2] | notaire, par lien signé | lien : trente jours au plus, écrit. Dossier : § 6 | 013 |
| TR-10 | Passer le dossier d'un syndic à l'autre (FR-042) | syndics, toute personne du dossier | tout le dossier de gestion | 6.1.c : 3.89 § 5, 7° [2] | syndic suivant, ou président de la dernière assemblée | lecture : 90 jours, écrit | 003 |
| TR-11 | Prévenir de ce qui change (FR-046) | copropriétaires, personne visée | annonce, courriel d'envoi | 6.1.f : chacun peut réagir ; 6.1.c quand la loi impose d'informer | personnes prévenues ; relais de courriel | **aucune écrite**, § 6 | 027 |
| TR-12 | Prouver l'histoire des actes (FR-041) | auteurs des actes | identifiant, titre, date, empreinte. Ni nom, ni texte | 6.1.f : preuve en cas de litige | qui a un titre | vie de l'ACP | 007, 008 |

### Données du service

| N° | Finalité | Personnes | Données | Base proposée | Destinataires | Durée | Mesures propres |
|---|---|---|---|---|---|---|---|
| TR-20 | Ouvrir et protéger un compte (FR-002, FR-003) | toute personne avec un courriel | courriel, téléphone facultatif, empreinte du mot de passe, second facteur, session, appareils reconnus, compteurs d'échecs | 6.1.f : donner accès à ses données de façon sûre | relais de courriel | écrit : session 12 heures ; oubli de mot de passe 1 heure ; compteurs 15 minutes ; courriel jamais confirmé 90 jours | 004, 006, 018, 020 |
| TR-21 | Garder une seule fiche par personne, commune à ses ACP (A5) | toute personne inscrite | nom, adresse, courriel, téléphone ; commune, entre homonymes | 6.1.f : pas de double, pas de confusion | administratrice, par une recherche tracée | tant qu'un titre existe, puis § 6 | 020 |
| TR-22 | Dépanner une ACP (FR-007) | personnes de l'ACP | lecture seule, pour un temps, avec motif annoncé | 6.1.f : rendre le service | administratrice qui dépanne | trace : § 6 | 014, 027 |
| TR-23 | Tracer les gestes sur les fiches et sur le serveur (S5) | personne visée, auteur du geste | identifiants, geste, moment, motif libre | 6.1.f, et 6.1.c pour la sécurité (article 32) [1] | exploitant seul | cinq ans, écrit | 007, 015 |
| TR-24 | Exploiter, sauvegarder, restaurer | toutes | toutes, en grande partie chiffrées | 6.1.c : article 32, § 1 [1] | Sluis | **aucune écrite**, § 6 | 024 |
| TR-25 | Répondre aux demandes de droits (FR-045) | qui demande | demande, réponse, motif du refus | 6.1.c : article 12 [1] | aucun | proposé : trois ans après la réponse, durée choisie, sans source | 018 |

### Données sensibles

Le modèle ne demande aucune donnée de santé, date de naissance ni numéro national. Mais une pièce ou un texte libre peut en contenir. C'est le cas d'un
acte de vente, d'un certificat ou d'un jugement.

- Une donnée de santé demande une exception de l'article 9 [1] et la liste des personnes qui y accèdent (loi du 30 juillet 2018, article 9) [3].
- Une donnée sur une condamnation n'est permise que dans des cas limités, dont la gestion de ses propres litiges (même loi, article 10) [3].
- **Proposé** : l'écran de dépôt dit de masquer ce qui n'est pas utile, surtout le numéro national, la santé et l'état civil. Dans l'affaire jugée par
  l'Autorité, l'acte envoyé à tous montrait justement ces données [4].

## 2. Qui est responsable

Le responsable décide pourquoi et comment on traite. Le sous-traitant traite pour son compte (article 4, 7° et 8°) [1].

**Ce que dit l'Autorité.** Dans sa décision 43/2026, elle tient l'ACP pour responsable et non le syndic, qui exécute (points 12 à 14) [4]. Elle classe donc
la plainte. Sa réponse vaut pour ce cas, où l'assemblée avait décidé et où le syndic n'avait pas agi de son chef.

### Options et recommandation

| Partie | Options | Recommandation | Reste à trancher |
|---|---|---|---|
| ACP | responsable ; responsable conjointe avec l'ASBL | **responsable** de TR-01 à TR-12 | qui la représente quand elle n'a pas de syndic |
| Syndic | sous-traitant ; responsable | **sous-traitant** quand il exécute la loi et l'assemblée. **Responsable** s'il use des données pour son propre but | un syndic professionnel : ses devoirs propres. Un syndic bénévole : même règle, à dire simplement |
| ASBL | sous-traitante de tout ; responsable conjointe ; responsable d'une part | **sous-traitante** de chaque ACP pour TR-01 à TR-12. **Responsable** de TR-20 à TR-25 | responsable seule ou conjointe pour la fiche commune (TR-21) |
| Sluis | sous-traitant ; simple fournisseur | **sous-traitant**. De l'ASBL pour TR-20 à TR-25. Sous-traitant ultérieur pour le reste | le contrat, et l'accord écrit de chaque ACP |
| Relais de courriel | sous-traitant ultérieur | **oui** | son nom et son pays, à dire aux ACP |
| Kongruenz | sous-traitant ; aucun rôle | **aucun rôle**. C'est une bibliothèque de code dans KoproGo. Aucune donnée ne lui parvient | à revoir le jour où un service Kongruenz reçoit quoi que ce soit |
| Notaire | sous-traitant ; responsable | **responsable** de son propre dossier | rien |
| Comptable externe, commissaire | sous-traitant ; responsable ; personne agissant pour l'ACP | **au cas par cas**, selon la mission votée | le contrat de mission |

**Pourquoi l'ASBL n'est pas seulement sous-traitante.** La fiche sert à plusieurs ACP à la fois. Aucune ACP ne peut décider seule de sa durée, ni de
qui la cherche. C'est l'ASBL qui le fixe. Or la durée, les personnes et les accès sont des moyens essentiels, réservés au responsable (lignes directrices
07/2020, point 40) [5]. Un sous-traitant qui les fixe devient responsable (article 28, § 10) [1]. Les mêmes lignes disent qu'un outil commun, créé par l'un et
utilisé par d'autres, **peut** mener à une responsabilité conjointe (point 65) [5]. D'où la question laissée ouverte.

**La décision est à une personne** : l'ASBL, avec un délégué qualifié. En attendant, on prépare le cas le plus exigeant.

### Ce qu'il faut signer avant toute donnée réelle

1. **ACP et ASBL** : un contrat de sous-traitance avec les points a à h de l'article 28, § 3 [1]. Qui le signe pour l'ACP, et s'il faut un vote, est à trancher.
2. **ASBL et Sluis** : les mêmes devoirs (article 28, § 4) [1].
3. **Autorisation de l'ACP** pour Sluis et le relais de courriel, et le droit de s'opposer à un changement (article 28, § 2) [1].
4. **ACP et syndic** : une clause dans le contrat de syndic.
5. **Accord entre responsables conjoints**, si la fiche commune l'est, et ses grandes lignes dites aux personnes (article 26) [1].

**Délégué à la protection des données.** L'article 37, § 1 l'impose dans trois cas : autorité publique, suivi régulier à grande échelle, données
sensibles à grande échelle [1]. Une petite ACP n'y est pas. L'ASBL non plus, à première vue. **Recommandé** : l'ASBL désigne au moins une personne de
contact, et fait valider ce document par un délégué qualifié.

## 3. Analyse d'impact

### Faut-il en faire une ?

| Test | Résultat |
|---|---|
| Article 35, § 3 [1] : profilage qui décide, données sensibles à grande échelle, surveillance d'un lieu public | aucun des trois |
| Liste belge, décision 01/2019, huit cas [6] | aucun. Le plus proche est le cinquième : données très personnelles échangées de façon systématique entre responsables. La fiche commune porte un nom et des coordonnées, pas une donnée de cette sorte. Les dettes et les votes restent dans leur ACP |
| Neuf critères repris par l'Autorité [7] | un rempli, trois en partie |

| Critère | Rempli ? | Pourquoi |
|---|---|---|
| 1. Évaluer ou noter | non | aucun score |
| 2. Décision automatique | non | le calcul d'une part suit l'acte de base, et une personne valide |
| 3. Surveillance | non | les traces visent la sécurité |
| 4. Donnée très personnelle | **oui** | dettes, IBAN, litiges, votes. Leur fuite peut nuire à la vie de tous les jours |
| 5. Grande échelle | non pour une ACP ; à revoir pour l'ASBL | dépend du nombre d'ACP |
| 6. Croisement | en partie | une fiche commune, et une vue de ses échéances dans toutes ses ACP, pour soi seul |
| 7. Personnes vulnérables | en partie | personnes âgées ou sans courriel. Elles ne choisissent pas d'être inscrites |
| 8. Technique nouvelle | non | chaîne signée et chiffrement sont connus |
| 9. Empêche un droit | en partie | un effacement peut être refusé |

Selon le guide, deux critères suffisent dans la plupart des cas, et un seul parfois [7]. Le compte est donc à la limite.

**Conclusion proposée** : oui, on la fait. Une seule analyse vaut pour toutes les ACP, car leurs traitements se ressemblent (article 35, § 1) [1]. Elle
coûte peu et ne pas la faire demanderait aussi une raison écrite [7]. Que la loi impose le traitement n'en dispense pas (loi du 30 juillet 2018, article
23) [3]. Le responsable la signe : l'ACP. L'ASBL la prépare et l'aide (article 28, § 3, f) [1].

### Projet d'analyse

**Description** : les traitements du § 1, et les flux de l'[architecture, § 9](architecture.md#9-données-et-flux).

**Nécessité et mesure** :

| Point | Constat |
|---|---|
| But | chaque traitement sert un devoir de l'ACP ou la sécurité. Ni publicité, ni mesure d'audience, ni intelligence artificielle |
| Le moins possible | ni date de naissance, ni numéro national. Courriel et téléphone absents de la liste des participants |
| Exact | chacun corrige ses coordonnées ; les autres sont corrigés à leur demande |
| Durée | **insuffisant** : plusieurs durées manquent (§ 6) |
| Information | **insuffisant** : rien n'est prévu (§ 4) |
| Droits | **insuffisant** en partie (§ 5) |

**Risques pour les personnes** (gravité et chance : estimées par le DPO, sans mesure) :

| N° | Risque | Gravité | Chance sans mesure | Ce qui le réduit | Risque restant |
|---|---|---|---|---|---|
| RI-1 | Un voisin ou un étranger lit mes dettes ou mes votes | forte | forte | SEC-001, 003, 023 | faible, si les tests le prouvent |
| RI-2 | Mon compte est volé | forte | moyenne | SEC-004, 005, 018, 020 | faible à moyen : second facteur facultatif pour un simple copropriétaire |
| RI-3 | L'exploitant ou l'administratrice abuse de son accès | forte | faible | SEC-014, 015, 027 ; dépannage annoncé ; contrat et secret | **moyen** : une limite connue et écrite (S5), à dire aux personnes |
| RI-4 | Une fuite chez Sluis ou au relais | forte | faible | chiffrement, SEC-024, 025, 030 ; courriels sans montant ni IBAN | moyen, tant que les contrats manquent |
| RI-5 | Une pièce montre trop : numéro national, santé, état civil | forte | forte | retrait d'une pièce par la commande ; avis à l'écran, **à ajouter** | **moyen** : personne ne relit les pièces |
| RI-6 | Mes données restent sans fin | moyenne | forte | effacement à la demande | **élevé** tant que les durées du § 6 manquent |
| RI-7 | Je ne sais pas qu'on me traite, ni comment me plaindre | moyenne | certaine | **rien aujourd'hui** ; § 4 | **élevé** tant que le § 4 n'est pas fait |
| RI-8 | Un refus d'effacer dure sans limite | moyenne | faible | § 6, « Le syndic sortant » | moyen tant que la limite manque |
| RI-9 | Je perds l'accès à mes données : panne, perte de clé | moyenne | faible | SEC-024, essai de restauration | faible |
| RI-10 | Une adresse donnée à un copropriétaire sert à me nuire | forte | faible | la demande est tracée et je la vois | moyen : la loi impose de la donner |

**Avis du DPO** : ne pas ouvrir à des données réelles aujourd'hui. Avec les durées, l'information et les contrats, RI-6 à RI-8 descendent. Si un risque restait
élevé, il faudrait consulter l'Autorité avant (article 36, § 1) [1] : huit semaines au plus, six de plus si c'est complexe (§ 2).

**À faire avant de signer** : l'avis de quelques copropriétaires du pilote (article 35, § 9) [1] ; la relecture par un délégué qualifié. **À revoir** : à chaque nouveau
flux, au changement d'hébergeur, et quand le nombre d'ACP change d'échelle.

## 4. Informer les personnes

### Ce que la loi demande

- Donnée reçue de la personne : l'informer à ce moment-là (article 13) [1].
- Donnée reçue d'un autre, comme le syndic : l'informer dans un délai raisonnable, **un mois au plus**, ou au premier message envoyé, ou à la première
  communication à un autre, si c'est plus tôt (article 14, § 3) [1].
- Presque tout le monde est dans le second cas : l'administratrice inscrit d'après une pièce remise par le syndic.

### Ce qui est proposé

| Moment | Support | Pour qui | Qui le fait |
|---|---|---|---|
| Premier courriel, celui du lien d'activation | deux phrases et l'adresse de la page | qui a un courriel | KoproGo |
| À tout moment | une page fixe, lisible sans compte, liée au bas de chaque écran | tout le monde | KoproGo |
| Après la connexion | dans « Mes données » : le nom de chaque ACP responsable, et le lien vers la page | qui a un compte | KoproGo |
| Premier envoi papier, un mois au plus après l'inscription | la même page, imprimée, avec le nom de l'ACP et du syndic | Omar et toute personne sans courriel | l'ACP, par son syndic |
| Bon de commande, contrat ou premier échange | une ligne et l'adresse de la page | fournisseur personne physique | l'ACP, par son syndic |
| Partie adverse, mandataire d'un jour | au cas par cas : la personne le sait déjà, ou l'informer nuirait au but (article 14, § 5) | eux | l'ACP |

**Ce que cela demande au produit** : un écran fixe, deux phrases dans un courriel et une version à imprimer. **Une petite story**, sans donnée nouvelle. Aucun
accord n'est à cocher : on informe, on ne demande pas un consentement.

### Texte proposé

Les crochets se remplissent quand l'ASBL a répondu. Le texte porte une date et un numéro de version.

> **Vos données dans KoproGo**
>
> **Qui en est responsable.** Votre association de copropriétaires (ACP), pour la gestion de votre immeuble. Son nom et son syndic sont dans « Mes données »,
> ou sur la feuille reçue. L'ASBL [nom, adresse, contact], pour votre compte, votre fiche et la sécurité du service.
>
> **D'où viennent vos données.** De vous, de votre syndic, ou d'une pièce comme un acte de vente.
>
> **Lesquelles.** Votre nom, votre adresse, votre courriel et votre téléphone si vous les donnez. Vos lots, vos titres, vos présences, vos votes, vos parts, vos paiements. Les pièces qui vous citent.
>
> **Pourquoi.** Pour gérer l'immeuble comme la loi l'impose : liste des copropriétaires, assemblées, comptes, vente d'un lot (Code civil, articles 3.87, 3.89 et 3.94). Pour protéger votre compte, vous prévenir et garder une preuve des actes. C'est
> l'intérêt légitime de l'ACP et de l'ASBL.
>
> **Est-ce obligatoire ?** Votre nom et votre adresse, oui : la loi demande au syndic de les tenir à jour, et à vous de signaler un changement. Votre courriel et votre téléphone, non. Sans courriel, tout arrive sur papier.
>
> **Qui les reçoit.** Le syndic, et les autres personnes qui ont un titre dans l'ACP, chacune pour ce qu'elle a le droit de lire. Tout copropriétaire peut demander votre nom, votre adresse, vos lots et vos quotités : la loi le permet, et vous voyez qui l'a fait. Le notaire, lors d'une vente. Le procès-verbal nomme ceux qui votent contre ou s'abstiennent, et toute personne intéressée peut
> consulter le registre des décisions.
>
> **Qui nous aide.** Sluis, qui héberge KoproGo, et [nom], qui envoie les courriels. La personne qui exploite le serveur peut techniquement lire ce qu'il
> affiche. Un contrat le lui interdit hors de son travail.
>
> **Où.** Dans l'Union européenne [à confirmer].
>
> **Combien de temps.** [Durées du § 6, une fois validées.]
>
> **Décision automatique.** Aucune. KoproGo calcule, une personne valide.
>
> **Vos droits.** Lire vos données, les corriger, demander leur effacement, demander d'en limiter l'usage, vous opposer à ce qui repose sur un intérêt légitime. Dans KoproGo : « Mes données ». Sans compte : écrivez à votre syndic ou à [contact]. Réponse sous un mois. La loi impose parfois de
> garder une donnée : on vous dit alors laquelle et pourquoi.
>
> **Vous plaindre.** Auprès de l'Autorité de protection des données, autoriteprotectiondonnees.be, ou devant un juge.

Phrases du courriel : « Votre syndic vous a inscrit dans KoproGo, l'outil de votre copropriété. Vos données, leur usage et vos droits : [adresse]. »

**À vérifier avant usage** : la phrase « Un contrat le lui interdit » n'est vraie qu'une fois le contrat signé.

## 5. Droits des personnes

**Délai** : un mois après la demande. Deux de plus si c'est complexe, en le disant dans le premier mois (article 12, § 3). **Refus** : dans le même mois, avec le motif, le droit de
se plaindre à l'Autorité et le droit d'aller devant un juge (§ 4). C'est gratuit (§ 5) [1]. Qui répond : l'ACP pour ses données, l'ASBL pour le compte et la fiche. **Proposé** : un seul
contact, celui de l'ASBL, qui transmet.

| Droit | Déjà prévu | Ce qui manque |
|---|---|---|
| Accès (article 15) | FR-045, story 3.4 : nom, coordonnées, titres, qui a lu mon adresse. Ma part et mes comptes, avec un titre | les votes, les paiements et les annonces ne sont pas dans « Mes données » ; ni buts, durées, destinataires, source, droit de plainte ; rien pour qui n'a pas de compte |
| Rectification (article 16) | stories 3.4, 1.16, 1.20, 1.22 : coordonnées par soi, ou par l'administratrice avant le compte ; nom par la commande | une erreur dans un PV ou une pièce : une mention à côté, pas une retouche. Le dire dans la réponse |
| Effacement (article 17) | stories 3.7, 3.9 à 3.13, 6.34 ; une pièce : 1.21 | sans compte, aucune voie écrite ; le refus ne dit ni la base légale, ni le droit de plainte, ni le juge ; un motif est exigé de la personne |
| Limitation (article 18) | rien | un geste, ou au moins une procédure écrite |
| Opposition (article 21) | rien | une procédure écrite. Vise ce qui repose sur 6.1.f : TR-11, 12, 20 à 23, et une part de TR-01, 06 et 08 |
| Portabilité (article 20) | presque sans objet | ne joue que pour un consentement ou un contrat. Aucun traitement proposé ici n'a cette base |
| Prévenir les destinataires (article 19) | rien | après une correction ou un effacement : le dire au notaire ou au syndic qui a reçu la donnée, sauf effort démesuré |

### Répondre à un effacement

| Donnée | Effacée ? | Raison à donner |
|---|---|---|
| Fiche, compte, courriel, téléphone | oui, dès qu'aucun titre ne la retient | |
| Fiche d'un copropriétaire en titre | non | l'ACP doit tenir la liste : article 17, § 3, b ; Code civil, 3.89 § 5, 14° |
| Nom dans un PV | non | la loi impose d'y nommer les votes contre et les abstentions : même article ; 3.87 § 10. Pour un autre nom : article 17, § 3, e, au cas par cas |
| Comptes et pièces comptables | non, avant la fin de leur durée | mêmes articles ; 3.89 § 5, 15° |
| Identifiant dans les actes | non | la preuve des actes. Il reste une donnée personnelle tant qu'un PV permet de retrouver le nom : c'est une pseudonymisation (article 4, 5°), pas un anonymat |
| Téléphone d'un copropriétaire en titre | oui, à tout moment | rien n'oblige à le garder |

Modèle de refus : « Nous gardons [donnée], parce que [raison et article]. Nous l'effacerons [date ou événement]. Vous pouvez vous plaindre auprès de l'Autorité de protection des
données, ou saisir un juge. »

**Sans rien coder de plus**, limitation, opposition et demandes sans compte peuvent se traiter par courrier : l'ASBL reçoit, répond et note (TR-25). Pour 0.1.0, c'est la recommandation. Mais une procédure ne
suffit pas à geler une donnée dans le produit : une limitation accordée demanderait un geste qui n'existe pas. À poser au PO.

## 6. Durées de garde

La loi demande une durée, ou au moins un critère (articles 5, § 1, e, et 13, § 2, a) [1].

| Donnée | Durée | Source | Force |
|---|---|---|---|
| Pièces et livres comptables | sept ans | arrêté royal du 12 juillet 2012, articles 4 et 6 | [registre des normes](../domaine/normes.md) ; non relu ici. Obligatoire dès vingt lots, donc un simple repère pour nos ACP |
| Pièce sans force de preuve envers un tiers | trois ans | même arrêté, article 4 | même réserve |
| Livres et documents d'une ACP dissoute | cinq ans au moins | Code civil, 3.98 § 4 [2] | lu à la source |
| PV et registre des décisions | vie de l'ACP, puis cinq ans au moins | aucune durée légale trouvée. Une décision lie aussi les acheteurs suivants (3.93 § 5) [2] | proposé |
| Vote de chacun, hors votes contre et abstentions | proposé : la fin du délai de quatre mois pour attaquer, ou la fin du procès | délai au registre des normes | nourrit la question 19 du modèle, ne la tranche pas |
| Fiche sans titre, qui ne demande rien | proposé : cinq ans après le dernier titre, sauf dette ou litige ouvert | la prescription des charges, cinq ans, par résumé au registre des normes | **règle absente du produit** |
| Annonces, consultations, preuves d'envoi | proposé : cinq ans, comme les traces | aucune | **aucune durée écrite** |
| Traces de sécurité | cinq ans, écrit | aucune loi trouvée | question 36 du modèle |
| Courriel en file | proposé : effacé à l'envoi, trente jours au plus s'il échoue | aucune | à écrire |
| Sauvegarde des données | proposé : quatre-vingt-dix jours au plus | aucune | à convenir avec Sluis |
| Sauvegarde des clés | proposé : trente jours au plus | aucune | à convenir avec Sluis. **Un effacement n'est complet qu'à la fin de cette durée** : la réponse à la personne doit le dire |

### Le syndic sortant

Décision du PO du 27/12 : l'effacement attend que le syndic sortant déclare la remise du dossier. Avis du DPO :

- **La base.** L'article 3.89 § 5, 7° impose au **syndic** de transmettre sous trente jours [2]. Il n'impose pas à l'ACP de garder la fiche du syndic. L'exception
  « obligation légale » (article 17, § 3, b) est donc fragile. La plus solide est **« constater, exercer ou défendre un droit en justice »** (article 17, § 3, e) [1] :
  l'ACP doit pouvoir le retrouver pour réclamer son dossier.
- **La limite.** « Nécessaire » s'arrête un jour. Un syndic qui ne déclare jamais serait retenu à vie. Cela heurte l'article 5, § 1, e [1].
- **Recommandé.** Garder la règle du PO, et ajouter une fin : le premier de ces moments.
  1. La remise déclarée par le syndic sortant.
  2. Le dossier reconnu complet par le syndic suivant ou par l'ACP.
  3. Un an après la fin du mandat, sauf si l'ACP écrit qu'un litige est ouvert ou préparé. Elle le redit chaque année. L'année est un choix, sans source.
- **Moins de données.** Pendant ce temps, seuls le nom et l'adresse servent. Le téléphone peut partir tout de suite.
- **Il peut contester.** Le refus lui donne la raison, la fin prévue et ses recours.

Cela nourrit la question 51 du modèle. Les moments 2 et 3 sont des règles nouvelles : au PO de décider.

## 7. Partages et transferts

| Vers | Ce qui part | Constat |
|---|---|---|
| Sluis | tout, en grande partie chiffré ; journaux sans nom ; journal des gestes avec identifiants | un identifiant reste une donnée personnelle. Le contrat doit couvrir aussi ces journaux |
| Kongruenz | rien | le code est dans KoproGo. La preuve ne porte ni nom, ni montant, ni texte |
| Relais de courriel | adresse, objet, texte sans montant ni IBAN ; lien d'activation | dans l'Union, déjà écrit |
| Notaire | un dossier de vente | il en devient responsable. Un lien retiré ne reprend pas une copie déjà faite |

**Hors de l'Union.** Rien n'est prévu. Un transfert n'est permis qu'aux conditions du chapitre V (articles 44 à 49) [1]. Un accès à distance depuis un autre pays
peut en être un : **non vérifié**, à traiter comme tel. Il manque une exigence écrite. **Proposée** : données, clés, sauvegardes, journaux, relais et accès de l'exploitant restent dans
l'Union ; tout changement est annoncé aux ACP avant.

### Une violation de données

Une violation, c'est aussi une perte ou une modification, pas seulement une fuite (article 4, 12°) [1]. Le [plan des vulnérabilités, § 5](plan-vulnerabilites.md#5-communiquer) donne les devoirs. Voici qui fait quoi.

| Quand | Qui | Quoi |
|---|---|---|
| Tout de suite, vingt-quatre heures au plus (proposé, à mettre au contrat) | Sluis vers l'ASBL | le fait, sans juger du risque |
| Tout de suite, vingt-quatre heures au plus (proposé) | l'ASBL vers **chaque** ACP touchée | les faits, un projet de notification, qui appeler |
| Dans les 72 heures après l'avoir su | l'ACP, ou l'ASBL en son nom si le contrat le dit | notifier l'Autorité, sauf si le risque est peu probable |
| Dans les meilleurs délais | l'ACP, avec l'ASBL | prévenir les personnes si le risque est élevé. Sur papier pour qui n'a pas de courriel |
| Toujours | l'ACP et l'ASBL | l'écrire dans un registre, même sans notifier (article 33, § 5) [1] |

- **Le départ des 72 heures.** En principe, quand le sous-traitant informe le responsable. Le sous-traitant ne juge pas du risque. Il peut notifier en son nom, si le contrat le permet ;
  le devoir reste au responsable (lignes directrices 9/2022, points 44 à 48) [8].
- **Pour le compte, la fiche et la sécurité** (TR-20 à TR-25), l'ASBL est responsable : ses 72 heures partent dès qu'elle sait.
- **Le portail de l'Autorité** demande un compte au nom du responsable, avec un rôle à attribuer d'avance. La partie 1 peut s'envoyer sans ce compte, avec le numéro d'entreprise. La partie 2 l'exige, dans
  les vingt et un jours [9]. Une petite ACP bénévole n'y pensera pas : à préparer à l'entrée dans KoproGo.
- **ACP sans syndic** : personne n'est désigné pour notifier. **Recommandé** : le contrat autorise l'ASBL à le faire au nom de l'ACP.
- **Un essai** de l'alerte avant la première donnée réelle.

### Fin de vie

Au terme du service, le sous-traitant rend ou efface les données, au choix du responsable, et détruit les copies, sauf si la loi impose de garder (article 28, § 3, g) [1].

| Cas | Ce qui existe | Ce qui manque |
|---|---|---|
| Une ACP quitte KoproGo | l'export des comptes en CSV ; les pièces, une par une | un export complet : actes, PV, pièces, fiches, preuve. Puis l'effacement, et sa confirmation écrite |
| Une ACP se dissout | l'état « close » (B10) | où vont les livres pour cinq ans au moins : l'acte de clôture désigne l'endroit (3.98 § 4) [2]. Puis l'effacement |
| KoproGo ou l'ASBL s'arrête | rien d'écrit | un préavis, l'export pour chaque ACP, qui détruit les clés et qui l'atteste |
| Changement d'hébergeur | rien d'écrit | l'annonce aux ACP, leur droit de s'opposer, l'effacement chez l'ancien |

Détruire les clés d'une ACP efface d'un coup ses pièces, ses fournisseurs et ses comptes chiffrés. Les votes et les soldes ne sont pas chiffrés : il faut aussi les supprimer de la base.

## 8. Ce que chaque rôle reprend

| Rôle | À reprendre |
|---|---|
| Analyste | une règle d'information des personnes ; la fin du refus fait au syndic sortant ; la durée d'une fiche sans titre, des annonces, des consultations ; la fin de vie d'une ACP. Remplacer « posée au juriste » par « posée à l'ASBL » en A5 |
| PM | FR-045 : contenu de l'accès, texte d'un refus, voie pour qui n'a pas de compte, motif non exigé. Une exigence d'information. Décider avec le PO de l'export complet et de la limitation |
| Architecte | durées des annonces, consultations, file de courriels et sauvegardes ; réponse de `GET /moi/donnees` ; champ `motif` de `POST /moi/effacement` ; suppression des données d'une ACP partie |
| Architecte sécurité | exigence « tout reste dans l'Union » ; délai d'alerte de Sluis ; durée des clés ; avis au dépôt d'une pièce |
| Scrum Master | une story d'information, avant la première inscription réelle ; compléter 3.4, 3.7 et 3.13 ; une story pour chaque droit nouveau que le PO accepte |
| UX | la page « Vos données dans KoproGo », son lien au bas de chaque écran, sa version à imprimer ; le message de refus ; l'avis au dépôt d'une pièce |

### À décider par le PO

| N° | Choix ou fonction nouvelle | Recommandation |
|---|---|---|
| P-1 | Page d'information et phrases du courriel | oui, avant toute donnée réelle |
| P-2 | Une fin au refus d'effacer un syndic sortant | oui, un an, renouvelable avec une raison écrite |
| P-3 | Effacement d'office d'une fiche sans titre | oui, avant cinq ans d'usage |
| P-4 | Export complet et effacement d'une ACP qui part | oui. Au moins une procédure par l'exploitant pour 0.1.0, puisque la loi l'exige dès le premier départ |
| P-5 | Geste de limitation | procédure écrite pour 0.1.0, geste ensuite |
| P-6 | Ne plus exiger de motif pour effacer | le rendre facultatif |

## 9. Questions à l'ASBL

Elles s'ajoutent à celles du [modèle, § 13](../domaine/modele-de-domaine.md#13-questions-de-droit), sans les répéter. Toutes sont du groupe C : avant toute donnée réelle.

| N° | Question | Recommandation |
|---|---|---|
| DPO-1 | L'ASBL existe-t-elle en droit, et qui signe pour elle ? | rien ne commence avant |
| DPO-2 | Accepte-t-elle d'être sous-traitante des ACP, et responsable des comptes, de la fiche commune et de la sécurité ? | oui |
| DPO-3 | Fiche commune : responsable seule, ou avec les ACP ? | un délégué qualifié tranche ; préparer l'accord de l'article 26 |
| DPO-4 | Qui signe le contrat pour l'ACP, et faut-il un vote de l'assemblée ? | le syndic, avec un vote |
| DPO-5 | Qui valide ce document et l'analyse d'impact ? Qui est le contact ? | un délégué qualifié extérieur ; une adresse de contact unique |
| DPO-6 | Peut-elle notifier une violation au nom d'une ACP, surtout sans syndic ? | oui, par le contrat |
| DPO-7 | Vingt-quatre heures pour chaque maillon de l'alerte ? | oui, et un essai |
| DPO-8 | Tout reste-t-il dans l'Union, accès de l'exploitant et sauvegardes compris ? | l'exiger de Sluis par écrit |
| DPO-9 | Combien de temps garder données et clés sauvegardées ? | quatre-vingt-dix et trente jours au plus |
| DPO-10 | Combien de temps garder la fiche d'une personne sans titre, et les annonces ? | cinq ans, à raccourcir si rien ne le justifie |
| DPO-11 | Le repère de sept ans vaut-il pour les comptes d'une ACP de moins de vingt lots ? | oui, par prudence, à confirmer |
| DPO-12 | Que deviennent les données si une ACP part, ou si le service s'arrête ? | export, préavis, effacement attesté |
| DPO-13 | Qui remet la feuille papier, et qui répond aux demandes sans compte ? | le syndic remet, l'ASBL répond et transmet |

Pour la question 51 du modèle, l'avis est au [§ 6](#le-syndic-sortant).

## 10. Sources et limites

Lues le 2026-12-27.

| N° | Source | Lecture |
|---|---|---|
| 1 | RGPD, [chapitre I](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1), [II](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2), [III](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3), [IV](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4), [V](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre5) et [VIII](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre8) | texte lu dans la copie de la CNIL. La version officielle d'EUR-Lex n'a pas répondu |
| 2 | [Code civil, livre 3](https://www.ejustice.just.fgov.be/eli/loi/2020/02/04/2020020347/justel), articles 3.87, 3.89, 3.92, 3.93, 3.94, 3.98 | lu à la source, par extraits |
| 3 | [Loi du 30 juillet 2018](https://www.ejustice.just.fgov.be/eli/loi/2018/07/30/2018040581/justel), articles 9, 10 et 23 | lu à la source |
| 4 | [Autorité de protection des données, décision 43/2026 du 4 mars 2026](https://www.autoriteprotectiondonnees.be/publications/decision-quant-au-fond-n0-43-2026.pdf) | lu à la source, en entier |
| 5 | [Comité européen, lignes directrices 07/2020](https://edpb.europa.eu/system/files/2023-10/edpb_guidelines_202007_controllerprocessor_final_fr.pdf), points 39, 40 et 63 à 66 | lu à la source, par extraits |
| 6 | [Autorité, décision 01/2019 du 16 janvier 2019](https://www.autoriteprotectiondonnees.be/publications/decision-n-01-2019-du-16-janvier-2019.pdf) | lu à la source, en entier. Qu'elle soit encore la liste en vigueur : non vérifié |
| 7 | [Autorité, guide de l'analyse d'impact](https://www.autoriteprotectiondonnees.be/publications/guide-analyse-d-impact-relative-a-la-protection-des-donnees.pdf), version 4.0 | lu à la source |
| 8 | [Comité européen, lignes directrices 9/2022](https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202209_personal_data_breach_notification_v2.0_fr_0.pdf), points 43 à 48 | lu à la source, par extraits |
| 9 | [Autorité, manuel de notification d'une violation](https://www.autoriteprotectiondonnees.be/publications/manuel-d-utilisation-notification-d-une-violation-de-donnees.pdf), version 2.0 | lu à la source, par extraits |

**Non vérifié** :

- l'arrêté royal du 12 juillet 2012 et la prescription des charges : repris du registre des normes ;
- les devoirs propres d'un syndic professionnel, et ceux du comptable externe ;
- la prescription d'une action contre un syndic sortant ;
- une décision de 2020 de l'Autorité sur les coordonnées de copropriétaires : connue par résumé, introuvable à la source ;
- ce que Sluis garde, où et combien de temps ;
- qu'un accès à distance compte comme un transfert.
