"""Assemble la maquette v2 : le contrat, les situations contrôlées, source/.

    python3 -B construire.py <dossier de sortie>

Il faut jsonschema (voir harness/conception/requirements.txt). Refuse une situation qui sort du schéma de sa route.
"""
import json
import re
import shutil
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from situations import CONTRAT, ICI, LUE, OPS, RACINE, SITUATIONS, droits


def ecarts():
    for nom, (op, statut, valeur) in SITUATIONS.items():
        reponse = OPS[op][2]["responses"].get(statut)
        if not reponse:
            yield f"{nom} : {op} ne rend jamais {statut}"
            continue
        schema = {**next(iter(reponse["content"].values()))["schema"], "components": CONTRAT["components"]}
        for e in Draft202012Validator(schema).iter_errors(valeur):
            yield f"{nom} ({op} {statut}) : {'/'.join(map(str, e.path))} {e.message[:160]}"
    # Le contrat montre les droits de Nadia : la matrice doit en donner autant.
    if set(droits("copro")) != set(LUE["droits"]):
        yield f"droits de copropriétaire : matrice et contrat diffèrent, {sorted(set(droits('copro')) ^ set(LUE['droits']))}"
    texte = "\n".join(f.read_text(encoding="utf-8") for f in (ICI / "source").glob("scenes*.js"))
    ids = re.findall(r'^\s*\{ id: "([^"]+)"', texte, re.M)
    yield from (f"{n} : deux scènes portent ce nom" for n in sorted({x for x in ids if ids.count(x) > 1}))
    cites = set(re.findall(r'"@(\w+)"', texte))
    yield from (f"{n} : cité par une scène, absent" for n in sorted(cites - set(SITUATIONS)))
    yield from (f"{n} : jamais cité par une scène" for n in sorted(set(SITUATIONS) - cites))


def exemples(reponse):
    if "$ref" in reponse:
        reponse = CONTRAT["components"]["responses"][reponse["$ref"].split("/")[-1]]
    for contenu in reponse.get("content", {}).values():
        if "examples" in contenu:
            return {n: {"dit": e.get("summary", n), "corps": e["value"]} for n, e in contenu["examples"].items()}
        if "example" in contenu:
            return {"exemple": {"dit": "", "corps": contenu["example"]}}
    return {"exemple": {"dit": "", "corps": None}}


def main():
    sortie = Path(sys.argv[1])
    if faux := list(ecarts()):
        sys.exit("refusé :\n  - " + "\n  - ".join(faux))
    sortie.mkdir(parents=True, exist_ok=True)
    contrat = {i: {"verbe": v, "chemin": c, "resume": o.get("summary", ""), "reponses": {s: exemples(r) for s, r in o["responses"].items()}}
               for i, (v, c, o) in OPS.items()}
    donnees = {"contrat": contrat, "situations": {n: {"op": o, "statut": s, "corps": v} for n, (o, s, v) in SITUATIONS.items()}}
    donnees["facade"] = (ICI.parent / "facade.svg").read_text(encoding="utf-8")
    conception = RACINE / "docs/conception"
    noms = {p["numero"]: p["nom"] for p in json.loads((conception / "parcours.json").read_text(encoding="utf-8"))["parcours"]}
    stories = {m[1]: m[2] for f in sorted((conception / "stories").glob("[0-9]*.md")) for m in re.finditer(r"^### (\d+\.\d+) : (.+)$", f.read_text(encoding="utf-8"), re.M)}
    (sortie / "donnees.js").write_text("const DONNEES = " + json.dumps(donnees, ensure_ascii=False, separators=(",", ":")) + f";\nconst PARCOURS = {json.dumps(noms, ensure_ascii=False)};\nconst STORIES = {json.dumps(stories, ensure_ascii=False)};\n", encoding="utf-8")
    for f in sorted((ICI / "source").iterdir()):
        shutil.copyfile(f, sortie / ("index.html" if f.name == "page.html" else f.name))
    print(f"{len(SITUATIONS)} situations conformes au contrat, {len(OPS)} opérations")


if __name__ == "__main__":
    main()
