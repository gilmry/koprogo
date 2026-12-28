# Protection des données de KoproGo 0.1.0

**État** : projet du DPO, le 2026-12-27, accordé le 2026-12-28 au modèle du commit `2ec26918`, avec les cinq décisions du PO de ce jour. Tout autre choix écrit ici est **décidé par délégation du PO, à valider par un délégué
qualifié**. Ce texte n'est pas un avis juridique. Aucun code n'existe : les mesures citées sont prévues, aucune n'est prouvée.

**Règle** : tant que l'ASBL n'a pas répondu aux questions du [§ 9](#9-questions-à-lasbl) et du groupe C du
[modèle, § 13](../domaine/modele-de-domaine.md#13-questions-de-droit), aucune donnée réelle n'entre dans KoproGo.

Que l'ASBL existe déjà en droit est **à confirmer**. Sans personne morale, nul ne peut signer les contrats du § 2.

## En bref

| Question | Réponse proposée |
|---|---|
| Qui est responsable ? | Chaque ACP, pour ses propres données. L'ASBL, pour les comptes, la fiche commune à plusieurs ACP et la sécurité du service |
| Faut-il une analyse d'impact ? | Aucune liste ne l'impose. Un critère de risque est rempli, trois le sont en partie. On la fait, par prudence : projet au [§ 3](#3-analyse-dimpact) |
| Qui informe les personnes ? | Le devoir est écrit au modèle (S4). Le moyen attend le PO (P-1) : une page lisible sans compte, une phrase dans le premier courriel, et la même feuille sur papier |
| Les droits sont-ils tenus ? | Rectification : oui. Accès : prévu, avec des trous. Effacement : en partie. Limitation et opposition : non. Portabilité : presque sans objet |
| Le refus d'effacer le syndic sortant tient-il ? | Oui au début. Pas sans limite de temps |
| Que manque-t-il encore ? | Une durée confirmée pour les fiches sans titre, les annonces, la trace des lectures et les sauvegardes. Une durée pour les [pièces d'un titre](#fin-dun-titre-de-syndic), lettre de démission et acte de décès compris. Une borne quand la fin d'un litige n'est jamais inscrite : [les votes notés restent alors sans fin](#bulletins-et-trace-de-séance) |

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
| TR-01 | Savoir qui a un droit ou un mandat dans l'ACP, et tenir la liste des participants (FR-002, 004, 006, 013) | copropriétaires, usufruitiers, mandataires de lot, syndic, délégués, conseil, commissaire, comptable externe | nom, adresse, lots, quotités, titres et dates, pièce qui prouve ; pour un syndic, les mentions « adopté selon le PV » ou « sans quorum », et la [fin de son titre](#fin-dun-titre-de-syndic), avec sa lettre de démission ou son acte de décès | 6.1.c : 3.89 § 5, 14° [2]. Pour un délégué ou un contrôleur : 6.1.f | qui a un titre dans l'ACP, selon la [matrice](matrice-des-roles.md) ; administratrice, pour ce qu'elle inscrit et pour la pièce d'une fin qu'elle peut confirmer | la vie du titre, puis § 6. Ces deux pièces : **aucune écrite** | 002, 007, 014, 020 |
| TR-02 | Donner la liste des participants (FR-015) | copropriétaires | nom, adresse, quotité, lots. Ni courriel, ni téléphone | 6.1.c : 3.89 § 5, 14° [2] | copropriétaire qui demande ; notaire, par le syndic | trace de la demande : § 6 | 001, 007 |
| TR-03 | Convoquer (FR-021, FR-008) | participants | adresse, ou courriel avec accord écrit ; preuve d'envoi | 6.1.c : 3.87 § 3 [2]. L'accord pour le courriel est celui de cette loi, pas un consentement du RGPD | relais de courriel ; poste | comme le PV | 020, 027 |
| TR-04 | Tenir l'assemblée et rédiger le PV (FR-020 à 026) | participants, mandataires d'un jour | présences, procurations, votes, noms des votes contre et des abstentions, signatures ; votes sans droit, nommés à part ; valeur d'avant une correction, avec motif, jour et auteur | 6.1.c : 3.87 §§ 10 et 12 [2]. Pour nommer un vote sans droit : 6.1.f, à valider | PV : copropriétaires ; **tout intéressé**, pour le registre des décisions tenu au siège (3.93 § 4) [2]. Bulletins : qui tient la séance, jusqu'au PV transmis ; puis chacun le sien | PV : vie de l'ACP. Bulletins et trace de séance : écrit, cinq mois après l'assemblée en règle générale, voir [plus bas](#bulletins-et-trace-de-séance) | 007, 009, 023 |
| TR-05 | Tenir les comptes, répartir, appeler, encaisser, rembourser (FR-030 à 035) | copropriétaires, anciens copropriétaires, payeurs | parts, dettes, paiements, IBAN d'une personne remboursée | 6.1.c : 3.89 § 5, 3° et 15° [2] | chacun pour sa part ; syndic, conseil, commissaire, comptable externe. Facture d'un procès : [plus bas](#litiges-et-procès) | sept ans, § 6 | 009, 019 |
| TR-06 | Suivre contrats et fournisseurs (FR-032, FR-036) | fournisseurs personnes physiques | nom, numéro d'entreprise, IBAN | 6.1.c : 3.89 § 5, 12° et 15° [2] ; 6.1.f pour le reste | syndic, conseil, commissaire, comptable externe | sept ans, § 6 | 011 |
| TR-07 | Garder les pièces (FR-040) | toute personne nommée dans une pièce | ce que la pièce contient. KoproGo ne lit pas le fond | celle du traitement que la pièce sert | selon la nature de la pièce | § 6 | 007, 012 |
| TR-08 | Suivre les litiges et les jugements (FR-026, FR-027) | parties, copropriétaires | nom, objet, montant, décision, fin sans jugement, lien avec une charge ; pour chaque assemblée visée, jusqu'à quand ce litige retient les votes notés, [sans aucun vote](#bulletins-et-trace-de-séance) ; [jugement qui attend un accord](#jugement-qui-attend-un-accord) | 6.1.c : informer des actions (3.92 § 1er) [2] ; 6.1.f pour se défendre, et pour faire relire un jugement avant qu'il ait un effet | copropriétaires. La partie adverse lit le litige, sans ses pièces ni ses liens. Le comptable externe ne le lit pas : [plus bas](#litiges-et-procès). Une administratrice : ce seul jugement en attente | jusqu'à la fin du litige, puis § 6 | 001 |
| TR-09 | Remettre le dossier d'une vente (FR-043) | vendeur, acheteur, copropriétaires nommés dans les PV | dettes du vendeur, PV, décomptes, coordonnées de l'acheteur | 6.1.c : 3.94 [2] | notaire, par lien signé | lien : trente jours au plus, écrit. Dossier : § 6 | 013 |
| TR-10 | Passer le dossier d'un syndic à l'autre (FR-042) | syndics, toute personne du dossier | tout le dossier de gestion ; jour de la remise, et sorte de chaque élément qui manque | 6.1.c : 3.89 § 5, 7° [2] | syndic suivant, ou président de la dernière assemblée | lecture : 90 jours, écrit, ou jusqu'à la remise si elle vient avant ; aucune après un décès, une dissolution ou une erreur de saisie ; ensuite, la seule liste de ce qui manque, jusqu'à la remise complète | 003 |
| TR-11 | Prévenir de ce qui change (FR-046) | copropriétaires, personne visée | annonce, courriel d'envoi | 6.1.f : chacun peut réagir ; 6.1.c quand la loi impose d'informer | personnes prévenues ; relais de courriel | **aucune écrite**, § 6 | 027 |
| TR-12 | Prouver l'histoire des actes (FR-041) | auteurs des actes | identifiant, titre, date, empreinte. Ni nom, ni texte | 6.1.f : preuve en cas de litige | qui a un titre, pour [le seul résultat](#ce-que-montre-la-preuve) | vie de l'ACP | 007, 008 |
| TR-13 | Convoquer et tenir l'assemblée quand il n'y a pas de syndic (M21, FR-008) | personnes à convoquer ; personne qui convoque | nom de chacun ; adresse postale des seules personnes à qui poster un recommandé ; trace de chaque lecture d'adresse, sans l'adresse ; [déclaration du syndic](#le-pv-déposé-à-la-place-dune-autre-personne) qui dépose le PV à la place de cette personne | 6.1.c pour convoquer et transmettre le PV : 3.87 §§ 2, 3 et 12 [2]. 6.1.f pour la trace et la déclaration | la personne qui convoque. L'adresse : seulement si elle convoque au nom du conseil, ou comme présidente de la dernière assemblée. La trace : la personne dont l'adresse a été lue. La déclaration : qui lit le PV | écrit : voir [plus bas](#convoquer-sans-syndic). Trace et déclaration : § 6 | 001, 007, 020 |
| TR-14 | Lire à l'assemblée les observations des occupants (G21, FR-021) | occupant sans droit de vote ; toute personne qu'il cite | texte libre, 2 000 signes au plus. L'auteur n'est pas demandé | 6.1.c : 3.89 § 5, 6° [2] | la personne qui tient la séance, jusqu'au PV transmis, et l'assemblée, qui l'entend. Ensuite, personne | écrit : effacé quand le PV est transmis, sinon quatre mois au plus après l'assemblée. Voir [plus bas](#observations-des-occupants) | 001, 015, 023, 024 |
| TR-15 | Garder la trace d'un avertissement montré (modèle, § 13) | la personne qui a continué | cas, phrases montrées, moment, identifiant de la personne | 6.1.f : dire que la personne était prévenue | cas, phrases et moment : qui lit l'acte, sauf la partie adverse d'un litige. La personne elle-même, dans « Mes données ». Son identifiant : montré à personne d'autre | écrit : comme l'acte, [identifiant compris](#6-durées-de-garde). Aucun chiffre | 007, 008 |

**Trois précisions.**

- **Un vote sans droit nommé au PV** (G11). La loi fait nommer qui vote contre ou s'abstient, pas les autres (3.87 § 10) [2]. **Proposé** : le PV dit le nom ou
  le lot, les voix écartées et la règle, mais pas le sens du vote s'il est « pour ». Le contrat promet de ne jamais le montrer. À valider avec la question 55 du modèle.
- **Un titre « selon le PV »** (T10). La mention touche la personne élue. Elle est exacte et utile à tous. Si un juge annule la décision, elle doit le dire
  (article 5, § 1, d) [1].
- **La trace d'un avertissement** (TR-15). Ses phrases ne citent aucun nom, [sauf une](#le-pv-déposé-à-la-place-dune-autre-personne), et l'identifiant n'est pas dans la preuve
  ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#second-amendement-du-2026-12-27)). C'est une donnée de cette personne. Elle la lit donc dans « Mes données » : les phrases, l'acte et le
  moment (article 15) [1]. **Deux limites écrites.** Pour un vote sans droit, une fois le PV transmis : l'acte, le cas et le moment, sans la phrase. Pour la partie adverse d'un litige : rien ne dit
  qu'un avertissement existe. Une limite au droit d'accès doit se justifier par les droits d'autrui (article 15, § 4) [1] : les deux sont **à confirmer par l'ASBL**. La trace ne sert ni à noter, ni à
  surveiller un syndic.

**Un devis unique sans motif** (C12, FR-036). Il s'inscrit après un avertissement, avec « motif non donné », lisible par tous (décidé par le PO le 2026-12-28). Aucune donnée personnelle de plus : seule la trace de l'avertissement s'ajoute
(TR-15). Un motif donné reste un texte libre : n'y nommer personne sans besoin.

La page « à propos » ne lit et n'envoie aucune donnée d'un visiteur. Elle porte le contact de l'ASBL. **Proposé** : une adresse de fonction, pas celle d'une personne.

### Ce que montre la preuve

La preuve (TR-12) dit si l'histoire de l'ACP est intacte. Écrit au modèle (A1) et dans l'[ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#troisième-amendement-du-2026-12-27) :

| Réponse | Ce qu'elle porte | Ce qu'elle ne porte pas |
|---|---|---|
| Entrée touchée | rang et date de la **première** | type d'acte, nom, auteur, partie changée |
| Dernière entrée | rang, date et empreinte | type d'acte, nom, contenu |

La réponse est la même pour tous ses lecteurs. KoproGo vérifie le contenu et ne le montre pas. Un type d'acte à une date peut suffire à deviner une personne : le taire est donc une vraie mesure
(article 5, § 1, c) [1]. **Reste à décider par le PO** : qui remet à un juge la copie d'un acte pour vérifier son contenu, et avec quelle trace.

### Fin d'un titre de syndic

Une administratrice prépare la fin d'un titre avant son dernier jour, une autre la confirme (T10). Ce que chacun lit est écrit ainsi :

| Donnée | Qui la lit |
|---|---|
| Motif, jour dit par la pièce, sorte de pièce | qui confirme |
| PV signé qui révoque | qui confirme, pour ce seul PV (S1) |
| Lettre de démission, acte de décès | qui peut confirmer cette fin, ces deux pièces seules, jusqu'à la confirmation, avec trace (décidé par le PO le 2026-12-28). Les autres lecteurs sont plus bas |
| « Titre terminé », nom et dernier jour | tous les copropriétaires et la personne, par une annonce. Ni la pièce, ni son contenu |

**La lettre et l'acte de décès.** Le détail est décidé par délégation du PO (T10, S1, FR-004, FR-040) :

| Point | Règle |
|---|---|
| Sorte | toujours privée. Qui dépose ne choisit aucun lecteur |
| Qui peut confirmer | lit de la préparation à la première confirmation. Ni qui a préparé la fin, ni qui ne peut pas la confirmer ne reçoit cette lecture. Lire n'est pas obligatoire |
| Autres lecteurs | qui a déposé la pièce, et la personne syndic pour sa propre lettre, tant que l'ACP leur est ouverte ; le syndic suivant, une fois en fonction ; qui reçoit le dossier faute de successeur |
| Tous les autres, conseil et dépannage compris | l'annonce, et « Cette pièce est privée. Votre titre ne l'ouvre pas. » |
| Trace | chaque lecture par qui peut confirmer : qui, quand, quelle pièce, pour quelle fin. Rien du contenu. Pas de trace, pas d'ouverture |
| Pièce faite pour un litige | elle reste fermée à qui confirme |
| Après la confirmation | la pièce reste au dossier. **Aucune durée n'est écrite** : l'ASBL tranche (question 61, [DPO-10](#9-questions-à-lasbl)) |

- **But et base proposée.** Vérifier la pièce avant de mettre fin à un mandat : 6.1.f, l'intérêt de l'ACP et du syndic à ce que la fin soit exacte. La lecture est limitée à une pièce, à un moment et à qui doit décider (article 5, § 1, c) [1].
- **Santé.** Une lettre peut parler de santé ou de famille. Une donnée de santé demande une exception de l'article 9 [1]. **Aucune n'est évidente ici** : la démission se prouve sans elle. **Conseil proposé** au dépôt : masquer dans la lettre ce qui ne dit ni la démission, ni sa date.
- **Acte de décès.** La loi y met le nom, la date et le lieu de naissance, le lieu, la date et l'heure du décès (ancien Code civil, article 56) [18]. La cause n'est pas dans cette liste. **Conseil proposé** : déposer un extrait de l'acte, jamais un certificat médical, et masquer ce qui n'est pas utile, dont la cause du décès si une pièce la dit.
  Toute personne a droit à un extrait d'un acte de décès (même loi, article 29) [18]. KoproGo le garde quand même fermé : les proches n'ont pas à le voir circuler.
- **Une fin préparée et jamais confirmée** ne change rien au mandat, et l'ACP est prévenue de l'attente après deux jours. La lecture cesse si la fin est préparée de nouveau avec une autre pièce, ou si le mandat finit autrement.

**Personne décédée.** Le RGPD ne s'applique pas à ses données (considérant 27) [15]. Un État peut prévoir des règles. Pour la Belgique, aucune trouvée : à confirmer par l'ASBL.

- **Écrit** : KoproGo ne change rien de lui-même. Le titre de syndic reste inscrit jusqu'à la fin confirmée à deux, et personne n'agit en son nom. Aucune remise n'est attendue, aucune lecture ne s'ouvre (T10, M3).
- **Attention** : ses dettes ou son lot parlent aussi de ses héritiers, qui sont protégés. Ses lots, ses titres et ses comptes suivent donc les règles ordinaires.
- **Proposé, pas encore une règle** : la fiche suit la durée d'une fiche sans titre (P-3). Les proches écrivent au syndic ou au contact. Ne jamais demander la cause du décès.

### Litiges et procès

Écrit au modèle (C14, C15, T9). Le but est double : informer tous les copropriétaires, et ne pas livrer la défense de l'ACP.

| Donnée | Partie adverse | Comptable externe | Autres copropriétaires |
|---|---|---|---|
| Le litige : objet, issue, fin | oui | non | oui |
| Pièce faite pour ce litige | non | la seule facture, car c'est une pièce des comptes | selon la [matrice](matrice-des-roles.md) |
| Marque « sans pièce », trace d'un avertissement, retrait d'une telle pièce | non, et rien ne le dit | non | selon la matrice |
| Lien entre une charge et le litige | non, et rien ne le dit | non, et rien ne le dit | oui |
| Montant de la charge et sa propre part | oui | le montant et les soldes | oui |
| Jusqu'à quand ce litige retient les [votes notés](#bulletins-et-trace-de-séance) | oui, la même valeur que les autres | non | oui |

- **Qui est partie adverse.** La personne citée, et le représentant d'une société citée. Un cotitulaire ne l'est que s'il est cité. Cela vaut sous tout autre titre : syndic, conseil, commissaire ou comptable externe.
- **Litige corrigé.** Le premier et le second restent visibles. Citer quelqu'un par erreur laisse donc une trace de cette erreur : le second doit la dire (article 5, § 1, d) [1]. Le refus de lier une charge vaut pour le syndic cité par l'un **ou** par l'autre.
- **Deux phrases fixes.** Sur chaque litige, pour tous : « La correspondance avec l'avocat n'est pas ouverte à la partie adverse. » Sur une charge dont la pièce est fermée : « Cette pièce est privée. Votre titre ne l'ouvre pas. » Ni l'une ni l'autre ne donne de raison.
- **Demande d'accès de la partie adverse.** Elle reçoit ses données. Ce qui est caché touche la défense de l'ACP : la réponse dit qu'une limite existe, en termes généraux, et rappelle les recours (articles 12, § 4, et 15, § 4) [1]. **À confirmer par l'ASBL.**
- **Facture d'un procès.** Le comptable externe la lit sans savoir quel litige elle sert. Une facture d'avocat peut nommer la partie adverse ou décrire l'affaire. **Conseil proposé** au dépôt : demander à l'avocat une facture sans récit de l'affaire.
- **Vente d'un lot.** Le dossier du notaire ne dit d'un litige ni la partie adverse, ni une pièce, ni la marque « sans pièce », ni jusqu'à quand il retient des votes, ni qu'un jugement attend un accord.

### Jugement qui attend un accord

Un jugement inscrit par un syndic partie au procès n'a d'effet qu'après l'accord d'une administratrice qui lit ce jugement (décidé par le PO le 2026-12-28 ; C15, A7, FR-027). Le détail est décidé par délégation du PO :

| Qui | Ce qui se lit avant l'accord |
|---|---|
| Une autre administratrice, ni partie adverse, ni cotitulaire d'un lot de la personne citée | la pièce de ce jugement, et ce qui est inscrit : numéro de rôle, rôle de l'ACP, jour, texte, issue, décision visée et effet. Ni autre pièce, ni autre jugement, ni charge, ni montant, ni part, ni correspondance |
| Les lecteurs du litige | « Un jugement attend l'accord d'un administrateur. » Ni l'issue, ni la pièce |
| Les copropriétaires, après deux jours | une annonce, sans l'issue, le litige ni un nom |

- **Lecture obligatoire et tracée.** Sans lecture tracée de la pièce, l'accord est refusé. La lecture va de l'inscription au premier accord.
- **But et base proposée.** Éviter qu'une partie au procès donne seule effet à un jugement : 6.1.f, l'intérêt de l'ACP et des copropriétaires. L'administratrice agit alors pour l'ACP, qui reste responsable. À valider avec [DPO-2](#9-questions-à-lasbl).
- **Données sensibles.** Un jugement peut en contenir. Pour la santé, l'exception **proposée** est la constatation ou la défense d'un droit en justice (article 9, § 2, f) [1]. Pour une condamnation ou une infraction pénale, la loi belge admet la gestion de ses propres litiges
  (article 10, § 1er, 1°) [3]. Que cela couvre une administratrice qui lit pour l'ACP est une **lecture du DPO, à confirmer par l'ASBL**. Dans les deux cas, il faut la liste des catégories de personnes qui y ont accès, et un devoir de secret (articles 9 et 10, § 2) [3].
- **Conseil proposé** au dépôt : masquer dans le jugement ce qui ne sert ni à dire l'issue, ni à reconnaître le procès, surtout la santé, le numéro national et ce qui touche une autre personne.
- **Sans accord**, rien ne change, et aucune fin n'est écrite à cette attente. Les votes que le litige retient [le restent](#bulletins-et-trace-de-séance).

### Convoquer sans syndic

La loi permet au conseil, sinon au président de la dernière assemblée, sinon à un cinquième des quotités, de convoquer pour nommer un syndic (3.87 § 2) [2]. La
convocation part par recommandé, sauf accord écrit (3.87 § 3) [2]. Il faut donc des noms, et parfois des adresses. Le modèle (M21) les borne ainsi :

| Donnée | Qui la lit | Début | Fin |
|---|---|---|---|
| Noms des personnes à convoquer, et liste à poster | la personne qui convoque | quand elle prépare cette assemblée | séance ouverte : le PV transmis. Séance jamais ouverte : trente jours après le jour prévu, ce trentième jour compris |
| Adresse des seules personnes à qui poster un recommandé | la personne qui convoque au nom du conseil, ou qui présidait la dernière assemblée | une fois la convocation envoyée | le premier de ces moments : assemblée tenue, syndic en fonction, fin du jour prévu à l'heure de Bruxelles |
| Courriel, téléphone, adresse des autres | personne | | |

- **Les autres cas.** Qui convoque au titre du cinquième, ou après une requête sans suite, passe par la liste des participants (B9, TR-02).
- **D'où viennent les trente jours.** C'est le délai pour transmettre les décisions (3.87 § 12) [2]. La loi ne le donne pas pour une séance qui ne s'ouvre pas : c'est
  un choix, par analogie. À valider.
- **Avis du DPO.** Ces bornes suivent le but : la lettre se poste avant la séance. **À dire à la personne** : l'adresse recopiée ne sert qu'à cette lettre, et la
  copie se détruit ensuite. KoproGo ne peut pas le vérifier.
- **Écrit depuis.** La trace se lit dans « Mes données », donc avec un compte. Pour qui n'en a pas, la convocation sur papier dit qui a convoqué, et que cette personne a lu l'adresse pour l'envoyer (M21, FR-008).

### Le PV déposé à la place d'une autre personne

Quand qui a convoqué sans syndic ne peut plus déposer le PV signé, le syndic en fonction le dépose, sans lire aucun vote (décidé par le PO le 2026-12-28 ; M21, FR-008). Le détail est décidé par délégation du PO :

- **Ce qu'il lit.** Ni vote, ni observation, ni trace de correction, avant comme après. Un refus ne dit pas ce qui a changé dans le texte.
- **Ce qu'il déclare.** Que cette personne ne peut plus déposer le PV. Ni raison, ni preuve. C'est voulu : la raison pourrait être une maladie. **À garder ainsi**, et ne jamais l'ajouter dans un texte libre.
- **Ce que tous lisent.** « Le syndic l'a déposé à la place de la personne qui a convoqué. » L'annonce ne la nomme pas. Cette personne la reçoit tant que son compte est ouvert, même sans titre : elle peut donc réagir.
- **Ce qui reste.** La déclaration, dans la trace de l'avertissement (TR-15). Elle ne se modifie ni ne se supprime.
- **Un nom dans cette trace.** La phrase montrée nomme la personne : « Vous déclarez que Paul Exemple ne peut plus déposer ce PV ». Elle se garde avec l'acte, et qui lit le PV la lit. Or l'[ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#second-amendement-du-2026-12-27)
  met ces phrases dans la preuve, qui ne s'efface pas, parce qu'elles ne citent jamais un nom. Les deux textes se contredisent. **Recommandé** : garder « la personne qui a convoqué » dans la trace, comme dans l'annonce (article 5, § 1, c) [1]. À reprendre : [§ 8](#8-ce-que-chaque-rôle-reprend).
- **Effets.** Ceux de tout PV transmis : les observations s'effacent, et les votes à leur terme.

### Observations des occupants

La loi donne à l'occupant le droit d'écrire ses demandes ou observations **sur les parties communes**, et les fait communiquer à l'assemblée (3.89 § 5, 6°) [2]. Elle ne dit ni
qui les garde, ni combien de temps. Une observation peut nommer un voisin, un enfant ou un malade, sans compte ni moyen de le savoir.

Le modèle l'écrit (G21, FR-021). Décidé par délégation du PO, **à confirmer par l'ASBL** (question 61) :

| Point | Règle |
|---|---|
| Ce qui se garde | un seul texte, noté à l'ouverture. Ni auteur, ni date de réception. L'écrit reçu reste chez la personne qui tient la séance |
| Qui le lit | la personne qui tient la séance, pour le faire lire, jusqu'au PV transmis. Ensuite, personne |
| Quand il s'efface | dans la transaction qui transmet le PV |
| Si le PV n'est jamais transmis | quatre mois au plus après l'assemblée. Assemblée du 12 mars 2027 : lisible jusqu'au 12 juillet compris, effacé le 13 |
| Si un litige est ouvert | rien ne change : le texte s'efface aux mêmes moments |
| S'il est effacé | il ne revient pas, même dans une lecture à une date passée ou si une autre pièce remplace le PV |
| Dans la preuve et au PV | absent des deux. L'effacer ne rompt rien |
| Sauvegardes | il y reste, chiffré, jusqu'à leur fin ([§ 6](#6-durées-de-garde)) |

**Avis du DPO** : c'est la durée la plus courte qui laisse le texte servir. L'obligation est de le communiquer à l'assemblée, pas de le garder. Un litige ne le retient pas, car aucune voie ne le donnerait à un juge.
Aucune source ne fixe ces moments. Les quatre mois reprennent le délai pour attaquer une décision (3.92 § 3) [2], par analogie.

**Le conseil sous le champ est écrit** : le fait et l'endroit ; ni l'occupant, ni un voisin ; rien sur la santé, une dette ou une plainte. Exemple : « Le hall est mal éclairé. » Ce n'est pas un avertissement. On enlève un nom inutile, on
ne retient pas l'observation.

**La personne nommée malgré tout.** Elle garde tous ses droits, sans compte : elle écrit au syndic ou au contact de la page « à propos » (TR-25). L'ACP doit l'informer sous un mois si elle garde
son nom, sauf effort démesuré (article 14, §§ 3 et 5) [1]. Ne pas écrire le nom évite ce devoir. L'affiche peut dire à l'occupant où va son observation : il la donne lui-même (article 13) [1].

### Bulletins et trace de séance

La **trace de séance** est ce qui nomme quelqu'un sans être au PV : heures d'arrivée et de départ, valeur d'avant une correction, motif et auteur (G17). Avec les bulletins, elle dit comment chacun a voté.
Le modèle écrit leur fin (G17, FR-023, FR-024 ; stories 4.27 à 4.31 et 4.33 à 4.35). **La trace des corrections s'efface en même temps que les votes** (décidé par le PO le 2026-12-28). Le reste, durées comprises, est décidé par délégation du PO. Tout est **à confirmer par l'ASBL** (questions 19 et 61).

**La fin.** Exemple : assemblée du 12 mars 2027.

| Cas | Règle | Exemple |
|---|---|---|
| PV transmis dans les cinq mois | cinq mois après l'assemblée. Si le jour manque : le dernier du mois | PV transmis le 2 avril : gardés jusqu'au 12 août 2027 compris, effacés le 13 |
| PV transmis plus tard | à la transmission, dans la même transaction | transmis le 8 octobre 2027 : effacés ce jour-là |
| PV jamais transmis | douze mois au plus après l'assemblée | gardés jusqu'au 12 mars 2028 compris, effacés le 13 |
| Un litige attaque une décision de cette assemblée, inscrit avant l'effacement | gardés jusqu'à sa fin, recours compris, même au-delà des douze mois. Puis un mois après l'inscription de cette fin, ou le terme ordinaire s'il est plus tard | jugement inscrit le 10 janvier 2028 : gardés jusqu'au 10 février compris, effacés le 11 |
| Un litige vise une autre assemblée, ou s'inscrit après l'effacement | sans effet | rien d'effacé ne revient |

**Quand un litige change.** Corriger un litige n'efface jamais les votes sur-le-champ. Seules l'étape du jour et la transmission tardive du PV effacent.

| Cas | Ce qui se passe pour cette assemblée |
|---|---|
| Litige en cours corrigé, qui la vise encore | il retient, à la date du premier |
| Litige en cours corrigé, qui ne la vise plus | il compte comme fini ce jour-là : un mois de plus, ou le terme ordinaire s'il est plus tard. Corrigé de nouveau pendant ce mois, et il la vise : il retient encore |
| Litige corrigé, qui la vise pour la première fois | en cours : il retient, à sa propre date. Déjà fini : il ne retient rien lui-même |
| Litige déjà fini, puis corrigé | la date d'inscription de sa fin reste. Le mois ne repart pas |
| Fin ou jugement corrigé, sur le même litige | le mois part de la première inscription |
| Fin annulée | le litige est de nouveau en cours et retient. Une nouvelle fin ouvre un nouveau mois |
| Jugement déposé après une fin sans jugement | acte nouveau : le mois part de l'inscription du jugement |
| Jugement qui attend [l'accord d'une administratrice](#jugement-qui-attend-un-accord) | le litige est encore en cours et retient. Le mois part de l'accord. Inscrit le 10 janvier 2028, accord le 24 : gardés jusqu'au 24 février compris, effacés le 25 |
| Jugement corrigé, qui citait le mauvais litige | le litige cité à tort est de nouveau en cours et retient. Pour le bon, le mois part du second jugement |
| Recours inscrit à temps, qui cite la décision | il retient par lui-même |
| Recours qui cite seulement le litige | il retient, et suit le litige cité. Ce litige corrigé ne vise plus l'assemblée : le recours compte comme fini ce jour-là. Il la vise pour la première fois : le recours en cours la retient, dès ce jour |

Rien de cela ne vaut pour des votes déjà effacés. La table entière est dans l'[architecture, § 9](architecture.md#effacer-les-bulletins-et-la-trace-de-séance).

**Qui lit quoi.**

| Donnée | Lecteurs | Ce qu'elle apprend |
|---|---|---|
| Votes notés et trace de séance | personne de plus, même pendant un litige : qui tient la séance jusqu'au PV transmis, puis chacun son seul vote (G12). Pas en dépannage | comment chacun a voté |
| `votes_retenus`, sur un litige | qui peut lire ce litige, partie adverse comprise. Pas le comptable externe, ni le notaire dans le dossier d'une vente | par assemblée visée : « en cours », ou le dernier jour où **ce litige** retient les votes. Aucun vote. Jamais qu'un autre litige retient aussi. Absent s'il ne retient rien |
| `mes_votes`, dans « Mes données » | la personne seule, une fois le PV transmis | son choix par point, et le dernier jour de garde, ou qu'un litige le retient. Jamais lequel |
| Annonce « Procès-verbal pas transmis », un mois avant l'effacement | une seule personne : qui tient la séance, à défaut le syndic en fonction, à défaut l'administratrice | le jour de l'assemblée et celui de l'effacement. Aucun vote, aucun litige |

**Ce qui reste** : le PV et le résultat de chaque vote. Votes et trace sont hors du contenu haché de tout acte : les effacer ne rompt aucune preuve. Une fois effacés, aucun vote ne se corrige et aucun PV ne se tire des votes.

**Le journal des gestes** porte quatre lignes : « PV transmis », « votes notés effacés », « votes notés retenus », « votes notés plus retenus ». Chacune dit l'assemblée et le moment. Ni vote, ni nom, ni quel litige. Un jugement qui attend un accord n'écrit pas « plus retenus » : la ligne vient avec l'accord.
Elles durent comme le journal : aussi longtemps que la plus ancienne sauvegarde, cinq ans au plus, à convenir avec Sluis ([ADR 0071](../adr/0071-livraison-a-sluis.md)).

**Après une restauration**, ces lignes se rejouent avant la réouverture : ce qui était effacé l'est de nouveau. Si un litige retenait les votes et que la sauvegarde ne le montre pas, ils restent **deux mois après la réouverture**, sans lecteur
de plus. L'exploitant prévient le syndic, qui inscrit de nouveau le litige. Une ligne pas encore sortie de la machine au moment de la panne est perdue. Les sauvegardes gardent les votes jusqu'à leur propre fin ([§ 6](#6-durées-de-garde)).

**D'où viennent ces durées.**

- **Quatre mois** : la loi. C'est le délai pour attaquer une décision. Il part de la date de l'assemblée, pas de l'envoi du PV (3.92 § 3) [2]. Avant 2010, il partait du jour où la personne connaissait la décision : la loi a
  changé ce point [16].
- **Des choix, sans source** : le cinquième mois, les douze mois, le mois après la fin d'un litige, les deux mois après une restauration. Le cinquième mois couvre une action introduite le dernier jour, que l'ACP apprend ensuite.
  Les douze mois laissent faire un PV en retard.
- **Pas plus longtemps « au cas où ».** L'Autorité refuse une garde générale par précaution. Elle admet la défense en justice, avec une durée calée par exemple sur la prescription [12], et des durées différentes selon les cas [13]. Son guide
  pour les petites entreprises dit de même : garder le temps de la prescription, puis effacer [14].
- **Pourquoi un litige retient les bulletins, et pas les observations.** Un bulletin prouve un résultat contesté (article 17, § 3, e) [1]. Une observation ne change aucun résultat.

**Base** : 6.1.c pour établir le PV (3.87 § 10) [2] ; 6.1.f ensuite, pour prouver le résultat. **Aucune durée légale belge** propre aux bulletins, présences ou procurations n'a été trouvée. La procuration déposée comme pièce
suit la durée des pièces de l'assemblée.

**Question ouverte : le litige jamais clos.** Un litige dont la fin n'est jamais inscrite retient les votes sans borne. Un jugement qui attend un accord sans jamais le recevoir a le même effet. Aucune règle n'est écrite. L'ASBL tranche (question 61, [DPO-10](#9-questions-à-lasbl)). Une garde sans fin se
défend mal (article 5, § 1, e) [1].

**Avis contraire** : un site pratique écrit que, pour un absent, le délai part du PV reçu [17]. Il ne cite aucune référence, et la lettre de la loi dit autre chose. Si l'ASBL le suivait, il faudrait compter depuis le PV transmis.

### Données du service

| N° | Finalité | Personnes | Données | Base proposée | Destinataires | Durée | Mesures propres |
|---|---|---|---|---|---|---|---|
| TR-20 | Ouvrir et protéger un compte (FR-002, FR-003) | toute personne avec un courriel | courriel, téléphone facultatif, empreinte du mot de passe, second facteur, session, appareils reconnus, compteurs d'échecs | 6.1.f : donner accès à ses données de façon sûre | relais de courriel | écrit : session 12 heures ; oubli de mot de passe 1 heure ; compteurs 15 minutes ; courriel jamais confirmé 90 jours | 004, 006, 018, 020 |
| TR-21 | Garder une seule fiche par personne, commune à ses ACP (A5) | toute personne inscrite | nom, adresse, courriel, téléphone ; commune, entre homonymes | 6.1.f : pas de double, pas de confusion | administratrice, par une recherche tracée | tant qu'un titre existe, puis § 6 | 020 |
| TR-22 | Dépanner une ACP (FR-007) | personnes de l'ACP | lecture seule, pour un temps, avec motif annoncé | 6.1.f : rendre le service | administratrice qui dépanne | trace : § 6 | 014, 027 |
| TR-23 | Tracer les gestes sur les fiches et sur le serveur (S5) | personne visée, auteur du geste | identifiants, geste, moment, motif libre. Pour les votes notés : [l'assemblée et le moment](#bulletins-et-trace-de-séance), sans personne. Chaque lecture de la pièce d'un acte de base à valider, d'une lettre de démission ou d'un acte de décès à confirmer, d'un jugement en attente : qui, quand, quelle pièce, pour quel acte | 6.1.f, et 6.1.c pour la sécurité (article 32) [1] | exploitant seul ; copie chez Sluis, hors de la machine, sans nom ni motif | cinq ans, écrit. Copie de Sluis : § 6 | 007, 015 |
| TR-24 | Exploiter, sauvegarder, restaurer | toutes | toutes, en grande partie chiffrées | 6.1.c : article 32, § 1 [1] | Sluis | **aucune écrite**, § 6 | 024 |
| TR-25 | Répondre aux demandes de droits (FR-045) | qui demande | demande, réponse, motif du refus | 6.1.c : article 12 [1] | aucun | proposé : trois ans après la réponse, durée choisie, sans source | 018 |
| TR-26 | Reconnaître une demande envoyée deux fois, pour ne rien inscrire en double | qui envoie la demande | empreinte de la demande, version de la clé, code de la réponse, identifiant de l'acte. Jamais le corps de la demande | 6.1.f : ni double vote, ni double paiement | personne : aucune réponse ni aucun journal ne la porte | écrit : trente jours, puis l'étape du jour l'efface. C'est un choix, sans source | 021 |

**L'empreinte d'une demande** (TR-26). Une demande est courte : une empreinte simple ne la protégerait pas assez. Elle est donc calculée avec une clé qui reste au coffre, et liée à l'ACP. Chaque empreinte garde
la version de sa clé. Une clé remplacée reste trente jours, le temps des rejeux, puis part ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md)). C'est encore une donnée personnelle, car elle suit une personne et un geste (article 4, 5°) [1].

### Données sensibles

Le modèle ne demande aucune donnée de santé, date de naissance ni numéro national. Mais une pièce ou un texte libre peut en contenir. C'est le cas d'un
acte de vente, d'un certificat ou d'un jugement.

- Une donnée de santé demande une exception de l'article 9 [1] et la liste des personnes qui y accèdent (loi du 30 juillet 2018, article 9) [3].
- Une donnée sur une condamnation n'est permise que dans des cas limités, dont la gestion de ses propres litiges (même loi, article 10) [3]. Un jugement civil n'en contient pas toujours : [plus haut](#jugement-qui-attend-un-accord).
- **Proposé** : l'ASBL met les administratrices dans la liste des personnes qui ont accès, et leur fait signer un devoir de secret, avant toute donnée réelle.
- **Proposé** : l'écran de dépôt dit de masquer ce qui n'est pas utile, surtout le numéro national, la santé et l'état civil. Dans l'affaire jugée par
  l'Autorité, l'acte envoyé à tous montrait justement ces données [4].

## 2. Qui est responsable

Le responsable décide pourquoi et comment on traite. Le sous-traitant traite pour son compte (article 4, 7° et 8°) [1].

**Ce que dit l'Autorité.** Dans sa décision 43/2026, elle tient l'ACP pour responsable et non le syndic, qui exécute (points 12 à 14) [4]. Elle classe donc
la plainte. Sa réponse vaut pour ce cas, où l'assemblée avait décidé et où le syndic n'avait pas agi de son chef.

### Options et recommandation

| Partie | Options | Recommandation | Reste à trancher |
|---|---|---|---|
| ACP | responsable ; responsable conjointe avec l'ASBL | **responsable** de TR-01 à TR-15 | qui la représente quand elle n'a pas de syndic |
| Syndic | sous-traitant ; responsable | **sous-traitant** quand il exécute la loi et l'assemblée. **Responsable** s'il use des données pour son propre but | un syndic agréé garde dix ans certaines pièces après sa décharge, par un devoir qui est le sien (AR du 20 juillet 2026, article 88, au [registre des normes](../domaine/normes.md)) : de cette copie, il est **responsable**, à confirmer (question 64 du modèle). Un syndic bénévole : même règle, à dire simplement |
| ASBL | sous-traitante de tout ; responsable conjointe ; responsable d'une part | **sous-traitante** de chaque ACP pour TR-01 à TR-15. **Responsable** de TR-20 à TR-26 | responsable seule ou conjointe pour la fiche commune (TR-21) |
| Sluis | sous-traitant ; simple fournisseur | **sous-traitant**. De l'ASBL pour TR-20 à TR-26. Sous-traitant ultérieur pour le reste | le contrat, et l'accord écrit de chaque ACP |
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
| Information | **insuffisant** : le devoir est écrit, pas le moyen (§ 4) |
| Droits | **insuffisant** en partie (§ 5) |

**Risques pour les personnes** (gravité et chance : estimées par le DPO, sans mesure) :

| N° | Risque | Gravité | Chance sans mesure | Ce qui le réduit | Risque restant |
|---|---|---|---|---|---|
| RI-1 | Un voisin ou un étranger lit mes dettes ou mes votes | forte | forte | SEC-001, 003, 023 | faible, si les tests le prouvent |
| RI-2 | Mon compte est volé | forte | moyenne | SEC-004, 005, 018, 020 | faible à moyen : second facteur facultatif pour un simple copropriétaire |
| RI-3 | L'exploitant ou l'administratrice abuse de son accès | forte | faible | SEC-014, 015, 027 ; dépannage annoncé ; contrat et secret | **moyen** : une limite connue et écrite (S5), à dire aux personnes |
| RI-4 | Une fuite chez Sluis ou au relais | forte | faible | chiffrement, SEC-024, 025, 030 ; courriels sans montant ni IBAN | moyen, tant que les contrats manquent |
| RI-5 | Une pièce montre trop : numéro national, santé, état civil | forte | forte | retrait d'une pièce par la commande ; lettre de démission et acte de décès toujours privés ; lectures de l'administratrice tracées, une pièce à la fois ; avis au dépôt, prévu, texte à écrire | **moyen** : personne ne relit les pièces |
| RI-6 | Mes données restent sans fin | moyenne | forte | effacement à la demande | **élevé** tant que les durées du § 6 manquent |
| RI-7 | Je ne sais pas qu'on me traite, ni comment me plaindre | moyenne | certaine | « Mes données » dit usages, lecteurs et recours à qui a un compte (story 3.15). Pour les autres, rien ; § 4 | **élevé** tant que le § 4 n'est pas fait |
| RI-8 | Un refus d'effacer dure sans limite | moyenne | faible | § 6, « Le syndic sortant » | moyen tant que la limite manque |
| RI-9 | Je perds l'accès à mes données : panne, perte de clé | moyenne | faible | SEC-024, essai de restauration | faible |
| RI-10 | Une adresse donnée à un copropriétaire sert à me nuire | forte | faible | la demande est tracée et je la vois | moyen : la loi impose de la donner |
| RI-11 | Un texte libre me nomme sans que je le sache : observation, motif, litige | moyenne | moyenne | observations : conseil sous le champ et effacement avec le PV, écrits. Motif de séance : effacé avec les bulletins, écrit | faible, si les tests le prouvent ; moyen pour un motif retenu par un litige jamais clos |
| RI-12 | Mon vote noté reste sans fin, alors que le PV ne le nomme pas | moyenne | forte | lecture fermée après le PV ; fin écrite, cinq mois en règle générale (G17) | faible, si les tests le prouvent ; **moyen** si un litige n'est jamais clos : aucune borne |

**Avis du DPO** : ne pas ouvrir à des données réelles aujourd'hui. Avec les durées, l'information et les contrats, RI-6 à RI-8, RI-11 et RI-12 descendent. Si un risque restait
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

**Ce qui est écrit au 28 décembre.** Le modèle écrit le devoir et le délai (S4). « Mes données » dit usages, lecteurs, durées, base proposée, source et droits. La page « à propos », sans compte, donne le contact. Il manque la page
des données, les phrases du courriel et la feuille.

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
> **Qui les reçoit.** Le syndic, et les autres personnes qui ont un titre dans l'ACP, chacune pour ce qu'elle a le droit de lire. Tout copropriétaire peut demander votre nom, votre adresse, vos lots et vos quotités : la loi le permet, et vous voyez qui l'a fait. Le notaire, lors d'une vente. Une administratrice de KoproGo lit la lettre de démission ou l'acte de décès d'un syndic, ou un jugement, quand elle doit le confirmer. Sans syndic, la personne qui convoque l'assemblée lit votre nom et, si elle doit vous poster un recommandé, votre adresse. Le procès-verbal nomme ceux qui votent contre ou s'abstiennent, et toute personne intéressée peut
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
| Accès (article 15) | FR-045, stories 3.4 et 3.15 : nom, coordonnées, titres, qui a lu mon adresse ; pour treize sortes de données, l'usage, les lecteurs, la durée, la base et la source ; mes avertissements, un par un ; mes votes notés, un par un, une fois le PV transmis et tant qu'ils existent (story 4.30) ; six droits, dont la plainte et le juge | les paiements et les annonces ne sont pas rendus un par un sur cette page ; la base est « proposée » tant que l'ASBL ne l'a pas validée ; trois durées y sont dites « pas encore fixées » : annonces, consultations, sauvegardes ; rien n'y dit l'empreinte d'une demande, ni qu'une administratrice a lu une pièce à confirmer ; la durée des pièces y est « Comme l'acte qu'elles prouvent », alors qu'aucune n'est écrite pour celles d'un titre ; sans compte, la réponse se fait à la main |
| Rectification (article 16) | stories 3.4, 1.16, 1.20, 1.22 : coordonnées par soi, ou par l'administratrice avant le compte ; nom par la commande | une erreur dans un PV ou une pièce : une mention à côté, pas une retouche. Le dire dans la réponse |
| Effacement (article 17) | stories 3.7, 3.9 à 3.13, 6.34 ; une pièce : 1.21. Le refus dit la raison, l'événement qui y met fin et les deux recours. Sans compte : par écrit, au syndic ou au contact | un motif est encore exigé de la personne (P-6) ; le refus ne cite pas l'exception de l'article 17 qui le fonde |
| Limitation (article 18) | l'écran dit à qui écrire | une procédure écrite avant toute donnée réelle ; un geste ensuite (P-5) |
| Opposition (article 21) | l'écran dit à qui écrire | une procédure écrite. Vise ce qui repose sur 6.1.f : TR-11, 12, 15, 20 à 23, et une part de TR-01, 04, 06, 08 et 13, et TR-26 |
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
| Observation d'un occupant qui nomme quelqu'un | elle s'efface seule : PV transmis, ou quatre mois au plus après l'assemblée | avant : elle doit être lue à l'assemblée (3.89 § 5, 6°). Après : il n'en reste rien, sauf dans les sauvegardes jusqu'à leur fin |
| Bulletin et trace de séance | ils s'effacent seuls, [cinq mois après l'assemblée en règle générale](#bulletins-et-trace-de-séance), plus tard si le PV est en retard ou si un litige les retient | avant : établir le PV, puis prouver le résultat d'un vote (article 17, § 3, b et e). Après : il n'en reste rien, sauf dans les sauvegardes jusqu'à leur fin |
| Lettre de démission, acte de décès | pas de fin écrite. Le contenu d'une pièce peut se retirer par la commande du serveur, au cas par cas | prouver la fin d'un mandat : article 17, § 3, e, tant qu'une contestation reste possible. Ce qui n'y sert pas, comme la santé, se retire. Pour une durée : [DPO-10](#9-questions-à-lasbl) |
| Nom dans la déclaration d'un [PV déposé à la place](#le-pv-déposé-à-la-place-dune-autre-personne) d'une autre personne | non, tel que c'est écrit : la trace ne se modifie pas | difficile à défendre pour un nom inutile. D'où la recommandation de ne pas l'y mettre |
| Fiche du représentant parti d'une société syndic | non, avant la remise complète, même si la société reste syndic | voir [« Le syndic sortant »](#le-syndic-sortant) |
| Fiche après un décès, une dissolution ou une erreur de saisie | la remise ne la retient pas. Un autre titre, ou une désignation de mandataire, la retient encore | aucune remise n'est attendue. Pour une personne décédée : [§ 1](#fin-dun-titre-de-syndic) |
| Nom de la partie adverse d'un litige | non, pendant le litige | se défendre en justice : article 17, § 3, e. Ensuite : § 6 |
| Téléphone d'un copropriétaire en titre | oui, à tout moment | rien n'oblige à le garder |

Modèle de refus : « Nous gardons [donnée], parce que [raison et article]. Nous l'effacerons [date ou événement]. Vous pouvez vous plaindre auprès de l'Autorité de protection des
données, ou saisir un juge. »

**Sans rien coder de plus**, limitation, opposition et demandes sans compte peuvent se traiter par courrier : l'ASBL reçoit, répond et note (TR-25). Pour 0.1.0, c'est la recommandation. Mais une procédure ne
suffit pas à geler une donnée dans le produit : une limitation accordée demanderait un geste qui n'existe pas. La procédure doit le dire, et la réponse aussi. C'est P-5.

**Le motif d'un effacement.** Le règlement ne fixe aucune forme pour exercer un droit. On ne refuse pas une demande parce qu'il y manque sa raison en droit ; on peut demander une précision si elle n'est pas claire
(Comité européen, lignes directrices 1/2024, version du 10 novembre 2026, point 77) [10]. Exiger un motif reste donc fragile. C'est P-6.

**Pendant l'examen d'une demande**, le Comité cite la limitation comme une protection possible, et conseille une procédure écrite et une trace de chaque refus [11].

## 6. Durées de garde

La loi demande une durée, ou au moins un critère (articles 5, § 1, e, et 13, § 2, a) [1].

| Donnée | Durée | Source | Force |
|---|---|---|---|
| Pièces et livres comptables | sept ans | arrêté royal du 12 juillet 2012, articles 4 et 6 | [registre des normes](../domaine/normes.md) ; non relu ici. Obligatoire dès vingt lots, donc un simple repère pour nos ACP |
| Pièce sans force de preuve envers un tiers | trois ans | même arrêté, article 4 | même réserve |
| Livres et documents d'une ACP dissoute | cinq ans au moins | Code civil, 3.98 § 4 [2] | lu à la source |
| PV et registre des décisions | vie de l'ACP, puis cinq ans au moins | aucune durée légale trouvée. Une décision lie aussi les acheteurs suivants (3.93 § 5) [2] | proposé |
| Pièces d'un titre, lettre de démission et acte de décès compris | **aucune écrite** (T10). Proposé : dix ans au plus après la fin du titre, ou la fin d'un litige sur elle si elle vient plus tard | dix ans : prescription des actions personnelles (ancien Code civil, article 2262bis, § 1er) [19]. L'Autorité a jugé dix ans proportionnés pour prouver pendant ce délai, dans un autre domaine, et demande de dire quand il commence [20] | que ce délai soit celui d'une action contre un syndic : **non vérifié**. L'ASBL tranche (question 61, DPO-10) |
| Pièce d'un jugement, en attente ou non | le contrat dit : jusqu'à la fin du litige, puis comme les pièces. Aucun chiffre | aucune | l'ASBL tranche, avec la durée d'un litige |
| Trace d'une lecture par une administratrice, avant une confirmation ou un accord | écrit : cinq ans, avec le journal des gestes | aucune | décidé par délégation du PO, à confirmer par l'ASBL (question 36) |
| Déclaration du syndic qui dépose un PV à la place d'une autre personne | écrit : comme l'acte, donc comme le PV | aucune | décidé par délégation du PO. Trop long pour un nom : [§ 1](#le-pv-déposé-à-la-place-dune-autre-personne) |
| Observation d'un occupant | écrit : effacée quand le PV est transmis, sinon quatre mois au plus après l'assemblée. Un litige n'y change rien | par analogie avec 3.92 § 3 [2] | délégation du PO (G21), à confirmer par l'ASBL |
| Noms et adresses lus pour convoquer sans syndic | écrit : voir [§ 1](#convoquer-sans-syndic) | trente jours, par analogie avec 3.87 § 12 [2] | délégation du PO, sauf la lecture de l'adresse, gardée par le PO |
| Trace d'un avertissement | écrit : comme l'acte | aucune | la durée de l'acte suffit : elle n'a de sens qu'avec lui |
| Identifiant de la personne qui a confirmé un avertissement | écrit : comme l'acte, à côté de lui et hors de la preuve ([ADR 0067](../adr/0067-preuve-signee-par-kongruenz.md#second-amendement-du-2026-12-27)) | aucune | aucun chiffre, et le modèle n'en parle pas à part : à confirmer par l'ASBL (DPO-10) |
| Bulletins et trace de séance | écrit : cinq mois après l'assemblée, ou à la transmission du PV si elle vient plus tard, douze mois au plus sans PV. Un litige qui attaque une décision : jusqu'à sa fin, plus un mois. Détail au [§ 1](#bulletins-et-trace-de-séance) | quatre mois : 3.92 § 3 [2]. Le reste : choix, sans source | trace des corrections effacée avec les votes : décidé par le PO le 2026-12-28. Les durées : délégation du PO (G17). À confirmer par l'ASBL (questions 19 et 61). **Aucune borne** si la fin du litige n'est jamais inscrite |
| Votes retenus par un litige que la sauvegarde restaurée ne montre pas | écrit : deux mois après la réouverture | aucune : choix, sans source | délégation du PO (ADR 0071) |
| Fiche sans titre, qui ne demande rien | proposé : cinq ans après le dernier titre, sauf dette ou litige ouvert | la prescription des charges, cinq ans, par résumé au registre des normes | **règle absente du produit** |
| Annonces, consultations, preuves d'envoi | proposé : cinq ans, comme les traces | aucune | **aucune durée écrite** |
| Traces de sécurité | cinq ans, écrit | aucune loi trouvée | question 36 du modèle |
| Empreinte d'une demande | écrit : trente jours | aucune : choix, sans source | délégation du PO (ADR 0067 et 0071) |
| Courriel en file | proposé : effacé à l'envoi, trente jours au plus s'il échoue | aucune | à écrire |
| Sauvegarde des données | proposé : quatre-vingt-dix jours au plus, dans l'Union | aucune | **rien n'est convenu** : à convenir avec Sluis |
| Sauvegarde des clés | proposé : trente jours au plus, dans l'Union | aucune | même réserve |
| Journal des gestes, lignes sur les votes notés comprises, gardé hors de la machine par Sluis | écrit : aussi longtemps que la plus ancienne sauvegarde, cinq ans au plus | ADR 0071 | à convenir avec Sluis |

**Sauvegardes et effacement.** Un effacement n'est complet qu'à la fin des sauvegardes : la réponse à la personne doit le dire. Le Comité européen demande une procédure pour les copies de secours, sans fixer de durée [11].
Deux cas, à ne pas confondre :

- **Une fiche** a sa propre clé. La clé détruite, la fiche ne se lit plus, une fois finie la dernière sauvegarde des **clés** : trente jours au plus, si la proposition tient.
- **Une observation, un bulletin** n'ont pas de clé à eux. Ils partent de la base, mais restent dans la sauvegarde des **données** jusqu'à sa fin : quatre-vingt-dix jours au plus, si la proposition tient.

**Pourquoi le journal doit durer autant.** Après une restauration, c'est lui qui dit quels effacements refaire. Plus court que la plus ancienne sauvegarde, il laisserait revenir une donnée effacée, ou effacerait des votes qu'un litige retient.

### Le syndic sortant

Décision du PO du 27/12 : l'effacement attend la remise du dossier, sans limite de temps. Le modèle précise (A5, M3) : une remise **complète**, avec une pièce ou une explication pour chaque élément. Déclarée incomplète, elle
s'inscrit, ferme la lecture du dossier et laisse la liste de ce qui manque. Elle ne libère pas l'effacement.

| Cas | L'effacement attend la remise complète ? | Lecture de 90 jours |
|---|---|---|
| Mandat échu, révoqué ou fini par une démission | oui | oui |
| Représentant parti d'une société syndic, même si la société reste syndic | oui, pour cette personne | oui |
| Décès, dissolution | non : aucune remise n'est attendue | non |
| Titre clos pour erreur de saisie | non : aucune passation ne s'ouvre | non |
| Déjà sortant, puis décès ou dissolution avant la remise | **pas tranché** : la remise reste attendue, faute de geste (question 51) | jusqu'à son terme |

Une autre raison, un titre en cours ou une désignation de mandataire, garde son effet dans tous les cas (A5). **Proposé** pour le dernier cas : ne plus rien attendre, comme pour un décès en cours de mandat.

Avis du DPO :


- **La base.** L'article 3.89 § 5, 7° impose au **syndic** de transmettre sous trente jours [2]. Il n'impose pas à l'ACP de garder la fiche du syndic. L'exception
  « obligation légale » (article 17, § 3, b) est donc fragile. La plus solide est **« constater, exercer ou défendre un droit en justice »** (article 17, § 3, e) [1] :
  l'ACP doit pouvoir le retrouver pour réclamer son dossier.
- **Ce qui adoucit.** Il peut se libérer seul, à tout moment : expliquer chaque manque suffit, même après les 90 jours.
- **La limite.** « Nécessaire » s'arrête un jour. Un syndic qui n'explique jamais serait retenu à vie. Cela heurte l'article 5, § 1, e [1].
- **Recommandé.** Garder la règle du PO, et ajouter une fin : le premier de ces moments.
  1. La remise complète, par une pièce ou une explication pour chaque élément. C'est la seule fin écrite.
  2. Le dossier reconnu complet par le syndic suivant ou par l'ACP.
  3. Un an après la fin du mandat, ou du titre du représentant parti, sauf si l'ACP écrit qu'un litige est ouvert ou préparé. Elle le redit chaque année. L'année est un choix, sans source.
- **Moins de données.** Pendant ce temps, seuls le nom et l'adresse servent. Le téléphone peut partir tout de suite.
- **Il peut contester.** Le refus lui donne la raison, ce qui y met fin et ses recours : c'est écrit au contrat.
- **Sa copie.** L'écran rappelle au syndic agréé de prendre une copie de ce qu'il doit garder (M3). **Proposé** : dire « les pièces des décomptes et l'état du patrimoine », et non « le dossier ». Plus serait trop
  (article 5, § 1, c) [1]. C'est la question 64 du modèle.

Cela nourrit la question 51 du modèle. Les moments 2 et 3 sont des règles nouvelles : au PO de décider.

## 7. Partages et transferts

| Vers | Ce qui part | Constat |
|---|---|---|
| Sluis | tout, en grande partie chiffré ; journaux sans nom ; journal des gestes avec identifiants | un identifiant reste une donnée personnelle. Le contrat doit couvrir aussi ces journaux |
| Kongruenz | rien | le code est dans KoproGo. La preuve ne porte ni nom, ni montant, ni texte |
| Second administrateur, pour une fin de titre | motif, jour dit, sorte de pièce ; le PV signé s'il révoque ; la lettre de démission ou l'acte de décès, jusqu'à la confirmation | c'est une lecture dans le produit, pas un transfert |
| Autre administratrice, pour un jugement inscrit par un syndic partie au procès | ce jugement et ce qui est inscrit, jusqu'à l'accord | de même. Rien d'autre du litige |
| Relais de courriel | adresse, objet, texte sans montant ni IBAN ; lien d'activation | dans l'Union, déjà écrit |
| Notaire | un dossier de vente | il en devient responsable. Un lien retiré ne reprend pas une copie déjà faite |

**Hors de l'Union.** Rien n'est prévu. Un transfert n'est permis qu'aux conditions du chapitre V (articles 44 à 49) [1]. Un accès à distance depuis un autre pays
peut en être un : **non vérifié**, à traiter comme tel. L'exigence est maintenant écrite, comme proposition à convenir avec Sluis ([sécurité](securite.md)) : données, clés, sauvegardes, journaux, relais et accès de l'exploitant restent dans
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
- **Pour le compte, la fiche et la sécurité** (TR-20 à TR-26), l'ASBL est responsable : ses 72 heures partent dès qu'elle sait.
- **Le portail de l'Autorité** demande un compte au nom du responsable, avec un rôle à attribuer d'avance. La partie 1 peut s'envoyer sans ce compte, avec le numéro d'entreprise. La partie 2 l'exige, dans
  les vingt et un jours [9]. Une petite ACP bénévole n'y pensera pas : à préparer à l'entrée dans KoproGo.
- **ACP sans syndic** : personne n'est désigné pour notifier. **Recommandé** : le contrat autorise l'ASBL à le faire au nom de l'ACP.
- **Un essai** de l'alerte avant la première donnée réelle.

### Fin de vie

Au terme du service, le sous-traitant rend ou efface les données, au choix du responsable, et détruit les copies, sauf si la loi impose de garder (article 28, § 3, g) [1].

| Cas | Ce qui existe | Ce qui manque |
|---|---|---|
| Une ACP quitte KoproGo | l'export des comptes en CSV ; les pièces, une par une ; un changement de syndic est couvert (M3, M6), l'ACP reste alors dans KoproGo | dans le produit, **après la 0.1.0** : un export complet, actes, PV, pièces, fiches, preuve, puis l'effacement de l'ACP. **Avant toute donnée réelle** : une procédure écrite de l'exploitant |
| Une ACP se dissout | l'état « close » (B10) | où vont les livres pour cinq ans au moins : l'acte de clôture désigne l'endroit (3.98 § 4) [2]. Puis l'effacement |
| KoproGo ou l'ASBL s'arrête | rien d'écrit | un préavis, l'export pour chaque ACP, qui détruit les clés et qui l'atteste |
| Changement d'hébergeur | rien d'écrit | l'annonce aux ACP, leur droit de s'opposer, l'effacement chez l'ancien |

**Accord avec le modèle (question 62).** Aucun écran n'est promis pour la 0.1.0. Mais le devoir naît au premier départ : sans procédure, l'ASBL ne pourrait pas tenir le contrat du § 2. Elle attend l'accord du PO (P-4) et
la réponse de l'ASBL (DPO-12). **Ce que la procédure doit dire**, proposé :

1. Qui demande pour l'ACP, avec quelle pièce, et comment on le vérifie.
2. Ce qui est rendu, sous quelle forme, dans quel délai, et comment on le remet sans courriel ouvert.
3. Ce qui s'efface, et ce que la loi fait garder, où et par qui.
4. Les fiches des personnes qui ont un titre dans une autre ACP restent.
5. Quand les copies de secours s'effacent à leur tour, et qui l'atteste par écrit.
6. Un essai sur une ACP fictive. Aucune commande du serveur ne le fait aujourd'hui : l'essai dira si une procédure à la main suffit.

Détruire les clés d'une ACP efface d'un coup ses pièces, ses fournisseurs et ses comptes chiffrés. Les votes et les soldes ne sont pas chiffrés : il faut aussi les supprimer de la base.

## 8. Ce que chaque rôle reprend

**Déjà repris**, lu dans les textes au commit `2ec26918`, rien n'est codé : les cinq décisions du PO du 2026-12-28 (stories 1.44, 4.27, 4.37, 4.38 et 6.46) ; le devoir d'informer (S4) ; usages, lecteurs, durées, base, source et droits dans `GET /moi/donnees` ; ses propres avertissements ; les recours dans chaque refus d'effacer ; la voie
écrite sans compte ; l'avis au dépôt d'une pièce ; la phrase de la convocation sur papier (FR-008) ; les observations, leurs lecteurs, leur fin et le conseil sous le champ (G21, FR-021) ; la fin des bulletins et de la trace de séance (G17, FR-023, FR-024, stories 4.27 à 4.31 et 4.33 à 4.35), hors du contenu haché, refaite après une restauration ; ses propres votes notés ; les lecteurs des sortes « assemblees » et « litiges » ; la preuve sans type ni nom ; l'empreinte d'une demande, trente jours ; tout dans l'Union
et l'alerte en vingt-quatre heures, à convenir avec Sluis ; la question du nom dans un PV, posée à l'ASBL (A5).

| Rôle | Reste à reprendre |
|---|---|
| Analyste | la fiche d'une personne décédée, une fois P-3 répondue |
| Architecte | dire dans « Mes données » les trente jours de l'empreinte d'une demande ; au contrat, dire « Pas encore fixée » pour les pièces d'un titre ; accorder la phrase « pv_a_la_place », qui nomme une personne, avec l'ADR 0067, le modèle (§ 13, règle 7) et le contrat, qui disent qu'une phrase ne cite jamais un nom |
| Scrum Master | une story d'information quand le PO aura répondu à P-1 ; la procédure de départ d'une ACP et celle de limitation, comme conditions de la première donnée réelle |
| UX | la page « Vos données dans KoproGo » et sa version à imprimer ; les textes de l'avis au dépôt, avec la lettre de démission, l'acte de décès, le jugement et la facture d'avocat : quoi masquer, et qui les lira, administratrice comprise ; le rappel de la copie du syndic agréé |

### À décider par le PO

Le PO n'a encore répondu à aucun de ces points. « Bloque » veut dire : aucune donnée réelle n'entre avant.

| N° | Question | Recommandation | Bloque une donnée réelle ? |
|---|---|---|---|
| P-1 | Fait-on une page d'information lisible sans compte, deux phrases dans le premier courriel et une feuille à imprimer ? | oui | **oui** : la personne doit être informée au premier message, un mois au plus après son inscription |
| P-2 | Met-on une fin au refus d'effacer un syndic sortant, ou le représentant parti d'une société syndic, qui ne complète jamais sa remise ? | oui : un an après la fin du mandat ou de ce titre, renouvelable avec une raison écrite. Fin aussitôt si la personne sortante décède, ou si la société est dissoute | **oui** pour la réponse, avec l'avis de l'ASBL. Le geste peut suivre : aucun cas ne naît avant la fin d'un mandat |
| P-3 | Efface-t-on d'office la fiche d'une personne qui n'a plus de titre ? | oui, cinq ans au plus après le dernier titre, sauf dette ou litige. Même règle après un décès | **oui** pour la durée, car elle se dit à la personne. **Non** pour le geste automatique : il doit exister avant la première échéance |
| P-4 | Accepte-t-on, pour une ACP qui part, une procédure écrite de l'exploitant, et l'export complet dans le produit après la 0.1.0 ? | oui aux deux | **oui** pour la procédure, écrite et essayée. **Non** pour l'export et l'effacement dans le produit |
| P-5 | Traite-t-on une demande de limitation par une procédure écrite, avec un geste plus tard ? | oui | **oui** pour la procédure. **Non** pour le geste |
| P-6 | Le motif, encore exigé au contrat, devient-il facultatif quand une personne demande son effacement ? | oui, facultatif | **oui**, par prudence : le droit vaut dès la première donnée, et le changement est petit |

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
| DPO-9 | Combien de temps garder données et clés sauvegardées, et le journal qui sert à refaire les effacements ? | quatre-vingt-dix et trente jours au plus, dans l'Union. Le journal : au moins autant que la plus ancienne sauvegarde. À convenir avec Sluis |
| DPO-10 | Combien de temps garder la fiche d'une personne sans titre, les annonces, la trace des lectures et l'identifiant de qui a confirmé un avertissement ? Et les pièces d'un titre, lettre de démission et acte de décès compris, et la déclaration de qui dépose un PV à la place d'une autre personne ? Les fins déjà écrites conviennent-elles, pour les observations, les bulletins et la trace de séance ? Et quelle borne pour un litige dont la fin n'est jamais inscrite ? | cinq ans au plus pour les trois premières, à raccourcir si rien ne le justifie. L'identifiant : comme l'acte. Pièces d'un titre : dix ans au plus après sa fin, à raccourcir si rien ne le justifie, surtout pour un acte de décès. La déclaration : comme l'acte, mais sans nom. Observations : PV transmis, sinon quatre mois. Bulletins et trace de séance : [G17](#bulletins-et-trace-de-séance). Litige jamais clos : aucune règle écrite, à trancher |
| DPO-11 | Le repère de sept ans vaut-il pour les comptes d'une ACP de moins de vingt lots ? | oui, par prudence, à confirmer |
| DPO-12 | Que deviennent les données si une ACP part, ou si le service s'arrête ? | une procédure écrite de l'exploitant avant toute donnée réelle : rendre, effacer, attester ; un préavis si le service s'arrête. L'export dans le produit vient après la 0.1.0 |
| DPO-13 | Qui remet la feuille papier, et qui répond aux demandes sans compte ? | le syndic remet, l'ASBL répond et transmet |
| DPO-14 | Une administratrice qui lit une lettre de démission, un acte de décès ou un jugement agit-elle pour l'ACP ? Qui tient la liste des personnes qui ont accès, et qui leur fait signer un devoir de secret ? | oui, par le contrat de DPO-2. L'ASBL tient la liste et fait signer, avant toute donnée réelle |

Au modèle, la question 51 rejoint P-2 : l'avis est au [§ 6](#le-syndic-sortant). La 60 rejoint P-1 et DPO-13, la 19 et la 61 P-3 et DPO-10, la 62 P-4 et DPO-12, la 63 P-5 et P-6. La 55 et la 64 ont un avis au § 1 et au § 6.

## 10. Sources et limites

Lues le 2026-12-27, et le 2026-12-28 pour les sources 12 à 20.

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
| 10 | [Comité européen, lignes directrices 1/2024 sur l'intérêt légitime](https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf), version 2.0 du 10 novembre 2026, points 70 à 78 | lu à la source, par extraits, en anglais. Force : interprétation officielle, pas une loi |
| 11 | [Comité européen, rapport 2025 sur le droit à l'effacement](https://www.edpb.europa.eu/system/files/2026-02/edpb_cef-report_2025_right-to-erasure_en.pdf), parties 4.2.1 à 4.2.6 | lu à la source, par extraits, en anglais. Force : recommandations non contraignantes |
| 12 | [Autorité, décision 41/2020](https://www.autoriteprotectiondonnees.be/publications/decision-quant-au-fond-n-41-2020.pdf), point 75 | lu à la source, par extraits. Pas de garde de tout par précaution ; la défense en justice est un but admis |
| 13 | [Autorité, décision 08/2019](https://www.autoriteprotectiondonnees.be/publications/decision-quant-au-fond-n-08-2019.pdf) | lu à la source, par extraits |
| 14 | [Autorité, vade-mecum pour les PME](https://www.autoriteprotectiondonnees.be/publications/vade-mecum-pour-pme.pdf) | lu à la source, par extraits. Force : conseil |
| 15 | RGPD, [considérant 27](https://www.cnil.fr/fr/reglement-europeen-protection-donnees) | lu dans la copie de la CNIL |
| 16 | [Note de doctrine, UCLouvain, 2024, n° 181](https://research.dial.uclouvain.be/bitstreams/2d5c2ae1-4a8f-4eed-a98b-17c045df7a7d/download), sur l'arrêt de la Cour de cassation du 2 mai 2024 | lu à la source. L'arrêt lui-même : non lu |
| 17 | [Syndic24, contester une décision](https://syndic24.be/guide/contester-decision-ag/) | lu. Force : faible, site pratique sans référence |
| 18 | [Ancien Code civil, livre 1er](https://www.ejustice.just.fgov.be/eli/loi/1804/03/21/1804032150/justel), articles 29 et 56 | lu à la source, par extraits. Force : loi |
| 19 | [Ancien Code civil, prescription](https://www.ejustice.just.fgov.be/eli/loi/1804/03/21/1804032155/justel), article 2262bis, § 1er | lu à la source. Force : loi. Son application à une action contre un syndic : non vérifiée |
| 20 | [Autorité, avis 97/2025 du 8 octobre 2025](https://www.autoriteprotectiondonnees.be/publications/avis-n0-97-2025.pdf), points 9 et 10 | lu à la source, par extraits. Force : avis sur un projet de décret, sur le transport de patients. Un indice par analogie, pas une règle |

**Non vérifié** :

- l'arrêté royal du 12 juillet 2012 et la prescription des charges : repris du registre des normes ;
- les devoirs propres d'un syndic professionnel, et ceux du comptable externe ;
- la prescription d'une action contre un syndic sortant ;
- une position de l'Autorité sur les observations d'occupants, ou sur la lecture d'adresses par qui convoque sans syndic : une recherche sur son site, rien trouvé ;
- l'arrêté royal du 20 juillet 2026, article 88 : repris du modèle et du registre des normes ;
- une décision de 2020 de l'Autorité sur les coordonnées de copropriétaires : connue par résumé, introuvable à la source ;
- ce que Sluis garde, où et combien de temps ;
- une règle belge sur les données d'une personne décédée : non trouvée, ni une position de l'Autorité ;
- une durée ou une position de l'Autorité pour la lettre de démission ou l'acte de décès d'un syndic : cherchée, rien trouvé ;
- que l'article 10 de la loi du 30 juillet 2018 couvre une administratrice qui lit un jugement pour l'ACP : cherché, rien trouvé ;
- une durée légale belge pour les bulletins, présences ou procurations : cherchée, rien trouvé ;
- qu'un accès à distance compte comme un transfert.
