//! Lecture des corps JSON : configuration commune à toutes les routes.
//!
//! Vit ici plutôt que dans `main.rs` pour que les tests éprouvent la
//! configuration réellement servie, pas une copie.

use actix_web::{error::InternalError, web, HttpResponse};

/// Corps d'erreur JSON pour les échecs de DÉSÉRIALISATION.
///
/// Sans ceci, actix rend un 400 en `text/plain` (« Json deserialize error:
/// ... »). Tout appelant faisant `.json()` dessus reçoit « Unexpected token
/// 'J' », un message qui ne dit rien du défaut réel : c'est ce qui avait fait
/// échouer `02-ag-full-cycle` et taire `seedConformantUnits` sur `POST /units`
/// (cf. le commentaire de `CreateUnitDto::acp_id`). Le contournement d'alors
/// avait rendu `acp_id` optionnel ; la cause, elle, restait entière pour tous
/// les autres champs de toutes les autres routes.
///
/// Préalable à `#[serde(deny_unknown_fields)]` : un champ inconnu doit
/// produire un refus LISIBLE, sinon on remplace une perte silencieuse par une
/// erreur illisible.
///
/// La limite de taille reste celle d'actix-web, 2 Mio APRÈS décompression
/// (EXP-02) : c'est elle qui borne ce qu'un corps compressé peut occuper.
pub fn configuration_json() -> web::JsonConfig {
    web::JsonConfig::default().error_handler(|err, _req| {
        let detail = err.to_string();
        InternalError::from_response(
            err,
            HttpResponse::BadRequest().json(serde_json::json!({
                "error": "Invalid request body",
                "details": detail,
            })),
        )
        .into()
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use actix_web::{http::header, http::StatusCode, test, App};

    /// Limite par défaut de `JsonConfig`, en octets décompressés.
    const LIMITE: usize = 2 * 1024 * 1024;

    /// Écrit des bits, poids faible d'abord, comme brotli les lit.
    #[derive(Default)]
    struct Bits {
        octets: Vec<u8>,
        libres: u32,
    }

    impl Bits {
        fn ecrire(&mut self, valeur: u32, nombre: u32) {
            for i in 0..nombre {
                if self.libres == 0 {
                    self.octets.push(0);
                    self.libres = 8;
                }
                if let Some(dernier) = self.octets.last_mut() {
                    *dernier |= (((valeur >> i) & 1) as u8) << (8 - self.libres);
                }
                self.libres -= 1;
            }
        }
    }

    /// Un flux brotli valide, écrit à la main : seul l'en-tête de fenêtre
    /// change entre l'ordinaire (16 bits) et la « grande fenêtre » de
    /// RUSTSEC-2026-0455 (30 bits, soit 1 Gio à réserver). Le contenu est
    /// identique, donc un refus ne peut venir que de la fenêtre.
    fn brotli(donnees: &[u8], grande_fenetre: bool) -> Vec<u8> {
        let mut b = Bits::default();
        if grande_fenetre {
            b.ecrire((30 << 8) | 0x11, 14);
        } else {
            b.ecrire(0, 1);
        }
        for bloc in donnees.chunks(65_536) {
            b.ecrire(0, 3); // pas le dernier, longueur sur 4 quartets
            b.ecrire(bloc.len() as u32 - 1, 16);
            b.ecrire(1, 1); // non compressé, aligné sur l'octet
            b.libres = 0;
            b.octets.extend_from_slice(bloc);
        }
        b.ecrire(0b11, 2); // dernier bloc, vide
        b.octets
    }

    /// Un objet JSON d'exactement `taille` octets.
    fn json_de(taille: usize) -> Vec<u8> {
        let mut corps = br#"{"x":""#.to_vec();
        corps.resize(taille - 2, b'a');
        corps.extend_from_slice(br#""}"#);
        corps
    }

    /// Le même objet que `json_de`, comprimé pour de bon (zlib, Huffman fixe) :
    /// quelques Kio pour 2 Mio. Le brotli ci-dessus ne comprime pas, donc son
    /// `Content-Length` dépasserait la limite avant toute décompression.
    fn deflate_de(taille: usize) -> Vec<u8> {
        /// Un code de Huffman s'écrit poids fort d'abord.
        fn code(b: &mut Bits, valeur: u32, nombre: u32) {
            for i in (0..nombre).rev() {
                b.ecrire(valeur >> i, 1);
            }
        }
        let clair = json_de(taille);
        let mut b = Bits::default();
        b.ecrire(0x0178, 16); // en-tête zlib : 0x78 0x01
        b.ecrire(0b011, 3); // dernier bloc, Huffman fixe
        for octet in br#"{"x":"a"# {
            code(&mut b, 0x30 + u32::from(*octet), 8);
        }
        let reste = taille - 9; // après le premier `a`, avant `"}`
        for _ in 0..reste / 258 {
            code(&mut b, 0xC5, 8); // recopier 258 octets...
            code(&mut b, 0, 5); // ... situés un octet en arrière
        }
        for _ in 0..reste % 258 {
            code(&mut b, 0x30 + u32::from(b'a'), 8);
        }
        for octet in br#""}"# {
            code(&mut b, 0x30 + u32::from(*octet), 8);
        }
        code(&mut b, 0, 7); // fin de bloc
        let (bas, haut) = clair.iter().fold((1u32, 0u32), |(bas, haut), o| {
            let bas = (bas + u32::from(*o)) % 65_521;
            (bas, (haut + bas) % 65_521)
        });
        b.octets
            .extend_from_slice(&((haut << 16) | bas).to_be_bytes());
        b.octets
    }

    async fn poster(corps: Vec<u8>, encodage: Option<&'static str>) -> StatusCode {
        let app = test::init_service(App::new().app_data(configuration_json()).route(
            "/",
            web::post().to(|_c: web::Json<serde_json::Value>| async { HttpResponse::Ok() }),
        ))
        .await;
        let mut requete = test::TestRequest::post()
            .uri("/")
            .insert_header(header::ContentType::json());
        if let Some(encodage) = encodage {
            requete = requete.insert_header((header::CONTENT_ENCODING, encodage));
        }
        test::call_service(&app, requete.set_payload(corps).to_request())
            .await
            .status()
    }

    #[actix_web::test]
    async fn happy_un_corps_ordinaire_passe_compresse_ou_non() {
        let corps = json_de(100_000);
        assert_eq!(poster(corps.clone(), None).await, StatusCode::OK);
        assert_eq!(
            poster(brotli(&corps, false), Some("br")).await,
            StatusCode::OK
        );
    }

    #[actix_web::test]
    async fn negative_un_corps_brotli_a_grande_fenetre_est_refuse() {
        let statut = poster(brotli(&json_de(100), true), Some("br")).await;
        assert_eq!(statut, StatusCode::BAD_REQUEST);
    }

    #[actix_web::test]
    async fn edge_la_limite_exacte_vaut_apres_decompression() {
        for (taille, attendu) in [
            (LIMITE, StatusCode::OK),
            (LIMITE + 1, StatusCode::BAD_REQUEST),
        ] {
            assert_eq!(poster(json_de(taille), None).await, attendu, "clair");
            let comprime = deflate_de(taille);
            assert!(comprime.len() < LIMITE / 100, "le corps doit être petit");
            assert_eq!(poster(comprime, Some("deflate")).await, attendu, "comprimé");
        }
    }

    #[actix_web::test]
    async fn edge_plusieurs_corps_pieges_a_la_fois_sont_tous_refuses() {
        let piege = brotli(&json_de(100), true);
        let statuts =
            futures_util::future::join_all((0..32).map(|_| poster(piege.clone(), Some("br"))))
                .await;
        assert!(statuts.iter().all(|s| *s == StatusCode::BAD_REQUEST));
    }

    #[actix_web::test]
    async fn security_un_encodage_inconnu_n_atteint_pas_le_gestionnaire() {
        // Un corps compressé annoncé sous un autre nom n'est pas décodé : il
        // arrive illisible au parseur, qui le refuse.
        let statut = poster(brotli(&json_de(100), true), Some("x-inconnu")).await;
        assert_eq!(statut, StatusCode::BAD_REQUEST);
    }

    async fn poster_texte(corps: String) -> StatusCode {
        poster(corps.into_bytes(), None).await
    }

    #[actix_web::test]
    async fn edge_la_profondeur_limite_est_de_127_niveaux() {
        let imbrique = |n: usize| format!("{}{}", "[".repeat(n), "]".repeat(n));
        assert_eq!(poster_texte(imbrique(127)).await, StatusCode::OK);
        assert_eq!(poster_texte(imbrique(128)).await, StatusCode::BAD_REQUEST);
    }

    /// RUSTSEC-2026-0650 : une clé interne de serde_json remettait à zéro le
    /// compteur de profondeur et épuisait la pile, ce qui tue le PROCESSUS.
    /// L'assertion est donc d'abord d'arriver à la seconde requête ; le statut
    /// de la première dépend de l'option `raw_value`, posée ou non par une
    /// dépendance.
    #[actix_web::test]
    async fn security_une_cle_interne_de_serde_json_n_epuise_pas_la_pile() {
        let mut charge = "1".to_string();
        for _ in 0..400 {
            let texte = format!("{}{charge}{}", "[".repeat(120), "]".repeat(120))
                .replace('\\', "\\u005c")
                .replace('"', "\\u0022");
            charge = format!(r#"{{"$serde_json::private::RawValue":"{texte}"}}"#);
            if charge.len() > LIMITE / 2 {
                break;
            }
        }
        let _ = poster_texte(charge).await;
        assert_eq!(poster_texte("{}".into()).await, StatusCode::OK);
    }
}
