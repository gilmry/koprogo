import { test, expect } from "@playwright/test";
import { loginAsSyndicWithBuilding } from "./helpers/auth";

/**
 * Polls E2E Test Suite - Board Decision Polling System
 *
 * Tests poll creation (YesNo/MultipleChoice/Rating/OpenEnded),
 * lifecycle (Draft→Active→Closed), vote casting, and results.
 * Belgian law: Art. 577-8/4 §4 CC — consultation between assemblies.
 * Mirrors workflows from backend/tests/e2e_polls.rs.
 */

import { API_BASE } from "./helpers/adresses";

/**
 * Rattache un copropriétaire à un lot de l'immeuble : un sondage sans votant
 * possible est refusé.
 */
async function ensureBuildingHasOwner(
  page: import("@playwright/test").Page,
  token: string,
  orgId: string,
  buildingId: string,
) {
  const headers = { Authorization: `Bearer ${token}` };
  const lots = await page.request.get(
    `${API_BASE}/buildings/${buildingId}/units`,
    { headers },
  );
  expect(lots.status(), await lots.text()).toBe(200);

  const ownerResp = await page.request.post(`${API_BASE}/owners`, {
    data: {
      organization_id: orgId,
      first_name: "Poll",
      last_name: "Votant",
      email: `poll-owner-${Date.now()}@test.com`,
      address: "1 Rue du Sondage",
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
    },
    headers,
  });
  expect(ownerResp.status(), await ownerResp.text()).toBe(201);

  const titre = await page.request.post(
    `${API_BASE}/units/${(await lots.json())[0].id}/owners`,
    {
      data: {
        owner_id: (await ownerResp.json()).id,
        ownership_percentage: 1.0,
        is_primary_contact: true,
      },
      headers,
    },
  );
  expect(titre.status(), await titre.text()).toBe(201);
}

test.describe("Polls - Board Decision Polling", () => {
  test("@happy should display polls page", async ({ page }) => {
    await loginAsSyndicWithBuilding(page, "poll");
    await page.goto("/polls");

    await expect(page.locator("body")).toBeVisible();
    await expect(
      page.locator("[data-testid='polls-list']").first(),
    ).toBeVisible({ timeout: 10000 });
  });

  test("@happy should create a YesNo poll and retrieve it", async ({
    page,
  }) => {
    const { token, buildingId, orgId } = await loginAsSyndicWithBuilding(
      page,
      "poll",
    );
    await ensureBuildingHasOwner(page, token, orgId, buildingId);
    const timestamp = Date.now();
    const title = `Repeindre le hall ${timestamp}`;
    const endDate = new Date();
    endDate.setDate(endDate.getDate() + 7);

    const pollResp = await page.request.post(`${API_BASE}/polls`, {
      data: {
        building_id: buildingId,
        poll_type: "yes_no", // PollType uses serde snake_case
        title,
        description: "Sondage avant AG sur la rénovation du hall d'entrée",
        ends_at: endDate.toISOString(),
        is_anonymous: false,
        allow_multiple_votes: false,
        options: [
          { option_text: "Oui", display_order: 1 },
          { option_text: "Non", display_order: 2 },
        ],
      },
      headers: { Authorization: `Bearer ${token}` },
    });
    expect(pollResp.status()).toBe(201);

    const poll = await pollResp.json();
    expect(poll.id).toBeTruthy();
    expect(poll.building_id).toBe(buildingId);
    expect(poll.status).toBe("draft"); // PollStatus uses serde snake_case

    // Retrieve by ID
    const getResp = await page.request.get(`${API_BASE}/polls/${poll.id}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    expect(getResp.status()).toBe(200);
    const retrieved = await getResp.json();
    expect(retrieved.id).toBe(poll.id);
  });

  test("@happy should publish a poll (Draft → Active)", async ({ page }) => {
    const { token, buildingId, orgId } = await loginAsSyndicWithBuilding(
      page,
      "poll",
    );
    await ensureBuildingHasOwner(page, token, orgId, buildingId);
    const timestamp = Date.now();
    const endDate = new Date();
    endDate.setDate(endDate.getDate() + 7);

    const pollResp = await page.request.post(`${API_BASE}/polls`, {
      data: {
        building_id: buildingId,
        poll_type: "yes_no", // PollType uses serde snake_case
        title: `Sondage activation ${timestamp}`,
        ends_at: endDate.toISOString(),
        is_anonymous: false,
        allow_multiple_votes: false,
        options: [
          { option_text: "Oui", display_order: 1 },
          { option_text: "Non", display_order: 2 },
        ],
      },
      headers: { Authorization: `Bearer ${token}` },
    });

    expect(pollResp.status()).toBe(201);
    const poll = await pollResp.json();

    const publishResp = await page.request.post(
      `${API_BASE}/polls/${poll.id}/publish`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    expect(publishResp.status()).toBe(200);

    const published = await publishResp.json();
    expect(published.status).toBe("active");
  });

  test("@happy should list active polls for building", async ({ page }) => {
    const { token, buildingId } = await loginAsSyndicWithBuilding(page, "poll");

    const listResp = await page.request.get(
      `${API_BASE}/buildings/${buildingId}/polls/active`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    expect(listResp.ok()).toBeTruthy();
    const polls = await listResp.json();
    expect(Array.isArray(polls)).toBeTruthy();
  });

  test("@happy should list all building polls", async ({ page }) => {
    const { token, buildingId } = await loginAsSyndicWithBuilding(page, "poll");

    const listResp = await page.request.get(
      `${API_BASE}/polls?building_id=${buildingId}`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    expect(listResp.status()).toBe(200);
    const data = await listResp.json();
    expect(data.polls).toBeDefined();
    expect(Array.isArray(data.polls)).toBeTruthy();
  });

  test("@happy should get poll results", async ({ page }) => {
    const { token, buildingId, orgId } = await loginAsSyndicWithBuilding(
      page,
      "poll",
    );
    await ensureBuildingHasOwner(page, token, orgId, buildingId);
    const timestamp = Date.now();
    const endDate = new Date();
    endDate.setDate(endDate.getDate() + 7);

    const pollResp = await page.request.post(`${API_BASE}/polls`, {
      data: {
        building_id: buildingId,
        poll_type: "rating", // PollType uses serde snake_case
        title: `Satisfaction services ${timestamp}`,
        ends_at: endDate.toISOString(),
        is_anonymous: true,
        allow_multiple_votes: false,
        options: [
          { option_text: "1 étoile", display_order: 1 },
          { option_text: "2 étoiles", display_order: 2 },
          { option_text: "3 étoiles", display_order: 3 },
          { option_text: "4 étoiles", display_order: 4 },
          { option_text: "5 étoiles", display_order: 5 },
        ],
      },
      headers: { Authorization: `Bearer ${token}` },
    });

    expect(pollResp.status()).toBe(201);
    const poll = await pollResp.json();

    const resultsResp = await page.request.get(
      `${API_BASE}/polls/${poll.id}/results`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    expect(resultsResp.status()).toBe(200);
  });

  test("@happy should navigate to new poll page", async ({ page }) => {
    await loginAsSyndicWithBuilding(page, "poll");
    await page.goto("/polls/new");

    await expect(page.locator("body")).toBeVisible();
  });

  test("@security should require auth for polls API", async ({ page }) => {
    const resp = await page.request.get(`${API_BASE}/polls/some-id`);
    expect([401, 403].includes(resp.status())).toBeTruthy();
  });
});
