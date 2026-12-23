//! Cliquet : une mise à jour de dépendance est vérifiée avant sa fusion (#432).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! Dependabot ouvre ses PR vers `feature/dev`. Au 2026-12-23, aucun workflow
//! ne se déclenchait sur une PR visant cette branche : ni tests, ni audit.
//! Huit PR attendaient, sans un seul verdict. Les fusionner d'office aurait
//! fait entrer des versions que personne n'avait essayées.
//!
//! L'audit npm avait deux trous de plus. `npm install` peut réécrire le verrou
//! avant de l'auditer, et `--omit=dev` taisait des alertes que GitHub, lui,
//! affiche.
//!
//! ── Ce que ce cliquet exige ───────────────────────────────────────────────
//!
//! Chaque branche visée par Dependabot est couverte par
//! `.github/workflows/dependances.yml`, qui surveille les deux verrous et les
//! workflows (les actions GitHub s'y mettent à jour), et joue la CI complète et
//! l'audit. L'audit npm lit le verrou tel qu'il est commité,
//! dépendances de développement comprises.
//!
//! ── Ce qu'il ne vérifie pas ───────────────────────────────────────────────
//!
//! Que ces contrôles sont exigés pour fusionner : c'est un réglage du dépôt
//! sur GitHub, pas un fichier.

use std::fs;
use std::path::PathBuf;

fn lire(relatif: &str) -> String {
    let chemin = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("..")
        .join(relatif);
    fs::read_to_string(&chemin).unwrap_or_default()
}

/// Le fichier sans ses commentaires : un mot cité en commentaire ne compte pas.
fn code(yaml: &str) -> String {
    yaml.lines()
        .map(|l| match l.trim_start().starts_with('#') {
            true => "",
            false => l.split(" #").next().unwrap_or(l),
        })
        .collect::<Vec<_>>()
        .join("\n")
}

fn sans_guillemets(valeur: &str) -> String {
    valeur
        .trim()
        .trim_matches(|c| c == '"' || c == '\'')
        .to_string()
}

/// Les éléments de la liste `cle:` située sous `parent:`.
fn liste_sous(yaml: &str, parent: &str, cle: &str) -> Vec<String> {
    let retrait = |l: &str| l.len() - l.trim_start().len();
    let lignes: Vec<&str> = yaml.lines().filter(|l| !l.trim().is_empty()).collect();
    let Some(debut) = lignes.iter().position(|l| l.trim() == format!("{parent}:")) else {
        return Vec::new();
    };
    let niveau = retrait(lignes[debut]);
    let bloc: Vec<&str> = lignes[debut + 1..]
        .iter()
        .take_while(|l| retrait(l) > niveau)
        .copied()
        .collect();
    let Some(tete) = bloc
        .iter()
        .position(|l| l.trim_start().starts_with(&format!("{cle}:")))
    else {
        return Vec::new();
    };
    if let Some((_, reste)) = bloc[tete].split_once('[') {
        let reste = reste.split(']').next().unwrap_or("");
        return reste.split(',').map(sans_guillemets).collect();
    }
    bloc[tete + 1..]
        .iter()
        .map_while(|l| l.trim_start().strip_prefix("- "))
        .map(sans_guillemets)
        .collect()
}

fn defauts(dependabot: &str, dependances: &str, securite: &str) -> Vec<String> {
    let (dependabot, dependances, securite) = (code(dependabot), code(dependances), code(securite));
    let mut trouves = Vec::new();

    let mises_a_jour = dependabot.matches("package-ecosystem:").count();
    let visees: Vec<String> = dependabot
        .lines()
        .filter_map(|l| l.trim().strip_prefix("target-branch:"))
        .map(sans_guillemets)
        .collect();
    if mises_a_jour == 0 || visees.len() != mises_a_jour {
        trouves.push("dependabot.yml : chaque écosystème doit nommer sa branche".to_string());
    }

    let couvertes = liste_sous(&dependances, "pull_request", "branches");
    for branche in &visees {
        if !couvertes.contains(branche) {
            trouves.push(format!("une PR vers {branche} n'est vérifiée par rien"));
        }
    }

    let chemins = liste_sous(&dependances, "pull_request", "paths");
    for verrou in [
        "backend/Cargo.lock",
        "frontend/package-lock.json",
        ".github/workflows/**",
    ] {
        if !chemins.iter().any(|c| c == verrou) {
            trouves.push(format!("{verrou} change sans déclencher de vérification"));
        }
    }

    for appele in ["ci.yml", "security.yml"] {
        let appel = format!("uses: ./.github/workflows/{appele}");
        if !dependances.lines().any(|l| l.trim() == appel) {
            trouves.push(format!("{appele} n'est pas joué sur une mise à jour"));
        }
    }
    if dependances.contains("continue-on-error: true") {
        trouves.push("un échec est avalé par continue-on-error".to_string());
    }

    let audits: Vec<&str> = securite
        .lines()
        .map(str::trim)
        .filter(|l| l.starts_with("npm audit"))
        .collect();
    if audits.is_empty() {
        trouves.push("security.yml ne joue plus npm audit".to_string());
    }
    if audits
        .iter()
        .any(|l| l.contains("--omit") || l.contains("--production") || l.contains("||"))
    {
        trouves.push("npm audit tait une partie des alertes".to_string());
    }
    if securite
        .lines()
        .map(str::trim)
        .any(|l| l.starts_with("npm install") || l.starts_with("npm i "))
    {
        trouves.push("npm install peut réécrire le verrou avant l'audit".to_string());
    }
    trouves
}

const DEPENDABOT: &str = "updates:
  - package-ecosystem: cargo
    target-branch: \"feature/dev\"
";
const DEPENDANCES: &str = "on:
  pull_request:
    branches: [feature/dev]
    paths:
      - backend/Cargo.lock
      - frontend/package-lock.json
      - .github/workflows/**
jobs:
  ci:
    uses: ./.github/workflows/ci.yml
  audit:
    uses: ./.github/workflows/security.yml
";
const SECURITE: &str = "run: |
  npm audit --audit-level=moderate
";

/// @happy — les fichiers du dépôt tiennent la règle.
#[test]
fn happy_chaque_mise_a_jour_est_verifiee() {
    let trouves = defauts(
        &lire(".github/dependabot.yml"),
        &lire(".github/workflows/dependances.yml"),
        &lire(".github/workflows/security.yml"),
    );
    assert!(trouves.is_empty(), "\n  - {}", trouves.join("\n  - "));
}

/// @negative — sans workflow, sans verrou surveillé, ou mal ciblé : rouge.
#[test]
fn negative_une_pr_sans_verification_est_nommee() {
    assert!(defauts(DEPENDABOT, DEPENDANCES, SECURITE).is_empty());

    let sans = defauts(DEPENDABOT, "", SECURITE);
    assert!(sans.iter().any(|d| d.contains("feature/dev")), "{sans:?}");

    let ailleurs = DEPENDANCES.replace("[feature/dev]", "[main]");
    assert_eq!(defauts(DEPENDABOT, &ailleurs, SECURITE).len(), 1);

    let un_seul = DEPENDANCES.replace("      - frontend/package-lock.json\n", "");
    assert_eq!(defauts(DEPENDABOT, &un_seul, SECURITE).len(), 1);

    let sans_tests = DEPENDANCES.replace("uses: ./.github/workflows/ci.yml", "runs-on: x");
    assert_eq!(defauts(DEPENDABOT, &sans_tests, SECURITE).len(), 1);
}

/// @edge — un écosystème sans branche, une branche citée en commentaire, une
/// liste écrite en tirets.
#[test]
fn edge_les_ecritures_voisines_sont_lues() {
    let sans_branche = format!("{DEPENDABOT}  - package-ecosystem: npm\n");
    assert_eq!(defauts(&sans_branche, DEPENDANCES, SECURITE).len(), 1);

    let en_commentaire = DEPENDANCES.replace("[feature/dev]", "[main] # feature/dev");
    assert_eq!(defauts(DEPENDABOT, &en_commentaire, SECURITE).len(), 1);

    let en_tirets = DEPENDANCES.replace(
        "    branches: [feature/dev]\n",
        "    branches:\n      - main\n      - \"feature/dev\"\n",
    );
    assert!(defauts(DEPENDABOT, &en_tirets, SECURITE).is_empty());

    // Une branche de `push` ne vérifie pas une PR.
    let push = DEPENDANCES.replace("pull_request:", "push:");
    assert!(!defauts(DEPENDABOT, &push, SECURITE).is_empty());
}

/// @security — l'audit ne tait rien et n'audite que le verrou commité.
#[test]
fn security_l_audit_ne_tait_aucune_alerte() {
    for muet in [
        "npm audit --omit=dev --audit-level=moderate",
        "npm audit --audit-level=moderate || true",
        "npm install\n  npm audit --audit-level=moderate",
        "echo rien",
    ] {
        let securite = format!("run: |\n  {muet}\n");
        assert_eq!(
            defauts(DEPENDABOT, DEPENDANCES, &securite).len(),
            1,
            "{muet}"
        );
    }
    let avale = format!("{DEPENDANCES}    continue-on-error: true\n");
    assert_eq!(defauts(DEPENDABOT, &avale, SECURITE).len(), 1);
}
