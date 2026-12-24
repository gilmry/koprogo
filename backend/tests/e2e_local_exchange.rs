// Échanges locaux entre copropriétaires (SEL), vus depuis l'API (#49).
//
// Une heure rendue vaut un crédit. L'offre et la demande viennent toujours de
// DEUX copropriétaires : l'ancienne version jouait les deux rôles avec un
// compte superadmin sans fiche, donc chaque appel échouait, et rien ne le
// disait puisque aucune réponse n'était regardée.

mod common;

use actix_web::http::Method;
use koprogo_api::application::dto::CreateOwnerDto;
use koprogo_api::infrastructure::web::AppState;
use serde_json::{json, Value};
use serial_test::serial;
use uuid::Uuid;

type Etat = actix_web::web::Data<AppState>;

struct Voisin {
    jeton: String,
    fiche: String,
}

struct Voisinage {
    immeuble: Uuid,
    offreur: Voisin,
    demandeur: Voisin,
}

async fn voisin(etat: &Etat, org_id: Uuid, prenom: &str) -> Voisin {
    let (jeton, compte) = common::register_and_login_returning_user(etat, org_id, "owner").await;
    let fiche = etat
        .owner_use_cases
        .create_owner(CreateOwnerDto {
            organization_id: org_id.to_string(),
            first_name: prenom.to_string(),
            last_name: "Démonstration".to_string(),
            email: format!("voisin-{}@example.com", Uuid::new_v4()),
            phone: None,
            address: "1 rue du Voisinage".to_string(),
            city: "Bruxelles".to_string(),
            postal_code: "1000".to_string(),
            country: "Belgium".to_string(),
            user_id: Some(compte.to_string()),
        })
        .await
        .expect("fiche du copropriétaire");
    Voisin {
        jeton,
        fiche: fiche.id,
    }
}

async fn voisinage(etat: &Etat, org_id: Uuid) -> Voisinage {
    Voisinage {
        immeuble: common::create_test_building(etat, org_id).await,
        offreur: voisin(etat, org_id, "Offreur").await,
        demandeur: voisin(etat, org_id, "Demandeur").await,
    }
}

impl Voisinage {
    fn offre(&self) -> Value {
        json!({
            "building_id": self.immeuble,
            "exchange_type": "Service",
            "title": "Aide au jardin",
            "description": "Tailler la haie commune",
            "credits": 3
        })
    }

    /// L'offreur publie, et rend le chemin de l'échange.
    async fn publier(&self, etat: &Etat) -> String {
        let (statut, corps) = self.offreur.poster(etat, "/exchanges", self.offre()).await;
        assert_eq!(statut, 201, "{corps}");
        assert_eq!(corps["status"], "Offered");
        assert_eq!(corps["provider_id"], self.offreur.fiche.as_str());
        format!("/exchanges/{}", corps["id"].as_str().expect("identifiant"))
    }

    /// Demandé par l'un, commencé par l'autre, terminé.
    async fn mener_a_terme(&self, etat: &Etat) -> String {
        let echange = self.publier(etat).await;
        for (acteur, geste, attendu) in [
            (&self.demandeur, "request", "Requested"),
            (&self.offreur, "start", "InProgress"),
            (&self.demandeur, "complete", "Completed"),
        ] {
            let chemin = format!("{echange}/{geste}");
            let (statut, corps) = acteur.poster(etat, &chemin, json!({})).await;
            assert_eq!(statut, 200, "{geste} : {corps}");
            assert_eq!(self.relire(etat, &echange).await["status"], attendu);
        }
        echange
    }

    async fn relire(&self, etat: &Etat, echange: &str) -> Value {
        let (statut, corps) = self.offreur.lire(etat, echange).await;
        assert_eq!(statut, 200, "{corps}");
        corps
    }

    fn solde(&self, voisin: &Voisin) -> String {
        format!(
            "/owners/{}/buildings/{}/credit-balance",
            voisin.fiche, self.immeuble
        )
    }
}

impl Voisin {
    async fn lire(&self, etat: &Etat, chemin: &str) -> (u16, Value) {
        common::appeler(etat, Method::GET, chemin, Some(&self.jeton), None).await
    }

    async fn poster(&self, etat: &Etat, chemin: &str, corps: Value) -> (u16, Value) {
        common::appeler(etat, Method::POST, chemin, Some(&self.jeton), Some(corps)).await
    }

    async fn noter(&self, etat: &Etat, chemin: &str, note: i32) -> (u16, Value) {
        let corps = json!({ "rating": note });
        common::appeler(etat, Method::PUT, chemin, Some(&self.jeton), Some(corps)).await
    }
}

#[actix_web::test]
#[serial]
async fn happy_un_echange_termine_credite_l_un_et_debite_l_autre() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    voisins.mener_a_terme(&etat).await;

    for (voisin, solde, statut_credit) in [
        (&voisins.offreur, 3, "Positive"),
        (&voisins.demandeur, -3, "Negative"),
    ] {
        let (statut, corps) = voisin.lire(&etat, &voisins.solde(voisin)).await;
        assert_eq!(statut, 200, "{corps}");
        assert_eq!(corps["balance"], solde, "{corps}");
        assert_eq!(corps["credit_status"], statut_credit);
        assert_eq!(corps["total_exchanges"], 1);
    }
}

#[actix_web::test]
#[serial]
async fn negative_on_ne_demande_pas_sa_propre_offre() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    let echange = voisins.publier(&etat).await;

    let demande = format!("{echange}/request");
    let (statut, corps) = voisins.offreur.poster(&etat, &demande, json!({})).await;
    assert_eq!(statut, 400, "{corps}");
    assert_eq!(voisins.relire(&etat, &echange).await["status"], "Offered");
}

#[actix_web::test]
#[serial]
async fn happy_chacun_note_l_autre_une_fois_l_echange_termine() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;

    let en_cours = voisins.publier(&etat).await;
    let trop_tot = format!("{en_cours}/rate-provider");
    let (statut, corps) = voisins.demandeur.noter(&etat, &trop_tot, 5).await;
    assert_eq!(statut, 400, "{corps}");

    let echange = voisins.mener_a_terme(&etat).await;
    let noter_l_offreur = format!("{echange}/rate-provider");
    let noter_le_demandeur = format!("{echange}/rate-requester");
    let (statut, corps) = voisins.demandeur.noter(&etat, &noter_l_offreur, 5).await;
    assert_eq!(statut, 200, "{corps}");
    let (statut, corps) = voisins.offreur.noter(&etat, &noter_le_demandeur, 4).await;
    assert_eq!(statut, 200, "{corps}");
    // Se noter soi-même : l'offreur n'est pas le demandeur.
    let (statut, corps) = voisins.offreur.noter(&etat, &noter_l_offreur, 5).await;
    assert_eq!(statut, 400, "{corps}");
    let (statut, corps) = voisins.demandeur.noter(&etat, &noter_l_offreur, 6).await;
    assert_eq!(statut, 400, "six étoiles sur cinq : {corps}");

    let relu = voisins.relire(&etat, &echange).await;
    assert_eq!(relu["provider_rating"], 5);
    assert_eq!(relu["requester_rating"], 4);
}

#[actix_web::test]
#[serial]
async fn happy_le_classement_et_les_statistiques_suivent_les_echanges() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    voisins.mener_a_terme(&etat).await;

    let classement = format!("/buildings/{}/leaderboard?limit=10", voisins.immeuble);
    let (statut, corps) = voisins.demandeur.lire(&etat, &classement).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps[0]["owner_id"], voisins.offreur.fiche.as_str());
    assert_eq!(corps[0]["balance"], 3);

    let statistiques = format!("/buildings/{}/sel-statistics", voisins.immeuble);
    let (statut, corps) = voisins.demandeur.lire(&etat, &statistiques).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps["total_exchanges"], 1);
    assert_eq!(corps["completed_exchanges"], 1);
    assert_eq!(corps["active_exchanges"], 0);
    assert_eq!(corps["total_credits_exchanged"], 3);
}

#[actix_web::test]
#[serial]
async fn edge_une_offre_demandee_n_est_plus_disponible() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    let echange = voisins.publier(&etat).await;
    let vitrine = format!("/buildings/{}/exchanges/available", voisins.immeuble);

    let (statut, corps) = voisins.demandeur.lire(&etat, &vitrine).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps.as_array().map(Vec::len), Some(1), "{corps}");

    let demande = format!("{echange}/request");
    let (statut, corps) = voisins.demandeur.poster(&etat, &demande, json!({})).await;
    assert_eq!(statut, 200, "{corps}");
    let (statut, corps) = voisins.demandeur.lire(&etat, &vitrine).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps, json!([]));
}

#[actix_web::test]
#[serial]
async fn happy_une_offre_annulee_garde_son_motif() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    let echange = voisins.publier(&etat).await;

    let annulation = format!("{echange}/cancel");
    let motif = json!({ "reason": "Je ne suis plus disponible" });
    let (statut, corps) = voisins.offreur.poster(&etat, &annulation, motif).await;
    assert_eq!(statut, 200, "{corps}");
    let relu = voisins.relire(&etat, &echange).await;
    assert_eq!(relu["status"], "Cancelled");
    assert_eq!(relu["cancellation_reason"], "Je ne suis plus disponible");
}

#[actix_web::test]
#[serial]
async fn security_le_solde_et_le_bilan_d_un_voisin_restent_prives() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    let bilan = format!("/owners/{}/exchange-summary", voisins.offreur.fiche);

    let (statut, corps) = voisins.offreur.lire(&etat, &bilan).await;
    assert_eq!(statut, 200, "{corps}");
    assert_eq!(corps["total_exchanges"], 0);

    let (statut, corps) = voisins.demandeur.lire(&etat, &bilan).await;
    assert_eq!(statut, 403, "{corps}");
    let solde = voisins.solde(&voisins.offreur);
    let (statut, corps) = voisins.demandeur.lire(&etat, &solde).await;
    assert_eq!(statut, 403, "{corps}");
}

/// Le syndic n'est pas un voisin : sans fiche de copropriétaire, il ne
/// propose pas d'échange.
#[actix_web::test]
#[serial]
async fn security_un_compte_sans_fiche_ne_propose_pas_d_echange() {
    let (etat, _container, org_id) = common::setup_test_db().await;
    let voisins = voisinage(&etat, org_id).await;
    let syndic = common::register_and_login_with_role(&etat, org_id, "syndic").await;
    let offre = Some(voisins.offre());
    let (statut, corps) =
        common::appeler(&etat, Method::POST, "/exchanges", Some(&syndic), offre).await;
    assert_eq!(statut, 403, "{corps}");
}
