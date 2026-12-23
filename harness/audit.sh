#!/usr/bin/env bash
# Gate `audit` : vulnérabilités connues des deux verrous, tels que commités.
# Risques acceptés côté Rust : backend/.cargo/audit.toml, datés et gardés.
source "$(dirname "${BASH_SOURCE[0]}")/commun.sh"

rust 'cargo audit'
node 'npm audit --audit-level=moderate'
