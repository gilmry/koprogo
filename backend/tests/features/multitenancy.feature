Feature: Multi-tenancy isolation
  As a platform
  I want to isolate tenant data
  So that organizations cannot access each other's data

  Scenario: List buildings filtered by organization
    Given a coproperty management system with two organizations
    When I list buildings for the first organization
    Then I should not see buildings from the second organization

  # Bug #B2 — Tests E2E 22/03/2026. Ces quatre scénarios passent par les vraies
  # routes : un cloisonnement prouvé sous la route ne prouve pas la route.

  @security
  Scenario: Get unit by ID must verify organization ownership
    Given the API serves two organizations, each with a unit in its building
    When a user from organization B requests the unit of organization A by ID
    Then the response should be 403 Forbidden
    When a user from organization A requests the unit of organization A by ID
    Then the response should be 200 OK

  @security
  Scenario: List units by building must verify organization ownership
    Given the API serves two organizations, each with a unit in its building
    When a user from organization B lists the units of organization A's building
    Then the response should be 403 Forbidden
    When a user from organization A lists the units of organization A's building
    Then only units from organization A are returned

  @security
  Scenario: List paginated units must filter by organization
    Given the API serves two organizations, each with a unit in its building
    When a user from organization A lists all units
    Then only units from organization A are returned

  Scenario: SuperAdmin can see all units across organizations
    Given the API serves two organizations, each with a unit in its building
    When a superadmin lists all units
    Then units from both organizations are returned

  # BUG-WF14-2 (Human Review v0.1.0, 2026-04-01) — owner-level building isolation.
  # An owner who owns a unit in only ONE building must not see the OTHER
  # buildings of the same organization. Fixed by commit dddde26; this scenario
  # is the @security regression guard proving the isolation holds.
  @security
  Scenario: Owner sees only buildings where they own a unit (BUG-WF14-2)
    Given an organization with three buildings
    And an owner Alice who owns a unit only in the first building
    When Alice lists buildings scoped to her ownership
    Then Alice sees exactly 1 building
    And Alice does not see the other two buildings

