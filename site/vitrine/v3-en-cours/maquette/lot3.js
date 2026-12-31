// Lot 3 : l'assemblée, de la proposition au PV transmis, les décisions, les jugements et les litiges. Ce qui reste sans syndic, ou après son mandat.
const AS = "get_acps_acp_assemblees", UNE = "get_acps_acp_assemblees_assemblee", SEANCE = "post_acps_acp_assemblees_assemblee_";
const PREPARER = "post_acps_acp_assemblees", POINT = SEANCE + "points", CONVOQUER = SEANCE + "convocation", OUVRIR = SEANCE + "ouverture", NOTER = SEANCE + "presences", VOTER = SEANCE + "points_point_vote", REDIGER = SEANCE + "proces_verbal", SIGNER = SEANCE + "proces_verbal_signature";
const PROPOSER = "post_acps_acp_propositions", EXIGER = "post_acps_acp_requetes", JUGER = "post_acps_acp_jugements", LITIGES = "get_acps_acp_litiges", CHARGES = "get_acps_acp_charges", LISTE = "post_acps_acp_participants_demandes";
const VUES = { "": lesAssemblees, une: uneAssemblee, preparer, proposer, requete, convoquer, ouvrir };
function assemblee() {
  if (etat.vue.startsWith("vote-")) return voter(Number(etat.vue.slice(5)));
  if (etat.vue.startsWith("lue-")) ouvrirLa(etat.vue.slice(4));
  return (etat.vue.startsWith("lue-") ? uneAssemblee : VUES[etat.vue] ?? lesAssemblees)();
}
/** Ce que le serveur rendrait, sans le compter comme une lecture de cet écran. */
const dessous = (op) => reponseDe(op, etat.force[op] ?? etat.lectures[op] ?? PERSONNES[etat.scene.qui][op]).corps;
const laSienne = () => dessous(UNE).identifiant;
/** La liste ne porte que des résumés : ouvrir une autre assemblée, c'est la lire en entier, dans l'état que dit son résumé. */
function ouvrirLa(fin) {
  const r = dessous(AS).elements.find((x) => x.identifiant.endsWith(fin)); if (!r) return;
  const va = (c) => c.identifiant === r.identifiant && c.etat === r.etat && c.points.length === r.nombre_de_points;
  if (va(dessous(UNE))) return;
  const s = Object.entries(DONNEES.situations).filter(([, x]) => x.op === UNE && va(x.corps)), e = Object.entries(DONNEES.contrat[UNE].reponses["200"]).find(([, x]) => va(x.corps));
  const mien = s.find(([, x]) => x.corps.par_moi === r.par_moi);
  etat.lectures[UNE] = mien ? "@" + mien[0] : e ? "200/" + e[0] : s.length ? "@" + s[0][0] : etat.lectures[UNE];
}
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
const carteAssemblee = (x) => h`<article class="carte ${x.etat === "close" ? "close" : "travail"}"><div class="rang"><h3>${jour(x.le)}</h3>${pastille(x)}</div><p>Assemblée ${MOTS.assemblee[x.nature]}, à ${aHeure(x.le)}, ${x.lieu}. ${unOuDes(x.nombre_de_points, "point", "points")}.</p>${x.pv_transmis_le && h`<p class="petit doux">PV transmis le ${jour(x.pv_transmis_le)}.</p>`}<a href="${versLa(x)}">Ouvrir l'assemblée</a></article>`;
function ligneProposition(p) {
  const tard = p.inscrite_a === "assemblee_suivante" && !p.point;
  return h`<li data-etat="${tard ? "proposition_reportee" : ""}"><div class="rang"><b>${p.intitule}</b>${p.point ? marque("Inscrit", "bon") : marque(tard ? "Assemblée suivante" : "Prochaine assemblée", "attente")}</div><span>${p.motif}</span><span class="petit doux">Reçu le ${jour(p.recue_le)}${p.au_nom_du_conseil ? ", au nom du conseil" : ""}.</span>
    ${tard && h`<div class="note"><b>Ce point passe à l'assemblée suivante.</b><p>${p.limite_manquee_le ? `Il fallait l'envoyer avant le ${jour(p.limite_manquee_le)}.` : "Il est arrivé moins de trois semaines avant la période de l'assemblée ordinaire."}${p.prochaine_limite_le && ` La prochaine limite est le ${jour(p.prochaine_limite_le)}.`}</p></div>`}</li>`;
}
function carteRequete(q) {
  const a = lis("get_acps_acp"), attend = q.etat === "en_attente", sous = !q.convoquer_avant_le, passe = attend && !sous && a.lu_au > q.convoquer_avant_le;
  return h`<article class="carte ${attend ? "travail" : ""}" data-etat="${attend ? sous ? "requete_sous_le_seuil" : "requete_trente_jours" : ""}"><div class="rang"><h3>${enFil(q.points.map((p) => p.intitule))}</h3>${marque(attend ? passe ? "Délai passé" : "En attente" : "Convoquée", attend ? passe ? "non" : "attente" : "bon")}</div>
    ${q.points.map(quiEstNomme)}<p>Signée par ${enFil(q.cosignataires.map((p) => p.nom))}, ${nb(q.quotites)} quotités. La loi en demande ${nb(q.seuil)}.</p>${mentions(q)}${q.recommande_recu_le && h`<p>Recommandé reçu le ${jour(q.recommande_recu_le)}.</p>`}
    ${attend && sous && h`<p>Elle est transmise au syndic. Il n'est pas obligé d'y répondre, et elle ne permet pas de convoquer à sa place.</p>`}${attend && !sous && h`<p>${passe ? h`<b>Le syndic n'a pas convoqué avant le ${jour(q.convoquer_avant_le)}.</b> Une personne qui a signé peut convoquer elle-même.` : h`Le syndic convoque <b>avant le ${jour(q.convoquer_avant_le)}</b>. Sinon, une personne qui a signé pourra convoquer.`}</p>`}${q.piece && lirePiece("la requête signée")}${laTrace(q)}</article>`;
}
function sansSyndic() {
  return h`<div class="note grave" data-etat="convoquer_sans_syndic"><b>Cette ACP n'a pas de syndic. L'assemblée doit en nommer un.</b><p>Peuvent convoquer, dans cet ordre :</p><ol class="ordre"><li>le conseil de copropriété ;</li><li>à défaut, la personne qui a présidé la dernière assemblée ;</li><li>à défaut, des copropriétaires ayant un cinquième des quotités, avec une requête signée.</li></ol>
    <p>Sans syndic, la loi ne prévoit qu'un point : en nommer un. D'ici là, aucun paiement ne part.</p>${etat.page !== "assemblee" && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee")}">Ouvrir les assemblées</a></div>`}</div>`;
}
const mandatEchu = () => h`<div class="note grave" data-etat="mandat_echu_urgence"><b>Le mandat du syndic est terminé.</b><p>Il ne peut plus rien faire sous ce titre, sauf remettre le dossier.</p><p>Aucun paiement ne part, même urgent, avant qu'un nouveau syndic, ou un syndic provisoire désigné par le juge, soit en fonction.</p></div>`;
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
  const a = lis("get_acps_acp"), r = lis(AS), c = "preparer_ag", syndic = role() === "syndic", q = r.requetes.find((x) => x.etat === "en_attente"), derniere = dessous(UNE), manque = r.elements.some((x) => x.identifiant === derniere.identifiant) && premiereDate(derniere), manquees = manque ? [lis(UNE)] : [];
  const parRequete = !syndic && a.etat_mandat !== "absent" && q;
  return h`<h1>${parRequete ? "Convoquer à la place du syndic" : "Préparer une assemblée"}</h1><div data-lit="${AS}${manque ? " " + UNE : ""}">${parRequete ? h`<p>L'ordre du jour est celui de la requête : ${enFil(q.points.map((p) => p.intitule))}. Vous l'inscrirez à l'étape suivante.</p>` : a.etat_mandat === "absent" ? h`<p>Sans syndic, la loi ne prévoit qu'un point : en nommer un. Si vous en ajoutez un autre, KoproGo vous avertit avant l'envoi.</p>` : manquees.length ? null : h`<p>Les points d'office, comme les comptes et les budgets, s'inscrivent seuls.</p>`}</div>
    ${manquees.map((x) => secondeSeance(x))}
    ${formulaire(c, PREPARER, "Préparer cette assemblée", a.etat_mandat === "absent" && champ(c, "demandeur", "Vous convoquez", { choix: Object.fromEntries(["conseil", "president_derniere_assemblee", "cinquieme_des_quotites"].map((k) => [k, MOTS.demandeurSeance[k]])), defaut: "conseil" }),
      !parRequete && a.etat_mandat !== "absent" && champ(c, "nature", "Sorte d'assemblée", { choix: { ordinaire: "Ordinaire", extraordinaire: "Extraordinaire", ...(manquees.length ? { seconde_seance: "Seconde séance" } : {}) }, defaut: manquees.length ? "seconde_seance" : "ordinaire" }),
      champ(c, "le", "Jour et heure", { type: "datetime-local", defaut: (premiereDate(manquees[0]) ?? "2027-03-12") + "T19:00", aide: "La loi demande que la convocation parte quinze jours avant, sauf urgence." }), champ(c, "lieu", "Lieu", { defaut: "Salle communale" }), champ(c, "lieu_distant", "Lien pour participer à distance", { type: "url", aide: "Laissez vide si on vient sur place." }))}`;
}
/** La première date que la loi prévoit pour une seconde séance : elle vient du serveur, l'écran la répète. */
const premiereDate = (x) => x && (x.quorum?.atteint === false ? x.quorum.seconde_seance_apres : x.points.find((y) => y.resultat === "seconde_seance")?.vote?.seconde_seance_apres);
function secondeSeance(x) {
  const p = x.points.find((y) => y.resultat === "seconde_seance"), des = premiereDate(x);
  return h`<div class="note" data-etat="seconde_seance"><b>Seconde séance de l'assemblée du ${jour(x.le)}.</b><p>${p ? `Pour le point « ${p.intitule} » seul. Il faudra l'accord de tous les présents et représentés.` : "Elle décide sans condition de présence, sur le même ordre du jour."}</p>${des && h`<p>La loi la prévoit à partir du <b>${jour(des)}</b>.</p>`}</div>`;
}
function proposer() {
  const c = "proposer", conseil = role() === "conseil";
  return h`<h1>Proposer un point</h1><p>Le syndic l'inscrit à la prochaine assemblée, s'il arrive trois semaines avant la période de l'assemblée ordinaire. Sinon, à la suivante.</p>${conseil && h`<div class="note"><b>Vous proposez au nom du conseil.</b><p>Pour proposer en votre nom, entrez sous votre titre de copropriétaire.</p></div>`}
    ${formulaire(c, PROPOSER, "Envoyer cette proposition", champ(c, "intitule", "Ce que vous proposez", { defaut: "Installer un local à vélos" }), champ(c, "motif", "Pourquoi", { long: true, defaut: "Le hall est encombré." }), choixNature(c, "nature", "travaux_parties_communes"), fichier(c, "Joindre un devis ou un plan", "devis-velos.pdf"))}`;
}
function requete() {
  const c = "requete", l = etat.recu.post_acps_acp_participants_demandes?.elements ?? [], moi = lis("get_moi").personne;
  return h`<h1>Exiger une assemblée</h1><p>La loi demande un cinquième des quotités, soit ${nb(Math.ceil(lis("get_acps_acp").total_quotites / 5))}. La requête part au syndic par recommandé. Il a trente jours pour convoquer.</p>
    ${!l.length && participants(false)}
    ${formulaire(c, EXIGER, "Déposer la requête", h`<fieldset class="champ"><legend><b>Qui a signé</b></legend>${l.length ? [{ personne: moi, nom: "Vous" }, ...l.filter((p) => p.personne && p.personne !== moi)].map((p) => h`<label class="ligne-choix"><input type="checkbox" name="signe:${p.personne}" ${valeur(c, "signe:" + p.personne, p.personne === moi) ? "checked" : ""}><span>${p.nom}${p.quotites && h`<small>${nb(p.quotites)} quotités</small>`}</span></label>`) : h`<p>Vous. Pour nommer les autres, demandez d'abord la liste des participants, plus haut.</p>`}</fieldset>`,
      champ(c, "intitule", "Le point demandé", { defaut: "Révoquer le syndic" }), choixNature(c, "nature", "revocation_syndic"), champ(c, "personne_concernee.nom", "Qui ce point nomme, ou concerne", { defaut: "Bruno Exemple", aide: "Vide si le point ne vise personne." }), autresMembres(c), fichier(c, "Joindre la requête signée", "requete-signee.pdf"), champ(c, "recommande_recu_le", "Recommandé reçu par le syndic le", { type: "date", defaut: "2027-01-15", aide: "Les trente jours partent de ce jour." }))}`;
}

// --- Une assemblée, à chaque étape ---
/** Qui est là maintenant : le dernier mouvement de chaque personne. « Absent » : une correction de l'ouverture a retiré la présence. */
function feuille(a) {
  const m = new Map();
  for (const p of a.presences ?? []) m.set(p.personne, { ...m.get(p.personne), ...p, la: !["depart", "absent", "correction_ouverture"].includes(p.mouvement) });
  return [...m.values()];
}
/** « par_moi » le dit : un copropriétaire peut voter sans tenir la séance (G24). */
const tientSeance = (a) => a.par_moi && peut(VOTER);
const DEMANDEE = { syndic: "à l'initiative du syndic", conseil: "à la demande du conseil de copropriété", president_derniere_assemblee: "par la personne qui a présidé la dernière assemblée", cinquieme_des_quotites: "à la demande de copropriétaires ayant un cinquième des quotités", cosignataire: "par une personne qui a signé la requête", juge: "sur décision d'un juge" };
function uneAssemblee(a = lis(UNE), op = UNE) {
  const tient = op === UNE && tientSeance(a);
  return h`<div class="montre" data-lit="${op}" style="display:grid;gap:24px"><header style="display:grid;gap:6px"><p><a href="${lienVers("assemblee")}">Toutes les assemblées</a></p><h1>Assemblée du ${jour(a.le)}</h1><div class="rang"><p>À ${aHeure(a.le)}, ${a.lieu}.</p>${pastille(a)}</div>${a.lieu_distant && a.etat !== "close" && h`<p class="petit">À distance : ${a.lieu_distant}</p>`}
    <p class="petit doux">${a.demandeur && `${a.etat === "en_preparation" ? "Préparée" : "Convoquée"} ${DEMANDEE[a.demandeur]}. `}${a.par_moi ? "Vous tenez cette assemblée." : `Tenue par ${a.tenue_par.nom}.`}${a.tenue_par_choix ? h` <span data-etat="tenue_par_choix">L'assemblée a choisi cette personne.</span>` : ""}${a.premiere_seance && ` Seconde séance de l'assemblée du ${jour(a.premiere_seance.le)}.`}</p>${a.urgence && h`<div class="note" data-etat="convoquee_en_urgence"><b>Convoquée en urgence, moins de quinze jours avant.</b><p>${a.motif_urgence}</p></div>`}${mentions(a)}${laTrace(a)}</header>
    ${ETAPES[a.etat](a, tient)}</div>`;
}
/** Le geste le plus fréquent de la séance, en haut de l'écran. */
const prochain = (a) => { const p = a.points.find((x) => x.vote_ouvert) ?? a.points.find((x) => x.majorite && !x.vote); return p && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "vote-" + p.rang)}">${p.vote_ouvert ? "Clore le vote du" : "Voter le"} point ${p.rang} : ${p.intitule}</a></div>`; };
/** Pour qui ne tient pas la séance : le point ouvert, tout de suite, puis ce que cette personne peut faire. */
function pointOuvert(a) {
  const p = a.points.find((x) => x.vote_ouvert); if (!p) return null;
  const l = p.je_vote_pour ?? [], recu = l.length > 0 && l.every((x) => x.vote_recu);
  return h`<div class="note" data-etat="vote_ouvert"><b>Le point ${p.rang} est ouvert au vote : ${p.intitule}.</b>${recu ? h`<p>${l.length > 1 ? "Vos votes sont reçus" : "Votre vote est reçu"}.</p>` : role() === "copro" && l.length > 0 && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "vote-" + p.rang)}">Voter avec mon téléphone</a></div>`}${!l.length && sansVoix(a)}</div>`;
}
/** Le serveur ne dit pas pourquoi : l'écran donne les deux choses à vérifier, sans affirmer. */
const sansVoix = (a) => role() !== "copro" ? h`<p>Ce titre ne permet pas de voter. Si vous êtes aussi copropriétaire, <a href="${lienVers("moi")}">entrez sous ce titre</a>, ou dites votre vote à la personne qui tient la séance.</p>` : h`<p data-etat="vote_impossible_ici">Vous ne pouvez pas voter d'ici sur ce point. Votre arrivée n'est peut-être pas notée : demandez-le à ${a.tenue_par.nom}, ou dites votre vote à la personne qui tient la séance.</p>`;
/** Reporter, c'est en préparer une autre : les points suivent, rien n'est envoyé. */
const reporter = () => ranger("reporter", "Reporter cette assemblée", formulaire("reporter", PREPARER, "Reporter l'assemblée", h`<p>Les points passent dans la nouvelle, dans le même ordre. Celle-ci reste lisible, marquée « remplacée ».</p>`, h`<div class="deux">${champ("reporter", "jour", "Nouveau jour", { type: "date", defaut: "2027-04-20" })}${champ("reporter", "heure", "À", { type: "time", defaut: "19:00" })}</div>`, champ("reporter", "lieu", "Lieu", { defaut: "Salle communale" })));
/** Un copropriétaire a convoqué alors qu'un syndic est en fonction : l'assemblée dit qui des deux tient la séance, avant le premier vote (G3). */
function choisirQuiTient(a) {
  const syndic = lis("get_acps_acp").nom_syndic, c = "choisir_tenant"; if (!a.requete || !syndic || a.points.some((p) => p.vote)) return null;
  return h`<section data-etat="${a.tenue_par_choix ? "choix_a_corriger" : "choix_de_qui_tient"}"><h2>Qui tient la séance ?</h2><p>${a.tenue_par_choix ? "Le choix se corrige jusqu'au premier vote." : `L'assemblée choisit : ${a.tenue_par.nom}, qui a convoqué, ou ${syndic}, syndic. Sans choix noté, ${a.tenue_par.nom} la tient.`}</p>
    ${formulaire(c, NOTER, "Noter le choix de l'assemblée", h`<fieldset class="champ" data-champ="personne"><legend>L'assemblée a choisi</legend>${[a.tenue_par.nom, ...(a.tenue_par.nom === syndic ? [] : [syndic])].map((n, i) => h`<label class="ligne-choix"><input type="radio" name="personne" value="${n}" ${valeur(c, "personne", a.tenue_par.nom) === n ? "checked" : ""}><span>${n}</span></label>`)}</fieldset><p class="petit">La personne choisie note les présences et les votes, puis dépose le PV. L'autre ne lit aucun vote.</p>`)}</section>`;
}
const ETAPES = {
  remplacee: (a) => h`<div class="note" data-etat="assemblee_remplacee"><b>Cette assemblée est remplacée.</b><p>Plus rien ne s'y fait. Ses points sont passés dans la nouvelle.</p><a href="${lienVers("assemblee", "une")}">Ouvrir la nouvelle assemblée</a></div><section><h2>Ordre du jour</h2>${ordre(a)}</section>`,
  en_preparation: (a, tient) => h`<section data-etat="ordre_du_jour"><h2>Ordre du jour, en préparation</h2>${ordre(a)}${tient && a.requete && pointsDeLaRequete(a)}${tient && ranger("ajouter_point", a.requete ? "Ajouter un autre point" : "Ajouter un point", formulairePoint("ajouter_point"))}</section>
    ${tient && reporter()}
    ${tient && role() === "syndic" && aInscrire()}
    ${tient ? a.points.length > 0 && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "convoquer")}">Préparer la convocation</a></div>` : h`<p>La convocation n'est pas encore partie.</p>`}`,
  convoquee: (a, tient) => h`${tient && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "ouvrir")}">Ouvrir la séance</a></div>`}<section><h2>Ordre du jour</h2>${ordre(a)}${tient && ranger("ajouter_point", "Ajouter un point après l'envoi", formulairePoint("ajouter_point"))}</section>${convocationPartie(a)}`,
  ouverte: (a, tient) => h`${tient ? prochain(a) : pointOuvert(a)}${tient && a.observations_occupants && observations(a)}${lequorum(a)}${peut(NOTER) && !(a.tenue_par_choix && role() === "syndic") && choisirQuiTient(a)}<section><h2>Les points</h2>${ordre(a, tient)}${!tient && mesVotes(a)}</section>${tient && h`${presencesEnSeance(a)}<section><h2>Finir la séance</h2><p>Le procès-verbal reprend les présences et les votes notés. Il se corrige jusqu'à sa signature.</p>${formulaire("rediger", REDIGER, "Clore et rédiger le PV", proclames(a))}</section>`}`,
  quorum_manque: (a, tient) => h`${votesTombes(a)}${lequorum(a)}${secondeSeance(a)}${tient && h`<div class="boutons"><a class="bouton fort" href="${lienVers("assemblee", "preparer")}">Préparer la seconde séance</a></div>`}<section><h2>Ordre du jour, inchangé</h2>${ordre(a)}</section>`,
  close: (a, tient) => h`${leProcesVerbal(a, tient)}<section><h2>${a.points.some((p) => p.resultat) ? "Ce qui a été décidé" : "Les points"}</h2>${ordre(a, tient && a.proces_verbal?.etat !== "valide")}${!tient && mesVotes(a)}</section>${lequorum(a)}${a.observations_occupants && observations(a)}`,
};
/** Seule la personne qui tient la séance les lit. Le PV transmis, elles n'existent plus, et l'écran n'en dit rien. */
const observations = (a) => h`<section data-etat="observations_a_lire"><h2>À lire à voix haute</h2><p>Observations des occupants : « ${a.observations_occupants} »</p></section>`;
/** Ce que le président a dit en séance peut différer du calcul : le PV porte alors les deux (G9). */
const proclames = (a) => { const l = a.points.filter((p) => p.vote && p.resultat !== "seconde_seance"); return l.length > 0 && h`<details class="ouvrir" data-garde="proclames" ${valeur("rediger", "proclame:" + l[0].identifiant) || etat.scene.ouvre === "proclames" ? "open" : ""}><summary>Le président a proclamé autre chose que le calcul</summary><p class="petit">Laissez « comme le calcul » partout ailleurs.</p>${l.map((p) => champ("rediger", "proclame:" + p.identifiant, `${p.rang}. ${p.intitule}. Calcul : ${MOTS.resultat[p.resultat].toLowerCase()}`, { choix: { "": "Comme le calcul", adopte: "Proclamé adopté", rejete: "Proclamé rejeté" } }))}</details>`; };
const selonLePv = (x) => x.resultat_proclame && h`<span class="petit" data-etat="resultat_proclame">${x.resultat_proclame === "adopte" ? "Adopté" : "Refusé"} selon le PV. Le calcul dit : ${MOTS.resultat[x.resultat].toLowerCase()}.</span>`;
const majorite = (p) => p.majorite ? h`Il faut ${MOTS.majorite[p.majorite]}.` : "Pour information. Ce point ne se vote pas.";
const NOMMER_QUI = ["nomination_syndic", "nomination_conseil", "nomination_commissaire", "mandat_comptable"];
/** Toutes les personnes d'un point, pas la première seule : un vote peut en nommer plusieurs au conseil (M14). */
const quiEstNomme = (p) => p.personne_concernee && h`<p class="petit">${NOMMER_QUI.includes(p.nature) ? "Nomme" : "Concerne"} ${enFil([p.personne_concernee, ...(p.autres_membres ?? [])].map((x) => x.nom))}.</p>`;
const DIT_COMMENT = (envoye) => envoye ? "Envoyé avec un téléphone." : "Noté par la personne qui tient la séance.";
/** Avant le procès-verbal transmis, son propre choix se relit, sans le résultat (G24). */
const monVoteRelu = (p) => p.mon_vote && h`<span data-etat="mon_vote_relu"><b>Vous avez voté : ${MOTS.choixDeVote[p.mon_vote].toLowerCase()}.</b> <span class="petit">${DIT_COMMENT(p.mon_vote_envoye)}</span></span>`;
const mesVotes = (a) => a.points.some((p) => p.mon_vote) && h`<div class="note"><b>Une erreur dans votre vote ?</b><p>Dites-la à ${a.tenue_par.nom}, avant le dépôt du procès-verbal signé. Les résultats se liront avec lui.</p></div>`;
const PASTILLE_DU_VOTE = { adopte: "bon", rejete: "non", seconde_seance: "attente" };
/** Les points. En séance, chacun mène à son vote. */
const versSonVote = (a, p) => a.etat === "ouverte" && role() === "copro" && p.majorite;
const ordre = (a, vote) => h`<ol class="liste">${a.points.map((p) => h`<li data-etat="${p.resultat === "seconde_seance" ? "unanimite_manquee" : ""}"><div class="rang"><b>${p.rang}. ${vote || versSonVote(a, p) ? h`<a href="${lienVers("assemblee", "vote-" + p.rang)}">${p.intitule}</a>` : p.intitule}</b>${p.resultat ? marque(MOTS.resultat[p.resultat], PASTILLE_DU_VOTE[p.resultat]) : p.vote_ouvert ? marque("Ouvert au vote", "bon") : vote && p.majorite ? marque("À voter", "attente") : null}</div>
    <span class="petit">${majorite(p)}${p.article && ` Code civil, article ${p.article}.`}</span>${quiEstNomme(p)}${selonLePv(p)}${mentions(p)}${monVoteRelu(p)}${laTrace(p)}${p.mandat && h`<span class="petit">Mandat du ${jour(p.mandat.debut)}${p.mandat.fin ? " au " + jour(p.mandat.fin) : ""}${p.mandat.remuneration ? ", " + MOTS.remuneration[p.mandat.remuneration].toLowerCase() : ""}.</span>`}${p.proposition && h`<span class="petit">Proposé par un copropriétaire ou le conseil.</span>`}
    ${p.pieces?.length > 0 && lirePiece("la pièce du point " + p.rang)}${p.vote && !vote && ranger("detail:" + p.identifiant, "Voir le vote", resultatDuVote(p))}</li>`)}</ol>`;
/** La loi demande un vote par personne : le serveur avertit, puis obéit. */
const autresMembres = (c) => h`<div class="si-conseil">${champ(c, "autres_membres", "Autres personnes nommées par ce point", { long: true, aide: "Un nom par ligne. La loi demande un vote pour chacune : un point par personne évite l'avertissement." })}</div>`;
function formulairePoint(c, depart = {}) {
  const sans = lis("get_acps_acp").etat_mandat === "absent";
  return formulaire(c, POINT, "Inscrire ce point", champ(c, "intitule", "Intitulé", { defaut: depart.intitule ?? (sans ? "Nommer Claire Exemple syndic" : "Refaire la toiture") }), choixNature(c, "nature", depart.nature ?? (sans ? "nomination_syndic" : "travaux_parties_communes")),
    h`<div class="si-mandat"><p><b>La personne et son mandat</b></p>${champ(c, "personne_concernee.nom", "Nom", { defaut: "Claire Exemple" })}${champ(c, "a_inscrire.adresse", "Adresse postale", { defaut: "Avenue du Parc 2, 1000 Bruxelles", aide: "L'administratrice en a besoin pour la fiche. Les copropriétaires ne la voient pas." })}${champ(c, "a_inscrire.courriel", "Courriel", { type: "email", defaut: "claire@exemple.invalid" })}<div class="deux">${champ(c, "mandat.debut", "Du", { type: "date", defaut: "2027-04-01" })}${champ(c, "mandat.fin", "Au", { type: "date", defaut: "2030-03-31" })}</div>${champ(c, "mandat.remuneration", "Rémunération", { choix: MOTS.remuneration, defaut: "forfait" })}</div>`, autresMembres(c),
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
    <div class="note ${court ? "grave" : ""}"><b>Il reste ${unOuDes(reste, "jour", "jours")} avant l'assemblée.</b><p>${court ? "La loi en demande quinze, sauf urgence. Vous pouvez écrire pourquoi c'est urgent, ou reporter l'assemblée. KoproGo vous avertit, puis envoie si vous continuez." : "La loi en demande quinze au moins : vous êtes dans les temps."}</p></div>
    ${r && !r.envoyee_le ? h`<section><h2>À qui, et comment</h2>${destinataires(r.destinataires)}<div class="boutons"><button type="button" class="bouton" data-faire="piece" data-nom="la convocation, en brouillon">Relire la convocation</button><button type="button" class="bouton" data-faire="piece" data-nom="l'affiche pour les occupants">Relire l'affiche</button></div></section>` : formulaire("apercu", CONVOQUER, "Voir qui la reçoit", h`<p>Rien ne part encore.</p>`)}
    ${formulaire(c, CONVOQUER, "Envoyer la convocation", champ(c, "consultation_documents", "Où consulter les documents", { long: true, defaut: `Dans KoproGo, page Dossier. Sur papier, ${role() === "syndic" ? "chez le syndic, " : ""}sur rendez-vous.` }), court && champ(c, "motif_urgence", "Pourquoi c'est urgent", { long: true, aide: "Tous le liront. Laissez vide si rien ne presse." }), h`<p class="petit">Une fois partie, la convocation ne se modifie plus.</p>`)}
    ${role() !== "syndic" && (peut(LISTE) ? h`<div class="note"><b>Vous voyez les noms, pas les adresses.</b><p>Pour poster un recommandé, demandez la liste des participants.</p></div>${participants(false)}` : h`<div class="note"><b>L'adresse vient après l'envoi.</b><p>Pour chaque recommandé à poster, elle se lira sur la page de l'assemblée, jusqu'à la séance.</p></div>`)}</div>`;
}
/** L'adresse ne se lit que par la personne qui poste, pour ce recommandé, et jusqu'à la séance (M21). */
const adressesARecopier = (d) => d.some((x) => x.adresse) ? h`<div data-etat="adresse_du_recommande" style="display:grid;gap:8px">${d.map((x) => h`<p><b>${x.nom}</b><br>${x.adresse}</p>`)}<p class="petit">Recopiez l'adresse sur l'enveloppe. Elle se lit ici jusqu'à la séance, puis disparaît. ${d.length > 1 ? "Ces personnes voient" : "Cette personne voit"} que vous l'avez lue, et quand.</p></div>` : h`<span>${enFil(d.map((x) => x.nom))}</span>`;
const destinataires = (l) => { const poste = l.filter((d) => d.canal === "recommande"), mail = l.filter((d) => d.canal === "courriel"); return h`<ul class="liste">${mail.length > 0 && h`<li><b>${mail.length === 1 ? "Un courriel part" : `${mail.length} courriels partent`} tout seuls</b><span>${enFil(mail.map((d) => d.nom))}</span></li>`}${poste.length > 0 && h`<li data-etat="convocation_a_poster"><b>${poste.length === 1 ? "Un recommandé est à poster" : `${poste.length} recommandés sont à poster`}</b>${adressesARecopier(poste)}<span class="petit">Pas de courriel, courriel à confirmer, ou pas d'accord pour le courriel.</span></li>`}</ul>`; };
function convocationPartie(a) {
  const k = a.convocation; if (!k) return null;
  return h`<section><h2>La convocation</h2><p>Envoyée le ${jourHeure(k.envoyee_le)}.</p>${k.destinataires && destinataires(k.destinataires)}<div class="boutons"><button type="button" class="bouton" data-faire="piece" data-nom="la convocation">Lire la convocation</button>${k.destinataires && h`<button type="button" class="bouton" data-faire="piece" data-nom="l'affiche pour les occupants">Imprimer l'affiche</button>`}</div>${!k.destinataires && role() === "copro" && h`<p class="petit">Vous préférez le courriel au papier, ou l'inverse ? <a href="${lienVers("moi")}">Changez-le dans votre compte</a>.</p>`}</section>`;
}

// --- Ouvrir la séance : la feuille de présence ---
const ETAT_OUVERTURE = { present: "Sur place", distance: "À distance", represente: "Procuration", absent: "Absence" };
const COULEUR = { present: "var(--marque)", distance: "#2b5f8a", represente: "#6d4700", absent: "#485850", pour: "var(--marque)", contre: "var(--brique)", abstention: "#485850", blanc_ou_nul: "#485850" };
const rangee = (cle, nom, choix, classe = "", qui) => h`<div class="choix seance ${classe}">${Object.entries(choix).map(([k, t]) => h`<label style="--c:${COULEUR[k]}"><input type="radio" name="${nom}" value="${k}" ${qui && h`data-faire="choisirVote" data-nom="${qui}, ${t}"`} ${valeur(cle, nom) === k ? "checked" : ""}>${t}</label>`)}</div>`;
function ouvrir() {
  const a = lis(UNE), c = "ouvrir_seance", l = a.convocation?.destinataires ?? [];
  return h`<div class="montre" data-lit="${UNE}" style="display:grid;gap:20px"><h1>Qui est là ?</h1><p>Touchez une case par personne. Le quorum se calcule une fois, à l'ouverture.</p>
    ${formulaire(c, OUVRIR, "Ouvrir la séance", h`${l.map((d) => h`<fieldset class="votant" id="qui-${d.personne}"><legend><b>${d.nom}</b></legend>${rangee(c, "presence:" + d.personne, ETAT_OUVERTURE, "quatre")}
        <div class="si-procuration">${champ(c, "mandataire:" + d.personne, "Qui a sa procuration", { defaut: "Rita Exemple", aide: "La loi ne permet pas au syndic de voter par procuration. Elle limite une personne à trois procurations, sauf si le total de ses voix reste sous 10 %." })}${fichier(c, "Joindre la procuration", "procuration-signee.pdf", "procuration:" + d.personne)}<div class="champ"><label class="ligne-choix"><input type="checkbox" name="notariee:${d.personne}" ${valeur(c, "notariee:" + d.personne, false) ? "checked" : ""}><span>Procuration faite chez un notaire</span></label></div></div></fieldset>`)}
      <p class="compteur" role="status" data-compte="presence:" data-sur="${l.length}">${compte("presence:", l.length, etat.saisie[c] ?? etat.scene.valeurs?.[c] ?? {})}</p>`,
      h`<h2>Le bureau</h2><p class="petit">L'assemblée les désigne.</p>`, champ(c, "president", "Qui préside", { choix: Object.fromEntries(l.map((d) => [d.personne, d.nom])), defaut: l[1]?.personne, aide: "La loi demande un copropriétaire." }), champ(c, "secretaire", "Qui est secrétaire", { defaut: role() === "syndic" ? "Bruno Exemple" : "Lin Exemple" }), champ(c, "observations_occupants", "Observations des occupants, lues en séance", { long: true, defaut: "Le hall est mal éclairé.", aide: "Écrivez le fait et l'endroit : « Le hall est mal éclairé. » Ne nommez ni l'occupant, ni un voisin. N'écrivez rien sur la santé, une dette ou une plainte." }))}</div>`;
}
/** Le compteur parle de personnes. Les voix, seul le serveur les compte. */
function compte(prefixe, sur, v) {
  const l = Object.entries(v).filter(([k, x]) => k.startsWith(prefixe) && x).map(([, x]) => x), n = (x) => l.filter((y) => y === x).length;
  return prefixe === "presence:" ? `${l.length} sur ${sur} notés. ${n("present")} sur place, ${n("distance")} à distance, ${n("represente")} par procuration.` : `${l.length} sur ${sur} notés. ${n("pour")} pour, ${n("contre")} contre, ${unOuDes(n("abstention"), "abstention", "abstentions")}${n("blanc_ou_nul") ? `, ${n("blanc_ou_nul")} blanc ou nul` : ""}.`;
}
const recompter = (f) => { const p = f?.querySelector("[data-compte]"); if (p) p.textContent = compte(p.dataset.compte, p.dataset.sur, valeursDe(f)); };
document.addEventListener("change", (e) => recompter(e.target.closest("form[data-cle]")));
/** Une ligne déjà notée, ou vidée exprès, reste telle quelle. */
FAIRE.remplir = (b) => { const f = b.closest("form"); for (const g of f.querySelectorAll(".votant")) { const i = g.querySelector(`input[value=${b.dataset.valeur}]`); if (i && !g.dataset.vide && !g.querySelector("input:checked")) i.checked = true; } etat.saisie[f.dataset.cle] = valeursDe(f); recompter(f); };
FAIRE.effacer = (b) => { const f = b.closest("form"); b.closest(".votant").dataset.vide = "1"; for (const i of b.closest(".votant").querySelectorAll("input:checked")) i.checked = false; etat.saisie[f.dataset.cle] = valeursDe(f); recompter(f); };

// --- Le quorum et les présences ---
function lequorum(a) {
  const q = a.quorum; if (!q) return null;
  const l = feuille(a);
  return h`<section data-etat="${q.atteint ? "" : "quorum_manque"}"><h2>${q.atteint ? a.etat === "ouverte" ? "Le quorum est atteint" : "Présences et quorum" : "Le quorum manque"}</h2><div class="resultat">${jauge("Copropriétaires", q.tetes_presentes, q.tetes_total)}${jauge("Quotités", q.quotites_presentes, q.quotites_total)}<p>${q.explication}</p></div>
    ${l.length > 0 && a.etat !== "ouverte" && h`<details class="ouvrir"><summary>Qui était là</summary><ul class="liste">${a.presences.map(ligneMouvement)}</ul></details>`}${a.president && h`<p class="petit">Présidence : ${a.president.nom}. Secrétariat : ${a.secretaire?.nom ?? "à désigner"}.</p>`}</section>`;
}
const jauge = (nom, n, sur) => h`<div><div class="compte-voix"><span>${nom}</span><span>${nb(n)} sur ${nb(sur)}</span></div><div class="urne"><i class="p" style="width:${Math.round(1000 * n / sur) / 10}%"></i></div></div>`;
const MOUVEMENT = { present: "sur place", represente: "par procuration", arrivee: "arrivée", depart: "départ", absent: "retirée de l'ouverture", correction_ouverture: "retirée de l'ouverture" };
const noteAvant = (p) => p.corrections?.map((k) => h`<span class="petit" data-etat="presence_corrigee">Avant : ${MOUVEMENT[k.mouvement]}, ${aHeure(k.a)}. Corrigé par ${k.par.nom} à ${aHeure(k.le)}. Motif : ${k.motif}</span>`);
const ligneMouvement = (p) => h`<li><b>${p.nom}</b><span>${p.mouvement === "present" && p.a_distance ? "à distance" : MOUVEMENT[p.mouvement]}${p.mandataire ? ", à " + p.mandataire.nom : ""}, ${aHeure(p.a)}</span>${p.corrections ? noteAvant(p) : p.motif && h`<span class="petit">Motif : ${p.motif}</span>`}</li>`;
const CORRECTION = { correction_ouverture: "La présence à l'ouverture", correction_arrivee: "L'heure d'une arrivée", correction_depart: "L'heure d'un départ" };
/** Ce que la correction change : le quorum, puis les votes, nommés un par un. */
function effetPresence(r) {
  const votes = (l, un, des) => l.length > 0 && h`<p><b>${unOuDes(l.length, un, des)} :</b></p><ul class="ordre">${l.map((v) => h`<li>${v.rang}. ${v.intitule}</li>`)}</ul>`, avant = r.quorum_avant;
  return h`${avant && avant.atteint !== r.quorum.atteint && h`<p><b>${r.quorum.atteint ? "Le quorum est atteint." : "Le quorum est perdu."}</b> ${r.quorum.explication}</p>`}
    ${votes(r.votes_sans_quorum, "vote sera sans quorum", "votes seront sans quorum")}${votes(r.votes_avec_quorum, "vote a de nouveau le quorum", "votes ont de nouveau le quorum")}${votes(r.votes_recalcules, "vote est recompté", "votes sont recomptés")}
    ${!r.votes_sans_quorum.length && !r.votes_avec_quorum.length && !r.votes_recalcules.length && h`<p>Aucun vote ne change.</p>`}`;
}
/** G17 : l'effet se lit d'abord, la personne confirme ensuite. */
function corrigerPresence(gens) {
  const c = "apercu_presence", k = "corriger_presence", d = etat.apercu, r = etat.recu[NOTER], nom = d && gens.find((p) => p.personne === d.personne)?.nom;
  if (d && r) return h`<div class="note grave" data-etat="presence_apercu"><b>Rien n'est encore corrigé.</b><p>${nom} : ${d.mouvement === "correction_ouverture" ? d.present === "oui" ? "était là à l'ouverture" : "n'était pas là à l'ouverture" : `${d.mouvement === "correction_depart" ? "départ" : "arrivée"} à ${d.a.replace(":", " h ")}, et non à ${d.heure_notee.replace(":", " h ")}`}. Motif : ${d.motif}</p>${effetPresence(r)}</div>
    ${formulaire(k, NOTER, "Confirmer cette correction", h`<p class="petit">Ce qui était noté avant reste lisible, avec le motif.</p>`)}<button type="button" class="lien" data-faire="abandonner">Ne rien corriger</button>`;
  return formulaire(c, NOTER, "Voir ce que ça change", h`<p>Rien n'est corrigé avant votre confirmation.</p>`, champ(c, "mouvement", "Ce qui est mal noté", { choix: CORRECTION }), champ(c, "personne", "Pour qui", { choix: Object.fromEntries(gens.map((p) => [p.personne, p.nom])) }),
    h`<div class="si-ouverture">${champ(c, "present", "À l'ouverture, cette personne", { choix: { non: "n'était pas là", oui: "était là" } })}</div><div class="si-heure"><div class="deux">${champ(c, "heure_notee", "Heure notée", { type: "time", defaut: "20:20" })}${champ(c, "a", "Bonne heure", { type: "time", defaut: "20:05" })}</div></div>`, champ(c, "motif", "Ce qui était faux", { long: true }));
}
FAIRE.abandonner = () => { etat.apercu = null; delete etat.recu[NOTER]; dessine(false, "[data-garde=apercu_presence] summary"); };
function presencesEnSeance(a) {
  const l = feuille(a), la = l.filter((p) => p.la), ids = la.map((p) => p.personne), notes = new Map(l.map((p) => [p.personne, p])), dehors = (a.convocation?.destinataires ?? []).filter((d) => !ids.includes(d.personne)).map((d) => ({ ...d, corrections: notes.get(d.personne)?.corrections }));
  const touche = (geste, p, mot) => h`<form data-cle="${geste}:${p.personne}" data-op="${NOTER}"><input type="hidden" name="mouvement" value="${geste === "partir" ? "depart" : "arrivee"}"><button type="submit" class="bouton" aria-label="${mot} de ${p.nom}">${mot}</button></form>`;
  const refuse = [...l, ...dehors].flatMap((p) => ["partir:", "arriver:"].map((g) => boiteRefus(g + p.personne)));
  return h`<section><h2>Qui est là maintenant</h2><p class="petit">L'heure notée est celle où vous touchez. Un départ change les votes suivants, jamais le quorum.</p>${refuse}${etat.fait?.cle === "corriger_presence" && h`<div class="note"><b>Ce que la correction a changé</b>${effetPresence(etat.recu[NOTER])}</div>`}
    <ul class="liste">${la.map((p) => h`<li><div class="rang"><span><b>${p.nom}</b><br><span class="petit doux">${p.mandataire ? "par " + p.mandataire.nom : p.a_distance ? "à distance" : "sur place"}${p.mouvement === "arrivee" ? ", depuis " + aHeure(p.a) : ""}</span></span>${touche("partir", p, "Départ")}</div>${noteAvant(p)}</li>`)}</ul>
    ${dehors.length > 0 && h`<h3>Pas là</h3><ul class="liste">${dehors.map((p) => h`<li><div class="rang"><b>${p.nom}</b>${touche("arriver", p, "Arrivée")}</div>${noteAvant(p)}</li>`)}</ul>`}
    ${etat.apercu && etat.recu[NOTER] ? h`<h3>Corriger une présence ou une heure</h3>${corrigerPresence([...la, ...dehors])}` : ranger("apercu_presence", "Corriger une présence ou une heure", corrigerPresence([...la, ...dehors]))}</section>`;
}
function votesTombes(a) {
  const l = a.points.filter((p) => p.mentions?.includes("sans_quorum")); if (!l.length) return null;
  return h`<div class="note grave" data-etat="vote_tombe"><b>${unOuDes(l.length, "vote noté", "votes notés")} sans quorum à l'ouverture.</b><p>Les votes déjà notés gardent leur résultat, sans quorum.</p><ul class="ordre">${l.map((p) => h`<li>${p.rang}. ${p.intitule}</li>`)}</ul></div>`;
}

// --- Voter, un point à la fois ---
const SANS_DROIT = { propre_mission: "un prestataire ne vote pas sur sa propre mission.", lot_sans_mandataire: "ce lot est à plusieurs, et personne n'est désigné pour voter.", procuration_au_syndic: "le syndic ne vote pas par procuration." };
const HORS_DU_VOTE = { propre_mission: "on ne vote pas sur sa propre mission.", charge_d_autres_lots: "cette dépense ne concerne pas ses lots.", lot_sans_mandataire: "son lot est à plusieurs, et personne n'est désigné pour voter.", absent_a_ce_moment: "absence à ce moment." };
const CHOIX_DE_VOTE = { pour: "Pour", contre: "Contre", abstention: "S'abstient", blanc_ou_nul: "Blanc ou nul" };
const lignesDeVote = (cle, l) => h`${l.map((x) => h`<fieldset class="votant"><legend><b>${x.nom}</b><span class="petit">${unOuDes(x.voix, "voix", "voix")}, ${enFil(x.lots)}${x.mandataire ? `, par ${x.mandataire.nom}` : ""}</span><button type="button" class="lien effacer" data-faire="effacer" aria-label="Effacer le choix de ${x.nom}">Effacer</button></legend>${rangee(cle, "bulletin:" + x.personne, CHOIX_DE_VOTE, "vote")}</fieldset>`)}
    ${l.length > 0 && h`<p class="compteur" role="status" data-compte="bulletin:" data-sur="${l.length}">${compte("bulletin:", l.length, etat.saisie[cle] ?? etat.scene.valeurs?.[cle.split(":")[0]] ?? {})}</p>`}`;
const horsDuVote = (l) => l.length > 0 && h`<div data-etat="hors_du_vote"><p><b>Ne votent pas sur ce point :</b></p><ul class="ordre">${l.map((x) => h`<li>${x.nom} : ${HORS_DU_VOTE[x.raison]}</li>`)}</ul></div>`;
const remplirLesVides = () => h`<fieldset class="champ"><legend>Mettre les lignes encore vides à :</legend><div class="boutons egaux">${Object.entries({ pour: "Pour", contre: "Contre", abstention: "S'abstient" }).map(([v, nom]) => h`<button type="button" class="bouton" data-faire="remplir" data-valeur="${v}">${nom}</button>`)}</div><p class="petit">Les lignes déjà notées ne changent pas. Une ligne vide ne compte pas. Un vote blanc ou nul non plus.</p></fieldset>`;
const enTeteDuPoint = (a, p) => h`<header style="display:grid;gap:6px"><p><a href="${lienVers("assemblee", "une")}">Retour à la séance</a></p><p class="petit doux">Point ${p.rang} sur ${a.points.length}</p><h1>${p.intitule}</h1><p>${majorite(p)}</p>${quiEstNomme(p)}${p.pieces?.length > 0 && lirePiece("la pièce du point " + p.rang)}</header>`;
function voter(rang) {
  const a = lis(UNE), p = a.points.find((x) => x.rang === rang);
  return h`<div class="montre" data-lit="${UNE}" style="display:grid;gap:18px">${enTeteDuPoint(a, p)}${tientSeance(a) ? noter(a, p) : p.vote ? resultatDuVote(p) : monVote(a, p)}</div>`;
}
/** La personne qui tient la séance : ouvrir aux téléphones, noter les autres, clore. Sans téléphone, elle note tout en un geste. */
function noter(a, p) {
  const suivant = a.points.find((x) => x.rang > p.rang && x.majorite && !x.vote), tous = p.votants ?? [], l = tous.filter((x) => x.peut_voter), recus = tous.filter((x) => x.vote_recu), reste = l.filter((x) => !x.vote_recu), hors = tous.filter((x) => !x.peut_voter && !x.vote_recu);
  const c = "vote:" + p.identifiant, k = "corriger_vote:" + p.identifiant, f = "clore_vote:" + p.identifiant, ferme = a.proces_verbal?.etat === "valide", enCours = p.vote_ouvert || recus.length > 0;
  return h`${etat.coupee && h`<div class="note grave" role="status" data-etat="connexion_coupee"><b>La connexion est coupée.</b><p>On ne sait pas encore si le vote est arrivé. Vos choix restent ici : ne fermez pas la page. À la reprise, l'écran vérifie.</p><div class="boutons"><button type="button" class="bouton fort" data-faire="reprendre">Reprendre</button></div></div>`}
    ${etat.reprise && h`<div class="note" role="status"><b>${p.vote ? "Ce vote était bien arrivé." : "Ce vote n'était pas arrivé."}</b><p>${p.vote ? "Il est compté une seule fois. Rien à refaire." : "Vos choix sont encore là. Envoyez-les."}</p></div>`}
    ${p.vote ? h`${resultatDuVote(p)}${!ferme && ranger(k, "Corriger ce vote", formulaire(k, VOTER, "Noter le vote corrigé", h`<p>Possible jusqu'au PV signé. L'ancien résultat reste inscrit.</p>`, lignesDeVote(k, l), horsDuVote(hors), champ(k, "motif_correction", "Ce qui était faux", { long: true, aide: OUBLI })))}`
      : !p.majorite || ferme ? null
      : enCours ? h`${p.vote_ouvert ? h`<div class="note" data-etat="vote_ouvert"><b>Ce point est ouvert au vote.</b><p>Chacun peut voter avec son téléphone. Vous voyez qui a voté. Le choix se lit une fois le point clos.</p><button type="button" class="bouton" data-faire="relire">Voir qui a voté</button></div>` : h`<div class="note grave" data-etat="telephones_arretes"><b>Plus aucun vote ne part d'un téléphone.</b><p>Ce point ne se rouvre pas. Notez les votes qui manquent, puis continuez.</p></div>`}
        ${formulaire(f, VOTER, "Clore le vote", recus.length > 0 && h`<ul class="liste" data-etat="a_vote">${recus.map((x) => h`<li><div class="rang"><b>${x.nom}</b>${marque("A voté", "bon")}</div></li>`)}</ul>`, reste.length > 0 ? h`<p><b>Pas encore voté.</b> Notez ici le vote de qui n'a pas de téléphone.</p>` : h`<p>Tous les présents ont voté. Rien à noter.</p>`, lignesDeVote(f, reste), horsDuVote(hors), reste.length > 0 && remplirLesVides(), p.vote_ouvert && h`<p class="petit">Dès que vous demandez de clore, les votes des téléphones s'arrêtent, même si un avertissement s'affiche.</p>`)}`
      : h`${ranger("ouvrir_vote:" + p.identifiant, "Faire voter avec les téléphones", formulaire("ouvrir_vote:" + p.identifiant, VOTER, "Ouvrir au vote", h`<p>Les copropriétaires notés présents votent avec leur téléphone, pour eux et pour qui leur a donné procuration. Vous notez les autres, puis vous clôturez.</p>`))}
        ${formulaire(c, VOTER, etat.coupee ? "Envoyer après la reprise" : "Noter ce vote", h`<p><b>Sans téléphone :</b> notez chaque vote, le point se clôt en un geste.</p>`, lignesDeVote(c, l), horsDuVote(hors), remplirLesVides())}`}
    <div class="boutons">${suivant ? h`<a class="bouton ${p.vote || !p.majorite ? "fort" : ""}" href="${lienVers("assemblee", "vote-" + suivant.rang)}">Point suivant : ${suivant.intitule}</a>` : (p.vote || !p.majorite) && h`<a class="bouton fort" href="${lienVers("assemblee", "une")}">Tous les points sont vus</a>`}</div>`;
}
/** Un copropriétaire vote avec son téléphone, pour lui et pour qui lui a donné procuration (G24). Il choisit, relit, puis envoie. */
function monVote(a, p) {
  const c = "envoyer_vote:" + p.identifiant, l = p.je_vote_pour ?? [], recus = l.filter((x) => x.vote_recu), reste = l.filter((x) => !x.vote_recu), relu = etat.relecture, qui = a.tenue_par.nom;
  const pour = (x) => l.length > 1 || x.personne !== lis("get_moi").personne ? x.nom : "Vous";
  const dire = h`<p class="petit">Sans téléphone, ou sans réseau : dites votre vote à la personne qui tient la séance.</p>`;
  if (!p.majorite) return null;
  if (!p.vote_ouvert) return p.mon_vote ? h`<div class="note">${monVoteRelu(p)}</div>${mesVotes(a)}` : h`<div class="note" data-etat="vote_pas_ouvert"><b>Ce point n'est pas ouvert au vote, ou ne l'est plus.</b><p>${qui} l'ouvre, puis le clôt. S'il n'est pas encore clos, vous pouvez aussi dire votre vote à la personne qui tient la séance.</p><button type="button" class="bouton" data-faire="relire">Regarder de nouveau</button></div>`;
  if (!l.length || !peut(VOTER)) return h`<div class="note">${sansVoix(a)}</div>`;
  const envoyer = reste.length > 0 && relu;
  return h`${recus.length > 0 && h`<div class="note" role="status" data-etat="vote_recu"><b>${recus.length > 1 ? "Votes reçus" : "Vote reçu"}.</b>${l.length > 1 && h`<p>Pour ${enFil(recus.map((x) => x.nom))}.</p>`}<p>Un vote reçu ne se change plus d'ici. Une erreur ? Dites-la à ${qui}. Votre choix se relira ici une fois le point clos.</p></div>`}
    ${etat.coupee && envoyer && h`<div class="note grave" role="status" data-etat="connexion_coupee"><b>La connexion est coupée.</b><p>Votre vote n'est pas encore reçu, ou la réponse s'est perdue. Envoyez-le de nouveau : il ne compte qu'une fois.</p></div>`}
    ${envoyer ? h`<h2>Relisez avant d'envoyer</h2>${formulaire(c, VOTER, etat.coupee ? "Envoyer de nouveau" : reste.length > 1 ? "Envoyer ces votes" : "Envoyer mon vote", h`<ul class="liste" data-etat="vote_a_relire">${reste.map((x) => { const v = relu["bulletin:" + x.personne]; return h`<li><div class="rang"><span><b>${pour(x)}</b><br><span class="petit">${x.lots.length > 1 ? "Lots" : "Lot"} ${enFil(x.lots)}</span></span><b>${v ? CHOIX_DU_VOTANT[v] : "Aucun vote envoyé"}</b></div>${v && h`<input type="hidden" name="bulletin:${x.personne}" value="${v}">`}</li>`; })}</ul>`)}${!etat.refus && h`<button type="button" class="lien" data-faire="changerVote">Changer</button>`}`
      : reste.length > 0 && h`<div class="saisie" data-garde="choisir"><p>${EN_CLAIR}</p>${reste.map((x) => h`<fieldset class="votant large"><legend><b>${pour(x)}</b><span class="petit">${x.lots.length > 1 ? "Lots" : "Lot"} ${enFil(x.lots)}${pour(x) === "Vous" || x.personne === lis("get_moi").personne ? "" : ", par procuration"}</span></legend>${rangee(c, "bulletin:" + x.personne, CHOIX_DU_VOTANT, "vote neutre", x.nom)}</fieldset>`)}
        ${etat.choixManque && h`<p class="faux" role="alert" data-etat="choix_manquant">Choisissez d'abord votre vote.</p>`}<button type="button" class="bouton fort" data-faire="relireVote">Relire avant d'envoyer</button><p class="petit">Rien n'est encore envoyé. Après la clôture, la personne qui tient la séance lit votre choix, jusqu'au procès-verbal transmis.</p></div>`}
    ${reste.length > 0 && dire}`;
}
const CHOIX_DU_VOTANT = { pour: "Pour", contre: "Contre", abstention: "Je m'abstiens", blanc_ou_nul: "Blanc ou nul" };
/** Mot pour mot : avant tout choix, la personne sait que son nom peut être écrit (G12). */
const EN_CLAIR = "Si vous votez contre, ou si vous vous abstenez, votre nom sera au procès-verbal.";
FAIRE.choisirVote = () => {};
FAIRE.relireVote = (b) => {
  const v = Object.fromEntries([...b.closest(".saisie").querySelectorAll("input:checked")].map((i) => [i.name, i.value]));
  etat.choixManque = !Object.keys(v).length; etat.relecture = etat.choixManque ? null : v;
  dessine(false, etat.choixManque ? "[data-etat=choix_manquant]" : "form[data-cle^=envoyer_vote]");
};
FAIRE.changerVote = () => { const c = document.querySelector("form[data-cle^=envoyer_vote]").dataset.cle; etat.saisie[c] = etat.relecture; etat.relecture = null; dessine(false, "[data-garde=choisir]"); };
FAIRE.reprendre = () => { etat.coupee = false; etat.reprise = true; Object.assign(etat.lectures, etat.scene.relu); LUS = new Set(); dessine(true); };
function resultatDuVote(p) {
  const v = p.vote, refait = etat.fait?.cle?.startsWith("corriger_vote"), large = (n) => `${v.base_calcul ? Math.min(100, Math.round(1000 * n / v.base_calcul) / 10) : 0}%`;
  return h`<div class="resultat" data-etat="${v.resultat === "seconde_seance" ? "unanimite_manquee" : ""} ${v.plafonnes.length ? "voix_plafonnees" : ""} ${refait ? "vote_corrige" : ""}"><p class="verdict ${v.resultat}">${MOTS.resultat[v.resultat]}</p>
    <div class="compte-voix"><span>${nb(v.pour)} pour</span><span>${nb(v.contre)} contre</span></div><div class="urne-zone"><div class="urne"><i class="p" style="width:${large(v.pour)}"></i><i class="c" style="width:${large(v.contre)}"></i></div></div><p><b>Il fallait ${nb(v.requis)} voix sur ${nb(v.base_calcul)}.</b></p>
    <p>${v.explication}</p>${v.abstentions > 0 && h`<p>${unOuDes(v.abstentions, "voix s'est abstenue", "voix se sont abstenues")} : elles ne comptent pas.</p>`}
    ${v.plafonnes.map((x) => h`<p><b>Voix plafonnées.</b> ${x.nom} a ${nb(x.voix_propres)} voix. ${nb(x.voix_retenues)} comptent : jamais plus que toutes les autres réunies.</p>`)}
    ${v.exclus.length > 0 && h`<p><b>Hors du vote :</b></p><ul class="ordre">${v.exclus.map((x) => { const r = p.votants?.find((y) => y.personne === x.personne)?.raison; return h`<li>${x.nom}${r && ` : ${HORS_DU_VOTE[r]}`}</li>`; })}</ul>`}
    ${v.sans_droit?.length > 0 && h`<div data-etat="voix_sans_droit"><p><b>Notées à part, et pas comptées :</b></p><ul class="ordre">${v.sans_droit.map((x) => h`<li>${x.personne?.nom ?? "Lot " + x.lot}, ${nb(x.voix)} voix : ${SANS_DROIT[x.raison]}</li>`)}</ul>${v.resultat_avec_ces_voix && h`<p>Avec ces voix, le résultat serait : ${MOTS.resultat[v.resultat_avec_ces_voix].toLowerCase()}.</p>`}</div>`}
    ${v.seconde_seance_apres && h`<p>L'unanimité a manqué parce que des copropriétaires étaient absents. La loi prévoit une seconde séance à partir du <b>${jour(v.seconde_seance_apres)}</b>.</p>`}
    ${v.nommes?.length > 0 && h`<p>${v.nommes.map((x) => `${x.nom} : ${MOTS.choixDeVote[x.choix].toLowerCase()}`).join(". ")}.</p>`}${v.mon_vote && h`<p><b>Votre vote : ${MOTS.choixDeVote[v.mon_vote].toLowerCase()}.</b> ${DIT_COMMENT(v.mon_vote_envoye)}</p>`}${laTrace(v)}
    ${v.bulletins && h`<details class="ouvrir"><summary>Relire les votes</summary><ul class="liste">${v.bulletins.map((b) => h`<li><div class="rang"><b>${b.nom}</b><span>${MOTS.choixDeVote[b.choix]}</span></div><span class="petit">${b.envoye_par ? `Envoyé avec un téléphone, reçu à ${aHeure(b.recu_le)}${b.envoye_par.personne !== b.personne ? `, par ${b.envoye_par.nom}` : ""}.` : "Noté par la personne qui tient la séance."}</span></li>`)}</ul></details>`}
    ${p.anciens_resultats?.length > 0 && h`<div data-etat="ancien_resultat"><p><b>Avant la correction</b></p><ul class="liste">${p.anciens_resultats.map((x) => h`<li><span>${MOTS.resultat[x.resultat]} : ${nb(x.pour)} pour, ${nb(x.contre)} contre, ${unOuDes(x.abstentions, "abstention", "abstentions")}.</span><span class="petit">Corrigé par ${x.par.nom} à ${aHeure(x.le)}. Motif : ${x.motif}</span></li>`)}</ul></div>`}</div>`;
}

// --- Le procès-verbal ---
function leProcesVerbal(a, tient) {
  const v = a.proces_verbal, acp = lis("get_acps_acp");
  if (!v) return h`<section><h2>Le procès-verbal</h2>${tient ? formulaire("rediger", REDIGER, "Rédiger le PV", h`<p>Il reprend les présences, les votes et les majorités.</p>`) : h`<p>${(a.mentions ?? []).includes("proces_verbal_hors_de_koprogo") ? "Il a été fait sur papier. Il se lit au dossier." : "Il n'est pas encore rédigé."}</p>`}</section>`;
  const tard = v.etat === "brouillon" && acp.lu_au > v.transmettre_avant_le;
  if (v.etat === "brouillon") return h`<section data-etat="${tient ? "pv_a_signer" : ""} ${tard ? "pv_en_retard" : ""}"><h2>Le procès-verbal${tient ? " est à signer" : ""}</h2>${tard ? h`<div class="note grave"><b>Il est en retard.</b><p>Il devait être transmis avant le ${jour(v.transmettre_avant_le)}, trente jours après l'assemblée.</p></div>` : h`<p>À transmettre à tous avant le <b>${jour(v.transmettre_avant_le)}</b>.</p>`}
    ${tient ? h`<ol class="ordre pas-a-pas"><li><button type="button" class="lien" data-faire="piece" data-nom="le procès-verbal, à signer">Relire et imprimer le PV</button></li><li>Le lire en fin de séance, puis le faire signer par ${a.president?.nom ?? "la présidence"}, ${a.secretaire?.nom ?? "le secrétariat"} et les copropriétaires encore là.</li><li>Déposer ici le PV signé. Il part alors à tous.</li></ol>${formulaire("signer", SIGNER, "Déposer et transmettre", fichier("signer", "Joindre le PV signé", "pv-signe.pdf"), h`<p class="petit">Après ce dépôt, plus rien ne se corrige, et les votes notés un par un ne se lisent plus.</p>`)}` : h`<p>Il attend les signatures.</p>${peut(SIGNER) && role() === "syndic" && ranger("signer_a_la_place", "Déposer ce PV à la place de " + a.tenue_par.nom, formulaire("signer_a_la_place", SIGNER, "Déposer et transmettre", h`<p>${a.tenue_par.nom} a tenu cette séance. Vous déposez le PV signé, et rien d'autre : les votes notés ne vous sont pas ouverts.</p>`, champ("signer_a_la_place", "document", "Repère imprimé sur le PV", { defaut: "PV-2027-03-12-7F3A", aide: "Recopiez-le tel quel." }), fichier("signer_a_la_place", "Joindre le PV signé", "pv-signe.pdf")))}`}</section>`;
  return h`<section><h2>Le procès-verbal est transmis</h2>${v.transmis_le && h`<p>Transmis à tous le ${jour(v.transmis_le)}.${a.bulletins_fermes && a.par_moi && " Les votes notés un par un ne se lisent plus."}</p>`}${lirePiece("le procès-verbal signé")}${laTrace(v)}${v.a_poster?.length > 0 && h`<div class="note"><b>À remettre sur papier : ${enFil(v.a_poster.map((x) => x.nom))}.</b><p>Le courriel ne ${v.a_poster.length > 1 ? "leur" : "lui"} convient pas, ou n'est pas encore confirmé.</p></div>`}
    ${v.titres_a_confirmer?.length > 0 && h`<p>${v.titres_a_confirmer.length > 1 ? "Des titres sont préparés" : "Un titre est préparé"}. L'administratrice le confirme. <a href="${lienVers("titres")}">Voir qui peut agir</a></p>`}${titresNonPrepares(etat.recu[SIGNER]?.titres_non_prepares ?? [])}</section>`;
}
/** Une personne effacée depuis le vote : le PV vaut, son titre n'est pas préparé (T10). Seule la réponse à la signature le dit. */
const titresNonPrepares = (l) => l.length > 0 && h`<div class="note" data-etat="titre_non_prepare"><b>${l.length > 1 ? "Des titres ne sont pas préparés." : "Un titre n'est pas préparé."}</b><ul>${l.map((x) => h`<li>${MOTS.titre[x.nature]} : ${x.nom}</li>`)}</ul>
  <p>La fiche de la personne, ou de qui la représente, est effacée depuis le vote. Le PV est signé et valable, ses décisions aussi.</p>${l.some((x) => x.nature === "syndic") && h`<p>L'ACP garde son syndic en place, ou reste sans syndic.</p>`}
  <p>Si la personne revient, l'administratrice l'inscrit de nouveau : elle aura une fiche neuve. Notez ces noms, cette page ne les remontrera pas.</p></div>`;

// --- Le registre des décisions et les jugements ---
function registre() {
  const l = liste("get_acps_acp_decisions"), lu = lis("get_acps_acp").lu_au;
  return h`<div class="montre" data-lit="get_acps_acp_decisions" style="display:grid;gap:14px"><h1>Les décisions</h1><p>Ce que l'assemblée a décidé, et jusqu'à quand cela se conteste en justice.</p>${l.length ? l.map((d) => uneDecision(d, lu)) : vide("Aucune décision.", "Elles s'inscrivent quand le procès-verbal signé est déposé.", "aucune_decision")}</div>${laPreuve()}`;
}
function uneDecision(d, lu) {
  const c = "juger:" + d.identifiant, tombe = d.etat !== "valide";
  return h`<article class="carte ${tombe ? "close" : ""}" data-etat="${tombe ? "decision_annulee" : ""}"><div class="rang"><h2>${d.intitule}</h2>${marque(tombe ? MOTS.etatDecision[d.etat] : MOTS.resultat[d.resultat], tombe ? "non" : PASTILLE_DU_VOTE[d.resultat])}</div><p>Assemblée du ${jour(d.le)}, point ${d.rang}.</p>${selonLePv(d)}${mentions(d)}
    ${tombe ? h`<p>${d.etat === "annulee" ? "Un jugement l'a annulée : elle ne vaut plus." : "Un jugement l'a changée. Le texte du jugement fait foi."} Elle reste lisible ici.</p>` : h`<p>${lu > d.recours_jusqu_au ? "Le délai pour la contester en justice est passé depuis le" : "Se conteste en justice jusqu'au"} ${jour(d.recours_jusqu_au)}.</p>`}
    ${d.piece && lirePiece(tombe ? "le jugement" : "le procès-verbal signé")}${!tombe && peut(JUGER) && gerer(d.identifiant, ranger(c, "Inscrire un jugement", formulaire(c, JUGER, "Inscrire ce jugement", champ(c, "effet", "Le jugement", { choix: { annule: "annule la décision", reforme: "change la décision" } }), ...champsJugement(c))))}</article>`;
}
const champsJugement = (c, texte = "La décision est annulée.") => [champ(c, "le", "Date du jugement", { type: "date", defaut: "2027-09-08" }), champ(c, "texte", "Ce qu'il décide", { long: true, defaut: texte, aide: "Recopiez le dispositif. Ne nommez personne." }), fichier(c, "Joindre le jugement", "jugement.pdf")];
ADMIN.jugement = () => {
  const c = "juger_sans_lire";
  return h`<h1>Inscrire un jugement</h1><p>Vous n'avez pas accès aux décisions. Recopiez ce que dit le jugement : la date de l'assemblée et le numéro du point, ou le numéro de rôle.</p>${formulaire(c, JUGER, "Inscrire ce jugement",
    effetDuJugement(c), h`<div class="si-effet"><div class="deux">${champ(c, "vise.assemblee_le", "Assemblée du", { type: "date", defaut: "2027-03-12" })}${champ(c, "vise.rang", "Point", { type: "number", defaut: 6 })}</div></div>`, champ(c, "numero_de_role", "Action en justice, numéro de rôle", { aide: "Vide si le jugement ne termine aucune action." }), issueDuLitige(c, true), ...champsJugement(c))}<a href="${lienVers("administration", "acp")}">Revenir à l'ACP</a>`;
};

// --- Donner son accord : un jugement, ou la correction d'un litige jugé ---
const DEMANDE_DE = { demandeur: "faite par l'ACP", defendeur: "faite par l'autre partie" }, EFFET_DIT = { annule: "annule la décision", reforme: "change la décision", decide: "décide à la place de l'assemblée" };
const RESSEMBLE = { autre_personne: "La partie adverse porte un nom proche de celui d'un participant. Réponse gardée : c'est une autre personne.", non_precise: "La partie adverse porte un nom proche de celui d'un participant. Personne n'a dit si c'est lui." };
const cePoint = (d) => `assemblée du ${jour(d.assemblee_le)}, point ${d.rang}`;
const ditDuJugement = (j) => h`<dl class="faits">${fait("Numéro de rôle", j.numero_de_role ?? "aucun")}${fait("Jour du jugement", jour(j.le))}${fait("Ce qu'il décide", j.texte)}${fait("Demande de départ", DEMANDE_DE[j.role])}${j.issue && fait("Ce qu'elle devient", DEPART[j.issue])}${j.decision && fait("Décision visée", cePoint(j.decision))}${j.effet && fait("Son effet", EFFET_DIT[j.effet])}</dl>`;
function accords(a) {
  const juges = a.jugements_a_confirmer ?? [], litiges = a.litiges_a_confirmer ?? []; if (!juges.length && !litiges.length) return null;
  return h`<section data-lit="get_acps_acp"><h2>Jugements et litiges à confirmer</h2>${juges.map((j) => h`<article class="carte travail" data-etat="jugement_a_confirmer ${j.corrige ? "jugement_corrige" : ""}"><h3>${j.corrige ? "Un jugement corrigé" : "Un jugement"}</h3>
      ${j.inscrit_par_une_personne_liee && h`<p data-etat="personne_liee"><b>Ce jugement est inscrit par une personne liée au procès.</b></p>`}${j.nom_ressemblant && h`<p>${RESSEMBLE[j.nom_ressemblant]}</p>`}${ditDuJugement(j)}
      ${j.corrige && h`<h4>Ce qui était inscrit</h4>${ditDuJugement(j.corrige)}`}<dl class="faits">${fait("Inscrit le", jourHeure(j.inscrit_le))}${lAttente(j)}</dl>
      <p>Lisez d'abord le jugement. Chaque lecture laisse une trace.</p>${lirePiece("le jugement")}${formulaire("accord_jugement:" + j.identifiant, JUGER, "Donner mon accord", h`<p class="petit">D'ici là, il ne change rien.</p>`)}</article>`)}
    ${litiges.map((x) => h`<article class="carte travail" data-etat="litige_a_confirmer"><h3>Un litige corrigé</h3><p>Ce litige est déjà jugé. Voici ce qui change, et rien d'autre.</p>${avantApres(x)}
      ${[["charges_ajoutees", "Frais ajoutés"], ["charges_retirees", "Frais retirés"]].map(([k, nom]) => x[k]?.length > 0 && h`<p><b>${nom}</b></p><ul class="ordre">${x[k].map((c) => h`<li>${c.texte}, ${jour(c.le)}</li>`)}</ul>`)}${x.montant_change && h`<p>Le montant demandé change. Il ne se lit pas ici.</p>`}${x.piece_changee && h`<p>La correction cite une autre pièce. Elle ne s'ouvre pas ici.</p>`}
      <dl class="faits">${fait("Inscrite le", jourHeure(x.inscrit_le))}${lAttente(x)}</dl>${formulaire("accord_litige:" + x.identifiant, JUGER, "Donner mon accord", h`<p class="petit">D'ici là, l'ancienne version vaut.</p>`)}</article>`)}</section>`;
}
const NOM_DU_CHAMP = { role: "Demande de départ", partie_adverse: "Partie adverse", numero_de_role: "Numéro de rôle", objet: "Objet", decisions_attaquees: "Décisions attaquées", litige_d_avant: "Premier procès" };
function avantApres(x) {
  const dit = (k, v) => v == null ? "rien" : k === "role" ? DEMANDE_DE[v] : k === "decisions_attaquees" ? enFil(v.map(cePoint)) : v, cles = Object.keys(NOM_DU_CHAMP).filter((k) => k in x.avant || k in x.apres), ressemble = x.apres.nom_ressemblant ?? x.avant.nom_ressemblant;
  return h`${cles.map((k) => h`<h4>${NOM_DU_CHAMP[k]}</h4><dl class="faits">${fait("Avant", dit(k, x.avant[k]))}${fait("Après", dit(k, x.apres[k]))}</dl>`)}${ressemble && h`<p>${RESSEMBLE[ressemble]}</p>`}`;
}
/** Garder des votes pour un recours : une administratrice le fait, sans en lire aucun (G17). */
function retenues(a) {
  const c = "retenir_votes", l = a.retenues_des_votes ?? [];
  return h`<section data-etat="${l.length ? "votes_retenus_admin" : ""}"><h2>Votes gardés pour un recours</h2>${l.length ? h`<ul class="liste">${l.map((r) => h`<li><b>Assemblée du ${jour(r.assemblee_le)}${r.assemblee_prevue_a && `, à ${aHeure(r.assemblee_prevue_a)}`}</b><span>Gardés jusqu'au ${jour(r.dernier_jour)}. Se renouvelle à partir du ${jour(r.renouvelable_des)}, avec une pièce neuve.</span></li>`)}</ul>` : h`<p>Aucune retenue en cours.</p>`}
    ${ranger(c, l.length ? "Garder ou renouveler" : "Garder les votes d'une assemblée", formulaire(c, DEPOSER, "Garder ces votes", h`<p>Une décision est attaquée en justice, et le syndic n'a rien inscrit ? Joignez la pièce du recours : les votes notés sont gardés six mois de plus. Vous n'en lisez aucun.</p>`, champ(c, "assemblee_le", "Jour de l'assemblée", { type: "date", defaut: "2027-03-12" }), fichier(c, "Joindre la pièce du recours", "citation.pdf"), h`<p class="petit">Vous seule lirez cette pièce.</p>`))}</section>`;
}
const reponsesSurUnPv = (l, moi) => l?.length > 0 && h`<section data-etat="reponses_sur_un_pv"><h2>${moi ? "Vos réponses sur un procès-verbal" : "Réponses sur un procès-verbal sans jour"}</h2><ul class="liste">${l.map((r) => h`<li><b>« Est-ce le procès-verbal de cette assemblée ? » ${r.reponse === "oui" ? "Oui" : "Non, aucune"}</b><span>${r.reponse === "oui" ? "Assemblée désignée" : r.assemblees_montrees.length > 1 ? "Assemblées montrées" : "Assemblée montrée"} : ${enFil(r.assemblees_montrees.map(jourHeure))}.</span><span class="petit">${moi ? "" : r.personne.nom + ", "}${jourHeure(r.le)}</span></li>`)}</ul></section>`;

// --- Les actions en justice, dans le dossier ---
const LITIGER = "post_acps_acp_litiges", RETENIR = "Si ce litige prend fin ou ne vise plus une assemblée, il ne retient ses votes notés qu'un mois de plus.";
const SORTE = { desistement: "Désistement", accord: "Accord" }, DEPART = { fondee: "fondée", partiellement_fondee: "fondée en partie", non_fondee: "non fondée", sans_changement: "Ce jugement ne change rien à la demande de départ." };
const jourDeLAssemblee = (id) => { const x = peut("get_acps_acp_assemblees") && assemblees().find((y) => y.identifiant === id); return x ? `Assemblée du ${jour(x.le)}` : "Une assemblée visée"; };
const litigeDe = (id) => liste(LITIGES).find((x) => x.identifiant === id);
function lesActions() {
  if (!peut(LITIGES)) return null;
  const l = liste(LITIGES);
  return h`<section data-lit="${LITIGES}"><h2>Actions en justice</h2>${l.length ? l.map(carteLitige) : h`<p>Aucune action en justice n'est inscrite.</p>`}
      ${peut(LITIGER) && ranger("inscrire_litige", "Inscrire une action en justice", formulaireLitige("inscrire_litige"))}</section>`;
}
/** Un litige, tel que le serveur le rend à ce lecteur. L'écran ne dit jamais qu'une pièce, une charge ou une trace manque : la partie adverse et les autres lisent la même page (C15). */
function carteLitige(x) {
  const id = x.identifiant, remplace = x.etat === "remplace", fini = !remplace && x.issue !== "en_cours", juge = x.jugements?.some((j) => j.etat === "en_vigueur"), fin = x.fins?.find((f) => f.etat === "en_vigueur"), tous = liste(LITIGES), corrige = tous.find((y) => y.remplace_par === id);
  const vers = (autre, mot) => autre && h`<p>${mot} <button type="button" class="lien" data-faire="allerLitige" data-litige="${autre.identifiant}">${autre.objet}${autre.numero_de_role ? `, rôle ${autre.numero_de_role}` : ""}</button></p>`;
  const decisions = x.decisions_attaquees && peut("get_acps_acp_decisions") ? liste("get_acps_acp_decisions").filter((d) => x.decisions_attaquees.includes(d.identifiant)) : [], frais = x.charges && peut(CHARGES) ? liste(CHARGES).filter((c) => x.charges.includes(c.identifiant)) : [];
  return h`<article class="carte ${remplace || fini ? "close" : ""}" id="litige-${id}" tabindex="-1" data-etat="${remplace ? "litige_remplace" : fini ? "litige_termine" : ""} ${x.litige_d_avant ? "recours" : ""}"><div class="rang"><h3>${x.objet}</h3>${remplace ? marque("Remplacé") : x.correction_en_attente || x.jugement_en_attente ? marque("À confirmer", "attente") : marque(MOTS.issue[x.issue], fini ? "" : "attente")}</div>
      <dl class="faits">${fait("Demande de départ", x.role === "demandeur" ? "faite par l'ACP" : "faite par l'autre partie")}${fait("Partie adverse", x.partie_adverse?.nom)}${decisions.length > 0 && fait("Décision attaquée", enFil(decisions.map((d) => `${d.intitule}, le ${jour(d.le)}`)))}${x.montant_centimes > 0 && fait("Montant", euros(x.montant_centimes))}${fait("Numéro de rôle", x.numero_de_role)}${frais.length > 0 && fait("Frais du procès", enFil(frais.map((c) => `${c.libelle}, ${euros(c.centimes)}`)))}</dl>
      ${x.jugement_en_attente && h`<p class="note" data-etat="jugement_en_attente">Un jugement attend l'accord d'un administrateur.</p>`}${x.correction_en_attente && h`<p class="note" data-etat="correction_en_attente">Une correction de ce litige attend l'accord d'un administrateur.</p>`}
      ${x.votes_retenus?.length > 0 && h`<div data-etat="votes_retenus"><p><b>Votes gardés pour ce litige</b></p><ul class="ordre">${x.votes_retenus.map((v) => h`<li>${jourDeLAssemblee(v.assemblee)} : ${v.en_cours ? "en cours" : `jusqu'au ${jour(v.dernier_jour)}`}.</li>`)}</ul><p class="petit">Le terme ordinaire vaut s'il est plus tard.</p></div>`}
      ${remplace && vers(litigeDe(x.remplace_par), "Mal inscrit. Remplacé par")}${vers(corrige, "Il remplace")}${x.litige_d_avant && vers(litigeDe(x.litige_d_avant), "Il poursuit")}
      ${x.fins?.map((f) => h`<div class="acte" data-etat="${f.etat === "en_vigueur" ? "fin_sans_jugement" : "fin_corrigee"}"><p><b>${SORTE[f.sorte]} du ${jour(f.le)}.</b> ${f.etat === "annule" ? `Annulé le ${jour(f.annule_le)} : c'était une erreur.` : f.etat === "remplace" ? "Remplacé par un autre acte." : ""}</p>${mentions(f)}${laTrace(f)}</div>`)}
      ${x.jugements?.map((j) => h`<div class="acte"><p><b>Jugement du ${jour(j.le)}.</b> ${j.etat === "remplace" ? "Remplacé par un autre jugement. " : ""}${j.issue === "sans_changement" ? DEPART.sans_changement : `Demande de départ : ${DEPART[j.issue]}.`}</p></div>`)}
      ${x.pieces?.length > 0 && lirePiece("les pièces de l'action")}${mentions(x)}${laTrace(x)}<p class="petit">${AVOCAT}</p>
      ${!remplace && gerer(id, !fini && peut(JUGER) && ranger("juger_litige:" + id, "Inscrire le jugement", formulaireJugement("juger_litige:" + id, x)),
        !fini && peut(LITIGER) && ranger("finir_litige:" + id, "Terminer sans jugement", formulaireFin("finir_litige:" + id)),
        fin && !juge && peut(LITIGER) && [ranger("corriger_fin:" + id, "Corriger cette fin", formulaireFin("corriger_fin:" + id, fin)), ranger("annuler_fin:" + id, "Annuler cette fin", formulaire("annuler_fin:" + id, LITIGER, "Annuler cette fin", h`<p>Elle était une erreur : l'action est de nouveau en cours. La fin annulée reste lisible.</p>`))],
        juge && peut(JUGER) && ranger("corriger_jugement:" + id, "Corriger ce jugement", formulaireJugement("corriger_jugement:" + id, x)),
        peut(LITIGER) && ranger("corriger_litige:" + id, "Corriger cette action", formulaireLitige("corriger_litige:" + id, x)))}</article>`;
}
FAIRE.allerLitige = (b) => { const c = document.getElementById("litige-" + b.dataset.litige); c.focus({ preventScroll: true }); c.scrollIntoView({ block: "center" }); };
/** Inscrire, suivre un recours, ou corriger : la même demande, tout le litige à relire. */
function formulaireLitige(c, x) {
  const avant = liste(LITIGES).filter((y) => y.etat === "en_vigueur" && y !== x), noms = Object.fromEntries((peut(LOTS_OP) ? liste(LOTS_OP) : []).flatMap((l) => l.titulaires.map((t) => [t.personne, t.nom]))), adverse = x?.partie_adverse;
  const decisions = peut("get_acps_acp_decisions") ? liste("get_acps_acp_decisions") : [], charges = peut(CHARGES) ? liste(CHARGES).filter((y) => ["valide", "payee"].includes(y.etat) && y.centimes > 0) : [], nomme = (l) => Object.fromEntries(l.map((y) => [y.identifiant, `${y.libelle}, ${euros(y.centimes)}`]));
  return formulaire(c, LITIGER, x ? "Inscrire l'action corrigée" : "Inscrire cette action",
    x ? h`<p>Relisez tout. L'ancienne action reste lisible, et seule la nouvelle a un effet.</p>${x.issue !== "en_cours" && h`<p><b>Cette action est déjà jugée.</b> Une administratrice lira la correction et donnera son accord. D'ici là, l'ancienne version vaut.</p>`}${x.issue === "en_cours" && h`<p>${RETENIR}</p>`}` : h`<p>Tous les copropriétaires seront prévenus.</p>`,
    !x && avant.length > 0 && champ(c, "litige_d_avant", "Est-ce un recours ?", { choix: { "": "Non, un premier procès", ...Object.fromEntries(avant.map((y) => [y.identifiant, `Oui, après « ${y.objet} »`])) }, aide: "Appel, opposition ou cassation. La demande de départ reste celle du premier procès." }),
    x?.litige_d_avant ? null : h`<div class="si-depart">${champ(c, "role", "Qui a fait la demande de départ ?", { choix: { demandeur: "L'ACP", defendeur: "L'autre partie" }, defaut: x?.role ?? "demandeur" })}</div>`,
    champ(c, "partie_adverse.personne", "Partie adverse", { choix: { "": "Une personne d'ailleurs", ...noms }, defaut: adverse?.personne ?? "", aide: "Un copropriétaire se choisit ici : les pièces de cette action lui sont alors fermées." }),
    h`<div class="si-ailleurs">${champ(c, "partie_adverse.nom", "Son nom", { defaut: adverse && !adverse.personne ? adverse.nom : x ? "" : "Entreprise Exemple" })}</div>`,
    champ(c, "objet", "Objet", { defaut: x?.objet ?? "Malfaçon en toiture", aide: "Des mots neutres : tous le liront." }), champ(c, "montant_centimes", "Montant, en euros", { defaut: x ? euros(x.montant_centimes).replace(" €", "") : "15 000,00" }), champ(c, "numero_de_role", "Numéro de rôle", { defaut: x?.numero_de_role ?? "27/1234/A", aide: "Le numéro donné par le tribunal." }),
    cases(c, "decisions_attaquees", "Décisions que cette action attaque", Object.fromEntries(decisions.map((d) => [d.identifiant, `${d.intitule}, le ${jour(d.le)}`])), "Une assemblée qui n'est pas citée ici ne garde pas ses votes notés plus longtemps."),
    cases(c, "charges", x ? "Frais du procès à ajouter" : "Factures déjà validées, frais de ce procès", nomme(charges.filter((y) => !x?.charges?.includes(y.identifiant))), "La facture ne change pas. Seules ses parts suivent l'issue du procès."),
    x?.charges && cases(c, "charges_retirees", "Frais à retirer de cette action", nomme(charges.filter((y) => x.charges.includes(y.identifiant)))), fichier(c, "Joindre la citation", "citation.pdf"));
}
const formulaireFin = (c, f) => formulaire(c, LITIGER, f ? "Inscrire la bonne fin" : "Inscrire cette fin", h`<p>${f ? "L'ancienne fin reste lisible." : "Le procès s'arrête sans jugement. Aucune part ne change, et rien ne s'annonce."}</p>${!f && h`<p>${RETENIR}</p>`}`,
  champ(c, "sorte", "Comment", { choix: SORTE, defaut: f?.sorte }), champ(c, "le", "Le", { type: "date", defaut: f?.le ?? "2027-11-03" }), fichier(c, "Joindre l'acte", "desistement.pdf"));
/** L'issue et l'effet sur la décision se disent à part (C15). */
const issueDuLitige = (c, libre) => champ(c, "issue", "Ce que devient la demande de départ", { choix: { ...(libre ? { "": "Ce jugement ne termine aucune action" } : {}), fondee: "Fondée", partiellement_fondee: "Fondée en partie", non_fondee: "Non fondée", sans_changement: DEPART.sans_changement }, aide: "Répondez pour la demande de départ, celle du premier procès, et non pour l'appel." });
const effetDuJugement = (c) => champ(c, "effet", "Une décision de l'assemblée", { choix: { "": "Le jugement n'en change aucune", annule: "Il l'annule", reforme: "Il la change", decide: "Il décide à sa place" } });
function formulaireJugement(c, x) {
  const l = peut("get_acps_acp_decisions") ? liste("get_acps_acp_decisions") : [];
  return formulaire(c, JUGER, "Inscrire ce jugement", h`<p class="petit">Demande de départ : faite par ${x.role === "demandeur" ? "l'ACP" : "l'autre partie"}.</p>`, issueDuLitige(c), effetDuJugement(c), l.length > 0 && h`<div class="si-effet">${champ(c, "decision", "Laquelle", { choix: Object.fromEntries(l.map((d) => [d.identifiant, `${d.intitule}, le ${jour(d.le)}`])) })}</div>`, ...champsJugement(c, "La demande est accueillie en partie."));
}

// --- Mon compte : recevoir par courriel ---
function accordCourriel(m) {
  const t = m.titres.find((x) => x.nature === "coproprietaire" && x.etat === "en_cours"); if (!t || role() !== "copro" || !dessous("get_acps_acp").droits?.includes("put_acps_acp_accord_courriel")) return null;
  const k = "accord", r = t.accord_courriel, oui = r?.accepte;
  return h`<section><h2>Recevoir les convocations de cette ACP</h2><div data-etat="${oui ? "accord_donne" : r ? "accord_retire" : "accord_absent"}">${oui ? h`<p><b>Elles arrivent par courriel</b>, selon votre accord du ${jour(r.depuis_le)}.</p>${mentions(r)}${r.piece && lirePiece("l'accord signé")}${laTrace(r)}` : h`<p><b>Elles arrivent par recommandé, sur papier.</b> ${r ? `Vous avez retiré votre accord le ${jour(r.depuis_le)}.` : "Pour le courriel, il faut votre accord écrit."}</p>`}</div>
    ${formulaire(k, "put_acps_acp_accord_courriel", oui ? "Revenir au papier" : "Accepter le courriel", h`<input type="hidden" name="accepte" value="${oui ? "non" : "oui"}">`, oui ? h`<p class="petit">Aucune pièce n'est demandée. Vous pourrez changer d'avis.</p>` : fichier(k, "Joindre l'accord signé", "accord-courriel.pdf"))}</section>`;
}

Object.assign(PAGES, { assemblee, registre });
const ATTEND_ACCORD = "C'est inscrit, et à confirmer. Une administratrice doit donner son accord. D'ici là, rien ne change.";
Object.assign(GESTES, {
  accord: { fait: (r) => r.accepte ? "C'est noté : vos convocations viendront par courriel." : "C'est noté : tout viendra sur papier." },
  proposer: { fait: (r) => r.inscrite_a === "prochaine_assemblee" ? "Votre proposition est reçue. Elle ira à la prochaine assemblée." : "Votre proposition est reçue. Elle ira à l'assemblée suivante.", vers: ["assemblee"] },
  requete: { fait: (r) => r.convoquer_avant_le ? `La requête est déposée. Le syndic convoque avant le ${jour(r.convoquer_avant_le)}.` : "La requête est déposée, sous le seuil. Le syndic la reçoit.", vers: ["assemblee"] },
  preparer_ag: { fait: "L'assemblée est préparée. Personne n'est encore convoqué.", vers: ["assemblee", "une"] },
  ajouter_point: { fait: (r) => `Point ${r.rang} inscrit : ${r.intitule}.` },
  reprendre_point: { fait: "La proposition est inscrite à l'ordre du jour." },
  point_requete: { fait: "Le point de la requête est inscrit." },
  apercu: { rend: "200", fait: "Voici qui la recevra. Rien n'est encore parti." },
  convoquer: { rend: "201", fait: "La convocation est partie. Elle ne se modifie plus.", vers: ["assemblee", "une"] },
  ouvrir_seance: { fait: (r) => r.atteint ? "La séance est ouverte." : "Le quorum manque. La séance ne peut rien décider.", mauvais: (r) => !r.atteint, vers: ["assemblee", "une"] },
  partir: { fait: "Le départ est noté." }, arriver: { fait: "L'arrivée est notée." }, apercu_presence: { rend: "200", vise: "[data-etat=presence_apercu]", avant: (v) => { etat.apercu = v; }, fait: "Voici ce que cette correction changerait. Rien n'est encore inscrit." },
  corriger_presence: { avant: () => { etat.apercu = null; }, fait: (r) => r.quorum.atteint ? "La présence est corrigée. Le quorum tient." : "La présence est corrigée. Le quorum est perdu.", mauvais: (r) => !r.quorum.atteint },
  ouvrir_vote: { rend: "200/vote_ouvert", fait: "Le point est ouvert au vote. Les téléphones peuvent voter." },
  envoyer_vote: { rend: "200/vote_recu", avant: () => { etat.coupee = false; etat.relecture = null; }, fait: (r) => (r.je_vote_pour?.length ?? 1) > 1 ? "Vos votes sont reçus." : "Votre vote est reçu." },
  clore_vote: { rend: "201/toiture", fait: (r) => `Le vote est clos : ${MOTS.resultat[r.resultat].toLowerCase()}.` },
  vote: { rend: "201/toiture", fait: (r) => `Le vote est noté : ${MOTS.resultat[r.resultat].toLowerCase()}.` }, corriger_vote: { rend: "201/toiture", fait: "Le vote est corrigé. L'ancien résultat reste inscrit." },
  rediger: { fait: "Le procès-verbal est rédigé. Il reste à le signer.", vers: ["assemblee", "une"] },
  signer: { fait: "Le procès-verbal signé est déposé. Il est transmis.", vers: ["assemblee", "une"] },
  juger: { fait: "Le jugement est inscrit. L'ACP est prévenue." }, juger_sans_lire: { fait: "Le jugement est inscrit. L'ACP est prévenue." }, juger_litige: { fait: (r) => r.etat === "a_confirmer" ? ATTEND_ACCORD : "Le jugement est inscrit. L'action est terminée." },
  corriger_jugement: { rend: "201/en_attente", fait: ATTEND_ACCORD }, accord_jugement: { rend: "201/accord", fait: "Votre accord est donné. Le jugement vaut dès maintenant." }, accord_litige: { rend: "201/accord_a_une_correction", fait: "Votre accord est donné. La correction vaut dès maintenant." },
  choisir_tenant: { rend: "201/choix", fait: (r) => `C'est noté : ${r.tenue_par.nom} tient la séance.` }, reporter: { fait: "L'assemblée est reportée. Ses points sont dans la nouvelle.", vers: ["assemblee", "une"] },
  signer_a_la_place: { rend: "200/a_la_place", fait: "Le procès-verbal est déposé et transmis. L'annonce dit que le syndic l'a déposé.", vers: ["assemblee", "une"] },
  finir_litige: { fait: "La fin est inscrite. Aucune part ne change." }, corriger_fin: { fait: "La bonne fin est inscrite. L'ancienne reste lisible." }, annuler_fin: { fait: "La fin est annulée. L'action est de nouveau en cours." }, corriger_litige: { fait: (r) => r.etat === "a_confirmer" ? ATTEND_ACCORD : "L'action corrigée est inscrite. L'ancienne reste lisible." },
  inscrire_litige: { fait: "L'action est inscrite. Tous sont prévenus." },
});
