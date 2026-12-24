# ADR 0062 : l'ACP est souveraine, on y accède par qualité ou par mandat

- **Status**: Proposed (direction donnée par @gilmry le 2026-12-24 ; texte à relire et à signer)
- **Date**: 2026-12-24
- **Track**: Software / Legal-compliance / Security
- **Authors**: @gilmry (décision) + Claude (rédaction)
- **Related**: #1046, #1057, #1058, #1059, #1060, #694, [ADR 0045](0045-comptabilite-appartient-a-lacp.md),
  [ADR 0053](0053-acces-acp-refus-par-defaut.md), [ADR 0055](0055-acps-organization-id-cache-du-mandat.md),
  [ADR 0057](0057-coproprietaire-personne-globale.md)
- **Remplace, une fois signée**: ADR-007 « Multi-tenancy par organisation_id » de `Maury/architecture.md`

## Contexte

KoproGo n'est pas un SaaS vendu à des organisations. C'est le jumeau numérique
de plusieurs ACP, gérées par plusieurs syndics qui en sont les mandataires.
Tout tient dans l'ACP.

Le dépôt enseigne l'inverse. Mesuré le 2026-12-24 sur `751b9fe8` :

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

## À trancher à la signature

1. **Le nom.** Recommandé : `Mandataire`, avec `Syndic` comme nature du mandat.
   `Syndic` seul entre en collision avec le rôle du même nom, et un comptable
   externe n'est pas un syndic.
2. **La lecture par l'administrateur.** Aujourd'hui il passe toutes les gardes.
   Recommandé : aucune lecture des comptes ou des votes par défaut, et un accès
   de dépannage motivé, borné et visible de l'ACP.
3. **Le syndic sortant.** Recommandé : lecture coupée à la fin du mandat, sauf le
   temps de la passation. La conservation de ses propres archives demande un avis
   juridique (déjà hors champ de l'ADR 0045).

## Ordre des travaux

1. Signer cette ADR ; valider l'ADR 0045 ; corriger les textes lus par les agents.
2. Garde statique : le nombre de prédicats par `organization_id` et de cas
   d'usage sans `AccesAcp` ne peut que baisser.
3. Lot 2 (#1057) : table des mandats, reprise de l'existant, passation.
4. Lot 3 (#1058) : `AccesAcp`, contexte par contexte. Assemblées et comptabilité
   d'abord. Chaque contexte porte ses tests : autre ACP, mandat échu, mandat
   futur, copropriétaire ayant vendu, collaborateur non désigné.
5. Lot 4 (#1059) : `acp_id` partout, puis retrait de `organization_id`.
6. Renommage en `Mandataire`, **en dernier** et sans autre changement. Renommer
   d'abord donnerait un nom juste à un contrôle encore faux.
7. Lot 5 (#1060) : isolation par ACP en base, seconde barrière.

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
