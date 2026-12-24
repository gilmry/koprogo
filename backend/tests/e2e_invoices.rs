// E2E tests for Invoice HTTP endpoints (Issue #73)
// Tests focus on HTTP layer: endpoints, auth, JSON serialization
// Belgian legal context: Invoice approval workflow with Draft → PendingApproval → Approved/Rejected

mod common;

use actix_web::http::{header, Method};
use actix_web::{test, App};
use koprogo_api::infrastructure::web::{configure_routes, AppState};
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

#[actix_web::test]
#[serial]
async fn test_invoices_create() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Create a building first
    // `CreateBuildingDto` exige `acp_id` depuis #602 (Story 1.2) : la colonne
    // `buildings.organization_id` a ete DROP, le scoping org passe par
    // `acps.organization_id`. Sans lui : 400 « Failed to create building ».
    // Ce harnais n'ayant jamais ete execute, la migration l'avait manque.
    let acp_id = common::create_test_acp(&app_state, org_id).await;
    let building_resp = test::call_service(
        &app,
        test::TestRequest::post()
            .uri("/api/v1/buildings")
            .insert_header(header::ContentType::json())
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "organization_id": org_id.to_string(),
                "acp_id": acp_id.clone(),
                "name": format!("Invoice Building {}", Uuid::new_v4()),
                "address": "1 Invoice Street",
                "city": "Brussels",
                "postal_code": "1000",
                "country": "Belgium",
                "total_units": 5,
                "construction_year": 2010
            }))
            .to_request(),
    )
    .await;
    let building: serde_json::Value = test::read_body_json(building_resp).await;
    let building_id = building["id"].as_str().unwrap();

    let req = test::TestRequest::post()
        .uri("/api/v1/expenses")
        .insert_header(header::ContentType::json())
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id,
            "category": "Maintenance",
            "description": "Plumbing repair - main corridor",
            "amount": 450.00,
            "expense_date": "2026-03-01T00:00:00Z",
            "supplier": "Fix-It Plumbers BVBA",
            "invoice_number": "INV-2026-001"
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;

    assert!(
        resp.status().is_success(),
        "Expected 201 Created, got: {}",
        resp.status()
    );
    assert_eq!(resp.status().as_u16(), 201);
}

#[actix_web::test]
#[serial]
async fn test_invoices_get() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Create building
    // `CreateBuildingDto` exige `acp_id` depuis #602 (Story 1.2) : la colonne
    // `buildings.organization_id` a ete DROP, le scoping org passe par
    // `acps.organization_id`. Sans lui : 400 « Failed to create building ».
    // Ce harnais n'ayant jamais ete execute, la migration l'avait manque.
    let acp_id = common::create_test_acp(&app_state, org_id).await;
    let building_resp = test::call_service(
        &app,
        test::TestRequest::post()
            .uri("/api/v1/buildings")
            .insert_header(header::ContentType::json())
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "organization_id": org_id.to_string(),
                "acp_id": acp_id.clone(),
                "name": format!("Invoice Get Building {}", Uuid::new_v4()),
                "address": "2 Get Street",
                "city": "Brussels",
                "postal_code": "1000",
                "country": "Belgium",
                "total_units": 3
            }))
            .to_request(),
    )
    .await;
    let building: serde_json::Value = test::read_body_json(building_resp).await;
    let building_id = building["id"].as_str().unwrap();

    // Create an expense
    let create_resp = test::call_service(
        &app,
        test::TestRequest::post()
            .uri("/api/v1/expenses")
            .insert_header(header::ContentType::json())
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "building_id": building_id,
                "category": "Utilities",
                "description": "Electricity bill Q1 2026",
                "amount": 320.50,
                "expense_date": "2026-02-15T00:00:00Z"
            }))
            .to_request(),
    )
    .await;
    let created: serde_json::Value = test::read_body_json(create_resp).await;
    let expense_id = created["id"].as_str().unwrap();

    // Retrieve by ID
    let req = test::TestRequest::get()
        .uri(&format!("/api/v1/expenses/{}", expense_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let resp = test::call_service(&app, req).await;

    assert!(
        resp.status().is_success(),
        "Expected 200 OK, got: {}",
        resp.status()
    );
    let body: serde_json::Value = test::read_body_json(resp).await;
    assert_eq!(body["id"], expense_id);
}

#[actix_web::test]
#[serial]
async fn test_invoices_list_by_building() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Create building
    // `CreateBuildingDto` exige `acp_id` depuis #602 (Story 1.2) : la colonne
    // `buildings.organization_id` a ete DROP, le scoping org passe par
    // `acps.organization_id`. Sans lui : 400 « Failed to create building ».
    // Ce harnais n'ayant jamais ete execute, la migration l'avait manque.
    let acp_id = common::create_test_acp(&app_state, org_id).await;
    let building_resp = test::call_service(
        &app,
        test::TestRequest::post()
            .uri("/api/v1/buildings")
            .insert_header(header::ContentType::json())
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "organization_id": org_id.to_string(),
                "acp_id": acp_id.clone(),
                "name": format!("Invoice List Building {}", Uuid::new_v4()),
                "address": "3 List Avenue",
                "city": "Brussels",
                "postal_code": "1000",
                "country": "Belgium",
                "total_units": 8
            }))
            .to_request(),
    )
    .await;
    let building: serde_json::Value = test::read_body_json(building_resp).await;
    let building_id = building["id"].as_str().unwrap();

    // Create an expense so the list is non-empty
    test::call_service(
        &app,
        test::TestRequest::post()
            .uri("/api/v1/expenses")
            .insert_header(header::ContentType::json())
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "building_id": building_id,
                "category": "Insurance",
                "description": "Annual building insurance",
                "amount": 1200.00,
                "expense_date": "2026-01-01T00:00:00Z"
            }))
            .to_request(),
    )
    .await;

    let req = test::TestRequest::get()
        .uri(&format!("/api/v1/buildings/{}/expenses", building_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let resp = test::call_service(&app, req).await;

    assert!(
        resp.status().is_success(),
        "Expected 200 OK for list by building, got: {}",
        resp.status()
    );
    let body: serde_json::Value = test::read_body_json(resp).await;
    assert!(body.is_array(), "Expected JSON array response");
}

// ── Le cycle d'une facture : brouillon, soumise, approuvée ou rejetée ──────

type Etat = actix_web::web::Data<AppState>;

/// Une facture en brouillon, le comptable qui l'encode et le syndic mandaté
/// par l'ACP qui la valide.
struct Facture {
    id: String,
    comptable: String,
    syndic: String,
}

impl Facture {
    fn chemin(&self, geste: &str) -> String {
        format!("/invoices/{}/{geste}", self.id)
    }
}

async fn facture_en_brouillon(etat: &Etat, org_id: Uuid) -> Facture {
    let immeuble = common::create_test_building(etat, org_id).await;
    common::create_test_unit(etat, immeuble).await;
    let comptable = common::register_and_login_with_role(etat, org_id, "accountant").await;
    let syndic = common::register_and_login_with_role(etat, org_id, "syndic").await;
    let (statut, corps) = common::appeler(
        etat,
        Method::POST,
        "/invoices/draft",
        Some(&comptable),
        Some(json!({
            "building_id": immeuble,
            "category": "Maintenance",
            "description": "Entretien annuel de l'ascenseur",
            "amount_excl_vat": 800.00,
            "vat_rate": 21.0,
            "invoice_date": "2026-03-01T00:00:00Z",
            "due_date": "2026-04-01T00:00:00Z",
            "supplier": "Ascenseurs de démonstration"
        })),
    )
    .await;
    assert_eq!(statut, 201, "brouillon : {corps}");
    Facture {
        id: corps["id"].as_str().expect("identifiant").to_string(),
        comptable,
        syndic,
    }
}

async fn geste(etat: &Etat, jeton: &str, chemin: &str, corps: Value) -> (u16, Value) {
    common::appeler(etat, Method::PUT, chemin, Some(jeton), Some(corps)).await
}

async fn soumettre(etat: &Etat, facture: &Facture) {
    let chemin = facture.chemin("submit");
    let (statut, corps) = geste(etat, &facture.comptable, &chemin, json!({})).await;
    assert_eq!(statut, 200, "soumission : {corps}");
}

/// La facture RELUE par son syndic : la réponse d'un geste dit ce que le
/// serveur annonce, la relecture dit ce qu'il a enregistré.
async fn relire(etat: &Etat, facture: &Facture) -> Value {
    let chemin = format!("/invoices/{}", facture.id);
    let (statut, corps) =
        common::appeler(etat, Method::GET, &chemin, Some(&facture.syndic), None).await;
    assert_eq!(statut, 200, "relecture : {corps}");
    corps
}

fn rejet(motif: &str) -> Value {
    json!({
        "rejected_by_user_id": Uuid::nil(),
        "rejection_reason": motif
    })
}

#[actix_web::test]
#[serial]
async fn happy_une_facture_soumise_puis_approuvee_est_relue_approuvee() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let facture = facture_en_brouillon(&etat, org_id).await;
    assert_eq!(relire(&etat, &facture).await["approval_status"], "draft");

    soumettre(&etat, &facture).await;
    let soumise = relire(&etat, &facture).await;
    assert_eq!(soumise["approval_status"], "pending_approval");

    let chemin = facture.chemin("approve");
    let (statut, corps) = geste(&etat, &facture.syndic, &chemin, json!({})).await;
    assert_eq!(statut, 200, "approbation : {corps}");

    let approuvee = relire(&etat, &facture).await;
    assert_eq!(approuvee["approval_status"], "approved");
    assert!(approuvee["approved_by"].is_string(), "{approuvee}");
}

#[actix_web::test]
#[serial]
async fn happy_une_facture_rejetee_garde_son_motif() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let facture = facture_en_brouillon(&etat, org_id).await;
    soumettre(&etat, &facture).await;

    let motif = "Le montant dépasse le devis accepté";
    let chemin = facture.chemin("reject");
    let (statut, corps) = geste(&etat, &facture.syndic, &chemin, rejet(motif)).await;
    assert_eq!(statut, 200, "rejet : {corps}");

    let rejetee = relire(&etat, &facture).await;
    assert_eq!(rejetee["approval_status"], "rejected");
    assert_eq!(rejetee["rejection_reason"], motif);
}

#[actix_web::test]
#[serial]
async fn negative_un_brouillon_ne_s_approuve_pas() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let facture = facture_en_brouillon(&etat, org_id).await;

    let chemin = facture.chemin("approve");
    let (statut, corps) = geste(&etat, &facture.syndic, &chemin, json!({})).await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(relire(&etat, &facture).await["approval_status"], "draft");
}

#[actix_web::test]
#[serial]
async fn negative_une_depense_non_approuvee_ne_se_paie_pas() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let facture = facture_en_brouillon(&etat, org_id).await;
    let payer = format!("/expenses/{}/mark-paid", facture.id);

    let (statut, corps) = geste(&etat, &facture.syndic, &payer, json!({})).await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(relire(&etat, &facture).await["payment_status"], "pending");

    soumettre(&etat, &facture).await;
    let chemin = facture.chemin("approve");
    let (statut, corps) = geste(&etat, &facture.syndic, &chemin, json!({})).await;
    assert_eq!(statut, 200, "{corps}");
    let (statut, corps) = geste(&etat, &facture.syndic, &payer, json!({})).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(relire(&etat, &facture).await["payment_status"], "paid");
}

#[actix_web::test]
#[serial]
async fn edge_une_facture_inexistante_repond_404() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let syndic = common::register_and_login_with_role(&etat, org_id, "syndic").await;
    let inconnue = format!("/invoices/{}", Uuid::new_v4());

    for (suffixe, corps) in [
        ("", json!({ "description": "Autre libellé" })),
        ("/submit", json!({})),
        ("/approve", json!({})),
        ("/reject", rejet("Facture inconnue")),
    ] {
        let chemin = format!("{inconnue}{suffixe}");
        let (statut, corps) = geste(&etat, &syndic, &chemin, corps).await;
        assert_eq!(statut, 404, "PUT /invoices/{{id}}{suffixe} : {corps}");
    }
}

/// Le syndic est le mandataire d'une ACP. Un cabinet que cette ACP n'a pas
/// mandaté ne modifie, ne soumet, n'approuve ni ne rejette ses factures, et
/// n'en répartit pas les charges.
#[actix_web::test]
#[serial]
async fn security_un_cabinet_non_mandate_ne_touche_pas_a_la_facture() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let facture = facture_en_brouillon(&etat, org_id).await;
    let autre_cabinet = common::create_test_organization(&etat).await;
    let intrus = common::register_and_login_with_role(&etat, autre_cabinet, "syndic").await;

    let avant = relire(&etat, &facture).await;
    for (suffixe, corps) in [
        ("", json!({ "description": "Libellé réécrit" })),
        ("/submit", json!({})),
    ] {
        let chemin = format!("/invoices/{}{suffixe}", facture.id);
        let (statut, corps) = geste(&etat, &intrus, &chemin, corps).await;
        assert_eq!(statut, 403, "PUT /invoices/{{id}}{suffixe} : {corps}");
    }
    assert_eq!(relire(&etat, &facture).await, avant);

    soumettre(&etat, &facture).await;
    let avant = relire(&etat, &facture).await;
    for (suffixe, corps) in [
        ("approve", json!({})),
        ("reject", rejet("Refus d'un cabinet étranger")),
    ] {
        let (statut, corps) = geste(&etat, &intrus, &facture.chemin(suffixe), corps).await;
        assert_eq!(statut, 403, "PUT /invoices/{{id}}/{suffixe} : {corps}");
    }
    assert_eq!(relire(&etat, &facture).await, avant);

    let ecritures: i64 =
        sqlx::query_scalar("SELECT COUNT(*) FROM journal_entries WHERE expense_id = $1::uuid")
            .bind(&facture.id)
            .fetch_one(&etat.pool)
            .await
            .expect("décompte des écritures");
    assert_eq!(ecritures, 0, "un refus ne passe aucune écriture comptable");
}

#[actix_web::test]
#[serial]
async fn test_invoices_unauthorized() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Attempt to create expense without a token
    let req = test::TestRequest::post()
        .uri("/api/v1/expenses")
        .insert_header(header::ContentType::json())
        .set_json(json!({
            "building_id": "00000000-0000-0000-0000-000000000001",
            "category": "Maintenance",
            "description": "Unauthorized attempt",
            "amount": 100.00,
            "expense_date": "2026-03-14T00:00:00Z"
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;

    assert_eq!(
        resp.status().as_u16(),
        401,
        "Expected 401 Unauthorized without token, got: {}",
        resp.status()
    );
}
