import { describe, it, expect } from "vitest";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

/**
 * Cliquet : le frontend n'invente pas de routes que le serveur ne sert pas
 * (#779, #938).
 *
 * Un appel vers une route absente rend 404. Le composant affiche « aucune
 * donnée » ou reste en chargement, et aucun test ne distingue une liste vide
 * d'une route inexistante. Ces 404 en rafale ont aussi fait bannir des testeurs
 * par CrowdSec (#766).
 *
 * ── Ce qui est comparé ─────────────────────────────────────────────────────
 *
 * Chaque `api.get|post|put|patch|delete|download(…)` et chaque `apiEndpoint(…)` de
 * `src/`, composants et pages compris, contre les attributs de route du
 * serveur : le chemin, puis le verbe. Une URL rangée dans une variable est
 * suivie jusqu'à ses affectations dans le même fichier.
 *
 * ── Ce qui ne l'est pas ────────────────────────────────────────────────────
 *
 * Une URL reçue en paramètre ou calculée ailleurs. Ces appels sont comptés à
 * part (`ILLISIBLES`) : le relevé reste une borne inférieure, d'au plus ce
 * nombre. Les `fetch` sans `apiEndpoint` ne sont pas lus.
 *
 * La garde ne dit pas lequel des deux côtés a tort. Elle n'a pas de liste
 * d'exceptions, et n'en aura pas : on corrige l'appel ou la route.
 */

/**
 * Plafonds exacts : une correction les abaisse, dans le même commit.
 *
 * L'ancien détecteur en voyait 44, sous un plafond de 46. Il ne lisait que
 * `src/lib/api/`, s'arrêtait à la première accolade fermante, et ignorait le
 * verbe.
 */
const CHEMINS_SANS_ROUTE = 50;
const VERBES_SANS_ROUTE = 3;
const ILLISIBLES = 1;

const SOURCES = join(process.cwd(), "src");
const HANDLERS = join(
  process.cwd(),
  "../backend/src/infrastructure/web/handlers",
);

interface Appel {
  /** `null` quand l'URL est connue mais pas le verbe. */
  verbe: string | null;
  /** `null` quand l'URL n'est pas lisible dans le fichier. */
  chemin: string | null;
  ligne: number;
}

/** Passe les blancs et les commentaires. */
function sauter(source: string, i: number): number {
  const blanc = /(?:\s|\/\/[^\n]*|\/\*[\s\S]*?\*\/)*/y;
  blanc.lastIndex = i;
  return i + (blanc.exec(source)?.[0].length ?? 0);
}

/** Lit la chaîne ouverte en `i`. Chaque `${…}`, imbriqué ou non, devient `{x}`. */
function lireChaine(source: string, i: number): { texte: string; fin: number } {
  const guillemet = source[i];
  let texte = "";
  let j = i + 1;
  while (j < source.length && source[j] !== guillemet) {
    if (guillemet === "`" && source.startsWith("${", j)) {
      j = finDuBloc(source, j + 1, "{", "}");
      texte += "{x}";
    } else {
      if (source[j] === "\\") j++;
      texte += source[j++];
    }
  }
  return { texte, fin: j + 1 };
}

/** L'indice qui suit la fermeture du bloc ouvert en `i`. */
function finDuBloc(
  source: string,
  i: number,
  ouvre: string,
  ferme: string,
): number {
  let profondeur = 0;
  while (i < source.length) {
    if ("`\"'".includes(source[i])) {
      i = lireChaine(source, i).fin;
      continue;
    }
    if (source[i] === ouvre) profondeur++;
    // `=>` dans un type ne ferme pas un `<`.
    if (source[i] === ferme && source[i - 1] !== "=") profondeur--;
    i++;
    if (profondeur === 0) break;
  }
  return i;
}

/** La forme du chemin : sans requête, ni suffixe `${qs}` collé à un segment. */
const forme = (chemin: string) =>
  chemin
    .replace(/\{[^}]*\}/g, "{x}")
    .split("?")[0]
    .replace(/([^/])\{x\}$/, "$1");

/** Les chemins affectés à `nom` dans ce fichier. */
function affectations(source: string, nom: string): string[] {
  const chemins: string[] = [];
  const motif = new RegExp(`\\b${nom}\\s*(?::\\s*string\\s*)?=(?![=>])`, "g");
  for (const m of source.matchAll(motif)) {
    let i = m.index + m[0].length;
    while (i < source.length && source[i] !== ";") {
      if (!"`\"'".includes(source[i])) {
        i++;
        continue;
      }
      const { texte, fin } = lireChaine(source, i);
      if (texte.startsWith("/")) chemins.push(forme(texte));
      i = fin;
    }
  }
  return chemins;
}

function relever(source: string): Appel[] {
  const appels: Appel[] = [];
  const motif =
    /\bapi\s*\.\s*(get|post|put|patch|delete|download)\b|\bapiEndpoint\b/g;
  for (const m of source.matchAll(motif)) {
    const debutDeLigne = source.lastIndexOf("\n", m.index) + 1;
    if (/^\s*(?:\*|\/\/|\/\*)/.test(source.slice(debutDeLigne, m.index))) {
      continue;
    }
    let i = sauter(source, m.index + m[0].length);
    if (source[i] === "<") i = sauter(source, finDuBloc(source, i, "<", ">"));
    if (source[i] !== "(") continue;
    i = sauter(source, i + 1);

    const verbe = m[1] === "download" ? "get" : (m[1] ?? null);
    const ligne = source.slice(0, m.index).split("\n").length;
    if ("`\"'".includes(source[i])) {
      const { texte } = lireChaine(source, i);
      const chemin = texte.startsWith("/") ? forme(texte) : null;
      appels.push({ verbe, chemin, ligne });
      continue;
    }
    // Le verbe d'une variable partagée entre deux fonctions est incertain.
    const nom = /^\w+(?=\s*[,)])/.exec(source.slice(i))?.[0];
    const chemins = nom ? affectations(source, nom) : [];
    if (chemins.length === 0) appels.push({ verbe, chemin: null, ligne });
    for (const chemin of chemins) appels.push({ verbe: null, chemin, ligne });
  }
  return appels;
}

type Servies = Map<string, Set<string>>;

function routesServies(source: string, servies: Servies = new Map()): Servies {
  const motif = /#\[(get|post|put|patch|delete)\(\s*"([^"]+)"/g;
  for (const [, verbe, chemin] of source.matchAll(motif)) {
    const cle = forme(chemin);
    servies.set(cle, (servies.get(cle) ?? new Set()).add(verbe));
  }
  return servies;
}

/** Les écarts, regroupés : un chemin appelé de trois endroits compte une fois. */
function ecarts(appels: (Appel & { fichier: string })[], servies: Servies) {
  const chemins = new Set<string>();
  const verbes = new Set<string>();
  const illisibles: string[] = [];
  for (const { verbe, chemin, ligne, fichier } of appels) {
    if (chemin === null) illisibles.push(`${fichier}:${ligne}`);
    else if (!servies.has(chemin)) chemins.add(chemin);
    else if (verbe && !servies.get(chemin)?.has(verbe)) {
      verbes.add(`${verbe.toUpperCase()} ${chemin}`);
    }
  }
  return {
    chemins: [...chemins].sort(),
    verbes: [...verbes].sort(),
    illisibles,
  };
}

function duDepot() {
  const appels = readdirSync(SOURCES, { recursive: true, encoding: "utf8" })
    .filter((f) => /\.(ts|svelte|astro)$/.test(f))
    .filter((f) => !/\.test\.|\.d\.ts$|__tests__/.test(f))
    .flatMap((fichier) =>
      relever(readFileSync(join(SOURCES, fichier), "utf8")).map((a) => ({
        ...a,
        fichier,
      })),
    );
  const servies: Servies = new Map();
  for (const f of readdirSync(HANDLERS).filter((f) => f.endsWith(".rs"))) {
    routesServies(readFileSync(join(HANDLERS, f), "utf8"), servies);
  }
  return { appels, servies, ...ecarts(appels, servies) };
}

/** Juge un extrait contre deux routes. */
const SERVEUR = `#[get("/acps/{id}")] #[put("/acps/{id}/modules/{module}/enable")]`;
const juger = (source: string) =>
  ecarts(
    relever(source).map((a) => ({ ...a, fichier: "extrait" })),
    routesServies(SERVEUR),
  );

describe("le frontend n'invente pas de routes (#779, #938)", () => {
  const depot = duDepot();
  const consigne =
    "Corrigez l'appel ou écrivez la route. Si le nombre a baissé, abaissez " +
    "le plafond dans le même commit.\n\n";

  it("@happy le relevé du dépôt est égal à ses plafonds", () => {
    expect(depot.chemins.length, consigne + depot.chemins.join("\n")).toBe(
      CHEMINS_SANS_ROUTE,
    );
    expect(depot.verbes.length, consigne + depot.verbes.join("\n")).toBe(
      VERBES_SANS_ROUTE,
    );
    expect(
      depot.illisibles.length,
      consigne + depot.illisibles.join("\n"),
    ).toBe(ILLISIBLES);
  });

  it("@happy les deux côtés sont encore lus", () => {
    expect(depot.appels.length).toBeGreaterThan(500);
    expect(depot.servies.size).toBeGreaterThan(400);
  });

  it("@negative une route absente à deux interpolations est relevée", () => {
    const appel =
      "api.put(`/acps/${encodeURIComponent(id)}/modules/${m}/disable`, {})";
    expect(juger(appel).chemins).toEqual(["/acps/{x}/modules/{x}/disable"]);
    expect(juger(appel.replace("disable", "enable")).chemins).toEqual([]);
  });

  it.each([
    ["zéro", 'api.get("/a")', "/a"],
    ["une", "api.get(`/a/${id}`)", "/a/{x}"],
    ["trois", "api.get(`/a/${b}/${c}/d/${e}`)", "/a/{x}/{x}/d/{x}"],
    ["une accolade dedans", "api.get(`/a/${f({ id })}/b`)", "/a/{x}/b"],
    ["un gabarit dedans", "api.get(`/a/${v ? `x/${v}` : ''}/b`)", "/a/{x}/b"],
    ["un suffixe de requête", "api.get(`/a${qs}`)", "/a"],
    ["un type", "api\n .get<{ d: A[]; f: () => B }>(\n `/a/${id}`)", "/a/{x}"],
    ["un commentaire", "api.get(\n // d'abord\n `/a/${id}`)", "/a/{x}"],
    ["une variable", "const u = `/a/${id}`; api.get(u)", "/a/{x}"],
    ["apiEndpoint", "fetch(apiEndpoint(`/a/${id}`))", "/a/{x}"],
  ])("@edge l'écriture avec %s est lue", (_, source, attendu) => {
    expect(relever(source).map((a) => a.chemin)).toEqual([attendu]);
  });

  it("@edge un appel cité en commentaire ne compte pas", () => {
    expect(relever(" * api.get(`/a`)\n// api.get(`/b`)")).toEqual([]);
  });

  it("@security bon chemin, mauvais verbe : relevé", () => {
    expect(juger("api.delete(`/acps/${id}`)").verbes).toEqual([
      "DELETE /acps/{x}",
    ]);
  });

  it("@security une URL illisible est comptée, jamais tue", () => {
    expect(juger("api.get(props.url)").illisibles).toEqual(["extrait:1"]);
    expect(juger("api.get(`${BASE}/a`)").illisibles).toEqual(["extrait:1"]);
  });
});
