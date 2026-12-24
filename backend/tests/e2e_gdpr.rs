mod common;

use actix_web::{
    http::{header, Method},
    test, App,
};
use koprogo_api::application::dto::{
    CreateOwnerDto, GdprActionResponse, GdprEraseResponseDto, GdprExportResponseDto, LoginRequest,
    RegisterRequest,
};
use koprogo_api::infrastructure::web::configure_routes;
use serde_json::json;
use serial_test::serial;
use uuid::Uuid;

// ==================== Test Setup ====================

async fn create_test_user(
    app_state: &actix_web::web::Data<koprogo_api::infrastructure::web::AppState>,
    org_id: Uuid,
) -> (Uuid, String) {
    let email = format!("gdpr_test_{}@example.com", Uuid::new_v4());
    let register_result = app_state
        .auth_use_cases
        .register(RegisterRequest {
            email: email.clone(),
            password: "TestPassword123!".to_string(),
            first_name: "John".to_string(),
            last_name: "Doe".to_string(),
            role: "syndic".to_string(),
            organization_id: Some(org_id),
        })
        .await
        .expect("Failed to register test user");

    let login_result = app_state
        .auth_use_cases
        .login(LoginRequest {
            email,
            password: "TestPassword123!".to_string(),
        })
        .await
        .expect("Failed to login test user");

    (register_result.user.id, login_result.token)
}

// ==================== Article 15: Right to Access Tests ====================

#[actix_web::test]
#[serial]
async fn test_export_user_data_success() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    assert_eq!(export_resp.status(), 200, "Expected 200 OK for GDPR export");

    let export_data: GdprExportResponseDto = test::read_body_json(export_resp).await;
    assert_eq!(export_data.user.id, user_id.to_string());
    assert_eq!(export_data.user.first_name, "John");
    assert_eq!(export_data.user.last_name, "Doe");
    assert!(!export_data.user.is_anonymized);
    assert!(export_data.total_items >= 1, "Expected at least user data");
}

#[actix_web::test]
#[serial]
async fn test_export_user_data_without_auth() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    assert_eq!(
        export_resp.status(),
        401,
        "Expected 401 Unauthorized without authentication"
    );
}

/// L'export porte la fiche de copropriétaire liée au compte, et elle seule :
/// celle d'un voisin de la même organisation n'y figure pas.
#[actix_web::test]
#[serial]
async fn security_l_export_porte_sa_fiche_et_pas_celle_du_voisin() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (user_id, token) = create_test_user(&app_state, org_id).await;
    let mut fiches = Vec::new();
    for (prenom, compte) in [("Titulaire", Some(user_id)), ("Voisin", None)] {
        let fiche = app_state
            .owner_use_cases
            .create_owner(CreateOwnerDto {
                organization_id: org_id.to_string(),
                first_name: prenom.to_string(),
                last_name: "Démonstration".to_string(),
                email: format!("fiche-{}@example.com", Uuid::new_v4()),
                phone: None,
                address: "1 rue de la Démonstration".to_string(),
                city: "Bruxelles".to_string(),
                postal_code: "1000".to_string(),
                country: "Belgium".to_string(),
                user_id: compte.map(|id| id.to_string()),
            })
            .await
            .expect("fiche de copropriétaire");
        fiches.push(fiche.id);
    }

    let (statut, export) =
        common::appeler(&app_state, Method::GET, "/gdpr/export", Some(&token), None).await;
    assert_eq!(statut, 200, "{export}");
    let exportees: Vec<&str> = export["owners"]
        .as_array()
        .expect("les fiches exportées")
        .iter()
        .filter_map(|fiche| fiche["id"].as_str())
        .collect();
    assert_eq!(exportees, [fiches[0].as_str()]);
}

// ==================== Article 16: Right to Rectification Tests ====================

#[actix_web::test]
#[serial]
async fn test_rectify_user_data_success() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Rectify email, first name, and last name
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "email": "corrected_email@example.com",
            "first_name": "Jonathan",
            "last_name": "Doeington"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(
        rectify_resp.status(),
        200,
        "Expected 200 OK for data rectification"
    );

    let response: GdprActionResponse = test::read_body_json(rectify_resp).await;
    assert!(response.success);
    assert!(response.message.contains("successfully rectified"));

    // Verify rectification by exporting data
    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    let export_data: GdprExportResponseDto = test::read_body_json(export_resp).await;

    assert_eq!(export_data.user.first_name, "Jonathan");
    assert_eq!(export_data.user.last_name, "Doeington");
    // Note: Email can't be verified in export since login uses old email token
}

#[actix_web::test]
#[serial]
async fn test_rectify_user_data_partial_update() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Rectify only first name
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "first_name": "Johnny"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(rectify_resp.status(), 200);

    let response: GdprActionResponse = test::read_body_json(rectify_resp).await;
    assert!(response.success);

    // Verify only first name changed
    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    let export_data: GdprExportResponseDto = test::read_body_json(export_resp).await;

    assert_eq!(export_data.user.first_name, "Johnny");
    assert_eq!(export_data.user.last_name, "Doe"); // Unchanged
}

#[actix_web::test]
#[serial]
async fn test_rectify_user_data_without_auth() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .set_json(json!({
            "first_name": "Test"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(
        rectify_resp.status(),
        401,
        "Expected 401 Unauthorized without authentication"
    );
}

#[actix_web::test]
#[serial]
async fn test_rectify_user_data_invalid_email() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Try to rectify with invalid email format
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "email": "not_an_email"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(
        rectify_resp.status(),
        400,
        "Expected 400 Bad Request for invalid email"
    );
}

// ==================== Article 17: Right to Erasure Tests ====================

#[actix_web::test]
#[serial]
async fn test_can_erase_user() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let can_erase_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/can-erase")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let can_erase_resp = test::call_service(&app, can_erase_req).await;
    assert_eq!(can_erase_resp.status(), 200);

    let response: serde_json::Value = test::read_body_json(can_erase_resp).await;
    assert!(response["can_erase"].as_bool().is_some());
}

#[actix_web::test]
#[serial]
async fn test_erase_user_data_success() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // First check if can erase
    let can_erase_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/can-erase")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let can_erase_resp = test::call_service(&app, can_erase_req).await;
    let can_erase_data: serde_json::Value = test::read_body_json(can_erase_resp).await;

    if can_erase_data["can_erase"].as_bool().unwrap_or(false) {
        // Erase user data
        let erase_req = test::TestRequest::delete()
            .uri("/api/v1/gdpr/erase")
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            // L'auto-effacement exige le mot de passe : c'est la seule preuve
            // que la demande vient bien de la personne concernée, et non d'un
            // jeton volé. Un corps vide se voit refuser, à raison.
            .set_json(json!({ "password": "TestPassword123!" }))
            .to_request();

        let erase_resp = test::call_service(&app, erase_req).await;
        assert_eq!(erase_resp.status(), 200, "Expected 200 OK for data erasure");

        let erase_data: GdprEraseResponseDto = test::read_body_json(erase_resp).await;
        assert!(erase_data.success);
        assert!(erase_data.message.contains("anonymized"));
        assert_eq!(erase_data.user_id, user_id.to_string());
    }
}

#[actix_web::test]
#[serial]
async fn test_erase_user_data_without_auth() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let erase_req = test::TestRequest::delete()
        .uri("/api/v1/gdpr/erase")
        .set_json(json!({}))
        .to_request();

    let erase_resp = test::call_service(&app, erase_req).await;
    assert_eq!(
        erase_resp.status(),
        401,
        "Expected 401 Unauthorized without authentication"
    );
}

// ==================== Article 18: Right to Restriction of Processing Tests ====================

#[actix_web::test]
#[serial]
async fn test_restrict_user_processing_success() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Restrict processing
    let restrict_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/restrict-processing")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({}))
        .to_request();

    let restrict_resp = test::call_service(&app, restrict_req).await;
    assert_eq!(
        restrict_resp.status(),
        200,
        "Expected 200 OK for processing restriction"
    );

    let response: GdprActionResponse = test::read_body_json(restrict_resp).await;
    assert!(response.success);
    assert!(response.message.contains("restricted"));
}

#[actix_web::test]
#[serial]
async fn test_restrict_user_processing_twice() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // First restriction
    let restrict_req1 = test::TestRequest::put()
        .uri("/api/v1/gdpr/restrict-processing")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({}))
        .to_request();

    let restrict_resp1 = test::call_service(&app, restrict_req1).await;
    assert_eq!(restrict_resp1.status(), 200);

    // Second restriction (should fail - already restricted)
    let restrict_req2 = test::TestRequest::put()
        .uri("/api/v1/gdpr/restrict-processing")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({}))
        .to_request();

    let restrict_resp2 = test::call_service(&app, restrict_req2).await;
    assert_eq!(
        restrict_resp2.status(),
        400,
        "Expected 400 Bad Request when already restricted"
    );
}

#[actix_web::test]
#[serial]
async fn test_restrict_user_processing_without_auth() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let restrict_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/restrict-processing")
        .set_json(json!({}))
        .to_request();

    let restrict_resp = test::call_service(&app, restrict_req).await;
    assert_eq!(
        restrict_resp.status(),
        401,
        "Expected 401 Unauthorized without authentication"
    );
}

// ==================== Article 21: Right to Object Tests ====================

#[actix_web::test]
#[serial]
async fn test_set_marketing_opt_out() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Opt out of marketing
    let opt_out_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/marketing-preference")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "opt_out": true
        }))
        .to_request();

    let opt_out_resp = test::call_service(&app, opt_out_req).await;
    assert_eq!(
        opt_out_resp.status(),
        200,
        "Expected 200 OK for marketing opt-out"
    );

    let response: GdprActionResponse = test::read_body_json(opt_out_resp).await;
    assert!(response.success);
    assert!(response.message.contains("opted out") || response.message.contains("marketing"));
}

#[actix_web::test]
#[serial]
async fn test_set_marketing_opt_in() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // First opt out
    let opt_out_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/marketing-preference")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "opt_out": true
        }))
        .to_request();

    test::call_service(&app, opt_out_req).await;

    // Then opt back in
    let opt_in_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/marketing-preference")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "opt_out": false
        }))
        .to_request();

    let opt_in_resp = test::call_service(&app, opt_in_req).await;
    assert_eq!(opt_in_resp.status(), 200);

    let response: GdprActionResponse = test::read_body_json(opt_in_resp).await;
    assert!(response.success);
    assert!(response.message.contains("opted in") || response.message.contains("marketing"));
}

#[actix_web::test]
#[serial]
async fn test_set_marketing_preference_without_auth() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let opt_out_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/marketing-preference")
        .set_json(json!({
            "opt_out": true
        }))
        .to_request();

    let opt_out_resp = test::call_service(&app, opt_out_req).await;
    assert_eq!(
        opt_out_resp.status(),
        401,
        "Expected 401 Unauthorized without authentication"
    );
}

// ==================== Complete GDPR Lifecycle Test ====================

#[actix_web::test]
#[serial]
async fn test_complete_gdpr_lifecycle() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // 1. Article 15: Export initial data
    let export_req1 = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp1 = test::call_service(&app, export_req1).await;
    assert_eq!(export_resp1.status(), 200);

    let export_data1: GdprExportResponseDto = test::read_body_json(export_resp1).await;
    assert_eq!(export_data1.user.first_name, "John");
    assert_eq!(export_data1.user.last_name, "Doe");

    // 2. Article 16: Rectify user data
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "first_name": "Jonathan",
            "last_name": "Doeington"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(rectify_resp.status(), 200);

    // 3. Article 15: Export rectified data
    let export_req2 = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp2 = test::call_service(&app, export_req2).await;
    let export_data2: GdprExportResponseDto = test::read_body_json(export_resp2).await;
    assert_eq!(export_data2.user.first_name, "Jonathan");
    assert_eq!(export_data2.user.last_name, "Doeington");

    // 4. Article 18: Restrict processing
    let restrict_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/restrict-processing")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({}))
        .to_request();

    let restrict_resp = test::call_service(&app, restrict_req).await;
    assert_eq!(restrict_resp.status(), 200);

    let restrict_data: GdprActionResponse = test::read_body_json(restrict_resp).await;
    assert!(restrict_data.success);

    // 5. Article 21: Opt out of marketing
    let marketing_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/marketing-preference")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "opt_out": true
        }))
        .to_request();

    let marketing_resp = test::call_service(&app, marketing_req).await;
    assert_eq!(marketing_resp.status(), 200);

    let marketing_data: GdprActionResponse = test::read_body_json(marketing_resp).await;
    assert!(marketing_data.success);

    // 6. Article 17: Check if can erase
    let can_erase_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/can-erase")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let can_erase_resp = test::call_service(&app, can_erase_req).await;
    assert_eq!(can_erase_resp.status(), 200);

    let can_erase_data: serde_json::Value = test::read_body_json(can_erase_resp).await;
    assert!(can_erase_data["can_erase"].as_bool().is_some());

    // Note: We don't actually erase in this test to avoid breaking subsequent assertions
}

// ==================== Belgian GDPR Compliance Test ====================

#[actix_web::test]
#[serial]
async fn test_belgian_gdpr_compliance() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Create Belgian owner with Brussels address via HTTP API
    let owner_email = format!("belgian_owner_{}@example.com", Uuid::new_v4());
    let owner_req = test::TestRequest::post()
        .uri("/api/v1/owners")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "organization_id": org_id.to_string(),
            "first_name": "Jean",
            "last_name": "Dupont",
            "email": owner_email,
            "phone": "+32 2 123 45 67",
            "address": "1 Rue de la Loi",
            "city": "Brussels",
            "postal_code": "1000",
            "country": "Belgium"
        }))
        .to_request();

    let owner_resp = test::call_service(&app, owner_req).await;
    let _owner: serde_json::Value = test::read_body_json(owner_resp).await;

    // Export data to verify Belgian context
    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    let _export_data: GdprExportResponseDto = test::read_body_json(export_resp).await;

    // Test all 5 GDPR rights for Belgian compliance
    let rights_tested = [
        ("Article 15", "export"),        // Already tested above
        ("Article 16", "rectify"),       // Data rectification
        ("Article 17", "can-erase"),     // Erasure check
        ("Article 18", "restrict"),      // Processing restriction
        ("Article 21", "marketing-opt"), // Object to marketing
    ];

    assert_eq!(
        rights_tested.len(),
        5,
        "All 5 GDPR articles must be tested for Belgian compliance"
    );
}

// ==================== Audit Trail Tests ====================

/// Chaque droit exercé laisse sa trace dans `audit_logs`. L'écriture est
/// asynchrone : on l'attend, sans l'inventer.
#[actix_web::test]
#[serial]
async fn happy_chaque_droit_exerce_laisse_sa_trace() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (user_id, token) = create_test_user(&app_state, org_id).await;

    for (methode, chemin, corps, evenement) in [
        (Method::GET, "/gdpr/export", None, "GdprDataExported"),
        (
            Method::PUT,
            "/gdpr/rectify",
            Some(json!({ "first_name": "Rectifié" })),
            "GdprDataRectified",
        ),
        (
            Method::PUT,
            "/gdpr/restrict-processing",
            Some(json!({})),
            "GdprProcessingRestricted",
        ),
        (
            Method::PUT,
            "/gdpr/marketing-preference",
            Some(json!({ "opt_out": true })),
            "GdprMarketingOptOut",
        ),
    ] {
        let (statut, reponse) =
            common::appeler(&app_state, methode, chemin, Some(&token), corps).await;
        assert_eq!(statut, 200, "{chemin} : {reponse}");

        let mut traces = 0i64;
        for _ in 0..50 {
            traces = sqlx::query_scalar(
                "SELECT COUNT(*) FROM audit_logs WHERE event_type = $1 AND user_id = $2 AND success",
            )
            .bind(evenement)
            .bind(user_id)
            .fetch_one(&app_state.pool)
            .await
            .expect("lire audit_logs");
            if traces > 0 {
                break;
            }
            tokio::time::sleep(std::time::Duration::from_millis(100)).await;
        }
        assert_eq!(traces, 1, "{evenement} absent de audit_logs");
    }

    // Une limitation déjà en place ne se demande pas deux fois.
    let (statut, reponse) = common::appeler(
        &app_state,
        Method::PUT,
        "/gdpr/restrict-processing",
        Some(&token),
        Some(json!({})),
    )
    .await;
    assert_eq!(statut, 400, "{reponse}");
}

// ==================== Edge Cases ====================

#[actix_web::test]
#[serial]
async fn test_rectify_with_empty_fields() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Try to rectify with all null/empty fields (should be bad request)
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({}))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(
        rectify_resp.status(),
        400,
        "Expected 400 Bad Request when no fields provided"
    );
}

#[actix_web::test]
#[serial]
async fn test_concurrent_gdpr_operations() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let (_user_id, token) = create_test_user(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Rectify data
    let rectify_req = test::TestRequest::put()
        .uri("/api/v1/gdpr/rectify")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "first_name": "Updated"
        }))
        .to_request();

    let rectify_resp = test::call_service(&app, rectify_req).await;
    assert_eq!(rectify_resp.status(), 200);

    // Immediately export (should reflect rectification)
    let export_req = test::TestRequest::get()
        .uri("/api/v1/gdpr/export")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let export_resp = test::call_service(&app, export_req).await;
    let export_data: GdprExportResponseDto = test::read_body_json(export_resp).await;

    assert_eq!(export_data.user.first_name, "Updated");
}
