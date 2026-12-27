# Fiche de conformité de KoproGo 0.1.0

**État** : projet du Veilleur réglementaire, le 2026-12-27. Tout choix écrit ici est **décidé par délégation du PO, à valider par un
professionnel**. Ce texte n'est pas un avis juridique. Aucun code n'existe : ce qui est « prévu » n'est pas prouvé.

**Portée** : la Belgique et l'Union. Rien pour la France dans la 0.1.0. Les règles de la copropriété sont dans le
[registre des normes](../domaine/normes.md). Les données personnelles sont chez le [DPO](protection-des-donnees.md). Cette fiche y renvoie.

Que l'ASBL existe en droit est à confirmer (DPO-1). « L'ASBL » veut dire ici : l'ASBL, une fois constituée.
Les numéros entre crochets sont au [§ 8](#8-sources-et-limites).

## En bref

| Question | Réponse proposée |
|---|---|
| Un texte oblige-t-il **le logiciel lui-même** à refuser un acte ? | **Aucun trouvé** parmi les textes lus ici. Ils obligent des personnes : l'ACP, le syndic, l'ASBL, l'hébergeur. La protection des données, elle, exige que l'accès soit limité : là, un refus est une mesure de sécurité |
| Qu'est-ce qui s'applique vraiment ? | Le droit de la copropriété, le RGPD, la licence, les mentions de l'ASBL, le registre UBO pour l'ASBL, et le code de l'IPI pour le syndic agréé |
| Qu'est-ce qui ne s'applique pas ? | L'intelligence artificielle, l'accessibilité du secteur privé, l'anti-blanchiment du syndic. Probablement pas : NIS2 et la responsabilité des produits |
| Qu'est-ce qui peut basculer ? | **Un prix.** Faire payer KoproGo ou un service autour peut faire entrer dans le règlement sur la cyberrésilience et dans la responsabilité des produits |
| Que manque-t-il au produit ? | Le numéro d'entreprise de l'ACP sur ses documents, une page « à propos » (éditeur, licence, code source), le texte d'avertissement, et une copie pour le syndic agréé sortant |

## 1. Les textes, un par un

### S'appliquent

| Texte | À qui | Depuis quand | Ce que cela demande au produit | Déjà prévu | Manque |
|---|---|---|---|---|---|
| **Copropriété**, Code civil, 3.78 à 3.100 | ACP, syndic | en vigueur | voir le [registre des normes](../domaine/normes.md) | tout le PRD | **M1.** « Tous les documents émanant de » l'ACP portent son numéro d'entreprise (3.86 § 1) [1]. FR-001 l'enregistre, mais aucun critère ne le met sur la convocation, le PV, l'appel de fonds ou l'extrait |
| **RGPD** et loi du 30 juillet 2018 | ACP, ASBL, hébergeur | en vigueur | voir le [DPO](protection-des-donnees.md) | SEC-001 à 030, FR-045 | sa liste, au § 8 de son document |
| **Mentions d'une personne morale**, Code des sociétés et des associations, 2:20 et 2:22 [2] | ASBL | dès sa constitution | site, courriels et documents de l'ASBL : nom, forme, siège, numéro d'entreprise, « RPM » et tribunal, courriel et site. Qui l'oublie peut répondre en personne | rien | **M2.** Page « à propos », lisible sans compte, et pied des courriels |
| **Prestataire en ligne**, Code de droit économique, XII.6 [3] | ASBL, à confirmer si tout est gratuit | en vigueur | nom, adresse, courriel et numéro, faciles à trouver, en permanence | rien | la même page M2 y répond |
| **Acte électronique**, même code, XII.25 [3] | ACP, syndic, ASBL | en vigueur, sauf quelques alinéas sans date | nul n'est forcé de poser un acte juridique par voie électronique (§ 1). Un prestataire de confiance ne laisse pas croire à un service « qualifié », ni un horodatage à une « date certaine » (§§ 9 et 10 ; le § 9 n'a pas encore de date) | papier à côté de l'écran, PV signé sur papier | **M3.** Par prudence, bannir ces deux mots des écrans et des documents |
| **eIDAS**, règlement 910/2014 [4] | qui signe | en vigueur | seule la signature **qualifiée** vaut la signature à la main (article 25, § 2). Une autre reste une preuve recevable (§ 1), que le juge apprécie | le PV se signe sur papier puis se dépose. La signature électronique vient après la 0.1.0 | dire que le scan est une copie : garder l'original papier |
| **Agent immobilier**, loi du 11 février 2013 [5] | syndic rémunéré à titre indépendant | en vigueur | il doit être inscrit à l'IPI (article 5, § 1). Qui gère le patrimoine dont il est copropriétaire n'y est pas tenu (§ 3) | FR-004 : l'agréation est une preuve, son absence est signalée à tous | rien |
| **Code de déontologie de l'IPI**, arrêté royal du 20 juillet 2026 [6] | syndic agréé seulement | **1er octobre 2026** | garder les pièces des décomptes et l'état du patrimoine **dix ans après sa décharge** (article 88). Inventaire détaillé des pièces transmises, entre agréés (89). Comptes distincts par ACP (81). Numéro IPI et assurance sur ses documents (10) | FR-042 liste ce qui manque au dossier. FR-004 garde les preuves | **M4.** FR-042 ferme la lecture au plus tard après 90 jours, et rien ne dit au syndic d'emporter sa copie. **M5.** L'inventaire de ce qui est remis ne s'imprime pas |
| **Banque-Carrefour (BCE)**, 3.89 § 3 ; code de droit économique, III.49 § 2, 7° [3] | ACP, syndic | en vigueur | l'ACP a un numéro, sans être tenue à l'inscription des entreprises. Le syndic s'inscrit sur sa fiche | FR-004 : déclaration, écart montré à tous | délais et sanctions : non vérifié |
| **Registre UBO**, loi du 18 septembre 2017, 73 et 74 [7] | **ASBL**. Une ACP n'est pas citée | dès sa constitution | rien au produit | sans objet | l'ASBL déclare ses bénéficiaires |
| **Clauses abusives**, code de droit économique, VI.81/1, VI.83 et VI.91/1 [3] | qui signe avec une ACP dans un but économique | 31 mars 2024 | protège l'ACP comme un consommateur si 75 % au moins des quotes-parts vont à des lots sans affectation professionnelle permise. Sinon, règles entre entreprises. Jamais d'exonération de la faute lourde (VI.83, 13°) | rien | voir le [§ 2](#2-ce-que-le-produit-libre-impose) |
| **Recherche de failles**, loi du 26 avril 2024, 22 et 23 [8] | qui cherche une faille | en vigueur | protégé s'il prévient le responsable **et** le CCB en 24 heures, donne le détail en 72 heures, ne va pas trop loin, et ne publie rien sans l'accord du CCB | [SECURITY.md](../../SECURITY.md) nomme le CCB | **M6.** SECURITY.md parle d'une publication après 90 jours « d'un commun accord » : il y manque l'accord du CCB et les deux délais |
| **Langue**, Code civil, 3.96 | ACP | en vigueur | traduction à la demande, dans une langue de la région | FR-040 : traduction déposée à côté de l'original | écran en français seul : à dire à l'ACP avant qu'elle entre |

### À trancher

| Texte | Lecture proposée | Ce qui ferait changer | En attendant |
|---|---|---|---|
| **Cyberrésilience (CRA)**, règlement 2024/2847 [9] | KoproGo : **hors du règlement**. Un logiciel libre que son fabricant ne monétise pas n'est pas une activité commerciale (considérant 18 ; la Commission le redit [10]). ASBL : **peut-être « intendant de logiciels ouverts »**, si elle soutient durablement un logiciel « destiné à des activités commerciales » (article 3). Un syndic rémunéré l'emploie : c'est plausible | un prix, une assistance payée au-delà de ses coûts, des dons au-delà des coûts avec un but de profit, ou des données exigées pour autre chose que la sécurité (considérant 15). Le produit entre alors en entier dans le règlement | faire **de plein gré** ce que l'intendant doit : une politique écrite, le signalement, la coopération (article 24). Le [plan de vulnérabilités](plan-vulnerabilites.md) en fait l'essentiel. Aucune amende ne vise un intendant (article 64, § 10) |
| **NIS2**, loi du 26 avril 2024 [8] | ACP et ASBL : **non**, elles ne sont d'aucun type listé, ou n'ont pas la taille. Hébergeur : son métier (nuage, services gérés) est à l'annexe I, mais la loi ne vise que l'entreprise moyenne ou plus (article 3, § 1) | l'hébergeur atteint cette taille, ou est désigné. Un **prestataire de services de confiance** y entre **quelle que soit sa taille** (article 3, § 3) | l'hébergeur dit par écrit où il se situe |
| **Service de confiance**, eIDAS, article 3, 16 [4] | la preuve signée par Kongruenz : **probablement non**. Elle scelle les actes du produit, sans être vendue à part | la vendre, ou l'offrir à des tiers | ne jamais la présenter comme un service de confiance. Une ligne NIS2 en dépend, ci-dessus |
| **Produits défectueux**, directive 2024/2853 [11] | **non** : elle vise le logiciel, mais écarte le logiciel libre fourni hors activité commerciale (article 2, § 2) | un prix, ou un exploitant payé qui fournit KoproGo comme son produit | vaut pour ce qui est mis sur le marché **après le 9 décembre 2026**. La loi belge n'était pas trouvée au Moniteur ce jour |
| **Règlement sur les données**, 2023/2854 [12] | produit : non. **Hébergeur : peut-être**, s'il fournit un « service de traitement de données » (article 2, 8) | un service sur mesure garde moins de devoirs (article 31) | prévoir au contrat le départ et l'export. C'est DPO-12 et P-4 |
| **Services numériques**, 2022/2065 [13] | rien n'est diffusé au public : au plus un simple hébergement de fichiers | une page publique où chacun publie | un contact pour signaler un contenu, sur la page M2 |
| **Facture électronique**, depuis le 1er janvier 2026 [14] | l'obligation vise les entreprises **assujetties à la TVA**, entre elles. Une ACP non assujettie n'y serait pas : **déduit, aucune source propre aux ACP trouvée** | une ACP assujettie, par exemple si elle vend de l'électricité ou loue un emplacement | la facture se dépose en fichier (FR-040). Question Q3 |

### Ne s'appliquent pas

| Texte | Pourquoi |
|---|---|
| **Intelligence artificielle**, règlement 2024/1689, modifié par le 2026/1744 [15] | le produit n'en contient pas ([architecture](architecture.md) : aucun flux vers une IA). À reprendre au premier ajout. Un syndic agréé ne met aucune donnée personnelle dans une IA ouverte (code de l'IPI, 44) |
| **Accessibilité**, directive 2019/882 et code de droit économique, VIII.58 à VIII.66 [3] [16] | en Belgique, depuis le 28 juin 2025, vise la banque aux consommateurs et le commerce électronique. KoproGo ne vend rien. **WCAG 2.1 AA reste le choix du projet**, pas une obligation |
| **Anti-blanchiment**, loi du 18 septembre 2017 [7] | l'article 5, § 1, 30° vise l'intermédiaire et le régisseur (loi de 2013, 2, 5° et 7°), **pas le syndic** (6°). Un agréé qui a deux métiers y reste tenu pour l'autre |
| **FAPI 2.0, SecNumCloud, HDS** | ni paiement ni accès bancaire, pas de client public français, pas de donnée de santé. Cibles écartées |

### Niveau CyberFundamentals

**Proposé : garder Essential, comme cible et non comme obligation.**

- **Pourquoi pas une obligation.** Aucun acteur connu n'entre dans NIS2 à ce jour.
- **Pourquoi Essential.** Le cadre de Foyer choisit par la menace. Ici : comptes bancaires, votes, dettes et adresses de voisins, plusieurs ACP sur un même
  service, et des preuves qui servent en justice.
- **Le risque.** Essential couvre aussi des personnes et des procédures. Une seule personne maintient KoproGo. Le niveau ne peut donc pas être annoncé aujourd'hui.
- **Le chemin.** Les mesures clés d'abord, avant toute donnée réelle. Le reste avant la release, écart par écart, avec une raison écrite.
- **Trois parts** : l'hébergeur pour la plateforme, le projet pour le produit, l'ASBL pour les personnes et les règles. Nul ne coche pour un autre.
- L'autoévaluation remplie se garde **hors du dépôt public**. On n'écrit jamais « conforme » ni « certifié ».
- La version 2025 du cadre vit à côté de celle de 2023 jusqu'au 18 avril 2027 (par résumé [17]). Partir de la version 2025.

## 2. Ce que le produit libre impose

| Sujet | Constat | À faire |
|---|---|---|
| **Licence** | [LICENSE](../../LICENSE) est l'AGPL, version 3 : vérifié. Le contrat d'API dit `AGPL-3.0-only`. Le README et CONTRIBUTING disent « AGPL-3.0 », sans dire « seulement » ou « ou ultérieure » | le PO confirme `AGPL-3.0-only`, puis le même mot partout |
| **Code source par le réseau** (article 13) | qui **modifie** le programme et l'ouvre par le réseau offre à ses utilisateurs le code de sa version, sans frais | **M2** : lien vers le code de la version exacte qui tourne. Mis dans le produit, il sert aussi à qui le modifie |
| **Mentions à l'écran** (articles 0 et 5, d) | droits d'auteur, absence de garantie, licence. L'écran qui les montre oblige les versions modifiées à les garder | même page M2 |
| **Dépendances** | `kit-actix` est MIT : sa mention doit rester. Le plan prévoit un contrôle automatique des licences et une liste des composants (SEC-026) | **M7.** Un fichier des licences tierces, livré avec l'image. Refuser ce qui ne se combine pas avec l'AGPL |
| **Contributions** | CONTRIBUTING place la contribution sous AGPL | rien à céder. À dire seulement si une autre licence était un jour voulue |

### Ce que vaut « aide, pas garantie »

L'AGPL dit déjà : aucune garantie (article 15), aucune responsabilité (16), dans la mesure où la loi le permet, et au plus près de cela sinon (17). En droit belge :

| L'avertissement peut | L'avertissement ne peut pas |
|---|---|
| dire que KoproGo ne donne pas d'avis juridique, et que la personne décide | effacer une faute intentionnelle, ni une atteinte à la vie ou au corps (Code civil, 5.89 § 1) [18] |
| limiter la responsabilité, même pour faute lourde, **si c'est écrit expressément** (5.89 § 1) [18] | vider le contrat de sa substance (même article) |
| rappeler que le syndic et l'ACP restent tenus par la loi | exonérer la faute lourde face à une ACP protégée, si l'ASBL agit dans un but économique (VI.83, 13°) [3] |
| | réduire les droits d'une personne sur ses données (RGPD, article 82, non relu ici), ni lier un tiers qui n'a rien accepté |

Un avertissement ne corrige pas non plus un calcul faux que le projet connaît : il faut le dire et le réparer.

**Texte proposé (M8)**, au premier usage et sur la page « à propos » :

> KoproGo aide à gérer une copropriété. Il ne remplace ni un juriste, ni un comptable, ni un notaire, et ne garantit pas la conformité de vos actes. Un message
> d'avertissement vous informe : la décision reste la vôtre. Le logiciel est libre et fourni sans garantie, dans les limites de la loi. Vos droits sur vos données
> restent entiers.

Ne pas demander « j'accepte » pour les droits sur les données : ce n'est pas un contrat. Un professionnel relit ce texte (Q1).

Le PO a décidé qu'en général KoproGo avertit au lieu de refuser. Pour que cela tienne, le message doit nommer la règle, sa source et le risque, et la trace doit
rester. C'est déjà demandé à SEC-029 pour les avertissements du PRD.

## 3. Ce qui doit être prêt, et quand

| Moment | Prêt | Qui |
|---|---|---|
| **Avant le code** | licence confirmée au mot près | PO |
| | M1, M2, M4, M5 et M8 inscrits au PRD, ou refusés par écrit | Product manager, PO |
| | contrôle des licences dans le squelette (M7) | Architecte |
| **Avant toute donnée réelle** | ASBL constituée, avec siège et numéro ; mentions en ligne (M2) | ASBL |
| | contrats, information et questions du [DPO](protection-des-donnees.md#9-questions-à-lasbl) | ASBL, DPO |
| | hébergeur : sa place dans NIS2, départ et export, par écrit | Sluis, ASBL |
| | texte M8 relu ; assurance de l'ASBL examinée | professionnel, ASBL |
| | mesures clés de CyberFundamentals, par part ; procédure d'alerte essayée | Architecte sécurité, Sluis, ASBL |
| **Avant la release** | CRA reposé : prix, dons, assistance, rôle de l'ASBL | Veilleur réglementaire, PO |
| | liste des composants et licences tierces livrées ; SECURITY.md à jour (M6) | Architecte, Architecte sécurité |
| | essai au lecteur d'écran et au clavier, par une personne | Chercheur UX |
| | cette fiche relue, dates comprises | Veilleur réglementaire |

## 4. Calendrier

| Date | Ce qui change | Effet pour KoproGo | Source |
|---|---|---|---|
| 11 septembre 2026, passé | CRA : les fabricants signalent failles exploitées et incidents graves (alerte 24 h, détail 72 h) | aucun tant que rien n'est commercial | [9], 14 et 71 |
| 1er octobre 2026, passé | nouveau code de l'IPI, celui de 2018 abrogé | M4 et M5 | [6] |
| 9 décembre 2026, passé | responsabilité des produits, logiciel compris. La directive devait être transposée | loi belge à guetter. Un cabinet annonce un effet rétroactif à cette date : non vérifié | [11] [19] |
| 12 janvier 2027 | plus de frais de changement de fournisseur | à demander à l'hébergeur | [12], 29 |
| 18 avril 2027 | fin de CyberFundamentals 2023 | partir de la version 2025 | [17], par résumé |
| 1er mai 2027 | reconduction tacite : rappel écrit quinze jours avant la date limite, aussi pour l'ACP protégée | aide l'ACP pour ses contrats (FR-036). Rien d'obligatoire au produit | [3], VI.90/1 et VI.91 |
| 2 décembre 2027 | IA à haut risque, annexe III | aucun, sans IA | [15] |
| **11 décembre 2027** | **CRA en entier**, devoirs de l'intendant compris (article 24) | l'ASBL doit savoir si elle est intendante | [9], 71 |
| 2028 | déclaration électronique des factures à l'administration, annoncée | aucun pour une ACP non assujettie | par résumé [14] |
| Sans date | paquet numérique européen (RGPD, NIS2, CRA) : en négociation, aucun accord final trouvé | délais de notification, peut-être | par résumé [20] |

### Rythme de veille

- **Chaque trimestre**, une demi-heure : cette table, le Moniteur belge et EUR-Lex pour les textes du § 1, l'IPI, le CCB, l'Autorité de protection des données.
- **Avant chaque release** : toute la fiche.
- **Tout de suite** : un prix, un don important, une assistance payée, une IA, une page publique, un nouveau pays, une ACP assujettie à la TVA, ou un nouvel hébergeur.
- Prochaine lecture : **avant fin mars 2027**. Chercher d'abord la loi belge sur les produits défectueux.
- Un texte qui change un avertissement change aussi sa source au [registre des normes](../domaine/normes.md).

## 5. Ce que chaque rôle reprend

| Rôle | À reprendre |
|---|---|
| Analyste | M1 et M4 au modèle. La durée de dix ans, qui lie le syndic agréé, pas l'ACP |
| Product manager | M1 : numéro d'entreprise sur chaque document de l'ACP. M2 : page « à propos ». M4 : dire au syndic agréé sortant, avant la fermeture, de prendre sa copie. M5 : inventaire imprimable de la remise. M8 : texte |
| Chercheur UX | page M2, texte M8, mots bannis (M3), essai au lecteur d'écran |
| Architecte | version exacte et lien vers son code sur la page M2 ; licences tierces (M7) ; licence du contrat accordée au reste |
| Architecte sécurité | plan de vulnérabilités, § 5 : devoirs de l'intendant au 11 décembre 2027. § 6 et SECURITY.md : loi lue à la source, M6. Raison d'Essential, ci-dessus |
| Scrum master | stories pour M1, M2, M4, M5, M7 et M8, si le PO les garde |
| Validateur | la remarque sur la fiche manquante est traitée. À rejouer |
| DPO | table des durées : ajouter les dix ans du syndic agréé. Dire que la copie emportée est tenue par le syndic, sous sa responsabilité |
| Sluis | sa place dans NIS2 et le règlement sur les données ; sa part de CyberFundamentals |
| Kongruenz | confirmer que sa preuve n'est pas un service vendu à des tiers |

### Choix à poser au PO

| N° | Choix | Recommandation |
|---|---|---|
| V-1 | Licence : version 3 seulement, ou « ou ultérieure » | `AGPL-3.0-only`, déjà dans le contrat |
| V-2 | Page « à propos » (M2) et texte M8 dans la 0.1.0 | oui, avant toute donnée réelle |
| V-3 | Numéro d'entreprise sur chaque document de l'ACP (M1) | oui, c'est la loi |
| V-4 | Rappel de copie au syndic agréé et inventaire imprimable (M4, M5) | oui. Sans allonger les 90 jours |
| V-5 | Essential comme cible, mesures clés d'abord | oui, sans l'annoncer comme atteint |
| V-6 | Se conduire déjà comme un intendant de logiciels ouverts | oui, cela coûte peu |
| V-7 | Règle écrite : aucun prix sans relire cette fiche | oui |

## 6. Questions à un professionnel

Elles ne reprennent ni celles du [modèle, § 13](../domaine/modele-de-domaine.md#13-questions-de-droit), ni DPO-1 à DPO-13.

| N° | Question | À qui |
|---|---|---|
| Q1 | Le texte M8 tient-il face à une ACP protégée comme un consommateur ? L'ASBL agit-elle « dans un but économique » si tout est gratuit ? | juriste |
| Q2 | L'ASBL est-elle intendante de logiciels ouverts ? À partir de quels dons ou services le produit devient-il commercial ? | juriste |
| Q3 | Une ACP non assujettie doit-elle recevoir des factures structurées ? Quand une petite ACP devient-elle assujettie ? | comptable |
| Q4 | Un syndic non copropriétaire et bénévole, ou payé un peu, doit-il être agréé ? | IPI ou juriste |
| Q5 | Le PV signé sur papier puis scanné : l'original doit-il être gardé, par qui et combien de temps ? | juriste |
| Q6 | Quelle assurance pour une ASBL qui offre un logiciel gratuit ? | courtier |
| Q7 | La preuve de Kongruenz est-elle un cachet, un registre ou un horodatage au sens d'eIDAS ? | juriste |

## 7. Corrigé ailleurs

[Registre des normes, § 3](../domaine/normes.md#3-normes-repérées-pas-encore-lues-à-la-source) : le code de l'IPI de 2018 est abrogé. L'anti-blanchiment ne vise pas le syndic. L'agréation est lue.

## 8. Sources et limites

Lues le 2026-12-27. « Source » : le texte officiel, par extraits. « Résumé » : une page qui le décrit.

| N° | Texte | Lecture |
|---|---|---|
| 1 | [Code civil, livre 3](https://www.ejustice.just.fgov.be/eli/loi/2020/02/04/2020020347/justel) | source |
| 2 | [Code des sociétés et des associations](https://www.ejustice.just.fgov.be/eli/loi/2019/03/23/2019A40586/justel) | source |
| 3 | [Code de droit économique](https://www.ejustice.just.fgov.be/eli/loi/2013/02/28/2013A11134/justel) | source |
| 4 | [Règlement (UE) 910/2014](https://eur-lex.europa.eu/eli/reg/2014/910), consolidé au 18 octobre 2024 | source |
| 5 | Loi du 11 février 2013, [copie de l'IPI, février 2024](https://www.ipi.be/media/1778/download?inline=1) | copie de l'autorité. Changements depuis : non vérifié |
| 6 | [Arrêté royal du 20 juillet 2026](https://www.ejustice.just.fgov.be/eli/arrete/2026/07/20/2026006656/moniteur), Moniteur du 21 septembre 2026 | source |
| 7 | [Loi du 18 septembre 2017](https://www.ejustice.just.fgov.be/eli/loi/2017/09/18/2017013368/justel) | source |
| 8 | [Loi du 26 avril 2024](https://www.ejustice.just.fgov.be/eli/loi/2024/04/26/2024202344/justel) | source |
| 9 | [Règlement (UE) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) | source |
| 10 | [Commission, CRA et logiciel libre](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source), page du 30 novembre 2026 | résumé |
| 11 | [Directive (UE) 2024/2853](https://eur-lex.europa.eu/eli/dir/2024/2853/oj) | source. [Livre 6 belge](https://www.ejustice.just.fgov.be/eli/loi/2024/02/07/2024001600/justel) : encore l'ancien texte |
| 12 | [Règlement (UE) 2023/2854](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) | source |
| 13 | [Règlement (UE) 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065/oj) | source, survol |
| 14 | [efacture.belgium.be](https://efacture.belgium.be/fr/article/les-factures-electroniques-structurees-entre-entreprises-sont-obligatoires-depuis-2026) | page de l'autorité. Le Code de la TVA lui-même : non lu. L'échéance de 2028 : résumé, par une recherche |
| 15 | [Règlement (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) et [2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) | source |
| 16 | [Directive (UE) 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj) | source |
| 17 | [Cabinet de certification, CyFun 2025](https://brandcompliance.com/en/docs/cyberfundamentals-2025/) | résumé. La page du CCB n'a pas pu être lue |
| 18 | [Code civil, livre 5](https://www.ejustice.just.fgov.be/eli/loi/2022/04/28/2022A32058/justel), 5.89 | source |
| 19 | [Conseil des ministres, juillet 2026](https://news.belgium.be/fr/node/44916) et [un cabinet](https://www.linklaters.com/insights/blogs/productliabilitylinks/2026/belgium-moves-to-transpose-new-product-liability-directive) | résumé |
| 20 | [Un cabinet, décembre 2026](https://www.whitecase.com/sites/default/files/2026-12/EU%20Digital%20Omnibus.pdf) | résumé, par une recherche |

Les textes européens ont été lus dans le dépôt de l'Office des publications de l'Union, sous le même numéro que le lien.

**Non vérifié** :

- l'existence de l'ASBL, sa taille et ses ressources ; la taille et le statut de l'hébergeur ;
- l'arrêté royal du 15 mars 2017 (BCE), ses délais et ses sanctions ;
- un arrêté belge qui exclurait les microentreprises de l'accessibilité : sans effet ici ;
- la situation d'une ACP face à la TVA et à la facture électronique ;
- le taux d'intérêt légal, absent du produit ;
- les lois sur l'emploi des langues, au-delà de l'article 3.96 ;
- le vote et la publication de la loi belge sur les produits défectueux ;
- le texte officiel de CyberFundamentals 2025 et les exigences détaillées d'Essential.
