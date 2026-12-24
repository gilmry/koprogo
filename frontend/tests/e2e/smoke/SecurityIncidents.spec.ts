import { test, expect, type Page } from "@playwright/test";
import { adminLogin, loginAsSyndic } from "../helpers/auth";
import { API_BASE } from "../helpers/adresses";

/**
 * Registre des incidents de sécurité et déclaration à l'APD (RGPD, art. 33).
 * Réservé au superadministrateur.
 */

const INCIDENTS = `${API_BASE}/admin/security-incidents`;
const porteur = (token: string) => ({
  headers: { Authorization: `Bearer ${token}` },
});

async function declarer(page: Page, token: string, title: string) {
  const reponse = await page.request.post(INCIDENTS, {
    data: {
      severity: "critical",
      incident_type: "data_breach",
      title,
      description: "Journal de démonstration exposé à un tiers",
      data_categories_affected: ["personal_data"],
      affected_subjects_count: 15,
    },
    ...porteur(token),
  });
  expect(reponse.status(), await reponse.text()).toBe(201);
  return reponse.json();
}

async function lire(page: Page, token: string, chemin: string) {
  const reponse = await page.request.get(
    `${INCIDENTS}${chemin}`,
    porteur(token),
  );
  expect(reponse.status(), await reponse.text()).toBe(200);
  return reponse.json();
}

test.describe("Incidents de sécurité (RGPD, art. 33)", () => {
  test("@happy l'incident déclaré entre au registre", async ({ page }) => {
    const token = await adminLogin(page);
    const title = `Fuite de démonstration ${Date.now()}`;
    const { id } = await declarer(page, token, title);

    expect(await lire(page, token, `/${id}`)).toMatchObject({
      title,
      severity: "critical",
      affected_subjects_count: 15,
      notification_at: null,
    });
    const registre = await lire(page, token, "?severity=critical");
    expect(registre.incidents.map((i: { id: string }) => i.id)).toContain(id);
    expect(registre.total).toBeGreaterThanOrEqual(1);
  });

  test("@happy la déclaration à l'APD est datée et garde sa référence", async ({
    page,
  }) => {
    const token = await adminLogin(page);
    const { id } = await declarer(page, token, `À déclarer ${Date.now()}`);
    const reference = `APD-${Date.now()}`;
    const envoi = {
      data: {
        apd_reference_number: reference,
        investigation_notes: "Contenu en deux heures",
      },
      ...porteur(token),
    };

    const declaration = await page.request.put(
      `${INCIDENTS}/${id}/report-apd`,
      envoi,
    );
    expect(declaration.status(), await declaration.text()).toBe(200);
    const relu = await lire(page, token, `/${id}`);
    expect(relu.apd_reference_number).toBe(reference);
    expect(relu.notification_at).toBeTruthy();

    const seconde = await page.request.put(
      `${INCIDENTS}/${id}/report-apd`,
      envoi,
    );
    expect(seconde.status(), await seconde.text()).toBe(409);
  });

  test("@edge un incident du jour n'est pas encore en retard de 72 h", async ({
    page,
  }) => {
    const token = await adminLogin(page);
    const { id } = await declarer(page, token, `Du jour ${Date.now()}`);
    const { incidents, total } = await lire(page, token, "/overdue");
    expect(total).toBe(incidents.length);
    expect(incidents.map((i: { id: string }) => i.id)).not.toContain(id);
  });

  test("@security un syndic ne lit ni n'écrit au registre", async ({
    page,
  }) => {
    const { token } = await loginAsSyndic(page, "secincident");
    const lecture = await page.request.get(INCIDENTS, porteur(token));
    expect(lecture.status(), await lecture.text()).toBe(403);
    const ecriture = await page.request.post(INCIDENTS, {
      data: {
        severity: "low",
        incident_type: "data_breach",
        title: "Refusé",
        description: "Un syndic ne déclare pas pour la plateforme",
        data_categories_affected: [],
      },
      ...porteur(token),
    });
    expect(ecriture.status(), await ecriture.text()).toBe(403);
  });
});
