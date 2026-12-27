// Contrôle les pages de la vitrine, servies sous un sous-chemin : liens, films, boutons Essayer, clavier, débordement.
// NODE_PATH=… CHROME=… [SITE=dossier du site assemblé] node pages.js [dossier des captures]
// Sans SITE, le contrôle porte sur site-vitrine/, où manquent les seuls fichiers de FOURNIS : ils sont tolérés, et cités.
// Avec SITE, rien n'est toléré, et la vidéo du pivot est lue pour de vrai.
const fs = require("fs"), path = require("path"), { servir, lancer } = require("./joueur.js");
const FOURNIS = ["/pivot/koprogo-pivot-2026-12-24.mp4", "/pivot/koprogo-pivot-2026-12-24.jpg"], assemble = Boolean(process.env.SITE);
const RACINE = path.resolve(process.env.SITE ?? path.join(__dirname, "../../../site-vitrine")), V = "/vitrine/v1-apres-prd", sortie = process.argv[2];
(async () => {
  const site = await servir(RACINE), nav = await lancer(), defauts = [], attendus = new Set();
  const fourni = (u) => { const f = !assemble && FOURNIS.find((x) => u === site.base + x); if (f) attendus.add(f); return f; };
  for (const largeur of [360, 1280]) {
    const p = await nav.newPage({ viewport: { width: largeur, height: largeur === 360 ? 740 : 860 }, deviceScaleFactor: 2, locale: "fr-BE" });
    p.setDefaultTimeout(8000);
    let ou = ""; const note = (t) => defauts.push(`${largeur} ${ou} : ${t}`);
    p.on("console", (m) => m.type() === "error" && !fourni(m.location().url) && note(m.text())); p.on("pageerror", (e) => note(e.message));
    p.on("request", (r) => /^(data|blob):/.test(r.url()) || r.url().startsWith(site.base + "/") || note("hors du site " + r.url()));
    const vus = new Set(), aVoir = [site.base + "/vitrine/"];
    while (aVoir.length) {
      ou = aVoir.shift(); await p.goto(ou, { waitUntil: "networkidle" });
      const r = await p.evaluate(() => ({ trop: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll("h1").length,
        muets: [...document.querySelectorAll("a,button")].filter((e) => !(e.textContent.trim() || e.getAttribute("aria-label"))).length,
        petits: [...document.querySelectorAll(".bouton,.vignette,button,summary")].filter((e) => { const b = e.getBoundingClientRect(); return b.height && b.height < 44; }).map((e) => e.textContent.slice(0, 30)),
        liens: [...document.querySelectorAll("a[href]")].map((a) => a.href).concat([...document.querySelectorAll("img,video,script[src],link[href]")].flatMap((x) => [x.src, x.poster, x.href]).filter((x) => x && !x.startsWith("data:"))) }));
      if (r.trop > 0) note("déborde de " + r.trop); if (r.h1 !== 1) note(r.h1 + " titres h1"); if (r.muets) note(r.muets + " liens sans nom"); if (r.petits.length) note("trop petit au doigt : " + r.petits);
      if (sortie) { fs.mkdirSync(sortie, { recursive: true }); await p.screenshot({ path: path.join(sortie, `${largeur}-${(ou.split("/").pop() || "accueil").replace(".html", "")}.png`), fullPage: !/couverture|evolution/.test(ou) }); }
      for (const l of new Set(r.liens.map((x) => x.split("#")[0]))) {
        if (vus.has(l)) continue; vus.add(l);
        const s = await p.request.get(l, { headers: { Range: "bytes=0-9" } }); if (!s.ok() && !fourni(l)) note("lien cassé " + l);
        if (l.endsWith(".html") && !l.endsWith("/vitrine/index.html")) aVoir.push(l);
      }
    }
    ou = "pivot"; await p.goto(site.base + "/vitrine/");
    const bouton = await p.locator('.tete a.bouton').boundingBox(); if (bouton.y + bouton.height > p.viewportSize().height) note("les films sont hors de vue");
    if (await p.locator(".pivot video").isVisible()) note("la vidéo du pivot n'est pas repliée");
    await p.locator(".pivot summary").focus(); await p.keyboard.press("Enter");
    const cadre = () => p.locator(".pivot video").boundingBox(), avantLecture = await cadre();
    if (Math.abs(avantLecture.height / avantLecture.width - 16 / 9) > 0.01) note("cadre du pivot " + JSON.stringify(avantLecture));
    if (assemble) {
      const v = await p.evaluate(async () => { const f = document.querySelector(".pivot video"), tot = f.readyState; await f.play().catch(() => {}); for (let k = 0; k < 50 && !(f.currentTime > 0.2); k++) await new Promise((r) => setTimeout(r, 100)); return { tot, t: f.currentTime, l: f.videoWidth, h: f.videoHeight, d: f.duration }; });
      if (v.tot !== 0 || !(v.t > 0.2) || v.l !== 1080 || v.h !== 1920 || Math.abs(v.d - 94) > 1) note("pivot mal lu " + JSON.stringify(v));
      const apres = await cadre(); if (Math.abs(apres.height - avantLecture.height) > 1) note("la page saute à la lecture");
      if (sortie) await p.screenshot({ path: path.join(sortie, `${largeur}-pivot.png`), fullPage: true });
    }
    ou = "films"; await p.goto(site.base + V + "/index.html");
    const n = await p.locator(".vignette").count(); if (n !== 12) note(n + " films");
    for (let i = 0; i < n; i++) {
      await p.locator(".vignette").nth(i).click();
      const v = await p.evaluate(async () => { const f = document.querySelector("video"); for (let k = 0; k < 50 && !(f.currentTime > 0.2); k++) await new Promise((r) => setTimeout(r, 100)); return { t: f.currentTime, l: f.videoWidth, h: f.videoHeight, e: f.error?.message, d: f.duration }; });
      if (!(v.t > 0.2) || v.l !== 720) note(`film ${i + 1} ne se lit pas ${JSON.stringify(v)}`);
      if (sortie && i === 1) await p.screenshot({ path: path.join(sortie, `${largeur}-film.png`) });
      await p.keyboard.press("Escape"); if (await p.locator("dialog[open]").count()) note("Échap ne ferme pas le film");
      if (!(await p.evaluate((k) => document.activeElement === document.querySelectorAll(".vignette")[k], i))) note("le focus se perd après le film " + (i + 1));
    }
    ou = "essayer";
    for (let i = 1; i <= n; i++) {
      await p.goto(site.base + V + "/index.html"); await p.locator(".film .bouton").nth(i - 1).click(); await p.waitForSelector('[data-faire="commencer"]');
      const f = await p.evaluate(() => etat.flux); if (f !== i - 1) note(`le bouton ${i} ouvre le parcours ${f + 1}`);
    }
    ou = "clavier"; await p.goto("about:blank"); await p.goto(site.base + V + "/maquette/"); await p.waitForSelector(".menu");
    const tab = async (re) => { for (let i = 0; i < 70; i++) { await p.keyboard.press("Tab");
      const x = await p.evaluate(() => { const e = document.activeElement, b = e.getBoundingClientRect(), m = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2), s = getComputedStyle(e); return { t: e.textContent.trim(), champ: /INPUT|SELECT|BODY/.test(e.tagName), cache: !(m && (e.contains(m) || m.contains(e))), sans: s.outlineStyle === "none" }; });
      if (x.cache && !x.champ) note("focus caché : " + x.t.slice(0, 40)); if (x.sans && !x.champ) note("focus sans contour : " + x.t.slice(0, 40)); if (re.test(x.t)) return; } note("inatteignable au clavier : " + re); };
    // L'écran se dessine après la réponse du simulateur, puis place le focus sur son titre : on l'attend, comme une personne.
    const entree = async () => { await p.keyboard.press("Enter"); await p.waitForTimeout(100); await p.waitForFunction(() => !enCours); await p.waitForTimeout(300); };
    await tab(/^2?\s*L'assemblée décide/); await entree(); await tab(/^Commencer/); await entree();
    await tab(/syndic/i); await entree();
    if (await p.locator("dialog[open]").count()) { await p.keyboard.press("Escape"); if (await p.locator("dialog[open]").count()) note("Échap ne ferme pas la fenêtre"); }
    await tab(/Créer l'assemblée/); const avant = p.url(); await p.keyboard.press("Enter"); await p.waitForTimeout(400); if (p.url() === avant) note("Entrée n'envoie pas le formulaire");
    await p.goBack(); await p.waitForTimeout(200); if (p.url() !== avant) note("le retour du navigateur ne revient pas"); 
    for (const mauvais of ["#/99/9/zzz", "#/2/3/zzz"]) { await p.goto("about:blank"); await p.goto(site.base + V + "/maquette/" + mauvais); await p.waitForTimeout(300); if (((await p.textContent("body")) ?? "").trim().length < 100) note("page blanche pour " + mauvais); }
    await p.close();
  }
  await nav.close(); site.fermer();
  if (attendus.size) console.log("non essayés, fournis par la publication : " + [...attendus].join(", "));
  console.log(`${defauts.length} défauts`); for (const d of defauts) console.log(" - " + d);
  process.exit(defauts.length ? 1 : 0);
})();
