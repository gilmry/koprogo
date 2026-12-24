use chrono::{DateTime, Utc};
use rust_decimal::Decimal;
use rust_decimal_macros::dec;
use serde::{Deserialize, Serialize};
use uuid::Uuid;

/// Type de résolution (ordinaire ou extraordinaire)
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, utoipa::ToSchema)]
#[serde(rename_all = "snake_case")]
pub enum ResolutionType {
    Ordinary,      // Résolution ordinaire (majorité simple)
    Extraordinary, // Résolution extraordinaire (majorité qualifiée)
}

/// Type de majorité requise pour adoption — Art. 3.88 §1 Code Civil belge
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, utoipa::ToSchema)]
#[serde(rename_all = "snake_case")]
pub enum MajorityType {
    /// Plus de 50% des présents/représentés, abstentions EXCLUES — Art. 3.88 §1 (DÉFAUT).
    /// Comptes, budget, syndic, commissaire, entretien courant, travaux imposés par la loi.
    Absolute,
    /// ≥2/3 des présents/représentés, abstentions EXCLUES — Art. 3.88 §1, 1°
    /// Modification statuts (jouissance/usage), travaux parties communes, mise en concurrence
    TwoThirds,
    /// ≥4/5 des présents/représentés, abstentions EXCLUES — Art. 3.88 §1, 2°
    /// Modification répartition charges, destination, reconstruction partielle, aliénation
    FourFifths,
    /// 100% de TOUS les tantièmes (y compris absents) — Art. 3.88 §1, 3°
    /// Modification quotités de copropriété, reconstruction totale
    Unanimity,
}

impl MajorityType {
    /// Rang de sévérité croissant du seuil — Art. 3.88 §1 : absolue < deux
    /// tiers < quatre cinquièmes < unanimité.
    fn rang(&self) -> u8 {
        match self {
            MajorityType::Absolute => 0,
            MajorityType::TwoThirds => 1,
            MajorityType::FourFifths => 2,
            MajorityType::Unanimity => 3,
        }
    }

    /// La majorité obtenue (`self`) satisfait-elle au moins le seuil
    /// `requise` ?
    ///
    /// Une majorité plus exigeante que celle requise satisfait toujours le
    /// seuil — une AG qui vote à l'unanimité un fonds affecté n'a pas voté
    /// « moins » que les deux tiers requis. Introduit pour la story #635
    /// (création d'un fonds affecté — Art. 3.88, gros travaux — 2/3).
    pub fn satisfait(&self, requise: &MajorityType) -> bool {
        self.rang() >= requise.rang()
    }
}

/// Statut d'une résolution
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, utoipa::ToSchema)]
#[serde(rename_all = "snake_case")]
pub enum ResolutionStatus {
    Pending,  // En attente de vote
    Adopted,  // Adoptée
    Rejected, // Rejetée
}

/// Nature métier d'une résolution — distincte de `ResolutionType`, qui ne dit
/// que le seuil de majorité requis.
///
/// Story 4.6 (#581) : `generate_ago_resolutions(meeting_id)` ajoute d'office,
/// à toute AGO, une résolution d'évaluation des prestataires (Art. 3.89 § 5,
/// 12° Code Civil belge). `kind` est ce qui la distingue d'une résolution
/// ordinaire — `is_auto_generated()` s'y fie exclusivement, pour qu'aucune
/// autre donnée (titre, statut) ne puisse accidentellement déclencher ou
/// lever sa protection contre la suppression/l'édition.
#[derive(Debug, Clone, Default, Serialize, Deserialize, PartialEq, utoipa::ToSchema)]
#[serde(rename_all = "snake_case")]
pub enum ResolutionKind {
    #[default]
    Standard,
    EvaluationContractorsAuto,
}

/// Résolution soumise au vote lors d'une assemblée générale
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, utoipa::ToSchema)]
pub struct Resolution {
    pub id: Uuid,
    pub meeting_id: Uuid,
    pub title: String,
    pub description: String,
    pub resolution_type: ResolutionType,
    pub majority_required: MajorityType,
    /// Cf. `ResolutionKind` — Story 4.6 (#581).
    pub kind: ResolutionKind,
    pub vote_count_pour: i32,
    pub vote_count_contre: i32,
    pub vote_count_abstention: i32,
    pub total_voting_power_pour: Decimal,
    pub total_voting_power_contre: Decimal,
    pub total_voting_power_abstention: Decimal,
    pub status: ResolutionStatus,
    // Issue #310: Link resolution to agenda item
    pub agenda_item_index: Option<usize>, // Index into meeting.agenda Vec

    /// La personne dont la mission fait l'objet de cette délibération.
    ///
    /// Art. 3.87 § 9 : « Aucune personne mandatée ou employée par
    /// l'association [...] ne peut participer personnellement ou par
    /// procuration aux délibérations et aux votes **relatifs à la mission qui
    /// lui a été confiée**. »
    ///
    /// La règle est étroite : elle n'écarte pas le prestataire de toute
    /// l'assemblée, seulement des points qui le concernent. Un entrepreneur
    /// copropriétaire vote sur le budget ; il ne vote pas sur l'attribution du
    /// marché qu'il brigue.
    ///
    /// `None` est le cas courant — la plupart des résolutions ne portent la
    /// mission de personne.
    pub prestataire_de_la_mission: Option<Uuid>,
    pub created_at: DateTime<Utc>,
    pub voted_at: Option<DateTime<Utc>>,
}

/// Un pourcentage lisible, à partir de voix exactes.
///
/// Le calcul se fait en `Decimal` puis se convertit à la fin : diviser des
/// `f64` réintroduirait l'inexactitude que l'ADR-0008 bannit. La conversion
/// finale est un **affichage**, pas une base de décision — les majorités se
/// calculent sur les `Decimal`, jamais sur ce nombre.
fn pourcentage(part: Decimal, total: Decimal) -> f64 {
    if total <= Decimal::ZERO {
        return 0.0;
    }
    (part * Decimal::from(100) / total)
        .to_string()
        .parse()
        .unwrap_or(0.0)
}

impl Resolution {
    /// Crée une nouvelle résolution
    /// Issue #310: Optional agenda_item_index for Art. 3.87 CC compliance (Belgian law)
    pub fn new(
        meeting_id: Uuid,
        title: String,
        description: String,
        resolution_type: ResolutionType,
        majority_required: MajorityType,
        agenda_item_index: Option<usize>,
    ) -> Result<Self, String> {
        Self::new_avec_prestataire(
            meeting_id,
            title,
            description,
            resolution_type,
            majority_required,
            agenda_item_index,
            None,
        )
    }

    /// La même résolution, en désignant la personne dont elle traite la
    /// mission (Art. 3.87 § 9).
    #[allow(clippy::too_many_arguments)]
    pub fn new_avec_prestataire(
        meeting_id: Uuid,
        title: String,
        description: String,
        resolution_type: ResolutionType,
        majority_required: MajorityType,
        agenda_item_index: Option<usize>,
        prestataire_de_la_mission: Option<Uuid>,
    ) -> Result<Self, String> {
        if title.is_empty() {
            return Err("Resolution title cannot be empty".to_string());
        }
        if description.is_empty() {
            return Err("Resolution description cannot be empty".to_string());
        }

        let now = Utc::now();
        Ok(Self {
            id: Uuid::new_v4(),
            meeting_id,
            title,
            description,
            resolution_type,
            majority_required,
            vote_count_pour: 0,
            vote_count_contre: 0,
            vote_count_abstention: 0,
            total_voting_power_pour: Decimal::ZERO,
            total_voting_power_contre: Decimal::ZERO,
            total_voting_power_abstention: Decimal::ZERO,
            status: ResolutionStatus::Pending,
            agenda_item_index,
            prestataire_de_la_mission,
            created_at: now,
            voted_at: None,
            kind: ResolutionKind::Standard,
        })
    }

    /// La résolution d'évaluation des prestataires que `generate_ago_resolutions`
    /// ajoute d'office à toute AGO (Art. 3.89 § 5, 12° Code Civil belge — Story
    /// 4.6, #581).
    ///
    /// Construite directement plutôt que via `new_avec_prestataire` : son
    /// titre et sa description sont fixes et jamais vides, donc jamais
    /// faillibles — un `Result` ici n'aurait pas d'état d'erreur atteignable,
    /// et forcerait l'appelant à `unwrap()` un cas qui ne se produit pas.
    pub fn new_evaluation_contractors_auto(meeting_id: Uuid) -> Self {
        let now = Utc::now();
        Self {
            id: Uuid::new_v4(),
            meeting_id,
            title: "Évaluation des prestataires".to_string(),
            description: "Évaluation de l'exécution des contrats en cours, inscrite d'office \
                à l'ordre du jour de l'assemblée ordinaire (Art. 3.89 § 5, 12° Code Civil belge)."
                .to_string(),
            resolution_type: ResolutionType::Ordinary,
            majority_required: MajorityType::Absolute,
            vote_count_pour: 0,
            vote_count_contre: 0,
            vote_count_abstention: 0,
            total_voting_power_pour: Decimal::ZERO,
            total_voting_power_contre: Decimal::ZERO,
            total_voting_power_abstention: Decimal::ZERO,
            status: ResolutionStatus::Pending,
            agenda_item_index: None,
            prestataire_de_la_mission: None,
            created_at: now,
            voted_at: None,
            kind: ResolutionKind::EvaluationContractorsAuto,
        }
    }

    /// Une résolution générée d'office (Story 4.6) n'est ni supprimable ni
    /// modifiable par l'organe qu'elle évalue — c'est le cœur de la story :
    /// le syndic ne retire pas son propre bulletin de notes de l'ordre du
    /// jour. Dérivé de `kind`, jamais stocké séparément, pour qu'aucune
    /// écriture (changement de statut, de titre…) ne puisse désynchroniser
    /// la protection de ce qu'elle protège.
    pub fn is_auto_generated(&self) -> bool {
        self.kind == ResolutionKind::EvaluationContractorsAuto
    }

    /// Enregistre un vote "Pour" et met à jour les compteurs
    pub fn record_vote_pour(&mut self, voting_power: Decimal) {
        self.vote_count_pour += 1;
        self.total_voting_power_pour += voting_power;
    }

    /// Enregistre un vote "Contre" et met à jour les compteurs
    pub fn record_vote_contre(&mut self, voting_power: Decimal) {
        self.vote_count_contre += 1;
        self.total_voting_power_contre += voting_power;
    }

    /// Enregistre une abstention et met à jour les compteurs
    pub fn record_abstention(&mut self, voting_power: Decimal) {
        self.vote_count_abstention += 1;
        self.total_voting_power_abstention += voting_power;
    }

    /// Refait le décompte pondéré à partir des bulletins et de leur poids
    /// retenu, après application du plafond de l'Art. 3.87 § 7 al. 4.
    ///
    /// Les compteurs accumulés au fil des votes reflètent les voix **brutes**.
    /// Quand un votant est plafonné, ils ne valent plus rien pour établir la
    /// majorité : il faut repartir des bulletins. Le nombre de votants, lui,
    /// ne change pas — c'est le poids qui est réduit, pas le droit de voter.
    ///
    /// `poids_retenus` suit l'ordre de `votes`, tel que le rend
    /// `repartir_le_plafond`.
    pub fn recompter_avec(&mut self, votes: &[super::vote::Vote], poids_retenus: &[Decimal]) {
        use super::vote::VoteChoice;

        self.total_voting_power_pour = Decimal::ZERO;
        self.total_voting_power_contre = Decimal::ZERO;
        self.total_voting_power_abstention = Decimal::ZERO;

        for (vote, poids) in votes.iter().zip(poids_retenus) {
            match vote.vote_choice {
                VoteChoice::Pour => self.total_voting_power_pour += poids,
                VoteChoice::Contre => self.total_voting_power_contre += poids,
                VoteChoice::Abstention => self.total_voting_power_abstention += poids,
            }
        }
    }

    /// Calcule le résultat du vote en fonction du type de majorité — Art. 3.88 §1 Code Civil belge
    pub fn calculate_result(&self, total_voting_power: Decimal) -> ResolutionStatus {
        let expressed = self.total_voting_power_pour + self.total_voting_power_contre;

        match &self.majority_required {
            MajorityType::Absolute => {
                // Art. 3.88 §1: >50% des voix exprimées (hors abstentions)
                if expressed > Decimal::ZERO && self.total_voting_power_pour > expressed / dec!(2) {
                    ResolutionStatus::Adopted
                } else {
                    ResolutionStatus::Rejected
                }
            }
            MajorityType::TwoThirds => {
                // Art. 3.88 §1, 1°: ≥2/3 des voix exprimées
                if expressed > Decimal::ZERO
                    && self.total_voting_power_pour / expressed >= dec!(2) / dec!(3)
                {
                    ResolutionStatus::Adopted
                } else {
                    ResolutionStatus::Rejected
                }
            }
            MajorityType::FourFifths => {
                // Art. 3.88 §1, 2°: ≥4/5 des voix exprimées
                if expressed > Decimal::ZERO
                    && self.total_voting_power_pour / expressed >= dec!(4) / dec!(5)
                {
                    ResolutionStatus::Adopted
                } else {
                    ResolutionStatus::Rejected
                }
            }
            MajorityType::Unanimity => {
                // Art. 3.88 §1, 3°: 100% de TOUS les tantièmes (pas juste les présents)
                // total_voting_power = total building tantièmes (e.g. 10000)
                if total_voting_power > Decimal::ZERO
                    && (self.total_voting_power_pour - total_voting_power).abs() < dec!(0.01)
                {
                    ResolutionStatus::Adopted
                } else {
                    ResolutionStatus::Rejected
                }
            }
        }
    }

    /// Clôture le vote et finalise le statut
    pub fn close_voting(&mut self, total_voting_power: Decimal) -> Result<(), String> {
        if self.status != ResolutionStatus::Pending {
            return Err("Voting already closed for this resolution".to_string());
        }

        self.status = self.calculate_result(total_voting_power);
        self.voted_at = Some(Utc::now());
        Ok(())
    }

    /// Retourne le nombre total de votes exprimés
    pub fn total_votes(&self) -> i32 {
        self.vote_count_pour + self.vote_count_contre + self.vote_count_abstention
    }

    /// Le total des voix exprimées, abstentions exclues.
    ///
    /// Art. 3.87 § 8 : « Les abstentions, les votes nuls et blancs ne sont pas
    /// considérés comme des voix émises pour le calcul de la majorité
    /// requise. » C'est donc ce total, et non celui de tous les présents, qui
    /// sert de dénominateur à la majorité.
    pub fn voix_exprimees(&self) -> Decimal {
        self.total_voting_power_pour + self.total_voting_power_contre
    }

    /// La part des voix « pour », en pourcentage des voix **exprimées**.
    ///
    /// Art. 3.87 § 6 : « Chaque copropriétaire dispose d'un nombre de voix
    /// correspondant à sa quote-part dans les parties communes. » Le droit
    /// belge compte donc des **voix**, jamais des têtes.
    ///
    /// Ce pourcentage comptait auparavant les bulletins : trois votants dont
    /// un majoritaire donnaient « 33 % pour » alors qu'il pesait 55 % des
    /// tantièmes. Un syndic lisant cet écran voyait l'inverse du droit.
    /// Constaté en recette le 2026-09-04.
    ///
    /// Le dénominateur est celui de la majorité, pour que le pourcentage
    /// affiché et le résultat proclamé se répondent.
    pub fn pour_percentage(&self) -> f64 {
        pourcentage(self.total_voting_power_pour, self.voix_exprimees())
    }

    /// La part des voix « contre », sur la même base que `pour_percentage`.
    pub fn contre_percentage(&self) -> f64 {
        pourcentage(self.total_voting_power_contre, self.voix_exprimees())
    }

    /// La part des abstentions, rapportée à **toutes** les voix présentes.
    ///
    /// Dénominateur différent de celui des deux précédents, à dessein : une
    /// abstention ne participe pas à la majorité (Art. 3.87 § 8), donc la
    /// rapporter aux seules voix exprimées n'aurait aucun sens — elle en est
    /// exclue par définition. Ce qu'un syndic veut savoir, c'est quelle part
    /// de l'assemblée s'est abstenue.
    pub fn abstention_percentage(&self) -> f64 {
        let presentes = self.voix_exprimees() + self.total_voting_power_abstention;
        pourcentage(self.total_voting_power_abstention, presentes)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_create_resolution_success() {
        let meeting_id = Uuid::new_v4();
        let resolution = Resolution::new(
            meeting_id,
            "Approbation des comptes 2024".to_string(),
            "Vote pour approuver les comptes annuels de l'exercice 2024".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        );

        assert!(resolution.is_ok());
        let resolution = resolution.unwrap();
        assert_eq!(resolution.meeting_id, meeting_id);
        assert_eq!(resolution.status, ResolutionStatus::Pending);
        assert_eq!(resolution.total_votes(), 0);
        assert_eq!(resolution.agenda_item_index, Some(0));
    }

    #[test]
    fn test_create_resolution_without_agenda_item() {
        let meeting_id = Uuid::new_v4();
        let resolution = Resolution::new(
            meeting_id,
            "Approbation des comptes 2024".to_string(),
            "Vote pour approuver les comptes annuels de l'exercice 2024".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            None,
        );

        assert!(resolution.is_ok());
        let resolution = resolution.unwrap();
        assert_eq!(resolution.agenda_item_index, None);
    }

    #[test]
    fn test_create_resolution_empty_title_fails() {
        let meeting_id = Uuid::new_v4();
        let resolution = Resolution::new(
            meeting_id,
            "".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        );

        assert!(resolution.is_err());
        assert_eq!(resolution.unwrap_err(), "Resolution title cannot be empty");
    }

    #[test]
    fn test_record_votes() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        resolution.record_vote_pour(dec!(100));
        resolution.record_vote_pour(dec!(150));
        resolution.record_vote_contre(dec!(200));
        resolution.record_abstention(dec!(50));

        assert_eq!(resolution.vote_count_pour, 2);
        assert_eq!(resolution.vote_count_contre, 1);
        assert_eq!(resolution.vote_count_abstention, 1);
        assert_eq!(resolution.total_voting_power_pour, dec!(250));
        assert_eq!(resolution.total_voting_power_contre, dec!(200));
        assert_eq!(resolution.total_voting_power_abstention, dec!(50));
        assert_eq!(resolution.total_votes(), 4);
    }

    // ===== Absolute majority (Art. 3.88 §1) — abstentions excluded =====

    #[test]
    fn test_calculate_result_absolute_majority_adopted() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        // Pour=300, Contre=150 → expressed=450, 300 > 225 → Adopted
        resolution.record_vote_pour(dec!(300));
        resolution.record_vote_contre(dec!(150));
        resolution.record_abstention(dec!(50));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    #[test]
    fn test_calculate_result_absolute_majority_rejected() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        // Pour=150, Contre=300 → expressed=450, 150 < 225 → Rejected
        resolution.record_vote_pour(dec!(150));
        resolution.record_vote_contre(dec!(300));
        resolution.record_abstention(dec!(50));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    #[test]
    fn test_absolute_majority_abstentions_excluded() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        // Pour=300, Contre=200, Abstention=500 → expressed=500, 300 > 250 → Adopted
        // Abstentions are excluded: 300 is more than half of (300+200)
        resolution.record_vote_pour(dec!(300));
        resolution.record_vote_contre(dec!(200));
        resolution.record_abstention(dec!(500));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    // ===== Two-thirds majority (Art. 3.88 §1, 1°) — abstentions excluded =====

    #[test]
    fn test_calculate_result_two_thirds_majority_adopted() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::TwoThirds,
            Some(0),
        )
        .unwrap();

        // Pour=700, Contre=200 → expressed=900, 700/900 = 77.8% >= 66.7% → Adopted
        resolution.record_vote_pour(dec!(700));
        resolution.record_vote_contre(dec!(200));
        resolution.record_abstention(dec!(100));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    #[test]
    fn test_calculate_result_two_thirds_majority_rejected() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::TwoThirds,
            Some(0),
        )
        .unwrap();

        // Pour=600, Contre=300 → expressed=900, 600/900 = 66.7% >= 66.7% → Adopted (boundary)
        // Actually 600/900 = 0.6667 which is >= 2/3 = 0.6667 → Adopted
        resolution.record_vote_pour(dec!(600));
        resolution.record_vote_contre(dec!(300));
        resolution.record_abstention(dec!(100));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    #[test]
    fn test_two_thirds_majority_barely_rejected() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::TwoThirds,
            Some(0),
        )
        .unwrap();

        // Pour=500, Contre=300 → expressed=800, 500/800 = 62.5% < 66.7% → Rejected
        resolution.record_vote_pour(dec!(500));
        resolution.record_vote_contre(dec!(300));
        resolution.record_abstention(dec!(200));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    #[test]
    fn test_two_thirds_abstentions_excluded() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::TwoThirds,
            Some(0),
        )
        .unwrap();

        // Pour=400, Contre=100, Abstention=500 → expressed=500, 400/500 = 80% >= 66.7% → Adopted
        resolution.record_vote_pour(dec!(400));
        resolution.record_vote_contre(dec!(100));
        resolution.record_abstention(dec!(500));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    // ===== Four-fifths majority (Art. 3.88 §1, 2°) — abstentions excluded =====

    #[test]
    fn test_calculate_result_four_fifths_majority_adopted() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::FourFifths,
            Some(0),
        )
        .unwrap();

        // Pour=800, Contre=100 → expressed=900, 800/900 = 88.9% >= 80% → Adopted
        resolution.record_vote_pour(dec!(800));
        resolution.record_vote_contre(dec!(100));
        resolution.record_abstention(dec!(100));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    #[test]
    fn test_calculate_result_four_fifths_majority_rejected() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::FourFifths,
            Some(0),
        )
        .unwrap();

        // Pour=700, Contre=200 → expressed=900, 700/900 = 77.8% < 80% → Rejected
        resolution.record_vote_pour(dec!(700));
        resolution.record_vote_contre(dec!(200));
        resolution.record_abstention(dec!(100));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    #[test]
    fn test_four_fifths_abstentions_excluded() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::FourFifths,
            Some(0),
        )
        .unwrap();

        // Pour=400, Contre=50, Abstention=550 → expressed=450, 400/450 = 88.9% >= 80% → Adopted
        resolution.record_vote_pour(dec!(400));
        resolution.record_vote_contre(dec!(50));
        resolution.record_abstention(dec!(550));

        let result = resolution.calculate_result(dec!(1000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    // ===== Bornes exactes des majorités (#1173, A11) =====

    /// Le résultat d'un vote sans abstention, sur un acte de base de 1000.
    fn depouiller(majorite: MajorityType, pour: Decimal, contre: Decimal) -> ResolutionStatus {
        let mut resolution = Resolution::new(
            Uuid::new_v4(),
            "Borne".to_string(),
            "Borne exacte".to_string(),
            ResolutionType::Extraordinary,
            majorite,
            Some(0),
        )
        .unwrap();
        resolution.record_vote_pour(pour);
        resolution.record_vote_contre(contre);
        resolution.calculate_result(dec!(1000))
    }

    /// « La majorité absolue » : la moitié pile ne suffit pas.
    #[test]
    fn edge_majorite_absolue_a_egalite_est_rejetee() {
        let vote = |pour, contre| depouiller(MajorityType::Absolute, pour, contre);
        assert_eq!(vote(dec!(500), dec!(500)), ResolutionStatus::Rejected);
        assert_eq!(vote(dec!(500.01), dec!(499.99)), ResolutionStatus::Adopted);
    }

    /// « Les deux tiers » et « les quatre cinquièmes » : la borne est comprise.
    #[test]
    fn edge_deux_tiers_exacts_suffisent() {
        let vote = |pour, contre| depouiller(MajorityType::TwoThirds, pour, contre);
        assert_eq!(vote(dec!(600), dec!(300)), ResolutionStatus::Adopted);
        assert_eq!(vote(dec!(599.99), dec!(300.01)), ResolutionStatus::Rejected);
    }

    #[test]
    fn edge_quatre_cinquiemes_exacts_suffisent() {
        let vote = |pour, contre| depouiller(MajorityType::FourFifths, pour, contre);
        assert_eq!(vote(dec!(800), dec!(200)), ResolutionStatus::Adopted);
        assert_eq!(vote(dec!(799.99), dec!(200.01)), ResolutionStatus::Rejected);
    }

    // ===== Unanimity (Art. 3.88 §1, 3°) — requires ALL tantièmes =====

    #[test]
    fn test_calculate_result_unanimity_adopted() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::Unanimity,
            Some(0),
        )
        .unwrap();

        // Pour=10000 == total_voting_power → Adopted
        resolution.record_vote_pour(dec!(10000));

        let result = resolution.calculate_result(dec!(10000));
        assert_eq!(result, ResolutionStatus::Adopted);
    }

    #[test]
    fn test_calculate_result_unanimity_rejected_missing_votes() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::Unanimity,
            Some(0),
        )
        .unwrap();

        // Pour=9000 < total_voting_power=10000 (absent owners not accounted for) → Rejected
        resolution.record_vote_pour(dec!(9000));

        let result = resolution.calculate_result(dec!(10000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    #[test]
    fn test_unanimity_requires_all_tantiemes_not_just_present() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::Unanimity,
            Some(0),
        )
        .unwrap();

        // All present vote Pour but some owners are absent
        // Pour=8000, Contre=0, Abstention=0, but total building = 10000 → Rejected
        resolution.record_vote_pour(dec!(8000));

        let result = resolution.calculate_result(dec!(10000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    #[test]
    fn test_unanimity_rejected_with_abstention() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Extraordinary,
            MajorityType::Unanimity,
            Some(0),
        )
        .unwrap();

        // Pour=9500, Abstention=500 → Pour != total → Rejected (abstentions count as NOT pour)
        resolution.record_vote_pour(dec!(9500));
        resolution.record_abstention(dec!(500));

        let result = resolution.calculate_result(dec!(10000));
        assert_eq!(result, ResolutionStatus::Rejected);
    }

    // ===== Close voting =====

    #[test]
    fn test_close_voting_success() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        resolution.record_vote_pour(dec!(300));
        resolution.record_vote_contre(dec!(150));

        let result = resolution.close_voting(dec!(1000));
        assert!(result.is_ok());
        assert_eq!(resolution.status, ResolutionStatus::Adopted);
        assert!(resolution.voted_at.is_some());
    }

    #[test]
    fn test_close_voting_already_closed_fails() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        resolution.record_vote_pour(dec!(300));
        resolution.close_voting(dec!(1000)).unwrap();

        let result = resolution.close_voting(dec!(1000));
        assert!(result.is_err());
        assert_eq!(
            result.unwrap_err(),
            "Voting already closed for this resolution"
        );
    }

    #[test]
    fn test_percentages() {
        let meeting_id = Uuid::new_v4();
        let mut resolution = Resolution::new(
            meeting_id,
            "Test Resolution".to_string(),
            "Description".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(0),
        )
        .unwrap();

        resolution.record_vote_pour(dec!(100));
        resolution.record_vote_pour(dec!(100)); // 200 voix pour
        resolution.record_vote_contre(dec!(100)); // 100 voix contre
        resolution.record_abstention(dec!(100)); // 100 voix d'abstention

        // Sur les voix EXPRIMÉES (300), abstentions exclues par l'Art. 3.87 § 8.
        assert!((resolution.pour_percentage() - 66.666_666).abs() < 0.001);
        assert!((resolution.contre_percentage() - 33.333_333).abs() < 0.001);
        // L'abstention se rapporte à toutes les voix présentes (400).
        assert_eq!(resolution.abstention_percentage(), 25.0);
    }

    /// Art. 3.87 § 6 — le droit belge compte des voix, pas des têtes.
    ///
    /// Scénario de la recette du 2026-09-04 : trois votants, dont un pesant
    /// 550 tantièmes sur 1000. L'écran affichait « 33 % pour » — le tiers des
    /// bulletins — alors qu'il pesait 55 % des voix. Un syndic y lisait
    /// l'inverse du droit.
    #[test]
    fn les_pourcentages_comptent_des_voix_pas_des_tetes() {
        let mut resolution = Resolution::new(
            Uuid::new_v4(),
            "Approbation des comptes".to_string(),
            "Comptes annuels".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(1),
        )
        .unwrap();

        resolution.record_vote_pour(dec!(550)); // un seul bulletin, mais 55 %
        resolution.record_vote_contre(dec!(250));
        resolution.record_vote_contre(dec!(200));

        // Un tiers des bulletins, mais 55 % des voix.
        assert_eq!(resolution.vote_count_pour, 1);
        assert_eq!(resolution.vote_count_contre, 2);
        assert_eq!(resolution.pour_percentage(), 55.0);
        assert_eq!(resolution.contre_percentage(), 45.0);
    }

    // ===== MajorityType::satisfait (issue #635) =====

    /// @happy — la majorité obtenue égale exactement le seuil requis.
    #[test]
    fn happy_deux_tiers_satisfait_deux_tiers() {
        assert!(MajorityType::TwoThirds.satisfait(&MajorityType::TwoThirds));
    }

    /// @edge — une majorité plus exigeante que celle requise satisfait
    /// toujours le seuil (l'unanimité n'est pas « moins » que les 2/3).
    #[test]
    fn edge_unanimite_satisfait_deux_tiers() {
        assert!(MajorityType::Unanimity.satisfait(&MajorityType::TwoThirds));
        assert!(MajorityType::FourFifths.satisfait(&MajorityType::TwoThirds));
    }

    /// @security — la majorité simple (absolue) ne satisfait PAS un seuil de
    /// deux tiers : contourner le seuil qualifié par un vote simple doit être
    /// détectable.
    #[test]
    fn security_majorite_absolue_ne_satisfait_pas_deux_tiers() {
        assert!(!MajorityType::Absolute.satisfait(&MajorityType::TwoThirds));
    }

    /// @negative — un seuil non atteint reste non atteint quel que soit le
    /// sens de comparaison (pas de panic, résultat booléen stable).
    #[test]
    fn negative_quatre_cinquiemes_ne_satisfait_pas_unanimite() {
        assert!(!MajorityType::FourFifths.satisfait(&MajorityType::Unanimity));
    }

    // ===== Resolution::is_auto_generated (Story 4.6, #581) =====

    /// @happy — `generate_ago_resolutions` construit une résolution marquée
    /// `EvaluationContractorsAuto`, immédiatement reconnue comme auto-générée.
    #[test]
    fn happy_resolution_evaluation_contractors_auto_est_auto_generee() {
        let resolution = Resolution::new_evaluation_contractors_auto(Uuid::new_v4());
        assert_eq!(resolution.kind, ResolutionKind::EvaluationContractorsAuto);
        assert!(resolution.is_auto_generated());
        assert_eq!(resolution.status, ResolutionStatus::Pending);
    }

    /// @edge — un syndic peut nommer une résolution ordinaire du même titre ;
    /// seul `kind` fait foi, jamais un intitulé qui pourrait coïncider.
    #[test]
    fn edge_resolution_standard_homonyme_nest_pas_auto_generee() {
        let resolution = Resolution::new(
            Uuid::new_v4(),
            "Évaluation des prestataires".to_string(),
            "Point ajouté manuellement par le syndic".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            None,
        )
        .unwrap();
        assert!(!resolution.is_auto_generated());
    }

    /// @security — le prédicat qui protège la résolution contre la
    /// suppression/l'édition ne se fie qu'à `kind` : ni un changement de
    /// statut ni un renommage ne peuvent lever ou forger la protection.
    #[test]
    fn security_is_auto_generated_repose_uniquement_sur_kind() {
        let mut resolution = Resolution::new_evaluation_contractors_auto(Uuid::new_v4());
        resolution.status = ResolutionStatus::Adopted;
        resolution.title = "Renommée par un tiers".to_string();
        assert!(resolution.is_auto_generated());
    }

    /// @negative — deux résolutions auto-générées pour deux réunions
    /// distinctes restent deux entités séparées (pas d'ID ni de réunion
    /// partagés par erreur de construction).
    #[test]
    fn negative_deux_resolutions_auto_generees_ne_partagent_rien() {
        let meeting_a = Uuid::new_v4();
        let meeting_b = Uuid::new_v4();
        let a = Resolution::new_evaluation_contractors_auto(meeting_a);
        let b = Resolution::new_evaluation_contractors_auto(meeting_b);
        assert_ne!(a.id, b.id);
        assert_eq!(a.meeting_id, meeting_a);
        assert_eq!(b.meeting_id, meeting_b);
    }

    /// Une résolution sans aucun vote ne divise pas par zéro.
    #[test]
    fn sans_vote_les_pourcentages_valent_zero() {
        let resolution = Resolution::new(
            Uuid::new_v4(),
            "Rien".to_string(),
            "Aucun vote".to_string(),
            ResolutionType::Ordinary,
            MajorityType::Absolute,
            Some(1),
        )
        .unwrap();

        assert_eq!(resolution.pour_percentage(), 0.0);
        assert_eq!(resolution.contre_percentage(), 0.0);
        assert_eq!(resolution.abstention_percentage(), 0.0);
    }
}
