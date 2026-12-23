---
feature: release-0.1.0-perimetre-elargi
phase: PRD (BMAD, étape 2 sur 5 — Product Manager)
status: SIGNÉ par @gilmry (PO) le 2026-12-22 ; amendé le 2026-12-23 (A12)
date: "2026-12-22"
authors: [Claude (drafting)]
---

# PRD — KoproGo 0.1.0, périmètre élargi

## 1. Résumé exécutif

Rendre KoproGo digne d'accueillir une première copropriété réelle : droits
exacts, parcours qui aboutissent, preuves automatiques.

## 2. Objectifs produit (mesurables)

Voir le [brief](brief.md), §17.

## 3. Périmètre — MVP / Hors scope

MVP : vagues 1 à 4, C12.2, C13.1. Ensuite : vagues 5 et 6. Les capacités déjà
signées le 2026-10-20 gardent leurs issues comme exigences ; ce PRD n'écrit que
les nouvelles.

## 4. Glossaire DDD

Celui du brief, §8.

## 5. Bounded contexts → modules

| Contexte | Exigences |
|---|---|
| Copropriété | FR-001, FR-002 |
| Comptabilité | FR-003 |
| Plateforme | FR-004 à FR-008, FR-011 |
| Transverse (harnais, exploitation, documents) | FR-009, FR-010, FR-012, FR-013 |

## 6. Exigences fonctionnelles

### FR-001 — Transférer une ACP sans perte · C1.7

- **En tant que** copropriétaire **je veux** que mon ACP change de syndic
  **afin de** garder l'historique et l'accès à mes données.
- Étant donné une ACP sous mandat du cabinet A, quand un mandat du cabinet B
  prend effet, alors B voit tout le dossier et A n'y accède plus.
- `@happy` transfert complet · `@negative` mandats qui se chevauchent refusés ·
  `@edge` jour de bascule, ACP auto-gérée, mandat de trois ans pile ·
  `@security` l'ancien syndic est refusé par l'API, le MCP et les exports.

### FR-002 — Dire le droit exact · C1.8

- **En tant que** syndic **je veux** des règles et renvois exacts **afin de**
  ne pas exposer une AG à l'annulation.
- Étant donné une règle affichée, quand on suit son renvoi, alors l'article du
  Livre 3 existe et dit la même chose.
- `@happy` table de correspondance validée · `@negative` ancien renvoi 577-x
  refusé par la garde · `@edge` seuils à la valeur exacte · `@security` une
  réponse du MCP vient du domaine, jamais d'un texte écrit à la main.

### FR-003 — Régler un appel de fonds · C2.6 et C2.5

- **En tant que** copropriétaire **je veux** voir montant, échéance, IBAN de
  l'ACP et communication **afin de** payer sans appeler le syndic.
- Étant donné une quote-part due, quand j'ouvre « Payer », alors je vois ces
  quatre informations, et la somme des quotes-parts égale l'appel.
- `@happy` virement guidé · `@negative` second envoi et appel annulé refusés ·
  `@edge` centimes restants, quote-part soldée · `@security` seule ma
  quote-part est visible.

### FR-004 — N'agir que dans son périmètre et selon son rôle · C4.1

- **En tant que** copropriétaire **je veux** que nul hors de mon ACP ne lise ou
  modifie son dossier **afin de** lui confier mes données.
- Étant donné une ressource d'une autre ACP, quand je la demande par n'importe
  quelle route, alors la réponse est la même que si elle n'existait pas.
- `@happy` geste permis par la matrice · `@negative` rôle insuffisant : 403 ·
  `@edge` compte sans organisation, plusieurs rôles · `@security` chaque route
  à identifiant est essayée avec l'objet d'autrui, corps et filtres compris.

**Matrice rôle × geste, proposée (A5).** Tout s'entend *dans le périmètre*.

| Geste | Syndic | Comptable | Conseil | Copropriétaire | Prestataire |
|---|---|---|---|---|---|
| Créer, reporter, clore une AG | oui | non | non | non | non |
| Demander une AGE (1/5 des quotités) | non | non | non | oui | non |
| Voter | non | non | non | oui, ou son mandataire | non |
| Encoder une facture | oui | oui | non | non | non |
| Approuver une facture | oui | non | non | non | non |
| Soumettre un budget | oui | oui | non | non | non |
| Adopter un budget | par l'AG, consigné par le syndic | non | non | non | non |
| Émettre un appel de fonds | oui | oui | non | non | non |
| Accepter un devis | oui | non | avis | non | non |
| Remettre un prix | non | non | non | non | oui |
| Ouvrir un ticket | oui | non | oui | oui | non |
| Lire les écritures comptables | lecture | oui | lecture | sur demande | non |

Un copropriétaire qui est aussi membre du conseil cumule les deux colonnes. Le
volet légal demande un avis qualifié.

### FR-005 — Rattacher chaque donnée à son ACP · C4.6

- **En tant que** nouveau syndic **je veux** que toute donnée suive l'ACP
  **afin de** reprendre un dossier entier.
- Étant donné une table métier, quand on lit une ligne, alors son `acp_id` est
  renseigné et exact.
- `@happy` reprise des lignes existantes · `@negative` écriture sans ACP
  refusée · `@edge` lignes orphelines listées, jamais devinées · `@security`
  aucune ligne attribuée à la mauvaise ACP.

### FR-006 — Tenir l'isolation dans la base · C4.7

- **En tant que** PO **je veux** que PostgreSQL refuse ce que le code oublierait
  **afin de** ne pas dépendre d'une seule garde.
- Étant donné une connexion portée sur l'ACP A, quand une requête oublie son
  filtre, alors aucune ligne de B ne sort.
- `@happy` requêtes portées · `@negative` sans portée, zéro ligne · `@edge`
  tâches de fond, superadmin · `@security` le rôle applicatif ne peut pas
  contourner la règle.

### FR-007 — Un MCP aux mêmes droits que l'API · C4.8

- **En tant que** copropriétaire **je veux** qu'un assistant n'en voie pas plus
  que son utilisateur **afin de** rester maître de mes données.
- Étant donné un outil MCP, quand on l'appelle, alors il rend ce que rend la
  route équivalente pour ce rôle.
- `@happy` parité de lecture · `@negative` outil désactivé absent de la liste ·
  `@edge` réponse vide · `@security` ni courriel, ni téléphone, ni adresse.

### FR-008 — Accéder à son compte et le garder sûr · C4.9

- **En tant qu'** usager invité **je veux** choisir mon mot de passe **afin
  d'** être seul à le connaître.
- Étant donné un compte créé pour moi, quand je me connecte la première fois,
  alors je dois changer le mot de passe avant toute autre action.
- `@happy` premier accès, mot de passe oublié · `@negative` lien expiré ou déjà
  utilisé · `@edge` rôle arrivant à échéance pendant la session · `@security`
  rôle révoqué : sessions coupées ; second facteur exigé (A6).

### FR-009 — Un seul jeu de gates · C7.4

- **En tant qu'** agent **je veux** une commande unique **afin de** savoir si un
  commit est bon.
- Étant donné un commit, quand je lance `bash harness/ci.sh`, alors le verdict
  est celui de la CI.
- `@happy` tout vert · `@negative` une étape BDD non définie rougit · `@edge`
  gate long déclaré « non joué » · `@security` `trace-sec` : chaque `SEC-xxx` a
  un test qui la cite.

### FR-010 — Sauvegarder et restaurer · C9.6

- **En tant que** PO **je veux** restaurer base et documents **afin de** ne
  jamais perdre le dossier d'une ACP.
- Étant donné une sauvegarde hors machine, quand on la restaure sur une base
  vide, alors l'application démarre et les comptes de lignes concordent.
- `@happy` restauration complète · `@negative` archive corrompue signalée ·
  `@edge` retour arrière après migration · `@security` archive chiffrée, clé
  hors du serveur.

### FR-011 — Exercer ses droits RGPD · C12.1

- **En tant que** personne concernée **je veux** exporter et effacer mes données
  **afin d'** exercer mes droits.
- Étant donné ma demande, quand l'export est produit, alors il contient toutes
  mes données et aucune donnée qui ne me concerne pas.
- `@happy` export et effacement complets · `@negative` refus motivé et propre à
  ma situation · `@edge` obligation de conservation · `@security` compte clos
  entièrement après effacement.

### FR-012 — Publier des textes exacts · C12.2 et C13.1

- **En tant que** prospect **je veux** des pages exactes et un contact **afin
  de** décider en confiance.
- Étant donné une affirmation publique, quand on cherche sa source, alors elle
  existe ; sinon la phrase est retirée.
- `@happy` CGU, confidentialité, contact · `@negative` chiffre sans source
  retiré · `@edge` page en néerlandais · `@security` aucun détail technique
  utile à un attaquant.

### FR-013 — Suivre un premier client · C13.2

- **En tant que** PO **je veux** une ACP pilote nommée **afin de** confronter le
  produit au réel.
- Étant donné un pilote d'accord, quand il termine un parcours, alors ses
  blocages entrent au backlog.
- `@happy` cinq parcours observés · `@negative` abandon noté avec sa raison ·
  `@edge` ACP de deux lots · `@security` pas de donnée réelle avant la
  fin de la vague 4.

### Longue portée · C14.1 à C14.4

Pas d'exigence écrite : chaque issue demande son propre brief avant d'être
découpée. L'écrire aujourd'hui serait inventer.

## 7. Exigences non fonctionnelles

- **Performance** : P99 ≤ 500 ms sur les routes critiques, mesurée.
- **Sécurité** : [plan de gestion des vulnérabilités](plan-vulnerabilites.md).
- **Accessibilité** : WCAG 2.1 AA, écrans authentifiés compris.
- **Disponibilité** : aucune promesse publiée sans SLO mesuré.

## 8. Frontend UX

Parcours à filmer, un par rôle : premier accès, vote, règlement d'un appel,
remise d'un prix, report d'AG, transfert d'ACP. Mobile d'abord. Langues : FR,
NL, EN, DE.

## 9bis. Contrat API (OpenAPI)

`docs/api/openapi.json`, généré et gardé contre l'écart. 217 opérations, un
seul exemple de réponse : chaque route touchée par une story reçoit le sien
dans la même PR.

## 9. Documentation vivante

Les six parcours ci-dessus : un scénario BDD, un test E2E, une vidéo.

## 10. Modèle de données

Nouveau : `syndic_mandates`. Modifié : `acp_id` sur les tables métier (ADR
0055, 0056, 0058). Détail dans l'[architecture](architecture.md).

## 11. Intégrations externes

Courriel. Stripe, SEPA et Linky sont hors MVP.

## 12. Contraintes et hypothèses

Celles du brief, §14. Aucun utilisateur réel n'a été observé.

## 13. Critères de succès MVP

Ceux du brief, §17.
