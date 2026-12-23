#!/usr/bin/env bash
# Lint Ansible du playbook de production et des rôles partagés (#1053).
#
# Une seule commande pour la CI (`ci-infra.yml`) et `make iac-lint`, qui
# lançaient deux lints différents dont l'un avalait ses échecs.
#
# Les scénarios molecule citent les rôles par leur nom nu (`role: backup`) :
# sans ANSIBLE_ROLES_PATH, ansible-lint ne les résout pas et échoue.
set -euo pipefail
cd "$(dirname "$0")/.."

command -v ansible-lint >/dev/null 2>&1 || {
  echo "ansible-lint introuvable : pip install 'ansible-lint==24.*' 'ansible-core>=2.16,<2.19'" >&2
  exit 127
}

export ANSIBLE_ROLES_PATH="$PWD/infrastructure/_shared/ansible/roles"
exec ansible-lint -c .ansible-lint \
  infrastructure/monosite/vps/production/ansible/playbook.yml \
  infrastructure/_shared/ansible/roles
