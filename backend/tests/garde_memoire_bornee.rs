//! Cliquet : le backend et le frontend servis ont un plafond mémoire (EXP-02).
//!
//! Le décodage borne un corps compressé ; le plafond du conteneur est la
//! seconde barrière, celle qui tient quand la première a un trou. Sans lui,
//! c'est l'OOM de la machine qui choisit sa victime, et ce peut être postgres.

use std::fs;
use std::path::PathBuf;

/// Pile, puis plafonds maximaux admis en Mio pour (backend, frontend).
const PILES: [&str; 2] = [
    "docker-compose.prod.yml",
    "infrastructure/_shared/docker-compose/docker-compose.base.yml",
];
const SERVICES: [(&str, u64); 2] = [("backend", 512), ("frontend", 128)];

fn lire(relatif: &str) -> String {
    let chemin = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("..")
        .join(relatif);
    fs::read_to_string(&chemin).unwrap_or_else(|e| panic!("{} : {e}", chemin.display()))
}

fn retrait(ligne: &str) -> usize {
    ligne.len() - ligne.trim_start().len()
}

/// Lignes utiles situées sous `cle:`, elle-même au retrait `niveau`.
fn bloc<'a>(lignes: &[&'a str], cle: &str, niveau: usize) -> Option<Vec<&'a str>> {
    let tete = format!("{cle}:");
    let debut = lignes.iter().position(|l| {
        retrait(l) == niveau && l.trim_end() == format!("{}{tete}", " ".repeat(niveau))
    })?;
    Some(
        lignes[debut + 1..]
            .iter()
            .take_while(|l| retrait(l) > niveau)
            .copied()
            .collect(),
    )
}

/// `384m`, `384M`, `1g` ou `${VAR:-384m}`, en Mio.
fn en_mio(valeur: &str) -> Option<u64> {
    let v = valeur.trim().trim_matches('"');
    let v = match v.strip_prefix("${") {
        Some(reste) => reste.strip_suffix('}')?.split_once(":-")?.1,
        None => v,
    };
    let v = v.to_ascii_lowercase();
    if let Some(n) = v.strip_suffix('m') {
        return n.parse().ok();
    }
    v.strip_suffix('g')?.parse::<u64>().ok().map(|n| n * 1024)
}

/// Le plafond d'un service : `mem_limit`, ou `deploy.resources.limits.memory`.
/// Une simple réservation n'en est pas un.
fn plafond(compose: &str, service: &str) -> Result<u64, String> {
    let lignes: Vec<&str> = compose
        .lines()
        .filter(|l| !l.trim().is_empty() && !l.trim_start().starts_with('#'))
        .collect();
    let corps = bloc(&lignes, "services", 0)
        .and_then(|s| bloc(&s, service, 2))
        .ok_or_else(|| format!("service « {service} » introuvable"))?;
    let direct = corps.iter().find_map(|l| l.strip_prefix("    mem_limit:"));
    let limites = bloc(&corps, "deploy", 4)
        .and_then(|d| bloc(&d, "resources", 6))
        .and_then(|r| bloc(&r, "limits", 8))
        .unwrap_or_default();
    let valeur = direct
        .or_else(|| {
            limites
                .iter()
                .find_map(|l| l.trim().strip_prefix("memory:"))
        })
        .ok_or_else(|| format!("« {service} » n'a pas de plafond mémoire"))?;
    match en_mio(valeur) {
        Some(n) if n > 0 => Ok(n),
        _ => Err(format!(
            "« {service} » : plafond illisible « {} »",
            valeur.trim()
        )),
    }
}

fn pile(ligne: &str) -> String {
    format!("services:\n  backend:\n    image: x\n{ligne}\n  frontend:\n    mem_limit: 64m\n")
}

#[test]
fn security_chaque_pile_servie_plafonne_ses_conteneurs() {
    let mut fautes = Vec::new();
    for relatif in PILES {
        let compose = lire(relatif);
        for (service, maximum) in SERVICES {
            match plafond(&compose, service) {
                Ok(n) if n <= maximum => {}
                Ok(n) => fautes.push(format!("{relatif} : « {service} » à {n} Mio > {maximum}")),
                Err(e) => fautes.push(format!("{relatif} : {e}")),
            }
        }
    }
    assert!(fautes.is_empty(), "\n{}", fautes.join("\n"));
}

#[test]
fn happy_les_deux_ecritures_de_compose_sont_lues() {
    let direct = pile("    mem_limit: ${BACKEND_MEM_LIMIT:-384m}");
    assert_eq!(plafond(&direct, "backend"), Ok(384));
    let deploy = pile("    deploy:\n      resources:\n        limits:\n          memory: 1G");
    assert_eq!(plafond(&deploy, "backend"), Ok(1024));
}

#[test]
fn negative_un_plafond_absent_commente_ou_seulement_reserve_est_refuse() {
    for ligne in [
        "    restart: always",
        "    # mem_limit: 384m",
        "    deploy:\n      resources:\n        reservations:\n          memory: 256M",
    ] {
        // Le plafond du frontend, juste dessous, ne doit pas compter pour lui.
        assert!(plafond(&pile(ligne), "backend").is_err(), "{ligne}");
    }
}

#[test]
fn edge_un_plafond_nul_ou_sans_valeur_par_defaut_est_refuse() {
    // Pour Docker, `0` veut dire « illimité », et une variable vide aussi.
    for valeur in ["0", "0m", "${BACKEND_MEM_LIMIT}", "${BACKEND_MEM_LIMIT:-}"] {
        let compose = pile(&format!("    mem_limit: {valeur}"));
        assert!(plafond(&compose, "backend").is_err(), "{valeur}");
    }
}
