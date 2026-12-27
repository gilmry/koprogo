// Le faux serveur. Il tourne dans le navigateur, répond aux vraies routes, et ne connaît qu'une loi : le contrat.
// Une route absente, un corps invalide, un titre sans droit ou un en-tête manquant sont refusés.
// Il n'a pas de mémoire : ce que rend une route dépend de l'étape jouée (parcours.js).
const PREFIXE = "/api/v1", JOURNAL = [], AVANT = {};
let CONTRAT, D;

async function charger() {
  const lire = async (f) => { const r = await fetchReel(f); if (!r.ok) throw new Error(f + " " + r.status); return r.json(); };
  [CONTRAT, D] = await Promise.all([lire("../koprogo.openapi.json"), lire("situations.json")]);
  D.connus = new Set((JSON.stringify(CONTRAT.paths) + JSON.stringify(D.situations)).match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/g));
}

// --- Le contrat : routes, schémas, exemples ---
const suis = (n) => { while (n?.$ref) n = n.$ref.slice(2).split("/").reduce((a, k) => a[k], CONTRAT); return n; };
function trouve(methode, chemin) {
  const bouts = chemin.split("/");
  for (const [modele, verbes] of Object.entries(CONTRAT.paths)) {
    const m = modele.slice(PREFIXE.length).split("/"), p = {};
    if (!verbes[methode.toLowerCase()] || m.length !== bouts.length) continue;
    if (m.every((x, i) => (x[0] === "{" ? (p[x.slice(1, -1)] = decodeURIComponent(bouts[i])) : x === bouts[i])))
      return { route: `${methode} ${m.join("/")}`, op: verbes[methode.toLowerCase()], p };
  }
}
const exemplesDe = (op, statut) => { const c = op.responses[statut]?.content?.["application/json"]; return !c ? [] : "example" in c ? [c.example] : Object.values(c.examples ?? {}).map((e) => e.value); };
const opDe = (route) => { const [v, c] = route.split(" "); return CONTRAT.paths[PREFIXE + c][v.toLowerCase()]; };

const FORMATS = { uuid: /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i, date: /^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/, email: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
  "date-time": /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|[+-]\d\d:\d\d)$/ };
const estType = { object: (v) => v !== null && typeof v === "object" && !Array.isArray(v) && !(v instanceof Blob), array: Array.isArray, string: (v) => typeof v === "string" || v instanceof Blob,
  integer: Number.isInteger, number: (v) => typeof v === "number", boolean: (v) => typeof v === "boolean" };
/** Les écarts d'une valeur à son schéma, en chemins. Vide : la valeur est conforme. */
function ecarts(schema, v, ou = "corps") {
  const s = suis(schema), e = [];
  if (s.allOf) for (const x of s.allOf) e.push(...ecarts(x, v, ou));
  if (s.oneOf && s.oneOf.filter((x) => !ecarts(x, v, ou).length).length !== 1) e.push(ou + " : aucune forme permise");
  if (s.type && !estType[s.type](v)) return [...e, `${ou} : ${s.type} attendu`];
  if (s.enum && !s.enum.includes(v)) e.push(ou + " : valeur hors liste");
  if (typeof v === "string") {
    if (s.minLength > v.length) e.push(ou + " : trop court");
    if (s.pattern && !new RegExp(s.pattern, "u").test(v)) e.push(ou + " : forme refusée");
    if (FORMATS[s.format] && !FORMATS[s.format].test(v)) e.push(`${ou} : ${s.format} attendu`);
  }
  if (typeof v === "number" && (v < s.minimum || v > s.maximum)) e.push(ou + " : hors bornes");
  if (Array.isArray(v)) {
    if (v.length < s.minItems || v.length > s.maxItems) e.push(ou + " : nombre d'éléments");
    if (s.items) v.forEach((x, i) => e.push(...ecarts(s.items, x, `${ou}.${i}`)));
  } else if (estType.object(v)) {
    for (const k of s.required ?? []) if (!(k in v)) e.push(`${ou}.${k} : absent`);
    if (s.minProperties > Object.keys(v).length) e.push(ou + " : vide");
    for (const [k, x] of Object.entries(v)) if (s.properties?.[k]) e.push(...ecarts(s.properties[k], x, `${ou}.${k}`)); else if (s.additionalProperties === false) e.push(`${ou}.${k} : inconnu`);
  }
  return e;
}

// --- Qui a le droit : la matrice des rôles (droits.json), jamais une règle écrite ici ---
const COLONNE = { coproprietaire: "copro", membre_conseil: "conseil", commissaire_aux_comptes: "commissaire", syndic: "syndic", syndic_provisoire: "syndic", comptable_externe: "comptable", delegue: "delegue", admin: "admin", depannage: "depannage" };
const SEANCE = /^POST \/acps\/\{acp\}\/assemblees/, URGENT = /charges\/\{charge\}\/(validation|paiement)$/;
const ECHU = [SEANCE, URGENT, /^POST .*\/(charges|pieces|reprise|remise)$/];
// Ce que chaque pouvoir délégué laisse lire n'est écrit nulle part : lecture prudente (demande de changement).
const CONFIE = [[/^POST /, ["encoder"]], [/\/(charges|lots)$/, ["encoder", "lire_comptes"]], [/\/pieces/, ["encoder", "lire_comptes", "lire_dossier"]], [/(exercices|appels|contrats|decisions|preuve|regles|actes)/, ["lire_comptes"]], [/assemblees/, ["lire_assemblees"]]];
function permis(route, role, t, mandat) {
  const c = D.droits[route];
  if (!c) return !D.administratrice.includes(route) || role === "admin" || role === "depannage";
  if (t && ["a_confirmer", "a_venir"].includes(t.etat)) return false;
  if (t?.etat === "clos") return route.startsWith("GET") || /remise$/.test(route);
  if (t?.etat === "echu" && !route.startsWith("GET") && !ECHU.some((r) => r.test(route))) return false;
  const mot = c[COLONNE[role]];
  if (mot === "confié") { const p = CONFIE.find(([r]) => r.test(route)); return !p || p[1].some((x) => t.pouvoirs?.includes(x)); }
  if (mot === "partiel" && SEANCE.test(route)) return mandat === "absent";
  if (/remise$/.test(route)) return !!t?.passation;
  return ["oui", "soi", "partiel"].includes(mot);
}

// --- Répondre ---
const CLES = Object.fromEntries(Object.entries({ acps: "/acps", autre: "/acps/{autre}", acp: "/acps/{acp}", moi: "/moi", donnees: "/moi/donnees", echeances: "/moi/echeances", personnes: "/personnes", lien: "/liens/{jeton}",
  titres: "/acps/{acp}/titres", lots: "/acps/{acp}/lots", actes: "/acps/{acp}/actes-de-base", assemblees: "/acps/{acp}/assemblees", assemblee: "/acps/{acp}/assemblees/{assemblee}", decisions: "/acps/{acp}/decisions",
  preuve: "/acps/{acp}/preuve", exercice: "/acps/{acp}/exercices/{exercice}", charges: "/acps/{acp}/charges", appels: "/acps/{acp}/appels", contrats: "/acps/{acp}/contrats", litiges: "/acps/{acp}/litiges",
  mapart: "/acps/{acp}/ma-part", pieces: "/acps/{acp}/pieces", annonces: "/acps/{acp}/annonces", passation: "/acps/{acp}/passations/{passation}", regles: "/acps/{acp}/regles", vente: "/acps/{acp}/ventes/{vente}",
  depannages: "/acps/{acp}/depannages" }).map(([k, v]) => ["GET " + v, k]));
const jouee = () => etat.rejeu ?? scene();
function situation(nom) {
  if (!D.situations[nom]) throw new Error("Maquette : situation inconnue " + nom);
  return D.situations[nom].valeur;
}
/** Ce que l'étape prévoit pour une lecture : une situation écrite à la main, ou l'exemple du contrat (« = »). */
function prevue(cle, role) {
  const s = jouee(), m = monde(s.monde ?? "janvier"), q = cle + "@" + s.qui;
  return [s.donnees?.[cle], m[`${q}:${role}`], m[q], cle === "moi" ? PERSONNES[s.qui].moi : undefined, cle === "donnees" ? (s.qui === "nadia" ? "=" : "donnees_" + s.qui) : undefined, m[cle]].find((x) => x !== undefined) ?? "=";
}
const refusDe = (op, statut, code) => exemplesDe(op, statut).find((x) => !code || x.code === code) ?? opDe("POST /session").responses[statut]?.content["application/json"].example;
/** « POST /acps 422 » : le refus du contrat. Sinon, une situation écrite à la main. */
function lireRefus(nom) {
  const m = / (4\d\d)$/.exec(nom);
  return m ? { statut: Number(m[1]), corps: exemplesDe(opDe(nom.slice(0, -4)), m[1])[0] } : { statut: Number(D.situations[nom].statut), corps: situation(nom) };
}
let roleVu = null; // sous quel titre le dernier appel a été fait, pour la couverture
function repond(methode, url, entetes, corps) {
  const r = trouve(methode, url.pathname.slice(url.pathname.indexOf(PREFIXE) + PREFIXE.length));
  if (!r) return { statut: 404, corps: refusDe(opDe("GET /acps/{acp}"), 404), ecarts: ["route absente du contrat"] };
  const { route, op, p } = r, s = jouee(), non = (statut, code, e) => ({ route, statut, corps: refusDe(op, statut, code), ecarts: e });
  const ouverte = op.security?.length === 0, compte = PERSONNES[s.qui].moi;
  if (!ouverte && (s.deconnecte || !compte)) return non(401);
  if (Object.values(p).some((x) => FORMATS.uuid.test(x) && !D.connus.has(x))) return non(404);
  const moi = compte ? ((x) => x === "=" ? exemplesDe(opDe("GET /moi"), 200)[0] : situation(x))(prevue("moi")) : null;
  const t = moi?.titres.find((x) => x.identifiant === entetes["Titre-Id"]), role = t?.nature ?? (moi?.administrateur ? (s.depannage ? "depannage" : "admin") : "aucun");
  roleVu = role;
  // Ce que l'étape prévoit. Un refus prévu passe avant les contrôles généraux : il dit mieux pourquoi.
  const action = Object.keys(s.agir ?? {}).find((a) => AGIR[a]?.route === route), choix = s.agir?.[action] ?? [];
  const n = choix.findIndex((b) => !b.si || b.si(corps ?? {}, { p, le: etat.quand ?? s.le, titre: t?.identifiant, avant: AVANT }));
  if (etat.forcer && action) return { route, suite: null, ...lireRefus(etat.forcer) };
  if (choix[n]?.refus) return { route, suite: n, ...lireRefus(choix[n].refus) };
  const acpVue = p.acp && prevue("acp", role), mandat = acpVue ? (acpVue === "=" ? "en_cours" : situation(acpVue).etat_mandat) : null;
  if (!ouverte && !permis(route, role, t, mandat)) return non(403);
  if (t?.etat === "echu" && URGENT.test(route) && !corps?.motif_urgence) return { route, ...lireRefus("refus_non_urgent") };
  const manque = op.parameters?.map(suis).filter((x) => x.required && x.in === "header" && !entetes[x.name]).map((x) => x.name + " : en-tête absent") ?? [];
  const attendu = Object.values(op.requestBody?.content ?? {})[0]?.schema;
  if (attendu) manque.push(...ecarts(attendu, corps ?? {})); else if (corps) manque.push("corps : aucun attendu");
  if (manque.length) return { route, statut: 422, corps: refusDe(opDe("POST /session"), 422), ecarts: manque };
  AVANT[route] = corps;
  // Deux routes répondent autrement selon la demande : leur description le dit.
  const statut = route === "POST /activation" && corps.courriel ? 202 : route === "POST /moi/second-facteur" && corps.code ? 201 : Number(Object.keys(op.responses).find((x) => x[0] === "2"));
  if (methode !== "GET") return { route, statut, suite: n < 0 ? null : n, corps: choix[n]?.rend ? situation(choix[n].rend) : exemplesDe(op, statut)[0] };
  if (url.searchParams.has("piece") || op.responses[200].content["application/octet-stream"] && !op.responses[200].content["application/json"]) return { route, statut: 200, brut: "(contenu fictif)", type: "application/octet-stream" };
  if (entetes.Accept === "text/csv") return { route, statut: 200, suite: n < 0 ? null : n, brut: op.responses[200].content["text/csv"].example, type: "text/csv" };
  const nom = prevue(CLES[route], role);
  if (nom === null) return non(404);
  let v = nom === "=" ? exemplesDe(op, 200)[0] : situation(nom);
  if (url.searchParams.get("nom")) v = { ...v, elements: v.elements.filter((x) => x.nom.toLowerCase().includes(url.searchParams.get("nom").toLowerCase())) };
  return { route, statut: 200, suite: n < 0 ? null : n, corps: v };
}

// --- Prendre la place du réseau, pour ces routes-là seulement ---
const fetchReel = window.fetch.bind(window);
window.fetch = async (adresse, o = {}) => {
  const url = new URL(adresse, location.href);
  if (!url.pathname.includes(PREFIXE + "/")) return fetchReel(adresse, o);
  const methode = o.method ?? "GET", entetes = o.headers ?? {}, forme = o.body instanceof FormData;
  const corps = forme ? Object.fromEntries(o.body) : o.body ? JSON.parse(o.body) : undefined;
  roleVu = null;
  const r = repond(methode, url, entetes, corps);
  JOURNAL.push({ methode, chemin: url.pathname.slice(url.pathname.indexOf(PREFIXE)) + url.search, entetes, corps: forme ? Object.fromEntries(Object.entries(corps).map(([k, v]) => [k, v instanceof Blob ? "(fichier)" : v])) : corps,
    forme, route: r.route, statut: r.statut, ecarts: r.ecarts, ou: ouSuisJe(), page: etat.page, qui: jouee()?.qui, role: roleVu });
  const h = { "Content-Type": r.type ?? "application/json" };
  if (r.suite != null) h["Maquette-Suite"] = String(r.suite);
  return new Response([204].includes(r.statut) ? null : r.brut ?? JSON.stringify(r.corps), { status: r.statut, headers: h });
};
