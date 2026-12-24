/**
 * SCENARIO: Marketplace du SEL entre deux coproprietaires (MULTI-ROLE)
 *
 * Documentation Vivante — video exploitable pour YouTube.
 * Montre le parcours multi-acteur d'une copropriete belge :
 *   1. Alice (coproprietaire) se connecte, navigue vers le SEL, consulte les offres
 *   2. Bob (coproprietaire) se connecte, parcourt la marketplace, consulte l'offre d'Alice
 *   3. Bob consulte le leaderboard et les statistiques communautaires
 *
 * Cadre legal belge: Les SEL sont legaux et non-taxables si non-commerciaux
 * Duree video attendue : ~70-90 secondes (rythme humain, multi-role)
 */
import { test, expect } from "@playwright/test";
import { ADMIN_PASSWORD } from "../helpers/identifiants";
import { amorce } from "../helpers/amorcage";
import { nameContains, selectOptionByName } from "../helpers/name-match";
import {
  humanLogin,
  humanFill,
  waitForSpinner,
  stepPause,
  finalPause,
  humanGoto,
  PACE,
} from "../helpers/video-pace";

import { API_BASE } from "../helpers/adresses";

test.describe("Scenario: SEL multi-role (Alice offre, Bob parcourt)", () => {
  test.setTimeout(180_000);

  let seedData: any;

  test.beforeAll(async ({ request }) => {
    // 1. Login admin
    const adminResp = await request.post(`${API_BASE}/auth/login`, {
      data: { email: "admin@koprogo.com", password: ADMIN_PASSWORD },
    });
    const admin = await amorce(adminResp, "POST /auth/login");
    const adminHeaders = { Authorization: `Bearer ${admin.token}` };

    // 2. Seed the world
    const seedResp = await request.post(`${API_BASE}/seed/scenario/world`, {
      headers: adminHeaders,
    });
    if (!seedResp.ok()) {
      console.log("Seed world already exists, continuing...");
    } else {
      seedData = await seedResp.json();
      seedData = seedData.data;
    }

    // 3. Create exchange offers via Alice and Bob
    const aliceResp = await request.post(`${API_BASE}/auth/login`, {
      data: { email: "alice@residence-parc.be", password: "alice123" },
    });
    const alice = await amorce(aliceResp, "POST /auth/login");
    const aliceHeaders = { Authorization: `Bearer ${alice.token}` };

    const bobResp = await request.post(`${API_BASE}/auth/login`, {
      data: { email: "bob@residence-parc.be", password: "bob123" },
    });
    const bob = await amorce(bobResp, "POST /auth/login");
    const bobHeaders = { Authorization: `Bearer ${bob.token}` };

    // Get building ID for Residence du Parc
    const buildingsResp = await request.get(`${API_BASE}/buildings`, {
      headers: aliceHeaders,
    });
    const buildings = await amorce(buildingsResp, "GET /buildings");
    // `GET /buildings` rend un `PageResponse` — `{ data, pagination }`,
    // jamais un tableau nu. `Array.isArray` valait donc TOUJOURS faux,
    // `building` TOUJOURS null, et le `if (building)` ci-dessous sautait
    // l'amorçage entier sans rien dire. Le scénario échouait 150 lignes
    // plus loin sur une liste vide, en accusant l'affichage.
    const listeImmeubles = Array.isArray(buildings)
      ? buildings
      : (buildings?.data ?? []);
    const building = listeImmeubles.find(
      (b: any) => b.name && nameContains(b.name, "Résidence du Parc"),
    );

    if (!building) {
      throw new Error(
        `Amorçage : immeuble introuvable parmi ${listeImmeubles.length} ` +
          `renvoyé(s) par GET /buildings : ` +
          `${listeImmeubles.map((b: any) => b.name).join(", ") || "(aucun)"}. ` +
          `Sans lui, aucune donnée n'est créée et le scénario échouera ` +
          `plus loin sur une liste vide.`,
      );
    }

    {
      // Alice creates exchange offers
      const reponseAmorce1 = await request.post(`${API_BASE}/exchanges`, {
        data: {
          building_id: building.id,
          exchange_type: "Service",
          title: "Cours de jardinage",
          description:
            "Je propose de vous apprendre les bases du jardinage urbain sur balcon. " +
            "Entretien des plantes, plantation de legumes, compostage.",
          credits: 2,
        },
        headers: aliceHeaders,
      });
      await amorce(reponseAmorce1, "POST /exchanges");

      const reponseAmorce2 = await request.post(`${API_BASE}/exchanges`, {
        data: {
          building_id: building.id,
          exchange_type: "ObjectLoan",
          title: "Pret de perceuse-visseuse",
          description:
            "Perceuse-visseuse sans fil Bosch disponible pour vos travaux. " +
            "Incluant jeu de meches et embouts.",
          credits: 1,
        },
        headers: aliceHeaders,
      });
      await amorce(reponseAmorce2, "POST /exchanges");

      // Bob creates an exchange offer
      const reponseAmorce3 = await request.post(`${API_BASE}/exchanges`, {
        data: {
          building_id: building.id,
          exchange_type: "SharedPurchase",
          title: "Achat groupe pellets chauffage",
          description:
            "Organisation d'un achat groupe de pellets pour la saison hivernale. " +
            "Economie estimee de 15% sur le prix individuel.",
          credits: 3,
        },
        headers: bobHeaders,
      });
      await amorce(reponseAmorce3, "POST /exchanges");
    }
  });

  // PAS de suppression du monde de scénario.
  //
  // Il est PARTAGÉ : huit fichiers le sèment, dix emploient ses comptes, et
  // ce même bloc de teardown était copié dans QUATORZE d'entre eux. Chacun
  // détruisait donc la précondition des autres.
  //
  // Le semer coûte 44 s, le supprimer une seconde. Pendant une campagne, la
  // spec suivante devait le reconstruire contre un plafond de requête de
  // 10 s : elle échouait, et ses tests en série étaient sautés. C'est ce qui
  // rendait `AccessibiliteEcransAuthentifies` inexécutable, alors que son
  // propre `beforeAll` est tolérant et dit même que le monde « peut déjà
  // exister, semé par un autre fichier de la même campagne ».
  //
  // Le monde est un scénario FIXE (« Résidence du Parc Royal ») : le laisser
  // en place n'accumule rien. Le nettoyage, si on en veut un, appartient à un
  // `globalTeardown` — c'est-à-dire à quelqu'un qui possède le fixture.
  // Cf. #942 et #876.

  test("@happy Alice consulte ses offres, Bob parcourt la marketplace", async ({
    page,
  }) => {
    // ============================================================
    // ETAPE 1 : Alice se connecte et consulte ses offres SEL
    // ============================================================
    await humanLogin(page, "alice@residence-parc.be", "alice123");
    await stepPause(page);

    // Naviguer vers le SEL (community section)
    await humanGoto(page, "/exchanges");
    await waitForSpinner(page);
    await page.waitForTimeout(PACE.AFTER_NAVIGATION);

    await expect(page.locator("main h1").first()).toContainText(
      "Système d'échange local",
    );
    await stepPause(page);

    // Attendre la selection de l'immeuble
    await waitForSpinner(page);
    const buildingReady = page
      .locator(
        '[data-testid="building-selector"], [data-testid="building-selected"]',
      )
      .first();
    await expect(buildingReady).toBeVisible({ timeout: 15000 });

    const buildingSelect = page.getByTestId("building-selector");
    if (await buildingSelect.isVisible({ timeout: 2000 }).catch(() => false)) {
      await buildingSelect.scrollIntoViewIfNeeded();
      await page.waitForTimeout(PACE.BEFORE_SELECT);
      await selectOptionByName(
        buildingSelect,
        "Résidence du Parc",
        "sel-exchange.scenario.ts",
      );
      await page.waitForTimeout(PACE.AFTER_SELECT);
    }
    await waitForSpinner(page);
    await page.waitForTimeout(PACE.AFTER_NAVIGATION);

    // Attendre que les echanges chargent
    const exchangeList = page.getByTestId("exchange-list");
    await expect(exchangeList).toBeVisible({ timeout: 15000 });

    await expect(page.getByTestId("exchange-list-row").first()).toBeVisible({
      timeout: 20000,
    });

    // Alice voit ses propres offres
    await expect(page.locator("text=Cours de jardinage")).toBeVisible({
      timeout: 15000,
    });

    await stepPause(page);

    // ============================================================
    // ETAPE 2 : Bob se connecte et parcourt la marketplace
    // ============================================================
    await humanLogin(page, "bob@residence-parc.be", "bob123");
    await stepPause(page);

    // Naviguer vers le SEL
    await humanGoto(page, "/exchanges");
    await waitForSpinner(page);
    await page.waitForTimeout(PACE.AFTER_NAVIGATION);

    await expect(page.locator("main h1").first()).toContainText(
      "Système d'échange local",
    );

    // Attendre la selection de l'immeuble
    await waitForSpinner(page);
    const buildingReady2 = page
      .locator(
        '[data-testid="building-selector"], [data-testid="building-selected"]',
      )
      .first();
    await expect(buildingReady2).toBeVisible({ timeout: 15000 });

    const buildingSelect2 = page.getByTestId("building-selector");
    if (await buildingSelect2.isVisible({ timeout: 2000 }).catch(() => false)) {
      await buildingSelect2.scrollIntoViewIfNeeded();
      await page.waitForTimeout(PACE.BEFORE_SELECT);
      await selectOptionByName(
        buildingSelect2,
        "Résidence du Parc",
        "sel-exchange.scenario.ts",
      );
      await page.waitForTimeout(PACE.AFTER_SELECT);
    }
    await waitForSpinner(page);
    await page.waitForTimeout(PACE.AFTER_NAVIGATION);

    // Attendre que les echanges chargent
    const exchangeList2 = page.getByTestId("exchange-list");
    await expect(exchangeList2).toBeVisible({ timeout: 15000 });

    await expect(page.getByTestId("exchange-list-row").first()).toBeVisible({
      timeout: 20000,
    });

    // Bob voit les offres d'Alice dans la marketplace
    await expect(page.locator("text=Cours de jardinage")).toBeVisible({
      timeout: 15000,
    });
    await expect(page.locator("text=Pret de perceuse-visseuse")).toBeVisible({
      timeout: 10000,
    });

    await stepPause(page);

    // ============================================================
    // ETAPE 3 : Bob consulte le leaderboard et les statistiques
    // ============================================================
    const statsPanel = page.getByTestId("sel-statistics");
    try {
      await statsPanel.waitFor({ state: "visible", timeout: 5000 });
      await statsPanel.scrollIntoViewIfNeeded();
      await page.waitForTimeout(PACE.BETWEEN_STEPS);
    } catch {
      // Statistics panel may not render if no completed exchanges
    }

    const leaderboard = page.getByTestId("leaderboard");
    try {
      await leaderboard.waitFor({ state: "visible", timeout: 5000 });
      await leaderboard.scrollIntoViewIfNeeded();
      await page.waitForTimeout(PACE.BETWEEN_STEPS);
    } catch {
      // Leaderboard may not render if no credit balances yet
    }

    await stepPause(page);

    // Bob utilise la recherche pour trouver l'offre de perceuse
    const searchInput = page.getByTestId("exchange-search-input");
    if (await searchInput.isVisible({ timeout: 3000 }).catch(() => false)) {
      await humanFill(page, "exchange-search-input", "perceuse");
      await page.waitForTimeout(PACE.BETWEEN_STEPS);

      // Le resultat de recherche est cherche DANS la ligne d'echange.
      //
      // `locator("text=perceuse-visseuse")` resolvait deux elements — le titre
      // « Pret de perceuse-visseuse » ET la description « Perceuse-visseuse
      // sans fil Bosch… » — et Playwright refusait en mode strict. La capture
      // montre pourtant la recherche parfaitement filtree : « 1 resultat(s) ».
      //
      // Troisieme occurrence du meme piege apres le `h1` de `notice-board` et
      // le « 2026 » de `budget-workflow` : une assertion posee sur la page
      // entiere la ou seule une partie est en cause. Ce que la recherche doit
      // prouver, c'est qu'il reste UNE ligne, et qu'elle porte le bon objet.
      await expect(page.getByTestId("exchange-list-row")).toHaveCount(1);
      await expect(page.getByTestId("exchange-list-row").first()).toContainText(
        "perceuse-visseuse",
        { timeout: 10000 },
      );

      // Effacer la recherche
      await humanFill(page, "exchange-search-input", "");
      await page.waitForTimeout(PACE.BETWEEN_STEPS);
    }

    await stepPause(page);

    // ============================================================
    // FIN : Pause finale pour que la video montre le resultat
    // ============================================================
    await finalPause(page);
  });
});
