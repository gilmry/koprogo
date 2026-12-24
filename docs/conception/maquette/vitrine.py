"""Écrit les pages de la vitrine, depuis versions.json, les films et la couverture.

    python vitrine.py <dossier vitrine>        # bibliothèque standard seulement
"""
import json
import sys
from html import escape as e
from pathlib import Path

ICI = Path(__file__).parent
AVIS = """<div class="avis"><b>C'est une maquette.</b> Les personnes et les chiffres sont inventés. Il n'y a aucun logiciel derrière, et rien n'est enregistré. Les règles restent à relire par un juriste et un comptable.</div>"""
JS = """<script>
const boite = document.querySelector("dialog"), film = boite.querySelector("video");
document.addEventListener("click", (c) => {
  const v = c.target.closest(".vignette");
  if (!v || !boite.showModal) return;
  c.preventDefault();
  boite.querySelector("span").textContent = v.dataset.titre;
  film.src = v.href; film.poster = v.querySelector("img").src; boite.showModal(); film.play().catch(() => {});
});
boite.querySelector("button").onclick = () => boite.close();
boite.onclose = () => { film.pause(); film.removeAttribute("src"); film.load(); };
</script>"""


def page(titre, corps, css, fin=""):
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title><link rel="icon" href="data:,"><link rel="stylesheet" href="{css}"></head>
<body>{corps}{fin}</body></html>
"""


def duree(s):
    return f"{s // 60} min {s % 60:02d}" if s >= 60 else f"{s} secondes"


def carte(f):
    lignes, avant = [], None
    for x in f["texte"]:
        qui = f"<b>{e(x['qui'])}{', refusé' if x['refus'] else ''}</b>" if (x["qui"], x["refus"]) != avant else ""
        avant = (x["qui"], x["refus"])
        lignes.append(f"<li{' class=non' if x['refus'] else ''}>{qui}{e(x['texte'])}</li>")
    n = f["n"]
    return f"""<article class="film"><a class="vignette" href="films/parcours-{n}.mp4" data-titre="{e(f['titre'])}" aria-label="Voir le film : {e(f['titre'])}"><img src="films/parcours-{n}.jpg" alt="" loading="lazy"></a>
<div class="texte"><h3><span>{n}.</span> {e(f['titre'])}</h3><p>{e(f['dit'])}</p><p class="doux">{duree(f['duree'])}, sans le son</p></div>
<a class="bouton" href="maquette/#/{n}/1" aria-label="Essayer : {e(f['titre'])}">Essayer</a>
<details><summary>Lire le commentaire du film</summary><ol class="paroles">{''.join(lignes)}</ol></details></article>"""


def page_version(v, films, couverture, dessin):
    cartes = [carte(f) for f in films]
    return page(f"KoproGo, vitrine version {v['numero']}", f"""<header class="tete"><p><a href="../index.html">Toutes les versions</a></p><h1>Un immeuble, douze histoires</h1>
<p>Voici Les Tilleuls : huit lots, six copropriétaires, un syndic bénévole. Regardez comment KoproGo les aide, puis essayez à leur place.</p>{dessin}</header>
<main>{AVIS}<a class="bouton large" href="maquette/">Essayer la maquette</a>
<section><h2>La vie d'un immeuble</h2><p class="doux">Sept films, dans l'ordre. Touchez une image pour lancer.</p>{''.join(cartes[:7])}</section>
<section><h2>Et aussi</h2><p class="doux">Cinq films de plus, pour voir le reste.</p>{''.join(cartes[7:])}</section>
<section><h2>Ce qui peut encore changer</h2><ul class="puces">{''.join(f'<li>{e(x)}</li>' for x in v['peut_changer'])}</ul></section>
<section><h2>Pour les curieux</h2><p>Version {v['numero']}, {e(v['date'])}, {e(v['moment'])}.</p><ul class="puces">
<li><a href="evolution.html">Ce qui a changé dans le contrat, et pourquoi</a></li>
<li><a href="couverture.html">Où voir chaque fonction</a> : {couverture['avec_ecran']} sur {couverture['operations']} ont un écran</li>
<li><a href="koprogo.openapi.json">Le contrat de cette version</a>, commit <code>{v['contrat']}</code></li></ul></section></main>
<dialog aria-label="Film"><p><span></span><button type="button">Fermer</button></p><video controls playsinline preload="none"></video></dialog>""", "../vitrine.css", JS)


def page_couverture(v, c, films):
    noms = {f["n"]: f["titre"] for f in films}
    lignes = "".join(f"""<li class="operation"><h3>{e(x['resume'])}</h3><p class="doux"><code>{e(x['operation'])}</code></p>
<p>Écran : {e(', '.join(x['ecrans']))}</p><p>Parcours : {', '.join(f'<a href="maquette/#/{n}/1" title="{e(noms[n])}">{n}</a>' for n in x['parcours']) or 'visite libre seulement'}</p></li>""" for x in c["lignes"])
    return page("Où voir chaque fonction, KoproGo", f"""<header class="tete simple"><p><a href="index.html">La vitrine, version {v['numero']}</a></p><h1>Où voir chaque fonction</h1>
<p>Le contrat décrit {c['operations']} fonctions. Chacune a été appelée avec succès depuis un écran de la maquette, dont {c['dans_un_parcours']} dans un parcours guidé.</p></header>
<main><section><ul>{lignes}</ul><p>Pour un outil : <a href="couverture.json">couverture.json</a>.</p></section></main>""", "../vitrine.css")


PIVOT = "../pivot/koprogo-pivot-2026-12-24"  # fourni par la publication, à côté de vitrine/ ; absent du dépôt
POURQUOI = f"""<section class="pivot"><h2>Pourquoi KoproGo repart de zéro</h2>
<p>Un premier KoproGo existait, mais des règles de la loi y manquaient. Il était bâti autour de l'entreprise de gestion. Le nouveau met l'association des copropriétaires (ACP) au centre : le syndic change, l'ACP garde toutes ses données.</p>
<details><summary>Voir la vidéo (1 min 34, sans son)</summary>
<video controls playsinline preload="none" width="1080" height="1920" poster="{PIVOT}.jpg" src="{PIVOT}.mp4" aria-label="Pourquoi KoproGo repart de zéro, texte à l'écran, sans son"></video></details></section>"""


def accueil(versions):
    faites = "".join(f"""<article class="version"><h2>Version {v['numero']}</h2><p><b>{e(v['date'])}</b>, {e(v['moment'])}. {e(v['dit'])}</p>
<p><a class="bouton" href="{v['dossier']}/index.html">Voir les films et essayer</a></p>
<h3>Ce qui peut encore changer</h3><ul class="puces">{''.join(f'<li>{e(x)}</li>' for x in v['peut_changer'])}</ul>
<p class="doux">Contrat au commit <code>{v['contrat']}</code>. <a href="{v['dossier']}/evolution.html">Ce qui a changé depuis le {'contrat signé' if v['numero'] == 1 else 'numéro précédent'}</a></p></article>""" for v in reversed(versions))
    return page("La vitrine de KoproGo", f"""<header class="tete simple"><h1>La vitrine de KoproGo</h1>
<p>KoproGo aidera les petits immeubles à se gérer seuls : assemblées, comptes, syndic. Il n'existe pas encore. Voici ce qu'il sera, étape par étape.</p>
<p><a class="bouton clair" href="{versions[-1]['dossier']}/index.html">Voir les douze films</a></p></header>
<main>{AVIS}{POURQUOI}<section><h2>Les versions</h2>{faites}
<article class="version vide"><h2>Version {len(versions) + 1}</h2><p>Elle viendra à la fin de la conception, après l'architecture et la sécurité. On pourra alors comparer les deux, écran par écran.</p></article></section></main>""", "vitrine.css")


def main():
    vitrine, versions = Path(sys.argv[1]), json.loads((ICI / "versions.json").read_text(encoding="utf-8"))
    v = versions[-1]
    ici = vitrine / v["dossier"]
    films = sorted((json.loads(f.read_text(encoding="utf-8")) for f in (ici / "films").glob("*.json")), key=lambda f: f["n"])
    if [f["n"] for f in films] != list(range(1, 13)):
        sys.exit(f"films présents : {[f['n'] for f in films]}")
    couverture = json.loads((ici / "couverture.json").read_text(encoding="utf-8"))
    dessin = (ICI / "facade.svg").read_text(encoding="utf-8")
    for nom, texte in {"index.html": page_version(v, films, couverture, dessin), "couverture.html": page_couverture(v, couverture, films)}.items():
        (ici / nom).write_text(texte, encoding="utf-8")
    (vitrine / "index.html").write_text(accueil(versions), encoding="utf-8")
    (vitrine / "vitrine.css").write_text((ICI / "vitrine.css").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"vitrine écrite : {len(films)} films, {sum(f['duree'] for f in films)} s")


main()
