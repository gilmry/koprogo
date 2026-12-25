// Lot 5 : le dossier et ses pièces, la passation entre deux syndics, la preuve, mes données.
const PIECES = "get_acps_acp_pieces", PASSATION = "get_acps_acp_passations_passation", REMETTRE = "post_acps_acp_passations_passation_remise", PREUVE = "get_acps_acp_preuve", CORRIGER_MOI = "put_moi_coordonnees", EFFACER_MOI = "post_moi_effacement";

// --- Le dossier ---
function dossier() {
  const a = lis("get_acps_acp"), lit = peut(PIECES), voit = peut(PASSATION);
  if (!lit && !voit) return pageInconnue();
  if (etat.vue === "passation") return voit ? laPassation() : pageInconnue();
  if (!lit) return h`<h1>Le dossier</h1><p>Votre titre de syndic est terminé. Il vous reste ce dossier à remettre.</p>${passationEnBref(a)}`;
  return h`<h1>Le dossier</h1>${passationEnBref(a)}${lesPieces()}
    ${peut(DEPOSER) ? h`<section>${ranger("deposer", "Déposer une pièce", formulaireDepot())}</section>` : null}${lesActions()}`;
}
/** Le contrat ne trie pas les pièces : le tri porte sur celles que l'écran a déjà reçues. */
function lesPieces() {
  const premiere = lis(PIECES), autre = etat.suite ? reponseDe(PIECES, etat.scene.suite).corps : null, l = [...premiere.elements, ...(autre?.elements ?? [])], encore = (autre ?? premiere).suivant;
  const natures = [...new Set(l.map((p) => p.nature))].sort((x, y) => MOTS.nature[x].localeCompare(MOTS.nature[y], "fr")), voulue = etat.vue, vues = voulue ? l.filter((p) => p.nature === voulue) : l;
  if (voulue && !natures.includes(voulue)) natures.push(voulue);
  return h`<section class="montre" data-lit="${PIECES}" style="display:grid;gap:12px"><h2>Les pièces</h2>${DIT_DU_DOSSIER[role()] && h`<p>${DIT_DU_DOSSIER[role()]}</p>`}
    ${(l.length > 1 || voulue) && h`<div class="champ"><label for="tri">Montrer</label><select id="tri" data-tri><option value="">Toutes les pièces</option>${natures.map((n) => h`<option value="${n}" ${n === voulue ? "selected" : ""}>${MOTS.nature[n]}</option>`)}</select></div>`}
    ${vues.length ? h`<ul class="liste">${vues.map(unePiece)}</ul>` : l.length ? h`<p>Aucune pièce de cette sorte${encore ? " parmi celles déjà lues" : ""}.</p>` : vide("Aucune pièce.", "La première pièce déposée s'affichera ici.", "aucune_piece")}
    ${encore && etat.scene.suite && h`<div class="boutons"><button type="button" class="bouton" data-faire="suite">Voir les pièces plus anciennes</button></div>`}</section>`;
}
FAIRE.suite = () => { etat.suite = true; note(PIECES, reponseDe(PIECES, etat.scene.suite)); dessine(); };
const DIT_DU_DOSSIER = {
  conseil: "Le syndic sait quand vous ouvrez une pièce de gestion.",
  comptable: "Vous voyez les pièces des comptes.",
  admin: "Vous voyez les pièces que vous avez déposées, et celle d'un titre qui attend votre confirmation.",
};
const taille = (o) => o < 1e6 ? `${Math.max(1, Math.round(o / 1e3))} ko` : `${(o / 1e6).toFixed(1).replace(".", ",")} Mo`;
function unePiece(p) {
  if (p.retiree_le) return h`<li data-etat="piece_retiree"><div class="rang"><b>Pièce retirée</b>${marque("Retirée")}</div><span>${MOTS.nature[p.nature]}, au dossier depuis le ${jour(p.deposee_le)}.</span><p class="petit">Son contenu a été effacé le ${jourHeure(p.retiree_le)}. L'acte qui la cite reste valable.</p></li>`;
  const prive = p.visibilite === "privee";
  return h`<li ${prive ? h`data-etat="piece_privee"` : ""}><div class="rang"><b>${MOTS.nature[p.nature]}</b>${prive && marque("Privée", "attente")}</div><span>Au dossier depuis le ${jour(p.deposee_le)}, ${taille(p.octets)}.</span>${prive && h`<p class="petit">${quiLaLit(p)}</p>`}${lirePiece(p.nom)}</li>`;
}
/** Un nom, quand un autre écran le donne à cette personne. Sinon, l'écran compte sans nommer. */
function quiEst(id) {
  const m = lis("get_moi"); if (id === m.personne) return "vous";
  return (peut(LOTS_OP) && personneDe(id)) || (peut("get_acps_acp_titres") && liste("get_acps_acp_titres").find((t) => t.personne === id)?.nom) || "une personne";
}
function quiLaLit(p) {
  const noms = (p.lisible_par ?? []).map(quiEst), connus = noms.filter((n) => n !== "une personne"), reste = noms.length - connus.length;
  if (!noms.length) return "Peu de personnes la lisent.";
  if (!connus.length) return `Lisible par ${unOuDes(reste, "personne", "personnes")}.`;
  return `Lisible par ${enFil([...connus, ...(reste ? [unOuDes(reste, "autre personne", "autres personnes")] : [])])}.`;
}

// --- Déposer ---
const DEPOTS = { conseil: ["rapport_de_controle"], commissaire: ["rapport_de_controle"], comptable: ["facture"], delegue: ["facture"], admin: ["proces_verbal", "statuts", "jugement", "acte_de_vente", "declaration_bce", "assurance", "agreation"] };
function formulaireDepot() {
  const c = "deposer", r = role();
  if (r === "copro") return h`<p>Ici, vous ne déposez que deux choses. Chacune a sa page.</p><ul class="liste"><li><a href="${lienVers("moi")}">Votre accord pour recevoir les convocations par courriel</a></li><li><a href="${lienVers("assemblee")}">Une requête signée, pour demander une assemblée</a></li></ul><p>Toute autre pièce se remet au syndic.</p>`;
  const natures = DEPOTS[r] ?? Object.keys(MOTS.nature).filter((n) => n !== "convocation"), syndic = r === "syndic";
  const gens = syndic ? [...new Map([...liste(LOTS_OP).flatMap((x) => x.titulaires ?? []), ...liste("get_acps_acp_titres").filter((t) => t.personne && t.etat === "en_cours")].map((t) => [t.personne, t.nom])).entries()].filter(([id]) => id !== lis("get_moi").personne) : [];
  const litiges = syndic && peut(LITIGES) ? liste(LITIGES) : [], pieces = syndic ? lis(PIECES).elements.filter((p) => !p.retiree_le) : [];
  return formulaire(c, DEPOSER, "Déposer cette pièce", champ(c, "nature", "Quelle pièce", { choix: Object.fromEntries(natures.map((n) => [n, MOTS.nature[n]])) }),
    syndic && champ(c, "visibilite", "Qui peut la lire", { choix: { commune: "Tous ceux qui lisent le dossier", privee: "Seulement les personnes que je choisis" }, aide: "Une pièce qui parle de la vie d'une personne se dépose en privé." }),
    syndic && h`<fieldset class="champ si-privee"><legend>Les personnes</legend>${gens.map(([id, nom]) => h`<label class="ligne-choix"><input type="checkbox" name="lisible_par:${id}" ${valeur(c, "lisible_par:" + id, false) ? "checked" : ""}><span>${nom}</span></label>`)}</fieldset>`,
    syndic && h`<div class="si-avocat">${litiges.length ? champ(c, "litige", "Pour quelle action en justice", { choix: Object.fromEntries(litiges.map((x) => [x.identifiant, x.objet])), aide: "La partie adverse ne la lira pas." }) : h`<p>Inscrivez d'abord l'action en justice : cette pièce s'y rattache.</p>`}</div>`,
    syndic && h`<div class="si-traduction">${champ(c, "traduction_de", "Traduction de", { choix: Object.fromEntries(pieces.map((p) => [p.identifiant, p.nom])) })}</div>`,
    fichier(c, "Choisir le fichier", "piece-exemple.pdf"), h`<p class="petit">PDF, JPEG ou PNG, 20 Mo au plus. Une pièce déposée ne se remplace pas.</p>`);
}

// --- La passation : le syndic qui part remet le dossier au suivant ---
const enRetard = (p, a) => p.etat === "ouverte" && a.lu_au > p.echeance;
function passationEnBref(a) {
  if (!["syndic", "conseil", "commissaire", "depannage"].includes(role()) && !a.passation) return null;
  if (a.passation && !peut(PASSATION)) return null;
  if (!a.passation) return h`<section><h2>Passation</h2><p data-etat="aucune_passation">Aucune passation en cours.</p></section>`;
  const finie = etat.recu[REMETTRE] || lis(PASSATION).etat === "remise";
  // Sans syndic suivant, la personne qui présidait la dernière assemblée reçoit et lit (M6).
  const pourMoi = role() === "copro" && !sortant();
  if (finie) return h`<section><h2>Passation</h2><div class="carte"><b>${pourMoi ? "Le dossier du syndic vous est remis." : "Le dossier est remis."}</b><p>${pourMoi ? "Vous présidiez la dernière assemblée, et aucun syndic ne suit encore." : "Les douze éléments se lisent encore."}</p><div class="boutons"><a class="bouton" href="${lienVers("dossier", "passation")}">Voir la passation</a></div></div></section>`;
  return h`<section><h2>Passation</h2><div class="carte travail"><b>${sortant() ? "Votre dossier est à remettre." : "Le syndic qui part remet le dossier."}</b><p>Douze éléments passent d'un syndic au suivant.</p><div class="boutons"><a class="bouton ${sortant() ? "fort" : ""}" href="${lienVers("dossier", "passation")}">${sortant() ? "Remettre le dossier" : "Voir la passation"}</a></div></div></section>`;
}
const resteJours = (du, au) => { const n = joursEntre(du, au); return n ? `Il reste ${unOuDes(n, "jour", "jours")}.` : "C'est le dernier jour."; };
function laPassation() {
  const a = lis("get_acps_acp"), p = etat.recu[REMETTRE] ?? lis(PASSATION), tard = enRetard(p, a), remise = p.etat === "remise", mien = sortant(), n = p.manquants.length;
  const connues = peut(PIECES) ? lis(PIECES).elements : [], retiree = (id) => connues.some((x) => x.identifiant === id && x.retiree_le);
  return h`<div class="montre" data-lit="${PASSATION}" data-etat="${remise ? "passation_remise" : "passation_ouverte"} ${tard ? "passation_en_retard" : ""}" style="display:grid;gap:20px"><div style="display:grid;gap:10px">${peut(PIECES) || !remise ? h`<a href="${lienVers("dossier")}">Retour au dossier</a>` : null}<h1>La passation</h1>
      <p>${p.sortant.nom} ${remise ? "a remis" : "remet"} le dossier ${p.destinataire ? h`à <b>${p.destinataire.nom}</b>${a.syndic ? "" : ", qui présidait la dernière assemblée"}` : "à la personne qui présidait la dernière assemblée"}.</p>${!a.syndic && h`<p>Il n'y a pas encore de syndic suivant.</p>`}</div>
    ${remise ? h`<div class="note bonne"><b>Le dossier est remis.</b><p>Chaque élément a sa pièce, ou dit pourquoi il manque.</p>${mien && h`<div class="boutons"><a class="bouton" href="${lienVers("moi")}">Revenir à mon compte</a></div>`}</div>`
      : h`<div class="note ${tard ? "grave" : ""}"><b>${tard ? `En retard : il fallait remettre avant le ${jour(p.echeance)}.` : `À remettre au plus tard le ${jour(p.echeance)}. ${resteJours(a.lu_au, p.echeance)}`}</b><p>${n ? `${unOuDes(n, "élément manque", "éléments manquent")} encore : ${enFil(p.manquants.map((m) => MOTS.passation[m].toLowerCase()))}.` : "Rien ne manque."}</p></div>`}
    <section><h2>Les douze éléments</h2><ul class="liste">${p.elements.map((e) => unDesDouze(e, p, retiree))}</ul></section>
    ${!remise && mien && peut(REMETTRE) && h`<section><h2>Remettre le dossier</h2>${formulaireRemise(p)}</section>`}
    ${!remise && !mien && role() === "syndic" && h`<p class="petit">Seul le syndic qui part complète ce dossier.</p>`}</div>`;
}
function unDesDouze(e, p, retiree) {
  const nom = MOTS.passation[e.element], manque = p.manquants.includes(e.element), lues = e.pieces.filter((x) => !retiree(x));
  return h`<li><div class="rang"><b>${nom}</b>${marque(manque ? "Manque" : e.pieces.length ? "Au dossier" : "Expliqué", manque ? "non" : e.pieces.length ? "bon" : "attente")}</div>
    ${e.explication && h`<p>${e.explication}</p>`}${lues.length < e.pieces.length && h`<p class="petit">Une pièce a été retirée. Son contenu n'existe plus.</p>`}
    ${lues.map((x, i) => lirePiece(nom[0].toLowerCase() + nom.slice(1) + (lues.length > 1 ? `, pièce ${i + 1}` : "")))}</li>`;
}
function formulaireRemise(p) {
  const c = "remettre", refuse = !!refusDe(c) && refusDe(c).statut === "422";
  return formulaire(c, REMETTRE, "Remettre le dossier", p.manquants.length ? h`<p>Pour chaque élément qui manque, joignez une pièce, ou dites pourquoi elle manque.</p>` : null,
    p.manquants.map((m) => { const vide = refuse && !valeur(c, "explication:" + m).trim() && !valeur(c, "fichier:" + m, false); return h`<fieldset class="champ" ${vide ? h`data-etat="champ_designe"` : ""}><legend>${MOTS.passation[m]}</legend>${vide && h`<p class="faux">Rien n'est joint ni expliqué.</p>`}${fichier(c, "Joindre une pièce", m.replace(/_/g, "-") + ".pdf", m)}${champ(c, "explication:" + m, "Ou pourquoi elle manque", { long: true })}</fieldset>`; }),
    h`<p class="petit">Après la remise, vous ne pourrez plus rien faire sous ce titre.${lis("get_moi").titres.some((t) => t.nature === "coproprietaire" && t.etat === "en_cours") ? " Vous gardez vos droits de copropriétaire." : ""}</p>`);
}

// --- La preuve : rien n'a été changé après coup ---
function laPreuve() {
  if (!peut(PREUVE)) return null;
  const r = etat.preuve;
  return h`<section><h2>La preuve</h2><p>Chaque acte est lié au précédent. Si l'un a été changé après coup, la vérification le voit.</p>
    ${r?.statut >= "400" ? h`<div class="refus" role="alert" data-refus="${PREUVE}">${texteDuRefus(r.corps)}</div>` : r && resultatDePreuve(r.corps)}
    <div class="boutons"><button type="button" class="bouton" data-faire="verifier" data-lirait="${PREUVE}" ${etat.verifie ? "disabled" : ""}>${etat.verifie ? "Vérification en cours" : r ? "Vérifier de nouveau" : "Vérifier la chaîne"}</button></div></section>`;
}
function resultatDePreuve(p) {
  if (p.intacte) return h`<div class="carte" data-lit="${PREUVE}" data-etat="preuve_intacte"><div class="rang"><b>Rien n'a été changé.</b>${marque("Intacte", "bon")}</div><p>${unOuDes(p.entrees, "acte vérifié", "actes vérifiés")}. Le dernier date du ${jourHeure(p.derniere.le)}.</p>
    <p>Pour comparer plus tard, notez le numéro ${nb(p.derniere.rang)} et cette empreinte :</p><p class="empreinte">${p.derniere.empreinte}</p></div>`;
  return h`<div class="note grave" data-lit="${PREUVE}" data-etat="preuve_rompue"><b>La chaîne est rompue à l'acte numéro ${nb(p.premiere_rupture)}.</b><p>Cet acte, ou un acte d'avant, a été changé après coup. La vérification ne répare rien et ne change rien. Prévenez le conseil et la personne qui tient le serveur.</p></div>${aEcrire("Quel acte est-ce ?", "Le serveur donne un numéro, pas le nom de l'acte.")}`;
}
FAIRE.verifier = async () => {
  etat.verifie = true; etat.preuve = null; dessine();
  await attendre(400);
  const r = reponseDe(PREUVE, etat.force[PREUVE] ?? etat.lectures[PREUVE]); note(PREUVE, r); etat.verifie = false;
  if (r.corps.code === "non_connecte") { delete etat.force[PREUVE]; etat.retour = { page: etat.page, vue: etat.vue }; va("connexion"); etat.avis = { op: PREUVE, ...r, etat: "session_finie" }; return dessine(true); }
  etat.preuve = r; dessine(false, r.statut >= "400" ? ".refus" : "[data-etat^=preuve]");
};

// --- Mes données ---
function donnees() {
  const d = lis(DONNEES_MOI), k = { ...d.coordonnees, ...etat.recu[CORRIGER_MOI] }, c = "coordonnees", avant = d.apres_correction ?? [];
  return h`<div class="montre" data-lit="${DONNEES_MOI}" style="display:grid;gap:20px"><div style="display:grid;gap:6px"><a href="${lienVers("moi")}">Retour à mon compte</a><h1>Mes données</h1><p>Ce que KoproGo garde sur vous.</p></div>
    <section><h2>Votre nom</h2><p><b>${d.nom}</b></p><p class="petit">Il ne se corrige pas ici. S'il est mal écrit, demandez à la personne qui tient le serveur.</p></section>
    <section><h2>Où vous joindre</h2>
      ${etat.attendu && h`<div class="note" data-etat="courriel_en_attente"><b>Un courriel vient de partir à ${etat.attendu}.</b><p>Ouvrez le lien qu'il contient. D'ici là, ${k.courriel} sert encore, et il est prévenu du changement.</p></div>${aEcrire("Et demain ?", "Quand vous reviendrez ici, rien ne dira plus que ce courriel attend. La réponse du serveur ne le rend pas.")}`}
      ${formulaire(c, CORRIGER_MOI, "Enregistrer", champ(c, "adresse", "Adresse postale", { defaut: k.adresse, auto: "street-address" }), champ(c, "courriel", "Courriel", { type: "email", defaut: k.courriel, auto: "email", aide: "Un nouveau courriel ne sert qu'une fois confirmé par le lien qu'il reçoit." }), champ(c, "telephone", "Téléphone, si vous voulez", { type: "tel", defaut: k.telephone ?? "", auto: "tel" }))}</section>
    <section><h2>Vos titres</h2>${d.titres.length ? h`<ul class="liste">${d.titres.map((t) => h`<li><div class="rang"><b>${MOTS.titre[t.nature]}</b>${marque(MOTS.etatTitre[t.etat], PUCES[t.etat])}</div><span>${nomDe(t.acp)}. ${periode(t)}.</span></li>`)}</ul>` : h`<p>Aucun titre.</p>`}</section>
    <section><h2>Qui a lu votre adresse</h2>${d.consultations.length ? h`<ul class="liste">${d.consultations.map((x) => h`<li class="quand">${dateCourte(x.le)}<div><b>${x.nom}</b><span>A demandé ${MOTS.consultation[x.objet] ?? "vos données"}.</span><span class="petit doux">${jourHeure(x.le)}</span></div></li>`)}</ul>` : h`<p>Personne n'a demandé une liste où vous figurez.</p>`}</section>
    ${avant.length > 0 && h`<section data-etat="ancien_titulaire">${avoirsRendus(avant)}</section>`}
    <section><h2>Partir</h2>${ranger("effacer", "Demander l'effacement de ma fiche", formulaire("effacer", EFFACER_MOI, "Effacer ma fiche", h`<p>Votre nom, votre adresse et votre courriel sont effacés. Les actes de l'ACP restent, sans votre nom. Cela ne se défait pas.</p><p>Tant qu'un titre est en cours, l'effacement est refusé.</p>`, champ("effacer", "motif", "Motif", { long: true, defaut: "J'ai vendu mon lot." })), aEcrire("Et votre nom dans un procès-verbal signé ?", "Le fichier garde ce qui y est écrit. La règle attend l'avis d'un juriste.")) }</section></div>`;
}

Object.assign(PAGES, { dossier });
Object.assign(GESTES, {
  deposer: { fait: (r) => `${r.nom} est au dossier.` },
  remettre: { fait: "Le dossier est remis.", vers: ["dossier", "passation"] },
  coordonnees: { avant: (v) => { etat.attendu = v.courriel !== dessous(DONNEES_MOI).coordonnees.courriel ? v.courriel : null; }, fait: "Vos coordonnées sont enregistrées." },
  effacer: { fait: "Votre fiche est effacée. Les actes de l'ACP restent, sans votre nom.", vers: ["connexion"] },
});
