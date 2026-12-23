//! Cliquet : un harnais de test qui n'est cité nulle part ne s'exécute jamais.
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! `ci.yml` n'appelle pas `cargo test --tests`. Il énumère ses cibles **par
//! nom**, en cinq blocs :
//!
//! ```yaml
//! cargo test --no-fail-fast \
//!   --test e2e_security_incidents --test e2e_resolutions \
//!   --test e2e_meetings ...
//! ```
//!
//! Un fichier ajouté dans `tests/` et absent de ces listes compile, passe en
//! local, et **ne tourne jamais**. La CI reste verte : elle n'a rien vu.
//!
//! ── Ce que cela avait déjà coûté ──────────────────────────────────────────
//!
//! Mesuré le 2026-09-11 : 92 cibles, 90 citées, **deux jamais exécutées**.
//!
//! L'une venait d'être écrite. L'autre est
//! `e2e_cloisonnement_inter_organisations` — les trois tests sur lesquels le
//! WBS s'appuie pour déclarer la dette de cloisonnement résorbée : « un test
//! end-to-end prouve qu'aucune donnée ne traverse d'une organisation à
//! l'autre ». Il passe. Il n'avait jamais tourné en CI.
//!
//! C'est le motif dominant de ce dépôt appliqué aux tests eux-mêmes : une
//! capacité écrite, correcte, et inatteignable.
//!
//! ── Pourquoi une liste, et pourquoi on la garde plutôt que la supprimer ───
//!
//! Les blocs existent pour paralléliser : les harnais e2e montent chacun une
//! base en conteneur, et les répartir tient la durée de la CI sous contrôle.
//! Remplacer le tout par `--tests` sérialiserait 92 harnais.
//!
//! La liste a donc une raison d'être. Ce qui n'en avait pas, c'est qu'elle
//! soit tenue de mémoire.

use std::collections::BTreeSet;
use std::fs;
use std::path::{Path, PathBuf};

fn racine_du_depot() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent()
        .expect("le dépôt est le parent de backend/")
        .to_path_buf()
}

/// Les cibles : un fichier `backend/tests/*.rs`, ou un `[[test]]` du manifeste.
///
/// ── Les deux sources sont nécessaires (TST-07) ────────────────────────────
///
/// Un `[[test]]` peut désigner son fichier par `path`, ailleurs que
/// directement sous `tests/`. Au 2026-12-23, quatre harnais le faisaient, et
/// cette garde ne les voyait pas : 29 tests jamais joués, dont celui de
/// l'isolation entre cabinets.
fn cibles() -> BTreeSet<String> {
    let racine = Path::new(env!("CARGO_MANIFEST_DIR"));
    let manifeste = fs::read_to_string(racine.join("Cargo.toml"))
        .expect("backend/Cargo.toml doit être lisible");
    let mut toutes = cibles_declarees(&manifeste);
    toutes.extend(
        fs::read_dir(racine.join("tests"))
            .expect("backend/tests doit être lisible")
            .filter_map(|e| e.ok())
            .filter(|e| e.path().extension().is_some_and(|x| x == "rs"))
            .filter_map(|e| {
                e.path()
                    .file_stem()
                    .and_then(|s| s.to_str())
                    .map(str::to_string)
            }),
    );
    toutes
}

/// Le `name` de chaque table `[[test]]` d'un manifeste Cargo.
fn cibles_declarees(manifeste: &str) -> BTreeSet<String> {
    let mut dans_test = false;
    let mut noms = BTreeSet::new();
    for ligne in manifeste.lines().map(str::trim) {
        if ligne.starts_with('[') {
            dans_test = ligne.starts_with("[[test]]");
            continue;
        }
        let Some((cle, valeur)) = ligne.split_once('=') else {
            continue;
        };
        if dans_test && cle.trim() == "name" {
            if let Some(nom) = valeur.split(['"', '\'']).nth(1) {
                noms.insert(nom.to_string());
            }
        }
    }
    noms
}

/// Les cibles citées par un `--test <nom>` dans un texte de workflow.
///
/// Un nom cité en commentaire ne lance rien : il ne compte pas.
fn citees_dans(texte: &str) -> BTreeSet<String> {
    let code: String = texte
        .lines()
        .filter(|l| !l.trim_start().starts_with('#'))
        .map(|l| l.split(" #").next().unwrap_or(l))
        .collect::<Vec<_>>()
        .join("\n");
    code.split("--test ")
        .skip(1)
        .filter_map(|morceau| morceau.split_whitespace().next())
        .filter(|nom| {
            nom.chars()
                .all(|c| c.is_ascii_lowercase() || c.is_ascii_digit() || c == '_')
        })
        .map(str::to_string)
        .collect()
}

/// Les cibles citées par un `--test <nom>` dans les workflows.
fn citees() -> BTreeSet<String> {
    let workflows = racine_du_depot().join(".github/workflows");
    let mut vues = BTreeSet::new();
    for entree in fs::read_dir(&workflows).expect(".github/workflows doit être lisible") {
        let chemin = entree.expect("entrée lisible").path();
        if chemin.extension().is_none_or(|x| x != "yml") {
            continue;
        }
        vues.extend(citees_dans(
            &fs::read_to_string(&chemin).expect("workflow lisible"),
        ));
    }
    vues
}

/// Les cibles qu'aucune commande ne lance.
fn jamais_lancees(cibles: &BTreeSet<String>, citees: &BTreeSet<String>) -> Vec<String> {
    cibles.difference(citees).cloned().collect()
}

#[test]
fn le_cliquet_lit_bien_des_cibles_et_des_citations() {
    // Vérification d'aveuglement. Si la lecture du dossier ou des workflows
    // cesse de correspondre — répertoire déplacé, extension changée — la règle
    // suivante devient vraie sur deux ensembles vides.
    let cibles = cibles();
    let citees = citees();
    assert!(
        cibles.len() > 50,
        "Seulement {} cibles lues dans backend/tests/. Le chemin ne correspond \
         plus : un vert obtenu sur zéro cible ne dit rien.",
        cibles.len()
    );
    assert!(
        citees.len() > 50,
        "Seulement {} cibles citées dans les workflows. Le motif `--test <nom>` \
         ne correspond plus.",
        citees.len()
    );
}

#[test]
fn chaque_harnais_est_execute_quelque_part() {
    let jamais = jamais_lancees(&cibles(), &citees());

    assert!(
        jamais.is_empty(),
        "Ces harnais ne sont cités par AUCUN workflow, donc ne s'exécutent \
         jamais :\n  {}\n\n\
         Ils compilent, ils passent en local, et la CI reste verte sans les \
         avoir vus. Ajoutez-les à un bloc `cargo test --no-fail-fast --test …` \
         de `.github/workflows/ci.yml`, en choisissant celui dont la durée \
         supporte un harnais de plus.",
        jamais.join("\n  ")
    );
}

/// Les cibles citées par un `--test <nom>` dans UN workflow précis.
///
/// ── Pourquoi « cité quelque part » ne suffit pas (#956) ───────────────────
///
/// La règle ci-dessus lit **tous** les `.yml` et demande que chaque harnais
/// soit cité par au moins un. C'était la bonne règle pour le défaut qu'elle
/// visait : un fichier ajouté dans `tests/` et oublié partout.
///
/// Elle est aveugle à un défaut voisin et plus coûteux. `ci.yml` **ne tourne
/// pas** sur `feature/dev` — son filtre l'exclut explicitement, parce qu'il
/// prend 95 minutes et que le VPS déploie en continu. Or `feature/dev` est la
/// branche déployée. Un cliquet cité seulement par `ci.yml` est donc vert au
/// sens de la règle ci-dessus, et **ne freine rien sur le seul chemin qui
/// mène en production**.
///
/// Mesuré le 2026-09-18 : 23 harnais `garde_*`, 23 cités par `ci.yml`, **18**
/// cités par le barrage. Les cinq absents comprenaient `garde_identite_jetee`,
/// celui qui plafonne à quatre les routes jetant leur identité — donc celui
/// qui empêche le retour des dix-huit de #882.
///
/// ── Pourquoi seulement les `garde_*` ──────────────────────────────────────
///
/// Les harnais `e2e_*` montent chacun une base en conteneur. Les exiger ici
/// ferait du barrage une seconde CI complète, et le barrage existe justement
/// pour être court. Les gardes, elles, sont **statiques** : elles lisent des
/// sources, des migrations et des `.feature`, sans base. Leur coût est celui
/// de la compilation des harnais, pas de leur exécution — quelques secondes
/// pour les vingt-trois.
fn citees_par(fichier: &str) -> BTreeSet<String> {
    let chemin = racine_du_depot().join(".github/workflows").join(fichier);
    let texte =
        fs::read_to_string(&chemin).unwrap_or_else(|e| panic!("{fichier} doit être lisible : {e}"));
    citees_dans(&texte)
}

const PORTAIL_DEPLOIEMENT: &str = "vps-feature-dev.yml";

#[test]
fn security_chaque_garde_tourne_sur_la_branche_deployee() {
    let gardes: BTreeSet<String> = cibles()
        .into_iter()
        .filter(|c| c.starts_with("garde_"))
        .collect();
    let citees = citees_par(PORTAIL_DEPLOIEMENT);
    let absentes: Vec<String> = gardes.difference(&citees).cloned().collect();

    assert!(
        absentes.is_empty(),
        "Ces gardes ne sont pas citées par {PORTAIL_DEPLOIEMENT}, donc elles \
         ne s'exécutent JAMAIS sur la branche que le VPS déploie :\n  {}\n\n\
         Être citée par `ci.yml` ne suffit pas : `ci.yml` exclut explicitement \
         `feature/dev`. Un cliquet qui ne tourne pas sur le chemin de la \
         production ne freine rien, il décore.\n\n\
         Les gardes sont statiques et coûtent quelques secondes : ajoutez-les \
         au bloc `cargo test --no-fail-fast --test …` du barrage.",
        absentes.join("\n  ")
    );
}

#[test]
fn le_cliquet_du_portail_lit_bien_quelque_chose() {
    // Même garde-fou que plus haut : un nom de fichier qui change rendrait la
    // règle vraie sur un ensemble vide.
    let citees = citees_par(PORTAIL_DEPLOIEMENT);
    assert!(
        citees.len() > 15,
        "Seulement {} cibles citées par {PORTAIL_DEPLOIEMENT}. Le fichier a dû \
         être renommé, ou le motif `--test <nom>` ne correspond plus.",
        citees.len()
    );
}

const MANIFESTE: &str = r#"
[package]
name = "koprogo-api"

[[bench]]
name = "mesure"

[[test]]
name = "a_la_racine"
harness = false

[[test]]
name = "range_ailleurs"
path = "tests/integration/range_ailleurs.rs"

[profile.release]
name = "pas_une_cible"
"#;

/// @negative — une cible du manifeste qu'aucun workflow ne lance est nommée.
#[test]
fn negative_une_cible_declaree_mais_absente_est_nommee() {
    let citees = citees_dans("run: cargo test --test a_la_racine");
    assert_eq!(
        jamais_lancees(&cibles_declarees(MANIFESTE), &citees),
        ["range_ailleurs"]
    );
}

/// @edge — une cible à chemin est lue, un banc de mesure ou un profil non ; un
/// nom en commentaire ne vaut pas une exécution.
#[test]
fn edge_les_cibles_a_chemin_et_les_commentaires_sont_distingues() {
    assert_eq!(
        cibles_declarees(MANIFESTE).into_iter().collect::<Vec<_>>(),
        ["a_la_racine", "range_ailleurs"]
    );
    for muet in [
        "# cargo test --test range_ailleurs",
        "run: echo rien # --test range_ailleurs",
        "run: cargo test --tests",
    ] {
        assert!(citees_dans(muet).is_empty(), "{muet}");
    }
    let replie = "cargo test \\\n  --test a_la_racine --test range_ailleurs";
    assert_eq!(citees_dans(replie).len(), 2);
}

/// @security — l'isolation entre cabinets se joue avec la suite d'intégration.
#[test]
fn security_l_isolation_entre_cabinets_est_jouee() {
    let citees = citees_par("ci.yml");
    for harnais in ["acp_integration", "e2e_cloisonnement_inter_organisations"] {
        assert!(citees.contains(harnais), "{harnais} n'est pas joué en CI");
    }
}
