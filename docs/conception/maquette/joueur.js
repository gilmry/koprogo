// Joue un parcours comme une personne : clics, champs, refus provoqués, détours, questions.
// Le test (derouler.js) et le film (filmer.js) se servent du même joueur : ce qu'on montre est ce qu'on vérifie.
const http = require("http"), fs = require("fs"), path = require("path");
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".json": "application/json", ".mp4": "video/mp4", ".jpg": "image/jpeg", ".vtt": "text/vtt; charset=utf-8" };

/** Un serveur de fichiers, sous un sous-chemin : comme le site publié. */
function servir(racine, sous = "/essai/sous-chemin") {
  const s = http.createServer((q, r) => {
    const u = decodeURIComponent(new URL(q.url, "http://x").pathname);
    let f = u.startsWith(sous + "/") ? path.join(racine, path.normalize(u.slice(sous.length))) : null;
    if (f && fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
    if (!f || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    const taille = fs.statSync(f).size, m = /bytes=(\d+)-(\d*)/.exec(q.headers.range ?? ""), a = m ? Number(m[1]) : 0, b = m && m[2] ? Number(m[2]) : taille - 1;
    r.writeHead(m ? 206 : 200, { "Content-Type": TYPES[path.extname(f)] ?? "application/octet-stream", "Content-Length": b - a + 1, "Accept-Ranges": "bytes", ...(m ? { "Content-Range": `bytes ${a}-${b}/${taille}` } : {}) });
    fs.createReadStream(f, { start: a, end: b }).pipe(r);
  });
  return new Promise((ok) => s.listen(0, "127.0.0.1", () => ok({ base: `http://127.0.0.1:${s.address().port}${sous}`, fermer: () => s.close() })));
}

/** p : la page Playwright, ou un cadre. o : ce que le test ou le film ajoute autour de chaque geste. */
function joueur(p, o = {}) {
  const rien = async () => {}, { note = (t) => { throw new Error(t); }, moment = rien, avantClic = rien, apresClic = rien, avantChamp = rien } = o;
  const calme = () => p.evaluate(() => calme());
  const page = () => p.evaluate(() => etat.page);
  const ou = () => p.evaluate(() => (etat.flux == null || etat.flux === "libre" ? "" : `${etat.flux + 1}-${String(etat.etape + 1).padStart(2, "0")}`));
  const clic = async (l) => { await avantClic(l); await l.click(); await calme(); await apresClic(l); };
  // La consigne ne se voit pas dans un film : le commentaire la remplace. Le geste reste le même.
  const guide = async (l) => { if (!o.film) return clic(l); await l.evaluate((e) => e.click()); await calme(); };
  const remplir = async (action, v) => {
    const f = p.locator(`form[data-agir="${action}"]`).first();
    if (!(await f.count())) return;
    for (const [k, x] of Object.entries(v)) {
      const c = f.locator(`[name="${k}"]`);
      if (!(await c.count())) { note(`champ ${k} absent de ${action}`); continue; }
      const t = await c.first().evaluate((e) => (e.tagName === "SELECT" ? "select" : e.type));
      const vise = t === "radio" ? f.locator(`[name="${k}"][value="${x}"]`) : c.first();
      const deja = await vise.evaluate((e, y) => (e.type === "radio" ? e.checked : e.type === "checkbox" ? e.checked === (y === "oui") : e.value === y), x);
      if (deja) continue;
      await avantChamp(vise);
      if (t === "radio") await vise.check();
      else if (t === "checkbox") await vise.setChecked(x === "oui");
      else if (t === "select") await vise.selectOption(x);
      else await vise.fill(x);
      await calme();
      await moment("champ");
    }
  };
  const envoyer = (action) => clic(p.locator(`form[data-agir="${action}"] [type=submit], button[data-agir="${action}"]`).first());
  // Par le menu, comme une personne : direct, sinon par « Plus ».
  const allerA = async (cible) => {
    if ((await page()) === cible) return;
    const l = p.locator(`nav [data-page="${cible}"]:visible, main [data-page="${cible}"]:visible`).first();
    if (await l.count()) await clic(l);
    else { await clic(p.locator('nav [data-page="plus"]:visible')); await clic(p.locator(`main [data-page="${cible}"]`).first()); }
    if ((await page()) !== cible) note("page non atteinte " + cible);
  };
  const plan = (i) => p.evaluate((n) => FLUX[n].etapes.map((e) => ({ page: e.page, cible: e.cible, prevu: e.prevu, bon: e.question?.bon, detours: (e.detours ?? []).length, attend: !e.agir && !e.question,
    agir: Object.entries(e.agir ?? {}).map(([a, l]) => [a, l.map((b) => ({ si: !!b.si, essai: b.essai, refus: !!b.refus, attendu: !!b.attendu, rester: !!b.rester }))]) })), i);

  async function parcours(i) {
    const b = { etapes: 0, gestes: 0, refus: 0, questions: 0 };
    for (const e of await plan(i)) {
      const id = await ou();
      if ((await page()) === "entree") { await moment("entree", id); await clic(p.locator('[data-faire="commencer"]')); }
      await moment("debut", id);
      for (let d = 0; d < e.detours; d++) {
        await guide(p.locator(`[data-faire="detour"][data-n="${d}"]`));
        if (!(await p.locator(".refus, .resultat .rejete").count())) note("détour sans refus");
        b.refus++; await moment("detour", id, d);
        if ((await ou()) !== id) note("le détour a changé d'étape");
      }
      if (e.cible) { await allerA(e.cible); await moment("cible", id); }
      let fini = false, reste = false;
      for (const [action, branches] of e.agir) {
        for (const br of branches.filter((x) => x.refus && x.essai)) {
          await remplir(action, br.essai); await envoyer(action);
          if (!(await p.locator(".refus").count())) note("refus attendu, rien : " + action);
          b.refus++; await moment("refus", id);
        }
        if (fini || branches.every((x) => x.refus && !x.attendu)) continue;
        if (e.prevu?.[action]) await remplir(action, e.prevu[action]);
        if (["voter", "ouvrir"].includes(action)) await moment("saisie", id);
        await envoyer(action); b.gestes++;
        if (branches.some((x) => x.attendu)) { b.refus++; await moment("refus", id); } else if (branches[0].rester) { reste = true; await moment("resultat", id); } else fini = true;
      }
      if (id === "4-09") {
        await clic(p.locator("details.ligne > summary").first()); await clic(p.locator(".dedans [data-piece]").first());
        if (!(await p.locator("dialog[open]").count())) note("pièce non ouverte");
        await moment("piece", id); await clic(p.locator('dialog [data-faire="fermer"]'));
      }
      if (id === "4-07") await clic(p.locator("details.ligne > summary").first());
      if (!fini && e.bon != null) {
        await moment("question", id);
        if (o.film) await guide(p.locator("#rq" + e.bon));
        else { await p.locator("#rq" + (e.bon ? 0 : 1)).check(); await calme(); await p.locator("#rq" + e.bon).check(); await calme(); }
        b.questions++;
        await moment("reponse", id);
      }
      if (!fini) { await moment("avance", id); await guide(p.locator(".avance")); }
      b.etapes++;
      if ((await page()) !== "fin" && (await ou()) === id) { note("étape bloquée"); await p.evaluate(() => { FAIRE.suivant(); return calme(); }); }
    }
    if ((await page()) !== "fin") note("le parcours ne finit pas");
    await moment("fin", `${i + 1}-fin`);
    return b;
  }
  return { parcours, clic, calme, page, ou, remplir, envoyer, allerA, plan };
}
const lancer = () => require("playwright").chromium.launch({ executablePath: process.env.CHROME || undefined, args: ["--lang=fr-BE"], env: { ...process.env, LANGUAGE: "fr", LANG: "fr_BE.UTF-8" } });
module.exports = { servir, joueur, lancer };
