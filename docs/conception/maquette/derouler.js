// Déroule la maquette servie par HTTP, sous un sous-chemin, à 360 et 1280 px.
// NODE_PATH=<dossier qui contient playwright> CHROME=<navigateur> node derouler.js [dossier des captures] [parcours, ex. 8]
// Échoue sur : erreur de console, appel hors du dossier, débordement, contraste sous AA, champ sans nom, étape qui n'avance pas.
// Écrit le journal des appels faits (journal.json), d'où couverture.py tire la couverture du contrat.
const fs = require("fs"), path = require("path"), { servir, joueur, lancer } = require("./joueur.js");
const VITRINE = path.join(__dirname, "../../../site-vitrine/vitrine/v1-apres-prd"), sortie = process.argv[2], seul = Number(process.argv[3]) || 0;
const INTERDITS = /[Oo]rganisation|\b[Cc]lient|\b[Tt]enant|[Aa]bonnement|[Ss]uperadmin|undefined|\[object|NaN|—/;

(async () => {
  const site = await servir(VITRINE), nav = await lancer(), defauts = [], bilan = {}, journal = [];
  let captures = 0;
  for (const largeur of process.env.LARGEUR ? [Number(process.env.LARGEUR)] : [360, 1280]) {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur === 360 ? 740 : 860 }, deviceScaleFactor: 2, reducedMotion: "reduce", locale: "fr-BE" });
    const p = await ctx.newPage();
    p.setDefaultTimeout(4000);
    let ou = "menu";
    const note = (t) => defauts.push(`${largeur} ${ou} : ${t}`);
    p.on("console", (m) => m.type() === "error" && note("console " + m.text()));
    p.on("pageerror", (e) => note("erreur " + e.message));
    p.on("request", (r) => r.url().startsWith(site.base + "/maquette/") || r.url() === site.base + "/koprogo.openapi.json" || r.url().startsWith("data:") || note("appel hors du dossier " + r.url()));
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
          // Un tableau large défile dans son cadre, atteignable au clavier : seul le cadre doit tenir dans l'écran.
          sort: [...document.querySelectorAll("#app *")].filter((e) => vu(e) && !e.closest("svg,.lu,.facade") && !e.parentElement.closest(".defile[tabindex=\"0\"]") && e.getBoundingClientRect().right > L + 1).map((e) => e.tagName + "." + e.className).slice(0, 4),
          coupe: [...document.querySelectorAll("button,label,nav a,.marque,.acp,td,th,summary")].filter((e) => vu(e) && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== "inline").map((e) => e.textContent.trim().slice(0, 40)),
          sans: [...document.querySelectorAll("input:not([type=hidden]),select,textarea")].filter((e) => !e.labels?.length && !e.getAttribute("aria-label")).map((e) => e.name),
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
    const j = joueur(p, { note, moment: async (quoi, id, n = "") => { if (quoi === "champ") return; ou = id; await controle(`${id}-${quoi}${n}`); } });
    // Chaque appel fait par l'écran, avec la réponse du simulateur. Un refus « corps » non provoqué est un défaut.
    const releve = async (nom) => { for (const a of await p.evaluate(() => JOURNAL.splice(0))) { journal.push({ largeur, nom, ...a }); if (!a.route) note("route absente du contrat " + a.chemin); } };

    await p.goto(site.base + "/maquette/"); await p.locator(".menu").waitFor(); await j.calme();
    await controle("0-menu");
    const nb = await p.evaluate(() => FLUX.length);
    for (let i = 0; i < nb; i++) {
      if (seul && seul !== i + 1) continue;
      await j.clic(p.locator(`[data-faire="flux"][data-flux="${i}"]`));
      try { bilan[`${largeur} parcours ${i + 1}`] = await j.parcours(i); } catch (e) { note(`arrêt ${await j.ou()} : ${e.message.split("\n").slice(0, 3).join(" ")}`); }
      await releve("parcours " + (i + 1));
      await j.clic(p.locator('.bande [data-faire="menu"]'));
    }
    const visites = seul ? [] : await p.evaluate(() => Object.entries(VISITE).flatMap(([k, v]) => v.qui.map((q) => `${k}-${q}`)));
    for (const v of visites) {
      ou = "visite " + v;
      await j.clic(p.locator(`[data-qui="${v}"]`));
      const pages = await p.evaluate(async () => { const l = () => [...menuDe(), "moi", "plus", ...(menuDe().includes("assemblees") && elements("assemblees")[0]?.points.length ? ["assemblee"] : []), ...(lit("vente") && donnee("vente") ? ["vente"] : [])]; for (;;) try { return l(); } catch (e) { if (!(e instanceof Manque)) throw e; await e.promesse; } });
      for (const x of pages) {
        ou = `visite ${v} ${x}`;
        const va = () => p.evaluate((y) => { aller(y); return calme(); }, x);
        await va(); await controle(`v-${v}-${x}`);
        // Chaque geste offert se fait une fois : toute réponse est bonne, sauf une erreur ou un silence.
        const gestes = await p.evaluate(() => [...new Set([...document.querySelectorAll("main [data-agir]")].map((e) => e.dataset.agir))].filter((a) => a !== "deconnecter"));
        for (const g of gestes) {
          ou = `visite ${v} ${x} ${g}`;
          await va();
          const d = p.locator(`details.geste:has(form[data-agir="${g}"]) > summary`).first();
          if (await d.count() && !(await d.evaluate((e) => e.parentElement.open))) {
            for (const parent of await p.locator(`details:has(form[data-agir="${g}"]) > summary`).all()) if (!(await parent.evaluate((e) => e.parentElement.open)) && await parent.isVisible()) await parent.click();
            await controle(`v-${v}-${x}-${g}`);
          } else for (const parent of await p.locator(`details:has(button[data-agir="${g}"]) > summary`).all()) if (!(await parent.evaluate((e) => e.parentElement.open)) && await parent.isVisible()) await parent.click();
          try { await j.envoyer(g); } catch (e) { note("geste impossible " + e.message.split("\n")[0]); continue; }
          if (!(await p.locator(".refus:visible, .fait:visible, .imprevu:visible, .resultat:visible").count())) note("geste sans réponse");
        }
      }
      await releve("visite " + v);
      await j.clic(p.locator('.bande [data-faire="menu"]'));
    }
    await ctx.close();
  }
  await nav.close(); site.fermer();
  if (sortie) fs.writeFileSync(path.join(sortie, "journal.json"), JSON.stringify(journal));
  console.table(bilan);
  console.log(captures + " captures,", defauts.length + " défauts");
  for (const d of [...new Set(defauts)]) console.log(" - " + d);
  process.exit(defauts.length ? 1 : 0);
})();
