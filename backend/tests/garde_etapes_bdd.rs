//! Cliquet : un scénario BDD dont une étape manque est rouge (TST-03).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! cucumber range une étape sans définition parmi les étapes *sautées*, et un
//! saut ne fait pas échouer la suite. Mesuré le 2026-12-24 dans le run
//! 51470260766, vert : 31 scénarios sautés, dont quatre de cloisonnement entre
//! organisations et neuf de convocation d'assemblée.
//!
//! ── Ce que ce cliquet exige ───────────────────────────────────────────────
//!
//! Chaque harnais appelle `fail_on_skipped()`. La seule tolérance que cucumber
//! connaisse alors est l'étiquette `@allow.skipped`. Elle se pose sur un
//! scénario, avec le lot qui l'écrira (`@REL-xx`), jamais sur une feature
//! entière ni sur un scénario `@security`. Leur nombre est un plafond exact.
//!
//! ── Ce qu'il ne vérifie pas ───────────────────────────────────────────────
//!
//! Qu'une étape définie affirme quelque chose : c'est TST-04.

use std::fs;
use std::path::PathBuf;

/// Scénarios encore sans étapes. **Ne doit que baisser** : 31 au 2026-12-24
/// avant TST-03, qui en a rétabli quatorze.
const DETTE: usize = 17;

fn fichiers(dossier: &str, prefixe: &str, extension: &str) -> Vec<(String, String)> {
    let chemin = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join(dossier);
    let mut trouves: Vec<_> = fs::read_dir(&chemin)
        .into_iter()
        .flatten()
        .flatten()
        .map(|e| e.path())
        .filter(|p| p.extension().is_some_and(|e| e == extension))
        .map(|p| {
            let nom = p.file_name().unwrap_or_default().to_string_lossy();
            (nom.to_string(), fs::read_to_string(&p).unwrap_or_default())
        })
        .filter(|(nom, _)| nom.starts_with(prefixe))
        .collect();
    trouves.sort();
    trouves
}

/// Le code sans blancs ni lignes de commentaire.
fn compact(source: &str) -> String {
    source
        .lines()
        .filter(|l| !l.trim_start().starts_with("//"))
        .flat_map(str::split_whitespace)
        .collect()
}

/// Ce harnais laisse-t-il passer une étape sans définition ?
fn tolerant(source: &str) -> bool {
    let code = compact(source);
    let suites = code.matches("::cucumber()").count();
    suites == 0
        || suites != code.matches("::cucumber().fail_on_skipped()").count()
        || code.contains("fail_on_skipped_with")
}

/// Le nombre de scénarios tolérés, et les étiquettes mal posées.
fn dette(feature: &str) -> (usize, Vec<String>) {
    let mut compte = 0;
    let mut defauts = Vec::new();
    let mut etiquettes: Vec<&str> = Vec::new();
    for ligne in feature.lines().map(str::trim) {
        if ligne.starts_with('@') {
            let utiles = ligne.split(" #").next().unwrap_or(ligne);
            etiquettes.extend(utiles.split_whitespace());
            continue;
        }
        if ligne.is_empty() || ligne.starts_with('#') {
            continue;
        }
        let tenues = std::mem::take(&mut etiquettes);
        if !tenues.contains(&"@allow.skipped") {
            continue;
        }
        compte += 1;
        if !ligne.starts_with("Scenario") {
            defauts.push(format!(
                "« {ligne} » : la tolérance couvre plus d'un scénario"
            ));
        }
        if tenues.contains(&"@security") {
            defauts.push(format!(
                "« {ligne} » : un scénario @security ne se saute pas"
            ));
        }
        if !tenues.iter().any(|e| e.starts_with("@REL-")) {
            defauts.push(format!("« {ligne} » : le lot qui l'écrira n'est pas nommé"));
        }
    }
    (compte, defauts)
}

/// @happy — chaque harnais refuse une étape absente.
#[test]
fn happy_chaque_harnais_refuse_une_etape_absente() {
    let harnais = fichiers("tests", "bdd", "rs");
    assert!(harnais.len() > 10, "les harnais BDD ne sont plus lus");
    let tolerants: Vec<_> = harnais
        .iter()
        .filter(|(_, source)| tolerant(source))
        .map(|(nom, _)| nom)
        .collect();
    assert!(
        tolerants.is_empty(),
        "sans fail_on_skipped(), une étape absente passe pour verte : {tolerants:?}"
    );
}

/// @edge — la dette déclarée ne peut que baisser.
#[test]
fn edge_la_dette_est_egale_a_son_plafond() {
    let mut total = 0;
    let mut defauts = Vec::new();
    for (nom, source) in fichiers("tests/features", "", "feature") {
        let (compte, mal_posees) = dette(&source);
        total += compte;
        defauts.extend(mal_posees.into_iter().map(|d| format!("{nom} : {d}")));
    }
    assert!(defauts.is_empty(), "\n  - {}", defauts.join("\n  - "));
    assert_eq!(
        total, DETTE,
        "écrivez les étapes au lieu d'étiqueter ; si la dette a baissé, abaissez DETTE"
    );
}

/// @negative — un harnais tolérant est reconnu, quelle que soit sa mise en page.
#[test]
fn negative_un_harnais_tolerant_est_reconnu() {
    assert!(!tolerant(
        "W::cucumber()\n    .fail_on_skipped()\n    .run(f)"
    ));
    assert!(tolerant("W::cucumber().run(f)"));
    assert!(tolerant(
        "W::cucumber()\n    // .fail_on_skipped()\n    .run(f)"
    ));
    assert!(tolerant(
        "W::cucumber().fail_on_skipped_with(|_, _, _| false)"
    ));
    assert!(tolerant(
        "W::cucumber().fail_on_skipped(); X::cucumber().run(f)"
    ));
    assert!(tolerant("fn main() {}"));
}

/// @security — ni une feature entière, ni un scénario @security, ni un saut
/// sans lot.
#[test]
fn security_la_tolerance_ne_s_etend_pas() {
    assert_eq!(dette("@allow.skipped @REL-17\nScenario: a").1.len(), 0);
    assert_eq!(dette("@allow.skipped @REL-17\nFeature: a").1.len(), 1);
    assert_eq!(dette("@allow.skipped\nScenario: a").1.len(), 1);
    let sur_deux_lignes = "@security\n@allow.skipped @REL-17\nScenario: a";
    assert_eq!(dette(sur_deux_lignes).1.len(), 1);
    // L'étiquette d'un scénario ne déborde pas sur le suivant.
    assert_eq!(
        dette("@allow.skipped @REL-17\nScenario: a\nScenario: b").0,
        1
    );
}
