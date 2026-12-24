//! Un test affirme quelque chose, et une seule chose (#1173, TST-06).
//!
//! Vingt-trois tests d'API n'avaient aucune assertion : ils appelaient des
//! routes disparues et passaient. Trente-neuf autres acceptaient deux statuts,
//! souvent un succès OU un refus. Un tel test ne peut pas échouer : il compte
//! dans le total et ne protège rien.
//!
//! Deux règles, zéro toléré :
//! 1. tout `#[test]` atteint une assertion, directement ou par une aide du
//!    même fichier ;
//! 2. aucun test ne réunit deux statuts HTTP par un « ou ».
//!
//! Exception : `matches!(statut, 403 | 404)`. Refuser l'accès en disant
//! « interdit » ou « introuvable » est le même verdict, et aucun des deux
//! n'est un succès. Seuls 401, 403, 404 et 405 s'y réunissent, et seulement
//! sous cette forme.
//!
//! Limite connue : une aide nommée (`est_un_refus` du harnais de
//! cloisonnement) n'est pas suivie.

use std::collections::{HashMap, HashSet};
use std::fs;
use std::path::{Path, PathBuf};

/// Les statuts qui disent tous « vous n'y avez pas accès ».
const REFUS_D_ACCES: [&str; 4] = ["401", "403", "404", "405"];

struct Fonction {
    nom: String,
    ligne: usize,
    est_un_test: bool,
    doit_paniquer: bool,
    corps: String,
}

/// Retire commentaires et contenu des chaînes : une assertion citée dans un
/// message n'en est pas une. Les sauts de ligne restent, pour numéroter.
fn code_seul(source: &str) -> String {
    let c: Vec<char> = source.chars().collect();
    let mut sortie = String::with_capacity(source.len());
    let mut i = 0;
    while i < c.len() {
        if c[i] == '/' && c.get(i + 1) == Some(&'/') {
            while i < c.len() && c[i] != '\n' {
                i += 1;
            }
            continue;
        }
        // Chaîne brute r"…" ou r#"…"#.
        if c[i] == 'r' && !i.checked_sub(1).is_some_and(|p| est_de_mot(c[p])) {
            let dieses = c[i + 1..].iter().take_while(|&&x| x == '#').count();
            if c.get(i + 1 + dieses) == Some(&'"') {
                i += 2 + dieses;
                while i < c.len() {
                    if c[i] == '"'
                        && c[i + 1..]
                            .iter()
                            .take(dieses)
                            .filter(|&&x| x == '#')
                            .count()
                            == dieses
                    {
                        break;
                    }
                    if c[i] == '\n' {
                        sortie.push('\n');
                    }
                    i += 1;
                }
                i += 1 + dieses;
                sortie.push_str("\"\"");
                continue;
            }
        }
        if c[i] == '\'' && (c.get(i + 1) == Some(&'\\') || c.get(i + 2) == Some(&'\'')) {
            i += if c.get(i + 1) == Some(&'\\') { 3 } else { 2 };
            while i < c.len() && c[i] != '\'' {
                i += 1;
            }
            i += 1;
            sortie.push_str("' '");
            continue;
        }
        if c[i] == '"' {
            i += 1;
            while i < c.len() && c[i] != '"' {
                if c[i] == '\n' {
                    sortie.push('\n');
                }
                if c[i] == '\\' {
                    i += 1;
                    if c.get(i) == Some(&'\n') {
                        sortie.push('\n');
                    }
                }
                i += 1;
            }
            i += 1;
            sortie.push_str("\"\"");
            continue;
        }
        sortie.push(c[i]);
        i += 1;
    }
    sortie
}

fn est_de_mot(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

/// `pub async fn nom(` rend `nom`.
fn nom_de_fonction(ligne: &str) -> Option<&str> {
    let mut reste = ligne.trim_start();
    for prefixe in ["pub ", "async "] {
        reste = reste.strip_prefix(prefixe).unwrap_or(reste);
    }
    let reste = reste.strip_prefix("fn ")?;
    let fin = reste.find(|c| !est_de_mot(c))?;
    Some(&reste[..fin])
}

fn fonctions(source: &str) -> Vec<Fonction> {
    let code = code_seul(source);
    let lignes: Vec<&str> = code.lines().collect();
    let mut sortie = Vec::new();
    for (i, ligne) in lignes.iter().enumerate() {
        let Some(nom) = nom_de_fonction(ligne) else {
            continue;
        };
        // Le dépôt est formaté : l'accolade fermante est au même retrait.
        let retrait = &ligne[..ligne.len() - ligne.trim_start().len()];
        let fermeture = format!("{retrait}}}");
        let fin = (i..lignes.len())
            .find(|&j| lignes[j] == fermeture)
            .unwrap_or(i);
        let attributs: Vec<&str> = lignes[..i]
            .iter()
            .rev()
            .map(|l| l.trim())
            .take_while(|l| l.starts_with("#[") || l.is_empty())
            .collect();
        sortie.push(Fonction {
            nom: nom.to_string(),
            ligne: i + 1,
            est_un_test: attributs
                .iter()
                .any(|a| a.starts_with("#[test") || a.contains("::test")),
            doit_paniquer: attributs.iter().any(|a| a.contains("should_panic")),
            corps: lignes[i..=fin].join("\n"),
        });
    }
    sortie
}

/// Les fonctions du même fichier appelées par `corps`.
fn appels(corps: &str) -> HashSet<&str> {
    corps
        .split(|c| !est_de_mot(c) && c != '(')
        .filter_map(|mot| mot.split_once('(').map(|(nom, _)| nom))
        .filter(|nom| !nom.is_empty())
        .collect()
}

fn affirme<'a>(
    f: &'a Fonction,
    par_nom: &HashMap<&str, &'a Fonction>,
    vus: &mut HashSet<&'a str>,
) -> bool {
    if !vus.insert(&f.nom) {
        return false;
    }
    if ["assert!", "assert_eq!", "assert_ne!", "panic!"]
        .iter()
        .any(|m| f.corps.contains(m))
    {
        return true;
    }
    appels(&f.corps)
        .into_iter()
        .filter_map(|nom| par_nom.get(nom).copied())
        .any(|appelee| affirme(appelee, par_nom, vus))
}

/// `texte` porte-t-il un statut HTTP écrit en chiffres, de 200 à 599 ?
fn porte_un_statut_en_chiffres(texte: &str) -> bool {
    texte
        .split(|c| !est_de_mot(c))
        .filter_map(|mot| mot.parse::<u16>().ok())
        .any(|n| (200..600).contains(&n))
}

/// Une alternative « ou » entre deux statuts, dans une même instruction.
fn accepte_deux_statuts(corps: &str) -> bool {
    corps.split([';', '{', '}']).any(|instruction| {
        let compact: String = instruction.split_whitespace().collect();
        let est_un_statut = |terme: &str| {
            ["is_success()", "is_client_error()", "is_server_error()"]
                .iter()
                .any(|m| terme.contains(m))
                || terme.contains("==StatusCode::")
                || terme.split_once("==").is_some_and(|(_, droite)| {
                    porte_un_statut_en_chiffres(&droite[..droite.len().min(4)])
                })
        };
        if compact.split("||").filter(|t| est_un_statut(t)).count() >= 2 {
            return true;
        }
        // `matches!(statut, 200 | 404)`
        if let Some((_, motif)) = compact.split_once("matches!(") {
            let motif = motif.split(')').next().unwrap_or_default();
            let statuts: Vec<&str> = motif
                .split(['|', ','])
                .filter(|t| porte_un_statut_en_chiffres(t))
                .collect();
            if statuts.len() >= 2 && !statuts.iter().all(|s| REFUS_D_ACCES.contains(s)) {
                return true;
            }
        }
        // `[200, 404].contains(&statut)`
        compact
            .split_once("].contains(&")
            .is_some_and(|(avant, _)| {
                avant.rsplit('[').next().is_some_and(|liste| {
                    liste
                        .split(',')
                        .filter(|t| porte_un_statut_en_chiffres(t))
                        .count()
                        >= 2
                })
            })
    })
}

/// Les fautes d'un fichier : (ligne, test, motif).
fn fautes(source: &str) -> Vec<(usize, String, &'static str)> {
    let toutes = fonctions(source);
    let par_nom: HashMap<&str, &Fonction> = toutes.iter().map(|f| (f.nom.as_str(), f)).collect();
    let mut sortie = Vec::new();
    for f in toutes.iter().filter(|f| f.est_un_test) {
        if !f.doit_paniquer && !affirme(f, &par_nom, &mut HashSet::new()) {
            sortie.push((f.ligne, f.nom.clone(), "n'affirme rien"));
        }
        if accepte_deux_statuts(&f.corps) {
            sortie.push((f.ligne, f.nom.clone(), "accepte deux statuts"));
        }
    }
    sortie
}

/// Les harnais d'intégration, hors BDD (étapes, voir `garde_etapes_then`) et
/// hors gardes, dont les exemples portent les fautes qu'elles cherchent.
fn harnais() -> Vec<PathBuf> {
    let racine = Path::new(env!("CARGO_MANIFEST_DIR")).join("tests");
    let mut dossiers = vec![racine];
    let mut sortie = Vec::new();
    while let Some(dossier) = dossiers.pop() {
        for entree in fs::read_dir(&dossier).expect("lire tests/") {
            let chemin = entree.expect("entrée de tests/").path();
            let nom = chemin
                .file_name()
                .and_then(|n| n.to_str())
                .unwrap_or_default();
            if chemin.is_dir() {
                dossiers.push(chemin);
            } else if nom.ends_with(".rs") && !nom.starts_with("bdd") && !nom.starts_with("garde_")
            {
                sortie.push(chemin);
            }
        }
    }
    sortie.sort();
    sortie
}

#[test]
fn happy_chaque_test_affirme_un_seul_statut() {
    let mut constats = Vec::new();
    let mut tests = 0;
    for chemin in harnais() {
        let source = fs::read_to_string(&chemin).expect("lire un harnais");
        tests += fonctions(&source).iter().filter(|f| f.est_un_test).count();
        for (ligne, nom, motif) in fautes(&source) {
            constats.push(format!("  {}:{ligne} {nom} {motif}", chemin.display()));
        }
    }
    assert!(
        tests > 500,
        "{tests} tests lus : la garde ne voit plus rien"
    );
    assert!(
        constats.is_empty(),
        "{} test(s) ne prouvent rien :\n{}\n\nLisez le statut exact dans le \
         handler, puis relisez l'état après l'appel.",
        constats.len(),
        constats.join("\n")
    );
}

#[test]
fn negative_un_test_sans_assertion_est_vu() {
    let source =
        "#[test]\nfn muet() {\n    // assert!(vrai);\n    appeler(\"assert!(vrai)\");\n}\n";
    assert_eq!(fautes(source), [(2, "muet".to_string(), "n'affirme rien")]);
}

#[test]
fn negative_deux_statuts_sont_vus() {
    for condition in [
        "assert!(s == 200 || s == 404, \"m\")",
        "assert!(r.status() == 204\n        || r.status() == 200)",
        "assert!(r.status().is_success() || r.status().is_client_error())",
        "assert!(s == StatusCode::OK || s == StatusCode::CONFLICT)",
        "assert!(matches!(s, 200 | 404))",
        "assert!(matches!(s, 400 | 403))",
        "assert!([200, 404].contains(&s))",
        "let ok = s == 200 || s == 201;\n    assert!(ok)",
    ] {
        let source = format!("#[actix_web::test]\nasync fn vague() {{\n    {condition};\n}}\n");
        assert_eq!(
            fautes(&source),
            [(2, "vague".to_string(), "accepte deux statuts")],
            "{condition}"
        );
    }
}

#[test]
fn edge_une_aide_du_fichier_porte_l_assertion() {
    let source = "fn verifier(x: u8) {\n    assert_eq!(x, 1);\n}\n\n#[test]\nfn delegue() {\n    verifier(1);\n}\n";
    assert_eq!(fautes(source), []);
    // Une panique attendue est une affirmation.
    let source = "#[test]\n#[should_panic(expected = \"x\")]\nfn panique() {\n    faire();\n}\n";
    assert_eq!(fautes(source), []);
    // « Interdit » ou « introuvable » : le même refus.
    let source = "#[test]\nfn refuse() {\n    assert!(matches!(statut, 403 | 404), \"m\");\n}\n";
    assert_eq!(fautes(source), []);
    // Deux conditions qui ne sont pas des statuts restent permises.
    let source = "#[test]\nfn alternatif() {\n    assert!(solde == 12 || solde.is_none());\n}\n";
    assert_eq!(fautes(source), []);
}
