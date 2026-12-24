use crate::application::dto::ChargeDistributionResponseDto;
use crate::application::ports::{
    AcpRepository, BuildingRepository, ChargeDistributionRepository, ExpenseRepository,
    UnitOwnerRepository,
};
use crate::domain::entities::{ApprovalStatus, ChargeDistribution};
use rust_decimal::Decimal;
use std::sync::Arc;
use uuid::Uuid;

pub struct ChargeDistributionUseCases {
    distribution_repository: Arc<dyn ChargeDistributionRepository>,
    expense_repository: Arc<dyn ExpenseRepository>,
    unit_owner_repository: Arc<dyn UnitOwnerRepository>,
    /// Track H Story H7 — validate-before-compute ACP-level (FR-CL1). Optional.
    /// Quand présents (wiring `main.rs`), le pre-check `Acp::assert_conformant?`
    /// s'exécute avant la répartition des charges (calcul interdit sur ACP non
    /// conforme — répartition = parties communes, Art. 3.86).
    building_repository: Option<Arc<dyn BuildingRepository>>,
    acp_repository: Option<Arc<dyn AcpRepository>>,
}

impl ChargeDistributionUseCases {
    pub fn new(
        distribution_repository: Arc<dyn ChargeDistributionRepository>,
        expense_repository: Arc<dyn ExpenseRepository>,
        unit_owner_repository: Arc<dyn UnitOwnerRepository>,
    ) -> Self {
        Self {
            distribution_repository,
            expense_repository,
            unit_owner_repository,
            building_repository: None,
            acp_repository: None,
        }
    }

    /// Track H Story H7 — wiring complet (validate-before-compute ACP-level).
    pub fn with_full_wiring(
        distribution_repository: Arc<dyn ChargeDistributionRepository>,
        expense_repository: Arc<dyn ExpenseRepository>,
        unit_owner_repository: Arc<dyn UnitOwnerRepository>,
        building_repository: Arc<dyn BuildingRepository>,
        acp_repository: Arc<dyn AcpRepository>,
    ) -> Self {
        Self {
            distribution_repository,
            expense_repository,
            unit_owner_repository,
            building_repository: Some(building_repository),
            acp_repository: Some(acp_repository),
        }
    }

    /// Track H Story H7 — pre-check conformité copropriété (ACP). Résout
    /// `building.acp_id` puis agrège les métriques de tous les blocs.
    async fn assert_acp_conformant(&self, building_id: Uuid) -> Result<(), String> {
        let (Some(building_repo), Some(acp_repo)) =
            (&self.building_repository, &self.acp_repository)
        else {
            return Ok(());
        };
        let building = building_repo
            .find_by_id(building_id)
            .await?
            .ok_or_else(|| "Building not found".to_string())?;
        let (acp, metrics) = acp_repo
            .find_by_id_with_metrics(building.acp_id)
            .await
            .map_err(|e| e.to_string())?
            .ok_or_else(|| "ACP not found".to_string())?;
        acp.assert_conformant(&metrics)?; // bridge String (H5)
        Ok(())
    }

    /// Calculer et sauvegarder la répartition des charges pour une facture approuvée
    pub async fn calculate_and_save_distribution(
        &self,
        expense_id: Uuid,
    ) -> Result<Vec<ChargeDistributionResponseDto>, String> {
        // 1. Récupérer la facture
        let expense = self
            .expense_repository
            .find_by_id(expense_id)
            .await?
            .ok_or_else(|| "Expense/Invoice not found".to_string())?;

        // 2. Vérifier que la facture est approuvée
        if expense.approval_status != ApprovalStatus::Approved {
            return Err(format!(
                "Cannot calculate distribution for non-approved invoice (status: {:?})",
                expense.approval_status
            ));
        }

        // 2bis. Track H Story H2 — validate-before-compute gate (Art. 3.85 CC).
        // L'immeuble doit être conforme pour répartir : sinon delta sur quotas
        // → distribution erronée. Pre-check bloque AVANT le calcul.
        self.assert_acp_conformant(expense.building_id).await?;

        // 3. Récupérer le montant TTC à répartir
        let total_amount = expense.amount_incl_vat.unwrap_or(expense.amount);

        // 4. Quotes-parts de CHARGE des détenteurs actifs (Art. 3.84).
        //
        // `find_active_by_building` renvoyait le pourcentage de détention brut,
        // dont la somme vaut le NOMBRE DE LOTS. La répartition échouait donc
        // sur tout immeuble de plus d'un lot, avec « Total quota percentage
        // exceeds 100% (got: 400.00000) » sur un immeuble pourtant conforme.
        let unit_ownerships = self
            .unit_owner_repository
            .find_active_quota_shares_by_building(expense.building_id)
            .await?;

        if unit_ownerships.is_empty() {
            return Err("No active unit-owner relationships found for this building".to_string());
        }

        // Relevé AVANT le calcul, qui consomme `unit_ownerships` : ce sont les
        // deux nombres qui disent pourquoi une répartition ne couvre pas.
        let lots_detenus: std::collections::HashSet<Uuid> = unit_ownerships
            .iter()
            .map(|(unit_id, _, _)| *unit_id)
            .collect();
        let somme_des_parts: Decimal = unit_ownerships.iter().map(|(_, _, part)| *part).sum();

        // 5. Calculer les distributions
        let distributions =
            ChargeDistribution::calculate_distributions(expense_id, total_amount, unit_ownerships)?;

        // 5bis. La somme répartie doit égaler la charge, au centime près.
        //
        // `verify_distribution` existait, testée, et n'avait AUCUN appelant :
        // troisième garde-fou dormant de ce module, après `resolve_owner_quota`
        // et `expense_has_journal_entries`.
        //
        // Ce qu'il rattrape le plus souvent : des lots SANS DÉTENTEUR ACTIF.
        // `find_active_quota_shares_by_building` ne renvoie que les lots
        // détenus ; la quote-part des autres n'est réclamée à personne et la
        // somme tombe sous 1. Un immeuble de douze lots dont un seul est
        // rattaché répartit un douzième de la charge. Le message le dit
        // maintenant, avec la somme des parts et le nombre de lots — il
        // n'accusait auparavant que la seconde cause, envoyant vérifier des
        // tantièmes parfaitement corrects.
        //
        // Ce qu'il rattrape aussi : la base de tantièmes est stockée
        // DEUX FOIS — `acps.total_tantiemes`, qui fonde le contrôle de
        // conformité, et `buildings.total_tantiemes`, qui fonde le calcul des
        // quotes-parts. Les deux sont saisissables séparément par un
        // administrateur et rien ne les tient ensemble. Une divergence produit
        // une répartition qui ne couvre pas la charge, ou qui la dépasse, sans
        // qu'aucune étape ne s'en aperçoive.
        //
        // Répartir 2 420 € en 2 418 € ou en 2 422 € n'est pas un détail
        // d'affichage : ce sont les montants réclamés aux copropriétaires.
        if !ChargeDistribution::verify_distribution(&distributions, total_amount) {
            let reparti = ChargeDistribution::total_distributed(&distributions);
            return Err(format!(
                "Distribution does not cover the charge: {reparti} distributed for \
                 {total_amount} due (delta {delta}). La somme des quotes-parts \
                 actives vaut {somme_des_parts} pour 1 attendu, répartie sur \
                 {nb_lots} lot(s) détenu(s).\n\
                 \n\
                 Deux causes possibles, dans cet ordre de fréquence :\n\
                 1. des lots sans détenteur actif — leur quote-part n'est alors \
                 réclamée à personne, et la somme des parts tombe sous 1 ;\n\
                 2. une divergence entre `acps.total_tantiemes` et \
                 `buildings.total_tantiemes`, qui sont saisis séparément et que \
                 rien ne tient ensemble.",
                reparti = reparti,
                total_amount = total_amount,
                delta = reparti - total_amount,
                somme_des_parts = somme_des_parts,
                nb_lots = lots_detenus.len(),
            ));
        }

        // 6. Sauvegarder en masse
        let saved_distributions = self
            .distribution_repository
            .create_bulk(&distributions)
            .await?;

        // 7. Convertir en DTOs
        Ok(saved_distributions
            .iter()
            .map(|d| self.to_response_dto(d))
            .collect())
    }

    /// Récupérer la répartition d'une facture
    pub async fn get_distribution_by_expense(
        &self,
        expense_id: Uuid,
    ) -> Result<Vec<ChargeDistributionResponseDto>, String> {
        let distributions = self
            .distribution_repository
            .find_by_expense(expense_id)
            .await?;
        Ok(distributions
            .iter()
            .map(|d| self.to_response_dto(d))
            .collect())
    }

    /// Récupérer toutes les distributions pour un propriétaire
    pub async fn get_distributions_by_owner(
        &self,
        owner_id: Uuid,
    ) -> Result<Vec<ChargeDistributionResponseDto>, String> {
        let distributions = self.distribution_repository.find_by_owner(owner_id).await?;
        Ok(distributions
            .iter()
            .map(|d| self.to_response_dto(d))
            .collect())
    }

    /// Récupérer le montant total dû par un propriétaire
    pub async fn get_total_due_by_owner(&self, owner_id: Uuid) -> Result<Decimal, String> {
        self.distribution_repository
            .get_total_due_by_owner(owner_id)
            .await
    }

    /// Supprimer les distributions d'une facture (si annulée)
    pub async fn delete_distribution_by_expense(&self, expense_id: Uuid) -> Result<(), String> {
        self.distribution_repository
            .delete_by_expense(expense_id)
            .await
    }

    fn to_response_dto(&self, distribution: &ChargeDistribution) -> ChargeDistributionResponseDto {
        ChargeDistributionResponseDto {
            id: distribution.id.to_string(),
            expense_id: distribution.expense_id.to_string(),
            unit_id: distribution.unit_id.to_string(),
            owner_id: distribution.owner_id.to_string(),
            quota_percentage: distribution.quota_percentage,
            amount_due: distribution.amount_due,
            distribution_criteria: distribution.distribution_criteria.to_string(),
            created_at: distribution.created_at.to_rfc3339(),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::application::dto::{ExpenseFilters, PageRequest};
    use crate::application::ports::{
        ChargeDistributionRepository, ExpenseRepository, UnitOwnerRepository,
    };
    use crate::domain::entities::{
        ApprovalStatus, ChargeDistribution, Expense, ExpenseCategory, PaymentStatus, UnitOwner,
    };
    use async_trait::async_trait;
    use chrono::Utc;
    use rust_decimal_macros::dec;
    use std::collections::HashMap;
    use std::sync::Mutex;

    // ========== Mock ChargeDistributionRepository ==========

    struct MockChargeDistributionRepository {
        distributions: Mutex<HashMap<Uuid, ChargeDistribution>>,
    }

    impl MockChargeDistributionRepository {
        fn new() -> Self {
            Self {
                distributions: Mutex::new(HashMap::new()),
            }
        }
    }

    #[async_trait]
    impl ChargeDistributionRepository for MockChargeDistributionRepository {
        async fn create(
            &self,
            distribution: &ChargeDistribution,
        ) -> Result<ChargeDistribution, String> {
            let mut distributions = self.distributions.lock().unwrap();
            distributions.insert(distribution.id, distribution.clone());
            Ok(distribution.clone())
        }

        async fn create_bulk(
            &self,
            distributions: &[ChargeDistribution],
        ) -> Result<Vec<ChargeDistribution>, String> {
            let mut store = self.distributions.lock().unwrap();
            let mut result = Vec::new();
            for d in distributions {
                store.insert(d.id, d.clone());
                result.push(d.clone());
            }
            Ok(result)
        }

        async fn find_by_id(&self, id: Uuid) -> Result<Option<ChargeDistribution>, String> {
            let distributions = self.distributions.lock().unwrap();
            Ok(distributions.get(&id).cloned())
        }

        async fn find_by_expense(
            &self,
            expense_id: Uuid,
        ) -> Result<Vec<ChargeDistribution>, String> {
            let distributions = self.distributions.lock().unwrap();
            Ok(distributions
                .values()
                .filter(|d| d.expense_id == expense_id)
                .cloned()
                .collect())
        }

        async fn find_by_unit(&self, unit_id: Uuid) -> Result<Vec<ChargeDistribution>, String> {
            let distributions = self.distributions.lock().unwrap();
            Ok(distributions
                .values()
                .filter(|d| d.unit_id == unit_id)
                .cloned()
                .collect())
        }

        async fn find_by_owner(&self, owner_id: Uuid) -> Result<Vec<ChargeDistribution>, String> {
            let distributions = self.distributions.lock().unwrap();
            Ok(distributions
                .values()
                .filter(|d| d.owner_id == owner_id)
                .cloned()
                .collect())
        }

        async fn delete_by_expense(&self, expense_id: Uuid) -> Result<(), String> {
            let mut distributions = self.distributions.lock().unwrap();
            distributions.retain(|_, d| d.expense_id != expense_id);
            Ok(())
        }

        async fn get_total_due_by_owner(&self, owner_id: Uuid) -> Result<Decimal, String> {
            let distributions = self.distributions.lock().unwrap();
            let total = distributions
                .values()
                .filter(|d| d.owner_id == owner_id)
                .map(|d| d.amount_due)
                .sum();
            Ok(total)
        }
    }

    // ========== Mock ExpenseRepository ==========

    struct MockExpenseRepository {
        expenses: Mutex<HashMap<Uuid, Expense>>,
    }

    impl MockExpenseRepository {
        fn new() -> Self {
            Self {
                expenses: Mutex::new(HashMap::new()),
            }
        }

        fn with_expense(expense: Expense) -> Self {
            let mut map = HashMap::new();
            map.insert(expense.id, expense);
            Self {
                expenses: Mutex::new(map),
            }
        }
    }

    #[async_trait]
    impl ExpenseRepository for MockExpenseRepository {
        async fn enregistrer_lignes_de_facture(
            &self,
            _expense_id: Uuid,
            _lignes: &[crate::application::ports::expense_repository::LigneDeFacture],
        ) -> Result<(), String> {
            // Mock : rien à enregistrer. Le port n'offre pas d'implémentation
            // par défaut, précisément pour que ce choix soit écrit ici plutôt
            // que subi partout.
            Ok(())
        }

        async fn create(&self, expense: &Expense) -> Result<Expense, String> {
            let mut expenses = self.expenses.lock().unwrap();
            expenses.insert(expense.id, expense.clone());
            Ok(expense.clone())
        }

        async fn find_by_id(&self, id: Uuid) -> Result<Option<Expense>, String> {
            let expenses = self.expenses.lock().unwrap();
            Ok(expenses.get(&id).cloned())
        }

        async fn find_by_building(&self, building_id: Uuid) -> Result<Vec<Expense>, String> {
            let expenses = self.expenses.lock().unwrap();
            Ok(expenses
                .values()
                .filter(|e| e.building_id == building_id)
                .cloned()
                .collect())
        }

        async fn find_all_paginated(
            &self,
            _page_request: &PageRequest,
            _filters: &ExpenseFilters,
        ) -> Result<(Vec<Expense>, i64), String> {
            let expenses = self.expenses.lock().unwrap();
            let all: Vec<Expense> = expenses.values().cloned().collect();
            let count = all.len() as i64;
            Ok((all, count))
        }

        async fn update(&self, expense: &Expense) -> Result<Expense, String> {
            let mut expenses = self.expenses.lock().unwrap();
            expenses.insert(expense.id, expense.clone());
            Ok(expense.clone())
        }

        async fn delete(&self, id: Uuid) -> Result<bool, String> {
            let mut expenses = self.expenses.lock().unwrap();
            Ok(expenses.remove(&id).is_some())
        }
    }

    // ========== Mock UnitOwnerRepository ==========

    /// (unit_id, owner_id, percentage) tuples grouped by building_id
    type BuildingOwnerships = HashMap<Uuid, Vec<(Uuid, Uuid, Decimal)>>;

    struct MockUnitOwnerRepository {
        /// Stores active building ownerships: building_id -> Vec<(unit_id, owner_id, percentage)>
        building_ownerships: Mutex<BuildingOwnerships>,
    }

    impl MockUnitOwnerRepository {
        fn new() -> Self {
            Self {
                building_ownerships: Mutex::new(HashMap::new()),
            }
        }

        fn with_building_ownerships(
            building_id: Uuid,
            ownerships: Vec<(Uuid, Uuid, Decimal)>,
        ) -> Self {
            let mut map = HashMap::new();
            map.insert(building_id, ownerships);
            Self {
                building_ownerships: Mutex::new(map),
            }
        }
    }

    #[async_trait]
    impl UnitOwnerRepository for MockUnitOwnerRepository {
        async fn create(&self, _unit_owner: &UnitOwner) -> Result<UnitOwner, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_by_id(&self, _id: Uuid) -> Result<Option<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_current_owners_by_unit(
            &self,
            _unit_id: Uuid,
        ) -> Result<Vec<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_current_units_by_owner(
            &self,
            _owner_id: Uuid,
        ) -> Result<Vec<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_all_owners_by_unit(&self, _unit_id: Uuid) -> Result<Vec<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_all_units_by_owner(&self, _owner_id: Uuid) -> Result<Vec<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn update(&self, _unit_owner: &UnitOwner) -> Result<UnitOwner, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn delete(&self, _id: Uuid) -> Result<(), String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn has_active_owners(&self, _unit_id: Uuid) -> Result<bool, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn get_total_ownership_percentage(&self, _unit_id: Uuid) -> Result<Decimal, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_active_by_unit_and_owner(
            &self,
            _unit_id: Uuid,
            _owner_id: Uuid,
        ) -> Result<Option<UnitOwner>, String> {
            unimplemented!("not needed for charge distribution tests")
        }

        async fn find_active_in_acp_of_building(
            &self,
            building_id: Uuid,
        ) -> Result<Vec<(Uuid, Uuid, rust_decimal::Decimal)>, String> {
            self.find_active_by_building(building_id).await
        }

        async fn find_active_by_building(
            &self,
            building_id: Uuid,
        ) -> Result<Vec<(Uuid, Uuid, Decimal)>, String> {
            let ownerships = self.building_ownerships.lock().unwrap();
            Ok(ownerships.get(&building_id).cloned().unwrap_or_default())
        }

        /// Dans les tests, les fixtures posent directement des quotes-parts
        /// déjà résolues : la même source sert donc aux deux méthodes.
        async fn find_active_quota_shares_by_building(
            &self,
            building_id: Uuid,
        ) -> Result<Vec<(Uuid, Uuid, Decimal)>, String> {
            let ownerships = self.building_ownerships.lock().unwrap();
            Ok(ownerships.get(&building_id).cloned().unwrap_or_default())
        }

        async fn find_voting_holders_by_unit(
            &self,
            _unit_id: Uuid,
        ) -> Result<Vec<crate::domain::entities::LotHolder>, String> {
            Ok(vec![])
        }

        async fn is_voting_representative(&self, _unit_owner_id: Uuid) -> Result<bool, String> {
            Ok(false)
        }

        async fn set_voting_representative(&self, _unit_owner_id: Uuid) -> Result<(), String> {
            Ok(())
        }
    }

    // ========== Helpers ==========

    fn make_approved_expense(building_id: Uuid, amount_incl_vat: Decimal) -> Expense {
        let now = Utc::now();
        let vat_factor = dec!(1.21);
        let amount_excl_vat = amount_incl_vat / vat_factor;
        Expense {
            id: Uuid::new_v4(),
            acp_id: Uuid::new_v4(),
            organization_id: Uuid::new_v4(),
            building_id,
            category: ExpenseCategory::Maintenance,
            description: "Elevator maintenance".to_string(),
            amount: amount_incl_vat,
            amount_excl_vat: Some(amount_excl_vat),
            vat_rate: Some(dec!(21)),
            vat_amount: Some(amount_incl_vat - amount_excl_vat),
            amount_incl_vat: Some(amount_incl_vat),
            expense_date: now,
            invoice_date: Some(now),
            due_date: None,
            paid_date: None,
            approval_status: ApprovalStatus::Approved,
            submitted_at: Some(now),
            approved_by: Some(Uuid::new_v4()),
            approved_at: Some(now),
            rejection_reason: None,
            payment_status: PaymentStatus::Pending,
            supplier: Some("Schindler SA".to_string()),
            invoice_number: Some("INV-001".to_string()),
            account_code: Some("611002".to_string()),
            contractor_report_id: None,
            created_at: now,
            updated_at: now,
        }
    }

    fn make_draft_expense(building_id: Uuid) -> Expense {
        let now = Utc::now();
        Expense {
            id: Uuid::new_v4(),
            acp_id: Uuid::new_v4(),
            organization_id: Uuid::new_v4(),
            building_id,
            category: ExpenseCategory::Maintenance,
            description: "Draft expense".to_string(),
            amount: dec!(1000),
            amount_excl_vat: None,
            vat_rate: None,
            vat_amount: None,
            amount_incl_vat: None,
            expense_date: now,
            invoice_date: None,
            due_date: None,
            paid_date: None,
            approval_status: ApprovalStatus::Draft,
            submitted_at: None,
            approved_by: None,
            approved_at: None,
            rejection_reason: None,
            payment_status: PaymentStatus::Pending,
            supplier: None,
            invoice_number: None,
            account_code: None,
            contractor_report_id: None,
            created_at: now,
            updated_at: now,
        }
    }

    fn make_use_cases(
        dist_repo: MockChargeDistributionRepository,
        expense_repo: MockExpenseRepository,
        unit_owner_repo: MockUnitOwnerRepository,
    ) -> ChargeDistributionUseCases {
        ChargeDistributionUseCases::new(
            Arc::new(dist_repo),
            Arc::new(expense_repo),
            Arc::new(unit_owner_repo),
        )
    }

    // ========== Tests ==========

    #[tokio::test]
    async fn test_calculate_and_save_distribution_success() {
        let building_id = Uuid::new_v4();
        let unit1_id = Uuid::new_v4();
        let unit2_id = Uuid::new_v4();
        let owner1_id = Uuid::new_v4();
        let owner2_id = Uuid::new_v4();

        let expense = make_approved_expense(building_id, dec!(1000));
        let expense_id = expense.id;

        let ownerships = vec![
            (unit1_id, owner1_id, dec!(0.60)), // 60%
            (unit2_id, owner2_id, dec!(0.40)), // 40%
        ];

        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::with_expense(expense);
        let unit_owner_repo =
            MockUnitOwnerRepository::with_building_ownerships(building_id, ownerships);

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc.calculate_and_save_distribution(expense_id).await;
        assert!(result.is_ok());

        let distributions = result.unwrap();
        assert_eq!(distributions.len(), 2);

        // Verify amounts: 60% of 1000 = 600, 40% of 1000 = 400
        let total_amount: Decimal = distributions.iter().map(|d| d.amount_due).sum();
        assert_eq!(total_amount, dec!(1000));

        // Verify all distributions reference the correct expense
        assert!(distributions
            .iter()
            .all(|d| d.expense_id == expense_id.to_string()));
    }

    /// Non-régression — une répartition qui ne couvre pas la charge est refusée.
    ///
    /// `verify_distribution` existait, testée, sans aucun appelant. Le cas
    /// qu'elle rattrape n'est pas théorique : la base de tantièmes est stockée
    /// deux fois (`acps.total_tantiemes` pour le contrôle de conformité,
    /// `buildings.total_tantiemes` pour le calcul des quotes-parts), les deux
    /// sont saisissables séparément par un administrateur, et rien ne les tient
    /// ensemble. Une divergence répartit moins — ou plus — que la charge.
    ///
    /// Ici, des quotes-parts de 0,30 et 0,40 : 70 % d'une charge de 1 000 €,
    /// soit 700 € répartis pour 1 000 € dus. Sans la garde, ces 700 € étaient
    /// enregistrés et réclamés tels quels aux copropriétaires.
    #[tokio::test]
    async fn test_repartition_incomplete_est_refusee() {
        let building_id = Uuid::new_v4();
        let expense = make_approved_expense(building_id, dec!(1000));
        let expense_id = expense.id;

        let ownerships = vec![
            (Uuid::new_v4(), Uuid::new_v4(), dec!(0.30)),
            (Uuid::new_v4(), Uuid::new_v4(), dec!(0.40)),
        ];

        let dist_repo = MockChargeDistributionRepository::new();
        let uc = make_use_cases(
            dist_repo,
            MockExpenseRepository::with_expense(expense),
            MockUnitOwnerRepository::with_building_ownerships(building_id, ownerships),
        );

        let err = uc
            .calculate_and_save_distribution(expense_id)
            .await
            .expect_err("une répartition à 70 % doit être refusée");
        assert!(
            err.contains("does not cover the charge"),
            "le message doit nommer l'écart : {err}"
        );
        assert!(
            err.contains("700"),
            "le message doit chiffrer ce qui a été réparti : {err}"
        );
        // Le message doit DIAGNOSTIQUER, pas seulement constater.
        //
        // Il n'accusait qu'une seule cause — la divergence entre
        // `acps.total_tantiemes` et `buildings.total_tantiemes` — alors que la
        // plus fréquente est ailleurs : des lots sans détenteur actif. Un
        // immeuble de douze lots dont un seul est rattaché répartit un douzième
        // de la charge, et le message envoyait vérifier des tantièmes
        // parfaitement corrects. C'est exactement ce qui se passe dans
        // `smoke/ChargeDistribution.spec.ts`, et j'ai commencé par regarder les
        // tantièmes avant de comprendre.
        assert!(
            err.contains("0.70") && err.contains("2 lot"),
            "le message doit donner la somme des parts et le nombre de lots \
             détenus, qui sont ce qu'on peut vérifier : {err}"
        );
        assert!(
            err.contains("sans détenteur actif"),
            "le message doit nommer la cause la plus fréquente en premier : \
             {err}"
        );
    }

    /// @edge — la tolérance d'un centime reste admise.
    ///
    /// Une division non décimale (un tiers de 1 000 €) laisse une traîne
    /// d'arrondi. Refuser à l'exactitude absolue rendrait toute copropriété à
    /// base non décimale impossible à gérer.
    #[tokio::test]
    async fn test_arrondi_au_centime_reste_accepte() {
        let building_id = Uuid::new_v4();
        let expense = make_approved_expense(building_id, dec!(1000));
        let expense_id = expense.id;

        // 0,3333 × 3 = 0,9999 → 999,90 € répartis pour 1 000 € dus.
        // L'écart de 10 centimes DÉPASSE la tolérance : il doit être refusé.
        let trop_grossier = vec![
            (Uuid::new_v4(), Uuid::new_v4(), dec!(0.3333)),
            (Uuid::new_v4(), Uuid::new_v4(), dec!(0.3333)),
            (Uuid::new_v4(), Uuid::new_v4(), dec!(0.3333)),
        ];
        let uc = make_use_cases(
            MockChargeDistributionRepository::new(),
            MockExpenseRepository::with_expense(expense.clone()),
            MockUnitOwnerRepository::with_building_ownerships(building_id, trop_grossier),
        );
        assert!(
            uc.calculate_and_save_distribution(expense_id)
                .await
                .is_err(),
            "10 centimes d'écart dépassent la tolérance"
        );

        // La même répartition en pleine précision décimale tombe, elle, à
        // moins d'un centime : elle doit passer.
        let tiers = Decimal::ONE / Decimal::from(3);
        let exact = vec![
            (Uuid::new_v4(), Uuid::new_v4(), tiers),
            (Uuid::new_v4(), Uuid::new_v4(), tiers),
            (Uuid::new_v4(), Uuid::new_v4(), tiers),
        ];
        let uc2 = make_use_cases(
            MockChargeDistributionRepository::new(),
            MockExpenseRepository::with_expense(expense),
            MockUnitOwnerRepository::with_building_ownerships(building_id, exact),
        );
        assert!(
            uc2.calculate_and_save_distribution(expense_id)
                .await
                .is_ok(),
            "une traîne d'arrondi sous le centime doit rester admise"
        );
    }

    #[tokio::test]
    async fn test_calculate_and_save_distribution_non_approved_expense() {
        let building_id = Uuid::new_v4();
        let expense = make_draft_expense(building_id);
        let expense_id = expense.id;

        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::with_expense(expense);
        let unit_owner_repo = MockUnitOwnerRepository::new();

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc.calculate_and_save_distribution(expense_id).await;
        assert!(result.is_err());
        let err = result.unwrap_err();
        assert!(err.contains("non-approved invoice"));
    }

    #[tokio::test]
    async fn test_calculate_and_save_distribution_expense_not_found() {
        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::new(); // empty
        let unit_owner_repo = MockUnitOwnerRepository::new();

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc.calculate_and_save_distribution(Uuid::new_v4()).await;
        assert!(result.is_err());
        assert_eq!(result.unwrap_err(), "Expense/Invoice not found");
    }

    #[tokio::test]
    async fn test_calculate_and_save_distribution_no_active_owners() {
        let building_id = Uuid::new_v4();
        let expense = make_approved_expense(building_id, dec!(1000));
        let expense_id = expense.id;

        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::with_expense(expense);
        // Empty ownerships for the building
        let unit_owner_repo =
            MockUnitOwnerRepository::with_building_ownerships(building_id, vec![]);

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc.calculate_and_save_distribution(expense_id).await;
        assert!(result.is_err());
        assert_eq!(
            result.unwrap_err(),
            "No active unit-owner relationships found for this building"
        );
    }

    #[tokio::test]
    async fn test_get_distribution_by_expense() {
        let building_id = Uuid::new_v4();
        let unit1_id = Uuid::new_v4();
        let owner1_id = Uuid::new_v4();

        let expense = make_approved_expense(building_id, dec!(500));
        let expense_id = expense.id;

        let ownerships = vec![(unit1_id, owner1_id, Decimal::ONE)]; // 100%

        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::with_expense(expense);
        let unit_owner_repo =
            MockUnitOwnerRepository::with_building_ownerships(building_id, ownerships);

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        // First calculate and save
        uc.calculate_and_save_distribution(expense_id)
            .await
            .unwrap();

        // Then retrieve by expense
        let result = uc.get_distribution_by_expense(expense_id).await;
        assert!(result.is_ok());
        let distributions = result.unwrap();
        assert_eq!(distributions.len(), 1);
        assert_eq!(distributions[0].expense_id, expense_id.to_string());
        assert_eq!(distributions[0].quota_percentage, Decimal::ONE);
        assert_eq!(distributions[0].amount_due, dec!(500.00));
    }

    #[tokio::test]
    async fn test_get_distribution_by_expense_empty() {
        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::new();
        let unit_owner_repo = MockUnitOwnerRepository::new();

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc.get_distribution_by_expense(Uuid::new_v4()).await;
        assert!(result.is_ok());
        assert!(result.unwrap().is_empty());
    }

    #[tokio::test]
    async fn test_get_total_due_by_owner() {
        let building_id = Uuid::new_v4();
        let unit1_id = Uuid::new_v4();
        let unit2_id = Uuid::new_v4();
        let owner1_id = Uuid::new_v4();
        let owner2_id = Uuid::new_v4();

        // Create 2 approved expenses
        let expense1 = make_approved_expense(building_id, dec!(1000));
        let expense1_id = expense1.id;
        let expense2 = make_approved_expense(building_id, dec!(2000));
        let expense2_id = expense2.id;

        let ownerships = vec![
            (unit1_id, owner1_id, dec!(0.60)), // 60%
            (unit2_id, owner2_id, dec!(0.40)), // 40%
        ];

        let dist_repo = MockChargeDistributionRepository::new();
        let mut expense_map = HashMap::new();
        expense_map.insert(expense1.id, expense1);
        expense_map.insert(expense2.id, expense2);
        let expense_repo = MockExpenseRepository {
            expenses: Mutex::new(expense_map),
        };
        let unit_owner_repo =
            MockUnitOwnerRepository::with_building_ownerships(building_id, ownerships);

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        // Calculate distributions for both expenses
        uc.calculate_and_save_distribution(expense1_id)
            .await
            .unwrap();
        uc.calculate_and_save_distribution(expense2_id)
            .await
            .unwrap();

        // Owner 1 owes 60% of 1000 + 60% of 2000 = 600 + 1200 = 1800
        let total = uc.get_total_due_by_owner(owner1_id).await.unwrap();
        assert_eq!(total, dec!(1800.00));

        // Owner 2 owes 40% of 1000 + 40% of 2000 = 400 + 800 = 1200
        let total = uc.get_total_due_by_owner(owner2_id).await.unwrap();
        assert_eq!(total, dec!(1200.00));
    }

    #[tokio::test]
    async fn test_get_total_due_by_owner_no_distributions() {
        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::new();
        let unit_owner_repo = MockUnitOwnerRepository::new();

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let total = uc.get_total_due_by_owner(Uuid::new_v4()).await.unwrap();
        assert_eq!(total, Decimal::ZERO);
    }

    #[tokio::test]
    async fn test_calculate_distribution_uses_amount_incl_vat() {
        let building_id = Uuid::new_v4();
        let unit_id = Uuid::new_v4();
        let owner_id = Uuid::new_v4();

        // Expense with amount_incl_vat = 1210, amount = 1000 (backward compat)
        let now = Utc::now();
        let expense = Expense {
            id: Uuid::new_v4(),
            acp_id: Uuid::new_v4(),
            organization_id: Uuid::new_v4(),
            building_id,
            category: ExpenseCategory::Utilities,
            description: "Electricity".to_string(),
            amount: dec!(1000),
            amount_excl_vat: Some(dec!(1000)),
            vat_rate: Some(dec!(21)),
            vat_amount: Some(dec!(210)),
            amount_incl_vat: Some(dec!(1210)),
            expense_date: now,
            invoice_date: Some(now),
            due_date: None,
            paid_date: None,
            approval_status: ApprovalStatus::Approved,
            submitted_at: Some(now),
            approved_by: Some(Uuid::new_v4()),
            approved_at: Some(now),
            rejection_reason: None,
            payment_status: PaymentStatus::Pending,
            supplier: None,
            invoice_number: None,
            account_code: None,
            contractor_report_id: None,
            created_at: now,
            updated_at: now,
        };
        let expense_id = expense.id;

        let ownerships = vec![(unit_id, owner_id, Decimal::ONE)]; // 100%

        let dist_repo = MockChargeDistributionRepository::new();
        let expense_repo = MockExpenseRepository::with_expense(expense);
        let unit_owner_repo =
            MockUnitOwnerRepository::with_building_ownerships(building_id, ownerships);

        let uc = make_use_cases(dist_repo, expense_repo, unit_owner_repo);

        let result = uc
            .calculate_and_save_distribution(expense_id)
            .await
            .unwrap();

        // Should use amount_incl_vat (1210), not amount (1000)
        assert_eq!(result.len(), 1);
        assert_eq!(result[0].amount_due, dec!(1210));
    }
}
