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
        self.vu(self.abime(2, "/accord-courriel", envoie=None), "piece obligatoire non fourni")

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

    def partout(self, cle, change):
        """Fausse, l'un après l'autre, chaque exemple qui porte ce champ."""
        saine = self.api

        def lus():
            return [(ou, x) for ou, x in v.objets_des_exemples(self.api) if cle in x]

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
        self.partout("parts", lambda x: x["parts"][0].update(centimes=7))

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
            self.refuse(x, champs, "ma part : écart de clôture")

    def test_exemples_vendeur_roulement_rendu(self):
        x = self.vendeur()
        rendu, solde = x["roulement_rendu_centimes"], x["solde_centimes"]
        self.refuse(x, {"solde_centimes": solde - rendu}, "ma part : solde")
        champs = {"solde_centimes": solde + 100, "roulement_rendu_centimes": rendu + 100}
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
            x["solde_centimes"] -= sens * 482
        self.vu(self.exemples(), "charge : partage")

    def test_exemples_part_d_une_charge_inconnue(self):
        self.exemple("GET /acps/{acp}/ma-part", "200")["parts"][0]["charge"] = "autre"
        self.vu(self.exemples(), "charge : autre")

    def test_exemples_affectations_incompletes(self):
        self.acheteur()["paiements"][0]["affectations"][0]["centimes"] -= 1
        self.vu(self.exemples(), "ma part : affectations")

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


if __name__ == "__main__":
    unittest.main()
