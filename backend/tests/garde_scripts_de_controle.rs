//! Un script de contrôle que rien ne lance ne protège rien (#983).
//!
//! `scripts/check-no-local-helpers.sh` est resté rouge quatre mois sans que
//! personne le sache : aucun portail ne l'exécutait. Trois témoins de scripts
//! étaient dans le même cas au 2026-12-23, dont celui des garde-fous d'agents.
//!
//! Ce cliquet exige que chaque `check-*.sh` de `scripts/`, chaque
//! `scripts/test-*.sh` et chaque `*.test.sh` du dépôt soit lancé par un gate
//! de `harness/` ou par un workflow. Une citation en commentaire ne compte pas.
//!
//! Il lit les fichiers, il ne sait pas si l'étape qui lance le script est
//! elle-même atteinte.

use std::fs;
use std::path::{Path, PathBuf};

/// Les scripts qui portent un nom de contrôle sans en être un.
const EXEMPTES: &[(&str, &str)] = &[(
    "scripts/check-dependencies.sh",
    "installe les outils du poste (make setup), ne juge pas le dépôt",
)];

fn racine() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..")
}

fn parcourir(dossier: &Path, dans: &mut Vec<PathBuf>) {
    let Ok(entrees) = fs::read_dir(dossier) else {
        return;
    };
    for chemin in entrees.flatten().map(|e| e.path()) {
        if chemin.is_dir() {
            parcourir(&chemin, dans);
        } else {
            dans.push(chemin);
        }
    }
}

fn est_un_controle(relatif: &str) -> bool {
    let nom = relatif.rsplit('/').next().unwrap_or(relatif);
    nom.ends_with(".test.sh")
        || (relatif.starts_with("scripts/")
            && nom.ends_with(".sh")
            && (nom.starts_with("check-") || nom.starts_with("test-")))
}

/// Les contrôles du dépôt, en chemins relatifs à la racine.
fn controles() -> Vec<String> {
    let mut fichiers = Vec::new();
    for dossier in ["scripts", "infrastructure", "harness"] {
        parcourir(&racine().join(dossier), &mut fichiers);
    }
    let mut noms: Vec<String> = fichiers
        .iter()
        .filter_map(|f| f.strip_prefix(racine()).ok())
        .map(|f| f.to_string_lossy().replace('\\', "/"))
        .filter(|f| est_un_controle(f))
        .collect();
    noms.sort();
    noms
}

/// Le texte des gates et des workflows.
fn portails() -> String {
    let mut fichiers = Vec::new();
    parcourir(&racine().join("harness"), &mut fichiers);
    parcourir(&racine().join(".github/workflows"), &mut fichiers);
    fichiers
        .iter()
        .filter(|f| f.extension().is_some_and(|e| e == "sh" || e == "yml"))
        .filter_map(|f| fs::read_to_string(f).ok())
        .collect::<Vec<_>>()
        .join("\n")
}

/// Vrai si une ligne de commande nomme ce script, chemin compris.
fn est_lance(script: &str, portails: &str) -> bool {
    portails
        .lines()
        .map(|l| l.split(" #").next().unwrap_or(l).trim_start())
        .filter(|l| !l.starts_with('#') && !l.starts_with("- name:") && !l.starts_with("name:"))
        .flat_map(|l| l.split_whitespace())
        .map(|mot| mot.trim_matches(|c| "\"';()&|".contains(c)))
        .any(|mot| mot.strip_prefix("./").unwrap_or(mot) == script)
}

fn orphelins(controles: &[String], portails: &str) -> Vec<String> {
    controles
        .iter()
        .filter(|c| !EXEMPTES.iter().any(|(e, _)| e == c))
        .filter(|c| !est_lance(c, portails))
        .cloned()
        .collect()
}

/// @happy : chaque contrôle du dépôt est lancé quelque part.
#[test]
fn happy_chaque_controle_est_lance() {
    let controles = controles();
    assert!(
        controles.len() >= 8,
        "seulement {} contrôles lus : le chemin ne correspond plus",
        controles.len()
    );
    let trouves = orphelins(&controles, &portails());
    assert!(
        trouves.is_empty(),
        "Aucun gate ni workflow ne lance :\n  {}\n\
         Ajoutez-les à `harness/statique.sh`.",
        trouves.join("\n  ")
    );
}

/// @negative : un contrôle que rien ne lance est nommé.
#[test]
fn negative_un_controle_orphelin_est_nomme() {
    let controles = vec![
        "scripts/check-a.sh".to_string(),
        "scripts/check-b.sh".into(),
    ];
    assert_eq!(
        orphelins(&controles, "bash scripts/check-a.sh"),
        ["scripts/check-b.sh"]
    );
    assert_eq!(orphelins(&controles, "").len(), 2);
}

/// @edge : commentaire, titre d'étape, nom voisin, formes d'appel.
#[test]
fn edge_seul_un_vrai_appel_compte() {
    let script = "scripts/check-a.sh";
    for absent in [
        "# bash scripts/check-a.sh",
        "      # voir scripts/check-a.sh",
        "echo ok # scripts/check-a.sh",
        "- name: scripts/check-a.sh",
        "bash scripts/check-a.sh.bak",
        "bash infrastructure/scripts/check-a.sh",
    ] {
        assert!(!est_lance(script, absent), "{absent}");
    }
    for present in [
        "run: ./scripts/check-a.sh",
        "bash \"scripts/check-a.sh\" --strict",
        "(scripts/check-a.sh)",
    ] {
        assert!(est_lance(script, present), "{present}");
    }
}

/// @security : aucune exemption sans raison, ni pour un script disparu ; la
/// garde des connexions écrites à la main n'est pas exemptée.
#[test]
fn security_les_exemptions_sont_justifiees() {
    for (script, raison) in EXEMPTES {
        assert!(raison.len() >= 20, "{script} : raison trop courte");
        assert!(racine().join(script).is_file(), "{script} n'existe plus");
    }
    assert!(!EXEMPTES.iter().any(|(e, _)| e.contains("local-helpers")));
}
