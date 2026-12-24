//! BDD RGPD : accès (art. 15) et effacement (art. 17), par les vraies routes.
//!
//! Jusqu'à TST-04, ces scénarios vivaient dans `bdd.rs` et appelaient le cas
//! d'usage. Le harnais écrivait lui-même l'entrée d'audit qu'il relisait
//! ensuite ; courriels, limite de débit, refus 403, adresse IP et durée de
//! conservation étaient des étapes vides. Quatorze scénarios verts, pour
//! presque rien.
//!
//! Ici chaque `When` est une requête HTTP, et chaque `Then` relit la réponse,
//! la base ou la boîte aux lettres en mémoire (`EmailService::en_memoire`).

mod common;

use actix_web::http::{header, Method};
use actix_web::{test, App};
use chrono::{DateTime, NaiveDateTime, Utc};
use cucumber::{given, then, when, World};
use koprogo_api::application::ports::{GdprRepository, OwnerRepository};
use koprogo_api::domain::entities::Owner;
use koprogo_api::infrastructure::database::{PostgresGdprRepository, PostgresOwnerRepository};
use koprogo_api::infrastructure::email::Courriel;
use koprogo_api::infrastructure::web::{
    configure_routes, AppState, GdprRateLimit, GdprRateLimitConfig,
};
use serde_json::Value;
use sqlx::Row;
use std::sync::Arc;
use std::time::Duration;
use testcontainers_modules::postgres::Postgres;
use testcontainers_modules::testcontainers::ContainerAsync;
use uuid::Uuid;

/// Le mot de passe que `common::register_and_login_returning_user` pose.
const MOT_DE_PASSE: &str = "Passw0rd!";
/// Adresse de documentation (RFC 5737) : elle ne désigne personne.
const ADRESSE_IP: &str = "203.0.113.7";
const NAVIGATEUR: &str = "KoproGo-BDD/1.0";

struct Compte {
    id: Uuid,
    courriel: String,
    jeton: String,
    /// Sa fiche de copropriétaire. Un compte n'en a jamais plus d'une.
    fiche: Option<Uuid>,
}

struct Api {
    etat: actix_web::web::Data<AppState>,
    _conteneur: Option<ContainerAsync<Postgres>>,
    organisation: Uuid,
    limite: GdprRateLimit,
    moi: Option<Compte>,
    autre: Option<Compte>,
    statut: u16,
    reessayer_apres: Option<String>,
    corps: Value,
}

#[derive(World, Default)]
pub struct MondeRgpd {
    api: Option<Api>,
}

impl std::fmt::Debug for MondeRgpd {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        let reponse = self.api.as_ref().map(|api| (api.statut, &api.corps));
        f.debug_struct("MondeRgpd")
            .field("reponse", &reponse)
            .finish()
    }
}

impl MondeRgpd {
    fn api(&mut self) -> &mut Api {
        self.api.as_mut().expect("l'API est servie")
    }
}

impl Api {
    fn moi(&self) -> &Compte {
        self.moi.as_ref().expect("je suis connecté")
    }

    fn autre(&self) -> &Compte {
        self.autre.as_ref().expect("l'autre compte existe")
    }

    async fn inscrire(&self, organisation: Uuid, role: &str) -> Compte {
        let (jeton, id) =
            common::register_and_login_returning_user(&self.etat, organisation, role).await;
        let courriel = sqlx::query_scalar("SELECT email FROM users WHERE id = $1")
            .bind(id)
            .fetch_one(&self.etat.pool)
            .await
            .expect("lire l'adresse du compte");
        Compte {
            id,
            courriel,
            jeton,
            fiche: None,
        }
    }

    /// Un compte de copropriétaire, avec sa fiche et ses coordonnées.
    async fn inscrire_coproprietaire(&self) -> Compte {
        let mut compte = self.inscrire(self.organisation, "owner").await;
        let mut fiche = Owner::new(
            self.organisation,
            "E2E".to_string(),
            "Tester".to_string(),
            compte.courriel.clone(),
            Some("+32470000000".to_string()),
            "Rue de Démonstration 1".to_string(),
            "Bruxelles".to_string(),
            "1000".to_string(),
            "Belgique".to_string(),
        )
        .expect("fiche valide");
        fiche.user_id = Some(compte.id);
        let creee = PostgresOwnerRepository::new(self.etat.pool.clone())
            .create(&fiche)
            .await
            .expect("créer la fiche");
        compte.fiche = Some(creee.id);
        compte
    }

    /// Donne un lot à la fiche, et rend son immeuble.
    async fn donner_un_lot(&self, compte: &Compte) -> (Uuid, Uuid) {
        let immeuble = common::create_test_building(&self.etat, self.organisation).await;
        let lot = common::create_test_unit(&self.etat, immeuble).await;
        sqlx::query(
            "INSERT INTO unit_owners (id, unit_id, owner_id, ownership_percentage, start_date, is_primary_contact, created_at, updated_at)
             VALUES ($1, $2, $3, 1.0, NOW(), true, NOW(), NOW())",
        )
        .bind(Uuid::new_v4())
        .bind(lot)
        .bind(compte.fiche.expect("fiche de copropriétaire"))
        .execute(&self.etat.pool)
        .await
        .expect("rattacher le lot");
        (immeuble, lot)
    }

    async fn appeler(&mut self, methode: Method, chemin: &str, corps: Option<Value>) {
        let api = test::init_service(
            App::new()
                .app_data(self.etat.clone())
                .wrap(self.limite.clone())
                .configure(configure_routes),
        )
        .await;
        let mut requete = test::TestRequest::default()
            .method(methode)
            .uri(&format!("/api/v1{chemin}"))
            .insert_header((
                header::AUTHORIZATION,
                format!("Bearer {}", self.moi().jeton),
            ))
            .insert_header(("X-Forwarded-For", ADRESSE_IP))
            .insert_header((header::USER_AGENT, NAVIGATEUR));
        if let Some(corps) = corps {
            requete = requete.set_json(corps);
        }
        let reponse = test::call_service(&api, requete.to_request()).await;
        self.statut = reponse.status().as_u16();
        self.reessayer_apres = reponse
            .headers()
            .get(header::RETRY_AFTER)
            .and_then(|valeur| valeur.to_str().ok())
            .map(str::to_string);
        self.corps = serde_json::from_slice(&test::read_body(reponse).await).unwrap_or_default();
    }

    async fn exporter_mes_donnees(&mut self) {
        self.appeler(Method::GET, "/gdpr/export", None).await;
    }

    /// L'évènement que la route a consigné, par moi, sur ce compte.
    ///
    /// La route écrit le journal dans une tâche à part : on l'attend.
    async fn journal(&self, evenement: &str, sur: Uuid) -> sqlx::postgres::PgRow {
        for _ in 0..50 {
            let entree = sqlx::query(
                "SELECT success, ip_address, user_agent, metadata,
                        retention_until BETWEEN a.timestamp + INTERVAL '7 years' - INTERVAL '1 minute'
                                            AND a.timestamp + INTERVAL '7 years' + INTERVAL '1 minute'
                            AS sept_ans
                 FROM audit_logs a
                 WHERE event_type = $1 AND user_id = $2 AND resource_id = $3",
            )
            .bind(evenement)
            .bind(self.moi().id)
            .bind(sur)
            .fetch_optional(&self.etat.pool)
            .await
            .expect("lire audit_logs");
            if let Some(entree) = entree {
                return entree;
            }
            tokio::time::sleep(Duration::from_millis(100)).await;
        }
        panic!("aucun « {evenement} » dans audit_logs après cinq secondes");
    }

    /// Le courriel reçu à cette adresse, envoyé lui aussi dans une tâche à part.
    async fn courriel_recu(&self, adresse: &str, objet: &str) -> Courriel {
        for _ in 0..50 {
            let recu = self
                .etat
                .email_service
                .courriels()
                .into_iter()
                .find(|c| c.destinataire == adresse && c.objet == objet);
            if let Some(recu) = recu {
                return recu;
            }
            tokio::time::sleep(Duration::from_millis(100)).await;
        }
        panic!(
            "aucun courriel « {objet} » après cinq secondes ; reçus : {:?}",
            self.etat.email_service.courriels()
        );
    }

    async fn courriel_d_export(&self) -> Courriel {
        self.courriel_recu(&self.moi().courriel, "Your GDPR Data Export is Ready")
            .await
    }

    async fn courriel_d_effacement(&self) -> Courriel {
        self.courriel_recu(&self.moi().courriel, "GDPR Data Erasure Confirmation")
            .await
    }

    fn verifier_l_export(&self, compte: &Compte) {
        assert_eq!(self.statut, 200, "réponse : {}", self.corps);
        assert_eq!(self.corps["user"]["id"], compte.id.to_string());
        assert_eq!(self.corps["user"]["email"], compte.courriel);
    }

    async fn verifier_l_anonymisation_du_compte(&self, compte: &Compte) {
        assert_eq!(self.statut, 200, "réponse : {}", self.corps);
        let ligne = sqlx::query(
            "SELECT is_anonymized, email, first_name, last_name FROM users WHERE id = $1",
        )
        .bind(compte.id)
        .fetch_one(&self.etat.pool)
        .await
        .expect("relire le compte");
        assert!(ligne.get::<bool, _>("is_anonymized"));
        assert_ne!(ligne.get::<String, _>("email"), compte.courriel);
        assert_ne!(ligne.get::<String, _>("first_name"), "E2E");
        assert_ne!(ligne.get::<String, _>("last_name"), "Tester");
    }

    async fn verifier_l_anonymisation_de_la_fiche(&self, compte: &Compte) {
        assert_eq!(self.corps["owners_anonymized"], 1, "{}", self.corps);
        let ligne =
            sqlx::query("SELECT is_anonymized, email, phone, address FROM owners WHERE id = $1")
                .bind(compte.fiche.expect("fiche de copropriétaire"))
                .fetch_one(&self.etat.pool)
                .await
                .expect("relire la fiche");
        assert!(ligne.get::<bool, _>("is_anonymized"));
        assert_ne!(ligne.get::<String, _>("email"), compte.courriel);
        assert_eq!(ligne.get::<Option<String>, _>("phone"), None);
        assert_ne!(ligne.get::<String, _>("address"), "Rue de Démonstration 1");
    }

    /// L'instant que la base a retenu pour l'anonymisation de mon compte.
    async fn anonymise_le(&self) -> DateTime<Utc> {
        sqlx::query_scalar::<_, Option<DateTime<Utc>>>(
            "SELECT anonymized_at FROM users WHERE id = $1",
        )
        .bind(self.moi().id)
        .fetch_one(&self.etat.pool)
        .await
        .expect("relire le compte")
        .expect("l'instant de l'anonymisation est retenu")
    }
}

/// Deux instants à moins d'une minute l'un de l'autre.
fn proches(a: DateTime<Utc>, b: DateTime<Utc>) -> bool {
    (a - b).num_seconds().abs() < 60
}

// ── Given ────────────────────────────────────────────────────────────────

#[given("the GDPR API is served")]
async fn given_api(monde: &mut MondeRgpd) {
    let (etat, conteneur, organisation) = common::setup_test_db().await;
    monde.api = Some(Api {
        etat,
        _conteneur: conteneur,
        organisation,
        // La limite de la production, pas celle, relâchée, du développement.
        limite: GdprRateLimit::new(GdprRateLimitConfig::default()),
        moi: None,
        autre: None,
        statut: 0,
        reessayer_apres: None,
        corps: Value::Null,
    });
}

#[given("I am an authenticated user")]
async fn given_moi(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.moi = Some(api.inscrire_coproprietaire().await);
}

#[given("I am an authenticated user with personal data")]
async fn given_moi_avec_un_lot(monde: &mut MondeRgpd) {
    given_moi(monde).await;
    let api = monde.api();
    api.donner_un_lot(api.moi()).await;
}

#[given("I am a SuperAdmin")]
async fn given_superadmin(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.moi = Some(api.inscrire(api.organisation, "superadmin").await);
}

#[given(regex = "^another user exists with (?:personal data|no legal holds)$")]
async fn given_un_autre(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.autre = Some(api.inscrire_coproprietaire().await);
}

#[given("I am a syndic in Organization A")]
async fn given_syndic_de_a(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.moi = Some(api.inscrire(api.organisation, "syndic").await);
}

#[given("another user exists in Organization B")]
async fn given_un_autre_ailleurs(monde: &mut MondeRgpd) {
    let api = monde.api();
    let ailleurs = common::create_test_organization(&api.etat).await;
    api.autre = Some(api.inscrire(ailleurs, "owner").await);
}

#[given("I have no active legal holds")]
async fn given_aucune_retenue(monde: &mut MondeRgpd) {
    let api = monde.api();
    let lots: i64 = sqlx::query_scalar(
        "SELECT COUNT(*) FROM unit_owners uo JOIN owners o ON o.id = uo.owner_id WHERE o.user_id = $1",
    )
    .bind(api.moi().id)
    .fetch_one(&api.etat.pool)
    .await
    .expect("compter mes lots");
    assert_eq!(lots, 0, "sans lot, aucune charge ne me retient");
}

#[given("I have active legal holds on my data")]
async fn given_une_retenue(monde: &mut MondeRgpd) {
    // Une charge impayée de l'immeuble où j'ai un lot.
    let api = monde.api();
    let (immeuble, _) = api.donner_un_lot(api.moi()).await;
    sqlx::query(
        "INSERT INTO expenses (id, acp_id, building_id, organization_id, category, description, amount, expense_date, payment_status, created_at, updated_at)
         VALUES ($1, (SELECT acp_id FROM buildings WHERE id = $2), $2, $3, 'maintenance', 'Charge impayée', 500.00, NOW(), 'pending', NOW(), NOW())",
    )
    .bind(Uuid::new_v4())
    .bind(immeuble)
    .bind(api.organisation)
    .execute(&api.etat.pool)
    .await
    .expect("créer la charge impayée");
}

#[given(regex = r"^I have made (\d+) GDPR export requests in the last hour$")]
async fn given_exports_deja_faits(monde: &mut MondeRgpd, combien: usize) {
    let api = monde.api();
    for rang in 1..=combien {
        api.exporter_mes_donnees().await;
        assert_eq!(api.statut, 200, "export {rang} : {}", api.corps);
    }
}

#[given("my owner record has already been anonymized")]
async fn given_fiche_deja_anonymisee(monde: &mut MondeRgpd) {
    let api = monde.api();
    PostgresGdprRepository::new(Arc::new(api.etat.pool.clone()))
        .anonymize_owner(api.moi().fiche.expect("ma fiche"))
        .await
        .expect("anonymiser la fiche");
}

// ── When ─────────────────────────────────────────────────────────────────

#[when(regex = "^I (?:request to export my personal data|attempt an 11th GDPR export request)$")]
async fn when_export(monde: &mut MondeRgpd) {
    monde.api().exporter_mes_donnees().await;
}

#[when("I check if I can erase my data")]
async fn when_effacement_possible(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.appeler(Method::GET, "/gdpr/can-erase", None).await;
}

#[when("I request to erase my personal data")]
async fn when_effacement(monde: &mut MondeRgpd) {
    let corps = serde_json::json!({ "password": MOT_DE_PASSE });
    let api = monde.api();
    api.appeler(Method::DELETE, "/gdpr/erase", Some(corps))
        .await;
}

#[when(regex = "^I (?:export that user's data as an admin|attempt to export that user's data)$")]
async fn when_export_d_un_autre(monde: &mut MondeRgpd) {
    let api = monde.api();
    let chemin = format!("/admin/gdpr/users/{}/export", api.autre().id);
    api.appeler(Method::GET, &chemin, None).await;
}

#[when("I erase that user's data as an admin")]
async fn when_effacement_d_un_autre(monde: &mut MondeRgpd) {
    let api = monde.api();
    let chemin = format!("/admin/gdpr/users/{}/erase", api.autre().id);
    api.appeler(Method::DELETE, &chemin, None).await;
}

// ── Then : l'export ──────────────────────────────────────────────────────

#[then("I should receive a complete data export")]
async fn then_mon_export(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_export(api.moi());
}

#[then("I should receive a complete data export for that user")]
async fn then_l_export_de_l_autre(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_export(api.autre());
}

#[then("the export should include my user information")]
async fn then_export_mon_nom(monde: &mut MondeRgpd) {
    let compte = &monde.api().corps["user"];
    assert_eq!(compte["first_name"], "E2E");
    assert_eq!(compte["last_name"], "Tester");
}

#[then("the export should include my owner records")]
async fn then_export_ma_fiche(monde: &mut MondeRgpd) {
    let api = monde.api();
    let fiches = api.corps["owners"].as_array().expect("liste de fiches");
    assert_eq!(fiches.len(), 1, "{fiches:?}");
    let fiche = api.moi().fiche.expect("ma fiche");
    assert_eq!(fiches[0]["id"], fiche.to_string());
    assert_eq!(fiches[0]["phone"], "+32470000000");
}

#[then("the export should include my unit ownerships")]
async fn then_export_mes_lots(monde: &mut MondeRgpd) {
    let lots = monde.api().corps["units"].as_array().expect("lots").clone();
    assert_eq!(lots.len(), 1, "{lots:?}");
    let numero = lots[0]["unit_number"].as_str().unwrap_or_default();
    assert!(numero.starts_with("E2E-"), "{lots:?}");
}

#[then("the export should not include anonymized owner records")]
async fn then_export_sans_fiche_anonymisee(monde: &mut MondeRgpd) {
    let api = monde.api();
    assert_eq!(api.statut, 200, "réponse : {}", api.corps);
    assert_eq!(api.corps["owners"], serde_json::json!([]));
}

#[then("the export should only include active personal data")]
async fn then_export_donnees_actives(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_export(api.moi());
    assert_eq!(api.corps["user"]["is_anonymized"], false);
    let texte = api.corps.to_string();
    assert!(!texte.contains("@deleted.local"), "{texte}");
}

// ── Then : l'effacement ──────────────────────────────────────────────────

#[then("I should receive confirmation that erasure is possible")]
async fn then_effacement_possible(monde: &mut MondeRgpd) {
    let api = monde.api();
    assert_eq!(api.statut, 200, "réponse : {}", api.corps);
    assert_eq!(api.corps["can_erase"], true);
}

#[then("my user account should be anonymized")]
async fn then_mon_compte_anonymise(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_anonymisation_du_compte(api.moi()).await;
}

#[then("the user account should be anonymized")]
async fn then_son_compte_anonymise(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_anonymisation_du_compte(api.autre()).await;
}

#[then("all my owner records should be anonymized")]
async fn then_ma_fiche_anonymisee(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_anonymisation_de_la_fiche(api.moi()).await;
}

#[then("all owner records should be anonymized")]
async fn then_sa_fiche_anonymisee(monde: &mut MondeRgpd) {
    let api = monde.api();
    api.verifier_l_anonymisation_de_la_fiche(api.autre()).await;
}

#[then("the anonymization timestamp should be recorded")]
async fn then_instant_retenu(monde: &mut MondeRgpd) {
    let api = monde.api();
    let retenu = api.anonymise_le().await;
    let annonce = api.corps["anonymized_at"]
        .as_str()
        .expect("instant annoncé");
    let annonce = DateTime::parse_from_rfc3339(annonce).expect("RFC 3339");
    assert!(proches(retenu, annonce.with_timezone(&Utc)));
}

#[then("the erasure request should be rejected")]
async fn then_effacement_refuse(monde: &mut MondeRgpd) {
    let api = monde.api();
    assert_eq!(api.statut, 409, "réponse : {}", api.corps);
    let intact: bool =
        sqlx::query_scalar("SELECT NOT is_anonymized AND email = $2 FROM users WHERE id = $1")
            .bind(api.moi().id)
            .bind(&api.moi().courriel)
            .fetch_one(&api.etat.pool)
            .await
            .expect("relire le compte");
    assert!(intact, "un refus ne touche pas au compte");
}

#[then("I should receive an error about legal holds")]
async fn then_erreur_de_retenue(monde: &mut MondeRgpd) {
    let erreur = monde.api().corps["error"].clone();
    let erreur = erreur.as_str().expect("un message d'erreur");
    assert!(erreur.contains("legal holds"), "{erreur}");
    assert!(erreur.contains("Unpaid expenses: 1"), "{erreur}");
}

// ── Then : le journal d'audit ────────────────────────────────────────────

#[then(regex = r#"^an audit log entry should be created for "([^"]*)"$"#)]
async fn then_evenement_consigne(monde: &mut MondeRgpd, evenement: String) {
    let api = monde.api();
    let entree = api.journal(&evenement, api.moi().id).await;
    assert_eq!(
        entree.get::<bool, _>("success"),
        !evenement.ends_with("Failed")
    );
}

#[then(regex = "^the audit log should mark the (export|erasure) as admin-initiated$")]
async fn then_acte_d_un_administrateur(monde: &mut MondeRgpd, acte: String) {
    let evenement = match acte.as_str() {
        "export" => "GdprDataExported",
        _ => "GdprDataErased",
    };
    let api = monde.api();
    let detail: Value = api.journal(evenement, api.autre().id).await.get("metadata");
    assert_eq!(detail["admin_initiated"], true, "{detail}");
    assert_eq!(detail["target_user_id"], api.autre().id.to_string());
}

#[then("the audit log should include my IP address")]
async fn then_journal_adresse(monde: &mut MondeRgpd) {
    let api = monde.api();
    let entree = api.journal("GdprDataExported", api.moi().id).await;
    assert_eq!(entree.get::<String, _>("ip_address"), ADRESSE_IP);
}

#[then("the audit log should include my User-Agent")]
async fn then_journal_navigateur(monde: &mut MondeRgpd) {
    let api = monde.api();
    let entree = api.journal("GdprDataExported", api.moi().id).await;
    assert_eq!(entree.get::<String, _>("user_agent"), NAVIGATEUR);
}

#[then("the audit log should have a 7-year retention period")]
async fn then_journal_sept_ans(monde: &mut MondeRgpd) {
    let api = monde.api();
    let entree = api.journal("GdprDataExported", api.moi().id).await;
    assert!(entree.get::<bool, _>("sept_ans"));
}

// ── Then : les refus ─────────────────────────────────────────────────────

#[then(regex = r"^the request should be rejected with HTTP (\d+)$")]
async fn then_refus(monde: &mut MondeRgpd, statut: u16) {
    let api = monde.api();
    assert_eq!(api.statut, statut, "réponse : {}", api.corps);
    assert!(api.corps["error"].is_string(), "{}", api.corps);
    assert!(api.corps.get("user").is_none(), "un refus ne rend rien");
}

#[then("I should receive a Retry-After header")]
async fn then_reessayer_plus_tard(monde: &mut MondeRgpd) {
    let attente = monde.api().reessayer_apres.clone().expect("Retry-After");
    let secondes: u64 = attente.parse().expect("un nombre de secondes");
    assert!((1..=3600).contains(&secondes), "{secondes}");
}

#[then("I should receive an authorization error")]
async fn then_erreur_de_droit(monde: &mut MondeRgpd) {
    let api = monde.api();
    let erreur = api.corps["error"].as_str().expect("un message d'erreur");
    assert!(erreur.contains("SuperAdmin role required"), "{erreur}");
    assert!(!api.corps.to_string().contains(&api.autre().courriel));
}

// ── Then : les courriels ─────────────────────────────────────────────────

#[then("I should receive an email notification about the export")]
async fn then_courriel_d_export(monde: &mut MondeRgpd) {
    let courriel = monde.api().courriel_d_export().await;
    assert!(courriel.corps.starts_with("Dear E2E Tester,"));
}

#[then("I should receive an email with the export ID")]
async fn then_courriel_identifiant(monde: &mut MondeRgpd) {
    let api = monde.api();
    let attendu = format!("Export ID: {}", api.moi().id);
    let courriel = api.courriel_d_export().await;
    assert!(courriel.corps.contains(&attendu), "{}", courriel.corps);
}

#[then("the email should include security warnings")]
async fn then_courriel_avertissement(monde: &mut MondeRgpd) {
    let corps = monde.api().courriel_d_export().await.corps;
    assert!(corps.contains("sensitive personal information"), "{corps}");
    assert!(corps.contains("If you did not request this export"));
}

#[then("the email should advise me to handle the data securely")]
async fn then_courriel_consigne(monde: &mut MondeRgpd) {
    let corps = monde.api().courriel_d_export().await.corps;
    assert!(corps.contains("store it securely and do not share it"));
}

#[then(regex = "^I should receive an email (?:confirmation of|confirming) erasure$")]
async fn then_courriel_d_effacement(monde: &mut MondeRgpd) {
    let courriel = monde.api().courriel_d_effacement().await;
    assert!(courriel.corps.starts_with("Dear E2E Tester,"));
}

#[then("the email should state the anonymization timestamp")]
async fn then_courriel_instant(monde: &mut MondeRgpd) {
    let api = monde.api();
    let corps = api.courriel_d_effacement().await.corps;
    let date = corps
        .lines()
        .find_map(|ligne| ligne.strip_prefix("- Erasure Date: "))
        .expect("la date de l'effacement");
    let date = NaiveDateTime::parse_from_str(date, "%Y-%m-%d %H:%M:%S UTC").expect("une date");
    assert!(proches(api.anonymise_le().await, date.and_utc()));
}

#[then("the email should indicate that my owner record was anonymized")]
async fn then_courriel_fiche(monde: &mut MondeRgpd) {
    let corps = monde.api().courriel_d_effacement().await.corps;
    assert!(corps.contains("Owner profiles: 1 anonymized"), "{corps}");
}

#[then(regex = "^the user should receive an email about the admin (export|erasure)$")]
async fn then_courriel_a_l_autre(monde: &mut MondeRgpd, acte: String) {
    let operation = match acte.as_str() {
        "export" => "Data Export",
        _ => "Data Erasure",
    };
    let api = monde.api();
    let objet = format!("GDPR {operation} Performed by Administrator");
    let courriel = api.courriel_recu(&api.autre().courriel, &objet).await;
    let auteur = format!("Performed by: {}", api.moi().courriel);
    assert!(courriel.corps.contains(&auteur), "{}", courriel.corps);
}

#[tokio::main]
async fn main() {
    use cucumber::writer::Stats as _;
    let bilan = MondeRgpd::cucumber()
        .fail_on_skipped()
        .run("tests/features/gdpr.feature")
        .await;
    if bilan.execution_has_failed() {
        std::process::exit(1);
    }
}
