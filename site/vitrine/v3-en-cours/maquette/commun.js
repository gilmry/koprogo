// Ce que toutes les pages partagent : cadre, menu, refus, attente, champs.
// Les pages d'une ACP, dans l'ordre du menu. « lire » : le droit qui les ouvre.
const PAGES_ACP = {
  accueil: { lire: "get_acps_acp" }, titres: { lire: "get_acps_acp_titres" },
  assemblee: { lire: "get_acps_acp_assemblees_assemblee" }, "ma-part": { lire: "get_acps_acp_ma_part" }, comptes: { lire: "get_acps_acp_exercices_exercice" },
  registre: { lire: "get_acps_acp_decisions" }, lots: { lire: "get_acps_acp_lots" }, dossier: { lire: "get_acps_acp_pieces" },
};
/** Le dossier s'ouvre aussi à qui n'y lit que sa passation : le syndic sortant. */
const ouvreLaPage = (p, d) => d.includes(PAGES_ACP[p].lire) || (p === "dossier" && d.includes("get_acps_acp_passations_passation"));

// --- Dates : celles du serveur, écrites en clair ---
const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
const MOIS_COURTS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."];
const jour = (d) => { const [a, m, j] = d.slice(0, 10).split("-").map(Number); return `${j === 1 ? "1er" : j} ${MOIS[m - 1]} ${a}`; };
const aHeure = (d) => `${Number(d.slice(11, 13))} h${d.slice(14, 16) === "00" ? "" : " " + d.slice(14, 16)}`;
const jourHeure = (d) => `${jour(d)} à ${aHeure(d)}`;
const periode = (t) => t.fin ? `Du ${jour(t.debut)} au ${jour(t.fin)}` : `Depuis le ${jour(t.debut)}`;
const dateCourte = (d) => h`<div class="jour"><b>${Number(d.slice(8, 10))}</b><span>${MOIS_COURTS[d.slice(5, 7) - 1]}</span></div>`;

const marque = (texte, ton = "") => h`<span class="marque ${ton}">${texte}</span>`;
const vide = (quoi, suite, nom) => h`<div class="vide" ${nom ? h`data-etat="${nom}"` : ""}><b>${quoi}</b>${suite}</div>`;
/** Une partie d'écran qui montre une lecture : la trace la cherche pour savoir que la réponse se voit. */
const montre = (op, ...contenu) => h`<div class="montre" data-lit="${op}" style="display:grid;gap:12px;min-width:0">${contenu}</div>`;

// --- Saisir ---
const valeur = (cle, nom, defaut = "") => etat.saisie[cle]?.[nom] ?? etat.scene.valeurs?.[cle.split(":")[0]]?.[nom] ?? defaut;
const refusDe = (cle) => etat.refus?.cle === cle ? etat.refus : null;
function champ(cle, nom, libelle, { type = "text", defaut = "", aide, choix, long, auto, etat: nomEtat } = {}) {
  const v = valeur(cle, nom, defaut), id = `${cle}-${nom}`.replace(/[^\w-]/g, "_"), faux = refusDe(cle)?.corps.champ === nom && !refusConnu(refusDe(cle)).dit;
  const dit = [aide && id + "-aide", faux && id + "-faux"].filter(Boolean).join(" ");
  const a = h`id="${id}" name="${nom}" ${dit ? h`aria-describedby="${dit}"` : ""} ${faux ? h`aria-invalid="true"` : ""}`;
  const saisie = choix ? h`<select ${a}>${Object.entries(choix).map(([k, t]) => h`<option value="${k}" ${k === v ? "selected" : ""}>${t}</option>`)}</select>`
    : long ? h`<textarea ${a}>${v}</textarea>` : h`<input ${a} type="${type}" value="${v}" ${auto ? h`autocomplete="${auto}"` : ""} ${nom === "code" ? h`inputmode="numeric"` : ""}>`;
  return h`<div class="champ" ${faux ? h`data-etat="champ_designe ${nomEtat ?? ""}"` : ""}><label for="${id}">${libelle}</label>${aide && h`<p class="aide" id="${id}-aide">${aide}</p>`}${saisie}${faux && h`<p class="faux" id="${id}-faux">Ce champ est à corriger.</p>`}</div>`;
}
/** Un fichier d'exemple, jamais un vrai : la maquette ne lit rien sur l'appareil. */
function fichier(cle, libelle, exemple, nom = "piece") {
  const c = valeur(cle, "fichier:" + nom, false), id = `${cle}-f-${nom}`.replace(/[^\w-]/g, "_"), vise = refusDe(cle)?.corps.champ, faux = vise === nom || (nom === "piece" && vise === "fichier");
  return h`<div class="champ" ${faux ? h`data-etat="champ_designe"` : ""}>${faux && h`<p class="faux" id="${id}-faux">${vise === "fichier" ? "Ce fichier est à changer : PDF, JPEG ou PNG, 20 Mo au plus." : "Ce document est à joindre, ou à changer."}</p>`}<label class="fichier" for="${id}"><input type="checkbox" id="${id}" name="fichier:${nom}" ${faux ? h`aria-invalid="true" aria-describedby="${id}-faux"` : ""} ${c ? "checked" : ""}><span>${libelle}<small>Fichier d'exemple : ${exemple}</small></span></label></div>`;
}
function formulaire(cle, op, bouton, ...contenu) {
  // Un refus qui ne vise aucun champ ne se lève pas ici : l'étape suivante est dans le refus, plus dans ce bouton.
  const refuse = refusDe(cle)?.corps, sansIssue = refuse && !refuse.champ;
  if (refuse && refusConnu(refusDe(cle)).sansIssue) return boiteRefus(cle);
  // Un avertissement remplace le bouton par les siens : corriger, ou continuer. La saisie reste.
  const averti = refuse?.code === AVERTIR;
  const envoi = etat.envoi === cle, lent = envoi && etat.scene.gestes?.[cle.split(":")[0]]?.lent;
  return h`<form class="saisie" data-cle="${cle}" data-op="${op}" novalidate>${boiteRefus(cle)}${contenu}
    ${lent && h`<div data-etat="envoi_en_cours" role="status"><p>Envoi du fichier. Gardez cette page ouverte.</p><div class="jauge"><i></i></div></div>`}
    ${!averti && h`<button type="submit" class="bouton ${sansIssue ? "" : "fort"}" ${envoi ? "disabled" : ""}>${envoi ? "Envoi en cours" : bouton}</button>`}</form>`;
}
/** Les gestes qu'on fait rarement, repliés ensemble. Le tout reste ouvert tant que l'un d'eux l'est. */
function gerer(cle, ...gestes) {
  const t = plat(gestes); if (!t) return null;
  return h`<details class="gerer" data-garde="gerer:${cle}" ${t.includes(" data-ouvert ") ? "open" : ""}><summary>Gérer</summary><div>${new Brut(t)}</div></details>`;
}
/** Un geste rangé derrière son nom. Il reste ouvert tant qu'il est refusé ou en cours. */
const ranger = (cle, nom, contenu) => h`<details class="ouvrir" data-garde="${cle}" ${refusDe(cle) || etat.envoi === cle || etat.saisie[cle] || (etat.scene.ouvre === cle.split(":")[0] && !Object.keys(etat.recu).length) ? "open data-ouvert " : ""}><summary>${nom}</summary>${contenu}</details>`;

// --- Les refus : le texte du serveur, puis de quoi continuer ---
// Le contrat nomme la cause d'un refus, « raison ». La clé la plus précise gagne : l'opération et la raison, puis la raison seule.
// « sansIssue » : le refus tient à la personne. Recommencer n'y change rien, le bouton s'en va.
const versLots = (texte) => () => h`<a class="bouton fort" href="${lienVers("lots")}">${texte}</a>`;
const RECTIFIER = { suite: () => peut("post_acps_acp_ventes") && versLots("Ouvrir un transfert rectificatif")() };
const CLOTURE = "post_acps_acp_exercices_exercice_cloture/", RETENUE = "cloture_retenue";
const SUITES = {
  decision_sans_titre: { sansIssue: true }, titre_prepare_par_la_meme_personne: { etat: "titre_prepare_par_soi", sansIssue: true }, acte_par_la_meme_personne: { etat: "acte_a_valider", sansIssue: true },
  constat_par_la_meme_personne: { sansIssue: true }, mandataire_pour_soi: { sansIssue: true }, lot_a_son_nom: { sansIssue: true },
  constat_remplace: { etat: "constat_change" },
  correction_exercice_clos: RECTIFIER, correction_transfert_confirme: RECTIFIER, correction_trop_tard: RECTIFIER,
  exercice_clos: { etat: "reprise_figee" }, vente_confirmee: { etat: "reprise_figee" },
  "post_moi_effacement/titre_en_cours": { etat: "effacement_refuse" }, "post_moi_effacement/mandataire_de_lot": { etat: "effacement_refuse" },
  "post_moi_effacement/dossier_a_remettre": { etat: "effacement_refuse dossier_retient_l_effacement" },
  "post_moi_effacement/derniere_administratrice": { etat: "effacement_refuse seule_administratrice", suite: () => h`<a class="bouton" href="${lienVers("a-propos")}">Voir la page « À propos »</a>` },
  // Une fiche effacée ne resservira pas : on inscrit la personne de nouveau (A5).
  // Voter et noter : un refus de plus ne se lève pas en renvoyant la même demande (G24).
  vote_pas_ouvert: { sansIssue: true }, pas_note_present: { sansIssue: true }, deja_vote: { dit: true }, vote_pour_un_autre: { dit: true },
  vote_encore_ouvert: { suite: () => { const p = lis("get_acps_acp_assemblees_assemblee").points.find((x) => x.vote_ouvert); return p && h`<a class="bouton fort" href="${lienVers("assemblee", "vote-" + p.rang)}">Clore le point ${p.rang}</a>`; } },
  fiche_effacee: { etat: "fiche_effacee_refusee", sansIssue: true, suite: () => h`<a class="bouton fort" href="${lienVers("administration", "nouvelle")}">Inscrire cette personne de nouveau</a>` },
  // Ici, c'est le constat qui cite l'ancienne fiche : le syndic le remplace (C8).
  "post_acps_acp_lots_lot_detentions/fiche_effacee": { etat: "fiche_effacee_refusee", sansIssue: true },
  // La réponse est incertaine : une page à elle, sans rien promettre.
  "post_moi_effacement/503": { page: ["connexion", "peut_etre"] },
  titre_pour_soi: { sansIssue: true }, mandat_echu: { sansIssue: true }, syndic_partie_adverse: { sansIssue: true }, "post_acps_acp_charges/syndic_partie_adverse": { suite: () => h`<p>Ou encodez la facture sans choisir le procès.</p>` },
  [CLOTURE + "cloture"]: { etat: RETENUE, suite: () => h`<div class="boutons"><a href="${lienVers("comptes", "factures")}">Voir les factures</a><a href="${lienVers("lots")}">Voir les lots</a></div>` },
  [CLOTURE + "dans_l_ordre"]: { etat: RETENUE },
  [CLOTURE + "reprise_absente"]: { etat: RETENUE, suite: () => h`<a class="bouton fort" href="${lienVers("comptes", "depart")}">Inscrire la situation de départ</a>` },
};
/** Les heures prévues que le serveur a trouvées. « aucune » n'est offert que pour un PV sans son jour. */
const quelleHeure = (aucune) => (r) => h`<fieldset class="champ" data-champ="${r.corps.champ}"><legend>${aucune ? "De quelle assemblée vient ce procès-verbal ?" : "Laquelle ?"}</legend>${r.corps.heures_prevues.map((x) => h`<label class="ligne-choix"><input type="radio" name="heure_prevue" value="${x}" ${valeur(r.cle, "heure_prevue") === x ? "checked" : ""}><span>${aucune ? "Oui, celle du" : "Celle du"} ${jourHeure(x)}</span></label>`)}${aucune && h`<label class="ligne-choix"><input type="radio" name="heure_prevue" value="aucune" ${valeur(r.cle, "heure_prevue") === "aucune" ? "checked" : ""}><span>Non, aucune de celles-là</span></label>`}</fieldset>`;
Object.assign(SUITES, {
  pv_de_quelle_assemblee: { etat: "pv_de_quelle_assemblee", dit: true, suite: quelleHeure(true) }, assemblee_a_preciser: { etat: "assemblee_a_preciser", dit: true, suite: quelleHeure(false) },
  renouvellement_trop_tot: { sansIssue: true }, choix_apres_un_vote: { sansIssue: true }, choix_par_qui_a_ouvert: { sansIssue: true }, note_de_credit: { sansIssue: true }, votes_effaces: { etat: "votes_effaces", sansIssue: true },
  confirmation_d_un_autre_administrateur: { sansIssue: true }, accord_d_un_autre_administrateur: { sansIssue: true }, pv_par_un_autre_administrateur: { sansIssue: true }, correction_a_refaire: { sansIssue: true },
  homonymes: { etat: "homonymes_a_voir", dit: true, suite: (r) => h`<ul class="liste">${r.corps.homonymes.map((p) => h`<li><div class="rang"><b>${p.nom}${p.commune && `, à ${p.commune}`}</b><a href="${lienVers("administration", "fiche")}">Prendre cette fiche</a></div><span class="petit">${etatDeFiche(p)}</span></li>`)}</ul><label class="ligne-choix"><input type="checkbox" name="autre_personne"><span>C'est une autre personne</span></label>` },
});
const refusConnu = (r) => SUITES[`${r.op}/${r.corps.raison ?? r.statut}`] ?? SUITES[r.corps.raison] ?? {};
const ETAT_DU_REFUS = { trop_d_essais: "attente_essais", trop_de_demandes: "trop_de_demandes", code_recent_requis: "code_ancien" };
function suiteDuRefus(c, op) {
  if (c.code === "code_recent_requis") return h`<button type="button" class="bouton fort" data-faire="redonner">Redonner mon code</button>`;
  if (c.code === "second_facteur_requis" && etat.page === "moi") return h`<button type="button" class="bouton fort" data-faire="redonner">Me reconnecter</button>`;
  if (c.code === "second_facteur_requis") return h`<button type="button" class="bouton fort" data-faire="redonner">Me reconnecter avec un code</button><a class="lien" href="${lienVers("moi")}">Je n'ai pas encore de second facteur</a>`;
  if (c.code === "etat_change") return h`<button type="button" class="bouton" data-faire="relire">Relire</button>`;
  return null;
}
function texteDuRefus(c) {
  return h`<p class="non">${c.message}</p><p class="faire">${c.action}</p>${c.article && h`<p class="article">Code civil, article ${c.article}</p>`}`;
}
function boiteRefus(cle) {
  const r = refusDe(cle); if (!r) return null;
  if (r.corps.code === AVERTIR) return boiteAvertir(r);
  const connu = [...document.querySelectorAll(`[data-cle="${cle}"] :is([name], [data-champ])`)].some((e) => (e.dataset.champ ?? e.name) === r.corps.champ || e.name === "fichier:" + r.corps.champ || (r.corps.champ === "fichier" && e.name === "fichier:piece"));
  return h`<div class="refus" role="alert" data-refus="${r.op}" data-etat="${ETAT_DU_REFUS[r.corps.code] ?? ""} ${refusConnu(r).etat ?? ""}">${texteDuRefus(r.corps)}
    ${r.corps.champ && !connu && !refusConnu(r).sansIssue && !refusConnu(r).dit && h`<p>Champ indiqué : ${MOTS.champ[r.corps.champ] ?? r.corps.champ}.</p>`}${refusConnu(r).suite?.(r)}${suiteDuRefus(r.corps, r.op)}</div>`;
}
// --- Avertir une fois, garder la trace, exécuter ---
const AVERTIR = "avertissement_a_lire";
/** Agir seule, ou refaire un virement : il n'y a pas de saisie à corriger, seulement un choix. */
const rienACorriger = (r) => r.corps.avertissement.situations.every((s) => ["seul_accord", "virement_deja_prepare", "nomme_a_la_place"].includes(s.situation));
/** Une ligne par situation, avec son article à elle. Un fait n'en a pas : rien ne s'affiche dessous. */
const phraseEtArticle = (s) => h`<li>${s.phrase}${s.article && h`<span class="article" data-etat="article_de_la_phrase">Code civil, article ${s.article}</span>`}</li>`;
/** Les faits viennent du serveur, du plus grave au moins grave. Deux boutons de même poids. « avertissement_lu » renvoie ce qui vient d'être lu. */
const boiteAvertir = (r) => h`<div class="note avertir" role="alert" data-refus="${r.op}" data-etat="avertissement ${refusConnu(r).etat ?? ""}"><b>${r.corps.message}</b>
    <ul class="ordre">${r.corps.avertissement.situations.map(phraseEtArticle)}</ul><p>${r.corps.action}</p><p>Un doute ? Demandez l'avis d'un professionnel avant de continuer.</p>${refusConnu(r).suite?.(r)}
    <input type="hidden" name="avertissement_lu" value="${r.corps.avertissement.empreinte}"><div class="boutons deux-egaux"><button type="button" class="bouton" data-faire="corriger" data-form="${r.cle}">${rienACorriger(r) ? "Ne pas continuer" : "Corriger"}</button><button type="submit" class="bouton">Continuer ainsi</button></div></div>`;
/** Ce qui manque à un acte inscrit quand même, avec les mots du contrat. */
const mentions = (x) => x?.mentions?.map((m) => marque(MOTS.mention[m][0].toUpperCase() + MOTS.mention[m].slice(1), "attente"));
/** La trace d'un avertissement se lit avec l'acte, par qui lit l'acte. Qui l'a lu n'est dit à personne. */
const laTrace = (x) => x?.avertissements?.length > 0 && h`<details class="ligne" data-etat="trace_lue"><summary><span>Averti avant d'inscrire</span><span class="ouvre"><span class="o">Voir</span><span class="f">Fermer</span></span></summary><div class="dedans">${x.avertissements.map((a) => h`<p class="petit">Montré le ${jourHeure(a.lu_le)} :</p><ul class="ordre">${a.situations.map(phraseEtArticle)}</ul>`)}</div></details>`;
/** Plusieurs choix à cocher. Le refus peut désigner le groupe entier. */
function cases(cle, nom, legende, choix, aide) {
  const l = Object.entries(choix), faux = refusDe(cle)?.corps.champ === nom; if (!l.length) return null;
  return h`<fieldset class="champ" data-champ="${nom}" ${faux ? h`data-etat="champ_designe"` : ""}><legend>${legende}</legend>${faux && h`<p class="faux">À corriger.</p>`}${l.map(([k, t]) => h`<label class="ligne-choix"><input type="checkbox" name="${nom}:${k}" ${valeur(cle, `${nom}:${k}`, false) ? "checked" : ""}><span>${t}</span></label>`)}${aide && h`<p class="petit">${aide}</p>`}</fieldset>`;
}
/** Ce qui attend une seconde personne : depuis quand, et si on l'a remplacé. Un remplacement ne remet pas l'attente à zéro. */
const lAttente = (x) => h`${x.attend_depuis && fait("En attente depuis le", jourHeure(x.attend_depuis))}${x.remplacements > 0 && fait("Remplacé pendant l'attente", unOuDes(x.remplacements, "fois", "fois"))}`;
const SEUL_ACCORD = "Une autre administratrice doit le faire. S'il n'y en a pas d'autre, KoproGo vous avertit, puis vous pouvez confirmer.";
/** Un oubli sans risque ne bloque pas et n'avertit pas : une ligne, sous le champ, dit ce qu'on lira. */
const OUBLI = "Vide, on lira « motif non donné ».";
/** Une lecture refusée prend toute la page. */
function pageRefusee(e) {
  const c = e.reponse.corps;
  if (c.code === "non_connecte") {
    delete etat.force[e.op]; if (etat.lectures[e.op]?.startsWith("401")) delete etat.lectures[e.op];
    etat.retour = { page: etat.page, vue: etat.vue }; va("connexion"); etat.avis = { op: e.op, ...e.reponse, etat: "session_finie" };
    return PAGES.connexion();
  }
  if (c.code === "service_indisponible") return pagePanne(e.op, c);
  if (e.op === "get_liens_jeton") return lienFini(c);
  if (c.code === "introuvable") return pageInconnue(e.op, c);
  const finie = e.op === "get_acps_acp" && c.code === "titre_insuffisant";
  return h`<h1>${finie || e.op === "get_acps" ? "Votre accès est terminé" : "Cette page ne s'ouvre pas"}</h1><div class="refus" role="alert" data-refus="${e.op}" data-etat="${finie ? "titre_fini_en_session" : ETAT_DU_REFUS[c.code] ?? ""}">${texteDuRefus(c)}</div>
    <div class="boutons">${c.code.startsWith("trop") && h`<button type="button" class="bouton" data-faire="relire">Recommencer</button>`}<a class="bouton" href="${lienVers("moi")}">Mon compte</a></div>`;
}
/** Une seule page pour ce qui n'existe pas et pour ce qui ne vous est pas ouvert. */
function pageInconnue(op, c = Object.values(DONNEES.contrat.get_acps_acp.reponses["404"])[0].corps) {
  return h`<h1>Page introuvable</h1><div class="refus" role="alert" data-etat="page_inconnue" ${op ? h`data-refus="${op}"` : ""}>${texteDuRefus(c)}</div><div class="boutons"><a class="bouton fort" href="${lienVers("moi")}">Mes ACP</a></div>`;
}
/** Le même texte partout : celui du contrat. */
const pagePanne = (op = "get_acps_acp", c = Object.values(DONNEES.contrat[op].reponses["503"])[0].corps) => h`<p class="enseigne">KoproGo</p><h1>Service indisponible</h1><div class="refus" role="alert" data-refus="${op}" data-etat="service_indisponible">${texteDuRefus(c)}<p>Rien de ce que vous aviez déjà envoyé n'est perdu.</p></div><div class="boutons"><button type="button" class="bouton fort" data-faire="reessayer">Réessayer</button></div>`;
const enAttente = () => h`<div class="bande"><span>Maquette, données fictives</span></div><main class="nue"><h1 class="lu">Chargement</h1><div class="attend" data-etat="chargement" role="status"><span class="lu">La page se charge.</span><i></i><i></i><i></i><i></i></div></main>`;
const boiteFaite = () => etat.fait && h`<div class="fait ${etat.fait.mauvais ? "manque" : ""}" role="status" tabindex="-1" data-rendu="${etat.fait.op}">${etat.fait.texte}${etat.fait.depose && h`<span class="depose" data-rendu="${DEPOSER}">La pièce jointe est au dossier.</span>`}</div>`;

// --- Le cadre ---
// Un dessin par page, pour s'y retrouver sans lire. Décoratif : le nom de la page est toujours écrit dessous.
const ICONES = {
  accueil: "M3 11 12 4l9 7M6 9.5V20h12V9.5M10 20v-5h4v5", titres: "M4 5h16v14H4zM9 13a2 2 0 1 0 0-4 2 2 0 0 0 0 4M6.5 16.5c.5-1.8 4.500-1.8 5 0M14.500 10H17M14.500 14H17",
  assemblee: "M4 5h16v11h-9l-4 4v-4H4zM8 9h8M8 12h5", "ma-part": "M12 3a9 9 0 1 0 9 9h-9zM15 3.500A9 9 0 0 1 20.500 9H15z", comptes: "M17.500 6.500a7 7 0 1 0 0 11M4 10.500h9M4 13.500h9",
  registre: "M6 3h12v18H6zM9 8l1.500 1.500L13 7M9 14l1.500 1.500L13 13M15 8.500h1M15 14.500h1", lots: "M4 4h16v16H4zM12 4v16M4 12h16", dossier: "M3 6h7l2 2.500h9V19H3z",
  administration: "M8 15.500a4 4 0 1 1 3.500-6H21v3h-2v2.500h-3V12.500h-4.500A4 4 0 0 1 8 15.500", moi: "M12 11.500a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7M5 20c.500-7 13.500-7 14 0", plus: "M5 12h.01M12 12h.01M19 12h.01",
};
const icone = (p) => h`<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="${ICONES[p]}"/></svg>`;
function role() {
  if (etat.scene.depannage) return "depannage";
  const m = lis("get_moi");
  if (m.administrateur) return "admin";
  const t = m.titres.find((x) => x.identifiant === etat.titre && (["en_cours", "echu"].includes(x.etat) || x.passation)) ?? m.titres.find((x) => x.etat === "en_cours");
  return { coproprietaire: "copro", membre_conseil: "conseil", commissaire_aux_comptes: "commissaire", syndic: "syndic", comptable_externe: "comptable", delegue: "delegue" }[t?.nature] ?? "copro";
}
const NOM_DU_ROLE = { copro: "coproprietaire", conseil: "membre_conseil", commissaire: "commissaire_aux_comptes", syndic: "syndic", comptable: "comptable_externe", delegue: "delegue", admin: "admin", depannage: "depannage" };
/** Le titre employé est clos, et il lui reste un dossier à remettre. */
const sortant = () => { const t = lis("get_moi").titres.find((x) => x.identifiant === etat.titre); return t?.etat === "clos" && (t.passation || etat.recu[REMETTRE]); };
function tete() {
  const a = surACP(etat.page) ? lis("get_acps_acp") : null, m = lis("get_moi");
  if (!a) return h`<header class="tete"><span class="acp">KoproGo</span><span class="titre">${m.nom}</span></header>`;
  return h`<header class="tete"><span class="acp">${a.nom_usuel}</span><span class="mandat ${a.etat_mandat}">${MOTS.mandat[a.etat_mandat]}</span><a class="titre" style="color:#fff" href="${lienVers("moi")}">${m.nom}, ${sortant() ? "Syndic sortant" : MOTS.titre[NOM_DU_ROLE[role()]]}</a></header>`;
}
function navigation() {
  const ici = (p) => p === etat.page ? h`aria-current="page"` : "", admin = lis("get_moi").administrateur;
  // En bas du téléphone, un nom long se dit en deux mots. La colonne de l'ordinateur a la place du nom entier.
  const nom = (p) => MOTS.menu[p] ? h`<span class="court">${MOTS.menu[p]}</span><span class="entier">${MOTS.page[p]}</span>` : MOTS.page[p] ?? "Plus";
  const lien = (p, cl) => h`<a class="${cl}" href="${lienVers(p)}" ${ici(p)}>${icone(p)}${nom(p)}</a>`;
  if (!surACP(etat.page) && etat.page !== "plus") return admin ? h`<nav class="menu-bas" aria-label="Menu">${lien("administration")}${lien("moi")}</nav>` : null;
  const pages = pagesOuvertes(), direct = pages.slice(0, 4);
  return h`<nav class="menu-bas" aria-label="Menu">${pages.map((p) => lien(p, direct.includes(p) ? "" : "large"))}${admin && lien("administration", "large")}${lien("moi", "large")}${lien("plus", "plus")}</nav>`;
}
const pagesOuvertes = () => { const d = lis("get_acps_acp").droits; return Object.keys(PAGES_ACP).filter((p) => ouvreLaPage(p, d)); };
const SANS_CADRE = ["connexion", "entree", "lien", "a-propos", "vos-donnees"];

function cadre(corps) {
  let page, entete = null, menuBas = null;
  const nue = () => SANS_CADRE.includes(etat.page) || etat.panne;
  try { page = plat(corps()); if (!nue()) { entete = tete(); menuBas = navigation(); } }
  catch (e) {
    if (!(e instanceof Refuse)) throw e;
    page = plat(pageRefusee(e)); menuBas = null; entete = nue() ? null : h`<header class="tete"><span class="acp">KoproGo</span></header>`;
  }
  const nu = nue();
  const fait = plat(boiteFaite());
  return h`<div class="bande"><span>Maquette, données fictives</span><a href="#/">Menu</a></div>
    <div class="cadre ${menuBas ? "" : "nu"}">${entete}<main class="${nu ? "nue" : ""}">${new Brut(fait)}${new Brut(page)}<p class="pied">${etat.page !== "a-propos" && h`<a href="${lienVers("a-propos")}">À propos de KoproGo</a>`}${etat.page !== "vos-donnees" && h`<a href="${lienVers("vos-donnees")}">Vos données dans KoproGo</a>`}</p></main>${menuBas}${guide(page)}</div>`;
}

// --- La consigne, étrangère au produit ---
function suivante() {
  const s = duFil(etat.fil);
  return s[s.indexOf(etat.scene) + 1];
}
/** Les scènes d'un fil. Un parcours se suit dans son ordre à lui. */
// Un parcours encore sans écran n'ouvre rien : le menu le dit vide, et couverture.py le compte.
const duFil = (fil) => fil[0] === "p" ? (ORDRE[fil.slice(1)] ?? []).map((id) => SCENES.find((s) => s.id === id)) : SCENES.filter((s) => dansLeFil(s, fil));
const dansLeFil = (s, fil) => fil === "t" || (fil === "r" ? !!s.accueilDe : fil[0] === "s" ? s.stories.includes(fil.slice(1)) : false);
function guide(page) {
  const ops = [...new Set([...LUS, ...[...page.matchAll(/data-op="(\w+)"/g)].map((m) => m[1]), ...(/data-faire="piece"(?![^>]*data-par)/.test(page) ? [LIRE_PIECE] : []), ...[...page.matchAll(/data-lirait="(\w+)"/g)].map((m) => m[1])])], n = suivante();
  return h`<aside class="guide" aria-label="Consigne de la maquette"><p class="pas">${etat.scene.titre}</p><p>${etat.scene.dit}</p>
    ${n && h`<a class="avance" href="#/${etat.fil}/${n.id}">Suite : ${n.titre}</a>`}
    <details><summary>Et si le serveur refusait ?</summary><div style="display:grid;gap:12px;padding-top:8px"><p class="petit">Choisissez une réponse, puis refaites le geste. Ce sont les refus du contrat, mot pour mot.</p>
    ${ops.map((op) => { const c = DONNEES.contrat[op]; return h`<label>${c.resume || route(op)}<select id="force-${op}" data-force="${op}"><option value="">Ce que prévoit cet écran</option>${Object.entries(c.reponses).filter(([s]) => s >= "400").flatMap(([s, l]) => Object.entries(l).map(([nom, e]) => h`<option value="${s}/${nom}" ${etat.force[op] === s + "/" + nom ? "selected" : ""}>${e.corps.message}</option>`))}</select></label>`; })}</div></details>
    <div class="outils"><button type="button" data-faire="recommencer">Recommencer cet écran</button><a href="#/">Tous les écrans</a></div>
    <p class="petit doux">Simulation sur les exemples du contrat, sans serveur.</p></aside>`;
}
function menu() {
  const lien = (fil) => (s) => h`<a href="#/${fil}/${s.id}"><b>${s.titre}</b><small>${s.dit}</small></a>`;
  const bloc = (nom, fil) => { const l = duFil(fil); return l.length ? h`<details><summary>${nom} (${l.length} écrans)</summary><div class="scenes">${l.map(lien(fil))}</div></details>` : null; };
  const stories = [...new Set(SCENES.flatMap((s) => s.stories))].sort((a, b) => a.localeCompare(b, "fr", { numeric: true }));
  return h`<div class="bande"><span>Maquette, données fictives</span></div><div class="menu"><header><h1>KoproGo, maquette 2</h1><p>Tous les écrans : se connecter, savoir qui peut agir, tenir le registre, l'acte de base, les lots, les ventes, l'assemblée, les comptes, le dossier et ses propres données. Tout se touche, rien n'est enregistré.</p><p>Simulation sur les exemples du contrat, sans serveur.</p>${new Brut(DONNEES.facade)}</header>
    <h2>Accueil de chaque rôle</h2><div class="scenes">${SCENES.filter((s) => s.accueilDe).map(lien("r"))}</div>
    <h2>Les parcours</h2><p class="doux">Les treize parcours, du début à la fin.</p>${Object.entries(PARCOURS).map(([n, nom]) => bloc(`${n}. ${nom}`, "p" + n))}
    <h2>Toutes les situations, par story</h2>${stories.map((n) => bloc(`Story ${n}${STORIES[n] ? " : " + STORIES[n] : ""}`, "s" + n))}</div>`;
}

const FAIRE = {
  recommencer() { entre(etat.scene); LUS = new Set(); history.replaceState(null, "", `#/${etat.fil}/${etat.scene.id}`); charge(60); },
  relire() { Object.assign(etat.lectures, etat.scene.relu); etat.force = {}; etat.refus = null; LUS = new Set(); charge(60); },
  corriger(b) { const c = b.dataset.form; etat.refus = null; dessine(false, `form[data-cle="${c}"]`); document.querySelector(`form[data-cle="${c}"] :is(input:not([type=hidden]), select, textarea, button)`)?.focus(); },
  reessayer() { etat.panne = false; etat.force = {}; charge(400); },
  redonner() { etat.avis = { ...etat.refus, etat: "code_ancien" }; etat.retour = { page: etat.page, vue: etat.vue }; etat.refus = null; va("connexion"); dessine(true); },
  piece(b) {
    const op = b.dataset.par ?? LIRE_PIECE, r = reponseDe(op, op === LIRE_PIECE ? etat.force[op] ?? etat.lectures[op] : undefined), d = document.getElementById("boite"), nom = b.dataset.nom;
    note(op, r);
    if (r.corps?.code === "non_connecte") { delete etat.force[op]; etat.retour = { page: etat.page, vue: etat.vue }; va("connexion"); etat.avis = { op, ...r, etat: "session_finie" }; return dessine(true); }
    d.innerHTML = typographie(plat(h`<div>${r.statut >= "400" ? h`<h2 id="boite-titre">Cette pièce ne s'ouvre pas</h2><div class="refus" role="alert" data-refus="${op}">${texteDuRefus(r.corps)}</div>`
      : h`<h2 id="boite-titre">${nom[0].toUpperCase() + nom.slice(1)}</h2><div class="feuille" role="img" aria-label="Aperçu d'un document d'exemple" ${op === LIRE_PIECE ? h`data-lit="${op}"` : ""}><b>${nom}</b><i></i><i></i><i></i><i></i><i></i><i></i></div>`}<button type="button" class="bouton" data-faire="fermer">Fermer</button></div>`));
    d.showModal();
  },
  fermer() { document.getElementById("boite").close(); },
};
