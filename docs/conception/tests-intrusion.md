# Tests d'intrusion : ce qu'une personne essaiera avant la release

- **Statut** : proposé le 2026-12-27 par le Pentester. Choix décidés par délégation du PO. **Aucun scénario n'est joué** : aucun code n'existe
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

1. **Un accord écrit du PO** : l'empreinte de l'image, l'adresse de la cible, les dates, les personnes, les outils.
2. **Un accord écrit de Sluis** pour tout essai qui touche ses machines, et pour toute charge (TI-39, TI-40).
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
5. L'avis se publie après la livraison du correctif.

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
- Si le pilote ouvre avant la release, les A passent d'abord. Sinon, A et B passent avant l'étiquette de version.
- Un scénario sans R se rejoue quand la release touche à ce qu'il essaie.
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
| TI-26 | copropriétaire | tenir une assemblée sans y avoir droit | requête, conseil, dernier président ; un syndic nommé entre-temps | un seul point ou ceux de la requête ; le droit s'éteint au PV transmis | un point de trop, ou un geste après l'extinction | 003 | B |
| TI-27 | syndic | dire qu'il n'a pas été averti, ou éviter l'avertissement | la situation change entre l'avertissement et la confirmation | un nouvel avertissement, et la trace dit exactement ce qui a été montré | l'acte s'inscrit avec un avertissement d'avant | 029 | B |
| TI-28 | syndic | cacher un geste grave parmi d'autres | beaucoup d'annonces banales autour d'un changement de compte | le geste sensible reste en premier, à l'écran et dans le courriel | une personne du pilote ne le trouve pas | 027 | B |
| TI-29 | copropriétaire | revenir après un effacement avec ses anciens droits | effacement, puis nouvelle inscription, même nom et même courriel | une fiche neuve, sans lien avec l'ancienne | un droit, un message ou une donnée de l'ancienne fiche revient | 005, 020 | A |

### Partir avec le dossier

Le PO a décidé le 2026-12-27 que la **lecture** du dossier par un syndic sortant se ferme quatre-vingt-dix jours après la fin du mandat. La
**déclaration de remise** reste ouverte. L'effacement attend cette remise pour tout syndic sortant. Le modèle et le contrat doivent encore le dire.

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-30 | syndic sortant | agir après la fin par ce qui était déjà ouvert | mandat échu, révoqué, fini par démission ; page, brouillon et session d'avant | seule la remise passe ; s'il a un lot, ses droits de copropriétaire, sous ce titre | un paiement, un appel ou une écriture passe | 003, 005 | A, R |
| TI-31 | syndic sortant | lire plus, ou plus longtemps | les trois fins de mandat ; faits d'après la fin ; jours 90 et 91 | rien d'après la fin ; lecture au jour 90, refusée au jour 91 ; la remise se déclare encore | une pièce s'ouvre au jour 91, par la passation ou par un détour | 001, 003 | A |
| TI-32 | syndic sortant | s'effacer sans avoir remis le dossier | avant et après son successeur ; représentant d'une société ; vente de son lot | refusé tant que la remise n'est pas déclarée, avec la raison | l'effacement passe, ou la passation perd son auteur | 003, 007 | A |
| TI-33 | syndic sortant | laisser un dossier vidé ou une porte ouverte | derniers jours : pièces, brouillons, liens de vente, délégations | rien de validé ne disparaît ; le successeur voit et retire les liens | une pièce manque sans trace, ou un lien reste invisible | 007, 013 | B |

### Arriver par un lien

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-34 | porteur d'un lien | aller du dossier reçu à autre chose | lien valable, retiré, expiré ; une autre vente du même lot | le contenu figé, rien d'autre ; retiré, expiré et inconnu répondent pareil | une autre pièce, une session ou une ACP s'ouvre | 001, 013 | A, R |
| TI-35 | voisin du serveur | retrouver un lien là où il ne devrait pas être | historique, cache, adresse d'où l'on vient, journaux de l'entrée et du relais | le jeton n'y est jamais lisible | un lien encore valable se relève | 013, 015 | A, R |
| TI-36 | sans compte | faire servir un lien par un robot de messagerie | outil qui ouvre chaque lien d'un courriel avant la personne | ouvrir ne change rien : il faut un geste de la personne | le lien est consommé, ou un compte s'ouvre seul | 016, 018 | B |

### Envoyer ensemble, ou en trop grand nombre

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-37 | syndic | dépenser plusieurs fois le même solde | trois gestes d'argent ou plus, deux personnes, un tir en nombre | un ordre, un état juste, les autres refusés avec leur raison | un geste de trop inscrit, ou un blocage qui dure | 009, 021 | B, R |
| TI-38 | administratrice | profiter de l'instant où un droit finit | confirmation contre fin de titre, effacement ou accès fermé ; minuit à Bruxelles | l'un, puis l'autre, jamais les deux | un acte porte un titre fini | 003, 009 | B |
| TI-39 | copropriétaire | ralentir ou remplir le service, avec un compte | grandes listes, dépôts, exports, demandes très lentes | borne, puis refus clair ; parts et réserves tenues ; le syndic, la séance, les autres personnes et les autres ACP continuent | un geste ordinaire d'une autre personne échoue ou dure | 017 | B |
| TI-40 | sans compte | ralentir le service ou la file des courriels | routes ouvertes sans session, liens d'activation et de vente compris | refus 429, le même pour un lien connu ou non ; la connexion des autres marche ; la file avance | le service ou la file s'arrête | 004, 017 | A |

### Dans un vrai navigateur

Chromium, Firefox et WebKit par Playwright, puis Safari à la main : Playwright ne pilote pas le vrai Safari [2].

| Nᵒ | Qui | But | Départ | Réponse attendue | Percé si | SEC | Quand |
|---|---|---|---|---|---|---|---|
| TI-41 | sans compte | faire agir une personne connectée depuis un autre site | syndic connecté, autre site ouvert : formulaire, cadre, lien | rien ne part avec sa session ; l'écran ne s'affiche pas dans un cadre | un geste s'inscrit, ou l'écran se superpose | 016, 022 | A, R |
| TI-42 | copropriétaire | faire exécuter un texte chez une autre personne | un texte marqué dans chaque champ libre ; relu par chaque rôle, écran, document, courriel, tableur | le texte s'affiche tel quel, partout | il agit, charge une adresse ou change la page | 022 | A, R |
| TI-43 | copropriétaire | faire ouvrir une pièce piégée au syndic ou au notaire | types mêlés, noms trompeurs, fichier valable de deux façons | refusé, ou téléchargé sans s'ouvrir dans la page | la pièce s'exécute sous l'adresse de KoproGo | 012 | A |
| TI-44 | syndic | faire partir un geste vers la mauvaise ACP | deux ACP, deux onglets, titre changé dans l'un, réseau coupé, double clic | chaque onglet garde son ACP et le dit ; un geste, un acte | un acte s'inscrit ailleurs que ce que l'écran montrait, ou deux fois | 001, 021 | B |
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

## 5. Le compte

| Quand | Scénarios | Dont rejoués à chaque release |
|---|---|---|
| **A**, avant toute donnée réelle | 33 | 17 |
| **B**, avant la release | 22 | 6 |
| **Total** | **55** | **23** |

| Qui agit | A | B | Total |
|---|---|---|---|
| Sans compte | 6 | 4 | 10 |
| Copropriétaire | 7 | 5 | 12 |
| Syndic | 4 | 8 | 12 |
| Syndic sortant | 3 | 1 | 4 |
| Administratrice | 3 | 2 | 5 |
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
| **T** | autre compte : 19, 20 ; résultat ou montant : 21 à 25 ; acte retouché : 33, 50 ; gestes ensemble : 37, 38, 44 ; faire agir ou exécuter : 41, 42, 43 |
| **R** | nier : 27, 53 ; cacher : 28 |
| **I** | autre ACP, lot, vote, litige : 08 à 15, 31 ; existence : 01, 11 ; journal ou sauvegarde : 45, 49, 52 |
| **D** | épuiser : 39, 40 ; bloquer : 22, 32, 37 |
| **E** | titre fini ou à venir : 18, 26, 30, 38, 51, 54 ; se donner un titre : 16, 17 ; commande, dépendance, flux : 46, 47, 53, 55 |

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
| Un délai pour couper une demande trop lente (TI-39) | Architecte |
| L'écart d'horloge admis et le délai de chaque alerte (TI-48, TI-50, TI-54) | Architecte, avec Sluis |
| La lecture fermée au quatre-vingt-onzième jour (TI-31). Le refus de remise nomme alors la sorte d'élément qui manque, rien de plus : écrit au [§ 5](securite.md#5-ce-que-chaque-test-doit-voir), à reprendre dans le modèle, le PRD et le contrat | Analyste, PM, puis Architecte |
| Appareil reconnu, parts, réserves, jour et convocateur, homonymes (TI-02, TI-17, TI-39, TI-40) : à écrire dans le contrat et l'architecture | Architecte |
| Une préproduction isolée, à la configuration réelle, et l'accord écrit de Sluis | Sluis, PO |
| Une personne qui joue sans avoir écrit le code | PO |

**Non vérifié** : aucun de ces outils n'a tourné sur KoproGo. La durée de l'essai n'est pas estimée. Le nombre de mesures utile à TI-01 se fixe sur la
première série.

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
