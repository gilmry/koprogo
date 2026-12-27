"""Écrit la vitrine de la version 2 : la page des films, la différence avec la version 1, et la fiche de la page d'accueil.

    python3 -B vitrine.py <site construit> <dossier vitrine> <trace de la couverture : pris/en tout>

Le dossier vitrine contient déjà v1-apres-prd/, index.html et v2-apres-conception/films/. La version 1 n'est pas touchée.
Le numéro du contrat et ses changements viennent de evolution-v2.json. Bibliothèque standard seulement.
"""
import json
import re
import shutil
import subprocess
import sys
from html import escape as e
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[3]
V1, V2 = "v1-apres-prd", "v2-apres-conception"
DATE = "26 décembre 2026"
AVIS = """<div class="avis"><b>C'est une maquette.</b> Les personnes et les chiffres sont inventés. Rien n'est programmé, et rien n'est enregistré. Ni juriste ni comptable n'ont encore relu ces règles.</div>"""
PEUT_CHANGER = [
    "Les règles : un juriste et un comptable doivent encore les relire.",
    "Les choix marqués « décidé par délégation du PO » : le PO les accepte comme base de travail, sous réserve du juriste et du comptable. Cinq choix attendent encore sa réponse.",
    "Les mots et l'ordre des écrans : aucune personne extérieure ne les a essayés.",
]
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
# Les styles propres à la version 2 restent ici : vitrine.css sert aussi la version 1.
STYLE = """<style>
.deux { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; max-width: 26rem; margin-top: 12px; }
.deux figure { margin: 0; } .deux img { display: block; width: 100%; height: auto; border-radius: 10px; box-shadow: 0 0 0 1px var(--trait); }
.deux figcaption { font-size: .9375rem; color: var(--encre2); padding-top: 6px; }
.regle dl { display: grid; gap: 8px; margin-top: 10px; } .regle dt { font-size: .9375rem; font-weight: 650; color: var(--encre2); }
@media (min-width: 640px) { .regle dl { grid-template-columns: 7.5rem 1fr; } }
</style>"""

# Ce que chaque parcours montre de plus qu'en version 1. Vérifié contre les commentaires des films de la version 1.
DE_PLUS = {
    1: "L'acte de base se prépare en brouillon. S'il change plus tard, une seconde administratrice le relit.",
    2: "Un vote mal noté se corrige, avec un motif. L'ancien résultat reste lisible.",
    3: "Mêmes étapes. L'écran dit maintenant la première date possible.",
    4: "Un trop-payé se voit, et l'écran dit quelle dette un paiement a réglée d'abord.",
    5: "La passation se suit élément par élément, des deux côtés.",
    6: "Paul lit l'adresse d'un recommandé, celle-là seulement, et jusqu'à la séance.",
    7: "Une assemblée oubliée est nommée. Qui a inscrit la vente ne la confirme pas.",
    8: "Le courriel change en deux temps, et l'effacement va jusqu'à la dernière page.",
    9: "Les comptes repris contiennent les dettes. Un budget mal recopié se remplace.",
    10: "Un avoir se rend, même sur un autre compte. La clôture attend une vente à confirmer.",
    11: "La version 1 s'arrêtait à la requête. Ici, Nadia convoque, tient la séance et envoie le procès-verbal.",
    12: "Le courriel d'une fiche s'ajoute ou se retire, avec un motif, et le syndic le sait.",
}
# (titre, avant, maintenant, pourquoi). « Avant » se lit au commit de la version 1, « maintenant » dans le modèle et le PRD.
REGLES = [
    ("Qui prépare un titre ne le confirme pas", "Une administratrice confirme le titre. Rien ne dit qui.",
     "La personne qui a tenu la séance, déposé le procès-verbal ou préparé la délégation ne le confirme pas.", "Un droit s'ouvre toujours sous deux regards. Règle T10."),
    ("L'acte de base se relit à deux", "Une administratrice peut l'écrire et le valider.",
     "C'est encore vrai avant le premier syndic. Ensuite, une autre personne valide.", "Les parts de chaque lot en dépendent. Règle B2, FR-012."),
    ("Une vente, deux personnes", "Le syndic inscrit la vente, une administratrice confirme.",
     "En plus, la personne qui a inscrit la vente ne la confirme jamais, même si elle a les deux rôles.", "Un lot ne change pas de mains sur une seule parole. Règle C8."),
    ("L'année attend les ventes", "Rien n'est dit d'une vente encore en attente.",
     "L'année ne se ferme pas tant qu'une vente qui la touche attend sa confirmation. Les années se ferment dans l'ordre.", "Sinon, l'argent de fin d'année irait à la mauvaise personne. Règle C20."),
    ("Un trop-payé se rend", "Un trop-payé devient un avoir. Rien ne dit comment le rendre.",
     "Il se rend sur le compte d'où il vient, ou sur un autre demandé par écrit et confirmé. La personne est prévenue à chaque fois, et sa pièce reste privée.", "La personne doit pouvoir réagir, et son compte ne regarde qu'elle. Règles C19 et T9."),
    ("Certains gestes redemandent un code", "Se connecter avec son second facteur suffit.",
     "Valider l'acte, confirmer un titre ou une vente, rendre un avoir, changer de courriel : il faut un code de moins de quinze minutes.", "Ces gestes pèsent lourd, ou ne se défont pas. FR-003."),
    ("Le courriel se confirme", "Rien ne dit quand un courriel inscrit commence à servir.",
     "Il sert après un clic sur le lien reçu. D'ici là, tout part sur papier.", "Une faute de frappe enverrait une convocation ailleurs. Règle A5, FR-002."),
    ("L'immeuble arrive avec ses dettes", "La reprise dit l'argent et le solde de chaque lot.",
     "Elle dit aussi ce que l'ACP doit, et la part du roulement qui reste d'une année à l'autre.", "Sans elles, le premier bilan serait faux. FR-016, FR-043."),
    ("Une saisie fausse se remplace", "C'est écrit pour un paiement, une facture et la situation de départ.",
     "Un budget recopié et un contrat se remplacent aussi, avec un motif que tout le monde lit.", "Une erreur du premier jour ne doit pas rester. FR-030 et FR-036."),
]


def page(titre, corps, css, fin=""):
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title><link rel="icon" href="data:,"><link rel="stylesheet" href="{css}">{STYLE}</head>
<body>{corps}{fin}</body></html>
"""


def duree(s):
    return f"{s // 60} min {s % 60:02d}" if s >= 60 else f"{s} secondes"


def carte(f):
    lignes, avant = [], None
    for x in f["texte"]:
        cle = (x["qui"], x["refus"])
        qui = f"<b>{e(x['qui'])}{', refusé' if x['refus'] else ''}</b>" if cle != avant else ""
        avant = cle
        lignes.append(f"<li{' class=non' if x['refus'] else ''}>{qui}{e(x['texte'])}</li>")
    n = f["n"]
    return f"""<article class="film"><a class="vignette" href="films/parcours-{n}.mp4" data-titre="{e(f['titre'])}" aria-label="Voir le film : {e(f['titre'])}"><img src="films/parcours-{n}.jpg" alt="" loading="lazy"></a>
<div class="texte"><h3><span>{n}.</span> {e(f['titre'])}</h3><p>{e(f['dit'])}</p><p class="doux">{duree(f['duree'])}, sans le son</p></div>
<a class="bouton" href="maquette/index.html#/p{n}/{f['premiere']}" aria-label="Essayer : {e(f['titre'])}">Essayer</a>
<details><summary>Lire le commentaire du film</summary><ol class="paroles">{''.join(lignes)}</ol></details></article>"""


def page_films(films, contrat, ecrans, couverture, dessin):
    cartes = [carte(f) for f in films]
    return page("KoproGo, vitrine version 2", f"""<header class="tete"><p><a href="../index.html">Toutes les versions</a></p><h1>Le même immeuble, en entier</h1>
<p>Les Tilleuls : huit lots, six copropriétaires, un syndic bénévole. La conception est écrite, sa relecture finale reste à faire. Voici tous les écrans de la première version de KoproGo.</p>{dessin}</header>
<main>{AVIS}<a class="bouton large" href="maquette/index.html">Essayer la maquette</a>
<section><h2>La vie d'un immeuble</h2><p class="doux">Sept films, dans l'ordre. Touchez une image pour lancer.</p>{''.join(cartes[:7])}</section>
<section><h2>Et aussi</h2><p class="doux">Cinq films de plus, pour voir le reste.</p>{''.join(cartes[7:])}</section>
<section><h2>Ce qui a changé depuis la version 1</h2><p>Les écrans, les règles et le contrat, côte à côte.</p><p><a class="bouton" href="difference.html">Comparer les deux versions</a></p></section>
<section><h2>Ce qui peut encore changer</h2><ul class="puces">{''.join(f'<li>{e(x)}</li>' for x in PEUT_CHANGER)}</ul></section>
<section><h2>Pour les curieux</h2><p>Version 2, {DATE}, à la fin de la conception.</p><ul class="puces">
<li>{ecrans} écrans à essayer. {couverture[0]} vérifications sur {couverture[1]} : chaque fonction, chaque refus et chaque droit du contrat a son écran.</li>
<li><a href="evolution.html">Ce qui a changé dans le contrat, et pourquoi</a></li>
<li><a href="koprogo.openapi.json">Le contrat de cette version</a>, commit <code>{contrat}</code></li></ul></section></main>
<dialog aria-label="Film"><p><span></span><button type="button">Fermer</button></p><video controls playsinline preload="none"></video></dialog>""", "../vitrine.css", JS)


def page_difference(films, avant, ordre, ecrans, evolution):
    lignes = "".join(f"""<article><h3>{f['n']}. {e(f['titre'])}</h3><p>{e(DE_PLUS[f['n']])}</p>
<div class="deux"><figure><img src="../{V1}/films/parcours-{f['n']}.jpg" alt="Version 1, un écran du parcours" loading="lazy"><figcaption>Version 1, {avant[f['n']]['etapes']} étapes. <a href="../{V1}/films/parcours-{f['n']}.mp4" aria-label="Film, version 1 : {e(f['titre'])}">Film</a></figcaption></figure>
<figure><img src="films/parcours-{f['n']}.jpg" alt="Version 2, un écran du parcours" loading="lazy"><figcaption>Version 2, {len(ordre[f['n']])} écrans. <a href="films/parcours-{f['n']}.mp4" aria-label="Film, version 2 : {e(f['titre'])}">Film</a></figcaption></figure></div></article>""" for f in films)
    regles = "".join(f"""<article class="regle"><h3>{e(t)}</h3><dl><dt>Avant</dt><dd>{e(a)}</dd><dt>Maintenant</dt><dd>{e(m)}</dd><dt>Pourquoi</dt><dd>{e(p)}</dd></dl></article>""" for t, a, m, p in REGLES)
    tot, g = evolution["totaux"], evolution["totaux"]["par_genre"]
    themes = "".join(f"<li>{e(t['titre'])}</li>" for t in evolution["themes"])
    chiffres = [(f"{sum(a['etapes'] for a in avant.values())} → {sum(map(len, ordre.values()))}", "étapes guidées, puis écrans guidés"), (ecrans, "écrans en tout"), (f"{tot['operations_avant']} → {tot['operations_apres']}", "points d'API"), (tot["changements"], "changements dans le contrat")]
    return page("Version 1 et version 2, KoproGo", f"""<header class="tete simple"><p><a href="index.html">La vitrine, version 2</a></p><h1>Ce qui a changé depuis la version 1</h1>
<p>La version 1 suivait le PRD. Depuis, l'architecture, la sécurité et la découpe du travail ont tout relu. Voici ce qu'elles ont changé.</p></header>
<main>{AVIS}<section><h2>En chiffres</h2><dl class="chiffres">{''.join(f'<div><dt>{m}</dt><dd>{v}</dd></div>' for v, m in chiffres)}</dl>
<p class="doux">Les deux premiers nombres ne se comptent pas pareil : une étape de la version 1 pouvait passer par plusieurs écrans.</p>
<ul class="puces"><li><a href="#regles">Les règles</a></li><li><a href="#ecrans">Les écrans</a></li><li><a href="#contrat">Le contrat</a></li></ul></section>
<section id="regles"><h2>Les règles</h2><p>{len(REGLES)} règles neuves ou plus précises. Elles sont décidées par délégation du PO. Le 26 décembre 2026, le PO les a acceptées comme base de travail, sous réserve du juriste et du comptable.</p>{regles}</section>
<section id="ecrans"><h2>Les écrans</h2><p>Les mêmes douze parcours, redessinés à partir du contrat.</p>{lignes}</section>
<section id="contrat"><h2>Le contrat</h2><p>Le contrat décrit ce que les écrans demandent au serveur, en OpenAPI. Le nombre de points d'API n'a pas bougé. Leur contenu, oui : {g.get('champ_ajoute', 0)} champs ajoutés, {g.get('champ_retire', 0)} retirés, {g.get('forme_ajoutee', 0)} formes de données en plus.</p>
<details><summary>Les {len(evolution['themes'])} raisons, en une ligne</summary><ul class="puces">{themes}</ul></details>
<p><a class="bouton" href="evolution.html">Lire chaque changement, et pourquoi</a></p>
<p>Les deux contrats : <a href="../{V1}/koprogo.openapi.json">version 1</a>, commit <code>{evolution['avant']['commit']}</code>, et <a href="koprogo.openapi.json">version 2</a>, commit <code>{evolution['apres']['commit']}</code>.</p></section></main>""", "../vitrine.css")


def fiche(contrat):
    return f"""<article class="version"><h2>Version 2</h2><p><b>{DATE}</b>, à la fin de la conception. Tous les écrans de la première version sont là, avec les règles relues par l'architecture et la sécurité. Rien n'est programmé.</p>
<p><a class="bouton" href="{V2}/index.html">Voir les films et essayer</a></p>
<p><a href="{V2}/difference.html">Ce qui a changé depuis la version 1</a></p>
<h3>Ce qui peut encore changer</h3><ul class="puces">{''.join(f'<li>{e(x)}</li>' for x in PEUT_CHANGER)}</ul>
<p class="doux">Contrat au commit <code>{contrat}</code>. <a href="{V2}/evolution.html">Ce qui a changé dans le contrat</a></p></article>
"""


def accueil(texte, contrat):
    """Pose la fiche en tête des versions et mène le bouton du haut à la version 2. Rejouable ; le reste de la page ne bouge pas."""
    texte = re.sub(r'<article class="version"><h2>Version 2</h2>.*?</article>\n', "", texte, flags=re.S)
    texte = re.sub(r'\n<article class="version vide">.*?</article>', "", texte, flags=re.S)
    tete = "<h2>Les versions</h2>"
    if texte.count(tete) != 1:
        sys.exit("page d'accueil : « Les versions » introuvable")
    texte = texte.replace(tete, tete + fiche(contrat))
    return re.sub(r'(<a class="bouton clair" href=")[^"]*(">)', rf"\g<1>{V2}/index.html\g<2>", texte, count=1)


def main():
    site, vitrine, couverture = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].split("/")
    ici = vitrine / V2
    lire = lambda d: {f["n"]: f for f in (json.loads(x.read_text(encoding="utf-8")) for x in (vitrine / d / "films").glob("*.json"))}
    films, avant = lire(V2), lire(V1)
    if sorted(films) != list(range(1, 13)) or sorted(avant) != list(range(1, 13)):
        sys.exit(f"films présents : {sorted(films)}, version 1 : {sorted(avant)}")
    scenes = "".join((ICI / f"source/scenes{i}.js").read_text(encoding="utf-8") for i in range(1, 6))
    ordre = {int(n): l.split() for n, l in re.findall(r'^  (\d+): "([^"]+)",$', scenes, re.M)}
    ecrans = len({x["id"] for x in json.loads((ICI / "joue.json").read_text(encoding="utf-8"))["scenes"]})
    if sorted(ordre) != list(range(1, 13)) or couverture[0] != couverture[1]:
        sys.exit("parcours ou couverture incomplets")
    shutil.rmtree(ici / "maquette", ignore_errors=True)
    shutil.copytree(site, ici / "maquette")
    contrat = RACINE / "openapi/koprogo.openapi.json"
    shutil.copyfile(contrat, ici / contrat.name)
    subprocess.run([sys.executable, "-B", ICI.parent / "evolution.py", vitrine / V1 / contrat.name, contrat, ICI.parent / "evolution-v2.json", ici], check=True)
    evolution = json.loads((ici / "evolution.json").read_text(encoding="utf-8"))
    commit, liste = evolution["apres"]["commit"], [films[n] for n in sorted(films)]
    dessin = (ICI.parent / "facade.svg").read_text(encoding="utf-8")
    (ici / "index.html").write_text(page_films(liste, commit, ecrans, couverture, dessin), encoding="utf-8")
    (ici / "difference.html").write_text(page_difference(liste, avant, ordre, ecrans, evolution), encoding="utf-8")
    a = vitrine / "index.html"
    a.write_text(accueil(a.read_text(encoding="utf-8"), commit), encoding="utf-8")
    print(f"vitrine 2 écrite : 12 films, {sum(f['duree'] for f in liste)} s, {ecrans} écrans")


if __name__ == "__main__":
    main()
