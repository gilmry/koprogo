import { test, expect, type Browser, type Page } from "@playwright/test";
import {
  loginAsSyndicWithLinkedOwner,
  uiLoginWithRetry,
  type OwnerContext,
} from "./helpers/auth";
import { API_BASE } from "./helpers/adresses";

/**
 * Conseil de copropriété (Art. 3.90 CC, #82).
 *
 * Le syndic consigne l'élection et la décision de l'assemblée, puis la
 * présidente ouvre SON tableau de bord. L'ancienne recette ouvrait la page
 * sans immeuble, donc sur un message d'erreur, et ne vérifiait rien.
 */

const JOUR = 24 * 60 * 60 * 1000;
const dans = (jours: number) => new Date(Date.now() + jours * JOUR);

const poster = (page: Page, token: string, chemin: string, data: object) =>
  page.request.post(`${API_BASE}${chemin}`, {
    data,
    headers: { Authorization: `Bearer ${token}` },
  });

async function assembleeGenerale(page: Page, copro: OwnerContext) {
  const reponse = await poster(page, copro.token, "/meetings", {
    building_id: copro.buildingId,
    organization_id: copro.orgId,
    title: "Assemblée générale ordinaire",
    scheduled_date: dans(30).toISOString(),
    meeting_type: "Ordinary",
    location: "Salle communale",
  });
  expect(reponse.status(), await reponse.text()).toBe(201);
  return (await reponse.json()).id as string;
}

/** Élit la copropriétaire à la présidence, pour un an depuis `debut` jours. */
async function elire(page: Page, copro: OwnerContext, debut: number) {
  const ag = await assembleeGenerale(page, copro);
  const reponse = await poster(page, copro.token, "/board-members", {
    owner_id: copro.ownerId,
    building_id: copro.buildingId,
    position: "president",
    mandate_start: dans(debut).toISOString(),
    mandate_end: dans(debut + 365).toISOString(),
    elected_by_meeting_id: ag,
  });
  return { ag, reponse };
}

/** Le tableau de bord, ouvert par la copropriétaire dans sa session. */
async function tableauDeLaPresidente(browser: Browser, copro: OwnerContext) {
  const contexte = await browser.newContext();
  const page = await contexte.newPage();
  await uiLoginWithRetry(
    page,
    copro.ownerEmail,
    copro.ownerPassword,
    /\/owner/,
  );
  await page.goto(`/board-dashboard?building_id=${copro.buildingId}`);
  return page.getByTestId("board-dashboard");
}

test.describe("Conseil de copropriété", () => {
  test.setTimeout(90_000);

  test("@happy la présidente voit son mandat et l'échéance de la décision", async ({
    page,
    browser,
  }) => {
    const copro = await loginAsSyndicWithLinkedOwner(page, "conseil", {
      totalUnits: 21,
    });
    const { ag, reponse } = await elire(page, copro, -10);
    expect(reponse.status(), await reponse.text()).toBe(201);

    for (const [subject, jours] of [
      ["Réparer l'ascenseur", 5],
      ["Isoler le toit", 25],
    ] as const) {
      const decision = await poster(page, copro.token, "/board-decisions", {
        building_id: copro.buildingId,
        meeting_id: ag,
        subject,
        decision_text: "Votée à la majorité absolue",
        deadline: dans(jours).toISOString(),
      });
      expect(decision.status(), await decision.text()).toBe(201);
    }

    const tableau = await tableauDeLaPresidente(browser, copro);
    await expect(tableau.getByTestId("board-mandate")).toContainText(
      "president",
    );
    await expect(tableau.getByTestId("board-mandate-expiring")).toHaveCount(0);

    const echeances = tableau.getByTestId("board-deadline");
    await expect(echeances).toHaveCount(2);
    const ascenseur = echeances.filter({ hasText: "Réparer l'ascenseur" });
    await expect(ascenseur).toHaveAttribute("data-urgency", "critical");
    const toit = echeances.filter({ hasText: "Isoler le toit" });
    await expect(toit).toHaveAttribute("data-urgency", "medium");
  });

  test("@edge un mandat à moins de soixante jours de son terme alerte", async ({
    page,
    browser,
  }) => {
    const copro = await loginAsSyndicWithLinkedOwner(page, "conseil", {
      totalUnits: 21,
    });
    const { reponse } = await elire(page, copro, -330);
    expect(reponse.status(), await reponse.text()).toBe(201);

    const tableau = await tableauDeLaPresidente(browser, copro);
    await expect(tableau.getByTestId("board-mandate-expiring")).toBeVisible();
    await expect(tableau.getByTestId("board-deadline")).toHaveCount(0);
  });

  test("@negative pas de conseil élu à vingt lots, ni de tableau sans immeuble", async ({
    page,
  }) => {
    const copro = await loginAsSyndicWithLinkedOwner(page, "conseil", {
      totalUnits: 20,
    });
    const { reponse } = await elire(page, copro, -10);
    expect(reponse.status(), await reponse.text()).toBe(400);

    await page.goto("/board-dashboard");
    const tableau = page.getByTestId("board-dashboard");
    await expect(tableau.getByRole("alert")).toBeVisible();
    await expect(tableau.getByTestId("board-mandate")).toHaveCount(0);
  });

  test("@security le syndic n'est pas membre : le tableau lui est refusé", async ({
    page,
  }) => {
    const copro = await loginAsSyndicWithLinkedOwner(page, "conseil", {
      totalUnits: 21,
    });
    const { reponse } = await elire(page, copro, -10);
    expect(reponse.status(), await reponse.text()).toBe(201);

    const lecture = page.waitForResponse((r) =>
      r.url().includes("/board-members/dashboard"),
    );
    await page.goto(`/board-dashboard?building_id=${copro.buildingId}`);
    expect((await lecture).status()).toBe(403);
    const tableau = page.getByTestId("board-dashboard");
    await expect(tableau.getByRole("alert")).toBeVisible();
    await expect(tableau.getByTestId("board-mandate")).toHaveCount(0);
  });
});
