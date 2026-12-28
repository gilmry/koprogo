"""Un contrôle ne vaut que s'il rougit : chaque test plante un défaut."""

import copy
import os
import re
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

import verifier as v

RACINE = Path(os.environ.get("RACINE", Path(__file__).resolve().parents[2]))


class Conception(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.api_, cls.modele, cls.prd, _ = v.lire(RACINE)
        cls.archi, cls.readme, cls.stories = v.lire_stories(RACINE)
        cls.parcours_, cls.matrice_ = v.lire_parcours(RACINE)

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

    def test_limite_de_demandes_absente(self):
        # SEC-017 : une route connectée ajoutée sans limite passerait inaperçue. Chacune à son tour.
        connectees = [(ou, op) for ou, op in v.operations(self.api) if op.get("security") != []]
        self.assertGreater(len(connectees), 60)
        for ou, op in connectees:
            retiree = op["responses"].pop("429")
            self.vu(v.verifier_contrat(self.api), f"{ou} : pas de réponse 429")
            op["responses"]["429"] = retiree
        self.assertEqual(v.verifier_contrat(self.api), [])

    def test_limite_de_demandes_d_une_route_publique(self):
        del self.api["paths"]["/api/v1/session"]["post"]["responses"]["429"]
        self.vu(v.verifier_contrat(self.api), "POST /api/v1/session : pas de réponse 429")

    def test_limite_de_demandes_d_un_autre_genre(self):
        # Trop d'essais de code n'est pas trop de demandes : la route connectée garde les deux.
        reponse = self.api["paths"]["/api/v1/moi/second-facteur"]["post"]["responses"]["429"]
        reponse["content"]["application/json"]["examples"].pop("demandes")
        self.vu(v.verifier_contrat(self.api), "second-facteur : 429 sans « trop_de_demandes »")

    def test_limite_de_demandes_sans_attente(self):
        del self.api["components"]["responses"]["TropDeDemandes"]["headers"]
        self.vu(v.verifier_contrat(self.api), "429 sans « Retry-After »")

    def test_reponse_partagee_non_conforme(self):
        partagee = self.api["components"]["responses"]["TropDeDemandes"]
        partagee["content"]["application/json"]["examples"]["acp"]["value"]["champ_inconnu"] = 1
        self.vu(v.verifier_contrat(self.api), "réponse TropDeDemandes : exemple non conforme")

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

    def test_exigence_sans_critere(self):
        bloc = next(b for b in re.split(r"(?=^#### )", self.prd, flags=re.M) if "FR-050" in b[:11])
        vide = re.sub(r"(- \*\*Critères\*\* :).*?(?=^- \*\*Tests)", r"\1\n", bloc, flags=re.M | re.S)
        self.assertNotEqual(vide, bloc)
        self.vu(self.trace(prd=self.prd.replace(bloc, vide)), "FR-050 : aucun critère")

    def test_exigence_declaree_sans_route(self):
        self.assertEqual(set(v.SANS_ROUTE), {"FR-050"}, "une exception de plus demande un ADR")
        with self.subTest("ses quatre classes restent exigées"):
            debut = self.prd.index("#### FR-050")
            prd = self.prd[:debut] + self.prd[debut:].replace("`@edge`", "edge", 1)
            self.vu(self.trace(prd=prd), "FR-050 : @edge attendu une fois")
        with self.subTest("absente du PRD"):
            prd = self.prd.replace("#### FR-050", "#### FR-051")
            self.vu(self.trace(prd=prd), "FR-050 déclarée sans route, absente du PRD")
            self.vu(self.trace(prd=prd), "FR-051 sans point d'API")
        with self.subTest("servie quand même"):
            next(op for _, op in v.operations(self.api))["x-exigences"].append("FR-050")
            self.vu(self.trace(), "FR-050 déclarée sans route, mais servie")

    # --- stories : le défaut se plante d'après la structure, jamais d'après une phrase

    def lues(self):
        """Numéro -> texte de chaque story."""
        morceaux = re.split(r"^### (\d+\.\d+) : ", self.stories, flags=re.M)
        return dict(zip(morceaux[1::2], morceaux[2::2]))

    def champ(self, n, nom):
        ligne = re.search(rf"^- \*\*{nom}\*\* ?:.*(?:\n  (?!- ).*)*", self.lues()[n], re.M)
        return ligne[0] if ligne else ""

    def une_story(self, choix):
        return next(n for n, bloc in self.lues().items() if choix(n, bloc))

    def decoupage(self, n=None, avant="", apres="", readme=None):
        """Change `avant` en `apres` dans la story `n`, et rend les écarts."""
        texte = self.stories
        if n:
            bloc = self.lues()[n]
            self.assertIn(avant, bloc, "le défaut à planter n'existe plus")
            texte = texte.replace(f"### {n} : {bloc}", f"### {n} : {bloc.replace(avant, apres, 1)}")
            self.assertNotEqual(texte, self.stories)
        return v.verifier_stories(texte, readme or self.readme, self.prd, self.archi, self.api)

    def route_de(self, n):
        champ = self.champ(n, "Points d'API")
        return [] if ": aucun" in champ else re.findall(r"`([A-Z]+ /[^`]*)`", champ)

    def test_stories_illisibles(self):
        ecarts = v.verifier_stories("rien", self.readme, self.prd, self.archi, self.api)
        self.vu(ecarts, "format a changé")

    def test_story_sans_classe(self):
        for n in self.lues():
            self.vu(self.decoupage(n, "  - `@edge` :", "  - edge :"), f"{n} : @edge attendu une fois")

    def test_story_sans_champ(self):
        n = next(iter(self.lues()))
        self.vu(self.decoupage(n, "- **Critère** :", "- Critère :"), f"{n} : Critère absent")

    def test_exigence_sans_story(self):
        self.stories = self.stories.replace("FR-044", "")
        self.vu(self.decoupage(), "FR-044 sans story")

    def test_exigence_sans_route_sans_story(self):
        self.stories = self.stories.replace("FR-050", "")
        self.vu(self.decoupage(), "FR-050 sans story")

    def test_exigence_inventee(self):
        n = self.une_story(lambda n, _: "FR-" in self.champ(n, "Exigences"))
        avant = self.champ(n, "Exigences")
        self.vu(self.decoupage(n, avant, avant + ", FR-099"), "FR-099 inconnue")

    def test_risque_sans_story(self):
        self.stories = self.stories.replace("SEC-013", "")
        self.vu(self.decoupage(), "SEC-013 sans story")

    def test_route_sans_story(self):
        n = self.une_story(lambda n, _: self.route_de(n))
        route = self.route_de(n)[0]
        self.vu(self.decoupage(n, f"`{route}`", ""), f"{route} sans story")

    def test_route_en_double(self):
        n, autre = [n for n in self.lues() if self.route_de(n)][:2]
        prise, route = self.route_de(n)[0], self.route_de(autre)[0]
        self.vu(self.decoupage(autre, f"`{route}`", f"`{prise}`"), f"{prise} créée deux fois")

    def test_route_inventee(self):
        n = self.une_story(lambda n, _: self.route_de(n))
        ecarts = self.decoupage(n, f"`{self.route_de(n)[0]}`", "`GET /toi`")
        self.vu(ecarts, "GET /toi absente du contrat")

    def test_route_sans_exigence_commune(self):
        n = self.une_story(lambda n, _: self.route_de(n))
        ecarts = self.decoupage(n, self.champ(n, "Exigences"), "- **Exigences** : FR-044")
        self.vu(ecarts, f"{self.route_de(n)[0]} ne sert aucune exigence de la story")

    def test_numero_en_double(self):
        premier, second = list(self.lues())[:2]
        self.stories = self.stories.replace(f"### {second} :", f"### {premier} :")
        self.vu(self.decoupage(), f"{premier} écrite deux fois")

    def attend(self, n, avant):
        """La story `n` attend désormais `avant`, et rien d'autre."""
        return self.decoupage(n, self.champ(n, "Après"), f"- **Après** : {avant}")

    def test_prerequis_inconnu(self):
        self.vu(self.attend(list(self.lues())[1], "9.9"), "9.9 inconnu")

    def test_prerequis_en_boucle(self):
        # La première attend la dernière de l'ordre, qui remonte jusqu'à elle.
        n = next(n for n, _ in self.lues().items() if re.search(r": rien", self.champ(n, "Après")))
        self.vu(self.attend(n, n), "boucle")

    def test_prerequis_d_un_increment_suivant(self):
        tot = self.une_story(lambda n, _: n[0] == "1")
        tard = self.une_story(lambda n, _: n[0] == "4")
        self.vu(self.attend(tot, tard), f"{tot} attend {tard}, d'un incrément suivant")

    def test_story_sans_defaut_a_remettre(self):
        for n, bloc in self.lues().items():
            defaut = re.search(r"[Dd]éfauts?\s+à\s+remettre\s*:", bloc)
            self.assertTrue(defaut, n)
            ecarts = self.decoupage(n, defaut[0], "Et")
            self.vu(ecarts, f"{n} : @security sans défaut à remettre")

    def test_story_defaut_a_remettre_vide(self):
        n, bloc = next(iter(self.lues().items()))
        ligne = re.search(r"  - `@security` : .*(?:\n    .*)*", bloc)[0]
        vide = "  - `@security` : refusé. Défaut à remettre :"
        self.vu(self.decoupage(n, ligne, vide), f"{n} : @security sans défaut à remettre")

    def test_ordre_de_travail(self):
        ordre = v.lire_ordre(self.readme)
        n = next(n for n in ordre if self.champ(n, "Après").count("."))
        avant = re.search(r"\d+\.\d+", self.champ(n, "Après"))[0]
        debut = self.readme.index("| Incrément | Ordre |")
        table = self.readme[debut:]

        def range_(change):
            return self.decoupage(readme=self.readme[:debut] + change(table))

        def echange(texte):
            noms = {n: avant, avant: n}
            return re.sub(r"\b\d+\.\d+\b", lambda m: noms.get(m[0], m[0]), texte)

        self.vu(range_(echange), f"{n} passe avant {avant}, qu'elle attend")
        sans = rf"(?<![\d.]){re.escape(n)}(?![\d.])"
        self.vu(range_(lambda x: re.sub(sans, "", x, count=1)), f"{n} absente de l'ordre")
        self.vu(range_(lambda x: re.sub(sans, f"{n}, 9.9", x, count=1)), "9.9 dans l'ordre")
        self.vu(range_(lambda x: re.sub(sans, f"{n}, {n}", x, count=1)), f"{n} deux fois")
        self.vu(self.decoupage(readme="rien"), "absente de l'ordre")

    # --- contrat : bornes, champs obligatoires, coordonnées

    def test_bornes_de_ce_qui_s_envoie(self):
        """Chaque borne retirée se voit : aucune n'est tenue par hasard."""
        self.assertEqual(list(v.sans_borne(self.api)), [])
        bornes = 0
        for nom, schema in self.api["components"]["schemas"].items():
            for champ, s in schema.get("properties", {}).items():
                for borne in ("maxLength", "maxItems", "maximum"):
                    if borne not in s:
                        continue
                    valeur = s.pop(borne)
                    vus = list(v.sans_borne(self.api))
                    s[borne] = valeur
                    # Une borne sur ce que le serveur rend seulement ne compte pas ici.
                    if vus:
                        bornes += 1
                        self.assertIn(f"{nom}.{champ}", vus[0])
        self.assertGreater(bornes, 100)

    def test_borne_retiree_du_contrat(self):
        champ = self.api["components"]["schemas"]["ChargeDemande"]["properties"]["libelle"]
        del champ["maxLength"]
        self.vu(v.verifier_contrat(self.api), "ChargeDemande.libelle : texte sans longueur")

    def test_motif_ouvert(self):
        champ = self.api["components"]["schemas"]["SecondFacteurDemande"]["properties"]["code"]
        champ["pattern"] = "^[0-9]+$"
        self.vu(v.verifier_contrat(self.api), "SecondFacteurDemande.code : texte sans longueur")

    def test_champ_de_calcul_facultatif(self):
        for nom, champs in v.OBLIGATOIRES.items():
            for champ in champs:
                requis = self.api["components"]["schemas"][nom]["required"]
                requis.remove(champ)
                vu = f"schéma {nom} : {champ} doit être obligatoire"
                self.vu(v.verifier_contrat(self.api), vu)
                requis.append(champ)

    def test_coordonnees_d_un_acquereur(self):
        schemas = self.api["components"]["schemas"]
        with self.subTest("rendues dans la vente"):
            schemas["Acquereur"]["properties"]["courriel"] = {"type": "string"}
            ecarts = v.verifier_contrat(self.api)
            self.vu(ecarts, "GET /acps/{acp}/ventes/{vente}.acquereurs.courriel : coordonnées")
            del schemas["Acquereur"]["properties"]["courriel"]
        with self.subTest("montrées à tous dans la vente du lot"):
            champ = schemas["VenteDuLot"]["properties"]["a_inscrire"]
            champ["description"] = champ["description"].replace("à la seule administratrice", "à tous")
            self.vu(v.verifier_contrat(self.api), "GET /acps/{acp}/lots.elements.vente.a_inscrire")

    def test_coordonnees_exceptions_vivantes(self):
        self.assertEqual(set(v.coordonnees_montrees(self.api)), v.COORDONNEES)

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

    def case(self, route, colonne, mot):
        """Met `mot` dans une case de la matrice."""
        ligne = next(x for x in self.matrice_.splitlines() if f"`{route}`" in x)
        cases = ligne.split("|")
        cases[3 + v.COLONNES.index(colonne)] = f" {mot} "
        return v.verifier_matrice(self.matrice_.replace(ligne, "|".join(cases)), self.api)

    def test_matrice_lecture_des_autres(self):
        for route in ("GET /acps/{acp}/appels", "GET /acps/{acp}/ma-part"):
            self.vu(self.case(route, "copro", "oui"), f"{route} : un copropriétaire ne lit que")
        route = "GET /acps/{acp}/ventes/{vente}"
        self.vu(self.case(route, "copro", "partiel"), f"{route} : un copropriétaire ne lit que")

    def test_matrice_commissaire_qui_ecrit(self):
        route = "POST /acps/{acp}/ventes/{vente}/lien"
        self.vu(self.case(route, "commissaire", "oui"), f"{route} : le commissaire n'écrit")

    def test_matrice_depannage_qui_ecrit(self):
        route = "POST /acps/{acp}/jugements"
        self.vu(self.case(route, "depannage", "oui"), f"{route} : un dépannage est en lecture")

    def test_matrice_droit_d_ecrire_change(self):
        # Une case d'écriture ne change pas seule : le droit est aussi dans le gate.
        titulaires = "POST /acps/{acp}/lots/{lot}/detentions"
        for colonne in ("copro", "conseil", "syndic", "comptable", "delegue"):
            with self.subTest(colonne=colonne):
                self.vu(self.case(titulaires, colonne, "oui"), f"{titulaires} : droit d'écrire")
        for route in ("POST /acps/{acp}/exercices/{exercice}/cloture", "POST /acps/{acp}/reprise"):
            self.vu(self.case(route, "comptable", "oui"), f"{route} : droit d'écrire")
        self.vu(self.case(titulaires, "admin", "partiel"), f"{titulaires} : droit d'écrire")
        vus = self.matrice("`POST /personnes` | l'administratrice", "`POST /personnes` | soi")
        self.vu(vus, "POST /personnes : droit d'écrire")

    def test_matrice_ecriture_sans_droit_dans_le_gate(self):
        route = "POST /acps/{acp}/ventes"
        with mock.patch.dict(v.ECRITURES):
            del v.ECRITURES[route]
            self.vu(self.matrice(), f"{route} : droit d'écrire inconnu du gate")

    def test_matrice_lecture_ouverte_ou_fermee(self):
        # Une lecture ne s'ouvre ni ne se ferme dans la matrice seule : c'est une décision du PO.
        for route, colonne, mot in (
            ("GET /acps/{acp}/decisions", "admin", "oui"),
            ("GET /acps/{acp}/charges", "admin", "partiel"),
            ("GET /acps/{acp}/assemblees", "comptable", "oui"),
            ("GET /acps/{acp}/pieces/{piece}", "copro", "oui"),
            ("GET /acps/{acp}/exercices/{exercice}", "commissaire", "non"),
        ):
            with self.subTest(route=route, colonne=colonne):
                self.vu(self.case(route, colonne, mot), f"{route} : droit de lire")
        vus = self.matrice("`GET /personnes` | l'administratrice", "`GET /personnes` | soi")
        self.vu(vus, "GET /personnes : droit de lire")

    def test_matrice_lecture_sans_droit_dans_le_gate(self):
        route = "GET /acps/{acp}/ventes/{vente}"
        with mock.patch.dict(v.LECTURES):
            del v.LECTURES[route]
            self.vu(self.matrice(), f"{route} : droit de lire inconnu du gate")

    def test_matrice_qui_poste(self):
        self.vu(
            self.matrice("| `adresse_modifiee` | l'administratrice |", "| `adresse_modifiee` | le syndic |"),
            "« adresse_modifiee » se poste autrement",
        )
        self.vu(
            self.matrice("| `acces_ferme` | l'exploitant |", "| `acces_ferme` | le syndic |"),
            "« acces_ferme » se poste autrement",
        )
        self.vu(self.matrice("| l'adresse vérifiée |", "| l'ancienne |"), "se poste autrement")
        self.vu(self.matrice("| Annonce | Qui la poste |", "| Avis | Qui |"), "qui poste : table absente")

    def test_traces_gardees_cinq_ans(self):
        self.assertEqual(v.verifier_conservation(self.archi), [])
        for table in ("gestes_du_serveur", "gestes_sur_les_fiches", "journal_des_gestes"):
            faux = self.archi.replace(f"| `{table}` | cinq ans |", f"| `{table}` | deux ans |")
            self.vu(v.verifier_conservation(faux), f"{table} : gardée « deux ans »")
            sans = self.archi.replace(f"| `{table}` | cinq ans |\n", "")
            self.vu(v.verifier_conservation(sans), f"{table} : gardée")

    def verrous(self, avant="", apres=""):
        self.assertIn(avant, self.archi)
        return v.verifier_verrous(self.archi.replace(avant, apres, 1), self.api)

    def test_verrous_de_chaque_route_qui_ecrit(self):
        self.assertEqual(self.verrous(), [])
        regles = "`POST /acps/{acp}/regles`"
        ligne = next(x for x in self.archi.splitlines(True) if x.startswith(f"| {regles} |"))
        self.vu(self.verrous(ligne), "/regles : écrit, mais absente de la table")
        self.vu(self.verrous(ligne, ligne * 2), "/regles : écrite deux fois")
        self.vu(self.verrous(ligne, ligne.replace("POST", "GET")), "/regles : inconnue du contrat")
        self.vu(self.verrous(ligne, ligne.replace("qui agit", "aucune")), "prendre la fiche de qui agit")
        self.vu(self.verrous(ligne, f"| {regles} | qui agit | la sienne | non |\n"), "et la raison")
        self.vu(self.verrous(ligne, f"| {regles} | qui agit | la sienne | non : sans objet |\n"), "prendre la fiche")
        self.vu(self.verrous(ligne, f"| {regles} | qui agit | | oui |\n"), "quatre cases remplies")
        self.vu(self.verrous("| Route | Fiches |", "| Route | Personnes |"), "verrous : table absente")

    def test_verrous_route_neuve_du_contrat(self):
        chemin = "/api/v1/acps/{acp}/regles"
        self.api["paths"]["/api/v1/acps/{acp}/neuve"] = {"post": self.api["paths"][chemin]["post"]}
        self.vu(v.verifier_verrous(self.archi, self.api), "/neuve : écrit, mais absente de la table")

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

    # --- parcours : un défaut planté par test, dans une copie du fichier

    def parcours(self, abime=None):
        doc = copy.deepcopy(self.parcours_)
        if abime:
            abime({p["numero"]: p["etapes"] for p in doc["parcours"]}, doc)
        return v.verifier_parcours(doc, self.api, self.matrice_, self.modele, self.prd)

    def etape(self, etapes, appel, qui=None):
        return next(
            e for e in etapes if e.get("appel", "").endswith(appel) and qui in (None, e["qui"])
        )

    def abime(self, numero, fin, par=None, /, **champs):
        """Change ou retire (None) des champs de la première étape trouvée."""

        def faire(etapes, _):
            e = self.etape(etapes[numero], fin, par)
            for champ, valeur in champs.items():
                e.pop(champ, None)
                if valeur is not None:
                    e[champ] = valeur

        return self.parcours(faire)

    def test_parcours_sans_defaut(self):
        self.assertEqual(self.parcours(), [])

    def test_parcours_route_inventee(self):
        self.vu(self.abime(2, "/propositions", appel="POST /acps/{acp}/idees"), "absente du contrat")

    def test_parcours_identifiant_de_chemin_inconnu(self):
        self.vu(
            self.abime(2, "/convocation", chemin={"assemblee": "ag_seconde"}),
            "bruno ne connaît pas ag_seconde (chemin assemblee)",
        )

    def test_parcours_chemin_incomplet(self):
        self.vu(self.abime(2, "/convocation", chemin=None), "chemin assemblee non fourni")

    def test_parcours_identifiant_rendu_a_une_autre_personne(self):
        # La procuration a été déposée par Bruno : Nadia n'en a pas reçu l'identifiant.
        self.vu(
            self.abime(2, "/accord-courriel", envoie={"piece": "procuration"}),
            "nadia ne connaît pas procuration (piece)",
        )

    def test_parcours_identifiant_rendu_trop_tard(self):
        def faire(etapes, _):
            e = self.etape(etapes[2], "/accord-courriel")
            etapes[2].remove(e)
            etapes[2].insert(0, e)

        self.vu(self.parcours(faire), "nadia ne connaît pas accord (piece)")

    def test_parcours_savoir_d_un_autre_parcours(self):
        def faire(_, doc):
            next(p for p in doc["parcours"] if p["numero"] == 4)["apres"] = [2]

        self.vu(self.parcours(faire), "ne connaît pas budget_2027")

    def test_parcours_champ_de_demande_absent_du_contrat(self):
        self.vu(
            self.abime(2, "/accord-courriel", envoie={"piece": "accord", "papier": "accord"}),
            "champ papier absent de la demande",
        )

    def test_parcours_identifiant_obligatoire_oublie(self):
        self.vu(self.abime(2, "/ouverture", envoie=None), "president obligatoire non fourni")

    def test_parcours_champ_exige_avec_un_autre(self):
        # Facultatif au schéma : une première inscription n'en a pas. Avec « vente », il est exigé.
        envoie = {"piece": "avis_du_notaire", "titulaires.personne": "ida", "vente": "vente"}
        self.vu(self.abime(7, "/detentions", envoie=envoie), "constat exigé avec vente, non fourni")

    def test_parcours_champ_refuse_sans_un_autre(self):
        envoie = {"piece": "avis_du_notaire", "titulaires.personne": "ida", "constat": "constat"}
        self.vu(self.abime(7, "/detentions", envoie=envoie), "constat refusé sans vente")

    def test_parcours_constat_jamais_lu(self):
        recoit = {
            "elements.identifiant": "lot_a2",
            "elements.vente.identifiant": "vente",
            "elements.vente.piece": "avis_du_notaire",
        }
        self.vu(self.abime(7, "/lots", "sofia", recoit=recoit), "sofia ne connaît pas constat (constat)")

    def test_parcours_lot_detenu_sans_vente(self):
        # C8 : un lot qui a un titulaire en change par un constat, jamais autrement.
        envoie = {"piece": "avis_du_notaire", "titulaires.personne": "ida"}
        self.vu(self.abime(7, "/detentions", envoie=envoie), "lot_a2 a un titulaire, vente et constat")
        envoie = {"piece": "acte_de_c2", "titulaires.personne": ["eve", "marc"]}
        self.vu(self.abime(9, "/detentions", envoie=envoie), "lot_c2 a un titulaire, vente et constat")

        def deux_fois(etapes, _):
            i = etapes[1].index(self.etape(etapes[1], "/detentions"))
            etapes[1].insert(i, copy.deepcopy(etapes[1][i]))

        self.vu(self.parcours(deux_fois), "lot_a2 a un titulaire, vente et constat")

    def test_parcours_qui_constate_ne_confirme_pas(self):
        def constate(rang):
            def faire(etapes, _):
                les = [e for e in etapes[7] if e.get("appel", "").endswith("/transfert")]
                les[rang].update(qui="sofia")
                les[rang].pop("titre")

            return faire

        # Le premier constat est remplacé, le deuxième est sans suite, le troisième se confirme.
        for rang in range(3):
            with self.subTest(rang=rang):
                self.vu(self.parcours(constate(rang)), "sofia a inscrit un constat de vente")

    def test_parcours_personnes_du_constat(self):
        def confirme(numero, personnes):
            def faire(etapes, _):
                self.etape(etapes[numero], "/detentions")["envoie"]["titulaires.personne"] = personnes

            return self.parcours(faire)

        for numero, personnes in (
            (7, "lin"), (7, ["ida", "lin"]), (9, "eve"), (9, ["eve", "marc", "lin"]), (9, ["eve", "lin"])
        ):  # fmt: skip
            with self.subTest(numero=numero, personnes=personnes):
                self.vu(confirme(numero, personnes), "pas les personnes du constat")
        self.vu(self.abime(9, "/transfert", envoie={"piece": "acte_de_c2"}), "ne nomme personne")

    def test_parcours_dernier_constat(self):
        def sans_suite(etapes, _):
            les = [e for e in etapes[7] if e.get("appel", "").endswith("/transfert")]
            etapes[7][:] = [e for e in etapes[7] if e is not les[2]]

        self.vu(self.parcours(sans_suite), "aucun constat à confirmer")

        def jamais(etapes, _):
            for e in [e for e in etapes[9] if e.get("appel", "").endswith("/transfert")]:
                etapes[9].remove(e)

        self.vu(self.parcours(jamais), "aucun constat à confirmer")

    def rang(self, etapes, fin, par=None, **envoie):
        """Le rang de la première étape de cette route qui envoie ces champs."""
        return next(
            i for i, e in enumerate(etapes)
            if e.get("appel", "").endswith(fin) and par in (None, e["qui"])
            and envoie.items() <= e.get("envoie", {}).items()
        )  # fmt: skip

    def test_parcours_deux_administratrices(self):
        def sans_rosa(_, doc):
            doc["administratrices"].remove("rosa")

        self.vu(self.parcours(sans_rosa), "rosa agit sans titre")
        self.vu(self.abime(12, "/validation", qui="omar"), "omar agit sans titre")

    def test_parcours_qui_ecrit_un_acte_ne_le_valide_pas(self):
        self.vu(self.abime(12, "/validation", qui="sofia"), "sofia a écrit ou corrigé base_2")

        def corrige(par):
            def faire(etapes, _):
                i = self.rang(etapes[12], "/validation")
                etapes[12].insert(i, {
                    "qui": par, "appel": "PUT /acps/{acp}/actes-de-base/{acte}",
                    "chemin": {"acte": "base_2"}, "envoie": {"piece": "acte_modificatif"},
                })  # fmt: skip

            return self.parcours(faire)

        self.vu(corrige("rosa"), "rosa a écrit ou corrigé base_2")
        self.assertEqual(corrige("sofia"), [])

    def test_parcours_nouveau_brouillon(self):
        # B2 : toutes deux ont touché au brouillon. L'une en écrit un nouveau, l'autre le valide.
        def faire(etapes, _):
            i = self.rang(etapes[12], "/actes-de-base", "sofia", remplace="base")
            etapes[12][i + 1:i + 1] = [
                {"qui": "sofia", "transmet": ["acte_modificatif", "base_2"], "a": "rosa"},
                {"qui": "rosa", "appel": "PUT /acps/{acp}/actes-de-base/{acte}",
                 "chemin": {"acte": "base_2"}, "envoie": {"piece": "acte_modificatif"}},
                copy.deepcopy(etapes[12][i]),
            ]  # fmt: skip
            lit = {"qui": "rosa", "appel": "GET /acps", "recoit": {"elements.identifiant": "acp"}}
            etapes[12].insert(i + 1, lit)

        self.assertEqual(self.parcours(faire), [])

    def test_parcours_brouillon_d_avant_le_premier_titre(self):
        # B2 : c'est le jour de la validation qui compte. Avant le titre, Sofia valide seule.
        def faire(etapes, _):
            valide = etapes[1].pop(self.rang(etapes[1], "/validation"))
            etapes[1].append(valide)

        self.vu(self.parcours(faire), "sofia a écrit ou corrigé base,")

    def test_parcours_pv_anterieur(self):
        # T10 : jusqu'au premier titre de syndic. Ensuite, une autre administratrice.
        def bruno_d_abord(par):
            def faire(etapes, _):
                bruno = etapes[1].pop(self.rang(etapes[1], "/titres", personne="bruno"))
                i = self.rang(etapes[1], "/titres")
                etapes[1].insert(i, bruno)
                for e in etapes[1][i + 1:]:
                    if e.get("appel", "").endswith("/titres"):
                        e["qui"] = par

            return [x for x in self.parcours(faire) if "ne connaît pas" not in x]

        vus = bruno_d_abord("sofia")
        self.assertEqual(len([x for x in vus if "sofia a préparé ce titre" in x]), 3, vus)
        self.assertEqual(bruno_d_abord("rosa"), [])

    def test_parcours_qui_prepare_ne_confirme_pas(self):
        # T10 : tenir la séance, déposer son PV, préparer la délégation.
        def prepare(numero, fin, rang=0):
            def faire(etapes, _):
                les = [e for e in etapes[numero] if e.get("appel", "").endswith(fin)]
                les[rang]["qui"] = "sofia"

            return self.parcours(faire)

        for fin, rang in (
            ("/ouverture", 0), ("/presences", 0), ("/vote", 0), ("/vote", -1), ("/proces-verbal", 0),
            ("/signature", 0), ("/pieces", -1),
        ):  # fmt: skip
            with self.subTest(fin=fin, rang=rang):
                vus = prepare(2, fin, rang)
                self.vu(vus, "sofia a préparé ce titre, et ne le confirme pas (t_claire)")
        self.vu(prepare(6, "/ouverture"), "sofia a préparé ce titre")
        for numero, titre in ((5, "t_aide"), (9, "t_anne")):
            with self.subTest(numero=numero):
                self.vu(prepare(numero, "/delegations"), f"ne le confirme pas ({titre})")

    def test_parcours_titre_inscrit_sans_citer_celui_qui_est_prepare(self):
        def faire(etapes, _):
            self.etape(etapes[2], "/ouverture")["qui"] = "sofia"
            e = etapes[5][self.rang(etapes[5], "/titres", personne="claire")]
            del e["envoie"]["a_confirmer"]

        self.vu(self.parcours(faire), "sofia a préparé ce titre, et ne le confirme pas (pv)")

    def test_parcours_requete_puis_titre(self):
        def faire(par, fin):
            def abime(etapes, _):
                self.etape(etapes[11], fin)["qui"] = par
                etapes[11] += [{
                    "qui": "sofia", "appel": "POST /acps/{acp}/titres",
                    "envoie": {"personne": "lin", "piece": "pv"}, "recoit": {"identifiant": "t_neuf"},
                }]  # fmt: skip

            return self.parcours(abime)

        for fin in ("/pieces", "/requetes"):
            with self.subTest(fin=fin):
                self.vu(faire("sofia", fin), "sofia a préparé ce titre")
        self.assertFalse([x for x in faire("nadia", "/requetes") if "a préparé" in x])

    def test_parcours_titre_ne_d_un_jugement(self):
        # T10 : un jugement déposé n'est pas un titre préparé. Toute autre pièce, si.
        def nomme(piece):
            def faire(etapes, _):
                etapes[12] += [
                    {"qui": "sofia", "appel": "POST /acps/{acp}/pieces", "recoit": {"identifiant": "roi"},
                     "selon": "S1, S4"},
                    {"qui": "sofia", "appel": "POST /acps/{acp}/titres",
                     "envoie": {"personne": "omar", "piece": piece}, "recoit": {"identifiant": "t_neuf"}},
                ]  # fmt: skip

            return self.parcours(faire)

        self.assertEqual(nomme("jugement"), [])
        self.vu(nomme("roi"), "sofia a préparé ce titre, et ne le confirme pas (roi)")

    def test_acte_de_base_une_seule_regle(self):
        # B2 : tout acte de base, sans liste de champs, dans le modèle, le PRD et le contrat.
        regle = "tout acte de base est validé par une autre personne"
        self.assertEqual(v.verifier_validation(self.api, self.modele, self.prd), [])

        def sans(texte):
            self.assertRegex(texte, regle.replace(" ", r"\s+"))
            return re.sub(regle.replace(" ", r"\s+"), "un acte est validé par une autre personne", texte)

        self.vu(v.verifier_validation(self.api, sans(self.modele), self.prd), "modèle, B2")
        self.vu(v.verifier_validation(self.api, self.modele, sans(self.prd)), "PRD, FR-012")
        liste = regle + ", si les quotités changent"
        base = "/acps/{acp}/actes-de-base"
        for route in (f"POST {base}", f"PUT {base}/{{acte}}", f"POST {base}/{{acte}}/validation"):
            with self.subTest(route=route):
                self.setUp()
                op = next(op for ou, op in v.operations(self.api) if v.court(ou) == route)
                op["description"] = sans(op["description"])
                self.vu(v.verifier_validation(self.api, self.modele, self.prd), route)
                op["description"] = liste
                self.vu(v.verifier_validation(self.api, self.modele, self.prd), route)

    def test_piece_d_un_brouillon_une_seule_regle(self):
        # B2, S1 : la même règle dans le modèle, le PRD, l'envoi et la correction. La lecture le dit aussi.
        regle = "un brouillon d'acte de base ne cite qu'une pièce déposée à cette fin"
        self.assertEqual(v.verifier_piece_du_brouillon(self.api, self.modele, self.prd), [])

        def sans(texte):
            motif = regle.replace(" ", r"\s+")
            self.assertRegex(texte, re.compile(motif, re.I))
            return re.sub(motif, "un brouillon d'acte de base cite une pièce", texte, flags=re.I)

        self.vu(v.verifier_piece_du_brouillon(self.api, sans(self.modele), self.prd), "modèle, B2")
        self.vu(v.verifier_piece_du_brouillon(self.api, self.modele, sans(self.prd)), "PRD, FR-012")
        base = "/acps/{acp}/actes-de-base"
        for route in (f"POST {base}", f"PUT {base}/{{acte}}"):
            with self.subTest(route=route):
                self.setUp()
                op = next(op for ou, op in v.operations(self.api) if v.court(ou) == route)
                op["description"] = sans(op["description"])
                self.vu(v.verifier_piece_du_brouillon(self.api, self.modele, self.prd), route)
        self.setUp()
        route = "GET /acps/{acp}/pieces/{piece}"
        op = next(op for ou, op in v.operations(self.api) if v.court(ou) == route)
        op["description"] = op["description"].replace("attend encore sa validation", "existe")
        self.vu(v.verifier_piece_du_brouillon(self.api, self.modele, self.prd), route)

    def test_parcours_piece_d_un_brouillon(self):
        # B2 : la pièce d'un acte de base est déposée par une administratrice, sans titre.
        def cite(route):
            def faire(etapes, _):
                e = next(x for x in etapes[12] if x.get("appel") == "POST /acps/{acp}/actes-de-base")
                rang = etapes[12].index(e)
                if route.startswith("PUT"):
                    corrige = {"qui": "sofia", "appel": route, "chemin": {"acte": "base_2"}}
                    etapes[12].insert(rang + 1, {**corrige, "envoie": {"piece": "autre"}})
                else:
                    e["envoie"]["piece"] = "autre"
                etapes[12][rang:rang] = [
                    {"qui": "bruno", "titre": "t_bruno", "appel": "POST /acps/{acp}/pieces",
                     "recoit": {"identifiant": "autre"}},
                    {"qui": "bruno", "a": "sofia", "transmet": ["autre"]},
                ]  # fmt: skip

            return self.parcours(faire)

        for route in ("POST /acps/{acp}/actes-de-base", "PUT /acps/{acp}/actes-de-base/{acte}"):
            with self.subTest(route=route):
                vus = [x for x in cite(route) if "déposée par une administratrice" in x]
                self.assertEqual(len(vus), 1, vus)
                self.assertIn(f"{route} : autre n'a pas été", vus[0])

    def test_parcours_lire_la_piece_a_valider(self):
        # S1 : ni après la validation, ni par qui a corrigé le brouillon.
        lire = "/pieces/{piece}"
        valider = "/actes-de-base/{acte}/validation"
        refus = "rosa n'a pas à lire acte_modificatif"

        def deplace(etapes, _):
            lecture = self.etape(etapes[12], lire, "rosa")
            etapes[12].remove(lecture)
            etapes[12].insert(etapes[12].index(self.etape(etapes[12], valider)) + 1, lecture)

        self.vu(self.parcours(deplace), refus)

        def touche(etapes, _):
            lecture = etapes[12].index(self.etape(etapes[12], lire, "rosa"))
            etapes[12].insert(lecture, {
                "qui": "rosa", "appel": "PUT /acps/{acp}/actes-de-base/{acte}",
                "chemin": {"acte": "base_2"}, "envoie": {"piece": "acte_modificatif"},
            })  # fmt: skip

        self.vu(self.parcours(touche), refus)

    def test_parcours_champ_absent_de_la_reponse(self):
        self.vu(
            self.abime(2, "/propositions", recoit={"numero": "proposition"}),
            "champ numero absent de la réponse",
        )

    def test_parcours_contrat_qui_ne_rend_plus(self):
        del self.api["components"]["schemas"]["PageAssemblee"]["properties"]["propositions"]
        self.vu(self.parcours(), "champ propositions.identifiant absent de la réponse")

    def test_parcours_refuse_par_la_matrice(self):
        self.vu(
            self.abime(2, "/convocation", titre="t_bruno_copro"),
            "la matrice demande une règle (partiel)",
        )
        self.vu(self.abime(2, "/budgets", titre="t_bruno_copro"), "la matrice refuse (copro)")

    def test_parcours_matrice_durcie(self):
        avant = self.matrice_
        ligne = next(x for x in avant.splitlines() if "`POST /acps/{acp}/jugements`" in x)
        cases = ligne.split("|")
        cases[9] = " non "
        self.matrice_ = avant.replace(ligne, "|".join(cases))
        self.vu(self.parcours(), "la matrice refuse (admin)")

    def test_parcours_raison_absente(self):
        self.vu(self.abime(6, "/ouverture", selon=None), "la matrice demande une règle (partiel)")

    def test_parcours_raison_inconnue(self):
        self.vu(self.abime(6, "/ouverture", selon="M99"), "règle M99 inconnue")

    def test_parcours_raison_inutile(self):
        self.vu(self.abime(2, "/convocation", selon="M7"), "règle citée pour rien")

    def test_parcours_titre_jamais_rendu(self):
        def faire(etapes, _):
            etapes[1].remove(self.etape(etapes[1], "GET /moi", "nadia"))

        self.vu(self.parcours(faire), "nadia ne connaît pas t_nadia (Titre-Id)")

    def test_parcours_titre_d_une_autre_personne(self):
        self.vu(self.abime(2, "/propositions", titre="t_bruno"), "t_bruno n'est pas à nadia")

    def test_parcours_sans_titre(self):
        self.vu(self.abime(2, "/propositions", titre=None), "nadia agit sans titre")

    def test_parcours_depannage_non_ouvert(self):
        def faire(etapes, _):
            etapes[12].remove(self.etape(etapes[12], "POST /depannages"))

        self.vu(self.parcours(faire), "sofia ne connaît pas depannage")

    def test_parcours_registre_reserve(self):
        self.vu(self.abime(12, "GET /personnes", qui="nadia"), "réservé à l'administratrice")

    def test_parcours_sans_compte(self):
        self.vu(self.abime(8, "GET /moi/donnees", qui="notaire"), "notaire n'a pas de compte")

    def test_parcours_transmettre_ce_qu_on_ignore(self):
        def faire(etapes, _):
            next(e for e in etapes[7] if "transmet" in e)["transmet"] = ["lettre"]

        self.vu(self.parcours(faire), "claire ne connaît pas lettre")

    def test_parcours_du_prd_absent(self):
        def faire(_, doc):
            doc["parcours"] = [p for p in doc["parcours"] if p["numero"] != 3]

        self.vu(self.parcours(faire), "flux 3 du PRD absent")

    def test_parcours_exigence_non_jouee(self):
        def faire(etapes, _):
            sert = {
                v.court(ou): "FR-043" in op["x-exigences"] for ou, op in v.operations(self.api)
            }
            etapes[7][:] = [e for e in etapes[7] if not sert.get(e.get("appel"))]

        self.vu(self.parcours(faire), "parcours 7 : FR-043 jamais servie")

    def test_parcours_point_d_api_jamais_joue(self):
        def faire(etapes, _):
            etapes[2].remove(self.etape(etapes[2], "/preuve"))

        self.vu(self.parcours(faire), "GET /acps/{acp}/preuve : aucun parcours")

    def test_parcours_en_boucle(self):
        def faire(_, doc):
            next(p for p in doc["parcours"] if p["numero"] == 1)["apres"] = [2]

        self.vu(self.parcours(faire), "en boucle")

    def test_parcours_precedent_inconnu(self):
        def faire(_, doc):
            next(p for p in doc["parcours"] if p["numero"] == 2)["apres"] = [1, 99]

        self.vu(self.parcours(faire), "parcours 99 inconnu")

    # --- exemples : un nombre faux dans une copie du contrat

    def exemple(self, route, code="201", nom=None):
        verbe, chemin = route.split()
        op = self.api["paths"]["/api/v1" + chemin][verbe.lower()]
        ou = op["requestBody"] if code == "demande" else op["responses"][code]
        contenu = next(iter(ou["content"].values()))
        if "example" in contenu:
            return contenu["example"]
        # Sans nom : le premier exemple, comme le gate et la maquette.
        return contenu["examples"][nom or next(iter(contenu["examples"]))]["value"]

    def exemples(self):
        return v.verifier_exemples(self.api, self.modele)

    def test_exemples_sans_defaut(self):
        self.assertEqual(self.exemples(), [])

    def test_exemples_part_fausse(self):
        self.exemple("POST /acps/{acp}/charges")["parts"][0]["centimes"] += 1
        self.vu(self.exemples(), "charge : somme des parts")

    def test_exemples_centime_au_mauvais_lot(self):
        parts = self.exemple("POST /acps/{acp}/charges")["parts"]
        parts[0]["centimes"] -= 1
        parts[4]["centimes"] += 1  # la somme reste juste, l'attribution non
        self.vu(self.exemples(), "charge : part de A1")

    def test_exemples_budget_faux(self):
        self.exemple("POST /acps/{acp}/budgets")["lignes"][0]["centimes"] += 100
        self.vu(self.exemples(), "budget : total")

    def test_exemples_reserve_minimum(self):
        self.exemple("POST /acps/{acp}/budgets")["reserve_minimum_centimes"] -= 1
        self.vu(self.exemples(), "budget : réserve minimum")

    def test_exemples_appel_faux(self):
        self.exemple("GET /acps/{acp}/appels", "200")["elements"][0]["centimes"] += 1
        self.vu(self.exemples(), "appel : montant")

    def test_exemples_part_de_reserve_fausse(self):
        self.exemple("GET /acps/{acp}/appels", "200")["elements"][0]["dont_reserve_centimes"] += 1
        self.vu(self.exemples(), "appel : réserve")

    def test_exemples_reprise_desequilibree(self):
        self.exemple("POST /acps/{acp}/reprise", "demande")["compte_reserve_centimes"] += 1
        self.vu(self.exemples(), "reprise : égalité C19")

    def test_exemples_comptes_desequilibres(self):
        self.exemple("GET /acps/{acp}/exercices/{exercice}", "200")["dettes_centimes"] += 1
        self.vu(self.exemples(), "comptes : égalité C19")

    def test_exemples_tresorerie(self):
        self.exemple("GET /acps/{acp}/exercices/{exercice}", "200")["tresorerie_centimes"] += 1
        self.vu(self.exemples(), "comptes : trésorerie")

    def test_exemples_fonds_decales_ensemble(self):
        # Les deux côtés de l'égalité bougent : seul le calcul du fonds le voit.
        x = self.exemple("GET /acps/{acp}/exercices/{exercice}", "200")
        x["roulement_centimes"] += 5
        x["dettes_centimes"] -= 5
        self.vu(self.exemples(), "comptes : roulement")

    def test_exemples_vote(self):
        self.exemple("POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote")["requis"] -= 1
        self.vu(self.exemples(), "vote : majorité")

    def test_exemples_voix(self):
        self.exemple("POST /acps/{acp}/assemblees/{assemblee}/points/{point}/vote")["pour"] += 1
        self.vu(self.exemples(), "vote : voix")

    def partout(self, cle, change, choix=lambda _: True):
        """Fausse, l'un après l'autre, chaque exemple qui porte ce champ."""
        saine = self.api

        def lus():
            return [(ou, x) for ou, x in v.objets_des_exemples(self.api) if cle in x and choix(x)]

        self.assertTrue(lus(), cle)
        for rang in range(len(lus())):
            self.api = copy.deepcopy(saine)
            ou, x = lus()[rang]
            change(x)
            self.assertNotEqual(self.exemples(), [], f"{cle} faussé et non vu dans {ou}")
        self.api = saine

    def test_exemples_vote_faux_partout(self):
        self.partout("base_calcul", lambda x: x.update(requis=x["requis"] + 1))

    def test_exemples_budget_faux_partout(self):
        self.partout("reserve_minimum_centimes", lambda x: x.update(total_centimes=1))

    def test_exemples_appel_faux_partout(self):
        self.partout("dont_reserve_centimes", lambda x: x.update(centimes=x["centimes"] + 1))

    def test_exemples_comptes_faux_partout(self):
        self.partout("compte_roulement_centimes", lambda x: x.update(dettes_centimes=7))

    def test_exemples_parts_fausses_partout(self):
        # Un décompte peut n'avoir aucune part : Ida, avant la clôture.
        self.partout("parts", lambda x: x["parts"][0].update(centimes=7), lambda x: x["parts"])

    def test_exemples_transfert(self):
        x = self.exemple("POST /acps/{acp}/ventes/{vente}/transfert")
        x["charges_sortant_centimes"] += 1
        x["charges_entrant_centimes"] -= 1  # somme juste, jours faux
        self.vu(self.exemples(), "vente : part du sortant")

    def test_exemples_roulement_rembourse(self):
        self.exemple("POST /acps/{acp}/ventes/{vente}/transfert")["roulement_rembourse_centimes"] += 1
        self.vu(self.exemples(), "vente : roulement remboursé")

    def test_exemples_solde(self):
        self.exemple("GET /acps/{acp}/ma-part", "200")["solde_centimes"] += 1
        self.vu(self.exemples(), "ma part : solde")

    # Deux cas que le contrat permet et qu'aucun exemple ne montre encore : on les fabrique.

    def appel_renvoye(self):
        """L'ACP a changé de compte : l'appel de A2 repart pour les 25,00 € qui restent."""
        x = self.exemple("GET /acps/{acp}/ma-part", "200")
        ancien = x["appels"][0]
        neuf = copy.deepcopy(ancien)
        ancien.update(etat="renvoye", annule_centimes=2500, reste_centimes=0)
        ancien.update(reste_reserve_centimes=0, remplace_par="neuf")
        neuf.update(identifiant="neuf", etat="envoye", remplace=ancien["identifiant"])
        neuf.update(centimes=2500, dont_reserve_centimes=2400)
        x["appels"].append(neuf)
        return x

    def vendeur_sorti(self):
        """Nadia a vendu A2 : son décompte est à part, l'acheteur doit le roulement appelé."""
        x = self.exemple("GET /acps/{acp}/ma-part", "200")
        soldes = self.exemple("GET /acps/{acp}/exercices/{exercice}", "200")["soldes"]
        du_lot = next(s for s in soldes if s["centimes"] == x["solde_centimes"])
        x.update(arrete_le="2027-05-10", roulement_rendu_centimes=48000)
        x["sorties"] = [{"lot": "A2", "le": "2027-05-10", "centimes": 48000}]
        x["solde_centimes"] += 48000
        soldes.append({**du_lot, "centimes": x["solde_centimes"], "ancien_titulaire": "nadia"})
        du_lot["centimes"] = -48000
        return x

    def test_exemples_appel_renvoye(self):
        self.appel_renvoye()
        self.assertEqual(self.exemples(), [])

    def test_exemples_appel_renvoye_compte_deux_fois(self):
        x = self.appel_renvoye()
        x["solde_centimes"] -= 2500
        self.vu(self.exemples(), "ma part : solde")

    def test_exemples_appel_renvoye_pour_trop(self):
        self.appel_renvoye()["appels"][1]["centimes"] += 1
        self.vu(self.exemples(), "appel renvoyé : montant")

    def test_exemples_reste_d_un_appel(self):
        self.exemple("GET /acps/{acp}/ma-part", "200")["appels"][0]["reste_centimes"] -= 1
        self.vu(self.exemples(), "ma part : reste")

    def test_exemples_vendeur_sorti(self):
        self.vendeur_sorti()
        self.assertEqual(self.exemples(), [])

    def test_exemples_vendeur_sans_son_roulement(self):
        self.vendeur_sorti()["solde_centimes"] -= 48000
        self.vu(self.exemples(), "ma part : solde")

    def test_exemples_vendeur_confondu_avec_l_acheteur(self):
        self.vendeur_sorti()
        soldes = self.exemple("GET /acps/{acp}/exercices/{exercice}", "200")["soldes"]
        del soldes[-1]["ancien_titulaire"]
        self.vu(self.exemples(), "ma part : solde du lot")

    # --- après la vente et la clôture : Nadia a vendu A2, Ida l'a acheté (FR-043)

    def vendeur(self):
        return self.exemple("GET /acps/{acp}/ma-part", "200", "vendeur_apres_cloture")

    def acheteur(self):
        return self.exemple("GET /acps/{acp}/ma-part", "200", "acheteur_apres_cloture")

    def test_exemples_vente_et_cloture_du_prd(self):
        v_, a = self.vendeur(), self.acheteur()
        self.assertEqual((v_["solde_centimes"], a["solde_centimes"]), (16438, -438))
        ecarts = v_["regularisation_centimes"] + a["regularisation_centimes"]
        self.assertEqual(ecarts, 192000 - 176000)

    def refuse(self, x, champs, vu):
        """Un défaut remis dans un exemple : le gate le dit, puis se tait une fois réparé."""
        avant = copy.deepcopy(x)
        x.update(champs)
        self.vu(self.exemples(), vu)
        x.clear()
        x.update(avant)
        self.assertEqual(self.exemples(), [])

    def test_exemples_vendeur_ecart_de_cloture(self):
        x = self.vendeur()
        solde, ecart = x["solde_centimes"], x["regularisation_centimes"]
        with self.subTest("terme oublié"):
            self.refuse(x, {"solde_centimes": solde - ecart}, "ma part : solde")
        with self.subTest("signe inversé dans le solde"):
            self.refuse(x, {"solde_centimes": solde - 2 * ecart}, "ma part : solde")
        with self.subTest("signe inversé partout"):
            champs = {"solde_centimes": solde - 2 * ecart, "regularisation_centimes": -ecart}
            champs["ecarts"] = [{**x["ecarts"][0], "centimes": -ecart}]
            self.refuse(x, champs, "ma part : écart de clôture")

    def test_exemples_vendeur_roulement_rendu(self):
        x = self.vendeur()
        rendu, solde = x["roulement_rendu_centimes"], x["solde_centimes"]
        self.refuse(x, {"solde_centimes": solde - rendu}, "ma part : solde")
        champs = {"solde_centimes": solde + 100, "roulement_rendu_centimes": rendu + 100}
        champs["sorties"] = [{**x["sorties"][0], "centimes": rendu + 100}]
        self.refuse(x, champs, "ma part : roulement rendu")

    def test_exemples_acheteur_roulement_appele(self):
        x = self.acheteur()
        solde, entree = x["solde_centimes"], x["entrees"][0]
        appele = entree["centimes"]
        with self.subTest("terme oublié"):
            self.refuse(x, {"solde_centimes": solde + appele}, "ma part : solde")
        with self.subTest("signe inversé"):
            self.refuse(x, {"solde_centimes": solde + 2 * appele}, "ma part : solde")
        with self.subTest("montant faux"):
            faux = [{**entree, "centimes": appele + 100, "reste_centimes": 100}]
            champs = {"solde_centimes": solde - 100, "entrees": faux}
            self.refuse(x, champs, "ma part : roulement appelé")
        with self.subTest("reste faux"):
            self.refuse(x, {"entrees": [{**entree, "reste_centimes": 1}]}, "reste du roulement")

    def test_exemples_acheteur_ecart_de_cloture(self):
        x = self.acheteur()
        solde, ecart = x["solde_centimes"], x["regularisation_centimes"]
        self.refuse(x, {"solde_centimes": solde - ecart}, "ma part : solde")
        self.refuse(x, {"solde_centimes": solde - 2 * ecart}, "ma part : solde")
        champs = {"solde_centimes": solde - 2 * ecart, "regularisation_centimes": -ecart}
        champs["ecarts"] = [{**x["ecarts"][0], "centimes": -ecart}]
        self.refuse(x, champs, "ma part : écart de clôture")

    def test_exemples_acheteur_depart_non_nul(self):
        x = self.acheteur()
        # Le départ de Nadia, repris par Ida : la somme reste juste, la règle ne l'est pas.
        champs = {"depart_centimes": -2500, "solde_centimes": x["solde_centimes"] - 2500}
        self.refuse(x, champs, "ma part : départ")
        self.refuse(x, {"depart_le": "2027-01-01"}, "ma part : jour du départ")
        pieces = self.vendeur()["depart_pieces"]
        self.refuse(x, {"depart_pieces": pieces}, "ma part : pièces du départ")

    def test_exemples_acheteur_qui_avait_deja_un_lot(self):
        """A1 était à lui avant la reprise : son départ reste celui de A1 (C8)."""
        x, vendeur = self.acheteur(), self.vendeur()
        lots = self.exemple("GET /acps/{acp}/lots", "200")["elements"]
        a1 = "0193f0a1-7c00-7000-8000-000000000040"
        lots.append({**lots[0], "numero": "A1", "identifiant": a1})
        x.update(lots=["A1", "A2"], depart_le=vendeur["depart_le"])
        x["depart_pieces"] = vendeur["depart_pieces"]
        self.assertEqual(self.exemples(), [])
        x["depart_centimes"] -= 2500
        x["solde_centimes"] -= 2500
        self.vu(self.exemples(), "ma part : départ")

    def test_exemples_charges_partagees_au_jour_pres(self):
        # Un jour de trop pour Nadia, écarts et soldes refaits : seul le partage est faux.
        for x, sens in ((self.vendeur(), 1), (self.acheteur(), -1)):
            x["parts"][0]["centimes"] += sens * 482
            x["regularisation_centimes"] -= sens * 482
            x["ecarts"][0]["centimes"] -= sens * 482
            x["solde_centimes"] -= sens * 482
        self.vu(self.exemples(), "charge : partage")

    def test_exemples_part_d_une_charge_inconnue(self):
        self.exemple("GET /acps/{acp}/ma-part", "200")["parts"][0]["charge"] = "autre"
        self.vu(self.exemples(), "charge : autre")

    def test_exemples_affectations_incompletes(self):
        self.acheteur()["paiements"][0]["affectations"][0]["centimes"] -= 1
        self.vu(self.exemples(), "ma part : affectations")

    # --- le modèle corrigé après la validation : C2, C8, C13, C19

    def part_de(self, nom):
        return self.exemple("GET /acps/{acp}/ma-part", "200", nom)

    def exercice(self, nom):
        return self.exemple("GET /acps/{acp}/exercices/{exercice}", "200", nom)

    def budget(self, nom):
        return self.exemple("POST /acps/{acp}/budgets", "201", nom)

    def transfert(self, nom, code="201"):
        return self.exemple("POST /acps/{acp}/ventes/{vente}/transfert", code, nom)

    def test_exemples_vente_lue_des_deux_cotes(self):
        # C13 : vendeur et acheteur lisent la même vente. Chaque champ, chez l'un puis chez l'autre.
        faux = {
            "procurations": [{"tenue_le": "2027-05-20", "acheteur_avait_procuration": False}],
            "le": "2027-06-16",
            "jouissance_le": "2027-06-16",
            "compromis_le": "2027-04-11",
        }
        for nom, sens in (("vendeur_appel_passe", "sorties"), ("acheteur_appel_passe", "entrees")):
            for champ, valeur in faux.items():
                for change in (lambda z: z.update({champ: valeur}), lambda z: z.pop(champ)):
                    self.setUp()
                    change(self.exemple("GET /acps/{acp}/ma-part", "200", nom)[sens][0])
                    if champ in ("le", "jouissance_le"):
                        self.assertNotEqual(self.exemples(), [], (nom, champ))
                    else:
                        self.vu(self.exemples(), f"vente des deux côtés : {champ}")

    def test_exemples_procurations_sans_l_autre_cote(self):
        op = self.api["paths"]["/api/v1/acps/{acp}/ma-part"]["get"]
        exemples = op["responses"]["200"]["content"]["application/json"]["examples"]
        exemples["acheteur_seul"] = exemples.pop("acheteur_appel_passe")
        self.vu(self.exemples(), "vente des deux côtés : appel_passe n'a qu'un côté")

    def test_exemples_procurations_plus_montrees(self):
        for nom, sens in (("vendeur_appel_passe", "sorties"), ("acheteur_appel_passe", "entrees")):
            del self.exemple("GET /acps/{acp}/ma-part", "200", nom)[sens][0]["procurations"]
        self.vu(self.exemples(), "vente des deux côtés : aucune procuration montrée")

    def signalement(self):
        return self.transfert("procuration_a_verifier")["procurations_a_verifier"]

    def test_exemples_signalement_autre_que_declare(self):
        # C13 : le signalement rend ce que le constat déclare, pas ce qui est inscrit.
        self.signalement()[0]["acheteur_avait_procuration"] = True
        self.vu(self.exemples(), "vente : procuration à vérifier")

    def test_exemples_signalement_d_une_autre_assemblee(self):
        self.signalement()[0]["assemblee"] = "0193f0a1-7c00-7000-8000-0000000000c7"
        self.vu(self.exemples(), "vente : procuration à vérifier")

    def test_exemples_signalement_hors_de_la_periode(self):
        for jour_ in ("2027-04-09", "2027-06-16"):
            self.signalement()[0]["tenue_le"] = jour_
            self.vu(self.exemples(), "vente : assemblée à vérifier hors de la période")

    def test_exemples_signalement_sans_sa_demande(self):
        op = self.api["paths"]["/api/v1/acps/{acp}/ventes/{vente}/transfert"]["post"]
        del op["requestBody"]["content"]["application/json"]["examples"]["procuration_a_verifier"]
        self.vu(self.exemples(), "vente : signalement sans la demande")

    def test_exemples_correction_des_titulaires(self):
        # C8 : un constat de correction est un 201, comme tout constat créé. Il n'est pas une vente.
        nadia, ida = self.correction()["titulaires"][0]["personne"], self.donnees()["personne"]
        self.assertNotEqual(nadia, ida)
        for champ, faux in (
            ("solde_de_depart_centimes", 0),
            ("solde_de_depart_centimes", 2500),
            ("appels_passes_centimes", 50300),
            ("effet", "2027-04-20"),
            ("piece", "0193f0a1-7c00-7000-8000-000000000057"),
            ("motif", "Un autre motif."),
            ("titulaires", [{**self.correction()["titulaires"][0], "personne": ida}]),
            ("titulaires", [{**self.correction()["titulaires"][0], "droit": "usufruit"}]),
            ("calcul", self.correction()["calcul"].replace("529,00", "504,00")),
        ):
            with self.subTest(champ=champ, faux=faux):
                self.refuse(self.correction(), {champ: faux}, "correction :")
        avant = self.correction("correction_avant_la_reprise")
        self.refuse(avant, {"solde_de_depart_centimes": -2500}, "correction :")
        self.refuse(avant, {"appels_passes_centimes": 50400}, "correction :")

    def test_exemples_correction_sans_montant(self):
        # Reprise pas encore inscrite, ou lot sans titulaire : aucun montant ne passe.
        for nom in ("correction_avant_la_reprise", "correction_lot_sans_titulaire"):
            x = self.correction(nom)
            for champs in (
                {"solde_de_depart_centimes": -2500},
                {"appels_passes_centimes": 50400},
                {"effet": "2027-01-21"},
                {"calcul": self.correction()["calcul"]},
            ):
                with self.subTest(nom=nom, champs=champs):
                    self.refuse(x, champs, "correction :")

    def test_exemples_correction_l_etat_de_la_reprise(self):
        # L'état de la reprise se lit. Il ne se déduit pas du jour du constat.
        self.correction()["constate_le"] = "2027-01-21T09:00:00+01:00"
        self.assertEqual(self.exemples(), [])
        op = self.api["paths"]["/api/v1/acps/{acp}/ventes/{vente}/transfert"]["post"]
        exemples = op["responses"]["201"]["content"]["application/json"]["examples"]
        exemples["autre_correction"] = copy.deepcopy(exemples["correction"])
        self.vu(self.exemples(), "autre_correction : situation inconnue du gate")

    def test_exemples_lots_d_une_erreur_de_saisie(self):
        # B2 : un lot ne se retire pas sans dire quel lot le remplace.
        demande = self.exemple("POST /acps/{acp}/actes-de-base", "demande", "lot_renumerote")
        for champ, faux in (("issu_de", ["G9"]), ("quotites", 40), ("nature", "cave")):
            with self.subTest(champ):
                self.refuse(demande["lots"][-1], {champ: faux}, "acte de base, lot_renumerote")
        self.refuse(demande, {"lots": demande["lots"][:-1]}, "G2 retiré sans remplaçant")

    def test_exemples_vente_toujours_refaite(self):
        # Reconnaître une correction ne dispense aucune vente du calcul.
        op = self.api["paths"]["/api/v1/acps/{acp}/ventes/{vente}/transfert"]["post"]
        exemples = op["responses"]["201"]["content"]["application/json"]["examples"]
        # Corriger une vente confirmée est un constat à part, refait par `corrections_de_vente`. Un seul exemple a cette forme.
        corrigees = [nom for nom, e in exemples.items() if "acte_le" in e["value"].get("avant", {})]
        self.assertEqual(corrigees, ["correction_de_vente"])
        ventes = [nom for nom, e in exemples.items() if "titulaires" not in e["value"] and nom not in corrigees]
        self.assertGreater(len(ventes), 4)
        for nom in ventes:
            with self.subTest(nom):
                x = exemples[nom]["value"]
                champs = {"roulement_appele_centimes": x["roulement_appele_centimes"] + 1}
                self.refuse(x, champs, "vente : roulement appelé")

    def test_exemples_mes_donnees_apres_une_correction(self):
        # C8, C19 : la personne remplacée garde ce qu'elle a payé, et rien d'autre.
        x = self.donnees()["apres_correction"][0]
        self.refuse(x, {"avoir_centimes": 50400}, "mes données : avoir")
        self.refuse(x, {"paiements": []}, "mes données : avoir")
        moins = [{**x["paiements"][0], "centimes": 50400}]
        faux = {"avoir_centimes": 50400, "paiements": moins}
        self.refuse(x, faux, "mes données : avoir d'après la correction")

    def correction(self, nom="correction"):
        return self.transfert(nom)

    def donnees(self):
        return self.exemple("GET /moi/donnees", "200", "personne_remplacee")

    def test_exemples_signalement_plus_montre(self):
        del self.transfert("procuration_a_verifier")["procurations_a_verifier"]
        self.vu(self.exemples(), "vente : aucun signalement montré")

    def test_part_du_vendeur_note_de_credit(self):
        """C13 : même partage que le montant positif, signe inversé."""

        def vendeur(part):  # Quatre jours, dont deux au vendeur : la moitié.
            return v.part_du_vendeur(part, date(2027, 1, 1), date(2027, 1, 4), date(2027, 1, 3))

        self.assertEqual((vendeur(1601), 1601 - vendeur(1601)), (801, 800))
        self.assertEqual((vendeur(-1601), -1601 - vendeur(-1601)), (-801, -800))
        for part in (0, 1, 2, 3, 1600, 1603):
            self.assertEqual(vendeur(-part), -vendeur(part))

    def test_reserve_minimum(self):
        cas = {1200000: 60000, 1100000: 55000, 1000010: 50001, 0: 0}
        self.assertEqual({b: v.reserve_minimum(b) for b in cas}, cas)
        x = self.budget("ordinaire_2028")
        self.refuse(x, {"reserve_minimum_centimes": 60000}, "budget : réserve minimum")
        # Les charges payées seulement, 10 400,00 €, au lieu des charges validées.
        champs = {"reserve_minimum_base_centimes": 1040000, "reserve_minimum_centimes": 52000}
        self.refuse(x, champs, "budget : base de la réserve")
        self.refuse(x, {"reserve_minimum_exercice": 2026}, "budget : origine")
        self.refuse(x, {"reserve_centimes": 54999}, "budget : réserve insuffisante")
        self.refuse(x, {"reserve_insuffisante": True}, "budget : réserve insuffisante")

    def test_reserve_minimum_repere(self):
        # Un budget de 2029, qu'aucun appel ne montre : ceux de 2028 ont maintenant leurs appels.
        op = self.api["paths"]["/api/v1/acps/{acp}/budgets"]["post"]
        exemples = op["responses"]["201"]["content"]["application/json"]["examples"]
        exemples["ordinaire_2029"] = copy.deepcopy(exemples["ordinaire_2028"])
        x = self.budget("ordinaire_2029")
        x.update(exercice=2029)
        x.update(reserve_minimum_origine="budget_propose", reserve_minimum_centimes=60000)
        x.update(reserve_minimum_base_centimes=1200000, reserve_centimes=100)
        del x["reserve_minimum_exercice"]
        self.assertEqual(self.exemples(), [])
        self.refuse(x, {"reserve_insuffisante": True}, "budget : réserve insuffisante")

    def test_budget_extraordinaire_sans_reserve_minimum(self):
        champs = {"reserve_minimum_centimes": 50000}
        self.refuse(self.budget("extraordinaire"), champs, "budget extraordinaire")

    def test_part_au_jour_de_la_jouissance(self):
        """L'acte et la jouissance diffèrent : c'est la jouissance qui partage (C13)."""
        for x, sens in ((self.vendeur(), "sorties"), (self.acheteur(), "entrees")):
            with self.subTest(sens):
                neuf = [{**x[sens][0], "jouissance_le": "2027-07-01"}]
                self.refuse(x, {sens: neuf}, "charge : partage")
        x = self.vendeur()
        x["sorties"][0]["le"] = x["arrete_le"] = "2027-06-01"
        y = self.acheteur()  # la même vente se lit des deux côtés
        y["entrees"][0]["le"] = y["depart_le"] = "2027-06-01"
        self.assertEqual(self.exemples(), [])

    def test_charge_entiere_au_vendeur(self):
        x = self.part_de("vendeur_vente_avant_cloture")
        x["parts"][0]["centimes"] = 79562
        self.vu(self.exemples(), "charge : partage de A2 : 79562 écrit, 176000")

    def acte_appris(self):
        """Vendeur, acheteur, et la ligne de la vente chez chacun."""
        nadia, ida = (self.part_de(f"{x}_acte_appris") for x in ("vendeur", "acheteur"))
        return nadia, ida, nadia["sorties"][0], ida["entrees"][0]

    def test_exercice_clos_ne_se_partage_pas(self):
        # C8, C20 : l'année 2027 est close. Un partage au jour de la jouissance y est faux, même
        # quand l'écart et le solde sont refaits avec lui.
        nadia, _, _, _ = self.acte_appris()
        nadia["parts"][0]["centimes"] = 79562
        vus = self.exemples()
        self.vu(vus, "charge : partage de A2 : 79562 écrit, 176000 attendu")
        for x in (nadia, nadia["ecarts"][0]):
            x["solde_centimes" if x is nadia else "centimes"] += 96438
        nadia["regularisation_centimes"] += 96438
        self.assertEqual(self.exemples(), [e for e in vus if "partage de A2" in e])

    def test_exercice_ouvert_se_partage_encore(self):
        # C13 : la même vente, sans exercice clos. La part entière au vendeur devient fausse.
        nadia, ida, vendu, achete = self.acte_appris()
        for z in (vendu, achete):
            del z["exercices_clos"]
        vus = self.exemples()
        self.vu(vus, "charge : partage de A2 : 176000 écrit, 79562 attendu")
        # C19 : sans exercice clos, il n'y a pas d'écriture corrective.
        self.vu(vus, "écriture corrective : exercices clos")

    def test_exercice_clos_rien_a_l_acheteur(self):
        nadia, ida, _, _ = self.acte_appris()
        ida["parts"] = [{**nadia["parts"][0], "centimes": 96438}]
        ida["ecarts"] = [{**nadia["ecarts"][0], "centimes": -96438}]
        ida["regularisation_centimes"] = -96438
        ida["solde_centimes"] -= 96438
        vus = self.exemples()
        self.vu(vus, "charge : partage de A2 : 96438 écrit, 0 attendu")
        self.vu(vus, "exercice clos : écart de 2027 chez l'acheteur de A2")

    def test_autre_exercice_que_les_clos_se_partage(self):
        # « exercices_clos » ne vaut que pour ses années : 2027 reste ouvert ici, 2026 est clos.
        _, _, vendu, achete = self.acte_appris()
        for z in (vendu, achete):
            z["exercices_clos"] = [2026]
        vus = self.exemples()
        self.vu(vus, "charge : partage de A2 : 176000 écrit, 79562 attendu")
        self.vu(vus, "exercices clos de A2")

    def les_deux(self, **champs):
        """La vente apprise après la clôture, les mêmes champs changés chez les deux."""
        self.setUp()
        _, _, vendu, achete = self.acte_appris()
        for z in (vendu, achete):
            z.update(champs)
        return self.exemples()

    def test_exercices_clos_se_suivent(self):
        for clos in ([], [2028], [2027, 2029]):
            with self.subTest(clos):
                self.vu(self.les_deux(exercices_clos=clos), "exercices clos de A2")

    def test_ecriture_corrective_au_centime(self):
        # C19 : le montant se refait depuis l'acte, la jouissance et la confirmation.
        self.assertEqual(self.les_deux(), [])
        vus = self.les_deux(jouissance_le="2027-07-01")
        self.vu(vus, "écriture corrective de 2027, le vendeur : 101238 écrit")
        self.vu(vus, "écriture corrective de 2027, l'acheteur : -101238 écrit")
        self.vu(self.les_deux(le="2027-10-01"), "écriture corrective de 2027, le vendeur")

    def test_exercice_clos_sans_son_ecriture(self):
        for rang, champ in ((0, "vendeur"), (1, "acheteur")):
            with self.subTest(champ):
                self.setUp()
                del self.acte_appris()[rang]["ecritures_correctives"]
                vus = self.exemples()
                self.vu(vus, "écriture corrective : exercices clos")
                self.vu(vus, "ma part : solde")
                self.vu(vus, "vente des deux côtés : écritures correctives")

    def test_ecriture_corrective_opposee_des_deux_cotes(self):
        for champ, valeur in (("exercice", 2026), ("erreur", "vente_corrigee"), ("origine", "autre")):
            with self.subTest(champ):
                self.setUp()
                self.acte_appris()[1]["ecritures_correctives"][0][champ] = valeur
                self.vu(self.exemples(), "vente des deux côtés : écritures correctives")

    def test_ecriture_corrective_reclamee_se_paie(self):
        _, ida, _, _ = self.acte_appris()
        ida["sommes_sans_appel"][0]["centimes"] -= 1
        self.vu(self.exemples(), "somme à payer : 101237 écrit, 101238 attendu")
        self.setUp()
        del self.acte_appris()[1]["sommes_sans_appel"]
        self.vu(self.exemples(), "somme à payer : None écrit, 101238 attendu")

    def corrigee(self):
        """La vente dont la jouissance est corrigée, une fois confirmée."""
        return self.exemple("GET /acps/{acp}/ventes/{vente}", "200", "correction_de_vente")

    def test_ecriture_corrective_a_somme_nulle(self):
        lignes = self.corrigee()["ecritures_correctives"][0]["lignes"]
        lignes[0]["centimes"] += 1
        vus = self.exemples()
        self.vu(vus, "écriture corrective de 2027 : somme des lignes : 1 écrit, 0 attendu")
        self.vu(vus, "écriture corrective de 2027 : calcul")
        lignes[0].update(centimes=0)
        self.vu(self.exemples(), "une ligne à zéro")

    def test_ecriture_corrective_une_ligne_et_un_exercice(self):
        x = self.corrigee()
        x["ecritures_correctives"][0]["lignes"][1]["personne"] = x["ecritures_correctives"][0]["lignes"][0][
            "personne"
        ]
        self.vu(self.exemples(), "une ligne par personne et par lot")
        self.setUp()
        x = self.corrigee()
        x["ecritures_correctives"] *= 2
        self.vu(self.exemples(), "écriture corrective : une par exercice")

    def test_ecriture_corrective_dans_un_exercice_ouvert(self):
        self.corrigee()["ecritures_correctives"][0]["inscrite_dans"] = 2027
        self.vu(self.exemples(), "inscrite dans un exercice clos")

    def test_correction_de_vente_refaite(self):
        x = self.transfert("correction_de_vente")
        x["jouissance_le"] = "2027-07-02"
        vus = self.exemples()
        self.vu(vus, "correction de vente : lignes de 2027")
        self.vu(vus, "absent du calcul")
        self.setUp()
        self.transfert("correction_de_vente")["acquereurs"] = []
        self.vu(self.exemples(), "correction de vente : acheteur")

    def test_dates_corrigees(self):
        # C8 : la bonne date partage un exercice encore ouvert. Clos avant elle, il ne bouge pas.
        dates = {"acte_le": "2027-06-15", "jouissance_le": "2027-07-01", "confirmee_le": "2028-02-01"}
        x, y = self.vendeur(), self.acheteur()
        x["sorties"][0]["dates_corrigees"] = y["entrees"][0]["dates_corrigees"] = dates
        self.vu(self.exemples(), "charge : partage de A2 : 79562 écrit, 87277 attendu")
        del y["entrees"][0]["dates_corrigees"]
        self.vu(self.exemples(), "vente des deux côtés : dates_corrigees")
        ecriture = {"exercice": 2027, "erreur": "vente_corrigee", "identifiant": "i", "origine": "o"}
        x["ecritures_correctives"] = [{**ecriture, "lignes": []}]
        self.assertFalse([e for e in self.exemples() if "79562 écrit" in e])

    def test_exercice_clos_lu_des_deux_cotes(self):
        for rang in (2, 3):
            self.setUp()
            del self.acte_appris()[rang]["exercices_clos"]
            self.vu(self.exemples(), "vente des deux côtés : exercices_clos")

    def test_appel_d_un_exercice_clos_ne_passe_pas(self):
        nadia, ida, _, _ = self.acte_appris()
        for z in (nadia["appels"][1], ida["appels"][0]):
            z["periode_debut"], z["periode_fin"] = "2027-10-01", "2027-12-31"
        vus = self.exemples()
        for x in ("le vendeur", "l'acheteur"):
            self.assertTrue(any(f"appel de 2027 qui change de mains, chez {x}" in e for e in vus), vus)

    def test_ecart_sans_l_appel_d_un_autre_exercice(self):
        # C19 : l'écart de 2027 ne compte pas l'appel de 2028.
        nadia, _, _, _ = self.acte_appris()
        nadia["appels"][1].update(etat="solde", annule_centimes=0)
        nadia["ecarts"][0]["centimes"] += 48000
        nadia["regularisation_centimes"] += 48000
        self.vu(self.exemples(), "ma part : écart de clôture : 64000 écrit, 16000 attendu")

    def test_charge_extraordinaire_jamais_partagee(self):
        x = self.part_de("vendeur_travaux")
        x["parts"][0]["centimes"] = 68712
        self.vu(self.exemples(), "charge : part extraordinaire de A2 : 68712 écrit, 152000")

    def test_charge_d_un_montant_inconnu(self):
        x = self.part_de("vendeur_travaux")["parts"][0]
        x.update(calcul="9 400,00 € × 160 / 1 000 = 1 504,00 €", centimes=150400)
        self.vu(self.exemples(), "sans calcul possible")

    def test_appel_extraordinaire(self):
        x = self.part_de("vendeur_travaux")["appels"][0]
        self.refuse(x, {"centimes": 160001}, "appel : montant")
        self.refuse(x, {"dont_reserve_centimes": 8000}, "appel : réserve")
        self.refuse(x, {"calcul": "9 999,00 € × 12 / 12 × 160 / 1 000"}, "sans budget connu")

    def test_appel_passe(self):
        x = self.part_de("vendeur_appel_passe")
        with self.subTest("il compte encore chez le vendeur"):
            self.refuse(x, {"solde_centimes": 48000}, "ma part : solde")
        with self.subTest("il ne passe qu'en partie"):
            appel = {**x["appels"][0], "annule_centimes": 40000}
            self.refuse(x, {"appels": [appel]}, "appel passé : montant")
        with self.subTest("l'acheteur reçoit un autre montant"):
            y = self.part_de("acheteur_appel_passe")
            appel = {**y["appels"][0], "centimes": 79999}
            self.refuse(y, {"appels": [appel]}, "appel renvoyé : montant")

    def test_roulement_permanent_et_non_tout_le_roulement(self):
        """Reprise en cours d'exercice : 3 400,00 € de roulement, dont 3 000,00 € permanents (C8)."""
        for code, nom in (("demande", None), ("201", None)):
            x = self.exemple("POST /acps/{acp}/reprise", code, nom)
            x["roulement_centimes"] += 40000
            x["compte_roulement_centimes"] += 40000
        ecarts = [e for e in self.exemples() if "ma part" in e or e.startswith("vente")]
        self.assertEqual(ecarts, [])

    def test_vente_avant_la_cloture(self):
        # Le fonds est de 4 000,00 € ce jour-là : 640,00 € serait compter l'écart deux fois.
        champs = {"roulement_rembourse_centimes": 64000}
        self.refuse(self.transfert("avant_la_cloture"), champs, "vente : roulement remboursé")

    def test_appels_passes_a_l_acte(self):
        vu = "vente : appels passés"
        self.refuse(self.transfert("avec_procuration"), {"appels_passes_centimes": 0}, vu)
        self.refuse(self.transfert("sans_assemblee"), {"appels_passes_centimes": 80000}, vu)
        self.refuse(self.transfert("appel_ordinaire_tardif"), {"appels_passes_centimes": 0}, vu)
        assemblee = self.transfert("avec_procuration", "demande")["assemblees_avant_acte"][0]
        self.refuse(assemblee, {"acheteur_avait_procuration": False}, vu)

    def test_charge_impayee_a_la_cloture(self):
        x = self.exercice("clos_avec_impaye")
        with self.subTest("la charge ne baisse le roulement qu'au paiement"):
            champs = {"roulement_centimes": 360000, "dettes_centimes": 0}
            self.refuse(x, champs, "comptes : roulement")
        with self.subTest("la clôture rend aussi l'impayé"):
            rendus = [{**z, "centimes": z["centimes"] * 8 // 5} for z in x["regularisations"]]
            self.refuse(x, {"regularisations": rendus}, "comptes : écarts")
            self.refuse(x, {"soldes": rendus}, "comptes : solde de A1")

    def test_avance_de_travaux(self):
        x = self.exercice("travaux_en_cours")
        self.refuse(x, {"roulement_permanent_centimes": 1300000}, "comptes : roulement permanent")
        frais = [{**x["frais_extraordinaires"][0], "reste_centimes": 0}]
        self.refuse(x, {"frais_extraordinaires": frais}, "comptes : frais extraordinaires")
        soldes = copy.deepcopy(x["soldes"])
        next(s for s in soldes if "ancien_titulaire" in s)["centimes"] = 208000
        self.refuse(x, {"soldes": soldes}, "comptes : solde de A2")

    def test_calcul_ecrit_faux(self):
        x = self.vendeur()["ecarts"][0]
        self.refuse(x, {"calcul": x["calcul"].replace("164,38", "174,38")}, "calcul faux")

    # --- montants des documents

    def montants(self, avant=None, apres=None, ou="prd"):
        textes = {"prd": self.prd, "modele": self.modele, "stories": self.stories}
        if avant:
            self.assertRegex(textes[ou], avant)
            textes[ou] = re.sub(avant, apres, textes[ou], count=1)
        return v.verifier_montants(**textes)

    def test_montant_apres_le_nom_d_un_lot(self):
        """« B2 173,91 » dit un lot et sa part, et non 2 173,91."""
        self.assertEqual(v.montants("A1, B1 et B2 173,91 €, C2 0,00 €, 2 173,91 € et -30,48 €"), [17391, 0, 217391, -3048])

    def test_montants_sans_defaut(self):
        self.assertEqual(self.montants(), [])

    def test_montants_chaque_cellule(self):
        """Une cellule fausse d'une table recalculée se voit, où qu'elle soit."""
        essais = 0
        for texte in (self.prd, self.modele):
            for _, entetes, lignes in v.tables(texte):
                if not {"Égalité", "Solde", "Minimum", "Nouvel appel", "Résultat"} & set(entetes):
                    continue
                self.assertEqual(list(v.verifier_table(entetes, lignes)), [])
                for ligne in lignes:
                    for i, case in enumerate(ligne):
                        if i and v.MONTANT.search(case) and entetes[i] != "Budget proposé":
                            faux = v.MONTANT.sub("777 777,77", case, count=1)
                            ligne[i] = faux
                            vus = list(v.verifier_table(entetes, lignes))
                            ligne[i] = case
                            self.assertTrue(vus, f"{entetes[i]} de « {ligne[0]} »")
                            essais += 1
        self.assertGreater(essais, 200)

    def test_ventes_de_l_exemple(self):
        """Les cas du PRD, refaits ici à la main pour deux d'entre eux."""
        def vente(confirmee):
            return v.Transfert("Nadia", "Ida", date(2027, 6, 15), date(2027, 6, 15), confirmee)

        # Cas 2 : 160,00 d'écart, 480,00 de roulement, 504,00 pour l'appel de 2028.
        x = v.simule([vente(date(2028, 3, 20))], v.CHARGES, date(2028, 3, 20))
        # L'écriture corrective de 2027 : deux appels, 1 008,00, et 4,38 de charges.
        self.assertEqual(x["corrections"], {2027: {"Nadia": 101238, "Ida": -101238}})
        self.assertEqual(x["soldes"], {"Nadia": 215638, "Ida": -199638})
        # Cas 1 : 165 jours sur 365 des 1 760,00 sont à Nadia, et trois appels de 504,00 passent.
        x = v.simule([vente(date(2028, 3, 10))], v.CHARGES, date(2028, 3, 20))
        self.assertEqual(x["ecarts"][2027], {"Nadia": 16438, "Ida": -438})
        self.assertEqual(x["corrections"], {})
        self.assertEqual(x["soldes"], {"Nadia": 215638, "Ida": -199638})

    def test_montants_tables_d_un_acte_appris(self):
        for nom, texte in (("prd", self.prd), ("modele", self.modele)):
            self.assertEqual(v.ventes_fausses(nom, texte), [])
        essais = 0
        for nom in ("prd", "modele"):
            texte = getattr(self, nom)
            for ligne, entetes, lignes in v.tables(texte):
                if not v.table_d_une_vente(entetes, lignes):
                    continue
                for rang, cases in enumerate(lignes):
                    for i, case in enumerate(cases[1:], 1):
                        for m in v.MONTANT.finditer(case):
                            faux = case[: m.start()] + "777,77" + case[m.end() :]
                            toutes = texte.splitlines()
                            numero = ligne + 1 + rang
                            self.assertIn(case, toutes[numero])
                            coupees = toutes[numero].split("|")
                            coupees[i + 1] = f" {faux} "
                            toutes[numero] = "|".join(coupees)
                            vus = v.ventes_fausses(nom, "\n".join(toutes))
                            self.assertNotEqual(vus, [], toutes[numero])
                            essais += 1
        self.assertGreater(essais, 50)

    def test_montants_cas_change(self):
        # Une date qui change un résultat : les soldes écrits ne suivent plus.
        for avant, apres in (
            (r"\| 3a \| 15 janvier 2028 \| 1er décembre 2027", "| 3a | 15 janvier 2028 | 1er janvier 2028"),
            (r"\| 5 \| (.*?) \| 20 mars 2029, 2027 et 2028 clos", r"| 5 | \1 | 20 mars 2028, 2027 clos"),
        ):
            # 2027 est clos en 3a : son écriture corrective suit la jouissance, comme l'écart en 3b.
            for x, y in {(avant, apres), (avant.replace("3a", "3b"), apres.replace("3a", "3b"))}:
                self.vu(self.montants(x, y), "(C8)")

    def test_montants_ecriture_corrective(self):
        """C19 : chaque montant d'une écriture corrective écrit en phrase se recalcule."""
        for juste, faux in (
            (r"1 008,00 €, et 4,38 € d'écart", "1 008,00 €, et 4,83 € d'écart"),
            (r"est de 1 144,00 € et", "est de 1 440,00 € et"),
            (r"celui d'Ida de -984,00 €", "celui d'Ida de 984,00 €"),
            (r"porter 872,77 €", "porter 872,07 €"),
            (r"non\s+795,62 €", "non 795,26 €"),
            (r"réclame 77,15 €", "réclame 77,51 €"),
            (r"rend 77,15 €", "rend 77,51 €"),
            (r"à 1 143,89 € dans les cas 2", "à 1 143,98 € dans les cas 2"),
            (r"à 169,86 € dans le cas 3a", "à 168,96 € dans le cas 3a"),
            (r"à 1 143,89 €\s+pour 2027", "à 1 143,98 € pour 2027"),
            (r"2 096,00 € pour 2028", "2 069,00 € pour 2028"),
        ):
            with self.subTest(juste):
                self.vu(self.montants(juste, faux), "écriture corrective")
        self.vu(self.montants(r"Les lignes\s+passent alors", "Les lignes sont"), "phrase d'une écriture")
        self.vu(self.montants(r"(\| 2 \| Nadia 160,00) \| [^|]*\|", r"\1 | aucune |"), "cas 2, lignes")

    def test_montants_ecarts_a_12500(self):
        for juste, faux in (("55,89", "55,90"), ("-135,89", "-135,80"), ("-80,00", "80,00"),
                            ("89,86", "98,86"), ("-169,86", "-169,68")):  # fmt: skip
            self.vu(self.montants(rf"(?<=[ ]){juste} €", f"{faux} €"), "12 500,00 € de charges")

    def test_montants_tables_d_une_vente_absentes(self):
        for avant, ou in (
            (r"\| En €, le soir du 20 mars 2028 \|", "prd"),
            (r"\| Cas \| Écart de 2027, en € \|", "prd"),
            (r"\| Cas \| Acte \|", "prd"),
            (r"\| Confirmation et écriture corrective le 20 mars \|", "prd"),
            (r"\| Confirmation \| 19 750,00 \|", "modele"),
            (r"\| Solde, en € \|", "modele"),
            (r"\| Écriture corrective, en € \|", "modele"),
        ):
            self.vu(self.montants(avant, avant.replace("\\", "").replace("| ", "| Autre, ", 1), ou), "absente")
        self.vu(self.montants(r"Avec 12 500,00 € de charges", "Avec plus de charges"), "absente")

    def test_montants_base_de_la_vente(self):
        # C8 : la base est le roulement permanent, jamais avec l'écart d'un exercice non clos.
        for ou in ("prd", "modele"):
            textes = {"prd": self.prd, "modele": self.modele}[ou]
            ligne = next(x for x in textes.splitlines() if "| Vente : 3 000,00 × 160" in x)
            faux = ligne.replace("3 000,00 ×", "4 000,00 ×").replace("480,00", "640,00")
            suite = textes.replace(ligne, faux)
            vus = v.verifier_montants(**{"prd": self.prd, "modele": self.modele, ou: suite}, stories="")
            self.vu(vus, "base de la vente fausse (C8)")

    def test_montants_cas_d_une_correction(self):
        """Les cas b, g, h, i et j de FR-043 : chaque montant et chaque nom compte."""
        self.assertEqual(list(v.cas_de_correction_faux(self.prd)), [])
        lignes = [x for x in self.prd.splitlines() if re.match(r" *\| [bghij]\. ", x)]
        self.assertEqual(len(lignes), 5)
        essais = 0
        for ligne in lignes:
            defauts = [
                ligne[: m.start()] + "777,77" + ligne[m.end() :] for m in v.MONTANT.finditer(ligne)
            ]
            debut, resultat = ligne.rsplit(" | ", 1)
            autre = {"Nadia": "Ida", "Ida": "Nadia"}
            defauts.append(f"{debut} | " + re.sub("Nadia|Ida", lambda m: autre[m[0]], resultat))
            for faux in defauts:
                vus = list(v.cas_de_correction_faux(self.prd.replace(ligne, faux)))
                self.vu(vus, f"cas {ligne.split('| ')[1][0]}")
                essais += 1
        self.assertGreater(essais, 20)

    def test_montants_cas_d_une_correction_changes(self):
        # La situation change, le résultat écrit ne suit plus.
        for avant, apres in (
            (r"(\| g\. .*?)15 juin 2027", r"\g<1>15 juillet 2027"),
            (r"(\| h\. .*?)15 juin 2028", r"\g<1>15 juin 2027"),
            (r"(\| i\. .*?)15 juin 2027", r"\g<1>15 juillet 2027"),
            (r"(\| i\. .*?)avant la clôture", r"\g<1>après la clôture"),
            (r"(\| j\. .*?)après la clôture", r"\g<1>avant la clôture"),
            (r"\| f\. [^\n]*\n", ""),
            (r"\| Situation \| Montants attendus \|", "| Cas | Montants attendus |"),
        ):
            with self.subTest(avant):
                self.vu(self.montants(avant, apres), "correction")

    def test_lectures_gardees(self):
        self.assertEqual(v.verifier_lectures(self.matrice_, self.archi), [])
        for lecture in v.LECTURES_GARDEES:
            ligne = next(x for x in self.matrice_.splitlines() if x.startswith(f"| {lecture} |"))
            for faux in (ligne.replace(", **gardée**", ""), ""):
                texte = self.matrice_.replace(ligne, faux)
                self.vu(v.verifier_lectures(texte, self.archi), f"« {lecture} »")
        ligne = next(x for x in self.matrice_.splitlines() if x.startswith("| Son propre vote |"))
        sans = self.matrice_.replace(ligne + "\n", "")
        self.vu(v.verifier_lectures(sans, self.archi), "expliquées")
        n = v.NOMBRES[len(v.LECTURES_GARDEES)]
        for matrice, archi in (
            (self.matrice_.replace(f"{n.capitalize()} lectures", "Douze lectures"), self.archi),
            (self.matrice_, self.archi.replace(f"{n} lectures", "douze lectures")),
        ):
            self.vu(v.verifier_lectures(matrice, archi), "douze lectures écrites")

    def test_lectures_comptees_dans_les_autres_pages(self):
        pages = v.lire_comptes(RACINE)
        n = v.NOMBRES[len(v.LECTURES_GARDEES)]
        self.assertEqual(v.verifier_lectures(self.matrice_, self.archi, pages), [])
        for nom, texte in pages:
            with self.subTest(page=nom):
                self.assertIn(f"{n} lectures", texte.lower())
                faux = re.sub(f"{n} lectures", "douze lectures", texte, flags=re.I)
                vus = v.verifier_lectures(self.matrice_, self.archi, [(nom, faux)])
                self.vu(vus, f"{nom} : douze lectures écrites")

    def test_montants_ecart_d_une_story(self):
        # C19 : ce qui est rendu est ce qui a été appelé, moins ce qui a été validé.
        faux = self.montants(
            r"1 000,00 € sont rendus aux lots, jamais\s+1 600,00 €",
            "1 600,00 € sont rendus aux lots, jamais 1 000,00 €",
            "stories",
        )
        self.vu(faux, "stories : 1600.00 rendus, 1000.00 attendus (C19)")
        sans = self.montants(r"€ sont rendus aux\s+lots", "€ reviennent aux lots", "stories")
        self.vu(sans, "stories : écart de clôture absent")

    def test_montants_tables_lues(self):
        for prd, vu in ((self.prd.replace("| Égalité |", "| Somme |"), "format a changé"),):
            modele = self.modele.replace("| Égalité |", "| Somme |")
            self.vu(v.verifier_montants(prd, modele, self.stories), vu)

    def test_montants_decales_ensemble(self):
        """L'écart et le solde bougent ensemble : l'addition reste juste, la règle non."""
        ecarts = self.montants(r"164,38 \| 164,38 \|", "174,38 | 174,38 |")
        self.vu(ecarts, "écart de clôture faux")

    def test_montants_geste_d_une_table(self):
        ecarts = self.montants(r"\| Nadia paie 504,00", "| Nadia paie 505,00")
        self.vu(ecarts, "la trésorerie bouge d'un autre montant")

    def test_montants_dont_reserve(self):
        self.vu(self.montants(r"504,00 €, dont", "505,00 €, dont"), "rapport faux")

    def test_montants_calcul_du_prd(self):
        self.vu(self.montants(r"/ 1 000 = 504,00", "/ 1 000 = 505,00"), "prd : calcul faux")

    def test_montants_frais_mal_attribues(self):
        ecarts = self.montants(
            r"(\| 6 \|.*?)Nadia doit", r"\g<1>Ida doit"
        )
        self.vu(ecarts, "« cas 6 » : frais extraordinaires mal attribués")

    def test_montants_d_une_story(self):
        self.stories += "\nAlors Nadia doit 1 234 567,89 €.\n"
        self.vu(self.montants(), "stories : montant 1234567.89 absent du PRD")

    def test_contrat_exemples_nommes(self):
        contenu = self.api["paths"]["/api/v1/acps/{acp}/ma-part"]["get"]["responses"]["200"]
        contenu = contenu["content"]["application/json"]
        self.acheteur()["entrees"][0]["inconnu"] = 1
        self.vu(v.verifier_contrat(self.api), "exemple non conforme")
        del self.acheteur()["entrees"][0]["inconnu"]
        contenu["example"] = self.acheteur()
        self.vu(v.verifier_contrat(self.api), "« example » et « examples »")
        del contenu["example"]
        contenu["examples"] = {}
        self.vu(v.verifier_contrat(self.api), "pas d'exemple")

    def test_exemples_iban(self):
        self.exemple("POST /acps/{acp}/charges")["iban"] = "BE68539007547035"
        self.vu(self.exemples(), "IBAN BE68539007547035")

    def test_exemples_communication(self):
        x = self.exemple("GET /acps/{acp}/appels", "200")["elements"][0]
        x["communication"] = "+++000/0000/01918+++"
        self.vu(self.exemples(), "communication +++000/0000/01918+++")

    def test_exemples_refus_sans_regle(self):
        self.exemple("POST /acps/{acp}/budgets", "403")["regle"] = "M99"
        self.vu(self.exemples(), "règle M99 inconnue")

    def test_exemples_champ_refuse_inconnu(self):
        refus = next(
            r["content"]["application/json"]["example"]
            for _, op in v.operations(self.api)
            for r in op["responses"].values()
            if r.get("content", {}).get("application/json", {}).get("example", {}) != {}
            and isinstance(r["content"]["application/json"]["example"], dict)
            and r["content"]["application/json"]["example"].get("code") == "champ_invalide"
        )
        refus["champ"] = "nulle.part"
        self.vu(self.exemples(), "champ nulle.part")

    def test_exemples_droit_inconnu(self):
        self.exemple("GET /acps/{acp}", "200")["droits"].append("tout_faire")
        self.vu(self.exemples(), "droit tout_faire")

    def test_exemples_convocation(self):
        x = self.exemple("POST /acps/{acp}/assemblees/{assemblee}/convocation")
        x["envoyees_par_courriel"] += 1
        self.vu(self.exemples(), "convocation : courriels")

    def test_exemples_convocation_papier(self):
        self.exemple("POST /acps/{acp}/assemblees/{assemblee}/convocation")["a_recommander"] = []
        self.vu(self.exemples(), "convocation : papier")

    def test_exemples_disparu(self):
        x = self.exemple("POST /acps/{acp}/budgets")
        x.pop("lignes")
        self.vu(self.exemples(), "budget : illisible")

    def test_part_a_la_date_de_sa_charge(self):
        # Une part porte la date et la période de sa charge, partout où le contrat montre les deux.
        faux = {"date": "2027-02-02", "periode_debut": "2027-01-02", "periode_fin": "2027-02-28"}
        for route, code in (("POST /acps/{acp}/charges", "201"), ("GET /acps/{acp}/ma-part", "200")):
            for champ, valeur in faux.items():
                with self.subTest(route=route, champ=champ):
                    self.setUp()
                    self.exemple(route, code)["parts"][0][champ] = valeur
                    self.vu(self.exemples(), "charge : date et période")

    def test_part_sans_la_periode_de_sa_charge(self):
        part = self.exemple("GET /acps/{acp}/ma-part", "200")["parts"][0]
        del part["periode_debut"], part["periode_fin"]
        self.vu(self.exemples(), "charge : date et période")

    def test_part_a_moitie_datee(self):
        # La même moitié partout : seule la règle « les deux ensemble » le voit.
        for _, x in v.objets_des_exemples(self.api):
            x.pop("periode_fin", None) if "fournisseur" in x or "charge" in x else None
        self.vu(self.exemples(), "« periode_debut » et « periode_fin » vont ensemble")

    def test_part_d_une_charge_non_montree(self):
        # Le vendeur et l'acheteur lisent la même charge : les mêmes dates.
        self.vendeur()["parts"][0]["date"] = "2027-12-30"
        self.vu(self.exemples(), "charge : date et période")

    def test_partage_sur_la_periode_de_la_charge(self):
        # C13 : la période de la charge partage, pas l'année. Mêmes dates des deux côtés.
        for x in (self.vendeur(), self.acheteur()):
            x["parts"][0]["periode_debut"] = "2027-07-01"
        self.vu(self.exemples(), "charge : partage de A2 : 79562 écrit, 0 attendu")

    def test_charge_sans_periode_a_qui_jouissait(self):
        # C13 : sans période, elle va entière à qui jouissait du lot à sa date.
        for x in (self.vendeur(), self.acheteur()):
            part = x["parts"][0]
            del part["periode_debut"], part["periode_fin"]
            part["date"] = "2027-06-14"
        vus = self.exemples()
        self.vu(vus, "charge : partage de A2 : 79562 écrit, 176000 attendu")
        self.vu(vus, "charge : partage de A2 : 96438 écrit, 0 attendu")

    # Courriel saisi par l'administratrice (A5, S4, S5)

    def inscrire(self):
        return self.api["paths"]["/api/v1/personnes"]["post"]

    def refus(self, statut):
        return self.inscrire()["responses"][statut]["content"]["application/json"]["examples"]

    def test_exemples_exiges(self):
        for route, attendus in v.EXEMPLES_EXIGES.items():
            for ou in attendus:
                with self.subTest(route=route, ou=ou):
                    self.setUp()
                    ops = {v.court(r): op for r, op in v.operations(self.api)}
                    statut, nom = ou.split()
                    noeud = (
                        ops[route]["requestBody"] if statut == "demande"
                        else ops[route]["responses"][statut]
                    )  # fmt: skip
                    del noeud["content"]["application/json"]["examples"][nom]
                    self.vu(v.verifier_contrat(self.api), f"{route} : exemple « {nom} » attendu")

    # Règles du 27/12/2026 : le mandat échu et les points non tranchés

    def test_urgence_seulement_pour_convoquer(self):
        for nom in ("ChargeDemande", "Charge", "PaiementDemande", "ValidationDemande"):
            with self.subTest(nom):
                self.setUp()
                self.api["components"]["schemas"][nom]["properties"]["motif_urgence"] = {"type": "string"}
                self.vu(v.verifier_contrat(self.api), f"schéma {nom} : « motif_urgence »")

    def test_remise_ouverte_au_syndic_sortant(self):
        refus = self.op(v.REMISE)["responses"]["403"]["content"]["application/json"]
        x = refus.pop("example", None) or next(iter(refus["examples"].values()))["value"]
        refus["examples"] = {"mandat_echu": {"value": {**x, "raison": "mandat_echu"}}}
        self.vu(v.verifier_contrat(self.api), "la remise reste ouverte au syndic sortant (M3)")

    def test_vente_du_lot_sans_montant(self):
        lue = self.api["components"]["schemas"]["VenteDuLot"]["properties"]
        lue["ecritures_correctives"] = {"type": "array", "items": {"type": "string"}}
        self.vu(v.verifier_contrat(self.api), "l'administratrice ne lit aucun montant (S1)")

    def avertissement(self, route, cas=None):
        exemples = self.op(route)["responses"]["409"]["content"]["application/json"]["examples"]
        return exemples[cas or v.AVERTISSEMENTS[route][0]]["value"]

    def test_avertissements_sur_chaque_route(self):
        self.assertEqual(len(v.AVERTISSEMENTS), 26)
        self.assertEqual(len(v.AVERTISSEMENTS_D_ABORD), 1)
        for route, (cas, acte) in (*v.AVERTISSEMENTS_D_ABORD.items(), *v.AVERTISSEMENTS.items()):
            with self.subTest(route=route, cas=cas):
                self.setUp()
                x = self.avertissement(route, cas)
                a = x["avertissement"]
                phrase = a["situations"][0]["phrase"]
                autre = "reprise" if cas != "reprise" else "litige"
                for objet, champ, valeur, dit in (
                    (x, "message", "Attention.", "le message n'est pas celui de tous"),
                    (x, "raison", autre, "un 409, et sa raison"),
                    (x, "code", "etat_change", "le code et le champ vont ensemble"),
                    (a, "empreinte", "abc", "rien à renvoyer pour dire ce qu'on a lu"),
                    (a, "situations", [], "situations d'un autre cas"),
                    (a, "situations", [{"situation": "autre", "phrase": phrase}], "situations d'un autre cas"),
                    (a["situations"][0], "phrase", f"{phrase} Sûr ?", "changée"),
                    (a, "situations", a["situations"] * 2, "le plus grave d'abord, une fois chacun"),
                ):
                    bon, objet[champ] = objet[champ], valeur
                    self.vu(list(v.avertissements_mal_dits(self.api)), dit)
                    objet[champ] = bon
                self.assertEqual(list(v.avertissements_mal_dits(self.api)), [])
                del self.op(route)["responses"]["409"]["content"]["application/json"]["examples"][cas]
                self.vu(v.verifier_contrat(self.api), f"{route} : avertissement {cas} attendu, aucun")
                del self.api["components"]["schemas"][acte]["properties"]["avertissements"]
                self.vu(list(v.avertissements_mal_dits(self.api)), f"sa trace ne se lit pas avec l'acte, {acte}")

    def test_le_plus_grave_d_abord(self):
        x = next(
            self.avertissement(r)["avertissement"]
            for r in v.AVERTISSEMENTS
            if len(self.avertissement(r)["avertissement"]["situations"]) > 1
        )
        x["situations"].reverse()
        self.vu(v.verifier_contrat(self.api), "le plus grave d'abord")

    def test_avertissement_sans_moyen_de_continuer(self):
        for schema in self.api["components"]["schemas"].values():
            schema.get("properties", {}).pop("avertissement_lu", None)
        vus = v.verifier_contrat(self.api)
        for route, (cas, _) in (*v.AVERTISSEMENTS_D_ABORD.items(), *v.AVERTISSEMENTS.items()):
            self.vu(vus, f"{route} : avertissement {cas} : rien pour dire qu'il est lu")

    def test_avertissement_hors_de_la_liste(self):
        x = self.avertissement("POST /acps/{acp}/appels")
        ailleurs = self.op("POST /personnes")["responses"]["409"]["content"]["application/json"]
        ailleurs.pop("example", None)
        ailleurs["examples"] = {x["raison"]: {"value": x}}
        self.vu(v.verifier_contrat(self.api), "POST /personnes : avertissement hors de la liste du modèle")

    def test_liste_des_avertissements_fermee(self):
        schemas = self.api["components"]["schemas"]
        schemas["SituationAvertie"]["enum"].append("autre")
        schemas["CasAvertissement"]["enum"].append("autre")
        vus = v.verifier_contrat(self.api)
        self.vu(vus, "les situations du contrat ne sont pas celles de la liste")
        self.vu(vus, "schéma CasAvertissement : la liste des avertissements est fermée")

    def test_phrases_qui_nomment(self):
        """§ 13, règle 7 : ni un paramètre de personne, ni un nom, à l'écran comme dans la trace."""
        route = f"{v._SEANCE}/proces-verbal/signature"
        modele = lambda: self.api["components"]["schemas"]["Avertissement"]["x-cas"]["pv_a_la_place"]  # noqa: E731
        ecran = lambda: self.avertissement(route, "pv_a_la_place")["avertissement"]  # noqa: E731
        trace = lambda: self.exemple(route, "200", "a_la_place")["avertissements"][0]  # noqa: E731
        for lue, texte, attendu in (
            (modele, "Vous déclarez que {personne} ne peut plus déposer ce PV.", "un paramètre nomme"),
            (modele, "Vous déclarez que {nom_de_qui_a_convoque} ne peut plus.", "un paramètre nomme"),
            (ecran, "Vous déclarez que Paul Exemple ne peut plus déposer ce PV.", "la phrase nomme"),
            (trace, "Vous déclarez que Paul ne peut plus déposer ce PV.", "la phrase nomme"),
        ):
            with self.subTest(texte):
                self.setUp()
                self.assertEqual(list(v.phrases_qui_nomment(self.api)), [])
                lue()["situations"][0]["phrase"] = texte
                self.vu(self.exemples(), attendu)

    def test_phrase_d_avertissement(self):
        for ajout, dit in (
            (" {montant}", "cite montant"),
            (" {nom}", "cite nom"),
            (" L'exercice est clos.", "n'est pas un mot de l'écran"),
        ):
            with self.subTest(ajout):
                self.setUp()
                cas = self.api["components"]["schemas"]["Avertissement"]["x-cas"]["remise"]
                cas["situations"][0]["phrase"] += ajout
                self.vu(v.verifier_contrat(self.api), dit)

    def test_avertissements_du_modele(self):
        self.assertEqual(v.verifier_avertissements(self.api, self.modele), [])
        ligne = next(x for x in self.modele.splitlines() if x.startswith("| Déclarer la remise du dossier |"))
        neuve = "| Peindre la façade | sans nuancier |"
        self.vu(v.verifier_avertissements(self.api, self.modele.replace(ligne, f"{ligne}\n{neuve}")), "pas au contrat")
        self.vu(v.verifier_avertissements(self.api, self.modele.replace(f"{ligne}\n", "")), "n'est pas au modèle")
        self.vu(v.verifier_avertissements(self.api, ""), "table des avertissements illisible")
        cas = self.api["components"]["schemas"]["Avertissement"]["x-cas"]["remise"]
        cas["situations"][0]["modele"] = "autre chose"
        self.vu(v.verifier_avertissements(self.api, self.modele), "au contrat, ")

    def test_mentions_du_modele(self):
        mots = self.api["components"]["schemas"]["Mention"]["x-mots"]
        mots["sans_piece"] = "sans aucune preuve"
        self.vu(v.verifier_avertissements(self.api, self.modele), "« sans aucune preuve » : absente du modèle")
        mots["autre"] = "sans pièce"
        self.vu(v.verifier_avertissements(self.api, self.modele), "chacune a son mot")

    def test_refus_hors_des_cinq_cas(self):
        def cas():
            return self.api["components"]["schemas"]["Refus"]["x-cas-de-refus"]

        def averti_et_refuse():
            route = "POST /acps/{acp}/passations/{passation}/remise"
            x = next(iter(self.op(route)["responses"]["422"]["content"]["application/json"]["examples"].values()))
            x["value"]["raison"] = self.avertissement(route)["avertissement"]["situations"][0]["situation"]

        for change, dit in (
            (lambda: cas()["1"].remove("titre"), "refus « titre » hors des cinq cas"),
            (lambda: cas()["2"].append("titre"), "dans deux cas à la fois, titre"),
            (lambda: cas()["4"].append("couleur"), "que rien ne montre : couleur"),
            (lambda: cas().update({"6": []}), "les cinq cas du modèle, et eux seuls"),
            (lambda: self.refus("422")["compte_ouvert"]["value"].pop("raison"), "sans dire sa raison"),
            (averti_et_refuse, "avertit, et refuse aussi"),
        ):
            with self.subTest(dit):
                self.setUp()
                change()
                self.vu(v.verifier_contrat(self.api), dit)

    def test_oubli_redevenu_un_refus(self):
        for nom, champs in v.SANS_BLOQUER.items():
            for champ in champs:
                with self.subTest(schema=nom, champ=champ):
                    self.setUp()
                    self.api["components"]["schemas"][nom].setdefault("required", []).append(champ)
                    self.vu(list(v.oublis_refuses(self.api)), f"schéma {nom} : sans « {champ} », l'acte serait refusé")
        self.vu(v.verifier_contrat(self.api), "l'acte serait refusé (A2, A3)")

    def test_envoi_trop_lent_trop_grand_ou_d_un_autre_format(self):
        ecriture, lecture = "POST /acps/{acp}/charges", "GET /acps/{acp}/charges"
        for statut in v.ENVOIS:
            self.setUp()
            del self.op(ecriture)["responses"][statut]
            self.vu(v.verifier_contrat(self.api), f"{ecriture} : réponse {statut} commune attendue")
        self.setUp()
        self.op(lecture)["responses"]["413"] = {"$ref": "#/components/responses/DemandeTropLourde"}
        del self.op(lecture)["responses"]["408"]
        vus = v.verifier_contrat(self.api)
        self.vu(vus, f"{lecture} : réponse 413 de trop")
        self.vu(vus, f"{lecture} : réponse 408 commune attendue")

    def test_exemple_exige_avec_un_autre_code(self):
        self.refus("422")["compte_ouvert"]["value"]["code"] = "champ_invalide"
        self.vu(v.verifier_contrat(self.api), "« compte_ouvert » : code regle_non_respectee attendu")

    def test_identifiant_sans_nom(self):
        lot = self.api["components"]["schemas"]["Lot"]["properties"]
        lot["mandataire"] = {"type": "string", "format": "uuid"}
        self.vu(v.verifier_contrat(self.api), "mandataire : un identifiant sans nom")

    def test_commune_hors_de_la_recherche(self):
        fiche = self.api["components"]["schemas"]["FicheModifiee"]["properties"]
        fiche["commune"] = {"type": "string", "example": "Bruxelles"}
        self.vu(v.verifier_contrat(self.api), "la commune ne se lit que dans « GET /personnes »")

    def test_panne_sans_reponse_commune(self):
        del self.op("GET /acps/{acp}/lots")["responses"]["503"]
        self.vu(v.verifier_contrat(self.api), "/acps/{acp}/lots : pas de réponse 503 commune")

    def test_refus_sans_sa_raison(self):
        op = self.op("POST /acps/{acp}/pieces")
        exemples = op["responses"]["422"]["content"]["application/json"]["examples"]
        del exemples["trop_lourd"]["value"]["raison"]
        self.vu(v.verifier_contrat(self.api), "la raison du refus « trop_lourd » manque ou diffère")
        exemples["trop_lourd"]["value"]["raison"] = "type_refuse"
        self.vu(v.verifier_contrat(self.api), "la raison du refus « trop_lourd » manque ou diffère")

    def test_refus_en_mots_de_comptable(self):
        for mot in ("Cet exercice est clos", "La reprise manque", "L'IBAN diffère", "On clôt en mars"):
            with self.subTest(mot):
                self.setUp()
                op = self.op("GET /acps/{acp}/preuve")
                op["responses"]["403"]["content"]["application/json"]["example"]["message"] = mot
                self.vu(v.verifier_contrat(self.api), "n'est pas un mot de l'écran")

    def test_refus_qui_ne_designe_pas_son_champ(self):
        op = self.op("GET /acps/{acp}/lots")
        refus = op["responses"]["422"]["content"]["application/json"]["example"]
        refus["champ"] = "jour"
        self.vu(self.exemples(), "champ jour absent de la demande")
        del refus["champ"]
        self.vu(self.exemples(), "champ_invalide sans son champ")

    def test_courriel_connu_dit_a_un_autre(self):
        # Avant de savoir qui demande, puis sur une route d'une autre personne.
        dit = "Une autre fiche porte déjà ce courriel."
        self.refus("403")["titre_insuffisant"]["value"]["message"] = dit
        self.vu(v.verifier_contrat(self.api), "POST /personnes [403] : dit qu'un courriel est connu")
        self.setUp()
        moi = self.api["paths"]["/api/v1/moi/coordonnees"]["put"]["responses"]["422"]
        moi["content"]["application/json"]["example"]["message"] = "Ce courriel est déjà utilisé."
        self.vu(v.verifier_contrat(self.api), "PUT /moi/coordonnees [422] : dit qu'un courriel")

    def test_refus_qui_recopie_un_courriel(self):
        self.refus("422")["courriel_deja_pris"]["value"]["message"] += " nadia@exemple.invalid"
        self.vu(v.verifier_contrat(self.api), "POST /personnes [422] : montre un courriel")

    def test_geste_sur_le_courriel_change_la_fiche(self):
        for nom in ("CourrielDeFiche", "RetraitDeCourriel"):
            self.setUp()
            schema = self.api["components"]["schemas"][nom]
            schema["properties"]["adresse"] = {"type": "string", "maxLength": 500}
            self.vu(v.verifier_contrat(self.api), f"schéma {nom} : adresse en trop")

    def test_geste_sur_le_courriel_mal_forme(self):
        for nom in ("CourrielDeFiche", "RetraitDeCourriel"):
            for champ in ("personne", "version"):
                self.setUp()
                self.api["components"]["schemas"][nom]["required"].remove(champ)
                self.vu(v.verifier_contrat(self.api), f"schéma {nom} : {champ} doit être obligatoire")

    def test_annonce_a_poster_ailleurs(self):
        # La réponse du geste, et elle seule : ni la recherche, ni l'inscription.
        for nom in ("Personne", "PersonneTrouvee"):
            fiche = self.api["components"]["schemas"][nom]
            fiche["properties"]["annonce_a_poster"] = {"$ref": "#/components/schemas/AnnonceAPoster"}
        ecarts = v.verifier_contrat(self.api)
        self.vu(ecarts, "GET /personnes [200] : montre l'annonce à poster")
        self.vu(ecarts, "POST /personnes [201] : montre l'annonce à poster")

    def test_annonce_a_poster_absente(self):
        fiche = self.api["components"]["schemas"]["FicheModifiee"]
        del fiche["properties"]["annonce_a_poster"]
        self.vu(v.verifier_contrat(self.api), "POST /personnes [200] : ne rend pas l'annonce à poster")

    def annonce(self, nature):
        contenu = self.api["paths"]["/api/v1/acps/{acp}/annonces"]["get"]["responses"]["200"]
        exemples = contenu["content"]["application/json"]["examples"].values()
        return next(x for e in exemples for x in e["value"]["elements"] if x["nature"] == nature)

    def test_annonce_du_courriel(self):
        for change, attendu in (
            ({"courriel": "envoye"}, "se poste"),
            ({"a_poster": []}, "une seule personne"),
            ({"texte": "Courriel remplacé par omar@exemple.invalid."}, "montre un courriel"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.annonce("courriel_modifie").update(change)
                self.vu(self.exemples(), f"annonce courriel_modifie : {attendu}")

    def test_nature_d_annonce_retiree(self):
        for nature in v.ANNONCES:
            self.setUp()
            natures = self.api["components"]["schemas"]["Annonce"]["properties"]["nature"]
            natures["enum"].remove(nature)
            self.vu(self.exemples(), f"annonce {nature} : absente du contrat")

    def test_code_cite_absent_du_contrat(self):
        def codes(texte):
            return v.verifier_codes(self.api, {"architecture.md": texte})

        self.vu(codes("sinon 409 constat_remplace, et rien ne change"), "409 constat_remplace")
        self.vu(codes("refusé (`deja_confirmee`)"), "« deja_confirmee » est un nom d'exemple")
        self.vu(codes("il reçoit 422 `inconnu_au_contrat`"), "422 inconnu_au_contrat")
        self.vu(codes("il reçoit 404 `etat_change`"), "404 etat_change")
        self.assertEqual(codes("409 `etat_change`, 422, avec l'article ; 403 code_recent_requis"), [])

    # Gestes sensibles (FR-003) et adresse d'une fiche (A5, S4)

    def securite(self):
        return (RACINE / "docs/conception/securite.md").read_text(encoding="utf-8")

    def sensibles(self, prd=None, securite=None, matrice=None):
        return v.verifier_gestes_sensibles(
            self.api, prd or self.prd, securite or self.securite(), matrice or self.matrice_
        )

    def test_nombre_de_gestes_sensibles(self):
        for quoi, texte, nom in (
            ("securite", self.securite(), "securite.md, § 6"),
            ("matrice", self.matrice_, "matrice"),
        ):
            for faux in ("treize routes", "des routes"):
                with self.subTest(quoi=quoi, faux=faux):
                    self.assertIn("quinze routes", texte)
                    vus = self.sensibles(**{quoi: texte.replace("quinze routes", faux)})
                    self.vu(vus, f"{nom} : ")

    def op(self, route):
        return next(op for r, op in v.operations(self.api) if v.court(r) == route)

    def test_geste_sensible_sans_son_refus(self):
        routes = sorted({r for rs in v.GESTES_SENSIBLES.values() for r in rs})
        self.assertEqual(len(routes), 15)
        for route in routes:
            with self.subTest(route=route):
                self.setUp()
                contenu = self.op(route)["responses"]["403"]["content"]["application/json"]
                del contenu["examples"]["code_recent"]
                self.vu(self.sensibles(), f"{route} : exemple « code_recent » attendu (403)")

    def test_code_recent_pour_un_seul_geste(self):
        """A5 : remplacer un litige demande un code. L'inscrire, ou inscrire sa fin, n'en demande pas."""
        route = "POST /acps/{acp}/litiges"

        def dite(ancien, neuf):
            op = self.op(route)
            self.assertIn(ancien, op["description"])
            op["description"] = op["description"].replace(ancien, neuf)

        def refus(message):
            contenu = self.op(route)["responses"]["403"]["content"]["application/json"]
            contenu["examples"]["code_recent"]["value"]["message"] = message

        for change, attendu in (
            (lambda: dite("Remplacer un litige est", "Inscrire ou remplacer un litige est"), "et rien d'autre"),
            (lambda: dite("Le syndic seul.", "Le syndic seul, avec un code de moins de quinze minutes."), "et rien d'autre"),
            (lambda: dite(" n'en demande pas (A5)", " en demande un (A5)"), "ne dit pas « Inscrire un litige"),
            (lambda: dite("sa fin, ou", "ou"), "ne dit pas « Inscrire un litige"),
            (lambda: refus("Inscrire un litige demande un code."), "le refus du code nomme « Remplacer un litige »"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.assertEqual(self.sensibles(), [])
                change()
                self.vu(self.sensibles(), attendu)

    def test_partie_adverse_mal_refusee(self):
        """C15 : la même phrase sur les deux routes, avant toute lecture des charges."""
        for route, debut, milieu in (
            ("POST /acps/{acp}/litiges", "titre, ", "partie adverse, code"),
            ("POST /acps/{acp}/charges", "le titre, ", "puis la partie adverse"),
        ):
            refus = lambda r=route: self.exemple(r, "403", "syndic_partie_adverse")  # noqa: E731

            def dite(ancien, neuf, r=route):
                op = self.op(r)
                self.assertIn(ancien, op["description"])
                op["description"] = op["description"].replace(ancien, neuf)

            for change, attendu in (
                (lambda: refus().update(message="Vous êtes cité."), "« Vous êtes partie adverse"),
                (lambda: refus().update(action="Retirez la facture."), "« Vous êtes partie adverse"),
                (lambda: refus().update(champ="charges"), "le refus ne nomme aucun champ"),
                (lambda: dite(milieu, "x"), "l'ordre des refus : "),
                (lambda: dite(debut, ""), "l'ordre des refus : "),
            ):
                with self.subTest(route=route, attendu=attendu):
                    self.setUp()
                    change()
                    self.vu(self.exemples(), attendu)
        self.setUp()
        op = self.op("POST /acps/{acp}/litiges")
        self.assertIn("code récent, le rôle, puis", op["description"])
        op["description"] = op["description"].replace("code récent, le rôle, puis", "code récent, puis")
        self.vu(self.exemples(), "l'ordre des refus : ")
        self.setUp()
        autre = self.modele.replace("Vous êtes partie", "Vous êtes, partie")
        self.vu(list(v.partie_adverse_mal_refusee(self.api, autre)), "la phrase n'est plus celle du modèle")

    def test_decisions_attaquees_mal_dites(self):
        """C15, G17 : facultative, bornée, lue par tous ceux qui lisent le litige."""
        schemas = lambda nom: self.api["components"]["schemas"][nom]  # noqa: E731
        lue = lambda: self.exemple("GET /acps/{acp}/litiges", "200", "partie_adverse")["elements"][0]  # noqa: E731
        for change, attendu in (
            (lambda: schemas("LitigeDemande")["properties"].pop("decisions_attaquees"), "schéma LitigeDemande : "),
            (lambda: schemas("Litige")["properties"]["decisions_attaquees"].pop("maxItems"), "schéma Litige : "),
            (lambda: schemas("LitigeDemande")["required"].append("decisions_attaquees"), "exigé : ne pas la citer"),
            (lambda: lue().pop("decisions_attaquees"), "se lit comme pour les autres"),
            (lambda: lue().update(decisions_attaquees=["autre"]), "se lit comme pour les autres"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.assertEqual([], list(v.decisions_attaquees_mal_dites(self.api)))
                change()
                self.vu(list(v.decisions_attaquees_mal_dites(self.api)), attendu)

    def test_votes_retenus_mal_dits(self):
        """G17 : le jour où un litige cesse de retenir les votes, lu sur ce litige seul."""
        schemas = lambda nom: self.api["components"]["schemas"][nom]  # noqa: E731

        def lu(nom, rang=0):
            return self.exemple("GET /acps/{acp}/litiges", "200", nom)["elements"][rang]

        def ligne(nom, rang=0):
            return lu(nom, rang)["votes_retenus"][0]

        def jour(nom, le, rang=0):
            return lambda: ligne(nom, rang).update(dernier_jour=le)

        def tait(marque, objet, nom):
            objet[nom]["description"] = objet[nom]["description"].replace(marque, "")

        def dans_la_vente():
            next(x for ou, x in v.objets_des_exemples(self.api) if "/ventes" in ou).update(votes_retenus=[])

        def corrige_le_jugement():
            """Un second jugement, sur le même litige : le mois part toujours du premier."""
            x = lu("fin_corrigee")
            neuf = {**x["jugements"][0], "identifiant": "neuf", "depose_le": "2027-12-20T10:00:00+01:00"}
            x["jugements"][0].update(etat="remplace", remplace_par="neuf")
            x["jugements"].append(neuf)

        plus_tard = "Le terme ordinaire vaut s'il est plus tard."
        for change, attendu in (
            (lambda: tait(plus_tard, schemas("Litige")["properties"], "votes_retenus"), "le terme ordinaire vaut"),
            (lambda: schemas("Litige")["properties"].pop("votes_retenus"), "le terme ordinaire vaut"),
            (lambda: schemas("Litige")["required"].append("votes_retenus"), "peut ne rien retenir"),
            (lambda: tait("« votes_retenus »", schemas("DossierVente")["properties"], "litiges"), "se dit absent"),
            (dans_la_vente, "ne se lit que sur les litiges"),
            (lambda: lu("conseil", 1).pop("decisions_attaquees"), "ne vise aucune assemblée"),
            (lambda: lu("recours", 1)["votes_retenus"].append(ligne("recours", 1)), "se dit une fois"),
            (lambda: lu("litige_corrige").update(votes_retenus=[ligne("litige_corrige", 1)]), "remplacé, il ne dit"),
            (
                lambda: lu("assemblee_plus_visee", 1).update(
                    decisions_attaquees=["x"], votes_retenus=[{**ligne("assemblee_plus_visee"), "en_cours": True}]
                ),
                "remplacé, il ne dit",
            ),
            (lambda: lu("assemblee_plus_visee")["votes_retenus"].append({"assemblee": "y", "en_cours": True}), "il ne dit"),
            (jour("conseil", "2027-12-16", 1), "votes retenus : "),
            (jour("fin_corrigee", "2027-12-10"), "votes retenus : "),
            (jour("recours", "2028-02-01", 1), "votes retenus : "),
            (lambda: lu("assemblee_plus_visee").pop("votes_retenus"), "après une fin et après un remplacement"),
            (lambda: lu("partie_adverse").pop("votes_retenus"), "se lit comme pour les autres"),
            (jour("partie_adverse", "2027-12-16"), "se lit comme pour les autres"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.assertEqual([], list(v.votes_retenus_mal_dits(self.api)))
                change()
                self.vu(list(v.votes_retenus_mal_dits(self.api)), attendu)
        self.setUp()
        corrige_le_jugement()
        self.assertEqual([], list(v.votes_retenus_mal_dits(self.api)))

    def test_mois_apres(self):
        """G17 : si le jour manque dans le mois d'arrivée, c'est le dernier jour de ce mois."""
        for jour, nombre, attendu in (
            ("2027-03-12", 5, "2027-08-12"),
            ("2027-09-30", 5, "2028-02-29"),
            ("2027-07-31", 5, "2027-12-31"),
            ("2027-03-12", 12, "2028-03-12"),
        ):
            self.assertEqual(str(v.mois_apres(v.date.fromisoformat(jour), nombre)), attendu)

    def test_fin_des_votes_mal_dite(self):
        """G17, FR-045 : l'annonce du modèle, à une personne ; mes votes, avec leur fin."""
        annonce = lambda: self.lu("nature", lambda x: x["nature"] == "pv_pas_transmis")  # noqa: E731
        vote = lambda: self.lu("garde_jusqu_au")  # noqa: E731
        retenu = lambda: self.lu("retenu_par_un_litige")  # noqa: E731
        usage = lambda sorte: self.lu("sorte", lambda x: x["sorte"] == sorte)  # noqa: E731
        nature = lambda: self.api["components"]["schemas"]["Annonce"]["properties"]["nature"]  # noqa: E731

        def dite(ancien, neuf):
            debut, marque, fin = nature()["description"].partition("« pv_pas_transmis »")
            self.assertIn(ancien, fin)
            nature()["description"] = debut + marque + fin.replace(ancien, neuf)

        for change, attendu in (
            (lambda: annonce().update(texte="Le PV manque."), "le texte n'est pas celui du modèle"),
            (lambda: annonce().update(a_poster=[]), "jamais à poster par d'autres"),
            (lambda: annonce().update(en_tete=False), "jusqu'à la veille de l'effacement"),
            (lambda: annonce().update(en_tete_jusqu_au="2028-03-13"), "jusqu'à la veille de l'effacement"),
            (lambda: dite("tient la séance", "préside"), "à défaut le syndic, à défaut l'administratrice"),
            (lambda: dite("le syndic en fonction", "le conseil"), "à défaut le syndic, à défaut l'administratrice"),
            (lambda: vote().update(garde_jusqu_au="2027-08-11"), "cinq mois au moins"),
            (lambda: vote().pop("garde_jusqu_au"), "un vote dit sa fin, ou le litige"),
            (lambda: retenu().update(garde_jusqu_au="2027-08-12"), "un vote dit sa fin, ou le litige"),
            (lambda: usage("assemblees").update(duree="La vie de l'ACP."), "lecteurs et durée à part"),
            (lambda: usage("assemblees").update(lecteurs="Les copropriétaires."), "lecteurs et durée à part"),
            (lambda: usage("litiges").update(lecteurs="Les copropriétaires."), "lisent d'un litige"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.assertEqual([], list(v.fin_des_votes_mal_dite(self.api, self.modele)))
                change()
                self.vu(list(v.fin_des_votes_mal_dite(self.api, self.modele)), attendu)
        self.setUp()
        self.vu(list(v.fin_des_votes_mal_dite(self.api, "")), "est introuvable")

    def test_geste_sensible_avec_un_autre_code(self):
        contenu = self.op("POST /depannages")["responses"]["403"]["content"]["application/json"]
        contenu["examples"]["code_recent"]["value"]["code"] = "titre_insuffisant"
        self.vu(self.sensibles(), "POST /depannages : exemple « code_recent » : code code_recent_requis")

    def test_geste_sensible_que_la_description_tait(self):
        op = self.op("POST /depannages")
        op["description"] = op["description"].replace("quinze minutes", "un moment")
        self.vu(self.sensibles(), "POST /depannages : la description ne dit pas")

    def test_geste_sensible_ajoute_au_prd(self):
        prd = self.prd.replace("ouvrir un dépannage, changer", "ouvrir un dépannage, rêver, changer")
        self.vu(self.sensibles(prd=prd), "FR-003 : « rêver » sans route connue")

    def test_geste_sensible_retire_du_prd(self):
        prd = self.prd.replace("ouvrir un dépannage, changer", "changer")
        self.vu(self.sensibles(prd=prd), "FR-003 : « ouvrir un dépannage » absent de la liste")

    def test_code_recent_exige_hors_de_la_liste(self):
        contenu = self.op("POST /acps")["responses"]["403"]["content"]["application/json"]
        contenu.pop("examples", None)
        contenu["example"] = {"code": "code_recent_requis", "message": "x", "action": "y"}
        self.vu(self.sensibles(), "POST /acps : code récent exigé, hors de la liste de FR-003")

    def test_table_de_securite_incomplete(self):
        lignes = self.securite().splitlines()
        sans = "\n".join(x for x in lignes if not x.endswith("| `POST /depannages` |"))
        self.vu(self.sensibles(securite=sans), "securite.md : POST /depannages absent")
        trop = self.securite().replace("| `POST /depannages` |", "| `POST /acps` |")
        self.vu(self.sensibles(securite=trop), "securite.md : POST /acps en trop")

    def test_geste_sur_l_adresse(self):
        self.api["components"]["schemas"]["AdresseDeFiche"]["properties"]["courriel"] = {
            "type": "string",
            "maxLength": 254,
        }
        self.vu(v.verifier_contrat(self.api), "schéma AdresseDeFiche : courriel en trop")
        for champ in ("personne", "version", "adresse"):
            self.setUp()
            self.api["components"]["schemas"]["AdresseDeFiche"]["required"].remove(champ)
            self.vu(v.verifier_contrat(self.api), f"schéma AdresseDeFiche : {champ} doit être")

    def test_annonce_de_l_adresse(self):
        for change, attendu in (
            ({"courriel": "envoye"}, "se poste"),
            ({"a_poster": ["0193f0a1-7c00-7000-8000-000000000033"]}, "l'administratrice la poste"),
            ({"texte": "Nouvelle adresse : Rue des Tilleuls 1, 1000 Bruxelles."}, "montre une adresse"),
        ):
            with self.subTest(attendu):
                self.setUp()
                self.annonce("adresse_modifiee").update(change)
                self.vu(self.exemples(), f"annonce adresse_modifiee : {attendu}")

    def test_adresse_corrigee_sans_annonce_a_poster(self):
        exemples = self.inscrire()["responses"]["200"]["content"]["application/json"]["examples"]
        del exemples["adresse_corrigee"]["value"]["annonce_a_poster"]
        self.vu(self.exemples(), "adresse corrigée : l'administratrice ne reçoit pas l'annonce")

    def test_annonce_a_poster_montre_une_adresse(self):
        exemples = self.inscrire()["responses"]["200"]["content"]["application/json"]["examples"]
        annonce = exemples["adresse_corrigee"]["value"]["annonce_a_poster"]
        annonce["texte"] += " Rue des Tilleuls 1, 1000 Bruxelles."
        self.vu(self.exemples(), "annonce à poster : montre une adresse")

    # Les écrans de la maquette v2 : états, noms, et ce qui ne se montre pas.
    def lu(self, champ, garde=lambda x: True):
        """Le premier objet d'un exemple qui porte ce champ."""
        return next(x for _, x in v.objets_des_exemples(self.api) if champ in x and garde(x))

    def test_champ_interdit(self):
        for nom, (champs, _) in v.INTERDITS.items():
            for champ in champs:
                with self.subTest(schema=nom, champ=champ):
                    self.setUp()
                    schema = self.api["components"]["schemas"][nom]
                    schema["properties"][champ] = {"type": "string"}
                    self.vu(v.verifier_contrat(self.api), f"schéma {nom} : « {champ} » en trop")

    def test_personne_rendue_sans_nom(self):
        nu = {"type": "array", "items": {"type": "string", "format": "uuid"}}
        for schema, champ in (
            ("ResultatVote", "exclus"),
            ("Point", "votants"),
            ("Convocation", "a_recommander"),
            ("Annonce", "a_poster"),
        ):
            with self.subTest(champ):
                self.setUp()
                self.api["components"]["schemas"][schema]["properties"][champ] = nu
                self.vu(v.verifier_contrat(self.api), f"{champ} : un identifiant sans nom")

    def test_assemblee_remplacee_mal_montree(self):
        ancienne = lambda x: x["etat"] == "remplacee"  # noqa: E731
        for change, attendu in (
            (lambda: self.lu("etat", ancienne).pop("remplace_par"), "« remplacee » et « remplace_par » vont ensemble"),
            (lambda: self.lu("remplace_par", ancienne).update(etat="convoquee"), "« remplacee » et « remplace_par »"),
            (lambda: self.lu("etat", ancienne).update(convocation={}), "une assemblée remplacée a sa convocation"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_decision_hors_de_koprogo_mal_dite(self):
        hors = lambda x: x["nature"] == "decision_anterieure" and "rang" in x.get("decision", {})  # noqa: E731
        marque = lambda x: "assemblee_hors_de_koprogo" in x["mentions"]  # noqa: E731
        for change, attendu in (
            (lambda: self.lu("seuil_piece").pop("seuil_assemblee_le"), "le PV du seuil et le jour de l'assemblée"),
            (lambda: self.lu("seuil_assemblee_le").pop("seuil_piece"), "le PV du seuil et le jour de l'assemblée"),
            (lambda: self.lu("nature", hors).pop("decision"), "ni jour ni PV, et pas de « fondement à préciser »"),
            (lambda: self.lu("nature", hors).pop("piece"), "ni jour ni PV, et pas de « fondement à préciser »"),
            (
                lambda: self.lu("mentions", lambda x: marque(x) and "fondement" in x).pop("fondement"),
                "marqué hors de KoproGo, sans décision prise ailleurs",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_assemblee_mal_montree(self):
        pose = {"bulletins": []}
        close = lambda x: x["bulletins_fermes"]  # noqa: E731
        votant = lambda x: x["peut_voter"]  # noqa: E731
        for change, attendu in (
            (lambda: self.lu("bulletins_fermes").update(bulletins_fermes=False), "se contredisent"),
            (
                lambda: self.lu("bulletins_fermes", close)["points"][0].update(vote=pose),
                "des bulletins après le PV",
            ),
            (
                lambda: self.lu("canal", lambda x: x["canal"] == "courriel").update(adresse="x"),
                "une adresse sans recommandé",
            ),
            (
                lambda: self.lu("adresse", lambda x: "canal" in x) and self.fermer_la_seance(),
                "une adresse après la séance",
            ),
            (lambda: self.lu("peut_voter", votant).update(raison="absent_a_ce_moment"), "une raison"),
            (lambda: self.lu("peut_voter").update(voix=1), "ses voix ne sont pas"),
            (lambda: self.lu("accepte", lambda x: x["accepte"]).pop("piece"), "une pièce pour"),
            (lambda: self.lu("heure_notee").pop("motif"), "l'heure notée et le motif"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def fermer_la_seance(self):
        self.lu(
            "convocation",
            lambda x: any("adresse" in q for q in x["convocation"].get("destinataires", ())),
        )["etat"] = "close"

    def test_seance_mal_gardee(self):
        """G11, G21, § 13 : après le PV transmis, ou sans tenir la séance, rien ne le montre."""
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        tenue = lambda x: x["par_moi"] and not x["bulletins_fermes"]  # noqa: E731
        trace = {"cas": "resultat_du_vote", "situations": [{"situation": "voix_sans_droit"}]}
        ailleurs = {"cas": "quorum", "situations": [{"situation": "procuration_en_trop"}]}
        lue_avec_l_acte = {"cas": "resultat_du_vote", "situations": [{"situation": "deux_tiers_exactement"}]}

        def assemblee(garde):
            return self.lu("bulletins_fermes", lambda x: garde(x) and any("vote" in p for p in x["points"]))

        def vote(garde, **champs):
            next(p for p in assemblee(garde)["points"] if "vote" in p)["vote"].update(champs)

        close = lambda x: x["bulletins_fermes"]  # noqa: E731
        for change, attendu in (
            (lambda: assemblee(close).update(observations_occupants="x"), "les observations se lisent"),
            (lambda: assemblee(tenue).update(par_moi=False), "les observations se lisent"),
            # Même la personne qui a tenu la séance : le PV transmis ferme la lecture.
            (lambda: assemblee(close).update(par_moi=True, observations_occupants="x"), "les observations"),
            (lambda: vote(close, resultat_avec_ces_voix="adopte"), "le résultat avec ces voix"),
            (lambda: vote(close, avertissements=[trace]), "la trace d'un vote"),
            (
                lambda: (vote(tenue, sans_droit=[]), assemblee(tenue).update(par_moi=False)),
                "un vote nommé avant le PV",
            ),
            (lambda: schemas()["AvertissementLu"].pop("x-tenue-de-seance"), "ses quatre situations"),
            (
                lambda: schemas()["VoixSansDroit"]["properties"].update(choix={"type": "string"}),
                "jamais le sens du vote",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)
        for change, attendu in (
            (lambda x: x["sans_droit"][0].update(voix=10), "vote : résultat avec ces voix"),
            (lambda x: x.update(requis=250), "vote : majorité"),
            (lambda x: x.update(majorite="unanimite_de_tous"), "son calcul reste à écrire"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change(self.lu("resultat_avec_ces_voix"))
                self.vu(self.exemples(), attendu)
        # Le cas ET la situation : ailleurs, la même situation se lit avec l'acte.
        self.setUp()
        vote(close, avertissements=[ailleurs, lue_avec_l_acte], sans_droit=[])
        self.assertEqual([], list(v.seance_mal_gardee(self.api)))

    def test_mes_donnees_mal_dites(self):
        """FR-045 : une sorte oubliée, une base oubliée, des phrases tues sans raison."""
        for change, attendu in (
            (lambda: self.lu("usages")["usages"].pop(), "chaque sorte de données"),
            (lambda: self.lu("usages")["usages"][0].pop("base"), "sur quelle base"),
            (
                lambda: next(
                    a
                    for a in self.lu("usages", lambda x: x["avertissements"])["avertissements"]
                    if a["cas"] != "resultat_du_vote"
                ).pop("situations"),
                "sans ses phrases, hors des votes",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_litiges_mal_dits(self):
        """C15, A2 : une fin sans jugement, sa correction, et ce que la partie adverse ne lit pas."""
        route = "/api/v1/acps/{acp}/litiges"

        def litige(exemple, garde=lambda x: "fins" in x):
            reponse = self.api["paths"][route]["get"]["responses"]["200"]["content"]["application/json"]
            return next(x for x in reponse["examples"][exemple]["value"]["elements"] if garde(x))

        def acte(sorte, etat):
            return next(
                a
                for _, x in v.objets_des_exemples(self.api)
                if "issue" in x
                for a in x.get(sorte, ())
                if a["etat"] == etat
            )

        def juge(exemple):
            corps = self.op("POST /acps/{acp}/jugements")["requestBody"]["content"]["application/json"]
            return corps["examples"][exemple]["value"]

        corrige = lambda x: x["etat"] == "remplace"  # noqa: E731
        recours = lambda x: "litige_d_avant" in x  # noqa: E731
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        lecture = lambda: self.api["paths"][route]["get"]["responses"]["200"]  # noqa: E731
        issue = lambda nom: schemas()[nom]["properties"]["issue"]["enum"]  # noqa: E731
        role = lambda nom: schemas()[nom]["properties"]["role"]  # noqa: E731
        dispense = lambda nom: schemas()[nom]["properties"].update(dispenses={"type": "array"})  # noqa: E731

        def corrige_d_avant(autre):
            """Le litige d'avant est remplacé : le recours suit le rôle du second."""
            elements = lecture()["content"]["application/json"]["examples"]["recours"]["value"]["elements"]
            premier = next(x for x in elements if "litige_d_avant" not in x)
            elements.append({**premier, "identifiant": "second", "role": autre})
            premier.update(etat="remplace", remplace_par="second")

        for change, attendu in (
            (lambda: litige("conseil").update(issue="en_cours"), "issue en_cours, termine_sans_jugement attendue"),
            (lambda: acte("fins", "en_vigueur").update(etat="annule"), "l'acte annulé dit quand"),
            (lambda: acte("fins", "annule").update(etat="en_vigueur"), "deux actes en vigueur"),
            (lambda: acte("fins", "remplace").pop("remplace_par"), "se lisent tous les deux"),
            (lambda: acte("fins", "remplace").update(depose_le="2099-01-01T10:00:00+01:00"), "après le premier"),
            (lambda: litige("partie_adverse").update(pieces=[]), "lu par la partie adverse : pieces"),
            (lambda: litige("partie_adverse").update(mentions=["sans_piece"]), "partie adverse : mentions"),
            (lambda: litige("partie_adverse")["fins"][0].update(avertissements=[]), "adverse : avertissements"),
            (lambda: lecture()["content"]["application/json"]["examples"].pop("partie_adverse"), "pas montrée"),
            (lambda: litige("conseil")["fins"][0].pop("pieces"), "la marque « sans pièce »"),
            (lambda: schemas()["FinDeLitige"].pop("x-partie-adverse"), "schéma FinDeLitige : « x-partie-adverse »"),
            (lambda: schemas()["Piece"].pop("x-partie-adverse"), "schéma Piece : « x-partie-adverse »"),
            (lambda: litige("litige_corrige", corrige).pop("remplace_par"), "le litige corrigé et celui qui le corrige"),
            (lambda: litige("litige_corrige", corrige).update(remplace_par="inconnu"), "le litige corrigé et celui"),
            (lambda: litige("litige_corrige", corrige).update(issue="en_cours"), "corrigé n'a plus d'effet : issue"),
            (lambda: litige("litige_corrige", corrige).update(pieces=[]), "corrigé n'a plus d'effet : pieces"),
            (lambda: litige("conseil").pop("issue"), "un litige en vigueur dit son issue"),
            (lambda: litige("recours", recours).update(litige_d_avant="inconnu"), "le recours cite un litige qui se lit"),
            (lambda: juge("les_deux").pop("issue"), "l'issue va avec le litige cité"),
            (lambda: juge("litige").pop("numero_de_role"), "l'issue va avec le litige cité"),
            (lambda: juge("les_deux").pop("effet"), "l'effet va avec la décision citée"),
            (lambda: juge("decision").pop("decision"), "l'effet va avec la décision citée"),
            (
                lambda: schemas()["JugementDemande"]["properties"]["effet"]["enum"].append("non_fondee"),
                "l'issue du litige et l'effet sur la décision se disent à part",
            ),
            (lambda: schemas()["Litige"]["required"].append("pieces"), "son absence se verrait"),
            (lambda: issue("JugementDemande").remove("sans_changement"), "schéma JugementDemande : « issue »"),
            (lambda: issue("JugementDeLitige").remove("sans_changement"), "schéma JugementDeLitige : « issue »"),
            (lambda: issue("Litige").remove("termine_sans_issue"), "schéma Litige : « issue »"),
            (lambda: issue("Litige").append("sans_changement"), "schéma Litige : « issue »"),
            (lambda: role("LitigeDemande").pop("description"), "schéma LitigeDemande : « role »"),
            (lambda: role("Litige").pop("description"), "schéma Litige : « role »"),
            (lambda: role("Litige").pop("enum"), "schéma Litige : « role »"),
            (lambda: dispense("JugementDemande"), "schéma JugementDemande : la dispense se calcule"),
            (lambda: dispense("Litige"), "schéma Litige : la dispense se calcule"),
            (lambda: litige("recours", recours).update(role="demandeur"), "le recours garde le rôle"),
            (lambda: corrige_d_avant("demandeur"), "le recours garde le rôle"),
            (
                lambda: litige("recours_sans_changement", recours).update(issue="non_fondee"),
                "issue non_fondee, termine_sans_issue attendue",
            ),
            (
                lambda: litige("recours_sans_changement", recours).update(issue="termine_sans_jugement"),
                "issue termine_sans_jugement, termine_sans_issue attendue",
            ),
            (lambda: lecture()["content"]["application/json"]["examples"].pop("recours_sans_changement"), "se montre"),
            (
                lambda: schemas()["FinDeLitige"]["properties"].update(nombre_de_pieces={"type": "integer"}),
                "nombre_de_pieces : une pièce hors",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_liens_et_pieces_mal_caches(self):
        """C14, C15, T9 : le lien d'une charge et d'un litige, et une pièce privée, selon qui lit."""
        charges, part, litiges = "GET /acps/{acp}/charges", "GET /acps/{acp}/ma-part", "POST /acps/{acp}/litiges"
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        lue = lambda qui: self.exemple(charges, "200", qui)["elements"][0]  # noqa: E731
        ecriture = lambda qui: self.exemple(part, "200", qui)["ecritures_correctives"][0]  # noqa: E731
        citee = lambda: self.exemple(litiges, "demande", "charge_retiree")  # noqa: E731
        vente = lambda: self.lu("erreur", lambda x: x["erreur"] == "vente_corrigee")  # noqa: E731
        litige, uuid = "0193f0a1-7c00-7000-8000-000000014003", {"type": "string", "format": "uuid"}

        def refus_direct():
            reponse = self.op("GET /acps/{acp}/pieces/{piece}")["responses"]["403"]
            exemples = reponse["content"]["application/json"]["examples"]
            exemples["x"] = {"value": dict(exemples["lecture_finie"]["value"], raison="iban_reserve")}

        def marque(nom, **champs):
            schemas()[nom]["properties"]["piece_reservee"].update(champs)

        for change, attendu in (
            (lambda: lue("partie_adverse").update(litige=litige), "partie_adverse : le lien avec un litige se lit"),
            (lambda: lue("comptable_externe").update(litige=litige), "comptable_externe : le lien avec un litige"),
            (lambda: lue("partie_adverse").update(centimes=1), "partie_adverse : le montant et l'état restent"),
            (lambda: lue("comptable_externe").update(identifiant="autre"), "les mêmes charges que « litige_lie »"),
            (lambda: lue("litige_lie").pop("litige"), "n'est montré à personne"),
            (lambda: lue("partie_adverse").update(piece="x"), "la pièce, ou qu'elle est privée, jamais les deux"),
            (lambda: ecriture("partie_adverse").update(origine=litige, charges=[]), "sans son origine ni la charge"),
            (lambda: ecriture("partie_adverse").update(origine=litige), "l'origine et les charges, ou aucune"),
            (lambda: ecriture("litige_lie").pop("charges"), "avec son origine et la charge liée"),
            (lambda: vente().pop("origine"), "écriture corrective : son origine"),
            (lambda: vente().update(charges=[]), "jamais de charge liée hors d'un procès"),
            (lambda: citee().pop("remplace"), "une charge se retire en remplaçant le litige"),
            (refus_direct, "iban_reserve : une pièce privée répond comme une inconnue"),
            (lambda: marque("Charge", description="La pièce de votre litige."), "schéma Charge : « piece_reservee »"),
            (lambda: marque("Part", const=False), "schéma Part : « piece_reservee »"),
            (lambda: schemas()["Mouvement"]["required"].append("piece_reservee"), "une pièce ou sa marque exigée"),
            (lambda: schemas()["Charge"].pop("x-partie-adverse"), "schéma Charge : « x-partie-adverse »"),
            (lambda: schemas()["Charge"].pop("x-comptable-externe"), "schéma Charge : « x-comptable-externe »"),
            (lambda: schemas()["Piece"].pop("x-comptable-externe"), "schéma Piece : « x-comptable-externe »"),
            (lambda: schemas()["EcritureCorrective"].pop("x-partie-adverse"), "EcritureCorrective : « x-partie-adv"),
            (lambda: schemas()["EcritureCorrective"]["required"].append("origine"), "son absence se verrait"),
            (lambda: schemas()["Litige"]["properties"].pop("charges"), "nomme charges, qui n'y est pas"),
            (lambda: schemas()["Charge"]["properties"].update(pieces_du_litige=uuid), "pieces_du_litige : une pièce hors"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)
        autre = v.liens_et_pieces_mal_caches(self.api, self.modele.replace("Cette pièce est privée.", "Refusé."))
        self.vu(list(autre), "le texte n'est plus celui du modèle")

    def test_parts_d_une_charge_montree(self):
        """Une charge montrée entière : chaque part se refait, et leur somme est son montant."""
        lue = lambda: self.exemple("GET /acps/{acp}/charges", "200", "litige_lie")["elements"][0]  # noqa: E731
        for change, attendu in (
            (lambda: lue().update(centimes=100001), "charge : montant de"),
            (lambda: lue()["parts"][1].update(centimes=1), "charge : part de A2"),
            (lambda: lue()["parts"].pop(), "charge : somme des parts de"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_fins_de_mandat_mal_dites(self):
        """T10, M3 : une fin à deux, ce que lit qui confirme, et la passation après un décès."""
        cloture, titres = "POST /acps/{acp}/titres/{titre}/cloture", "GET /acps/{acp}/titres"
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        demande = lambda nom: self.exemple(cloture, "demande", nom)  # noqa: E731
        lue = lambda nom: self.exemple(titres, "200", nom)["elements"][0]["fin_a_confirmer"]  # noqa: E731
        deces = lambda: self.exemple("GET /acps/{acp}/passations/{passation}", "200", "deces")  # noqa: E731
        ouverte = lambda: self.exemple("GET /acps/{acp}/passations/{passation}", "200", "ouverte")  # noqa: E731
        for change, attendu in (
            (lambda: schemas()["Titre"]["properties"]["motif_de_fin"]["enum"].remove("dissolution"), "les mêmes motifs"),
            (lambda: schemas()["FinAConfirmer"]["required"].remove("motif"), "se lisent toujours"),
            (lambda: schemas()["FinAConfirmer"]["required"].remove("nature_de_la_piece"), "se lisent toujours"),
            (lambda: schemas()["Cloture"]["required"].append("effet"), "la pièce peut ne dire aucun jour"),
            (lambda: lue("demission_a_confirmer").pop("piece"), "la pièce de ce motif s'ouvre"),
            (lambda: lue("demission_a_confirmer").update(piece_reservee=True), "la pièce de ce motif s'ouvre"),
            (lambda: lue("demission_a_confirmer").update(nature_de_la_piece="courrier"), "toute autre est réservée"),
            (lambda: lue("fin_a_confirmer").pop("piece"), "la pièce de ce motif s'ouvre"),
            (lambda: lue("revocation_par_un_juge").update(piece="x"), "toute autre est réservée"),
            (lambda: lue("revocation_par_un_juge").pop("piece_reservee"), "toute autre est réservée"),
            (lambda: lue("fin_a_confirmer").update(motif="demission"), "une mention de vote, sans vote"),
            (lambda: demande("confirmer").update(piece="x"), "confirmer une fin ne renvoie pas la pièce"),
            (lambda: demande("deces").update(motif="erreur_de_saisie"), "une erreur de saisie ne dit aucun jour"),
            (lambda: demande("preparer").pop("preparer"), "ne se clôt pas en un geste"),
            (lambda: deces().update(echeance="2027-04-30"), "sans remise attendue : ni échéance"),
            (lambda: deces().update(en_retard=True), "sans remise attendue : ni échéance"),
            (lambda: deces().update(sortant={"nom": "Bruno Exemple"}), "sans remise attendue : ni échéance"),
            (lambda: deces().pop("remise_attendue"), "la personne sortante et sa date limite"),
            (lambda: ouverte().pop("echeance"), "la personne sortante et sa date limite"),
            (lambda: deces().update(manquants=[]), "nomme les éléments vides"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_demandes_de_fin_et_de_litige(self):
        """T10, C14 : ce que les schémas refusent d'eux-mêmes."""
        cloture, litige = (
            v.Draft202012Validator({"$ref": f"#/components/schemas/{nom}", "components": self.api["components"]})
            for nom in ("Cloture", "LitigeDemande")
        )
        un, piece = "0193f0a1-7c00-7000-8000-000000015001", {"piece": "0193f0a1-7c00-7000-8000-000000000020"}
        base = self.exemple("POST /acps/{acp}/litiges", "demande", "contre_l_acp")
        for schema, demande, bon in (
            (cloture, {"motif": "demission", "preparer": True, **piece}, True),
            (cloture, {"motif": "erreur_de_saisie", "preparer": True, **piece}, True),
            (cloture, {"motif": "demission", "a_confirmer": un}, True),
            (cloture, {"motif": "fin_de_fonction", "effet": "2027-03-31"}, True),
            (cloture, {"motif": "demission", "preparer": True}, False),
            (cloture, {"motif": "erreur_de_saisie", "preparer": True, "effet": "2027-03-31", **piece}, False),
            (cloture, {"motif": "demission", "a_confirmer": un, "preparer": True}, False),
            (cloture, {"motif": "demission", "a_confirmer": un, "effet": "2027-03-31"}, False),
            (cloture, {"motif": "demission", "a_confirmer": un, **piece}, False),
            (cloture, {"motif": "fin_de_fonction", **piece}, False),
            (cloture, {"motif": "dissolution", "effet": "2027-03-31", **piece}, False),
            (litige, {**base, "charges": [un]}, True),
            (litige, {**base, "charges": []}, False),
            (litige, {**base, "charges": [un, un]}, False),
            (litige, {**base, "charges_retirees": [un]}, False),
            (litige, {**base, "litige_d_avant": un}, True),
            (litige, {**{k: x for k, x in base.items() if k != "role"}, "litige_d_avant": un}, True),
            (litige, {k: x for k, x in base.items() if k != "role"}, False),
            (litige, {**base, "charges_retirees": [un], "remplace": un}, True),
            (litige, {k: x for k, x in base.items() if k != "decisions_attaquees"}, True),
            (litige, {**base, "decisions_attaquees": [un, piece["piece"]]}, True),
            (litige, {**base, "decisions_attaquees": []}, False),
            (litige, {**base, "decisions_attaquees": [un, un]}, False),
            (litige, {**base, "decisions_attaquees": [f"{un[:-3]}{n:03}" for n in range(201)]}, False),
        ):
            with self.subTest(demande=demande):
                self.assertEqual(schema.is_valid(demande), bon)

    def test_comptes_mal_montres(self):
        lu = self.lu
        for change, attendu in (
            (lambda: lu("numero", lambda x: "centimes" in x).update(numero="Z9"), "a deux numéros"),
            (lambda: lu("sommes_sans_appel").pop("sommes_sans_appel"), "0 à payer pour 438 dus"),
            (
                lambda: lu("sommes_sans_appel")["sommes_sans_appel"].append(
                    dict(lu("sommes_sans_appel")["sommes_sans_appel"][0], reste_centimes=0)
                ),
                "la même communication",
            ),
            (lambda: lu("demande_ecrite").pop("demande_ecrite"), "autre compte : la demande"),
            (
                lambda: lu("demande_confirmee_le", lambda x: "recu_le" in x).update(
                    demande_confirmee_le="2027-05-05"
                ),
                "autre compte : la demande",
            ),
            (lambda: lu("annule_par").pop("annule_par"), "les deux lignes ne se citent pas"),
            (lambda: lu("annule").update(centimes=-1), "le montant n'est pas l'inverse"),
            (lambda: lu("annule").pop("motif"), "paiement annulé : sans motif"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_remboursements_mal_montres(self):
        lu, piece = self.lu, "0193f0a1-7c00-7000-8000-0000000000f6"
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        natures = lambda nom: schemas()[nom]["properties"]["nature"]["enum"]  # noqa: E731
        liste = lambda: self.api["paths"]["/api/v1/acps/{acp}/pieces"]["get"]  # noqa: E731
        filtre = lambda: next(p for p in liste()["parameters"] if p.get("name") == "nature")  # noqa: E731
        deposee = lambda: lu("visibilite", lambda x: x["nature"] == "remboursement")  # noqa: E731
        rendu = lambda x: x.get("nature") == "remboursement_d_un_avoir"  # noqa: E731
        for change, attendu in (
            (lambda: natures("PieceDemande").remove("remboursement"), "PieceDemande : la nature"),
            (lambda: natures("Piece").remove("remboursement"), "Piece : la nature"),
            (lambda: filtre()["schema"]["enum"].remove("remboursement"), "filtre des pièces : la nature"),
            (lambda: natures("PieceDuDossier").append("remboursement"), "dans aucun dossier remis"),
            (lambda: lu("piece_reservee").update(piece=piece), "jamais les deux"),
            (lambda: lu("piece", rendu).pop("piece"), "jamais les deux"),
            (lambda: deposee().update(visibilite="commune"), "toujours privée"),
            (lambda: deposee().update(nature="facture"), "une autre nature"),
            (lambda: lu("piece", lambda x: "charge" in x).update(piece=piece), "citée par un autre acte"),
            (lambda: lu("pieces", lambda x: "element" in x).update(pieces=[{"piece": piece}]), "citée par"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_pieces_de_fin_mal_montrees(self):
        """T10, S1 : la lettre de démission et l'acte de décès, leur nature et leur visibilité."""
        champ = lambda nom, c="nature": self.api["components"]["schemas"][nom]["properties"][c]  # noqa: E731
        liste = lambda: self.api["paths"]["/api/v1/acps/{acp}/pieces"]["get"]  # noqa: E731
        filtre = lambda: next(p for p in liste()["parameters"] if p.get("name") == "nature")  # noqa: E731
        lettre = lambda: self.exemple("GET /acps/{acp}/pieces", "200", "lettre_de_demission")["elements"][0]  # noqa: E731
        for change, attendu in (
            (lambda: champ("PieceDemande")["enum"].remove("acte_de_deces"), "PieceDemande : la nature"),
            (lambda: champ("Piece")["enum"].remove("lettre_de_demission"), "Piece : la nature"),
            (lambda: champ("PieceDuDossier")["enum"].remove("acte_de_deces"), "PieceDuDossier : la nature"),
            (
                lambda: champ("FinAConfirmer", "nature_de_la_piece")["enum"].remove("acte_de_deces"),
                "FinAConfirmer : la nature",
            ),
            (lambda: filtre()["schema"]["enum"].remove("lettre_de_demission"), "filtre des pièces : la nature"),
            (lambda: champ("PieceDemande", "lisible_par").update(description="Libre."), "ne dit pas qu'il est refusé"),
            (lambda: lettre().update(visibilite="commune"), "lettre_de_demission : toujours privée"),
            (lambda: lettre().update(nature="courrier"), "pièce d'une fin de mandat : une autre nature"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_accords_mal_dits(self):
        """C15 : ce que lit qui donne l'accord sur un jugement, et ce que lisent les autres."""
        schemas = lambda: self.api["components"]["schemas"]  # noqa: E731
        acp = lambda: self.exemple("GET /acps/{acp}", "200", "jugement_a_confirmer")  # noqa: E731
        attend = lambda: acp()["jugements_a_confirmer"][0]  # noqa: E731
        accord = lambda: self.exemple("POST /acps/{acp}/jugements", "demande", "accord")  # noqa: E731
        for change, attendu in (
            (
                lambda: schemas()["JugementAConfirmer"]["properties"].update(partie_adverse={"type": "string"}),
                "et rien d'autre (C15)",
            ),
            (lambda: schemas()["JugementAConfirmer"].pop("additionalProperties"), "et rien d'autre (C15)"),
            (lambda: schemas()["JugementAConfirmer"]["required"].remove("piece"), "piece se lit toujours"),
            (lambda: schemas()["Acp"].setdefault("required", []).append("jugements_a_confirmer"), "son absence se"),
            (lambda: schemas()["Litige"]["required"].append("jugement_en_attente"), "vrai ou absent"),
            (lambda: schemas()["Litige"]["x-partie-adverse"].append("jugement_en_attente"), "lit aussi qu'un jugement"),
            (lambda: attend().update(effet="annule"), "l'issue, ou la décision et son effet"),
            (lambda: attend().pop("issue"), "l'issue, ou la décision et son effet"),
            (lambda: acp().update(jugements=[attend()]), "pas encore avec les autres"),
            (lambda: accord().update(issue="fondee"), "ne se renvoie pas"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_dossiers_mal_montres(self):
        lu, omar = self.lu, {"personne": "0193f0a1-7c00-7000-8000-000000000033", "nom": "Omar Exemple"}
        remise = lambda x: x.get("etat") == "remise"  # noqa: E731
        types = lambda: self.api["components"]["schemas"]  # noqa: E731
        for change, attendu in (
            (lambda: types()["TypeActe"]["enum"].remove("piece"), "une liste fixe, avec « piece »"),
            (
                lambda: types()["PremiereRupture"]["properties"].update(type={"type": "string"}),
                "schéma PremiereRupture : le, rang, et rien d'autre",
            ),
            (
                lambda: types()["EntreePreuve"]["properties"].update(auteur={"type": "string"}),
                "schéma EntreePreuve : empreinte, le, rang, et rien d'autre",
            ),
            (
                lambda: types()["PremiereRupture"].update(additionalProperties=True),
                "schéma PremiereRupture : le, rang, et rien d'autre",
            ),
            (lambda: lu("premiere_rupture").pop("premiere_rupture"), "si, et seulement si, elle existe"),
            (lambda: self.annonce("appel").update(a_poster=[omar]), "« a_poster » est absent"),
            (lambda: self.annonce("appel").update(en_tete=False), "sans être en tête"),
            (lambda: self.annonce("compte_de_l_acp").update(en_tete=True), "viennent d'abord"),
            (
                lambda: self.annonce("avoir_rendu").update(texte="96,00 € vous sont rendus."),
                "ni montant, ni IBAN",
            ),
            (lambda: lu("sortant").update(manquants=["litiges"]), "nomme les éléments vides"),
            (lambda: lu("remise_le").pop("remise_le"), "va avec l'état « remise »"),
            (lambda: lu("remise_le").update(remise_le="2027-05-04T10:00:00+02:00"), "le retard se lit encore"),
            (
                lambda: lu("manquants", remise)["elements"][8].pop("explication"),
                "nomme les éléments vides",
            ),
            (
                lambda: lu("manquants", remise).update(manquants=["litiges"]),
                "remise avec un élément vide, sans avertissement lu",
            ),
            (lambda: lu("elements", lambda x: x.get("etat") == "releves_donnes")["elements"].pop(), "9 éléments"),
            (lambda: lu("donnees_le", lambda x: x.get("etat") == "releves_donnes").pop("donnees_le"), "sans le jour"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_passation_apres_la_lecture(self):
        route = "GET /acps/{acp}/passations/{passation}"
        remise = route.replace("GET", "POST") + "/remise"
        apres = lambda r=route: self.exemple(r, "200", "apres_la_lecture")  # noqa: E731
        ouverte = lambda: self.exemple(route, "200", "ouverte")  # noqa: E731
        for change, attendu in (
            (lambda: apres().update(sortant={"nom": "Bruno Exemple"}), "sortant en trop"),
            (lambda: apres().update(explications=["Perdu."]), "explications en trop"),
            (lambda: apres().update(en_retard=False), "en retard, et remise si elle a son jour"),
            (lambda: apres(remise).pop("remise_le"), "en retard, et remise si elle a son jour"),
            (lambda: apres(remise).update(manquants=["litiges"]), "remise avec un élément vide, sans avertissement lu"),
            (lambda: apres(remise).update(remise_le="2027-04-01T10:00:00+02:00"), "une remise après l'échéance"),
            (lambda: ouverte().update(lecture_jusqu_au="2027-06-30"), "la lecture finit 90 jours"),
            (lambda: ouverte().update(lecture_jusqu_au="2027-06-28"), "la lecture finit 90 jours"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_remise_incomplete_relue(self):
        route = "GET /acps/{acp}/passations/{passation}"
        remise = route.replace("GET", "POST") + "/remise"
        relue = lambda: self.exemple(route, "200", "remise_incomplete")  # noqa: E731
        completee = lambda: self.exemple(remise, "200", "completee")  # noqa: E731
        ajout = lambda: self.exemple(remise, "demande", "completee")["elements"]  # noqa: E731
        for change, attendu in (
            (lambda: relue().update(manquants=[]), "ce que le sortant relit d'une remise incomplète"),
            (lambda: relue().update(elements=[]), "ce que le sortant relit d'une remise incomplète"),
            (lambda: relue().pop("avertissements"), "remise avec un élément vide, sans avertissement lu"),
            (lambda: relue().update(en_retard=True), "le retard se lit encore après la remise"),
            (lambda: relue().pop("remise_le"), "en retard, et remise si elle a son jour"),
            (lambda: completee().pop("avertissements"), "une remise après l'échéance"),
            (lambda: ajout()[0].pop("explication"), "remise acceptée sans avertir : rien n'est dit de ['litiges']"),
            (lambda: ajout()[0].update(element="sinistres"), "sinistres ne manquait plus, rien ne se remplace"),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_avertissement_et_fait_ferme_au_titre(self):
        for cas in ("quotites_corrigees", "confirmation"):
            for phrase in ("Une année est déjà fermée.", "Une part de la réserve a été appelée."):
                with self.subTest(f"{cas} : {phrase}"):
                    self.setUp()
                    x = self.api["components"]["schemas"]["Avertissement"]["x-cas"][cas]
                    x["situations"][0]["phrase"] = phrase
                    self.vu(v.verifier_contrat(self.api), "un fait que l'administratrice ne lit pas")

    def test_titre_ne_d_une_assemblee(self):
        lire, inscrire = "GET /acps/{acp}/titres", "POST /acps/{acp}/titres"
        prepare = lambda: self.exemple(lire, "200", "liste")["elements"][1]  # noqa: E731
        moi = lambda: next(iter(self.exemple("GET /moi", "200")["titres"]))  # noqa: E731
        for change, attendu in (
            (lambda: prepare().pop("assemblee_le"), "se disent (T10)"),
            (lambda: prepare().pop("convoquee_par"), "se disent (T10)"),
            (lambda: self.exemple(inscrire, "demande", "a_confirmer").pop("convoquee_par"), "se disent (T10)"),
            (lambda: self.exemple(inscrire, "demande", "depuis_un_pv").pop("assemblee_le"), "se disent (T10)"),
            (lambda: moi().update(assemblee_le="2027-03-12"), "par l'administratrice seule (T10)"),
            (
                lambda: self.api["components"]["schemas"]["PvSigne"]["required"].remove("document"),
                "dit quel texte est signé (G17)",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(v.verifier_contrat(self.api), attendu)

    def test_refus_de_securite(self):
        homonymes = lambda: self.exemple("POST /personnes", "409", "homonymes")  # noqa: E731
        ailleurs = lambda: self.exemple("POST /acps/{acp}/titres", "422", "fiche_effacee")  # noqa: E731
        for change, attendu in (
            (lambda: homonymes().pop("homonymes"), "le code et la liste vont ensemble"),
            (lambda: homonymes()["homonymes"][0].pop("commune"), "homonyme sans sa commune"),
            (lambda: homonymes()["homonymes"][0].update(nom="Personne effacée"), "ou effacé"),
            (
                lambda: ailleurs().update(code="homonymes_a_voir", homonymes=homonymes()["homonymes"]),
                "homonymes montrés ailleurs",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(v.verifier_contrat(self.api), attendu)
        for routes, statut, attendu in (
            (v.SANS_SESSION_LUE, "403", "le refus d'une origine étrangère manque"),
            (v.PIECE_ALTEREE, "409", "le refus d'une pièce altérée manque"),
        ):
            for route in routes:
                with self.subTest(route=route):
                    self.setUp()
                    del self.op(route)["responses"][statut]
                    self.vu(v.verifier_contrat(self.api), f"{route} : {attendu}")

    def test_remise_et_dossier_ouvert_se_contredisent(self):
        route = "GET /acps/{acp}/passations/{passation}"
        litiges = lambda: self.exemple(route, "200", "ouverte")  # noqa: E731

        def un_seul_manque():
            piece = {"piece": "0193f0a1-7c00-7000-8000-000000000077", "nom": "a.pdf", "nature": "autre"}
            next(e for e in litiges()["elements"] if e["element"] == "litiges")["pieces"] = [piece]
            litiges()["manquants"] = ["sinistres"]

        for change, attendu in (
            (un_seul_manque, "remise incomplète : elle nomme"),
            (lambda: self.avertissement(f"{route}/remise".replace("GET", "POST"))["elements"].pop(), "remise incomplète"),
            (
                lambda: self.exemple(f"{route}/remise".replace("GET", "POST"), "demande")["elements"].pop(),
                "remise acceptée sans avertir : rien n'est dit de",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_geste_hors_mandat(self):
        bruno = {"personne": "0193f0a1-7c00-7000-8000-000000000031", "nom": "Bruno Exemple", "titre": "syndic"}
        depose = lambda: self.exemple("GET /acps/{acp}/pieces", "200", "remboursement")["elements"][0]  # noqa: E731
        recus = lambda: self.api["paths"]["/api/v1/acps/{acp}/encaissements"]["post"]  # noqa: E731
        rendu = lambda: recus()["responses"]["201"]["content"]["application/json"]["examples"]  # noqa: E731
        for change, attendu in (
            (lambda: depose().update(deposee_par=bruno), "Bruno Exemple agit comme syndic le 2027-05-04"),
            (lambda: depose().update(deposee_le="2027-03-31T10:00:00+02:00"), "Claire Exemple agit comme syndic"),
            (
                lambda: rendu()["autre_compte"].update(summary="Autre cas : relu par Bruno"),
                "encaissements : Bruno Exemple agit comme syndic le 2027-05-04",
            ),
        ):
            with self.subTest(attendu):
                self.setUp()
                change()
                self.vu(self.exemples(), attendu)

    def test_texte_d_annonce_different_de_la_securite(self):
        textes = lambda: v.verifier_textes_des_annonces(self.api, self.securite())  # noqa: E731
        self.assertEqual(textes(), [])
        for nature in v.TEXTES_DE_SECURITE:
            with self.subTest(nature):
                self.setUp()
                annonce = self.annonce(nature)
                annonce["texte"] = annonce["texte"].replace("Si cela vous surprend", "Sinon")
                self.vu(textes(), f"annonce {nature} : son texte n'est pas")


if __name__ == "__main__":
    unittest.main()
