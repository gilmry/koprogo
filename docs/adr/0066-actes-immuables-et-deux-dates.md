# ADR 0066 : un acte validé est immuable, et porte deux dates

- **Status**: Accepted, signé par @gilmry le 2026-12-24. L'accord couvre le texte jusqu'à « Conséquences ».
  L'amendement du même jour est décidé par délégation, sauf la trace d'une erreur de séance (D11), décidée par le PO.
  Le PO l'a accepté le 2026-12-26 comme base de travail. Les avis attendus suivent le
  [tri en trois groupes](../domaine/modele-de-domaine.md#qui-répond-et-quand) du 2026-12-27. Le passage au code n'est pas accordé.
  Le second amendement, du 2026-12-27, est décidé par délégation, comme le troisième, du 2026-12-28
- **Date**: 2026-12-24
- **Irréversible** : oui, dès la première donnée réelle
- **Track**: Software / Legal-compliance
- **Related**: #1046, [modèle](../domaine/modele-de-domaine.md) règles A1 à A7,
  FR-011, FR-012, FR-041 et FR-044

## Contexte

Un acte validé ne se modifie jamais. On l'annule ou on le remplace. On doit aussi lire l'ACP
telle qu'elle était **connue** à une date passée, corrections postérieures signalées.

## Décision

1. **Un acte est une ligne**, avec : identifiant, `acp_id`, auteur, titre, fondement, pièce,
   date d'effet, date de validation, et l'acte qu'il annule ou remplace.
2. **Une seule transition écrit sur la ligne** : brouillon vers validé. Ensuite, un déclencheur
   refuse toute modification et toute suppression de la ligne et de ses lignes filles (lots,
   parts, votes). Le compte de l'application n'a pas le droit `TRUNCATE`.
3. **« Annulé » et « remplacé » ne s'écrivent pas sur l'ancien acte.** Ils se déduisent de
   l'existence du second. Un index unique interdit deux remplaçants.
4. **Deux dates** : l'effet (quand c'est vrai) et la validation (quand on l'a su). Lire l'ACP au
   12 mars, c'est prendre les effets au 12 mars, connus au 12 mars. Ce qui a été validé depuis
   et prend effet avant est signalé à part.
5. **Clore un titre est un acte.** La date de fin réelle vient de lui, pas d'une ligne retouchée.
6. **Les dates légales sont des jours** du calendrier, à l'heure de Bruxelles. Les instants sont
   en temps universel. L'heure passe par un port, jamais lue directement.
7. **Deux validations en même temps** : une seule réussit, l'autre reçoit 409.

## Alternatives écartées

- **Reconstruire tout l'état depuis un journal d'événements.** Très fidèle, mais chaque lecture
  demande une vue à tenir à jour. Trop pour cette taille.
- **Une colonne « supprimé » ou une table d'historique.** L'acte d'origine reste modifiable, et
  l'historique dépend d'un code qu'on peut oublier.

## Conséquences

- Une erreur de saisie se corrige avant la validation. Après, elle laisse une trace visible.
- Ne sont pas des actes : la fiche d'une personne, les sessions et l'état d'envoi des courriels. Ils
  se modifient.
- **Limite** : celui qui possède la base peut retirer le déclencheur. La
  [preuve signée](0067-preuve-signee-par-kongruenz.md) le révèle.

## Amendement du 2026-12-24

Le texte signé reste tel quel au-dessus. Ces trois précisions sont décidées **par délégation du PO**.

1. **Un brouillon s'annule** (A2), par la personne qui l'a encodé ou par le syndic. L'annulation est un second acte,
   comme au point 3. L'index unique empêche de valider ensuite le brouillon annulé.
2. **L'acte, sa preuve et son annonce sont dans la même transaction** (A8, C1). Le courriel part après. S'il échoue,
   l'acte et l'annonce restent.
3. **Une erreur de séance** se corrige par une ligne de plus, avant le PV signé, jamais en modifiant la première. Le PO
   a décidé que la trace reste (D11, G17).

## Second amendement du 2026-12-27

Décidé **par délégation du PO**. La décision signée ne change pas : un acte validé ne se modifie pas, et c'est l'un des cinq refus gardés.

1. **La trace d'un avertissement est dans l'acte**, écrite dans la même transaction, en ajout seul : le cas, ce qui a été montré, le moment, la personne.
2. **Un avertissement lu ne rend pas un acte modifiable**, et n'ouvre pas un exercice clos.
3. **Une mention se calcule.** Elle dit ce qui manque à l'acte, d'après les actes et pièces inscrits. Elle part quand ce qui manquait est ajouté, par un acte de
   plus. L'acte d'origine ne change pas.
4. **Un accusé refusé ou dépassé n'écrit rien** : ni acte, ni trace.

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Panne entre l'acte et sa trace | ni l'un ni l'autre | deux transactions |
| Pièce ajoutée à un acte « sans pièce » | la mention part, l'acte garde son empreinte | effacer la mention dans la ligne de l'acte |
| Accusé d'un fait qui a changé | 409, rien d'écrit | garder la trace du premier message |

## Troisième amendement du 2026-12-28

Décidé **par délégation du PO**, à confirmer par l'ASBL et un juriste (questions 19 et 61). Il précise le point 2 de la décision signée, qui range les votes parmi les
lignes filles d'un acte.

1. **Le résultat d'un vote est dans l'acte** : voix pour, contre, abstentions, base, voix requises, résultat. Il ne se modifie ni ne se supprime.
2. **Le bulletin de chacun et la trace de séance n'y sont pas** (G17). Ils vivent dans deux tables à part, en ajout seul jusqu'à leur fin. Une erreur de séance s'y
   corrige toujours par une ligne de plus.
3. **Ils ont une fin.** Une seule fonction de la base les efface. Elle refait le calcul du terme et refuse avant. Le reste de la décision ne change pas.
4. **Une lecture à une date passée** ne les rend plus une fois effacés (A4).

**Tests à écrire** avec l'incrément.

| Cas | Attendu | Défaut à remettre |
|---|---|---|
| Bulletin modifié, ou supprimé avant son terme, par chaque compte de la base | refusé | n'écrire la règle que dans le serveur |
| Bulletins effacés, puis assemblée lue au 12 mars | le résultat, sans aucun bulletin | garder un historique de la table |
| Bulletins effacés, puis résultat modifié | refusé | faire dépendre la règle de la présence des bulletins |
