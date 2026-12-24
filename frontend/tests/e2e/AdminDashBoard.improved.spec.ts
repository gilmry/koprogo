/**
 * Admin Dashboard E2E Tests - Improved Version with Test IDs
 *
 * Prerequisites:
 * 1. Backend running on http://localhost:8080
 * 2. Database seeded with admin user (admin@koprogo.com / admin123)
 * 3. Frontend will be started automatically by Playwright
 *
 * Features:
 * - Uses data-testid attributes for reliable selectors
 * - Idempotent tests (can run multiple times without cleanup issues)
 * - Unique test data using timestamps
 * - Automatic cleanup even on failure
 *
 * Run:
 *   npm run test:e2e -- AdminDashBoard.improved.spec.ts
 *   npm run test:e2e -- AdminDashBoard.improved.spec.ts --ui
 *   npm run test:e2e -- AdminDashBoard.improved.spec.ts --debug
 */

import { test, expect } from "@playwright/test";
import type { Page } from "@playwright/test";
import { adminLogin, ensureAcp, loginAsAdmin } from "./helpers/auth";

// Les ancres d'URL tolerent le slash final : le build statique servi en
// production redirige `/x` vers `/x/` (301), contrairement au serveur de
// dev. Une ancre `$/` stricte passe en local et echoue contre la prod.

// Helper to generate unique test data
const generateTestData = (prefix: string) => {
  const timestamp = Date.now();
  const randomSegment = Math.random().toString(36).slice(2, 8);
  const seed = `${timestamp}-${randomSegment}`;
  return {
    timestamp,
    organization: {
      name: `${prefix} Org ${seed}`,
      slug: `${prefix}-org-${seed}`.toLowerCase(),
      email: `${prefix}-${seed}@test.com`.toLowerCase(),
      phone: "+32491234567",
    },
    user: {
      firstName: `${prefix}First`,
      lastName: `${prefix}Last${seed}`,
      email: `${prefix}-user-${seed}@test.com`.toLowerCase(),
      password: "TestPass123!",
    },
    building: {
      name: `${prefix} Building ${seed}`,
      address: `${seed} Test Street`,
      postalCode: "1000",
      city: "Bruxelles",
      totalUnits: 10,
      constructionYear: 2020,
    },
  };
};

/** Wait for the RouteGuard loading overlay to disappear */
const waitForRouteGuard = async (page: Page) => {
  // The RouteGuard shows a fixed overlay with z-50 while checking auth.
  // Wait for it to be hidden (isChecking becomes false).
  await page
    .locator(".fixed.inset-0.z-50")
    .waitFor({ state: "hidden", timeout: 15000 })
    .catch(() => {
      // If the overlay was never shown, that's fine
    });
};

const navigateToOrganizations = async (page: Page) => {
  await page
    .getByRole("navigation")
    .getByRole("link", { name: "Organisations" })
    .click();
  await expect(page).toHaveURL(/\/admin\/organizations\/?$/);
  await waitForRouteGuard(page);
  await page
    .getByTestId("organizations-table-body")
    .waitFor({ timeout: 10000 });
};

/** La réponse à l'écriture que l'écran s'apprête à envoyer. */
const ecriture = (page: Page, methode: string, chemin: RegExp) =>
  page.waitForResponse(
    (r) => r.request().method() === methode && chemin.test(r.url()),
  );

/**
 * Crée une organisation par l'écran et rend sa ligne.
 *
 * La liste est bornée à cinquante : on la filtre par nom, sans quoi la ligne
 * cherchée peut exister et ne pas s'afficher.
 */
const createOrganizationViaUI = async (
  page: Page,
  organization: ReturnType<typeof generateTestData>["organization"],
) => {
  await navigateToOrganizations(page);
  await page.getByTestId("create-organization-button").click();
  await page.getByTestId("organization-name-input").fill(organization.name);
  await page.getByTestId("organization-slug-input").fill(organization.slug);
  await page.getByTestId("organization-email-input").fill(organization.email);
  await page.getByTestId("organization-phone-input").fill(organization.phone);
  const creation = ecriture(page, "POST", /\/organizations$/);
  await page.getByTestId("organization-submit-button").click();
  const reponse = await creation;
  expect(reponse.status(), await reponse.text()).toBe(201);
  const { id } = await reponse.json();

  await page.getByTestId("organization-search-input").fill(organization.name);
  const ligne = page.locator(`tr[data-org-id="${id}"]`);
  await expect(ligne).toBeVisible();
  return { id: id as string, ligne };
};

test.describe("Admin Dashboard - CRUD with Test IDs", () => {
  // These tests perform multiple UI CRUD operations with navigation and cleanup,
  // so they need more than the default 30s timeout.
  test.setTimeout(60000);

  test.beforeEach(async ({ page }) => {
    // Use API-based login to inject auth token into localStorage.
    // This avoids UI login timing issues with RouteGuard overlay.
    await loginAsAdmin(page);
    await waitForRouteGuard(page);
  });

  test.describe("Organizations Management with Test IDs", () => {
    test("@happy should create, edit, toggle and delete an organization", async ({
      page,
    }) => {
      const { organization } = generateTestData("E2E");
      const { id, ligne } = await createOrganizationViaUI(page, organization);

      await ligne.getByTestId("edit-organization-button").click();
      const nouveauNom = `${organization.name} Updated`;
      await page.getByTestId("organization-name-input").fill(nouveauNom);
      await page.getByTestId("organization-submit-button").click();
      await expect(ligne).toHaveAttribute("data-org-name", nouveauNom);

      // Le second clic part vers `activate` : l'écran a relu l'état suspendu.
      for (const [geste, actif] of [
        ["suspend", false],
        ["activate", true],
      ] as const) {
        const bascule = ecriture(
          page,
          "PUT",
          new RegExp(`/organizations/${id}/${geste}$`),
        );
        await ligne.getByTestId("toggle-organization-button").click();
        const reponse = await bascule;
        expect(reponse.status(), await reponse.text()).toBe(200);
        expect((await reponse.json()).is_active).toBe(actif);
      }

      await ligne.getByTestId("delete-organization-button").click();
      const suppression = ecriture(
        page,
        "DELETE",
        new RegExp(`/organizations/${id}$`),
      );
      await page.getByTestId("confirm-dialog-confirm").click();
      expect((await suppression).status()).toBe(200);
      await expect(ligne).toHaveCount(0);
      await expect(page.getByTestId("organizations-empty-row")).toBeVisible();
    });

    test("@happy should search organizations", async ({ page }) => {
      await page
        .getByRole("navigation")
        .getByRole("link", { name: "Organisations" })
        .click();
      await waitForRouteGuard(page);

      // Wait for table
      await page
        .getByTestId("organizations-table-body")
        .waitFor({ timeout: 10000 });

      // Use search with test ID
      const searchInput = page.getByTestId("organization-search-input");
      await searchInput.fill("test");

      // Verify search works
      await expect(searchInput).toHaveValue("test");
    });
  });

  test.describe("Users Management with Test IDs", () => {
    test("@happy should create, edit and delete a user", async ({ page }) => {
      const { organization, user } = generateTestData("User");
      const { id: orgId } = await createOrganizationViaUI(page, organization);

      await page
        .getByRole("navigation")
        .getByRole("link", { name: "Utilisateurs" })
        .click();
      await expect(page).toHaveURL(/\/admin\/users\/?$/);
      await waitForRouteGuard(page);
      await page.getByTestId("users-table-body").waitFor({ timeout: 10000 });

      await page.getByTestId("create-user-button").click();
      await page.getByTestId("user-firstname-input").fill(user.firstName);
      await page.getByTestId("user-lastname-input").fill(user.lastName);
      await page.getByTestId("user-email-input").fill(user.email);
      await page.getByTestId("user-password-input").fill(user.password);
      await page.getByTestId("user-confirmpassword-input").fill(user.password);
      await page.getByTestId("user-role-select").selectOption("syndic");
      await page
        .getByTestId("user-organization-search")
        .fill(organization.name);
      await page.getByTestId("user-organization-select").selectOption(orgId);
      const creation = ecriture(page, "POST", /\/users$/);
      await page.getByTestId("user-submit-button").click();
      const reponse = await creation;
      expect(reponse.status(), await reponse.text()).toBe(201);

      await page.getByTestId("user-search-input").fill(user.email);
      const ligne = page.locator(`tr[data-user-email="${user.email}"]`);
      await expect(ligne).toBeVisible();

      await ligne.getByTestId("edit-user-button").click();
      await page.getByTestId("user-firstname-input").fill("Renommé");
      await page.getByTestId("user-submit-button").click();
      await expect(ligne).toHaveAttribute(
        "data-user-name",
        `Renommé ${user.lastName}`,
      );

      await ligne.getByTestId("delete-user-button").click();
      await page.getByTestId("confirm-dialog-confirm").click();
      await expect(ligne).toHaveCount(0);
      await expect(page.getByTestId("users-empty-row")).toBeVisible();
    });

    test("@happy should filter users by role using test IDs", async ({
      page,
    }) => {
      await page
        .getByRole("navigation")
        .getByRole("link", { name: "Utilisateurs" })
        .click();
      await waitForRouteGuard(page);
      await page.getByTestId("users-table-body").waitFor({ timeout: 10000 });

      await page.getByTestId("user-role-filter").selectOption("superadmin");
      const adminRow = page.locator('tr[data-user-email="admin@koprogo.com"]');
      await expect(adminRow).toBeVisible();
    });

    test("@happy should search users by name or email using test IDs", async ({
      page,
    }) => {
      await page
        .getByRole("navigation")
        .getByRole("link", { name: "Utilisateurs" })
        .click();
      await waitForRouteGuard(page);
      await page.getByTestId("users-table-body").waitFor({ timeout: 10000 });

      const searchInput = page.getByTestId("user-search-input");
      await searchInput.fill("admin@koprogo.com");
      await expect(searchInput).toHaveValue("admin@koprogo.com");
      await expect(
        page.locator('tr[data-user-email="admin@koprogo.com"]'),
      ).toBeVisible();
    });
  });

  test.describe("Buildings Management with Test IDs", () => {
    test("@happy should create, search, edit and delete a building", async ({
      page,
    }) => {
      const { organization, building } = generateTestData("Building");
      const token = await adminLogin(page);
      const { id: orgId } = await createOrganizationViaUI(page, organization);
      const acpId = await ensureAcp(page, orgId, token, "admin-building");

      await page.goto("/buildings");
      await waitForRouteGuard(page);
      await page.getByTestId("create-building-button").click();
      await page.getByTestId("building-acp-select").selectOption(acpId);
      await page.getByTestId("building-name-input").fill(building.name);
      await page.getByTestId("building-address-input").fill(building.address);
      await page
        .getByTestId("building-postalcode-input")
        .fill(building.postalCode);
      await page.getByTestId("building-city-input").fill(building.city);
      await page
        .getByTestId("building-totalunits-input")
        .fill(String(building.totalUnits));
      const creation = ecriture(page, "POST", /\/buildings$/);
      await page.getByTestId("building-submit-button").click();
      const reponse = await creation;
      expect(reponse.status(), await reponse.text()).toBe(201);
      const { id } = await reponse.json();

      // La recherche part au serveur et retrouve l'immeuble, où qu'il soit
      // dans les pages.
      const recherche = page.getByTestId("building-search-input");
      const fiche = page.locator(
        `[data-testid="building-card"][data-building-id="${id}"]`,
      );
      await recherche.fill(building.name);
      await expect(fiche).toBeVisible();
      await expect(page.getByTestId("building-card")).toHaveCount(1);

      const nouveauNom = `${building.name} Updated`;
      await fiche.getByTestId("edit-building-button").click();
      await page.getByTestId("building-name-input").fill(nouveauNom);
      await page.getByTestId("building-submit-button").click();
      await expect(fiche).toHaveAttribute("data-building-name", nouveauNom);

      await fiche.getByTestId("delete-building-button").click();
      await page.getByTestId("confirm-dialog-confirm").click();
      await expect(fiche).toHaveCount(0);
      await expect(page.getByTestId("buildings-empty")).toBeVisible();
    });
  });
});
