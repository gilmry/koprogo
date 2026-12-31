// Lot 1 : se connecter, mon compte, l'accueil d'une ACP, qui peut agir, l'administration.
const nomDe = (id) => (peutLireLesACP() ?? []).find((a) => a.identifiant === id)?.nom_usuel ?? "Une ACP";
function peutLireLesACP() { try { return liste("get_acps"); } catch (e) { if (e instanceof Refuse && e.reponse.corps.code !== "non_connecte") return null; throw e; } }
const PUCES = { a_confirmer: "attente", a_venir: "attente", en_cours: "bon", echu: "non", clos: "" };
// Hors des pages d'une ACP, le bouton ne vaut pas une lecture de cette ACP.
const lirePiece = (nom) => dessous("get_acps_acp").droits?.includes("get_acps_acp_pieces_piece") && h`<button type="button" class="lien" data-faire="piece" data-nom="${nom}">Lire ${nom}</button>`;

const PAGES = {
  entree: () => h`<div data-etat="accueil_sans_donnee" style="display:grid;gap:20px"><p class="enseigne">KoproGo</p><h1>Votre immeuble, tenu à plusieurs</h1><p>Les décisions, les comptes et les pièces de votre association des copropriétaires, lisibles par ceux qui y ont droit.</p><div class="boutons"><a class="bouton fort" href="${lienVers("connexion")}">Me connecter</a></div></div>`,
  connexion: () => (CONNEXION[etat.vue] ?? CONNEXION[""])(),
  moi, accueil, titres, administration, lots: (...a) => lots(...a), lien: () => lienDuNotaire(),
  "a-propos": aPropos, "vos-donnees": vosDonnees,
  refus: () => { const [op, ref] = etat.scene.refus, r = reponseDe(op, ref); LUS.add(op); note(op, r); throw new Refuse(op, r); },
  plus: () => h`<h1>Plus</h1><ul class="liste">${[...pagesOuvertes().slice(4), "moi", ...(lis("get_moi").administrateur ? ["administration"] : [])].map((p) => h`<li><a href="${lienVers(p)}">${MOTS.page[p]}</a></li>`)}</ul>`,
};

// --- À propos : sans compte, et sans rien demander au serveur ---
const AIDE = "KoproGo aide à gérer une copropriété. Il ne remplace ni un juriste, ni un comptable, ni un notaire, et ne garantit pas la conformité de vos actes. Un message d'avertissement vous informe : la décision reste la vôtre. Le logiciel est libre et fourni sans garantie, dans les limites de la loi. Vos droits sur vos données restent entiers.";
function aPropos() {
  return h`${enseigne("À propos de KoproGo")}<div data-etat="a_propos" style="display:grid;gap:18px"><p>${AIDE}</p>
    <section><h2>Qui édite KoproGo</h2><dl class="faits">${fait("Éditeur", "à compléter")}${fait("Mentions légales", "à compléter")}${fait("Contact", "à compléter")}</dl></section>
    <section><h2>Le logiciel</h2><dl class="faits">${fait("Version", "1.0.0, exemple")}${fait("Code exact", "commit 1a2b3c4, exemple")}${fait("Licence", "AGPL-3.0-only")}</dl><p class="petit">Logiciel libre, sans aucune garantie. Chacun peut lire le code de cette version, le copier et le changer, sous la même licence.</p></section>
    <section><h2>Les logiciels des autres</h2><p>KoproGo emploie des logiciels libres faits par d'autres. Leurs noms et leurs licences sont listés avec chaque version.</p></section></div>
    ${retourDePageFixe()}`;
}
const retourDePageFixe = () => ["entree", "connexion", "lien", "a-propos", "vos-donnees"].includes(etat.scene.page) ? h`<a class="hors-papier" href="${lienVers("entree")}">Revenir au début</a>` : h`<a class="hors-papier" href="${lienVers("moi")}">Aller à mon compte</a>`;

// --- Vos données : la même page pour tous, sans compte. Elle ne lit rien, donc ne dit pas si une personne est inscrite (P-1). ---
const INFORMATION = [
  ["Qui en est responsable", "Votre association de copropriétaires (ACP), pour la gestion de votre immeuble. Son nom et son syndic sont dans « Mes données », ou sur la feuille reçue. L'ASBL [nom, adresse, contact], pour votre compte, votre fiche et la sécurité du service."],
  ["D'où viennent vos données", "De vous, de votre syndic, ou d'une pièce comme un acte de vente."],
  ["Lesquelles", "Votre nom, votre adresse, votre courriel et votre téléphone si vous les donnez. Vos lots, vos titres, vos présences, vos votes, vos parts, vos paiements. Les pièces qui vous citent."],
  ["Pourquoi", "Pour gérer l'immeuble comme la loi l'impose : liste des copropriétaires, assemblées, comptes, vente d'un lot (Code civil, articles 3.87, 3.89 et 3.94). Pour protéger votre compte, vous prévenir et garder une preuve des actes. C'est l'intérêt légitime de l'ACP et de l'ASBL."],
  ["Est-ce obligatoire ?", "Votre nom et votre adresse, oui : la loi demande au syndic de les tenir à jour, et à vous de signaler un changement. Votre courriel et votre téléphone, non. Sans courriel, tout arrive sur papier."],
  ["Qui les reçoit", "Le syndic, et les autres personnes qui ont un titre dans l'ACP, chacune pour ce qu'elle a le droit de lire. Tout copropriétaire peut demander votre nom, votre adresse, vos lots et vos quotités : la loi le permet, et vous voyez qui l'a fait. Le notaire, lors d'une vente. Une administratrice de KoproGo lit la pièce qui met fin au mandat d'un syndic, ou un jugement, quand elle prépare ou confirme l'acte qui en dépend. Elle ne lit pas vos votes, mais peut les faire garder plus longtemps si une décision est attaquée. Sans syndic, la personne qui convoque l'assemblée lit votre nom et, si elle doit vous poster un recommandé, votre adresse. Le procès-verbal nomme ceux qui votent contre ou s'abstiennent, et toute personne intéressée peut consulter le registre des décisions."],
  ["Qui nous aide", "Sluis, qui héberge KoproGo, et [nom], qui envoie les courriels. La personne qui exploite le serveur peut techniquement lire ce qu'il affiche. [Une fois le contrat signé : un contrat le lui interdit hors de son travail.]"],
  ["Où", "Dans l'Union européenne [à confirmer]."],
  ["Combien de temps", "[Durées à écrire, une fois validées.]"],
  ["Décision automatique", "Aucune. KoproGo calcule, une personne valide."],
  ["Vos droits", "Lire vos données, les corriger, demander leur effacement, demander d'en limiter l'usage, vous opposer à ce qui repose sur un intérêt légitime. Dans KoproGo : « Mes données ». Sans compte : écrivez à votre syndic ou à [contact]. Réponse sous un mois. La loi impose parfois de garder une donnée : on vous dit alors laquelle et pourquoi."],
  ["Vous plaindre", "Auprès de l'Autorité de protection des données, autoriteprotectiondonnees.be, ou devant un juge."],
];
function vosDonnees() {
  return h`${enseigne("Vos données dans KoproGo")}<div class="information" data-etat="information_sur_les_donnees"><p><b>Texte proposé, version [numéro] du [date].</b> Ce qui est entre crochets reste à remplir par l'ASBL.</p>
    ${INFORMATION.map(([titre, texte]) => h`<section><h2>${titre}</h2><p>${texte}</p></section>`)}</div>
    <div class="boutons"><button type="button" class="bouton" data-faire="imprimer">Imprimer cette page</button></div>
    ${retourDePageFixe()}`;
}

// --- Se connecter ---
function avis() {
  const a = etat.avis; if (!a) return null;
  if (a.texte) return h`<div class="note" role="status" ${a.etat ? h`data-etat="${a.etat}"` : ""}>${a.texte}</div>`;
  return h`<div class="refus" role="alert" data-refus="${a.op}" data-etat="${a.etat}">${texteDuRefus(a.corps)}</div>`;
}
const enseigne = (titre) => h`<p class="enseigne">KoproGo</p><h1>${titre}</h1>`;
const MDP = "Quinze caractères au moins. Une phrase entière se retient bien.";
const CONNEXION = {
  "": () => h`${enseigne("Se connecter")}${avis()}${formulaire("connecter", "post_session", "Me connecter",
    champ("connecter", "courriel", "Courriel", { type: "email", auto: "username", defaut: etat.recu.post_activation?.courriel ?? `${etat.scene.qui}@exemple.invalid` }),
    champ("connecter", "mot_de_passe", "Mot de passe", { type: "password", auto: "current-password", defaut: "exemple-fictif-long" }),
    champ("connecter", "code", "Code de votre application", { auto: "one-time-code", aide: "Six chiffres, ou un code de secours. Laissez vide si vous n'avez pas de second facteur.", defaut: "123456" }))}
    <a href="${lienVers("connexion", "oublie")}">J'ai oublié mon mot de passe, ou je n'ai plus de lien valable</a>`,
  oublie: () => h`${enseigne("Recevoir un lien")}<p>Le lien sert à choisir un mot de passe, pour un premier accès ou après un oubli.</p>${formulaire("lien", "post_activation", "Envoyer le lien",
    champ("lien", "courriel", "Courriel", { type: "email", auto: "username", defaut: `${etat.scene.qui}@exemple.invalid` }))}<a href="${lienVers("connexion")}">Retour à la connexion</a>`,
  envoye: () => h`${enseigne("Regardez vos courriels")}<div data-etat="lien_envoye" style="display:grid;gap:12px"><p>Pour un mot de passe oublié, le lien vaut une heure. Pour un premier accès, sept jours. Il ne sert qu'une fois, et un nouveau lien annule le précédent.</p><p class="doux">Rien reçu ? Regardez les indésirables, puis demandez à la personne qui vous a inscrit quel courriel elle a noté.</p></div><a href="${lienVers("connexion", "oublie")}">Demander un autre lien</a><a href="${lienVers("connexion")}">Retour à la connexion</a>`,
  efface: () => { const r = etat.recu.post_moi_effacement ?? reponseDe("post_moi_effacement").corps; return h`${enseigne("Votre fiche est effacée")}<div data-etat="fiche_effacee" style="display:grid;gap:14px"><p>Toutes vos sessions sont fermées, sur tous vos appareils. Gardez cette page si vous voulez : elle ne reviendra pas.</p><h2>Ce qui reste, et pourquoi</h2><ul class="liste">${r.reste.map((x) => h`<li><b>${x.quoi}</b><span>${x.pourquoi}</span></li>`)}</ul></div><a href="${lienVers("entree")}">Quitter KoproGo</a>`; },
  // Ni « ce qui reste », ni « rien n'est perdu », ni « réessayer » : on ne sait pas encore, et le texte est celui du contrat.
  peut_etre: () => h`${enseigne("Votre effacement est à vérifier")}<div class="refus" role="alert" data-refus="post_moi_effacement" data-etat="effacement_peut_etre_fait">${texteDuRefus(reponseDe("post_moi_effacement", "503/effacement_peut_etre_fait").corps)}</div><div class="boutons"><a class="bouton fort" href="${lienVers("connexion")}">Me connecter</a></div>`,
  lien: () => {
    if (etat.scene.usage === "courriel_a_confirmer" && refusDe("confirmer_courriel")?.corps.champ !== "jeton") return h`${enseigne("Confirmer votre courriel")}<p>Vous avez demandé que KoproGo vous écrive à cette adresse. Elle servira dès que vous l'aurez confirmée. D'ici là, l'ancienne sert encore.</p>${formulaire("confirmer_courriel", "post_activation", "Confirmer ce courriel")}`;
    const oubli = etat.scene.usage === "mot_de_passe_oublie", mort = [refusDe("poser"), refusDe("confirmer_courriel")].some((r) => r?.corps.champ === "jeton");
    if (mort) return h`${enseigne("Ce lien ne sert plus")}<div class="refus" role="alert" data-refus="post_activation" data-etat="lien_expire">${texteDuRefus(etat.refus.corps)}<p>Le lien a déjà servi, ou son délai est passé.</p></div><div class="boutons"><a class="bouton fort" href="${lienVers("connexion", "oublie")}">Demander un nouveau lien</a></div>`;
    return h`${enseigne(oubli ? "Choisir un nouveau mot de passe" : "Ouvrir votre accès")}<p>${oubli ? "Vos sessions ouvertes ailleurs seront fermées. Votre second facteur ne change pas." : "Choisissez votre mot de passe. Votre courriel sera confirmé en même temps."}</p>${formulaire("poser", "post_activation", oubli ? "Changer mon mot de passe" : "Ouvrir mon accès",
      champ("poser", "mot_de_passe", "Mot de passe", { type: "password", auto: "new-password", aide: MDP, defaut: "exemple-fictif-long", etat: "mot_de_passe_court" }))}`;
  },
};

// --- Mon compte ---
function moi() {
  if (etat.vue === "donnees") return donnees();
  const m = lis("get_moi"), admin = m.administrateur, enCours = m.titres.filter((t) => t.etat === "en_cours");
  return h`<div class="montre" data-lit="get_moi" style="display:grid;gap:6px"><h1>${m.nom}</h1>${etat.scene.premiere && h`<div class="note" data-etat="aide_pas_garantie"><b>Avant de commencer</b><p>${AIDE}</p><p><a href="${lienVers("a-propos")}">Le relire plus tard, dans « À propos »</a></p></div>`}${admin && h`<p>Vous êtes administratrice de cette installation.</p>`}</div>
    <section><h2>Vos titres</h2>${m.titres.length ? h`${enCours.length > 1 && h`<p data-etat="choix_du_titre">Choisissez sous quel titre vous entrez. Vos actes le diront.</p>`}<ul style="display:grid;gap:10px">${m.titres.map(monTitre)}</ul>`
      : admin ? h`<div class="vide" data-etat="aucun_titre"><b>Vous n'avez aucun titre.</b>Vous tenez le registre des titres, sans en détenir.</div><div class="boutons"><a class="bouton fort" href="${lienVers("administration")}">Ouvrir l'administration</a></div>`
        : vide("Vous n'avez aucun titre en cours.", "Vous ne voyez que vos propres données. Pour entrer dans une ACP, demandez à son syndic où en est votre titre.", "aucun_titre")}</section>
    ${(m.titres.length > 0) && h`<section><h2>Ce qui vous attend</h2>${echeances()}</section>`}
    ${mesDonnees()}
    <section><h2>Mes données</h2><p>Votre adresse, votre courriel, et qui a demandé à vous lire.</p><div class="boutons"><a class="bouton" href="${lienVers("moi", "donnees")}">Lire et corriger mes données</a></div></section>
    ${accordCourriel(m)}
    <section><h2>Second facteur</h2>${secondFacteur()}</section>
    <section><form data-cle="deconnecter" data-op="delete_session" class="boutons">${boiteRefus("deconnecter")}<button type="submit" class="bouton">Me déconnecter</button></form></section>`;
}
function monTitre(t) {
  const ouvre = t.etat === "en_cours" || (t.etat === "echu" && t.nature === "syndic");
  const dedans = h`<span class="rang"><b>${MOTS.titre[t.nature]}</b>${marque(MOTS.etatTitre[t.etat], PUCES[t.etat])}</span><span>${nomDe(t.acp)}</span>${t.representant && h`<span class="petit">Pour la société ${t.nom}</span>`}<span class="petit doux">${periode(t)}</span>`;
  const attend = t.etat === "a_venir" ? h`<span class="petit">Vous pourrez agir à partir du ${jour(t.debut)}.</span>` : null;
  return h`<li data-etat="titre_${t.etat}">${ouvre ? h`<button type="button" class="option" data-faire="entrer" data-titre="${t.identifiant}">${dedans}</button>` : h`<div class="option">${dedans}${attend}</div>`}${t.etat === "clos" && t.passation && h`<div class="note" style="margin-top:8px"><b>Il vous reste un dossier à remettre.</b><p>Le syndic suivant en a besoin pour travailler.</p><div class="boutons"><button type="button" class="bouton fort" data-faire="entrer" data-titre="${t.identifiant}" data-vue="passation">Remettre le dossier</button></div></div>`}</li>`;
}
FAIRE.entrer = (b) => {
  const m = lis("get_moi"), t = m.titres.find((x) => x.identifiant === b.dataset.titre);
  // Déjà sous ce titre, dans une situation qui dit ses droits : on y revient, rien ne change.
  const deja = etat.scene.lectures?.get_acps_acp && t.identifiant === (etat.titre ?? m.titres.find((x) => x.etat === "en_cours")?.identifiant);
  etat.titre = t.identifiant;
  // Le même immeuble ne se lit pas pareil sous un autre titre : le serveur rend d'autres droits.
  if (!deja) Object.assign(etat.lectures, AUTRES_ACP[t.acp] ?? (t.nature === "coproprietaire" ? SOUS_COPROPRIETAIRE : {}));
  if (b.dataset.vue) Object.assign(etat.lectures, SOUS_TITRE_CLOS);
  location.hash = b.dataset.vue ? lienVers("dossier", b.dataset.vue) : lienVers("accueil"); };
function echeances(acp) {
  const l = liste("get_moi_echeances").filter((e) => !acp || e.acp === acp);
  return montre("get_moi_echeances", l.length ? h`<ul class="liste">${l.map((e) => h`<li class="quand" data-etat="echeance ${e.en_retard ? "echeance_en_retard" : ""}">${dateCourte(e.avant_le)}<div><b>${e.quoi}</b>${!acp && h`<span>${e.nom_acp}</span>`}<span class="petit">Avant le ${jour(e.avant_le)}. ${e.pourquoi}</span>${e.article && h`<span class="article">Code civil, article ${e.article}</span>`}${e.en_retard && marque("En retard", "non")}${e.modele && h`<button type="button" class="lien" data-faire="piece" data-nom="le modèle">Ouvrir le modèle</button>`}</div></li>`)}</ul>`
    : vide("Rien ne vous attend.", "Les prochaines échéances s'afficheront ici, la plus proche d'abord.", "aucune_echeance"));
}
function secondFacteur() {
  const r = etat.recu.post_moi_second_facteur;
  if (r?.codes_secours) return h`<div class="carte" data-etat="codes_de_secours"><h3>Vos codes de secours</h3><p>Notez-les maintenant, sur papier. <b>Ils ne seront plus montrés.</b> Chacun remplace le code de votre application, une seule fois.</p><ul class="codes">${r.codes_secours.map((c) => h`<li>${c}</li>`)}</ul></div>`;
  if (r?.secret) return h`<div class="carte" data-etat="secret_montre"><h3>1. Ajoutez KoproGo à votre application</h3><p>Copiez cette clé dans votre application de codes. Elle ne sera plus montrée.</p><p class="cle-secrete">${r.secret}</p><h3>2. Donnez le code qu'elle affiche</h3>${formulaire("activer", "post_moi_second_facteur", "Activer le second facteur", champ("activer", "code", "Code à six chiffres", { auto: "one-time-code", defaut: "123456" }))}</div>`;
  const manque = etat.recu.post_session?.second_facteur === false, actif = !manque && (lis("get_moi").second_facteur || etat.recu.post_moi_second_facteur?.codes_secours);
  return h`${manque && h`<div class="note" data-etat="second_facteur_a_preparer"><b>Votre second facteur est à préparer.</b><p>Sans lui, vous pouvez lire. Tenir le registre, agir comme syndic, valider ou payer le demande.</p></div>`}
    <p>${actif ? h`<b>Il est actif.</b> ` : "Il n'est pas actif. "}Un code de votre téléphone, en plus du mot de passe.</p><form data-cle="preparer" data-op="post_moi_second_facteur" style="display:grid;gap:12px">${boiteRefus("preparer")}<div class="boutons"><button type="submit" class="bouton">${actif ? "Remplacer mon second facteur" : "Préparer un second facteur"}</button></div></form>
    <p class="petit doux">${actif && "L'actuel reste valable jusqu'à l'activation du nouveau. "}Téléphone et codes perdus : adressez-vous à la personne qui tient le serveur.</p>`;
}

// --- L'accueil d'une ACP ---
function accueil() {
  const a = lis("get_acps_acp"), r = role();
  const dep = peut("get_acps_acp_depannages") ? liste("get_acps_acp_depannages") : [];
  return h`<section><h1>Ce qui vous attend</h1>    ${(etat.scene.depannageOuvert ? dep.slice(0, 1) : []).map((d) => h`<div class="note" data-etat="depannage_ouvert"><b>Un dépannage est ouvert jusqu'à ${aHeure(d.fin)}.</b><p>${r === "depannage" ? "Vous lisez" : "L'administratrice lit"} cette ACP, sans pouvoir rien écrire. Motif : ${d.motif}</p></div>`)}
    ${echeances(a.identifiant)}</section>
    ${a.etat_mandat === "echu" && mandatEchu()}${assembleeEnBref(a)}<section><h2>Le syndic</h2>${mandat(a)}</section>
    ${peut("get_acps_acp_annonces") && h`<section><h2>Annonces</h2>${annonces()}</section>`}
    ${dep.length ? h`<section><h2>Dépannages</h2>${depannagesLus(dep)}</section>` : null}
    ${a.inscriptions_remplacees?.length && h`<section>${versions(a)}</section>`}
    <section data-lit="get_acps_acp"><h2>Cette ACP</h2><p>${a.nom_legal}</p><p>Numéro d'entreprise ${a.numero_entreprise}</p><p class="petit doux">${ROLES[r]}</p>${!dep.length && depannagesLus(dep)}</section>`;
}
function mandat(a) {
  const faux = a.bce && !a.bce.conforme_au_titre;
  return h`<div class="carte">${a.etat_mandat === "absent" ? h`<div data-etat="acp_sans_syndic"><b>Cette ACP n'a pas de syndic.</b><p>L'assemblée en nomme un.</p></div>`
    : h`<div class="rang" ${a.etat_mandat === "echu" ? h`data-etat="titre_echu"` : ""}><b>${a.nom_syndic}</b>${marque(MOTS.mandat[a.etat_mandat], a.etat_mandat === "echu" ? "non" : "bon")}</div>${a.mandat_fin && h`<p>${a.etat_mandat === "echu" ? "Terminé le" : "Jusqu'au"} ${jour(a.mandat_fin)}.</p>`}`}
    ${a.bce && (faux ? h`<div class="note" data-etat="ecart_bce"><b>La Banque-Carrefour des Entreprises nomme ${a.bce.syndic_declare.nom}.</b><p>Ce n'est pas le syndic inscrit ici. Déclaration du ${jour(a.bce.declare_le)}, à corriger.</p></div>` : h`<p class="petit">Déclaré à la Banque-Carrefour des Entreprises le ${jour(a.bce.declare_le)}.</p>`)}
    ${peut("get_acps_acp_titres") && h`<a href="${lienVers("titres")}">Voir qui peut agir</a>`}</div>`;
}
/** L'essentiel d'abord : ce qui reste en tête, et jusqu'à quand. Le reste suit, à sa date. L'ordre est celui du serveur. */
function annonces() {
  const l = liste("get_acps_acp_annonces"), tete = l.filter((x) => x.en_tete), suite = l.filter((x) => !x.en_tete);
  const une = (x) => h`<li class="quand" data-etat="annonce_${x.nature} ${x.en_tete ? "annonce_en_tete" : ""}">${dateCourte(x.le)}<div><b>${MOTS.annonce[x.nature]}</b><p>${x.texte}</p><span class="petit doux">${jourHeure(x.le)}, ${MOTS.courriel[x.courriel]}</span>
    ${x.en_tete && h`<span class="petit">En tête ${x.en_tete_jusqu_au ? h`jusqu'au ${jour(x.en_tete_jusqu_au)}` : "tant que ce n'est pas réglé"}.</span>`}
    ${x.a_poster?.length > 0 && h`<div class="note" data-etat="annonce_papier"><b>À poster</b><ul>${x.a_poster.map((p) => h`<li>${p.nom}${p.lots?.length > 0 && `, ${p.lots.length > 1 ? "lots" : "lot"} ${enFil(p.lots)}`}</li>`)}</ul></div>`}</div></li>`;
  return montre("get_acps_acp_annonces", !l.length ? vide("Aucune annonce.", "Ce qui touche tous les copropriétaires s'affichera ici.", "aucune_annonce")
    : h`${tete.length > 0 && h`<h3>Important</h3><ul class="liste">${tete.map(une)}</ul>`}${suite.length > 0 && h`${tete.length > 0 && h`<h3>Les autres, par date</h3>`}<ul class="liste">${suite.map(une)}</ul>`}`);
}
const depannagesLus = (l) => montre("get_acps_acp_depannages", l.length ? h`<ul class="liste">${l.map((d) => h`<li data-etat="${d.lectures.length ? "depannage_fini" : ""}"><b>${jour(d.debut)}, de ${aHeure(d.debut)} à ${aHeure(d.fin)}</b><p>Motif : ${d.motif}</p>${d.lectures.length ? h`<p>Lu pendant le dépannage : ${d.lectures.join(", ")}.</p>` : h`<p class="doux">Aucune lecture pour le moment.</p>`}</li>`)}</ul>` : h`<p class="petit doux" data-etat="aucun_depannage">Aucun dépannage.</p>`);
const versions = (a) => h`<div data-etat="inscription_remplacee" style="display:grid;gap:10px"><h2>Inscriptions précédentes</h2>${a.inscriptions_remplacees.map((v) => h`<div class="carte close"><div class="rang"><b>${v.nom_usuel}</b>${marque("Remplacée")}</div><dl class="faits"><div><dt>Situation</dt><dd>${v.situation}</dd></div><div><dt>Numéro</dt><dd>${v.numero_entreprise}</dd></div><div><dt>Transcrits le</dt><dd>${jour(v.transcription_le)}</dd></div><div><dt>Remplacée le</dt><dd>${jourHeure(v.remplacee_le)}</dd></div><div><dt>Pourquoi</dt><dd>${v.motif}</dd></div></dl></div>`)}</div>`;

// --- Qui peut agir ---
const nomDuTitre = (t) => t.personne_effacee ? h`<i>${t.nom}</i>` : t.nom;
function titres() {
  const l = liste("get_acps_acp_titres"), admin = peut("post_acps_acp_titres"), groupe = (nom, ...etats) => { const x = l.filter((t) => etats.includes(t.etat)); return x.length ? h`<section><h2>${nom}</h2>${x.map((t) => carteTitre(t))}</section>` : null; };
  const passe = etat.au.get_acps_acp_titres;
  if (passe) return h`<div class="montre" data-lit="get_acps_acp_titres" style="display:grid;gap:12px"><h1>Qui pouvait agir</h1>${bandeauDate("get_acps_acp_titres")}${l.length ? l.map((t) => h`<article class="carte"><h3>${nomDuTitre(t)}</h3><p>${MOTS.titre[t.nature]}. ${periode(t)}.</p></article>`) : rienCeJour()}</div>`;
  return h`<div class="montre" data-lit="get_acps_acp_titres" style="display:grid;gap:6px"><h1>Qui peut agir</h1><p>Chaque titre, sa durée et sa pièce. Les copropriétaires se lisent avec les lots.</p></div>
    ${!l.length && vide("Aucun titre inscrit.", admin ? "Commencez par le conseil, le commissaire et le syndic que le dernier procès-verbal nomme." : "L'administratrice inscrit les titres, pièce à l'appui.")}
    ${groupe("À confirmer", "a_confirmer")}${groupe("En cours et à venir", "en_cours", "a_venir")}${groupe("Terminés", "echu", "clos")}
    ${admin && h`<section>${ranger("inscrire_titre", "Inscrire un titre", formulaireTitre())}</section>`}
    ${peut("post_acps_acp_delegations") && h`<section>${ranger("deleguer", "Préparer une délégation", formulaireDelegation())}</section>`}
    <section>${lireAuneDate("au_titres", "get_acps_acp_titres")}</section>`;
}
function carteTitre(t) {
  const attend = t.etat === "a_confirmer", admin = peut("post_acps_acp_titres"), mien = peut("post_acps_acp_delegations");
  const syndic = ["syndic", "syndic_provisoire", "administrateur_provisoire"].includes(t.nature), fini = ["clos", "echu"].includes(t.etat);
  const etats = ["titre_" + t.etat, t.personne_effacee && "personne_effacee", t.motif_de_fin === "erreur_de_saisie" && "titre_corrige", attend && t.nature === "delegue" && (t.a_inscrire ? "delegation_avec_fiche" : "delegation_en_attente"), t.nature === "delegue" && t.etat === "clos" && "delegation_retiree"].filter(Boolean).join(" ");
  return h`<article class="carte ${attend ? "travail" : fini ? "close" : ""}" data-etat="${etats}"><div class="rang"><h3>${nomDuTitre(t)}</h3>${marque(MOTS.etatTitre[t.etat], PUCES[t.etat])}</div>
    <p>${MOTS.titre[t.nature]}. ${periode(t)}.</p>${t.representant && h`<p data-etat="titre_de_societe">Société représentée par <b>${t.representant.nom}</b>.</p>`}${t.remuneration && h`<p class="petit">${MOTS.remuneration[t.remuneration]}.</p>`}${t.pouvoirs?.length && h`<p class="petit">Peut ${t.pouvoirs.map((p) => MOTS.pouvoir[p]).join(", ")}.</p>`}
    ${attend && h`<p>Préparé le ${jour(t.prepare_le)}. Ce titre n'ouvre rien tant qu'il n'est pas confirmé.</p>`}
    ${t.motif_de_fin && h`<p class="petit">Pourquoi : ${MOTS.motif[t.motif_de_fin].toLowerCase()}.</p>`}
    ${attend && !admin && h`<p class="petit doux">L'administratrice le confirme.</p>`}
    ${attend && t.missions?.length > 0 && h`<p class="petit">Mission : ${enFil(t.missions.map((m) => MOTS.mission[m]))}.</p>`}${mentions(t)}${laTrace(t)}
    ${t.jour_dit && h`<p class="petit">Jour dit par la pièce : ${jour(t.jour_dit)}.</p>`}${(t.piece_de_fin || t.piece_de_fin_reservee) && pieceDe({ piece: t.piece_de_fin, piece_reservee: t.piece_de_fin_reservee }, "la pièce de cette fin")}
    ${secondeLecture(t)}${finAConfirmer(t)}
    ${syndic && !fini && !attend && preuves(t)}
    ${attend && admin && confirmation(t)}
    ${!attend && !fini && admin && gerer(t.identifiant, syndic ? ranger("preparer_fin:" + t.identifiant, t.fin_a_confirmer ? "Préparer une autre fin, qui remplace celle-ci" : t.a_lire_par_moi ? "Le titre ne suit pas le jugement" : "Préparer la fin de ce mandat", formulaireFinDeMandat(t, "preparer_fin:" + t.identifiant)) : ranger("clore:" + t.identifiant, "Clore ce titre", formulaireCloture(t, "clore:" + t.identifiant)))}
    ${t.fins_sans_suite?.length > 0 && h`<details class="ligne" data-etat="fin_sans_suite"><summary><span>Fins préparées sans suite</span><span class="ouvre"><span class="o">Voir</span><span class="f">Fermer</span></span></summary><div class="dedans"><ul class="liste">${t.fins_sans_suite.map((f) => h`<li><div class="rang"><b>${MOTS.motif[f.motif]}</b>${marque(MOTS.finSansSuite[f.etat])}</div><span class="petit">Préparée le ${jourHeure(f.prepare_le)} par ${f.prepare_par.nom}. Elle ne se confirme plus.</span></li>`)}</ul></div></details>`}
    ${!attend && !fini && mien && t.nature === "delegue" && ranger("retirer:" + t.identifiant, "Retirer cette délégation", formulaire("retirer:" + t.identifiant, "post_acps_acp_titres_titre_cloture", "Retirer la délégation", h`<p>${t.nom} ne pourra plus rien faire dès cette date. Ses actes déjà faits restent.</p>`, champ("retirer:" + t.identifiant, "effet", "À partir du", { type: "date", defaut: "2027-03-12" })))}</article>`;
}
/** La fin d'un mandat se fait à deux. D'ici là, rien ne change pour le syndic. */
function finAConfirmer(t) {
  const f = t.fin_a_confirmer; if (!f) return null;
  const c = "confirmer_fin:" + t.identifiant, r = "retirer_fin:" + t.identifiant;
  const confirme = (mot) => formulaire(c, "post_acps_acp_titres_titre_cloture", mot, h`<p class="petit">Le mandat finit le jour de votre confirmation${f.effet ? h`, ou le ${jour(f.effet)} si ce jour vient plus tard` : ""}.</p>`);
  return h`<div class="note" data-etat="fin_a_confirmer ${f.prepare_par_moi ? "fin_preparee_par_soi" : ""}"><b>La fin de ce mandat attend une confirmation.</b><p>D'ici là, ${t.nom} garde tous ses pouvoirs.</p>
    <dl class="faits">${fait("Motif", MOTS.motif[f.motif])}${fait("Jour dit par la pièce", f.effet ? jour(f.effet) : "aucun")}${fait("Sorte de pièce", MOTS.nature[f.nature_de_la_piece])}${lAttente(f)}</dl>${mentions(f)}
    ${pieceDe(f, "la pièce de cette fin")}${f.lecture_jusqu_au && f.piece && h`<p class="petit">Vous pouvez la lire jusqu'au ${jour(f.lecture_jusqu_au)}, ou jusqu'à la confirmation.</p>`}${f.piece && h`<p class="petit">Chaque lecture laisse une trace.</p>`}
    ${f.prepare_par_moi ? h`<p><b>Vous avez préparé cette fin.</b> ${SEUL_ACCORD}</p>${ranger(c, "Il n'y a pas d'autre administratrice", confirme("Confirmer moi-même"))}` : confirme("Confirmer cette fin")}
    ${f.prepare_par_moi && ranger(r, "Retirer cette fin", formulaire(r, "post_acps_acp_titres_titre_cloture", "Retirer cette fin", h`<p>Le mandat continue. La fin retirée reste visible, et ne se confirme plus.</p>`))}</div>`;
}
/** Un syndic nommé par un juge agit tout de suite. Une seconde personne lit le jugement après. */
function secondeLecture(t) {
  if (!t.seconde_lecture_a_faire) return t.nomme_par_un_juge ? h`<p class="petit">Nommé par un juge.</p>` : null;
  const c = "seconde_lecture:" + t.identifiant;
  return h`<div class="note" data-etat="seconde_lecture ${t.a_lire_par_moi ? "a_lire_par_moi" : ""}"><b>Nommé par un juge.</b><p>Une seconde personne doit encore lire le jugement. ${t.nom} peut déjà agir.</p>${t.a_lire_par_moi && h`<dl class="faits">${lAttente(t)}</dl>${pieceDe(t, "le jugement")}
    ${formulaire(c, "post_acps_acp_titres", "Le titre suit le jugement", h`<p class="petit">Lisez d'abord le jugement : votre lecture laisse une trace. S'il nomme une autre personne, préparez la fin de ce titre, plus bas, pour erreur de saisie.</p>`)}`}</div>`;
}
/** Chaque motif a sa sorte de pièce, dite par le contrat. */
const PIECE_DE_FIN = "Révocation : le procès-verbal, ou le jugement. Démission : la lettre. Décès : l'acte. Autre cas : une pièce d'une fin de mandat.";
function formulaireFinDeMandat(t, c) {
  return formulaire(c, "post_acps_acp_titres_titre_cloture", "Préparer cette fin", h`<p>Le mandat continue tant qu'une autre administratrice n'a pas confirmé.</p>`,
    champ(c, "motif", "Motif", { choix: MOTS.motif, defaut: t.a_lire_par_moi ? "erreur_de_saisie" : "demission", aide: `Erreur de saisie : ce que ${t.nom} a déjà fait reste. Inscrivez ensuite le bon titre.` }),
    champ(c, "effet", "Jour dit par la pièce", { type: "date", defaut: t.a_lire_par_moi ? "" : "2027-04-30", aide: "Laissez vide si la pièce n'en dit aucun, ou pour une erreur de saisie." }),
    fichier(c, "Joindre la pièce", "piece-de-la-fin.pdf"), champ(c, "piece_repere", "Ou le repère d'une pièce déjà déposée", { aide: `La personne qui l'a déposée vous le donne. ${PIECE_DE_FIN}` }));
}
function preuves(t) {
  const c = "preuves:" + t.identifiant, m = t.preuves_manquantes, ajout = peut("put_acps_acp_preuves_du_syndic");
  return h`<div data-etat="${m.length ? "preuves_manquantes" : "preuves_presentes"}">${m.length ? h`<div class="note"><b>Preuves à ajouter</b><ul>${m.map((p) => h`<li>${MOTS.preuve[p]}</li>`)}</ul><p class="petit">Le syndic peut agir en attendant.</p></div>` : h`<p class="petit">Toutes les preuves du mandat sont au dossier.</p>`}</div>
    ${ajout && ranger(c, m.length ? "Ajouter une preuve" : "Mettre une preuve à jour", formulaire(c, "put_acps_acp_preuves_du_syndic", "Inscrire ces preuves",
      h`<p>Remplissez ce que vous avez. Le reste ne change pas.</p><h3>Banque-Carrefour des Entreprises</h3>`, champ(c, "declare", "Syndic déclaré", { defaut: t.nom }), champ(c, "declare_le", "Déclaré le", { type: "date", defaut: "2027-04-02" }), fichier(c, "Joindre l'extrait", "extrait-bce.pdf"),
      h`<h3>Assurance responsabilité</h3>`, champ(c, "assurance.jusqu_au", "Valable jusqu'au", { type: "date", defaut: "2028-03-31" }), fichier(c, "Joindre l'attestation", "attestation.pdf", "assurance"),
      h`<h3>Agréation professionnelle</h3>`, champ(c, "agreation", "Numéro d'agréation", { aide: "Pour un syndic professionnel seulement." })))}`;
}
/** Confirmer : la fiche d'abord, le titre ensuite. L'écran relit ce qui est préparé, il ne laisse rien changer. */
function confirmation(t) {
  const cle = "confirmer:" + t.identifiant, f = t.a_inscrire?.[0], delegation = t.nature === "delegue";
  if (t.prepare_par_moi) return h`<div class="note" data-etat="titre_prepare_par_soi"><b>Vous avez préparé ce titre.</b><p>${SEUL_ACCORD}</p></div>${ranger("confirmer_seule:" + t.identifiant, "Il n'y a pas d'autre administratrice", formulaire("confirmer_seule:" + t.identifiant, "post_acps_acp_titres", "Confirmer moi-même"))}`;
  const trouves = liste("get_personnes");
  if (t.a_inscrire?.length > 1) return confirmationDeSociete(t, cle, trouves);
  return h`<div style="display:grid;gap:12px">${delegation ? h`<p>Vous confirmez sur ce que montre ce titre.</p>` : lirePiece(t.source === "jugement" ? "le jugement" : "le procès-verbal signé")}
    ${t.source === "jugement" && h`<div class="note" data-etat="titre_sur_jugement"><b>Lisez d'abord le jugement.</b><p>Sans cette lecture, la confirmation est refusée. Chaque lecture laisse une trace.</p><dl class="faits">${lAttente(t)}</dl></div>`}
    ${t.assemblee_le && h`<dl class="faits" data-etat="origine_du_titre">${fait("Assemblée du", jour(t.assemblee_le))}${t.convoquee_par && fait("Convoquée par", MOTS.convoquee[t.convoquee_par])}</dl><p class="petit">À comparer avec la pièce avant de confirmer.</p>`}
    ${t.fin_votee && h`<div class="note" data-etat="mandat_ramene"><b>L'assemblée a voté jusqu'au ${jour(t.fin_votee)}.</b><p>Un mandat dure trois ans au plus. Vous confirmez donc jusqu'au ${jour(t.fin)}. Ensuite, l'assemblée peut le renouveler.</p><p class="article">Code civil, article 3.89 § 1er</p></div>`}
    <h3>1. La fiche</h3>${f && h`<dl class="faits"><div><dt>Nom</dt><dd>${f.nom}</dd></div><div><dt>Adresse</dt><dd>${f.adresse}</dd></div><div><dt>Courriel</dt><dd>${f.courriel ?? "aucun, tout partira sur papier"}</dd></div></dl>`}
    ${montre("get_personnes", trouves.length ? h`<p data-etat="fiche_proposee"><b>${trouves[0].nom}</b> a déjà une fiche. Elle ne sera pas changée.</p>` : h`<p data-etat="personne_introuvable">Ce nom n'est pas encore dans le registre.</p>${f && formulaire("inscrire_fiche", "post_personnes", "Inscrire cette personne", h`<p>${f.courriel ? `Un lien d'accès partira à ${f.courriel}.` : "Aucun lien ne partira : cette fiche n'a pas de courriel."}</p>`)}`)}
    <h3>2. Le titre</h3>${trouves.length ? formulaire(cle, "post_acps_acp_titres", "Confirmer ce titre", h`<dl class="faits"><div><dt>Personne</dt><dd>${trouves[0].nom}</dd></div><div><dt>Titre</dt><dd>${MOTS.titre[t.nature]}</dd></div><div><dt>Durée</dt><dd>${periode(t)}</dd></div><div><dt>Source</dt><dd>${MOTS.source[t.source]}</dd></div></dl>`) : h`<p class="doux">Inscrivez d'abord la personne.</p>`}</div>`;
}
/** Deux fiches : la société, et la personne qui la représente. Le titre attend les deux. */
function confirmationDeSociete(t, cle, trouves) {
  const [societe, qui] = t.a_inscrire, a = (f) => trouves.some((p) => p.nom === f.nom);
  const une = (f, i) => h`<dl class="faits"><div><dt>${i ? "Représentant" : "Société"}</dt><dd>${f.nom}</dd></div><div><dt>Adresse</dt><dd>${f.adresse}</dd></div><div><dt>Courriel</dt><dd>${f.courriel ?? "aucun, tout partira sur papier"}</dd></div></dl>
    ${a(f) ? h`<p data-etat="fiche_proposee"><b>${f.nom}</b> a déjà une fiche. Elle ne sera pas changée.</p>` : h`<p data-etat="personne_introuvable">Ce nom n'est pas encore dans le registre.</p>${formulaire("inscrire_fiche:" + i, "post_personnes", i ? "Inscrire cette personne" : "Inscrire cette société")}`}`;
  return h`<div style="display:grid;gap:12px">${lirePiece("le procès-verbal signé")}<h3>1. Les deux fiches</h3>${montre("get_personnes", [societe, qui].map(une))}
    <h3>2. Le titre</h3>${a(societe) && a(qui) ? formulaire(cle, "post_acps_acp_titres", "Confirmer ce titre", h`<dl class="faits"><div><dt>Société</dt><dd>${societe.nom}</dd></div><div><dt>Représentant</dt><dd>${qui.nom}</dd></div><div><dt>Titre</dt><dd>${MOTS.titre[t.nature]}</dd></div><div><dt>Durée</dt><dd>${periode(t)}</dd></div><div><dt>Source</dt><dd>${MOTS.source[t.source]}</dd></div></dl>`) : h`<p class="doux">Il faut d'abord les deux fiches.</p>`}</div>`;
}
function formulaireCloture(t, cle) {
  return formulaire(cle, "post_acps_acp_titres_titre_cloture", "Clore ce titre", h`<p>Les actes déjà faits sous ce titre restent.</p>`,
    champ(cle, "motif", "Motif", { choix: MOTS.motif, defaut: "revocation", aide: "Erreur de saisie : réinscrivez ensuite le bon titre. Les deux resteront lisibles." }),
    champ(cle, "effet", "À partir du", { type: "date", defaut: "2027-03-31" }), fichier(cle, "Joindre la pièce", "proces-verbal.pdf"));
}
function choixPersonne(cle) {
  const l = liste("get_personnes");
  return montre("get_personnes", h`<fieldset class="champ"><legend>Personne</legend>${l.length ? l.map((p, i) => h`<label class="ligne-choix"><input type="radio" name="personne" value="${p.identifiant}" ${i === 0 ? "checked" : ""}><span>${p.nom}${p.commune && `, à ${p.commune}`}<small>${etatDeFiche(p)}</small></span></label>`) : h`<p data-etat="personne_introuvable">Personne à ce nom. Inscrivez-la d'abord.</p>`}<a href="${lienVers("administration", "personnes")}">Chercher ou inscrire une autre personne</a></fieldset>`);
}
function formulaireTitre() {
  const c = "inscrire_titre", { coproprietaire, admin, depannage, delegue, ...natures } = MOTS.titre;
  return formulaire(c, "post_acps_acp_titres", "Inscrire ce titre", choixPersonne(c), champ(c, "nature", "Titre", { choix: natures, defaut: "membre_conseil" }),
    champ(c, "debut", "Début", { type: "date", defaut: "2026-03-15" }), champ(c, "fin", "Fin", { type: "date", aide: "Laissez vide pour le conseil : son titre dure jusqu'à la prochaine assemblée ordinaire." }),
    champ(c, "source", "D'où vient ce titre", { choix: MOTS.source, defaut: "decision" }),
    h`<div class="si-elu">${champ(c, "assemblee_le", "Jour de l'assemblée, pour un syndic", { type: "date", aide: "Vide, on lira « convocation non précisée »." })}${champ(c, "convoquee_par", "Qui l'a convoquée", { choix: { "": "Je ne sais pas", ...MOTS.convoquee } })}</div>`,
    h`<div class="si-juge">${champ(c, "nomme_par_un_juge", "Le juge nomme-t-il lui-même ce syndic ?", { choix: { "": "Non", oui: "Oui, il le nomme" }, aide: "Oui : ce syndic agit dès l'inscription, et la seconde lecture vient après. Non : préparez le titre, une autre administratrice le confirme." })}<div class="si-nomme">${champ(c, "syndic_en_place", "Le syndic déjà en fonction", { choix: { "": "Il n'y en a pas", a_cote: "Le nouveau agit à côté", a_sa_place: "Le nouveau prend sa place" }, aide: "À sa place : le mandat en cours finit aussitôt." })}</div></div>`,
    h`<div class="si-provisoire">${cases(c, "missions", "Ce que la pièce lui permet", Object.fromEntries(Object.entries(MOTS.mission).map(([k, v]) => [k, v[0].toUpperCase() + v.slice(1)])))}</div>`,
    h`<label class="ligne-choix"><input type="checkbox" name="preparer" ${valeur(c, "preparer", false) ? "checked" : ""}><span>Préparer seulement<small>Une autre administratrice confirmera. Demandé pour un titre fondé sur un jugement, ou pour un syndic élu sans quorum.</small></span></label>`, fichier(c, "Joindre la pièce qui le prouve", "pv-2026.pdf"),
    champ(c, "remuneration", "Rémunération, pour un syndic", { choix: { "": "Sans objet", ...MOTS.remuneration } }),
    champ(c, "representant", "Représentant, pour une société", { choix: { "": "Sans objet", ...Object.fromEntries(liste("get_personnes").filter((p) => p.nature === "humain").map((p) => [p.identifiant, p.nom])) }, aide: "La personne qui agit pour la société. Il lui faut une fiche." }), champ(c, "mission_texte", "Mission, si un juge l'a fixée", { long: true }));
}
function formulaireDelegation() {
  const c = "deleguer";
  return formulaire(c, "post_acps_acp_delegations", "Préparer la délégation", h`<p>L'administratrice devra la confirmer. D'ici là, elle n'ouvre rien.</p>`,
    champ(c, "nom", "Nom", { defaut: "Anne Exemple" }), champ(c, "adresse", "Adresse postale", { defaut: "Rue Haute 4, 1000 Bruxelles" }), champ(c, "courriel", "Courriel", { type: "email", defaut: "anne@exemple.invalid" }),
    h`<fieldset class="champ"><legend>Ce que cette personne pourra faire</legend>${Object.entries(MOTS.pouvoir).map(([k, v]) => h`<label class="ligne-choix"><input type="checkbox" name="pouvoir:${k}" ${valeur(c, "pouvoir:" + k, k === "encoder") ? "checked" : ""}><span>${v[0].toUpperCase() + v.slice(1)}</span></label>`)}</fieldset>`,
    champ(c, "debut", "Début", { type: "date", defaut: "2027-01-01" }), champ(c, "fin", "Fin", { type: "date", defaut: "2027-12-31" }), champ(c, "decision", "Décision de l'assemblée qui l'autorise", { aide: "Demandée au-delà de l'encodage." }));
}

// --- L'administration ---
const etatDeFiche = (p) => p.activee ? "Compte ouvert" : p.courriel_a_confirmer ? "Courriel à confirmer" : "Pas de courriel, tout part sur papier";
const SOUS = { "": "Les ACP", personnes: "Les personnes" };
function administration() {
  if (!lis("get_moi").administrateur) return pageInconnue();
  const base = ["personnes", "nouvelle", "fiche"].includes(etat.vue) ? "personnes" : "";
  return h`${(ADMIN[etat.vue] ?? ADMIN[""])()}<nav class="sous-menu" aria-label="Administration" style="order:-1">${Object.entries(SOUS).map(([v, n]) => h`<a class="bouton" href="${lienVers("administration", v)}" ${v === base ? h`aria-current="page"` : ""}>${n}</a>`)}</nav>`;
}
const FAITS_ACP = (a) => h`<dl class="faits"><div><dt>Numéro</dt><dd>${a.numero_entreprise}</dd></div><div><dt>Syndic</dt><dd>${a.nom_syndic ?? "aucun"}</dd></div>${a.mandat_fin && h`<div><dt>Mandat</dt><dd>${a.etat_mandat === "echu" ? "terminé le" : "jusqu'au"} ${jour(a.mandat_fin)}</dd></div>`}</dl>`;
const ADMIN = {
  "": () => {
    const l = liste("get_acps");
    return h`<h1>Les ACP</h1>${montre("get_acps", l.length ? l.map((a) => h`<article class="carte ${a.confirmations_en_attente ? "travail" : ""}" ${a.etat_mandat === "absent" ? h`data-etat="acp_sans_syndic"` : ""}><div class="rang"><h2>${a.nom_usuel}</h2>${marque(MOTS.mandat[a.etat_mandat], a.etat_mandat === "en_cours" ? "bon" : "non")}</div>${FAITS_ACP(a)}
      ${a.confirmations_en_attente ? h`<p ><b>${a.confirmations_en_attente === 1 ? "Une confirmation vous attend." : a.confirmations_en_attente + " confirmations vous attendent."}</b></p>` : null}
      <div class="boutons"><a class="bouton ${a.confirmations_en_attente ? "fort" : ""}" href="${lienVers("administration", "acp")}">${a.confirmations_en_attente ? "Lire et confirmer" : "Ouvrir"}</a></div></article>`) : vide("Aucune ACP inscrite.", "Pour la première, il faut les statuts transcrits et le numéro d'entreprise.", "aucune_acp"))}
      <div class="boutons"><a class="bouton fort" href="${lienVers("administration", "inscrire")}">Inscrire une ACP</a></div>`;
  },
  inscrire: () => h`<h1>Inscrire une ACP</h1>${formulaire("inscrire_acp", "post_acps", "Inscrire cette ACP", champsACP("inscrire_acp"))}`,
  corriger: () => { const a = lis("get_acps_acp"); return h`<h1>Corriger l'inscription</h1><p>L'ACP garde son dossier. L'ancienne inscription restera lisible, et tous les copropriétaires seront prévenus.</p>
    <div class="carte" data-lit="get_acps_acp"><h2>Inscription actuelle</h2><dl class="faits"><div><dt>Nom usuel</dt><dd>${a.nom_usuel}</dd></div><div><dt>Nom légal</dt><dd>${a.nom_legal}</dd></div><div><dt>Numéro</dt><dd>${a.numero_entreprise}</dd></div></dl></div>
    ${formulaire("corriger_acp", "post_acps", "Corriger l'inscription", champsACP("corriger_acp", a), champ("corriger_acp", "motif", "Ce qui était faux", { long: true, aide: "Ne nommez personne.", defaut: "Le nom usuel était mal écrit." }))}`; },
  acp: () => {
    const a = lis("get_acps_acp"), l = liste("get_acps_acp_titres"), dep = liste("get_acps_acp_depannages"), attend = l.filter((t) => t.etat === "a_confirmer"), autres = l.filter((t) => t.etat !== "a_confirmer");
    return h`<div class="montre" data-lit="get_acps_acp" style="display:grid;gap:6px"><h1>${a.nom_usuel}</h1><p>${a.nom_legal}</p></div>
      ${attend.length > 0 && h`<section data-lit="get_acps_acp_titres"><h2>À confirmer</h2>${attend.map(carteTitre)}</section>`}
      ${accords(a)}
      <section><h2>Titres</h2>${autres.length ? autres.map(carteTitre) : vide("Aucun titre inscrit.", "Inscrivez ceux que le dernier procès-verbal nomme.")}${ranger("inscrire_titre", "Inscrire un titre", formulaireTitre())}</section>
      <section><h2>Acte de base, lots et ventes</h2><ul class="liste"><li><a href="${lienVers("administration", "ventes")}">Ventes et titulaires à confirmer</a></li><li><a href="${lienVers("administration", "acte")}">Acte de base à valider</a></li><li><a href="${lienVers("lots")}">Les lots</a></li><li><a href="${lienVers("administration", "jugement")}">Inscrire un jugement</a></li></ul></section>
      <section><h2>Dépanner</h2>${depannage(dep)}</section>
      ${retenues(a)}${reponsesSurUnPv(a.reponses_sur_un_pv)}
      ${a.seuls_accords?.length > 0 && h`<section data-etat="seuls_accords"><h2>Actes faits avec un seul accord</h2><ul class="liste">${a.seuls_accords.map((x) => h`<li><b>${MOTS.seulAccord[x.type]}</b><span class="petit">${x.personne.nom}, le ${jourHeure(x.avertissements[0].lu_le)}. A lu :</span><ul class="ordre petit">${x.avertissements[0].situations.map(phraseEtArticle)}</ul></li>`)}</ul><p class="petit">Seules les administratrices lisent cette liste.</p></section>`}
      <section><h2>Inscription</h2>${FAITS_ACP(a)}<div class="boutons"><a class="bouton" href="${lienVers("administration", "corriger")}">Corriger l'inscription</a></div>${a.inscriptions_remplacees?.length && versions(a)}</section>`;
  },
  personnes: () => {
    const l = liste("get_personnes");
    return h`<h1>Les personnes</h1><form class="saisie" data-cle="chercher" data-op="get_personnes">${champ("chercher", "nom", "Nom à chercher", { defaut: "Claire", aide: "Cherchez avant d'inscrire. Chaque recherche est inscrite au journal." })}<button type="submit" class="bouton fort">Chercher</button></form>
      ${montre("get_personnes", l.length ? h`<ul class="liste">${l.map((p) => h`<li data-etat="fiche_proposee"><a href="${lienVers("administration", "fiche")}"><b>${p.nom}${p.commune && `, à ${p.commune}`}</b></a><span>${MOTS.personne[p.nature]}. ${etatDeFiche(p)}.</span></li>`)}</ul>${l.some((p) => p.commune) && h`<p class="petit" data-etat="homonymes">Plusieurs personnes portent ce nom : la commune les distingue. En cas de doute, vérifiez avec le syndic, sur la pièce.</p>`}` : vide("Personne à ce nom.", "Vérifiez l'orthographe, puis inscrivez-la.", "personne_introuvable"))}
      <div class="boutons"><a class="bouton" href="${lienVers("administration", "nouvelle")}">Inscrire une personne</a></div>`;
  },
  nouvelle: () => h`<h1>Inscrire une personne</h1>${formulaire("inscrire", "post_personnes", "Inscrire cette personne", champ("inscrire", "nature", "Qui", { choix: MOTS.personne, defaut: "humain" }), champ("inscrire", "nom", "Nom", { defaut: "Claire Exemple" }), champ("inscrire", "adresse", "Adresse postale", { defaut: "Avenue du Parc 2, 1000 Bruxelles" }),
    champ("inscrire", "courriel", "Courriel", { type: "email", defaut: "claire@exemple.invalid", aide: "Un lien d'accès y part, valable sept jours. Laissez vide si la personne n'en a pas : elle recevra tout sur papier. Un syndic doit en avoir un." }), champ("inscrire", "numero_entreprise", "Numéro d'entreprise, pour une société", {}))}`,
  fiche: () => {
    const p = liste("get_personnes")[0];
    return h`<div class="montre" data-lit="get_personnes" style="display:grid;gap:6px"><h1>${p.nom}</h1><p data-etat="${p.activee ? "compte_ouvert" : p.courriel_a_confirmer ? "courriel_a_confirmer" : "sans_courriel"}">${MOTS.personne[p.nature]}. ${etatDeFiche(p)}.</p>${p.courriel_efface_le && h`<p class="petit">Sans confirmation, ce courriel s'efface le ${jour(p.courriel_efface_le)}.</p>`}</div>${etat.fait?.op === "post_personnes" && aPoster(etat.recu.post_personnes)}
      ${p.administrateur ? h`<div class="note" data-etat="fiche_d_administratrice"><b>Cette personne est administratrice.</b><p>Son courriel et son adresse ne se changent pas ici. Demandez à la personne qui tient le serveur de le faire.</p></div>`
        : p.activee ? h`<div class="note"><b>Cette personne a ouvert son compte.</b><p>Elle seule change son courriel et son adresse, dans son compte.</p></div>`
          : h`${p.syndic ? h`<div class="note" data-etat="syndic_tous_prevenus"><b>${p.nom} est syndic.</b><p>Si vous changez son courriel, tous les copropriétaires de ses ACP seront prévenus. Le courriel ne leur sera pas montré.</p></div>` : ""}
            <section><h2>Changer cette fiche</h2><p>Une seule chose à la fois, avec un motif.</p>
            ${ranger("courriel", p.courriel_a_confirmer ? "Remplacer le courriel" : "Ajouter un courriel", formulaire("courriel", "post_personnes", "Inscrire ce courriel", champ("courriel", "courriel", "Nouveau courriel", { type: "email", defaut: "nouveau@exemple.invalid", aide: "L'ancien lien ne servira plus. Un nouveau part à cette adresse." }), motif("courriel")))}
            ${p.courriel_a_confirmer && ranger("retrait", "Retirer le courriel", formulaire("retrait", "post_personnes", "Retirer le courriel", h`<p>Tout partira sur papier.</p>`, motif("retrait")))}
            ${ranger("adresse", "Corriger l'adresse", formulaire("adresse", "post_personnes", "Corriger l'adresse", champ("adresse", "adresse", "Bonne adresse postale", { defaut: "Rue des Tilleuls 1, 1000 Bruxelles" }), motif("adresse")))}</section>`}`;
  },
};
const motif = (cle) => champ(cle, "motif", "Motif", { long: true, aide: "Ne nommez personne.", defaut: "Demande signée, reçue le 12 avril." });
const aPoster = (r) => r?.annonce_a_poster && h`<div class="note" data-etat="annonce_a_poster"><b>Une lettre est à poster.</b><p>${r.annonce_a_poster.texte}</p><p class="petit">Copiez-la maintenant : elle n'est montrée qu'ici.</p></div>`;
/** Corriger part de ce qui est inscrit ; inscrire part d'une page vide, remplie ici d'une ACP fictive. */
const champsACP = (c, a) => { const i = a?.inscription; return [champ(c, "nom_usuel", "Nom usuel", { defaut: a?.nom_usuel ?? "Les Tilleuls" }), champ(c, "situation", "Situation de l'immeuble", { defaut: i?.situation ?? "Rue des Tilleuls 1, 1000 Bruxelles", aide: "Le nom légal en est tiré." }), champ(c, "numero_entreprise", "Numéro d'entreprise", { defaut: a?.numero_entreprise ?? "0123.456.749" }),
  champ(c, "transcription_le", "Statuts transcrits le", { type: "date", defaut: i?.transcription_le ?? "2015-06-01" }), champ(c, "reception_provisoire_le", "Réception provisoire des parties communes le", { type: "date", defaut: i?.reception_provisoire_le ?? "2015-05-01" }), fichier(c, "Joindre la preuve de transcription", "statuts-transcrits.pdf", "acp")]; };
function depannage(l) {
  const ouvert = etat.scene.depannageOuvert ?? etat.recu.post_depannages, d = ouvert && !etat.recu.post_depannages_depannage_fin ? l[0] : null;
  if (d) return h`<div class="carte travail" data-etat="depannage_ouvert"><b>Dépannage ouvert jusqu'à ${aHeure(d.fin)}.</b><p>Motif : ${d.motif}</p><p>Vous pouvez lire l'ACP, mais pas qui a voté pour, ni la pièce d'un remboursement. Vous ne pouvez rien écrire. Chaque lecture est inscrite et montrée aux copropriétaires.</p><div class="boutons"><a class="bouton" href="${lienVers("accueil")}">Lire l'ACP</a></div><form data-cle="fermer" data-op="post_depannages_depannage_fin" style="display:grid;gap:12px">${boiteRefus("fermer")}<div class="boutons"><button type="submit" class="bouton fort">Fermer maintenant</button></div></form></div>
    ${ranger("depanner", "Ouvrir un autre dépannage", formulaireDepannage())}`;
  return h`${depannagesLus(l)}${ranger("depanner", "Ouvrir un dépannage", formulaireDepannage())}`;
}
const formulaireDepannage = () => formulaire("depanner", "post_depannages", "Ouvrir le dépannage", h`<p>Les copropriétaires seront prévenus, avec votre motif.</p>`, champ("depanner", "motif", "Motif", { long: true, defaut: "Le syndic ne voit plus un PV.", aide: "Ne nommez personne." }), champ("depanner", "duree_minutes", "Durée", { choix: { 30: "30 minutes", 60: "1 heure", 120: "2 heures", 240: "4 heures, le plus long possible" }, defaut: "60" }));

// Ce que chaque geste répond quand il réussit, sauf si la scène dit autre chose.
const GESTES = {
  connecter: { fait: "Connexion faite.", vers: ["moi"] },
  lien: { rend: "202", fait: (r) => r.message, vers: ["connexion", "envoye"] },
  poser: { rend: "201", fait: "Votre mot de passe est posé. Votre session est ouverte.", vers: ["moi"] },
  confirmer_courriel: { rend: "200", fait: (r) => `Votre courriel est confirmé : ${etat.scene.confirme ?? r.courriel}. Il sert dès maintenant pour vous connecter.`, vers: ["connexion"] },
  deconnecter: { fait: "Votre session est fermée.", vers: ["connexion"] },
  preparer: { rend: "200", fait: "Votre clé est prête. Rien n'est encore actif." },
  activer: { rend: "201", fait: "Votre second facteur est actif. Vos autres sessions sont fermées." },
  chercher: { fait: "Recherche faite." },
  inscrire_fiche: { rend: "201", fait: (r) => `${r.nom} a maintenant une fiche. Il reste à confirmer.` },
  inscrire: { rend: "201", fait: (r) => `${r.nom} a maintenant une fiche.${r.courriel_a_confirmer ? " Un lien d'accès vient de partir." : " Tout partira sur papier."}`, vers: ["administration", "personnes"] },
  courriel: { rend: "200/le_syndic_poste", fait: "Le courriel est inscrit. L'ancien lien ne sert plus, un nouveau vient de partir." },
  retrait: { rend: "200/a_poster", fait: "Le courriel est retiré." },
  adresse: { rend: "200/adresse_corrigee", fait: "L'adresse est corrigée. Le courriel et son lien ne changent pas." },
  confirmer: { fait: "Le titre est confirmé. L'ACP en est prévenue." },
  inscrire_titre: { fait: "Le titre est inscrit. L'ACP en est prévenue." },
  confirmer_seule: { rend: "409/titre_de_syndic", fait: "Le titre est confirmé, avec un seul accord. L'ACP en est prévenue." },
  seconde_lecture: { fait: "La seconde lecture est faite. L'annonce quitte la tête de la page." },
  preparer_fin: { rend: "200/a_confirmer", fait: "La fin est préparée. Une autre administratrice la confirme. D'ici là, le mandat continue." },
  confirmer_fin: { rend: "200/clos", fait: (r) => `La fin de ce mandat est confirmée. L'ACP en est prévenue.` },
  retirer_fin: { rend: "200/retiree", fait: "Cette fin est retirée. Le mandat continue." },
  clore: { fait: (r) => `Le titre est clos. Ses actes restent.` },
  retirer: { fait: "La délégation est retirée." },
  deleguer: { fait: "La délégation est préparée. Elle attend l'administratrice." },
  preuves: { fait: (r) => r.manquantes.length ? `C'est inscrit. Il manque encore : ${r.manquantes.map((m) => MOTS.preuve[m].toLowerCase()).join(", ")}.` : "C'est inscrit. Plus rien ne manque." },
  inscrire_acp: { rend: "201/inscription", fait: "L'ACP est inscrite. Elle n'a pas encore de syndic.", vers: ["administration"] },
  corriger_acp: { rend: "201/remplacement", fait: "L'inscription est corrigée. Tous les copropriétaires sont prévenus.", vers: ["administration", "acp"] },
  depanner: { fait: (r) => `Le dépannage est ouvert jusqu'à ${aHeure(r.fin)}. Les copropriétaires sont prévenus.` },
  fermer: { fait: "Le dépannage est fermé." },
};
