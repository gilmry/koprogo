# 2026-12-27 : Veilleur mutants, le catalogue des mutants déclarés

- **Rôle** : Veilleur mutants (Foyer), quatrième rôle de la passe sécurité
- **Autorisé par** : la session principale. Base : `7250c8e8`

## Fait

- [Catalogue](../../tests/mutants/catalogue.toml), fichier neuf : 180 mutants, tous « prévu ». 115 pour la sécurité, 23 pour les votes, 26 pour l'argent,
  16 pour les titres, les mandats et les lots.
- [Plan de gestion des vulnérabilités](../conception/plan-vulnerabilites.md) : ligne CWE du § 2, § 8 (compte par incrément, trace, faiblesses sans mutant).
- Contrôlé par un script jetable, hors du dépôt : fichier lisible, identifiants uniques, cinq mutants au plus par exigence, chaque exigence, règle et
  story citée existe, chaque CWE est dans l'index de Foyer et chaque CAPEC y est liée à une CWE du mutant.
- `veille.py verifier`, `statut` et `proposer` (kit actix) lancés depuis une copie, code 0. Rien n'est écrit dans Foyer.

## Décidé par délégation du PO

- Le nom du test attendu s'écrit dans une ligne `# test :`, car l'ADR 0072 ne prévoit pas de champ pour un mutant « prévu ».
- `story = "à placer"` quand aucune story ne porte la règle : 16 mutants.
- Un mutant par fonction commune. La trace d'un avertissement (SEC-029) est donc portée par celui de SEC-027.
- Pas de mutant pour SEC-026, ni pour une compilation qui doit échouer.

## Pas fait

- Aucun mutant joué, aucune exigence couverte : il n'y a pas de code. La durée du rejeu est à mesurer.
- Le gate `mutants` n'est pas écrit. Rien n'empêche encore un mutant « à placer » d'être oublié.
- Modèle, PRD, matrice, contrat, stories et ADR : pas touchés. Les reprises sont dans le compte rendu.
- Le gate `harness/ci.sh` est lancé sur cet état ; son résultat est dans le compte rendu. Rien n'est poussé.
