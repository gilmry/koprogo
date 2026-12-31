// Le moteur : une scène, une personne, ce que le serveur répond. Tout vient des exemples du contrat, sans serveur.
const etat = { fil: "t", scene: null, page: null, vue: "", acp: null, lectures: {}, force: {}, repond: {}, recu: {}, refus: null, fait: null, retour: null, avis: null, envoi: null, saisie: {}, au: {}, avant: {}, nb: {} };
const SCENES = [], JOURNAL = [];
const LIRE_PIECE = "get_acps_acp_pieces_piece", DEPOSER = "post_acps_acp_pieces";
let occupe = 0, tour = 0, LUS = new Set();
const calme = () => new Promise((ok) => { const v = () => occupe ? setTimeout(v, 5) : ok(); setTimeout(v, 0); });
const attendre = async (ms) => { occupe++; await new Promise((ok) => setTimeout(ok, ms)); occupe--; };

// --- Du texte sûr ---
const echappe = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
class Brut { constructor(t) { this.t = t; } }
const plat = (v) => v == null || v === false ? "" : Array.isArray(v) ? v.map(plat).join("") : v instanceof Brut ? v.t : echappe(v);
const h = (s, ...v) => new Brut(s.reduce((a, m, i) => a + m + (i < v.length ? plat(v[i]) : ""), ""));

// --- Le serveur simulé ---
const route = (op) => `${DONNEES.contrat[op].verbe} ${DONNEES.contrat[op].chemin}`;
const reussite = (op) => Object.keys(DONNEES.contrat[op].reponses).find((s) => s[0] === "2");
/** « @situation », « 422/piece », « 422 » (premier exemple), ou rien (premier succès). */
function reponseDe(op, ref = reussite(op)) {
  if (ref[0] === "@") {
    const s = DONNEES.situations[ref.slice(1)];
    if (!s || s.op !== op) throw new Error(`Maquette : ${ref} n'est pas une réponse de ${op}`);
    return s;
  }
  const [statut, nom] = ref.split("/"), exemples = DONNEES.contrat[op].reponses[statut];
  const e = exemples && (nom ? exemples[nom] : Object.values(exemples)[0]);
  if (!e) throw new Error(`Maquette : ${op} ne rend pas ${ref}`);
  return { op, statut, corps: e.corps };
}
class Refuse extends Error { constructor(op, r) { super(r.corps.code); this.op = op; this.reponse = r; } }
const enTexte = (c) => [c.code, c.message, c.action].join(" | ");
const note = (op, r) => JOURNAL.push({ op, route: route(op), refus: r.statut >= "400" ? enTexte(r.corps) : null });
function lis(op) {
  const r = reponseDe(op, etat.force[op] ?? etat.lectures[op] ?? PERSONNES[etat.scene.qui][op]);
  if (!LUS.has(op)) { LUS.add(op); note(op, r); }
  if (r.statut >= "400") throw new Refuse(op, r);
  return r.corps;
}
const liste = (op) => lis(op).elements;
const surACP = (page) => page in PAGES_ACP;
/** Les gestes viennent des droits que le serveur rend avec l'ACP. Hors d'une ACP, l'administratrice a les siens. */
function peut(op) {
  if (/^(get|post|put|delete)_(acps_acp)/.test(op)) return lis("get_acps_acp").droits.includes(op);
  return lis("get_moi").administrateur;
}

// --- Où l'on est ---
const adresse = (page = etat.page, vue = etat.vue) => `#/${etat.fil}/${etat.scene.id}/${page}${vue ? "/" + vue : ""}`;
const lienVers = (page, vue = "") => adresse(page, vue);
function entre(s) {
  Object.assign(etat, { scene: s, page: s.page, vue: s.vue ?? "", lectures: { ...s.lectures }, force: {}, repond: Object.fromEntries(Object.entries(s.repond ?? {}).map(([k, v]) => [k, [...v]])),
    recu: {}, refus: null, fait: null, retour: null, panne: !!s.panne, coupee: !!s.coupee, reprise: false, titre: s.sous ?? null, avis: s.avis ?? null, envoi: null, saisie: {}, au: {}, avant: {}, nb: {}, verifie: false, preuve: null, suite: false, attendu: null, apercu: null, relecture: s.relecture ?? null, choixManque: false });
  if (s.session) etat.recu.post_session = reponseDe("post_session", s.session).corps;
}
async function lireAdresse() {
  const [, fil, id, page, vue] = location.hash.split("/");
  const s = SCENES.find((x) => x.id === id);
  if (!s) { etat.scene = null; return dessine(true); }
  const neuve = etat.scene !== s || !page;
  etat.fil = fil;
  if (neuve) entre(s);
  if (page) { if (!neuve && (page !== etat.page || (vue ?? "") !== etat.vue)) etat.refus = etat.fait = null; etat.page = page; etat.vue = vue ?? ""; }
  LUS = new Set();
  await charge(neuve && s.lent ? s.lent : 60);
}
async function charge(ms) {
  const mien = ++tour;
  document.getElementById("app").innerHTML = plat(enAttente()); window.scrollTo(0, 0);
  await attendre(ms);
  if (mien === tour) dessine(true);
}
/** Changer de page sans perdre la réponse qu'on vient de recevoir. */
function va(page, vue = "") {
  etat.page = page; etat.vue = vue;
  history.pushState(null, "", adresse());
  LUS = new Set();
}

// --- Dessiner ---
function typographie(t) {
  return t.replace(/ ([?!:;»§])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/>[^<]+/g, (x) => x.replace(/(\d) (?=\d{3}(?!\d)|h\b|€|%|[km]o\b|Mo\b|jours?\b)/g, "$1\u00a0"));
}
function dessine(haut, vers) {
  const app = document.getElementById("app"), boite = document.getElementById("boite"), garde = document.activeElement?.id;
  let page;
  page = etat.scene ? cadre(corpsDePage) : menu();
  app.innerHTML = typographie(plat(page));
  document.title = (app.querySelector("h1")?.textContent ?? "Maquette") + " · KoproGo, maquette";
  if (boite.open) boite.close();
  const cible = vers && app.querySelector(vers);
  if (cible) { cible.setAttribute("tabindex", "-1"); cible.focus({ preventScroll: true }); cible.scrollIntoView({ block: "center" }); }
  else if (haut) { window.scrollTo(0, 0); const t = app.querySelector("h1"); t?.setAttribute("tabindex", "-1"); t?.focus({ preventScroll: true }); }
  else if (garde) document.getElementById(garde)?.focus();
}
const corpsDePage = () => {
  if (etat.panne) return pagePanne();
  if (Object.hasOwn(PAGES, etat.page)) return PAGES[etat.page]();
  return pageInconnue();
};

// --- Un geste ---
async function geste(cle, op, valeurs) {
  if (etat.envoi) return;
  const nom = cle.split(":")[0], g = etat.scene.gestes?.[nom] ?? {}, commun = GESTES[nom] ?? {};
  etat.saisie[cle] = valeurs; etat.refus = etat.fait = null; etat.envoi = cle;
  dessine(false, `[data-cle="${cle}"] [type=submit]`);
  await attendre(g.lent ?? 60);
  const r = reponseDe(op, etat.force[op] ?? etat.repond[nom]?.shift() ?? g.rend ?? commun.rend);
  delete etat.force[op]; etat.envoi = null;
  // Une pièce jointe est d'abord déposée au dossier, puis citée par le geste.
  const depose = op !== DEPOSER && Object.keys(valeurs).some((k) => k.startsWith("fichier:") && k !== "fichier:acp" && valeurs[k]);
  if (depose) note(DEPOSER, reponseDe(DEPOSER));
  note(op, r);
  if (r.statut >= "400") {
    if (r.corps.code === "non_connecte") { etat.retour = { page: etat.page, vue: etat.vue }; va("connexion"); etat.avis = { ...r, etat: "session_finie" }; return dessine(true); }
    const ailleurs = refusConnu({ op, ...r }).page;
    if (ailleurs) { va(...ailleurs); return dessine(true); }
    etat.refus = { cle, op, ...r };
    // Clore arrête les téléphones même si la réponse est un avertissement (G24) : ce qui se lit a changé.
    if (r.corps.code === AVERTIR) Object.assign(etat.lectures, g.relu ?? {});
    return dessine(false, ".refus");
  }
  etat.recu[op] = r.corps; delete etat.saisie[cle];
  commun.avant?.(valeurs);
  Object.assign(etat.lectures, g.apres ?? {});
  if (op === "post_session") for (const k in etat.lectures) if (etat.lectures[k].startsWith("401")) delete etat.lectures[k];
  const dit = g.fait ?? commun.fait;
  let vers = g.vers ?? commun.vers;
  if (op === "post_session" && etat.retour) { vers = [etat.retour.page, etat.retour.vue]; etat.retour = null; etat.fait = { op, texte: "C'est bien vous. Votre saisie est gardée : recommencez." }; }
  else etat.fait = { op, cle, depose, mauvais: !!commun.mauvais?.(r.corps), texte: typeof dit === "function" ? dit(r.corps, valeurs) : dit };
  etat.avis = null; LUS = new Set();
  if (vers) va(...vers);
  dessine(true, vers ? null : commun.vise ?? ".fait");
}
function valeursDe(form) {
  const v = {};
  for (const e of form.elements) if (e.name && !(e.type === "radio" && !e.checked)) v[e.name] = e.type === "checkbox" ? e.checked : e.value;
  return v;
}

function demarrer() {
  addEventListener("hashchange", lireAdresse);
  document.addEventListener("submit", (e) => {
    const f = e.target.closest("form[data-cle]"); if (!f) return;
    e.preventDefault(); geste(f.dataset.cle, f.dataset.op, valeursDe(f));
  });
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-faire]"); if (!b) return;
    FAIRE[b.dataset.faire](b);
  });
  document.addEventListener("change", (e) => {
    const f = e.target.closest("form[data-cle]"); if (f) etat.saisie[f.dataset.cle] = valeursDe(f);
    // Le lot choisi décide des sommes proposées dessous (C19). Une liste seulement : redessiner après un champ perdrait le focus.
    if (e.target.matches('form[data-cle="c_recevoir"] select[name="lot"]')) return dessine();
    const tri = e.target.closest("select[data-tri]"); if (tri) { location.hash = lienVers(etat.page, tri.value); return; }
    const s = e.target.closest("select[data-force]"); if (!s) return;
    if (s.value) etat.force[s.dataset.force] = s.value; else delete etat.force[s.dataset.force];
    // Une lecture change tout de suite ; un geste attend qu'on l'envoie.
    if (s.dataset.force.startsWith("get_")) {
      LUS = new Set(); dessine(true);
      // Une lecture faite au toucher : on touche, pour voir la réponse choisie.
      const b = s.value && document.querySelector(s.dataset.force === LIRE_PIECE ? 'main [data-faire="piece"]:not([data-par])' : `main [data-lirait="${s.dataset.force}"]`);
      if (b) FAIRE[b.dataset.faire](b);
    }
  });
  lireAdresse();
}
