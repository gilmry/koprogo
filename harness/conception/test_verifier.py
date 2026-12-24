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
