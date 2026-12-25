// Lot 4 : ma part et les comptes. D'abord ce que la personne doit, ou doit faire. Le détail ensuite, replié.
const EX = "get_acps_acp_exercices_exercice", APPELS = "get_acps_acp_appels", CONTRATS = "get_acps_acp_contrats", REGLES = "get_acps_acp_regles", MA_PART = "get_acps_acp_ma_part", DONNEES_MOI = "get_moi_donnees";
const ENCODER = "post_acps_acp_charges", VALIDER_CH = "post_acps_acp_charges_charge_validation", ANNULER_CH = "post_acps_acp_charges_charge_annulation", PAYER_CH = "post_acps_acp_charges_charge_paiement",
  APPELER = "post_acps_acp_appels", RECEVOIR = "post_acps_acp_encaissements", REPRENDRE_PAIEMENT = "post_acps_acp_encaissements_encaissement_annulation", BUDGETER = "post_acps_acp_budgets", CONTRACTER = "post_acps_acp_contrats",
  EVALUER = "post_acps_acp_contrats_contrat_evaluations", REGLER = "post_acps_acp_regles", REPRISE = "post_acps_acp_reprise", RAPPORTER = "post_acps_acp_exercices_exercice_rapports", CLORE = "post_acps_acp_exercices_exercice_cloture";

// --- Des montants et des noms ---
const plus = (c) => `${c > 0 ? "+ " : c < 0 ? "- " : ""}${euros(Math.abs(c))}`;
const somme = (l, f = (x) => x.centimes) => l.reduce((t, x) => t + f(x), 0);
const mots = (d, f) => { const [m, n] = [+d.slice(5, 7), +f.slice(5, 7)], a = d.slice(0, 4), un = MOIS[m - 1][0].toUpperCase() + MOIS[m - 1].slice(1); return m === 1 && n === 12 ? `Année ${a}` : m === n ? `${un} ${a}` : `${un} à ${MOIS[n - 1]} ${a}`; };
const parQuatre = (iban) => h`<span class="chiffre">${iban.replace(/(.{4})(?=.)/g, "$1 ")}</span>`;
const lotDe = (id) => liste(LOTS_OP).find((x) => x.identifiant === id)?.numero ?? "Un lot";
const personneDe = (id) => liste(LOTS_OP).flatMap((x) => x.titulaires ?? []).find((t) => t.personne === id)?.nom;
const nomCle = (c) => !c || c === "quotites" ? "Les quotités" : c;
const choixDesLots = () => Object.fromEntries(parNumero(liste(LOTS_OP)).map((x) => [x.identifiant, x.numero]));
const compteLignes = (...l) => h`<dl class="addition">${l.filter(Boolean).map(([nom, c, dit, suite]) => h`<div class="${suite ? "suite" : ""}"><dt>${nom}${dit && h`<small>${dit}</small>`}</dt><dd class="chiffre">${typeof c === "number" ? euros(c) : c}</dd></div>`)}</dl>`;
/** Une ligne qui s'ouvre : quoi, combien, et le détail pour qui le veut. */
const ligneOuverte = (quoi, combien, dit, nomEtat, ...dedans) => { const t = plat(dedans); return h`<details class="ligne" data-etat="${nomEtat ?? ""}" ${t.includes(" data-ouvert ") ? "open" : ""}><summary><b>${quoi}</b><b class="chiffre">${combien}</b><span class="petit">${dit}</span><span class="ouvre"><span class="o">Détail</span><span class="f">Fermer</span></span></summary><div class="dedans">${new Brut(t)}</div></details>`; };
const nette = (a) => a.centimes - (a.annule_centimes ?? 0);

// --- Ma part ---
const ETAT_APPEL = { envoye: ["À payer", "attente"], partiel: ["Payé en partie", "attente"], solde: ["Payé", "bon"], renvoye: ["Remplacé", ""], passe: ["Passé à l'acheteur", ""] };
const laSomme = (c) => h`<div class="du"><p class="petit">${c < 0 ? "Vous devez" : c > 0 ? "L'ACP vous doit" : "Tout est payé"}</p><p class="somme">${euros(Math.abs(c))}</p></div>`;
function maPart() {
  const p = lis(MA_PART), s = p.solde_centimes, moi = lis("get_moi").personne, aPayer = p.appels.filter((x) => x.reste_centimes > 0 && ["envoye", "partiel"].includes(x.etat)), entrees = (p.entrees ?? []).filter((x) => x.reste_centimes > 0);
  const rien = !p.appels.length && !p.paiements.length && !p.parts.length && !p.entrees?.length && !p.sorties?.length;
  const divise = p.appels.some((x) => !p.lots.includes(x.lot)) && !p.sorties, reste = somme(aPayer, (x) => x.reste_centimes) + somme(entrees, (x) => x.reste_centimes), sansAppel = -s - reste;
  return h`<div class="montre" data-lit="${MA_PART}" style="display:grid;gap:20px"><div data-etat="${s > 0 ? "avoir" : ""}" style="display:grid;gap:10px"><h1>Ma part${p.lots.length ? h`, ${p.lots.length > 1 ? "lots" : "lot"} ${enFil(p.lots)}` : ""}</h1>${laSomme(s)}
      ${s > 0 && (p.arrete_le ? h`<p>Le syndic vous le rend par virement.</p>` : h`<p>Cette somme se déduit de votre prochain appel.</p>`)}</div>
    ${entrees.map(entreeAPayer)}${aPayer.map((a) => appelAPayer(a, p, moi))}
    ${sansAppel > 0 && h`<div data-etat="${p.regularisation_centimes < 0 ? "exercice_clos" : ""}">${aEcrire(`Comment payer ${reste ? "le reste, " : ""}${euros(sansAppel)} ?`, "Cette somme ne vient pas d'un appel. Le serveur ne donne ni échéance, ni communication pour elle.")}</div>`}
    ${divise && h`<div class="note" data-etat="lot_divise"><b>Votre lot a été divisé.</b><p>L'appel déjà parti reste au nom du lot ${p.appels.find((x) => !p.lots.includes(x.lot)).lot}. Les suivants sont faits pour ${enFil(p.lots)}.</p></div>`}
    ${rien && vide("Aucune ligne pour le moment.", "Vos appels, vos paiements et vos parts de factures s'afficheront ici.", "aucune_ligne")}
    ${p.arrete_le && h`<div class="note" data-etat="decompte_arrete"><b>Vous n'avez plus de lot depuis le ${jour(p.arrete_le)}.</b><p>Votre part des dépenses courantes s'arrête à cette vente. Vos paiements et ce qui vous est rendu restent lisibles ici.</p></div>`}
    ${!rien && h`<section><h2>D'où vient ce montant</h2>${leCompte(p)}</section>`}
    ${(p.sorties ?? []).map((x) => laVente(x, false))}${(p.entrees ?? []).map((x) => laVente(x, true))}
    ${p.ecarts?.length && h`<section><h2>Le compte de fin d'année</h2><p>Ce qui a été appelé, moins votre part des factures. La réserve n'y entre pas.</p>${p.ecarts.map((x) => ligneOuverte(`${x.exercice}, ${x.nature === "extraordinaire" ? "travaux" : x.nature === "avant_reprise" ? "avant KoproGo" : "dépenses courantes"}`, plus(x.centimes), x.centimes >= 0 ? "Rendu" : "Réclamé", `exercice_clos ${x.nature === "extraordinaire" ? "travaux_clos" : ""}`, h`<p class="calcul">${x.calcul}</p>`))}</section>`}
    ${p.appels.length > 0 && h`<section><h2>Mes appels</h2>${[...p.appels].reverse().map((a) => ligneAppel(a, moi))}</section>`}
    ${p.paiements.length > 0 && h`<section><h2>Mes paiements</h2>${[...p.paiements].reverse().map((m) => monPaiement(m, p.paiements))}</section>`}
    ${p.parts.length > 0 && h`<section><h2>Ma part des factures</h2><p>Rien à payer en plus : vos appels servent à cela.</p>${p.parts.map((x) => maPartDe(x, p))}</section>`}</div>`;
}
function ouPayer(x) {
  return h`<dl class="faits payer">${fait("Compte", parQuatre(x.iban))}${fait("Au nom de", x.beneficiaire)}${fait("Communication", h`<b class="chiffre">${x.communication}</b>`)}${fait("Compte inscrit", "le " + jour(x.compte_inscrit_le))}</dl>`;
}
function appelAPayer(a, p, moi) {
  const siens = p.paiements.filter((m) => m.appel === a.identifiant && m.centimes > 0), verse = somme(siens), ici = somme(siens.flatMap((m) => m.affectations ?? []).filter((x) => x.dette === "appel" && x.appel === a.identifiant)), avant = verse - ici;
  const avance = nette(a) - a.reste_centimes - somme(p.paiements.flatMap((m) => m.affectations ?? []).filter((x) => x.appel === a.identifiant && x.dette === "appel"));
  return h`<section class="carte travail" data-etat="${a.etat === "partiel" ? "appel_partiel" : ""} ${a.remplace && !a.passe_le ? "appel_renvoye" : ""}"><div class="rang"><h2>${a.reste_centimes === a.centimes ? "À payer" : "Reste à payer"} avant le ${jour(a.echeance)}</h2><b class="chiffre">${euros(a.reste_centimes)}</b></div>
    <p>Appel ${mots(a.periode_debut, a.periode_fin).toLowerCase().replace("année", "de l'année")}, lot ${a.lot}.${a.reste_centimes !== a.centimes ? ` Montant de l'appel : ${euros(a.centimes)}.` : ""}</p>
    ${verse > 0 && avant > 0 && h`<p><b>Vous avez payé ${euros(verse)}.</b> ${euros(avant)} ont d'abord réglé ce que vous deviez avant. Le reste, ${euros(ici)}, est allé à cet appel.</p>`}
    ${avance > 0 && a.etat === "partiel" && !verse && h`<p>${euros(avance)} de trop payés avant ont déjà réglé une partie.</p>`}
    ${a.remplace && h`<p>Cet appel en remplace un autre. Ne payez que celui-ci.</p>`}${autreNom(a, moi)}${ouPayer(a)}</section>`;
}
const autreNom = (a, moi) => a.titulaire && a.titulaire !== moi && a.etat !== "passe" && h`<p class="petit">Appel au nom de ${personneDe(a.titulaire) ?? "l'autre titulaire"}, pour tous les titulaires du lot.</p>`;
const entreeAPayer = (e) => h`<section class="carte travail"><div class="rang"><h2>À payer pour votre entrée</h2><b class="chiffre">${euros(e.reste_centimes)}</b></div><p>Votre part du roulement, l'argent des dépenses courantes. L'ACP a rendu la sienne à qui vendait le lot ${e.lot}.</p>${ouPayer(e)}</section>`;
function leCompte(p) {
  const recus = p.paiements.filter((m) => m.nature !== "remboursement_d_un_avoir"), rendus = p.paiements.filter((m) => m.nature === "remboursement_d_un_avoir"), appele = somme(p.appels, nette);
  return h`<div data-etat="${p.depart_centimes ? "solde_repris" : ""}">${compteLignes(["Au départ", plus(p.depart_centimes), `Le ${jour(p.depart_le)}${p.depart_centimes < 0 ? ", vous deviez déjà cette somme" : ""}`],
    appele > 0 && ["Vos appels", plus(-appele)], recus.length > 0 && ["Vos paiements", plus(somme(recus))], p.entrees?.length && ["Votre part du roulement, à l'entrée", plus(-somme(p.entrees))],
    p.roulement_rendu_centimes && ["Votre part du roulement, rendue", plus(p.roulement_rendu_centimes)], p.regularisation_centimes !== undefined && ["Compte de fin d'année", plus(p.regularisation_centimes)],
    rendus.length > 0 && ["Déjà rendu par l'ACP", plus(somme(rendus))], [p.solde_centimes < 0 ? "Vous devez" : p.solde_centimes > 0 ? "L'ACP vous doit" : "Tout est payé", Math.abs(p.solde_centimes)])}${p.depart_pieces.length > 0 && p.depart_centimes !== 0 && lirePiece("la pièce du départ")}</div>`;
}
function ligneAppel(a, moi) {
  const [nom, ton] = ETAT_APPEL[a.etat];
  return ligneOuverte(h`${mots(a.periode_debut, a.periode_fin)}, ${a.lot}`, euros(a.centimes), h`${marque(nom, ton)} ${a.nature === "extraordinaire" ? "Travaux" : ""}`, a.etat === "renvoye" ? "appel_renvoye" : "",
    h`<p class="calcul">${a.calcul}</p>`, a.etat === "renvoye" && h`<p><b>Ne payez plus celui-ci.</b> L'ACP a changé de compte : un nouvel appel le remplace${a.annule_centimes < a.centimes ? `, pour les ${euros(a.annule_centimes)} qui restaient` : ""}.</p>`,
    a.etat === "passe" && h`<p>Le ${jour(a.passe_le)}, cet appel est passé à la personne qui a acheté. Vous ne le devez plus.</p>`, autreNom(a, moi),
    h`<dl class="faits montants">${a.dont_reserve_centimes > 0 && fait("Dont pour la réserve", euros(a.dont_reserve_centimes))}${fait("Reste à payer", euros(a.reste_centimes))}</dl>`, !["renvoye", "passe"].includes(a.etat) && h`<p class="petit">À payer avant le ${jour(a.echeance)}.</p>`);
}
const ETEINT = { solde_de_depart: "Solde de départ", roulement_d_entree: "Roulement, à l'entrée", appel: "Appel", regularisation: "Compte de fin d'année", avance: "Avance, déduite du prochain appel" };
const affectations = (m) => m.affectations?.length && h`<dl class="faits montants">${m.affectations.map((x) => fait(m.centimes < 0 ? "Pris sur ce que l'ACP vous devait" : ETEINT[x.dette] + (x.dette === "appel" ? x.fonds === "reserve" ? ", part de réserve" : ", dépenses courantes" : ""), euros(Math.abs(x.centimes))))}</dl>`;
// Le contrat ne relie pas une annulation à son paiement. On la rapproche d'un seul paiement : même montant en sens inverse, même lot, même libellé d'abord, sinon le plus récent avant elle.
const oppose = (x, m) => x.centimes === -m.centimes && x.nature === m.nature && x.lot === m.lot && x.payeur?.nom === m.payeur?.nom && x.charge === m.charge && !x.dette_de_depart;
const visee = (r, l) => { const c = l.filter((x) => x.centimes > 0 && oppose(x, r)).sort((a, b) => b.date.localeCompare(a.date)), nom = r.libelle.toLowerCase(); return c.find((x) => nom.endsWith(x.libelle.toLowerCase())) ?? c.find((x) => x.date <= r.date) ?? c[0]; };
const annule = (m, l) => m.centimes < 0 ? (visee(m, l) ? "retour" : "") : l.some((x) => x.centimes < 0 && visee(x, l) === m) ? "annule" : "";
const monPaiement = (m, l) => { const a = annule(m, l); return ligneOuverte(m.libelle, plus(m.centimes), h`${jour(m.date)}${a && ". " + (a === "annule" ? "Annulé ensuite" : "Annulation")}`, a ? "paiement_corrige" : m.nature === "remboursement_d_un_avoir" ? "avoir" : "",
  a ? h`<p>${a === "annule" ? "Ce paiement n'était pas le vôtre. Il a été annulé, et reste lisible." : "Le même montant, en sens inverse : le paiement inscrit par erreur ne compte plus."}</p>` : affectations(m)); };
function maPartDe(x, p) {
  const ventes = [...(p.sorties ?? []), ...(p.entrees ?? [])], partage = x.nature === "ordinaire" && x.periode_debut && ventes.some((v) => !v.partage_le && v.jouissance_le > x.periode_debut && v.jouissance_le <= x.periode_fin) && x.centimes > 0;
  const credit = x.centimes < 0;
  return ligneOuverte(x.libelle, euros(x.centimes), h`${jour(x.date)}${credit ? ". Somme rendue" : ""}`, [partage && "charge_partagee", credit && "note_de_credit", credit && p.arrete_le && "note_tardive"].filter(Boolean).join(" "),
    h`<p class="calcul">${x.calcul}</p>`, partage && h`<p>Le lot a changé de mains pendant cette période. Chaque personne paie ses jours.</p>`, credit && p.arrete_le && h`<p>Vous aviez payé cette facture : ce qui est rendu vous revient, même après la vente.</p>`,
    h`<dl class="faits">${x.periode_debut && fait("Période", periode({ debut: x.periode_debut, fin: x.periode_fin }))}${fait("Partagé selon", nomCle(x.cle).toLowerCase())}</dl>`, p.arrete_le ? h`<p class="petit">Les pièces ne s'ouvrent plus après la vente.</p>` : lirePiece("la facture"));
}
function laVente(v, achat) {
  return h`<section data-etat="${v.exercices_clos?.length ? "acte_appris_apres_cloture" : ""}"><h2>${achat ? "Votre achat" : "Votre vente"}, lot ${v.lot}</h2><div class="carte"><dl class="faits">${v.compromis_le && fait("Compromis", jour(v.compromis_le))}${fait("Acte", jour(v.le))}${fait("Clés remises", jour(v.jouissance_le))}
      ${(v.procurations ?? []).map((x) => fait("Assemblée du " + jour(x.tenue_le), x.acheteur_avait_procuration ? (achat ? "vous aviez une procuration" : "la personne qui achète avait une procuration") : "sans procuration"))}</dl>
    ${v.exercices_clos?.length && h`<p><b>L'année ${enFil(v.exercices_clos.map(String))} était déjà close.</b> Elle reste à la personne qui a vendu. Le partage commence le ${jour(v.partage_le)}.</p>`}
    <p>Part du roulement ${achat ? "appelée" : "rendue"} : <b class="chiffre">${euros(v.centimes)}</b></p><p class="petit">${v.calcul}</p></div></section>`;
}

// --- Mon compte, quand on n'a plus accès à l'ACP ---
function mesDonnees() {
  const m = lis("get_moi"); if (m.administrateur || m.titres.some((t) => t.etat !== "clos")) return null;
  const l = lis(DONNEES_MOI).apres_correction ?? []; if (!l.length) return null;
  return h`<section data-lit="${DONNEES_MOI}" data-etat="ancien_titulaire">${avoirsRendus(l)}</section>`;
}
const avoirsRendus = (l) => l.map((x) => h`<h2>${x.nom_acp}, lot ${x.lot}</h2>${laSomme(x.avoir_centimes)}<p>Ce lot n'est pas à vous : l'inscription a été corrigée. Ce que vous avez payé vous est rendu.</p>${x.paiements.map((p) => monPaiement({ ...p, affectations: null }, x.paiements))}`);

// --- Les comptes : la porte d'entrée ---
const SOUS_PAGES = { factures: ["Factures", "Ce que l'ACP achète, et la part de chacun"], appels: ["Appels", "Ce qui est demandé à chaque lot"], recus: ["Argent reçu et payé", "Chaque mouvement, un par un"], budgets: ["Budgets", "Ce qui est prévu pour l'année"],
  contrats: ["Contrats", "Avec qui, pour combien, jusqu'à quand"], regles: ["Comptes bancaires et partage", "Où payer, et qui paie quoi"], depart: ["Situation de départ", "Ce qu'il y avait avant KoproGo"], cloture: ["Contrôle et clôture", "Vérifier l'année, puis la fermer"] };
const comptesFermes = () => { const a = lis("get_acps_acp"); return !a.droits.includes(PAGES_ACP.comptes.lire); };
function comptes() {
  if (comptesFermes()) return pageInconnue();
  if (SOUS_PAGES[etat.vue]) return h`<div class="montre" data-lit="${{ factures: CHARGES, appels: APPELS, contrats: CONTRATS, regles: REGLES }[etat.vue] ?? EX}" style="display:grid;gap:20px"><div style="display:grid;gap:6px"><a href="${lienVers("comptes")}">Retour aux comptes</a><h1>${SOUS_PAGES[etat.vue][0]}</h1></div>${{ factures, appels, recus, budgets, contrats, regles, depart, cloture }[etat.vue]()}</div>`;
  const e = lis(EX), a = lis("get_acps_acp"), r = role(), copro = r === "copro", echu = a.etat_mandat === "echu", doit = -somme(e.soldes.filter((s) => s.centimes < 0)), trop = somme(e.soldes.filter((s) => s.centimes > 0));
  return h`<div class="montre" data-lit="${EX}" style="display:grid;gap:20px"><div style="display:grid;gap:10px"><h1>Les comptes de ${e.exercice}</h1>${lesAnnees(a, e)}</div>
    ${echu && h`${mandatEchu()}${depensesUrgentes()}`}
    ${!e.reprise && vide("La situation de départ n'est pas inscrite.", peut(REPRISE) ? "Commencez par elle : sans départ, aucune vente ne se confirme et aucune année ne se ferme." : "Le syndic l'inscrit d'abord. Les montants suivront.", "aucune_reprise")}${!e.reprise && peut(REPRISE) && h`<div class="boutons"><a class="bouton fort" href="${lienVers("comptes", "depart")}">Inscrire la situation de départ</a></div>`}
    ${!echu && aFaire(e, a)}${copro && peut(MA_PART) && h`<div class="boutons"><a class="bouton fort" href="${lienVers("ma-part")}">Voir ma part</a></div>`}
    ${copro ? h`<section><h2>L'argent de l'ACP</h2>${compteLignes(["Compte des dépenses courantes", e.compte_roulement_centimes], ["Compte de la réserve", e.compte_reserve_centimes], e.especes_centimes && ["En caisse", e.especes_centimes], ["En tout", e.tresorerie_centimes])}</section>
    <section><h2>À quoi il sert</h2><dl class="faits montants">${fait("Dépenses courantes (le roulement)", euros(e.roulement_centimes))}${fait("Dont une base qui ne se dépense pas", euros(e.roulement_permanent_centimes))}${fait("Gros travaux (la réserve)", euros(e.reserve_centimes))}${fait("Factures encore à payer", euros(e.dettes_centimes))}${e.autres_creances_centimes > 0 && fait("Dû par d'autres", euros(e.autres_creances_centimes))}</dl></section>` : h`<section><h2>Ce que l'ACP a</h2>${compteLignes(["Compte des dépenses courantes", e.compte_roulement_centimes], ["Compte de la réserve", e.compte_reserve_centimes], e.especes_centimes && ["En caisse", e.especes_centimes], ["Dû par les copropriétaires", doit], e.autres_creances_centimes && ["Dû par d'autres", e.autres_creances_centimes], ["En tout", e.tresorerie_centimes + doit + e.autres_creances_centimes])}</section>
    <section><h2>À quoi c'est destiné</h2>${compteLignes(["Dépenses courantes (le roulement)", e.roulement_centimes, e.roulement_permanent_centimes > 0 && `Dont ${euros(e.roulement_permanent_centimes)} de base, qui ne se dépensent pas`], ["Gros travaux (la réserve)", e.reserve_centimes], ["Factures encore à payer", e.dettes_centimes], trop > 0 && ["Trop payé par des copropriétaires", trop], ["En tout", e.roulement_centimes + e.reserve_centimes + e.dettes_centimes + trop])}</section>`}
    ${e.frais_extraordinaires.length > 0 && h`<section><h2>Les travaux</h2>${e.frais_extraordinaires.map(travaux)}</section>`}
    ${e.etat === "clos" && e.regularisations && h`<section><h2>Rendu à la clôture</h2>${tableauLots(e.regularisations)}</section>`}
    ${!copro && e.soldes.length > 0 && h`<section>${ligneOuverte("Lot par lot", "", "Ce que chacun doit, ou a payé de trop", "", tableauLots(e.soldes))}</section>`}
    <section><h2>Tout lire</h2><ul class="liste">${Object.entries(SOUS_PAGES).map(([v, [nom, dit]]) => h`<li><a href="${lienVers("comptes", v)}">${nom}</a><span class="petit">${dit}</span></li>`)}${peut("get_acps_acp_pieces") && h`<li><a href="${lienVers("dossier", "releve_bancaire")}">Relevés bancaires</a><span class="petit">Au dossier, tels que la banque les donne</span></li>`}</ul></section></div>`;
}
/** Entre la fin d'une année et sa clôture, deux années sont ouvertes. L'écran dit toujours laquelle on lit. */
function lesAnnees(a, e) {
  const finies = a.exercices_a_clore ?? [], autres = [...new Set([...finies, a.exercice])].filter(Boolean).sort();
  return h`${e.etat === "clos" && h`<p data-etat="exercice_clos">${marque("Année close", "bon")} Plus rien ne s'y inscrit.</p>`}${finies.length > 0 && etat.scene.annees && h`<div class="note" data-etat="deux_exercices"><b>Vous lisez ${e.exercice}${finies.length === 1 && finies[0] === e.exercice ? ", qui reste à fermer" : `. ${finies.join(" et ")} ${finies.length > 1 ? "restent" : "reste"} à fermer`}.</b><p>Deux années sont ouvertes. Une facture va dans celle de sa date.</p><div class="boutons">${autres.map((n) => n !== e.exercice && h`<button type="button" class="bouton" data-faire="annee" data-annee="${n}">Lire ${n}</button>`)}</div></div>`}`;
}
FAIRE.annee = (b) => { etat.lectures[EX] = etat.scene.annees[b.dataset.annee]; LUS = new Set(); dessine(true); };
const tableauLots = (l) => { const doit = l.some((s) => s.centimes < 0), recoit = l.some((s) => s.centimes > 0) || !doit; return h`<table><thead><tr><th>Lot</th>${doit && h`<th class="d">Doit</th>`}${recoit && h`<th class="d">Reçoit</th>`}</tr></thead><tbody>${l.map((s) => h`<tr><td>${lotDe(s.lot)}${s.ancien_titulaire && h`<br><span class="petit">avant la vente</span>`}</td>${doit && h`<td class="d">${s.centimes < 0 ? euros(-s.centimes) : ""}</td>`}${recoit && h`<td class="d">${s.centimes > 0 ? euros(s.centimes) : ""}</td>`}</tr>`)}</tbody></table>`; };
const travaux = (x) => h`<article class="carte ${x.termine ? "close" : ""}" data-etat="travaux_clos"><div class="rang"><h3>${x.libelle}</h3>${marque(x.termine ? "Terminés" : "En cours", x.termine ? "bon" : "attente")}</div><dl class="faits montants">${fait("Demandé aux copropriétaires", euros(x.appele_centimes))}${fait("Facturé", euros(x.valide_centimes))}${fait(x.termine ? "Rendu à la clôture" : x.reste_centimes < 0 ? "Avancé par l'ACP" : "Gardé pour la suite", euros(Math.abs(x.reste_centimes)))}</dl></article>`;
function aFaire(e, a) {
  if (!peut(VALIDER_CH) && !peut(ENCODER)) return null;
  const l = liste(CHARGES), brouillons = l.filter((x) => x.etat === "brouillon"), dues = l.filter((x) => x.etat === "valide"), dettes = (e.reprise?.dettes ?? []).filter((d) => d.etat === "due"), votes = e.budgets.filter((b) => b.etat === "vote");
  const lignes = [brouillons.length > 0 && [`${unOuDes(brouillons.length, "facture", "factures")} à valider`, "factures", euros(somme(brouillons))], peut(PAYER_CH) && dues.length + dettes.length > 0 && [`${unOuDes(dues.length + dettes.length, "facture", "factures")} à payer`, "factures", euros(somme(dues) + somme(dettes))],
    peut(CLORE) && a.exercices_a_clore?.includes(e.exercice) && [`Fermer l'année ${e.exercice}`, "cloture", ""], peut(APPELER) && e.etat === "ouvert" && votes.length > 0 && !e.mouvements.some((m) => m.appel) && [`Appeler les fonds de ${e.exercice}`, "appels", ""]].filter(Boolean);
  return h`<section data-lit="${CHARGES}"><h2>À faire</h2>${lignes.length ? h`<ul class="liste">${lignes.map(([quoi, ou, combien]) => h`<li class="rang"><a href="${lienVers("comptes", ou)}"><b>${quoi}</b></a><b class="chiffre">${combien}</b></li>`)}</ul>` : h`<p>Rien n'attend dans les comptes.</p>`}${peut(ENCODER) && h`<div class="boutons"><a class="bouton" href="${lienVers("comptes", "factures")}">Encoder une facture</a>${peut(RECEVOIR) && h`<a class="bouton" href="${lienVers("comptes", "recus")}">Inscrire de l'argent reçu</a>`}</div>`}</section>`;
}
function depensesUrgentes() {
  const l = liste(CHARGES).filter((x) => x.motif_urgence), c = "urgence";
  return h`<section data-lit="${CHARGES}"><h2>Dépenses urgentes</h2>${l.length ? l.map(carteFacture) : h`<p>Aucune depuis la fin du mandat.</p>`}
    ${peut(ENCODER) && role() === "syndic" && ranger(c, "Encoder une réparation urgente", formulaire(c, ENCODER, "Encoder cette facture", champ(c, "libelle", "Ce qui a été réparé", { defaut: "Réparer la chaudière" }), champ(c, "fournisseur.nom", "Fournisseur", { defaut: "Chauffage Exemple" }), h`<div class="deux">${champ(c, "centimes", "Montant, en euros", { defaut: "850,00" })}${champ(c, "date", "Date", { type: "date", defaut: "2028-04-01" })}</div>`, champ(c, "motif_urgence", "Pourquoi c'est urgent", { long: true, defaut: "L'immeuble n'a plus de chauffage.", aide: "Tous les copropriétaires le liront." }), fichier(c, "Joindre la facture", "facture-chaudiere.pdf")))}</section>`;
}

// --- Les factures ---
const ETAT_FACTURE = { brouillon: ["À valider", "attente"], valide: ["À payer", "attente"], payee: ["Payée", "bon"], annulee: ["Annulée", ""] };
const PREVU = { budget: "le budget voté", contrat: "un contrat en cours", decision: "une décision de l'assemblée", acte_conservatoire: "une réparation urgente", jugement: "un jugement" };
function factures() {
  const l = liste(CHARGES), e = lis(EX), dettes = (e.reprise?.dettes ?? []).filter((d) => d.etat === "due"), attend = l.filter((x) => ["brouillon", "valide"].includes(x.etat)), reste = l.filter((x) => !attend.includes(x)), agit = peut(ENCODER) || peut(VALIDER_CH), devant = l.length > 0 || dettes.length > 0;
  return h`${!devant && vide("Aucune facture.", "La première facture encodée s'affichera ici, avec la part de chaque lot.")}
    ${attend.length > 0 && h`<section><h2>${agit ? "Elles vous attendent" : "En attente"}</h2>${attend.map(carteFacture)}</section>`}
    ${dettes.length > 0 && h`<section><h2>Factures d'avant KoproGo</h2>${dettes.map(detteDeDepart)}</section>`}
    ${reste.length > 0 && h`<section><h2>${attend.length ? "Les autres" : "Toutes les factures"}</h2>${reste.map(carteFacture)}</section>`}
    ${peut(ENCODER) && lis("get_acps_acp").etat_mandat !== "echu" && h`<section>${ranger("c_encoder", "Encoder une facture", formulaireFacture("c_encoder"))}</section>`}`;
}
function carteFacture(x) {
  const [nom, ton] = ETAT_FACTURE[x.etat], id = x.identifiant, credit = x.centimes < 0, copro = role() === "copro", brouillon = x.etat === "brouillon", due = x.etat === "valide", tardive = x.periode_fin && +x.periode_fin.slice(0, 4) < x.exercice;
  const permis = lis("get_acps_acp").etat_mandat !== "echu" || x.motif_urgence, annulable = (brouillon && (x.par_moi || peut(VALIDER_CH))) || (due && peut(VALIDER_CH));
  const etats = [{ brouillon: "charge_brouillon", payee: "charge_payee", annulee: "charge_annulee" }[x.etat], credit && "note_de_credit", tardive && "facture_tardive", x.iban_nouveau || x.iban_change ? "iban_nouveau" : ""].filter(Boolean).join(" ");
  return h`<article class="carte ${brouillon || due ? "travail" : x.etat === "annulee" ? "close" : ""}" data-etat="${etats}"><div class="rang"><h3>${x.libelle}</h3><b class="chiffre">${euros(x.centimes)}</b></div>
    <div class="rang"><span>${x.fournisseur.nom}, le ${jour(x.date)}</span>${marque(credit && due ? "À recevoir" : credit && x.etat === "payee" ? "Reçue" : nom, ton)}</div>
    ${credit && h`<p><b>Note de crédit.</b> Le fournisseur rend cette somme, à qui avait payé la facture.</p>`}${tardive && h`<p>Elle couvre ${x.periode_debut.slice(0, 4)}, une année close. Elle compte donc dans ${x.exercice}.</p>`}
    ${x.concerne_le_syndic && marque("Concerne le syndic", "attente")}${x.motif_urgence && h`<p><b>Pourquoi c'était urgent :</b> ${x.motif_urgence}</p>`}
    ${(brouillon || due) && (x.iban_change || x.iban_nouveau) && h`<div class="note"><b>${x.iban_change ? "Ce fournisseur était payé sur un autre compte." : "L'ACP n'a jamais payé ce compte."}</b><p>Vérifiez-le avec le fournisseur, au numéro que vous connaissez, avant de ${brouillon ? "valider" : "payer"}.</p></div>`}
    ${copro && x.parts.length > 0 && x.parts.map((p) => h`<p>Votre part, lot ${p.lot} : <b class="chiffre">${euros(p.centimes)}</b></p>`)}
    <details class="ligne"><summary><span>${copro ? "Le détail" : "Le détail et les parts"}</span><span class="ouvre"><span class="o">Voir</span><span class="f">Fermer</span></span></summary><div class="dedans"><dl class="faits">${x.periode_debut && fait("Période", periode({ debut: x.periode_debut, fin: x.periode_fin }))}${x.fondement && fait("Prévu par", PREVU[x.fondement.nature])}${fait("Partagé selon", nomCle(x.cle).toLowerCase())}${fait("Payé avec", x.fonds === "reserve" ? "la réserve" : "le roulement")}${x.iban && fait("Compte", parQuatre(x.iban))}</dl>
      ${x.parts.length > 0 && !copro && h`<table><thead><tr><th>Lot</th><th class="d">Part</th></tr></thead><tbody>${x.parts.map((p) => h`<tr><td>${p.lot}</td><td class="d">${euros(p.centimes)}</td></tr>`)}<tr><th>En tout</th><th class="d">${euros(somme(x.parts))}</th></tr></tbody></table>`}${x.parts.length > 0 && h`<p class="petit">${copro ? x.parts[0].calcul : `Lot ${x.parts[0].lot} : ${x.parts[0].calcul}`}</p>`}${lirePiece(credit ? "la note de crédit" : "la facture")}</div></details>
    ${brouillon && peut(VALIDER_CH) && permis && formulaire("c_valider:" + id, VALIDER_CH, "Valider", !x.fondement && champ("c_valider:" + id, "fondement.nature", "Prévu par", { choix: { "": "À choisir", budget: "Le budget voté", decision: "Une décision de l'assemblée", acte_conservatoire: "Une réparation urgente" }, defaut: x.motif_urgence ? "acte_conservatoire" : "" }), h`<p>${credit ? "Le fournisseur devra cette somme à l'ACP." : `L'ACP devra ${euros(x.centimes)} à ${x.fournisseur.nom}.`}</p>`)}
    ${brouillon && !peut(VALIDER_CH) && h`<p class="petit">Le syndic la valide.</p>`}
    ${due && peut(PAYER_CH) && permis && payer("c_payer:" + id, x, credit)}
    ${annulable && peut(ANNULER_CH) && ranger("c_annuler:" + id, "Annuler cette facture", formulaire("c_annuler:" + id, ANNULER_CH, "Annuler la facture", champ("c_annuler:" + id, "motif", "Pourquoi", { long: true, defaut: "Facture encodée deux fois.", aide: "La facture reste lisible, avec ce motif." })))}
    ${x.etat === "payee" && !credit && peut(ENCODER) && permis && !x.motif_urgence && ranger("c_crediter:" + id, "Le fournisseur rend de l'argent", h`<p>Une facture payée ne s'annule plus. Encodez la note de crédit reçue.</p>${formulaire("c_crediter:" + id, ENCODER, "Encoder la note de crédit", champ("c_crediter:" + id, "libelle", "Libellé", { defaut: "Note de crédit, " + x.libelle.toLowerCase() }), champ("c_crediter:" + id, "centimes", "Montant rendu, en euros", { defaut: euros(x.centimes).replace(" €", "") }), h`<p class="petit">Les parts sont celles de la facture, en sens inverse.</p>`, fichier("c_crediter:" + id, "Joindre la note de crédit", "note-de-credit.pdf"))}`)}</article>`;
}
function payer(c, x, credit) {
  return ranger(c, credit ? "Inscrire l'argent reçu" : "Inscrire le paiement", formulaire(c, PAYER_CH, credit ? "Inscrire l'argent reçu" : "Inscrire le paiement", h`<p>${credit ? "Le fournisseur a fait le virement." : "Faites le virement à votre banque, puis inscrivez-le ici. KoproGo ne paie pas à votre place."}</p>`,
    h`<div class="deux">${champ(c, "execute_le", "Date du virement", { type: "date", defaut: etat.scene.paye ?? "2027-02-10" })}${champ(c, "moyen", "Moyen", { choix: { virement: "Virement", especes: "Espèces" } })}</div>`, champ(c, "iban", "Compte payé", { defaut: x.iban ?? "BE68539007547034", aide: "Il doit être celui de la facture validée." }), champ(c, "reference", "Communication", { defaut: "Facture 2027-014" }), lis("get_acps_acp").etat_mandat === "echu" && champ(c, "motif_urgence", "Pourquoi c'est urgent", { long: true, defaut: x.motif_urgence })));
}
const detteDeDepart = (d) => h`<article class="carte travail"><div class="rang"><h3>${d.creancier.nom}</h3><b class="chiffre">${euros(d.centimes)}</b></div><div class="rang"><span>Due avant KoproGo. Se paie en une fois.</span>${marque("À payer", "attente")}</div>${d.iban && h`<dl class="faits">${fait("Compte", parQuatre(d.iban))}</dl>`}${lirePiece("la facture")}${peut(PAYER_CH) && payer("c_payer:" + d.identifiant, d, false)}</article>`;
function formulaireFacture(c) {
  const contrat = liste(CONTRATS).filter((x) => !x.remplace_par);
  return formulaire(c, ENCODER, "Encoder la facture", champ(c, "libelle", "De quoi s'agit-il", { defaut: "Facture de nettoyage" }), champ(c, "fournisseur.nom", "Fournisseur", { defaut: "Nettoyage Exemple" }), champ(c, "fournisseur.numero_entreprise", "Son numéro d'entreprise", { defaut: "0123.456.749" }),
    h`<div class="deux">${champ(c, "centimes", "Montant, en euros", { defaut: "100,01", aide: "TVA comprise." })}${champ(c, "date", "Date de la facture", { type: "date", defaut: "2027-02-01" })}</div><div class="deux">${champ(c, "periode_debut", "Elle couvre du", { type: "date", defaut: "2027-01-01" })}${champ(c, "periode_fin", "au", { type: "date", defaut: "2027-01-31" })}</div>`,
    champ(c, "iban", "Compte à payer", { defaut: "BE68539007547034" }), champ(c, "fondement", "Prévu par", { choix: { budget: "Le budget voté", ...Object.fromEntries(contrat.map((x) => ["contrat:" + x.identifiant, "Contrat : " + x.objet])), decision: "Une décision de l'assemblée", acte_conservatoire: "Une réparation urgente", jugement: "Un jugement" }, aide: "Sans contrat ni budget qui la prévoit, une facture ne se valide pas." }),
    h`<div class="deux">${champ(c, "fonds", "Payé avec", { choix: { roulement: "Le roulement", reserve: "La réserve" } })}${champ(c, "cle", "Partagé selon", { choix: { quotites: "Les quotités", Ascenseur: "Ascenseur" } })}</div>`, fichier(c, "Joindre la facture", "facture-nettoyage.pdf"));
}

// --- Les appels ---
function appels() {
  const l = liste(APPELS), moi = lis("get_moi").personne, a = lis("get_acps_acp"), copro = role() === "copro", periodes = [...new Set(l.map((x) => x.periode_debut + "/" + x.periode_fin))].sort().reverse();
  return h`${copro && h`<p>Ce que l'ACP vous demande. ${peut(MA_PART) && h`Le total est dans <a href="${lienVers("ma-part")}">votre part</a>.`}</p>`}${!l.length && vide("Aucun appel pour le moment.", peut(APPELER) ? "Un budget voté s'appelle par mois entiers." : "Le premier appel s'affichera ici.")}
    ${periodes.map((p) => { const [d, f] = p.split("/"), siens = l.filter((x) => x.periode_debut === d && x.periode_fin === f); return h`<section><h2>${mots(d, f)}</h2>${siens.map((x) => ligneAppel(x, copro ? moi : null))}</section>`; })}
    ${peut(APPELER) && l.length > 0 && renvoyer(l, a)}
    ${peut(APPELER) && h`<section>${ranger("c_appeler", "Appeler les fonds", formulaire("c_appeler", APPELER, "Envoyer les appels", champ("c_appeler", "budget", "Budget", { choix: Object.fromEntries(lis(EX).budgets.filter((b) => b.etat === "vote").map((b) => [b.identifiant, nomBudget(b)])), defaut: "" }),
      h`<div class="deux">${champ("c_appeler", "periode_debut", "Du", { type: "date", defaut: "2027-04-01" })}${champ("c_appeler", "periode_fin", "au", { type: "date", defaut: "2027-06-30" })}</div>`, champ("c_appeler", "echeance", "À payer avant le", { type: "date", defaut: "2027-04-15" }), h`<p>Chaque lot reçoit sa part, réserve comprise. Un mois ne s'appelle qu'une fois.</p>`))}</section>`}`;
}
/** Le compte de l'ACP a changé : les appels non payés repartent, une fois le nouveau compte en service. */
function renvoyer(l, a) {
  const k = liste(REGLES).find((x) => x.comptes)?.comptes, vieux = k ? l.filter((x) => x.reste_centimes > 0 && ["envoye", "partiel"].includes(x.etat) && x.iban !== k.roulement_iban) : [], c = "c_renvoyer"; if (!vieux.length) return null;
  if (k.utilisables_le > a.lu_au) return h`<div class="note" data-lit="${REGLES}" data-etat="nouveau_compte"><b>Le nouveau compte sert à partir du ${jour(k.utilisables_le)}.</b><p>D'ici là, n'appelez rien : l'appel partirait avec l'ancien compte.</p></div>`;
  return h`<section data-lit="${REGLES}"><h2>L'ACP a changé de compte</h2>${formulaire(c, APPELER, `Renvoyer ${unOuDes(vieux.length, "appel", "appels")}`, h`<p>${vieux.length > 1 ? "Ces appels portent" : "Cet appel porte"} encore l'ancien compte. Seul ce qui reste dû est renvoyé.</p><ul class="liste">${vieux.map((x) => h`<li class="rang"><span>${mots(x.periode_debut, x.periode_fin)}, ${x.lot}</span><b class="chiffre">${euros(x.reste_centimes)}</b></li>`)}</ul>`, champ(c, "echeance", "À payer avant le", { type: "date", defaut: "2027-04-30" }))}</section>`;
}

// --- L'argent reçu et payé ---
const MOYEN = { virement: "virement", especes: "en espèces", virement_interne: "entre deux comptes de l'ACP" };
const TIERS = { interet: "Un intérêt de la banque", loyer: "Un loyer", indemnite_assurance: "Une indemnité d'assurance", subside: "Un subside", creance_de_depart: "Une somme due avant KoproGo", autre: "Autre chose" };
function recus() {
  const e = lis(EX), l = [...e.mouvements].sort((x, y) => y.date.localeCompare(x.date)), trop = e.soldes.filter((s) => s.centimes > 0), c = "c_recevoir", vendu = e.soldes.some((s) => s.ancien_titulaire), agit = peut(RECEVOIR);
  return h`<dl class="faits montants">${fait("Reçu en " + e.exercice, euros(e.recettes_centimes))}${fait("Payé en " + e.exercice, euros(e.depenses_centimes))}</dl>
    ${agit && h`<section>${ranger(c, "Un copropriétaire a payé", formulaire(c, RECEVOIR, "Inscrire ce paiement", h`<div class="deux">${champ(c, "lot", "Lot", { choix: choixDesLots(), defaut: ID("6") })}${champ(c, "centimes", "Montant, en euros", { defaut: "504,00" })}</div><div class="deux">${champ(c, "recu_le", "Reçu le", { type: "date", defaut: "2027-04-12" })}${champ(c, "moyen", "Moyen", { choix: { virement: "Virement", especes: "Espèces" } })}</div>`, champ(c, "fonds", "Sur le compte", { choix: { roulement: "Des dépenses courantes", reserve: "De la réserve" } }), champ(c, "reference", "Communication reçue", { defaut: "+++000/0000/01919+++" }), vendu && champ(c, "titulaire", "Qui a payé", { choix: { "": "La personne qui avait le lot ce jour-là", ...anciens(e) } }), h`<p class="petit">Le paiement règle d'abord la dette la plus ancienne du lot.</p>`))}
      ${ranger("c_tiers", "Une autre personne a payé", formulaire("c_tiers", RECEVOIR, "Inscrire cet argent", champ("c_tiers", "nature", "Pour quoi", { choix: TIERS, defaut: "loyer" }), champ("c_tiers", "payeur.nom", "Qui a payé", { defaut: "Lin Exemple" }), h`<div class="deux">${champ("c_tiers", "centimes", "Montant, en euros", { defaut: "50,00" })}${champ("c_tiers", "recu_le", "Reçu le", { type: "date", defaut: "2027-04-20" })}</div>`, champ("c_tiers", "fonds", "Sur le compte", { choix: { roulement: "Des dépenses courantes", reserve: "De la réserve" } }), champ("c_tiers", "reference", "Communication reçue", { defaut: "Loyer du jardin, avril 2027" }), h`<p class="petit">Cet argent est à l'ACP. Il ne change ce que doit aucun lot.</p>`, fichier("c_tiers", "Joindre une preuve, si vous en avez une", "avis-de-paiement.pdf")))}
      ${peut(PAYER_CH) && ranger("c_virement", "Passer d'un compte à l'autre", formulaire("c_virement", RECEVOIR, "Inscrire ce passage", champ("c_virement", "fonds", "Vers le compte", { choix: { reserve: "De la réserve", roulement: "Des dépenses courantes" } }), h`<div class="deux">${champ("c_virement", "centimes", "Montant, en euros", { defaut: "150,00" })}${champ("c_virement", "recu_le", "Le", { type: "date", defaut: "2027-04-22" })}</div>`, champ("c_virement", "reference", "Communication", { defaut: "Part de réserve, avril à juin" })))}
      ${peut(PAYER_CH) && trop.length > 0 && ranger("c_rembourser", "Rendre une somme payée en trop", formulaire("c_rembourser", RECEVOIR, "Inscrire ce remboursement", h`<div class="note"><b>D'où venait l'argent ?</b><p>S'il venait du compte de la bonne personne, annulez plutôt le paiement, puis inscrivez-le à son nom.</p></div>`, champ("c_rembourser", "lot", "À qui", { choix: Object.fromEntries(trop.map((s, i) => [s.lot + ":" + i, `${lotDe(s.lot)}, ${nomDuSolde(s)} : ${euros(s.centimes)}`])) }), h`<div class="deux">${champ("c_rembourser", "centimes", "Montant, en euros", { defaut: euros(trop[0].centimes).replace(" €", "") })}${champ("c_rembourser", "recu_le", "Rendu le", { type: "date", defaut: "2027-04-26" })}</div>`, champ("c_rembourser", "iban", "Compte de la personne", { defaut: "BE43068999999501", aide: "Il sert à ce virement, et n'est montré à personne ensuite." }), champ("c_rembourser", "reference", "Communication", { defaut: "Remboursement" }), fichier("c_rembourser", "Joindre la demande écrite", "demande.pdf")))}</section>`}
    <section><h2>Les mouvements</h2>${l.length ? l.map((m) => mouvement(m, e)) : vide("Aucun mouvement.", "Le premier paiement s'affichera ici.")}</section>`;
}
const anciens = (e) => Object.fromEntries(e.soldes.filter((s) => s.ancien_titulaire).map((s) => [s.ancien_titulaire, `L'ancien titulaire du lot ${lotDe(s.lot)}`]));
const nomDuSolde = (s) => s.ancien_titulaire ? "ancien titulaire" : liste(LOTS_OP).find((x) => x.identifiant === s.lot)?.titulaires?.[0]?.nom ?? "titulaire";
function mouvement(m, e) {
  const a = annule(m, e.mouvements), c = "c_contrepasser:" + m.identifiant, corrigeable = peut(REPRENDRE_PAIEMENT) && !a && e.etat === "ouvert" && !m.charge && !m.dette_de_depart && m.nature !== "remboursement_d_un_avoir" && m.nature !== "virement_interne";
  return ligneOuverte(m.libelle, m.nature === "virement_interne" ? euros(m.centimes) : plus(m.centimes), h`${jour(m.date)}, ${MOYEN[m.moyen]}${a && ". "}${a && marque(a === "annule" ? "Annulé" : "Annulation", "")}${m.doublon_de && h` ${marque("Peut-être en double", "attente")}`}`, [a && "paiement_corrige", m.nature === "remboursement_d_un_avoir" && "avoir"].filter(Boolean).join(" "),
    h`<dl class="faits">${fait("Sur le compte", m.fonds === "reserve" ? "de la réserve" : "des dépenses courantes")}${m.payeur && fait("Payé par", m.payeur.nom)}${m.lot && fait("Lot", m.lot)}${m.nature in TIERS && fait("Pour", TIERS[m.nature].toLowerCase())}</dl>`, m.centimes > 0 && affectations(m), m.piece && lirePiece("la pièce"),
    corrigeable && ranger(c, "Ce paiement est mal inscrit", formulaire(c, REPRENDRE_PAIEMENT, "Annuler ce paiement", h`<p>Le paiement reste lisible, une ligne inverse l'annule. Inscrivez-le ensuite au bon lot.</p>`, champ(c, "motif", "Ce qui était faux", { long: true, defaut: "Ce paiement vient de Paul, lot B1." }))));
}

// --- Les budgets ---
const nomBudget = (b) => b.nature === "extraordinaire" ? `Travaux : ${b.lignes[0].libelle.toLowerCase()}, ${b.exercice}` : `Budget de ${b.exercice}`;
const ETAT_BUDGET = { propose: ["À voter", "attente"], vote: ["Voté", "bon"], rejete: ["Rejeté", "non"], remplace: ["Corrigé depuis", ""] };
const LIGNES_BUDGET = [["Assurance incendie", "1 200,00"], ["Nettoyage", "4 800,00"], ["Eau et électricité communes", "3 900,00"], ["Entretien technique", "900,00"], ["Frais du syndic, sur pièces", "1 200,00"]];
function budgets() {
  const e = lis(EX), l = e.budgets;
  return h`${l.length ? l.map((b) => carteBudget(b, e)) : vide("Aucun budget pour cette année.", peut(BUDGETER) ? "Proposez-en un : l'assemblée le vote, puis il s'appelle." : "Le syndic en propose un, l'assemblée le vote.")}
    ${peut(BUDGETER) && h`<section>${ranger("c_budget", "Proposer un budget à l'assemblée", formulaireBudget("c_budget", "Proposer ce budget"))}${ranger("c_budget_repris", "Reprendre un budget déjà voté", formulaireBudget("c_budget_repris", "Inscrire ce budget"))}</section>`}`;
}
function carteBudget(b, e) {
  const [nom, ton] = ETAT_BUDGET[b.etat], repere = b.reserve_minimum_origine === "budget_propose", c = "c_remplacer_budget:" + b.identifiant, appele = e.mouvements.some((m) => m.appel);
  return h`<article class="carte ${b.etat === "propose" ? "travail" : b.etat === "remplace" ? "close" : ""}" data-etat="${b.etat === "remplace" || b.remplace ? "budget_remplace" : ""} budget_vote ${b.reserve_insuffisante ? "reserve_basse" : ""}"><div class="rang"><h2>${nomBudget(b)}</h2>${marque(nom, ton)}</div>
    ${compteLignes(...b.lignes.map((x) => [x.libelle, x.centimes, x.cle && x.cle !== "quotites" && "Clé " + x.cle]), b.reserve_centimes > 0 && ["Pour la réserve", b.reserve_centimes], ["En tout", b.total_centimes + b.reserve_centimes])}
    ${b.reserve_insuffisante && h`<div class="note"><b>La réserve est trop basse.</b><p>La loi demande au moins ${euros(b.reserve_minimum_centimes)} : 5 % des dépenses courantes de ${b.reserve_minimum_exercice}, ${euros(b.reserve_minimum_base_centimes)}. Le budget peut être proposé quand même. Quatre cinquièmes des voix peuvent y renoncer.</p></div>`}
    ${b.nature === "ordinaire" && !b.reserve_insuffisante && (repere ? h`<p class="petit">Repère pour la réserve : ${euros(b.reserve_minimum_centimes)}, soit 5 % de ce budget. Les dépenses de l'année d'avant ne sont pas connues : ce n'est pas le minimum de la loi.</p>` : h`<p class="petit">Réserve demandée par la loi : ${euros(b.reserve_minimum_centimes)}, soit 5 % des dépenses courantes de ${b.reserve_minimum_exercice}.</p>`)}
    ${b.decision_anterieure && h`<p><b>Voté avant KoproGo</b>, à l'assemblée du ${jour(b.decision_anterieure.assemblee_le)} : « ${b.decision_anterieure.intitule} ».</p>${lirePiece("le procès-verbal")}`}${b.motif && h`<p>Il corrige le budget inscrit avant. Motif : ${b.motif}</p>`}${b.etat === "remplace" && h`<p>Un autre budget le corrige. Celui-ci ne s'appelle plus.</p>`}
    ${b.decision_anterieure && b.etat === "vote" && !appele && peut(BUDGETER) && ranger(c, "Corriger ce budget", formulaireBudget(c, "Inscrire le bon budget"))}</article>`;
}
function formulaireBudget(c, bouton) {
  const type = c.split(":")[0], repris = type !== "c_budget", modele = etat.scene.lignes ?? LIGNES_BUDGET, n = etat.nb[c] ?? modele.length;
  return formulaire(c, BUDGETER, bouton, h`<div class="deux quoi">${champ(c, "exercice", "Année", { type: "number", defaut: "2027" })}${champ(c, "nature", "Pour", { choix: { ordinaire: "Dépenses courantes", extraordinaire: "Travaux" } })}</div>`,
    Array.from({ length: n }, (_, i) => h`<div class="deux large">${champ(c, `lignes.${i}.libelle`, `Dépense ${i + 1}`, { defaut: modele[i]?.[0] ?? "" })}${champ(c, `lignes.${i}.centimes`, h`Euros<span class="lu"> pour la dépense ${i + 1}</span>`, { defaut: modele[i]?.[1] ?? "" })}</div>`), h`<div class="boutons"><button type="button" class="bouton" id="plus-${c.replace(/\W/g, "_")}" data-faire="ajouter" data-n="${n}">Ajouter une dépense</button></div>`,
    champ(c, "reserve_centimes", "En plus, pour la réserve", { defaut: "600,00", aide: "Au moins 5 % des dépenses courantes de l'année d'avant. L'écran vous le dira si c'est trop peu." }),
    repris ? h`${champ(c, "decision_anterieure.assemblee_le", "Date de l'assemblée qui l'a voté", { type: "date", defaut: "2026-12-10" })}${champ(c, "decision_anterieure.intitule", "Intitulé dans le procès-verbal", { defaut: "Budget 2027" })}${fichier(c, "Joindre le procès-verbal", "pv-2026.pdf")}` : champ(c, "point", "Point de l'ordre du jour", { choix: { budget: "Voter le budget courant", travaux: "Voter le budget des travaux" } }),
    type === "c_remplacer_budget" && champ(c, "motif", "Ce qui était mal recopié", { long: true, defaut: "", aide: "Tous les copropriétaires le liront." }), repris && type !== "c_remplacer_budget" && h`<p class="petit">Tous les copropriétaires seront prévenus.</p>`);
}

// --- Les contrats ---
const AVIS_CONTRAT = { satisfaisant: "Satisfaisant", a_renegocier: "À renégocier", a_resilier: "À résilier" };
function contrats() {
  const l = liste(CONTRATS);
  return h`${l.length ? l.map(carteContrat) : vide("Aucun contrat inscrit.", "Nettoyage, assurance, entretien : chaque contrat s'inscrit avec sa pièce.")}${peut(CONTRACTER) && h`<section>${ranger("c_contrat", "Inscrire un contrat", formulaireContrat("c_contrat"))}</section>`}`;
}
function carteContrat(x) {
  const c = "c_evaluer:" + x.identifiant, r = "c_remplacer_contrat:" + x.identifiant;
  return h`<article class="carte ${x.remplace_par ? "close" : ""}" data-etat="${x.remplace_par || x.remplace ? "contrat_remplace" : ""}"><div class="rang"><h2>${x.objet}</h2><b class="chiffre">${euros(x.montant_centimes)}</b></div><div class="rang"><span>${x.prestataire.nom}</span>${x.remplace_par ? marque("Remplacé") : x.lie_au_syndic ? marque("Lié au syndic", "attente") : ""}</div><p>${periode(x)}.${x.regulier ? " Contrat régulier." : ""}</p>
    ${x.remplace_par && h`<p>Il était mal saisi. Un autre le remplace, et aucune facture ne s'appuie plus sur lui.</p>`}${x.motif && h`<p>Il en corrige un autre. Motif : ${x.motif}</p>`}${x.alertes.length > 0 && h`<div class="note">${x.alertes.map((t) => h`<p>${t}</p>`)}${x.motif_devis_unique && h`<p><b>Motif :</b> ${x.motif_devis_unique}</p>`}</div>`}
    ${x.evaluation && h`<p><b>Avis du syndic : ${AVIS_CONTRAT[x.evaluation.avis].toLowerCase()}.</b> ${x.evaluation.commentaire}</p>`}${lirePiece("le contrat")}
    ${!x.remplace_par && peut(EVALUER) && gerer(x.identifiant, x.regulier && ranger(c, "Donner un avis pour l'assemblée", formulaire(c, EVALUER, "Enregistrer cet avis", h`<p>L'assemblée le lira avant de voter les comptes.</p>`, champ(c, "avis", "Avis", { choix: AVIS_CONTRAT }), champ(c, "commentaire", "En quelques mots", { long: true, defaut: "Travail soigné, horaires tenus." }))), ranger(r, "Corriger ce contrat", formulaireContrat(r, x)))}</article>`;
}
function formulaireContrat(c, x) {
  return formulaire(c, CONTRACTER, x ? "Inscrire le bon contrat" : "Inscrire ce contrat", champ(c, "objet", "Pour quoi", { defaut: x?.objet ?? "Nettoyage des communs" }), champ(c, "prestataire.nom", "Avec qui", { defaut: x?.prestataire.nom ?? "Nettoyage Exemple" }), h`<div class="deux">${champ(c, "debut", "Du", { type: "date", defaut: "2027-01-01" })}${champ(c, "fin", "au", { type: "date", defaut: "2027-12-31" })}</div>`, champ(c, "montant_centimes", "Montant, en euros", { defaut: "4 800,00" }),
    champ(c, "lie_au_syndic", "Lien avec le syndic", { choix: { non: "Aucun", oui: "C'est le syndic, un proche ou sa société" }, aide: "Avec un lien, l'assemblée doit l'avoir décidé." }), champ(c, "motif_devis_unique", "Un seul devis ? Dites pourquoi", { long: true, defaut: "Deux autres entreprises ont refusé de remettre un prix.", aide: "Demandé au-dessus du montant fixé par l'assemblée. Tous le liront." }), fichier(c, "Joindre le contrat signé", "contrat.pdf"), x && champ(c, "motif", "Ce qui était mal saisi", { long: true, defaut: "", aide: "Tous les copropriétaires le liront." }));
}

// --- Les comptes bancaires et les règles de partage ---
const PERIODE_AG = (p) => { const [m, j] = p.split("-").map(Number); return `${j === 1 ? "1er" : j} ${MOIS[m - 1]}`; };
function regles() {
  const l = liste(REGLES), a = lis("get_acps_acp"), k = l.filter((x) => x.comptes), actuel = l[0], c = "c_comptes";
  const compte = (x) => { const attend = x.utilisables_le > a.lu_au; return h`<div class="carte ${attend ? "travail" : ""}" data-etat="${k.length > 1 ? "nouveau_compte" : ""}"><div class="rang"><h3>${attend ? "Nouveaux comptes" : k.length > 1 && k.some((y) => y.comptes.utilisables_le > a.lu_au) ? "Comptes encore en service" : "Comptes en service"}</h3>${marque(attend ? "Dès le " + jour(x.utilisables_le) : "En service", attend ? "attente" : "bon")}</div><dl class="faits">${fait("Dépenses courantes", parQuatre(x.roulement_iban))}${fait("Réserve", parQuatre(x.reserve_iban))}${fait("Inscrits", "le " + jour(x.inscrits_le))}</dl>${attend && h`<p>Un nouveau compte sert sept jours après son inscription. D'ici là, n'appelez rien.</p>`}${lirePiece("l'attestation de la banque")}</div>`; };
  const montres = k.filter((x, i) => i === 0 || k[i - 1].comptes.utilisables_le > a.lu_au);
  return h`<section><h2>Où payer</h2>${montres.length ? montres.map((x) => compte(x.comptes)) : vide("Aucun compte bancaire inscrit.", "Sans eux, aucun appel ne part.")}
      ${peut(REGLER) && ranger(c, k.length ? "Changer de compte" : "Inscrire les comptes", formulaire(c, REGLER, "Inscrire ces comptes", champ(c, "comptes.roulement_iban", "Compte des dépenses courantes", { defaut: "BE43068999999501" }), champ(c, "comptes.reserve_iban", "Compte de la réserve", { defaut: "BE62510007547061" }), h`<p>Tous les copropriétaires sont prévenus tout de suite. ${k.length ? "Le nouveau compte sert dans sept jours. D'ici là, n'appelez rien." : "Ces premiers comptes servent tout de suite."}</p>`, fichier(c, "Joindre l'attestation de la banque", "attestation-banque.pdf")))}</section>
    ${actuel && h`<section><h2>Qui paie quoi</h2><p>Sans autre règle, chaque lot paie selon ses quotités.</p>${actuel.cles.map((x) => ligneOuverte("Clé " + x.nom, unOuDes(x.lots.length, "lot", "lots"), "Seuls ces lots paient", "", h`<table><thead><tr><th>Lot</th><th class="d">Poids</th></tr></thead><tbody>${x.lots.map((p) => h`<tr><td>${lotDe(p.lot)}</td><td class="d">${nb(p.poids)}</td></tr>`)}</tbody></table>`))}</section>
    <section><h2>Les règles de l'ACP</h2><dl class="faits">${fait("Assemblée annuelle", `du ${PERIODE_AG(actuel.periode_debut)} au ${PERIODE_AG(actuel.periode_fin)}`)}${fait("L'année commence", "le " + PERIODE_AG(actuel.exercice_debut))}${actuel.seuil_concurrence_centimes && fait("Plusieurs devis", `au-dessus de ${euros(actuel.seuil_concurrence_centimes)}`)}</dl>${actuel.clauses_ecartees.map((x) => h`<div class="note"><b>Non appliqué : « ${x.clause} ».</b><p>La loi ne le permet pas.</p><p class="article">Code civil, article ${x.article}</p></div>`)}${lirePiece("le règlement")}</section>`}
    ${peut(REGLER) && h`<section>${ranger("c_regles", "Ajouter une clé ou une règle", formulaire("c_regles", REGLER, "Inscrire cette règle", h`<div class="deux">${champ("c_regles", "cles.0.nom", "Nom de la clé", { defaut: "Ascenseur" })}${champ("c_regles", "effet", "À partir du", { type: "date", defaut: "2027-01-01" })}</div><fieldset class="champ"><legend>Les lots qui paient</legend>${parNumero(liste(LOTS_OP)).map((x) => h`<label class="ligne-choix"><input type="checkbox" name="lot:${x.numero}" ${valeur("c_regles", "lot:" + x.numero, x.nature !== "garage") ? "checked" : ""}><span>${x.numero}</span></label>`)}</fieldset>`,
      champ("c_regles", "seuil_concurrence_centimes", "Plusieurs devis au-dessus de", { defaut: "2 500,00" }), h`<div class="deux">${champ("c_regles", "periode_debut", "Assemblée : du", { defaut: "1er mars" })}${champ("c_regles", "periode_fin", "au", { defaut: "15 mars" })}</div>`, fichier("c_regles", "Joindre le règlement ou les statuts", "reglement.pdf")))}</section>`}`;
}

// --- La situation de départ ---
function depart() {
  const e = lis(EX), r = e.reprise, a = lis("get_acps_acp"), figee = e.etat === "clos" || (etat.scene.figee ?? false), zero = r && !r.compte_roulement_centimes && !r.compte_reserve_centimes && !r.roulement_centimes;
  if (!r) return h`${vide("Rien n'est encore inscrit.", peut(REPRISE) ? "Recopiez les derniers comptes approuvés. Une ACP neuve part de zéro." : "Le syndic l'inscrit d'abord.", "aucune_reprise")}
    ${peut(REPRISE) && h`<section>${ranger("c_reprise", "Recopier les derniers comptes", formulaireReprise("c_reprise"))}${ranger("c_reprise_zero", "Partir de zéro", formulaire("c_reprise_zero", REPRISE, "Inscrire un départ à zéro", h`<p>Pour une ACP neuve : aucun argent, aucune dette. Il faut l'inscrire quand même.</p>`, champ("c_reprise_zero", "date", "Le", { type: "date", defaut: "2027-01-01" }), fichier("c_reprise_zero", "Joindre ce qui le prouve", "statuts.pdf")))}</section>`}`;
  const du = -somme(r.soldes.filter((s) => s.centimes < 0)), avance = somme(r.soldes.filter((s) => s.centimes > 0)), copro = role() === "copro", c = "c_reprise_corrigee", avant = r.roulement_centimes - r.roulement_permanent_centimes;
  if (zero) return h`<div class="note" data-etat="reprise_a_zero"><b>L'ACP est partie de zéro le ${jour(r.date)}.</b><p>Ni argent, ni dette.</p></div>`;
  return h`<p>Le ${jour(r.date)}, selon les comptes repris.</p>${r.remplace && h`<div class="note" data-etat="reprise_remplacee"><b>Elle corrige une première inscription.</b><p>Les dettes déjà payées sont restées.</p></div>${aEcrire("Relire l'ancienne ?", "Le serveur dit qu'une autre reprise existait. Il ne la rend plus : on ne peut pas comparer les deux.")}`}
    <section><h2>Ce que l'ACP avait</h2>${compteLignes(["Compte des dépenses courantes", r.compte_roulement_centimes], ["Compte de la réserve", r.compte_reserve_centimes], r.especes_centimes && ["En caisse", r.especes_centimes], !copro && du > 0 && ["Dû par les copropriétaires", du, r.soldes.filter((s) => s.centimes < 0).map((s) => "Lot " + lotDe(s.lot)).join(", ")], r.autres_creances_centimes && ["Dû par d'autres", r.autres_creances_centimes], !copro && ["En tout", r.compte_roulement_centimes + r.compte_reserve_centimes + r.especes_centimes + du + (r.autres_creances_centimes ?? 0)])}</section>
    <section><h2>À quoi c'était destiné</h2>${compteLignes(["Dépenses courantes (le roulement)", r.roulement_centimes, avant > 0 ? `Dont ${euros(r.roulement_permanent_centimes)} de base. Le reste, ${euros(avant)}, sera rendu à la clôture à qui avait le lot ce jour-là.` : "C'est la base : elle ne se dépense pas."], ["Gros travaux (la réserve)", r.reserve_centimes], r.dettes_centimes && ["Factures à payer", r.dettes_centimes, enFil(r.dettes.map((d) => d.creancier.nom))], !copro && avance > 0 && ["Trop payé par des copropriétaires", avance], !copro && ["En tout", r.roulement_centimes + r.reserve_centimes + r.dettes_centimes + avance])}</section>
    ${(r.manquants.length > 0 || r.charges_ordinaires?.length) && h`<section><h2>Les pièces</h2>${r.charges_ordinaires?.length && h`<dl class="faits montants">${r.charges_ordinaires.map((x) => fait(`Dépenses courantes de ${x.exercice}`, euros(x.centimes)))}</dl>`}${r.manquants.length > 0 && h`<p><b>Il manque :</b> ${enFil(r.manquants)}.</p>`}${lirePiece("les comptes approuvés")}</section>`}
    ${figee ? h`<div class="note" data-etat="reprise_figee"><b>Elle ne se corrige plus.</b><p>${e.etat === "clos" ? "Une année est déjà close." : "Une année est close, ou une vente est confirmée."}</p></div>` : peut(REPRISE) && h`<section>${ranger(c, "Corriger la situation de départ", h`<p>Une nouvelle inscription remplace celle-ci. C'est possible tant qu'aucune année n'est close et qu'aucune vente n'est confirmée.</p>${formulaireReprise(c)}`)}</section>`}`;
}
function formulaireReprise(c) {
  const v = (nom, defaut) => champ(c, nom[0], nom[1], { defaut, aide: nom[2] });
  return formulaire(c, REPRISE, "Inscrire la situation de départ", champ(c, "date", "Situation au", { type: "date", defaut: "2027-01-01" }), h`<h3>Ce que l'ACP a</h3>`, v(["compte_roulement_centimes", "Sur le compte des dépenses courantes"], "2 975,00"), v(["compte_reserve_centimes", "Sur le compte de la réserve"], "12 000,00"), v(["especes_centimes", "En caisse"], "0,00"),
    h`<h3>Ce que les lots doivent</h3><p class="petit">Un moins devant : l'ACP doit au lot.</p><div class="deux">${parNumero(liste(LOTS_OP)).map((x) => champ(c, "solde:" + x.numero, "Lot " + x.numero, { defaut: x.numero === "A2" ? "25,00" : "0,00" }))}</div>`,
    h`<h3>À quoi c'est destiné</h3>`, v(["roulement_centimes", "Roulement, en tout"], "3 000,00"), v(["roulement_permanent_centimes", "Dont la base des derniers comptes approuvés", "Elle ne s'augmente plus ensuite dans cette version."], "3 000,00"), v(["reserve_centimes", "Réserve"], "12 000,00"), h`<h3>Ce que l'ACP doit</h3>`, champ(c, "dettes.0.creancier.nom", "À qui", { defaut: "", aide: "Laissez vide s'il n'y a rien." }), champ(c, "dettes.0.centimes", "Combien, en euros", { defaut: "" }),
    h`<h3>Pour calculer la réserve</h3>`, v(["charges_ordinaires.0.centimes", "Dépenses courantes de 2026", "Vide si vous ne les avez pas."], "12 000,00"), champ(c, "manquants", "Pièces qui manquent", { defaut: "PV de 2023" }), h`<p class="petit">Des travaux déjà appelés et pas encore facturés ne sont pas suivis à part dans cette version.</p>`, fichier(c, "Joindre les comptes approuvés", "comptes-2026.pdf"));
}

// --- Contrôler, puis fermer l'année ---
const AVIS_RAPPORT = { sans_reserve: "Tout est en ordre", avec_reserves: "En ordre, avec des remarques", defavorable: "Pas en ordre" };
function cloture() {
  const e = lis(EX), l = e.rapports ?? [], encours = e.frais_extraordinaires.filter((x) => !x.termine && x.origine !== "charge"), c = "c_clore", clos = e.etat === "clos";
  return h`${clos ? h`<div class="note" data-etat="exercice_clos"><b>L'année ${e.exercice} est close.</b><p>Plus rien ne s'y inscrit. Une facture tardive va dans l'année suivante.</p></div>` : ""}
    <section><h2>Le contrôle de ${e.exercice}</h2>${l.length ? l.map((r) => h`<div class="carte"><div class="rang"><b>${AVIS_RAPPORT[r.avis]}</b>${marque(r.avis === "sans_reserve" ? "Favorable" : r.avis === "defavorable" ? "Défavorable" : "Remarques", r.avis === "sans_reserve" ? "bon" : r.avis === "defavorable" ? "non" : "attente")}</div><p>${r.auteur.nom}, ${MOTS.titre[r.auteur_titre].toLowerCase()}, le ${jour(r.depose_le)}.</p>${lirePiece("le rapport")}</div>`) : h`<p>Aucun rapport déposé.</p>`}
      ${peut(RAPPORTER) && !clos && ranger("c_rapport", "Déposer mon rapport", formulaire("c_rapport", RAPPORTER, "Déposer le rapport", champ("c_rapport", "avis", "Votre avis sur les comptes", { choix: AVIS_RAPPORT }), fichier("c_rapport", "Joindre le rapport signé", "rapport.pdf")))}</section>
    ${clos && e.regularisations ? h`<section><h2>Ce que la clôture a rendu</h2><p>Les appels de l'année, moins les factures. La réserve reste.</p>${tableauLots(e.regularisations)}</section>` : null}${clos && e.frais_extraordinaires.map(travaux)}
    ${!clos && peut(CLORE) && h`<section><h2>Fermer l'année</h2>${formulaire(c, CLORE, `Clore l'année ${e.exercice}`, h`<p>L'assemblée a approuvé les comptes ? Alors chaque lot reçoit, ou doit, la différence entre ses appels et sa part des factures. <b>C'est définitif.</b></p>`, champ(c, "decision", "Décision de l'assemblée", { choix: { comptes: `Approuver les comptes de ${e.exercice}` } }), encours.length > 0 && h`<fieldset class="champ"><legend>Travaux terminés</legend>${encours.map((x) => h`<label class="ligne-choix"><input type="checkbox" name="termine:${x.reference}" ${valeur(c, "termine:" + x.reference, true) ? "checked" : ""}><span>${x.libelle}<small>Reste ${euros(x.reste_centimes)}. Cochés, il est rendu. Non cochés, il est gardé.</small></span></label>`)}</fieldset>`, e.dettes_centimes > 0 && h`<p>Les factures à payer, ${euros(e.dettes_centimes)}, restent dues après la clôture.</p>`)}</section>`}`;
}

Object.assign(PAGES, { comptes, "ma-part": () => lis("get_acps_acp").droits.includes(MA_PART) || lis("get_acps_acp").droits.length === 0 ? maPart() : pageInconnue() });
Object.assign(GESTES, {
  urgence: { fait: "La facture est encodée, avec son motif. Il reste à la valider." },
  c_encoder: { fait: (r) => `Facture encodée : ${euros(r.centimes)}, partagée entre ${unOuDes(r.parts.length, "lot", "lots")}. ${role() === "syndic" ? "Il reste à la valider." : "Le syndic la valide."}` },
  c_crediter: { fait: "La note de crédit est encodée. Il reste à la valider." }, c_valider: { fait: "La facture est validée. L'ACP doit maintenant cette somme." }, c_annuler: { fait: "La facture est annulée. Elle reste lisible." },
  c_payer: { fait: (r) => `${r.centimes < 0 ? "Paiement inscrit" : "Argent reçu"} : ${euros(Math.abs(r.centimes))}, le ${jour(r.date)}.` },
  c_appeler: { fait: "Les appels sont partis. Chaque personne concernée est prévenue." }, c_renvoyer: { fait: "Les appels sont repartis, avec le nouveau compte." },
  c_recevoir: { fait: (r) => `Paiement inscrit : ${euros(r.centimes)}${r.lot ? `, lot ${r.lot}` : ""}.${r.doublon_de ? " Un paiement pareil existe déjà ce jour-là : vérifiez." : ""}` }, c_tiers: { fait: (r) => `Argent inscrit : ${euros(r.centimes)}, ${r.payeur?.nom ?? "autre"}. Aucun lot ne change.` },
  c_virement: { fait: "Le passage d'un compte à l'autre est inscrit. Le total ne change pas." }, c_rembourser: { fait: (r) => `Remboursement inscrit : ${euros(-r.centimes)}, lot ${r.lot}.` },
  c_contrepasser: { fait: "Le paiement est annulé. La personne au nom de qui il était est prévenue. Inscrivez-le maintenant au bon lot." },
  c_budget: { fait: (r) => r.reserve_insuffisante ? "Le budget est proposé. Sa réserve est sous le minimum de la loi : l'assemblée le verra." : "Le budget est proposé. Il attend le vote de l'assemblée.", mauvais: (r) => r.reserve_insuffisante },
  c_budget_repris: { fait: "Le budget est inscrit comme déjà voté. Tous sont prévenus." }, c_remplacer_budget: { fait: "Le bon budget est inscrit. L'ancien reste lisible, tous sont prévenus." },
  c_contrat: { fait: "Le contrat est inscrit." }, c_remplacer_contrat: { fait: "Le bon contrat est inscrit. L'ancien reste lisible." }, c_evaluer: { fait: "Votre avis est enregistré. L'assemblée le lira." },
  c_regles: { fait: "La règle est inscrite." }, c_comptes: { fait: "Les comptes sont inscrits. Tous les copropriétaires sont prévenus." },
  c_reprise: { fait: (r) => `La situation au ${jour(r.date)} est inscrite.` }, c_reprise_zero: { fait: "Le départ à zéro est inscrit." }, c_reprise_corrigee: { fait: "La bonne situation est inscrite. Elle remplace la première." },
  c_rapport: { fait: "Votre rapport est déposé. Les copropriétaires peuvent le lire." }, c_clore: { fait: "L'année est close. L'écart de chaque lot est dans son compte." },
});
