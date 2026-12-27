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

## Second passage, avant la validation

Base : `bfa0b0fc`. Autorisé par la session principale. Les chiffres ci-dessus sont ceux du premier passage.

- Le nom du test passe du commentaire au champ `test_prevu` de l'ADR 0072. Un script a comparé les 200 mutants avant et après : aucun nom perdu, un seul changé.
- Ce nom est `assemblee_apres_le_mandat`, qui était aussi celui d'un exemple du contrat. Il devient `titre_refuse_sans_syndic_ce_jour_la`. Les pages qui
  écrivent encore l'ancien nom parlent de l'exemple du contrat, pas du test.
- Six mutants neufs, 206 en tout : `M-SEC-029-4`, `M-R-G17-3`, `M-R-M2-2`, `M-R-M2-3`, `M-R-M3-5`, `M-R-T10-4`. Ils restent à relire.
- `M-R-M2-1` suit la règle T10 précisée : aucun syndic, même provisoire, en fonction le jour de l'assemblée.
- La trace d'un avertissement a sa propre table : elle a donc son mutant, `M-SEC-029-4`. `M-SEC-027-1` ne parle plus que de l'annonce. Cela remplace le choix du
  premier passage.
- `cwe-sans-objet.toml` n'est pas créé : l'ADR 0072 attend l'outil de Foyer.
- Stories : pas touchées. Celles qui doivent citer un mutant neuf ou le test renommé sont dans le compte rendu.

## Pas fait

- Aucun mutant joué, aucune exigence couverte : il n'y a pas de code. La durée du rejeu est à mesurer.
- Le gate `mutants` n'est pas écrit. Rien n'empêche encore un mutant « à placer » d'être oublié.
- Modèle, PRD, matrice, contrat, stories et ADR : pas touchés. Les reprises sont dans le compte rendu.
- Le gate `harness/ci.sh` est lancé sur cet état ; son résultat est dans le compte rendu. Rien n'est poussé.
