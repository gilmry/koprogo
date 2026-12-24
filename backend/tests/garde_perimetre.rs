//! Cliquet : une route à identifiant contrôle le PÉRIMÈTRE, pas seulement le
//! rôle (SEC-04).
//!
//! ── Le défaut ─────────────────────────────────────────────────────────────
//!
//! `garde_identite_sans_decision` demande si une route décide quelque chose.
//! Un contrôle de rôle lui suffit, `require_organization` aussi. Or savoir que
//! l'appelant est syndic ne dit pas que ce dossier est le sien. Un seul relevé
//! pour deux questions laissait croire cloisonnée une route qui ne l'est pas.
//!
//! ── La règle ──────────────────────────────────────────────────────────────
//!
//! Une route qui prend une identité et un identifiant de chemin est cloisonnée
//! si elle appelle une garde de `GARDES_DE_PERIMETRE`, liste fermée, ou si elle
//! figure dans `EXCEPTIONS` avec une preuve que ce test RELIT dans le code :
//! la chaîne d'appels depuis la route, et la comparaison ou le filtre SQL au
//! bout. « L'organisation est passée au cas d'usage » n'est pas une preuve :
//! trois routes étaient exceptées sur cette phrase, et le paramètre n'y servait
//! qu'au journal d'audit.
//!
//! ── La sortie ─────────────────────────────────────────────────────────────
//!
//! Le dépôt et ses journaux de CI sont publics : l'échec n'y donne qu'un
//! nombre. La liste s'obtient en local :
//!
//!     PERIMETRE_LISTE=1 cargo test --test garde_perimetre
//!
//! ── Ce que le nombre ne dit pas ───────────────────────────────────────────
//!
//! C'est un plafond, pas un décompte de failles : une route comptée peut être
//! ouverte à dessein. À l'inverse, le relevé est textuel : il ne voit ni une
//! garde appelée dans une seule branche, ni un identifiant reçu dans le corps
//! de la requête.

use std::collections::BTreeMap;
use std::fs;
use std::path::{Path, PathBuf};

/// Routes à identifiant sans contrôle de périmètre. Le nombre est EXACT : il
/// baisse avec la correction qui le fait baisser, et ne remonte jamais.
const NON_CLOISONNEES: usize = 81;

/// Les gardes qui rapprochent la ressource de l'appelant. Liste FERMÉE : un
/// nom qui commence par `verify_` n'y entre pas de lui-même, et
/// `security_chaque_garde_compare_vraiment` relit le corps de chacune.
const GARDES_DE_PERIMETRE: &[&str] = &[
    "verify_acp_org_access",
    "verify_building_org_access",
    "verify_convocation_org_access",
    "verify_document_org_access",
    "verify_quote_org_access",
    "verify_exchange_org_access",
    "verify_ticket_org_access",
    "verify_technical_spec_org_access",
    "verify_contribution_org_access",
    "verify_call_for_funds_org_access",
    "verify_poll_org_access",
    "verify_notice_org_access",
    "verify_skill_org_access",
    "verify_shared_object_org_access",
    "verify_challenge_org_access",
    "verify_booking_org_access",
    "verify_unit_org_access",
    "verify_owner_org_access",
    "verify_owner_personal_access",
    "verify_unit_holder_access",
    "verify_meeting_org_access",
    "verify_expense_org_access",
    "verify_org_access",
    "verify_etat_date_org_access",
    "verify_budget_org_access",
    "verifier_portee_du_lien",
    "verifier_mandat_sur_ag",
    "verifier_pilotage_de_l_ag",
    "ensure_can_admin_target",
    "verifier_encaissement",
    "verifier_declaration",
    "verifier_perimetre",
    "verifier_lot_et_fiches",
    "verifier_controle_de_seance",
];

/// Ce qu'une preuve doit contenir : un rapprochement entre la ressource et
/// l'appelant, ou un refus à tout autre que le superadmin.
const FORMES_ADMISES: &[&str] = &[
    "organization_id != ",
    "organization_id == ",
    "!= account.organization_id",
    "!= existing_account.organization_id",
    "organization_id = $",
    "author_id != ",
    "created_by != ",
    "booked_by != ",
    "owner_id != ",
    "user_id != ",
    "user_id == ",
    "!= caller_owner_id",
    "(caller_owner_id, ",
    "(user.user_id, ",
    "(auth.user_id, ",
    "assert_scope(caller, ",
    "assert_can_see_acp(caller, ",
    "assert_can_read(caller, ",
    "assert_can_write(caller, ",
    "assert_is_owner(caller, ",
    "is_superadmin() { return HttpResponse::Forbidden()",
];

/// Une exception : la route, la chaîne d'appels qui mène au contrôle (vide
/// s'il est dans la route), et le texte du contrôle.
type Exception = (&'static str, &'static str, &'static str);

#[rustfmt::skip]
const EXCEPTIONS: &[Exception] = &[
    ("account_handlers::get_account", "", "user_org_id != account.organization_id"),
    ("account_handlers::update_account", "", "user_org_id != existing_account.organization_id"),
    ("account_handlers::delete_account", "", "user_org_id != existing_account.organization_id"),
    ("account_handlers::get_account_by_code", "account_use_cases::get_account_by_code > account_repository_impl::find_by_code", "organization_id = $2"),
    ("acp_handlers::get_acp", "acp_use_cases::get_acp", "Self::assert_scope(caller, &acp)?"),
    ("acp_handlers::update_acp", "acp_use_cases::update_acp", "Self::assert_scope(caller, &acp)?"),
    ("acp_handlers::archive_acp", "acp_use_cases::archive_acp", "Self::assert_scope(caller, &acp)?"),
    ("acp_module_handlers::list_acp_modules", "module_registry_use_cases::list_enabled", ".assert_can_see_acp(caller, acp_id)"),
    ("acp_module_handlers::enable_acp_module", "module_registry_use_cases::enable > module_registry_use_cases::assert_peut_changer_letat", ".assert_can_see_acp(caller, acp_id)"),
    ("acp_module_handlers::disable_acp_module", "module_registry_use_cases::disable > module_registry_use_cases::assert_peut_changer_letat", ".assert_can_see_acp(caller, acp_id)"),
    ("admin_gdpr_handlers::admin_export_user_data", "", "if !auth.is_superadmin() { return HttpResponse::Forbidden()"),
    ("admin_gdpr_handlers::admin_erase_user_data", "", "if !auth.is_superadmin() { return HttpResponse::Forbidden()"),
    ("ag_session_handlers::create_ag_session", "ag_session_use_cases::create_session", "meeting.organization_id != organization_id"),
    ("ag_session_handlers::get_ag_session_for_meeting", "ag_session_use_cases::get_session_for_meeting", "session.organization_id == organization_id"),
    ("ag_session_handlers::get_ag_session", "ag_session_use_cases::get_session", "session.organization_id != organization_id"),
    ("ag_session_handlers::start_ag_session", "ag_session_use_cases::start_session", "session.organization_id != organization_id"),
    ("ag_session_handlers::end_ag_session", "ag_session_use_cases::end_session", "session.organization_id != organization_id"),
    ("ag_session_handlers::cancel_ag_session", "ag_session_use_cases::cancel_session", "session.organization_id != organization_id"),
    ("ag_session_handlers::record_remote_join", "ag_session_use_cases::record_remote_join", "session.organization_id != organization_id"),
    ("ag_session_handlers::get_combined_quorum", "ag_session_use_cases::calculate_combined_quorum", "session.organization_id != organization_id"),
    ("ag_session_handlers::delete_ag_session", "ag_session_use_cases::delete_session", "session.organization_id != organization_id"),
    ("age_request_handlers::list_age_requests", "age_request_use_cases::list_by_building", "r.organization_id == organization_id"),
    ("age_request_handlers::get_age_request", "age_request_use_cases::get", "req.organization_id != organization_id"),
    ("age_request_handlers::open_age_request", "age_request_use_cases::open", "req.organization_id != organization_id"),
    ("age_request_handlers::add_cosignatory", "age_request_use_cases::add_cosignatory", "req.organization_id != organization_id"),
    ("age_request_handlers::remove_cosignatory", "age_request_use_cases::remove_cosignatory", "req.organization_id != organization_id"),
    ("age_request_handlers::submit_age_request", "age_request_use_cases::submit_to_syndic", "req.organization_id != organization_id"),
    ("age_request_handlers::syndic_response", "age_request_use_cases::syndic_response", "req.organization_id != organization_id"),
    ("age_request_handlers::trigger_auto_convocation", "age_request_use_cases::trigger_auto_convocation", "req.organization_id != organization_id"),
    ("age_request_handlers::withdraw_age_request", "age_request_use_cases::withdraw", "req.organization_id != organization_id"),
    ("age_request_handlers::delete_age_request", "age_request_use_cases::delete", "req.organization_id != organization_id"),
    ("api_key_handlers::get_api_key", "", "organization_id = $2"),
    ("api_key_handlers::update_api_key", "", "organization_id = $2"),
    ("api_key_handlers::revoke_api_key", "", "organization_id = $2"),
    ("api_key_handlers::rotate_api_key", "", "organization_id = $2"),
    ("budget_handlers::list_budgets_by_fiscal_year", "budget_use_cases::list_by_fiscal_year > budget_repository_impl::find_by_fiscal_year", "organization_id = $1"),
    ("budget_handlers::list_budgets_by_status", "budget_use_cases::list_by_status > budget_repository_impl::find_by_status", "organization_id = $1"),
    ("building_handlers::update_building", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("building_handlers::delete_building", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("cdc_handlers::create_cdc_alert", "cdc_use_cases::create_alert", ".find_by_owner_and_building(caller_owner_id, building_id)"),
    ("contractor_report_handlers::get_contractor_report", "contractor_report_use_cases::get", "report.organization_id != organization_id"),
    ("contractor_report_handlers::update_contractor_report", "contractor_report_use_cases::update", "report.organization_id != organization_id"),
    ("contractor_report_handlers::submit_contractor_report", "contractor_report_use_cases::submit", "report.organization_id != organization_id"),
    ("contractor_report_handlers::validate_contractor_report", "contractor_report_use_cases::validate", "report.organization_id != organization_id"),
    ("contractor_report_handlers::request_corrections", "contractor_report_use_cases::request_corrections", "report.organization_id != organization_id"),
    ("contractor_report_handlers::reject_contractor_report", "contractor_report_use_cases::reject", "report.organization_id != organization_id"),
    ("contractor_report_handlers::delete_contractor_report", "contractor_report_use_cases::delete", "report.organization_id != organization_id"),
    ("contractor_report_handlers::list_contractor_reports_by_building", "contractor_report_use_cases::list_by_building", "r.organization_id == organization_id"),
    ("contractor_report_handlers::list_contractor_reports_by_ticket", "contractor_report_use_cases::list_by_ticket", "r.organization_id == organization_id"),
    ("energy_bill_upload_handlers::get_upload", "", "upload.organization_id != user"),
    ("energy_bill_upload_handlers::decrypt_consumption", "", "upload.organization_id != user_org"),
    ("energy_bill_upload_handlers::delete_upload", "", "upload.organization_id != user_org"),
    ("energy_bill_upload_handlers::withdraw_consent", "", "upload.organization_id != user_org"),
    ("energy_campaign_handlers::get_campaign", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::update_campaign_status", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::get_campaign_stats", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::add_offer", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::list_offers", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::select_offer", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::finalize_campaign", "", "campaign.organization_id != user"),
    ("energy_campaign_handlers::delete_campaign", "", "campaign.organization_id != user"),
    ("financial_report_handlers_building::generate_balance_sheet_for_building", "financial_report_use_cases::generate_balance_sheet_for_building > journal_entry_repository_impl::calculate_account_balances_for_building", "organization_id = $1"),
    ("financial_report_handlers_building::generate_income_statement_for_building", "financial_report_use_cases::generate_income_statement_for_building > journal_entry_repository_impl::calculate_account_balances_for_building_and_period", "organization_id = $1"),
    ("journal_entry_handlers::get_journal_entry", "journal_entry_use_cases::get_entry_with_lines > journal_entry_repository_impl::find_by_id", "organization_id = $2"),
    ("journal_entry_handlers::delete_journal_entry", "journal_entry_use_cases::delete_manual_entry > journal_entry_repository_impl::find_by_id", "organization_id = $2"),
    ("notice_handlers::update_notice", "notice_use_cases::update_notice", "notice.author_id != user_id"),
    ("notice_handlers::publish_notice", "notice_use_cases::publish_notice", "notice.author_id != user_id"),
    ("notice_handlers::set_expiration", "notice_use_cases::set_expiration", "notice.author_id != user_id"),
    ("notice_handlers::delete_notice", "notice_use_cases::delete_notice", "notice.author_id != user_id"),
    ("notification_handlers::get_notification", "", "notification.user_id != user.user_id"),
    ("notification_handlers::get_preference", "", ".get_preference(user.user_id, notification_type"),
    ("notification_handlers::update_preference", "", ".update_preference(user.user_id, notification_type"),
    ("organization_handlers::update_organization", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("organization_handlers::activate_organization", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("organization_handlers::suspend_organization", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("organization_handlers::delete_organization", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("owner_handlers::link_owner_to_user", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("payment_handlers::list_payments_by_status", "payment_use_cases::list_payments_by_status > payment_repository_impl::find_by_status", "organization_id = $1"),
    ("poll_handlers::update_poll", "poll_use_cases::update_poll", "poll.created_by != user_id"),
    ("poll_handlers::delete_poll", "poll_use_cases::delete_poll", "poll.created_by != user_id"),
    ("portfolio_handlers::get_portfolio", "portfolio_use_cases::get_portfolio", "self.assert_can_read(caller, &portfolio)"),
    ("portfolio_handlers::update_portfolio", "portfolio_use_cases::update_portfolio", "self.assert_can_write(caller, &portfolio)"),
    ("portfolio_handlers::delete_portfolio", "portfolio_use_cases::delete_portfolio", "self.assert_is_owner(caller, &portfolio)"),
    ("portfolio_handlers::add_portfolio_building", "portfolio_use_cases::add_building", "self.assert_can_write(caller, &portfolio)"),
    ("portfolio_handlers::list_portfolio_buildings", "portfolio_use_cases::list_buildings", "self.assert_can_read(caller, &portfolio)"),
    ("portfolio_handlers::remove_portfolio_building", "portfolio_use_cases::remove_building", "self.assert_can_write(caller, &portfolio)"),
    ("portfolio_handlers::share_portfolio", "portfolio_use_cases::share_with", "self.assert_is_owner(caller, &portfolio)"),
    ("portfolio_handlers::list_portfolio_shares", "portfolio_use_cases::list_shares", "self.assert_is_owner(caller, &portfolio)"),
    ("portfolio_handlers::unshare_portfolio", "portfolio_use_cases::unshare", "self.assert_is_owner(caller, &portfolio)"),
    ("resolution_handlers::cast_vote", "resolution_use_cases::cast_vote", "None if owner_id != caller_owner_id"),
    ("resolution_handlers::change_vote", "resolution_use_cases::change_vote", "auteur != caller_owner_id"),
    ("resource_booking_handlers::list_my_bookings_by_status", "", ".list_user_bookings_by_status(auth.user_id, org_id"),
    ("resource_booking_handlers::update_booking", "resource_booking_use_cases::update_booking", "booking.booked_by != Some(owner.id)"),
    ("resource_booking_handlers::delete_booking", "resource_booking_use_cases::delete_booking", "booking.booked_by != Some(owner.id)"),
    ("resource_booking_handlers::cancel_booking", "resource_booking_use_cases::cancel_booking > resource_booking::cancel", "self.booked_by != Some("),
    ("role_delegation_handlers::revoke_role_delegation", "", "a.user_id == user.user_id"),
    ("security_incident_handlers::get_security_incident", "", "if !auth.is_superadmin() { return HttpResponse::Forbidden()"),
    ("security_incident_handlers::report_incident_to_apd", "", "if !auth.is_superadmin() { return HttpResponse::Forbidden()"),
    ("shared_object_handlers::update_shared_object", "shared_object_use_cases::update_shared_object", "object.owner_id != owner.id"),
    ("shared_object_handlers::mark_object_available", "shared_object_use_cases::mark_object_available", "object.owner_id != owner.id"),
    ("shared_object_handlers::mark_object_unavailable", "shared_object_use_cases::mark_object_unavailable", "object.owner_id != owner.id"),
    ("skill_handlers::update_skill", "skill_use_cases::update_skill", "skill.owner_id != owner.id"),
    ("skill_handlers::mark_skill_available", "skill_use_cases::mark_skill_available", "skill.owner_id != owner.id"),
    ("skill_handlers::mark_skill_unavailable", "skill_use_cases::mark_skill_unavailable", "skill.owner_id != owner.id"),
    ("skill_handlers::delete_skill", "skill_use_cases::delete_skill", "skill.owner_id != owner.id"),
    ("unit_handlers::delete_unit", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("user_handlers::update_user", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("user_handlers::activate_user", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("user_handlers::reset_user_second_factor", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("user_handlers::deactivate_user", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
    ("user_handlers::delete_user", "", "if !user.is_superadmin() { return HttpResponse::Forbidden()"),
];

/// Le code sans ses commentaires, blancs réduits : une garde citée en
/// commentaire ne garde rien, et un retour à la ligne ne cache rien.
fn normaliser(source: &str) -> String {
    // Les faux dépôts des tests portent les noms des vrais : on s'arrête avant.
    let produit = source.split("#[cfg(test)]\nmod ").next().unwrap_or(source);
    produit
        .lines()
        .map(|l| match l.trim_start().starts_with("//") {
            true => "",
            false => l.split(" // ").next().unwrap_or(l),
        })
        .collect::<Vec<_>>()
        .join("\n")
}

fn aplatir(code: &str) -> String {
    code.split_whitespace().collect::<Vec<_>>().join(" ")
}

/// `nom(` ou `nom::<`, sans être la fin d'un nom plus long.
fn appelle(corps: &str, nom: &str) -> bool {
    corps.match_indices(nom).any(|(i, _)| {
        let avant = corps[..i].chars().next_back();
        let apres = &corps[i + nom.len()..];
        !avant.is_some_and(|c| c.is_alphanumeric() || c == '_') && apres.starts_with('(')
    })
}

/// Les fonctions d'un fichier : nom, signature, corps. Le corps s'arrête à
/// l'accolade fermante de même retrait que `fn`, comme rustfmt l'écrit.
fn fonctions(source: &str) -> Vec<(String, String, String)> {
    let code = normaliser(source);
    let lignes: Vec<&str> = code.lines().collect();
    let mut trouvees = Vec::new();
    for (i, ligne) in lignes.iter().enumerate() {
        let nu = ligne.trim_start();
        let retrait = ligne.len() - nu.len();
        let declaration = ["pub(crate) ", "pub ", "async "]
            .iter()
            .fold(nu, |l, p| l.strip_prefix(p).unwrap_or(l));
        let Some(reste) = declaration.strip_prefix("fn ") else {
            continue;
        };
        let nom = reste.split(['(', '<']).next().unwrap_or("").to_string();
        let fermeture = format!("{}}}", " ".repeat(retrait));
        let Some(fin) = lignes[i..].iter().position(|l| *l == fermeture) else {
            continue;
        };
        let bloc = &lignes[i..=i + fin];
        let ouverture = bloc.iter().position(|l| l.ends_with('{')).unwrap_or(0);
        trouvees.push((
            nom,
            aplatir(&bloc[..=ouverture].join("\n")),
            aplatir(&bloc[ouverture + 1..].join("\n")),
        ));
    }
    trouvees
}

fn src() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("src")
}

/// Tous les fichiers Rust de `src/`, par nom sans extension. Un nom porté par
/// deux fichiers garde les deux : une preuve doit désigner un seul endroit.
fn sources() -> BTreeMap<String, Vec<String>> {
    let mut trouves: BTreeMap<String, Vec<String>> = BTreeMap::new();
    let mut dossiers = vec![src()];
    while let Some(dossier) = dossiers.pop() {
        for entree in fs::read_dir(&dossier).expect("dossier lisible").flatten() {
            let chemin = entree.path();
            if chemin.is_dir() {
                dossiers.push(chemin);
            } else if chemin.extension().is_some_and(|x| x == "rs") {
                let nom = chemin.file_stem().unwrap_or_default().to_string_lossy();
                let texte = fs::read_to_string(&chemin).expect("source lisible");
                trouves.entry(nom.into_owned()).or_default().push(texte);
            }
        }
    }
    trouves
}

/// Les routes à identifiant d'un fichier, avec leur corps.
fn routes(source: &str) -> Vec<(String, String)> {
    fonctions(source)
        .into_iter()
        .filter(|(_, sig, _)| {
            sig.starts_with("pub async fn ")
                && sig.contains("AuthenticatedUser")
                && sig.contains("Path<")
        })
        .map(|(nom, _, corps)| (nom, corps))
        .collect()
}

/// Les routes qu'aucune garde de périmètre ne borne.
fn sans_garde(source: &str) -> Vec<String> {
    routes(source)
        .into_iter()
        .filter(|(_, corps)| !GARDES_DE_PERIMETRE.iter().any(|g| appelle(corps, g)))
        .map(|(nom, _)| nom)
        .collect()
}

fn releve(sources: &BTreeMap<String, Vec<String>>) -> Vec<String> {
    sources
        .iter()
        .filter(|(fichier, _)| fichier.contains("_handlers"))
        .flat_map(|(fichier, textes)| {
            textes
                .iter()
                .flat_map(|t| sans_garde(t))
                .map(move |route| format!("{fichier}::{route}"))
        })
        .collect()
}

fn corps_de(sources: &BTreeMap<String, Vec<String>>, chemin: &str) -> Option<String> {
    let (fichier, nom) = chemin.trim().split_once("::")?;
    let [texte] = sources.get(fichier)?.as_slice() else {
        return None;
    };
    let corps: Vec<String> = fonctions(texte)
        .into_iter()
        .filter(|(n, _, _)| n == nom)
        .map(|(_, _, corps)| corps)
        .collect();
    match corps.as_slice() {
        [seul] => Some(seul.clone()),
        _ => None,
    }
}

/// Pourquoi une exception ne tient pas, ou `None` si sa preuve est relue.
fn refus(sources: &BTreeMap<String, Vec<String>>, exception: &Exception) -> Option<String> {
    let (route, chaine, preuve) = *exception;
    if !FORMES_ADMISES.iter().any(|f| preuve.contains(f)) {
        return Some("la preuve ne rapproche rien de l'appelant".to_string());
    }
    let Some(mut corps) = corps_de(sources, route) else {
        return Some("la route est introuvable".to_string());
    };
    for etape in chaine.split('>').filter(|e| !e.trim().is_empty()) {
        let nom = etape.trim().rsplit("::").next().unwrap_or("");
        if !appelle(&corps, nom) {
            return Some(format!("{nom} n'est pas appelée"));
        }
        let Some(suivant) = corps_de(sources, etape) else {
            return Some(format!("{} est introuvable", etape.trim()));
        };
        corps = suivant;
    }
    match corps.contains(preuve) {
        true => None,
        false => Some("le contrôle annoncé n'est plus dans le code".to_string()),
    }
}

/// Le message d'échec. En CI, jamais un nom de route.
fn message(routes: &[String], liste_demandee: bool, en_ci: bool) -> String {
    let n = routes.len();
    let tete = format!(
        "{n} routes à identifiant sans contrôle de périmètre, {NON_CLOISONNEES} attendues.\n\
         En plus : la nouvelle route doit appeler une garde de périmètre.\n\
         En moins : abaisser NON_CLOISONNEES dans le même commit."
    );
    match (en_ci, liste_demandee) {
        (true, _) => format!("{tete}\nLa liste s'obtient en local, pas dans un journal public."),
        (false, false) => format!("{tete}\nLa liste : PERIMETRE_LISTE=1."),
        (false, true) => format!("{tete}\n  {}", routes.join("\n  ")),
    }
}

fn definie(nom: &str) -> bool {
    std::env::var(nom).is_ok_and(|v| !v.is_empty() && v != "false" && v != "0")
}

const ROUTE: &str = "#[put(\"/x/{id}\")]
pub async fn modifier(
    user: AuthenticatedUser,
    id: web::Path<Uuid>,
) -> impl Responder {
    CORPS
    HttpResponse::Ok().finish()
}
";

fn route(corps: &str) -> String {
    ROUTE.replace("CORPS", corps)
}

fn un_fichier(source: &str) -> BTreeMap<String, Vec<String>> {
    BTreeMap::from([("x_handlers".to_string(), vec![source.to_string()])])
}

/// @happy — le dépôt est au nombre mesuré, et une route aux deux contrôles
/// n'est pas comptée.
#[test]
fn happy_le_nombre_de_routes_non_cloisonnees_est_exact() {
    let deux = "if let Some(r) = verify_syndic_role(&user) { return r; }
    verify_building_org_access(&user, *id).await?;";
    assert!(sans_garde(&route(deux)).is_empty());

    let sources = sources();
    let total: usize = sources
        .iter()
        .filter(|(f, _)| f.contains("_handlers"))
        .flat_map(|(_, textes)| textes)
        .map(|t| routes(t).len())
        .sum();
    assert!(
        total > 300,
        "{total} routes lues : le relevé ne lit plus rien"
    );

    let comptees: Vec<String> = releve(&sources)
        .into_iter()
        .filter(|r| !EXCEPTIONS.iter().any(|(route, _, _)| route == r))
        .collect();
    assert!(
        comptees.len() == NON_CLOISONNEES,
        "{}",
        message(
            &comptees,
            definie("PERIMETRE_LISTE"),
            definie("CI") || definie("GITHUB_ACTIONS")
        )
    );
}

/// @negative — un rôle, une organisation présente, un nom en `verify_` ou une
/// garde citée en commentaire ne bornent rien.
/// Exigence SEC-019.
#[test]
fn negative_le_role_seul_est_compte() {
    for seul in [
        "if let Some(r) = verify_syndic_role(&user) { return r; }",
        "let org = user.require_organization()?;",
        "if !user.is_superadmin() && user.role != \"syndic\" { return refus(); }",
        "verify_quelque_chose(&user);",
        "// verify_building_org_access(&user, *id)",
        "faux_verify_org_access(&user);",
    ] {
        assert_eq!(sans_garde(&route(seul)), ["modifier"], "{seul}");
    }
}

/// @edge — une exception tient par une preuve relue, jamais par une phrase.
#[test]
fn edge_une_exception_sans_preuve_est_refusee() {
    let sources = sources();
    let releve = releve(&sources);
    let mut vues = Vec::new();
    let mut fautives = Vec::new();
    for exception in EXCEPTIONS {
        let route = exception.0;
        if vues.contains(&route) {
            fautives.push(format!("{route} : inscrite deux fois"));
        }
        vues.push(route);
        if !releve.iter().any(|r| r == route) {
            fautives.push(format!("{route} : n'a plus besoin d'exception"));
        }
        if let Some(motif) = refus(&sources, exception) {
            fautives.push(format!("{route} : {motif}"));
        }
    }
    assert!(fautives.is_empty(), "\n  {}", fautives.join("\n  "));

    let code = route("service.basculer(*id, user.organization_id).await?;");
    let fichier = un_fichier(&code);
    for (chaine, preuve) in [
        // La raison des trois anciennes exceptions : un argument transmis.
        ("", "service.basculer(*id, user.organization_id)"),
        ("", "x.organization_id != org"),
        ("ailleurs::autre", "x.organization_id != org"),
        ("x_handlers::basculer", "x.organization_id != org"),
    ] {
        let exception = ("x_handlers::modifier", chaine, preuve);
        assert!(refus(&fichier, &exception).is_some(), "{chaine} {preuve}");
    }
    let absente = ("x_handlers::absente", "", "x.organization_id != org");
    assert!(refus(&fichier, &absente).is_some());

    let tenue = route("if x.organization_id\n        != org { return refus(); }");
    let exception = ("x_handlers::modifier", "", "x.organization_id != org");
    assert_eq!(refus(&un_fichier(&tenue), &exception), None);
}

/// @security — la liste est fermée et chaque garde y compare vraiment.
#[test]
fn security_chaque_garde_compare_vraiment() {
    let definitions: Vec<(String, String, String)> = sources()
        .values()
        .flatten()
        .flat_map(|t| fonctions(t))
        .collect();
    for garde in GARDES_DE_PERIMETRE {
        let corps: Vec<&String> = definitions
            .iter()
            .filter(|(nom, _, _)| nom == garde)
            .map(|(_, _, corps)| corps)
            .collect();
        assert!(!corps.is_empty(), "{garde} n'existe pas");
        for c in corps {
            let delegue = GARDES_DE_PERIMETRE
                .iter()
                .any(|g| g != garde && appelle(c, g));
            let compare = c.contains("organization_id ==") || c.contains("== resource_org_id");
            let titulaire = c.contains("own_owner_ids(");
            assert!(
                delegue || compare || titulaire,
                "{garde} ne rapproche pas la ressource de l'appelant"
            );
        }
    }
}

/// @security — un journal public ne nomme aucune route.
#[test]
fn security_la_ci_ne_nomme_aucune_route() {
    let routes = ["x_handlers::modifier".to_string()];
    for liste_demandee in [true, false] {
        assert!(!message(&routes, liste_demandee, true).contains("modifier"));
    }
    assert!(!message(&routes, false, false).contains("modifier"));
    assert!(message(&routes, true, false).contains("modifier"));
}
