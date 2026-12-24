// E2E tests for État Daté HTTP endpoints (Issue #80)
// Tests focus on HTTP layer: endpoints, auth, JSON serialization
// Belgian legal requirement: État Daté required for ALL property sales (Article 577-2 Civil Code)

mod common;

use actix_web::http::{header, Method};
use actix_web::{test, App};
use chrono::Utc;
use koprogo_api::application::dto::{CreateEtatDateRequest, CreateOwnerDto};
use koprogo_api::domain::entities::EtatDateLanguage;
use koprogo_api::infrastructure::web::{configure_routes, AppState};
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

type Etat = actix_web::web::Data<AppState>;

/// Un lot et son copropriétaire actif : (immeuble, lot).
async fn lot_occupe(app_state: &Etat, org_id: Uuid) -> (Uuid, Uuid) {
    let building_id = common::create_test_building(app_state, org_id).await;
    let unit_id = common::create_test_unit(app_state, building_id).await;

    let owner = app_state
        .owner_use_cases
        .create_owner(CreateOwnerDto {
            organization_id: org_id.to_string(),
            first_name: "Jean".to_string(),
            last_name: "Dupont".to_string(),
            email: format!("owner-{}@example.com", Uuid::new_v4()),
            phone: None,
            address: "Rue E2E 1".to_string(),
            city: "Bruxelles".to_string(),
            postal_code: "1000".to_string(),
            country: "Belgium".to_string(),
            user_id: None,
        })
        .await
        .expect("lot_occupe: create_owner failed");
    let owner_id = Uuid::parse_str(&owner.id).expect("parse owner_id");

    app_state
        .unit_owner_use_cases
        .add_owner_to_unit(unit_id, owner_id, rust_decimal_macros::dec!(1.0), true)
        .await
        .expect("lot_occupe: add_owner_to_unit failed");

    (building_id, unit_id)
}

/// Crée un état daté réel (building + unit + owner) pour les tests du lien
/// notaire (#845 / ADR 0048 / ADR 0051). Retourne (syndic_token, etat_date_id,
/// reference_number).
///
/// L'état daté n'est pas une fixture triviale : `create_etat_date` exige un
/// lot réel (FK) ET au moins un copropriétaire actif dessus (« Unit has no
/// active owners »). Un `Uuid::new_v4()` inventé échoue à l'insertion, pas au
/// contrôle qu'on cherche à tester — c'est ce qui rendait l'ancien
/// `test_get_etat_date_by_reference_number` incapable de prouver quoi que ce
/// soit (aucune assertion de statut, référence jamais créée).
async fn create_notary_link_fixture(app_state: &Etat, org_id: Uuid) -> (String, Uuid, String) {
    let syndic_token = common::register_and_login_with_role(app_state, org_id, "syndic").await;
    let (building_id, unit_id) = lot_occupe(app_state, org_id).await;

    let etat_date = app_state
        .etat_date_use_cases
        .create_etat_date(CreateEtatDateRequest {
            organization_id: org_id,
            building_id,
            unit_id,
            reference_date: Utc::now(),
            language: EtatDateLanguage::Fr,
            notary_name: "Me Dupont".to_string(),
            notary_email: "dupont@notaire.be".to_string(),
            notary_phone: None,
        })
        .await
        .expect("create_notary_link_fixture: create_etat_date failed");

    (syndic_token, etat_date.id, etat_date.reference_number)
}

// ============================================================================
// #845 / ADR 0048 / ADR 0051 — lien notaire pour `GET /etats-dates/reference/*`
//
// Multi-rôle (CRITICAL.md #9) : le syndic (authentifié) émet/renouvelle/
// révoque le lien ; le notaire (jamais authentifié — c'est tout le point du
// lien) le consomme. Pas un seul login pour tout le scénario.
// ============================================================================

#[actix_web::test]
#[serial]
async fn happy_syndic_issues_link_and_notary_reads_the_etat_date_repeatedly() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (syndic_token, etat_date_id, reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Le syndic émet le lien.
    let req = test::TestRequest::post()
        .uri(&format!("/api/v1/etats-dates/{}/notary-link", etat_date_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 201, "issue notary link should succeed");
    let body: serde_json::Value = test::read_body_json(resp).await;
    let token = body["token"]
        .as_str()
        .expect("clear token present")
        .to_string();

    // Le notaire, sans compte et sans jeton JWT, lit l'état daté via son lien
    // — deux fois : ADR 0051 exige le multi-lecture, pas l'usage unique des
    // liens magiques génériques.
    for _ in 0..2 {
        let req = test::TestRequest::get()
            .uri(&format!(
                "/api/v1/etats-dates/reference/{}?token={}",
                reference_number, token
            ))
            .to_request();
        let resp = test::call_service(&app, req).await;
        assert_eq!(
            resp.status(),
            200,
            "le jeton doit rester valide sur relecture"
        );
    }
}

#[actix_web::test]
#[serial]
async fn negative_reading_without_a_token_is_refused_before_reaching_the_use_case() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_syndic_token, _etat_date_id, reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::get()
        .uri(&format!(
            "/api/v1/etats-dates/reference/{}",
            reference_number
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        403,
        "sans jeton, la lecture doit être refusée — un UUID/référence deviné ne suffit plus"
    );
}

#[actix_web::test]
#[serial]
async fn negative_unknown_reference_number_is_404_not_a_panic() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::get()
        .uri("/api/v1/etats-dates/reference/ED-INCONNUE-000?token=whatever")
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 404);
}

#[actix_web::test]
#[serial]
async fn negative_malformed_token_is_refused_typed_not_a_panic() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_syndic_token, _etat_date_id, reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::get()
        .uri(&format!(
            "/api/v1/etats-dates/reference/{}?token=%20%20%20",
            reference_number
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 403);
}

#[actix_web::test]
#[serial]
async fn edge_renewing_the_link_extends_validity_and_the_same_token_still_opens_it() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (syndic_token, etat_date_id, reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::post()
        .uri(&format!("/api/v1/etats-dates/{}/notary-link", etat_date_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    let body: serde_json::Value = test::read_body_json(resp).await;
    let token = body["token"].as_str().unwrap().to_string();
    let expires_at_before = body["expires_at"].as_str().unwrap().to_string();

    let req = test::TestRequest::put()
        .uri(&format!(
            "/api/v1/etats-dates/{}/notary-link/renew",
            etat_date_id
        ))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 200);
    let renew_body: serde_json::Value = test::read_body_json(resp).await;
    let expires_at_after = renew_body["expires_at"].as_str().unwrap().to_string();
    assert!(
        expires_at_after > expires_at_before,
        "le renouvellement doit repousser l'échéance"
    );

    // Même jeton qu'à l'émission — le renouvellement ne le change pas.
    let req = test::TestRequest::get()
        .uri(&format!(
            "/api/v1/etats-dates/reference/{}?token={}",
            reference_number, token
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 200);
}

#[actix_web::test]
#[serial]
async fn security_token_scoped_to_another_etat_date_does_not_open_this_one() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (syndic_token, etat_date_id_a, _reference_a) =
        create_notary_link_fixture(&app_state, org_id).await;
    let (_syndic_token_b, _etat_date_id_b, reference_b) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::post()
        .uri(&format!(
            "/api/v1/etats-dates/{}/notary-link",
            etat_date_id_a
        ))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    let body: serde_json::Value = test::read_body_json(resp).await;
    let token_a = body["token"].as_str().unwrap().to_string();

    // Le jeton de A ne doit pas ouvrir la référence B.
    let req = test::TestRequest::get()
        .uri(&format!(
            "/api/v1/etats-dates/reference/{}?token={}",
            reference_b, token_a
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 403);
}

#[actix_web::test]
#[serial]
async fn security_a_revoked_link_no_longer_opens_the_etat_date() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (syndic_token, etat_date_id, reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::post()
        .uri(&format!("/api/v1/etats-dates/{}/notary-link", etat_date_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    let body: serde_json::Value = test::read_body_json(resp).await;
    let token = body["token"].as_str().unwrap().to_string();

    let req = test::TestRequest::delete()
        .uri(&format!("/api/v1/etats-dates/{}/notary-link", etat_date_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", syndic_token)))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 204);

    let req = test::TestRequest::get()
        .uri(&format!(
            "/api/v1/etats-dates/reference/{}?token={}",
            reference_number, token
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(resp.status(), 403);
}

#[actix_web::test]
#[serial]
async fn security_a_syndic_from_another_organization_cannot_issue_a_link() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_syndic_token, etat_date_id, _reference_number) =
        create_notary_link_fixture(&app_state, org_id).await;

    let other_org_id = common::create_test_organization(&app_state).await;
    let other_syndic_token =
        common::register_and_login_with_role(&app_state, other_org_id, "syndic").await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let req = test::TestRequest::post()
        .uri(&format!("/api/v1/etats-dates/{}/notary-link", etat_date_id))
        .insert_header((
            header::AUTHORIZATION,
            format!("Bearer {}", other_syndic_token),
        ))
        .to_request();
    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        403,
        "un syndic d'une autre organisation ne peut pas émettre de lien pour cet état daté"
    );
}

// ── Le cycle d'un état daté : demandé, en cours, généré, délivré ───────────

async fn appeler(
    etat: &Etat,
    jeton: &str,
    methode: Method,
    chemin: &str,
    corps: Option<Value>,
) -> (u16, Value) {
    common::appeler(etat, methode, chemin, Some(jeton), corps).await
}

#[actix_web::test]
#[serial]
async fn happy_la_demande_d_un_notaire_ouvre_un_etat_date() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let syndic = common::register_and_login_with_role(&etat, org_id, "syndic").await;
    let (immeuble, lot) = lot_occupe(&etat, org_id).await;
    let demande = json!({
        "building_id": immeuble,
        "unit_id": lot,
        "reference_date": Utc::now().to_rfc3339(),
        "language": "fr",
        "notary_name": "Me Démonstration",
        "notary_email": "notaire@example.com"
    });

    let (statut, cree) = appeler(
        &etat,
        &syndic,
        Method::POST,
        "/etats-dates",
        Some(demande.clone()),
    )
    .await;
    assert_eq!(statut, 201, "{cree}");
    assert_eq!(cree["status"], "requested");
    assert_eq!(cree["unit_id"], json!(lot));

    // Sans langue, la demande est illisible : le document part au notaire.
    let mut sans_langue = demande;
    sans_langue
        .as_object_mut()
        .expect("un objet")
        .remove("language");
    let (statut, corps) = appeler(
        &etat,
        &syndic,
        Method::POST,
        "/etats-dates",
        Some(sans_langue),
    )
    .await;
    assert_eq!(statut, 400, "{corps}");
}

#[actix_web::test]
#[serial]
async fn happy_un_etat_date_va_de_la_demande_a_la_remise() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let (syndic, id, _) = create_notary_link_fixture(&etat, org_id).await;
    let chemin = format!("/etats-dates/{id}");

    for (suffixe, corps, attendu) in [
        ("mark-in-progress", None, "in_progress"),
        (
            "financial",
            Some(json!({
                "owner_balance": "1500.00",
                "arrears_amount": "0.00",
                "monthly_provision_amount": "125.50",
                "total_balance": "1500.00",
                "approved_works_unpaid": "5000.00"
            })),
            "in_progress",
        ),
        (
            "additional-data",
            Some(json!({ "additional_data": { "observations": "Ascenseur à rénover" } })),
            "in_progress",
        ),
        (
            "mark-generated",
            Some(json!({ "pdf_file_path": "/documents/etat-date.pdf" })),
            "generated",
        ),
        ("mark-delivered", None, "delivered"),
    ] {
        let geste = format!("{chemin}/{suffixe}");
        let (statut, corps) = appeler(&etat, &syndic, Method::PUT, &geste, corps).await;
        assert_eq!(statut, 200, "{suffixe} : {corps}");
        let (statut, relu) = appeler(&etat, &syndic, Method::GET, &chemin, None).await;
        assert_eq!(statut, 200, "{relu}");
        assert_eq!(relu["status"], attendu, "{suffixe}");
    }

    let (_, relu) = appeler(&etat, &syndic, Method::GET, &chemin, None).await;
    assert_eq!(relu["monthly_provision_amount"], "125.50");
    assert_eq!(relu["approved_works_unpaid"], "5000.00");
    assert_eq!(
        relu["additional_data"]["observations"],
        "Ascenseur à rénover"
    );
    assert_eq!(relu["pdf_file_path"], "/documents/etat-date.pdf");
    assert!(relu["delivered_date"].is_string(), "{relu}");
}

#[actix_web::test]
#[serial]
async fn negative_un_etat_date_non_genere_ne_se_remet_pas() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let (syndic, id, _) = create_notary_link_fixture(&etat, org_id).await;
    let chemin = format!("/etats-dates/{id}");

    let remise = format!("{chemin}/mark-delivered");
    let (statut, corps) = appeler(&etat, &syndic, Method::PUT, &remise, None).await;
    assert_eq!(statut, 400, "{corps}");
    // Les données additionnelles sont un objet, pas une liste.
    let ajout = format!("{chemin}/additional-data");
    let liste = json!({ "additional_data": ["règlement"] });
    let (statut, corps) = appeler(&etat, &syndic, Method::PUT, &ajout, Some(liste)).await;
    assert_eq!(statut, 400, "{corps}");

    let (_, relu) = appeler(&etat, &syndic, Method::GET, &chemin, None).await;
    assert_eq!(relu["status"], "requested");
}

/// Art. 3.94 § 1er CC : quinze jours pour répondre. La péremption, elle,
/// court sur quatre-vingt-dix jours depuis la date de référence.
#[actix_web::test]
#[serial]
async fn edge_le_retard_et_la_peremption_se_comptent_en_jours() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let (syndic, id, _) = create_notary_link_fixture(&etat, org_id).await;

    for (liste, vieillir) in [
        (
            "/etats-dates/overdue",
            "UPDATE etats_dates SET requested_date = NOW() - INTERVAL '16 days' WHERE id = $1",
        ),
        (
            "/etats-dates/expired",
            "UPDATE etats_dates SET reference_date = NOW() - INTERVAL '91 days' WHERE id = $1",
        ),
    ] {
        let (statut, corps) = appeler(&etat, &syndic, Method::GET, liste, None).await;
        assert_eq!(statut, 200, "{corps}");
        assert_eq!(corps, json!([]), "{liste} avant l'échéance");

        sqlx::query(vieillir)
            .bind(id)
            .execute(&etat.pool)
            .await
            .expect("vieillir l'état daté");
        let (statut, corps) = appeler(&etat, &syndic, Method::GET, liste, None).await;
        assert_eq!(statut, 200, "{corps}");
        assert_eq!(corps.as_array().map(Vec::len), Some(1), "{liste}");
        assert_eq!(corps[0]["id"], json!(id));
    }
}

#[actix_web::test]
#[serial]
async fn happy_les_statistiques_comptent_les_demandes_du_cabinet() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let (syndic, _, _) = create_notary_link_fixture(&etat, org_id).await;
    let (statut, stats) = appeler(&etat, &syndic, Method::GET, "/etats-dates/stats", None).await;
    assert_eq!(statut, 200, "{stats}");
    assert_eq!(stats["total_requests"], 1);
    assert_eq!(stats["requested_count"], 1);
    assert_eq!(stats["delivered_count"], 0);
}
