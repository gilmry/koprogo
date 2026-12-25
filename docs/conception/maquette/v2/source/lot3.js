// Lot 3 : l'assemblée, de la proposition au PV transmis, les décisions, les jugements et les litiges. Ce qui reste sans syndic, ou après son mandat.
const AS = "get_acps_acp_assemblees", UNE = "get_acps_acp_assemblees_assemblee", SEANCE = "post_acps_acp_assemblees_assemblee_";
const PREPARER = "post_acps_acp_assemblees", POINT = SEANCE + "points", CONVOQUER = SEANCE + "convocation", OUVRIR = SEANCE + "ouverture", NOTER = SEANCE + "presences", VOTER = SEANCE + "points_point_vote", REDIGER = SEANCE + "proces_verbal", SIGNER = SEANCE + "proces_verbal_signature";
const PROPOSER = "post_acps_acp_propositions", EXIGER = "post_acps_acp_requetes", JUGER = "post_acps_acp_jugements", LITIGES = "get_acps_acp_litiges", CHARGES = "get_acps_acp_charges", LISTE = "post_acps_acp_participants_demandes";
const VUES = { "": lesAssemblees, une: uneAssemblee, preparer, proposer, requete, convoquer, ouvrir };
function assemblee() {
  if (etat.vue.startsWith("vote-")) return voter(Number(etat.vue.slice(5)));
  if (etat.vue.startsWith("lue-")) return uneAssemblee(lis(AS).elements.find((x) => x.identifiant.endsWith(etat.vue.slice(4))), AS);
  return (VUES[etat.vue] ?? lesAssemblees)();
}
/** Ce que le serveur rendrait, sans le compter comme une lecture de cet écran. */
const dessous = (op) => reponseDe(op, etat.force[op] ?? etat.lectures[op] ?? PERSONNES[etat.scene.qui][op]).corps;
const laSienne = () => dessous(UNE).identifiant;
const versLa = (x) => lienVers("assemblee", x.identifiant === laSienne() ? "une" : "lue-" + x.identifiant.slice(-12));
const heureDe = (x) => `Le ${jourHeure(x.le)}, ${x.lieu}`;
const pastille = (x) => marque(MOTS.etatAssemblee[x.etat], { en_preparation: "attente", convoquee: "attente", ouverte: "bon", quorum_manque: "non" }[x.etat] ?? "");
const enFil = (l) => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " et " + l.at(-1);
const unOuDes = (n, un, des) => `${nb(n)} ${n > 1 ? des : un}`;

// --- Les assemblées de l'ACP ---
function lesAssemblees() {
  const r = lis(AS), l = r.elements, devant = l.filter((x) => x.etat !== "close"), passees = l.filter((x) => x.etat === "close"), sans = lis("get_acps_acp").etat_mandat === "absent";
  return h`<div class="montre" data-lit="${AS}" style="display:grid;gap:24px"><h1>Les assemblées</h1>
    ${sans && sansSyndic()}
    ${!l.length ? vide("Aucune assemblée.", peut(PREPARER) ? "Préparez la première. Ses points d'office s'inscriront seuls." : "La prochaine s'affichera ici dès que le syndic la prépare.", "aucune_assemblee") : devant.length > 0 && h`<section><h2>À venir</h2>${devant.map(carteAssemblee)}</section>`}
    <div class="boutons">${peut(PREPARER) && h`<a class="bouton fort" href="${lienVers("assemblee", "preparer")}">Préparer une assemblée</a>`}${peut(PROPOSER) && h`<a class="bouton" href="${lienVers("assemblee", "proposer")}">Proposer un point</a>`}${peut(EXIGER) && h`<a class="bouton" href="${lienVers("assemblee", "requete")}">Exiger une assemblée</a>`}</div>
    ${r.requetes.length > 0 && h`<section><h2>Demandées par des copropriétaires</h2>${r.requetes.map(carteRequete)}</section>`}
    ${r.propositions.length > 0 && h`<section><h2>Points proposés</h2><ul class="liste">${r.propositions.map(ligneProposition)}</ul></section>`}
    ${passees.length > 0 && h`<section><h2>Déjà tenues</h2>${passees.map(carteAssemblee)}</section>`}</div>`;
}
const carteAssemblee = (x) => h`<article class="carte ${x.etat === "close" ? "close" : "travail"}"><div class="rang"><h3>${jour(x.le)}</h3>${pastille(x)}</div><p>Assemblée ${MOTS.assemblee[x.nature]}, à ${aHeure(x.le)}, ${x.lieu}. ${unOuDes(x.points.length, "point", "points")}.</p><a href="${versLa(x)}">Ouvrir l'assemblée</a></article>`;
function ligneProposition(p) {
  const tard = p.inscrite_a === "assemblee_suivante" && !p.point;
  return h`<li data-etat="${tard ? "proposition_reportee" : ""}"><div class="rang"><b>${p.intitule}</b>${p.point ? marque("Inscrit", "bon") : marque(tard ? "Assemblée suivante" : "Prochaine assemblée", "attente")}</div><span>${p.motif}</span><span class="petit doux">Reçu le ${jour(p.recue_le)}${p.au_nom_du_conseil ? ", au nom du conseil" : ""}.</span>
    ${tard && h`<div class="note"><b>Ce point passe à l'assemblée suivante.</b><p>Il est arrivé moins de trois semaines avant la période de l'assemblée ordinaire.</p></div>`}</li>`;
}
function carteRequete(q) {
  const a = lis("get_acps_acp"), attend = q.etat === "en_attente", passe = attend && a.lu_au > q.convoquer_avant_le;
  return h`<article class="carte ${attend ? "travail" : ""}" data-etat="${attend ? "requete_trente_jours" : ""}"><div class="rang"><h3>${enFil(q.points.map((p) => p.intitule))}</h3>${marque(attend ? passe ? "Délai passé" : "En attente" : "Convoquée", attend ? passe ? "non" : "attente" : "bon")}</div>
    <p>${unOuDes(q.cosignataires.length, "signataire", "signataires")}, ${nb(q.quotites)} quotités. Il en fallait ${nb(q.seuil)}.</p>${q.recommande_recu_le && h`<p>Recommandé reçu le ${jour(q.recommande_recu_le)}.</p>`}
    ${attend && h`<p>${passe ? h`<b>Le syndic n'a pas convoqué avant le ${jour(q.convoquer_avant_le)}.</b> Une personne qui a signé peut convoquer elle-même, sur ces points seulement.` : h`Le syndic convoque <b>avant le ${jour(q.convoquer_avant_le)}</b>. Sinon, une personne qui a signé pourra convoquer.`}</p>`}</article>`;
}
function sansSyndic() {
  return h`<div class="note grave" data-etat="convoquer_sans_syndic"><b>Cette ACP n'a pas de syndic. L'assemblée doit en nommer un.</b><p>Peuvent convoquer, dans cet ordre :</p><ol class="ordre"><li>le conseil de copropriété ;</li><li>à défaut, la personne qui a présidé la dernière assemblée ;</li><li>à défaut, des copropriétaires ayant un cinquième des quotités, avec une requête signée.</li></ol>
    <p>Un seul point est permis : nommer un syndic. D'ici là, aucun paiement ne part.</p>${etat.page !== "assemblee" && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee")}">Ouvrir les assemblées</a></div>`}</div>`;
}
const mandatEchu = () => h`<div class="note grave" data-etat="mandat_echu_urgence"><b>Le mandat du syndic est terminé.</b><p>Il peut encore, et seulement :</p><ul class="ordre"><li>convoquer et tenir l'assemblée ;</li><li>payer les contrats en cours et les réparations urgentes, avec un motif que tous lisent ;</li><li>finir la reprise et transmettre le dossier.</li></ul></div>`;
/** L'assemblée, vue de l'accueil : la prochaine, et ce qui attend. */
function assembleeEnBref(a) {
  if (!peut(AS)) return null;
  const r = lis(AS), l = r.elements.filter((x) => x.etat !== "close"), libres = r.propositions.filter((p) => !p.point);
  return h`<section data-lit="${AS}"><h2>Assemblée</h2>${a.etat_mandat === "absent" && sansSyndic()}${l.length ? l.map(carteAssemblee) : !r.elements.length ? vide("Aucune assemblée.", "La première s'affichera ici.", "aucune_assemblee") : h`<p>Aucune assemblée n'est prévue.</p>`}
    ${r.requetes.filter((q) => q.etat === "en_attente").map(carteRequete)}${libres.length > 0 && h`<ul class="liste">${libres.map(ligneProposition)}</ul>`}${a.etat_mandat !== "absent" && h`<a href="${lienVers("assemblee")}">Toutes les assemblées</a>`}</section>`;
}

// --- Préparer, proposer, exiger ---
const NATURES = {
  "Ne se vote pas": { information: "Point d'information" },
  "Plus de la moitié des voix": { comptes: "Approuver les comptes", budget_ordinaire: "Budget ordinaire", budget_extraordinaire: "Budget extraordinaire", nomination_syndic: "Nommer un syndic", revocation_syndic: "Révoquer le syndic", nomination_conseil: "Nommer le conseil", nomination_commissaire: "Nommer le commissaire aux comptes", mandat_comptable: "Mandat du comptable externe", travaux_imposes_ou_conservatoires: "Travaux imposés ou conservatoires", contrat_lie_au_syndic: "Contrat lié au syndic", delegation_du_syndic: "Délégation du syndic", engagement_au_dela_du_mandat: "Engagement au-delà du mandat", autre: "Autre décision" },
  "Deux tiers des voix": { travaux_parties_communes: "Travaux dans les parties communes", statuts_jouissance: "Statuts : usage des parties communes", seuil_concurrence: "Seuil de mise en concurrence", travaux_parties_privatives: "Travaux dans les parties privatives", mission_conseil: "Mission du conseil" },
  "Quatre cinquièmes des voix": { statuts_autres: "Autre changement des statuts", repartition_charges: "Répartition des charges", destination: "Destination de l'immeuble", reconstruction_partielle: "Reconstruction partielle", acquisition_immeuble_commun: "Acheter un bien commun", disposition_immeuble_commun: "Vendre un bien commun", division_ou_reunion_lots: "Diviser ou réunir des lots", demolition_motivee: "Démolition motivée", renonciation_reserve: "Se passer de réserve" },
  "Accord de tous les copropriétaires": { quotites: "Changer les quotités", demolition_sans_motif_legal: "Démolition sans motif légal", dissolution: "Dissoudre l'ACP" },
};
function choixNature(cle, nom = "nature", defaut = "autre", seulement) {
  const v = valeur(cle, nom, defaut), id = `${cle}-${nom}`.replace(/[^\w-]/g, "_");
  return h`<div class="champ"><label for="${id}">Sur quoi l'assemblée décide</label><p class="aide" id="${id}-aide">Le choix fixe la majorité. Elle ne se change pas.</p><select id="${id}" name="${nom}" aria-describedby="${id}-aide">${Object.entries(NATURES).map(([g, l]) => { const o = Object.entries(l).filter(([k]) => !seulement || k === seulement); return o.length ? h`<optgroup label="${g}">${o.map(([k, t]) => h`<option value="${k}" ${k === v ? "selected" : ""}>${t}</option>`)}</optgroup>` : null; })}</select></div>`;
}
function preparer() {
  const a = lis("get_acps_acp"), r = lis(AS), c = "preparer_ag", syndic = role() === "syndic", q = r.requetes.find((x) => x.etat === "en_attente"), manquees = r.elements.filter((x) => x.etat === "quorum_manque" || x.points.some((p) => p.resultat === "seconde_seance"));
  const parRequete = !syndic && a.etat_mandat !== "absent" && q;
  return h`<h1>${parRequete ? "Convoquer à la place du syndic" : "Préparer une assemblée"}</h1><div data-lit="${AS}">${parRequete ? h`<p>L'ordre du jour est celui de la requête : ${enFil(q.points.map((p) => p.intitule))}. Aucun autre point ne s'ajoute.</p>` : a.etat_mandat === "absent" ? h`<p>Un seul point est permis : nommer un syndic.</p>` : manquees.length ? null : h`<p>Les points d'office, comme les comptes et les budgets, s'inscrivent seuls.</p>`}</div>
    ${manquees.map((x) => secondeSeance(x))}
    ${formulaire(c, PREPARER, "Préparer cette assemblée", a.etat_mandat === "absent" && champ(c, "demandeur", "Vous convoquez", { choix: MOTS.demandeurSeance, defaut: "conseil" }),
      !parRequete && a.etat_mandat !== "absent" && champ(c, "nature", "Sorte d'assemblée", { choix: { ordinaire: "Ordinaire", extraordinaire: "Extraordinaire", ...(manquees.length ? { seconde_seance: "Seconde séance" } : {}) }, defaut: manquees.length ? "seconde_seance" : "ordinaire" }),
      champ(c, "le", "Jour et heure", { type: "datetime-local", defaut: (premiereDate(manquees[0]) ?? "2027-03-12") + "T19:00", aide: "La convocation part quinze jours avant, au moins." }), champ(c, "lieu", "Lieu", { defaut: "Salle communale" }), champ(c, "lieu_distant", "Lien pour participer à distance", { type: "url", aide: "Laissez vide si on vient sur place." }),
      h`<div class="champ"><label class="ligne-choix"><input type="checkbox" name="urgence" ${valeur(c, "urgence", false) ? "checked" : ""}><span>C'est urgent<small>Le délai de quinze jours peut alors être plus court, avec un motif écrit.</small></span></label></div>`)}`;
}
/** La date avant laquelle une seconde séance est refusée : elle vient du serveur, l'écran la répète. */
const premiereDate = (x) => x && (x.quorum?.atteint === false ? x.quorum.seconde_seance_apres : x.points.find((y) => y.resultat === "seconde_seance")?.vote?.seconde_seance_apres);
function secondeSeance(x) {
  const p = x.points.find((y) => y.resultat === "seconde_seance"), des = premiereDate(x);
  return h`<div class="note" data-etat="seconde_seance"><b>Seconde séance de l'assemblée du ${jour(x.le)}.</b><p>${p ? `Pour le point « ${p.intitule} » seul. Il faudra l'accord de tous les présents et représentés.` : "Elle décide sans condition de présence, sur le même ordre du jour."}</p>${des && h`<p>Première date possible : <b>${jour(des)}</b>.</p>`}</div>`;
}
function proposer() {
  const c = "proposer", conseil = role() === "conseil";
  return h`<h1>Proposer un point</h1><p>Le syndic l'inscrit à la prochaine assemblée, s'il arrive trois semaines avant la période de l'assemblée ordinaire. Sinon, à la suivante.</p>${conseil && h`<div class="note"><b>Vous proposez au nom du conseil.</b><p>Pour proposer en votre nom, entrez sous votre titre de copropriétaire.</p></div>`}
    ${formulaire(c, PROPOSER, "Envoyer cette proposition", champ(c, "intitule", "Ce que vous proposez", { defaut: "Installer un local à vélos" }), champ(c, "motif", "Pourquoi", { long: true, defaut: "Le hall est encombré." }), choixNature(c, "nature", "travaux_parties_communes"), fichier(c, "Joindre un devis ou un plan", "devis-velos.pdf"))}`;
}
function requete() {
  const c = "requete", l = etat.recu.post_acps_acp_participants_demandes?.elements ?? [], moi = lis("get_moi").personne;
  return h`<h1>Exiger une assemblée</h1><p>Il faut un cinquième des quotités, soit ${nb(Math.ceil(lis("get_acps_acp").total_quotites / 5))}. La requête part au syndic par recommandé. Il a trente jours pour convoquer.</p>
    ${!l.length && participants(false)}
    ${formulaire(c, EXIGER, "Déposer la requête", h`<fieldset class="champ"><legend><b>Qui a signé</b></legend>${l.length ? [{ personne: moi, nom: "Vous" }, ...l.filter((p) => p.personne && p.personne !== moi)].map((p) => h`<label class="ligne-choix"><input type="checkbox" name="signe:${p.personne}" ${valeur(c, "signe:" + p.personne, p.personne === moi) ? "checked" : ""}><span>${p.nom}${p.quotites && h`<small>${nb(p.quotites)} quotités</small>`}</span></label>`) : h`<p>Vous. Pour nommer les autres, demandez d'abord la liste des participants, plus haut.</p>`}</fieldset>`,
      champ(c, "intitule", "Le point demandé", { defaut: "Révoquer le syndic" }), choixNature(c, "nature", "revocation_syndic"), fichier(c, "Joindre la requête signée", "requete-signee.pdf"), champ(c, "recommande_recu_le", "Recommandé reçu par le syndic le", { type: "date", defaut: "2027-01-15", aide: "Les trente jours partent de ce jour." }))}`;
}

// --- Une assemblée, à chaque étape ---
/** Les noms que cette assemblée donne. Le reste du contrat cite des identifiants. */
function nomsDe(a) {
  const n = {}; for (const p of [...(a.convocation?.destinataires ?? []), ...(a.presences ?? []), a.president, a.secretaire]) if (p?.personne) n[p.personne] = p.nom;
  return (id) => n[id] ?? "Une personne sans nom ici";
}
/** Qui est là maintenant : on rejoue les mouvements dans l'ordre. Une correction renverse l'état d'avant. */
function feuille(a) {
  const m = new Map();
  for (const p of a.presences ?? []) m.set(p.personne, { ...m.get(p.personne), ...p, la: p.mouvement === "depart" ? false : p.mouvement === "correction_ouverture" ? !m.get(p.personne)?.la : true });
  return [...m.values()];
}
const tientSeance = () => peut(VOTER);
function uneAssemblee(a = lis(UNE), op = UNE) {
  const tient = tientSeance() && op === UNE;
  return h`<div class="montre" data-lit="${op}" style="display:grid;gap:24px"><header style="display:grid;gap:6px"><p><a href="${lienVers("assemblee")}">Toutes les assemblées</a></p><h1>Assemblée du ${jour(a.le)}</h1><div class="rang"><p>À ${aHeure(a.le)}, ${a.lieu}.</p>${pastille(a)}</div>${a.lieu_distant && a.etat !== "close" && h`<p class="petit">À distance : ${a.lieu_distant}</p>`}</header>
    ${ETAPES[a.etat](a, tient)}</div>`;
}
/** Le geste le plus fréquent de la séance, en haut de l'écran. */
const prochain = (a) => { const p = a.points.find((x) => x.majorite && !x.vote); return p && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "vote-" + p.rang)}">Voter le point ${p.rang} : ${p.intitule}</a></div>`; };
const ETAPES = {
  en_preparation: (a, tient) => h`<section data-etat="ordre_du_jour"><h2>Ordre du jour, en préparation</h2>${ordre(a)}${tient && !a.requete && ranger("ajouter_point", "Ajouter un point", formulairePoint("ajouter_point"))}${a.requete && h`<p class="petit">Cet ordre du jour est celui de la requête. Aucun autre point ne s'ajoute.</p>`}${tient && a.requete && pointsDeLaRequete(a)}</section>
    ${tient && role() === "syndic" && aInscrire()}
    ${tient ? a.points.length > 0 && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "convoquer")}">Préparer la convocation</a></div>` : h`<p>La convocation n'est pas encore partie.</p>`}`,
  convoquee: (a, tient) => h`${tient && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "ouvrir")}">Ouvrir la séance</a></div>`}<section><h2>Ordre du jour</h2>${ordre(a)}</section>${convocationPartie(a)}`,
  ouverte: (a, tient) => h`${tient && prochain(a)}${lequorum(a)}<section><h2>Les points</h2>${ordre(a, tient)}</section>${tient && h`${presencesEnSeance(a)}<section><h2>Finir la séance</h2><p>Le procès-verbal reprend les présences et les votes notés. Il se corrige jusqu'à sa signature.</p>${formulaire("rediger", REDIGER, "Clore et rédiger le PV")}</section>`}`,
  quorum_manque: (a, tient) => h`${votesTombes(a)}${lequorum(a)}${secondeSeance(a)}${tient && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "preparer")}">Préparer la seconde séance</a></div>`}<section><h2>Ordre du jour, inchangé</h2>${ordre(a)}</section>`,
  close: (a, tient) => h`${leProcesVerbal(a, tient)}<section><h2>Ce qui a été décidé</h2>${ordre(a, tient && a.proces_verbal?.etat !== "valide")}</section>${lequorum(a)}${a.observations_occupants && h`<section><h2>Observations des occupants</h2><p>${a.observations_occupants}</p></section>`}`,
};
const majorite = (p) => p.majorite ? h`Il faut ${MOTS.majorite[p.majorite]}.` : "Pour information. Ce point ne se vote pas.";
const PASTILLE_DU_VOTE = { adopte: "bon", rejete: "non", seconde_seance: "attente" };
/** Les points. En séance, chacun mène à son vote. */
const ordre = (a, vote) => h`<ol class="liste">${a.points.map((p) => h`<li data-etat="${p.resultat === "seconde_seance" ? "unanimite_manquee" : ""}"><div class="rang"><b>${p.rang}. ${vote ? h`<a href="${lienVers("assemblee", "vote-" + p.rang)}">${p.intitule}</a>` : p.intitule}</b>${p.resultat ? marque(MOTS.resultat[p.resultat], PASTILLE_DU_VOTE[p.resultat]) : vote && p.majorite ? marque("À voter", "attente") : null}</div>
    <span class="petit">${majorite(p)}${p.article && ` Code civil, article ${p.article}.`}</span>${p.mandat && h`<span class="petit">Mandat du ${jour(p.mandat.debut)}${p.mandat.fin ? " au " + jour(p.mandat.fin) : ""}${p.mandat.remuneration ? ", " + MOTS.remuneration[p.mandat.remuneration].toLowerCase() : ""}.</span>`}${p.proposition && h`<span class="petit">Proposé par un copropriétaire ou le conseil.</span>`}
    ${p.pieces?.length > 0 && lirePiece("la pièce du point " + p.rang)}${p.vote && !vote && ranger("detail:" + p.identifiant, "Voir le vote", resultatDuVote(p, a))}</li>`)}</ol>`;
function formulairePoint(c, depart = {}) {
  const sans = lis("get_acps_acp").etat_mandat === "absent";
  return formulaire(c, POINT, "Inscrire ce point", champ(c, "intitule", "Intitulé", { defaut: depart.intitule ?? (sans ? "Nommer Claire Exemple syndic" : "Refaire la toiture") }), choixNature(c, "nature", depart.nature ?? (sans ? "nomination_syndic" : "travaux_parties_communes")),
    h`<div class="si-mandat"><p><b>La personne et son mandat</b></p>${champ(c, "personne_concernee.nom", "Nom", { defaut: "Claire Exemple" })}${champ(c, "a_inscrire.adresse", "Adresse postale", { defaut: "Avenue du Parc 2, 1000 Bruxelles", aide: "L'administratrice en a besoin pour la fiche. Les copropriétaires ne la voient pas." })}${champ(c, "a_inscrire.courriel", "Courriel", { type: "email", defaut: "claire@exemple.invalid" })}<div class="deux">${champ(c, "mandat.debut", "Du", { type: "date", defaut: "2027-04-01" })}${champ(c, "mandat.fin", "Au", { type: "date", defaut: "2030-03-31" })}</div>${champ(c, "mandat.remuneration", "Rémunération", { choix: MOTS.remuneration, defaut: "forfait" })}</div>`,
    fichier(c, "Joindre les pièces du point", "devis-toiture.pdf"));
}
function pointsDeLaRequete(a) {
  const q = lis(AS).requetes.find((x) => x.identifiant === a.requete), reste = (q?.points ?? []).filter((p) => !a.points.some((x) => x.intitule === p.intitule));
  return reste.map((p, i) => formulaire("point_requete:" + i, POINT, "Inscrire « " + p.intitule + " »"));
}
function aInscrire() {
  const l = lis(AS).propositions.filter((p) => !p.point);
  return l.length > 0 && h`<section data-lit="${AS}"><h2>Points proposés</h2><ul class="liste">${l.map(ligneProposition)}</ul>${l.filter((p) => p.inscrite_a === "prochaine_assemblee").map((p) => formulaire("reprendre_point:" + p.identifiant, POINT, "Inscrire « " + p.intitule + " »"))}</section>`;
}

// --- Convoquer ---
const joursEntre = (d, f) => Math.round((Date.parse(f.slice(0, 10)) - Date.parse(d)) / 864e5);
function convoquer() {
  const a = lis(UNE), acp = lis("get_acps_acp"), reste = joursEntre(acp.lu_au, a.le), court = reste < 15, r = etat.recu[CONVOQUER], c = "convoquer";
  return h`<div class="montre" data-lit="${UNE}" style="display:grid;gap:20px"><h1>Convoquer l'assemblée</h1><p>${heureDe(a)}. ${unOuDes(a.points.length, "point", "points")} à l'ordre du jour.</p>
    <div class="note ${court ? "grave" : ""}"><b>Il reste ${unOuDes(reste, "jour", "jours")} avant l'assemblée.</b><p>${court ? "Il en faut quinze. Reportez l'assemblée, ou écrivez pourquoi c'est urgent." : "Il en faut quinze au moins : vous êtes dans les temps."}</p></div>
    ${r && !r.envoyee_le ? h`<section><h2>À qui, et comment</h2>${destinataires(r.destinataires)}<div class="boutons"><button type="button" class="bouton" data-faire="piece" data-par="${UNE}" data-nom="la convocation, en brouillon">Relire la convocation</button><button type="button" class="bouton" data-faire="piece" data-par="${UNE}" data-nom="l'affiche pour les occupants">Relire l'affiche</button></div></section>` : formulaire("apercu", CONVOQUER, "Voir qui la reçoit", h`<p>Rien ne part encore.</p>`)}
    ${formulaire(c, CONVOQUER, "Envoyer la convocation", champ(c, "consultation_documents", "Où consulter les documents", { long: true, defaut: `Dans KoproGo, page Dossier. Sur papier, ${role() === "syndic" ? "chez le syndic, " : ""}sur rendez-vous.` }), champ(c, "motif_urgence", "Pourquoi c'est urgent", { long: true, aide: "Seulement si le délai est plus court que quinze jours. Tous le liront." }), h`<p class="petit">Une fois partie, la convocation ne se modifie plus.</p>`)}
    ${role() !== "syndic" && h`<div class="note"><b>Vous voyez les noms, pas les adresses.</b><p>${peut(LISTE) ? "Pour poster un recommandé, demandez la liste des participants." : "Il en faut une pour poster un recommandé."}</p></div>`}${role() !== "syndic" && (peut(LISTE) ? participants(false) : aEcrire("Où trouver les adresses à qui poster ?", "Sous le titre du conseil, la liste des participants n'est pas ouverte."))}</div>`;
}
const destinataires = (l) => { const poste = l.filter((d) => d.canal === "recommande"), mail = l.filter((d) => d.canal === "courriel"); return h`<ul class="liste">${mail.length > 0 && h`<li><b>${mail.length === 1 ? "Un courriel part" : `${mail.length} courriels partent`} tout seuls</b><span>${enFil(mail.map((d) => d.nom))}</span></li>`}${poste.length > 0 && h`<li data-etat="convocation_a_poster"><b>${poste.length === 1 ? "Un recommandé est à poster" : `${poste.length} recommandés sont à poster`}</b><span>${enFil(poste.map((d) => d.nom))}</span><span class="petit">Pas de courriel, ou pas d'accord pour le courriel.</span></li>`}</ul>`; };
function convocationPartie(a) {
  const k = a.convocation; if (!k) return null;
  return h`<section><h2>La convocation</h2><p>Envoyée le ${jourHeure(k.envoyee_le)}.</p>${k.destinataires && destinataires(k.destinataires)}<div class="boutons"><button type="button" class="bouton" data-faire="piece" data-par="${UNE}" data-nom="la convocation">Lire la convocation</button>${k.destinataires && h`<button type="button" class="bouton" data-faire="piece" data-par="${UNE}" data-nom="l'affiche pour les occupants">Imprimer l'affiche</button>`}</div>${!k.destinataires && role() === "copro" && h`<p class="petit">Vous préférez le courriel au papier, ou l'inverse ? <a href="${lienVers("moi")}">Changez-le dans votre compte</a>.</p>`}</section>`;
}

// --- Ouvrir la séance : la feuille de présence ---
const ETAT_OUVERTURE = { present: "Sur place", distance: "À distance", represente: "Procuration", absent: "Absence" };
const COULEUR = { present: "var(--marque)", distance: "#2b5f8a", represente: "#6d4700", absent: "#485850", pour: "var(--marque)", contre: "var(--brique)", abstention: "#485850" };
const rangee = (cle, nom, choix, classe = "") => h`<div class="choix seance ${classe}">${Object.entries(choix).map(([k, t]) => h`<label style="--c:${COULEUR[k]}"><input type="radio" name="${nom}" value="${k}" ${valeur(cle, nom) === k ? "checked" : ""}>${t}</label>`)}</div>`;
function ouvrir() {
  const a = lis(UNE), c = "ouvrir_seance", l = a.convocation?.destinataires ?? [];
  return h`<div class="montre" data-lit="${UNE}" style="display:grid;gap:20px"><h1>Qui est là ?</h1><p>Touchez une case par personne. Le quorum se calcule une fois, à l'ouverture.</p>
    ${formulaire(c, OUVRIR, "Ouvrir la séance", h`${l.map((d) => h`<fieldset class="votant" id="qui-${d.personne}"><legend><b>${d.nom}</b></legend>${rangee(c, "presence:" + d.personne, ETAT_OUVERTURE, "quatre")}
        <div class="si-procuration">${champ(c, "mandataire:" + d.personne, "Qui a sa procuration", { defaut: "Rita Exemple", aide: "Jamais le syndic. Trois procurations au plus par personne, ou 10 % des voix en tout." })}${fichier(c, "Joindre la procuration", "procuration-signee.pdf", "procuration:" + d.personne)}<div class="champ"><label class="ligne-choix"><input type="checkbox" name="notariee:${d.personne}" ${valeur(c, "notariee:" + d.personne, false) ? "checked" : ""}><span>Procuration faite chez un notaire</span></label></div></div></fieldset>`)}
      <p class="compteur" role="status" data-compte="presence:" data-sur="${l.length}">${compte("presence:", l.length, etat.saisie[c] ?? etat.scene.valeurs?.[c] ?? {})}</p>`,
      h`<h2>Le bureau</h2><p class="petit">L'assemblée les désigne.</p>`, champ(c, "president", "Qui préside", { choix: Object.fromEntries(l.map((d) => [d.personne, d.nom])), defaut: l[1]?.personne, aide: "Toujours un copropriétaire." }), champ(c, "secretaire", "Qui est secrétaire", { defaut: role() === "syndic" ? "Bruno Exemple" : "Lin Exemple" }), champ(c, "observations_occupants", "Observations des occupants, lues en séance", { long: true, defaut: "Le hall est mal éclairé." }))}</div>`;
}
/** Le compteur parle de personnes. Les voix, seul le serveur les compte. */
function compte(prefixe, sur, v) {
  const l = Object.entries(v).filter(([k, x]) => k.startsWith(prefixe) && x).map(([, x]) => x), n = (x) => l.filter((y) => y === x).length;
  return prefixe === "presence:" ? `${l.length} sur ${sur} notés. ${n("present")} sur place, ${n("distance")} à distance, ${n("represente")} par procuration.` : `${l.length} sur ${sur} notés. ${n("pour")} pour, ${n("contre")} contre, ${unOuDes(n("abstention"), "abstention", "abstentions")}.`;
}
const recompter = (f) => { const p = f?.querySelector("[data-compte]"); if (p) p.textContent = compte(p.dataset.compte, p.dataset.sur, valeursDe(f)); };
document.addEventListener("change", (e) => recompter(e.target.closest("form[data-cle]")));
FAIRE.touspour = (b) => { const f = b.closest("form"); for (const g of f.querySelectorAll(".votant")) if (!g.querySelector("input:checked")) g.querySelector("input[value=pour]").checked = true; etat.saisie[f.dataset.cle] = valeursDe(f); recompter(f); };
FAIRE.effacer = (b) => { const f = b.closest("form"); for (const i of b.closest(".votant").querySelectorAll("input:checked")) i.checked = false; etat.saisie[f.dataset.cle] = valeursDe(f); recompter(f); };

// --- Le quorum et les présences ---
function lequorum(a) {
  const q = a.quorum; if (!q) return null;
  const l = feuille(a);
  return h`<section data-etat="${q.atteint ? "" : "quorum_manque"}"><h2>${q.atteint ? a.etat === "ouverte" ? "Le quorum est atteint" : "Présences et quorum" : "Le quorum manque"}</h2><div class="resultat">${jauge("Copropriétaires", q.tetes_presentes, q.tetes_total)}${jauge("Quotités", q.quotites_presentes, q.quotites_total)}<p>${q.explication}</p></div>
    ${l.length > 0 && a.etat !== "ouverte" && h`<details class="ouvrir"><summary>Qui était là</summary><ul class="liste">${a.presences.map(ligneMouvement)}</ul></details>`}${a.president && h`<p class="petit">Présidence : ${a.president.nom}. Secrétariat : ${a.secretaire?.nom ?? "à désigner"}.</p>`}</section>`;
}
const jauge = (nom, n, sur) => h`<div><div class="compte-voix"><span>${nom}</span><span>${nb(n)} sur ${nb(sur)}</span></div><div class="urne"><i class="p" style="width:${Math.round(1000 * n / sur) / 10}%"></i></div></div>`;
const MOUVEMENT = { present: "présent sur place", represente: "par procuration", arrivee: "arrivée", depart: "départ", correction_ouverture: "présence corrigée" };
const ligneMouvement = (p) => h`<li><b>${p.nom}</b><span>${p.mouvement === "present" ? p.a_distance ? "à distance" : "sur place" : MOUVEMENT[p.mouvement]}${p.mandataire ? ", à " + p.mandataire.nom : ""}, ${aHeure(p.a)}</span>${p.motif && h`<span class="petit">Motif : ${p.motif}</span>`}</li>`;
function presencesEnSeance(a) {
  const l = feuille(a), la = l.filter((p) => p.la), ids = la.map((p) => p.personne), dehors = (a.convocation?.destinataires ?? []).filter((d) => !ids.includes(d.personne));
  const touche = (geste, p, mot) => h`<form data-cle="${geste}:${p.personne}" data-op="${NOTER}"><input type="hidden" name="mouvement" value="${geste === "partir" ? "depart" : "arrivee"}"><button type="submit" class="bouton" aria-label="${mot} de ${p.nom}">${mot}</button></form>`;
  const refuse = [...l, ...dehors].flatMap((p) => ["partir:", "arriver:"].map((g) => boiteRefus(g + p.personne)));
  return h`<section><h2>Qui est là maintenant</h2><p class="petit">L'heure notée est celle où vous touchez. Un départ change les votes suivants, jamais le quorum.</p>${refuse}<ul class="liste">${la.map((p) => h`<li><div class="rang"><span><b>${p.nom}</b><br><span class="petit doux">${p.mandataire ? "par " + p.mandataire.nom : p.a_distance ? "à distance" : "sur place"}</span></span>${touche("partir", p, "Départ")}</div></li>`)}</ul>
    ${dehors.length > 0 && h`<h3>Pas là</h3><ul class="liste">${dehors.map((p) => h`<li><div class="rang"><b>${p.nom}</b>${touche("arriver", p, "Arrivée")}</div></li>`)}</ul>`}
    ${ranger("corriger_presence", "Corriger la présence à l'ouverture", formulaire("corriger_presence", NOTER, "Corriger cette présence", h`<p>Le quorum sera recalculé. S'il manque, tous les votes déjà notés tombent.</p>`, champ("corriger_presence", "personne", "Qui", { choix: Object.fromEntries([...l, ...dehors.filter((d) => !l.some((p) => p.personne === d.personne))].map((p) => [p.personne, p.nom])) }), champ("corriger_presence", "present", "À l'ouverture, cette personne", { choix: { non: "n'était pas là", oui: "était là" } }), champ("corriger_presence", "motif", "Ce qui était faux", { long: true })))}</section>`;
}
function votesTombes(a) {
  const ids = etat.recu[NOTER]?.votes_annules ?? []; if (!ids.length) return null;
  return h`<div class="note grave" data-etat="vote_tombe"><b>${unOuDes(ids.length, "vote est tombé", "votes sont tombés")}.</b><p>Sans quorum à l'ouverture, ${ids.length > 1 ? "ces décisions n'existent plus" : "cette décision n'existe plus"} :</p><ul class="ordre">${ids.map((i) => { const p = a.points.find((x) => x.identifiant === i); return h`<li>${p.rang}. ${p.intitule}</li>`; })}</ul></div>`;
}

// --- Voter, un point à la fois ---
function voter(rang) {
  const a = lis(UNE), p = a.points.find((x) => x.rang === rang), suivant = a.points.find((x) => x.rang > rang && x.majorite && !x.vote), l = feuille(a).filter((x) => x.la), c = "vote:" + p.identifiant, k = "corriger_vote:" + p.identifiant;
  const ferme = a.proces_verbal?.etat === "valide" || !tientSeance();
  const bulletins = (cle) => h`${l.map((x) => h`<fieldset class="votant"><legend><b>${x.nom}</b>${x.mandataire && h`<span class="petit">par ${x.mandataire.nom}</span>`}<button type="button" class="lien effacer" data-faire="effacer" aria-label="Effacer le choix de ${x.nom}">Effacer</button></legend>${rangee(cle, "bulletin:" + x.personne, { pour: "Pour", contre: "Contre", abstention: "S'abstient" })}</fieldset>`)}
    <p class="compteur" role="status" data-compte="bulletin:" data-sur="${l.length}">${compte("bulletin:", l.length, etat.saisie[cle] ?? etat.scene.valeurs?.[cle.split(":")[0]] ?? {})}</p>`;
  return h`<div class="montre" data-lit="${UNE}" style="display:grid;gap:18px"><header style="display:grid;gap:6px"><p><a href="${lienVers("assemblee", "une")}">Retour à la séance</a></p><p class="petit doux">Point ${p.rang} sur ${a.points.length}</p><h1>${p.intitule}</h1><p>${majorite(p)}</p></header>
    ${etat.coupee && h`<div class="note grave" role="status" data-etat="connexion_coupee"><b>La connexion est coupée.</b><p>On ne sait pas encore si le vote est arrivé. Vos choix restent ici : ne fermez pas la page. À la reprise, l'écran vérifie.</p><div class="boutons"><button type="button" class="bouton fort" data-faire="reprendre">Reprendre</button></div></div>`}
    ${etat.reprise && h`<div class="note" role="status"><b>${p.vote ? "Ce vote était bien arrivé." : "Ce vote n'était pas arrivé."}</b><p>${p.vote ? "Il est compté une seule fois. Rien à refaire." : "Vos choix sont encore là. Envoyez-les."}</p></div>`}
    ${p.vote ? h`${resultatDuVote(p, a)}${!ferme && ranger(k, "Corriger ce vote", formulaire(k, VOTER, "Noter le vote corrigé", h`<p>Possible jusqu'au PV signé. L'ancien résultat reste inscrit.</p>`, bulletins(k), champ(k, "motif_correction", "Ce qui était faux", { long: true })))}`
      : !p.majorite || ferme ? null : formulaire(c, VOTER, etat.coupee ? "Envoyer après la reprise" : "Noter ce vote", h`<div class="boutons"><button type="button" class="bouton" data-faire="touspour">Tous pour, puis je corrige</button></div>`, bulletins(c), h`<p class="petit">Une ligne vide ne compte pas : pour un lot suspendu, ou une personne qui ne vote pas sur ce point.</p>`)}
    <div class="boutons">${suivant ? h`<a class="bouton ${p.vote || !p.majorite ? "fort" : ""}" href="${lienVers("assemblee", "vote-" + suivant.rang)}">Point suivant : ${suivant.intitule}</a>` : (p.vote || !p.majorite) && h`<a class="bouton fort" href="${lienVers("assemblee", "une")}">Tous les points sont vus</a>`}</div></div>`;
}
FAIRE.reprendre = () => { etat.coupee = false; etat.reprise = true; Object.assign(etat.lectures, etat.scene.relu); LUS = new Set(); dessine(true); };
function resultatDuVote(p, a) {
  const v = p.vote, nom = nomsDe(a), refait = etat.fait?.cle?.startsWith("corriger_vote"), large = (n) => `${v.base_calcul ? Math.min(100, Math.round(1000 * n / v.base_calcul) / 10) : 0}%`;
  return h`<div class="resultat" data-etat="${v.resultat === "seconde_seance" ? "unanimite_manquee" : ""} ${v.plafonnes.length ? "voix_plafonnees" : ""} ${refait ? "vote_corrige" : ""}"><p class="verdict ${v.resultat}">${MOTS.resultat[v.resultat]}</p>
    <div class="compte-voix"><span>${nb(v.pour)} pour</span><span>${nb(v.contre)} contre</span></div><div class="urne-zone"><div class="urne"><i class="p" style="width:${large(v.pour)}"></i><i class="c" style="width:${large(v.contre)}"></i></div></div><p><b>Il fallait ${nb(v.requis)} voix sur ${nb(v.base_calcul)}.</b></p>
    <p>${v.explication}</p>${v.abstentions > 0 && h`<p>${unOuDes(v.abstentions, "voix s'est abstenue", "voix se sont abstenues")} : elles ne comptent pas.</p>`}
    ${v.plafonnes.map((x) => h`<p><b>Voix plafonnées.</b> ${nom(x.personne)} a ${nb(x.voix_propres)} voix. ${nb(x.voix_retenues)} comptent : jamais plus que toutes les autres réunies.</p>`)}
    ${v.exclus.length > 0 && h`<p><b>Hors du vote :</b> ${enFil(v.exclus.map(nom))}. On ne vote pas sur sa propre mission.</p>`}
    ${v.seconde_seance_apres && h`<p>L'unanimité a manqué parce que des copropriétaires étaient absents. Une seconde séance est possible à partir du <b>${jour(v.seconde_seance_apres)}</b>.</p>`}
    ${v.nommes?.length > 0 && h`<p>${v.nommes.map((x) => `${x.nom} : ${MOTS.vote[x.choix].toLowerCase()}`).join(". ")}.</p>`}${v.mon_vote && h`<p><b>Votre vote : ${MOTS.vote[v.mon_vote].toLowerCase()}.</b> Personne d'autre ne le voit.</p>`}
    ${v.bulletins && h`<details class="ouvrir"><summary>Relire les votes notés</summary><ul class="liste">${v.bulletins.map((b) => h`<li><div class="rang"><b>${nom(b.coproprietaire)}</b><span>${MOTS.vote[b.choix]}</span></div></li>`)}</ul></details>`}
    ${refait && aEcrire("L'ancien résultat est gardé, mais rien ne le montre.", "La réponse ne rend que le nouveau vote.")}</div>`;
}

// --- Le procès-verbal ---
function leProcesVerbal(a, tient) {
  const v = a.proces_verbal, nom = nomsDe(a), acp = lis("get_acps_acp");
  if (!v) return h`<section><h2>Le procès-verbal</h2>${tient ? formulaire("rediger", REDIGER, "Rédiger le PV", h`<p>Il reprend les présences, les votes et les majorités.</p>`) : h`<p>Il n'est pas encore rédigé.</p>`}</section>`;
  const tard = v.etat === "brouillon" && acp.lu_au > v.transmettre_avant_le;
  if (v.etat === "brouillon") return h`<section data-etat="${tient ? "pv_a_signer" : ""} ${tard ? "pv_en_retard" : ""}"><h2>Le procès-verbal${tient ? " est à signer" : ""}</h2>${tard ? h`<div class="note grave"><b>Il est en retard.</b><p>Il devait être transmis avant le ${jour(v.transmettre_avant_le)}, trente jours après l'assemblée.</p></div>` : h`<p>À transmettre à tous avant le <b>${jour(v.transmettre_avant_le)}</b>.</p>`}
    ${tient ? h`<ol class="ordre pas-a-pas"><li><button type="button" class="lien" data-faire="piece" data-par="${UNE}" data-nom="le procès-verbal, à signer">Relire et imprimer le PV</button></li><li>Le lire en fin de séance, puis le faire signer par ${a.president?.nom ?? "la présidence"}, ${a.secretaire?.nom ?? "le secrétariat"} et les copropriétaires encore là.</li><li>Déposer ici le PV signé. Il part alors à tous.</li></ol>${formulaire("signer", SIGNER, "Déposer et transmettre", fichier("signer", "Joindre le PV signé", "pv-signe.pdf"), h`<p class="petit">Après ce dépôt, plus rien ne se corrige, et les votes notés un par un ne se lisent plus.</p>`)}` : h`<p>Il attend les signatures.</p>`}</section>`;
  return h`<section><h2>Le procès-verbal est transmis</h2>${lirePiece("le procès-verbal signé")}${v.a_poster.length > 0 && h`<div class="note"><b>À remettre sur papier : ${enFil(v.a_poster.map(nom))}.</b><p>${v.a_poster.length > 1 ? "Ces personnes n'ont" : "Cette personne n'a"} pas de courriel.</p></div>`}
    ${v.titres_a_confirmer?.length > 0 && h`<p>${v.titres_a_confirmer.length > 1 ? "Des titres sont préparés" : "Un titre est préparé"}. L'administratrice le confirme. <a href="${lienVers("titres")}">Voir qui peut agir</a></p>`}</section>`;
}

// --- Le registre des décisions et les jugements ---
function registre() {
  const l = liste("get_acps_acp_decisions"), lu = lis("get_acps_acp").lu_au;
  return h`<div class="montre" data-lit="get_acps_acp_decisions" style="display:grid;gap:14px"><h1>Les décisions</h1><p>Ce que l'assemblée a décidé, et jusqu'à quand cela se conteste en justice.</p>${l.length ? l.map((d) => uneDecision(d, lu)) : vide("Aucune décision.", "Elles s'inscrivent quand le procès-verbal signé est déposé.", "aucune_decision")}</div>`;
}
function uneDecision(d, lu) {
  const c = "juger:" + d.identifiant, tombe = d.etat !== "valide";
  return h`<article class="carte ${tombe ? "close" : ""}" data-etat="${tombe ? "decision_annulee" : ""}"><div class="rang"><h2>${d.intitule}</h2>${marque(tombe ? MOTS.etatDecision[d.etat] : MOTS.resultat[d.resultat], tombe ? "non" : PASTILLE_DU_VOTE[d.resultat])}</div><p>Assemblée du ${jour(d.le)}, point ${d.rang}.</p>
    ${tombe ? h`<p>${d.etat === "annulee" ? "Un jugement l'a annulée : elle ne vaut plus." : "Un jugement l'a changée. Le texte du jugement fait foi."} Elle reste lisible ici.</p>` : h`<p>${lu > d.recours_jusqu_au ? "Le délai pour la contester en justice est passé depuis le" : "Se conteste en justice jusqu'au"} ${jour(d.recours_jusqu_au)}.</p>`}
    ${d.piece && lirePiece(tombe ? "le jugement" : "le procès-verbal signé")}${!tombe && peut(JUGER) && gerer(d.identifiant, ranger(c, "Inscrire un jugement", formulaire(c, JUGER, "Inscrire ce jugement", champ(c, "effet", "Le jugement", { choix: { annule: "annule la décision", reforme: "change la décision" } }), ...champsJugement(c))))}</article>`;
}
const champsJugement = (c) => [champ(c, "le", "Date du jugement", { type: "date", defaut: "2027-09-08" }), champ(c, "texte", "Ce qu'il décide", { long: true, defaut: "La décision est annulée.", aide: "Recopiez le dispositif. Ne nommez personne." }), fichier(c, "Joindre le jugement", "jugement.pdf")];
ADMIN.jugement = () => {
  const c = "juger_sans_lire";
  return h`<h1>Inscrire un jugement</h1><p>Vous n'avez pas accès aux décisions. Recopiez ce que dit le jugement : la date de l'assemblée et le numéro du point, ou le numéro de rôle.</p>${formulaire(c, JUGER, "Inscrire ce jugement",
    champ(c, "effet", "Le jugement", { choix: { annule: "annule une décision", reforme: "change une décision", decide: "décide à la place de l'assemblée", demande_fondee: "donne raison à la demande", demande_partiellement_fondee: "donne raison en partie", demande_non_fondee: "rejette la demande" } }), h`<div class="deux">${champ(c, "vise.assemblee_le", "Assemblée du", { type: "date", defaut: "2027-03-12" })}${champ(c, "vise.rang", "Point", { type: "number", defaut: 6 })}</div>`, champ(c, "numero_de_role", "Ou numéro de rôle", { aide: "Pour une action en justice de l'ACP." }), ...champsJugement(c))}<a href="${lienVers("administration", "acp")}">Revenir à l'ACP</a>`;
};

// --- Le dossier : les litiges seulement. Le reste vient au lot 5 ---
function dossier() {
  if (!lis("get_acps_acp").droits.includes(PAGES_ACP.dossier.lire)) return pageInconnue();
  const voit = peut(LITIGES), l = voit ? liste(LITIGES) : [], c = "inscrire_litige", juge = peut(JUGER);
  return h`<h1>Le dossier</h1>${voit && h`<section data-lit="${LITIGES}"><h2>Actions en justice</h2>${l.length ? l.map((x) => { const k = "juger_litige:" + x.identifiant, fini = x.issue !== "en_cours"; return h`<article class="carte ${fini ? "close" : ""}" data-etat="${fini ? "litige_termine" : ""}"><div class="rang"><h3>${x.objet}</h3>${marque(MOTS.issue[x.issue], fini ? "" : "attente")}</div><dl class="faits">${fait("L'ACP", x.role === "demandeur" ? "demande" : "se défend")}${fait(x.role === "demandeur" ? "Contre" : "Face à", x.partie_adverse?.nom)}${fait("Montant", euros(x.montant_centimes))}${fait("Rôle", x.numero_de_role)}</dl>
      ${x.dispenses_des_frais.length > 0 && h`<p>${unOuDes(x.dispenses_des_frais.length, "copropriétaire ne paie", "copropriétaires ne paient")} aucune part des frais de cette action.</p>`}${x.pieces?.length ? lirePiece("les pièces de l'action") : h`<p class="petit">Aucune pièce à lire ici.</p>`}
      ${!fini && juge && ranger(k, "Inscrire le jugement", formulaire(k, JUGER, "Inscrire ce jugement", champ(k, "effet", "Le jugement", { choix: { demande_fondee: "donne raison à la demande", demande_partiellement_fondee: "donne raison en partie", demande_non_fondee: "rejette la demande" } }), ...champsJugement(k)))}</article>`; }) : h`<p>Aucune action en justice n'est inscrite.</p>`}
      ${peut("post_acps_acp_litiges") && ranger(c, "Inscrire une action en justice", formulaire(c, "post_acps_acp_litiges", "Inscrire cette action", h`<p>Tous les copropriétaires seront prévenus.</p>`, champ(c, "role", "L'ACP", { choix: { demandeur: "demande", defendeur: "se défend" } }), champ(c, "partie_adverse.nom", "Partie adverse", { defaut: "Entreprise Exemple" }), champ(c, "objet", "Objet", { defaut: "Malfaçon en toiture" }), champ(c, "montant_centimes", "Montant, en euros", { defaut: "15000,00" }), champ(c, "numero_de_role", "Numéro de rôle", { defaut: "27/1234/A" }), fichier(c, "Joindre la citation", "citation.pdf")))}</section>`}
    <div class="plus-tard"><p><b>Le reste du dossier n'est pas encore dessiné.</b></p><p>Pièces et contrats arrivent avec le lot 5 de la maquette.</p></div>`;
}

// --- Les comptes, quand le mandat est terminé. Le reste vient au lot 4 ---
function comptes() {
  const a = lis("get_acps_acp"), c = "urgence"; if (a.etat_mandat !== "echu" || !a.droits.includes(PAGES_ACP.comptes.lire)) return pagePlusTard();
  const l = liste(CHARGES).filter((x) => x.motif_urgence);
  return h`<h1>Les comptes</h1>${mandatEchu()}<section data-lit="${CHARGES}"><h2>Dépenses urgentes</h2>${l.length ? l.map((x) => h`<article class="carte"><div class="rang"><h3>${x.libelle}</h3><b>${euros(x.centimes)}</b></div><p>${x.fournisseur.nom}, le ${jour(x.date)}.</p><p><b>Pourquoi c'était urgent :</b> ${x.motif_urgence}</p>${lirePiece("la facture")}</article>`) : h`<p>Aucune depuis la fin du mandat.</p>`}
      ${peut("post_acps_acp_charges") && role() === "syndic" && ranger(c, "Encoder une réparation urgente", formulaire(c, "post_acps_acp_charges", "Encoder cette facture", champ(c, "libelle", "Ce qui a été réparé", { defaut: "Réparer la chaudière" }), champ(c, "fournisseur.nom", "Fournisseur", { defaut: "Chauffage Exemple" }), h`<div class="deux">${champ(c, "centimes", "Montant, en euros", { defaut: "850,00" })}${champ(c, "date", "Date", { type: "date", defaut: "2028-04-01" })}</div>`, champ(c, "motif_urgence", "Pourquoi c'est urgent", { long: true, defaut: "L'immeuble n'a plus de chauffage.", aide: "Tous les copropriétaires le liront." }), fichier(c, "Joindre la facture", "facture-chaudiere.pdf")))}</section>
    <div class="plus-tard"><p><b>Le reste des comptes n'est pas encore dessiné.</b></p><p>Il arrive avec le lot 4 de la maquette.</p></div>`;
}

// --- Mon compte : recevoir par courriel ---
function accordCourriel(m) {
  const t = m.titres.find((x) => x.nature === "coproprietaire" && x.etat === "en_cours"); if (!t || role() !== "copro" || !dessous("get_acps_acp").droits?.includes("put_acps_acp_accord_courriel")) return null;
  const c = "accord", r = etat.recu.put_acps_acp_accord_courriel;
  return h`<section><h2>Recevoir les convocations</h2><p>Sans votre accord écrit, elles arrivent par recommandé, sur papier.</p>${r && h`<p><b>${r.accepte ? "Vous avez accepté le courriel." : "Vous recevez tout sur papier."}</b></p>`}${formulaire(c, "put_acps_acp_accord_courriel", "Enregistrer mon choix", champ(c, "accepte", "Comment", { choix: { oui: "Par courriel", non: "Sur papier, par recommandé" }, aide: "Vous pouvez changer d'avis à tout moment." }), fichier(c, "Joindre l'accord signé", "accord-courriel.pdf"))}</section>`;
}

Object.assign(PAGES, { assemblee, registre, dossier, comptes });
Object.assign(GESTES, {
  accord: { fait: (r) => r.accepte ? "C'est noté : vos convocations viendront par courriel." : "C'est noté : tout viendra sur papier." },
  proposer: { fait: (r) => r.inscrite_a === "prochaine_assemblee" ? "Votre proposition est reçue. Elle ira à la prochaine assemblée." : "Votre proposition est reçue. Elle ira à l'assemblée suivante.", vers: ["assemblee"] },
  requete: { fait: (r) => `La requête est déposée. Le syndic convoque avant le ${jour(r.convoquer_avant_le)}.`, vers: ["assemblee"] },
  preparer_ag: { fait: "L'assemblée est préparée. Personne n'est encore convoqué.", vers: ["assemblee", "une"] },
  ajouter_point: { fait: (r) => `Point ${r.rang} inscrit : ${r.intitule}.` },
  reprendre_point: { fait: "La proposition est inscrite à l'ordre du jour." },
  point_requete: { fait: "Le point de la requête est inscrit." },
  apercu: { rend: "200", fait: "Voici qui la recevra. Rien n'est encore parti." },
  convoquer: { rend: "201", fait: "La convocation est partie. Elle ne se modifie plus.", vers: ["assemblee", "une"] },
  ouvrir_seance: { fait: (r) => r.atteint ? "La séance est ouverte." : "Le quorum manque. La séance ne peut rien décider.", mauvais: (r) => !r.atteint, vers: ["assemblee", "une"] },
  partir: { fait: "Le départ est noté." }, arriver: { fait: "L'arrivée est notée." }, corriger_presence: { fait: (r) => r.quorum.atteint ? "La présence est corrigée. Le quorum tient." : "La présence est corrigée. Le quorum est perdu.", mauvais: (r) => !r.quorum.atteint },
  vote: { fait: (r) => `Le vote est noté : ${MOTS.resultat[r.resultat].toLowerCase()}.` }, corriger_vote: { fait: "Le vote est corrigé. L'ancien reste inscrit." },
  rediger: { fait: "Le procès-verbal est rédigé. Il reste à le signer.", vers: ["assemblee", "une"] },
  signer: { fait: "Le procès-verbal signé est déposé. Il est transmis.", vers: ["assemblee", "une"] },
  juger: { fait: "Le jugement est inscrit. L'ACP est prévenue." }, juger_sans_lire: { fait: "Le jugement est inscrit. L'ACP est prévenue." }, juger_litige: { fait: "Le jugement est inscrit. L'action est terminée." },
  inscrire_litige: { fait: "L'action est inscrite. Tous sont prévenus." }, urgence: { fait: "La facture est encodée, avec son motif. Il reste à la valider." },
});
