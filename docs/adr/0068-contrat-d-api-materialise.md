# ADR 0068 : le contrat d'API est écrit d'abord, le code le rejoint

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences »,
  avec les deux derniers des « Quatre trous corrigés », ajoutés le même jour. Les treize premiers amendements sont décidés par
  délégation, sauf D11 et D13 dans le premier, décidées par le PO. Le PO les a acceptés le
  2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le quatorzième dit ce que le PO a retiré. Du quinzième au vingt-troisième, du 2026-12-27, ils sont décidés
  par délégation ; le dix-septième suit deux décisions du PO, et le vingt-troisième une.
  Du vingt-quatrième au vingt-huitième, du 2026-12-28, ils sont décidés par délégation.
  Le vingt-neuvième, du même jour, porte les décisions du PO, **à signer par lui**
- **Date**: 2026-12-24
- **Irréversible** : une rupture de `/api/v1`, dès qu'un tiers s'en sert
- **Track**: Software
- **Related**: #1046, [PRD](../conception/prd.md) § 9 bis, [contrat](../../openapi/koprogo.openapi.json)

## Contexte

Foyer exige que le contrat soit tenu par des machines avant tout découpage en stories. Le fichier
existe : 80 points d'API, le plafond fixé par le brief.

## Décision

1. **Le fichier fait foi.** Il s'écrit à la main et ne se régénère jamais depuis le code.
2. **Quatre contrôles**, posés avec le squelette et rouges au premier écart :

   | Contrôle | Ce qu'il voit |
   |---|---|
   | `utoipa` sur chaque route et chaque type, comparé au fichier | une route ou un champ en trop, en moins, ou d'une autre forme |
   | Schemathesis contre le vrai serveur | un code ou un corps non prévu, toute erreur 5xx |
   | client TypeScript généré, puis comparé | un écran écrit contre un ancien contrat |
   | `deny_unknown_fields` partout | un champ inconnu accepté en silence |

3. **Le contrat avance avec le code** : chaque route qui n'existe pas encore est listée comme « à
   venir ». La liste ne peut que rétrécir, et doit être vide à la release.
4. **Aucun identifiant d'ACP, aucune majorité, aucune part dans un corps** de demande. Ils viennent
   du chemin, du titre ou du calcul.

### Quatre trous corrigés

Accord de @gilmry le 2026-12-24. Le contrat garde ses 80 points d'API.

| Manque | Correction |
|---|---|
| Rien ne donnait le secret du second facteur, ni les codes de secours | `POST /moi/second-facteur` sans code donne le secret, une seule fois. Avec le code, il active et donne huit codes de secours, une seule fois |
| Aucun chemin pour un mot de passe oublié ou un lien expiré | `POST /activation` avec un courriel seul envoie un nouveau lien. La réponse est la même, que le courriel soit inscrit ou non |
| L'administratrice n'a pas de titre, et le contrat en exigeait un partout dans une ACP | `Titre-Id` est facultatif sur les 29 routes que la [matrice des rôles](../conception/matrice-des-roles.md) lui ouvre. Un contrôle compare les deux fichiers |
| Inscrire une ACP demandait une pièce, qui ne se dépose que dans une ACP | `POST /acps` reçoit le fichier. L'ACP et sa première pièce naissent ensemble |

Deux protections vont avec les deux premiers :

- un nouveau mot de passe ferme les sessions ouvertes et ne lève pas le second facteur ;
- un second facteur actif ne se remplace que depuis une session qui l'a passé. Sinon, une
  boîte de courriel volée suffirait à en poser un autre.

**Limite** : tant qu'une personne n'a pas activé son second facteur, sa boîte de courriel est sa seule
protection. Un syndic l'active donc avant son premier acte.

## Alternatives écartées

- **Générer le fichier depuis le code.** Il décrirait ce qu'on a fait, pas ce qu'on a décidé.
- **Contrat sans `utoipa`, avec des contrôles écrits chez nous.** C'est le choix de Kongruenz. Le
  kit a déjà l'autre, et le PRD validé le nomme.

## Conséquences

- Ajouter un point d'API demande d'en retirer un, ou de revoir le périmètre avec le PO.
- Changer le contrat se fait dans la même PR que le code, avec sa raison.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Le contrat a changé et garde ses 80 points d'API. Choix faits **par
délégation du PO**, sauf mention.

1. **`Titre-Id` est facultatif sur 30 routes**, et non plus 29 : `POST /jugements` s'ajoute, puisque l'administratrice
   inscrit un jugement (D13, **décidé par le PO**).
2. **Deux routes renommées** avant tout usage : `…/departs` devient `…/presences`, qui note aussi une arrivée et une
   correction (D11, **décidé par le PO**) ; `…/declaration-bce` devient `…/preuves-du-syndic`.
3. **Un refus dit sa règle** : 403 porte `regle`, et une forme refusée porte `champ`.
4. **Deux contrôles de plus**, dès maintenant, dans le gate `conception` :

   | Contrôle | Ce qu'il voit |
   |---|---|
   | [parcours](../conception/parcours.json) joués sur le contrat et la matrice | un identifiant que la personne n'a jamais reçu, un appel que son titre ne permet pas, une route que personne n'utilise |
   | calculs des exemples | une somme, une part, une majorité ou un IBAN faux dans un exemple |

**Limite** : le parcours ne joue ni l'état d'un mandat, ni les dates, ni les refus. Cela revient aux tests du code.

## Second amendement du 2026-12-24

Décidé **par délégation du PO**. Toujours 80 points d'API, et `Titre-Id` facultatif sur 30 routes.

1. **Tout ce qui s'envoie a une borne** : textes, listes, nombres, pages. Ce que le serveur compose n'en a pas dans le
   contrat : un plafond y serait faux. Sa taille est mesurée par le gate `mesure`.
2. **Deux refus ont un code fixe** : `second_facteur_requis` et `code_recent_requis`. L'écran sait quoi proposer.
3. **Cinq cas de plus passent par des routes existantes** : dette de reprise payée, argent reçu sans lot, avoir remboursé,
   décompte après la vente, appel renvoyé.
4. **Le calcul des exemples les connaît** : un solde retire la part d'un appel renvoyé, et ajoute le roulement rendu à
   l'ancien titulaire.

**Limite** : aucun exemple du contrat ne montre encore un appel renvoyé, ni le décompte d'un ancien titulaire. Ces calculs
sont prouvés par les seuls tests du gate.

## Troisième amendement du 2026-12-24

Après la validation croisée. Décidé **par délégation du PO**. Toujours 80 points d'API.

1. **Limite précédente, en partie levée** : le contrat montre maintenant le décompte de l'ancien titulaire, un appel passé
   à l'acheteur, une vente entre deux exercices, des travaux et un exercice clos avec un impayé. Il ne montre toujours
   aucun appel **renvoyé** : ce calcul-là reste prouvé par les seuls tests du gate.
2. **Le gate calcule depuis la règle du modèle**, jamais depuis la valeur écrite dans l'exemple. Un montant de départ que
   le contrat n'explique pas doit figurer dans les exemples chiffrés du modèle. Sinon, il est refusé.
3. **Une exigence sans route se déclare**, une à une, avec sa décision. Il n'y en a qu'une : FR-050, la commande du serveur
   ([ADR 0069](0069-identite-et-donnees-personnelles.md#troisième-amendement-du-2026-12-24)). Elle garde ses critères,
   ses quatre classes de tests et sa story. Si une route la servait, le gate le refuserait.
4. **Six contrôles de plus** :

   | Contrôle | Ce qu'il voit |
   |---|---|
   | bornes | un texte, une liste ou un nombre envoyé sans limite |
   | champs de calcul | jour de l'acte ou de la jouissance, roulement permanent, nature d'un appel rendus facultatifs |
   | coordonnées | une adresse ou un courriel rendu à une autre personne que l'administratrice |
   | lectures et écritures | un copropriétaire qui lit la part des autres, un commissaire ou un dépannage qui écrit |
   | montants | une table du PRD ou du modèle qui ne se recalcule plus, un montant de story venu de nulle part |
   | stories | une story placée avant celle qu'elle attend, un `@security` sans défaut à remettre |

**Limites** : une règle écrite en phrase ne se contrôle pas ainsi, et un montant isolé dans une phrase non plus. Remplacer
« à la clôture » par « à la fin de l'exercice » passe. Un contrôle sur les mots casserait à chaque reformulation : c'est le
travail d'une relecture. Un montant de story remplacé par un autre montant du PRD passe aussi.

## Quatrième amendement du 2026-12-24

Décidé **par délégation du PO**. Toujours 80 points d'API. Quatre contrôles de plus dans le gate `conception` :

| Contrôle | Ce qu'il voit |
|---|---|
| limite de demandes | une route sans réponse 429 ; une route connectée qui ne dit pas `trop_de_demandes`, ou combien attendre |
| champ exigé avec un autre | un parcours qui envoie `vente` sans `constat`, ou l'inverse. Le gate lit « Exigé avec « … » » dans la description du champ |
| vente lue des deux côtés | une date ou une procuration qui diffère entre l'exemple du vendeur et celui de l'acheteur |
| procuration à vérifier | un signalement qui ne reprend pas la déclaration envoyée, ou une assemblée hors de la période |

Pourquoi lire la description : `constat` est facultatif au schéma, car une détention inscrite sans vente n'en a pas. Un test échoue si
la phrase disparaît du contrat.

**Limites** : ce contrôle ne porte que sur les identifiants, seuls champs que les parcours suivent. Les exemples d'une vente
se comparent par leur nom, `vendeur_x` et `acheteur_x`. Le gate ne voit pas si le serveur applique la limite : c'est la
story 1.8.

## Cinquième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API : `POST /personnes` porte aussi le courriel d'une fiche. FR-050 reste
la seule exigence sans route. Cinq contrôles de plus dans le gate `conception` :

| Contrôle | Ce qu'il voit |
|---|---|
| exemples exigés | un refus ou un envoi attendu sans exemple nommé, ou avec un autre code |
| code cité | un document qui cite un code absent du contrat, sous un autre statut, ou un nom d'exemple pris pour un code |
| courriel connu | un refus qui dit qu'un courriel est déjà pris, ailleurs qu'à l'administratrice ; un refus ou une annonce qui en montre un |
| geste sur une fiche | un champ de plus que le courriel, ou un motif facultatif |
| annonce à poster | l'annonce rendue par une autre route que celle du geste |

**Limites** : le gate lit des textes d'exemple. Il ne voit ni l'ordre des vérifications dans le serveur, ni la durée d'une
réponse. Il ne vérifie pas que le PRD et le contrat disent la même règle : cela se relit.

## Sixième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API : `POST /personnes` corrige aussi l'adresse d'une fiche. Le gate
`conception` a un contrôle de plus, `sensibles`, et trois contrôles étendus :

| Contrôle | Ce qu'il voit |
|---|---|
| gestes sensibles | une route de la liste de FR-003 sans refus `code_recent_requis` en exemple, ou qui ne dit pas « quinze minutes » ; une route qui l'exige hors de la liste ; une liste différente dans le PRD ou dans `securite.md` |
| exemples exigés | l'adresse corrigée, et l'envoi de deux choses à la fois |
| geste sur une fiche | l'adresse avec un autre champ, ou sans motif ou version |
| annonce à poster | une adresse corrigée annoncée par courriel, donnée à poster à une ACP, ou qui montre une adresse |

**Limites** : la correspondance entre un geste et sa route est écrite dans le gate. Un geste neuf dans FR-003 le fait échouer
tant qu'on ne lui donne pas sa route. Le gate ne voit pas si le serveur applique le délai : chaque story le prouve.

## Septième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API.

1. **Un constat créé répond 201**, qu'il s'agisse d'un transfert ou d'une correction des premiers titulaires. « Sans suite » répond
   200 : il ne crée rien à confirmer. Le contrat ne s'adapte pas au gate : c'est le gate qui distingue les deux natures.
2. **`GET /moi/donnees` rend `apres_correction`** : les paiements et l'avoir d'une personne remplacée, sans appel, ni pièce, ni nom
   d'une autre personne.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| exemples exigés | les refus de la reprise, de la correction, de la clôture, des notes de crédit et d'un lot sans titulaire ; les deux constats de correction en 201. Deux exemples ne sont plus exigés : leur règle a été retirée (C8) |
| calculs des exemples | une correction, et l'avoir de la personne remplacée |
| montants du PRD | les cas b, g, h, i et j de la correction et des notes de crédit (FR-043) |
| annonces | les dix natures qui ont une règle de lecture propre |
| lectures à relire | la liste fermée des seize lectures, la même dans la table des changements et dans celle à relire, et le même nombre écrit dans la matrice et dans l'architecture |

**Limites** : les cas a, c, d, e et f sont exigés, pas recalculés. Une règle dite en toutes lettres, sans exemple ni montant, n'est
pas relue par le gate : une recherche de mots casserait à la première tournure.

## Huitième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| exemples exigés | six refus : qui a constaté et confirme, autre personne que celles du constat, titulaires d'un lot né d'une correction, titre de syndic trop récent, lot sans remplaçant, remplaçant différent ; la demande qui renumérote un lot ; le constat d'un lot sans titulaire |
| annonces | `titulaires_inscrits` |
| corrections | la situation de chaque exemple, reprise inscrite ou non, lot sans titulaire, est dans une liste fermée du gate. Elle ne se déduit plus d'une date. Un exemple inconnu est refusé |
| acte de base corrigé | un lot retiré sans remplaçant ; un ancien lot cité qui n'existe pas ; un lot renuméroté dont la nature ou les quotités changent |
| quinze jours | un constat montré trop tôt après un titre de syndic ou après les premiers titulaires ; un refus qui ne dit pas le bon jour |
| parcours | des titulaires inscrits sans vente sur un lot qui en a ; une confirmation sans constat, ou d'un constat dit « sans suite » ; la personne qui a constaté et qui confirme ; d'autres personnes que celles du constat ; un constat qui ne dit pas que les quinze jours sont passés |

Une étape de parcours peut porter deux champs de plus : `nomme`, les personnes que le constat désigne sans fiche, et `quand`, le temps
écoulé avant elle.

**Limites** : le contrat n'a pas de champ qui dise si la reprise est inscrite. Le gate le lit dans le nom de l'exemple. Il ne compare
ni les droits, ni les parts, ni l'écriture d'un nom. Dans un parcours, le délai est dit, pas mesuré.

## Neuvième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| exemples exigés | cinq refus : titre inscrit ou confirmé par qui l'a préparé, acte de base validé par qui l'a écrit, numéro de lot repris par un autre, fiche d'une administratrice, mandataire inscrit pour soi |
| annonces | `mandataire_inscrit`, `decision_annulee`, `paiement_contre_passe` |
| gestes sensibles | treize routes |
| validation | le modèle, le PRD et le contrat disent la même règle sur tout acte de base, sans condition de plus |
| parcours | plusieurs administratrices ; qui a tenu la séance, déposé le PV ou la requête, ou préparé la délégation, et qui inscrit ou confirme ce titre ; qui a écrit ou corrigé un acte de base et le valide après le premier titre de syndic. Un jugement est libre ; toute autre pièce déposée l'est jusqu'à ce titre |

**Limites** : un parcours ne dit pas la nature d'une pièce. Le gate prend pour jugement celle qu'un jugement inscrit cite. Le contrat ne
rend pas l'auteur d'un brouillon d'acte : l'écran l'apprend par le refus.

## Dixième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| exemples exigés | un refus, à l'envoi et à la correction : la pièce citée par un brouillon d'acte de base n'a pas été déposée à cette fin |
| lectures à relire | dix-sept lectures |
| pièce d'un brouillon | le modèle, le PRD, l'envoi et la correction disent la même règle ; la lecture d'une pièce dit jusqu'à quand elle s'ouvre |
| parcours | un acte de base qui cite une pièce qu'aucune administratrice n'a déposée ; une administratrice qui lit la pièce d'un acte sans avoir à le valider |

**Limites** : un parcours ne dit pas la nature d'une pièce. Le gate vérifie qui l'a déposée, pas qu'elle est de nature « statuts ».

## Onzième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API. Le contrat a été relu d'après tous les écrans de la maquette v2.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| refus | chaque refus du domaine porte sa raison, un mot fixe, et le champ de la demande qu'il désigne |
| noms | une personne rendue sans son nom ; un champ que l'avis de sécurité ferme et qui réapparaît |
| assemblées | un point, une présence ou un vote dans un état qui contredit l'assemblée |
| comptes | une somme due hors des sommes à payer, un avoir rendu sans le compte dit, une correction montrée sans ce qu'elle remplace |
| dossiers | une preuve rompue sans sa première entrée, une passation ou une vente en retard qui ne le dit pas, un dossier remis sans son jour |
| exemples exigés | les états que l'écran montre : preuve rompue, avec et sans nom ; remise refusée ; liste filtrée, liste vide |
| annonces | `remboursement_autre_compte` |
| gestes sensibles | quatorze routes, et ce nombre dans la sécurité et la matrice |
| lectures à relire | vingt lectures, et ce nombre dans le projet, la feuille de route et le sommaire des stories |

**Un gate de plus, `maquette`.** Il rejoue sans navigateur la couverture de la maquette v2 : ce que ses scènes ont montré, comparé au
contrat, à la matrice, aux parcours et aux stories. Le contrat vient de changer et les écrans ne l'ont pas encore suivi : ce gate est
rouge aujourd'hui.

| Quand le rendre obligatoire | Pour | Contre |
|---|---|---|
| Tout de suite | rien ne passe | aucun commit de conception ne passe avant les écrans |
| Plus tard, sans le lancer | rien à lire | le trou s'oublie |
| **Lancé et affiché à chaque fois, obligatoire après la passe du Chercheur UX (retenu)** | l'écart se lit à chaque passage | une personne doit retirer la ligne qui le rend facultatif |

Le gate dit « pas encore obligatoire » dans sa sortie et dans la dernière ligne de `harness/ci.sh`. Il ne dit jamais « vert » à la place
d'un rouge. Le jour où il est vert, il devient rouge s'il est encore marqué facultatif : la marque ne peut pas rester.

**Limites** : la couverture lit une trace enregistrée. Elle voit qu'elle est périmée, elle ne la rejoue pas : il y faut un navigateur.
Le gate `conception` lit des exemples, pas un serveur : un nom rendu à qui n'y a pas droit se prouvera par les tests `@security`.

## Douzième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API, quatorze gestes sensibles et vingt lectures à relire.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| annonces | `avoir_rendu` remplace `remboursement_autre_compte` : un avoir rendu s'annonce quel que soit le compte |
| exemples exigés | une pièce d'une autre nature refusée au remboursement ; une pièce de remboursement refusée comme commune ; l'annonce pour les deux comptes |
| pièces de remboursement | la nature manque au dépôt, à la lecture ou au filtre ; elle entre dans un dossier remis ; une telle pièce est commune, ou citée par un autre acte ; un avoir rendu montre à la fois la pièce et qu'elle est réservée, ou ni l'un ni l'autre |

**Limites** : le gate lit des exemples. Qui ouvre une pièce se prouvera par les tests `@security`.

## Treizième amendement du 2026-12-25

Décidé **par délégation du PO**. Toujours 80 points d'API.

**Le gate `maquette` est obligatoire.** Les écrans suivent la conception finale depuis le commit `b103d2de`, et `OBLIGATOIRE` est vrai
dans `harness/maquette/gate.py`. Un trou de couverture ou une trace périmée arrête `harness/ci.sh`. Ce que le onzième amendement disait
d'un gate rouge et facultatif ne vaut plus. Toute modification du contrat ou de la matrice demande donc de rejouer la maquette dans un
navigateur, dans le même commit.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| exemples, mandat | un syndic qui dépose une pièce ou rend un avoir à une date hors de son mandat |
| exemples, remise | un refus de remise qui ne nomme pas les éléments manquants du dossier ouvert ; une remise acceptée qui en tait un |
| textes | second facteur retiré, accès fermé, courriel changé : le texte de l'exemple n'est pas celui de `securite.md`, aux dates près |
| exemples exigés | un avoir rendu sur un autre compte sans demande ni confirmation : un seul refus, qui nomme les deux |

**Limites** : une annonce ne nomme pas toujours qui agit, et un mouvement ne le dit jamais. Le contrôle du mandat ne lit donc que la
personne qui dépose une pièce et celle que nomme le résumé d'un remboursement.

## Quatorzième amendement du 2026-12-26

Décidé **par le PO** pour le premier point. Toujours 80 points d'API et quatorze gestes sensibles.

1. **Retiré** : le délai imposé à un nouveau titre de syndic avant son premier constat est supprimé (C8). Avec lui partent, du huitième
   amendement :
   - le refus « titre de syndic trop récent » parmi les exemples exigés. Cinq refus de cette ligne restent exigés ;
   - la ligne « quinze jours » de la table des contrôles ;
   - dans la ligne « parcours », le constat qui devait dire que les quinze jours sont passés, et le champ `quand` d'une étape. Le champ
     `nomme` reste.
2. **Un contrôle de plus**, qui n'ouvre et ne ferme aucun droit :

| Contrôle | Ce qu'il voit de plus |
|---|---|
| droits de lire | une case ouverte ou fermée dans la matrice, pour une route qui lit, sans la même décision dans le gate ; une route qui lit, inconnue du gate |

Les « lectures à relire » des amendements précédents sont les vingt lectures que le PO a gardées le 2026-12-26.

**Limites** : ce contrôle compare des cases. Il ne lit pas ce que « partiel » recouvre, et ne prouve pas que le serveur applique la matrice :
les tests `@security` le feront.

## Quinzième amendement du 2026-12-27

Décidé **par délégation du PO**, pour suivre les règles du modèle du même jour. Toujours 80 points d'API et quatorze gestes sensibles.

1. **Une seule forme pour les six avertissements** du modèle. Les règles passent d'abord. Ensuite, 409 `avertissement_a_lire`, avec le cas, les
   situations et la phrase. La personne confirme : la même demande revient avec `avertissement_lu`. La trace est dans l'acte, `avertissements`.
2. **Aucune route neuve.** Corriger une vente confirmée passe par les routes de constat. Aucune route ne crée une écriture corrective, et
   aucun montant ne s'envoie.
3. **Un treizième parcours** : un PV signé avant la fin du mandat, déposé après.

| Où dire qu'un avertissement est à lire ? | Pour | Contre |
|---|---|---|
| Une route « vérifier avant » par acte | l'écran prévient tôt | six routes, au-delà de 80 ; la situation peut changer entre les deux appels |
| Un champ dans la réponse, après l'acte | simple | l'acte est déjà inscrit |
| **Un 409, puis la même demande confirmée (retenu)** | rien n'est inscrit avant la lecture ; une seule forme pour l'écran | un aller-retour de plus |

| Contrôle | Ce qu'il voit de plus |
|---|---|
| avertissements | une route sans son cas, un cas ailleurs que sur sa route, une liste ouverte, une trace absente de l'acte ou qu'aucune lecture ne rend |
| mandat échu | un geste permis à un syndic échu, sauf la remise ; un reste de l'ancien motif d'urgence |
| écritures correctives | une somme qui n'est pas nulle, une ligne fausse, un exercice clos mal nommé, un montant montré à l'administratrice |
| corrections de vente | un partage ou un transfert qui ne suit pas les dates corrigées |

**Limite** : le contrôle prouve la forme et les calculs des exemples. Que le serveur les suive se prouvera avec le code.

## Seizième amendement du 2026-12-27

Décidé **par délégation du PO**, pour suivre le modèle et la sécurité du même jour. Toujours **80 points d'API**, aucune route neuve, quatorze gestes sensibles.

| Sujet | Ce que le contrat dit de plus |
|---|---|
| Titre né d'une décision | `assemblee_le` et `convoquee_par`, à l'administratrice seule ; comparés à la confirmation ; un seul titre par décision |
| Homonymes | 409 `homonymes_a_voir` avec les fiches ; la même demande revient avec `homonymes_vus` |
| PV | la signature nomme le document signé ; périmé : 409 `etat_change`, « pv_perime » |
| Passation | état « fermée », `lecture_jusqu_au`, forme réduite après la lecture, deux refus d'une remise incomplète |
| Pièces | 409 `piece_alteree` ; part et réserve dans les raisons de `quota_atteint` ; « lecture_finie » |
| Vente corrigée à confirmer | personnes, pièce, dates, et si une procuration change ; aucun montant |
| Toute route qui écrit | 403 `origine_refusee`, dit une fois dans l'introduction et montré sur les trois routes de session |
| Débit | limites par origine sur les liens, réserve par ACP |

**Un avertissement lu** : la personne qui l'a lu est gardée en base. L'API ne la montre **à personne**. Qui lit l'acte lit le cas et le moment.

**L'ouverture d'un accès n'a aucune route** : seule la commande du serveur s'en sert.

| Contrôle | Ce qu'il voit de plus |
|---|---|
| passation | une forme réduite qui montre une pièce ou un nom ; une fin de lecture mal comptée |
| titres | un titre né d'une assemblée sans son jour, ou montré à un autre rôle |
| refus de sécurité | une route de session sans refus d'origine ; une route de fichier sans refus d'une pièce altérée |

**Limite** : comme avant, le contrôle prouve la forme des exemples, pas ce que fera le serveur.

## Dix-septième amendement du 2026-12-27

Le principe « KoproGo obéit » et le titre d'un syndic élu « sans quorum » ou « selon le PV » sont décidés **par le PO** le 2026-12-27. Le reste est décidé
**par délégation du PO**. Toujours **80 points d'API**, aucune route ajoutée ni retirée, quatorze gestes sensibles. Il remplace le point 1 du quinzième.

1. **Un mécanisme, étendu.** Le 409 `avertissement_a_lire` existait pour six cas. Il sert maintenant les vingt et un actes du modèle, sur vingt-cinq routes,
   groupés par acte. Son déroulé est dans l'[architecture, § 5](../conception/architecture.md#5-écran).
2. **`avertissement_lu` porte l'empreinte de ce qui a été montré**, et non plus un simple « oui ». Un fait changé ramène l'avertissement.
3. **Vingt mentions**, liste fermée, pour ce qui manque sans risque légal.
4. **Chaque refus est classé dans l'un des cinq cas**, dans `x-cas-de-refus`. Un refus sans cas est rouge.
5. **Préparer un titre** : le champ `preparer` ([ADR 0065](0065-acces-tenu-par-le-type-et-par-la-base.md#vingtième-amendement-du-2026-12-27)).
6. **408, 413 et 415** sont déclarés : le premier sur les 80 routes, les deux autres sur celles qui reçoivent un corps.
7. **`GET /moi/donnees`** dit, pour chaque sorte de donnée, l'usage, les lecteurs, la durée et la source, puis les recours. Une durée non décidée se lit
   « Pas encore fixée. »

| Que renvoie la personne qui continue ? | Pour | Contre |
|---|---|---|
| « Oui » | simple | un fait apparu entre-temps passe sans être lu |
| La liste des situations lues | lisible | une valeur changée, comme un montant ou un jour, ne se voit pas |
| Un jeton gardé par le serveur | sûr | une table de plus, à purger, pour un message |
| **L'empreinte des faits montrés (retenu)** | rien à garder ; toute valeur changée se voit | une définition exacte à tenir dans le code |

| Contrôle | Ce qu'il voit de plus |
|---|---|
| avertissements | une situation du modèle absente, une phrase changée, un ordre faux, un fait que la liste n'admet pas, une route sans moyen de continuer, une trace que l'acte ne rend pas |
| avertissements, suite | une mention hors de la liste, un refus hors des cinq cas, un oubli redevenu un refus |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Premier envoi, un fait à lire | 409, rien d'écrit, clé non usée | user la clé au premier envoi |
| Second envoi, même clé, bonne empreinte ; puis renvoyé | l'acte et sa trace ; puis la même réponse | écrire deux actes |
| Un montant de l'avertissement change entre les deux | 409, la nouvelle phrase | ne comparer que les situations |
| État dépassé et fait à lire ensemble | 409 `etat_change` | avertir d'abord |
| Deux seconds envois ensemble, clés différentes | un seul inscrit, l'autre jugé sur l'état neuf | calculer hors du verrou |
| Empreinte d'une autre personne, ou d'un autre objet | 409, à relire | ne pas y mettre la personne ou l'objet |
| Personne sans titre, empreinte juste | le refus ordinaire, sans aucune situation | avertir avant de vérifier le titre |

**Limite** : le gate prouve la forme du contrat et de ses exemples. Que le serveur suive ce déroulé se prouvera avec le code.

## Dix-huitième amendement du 2026-12-27

Décidé **par délégation du PO**. Il complète les points 1 et 2 du dix-septième. Toujours **80 points d'API**, aucune route ajoutée ni retirée.

1. **L'empreinte couvre aussi le contenu de la demande**, sans `avertissement_lu`. Ce qui s'inscrit est ce qui a été envoyé quand l'avertissement a été montré.
2. **Elle ne couvre que les faits montrés.** Un fait tu n'entre pas dans le calcul.
3. **Une seule mise en forme**, pour l'empreinte et pour la clé d'idempotence : la demande déjà lue selon le contrat, champs rangés par nom, sans espace, en
   UTF-8, listes dans leur ordre. Le détail est dans l'[architecture, § 5](../conception/architecture.md#5-écran).
4. **`avertissement_lu` ne compte pas** quand la clé compare deux demandes. Un autre contenu, avec la clé d'un acte inscrit, rend « cle_deja_servie ».
5. **Une remise incomplète se relit et se complète** par les deux routes de la passation. La forme réduite sert aussi avant le quatre-vingt-onzième jour,
   dès que la remise est déclarée incomplète. Un élément qui ne manque plus : 409 `etat_change`.
6. **Quotités corrigées** : une seule situation, « quotites_deja_utilisees », remplace celles de l'exercice clos et de la réserve appelée. Elle ne dit ni l'année,
   ni la réserve, ni un montant : le titre d'administratrice n'ouvre pas les comptes.

| Sur quoi calculer l'empreinte de la demande ? | Pour | Contre |
|---|---|---|
| Les octets reçus | rien à définir | un champ déplacé ou un espace ramène l'avertissement |
| Les champs jugés importants | court | une liste à tenir, par route, et un oubli ne se voit pas |
| **Toute la demande, mise en forme (retenu)** | aucun champ oublié ; une seule règle pour les vingt-cinq routes | une forme exacte à tenir dans le code |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Contenu changé entre les deux envois, mêmes situations, un test sur chaque route | 409, pour la demande reçue ; rien d'écrit | comparer sans la demande |
| Même demande, champs dans un autre ordre, avec des espaces | l'acte s'inscrit | calculer sur les octets reçus |
| Deux lignes d'une liste échangées | 409, à relire | ranger aussi les listes |
| Champ facultatif absent, puis envoyé | 409, à relire | oublier un champ dans la mise en forme |
| Un fait tu change entre les deux envois | la même empreinte, l'acte s'inscrit | calculer sur le fait tu |
| Acte inscrit, même clé, même demande, avec puis sans `avertissement_lu` | la même réponse, un seul acte | comparer aussi ce champ |
| Acte inscrit, même clé, autre contenu | « cle_deja_servie » | ne comparer que la clé |
| Remise incomplète au vingtième jour, puis relue | la forme réduite, avec ce qui manque | rendre le dossier entier ; ne plus rien rendre |
| Dernier élément expliqué, puis relu | remise complète, puis 403 | garder la lecture ouverte |
| Élément déjà expliqué, envoyé de nouveau | 409 `etat_change`, l'explication d'avant reste | remplacer l'explication |
| Quotités corrigées, une année close | la phrase, sans année, ni réserve, ni montant | nommer l'année |

## Dix-neuvième amendement du 2026-12-27

Décidé **par délégation du PO**. Il complète le point 4 du dix-huitième. Toujours **80 points d'API**, aucune route ajoutée ni retirée, aucun droit de plus.

1. **Une réponse rejouée ne rend jamais plus que ce que la personne peut lire au moment du rejeu.** Le résultat reste le même : code et identifiant de l'acte. Le
   corps se compose de nouveau, par la lecture ordinaire. Le serveur ne garde pas le corps. L'adresse d'un lien de vente se rend une seule fois, à la création.
2. **Une assemblée se remplace avant l'envoi de sa convocation**, par `remplace` dans `POST /acps/{acp}/assemblees`, par la personne qui la tient. Les points suivent.
   L'ancienne reste lisible, « remplacee », avec `remplace_par`. Détail : [architecture, « Qui peut quoi »](../conception/architecture.md#qui-peut-quoi).
3. **Une décision prise hors de KoproGo dit son jour.** `seuil_piece` va avec `seuil_assemblee_le`. Un acte modificatif la cite par `decision_anterieure`, avec le PV, le
   jour et le rang. Après l'inscription de l'ACP, les deux portent « assemblée tenue hors de KoproGo » et s'annoncent à tous, sans avertissement (A8).

| Que garder avec la clé ? | Pour | Contre |
|---|---|---|
| Le corps rendu la première fois | identique au premier | une seconde copie des données, à filtrer et à effacer |
| Rien : refuser le rejeu | court | une réponse perdue laisse la personne sans savoir si l'acte est inscrit |
| **Le résultat seul, le corps composé de nouveau (retenu)** | une seule règle de lecture, aucune copie | le corps rejoué peut être plus court |

| Changer le jour d'une assemblée préparée | Pour | Contre |
|---|---|---|
| La laisser, en préparer une autre | rien à écrire | tous les points à ressaisir, deux assemblées « en préparation » |
| Une route pour la modifier | direct | dépasse le plafond de 80 |
| **La remplacer (retenu)** | suit A2, les points suivent, l'historique se lit | un état et deux champs de plus |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Geste rejoué, mêmes droits | même code, même identifiant, un seul acte | inscrire deux fois |
| Remise déclarée incomplète, puis le même envoi rejoué | la forme réduite | rendre le corps de la première réponse |
| Geste rejoué, titre fini entre-temps | le refus ordinaire | chercher la clé avant de vérifier l'accès |
| Lien de vente créé, puis rejoué | 201, sans l'adresse | garder l'adresse avec la clé |
| Séance reportée avant l'envoi | une neuve avec les mêmes points, l'ancienne « remplacee », rien d'envoyé | perdre les points ; les doubler ; effacer l'ancienne |
| Remplacer une assemblée convoquée, ou déjà remplacée | 409 `etat_change`, rien d'écrit | ne pas relire l'état |
| Remplacer et convoquer au même moment | un seul des deux passe | lire l'état hors du verrou |
| Remplacer l'assemblée qu'une autre personne tient | 403 `titre_insuffisant` | ne vérifier que le droit de convoquer |
| Seuil avec son PV, sans jour ; puis avec un jour d'après l'inscription | 422 `champ_invalide` ; puis inscrit sans avertissement, marqué, annoncé à tous | oublier la marque ; avertir |
| Acte modificatif, assemblée hors de KoproGo après l'inscription | validé sans cet avertissement, marqué, annoncé à tous | n'annoncer que les décisions d'avant l'inscription |

## Vingtième amendement du 2026-12-27

Décidé **par délégation du PO**. Il accorde le contrat au modèle et au PRD. Toujours **80 points d'API**, aucun droit de plus.

1. **L'appel qui prend les derniers mois d'un budget porte le reste.** Roulement et réserve se comptent à part (C3).
2. **Le point qui change les quotités** prend la nature de la décision qui l'exige, s'il y en a une. « quotites » reste pour le changement voté pour lui-même.
3. **La période de l'assemblée ordinaire se lit 90 jours avant**, dans les échéances. Le schéma ne change pas : `avant_le` est le dernier jour de la période (G0).
4. **Une note de crédit sans pièce avertit comme une facture**, à la validation, par la même situation (A3, C19).
5. **« deja_remise » est un doublon** : cas 4 du modèle. « deja_convoquee » reste au cas 2, comme un appel déjà parti.
6. **Un jour d'assemblée à venir est refusé** partout où un acte cite une assemblée déjà tenue : seuil, budget, contrat, acte modificatif,
   titre de syndic, jugement qui vise une décision. 422 `champ_invalide`, « jour_a_venir », cas 4. Le jour même passe.
7. **Sur une route qui crée, l'avertissement est toujours rendu.** Un fait déjà lu ne se tait que sur un objet qui existe.
8. **Un constat en attente sur un lot divisé** se montre dans l'exemple « quotites_corrigees », seul avertissement de cette route.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Budget de 12 000,01 € et 600,00 € de réserve, quatre trimestres | trois fois 3 000,00 €, puis 3 000,01 € ; quatre fois 150,00 € | tronquer aussi le dernier appel ; ranger le reste dans la réserve |
| Période du 1er au 15 mars 2027, lue le 30 novembre, puis le 1er décembre 2026 | rien, puis l'échéance au 15 mars | compter depuis le dernier jour de la période |
| Assemblée ordinaire tenue | l'échéance n'est plus rendue | ne pas relire l'assemblée |
| Note de crédit sans pièce, validée | 409 `avertissement_a_lire`, « aucune_piece » ; puis inscrite, « sans pièce » | n'avertir que si le montant est positif |
| Seuil, budget, contrat, acte modificatif écrit ou corrigé, titre, jugement : assemblée demain, puis aujourd'hui, à 0 h 30 heure de Bruxelles | 422 `champ_invalide` ; puis accepté | comparer en temps universel ; refuser le jour même |
| Même personne, deux créations avec le même fait | l'avertissement les deux fois | chercher le fait lu sur l'ACP |
| Division d'un lot qu'un constat attend | 409 `avertissement_a_lire`, le lot est dit ; puis constat « à refaire » | diviser sans avertir |

## Vingt et unième amendement du 2026-12-27

Décidé **par délégation du PO**. Il accorde le contrat au modèle et au PRD sur l'assemblée et « toutes mes données ». Toujours **80 points d'API**, aucun droit de plus.

1. **Ce qui se lit en tenant la séance** s'arrête au PV transmis, et suit la personne qui la tient au moment de la lecture : `observations_occupants`,
   `resultat_avec_ces_voix`, et la trace de quatre situations de « resultat_du_vote ». Rien dans la réponse n'explique leur absence (G11, G21, § 13).
2. **Ces quatre situations sont une liste lue par la machine**, `x-tenue-de-seance` du schéma `AvertissementLu`. Le cas et la situation comptent ensemble.
3. **`sans_droit` a sa forme**, `VoixSansDroit` : la personne ou le lot, les voix écartées, la règle. KoproGo n'y affiche pas le sens du vote. Un vote contre
   ou une abstention est dans `nommes`, comme les autres (G12).
4. **Retiré** : un litige ne cite pas la décision qu'il attaque. Le jugement la cite (A7, vingt-troisième amendement).
5. **`GET /moi/donnees`** dit la base de chaque sorte, « (proposé) » tant qu'elle n'est pas validée. Il ajoute la sorte « avertissements », et la personne qui convoque sans
   syndic parmi les lecteurs de l'identité (FR-045).
6. **`MonAvertissement`** est une forme à part : `situations` peut y manquer, ce que `AvertissementLu` interdit. Il reste alors l'acte, le cas et le moment.
7. **La lettre d'une convocation sans syndic** dit qui a convoqué et, si c'est le cas, que cette personne a lu l'adresse (FR-008).

| Dire le sens d'un vote sans droit, s'il est contre ou une abstention ? | Pour | Contre |
|---|---|---|
| Un champ facultatif dans `sans_droit` | tout au même endroit | deux règles pour un même vote |
| **Dans `nommes` seulement (retenu)** | une seule règle pour tous (G12) | deux listes à lire |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Assemblée lue par la copropriétaire, le conseil et l'administratrice en dépannage, avant et après le PV | aucun des éléments du point 1, et la même forme que s'ils n'existaient pas | rendre une valeur nulle ou une marque |
| La même, lue par qui tient la séance, avant puis après le PV | présents ; puis absents | ne regarder que la personne |
| La personne qui tenait la séance n'en a plus le droit, PV pas transmis | absents | comparer à qui l'a ouverte |
| Avertissement groupé : « voix_sans_droit » et « deux_tiers_exactement », après le PV | la seconde seule | retirer l'avertissement entier ; tout laisser |
| « procuration_en_trop » au quorum, après le PV | la trace, avec l'acte | filtrer sur la situation seule |
| Vote sans droit : pour, contre, abstention, blanc | `sans_droit` de même forme les quatre fois ; `nommes` pour contre et abstention | ajouter le choix |
| « Toutes mes données » de qui a tenu la séance, avant puis après le PV | phrases ; puis acte, cas et moment | rendre une liste vide ; garder la phrase |

## Vingt-deuxième amendement du 2026-12-27

Décidé **par délégation du PO**. Il accorde le contrat au modèle et au PRD sur la fin d'un litige (C15, G15, FR-027). Toujours **80 points d'API**, aucun
droit de plus.

1. **`POST /acps/{acp}/litiges` prend trois formes** : un litige, sa fin sans jugement (`FinDeLitigeDemande`), l'annulation d'une fin (`AnnulationDeFinDemande`). Une fin se
   corrige par une autre, avec `remplace` (A2). Seul le syndic inscrit, comme avant.
2. **Sans pièce** : le même avertissement, « action_en_justice », « aucune_piece », et la marque « sans pièce ».
3. **Deux refus, cas 4** : jour à venir, 422 « jour_a_venir » ; litige déjà terminé, 409 `etat_change`, « litige_termine ». Une fin qui n'est plus en vigueur ne s'annule
   ni ne se remplace : 409 `etat_change`.
4. **En lecture** : `issue` a une valeur de plus, « termine_sans_jugement ». `fins` et `jugements` montrent chaque acte, avec son jour, son dépôt, son état, et celui qui le remplace.
5. **Un jugement** est toujours accepté sur un litige terminé sans jugement, et remplace sa fin. `remplace` corrige un jugement inscrit par erreur, même
   sur une autre décision ou un autre litige. L'administratrice ne cite ainsi qu'un jugement qu'elle a inscrit ; tout autre : 404. Sur un litige déjà jugé,
   sans `remplace` : 409 `etat_change`,
   la même réponse pour tous.
6. **La partie adverse** ne reçoit ni `pieces`, ni `mentions`, ni `avertissements`, sur le litige, sa fin et ses jugements. La liste est lue par la machine, `x-partie-adverse`. La
   réponse a la même forme, que ces éléments existent ou non. Ils manquent toujours dans le dossier de vente.

| Où écrire la fin d'un litige ? | Pour | Contre |
|---|---|---|
| Une route neuve | un seul corps par route | dépasse les 80 points d'API |
| `POST /acps/{acp}/jugements` | tout ce qui finit un litige au même endroit | ouverte à l'administratrice, et exige une pièce |
| **`POST /acps/{acp}/litiges` (retenu)** | mêmes personnes, même avertissement, même acte de départ | trois formes à distinguer |

| Que rendre à la partie adverse ? | Pour | Contre |
|---|---|---|
| Une phrase « élément non montré » | clair | dit qu'il y a quelque chose |
| Des listes vides | forme fixe | fausses, si une pièce existe |
| **Les champs absents, toujours (retenu)** | la même forme dans tous les cas | l'écran ne peut pas dire pourquoi |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Désistement daté d'hier, d'aujourd'hui, de demain, à 0 h 30 heure de Bruxelles | accepté, accepté, 422 « jour_a_venir » | comparer en temps universel ; ne pas comparer |
| Seconde fin ; fin après un jugement | 409, « litige_termine » ; le litige ne change pas | ne regarder que les fins ; ne regarder que les jugements |
| Fin annulée, puis nouvelle fin | « en_cours », puis « termine_sans_jugement » ; les deux se lisent | effacer la fin annulée ; garder le litige terminé |
| Annuler ou remplacer une fin déjà annulée, remplacée, ou remplacée par un jugement | 409 `etat_change` | ne pas relire l'état dans la transaction |
| Deux fins envoyées en même temps ; une fin et un jugement en même temps | une seule fin en vigueur ; le jugement en vigueur dans les deux ordres | lire hors du verrou |
| Jugement déposé par le syndic, puis par l'administratrice, sur un litige terminé sans jugement | accepté ; la fin est remplacée ; les parts suivent le jugement | refuser ; laisser la fin en vigueur |
| La même demande de l'administratrice, sur un litige en cours, puis terminé sans jugement | deux réponses de même forme, sans rien du litige | dire que la fin est remplacée |
| `remplace` de l'administratrice sur un jugement du syndic, puis sur un identifiant inconnu | le même 404 | dire « ce n'est pas le vôtre » |
| Litige et fin avec pièce, puis sans, lus par la partie adverse, copropriétaire puis membre du conseil | la même forme, sans aucun champ de `x-partie-adverse` | rendre une liste vide ; ne filtrer que le litige ; ne regarder que le titre |
| La même personne : liste des pièces, ouverture d'une pièce privée de la fin déposée sans `litige`, dossier d'une passation, réponse rejouée | rien ; 404 ; rien ; rien | ne filtrer que `GET /litiges` ; ne suivre que le champ `litige` de la pièce |
| Dossier d'une vente dont le vendeur est la partie adverse | ni partie adverse, ni pièce, ni marque, ni avertissement | rendre le litige tel que le syndic le lit |
| Fin inscrite, annulée, remplacée | aucune annonce, et aucune part ne change | annoncer comme une action |
| Fin inscrite par la copropriétaire, puis par l'administratrice ; litige d'une autre ACP | 403, 403, 404 | ne garder que la forme « litige » |

## Vingt-troisième amendement du 2026-12-27

La fin du mandat du syndic en place par deux administratrices suit une décision du PO (T10). Le reste, forme comprise, est décidé **par délégation du PO**. Il
accorde
le contrat au modèle sur les mandats, les litiges et la preuve. Toujours **80 points d'API**, aucun droit de plus.

1. **Fin du mandat du syndic en place** : `POST /acps/{acp}/titres/{titre}/cloture`, avec `preparer`, puis `a_confirmer`. Le serveur cherche la décision qui
   révoque. « Sans
   quorum » ou « adoptée selon le PV » : ces deux gestes, sinon 403 « titre_par_une_seule_personne ». La fin préparée se lit dans `fin_a_confirmer`, par
   l'administratrice.
2. **Un avertissement de plus**, « fin_de_mandat », quatre situations. Vingt-deux actes, vingt-six routes.
3. **Refus**, tous déjà connus : « seul_le_juge », « sans_decision », « pv_signe_absent », « refuse_selon_le_pv », « titre_pour_soi », «
   titre_prepare_par_la_meme_personne »,
   et 409 `etat_change` si le mandat a fini autrement.
4. **Jugement** : `issue` va avec le litige, `effet` avec la décision, les deux ensemble si le juge fait les deux. Aucun ne se déduit de l'autre (A7, C15).
5. **Litige corrigé** : `remplace` sur `POST /acps/{acp}/litiges`. En lecture, `etat` et `remplace_par`. Le premier n'a plus ni issue, ni fin, ni jugement, ni pièce.
6. **Recours** : un litige de plus, avec `litige_d_avant`, facultatif. La dernière issue par jugement vaut pour les parts des deux (C14).
7. **Écriture corrective** : une origine de plus, « issue_d_un_proces ». Une charge cite déjà son litige : c'est ce qui dit quels frais corriger (C14, C19).
8. **Pièces** : une pièce faite pour un litige est privée. Une pièce déjà commune reste lisible par tous, et `litige` y est dans `x-partie-adverse`.
9. **Preuve** : la première entrée touchée a un rang et une date ; la dernière, un rang, une date et une empreinte. Type, nom, auteur, version et acte sont
   retirés (A1).
10. **Annonces** : « fin_de_mandat_a_confirmer » et « decision_retablie ».

| Où mettre fin au mandat ? | Pour | Contre |
|---|---|---|
| Une route neuve | un seul corps par route | dépasse les 80 points d'API |
| La confirmation du titre du remplaçant | un geste de moins | le mandat peut finir sans remplaçant (M7) |
| **La clôture du titre (retenu)** | la route qui clôt déjà un titre, et son annonce | deux gestes sur une même route |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Séance sans quorum du 12 mars 2027, fin préparée le 16, confirmée par une autre administratrice le 20 | syndic jusqu'au 20 compris ; dossier lu jusqu'au 18 juin | finir au jour voté ; finir à la préparation |
| Jour voté : 31 mars ; confirmée le 20 | syndic jusqu'au 31 compris | prendre toujours le jour de la confirmation |
| Confirmée par : qui a préparé ; qui a tenu la séance ; le syndic en place ; la personne élue ; le représentant de chacun : un test chacun | 403, le mandat continue | comparer le titre, et non la personne ; oublier le représentant |
| Le syndic en place, administrateur, prépare sa propre fin | acceptée ; une autre personne confirme | la refuser |
| Révocation sans quorum, envoyée sans `preparer` | 403 « titre_par_une_seule_personne », rien n'est clos | croire la demande |
| Séance qui élit un autre syndic sans révoquer ; PV signé absent ; « refusé selon le PV » ; syndic nommé par un juge : un test chacun | 422, avec sa raison | chercher une élection ; ne pas lire le PV |
| Confirmation et paiement du syndic en même temps, dans les deux ordres, le même jour | les deux s'inscrivent | clore avant la fin du jour |
| Demande de paiement reçue le 20 à 23 h 59, verrou obtenu le 21, fin confirmée le 20 | 403 `titre_insuffisant`, « mandat_echu », rien n'est écrit | juger le titre avant le verrou |
| Deux confirmations en même temps ; mandat fini par une démission avant la confirmation | une seule fin ; 409 `etat_change` | lire hors du verrou |
| Titre du remplaçant préparé entre l'avertissement et la confirmation | l'avertissement revient, sans « sans_syndic_ensuite » | garder l'empreinte d'avant |
| Fin préparée, personne ne confirme | le syndic paie encore ; après deux jours, une annonce à tous | suspendre ses pouvoirs ; annoncer chaque jour |
| Jugement qui annule la décision et rejette la demande | décision sans effet, litige « non_fondee » ; les parts suivent l'issue | déduire l'issue de l'effet |
| Jugement avec `issue` sans litige ; avec `effet` sans décision ; avec aucun des deux | 422 `champ_invalide` | accepter et ignorer |
| Jugement corrigé, le premier citait une autre décision, puis un autre litige : un test chacun | la décision reprend son effet, annoncée ; le litige est de nouveau en cours, les parts sont corrigées | n'appliquer que le second jugement |
| Litige corrigé : la partie adverse passe d'un nom libre à une copropriétaire, puis à une autre | ni pièce, ni marque, pour chaque personne citée, sur les deux litiges, à toute date de lecture | juger le droit à la date demandée ; ne regarder que le dernier litige |
| Première issue, puis recours en cours, terminé sans jugement, ou jugé autrement : un test chacun | la première tient, deux fois ; puis la dernière vaut pour les parts des deux | suivre tout litige qui cite l'autre ; compter une fin comme une issue |
| Issue connue après la clôture, charge qui cite le litige, charge voisine qui n'en cite aucun | une écriture à somme nulle, sur la première seule | corriger toutes les charges du jour |
| Pièce commune citée par un litige, lue par la partie adverse ; pièce faite pour lui | lisible, sans `litige` ; 404 | fermer toute pièce citée ; laisser le lien |
| Retrait de chacune des deux | annoncé à tous ; annoncé à tous sauf à la partie adverse | une seule règle pour les deux |
| Pièce faite pour un litige, envoyée « commune » | 422 `champ_invalide` | la rendre commune |
| Dossier de vente, lu par le notaire, le vendeur, l'acheteur | aucune pièce faite pour un litige, aucun champ `litige` | filtrer selon le lecteur |
| Preuve rompue, lue par chacun de ses lecteurs | la même réponse : un rang et une date | ajouter le type ou le nom |

## Vingt-quatrième amendement du 2026-12-28

Décidé **par délégation du PO**, d'après le modèle (T9, T10, M3, C14, C15, C19). Toujours **80 points d'API**, aucun droit de plus.

1. **Le vingt-troisième, point 1, s'élargit** : tout titre de syndic qui finit avant son terme passe par `preparer`, puis `a_confirmer`, quel que soit le motif.
   Envoyé en un geste : 403 « titre_par_une_seule_personne ». L'exemple d'une révocation « votée avec le quorum » en un geste était faux : il est refait.
2. **`effet` est le jour dit par la pièce**, facultatif pour un syndic, gardé à côté du dernier jour. Celui-ci n'est jamais avant la confirmation, ni après le terme.
3. **Un motif de plus**, « dissolution ». « fin_de_fonction » dit le départ du représentant d'une société.
4. **`fin_a_confirmer`** montre `motif`, `effet` et `nature_de_la_piece`. `piece` n'y est que pour le PV signé.
5. **`charges` et `charges_retirees`** sur `POST /acps/{acp}/litiges`, 200 au plus. Le second litige reprend les charges du premier, sauf les retirées.
6. **Quatre raisons de plus**, au cas 4, en 422 : « charge_inconnue », « charge_pas_validee », « charge_deja_liee », « charge_pas_liee ».
7. **`x-comptable-externe`** s'ajoute à `x-partie-adverse`. Le lien d'une charge et d'un litige est dans les deux listes, écriture corrective comprise.
8. **`piece_reservee`** sur la charge, la part et le mouvement, avec un seul texte. Le lien direct rend 404. « iban_reserve » est retiré.
9. **`remise_attendue`**, faux après un décès ou une dissolution : ni personne sortante, ni échéance, ni retard.

| Comment lier une charge déjà validée ? | Pour | Contre |
|---|---|---|
| Une route sur la charge | un geste par lien | dépasse les 80 points d'API ; change un acte validé (A1) |
| Annuler et refaire la charge | aucun champ de plus | impossible une fois payée ou l'exercice clos |
| **Une liste sur le litige (retenu)** | la charge ne change pas, un seul acte à relire | il faut remplacer le litige pour en changer |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Démission au 31 mars, préparée le 16, confirmée le 20 ; puis confirmée le 5 avril | dernier jour le 31 mars ; le 5 avril | prendre toujours le jour dit ; toujours la confirmation |
| Jour dit après le terme du mandat | dernier jour : le terme | garder le jour dit |
| Lettre sans jour ; erreur de saisie | dernier jour : la confirmation | exiger `effet` |
| Titre à venir, fin confirmée avant son premier jour | il ne commence pas | écrire une fin avant le début |
| Seconde préparation, puis confirmation de la première | 409 `etat_change` | garder les deux |
| Aucun autre syndic prêt, pour chaque motif | l'avertissement dit « sans syndic » | ne le dire que pour une révocation |
| Charge de 1 000,00 € payée en 2027, exercice clos, liée en 2028, procès gagné ensuite | rien au lien ; au jugement, 160,00 € rendus à A2, somme nulle | corriger dès le lien ; toucher la trésorerie |
| La même charge, liée après le jugement, puis retirée | une écriture, puis une autre qui l'inverse | ne corriger qu'à l'inscription du jugement |
| Deux litiges citent la même charge en même temps | un seul passe, l'autre 422 « charge_deja_liee » | lire les liens hors du verrou |
| Recours qui cite le premier litige et sa charge | accepté | refuser tout second lien |
| Brouillon ; charge annulée ; inconnue ; d'une autre ACP : un test chacun | 422, rien d'inscrit ; les deux dernières, même réponse | dire que la charge est ailleurs |
| Litige remplacé, une charge liée par la charge, une par le litige, une retirée | les deux premières suivent, la troisième non | ne reprendre que la liste du premier |
| Note de crédit sur une charge liée | elle suit le même procès | la laisser à part |
| Décès du syndic | passation lisible par qui reçoit, jamais en retard | compter trente jours |

## Vingt-cinquième amendement du 2026-12-28

Décidé **par délégation du PO**, d'après le modèle (A5, C14, C15, G12, G17, § 9). Toujours **80 points d'API**, aucun droit de plus.

1. **Remplacer un litige demande un code récent** : 403 `code_recent_requis`. Inscrire un litige, sa fin ou un jugement n'en demande pas. Quinze routes ont un geste
   sensible.
2. **Syndic partie adverse** : raison « syndic_partie_adverse », au cas 5, en 403 `titre_insuffisant`, sur `POST /acps/{acp}/litiges` et `POST /acps/{acp}/charges`.
   Une seule phrase, sans `champ`.
3. **Ordre des refus** : titre, droit de lire, partie adverse, code récent, puis les charges.
4. **Le vingt et unième amendement, point 4, est corrigé** : un litige cite de nouveau les décisions qu'il attaque, avec `decisions_attaquees`, facultatif, 200 au
   plus. Cela ne sert qu'à garder les votes notés de leur assemblée (G17). Seul un jugement annule une décision (A7).
   - Une décision inconnue ou d'une autre ACP : 422 « decision_inconnue ». Ne pas en citer n'est pas un avertissement. La partie adverse lit ce champ.
5. **« votes_effaces »**, au cas 4, en 422, sur les présences, le vote et le PV à rédiger.
6. **Annonce « pv_pas_transmis »** : à une seule personne, avec le texte du modèle. Ni le syndic ni le conseil ne la lisent à sa place.
7. **`mes_votes`** dans `GET /moi/donnees` : mon vote à chaque point et son dernier jour, ou le litige qui le retient. Vide une fois effacé. Les sortes « assemblees » et
   « litiges » disent mieux qui lit quoi, et combien de temps.
8. **`Idempotency-Key`** se rejoue pendant trente jours.

| Où dire qu'un litige retient les votes ? | Pour | Contre |
|---|---|---|
| Le déduire de l'objet du litige | aucun champ | un texte libre ne décide de rien |
| Une case « garder les votes » | simple | rien ne la rattache à une décision |
| **La décision attaquée (retenu)** | le lien est dit une fois, et se corrige avec le litige | il faut y penser : l'écran montre une ligne |

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Code de seize minutes : litige inscrit, fin, fin corrigée, jugement, puis litige remplacé | les quatre premiers passent ; le dernier 403 `code_recent_requis`, rien d'inscrit | l'exiger sur toute la route ; ne l'exiger que pour une charge |
| Syndic partie adverse, code ancien, qui remplace ce litige | « syndic_partie_adverse » | juger le code d'abord |
| Le même cite une charge validée, un brouillon, une charge déjà liée, une inconnue | quatre fois la même réponse, mot pour mot | lire les charges avant |
| Le premier litige le cite ; le second seul le cite ; il représente la société citée : un test chacun | refusé | ne regarder que l'un des deux ; comparer des titres |
| Le même inscrit le litige, un recours, une fin et un jugement, sans charge | accepté | refuser toute la route |
| Un autre syndic en fonction lie la charge | accepté | refuser à tous les syndics |
| Un délégué, qui lit les litiges sous un autre titre, encode une charge qui en cite un | « litige_inconnu », aucun brouillon | juger tous ses titres |
| Litige qui cite deux décisions ; aucune ; une d'une autre ACP | les deux se lisent et gardent leur effet ; accepté sans avertissement ; « decision_inconnue » | annuler la décision ; avertir ; dire qu'elle existe ailleurs |
| Vote corrigé, heure corrigée, PV à rédiger le 12 mars 2028, puis le 13 | accepté ; puis « votes_effaces », et le résultat se lit encore | attendre l'étape du jour |
| Annonce le 11 février 2028, puis le 12 ; litige en cours ; PV transmis avant | aucune ; une ; aucune ; aucune | l'envoyer à tous ; oublier le litige |
| La personne qui tient la séance n'a plus de titre ce jour-là ; et aucun syndic | le syndic en fonction ; l'administratrice | n'envoyer à personne |
| Litige fini le 1er mai 2028, PV jamais transmis | une annonce, avec le nouveau jour | la calculer une fois pour toutes |
| `GET /moi/donnees` avant le PV transmis, le 12 août 2027, le 13, puis avec un litige en cours | rien ; mon vote et sa fin ; rien ; mon vote, retenu | rendre le vote d'une autre personne ; garder la ligne vide |

## Vingt-sixième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL (questions 19 et 61). Il précise le vingt-cinquième, points 4 et 6, d'après le modèle (G17). Aucun champ, aucune
route, aucun droit de plus : seules des descriptions changent.

1. **`decisions_attaquees` avec `remplace`** : l'assemblée que la nouvelle liste ne vise plus garde ses votes un mois après le remplacement, ou jusqu'au terme ordinaire
   s'il est plus tard. Litige déjà fini : la date de sa fin reste.
2. **« pv_pas_transmis »** quitte la tête dès qu'un litige retient les votes. Quand plus aucun ne les retient et qu'il reste un mois ou moins, elle part aussitôt, avec
   le nouveau jour.

**Tests à écrire** avec l'incrément. Assemblée du 12 mars 2027, PV jamais transmis.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Annonce du 12 février 2028, puis litige inscrit le 20 | elle quitte la tête | la garder jusqu'à sa date |
| Fin inscrite le 1er mars ; ou litige remplacé ce jour-là, qui ne vise plus l'assemblée | une annonce le 1er mars, qui dit le 2 avril | n'écouter que la fin ; garder l'ancien jour |
| Un autre litige les retient encore | aucune | regarder un seul litige |
| Fin inscrite le 1er décembre 2027 | aucune ce jour-là ; une le 12 février 2028, qui dit le 13 mars | prévenir à chaque fin |
| Fin inscrite le 1er mars 2028, litige remplacé le 10 | aucune autre annonce, le même jour | tenir la correction pour une seconde fin |

## Vingt-septième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL (questions 19 et 61), d'après le modèle (G17). Un champ de lecture de plus. Aucune route, aucun droit, aucun
avertissement ni accord de plus.

1. **`votes_retenus`**, sur un litige lu : une ligne par assemblée visée, avec `en_cours`, toujours vrai, ou `dernier_jour`, compris. Jamais les deux. La valeur vient de la
   fonction de l'[architecture, § 9](../conception/architecture.md#effacer-les-bulletins-et-la-trace-de-séance), pour ce litige seul.
2. **Ce litige seul** : le champ ne dit jamais qu'un autre litige retient. La phrase « Le terme ordinaire vaut s'il est plus tard. » l'accompagne à l'écran.
3. **Absent** quand ce litige ne retient pas les votes : aucune assemblée visée, votes déjà effacés, dernier jour passé. Absent du dossier de vente, pour tous.
4. **Litige remplacé** : il ne garde une ligne que pour une assemblée que le second ne vise plus. Les autres se lisent sur le second.
5. **Qui le lit** : qui lit le litige, partie adverse comprise, avec la même valeur. Il n'est donc pas dans `x-partie-adverse`. Le comptable externe ne lit aucun litige :
   `x-comptable-externe` ne change pas.
6. **Le gate** le contrôle : `votes_retenus_mal_dits` recalcule le jour depuis les fins et les jugements des exemples.

**Tests à écrire** avec l'incrément. Assemblée du 12 mars 2027.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Litige en cours ; fini le 15 novembre 2027 ; lu le 16 décembre | « en cours » ; le 15 décembre ; absent | rendre le jour passé |
| Fini le 1er juillet 2027, PV transmis le 2 avril | le 1er août, même si le terme ordinaire est le 12 | rendre le terme ordinaire |
| Un autre litige en cours vise la même assemblée | la même réponse que sans lui | rendre le plus tardif des deux |
| Lu par la partie adverse, puis par le conseil | la même valeur | la cacher ; la calculer autrement |
| Remplacé le 1er septembre 2027, l'assemblée n'est plus visée ; puis encore visée | sur le premier, le 1er octobre ; sur le second seul, « en cours » | le dire deux fois ; ne le dire nulle part |
| Dossier de vente du même lot | absent | servir le litige entier |

## Vingt-huitième amendement du 2026-12-28

Décidé **par délégation du PO**, d'après le modèle (C14, C15) et FR-027. Il corrige la dispense des frais d'un procès. Toujours **80 points d'API**, aucun droit de plus.

1. **`role`** est celui de l'ACP dans la demande de départ : elle demande, ou elle se défend. Il ne change pas en recours.
2. **`issue`** dit ce que devient cette demande, jamais l'appel. Une réponse de plus à l'envoi, « sans_changement » : « Ce jugement ne change rien à la demande de départ. »
3. **À la lecture**, ce litige est toujours « termine_sans_issue », qu'il y ait ou non une issue d'avant. L'état se distingue de « termine_sans_jugement ». Le jugement, lui, se lit
   « sans_changement ».
4. **`litige_d_avant`** : la dernière issue vaut pour toute la suite des recours. Le recours a le rôle du litige d'avant, même corrigé ensuite.
5. **Rôle différent** : 422 `regle_non_respectee`, « role_different ». Le litige d'avant se cherche d'abord : inconnu ou illisible, 404, la même réponse.
6. **La dispense ne s'envoie plus et ne se lit plus** : le champ est retiré du jugement, du litige et du dossier de vente. La part de chacun la montre déjà.
7. **Démolition motivée** : aucun texte servi. La ligne sous le champ est fixe et appartient à l'écran ; le contrat dit seulement qu'elle existe, et que rien n'est refusé.
8. **Le gate** contrôle les réponses, l'état lu, la description du rôle, le rôle d'un recours dans les exemples, et l'absence de toute dispense dans les schémas.

**Ce qui est remplacé.** Vingt-deuxième, point 4 : `issue` a une valeur de plus. Vingt-troisième, point 6 : la dernière issue vaut pour toute la suite, et non pour deux litiges. Dans
sa table de tests, « Jugement qui annule la décision et rejette la demande » se lit : le juge annule la décision et rejette le reste, litige « partiellement_fondee », la partie adverse
garde sa part. « Première issue, puis recours » : la dernière issue vaut pour toute la suite, et un recours terminé sans issue laisse la précédente.

| `role`, quand un litige d'avant est cité ? | Pour | Contre |
|---|---|---|
| Toujours obligatoire | un seul schéma | redemande un fait déjà connu, et refuse qui se trompe |
| Interdit | aucun écart possible | le modèle admet l'envoi, et refuse seulement l'écart |
| **Facultatif, repris s'il manque, refusé s'il diffère (retenu)** | rien à ressaisir, aucune donnée en double | une condition de plus au schéma |

**Tests à écrire** avec l'incrément. Honoraires de 1 000,00 €, liés au litige. A2 est le lot de Nadia.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| L'ACP demande et perd ; Nadia demande et gagne | A2 0,00 €, A1 190,48 €, deux fois | lire l'issue sans le rôle |
| L'ACP demande et gagne ; Nadia demande et perd ; fondée en partie, dans les deux rôles | 160,00 € chacun | dispenser qui se défend, quelle que soit l'issue |
| Nadia gagne, l'ACP fait appel et perd : la demande de départ reste « fondée » | A2 0,00 € | prendre l'ACP pour demanderesse |
| Nadia gagne, pourvoi « sans_changement » ; puis un troisième litige « non_fondee » | A2 0,00 € ; puis 160,00 € | compter la réponse comme une issue ; s'arrêter à deux litiges |
| « sans_changement » sans litige d'avant, puis avec un litige d'avant déjà jugé | la même lecture, « termine_sans_issue », et la même réponse à l'acte | rendre l'issue d'avant |
| « sans_changement » sur un litige terminé sans jugement ; puis corrigé par une issue, et l'inverse | la fin est remplacée ; les parts suivent l'issue qui tient | refuser ; garder les parts d'avant |
| Recours sans rôle ; même rôle ; autre rôle | inscrit avec le rôle d'avant, deux fois ; 422 « role_different », rien d'écrit | croire la demande |
| Litige d'avant inconnu, puis d'une autre ACP, avec un rôle juste, puis faux | quatre fois le même 404 | comparer le rôle avant le droit de lire |
| Rôle du premier litige corrigé, un recours le cite, un exercice est clos | le recours a le nouveau rôle ; une écriture corrective à somme nulle | recopier le rôle sur le recours |

Les autres cas de parts sont dans les stories 5.30, 5.31 et 6.45, qui font foi : quatrième réponse sur un premier litige, charge à la clé d'un seul lot, lot vendu.

## Vingt-neuvième amendement du 2026-12-28

**À signer par le PO.** Il porte au contrat ses décisions du 2026-12-28 (C15, T10, M21, S1). La forme est décidée par délégation du PO. Toujours 80 points d'API.

1. **Accord sur un jugement** : `POST /acps/{acp}/jugements` avec `a_confirmer` et `empreinte`, et rien d'autre. La réponse à l'inscription est « a_confirmer » ou « valide ».
   Refus : 403 « accord_d_un_autre_administrateur » et « jugement_pas_lu » ; 409 `etat_change`, « accord_a_relire ».
2. **Ce qui se lit d'ici là** : `jugements_a_confirmer` avec l'ACP, pour qui peut donner l'accord ; `jugement_en_attente` sur le litige, pour tous ses lecteurs ; l'annonce
   « jugement_a_confirmer » après deux jours. Le dossier de vente n'en dit rien.
3. **Deux natures de pièce**, « lettre_de_demission » et « acte_de_deces », sans choix de lecteur. Déposées autrement que privées : 422 « piece_de_fin_privee ».
4. **Fin préparée** : `piece` si elle s'ouvre, sinon `piece_reservee`, toujours l'une des deux. Un titre clos suit la même règle, avec `piece_de_fin`.
5. **PV signé déposé par le syndic** : un avertissement de plus, « pv_a_la_place », avant celui du titre s'il y en a un. Refus : 409 « pv_deja_depose », 422 « pv_sans_texte ».
   Sa phrase dit « la personne qui a convoqué », jamais un nom : elle est scellée avec l'acte ([ADR 0067](0067-preuve-signee-par-kongruenz.md#second-amendement-du-2026-12-27)).
   Le gate refuse un nom, ou un paramètre qui en porte un, dans toute phrase d'avertissement.
6. **Devis unique** : le contrat le disait déjà. Sans motif, l'acte s'inscrit après l'avertissement, « motif non donné ».
7. **Le gate** contrôle les deux natures et leur visibilité, la pièce ouverte par motif, ce que montre un jugement qui attend, et les deux avertissements du dépôt d'un PV.

| Où poser l'accord ? | Pour | Contre |
|---|---|---|
| Une route de confirmation | explicite | une route de plus, au plafond de 80 |
| Ouvrir le litige à l'administratrice | aucun schéma neuf | elle lirait plus que ce jugement (S1) |
| **Un champ sur l'inscription, et une liste avec l'ACP (retenu)** | même forme qu'un titre ou une fin de mandat | deux gestes sur une route, à distinguer dans les tests |
