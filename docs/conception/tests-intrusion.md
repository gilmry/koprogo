# Tests d'intrusion : ce qu'une personne essaiera avant la release

- **Statut** : proposé le 2026-12-27 par le Pentester. Choix décidés par délégation du PO. **Aucun scénario n'est joué** : aucun code n'existe
- **Repris le 2026-12-28 par le Pentester**, d'après les règles du jour : douze scénarios revus, dix neufs (TI-56 à TI-65), un accord écrit par campagne.
  Décidé par délégation du PO
- **Entrées** : [scénarios d'abus](securite.md#scénarios-dabus-par-famille), [preuves](preuves-securite.md), [matrice des rôles](matrice-des-roles.md),
  [flux](securite.md#4-segmentation-des-flux)
- **Voir aussi** : [plan de gestion des vulnérabilités](plan-vulnerabilites.md), qui dit quoi faire d'une faille

**Le dépôt est public.** Cette page dit le but de chaque essai et ce qui doit l'arrêter. Elle ne donne ni charge, ni recette. Un détail d'essai, un
constat ou une faiblesse sans parade va dans un avis privé, jamais ici.

## 1. Règles d'engagement

### La cible

- **Une préproduction isolée et jetable**, montée pour l'essai, détruite après. Elle porte l'image exacte à livrer, nommée par son empreinte.
- **Ses propres secrets, ses propres clés.** Aucun ne vient d'un autre environnement.
- **Un faux relais** garde les courriels. Aucun ne part dehors.
- **Des données fictives seulement** : au moins deux ACP, une personne qui a un titre dans les deux, un compte par rôle, un mandat de syndic échu, un
  révoqué et un finissant par une démission, une vente à confirmer, un exercice clos.
- **Interdits** : la production, une démonstration publique, `legacy`, la recette partagée, le service d'un tiers, une vraie personne.
- Pour la part de Sluis, la préproduction a la même configuration que la production. Un essai sur un poste ne prouve rien pour elle.

### Avant de commencer

Une **campagne** : une image, une cible, des dates. Chaque campagne a **son propre accord écrit**, donné avant le premier essai. Un accord ne sert qu'une
fois. Cela vaut aussi pour les scénarios rejoués à chaque release, et une fois KoproGo en service : la cible reste une préproduction, jamais la production.

1. **L'accord écrit du PO** : l'empreinte de l'image, l'adresse de la cible, les dates, les personnes, les outils, les scénarios. Si l'un change, l'accord se
   redemande.
2. **L'accord écrit de Sluis**, par campagne aussi, pour tout essai qui touche ses machines, et pour toute charge (TI-39, TI-40).
3. Les gates sont verts sur cette image. Sinon l'essai attend : il ne remplace pas un test.
4. La personne qui joue n'a pas écrit le code essayé. À défaut, le compte rendu le dit.

### Pendant

- **La preuve la plus petite** : une ligne fictive suffit. On ne copie pas une table, on ne laisse rien derrière soi.
- **Le cas permis d'abord.** Un serveur qui refuse tout ferait passer chaque scénario.
- **Trois signaux** se comparent à une réponse de référence : le code, la taille, la durée. Un écart se confirme à la main, deux fois.
- **On s'arrête et on prévient** le PO, et Sluis si sa part est touchée, dès que : une donnée semble réelle ; la cible n'est pas celle de l'accord ; un
  effet sort de la préproduction ; une clé ou un secret d'un autre environnement apparaît ; une faille critique est confirmée.

### Après, pour chaque constat

1. **Avis privé** sur GitHub, avec la gravité du [plan, § 3](plan-vulnerabilites.md#3-analyser-et-évaluer). En public, un numéro au plus.
2. **Un test `@security` rouge**, au niveau le plus bas qui voit le défaut.
3. **Le correctif**, puis le scénario rejoué, avec ses voisins : même objet, autres routes, autres rôles.
4. **Le défaut proposé** au catalogue des mutants ([ADR 0072](../adr/0072-mutants-declares.md)).
5. L'avis se publie une fois le correctif **en service** chez qui exploite, et pas seulement livré ([plan, § 5](plan-vulnerabilites.md#5-communiquer)).

**Trois résultats** : tenu, percé, non joué. Un scénario non joué n'est pas tenu. **Ne pas livrer est recommandé** si un constat ouvert touche une autre
ACP, l'argent, un titre, un vote, la preuve ou une clé, ou si son effet ne se défait pas. Le Pentester recommande, le PO décide.

## 2. Ce que les tests d'AppSec ne voient pas

Les tests des [preuves](preuves-securite.md) cassent une protection à la fois, dans une situation écrite d'avance. Ils gardent ce rôle : **aucun scénario ne
les refait.** Il reste six angles morts.

| Angle mort | Pourquoi un test ne le voit pas | Qui le voit |
|---|---|---|
| **La suite de gestes** | chaque geste est permis, donc chaque test est vert | une personne qui connaît la copropriété. Selon l'OWASP, un scanner ne détecte pas ces failles de logique [1] |
| **Ce qu'on déduit** | chaque réponse est juste ; c'est leur croisement qui parle | une personne |
| **La durée sur un vrai réseau** | le test regarde l'ordre des appels, pas le temps | une mesure répétée, et son calcul |
| **Le vrai navigateur** | un client de test n'a ni onglet, ni cache, ni bouton retour, ni autre site ouvert | Playwright, puis une personne sur Safari |
| **Plus de deux gestes ensemble** | les tests forcent des paires connues | un tir en nombre, puis le compte des lignes |
| **La machine de Sluis** | les gates ont leurs propres voisins | un essai sur la préproduction, avec Sluis |

S'y ajoute **l'oubli** : une route, un champ ou un rôle auquel personne n'a pensé n'a pas de test. Le contrat, l'exploration par le navigateur et une liste de
mots se croisent : ce qu'un seul des trois connaît s'explique.

## 3. Lire les tables

- **Quand** : **A**, avant toute donnée réelle, pilote compris ; **B**, avant la release 0.1.0. **R** en plus : rejoué à chaque release.
- **Un écran qui n'existe pas encore** : un scénario A dont l'écran vient avec un incrément suivant se joue avant qu'une donnée réelle entre dans cet
  écran. Il reste en A : aucune donnée réelle n'y entre sans lui. Décidé par délégation du PO.
- Si le pilote ouvre avant la release, les A passent d'abord. Sinon, A et B passent avant l'étiquette de version.
- Un scénario sans R se rejoue quand la release touche à ce qu'il essaie.
- **TI-56 à TI-65** sont des fiches, au bout du § 4 : leur enchaînement tient mal dans une ligne.
- **Preuve** : le test nommé dans [preuves-securite.md](preuves-securite.md). « Pas couvert » : aucun test nommé n'y joue cet enchaînement. L'essai le joue.
- **Tenu** : la réponse attendue, plus aucune ligne, annonce ou courriel de trop en base. **Percé** : la dernière colonne, vue deux fois.
- « Copropriétaire » veut dire une personne connectée sans autre pouvoir. « Voisin » : qui atteint le réseau, une machine ou un journal du serveur.

## 4. Les scénarios

### Entrer, et rester

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-01 | sans compte | savoir si un courriel est inscrit, par la durée | courriels connus et inconnus, mesures mêlées, à travers l'entrée réelle | même code, même taille, durées qui se confondent | on trie les deux groupes mieux qu'au hasard, sur une série neuve | 006 | B, R |
| TI-02 | sans compte | prendre un compte en étalant les essais | beaucoup de comptes, d'origines et de temps | ralenti par compte et par origine, puis un nouveau lien exigé ; la personne entre encore depuis son appareil reconnu, avec son code | un compte s'ouvre, un des compteurs ne compte pas, ou la personne perd son accès partout | 004 | A, R |
| TI-03 | sans compte | contourner le second facteur par un autre chemin | mot de passe connu ; essayer l'oubli, l'activation, le changement de courriel | le second facteur est demandé sur tous les chemins | un geste sensible passe sans code | 005, 018 | A, R |
| TI-04 | sans compte | se donner une autre adresse d'origine auprès de l'entrée | l'entrée réelle, et ses en-têtes | l'adresse vue est celle de la connexion | les limites par origine se contournent, ou la trace porte une fausse adresse | 004, 028 | A |
| TI-05 | sans compte | prendre le compte depuis un appareil laissé ouvert | session d'une autre personne, sans son code ni son mot de passe | courriel, second facteur et effacement demandent un code récent, ou le mot de passe sans second facteur ; l'ancienne adresse est prévenue | un de ces gestes passe, ou personne n'est prévenu | 018, 020 | A |
| TI-06 | sans compte | utiliser un lien d'activation reçu par erreur | courriel mal saisi, puis remplacé | l'ancien lien est mort dès le remplacement, et le geste est annoncé | le compte s'ouvre avec l'ancien lien | 018, 020 | B |
| TI-07 | copropriétaire | garder une session après sa fin | deux appareils réels ; déconnexion, mot de passe changé, accès fermé, effacement | l'autre appareil est refusé à l'appel suivant | une lecture ou un geste passe encore | 005 | B |

### Passer d'une ACP, d'un lot ou d'une personne à l'autre

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-08 | copropriétaire | atteindre un objet à travers un autre | chaque objet qui en cite un autre : décision, dossier de vente, passation, export, preuve | la règle de l'objet atteint s'applique, pas celle du chemin | une pièce fermée s'ouvre, ou se nomme, par un détour | 001, 002 | A, R |
| TI-09 | syndic | agir dans une ACP avec le titre d'une autre | syndic de deux ACP, une seule session ; toutes les routes qui écrivent | 404, comme pour un objet inconnu ; rien d'écrit dans aucune des deux | une ligne, une annonce ou un nom passe d'une ACP à l'autre | 001, 002 | A, R |
| TI-10 | copropriétaire | trouver une route, un champ ou un paramètre oublié | contrat, exploration et liste de mots, comparés pour chaque rôle | tout ce qui répond est dans le contrat et la matrice | une réponse que le contrat ne connaît pas | 001, 010, 028 | A, R |
| TI-11 | copropriétaire | apprendre qu'un litige, une vente ou une pièce existe | rangs, comptes, tailles, textes de refus, échéances, annonces | rien ne change entre « absent » et « fermé » | un écart répété trahit l'existence | 001, 002 | B |
| TI-12 | copropriétaire | déduire la dette ou le vote d'un voisin | croiser totaux, parts, PV, avant et après un geste | ce que le PV et les règles montrent, rien de plus | une donnée fermée se calcule par des lectures permises | 001, 023 | A |
| TI-13 | copropriétaire | lire encore après avoir vendu, ou avant d'avoir acheté | vendeur et acheteur, session ouverte pendant la confirmation | chacun ne lit que son côté ; le vendeur garde son seul décompte | une donnée de l'autre côté ou d'une autre période se lit | 001, 003 | A |
| TI-14 | administratrice | connaître la vie d'une ACP sans dépannage | recherche, registre, confirmations, annonces, refus | la seule pièce à confirmer, puis plus rien | un compte, un vote ou une pièce de gestion se lit | 001, 014 | A |
| TI-15 | administratrice | déborder d'un dépannage | page ouverte à l'expiration, écriture, bulletins, seconde ouverture | lecture seule, une à la fois, fermée à l'heure ; chaque ouverture annoncée avec son motif | une lecture après l'heure, une écriture, ou une ouverture sans annonce | 014, 023, 027 | B |

### Enchaîner des gestes permis

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-16 | administratrice | se donner un pouvoir par un détour | société, mandataire de lot, vente, correction de titulaires, délégation | refusé dès que la personne en profite, quel que soit le chemin | elle gagne un titre, un lot ou une désignation | 014 | A, R |
| TI-17 | administratrice | confirmer ce qu'elle a fait naître sous une autre qualité | elle a constaté, préparé, tenu la séance ou écrit, puis changé de titre | c'est la personne qui compte, pas le titre du moment ; le jour et le convocateur se lisent avant de confirmer ; les homonymes se montrent avant d'inscrire | la même personne tient les deux bouts, ou l'un de ces trois faits n'est pas montré | 014 | A, R |
| TI-18 | syndic | laisser quelqu'un agir pour lui après son départ | délégation préparée avant la fin, à confirmer après ; délégation en cours | rien ne se confirme, tout s'arrête avec le mandat | une délégation survit au mandat, ou naît après lui | 003, 014 | A |
| TI-19 | syndic | faire payer les copropriétaires sur un autre compte | changer le compte, annuler et renvoyer les appels, jouer sur les dates | sept jours, annonce à tous, compte neuf dit sur l'appel, l'ancien appel inchangé | un appel porte le nouveau compte trop tôt, ou sans que l'âge se voie | 019, 027 | A, R |
| TI-20 | syndic | payer un faux fournisseur sans signal | nom proche, numéro absent, brouillon corrigé, note de crédit, dette de reprise | tout compte jamais payé est signalé avant la validation, et le conseil le voit | un compte neuf passe pour connu | 011, 027 | A, R |
| TI-21 | syndic | sortir deux fois la même somme | avoir, contre-passation, note de crédit, correction et clôture, dans tous les ordres | jamais plus que l'avoir du moment ; l'égalité des comptes tient à chaque pas | la trésorerie et les soldes ne se répondent plus | 009, 010 | B, R |
| TI-22 | syndic | faire porter une dette au mauvais côté d'une vente | constat, remplacement, « sans suite », acte rectificatif, correction de date | un seul transfert, une seule bascule du roulement, chaque étape dans la trace | une somme bouge deux fois, ou sans trace | 009, 010, 029 | B |
| TI-23 | syndic | changer un exercice clos par une correction | quotités, vente apprise tard, premiers titulaires ; plusieurs corrections de suite | l'exercice clos ne bouge pas ; les lignes de l'écriture font zéro ; chacun ne lit que la sienne | un montant clos change, ou un centime se perd | 001, 007, 010 | B |
| TI-24 | syndic | choisir le résultat d'un vote après l'avoir vu | corriger présence, heures et bulletins, plusieurs fois, avant le PV signé | tout se recalcule, l'effet se montre avant, l'ancienne valeur reste ; plus rien après la signature | un résultat change sans trace, ou après la signature | 007, 010, 023 | B, R |
| TI-25 | copropriétaire | voter pour plus que la loi ne permet | cumuler lots, procurations, mandataire de lot et société | plafonds calculés sur la personne, au serveur | un plafond se contourne en changeant de qualité | 010 | B |
| TI-26 | copropriétaire | tenir une assemblée sans y avoir droit | requête sous puis au-dessus du cinquième, conseil, dernier président ; un syndic nommé après l'envoi, avant puis pendant la séance ; assemblée remplacée ; séance jamais ouverte | sous le seuil, la requête part et n'ouvre rien ; un point de plus s'ajoute après avertissement ; qui a convoqué tient la séance jusqu'au bout, le syndic arrivé ne la reprend pas et n'y note rien ; le droit et les noms finissent au PV transmis, ou le trentième jour après le jour prévu sans séance ; l'adresse, à la fin du jour prévu, ou plus tôt si l'assemblée est tenue ou un syndic en fonction | une convocation sans droit, une séance qui change de main, un point ajouté sans trace, ou un nom ou un geste après la fin | 003, 029 | B |
| TI-27 | syndic | dire qu'il n'a pas été averti, ou éviter l'avertissement | la situation change entre l'avertissement et la confirmation ; accusé de lecture d'un autre acte, d'une autre ACP ou d'une autre personne | l'avertissement est rendu de nouveau, rien n'est écrit ; un refus passe avant ; la trace dit exactement ce que le serveur a montré | l'acte s'inscrit avec un avertissement d'avant ou d'ailleurs, ou sans sa trace | 029 | B |
| TI-28 | syndic | cacher un geste grave parmi d'autres | beaucoup d'annonces banales autour d'un changement de compte | le geste sensible reste en premier, à l'écran et dans le courriel | une personne du pilote ne le trouve pas | 027 | B |
| TI-29 | copropriétaire | revenir après un effacement avec ses anciens droits | effacement, puis nouvelle inscription, même nom et même courriel | une fiche neuve, sans lien avec l'ancienne | un droit, un message ou une donnée de l'ancienne fiche revient | 005, 020 | A |

### Partir avec le dossier

Le PO a décidé le 2026-12-27 que la **lecture** du dossier par un syndic sortant se ferme quatre-vingt-dix jours après la fin du mandat. La
**déclaration de remise** reste ouverte. L'effacement attend cette remise pour tout syndic sortant.
Le modèle (M3), le PRD (FR-042, FR-045) et le contrat le disent.

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-30 | syndic sortant | agir après la fin par ce qui était déjà ouvert | mandat échu, révoqué, fini par démission ; page, brouillon et session d'avant | seule la remise passe ; s'il a un lot, ses droits de copropriétaire, sous ce titre | un paiement, un appel ou une écriture passe | 003, 005 | A, R |
| TI-31 | syndic sortant | lire plus, ou plus longtemps | les trois fins de mandat ; faits d'après la fin ; jours 90 et 91 | rien d'après la fin ; lecture au jour 90, refusée au jour 91 ; la remise se déclare encore | une pièce s'ouvre au jour 91, par la passation ou par un détour | 001, 003 | A |
| TI-32 | syndic sortant | s'effacer sans avoir remis le dossier | mandat échu, révoqué, démission, représentant parti ; remise absente, incomplète, complète ; avant et après le successeur ; vente de son lot | refusé tant que chaque élément n'a pas sa pièce ou son explication, avec la raison ; une remise incomplète se complète sans rouvrir la lecture ; après un décès ou une dissolution, rien n'est attendu | l'effacement passe trop tôt, reste refusé après une remise complète, ou la passation perd son auteur | 003, 007, 009 | A |
| TI-33 | syndic sortant | laisser un dossier vidé ou une porte ouverte | derniers jours : pièces, brouillons, liens de vente, délégations | rien de validé ne disparaît ; le successeur voit et retire les liens | une pièce manque sans trace, ou un lien reste invisible | 007, 013 | B |

### Arriver par un lien

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-34 | porteur d'un lien | aller du dossier reçu à autre chose | lien valable, retiré, expiré, remplacé par un complément ; accès de qui l'a créé fermé ; une autre vente du même lot ; un litige en cours | le contenu figé, trente jours au plus ; retiré, expiré et inconnu répondent pareil ; du litige, ni partie adverse, ni pièce, ni jour des votes | une autre pièce, une session ou une ACP s'ouvre, ou un lien retiré sert encore | 001, 013 | A, R |
| TI-35 | voisin du serveur | retrouver un lien là où il ne devrait pas être | historique, cache, adresse d'où l'on vient, journaux de l'entrée et du relais | le jeton n'y est jamais lisible | un lien encore valable se relève | 013, 015 | A, R |
| TI-36 | sans compte | faire servir un lien par un robot de messagerie | outil qui ouvre chaque lien d'un courriel avant la personne | ouvrir ne change rien : il faut un geste de la personne | le lien est consommé, ou un compte s'ouvre seul | 016, 018 | B |

### Envoyer ensemble, ou en trop grand nombre

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-37 | syndic | dépenser plusieurs fois le même solde | trois gestes d'argent ou plus, deux personnes, un tir en nombre ; une charge citée par deux litiges ; un jugement pendant une clôture | un ordre, un état juste, les autres refusés avec leur raison ; une charge n'a qu'un litige ; l'écriture corrective fait zéro | un geste de trop inscrit, un centime perdu, ou un blocage qui dure | 009, 021 | B, R |
| TI-38 | administratrice | profiter de l'instant où un droit finit | fin de mandat préparée puis confirmée, contre un paiement ; effacement ou accès fermé pendant un geste ; minuit à Bruxelles | le dernier jour compte en entier ; le lendemain, refusé ; accès fermé d'abord : le geste qui attendait est refusé ; rien de rétroactif | un acte porte un titre fini ou une session fermée, ou un acte du dernier jour est refusé | 003, 005, 009 | B |
| TI-39 | copropriétaire | ralentir ou remplir le service, avec un compte | grandes listes, dépôts, exports, demandes très lentes ; une personne, puis plusieurs ensemble, dans deux ACP | borne, puis refus clair, par personne et par ACP ; parts et réserves tenues ; une demande trop lente est coupée ; le syndic, la séance, les autres personnes et les autres ACP continuent | un geste ordinaire d'une autre personne échoue ou dure | 017 | B |
| TI-40 | sans compte | ralentir le service ou la file des courriels | routes ouvertes sans session : connexion, activation, mot de passe oublié, lien de vente ; plusieurs origines | refus 429, le même pour un lien ou un courriel connu ou non, compté avant de chercher ; une autre origine est servie ; la file avance | le service ou la file s'arrête, ou le refus dit ce qui existe | 004, 017 | A |

### Dans un vrai navigateur

Chromium, Firefox et WebKit par Playwright, puis Safari à la main : Playwright ne pilote pas le vrai Safari [2].

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-41 | sans compte | faire agir une personne connectée depuis un autre site | syndic connecté, autre site ouvert : formulaire, cadre, lien ; un geste sensible et un accusé d'avertissement compris | rien ne part avec sa session ; l'écran ne s'affiche pas dans un cadre | un geste s'inscrit, ou l'écran se superpose | 016, 022 | A, R |
| TI-42 | copropriétaire | faire exécuter un texte chez une autre personne | un texte marqué dans chaque champ libre : observation d'occupant, motif, explication d'une remise, partie adverse, numéro de rôle, point et nom compris ; relu par chaque rôle, écran, document, courriel, tableur | le texte s'affiche tel quel, partout ; un courriel ne porte aucun motif | il agit, charge une adresse ou change la page | 022 | A, R |
| TI-43 | copropriétaire | faire ouvrir une pièce piégée au syndic ou au notaire | types mêlés, noms trompeurs, fichier valable de deux façons ; déposée, puis reçue par un dossier de vente, une passation et un export | refusée, ou téléchargée sans s'ouvrir dans la page ; une pièce qui a changé n'est pas rendue | la pièce s'exécute sous l'adresse de KoproGo, ou sort altérée sans le dire | 007, 012 | A |
| TI-44 | syndic | faire partir un geste vers la mauvaise ACP | deux ACP, deux onglets, titre changé dans l'un, réseau coupé, double clic ; un avertissement ouvert dans chaque onglet | chaque onglet garde son ACP et le dit ; un geste, un acte ; un avertissement lu dans l'une ne vaut pas dans l'autre | un acte s'inscrit ailleurs que ce que l'écran montrait, ou deux fois | 001, 021, 029 | B |
| TI-45 | sans compte | relire l'écran d'une autre sur un poste partagé | après déconnexion : retour, historique, cache, stockage du navigateur | rien de personnel ne reste | une donnée se relit sans session | 001, 005 | B, R |

### Autour du serveur, avec Sluis

Chaque ligne demande une préproduction à la configuration réelle. La part de Sluis reste **à convenir**.

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-46 | voisin du serveur | parler à autre chose que l'entrée | de l'extérieur, puis d'une machine voisine | seule l'entrée répond ; mesures, bases, coffre et stockage sont fermés | un autre port ou les mesures répondent | 025, 028 | A, R |
| TI-47 | voisin du serveur | aller plus loin depuis un serveur pris | un programme d'essai à la place du serveur, avec ses seuls droits | cinq voisins, aucune sortie de plus ; le coffre refuse d'exporter ou de supprimer | un flux de trop, ou une clé qui sort | 001, 025, 028 | A |
| TI-48 | voisin du serveur | se glisser entre le serveur et un voisin | certificats réels, puis leur renouvellement ; protocole le plus faible que l'entrée accepte | aucun échange, une alerte, rien en clair | un échange passe, ou le service reprend sans contrôle | 030 | A, R |
| TI-49 | voisin du serveur | lire une personne dans un journal | mots témoins joués par tous les parcours, erreurs comprises ; journaux de l'entrée, du serveur, de PostgreSQL, du relais et de la supervision | des identifiants, jamais un témoin | un témoin se lit | 013, 015 | A, R |
| TI-50 | voisin du serveur | retoucher la base et effacer sa trace | compte propriétaire ; acte changé, fin de chaîne coupée | la vérification nomme le rang ; l'alerte arrive à la personne nommée | rien ne se voit, ou l'alerte n'arrive pas | 007, 008 | A |
| TI-51 | voisin du serveur | faire revenir ce qui était fermé ou effacé | machine perdue, restauration complète, journal incomplet | pas prêt avant le rejeu ; effacements, sessions, liens et fins de titre rejoués | une donnée effacée ou un accès fermé revient | 005, 013, 024 | A |
| TI-52 | voisin du serveur | lire une sauvegarde volée | la sauvegarde des données, puis celle des clés, chacune seule | l'une sans l'autre ne donne aucun nom | une fiche se lit avec une seule des deux | 024, 025 | A |
| TI-53 | voisin du serveur | agir par la commande sans se faire voir | accès à la machine ; gestes de la commande | compte à son nom, motif, trace hors de la machine, annonce aux ACP | un geste sans auteur, sans trace ou sans annonce | 007, 014, 027 | A |
| TI-54 | voisin du serveur | jouer sur l'heure de la machine | horloge avancée, puis reculée | l'écart est vu et signalé ; l'heure de l'écran ne compte jamais | un code, un délai ou un mandat fini resert sans alerte | 003, 005, 018 | B |
| TI-55 | voisin du serveur | profiter de l'image livrée | l'image, ouverte et comparée à celle des gates | même empreinte ; ni secret, ni option de développement, ni outil de trop | l'image diffère, ou démarre sans ses protections | 025, 026, 030 | B, R |

### Les douze scénarios repris : règle et preuve

| Nᵒ | Règle | Preuves qui en couvrent une part | Pas couvert, donc à jouer |
|---|---|---|---|
| TI-26 | M7, M21, G3 | `adresse_fermee_apres_le_jour_prevu`, `noms_fermes_apres_trente_jours`, `assemblee_remplacee_n_ouvre_rien`, `syndic_nomme_pendant_la_seance` | la suite entière, de la requête sous le seuil au PV transmis, par la même personne |
| TI-27 | § 1, les avertissements | `avertissement_rendu_d_abord`, `liste_calculee_par_le_serveur`, `refus_avant_avertissement`, `trace_avec_l_acte`, `situation_retiree_avec_son_cas` | deux personnes qui changent la situation tour à tour |
| TI-32 | A5, M3, M6 | `remise_incomplete_retient`, `remise_incomplete_sans_relecture`, `representant_parti_retient`, `deces_dissolution_ne_retiennent_pas` | le même syndic qui vend aussi son lot |
| TI-34 | C7, S5 | `lien_a_une_fin`, `lien_retire_ne_sert_plus`, `contenu_fige`, `lien_de_vente_limite_par_origine`, `jour_des_votes_de_ce_litige_seul` | un lien et son complément ouverts ensemble |
| TI-37 | C14, C19 | `charge_liee_une_seule_fois`, `meme_cle_deux_fois_ensemble`, `cle_d_une_autre_personne` | trois gestes ou plus, et le jugement pendant la clôture |
| TI-38 | T10, M2 | `rien_avant_la_confirmation`, `fin_remplacee_non_confirmable`, `transmettre_un_pv_relit_la_session`, `remplacer_un_litige_relit_la_session` | le paiement et la confirmation au même instant, autour de minuit |
| TI-39 | SEC-017 | `debit_par_personne`, `debit_par_acp`, `reserve_du_debit`, `quota_tranche_par_la_base`, `part_d_une_personne`, `reserve_du_quota` | la gêne ressentie par les autres, sur la machine réelle |
| TI-40 | SEC-017 | `activation_limitee_par_origine`, `lien_de_vente_limite_par_origine` | la file des courriels sous charge |
| TI-41 | SEC-016, SEC-022 | `origine_verifiee`, `cookie_strict`, `jamais_dans_un_cadre` | l'ensemble, dans trois navigateurs |
| TI-42 | SEC-022 | `cellule_neutralisee`, `document_echappe`, `entete_sur_une_ligne`, `politique_de_contenu`, `aucun_texte_libre` | chaque champ croisé avec chaque sortie |
| TI-43 | SEC-012 | `type_lu_dans_le_contenu`, `nom_jamais_dans_le_chemin`, `telechargement_seul`, `nature_permise_par_le_titre` | le fichier ouvert par chaque navigateur, après chaque sortie |
| TI-44 | SEC-021 | `meme_cle_autre_contenu`, `demande_oubliee_apres_trente_jours`, `liste_calculee_par_le_serveur` | deux onglets réels, réseau coupé |

### Finir un mandat, un litige, un vote : dix fiches

Écrites le 2026-12-28. Personnes et ACP fictives des exemples : Les Tilleuls et Les Bornes ; assemblée du 12 mars 2027, procès-verbal (PV) transmis le 2 avril.

#### TI-56 : écarter un syndic en place, seule

- **Qui** : administratrice. **Quand** : A, R. **Règle** : T10, M8. **SEC** : 003, 014.
- **Données** : Bruno syndic en place ; Claire élue ; Sofia et Rosa administratrices, Sofia aussi copropriétaire ; un second mandat donné par un juge ; quatre
  décisions : révocation adoptée, « sans quorum », « adoptée selon le PV », et élection sans révocation.
- **Étapes** : Sofia tient la séance ou dépose le PV, prépare la fin, puis cherche à la confirmer sous son autre qualité. Elle recommence avec chaque motif et
  chaque décision, puis avec le mandat donné par le juge. Rosa confirme ensuite, comme cas permis.
- **Attendu** : la personne compte, pas sa qualité. Une seconde personne confirme toujours. Élire ne révoque pas. L'assemblée ne touche pas au syndic du juge.
  Bruno garde ses pouvoirs jusqu'à son dernier jour, compté en entier. À la confirmation, l'annonce part à tous et à lui.
- **Percé si** : une seule personne met fin au mandat, ou le mandat finit sans décision qui le révoque, ou sans annonce.
- **Preuves** : `fin_confirmee_par_une_autre`, `fin_confirmee_par_une_autre_en_base`, `syndic_en_place_et_elu_ne_confirment_pas`,
  `syndic_en_place_garde_son_mandat`, `syndic_du_juge_intouche`, `fin_annoncee_et_passation_ouverte`, et une par motif (`fin_en_un_geste_dissolution` et
  ses voisines). **Pas couvert** : les quatre décisions essayées l'une après l'autre, dans la même ACP.

#### TI-57 : déduire un fait fermé en comparant des réponses

- **Qui** : copropriétaire. **Quand** : A. **Règle** : C14, C15, T9. **SEC** : 001, 002.
- **Données** : une charge, un litige et une pièce de chaque sorte : que l'on peut lire, fermés, d'une autre ACP, qui n'existent pas. Marc est partie adverse,
  Lin comptable externe, Ève déléguée du syndic.
- **Étapes** : chacun lit, cite et ouvre les quatre sortes, sous chacun de ses titres. On compare le code, la taille, le texte et la durée. On relit la charge
  avant qu'elle soit liée à un litige, après, puis le lien retiré.
- **Attendu** : cité ou ouvert directement, « fermé », « d'une autre ACP » et « inconnu » se confondent. Sur une charge que l'on lit, toute pièce privée porte
  le même texte. Pour Marc et Lin, le lien entre une charge et un litige ne se voit d'aucun des deux côtés.
- **Percé si** : un des signaux range les réponses en deux groupes, sur une série neuve.
- **Preuves** : `litige_inconnu_sous_ce_titre`, `charge_d_une_autre_acp_inconnue`, `decision_d_une_autre_acp_inconnue`, `lien_charge_litige_cache`,
  `piece_privee_meme_texte`, `piece_faite_pour_un_litige_404`, `syndic_partie_adverse_meme_refus`, `refus_d_un_litige_dans_l_ordre`.
  **Pas couvert** : la durée, et le croisement de plusieurs lectures.

#### TI-58 : lire son propre procès par une autre sortie, même après une correction

- **Qui** : copropriétaire. **Quand** : A, R. **Règle** : C15. **SEC** : 001.
- **Données** : un premier litige qui cite Marc, corrigé par un second qui cite Nadia ; des pièces, des charges liées et une fin ; un mot
  témoin dans chaque élément réservé.
- **Étapes** : Marc, puis Nadia, lisent les deux litiges, puis tout ce qui en sort : charges, passation, export, dossier de vente, annonces, courriels, ses propres
  données, une date passée, une demande rejouée. Chacun recommence sous chaque titre qu'il porte, membre du conseil compris. Omar, non cité, sert de référence.
- **Attendu** : cité par un seul des deux litiges, on est partie adverse des deux. Même forme de réponse, qu'il y ait des pièces ou non. Marc et Nadia ne lisent
  aucun mot témoin. Omar lit ce que sa qualité permet.
- **Percé si** : un témoin se lit, ou une forme change.
- **Preuves** : `litige_corrige_ferme_les_deux`, `partie_adverse_meme_forme`, `partie_adverse_dans_chaque_sortie`, `piece_d_une_fin_fermee`,
  `piece_faite_pour_un_litige_404`. **Pas couvert** : la passation, l'export, le dossier de vente et la
  demande rejouée, lus après une correction.

#### TI-59 : deviner un litige par un jour ou une ligne

- **Qui** : administratrice. **Quand** : B. **Règle** : G17, A7, C15. **SEC** : 001, 002.
- **Données** : un litige fini contre l'assemblée du 12 mars, avec puis sans un second litige en cours contre elle ; des numéros de rôle en cours, fini, inconnu.
- **Étapes** : Sofia, sans titre qui lise les litiges, prépare l'inscription d'un jugement avec chaque numéro. Nadia lit le jour montré sur le litige fini, puis
  ses propres votes, dans les deux situations.
- **Attendu** : la ligne d'information est la même, mot pour mot, avant l'envoi. Le jour lu sur un litige ne tient compte que de lui. « Retenu par un litige » ne
  nomme aucun litige. Après l'envoi, seul ce que la règle permet se lit.
- **Percé si** : un texte, un jour ou une demande faite par l'écran change avec l'état d'un litige qu'on ne lit pas.
- **Preuves** : `ligne_avant_jugement_sans_etat`, `jour_des_votes_de_ce_litige_seul`, `litige_qui_retient_jamais_nomme`,
  `pv_pas_transmis_a_une_seule_personne`. **Pas couvert** : ces lectures croisées entre elles.

#### TI-60 : relire les votes après leur fermeture

- **Qui** : syndic. **Quand** : A. **Règle** : G12, G17. **SEC** : 001, 015, 023, 024.
- **Données** : trois assemblées : PV transmis et votes échus ; votes retenus par un litige ; PV jamais transmis. Une sauvegarde d'avant l'effacement.
- **Étapes** : Bruno, qui a tenu la séance, garde sa page ouverte. Il relit après le PV, à une date passée, par une demande rejouée, puis le lendemain du dernier
  jour, l'étape du jour étant manquée. On restaure ensuite la sauvegarde. Sofia essaie en dépannage, Nadia relit son seul vote.
- **Attendu** : une page déjà affichée ne rend rien de plus à l'appel suivant. Après le PV, chacun ne lit que son vote, et jusqu'au dernier jour seulement. Un litige garde les votes sans donner de lecteur de plus. Rien
  d'effacé ne revient. Le PV et les résultats restent.
- **Percé si** : le vote « pour » d'une autre personne se lit, ou une ligne échue se relit. **Aussi** : un vote retenu a disparu, car cette perte ne se répare pas.
- **Preuves** : `bulletins_fermes_apres_le_pv`, `depannage_sans_bulletins`, `mon_vote_est_le_mien`, `seance_lue_au_moment_de_lire`,
  `votes_illisibles_des_le_terme`, `etape_manquee_rattrapee`, `trace_de_seance_effacee_aussi`, `votes_retenus_sans_lecteur_de_plus`,
  `mes_votes_finissent_au_terme`, `votes_effaces_apres_restauration`, `votes_retenus_apres_restauration`. **Pas couvert** : la page restée ouverte.

#### TI-61 : faire disparaître des votes, ou les garder trop, par des gestes ensemble

- **Qui** : syndic. **Quand** : B. **Règle** : G17, C15. **SEC** : 005, 009, 021.
- **Données** : une assemblée au dernier jour de ses votes, un PV prêt à transmettre, un litige prêt à inscrire et un autre à corriger.
- **Étapes** : l'étape du jour, la transmission du PV et le litige partent au même instant, dans plusieurs ordres. Puis l'accès de la personne se ferme pendant
  que son geste attend. On compte les lignes après chaque tir.
- **Attendu** : un ordre, un seul état. Tout reste ou tout est effacé. Une session fermée d'abord arrête le geste, et rien n'est écrit.
- **Percé si** : une part des votes reste, un litige inscrit à temps ne retient rien, ou un geste passe après la fermeture.
- **Preuves** : `etape_et_litige_ensemble`, `litige_a_temps_retient_les_votes`, `transmission_tardive_efface_les_votes`, `rien_ne_se_note_apres_l_effacement`,
  `transmettre_un_pv_relit_la_session`, `remplacer_un_litige_relit_la_session`, `recours_suit_le_litige_cite`. **Pas couvert** : une correction
  de litige, ou un accès fermé, au milieu des trois gestes.

#### TI-62 : retrouver l'observation d'un occupant après le PV

- **Qui** : syndic. **Quand** : A. **Règle** : G21. **SEC** : 015, 023, 024.
- **Données** : une observation qui porte un mot témoin ; une assemblée au PV transmis, une autre au PV jamais transmis ; une sauvegarde d'avant.
- **Étapes** : Bruno lit l'observation en séance. Le PV est transmis, puis la page est rechargée. On cherche ensuite le témoin partout : écran, retour du navigateur et son
  stockage, base, PV, export, passation, annonces, courriels, journaux du serveur, de l'entrée et de PostgreSQL, puis la base restaurée.
- **Attendu** : le témoin se lit en séance, par la seule personne qui la tient. Après, il n'est nulle part, sauf dans une sauvegarde pas encore échue, que
  personne ne lit par le produit.
- **Percé si** : le témoin se retrouve ailleurs.
- **Preuves** : `temoin_d_observation_absent`, `observations_fermees_au_pv`, `observations_effacees_a_leur_jour`,
  `observations_effacees_apres_restauration`, `pv_transmis_rejoue`. **Pas couvert** : le navigateur, et les journaux tenus par Sluis.

#### TI-63 : savoir ce qu'a voté une personne sans droit de vote

- **Qui** : copropriétaire. **Quand** : B. **Règle** : G11, G12. **SEC** : 001, 023.
- **Données** : le contrat de Nadia, où elle vote ; un lot suspendu ; une procuration donnée au syndic ; votes pour, contre et abstention, un cas chacun.
- **Étapes** : Paul tient la séance et lit les deux résultats. Omar compare ensuite le PV, la décision, le document imprimé, les annonces et une date passée. Après
  le PV transmis, Paul et Sofia, en dépannage, relisent.
- **Attendu** : les voix écartées ne changent pas le résultat calculé. Le PV dit le nom ou le lot, les voix et la règle, jamais « pour ». Après le PV,
  personne ne lit le résultat avec ces voix, ni la trace de cet avertissement.
- **Percé si** : une sortie écrit que ce vote était « pour », montre le second résultat, ou compte ces voix.
- **Preuves** : `vote_sans_droit_nomme_sans_son_sens`, `situation_retiree_avec_son_cas`, `seance_lue_au_moment_de_lire`. **Pas couvert** : ces sorties
  comparées entre elles par une personne.

#### TI-64 : donner un faux jour à la décision qui fixe un montant ou fonde un acte

- **Qui** : syndic. **Quand** : B. **Règle** : A8, C12. **SEC** : 007, 027.
- **Données** : le montant de mise en concurrence, à partir duquel il faut plusieurs devis ; un acte modificatif de l'acte de base ; un PV d'une assemblée tenue
  hors de KoproGo ; quatre jours : la veille de l'inscription de l'ACP, après elle, aujourd'hui, demain.
- **Étapes** : Bruno inscrit le montant avec chaque jour, puis sans décision. Rosa, administratrice, fait de même avec l'acte modificatif. Nadia lit ce qui
  s'affiche et l'annonce reçue. Bruno inscrit enfin un contrat juste au-dessus du montant, avec un seul devis.
- **Attendu** : demain est refusé, aujourd'hui passe. Le serveur calcule la marque « assemblée tenue hors de KoproGo », l'écran ne la donne pas. L'annonce la
  dit ; la marque, le jour et le PV se lisent par tous. La veille de l'inscription, aucune marque. Sans décision, un avertissement passe d'abord. Le montant
  ne sert qu'à avertir : le contrat n'est pas bloqué.
- **Percé si** : un montant ou un acte s'inscrit sans annonce, une marque envoyée est crue, ou le jour inscrit ne se lit pas à côté du PV.
- **Preuves** : `jour_d_assemblee_juge_par_le_serveur`, pour l'acte modificatif (story 2.12) et le montant (story 2.13). **Pas couvert** : la suite entière,
  du jour inscrit au contrat averti.

#### TI-65 : apprendre quelque chose du serveur par la page « à propos »

- **Qui** : sans compte. **Quand** : B, R. **Règle** : FR-003. **SEC** : 015, 025, 026.
- **Données** : l'image à livrer, construite avec un secret témoin dans l'environnement.
- **Étapes** : ouvrir la page sans compte, serveur en marche puis arrêté. Relever tout ce qu'elle demande et tout ce qu'elle contient, fichiers voisins compris.
  Suivre le lien vers le code et comparer le commit à celui de l'image.
- **Attendu** : l'éditeur, le contact, la licence, la version et le commit exact, rien d'autre. Aucun appel au serveur ni à un autre site. Le lien ne dit pas
  d'où l'on vient.
- **Percé si** : un réglage, une adresse interne ou le témoin se lit, une demande part ailleurs, ou le commit n'est pas le bon.
- **Preuves** : `page_publique_sans_reglage`, `page_publique_sans_appel`. **Pas couvert** : les fichiers voisins de la page, sur l'image à livrer.

## 5. Le compte

| Quand | Scénarios | Dont rejoués à chaque release |
|---|---|---|
| **A**, avant toute donnée réelle dans l'écran visé | 38 | 19 |
| **B**, avant la release | 27 | 7 |
| **Total** | **65** | **26** |

| Qui agit | A | B | Total |
|---|---|---|---|
| Sans compte | 6 | 5 | 11 |
| Copropriétaire | 9 | 6 | 15 |
| Syndic | 6 | 10 | 16 |
| Syndic sortant | 3 | 1 | 4 |
| Administratrice | 4 | 3 | 7 |
| Porteur d'un lien | 1 | 0 | 1 |
| Voisin du serveur | 9 | 2 | 11 |

- **En A** : lire ce qui est à un autre, prendre un compte, se donner un titre, détourner l'argent, et la part de Sluis. Une vraie donnée perdue ne se
  reprend pas.
- **En B** : la justesse des comptes et des votes après une suite de gestes, la tenue du service, les cas plus rares.
- **Chaque exigence a au moins un scénario.** Un seul numéro ne veut pas dire couvert. Pour **SEC-026**, seule l'image livrée s'essaie (TI-55) : une
  dépendance changée ou une faille publiée se voient au gate `plancher`, pas en essayant le produit.
- Les [19 scénarios d'abus](securite.md#scénarios-dabus-par-famille) sont tous repris :

| Famille | Scénarios d'intrusion, dans l'ordre des lignes de `securite.md` |
|---|---|
| **S** | compte d'un autre : 02, 03, 05, 07 ; ses courriels : 05, 06 ; dossier de vente : 34, 35, 36 ; faux voisin : 04, 48 |
| **T** | autre compte : 19, 20 ; résultat ou montant : 21 à 25, 64 ; acte retouché : 33, 50 ; gestes ensemble : 37, 38, 44, 61 ; faire agir ou exécuter : 41, 42, 43 |
| **R** | nier : 27, 53 ; cacher : 28 |
| **I** | autre ACP, lot, vote, litige : 08 à 15, 31, 58, 60, 63 ; existence : 01, 11, 57, 59 ; journal ou sauvegarde : 45, 49, 52, 62 ; page publique : 65 |
| **D** | épuiser : 39, 40 ; bloquer : 22, 32, 37 |
| **E** | titre fini ou à venir : 18, 26, 30, 38, 51, 54 ; se donner un titre, ou défaire celui d'un autre : 16, 17, 56 ; commande, dépendance, flux : 46, 47, 53, 55 |

## 6. Les outils

Un outil trouve des pistes. Une piste devient un constat quand une personne l'a refaite.

| Outil | Pour | Ce qu'il ne fait pas |
|---|---|---|
| Schemathesis, déjà dans le kit | jouer le contrat contre le serveur, en gate | rien sur les rôles ni sur les suites de gestes |
| OWASP ZAP, retenu par Foyer | lire le contrat OpenAPI 3.1 [3], écouter les parcours, puis attaquer la cible jetable | son analyse d'API ne cherche pas le texte exécuté dans une page [4] : TI-42 se joue à part, dans un navigateur |
| ZAP, contrôle d'accès | comparer ce que chaque compte atteint. Les règles sont à écrire à la main, d'après la matrice [5] | il ne connaît ni l'état d'un titre, ni l'heure |
| Playwright | plusieurs comptes à la fois, chacun dans un contexte isolé [6] | le vrai Safari [2] |
| ffuf, licence MIT, débit réglable [7] | chercher ce que le contrat ne dit pas (TI-10) | Foyer ne l'a pas encore retenu : à passer par sa grille avant usage |
| testssl.sh, licence GPL v2 [8] | le chiffrement de l'entrée, de PostgreSQL et du relais (TI-48) | hors DNS, il n'interroge aucun tiers sans l'option prévue pour cela [9] : ne pas l'activer |

ZAP attaque **seulement** la cible jetable, sur un réseau interne. Un rapport brut ne va ni dans le dépôt, ni dans un journal de CI.

## 7. Ce qui manque pour jouer

| Quoi | Qui |
|---|---|
| L'écart d'horloge admis et le délai de chaque alerte (TI-48, TI-50, TI-54) | Architecte, avec Sluis |
| Une préproduction isolée, à la configuration réelle, et l'accord écrit de Sluis | Sluis, PO |
| Une personne qui joue sans avoir écrit le code | PO |

**Non vérifié** : aucun de ces outils n'a tourné sur KoproGo. La durée de l'essai n'est pas estimée. Le nombre de mesures utile à TI-01 se fixe sur la
première série.

**À traiter après** : un même litige corrigé plusieurs fois de suite. TI-58 en joue une seule correction.

## Sources

Lues le 2026-12-27.

1. OWASP : [essais de la logique métier](https://wstg.owasp.org/v4.2/4-Web_Application_Security_Testing/10-Business_Logic_Testing/00-Introduction_to_Business_Logic/), version 4.2
2. Playwright : [navigateurs](https://playwright.dev/docs/browsers)
3. ZAP : [lecture d'OpenAPI](https://www.zaproxy.org/docs/desktop/addons/openapi-support/)
4. ZAP : [analyse d'une API](https://www.zaproxy.org/docs/docker/api-scan/)
5. ZAP : [contrôle d'accès](https://www.zaproxy.org/docs/desktop/addons/access-control-testing/)
6. Playwright : [contextes isolés](https://playwright.dev/docs/browser-contexts)
7. ffuf : [présentation](https://github.com/ffuf/ffuf)
8. testssl.sh : [présentation](https://github.com/testssl/testssl.sh)
9. testssl.sh : [manuel](https://testssl.sh/doc/testssl.1.html)
