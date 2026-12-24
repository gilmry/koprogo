# ADR 0062 : l'ACP est souveraine, on y accède par qualité ou par mandat

- **Status**: Proposed (direction donnée par @gilmry le 2026-12-24 ; texte à relire et à signer). Le détail et les décisions du même jour sont dans le [modèle de domaine](../domaine/modele-de-domaine.md), qui prime en cas d'écart
- **Date**: 2026-12-24
- **Track**: Software / Legal-compliance / Security
- **Authors**: @gilmry (décision) + Claude (rédaction)
- **Related**: #1046, #1057, #1058, #1059, #1060, #694, [ADR 0045](https://github.com/gilmry/koprogo/blob/legacy/docs/adr/0045-comptabilite-appartient-a-lacp.md),
  [ADR 0053](https://github.com/gilmry/koprogo/blob/legacy/docs/adr/0053-acces-acp-refus-par-defaut.md), [ADR 0055](https://github.com/gilmry/koprogo/blob/legacy/docs/adr/0055-acps-organization-id-cache-du-mandat.md),
  [ADR 0057](https://github.com/gilmry/koprogo/blob/legacy/docs/adr/0057-coproprietaire-personne-globale.md)
- **Remplace, une fois signée**: ADR-007 « Multi-tenancy par organisation_id » de `Maury/architecture.md`, sur la branche `legacy`

## Contexte

KoproGo n'est pas un SaaS vendu à des organisations. C'est le jumeau numérique
de plusieurs ACP, gérées par plusieurs syndics qui en sont les mandataires.
Tout tient dans l'ACP.

L'ancien dépôt enseignait l'inverse. Mesuré le 2026-12-24 sur `751b9fe8` :

| Mesure | Organisation | ACP |
|---|---|---|
| Prédicats SQL `WHERE`/`AND` d'égalité | 137 | 16 |
| Fichiers de handlers qui citent l'identifiant | 55 | 16 |
| Signatures publiques de cas d'usage qui le nomment (sur 696) | 156 | 13 |

La garde actuelle, `verify_acp_org_access`, reçoit bien une ACP, mais compare
son `organization_id` à celui de l'utilisateur. Elle ne lit aucun mandat (#1072).

L'historique explique cet écart. `Building` et `Organization` entrent dans le
domaine le 2025-10-22, `Acp` le 2026-05-25, `SyndicMandate` le 2026-09-02, sans
table. L'ACP a donc été ajoutée à un modèle déjà bâti sans elle.

`CLAUDE.md`, `AGENTS.md` et `.claude/rules/CRITICAL.md` ne citent ni l'ACP ni le
mandat. L'ADR-007 et le modèle de table de `.claude/guides/feature-workflow.md`
demandent `organization_id` sur chaque table. Un agent qui suit ces textes
produit donc le mauvais modèle, et ses tests le figent.

## Décision

### 1. Toute donnée de copropriété appartient à une ACP

`acp_id` porte la propriété, directement ou par un chemin stable
(lot → immeuble → ACP). L'auteur d'un acte est conservé pour la trace, jamais
pour décider d'un accès.

### 2. On accède à une ACP à deux titres seulement

- **Par qualité** : la personne est titulaire d'un droit réel sur un lot de
  l'ACP, ou y exerce une fonction (conseil, commissaire aux comptes).
- **Par mandat** : la personne agit pour un mandataire dont le mandat sur cette
  ACP est en cours. Le comptable du cabinet et le comptable externe suivent la
  même règle, chacun avec son mandat.

Sans l'un des deux, l'accès est refusé, quel que soit le rôle.

Dans un cabinet, le mandat autorise le cabinet, et l'accès explicite de
l'ADR 0053 désigne le collaborateur. Il faut les deux.

### 3. Le contrôle est dans la signature du cas d'usage

Un cas d'usage qui touche une ACP reçoit un `AccesAcp` au lieu d'un identifiant
nu. Ce type n'a pas de constructeur public : seul le service d'accès le délivre,
après avoir lu la qualité ou le mandat à la date de l'appel.

```rust
pub struct AccesAcp { /* champs privés */ }

pub enum Titre {
    Qualite(QualiteDansLAcp),   // copropriétaire, conseil, commissaire
    Mandat { mandat_id: Uuid, nature: NatureDuMandat },
}

impl BudgetUseCases {
    pub async fn creer(&self, acces: &AccesAcp, demande: CreerBudget)
        -> Result<Budget, AppError>
    {
        acces.exige(Capacite::PreparerBudget)?;
        // acp_id vient de `acces`, jamais du corps de la requête
    }
}
```

- Oublier le contrôle devient une erreur de compilation, plus une relecture ratée.
- `Capacite` dit ce que chaque titre permet. La table titre × capacité est
  écrite une fois, dans le domaine.
- Une ressource désignée par son identifiant est chargée avec l'ACP de l'accès
  (`WHERE id = $1 AND acp_id = $2`). Celle d'une autre ACP est introuvable.
- L'accès est recalculé à chaque requête, jamais inscrit dans le jeton.

Restent hors de `AccesAcp`, dans une liste fermée et tenue par une garde :
connexion et compte personnel, droits RGPD de la personne, administration de la
plateforme, liens signés à durée bornée (notaire, prestataire).

### 4. L'administrateur de plateforme inscrit, il ne gouverne pas

Il crée les ACP, rattache les copropriétaires à leurs lots, inscrit les mandats,
et fige l'acte de base une fois encodé. Chaque inscription cite sa pièce
(acte, procès-verbal, décision de justice).

Figer l'acte de base interdit de le modifier en silence. Une modification reste
possible, par une nouvelle version qui cite l'acte modificatif.

### 5. « Organisation » disparaît du vocabulaire

| Aujourd'hui | Demain |
|---|---|
| `Organization` | `Mandataire` (cabinet ou personne) |
| `SyndicMandate`, `Mandate` | `Mandat`, avec une nature : syndic, comptable, avocat, notaire… |
| `organization_id` sur une donnée d'ACP | retiré, ou `auteur_mandataire_id` pour la trace |
| `subscription_plan`, `max_buildings`, `max_users` | retirés : aucune offre payante |

## Mise en œuvre

Le 2026-12-24, @gilmry a décidé de repartir d'un nouveau code plutôt que de
corriger l'ancien. Les points laissés ouverts par la première rédaction (nom,
lecture par l'administrateur, comptable, mandat échu) sont tranchés ou proposés
dans le modèle de domaine. Les lots #1057 à #1060 seront triés avec les autres
issues.

## Conséquences

- Les tests qui prouvent un refus « d'une autre organisation » sont réécrits en
  « d'une autre ACP » ou « sans mandat ». Aucun n'est supprimé sans remplaçant.
- Les routes, le contrat OpenAPI et l'interface changent. C'est moins coûteux
  avant la première version qu'après.
- Une ACP sans syndic, ou autogérée, reste lisible par ses copropriétaires.

## Alternatives écartées

- **Renommer seulement.** Le défaut est dans le contrôle, pas dans le mot.
- **Garder la garde dans les handlers.** Elle s'oublie : c'est ce que décrivent
  #864 et #1129.
- **Tout confier à l'isolation en base.** Elle ne sait pas distinguer ce qu'un
  comptable peut faire de ce qu'un copropriétaire peut faire.
