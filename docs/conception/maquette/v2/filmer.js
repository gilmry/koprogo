// Filme un parcours de la maquette v2 : les scènes de films.js, le commentaire à l'écran, un doigt là où l'on appuie.
// NODE_PATH=<dossier de playwright> CHROME=<navigateur> node filmer.js <site construit> <dossier de travail> <parcours>
// Écrit des images et leur durée (concat), affiche.png et film.json. filmer.sh en fait un MP4.
// Un refus sans commentaire, un commentaire sans refus, un mot coupé ou une scène inconnue : défaut, et pas de film.
const fs = require("fs"), path = require("path"), { servir, lancer } = require("../joueur.js"), { FILMS, QUI } = require("./films.js");
const [site, travail, n] = process.argv.slice(2), film = FILMS[n], L = 360, H = 740, BAS = 140;

const CADRE = (base) => `<!doctype html><html lang="fr"><meta charset="utf-8"><link rel="stylesheet" href="${base}/style.css"><style>
body{margin:0;width:${L}px;height:${H}px;overflow:hidden;background:#15211c;position:relative}
iframe{border:0;width:${L}px;height:${H - BAS}px;display:block;background:#edf1ee}
#dit{box-sizing:border-box;position:absolute;left:0;right:0;bottom:0;height:${BAS}px;padding:12px 16px;color:#fff;background:#15211c;border-top:3px solid #ffcf5c}
#dit.non{border-color:#ff9d86}#dit.non .qui::before{content:"Refusé · ";color:#ffb3a1;white-space:pre}
.qui{font-size:14px;font-weight:650;color:#ffcf5c;display:flex;margin:0 0 6px}.qui i{margin-left:auto;font-style:normal;color:#b9c9c1;font-weight:400;white-space:nowrap}
#texte{margin:0;font-size:19px;line-height:1.36;font-weight:500;text-wrap:pretty}
#doigt{position:absolute;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgb(255 207 92/.45);border:3px solid #15211c;box-shadow:0 0 0 3px #ffcf5c;display:none;box-sizing:border-box}
#carte{box-sizing:border-box;position:absolute;inset:0;background:#14342b;color:#fff;padding:44px 24px 24px;display:flex;flex-direction:column;gap:14px}#carte[hidden]{display:none}
#carte>*{margin:0}#carte .n{color:#ffcf5c;font-weight:700;font-size:18px}#carte h1{font-size:34px;line-height:1.12;color:#fff}#carte p{font-size:19px;line-height:1.4;color:#dbe6e0}#carte .facade{width:100%;margin-top:auto}#carte p.pied{font-size:15px;color:#fff;border-top:2px dashed #fff;padding-top:12px}
</style><iframe src="${base}/index.html"></iframe><div id="dit"><p class="qui"><span></span><i></i></p><p id="texte"></p></div><div id="doigt"></div>
<div id="carte"><span class="n">KoproGo · version 2 · parcours ${n}</span><h1></h1><p></p><p class="a"></p><div class="d" style="margin-top:auto"></div><p class="pied">Maquette, données fictives. Il n'y a pas encore de logiciel derrière.</p></div></html>`;

(async () => {
  const s = await servir(path.resolve(site)), nav = await lancer(), ici = path.join(travail, String(n)), defauts = [], images = [], texte = [];
  fs.rmSync(ici, { recursive: true, force: true }); fs.mkdirSync(ici, { recursive: true });
  const p = await nav.newPage({ viewport: { width: L, height: H }, deviceScaleFactor: 2, reducedMotion: "reduce", locale: "fr-BE" });
  p.setDefaultTimeout(5000); p.on("pageerror", (e) => defauts.push(e.message));
  await p.route("**/film.html", (r) => r.fulfill({ contentType: "text/html; charset=utf-8", body: CADRE(s.base) }));
  await p.goto(s.base + "/film.html");
  const f = p.frames().find((x) => x !== p.mainFrame()), calme = () => f.evaluate(() => calme());
  await f.waitForSelector(".menu"); await f.evaluate(() => document.documentElement.classList.add("sans-guide"));

  let t = 0, depuis = 0, lire = 0, k = 0, qui = "", rang = "", scene = "";
  const image = async (d) => { const nom = String(k++).padStart(4, "0") + ".png"; await p.screenshot({ path: path.join(ici, nom) }); images.push([nom, d]); t += d; };
  const tenir = async () => { const reste = lire - (t - depuis); if (reste > 0.05) await image(reste); };
  // « Ce qu'on en dit.@@Un texte de l'écran » : pendant qu'on lit, la page glisse jusqu'à ce texte.
  const dire = async (tout, non = false) => {
    const [mots, repere] = tout.split("@@"); await tenir();
    const trop = await p.evaluate(([m, q, r, x]) => { const d = document.querySelector("#dit"); d.className = x ? "non" : ""; d.querySelector("#texte").textContent = m; d.querySelector("span").textContent = x ? q.split(",")[0] : q; d.querySelector("i").textContent = r;
      return d.scrollHeight > d.clientHeight || d.scrollWidth > d.clientWidth; }, [mots.replace(/ ([?!:;»€])/g, "\u00a0$1").replace(/(\d) (?=\d{3})/g, "$1\u00a0"), qui, rang, non]);
    if (trop) defauts.push(`commentaire coupé : ${mots}`);
    texte.push({ t: Math.round(t * 10) / 10, qui: qui.split(",")[0], refus: non, texte: mots }); depuis = t; lire = 0.9 + mots.length / 17;
    await image(0.5);
    if (repere) { await image(1); const l = f.locator("main").getByText(repere).filter({ visible: true }).first(); if (await l.count()) await voir(l); else defauts.push(`${scene} : « ${repere} » n'est pas à l'écran`); lire += 1.2; }
  };
  // Montrer un endroit : la page glisse, comme sous un doigt.
  const voir = async (l) => {
    const y = await l.evaluate((e) => { const b = e.getBoundingClientRect(), d = document.scrollingElement, haut = 110, bas = innerHeight - 76, h = Math.min(b.height, bas - haut);
      return e.closest("dialog") || (b.top >= haut && b.top + h <= bas) ? null : [d.scrollTop, Math.max(0, Math.min(d.scrollHeight - innerHeight, d.scrollTop + b.top - (haut + bas - h) / 2))]; });
    if (!y || Math.abs(y[0] - y[1]) < 4) return;
    for (const q of [0.15, 0.5, 0.85, 1]) { await f.evaluate((v) => scrollTo(0, v), y[0] + (y[1] - y[0]) * q); await image(1 / 12); }
    await image(0.35);
  };
  const toucher = async (l) => {
    await voir(l);
    const b = await l.boundingBox();
    await p.evaluate(([x, y]) => { document.querySelector("#doigt").style.cssText = `display:block;left:${x}px;top:${y}px`; }, [b.x + Math.min(b.width / 2, 150), b.y + b.height / 2]);
    await image(0.45); await p.evaluate(() => { document.querySelector("#doigt").style.display = "none"; });
    await l.click(); await calme();
    await image(0.6);
  };
  const ouvrir = async (l) => { for (const d = l.locator("xpath=ancestor::details[not(@open)]"); await d.count();) await toucher(d.first().locator("> summary")); };
  const agir = async (g) => {
    if (g[0] === "=") { const [forme, nom, v] = g.slice(1).split("|"), c = f.locator(`main form[data-cle="${forme}"] [name="${nom}"]`); await voir(c); await ((await c.evaluate((e) => e.tagName === "SELECT")) ? c.selectOption(v) : c.fill(v)); return image(0.9); }
    if (g[0] === "!") { const [faire, mot] = g.slice(1).split(":"), q = `[data-faire="${faire}"]${mot ? `[data-nom*="${mot}"]` : ""}`, b = f.locator(`main ${q}, #boite ${q}`).first(); await ouvrir(b); await toucher(b); return faire === "piece" ? image(0.9) : undefined; }
    const c = f.locator(g.includes(":") ? `main form[data-cle="${g}"]` : `main form[data-cle="${g}"], main form[data-cle^="${g}:"]`).first();
    await ouvrir(c); await voir(c); await image(0.8);
    await toucher(c.locator("[type=submit]"));
  };

  await p.evaluate(([x, d]) => { const c = document.querySelector("#carte"); c.querySelector("h1").textContent = x.titre; c.querySelector("p").textContent = x.dit; c.querySelector(".a").textContent = "Avec " + x.avec + "."; c.querySelector(".d").innerHTML = d; }, [film, await f.evaluate(() => document.querySelector(".facade").outerHTML)]);
  await image(3.4);
  try {
    for (const [i, [id, debut, ...suite]] of film.scenes.entries()) {
      scene = id;
      // Le commentaire d'avant se lit jusqu'au bout sur l'écran d'avant.
      await tenir();
      await f.evaluate((x) => { location.hash = "#/t/" + x; }, id); await f.waitForFunction((x) => etat.scene?.id === x, id); await calme();
      const joue = await f.evaluate(() => [etat.scene.qui, etat.scene.joue ?? []]), gestes = joue[1].filter((g) => g[0] !== "="), fin = suite.at(-1)?.montre ? suite.pop() : null;
      if (gestes.length !== suite.length) defauts.push(`${id} : ${gestes.length} gestes, ${suite.length} commentaires`);
      qui = QUI[joue[0]]; rang = `${i + 1} sur ${film.scenes.length}`;
      if (i === 0) await p.evaluate(() => { document.querySelector("#carte").hidden = true; });
      await dire(debut); await image(0.9);
      let r = 0;
      for (const g of joue[1]) {
        // On finit de lire avant que l'écran ne change.
        await tenir(); await agir(g);
        if (g[0] === "=") continue;
        const mots = suite[r++], refus = await f.evaluate(() => [...document.querySelectorAll("main .refus")].some((e) => e.checkVisibility()));
        const dit = mots?.[0] === "!";
        if (refus !== dit && !(mots == null && g === "!redonner")) defauts.push(`${id}, ${g} : ${refus ? "refus sans commentaire" : "commentaire de refus, sans refus"}`);
        if (mots) await dire(mots.replace(/^!/, ""), dit); else await image(0.5);
      }
      if (fin) { const l = f.locator("main").getByText(fin.montre).filter({ visible: true }).first(); await tenir(); await voir(l); await dire(fin.dit); }
      if (id === film.affiche) await p.screenshot({ path: path.join(ici, "affiche.png") });
    }
  } catch (e) { defauts.push(`${scene} : arrêt, ${e.message.split("\n").slice(0, 3).join(" ")}`); }
  await tenir();
  await p.evaluate(() => { const c = document.querySelector("#carte"); c.hidden = false; c.querySelector("h1").textContent = "À vous d'essayer"; c.querySelector("p").textContent = "Les mêmes écrans se touchent dans la maquette, avec les mêmes personnes."; c.querySelector(".a").textContent = "Ni juriste ni comptable n'ont encore relu ces règles."; });
  await image(3.5);
  if (!fs.existsSync(path.join(ici, "affiche.png"))) defauts.push("pas d'image d'attente");
  t += images.at(-1)[1]; // la dernière image est citée deux fois : l'encodeur la tient deux fois
  fs.writeFileSync(path.join(ici, "liste.txt"), images.map(([x, d]) => `file '${x}'\nduration ${d.toFixed(3)}`).join("\n") + `\nfile '${images.at(-1)[0]}'\n`);
  if (!defauts.length) fs.writeFileSync(path.join(ici, "film.json"), JSON.stringify({ n: Number(n), titre: film.titre, avec: film.avec, dit: film.dit, premiere: film.scenes[0][0], scenes: film.scenes.map((x) => x[0]), duree: Math.round(t), texte }, null, 1) + "\n");
  console.log(`${n} ${film.titre} : ${Math.round(t)} s, ${images.length} images, ${defauts.length} défauts`);
  for (const d of defauts) console.log(" - " + d);
  await nav.close(); s.fermer();
  process.exit(defauts.length ? 1 : 0);
})();
