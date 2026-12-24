// Le moteur de la maquette : où l'on est, quelles données on lit, ce que répond la fausse API.
const D = JSON.parse(document.getElementById("donnees").textContent);
const ROUTES = { acps: "GET /acps", acp: "GET /acps/{acp}", moi: "GET /moi", donnees: "GET /moi/donnees", echeances: "GET /moi/echeances", titres: "GET /acps/{acp}/titres",
  lots: "GET /acps/{acp}/lots", actes: "GET /acps/{acp}/actes-de-base", assemblees: "GET /acps/{acp}/assemblees", assemblee: "GET /acps/{acp}/assemblees/{assemblee}",
  decisions: "GET /acps/{acp}/decisions", preuve: "GET /acps/{acp}/preuve", exercice: "GET /acps/{acp}/exercices/{exercice}", charges: "GET /acps/{acp}/charges",
  appels: "GET /acps/{acp}/appels", contrats: "GET /acps/{acp}/contrats", litiges: "GET /acps/{acp}/litiges", mapart: "GET /acps/{acp}/ma-part", pieces: "GET /acps/{acp}/pieces",
  annonces: "GET /acps/{acp}/annonces", passation: "GET /acps/{acp}/passations/{passation}", lien: "GET /liens/{jeton}", regles: "GET /acps/{acp}/regles",
  vente: "/ventes", participants: "POST /acps/{acp}/participants/demandes",
  convocation: "POST /acps/{acp}/assemblees/{assemblee}/convocation", pv: "POST /acps/{acp}/assemblees/{assemblee}/proces-verbal", transfert: "POST /acps/{acp}/ventes/{vente}/transfert" };

const etat = { flux: null, etape: 0, page: "menu", titre: null, refus: null, fait: null, montrer: null, imprevu: null, reponse: null, choix: null, montrerOu: false };
let F = {};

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
    return { ...VISITE[quand], nom: undefined, qui, agir: {}, page: "accueil" };
  }
  return etat.flux == null ? null : FLUX[etat.flux].etapes[etat.etape];
}
function monde(nom) {
  const m = MONDES[nom];
  return m.de ? { ...monde(m.de), ...m } : m;
}
function donnee(cle) {
  const s = scene(), m = monde(s.monde);
  const nom = [s.donnees?.[cle], s.reponse?.[cle], m[cle + "@" + s.qui], cle === "moi" ? PERSONNES[s.qui].moi : undefined,
    cle === "donnees" ? (s.qui === "nadia" ? "=" : "donnees_" + s.qui) : undefined, m[cle]].find((x) => x !== undefined);
  if (nom === undefined) throw new Error(`Maquette : rien de prévu pour « ${cle} » (${s.qui}, ${s.monde})`);
  if (nom === null) return null;
  if (nom === "=") return D.exemples[cle === "vente" ? "GET /acps/{acp}/ventes/{vente}" : ROUTES[cle]];
  return situation(nom);
}
function situation(nom) {
  if (!D.situations[nom]) throw new Error("Maquette : situation inconnue " + nom);
  return D.situations[nom].valeur;
}
const reponse = (cle) => scene().reponse?.[cle] ? donnee(cle) : null;
const elements = (cle) => donnee(cle).elements;

// Un titre terminé ne sert plus, sauf au syndic sortant : le temps de transmettre le dossier.
const utiles = () => donnee("moi")?.titres.filter((x) => x.etat !== "clos" || x.passation) ?? [];
function titreCourant() {
  const t = utiles();
  return t.find((x) => x.identifiant === etat.titre) ?? t[0] ?? null;
}

// --- Les refus, tels que le contrat les écrit ---
const lireRefus = (cle) => D.refus[cle] ?? situation(cle);

// --- Aller quelque part ---
const adresse = () => etat.flux == null ? "#/" : `#/${libre() ? "libre" : etat.flux + 1}/${libre() ? etat.etape : etat.etape + 1}/${etat.page}`;
function efface() { Object.assign(etat, { refus: null, fait: null, montrer: null, imprevu: null, attendu: null, choix: null, montrerOu: false }); }
function aller(page, garde) {
  if (!garde) { etat.refus = etat.imprevu = etat.fait = etat.montrer = etat.attendu = null; etat.montrerOu = false; }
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
  if (change && avant?.qui !== e[n].qui) etat.titre = null;
  Object.assign(etat, { flux, etape: n });
  aller(change ? "entree" : e[n].page);
}
function depuisAdresse() {
  const [, f, n, page] = location.hash.split("/");
  const memeEtape = String(etat.flux === "libre" ? "libre" : etat.flux + 1) === f && String(libre() ? etat.etape : etat.etape + 1) === n;
  efface();
  if (!memeEtape) { F = {}; etat.titre = null; }
  if (f === "libre" && n) Object.assign(etat, { flux: "libre", etape: n, page: page || "accueil" });
  else if (FLUX[f - 1]?.etapes[n - 1]) Object.assign(etat, { flux: f - 1, etape: n - 1, page: page || "entree" });
  else Object.assign(etat, { flux: null, etape: 0, page: "menu" });
  dessine(true);
}

// --- Agir : la réponse est écrite dans le parcours, jamais calculée ici ---
const saisie = (action) => ({ ...(scene().saisie?.[action] ?? {}), ...(F[action] ?? {}) });
const convient = (si, f) => !si || Object.entries(si).every(([k, v]) => (f[k] ?? "") === v);
function agir(action, champs, detour) {
  F[action] = { ...F[action], ...champs };
  const s = scene();
  Object.assign(etat, { refus: null, fait: null, montrer: null, imprevu: null, attendu: null, montrerOu: false });
  const branches = s.agir?.[action];
  if (!branches) { etat.imprevu = { action, texte: "La maquette ne déroule pas cette action ici." }; return dessine(false, ".imprevu"); }
  const t = titreCourant();
  if (t?.nature === "coproprietaire" && utiles().length > 1 && action !== "choisir_titre") {
    etat.refus = { pour: action, ...lireRefus("POST /acps/{acp}/assemblees 403") };
    return dessine(false, ".refus");
  }
  const b = branches.find((x) => convient(x.si, saisie(action)));
  if (!b) { etat.imprevu = { action, texte: "La maquette n'a pas de réponse prête pour ces choix.", remettre: !!s.prevu?.[action] }; return dessine(false, ".imprevu"); }
  if (b.refus) {
    etat.refus = { pour: action, ...lireRefus(b.refus) };
    if (b.attendu && !detour) etat.attendu = b.attendu;
    return dessine(false, ".refus");
  }
  if (b.montrer) { etat.montrer = b.montrer; return dessine(false, ".resultat"); }
  if (action === "choisir_titre") etat.titre = champs.titre;
  const titre = etat.titre;
  etape(etat.flux, etat.etape + b.suite);
  etat.titre = scene().qui === s.qui ? titre : null;
  if (b.fait) { etat.fait = b.fait; dessine(true); }
}

// --- Dessiner ---
const boite = document.getElementById("boite");
function dessine(haut, vers) {
  const app = document.getElementById("app"), garde = document.activeElement?.id;
  app.innerHTML = plat(ecran()).replace(/ ([?!:;»§])/g, "\u00a0$1").replace(/« /g, "«\u00a0")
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
  if (c.name === "reponse_question") { etat.choix = Number(c.value); dessine(false); document.getElementById("rq" + c.value)?.focus(); return; }
  if (!form) return;
  F[form.dataset.agir] = { ...F[form.dataset.agir], ...lireForm(form) };
  for (const z of form.querySelectorAll("[data-si]")) { const [k, v] = z.dataset.si.split("="); z.hidden = !Object.entries(F[form.dataset.agir]).some(([a, b]) => (k === "*" || a === k) && b === v); }
  const zone = document.querySelector("[data-facade-vive]");
  if (zone) zone.innerHTML = plat(facadeVive(form.dataset.agir));
});
const FAIRE = {
  flux: (b) => etape(Number(b.dataset.flux), 0),
  commencer: () => aller(scene().page),
  suivant: () => etape(etat.flux, etat.etape + 1),
  precedent: () => etape(etat.flux, Math.max(0, etat.etape - 1)),
  menu: () => { efface(); F = {}; Object.assign(etat, { flux: null, etape: 0, titre: null }); aller("menu"); },
  visite: (b) => { efface(); F = {}; Object.assign(etat, { flux: "libre", etape: b.dataset.qui, titre: null }); aller("accueil"); },
  ou: () => {
    const s = scene(), action = Object.keys(s.agir ?? {})[0], page = s.cible ?? s.page;
    const visible = action && document.querySelector(`[data-agir="${action}"]`);
    if (!visible && etat.page !== page) aller(page);
    etat.montrerOu = true; montreOu();
  },
  detour: (b) => {
    const d = scene().detours[b.dataset.n], avant = F[d.action];
    if (etat.page !== (scene().cible ?? scene().page)) aller(scene().cible ?? scene().page);
    if (d.refus) { etat.refus = { pour: d.action, ...lireRefus(d.refus) }; return dessine(false, ".refus"); }
    F[d.action] = { ...(scene().prevu?.[d.action] ?? {}), ...d.saisie };
    agir(d.action, {}, true);
    F[d.action] = avant;
  },
  remettre: (b) => { F[b.dataset.action] = { ...scene().prevu[b.dataset.action] }; etat.imprevu = null; dessine(false, `form[data-agir="${b.dataset.action}"]`); },
  titres: () => choixTitre(),
  titre: (b) => { etat.titre = b.dataset.titre; boite.close(); aller(menuDe()[0]); },
  fermer: () => boite.close(),
  tous_pour: (b) => { const f = b.closest("form"); f.querySelectorAll('input[value="pour"]').forEach((r) => { r.checked = true; }); f.querySelector("input:checked").dispatchEvent(new Event("change", { bubbles: true })); },
};
window.addEventListener("popstate", depuisAdresse);
