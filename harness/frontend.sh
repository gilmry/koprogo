#!/usr/bin/env bash
# Gate `frontend` : le build de production, puis le banc mobile (393 px) sur
# ce build. Le banc simule l'API : ni compte, ni base, ni démo.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

node 'npm run build'
navigateur 'npx playwright test -c playwright.mobile.config.ts --trace off'
