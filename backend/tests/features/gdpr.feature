Feature: GDPR Data Rights (Articles 15 & 17)
  As a data subject
  I want to exercise my GDPR rights
  So that I can control my personal data

  # Article 15 - Right to Access

  @happy
  Scenario: User exports their personal data
    Given the GDPR API is served
    And I am an authenticated user with personal data
    When I request to export my personal data
    Then I should receive a complete data export
    And the export should include my user information
    And the export should include my owner records
    And the export should include my unit ownerships
    And an audit log entry should be created for "GdprDataExported"
    And I should receive an email notification about the export

  @happy
  Scenario: SuperAdmin exports another user's data
    Given the GDPR API is served
    And I am a SuperAdmin
    And another user exists with personal data
    When I export that user's data as an admin
    Then I should receive a complete data export for that user
    And the audit log should mark the export as admin-initiated
    And the user should receive an email about the admin export

  @happy
  Scenario: User checks if they can erase their data
    Given the GDPR API is served
    And I am an authenticated user
    And I have no active legal holds
    When I check if I can erase my data
    Then I should receive confirmation that erasure is possible
    And an audit log entry should be created for "GdprErasureCheckRequested"

  # Article 17 - Right to Erasure

  @happy
  Scenario: User successfully erases their personal data
    Given the GDPR API is served
    And I am an authenticated user
    And I have no active legal holds
    When I request to erase my personal data
    Then my user account should be anonymized
    And all my owner records should be anonymized
    And the anonymization timestamp should be recorded
    And an audit log entry should be created for "GdprDataErased"
    And I should receive an email confirmation of erasure

  @happy
  Scenario: SuperAdmin erases user data
    Given the GDPR API is served
    And I am a SuperAdmin
    And another user exists with no legal holds
    When I erase that user's data as an admin
    Then the user account should be anonymized
    And all owner records should be anonymized
    And the audit log should mark the erasure as admin-initiated
    And the user should receive an email about the admin erasure

  @negative
  Scenario: User cannot erase data due to legal holds
    Given the GDPR API is served
    And I am an authenticated user
    And I have active legal holds on my data
    When I request to erase my personal data
    Then the erasure request should be rejected
    And I should receive an error about legal holds
    And an audit log entry should be created for "GdprDataErasureFailed"

  # Security & Compliance

  @security
  Scenario: Rate limiting prevents GDPR request abuse
    Given the GDPR API is served
    And I am an authenticated user
    And I have made 10 GDPR export requests in the last hour
    When I attempt an 11th GDPR export request
    Then the request should be rejected with HTTP 429
    And I should receive a Retry-After header

  @security
  Scenario: Audit logs capture client information
    Given the GDPR API is served
    And I am an authenticated user
    When I request to export my personal data
    Then the audit log should include my IP address
    And the audit log should include my User-Agent
    And the audit log should have a 7-year retention period

  @security
  Scenario: Cross-organization access is blocked
    Given the GDPR API is served
    And I am a syndic in Organization A
    And another user exists in Organization B
    When I attempt to export that user's data
    Then the request should be rejected with HTTP 403
    And I should receive an authorization error

  @edge
  Scenario: Data export excludes anonymized records
    Given the GDPR API is served
    And I am an authenticated user
    And my owner record has already been anonymized
    When I request to export my personal data
    Then the export should not include anonymized owner records
    And the export should only include active personal data

  # Email Notifications

  @happy
  Scenario: Export notification includes security warnings
    Given the GDPR API is served
    And I am an authenticated user
    When I request to export my personal data
    Then I should receive an email with the export ID
    And the email should include security warnings
    And the email should advise me to handle the data securely

  @happy
  Scenario: Erasure notification includes confirmation details
    Given the GDPR API is served
    And I am an authenticated user
    When I request to erase my personal data
    Then I should receive an email confirming erasure
    And the email should state the anonymization timestamp
    And the email should indicate that my owner record was anonymized

  # Retiré par TST-04 : « User in multiple organizations erases data across
  # all ». Un compte n'est lié qu'à une seule fiche de copropriétaire (index
  # unique idx_owners_user_id_unique) : la situation décrite n'existe pas dans
  # le produit. Les étapes qui la posaient étaient vides. Pour la même raison,
  # le scénario précédent ne parle plus de trois fiches.
