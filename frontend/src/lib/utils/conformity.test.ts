// Track H Story H1 — Vitest 4-cat `conformity.ts` (utils).
//
// @happy   isConformityError() reconnaît un body 422 BUILDING_NOT_CONFORMANT
//          direct, wrappé dans Error.body, ou dans Error.response.data.
//          buildConformityStatus() assemble correctement ConformityStatus.
//          formatDecimalFRBE() remplace . par , sans parseFloat.
// @edge    extractConformityPayload() supporte 3 formes de wrapper.
//          quota_basis 10000 (acte de base ≠ 1000) bug fix preserved.
// @security pas de leak d'info dans le toast (pas d'user_id / org_id).
// @negative err === null / undefined / string / objet inconnu → false.
//           type guard ne throw jamais.

import { describe, it, expect, vi, beforeEach } from "vitest";
import {
  isConformityError,
  extractConformityPayload,
  formatDecimalFRBE,
  buildConformityStatus,
  showConformityToast,
} from "./conformity";
import { toast } from "../../stores/toast";
import en from "../../locales/en.json";

const VALID_BODY = {
  error: "L'immeuble n'est pas conforme à son acte de base",
  kind: "building_not_conformant" as const,
  details: {
    code: "BUILDING_NOT_CONFORMANT" as const,
    building_id: "11111111-2222-3333-4444-555555555555",
    units_delta: 1,
    quota_delta: "2.5",
    quota_basis: 1000,
  },
};

describe("conformity utils — 4-cat (Track H Story H1)", () => {
  // ----------------------------------------------------------------------
  // @happy — chemin nominal
  // ----------------------------------------------------------------------

  // Track H Story H5 — le constat au niveau COPROPRIÉTÉ.
  //
  // Ces trois tests seraient passés au vert AVANT la correction s'ils
  // n'avaient vérifié que la variante immeuble. Ils échouent sans elle, ce
  // qui est exactement leur raison d'être : le frontend ne reconnaissait que
  // `building_not_conformant`, et un refus au niveau ACP passait donc sans
  // toast ni bannière — un 422 nu pour l'utilisateur (#942).
  const CORPS_ACP = {
    error: "La copropriété n'est pas conforme à son acte de base",
    kind: "acp_not_conformant",
    details: {
      code: "ACP_NOT_CONFORMANT",
      acp_id: "3342dcfc-1872-4239-a63b-3c37612cfdfd",
      units_delta: 4,
      quota_delta: "1000",
      quota_basis: 1000,
    },
  };

  it("@happy isConformityError reconnaît AUSSI le constat au niveau ACP", () => {
    expect(isConformityError(CORPS_ACP)).toBe(true);
  });

  it("@happy extractConformityPayload rend le payload ACP", () => {
    const payload = extractConformityPayload(CORPS_ACP);
    expect(payload?.code).toBe("ACP_NOT_CONFORMANT");
    expect(payload?.units_delta).toBe(4);
    expect(payload?.quota_basis).toBe(1000);
  });

  it("@happy le toast nomme la copropriété quand c'est elle qui est en cause", () => {
    // L'écart se juge sur l'ACP (ADR-0010) : accuser « l'immeuble » enverrait
    // corriger le mauvais bloc d'une copropriété qui en compte plusieurs.
    const erreur = vi.spyOn(toast, "error").mockReturnValue(1);
    showConformityToast(CORPS_ACP);
    showConformityToast(VALID_BODY);
    const [acp, immeuble] = erreur.mock.calls.map(([texte]) => String(texte));
    expect(acp).toContain(en.conformity.toast_title_acp);
    expect(immeuble).toContain(en.conformity.toast_title);
    erreur.mockRestore();
  });

  it("@negative un kind ACP avec un code IMMEUBLE n'est pas reconnu", () => {
    // Les deux vont par paire. Accepter un croisement laisserait passer un
    // corps malformé, et le toast lirait des champs absents.
    expect(
      isConformityError({
        ...CORPS_ACP,
        details: { ...CORPS_ACP.details, code: "BUILDING_NOT_CONFORMANT" },
      }),
    ).toBe(false);
  });

  it("@happy isConformityError reconnaît un body 422 direct", () => {
    expect(isConformityError(VALID_BODY)).toBe(true);
  });

  it("@happy isConformityError reconnaît un wrapper Error.body", () => {
    expect(isConformityError({ body: VALID_BODY })).toBe(true);
  });

  it("@happy isConformityError reconnaît un wrapper axios Error.response.data", () => {
    expect(isConformityError({ response: { data: VALID_BODY } })).toBe(true);
  });

  it("@happy extractConformityPayload retourne le payload narratif", () => {
    const payload = extractConformityPayload(VALID_BODY);
    expect(payload).not.toBeNull();
    expect(payload?.code).toBe("BUILDING_NOT_CONFORMANT");
    expect(payload?.units_delta).toBe(1);
    expect(payload?.quota_delta).toBe("2.5");
    expect(payload?.quota_basis).toBe(1000);
  });

  it("@happy buildConformityStatus calcule units_delta = total - count", () => {
    const status = buildConformityStatus({
      is_conformant: false,
      total_units: 10,
      units_count: 9,
      total_tantiemes: 1000,
      quota_delta: "2.5",
    });
    expect(status).toEqual({
      is_conformant: false,
      units_delta: 1,
      quota_delta: "2.5",
      quota_basis: 1000,
    });
  });

  it("@happy formatDecimalFRBE remplace . par , (sans parseFloat)", () => {
    expect(formatDecimalFRBE("2.5")).toBe("2,5");
    expect(formatDecimalFRBE("0")).toBe("0");
    expect(formatDecimalFRBE("1000")).toBe("1000");
    expect(formatDecimalFRBE("-25.5")).toBe("-25,5");
    expect(formatDecimalFRBE("+25.5")).toBe("25,5"); // leading + stripped
  });

  // ----------------------------------------------------------------------
  // @edge — basis 10000 + form inconsistante
  // ----------------------------------------------------------------------

  it("@edge isConformityError sur quota_basis=10000 (bug fix Story H1)", () => {
    const body = {
      ...VALID_BODY,
      details: {
        ...VALID_BODY.details,
        quota_delta: "25",
        quota_basis: 10000,
      },
    };
    expect(isConformityError(body)).toBe(true);
    const payload = extractConformityPayload(body);
    expect(payload?.quota_basis).toBe(10000);
    expect(payload?.quota_delta).toBe("25");
  });

  it("@edge buildConformityStatus avec total_tantiemes=10000 propage quota_basis", () => {
    const status = buildConformityStatus({
      is_conformant: false,
      total_units: 182,
      units_count: 181,
      total_tantiemes: 10000,
      quota_delta: "25",
    });
    expect(status.quota_basis).toBe(10000);
    expect(status.units_delta).toBe(1);
  });

  it("@edge formatDecimalFRBE empty string → '—'", () => {
    expect(formatDecimalFRBE("")).toBe("—");
  });

  // ----------------------------------------------------------------------
  // @security — pas de leak
  // ----------------------------------------------------------------------

  it("@security showConformityToast n'expose pas user_id / org_id (AC-H1.s2)", async () => {
    const errorSpy = vi.spyOn(toast, "error").mockReturnValue(1);
    const result = showConformityToast(VALID_BODY);
    expect(result).toBe(true);
    expect(errorSpy).toHaveBeenCalledOnce();
    const message = String(errorSpy.mock.calls[0][0]).toLowerCase();
    expect(message).not.toContain("user_id");
    expect(message).not.toContain("org_id");
    expect(message).not.toContain("organization_id");
    expect(message).not.toContain("password");
    expect(message).not.toContain("token");
    errorSpy.mockRestore();
  });

  // ----------------------------------------------------------------------
  // @negative — robustesse type guard
  // ----------------------------------------------------------------------

  it("@negative isConformityError(null|undefined|string|number) → false", () => {
    expect(isConformityError(null)).toBe(false);
    expect(isConformityError(undefined)).toBe(false);
    expect(isConformityError("not an object")).toBe(false);
    expect(isConformityError(42)).toBe(false);
    expect(isConformityError([])).toBe(false);
  });

  it("@negative isConformityError sur 422 d'un autre type → false", () => {
    const other = {
      error: "Invalid",
      kind: "validation",
      details: { code: "OTHER_CODE" },
    };
    expect(isConformityError(other)).toBe(false);
  });

  it("@negative isConformityError sur 422 BUILDING_NOT_CONFORMANT mais kind manquant → false", () => {
    const malformed = {
      details: { code: "BUILDING_NOT_CONFORMANT" },
      // pas de `kind`
    };
    expect(isConformityError(malformed)).toBe(false);
  });

  it("@negative showConformityToast sur erreur générique → false (fallback)", () => {
    const errorSpy = vi.spyOn(toast, "error").mockReturnValue(1);
    const result = showConformityToast(new Error("Network error"));
    expect(result).toBe(false);
    expect(errorSpy).not.toHaveBeenCalled();
    errorSpy.mockRestore();
  });

  it("@negative extractConformityPayload sur objet vide → null", () => {
    expect(extractConformityPayload({} as Record<string, unknown>)).toBeNull();
  });
});

// ----------------------------------------------------------------------
// Tests d'initialisation i18n (nécessaire avant showConformityToast).
// On charge le module i18n une seule fois — svelte-i18n est setup côté
// `frontend/src/lib/i18n.ts` au chargement (cf. `setupI18n()` side-effect).
// ----------------------------------------------------------------------
beforeEach(() => {
  // s'assure que setupI18n a tourné (idempotent).
  // L'import dans `conformity.ts` indirectement load `i18n.ts`.
});

/**
 * Régression #782 — l'extracteur doit correspondre à une VRAIE erreur d'API.
 *
 * Les cas ci-dessus fabriquent l'objet d'erreur à la main. C'est ce qui a
 * laissé cette fonctionnalité morte pendant des mois : `apiFetch` levait une
 * `Error` NUE, sans `.details`, sans `.body`, sans `.response`. Aucun de ces
 * trois chemins ne pouvait aboutir en production, et le seul appelant réel
 * — `MeetingDetail.svelte` pour son équivalent AG — retombait toujours sur un
 * message générique.
 *
 * Ce test-ci passe l'erreur telle que `apiFetch` la lève désormais. Il est le
 * cas qui manquait.
 */
describe("isConformityError avec une ApiError réelle (#782)", () => {
  it("reconnaît le 422 tel que apiFetch le lève", async () => {
    const { ApiError } = await import("../api");
    const corps = {
      error: "L'immeuble n'est pas conforme à son acte de base",
      kind: "building_not_conformant",
      details: {
        code: "BUILDING_NOT_CONFORMANT",
        building_id: "914f219e-057a-4cb2-8619-ddf8b3ce2dae",
        units_delta: 2,
        quota_delta: "150.0000",
        quota_basis: 1000,
      },
    };
    const erreur = new ApiError(corps.error, 422, corps.details, corps);

    expect(isConformityError(erreur)).toBe(true);
    const charge = extractConformityPayload(erreur as any);
    expect(charge?.units_delta).toBe(2);
    expect(charge?.quota_basis).toBe(1000);
  });

  it("ignore une erreur d'API qui n'est pas une non-conformité", async () => {
    const { ApiError } = await import("../api");
    const erreur = new ApiError(
      "Invalid request body",
      400,
      "missing field `acp_id`",
      { error: "Invalid request body", details: "missing field `acp_id`" },
    );
    expect(isConformityError(erreur)).toBe(false);
  });
});
