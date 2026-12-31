// Lot 2 : les lots et leurs titulaires, l'acte de base, la vente, la correction des titulaires, le lien du notaire.
const nb = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, " ");
const euros = (c) => `${c < 0 ? "- " : ""}${nb(Math.floor(Math.abs(c) / 100))},${String(Math.abs(c) % 100).padStart(2, "0")} €`;
const LOTS_OP = "get_acps_acp_lots", VENTE_OP = "get_acps_acp_ventes_vente", CONSTATER = "post_acps_acp_ventes_vente_transfert";
const PAGE_LOTS = { "": lesLots, acte: () => acteDeBase(), ecrire: () => ecrireActe("acte_ecrire"), brouillon: () => ecrireActe("acte_brouillon"), modifier: () => ecrireActe("acte_modifier"), saisie: () => ecrireActe("acte_saisie"), vente: () => vente() };
const lots = () => (PAGE_LOTS[etat.vue] ?? lesLots)();
const partDe = (t) => t.numerateur === t.denominateur ? "" : `, ${t.numerateur}/${t.denominateur}`;
const personnesDe = (l) => h`<ul>${l.map((t) => h`<li><b>${t.nom}</b>, ${MOTS.droit[t.droit]}${partDe(t)}</li>`)}</ul>`;
/** A1 avant A2, A2 avant A10. */
const parNumero = (l) => [...l].sort((x, y) => x.numero.localeCompare(y.numero, "fr", { numeric: true }));
const fait = (nom, ce) => ce && h`<div><dt>${nom}</dt><dd>${ce}</dd></div>`;

// --- Lire à une autre date ---
function lireAuneDate(cle, op) {
  return ranger(cle, "Lire à une autre date", h`<form class="saisie" data-cle="${cle}" data-op="${op}" novalidate>${boiteRefus(cle)}${champ(cle, "au", "Jour à lire", { type: "date", defaut: "2027-03-12" })}<button type="submit" class="bouton">Lire ce jour-là</button></form>`);
}
const bandeauDate = (op) => h`<div class="note" data-etat="date_passee"><b>État du ${jour(etat.au[op])}.</b><p>Vous lisez le passé. Rien ne se change ici.</p><div class="boutons"><button type="button" class="bouton" data-faire="aujourdhui" data-lecture="${op}">Revenir à aujourd'hui</button></div></div>`;
const rienCeJour = () => vide("Rien n'est inscrit à cette date.", "Cette ACP n'était pas encore dans KoproGo.");
FAIRE.aujourdhui = (b) => {
  const op = b.dataset.lecture;
  if (etat.avant[op]) etat.lectures[op] = etat.avant[op]; else delete etat.lectures[op];
  delete etat.au[op]; etat.fait = null; LUS = new Set(); dessine(true);
};
/** Le serveur simulé choisit l'état à rendre : avant l'inscription de l'ACP, ou après. */
const aLaDate = (op, avant, apres) => ({ au }) => {
  if (!etat.au[op]) etat.avant[op] = etat.lectures[op];
  etat.au[op] = au; etat.lectures[op] = au < "2026-12-28" ? avant : apres();
};

// --- Les lots ---
function lesLots() {
  const a = lis("get_acps_acp"), l = liste(LOTS_OP), passe = etat.au[LOTS_OP], caches = l.some((x) => !x.titulaires);
  return h`<div class="montre" data-lit="${LOTS_OP}" style="display:grid;gap:12px"><h1>${passe ? "Les lots, ce jour-là" : "Les lots"}</h1>${passe ? bandeauDate(LOTS_OP) : h`<p>Chaque lot, ses titulaires et ses quotités, sur ${nb(a.total_quotites)}.</p>`}
      ${!passe && peut("get_acps_acp_actes_de_base") && h`<div class="boutons"><a class="bouton" href="${lienVers("lots", "acte")}">Lire l'acte de base</a></div>`}
      ${l.length ? parNumero(l).map((x) => carteLot(x, a, passe)) : passe ? rienCeJour() : vide("Aucun lot inscrit.", "Les lots viennent de l'acte de base, une fois validé.")}</div>
    ${!passe && peut("post_acps_acp_participants_demandes") && participants(caches)}
    <section>${lireAuneDate("au", LOTS_OP)}</section>`;
}
function carteLot(x, a, passe) {
  const t = x.titulaires, v = passe ? null : x.vente, seul = t && !t.length, plusieurs = t?.length > 1, id = x.identifiant;
  const mandataire = x.mandataire?.nom;
  const libre = !v || v.etat === "transfere", tient = peut("post_acps_acp_ventes"), inscrit = peut("post_acps_acp_lots_lot_detentions");
  return h`<article class="carte ${v && !libre ? "travail" : ""}" data-etat="${seul ? "lot_sans_titulaire" : ""} ${plusieurs ? "indivision" : ""}"><div class="rang"><h2>${x.numero}</h2><span class="doux">${MOTS.lot[x.nature] ?? x.nature}, ${nb(x.quotites)} quotités</span></div>
    ${t?.length ? personnesDe(t) : seul ? h`<div class="note"><b>Ce lot n'a pas encore de titulaire.</b><p>${x.a_constater ? "Il est entré dans l'acte de base après le premier titre de syndic : le syndic constate ses titulaires, puis l'administratrice confirme." : "L'administratrice les inscrit."}</p></div>` : null}
    ${mandataire && h`<p>Mandataire du lot : ${mandataire}.</p>`}
    ${x.participation_suspendue && h`<div class="note" data-etat="participation_suspendue"><b>La participation de ce lot est suspendue.</b><p>Aucun mandataire n'est désigné, ou sa désignation a pris fin avec un changement de titulaires. Pour rétablir la participation, tous les titulaires désignent un mandataire par écrit, et l'administratrice l'inscrit.</p></div>`}
    ${v && venteEnBref(v)}
    ${!passe && libre && tient && gerer(id, ranger("ouvrir:" + id, "Ouvrir un dossier de vente", formulaireVente("ouvrir:" + id)), ranger("corriger_titulaires:" + id, seul ? "Constater ses titulaires" : "Corriger les premiers titulaires", formulaire("corriger_titulaires:" + id, "post_acps_acp_ventes", "Ouvrir ce dossier",
      h`<p>${seul ? "Pour un lot ajouté à l'acte de base, qui n'a encore personne." : "Pour une personne inscrite à tort au départ. Si le lot a changé de mains depuis, constatez plutôt une vente ou un transfert."} Vous dites ensuite qui, avec une pièce et un motif.</p>`)))}
    ${!passe && inscrit && (seul || plusieurs) && gerer(id, seul && ranger("titulaires:" + id, "Inscrire ses titulaires", formulaireTitulaires("titulaires:" + id)), plusieurs && ranger("mandataire:" + id, mandataire ? "Changer le mandataire" : "Inscrire le mandataire", formulaireMandataire("mandataire:" + id, t)))}</article>`;
}
function venteEnBref(v) {
  const attend = v.etat === "acte_constate";
  return h`<div class="note" data-etat="${attend && v.correction ? "correction_en_attente" : ""}"><b>${v.correction_de_vente ? "Correction de la vente" : v.correction || v.etat === "a_constater" ? "Titulaires" : "Vente"} : ${MOTS.etatVente[v.etat]}</b>
    ${v.acte_le && h`<p>Acte du ${jour(v.acte_le)}.</p>`}${v.acquereurs?.length && !v.correction_de_vente && h`<p>${v.correction ? "Les bons titulaires" : "À qui"} :</p>${personnesDe(v.acquereurs)}`}
    ${v.mentions?.includes("a_refaire") ? h`<p data-etat="constat_a_refaire"><b>À refaire.</b> Le lot a changé depuis ce constat. Il ne se confirme plus : le syndic le refait sur chaque nouveau lot.</p>` : attend && h`<p>Rien ne change avant la confirmation par l'administratrice.</p>`}
    ${v.procuration_a_verifier && h`<p data-etat="procuration_a_verifier"><b>Procuration à vérifier.</b> Le constat ne dit pas la même chose que les procurations inscrites.</p>`}
    ${peut(VENTE_OP) && h`<a href="${lienVers("lots", "vente")}">Ouvrir le dossier</a>`}${attend && lis("get_moi").administrateur && peut("post_acps_acp_lots_lot_detentions") && h`<a href="${lienVers("administration", "ventes")}">Lire et confirmer</a>`}</div>`;
}
function participants(caches) {
  const l = etat.recu.post_acps_acp_participants_demandes?.elements;
  return h`<section><h2>La liste des participants</h2>${l ? h`<ul class="liste">${l.map((p) => h`<li><b>${p.nom}</b><span>${p.adresse}</span><span class="petit">${p.lots.length > 1 ? "Lots" : "Lot"} ${p.lots.join(", ")}, ${nb(p.quotites)} quotités</span></li>`)}</ul>`
    : h`${caches && h`<p>Vous voyez les titulaires de vos lots. Pour joindre les autres, demandez la liste.</p>`}<form class="saisie" data-cle="participants" data-op="post_acps_acp_participants_demandes">${boiteRefus("participants")}<p>Noms, adresses, quotités et lots. <b>Votre demande sera inscrite. Les personnes de la liste la verront.</b></p><div class="boutons"><button type="submit" class="bouton">Demander la liste</button></div></form>`}</section>`;
}
/** Une ligne par personne. « identite » : le syndic écrit ce que dit la pièce. Sinon, l'administratrice cite une fiche. */
function lignesTitulaires(cle, identite, modele = [{}]) {
  const n = etat.nb[cle] ?? modele.length, fiches = identite ? [] : liste("get_personnes");
  const connus = identite ? Object.fromEntries(liste(LOTS_OP).flatMap((x) => x.titulaires ?? []).map((t) => [t.personne, t.nom])) : {};
  return h`${!identite ? h`<div data-lit="get_personnes"><p>${fiches.length ? "Les fiches trouvées sont proposées." : "Personne à ce nom. Inscrivez-la d'abord."}</p><a href="${lienVers("administration", "personnes")}">Chercher ou inscrire une autre personne</a></div>` : null}
    ${Array.from({ length: n }, (_, i) => { const m = modele[i] ?? {}, p = `titulaires.${i}.`; return h`<fieldset class="champ carte"><legend class="lu">Titulaire ${i + 1}</legend><b aria-hidden="true">Titulaire ${i + 1}</b>
      ${identite ? h`${champ(cle, p + "nom", "Nom", { defaut: m.nom ?? "" })}${champ(cle, p + "adresse", "Adresse postale", { defaut: m.adresse ?? "" })}${champ(cle, p + "courriel", "Courriel", { type: "email", defaut: m.courriel ?? "", aide: "Laissez vide si la pièce n'en donne pas : tout partira sur papier." })}${champ(cle, p + "personne", "Déjà copropriétaire ici", { choix: { "": "Non", ...connus }, defaut: m.personne ?? "" })}`
        : champ(cle, p + "personne", "Personne", { choix: Object.fromEntries(fiches.map((f) => [f.identifiant, f.nom])), defaut: fiches[i]?.identifiant })}
      ${champ(cle, p + "droit", "Droit", { choix: MOTS.droit, defaut: m.droit ?? "propriete" })}<div class="part">${champ(cle, p + "numerateur", "Part", { type: "number", defaut: m.numerateur ?? 1 })}${champ(cle, p + "denominateur", "sur", { type: "number", defaut: m.denominateur ?? 1 })}</div></fieldset>`; })}
    <div class="boutons"><button type="button" class="bouton" id="plus-${cle.replace(/\W/g, "_")}" data-faire="ajouter" data-n="${n}">Ajouter une personne</button></div>`;
}
FAIRE.ajouter = (b) => { const f = b.closest("form"), c = f.dataset.cle; etat.saisie[c] = valeursDe(f); etat.nb[c] = +b.dataset.n + 1; dessine(); };
const formulaireTitulaires = (c) => formulaire(c, "post_acps_acp_lots_lot_detentions", "Inscrire ces titulaires", h`<p>Les premiers titulaires portent tout depuis la situation de départ.</p>`, lignesTitulaires(c, false, etat.scene.modele),
  champ(c, "effet", "Titulaires depuis le", { type: "date", defaut: "2027-01-01" }), fichier(c, "Joindre la pièce qui le prouve", "titre-de-propriete.pdf"));
/** Le mandataire peut n'être jamais titulaire du lot (B3) : les fiches trouvées sont proposées aussi. */
const formulaireMandataire = (c, t) => { const l = [...t, ...liste("get_personnes").filter((f) => !t.some((p) => p.personne === f.identifiant)).map((f) => ({ personne: f.identifiant, nom: f.nom, autre: true }))]; return formulaire(c, "post_acps_acp_lots_lot_mandataire", "Inscrire ce mandataire", h`<p>Sur l'écrit de tous les titulaires. Chaque titulaire du lot sera prévenu.</p><fieldset class="champ"><legend>Mandataire</legend>${l.map((p) => h`<label class="ligne-choix"><input type="radio" name="personne" value="${p.personne}" ${valeur(c, "personne", t[0].personne) === p.personne ? "checked" : ""}><span>${p.nom}${p.autre && h`<small>Pas titulaire de ce lot</small>`}</span></label>`)}</fieldset><a href="${lienVers("administration", "personnes")}">Désigner quelqu'un d'autre : chercher ou inscrire sa fiche</a>`,
  champ(c, "effet", "À partir du", { type: "date", defaut: "2027-01-10" }), fichier(c, "Joindre l'écrit des titulaires", "designation.pdf")); };

// --- L'acte de base ---
const enVigueur = (l) => l.find((x) => x.etat === "valide");
function acteDeBase() {
  const a = lis("get_acps_acp"), l = liste("get_acps_acp_actes_de_base"), admin = peut("post_acps_acp_actes_de_base"), courant = enVigueur(l), brouillon = l.some((x) => x.etat === "brouillon");
  return h`<div class="montre" data-lit="get_acps_acp_actes_de_base" style="display:grid;gap:12px"><h1>L'acte de base</h1><p>Les lots et leurs quotités, tels que l'acte authentique les fixe.</p>
      ${l.length ? l.map((x) => carteActe(x, a, courant)) : vide("Aucun acte de base.", admin ? "Écrivez-le depuis l'acte authentique. Il reste un brouillon jusqu'à sa validation." : "L'administratrice l'écrit depuis l'acte authentique.")}</div>
    ${admin && !l.length && h`<div class="boutons"><a class="bouton fort" href="${lienVers("lots", "ecrire")}">Écrire l'acte de base</a></div>`}
    ${admin && courant && !brouillon && h`<section><h2>Changer l'acte</h2><p>L'acte inscrit ne se modifie pas : un nouvel acte le remplace, et les deux se lisent.</p><div class="boutons"><a class="bouton" href="${lienVers("lots", "modifier")}">Inscrire un acte modificatif</a><a class="bouton" href="${lienVers("lots", "saisie")}">Corriger une erreur de saisie</a></div></section>`}
    <a href="${lienVers("lots")}">Voir les lots</a>`;
}
function carteActe(x, a, courant) {
  const b = x.etat === "brouillon", venir = x.etat === "a_venir", f = x.fondement, erreur = f?.nature === "erreur_de_saisie", admin = peut("post_acps_acp_actes_de_base"), c = "valider:" + x.identifiant;
  const etats = b ? "acte_brouillon" : x.etat === "remplace" ? "acte_remplace" : "acte_fige", complet = b && x.ecart === 0;
  const numeros = courant && courant !== x ? new Set(courant.lots.map((y) => y.numero)) : null, neufs = b && numeros ? x.lots.filter((y) => !numeros.has(y.numero) && !y.issu_de?.length) : [];
  const valider = b && admin && formulaire(c, "post_acps_acp_actes_de_base_acte_validation", "Valider cet acte", h`<p>Une fois validé, l'acte ne se modifie plus.</p>`);
  const corriger = b && admin && h`<div class="boutons"><a class="bouton ${complet ? "" : "fort"}" href="${lienVers("lots", "brouillon")}">Corriger le brouillon</a></div>`;
  return h`<article class="carte ${b ? "travail" : x.etat === "remplace" ? "close" : ""}" data-etat="${etats} ${erreur && !b ? "acte_corrige" : ""}"><div class="rang"><h2>${erreur ? "Saisie corrigée" : x.remplace ? "Acte modificatif" : "Acte de base"}</h2>${marque(b ? "Brouillon" : x.etat === "remplace" ? "Remplacé" : venir ? "Pas encore en effet" : "En vigueur", b || venir ? "attente" : x.etat === "remplace" ? "" : "bon")}</div>
    ${b && x.ecart !== 0 && h`<div class="note"><b>${x.ecart < 0 ? `Il manque ${nb(-x.ecart)} quotité${x.ecart < -1 ? "s" : ""}` : `Il y a ${nb(x.ecart)} quotité${x.ecart > 1 ? "s" : ""} de trop`} sur ${nb(x.total)}.</b><p>L'acte ne se valide pas tant que la somme des lots n'est pas juste.</p></div>`}
    ${complet && h`<div class="note" data-etat="acte_a_valider"><b>Ce brouillon attend sa validation.</b><p>${x.par_moi ? "Vous l'avez écrit. Dès qu'un premier syndic a été inscrit, une autre administratrice le valide." : "Comparez-le à l'acte authentique avant de le valider."}</p></div>`}
    ${venir && h`<div class="note" data-etat="acte_a_venir"><b>Validé, pas encore en effet.</b><p>L'ancien acte vaut jusqu'au ${jour(x.effet)}.</p></div>`}
    <dl class="faits">${fait("Effet", `à partir du ${jour(x.effet)}`)}${fait("Quotités", `${nb(x.somme)} sur ${nb(x.total)}`)}${f && fait("Fondement", `${MOTS.fondement[f.nature]}${f.decision ? `, assemblée du ${jour(f.decision.assemblee_le)}, point ${f.decision.rang}` : ""}`)}${f?.motif && fait("Motif", f.motif)}${x.valide_le && fait("Validé", `le ${jour(x.valide_le)}${x.valide_par ? `, par ${x.valide_par.nom}` : ""}`)}${x.associations_partielles && fait("Associations partielles", "oui")}</dl>${x.mentions?.length > 0 && h`<div data-etat="acte_marque">${mentions(x)}</div>`}${laTrace(x)}
    ${lirePiece("l'acte authentique")}
    <details class="ouvrir" ${b || x === courant ? "open" : ""}><summary>Ses ${x.lots.length} lots</summary><table><thead><tr><th>Lot</th><th>Nature</th><th class="d">Quotités</th></tr></thead><tbody>${x.lots.map((y) => h`<tr><td><b>${y.numero}</b>${y.issu_de?.length && h`<br><span class="petit doux">vient de ${y.issu_de.join(" et ")}</span>`}</td><td>${MOTS.lot[y.nature]}</td><td class="d">${nb(y.quotites)}</td></tr>`)}</tbody></table></details>
    ${neufs.length > 0 && h`<div class="note"><b>${neufs.length > 1 ? "Lots neufs" : "Lot neuf"} : ${neufs.map((y) => y.numero).join(", ")}.</b><p>Après le premier titre de syndic, ses premiers titulaires viendront d'un constat du syndic, puis de votre confirmation.</p></div>`}
    ${b && admin && (complet ? h`${valider}${corriger}` : h`${corriger}${gerer(x.identifiant, ranger(c, "Valider quand même", valider))}`)}</article>`;
}
const ECRIRE = {
  acte_ecrire: { titre: "Écrire l'acte de base", op: "post_acps_acp_actes_de_base", bouton: "Enregistrer le brouillon" },
  acte_brouillon: { titre: "Corriger le brouillon", op: "put_acps_acp_actes_de_base_acte", bouton: "Enregistrer le brouillon" },
  acte_modifier: { titre: "Inscrire un acte modificatif", op: "post_acps_acp_actes_de_base", bouton: "Enregistrer le brouillon", vient: true },
  acte_saisie: { titre: "Corriger une erreur de saisie", op: "post_acps_acp_actes_de_base", bouton: "Enregistrer la correction", vient: true },
};
function ecrireActe(c) {
  if (!peut(ECRIRE[c].op)) return pageInconnue();
  const e = ECRIRE[c], a = lis("get_acps_acp"), l = liste("get_acps_acp_actes_de_base"), courant = enVigueur(l), base = c === "acte_brouillon" ? l.find((x) => x.etat === "brouillon") : c === "acte_ecrire" ? null : courant;
  const lignes = etat.scene.saisie_lots ?? base?.lots ?? [{}], n = etat.nb[c] ?? lignes.length;
  return h`<div class="montre" data-lit="get_acps_acp_actes_de_base" style="display:grid;gap:8px"><h1>${e.titre}</h1><p>${c === "acte_saisie" ? "L'acte inscrit ne dit pas ce que dit sa pièce. Recopiez-le juste, sur la même pièce." : c === "acte_modifier" ? "Une décision, un jugement ou les premiers signataires changent l'acte. L'ancien restera lisible." : "Recopiez l'acte authentique. La somme des lots se vérifie à l'enregistrement."}</p></div>
    ${c === "acte_saisie" && lirePiece("l'acte authentique")}
    ${formulaire(c, e.op, e.bouton,
      champ(c, "total", "Total des quotités", { type: "number", defaut: base?.total ?? 1000 }), champ(c, "effet", "Effet à partir du", { type: "date", defaut: etat.scene.effet ?? (c === "acte_saisie" ? "2027-01-01" : base?.effet ?? "2015-06-01") }),
      h`<fieldset class="champ"><legend>Les lots</legend><p class="aide">Videz le numéro d'un lot pour le retirer.${e.vient ? " Un lot garde ses titulaires s'il garde son numéro, ou si vous dites de quel lot il vient." : ""}</p>${Array.from({ length: n }, (_, i) => { const y = lignes[i] ?? {}, p = `lots.${i}.`; return h`<div class="lot-saisi" role="group" aria-label="Lot ${y.numero ?? i + 1}">${champ(c, p + "numero", "Lot", { defaut: y.numero ?? "" })}${champ(c, p + "nature", "Nature", { choix: MOTS.lot, defaut: y.nature ?? "appartement" })}${champ(c, p + "quotites", "Quotités", { type: "number", defaut: y.quotites ?? "" })}${e.vient && h`<div class="vient">${champ(c, p + "issu_de", "Vient de", { defaut: y.issu_de?.join(", ") ?? "" })}</div>`}</div>`; })}</fieldset>
        <div class="boutons"><button type="button" class="bouton" id="plus-${c}" data-faire="ajouter" data-n="${n}">Ajouter un lot</button></div>`,
      h`<div class="champ"><label class="ligne-choix"><input type="checkbox" name="associations_partielles" ${valeur(c, "associations_partielles", base?.associations_partielles) ? "checked" : ""}><span>L'acte crée des associations partielles<small>Permis à partir de vingt lots, sans compter caves, garages et parkings.</small></span></label></div>`,
      c === "acte_modifier" && h`<h2>Ce qui le fonde</h2>${champ(c, "fondement.nature", "Fondement", { choix: { "": "À choisir", decision: MOTS.fondement.decision, decision_anterieure: MOTS.fondement.decision_anterieure, jugement: MOTS.fondement.jugement, premiers_signataires: MOTS.fondement.premiers_signataires } })}${champ(c, "fondement.decision.assemblee_le", "Assemblée du", { type: "date", defaut: "2027-03-12" })}${champ(c, "fondement.decision.rang", "Point numéro", { type: "number", defaut: 1 })}`,
      c === "acte_saisie" ? champ(c, "fondement.motif", "Ce qui était mal recopié", { long: true, aide: "Tous les copropriétaires le liront. Ne nommez personne." }) : fichier(c, "Joindre l'acte authentique", c === "acte_modifier" ? "acte-modificatif.pdf" : "acte-de-base.pdf"))}
    <a href="${lienVers("lots", "acte")}">Revenir à l'acte de base</a>`;
}

// --- La vente d'un lot, ou la correction de ses titulaires ---
const INFORMATIONS = ["fonds_roulement_et_reserve", "arrieres_et_frais", "appels_pour_la_reserve", "procedures_en_cours", "pv_et_decomptes", "dernier_bilan"];
const formulaireVente = (c) => formulaire(c, "post_acps_acp_ventes", "Ouvrir le dossier", h`<p>KoproGo remplit ce qu'il connaît. Vous complétez le reste.</p>`, champ(c, "motif", "Pourquoi", { choix: MOTS.motifVente, defaut: "vente" }), champ(c, "demandeur", "Qui demande", { choix: MOTS.demandeur, defaut: "notaire" }),
  champ(c, "demande", "Ce qui est demandé", { choix: MOTS.demande, defaut: "informations" }), champ(c, "demande_le", "Demande reçue le", { type: "date", defaut: "2027-04-01" }));
const unElement = (e, par) => h`<li><span class="element"><b>${MOTS.element[e.element]}</b>${e.centimes != null && h`<span class="chiffre">${euros(e.centimes)}</span>`}</span>${e.explication && h`<span>${e.explication}</span>`}${e.pieces.length > 0 && (par?.(e) ?? h`<span class="petit">${e.pieces.length > 1 ? e.pieces.length + " pièces jointes" : "Une pièce jointe"}</span>`)}${e.centimes == null && !e.explication && !e.pieces.length && marque("À compléter", "attente")}</li>`;
function vente() {
  const v = lis(VENTE_OP), tient = peut(CONSTATER), dates = v.motif === "correction_d_une_vente", correction = dates || v.motif === "correction_des_titulaires", infos = v.elements.filter((e) => INFORMATIONS.includes(e.element)), releves = v.elements.filter((e) => !INFORMATIONS.includes(e.element));
  const fini = v.etat === "transfere", c = "releves:" + v.identifiant;
  const avant = v.etat === "informations_a_donner" ? v.informations_avant_le : v.etat === "releves_a_donner" ? v.releves_avant_le : null;
  // Tant que rien n'est signé, le dossier d'abord. Une fois l'acte constaté, l'acte d'abord.
  const dossier = v.elements.length > 0 && h`<div class="montre" data-lit="${VENTE_OP}" style="display:grid;gap:14px">
      ${infos.length > 0 && h`<section data-etat="vente_ouverte"><h2>Avant la vente : six informations</h2><ul class="liste">${infos.map((e) => unElement(e))}</ul></section>`}
      ${releves.length > 0 && h`<section data-etat="releves"><h2>Pour l'acte : quatre relevés</h2><ul class="liste">${releves.map((e) => unElement(e))}</ul></section>`}</div>`, acte = dates ? correctionDeVente(v, tient) : correction ? constatDeCorrection(v, tient) : constatDeVente(v, tient), signe = v.etat === "acte_constate" || fini;
  return h`<div class="montre" data-lit="${VENTE_OP}" style="display:grid;gap:14px"><h1>${dates ? "Correction de la vente" : correction ? "Titulaires" : v.motif === "vente" ? "Vente" : "Transfert"} du lot ${v.numero}</h1>
      <p>${marque(MOTS.etatVente[v.etat][0].toUpperCase() + MOTS.etatVente[v.etat].slice(1), fini ? "bon" : "attente")} ${!correction && v.motif !== "vente" && MOTS.motifVente[v.motif]}</p>
      ${v.en_retard && !fini ? h`<div class="note grave" data-etat="vente_en_retard"><b>${v.etat.startsWith("releves") ? "Les relevés" : "Les informations"} : en retard.</b><p>${avant ? `À donner avant le ${jour(avant)}. ${v.etat.startsWith("releves") ? "Trente" : "Quinze"} jours au plus après la demande.` : `Données le ${jour(v.donnees_le)}, après le jour dit.`}</p></div>` : avant && h`<p>À donner avant le <b>${jour(avant)}</b>.</p>`}
      ${v.donnees_le && !v.en_retard && !signe && h`<p data-etat="etape_donnee">Données au demandeur le <b>${jour(v.donnees_le)}</b>.</p>`}</div>
    ${v.demande && h`<div class="montre" data-lit="${VENTE_OP}"><dl class="faits" data-etat="demande_du_dossier">${fait("Demandé par", MOTS.demandeur[v.demandeur])}${fait("Ouvert pour", MOTS.demande[v.demande])}${fait("Première demande le", jour(v.demande_le))}</dl></div>`}
    ${signe ? acte : dossier}
    ${tient && !correction && avant && completer(v)}
    ${tient && !correction && !fini && lienVente(v)}
    ${!correction && tient && !releves.length && !fini && v.etat !== "acte_constate" && h`<section><h2>L'acte approche</h2>${ranger(c, "Noter la demande des relevés", formulaire(c, "post_acps_acp_ventes", "Préparer les relevés", h`<p>Quatre relevés, à donner dans les trente jours.</p>`, champ(c, "demandeur", "Qui demande", { choix: MOTS.demandeur, defaut: "notaire" }), champ(c, "demande_le", "Demande reçue le", { type: "date", defaut: "2027-05-15" })))}</section>`}
    ${signe ? dossier : acte}
    <a href="${lienVers("lots")}">Voir les lots</a>`;
}
const aCompleter = (e) => e.centimes == null && !e.explication && !e.pieces.length;
/** Le syndic complète ce que KoproGo ne sait pas. Il dit le jour où il l'a remis, sauf au notaire, qui a son lien. */
function completer(v) {
  const c = "completer:" + v.identifiant, l = v.elements.filter(aCompleter);
  return h`<section>${l.length > 0 && h`<h2>Il manque ${unOuDes(l.length, "réponse", "réponses")}</h2>`}${ranger(c, l.length ? "Compléter le dossier" : "Dire que c'est donné", formulaire(c, "post_acps_acp_ventes", "Enregistrer",
    l.map((e) => h`<fieldset class="champ carte"><legend class="lu">${MOTS.element[e.element]}</legend><b aria-hidden="true">${MOTS.element[e.element]}</b>${champ(c, "explication:" + e.element, "Votre explication", { long: true, aide: "Ou un montant, ou une pièce." })}${champ(c, "euros:" + e.element, "Montant, en euros", {})}</fieldset>`),
    champ(c, "donnees_le", "Remis au demandeur le", { type: "date", aide: "Laissez vide si ce n'est pas encore remis. Pour un notaire, créez plutôt le lien." })))}</section>`;
}
function lienVente(v) {
  const r = etat.recu.post_acps_acp_ventes_vente_lien, c = "lien_notaire:" + v.identifiant, actif = v.lien_expire_le, etape = v.elements.some((e) => !INFORMATIONS.includes(e.element)) ? "releves" : "informations", utiles = v.elements.filter((e) => INFORMATIONS.includes(e.element) === (etape === "informations"));
  return h`<section><h2>Le lien du notaire</h2>${r && etat.fait?.op === "post_acps_acp_ventes_vente_lien" && h`<div class="carte travail" data-etat="lien_du_notaire"><b>Copiez ce lien maintenant.</b><p>Il ne sera plus montré.</p><p class="cle-secrete" style="overflow-wrap:anywhere">${r.adresse}</p></div>`}
    ${actif && h`<p>Un lien est ouvert jusqu'au ${jour(actif)}. ${v.lien_ouvertures ? `Il a été ouvert ${v.lien_ouvertures} fois.` : "Il n'a pas encore été ouvert."}</p><form data-cle="retirer_lien" data-op="delete_acps_acp_ventes_vente_lien" class="saisie">${boiteRefus("retirer_lien")}<div class="boutons"><button type="submit" class="bouton">Retirer ce lien</button></div></form>`}
    ${ranger(c, actif ? "Remplacer le lien" : "Créer un lien", formulaire(c, "post_acps_acp_ventes_vente_lien", "Créer le lien", h`<p>Le notaire lira ce dossier seul, tel qu'il est maintenant, sans compte. ${actif ? "L'ancien lien ne servira plus." : ""}</p>`,
      champ(c, "expire_le", "Valable jusqu'au", { type: "date", defaut: etape === "releves" ? "2027-06-10" : "2027-05-01", aide: "Trente jours au plus." }), h`<fieldset class="champ"><legend>${MOTS.demande[etape]}</legend>${utiles.map((e) => h`<label class="ligne-choix"><input type="checkbox" name="element:${e.element}" ${valeur(c, "element:" + e.element, true) ? "checked" : ""}><span>${MOTS.element[e.element]}</span></label>`)}</fieldset>`,
      utiles.filter(aCompleter).map((e) => champ(c, "explication:" + e.element, `${MOTS.element[e.element]} : votre explication`, { long: true, aide: "Demandée sans montant ni pièce." })),
      h`<div class="champ"><label class="ligne-choix"><input type="checkbox" name="participants" ${valeur(c, "participants", etat.scene.participants) ? "checked" : ""}><span>Le notaire a demandé la liste des participants<small>Cette demande sera inscrite.</small></span></label></div>`))}</section>`;
}
const assemblees = () => liste("get_acps_acp_assemblees");
const assembleeDu = (id) => { const x = peut("get_acps_acp_assemblees") && assemblees().find((y) => y.identifiant === id); return x ? `Assemblée du ${jour(x.le)}` : "Une assemblée"; };
const lesBonnesDates = (d) => h`${d.compromis_le && fait("Compromis", jour(d.compromis_le))}${d.acte_le && fait("Acte", jour(d.acte_le))}${d.jouissance_le && fait("Jouissance", jour(d.jouissance_le))}`;
/** L'ancienne date à côté de la bonne. */
const datesCompares = (avant, apres) => h`<table><thead><tr><th>Date</th><th>Inscrite</th><th>Bonne</th></tr></thead><tbody>${[["Compromis", "compromis_le"], ["Acte", "acte_le"], ["Jouissance", "jouissance_le"]].filter(([, k]) => avant[k] || apres[k]).map(([n, k]) => h`<tr><td>${n}</td><td>${avant[k] ? jour(avant[k]) : "aucune"}</td><td>${avant[k] === apres[k] ? "la même" : h`<b>${apres[k] ? jour(apres[k]) : "aucune"}</b>`}</td></tr>`)}</tbody></table>`;
const faitsDuConstat = (k) => h`<dl class="faits">${k.compromis_le && fait("Compromis", jour(k.compromis_le))}${k.acte_le && fait("Acte", jour(k.acte_le))}${k.jouissance_le && fait("Jouissance", jour(k.jouissance_le))}${k.acquereurs && fait("À qui", personnesDe(k.acquereurs))}${k.assemblees_avant_acte?.map((x) => fait(assembleeDu(x.assemblee), x.acheteur_avait_procuration ? "l'acheteur avait procuration" : "l'acheteur n'avait pas procuration"))}${k.accord_contraire && fait("Accord", "vendeur et acheteur ont convenu d'autre chose, sans effet sur les comptes")}</dl>`;
function constatDeVente(v, tient) {
  const attend = v.etat === "acte_constate", c = "constater:" + v.identifiant, s = "sans_suite:" + v.identifiant, r = v.transfert ?? (v.etat === "transfere" ? null : etat.recu[CONSTATER]);
  const form = tient && formulaireConstat(c, v), titre = attend ? "Remplacer ce constat" : "Constater l'acte";
  return h`${v.acte_le && h`<section data-lit="${VENTE_OP}"><h2>L'acte</h2><div class="carte">${attend ? h`<p><b>Ce constat attend l'administratrice.</b> D'ici là, le lot garde ses titulaires.</p>` : h`<p><b>Le transfert est confirmé.</b> Son constat ne se remplace plus.</p>`}${faitsDuConstat(v)}${lirePiece("l'acte de vente")}</div></section>`}
    ${r?.calcul && r.acte_le && montants(r)}
    ${tient && v.etat !== "transfere" && h`<section>${!attend && h`<h2>L'acte est signé</h2>`}${attend ? gerer(v.identifiant, ranger(c, titre, form), ranger(s, "Dire sans suite", formulaireSansSuite(s))) : ranger(c, titre, form)}</section>`}
    ${tient && v.etat === "transfere" && h`<section><h2>Quelque chose est faux ?</h2><p>Une vente confirmée ne s'efface pas. Une correction s'y ajoute, et les deux restent lisibles.</p>${ranger("ouvrir_correction:" + v.identifiant, "Corriger une date ou une procuration", formulaire("ouvrir_correction:" + v.identifiant, "post_acps_acp_ventes", "Ouvrir la correction", h`<p>Vous direz ensuite les bonnes dates. L'administratrice confirmera.</p>`))}<a href="${lienVers("lots")}">Le lot est à une autre personne : choisir le lot</a></section>`}
    ${(v.constats_remplaces || v.constats_sans_suite) && h`<section><h2>Constats précédents</h2>${v.constats_sans_suite?.map((k) => h`<div class="carte close" data-etat="vente_sans_suite"><div class="rang"><b>Sans suite</b>${marque(jour(k.constate_le))}</div><p>${k.motif}</p></div>`)}
      ${v.constats_remplaces?.map((k) => h`<div class="carte close" data-etat="constat_remplace"><div class="rang"><b>Constat du ${jour(k.constate_le)}</b>${marque("Remplacé")}</div><p class="petit">Remplacé le ${jourHeure(k.remplace_le)}.</p>${faitsDuConstat(k)}</div>`)}</section>`}`;
}
const montants = (r) => h`<section><h2>Ce qui changera à la confirmation</h2><dl class="faits montants">${fait("Roulement rendu", euros(r.roulement_rembourse_centimes))}${fait("Roulement appelé", euros(r.roulement_appele_centimes))}${fait("Appels qui passent", euros(r.appels_passes_centimes))}${fait("Charges du vendeur", euros(r.charges_sortant_centimes))}${fait("Charges de l'acheteur", euros(r.charges_entrant_centimes))}${r.reserve_inchangee && fait("Réserve", "elle reste à l'ACP")}</dl>
    <details class="ouvrir"><summary>De quoi c'est fait</summary><p>${r.calcul}</p></details>
    ${r.procurations_a_verifier?.map((p) => h`<div class="note" data-etat="procuration_a_verifier"><b>Procuration à vérifier.</b><p>Pour l'assemblée du ${jour(p.tenue_le)}, vous dites que l'acheteur ${p.acheteur_avait_procuration ? "avait" : "n'avait pas"} procuration. Les procurations inscrites disent le contraire. Un nom écrit autrement peut suffire. Le constat est inscrit : remplacez-le s'il est faux.</p></div>`)}</section>`;
function formulaireConstat(c, v) {
  const l = assemblees().filter((x) => x.etat === "close"), ida = [{ nom: "Ida Exemple", adresse: "Rue Neuve 3, 1000 Bruxelles", courriel: "ida@exemple.invalid" }];
  return formulaire(c, CONSTATER, "Inscrire ce constat", h`<div class="note"><b>Choisissez bien la pièce.</b><p>L'avis du notaire suffit. Sinon, l'acte avec le prix masqué. L'administratrice la lira.</p></div>`, fichier(c, "Joindre l'avis ou l'acte", "avis-du-notaire.pdf"),
    champ(c, "compromis_le", "Compromis du", { type: "date", defaut: v.motif === "vente" ? "2027-04-10" : "", aide: "Exigé pour une vente. Laissez vide pour un décès." }), champ(c, "acte_le", "Acte du", { type: "date", defaut: "2027-06-15" }), champ(c, "jouissance_le", "Jouissance à partir du", { type: "date", defaut: "2027-06-15", aide: "Les charges ordinaires se partagent ce jour-là." }),
    h`<h3>À qui passe le lot</h3>`, lignesTitulaires(c, true, etat.scene.modele ?? ida),
    h`<h3>Les assemblées entre le compromis et l'acte</h3><p class="petit" data-lit="get_acps_acp_assemblees">${l.length ? "Pour chacune : l'acheteur y avait-il procuration du vendeur ? Cela dit qui porte les travaux qu'elle a décidés." : "Aucune assemblée tenue n'est inscrite."}</p>`, l.map((x) => champ(c, "assemblee:" + x.identifiant, `Assemblée du ${jour(x.le)}`, { choix: { "": "Pas entre les deux dates", oui: "L'acheteur avait procuration", non: "L'acheteur n'avait pas procuration" } })),
    h`<div class="champ"><label class="ligne-choix"><input type="checkbox" name="accord_contraire" ${valeur(c, "accord_contraire", false) ? "checked" : ""}><span>Vendeur et acheteur ont convenu d'autre chose<small>C'est noté. Les comptes de l'ACP ne changent pas.</small></span></label></div><p class="petit">Vérifiez les dates et les procurations. Une fois la vente confirmée, il faudra une correction, à confirmer elle aussi. ${lis("get_acps_acp").reprise_inscrite === false ? "La situation de départ n'est pas encore inscrite : la confirmation l'attendra." : ""}</p>`);
}
const formulaireSansSuite = (c) => formulaire(c, CONSTATER, "Dire sans suite", h`<p>Plus rien ne sera à confirmer. Le dossier reste ouvert.</p>`, champ(c, "motif", "Pourquoi", { long: true, aide: "Ne nommez personne. " + OUBLI }));
/** Une vente confirmée, dont une date ou une procuration était fausse (C8). Les personnes ne changent pas. */
function correctionDeVente(v, tient) {
  const k = v.correction_de_vente, c = "constater_dates:" + v.identifiant, s = "sans_suite:" + v.identifiant, l = assemblees().filter((x) => x.etat === "close"), fini = v.etat === "transfere";
  const form = tient && formulaire(c, CONSTATER, "Inscrire ce constat", h`<p>Relisez toutes les dates dans l'acte, les justes aussi.</p>`, champ(c, "compromis_le", "Compromis du", { type: "date", defaut: "2027-04-10" }), champ(c, "acte_le", "Acte du", { type: "date", defaut: "2027-06-15" }), champ(c, "jouissance_le", "Jouissance à partir du", { type: "date", defaut: "2027-07-01" }),
    l.map((x) => champ(c, "assemblee:" + x.identifiant, `Assemblée du ${jour(x.le)}`, { choix: { "": "Pas entre les deux dates", oui: "L'acheteur avait procuration", non: "L'acheteur n'avait pas procuration" } })), fichier(c, "Joindre l'avis ou l'acte", "avis-du-notaire.pdf"), champ(c, "motif", "Pourquoi", { long: true, aide: "Ne nommez personne. " + OUBLI }));
  return h`${k ? h`<section data-lit="${VENTE_OP}" data-etat="correction_de_vente"><h2>Le constat</h2><div class="carte">${fini ? h`<p><b>La correction est confirmée.</b> La première inscription reste lisible.</p>` : h`<p><b>Ce constat attend l'administratrice.</b> D'ici là, rien ne change.</p>`}${datesCompares(k.avant, k)}${k.motif && h`<p><b>Motif :</b> ${k.motif}</p>`}${mentions(k)}${k.appels_passes_centimes !== 0 && h`<dl class="faits montants">${fait("Appels qui passent", euros(k.appels_passes_centimes))}</dl>`}<p>${k.calcul}</p>${lirePiece("l'acte de vente")}${laTrace(k)}</div></section>` : h`<p>Ce dossier attend votre constat : les bonnes dates.</p>`}
    ${(v.ecritures_correctives ?? k?.ecritures_correctives)?.length > 0 && h`<section><h2>${fini ? "Ce que l'année close a changé" : "Ce qui changera dans une année close"}</h2>${(v.ecritures_correctives ?? k.ecritures_correctives).map((x) => uneEcriture(x, [], false))}</section>`}
    ${tient && !fini && h`<section>${k ? gerer(v.identifiant, ranger(c, "Remplacer ce constat", form), ranger(s, "Dire sans suite", formulaireSansSuite(s))) : ranger(c, "Dire les bonnes dates", form)}</section>`}`;
}
function constatDeCorrection(v, tient) {
  const k = v.correction ?? (etat.recu[CONSTATER]?.titulaires ? etat.recu[CONSTATER] : null), c = "constater_correction:" + v.identifiant, s = "sans_suite:" + v.identifiant, nadia = [{ nom: "Nadia Exemple", adresse: "Rue des Tilleuls 1, 1000 Bruxelles", personne: "0193f0a1-7c00-7000-8000-000000000002" }];
  const form = tient && formulaire(c, CONSTATER, "Inscrire ce constat", h`<p>Dites tous les bons titulaires, ceux qui étaient justes aussi. La correction vaut depuis la première inscription.</p>`, lignesTitulaires(c, true, etat.scene.modele ?? nadia), fichier(c, "Joindre ce qui le prouve", "titre-de-propriete.pdf"), champ(c, "motif", "Pourquoi", { long: true, aide: "Ne nommez personne. " + OUBLI }));
  return h`${k ? h`<section data-lit="${VENTE_OP}" data-etat="correction_en_attente"><h2>Le constat</h2><div class="carte">${v.etat === "transfere" ? h`<p><b>La correction est confirmée.</b></p>` : h`<p><b>Ce constat attend l'administratrice.</b> D'ici là, rien ne change.</p>`}${personnesDe(k.titulaires)}<dl class="faits">${fait("Depuis le", jour(k.effet))}${fait("Motif", k.motif)}</dl><dl class="faits montants">${fait("Solde de départ qui passe", euros(k.solde_de_depart_centimes))}${fait("Appels qui passent", euros(k.appels_passes_centimes))}</dl><p>${k.calcul}</p>${lirePiece("la pièce de la correction")}</div></section>` : h`<p>Ce dossier attend votre constat : les bons titulaires, et ce qui le prouve.</p>`}
    ${tient && v.etat !== "transfere" && h`<section>${k ? gerer(v.identifiant, ranger(c, "Remplacer ce constat", form), ranger(s, "Dire sans suite", formulaireSansSuite(s))) : ranger(c, "Constater les titulaires", form)}</section>`}
    ${v.corrections_remplacees && h`<section><h2>Constats précédents</h2>${v.corrections_remplacees.map((x) => h`<div class="carte close" data-etat="constat_remplace"><div class="rang"><b>Constat du ${jour(x.constate_le)}</b>${marque("Remplacé")}</div>${personnesDe(x.titulaires)}<p>${x.motif}</p></div>`)}</section>`}`;
}

// --- Confirmer, côté administratrice ---
ADMIN.acte = () => acteDeBase();
ADMIN.ventes = () => {
  const l = liste(LOTS_OP).filter((x) => x.vente?.etat === "acte_constate" && x.vente.constat);
  return h`<div class="montre" data-lit="${LOTS_OP}" style="display:grid;gap:12px"><h1>Ventes et titulaires à confirmer</h1>${l.length ? parNumero(l).map(aConfirmer) : vide("Rien à confirmer.", "Quand le syndic constate une vente ou une correction, elle attend ici.")}</div><a href="${lienVers("administration", "acp")}">Revenir à l'ACP</a>`;
};
/** Des dates à confirmer. L'administratrice ne reçoit ni montant, ni motif. */
function datesAConfirmer(x) {
  const v = x.vente, d = v.dates_a_confirmer, c = "confirmer_dates:" + x.identifiant;
  return h`<article class="carte travail" data-etat="dates_a_confirmer"><h2>Correction de la vente du lot ${x.numero}</h2><p>Les titulaires ne changent pas. Des dates déjà confirmées étaient fausses.</p>${datesCompares({ acte_le: d.acte_inscrit_le, jouissance_le: d.jouissance_inscrite_le }, d)}<p>Procurations : <b>${d.procurations_changees ? "elles changent aussi" : "elles ne changent pas"}</b>.</p>${lirePiece("l'acte de vente")}
    ${formulaire(c, "post_acps_acp_lots_lot_detentions", "Confirmer cette correction", h`<p>Relisez les bonnes dates dans la pièce.</p>`)}</article>`;
}
function aConfirmer(x) {
  if (x.vente.dates_a_confirmer) return datesAConfirmer(x);
  const a = lis("get_acps_acp"), v = x.vente, c = "confirmer_vente:" + x.identifiant, fiches = liste("get_personnes"), inconnus = v.acquereurs.filter((q) => !q.personne), efface = inconnus.length > 0 && !v.a_inscrire;
  return h`<article class="carte travail" data-etat="${v.correction ? "correction_en_attente" : "vente_a_confirmer"}"><h2>${v.correction ? "Titulaires" : "Vente"} du lot ${x.numero}</h2>
    <p>${x.titulaires?.length ? h`Titulaire aujourd'hui : ${x.titulaires.map((t) => t.nom).join(" et ")}.` : "Ce lot n'a pas encore de titulaire."}</p>${v.acte_le && h`<p>Acte du ${jour(v.acte_le)}.</p>`}
    ${lirePiece(v.correction ? "la pièce de la correction" : "l'acte de vente")}
    ${v.procuration_a_verifier && h`<div class="note" data-etat="procuration_a_verifier"><b>Procuration à vérifier.</b><p>Le constat ne dit pas la même chose que les procurations inscrites. Vous pouvez confirmer. En cas de doute, demandez d'abord au syndic.</p></div>`}
    ${a.reprise_inscrite === false && h`<div class="note" data-etat="reprise_attendue"><b>La situation de départ n'est pas inscrite.</b><p>Le syndic l'inscrit d'abord, même à zéro. D'ici là, rien ne se confirme.</p></div>`}
    <h3>1. Les personnes du constat</h3><div data-etat="personnes_du_constat">${personnesDe(v.acquereurs)}</div>
    ${v.a_inscrire?.map((p) => h`<dl class="faits">${fait("Adresse", p.adresse)}${fait("Courriel", p.courriel ?? "aucun, tout partira sur papier")}</dl>`)}
    ${efface && h`<div class="note" data-etat="coordonnees_effacees"><b>L'adresse et le courriel ont été effacés.</b><p>Quatre-vingt-dix jours sont passés depuis le constat. Demandez au syndic de le remplacer.</p></div>`}
    ${inconnus.length ? montre("get_personnes", fiches.length ? h`<p data-etat="fiche_proposee"><b>${fiches[0].nom}</b> a une fiche. ${etatDeFiche(fiches[0])}.</p>` : efface ? h`<p>Aucune fiche à ce nom.</p>` : h`<p>Pas encore de fiche à ce nom.</p>${formulaire("inscrire_fiche", "post_personnes", "Inscrire cette personne", h`<p>La fiche reprend le nom, l'adresse et le courriel du constat.</p>`)}`) : h`<p>${v.acquereurs.length > 1 ? "Ces personnes ont déjà une fiche." : "Cette personne a déjà une fiche."}</p>`}
    <h3>2. ${v.correction ? "La correction" : "La vente"}</h3>${inconnus.length && !fiches.length ? h`<p class="doux">Il faut d'abord la fiche.</p>` : formulaire(c, "post_acps_acp_lots_lot_detentions", v.correction ? "Confirmer ces titulaires" : "Confirmer cette vente",
      v.correction ? h`<p>Ces titulaires valent depuis leur première inscription, le <b>${jour(v.effet)}</b>.</p>` : h`<p>Relisez les dates et la procuration dans la pièce. Après votre confirmation, il faudra une correction, à confirmer elle aussi.</p>`)}</article>`;
}

// --- Le dossier du notaire, sans compte ---
function lienDuNotaire() {
  const d = lis("get_liens_jeton"), nomDes = (e) => h`<span>${e.pieces.map((i) => { const p = d.documents.find((x) => x.identifiant === i); return !p ? null : p.retiree_le ? h`<span class="doux">Pièce retirée le ${jour(p.retiree_le)}</span>` : h`<button type="button" class="lien" data-faire="piece" data-par="get_liens_jeton" data-nom="${p.nom}">Ouvrir ${p.nom}</button>`; })}</span>`;
  return h`<div class="montre" data-lit="get_liens_jeton" style="display:grid;gap:20px"><div><p class="enseigne">KoproGo</p><h1>${d.acp}, lot ${d.lot}</h1><p>${MOTS.demande[d.etape]}, pour le notaire. Ce dossier est celui du jour où le lien a été créé.</p></div>
    <dl class="faits montants">${fait("Roulement de l'ACP", euros(d.roulement_centimes))}${fait("Réserve de l'ACP", euros(d.reserve_centimes))}${fait("Arriérés du lot", euros(d.arrieres_centimes))}</dl>
    <section><h2>${MOTS.demande[d.etape]}</h2><ul class="liste">${d.elements.map((e) => unElement(e, nomDes))}</ul></section>
    ${d.litiges.length > 0 && h`<section><h2>Actions en justice</h2><ul class="liste">${d.litiges.map((x) => h`<li><b>${x.objet}</b><span>Demande de départ faite par ${x.role === "demandeur" ? "l'ACP" : "l'autre partie"}, pour ${euros(x.montant_centimes)}.</span>${x.numero_de_role && h`<span class="petit">Rôle ${x.numero_de_role}</span>`}<span class="petit">${AVOCAT}</span></li>`)}</ul></section>`}
    ${d.participants && h`<section><h2>Les participants</h2><ul class="liste">${d.participants.map((p) => h`<li><b>${p.nom}</b><span>${p.adresse}</span><span class="petit">Lot ${p.lots.join(", ")}, ${nb(p.quotites)} quotités</span></li>`)}</ul></section>`}</div>`;
}
/** Lien fini, retiré ou inconnu : la même page, sans dire lequel. */
const lienFini = (c) => c.code === "trop_d_essais" ? h`<p class="enseigne">KoproGo</p><h1>Attendez un peu</h1><div class="refus" role="alert" data-refus="get_liens_jeton" data-etat="attente_essais">${texteDuRefus(c)}</div><div class="boutons"><button type="button" class="bouton" data-faire="relire">Recommencer</button></div>` : h`<p class="enseigne">KoproGo</p><h1>Ce lien ne s'ouvre pas</h1><div class="refus" role="alert" data-refus="get_liens_jeton" data-etat="lien_retire">${texteDuRefus(c)}</div>`;

// Ce que chaque geste répond quand il réussit. « avant » : ce que le serveur simulé rend ensuite, sauf si la scène dit autre chose.
const ensuite = (op, ref) => () => { etat.lectures[op] = ref; };
Object.assign(GESTES, {
  au: { rend: "200/autre_titre", fait: "Voici ce jour-là.", avant: aLaDate(LOTS_OP, "@lots_aucun", () => PERSONNES[etat.scene.qui][LOTS_OP]) },
  au_titres: { fait: "Voici ce jour-là.", avant: aLaDate("get_acps_acp_titres", "@titres_vide", () => "@titres_au_12_mars") },
  participants: { fait: "Voici la liste. Votre demande est inscrite." },
  titulaires: { fait: "Les titulaires sont inscrits." },
  mandataire: { fait: "Le mandataire est inscrit. Chaque titulaire du lot est prévenu." },
  acte_ecrire: { fait: "Le brouillon est enregistré.", vers: ["lots", "acte"] }, acte_brouillon: { fait: "Le brouillon est corrigé.", vers: ["lots", "acte"] },
  acte_modifier: { fait: "Le brouillon est enregistré. L'acte en vigueur ne change pas encore.", vers: ["lots", "acte"] }, acte_saisie: { fait: "La correction est enregistrée en brouillon. Elle attend sa validation.", vers: ["lots", "acte"] },
  valider: { fait: "L'acte est validé. Il ne se modifie plus." },
  ouvrir: { rend: "201/vente", fait: "Le dossier est ouvert.", vers: ["lots", "vente"], avant: ensuite(VENTE_OP, "200/informations") },
  releves: { rend: "201/vente", fait: "La demande est notée. Les relevés sont préparés.", avant: ensuite(VENTE_OP, "@vente_releves") },
  completer: { rend: "200/complement", fait: "Le dossier est complété.", avant: ensuite(VENTE_OP, "@vente_completee") },
  corriger_titulaires: { rend: "201/correction", fait: "Le dossier est ouvert. Il attend votre constat.", vers: ["lots", "vente"], avant: ensuite(VENTE_OP, "@correction_ouverte") },
  lien_notaire: { fait: "Le lien est créé.", avant: ensuite(VENTE_OP, "@vente_avec_lien") }, retirer_lien: { fait: "Le lien est retiré. Il ne s'ouvre plus.", avant: ensuite(VENTE_OP, "200/informations") },
  constater: { rend: "201/avec_procuration", fait: "Le constat est inscrit. L'administratrice doit le confirmer.", avant: ensuite(VENTE_OP, "200/acte_constate") },
  sans_suite: { rend: "200/sans_suite", fait: "C'est sans suite. Rien n'est plus à confirmer.", avant: ensuite(VENTE_OP, "200/sans_suite") },
  constater_correction: { rend: "201/correction", fait: "Le constat est inscrit. L'administratrice doit le confirmer.", avant: ensuite(VENTE_OP, "@correction_constatee") },
  ouvrir_correction: { rend: "201/correction_de_vente", fait: "La correction est ouverte. Elle attend votre constat.", avant: ensuite(VENTE_OP, "@vente_a_corriger") },
  constater_dates: { rend: "201/correction_de_vente", fait: "Le constat est inscrit. L'administratrice doit le confirmer.", avant: ensuite(VENTE_OP, "@vente_dates_constatees") },
  confirmer_dates: { fait: "C'est confirmé. Les bonnes dates valent, les anciennes restent lisibles.", avant: ensuite(LOTS_OP, "@lots_apres_vente") },
  confirmer_vente: { fait: "C'est confirmé. Les titulaires ont changé.", avant: ensuite(LOTS_OP, "@lots_apres_vente") },
});
