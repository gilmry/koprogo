//! Cliquet : une étape `Then` affirme quelque chose (TST-04).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! Mesuré le 2026-12-24 : 123 étapes finales sur 865 n'affirmaient rien, dont
//! 117 au corps vide. « La requête est refusée en 403 » et « la réponse est
//! 429 » passaient sans qu'aucune requête ne parte.
//!
//! ── Ce que ce cliquet exige ───────────────────────────────────────────────
//!
//! Le corps d'un `Then`, ou une fonction du même fichier qu'il appelle,
//! contient `assert…!` ou `panic!`. Un `expect` seul ne compte pas : il dit que
//! la donnée existe, pas qu'elle est juste. Et un test n'écrit pas lui-même le
//! résultat qu'il relit. Les deux dettes sont des plafonds exacts.
//!
//! ── Ce qu'il ne vérifie pas ───────────────────────────────────────────────
//!
//! Que l'affirmation soit la bonne : c'est TST-15 (mutants) et la relecture.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::PathBuf;

/// Étapes finales qui n'affirment rien. **Ne doit que baisser** : TST-04 a
/// traité les 29 des droits, du RGPD et de l'audit. Restent 94 étapes, plus
/// deux que le premier relevé laissait passer pour un `expect`. Elles sont
/// réparties entre REL-17, REL-18 et REL-19.
const MUETTES: usize = 96;

/// Résultats qu'un test écrit en toutes lettres. **Ne doit que baisser.**
/// Trois traduisent une absence que le produit a bien rendue (`Ok(None)`) ;
/// les huit autres simulent un refus : l'état daté incomplet relève de TST-05,
/// les factures, rappels et paiements de REL-17 à REL-19.
const FABRIQUES: usize = 11;

struct Fonction {
    nom: String,
    ligne: usize,
    /// Le corps, sans commentaires ni blancs.
    corps: String,
    finale: bool,
}

/// La ligne sans son commentaire de fin. Un `//` précédé de `:` est une URL.
fn sans_commentaire(ligne: &str) -> &str {
    match ligne.find("//") {
        Some(i) if !ligne[..i].ends_with(':') => &ligne[..i],
        _ => ligne,
    }
}

fn nom_de_fonction(ligne: &str) -> Option<&str> {
    let nue = ligne.trim_start();
    let nue = nue.strip_prefix("pub ").unwrap_or(nue);
    let nue = nue.strip_prefix("async ").unwrap_or(nue);
    let reste = nue.strip_prefix("fn ")?;
    reste.split(['(', '<']).next()
}

/// Les fonctions d'un fichier passé par rustfmt : la fin d'un corps est la
/// première accolade fermante alignée sur son `fn`.
fn fonctions(source: &str) -> Vec<Fonction> {
    let lignes: Vec<&str> = source.lines().collect();
    let mut trouvees = Vec::new();
    let mut finale = false;
    for (i, ligne) in lignes.iter().enumerate() {
        if ligne.starts_with("#[") {
            finale = ligne.starts_with("#[then") || (finale && !ligne.starts_with("#[given"));
        }
        let Some(nom) = nom_de_fonction(ligne) else {
            continue;
        };
        let retrait = &ligne[..ligne.len() - ligne.trim_start().len()];
        let fin = format!("{retrait}}}");
        let mut corps = String::new();
        for suivante in &lignes[i..] {
            let utile = sans_commentaire(suivante);
            corps.extend(utile.split_whitespace());
            if *suivante == fin || (corps.ends_with("{}") && *suivante == *ligne) {
                break;
            }
        }
        // La signature n'est pas le corps.
        let debut = corps.find('{').unwrap_or(corps.len());
        trouvees.push(Fonction {
            nom: nom.to_string(),
            ligne: i + 1,
            corps: corps.split_off(debut),
            finale: std::mem::take(&mut finale),
        });
    }
    trouvees
}

/// Ce corps affirme-t-il, lui ou une fonction du fichier qu'il appelle ?
fn affirme<'a>(
    corps: &str,
    corps_par_nom: &BTreeMap<&'a str, &'a str>,
    vus: &mut BTreeSet<&'a str>,
) -> bool {
    if ["assert!(", "assert_eq!(", "assert_ne!(", "panic!("]
        .iter()
        .any(|macro_| corps.contains(macro_))
    {
        return true;
    }
    corps_par_nom.iter().any(|(nom, appele)| {
        appelle(corps, nom) && vus.insert(nom) && affirme(appele, corps_par_nom, vus)
    })
}

fn appelle(corps: &str, nom: &str) -> bool {
    corps
        .match_indices(&format!("{nom}("))
        .any(|(i, _)| !corps[..i].ends_with(|c: char| c.is_alphanumeric() || c == '_'))
}

/// Un résultat écrit en toutes lettres dans le monde du test.
///
/// Dans un `Then`, tout littéral. Ailleurs, une erreur au texte recopié : le
/// `When` n'a pas reçu ce refus, il l'a rédigé.
fn fabrique(f: &Fonction) -> bool {
    let erreur = ["_error=Some(\"", "_result=Some(Err(\""];
    if erreur.iter().any(|forme| f.corps.contains(forme)) {
        return true;
    }
    f.finale
        && f.corps.match_indices("world.").any(|(i, prefixe)| {
            let reste = &f.corps[i + prefixe.len()..];
            let champ = reste
                .find(|c: char| !c.is_alphanumeric() && c != '_')
                .unwrap_or(reste.len());
            ["=true;", "=false;", "=Some(Ok(\"", "=Some(true)"]
                .iter()
                .any(|forme| reste[champ..].starts_with(forme))
        })
}

/// Une ligne du fichier et le nom de l'étape qui s'y trouve.
type Relevees = Vec<(usize, String)>;

/// Les étapes muettes et les résultats fabriqués d'un fichier, par ligne.
fn releve(source: &str) -> (Relevees, Relevees) {
    let toutes = fonctions(source);
    let corps_par_nom: BTreeMap<&str, &str> = toutes
        .iter()
        .map(|f| (f.nom.as_str(), f.corps.as_str()))
        .collect();
    let nommer = |f: &Fonction| (f.ligne, f.nom.clone());
    let muettes = toutes
        .iter()
        .filter(|f| f.finale && !affirme(&f.corps, &corps_par_nom, &mut BTreeSet::new()))
        .map(nommer)
        .collect();
    let fabriques = toutes.iter().filter(|f| fabrique(f)).map(nommer).collect();
    (muettes, fabriques)
}

fn harnais() -> Vec<(String, String)> {
    let dossier = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("tests");
    let mut trouves: Vec<_> = fs::read_dir(dossier)
        .into_iter()
        .flatten()
        .flatten()
        .map(|e| e.path())
        .map(|p| {
            let nom = p.file_name().unwrap_or_default().to_string_lossy();
            (nom.to_string(), p)
        })
        .filter(|(nom, _)| nom.starts_with("bdd") && nom.ends_with(".rs"))
        .map(|(nom, p)| (nom, fs::read_to_string(p).unwrap_or_default()))
        .collect();
    trouves.sort();
    trouves
}

/// Toutes les étapes relevées, « fichier:ligne nom ».
fn dette(choix: fn(&str) -> Vec<(usize, String)>) -> Vec<String> {
    harnais()
        .iter()
        .flat_map(|(fichier, source)| {
            choix(source)
                .into_iter()
                .map(move |(ligne, nom)| format!("{fichier}:{ligne} {nom}"))
        })
        .collect()
}

/// @happy — les étapes finales affirment, à la dette déclarée près.
#[test]
fn happy_une_etape_finale_affirme() {
    let finales: usize = harnais()
        .iter()
        .map(|(_, source)| fonctions(source).iter().filter(|f| f.finale).count())
        .sum();
    assert!(finales > 800, "les étapes ne sont plus lues : {finales}");
    let muettes = dette(|source| releve(source).0);
    assert_eq!(
        muettes.len(),
        MUETTES,
        "une étape Then relit l'état ou la réponse ; si la dette a baissé, \
         abaissez MUETTES :\n  - {}",
        muettes.join("\n  - ")
    );
}

/// @negative — un résultat fabriqué par le test est refusé.
#[test]
fn negative_un_resultat_fabrique_est_refuse() {
    let refus = "#[then(\"non\")]\nasync fn t(world: &mut W) {\n    \
                 world.operation_success = false;\n    \
                 assert!(!world.operation_success);\n}\n";
    assert_eq!(releve(refus).1, [(2, "t".to_string())]);
    let redige = "#[when(\"q\")]\nasync fn q(world: &mut W) {\n    \
                  world.operation_error = Some(\"Forbidden\".to_string());\n}\n";
    assert_eq!(releve(redige).1.len(), 1);
    let recu = "#[when(\"q\")]\nasync fn q(world: &mut W) {\n    \
                world.operation_error = Some(e.to_string());\n    \
                world.operation_success = false;\n}\n";
    assert!(releve(recu).1.is_empty());

    let fabriques = dette(|source| releve(source).1);
    assert_eq!(
        fabriques.len(),
        FABRIQUES,
        "le produit rend le résultat, le test le lit ; si la dette a baissé, \
         abaissez FABRIQUES :\n  - {}",
        fabriques.join("\n  - ")
    );
}

/// @edge — l'assertion peut vivre dans une fonction appelée ; un commentaire,
/// un `expect` ou un homonyme n'en tiennent pas lieu.
#[test]
fn edge_l_assertion_peut_etre_appelee() {
    let appelee = "impl A {\n    fn verifier(&self) {\n        assert_eq!(1, 1);\n    }\n}\n\
                   #[then(\"a\")]\nasync fn a(w: &mut W) {\n    w.a().verifier();\n}\n";
    assert!(releve(appelee).0.is_empty());
    let homonyme = appelee.replace("w.a().verifier()", "w.a().ne_pas_verifier()");
    assert_eq!(releve(&homonyme).0.len(), 1);
    let commentee = "#[then(\"a\")]\nasync fn a(w: &mut W) {\n    // assert!(true)\n    \
                     w.x.as_ref().expect(\"là\");\n}\n";
    assert_eq!(releve(commentee).0, [(2, "a".to_string())]);
    let sur_une_ligne = "#[then(\"a\")]\nasync fn a(_w: &mut W) {}\n\
                         #[then(\"b\")]\nasync fn b(_w: &mut W) {\n    panic!(\"b\");\n}\n";
    assert_eq!(releve(sur_une_ligne).0, [(2, "a".to_string())]);
    // Deux fonctions qui s'appellent ne font pas tourner la garde sans fin.
    let boucle = "#[then(\"a\")]\nasync fn a(w: &mut W) {\n    b(w);\n}\n\
                  fn b(w: &mut W) {\n    a(w);\n}\n";
    assert_eq!(releve(boucle).0.len(), 1);
}

/// @security — les scénarios de droits et de RGPD passent par la vraie route,
/// sans étape muette ni résultat fabriqué.
#[test]
fn security_le_rgpd_passe_par_la_vraie_route() {
    let rgpd = harnais()
        .into_iter()
        .find(|(nom, _)| nom == "bdd_rgpd.rs")
        .map(|(_, source)| source)
        .unwrap_or_default();
    assert!(rgpd.contains(".configure(configure_routes)"));
    assert!(
        !rgpd.contains("AuditLogEntry"),
        "le harnais n'écrit pas le journal d'audit qu'il relit"
    );
    let (muettes, fabriques) = releve(&rgpd);
    assert!(muettes.is_empty(), "{muettes:?}");
    assert!(fabriques.is_empty(), "{fabriques:?}");
}
