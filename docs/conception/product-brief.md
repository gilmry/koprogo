# Product Brief : KoproGo

- **Statut** : à valider par @gilmry. Le PRD ne commence pas avant.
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
| Juriste ou syndic en exercice | Valide le droit. **Personne n'est encore nommé** |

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
- **Rien ne s'efface en silence.** Un acte validé ne se modifie pas. On l'annule ou on
  le remplace, et les deux restent visibles.
- **Personne n'agit sans titre.** Chaque acte dit qui l'a fait et à quel titre.
- **Pas d'offre commerciale pour le moment.** Ni abonnement, ni organisation cliente.

## 5bis. Marché et besoin

- **Premier utilisateur visé** : une petite ACP, de moins de vingt lots, à syndic
  bénévole. **Aucune n'est encore trouvée.**
- **Test de vérité** : une vraie ACP tient une assemblée de bout en bout, et un
  juriste ou un syndic en exercice relit le PV. Non passé, donc tout le besoin est
  `[hypothèse à valider]`.
- **Taille du marché** : aucun chiffre sourcé. Les nombres de l'ancien projet ne sont
  pas repris.
- **Diffusion** : par la communauté, sous licence AGPL-3.0.

À mener avant la fin du PRD : trois entretiens, avec un syndic bénévole, un syndic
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

Les prénoms sont fictifs. Commissaire aux comptes et notaire agissent aussi, dans un
périmètre plus étroit.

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
6. Un mandat échu passe en mode restreint : convoquer, payer l'urgent, transmettre.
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

## 11. La première release

Elle est **entièrement neuve**. On n'ouvre pas l'ancien code pour la concevoir.

Quatre incréments, dans cet ordre. Chacun se montre seul, sur l'ACP fictive « Les
Tilleuls ».

| Incrément | Contenu | Preuve |
|---|---|---|
| **1. L'ACP existe** | Inscription, acte de base figé, lots, détenteurs, titres, mandats, accès | Une personne sans titre ne voit rien. Un titre d'une autre ACP ne sert à rien |
| **2. L'ACP décide** | Convocation, présences, procurations, quorum, votes, PV, registre | Une assemblée entière, un quorum manqué puis une seconde séance |
| **3. L'ACP compte** | Budgets, charges, appels, paiements, deux fonds, décompte | Chaque part se recalcule à la main et tombe juste au centime |
| **4. L'ACP dure** | Mandat échu, ACP sans syndic, passation, vente d'un lot | « Les Tilleuls changent de syndic sans perdre une donnée » |

### Trois limites proposées

- **Comptabilité simplifiée seulement**, donc moins de vingt lots hors caves, garages
  et parkings. Au-delà, le produit dit qu'il ne tient pas encore les comptes, et le
  reste fonctionne. Le plan comptable normalisé vient à la release suivante.
- **Pas de paiement en ligne.** Le produit prépare le virement et enregistre le
  paiement constaté.
- **Pas d'associations partielles.** Elles demandent vingt lots ou plus.

## 12. Ensuite

Les releases suivantes ajoutent d'abord ce qui manque au noyau, puis des briques.

| Ordre | Contenu |
|---|---|
| Noyau, suite | Plan comptable normalisé, associations partielles, traduction, dissolution |
| Brique travaux | Devis, chantiers, prestataires, tickets |
| Brique économie circulaire | Échanges, prêt d'objets, compétences, annonces |
| Brique énergie | Achats groupés, relevés |
| Brique objets connectés | Capteurs, compteurs |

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
| Entités | environ 22 |
| Points d'API | environ 55 |
| Stories | environ 60 |
| Catégorie | Petit |

Repère : au-delà de 80 points d'API pour la première release, on s'arrête et on
revoit le périmètre.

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
| Une règle de droit mal lue | Moyenne | Fort | Source officielle citée, juriste nommé avant toute ACP réelle |
| Aucune ACP pilote | Forte | Fort | Trois entretiens pendant le PRD. Pas d'incrément 3 sans pilote identifié |
| La loi change (assemblées hybrides, travaux énergétiques) | Moyenne | Moyen | Règles datées, veille à chaque release |
| Sluis n'a encore déployé aucune application en production | Forte | Moyen | Tout se démontre en local. L'ouverture réelle attend Sluis |
| Kongruenz n'est prouvé que sur un poste, avec des données fictives | Moyenne | Moyen | Dépendance épinglée, derrière un port, avec une version de test |
| Le squelette cloisonne par propriétaire, pas par ACP | Certaine | Moyen | Première story : le remplacer par l'accès à l'ACP, en application et en base |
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

| Mesure | Cible de la première release |
|---|---|
| Règles du modèle dans le périmètre, prouvées par un parcours réel | 100 % |
| Règles légales reliées à leur article officiel | 100 % |
| Cas d'usage touchant une ACP sans `AccesAcp` | 0 |
| Accès d'une ACP à une autre, dans les tests de sécurité | 0 |
| Une assemblée de 8 lots, de la convocation au PV | Par un syndic bénévole, sans aide |
| Changement de syndic | Aucune donnée modifiée |
| Relecture d'un PV et d'un décompte par un professionnel | Aucune erreur de droit |

## 18. Budget préliminaire

Estimation à froid : aucun projet comparable n'a été mesuré. À resserrer après les
cinq premières stories.

| Poste | Estimation |
|---|---|
| Échelle | Scrum, une seule branche de travail à la fois |
| Superviseur | 30 à 60 jours, soit une demi-journée à une journée par story `[hypothèse à valider]` |
| Modèle | Environ 90 € : 90 M de jetons lus et 4,8 M écrits, à 0,85 et 2,55 € le million `[hypothèse à valider]` |
| Seuil d'alerte | 60 jours de supervision, ou 200 € de modèle |

Le coût réel est celui du temps humain. L'hébergement est compté chez Sluis.

## 19. À trancher avant ou pendant le PRD

| Question | Recommandation | Pourquoi |
|---|---|---|
| Commencer par la comptabilité simplifiée ? | Oui | C'est le premier utilisateur visé, et la loi la permet sous vingt lots |
| Que peut faire le comptable du cabinet ? | Encoder librement. Valider ou payer seulement si l'assemblée l'a accepté | L'article 3.89, § 6 interdit au syndic de déléguer ses pouvoirs sans cet accord |
| Qui valide le droit ? | Un juriste ou un syndic en exercice, nommé avant l'incrément 2 | Les règles de vote sont les plus exposées |
| Qui est l'ACP pilote ? | Une ACP de moins de vingt lots, à syndic bénévole | Sans elle, le besoin reste une hypothèse |
