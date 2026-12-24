#!/usr/bin/env bash
# Gate `statique` : contrôles de texte et témoins des scripts, sans compiler.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"
cd "$RACINE"

bash harness/ci.test.sh
bash harness/commun.test.sh
bash harness/playwright.test.sh
bash harness/exporter-openapi.test.sh
bash scripts/check-no-f64-money.sh
bash scripts/check-no-f64-money.sh "$RACINE/backend/tests"
bash scripts/check-registre.test.sh
bash scripts/check-registre.sh
bash scripts/trace-sec.test.sh
bash scripts/trace-sec.sh
bash scripts/check-divulgation.test.sh
bash scripts/check-divulgation.sh
bash scripts/check-epingles.test.sh
bash scripts/check-epingles.sh
bash scripts/check-openapi-coverage.test.sh
bash scripts/check-openapi-coverage.sh
bash scripts/check-no-local-helpers.sh
bash scripts/check-docs-root-orphans.test.sh
bash scripts/check-docs-root-orphans.sh
bash scripts/recette-base-neuve.test.sh
bash harness/hooks/hooks.test.sh
bash scripts/campagne-nocturne.test.sh
bash scripts/sauts-a-reveiller.test.sh
bash scripts/alerte-ci.test.sh
bash scripts/test-guardrail-hooks.sh
bash scripts/test-hooks-garde-fous.sh
bash scripts/e2e-backend-watch.test.sh
bash scripts/e2e-guarded.test.sh
bash infrastructure/_shared/scripts/check-cert-expiry.test.sh
bash infrastructure/_shared/scripts/tests/test-backup-restore.sh
