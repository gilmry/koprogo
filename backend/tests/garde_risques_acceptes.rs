//! Cliquet : un risque accepté l'est pour une raison encore vraie (EXP-10).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! `cargo audit` se tait sur les avis listés dans `.cargo/audit.toml`. Rien
//! ne relisait la raison de ce silence. Au 2026-12-23 :
//!
//! - `h2 0.3.27` était accepté comme venant du SDK AWS. Le SDK n'en dépend
//!   plus : c'est `actix-http`, le serveur de l'API publique, qui le tire ;
//! - trois avis visaient une version d'`astral-tokio-tar` qui n'est plus au
//!   verrou ;
//! - `SECURITY.md` défendait encore `lopdf 0.31`, `lru 0.12` et `rkyv`,
//!   montés ou partis depuis.
//!
//! ── Ce que ce cliquet exige ───────────────────────────────────────────────
//!
//! Chaque exception porte, juste au-dessus de son identifiant :
//!
//! ```toml
//! # paquet: h2 0.3.27
//! # par: actix-http
//! # raison: pourquoi le risque est acceptable ici
//! # reexamen: 2027-03-23
//! "RUSTSEC-2026-0258",
//! ```
//!
//! Le paquet est au verrou à cette version exacte, `par` nomme TOUTES les
//! caisses qui le tirent, et le réexamen est à venir, à six mois au plus. Une
//! montée de version ou un nouveau chemin d'entrée rend donc l'exception
//! rouge : on la réévalue, on ne l'hérite pas.
//!
//! **Cette garde devient rouge toute seule** le jour du réexamen. C'est voulu.
//! On la remet au vert en réexaminant, pas en repoussant la date.
//!
//! ── Ce qu'il ne vérifie pas ───────────────────────────────────────────────
//!
//! Que la raison est bonne. Il garantit qu'elle existe, qu'elle parle du bon
//! paquet et qu'un humain la relit.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::{Path, PathBuf};
use std::time::{SystemTime, UNIX_EPOCH};

/// Au-delà, « réexaminer plus tard » veut dire « ne pas réexaminer ».
const HORIZON_MAX_JOURS: i64 = 184;

/// En dessous, ce n'est pas une raison, c'est une étiquette.
const RAISON_MIN: usize = 30;

fn backend() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
}

fn lire(chemin: &Path) -> String {
    fs::read_to_string(chemin).unwrap_or_else(|e| panic!("{} illisible : {e}", chemin.display()))
}

#[derive(Debug, Default, Clone)]
struct Exception {
    id: String,
    champs: BTreeMap<String, String>,
}

/// Les identifiants de la liste `ignore`, avec les champs du bloc de
/// commentaires qui les précède. Une ligne vide ou un autre identifiant clôt
/// le bloc : une justification ne vaut que pour l'avis qu'elle surmonte.
fn exceptions(audit_toml: &str) -> Vec<Exception> {
    let mut trouvees = Vec::new();
    let mut dans_la_liste = false;
    let mut champs: BTreeMap<String, String> = BTreeMap::new();
    let mut dernier = String::new();

    for ligne in audit_toml.lines().map(str::trim) {
        if !dans_la_liste {
            dans_la_liste = ligne.starts_with("ignore") && ligne.contains('[');
            // Une liste écrite sur une seule ligne n'a pas de place pour une
            // justification : ses identifiants sortent sans aucun champ.
            if !dans_la_liste || !ligne.contains('"') {
                continue;
            }
        }
        if let Some(commentaire) = ligne.strip_prefix('#') {
            let commentaire = commentaire.trim();
            match commentaire.split_once(':') {
                Some((cle, valeur))
                    if ["paquet", "par", "raison", "reexamen"].contains(&cle.trim()) =>
                {
                    dernier = cle.trim().to_string();
                    champs.insert(dernier.clone(), valeur.trim().to_string());
                }
                _ => {
                    if let Some(suite) = champs.get_mut(&dernier) {
                        suite.push(' ');
                        suite.push_str(commentaire);
                    }
                }
            }
            continue;
        }
        let code = ligne.split('#').next().unwrap_or("");
        for id in code.split('"').skip(1).step_by(2) {
            trouvees.push(Exception {
                id: id.to_string(),
                champs: std::mem::take(&mut champs),
            });
        }
        champs.clear();
        dernier.clear();
        if code.contains(']') {
            break;
        }
    }
    trouvees
}

/// `(nom, version)` → noms des caisses qui en dépendent, lus dans Cargo.lock.
fn verrou(cargo_lock: &str) -> BTreeMap<(String, String), BTreeSet<String>> {
    let valeur = |bloc: &str, cle: &str| {
        bloc.lines()
            .find_map(|l| l.strip_prefix(&format!("{cle} = \"")))
            .map(|v| v.trim_end_matches('"').to_string())
    };
    let mut paquets = BTreeMap::new();
    let mut liens: Vec<(String, String)> = Vec::new();
    for bloc in cargo_lock.split("[[package]]").skip(1) {
        let (Some(nom), Some(version)) = (valeur(bloc, "name"), valeur(bloc, "version")) else {
            continue;
        };
        if let Some((_, deps)) = bloc.split_once("dependencies = [") {
            let deps = deps.split(']').next().unwrap_or("");
            liens.extend(
                deps.split('"')
                    .skip(1)
                    .step_by(2)
                    .map(|dep| (dep.to_string(), nom.clone())),
            );
        }
        paquets.insert((nom, version), BTreeSet::new());
    }
    for (dep, parent) in liens {
        // Cargo n'écrit la version que si le nom seul est ambigu.
        let mut mots = dep.split(' ');
        let nom = mots.next().unwrap_or("").to_string();
        let version = mots.next().map(str::to_string);
        for ((n, v), parents) in paquets.iter_mut() {
            if *n == nom && version.as_ref().is_none_or(|voulue| voulue == v) {
                parents.insert(parent.clone());
            }
        }
    }
    paquets
}

/// Jours depuis 1970-01-01 d'une date `AAAA-MM-JJ` (algorithme de Hinnant).
fn jours(date: &str) -> Option<i64> {
    let morceaux: Vec<&str> = date.split('-').collect();
    let [a, m, j] = morceaux.as_slice() else {
        return None;
    };
    if a.len() != 4 || m.len() != 2 || j.len() != 2 {
        return None;
    }
    let (a, m, j): (i64, i64, i64) = (a.parse().ok()?, m.parse().ok()?, j.parse().ok()?);
    if !(1..=12).contains(&m) || !(1..=31).contains(&j) {
        return None;
    }
    let a = if m <= 2 { a - 1 } else { a };
    let ere = a.div_euclid(400);
    let an = a - ere * 400;
    let jour = (153 * (if m > 2 { m - 3 } else { m + 9 }) + 2) / 5 + j - 1;
    Some(ere * 146_097 + an * 365 + an / 4 - an / 100 + jour - 719_468)
}

fn aujourdhui() -> i64 {
    let secondes = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .expect("horloge après 1970")
        .as_secs();
    i64::try_from(secondes / 86_400).expect("date représentable")
}

/// Ce qui cloche dans les exceptions, une phrase par défaut.
fn defauts(audit_toml: &str, cargo_lock: &str, ce_jour: i64) -> Vec<String> {
    let verrou = verrou(cargo_lock);
    let mut defauts = Vec::new();
    for e in exceptions(audit_toml) {
        let id = &e.id;
        let champ = |cle: &str| e.champs.get(cle).map(String::as_str).unwrap_or("");

        if champ("raison").chars().count() < RAISON_MIN {
            defauts.push(format!("{id} : aucune raison écrite"));
        }

        match jours(champ("reexamen")) {
            None => defauts.push(format!("{id} : date de réexamen absente ou illisible")),
            Some(j) if j <= ce_jour => defauts.push(format!(
                "{id} : réexamen échu le {}. Réévaluez, puis redatez",
                champ("reexamen")
            )),
            Some(j) if j - ce_jour > HORIZON_MAX_JOURS => defauts.push(format!(
                "{id} : réexamen à plus de {HORIZON_MAX_JOURS} jours"
            )),
            Some(_) => {}
        }

        let paquet = champ("paquet");
        let Some((nom, version)) = paquet.split_once(' ') else {
            defauts.push(format!("{id} : paquet absent, attendu « nom version »"));
            continue;
        };
        let Some(parents) = verrou.get(&(nom.to_string(), version.to_string())) else {
            defauts.push(format!(
                "{id} : {paquet} n'est pas au verrou. Exception périmée, retirez-la"
            ));
            continue;
        };
        let declares: BTreeSet<String> = champ("par")
            .split(',')
            .map(|p| p.trim().to_string())
            .filter(|p| !p.is_empty())
            .collect();
        if declares != *parents {
            defauts.push(format!(
                "{id} : {paquet} est déclaré tiré par {declares:?}, le verrou dit {parents:?}"
            ));
        }
    }
    defauts
}

/// Les identifiants titrés « ### » dans la partie des risques encore acceptés.
fn acceptes_dans_security_md(texte: &str) -> BTreeSet<String> {
    let section = texte
        .split_once("## Known Security Advisories")
        .map(|(_, suite)| suite)
        .expect("SECURITY.md porte la section des avis connus");
    let section = section.split("\n## ").next().unwrap_or("");
    section
        .lines()
        .filter(|l| l.starts_with("### ") && !l.contains("RESOLVED"))
        .flat_map(|l| l.split(|c: char| !(c.is_alphanumeric() || c == '-')))
        .filter(|mot| mot.starts_with("RUSTSEC-"))
        .map(str::to_string)
        .collect()
}

fn audit_toml() -> String {
    lire(&backend().join(".cargo/audit.toml"))
}

#[test]
fn chaque_risque_accepte_a_son_paquet_sa_raison_et_sa_date() {
    let defauts = defauts(
        &audit_toml(),
        &lire(&backend().join("Cargo.lock")),
        aujourdhui(),
    );
    assert!(
        defauts.is_empty(),
        "Le registre des risques acceptés ne correspond plus au verrou :\n\n  {}\n",
        defauts.join("\n  ")
    );
}

#[test]
fn security_md_et_audit_toml_acceptent_les_memes_avis() {
    let ignores: BTreeSet<String> = exceptions(&audit_toml())
        .into_iter()
        .map(|e| e.id)
        .collect();
    let publies = acceptes_dans_security_md(&lire(&backend().join("../SECURITY.md")));
    assert_eq!(
        publies, ignores,
        "SECURITY.md (à gauche) et .cargo/audit.toml (à droite) divergent"
    );
}

/// Le code de production, tous fichiers `src/**/*.rs` confondus.
fn source_de_production(dossier: &Path, sortie: &mut String) {
    for entree in fs::read_dir(dossier).expect("src lisible").flatten() {
        let chemin = entree.path();
        if chemin.is_dir() {
            source_de_production(&chemin, sortie);
        } else if chemin.extension().is_some_and(|x| x == "rs") {
            sortie.push_str(&lire(&chemin));
        }
    }
}

/// Deux exceptions reposent sur ce que le code NE fait PAS. Le jour où il le
/// fait, l'avis redevient atteignable et le verrou, lui, n'a pas bougé.
#[test]
fn security_les_raisons_tirees_du_code_restent_vraies() {
    let mut source = String::new();
    source_de_production(&backend().join("src"), &mut source);
    assert!(
        source.contains(".bind("),
        "l'écoute du serveur est introuvable"
    );
    for (avis, appels) in [
        (
            "RUSTSEC-2026-0258 (h2) : HTTP/2 n'est pas servi",
            [
                "bind_auto_h2c",
                "listen_auto_h2c",
                "bind_rustls",
                "listen_rustls",
                "bind_openssl",
                "listen_openssl",
            ]
            .as_slice(),
        ),
        (
            "RUSTSEC-2026-0594 (cookie) : aucun cookie privé, aucun fork",
            ["PrivateJar", ".private(", ".private_mut(", "fork("].as_slice(),
        ),
    ] {
        for appel in appels {
            assert!(
                !source.contains(appel),
                "{avis}. Or `{appel}` apparaît dans src/ : réévaluez l'exception"
            );
        }
    }
}

// ── La garde elle-même, éprouvée sur des entrées fabriquées ─────────────────

const VERROU: &str = r#"
[[package]]
name = "serveur"
version = "1.0.0"
dependencies = [
 "fautif 0.3.27",
 "seul",
]

[[package]]
name = "fautif"
version = "0.3.27"

[[package]]
name = "fautif"
version = "0.4.20"

[[package]]
name = "seul"
version = "2.0.0"
"#;

fn fiche(paquet: &str, par: &str, raison: &str, reexamen: &str) -> String {
    format!(
        "ignore = [\n# paquet: {paquet}\n# par: {par}\n# raison: {raison}\n\
         # reexamen: {reexamen}\n\"RUSTSEC-2026-0001\",\n]\n"
    )
}

const RAISON: &str = "le chemin vulnérable n'est pas atteint par l'API";

fn le(date: &str) -> i64 {
    jours(date).expect("date valide")
}

#[test]
fn happy_une_exception_exacte_et_datee_passe() {
    let toml = fiche("fautif 0.3.27", "serveur", RAISON, "2027-03-23");
    assert_eq!(
        defauts(&toml, VERROU, le("2026-12-23")),
        Vec::<String>::new()
    );
}

#[test]
fn negative_un_paquet_absent_du_verrou_est_rouge() {
    for paquet in ["parti 1.0.0", "fautif 0.3.26"] {
        let toml = fiche(paquet, "serveur", RAISON, "2027-03-23");
        let d = defauts(&toml, VERROU, le("2026-12-23"));
        assert!(d.len() == 1 && d[0].contains("pas au verrou"), "{d:?}");
    }
}

#[test]
fn negative_une_provenance_fausse_est_rouge() {
    // Le cas réel de h2 : accepté pour un parent qui n'est pas le bon.
    let toml = fiche("fautif 0.3.27", "sdk-de-stockage", RAISON, "2027-03-23");
    let d = defauts(&toml, VERROU, le("2026-12-23"));
    assert!(d.len() == 1 && d[0].contains("serveur"), "{d:?}");
}

#[test]
fn edge_le_reexamen_echoit_le_jour_meme() {
    let toml = fiche("seul 2.0.0", "serveur", RAISON, "2027-03-23");
    assert!(defauts(&toml, VERROU, le("2027-03-22")).is_empty());
    let d = defauts(&toml, VERROU, le("2027-03-23"));
    assert!(d.len() == 1 && d[0].contains("échu"), "{d:?}");
}

#[test]
fn edge_un_reexamen_trop_lointain_ou_illisible_est_rouge() {
    for date in ["2099-01-01", "2027-13-01", "bientôt", ""] {
        let toml = fiche("seul 2.0.0", "serveur", RAISON, date);
        assert_eq!(defauts(&toml, VERROU, le("2026-12-23")).len(), 1, "{date}");
    }
}

#[test]
fn security_aucune_exception_sans_justification() {
    let vide = fiche("seul 2.0.0", "serveur", "", "2027-03-23");
    let d = defauts(&vide, VERROU, le("2026-12-23"));
    assert!(d.len() == 1 && d[0].contains("aucune raison"), "{d:?}");

    // Un second identifiant glissé sous la fiche du premier n'en hérite pas,
    // et une liste écrite sur une ligne ne passe pas entre les mailles.
    let passager = fiche("seul 2.0.0", "serveur", RAISON, "2027-03-23").replace(
        "\"RUSTSEC-2026-0001\",",
        "\"RUSTSEC-2026-0001\",\n\"RUSTSEC-2026-0002\",",
    );
    assert!(defauts(&passager, VERROU, le("2026-12-23"))
        .iter()
        .all(|d| d.starts_with("RUSTSEC-2026-0002")));
    assert_eq!(defauts(&passager, VERROU, le("2026-12-23")).len(), 3);
    assert_eq!(
        defauts("ignore = [\"RUSTSEC-2026-0003\"]", VERROU, 0).len(),
        3
    );
}
