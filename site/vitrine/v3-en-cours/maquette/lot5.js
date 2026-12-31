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
/** Le tri est fait par le serveur, sur toute la liste. Une sorte fermée au lecteur et une sorte sans pièce se ressemblent : la liste est vide. */
function lesPieces() {
  const premiere = lis(PIECES), autre = etat.suite || etat.vue ? etat.scene.suite && reponseDe(PIECES, etat.scene.suite).corps : null, l = [...premiere.elements, ...(autre?.elements ?? [])], encore = (autre ?? premiere).suivant;
  const voulue = etat.vue, vues = voulue ? l.filter((p) => p.nature === voulue) : l, natures = Object.keys(MOTS.nature).sort((x, y) => MOTS.nature[x].localeCompare(MOTS.nature[y], "fr"));
  return h`<section class="montre" data-lit="${PIECES}" style="display:grid;gap:12px"><h2>Les pièces</h2>${DIT_DU_DOSSIER[role()] && h`<p>${DIT_DU_DOSSIER[role()]}</p>`}
    ${(l.length > 1 || voulue) && h`<div class="champ"><label for="tri">Montrer</label><select id="tri" data-tri><option value="">Toutes les pièces</option>${natures.map((n) => h`<option value="${n}" ${n === voulue ? "selected" : ""}>${MOTS.nature[n]}</option>`)}</select></div>`}
    ${vues.length ? h`<ul class="liste">${vues.map(unePiece)}</ul>` : voulue ? vide("Aucune pièce de cette sorte.", "Seules les pièces que votre titre ouvre sont montrées ici.", "aucune_piece") : vide("Aucune pièce.", "La première pièce déposée s'affichera ici.", "aucune_piece")}
    ${encore && !voulue && etat.scene.suite && h`<div class="boutons"><button type="button" class="bouton" data-faire="suite">Voir les pièces plus anciennes</button></div>`}</section>`;
}
FAIRE.suite = () => { etat.suite = true; note(PIECES, reponseDe(PIECES, etat.scene.suite)); dessine(); };
const DIT_DU_DOSSIER = {
  conseil: "Le syndic sait quand vous ouvrez une pièce de gestion.",
  comptable: "Vous voyez les pièces des comptes, sauf celles d'un remboursement.",
  admin: "Vous voyez les pièces que vous avez déposées, et celle d'un titre qui attend votre confirmation.",
};
const taille = (o) => o < 1e6 ? `${Math.max(1, Math.round(o / 1e3))} ko` : `${(o / 1e6).toFixed(1).replace(".", ",")} Mo`;
function unePiece(p) {
  if (p.retiree_le) return h`<li data-etat="piece_retiree"><div class="rang"><b>Pièce retirée</b>${marque("Retirée")}</div><span>${MOTS.nature[p.nature]}, au dossier depuis le ${jour(p.deposee_le)}.</span><p class="petit">Son contenu a été effacé le ${jourHeure(p.retiree_le)}. L'acte qui la cite reste valable.</p></li>`;
  const prive = p.visibilite === "privee";
  return h`<li ${prive ? h`data-etat="piece_privee ${p.nature === "remboursement" ? "remboursement_prive" : ""}"` : ""}><div class="rang"><b>${MOTS.nature[p.nature]}</b>${prive && marque("Privée", "attente")}</div><span>Au dossier depuis le ${jour(p.deposee_le)}, ${taille(p.octets)}.${p.deposee_par ? ` Déposée par ${p.deposee_par.nom}.` : ""}</span>${prive && h`<p class="petit">${quiLaLit(p)}</p>`}${p.traduction_de && traduit(p)}${lirePiece(p.nom)}</li>`;
}
/** L'original se nomme seulement à qui peut l'ouvrir. */
const traduit = (p) => { const o = liste(PIECES).find((x) => x.identifiant === p.traduction_de); return h`<span class="petit" data-etat="traduction_de">C'est une traduction${o ? ` de ${o.nom}` : ""}. L'original est au dossier.</span>`; };
/** Le serveur donne ces noms au syndic, au conseil et à qui a déposé la pièce. Les autres savent seulement qu'elle est privée. */
const quiLaLit = (p) => p.lisible_par?.length ? `Lisible par ${enFil(p.lisible_par.map((x) => x.personne === lis("get_moi").personne ? "vous" : x.nom))}.` : "Peu de personnes la lisent.";

// --- Déposer ---
const DEPOTS = { conseil: ["rapport_de_controle"], commissaire: ["rapport_de_controle"], comptable: ["facture"], delegue: ["facture"], admin: ["lettre_de_demission", "acte_de_deces", "piece_de_fin_de_mandat", "proces_verbal", "statuts", "jugement", "acte_de_vente", "declaration_bce", "assurance", "agreation"] };
function formulaireDepot() {
  const c = "deposer", r = role();
  if (r === "copro") return h`<p>Ici, vous ne déposez que deux choses. Chacune a sa page.</p><ul class="liste"><li><a href="${lienVers("moi")}">Votre accord pour recevoir les convocations par courriel</a></li><li><a href="${lienVers("assemblee")}">Une requête signée, pour demander une assemblée</a></li></ul><p>Toute autre pièce se remet au syndic.</p>`;
  const natures = DEPOTS[r] ?? Object.keys(MOTS.nature).filter((n) => !["convocation", "piece_d_un_recours", "rapport_de_controle"].includes(n)), syndic = r === "syndic";
  const gens = syndic ? [...new Map([...liste(LOTS_OP).flatMap((x) => x.titulaires ?? []), ...liste("get_acps_acp_titres").filter((t) => t.personne && t.etat === "en_cours")].map((t) => [t.personne, t.nom])).entries()].filter(([id]) => id !== lis("get_moi").personne) : [];
  const litiges = syndic && peut(LITIGES) ? liste(LITIGES) : [], pieces = syndic ? lis(PIECES).elements.filter((p) => !p.retiree_le) : [];
  const fin = natures.includes("lettre_de_demission");
  return formulaire(c, DEPOSER, "Déposer cette pièce", champ(c, "nature", "Quelle pièce", { choix: Object.fromEntries(natures.map((n) => [n, MOTS.nature[n]])) }),
    natures.includes("facture") && h`<p class="petit si-facture">Pour un procès, demandez à l'avocat une facture sans récit de l'affaire.</p>`,
    fin && h`<div class="note si-lettre"><b>Une lettre de démission est toujours privée.</b><p>KoproGo fixe qui la lit. Vous ne choisissez pas de lecteurs.</p><p>Avant de la déposer, masquez ce qui ne dit ni la démission, ni sa date.</p></div><div class="note si-deces"><b>Un acte de décès est toujours privé.</b><p>KoproGo fixe qui le lit. Vous ne choisissez pas de lecteurs.</p><p>Déposez un extrait de l'acte, jamais un certificat médical. Masquez ce qui n'est pas utile, dont la cause du décès.</p></div>`,
    natures.includes("proces_verbal") && h`<div class="si-pv">${champ(c, "assemblee_le", "Jour de l'assemblée, si ce PV a été fait sur papier", { type: "date", aide: "Pour une séance ouverte dans KoproGo dont le PV a été écrit à la main. Tous liront « procès-verbal fait hors de KoproGo »." })}</div>`,
    natures.includes("piece_de_fin_de_mandat") && h`<div class="note si-fin"><b>Cette pièce est toujours privée.</b><p>KoproGo fixe qui la lit. Vous ne choisissez pas de lecteurs.</p></div>`,
    syndic && champ(c, "visibilite", "Qui peut la lire", { choix: { commune: "Tous ceux qui lisent le dossier", privee: "En privé" }, aide: "Une pièce qui parle de la vie d'une personne se dépose en privé." }),
    syndic && h`<div class="note si-remboursement"><b>Une pièce de remboursement est toujours privée.</b><p>La liront : qui peut rembourser un avoir et, une fois l'avoir rendu, la personne remboursée. Ni le conseil, ni le commissaire aux comptes, ni le comptable. Vous ne choisissez pas de lecteurs.</p></div>`,
    syndic && h`<fieldset class="champ si-privee"><legend>Les personnes qui la liront</legend>${gens.map(([id, nom]) => h`<label class="ligne-choix"><input type="checkbox" name="lisible_par:${id}" ${valeur(c, "lisible_par:" + id, false) ? "checked" : ""}><span>${nom}</span></label>`)}</fieldset>`,
    syndic && h`<div class="si-avocat">${litiges.length ? champ(c, "litige", "Pour quelle action en justice", { choix: Object.fromEntries(litiges.map((x) => [x.identifiant, x.objet])), aide: "La partie adverse ne la lira pas." }) : h`<p>Inscrivez d'abord l'action en justice : cette pièce s'y rattache.</p>`}</div>`,
    syndic && h`<div class="si-traduction">${champ(c, "traduction_de", "Traduction de", { choix: Object.fromEntries(pieces.map((p) => [p.identifiant, p.nom])) })}</div>`,
    fichier(c, "Choisir le fichier", "piece-exemple.pdf"), h`<p class="petit">PDF, JPEG ou PNG, 20 Mo au plus. Une pièce déposée ne se remplace pas.</p>`);
}

// --- La passation : le syndic qui part remet le dossier au suivant ---
function passationEnBref(a) {
  if (!["syndic", "conseil", "commissaire", "depannage"].includes(role()) && !a.passation) return null;
  if (a.passation && !peut(PASSATION)) return null;
  if (!a.passation) return h`<section><h2>Passation</h2><p data-etat="aucune_passation">Aucune passation en cours.</p></section>`;
  const lue = etat.recu[REMETTRE] ?? lis(PASSATION), finie = lue.etat === "remise" && !lue.manquants.length;
  if (lue.remise_attendue === false) return h`<section><h2>Passation</h2><div class="carte"><b>Le dossier du syndic précédent.</b><p>Personne n'a de remise à déclarer. Ce qui est au dossier se lit.</p><div class="boutons"><a class="bouton" href="${lienVers("dossier", "passation")}">Voir ce qui s'y trouve</a></div></div></section>`;
  // Sans syndic suivant, la personne qui présidait la dernière assemblée reçoit et lit (M6).
  const pourMoi = role() === "copro" && !sortant();
  if (finie) return h`<section><h2>Passation</h2><div class="carte"><b>${pourMoi ? "Le dossier du syndic vous est remis." : "Le dossier est remis."}</b><p>${pourMoi ? "Vous présidiez la dernière assemblée, et aucun syndic ne suit encore." : "Les douze éléments se lisent encore."}</p><div class="boutons"><a class="bouton" href="${lienVers("dossier", "passation")}">Voir la passation</a></div></div></section>`;
  return h`<section><h2>Passation</h2><div class="carte travail"><b>${sortant() ? "Votre dossier est à remettre." : "Le syndic qui part remet le dossier."}</b><p>Douze éléments passent d'un syndic au suivant.</p><div class="boutons"><a class="bouton ${sortant() ? "fort" : ""}" href="${lienVers("dossier", "passation")}">${sortant() ? "Remettre le dossier" : "Voir la passation"}</a></div></div></section>`;
}
const resteJours = (du, au) => { const n = joursEntre(du, au); return n ? `Il reste ${unOuDes(n, "jour", "jours")}.` : "C'est le dernier jour."; };
function laPassation() {
  const a = lis("get_acps_acp"), p = etat.recu[REMETTRE] ?? lis(PASSATION), tard = p.en_retard, remise = p.etat === "remise", mien = sortant(), n = p.manquants.length;
  // Une remise déclarée, même incomplète, ferme la lecture à qui l'a faite.
  if (!p.elements || (mien && remise && n)) return apresLaLecture(p, a);
  if (p.remise_attendue === false) return sansRemise(p);
  const connues = peut(PIECES) ? lis(PIECES).elements : [], retiree = (e) => connues.some((x) => x.identifiant === e.piece && x.retiree_le);
  return h`<div class="montre" data-lit="${PASSATION}" data-etat="${remise ? "passation_remise" : "passation_ouverte"} ${tard ? "passation_en_retard" : ""}" style="display:grid;gap:20px"><div style="display:grid;gap:10px">${peut(PIECES) || !remise ? h`<a href="${lienVers("dossier")}">Retour au dossier</a>` : null}<h1>La passation</h1>
      <p>${p.sortant.nom} ${remise ? "a remis" : "remet"} le dossier ${p.destinataire ? h`à <b>${p.destinataire.nom}</b>${a.syndic ? "" : ", qui présidait la dernière assemblée"}` : "à la personne qui présidait la dernière assemblée"}.</p>${!a.syndic && h`<p>Il n'y a pas encore de syndic suivant.</p>`}</div>
    ${remise && n ? h`<div class="note" data-etat="remise_incomplete"><b>Remise déclarée le ${jour(p.remise_le)}, incomplète.</b><p>Il manque : ${enFil(p.manquants.map((m) => MOTS.passation[m].toLowerCase()))}.</p></div>` : remise ? h`<div class="note bonne"><b>Le dossier est remis${p.remise_le ? `, le ${jour(p.remise_le)}` : ""}.</b>${tard ? h`<p>C'était en retard : il fallait remettre avant le ${jour(p.echeance)}.</p>` : ""}<p>Chaque élément a sa pièce, ou dit pourquoi il manque.</p>${mien && h`<div class="boutons"><a class="bouton" href="${lienVers("moi")}">Revenir à mon compte</a></div>`}</div>`
      : h`<div class="note ${tard ? "grave" : ""}"><b>${tard ? `En retard : il fallait remettre avant le ${jour(p.echeance)}.` : `À remettre au plus tard le ${jour(p.echeance)}. ${resteJours(a.lu_au, p.echeance)}`}</b><p>${n ? `${unOuDes(n, "élément manque", "éléments manquent")} encore : ${enFil(p.manquants.map((m) => MOTS.passation[m].toLowerCase()))}.` : "Rien ne manque."}</p></div>`}
    ${laTrace(p)}${mien && !remise && p.lecture_jusqu_au && h`<div class="note" data-etat="lecture_du_sortant"><b>Vous lisez ce dossier jusqu'au ${jour(p.lecture_jusqu_au)}, ou jusqu'à la remise.</b><p>Prenez votre copie avant. Un syndic agréé garde dix ans les pièces des décomptes et l'état du patrimoine : cette durée vous lie, vous, pas l'ACP. Votre copie est sous votre responsabilité.</p></div>`}
    ${p.participants && h`<section data-etat="participants_remis"><h2>Les copropriétaires</h2><p>Sans leurs coordonnées. Vous les lisez parce que vous présidiez la dernière assemblée, jusqu'à l'arrivée d'un syndic.</p><p>Les adresses n'y sont pas. Vous les lirez en convoquant une assemblée, pour chaque recommandé à poster. Si vous avez un lot, vous pouvez aussi demander la liste des participants.</p><ul class="liste">${p.participants.map((x) => h`<li><div class="rang"><b>${x.nom}</b><span class="chiffre">${nb(x.quotites)}</span></div><span>${x.lots.length > 1 ? "Lots" : "Lot"} ${enFil(x.lots)}</span></li>`)}</ul></section>`}
    <section><h2>Les douze éléments</h2><ul class="liste">${p.elements.map((e) => unDesDouze(e, p, retiree))}</ul><div class="boutons"><button type="button" class="bouton" data-faire="imprimer">Imprimer l'inventaire</button></div></section>
    ${!remise && mien && peut(REMETTRE) && h`<section><h2>Remettre le dossier</h2>${formulaireRemise(p)}</section>`}
    ${!remise && !mien && role() === "syndic" && h`<p class="petit">Seul le syndic qui part complète ce dossier.</p>`}</div>`;
}
/** Lecture finie, ou remise incomplète : la personne sortante ne lit plus que la sorte de ce qui manque, et explique. */
function apresLaLecture(p, a) {
  const remise = p.etat === "remise", n = p.manquants.length, c = "remettre";
  return h`<div class="montre" data-lit="${PASSATION}" data-etat="apres_la_lecture ${p.en_retard ? "passation_en_retard" : ""}" style="display:grid;gap:20px"><h1>La passation</h1>
    ${remise && !n ? h`<div class="note bonne" data-etat="remise_complete"><b>Plus rien ne manque.</b><p>Remise déclarée le ${jour(p.remise_le)}.${p.en_retard ? " C'était en retard." : " Compléter plus tard ne change pas ce jour."}</p></div>`
      : h`<div class="note ${p.en_retard ? "grave" : ""}" data-etat="${remise ? "remise_incomplete" : ""}"><b>${remise ? `Remise déclarée le ${jour(p.remise_le)}, incomplète.` : "Vous ne lisez plus ce dossier."}</b><p>${p.en_retard ? `Il fallait remettre avant le ${jour(p.echeance)}.` : `Date limite : le ${jour(p.echeance)}.`} ${n ? `Il manque : ${enFil(p.manquants.map((m) => MOTS.passation[m].toLowerCase()))}.` : "Rien ne manque : il reste à déclarer la remise."}</p></div>`}
    ${laTrace(p)}${(n > 0 || !remise) && peut(REMETTRE) && h`<section><h2>${remise ? "Expliquer ce qui manque" : "Remettre le dossier"}</h2>${formulaire(c, REMETTRE, remise ? "Envoyer ces explications" : "Remettre le dossier", n > 0 && h`<p>Une explication pour chacun. Elle ne se remplace pas ensuite.</p>`, p.manquants.map((m) => champ(c, "explication:" + m, MOTS.passation[m], { long: true })))}</section>`}
    <p class="petit">Vos données s'effacent seulement une fois la remise complète. <a href="${lienVers("moi", "donnees")}">Mes données</a></p></div>`;
}
/** Après un décès ou une dissolution, personne ne remet : ni échéance, ni retard, ni geste à faire. */
const sansRemise = (p) => h`<div class="montre" data-lit="${PASSATION}" data-etat="remise_non_attendue" style="display:grid;gap:20px"><div style="display:grid;gap:10px">${peut(PIECES) && h`<a href="${lienVers("dossier")}">Retour au dossier</a>`}<h1>Le dossier du syndic précédent</h1><p>Voici ce qui se trouve au dossier. Personne n'a de remise à déclarer.</p>${peut(DEPOSER) && h`<p>Une pièce retrouvée se dépose <a href="${lienVers("dossier")}">au dossier</a>, comme toute pièce.</p>`}</div><section><h2>Les douze éléments</h2><ul class="liste">${p.elements.map((e) => h`<li><div class="rang"><b>${MOTS.passation[e.element]}</b>${marque(e.pieces.length ? "Au dossier" : "Rien au dossier", e.pieces.length ? "bon" : "")}</div>${e.pieces.map((x) => lirePiece(x.nom))}</li>`)}</ul><div class="boutons"><button type="button" class="bouton" data-faire="imprimer">Imprimer l'inventaire</button></div></section></div>`;
function unDesDouze(e, p, retiree) {
  const nom = MOTS.passation[e.element], manque = p.manquants.includes(e.element), lues = e.pieces.filter((x) => !retiree(x));
  return h`<li><div class="rang"><b>${nom}</b>${marque(manque ? "Manque" : e.pieces.length ? "Au dossier" : "Expliqué", manque ? "non" : e.pieces.length ? "bon" : "attente")}</div>
    ${e.explication && h`<p>${e.explication}</p>`}${lues.length < e.pieces.length && h`<p class="petit">Une pièce a été retirée. Son contenu n'existe plus.</p>`}
    ${lues.map((x) => lirePiece(x.nom))}</li>`;
}
function formulaireRemise(p) {
  // Une personne sortante ne dépose rien : elle cite une pièce qu'elle lit déjà ici.
  const lues = Object.fromEntries(p.elements.flatMap((e) => e.pieces).map((x) => [x.piece, x.nom]));
  const c = "remettre", refuse = !!refusDe(c) && refusDe(c).statut === "422";
  return formulaire(c, REMETTRE, "Remettre le dossier", p.manquants.length ? h`<p>Pour chaque élément qui manque, choisissez une pièce du dossier, ou dites pourquoi elle manque. Vous pouvez aussi remettre le dossier ainsi : KoproGo garde la liste de ce qui manque.</p>` : null,
    p.manquants.map((m) => { const vide = refuse && !valeur(c, "explication:" + m).trim() && !valeur(c, "piece:" + m); return h`<fieldset class="champ" ${vide ? h`data-etat="champ_designe"` : ""}><legend>${MOTS.passation[m]}</legend>${vide && h`<p class="faux">Rien n'est joint ni expliqué.</p>`}${champ(c, "piece:" + m, "Une pièce du dossier", { choix: { "": "Aucune", ...lues } })}${champ(c, "explication:" + m, "Ou pourquoi elle manque", { long: true })}</fieldset>`; }),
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
  const x = p.premiere_rupture;
  return h`<div class="note grave" data-lit="${PREUVE}" data-etat="preuve_rompue"><b>La chaîne est rompue à l'acte numéro ${nb(x.rang)}, du ${jour(x.le)}.</b><p>Cet acte, ou un acte d'avant, a été changé après coup. La vérification ne répare rien et ne change rien. Prévenez le conseil et la personne qui tient le serveur.</p></div>`;
}
FAIRE.verifier = async () => {
  etat.verifie = true; etat.preuve = null; dessine();
  await attendre(400);
  const r = reponseDe(PREUVE, etat.force[PREUVE] ?? etat.lectures[PREUVE]); note(PREUVE, r); etat.verifie = false;
  if (r.corps.code === "non_connecte") { delete etat.force[PREUVE]; etat.retour = { page: etat.page, vue: etat.vue }; va("connexion"); etat.avis = { op: PREUVE, ...r, etat: "session_finie" }; return dessine(true); }
  etat.preuve = r; dessine(false, r.statut >= "400" ? ".refus" : "[data-etat^=preuve]");
};

// --- Mes données ---
FAIRE.imprimer = () => { for (const d of document.querySelectorAll("details")) d.open = true; window.print(); };
function donnees() {
  const d = lis(DONNEES_MOI), k = etat.recu[CORRIGER_MOI] ?? d.coordonnees, c = "coordonnees", avant = d.apres_correction ?? [];
  return h`<div class="montre" data-lit="${DONNEES_MOI}" style="display:grid;gap:20px"><div style="display:grid;gap:6px"><a href="${lienVers("moi")}">Retour à mon compte</a><h1>Mes données</h1><p>Ce que KoproGo garde sur vous.</p></div>
    <section><h2>Votre nom</h2><p><b>${d.nom}</b></p><p class="petit">Il ne se corrige pas ici. S'il est mal écrit, demandez à la personne qui tient le serveur.</p></section>
    <section><h2>Où vous joindre</h2>
      ${k.courriel_en_attente && h`<div class="note" data-etat="courriel_en_attente"><b>Un courriel attend votre confirmation, à ${k.courriel_en_attente}.</b><p>Ouvrez le lien qu'il contient. D'ici là, ${k.courriel} sert encore, et il est prévenu du changement.</p></div>`}
      ${formulaire(c, CORRIGER_MOI, "Enregistrer", champ(c, "adresse", "Adresse postale", { defaut: k.adresse, auto: "street-address" }), champ(c, "courriel", "Courriel", { type: "email", defaut: k.courriel, auto: "email", aide: "Un nouveau courriel ne sert qu'une fois confirmé par le lien qu'il reçoit." }), champ(c, "telephone", "Téléphone, si vous voulez", { type: "tel", defaut: k.telephone ?? "", auto: "tel" }))}</section>
    <section><h2>Vos titres</h2>${d.titres.length ? h`<ul class="liste">${d.titres.map((t) => h`<li><div class="rang"><b>${MOTS.titre[t.nature]}</b>${marque(MOTS.etatTitre[t.etat], PUCES[t.etat])}</div><span>${nomDe(t.acp)}. ${periode(t)}.</span>${t.representant && h`<span>Pour la société ${t.nom}.</span>`}</li>`)}</ul>` : h`<p>Aucun titre.</p>`}</section>
    <section><h2>Qui a lu votre adresse</h2>${d.consultations.length ? h`<ul class="liste">${d.consultations.map((x) => h`<li class="quand">${dateCourte(x.le)}<div><b>${x.nom}</b><span>A lu ${MOTS.consultation[x.objet]}${x.assemblee_du ? `, pour l'assemblée du ${jour(x.assemblee_du)}` : ""}.</span><span class="petit doux">${jourHeure(x.le)}</span></div></li>`)}</ul>` : h`<p>Personne n'a lu votre adresse, ni une liste où vous figurez.</p>`}</section>
    <section data-etat="mes_votes"><h2>Mes votes</h2>${d.mes_votes.length ? h`<ul class="liste">${d.mes_votes.map((v) => h`<li><div class="rang"><b>${v.intitule ?? "Un point de l'ordre du jour"}</b>${marque(MOTS.choixDeVote[v.choix], "")}</div><span>${v.nom_acp}, assemblée du ${jour(v.assemblee_du)}.</span><span class="petit">${v.envoye ? "Envoyé avec un téléphone." : "Noté par la personne qui tenait la séance."}</span><span class="petit">${v.retenu_par_un_litige ? h`<span data-etat="vote_retenu">Retenu par un litige, jusqu'à un mois après sa fin.</span>` : `Gardé jusqu'au ${jour(v.garde_jusqu_au)}, puis effacé.`}</span></li>`)}</ul><p class="petit">Cette page n'est montrée qu'à vous. Mais la personne qui tenait la séance a pu lire votre vote, et le procès-verbal nomme ceux qui votent contre ou s'abstiennent.</p>` : h`<p>Aucun vote à montrer.</p>`}</section>
    <section data-etat="mes_avertissements"><h2>Les avertissements que vous avez lus</h2>${d.avertissements.length ? h`<ul class="liste">${d.avertissements.map((x) => h`<li><b>${x.nom_acte ?? MOTS.typeActe[x.type]}</b><span class="petit">${MOTS.typeActe[x.type]}, ${x.nom_acp}. Lu le ${jourHeure(x.lu_le)}, puis vous avez continué.</span>${x.situations ? h`<ul class="ordre">${x.situations.map(phraseEtArticle)}</ul>` : h`<span class="petit" data-etat="phrases_retirees">La phrase lue ne se montre plus, une fois le procès-verbal transmis.</span>`}</li>`)}</ul>` : h`<p>Aucun avertissement.</p>`}</section>
    ${reponsesSurUnPv(d.reponses_sur_un_pv, true)}
    ${avant.length > 0 && h`<section data-etat="ancien_titulaire">${avoirsRendus(avant)}</section>`}
    <section data-etat="usages_de_mes_donnees"><h2>Ce qui est gardé, pourquoi, et jusqu'à quand</h2><p>Le même texte pour tous. Il ne dit pas si vous avez de telles données.</p>${d.usages.map((u) => ligneOuverte(u.titre, "", u.duree, "", h`<p>${u.usage}</p><dl class="faits">${fait("Qui les lit", u.lecteurs)}${fait("Jusqu'à quand", u.duree)}${fait("Ce qui le permet", u.base)}${fait("D'où elles viennent", u.source)}</dl>`))}</section>
    <section data-etat="mes_droits"><h2>Vos droits</h2><ul class="liste">${d.droits.map((x) => h`<li><b>${MOTS.vosDroits[x.droit]}</b><span>${x.comment}</span></li>`)}</ul></section>
    <section><h2>Prendre une copie</h2><p>Cette page contient tout ce que KoproGo garde à votre nom. Imprimez-la, ou enregistrez-la en PDF.</p><div class="boutons"><button type="button" class="bouton" data-faire="imprimer">Imprimer mes données</button></div></section>
    <section><h2>Partir</h2>${ranger("effacer", "Demander l'effacement de ma fiche", formulaire("effacer", EFFACER_MOI, "Effacer ma fiche", h`<p>Votre nom, votre adresse et votre courriel sont effacés. Toutes vos sessions se ferment. Cela ne se défait pas. La page suivante dira ce qui reste, et pourquoi.</p><p>Quatre choses le retiennent :</p><ul class="ordre"><li>un titre en cours ou à venir, même pour représenter une société ;</li><li>un lot dont vous êtes le mandataire désigné ;</li><li>un dossier de syndic qui reste à remettre ;</li><li>être la seule administratrice de KoproGo.</li></ul>`, champ("effacer", "motif", "Motif, si vous voulez", { long: true, aide: "Vous n'avez pas à dire pourquoi." }))) }</section></div>`;
}

Object.assign(PAGES, { dossier });
Object.assign(GESTES, {
  deposer: { fait: (r) => `${r.nom} est au dossier.` },
  retenir_votes: { fait: "Les votes de cette assemblée sont gardés six mois de plus." },
  remettre: { fait: (r) => r.manquants?.length ? "La remise est déclarée. Elle reste incomplète." : r.elements ? "Le dossier est remis." : "Plus rien ne manque.", vers: ["dossier", "passation"] },
  coordonnees: { fait: (r) => r.courriel_en_attente ? "Un lien est parti au nouveau courriel." : "Vos coordonnées sont enregistrées." },
  effacer: { fait: "C'est la dernière page que KoproGo vous montre.", vers: ["connexion", "efface"] },
});
