---
feature: release-0.1.0-perimetre-elargi
phase: Product Brief (BMAD, étape 1 sur 5 — Analyste, Stratège, Chercheur UX, Veilleur, DPO)
status: SIGNÉ par @gilmry (PO) le 2026-12-22 ; amendé le 2026-12-23 (A11, A12, A13)
date: "2026-12-22"
authors: [Claude (drafting)]
related_adr: [0049, 0055, 0056, 0057, 0058, 0060, 0061]
parent_maury: .foyer/pilote/journeys/planification-release.md, phase A
remplace: brief de la 0.1.1 (abandonnée le 2026-12-22, périmètre absorbé ici)
---

# Product Brief — KoproGo 0.1.0, périmètre élargi

Décision du PO, 2026-12-22 : élargir la 0.1.0, relancer toute la chaîne Foyer
à jour, y intégrer toutes les issues et les constats des nouveaux personas.
Ce qui n'est pas encore vérifié est marqué `[hypothèse à valider]`.

## 1. Vision

Une copropriété belge confie sa gestion à KoproGo et garde ses données, son
historique et ses droits, même quand elle change de syndic.

## 2. Stakeholders

PO : @gilmry. Usagers : copropriétaire, syndic, comptable, conseil de
copropriété, prestataire, superadmin. Tiers à protéger : toute personne dont
les données figurent dans une ACP. Avis qualifiés requis : juriste, DPO.

## 3. Drivers

- 95 des 202 issues ouvertes n'appartenaient à aucun backlog signé.
- La revue des personas trouve des droits d'accès incomplets et des tests
  verts qui ne prouvent rien.
- La CI du dépôt ne tourne plus depuis le 2026-12-16.
- Foyer a posé en décembre des contrôles que KoproGo n'a pas (ADR 0061).

## 4. Problème

Le produit couvre beaucoup de fonctions, mais trois choses manquent pour
accueillir une vraie copropriété : l'assurance que chacun ne voit et ne fait
que ce qui le concerne, des parcours qui aboutissent (premier accès, paiement,
devis), et une preuve automatique de tout cela.

## 5. Proposition de valeur

L'ACP est propriétaire de son dossier. Le syndic en a la gestion pour la durée
de son mandat, puis la perd ; l'ACP, elle, ne perd rien.

## 5bis. Marché et besoin

- **Besoin** : hypothèse non réfutée. Le dépôt ne montre aucun pilote,
  entretien ou paiement.
- **Marché par le bas**, à 5 €/mois par ACP `[hypothèse à valider]` : environ
  113 500 ACP, soit 6,8 M€/an ; Bruxelles et Wallonie 2,7 M€/an ; 3 000 à
  6 000 €/an pour 50 à 100 ACP. Certitude faible : chiffres tirés d'extraits de
  recherche, à rouvrir à la source.
- **À corriger** : « 200 000 copropriétés », l'économie de 200 à 500 €/mois et
  les témoignages d'utilisateurs n'ont pas de source.
- **Premier client recommandé** : une petite ACP à syndic bénévole.

## 6. Personas

| Persona | Ce qui l'arrête aujourd'hui (lu dans le code, pas observé) |
|---|---|
| Copropriétaire | aucun mot de passe reçu, ni modifiable ; « Payer » n'indique ni montant, ni IBAN |
| Syndic | reporter une AG perd l'heure ; un transfert de mandat n'a pas d'historique |
| Prestataire | le prix d'un devis ne peut pas être encodé à l'écran |
| Comptable | un second envoi d'appel de fonds régénère les quotes-parts |
| Superadmin | crée les comptes et transmet lui-même les mots de passe |

## 7. Capacités requises

Les 50 capacités sont au [backlog structuré](../../BACKLOG_STRUCTURE_v0_1_0.md).
Les 17 ajoutées :

| Capacité | Énoncé | Origine |
|---|---|---|
| C1.7 | La copropriété survit au changement de syndic | #1046, lots 1 à 3 |
| C1.8 | Le produit dit le droit belge tel qu'il est | lot 7 |
| C2.6 | Un copropriétaire peut régler ce qu'on lui demande | UX |
| C4.6 | Chaque donnée métier est rattachée à son ACP | lot 4 |
| C4.7 | L'isolation entre ACP est tenue par la base | lot 5 |
| C4.8 | Le MCP applique les mêmes droits que l'API | lot 0, sécurité |
| C4.9 | Compte, rôle et session sont sûrs de bout en bout | sécurité, UX |
| C7.4 | Un même jeu de gates partout (rétrofit Foyer) | ADR 0061, tests |
| C9.6 | Une donnée réelle se sauvegarde et se restaure | exploitation |
| C12.1 | Une personne exerce ses droits sur ses données | DPO |
| C12.2 | Les documents publiés disent ce que le produit fait | DPO, juriste |
| C13.1 | Les pages publiques disent vrai et ouvrent une entrée | marché |
| C13.2 | Un premier client est nommé et suivi | marché |
| C14.1 à C14.4 | K3s ; hors ligne et natif ; IoT, IA, API ; explorations | issues 0.5 à 0.7 |

## 8. Glossaire

- **ACP** : association des copropriétaires, titulaire du dossier.
- **Mandat** : droit d'un syndic sur une ACP, daté, trois ans au plus.
- **Périmètre** : les ACP sur lesquelles une personne peut agir ou lire.
- **Droit d'agir** : le geste permis à un rôle *dans* son périmètre.
- **Constat réservé** : faille non corrigée, dont le détail reste hors dépôt.

## 9. Bounded contexts

Inchangés : copropriété, comptabilité, économie circulaire, plateforme.

## 10. Invariants

1. Un identifiant reçu ne donne jamais accès hors périmètre.
2. Être dans le périmètre n'autorise pas à agir : le rôle décide du geste.
3. Montants, quotités et quorum sont calculés par le serveur.
4. Un transfert d'ACP ne perd rien, et l'ancien syndic ne voit plus rien.
5. La somme des quotes-parts égale l'appel de fonds, au centime.
6. Aucun test n'est affaibli pour passer au vert.

## 10bis. Flux multi-acteurs

| Flux | Initiateur | Validateur | Consommateur |
|---|---|---|---|
| Assemblée | syndic | copropriétaires (vote) | tous (PV) |
| Appel de fonds | comptable | syndic | copropriétaire |
| Devis | syndic | syndic | prestataire |
| Transfert d'ACP | ACP (décision d'AG) | nouveau syndic | copropriétaires |
| Premier accès | superadmin | l'usager lui-même | l'usager |

## 11. MVP

Vagues 1 à 4 du backlog, plus C12.2 et C13.1. C'est ce qu'il faut avant
d'accueillir une donnée réelle.

## 12. Post-MVP

Vague 5, puis vague 6 (longue portée). Le PO les a mises dans la
release ; la vague 6 ne **retient pas** le tag (A1).

## 13. Dimensionnement

Quelques ACP pilotes, une instance, PostgreSQL unique. Rien n'exige K3s à
cette échelle.

## 14. Contraintes

Données personnelles et financières ; Code civil, Livre 3 ; RGPD. Migrations
de données : geste du PO (ADR 0060). Aucune donnée réelle avant la fin de la vague 4 (A12).

## 15. Risques

| Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|
| Le périmètre repousse la livraison sans fin | haute | fort | A1 ; vagues livrables séparément |
| Une donnée réelle entre avant la fin de la vague 4 | moyenne | fort | règle écrite ici, base de démo seulement |
| Migrations des lots 2 à 5 irréversibles | moyenne | fort | C9.6 d'abord : restauration prouvée |
| Le besoin n'existe pas tel qu'imaginé | moyenne | fort | C13.2 dès maintenant, en parallèle |
| CI coupée | avérée | fort | A2 |

## 16. Principes

Hexagonale, DDD, TDD et BDD en quatre classes, documentation vivante.

## 17. Métriques de succès

- Les invariants 1 à 5 ont chacun un test qui rougit si on les viole.
- `ci-complet.sh` rend 0 sur le commit du tag.
- Une restauration complète, chronométrée.
- Une personne invitée se connecte, vote et règle un appel de fonds seule.

## 18. Budget

**191,25 jours de supervision** en borne haute de première passe, hors les 16
issues de longue portée, non chiffrables avant découpage. 29 issues sont sans
doute déjà faites. Coût modèle : voir le
[Gantt](../../GANTT_PASSES_v0_1_0.md), d'après 75 passages mesurés en septembre.

## Arbitrages du PO

**Tranchés le 2026-12-22 : les onze recommandations sont retenues.** A10
reste suspendu à un avis qualifié, que le PO demande.

| # | Question | Décision |
|---|---|---|
| A1 | Les 16 issues de longue portée retiennent-elles le tag ? | Non : cadrées ici, livrées après |
| A2 | Réactiver GitHub Actions, et exempter la sécurité du gel ? | Oui aux deux |
| A3 | Premier client, et pilote exigé pour le GO ? | Petite ACP bénévole ; oui, une ACP nommée |
| A4 | Énergie, IoT, BOINC et clés API en 0.1.0 ? | Désactivés ; MCP désactivé par défaut |
| A5 | Signer la matrice rôle × geste du PRD ? | Oui, avant tout code de la vague 2 |
| A6 | Second facteur obligatoire pour superadmin et syndic ? | Oui |
| A7 | Premier accès, et qui invite ? | Mot de passe provisoire, puis lien ; le syndic invite dans ses ACP |
| A8 | Que fait « Payer » ? | Virement guidé vers l'IBAN de l'ACP ; pas de Stripe |
| A9 | Migrations au démarrage, sauvegarde avant le tag ? | Commande séparée ; restauration prouvée exigée |
| A10 | Entité signataire et base légale (ADR 0057) ? | Avis qualifié d'abord ; pas de donnée réelle d'ici là |
| A11 | Quorum à 50 % pile, centimes restants ? | **Quorum tranché le 2026-12-23**, voir ci-dessous ; plus fort reste |
| A12 | Quand accepter une donnée réelle ? | Fin de la vague 4 : les invariants 3 à 5 ne sont prouvés qu'en vagues 3 et 4 (2026-12-23) |
| A13 | Quand chercher le pilote (C13.2) ? | Dès maintenant, en parallèle des vagues (2026-12-23) |

A7 rouvre en partie la décision de #1155 (comptes créés par l'administrateur
seul).

### A11 : le quorum, d'après l'article 3.87, § 5 du Code civil

Première assemblée, constaté au **début** de la séance. Il faut les deux :

| Condition | Règle | À 50 % pile |
|---|---|---|
| Copropriétaires présents ou représentés | plus de la moitié | non atteint |
| Quotités qu'ils possèdent | au moins la moitié | atteint |

Exception : plus de trois quarts des quotités suffisent seuls. À défaut, une
deuxième assemblée, quinze jours plus tard au moins, délibère sans quorum.

Source : [Justel, livre 3](https://www.ejustice.just.fgov.be/eli/loi/2020/02/04/2020020347/justel),
version mise à jour le 2020-12-24. Une modification
ultérieure du § 5 n'est pas exclue : à revérifier quand TST-10 sera fabriquée.

TST-10 en tire trois corrections : la borne des quotités à l'ouverture, le
compte des personnes à l'ouverture, la dispense de quorum de la deuxième
assemblée à la clôture. Le test qui affirme que 50 % pile des quotités est
refusé contredit la loi : il change avec le code, et cette décision est sa raison.
