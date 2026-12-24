//! Cliquet — deux migrations ne peuvent pas porter la même version.
//!
//! Né d'un vrai dégât (#939) : `20260916000000_board_alerts.sql` et
//! `20260916000000_create_funds_and_link_call_for_funds.sql`, produits par
//! deux passes d'agent différentes, ont choisi le même horodatage.
//!
//! sqlx indexe `_sqlx_migrations` sur la **version**, c'est-à-dire le nombre
//! avant le premier `_`, et pas sur le nom du fichier. Deux fichiers au même
//! horodatage font donc échouer `migrate!` sur une base neuve avec un
//! `23505 duplicate key`. Conséquence : toute la suite d'intégration, toute
//! la BDD, et **tout déploiement partant d'une base vide**.
//!
//! Rien ne l'avait vu. Le compilateur ne lit pas les noms de fichiers, et les
//! gates d'intégration n'avaient pas retourné depuis la fusion. Ce test est
//! l'instrument qui manquait.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::PathBuf;

fn dossier_migrations() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("migrations")
}

/// (version, nom complet) pour chaque migration « montante ».
///
/// Les `.down.sql` sont écartés : ils accompagnent leur montante et portent
/// la même version par construction.
fn migrations_montantes() -> Vec<(String, String)> {
    let mut trouvees = Vec::new();
    for entree in fs::read_dir(dossier_migrations()).expect("dossier migrations lisible") {
        let nom = entree.expect("entrée lisible").file_name();
        let nom = nom.to_string_lossy().to_string();
        if !nom.ends_with(".sql") || nom.ends_with(".down.sql") {
            continue;
        }
        let version = match nom.split_once('_') {
            Some((v, _)) => v.to_string(),
            // Un fichier sans `_` n'a pas de version lisible : c'est une
            // anomalie, et la signaler vaut mieux que l'ignorer.
            None => panic!("Migration sans version lisible : {nom}"),
        };
        assert!(
            version.chars().all(|c| c.is_ascii_digit()),
            "La version de {nom} n'est pas numérique : « {version} ». \
             sqlx la lit comme un entier ; un préfixe non numérique ne sera \
             pas ordonné comme vous le croyez."
        );
        trouvees.push((version, nom));
    }
    trouvees
}

#[test]
fn security_deux_migrations_ne_partagent_jamais_une_version() {
    let mut par_version: BTreeMap<String, Vec<String>> = BTreeMap::new();
    for (version, nom) in migrations_montantes() {
        par_version.entry(version).or_default().push(nom);
    }

    let collisions: Vec<String> = par_version
        .iter()
        .filter(|(_, noms)| noms.len() > 1)
        .map(|(version, noms)| {
            let mut noms = noms.clone();
            noms.sort();
            format!("  {version} → {}", noms.join(", "))
        })
        .collect();

    assert!(
        collisions.is_empty(),
        "Deux migrations partagent une version. sqlx indexe `_sqlx_migrations` \
         sur la version, pas sur le nom : sur une base neuve, `migrate!` \
         échouera en 23505 et AUCUNE migration ne passera.\n\n{}\n\n\
         Renumérotez celle qui n'a JAMAIS été appliquée, en vérifiant d'abord \
         ce que les bases enregistrent réellement :\n  \
         SELECT version, description FROM _sqlx_migrations ORDER BY version;\n\
         Déplacer une version déjà appliquée l'orphelinerait, ce qui casse \
         autrement. Cf. #939.",
        collisions.join("\n")
    );
}

/// Les migrations sans `.down.sql`, une par une.
///
/// Un simple nombre laissait passer un échange : écrire le retour d'une
/// ancienne donnait le droit d'en ajouter une sans retour. Une base en service
/// n'a rien à faire des anciennes ; c'est la nouvelle qu'il faut savoir défaire.
/// `harness/migrations.sh` joue ensuite les retours qui existent.
const SANS_RETOUR: &str = include_str!("migrations_sans_retour.txt");

/// Ce qui cloche entre la liste et le dossier, en deux sens.
fn ecarts(sans_retour: &BTreeSet<String>, liste: &str) -> Vec<String> {
    let admises: BTreeSet<String> = liste
        .lines()
        .map(str::trim)
        .filter(|ligne| !ligne.is_empty() && !ligne.starts_with('#'))
        .map(str::to_string)
        .collect();
    let nouvelles = sans_retour
        .difference(&admises)
        .map(|nom| format!("{nom} : écrivez son `.down.sql`, n'allongez pas la liste"));
    let perimees = admises
        .difference(sans_retour)
        .map(|nom| format!("{nom} : a son retour ou n'existe plus, retirez la ligne"));
    nouvelles.chain(perimees).collect()
}

fn sans_retour() -> BTreeSet<String> {
    migrations_montantes()
        .into_iter()
        .map(|(_, nom)| nom)
        .filter(|nom| {
            !dossier_migrations()
                .join(nom.replace(".sql", ".down.sql"))
                .exists()
        })
        .collect()
}

#[test]
fn happy_les_migrations_sans_retour_sont_celles_de_la_liste() {
    let ecarts = ecarts(&sans_retour(), SANS_RETOUR);
    assert!(ecarts.is_empty(), "\n  {}", ecarts.join("\n  "));
}

#[test]
fn negative_une_nouvelle_migration_sans_retour_est_refusee() {
    let mut avec_une_de_plus = sans_retour();
    avec_une_de_plus.insert("29990101000000_sans_retour.sql".to_string());
    // Même en compensant par le retour d'une ancienne : le nombre ne bouge pas.
    let ancienne = avec_une_de_plus.pop_first().expect("une ancienne");

    let ecarts = ecarts(&avec_une_de_plus, SANS_RETOUR);
    assert_eq!(ecarts.len(), 2, "{ecarts:?}");
    assert!(ecarts[0].starts_with("29990101000000_sans_retour.sql"));
    assert!(ecarts[1].starts_with(&ancienne));
}

/// La dette relevée le 2026-12-24. Allonger la liste se voit ici aussi.
#[test]
fn edge_la_liste_ne_fait_que_raccourcir() {
    let lignes = SANS_RETOUR.lines().filter(|l| !l.starts_with('#')).count();
    assert!(lignes <= 93, "{lignes} lignes, contre 93 au 2026-12-24");
}

#[test]
fn le_cliquet_lit_bien_quelque_chose() {
    // Un cliquet qui ne lit rien passe au vert pour de mauvaises raisons.
    let trouvees = migrations_montantes();
    assert!(
        trouvees.len() > 30,
        "Seulement {} migrations trouvées — le dossier a-t-il bougé ?",
        trouvees.len()
    );
}
