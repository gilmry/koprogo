# Product Brief : KoproGo

- **Statut** : version 2 validée par @gilmry le 2026-12-24.
- **Version 2** : deux publics successifs, moins de vingt lots en 0.1.0, vingt et plus en
  0.2.0. Syndics bénévoles et professionnels. Changent les
  sections 1, 5bis, 6, 10, 11, 12, 13, 15, 17, 18 et 19.
- **Aligné le 2026-12-27** sur la décision du PO qui remplace l'avis obligatoire d'un juriste par un
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) : sections 2, 15 et 19. Puis sur deux autres décisions du PO, du
  même jour : une aide à la conformité, sans garantie (section 5), et le mandat échu (section 10).
- **Date** : 2026-12-24
- **Porte Foyer** : `nouveau`
- **Accompagné de** : [normes.md](../domaine/normes.md) (la loi, article par
  article) et [modele-de-domaine.md](../domaine/modele-de-domaine.md) (toutes les
  règles numérotées)

Ce brief se lit sans connaître l'ancien code. Ce que personne n'a encore confirmé
porte la marque `[hypothèse à valider]`.

## 1. Vision

Donner à chaque association de copropriétaires belge son **jumeau numérique exact** :
ses lots, ses assemblées, ses comptes et ses mandats, tenus selon le Code civil, qui
lui appartiennent et qui restent quand le syndic change.

On commence par les ACP de **moins de vingt lots**. Celles de **vingt lots et plus**
viennent juste après, sur le même noyau.

Le produit sert les syndics **bénévoles et professionnels**. La loi leur demande la même
chose. Ils n'ont ni le même temps, ni le même métier.

## 2. Parties prenantes

| Qui | Place |
|---|---|
| L'ACP | Souveraine. Elle possède toutes ses données |
| Copropriétaires | Décident en assemblée, paient, contrôlent |
| Syndic, bénévole ou professionnel | Exécute un mandat donné par l'ACP |
| Conseil de copropriété, commissaire aux comptes | Contrôlent |
| Comptable | Travaille pour le syndic, ou pour l'ACP directement |
| Notaire | Demande et reçoit des pièces lors d'une vente |
| @gilmry | PO, signe les règles et tranche |
| Syndic professionnel ou comptable du pilote | Relit, avant leur usage réel, les règles du groupe B du [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand). **Personne n'est encore nommé** |
| Juriste | Répond seulement s'il reste un doute |

## 3. Ce qui pousse le projet

- **La loi est impérative et précise.** Une assemblée au quorum mal compté ou un vote
  à la mauvaise majorité s'attaque en justice.
- **La mémoire de l'ACP dépend du syndic.** À chaque changement, le dossier est à
  reconstituer.
- **Les petites ACP n'ont pas d'outil à leur taille.** `[hypothèse à valider]`
- **KoproGo doit prouver la méthode.** C'est un produit Foyer comme un autre : fabriqué
  avec Foyer, déployé par Sluis, appuyé sur Kongruenz.

### Ce que le premier KoproGo a appris

Un premier KoproGo a été écrit très vite, sans modèle signé. C'était une erreur, et
elle est assumée publiquement. Il comptait 626 routes, 722 scénarios et 2 635
commits. Sur 30 obligations légales suivies, 19 n'étaient appelées par aucun
parcours du produit.

| Ce qui s'est passé | Ce qu'on fait maintenant |
|---|---|
| Le code est venu avant le modèle | Aucune ligne avant un modèle signé |
| On a pensé SaaS : l'« organisation » cloisonnait les données (137 filtres SQL sur l'organisation, 16 sur l'ACP) | L'ACP est la seule frontière. Le mot « organisation » n'existe pas |
| L'ACP est arrivée sept mois après, le mandat de syndic plus de dix mois après, sans table | L'ACP, les titres et les mandats sont les premières choses construites |
| Le contrôle d'accès était ajouté au cas par cas : 13 cas d'usage sur 696 nommaient l'ACP | L'accès est dans la signature de chaque cas d'usage. L'oublier ne compile pas |
| La loi avait été recopiée, puis codée sans relire la source. Quorum et majorités étaient faux | Une règle cite l'article officiel lu, et sa date |
| On comptait les tests | On compte les règles prouvées par un parcours réel |
| On décidait sans appliquer | Une décision a une story qui la prouve, ou elle reste ouverte |
| On corrigeait les symptômes | Un défaut de règle se corrige d'abord dans le modèle |
| Tout avançait de front : énergie, objets connectés, voisinage, avant une assemblée valable | Le noyau d'abord, les briques ensuite, une à la fois |
| Le produit portait aussi son infrastructure | Sluis s'en charge. KoproGo ne contient que l'application |

La cause commune : personne n'avait signé les règles du domaine.

## 4. Le problème

Une ACP est une personne morale, mais elle n'a pas de mémoire à elle. Ses pièces sont
chez le syndic, ses comptes dans le logiciel du syndic, ses décisions dans des PV
épars. Le copropriétaire ne peut pas vérifier simplement qu'une décision a été prise
dans les règles, que sa part est juste ou que le mandat du syndic court encore.

## 5. La proposition de valeur

- **L'ACP garde tout.** Changer de syndic ne déplace aucune donnée.
- **La loi est dans l'outil.** Quorum, majorités, délais et incompatibilités sont
  calculés, expliqués et reliés à leur article.
- **Une aide à la conformité, sans garantie.** KoproGo aide à respecter la loi. Il ne
  garantit pas qu'un acte est conforme, et ne remplace ni un professionnel, ni un juge.
  Il avertit une fois, garde la trace, et la personne décide. Il ne refuse que dans cinq
  cas : agir sans titre, modifier un acte validé, toucher aux données personnelles sans
  droit, saisir l'impossible, mettre en danger les comptes ou l'argent. (PO, 2026-12-27)
- **Rien ne s'efface en silence.** Un acte validé ne se modifie pas. On l'annule ou on
  le remplace, et les deux restent visibles.
- **Personne n'agit sans titre.** Chaque acte dit qui l'a fait et à quel titre.
- **Pas d'offre commerciale pour le moment.** Ni abonnement, ni organisation cliente.

## 5bis. Marché et besoin

- **D'abord** : une ACP de moins de vingt lots, souvent à syndic bénévole. **Aucune
  n'est encore trouvée.**
- **Ensuite** : une ACP de vingt lots ou plus, le plus souvent à syndic professionnel.
  Elle demande un comptable et un conseil. `[hypothèse à valider]`
- **Test de vérité** : une vraie ACP tient une assemblée de bout en bout, et un
  juriste ou un syndic en exercice relit le PV. Non passé, donc tout le besoin est
  `[hypothèse à valider]`.
- **Taille du marché** : aucun chiffre sourcé. Les nombres de l'ancien projet ne sont
  pas repris.
- **Diffusion** : par la communauté, sous licence AGPL-3.0.

À mener avant l'incrément 2 : trois entretiens, avec un syndic bénévole, un syndic
professionnel et un copropriétaire.

## 6. Personas

| Persona | Veut | Vit aujourd'hui |
|---|---|---|
| **Bruno**, syndic bénévole de 8 lots | Tenir son assemblée sans faute et rendre des comptes simples | Un tableur, des courriels, la peur de l'erreur |
| **Claire**, syndic professionnelle, plusieurs ACP | Reprendre une ACP avec tout son dossier | Des cartons et des exports incomplets |
| **Nadia**, copropriétaire | Voter, comprendre sa part, vérifier | Elle reçoit un montant sans explication |
| **Paul**, membre du conseil | Contrôler sans devoir réclamer | Il dépend de ce que le syndic veut montrer |
| **Anne**, comptable du cabinet | Encoder pour les ACP du syndic | Des accès partagés |
| **Karim**, comptable mandaté par l'ACP | Garder son accès quand le syndic change | Son accès dépend du syndic |
| **Sofia**, administratrice | Inscrire les ACP, les personnes, les titres | Elle verrait trop de choses |

**Bruno** est au centre de la 0.1.0. **Claire** y reprend une petite ACP ; ses grandes
ACP arrivent en 0.2.0, avec le vrai métier d'**Anne** et de **Karim**. **Paul** existe
dans les deux : son conseil est facultatif, puis obligatoire.

Les prénoms sont fictifs. Commissaire aux comptes et notaire agissent aussi, dans un
périmètre plus étroit.

### Le terrain : deux syndics, une seule loi

| | Bénévole | Professionnel |
|---|---|---|
| Qui | Un copropriétaire, pour son immeuble | Un cabinet, pour beaucoup d'immeubles |
| Argent | Pas de salaire : il est défrayé, sur pièces | Forfait et suppléments, selon son contrat |
| Assurance responsabilité | Obligatoire, payée par l'ACP | Obligatoire, à sa charge |
| Banque-Carrefour des Entreprises | Déclaré sur la fiche de l'ACP | Déclaré sur la fiche de l'ACP |
| Agréation professionnelle | Non, à confirmer à la source | Oui |
| Missions, délais, responsabilité | Identiques | Identiques |
| Aide attendue `[hypothèse à valider]` | Savoir quoi faire, quand et comment | Aller vite, reprendre un dossier, passer d'une ACP à l'autre |

Conséquences pour le produit :

- **Une seule règle, deux aides.** Le bénévole est guidé étape par étape, avec un
  calendrier et des modèles. Le professionnel voit d'abord ce qui presse dans toutes ses
  ACP. Aucune règle ne change selon le profil.
- **Pas de jargon.** Bruno ouvre l'outil quelques fois par an, le soir. Chaque écran dit
  ce que la loi attend et la prochaine chose à faire.
- **Le papier existe.** Recommandés, signatures à la main, voisins sans courriel : le
  produit imprime, et on lui dit ce qui a été fait.
- **La BCE doit suivre.** L'ACP y est inscrite, avec le nom de son syndic. Après un
  changement, le produit rappelle la mise à jour et montre l'écart tant qu'il dure.
- **Rien n'est parfait au départ.** Une ACP arrive avec un mandat échu, des PV manquants
  ou des soldes à reprendre. On les inscrit tels quels, datés et signalés, sans inventer
  le passé.

## 7. Capacités

De la plus fondatrice à la plus dépendante :

1. **Faire exister une ACP** : statuts, acte de base, lots, quotités.
2. **Dire qui peut agir** : personnes, qualités, mandats, délégations.
3. **Garder la preuve** : actes validés, pièces, registre, chaîne vérifiable.
4. **Décider** : convoquer, compter, voter, rédiger, transmettre.
5. **Tenir les comptes** : budgets, appels, charges, paiements, deux fonds.
6. **Passer la main** : changer de syndic, vendre un lot, rester sans syndic.

## 8. Glossaire

Ces mots font loi dans le code, l'API et les écrans.

| Mot | Sens |
|---|---|
| **ACP** | L'association des copropriétaires, personne morale, racine de tout |
| **Statuts** | L'acte de base et le règlement de copropriété, authentiques |
| **ROI** | Règlement d'ordre intérieur, sous signature privée |
| **Lot** | Une part privative et sa quote-part dans les parties communes |
| **Quotité** | Cette quote-part, en nombre entier, sur le total de l'acte de base |
| **Personne** | Un humain ou une société, inscrit une fois pour toutes les ACP |
| **Titre** | Ce qui permet d'agir dans une ACP : qualité, mandat ou délégation |
| **Qualité** | Copropriétaire, membre du conseil, commissaire aux comptes |
| **Mandat** | Pouvoir donné par l'ACP ou un juge, daté, fondé sur une pièce |
| **Mandataire** | Celui qui reçoit un mandat : syndic, comptable externe |
| **Délégation** | Part du mandat du syndic, confiée à une personne nommée |
| **Acte** | Ce qui est fait dans l'ACP. Il est brouillon, validé, annulé ou remplacé |
| **Pièce** | Le document qui fonde un acte |
| **Brique** | Un ajout facultatif, hors du noyau légal |

Mots interdits : *organisation*, *client*, *tenant*, *abonnement*, *superadmin*.

## 9. Contextes

| Contexte | Contenu |
|---|---|
| **Titres et accès** | Personnes, qualités, mandats, délégations. Délivre l'accès à une ACP |
| **Statuts et lots** | Acte de base, règlement, ROI, lots, quotités, détenteurs |
| **Assemblée** | Convocation, présences, procurations, votes, PV |
| **Comptes** | Budgets, charges, appels, paiements, fonds, clôture |
| **Dossier** | Pièces, registre des décisions, transmissions, preuve |

« Titres et accès » ne dépend d'aucun autre. Les autres passent tous par lui.

## 10. Règles à ne jamais violer

Le modèle de domaine en donne la liste complète. Celles-ci entrent dans les
constructeurs :

1. Sans titre valable dans l'ACP, tout est refusé.
2. Un titre ne vaut que pour son ACP, et seulement à ses dates.
3. Un acte validé ne se modifie jamais.
4. L'acte de base se valide si la somme des quotités égale son total.
5. Une ACP a au plus un syndic titulaire. Son mandat dure trois ans au plus.
6. Un mandat de syndic échu ne donne plus aucun pouvoir, sauf remettre le dossier. Une
   alerte part avant.
7. Sans syndic, aucun paiement. On peut lire et réunir une assemblée pour en nommer un.
8. Le quorum se constate en début de séance, en têtes **et** en quotités, ou par plus
   des trois quarts des quotités.
9. La nature de la décision fixe la majorité. Personne ne la choisit.
10. On ne vote que sur un point de l'ordre du jour.
11. Roulement et réserve sont deux comptes, au nom de l'ACP.
12. La somme des parts d'une charge égale la charge, au centime.
13. Le syndic n'est ni au conseil, ni commissaire aux comptes de la même ACP.
14. L'administrateur ne voit que ce qu'il inscrit.
15. Les règles légales sont datées : un acte se juge selon la loi de son jour.
16. Le régime d'une ACP vient de ses lots, comptés depuis l'acte de base. Personne ne le
    choisit.

## 10bis. Ce qui se fait à plusieurs

| Capacité | Commence | Valide | Reçoit | Déroulé |
|---|---|---|---|---|
| Inscrire une ACP | Administratrice | Administratrice, sur pièce | Copropriétaires | Statuts, lots, quotités, puis l'acte de base se fige |
| Nommer un syndic | Assemblée ou juge | Vote, ou jugement | Syndic, copropriétaires | Décision, inscription du mandat sur pièce, affichage, passation |
| Tenir l'assemblée | Syndic, ou requête d'un cinquième | Copropriétaires, par le vote | Tous, et les occupants pour la date | Ordre du jour, convocation, présences, quorum, votes, PV signé, registre |
| Appeler des fonds | Comptable ou syndic | Syndic | Copropriétaires | Budget voté, calcul des parts, validation, envoi avec la part de réserve |
| Payer une facture | Comptable | Syndic | Fournisseur, conseil en lecture | Encodage, rattachement à un contrat ou à une décision, validation |
| Contrôler | Conseil, commissaire | Assemblée | Copropriétaires | Lecture des pièces, rapport, approbation des comptes |
| Vendre un lot | Notaire ou vendeur | Syndic | Notaire, acheteur | Demande, pièces sous 15 jours, relevé sous 30, transfert, décompte du roulement |
| Changer de syndic | Assemblée | Vote | Nouveau syndic | Clôture du mandat, dossier sous 30 jours, l'ancien ne fait plus que transmettre |
| Dépanner | Administratrice | Motif écrit | ACP prévenue | Accès en lecture, court et visible |

## 11. La 0.1.0 : moins de vingt lots

Elle est **entièrement neuve**. On n'ouvre pas l'ancien code pour la concevoir.

Quatre incréments, dans cet ordre. Chacun se montre seul, sur l'ACP fictive « Les
Tilleuls ».

| Incrément | Contenu | Preuve |
|---|---|---|
| **1. L'ACP existe** | Inscription, acte de base figé, lots, détenteurs, titres, mandats, accès | Une personne sans titre ne voit rien. Un titre d'une autre ACP ne sert à rien |
| **2. L'ACP décide** | Convocation, présences, procurations, quorum, votes, PV, registre | Une assemblée entière, un quorum manqué puis une seconde séance |
| **3. L'ACP compte** | Budgets, charges, appels, paiements, deux fonds, décompte | Chaque part se recalcule à la main et tombe juste au centime |
| **4. L'ACP dure** | Mandat échu, ACP sans syndic, passation, vente d'un lot | « Les Tilleuls changent de syndic sans perdre une donnée » |

### Limites de la 0.1.0

- **Moins de vingt lots.** Au-delà, l'ACP ne s'inscrit pas encore, et le produit dit
  pourquoi.
- **Le minimum légal, rien de plus.** Pas de paiement en ligne, de relance automatique
  ni de vote en ligne : le produit prépare, un humain fait et constate.
- **Une petite comptabilité autonome et simplifiée**, telle que la loi la permet.

Le périmètre est réduit, pas le domaine. Le modèle porte dès maintenant les règles des
grandes ACP, pour que la suite s'ajoute sans rien refaire.

## 12. Ensuite

| Release | Public | Contenu |
|---|---|---|
| **0.1.0** | Moins de vingt lots | Le jumeau légal complet, comptabilité simplifiée |
| **0.2.0** | Vingt lots et plus | Module comptable normalisé, conseil obligatoire, associations partielles |
| Suivantes | Les deux | Confort du noyau, puis briques, une à la fois |

Deux modèles sont écrits d'avance, sans rien ajouter à la 0.1.0 : la
[comptabilité complète](../domaine/comptabilite-complete.md) pour la 0.2.0, et
[l'économie circulaire](../domaine/economie-circulaire.md) pour une brique.

### Ce qui change à vingt lots

| Sujet | Moins de vingt | Vingt et plus | Article |
|---|---|---|---|
| Comptes | Simplifiés, permis | Plan comptable normalisé, obligatoire | 3.89 § 5, 15° |
| Conseil de copropriété | Facultatif | Obligatoire | 3.90 |
| Associations partielles | Impossibles | Possibles | 3.84 |
| Assemblée, majorités, syndic, vente | Identiques | Identiques | 3.87 à 3.95 |

**Deux seuils, pas un.** Pour les comptes et le conseil, caves, garages et parkings ne
comptent pas. Pour les associations partielles, ils comptent. Quinze appartements et dix
garages font une petite ACP pour ses comptes, mais elle peut avoir des associations
partielles. Si elle en a, elle attend la 0.2.0.

### Ce que la 0.1.0 prépare pour la 0.2.0

- Le module comptable est derrière un port. Un second module se pose à côté du premier.
- Chaque mouvement garde sa date, son fonds, sa pièce, sa nature et son fondement. On
  peut donc ouvrir un plan comptable normalisé à partir de comptes simplifiés.
- Une ACP change de régime au début d'un exercice, jamais au milieu.
- Le nombre de lots est calculé depuis l'acte de base, jamais saisi.

### Quand commencer la 0.2.0

- Une vraie petite ACP a tenu une assemblée et clos un exercice avec la 0.1.0.
- L'arrêté royal du plan comptable est lu à la source, avec un comptable.
- Une ACP pilote de vingt lots ou plus est trouvée.

### Les briques, après

| Brique | Contenu |
|---|---|
| Travaux | Chantiers, prestataires, tickets |
| [Économie circulaire](../domaine/economie-circulaire.md) | Échanges, prêt d'objets, compétences, annonces |
| Énergie | Achats groupés, relevés |
| Objets connectés | Capteurs, compteurs |

Une brique dépend du noyau, jamais l'inverse. Chaque ACP l'active ou non. La retirer
ne change rien au noyau, et un test le prouve.

### Quand on regarde l'ancien code

À partir de la deuxième release, et **issue par issue** :

1. L'issue est motivée par un besoin et cite l'issue `legacy` qui la justifie, s'il y
   en a une.
2. On regarde alors comment l'ancien code traitait ce point, surtout ses scénarios.
3. On note ce qu'on garde et ce qu'on écarte, puis on écrit une brique neuve.

Rien ne se copie sans repasser par le modèle et ses règles.

## 13. Taille

| Dimension | Estimation |
|---|---|
| Contextes | 5 |
| Entités | environ 41 |
| Points d'API | 80, comptés dans le contrat (55 estimés en version 1) |
| Stories | comptées dans le [plan des stories](stories/README.md), qui fait foi (60 estimées en version 1) |
| Catégorie | Petit par ses 5 contextes, chargé par son contenu |

Repère : au-delà de 80 points d'API pour la 0.1.0, on s'arrête et on revoit le
périmètre. **On y est** : tout ajout à la 0.1.0 demande désormais un retrait.

## 14. Contraintes

### Trois produits, trois métiers

| Produit | Ce qu'il apporte | Ce que KoproGo ne refait pas |
|---|---|---|
| **Foyer** | La méthode, le squelette de départ, les contrôles, le registre | Harnais, authentification, second facteur, protection des données par personne |
| **Sluis** | Toute l'infrastructure et la mise en ligne | Serveurs, grappe, réseau, certificats, sauvegardes, supervision, secrets |
| **Kongruenz** | La preuve : chaîne d'actes signée. Le consentement humain à une mise en ligne | Son propre journal inviolable, son propre circuit d'approbation |

**Avec Sluis.** KoproGo livre une image, ses migrations en commande séparée, un point
de santé, une configuration par variables d'environnement et des journaux sans
donnée personnelle. Fichiers, courriels et clés passent par des ports. Le dossier de
déploiement que Sluis lit est généré selon son contrat, jamais écrit à la main.

**Avec Kongruenz.** Valider un acte ajoute une entrée à la chaîne : type, identifiant,
version, auteur, date, empreinte. Ni nom, ni texte libre n'y entre. Kongruenz prouve,
KoproGo décide : le droit d'agir dans une ACP vient toujours de ses titres. La chaîne
vit dans la base de KoproGo, qui fonctionne sans service Kongruenz joignable.
`[hypothèse à valider : à confirmer par l'architecte, dans une ADR]`

### Droit et données

- Code civil, articles 3.78 à 3.100, version du 16 février 2026.
- RGPD : une personne peut demander l'effacement, un acte validé doit rester. L'acte
  porte donc un identifiant, et le nom vit dans une fiche à part. La loi impose
  pourtant des noms dans les PV : c'est une question pour le juriste.
- Données fictives seulement, jusqu'à l'accord explicite du PO.
- Le dépôt est public. Aucune faille ni donnée réelle n'y est décrite.

### Choix pris par défaut, réversibles

- **Archétype** : application complète avec état et écrans (`stateful full-stack`).
- **Niveau CyFun** : `Essential`, car des données personnelles et financières sont
  conservées.
- **Squelette** : `kit-actix`, en Rust, PostgreSQL, Astro et Svelte.
- **Langue** : français d'abord, textes séparés du code dès le départ.
- **Accessibilité** : utilisable au téléphone et au clavier.

## 15. Risques

| Risque | Probabilité | Impact | Réponse |
|---|---|---|---|
| Refaire la même erreur : coder avant d'avoir signé | Moyenne | Fort | Pas de code avant la validation du modèle, du brief et des stories |
| Une règle de droit mal lue | Moyenne | Fort | Source officielle citée, règles relues selon le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) |
| Aucune ACP pilote | Forte | Fort | Trois entretiens avant l'incrément 2. Pas d'incrément 3 sans pilote identifié |
| La loi change (assemblées hybrides, travaux énergétiques) | Moyenne | Moyen | Règles datées, veille à chaque release |
| Sluis n'a encore déployé aucune application en production | Forte | Moyen | Tout se démontre en local. L'ouverture réelle attend Sluis |
| Kongruenz n'est prouvé que sur un poste, avec des données fictives | Moyenne | Moyen | Dépendance épinglée, derrière un port, avec une version de test |
| Le squelette cloisonne par propriétaire, pas par ACP | Certaine | Moyen | Première story : le remplacer par l'accès à l'ACP, en application et en base |
| Un noyau pensé trop petit pour vingt lots et plus | Moyenne | Fort | Le modèle porte déjà ces règles. Comptes derrière un port, régime calculé |
| Le périmètre regonfle | Forte | Fort | Repère de la section 13. Une brique à la fois |
| Une seule personne connaît tout | Forte | Fort | Modèle lisible sans code, seconde relecture à trouver |

## 16. Principes d'architecture

- Domaine pur au centre, une dépendance ne pointe que vers lui.
- **Tout cas d'usage qui touche une ACP reçoit un `AccesAcp`** : l'ACP, la personne, son
  titre et l'état de ce titre. Seul le contexte « Titres et accès » le délivre.
- La base refuse aussi une lecture hors de l'ACP : deux barrières.
- Les scénarios passent par les cas d'usage, jamais à côté.
- Le contrat d'API est écrit avant le code, et l'écran utilise le client généré.
- Une règle n'est « faite » que si un parcours du produit l'appelle.
- L'argent se compte en centimes entiers. Le reste d'une division va aux plus forts
  restes, de façon toujours identique.
- Un agent propose. Un humain valide un modèle, une release, une mise en ligne.

## 17. Comment on saura que ça marche

| Mesure | Cible de la 0.1.0 |
|---|---|
| Règles du modèle dans le périmètre, prouvées par un parcours réel | 100 % |
| Règles légales reliées à leur article officiel | 100 % |
| Cas d'usage touchant une ACP sans `AccesAcp` | 0 |
| Accès d'une ACP à une autre, dans les tests de sécurité | 0 |
| Une assemblée de 8 lots, de la convocation au PV | Par un syndic bénévole, sans aide |
| Changement de syndic | Aucune donnée modifiée |
| Ajout du module des grandes ACP, en 0.2.0 | Aucun changement dans Assemblée ni dans Statuts et lots |
| Relecture d'un PV et d'un décompte par un professionnel | Aucune erreur de droit |

## 18. Budget préliminaire

Estimation à froid : aucun projet comparable n'a été mesuré. À resserrer après les
cinq premières stories.

| Poste | Estimation |
|---|---|
| Échelle | Scrum, une seule branche de travail à la fois |
| Superviseur | 38 à 75 jours, soit une demi-journée à une journée par story `[hypothèse à valider]` |
| Modèle | Environ 111 € : 113 M de jetons lus et 6 M écrits, à 0,85 et 2,55 € le million `[hypothèse à valider]` |
| Seuil d'alerte | 60 jours de supervision, inchangé, ou 200 € de modèle. Au seuil, on revoit le périmètre |

Le coût réel est celui du temps humain. L'hébergement est compté chez Sluis.

## 19. À trancher avant ou pendant le PRD

| Question | Recommandation | Pourquoi |
|---|---|---|
| Commencer par la comptabilité simplifiée ? | **Validé** : oui | C'est le premier utilisateur visé, et la loi la permet sous vingt lots |
| Et les ACP de vingt lots et plus ? | **Décidé** : en 0.2.0, avec un module comptable à elles | Le même noyau sert aux deux |
| Que peut faire le comptable du cabinet ? | **Validé** : encoder librement. Valider ou payer seulement si l'assemblée l'a accepté | L'article 3.89, § 6 interdit au syndic de déléguer ses pouvoirs sans cet accord |
| Qui relit le droit ? | **Décidé** le 2026-12-27 : selon le [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) | Les règles de vote sont les plus exposées : un professionnel du pilote les relit avant leur usage réel |
| Qui est l'ACP pilote ? | Une ACP de moins de vingt lots, à syndic bénévole | Sans elle, le besoin reste une hypothèse |
