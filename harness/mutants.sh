#!/usr/bin/env bash
# Gate `mutants` : casse une à une les règles d'assemblée et d'argent, et exige
# qu'un test rougisse. Catalogue : backend/tests/mutants/catalogue.toml.
#
# Hors ci.sh : une compilation du backend par mutant.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust 'cd /depot; bash harness/mutants.test.sh'
rust 'CARGO_TARGET_DIR=/cache/mutants/target CARGO_INCREMENTAL=1 \
  python3 /depot/harness/mutants.py --racine /depot --copie /cache/mutants/depot'
