//! Une PR vers `feature/dev` joue les contrôles du barrage avant la fusion.
//!
//! Le 2026-11-15, une route sans `#[utoipa::path]` est passée avec une PR
//! verte. Le barrage ne l'a refusée qu'une fois fusionnée, et quatre PR ont
//! attendu le correctif (#1149).
//!
//! Ce cliquet tient `.github/workflows/pr-feature-dev.yml` : il se déclenche
//! sur toute PR vers `feature/dev`, joue les gates légers de `harness/`, et ne
//! donne rien à une PR venue d'un fork.
//!
//! Que ce contrôle soit exigé pour fusionner est un réglage du dépôt sur
//! GitHub : un fichier ne peut pas le prouver.

use std::fs;
use std::path::PathBuf;

const GATES: [&str; 4] = ["secrets", "statique", "format", "gardes"];

fn lire(relatif: &str) -> String {
    let chemin = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("..")
        .join(relatif);
    fs::read_to_string(chemin).unwrap_or_default()
}

fn defauts(workflow: &str) -> Vec<String> {
    let lignes: Vec<&str> = workflow
        .lines()
        .map(|l| l.split(" #").next().unwrap_or(l).trim())
        .filter(|l| !l.starts_with('#') && !l.is_empty())
        .collect();
    let mut trouves = Vec::new();

    if !lignes.contains(&"pull_request:") || !lignes.contains(&"branches: [feature/dev]") {
        trouves.push("ne se déclenche pas sur une PR vers feature/dev".to_string());
    }
    if lignes
        .iter()
        .any(|l| l.starts_with("paths") || l.starts_with("if:"))
    {
        trouves.push("un filtre laisse passer des PR sans contrôle".to_string());
    }
    for gate in GATES {
        let appel = format!("run: bash harness/{gate}.sh");
        if !lignes.iter().any(|l| l.trim_start_matches("- ") == appel) {
            trouves.push(format!("ne joue pas harness/{gate}.sh"));
        }
    }
    if lignes.iter().any(|l| l.contains("continue-on-error")) {
        trouves.push("un échec est avalé".to_string());
    }
    // `pull_request_target` donne à un fork les droits et secrets du dépôt.
    if lignes
        .iter()
        .any(|l| l.contains("pull_request_target") || (l.contains("${{") && l.contains("secrets")))
    {
        trouves.push("une PR de fork pourrait lire un secret".to_string());
    }
    if !lignes.contains(&"contents: read") || lignes.iter().any(|l| l.ends_with(": write")) {
        trouves.push("le jeton doit rester en lecture seule".to_string());
    }
    trouves
}

const CONFORME: &str = "on:
  pull_request:
    branches: [feature/dev]
permissions:
  contents: read
jobs:
  gates:
    steps:
      - run: bash harness/secrets.sh
      - run: bash harness/statique.sh
      - run: bash harness/format.sh
      - run: bash harness/gardes.sh
";

/// @happy : le workflow du dépôt tient la règle, couverture OpenAPI comprise.
#[test]
fn happy_toute_pr_joue_les_gates_legers() {
    let trouves = defauts(&lire(".github/workflows/pr-feature-dev.yml"));
    assert!(trouves.is_empty(), "\n  - {}", trouves.join("\n  - "));
    assert!(lire("harness/statique.sh").contains("bash scripts/check-openapi-coverage.sh"));
}

/// @negative : gate retiré, commenté ou avalé.
#[test]
fn negative_un_gate_absent_est_nomme() {
    assert!(defauts(CONFORME).is_empty(), "{:?}", defauts(CONFORME));
    assert!(!defauts("").is_empty());

    let commente = CONFORME.replace(
        "- run: bash harness/statique",
        "# - run: bash harness/statique",
    );
    assert_eq!(defauts(&commente), ["ne joue pas harness/statique.sh"]);

    let avale = CONFORME.replace(
        "gardes.sh\n",
        "gardes.sh\n        continue-on-error: true\n",
    );
    assert_eq!(defauts(&avale).len(), 1);
}

/// @edge : autre branche, filtre de chemins.
#[test]
fn edge_un_declencheur_restreint_ne_suffit_pas() {
    let ailleurs = CONFORME.replace("[feature/dev]", "[main]");
    assert_eq!(defauts(&ailleurs).len(), 1);

    let filtre = CONFORME.replace(
        "[feature/dev]\n",
        "[feature/dev]\n    paths: [backend/**]\n",
    );
    assert_eq!(defauts(&filtre).len(), 1);
}

/// @security : ni secret ni droit d'écriture pour une PR de fork.
#[test]
fn security_un_fork_ne_recoit_rien() {
    let cible = CONFORME.replace("pull_request:", "pull_request_target:");
    assert!(defauts(&cible).iter().any(|d| d.contains("fork")));

    let secret = format!("{CONFORME}        env:\n          T: ${{{{ secrets.JETON }}}}\n");
    assert_eq!(defauts(&secret).len(), 1);

    let ecriture = CONFORME.replace("contents: read", "contents: write");
    assert_eq!(defauts(&ecriture).len(), 1);
}
