// Contrôle les pages de la vitrine, version 2 comprise, servies sous un sous-chemin : liens, films, boutons « Essayer », débordement.
// NODE_PATH=<dossier de playwright> CHROME=<navigateur> node pages.js <site assemblé> [dossier des captures] [--defaut lien|large|film]
// Le site assemblé est celui qui se publie : index.html, pivot/ et vitrine/ avec ses deux versions. Rien n'est toléré.
const fs = require("fs"), path = require("path"), { servir, lancer } = require("../joueur.js");
const args = process.argv.slice(2), d = args.indexOf("--defaut"), defaut = d < 0 ? null : args.splice(d, 2)[1], [racine, sortie] = args;
const V1 = "/vitrine/v1-apres-prd/", V2 = "/vitrine/v2-apres-conception/";

(async () => {
  const site = await servir(path.resolve(racine)), nav = await lancer(), defauts = [];
  for (const largeur of [360, 1280]) {
    const p = await nav.newPage({ viewport: { width: largeur, height: largeur === 360 ? 740 : 860 }, deviceScaleFactor: 1, locale: "fr-BE" });
    p.setDefaultTimeout(15000);
    let ou = ""; const note = (t) => defauts.push(`${largeur} ${ou} : ${t}`);
    p.on("console", (m) => m.type() === "error" && note(m.text())); p.on("pageerror", (e) => note(e.message));
    p.on("request", (r) => /^(data|blob):/.test(r.url()) || r.url().startsWith(site.base + "/") || note("hors du site " + r.url()));
    if (defaut === "large") await p.addInitScript(() => addEventListener("DOMContentLoaded", () => { document.body.append(Object.assign(document.createElement("div"), { style: "width:2000px;height:9px" })); }));
    if (defaut === "lien") await p.addInitScript(() => addEventListener("DOMContentLoaded", () => { document.querySelector("main")?.append(Object.assign(document.createElement("a"), { href: "absent.html", textContent: "absent" })); }));
    // De lien en lien, depuis la page d'accueil. La maquette a ses propres contrôles : on vérifie seulement qu'elle répond.
    const vus = new Set(), aVoir = [site.base + "/vitrine/"], pages = new Set();
    while (aVoir.length) {
      const url = aVoir.shift(); ou = url.replace(site.base, ""); pages.add(ou); await p.goto(url, { waitUntil: "load" });
      const r = await p.evaluate(() => {
        for (const x of document.querySelectorAll("details")) x.open = true;
        const ancres = [...document.querySelectorAll('a[href^="#"]')].filter((a) => !document.getElementById(a.hash.slice(1))).map((a) => a.hash);
        return { trop: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll("h1").length, ancres,
          muets: [...document.querySelectorAll("a,button")].filter((e) => !(e.textContent.trim() || e.getAttribute("aria-label"))).length,
          petits: [...document.querySelectorAll(".bouton,.vignette,button,summary")].filter((e) => { const b = e.getBoundingClientRect(); return b.height && b.height < 44; }).map((e) => e.textContent.slice(0, 30)),
          liens: [...document.querySelectorAll("a[href]")].map((a) => a.href).concat([...document.querySelectorAll("img,video,script[src],link[href]")].flatMap((x) => [x.src, x.poster, x.href]).filter((x) => x && !x.startsWith("data:"))) };
      });
      if (r.trop > 0) note("déborde de " + r.trop); if (r.h1 !== 1) note(r.h1 + " titres h1"); if (r.muets) note(r.muets + " liens sans nom");
      if (r.petits.length) note("trop petit au doigt : " + r.petits); if (r.ancres.length) note("ancre sans cible : " + r.ancres);
      if (sortie) { fs.mkdirSync(sortie, { recursive: true }); await p.reload(); await p.evaluate(async () => { for (const i of document.images) { i.loading = "eager"; await i.decode().catch(() => {}); } }); await p.screenshot({ path: path.join(sortie, `${largeur}${ou.replace(/\/vitrine\/|\.html/g, "-").replace(/\//g, "-")}.png`.replace("--", "-").replace("-.png", ".png")), fullPage: !/evolution|couverture/.test(ou) }); }
      for (const l of new Set(r.liens.map((x) => x.split("#")[0]))) {
        if (vus.has(l)) continue; vus.add(l);
        const s = await p.request.get(l, { headers: { Range: "bytes=0-9" } }); if (!s.ok()) note("lien cassé " + l);
        else if (l.endsWith(".html") && !/\/maquette\/|\/vitrine\/index\.html$/.test(l)) aVoir.push(l);
      }
    }
    for (const x of ["index", "difference", "evolution"]) if (!pages.has(V2 + x + ".html")) note(x + " de la version 2 ne s'atteint par aucun lien");
    if (!pages.has(V1 + "index.html")) note("la version 1 ne s'atteint plus");
    ou = "films"; await p.goto(site.base + V2 + "index.html");
    if (defaut === "film") await p.evaluate(() => { document.querySelectorAll(".vignette")[4].href = "films/parcours-5.jpg"; });
    const n = await p.locator(".vignette").count(); if (n !== 12) note(n + " films");
    for (let i = 0; i < n; i++) {
      await p.locator(".vignette").nth(i).click();
      const v = await p.evaluate(async () => { const f = document.querySelector("dialog video"); for (let k = 0; k < 80 && !(f.currentTime > 0.2) && !f.error; k++) await new Promise((r) => setTimeout(r, 100)); const b = f.getBoundingClientRect(); return { t: f.currentTime, l: f.videoWidth, d: f.duration, vu: b.top >= 0 && b.bottom <= innerHeight + 1 }; });
      if (!(v.t > 0.2) || v.l !== 720 || !v.vu) note(`film ${i + 1} mal lu ${JSON.stringify(v)}`);
      const annonce = await p.locator(".film .texte .doux").nth(i).textContent(), [, m, s] = annonce.match(/(?:(\d+) min )?(\d+)/); if (Math.abs((m ?? 0) * 60 + +s - v.d) > 2) note(`film ${i + 1} : ${annonce}, en vrai ${v.d} s`);
      if (sortie && i === 1) await p.screenshot({ path: path.join(sortie, `${largeur}-film-ouvert.png`) });
      await p.keyboard.press("Escape"); if (await p.locator("dialog[open]").count()) note("Échap ne ferme pas le film");
      if (!(await p.evaluate((k) => document.activeElement === document.querySelectorAll(".vignette")[k], i))) note("le focus se perd après le film " + (i + 1));
    }
    ou = "essayer";
    for (let i = 0; i < n; i++) {
      await p.goto(site.base + V2 + "index.html"); const b = p.locator(".film .bouton").nth(i), but = (await b.getAttribute("href")).split("/").pop(); await b.click();
      await p.waitForFunction(() => typeof etat !== "undefined" && etat.scene && document.querySelector("main h1")).catch(() => {});
      const vu = await p.evaluate(() => typeof etat !== "undefined" ? etat.scene?.id : null); if (vu !== but) note(`le bouton ${i + 1} ouvre ${vu}, pas ${but}`);
      const trop = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (trop > 0) note(`${but} déborde de ${trop}`);
    }
    await p.close();
  }
  await nav.close(); site.fermer();
  console.log(`${defauts.length} défauts`); for (const x of defauts) console.log(" - " + x);
  process.exit(defauts.length ? 1 : 0);
})().catch((e) => { console.error(e.message); process.exit(1); });
