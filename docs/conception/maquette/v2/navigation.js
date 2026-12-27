// Va d'écran en écran par les seuls liens de la maquette, comme une personne qui ne tape aucune adresse.
// NODE_PATH=<dossier de playwright> CHROME=<navigateur> node navigation.js <site construit> [--defaut lien|vue|impasse]
// Pour chaque scène : partir de « Mon compte », entrer par un titre, suivre tous les liens, et retrouver l'écran de la scène.
// Échoue si un écran ne s'atteint pas, s'il ne mène nulle part, si un lien offert mène à une page refusée, ou si une vue du code ne s'atteint jamais.
// Les seules entrées admises de l'extérieur : la première page, la connexion, et un lien reçu par courriel.
const path = require("path"), { servir, lancer } = require("../joueur.js");
const [site, ...reste] = process.argv.slice(2), defaut = reste[0] === "--defaut" ? reste[1] : null;

/** Dans la page : le tour complet d'une scène, dessiné avec les vraies fonctions de la maquette. */
const TOUR = async (id) => {
  const s = SCENES.find((x) => x.id === id), cle = (p, v) => p + (v ? "/" + v : ""), but = cle(s.page, s.vue ?? "");
  const vus = new Map(), refuses = [], forces = Object.values(s.lectures ?? {}).some((r) => /^4/.test(r));
  /** Dessine un écran et rend ses sorties : liens, choix d'un tri, et ce qu'un formulaire ouvre quand il réussit. */
  const sorties = (page, vue) => {
    Object.assign(etat, { page, vue, refus: null, fait: null, avis: null }); LUS = new Set(); dessine(true);
    const app = document.getElementById("app"), dehors = (e) => !e.closest(".guide, .bande"), nonce = app.querySelector("main [data-etat~=page_inconnue], main > .refus[data-refus]:not([data-etat=effacement_peut_etre_fait])");
    // Un encadré de refus seul dans la page dit une page fermée. Une exception, nommée : l'écran écrit pour dire ce refus-là.
    const l = [...app.querySelectorAll('a[href^="#/"]')].filter(dehors).map((a) => a.getAttribute("href").split("/").slice(3)).map(([p, v]) => [p, v ?? ""]);
    for (const x of app.querySelectorAll("select[data-tri]")) for (const o of x.options) l.push([page, o.value]);
    for (const f of [...app.querySelectorAll("form[data-cle]")].filter(dehors)) { const n = f.dataset.cle.split(":")[0], v = s.gestes?.[n]?.vers ?? GESTES[n]?.vers; if (Array.isArray(v)) l.push([v[0], v[1] ?? ""]);
      // Le refus joué par la scène peut, lui aussi, ouvrir un écran : c'est le même choix que dans `geste()`.
      for (const x of s.repond?.[n] ?? []) { const r = reponseDe(f.dataset.op, x), w = r.statut >= "400" && refusConnu({ op: f.dataset.op, ...r }).page; if (w) l.push(w); } }
    return { l, nonce: !!nonce, entrees: [...app.querySelectorAll('[data-faire="entrer"]')].map((b) => ({ ...b.dataset })) };
  };
  const suivre = (departs) => {
    const file = departs.map((d) => [...d, "le départ"]);
    while (file.length) {
      const [p, v, de] = file.shift(), k = cle(p, v); if (suivre.ici.has(k)) continue;
      suivre.ici.add(k); const { l, nonce } = sorties(p, v);
      if (nonce && !forces) refuses.push(`${de} -> ${k}`);
      vus.set(k, Math.max(vus.get(k) ?? 0, l.filter(([a, b]) => cle(a, b) !== k).length));
      if (!nonce) for (const [a, b] of l) file.push([a, b, k]);
    }
  };
  const neuf = () => { entre(s); suivre.ici = new Set(); };
  // Sans changer de titre : ce que la scène montre, depuis « Mon compte » et la connexion.
  neuf(); const { entrees } = sorties("moi", "");
  neuf(); suivre([["connexion", ""], ["moi", ""]]);
  // Un titre après l'autre : le bouton de « Mon compte » ouvre l'accueil, ou le dossier à remettre.
  for (const b of entrees) {
    const sien = (s.sous ?? null) === null || s.sous === b.titre;
    neuf(); if (!sien) continue;
    // Le vrai geste du bouton : il choisit le titre, et le serveur rend les droits de ce titre.
    if (s.sous) etat.titre = s.sous; else { FAIRE.entrer({ dataset: b }); }
    suivre([b.vue ? ["dossier", b.vue] : ["accueil", ""]]);
  }
  // Pendant un dépannage, la lecture s'ouvre par « Lire l'ACP », sur la page de l'ACP : contrôlé à part.
  if (s.depannage) { neuf(); suivre([["accueil", ""]]); }
  const depannage = s.depannageOuvert && !s.depannage && s.page === "administration" ? sorties("administration", "acp").l.some(([p]) => p === "accueil") : false;
  return { but, trouve: vus.has(but), vus: [...vus], refuses: [...new Set(refuses)], depannage };
};

(async () => {
  const s = await servir(path.resolve(site)), nav = await lancer(), p = await (await nav.newContext({ reducedMotion: "reduce" })).newPage(), erreurs = [];
  p.on("pageerror", (e) => erreurs.push(e.message));
  await p.goto(`${s.base}/index.html`); await p.evaluate(() => calme());
  // Trois défauts à planter, pour voir le contrôle échouer : un écran sans lien, une vue oubliée, une impasse.
  if (defaut === "lien") await p.evaluate(() => { window.dessineAvant = dessine; dessine = (...a) => { dessineAvant(...a); for (const x of document.querySelectorAll('a[href$="/moi/donnees"]')) x.remove(); }; });
  if (defaut === "vue") await p.evaluate(() => { ADMIN.oubliee = () => h`<h1>Oubliée</h1>`; });
  if (defaut === "impasse") await p.evaluate(() => { PAGES.plus = () => h`<h1>Plus</h1>`; const n = navigation; navigation = () => etat.page === "plus" ? null : n(); const t = tete; tete = () => etat.page === "plus" ? null : t(); });
  const scenes = await p.evaluate(() => SCENES.map((x) => ({ id: x.id, qui: x.qui, page: x.page, vue: x.vue ?? "", panne: !!x.panne, parcours: x.parcours ?? [], usage: x.usage })));
  const vues = await p.evaluate(() => [...Object.keys(PAGES).filter((x) => x !== "refus").map((x) => [x, ""]), ...Object.entries({ connexion: CONNEXION, administration: ADMIN, lots: PAGE_LOTS, assemblee: VUES, comptes: SOUS_PAGES }).flatMap(([n, o]) => Object.keys(o).map((v) => [n, v])), ["dossier", "passation"], ["moi", "donnees"]].map(([a, b]) => a + (b ? "/" + b : "")));
  const DEHORS = new Set(["entree", "connexion", "connexion/lien", "lien"]);
  const atteints = new Set(DEHORS), trous = [], bilan = new Map(); let parDepannage = false, joues = 0;
  for (const x of scenes) {
    if (x.panne || x.page === "refus") continue;
    const r = await p.evaluate(TOUR, x.id); joues++;
    parDepannage ||= r.depannage;
    const dehors = DEHORS.has(r.but);
    if (!r.trouve && !dehors) trous.push(`${x.id} : ${x.qui} n'atteint pas ${r.but}`);
    for (const [k, n] of r.vus) { atteints.add(k); if (!n) trous.push(`${x.id} : ${k} ne mène nulle part`); }
    for (const t of r.refuses) trous.push(`${x.id} : lien vers une page fermée, ${t}`);
    for (const n of x.parcours) { const c = `${n}`.padStart(2) + " " + x.qui, b = bilan.get(c) ?? [0, 0]; b[0]++; if (r.trouve || dehors) b[1]++; bilan.set(c, b); }
  }
  // D'un bout à l'autre : le menu, le premier écran, puis « Suite » jusqu'au dernier, par de vrais clics.
  const parcours = await p.evaluate(() => Object.keys(PARCOURS).map((n) => [n, ORDRE[n] ?? [], SCENES.filter((x) => x.parcours?.includes(Number(n))).map((x) => x.id)]));
  for (const [n, ordre, siens] of parcours) {
    const ecart = [...ordre.filter((x) => !siens.includes(x)), ...siens.filter((x) => !ordre.includes(x)), ...ordre.filter((x, i) => ordre.indexOf(x) !== i)];
    if (ecart.length) { trous.push(`parcours ${n} : l'ordre et les écrans ne disent pas la même chose, ${ecart.join(", ")}`); continue; }
    await p.goto(`${s.base}/index.html#/`); await p.evaluate(() => calme());
    const faits = [];
    for (let lien = `a[href="#/p${n}/${ordre[0]}"]`; ;) {
      const la = await p.evaluate((q) => { const a = document.querySelector(q); if (!a) return false; const d = a.closest("details"); if (d) d.open = true; return true; }, lien);
      if (!la) break;
      const avant = await p.evaluate(() => etat.scene?.id); await p.locator(lien).first().click();
      await p.waitForFunction((x) => etat.scene && etat.scene.id !== x, avant); await p.evaluate(() => calme());
      faits.push(await p.evaluate(() => etat.scene.id)); lien = ".guide a.avance";
    }
    if (faits.join() !== ordre.join()) trous.push(`parcours ${n} : arrêté après ${faits.at(-1) ?? "le menu"}, ${faits.length} écrans sur ${ordre.length}`);
    else console.log(`parcours ${n.padStart(2)}, du premier au dernier écran : ${faits.length} clics`);
  }
  if (!parDepannage) trous.push("« Lire l'ACP » n'ouvre l'accueil dans aucun dépannage");
  for (const v of new Set(vues)) if (!atteints.has(v)) trous.push(`orphelin : ${v}, écrit mais jamais atteint par un lien`);
  for (const e of new Set(erreurs)) trous.push("erreur : " + e);
  for (const [c, [n, ok]] of [...bilan].sort()) console.log(`parcours ${c} : ${ok} écrans sur ${n} atteints par les liens`);
  console.log(`${joues} scènes, ${new Set(vues).size} vues, ${trous.length} défauts`);
  for (const t of trous) console.log(" - " + t);
  await nav.close(); s.fermer(); process.exit(trous.length ? 1 : 0);
})().catch((e) => { console.error(e.message); process.exit(1); });
