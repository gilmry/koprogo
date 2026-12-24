// Recouvrement des charges impayées, vu depuis l'API (#83).
//
// Trois niveaux, avec un délai légal minimal chacun : rappel aimable (J+15),
// relance ferme (J+30), mise en demeure par recommandé (J+60). Chaque test
// part d'une vraie dépense et relit la relance après le geste : l'ancienne
// version visait des identifiants inexistants et ne regardait pas la réponse.

mod common;

use actix_web::http::Method;
use chrono::{Duration, Utc};
use koprogo_api::application::dto::CreateOwnerDto;
use koprogo_api::infrastructure::web::AppState;
use rust_decimal_macros::dec;
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

type Etat = actix_web::web::Data<AppState>;

/// Une dépense de 500 €, échue depuis `retard` jours, et l'unique
/// copropriétaire qui la doit.
struct Dossier {
    syndic: String,
    depense: String,
    fiche: Uuid,
    retard: i64,
}

async fn dossier(etat: &Etat, org_id: Uuid, retard: i64) -> Dossier {
    let immeuble = common::create_test_building(etat, org_id).await;
    let lot = common::create_test_unit(etat, immeuble).await;
    let fiche = etat
        .owner_use_cases
        .create_owner(CreateOwnerDto {
            organization_id: org_id.to_string(),
            first_name: "Débiteur".to_string(),
            last_name: "Démonstration".to_string(),
            email: format!("debiteur-{}@example.com", Uuid::new_v4()),
            phone: None,
            address: "1 rue du Rappel".to_string(),
            city: "Bruxelles".to_string(),
            postal_code: "1000".to_string(),
            country: "Belgium".to_string(),
            user_id: None,
        })
        .await
        .expect("fiche du copropriétaire");
    let fiche = Uuid::parse_str(&fiche.id).expect("identifiant de la fiche");
    etat.unit_owner_use_cases
        .add_owner_to_unit(lot, fiche, dec!(1), true)
        .await
        .expect("titularité du lot");

    let syndic = common::register_and_login_with_role(etat, org_id, "syndic").await;
    let echeance = (Utc::now() - Duration::days(retard)).to_rfc3339();
    let (statut, corps) = common::appeler(
        etat,
        Method::POST,
        "/expenses",
        Some(&syndic),
        Some(json!({
            "building_id": immeuble,
            "category": "Maintenance",
            "description": "Entretien de la chaudière",
            "amount": 500.00,
            "expense_date": echeance,
            "due_date": echeance
        })),
    )
    .await;
    assert_eq!(statut, 201, "dépense : {corps}");
    Dossier {
        syndic,
        depense: corps["id"].as_str().expect("identifiant").to_string(),
        fiche,
        retard,
    }
}

impl Dossier {
    async fn appeler(
        &self,
        etat: &Etat,
        methode: Method,
        chemin: &str,
        corps: Option<Value>,
    ) -> (u16, Value) {
        common::appeler(etat, methode, chemin, Some(&self.syndic), corps).await
    }

    async fn demander(&self, etat: &Etat, niveau: &str) -> (u16, Value) {
        let corps = json!({
            "organization_id": Uuid::nil(),
            "expense_id": self.depense,
            "owner_id": self.fiche,
            "level": niveau,
            "amount_owed": 500.00,
            "due_date": (Utc::now() - Duration::days(self.retard)).to_rfc3339(),
            "days_overdue": self.retard
        });
        self.appeler(etat, Method::POST, "/payment-reminders", Some(corps))
            .await
    }

    /// Crée une relance et rend son chemin.
    async fn relancer(&self, etat: &Etat, niveau: &str) -> String {
        let (statut, corps) = self.demander(etat, niveau).await;
        assert_eq!(statut, 201, "{corps}");
        format!(
            "/payment-reminders/{}",
            corps["id"].as_str().expect("identifiant")
        )
    }

    async fn geste(&self, etat: &Etat, chemin: &str, geste: &str, corps: Value) -> (u16, Value) {
        let chemin = format!("{chemin}/{geste}");
        self.appeler(etat, Method::PUT, &chemin, Some(corps)).await
    }

    async fn relire(&self, etat: &Etat, chemin: &str) -> Value {
        let (statut, corps) = self.appeler(etat, Method::GET, chemin, None).await;
        assert_eq!(statut, 200, "{corps}");
        corps
    }
}

#[actix_web::test]
#[serial]
async fn happy_un_rappel_aimable_reclame_le_du_et_sa_penalite_legale() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 40).await;

    let chemin = dossier.relancer(&etat, "FirstReminder").await;

    let relance = dossier.relire(&etat, &chemin).await;
    assert_eq!(relance["status"], "Pending");
    assert_eq!(relance["delivery_method"], "Email");
    // 500 € x 4,5 % x 40 / 365 = 2,4657, arrondi au centime.
    assert_eq!(relance["penalty_amount"], 2.47);
    assert_eq!(relance["total_amount"], 502.47);
}

#[actix_web::test]
#[serial]
async fn edge_un_niveau_ne_se_demande_pas_avant_son_delai() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 29).await;

    let (statut, corps) = dossier.demander(&etat, "SecondReminder").await;
    assert_eq!(statut, 400, "{corps}");
    let (statut, corps) = dossier.demander(&etat, "FirstReminder").await;
    assert_eq!(statut, 201, "{corps}");
}

#[actix_web::test]
#[serial]
async fn happy_l_escalade_ouvre_le_niveau_suivant() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 35).await;
    let premiere = dossier.relancer(&etat, "FirstReminder").await;

    let (statut, suivante) = dossier
        .appeler(
            &etat,
            Method::POST,
            &format!("{premiere}/escalate"),
            Some(json!({ "reason": "Aucun paiement reçu" })),
        )
        .await;
    assert_eq!(statut, 200, "{suivante}");
    assert_eq!(suivante["level"], "SecondReminder");
    assert_eq!(suivante["status"], "Pending");
    let ancienne = dossier.relire(&etat, &premiere).await;
    assert_eq!(ancienne["status"], "Escalated");
}

#[actix_web::test]
#[serial]
async fn happy_une_relance_envoyee_puis_ouverte_garde_ses_dates() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 20).await;
    let chemin = dossier.relancer(&etat, "FirstReminder").await;

    // Ouvrir avant l'envoi n'a pas de sens : le geste est refusé.
    let (statut, corps) = dossier
        .geste(&etat, &chemin, "mark-opened", json!({}))
        .await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(dossier.relire(&etat, &chemin).await["status"], "Pending");

    let (statut, corps) = dossier
        .geste(
            &etat,
            &chemin,
            "mark-sent",
            json!({ "pdf_path": "/relances/r1.pdf" }),
        )
        .await;
    assert_eq!(statut, 200, "{corps}");
    let envoyee = dossier.relire(&etat, &chemin).await;
    assert_eq!(envoyee["status"], "Sent");
    assert_eq!(envoyee["pdf_path"], "/relances/r1.pdf");
    assert!(envoyee["sent_date"].is_string(), "{envoyee}");

    let (statut, corps) = dossier
        .geste(&etat, &chemin, "mark-opened", json!({}))
        .await;
    assert_eq!(statut, 200, "{corps}");
    let ouverte = dossier.relire(&etat, &chemin).await;
    assert_eq!(ouverte["status"], "Opened");
    assert!(ouverte["opened_date"].is_string(), "{ouverte}");
}

#[actix_web::test]
#[serial]
async fn negative_seul_le_recommande_porte_un_numero_de_suivi() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 65).await;
    let numero = json!({ "tracking_number": "RR000000000BE" });

    let courriel = dossier.relancer(&etat, "FirstReminder").await;
    let (statut, corps) = dossier
        .geste(&etat, &courriel, "tracking-number", numero.clone())
        .await;
    assert_eq!(statut, 400, "{corps}");

    let recommande = dossier.relancer(&etat, "FormalNotice").await;
    let (statut, corps) = dossier
        .geste(&etat, &recommande, "tracking-number", numero)
        .await;
    assert_eq!(statut, 200, "{corps}");
    let relue = dossier.relire(&etat, &recommande).await;
    assert_eq!(relue["tracking_number"], "RR000000000BE");
    assert_eq!(relue["delivery_method"], "RegisteredLetter");
}

#[actix_web::test]
#[serial]
async fn negative_une_relance_envoyee_ne_s_annule_plus() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 35).await;
    let motif = json!({ "reason": "Paiement reçu entre-temps" });

    let en_attente = dossier.relancer(&etat, "FirstReminder").await;
    let (statut, corps) = dossier
        .geste(&etat, &en_attente, "cancel", motif.clone())
        .await;
    assert_eq!(statut, 200, "{corps}");
    let annulee = dossier.relire(&etat, &en_attente).await;
    assert_eq!(annulee["status"], "Cancelled");
    assert_eq!(annulee["notes"], "Paiement reçu entre-temps");

    let envoyee = dossier.relancer(&etat, "SecondReminder").await;
    let (statut, corps) = dossier.geste(&etat, &envoyee, "mark-sent", json!({})).await;
    assert_eq!(statut, 200, "{corps}");
    let (statut, corps) = dossier.geste(&etat, &envoyee, "cancel", motif).await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(dossier.relire(&etat, &envoyee).await["status"], "Sent");
}

#[actix_web::test]
#[serial]
async fn happy_la_creation_en_masse_relance_ce_qui_ne_l_a_pas_ete() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 35).await;
    let retard = format!("/expenses/{}/mark-overdue", dossier.depense);
    let (statut, corps) = dossier.appeler(&etat, Method::POST, &retard, None).await;
    assert_eq!(statut, 200, "{corps}");

    let oubliees = "/payment-reminders/overdue-without-reminders";
    let (statut, corps) = dossier.appeler(&etat, Method::GET, oubliees, None).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps.as_array().map(Vec::len), Some(1), "{corps}");
    assert_eq!(corps[0]["expense_id"], dossier.depense.as_str());
    assert_eq!(corps[0]["recommended_level"], "SecondReminder");

    let masse = "/payment-reminders/bulk-create";
    let seuil = json!({ "min_days_overdue": 15 });
    let (statut, corps) = dossier
        .appeler(&etat, Method::POST, masse, Some(seuil.clone()))
        .await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps["created_count"], 1, "{corps}");

    // Rejouer ne relance personne deux fois.
    let (statut, corps) = dossier
        .appeler(&etat, Method::POST, masse, Some(seuil))
        .await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps["created_count"], 0, "{corps}");
}

#[actix_web::test]
#[serial]
async fn happy_le_tableau_de_bord_compte_les_relances_ouvertes() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 20).await;
    dossier.relancer(&etat, "FirstReminder").await;

    let (statut, stats) = dossier
        .appeler(&etat, Method::GET, "/payment-reminders/stats", None)
        .await;
    assert_eq!(statut, 200, "{stats}");
    assert_eq!(stats["total_owed"], 500.0);
    assert_eq!(
        stats["reminder_counts"],
        json!([{ "level": "FirstReminder", "count": 1 }])
    );
}

#[actix_web::test]
#[serial]
async fn edge_une_relance_annulee_n_est_plus_active() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let dossier = dossier(&etat, org_id, 20).await;
    let chemin = dossier.relancer(&etat, "FirstReminder").await;
    let actives = format!("/owners/{}/payment-reminders/active", dossier.fiche);

    let (statut, corps) = dossier.appeler(&etat, Method::GET, &actives, None).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps.as_array().map(Vec::len), Some(1), "{corps}");

    let (statut, corps) = dossier
        .geste(&etat, &chemin, "cancel", json!({ "reason": "Soldé" }))
        .await;
    assert_eq!(statut, 200, "{corps}");
    let (statut, corps) = dossier.appeler(&etat, Method::GET, &actives, None).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps, json!([]));
}

#[actix_web::test]
#[serial]
async fn edge_une_relance_inexistante_repond_404() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let syndic = common::register_and_login_with_role(&etat, org_id, "syndic").await;
    let chemin = format!("/payment-reminders/{}", Uuid::new_v4());
    let (statut, corps) = common::appeler(&etat, Method::GET, &chemin, Some(&syndic), None).await;
    assert_eq!(statut, 404, "{corps}");
}

#[actix_web::test]
#[serial]
async fn security_un_coproprietaire_ne_cree_pas_de_relance() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let mut dossier = dossier(&etat, org_id, 20).await;
    dossier.syndic = common::register_and_login_with_role(&etat, org_id, "owner").await;
    let (statut, corps) = dossier.demander(&etat, "FirstReminder").await;
    assert_eq!(statut, 403, "{corps}");
}
