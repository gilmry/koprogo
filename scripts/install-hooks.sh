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

# Les hooks vivent dans harness/hooks/, avec le code : .git/hooks/ n'en porte
# qu'un renvoi. Chaque arbre de travail joue donc ceux de sa branche.
for nom in pre-commit pre-push; do
    echo "  → Installing $nom hook..."
    cat > "$HOOKS_DIR/$nom" << EOF
#!/usr/bin/env bash
hook="\$(git rev-parse --show-toplevel)/harness/hooks/$nom"
if [ ! -f "\$hook" ]; then
    echo "❌ \$hook absent : cette branche est antérieure, fusionnez-y feature/dev." >&2
    exit 1
fi
exec bash "\$hook" "\$@"
EOF
    chmod +x "$HOOKS_DIR/$nom"
done

echo "✅ Git hooks installed successfully!"
echo ""
echo "Hooks installed:"
echo "  • pre-commit: Format (fichiers indexés)"
echo "  • pre-push: harness/ci.sh sur le commit poussé"
