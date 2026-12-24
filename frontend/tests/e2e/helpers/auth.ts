/**
 * Shared authentication helpers for Playwright E2E tests.
 *
 * Replaces UI login (goto /login, fill, click, waitForURL) with direct
 * localStorage injection — saves ~5s per test and keeps videos focused
 * on the actual feature being tested.
 */
import { test } from "@playwright/test";
import { ADMIN_PASSWORD } from "./identifiants";
import type { APIRequestContext, Page } from "@playwright/test";

import { API_BASE } from "./adresses";
import { attendreFinDuGardeDeRoute } from "./garde-de-route";

// ---------------------------------------------------------------------------
// Connexion admin mutualisée (anti-429)
// ---------------------------------------------------------------------------
//
// `/api/v1/auth/login` est rate-limité par Traefik en production :
// average=5/minute, burst=10, par IP source (docker-compose.prod.yml,
// middleware `koprogo-login-ratelimit`). Le garde-fou est volontaire : le
// hachage bcrypt est fait côté serveur et un burst saturerait l'unique cœur
// de la VPS.
//
// Or chaque helper d'authentification re-loguait l'admin, soit une connexion
// PAR TEST. Sur la campagne smoke du 2026-08-26 contre koprogo.com, cela a
// produit ~18 connexions/minute contre 5 autorisées : 47 des 51 blocs d'échec
// remontaient à la même ligne, avec `SyntaxError: Unexpected token 'T', "Too
// Many Requests" is not valid JSON` — le corps 429 de Traefik, en texte brut,
// passé à `.json()`.
//
// Le compte admin est le même pour toute la campagne : une seule connexion
// suffit. Le jeton est donc mémorisé au niveau module (partagé par tous les
// fichiers d'un même worker Playwright) et renouvelé 60 s avant son
// expiration réelle, lue dans le JWT plutôt que supposée.
//
// Le retry sur 429 reste nécessaire malgré le cache : plusieurs workers, ou
// une campagne lancée juste après une autre, peuvent encore franchir le
// seuil. Traefik n'émet pas de `Retry-After`, d'où l'attente fixe alignée sur
// la fenêtre du middleware.

let cachedAdminToken: string | null = null;
let cachedAdminExpiry = 0;

/** Alimente le cache partagé depuis une connexion faite ailleurs. */
function primeAdminTokenCache(token: string): void {
  cachedAdminToken = token;
  const exp = jwtExpiryMs(token);
  cachedAdminExpiry = exp > 0 ? exp - 60_000 : Date.now() + 15 * 60_000;
}

/** Expiration réelle du JWT (ms epoch), 0 si illisible. */
function jwtExpiryMs(token: string): number {
  try {
    const payload = token.split(".")[1];
    const json = JSON.parse(
      Buffer.from(payload, "base64url").toString("utf-8"),
    );
    return typeof json.exp === "number" ? json.exp * 1000 : 0;
  } catch {
    return 0;
  }
}

/**
 * Jeton superadmin, mutualisé sur toute la campagne.
 *
 * Une seule requête `/auth/login` par worker au lieu d'une par test.
 */
/**
 * Connexion admin RÉELLE, avec retry sur 429. Pas de cache.
 *
 * Utilisée telle quelle quand l'appelant a besoin de l'effet de bord d'une
 * vraie requête — le `Set-Cookie: koprogo_refresh` déposé dans le contexte —
 * et non seulement d'un jeton porteur.
 */
/**
 * Parse une reponse en exigeant un statut 2xx.
 *
 * Les helpers de seed enchainaient `await resp.json()` SANS jamais regarder
 * le statut. Un echec transitoire sur une seule requete produisait donc un
 * `undefined` silencieux, et le defaut ressortait beaucoup plus loin sous une
 * forme trompeuse — typiquement un 422 « immeuble non conforme » alors que la
 * vraie cause etait un lot jamais cree.
 *
 * Constate sur `ChargeDistribution`, vert en isolation et rouge en campagne.
 * Le produit avait raison a chaque fois ; c'est le harnais qui construisait
 * un etat incomplet sans le dire.
 */
async function expectOk<T = any>(
  resp: {
    status: () => number;
    ok: () => boolean;
    text: () => Promise<string>;
    json: () => Promise<any>;
  },
  label: string,
): Promise<T> {
  if (!resp.ok()) {
    throw new Error(
      `${label}: HTTP ${resp.status()} — ${(await resp.text()).slice(0, 200)}`,
    );
  }
  return (await resp.json()) as T;
}

export async function performAdminLogin(
  target: Page | APIRequestContext,
): Promise<string> {
  // `scenarios/` n'a pas de Page au moment du seed : il travaille avec un
  // APIRequestContext nu. Les deux exposent `.post()`, on normalise ici.
  const api: APIRequestContext =
    "request" in target
      ? (target as Page).request
      : (target as APIRequestContext);

  const MAX_TRIES = 4;
  let lastStatus = 0;
  let lastBody = "";

  for (let attempt = 1; attempt <= MAX_TRIES; attempt++) {
    const resp = await api.post(`${API_BASE}/auth/login`, {
      data: { email: "admin@koprogo.com", password: ADMIN_PASSWORD },
    });
    lastStatus = resp.status();

    if (resp.ok()) {
      const data = await resp.json();
      if (!data.token) {
        throw new Error(
          `performAdminLogin: réponse 200 sans champ token : ${JSON.stringify(data).slice(0, 200)}`,
        );
      }
      return data.token as string;
    }

    lastBody = (await resp.text()).slice(0, 120);

    if (lastStatus !== 429 || attempt === MAX_TRIES) break;

    // Fenêtre du middleware Traefik : 1 minute. On attend un cinquième de
    // fenêtre par tentative, ce qui suffit à reconstituer des jetons du
    // seau sans immobiliser la campagne une minute entière.
    await new Promise((r) => setTimeout(r, 12_000 * attempt));
  }

  throw new Error(
    `performAdminLogin: échec après ${MAX_TRIES} tentatives — HTTP ${lastStatus} : ${lastBody}`,
  );
}

/**
 * Jeton superadmin mutualisé sur toute la campagne (une connexion par worker).
 *
 * À réserver aux appels API porteurs. Pour ouvrir une session NAVIGATEUR,
 * passer par `loginAsAdmin`, qui a besoin du cookie et donc d'une vraie
 * requête (cf. le commentaire qui y est).
 */
export async function adminLogin(
  target: Page | APIRequestContext,
): Promise<string> {
  if (cachedAdminToken && Date.now() < cachedAdminExpiry) {
    return cachedAdminToken;
  }
  const token = await performAdminLogin(target);
  primeAdminTokenCache(token);
  return token;
}

interface AuthContext {
  token: string;
  adminToken: string;
  orgId: string;
  email: string;
  userId: string;
}

interface SyndicContext extends AuthContext {
  buildingId: string;
  /** Post-#602 : units/meetings/etc. requièrent acp_id, pas organization_id. */
  acpId: string;
}

interface SyndicWithUnitContext extends SyndicContext {
  unitId: string;
}

interface SyndicWithMeetingContext extends SyndicContext {
  meetingId: string;
}

interface SyndicWithExpenseContext extends SyndicContext {
  expenseId: string;
}

interface SyndicWithOwnerContext extends SyndicContext {
  ownerId: string;
}

export interface OwnerContext extends SyndicContext {
  ownerId: string;
  ownerToken: string; // JWT for the owner user account
  /**
   * Identifiants du compte copropriétaire, pour les tests qui doivent AGIR
   * en son nom.
   *
   * Ce helper laisse volontairement la session du syndic en place. Un test
   * qui se dit « en tant que propriétaire lié » doit donc basculer
   * explicitement, avec `uiLoginWithRetry(page, ownerEmail, ownerPassword,
   * /\/owner/)`. Sans cette bascule il POSTe en tant que syndic, et le
   * serveur refuse à raison : les modules communautaires engagent une
   * personne nommée, pas la copropriété.
   */
  ownerEmail: string;
  ownerPassword: string;
}

/**
 * Establish an authenticated browser session WITHOUT UI login (WP-FE1).
 *
 * Plus de token en localStorage : l'access token vit en mémoire, le
 * refresh token est un cookie `HttpOnly` posé par le backend lors du
 * `register`/`login` réel effectué par l'appelant via `page.request`
 * (le cookie jar est partagé avec le contexte navigateur). En naviguant
 * vers le dashboard, `authStore.init()` fait un silent-refresh via ce
 * cookie et obtient un access token frais — exactement le flux prod.
 *
 * `koprogo_user` reste injecté : cache d'AFFICHAGE non sensible (peinture
 * instantanée), jamais une preuve d'authentification.
 *
 * **Anti-course de rotation** : on ne visite PAS `/login` au préalable
 * (LoginForm déclenche son propre `authStore.init()` ⇒ refresh #1 qui
 * **rote** le cookie ; une 2ᵉ nav vers le dashboard ⇒ refresh #2 avec le
 * cookie déjà révoqué → 401 → /login). `koprogo_user` est posé via
 * `addInitScript` (avant tout script de page) et une **unique** navigation
 * dashboard déclenche **un seul** silent-refresh (RouteGuard).
 *
 * Pré-requis env (E2E sur http://localhost) : `COOKIE_SECURE=false`
 * (sinon le navigateur refuse le cookie sur une origine non https).
 */
async function injectAuth(
  page: Page,
  _token: string,
  user: { email: string; first_name: string; last_name: string; role: string },
) {
  const roleObj = {
    id: "injected-role-1",
    role: user.role,
    organization_id: null,
    is_primary: true,
  };
  const cachedUser = JSON.stringify({
    id: "injected-user",
    email: user.email,
    first_name: user.first_name,
    last_name: user.last_name,
    role: user.role,
    roles: [roleObj],
    active_role: roleObj,
  });

  // Posé AVANT tout script de page, sur chaque document du contexte —
  // évite la pré-visite de /login (et son refresh prématuré).
  await page.addInitScript((value) => {
    try {
      localStorage.setItem("koprogo_user", value);
    } catch {
      /* localStorage indisponible avant origine — ignoré */
    }
  }, cachedUser);

  // UNE seule navigation dashboard → RouteGuard `authStore.init()` →
  // un seul silent-refresh via le cookie HttpOnly (déjà dans le contexte
  // via le register/login réel de l'appelant). networkidle laisse le
  // refresh résoudre l'access token en mémoire avant les assertions.
  const dashboardPath =
    user.role === "owner"
      ? "/owner"
      : user.role === "superadmin"
        ? "/admin"
        : "/syndic";
  await page.goto(dashboardPath, { waitUntil: "networkidle" });
}

/**
 * Login admin via API, create org + syndic user, inject auth into browser.
 * Returns token and orgId for further API calls.
 */
export async function loginAsSyndic(
  page: Page,
  prefix: string = "test",
): Promise<AuthContext> {
  const timestamp = Date.now();
  const email = `${prefix}-${timestamp}@example.com`;

  // Admin login
  const adminToken = await adminLogin(page);

  // Create org
  const orgResp = await page.request.post(`${API_BASE}/organizations`, {
    data: {
      name: `${prefix} Org ${timestamp}`,
      slug: `${prefix}-${timestamp}`,
      contact_email: email,
      subscription_plan: "professional",
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  const org = await expectOk(orgResp, "seed:org");

  // Le cookie de l'ADMINISTRATEUR doit partir avant qu'on enregistre le syndic.
  //
  // ── Pourquoi ────────────────────────────────────────────────────────────
  //
  // `adminLogin` ci-dessus a posé un `koprogo_refresh` pour l'administrateur
  // dans le pot à biscuits du contexte. `page.request` le partage, si bien que
  // le `POST /auth/register` qui suit part AVEC ce cookie — alors même qu'il
  // n'a pas d'en-tête `Authorization`.
  //
  // Depuis #769, le serveur ne pose pas de session quand l'appelant en a déjà
  // une : c'est le correctif qui empêche un SuperAdmin créant trois comptes de
  // se retrouver dans la peau du troisième. Conséquence ici : le syndic
  // n'obtient PAS son cookie, et `injectAuth` — qui compte dessus pour son
  // rafraîchissement silencieux — travaille avec celui de l'administrateur.
  //
  // Les jetons de rafraîchissement étant à usage unique
  // (`auth_use_cases.rs:344`, rotation à chaque appel), la seconde navigation
  // d'un parcours présente un jeton déjà révoqué : plus de jeton d'accès, et
  // l'écriture qui suit rend 401. C'est #828, et cela touchait les quatre
  // parcours les plus longs de la suite.
  //
  // Effacer le cookie rend `deja_authentifie` faux, donc le syndic reçoit bien
  // le sien. Le jeton d'administrateur reste disponible dans `adminToken` pour
  // les appels de préparation, qui le passent en en-tête.
  await page.context().clearCookies();

  // Register syndic
  const regResp = await page.request.post(`${API_BASE}/auth/register`, {
    data: {
      email,
      password: "test123456",
      first_name: prefix.charAt(0).toUpperCase() + prefix.slice(1),
      last_name: `Test${timestamp}`,
      role: "syndic",
      organization_id: org.id,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  await expectOk(regResp, "seed:reg");

  // Le compte est créé par l'administrateur (seul un SuperAdmin peut créer un
  // syndic) : le serveur ne lui pose donc pas de session (#769). Une vraie
  // connexion lui donne son propre cookie de rafraîchissement (#828).
  const loginResp = await page.request.post(`${API_BASE}/auth/login`, {
    data: { email, password: "test123456" },
  });
  const userData = await expectOk(loginResp, "seed:login");

  // Inject auth into browser (no UI login!)
  await injectAuth(page, userData.token, {
    email,
    first_name: prefix.charAt(0).toUpperCase() + prefix.slice(1),
    last_name: `Test${timestamp}`,
    role: "syndic",
  });

  return {
    token: userData.token,
    adminToken,
    orgId: org.id,
    email,
    userId: userData.user?.id || userData.id || userData.user_id || "",
  };
}

/**
 * Resolve an `acp_id` for the given organization.
 * Lookups the first ACP attached to `orgId` ; creates one on demand if none.
 * Post-#602 helper : tests that used to POST `/buildings { organization_id }`
 * must now POST `/buildings { acp_id }` — call this first to obtain the id.
 */
export async function ensureAcp(
  page: Page,
  orgId: string,
  adminToken: string,
  prefix: string = "test",
): Promise<string> {
  const listResp = await page.request.get(`${API_BASE}/acps`, {
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  if (listResp.ok()) {
    const acps = (await listResp.json()) as Array<{
      id: string;
      organization_id?: string | null;
    }>;
    const existing = acps.find((a) => a.organization_id === orgId);
    if (existing) {
      return existing.id;
    }
  }

  const timestamp = Date.now();
  const createResp = await page.request.post(`${API_BASE}/acps`, {
    data: {
      organization_id: orgId,
      name: `${prefix} ACP ${timestamp}`,
      address_street: `${timestamp} Rue Test`,
      address_postal_code: "1000",
      address_city: "Brussels",
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  if (!createResp.ok()) {
    const body = await createResp.text();
    throw new Error(
      `ensureAcp: POST /acps failed ${createResp.status()} : ${body}`,
    );
  }
  const acp = await expectOk(createResp, "seed:create");
  return acp.id;
}

/**
 * Login as syndic + create a building.
 * Post-#602 : creates an ACP first (buildings.acp_id required, FK to acps).
 */
/**
 * Seed `totalUnits` units on `buildingId` whose quotas sum exactly to
 * `quotaSum` (default 1000 = backend default `total_tantiemes`). Makes the
 * building **conformant** per `admin-publishes-conform-buildings` :
 *   count(units) == total_units  &&  SUM(quota) == total_tantiemes
 *
 * Required since Track H Story H2 (`validate-before-compute`) : any
 * operational computation (expenses, charges, états datés, call-for-funds)
 * is now blocked with HTTP 422 BUILDING_NOT_CONFORMANT on a non-conformant
 * building. Rounding error (if any) is balanced on the last unit so the sum
 * is exact.
 */
export async function seedConformantUnits(
  page: Page,
  adminToken: string,
  acpId: string,
  buildingId: string,
  totalUnits: number,
  quotaSum: number = 1000,
): Promise<string[]> {
  const baseQuota = Math.floor((quotaSum / totalUnits) * 100) / 100;
  const lastQuota =
    Math.round((quotaSum - baseQuota * (totalUnits - 1)) * 100) / 100;

  const unitIds: string[] = [];
  for (let i = 0; i < totalUnits; i++) {
    const quota = i === totalUnits - 1 ? lastQuota : baseQuota;
    const unitResp = await page.request.post(`${API_BASE}/units`, {
      data: {
        acp_id: acpId,
        building_id: buildingId,
        unit_number: `${i + 1}A`,
        floor: Math.floor(i / 2),
        surface_area: 60 + i * 5,
        unit_type: "Apartment",
        quota,
      },
      headers: { Authorization: `Bearer ${adminToken}` },
    });
    // Verifier CHAQUE creation.
    //
    // Sans ce controle, un echec transitoire sur un seul lot passait
    // inapercu : `unitIds` recevait `undefined`, l'immeuble restait NON
    // CONFORME (somme des quotites != total_tantiemes), et le defaut
    // ressortait bien plus loin sous la forme d'un 422 au calcul de
    // repartition — un message qui ne dit rien de la vraie cause.
    //
    // C'est exactement ce qui faisait echouer `ChargeDistribution` en
    // campagne alors qu'il passe seul : le produit refusait a juste titre de
    // calculer sur un immeuble que le helper avait laisse incomplet.
    if (unitResp.status() !== 201) {
      throw new Error(
        `seedConformantUnits: lot ${i + 1}/${totalUnits} (quota ${quota}) ` +
          `refuse en HTTP ${unitResp.status()} — ` +
          `${(await unitResp.text()).slice(0, 160)}`,
      );
    }
    const unit = await expectOk(unitResp, "seed:unit");
    unitIds.push(unit.id);
  }
  return unitIds;
}

export async function loginAsSyndicWithBuilding(
  page: Page,
  prefix: string = "test",
  opts: {
    totalUnits?: number;
    totalTantiemes?: number;
    seedUnits?: boolean;
  } = {},
): Promise<SyndicContext> {
  // `totalTantiemes` = base de l'acte de base de la copropriété
  // (1000 millièmes par défaut, 10000 fréquent pour lots fractionnés
  // finement). La conformité exige SUM(quota) == total_tantiemes, donc on
  // l'explicite ici plutôt que de dépendre du défaut backend — cf. mémoire
  // `quota-basis-acte-de-base`.
  const { totalUnits = 12, totalTantiemes = 1000, seedUnits = true } = opts;
  const auth = await loginAsSyndic(page, prefix);
  const timestamp = Date.now();

  // Create ACP first (buildings.acp_id is required FK post-#602 migration)
  const acpId = await ensureAcp(page, auth.orgId, auth.adminToken, prefix);

  const buildingResp = await page.request.post(`${API_BASE}/buildings`, {
    data: {
      name: `${prefix} Building ${timestamp}`,
      address: `${timestamp} Rue Test`,
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      total_units: totalUnits,
      total_tantiemes: totalTantiemes,
      construction_year: 2010,
      acp_id: acpId,
    },
    headers: { Authorization: `Bearer ${auth.adminToken}` },
  });
  const building = await expectOk(buildingResp, "seed:building");

  // Track H Story H2 — seed conformant units by default so operational
  // computations (expenses/charges/états datés) are not blocked with 422.
  // Units sum exactly to total_tantiemes (the acte de base).
  if (seedUnits) {
    await seedConformantUnits(
      page,
      auth.adminToken,
      acpId,
      building.id,
      totalUnits,
      totalTantiemes,
    );
  }

  return { ...auth, buildingId: building.id, acpId };
}

/**
 * Login as syndic + create building + unit.
 */
export async function loginAsSyndicWithUnit(
  page: Page,
  prefix: string = "test",
): Promise<SyndicWithUnitContext> {
  // Building total_units=1 + 1 unit quota 1000 = conformant
  // (count(units)==1==total_units, SUM(quota)==1000==total_tantiemes).
  // seedUnits:false so we add exactly the single unit we return below.
  const ctx = await loginAsSyndicWithBuilding(page, prefix, {
    totalUnits: 1,
    totalTantiemes: 1000,
    seedUnits: false,
  });
  const acpId = await ensureAcp(page, ctx.orgId, ctx.adminToken, prefix);

  const unitResp = await page.request.post(`${API_BASE}/units`, {
    data: {
      acp_id: acpId,
      building_id: ctx.buildingId,
      unit_number: "1A",
      floor: 1,
      surface_area: 85.0,
      unit_type: "Apartment",
      quota: 1000.0,
    },
    headers: { Authorization: `Bearer ${ctx.adminToken}` },
  });
  const unit = await expectOk(unitResp, "seed:unit");

  return { ...ctx, unitId: unit.id };
}

/**
 * Login as syndic + create building + meeting.
 */
export async function loginAsSyndicWithMeeting(
  page: Page,
  prefix: string = "test",
): Promise<SyndicWithMeetingContext> {
  const ctx = await loginAsSyndicWithBuilding(page, prefix);

  const meetingDate = new Date();
  meetingDate.setDate(meetingDate.getDate() + 30);

  const meetingResp = await page.request.post(`${API_BASE}/meetings`, {
    data: {
      building_id: ctx.buildingId,
      organization_id: ctx.orgId,
      title: `AG ${Date.now()}`,
      scheduled_date: meetingDate.toISOString(),
      meeting_type: "Ordinary",
      location: "Salle communale",
      is_second_convocation: true,
    },
    headers: { Authorization: `Bearer ${ctx.token}` },
  });
  const meeting = await expectOk(meetingResp, "seed:meeting");

  // Un point d'ordre du jour, sans quoi aucune résolution de cette assemblée
  // ne sera votable.
  //
  // Art. 3.87 § 2 CC annule une décision portant sur un point absent de
  // l'ordre du jour, et `cast_vote` la refuse depuis #840. Le semis créait des
  // assemblées à l'ordre du jour VIDE : toute recette qui y votait exerçait le
  // cas que l'article annule.
  const pointResp = await page.request.post(
    `${API_BASE}/meetings/${meeting.id}/agenda`,
    {
      data: { item: "Approbation des comptes" },
      headers: { Authorization: `Bearer ${ctx.token}` },
    },
  );
  await expectOk(pointResp, "seed:agenda");

  return { ...ctx, meetingId: meeting.id };
}

/**
 * Login as syndic + create building + expense.
 */
export async function loginAsSyndicWithExpense(
  page: Page,
  prefix: string = "test",
): Promise<SyndicWithExpenseContext> {
  const ctx = await loginAsSyndicWithBuilding(page, prefix);

  const expenseResp = await page.request.post(`${API_BASE}/expenses`, {
    data: {
      building_id: ctx.buildingId,
      category: "Maintenance",
      description: `Test expense ${Date.now()}`,
      amount: 500.0,
      expense_date: new Date().toISOString(),
    },
    headers: { Authorization: `Bearer ${ctx.token}` },
  });
  const expense = await expectOk(expenseResp, "seed:expense");

  return { ...ctx, expenseId: expense.id };
}

/**
 * Login as syndic + create building + owner.
 */
export async function loginAsSyndicWithOwner(
  page: Page,
  prefix: string = "test",
): Promise<SyndicWithOwnerContext> {
  const ctx = await loginAsSyndicWithBuilding(page, prefix);
  const timestamp = Date.now();

  const ownerResp = await page.request.post(`${API_BASE}/owners`, {
    data: {
      organization_id: ctx.orgId,
      first_name: "Owner",
      last_name: `Test${timestamp}`,
      email: `owner-${timestamp}@test.com`,
      address: "1 Rue Test",
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
    },
    headers: { Authorization: `Bearer ${ctx.token}` },
  });
  const owner = await expectOk(ownerResp, "seed:owner");

  return { ...ctx, ownerId: owner.id };
}

/**
 * Create a building + an owner user account (role=owner) linked to an Owner record.
 * Returns both the syndic context and the owner's JWT token.
 * Use this when the API requires an Owner record linked to a user (e.g. shared objects).
 */
export async function loginAsSyndicWithLinkedOwner(
  page: Page,
  prefix: string = "test",
  opts: { totalUnits?: number } = {},
): Promise<OwnerContext> {
  const ctx = await loginAsSyndicWithBuilding(page, prefix, opts);
  const timestamp = Date.now();
  const ownerEmail = `owner-linked-${timestamp}@test.com`;

  // Ici on n'efface PAS les cookies, et c'est voulu.
  //
  // Ce helper enregistre un COMPTE de coproprietaire tout en continuant de
  // naviguer en tant que syndic. Le garde-fou de #769 joue donc en notre
  // faveur : l'enregistrement ne pose pas de session, et celle du syndic
  // survit. C'est exactement le cas d'usage que ce garde-fou protege — un
  // administrateur qui cree des comptes sans changer d'identite.
  const regResp = await page.request.post(`${API_BASE}/auth/register`, {
    data: {
      email: ownerEmail,
      password: "test123456",
      first_name: "Owner",
      last_name: `Linked${timestamp}`,
      role: "owner",
      organization_id: ctx.orgId,
    },
    headers: { Authorization: `Bearer ${ctx.adminToken}` },
  });
  const ownerUserData = await expectOk(regResp, "seed:reg");
  const ownerUserId =
    ownerUserData.user?.id || ownerUserData.id || ownerUserData.user_id || "";
  const ownerToken = ownerUserData.token;

  // Create owner record linked to the user account
  const ownerResp = await page.request.post(`${API_BASE}/owners`, {
    data: {
      organization_id: ctx.orgId,
      first_name: "Owner",
      last_name: `Linked${timestamp}`,
      email: ownerEmail,
      address: "1 Rue Test",
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      user_id: ownerUserId,
    },
    headers: { Authorization: `Bearer ${ctx.token}` },
  });
  const owner = await expectOk(ownerResp, "seed:owner");

  return {
    ...ctx,
    ownerId: owner.id,
    ownerToken,
    ownerEmail,
    ownerPassword: "test123456",
  };
}

/**
 * Login as admin (superadmin) — inject auth into browser.
 */
export async function loginAsAdmin(
  page: Page,
): Promise<{ token: string; adminToken: string }> {
  // NE PAS utiliser le jeton memorise ici.
  //
  // `adminLogin()` rend une CHAINE, reutilisable partout pour un en-tete
  // Authorization. Mais ouvrir une SESSION NAVIGATEUR demande autre chose :
  // le `Set-Cookie: koprogo_refresh` (HttpOnly, SameSite=Strict, scope
  // /api/v1/auth) que seule une vraie requete /auth/login depose dans le
  // pot a cookies DE CE CONTEXTE. Sans lui, `authStore.init()` ne peut pas
  // faire son silent-refresh, l'access token reste vide en memoire et le
  // RouteGuard renvoie sur /login?redirect=...
  //
  // Un cookie est lie au contexte, un bearer ne l'est pas : les deux
  // chemins ne se substituent pas l'un a l'autre. C'est exactement le
  // piege dans lequel la mutualisation du jeton m'a fait tomber
  // (11 echecs sur refonte-ux/fix-admin-buttons-acp, tous en redirection
  // vers /login alors que les tests visaient des boutons Svelte 5).
  //
  // ATTENTION — cette derniere phrase a cesse d'etre vraie le 2026-09-06.
  //
  // Elle disait : « `loginAsSyndic` n'a pas ce probleme : son POST
  // /auth/register passe par `page.request` et depose bien le cookie du syndic
  // dans le contexte. »
  //
  // Depuis #769, le serveur ne pose PAS de session quand l'appelant en a deja
  // une — et l'appelant en a une, puisque `adminLogin` vient de s'executer sur
  // le meme contexte. Le syndic n'obtenait donc plus son cookie, et les quatre
  // parcours les plus longs de la suite tombaient en 401 (#828).
  //
  // `loginAsSyndic` efface desormais le cookie de l'administrateur avant
  // d'enregistrer le syndic. Le commentaire est corrige ici plutot que retire :
  // une hypothese qui a ete fausse merite d'etre nommee, sans quoi quelqu'un la
  // reformulera.
  const token = await performAdminLogin(page);
  // Une connexion reelle vient d'avoir lieu : autant en faire profiter le
  // cache partage plutot que d'en consommer une de plus juste apres.
  primeAdminTokenCache(token);

  await injectAuth(page, token, {
    email: "admin@koprogo.com",
    first_name: "Admin",
    last_name: "KoproGo",
    role: "superadmin",
  });

  return { token, adminToken: token };
}

// ---------------------------------------------------------------------------
// Multi-role helpers (Story Tx.2 — refonte UX multi-role/ACP)
// ---------------------------------------------------------------------------
//
// These helpers expose a consistent signature for every business role used in
// the refonte UX. They follow the same pattern as `loginAsSyndic` /
// `loginAsOwner`-like helpers above: admin login → org create → register a
// scoped user with the target role → inject auth via localStorage (no UI
// login). Returns an `AuthContext` so call sites can chain API calls.
//
// Backend sub-role status (story 3.1):
//   - `accountant.encodeur` / `accountant.emetteur` / `cdc` / `commissaire` /
//     `warden` / `notary` / `lawyer` / `amo` are NOT yet first-class roles in
//     the backend `users.role` enum (only `syndic` / `owner` / `accountant` /
//     `contractor` / `superadmin` / `admin` exist today). Until story 3.1
//     lands the sub-role taxonomy in `domain/entities/user_role_assignment`,
//     we register users with the closest existing base role and tag the
//     intended sub-role through `first_name` / cached-user payload. The
//     helper signatures are stable so call sites won't break when story 3.1
//     swaps the role string.
// ---------------------------------------------------------------------------

/**
 * Register an extra user with an arbitrary role under the admin's default org.
 * Internal — used by the multi-role helpers below.
 */
async function registerScopedUser(
  page: Page,
  prefix: string,
  role: string,
): Promise<AuthContext> {
  const timestamp = Date.now();
  const email = `${prefix}-${timestamp}@example.com`;

  const adminToken = await adminLogin(page);

  const orgResp = await page.request.post(`${API_BASE}/organizations`, {
    data: {
      name: `${prefix} Org ${timestamp}`,
      slug: `${prefix}-${timestamp}`,
      contact_email: email,
      subscription_plan: "professional",
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  const org = await expectOk(orgResp, "seed:org");

  // Même raison que dans `loginAsSyndic` : le cookie de l'administrateur ferait
  // croire au serveur que l'appelant a déjà une session, et le compte créé
  // n'obtiendrait pas la sienne (#769, #828).
  await page.context().clearCookies();

  const regResp = await page.request.post(`${API_BASE}/auth/register`, {
    data: {
      email,
      password: process.env.PLAYWRIGHT_TEST_PASSWORD || "test123456",
      first_name: prefix.charAt(0).toUpperCase() + prefix.slice(1),
      last_name: `Test${timestamp}`,
      role,
      organization_id: org.id,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  await expectOk(regResp, "seed:reg");

  // Même raison que dans `loginAsSyndic` : créé par l'administrateur, le
  // compte n'a pas de session (#769) ; la connexion lui donne la sienne.
  const loginResp = await page.request.post(`${API_BASE}/auth/login`, {
    data: {
      email,
      password: process.env.PLAYWRIGHT_TEST_PASSWORD || "test123456",
    },
  });
  const userData = await expectOk(loginResp, "seed:login");

  await injectAuth(page, userData.token, {
    email,
    first_name: prefix.charAt(0).toUpperCase() + prefix.slice(1),
    last_name: `Test${timestamp}`,
    role,
  });

  return {
    token: userData.token,
    adminToken,
    orgId: org.id,
    email,
    userId: userData.user?.id || userData.id || userData.user_id || "",
  };
}

/**
 * Login as a Contractor authenticated through a magic-link token.
 *
 * Story 3.2 will introduce `POST /magic-links` issuing a short-lived JWT
 * scoped to a `subjectUserId` + `scope` (e.g. a single building or quote).
 * Today the endpoint does not exist yet, so this helper:
 *   1. navigates to `/c/<token>` (the planned magic-link landing route),
 *   2. lets the frontend exchange the token for an access token (cookie),
 *   3. then waits for `networkidle` so the redirected dashboard is ready.
 *
 * @param page  Playwright Page in the browser context
 * @param token Magic-link token (UUID/JWT), see `issueMagicLink` in
 *              `helpers/magic-link.ts`
 *
 * NB: Never log `token` — it grants access.
 */
export async function loginAsContractorMagicLink(
  page: Page,
  token: string,
): Promise<void> {
  // TODO: replace with `/magic-links/exchange` API call when story 3.2 lands.
  if (!token) {
    throw new Error("loginAsContractorMagicLink: empty token");
  }
  await page.goto(`/c/${encodeURIComponent(token)}`, {
    waitUntil: "networkidle",
  });
}

/**
 * Login as Accountant — sub-role `encodeur` (data entry only, no posting).
 * TODO: replace base "accountant" with "accountant.encodeur" when story 3.1
 *       lands the sub-role taxonomy.
 */
export async function loginAsAccountantEncodeur(
  page: Page,
  prefix: string = "accountant-encodeur",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "accountant");
}

/**
 * Login as Accountant — sub-role `emetteur` (validates + posts journal entries).
 * TODO: replace base "accountant" with "accountant.emetteur" when story 3.1
 *       lands the sub-role taxonomy.
 */
export async function loginAsAccountantEmetteur(
  page: Page,
  prefix: string = "accountant-emetteur",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "accountant");
}

/**
 * Comptable émetteur, AVEC un immeuble et son ACP.
 *
 * ── Pourquoi ce helper existe ─────────────────────────────────────────────
 *
 * Les écrans comptables lisent le périmètre d'immeuble, et le frontend est une
 * application Astro MULTI-PAGE : le `$state` de module du store repart à zéro à
 * chaque navigation. Naviguer directement vers `/journal-entries` donnait donc
 * un périmètre nul, et l'écran affichait à juste titre « sélectionnez un
 * immeuble » — le formulaire et la liste n'existaient pas.
 *
 * Le serveur refuse pour la même raison une écriture manuelle sans immeuble :
 * une pièce comptable qui ne désigne pas sa copropriété n'est imputable à
 * personne (#770). Les deux refus sont justes ; ce qui manquait, c'était un
 * immeuble à désigner.
 *
 * Naviguez ensuite avec `?buildingId=${buildingId}` : le store réhydrate
 * depuis l'URL en faisant VALIDER l'immeuble par le serveur (#841).
 */
export async function loginAsAccountantAvecImmeuble(
  page: Page,
  prefix: string = "accountant-immeuble",
): Promise<AuthContext & { buildingId: string; acpId: string }> {
  const ctx = await registerScopedUser(page, prefix, "accountant");
  const timestamp = Date.now();
  const acpId = await ensureAcp(page, ctx.orgId, ctx.adminToken, prefix);

  const buildingResp = await page.request.post(`${API_BASE}/buildings`, {
    data: {
      name: `${prefix} Building ${timestamp}`,
      address: `${timestamp} Rue Test`,
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      total_units: 4,
      total_tantiemes: 1000,
      construction_year: 2010,
      acp_id: acpId,
    },
    headers: { Authorization: `Bearer ${ctx.adminToken}` },
  });
  const building = await expectOk(buildingResp, "seed:building");

  return { ...ctx, buildingId: building.id, acpId };
}

/**
 * Login as a member of the Conseil de copropriété (CdC).
 * TODO: replace "owner" with "cdc" when story 3.1 lands; today CdC members
 *       are owners with an elected mandate, which is the closest analogue.
 */
export async function loginAsCdC(
  page: Page,
  prefix: string = "cdc",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "owner");
}

/**
 * Login as the Commissaire aux comptes (audits accountant emetteur output).
 * TODO: replace "owner" with "commissaire" when story 3.1 lands. Commissaire
 *       is typically a co-owner with a specific mandate, so "owner" is the
 *       closest base role today.
 */
export async function loginAsCommissaire(
  page: Page,
  prefix: string = "commissaire",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "owner");
}

/**
 * Login as a Notary (mandataire — read-only legal access scope).
 * TODO: replace "syndic" with "notary" when story 3.1 lands. Until then we
 *       reuse syndic as the closest analogue (manages legal documents).
 */
export async function loginAsNotary(
  page: Page,
  prefix: string = "notary",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "syndic");
}

/**
 * Login as a Lawyer (mandataire — litigation scope).
 * TODO: replace "syndic" with "lawyer" when story 3.1 lands.
 */
export async function loginAsLawyer(
  page: Page,
  prefix: string = "lawyer",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "syndic");
}

/**
 * Login as an AMO (Assistance à Maîtrise d'Ouvrage — project management).
 * TODO: replace "syndic" with "amo" when story 3.1 lands.
 */
export async function loginAsAMO(
  page: Page,
  prefix: string = "amo",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "syndic");
}

/**
 * Login as a Warden (gardien — on-site staff, ticket triage only).
 * TODO: replace "contractor" with "warden" when story 3.1 lands. Contractor
 *       is the closest base role: external/limited-scope user.
 */
export async function loginAsWarden(
  page: Page,
  prefix: string = "warden",
): Promise<AuthContext> {
  return registerScopedUser(page, prefix, "contractor");
}

// ---------------------------------------------------------------------------
// Connexion par le FORMULAIRE, avec reprise sur rate limit
// ---------------------------------------------------------------------------
//
// Certains parcours doivent passer par l'UI : ils verifient le redirect par
// role, la banniere de contexte, ou tout simplement que le formulaire marche.
// Ils ne peuvent donc pas utiliser `injectAuth`.
//
// Mais chaque soumission declenche un `/api/v1/auth/login`, plafonne a
// 5/minute par IP source chez Traefik en production (`koprogo-login-ratelimit`,
// average=5 period=1m burst=10). Une suite qui se connecte a chaque test
// depasse ce seuil : le back rend 429, le front reste sur /login, et
// `waitForURL` expire au bout de 15 s sur une navigation qui n'aura jamais
// lieu. Le symptome ne dit rien du rate limit — d'ou le temps qu'il a fallu
// pour l'identifier.
//
// On ne peut pas lire le statut HTTP depuis le formulaire : on traite donc le
// timeout comme un signal de throttling probable et on retente apres une
// attente alignee sur la fenetre du middleware.

/** Connexion par le formulaire, avec 2 reprises espacees sur echec. */
export async function uiLoginWithRetry(
  page: Page,
  email: string,
  password: string,
  urlPattern: RegExp = /\/(admin|syndic|owner|accountant)/,
  timeoutMs = 15_000,
): Promise<void> {
  const MAX_TRIES = 3;
  let lastErr: unknown;

  for (let attempt = 1; attempt <= MAX_TRIES; attempt++) {
    try {
      await page.goto("/login", { waitUntil: "networkidle" });
      // Le voile de `RouteGuard` couvre le bouton pendant qu'il vérifie les
      // accès. Sans cette attente, le clic est intercepté et rejoué trente
      // secondes avant d'abandonner — trois fois, soit une minute et demie
      // perdue par connexion. Les reprises le MASQUAIENT plus qu'elles ne le
      // réparaient. Mesuré le 2026-09-18 sur le premier run de `vitrine.yml`,
      // où les cinq parcours ont échoué dessus (#873).
      await attendreFinDuGardeDeRoute(page);
      await page.getByTestId("login-email").fill(email);
      await page.getByTestId("login-password").fill(password);
      await page.getByTestId("login-submit").click();
      await page.waitForURL(urlPattern, { timeout: timeoutMs });
      await page.waitForLoadState("networkidle");
      return;
    } catch (err) {
      lastErr = err;
      if (attempt === MAX_TRIES) break;

      // ETENDRE LE BUDGET DU TEST AVANT D'ATTENDRE.
      //
      // Sans cela, la reprise se retourne contre nous : le delai par defaut
      // d'un test Playwright est de 30 s, et une seule attente de 20 s le
      // consomme presque entierement. Le test expirait alors sur un
      // « Test timeout of 30000ms exceeded » qui ne dit rien du rate limit —
      // j'ai introduit ce defaut en ajoutant la reprise, et il a fait
      // echouer OwnerDashboard, role-delegation et technical-spec-flow.
      //
      // Une reprise ne vaut que si le test a le temps de la voir aboutir.
      test.setTimeout(90_000 + 40_000 * attempt);

      // Fenetre Traefik : 1 minute. Une attente courte d'abord : le seau se
      // recharge en continu (5 jetons/minute), quelques secondes suffisent
      // souvent, et on ne paie la longue attente qu'en cas d'echec repete.
      await new Promise((r) => setTimeout(r, 8_000 * attempt));
    }
  }

  // Le message dit ce qu'on a OBSERVE, pas ce qu'on suppose.
  //
  // Il annoncait « rate limit /auth/login probable ». C'etait une conjecture,
  // et elle a tenu lieu d'explication pendant des semaines. La trace du run
  // 34377060293 la dement : les quatre `POST /auth/login` ont rendu 200. La
  // connexion REUSSISSAIT ; c'est l'URL attendue qui ne venait jamais, parce
  // qu'un notaire n'a pas de tableau de bord et atterrit sur `/`
  // (`guards.ts:129` — « seuls quatre roles ont un tableau de bord a eux »).
  //
  // Une aide qui nomme une cause qu'elle n'a pas mesuree envoie chaque
  // lecteur au mauvais endroit. On donne donc l'URL finale, qui suffit a
  // trancher.
  const urlFinale = page.url();
  throw new Error(
    `uiLoginWithRetry: echec apres ${MAX_TRIES} tentatives pour ${email}.\n` +
      `URL au moment de l'echec : ${urlFinale}\n` +
      `Motif attendu : ${urlPattern}\n` +
      `Si la connexion a reussi mais que l'URL ne correspond pas, c'est le ` +
      `MOTIF qu'il faut corriger, pas la connexion.\n` +
      `${String(lastErr).slice(0, 200)}`,
  );
}

/**
 * Provisionne les comptes d'un parcours de référence — SANS ouvrir de session.
 *
 * ── Pourquoi ce helper n'est pas `loginAsSyndicWithLinkedOwner` ───────────
 *
 * Les vingt helpers ci-dessus font DEUX choses en une : ils créent un monde
 * *et* ils ouvrent une session dans le navigateur, par `injectAuth`. Pour les
 * specs c'est exactement ce qu'il faut — la connexion n'est pas leur sujet et
 * la sauter économise cinq secondes.
 *
 * Un parcours de référence est le cas contraire : **la connexion EST le
 * sujet**. La vitrine doit montrer le syndic qui entre, puis se retirer, puis
 * le copropriétaire qui entre à son tour. Une session déjà posée ne se
 * contente pas d'être inutile ici, elle empêche le parcours : `injectAuth`
 * passe par `page.addInitScript`, qui rejoue `koprogo_user` à CHAQUE
 * document du contexte et survit donc à un `clearCookies`. Le parcours
 * filmerait un utilisateur qu'il n'a pas connecté.
 *
 * D'où la séparation : ici on crée, on ne connecte pas. Le contexte est rendu
 * anonyme avant de rendre la main, et c'est le parcours qui ouvre chaque
 * session par l'interface — donc devant la caméra.
 *
 * ── Ce que ce helper remplace ─────────────────────────────────────────────
 *
 * Le parcours lisait ses identifiants dans le `TestWorld` de
 * `global-setup.ts`. Or **rien ne câble ce global-setup** : `playwright.config.ts`
 * ne déclare aucun `globalSetup`, et le fichier `.test-world.json` n'est donc
 * jamais écrit. Les 307 autres specs ne s'en apercevaient pas — aucune ne
 * l'appelle, toutes construisent leur monde elles-mêmes. Le parcours était le
 * premier, et il échouait sur « TestWorld not found » en CI (#876).
 */
export async function provisionneComptesDuParcours(
  page: Page,
  prefix: string = "vitrine",
): Promise<{
  syndic: { email: string; motDePasse: string };
  coproprietaire: { email: string; motDePasse: string };
}> {
  const horodatage = Date.now();
  // Le même mot de passe que les helpers voisins : ces comptes sont jetables
  // et vivent le temps d'une campagne.
  const motDePasse = "test123456";
  const emailSyndic = `${prefix}-syndic-${horodatage}@example.com`;
  const emailCoproprietaire = `${prefix}-owner-${horodatage}@example.com`;

  const adminToken = await adminLogin(page);

  const orgResp = await page.request.post(`${API_BASE}/organizations`, {
    data: {
      name: `${prefix} Org ${horodatage}`,
      slug: `${prefix}-${horodatage}`,
      contact_email: emailSyndic,
      subscription_plan: "professional",
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  const org = await expectOk(orgResp, "seed:org");

  const acpId = await ensureAcp(page, org.id, adminToken, prefix);

  const buildingResp = await page.request.post(`${API_BASE}/buildings`, {
    data: {
      name: `${prefix} Immeuble ${horodatage}`,
      address: `${horodatage} Rue Test`,
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      total_units: 12,
      total_tantiemes: 1000,
      construction_year: 2010,
      acp_id: acpId,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  const building = await expectOk(buildingResp, "seed:building");

  // Des lots conformes à l'acte de base : sans eux, tout calcul de charges
  // rend 422 et le tableau de bord du syndic s'ouvre sur une erreur.
  await seedConformantUnits(page, adminToken, acpId, building.id, 12, 1000);

  const syndicResp = await page.request.post(`${API_BASE}/auth/register`, {
    data: {
      email: emailSyndic,
      password: motDePasse,
      first_name: "Sophie",
      last_name: "Syndic",
      role: "syndic",
      organization_id: org.id,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  await expectOk(syndicResp, "seed:syndic");

  const coproResp = await page.request.post(`${API_BASE}/auth/register`, {
    data: {
      email: emailCoproprietaire,
      password: motDePasse,
      first_name: "Carine",
      last_name: "Copropriétaire",
      role: "owner",
      organization_id: org.id,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  const coproUser = await expectOk(coproResp, "seed:copro");
  const coproUserId =
    coproUser.user?.id || coproUser.id || coproUser.user_id || "";

  // La fiche de copropriétaire, liée au compte : sans elle, `/owner` n'a
  // aucun lot à montrer et le parcours démontrerait un écran vide.
  const ficheResp = await page.request.post(`${API_BASE}/owners`, {
    data: {
      organization_id: org.id,
      first_name: "Carine",
      last_name: "Copropriétaire",
      email: emailCoproprietaire,
      address: "1 Rue Test",
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      user_id: coproUserId,
    },
    headers: { Authorization: `Bearer ${adminToken}` },
  });
  await expectOk(ficheResp, "seed:fiche-coproprietaire");

  // Le contexte redevient anonyme : la première image du parcours doit être
  // celle d'un visiteur non connecté, sans quoi la bascule d'acteur qu'il
  // démontre ne serait qu'une affirmation.
  await page.context().clearCookies();

  return {
    syndic: { email: emailSyndic, motDePasse },
    coproprietaire: { email: emailCoproprietaire, motDePasse },
  };
}

/**
 * Rattache un compte de copropriétaire à un lot — et pourquoi ça ne va pas
 * de soi.
 *
 * ── Ce que `seedConformantUnits` ne fait pas ──────────────────────────────
 *
 * Il bâtit : des lots dont les quotités somment à l'acte de base. Il ne
 * peuple pas — aucun `unit_owners` n'existe après son passage, et l'immeuble
 * reste vide au sens du produit.
 *
 * Deux conséquences mesurées contre la recette le 2026-09-20, sur deux
 * parcours filmés distincts :
 *
 *   - `POST /polls` rend `400 {"error":"Total eligible voters must be
 *     positive"}`. `poll_use_cases.rs:92` dérive le corps électoral des
 *     `unit_owners` ACTIFS, et `Poll::new` refuse un total nul. Règle juste :
 *     on ne consulte pas une copropriété sans copropriétaires.
 *
 *   - `/notices` affiche « Aucun immeuble trouvé » à un copropriétaire. Le
 *     sélecteur d'immeuble d'une page ne liste que les immeubles où le compte
 *     a un lot ; sans rattachement, le produit lui répond correctement qu'il
 *     n'est chez lui nulle part.
 *
 * Aucun des deux n'est un défaut. Les deux sont des amorçages incomplets, et
 * le même : un compte `owner` n'est pas un copropriétaire tant qu'il ne
 * possède rien.
 *
 * ── Pourquoi ici, et pas dans chaque parcours ─────────────────────────────
 *
 * Deux parcours l'ont redécouvert le même jour, chacun par un symptôme
 * différent. Le troisième le redécouvrirait par un troisième. Une correction
 * recopiée n'a pas de lieu où être corrigée — c'est l'argument de
 * `adresses.ts`, et il vaut ici aussi.
 *
 * @param lotIndex quel lot de l'immeuble attribuer. Par défaut le premier.
 * @returns l'identifiant de la FICHE de copropriétaire (≠ celui du compte).
 */
export async function rattacherLeCoproprietaire(
  page: Page,
  adminToken: string,
  params: {
    orgId: string;
    buildingId: string;
    /** L'identifiant du COMPTE, rendu par `POST /auth/register`. */
    userId: string;
    email: string;
    firstName: string;
    lastName: string;
    lotIndex?: number;
  },
): Promise<string> {
  const entete = { Authorization: `Bearer ${adminToken}` };

  const lotsResp = await page.request.get(
    `${API_BASE}/buildings/${params.buildingId}/units`,
    { headers: entete },
  );
  const lots = await expectOk<Array<{ id: string }>>(
    lotsResp,
    "rattachement:lots",
  );
  const lot = lots[params.lotIndex ?? 0];
  if (!lot) {
    throw new Error(
      `L'immeuble ${params.buildingId} n'a pas de lot n°${
        (params.lotIndex ?? 0) + 1
      } (${lots.length} au total). Appelez seedConformantUnits d'abord : ` +
        "sans lot, il n'y a rien à rattacher, et le compte restera un " +
        "copropriétaire qui ne possède rien.",
    );
  }

  const ficheResp = await page.request.post(`${API_BASE}/owners`, {
    data: {
      organization_id: params.orgId,
      first_name: params.firstName,
      last_name: params.lastName,
      email: params.email,
      address: "1 Rue Test",
      city: "Brussels",
      postal_code: "1000",
      country: "Belgium",
      user_id: params.userId,
    },
    headers: entete,
  });
  const fiche = await expectOk<{ id: string }>(
    ficheResp,
    "rattachement:fiche-coproprietaire",
  );

  const lienResp = await page.request.post(
    `${API_BASE}/units/${lot.id}/owners`,
    {
      data: {
        owner_id: fiche.id,
        ownership_percentage: 1,
        is_primary_contact: true,
      },
      headers: entete,
    },
  );
  await expectOk(lienResp, "rattachement:lien-lot-proprietaire");

  return fiche.id;
}
