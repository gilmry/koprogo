import { describe, expect, it } from "vitest";
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

/**
 * Cliquet : une recette sautée cite l'issue qui la débloquera, et une recette
 * jouée vérifie quelque chose (#427, C7.2). Zéro toléré.
 *
 * Vingt-six sauts portaient une raison en prose. Pour vingt d'entre eux, elle
 * était périmée : le défaut était corrigé, l'issue fermée, et le test dormait
 * toujours, faute de lien à suivre.
 *
 * La raison s'écrit sur une ligne, juste au-dessus de l'appel ou en tête du
 * `describe` :
 *
 *     // Skip #1173 : la modale n'est montée sur aucune page
 *     // Skip A4 : module désactivé en 0.1.0
 *
 * ou en argument : `test.skip(condition, "#1173 : la raison")`.
 *
 * `scripts/sauts-a-reveiller.sh` lit la même forme et signale chaque nuit les
 * issues fermées depuis. Pendant BDD : `backend/tests/garde_skips_justifies.rs`.
 */

const RACINE = join(process.cwd(), "tests/e2e");

const APPEL = /\btest\.(?:describe\.)?(?:skip|fixme)\(/;
const CAUSE = String.raw`(?:#\d+|A4) : \S.{9,}`;
const COMMENTAIRE = new RegExp(String.raw`^\s*// (?:Skip|Fixme) ${CAUSE}`);
const ARGUMENT = new RegExp(String.raw`,\s*["'\`]${CAUSE}`);

/** Numéros des lignes où un saut ne cite ni issue ni module désactivé. */
function sautsSansIssue(source: string): number[] {
  const lignes = source.split("\n");
  const fautes: number[] = [];
  let debutBloc = 0;
  let position = 0;
  lignes.forEach((ligne, i) => {
    const depart = position;
    position += ligne.length + 1;
    if (/\bdescribe\(/.test(ligne)) debutBloc = i;
    if (!APPEL.test(ligne)) return;
    const cite =
      lignes.slice(debutBloc, i).some((l) => COMMENTAIRE.test(l)) ||
      ARGUMENT.test(argumentsDe(source, depart));
    if (!cite) fautes.push(i + 1);
  });
  return fautes;
}

/** Le texte entre la première parenthèse après `depart` et sa fermante. */
function argumentsDe(source: string, depart: number): string {
  const debut = source.indexOf("(", depart) + 1;
  let profondeur = 1;
  let chaine = "";
  for (let i = debut; i < source.length; i++) {
    const c = source[i];
    if (chaine) {
      if (c === "\\") i++;
      else if (c === chaine) chaine = "";
    } else if (`"'\``.includes(c)) chaine = c;
    else if (c === "(") profondeur++;
    else if (c === ")" && --profondeur === 0) return source.slice(debut, i);
  }
  return source.slice(debut);
}

/** Lignes des assertions qui passent quoi que fasse le produit. */
function assertionsCreuses(source: string): number[] {
  const fautes: number[] = [];
  for (const appel of source.matchAll(/\bexpect(?:\.soft)?\(/g)) {
    const contenu = argumentsDe(source, appel.index);
    const fin = appel.index + appel[0].length + contenu.length + 1;
    const suite = source.slice(fin, fin + 60);
    const sujet = contenu.trim();
    // Un `Locator`, ou une promesse non attendue, est toujours « vrai ».
    const objet = /^page\s*\.(?:locator|getBy\w+)\(/.test(sujet);
    if (
      /^(?:true|1)\s*,?$/.test(sujet) ||
      /^\s*\.toBeGreaterThanOrEqual\(0\)/.test(suite) ||
      (objet && /^\s*\.(?:toBeTruthy|toBeDefined)\(/.test(suite))
    ) {
      fautes.push(source.slice(0, appel.index).split("\n").length);
    }
  }
  return fautes;
}

describe("un saut cite son issue", () => {
  const saut = 'test.skip("un titre, avec virgule", async () => {});';

  it.each([
    ["une issue au-dessus", `// Skip #1173 : la page redirige\n${saut}`],
    [
      "une issue en tête de bloc",
      `test.describe("m", () => {\n// Fixme #1173 : la page redirige\n${saut}\n${saut}\n});`,
    ],
    ["un module désactivé", `// Skip A4 : clés API désactivées\n${saut}`],
    [
      "une issue en argument",
      'test.skip(\n  true,\n  "#1173 : la page redirige",\n);',
    ],
    ["un test joué", 'test("nominal", async () => {});'],
  ])("@happy admet %s", (_, source) => {
    expect(sautsSansIssue(source)).toEqual([]);
  });

  it.each([
    ["rien", saut],
    ["une raison sans issue", `// Skip : la page redirige\n${saut}`],
    ["une issue sans raison", `// Skip #1173\n${saut}`],
    ["une issue de bas de page", `${saut}\n// Skip #1173 : la page redirige`],
    ["une issue hors convention", `// voir #1173, la page redirige\n${saut}`],
    ["une raison sans issue en argument", 'test.skip(true, "pas prêt");'],
    ["un bloc entier", 'test.describe.skip("m", () => {});'],
  ])("@negative refuse %s", (_, source) => {
    expect(sautsSansIssue(source)).toHaveLength(1);
  });

  it("@edge le bloc voisin ne prête pas son issue", () => {
    const source = `test.describe("a", () => {\n// Skip #1173 : la page redirige\n${saut}\n});\ntest.describe("b", () => {\n${saut}\n});`;
    expect(sautsSansIssue(source)).toEqual([6]);
  });
});

describe("une assertion peut échouer", () => {
  it.each([
    "expect(true).toBeTruthy();",
    "expect(await liste.count()).toBeGreaterThanOrEqual(0);",
    'await expect(page.locator("text=a")).toBeTruthy();',
    'await expect(\n  page.getByText("a (b").or(page.getByText("c")),\n).toBeTruthy();',
    'expect(page.locator("h1").isVisible()).toBeTruthy();',
  ])("@negative refuse %s", (source) => {
    expect(assertionsCreuses(source)).toEqual([1]);
  });

  it.each([
    "expect(reponse.ok()).toBeTruthy();",
    "expect(await liste.count()).toBeGreaterThanOrEqual(1);",
    'await expect(page.locator("text=a")).toBeVisible();',
    'expect(await page.locator("h1").isVisible()).toBeTruthy();',
  ])("@happy admet %s", (source) => {
    expect(assertionsCreuses(source)).toEqual([]);
  });
});

function specs(dossier: string): string[] {
  return readdirSync(dossier).flatMap((entree) => {
    const chemin = join(dossier, entree);
    if (statSync(chemin).isDirectory()) return specs(chemin);
    return /\.(?:spec|scenario)\.ts$/.test(chemin) ? [chemin] : [];
  });
}

describe("les recettes du dépôt", () => {
  const releve = (controle: (source: string) => number[]) =>
    specs(RACINE).flatMap((chemin) =>
      controle(readFileSync(chemin, "utf8")).map(
        (ligne) => `${chemin.slice(process.cwd().length + 1)}:${ligne}`,
      ),
    );

  it("@security chaque saut cite une issue ou un module désactivé", () => {
    expect(releve(sautsSansIssue)).toEqual([]);
  });

  it("@security aucune assertion n'est vraie d'avance", () => {
    expect(releve(assertionsCreuses)).toEqual([]);
  });
});
