// E2E tests for budget HTTP endpoints (Issue #81)
// Tests focus on HTTP layer: endpoints, auth, JSON serialization
// Belgian legal requirement: Annual budget must be voted in AG before fiscal year

mod common;

use actix_web::http::{header, Method};
use actix_web::{test, App};
use chrono::{Duration, Utc};
use koprogo_api::infrastructure::web::{configure_routes, AppState};
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

#[actix_web::test]
#[serial]
async fn test_create_budget_draft() {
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
            .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
            .set_json(json!({
                "organization_id": org_id.to_string(),
                "acp_id": acp_id.clone(),
                "name": "Budget Test Building",
                "address": "1 Budget St",
                "city": "Brussels",
                "postal_code": "1000",
                "country": "Belgium",
                "total_units": 10,
                "construction_year": 2020
            }))
            .to_request(),
    )
    .await;
    let building: serde_json::Value = test::read_body_json(building_resp).await;
    let building_id = building["id"].as_str().unwrap();

    let budget_dto = json!({
        "organization_id": org_id.to_string(),
        "building_id": building_id,
        "fiscal_year": 2026,
        "ordinary_budget": 50000.0,
        "extraordinary_budget": 20000.0,
        "notes": "Draft budget for approval in AG"
    });

    let req = test::TestRequest::post()
        .uri("/api/v1/budgets")
        .insert_header(header::ContentType::json())
        .insert_header((header::AUTHORIZATION, format!("Bearer {}", token)))
        .set_json(&budget_dto)
        .to_request();

    let resp = test::call_service(&app, req).await;

    assert_eq!(resp.status().as_u16(), 201);
}

// ── Le cycle d'un budget : préparé par le syndic, voté par l'assemblée ────

type Etat = actix_web::web::Data<AppState>;

struct Budget {
    id: String,
    immeuble: Uuid,
    syndic: String,
}

impl Budget {
    async fn appeler(
        &self,
        etat: &Etat,
        methode: Method,
        suffixe: &str,
        corps: Option<Value>,
    ) -> (u16, Value) {
        let chemin = format!("/budgets/{}{suffixe}", self.id);
        common::appeler(etat, methode, &chemin, Some(&self.syndic), corps).await
    }

    async fn relire(&self, etat: &Etat) -> Value {
        let (statut, corps) = self.appeler(etat, Method::GET, "", None).await;
        assert_eq!(statut, 200, "{corps}");
        corps
    }

    async fn soumettre(&self, etat: &Etat) {
        let (statut, corps) = self.appeler(etat, Method::PUT, "/submit", None).await;
        assert_eq!(statut, 200, "{corps}");
    }
}

async fn budget_en_brouillon(etat: &Etat, org_id: Uuid) -> Budget {
    let immeuble = common::create_test_building(etat, org_id).await;
    let syndic = common::register_and_login_with_role(etat, org_id, "syndic").await;
    let (statut, corps) = common::appeler(
        etat,
        Method::POST,
        "/budgets",
        Some(&syndic),
        Some(json!({
            "building_id": immeuble,
            "fiscal_year": 2026,
            "ordinary_budget": 50000.0,
            "extraordinary_budget": 20000.0
        })),
    )
    .await;
    assert_eq!(statut, 201, "{corps}");
    Budget {
        id: corps["id"].as_str().expect("identifiant").to_string(),
        immeuble,
        syndic,
    }
}

#[actix_web::test]
#[serial]
async fn happy_un_budget_soumis_est_approuve_par_une_assemblee() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = budget_en_brouillon(&etat, org_id).await;
    assert_eq!(budget.relire(&etat).await["status"], "Draft");
    budget.soumettre(&etat).await;
    assert_eq!(budget.relire(&etat).await["status"], "Submitted");

    let (statut, ag) = common::appeler(
        &etat,
        Method::POST,
        "/meetings",
        Some(&budget.syndic),
        Some(json!({
            "organization_id": org_id,
            "building_id": budget.immeuble,
            "meeting_type": "Ordinary",
            "title": "Assemblée du budget",
            "description": "Vote du budget 2026",
            "scheduled_date": (Utc::now() + Duration::days(30)).to_rfc3339(),
            "location": "Salle commune"
        })),
    )
    .await;
    assert_eq!(statut, 201, "{ag}");

    let vote = json!({ "meeting_id": ag["id"] });
    let (statut, corps) = budget
        .appeler(&etat, Method::PUT, "/approve", Some(vote))
        .await;
    assert_eq!(statut, 200, "{corps}");
    let approuve = budget.relire(&etat).await;
    assert_eq!(approuve["status"], "Approved");
    assert_eq!(approuve["approved_by_meeting_id"], ag["id"]);
}

#[actix_web::test]
#[serial]
async fn negative_un_budget_ne_s_approuve_pas_sans_assemblee() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = budget_en_brouillon(&etat, org_id).await;
    budget.soumettre(&etat).await;

    let (statut, corps) = budget
        .appeler(&etat, Method::PUT, "/approve", Some(json!({})))
        .await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(budget.relire(&etat).await["status"], "Submitted");
}

#[actix_web::test]
#[serial]
async fn happy_un_budget_rejete_garde_son_motif() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = budget_en_brouillon(&etat, org_id).await;
    budget.soumettre(&etat).await;

    let motif = json!({ "reason": "Budget ordinaire à revoir" });
    let (statut, corps) = budget
        .appeler(&etat, Method::PUT, "/reject", Some(motif))
        .await;
    assert_eq!(statut, 200, "{corps}");
    let rejete = budget.relire(&etat).await;
    assert_eq!(rejete["status"], "Rejected");
    assert_eq!(rejete["notes"], "REJECTED: Budget ordinaire à revoir");
}

#[actix_web::test]
#[serial]
async fn happy_l_ecart_d_un_budget_sans_depense_est_le_budget_entier() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = budget_en_brouillon(&etat, org_id).await;

    let (statut, ecart) = budget.appeler(&etat, Method::GET, "/variance", None).await;
    assert_eq!(statut, 200, "{ecart}");
    assert_eq!(ecart["budgeted_total"], 70000.0);
    assert_eq!(ecart["actual_total"], 0.0);
}

#[actix_web::test]
#[serial]
async fn edge_l_exercice_ne_rend_que_ses_budgets() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = budget_en_brouillon(&etat, org_id).await;

    for (exercice, attendus) in [(2026, 1), (2025, 0)] {
        let chemin = format!("/budgets/fiscal-year/{exercice}");
        let (statut, corps) =
            common::appeler(&etat, Method::GET, &chemin, Some(&budget.syndic), None).await;
        assert_eq!(statut, 200, "{corps}");
        assert_eq!(corps.as_array().map(Vec::len), Some(attendus), "{corps}");
    }
}

#[actix_web::test]
#[serial]
async fn edge_un_budget_inexistant_repond_404() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let budget = Budget {
        id: Uuid::new_v4().to_string(),
        immeuble: Uuid::nil(),
        syndic: common::register_and_login_with_role(&etat, org_id, "syndic").await,
    };
    for (methode, suffixe, corps) in [
        (Method::GET, "", None),
        (Method::GET, "/variance", None),
        (Method::PUT, "/submit", None),
        (
            Method::PUT,
            "/approve",
            Some(json!({ "meeting_id": Uuid::new_v4() })),
        ),
        (Method::PUT, "/reject", Some(json!({ "reason": "Inconnu" }))),
    ] {
        let (statut, corps) = budget.appeler(&etat, methode, suffixe, corps).await;
        assert_eq!(statut, 404, "/budgets/{{id}}{suffixe} : {corps}");
    }
}

#[actix_web::test]
#[serial]
async fn security_un_cabinet_non_mandate_ne_touche_pas_au_budget() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let mut budget = budget_en_brouillon(&etat, org_id).await;
    let mandate = budget.syndic.clone();
    let autre_cabinet = common::create_test_organization(&etat).await;
    budget.syndic = common::register_and_login_with_role(&etat, autre_cabinet, "syndic").await;

    for (methode, suffixe) in [
        (Method::GET, ""),
        (Method::GET, "/variance"),
        (Method::PUT, "/submit"),
    ] {
        let (statut, corps) = budget.appeler(&etat, methode, suffixe, None).await;
        assert_eq!(statut, 403, "/budgets/{{id}}{suffixe} : {corps}");
    }
    budget.syndic = mandate;
    assert_eq!(budget.relire(&etat).await["status"], "Draft");
}
