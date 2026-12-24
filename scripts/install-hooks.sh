#!/bin/bash
# Install Git hooks for KoproGo project

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "📦 Installing Git hooks..."

# Check if we're in a git repository
cd "$PROJECT_ROOT"
if ! HOOKS_DIR="$(git rev-parse --path-format=absolute --git-path hooks)"; then
    echo "❌ Error: Not in a git repository"
    exit 1
fi

# Create hooks directory if it doesn't exist
mkdir -p "$HOOKS_DIR"

# Le pre-commit vit dans harness/hooks/, avec le code : .git/hooks/ n'en porte
# qu'un renvoi. Chaque arbre de travail joue donc celui de sa branche.
echo "  → Installing pre-commit hook..."
cat > "$HOOKS_DIR/pre-commit" << 'EOF'
#!/usr/bin/env bash
hook="$(git rev-parse --show-toplevel)/harness/hooks/pre-commit"
if [ ! -f "$hook" ]; then
    echo "❌ $hook absent : cette branche est antérieure, fusionnez-y feature/dev." >&2
    exit 1
fi
exec bash "$hook" "$@"
EOF

chmod +x "$HOOKS_DIR/pre-commit"

# Install pre-push hook
echo "  → Installing pre-push hook..."
cat > "$HOOKS_DIR/pre-push" << 'EOF'
#!/bin/bash
# Git pre-push hook for KoproGo
# Runs comprehensive CI checks before pushing to remote.
#
# Skips `make ci` when the push contains no genuinely new code:
#   - snapshot branch creation (e.g., `infra-dev` pointing at `main`)
#   - branch deletion
#   - no-op push
#   - propagating commits already pushed elsewhere (e.g., merging
#     feature/dev into env branches after PR merge — the commits are
#     already reachable from origin/feature/dev, no need to re-test)
# This avoids the heavy CI suite running unchanged code multiple times
# during admin / propagation operations.

set -e

# Detect "no new commits" pushes via the git push hook stdin protocol
# (each line: <local_ref> <local_sha> <remote_ref> <remote_sha>).
ZERO_SHA="0000000000000000000000000000000000000000"
SKIP_CI=true
while read -r local_ref local_sha remote_ref remote_sha; do
    if [ "$local_sha" = "$ZERO_SHA" ]; then
        # Branch deletion — no CI to run
        continue
    fi
    if [ "$remote_sha" = "$ZERO_SHA" ]; then
        # New ref creation — skip CI iff local_sha is already reachable from
        # any origin/* ref (e.g., creating infra-dev that points to main).
        if ! git branch -r --contains "$local_sha" 2>/dev/null | grep -q "origin/"; then
            SKIP_CI=false
            break
        fi
    else
        # Update of an existing ref — skip CI iff:
        #   (a) no commits between sha pair, OR
        #   (b) all commits being pushed are already reachable from another
        #       origin/* ref (= we're propagating commits already CI-validated
        #       elsewhere, e.g., merging feature/dev into env branches after
        #       PR merge).
        new_commits=$(git rev-list "${remote_sha}..${local_sha}" 2>/dev/null || echo "unknown")
        if [ "$new_commits" = "unknown" ]; then
            SKIP_CI=false
            break
        fi
        if [ -z "$new_commits" ]; then
            # No new commits — fast path (a)
            continue
        fi
        # (b) Check each commit is on some origin/* ref
        all_already_pushed=true
        for sha in $new_commits; do
            if ! git branch -r --contains "$sha" 2>/dev/null | grep -q "origin/"; then
                all_already_pushed=false
                break
            fi
        done
        if [ "$all_already_pushed" = "false" ]; then
            SKIP_CI=false
            break
        fi
    fi
done

if [ "$SKIP_CI" = "true" ]; then
    echo "🟢 No new commits vs origin — skipping make ci (snapshot branch, deletion, or no-op)."
    echo "✅ Pre-push OK (fast path)."
    exit 0
fi

echo "🚀 Running pre-push checks..."

# Change to project root
cd "$(git rev-parse --show-toplevel)"

# Load nvm and use the version declared in .nvmrc (Node >=22 required by Astro)
export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
# shellcheck source=/dev/null
[ -s "$NVM_DIR/nvm.sh" ] && source "$NVM_DIR/nvm.sh"
[ -f ".nvmrc" ] && nvm use --silent 2>/dev/null || true

# Run full CI checks (lint + check-frontend + test + audit)
make ci || {
    echo "❌ CI checks failed. Please fix issues before pushing."
    exit 1
}

# ── La synchro OpenAPI, et seulement quand elle peut avoir bougé ──────────
#
# `Contract Types Check` compare `docs/api/openapi.json` à ce que la source
# Rust produit. Un commentaire de handler suffit à le faire rougir : c'est
# arrivé sur la promotion du 2026-09-21, découvert à distance faute d'être
# vérifié ici.
#
# Il n'est PAS dans `make ci` parce qu'il exige de recompiler
# `export_openapi`. Mais cette recompilation n'a de sens que si `backend/src`
# a changé — et dans ce cas elle est de toute façon due.
#
# On compare donc à ce que le distant connaît déjà. Pas de changement
# backend, pas d'export : le chemin courant reste instantané.
BASE_REF=""
for candidat in "origin/$(git rev-parse --abbrev-ref HEAD 2>/dev/null)" origin/feature/dev origin/main; do
    if git rev-parse --verify --quiet "$candidat" >/dev/null 2>&1; then
        BASE_REF="$candidat"
        break
    fi
done

if [ -n "$BASE_REF" ] && ! git diff --quiet "$BASE_REF" -- backend/src 2>/dev/null; then
    echo "🔁 backend/src a changé vs $BASE_REF — vérification de la synchro OpenAPI..."
    make openapi-check-conteneur || {
        echo "❌ docs/api/openapi.json (ou api.d.ts) a dérivé."
        echo "   Le fichier vient d'être régénéré ; relancez aussi :"
        echo "     cd frontend && npm run types:generate"
        echo "   puis committez les deux avant de pousser."
        exit 1
    }
else
    echo "🟢 backend/src inchangé vs ${BASE_REF:-origin} — synchro OpenAPI non requise."
fi

echo "✅ All pre-push checks passed!"
echo "🎉 Safe to push to remote!"
EOF

chmod +x "$HOOKS_DIR/pre-push"

echo "✅ Git hooks installed successfully!"
echo ""
echo "Hooks installed:"
echo "  • pre-commit: Format (fichiers indexés)"
echo "  • pre-push: Full CI (Lint + TypeScript Check + Tests + Audit)"
