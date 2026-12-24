import { test, expect, type Page } from "@playwright/test";
import { loginAsSyndic } from "../helpers/auth";
import { API_BASE } from "../helpers/adresses";

/**
 * Clés API d'un cabinet : création, lecture, rotation, révocation.
 *
 * La clé complète n'est rendue qu'une fois, à la création ou à la rotation.
 */

async function creerUneCle(page: Page, token: string, name: string) {
  const reponse = await page.request.post(`${API_BASE}/api-keys`, {
    data: { name, permissions: ["read:buildings"], rate_limit: 100 },
    headers: { Authorization: `Bearer ${token}` },
  });
  expect(reponse.status(), await reponse.text()).toBe(201);
  return reponse.json();
}

async function lireLaCle(page: Page, token: string, id: string) {
  const reponse = await page.request.get(`${API_BASE}/api-keys/${id}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  expect(reponse.status(), await reponse.text()).toBe(200);
  return reponse.json();
}

test.describe("Clés API", () => {
  test("@happy la clé créée est rendue une fois, puis listée sans son secret", async ({
    page,
  }) => {
    const { token } = await loginAsSyndic(page, "apikey");
    const creee = await creerUneCle(page, token, "Intégration");
    expect(creee.key.startsWith(creee.key_prefix)).toBe(true);
    expect(creee.key.length).toBeGreaterThan(creee.key_prefix.length);

    const liste = await page.request.get(`${API_BASE}/api-keys`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    expect(liste.status()).toBe(200);
    const { data, total } = await liste.json();
    expect(total).toBe(1);
    expect(data[0]).toMatchObject({ id: creee.id, name: "Intégration" });
    expect(JSON.stringify(data)).not.toContain(creee.key);

    const relue = await lireLaCle(page, token, creee.id);
    expect(relue).toMatchObject({ name: "Intégration", is_active: true });
  });

  test("@happy une clé révoquée devient inactive", async ({ page }) => {
    const { token } = await loginAsSyndic(page, "apikey");
    const { id } = await creerUneCle(page, token, "À révoquer");

    const revocation = await page.request.delete(`${API_BASE}/api-keys/${id}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    expect(revocation.status(), await revocation.text()).toBe(200);
    expect((await lireLaCle(page, token, id)).is_active).toBe(false);
  });

  test("@happy la rotation remplace la clé et éteint l'ancienne", async ({
    page,
  }) => {
    const { token } = await loginAsSyndic(page, "apikey");
    const ancienne = await creerUneCle(page, token, "À remplacer");

    const rotation = await page.request.post(
      `${API_BASE}/api-keys/${ancienne.id}/rotate`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    expect(rotation.status(), await rotation.text()).toBe(200);
    const nouvelle = await rotation.json();
    expect(nouvelle.id).not.toBe(ancienne.id);
    expect(nouvelle.key).not.toBe(ancienne.key);
    expect((await lireLaCle(page, token, ancienne.id)).is_active).toBe(false);
    expect((await lireLaCle(page, token, nouvelle.id)).is_active).toBe(true);
  });

  test("@security sans jeton, aucune clé n'est listée", async ({ page }) => {
    const reponse = await page.request.get(`${API_BASE}/api-keys`);
    expect(reponse.status(), await reponse.text()).toBe(401);
  });

  test("@security un autre cabinet ne voit pas la clé", async ({ page }) => {
    const { token } = await loginAsSyndic(page, "apikey");
    const { id } = await creerUneCle(page, token, "Privée");
    const voisin = await loginAsSyndic(page, "apikeyvoisin");

    const lecture = await page.request.get(`${API_BASE}/api-keys/${id}`, {
      headers: { Authorization: `Bearer ${voisin.token}` },
    });
    expect(lecture.status(), await lecture.text()).toBe(404);
  });
});
