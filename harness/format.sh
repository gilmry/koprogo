#!/usr/bin/env bash
# Gate `format` : rustfmt et prettier, en vérification seule.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust 'cargo fmt --all -- --check'
node 'npx prettier --check .'
