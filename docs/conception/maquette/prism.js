// Rejoue le journal contre Prism et compare. Prism ne connaît que les formes : il accepte ce que nous refusons par une règle
// ou un droit. Un écart : une demande que nous acceptons et que Prism refuse, ou une forme que nous refusons et que Prism accepte.
const fs = require("fs"), [, , journal, base] = process.argv;
const uniques = [...new Map(JSON.parse(fs.readFileSync(journal, "utf8")).map((a) => [JSON.stringify([a.methode, a.chemin, a.corps, !!a.entetes["Titre-Id"], a.entetes.Accept, !!a.ecarts]), a])).values()];
(async () => {
  for (let i = 0; ; i++) try { await fetch(base); break; } catch (e) { if (i > 60) throw e; await new Promise((r) => setTimeout(r, 500)); }
  const ecarts = [], bilan = { acceptees: 0, refusees: 0 }, routes = new Set();
  for (const a of uniques) {
    if (!a.route) { ecarts.push("hors contrat " + a.chemin); continue; }
    const headers = { ...a.entetes, Cookie: "session=fictive" };
    let body;
    if (a.forme) { body = new FormData(); for (const [k, v] of Object.entries(a.corps)) body.append(k, v === "(fichier)" ? new Blob(["fictif"], { type: "application/pdf" }) : v, ...(v === "(fichier)" ? ["piece.pdf"] : [])); }
    else if (a.corps) body = JSON.stringify(a.corps);
    const r = await fetch(base + a.chemin, { method: a.methode, headers, body }), texte = await r.text();
    const forme = !!a.ecarts?.length, refuse = r.status >= 400;
    bilan[refuse ? "refusees" : "acceptees"]++; if (!refuse) routes.add(a.route);
    if (refuse ? a.statut < 400 : forme) ecarts.push(`${a.methode} ${a.chemin} : nous ${forme ? "refusons (" + a.ecarts.join(", ") + ")" : "répondons " + a.statut}, Prism répond ${r.status} ${texte.slice(0, 260)}`);
  }
  console.log(`${uniques.length} demandes différentes : ${bilan.acceptees} acceptées, ${bilan.refusees} refusées, ${routes.size} opérations acceptées, ${ecarts.length} écarts`);
  for (const e of ecarts.slice(0, 40)) console.log(" - " + e);
  process.exit(ecarts.length ? 1 : 0);
})();
