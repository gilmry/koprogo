// Déroule la maquette comme une personne : clics, champs, refus, détours, visite libre.
// NODE_PATH=<dossier qui contient playwright> node derouler.js [dossier des captures]
// Échoue sur : erreur de console, appel réseau, débordement, contraste sous AA, champ sans nom, étape qui n'avance pas.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const page0 = "file://" + path.join(__dirname, "index.html"), sortie = process.argv[2];
const INTERDITS = /[Oo]rganisation|\b[Cc]lient|\b[Tt]enant|[Aa]bonnement|[Ss]uperadmin|undefined|\[object|NaN|—/;

(async () => {
  const nav = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ["--lang=fr-BE"], env: { ...process.env, LANGUAGE: "fr", LANG: "fr_BE.UTF-8" } });
  const defauts = [], bilan = {};
  let captures = 0;
  for (const largeur of [360, 1280]) {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur === 360 ? 740 : 860 }, deviceScaleFactor: 2, reducedMotion: "reduce", locale: "fr-BE" });
    const p = await ctx.newPage();
    p.setDefaultTimeout(4000);
    let ou = "menu";
    const note = (t) => defauts.push(`${largeur} ${ou} : ${t}`);
    p.on("console", (m) => m.type() === "error" && note("console " + m.text()));
    p.on("pageerror", (e) => note("erreur " + e.message));
    p.on("request", (r) => /^(file|data):/.test(r.url()) || note("réseau " + r.url()));
    const controle = async (nom) => {
      const r = await p.evaluate(() => {
        const vu = (e) => { const b = e.getBoundingClientRect(); return b.width && b.height && getComputedStyle(e).visibility !== "hidden"; };
        const lum = (c) => c.map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }).reduce((a, v, i) => a + v * [0.2126, 0.7152, 0.0722][i], 0);
        const rgb = (s) => s.match(/[\d.]+/g).map(Number);
        const fond = (e) => { for (; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c[3] !== 0) return c.slice(0, 3); } return [255, 255, 255]; };
        const pales = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (w.nextNode()) {
          const e = w.currentNode.parentElement, t = w.currentNode.textContent.trim();
          if (!t || !vu(e) || e.closest("script,style,svg,option,.lu")) continue;
          const s = getComputedStyle(e), a = lum(rgb(s.color).slice(0, 3)), b = lum(fond(e)), c = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
          const grand = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && s.fontWeight >= 700);
          if (c < (grand ? 3 : 4.5)) pales.push(`${t.slice(0, 30)} ${c.toFixed(1)}`);
        }
        const L = document.documentElement.clientWidth;
        return { pales, texte: document.body.innerText, h1: document.querySelectorAll("h1").length,
          large: document.documentElement.scrollWidth > L ? document.documentElement.scrollWidth : 0,
          sort: [...document.querySelectorAll("#app *")].filter((e) => vu(e) && !e.closest("svg,.lu,.facade") && e.getBoundingClientRect().right > L + 1).map((e) => e.tagName + "." + e.className).slice(0, 4),
          coupe: [...document.querySelectorAll("button,label,nav a,.marque,.acp,td,th,summary")].filter((e) => vu(e) && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== "inline").map((e) => e.textContent.trim().slice(0, 40)),
          sans: [...document.querySelectorAll("input,select,textarea")].filter((e) => !e.labels?.length && !e.getAttribute("aria-label")).map((e) => e.name),
          petits: [...document.querySelectorAll("button,nav a,summary,select,.lien")].filter((e) => vu(e) && e.getBoundingClientRect().height < 24).map((e) => e.textContent.trim().slice(0, 30)) };
      });
      if (r.large) note("déborde " + r.large);
      if (r.sort.length) note("sort " + r.sort);
      if (r.coupe.length) note("coupé " + r.coupe);
      if (r.pales.length) note("contraste " + r.pales);
      if (r.sans.length) note("sans libellé " + r.sans);
      if (r.petits.length) note("cible petite " + r.petits);
      if (r.h1 !== 1) note("h1 " + r.h1);
      const m = r.texte.match(INTERDITS); if (m) note("mot " + r.texte.slice(Math.max(0, m.index - 20), m.index + 30));
      if (sortie) { fs.mkdirSync(sortie, { recursive: true }); await p.screenshot({ path: path.join(sortie, `${largeur}-${nom}.png`), fullPage: true }); captures++; }
    };
    const page = () => p.evaluate(() => etat.page);
    const nomEtape = () => p.evaluate(() => `${etat.flux + 1}-${String(etat.etape + 1).padStart(2, "0")}`);
    const remplir = async (action, v) => {
      for (const [k, x] of Object.entries(v)) {
        if (!(await p.locator(`form[data-agir="${action}"]`).count())) return;
        const c = p.locator(`form[data-agir="${action}"] [name="${k}"]`);
        if (!(await c.count())) { if (k !== "jour") note(`champ ${k} absent de ${action}`); continue; }
        const t = await c.first().evaluate((e) => (e.tagName === "SELECT" ? "select" : e.type));
        if (t === "radio") await p.locator(`form[data-agir="${action}"] [name="${k}"][value="${x}"]`).check();
        else if (t === "checkbox") await c.setChecked(x === "oui");
        else if (t === "select") await c.selectOption(x);
        else await c.fill(x);
      }
    };
    // Par le menu, comme une personne : direct, sinon par « Plus ».
    const allerA = async (cible) => {
      if ((await page()) === cible) return;
      const l = p.locator(`nav [data-page="${cible}"]:visible, main [data-page="${cible}"]:visible`).first();
      if (await l.count()) await l.click();
      else { await p.locator('nav [data-page="plus"]:visible').click(); await p.locator(`main [data-page="${cible}"]`).click(); }
      if ((await page()) !== cible) note("page non atteinte " + cible);
    };
    const envoyer = (action) => p.locator(`form[data-agir="${action}"] [type=submit], button[data-agir="${action}"]`).first().click();

    await p.goto(page0);
    await controle("0-menu");
    const flux = await p.evaluate(() => FLUX.map((f) => f.etapes.map((e) => ({ page: e.page, cible: e.cible, prevu: e.prevu, bon: e.question?.bon, detours: (e.detours ?? []).length,
      agir: Object.entries(e.agir ?? {}).map(([a, l]) => [a, l.map((b) => ({ si: b.si, refus: !!b.refus, attendu: !!b.attendu, montrer: !!b.montrer }))]) }))));
    for (let i = 0; i < flux.length; i++) {
      const b = (bilan[`${largeur} parcours ${i + 1}`] = { etapes: 0, actions: 0, refus: 0, questions: 0 });
      await p.locator(`[data-faire="flux"][data-flux="${i}"]`).click();
      for (const e of flux[i]) {
        const id = await nomEtape(); ou = id;
        if ((await page()) === "entree") { await controle(id + "-a"); await p.locator('[data-faire="commencer"]').click(); }
        await controle(id + "-b");
        for (let d = 0; d < e.detours; d++) {
          await p.locator(`[data-faire="detour"][data-n="${d}"]`).click();
          if (!(await p.locator(".refus, .resultat .rejete").count())) note("détour sans refus");
          b.refus++; await controle(`${id}-d${d}`);
          if ((await nomEtape()) !== id) note("le détour a changé d'étape");
        }
        if (e.cible) { await allerA(e.cible); await controle(id + "-c"); }
        let fini = false;
        for (const [action, branches] of e.agir) {
          for (const br of branches.filter((x) => x.refus && !x.attendu && !x.si?.jour)) {
            if (br.si) await remplir(action, br.si);
            await envoyer(action);
            if (!(await p.locator(".refus").count())) note("refus attendu, rien : " + action);
            b.refus++; await controle(id + "-r");
          }
          if (fini || branches.every((x) => x.refus && !x.attendu)) continue;
          if (e.prevu?.[action]) await remplir(action, e.prevu[action]);
          else if (branches.at(-1).si) note("pas de choix prévu");
          if (["voter", "ouvrir"].includes(action)) await controle(id + "-s");
          await envoyer(action); b.actions++;
          if (branches[0].attendu) { b.refus++; await controle(id + "-r"); } else fini = true;
        }
        if (id === "4-09") {
          await p.locator("details.ligne > summary").first().click(); await p.locator(".dedans [data-piece]").first().click();
          if (!(await p.locator("dialog[open]").count())) note("pièce non ouverte");
          await controle(id + "-piece"); await p.locator('dialog [data-faire="fermer"]').click();
        }
        if (!fini && e.bon != null) {
          const faux = e.bon ? 0 : 1;
          await p.locator("#rq" + faux).check(); await p.locator("#rq" + e.bon).check(); b.questions++;
        }
        if (!fini) await p.locator(".avance").click();
        b.etapes++;
        if ((await page()) !== "fin" && (await nomEtape()) === id) { note("étape bloquée"); await p.evaluate(() => FAIRE.suivant()); }
      }
      if ((await page()) !== "fin") note("le parcours ne finit pas");
      await controle(`${i + 1}-fin`);
      await p.locator('.bande [data-faire="menu"]').click();
    }
    const visites = await p.evaluate(() => Object.entries(VISITE).flatMap(([k, v]) => v.qui.map((q) => `${k}-${q}`)));
    for (const v of visites) {
      ou = "visite " + v;
      await p.locator(`[data-qui="${v}"]`).click();
      const pages = await p.evaluate(() => [...menuDe(), "moi", "plus", ...(menuDe().includes("assemblees") && elements("assemblees")[0].points.length ? ["assemblee"] : [])]);
      for (const x of pages) { ou = `visite ${v} ${x}`; await p.evaluate((y) => aller(y), x); await controle(`v-${v}-${x}`); }
      await p.locator('.bande [data-faire="menu"]').click();
    }
    await ctx.close();
  }
  await nav.close();
  console.table(bilan);
  console.log(captures + " captures,", defauts.length + " défauts");
  for (const d of [...new Set(defauts)]) console.log(" - " + d);
  process.exit(defauts.length ? 1 : 0);
})();
