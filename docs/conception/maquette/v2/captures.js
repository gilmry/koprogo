// Les captures d'un lot : l'écran entier, sans la consigne de la maquette. « scene+geste » envoie, « scene+@geste » ouvre, « scene+!faire » clique un bouton.
// NODE_PATH=<dossier de playwright> CHROME=<navigateur> node captures.js <site construit> <dossier> [360|1280 scene[+geste…]]…
const path = require("path"), fs = require("fs"), { lancer, servir } = require("../joueur.js");
const [site, dossier, ...demande] = process.argv.slice(2);

(async () => {
  const s = await servir(path.resolve(site)), nav = await lancer();
  fs.mkdirSync(dossier, { recursive: true });
  let rang = 0, largeur = 360;
  for (const d of demande) {
    if (/^\d+$/.test(d)) { largeur = +d; continue; }
    const [id, ...gestes] = d.split("+"), haut = largeur === 360 ? 740 : 860;
    const ctx = await nav.newContext({ viewport: { width: largeur, height: haut }, deviceScaleFactor: largeur === 360 ? 2 : 1, reducedMotion: "reduce", locale: "fr-BE" }), p = await ctx.newPage();
    p.setDefaultTimeout(5000);
    await p.goto(`${s.base}/index.html#/t/${id}`);
    await p.waitForFunction((x) => etat.scene?.id === x, id);
    const attente = gestes[0] === "attente";
    if (!attente) await p.evaluate(() => calme());
    for (const geste of attente ? [] : gestes) {
      // « !faire » : un bouton qui n'envoie pas de formulaire, comme dans jouer.js.
      if (geste[0] === "!") { await p.locator(`main [data-faire="${geste.slice(1)}"]`).first().click(); await p.evaluate(() => calme()); continue; }
      // « =geste|champ|valeur » : ce que la personne corrige entre deux envois.
      if (geste[0] === "=") { const [forme, nom, v] = geste.slice(1).split("|"), c = p.locator(`main form[data-cle="${forme}"] [name="${nom}"]`); await (await c.evaluate((e) => e.tagName === "SELECT") ? c.selectOption(v) : c.fill(v)); continue; }
      // « @geste » ouvre le formulaire sans l'envoyer.
      const g = geste.replace(/^@/, "");
      const f = p.locator(g.includes(":") ? `main form[data-cle="${g}"]` : `main form[data-cle="${g}"], main form[data-cle^="${g}:"]`).first();
      // Un repli peut en contenir un autre : on ouvre du plus large au plus proche.
      for (const d = f.locator("xpath=ancestor::details[not(@open)]"); await d.count();) await d.first().locator("> summary").click();
      if (g === geste) await f.locator("[type=submit]").click(); await p.evaluate(() => calme());
    }
    await p.evaluate(() => { document.documentElement.classList.add("sans-guide"); document.activeElement?.blur(); });
    // La fenêtre prend la hauteur de la page : le menu du bas ne couvre rien.
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    await p.setViewportSize({ width: largeur, height: Math.max(haut, h) });
    await p.evaluate(() => scrollTo(0, 0));
    const nom = `${String(++rang).padStart(2, "0")}-${largeur === 360 ? "telephone" : "ordinateur"}-${d.replace(/[+:@!=|]+/g, "-").slice(0, 80)}.png`;
    await p.screenshot({ path: path.join(dossier, nom) });
    console.log(nom, `${largeur} x ${Math.max(haut, h)}`);
    await ctx.close();
  }
  await nav.close(); s.fermer();
})().catch((e) => { console.error(e.message); process.exit(1); });
