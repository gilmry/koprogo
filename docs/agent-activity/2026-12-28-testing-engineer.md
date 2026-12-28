# 2026-12-28 : Testing engineer, les 143 mutants neufs et les règles récrites

- **Rôle** : Testing engineer (Foyer), le même que le 27 décembre
- **Autorisé par** : la session principale. Base : `52f0a364`

## Fait

- [Pertinence des tests](../conception/pertinence-des-tests.md) mise à jour : verdict, table des règles et ses lignes, § 3 à § 8.
- **143 mutants neufs** relus un par un : 138 meurent, 5 sont ambigus, aucun ne survit à coup sûr. Dates et montants refaits, aucune erreur.
- **Huit règles** rejugées (T9, T10, M3, A5, G17, C14, C15, M21) : prouvées. Les dates de G17 sont justes, trois cas de story restent à préciser.
- **Remarques du 27 décembre** : B1 à B7 et I1 à I10 fermées, chacune avec sa ligne. Reste m7.
- **Treize noms de test** proposés, avec un exemple qui sépare le juste du faux. Un seul test manque vraiment : un jugement qui ne cite rien.
- **Deux listes** au § 7 : Scrum master, Veilleur mutants.

## Décidé par délégation du PO

- Le verdict reste CONCERNS, sans rien de bloquant, tant que les trois cas de G17 ne sont pas précisés.

## Pas fait

- Aucune règle, story ni note de mutant n'a changé : les rôles nommés reprennent.
- 131 stories et les 231 preuves de sécurité n'ont pas été relues. Rien n'est poussé.

## Seconde relecture, sur `e4e9ac63` : les frais d'un procès

- **Autorisé par** : la session principale.
- **59 mutants relus**, les 57 ajoutés et deux notes changées : 52 meurent, 3 sont ambigus, 3 n'ont pas la bonne story ou la bonne preuve, 1 n'a pas
  de montant. Les 406 preuves nommées existent dans leur story, vérifié par script.
- **C14 n'est plus « Prouvée » mais « À compléter »** : la quatrième réponse n'est pas jouée quand l'ACP demande. C13, C15 et C19 restent prouvées.
- **Quatre cas à écrire**, en 5.30, 6.45 et 4.26. Montants refaits par script, 92,22 € compris : aucune erreur.
- Repères de lignes remis à jour. Listes au § 7 du [document](../conception/pertinence-des-tests.md).
- **Verdict** : CONCERNS, décidé par délégation du PO. Aucune règle en cause. À corriger avant la relecture du Validateur.
- **Pas fait** : aucune story, note ni ADR changé. Rien n'est poussé.

## Réserves closes, sur `ecba1ff8`

- **Autorisé par** : la session principale.
- **Treize mutants relus**, six neufs et sept repris : tous meurent, dans la bonne story. Les 412 preuves nommées existent, vérifié par script.
- **C14 redevient « Prouvée »** : les quatre réponses sont jouées dans les deux rôles. M-R-C14-25 ne double pas M-R-C14-21.
- **Verdict** : CONCERNS, décidé par délégation du PO. Rien ne bloque la relecture du Validateur.
- **Reste** : la coupe de 5.30, proposée par le Scrum master, non faite, à décider avant de coder cette story ; comment jouer M-R-C15-28, qui
  vise un écran ; des comptes périmés dans l'ADR 0072.
- **Pas fait** : aucune story, note ni ADR changé. Rien n'est poussé.
