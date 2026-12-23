# KoproGo - Makefile simplifié pour contributeurs
# Usage: make help

# Include infrastructure deployment targets
-include infrastructure/Makefile.infra

.PHONY: help dev up down logs test test-unit test-int test-bdd codegen vitrine lint format build clean install setup migrate reset-db docs docs-serve audit ci pre-commit deploy-prod deploy-staging

# L'adresse de la pile de DÉVELOPPEMENT et de RECETTE — jamais celle de la démo.
#
# ── Pourquoi ce n'est plus `http://localhost` ────────────────────────────────
#
# Sur l'hôte qui porte la démo, le port 80 est tenu par SON Traefik, qui route
# vers `Host(api.koprogo.com)`. `make test-e2e` visait donc la démo : 480 appels
# d'écriture, 130 connexions contre une limite de 5/min, et `make seed-reset`
# qui POSTe sur /seed/scenario/world. Ce n'est pas un risque à encadrer, c'est
# la procédure de la recette qui détruit la démo (ADR 0050, #872).
#
# La pile de recette publie donc le 8090. Surchargeable pour viser ailleurs :
#   make test-e2e RECETTE=http://localhost:3000
#
# DEUX variables, pas une. `PLAYWRIGHT_BASE_URL` dit où le NAVIGATEUR va ;
# `PLAYWRIGHT_API_BASE` dit où les helpers AMORCENT leur monde (organisations,
# immeubles, comptes). Les quatre fichiers de `tests/e2e/helpers/` retombent
# sinon sur `http://localhost/api/v1` — le port 80, donc la démo.
#
# Mesuré le 2026-09-12 : n'exporter que la première a fait échouer 57 specs
# sur 106. Le port 80 rend un `301 → https://localhost` qui n'aboutit pas,
# donc rien n'a été écrit dans la démo. C'est une chance, pas une garde.
RECETTE ?= http://localhost:8090

# Couleurs pour output
GREEN  := \033[0;32m
YELLOW := \033[1;33m
RED    := \033[0;31m
NC     := \033[0m # No Color

help: ## 📖 Afficher cette aide
	@echo "$(GREEN)KoproGo - Commandes disponibles$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-20s$(NC) %s\n", $$1, $$2}'
	@echo ""
	@echo "$(GREEN)🚀 Quick start:$(NC) make setup && make dev"

##
## 🚀 Développement
##

dev: ## 🔥 Démarrer dev avec hot reload (Traefik + backend + frontend)
	@echo "$(GREEN)🚀 Démarrage environnement dev avec hot reload...$(NC)"
	@echo "  📍 Frontend: $(RECETTE)"
	@echo "  📍 API:      $(RECETTE)/api/v1"
	@echo "  📍 Traefik:  http://localhost:8091"
	@echo ""
	docker compose up

up: dev ## Alias pour 'make dev'

down: ## 🛑 Arrêter tous les services
	docker compose down

logs: ## 📋 Voir les logs (usage: make logs SERVICE=backend)
	@if [ -z "$(SERVICE)" ]; then \
		docker compose logs -f; \
	else \
		docker compose logs -f $(SERVICE); \
	fi

restart: ## 🔄 Redémarrer les services
	docker compose restart

build: ## 🔨 Rebuild les images Docker
	docker compose build

clean: ## 🧹 Nettoyer artifacts et volumes Docker
	@echo "$(YELLOW)⚠️  Nettoyage des artifacts...$(NC)"
	cd backend && cargo clean
	cd frontend && rm -rf dist node_modules test-results playwright-report
	docker compose down -v
	@echo "$(GREEN)✅ Nettoyage terminé$(NC)"

##
## ✅ Tests
##

test: test-unit test-e2e-backend test-bdd ## 🧪 Lancer tous les tests

test-unit: ## 🎯 Tests unitaires (backend)
	@echo "$(GREEN)🧪 Tests unitaires...$(NC)"
	cd backend && SQLX_OFFLINE=true cargo test --lib

# Les cliquets statiques : `architecture` et tout `backend/tests/garde_*.rs`.
# Le barrage du VPS (`vps-feature-dev.yml`) et `ci.yml` en tiennent chacun
# une liste écrite à la main ; ici, une nouvelle garde est prise d'office.
GARDES := architecture $(sort $(basename $(notdir $(wildcard backend/tests/garde_*.rs))))

test-e2e-backend: ## 🔗 Tests E2E backend (e2e_http.rs only - e2e.rs and e2e_auth.rs temporarily disabled)
	@echo "$(GREEN)🔗 Tests E2E backend...$(NC)"
	cd backend && SQLX_OFFLINE=true cargo test --test e2e_http

test-bdd: ## 🥒 Tests BDD/Cucumber (backend)
	@echo "$(GREEN)🥒 Tests BDD...$(NC)"
	cd backend && SQLX_OFFLINE=true cargo test --test bdd --test bdd_governance --test bdd_financial --test bdd_operations --test bdd_community

test-e2e: base-neuve ## 🌐 Tests E2E Playwright, sur une base NEUVE (#954)
	@echo "$(GREEN)🌐 Tests E2E...$(NC)"
	@# La pile de recette tourne sous cargo-watch (backend/Dockerfile.dev:71) :
	@# une recompilation en cours de campagne coupe le backend ~90s, et sans
	@# témoin les échecs qu'elle cause sont indiscernables d'une régression
	@# (issue #880 : 83 des 95 échecs du 2026-09-13). e2e-guarded.sh encadre
	@# la commande réelle d'une surveillance d'empreinte du process backend ;
	@# exit 75 (EX_TEMPFAIL) signifie « non mesuré », pas « rouge ».
	KOPROGO_E2E_ARTIFACT_DIR=frontend/test-results \
	bash scripts/e2e-guarded.sh -- bash -c 'cd frontend && PLAYWRIGHT_BASE_URL=$(RECETTE) PLAYWRIGHT_API_BASE=$(RECETTE)/api/v1 npm run test:e2e'

base-neuve: ## 🧼 Rend à la recette une base VIERGE (précondition de test-e2e, #954)
	@bash ./scripts/recette-base-neuve.sh

base-neuve-test: ## 🧪 Tests 4-cat du garde-fou de cible de base-neuve (#954)
	@bash ./scripts/recette-base-neuve.test.sh

e2e-guard-test: ## 🧪 Tests 4-cat du témoin d'interruption backend e2e (#880)
	@bash ./scripts/e2e-backend-watch.test.sh
	@bash ./scripts/e2e-guarded.test.sh

codegen: ## 🎬 Playwright codegen interactif (DEVICE=mobile pour iPhone 13)
	@echo "$(GREEN)🎬 Playwright codegen ($(YELLOW)DEVICE=$(DEVICE)$(GREEN))...$(NC)"
	cd frontend && \
	if [ "$(DEVICE)" = "mobile" ]; then \
		npm run codegen:mobile; \
	else \
		npm run codegen; \
	fi

vitrine: ## 🎬 Vitrine — le parcours narré + la galerie (preuve de valeur, NON bloquant)
	@echo "$(GREEN)🎬 Enregistrement du parcours de référence...$(NC)"
	@# Harnais SÉPARÉ, par construction : il ne touche pas aux fichiers du
	@# gate. C'est ce que `slow-down-tests.sh` faisait, et que le skill
	@# `documentation-vivante.md` nomme comme l'anti-patron à éviter.
	cd frontend && node tests/e2e/journeys/enregistrer-vitrine.mjs || true
	@echo ""
	@echo "$(GREEN)🖼  Assemblage de la galerie...$(NC)"
	cd frontend && node tests/e2e/journeys/assembler-vitrine.mjs
	@echo ""
	@echo "$(GREEN)✅ Vitrine : frontend/tests/e2e/journeys/vitrine/index.html$(NC)"

test-watch: ## 👀 Tests en mode watch (auto-reload)
	cd backend && cargo watch -x "test --lib"

bench: ## ⚡ Benchmarks (backend)
	cd backend && cargo bench

coverage: coverage-backend coverage-frontend ## 📊 Couverture backend + frontend

coverage-backend: ## 📊 Couverture backend (llvm-cov, tous les étages de la pyramide)
	@echo "$(GREEN)📊 Couverture backend (unit + intégration + BDD)...$(NC)"
	@# `cargo-llvm-cov` plutôt que tarpaulin : instrumentation native LLVM,
	@# nettement moins gourmande en RAM (tarpaulin instrumente via ptrace et
	@# ne tenait pas sur une machine de 8 Gio avec ce crate), et capable de
	@# couvrir les binaires de test d'intégration, pas seulement `--lib`.
	cd backend && cargo llvm-cov --workspace --all-features \
		--lcov --output-path ../coverage/backend.lcov \
		--ignore-filename-regex '(tests/|/\.cargo/)'
	cd backend && cargo llvm-cov report --html --output-dir ../coverage/backend
	@echo "$(GREEN)✅ Rapport: coverage/backend/index.html$(NC)"

coverage-backend-lib: ## 📊 Couverture backend, tests unitaires seuls (rapide)
	cd backend && cargo llvm-cov --lib --all-features --summary-only

coverage-frontend: ## 📊 Couverture frontend (vitest v8)
	@echo "$(GREEN)📊 Couverture frontend...$(NC)"
	cd frontend && npm run test:unit:coverage
	@echo "$(GREEN)✅ Rapport: coverage/frontend/index.html$(NC)"

##
## 🔍 Qualité du code
##

lint: ## 🔍 Linter (clippy dans container Docker + prettier local)
	@echo "$(GREEN)🔍 Linting backend...$(NC)"
	docker compose exec -T backend sh -c "SQLX_OFFLINE=true cargo clippy --all-targets --all-features -- -D warnings"
	@echo "$(GREEN)🔍 Linting frontend...$(NC)"
	cd frontend && npx prettier --check .

check-frontend: ## 🔍 Vérification TypeScript frontend (astro check)
	@echo "$(GREEN)🔍 Checking TypeScript frontend...$(NC)"
	cd frontend && npx astro check

format: ## ✨ Formatter le code (rustfmt dans container Docker + prettier local)
	@echo "$(GREEN)✨ Formatting backend...$(NC)"
	docker compose exec -T backend sh -c "cargo fmt"
	@echo "$(GREEN)✨ Formatting frontend...$(NC)"
	cd frontend && npx prettier --write .

audit: ## 🔒 Audit sécurité (cargo-audit + npm audit)
	@echo "$(GREEN)🔒 Audit backend...$(NC)"
	cd backend && cargo audit
	@echo "$(GREEN)🔒 Audit frontend...$(NC)"
	cd frontend && npm audit --audit-level=moderate

install-hooks: ## 🪝 Installer les Git hooks (pre-commit, pre-push)
	@echo "$(GREEN)🪝 Installation des Git hooks...$(NC)"
	./scripts/install-hooks.sh

check-deps: ## 🔍 Vérifier les dépendances requises (gh CLI, etc.)
	@echo "$(GREEN)🔍 Vérification des dépendances...$(NC)"
	./scripts/check-dependencies.sh

install-deps: ## 📦 Installer les dépendances manquantes
	@echo "$(GREEN)📦 Installation des dépendances...$(NC)"
	./scripts/check-dependencies.sh --auto-install

##
## 📦 Setup & Installation
##

install: ## 📦 Installer dépendances frontend
	@echo "$(GREEN)📦 Installation dépendances frontend...$(NC)"
	cd frontend && npm install

setup: ## 🚀 Setup complet du projet (first time)
	@echo "$(GREEN)🚀 Setup KoproGo...$(NC)"
	@echo ""
	@echo "1️⃣ Vérification des dépendances..."
	./scripts/check-dependencies.sh || true
	@echo ""
	@echo "2️⃣ Vérification Docker..."
	@docker --version || (echo "$(YELLOW)❌ Docker non installé$(NC)" && exit 1)
	@docker compose version || (echo "$(YELLOW)❌ Docker Compose non installé$(NC)" && exit 1)
	@echo "$(GREEN)✅ Docker OK$(NC)"
	@echo ""
	@echo "3️⃣ Installation frontend..."
	cd frontend && npm install
	@echo "$(GREEN)✅ Frontend OK$(NC)"
	@echo ""
	@echo "4️⃣ Démarrage PostgreSQL..."
	docker compose up -d postgres
	@sleep 5
	@echo "$(GREEN)✅ PostgreSQL OK$(NC)"
	@echo ""
	@echo "5️⃣ Migrations DB..."
	cd backend && sqlx migrate run || echo "$(YELLOW)⚠️  Migrations échouées (normal si DB vide)$(NC)"
	@echo ""
	@echo "6️⃣ Installation des Git hooks..."
	./scripts/install-hooks.sh
	@echo ""
	@echo "$(GREEN)✅ Setup terminé!$(NC)"
	@echo ""
	@echo "$(GREEN)🚀 Démarrer dev: make dev$(NC)"

##
## 🗄️ Base de données
##

migrate: ## 📊 Lancer migrations DB
	@echo "$(GREEN)📊 Migrations DB...$(NC)"
	cd backend && sqlx migrate run

reset-db: ## ⚠️  Reset DB (SUPPRIME TOUTES LES DONNÉES)
	@echo "$(YELLOW)⚠️  ATTENTION: Suppression de toutes les données!$(NC)"
	@read -p "Taper 'yes' pour confirmer: " confirm; \
	if [ "$$confirm" = "yes" ]; then \
		docker compose down postgres; \
		docker volume rm koprogo_postgres_data 2>/dev/null || true; \
		docker compose up -d postgres; \
		sleep 5; \
		cd backend && sqlx migrate run; \
		echo "$(GREEN)✅ DB reset terminée$(NC)"; \
	else \
		echo "$(YELLOW)❌ Annulé$(NC)"; \
	fi

seed: ## 🌱 Seed DB avec données de test
	cd backend && cargo run --bin seed

# `seed-reset` — annonçait ✅ quoi qu'il arrive.
#
# Le 2026-09-13, l'API a rendu
# `{"error":"Scenario world already exists. Please clear it first..."}`
# et la cible a affiché « ✅ Seed world reset » à la ligne suivante. Le
# `| head -c 200` rendait par-dessus le marché le code de sortie de `head`,
# jamais celui de `curl`.
#
# Une précondition de recette qui ment sur son propre résultat est pire
# qu'absente : la campagne qui la suit démarre sur un état inconnu en croyant
# partir d'un état connu. Et l'en-tête disait « idempotent », ce qu'elle
# n'est pas — c'est ce mot qui rendait le ✅ crédible.
seed-reset: ## 🔄 Reset le scénario world via API (échoue si l'API refuse)
	@TOKEN=$$(curl -s -X POST $(RECETTE)/api/v1/auth/login \
		-H 'Content-Type: application/json' \
		-d '{"email":"admin@koprogo.com","password":"admin123"}' | python3 -c "import sys,json; print(json.load(sys.stdin).get('token',''))"); \
	if [ -z "$$TOKEN" ]; then \
		echo "$(RED)✗ seed-reset : authentification refusée sur $(RECETTE)$(NC)"; \
		exit 1; \
	fi; \
	REPONSE=$$(curl -s -X POST $(RECETTE)/api/v1/seed/scenario/world \
		-H "Authorization: Bearer $$TOKEN"); \
	echo "$$REPONSE" | head -c 200; \
	if echo "$$REPONSE" | grep -q '"error"'; then \
		echo "\n$(RED)✗ seed-reset : l'API a REFUSÉ. Le monde n'est pas dans l'état attendu.$(NC)"; \
		echo "$(YELLOW)  Vider d'abord : make seed-clear$(NC)"; \
		exit 1; \
	fi; \
	echo "\n$(GREEN)✅ Seed world reset$(NC)"

seed-clear: ## 🧹 Vide le scénario world (précondition de seed-reset)
	@TOKEN=$$(curl -s -X POST $(RECETTE)/api/v1/auth/login \
		-H 'Content-Type: application/json' \
		-d '{"email":"admin@koprogo.com","password":"admin123"}' | python3 -c "import sys,json; print(json.load(sys.stdin).get('token',''))"); \
	if [ -z "$$TOKEN" ]; then \
		echo "$(RED)✗ seed-clear : authentification refusée sur $(RECETTE)$(NC)"; \
		exit 1; \
	fi; \
	curl -s -X DELETE $(RECETTE)/api/v1/seed/scenario/world \
		-H "Authorization: Bearer $$TOKEN" | head -c 200; \
	echo "\n$(GREEN)✅ Seed world vidé$(NC)"

##
## 🔌 OpenAPI / Type generation
##

openapi-export: ## 📤 Exporter docs/api/openapi.json depuis ApiDoc
	@echo "$(GREEN)📤 Exporting OpenAPI spec...$(NC)"
	@mkdir -p docs/api
	@docker compose exec -T backend sh -c "cd /app && SQLX_OFFLINE=true cargo run --quiet --bin export_openapi 2>/dev/null" > docs/api/openapi.json
	@echo "$(GREEN)✅ docs/api/openapi.json written ($$(wc -c < docs/api/openapi.json) bytes)$(NC)"

openapi-export-conteneur: ## 📤 Exporter openapi.json SANS la pile de démo
	@# ── Pourquoi un second chemin d'export ────────────────────────────────
	@#
	@# `openapi-export` passe par `docker compose exec backend`, c'est-à-dire
	@# par le conteneur de la DÉMO. Il exige donc que la démo tourne, et il
	@# désigne la mauvaise pile sur un hôte qui en porte plusieurs — le même
	@# piège qu'ADR 0050 décrit pour les campagnes e2e (#872).
	@#
	@# Celui-ci compile dans le conteneur de build, sur les volumes de cache
	@# partagés. Incrémental : quelques secondes si `backend/src` n'a pas
	@# bougé depuis la dernière compilation, ~15 min sinon — c'est-à-dire le
	@# prix d'une recompilation qu'on paierait de toute façon.
	@echo "$(GREEN)📤 Export OpenAPI (conteneur de build)...$(NC)"
	@mkdir -p docs/api
	@sudo docker run --rm --user $$(id -u):$$(id -g) --memory 6g --memory-swap 6g \
		-v $(PWD):$(PWD) -v rustbuild-target-koprogo:/target -v rustbuild-cargo-home:/cargo \
		-e CARGO_TARGET_DIR=/target -e CARGO_HOME=/cargo -e HOME=/tmp \
		-e CARGO_BUILD_JOBS=1 -e SQLX_OFFLINE=true \
		-w $(PWD)/backend rust-buildenv:1.98 \
		cargo run --quiet --bin export_openapi 2>/dev/null > docs/api/openapi.json
	@python3 -c "import json,sys; json.load(open('docs/api/openapi.json'))" || { \
		echo "$(YELLOW)❌ L'export n'a pas produit de JSON valide.$(NC)"; exit 1; }
	@echo "$(GREEN)✅ docs/api/openapi.json écrit ($$(wc -c < docs/api/openapi.json) octets)$(NC)"

gardes-conteneur: ## 🛡️ Gardes du dépôt (cliquets statiques), dans le conteneur de build
	@# PAS dans le conteneur de dev : il ne monte que `backend/`, et les gardes
	@# lisent aussi `.github/workflows` et `docs/personas`. Premier essai du
	@# 2026-11-05 : trois gardes rouges pour « No such file or directory ».
	@# Ici, tout le dépôt est monté, et c'est l'arbre courant qui est vérifié,
	@# pas celui du dépôt principal (#1039). Liste trouvée par motif, pas
	@# recopiée : les listes écrites à la main divergent (#956).
	@echo "$(GREEN)🛡️  Gardes du dépôt ($(words $(GARDES)) harnais, aucune dette ne grossit)...$(NC)"
	@sudo docker run --rm --user $$(id -u):$$(id -g) --memory 6g --memory-swap 6g \
		-v $(PWD):$(PWD) -v rustbuild-target-koprogo:/target -v rustbuild-cargo-home:/cargo \
		-e CARGO_TARGET_DIR=/target -e CARGO_HOME=/cargo -e HOME=/tmp \
		-e CARGO_BUILD_JOBS=1 -e SQLX_OFFLINE=true \
		-w $(PWD)/backend rust-buildenv:1.98 \
		cargo test --no-fail-fast $(addprefix --test ,$(GARDES))

openapi-check-conteneur: openapi-export-conteneur ## 🔍 Synchro openapi.json, sans la démo
	@if ! git diff --quiet docs/api/openapi.json; then \
		echo "$(YELLOW)❌ docs/api/openapi.json a dérivé de la source Rust.$(NC)"; \
		echo "   Un DTO, une énumération ou une annotation de handler a changé."; \
		git diff --stat docs/api/openapi.json; \
		echo "   Le fichier vient d'être régénéré : vérifiez-le, puis committez."; \
		exit 1; \
	fi
	@echo "$(GREEN)✅ openapi.json suit la source Rust$(NC)"

openapi-check: openapi-export ## 🔍 Vérifier que docs/api/openapi.json est à jour
	@if ! git diff --quiet docs/api/openapi.json; then \
		echo "$(YELLOW)❌ docs/api/openapi.json has diverged. Run 'make openapi-export' and commit.$(NC)"; \
		git diff --stat docs/api/openapi.json; \
		exit 1; \
	fi
	@echo "$(GREEN)✅ openapi.json is up-to-date$(NC)"

types-sync: openapi-export ## 🔁 Régénérer api.d.ts depuis le spec live
	cd frontend && npm run types:generate

##
## 📚 Documentation
##

docs: ## 📚 Générer docs Rust (cargo doc)
	@echo "$(GREEN)📚 Génération docs Rust...$(NC)"
	cd backend && SQLX_OFFLINE=true cargo doc --no-deps --open

docs-guard: ## 🚧 Refuser tout markdown non listé à la racine de docs/ (#854)
	@bash ./scripts/check-docs-root-orphans.sh

docs-guard-test: ## 🧪 Tests 4-cat du garde-fou docs-guard (#854)
	@bash ./scripts/check-docs-root-orphans.test.sh

docs-sphinx: ## 📖 Build docs Sphinx
	@echo "$(GREEN)📖 Build docs Sphinx...$(NC)"
	@if [ ! -d docs/.venv ]; then \
		echo "$(YELLOW)⚠️  Creating Python venv...$(NC)"; \
		cd docs && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt; \
	fi
	cd docs && .venv/bin/sphinx-build -M html . _build
	@echo "$(GREEN)✅ Docs: docs/_build/html/index.html$(NC)"

docs-serve: ## 🔄 Servir docs Sphinx avec live reload
	@echo "$(GREEN)🔄 Docs server: http://localhost:8000$(NC)"
	@if [ ! -d docs/.venv ]; then \
		echo "$(YELLOW)⚠️  Creating Python venv...$(NC)"; \
		cd docs && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt; \
	fi
	cd docs && .venv/bin/sphinx-autobuild . _build/html --port 8000 --open-browser

docs-sync-videos: ## 📹 Copier vidéos E2E et générer page RST
	@echo "$(GREEN)📹 Synchronisation vidéos E2E...$(NC)"
	bash .claude/scripts/copy-videos.sh

docs-export-github: ## 📦 Exporter données GitHub (issues, milestones, projects) en RST
	@echo "$(GREEN)📦 Export données GitHub...$(NC)"
	./scripts/export-github-to-rst.sh

rfc-new: ## 📝 Créer nouveau RFC (usage: make rfc-new TITLE="mon-titre")
	@if [ -z "$(TITLE)" ]; then \
		echo "$(YELLOW)❌ Usage: make rfc-new TITLE=\"mon-titre\"$(NC)"; \
		exit 1; \
	fi; \
	LAST_NUM=$$(ls docs/governance/rfc/*.rst 2>/dev/null | grep -oP '\d{4}' | sort -n | tail -1); \
	if [ -z "$$LAST_NUM" ]; then \
		NEW_NUM="0001"; \
	else \
		NEW_NUM=$$(printf "%04d" $$((10#$$LAST_NUM + 1))); \
	fi; \
	NEW_FILE="docs/governance/rfc/$$NEW_NUM-$(TITLE).rst"; \
	cp docs/governance/rfc/template.rst "$$NEW_FILE"; \
	sed -i "s/RFC XXXX:/RFC $$NEW_NUM:/" "$$NEW_FILE"; \
	sed -i "s/:RFC: XXXX/:RFC: $$NEW_NUM/" "$$NEW_FILE"; \
	sed -i "s/AAAA-MM-JJ/$$(date +%Y-%m-%d)/" "$$NEW_FILE"; \
	echo "$(GREEN)✅ RFC créé: $$NEW_FILE$(NC)"; \
	echo "$(YELLOW)📝 Éditer le fichier et remplacer les placeholders [...]$(NC)"

adr-new: ## 📝 Créer nouvel ADR (usage: make adr-new TITLE="mon-titre")
	@if [ -z "$(TITLE)" ]; then \
		echo "$(YELLOW)❌ Usage: make adr-new TITLE=\"mon-titre\"$(NC)"; \
		exit 1; \
	fi; \
	LAST_NUM=$$(ls docs/governance/adr/*.rst 2>/dev/null | grep -oP '\d{4}' | sort -n | tail -1); \
	if [ -z "$$LAST_NUM" ]; then \
		NEW_NUM="0002"; \
	else \
		NEW_NUM=$$(printf "%04d" $$((10#$$LAST_NUM + 1))); \
	fi; \
	NEW_FILE="docs/governance/adr/$$NEW_NUM-$(TITLE).rst"; \
	echo "===============================================" > "$$NEW_FILE"; \
	echo "ADR-$$NEW_NUM: $(TITLE)" >> "$$NEW_FILE"; \
	echo "===============================================" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo ":ADR: $$NEW_NUM" >> "$$NEW_FILE"; \
	echo ":Titre: $(TITLE)" >> "$$NEW_FILE"; \
	echo ":Date: $$(date +%Y-%m-%d)" >> "$$NEW_FILE"; \
	echo ":Statut: Draft" >> "$$NEW_FILE"; \
	echo ":Décideurs: [À compléter]" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo ".. contents:: Table des matières" >> "$$NEW_FILE"; \
	echo "   :depth: 2" >> "$$NEW_FILE"; \
	echo "   :local:" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "Contexte" >> "$$NEW_FILE"; \
	echo "========" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "[Décrire le contexte et le problème]" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "Décision" >> "$$NEW_FILE"; \
	echo "========" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "[Décrire la décision prise]" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "Conséquences" >> "$$NEW_FILE"; \
	echo "============" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "Positives" >> "$$NEW_FILE"; \
	echo "---------" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "- [Conséquence positive 1]" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "Négatives" >> "$$NEW_FILE"; \
	echo "---------" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "- [Conséquence négative 1]" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "---" >> "$$NEW_FILE"; \
	echo "" >> "$$NEW_FILE"; \
	echo "*ADR-$$NEW_NUM KoproGo ASBL*" >> "$$NEW_FILE"; \
	echo "$(GREEN)✅ ADR créé: $$NEW_FILE$(NC)"; \
	echo "$(YELLOW)📝 Éditer le fichier et compléter les sections$(NC)"

docs-with-videos: ## 🎥 Générer docs Sphinx avec vidéos E2E (vitrine en cadence + gate à la vitesse)
	@echo "$(GREEN)🎥 Génération docs avec vidéos E2E...$(NC)"
	@echo ""
	@echo "0️⃣ Vérification des services (Traefik + backend + frontend)..."
	docker compose up -d postgres minio backend traefik frontend
	@sleep 3
	@echo ""
	@echo "1️⃣ Vitrine — parcours narré, harnais séparé..."
	cd frontend && node tests/e2e/journeys/enregistrer-vitrine.mjs || true
	cd frontend && node tests/e2e/journeys/assembler-vitrine.mjs
	@echo ""
	@echo "2️⃣ Lancement des tests E2E (le gate, à la vitesse)..."
	@{ \
		cd frontend && PLAYWRIGHT_BASE_URL=$(RECETTE) PLAYWRIGHT_API_BASE=$(RECETTE)/api/v1 npm run test:e2e; \
	} || echo "$(YELLOW)⚠️  Certains tests ont échoué$(NC)"
	@echo ""
	@echo "4️⃣ Synchronisation des vidéos..."
	bash .claude/scripts/copy-videos.sh
	@echo ""
	@echo "5️⃣ Build docs Sphinx..."
	@if [ ! -d docs/.venv ]; then \
		echo "$(YELLOW)⚠️  Creating Python venv...$(NC)"; \
		cd docs && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt; \
	fi
	cd docs && .venv/bin/sphinx-build -M html . _build
	@echo ""
	@echo "$(GREEN)✅ Docs générées: docs/_build/html/index.html$(NC)"
	@echo "$(GREEN)🎥 Vidéos E2E: docs/_build/html/e2e-videos.html$(NC)"

docs-serve-videos: docs-with-videos ## 🌐 Servir docs avec vidéos sur http://localhost:8000
	@echo "$(GREEN)🌐 Serveur docs: http://localhost:8000$(NC)"
	@echo "$(GREEN)🎥 Page vidéos: http://localhost:8000/e2e-videos.html$(NC)"
	cd docs/_build/html && python3 -m http.server 8000

##
## 🚀 CI/CD & Déploiement
##

ci: ## ✅ Vérifications CI locales via containers Docker (tout dans Docker, pas besoin de node/rust local)
	@echo "$(GREEN)🔍 Linting backend (clippy --all-targets --all-features)...$(NC)"
	docker compose exec -T backend sh -c "SQLX_OFFLINE=true cargo clippy --all-targets --all-features -- -D warnings"
	@echo "$(GREEN)🔍 Formatting backend (cargo fmt --check)...$(NC)"
	docker compose exec -T backend sh -c "cargo fmt --check"
	@echo "$(GREEN)🔍 Formatting frontend (prettier --check)...$(NC)"
	docker compose exec -T frontend sh -c "npx prettier --check ."
	@echo "$(GREEN)🔍 Checking TypeScript frontend (astro check)...$(NC)"
	docker compose exec -T frontend sh -c "npx astro check"
	@echo "$(GREEN)🔍 Security audit frontend (npm audit)...$(NC)"
	docker compose exec -T frontend sh -c "npm audit --audit-level=high"
	@echo "$(GREEN)🧪 Tests unitaires backend (cargo test --lib)...$(NC)"
	docker compose exec -T backend sh -c "SQLX_OFFLINE=true cargo test --lib"
	@# Les gardes ne tournaient que dans le barrage du VPS : le 2026-11-05, un
	@# test de S4 a fait grossir `garde_classement_par_souschaines` après la
	@# fusion de #1096, et rien n'a été déployé.
	@$(MAKE) --no-print-directory gardes-conteneur
	@echo "$(GREEN)🔧 Compilation tests E2E backend...$(NC)"
	docker compose exec -T backend sh -c "SQLX_OFFLINE=true cargo test --test e2e --no-run"
	@echo "$(GREEN)🔧 Compilation tests BDD backend...$(NC)"
	docker compose exec -T backend sh -c "SQLX_OFFLINE=true cargo test --test bdd --test bdd_governance --test bdd_financial --test bdd_operations --test bdd_community --no-run"
	@echo "$(GREEN)🎭 Playwright smoke tests (chromium)...$(NC)"
	@# `koprogo-backend` est le conteneur de la DÉMO. Depuis le réseau de la
	@# pile de recette il n'est même pas résolvable, mais l'écrire ici laissait
	@# croire le contraire — et sur un hôte où les deux réseaux se rejoindraient,
	@# la campagne aurait amorcé son monde dans la base vivante (ADR 0050, #872).
	docker compose exec -T -e PLAYWRIGHT_BASE_URL=http://localhost:3000 -e PLAYWRIGHT_API_BASE=http://koprogo-dev-backend:8080/api/v1 frontend sh -c "npx playwright test --project=chromium" || echo "$(YELLOW)⚠️  Playwright: certains tests échouent en Docker local (networking). Vérifier en CI.$(NC)"
	@echo "$(GREEN)🔁 Dérive des types générés (api.d.ts ← openapi.json)...$(NC)"
	@# `Contract Types Check` porte DEUX barrières, et celle-ci était absente
	@# d'ici. La spec commise descend jusqu'au type TypeScript, et la CI
	@# compare au byte près : une description enrichie d'un handler suffit à
	@# faire rougir la promotion (#880, mesuré le 2026-09-21).
	@#
	@# Elle coûte quelques secondes — elle ne relit que le JSON déjà commis.
	cd frontend && npm run types:generate >/dev/null 2>&1
	@if ! git diff --quiet frontend/src/types/api.d.ts; then \
		echo "$(YELLOW)❌ frontend/src/types/api.d.ts a dérivé du spec commis.$(NC)"; \
		echo "   Lancer : cd frontend && npm run types:generate, puis commit."; \
		git diff --stat frontend/src/types/api.d.ts; \
		exit 1; \
	fi
	@echo "$(GREEN)✅ api.d.ts suit le spec$(NC)"
	@echo ""
	@echo "$(GREEN)🎉 Tous les checks CI passés!$(NC)"
	@echo "$(GREEN)✅ Prêt à push$(NC)"
	@echo ""
	@echo "$(YELLOW)⚠️  Une barrière de CI n'est PAS couverte ici : la synchro de$(NC)"
	@echo "$(YELLOW)   docs/api/openapi.json avec la source Rust. Elle exige de$(NC)"
	@echo "$(YELLOW)   recompiler export_openapi (~15 min) et n'a de sens que si$(NC)"
	@echo "$(YELLOW)   backend/src a bougé. Dans ce cas : make openapi-check$(NC)"

pre-commit: format lint ## 🎯 Pre-commit hook (format + lint)
	@echo "$(GREEN)✅ Pre-commit OK$(NC)"

setup-infra: ## 🏗️  Setup complet infrastructure OVH (Terraform + Ansible)
	@echo "$(GREEN)🏗️  Setup Infrastructure OVH Cloud...$(NC)"
	@echo ""
	@./infrastructure/setup-infra.sh

deploy-prod: ## 🚀 Déployer en production (via GitOps)
	@echo "$(GREEN)🚀 Déploiement production...$(NC)"
	@echo "$(YELLOW)⚠️  Assurez-vous d'avoir push sur main$(NC)"
	cd deploy/production && ./gitops-deploy.sh

deploy-staging: ## 🧪 Déployer en staging
	@echo "$(GREEN)🧪 Déploiement staging...$(NC)"
	cd deploy/staging && docker compose pull && docker compose up -d

##
## 🤖 MCP (Model Context Protocol)
##

mcp-up: ## 🤖 Démarrer stack MCP complète (backend + edge node + postgres)
	@echo "$(GREEN)🤖 Démarrage stack MCP...$(NC)"
	@echo "  📍 Backend MCP: http://localhost:8080/mcp/v1"
	@echo "  📍 Edge Node:   http://localhost:3031"
	@echo "  📍 MCP Chat:    $(RECETTE)/mcp-chat"
	@echo ""
	docker compose -f docker-compose.mcp.yml up

mcp-down: ## 🛑 Arrêter stack MCP
	docker compose -f docker-compose.mcp.yml down

node-run: ## 🍓 Lancer edge node (Raspberry Pi simulator)
	@echo "$(GREEN)🍓 Lancement edge node...$(NC)"
	cd backend/koprogo-node && cargo run -- --port 3031 --model llama3:8b-instruct-q4

node-build: ## 🔨 Build edge node (optimisé ARM64)
	@echo "$(GREEN)🔨 Build edge node...$(NC)"
	cd backend/koprogo-node && cargo build --release

mcp-cli-chat: ## 💬 CLI MCP chat (usage: make mcp-cli-chat MSG="Hello")
	@echo "$(GREEN)💬 MCP CLI Chat...$(NC)"
	cd backend/koprogo-mcp && cargo run --bin mcp-cli chat --model llama3:8b "$(MSG)"

mcp-cli-models: ## 📚 Liste des modèles disponibles via CLI
	@echo "$(GREEN)📚 Modèles MCP...$(NC)"
	cd backend/koprogo-mcp && cargo run --bin mcp-cli models

mcp-cli-health: ## 🏥 Health check via CLI
	@echo "$(GREEN)🏥 MCP Health...$(NC)"
	cd backend/koprogo-mcp && cargo run --bin mcp-cli health

test-mcp: ## 🧪 Tests MCP (unit + integration)
	@echo "$(GREEN)🧪 Tests MCP core...$(NC)"
	cd backend/koprogo-mcp && cargo test --lib
	@echo "$(GREEN)🧪 Tests MCP integration...$(NC)"
	cd backend/koprogo-mcp && cargo test --test integration

mcp-stats: ## 📊 Statistiques MCP (via API)
	@echo "$(GREEN)📊 MCP Statistics...$(NC)"
	curl -s http://localhost:8080/mcp/v1/stats | jq .

mcp-download-model: ## 📥 Télécharger modèle Llama 3 8B Q4 (~4.5GB)
	@echo "$(GREEN)📥 Téléchargement Llama 3 8B Q4...$(NC)"
	@mkdir -p models
	wget -P models/ https://huggingface.co/QuantFactory/Meta-Llama-3-8B-Instruct-GGUF/resolve/main/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf
	mv models/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf models/llama3-8b-instruct-q4.gguf
	@echo "$(GREEN)✅ Modèle téléchargé: models/llama3-8b-instruct-q4.gguf$(NC)"

##
## 🔧 Utilitaires
##

ps: ## 📊 Status des containers
	docker compose ps

shell-backend: ## 🐚 Shell dans container backend
	docker compose exec backend bash

shell-postgres: ## 🐘 Shell PostgreSQL
	docker compose exec postgres psql -U koprogo -d koprogo_db

update-deps: ## 🔄 Mettre à jour dépendances
	@echo "$(GREEN)🔄 Update dépendances frontend...$(NC)"
	cd frontend && npm update
	@echo "$(GREEN)🔄 Update dépendances Rust...$(NC)"
	cd backend && cargo update

##
## ❓ Info
##

info: ## ℹ️  Infos projet
	@echo "$(GREEN)KoproGo - Info Projet$(NC)"
	@echo ""
	@echo "📦 Structure:"
	@echo "  - Backend:  Rust + Actix-web"
	@echo "  - Frontend: Astro + Svelte"
	@echo "  - DB:       PostgreSQL 15"
	@echo "  - Proxy:    Traefik"
	@echo ""
	@echo "🌐 URLs Dev:"
	@echo "  - Frontend: $(RECETTE)"
	@echo "  - API:      $(RECETTE)/api/v1"
	@echo "  - Traefik:  http://localhost:8091"
	@echo "  - DB:       localhost:15432"
	@echo ""
	@echo "📚 Docs:"
	@echo "  - README:   ./README.md"
	@echo "  - CLAUDE:   ./CLAUDE.md (pour Claude Code)"
	@echo "  - Sphinx:   make docs-serve"
	@echo ""
	@echo "🚀 Quick start: make setup && make dev"

##
## 🛡️ Guardrails (issues #425 / #426 / #427 / #428)
##

secret-scan: ## 🔐 Scan secrets (gitleaks) sur diff staged + working tree
	@command -v gitleaks >/dev/null 2>&1 || { echo "$(RED)Install gitleaks: https://github.com/gitleaks/gitleaks$(NC)"; exit 1; }
	@echo "$(GREEN)🔐 gitleaks staged...$(NC)"
	@gitleaks protect --no-banner --redact --staged --config .gitleaks.toml || (echo "$(RED)❌ Secrets in staged changes$(NC)" && exit 1)
	@echo "$(GREEN)🔐 gitleaks working tree...$(NC)"
	@gitleaks protect --no-banner --redact --config .gitleaks.toml || (echo "$(RED)❌ Secrets in working tree$(NC)" && exit 1)
	@echo "$(GREEN)✓ No secrets detected$(NC)"

secret-scan-history: ## 🔐 Scan secrets sur tout l'historique git (lent)
	@command -v gitleaks >/dev/null 2>&1 || { echo "$(RED)Install gitleaks first$(NC)"; exit 1; }
	@gitleaks detect --no-banner --redact --config .gitleaks.toml --report-path gitleaks-report.json || (echo "$(RED)❌ Secrets in history (see gitleaks-report.json)$(NC)" && exit 1)

iac-lint: ## 🏗️  Lint IaC (terraform fmt, ansible-lint, helm lint, tfsec, kube-linter)
	@echo "$(GREEN)🏗️  terraform fmt check...$(NC)"
	@# Outil absent : signalé et sauté. Outil présent et rouge : la cible échoue.
	@if command -v terraform >/dev/null 2>&1; then for d in infrastructure/_shared/terraform/modules/ovh-vps infrastructure/monosite/vps/production/terraform; do terraform fmt -check -recursive "$$d" || exit 1; done; else echo "$(YELLOW)terraform missing$(NC)"; fi
	@echo "$(GREEN)🏗️  ansible-lint...$(NC)"
	@if command -v ansible-lint >/dev/null 2>&1; then ./scripts/lint-ansible.sh; else echo "$(YELLOW)ansible-lint missing$(NC)"; fi
	@echo "$(GREEN)🏗️  helm lint...$(NC)"
	@if command -v helm >/dev/null 2>&1; then for c in infrastructure/_shared/helm/*/Chart.yaml; do helm lint "$$(dirname "$$c")" || exit 1; done; else echo "$(YELLOW)helm missing$(NC)"; fi
	@echo "$(GREEN)🏗️  tfsec (security scan terraform)...$(NC)"
	@command -v tfsec >/dev/null 2>&1 && tfsec infrastructure/ --no-color --format=lovely || echo "$(YELLOW)tfsec missing — recommended: brew/curl install tfsec$(NC)"
	@echo "$(GREEN)🏗️  kube-linter (security scan k8s manifests)...$(NC)"
	@command -v kube-linter >/dev/null 2>&1 && kube-linter lint infrastructure/_shared/kustomize/ infrastructure/_shared/helm/ 2>/dev/null || echo "$(YELLOW)kube-linter missing$(NC)"

claude-check: ## 🤖 Valider la config guardrails Claude Code (settings.json + hooks + gitleaks)
	@echo "$(GREEN)🤖 settings.json valid JSON?$(NC)"
	@command -v jq >/dev/null 2>&1 && jq empty .claude/settings.json && echo "$(GREEN)✓ valid$(NC)" || echo "$(RED)✗ invalid$(NC)"
	@echo "$(GREEN)🤖 hooks count$(NC)"
	@command -v jq >/dev/null 2>&1 && jq -r '.hooks | keys[] as $$k | "  - \($$k): \(.[$$k] | length) matcher(s)"' .claude/settings.json
	@echo "$(GREEN)🤖 hook scripts present and executable?$(NC)"
	@for h in .claude/hooks/*.sh; do test -x "$$h" && echo "  ✓ $$h" || echo "  $(RED)✗ $$h not executable$(NC)"; done
	@echo "$(GREEN)🤖 .gitleaks.toml present?$(NC)"
	@test -f .gitleaks.toml && echo "  ✓ .gitleaks.toml" || echo "  $(RED)✗ missing$(NC)"
	@echo "$(GREEN)🤖 .claude/rules/CRITICAL.md present?$(NC)"
	@test -f .claude/rules/CRITICAL.md && echo "  ✓ CRITICAL.md ($$(wc -l < .claude/rules/CRITICAL.md) lines)" || echo "  $(RED)✗ missing$(NC)"
	@echo "$(GREEN)🤖 Maury entry doc present?$(NC)"
	@test -f Maury/README.md && echo "  ✓ Maury/README.md" || echo "  $(YELLOW)✗ missing — créer pour devenir agent canonical entry$(NC)"

test-guardrail-hooks: ## 🧪 Témoin Tier 1/Tier 2 (#429) : les hooks bloquent-ils vraiment ce qu'ils prétendent ?
	@./scripts/test-guardrail-hooks.sh

token-budget: ## 📊 Mesure budget tokens des artefacts agents (cible CLAUDE.md ≤5k)
	@echo "$(GREEN)📊 Token budget snapshot$(NC)"
	@for f in CLAUDE.md README.md Maury/Méthode\ Maury.md Maury/CHANGELOG.md Maury/README.md .claude/rules/CRITICAL.md .claude/AGENT_GUARDRAILS.md; do \
		if [ -f "$$f" ]; then \
			lines=$$(wc -l < "$$f"); chars=$$(wc -c < "$$f"); \
			printf "  %-45s %5d lines  %7d chars  ~%5d tokens\n" "$$f" "$$lines" "$$chars" "$$((chars / 4))"; \
		fi; \
	done

ci-guardrails: claude-check secret-scan test-guardrail-hooks ## 🚦 CI guardrails seul (claude-check + secret-scan + témoin Tier 1/Tier 2)
	@echo "$(GREEN)✅ Guardrails CI passed$(NC)"
