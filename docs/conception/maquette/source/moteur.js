// Le moteur de la maquette : où l'on est, ce qu'on a lu du serveur, ce qu'il a répondu.
const etat = { flux: null, etape: 0, page: "menu", titre: null, refus: null, fait: null, resultat: null, imprevu: null, attendu: null, choix: null, montrerOu: false, recu: {}, quand: null, forcer: null, rejeu: null, cherche: "" };
let F = {}, CACHE = {}, enCours = 0, tour = 0;
const ouSuisJe = () => etat.flux == null ? "menu" : libre() ? "visite " + etat.etape : `${etat.flux + 1}.${etat.etape + 1}`;
/** Attendre que plus rien ne charge : pour les essais et les films. */
const calme = () => new Promise((ok) => { const v = () => enCours ? setTimeout(v, 4) : ok(); setTimeout(v, 0); });

// --- Du texte sûr ---
const echappe = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
class Brut { constructor(t) { this.t = t; } toString() { return this.t; } }
const plat = (v) => v == null || v === false ? "" : Array.isArray(v) ? v.map(plat).join("") : v instanceof Brut ? v.t : echappe(v);
const h = (s, ...v) => new Brut(s.reduce((a, m, i) => a + m + (i < v.length ? plat(v[i]) : ""), ""));

// --- Où l'on est ---
const libre = () => etat.flux === "libre";
function scene() {
  if (libre()) {
    const [quand, qui] = etat.etape.split("-");
    return { ...VISITE[quand], nom: undefined, qui, agir: {}, page: qui === "sofia" ? "administration" : "accueil" };
  }
  return etat.flux == null ? null : FLUX[etat.flux].etapes[etat.etape];
}
function monde(nom) {
  const m = MONDES[nom];
  return m.de ? { ...monde(m.de), ...m } : m;
}
/** Lire : ce qui n'est pas encore là se demande au serveur, puis la page se redessine. */
class Manque extends Error { constructor(promesse) { super("lecture en cours"); this.promesse = promesse; } }
function donnee(cle) {
  const chemin = LIRE[cle]();
  if (chemin === null) return null;
  const k = chemin + "#" + (cle === "moi" ? "" : titreCache()?.identifiant ?? "");
  if (!(k in CACHE)) { const la = CACHE; throw new Manque(appeler("GET", chemin).then((r) => { la[k] = r; })); }
  const r = CACHE[k];
  if (r.statut === 404) return cle === "autre" ? r.corps : null;
  if (!r.ok) throw new Error(`Maquette : lecture refusée, ${cle} (${r.statut}, ${ouSuisJe()}, ${etat.page})`);
  return r.corps;
}
const elements = (cle) => donnee(cle).elements;
/** Ce que le dernier geste a rendu, quand rien d'autre ne permet de le relire. */
const reponse = (action) => etat.recu[action] ?? null;

// Un titre terminé ne sert plus, sauf au syndic sortant : le temps de transmettre le dossier.
const utiles = () => PERSONNES[scene().qui].moi ? donnee("moi").titres.filter((x) => x.etat !== "clos" || x.passation) : [];
function titreCourant() {
  if (scene().depannage) return DEPANNAGE;
  const t = utiles();
  return t.find((x) => x.identifiant === etat.titre) ?? t[0] ?? null;
}
const DEPANNAGE = { nature: "depannage", etat: "en_cours", debut: "2027-03-12" };
/** Le titre, seulement si l'on sait déjà qui est là. */
const titreCache = () => { if (!("/moi#" in CACHE) || !scene() || !CACHE["/moi#"].ok) return null; const t = titreCourant(); return t === DEPANNAGE ? null : t; };
const estAdmin = () => scene().qui === "sofia" && !scene().depannage;
// Le contrat ne dit pas encore à l'écran ce qu'un titre permet. En attendant, la matrice des rôles le dit (demande de changement).
const droit = (route) => permis(route, estAdmin() ? "admin" : titreCourant()?.nature ?? "aucun", titreCourant(), route.includes("/assemblees") && !route.startsWith("GET") ? donnee("acp").etat_mandat : null);
const lit = (cle) => droit(ROUTE_DE[cle]);

// --- Aller quelque part ---
const adresse = () => etat.flux == null ? "#/" : `#/${libre() ? "libre" : etat.flux + 1}/${libre() ? etat.etape : etat.etape + 1}/${etat.page}`;
function efface() { Object.assign(etat, { refus: null, fait: null, resultat: null, imprevu: null, attendu: null, choix: null, montrerOu: false, cherche: "" }); CACHE = {}; }
function aller(page, garde) {
  if (!garde) { etat.refus = etat.imprevu = etat.fait = etat.resultat = etat.attendu = null; etat.montrerOu = false; }
  etat.page = page;
  if (location.hash !== adresse()) history.pushState(null, "", adresse());
  dessine(true);
}
function etape(flux, n) {
  const avant = scene();
  efface(); F = {};
  const e = FLUX[flux].etapes;
  if (n >= e.length) { Object.assign(etat, { flux, etape: e.length - 1 }); return aller("fin"); }
  const change = etat.flux !== flux || !avant || avant.qui !== e[n].qui || avant.le !== e[n].le;
  if (change) etat.recu = {};
  if (change && avant?.qui !== e[n].qui) etat.titre = null;
  Object.assign(etat, { flux, etape: n });
  aller(change ? "entree" : e[n].page);
}
function depuisAdresse() {
  const [, f, n, page] = location.hash.split("/");
  const memeEtape = String(etat.flux === "libre" ? "libre" : etat.flux + 1) === f && String(libre() ? etat.etape : etat.etape + 1) === n;
  efface();
  if (!memeEtape) { F = {}; etat.titre = null; etat.recu = {}; }
  if (f === "libre" && n) { Object.assign(etat, { flux: "libre", etape: n }); etat.page = page || scene().page; }
  else if (FLUX[f - 1]?.etapes[n - 1]) Object.assign(etat, { flux: f - 1, etape: n - 1, page: page || "entree" });
  else Object.assign(etat, { flux: null, etape: 0, page: "menu" });
  if (!Object.hasOwn(PAGES, etat.page)) etat.page = scene().page; // adresse mal recopiée : l'écran de l'étape
  dessine(true);
}

// --- Agir : envoyer au serveur, puis montrer ce qu'il a dit ---
const saisie = (action) => ({ ...(scene().saisie?.[action] ?? {}), ...(F[action] ?? {}) });
async function agir(action, champs, detour) {
  F[action] = { ...F[action], ...champs };
  Object.assign(etat, { refus: null, fait: null, resultat: null, imprevu: null, attendu: null, montrerOu: false });
  const s = scene(), branches = s.agir?.[action];
  if (action === "choisir_titre") {
    if (branches[0].titre !== champs.titre) { etat.imprevu = { action, texte: "Pour ce parcours, entrez avec l'autre titre." }; return dessine(false, ".imprevu"); }
    etape(etat.flux, etat.etape + 1); etat.titre = champs.titre; return dessine(true);
  }
  enCours++;
  let r;
  try { r = await jouer(action, saisie(action), detour?.corps); } finally { enCours--; }
  if (scene().le !== s.le || ouSuisJe() === "menu") return;
  const b = r.suite === null ? null : branches?.[r.suite];
  if (!r.ok) {
    etat.refus = { pour: action, objet: champs.charge ?? champs.titre, ...r.corps };
    if (b?.attendu && !detour) etat.attendu = b.attendu;
    return dessine(false, ".refus");
  }
  etat.recu[action] = r.corps ?? true;
  if (b?.rester) { etat.resultat = { action, corps: r.corps }; if (action === "chercher") etat.cherche = champs.nom; return dessine(false, ".resultat"); }
  if (action === "chercher" && !b) { etat.resultat = { action, corps: r.corps }; return dessine(false, "#trouvees"); }
  if (libre()) { CACHE = {}; etat.fait = FAIT_LIBRE[action] ?? "C'est accepté. Dans la visite, l'immeuble ne change pas."; etat.resultat = { action, corps: r.corps }; F[action] = {}; return dessine(true); }
  if (!b) { etat.imprevu = { action, texte: "KoproGo accepte, mais le parcours continue avec d'autres choix.", remettre: !!s.prevu?.[action] }; return dessine(false, ".imprevu"); }
  const titre = etat.titre;
  etape(etat.flux, etat.etape + 1);
  etat.titre = scene().qui === s.qui ? titre : null;
  if (b.fait) { etat.fait = b.fait; dessine(true); }
}
const FAIT_LIBRE = { exporter: "Le fichier est prêt pour votre tableur." };

// --- Dessiner ---
const boite = document.getElementById("boite");
async function dessine(haut, vers) {
  const mien = ++tour, app = document.getElementById("app"), garde = document.activeElement?.id;
  let texte;
  enCours++;
  try {
    const s = scene();
    // Une étape atteinte sans la précédente : on rejoue celle-ci, car sa réponse ne se relit nulle part.
    if (s?.rejoue && !etat.recu[s.rejoue.action] && !["entree", "fin"].includes(etat.page)) {
      const { action, corps } = s.rejoue;
      etat.rejeu = FLUX[etat.flux].etapes[etat.etape - 1];
      try { etat.recu[action] = (await jouer(action, {}, corps)).corps; } finally { etat.rejeu = null; }
      CACHE = {};
    }
    for (;;) try { texte = plat(ecran()); break; } catch (e) { if (!(e instanceof Manque)) throw e; await e.promesse; if (mien !== tour) return; }
  } finally { enCours--; }
  if (mien !== tour) return;
  app.innerHTML = texte.replace(/ ([?!:;»§])/g, "\u00a0$1").replace(/« /g, "«\u00a0")
    .replace(/>[^<]+/g, (x) => x.replace(/(\d) (?=\d{3}(?!\d)|h\b|€|%)/g, "$1\u00a0"));
  document.title = (app.querySelector("h1")?.textContent ?? "Maquette") + " · KoproGo, maquette";
  if (boite.open) boite.close();
  if (etat.montrerOu) montreOu();
  const cible = vers && app.querySelector(vers);
  if (cible) { cible.setAttribute("tabindex", "-1"); cible.focus({ preventScroll: true }); cible.scrollIntoView({ block: "center" }); }
  else if (haut) { window.scrollTo(0, 0); const t = app.querySelector("h1"); t?.setAttribute("tabindex", "-1"); t?.focus({ preventScroll: true }); }
  else if (garde) document.getElementById(garde)?.focus();
}
function montreOu() {
  const s = scene(), action = Object.keys(s.agir ?? {})[0];
  const la = action && document.querySelector(`[data-agir="${action}"]`);
  const menu = document.querySelector(`nav [data-page="${s.cible ?? s.page}"]`) ?? document.querySelector('nav [data-page="plus"]');
  const cible = la ? (la.matches("form") ? la.querySelector("[type=submit]") : la) : etat.page === (s.cible ?? s.page) ? document.querySelector(".question") : menu;
  if (!cible) return;
  cible.classList.add("ici");
  cible.scrollIntoView({ block: "center" });
}
const lireForm = (form) => Object.fromEntries([...form.elements].filter((c) => c.name && (c.type !== "radio" || c.checked))
  .map((c) => [c.name, c.type === "checkbox" ? (c.checked ? "oui" : "") : c.value.trim()]));

document.addEventListener("click", (ev) => {
  const b = ev.target.closest("[data-page],[data-agir]:not(form),[data-faire],[data-piece]");
  if (!b) return;
  if (b.dataset.page) { ev.preventDefault(); return aller(b.dataset.page); }
  if (b.dataset.piece) { ouvrePiece(b.dataset.piece, b.dataset.nom); return; }
  if (b.dataset.agir) return agir(b.dataset.agir, b.dataset.champs ? JSON.parse(b.dataset.champs) : {});
  FAIRE[b.dataset.faire]?.(b);
});
document.addEventListener("submit", (ev) => {
  ev.preventDefault();
  const f = ev.target;
  if (f.dataset.agir) agir(f.dataset.agir, lireForm(f));
});
document.addEventListener("change", (ev) => {
  const c = ev.target, form = c.closest("form[data-agir]");
  if (c.name === "reponse_question") { etat.choix = Number(c.value); dessine(false).then(() => document.getElementById("rq" + c.value)?.focus()); return; }
  if (!form) return;
  F[form.dataset.agir] = { ...F[form.dataset.agir], ...lireForm(form) };
  for (const z of form.querySelectorAll("[data-si]")) { const [k, v] = z.dataset.si.split("="); z.hidden = !Object.entries(F[form.dataset.agir]).some(([a, b]) => (k === "*" || a === k) && b === v); }
  if (form.dataset.agir === "voter" && etat.resultat) { etat.resultat = null; document.querySelector("form .resultat")?.remove(); }
  const zone = document.querySelector("[data-facade-vive]");
  if (zone) zone.innerHTML = plat(facadeVive(form.dataset.agir));
});
const FAIRE = {
  flux: (b) => etape(Number(b.dataset.flux), 0),
  commencer: () => aller(scene().page),
  suivant: () => etape(etat.flux, etat.etape + 1),
  precedent: () => etape(etat.flux, Math.max(0, etat.etape - 1)),
  menu: () => { efface(); F = {}; Object.assign(etat, { flux: null, etape: 0, titre: null, recu: {} }); aller("menu"); },
  visite: (b) => { efface(); F = {}; Object.assign(etat, { flux: "libre", etape: b.dataset.qui, titre: null, recu: {} }); aller(scene().page); },
  ou: () => {
    const s = scene(), action = Object.keys(s.agir ?? {})[0], page = s.cible ?? s.page;
    const visible = action && document.querySelector(`[data-agir="${action}"]`);
    if (!visible && etat.page !== page) aller(page);
    etat.montrerOu = true; montreOu();
  },
  // « Et si… » : la même demande, avec d'autres choix, une autre date ou un autre corps.
  detour: async (b) => {
    const d = scene().detours[b.dataset.n], avant = F[d.action], page = scene().cible ?? scene().page;
    F[d.action] = { ...(scene().prevu?.[d.action] ?? {}), ...d.saisie };
    enCours++;
    if (etat.page !== page) aller(page);
    await dessine(false);
    const la = document.querySelector(`[data-agir="${d.action}"]`), champs = la.matches("form") ? lireForm(la) : JSON.parse(la.dataset.champs);
    etat.quand = d.quand ?? null; etat.forcer = d.refus ?? null;
    try { await agir(d.action, champs, d); } finally { etat.quand = etat.forcer = null; enCours--; }
    F[d.action] = avant;
  },
  remettre: (b) => { F[b.dataset.action] = { ...scene().prevu[b.dataset.action] }; etat.imprevu = null; dessine(false, `form[data-agir="${b.dataset.action}"]`); },
  titres: () => choixTitre(),
  titre: (b) => { etat.titre = b.dataset.titre; boite.close(); aller(menuDe()[0]); },
  fermer: () => boite.close(),
  tous_pour: (b) => { const f = b.closest("form"); f.querySelectorAll('input[value="pour"]').forEach((r) => { r.checked = true; }); f.querySelector("input:checked").dispatchEvent(new Event("change", { bubbles: true })); },
};
window.addEventListener("popstate", depuisAdresse);
