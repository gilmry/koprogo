"""Un contrôle ne vaut que s'il rougit : chaque test plante un défaut."""

import copy
import os
import tempfile
import unittest
from pathlib import Path

import verifier as v

RACINE = Path(os.environ.get("RACINE", Path(__file__).resolve().parents[2]))


class Conception(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.api_, cls.modele, cls.prd, _ = v.lire(RACINE)
        cls.archi, cls.stories = v.lire_stories(RACINE)

    def setUp(self):
        self.api = copy.deepcopy(self.api_)

    def vu(self, ecarts, texte):
        self.assertTrue(any(texte in e for e in ecarts), f"« {texte} » non vu : {ecarts[:5]}")

    def une_operation_avec_demande(self):
        return next(
            op
            for _, op in v.operations(self.api)
            if "application/json" in op.get("requestBody", {}).get("content", {})
        )

    def test_contrat_invalide(self):
        self.api["paths"]["/casse"] = {"get": {"responses": 12}}
        self.vu(v.verifier_openapi(self.api), "illisible")

    def test_reference_inconnue(self):
        op = self.une_operation_avec_demande()
        op["requestBody"]["content"]["application/json"]["schema"] = {
            "$ref": "#/components/schemas/Inconnu"
        }
        self.vu(v.verifier_openapi(self.api), "Inconnu")

    def test_plafond(self):
        chemin, noeud = next(iter(self.api["paths"].items()))
        self.api["paths"][chemin + "/de-trop"] = copy.deepcopy(noeud)
        self.vu(v.verifier_contrat(self.api), "plafond 80")

    def test_exemple_non_conforme(self):
        op = self.une_operation_avec_demande()
        op["requestBody"]["content"]["application/json"]["example"] = {"champ_inconnu": 1}
        self.vu(v.verifier_contrat(self.api), "non conforme")

    def test_exemple_absent(self):
        del self.une_operation_avec_demande()["requestBody"]["content"]["application/json"][
            "example"
        ]
        self.vu(v.verifier_contrat(self.api), "pas d'exemple")

    def test_champ_inconnu_accepte(self):
        nom, schema = next(
            (n, s)
            for n, s in self.api["components"]["schemas"].items()
            if s.get("type") == "object"
        )
        schema.pop("additionalProperties")
        self.vu(v.verifier_contrat(self.api), f"schéma {nom}")

    def test_organisation_bannie(self):
        self.api["info"]["description"] += " Organisation."
        self.vu(v.verifier_contrat(self.api), "banni")

    def trace(self, modele=None, prd=None):
        return v.verifier_tracabilite(modele or self.modele, prd or self.prd, self.api)

    def test_regle_sans_exigence(self):
        self.vu(self.trace(modele=self.modele + "\n- **T99.** Règle neuve.\n"), "T99 sans exigence")

    def test_regle_retiree_du_modele(self):
        self.vu(
            self.trace(modele=self.modele.replace("- **T1.**", "- T1.")),
            "T1 citée mais absente",
        )

    def test_classe_de_test_absente(self):
        self.vu(self.trace(prd=self.prd.replace("`@security`", "", 1)), "@security")

    def test_exigence_sans_route(self):
        for _, op in v.operations(self.api):
            op["x-exigences"] = [x for x in op["x-exigences"] if x != "FR-001"]
        self.vu(self.trace(), "FR-001 sans point d'API")

    def test_format_change(self):
        self.vu(self.trace(modele="rien"), "format a changé")

    def decoupage(self, avant="", apres="", stories=None):
        if avant:
            self.assertIn(avant, self.stories, "le défaut à planter n'existe plus")
        texte = stories if stories is not None else self.stories.replace(avant, apres, 1)
        return v.verifier_stories(texte, self.prd, self.archi, self.api)

    def test_stories_illisibles(self):
        self.vu(self.decoupage(stories="rien"), "format a changé")

    def test_story_sans_classe(self):
        self.vu(self.decoupage("`@edge`", "edge"), "0.1 : @edge attendu une fois")

    def test_story_sans_champ(self):
        self.vu(self.decoupage("- **Critère** :", "- Critère :"), "0.1 : Critère absent")

    def test_exigence_sans_story(self):
        self.vu(self.decoupage(stories=self.stories.replace("FR-044", "")), "FR-044 sans story")

    def test_exigence_inventee(self):
        self.vu(self.decoupage("FR-044", "FR-099"), "FR-099 inconnue")

    def test_risque_sans_story(self):
        self.vu(self.decoupage(stories=self.stories.replace("SEC-013", "")), "SEC-013 sans story")

    def test_route_sans_story(self):
        self.vu(self.decoupage("`POST /session`, ", ""), "POST /session sans story")

    def test_route_en_double(self):
        self.vu(
            self.decoupage("`POST /personnes`", "`POST /session`"), "POST /session créée deux fois"
        )

    def test_route_inventee(self):
        self.vu(self.decoupage("`GET /moi`", "`GET /toi`"), "GET /toi absente du contrat")

    def test_route_sans_exigence_commune(self):
        self.vu(
            self.decoupage("- **Exigences** : FR-001, SEC-012\n", "- **Exigences** : FR-044\n"),
            "POST /acps ne sert aucune exigence de la story",
        )

    def test_numero_en_double(self):
        self.vu(self.decoupage("### 0.2 :", "### 0.1 :"), "0.1 écrite deux fois")

    def test_prerequis_inconnu(self):
        self.vu(self.decoupage("- **Après** : 0.1\n", "- **Après** : 9.9\n"), "9.9 inconnu")

    def test_prerequis_en_boucle(self):
        self.vu(self.decoupage("- **Après** : rien\n", "- **Après** : 6.7\n"), "boucle")

    def test_prerequis_d_un_increment_suivant(self):
        self.vu(
            self.decoupage("- **Après** : 0.2, 0.6\n", "- **Après** : 0.2, 4.1\n"),
            "1.1 attend 4.1, d'un incrément suivant",
        )

    def matrice(self, avant="", apres=""):
        texte = (RACINE / "docs/conception/matrice-des-roles.md").read_text(encoding="utf-8")
        self.assertIn(avant, texte, "le défaut à planter n'existe plus")
        return v.verifier_matrice(texte.replace(avant, apres, 1), self.api)

    def test_matrice_sans_route(self):
        self.vu(self.matrice("`GET /acps/{acp}/lots`", "lots"), "GET /acps/{acp}/lots absente")

    def test_matrice_route_en_double(self):
        self.vu(self.matrice("`POST /personnes`", "`GET /personnes`"), "GET /personnes écrite 2")

    def test_matrice_route_inventee(self):
        self.vu(self.matrice("`GET /moi`", "`GET /toi`"), "GET /toi absente du contrat")

    def en_tetes(self, route):
        return self.api["paths"]["/api/v1" + route.split()[1]][route.split()[0].lower()][
            "parameters"
        ]

    def test_titre_exige_de_l_administratrice(self):
        for p in self.en_tetes("POST /acps/{acp}/titres"):
            if "TitreId" in p.get("$ref", ""):
                p["$ref"] = "#/components/parameters/TitreId"
        self.vu(self.matrice(), "POST /acps/{acp}/titres : titre exigé, mais")

    def test_titre_non_exige_d_un_syndic(self):
        for p in self.en_tetes("POST /acps/{acp}/budgets"):
            if "TitreId" in p.get("$ref", ""):
                p["$ref"] = "#/components/parameters/TitreIdFacultatif"
        self.vu(self.matrice(), "POST /acps/{acp}/budgets : titre facultatif, mais")

    def test_matrice_case_vide(self):
        self.vu(self.matrice("| soi | non |", "| soi |  |"), "case illisible")

    def test_matrice_case_en_moins(self):
        self.vu(self.matrice("| soi | non |", "| soi |"), "8 cases attendues")

    def test_liens(self):
        with tempfile.TemporaryDirectory() as d:
            racine = Path(d).resolve()
            (racine / "b.md").write_text("# Été : l'ACP\n", encoding="utf-8")
            a = racine / "a.md"
            a.write_text("[ok](b.md#été--lacp) [non](c.md) [non](b.md#rien)", encoding="utf-8")
            ecarts = v.verifier_liens(racine, [a])
        self.vu(ecarts, "lien cassé, a.md : c.md")
        self.vu(ecarts, "ancre inconnue, a.md : b.md#rien")
        self.assertEqual(len(ecarts), 2)


if __name__ == "__main__":
    unittest.main()
