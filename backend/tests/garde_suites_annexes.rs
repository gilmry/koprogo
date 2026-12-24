//! Une suite que rien ne lance ne protège rien (TST-14).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! `garde_harnais_executes` tient les harnais de `backend/tests/`. Au
//! 2026-12-23, d'autres suites lui échappaient : les crates hors du manifeste
//! principal (MCP, grille) et les tests `#[ignore]` de `src/`. Aucun workflow
//! ne les lançait. Les huit tests `#[ignore]` comprenaient les six du dépôt
//! des secrets 2FA, dont la mise en place échouait sans que rien le dise.
//!
//! ── Ce que ce cliquet exige ───────────────────────────────────────────────
//!
//! Chaque crate annexe qui porte des tests est lancée par `ci.yml`, ou inscrite
//! dans `HORS_CI` avec sa raison. Les tests `#[ignore]` de `src/` sont joués par
//! `cargo test --lib -- --ignored` ; un harnais de `tests/` n'en porte aucun.
//!
//! ── Ce qu'il ne vérifie pas ───────────────────────────────────────────────
//!
//! Que l'étape est atteinte ni verte : il lit les fichiers.

use std::fs;
use std::path::{Path, PathBuf};

/// Les crates annexes qu'aucun workflow ne joue, et pourquoi.
const HORS_CI: &[(&str, &str)] = &[];

fn racine() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..")
}

fn lire(relatif: &str) -> String {
    fs::read_to_string(racine().join(relatif)).unwrap_or_default()
}

fn parcourir(dossier: &Path, dans: &mut Vec<PathBuf>) {
    let Ok(entrees) = fs::read_dir(dossier) else {
        return;
    };
    for chemin in entrees.flatten().map(|e| e.path()) {
        let nom = chemin.file_name().unwrap_or_default().to_string_lossy();
        if !chemin.is_dir() {
            dans.push(chemin);
        } else if !nom.starts_with('.') && nom != "node_modules" && nom != "target" {
            parcourir(&chemin, dans);
        }
    }
}

/// Le nombre de lignes qui commencent par l'un de ces attributs.
fn attributs(dossier: &Path, prefixes: &[&str]) -> usize {
    let mut fichiers = Vec::new();
    parcourir(dossier, &mut fichiers);
    fichiers
        .iter()
        .filter(|f| f.extension().is_some_and(|e| e == "rs"))
        .filter_map(|f| fs::read_to_string(f).ok())
        .map(|t| compter(&t, prefixes))
        .sum()
}

fn compter(texte: &str, prefixes: &[&str]) -> usize {
    texte
        .lines()
        .map(str::trim_start)
        .filter(|l| prefixes.iter().any(|p| l.starts_with(p)))
        .count()
}

/// Les crates du dépôt, `backend/` excepté, qui portent au moins un test.
fn crates_annexes() -> Vec<String> {
    let mut fichiers = Vec::new();
    parcourir(&racine(), &mut fichiers);
    let mut crates: Vec<String> = fichiers
        .iter()
        .filter(|f| f.file_name().is_some_and(|n| n == "Cargo.toml"))
        .filter_map(|f| f.parent())
        .filter(|d| attributs(d, &["#[test]", "#[tokio::test", "#[actix_web::test"]) > 0)
        .filter_map(|d| d.strip_prefix(racine()).ok())
        .map(|d| d.to_string_lossy().replace('\\', "/"))
        .filter(|d| d != "backend")
        .collect();
    crates.sort();
    crates
}

/// Les lignes d'un workflow, commentaires retirés.
fn code(yaml: &str) -> Vec<&str> {
    yaml.lines()
        .filter(|l| !l.trim_start().starts_with('#'))
        .map(|l| l.split(" #").next().unwrap_or(l).trim())
        .collect()
}

fn est_jouee(annexe: &str, workflow: &str) -> bool {
    let manifeste = format!("--manifest-path {annexe}/Cargo.toml");
    code(workflow)
        .iter()
        .any(|l| l.contains("cargo test") && l.contains(&manifeste) && !l.contains("||"))
}

fn defauts(annexes: &[String], hors_ci: &[(&str, &str)], workflow: &str) -> Vec<String> {
    let mut trouves = Vec::new();
    for annexe in annexes {
        let exemptee = hors_ci.iter().any(|(e, _)| e == annexe);
        match (est_jouee(annexe, workflow), exemptee) {
            (false, false) => trouves.push(format!("{annexe} : aucun workflow ne joue sa suite")),
            (true, true) => trouves.push(format!("{annexe} : jouée, son exception est périmée")),
            _ => {}
        }
    }
    for (exemptee, raison) in hors_ci {
        if !annexes.iter().any(|a| a == exemptee) {
            trouves.push(format!("{exemptee} : exception sans crate"));
        }
        if raison.trim().is_empty() {
            trouves.push(format!("{exemptee} : exception sans raison"));
        }
    }
    trouves
}

fn joue_les_ignores(workflow: &str) -> bool {
    code(workflow)
        .iter()
        .any(|l| l.ends_with("cargo test --lib -- --ignored"))
}

/// @happy — chaque suite est jouée ou exemptée avec une raison.
#[test]
fn happy_chaque_suite_annexe_a_un_sort() {
    let ci = lire(".github/workflows/ci.yml");
    let trouves = defauts(&crates_annexes(), HORS_CI, &ci);
    assert!(trouves.is_empty(), "\n  - {}", trouves.join("\n  - "));

    let ignores = attributs(&racine().join("backend/src"), &["#[ignore"]);
    assert!(
        ignores == 0 || joue_les_ignores(&ci),
        "{ignores} tests #[ignore] dans backend/src, joués par rien"
    );
}

/// @negative — une suite orpheline, une exception vide ou périmée : rouge.
#[test]
fn negative_une_suite_orpheline_est_nommee() {
    let annexes = ["outils/a".to_string()];
    let joue = "run: cargo test --manifest-path outils/a/Cargo.toml";
    assert!(defauts(&annexes, &[], joue).is_empty());
    assert!(defauts(&annexes, &[("outils/a", "sans code")], "").is_empty());

    assert_eq!(defauts(&annexes, &[], "").len(), 1);
    assert_eq!(defauts(&annexes, &[("outils/a", " ")], "").len(), 1);
    assert_eq!(defauts(&annexes, &[("outils/a", "x")], joue).len(), 1);
    assert_eq!(defauts(&[], &[("outils/a", "x")], "").len(), 1);
}

/// @edge — commentaire, crate voisine, compilation seule, échec avalé.
#[test]
fn edge_seul_un_vrai_appel_compte() {
    for absent in [
        "# cargo test --manifest-path outils/a/Cargo.toml",
        "run: cargo build --manifest-path outils/a/Cargo.toml",
        "run: cargo test --manifest-path outils/ab/Cargo.toml",
        "run: cargo test --manifest-path outils/a/Cargo.toml || true",
    ] {
        assert!(!est_jouee("outils/a", absent), "{absent}");
    }
    assert!(!joue_les_ignores("# cargo test --lib -- --ignored"));
    assert!(!joue_les_ignores("cargo test --lib"));

    // Un attribut cité dans un texte n'est pas un test.
    let texte = "//! voir #[ignore]\n    #[ignore = \"base\"]\nlet x = \"#[ignore]\";";
    assert_eq!(compter(texte, &["#[ignore"]), 1);
}

/// @security — les refus du MCP restent joués, et aucun harnais ne se tait.
#[test]
fn security_les_refus_du_mcp_restent_joues() {
    let mcp = lire("backend/tests/e2e_mcp_sse.rs");
    let refus = mcp
        .lines()
        .filter(|l| l.contains("fn ") && l.contains("rejects_unauthenticated"))
        .count();
    assert!(refus >= 4, "les refus du MCP ne sont plus éprouvés");
    let ci = lire(".github/workflows/ci.yml");
    assert!(
        code(&ci).iter().any(|l| l.contains("--test e2e_mcp_sse")),
        "e2e_mcp_sse n'est plus joué"
    );
    assert_eq!(
        attributs(&racine().join("backend/tests"), &["#[ignore"]),
        0,
        "un harnais de backend/tests porte un #[ignore] que rien ne lève"
    );
}
