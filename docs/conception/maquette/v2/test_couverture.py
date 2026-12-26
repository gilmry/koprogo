"""Le contrôle de couverture rougit-il ? Une trace complète est vraie, puis on lui retire une chose à la fois.
python3 -B -m unittest test_couverture (sans navigateur ni dépendance)."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import couverture as c

SOURCES = c.lire()


def trace_complete():
    """Une scène par chose attendue, fabriquée depuis les sources : elle ne prouve rien de la maquette, seulement du contrôle."""
    tout, _ = c.attendu(SOURCES)
    page = {p["route"]: nom for nom, p in SOURCES["attendus"]["pages"].items()}
    scenes = []

    def scene(**plus):
        scenes.append({"id": f"s{len(scenes)}", "stories": [], "qui": "", "role": "", "page": "", "parcours": [], "branches": [],
                       "appels": [], "etats": [], "hors_droit": [], "defauts": []} | plus)
    for route in tout["points d'API"]:
        scene(appels=[{"route": route, "vu": True, "refus": None}])
    for texte in tout["refus"]:
        scene(appels=[{"route": "POST /x", "vu": True, "refus": texte}])
    for cle in tout["rôles et pages"]:
        scene(role=cle.split("/")[0], page=cle.split("/")[1])
    scene(etats=list(tout["états"]))
    for cle in tout["étapes des parcours"]:
        numero, qui, appel = cle.split("/", 2)
        scene(parcours=[int(numero)], qui=qui, appels=[{"route": appel, "vu": True, "refus": None}])
    scene(branches=list(tout["branches"]))
    for cle in tout["stories"]:
        story, route = cle.split(" ", 1)
        scene(stories=[story], page=page[route])
    return {"empreinte": c.empreinte(), "scenes": scenes}


class Couverture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trace = trace_complete()

    def mesure(self, trace):
        _, trous, ecarts = c.mesurer(SOURCES, trace)
        return trous, ecarts

    def sort(self, trace, *options):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "joue.json"
            if trace is not None:
                f.write_text(json.dumps(trace), encoding="utf-8")
            r = subprocess.run([sys.executable, "-B", str(c.ICI / "couverture.py"), "--trace", str(f), *options], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_complete_elle_est_verte(self):
        self.assertEqual(self.mesure(self.trace), ([], []))
        self.assertEqual(self.sort(self.trace)[0], 0)

    def test_le_contrat_compte_quatre_vingts_points(self):
        self.assertEqual(len(c.attendu(SOURCES)[0]["points d'API"]), 80)

    def test_chaque_chose_retiree_est_un_trou_nomme(self):
        for mesure, cles in c.attendu(SOURCES)[0].items():
            for cle, (lot, quoi) in cles.items():
                with self.subTest(mesure=mesure, cle=cle):
                    vus = c.vu(SOURCES, self.trace)
                    vus[mesure].discard(cle)
                    avant, c.vu = c.vu, lambda s, t: vus
                    try:
                        self.assertEqual(self.mesure(self.trace)[0], [(lot, mesure, quoi)])
                    finally:
                        c.vu = avant

    def test_les_reponses_rares_sont_reclamees(self):
        """La couverture ne distingue pas les exemples d'une réussite : ceux qui changent l'écran se réclament comme états."""
        etats = c.attendu(SOURCES)[0]["états"]
        for lot, etat in (("1", "titre_de_societe"), ("3", "titre_non_prepare"), ("5", "effacement_peut_etre_fait"), ("5", "fiche_effacee_refusee")):
            with self.subTest(etat=etat):
                self.assertEqual(etats.get(etat, ("absent",))[0], lot)

    def test_un_ecran_retire_fait_rougir(self):
        t = copy.deepcopy(self.trace)
        t["scenes"] = [s for s in t["scenes"] if not (s["role"] == "syndic" and s["page"] == "titres")]
        self.assertIn(("1", "rôles et pages", "syndic sur /acp/:id/titres"), self.mesure(t)[0])
        code, texte = self.sort(t, "--lot", "1")
        self.assertEqual(code, 1)
        self.assertIn("syndic sur /acp/:id/titres", texte)

    def test_une_reponse_recue_mais_pas_affichee_ne_compte_pas(self):
        t = copy.deepcopy(self.trace)
        for s in t["scenes"]:
            for a in s["appels"]:
                a["vu"] = a["vu"] and a["route"] != "GET /moi"
        self.assertIn("GET /moi", [quoi for _, m, quoi in self.mesure(t)[0] if m == "points d'API"])

    def test_ecarts(self):
        for champ, valeur, dit in (("etats", "inconnu", "inconnu"), ("branches", "9/inconnue", "9/inconnue"),
                                   ("hors_droit", "POST /acps", "ses droits"), ("defauts", "360 px, texte coupé", "texte coupé")):
            t = copy.deepcopy(self.trace)
            t["scenes"][0][champ] = [valeur]
            trous, ecarts = self.mesure(t)
            self.assertEqual((trous, len(ecarts)), ([], 1), champ)
            self.assertIn(dit, ecarts[0])

    def test_trace_perimee_ou_absente(self):
        code, texte = self.sort(self.trace | {"empreinte": "ancienne"})
        self.assertEqual(code, 1)
        self.assertIn("trace périmée", texte)
        code, texte = self.sort(None)
        self.assertEqual(code, 1)
        self.assertIn("aucune trace", texte)

    def test_un_lot_demande_n_attend_pas_les_autres(self):
        t = copy.deepcopy(self.trace)
        t["scenes"] = [s for s in t["scenes"] if not (s["role"] == "syndic" and s["page"] == "comptes")]
        code, texte = self.sort(t, "--lot", "1")
        self.assertEqual(code, 0)
        self.assertIn("syndic sur /acp/:id/comptes", texte)
        self.assertEqual(self.sort(t)[0], 1)


if __name__ == "__main__":
    unittest.main()
