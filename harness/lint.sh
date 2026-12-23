#!/usr/bin/env bash
# Gate `lint` : clippy sur toutes les cibles, harnais d'intégration et BDD
# compris. C'est aussi ce qui prouve qu'ils compilent.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust 'cargo clippy --locked --all-targets --all-features -- -D warnings'
