//! Corps reçu par la route sans compte du lien prestataire (EXP-03).
//!
//! N'importe qui peut écrire ici : aucun champ n'est une valeur JSON libre.
//! Un type fermé refuse une imbrication inattendue dès le premier niveau,
//! quelle que soit la version de serde_json (cf. RUSTSEC-2026-0650).

use serde::Deserialize;

/// Une pièce telle que l'écran `/contractor-report/` la saisit.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct PieceSaisieDto {
    pub reference: Option<String>,
    pub description: Option<String>,
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct MagicLinkSubmitDto {
    pub work_date: Option<String>,
    pub contractor_name: Option<String>,
    pub compte_rendu: Option<String>,
    pub parts_replaced: Option<Vec<PieceSaisieDto>>,
    pub photos_before: Option<Vec<String>>,
    pub photos_after: Option<Vec<String>>,
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::infrastructure::web::configuration_json;
    use actix_web::{http::header, http::StatusCode, test, web, App, HttpResponse};

    /// Poste chaque corps au même serveur, dans l'ordre.
    async fn poster(corps: Vec<String>) -> Vec<StatusCode> {
        let app = test::init_service(App::new().app_data(configuration_json()).route(
            "/",
            web::post().to(|_c: web::Json<MagicLinkSubmitDto>| async { HttpResponse::Ok() }),
        ))
        .await;
        let mut statuts = Vec::new();
        for c in corps {
            let requete = test::TestRequest::post()
                .uri("/")
                .insert_header(header::ContentType::json())
                .set_payload(c)
                .to_request();
            statuts.push(test::call_service(&app, requete).await.status());
        }
        statuts
    }

    fn avec_piece(piece: &str) -> String {
        format!(r#"{{"parts_replaced":[{piece}]}}"#)
    }

    const VALIDE: &str = r#"{"work_date":"2026-12-23","contractor_name":"Démo SRL",
        "compte_rendu":"Joint remplacé","parts_replaced":[{"reference":"J-1","description":"Joint"}],
        "photos_before":[],"photos_after":["data:image/png;base64,AA=="]}"#;

    #[actix_web::test]
    async fn happy_le_corps_de_l_ecran_est_accepte() {
        assert_eq!(poster(vec![VALIDE.into()]).await, [StatusCode::OK]);
    }

    #[actix_web::test]
    async fn negative_une_imbrication_excessive_est_refusee_et_le_service_continue() {
        let profond = format!("{}{}", "[".repeat(100_000), "]".repeat(100_000));
        let statuts = poster(vec![avec_piece(&profond), VALIDE.into()]).await;
        assert_eq!(statuts, [StatusCode::BAD_REQUEST, StatusCode::OK]);
    }

    #[actix_web::test]
    async fn edge_un_champ_absent_ou_nul_est_accepte() {
        let statuts = poster(vec![
            "{}".into(),
            r#"{"parts_replaced":null}"#.into(),
            avec_piece(r#"{"reference":"J-1"}"#),
        ])
        .await;
        assert_eq!(statuts, [StatusCode::OK; 3]);
    }

    #[actix_web::test]
    async fn security_aucune_valeur_libre_n_est_lue_sans_compte() {
        let corps = ["1", "[]", r#"{"reference":{}}"#, r#"{"autre":[[1]]}"#];
        let statuts = poster(corps.iter().map(|p| avec_piece(p)).collect()).await;
        assert_eq!(statuts, [StatusCode::BAD_REQUEST; 4]);
    }
}
