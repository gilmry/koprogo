"""Quelle opération du contrat, sur quel écran, dans quel parcours, sous quel titre.

    python couverture.py <journal.json> <dossier de la version>

Le journal vient de derouler.js : ce sont les appels vraiment faits, pas une liste écrite à la main.
Échoue si une opération du contrat n'a jamais réussi depuis un écran. Écrit couverture.json.
"""
import json
import re
import sys
from pathlib import Path

PREFIXE = "/api/v1"
PAGES = {"accueil": "Accueil", "administration": "Administration", "menu": "Tous les parcours", "activation": "Choisir un mot de passe", "assemblee": "Une assemblée",
         "assemblees": "Assemblées", "comptes": "Comptes", "connexion": "Se connecter", "registre": "Décisions",
         "introuvable": "Page introuvable", "dossier": "Dossier", "entree": "Ouverture de l'étape", "fin": "Fin du parcours", "lien": "Le lien du notaire",
         "lots": "Lots", "ma-part": "Ma part", "moi": "Mon compte", "plus": "Plus", "titres": "Qui peut agir", "vente": "Une vente"}


def operations(contrat):
    return {f"{v.upper()} {c.removeprefix(PREFIXE)}": o for c, vs in contrat["paths"].items()
            for v, o in vs.items() if v in ("get", "post", "put", "patch", "delete")}


def couvrir(contrat, journal, droits):
    """Une ligne par opération du contrat. « ou » dit où elle a réussi ; « refus », où elle a été refusée à l'écran."""
    lignes = {r: {"operation": r, "nom": o["operationId"], "resume": o.get("summary", ""), "ecrans": set(), "parcours": set(),
                  "visites": set(), "titres": set(), "refus": set()} for r, o in operations(contrat).items()}
    inconnues = sorted({f"{a['methode']} {a['chemin']}" for a in journal if a["route"] not in lignes})
    for a in journal:
        x = lignes.get(a["route"])
        if not x:
            continue
        genre, _, nom = a["nom"].partition(" ")
        if a["statut"] >= 300:
            x["refus"].add(str(a["statut"]))
            continue
        x["ecrans"].add(PAGES.get(a["page"], a["page"]))
        x["parcours" if genre == "parcours" else "visites"].add(int(nom) if genre == "parcours" else nom)
        if a.get("role"):
            x["titres"].add(a["role"])
    for r, x in lignes.items():
        permis = {k for k, mot in droits.get(r, {}).items() if mot in ("oui", "soi")}
        x["titres_permis_non_joues"] = permis - {COURTS.get(t, t) for t in x["titres"]}
    rendu = [{k: sorted(v) if isinstance(v, set) else v for k, v in x.items()} for x in lignes.values()]
    return rendu, [x["operation"] for x in rendu if not x["ecrans"]], inconnues


# Le nom d'un titre dans le contrat, vers sa colonne dans la matrice des rôles.
COURTS = {"coproprietaire": "copro", "membre_conseil": "conseil", "commissaire_aux_comptes": "commissaire",
          "syndic_provisoire": "syndic", "comptable_externe": "comptable"}


def main():
    version = Path(sys.argv[2])
    contrat = json.loads((version / "koprogo.openapi.json").read_text(encoding="utf-8"))
    droits = json.loads((version / "maquette/situations.json").read_text(encoding="utf-8"))["droits"]
    lignes, sans, inconnues = couvrir(contrat, json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), droits)
    hors = [x["operation"] for x in lignes if not x["parcours"]]
    if sans or inconnues:
        sys.exit("couverture incomplète :\n  - " + "\n  - ".join([f"{r} : aucun écran" for r in sans] + [f"{r} : hors contrat" for r in inconnues]))
    (version / "couverture.json").write_text(json.dumps({"contrat": contrat["info"]["version"], "operations": len(lignes),
        "avec_ecran": len(lignes) - len(sans), "dans_un_parcours": len(lignes) - len(hors), "lignes": lignes}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    reste = [f"{x['operation']} ({', '.join(x['titres_permis_non_joues'])})" for x in lignes if x["titres_permis_non_joues"]]
    print(f"{len(lignes)} opérations, {len(lignes) - len(hors)} dans un parcours. Hors parcours : {hors or 'aucune'}")
    print(f"{len(reste)} opérations permises à un titre qui ne les a pas jouées :\n  " + "\n  ".join(reste))


if __name__ == "__main__":
    main()
