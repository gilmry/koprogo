// Ce que chaque geste envoie au serveur : la vraie route, le vrai corps. L'écran ne sait pas qui répond.
const ete = (d) => { const a = Number(d.slice(0, 4)), dim = (m) => { const x = new Date(Date.UTC(a, m, 0)); return x.getUTCDate() - x.getUTCDay(); };
  return d >= `${a}-03-${dim(3)}` && d < `${a}-10-${dim(10)}`; };
const instant = (d, heure) => `${d}T${heure}:00${ete(d) ? "+02:00" : "+01:00"}`;
const centimes = (t) => Math.round(parseFloat(String(t).replace(/\s/g, "").replace(",", ".")) * 100);
/** Un champ laissé vide ne part pas. */
const net = (o) => Object.fromEntries(Object.entries(o).filter(([, v]) => v !== undefined && v !== ""));
const cite = (nom, personne) => net({ personne, nom });
const plusJours = (d, n) => new Date(Date.parse(d + "T12:00:00Z") + n * 864e5).toISOString().slice(0, 10);

const acpId = () => titreCourant()?.acp ?? donnee("acps").elements[0]?.identifiant;
const agId = () => elements("assemblees")[0].identifiant;
const VENTE = I(29), JETON = "jeton-fictif";
/** Où lire chaque chose. null : rien à lire ici. */
const LIRE = {
  acps: () => "/acps", moi: () => "/moi", donnees: () => "/moi/donnees", echeances: () => "/moi/echeances", lien: () => "/liens/" + JETON,
  personnes: () => "/personnes" + (etat.cherche ? "?nom=" + encodeURIComponent(etat.cherche) : ""),
  // Le contrat ne liste pas les ventes en cours : l'identifiant vient de l'ouverture du dossier (demande de changement).
  vente: () => scene().sansVente || monde(scene().monde).vente === null || !lit("vente") ? null : `/acps/${acpId()}/ventes/${VENTE}`,
  autre: () => "/acps/" + I(999), acp: () => "/acps/" + acpId(),
  assemblee: () => `/acps/${acpId()}/assemblees/${agId()}`,
  exercice: () => `/acps/${acpId()}/exercices/${donnee("acp").exercice}`,
  passation: () => { const p = titreCourant()?.passation ?? donnee("acp").passation; return p ? `/acps/${acpId()}/passations/${p}` : null; },
  mapart: () => `/acps/${acpId()}/ma-part`, actes: () => `/acps/${acpId()}/actes-de-base`,
  ...Object.fromEntries(["titres", "lots", "assemblees", "decisions", "preuve", "charges", "appels", "contrats", "litiges", "pieces", "annonces", "regles", "depannages"].map((k) => [k, () => `/acps/${acpId()}/${k}`])),
};
const ROUTE_DE = Object.fromEntries(Object.entries(CLES).map(([r, k]) => [k, r]));

const uuid = () => "0193f0a1-7c00-7000-9000-" + [...crypto.getRandomValues(new Uint8Array(6))].map((x) => x.toString(16).padStart(2, "0")).join("");
async function appeler(methode, chemin, corps, accepte) {
  const headers = {}, t = etat.flux == null ? null : titreCache(), forme = corps instanceof FormData;
  if (chemin.startsWith("/acps/") && t?.identifiant) headers["Titre-Id"] = t.identifiant;
  if (chemin.startsWith("/acps/") && methode !== "GET") headers["Idempotency-Key"] = uuid();
  if (corps && !forme) headers["Content-Type"] = "application/json";
  if (accepte) headers.Accept = accepte;
  const r = await fetch(PREFIXE + chemin, { method: methode, headers, body: corps && !forme ? JSON.stringify(corps) : corps });
  const type = r.headers.get("Content-Type") ?? "", suite = r.headers.get("Maquette-Suite");
  return { ok: r.ok, statut: r.status, suite: suite === null ? null : Number(suite), corps: r.status === 204 ? null : type.includes("json") ? await r.json() : await r.text() };
}
class Arret extends Error { constructor(r) { super("refus"); this.r = r; } }
/** Un appel de préparation : s'il est refusé, le geste s'arrête là. */
async function dabord(...a) { const r = await appeler(...a); if (!r.ok) throw new Arret(r); return r.corps; }
const enForme = (o) => { const f = new FormData(); for (const [k, v] of Object.entries(o)) f.append(k, v, ...(v instanceof Blob ? [o.nature ? o.nature + ".pdf" : "preuve.pdf"] : [])); return f; };
const document_ = () => new Blob(["Pièce fictive de la maquette"], { type: "application/pdf" });
/** Joindre une pièce : elle part d'abord, le geste cite ensuite son identifiant. */
const joindre = async (coche, nature, visibilite = "commune") => coche !== "oui" ? undefined : (await dabord("POST", `/acps/${acpId()}/pieces`, enForme({ fichier: document_(), nature, visibilite }))).identifiant;
const inscrirePersonne = async (qui) => (await dabord("POST", "/personnes", qui)).identifiant;
const corpsActe = (a, f) => ({ total: a.total, effet: a.effet, piece: a.piece, associations_partielles: false, lots: a.lots.map((l) => ({ numero: l.numero, nature: f["nature_" + l.numero] ?? l.nature, quotites: Number(f[l.numero] ?? l.quotites) })) });

const PT = "/acps/{acp}/assemblees/{assemblee}/points", PV = "/acps/{acp}/assemblees/{assemblee}/proces-verbal", CH = "/acps/{acp}/charges";
/** geste : route principale, paramètres du chemin (p), corps (c). */
const AGIR = {
  // Son compte
  activer: { route: "POST /activation", c: (f) => ({ jeton: "jeton-a-usage-unique", mot_de_passe: f.passe }) },
  oublier: { route: "POST /activation", c: (f) => ({ courriel: f.courriel }) },
  connecter: { route: "POST /session", c: (f) => net({ courriel: f.courriel, mot_de_passe: f.passe, code: f.code }) },
  deconnecter: { route: "DELETE /session" },
  demander_secret: { route: "POST /moi/second-facteur", c: () => ({}) },
  second_facteur: { route: "POST /moi/second-facteur", c: (f) => ({ code: f.code }) },
  coordonner: { route: "PUT /moi/coordonnees", c: (f) => net({ adresse: f.adresse, courriel: f.courriel, telephone: f.telephone }) },
  effacer: { route: "POST /moi/effacement", c: (f) => net({ motif: f.motif }) },
  revenir: { route: "GET /acps" },
  // Le registre
  inscrire_acp: { route: "POST /acps", c: (f) => enForme(net({ situation: f.situation, nom_usuel: f.nom_usuel, numero_entreprise: f.numero, transcription_le: f.transcription, reception_provisoire_le: f.reception, fichier: f.preuve === "oui" ? document_() : undefined })) },
  chercher: { route: "GET /personnes", q: (f) => "?nom=" + encodeURIComponent(f.nom) },
  inscrire_personne: { route: "POST /personnes", c: (f) => net({ nature: "humain", nom: f.nom, adresse: f.adresse, courriel: f.courriel }) },
  deposer_acte: { route: "POST /acps/{acp}/actes-de-base", c: async (f) => net({ ...corpsActe(elements("actes")[0], { nature_B2: "bureau" }), effet: f.effet, piece: await joindre(f.piece, "autre") ?? I(72), remplace: elements("actes")[0].identifiant,
    fondement: f.assemblee_le ? { nature: "decision", decision: { assemblee_le: f.assemblee_le, rang: Number(f.rang) } } : undefined }) },
  figer: { route: "POST /acps/{acp}/actes-de-base/{acte}/validation", p: () => ({ acte: elements("actes")[0].identifiant }),
    avant: (f) => { const a = elements("actes")[0]; return dabord("PUT", `/acps/${acpId()}/actes-de-base/${a.identifiant}`, corpsActe(a, f)); } },
  detenir: { route: "POST /acps/{acp}/lots/{lot}/detentions", p: () => ({ lot: I(6) }), c: async (f) => { const personne = await inscrirePersonne(net({ nature: "humain", nom: f.nom, adresse: f.adresse, courriel: f.courriel }));
    return net({ effet: "2026-01-01", piece: await joindre(f.piece, "autre"), titulaires: [{ personne, droit: "propriete", numerateur: 1, denominateur: 1 }] }); } },
  confirmer_vente: { route: "POST /acps/{acp}/lots/{lot}/detentions", p: (f) => ({ lot: f.lot }), c: async (f) => { const v = elements("lots").find((l) => l.identifiant === f.lot).vente, a = v.acquereurs[0];
    return { effet: v.acte_le, piece: v.piece, titulaires: [{ personne: a.personne ?? await inscrirePersonne(a.identite), droit: a.droit, numerateur: a.numerateur, denominateur: a.denominateur }], vente: v.identifiant }; } },
  mandater: { route: "POST /acps/{acp}/lots/{lot}/mandataire", p: (f) => ({ lot: f.lot }), c: (f) => ({ personne: f.personne, effet: scene().le, piece: I(81) }) },
  inscrire_titre: { route: "POST /acps/{acp}/titres", c: (f) => net({ personne: f.personne, nature: f.nature, debut: f.debut, fin: f.fin, source: "decision", piece: I(82), remuneration: f.nature === "syndic" ? "gratuit" : undefined }) },
  confirmer_titre: { route: "POST /acps/{acp}/titres", c: async (f) => { const t = elements("titres").find((x) => x.identifiant === f.titre);
    return net({ personne: t.personne ?? await inscrirePersonne(t.a_inscrire[0]), nature: t.nature, debut: t.debut, fin: t.fin, source: t.nature === "delegue" ? "delegation" : "decision", a_confirmer: t.identifiant, piece: t.piece, remuneration: t.remuneration }); } },
  clore_titre: { route: "POST /acps/{acp}/titres/{titre}/cloture", p: (f) => ({ titre: f.titre }), c: (f) => ({ motif: "fin_de_fonction", effet: f.effet }) },
  depanner: { route: "POST /depannages", c: (f) => ({ acp: acpId(), motif: f.motif, duree_minutes: Number(f.duree) }) },
  finir_depannage: { route: "POST /depannages/{depannage}/fin", p: () => ({ depannage: elements("depannages")[0]?.identifiant ?? I(4) }) },
  // Le syndic prépare
  prouver: { route: "PUT /acps/{acp}/preuves-du-syndic", c: async (f) => { const m = donnee("moi"), bce = await joindre(f.bce, "declaration_bce"), assurance = await joindre(f.assurance, "assurance");
    return net({ declaration_bce: bce && { syndic_declare: cite(m.nom, m.personne), declare_le: "2027-04-02", piece: bce }, assurance: assurance && { piece: assurance, jusqu_au: "2028-03-31" } }); } },
  deleguer: { route: "POST /acps/{acp}/delegations", c: (f) => ({ personne: net({ nature: "humain", nom: f.nom, adresse: f.adresse, courriel: f.courriel }), pouvoirs: ["encoder", "payer"].filter((p) => f[p] === "oui"), debut: f.debut, fin: f.fin }) },
  regler: { route: "POST /acps/{acp}/regles", c: async (f) => ({ effet: f.effet, piece: await joindre(f.piece, "reglement_ordre_interieur"), periode_debut: f.periode_debut.slice(5), exercice_debut: "01-01",
    cles: [{ nom: f.cle, lots: elements("lots").filter((l) => f["lot_" + l.numero] === "oui").map((l) => ({ lot: l.identifiant, poids: l.quotites })) }] }) },
  participants: { route: "POST /acps/{acp}/participants/demandes" },
  reprendre: { route: "POST /acps/{acp}/reprise", c: async (f) => ({ date: f.date, compte_roulement_centimes: centimes(f.banque_roulement), compte_reserve_centimes: centimes(f.banque_reserve), especes_centimes: 0,
    roulement_centimes: centimes(f.roulement), reserve_centimes: centimes(f.reserve), dettes_centimes: 0, soldes: elements("lots").map((l) => ({ lot: l.identifiant, centimes: -centimes(f["du_" + l.numero] || "0") || 0 })),
    pieces: [await joindre(f.piece, "releve_bancaire")].filter(Boolean), manquants: f.manque ? [f.manque] : [] }) },
  deposer: { route: "POST /acps/{acp}/pieces", c: (f) => enForme({ ...(f.fichier === "oui" ? { fichier: document_() } : {}), nature: f.nature, visibilite: f.visibilite }) },
  // L'assemblée
  preparer: { route: "POST /acps/{acp}/assemblees", c: (f) => { const sans = donnee("acp").etat_mandat === "absent"; return { nature: sans ? "extraordinaire" : "ordinaire", le: instant(f.le, f.heure), lieu: f.lieu, urgence: false, demandeur: sans ? "conseil" : "syndic" }; } },
  seconde: { route: "POST /acps/{acp}/assemblees", c: (f) => ({ nature: "seconde_seance", le: instant(f.le, f.heure), lieu: donnee("assemblee").lieu, urgence: false, premiere_seance: agId(), raison: "quorum_manque", demandeur: "syndic" }) },
  proposer: { route: "POST /acps/{acp}/propositions", c: (f) => net({ intitule: f.intitule, motif: f.motif, nature: f.nature }) },
  exiger: { route: "POST /acps/{acp}/requetes", c: async (f) => ({ cosignataires: [donnee("moi").personne, ...["paul", "omar", "lin"].filter((q) => f[q] === "oui").map((q) => ID[q])], points: [f.sujet === "autre" ? { intitule: f.intitule, nature: "autre" } : { intitule: "Révoquer le syndic", nature: "revocation_syndic", ...(donnee("acp").nom_syndic ? { personne_concernee: cite(donnee("acp").nom_syndic) } : {}) }], piece: await joindre(f.piece, "requete") }) },
  accorder: { route: "PUT /acps/{acp}/accord-courriel", c: async (f) => net({ accepte: true, piece: await joindre(f.piece, "accord_courriel", "privee") }) },
  ajouter_point: { route: "POST " + PT, c: (f) => net(f.nature === "nomination_syndic" ? { intitule: `Nommer ${f.nom} comme syndic`, nature: f.nature, personne_concernee: cite(f.nom), mandat: f.nom ? mandatPropose() : undefined,
    a_inscrire: [{ nature: "humain", nom: f.nom, adresse: "Avenue du Parc 2, 1000 Bruxelles", courriel: "claire@exemple.invalid" }] } : { intitule: f.intitule, nature: f.nature }) },
  inscrire_proposition: { route: "POST " + PT, c: (f) => { const p = donnee("assemblees").propositions.find((x) => x.identifiant === f.proposition); return { intitule: p.intitule, nature: p.nature, proposition: p.identifiant }; } },
  convoquer: { route: "POST /acps/{acp}/assemblees/{assemblee}/convocation", c: (f) => ({ consultation_documents: f.consultation }) },
  ouvrir: { route: "POST /acps/{acp}/assemblees/{assemblee}/ouverture", c: async (f) => { const m = donnee("moi"), qui = (k) => participants().filter((p) => f[p.personne] === k).map((p) => p.personne), rep = qui("represente");
    const piece = rep.length ? await joindre(f.procuration, "procuration") : undefined;
    return { president: f.president, secretaire: cite(m.nom, m.personne), presents: qui("present"), a_distance: qui("distance"), procurations: rep.map((mandant) => net({ mandant, mandataire: cite(f.par), notariee: false, piece })) }; } },
  arriver: { route: "POST /acps/{acp}/assemblees/{assemblee}/presences", c: (f) => ({ personne: f.personne, mouvement: "arrivee", a: instant(scene().le, f.a) }) },
  voter: { route: `POST ${PT}/{point}/vote`, p: () => ({ point: donnee("assemblee").points.find((p) => p.rang === scene().point).identifiant }), c: (f) => ({ bulletins: donnee("assemblee").presences.filter((p) => f[p.personne]).map((p) => ({ coproprietaire: p.personne, choix: f[p.personne] })) }) },
  rediger: { route: "POST " + PV },
  signer: { route: `POST ${PV}/signature`, c: async (f) => net({ piece: await joindre(f.piece, "proces_verbal"), signataires: donnee("assemblee").presences.slice(0, 3).map((p) => cite(p.nom, p.personne)) }) },
  juger: { route: "POST /acps/{acp}/jugements", c: async (f) => net({ decision: f.decision, effet: f.effet, le: f.le, piece: await joindre(f.piece, "jugement"), texte: f.texte }) },
  plaider: { route: "POST /acps/{acp}/litiges", c: async (f) => net({ role: f.role, partie_adverse: cite(f.contre), objet: f.objet, montant_centimes: centimes(f.montant), piece: await joindre(f.piece, "autre"), numero_de_role: f.numero }) },
  // Les comptes
  budgeter: { route: "POST /acps/{acp}/budgets", c: async (f) => ({ exercice: 2027, nature: "ordinaire", lignes: LIGNES.map(([k, libelle]) => ({ libelle, centimes: centimes(f[k]), cle: "quotites" })), reserve_centimes: centimes(f.reserve),
    decision_anterieure: { assemblee_le: f.assemblee_le, intitule: "Budget ordinaire 2027", piece: I(232) } }) },
  contracter: { route: "POST /acps/{acp}/contrats", c: async (f) => net({ objet: f.objet, prestataire: cite(f.prestataire), debut: f.debut, fin: f.fin, montant_centimes: centimes(f.montant), lie_au_syndic: f.lie === "oui", regulier: true, devis: [I(85)], motif_devis_unique: f.motif, piece: await joindre(f.piece, "contrat") }) },
  evaluer: { route: "POST /acps/{acp}/contrats/{contrat}/evaluations", p: (f) => ({ contrat: f.contrat }), c: (f) => net({ avis: f.avis, commentaire: f.commentaire }) },
  encoder: { route: "POST " + CH, c: async (f) => net({ libelle: f.libelle, centimes: centimes(f.montant), fonds: "roulement", date: f.date, fournisseur: cite(f.fournisseur), iban: f.iban?.replace(/\s/g, ""), cle: f.cle, fondement: { nature: "budget", reference: I(16) }, piece: await joindre(f.piece, "facture") }) },
  encoder_urgence: { route: "POST " + CH, c: (f) => net({ libelle: f.libelle, centimes: centimes(f.montant), fonds: "roulement", date: f.date, fournisseur: cite("Chauffage Exemple"), fondement: { nature: "acte_conservatoire" }, motif_urgence: f.motif, piece: I(252) }) },
  valider: { route: `POST ${CH}/{charge}/validation`, p: (f) => ({ charge: f.charge }), c: () => ({}) },
  annuler_charge: { route: `POST ${CH}/{charge}/annulation`, p: (f) => ({ charge: f.charge }), c: (f) => net({ motif: f.motif }) },
  payer: { route: `POST ${CH}/{charge}/paiement`, p: (f) => ({ charge: f.charge }), avant: (f) => f.urgence ? dabord("POST", `/acps/${acpId()}/charges/${f.charge}/validation`, { motif_urgence: f.urgence }) : null,
    c: (f) => net({ execute_le: f.date, moyen: "virement", reference: "Virement du " + f.date, iban: f.iban?.replace(/\s/g, ""), motif_urgence: f.urgence }) },
  appeler: { route: "POST /acps/{acp}/appels", c: (f) => ({ budget: donnee("exercice").budgets[0].identifiant, periode: f.periode, echeance: f.echeance }) },
  encaisser: { route: "POST /acps/{acp}/encaissements", c: (f) => net({ lot: f.lot, centimes: centimes(f.montant), recu_le: f.date, moyen: "virement", fonds: "roulement", reference: "+++000/0000/00000+++" }) },
  annuler_encaissement: { route: "POST /acps/{acp}/encaissements/{encaissement}/annulation", p: (f) => ({ encaissement: f.encaissement }), c: (f) => net({ motif: f.motif }) },
  rapporter: { route: "POST /acps/{acp}/exercices/{exercice}/rapports", p: (f) => ({ exercice: f.exercice }), c: async (f) => net({ auteur_titre: titreCourant().nature, piece: await joindre(f.piece, "rapport_de_controle"), avis: f.avis }) },
  cloturer: { route: "POST /acps/{acp}/exercices/{exercice}/cloture", p: (f) => ({ exercice: f.exercice }), c: () => ({ decision: I(63) }) },
  exporter: { route: "GET /acps/{acp}/exercices/{exercice}", p: () => ({ exercice: donnee("exercice").exercice }), accepte: "text/csv" },
  // Transmettre, vendre
  remettre: { route: "POST /acps/{acp}/passations/{passation}/remise", p: () => ({ passation: donnee("passation").identifiant }), c: (f) => ({ elements: donnee("passation").elements.map((e) => net({ element: e.element, pieces: e.pieces, explication: e.element === "sinistres" ? f.sinistres : e.explication })) }) },
  ouvrir_vente: { route: "POST /acps/{acp}/ventes", c: (f) => ({ lot: f.lot, demandeur: f.demandeur, motif: "vente", demande: "informations", demande_le: f.demande_le }) },
  remettre_vente: { route: "POST /acps/{acp}/ventes/{vente}/lien", p: () => ({ vente: VENTE }), c: () => { const v = donnee("vente"); return { expire_le: instant(plusJours(scene().le, 30), "00:00"), etape: v.etat.startsWith("releves") ? "releves" : "informations", elements: v.elements, participants: true }; } },
  retirer_lien: { route: "DELETE /acps/{acp}/ventes/{vente}/lien", p: () => ({ vente: VENTE }) },
  constater: { route: "POST /acps/{acp}/ventes/{vente}/transfert", p: () => ({ vente: VENTE }), c: async (f) => net({ acte_le: f.acte_le, jouissance_le: f.acte_le, accord_contraire: false, piece: await joindre(f.piece, "acte_de_vente"),
    acquereurs: [{ identite: net({ nature: "humain", nom: f.nom, adresse: "Rue Neuve 9, 1000 Bruxelles", courriel: f.courriel }), droit: "propriete", numerateur: 1, denominateur: 1 }] }) },
};
const LIGNES = [["assurance", "Assurance incendie", "1 200,00"], ["nettoyage", "Nettoyage", "4 800,00"], ["energie", "Eau et électricité communes", "3 900,00"], ["entretien", "Entretien technique", "900,00"], ["syndic", "Frais du syndic, sur pièces", "1 200,00"]];
const mandatPropose = () => donnee("acp").etat_mandat === "absent" ? { debut: "2028-06-01", fin: "2031-05-31", remuneration: "forfait" } : { debut: "2027-04-01", fin: "2030-03-31", remuneration: "forfait" };

/** Jouer un geste. Rend la réponse du serveur, quelle qu'elle soit. */
async function jouer(action, f, corps) {
  const g = AGIR[action];
  for (;;) try {
    await g.avant?.(f);
    const p = { acp: g.route.includes("{acp}") ? acpId() : "", assemblee: g.route.includes("{assemblee}") ? agId() : "", ...g.p?.(f) };
    const [methode, modele] = g.route.split(" ");
    return await appeler(methode, modele.replace(/\{(\w+)\}/g, (_, k) => p[k]) + (g.q?.(f) ?? ""), corps ?? await g.c?.(f), g.accepte);
  } catch (e) { if (e instanceof Arret) return e.r; if (!(e instanceof Manque)) throw e; await e.promesse; }
}
