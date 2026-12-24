// Shared test setup for all E2E tests
// Extracted from e2e.rs to avoid duplication
//
// Supports two modes:
// 1. Testcontainers (default): spins up an ephemeral PostgreSQL container per test
// 2. Existing DB (DATABASE_URL env): connects to a running PostgreSQL (e.g. docker compose)
//    Set DATABASE_URL to use this mode. Migrations are re-applied (idempotent).

use async_trait::async_trait;
use koprogo_api::application::ports::{MqttEnergyPort, MqttError};
use koprogo_api::application::use_cases::*;
use koprogo_api::infrastructure::audit_logger::AuditLogger;
use koprogo_api::infrastructure::database::{
    create_pool, PostgresAccountRepository, PostgresAchievementRepository, PostgresAcpRepository,
    PostgresAgSessionRepository, PostgresAgeRequestRepository, PostgresAuditLogRepository,
    PostgresBoardDecisionRepository, PostgresBoardMemberRepository, PostgresBudgetRepository,
    PostgresBuildingRepository, PostgresCallForFundsRepository,
    PostgresChallengeProgressRepository, PostgresChallengeRepository,
    PostgresChargeDistributionRepository, PostgresContractorReportRepository,
    PostgresConvocationRecipientRepository, PostgresConvocationRepository,
    PostgresDocumentRepository, PostgresEnergyBillUploadRepository,
    PostgresEnergyCampaignRepository, PostgresEtatDateRepository, PostgresExpenseRepository,
    PostgresGdprRepository, PostgresIoTRepository, PostgresJournalEntryRepository,
    PostgresLocalExchangeRepository, PostgresNoticeRepository,
    PostgresNotificationPreferenceRepository, PostgresNotificationRepository,
    PostgresOrganizationRepository, PostgresOwnerContributionRepository,
    PostgresOwnerCreditBalanceRepository, PostgresOwnerRepository, PostgresPaymentMethodRepository,
    PostgresPaymentReminderRepository, PostgresPaymentRepository, PostgresPollRepository,
    PostgresPollVoteRepository, PostgresQuoteRepository, PostgresRefreshTokenRepository,
    PostgresResolutionRepository, PostgresResourceBookingRepository,
    PostgresServiceProviderRepository, PostgresSharedObjectRepository, PostgresSkillRepository,
    PostgresStatsRepository, PostgresTechnicalInspectionRepository, PostgresTicketRepository,
    PostgresTwoFactorRepository, PostgresUnitOwnerRepository, PostgresUnitRepository,
    PostgresUserAchievementRepository, PostgresUserRepository, PostgresUserRoleRepository,
    PostgresVoteRepository, PostgresWorkReportRepository,
};
use koprogo_api::infrastructure::email::EmailService;
use koprogo_api::infrastructure::grid::BoincGridAdapter;
use koprogo_api::infrastructure::storage::{FileStorage, StorageProvider};
use koprogo_api::infrastructure::web::AppState;
use koprogo_api::infrastructure::LinkyApiClientImpl;
use std::sync::Arc;
struct NoopMqttAdapter;
#[async_trait]
impl MqttEnergyPort for NoopMqttAdapter {
    async fn start_listening(&self) -> Result<(), MqttError> {
        Ok(())
    }
    async fn stop_listening(&self) -> Result<(), MqttError> {
        Ok(())
    }
    async fn publish_alert(
        &self,
        _copropriete_id: Uuid,
        _alert_type: &str,
        _payload: &str,
    ) -> Result<(), MqttError> {
        Ok(())
    }
    async fn is_running(&self) -> bool {
        false
    }
}
use testcontainers_modules::postgres::Postgres;
use testcontainers_modules::testcontainers::{runners::AsyncRunner, ContainerAsync};
use uuid::Uuid;

/// Setup a complete test environment with all repositories, use cases, and AppState.
/// Returns (app_state, container_handle, org_id).
///
/// If `DATABASE_URL` env var is set, uses that database directly (no testcontainer).
/// Otherwise, spins up a testcontainer PostgreSQL instance.
/// The container handle must be kept alive for the duration of the test.
pub async fn setup_test_db() -> (
    actix_web::web::Data<AppState>,
    Option<ContainerAsync<Postgres>>,
    Uuid,
) {
    let (pool, container) = if let Ok(database_url) = std::env::var("DATABASE_URL") {
        // Mode 2: Use existing PostgreSQL server — create an isolated test database
        let admin_pool = create_pool(&database_url)
            .await
            .expect("Failed to connect to existing DATABASE_URL");

        // Create a unique test database for isolation
        let test_db_name = format!("e2e_test_{}", Uuid::new_v4().to_string().replace('-', ""));
        sqlx::query(&format!("CREATE DATABASE \"{}\"", test_db_name))
            .execute(&admin_pool)
            .await
            .expect("Failed to create test database");

        // Build connection URL for the new test database
        let test_db_url = {
            let base = database_url.rsplitn(2, '/').collect::<Vec<_>>();
            if base.len() == 2 {
                format!("{}/{}", base[1], test_db_name)
            } else {
                format!("{}/{}", database_url, test_db_name)
            }
        };

        let pool = create_pool(&test_db_url)
            .await
            .expect("Failed to connect to test database");

        sqlx::migrate!("./migrations")
            .run(&pool)
            .await
            .expect("Failed to run migrations on test database");

        (pool, None)
    } else {
        // Mode 1: Testcontainers (original behavior)
        let postgres_container = Postgres::default()
            .start()
            .await
            .expect("Failed to start postgres container");

        let host_port = postgres_container
            .get_host_port_ipv4(5432)
            .await
            .expect("Failed to get host port");

        let connection_string = format!(
            "postgres://postgres:postgres@127.0.0.1:{}/postgres",
            host_port
        );

        let pool = create_pool(&connection_string)
            .await
            .expect("Failed to create pool");

        sqlx::migrate!("./migrations")
            .run(&pool)
            .await
            .expect("Failed to run migrations");

        (pool, Some(postgres_container))
    };

    let building_repo = Arc::new(PostgresBuildingRepository::new(pool.clone()));
    let unit_repo = Arc::new(PostgresUnitRepository::new(pool.clone()));
    let owner_repo = Arc::new(PostgresOwnerRepository::new(pool.clone()));
    let unit_owner_repo = Arc::new(PostgresUnitOwnerRepository::new(pool.clone()));
    let expense_repo = Arc::new(PostgresExpenseRepository::new(pool.clone()));
    let user_repo = Arc::new(PostgresUserRepository::new(pool.clone()));
    let user_role_repo = Arc::new(PostgresUserRoleRepository::new(pool.clone()));
    let refresh_token_repo = Arc::new(PostgresRefreshTokenRepository::new(pool.clone()));
    let meeting_repo = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresMeetingRepository::new(
            pool.clone(),
        ),
    );
    let document_repo = Arc::new(PostgresDocumentRepository::new(pool.clone()));
    let gdpr_repo = Arc::new(PostgresGdprRepository::new(Arc::new(pool.clone())));
    let audit_log_repo = Arc::new(PostgresAuditLogRepository::new(pool.clone()));
    let charge_distribution_repo =
        Arc::new(PostgresChargeDistributionRepository::new(pool.clone()));
    let payment_reminder_repo = Arc::new(PostgresPaymentReminderRepository::new(pool.clone()));

    let audit_logger = AuditLogger::new(Some(audit_log_repo.clone()));
    let jwt_secret = "test-secret-key".to_string();

    let account_repo = Arc::new(PostgresAccountRepository::new(pool.clone()));
    let journal_entry_repo = Arc::new(PostgresJournalEntryRepository::new(pool.clone()));
    let account_use_cases = AccountUseCases::new(account_repo.clone());
    let audit_log_use_cases = AuditLogUseCases::new(audit_log_repo.clone());
    let financial_report_use_cases = FinancialReportUseCases::new(
        account_repo,
        expense_repo.clone(),
        journal_entry_repo.clone(),
    );

    let auth_use_cases = AuthUseCases::new(
        user_repo.clone(),
        refresh_token_repo,
        user_role_repo.clone(),
        jwt_secret,
    );
    let user_use_cases = UserUseCases::new(user_repo.clone(), user_role_repo);
    let building_use_cases = BuildingUseCases::new(building_repo.clone());
    let unit_use_cases = UnitUseCases::new(unit_repo.clone());
    let owner_use_cases = OwnerUseCases::new(owner_repo.clone());
    let unit_owner_use_cases = UnitOwnerUseCases::new(
        unit_owner_repo.clone(),
        unit_repo.clone(),
        owner_repo.clone(),
    );
    let expense_use_cases =
        ExpenseUseCases::new(expense_repo.clone()).with_acp_resolution(building_repo.clone());
    let charge_distribution_use_cases = ChargeDistributionUseCases::new(
        charge_distribution_repo,
        expense_repo.clone(),
        unit_owner_repo.clone(),
    );
    let meeting_use_cases =
        MeetingUseCases::new(meeting_repo.clone()).with_acp_resolution(building_repo.clone());
    let storage_root = std::env::temp_dir().join(format!("koprogo_e2e_{}", Uuid::new_v4()));
    let storage: Arc<dyn StorageProvider> =
        Arc::new(FileStorage::new(&storage_root).expect("storage"));
    let document_use_cases = DocumentUseCases::new(document_repo, storage);
    let pcn_use_cases = PcnUseCases::new(expense_repo.clone());
    let payment_reminder_use_cases = PaymentReminderUseCases::new(
        payment_reminder_repo.clone(),
        expense_repo.clone(),
        owner_repo.clone(),
    );
    let gdpr_use_cases = GdprUseCases::new(gdpr_repo, user_repo.clone());
    let gdpr_art30_repo = Arc::new(
        koprogo_api::infrastructure::database::PostgresGdprArt30Repository::new(pool.clone()),
    );
    let gdpr_art30_use_cases = GdprArt30UseCases::new(gdpr_art30_repo);

    // Create a unique organization for FK references (unique slug per test)
    let org_id = Uuid::new_v4();
    let org_slug = format!("org-test-{}", &org_id.to_string()[..8]);
    let org_email = format!("org-{}@test.com", &org_id.to_string()[..8]);
    sqlx::query(
        r#"INSERT INTO organizations (id, name, slug, contact_email, subscription_plan, max_buildings, max_users, is_active, created_at, updated_at)
           VALUES ($1, 'Org Test', $2, $3, 'starter', 10, 10, true, NOW(), NOW())"#
    )
    .bind(org_id)
    .bind(&org_slug)
    .bind(&org_email)
    .execute(&pool)
    .await
    .expect("insert org");

    let board_member_repo = Arc::new(PostgresBoardMemberRepository::new(pool.clone()));
    let board_decision_repo = Arc::new(PostgresBoardDecisionRepository::new(pool.clone()));
    // Hotfix #603 — BoardMemberUseCases needs acp_repository. We hoist its
    // creation up here to share the same Arc with AcpUseCases below.
    let acp_repo_for_board: std::sync::Arc<dyn koprogo_api::application::ports::AcpRepository> =
        Arc::new(PostgresAcpRepository::new(pool.clone()));
    let board_member_use_cases = BoardMemberUseCases::new(
        board_member_repo.clone(),
        building_repo.clone(),
        acp_repo_for_board,
    );
    let board_decision_use_cases = BoardDecisionUseCases::new(
        board_decision_repo.clone(),
        building_repo.clone(),
        meeting_repo.clone(),
    );
    let board_dashboard_use_cases = BoardDashboardUseCases::new(
        board_member_repo.clone(),
        board_decision_repo.clone(),
        building_repo.clone(),
    );

    let budget_repo = Arc::new(PostgresBudgetRepository::new(pool.clone()));
    let convocation_repo = Arc::new(PostgresConvocationRepository::new(pool.clone()));
    let convocation_recipient_repo =
        Arc::new(PostgresConvocationRecipientRepository::new(pool.clone()));
    let resolution_repo = Arc::new(PostgresResolutionRepository::new(pool.clone()));
    let vote_repo = Arc::new(PostgresVoteRepository::new(pool.clone()));
    let ticket_repo = Arc::new(PostgresTicketRepository::new(pool.clone()));
    // Story 3.7 — concrete clone used downstream by SyndicResponseUseCases
    // (generic over concrete repo types).
    let ticket_repo_for_syndic_response = ticket_repo.clone();
    let two_factor_repo = Arc::new(PostgresTwoFactorRepository::new(pool.clone()));
    let notification_repo = Arc::new(PostgresNotificationRepository::new(pool.clone()));
    let notification_preference_repo =
        Arc::new(PostgresNotificationPreferenceRepository::new(pool.clone()));
    let payment_repo = Arc::new(PostgresPaymentRepository::new(pool.clone()));
    let payment_method_repo = Arc::new(PostgresPaymentMethodRepository::new(pool.clone()));
    let poll_repo = Arc::new(PostgresPollRepository::new(pool.clone()));
    let poll_vote_repo = Arc::new(PostgresPollVoteRepository::new(pool.clone()));
    let quote_repo = Arc::new(PostgresQuoteRepository::new(pool.clone()));
    let local_exchange_repo = Arc::new(PostgresLocalExchangeRepository::new(pool.clone()));
    let owner_credit_balance_repo =
        Arc::new(PostgresOwnerCreditBalanceRepository::new(pool.clone()));
    let notice_repo = Arc::new(PostgresNoticeRepository::new(pool.clone()));
    let resource_booking_repo = Arc::new(PostgresResourceBookingRepository::new(pool.clone()));
    let shared_object_repo = Arc::new(PostgresSharedObjectRepository::new(pool.clone()));
    let skill_repo = Arc::new(PostgresSkillRepository::new(pool.clone()));
    let technical_inspection_repo =
        Arc::new(PostgresTechnicalInspectionRepository::new(pool.clone()));
    let work_report_repo = Arc::new(PostgresWorkReportRepository::new(pool.clone()));
    let energy_campaign_repo = Arc::new(PostgresEnergyCampaignRepository::new(pool.clone()));
    let energy_bill_upload_repo = Arc::new(PostgresEnergyBillUploadRepository::new(pool.clone()));
    let etat_date_repo = Arc::new(PostgresEtatDateRepository::new(pool.clone()));
    let iot_repo = Arc::new(PostgresIoTRepository::new(pool.clone()));
    let owner_contribution_repo = Arc::new(PostgresOwnerContributionRepository::new(pool.clone()));
    let call_for_funds_repo = Arc::new(PostgresCallForFundsRepository::new(pool.clone()));
    let achievement_repo = Arc::new(PostgresAchievementRepository::new(pool.clone()));
    let user_achievement_repo = Arc::new(PostgresUserAchievementRepository::new(pool.clone()));
    let challenge_repo = Arc::new(PostgresChallengeRepository::new(pool.clone()));
    let challenge_progress_repo = Arc::new(PostgresChallengeProgressRepository::new(pool.clone()));

    let budget_use_cases = BudgetUseCases::new(
        budget_repo.clone(),
        building_repo.clone(),
        expense_repo.clone(),
    );
    let convocation_use_cases = ConvocationUseCases::new(
        convocation_repo,
        convocation_recipient_repo,
        owner_repo.clone(),
        building_repo.clone(),
        meeting_repo.clone(),
        unit_owner_repo.clone(),
        user_repo.clone(),
    );
    let resolution_use_cases = ResolutionUseCases::new(
        resolution_repo,
        vote_repo,
        meeting_repo.clone(),
        unit_owner_repo.clone(),
        // #850 — la quotité du lot se lit sur l'acte de base.
        unit_repo.clone(),
    );
    let ticket_use_cases = TicketUseCases::new(ticket_repo);
    let encryption_key: [u8; 32] = *b"test-encryption-key-32bytes!!!!!";
    let two_factor_use_cases =
        TwoFactorUseCases::new(two_factor_repo, user_repo.clone(), encryption_key);
    let notification_use_cases =
        NotificationUseCases::new(notification_repo, notification_preference_repo);
    let payment_use_cases = PaymentUseCases::new(
        payment_repo.clone(),
        payment_method_repo.clone(),
        owner_contribution_repo.clone(),
    );
    let payment_method_use_cases = PaymentMethodUseCases::new(payment_method_repo);
    let quote_use_cases = QuoteUseCases::new(quote_repo);
    let local_exchange_use_cases = LocalExchangeUseCases::new(
        local_exchange_repo,
        owner_credit_balance_repo.clone(),
        owner_repo.clone(),
    );
    let notice_use_cases = NoticeUseCases::new(notice_repo, user_repo.clone());
    let organization_repo = Arc::new(PostgresOrganizationRepository::new(pool.clone()));
    let organization_use_cases = OrganizationUseCases::new(organization_repo.clone());

    // ACP (Story 1.1 — ADR-0010)
    let acp_repo = Arc::new(PostgresAcpRepository::new(pool.clone()));
    let acp_use_cases = AcpUseCases::new(acp_repo.clone(), organization_repo.clone());

    // Portfolio (Story 2.1 — ADR-0011)
    let portfolio_repo = Arc::new(
        koprogo_api::infrastructure::database::PostgresPortfolioRepository::new(pool.clone()),
    );
    let portfolio_use_cases = koprogo_api::application::use_cases::PortfolioUseCases::new(
        portfolio_repo,
        building_repo.clone(),
        user_repo.clone(),
    );
    let resource_booking_use_cases =
        ResourceBookingUseCases::new(resource_booking_repo, owner_repo.clone());
    let shared_object_use_cases = SharedObjectUseCases::new(
        shared_object_repo,
        owner_repo.clone(),
        owner_credit_balance_repo.clone(),
    );
    let skill_use_cases = SkillUseCases::new(skill_repo, owner_repo.clone());
    let stats_repo = Arc::new(PostgresStatsRepository::new(pool.clone()));
    let stats_use_cases = StatsUseCases::new(stats_repo);
    let technical_inspection_use_cases =
        TechnicalInspectionUseCases::new(technical_inspection_repo);
    let work_report_use_cases = WorkReportUseCases::new(work_report_repo);
    let energy_campaign_use_cases = EnergyCampaignUseCases::new(
        energy_campaign_repo.clone(),
        energy_bill_upload_repo.clone(),
        building_repo.clone(),
    );
    let energy_bill_upload_use_cases =
        EnergyBillUploadUseCases::new(energy_bill_upload_repo, energy_campaign_repo);
    let etat_date_use_cases = EtatDateUseCases::new(
        etat_date_repo,
        unit_repo.clone(),
        building_repo.clone(),
        unit_owner_repo.clone(),
    );
    let iot_use_cases = IoTUseCases::new(iot_repo.clone());

    let linky_client = Arc::new(LinkyApiClientImpl::new(
        "https://test.linky-api.fr".to_string(),
        "test-client-id".to_string(),
        "test-client-secret".to_string(),
    ));
    let linky_use_cases = LinkyUseCases::new(
        iot_repo,
        linky_client,
        "http://localhost/callback".to_string(),
    );
    let dashboard_use_cases = DashboardUseCases::new(
        expense_repo.clone(),
        owner_contribution_repo.clone(),
        payment_reminder_repo.clone(),
    );
    let owner_contribution_use_cases =
        OwnerContributionUseCases::new(owner_contribution_repo.clone())
            .with_acp_resolution(unit_repo.clone());
    let call_for_funds_use_cases = CallForFundsUseCases::with_full_wiring(
        call_for_funds_repo,
        owner_contribution_repo,
        unit_owner_repo.clone(),
        building_repo.clone(),
        acp_repo.clone(),
    );
    let journal_entry_use_cases = JournalEntryUseCases::new(journal_entry_repo.clone())
        .with_acp_resolution(building_repo.clone());
    let poll_use_cases = PollUseCases::new(
        poll_repo,
        poll_vote_repo,
        owner_repo.clone(),
        unit_owner_repo.clone(),
    );
    let achievement_use_cases = AchievementUseCases::new(
        achievement_repo.clone(),
        user_achievement_repo.clone(),
        user_repo.clone(),
    );
    let challenge_use_cases =
        ChallengeUseCases::new(challenge_repo.clone(), challenge_progress_repo.clone());
    let gamification_stats_use_cases = GamificationStatsUseCases::new(
        achievement_repo,
        user_achievement_repo,
        challenge_repo,
        challenge_progress_repo,
        user_repo.clone(),
    );
    let ag_session_repo = Arc::new(PostgresAgSessionRepository::new(pool.clone()));
    let ag_session_use_cases = AgSessionUseCases::new(ag_session_repo, meeting_repo.clone());
    let age_request_repo = Arc::new(PostgresAgeRequestRepository::new(pool.clone()));
    let age_request_use_cases = AgeRequestUseCases::new(age_request_repo);
    let contractor_report_repo = Arc::new(PostgresContractorReportRepository::new(pool.clone()));
    let magic_link_repo_for_reports: Arc<dyn koprogo_api::application::ports::MagicLinkRepository> =
        Arc::new(
            koprogo_api::infrastructure::database::repositories::PostgresMagicLinkRepository::new(
                pool.clone(),
            ),
        );
    let contractor_report_use_cases = ContractorReportUseCases::new(contractor_report_repo)
        // #835 — absorbe le second système de liens magiques (scope ContractorReport).
        .with_magic_link_support(Arc::new(
            koprogo_api::application::use_cases::MagicLinkUseCases::new(
                magic_link_repo_for_reports,
            ),
        ));
    let service_provider_repo = Arc::new(PostgresServiceProviderRepository::new(pool.clone()));
    let service_provider_use_cases = ServiceProviderUseCases::new(service_provider_repo);
    let individual_member_repo = Arc::new(
        koprogo_api::infrastructure::database::PostgresIndividualMemberRepository::new(
            pool.clone(),
        ),
    );
    let individual_member_use_cases = IndividualMemberUseCases::new(individual_member_repo);

    let security_incident_repo = Arc::new(
        koprogo_api::infrastructure::database::PostgresSecurityIncidentRepository::new(
            pool.clone(),
        ),
    );
    let security_incident_use_cases = SecurityIncidentUseCases::new(security_incident_repo);

    let mqtt_energy_adapter: Arc<dyn MqttEnergyPort> = Arc::new(NoopMqttAdapter);
    let boinc_iot_repo = Arc::new(PostgresIoTRepository::new(pool.clone()));
    let boinc_grid_adapter = Arc::new(BoincGridAdapter::new(pool.clone()));
    let boinc_use_cases = BoincUseCases::new(boinc_grid_adapter, boinc_iot_repo);

    let magic_link_repo: Arc<dyn koprogo_api::application::ports::MagicLinkRepository> = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresMagicLinkRepository::new(
            pool.clone(),
        ),
    );
    let magic_link_use_cases =
        koprogo_api::application::use_cases::MagicLinkUseCases::new(magic_link_repo);

    let lien_notaire_repo: Arc<dyn koprogo_api::application::ports::LienNotaireRepository> =
        Arc::new(
            koprogo_api::infrastructure::database::repositories::PostgresLienNotaireRepository::new(
                pool.clone(),
            ),
        );
    let lien_notaire_use_cases =
        koprogo_api::application::use_cases::LienNotaireUseCases::new(lien_notaire_repo);

    let mandate_repo: Arc<dyn koprogo_api::application::ports::MandateRepository> = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresMandateRepository::new(
            pool.clone(),
        ),
    );
    let mandate_use_cases = koprogo_api::application::use_cases::MandateUseCases::new(mandate_repo);

    let role_delegation_repo: Arc<
        dyn koprogo_api::application::ports::RoleDelegationRepository,
    > = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresRoleDelegationRepository::new(
            pool.clone(),
        ),
    );
    let role_delegation_use_cases =
        koprogo_api::application::use_cases::RoleDelegationUseCases::new(role_delegation_repo);

    // Story 3.7 — SyndicResponse use-cases (generic over concrete types).
    let syndic_response_repo = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresSyndicResponseRepository::new(
            pool.clone(),
        ),
    );
    let syndic_response_use_cases =
        koprogo_api::application::use_cases::SyndicResponseUseCases::new(
            syndic_response_repo,
            ticket_repo_for_syndic_response,
        );

    // Story 3.8 — TechnicalSpec use-cases (FR33).
    let technical_spec_repo: Arc<
        dyn koprogo_api::application::ports::TechnicalSpecRepository,
    > = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresTechnicalSpecRepository::new(
            pool.clone(),
        ),
    );
    let technical_spec_use_cases = koprogo_api::application::use_cases::TechnicalSpecUseCases::new(
        technical_spec_repo.clone(),
    );

    // Story 3.9 — ContractorEvaluation use-cases (FR34 FR35 INV-21 INV-24).
    let contractor_evaluation_repo: Arc<
        dyn koprogo_api::application::ports::ContractorEvaluationRepository,
    > = Arc::new(
        koprogo_api::infrastructure::database::repositories::PostgresContractorEvaluationRepository::new(
            pool.clone(),
        ),
    );
    let contractor_evaluation_use_cases =
        koprogo_api::application::use_cases::ContractorEvaluationUseCases::new(
            contractor_evaluation_repo,
            technical_spec_repo,
        );

    let app_state = actix_web::web::Data::new(AppState::new(
        account_use_cases,
        acp_use_cases,
        audit_log_use_cases,
        auth_use_cases,
        building_use_cases,
        budget_use_cases,
        unit_use_cases,
        owner_use_cases,
        unit_owner_use_cases,
        expense_use_cases,
        charge_distribution_use_cases,
        meeting_use_cases,
        convocation_use_cases,
        resolution_use_cases,
        ticket_use_cases,
        two_factor_use_cases,
        notification_use_cases,
        Arc::new(payment_use_cases),
        payment_method_use_cases,
        poll_use_cases,
        portfolio_use_cases,
        quote_use_cases,
        local_exchange_use_cases,
        notice_use_cases,
        organization_use_cases,
        resource_booking_use_cases,
        shared_object_use_cases,
        skill_use_cases,
        stats_use_cases,
        technical_inspection_use_cases,
        work_report_use_cases,
        document_use_cases,
        energy_campaign_use_cases,
        energy_bill_upload_use_cases,
        etat_date_use_cases,
        pcn_use_cases,
        payment_reminder_use_cases,
        gdpr_art30_use_cases,
        gdpr_use_cases,
        iot_use_cases,
        linky_use_cases,
        board_member_use_cases,
        board_decision_use_cases,
        // #582 — le conseil de copropriété a gagné son cas d'usage dans
        // `AppState`, et ce harnais ne l'avait pas suivi. Défaut de jonction :
        // la branche qui ajoute le champ ne touche pas au harnais, celle qui
        // devrait le suivre n'existe pas.
        koprogo_api::application::use_cases::CdcUseCases::new(
            std::sync::Arc::new(
                koprogo_api::infrastructure::database::repositories::PostgresBoardAlertRepository::new(
                    pool.clone(),
                ),
            ),
            board_member_repo.clone(),
            meeting_repo.clone(),
        ),
        board_dashboard_use_cases,
        dashboard_use_cases,
        financial_report_use_cases,
        owner_contribution_use_cases,
        call_for_funds_use_cases,
        journal_entry_use_cases,
        achievement_use_cases,
        challenge_use_cases,
        gamification_stats_use_cases,
        ag_session_use_cases,
        age_request_use_cases,
        contractor_report_use_cases,
        security_incident_use_cases,
        service_provider_use_cases,
        individual_member_use_cases,
        koprogo_api::application::use_cases::consent_use_cases::ConsentUseCases::new(
            std::sync::Arc::new(koprogo_api::infrastructure::database::repositories::PostgresConsentRepository::new(pool.clone())),
            std::sync::Arc::new(koprogo_api::infrastructure::database::repositories::PostgresAuditLogRepository::new(pool.clone())),
        ),
        audit_logger,
        EmailService::en_memoire(),
        pool.clone(),
        mqtt_energy_adapter,
        boinc_use_cases,
        user_use_cases,
        magic_link_use_cases,
        lien_notaire_use_cases,
        mandate_use_cases,
        role_delegation_use_cases,
        syndic_response_use_cases,
        technical_spec_use_cases,
        contractor_evaluation_use_cases,
    ));

    (app_state, container, org_id)
}

/// Hotfix #602 follow-up — ensure an ACP exists for `org_id` so tests can
/// create a building bound to that organization without violating the
/// `buildings_acp_id_fkey` constraint introduced by migration
/// `20260601020000_add_buildings_acp_id.sql`.
///
/// Returns the `acp.id` ready to be passed as `Building::new(acp_id, ...)`.
/// Idempotent: re-uses the first existing ACP for the org if any.
#[allow(dead_code)]
pub async fn ensure_default_acp_for_org(pool: &sqlx::PgPool, org_id: Uuid) -> Uuid {
    let existing: Option<(Uuid,)> = sqlx::query_as(
        "SELECT id FROM acps WHERE organization_id = $1 ORDER BY created_at ASC LIMIT 1",
    )
    .bind(org_id)
    .fetch_optional(pool)
    .await
    .expect("lookup acp for org");

    if let Some((id,)) = existing {
        return id;
    }

    let acp_id = Uuid::new_v4();
    let now = chrono::Utc::now();
    let short = org_id.simple().to_string();
    let short_prefix = &short[..8];
    let acp_name = format!("BDD ACP ({})", short_prefix);
    let acp_slug = format!("bdd-acp-{}", short_prefix);

    sqlx::query(
        r#"INSERT INTO acps (id, organization_id, name, slug, legal_status,
            address_street, address_postal_code, address_city, created_at, updated_at)
           VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10)"#,
    )
    .bind(acp_id)
    .bind(org_id)
    .bind(&acp_name)
    .bind(&acp_slug)
    .bind("copropriete_belge")
    .bind("Adresse a completer")
    .bind("0000")
    .bind("A completer")
    .bind(now)
    .bind(now)
    .execute(pool)
    .await
    .expect("create default acp for org");

    acp_id
}

/// Hotfix #602 — create an ACP bound to `org_id` via the use-case layer and
/// return its id as `String`, ready to be assigned to `CreateBuildingDto.acp_id`.
///
/// Each call materialises a fresh ACP (UUID-suffixed name/slug) so tests that
/// share an `org_id` across multiple buildings never collide on the unique
/// `(organization_id, slug)` constraint. Use this in any `create_*_test_building`
/// helper or inline `CreateBuildingDto { ... }` literal that previously passed
/// `org_id.to_string()` as `acp_id` (FK violation on `buildings_acp_id_fkey`).
#[allow(dead_code)]
pub async fn create_test_acp(app_state: &actix_web::web::Data<AppState>, org_id: Uuid) -> String {
    let dto = koprogo_api::application::dto::CreateAcpDto {
        organization_id: Some(org_id.to_string()),
        name: format!("E2E Test ACP {}", Uuid::new_v4().simple()),
        address_street: "Rue E2E 1".to_string(),
        address_postal_code: "1000".to_string(),
        address_city: "Bruxelles".to_string(),
        bce_number: None,
        total_tantiemes: None,
    };
    let acp = app_state
        .acp_use_cases
        .create_acp(
            &koprogo_api::application::use_cases::acp_use_cases::AcpCaller::SuperAdmin,
            dto,
        )
        .await
        .expect("create_test_acp: create_acp use case failed");
    acp.id
}

/// Crée une seconde organisation, réelle, pour éprouver le cloisonnement.
///
/// `acps.organization_id` porte une clé étrangère : rattacher une ACP à un
/// UUID inventé échoue à l'insertion, et le test panique dans sa préparation
/// au lieu de vérifier ce qu'il prétend vérifier. Un test de sécurité qui
/// échoue pour une mauvaise raison ne prouve rien — et s'il avait « réussi »
/// pour une mauvaise raison, il aurait été pire.
#[allow(dead_code)]
pub async fn create_test_organization(app_state: &actix_web::web::Data<AppState>) -> Uuid {
    let org_id = Uuid::new_v4();
    let court = &org_id.to_string()[..8];
    sqlx::query(
        r#"INSERT INTO organizations (id, name, slug, contact_email, subscription_plan,
                                      max_buildings, max_users, is_active, created_at, updated_at)
           VALUES ($1, 'Org Test Bis', $2, $3, 'starter', 10, 10, true, NOW(), NOW())"#,
    )
    .bind(org_id)
    .bind(format!("org-bis-{court}"))
    .bind(format!("org-bis-{court}@test.com"))
    .execute(&app_state.pool)
    .await
    .expect("create_test_organization: insertion de l'organisation");
    org_id
}

/// Crée une ACP puis un immeuble qui lui est rattaché, et rend l'identifiant
/// de l'immeuble.
///
/// Depuis l'ADR-0045, une pièce de gestion doit dire à quelle ACP elle
/// appartient. Les écritures manuelles la déduisent de leur immeuble : un test
/// qui n'en crée aucun ne peut plus rien écrire. L'immeuble est déclaré
/// cohérent — un lot, mille tantièmes — pour passer le garde-fou
/// « valider avant de calculer ».
#[allow(dead_code)]
pub async fn create_test_building(
    app_state: &actix_web::web::Data<AppState>,
    org_id: Uuid,
) -> Uuid {
    let acp_id = create_test_acp(app_state, org_id).await;
    let dto = koprogo_api::application::dto::CreateBuildingDto {
        acp_id,
        name: format!("E2E Test Building {}", Uuid::new_v4().simple()),
        address: "Rue E2E 1".to_string(),
        city: "Bruxelles".to_string(),
        postal_code: "1000".to_string(),
        country: "Belgium".to_string(),
        total_units: 1,
        total_tantiemes: Some(1000),
        construction_year: Some(2005),
    };
    let building = app_state
        .building_use_cases
        .create_building(dto)
        .await
        .expect("create_test_building: create_building use case failed");
    Uuid::parse_str(&building.id).expect("create_test_building: identifiant illisible")
}

/// Crée un lot rattaché à `building_id`. Nécessaire pour toute pièce qui
/// porte une FK vers `units(id)` (état daté, etc.) — un `Uuid::new_v4()`
/// inventé y échoue à l'insertion en base (violation de contrainte).
#[allow(dead_code)]
pub async fn create_test_unit(
    app_state: &actix_web::web::Data<AppState>,
    building_id: Uuid,
) -> Uuid {
    // `acp_id` est REQUIS par le use case depuis #725 (2026-08-29) : c'est la
    // route HTTP qui le resout depuis l'immeuble parent
    // (unit_handlers.rs:89-90), pas le use case. Ce helper appelle le use case
    // en direct : il doit donc faire la meme resolution, sinon `create_unit`
    // refuse avec « Missing acp_id ».
    //
    // Passe inapercu trois semaines parce que `feature/dev` est exclue de
    // CI Pipeline (`!feature/dev`) : les tests d'integration n'y tournent pas.
    let building = app_state
        .building_use_cases
        .get_building(building_id)
        .await
        .expect("create_test_unit: lecture de l'immeuble parent")
        .expect("create_test_unit: immeuble parent introuvable");

    let dto = koprogo_api::application::dto::CreateUnitDto {
        acp_id: Some(building.acp_id.clone()),
        building_id: building_id.to_string(),
        unit_number: format!("E2E-{}", Uuid::new_v4().simple()),
        unit_type: koprogo_api::domain::entities::UnitType::Apartment,
        floor: Some(1),
        surface_area: 75.0,
        quota: rust_decimal::Decimal::from(1000),
    };
    let unit = app_state
        .unit_use_cases
        .create_unit(dto)
        .await
        .expect("create_test_unit: create_unit use case failed");
    Uuid::parse_str(&unit.id).expect("create_test_unit: identifiant illisible")
}

/// Helper to register a user and get a JWT token
#[allow(dead_code)]
pub async fn register_and_login(
    app_state: &actix_web::web::Data<AppState>,
    org_id: Uuid,
) -> String {
    register_and_login_with_role(app_state, org_id, "superadmin").await
}

/// Same as `register_and_login` but for an arbitrary role (syndic,
/// accountant, owner, contractor, ...) — needed for org-scoped endpoint
/// tests where the caller must NOT be superadmin.
#[allow(dead_code)]
pub async fn register_and_login_with_role(
    app_state: &actix_web::web::Data<AppState>,
    org_id: Uuid,
    role: &str,
) -> String {
    let email = format!("e2e+{}@test.com", Uuid::new_v4());
    let reg = koprogo_api::application::dto::RegisterRequest {
        email: email.clone(),
        password: "Passw0rd!".to_string(),
        first_name: "E2E".to_string(),
        last_name: "Tester".to_string(),
        role: role.to_string(),
        organization_id: Some(org_id),
    };
    let _ = app_state
        .auth_use_cases
        .register(reg)
        .await
        .expect("register");
    let login_req = koprogo_api::application::dto::LoginRequest {
        email,
        password: "Passw0rd!".to_string(),
    };
    app_state
        .auth_use_cases
        .login(login_req)
        .await
        .expect("login")
        .token
}

/// Comme `register_and_login_with_role`, mais rend AUSSI l'identifiant de
/// l'utilisateur créé.
///
/// Nécessaire depuis #850 : voter à une assemblée exige une fiche de
/// copropriétaire rattachée au COMPTE de l'appelant. Sans l'`user_id`, un
/// test ne peut pas établir ce lien, et se retrouve à voter en syndic — ce
/// que le produit refuse désormais, à raison.
#[allow(dead_code)]
pub async fn register_and_login_returning_user(
    app_state: &actix_web::web::Data<AppState>,
    org_id: Uuid,
    role: &str,
) -> (String, Uuid) {
    let email = format!("e2e+{}@test.com", Uuid::new_v4());
    let reg = koprogo_api::application::dto::RegisterRequest {
        email: email.clone(),
        password: "Passw0rd!".to_string(),
        first_name: "E2E".to_string(),
        last_name: "Tester".to_string(),
        role: role.to_string(),
        organization_id: Some(org_id),
    };
    let _ = app_state.auth_use_cases.register(reg).await;

    let login = app_state
        .auth_use_cases
        .login(koprogo_api::application::dto::LoginRequest {
            email: email.clone(),
            password: "Passw0rd!".to_string(),
        })
        .await
        .expect("login");

    let user_id = login.user.id;
    (login.token, user_id)
}

/// Un appel HTTP complet : méthode, chemin sous `/api/v1`, jeton, corps.
/// Rend le statut EXACT et le corps lu (`Null` quand il n'est pas du JSON).
///
/// Le statut revient en nombre pour être comparé à UNE valeur : « 2xx ou
/// 4xx » passe aussi bien quand la route marche que quand elle n'existe pas
/// (TST-06).
#[allow(dead_code)]
pub async fn appeler(
    app_state: &actix_web::web::Data<AppState>,
    methode: actix_web::http::Method,
    chemin: &str,
    jeton: Option<&str>,
    corps: Option<serde_json::Value>,
) -> (u16, serde_json::Value) {
    let app = actix_web::test::init_service(
        actix_web::App::new()
            .app_data(app_state.clone())
            .configure(koprogo_api::infrastructure::web::configure_routes),
    )
    .await;
    let mut requete = actix_web::test::TestRequest::default()
        .method(methode)
        .uri(&format!("/api/v1{chemin}"));
    if let Some(jeton) = jeton {
        requete = requete.insert_header((
            actix_web::http::header::AUTHORIZATION,
            format!("Bearer {jeton}"),
        ));
    }
    if let Some(corps) = corps {
        requete = requete.set_json(corps);
    }
    let reponse = actix_web::test::call_service(&app, requete.to_request()).await;
    let statut = reponse.status().as_u16();
    let lu = actix_web::test::read_body(reponse).await;
    (
        statut,
        serde_json::from_slice(&lu).unwrap_or(serde_json::Value::Null),
    )
}
