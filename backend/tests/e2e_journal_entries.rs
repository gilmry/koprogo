// E2E tests for Journal Entry HTTP endpoints (Manual Double-Entry Accounting)
// Inspired by Noalyss (GPL-2.0+) - Belgian accounting software
// Tests cover: ACH/VEN/FIN/ODS journal types, balanced entries, access control

mod common;

use actix_web::http::{header, Method};
use actix_web::{test, App};
use chrono::Utc;
use koprogo_api::infrastructure::web::configure_routes;
use serde_json::json;
use serial_test::serial;
use uuid::Uuid;

/// Seed Belgian PCMN accounts so journal entry FK constraints pass
async fn seed_accounts_for_journal_entries(
    app_state: &actix_web::web::Data<koprogo_api::infrastructure::web::AppState>,
    org_id: Uuid,
) {
    app_state
        .account_use_cases
        .seed_belgian_pcmn(org_id)
        .await
        .expect("Failed to seed Belgian PCMN accounts");
}

// ==================== Journal Entry Tests ====================

#[actix_web::test]
#[serial]
async fn test_journal_entries_create() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    // L'écriture manuelle désigne son immeuble : c'est de lui qu'on déduit
    // l'ACP dont ce sont les livres (ADR-0045).
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    let req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "ACH",
            "entry_date": entry_date,
            "description": "Achat fournitures de bureau",
            "document_ref": "FA-2025-001",
            "lines": [
                {
                    "account_code": "604",
                    "debit": 100.0,
                    "credit": 0.0,
                    "description": "Fournitures de bureau"
                },
                {
                    "account_code": "440",
                    "debit": 0.0,
                    "credit": 100.0,
                    "description": "Fournisseur X"
                }
            ]
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        201,
        "Should create balanced journal entry successfully"
    );

    let entry: serde_json::Value = test::read_body_json(resp).await;
    assert!(entry.get("id").is_some(), "Created entry should have an ID");
    assert_eq!(entry["journal_type"], "ACH", "Journal type should be ACH");
}

#[actix_web::test]
#[serial]
async fn test_journal_entries_get() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    // L'écriture manuelle désigne son immeuble : c'est de lui qu'on déduit
    // l'ACP dont ce sont les livres (ADR-0045).
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    // Create a journal entry first
    let create_req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "FIN",
            "entry_date": entry_date,
            "description": "Paiement fournisseur",
            "lines": [
                {
                    "account_code": "440",
                    "debit": 250.0,
                    "credit": 0.0,
                    "description": "Apurement compte fournisseur"
                },
                {
                    "account_code": "550",
                    "debit": 0.0,
                    "credit": 250.0,
                    "description": "Banque"
                }
            ]
        }))
        .to_request();

    let create_resp = test::call_service(&app, create_req).await;
    assert_eq!(create_resp.status(), 201);
    let created: serde_json::Value = test::read_body_json(create_resp).await;
    let entry_id = created["id"].as_str().unwrap();

    // Get the journal entry by ID
    let get_req = test::TestRequest::get()
        .uri(&format!("/api/v1/journal-entries/{}", entry_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let get_resp = test::call_service(&app, get_req).await;
    assert_eq!(get_resp.status(), 200, "Should get journal entry by ID");

    let entry: serde_json::Value = test::read_body_json(get_resp).await;
    // Entry may be returned as { entry: {...}, lines: [...] } or flat
    let has_id =
        entry.get("id").is_some() || entry.get("entry").and_then(|e| e.get("id")).is_some();
    assert!(has_id, "Response should contain the entry ID");
}

#[actix_web::test]
#[serial]
async fn test_journal_entries_list() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    // L'écriture manuelle désigne son immeuble : c'est de lui qu'on déduit
    // l'ACP dont ce sont les livres (ADR-0045).
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    // Create a journal entry
    let create_req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "ODS",
            "entry_date": entry_date,
            "description": "Opération diverse",
            "lines": [
                {
                    "account_code": "499",
                    "debit": 50.0,
                    "credit": 0.0,
                    "description": "Débit divers"
                },
                {
                    "account_code": "700",
                    "debit": 0.0,
                    "credit": 50.0,
                    "description": "Produit divers"
                }
            ]
        }))
        .to_request();
    let _ = test::call_service(&app, create_req).await;

    // List journal entries
    let list_req = test::TestRequest::get()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let list_resp = test::call_service(&app, list_req).await;
    assert_eq!(
        list_resp.status(),
        200,
        "Should list journal entries successfully"
    );

    let body: serde_json::Value = test::read_body_json(list_resp).await;
    // Accept either paginated { entries: [...] } or plain array
    let has_entries =
        body.is_array() || body.get("entries").is_some() || body.get("data").is_some();
    assert!(has_entries, "Response should contain journal entries");
}

#[actix_web::test]
#[serial]
async fn test_journal_entries_delete() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    // L'écriture manuelle désigne son immeuble : c'est de lui qu'on déduit
    // l'ACP dont ce sont les livres (ADR-0045).
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    // Create a journal entry to delete
    let create_req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "VEN",
            "entry_date": entry_date,
            "description": "Vente à supprimer",
            "lines": [
                {
                    "account_code": "411",
                    "debit": 121.0,
                    "credit": 0.0,
                    "description": "Client"
                },
                {
                    "account_code": "700",
                    "debit": 0.0,
                    "credit": 100.0,
                    "description": "Vente de services"
                },
                {
                    "account_code": "451",
                    "debit": 0.0,
                    "credit": 21.0,
                    "description": "TVA collectée 21%"
                }
            ]
        }))
        .to_request();

    let create_resp = test::call_service(&app, create_req).await;
    assert_eq!(create_resp.status(), 201);
    let created: serde_json::Value = test::read_body_json(create_resp).await;
    let entry_id = created["id"].as_str().unwrap();

    // Delete the journal entry
    let delete_req = test::TestRequest::delete()
        .uri(&format!("/api/v1/journal-entries/{}", entry_id))
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .to_request();

    let delete_resp = test::call_service(&app, delete_req).await;
    assert_eq!(delete_resp.status(), 204);
    let chemin = format!("/journal-entries/{entry_id}");
    let (statut, _) = common::appeler(&app_state, Method::GET, &chemin, Some(&token), None).await;
    assert_eq!(statut, 404, "l'écriture supprimée ne se lit plus");
}

#[actix_web::test]
#[serial]
async fn test_journal_entries_unbalanced_fails() {
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    // L'écriture manuelle désigne son immeuble : c'est de lui qu'on déduit
    // l'ACP dont ce sont les livres (ADR-0045).
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    // Attempt to create an unbalanced entry: debit 100, credit 90 (mismatch!)
    let req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "ACH",
            "entry_date": entry_date,
            "description": "Unbalanced entry attempt",
            "lines": [
                {
                    "account_code": "604",
                    "debit": 100.0,
                    "credit": 0.0,
                    "description": "Débit"
                },
                {
                    "account_code": "440",
                    "debit": 0.0,
                    "credit": 90.0,
                    "description": "Crédit incomplet"
                }
            ]
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;
    // #762 : avant cette story, ce statut se décidait en cherchant
    // "unbalanced" dans le message d'erreur — d'où le triple `400/422/500`
    // ci-dessus, qui acceptait déjà le 500 comme un résultat correct par
    // prudence. L'erreur est maintenant typée (`AppError::Validation`) :
    // le code est déterministe, et 500 n'est plus une réponse acceptable
    // pour une écriture déséquilibrée.
    assert_eq!(
        resp.status(),
        400,
        "Unbalanced journal entry is a client input error, deduced from the \
         error's TYPE — never a 500 by accident"
    );
}

#[actix_web::test]
#[serial]
async fn negative_journal_entries_missing_building_is_a_validation_error_not_a_500() {
    // #762 @negative — cas constaté le 2026-09-04 : une écriture manuelle
    // sans immeuble déclenche le refus « Impossible de déterminer l'ACP :
    // une écriture manuelle doit désigner un immeuble ». Ce message français
    // ne correspondait à aucun motif anglais cherché par le gestionnaire, et
    // la saisie incomplète ressortait en 500. Le gestionnaire décide
    // maintenant par le TYPE de l'erreur (`AppError::Validation` → 400),
    // jamais par le contenu du message.
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    let req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "journal_type": "ODS",
            "entry_date": entry_date,
            "description": "Régularisation sans immeuble désigné",
            "lines": [
                {
                    "account_code": "6100",
                    "debit": 100.0,
                    "credit": 0.0,
                    "description": "Débit"
                },
                {
                    "account_code": "4400",
                    "debit": 0.0,
                    "credit": 100.0,
                    "description": "Crédit"
                }
            ]
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        400,
        "a manual entry that designates no building is an incomplete client \
         input, not a server failure — regardless of the message's language"
    );

    let body: serde_json::Value = test::read_body_json(resp).await;
    assert_eq!(
        body["kind"], "validation",
        "the HTTP status is deduced from AppError's `kind`, not from reading \
         the (French) message"
    );
}

#[actix_web::test]
#[serial]
async fn negative_journal_entries_single_line_is_a_validation_error_not_a_500() {
    // #762 @edge — avant cette story, seuls `unbalanced`, `foreign key`,
    // `violates`, l'introuvable et le message ACP étaient reconnus par le
    // gestionnaire ; une écriture à une seule ligne n'y figurait pas et
    // ressortait donc en 500 par défaut. Le défaut par défaut était le
    // mauvais sens : un type d'erreur jamais explicitement recensé doit
    // rester une erreur de saisie, pas une panne supposée.
    let (app_state, _container, org_id) = common::setup_test_db().await;
    let token = common::register_and_login(&app_state, org_id).await;
    seed_accounts_for_journal_entries(&app_state, org_id).await;
    let building_id = common::create_test_building(&app_state, org_id).await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    let entry_date = Utc::now().to_rfc3339();

    let req = test::TestRequest::post()
        .uri("/api/v1/journal-entries")
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(json!({
            "building_id": building_id.to_string(),
            "journal_type": "ODS",
            "entry_date": entry_date,
            "description": "Une seule ligne, sans contrepartie",
            "lines": [
                {
                    "account_code": "6100",
                    "debit": 100.0,
                    "credit": 0.0,
                    "description": "Débit seul"
                }
            ]
        }))
        .to_request();

    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        400,
        "an error type never explicitly listed in the handler must not fall \
         back to 500 by default"
    );
}

#[actix_web::test]
#[serial]
async fn test_journal_entries_unauthorized() {
    let (app_state, _container, _org_id) = common::setup_test_db().await;

    let app = test::init_service(
        App::new()
            .app_data(app_state.clone())
            .configure(configure_routes),
    )
    .await;

    // Request without token
    let req = test::TestRequest::get()
        .uri("/api/v1/journal-entries")
        .to_request();

    let resp = test::call_service(&app, req).await;
    assert_eq!(
        resp.status(),
        401,
        "Should return 401 when no auth token provided"
    );
}
