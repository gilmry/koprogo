#!/usr/bin/env bash
# Gate `unit` : tests unitaires du backend et du frontend, sans base.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust 'cargo test --locked --lib --all-features'
node 'npx vitest run --reporter=dot'
