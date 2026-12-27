// Filme les parcours : le même joueur que le test, avec le commentaire incrusté et un doigt là où l'on appuie.
// NODE_PATH=<dossier qui contient playwright> CHROME=<navigateur> node filmer.js <commentaires.json> <dossier de travail> [parcours]
// Écrit des images et leur durée (concat), et films.json. filmer.sh en fait des MP4.
const fs = require("fs"), path = require("path"), { servir, joueur, lancer } = require("./joueur.js");
const VITRINE = path.join(__dirname, "../../../site-vitrine/vitrine/v1-apres-prd");
const [, , fichier, travail, seul] = process.argv, FILMS = JSON.parse(fs.readFileSync(fichier, "utf8"));
const L = 360, H = 740, BAS = 176;

const CADRE = (base) => `<!doctype html><html lang="fr"><meta charset="utf-8"><link rel="stylesheet" href="${base}/maquette/style.css"><style>
body{width:${L}px;height:${H}px;overflow:hidden;background:#15211c;position:relative}
iframe{border:0;width:${L}px;height:${H - BAS}px;display:block;background:#edf1ee}
#dit{position:absolute;left:0;right:0;bottom:0;height:${BAS}px;padding:12px 16px;color:#fff;background:#15211c;border-top:3px solid #ffcf5c}
#dit.non{border-color:#ff9d86}#dit.non .qui::before{content:"Refusé · ";color:#ffb3a1}
.qui{font-size:14px;font-weight:650;color:#ffcf5c;display:flex;justify-content:space-between;gap:10px;margin-bottom:6px}.non .qui{justify-content:flex-start}.non .qui i{margin-left:auto}.qui i{font-style:normal;color:#b9c9c1;font-weight:400;white-space:nowrap}
#texte{font-size:19px;line-height:1.36;font-weight:500;text-wrap:pretty}
#doigt{position:absolute;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgb(255 207 92/.45);border:3px solid #15211c;box-shadow:0 0 0 3px #ffcf5c;display:none}
#carte{position:absolute;inset:0;background:#14342b;color:#fff;padding:44px 24px 24px;display:flex;flex-direction:column;gap:14px}#carte[hidden]{display:none}
#carte .n{color:#ffcf5c;font-weight:700;font-size:18px}#carte h1{font-size:34px;line-height:1.12}#carte p{font-size:19px;line-height:1.4;color:#dbe6e0}#carte .facade{width:100%;margin-top:auto}#carte .pied{font-size:15px;color:#fff;border-top:2px dashed #fff;padding-top:12px}
</style><iframe src="${base}/maquette/"></iframe><div id="dit"><p class="qui"><span></span><i></i></p><p id="texte"></p></div><div id="doigt"></div><div id="carte"></div></html>`;

(async () => {
  const site = await servir(VITRINE), nav = await lancer(), films = [], defauts = [];
  for (const cle of Object.keys(FILMS)) {
    if (seul && seul !== cle) continue;
    const i = Number(cle) - 1, dit = FILMS[cle], ici = path.join(travail, cle);
    fs.rmSync(ici, { recursive: true, force: true }); fs.mkdirSync(ici, { recursive: true });
    const p = await nav.newPage({ viewport: { width: L, height: H }, deviceScaleFactor: 2, reducedMotion: "reduce", locale: "fr-BE" });
    p.setDefaultTimeout(5000); p.on("pageerror", (e) => defauts.push(`${cle} : ${e.message}`));
    await p.route("**/film.html", (r) => r.fulfill({ contentType: "text/html; charset=utf-8", body: CADRE(site.base) }));
    await p.goto(site.base + "/film.html");
    const f = p.frames().find((x) => x !== p.mainFrame());
    await f.waitForSelector(".menu");
    const images = [], texte = [];
    let t = 0, depuis = 0, lire = 0, k = 0, attente = null, vu = {}, courant = "", qui = "", rouge = false;
    const image = async (d) => { const nom = String(k++).padStart(4, "0") + ".png"; await p.screenshot({ path: path.join(ici, nom) }); images.push([nom, d]); t += d; };
    const tenir = async () => { const reste = lire - (t - depuis); if (reste > 0.05) await image(reste); };
    const dire = async (mots, non = false) => {
      await tenir();
      await p.evaluate(([m, q, n]) => { document.querySelector("#texte").textContent = m; document.querySelector(".qui span").textContent = n ? q[0].split(",")[0] : q[0]; document.querySelector(".qui i").textContent = q[1]; document.querySelector("#dit").className = n ? "non" : ""; }, [mots, qui, non]);
      const trop = await p.evaluate(() => { const d = document.querySelector("#dit"); return d.scrollHeight > d.clientHeight; });
      if (trop) defauts.push(`${cle} : commentaire coupé : ${mots}`);
      texte.push({ t: Math.round(t * 10) / 10, qui: qui[0], refus: non, texte: mots }); depuis = t; lire = 0.9 + mots.length / 17; rouge = non;
      await image(0.5);
    };
    // Montrer un endroit : la page glisse, comme sous un doigt.
    const voir = async (l) => {
      const y = await l.evaluate((e) => { const b = e.getBoundingClientRect(), s = document.scrollingElement, haut = 100, bas = innerHeight - 62;
        const h = Math.min(b.height, bas - haut); return b.top >= haut && b.top + h <= bas ? null : [s.scrollTop, Math.max(0, Math.min(s.scrollHeight - innerHeight, s.scrollTop + b.top - (haut + bas - h) / 2))]; });
      if (!y || Math.abs(y[0] - y[1]) < 4) return;
      for (const q of [0.15, 0.5, 0.85, 1]) { await f.evaluate((v) => scrollTo(0, v), y[0] + (y[1] - y[0]) * q); await image(1 / 12); }
      await image(0.35);
    };
    const doigt = async (l) => {
      const b = await l.boundingBox(); if (!b) return;
      await p.evaluate(([x, y]) => { const d = document.querySelector("#doigt"); d.style.cssText = `display:block;left:${x}px;top:${Math.min(y, 552)}px`; }, [b.x + Math.min(b.width / 2, 150), b.y + b.height / 2]);
      await image(0.45); await p.evaluate(() => { document.querySelector("#doigt").style.display = "none"; });
    };
    const etape = async (id) => {
      if (id === courant) return;
      if (attente) { await dire(attente); attente = null; }
      courant = id; const e = Number(id.split("-")[1]), x = dit[e]; vu[e] = { r: 0 };
      qui = await f.evaluate(([a, b]) => { const s = FLUX[a].etapes[b], q = PERSONNES[s.qui]; return [q.nom + ", " + q.role.replace(" de KoproGo", ""), b + 1 + " sur " + FLUX[a].etapes.length]; }, [i, e - 1]);
      qui[0] = qui[0][0].toUpperCase() + qui[0].slice(1);
      await dire(x.c); attente = x.f ?? null;
    };
    const montrer = async (m) => {
      const l = f.locator("main").getByText(m, { exact: false }).filter({ visible: true }).first();
      if (!(await l.count())) return defauts.push(`${courant} : rien à montrer pour « ${m} »`);
      await voir(l); await l.evaluate((e) => { e.style.outline = "4px solid #ffcf5c"; e.style.outlineOffset = "4px"; e.style.borderRadius = "4px"; });
    };
    const j = joueur(f, { film: true, note: (m) => defauts.push(`${courant} : ${m}`),
      avantClic: async (l) => { await voir(l); await doigt(l); }, apresClic: async () => image(0.7),
      avantChamp: async (l) => { await voir(l); },
      moment: async (quoi, id) => {
        if (quoi === "champ") return image(0.5);
        if (quoi === "fin") { if (attente) { await dire(attente); attente = null; } return tenir(); }
        if (quoi === "entree") { await f.addStyleTag({ content: ".guide,.imprevu{display:none!important}main,.entree{padding-top:16px}" }); await etape(id); return image(1); }
        const x = dit[Number(id.split("-")[1])], v = vu[Number(id.split("-")[1])];
        if (quoi === "debut") { await etape(id); return image(0.6); }
        if (quoi === "detour" || quoi === "refus") {
          const mots = x.r?.[v.r++]; if (!mots) return defauts.push(`${id} : refus sans commentaire`);
          await voir(f.locator(".refus, .resultat .rejete, .rejete").first()); await dire(mots, true); return tenir(); // le refus reste à l'écran le temps de le lire
        }
        if (quoi === "question") { if (x.montre) await montrer(x.montre); if (x.f) { if (x.montre) await tenir(); await dire(x.f); attente = null; } return tenir(); }
        if (quoi === "avance") { if (attente) { await dire(attente); attente = null; } return tenir(); }
        if (quoi === "piece") return image(1.8);
        if (quoi === "resultat" || quoi === "saisie" || quoi === "cible") return image(0.9);
      } });
    const nom = await f.evaluate((n) => ({ titre: FLUX[n].nom, court: FLUX[n].court, qui: FLUX[n].qui, dit: FLUX[n].dit, etapes: FLUX[n].etapes.length }), i);
    const dessin = await f.evaluate(() => document.querySelector(".facade").outerHTML);
    await p.evaluate(([x, n, d]) => { document.querySelector("#carte").innerHTML = `<span class="n">KoproGo · parcours ${n}</span><h1></h1><p></p><p class="a"></p>${d}<p class="pied">Maquette, données fictives. Il n'y a pas encore de logiciel derrière.</p>`; document.querySelector("#carte h1").textContent = x.titre; document.querySelector("#carte p").textContent = x.dit; document.querySelector("#carte .a").textContent = "Avec " + x.qui; }, [nom, cle, dessin]);
    await image(3.2);
    await f.evaluate((n) => { const b = document.querySelector(`[data-faire="flux"][data-flux="${n}"]`); b.click(); return calme(); }, i);
    await p.evaluate(() => { document.querySelector("#carte").hidden = true; });
    try { await j.parcours(i); } catch (e) { defauts.push(`${courant} : arrêt, ${e.message.split("\n").slice(0, 2).join(" ")}`); }
    await tenir();
    for (const [e, x] of Object.entries(dit)) if ((x.r?.length ?? 0) !== (vu[e]?.r ?? 0)) defauts.push(`${cle}-${e} : ${x.r?.length ?? 0} refus commentés, ${vu[e]?.r ?? "étape non jouée, 0"} joués`);
    await p.evaluate(() => { const c = document.querySelector("#carte"); c.hidden = false; c.querySelector("h1").textContent = "À vous d'essayer"; c.querySelectorAll("p")[0].textContent = "Le même parcours s'essaie dans la maquette, avec les mêmes personnes."; c.querySelector(".a").textContent = "Les règles montrées ici restent à relire par un juriste et un comptable."; });
    await image(3.5);
    fs.writeFileSync(path.join(ici, "liste.txt"), images.map(([n, d]) => `file '${n}'\nduration ${d.toFixed(3)}`).join("\n") + `\nfile '${images.at(-1)[0]}'\n`);
    fs.writeFileSync(path.join(ici, "film.json"), JSON.stringify({ n: Number(cle), ...nom, duree: Math.round(t), texte }));
    console.log(`${cle} ${nom.titre} : ${Math.round(t)} s, ${images.length} images`);
    await p.close();
  }
  await nav.close(); site.fermer();
  for (const d of defauts) console.log(" - " + d);
  process.exit(defauts.length ? 1 : 0);
})();
