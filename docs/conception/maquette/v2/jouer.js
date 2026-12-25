// Joue chaque scène de la maquette v2 dans un navigateur, à 360 et 1280 px, puis chaque refus du contrat sur chaque geste et chaque lecture.
// NODE_PATH=<dossier de playwright> CHROME=<navigateur> node jouer.js <dossier du site> [--scene id,id] [--sans-refus] [--images dossier id…]
// Écrit joue.json : ce qui s'est vraiment vu à l'écran. couverture.py en tire la mesure.
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process"), { servir, lancer } = require("../joueur.js");
const [site, ...reste] = process.argv.slice(2), option = (n) => { const i = reste.indexOf(n); return i < 0 ? null : reste[i + 1]; };
const seule = option("--scene")?.split(","), images = option("--images"), sansRefus = reste.includes("--sans-refus");
const python = (...a) => execFileSync("python3", ["-B", ...a], { cwd: __dirname, encoding: "utf-8", stdio: ["ignore", "pipe", "inherit"] }).trim();
const sources = () => python("-c", "import couverture; print(couverture.empreinte())");
const INTERDITS = /[Oo]rganisation|\b[Cc]lient|\b[Tt]enant|[Aa]bonnement|[Ss]uperadmin|undefined|\[object|NaN|—|null/;

// Dans la page : ce qui se voit, et ce qui cloche.
const REGARD = () => {
  const vu = (e) => { const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && e.checkVisibility({ visibilityProperty: true, contentVisibilityAuto: true }); };
  const lum = (c) => c.map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }).reduce((a, v, i) => a + v * [0.2126, 0.7152, 0.0722][i], 0);
  const rgb = (s) => s.match(/[\d.]+/g).map(Number);
  const fond = (e) => { const haut = e.getBoundingClientRect().top + scrollY; for (; e; e = e.parentElement) {
    // La bande sombre de l'ordinateur est peinte par le corps de la page : elle compte pour ce qui est posé dessus.
    const f = getComputedStyle(e), bande = e === document.body && f.backgroundImage.match(/gradient\((rgb\([^)]*\))/);
    if (bande) { const y = parseFloat(f.backgroundPositionY), h = parseFloat(f.backgroundSize.split(" ")[1]); if (haut >= y && haut < y + h) return rgb(bande[1]).slice(0, 3); }
    const c = rgb(getComputedStyle(e).backgroundColor); if (c[3] !== 0) return c.slice(0, 3); } return [255, 255, 255]; };
  const defauts = [], tous = (s) => [...document.querySelectorAll(s)].filter(vu), court = (e) => e.textContent.trim().slice(0, 40), L = document.documentElement.clientWidth;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const e = w.currentNode.parentElement, t = w.currentNode.textContent.trim();
    if (!t || !vu(e) || e.closest("script,style,svg,option,.lu")) continue;
    const s = getComputedStyle(e), a = lum(rgb(s.color).slice(0, 3)), b = lum(fond(e)), c = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    const grand = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && s.fontWeight >= 700);
    if (c < (grand ? 3 : 4.5)) defauts.push(`contraste ${c.toFixed(1)} : ${t.slice(0, 30)}`);
  }
  if (document.documentElement.scrollWidth > L) defauts.push("déborde " + document.documentElement.scrollWidth);
  for (const e of tous("#app *")) if (!e.closest("svg,.lu") && e.getBoundingClientRect().right > L + 1) { defauts.push(`sort de l'écran : ${e.tagName}.${e.className} ${court(e)}`); break; }
  for (const e of tous(".chiffre,dd,dt,p,h2,h3")) { const c = e.closest(".carte,.note"); if (c && e !== c && e.getBoundingClientRect().right > c.getBoundingClientRect().right - 8 && !e.closest(".lu")) { defauts.push("sort de sa carte : " + court(e)); break; } }
  for (const e of tous("button,label,nav a,.marque,.acp,.mandat,.titre,summary,h1,h2,h3")) if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== "inline" && !e.closest(".lu") && !e.matches(".lu")) defauts.push("coupé : " + court(e));
  for (const e of document.querySelectorAll("input:not([type=hidden]),select,textarea")) if (!e.labels?.length && !e.getAttribute("aria-label")) defauts.push("sans libellé : " + e.name);
  for (const e of tous("button,nav a,summary,select,.lien,.bouton")) if (e.getBoundingClientRect().height < 24) defauts.push("cible petite : " + court(e));
  const ids = [...document.querySelectorAll("[id]")].map((e) => e.id), double = ids.find((x, i) => ids.indexOf(x) !== i);
  if (double) defauts.push("identifiant double : " + double);
  if (document.querySelectorAll("h1").length !== 1) defauts.push("h1 : " + document.querySelectorAll("h1").length);
  // Un cul-de-sac : plus rien à toucher, hors de la consigne et de la bande de la maquette. Deux exceptions : la page du notaire (sans compte, il lit, puis redemande au syndic) et une page qui se charge, qui passe toute seule.
  if (etat.scene && etat.page !== "lien" && !document.querySelector('[data-etat="chargement"]') && !tous("#app a[href], #app button, #app summary, #boite button").some((e) => !e.closest(".guide, .bande"))) defauts.push("cul-de-sac : " + court(document.querySelector("h1") ?? document.body));
  // Les gestes proposés, comparés aux droits que le serveur a rendus. Rangés ou non, ils comptent.
  const libres = ["post_session", "delete_session", "post_activation", "post_moi_second_facteur", "put_moi_coordonnees", "post_moi_effacement"];
  let droits = null, admin = false;
  const lue = (op) => { try { return reponseDe(op, etat.lectures[op] ?? PERSONNES[etat.scene.qui][op]).corps; } catch { return null; } };
  if (etat.scene) { droits = lue("get_acps_acp")?.droits ?? []; admin = !!lue("get_moi")?.administrateur && !etat.scene.depannage; }
  const ops = [...new Set([...document.querySelectorAll("main [data-op]")].map((e) => e.dataset.op))];
  const horsDroit = ops.filter((o) => !libres.includes(o) && !(o.includes("acps_acp") ? droits.includes(o) : admin));
  const texte = document.body.innerText;
  return { defauts, horsDroit, texte, page: etat.page, etats: [...new Set(tous("[data-etat]").flatMap((e) => e.dataset.etat.split(/\s+/)))].filter(Boolean),
    lit: tous("[data-lit]").filter((e) => e.innerText.trim()).map((e) => e.dataset.lit), rendu: tous("[data-rendu]").filter((e) => e.innerText.trim()).map((e) => e.dataset.rendu),
    refus: tous("[data-refus]").map((e) => ({ op: e.dataset.refus, texte: e.innerText })), journal: JOURNAL.splice(0),
    gestes: [...document.querySelectorAll("main [data-cle]")].map((e) => [e.dataset.cle, e.dataset.op]) };
};
const lisse = (t) => t.replace(/\s+/g, " ");

(async () => {
  // Le site joué est toujours celui des sources : un site ancien porterait leur empreinte sans les montrer.
  const empreinte = sources();
  try { python("construire.py", path.resolve(site)); } catch { console.log("refusé : la construction échoue, rien n'est joué"); process.exit(1); }
  const s = await servir(path.resolve(site)), nav = await lancer(), trace = new Map(), essais = new Set();
  let regards = 0, refusJoues = 0;
  for (const largeur of [360, 1280]) {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur === 360 ? 740 : 860 }, reducedMotion: "reduce", locale: "fr-BE" }), p = await ctx.newPage();
    p.setDefaultTimeout(5000);
    let scene = { id: "menu", lot: "0", stories: [], qui: "", parcours: [], branches: [] }, role = "copro";
    const ligne = (page) => {
      const k = `${scene.id}/${page}`;
      if (!trace.has(k)) trace.set(k, { id: scene.id, lot: scene.lot, stories: scene.stories, qui: scene.qui, role, page, parcours: scene.parcours ?? [], branches: [], appels: [], etats: [], hors_droit: [], defauts: [] });
      return trace.get(k);
    };
    const ajoute = (l, x) => { if (!l.includes(x)) l.push(x); };
    const defaut = (t, page = scene.page) => ajoute(ligne(page ?? "menu").defauts, `${largeur} px, ${t}`);
    p.on("pageerror", (e) => defaut("erreur " + e.message)); p.on("console", (m) => m.type() === "error" && defaut("console " + m.text()));
    p.on("request", (r) => r.url().startsWith(s.base) || r.url().startsWith("data:") || defaut("appel hors du dossier " + r.url()));
    const calme = () => p.evaluate(() => calme());
    const regarde = async (quand, force) => {
      const r = await p.evaluate(REGARD), l = ligne(r.page ?? "menu"); regards++;
      for (const d of r.defauts) defaut(`${quand} : ${d}`, r.page ?? "menu");
      const m = r.texte.match(INTERDITS); if (m) defaut(`${quand} : mot « ${r.texte.slice(Math.max(0, m.index - 15), m.index + 25)} »`, r.page ?? "menu");
      for (const o of r.horsDroit) ajoute(l.hors_droit, o);
      // Un refus provoqué par le menu de la maquette ne prouve ni un état propre à l'histoire, ni une étape.
      if (!force) for (const e of r.etats) ajoute(l.etats, e);
      for (const a of r.journal) {
        const vu = a.refus ? r.refus.some((x) => x.op === a.op && a.refus.split(" | ").slice(1).every((t) => lisse(x.texte).includes(lisse(t)))) : r.lit.includes(a.op) || r.rendu.includes(a.op);
        const deja = l.appels.find((x) => x.route === a.route && x.refus === a.refus);
        if (deja) deja.vu ||= vu; else l.appels.push({ route: a.route, vu, refus: a.refus });
        if (force && a.op === force) r.vuForce = vu;
      }
      return r;
    };
    const ouvrir = async (id) => { await p.evaluate((x) => { location.hash = "#/"; return new Promise((ok) => setTimeout(ok, 0)).then(() => { location.hash = "#/t/" + x; }); }, id); await p.waitForFunction((x) => etat.scene?.id === x, id); };
    const soumettre = async (cle) => {
      const f = p.locator(cle.includes(":") ? `main form[data-cle="${cle}"]` : `main form[data-cle="${cle}"], main form[data-cle^="${cle}:"]`).first();
      if (!(await f.count())) { defaut("geste absent : " + cle); return false; }
      // Un repli peut en contenir un autre : on ouvre du plus large au plus proche.
      for (const d = f.locator("xpath=ancestor::details[not(@open)]"); await d.count();) await d.first().locator("> summary").click();
      await f.locator("[type=submit]").click(); return true;
    };
    const image = async (nom) => { if (images && (!seule || seule.includes(scene.id))) await p.screenshot({ path: path.join(images, `${largeur}-${nom}.png`), fullPage: true }); };

    await p.goto(s.base + "/index.html#/"); await calme(); await regarde("menu");
    const scenes = await p.evaluate(() => SCENES.map((x) => ({ ...x })));
    for (scene of scenes) {
      if (seule && !seule.includes(scene.id)) continue;
      try {
        await ouvrir(scene.id);
        // L'attente se regarde tout de suite, la page ensuite.
        if (scene.lent) await regarde("attente");
        await calme(); role = await p.evaluate(() => { try { return role(); } catch { return "copro"; } });
        const premier = await regarde("ouverture"); await image(scene.id);
        const vus = new Set(premier.gestes.map(([c]) => c.split(":")[0]));
        let n = 0, dernier = premier, derniere;
        for (const cle of scene.joue ?? []) {
          n++;
          // « =remettre|explication:sinistres|Texte » : remplir un champ, comme le ferait la personne.
          if (cle[0] === "=") { const [forme, nom, v] = cle.slice(1).split("|"), champ = p.locator(`main form[data-cle="${forme}"] [name="${nom}"]`); await (await champ.evaluate((e) => e.tagName === "SELECT") ? champ.selectOption(v) : champ.fill(v)); continue; }
          if (cle[0] === "!") {
            // « !piece:relevés » : le bouton dont le nom contient ce mot. Un aperçu ouvert se ferme par son propre bouton.
            const [faire, mot] = cle.slice(1).split(":"), quoi = `[data-faire="${faire}"]${mot ? `[data-nom*="${mot}"]` : ""}`, b = p.locator(`main ${quoi}, #boite ${quoi}`).first();
            for (const d = b.locator("xpath=ancestor::details[not(@open)]"); await d.count();) await d.first().locator("> summary").click();
            await b.click(); await calme(); dernier = await regarde("après " + cle); continue; }
          if (!(await soumettre(cle))) break;
          await regarde("envoi " + cle); await calme();
          dernier = await regarde("après " + cle); await image(`${scene.id}-${n}-${cle.split(":")[0]}`);
          if (!dernier.rendu.length && !dernier.refus.length) defaut("geste sans réponse : " + cle);
          derniere = cle;
        }
        // Une branche compte quand la scène est allée au bout.
        if (scene.branches && (n === (scene.joue ?? []).length)) for (const b of scene.branches) ajoute(ligne(scene.page).branches, b);
        if (sansRefus) continue;
        // Chaque refus du contrat, une fois par geste et par lecture.
        const refusDe = (op) => p.evaluate((o) => Object.entries(DONNEES.contrat[o].reponses).filter(([c]) => c >= "400").flatMap(([c, l]) => Object.keys(l).map((x) => `${c}/${x}`)), op);
        const lectures = await p.evaluate(() => [...document.querySelectorAll("select[data-force]")].map((e) => e.dataset.force));
        await ouvrir(scene.id); await calme(); const debut = await regarde("retour");
        const cibles = [...debut.gestes.filter(([, o]) => !o.startsWith("get_")).map(([c, o]) => [c, o]), ...lectures.filter((o) => o.startsWith("get_")).map((o) => [null, o])];
        for (const [cle, op] of cibles) for (const ref of await refusDe(op)) {
          const k = `${largeur} ${cle ? cle.split(":")[0] : scene.page} ${op} ${ref}`;
          if (essais.has(k)) continue;
          await ouvrir(scene.id); await calme(); await regarde("retour");
          if (!(await p.locator(`#force-${op}`).count())) continue;
          essais.add(k); refusJoues++;
          await p.evaluate(() => { document.querySelector(".guide details").open = true; });
          await p.locator(`#force-${op}`).selectOption(ref);
          if (cle) await soumettre(cle);
          await calme();
          const r = await regarde(`refus ${op} ${ref}`, op);
          if (!r.vuForce && op !== "get_acps") defaut(`refus invisible : ${op} ${ref}`);
        }
      } catch (e) { defaut("arrêt : " + e.message.split("\n")[0]); }
    }
    await ctx.close();
  }
  await nav.close(); s.fermer();
  const lignes = [...trace.values()].filter((l) => l.id !== "menu" || l.defauts.length), defauts = lignes.flatMap((l) => l.defauts.map((d) => `${l.id} : ${d}`)).concat(lignes.flatMap((l) => l.hors_droit.map((d) => `${l.id} : hors droits, ${d}`)));
  console.log(`${new Set(lignes.map((l) => l.id)).size} scènes, ${refusJoues} refus joués, ${regards} écrans contrôlés, ${defauts.length} défauts`);
  for (const d of defauts.slice(0, 60)) console.log(" - " + d);
  if (!seule && !sansRefus) {
    if (sources() !== empreinte) { console.log("refusé : une source a changé pendant le jeu, joue.json n'est pas écrit"); process.exit(1); }
    fs.writeFileSync(path.join(__dirname, "joue.json"), JSON.stringify({ empreinte, scenes: lignes }, null, 1) + "\n");
  }
  process.exit(defauts.length ? 1 : 0);
})();
