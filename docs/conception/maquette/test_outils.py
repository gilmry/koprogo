"""Les outils de la vitrine, sur de petits cas plantés. python -m unittest test_outils (sans dépendance)."""
import copy
import json
import unittest
from collections import Counter

from couverture import couvrir
from evolution import RIEN, comparer, expliquer

CORPS = lambda s: {"content": {"application/json": {"schema": s}}}
AVANT = {"paths": {
    "/api/v1/lots": {"get": {"operationId": "lireLots", "summary": "Lire les lots", "parameters": [{"name": "Titre-Id", "in": "header", "required": True, "schema": {"type": "string"}}],
                             "responses": {"200": CORPS({"$ref": "#/components/schemas/Lot"})}}},
    "/api/v1/departs": {"post": {"operationId": "noter", "summary": "Noter un départ", "responses": {"201": {}}}},
    "/api/v1/vieux": {"get": {"operationId": "vieux", "summary": "Vieille lecture", "responses": {"200": {}}}}},
    "components": {"schemas": {"Lot": {"type": "object", "required": ["numero", "nature"], "properties": {
        "numero": {"type": "string"}, "nature": {"enum": ["garage", "cave"]}, "etage": {"type": "integer"},
        "piece": {"type": "string"}, "note": {"type": "string", "maxLength": 10}}}}}}


def apres():
    c = copy.deepcopy(AVANT)
    c["paths"]["/api/v1/presences"] = c["paths"].pop("/api/v1/departs")
    del c["paths"]["/api/v1/vieux"]
    c["paths"]["/api/v1/neuf"] = {"post": {"operationId": "neuf", "summary": "Nouvelle écriture", "responses": {"201": {}}}}
    c["paths"]["/api/v1/lots"]["get"]["parameters"][0]["required"] = False
    lot = c["components"]["schemas"]["Lot"]
    lot["required"] = ["numero", "etage"]
    p = lot["properties"]
    p["nature"]["enum"] = ["garage", "bureau"]
    p["fichier"] = p.pop("piece")
    p["note"]["maxLength"] = 20
    p["vente"] = {"type": "object", "properties": {"prix": {"type": "integer"}}}
    c["components"]["schemas"]["Vente"] = {"type": "object", "properties": {"a": {}, "b": {}}}
    return c


NOMS = {"operations": {"POST /departs": "POST /presences"}, "champs": {"Lot . piece": "fichier"}}


class Evolution(unittest.TestCase):
    def test_chaque_changement_plante_est_vu_une_fois(self):
        liste, totaux = comparer(AVANT, apres(), NOMS)
        vus = sorted((x["genre"], x["ou"], x.get("champ", "")) for x in liste)
        self.assertEqual(vus, sorted([
            ("operation_renommee", "POST /presences", ""), ("operation_retiree", "GET /vieux", ""), ("operation_ajoutee", "POST /neuf", ""),
            ("devenu_facultatif", "GET /lots, demande", "Titre-Id (header)"), ("devenu_facultatif", "Lot", "nature"), ("devenu_obligatoire", "Lot", "etage"),
            ("valeurs_changees", "Lot", "nature"), ("champ_renomme", "Lot", "fichier"), ("reglage_change", "Lot", "note"),
            ("champ_ajoute", "Lot", "vente"), ("forme_ajoutee", "Vente", "")]))
        self.assertEqual(totaux, {"operations_avant": 3, "operations_apres": 3})
        self.assertEqual(sum(Counter(x["genre"] for x in liste).values()), len(liste))

    def test_valeurs_ajoutees_et_retirees(self):
        x = next(x for x in comparer(AVANT, apres(), NOMS)[0] if x["genre"] == "valeurs_changees")
        self.assertEqual((x["ajoute"], x["retire"]), (["bureau"], ["cave"]))

    def test_sans_changement_rien(self):
        self.assertEqual(comparer(AVANT, copy.deepcopy(AVANT))[0], [])

    def test_non_declare_un_renommage_reste_un_ajout_et_un_retrait(self):
        g = Counter(x["genre"] for x in comparer(AVANT, apres())[0])
        self.assertEqual((g["operation_ajoutee"], g["operation_retiree"], g["operation_renommee"]), (2, 2, 0))

    def test_renommage_declare_a_tort_refuse(self):
        with self.assertRaises(SystemExit):
            comparer(AVANT, apres(), {"operations": {"POST /departs": "POST /absente"}})

    def test_sans_raison_se_dit(self):
        liste = expliquer(comparer(AVANT, apres(), NOMS)[0], [{"titre": "Les ventes", "source": "D4", "motifs": ["vente$", "^Vente$"]}])
        self.assertEqual(sorted(x["ou"] for x in liste if x["raison"] == "D4"), ["Lot", "Vente"])
        self.assertTrue(all(x["raison"] == RIEN and x["theme"] is None for x in liste if x["raison"] != "D4"))

    def test_un_theme_de_reglages_ne_prend_que_les_limites(self):
        liste = expliquer(comparer(AVANT, apres(), NOMS)[0], [{"titre": "Tailles", "source": "D1", "motifs": [], "reglages": ["maxLength"]}])
        self.assertEqual([(x["genre"], x["champ"]) for x in liste if x["raison"] == "D1"], [("reglage_change", "note")])
        with self.assertRaises(SystemExit):
            expliquer(comparer(AVANT, apres(), NOMS)[0], [{"titre": "Tailles", "source": "D1", "motifs": [], "reglages": ["pattern"]}])

    def test_un_theme_sans_effet_est_refuse(self):
        with self.assertRaises(SystemExit):
            expliquer(comparer(AVANT, apres(), NOMS)[0], [{"titre": "Rien", "source": "?", "motifs": ["zzz"]}])


class Couverture(unittest.TestCase):
    A = {"nom": "parcours 2", "methode": "GET", "chemin": "/lots", "route": "GET /lots", "statut": 200, "page": "lots", "role": "syndic"}

    def test_une_operation_sans_ecran_est_vue(self):
        lignes, sans, _ = couvrir(AVANT, [self.A], {"GET /lots": {"syndic": "oui", "copro": "oui", "admin": "non"}})
        self.assertEqual(sans, ["POST /departs", "GET /vieux"])
        self.assertEqual((lignes[0]["ecrans"], lignes[0]["parcours"], lignes[0]["titres_permis_non_joues"]), (["Lots"], [2], ["copro"]))

    def test_un_refus_ne_couvre_pas(self):
        self.assertIn("GET /lots", couvrir(AVANT, [{**self.A, "statut": 403}], {})[1])

    def test_un_appel_hors_contrat_est_vu(self):
        self.assertEqual(couvrir(AVANT, [{**self.A, "route": None, "chemin": "/faux"}], {})[2], ["GET /faux"])


if __name__ == "__main__":
    unittest.main()
