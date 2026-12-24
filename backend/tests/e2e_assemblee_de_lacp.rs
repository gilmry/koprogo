//! L'assemblée générale est celle de l'ACP, jamais celle d'un immeuble.
//!
//! Art. 3.87 § 1er CC : « chaque propriétaire d'un lot fait partie de
//! l'assemblée générale ». L'ACP est la personne morale qui délibère ; le
//! cabinet de syndic n'est que son mandataire (ADR-0045), et l'immeuble n'est
//! qu'une adresse. Une copropriété peut en compter plusieurs.
//!
//! Tous les autres harnais montent une ACP d'UN immeuble : l'ACP et
//! l'immeuble y ont les mêmes lots, et confondre l'un avec l'autre ne se voit
//! pas. Ici l'ACP a deux blocs de 1000 tantièmes, pour un acte de base de 2000.

mod common;

use actix_web::{http::header, test, App};
use chrono::{DateTime, Duration, Utc};
use koprogo_api::application::dto::{CreateBuildingDto, CreateOwnerDto, CreateUnitDto};
use koprogo_api::application::ports::MeetingCompletionCheckerPort;
use koprogo_api::domain::entities::UnitType;
use koprogo_api::infrastructure::database::repositories::meeting_completion_checker_impl::PostgresMeetingCompletionChecker;
use koprogo_api::infrastructure::web::{configure_routes, AppState};
use rust_decimal_macros::dec;
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

type Etat = actix_web::web::Data<AppState>;

/// Un copropriétaire, son compte, et ses lots.
struct Votant {
    fiche: Uuid,
    jeton: String,
    lot_a: Uuid,
    lot_b: Uuid,
}

/// Une ACP de deux blocs, son syndic, et deux copropriétaires qui détiennent
/// chacun 500 tantièmes dans chaque bloc. À parts égales : personne ne pèse
/// plus que les autres réunis, donc aucun plafonnement ne brouille le compte.
struct Copropriete {
    syndic: String,
    bloc_a: Uuid,
    votants: Vec<Votant>,
}

async fn bloc(etat: &Etat, acp_id: &str, nom: &str) -> Uuid {
    let cree = etat
        .building_use_cases
        .create_building(CreateBuildingDto {
            acp_id: acp_id.to_string(),
            name: format!("Bloc {nom}"),
            address: format!("1{nom} rue de l'Acte"),
            city: "Bruxelles".to_string(),
            postal_code: "1000".to_string(),
            country: "Belgium".to_string(),
            total_units: 2,
            total_tantiemes: Some(1000),
            construction_year: Some(1998),
        })
        .await
        .expect("création du bloc");
    Uuid::parse_str(&cree.id).expect("identifiant du bloc")
}

async fn lot(etat: &Etat, acp_id: &str, bloc: Uuid, numero: &str, fiche: Uuid) -> Uuid {
    let cree = etat
        .unit_use_cases
        .create_unit(CreateUnitDto {
            acp_id: Some(acp_id.to_string()),
            building_id: bloc.to_string(),
            unit_number: numero.to_string(),
            floor: Some(1),
            surface_area: 80.0,
            unit_type: UnitType::Apartment,
            quota: dec!(500),
        })
        .await
        .expect("création du lot");
    let id = Uuid::parse_str(&cree.id).expect("identifiant du lot");
    etat.unit_owner_use_cases
        .add_owner_to_unit(id, fiche, dec!(1), true)
        .await
        .expect("titularité du lot");
    id
}

async fn copropriete_de_deux_blocs(etat: &Etat, org_id: Uuid) -> Copropriete {
    let acp_id = common::create_test_acp(etat, org_id).await;
    sqlx::query("UPDATE acps SET total_tantiemes = 2000 WHERE id = $1::uuid")
        .bind(&acp_id)
        .execute(&etat.pool)
        .await
        .expect("acte de base de l'ACP");
    let bloc_a = bloc(etat, &acp_id, "A").await;
    let bloc_b = bloc(etat, &acp_id, "B").await;

    let mut votants = Vec::new();
    for rang in 1..=2 {
        let (jeton, compte) =
            common::register_and_login_returning_user(etat, org_id, "owner").await;
        let fiche = etat
            .owner_use_cases
            .create_owner(CreateOwnerDto {
                organization_id: org_id.to_string(),
                first_name: "Copro".to_string(),
                last_name: format!("Numéro {rang}"),
                email: format!("copro-{}@example.com", Uuid::new_v4()),
                phone: None,
                address: "1 rue de l'Acte".to_string(),
                city: "Bruxelles".to_string(),
                postal_code: "1000".to_string(),
                country: "Belgium".to_string(),
                user_id: Some(compte.to_string()),
            })
            .await
            .expect("fiche du copropriétaire");
        let fiche = Uuid::parse_str(&fiche.id).expect("identifiant de la fiche");
        let lot_a = lot(etat, &acp_id, bloc_a, &format!("A{rang}"), fiche).await;
        let lot_b = lot(etat, &acp_id, bloc_b, &format!("B{rang}"), fiche).await;
        votants.push(Votant {
            fiche,
            jeton,
            lot_a,
            lot_b,
        });
    }

    Copropriete {
        syndic: common::register_and_login_with_role(etat, org_id, "syndic").await,
        bloc_a,
        votants,
    }
}

/// Joue une requête et rend le statut avec le corps, lisible ou non.
async fn appeler(
    etat: &Etat,
    jeton: &str,
    requete: test::TestRequest,
    corps: Value,
) -> (u16, Value) {
    let app = test::init_service(
        App::new()
            .app_data(etat.clone())
            .configure(configure_routes),
    )
    .await;
    let reponse = test::call_service(
        &app,
        requete
            .insert_header((header::AUTHORIZATION, format!("Bearer {jeton}")))
            .set_json(corps)
            .to_request(),
    )
    .await;
    let statut = reponse.status().as_u16();
    let brut = test::read_body(reponse).await;
    let lu = serde_json::from_slice(&brut)
        .unwrap_or_else(|_| Value::String(String::from_utf8_lossy(&brut).to_string()));
    (statut, lu)
}

fn post(chemin: String) -> test::TestRequest {
    test::TestRequest::post().uri(&format!("/api/v1{chemin}"))
}

fn decimal(valeur: &Value) -> rust_decimal::Decimal {
    let brut = valeur
        .as_str()
        .unwrap_or_else(|| panic!("Decimal attendu en chaîne, reçu : {valeur}"));
    brut.parse()
        .unwrap_or_else(|_| panic!("Decimal illisible : {brut}"))
}

/// Une AG rattachée au bloc A, son ordre du jour, et sa date.
async fn assemblee(etat: &Etat, org_id: Uuid, copro: &Copropriete) -> (String, DateTime<Utc>) {
    let date = Utc::now() + Duration::days(30);
    let (statut, ag) = appeler(
        etat,
        &copro.syndic,
        post("/meetings".to_string()),
        json!({
            "organization_id": org_id,
            "building_id": copro.bloc_a,
            "meeting_type": "Ordinary",
            "title": "AGO de l'ACP",
            "description": "Une seule assemblée pour les deux blocs",
            "scheduled_date": date.to_rfc3339(),
            "location": "Salle commune"
        }),
    )
    .await;
    assert_eq!(statut, 201, "création de l'assemblée : {ag}");
    let id = ag["id"].as_str().expect("identifiant de l'AG").to_string();
    let (statut, corps) = appeler(
        etat,
        &copro.syndic,
        post(format!("/meetings/{id}/agenda")),
        json!({ "item": "Modification de l'acte de base" }),
    )
    .await;
    assert_eq!(statut, 200, "ordre du jour : {corps}");
    (id, date)
}

/// Une résolution à l'unanimité, la seule majorité qui se compte sur TOUS les
/// tantièmes (Art. 3.88 § 1er, 3°) et non sur les voix exprimées.
async fn resolution_a_l_unanimite(etat: &Etat, copro: &Copropriete, ag: &str) -> String {
    let (statut, corps) = appeler(
        etat,
        &copro.syndic,
        post(format!("/meetings/{ag}/validate-quorum")),
        json!({ "present_quotas": "2000", "total_quotas": "2000" }),
    )
    .await;
    assert_eq!(statut, 200, "quorum : {corps}");
    let (statut, resolution) = appeler(
        etat,
        &copro.syndic,
        post(format!("/meetings/{ag}/resolutions")),
        json!({
            "meeting_id": ag,
            "title": "Modifier la répartition des quotités",
            "description": "Unanimité de tous les copropriétaires",
            "resolution_type": "extraordinary",
            "majority_required": "unanimity",
            "agenda_item_index": 0
        }),
    )
    .await;
    assert_eq!(statut, 201, "création de la résolution : {resolution}");
    resolution["id"]
        .as_str()
        .expect("identifiant de la résolution")
        .to_string()
}

async fn voter_pour(etat: &Etat, votant: &Votant, resolution: &str, lot: Uuid) -> (u16, Value) {
    appeler(
        etat,
        &votant.jeton,
        post(format!("/resolutions/{resolution}/vote")),
        json!({
            "owner_id": votant.fiche,
            "unit_id": lot,
            "vote_choice": "pour",
            "auth_method": "presence"
        }),
    )
    .await
}

async fn clore(etat: &Etat, copro: &Copropriete, resolution: &str) -> Value {
    let (statut, corps) = appeler(
        etat,
        &copro.syndic,
        test::TestRequest::put().uri(&format!("/api/v1/resolutions/{resolution}/close")),
        json!({}),
    )
    .await;
    assert_eq!(statut, 200, "clôture du vote : {corps}");
    corps
}

#[actix_web::test]
#[serial]
async fn happy_les_lots_des_deux_blocs_votent_et_font_l_unanimite_de_lacp() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    let (ag, _) = assemblee(&etat, org_id, &copro).await;
    let resolution = resolution_a_l_unanimite(&etat, &copro, &ag).await;

    for votant in &copro.votants {
        for lot in [votant.lot_a, votant.lot_b] {
            let (statut, vote) = voter_pour(&etat, votant, &resolution, lot).await;
            assert_eq!(statut, 201, "chaque lot de l'ACP vote : {vote}");
            assert_eq!(decimal(&vote["voting_power"]), dec!(500));
        }
    }

    let close = clore(&etat, &copro, &resolution).await;
    assert_eq!(decimal(&close["total_voting_power_pour"]), dec!(2000));
    assert_eq!(close["status"], "adopted", "2000 voix sur 2000 : {close}");
}

/// Le défaut le plus grave des quatre : un seul bloc votait, et le résultat se
/// proclamait « à l'unanimité » parce qu'on le rapportait à ce seul bloc.
#[actix_web::test]
#[serial]
async fn negative_l_unanimite_d_un_bloc_n_est_pas_celle_de_lacp() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    let (ag, _) = assemblee(&etat, org_id, &copro).await;
    let resolution = resolution_a_l_unanimite(&etat, &copro, &ag).await;

    for votant in &copro.votants {
        let (statut, vote) = voter_pour(&etat, votant, &resolution, votant.lot_a).await;
        assert_eq!(statut, 201, "vote du bloc A : {vote}");
    }

    let close = clore(&etat, &copro, &resolution).await;
    assert_eq!(decimal(&close["total_voting_power_pour"]), dec!(1000));
    assert_eq!(
        close["status"], "rejected",
        "1000 voix sur les 2000 de l'acte de base ne font pas l'unanimité : {close}"
    );
}

/// Le total des quotités vient de l'acte de base, pas de l'appelant : 600
/// présents font 30 % de l'ACP, même déclarés « sur 1000 ».
#[actix_web::test]
#[serial]
async fn edge_le_quorum_se_mesure_sur_l_acte_de_base_de_lacp() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    let (ag, _) = assemblee(&etat, org_id, &copro).await;

    let (statut, corps) = appeler(
        &etat,
        &copro.syndic,
        post(format!("/meetings/{ag}/validate-quorum")),
        json!({ "present_quotas": "600", "total_quotas": "1000" }),
    )
    .await;

    assert_eq!(statut, 200, "{corps}");
    assert_eq!(
        corps["quorum_reached"], false,
        "600 sur 2000 n'atteint pas le quorum : {corps}"
    );
}

/// La clôture d'AG recompte le quorum elle-même : même acte de base.
#[actix_web::test]
#[serial]
async fn edge_la_cloture_de_l_ag_compte_tous_les_lots_de_lacp() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    // Le second copropriétaire ne détient plus que son lot du bloc B : sinon le
    // compte des têtes serait le même dans un bloc et dans l'ACP.
    sqlx::query("UPDATE unit_owners SET end_date = NOW() WHERE unit_id = $1")
        .bind(copro.votants[1].lot_a)
        .execute(&etat.pool)
        .await
        .expect("fin de titularité");
    let (ag, _) = assemblee(&etat, org_id, &copro).await;

    let releve = PostgresMeetingCompletionChecker::new(etat.pool.clone())
        .build_checklist(Uuid::parse_str(&ag).expect("identifiant de l'AG"))
        .await
        .expect("relevé de clôture");

    assert_eq!(releve.total_quotas, dec!(2000));
    assert_eq!(
        releve.total_owners_count, 2,
        "le copropriétaire du seul bloc B compte dans l'assemblée"
    );
}

/// Ne convoquer qu'un bloc rend l'assemblée annulable (Art. 3.87 § 3).
#[actix_web::test]
#[serial]
async fn happy_la_convocation_touche_les_coproprietaires_de_tous_les_blocs() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    // Le second copropriétaire ne détient plus que son lot du bloc B.
    sqlx::query("UPDATE unit_owners SET end_date = NOW() WHERE unit_id = $1")
        .bind(copro.votants[1].lot_a)
        .execute(&etat.pool)
        .await
        .expect("fin de titularité");
    let (ag, date) = assemblee(&etat, org_id, &copro).await;

    let (statut, convocation) = appeler(
        &etat,
        &copro.syndic,
        post("/convocations".to_string()),
        json!({
            "building_id": copro.bloc_a,
            "meeting_id": ag,
            "meeting_type": "Ordinary",
            "meeting_date": date.to_rfc3339(),
            "language": "FR"
        }),
    )
    .await;
    assert_eq!(statut, 201, "création de la convocation : {convocation}");
    let id = convocation["id"].as_str().expect("identifiant");

    let (statut, envoyee) = appeler(
        &etat,
        &copro.syndic,
        post(format!("/convocations/{id}/send")),
        json!({}),
    )
    .await;

    assert_eq!(statut, 200, "envoi : {envoyee}");
    assert_eq!(
        envoyee["total_recipients"], 2,
        "les deux copropriétaires de l'ACP, un par personne : {envoyee}"
    );
}

/// Deux ACP du MÊME cabinet : le syndic est commun, l'assemblée ne l'est pas.
/// Partager un mandataire ne donne aucune voix chez le voisin.
#[actix_web::test]
#[serial]
async fn security_un_lot_d_une_autre_acp_du_meme_cabinet_ne_vote_pas() {
    let (etat, _conteneur, org_id) = common::setup_test_db().await;
    let copro = copropriete_de_deux_blocs(&etat, org_id).await;
    let voisine = copropriete_de_deux_blocs(&etat, org_id).await;
    let (ag, _) = assemblee(&etat, org_id, &copro).await;
    let resolution = resolution_a_l_unanimite(&etat, &copro, &ag).await;

    let intrus = &voisine.votants[0];
    let (statut, corps) = voter_pour(&etat, intrus, &resolution, intrus.lot_a).await;

    assert_eq!(statut, 400, "{corps}");
    let motif = corps["error"].as_str().unwrap_or_default();
    assert!(
        motif.contains("n'appartient pas à la copropriété"),
        "le refus doit nommer l'ACP : {corps}"
    );
    let voix: i64 = sqlx::query_scalar("SELECT COUNT(*) FROM votes WHERE resolution_id = $1::uuid")
        .bind(&resolution)
        .fetch_one(&etat.pool)
        .await
        .expect("décompte des voix");
    assert_eq!(voix, 0, "aucune voix ne doit rester en base");
}
