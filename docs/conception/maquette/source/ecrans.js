// Les écrans. Ils montrent ce que le contrat rend. Ils ne calculent ni part, ni majorité, ni droit.

// --- Écrire les choses ---
const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
const jour = (d) => { const [a, m, j] = d.slice(0, 10).split("-").map(Number); return h`<span class="chiffre">${j === 1 ? "1er" : j} ${MOIS[m - 1]} ${a}</span>`; };
const jourSeul = (d) => String(jour(d)).replace(/<[^>]+>/g, "");
const heure = (d) => `${Number(d.slice(11, 13))} h${d.slice(14, 16) === "00" ? "" : " " + d.slice(14, 16)}`;
const nombre = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, "\u202f");
const euros = (c, signe) => { const a = Math.abs(c); return h`<span class="chiffre">${c < 0 ? "−" : signe && c > 0 ? "+" : ""}${nombre(Math.floor(a / 100))},${String(a % 100).padStart(2, "0")}\u00a0€</span>`; };
const prenom = (n) => n.split(" ")[0];
const et = (l) => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " et " + l.at(-1);
const art = (a, r) => h`<span class="article">${a ? `Code civil, article ${a}` : ""}${a && r ? " · " : ""}${r ? `règle ${r}` : ""}</span>`;
const marque = (texte, genre = "") => h`<span class="marque ${genre}">${texte}</span>`;
const vide = (titre, texte) => h`<div class="vide"><b>${titre}</b>${texte}</div>`;
const vers = (page, texte, fort) => h`<a href="#" data-page="${page}" class="${fort ? "bouton" : "lien"}">${texte}</a>`;
const lienPiece = (id, texte) => id ? h`<button type="button" class="lien" data-piece="${id}" data-nom="${texte}">${texte}</button>` : "";
/** Dans un parcours, les gestes de l'étape. En visite, ceux que le titre permet et que l'état des choses appelle. */
const ETAT = {
  activer: () => false, oublier: () => false, connecter: () => false, choisir_titre: () => false, revenir: () => false, detenir: () => false, inscrire_titre: () => false, figer: () => false,
  second_facteur: () => !!reponse("demander_secret"), encoder: () => titreCourant()?.etat !== "echu", encoder_urgence: () => titreCourant()?.etat === "echu",
  preparer: () => !elements("assemblees").some((a) => ["en_preparation", "convoquee", "ouverte"].includes(a.etat)),
  ...Object.fromEntries([["ajouter_point", "en_preparation"], ["inscrire_proposition", "en_preparation"], ["convoquer", "en_preparation"], ["ouvrir", "convoquee"], ["voter", "ouverte"], ["arriver", "ouverte"], ["seconde", "quorum_manque"]]
    .map(([a, etat]) => [a, () => ouverteA("assemblees") && donnee("assemblee").etat === etat])),
  rediger: () => ouverteA("assemblees") && donnee("assemblee").etat === "ouverte" && !scene().point, signer: () => ouverteA("assemblees") && donnee("assemblee").proces_verbal?.etat === "brouillon",
  ouvrir_vente: () => !donnee("vente"), remettre: () => donnee("passation")?.etat === "a_remettre", remettre_vente: () => donnee("vente")?.etat.endsWith("a_donner"), retirer_lien: () => !!donnee("vente")?.lien_expire_le,
  constater: () => donnee("vente")?.etat === "releves_donnes", depanner: () => !elements("depannages").length, finir_depannage: () => elements("depannages").length > 0,
  reprendre: () => titreCourant()?.etat === "en_cours" && !donnee("exercice").reprise,
};
const ouverteA = (cle) => lit(cle) && elements(cle).length > 0;
const peut = (action) => !!scene().agir?.[action] || (libre() && !!AGIR[action] && droit(AGIR[action].route) && (ETAT[action]?.() ?? true));

// --- Répondre : fait, refus, choix imprévu ---
const fait = () => etat.fait ? h`<p class="fait" role="status">${etat.fait}</p>` : "";
const boiteRefus = (r) => h`<div class="refus" role="alert"><p class="non">${r.message}</p><p class="faire">${r.action}</p>${r.regle || r.article ? art(r.article, r.regle) : ""}</div>`;
/** Plusieurs formulaires pareils sur une page : chacun porte l'objet qu'il vise. */
let OBJET = "";
const vise = (id, f) => { OBJET = id; try { return f(); } finally { OBJET = ""; } };
const cache = (nom, valeur) => h`<input type="hidden" name="${nom}" value="${valeur}">`;
function retour(action) {
  if (OBJET && etat.refus?.objet && etat.refus.objet !== OBJET) return "";
  if (etat.refus?.pour === action) return h`${boiteRefus(etat.refus)}${etat.attendu ? h`<div class="imprevu"><p>${etat.attendu}</p><button type="button" data-faire="suivant">Continuer le parcours</button></div>` : ""}`;
  if (etat.imprevu?.action === action) return h`<div class="imprevu" role="alert"><p>${etat.imprevu.texte}</p>${etat.imprevu.remettre ? h`<button type="button" data-faire="remettre" data-action="${action}">Remettre les choix prévus</button>` : ""}</div>`;
  return "";
}

// --- Saisir ---
const val = (action, nom, defaut = "") => saisie(action)[nom] ?? defaut;
function forme(action, titre, corps, bouton) {
  if (!peut(action)) return "";
  const f = formulaire(action, libre() ? "" : titre, corps, bouton), ici = etat.refus?.pour === action || etat.imprevu?.action === action || etat.resultat?.action === action;
  return libre() ? h`<details class="ligne geste"${ici ? h` open` : ""}><summary><b>${titre || bouton}</b><span class="ouvre"><span class="o">Ouvrir</span><span class="f">Fermer</span></span></summary><div class="dedans">${f}</div></details>` : f;
}
const formulaire = (action, titre, corps, bouton) => h`<form class="saisie" data-agir="${action}" novalidate>${titre ? h`<h2>${titre}</h2>` : ""}${corps}${retour(action)}<button type="submit" class="bouton fort">${bouton}</button></form>`;
function champ(action, nom, libelle, o = {}) {
  const id = `${action}-${nom}${OBJET.slice(-3)}`, v = val(action, nom, o.defaut), aide = o.aide ? h`<span class="aide" id="${id}-aide">${o.aide}</span>` : "", a = o.aide ? h` aria-describedby="${id}-aide"` : "";
  const c = o.choix ? h`<select id="${id}" name="${nom}"${a}>${o.choix.map(([k, t]) => h`<option value="${k}"${k === v ? h` selected` : ""}>${t}</option>`)}</select>`
    : o.long ? h`<textarea id="${id}" name="${nom}"${a}>${v}</textarea>`
    : h`<input id="${id}" name="${nom}" type="${o.type ?? "text"}" value="${v}"${a}${o.mode ? h` inputmode="${o.mode}"` : ""} autocomplete="off">`;
  return h`<div class="champ"${o.si ? h` data-si="${o.si}"` : ""}${o.cache ? h` hidden` : ""}><label for="${id}">${libelle}</label>${aide}${c}</div>`;
}
const fichier = (action, nom, libelle, doc, o = {}) => h`<div${o.si ? h` data-si="${o.si}"` : ""}${o.cache ? h` hidden` : ""}><label class="fichier"><input type="checkbox" id="${action}-${nom}${OBJET.slice(-3)}" name="${nom}"${val(action, nom) === "oui" ? h` checked` : ""}><span>${libelle}<small>${doc}</small></span></label></div>`;
const bouton = (action, texte, champs, fort = true) => !peut(action) ? "" : h`<div style="display:grid;gap:12px;justify-items:start">${retour(action)}<button type="button" class="bouton ${fort ? "fort" : ""}" data-agir="${action}" data-champs="${JSON.stringify(champs ?? {})}">${texte}</button></div>`;

// --- La façade : une fenêtre par lot ---
const LAMPES = { allume: ["#ffcf5c", "#15211c", ""], eteint: ["#35594d", "#fff", ""], moi: ["#ffcf5c", "#15211c", ""], pour: ["#1d5c45", "#fff", " ✓"], contre: ["#c4543c", "#fff", " ✕"], abstention: ["#dfe6e2", "#15211c", " –"], suspendu: ["#fff", "#96301c", " ?"] };
function facade(lots, lampe, dit) {
  const etages = {};
  for (const l of lots) (etages[l.numero[0]] ??= []).push(l);
  const gar = etages.G ?? []; delete etages.G;
  const noms = Object.keys(etages).sort().reverse(), H = 34, haut = 44, sol = haut + noms.length * H + 40;
  const carreau = (l, x, y, w, ht) => { const [f, t, s] = LAMPES[lampe(l)]; return h`<rect x="${x}" y="${y}" width="${w}" height="${ht}" rx="1.5" fill="${f}" stroke="#14342b" stroke-width="1.5"/>${ht > 22 ? "" : h`<path d="M${x + w / 2} ${y}v3M${x + w / 2} ${y + ht - 3}v3" stroke="#14342b"/>`}<text x="${x + w / 2}" y="${y + ht / 2 + 4}" fill="${t}">${l.numero}${s}</text>`; };
  return h`<svg class="facade" viewBox="0 0 320 ${sol}" role="img" aria-label="${dit}">
    <g fill="#2c5a4a"><circle cx="40" cy="${sol - 52}" r="27"/><circle cx="58" cy="${sol - 38}" r="19"/><circle cx="24" cy="${sol - 36}" r="17"/><rect x="37" y="${sol - 34}" width="5" height="34"/><circle cx="285" cy="${sol - 44}" r="23"/><circle cx="299" cy="${sol - 33}" r="15"/><rect x="283" y="${sol - 28}" width="5" height="28"/></g>
    <path d="M82 ${haut - 6} 104 14h112l22 ${haut - 20}z" fill="#96301c"/><rect x="196" y="4" width="14" height="22" fill="#d8dfda"/>
    <rect x="88" y="${haut - 6}" width="144" height="${sol - haut + 6}" fill="#e6ebe5"/>
    ${noms.map((n, i) => etages[n].map((l, j) => carreau(l, 98 + j * 66, haut + 3 + i * H, 58, 21)))}
    <path d="M88 ${sol - 40}h144" stroke="#b5c2ba" stroke-width="2"/>
    ${gar.map((l, j) => carreau(l, j ? 182 : 94, sol - 30, 44, 30))}<rect x="148" y="${sol - 33}" width="24" height="33" rx="12" fill="#14342b"/><circle cx="166" cy="${sol - 13}" r="1.6" fill="#ffcf5c"/>
  </svg>`;
}
const cle = (...l) => h`<p class="facade-cle">${l.map(([c, t]) => h`<span style="--c:${LAMPES[c][0]}">${t}</span>`)}</p>`;
const lotsDe = (noms) => new Set(noms);
const mesLots = () => { const moi = donnee("moi").personne; return lit("lots") ? elements("lots").filter((l) => l.titulaires?.some((t) => t.personne === moi)).map((l) => l.numero) : []; };
/** Qui prend part à l'assemblée : lu dans les lots. Pour un lot à plusieurs, la personne qui parle pour lui. */
function participants() {
  const r = new Map();
  for (const l of elements("lots")) for (const t of l.titulaires ?? []) {
    if (l.titulaires.length > 1 && l.mandataire !== t.personne) continue;
    const p = r.get(t.personne) ?? r.set(t.personne, { personne: t.personne, nom: t.nom, lots: [], poids: [] }).get(t.personne);
    p.lots.push(l.numero); p.poids.push(`${l.numero} ${l.quotites}`);
  }
  return [...r.values()];
}

// --- Le cadre : ACP, mandat et titre toujours visibles ---
const NAV = { syndic: ["accueil", "assemblees", "comptes", "dossier", "registre", "titres", "lots"], coproprietaire: ["accueil", "ma-part", "assemblees", "registre", "comptes", "dossier", "titres", "lots"],
  membre_conseil: ["accueil", "assemblees", "comptes", "dossier", "registre", "titres", "lots"], commissaire_aux_comptes: ["accueil", "comptes", "dossier", "registre", "assemblees", "titres", "lots"], comptable_externe: ["accueil", "comptes", "registre", "dossier", "titres", "lots"],
  delegue: ["accueil", "comptes", "titres"], admin: ["administration", "titres", "lots"], depannage: ["accueil", "comptes", "registre", "dossier", "assemblees", "titres", "lots"], sortant: ["dossier", "titres"], aucun: ["moi"] };
const cleNav = (t) => t.etat === "clos" ? "sortant" : t.nature;
const nomTitre = (t) => t.nature === "depannage" ? "Dépannage, lecture seule" : MOTS.titre[t.nature] + (t.etat === "clos" ? ", mandat terminé" : "");
const PARENT = { assemblee: "assemblees", vente: "dossier" };
function menuDe() {
  const s = scene();
  if (estAdmin()) return s.monde === "avant" ? ["administration"] : NAV.admin;
  const t = titreCourant();
  return t ? NAV[cleNav(t)] : NAV.aucun;
}
function tete() {
  const s = scene();
  if (["connexion", "activation", "introuvable"].includes(etat.page)) return h`<header class="tete"><p class="acp">KoproGo</p></header>`;
  if (etat.page === "lien") return h`<header class="tete"><p class="acp">${donnee("lien").acp}</p><p class="titre">Dossier remis par lien, sans compte</p></header>`;
  const admin = estAdmin(), t = titreCourant();
  if ((admin && etat.page === "administration") || (!admin && !t) || etat.page === "moi" ) return h`<header class="tete"><p class="acp">KoproGo</p><p class="titre">${admin ? "Vous agissez comme administratrice" : donnee("moi").nom}</p></header>`;
  const a = donnee("acp"), plusieurs = !admin && utiles().length > 1;
  const texte = admin ? h`Vous agissez comme <b>administratrice</b>` : h`Vous agissez comme <b>${nomTitre(t).toLowerCase()}</b>`;
  return h`<header class="tete"><p class="acp">${a.nom_usuel}</p><p class="mandat ${a.etat_mandat}">${MOTS.mandat[a.etat_mandat]}</p>${plusieurs ? h`<button type="button" class="titre" data-faire="titres">${texte}</button>` : h`<p class="titre">${texte}</p>`}</header>`;
}
function nav() {
  if (["connexion", "activation", "lien", "introuvable"].includes(etat.page)) return "";
  const m = menuDe();
  if (m.length < 2) return "";
  const ici = PARENT[etat.page] ?? etat.page, reste = m.length > 5;
  const cache = (p, i) => reste && i > 3;
  const plus = reste && (m.indexOf(ici) > 3 || ici === "plus");
  return h`<nav class="menu-bas" aria-label="Pages de l'ACP">${m.map((p, i) => h`<a href="#" data-page="${p}" class="${cache(p, i) ? "large" : ""}"${p === ici ? h` aria-current="page"` : ""}>${MOTS.page[p]}</a>`)}${reste ? h`<a href="#" data-page="plus" class="plus"${plus ? h` aria-current="page"` : ""}>Plus</a>` : ""}</nav>`;
}
function choixTitre() {
  const t = utiles(), ici = titreCourant();
  boite.innerHTML = plat(h`<div><h2 id="boite-titre">Agir avec quel titre ?</h2><p class="doux">Ce que vous pouvez faire dépend du titre.</p>${t.map((x) => h`<button type="button" class="option" data-faire="titre" data-titre="${x.identifiant}" aria-pressed="${x === ici}"><b>${nomTitre(x)}</b><span class="doux">${dates(x)}</span></button>`)}<button type="button" class="lien" data-faire="fermer">Annuler</button></div>`);
  boite.showModal();
}
async function ouvrePiece(id, nom) {
  enCours++;
  let r;
  try { r = await (etat.page === "lien" ? appeler("GET", `/liens/${JETON}?piece=${id}`) : appeler("GET", `/acps/${acpId()}/pieces/${id}`)); } finally { enCours--; }
  if (!r.ok) { boite.innerHTML = plat(h`<div><h2 id="boite-titre">${nom}</h2>${boiteRefus(r.corps)}<button type="button" class="bouton" data-faire="fermer">Fermer</button></div>`); return boite.showModal(); }
  const p = (etat.page !== "lien" && Object.entries(CACHE).find(([k]) => k.includes("/pieces#"))?.[1].corps.elements || []).find((x) => x.identifiant === id);
  boite.innerHTML = plat(h`<div><h2 id="boite-titre">${p ? MOTS.piece[p.nature] : nom}</h2>${p ? h`<p class="doux">${p.nom}, déposé le ${jour(p.deposee_le)}</p>` : ""}<div class="feuille" aria-label="Aperçu fictif"><i></i><i></i><i></i><i></i><i></i><i></i><p class="doux petit">Maquette : le contenu de la pièce n'est pas montré.</p></div><button type="button" class="bouton" data-faire="fermer">Fermer</button></div>`);
  boite.showModal();
}

// --- La maquette : bandeau, mission ---
const bande = () => h`<div class="bande"><span>Maquette, données fictives</span>${etat.flux == null ? "" : h`<button type="button" data-faire="menu">Tous les parcours</button>`}</div>`;
function guide() {
  const s = scene();
  if (libre()) return h`<aside class="guide" aria-label="Guide de la maquette"><p class="pas">Visite libre, ${PERSONNES[s.qui].nom}</p><p>${s.dit} Ouvrez ce que vous voulez. KoproGo vérifie votre titre et la forme de vos demandes. Les refus de règle, eux, se jouent dans les parcours.</p></aside>`;
  const fl = FLUX[etat.flux], q = s.question, juste = q && etat.choix === q.bon;
  const fini = etat.attendu || juste || (!q && !s.agir);
  return h`<aside class="guide" aria-label="Guide de la maquette"><p class="pas">${fl.court}, étape ${etat.etape + 1} sur ${fl.etapes.length}${s.heure ? `, ${s.heure}` : ""}</p><p class="but">${s.but}</p>
    ${q ? h`<fieldset class="question"><legend>${q.texte}</legend>${q.choix.map((c, i) => h`<label><input type="radio" name="reponse_question" id="rq${i}" value="${i}"${etat.choix === i ? h` checked` : ""}><span>${c}</span></label>`)}${etat.choix == null ? "" : h`<p role="status"><b>${juste ? q.juste : "Pas tout à fait. " + q.faux}</b></p>`}</fieldset>` : ""}
    ${etat.attendu ? h`<p role="status"><b>${etat.attendu}</b></p>` : ""}
    ${fini ? h`<button type="button" class="avance" data-faire="suivant">Continuer</button>` : ""}
    <div class="outils">${fini || q ? "" : h`<button type="button" data-faire="ou">Où appuyer ?</button>`}${(s.detours ?? []).map((d, i) => h`<button type="button" data-faire="detour" data-n="${i}">${d.texte}</button>`)}${etat.etape ? h`<button type="button" data-faire="precedent">Étape d'avant</button>` : ""}${fini ? "" : h`<button type="button" data-faire="suivant">Passer</button>`}</div></aside>`;
}

function ecran() {
  if (etat.page === "menu") return PAGES.menu();
  if (etat.page === "entree") return h`${bande()}${PAGES.entree()}`;
  if (etat.page === "fin") return h`${bande()}${PAGES.fin()}`;
  const p = PAGES[etat.page];
  if (!p) throw new Error("Maquette : page inconnue " + etat.page);
  const corps = p(), n = nav();
  return h`${bande()}<div class="cadre ${plat(n) ? "" : "nu"}">${tete()}${guide()}${n}<main>${fait()}${corps}</main></div>`;
}

// --- Des morceaux partagés ---
const dates = (t) => t.fin ? h`du ${jour(t.debut)} au ${jour(t.fin)}` : h`depuis le ${jour(t.debut)}`;
const tuile = (d) => h`<div class="jour"><b>${Number(d.slice(8, 10))}</b><span>${MOIS[Number(d.slice(5, 7)) - 1].slice(0, 5).replace("janvi", "janv.").replace("févri", "févr.").replace("avril", "avril").replace("juill", "juil.").replace("septe", "sept.").replace("octob", "oct.").replace("novem", "nov.").replace("décem", "déc.")}</span></div>`;
const PAGE_DE = { [I(10)]: "assemblee", [I(18)]: "comptes", [I(16)]: "comptes", [I(250)]: "comptes", [I(28)]: "dossier", [I(29)]: "vente" };
const aide = (titre, texte) => h`<details class="ligne"><summary><span>${titre}</span><span class="ouvre"><span class="o">Lire</span><span class="f">Fermer</span></span></summary><div class="dedans">${texte}</div></details>`;

function blocMandat() {
  const a = donnee("acp"), s = scene(), syndic = elements("titres").find((t) => t.nature === "syndic" && t.identifiant === a.syndic);
  if (a.etat_mandat === "absent") return h`<div class="note grave"><h2>L'ACP n'a pas de syndic</h2><p>Aucun paiement ne part. Les copropriétaires peuvent lire les comptes et réunir une assemblée, pour nommer un syndic.</p>${art("3.87 § 2")}</div>`;
  if (a.etat_mandat === "echu") return h`<div class="note"><h2>Le mandat de ${a.nom_syndic} est échu${syndic?.fin ? h` depuis le ${jour(syndic.fin)}` : ""}</h2><p>Trois choses restent permises : convoquer l'assemblée, payer ce qui est urgent, transmettre le dossier.</p>${art("3.89 § 5")}</div>`;
  return h`<p>Syndic : <b>${a.nom_syndic}</b>${syndic?.fin ? h`, jusqu'au ${jour(syndic.fin)}` : ""}</p>${a.bce && !a.bce.conforme_au_titre ? h`<div class="note"><p><b>La Banque-Carrefour des Entreprises n'est pas à jour.</b> Elle nomme encore ${a.bce.syndic_declare.nom}, inscrit le ${jour(a.bce.declare_le)}.</p></div>` : ""}`;
}
const annonces = () => { if (!lit("annonces")) return ""; const l = elements("annonces"); return h`<section><h2>Annonces</h2>${l.length ? h`<ul class="liste">${l.map((n) => h`<li><p>${n.texte}</p><p class="article">${jour(n.le)}, ${MOTS.courriel[n.courriel]}</p></li>`)}</ul>` : vide("Aucune annonce.", "Les titres inscrits et les dépenses urgentes s'écriront ici.")}</section>`; };

function resultatVote(v, nomPoint) {
  const total = v.base_calcul || 1, pc = (n) => `${(100 * n) / total}%`;
  return h`<div class="resultat"><p class="verdict ${v.resultat}">${MOTS.resultat[v.resultat]}</p>${nomPoint ? h`<p>${nomPoint}</p>` : ""}
    <div class="urne-zone"><div class="urne" aria-hidden="true"><i class="p" style="width:${pc(v.pour)}"></i><i class="c" style="width:${pc(v.contre)}"></i></div><div class="seuil" style="left:${pc(v.requis)}" aria-hidden="true"><span>il en faut ${nombre(v.requis)}</span></div></div>
    <p class="compte-voix"><span>${nombre(v.pour)} pour</span><span>${nombre(v.contre)} contre</span></p><p>${v.explication}</p></div>`;
}

// --- Les pages ---
const PAGES = {
  menu: () => h`${bande()}<div class="menu"><header><h1>Essayez KoproGo</h1><p>Huit lots, six copropriétaires, un syndic bénévole : voici Les Tilleuls. Jouez leur rôle, un parcours à la fois. Rien n'est enregistré, rien ne peut casser.</p>${facade(LOTS_MENU, (l) => ["A2", "B1", "C2"].includes(l.numero) ? "allume" : "eteint", "Dessin de l'immeuble Les Tilleuls")}</header>
    <h2>Douze parcours</h2><p class="doux">Commencez par les sept premiers : ils suivent la vie d'un immeuble.</p><ol class="flux">${FLUX.map((f, i) => h`<li><button type="button" data-faire="flux" data-flux="${i}"><span class="n">${i + 1}</span><b>${f.nom}</b><span>${f.dit}</span><span class="doux petit">Avec ${f.qui}</span></button></li>`)}</ol>
    <h2>Visite libre</h2><p class="doux">Sans consigne. Choisissez un moment, puis une personne.</p>${Object.entries(VISITE).map(([k, v]) => h`<div class="visite"><h3>${v.nom}</h3><p class="doux">${v.dit}</p><div>${v.qui.map((q) => h`<button type="button" class="bouton" data-faire="visite" data-qui="${k}-${q}">${PERSONNES[q].nom}</button>`)}</div></div>`)}</div>`,

  entree: () => { const s = scene(), p = PERSONNES[s.qui]; return h`<main class="entree">${fait()}<p class="date">${jour(s.le)}${s.heure ? `, ${s.heure}` : ""}</p><div><h1>${s.qui === "notaire" ? "Vous êtes notaire" : `Vous êtes ${p.nom}`}</h1><p class="doux">${p.role[0].toUpperCase() + p.role.slice(1)}</p></div><p>${p.dit}</p><p class="but">${s.but}</p><button type="button" class="bouton fort" data-faire="commencer">Commencer</button></main>`; },
  fin: () => { const f = FLUX[etat.flux], n = etat.flux + 1; return h`<main class="entree"><h1>Parcours terminé</h1><p>${f.nom} : ${f.etapes.length} étapes, avec ${f.qui}.</p><p class="but">Avant de continuer, dites ce qui vous a fait hésiter. C'est ce qui nous aide le plus.</p>${n < FLUX.length ? h`<button type="button" class="bouton fort" data-faire="flux" data-flux="${n}">Parcours suivant : ${FLUX[n].court}</button>` : ""}<button type="button" class="bouton" data-faire="menu">Tous les parcours</button></main>`; },

  connexion: () => h`<h1>Se connecter</h1>${forme("connecter", "", h`${champ("connecter", "courriel", "Courriel", { type: "email" })}${champ("connecter", "passe", "Mot de passe", { type: "password" })}${champ("connecter", "code", "Code à six chiffres", { aide: "Il s'affiche dans l'application de votre téléphone.", mode: "numeric" })}`, "Se connecter")}
    ${forme("oublier", "", h`<p>Écrivez votre courriel. KoproGo vous envoie un lien pour choisir un nouveau mot de passe.</p>${champ("oublier", "courriel", "Courriel", { type: "email", defaut: "nadia@exemple.invalid" })}`, "Recevoir un lien")}`,

  activation: () => h`<h1>Choisir un mot de passe</h1><p class="doux">Vous avez ouvert le lien reçu par courriel. Il ne sert qu'une fois.</p>${forme("activer", "", champ("activer", "passe", "Nouveau mot de passe", { type: "password", aide: "Douze signes ou plus." }), "Enregistrer")}`,

  introuvable: () => h`<h1>Cette page n'est pas pour vous</h1>${boiteRefus(donnee("autre"))}${bouton("revenir", "Revenir à mes ACP")}`,

  moi: () => {
    const m = donnee("moi"), actifs = utiles(), d = donnee("donnees"), secret = reponse("demander_secret"), codes = reponse("second_facteur"), copro = actifs.some((t) => t.nature === "coproprietaire");
    const immeuble = (t) => elements("acps").find((a) => a.identifiant === t.acp)?.nom_usuel ?? "", nomPar = (id) => (lit("titres") && elements("titres").find((t) => t.personne === id)?.nom) || "Une personne de l'ACP";
    return h`<h1>Bonjour ${prenom(m.nom)}</h1>
      <section><h2>Vos titres</h2>${m.administrateur ? h`<p>Vous tenez le registre de KoproGo. Vous n'avez de titre dans aucun immeuble.</p>` : actifs.length ? h`<p class="doux">Un titre dit ce que vous pouvez faire, dans quel immeuble et jusqu'à quand.</p>${actifs.map((t) => h`<button type="button" class="option" ${peut("choisir_titre") ? h`data-agir="choisir_titre" data-champs="${JSON.stringify({ titre: t.identifiant })}"` : h`data-faire="titre" data-titre="${t.identifiant}"`}><b>${nomTitre(t)}</b><span>${immeuble(t)}</span><span class="doux">${dates(t)}</span></button>`)}${retour("choisir_titre")}` : vide("Vous n'avez plus de titre.", "Sans titre, vous ne voyez aucun immeuble. Vos coordonnées restent à vous.")}</section>
      <section><h2>Vos coordonnées</h2>${scene().agir?.coordonner ? "" : h`<dl class="addition"><div><dt>Adresse</dt><dd>${d.coordonnees.adresse}</dd></div><div class="suite"><dt>Courriel</dt><dd style="overflow-wrap:anywhere">${d.coordonnees.courriel}</dd></div>${d.coordonnees.telephone ? h`<div class="suite"><dt>Téléphone</dt><dd>${d.coordonnees.telephone}</dd></div>` : ""}</dl>`}
        ${forme("coordonner", libre() ? "Corriger vos coordonnées" : "", h`${champ("coordonner", "adresse", "Adresse", { defaut: d.coordonnees.adresse })}${champ("coordonner", "courriel", "Courriel", { type: "email", defaut: d.coordonnees.courriel })}${champ("coordonner", "telephone", "Téléphone", { type: "tel", defaut: d.coordonnees.telephone })}`, "Enregistrer")}</section>
      ${peut("demander_secret") || secret || codes ? h`<section><h2>Un code en plus du mot de passe</h2>${codes ? h`<p>C'est fait. Voici vos codes de secours. Chacun sert une fois, si vous perdez votre téléphone.</p><ul class="codes">${codes.codes_secours.map((c) => h`<li>${c}</li>`)}</ul>`
        : secret ? h`<p>Recopiez cette clé dans l'application de codes de votre téléphone :</p><p class="cle-secrete">${secret.secret}</p>${formulaire("second_facteur", "", champ("second_facteur", "code", "Code affiché par l'application", { mode: "numeric" }), "Confirmer")}`
        : h`<p>Même si quelqu'un devine votre mot de passe, il lui manquera le code de votre téléphone.</p>${bouton("demander_secret", "Activer le code", {}, !libre())}`}</section>` : ""}
      ${peut("accorder") && copro ? h`<section><h2>Vos convocations</h2>${forme("accorder", libre() ? "Les recevoir par courriel" : "", h`<p>Par courriel, plutôt que par recommandé. La loi demande votre accord écrit.</p>${fichier("accorder", "piece", "Joindre votre accord signé", "accord-courriel-nadia.pdf")}`, "Accepter le courriel")}</section>` : ""}
      <section><h2>Qui a consulté vos données</h2>${d.consultations.length ? h`<ul class="liste">${d.consultations.map((c) => h`<li><p><b>${nomPar(c.par)}</b> a demandé ${MOTS.objet[c.objet] ?? c.objet}.</p><p class="doux">${jour(c.le)}, ${heure(c.le)}</p></li>`)}</ul>` : vide("Personne.", "Chaque consultation de vos coordonnées s'écrit ici.")}</section>
      ${forme("effacer", "Effacer vos données", h`<p>Possible quand tous vos titres sont finis et que vous n'êtes plus le mandataire désigné d'un lot. Tant qu'un titre est en cours, ou à venir, c'est refusé. Ce que la loi oblige à garder reste dans les archives de l'immeuble.</p>${champ("effacer", "motif", "Pourquoi ?", { defaut: "Je déménage" })}`, "Demander l'effacement")}
      ${bouton("deconnecter", "Se déconnecter", {}, false)}`;
  },

  accueil: () => {
    const a = donnee("acp"), t = titreCourant(), miens = mesLots();
    const syndic = t.nature === "syndic", voitAg = menuDe().includes("assemblees"), prochaine = voitAg && elements("assemblees").find((x) => x.etat === "convoquee" || x.etat === "en_preparation");
    const part = menuDe().includes("ma-part") ? donnee("mapart") : null;
    return h`<section class="hero"><h1>${a.nom_usuel}</h1><p>${a.nom_legal.split(", ").slice(1).join(", ")}. ${a.lots_total} lots, ${nombre(a.total_quotites)} quotités.</p>${facade(elements("lots"), (l) => miens.includes(l.numero) ? "moi" : "eteint", `L'immeuble ${a.nom_usuel}.${miens.length ? ` Vos lots : ${et(miens)}.` : ""}`)}</section>
      ${miens.length ? cle(["moi", miens.length > 1 ? "vos lots" : "votre lot"]) : ""}
      <section>${blocMandat()}</section>
      ${syndic ? h`<section><h2>Ce qui vous attend</h2>${elements("echeances").length ? h`<ul class="liste">${elements("echeances").map((e) => h`<li class="quand">${tuile(e.avant_le)}<div><b>${e.quoi}</b><p>${e.pourquoi}</p>${e.en_retard ? marque("En retard", "non") : ""}${art(e.article)}${PAGE_DE[e.objet] ? vers(PAGE_DE[e.objet], "Y aller") : ""}</div></li>`)}</ul>` : vide("Rien ne vous attend.", "Les dates fixées par la loi s'afficheront ici.")}</section>` : ""}
      ${part ? h`<section><h2>Votre situation</h2><p>${part.solde_centimes < 0 ? h`Vous devez <b>${euros(-part.solde_centimes)}</b>.` : "Vous êtes à jour."}</p>${vers("ma-part", "Comprendre ma part", true)}</section>` : ""}
      ${voitAg && prochaine ? h`<section><h2>Prochaine assemblée</h2><div class="quand">${tuile(prochaine.le)}<div><b>${MOTS.assemblee[prochaine.nature]}</b><p>${heure(prochaine.le)}, ${prochaine.lieu}</p>${vers("assemblee", "Voir l'ordre du jour")}</div></div></section>` : ""}
      ${formePreparer()}${annonces()}`;
  },

  plus: () => h`<h1>Plus</h1><ul class="liste">${menuDe().slice(4).map((p) => h`<li>${vers(p, MOTS.page[p])}</li>`)}${scene().depannage ? "" : h`<li>${vers("moi", MOTS.page.moi)}</li>`}</ul>`,

  // --- Qui peut agir ---
  titres: () => {
    const l = elements("titres"), dep = elements("depannages"), gr = [["À confirmer", (t) => t.etat === "a_confirmer"], ["Aujourd'hui", (t) => ["en_cours", "echu", "a_venir"].includes(t.etat)], ["Terminés", (t) => t.etat === "clos"]];
    const genre = { a_confirmer: "attente", echu: "attente", en_cours: "bon" }, moi = donnee("moi").personne, syndic = titreCourant()?.nature === "syndic";
    const un = (t) => h`<li><div class="rang"><b>${t.nom}</b>${marque(MOTS.etatTitre[t.etat], genre[t.etat] ?? "")}</div><p>${MOTS.titre[t.nature]}${t.remuneration ? `, ${MOTS.remuneration[t.remuneration]}` : ""}</p><p class="doux">${dates(t)}</p>
      ${t.pouvoirs ? h`<p class="doux">Peut ${et(t.pouvoirs.map((x) => MOTS.pouvoir[x]))}.</p>` : ""}${t.preuves_manquantes.length && t.etat !== "a_confirmer" ? h`<p>Manque encore : ${et(t.preuves_manquantes.map((x) => MOTS.preuve[x]))}.</p>` : ""}
      ${t.piece && elements("pieces").some((p) => p.identifiant === t.piece) ? h`<p>${lienPiece(t.piece, "Lire le procès-verbal")}</p>` : ""}
      ${t.etat === "a_confirmer" ? h`<p>Ce titre n'ouvre aucun droit tant qu'il n'est pas confirmé.</p>${bouton("confirmer_titre", "Confirmer ce titre", { titre: t.identifiant })}` : ""}
      ${(syndic ? t.nature === "delegue" : t.nature === "syndic" || libre()) && t.etat === "en_cours" ? vise(t.identifiant, () => forme("clore_titre", libre() ? "Mettre fin à ce titre" : "", h`${cache("titre", t.identifiant)}${champ("clore_titre", "effet", syndic ? "Dernier jour" : "Dernier jour du mandat", { type: "date", defaut: "2027-03-31" })}`, "Mettre fin à ce titre")) : ""}
      ${t.nature === "syndic" && t.personne === moi ? forme("prouver", "Déposer vos preuves", h`${fichier("prouver", "assurance", "Assurance responsabilité", "attestation-2027.pdf, valable jusqu'au 31 mars 2028")}${fichier("prouver", "bce", "Inscription à la Banque-Carrefour", "extrait-bce.pdf, du 2 avril 2027")}`, "Déposer") : ""}</li>`;
    return h`<h1>Qui peut agir</h1><p class="doux">Chaque titre vient d'une pièce, et s'arrête à une date.</p>
      ${forme("inscrire_titre", "Inscrire un titre", h`${champ("inscrire_titre", "personne", "Personne", { choix: [["", "Choisir"], ...(peut("inscrire_titre") ? elements("personnes") : []).map((p) => [p.identifiant, p.nom])] })}${champ("inscrire_titre", "nature", "Titre", { choix: [["syndic", "Syndic, gratuit"]] })}<div class="deux">${champ("inscrire_titre", "debut", "Du", { type: "date", defaut: "2025-04-01" })}${champ("inscrire_titre", "fin", "Au", { type: "date", defaut: "" })}</div><p>Pièce : ${lienPiece(I(82), "PV de l'assemblée de 2025")}</p>`, "Inscrire ce titre")}
      ${l.length ? gr.map(([n, f]) => l.some(f) ? h`<section><h2>${n}</h2><ul class="liste">${l.filter(f).map(un)}</ul></section>` : "") : vide("Aucun titre pour l'instant.", "Le premier est celui du syndic, avec le PV qui le nomme.")}
      ${forme("deleguer", "Confier une tâche à quelqu'un", h`<p>Vous restez responsable. La délégation s'arrête avec votre mandat.</p>${champ("deleguer", "nom", "À qui ?", { defaut: "Anne Exemple" })}${champ("deleguer", "adresse", "Adresse", { defaut: "Rue Haute 4, 1000 Bruxelles" })}${champ("deleguer", "courriel", "Courriel", { type: "email", defaut: "anne@exemple.invalid" })}${fichier("deleguer", "encoder", "Encoder les factures", "Préparer, sans valider")}${fichier("deleguer", "payer", "Payer", "Demande une décision de l'assemblée")}<div class="deux">${champ("deleguer", "debut", "Du", { type: "date", defaut: "2027-01-08" })}${champ("deleguer", "fin", "Au", { type: "date", defaut: "2027-12-31" })}</div>`, "Confier")}
      ${dep.length || estAdmin() ? h`<section><h2>Dépannages</h2>${dep.length ? h`<ul class="liste">${dep.map((x) => h`<li><b>${x.motif}</b><p>${jour(x.debut)}, de ${heure(x.debut)} à ${heure(x.fin)}</p><p class="doux">${x.lectures.length ? `Lu : ${x.lectures.join(", ")}.` : "Rien n'a encore été lu."}</p></li>`)}</ul>` : h`<p class="doux">Aucun. Quand l'administratrice ouvre un immeuble pour aider, tout le monde le voit ici.</p>`}</section>` : ""}`;
  },

  // --- Les lots ---
  lots: () => {
    const l = elements("lots"), sofia = estAdmin(), acte = sofia && peut("figer") ? elements("actes")[0] : null, liste = reponse("participants"), actes = peut("deposer_acte") ? elements("actes") : null, miens = sofia ? [] : l.filter((x) => x.titulaires?.some((t) => t.personne === donnee("moi").personne)).map((x) => x.numero);
    if (acte) return h`<h1>Acte de base</h1><p>${acte.lots.length} lots, ${nombre(acte.total)} quotités en tout. Les quotités disent la part de chaque lot dans les parties communes.</p>
      ${acte.ecart ? h`<div class="note"><p><b>Il manque ${nombre(acte.ecart)} quotité.</b> Les lots font ${nombre(acte.somme)} sur ${nombre(acte.total)}, au dernier enregistrement.</p></div>` : h`<p>Le compte est bon : les lots font ${nombre(acte.somme)} sur ${nombre(acte.total)}.${acte.remplace ? " Cet acte remplacera le précédent." : ""}</p>`}
      ${forme("figer", "", h`<table><thead><tr><th scope="col">Lot</th><th scope="col">Nature</th><th scope="col" class="d">Quotités</th></tr></thead><tbody>${acte.lots.map((x) => h`<tr><th scope="row">${x.numero}</th><td>${MOTS.lot[x.nature]}</td><td class="d"><div class="champ"><input name="${x.numero}" id="figer-${x.numero}" aria-label="Quotités du lot ${x.numero}" inputmode="numeric" value="${val("figer", x.numero, String(x.quotites))}" style="width:5.5rem;text-align:right;margin-left:auto"></div></td></tr>`)}</tbody></table><p>Pièce : ${acte.remplace ? lienPiece(acte.piece, "Acte modificatif") : lienPiece(I(72), "Acte de base, 1er juin 2015")}</p><p class="doux">Une fois figé, l'acte ne se corrige plus. Un acte modificatif le remplacera.</p>`, "Figer l'acte")}`;
    return h`<section class="hero"><h1>Lots</h1>${facade(l, (x) => x.participation_suspendue ? "suspendu" : miens.includes(x.numero) ? "moi" : sofia && x.titulaires ? "allume" : "eteint", `Façade : ${l.length} lots`)}</section>${sofia ? cle(["allume", "copropriétaire inscrit"], ["eteint", "à inscrire"], ...(l.some((x) => x.participation_suspendue) ? [["suspendu", "voix suspendue"]] : [])) : miens.length ? cle(["moi", "à vous"]) : ""}
      ${actes ? forme("deposer_acte", "Déposer un acte modificatif", h`<p>Le notaire a signé un nouvel acte : l'appartement B2 devient un bureau. Les quotités ne changent pas.</p>${champ("deposer_acte", "effet", "Date d'effet", { type: "date", defaut: "2027-10-01" })}<p>Sur quoi se fonde-t-il ?</p><div class="deux">${champ("deposer_acte", "assemblee_le", "Assemblée du", { type: "date" })}${champ("deposer_acte", "rang", "Point", { defaut: "2", mode: "numeric" })}</div>${fichier("deposer_acte", "piece", "Joindre l'acte", "acte-modificatif.pdf")}`, "Enregistrer le brouillon") : ""}
      ${peut("participants") || liste ? h`<section><h2>La liste des copropriétaires</h2>${liste ? h`<ul class="liste">${liste.elements.map((x) => h`<li><div class="rang"><b>${x.nom}</b><span class="chiffre">${x.quotites} quotités</span></div><p class="doux">${x.adresse}</p></li>`)}</ul>` : h`<p>Avec leurs adresses. La loi vous permet de la demander. Chaque personne citée verra que vous l'avez fait.</p>${bouton("participants", "Demander la liste", {}, !libre())}`}</section>` : ""}
      ${forme("detenir", "Lot A2 : qui le détient ?", h`${champ("detenir", "nom", "Nom", { defaut: "Nadia Exemple" })}${champ("detenir", "adresse", "Adresse", { defaut: "Rue des Tilleuls 1, 1000 Bruxelles" })}${champ("detenir", "courriel", "Courriel", { type: "email", defaut: "nadia@exemple.invalid", aide: "Sans courriel, tout partira par la poste." })}${fichier("detenir", "piece", "Joindre l'acte d'achat", "acte-achat-A2.pdf")}`, "Inscrire")}
      <ul class="liste">${l.map((x) => h`<li><div class="rang"><b>${x.numero}, ${MOTS.lot[x.nature].toLowerCase()}</b><span class="chiffre">${x.quotites} quotités</span></div>
        ${x.titulaires ? h`<p>${et(x.titulaires.map((t) => t.nom))}${x.titulaires.length > 1 ? ", ensemble" : ""}</p>` : sofia ? h`<p class="doux">Pas encore de copropriétaire inscrit.</p>` : ""}
        ${x.mandataire ? h`<p class="doux">${x.titulaires?.find((t) => t.personne === x.mandataire)?.nom} vote pour le lot.</p>` : ""}
        ${x.participation_suspendue ? h`<div class="note"><p><b>Ce lot ne vote pas.</b> Ses copropriétaires doivent désigner qui parle pour eux.</p>${art("3.87 § 1er")}</div>${forme("mandater", libre() ? "Désigner qui vote" : "", h`${cache("lot", x.identifiant)}${champ("mandater", "personne", "Qui vote pour le C2 ?", { choix: [["", "Choisir"], ...x.titulaires.map((t) => [t.personne, t.nom])] })}<p>Pièce : ${lienPiece(I(81), "Lettre d'Ève et Marc")}</p>`, "Désigner")}` : ""}
        ${x.vente ? h`<div class="note"><p><b>Vente à confirmer.</b> Acte du ${jour(x.vente.acte_le)}. Nouveau copropriétaire : ${x.vente.acquereurs[0].identite.nom}.</p><p>${lienPiece(x.vente.piece, "Lire l'avis du notaire")}</p></div>${bouton("confirmer_vente", "Confirmer la vente", { lot: x.identifiant })}` : ""}</li>`)}</ul>
      ${aide("Qu'est-ce qu'une quotité ?", h`<p>Votre part dans les parties communes. Ici, l'immeuble en compte 1 000. Elle sert à deux choses : partager les charges, et compter les voix.</p>`)}`;
  },

  // --- Assemblées ---
  assemblees: () => { const d = donnee("assemblees"), requete = reponse("exiger"); return h`<h1>Assemblées</h1>${formePreparer()}
    ${d.elements.length ? h`<ul class="liste">${d.elements.map((a, i) => h`<li class="quand">${tuile(a.le)}<div><b>${MOTS.assemblee[a.nature]}</b><p>${jour(a.le)}, ${heure(a.le)}, ${a.lieu}</p>${marque(MOTS.etatAssemblee[a.etat], a.etat === "ouverte" ? "bon" : a.etat === "quorum_manque" ? "non" : "")}${i === 0 && a.points.length + (a.etat === "en_preparation") ? vers("assemblee", "Ouvrir") : ""}</div></li>`)}</ul>` : vide("Aucune assemblée ici.", "La loi en demande une par an. Elle décide du budget, des travaux et du syndic.")}
    ${requete ? h`<section><div class="resultat"><h2>Demande enregistrée</h2><p>Vous réunissez <b>${nombre(requete.quotites)} quotités</b>. Il en fallait ${nombre(requete.seuil)}.</p><p>Le syndic doit convoquer avant le <b>${jour(requete.convoquer_avant_le)}</b>.</p></div></section>` : ""}
    ${forme("proposer", "Proposer un point", h`<p>Il ira à l'ordre du jour de la prochaine assemblée, si le syndic le reçoit à temps.</p>${champ("proposer", "intitule", "Votre idée", { defaut: "Installer un local à vélos" })}${champ("proposer", "motif", "Pourquoi ?", { long: true, defaut: "Le hall est encombré." })}${champ("proposer", "nature", "De quoi s'agit-il ?", { choix: [["travaux_parties_communes", "Des travaux dans les parties communes"], ["autre", "Autre chose"]] })}`, "Proposer")}
    ${forme("exiger", "Exiger une assemblée", h`<p>À plusieurs, vous pouvez obliger le syndic à convoquer. Il faut un cinquième des quotités.</p>${champ("exiger", "sujet", "Pour décider de quoi ?", { choix: [["revocation_syndic", "Mettre fin au mandat du syndic"], ["autre", "Autre chose"]] })}${champ("exiger", "intitule", "Écrivez la question", { si: "sujet=autre", cache: val("exiger", "sujet") !== "autre" })}<fieldset class="champ"><legend>Qui signe avec vous ?</legend>${[["paul", "Paul Exemple", "B1"], ["omar", "Omar Exemple", "C1"], ["lin", "Lin Exemple", "B2 et G2"]].map(([k, n, x]) => fichier("exiger", k, n, x))}</fieldset>${fichier("exiger", "piece", "Joindre la lettre signée", "demande-assemblee.pdf")}`, "Envoyer la demande")}
    ${d.propositions?.length ? h`<section><h2>Points proposés</h2><ul class="liste">${d.propositions.map((p) => h`<li><b>${p.intitule}</b><p>${p.motif}</p></li>`)}</ul></section>` : ""}`; },

  assemblee: () => {
    const a = donnee("assemblee"), parts = a.presences ?? [], s = scene(), conv = s.rejoue?.action === "convoquer" || libre() ? reponse("convoquer") : null, pvBrouillon = peut("signer") && a.proces_verbal?.etat === "brouillon" ? a.proces_verbal : null;
    const actif = peut("voter") && s.point ? a.points.find((p) => p.rang === s.point) : null;
    const pv = pvBrouillon ? null : a.proces_verbal, action = !!actif || peut("arriver") || peut("rediger") || !!pvBrouillon;
    // Un point resté sans résultat alors que la séance l'a dépassé : l'assemblée ne l'a pas voté.
    const passe = (p) => !p.resultat && (a.etat === "close" || peut("rediger") || p.rang < (actif?.rang ?? 0) || a.points.some((x) => x.rang > p.rang && x.resultat));
    const point = (p) => { const j = p === actif; return h`<details class="ligne"${j ? h` open` : ""}><summary><span><b>${p.rang}. ${p.intitule}</b></span>${p.resultat ? marque(MOTS.resultat[p.resultat], p.resultat === "adopte" ? "bon" : "non") : passe(p) ? marque("Sans vote") : h`<span class="ouvre"><span class="o">Lire</span><span class="f">Fermer</span></span>`}<span class="doux petit">${passe(p) ? "Présenté à l'assemblée" : MOTS.majorite[p.majorite]}</span></summary><div class="dedans">
      ${j ? "" : p.vote ? resultatVote(p.vote) : passe(p) ? h`<p>L'assemblée en a pris connaissance, sans voter.</p>` : h`<p>${MOTS.point[p.nature]}. Pour l'adopter, il faut ${p.majorite === "absolue" ? "plus de la moitié des voix exprimées" : p.majorite === "deux_tiers" ? "deux tiers des voix exprimées" : MOTS.majorite[p.majorite].toLowerCase()}. ${art(p.article)}</p>`}
      ${p.mandat && !j ? h`<p>${p.personne_concernee.nom}, syndic ${dates(p.mandat)}, ${MOTS.remuneration[p.mandat.remuneration]}.</p>` : ""}${p.pieces ? p.pieces.map((x) => h`<p>${lienPiece(x, "Lire le devis")}</p>`) : ""}</div></details>`; };
    const props = donnee("assemblees").propositions ?? [];
    return h`<div style="display:grid;gap:6px"><h1>${MOTS.assemblee[a.nature]}</h1><p>${jour(a.le)}, ${heure(a.le)}<br>${a.lieu}${a.lieu_distant ? ", ou à distance" : ""}</p><p>${marque(MOTS.etatAssemblee[a.etat], a.etat === "ouverte" ? "bon" : a.etat === "quorum_manque" ? "non" : "")}</p></div>
      ${conv ? h`<section><h2>Reste à faire</h2><ul class="liste"><li><b>Poster un recommandé à ${et(conv.a_recommander.map(nomDe))}</b><p>Son courriel n'est pas connu.</p>${conv.documents.map((x) => lienPiece(x, "Imprimer la convocation"))}</li><li><b>Afficher l'avis à l'entrée</b><p>Les occupants peuvent faire une remarque.</p>${lienPiece(conv.affiche, "Imprimer l'affiche")}</li></ul><p class="doux">${conv.envoyees_par_courriel} convocations sont parties par courriel.</p></section>` : ""}
      ${a.quorum && !action ? quorum(a) : ""}
      ${a.etat === "quorum_manque" ? forme("seconde", "Fixer une seconde séance", h`<p>Elle décidera quel que soit le nombre de présents.</p>${champ("seconde", "le", "Date", { type: "date", defaut: "2027-03-22" })}${champ("seconde", "heure", "Heure", { type: "time", defaut: "19:00" })}`, "Fixer cette date") : ""}
      ${peut("ouvrir") ? formeOuvrir(a) : ""}
      ${actif ? formeVote(a, actif) : ""}
      ${forme("arriver", "Une arrivée", h`${champ("arriver", "personne", "Qui arrive ?", { choix: [["", "Choisir"], ...participants().filter((p) => !parts.some((x) => x.personne === p.personne)).map((p) => [p.personne, p.nom])] })}${champ("arriver", "a", "À quelle heure ?", { type: "time", defaut: "20:20" })}`, "Noter l'arrivée")}
      ${peut("rediger") ? h`<section><h2>Tous les points sont votés</h2><p>KoproGo écrit le procès-verbal depuis les présences et les votes. Vous le relisez avant de signer.</p>${bouton("rediger", "Écrire le procès-verbal")}</section>` : ""}
      ${pvBrouillon ? h`${forme("signer", "Procès-verbal", h`<p>${lienPiece(pvBrouillon.document, "Lire et imprimer le PV")}</p><p>Il se signe à la fin de la séance. Il doit partir avant le ${jour(pvBrouillon.transmettre_avant_le)}.</p>${fichier("signer", "piece", "Joindre le PV signé", "pv-signe.pdf")}`, "Envoyer à tous")}` : ""}
      ${a.quorum && action ? quorum(a, true) : ""}
      ${pv ? h`<section><h2>Procès-verbal</h2><p>${pv.etat === "valide" ? "Signé et envoyé." : "À signer."} ${lienPiece(pv.piece ?? pv.document, "Lire le PV")}</p>${pv.a_poster.length && pv.a_poster.every((x) => nomDe(x)) ? h`<p>Reste à poster à ${et(pv.a_poster.map(nomDe))}.</p>` : ""}</section>` : ""}
      ${peut("inscrire_proposition") ? h`<section><h2>Points proposés</h2>${props.map((p) => h`<div class="resultat"><h3>${p.intitule}</h3><p>${p.motif}</p><p class="doux">Reçu le ${jour(p.recue_le)}, avec un devis.</p>${bouton("inscrire_proposition", "Mettre à l'ordre du jour", { proposition: p.identifiant })}</div>`)}</section>` : ""}
      <section><h2>Ordre du jour</h2>${a.points.length ? h`<div>${a.points.map(point)}</div>` : vide("Aucun point pour l'instant.", donnee("acp").etat_mandat === "absent" ? "Sans syndic, un seul point est possible : en nommer un." : "Ajoutez ce qui doit être décidé.")}</section>
      ${forme("ajouter_point", "Ajouter un point", h`${champ("ajouter_point", "nature", "De quoi s'agit-il ?", { defaut: "", choix: [["", "Choisir"], ["nomination_syndic", "Nommer un syndic"], ["travaux_parties_communes", "Des travaux dans les parties communes"], ["autre", "Autre chose"]] })}${champ("ajouter_point", "nom", "Qui ?", { defaut: "Claire Exemple", si: "nature=nomination_syndic", cache: val("ajouter_point", "nature") !== "nomination_syndic" })}${champ("ajouter_point", "intitule", "Quels travaux ?", { defaut: "Repeindre le hall", si: "nature=travaux_parties_communes", cache: val("ajouter_point", "nature") !== "travaux_parties_communes" })}<p class="doux">Vous ne choisissez pas la majorité : la loi la fixe selon le sujet.</p>`, "Ajouter")}
      ${forme("convoquer", "Convoquer", h`<p>Chaque copropriétaire reçoit la date, l'ordre du jour et le moyen de lire les documents.</p>${champ("convoquer", "consultation", "Où lire les documents ?", { long: true, defaut: "En ligne, ou chez le syndic sur rendez-vous".replace("chez le syndic", donnee("acp").etat_mandat === "absent" ? "chez Paul" : "chez le syndic") })}`, "Envoyer la convocation")}
      ${aide("Comment se comptent les voix ?", h`<p>Chaque copropriétaire a autant de voix que de quotités. Une abstention ne compte ni pour, ni contre.</p>`)}`;
  },

  // --- Registre ---
  registre: () => { const l = elements("decisions"), p = donnee("preuve"); return h`<h1>Décisions</h1><p class="doux">Tout ce que l'assemblée a décidé, avec son procès-verbal.</p>
    ${l.length ? forme("juger", "Inscrire un jugement", h`<p>Le juge a tranché sur une décision. Le registre garde la décision et dit ce qu'elle est devenue.</p>${champ("juger", "decision", "Quelle décision ?", { choix: [["", "Choisir"], ...l.map((d) => [d.identifiant, `Point ${d.rang}, ${d.intitule}`])] })}${champ("juger", "effet", "Ce que dit le juge", { choix: [["annule", "Il annule la décision"], ["reforme", "Il la change"]] })}${champ("juger", "le", "Jugement du", { type: "date", defaut: "2027-09-08" })}${champ("juger", "texte", "En une phrase", { long: true, defaut: "La décision sur la toiture est annulée." })}${fichier("juger", "piece", "Joindre le jugement", "jugement.pdf")}`, "Inscrire") : ""}
    ${l.length ? h`<ul class="liste">${l.map((d) => h`<li><div class="rang"><b>${d.intitule}</b>${d.etat === "valide" ? marque(MOTS.resultat[d.resultat], d.resultat === "adopte" ? "bon" : "non") : marque(d.etat === "annulee" ? "Annulée par le juge" : "Changée par le juge", "non")}</div><p>Assemblée du ${jour(d.le)}, point ${d.rang}</p>${d.etat === "valide" ? h`<p>Contestable devant le juge jusqu'au ${jour(d.recours_jusqu_au)}</p>` : ""}<p>${lienPiece(d.piece, "Lire le PV")}</p></li>`)}</ul>` : vide("Aucune décision pour l'instant.", "Elles arrivent ici dès que le PV signé est déposé.")}
    ${l.length ? h`<section><h2>Rien n'a été retouché</h2><p>${p.intacte ? `KoproGo a relu les ${p.entrees} écritures de l'immeuble. Aucune n'a été modifiée après coup.` : "Une écriture a été modifiée après coup."}</p></section>` : ""}`; },

  // --- Comptes ---
  comptes: () => {
    const t = titreCourant(), lots = elements("lots"), ch = elements("charges"), voit = lit("exercice"), x = voit ? donnee("exercice") : { exercice: donnee("acp").exercice, soldes: [], budgets: [], mouvements: [] };
    const ap = lit("appels") ? elements("appels") : [], co = lit("contrats") ? elements("contrats") : [], num = (id) => lots.find((l) => l.identifiant === id)?.numero, csv = etat.resultat?.action === "exporter" ? etat.resultat.corps : null;
    const recu = (m) => m.centimes > 0 && m.moyen !== "virement_interne" && peut("annuler_encaissement");
    return h`<h1>Comptes ${x.exercice}</h1>
      ${donnee("acp").etat_mandat !== "en_cours" ? h`<section>${blocMandat()}</section>` : ""}
      ${forme("encoder", "Encoder une facture", h`${champ("encoder", "fournisseur", "De qui ?", { defaut: "Nettoyage Exemple" })}<div class="deux">${champ("encoder", "montant", "Montant, en euros", { defaut: "100,01", mode: "decimal" })}${champ("encoder", "date", "Date", { type: "date", defaut: "2027-02-01" })}</div>${champ("encoder", "libelle", "Pour quoi ?", { defaut: "Facture de nettoyage" })}${champ("encoder", "cle", "Qui la partage ?", { choix: [["quotites", "Tous les lots, selon leurs quotités"]] })}${champ("encoder", "fondement", "Ce qui la permet", { choix: [["budget", "Budget 2027, ligne Nettoyage"]] })}${champ("encoder", "iban", "Compte du fournisseur", { defaut: "BE68 5390 0754 7034" })}${fichier("encoder", "piece", "Joindre la facture", "facture-nettoyage-janvier.pdf")}`, "Encoder et voir les parts")}
      ${forme("encoder_urgence", "Encoder une dépense urgente", h`<div class="deux">${champ("encoder_urgence", "montant", "Montant, en euros", { defaut: "1 850,00", mode: "decimal" })}${champ("encoder_urgence", "date", "Date", { type: "date", defaut: "2028-04-04" })}</div>${champ("encoder_urgence", "libelle", "Pour quoi ?", { defaut: "Réparation de la chaudière" })}${champ("encoder_urgence", "motif", "Pourquoi maintenant ?", { long: true, aide: "Tous les copropriétaires liront ce motif." })}<p>Pièce : ${lienPiece(I(252), "Facture du chauffagiste")}</p>`, "Encoder")}
      ${peut("encaisser") ? forme("encaisser", "Noter un paiement reçu", h`${champ("encaisser", "lot", "Pour quel lot ?", { choix: [["", "Choisir"], ...lots.map((l) => [l.identifiant, l.numero])] })}<div class="deux">${champ("encaisser", "montant", "Montant, en euros", { defaut: "504,00", mode: "decimal" })}${champ("encaisser", "date", "Reçu le", { type: "date", defaut: "2027-04-12" })}</div>`, "Noter le paiement") : ""}
      ${forme("appeler", "Appeler des fonds", h`<p>D'après le budget voté. Chaque lot reçoit sa part, réserve comprise.</p>${champ("appeler", "periode", "Période", { choix: [["2027-T2", "Deuxième trimestre 2027"]] })}${champ("appeler", "echeance", "À payer pour le", { type: "date", defaut: "2027-04-15" })}`, "Envoyer les appels")}
      ${forme("reprendre", "D'où part l'immeuble", h`<p>Au 1er janvier 2027, d'après les relevés de la banque.</p>${champ("reprendre", "date", "Situation au", { type: "date", defaut: "2027-01-01" })}<div class="deux">${champ("reprendre", "banque_roulement", "Compte courant, en euros", { defaut: "2 975,00", mode: "decimal" })}${champ("reprendre", "banque_reserve", "Compte de réserve, en euros", { defaut: "12 000,00", mode: "decimal" })}${champ("reprendre", "roulement", "Fonds de roulement", { defaut: "3 000,00", mode: "decimal" })}${champ("reprendre", "reserve", "Fonds de réserve", { defaut: "12 000,00", mode: "decimal" })}</div>${champ("reprendre", "du_A2", "Ce que doit encore le lot A2", { defaut: "25,00", mode: "decimal" })}${champ("reprendre", "manque", "Un papier vous manque ?", { defaut: "Factures de 2025" })}${fichier("reprendre", "piece", "Joindre le relevé", "releve-1er-janvier.pdf")}`, "Enregistrer le départ")}
      ${forme("budgeter", "Proposer le budget 2027", h`<p>Il a été voté avant l'arrivée de l'immeuble dans KoproGo. Recopiez-le.</p>${LIGNES.map(([k, n, v]) => champ("budgeter", k, n, { defaut: v, mode: "decimal" }))}${champ("budgeter", "reserve", "Pour la réserve", { defaut: "600,00", mode: "decimal" })}${champ("budgeter", "assemblee_le", "Voté à l'assemblée du", { type: "date", defaut: "2026-12-10" })}`, "Enregistrer le budget")}
      ${forme("contracter", "Inscrire un contrat", h`${champ("contracter", "objet", "Pour quoi ?", { defaut: "Nettoyage des communs" })}${champ("contracter", "prestataire", "Avec qui ?", { defaut: "Nettoyage Exemple" })}${champ("contracter", "montant", "Prix par an, en euros", { defaut: "4 800,00", mode: "decimal" })}<div class="deux">${champ("contracter", "debut", "Du", { type: "date", defaut: "2027-01-01" })}${champ("contracter", "fin", "Au", { type: "date", defaut: "2027-12-31" })}</div>${fichier("contracter", "lie", "Cette entreprise m'est liée", "Vous, votre famille ou votre société")}${champ("contracter", "motif", "Un seul devis : pourquoi ?", { long: true, defaut: "Deux autres entreprises ont refusé de remettre un prix." })}${fichier("contracter", "piece", "Joindre le contrat", "contrat-nettoyage.pdf")}`, "Inscrire le contrat")}
      ${forme("rapporter", "Déposer votre rapport", h`${cache("exercice", "2026")}<p>Sur les comptes de 2026, avant l'assemblée qui les approuve.</p>${champ("rapporter", "avis", "Votre avis", { choix: [["sans_reserve", "Comptes en ordre"], ["avec_reserves", "En ordre, avec des remarques"], ["defavorable", "Je déconseille de les approuver"]] })}${fichier("rapporter", "piece", "Joindre le rapport", "rapport-comptes-2026.pdf")}`, "Déposer")}
      ${peut("cloturer") ? h`<section><h2>Comptes 2026</h2><p>L'assemblée les a approuvés le 12 mars. Une fois clos, ils ne bougent plus.</p>${bouton("cloturer", "Clore l'exercice 2026", { exercice: "2026" }, !libre())}</section>` : ""}
      <section><h2>Factures</h2>${ch.length ? h`<div>${ch.map((c) => charge(c))}</div>` : vide("Aucune facture.", "Chacune montrera sa pièce, et la part de chaque lot.")}</section>
      ${!voit ? "" : h`<section><h2>En banque</h2><div class="caisse"><p>Fonds de roulement<b>${euros(x.compte_roulement_centimes)}</b><span class="doux petit">les dépenses courantes</span></p><p>Fonds de réserve<b>${euros(x.compte_reserve_centimes)}</b><span class="doux petit">les gros travaux à venir</span></p></div>
        ${x.mouvements.length ? h`<h3>Entrées et sorties</h3><ul class="liste">${x.mouvements.map((m) => h`<li><div class="rang"><span>${m.libelle}</span><b>${euros(m.centimes, true)}</b></div><div class="rang"><span class="doux petit">${jour(m.date)}, ${MOTS.moyen[m.moyen]}, ${MOTS.fonds[m.fonds].toLowerCase()}</span>${m.piece ? lienPiece(m.piece, "Facture") : ""}</div>${recu(m) ? vise(m.identifiant, () => forme("annuler_encaissement", libre() ? "Annuler ce paiement reçu" : "", h`${cache("encaissement", m.identifiant)}${champ("annuler_encaissement", "motif", "Pourquoi l'annuler ?", { defaut: "Noté deux fois" })}`, "Annuler ce paiement")) : ""}</li>`)}</ul>` : ""}
        ${peut("exporter") ? h`<p>${csv ? "" : bouton("exporter", "Télécharger pour un tableur", {}, !libre())}</p>` : ""}${csv ? h`<div class="resultat"><h3>Votre fichier</h3><div class="defile" tabindex="0" role="region" aria-label="Contenu du fichier"><table class="tableur"><tbody>${csv.trim().split("\n").map((l, i) => h`<tr>${l.split(";").map((c) => i ? h`<td>${c}</td>` : h`<th scope="col">${c}</th>`)}</tr>`)}</tbody></table></div></div>` : ""}</section>`}
      ${ap.length ? h`<section><h2>${x.soldes.length < lots.length ? "Vos appels de fonds" : "Appels de fonds"}</h2>${[...new Set(ap.map((p) => p.periode + " " + p.echeance))].map((g) => { const du = ap.filter((p) => p.periode + " " + p.echeance === g); return h`<div><h3>${periode(du[0].periode)}</h3><p class="doux">À payer pour le ${jour(du[0].echeance)}</p><table style="margin-top:8px"><tbody>${du.map((p) => h`<tr><th scope="row">${p.lot}</th><td class="d">${euros(p.centimes)}</td><td class="d">${marque(MOTS.appel[p.etat], p.etat === "solde" ? "bon" : "attente")}</td></tr>`)}</tbody></table></div>`; })}</section>` : ""}
      ${!voit ? "" : h`<section><h2>Budget</h2>${x.budgets.length ? "" : h`<p class="doux">Pas encore de budget pour cette année.</p>`}${x.budgets.map((b) => h`<details class="ligne"><summary><b>Budget ${b.exercice}</b><b>${euros(b.total_centimes)}</b><span class="ouvre"><span class="o">Voir les lignes</span><span class="f">Fermer</span></span></summary><div class="dedans"><div class="addition">${b.lignes.map((g) => h`<div><span>${g.libelle}</span>${euros(g.centimes)}</div>`)}<div><span>Total des dépenses courantes</span>${euros(b.total_centimes)}</div></div><p>S'y ajoutent ${euros(b.reserve_centimes)} pour la réserve.</p></div></details>`)}
        ${co.map((c) => h`<details class="ligne"${scene().agir?.evaluer ? h` open` : ""}><summary><b>Contrat : ${c.objet}</b><b>${euros(c.montant_centimes)}</b><span class="ouvre"><span class="o">Lire</span><span class="f">Fermer</span></span></summary><div class="dedans"><p>${c.prestataire.nom}, ${dates(c)}.</p>${c.alertes?.map((z) => h`<p class="note">${z}</p>`)}${c.motif_devis_unique ? h`<p>Motif du syndic : ${c.motif_devis_unique}</p>` : ""}<p>${lienPiece(c.piece, "Lire le contrat")}</p>${vise(c.identifiant, () => forme("evaluer", libre() ? "Donner un avis" : "", h`${cache("contrat", c.identifiant)}${champ("evaluer", "avis", "Votre avis, avant de le renouveler", { choix: [["satisfaisant", "Satisfaisant"], ["a_renegocier", "À renégocier"], ["a_resilier", "À arrêter"]] })}${champ("evaluer", "commentaire", "En une phrase", { defaut: "Travail régulier, prix correct." })}`, "Enregistrer l'avis"))}</div></details>`)}</section>`}
      ${!voit ? "" : h`<section><h2>${x.soldes.length < lots.length ? "Votre solde" : "Solde de chaque lot"}</h2><table><tbody>${x.soldes.map((z) => h`<tr><th scope="row">${num(z.lot)}</th><td class="d">${z.centimes < 0 ? h`doit <b>${euros(-z.centimes)}</b>` : z.centimes > 0 ? h`avance de ${euros(z.centimes)}` : "à jour"}</td></tr>`)}</tbody></table></section>`}`;
  },

  // --- Ma part ---
  "ma-part": () => {
    const m = donnee("mapart"), du = m.appels.filter((a) => a.etat !== "solde"), lots = elements("lots"), ici = lotsDe(m.lots);
    const q = m.lots.map((n) => lots.find((l) => l.numero === n)).filter(Boolean);
    return h`<div style="display:grid;gap:8px"><h1>Ma part</h1><p>${m.lots.length > 1 ? "Lots" : "Lot"} ${et(m.lots)}</p>
      ${m.solde_centimes < 0 ? h`<p>Vous devez</p><p class="somme">${euros(-m.solde_centimes)}</p>${du.length ? h`<p>À payer pour le <b>${jour(du[0].echeance)}</b>.</p>` : ""}` : m.solde_centimes > 0 ? h`<p>L'immeuble vous doit</p><p class="somme">${euros(m.solde_centimes)}</p>` : h`<p class="somme">Vous êtes à jour</p>`}</div>
      <section><h2>D'où vient ce montant</h2><div class="addition"><div><span>Solde au ${jour(m.depart_le)}<small>${m.depart_centimes < 0 ? "Il restait à payer" : m.depart_centimes > 0 ? "Une avance" : "Rien à payer"}</small></span>${euros(-m.depart_centimes)}</div>
        ${m.appels.map((a) => h`<div><span>${/^\d{4}-T/.test(a.periode) ? "Appel, " + periode(a.periode).toLowerCase() : a.periode}<small>Lot ${a.lot}${a.dont_reserve_centimes ? h`, dont ${euros(a.dont_reserve_centimes)} pour la réserve` : ""}</small></span>${euros(a.centimes)}</div>`)}
        ${m.paiements.map((p) => h`<div><span>Votre paiement<small>${jour(p.date)}</small></span>${euros(-p.centimes)}</div>`)}<div><span>${m.solde_centimes > 0 ? "L'immeuble vous doit" : "Vous devez"}</span>${euros(Math.abs(m.solde_centimes))}</div></div></section>
      <section><h2>Où va l'argent</h2><p>Vos appels remplissent la caisse de l'immeuble. Les factures sont payées avec. Voici votre part de chacune.</p>
        ${m.parts.length ? h`<div>${m.parts.map((p) => h`<details class="ligne"><summary><b>${p.libelle}${m.lots.length > 1 ? `, ${p.lot}` : ""}</b><b>${euros(p.centimes)}</b><span class="ouvre"><span class="o">Voir le calcul</span><span class="f">Fermer</span></span></summary><div class="dedans">
          <div class="partage" role="img" aria-label="La facture partagée entre les huit lots. Le vôtre, ${p.lot}, a ${lots.find((l) => l.numero === p.lot)?.quotites} quotités sur 1 000.">${lots.map((l) => h`<i class="${l.numero === p.lot ? "moi" : ""}" style="flex-grow:${l.quotites}">${l.numero}</i>`)}</div>
          <p>Le lot ${p.lot} a ${lots.find((l) => l.numero === p.lot)?.quotites} quotités sur ${nombre(donnee("acp").total_quotites)}. Il porte cette part de la facture :</p><p class="calcul">${p.calcul}</p><p>${lienPiece(p.piece, "Lire la facture")}</p></div></details>`)}</div>` : vide("Aucune facture encore.", "Votre part de chacune s'écrira ici, avec son calcul.")}</section>
      ${aide("Roulement et réserve, quelle différence ?", h`<p>Le fonds de roulement paie les dépenses courantes. Le jour où vous vendez, l'immeuble vous rend votre part.</p><p>Le fonds de réserve prépare les gros travaux. Il reste à l'immeuble.</p>`)}`;
  },

  // --- Dossier ---
  dossier: () => {
    const t = titreCourant(), p = lit("passation") && t?.nature === "syndic" ? donnee("passation") : null, v = donnee("vente"), l = elements("pieces"), li = lit("litiges") ? elements("litiges") : [], re = lit("regles") && scene().monde !== "janvier" || peut("regler") ? elements("regles")[0] : null;
    const voit = !!p;
    return h`<h1>Dossier</h1>${voit ? passation(p, peut("remettre")) : ""}
      ${forme("ouvrir_vente", "Ouvrir un dossier de vente", h`${champ("ouvrir_vente", "lot", "Quel lot est vendu ?", { choix: [["", "Choisir"], ...(peut("ouvrir_vente") ? elements("lots") : []).map((x) => [x.identifiant, `${x.numero}, ${x.titulaires ? x.titulaires[0].nom : ""}`])] })}${champ("ouvrir_vente", "demandeur", "Qui demande ?", { choix: [["notaire", "Le notaire"]] })}${champ("ouvrir_vente", "demande_le", "Demande reçue le", { type: "date", defaut: "2027-04-01", aide: "Vous avez quinze jours pour répondre." })}`, "Ouvrir le dossier")}
      ${v && t.nature === "syndic" ? h`<section><h2>Vente en cours</h2><p>Lot ${v.numero} : ${MOTS.etatVente[v.etat].toLowerCase()}.</p>${vers("vente", "Ouvrir la vente", true)}</section>` : ""}
      ${forme("deposer", "Déposer une pièce", h`${champ("deposer", "nature", "Qu'est-ce que c'est ?", { choix: [["assurance", "Une police d'assurance"], ["devis", "Un devis"], ["releve_bancaire", "Un relevé bancaire"], ["rapport_de_controle", "Un rapport de contrôle"], ["autre", "Autre chose"]] })}${champ("deposer", "visibilite", "Qui peut la lire ?", { choix: [["commune", "Tous les copropriétaires"], ["privee", "Seulement les personnes concernées"]] })}${fichier("deposer", "fichier", "Joindre le fichier", "assurance-incendie-2027.pdf")}`, "Déposer")}
      ${forme("regler", "Inscrire les règles de l'immeuble", h`<p>Ce que votre règlement ajoute à la loi : quand se tient l'assemblée, et qui partage quoi.</p>${champ("regler", "effet", "En vigueur depuis le", { type: "date", defaut: "2027-01-01" })}${champ("regler", "periode_debut", "L'assemblée se tient à partir du", { type: "date", defaut: "2027-03-01" })}${champ("regler", "cle", "Une dépense que certains lots partagent", { defaut: "Ascenseur" })}<fieldset class="champ"><legend>Quels lots ?</legend><div class="deux">${(peut("regler") ? elements("lots") : []).map((x) => fichier("regler", "lot_" + x.numero, x.numero, `${x.quotites} quotités`))}</div></fieldset>${fichier("regler", "piece", "Joindre le règlement", "reglement-interieur.pdf")}`, "Inscrire ces règles")}
      ${forme("plaider", "Inscrire un procès", h`${champ("plaider", "role", "L'immeuble", { choix: [["demandeur", "attaque en justice"], ["defendeur", "se défend"]] })}${champ("plaider", "contre", "Contre qui ?", { defaut: "Façades Exemple" })}${champ("plaider", "objet", "À quel sujet ?", { defaut: "Malfaçon de la façade" })}${champ("plaider", "montant", "Somme en jeu, en euros", { defaut: "5 000,00", mode: "decimal" })}${champ("plaider", "numero", "Numéro de rôle", { defaut: "26/123/A" })}${fichier("plaider", "piece", "Joindre la citation", "citation.pdf")}`, "Inscrire")}
      <section><h2>Pièces</h2>${l.length ? h`<ul class="liste">${l.map((x) => h`<li><div class="rang">${lienPiece(x.identifiant, MOTS.piece[x.nature])}<span class="doux petit">${jour(x.deposee_le)}</span></div><p class="doux petit" style="overflow-wrap:anywhere">${x.nom}</p></li>`)}</ul>` : vide("Aucune pièce.", "Statuts, PV, factures et contrats se rangeront ici.")}</section>
      ${li.length && t.nature !== "comptable_externe" ? h`<section><h2>Procès</h2><ul class="liste">${li.map((x) => h`<li><div class="rang"><b>${x.objet}</b>${marque(MOTS.issue[x.issue])}</div><p>${x.partie_adverse ? `Contre ${x.partie_adverse.nom}, pour ` : "Pour "}${euros(x.montant_centimes)}</p></li>`)}</ul></section>` : ""}
      ${re && !scene().agir?.regler ? h`<section><h2>Les règles de l'immeuble</h2><ul class="liste"><li><b>L'assemblée de l'année</b><p>Entre le ${mj(re.periode_debut)} et le ${mj(re.periode_fin)}</p></li>${re.cles.map((c) => h`<li><b>${c.nom}</b><p>Partagé entre ${et(c.lots.map((x) => elements("lots").find((l) => l.identifiant === x.lot)?.numero).filter(Boolean))}</p></li>`)}${re.seuil_concurrence_centimes ? h`<li><b>Plusieurs devis</b><p>Au-dessus de ${euros(re.seuil_concurrence_centimes)}</p></li>` : ""}${re.clauses_ecartees.map((c) => h`<li><b>${c.clause}</b><p>Écrit dans le règlement, mais la loi l'interdit. KoproGo ne l'applique pas.</p>${art(c.article)}</li>`)}</ul><p>${lienPiece(re.piece, "Lire le règlement")}</p></section>` : ""}`;
  },

  vente: () => {
    const v = donnee("vente"), tr = scene().rejoue?.action === "constater" || libre() ? reponse("constater") : null, avant = v.etat === "releves_a_donner" || v.etat === "releves_donnes" ? v.releves_avant_le : v.informations_avant_le;
    if (tr) return h`<h1>Vente du lot ${v.numero}</h1><section><h2>Qui paie quoi</h2><table><thead><tr><th scope="col"></th><th scope="col" class="d">Nadia</th><th scope="col" class="d">Ida</th></tr></thead><tbody><tr><th scope="row">Fonds de roulement</th><td class="d">${euros(tr.roulement_rembourse_centimes)}<br><span class="petit">à lui rendre</span></td><td class="d">${euros(tr.roulement_appele_centimes)}<br><span class="petit">à payer</span></td></tr><tr><th scope="row">Charges de l'année</th><td class="d">${euros(tr.charges_sortant_centimes)}</td><td class="d">${euros(tr.charges_entrant_centimes)}</td></tr></tbody></table>${tr.reserve_inchangee ? h`<p>Le fonds de réserve ne bouge pas. Il reste à l'immeuble.</p>` : ""}</section><section><h2>Le calcul</h2><p>${tr.calcul}</p></section>`;
    return h`<div style="display:grid;gap:6px"><h1>Vente du lot ${v.numero}</h1><p>${marque(MOTS.etatVente[v.etat], v.etat.endsWith("a_donner") ? "attente" : "bon")}</p>${avant && v.etat.endsWith("a_donner") ? h`<p>Réponse au notaire avant le ${jour(avant)}.</p>` : ""}</div>
      ${v.lien_expire_le ? h`<p class="doux">Lien ouvert ${v.lien_ouvertures} fois. Il s'éteint le ${jour(v.lien_expire_le)}.</p>${peut("retirer_lien") ? bouton("retirer_lien", "Couper le lien", {}, !libre()) : ""}` : ""}
      ${forme("constater", "La vente est signée", h`${champ("constater", "acte_le", "Date de l'acte", { type: "date", defaut: "2027-06-15" })}${champ("constater", "nom", "Nouveau copropriétaire", { defaut: "Ida Exemple" })}${champ("constater", "courriel", "Son courriel", { type: "email", defaut: "ida@exemple.invalid" })}${fichier("constater", "piece", "Joindre l'avis du notaire", "avis-du-notaire-lot-A2.pdf")}<p class="doux">Si vous joignez l'acte, masquez le prix.</p>`, "Inscrire la vente")}
      <section><h2>${v.etat.startsWith("releves") ? "Les quatre relevés" : "Les six informations"}</h2>${elementsVente(v.elements)}</section>
      ${peut("remettre_vente") ? h`<section><p>Le notaire reçoit un lien personnel. Il ne crée pas de compte, et vous pouvez couper le lien.</p>${bouton("remettre_vente", "Remettre au notaire")}</section>` : ""}`;
  },

  administration: () => { const l = elements("acps"), trouvees = etat.resultat?.action === "chercher" ? etat.resultat.corps.elements : null, dep = l.length ? elements("depannages")[0] : null; return h`<h1>${peut("inscrire_acp") && !libre() ? "Les ACP" : "Le registre"}</h1>
    ${forme("chercher", "Chercher une personne", champ("chercher", "nom", "Son nom"), "Chercher")}
    ${trouvees ? h`<section class="resultat" id="trouvees"><h2>${trouvees.length ? "Déjà au registre" : "Personne à ce nom"}</h2>${trouvees.length ? h`<ul class="liste">${trouvees.map((p) => h`<li><div class="rang"><b>${p.nom}</b>${p.activee ? marque("Compte actif", "bon") : marque("Pas encore venue", "attente")}</div></li>`)}</ul>` : h`<p>Vous pouvez l'inscrire.</p>`}</section>` : ""}
    ${forme("inscrire_personne", "Inscrire une personne", h`${champ("inscrire_personne", "nom", "Nom", { defaut: "Zoé Exemple" })}${champ("inscrire_personne", "adresse", "Adresse", { defaut: "Rue Haute 12, 1000 Bruxelles" })}${champ("inscrire_personne", "courriel", "Courriel", { type: "email", defaut: "zoe@exemple.invalid" })}`, "Inscrire")}
    ${l.length ? forme("depanner", "Ouvrir un dépannage", h`<p>Vous pourrez lire les pages des Tilleuls, sans rien changer. Tout ce que vous lisez sera noté, et l'ACP le verra.</p>${champ("depanner", "motif", "Pourquoi ?", { defaut: "Le syndic ne voit plus un PV." })}${champ("depanner", "duree", "Pour combien de temps ?", { choix: [["60", "Une heure"], ["120", "Deux heures"], ["240", "Quatre heures, le maximum"]] })}`, "Ouvrir") : ""}
    ${dep && peut("finir_depannage") ? h`<section><h2>Dépannage ouvert</h2><p>${dep.motif}</p><p class="doux">Jusqu'à ${heure(dep.fin)}.</p>${bouton("finir_depannage", "Fermer le dépannage", {})}</section>` : ""}
    ${forme("inscrire_acp", "Inscrire une ACP", h`<p class="doux">Une ACP est l'association des copropriétaires d'un immeuble.</p>${champ("inscrire_acp", "situation", "Adresse de l'immeuble", { defaut: "Rue des Tilleuls 1, 1000 Bruxelles" })}${champ("inscrire_acp", "nom_usuel", "Nom courant", { defaut: "Les Tilleuls" })}${champ("inscrire_acp", "numero", "Numéro d'entreprise", { defaut: "0123.456.749", mode: "numeric" })}${champ("inscrire_acp", "transcription", "Statuts transcrits le", { type: "date", defaut: "2015-06-01" })}${champ("inscrire_acp", "reception", "Immeuble livré le", { type: "date", defaut: "2015-05-01", aide: "La réception provisoire des parties communes." })}${fichier("inscrire_acp", "preuve", "Joindre la preuve de transcription", "transcription-2015.pdf")}`, "Inscrire l'ACP")}
    ${l.length ? h`<ul class="liste">${l.map((a) => h`<li><div class="rang"><b>${a.nom_usuel}</b><span class="doux petit">${a.lots_total} lots</span></div><p class="doux">${a.nom_legal}</p><p>${marque(MOTS.mandat[a.etat_mandat], a.etat_mandat === "en_cours" ? "bon" : "attente")}</p><p>${vers("titres", "Titres")} &nbsp; ${vers("lots", "Lots")}</p></li>`)}</ul>` : vide("Aucune ACP inscrite.", "La première commence par la preuve de transcription de ses statuts.")}
    <p class="doux petit">Vous ne voyez ni les comptes, ni les votes. Pour aider sur un problème, il faut ouvrir un dépannage : il est limité dans le temps, et l'ACP le sait.</p>`; },

  lien: () => { const d = donnee("lien"); return h`<div style="display:grid;gap:6px"><h1>Vente du lot ${d.lot}</h1><p>Informations remises par le syndic, avant la vente.</p>${art("3.94 § 1er")}</div>
    <section><h2>Le point sur le lot</h2>${elementsVente(d.elements)}</section>
    <section><h2>Les fonds de l'immeuble</h2><div class="caisse"><p>Roulement<b>${euros(d.roulement_centimes)}</b></p><p>Réserve<b>${euros(d.reserve_centimes)}</b></p></div></section>
    ${d.litiges.length ? h`<section><h2>Procès en cours</h2><ul class="liste">${d.litiges.map((x) => h`<li><b>${x.objet}</b><p>${euros(x.montant_centimes)} en jeu, rôle ${x.numero_de_role}</p></li>`)}</ul></section>` : ""}
    <section><h2>Documents</h2><ul class="liste">${d.documents.map((x) => h`<li>${lienPiece(x.identifiant, x.nom)}</li>`)}</ul></section>
    <section><h2>Copropriétaires</h2><ul class="liste">${d.participants.map((x) => h`<li><div class="rang"><b>${x.nom}</b><span>${x.lots.join(", ")}</span></div><p class="doux">${x.adresse}</p></li>`)}</ul></section>`; },
};
const mj = (t) => { const [m, j] = t.split("-").map(Number); return `${j === 1 ? "1er" : j} ${MOIS[m - 1]}`; };
const LOTS_MENU = ["A1", "A2", "B1", "B2", "C1", "C2", "G1", "G2"].map((numero) => ({ numero }));
const periode = (p) => { const m = /^(\d{4})-T(\d)$/.exec(p); return m ? `${["Premier", "Deuxième", "Troisième", "Quatrième"][m[2] - 1]} trimestre ${m[1]}` : p; };
const parPersonne = (id) => participants().find((p) => p.personne === id);
const nomDe = (id) => parPersonne(id)?.nom ?? "";

const formePreparer = () => { const sans = peut("preparer") && donnee("acp").etat_mandat === "absent"; return forme("preparer", sans ? "Réunir une assemblée" : "Préparer l'assemblée", h`${sans ? h`<p>Vous la demandez au nom du conseil de copropriété.</p>` : ""}<div class="deux">${champ("preparer", "le", "Date", { type: "date", defaut: sans ? "2028-05-20" : "2027-03-12" })}${champ("preparer", "heure", "Heure", { type: "time", defaut: sans ? "10:00" : "19:00" })}</div>${champ("preparer", "lieu", "Lieu", { defaut: sans ? "Hall de l'immeuble" : "Salle communale" })}`, "Créer l'assemblée"); };

const quiEstLa = (a) => !a.presences?.length ? "" : h`<details class="ligne"><summary><b>Qui est là</b><span class="ouvre"><span class="o">Voir</span><span class="f">Fermer</span></span></summary><div class="dedans"><ul class="liste">${a.presences.map((p) => h`<li><b>${p.nom}</b><span class="doux">${p.a_distance ? "à distance" : MOTS.mouvement[p.mouvement]}${p.mandataire ? ` à ${p.mandataire.nom}` : ""}${p.mouvement === "arrivee" ? ` à ${heure(p.a)}` : ""}</span></li>`)}</ul></div></details>`;
function quorum(a, court) {
  const q = a.quorum, la = new Set((a.presences ?? []).flatMap((p) => parPersonne(p.personne)?.lots ?? []));
  const lots = elements("lots"), connus = (a.presences ?? []).every((p) => parPersonne(p.personne));
  if (court || !connus) return h`<section><h2>${q.atteint ? "L'assemblée peut décider" : "L'assemblée ne peut rien décider"}</h2><p><b>${q.tetes_presentes} copropriétaires sur ${q.tetes_total}</b> à l'ouverture, avec ${nombre(q.quotites_presentes)} quotités sur ${nombre(q.quotites_total)}. ${art("3.87 § 5")}</p>${quiEstLa(a)}</section>`;
  return h`<section><div class="hero apres"><h2>${a.etat === "close" && q.atteint ? "L'assemblée pouvait décider" : q.atteint ? "L'assemblée peut décider" : "L'assemblée ne peut rien décider"}</h2><p><b>${q.tetes_presentes} copropriétaires sur ${q.tetes_total}</b>, avec ${nombre(q.quotites_presentes)} quotités sur ${nombre(q.quotites_total)}, à l'ouverture.</p>${facade(lots, (l) => la.has(l.numero) ? "allume" : "eteint", `Présents ou représentés : ${et([...la])}`)}</div>${cle(["allume", "présent ou représenté"], ["eteint", "absent"])}
    <p>${MOTS.quorum[q.par]}</p>${art("3.87 § 5")}
    ${quiEstLa(a)}</section>`;
}

function formeOuvrir(a) {
  const l = participants(), v = saisie("ouvrir"), rep = Object.values(v).includes("represente");
  return h`<form class="saisie" data-agir="ouvrir" novalidate><h2>Qui est là ?</h2><p class="doux">Notez chacun. KoproGo compte, et dit si l'assemblée peut décider.</p>
    <div>${l.map((p) => h`<fieldset class="votant large"><legend><b>${p.nom}</b><span class="doux petit">${p.poids.join(", ")} quotités</span></legend><div class="choix quatre">${[["absent", "Absent"], ["present", "Présent"], ["distance", "À distance"], ["represente", "Représenté"]].map(([k, t]) => h`<label style="${k === "absent" ? "--c:#dfe6e2;--t:#15211c" : ""}"><input type="radio" name="${p.personne}" id="o-${p.personne.slice(-3)}-${k}" value="${k}"${(v[p.personne] ?? "absent") === k ? h` checked` : ""}><span>${t}</span></label>`)}</div></fieldset>`)}</div>
    <div data-si="*=represente"${rep ? "" : h` hidden`} style="display:grid;gap:12px">${champ("ouvrir", "par", "Représenté par", { defaut: "Rita Exemple" })}${fichier("ouvrir", "procuration", "Joindre la procuration", "procuration-omar.pdf")}</div>
    ${champ("ouvrir", "president", "Qui préside ?", { defaut: ID.nadia, aide: "Une personne copropriétaire.", choix: l.map((p) => [p.personne, p.nom]) })}
    ${retour("ouvrir")}<button type="submit" class="bouton fort">Ouvrir la séance</button></form>`;
}

const votants = (a) => (a.presences ?? []).map((p) => ({ ...p, ...parPersonne(p.personne), par: p.mandataire?.nom }));
function facadeVive(action) {
  if (action !== "voter") return "";
  const a = donnee("assemblee"), v = saisie("voter"), de = {};
  for (const p of votants(a)) for (const l of p.lots) de[l] = v[p.personne] || "allume";
  return facade(elements("lots"), (l) => de[l.numero] ?? "eteint", "Votes notés : " + (votants(a).filter((p) => v[p.personne]).map((p) => `${p.nom} ${v[p.personne]}`).join(", ") || "aucun"));
}
function formeVote(a, p) {
  const v = saisie("voter"), rate = etat.resultat?.action === "voter" ? etat.resultat.corps : null;
  return h`<form class="saisie" data-agir="voter" novalidate><div><p class="doux">Point ${p.rang}</p><h2 style="font-size:1.5rem">${p.intitule}</h2><p>${MOTS.majorite[p.majorite]}. ${art(p.article)}</p>${p.mandat ? h`<p>Mandat ${dates(p.mandat)}, ${MOTS.remuneration[p.mandat.remuneration]}.</p>` : ""}</div>
    <div class="hero" style="margin:0 -14px" data-facade-vive>${facadeVive("voter")}</div>
    <button type="button" class="bouton" data-faire="tous_pour">Tout le monde vote pour</button>
    <div>${votants(a).map((x) => h`<fieldset class="votant"><legend><b>${x.nom}</b><span class="doux petit">${x.poids.join(", ")} voix${x.par ? `, par ${x.par}` : ""}</span></legend><div class="choix">${[["pour", "Pour", "#1d5c45"], ["contre", "Contre", "#96301c"], ["abstention", "S'abstient", "#485850"]].map(([k, t, c]) => h`<label style="--c:${c}"><input type="radio" name="${x.personne}" id="v-${x.personne.slice(-3)}-${k}" value="${k}"${v[x.personne] === k ? h` checked` : ""}><span>${t}</span></label>`)}</div></fieldset>`)}</div>
    ${rate ? h`${resultatVote(rate)}<div class="imprevu"><p>Voilà ce que ces votes donneraient. Pour suivre le parcours, revenez aux votes prévus.</p><button type="button" data-faire="remettre" data-action="voter">Remettre les votes prévus</button></div>` : ""}
    ${retour("voter")}<button type="submit" class="bouton fort">Compter les voix</button></form>`;
}

function charge(c) {
  const genre = { brouillon: "attente", valide: "attente", payee: "bon" }, miens = ["coproprietaire"].includes(titreCourant().nature);
  const action = !libre() && ((peut("valider") && c.etat === "brouillon") || (peut("payer") && (c.etat === "valide" || c.motif_urgence)) || (peut("annuler_charge") && c.etat === "valide"));
  const garde = scene().agir?.payer && scene().agir?.valider && c.motif_urgence;
  return h`<details class="ligne"${action || etat.refus?.objet === c.identifiant ? h` open` : ""}><summary><b>${c.libelle}</b><b>${euros(c.centimes)}</b><span class="doux petit">${c.fournisseur.nom}, ${jour(c.date)}</span>${marque(MOTS.charge[c.etat], genre[c.etat] ?? "")}</summary><div class="dedans">
    <p>${c.motif_urgence ? h`<b>Dépense urgente.</b> Motif du syndic : ${c.motif_urgence}` : h`Permise par ${MOTS.fondement[c.fondement.nature]}.`}</p>
    <p>${lienPiece(c.piece, "Lire la facture")}</p>
    ${c.parts.length ? h`<div><h3>${miens ? "Votre part" : "La part de chaque lot"}</h3><table><tbody>${c.parts.map((p) => h`<tr><th scope="row">${p.lot}</th><td>${miens ? h`<span class="petit">${p.calcul}</span>` : h`<span class="doux petit">${elements("lots").find((l) => l.numero === p.lot)?.quotites} quotités</span>`}</td><td class="d">${euros(p.centimes)}</td></tr>`)}</tbody></table></div>` : ""}
    ${vise(c.identifiant, () => h`${c.etat === "brouillon" && !garde ? bouton("valider", "Valider cette facture", { charge: c.identifiant }, !libre()) : ""}
    ${c.etat === "valide" || (c.etat === "brouillon" && c.motif_urgence) ? forme("payer", libre() ? "Noter le paiement" : "Noter le paiement", h`${cache("charge", c.identifiant)}${c.motif_urgence ? cache("urgence", c.motif_urgence) : ""}${champ("payer", "date", "Payé le", { type: "date", defaut: c.motif_urgence ? "2028-04-05" : "2027-02-10" })}${champ("payer", "iban", "Vers le compte", { defaut: "BE68 5390 0754 7034" })}<p class="doux">KoproGo ne fait pas le virement. Il en garde la trace.</p>`, c.motif_urgence ? "Valider et noter le paiement" : "Noter le paiement") : ""}
    ${c.etat === "valide" ? forme("annuler_charge", libre() ? "Annuler cette facture" : "", h`${cache("charge", c.identifiant)}${champ("annuler_charge", "motif", "Pourquoi l'annuler ?", { defaut: "Facture encodée deux fois" })}<p class="doux">Rien ne s'efface : la facture reste, marquée « annulée ».</p>`, "Annuler cette facture") : ""}`)}</div></details>`;
}

const elementsVente = (l) => h`<ul class="liste">${l.map((e) => h`<li><div class="rang"><b>${MOTS.vente[e.element]}</b>${e.centimes != null ? h`<b>${euros(e.centimes)}</b>` : ""}</div>${e.explication ? h`<p>${e.explication}</p>` : ""}${e.pieces.map((x) => h`<p>${lienPiece(x, e.element === "dernier_bilan" ? "Lire le bilan" : "Lire le PV")}</p>`)}</li>`)}</ul>`;

function passation(p, agit) {
  const manque = new Set(p.manquants), n = p.elements.length;
  return h`<section><h2>${p.etat === "remise" ? "Dossier transmis" : "Dossier à transmettre"}</h2><p>De ${p.sortant.nom} à ${p.destinataire.nom}, avant le ${jour(p.echeance)}.</p>${art("3.89 § 5, 7°")}
    <ul class="liste">${[...p.elements].sort((a, b) => manque.has(b.element) - manque.has(a.element)).map((e) => h`<li><div class="rang"><span>${MOTS.passation[e.element]}</span>${manque.has(e.element) ? marque("Manque", "non") : e.pieces.length ? marque("Prêt", "bon") : marque("Expliqué", "attente")}</div>${e.explication ? h`<p class="doux">${e.explication}</p>` : ""}</li>`)}</ul>
    ${agit ? forme("remettre", "", h`${champ("remettre", "sinistres", "Sinistres : pourquoi n'y a-t-il aucune pièce ?", { long: true, aide: "Votre explication ira dans le dossier." })}`, `Remettre le dossier à ${prenom(p.destinataire.nom)}`) : ""}</section>`;
}

window.addEventListener("error", () => { document.getElementById("app").insertAdjacentHTML("afterbegin", "<p>La maquette s'est perdue. <a href='#/'>Revenir au début</a></p>"); });
charger().then(depuisAdresse);
