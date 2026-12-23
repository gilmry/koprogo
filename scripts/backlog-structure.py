# -*- coding: utf-8 -*-
"""Structure le périmètre 0.1.0 en épopées et capacités, et la maintient.

── Pourquoi ce script existe ──────────────────────────────────────────────

Le WBS classe les 84 issues par **provenance** : « recette navigateur »,
« revue de design », « documentation vivante », « ops ». C'est l'histoire de
comment on les a trouvées, pas de ce qu'elles livrent. Mesuré le 2026-09-12 :
28 issues ne portaient aucune étiquette de domaine, et 54 aucune étiquette de
track.

Or le domaine, lui, est déjà découpé — et **gardé en CI**. `tests/architecture.rs`
déclare quatre contextes bornés et interdit les dépendances entre eux :

    copropriete         ← ne dépend de rien (le noyau légal)
    comptabilite        ← connaît copropriete
    economie_circulaire ← connaît copropriete
    plateforme          ← ne dépend de rien

Ce sont les épopées. Les y rattacher, c'est faire dire au backlog ce que le
code dit déjà, au lieu de raconter d'où vient chaque ticket.

── Ce que le script garantit ──────────────────────────────────────────────

Le classement est **exhaustif et exclusif** : chaque issue ouverte appartient à
exactement une capacité. Une issue nouvelle, non citée ici, fait ÉCHOUER la
génération. C'est délibéré — un classement qui tolère un reliquat cesse d'être
un classement au troisième ticket.

Usage :
    python3 scripts/backlog-structure.py              # le livrable, sur stdout
    python3 scripts/backlog-structure.py --verifier   # classement seul, code 1 si trou
    python3 scripts/backlog-structure.py --appliquer  # pose les étiquettes GitHub
"""
import importlib.util
import json
import os
import subprocess
import sys

# Les huit éléments du gabarit BMAD vivent dans `backlog-pret.py` : les
# redéfinir ici ferait deux définitions qui divergeraient au premier ajout.
_spec = importlib.util.spec_from_file_location(
    "backlog_pret", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "backlog-pret.py"))
_pret = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pret)

# Le dépôt, DÉRIVÉ du chemin de ce script et jamais écrit en dur.
#
# Il valait `/home/ubuntu/koprogo` — le poste d'une seule personne. Tant que
# ces scripts ne tournaient que là, personne ne l'a vu. Le 2026-09-13, le
# fan-out a appelé `backlog-pret.py --issue` depuis un runner GitHub, et le
# script est mort sur :
#
#     FileNotFoundError: [Errno 2] No such file or directory: '/home/ubuntu/koprogo'
#
# Pire que la panne : le workflow testait `if ! python3 ...` et a donc
# annoncé « #868 ne porte pas les huit éléments » — un VERDICT — là où le
# script n'avait rien pu mesurer. Quatre agents refusés sur un diagnostic
# faux.
#
# `gantt-passes.py` et `rice-produit.py` dérivaient déjà leur chemin. Les
# deux autres non, et rien ne le signalait.
DEPOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JALON = "release:0.1.0"

# ── Les épopées ───────────────────────────────────────────────────────────
# (id, slug d'étiquette, titre, ce que l'épopée tient)
EPOPEES = [
    ("E1", "copropriete", "Copropriété — le jumeau juridique",
     "Le contexte borné qui ne dépend de rien : ce que la loi belge dit d'une "
     "assemblée, d'un lot, d'une voix. Une erreur ici n'est pas un défaut "
     "d'affichage, c'est une décision annulable."),
    ("E2", "comptabilite", "Comptabilité — la charge et sa répartition",
     "Connaît `copropriete` : une charge se répartit sur des quotités, elle ne "
     "peut pas les ignorer. L'inverse est faux."),
    ("E3", "economie-circulaire", "Économie circulaire — les modules communautaires",
     "Connaît `copropriete`. SEL, sondages, objets partagés, énergie : la "
     "partie du produit qui distingue KoproGo d'un logiciel de syndic."),
    ("E4", "plateforme", "Plateforme — identité, périmètre, droits",
     "Ne dépend de rien. Qui est l'appelant, ce qu'il a le droit de voir, et ce "
     "qu'il peut exiger qu'on efface."),
    ("T1", "ux", "Refonte UX — épopée habilitante",
     "Ne livre aucune capacité métier : elle rend les autres atteignables. "
     "BMAD la range parmi les stories transverses, pas parmi les épopées de "
     "domaine, et l'ordre compte."),
    ("T2", "accessibilite", "Accessibilité et mobile",
     "La cible est mobile-first et l'application est écrite desktop-first. "
     "L'écart n'est pas cosmétique : il rend des capacités inatteignables."),
    ("T3", "recette", "Harnais de recette",
     "Sprint 0 continué. Ce qui permet de BOUCLER : sans lui, aucune autre "
     "capacité ne peut être déclarée tenue."),
    ("T4", "doc-vivante", "Documentation vivante multi-persona",
     "Vient après que les parcours fonctionnent : filmer un écran qui casse "
     "produit une documentation périmée le jour de sa livraison."),
    ("T5", "ops", "Ops et infrastructure",
     "Le déploiement, l'IaC, les vulnérabilités, et les garde-fous des agents."),
    ("T6", "arbitrage", "Arbitrages produit en attente",
     "Des questions ouvertes, pas des défauts. La Méthode Foyer les veut en "
     "RFC, discutées avant d'être tranchées — jamais tranchées en silence "
     "dans le code."),
    # Ajoutées le 2026-12-22 : le PO élargit la 0.1.0 à toutes les issues
    # ouvertes et aux constats des nouveaux personas de Foyer.
    ("T7", "conformite", "Conformité — données personnelles et engagements",
     "Ce que la personne concernée peut exiger, et ce que les documents "
     "publiés affirment. Un avis qualifié valide les points de droit."),
    ("T8", "marche", "Marché — dire vrai et trouver un premier client",
     "Un besoin non réfuté reste une hypothèse. Rien dans le dépôt ne "
     "prouve encore un pilote."),
    ("T9", "longue-portee", "Longue portée — au périmètre, en dernier",
     "Issues prévues en 0.5 à 0.7, ramenées dans la 0.1.0 par la décision du "
     "2026-12-22. Trop grosses pour S, M ou L : à découper avant chiffrage."),
]

# ── Les capacités ─────────────────────────────────────────────────────────
# (id, titre, priorité MoSCoW, issues, taille par issue)
#
# La priorité ORDONNE, elle ne retire rien. La décision du 2026-09-06 a mis
# les 84 au périmètre du tag ; seul le superviseur peut la défaire.
CAPACITES = [
    ("C1.1", "E1", "Une assemblée générale aboutit, de la convocation au PV", "Must",
     # #840 retirée le 2026-09-12 : fermée (Art. 3.87 §2, résolution sans point
     # d'ordre du jour). La garde du script l'exigeait — un backlog qui cite des
     # tickets fermés cesse d'être lu.
     {576: "L", 577: "L", 581: "M",
      # Recette du 2026-10-20 : le vote, la convocation, l'ordre du jour, la
      # checklist de clôture. #780, #848 et #850 retirées, fermées.
      1004: "L", 1005: "M", 1006: "M", 1015: "S",
      # Rattachées le 2026-12-22.
      1084: "M"}),
    ("C1.2", "E1", "Le procès-verbal fait foi", "Should",
     {578: "L", 579: "L"}),
    # #881 ajoutée le 2026-09-13, relevée en instruisant #864 : cinq
    # transitions de dépense journalisent toutes `ExpenseMarkedPaid`. Le
    # registre affirme un paiement là où la dépense a été annulée ou
    # dé-payée. Elle est de C1.3 par définition — « le registre atteste ce
    # qu'il DÉCLARE » — et c'est le même défaut que #780 a corrigé pour les
    # assemblées, dont le commentaire dans `audit.rs` le disait déjà.
    ("C1.3", "E1", "Le registre légal atteste ce qu'il déclare", "Must",
     {846: "M"}),
    ("C1.4", "E1", "Les organes de contrôle existent", "Could",
     {582: "M", 583: "L", 980: "M", 1019: "S"}),
    ("C1.5", "E1", "L'état daté a un destinataire identifié", "Should",
     {855: "L"}),
    # Ajoutée le 2026-10-20 (recette du cycle de vie) : le parcours de
    # l'incident s'arrête avant sa clôture lisible.
    ("C1.6", "E1", "Un incident se signale, se confie et se clôt avec son rapport", "Should",
     {977: "M", 1017: "S"}),

    # C2.1 et C2.2 tenues : #852 et #867 fermées.
    ("C2.3", "E2", "Les fonds affectés sont une entité, pas une convention", "Could",
     {635: "L"}),
    # C2.4 et C2.5 ajoutées le 2026-10-20 (recette du cycle de vie). La
    # répartition au centime tient ; ce qui manque est en amont (le budget
    # voté) et en aval (ce que la comptabilité en écrit).
    ("C2.4", "E2", "Le budget appliqué est celui qu'une AG a adopté, fonds de réserve compris", "Must",
     {1007: "M", 1011: "M"}),
    ("C2.5", "E2", "La comptabilité d'une ACP est juste et lisible", "Must",
     {1008: "L", 1009: "L", 1010: "L", 1016: "M", 1003: "M", 1012: "M",
      1018: "M", 1013: "S"}),

    ("C3.1", "E3", "Les modules communautaires sont atteignables", "Should",
     {779: "L"}),
    ("C3.2", "E3", "Le syndic a un rôle dans la communauté", "Could",
     {587: "M", 588: "M", 589: "S"}),
    ("C3.3", "E3", "Une ACP active les modules qu'elle veut", "Could",
     {585: "L", 586: "M", 590: "M", 591: "L"}),

    # #882 ajoutée le 2026-09-13, relevée en instruisant #864 : dix-huit
    # gestionnaires écrivent `_user: AuthenticatedUser`, c'est-à-dire qu'ils
    # DÉCLARENT ne pas se servir de l'identité reçue. Le motif est exact, là
    # où celui de #864 est un plafond textuel. Deux de ces routes listent les
    # arriérés de l'instance entière — `get_overdue_calls()` ne prend AUCUN
    # argument — ce qui en fait une fuite de donnée personnelle financière et
    # non un simple défaut de cloisonnement.
    ("C4.1", "E4", "Toute route décide de l'identité qu'elle reçoit", "Must",
     {864: "L", 976: "M", 972: "S",
      # Rattachées le 2026-12-22.
      1042: "M", 1113: "S", 1118: "S", 1120: "S", 1126: "S", 1129: "S",
      1131: "S", 1134: "S", 1136: "S", 962: "S"}),
    ("C4.2", "E4", "Le périmètre est l'ACP, et il survit à la navigation", "Must",
     {694: "L", 798: "L", 841: "M", 868: "S",
      # Recette du 2026-10-20 : la fiche reliée au compte est la racine.
      1001: "L", 1027: "L", 1021: "M", 1024: "S", 969: "M"}),
    # C4.3 tenue : #842 fermée.
    ("C4.4", "E4", "Un prestataire reçoit un seul lien", "Should",
     {835: "L", 1002: "L"}),
    ("C4.5", "E4", "Les erreurs sont typées, pas classées par sous-chaînes", "Should",
     {762: "L", 555: "L"}),

    ("C5.1", "T1", "Le socle visuel : jetons, icônes, libellés traduits", "Should",
     {797: "L", 834: "L",
      # Balayage, vitrine et recette : des écrans qui cassent, des menus qui
      # mentent, des UUID à la place des noms.
      968: "M", 975: "M", 971: "S", 1014: "S", 1020: "S", 1022: "M",
      1023: "S", 1025: "S", 1026: "S"}),
    ("C5.2", "T1", "Le contrat de tests tient la refonte", "Must",
     {802: "L"}),
    ("C5.3", "T1", "Les huit maquettes sont implémentées", "Could",
     {556: "L", 818: "L", 820: "L", 821: "M", 822: "M", 823: "L", 824: "L",
      825: "L", 826: "L", 827: "M"}),

    ("C6.1", "T2", "L'audit d'accessibilité voit les écrans authentifiés", "Should",
     {592: "M"}),
    # #871 retirée le 2026-09-13 : fermée COMPLETED le 2026-09-13 à 05:03.
    # Sa propre garde l'exigeait — « un backlog qui cite des tickets fermés
    # cesse d'être lu ». Même geste que pour #840 le 2026-09-12.
    # C6.2 tenue : #866 et #869 fermées.

    # #877 ajoutée le 2026-09-12, relevée en exécutant le Gantt : le gate
    # `integration` est rouge sur UN test, `s3_storage_roundtrip`, parce que
    # le tag `minio/minio:RELEASE.2025-02-28T09-55-16Z` n'est plus servi par
    # Docker Hub. Un verdict de CI qui dépend d'une décision de publication
    # tierce n'est pas un verdict — et le registre le déclarait 🟢.
    # #880 ajoutée le 2026-09-13 : le banc de recette porte un backend en
    # hot reload, et une recompilation en cours de campagne produit des
    # échecs en masse qu'aucun artefact ne distingue d'une régression.
    # Elle est de C7.1 par nature — « la recette peut s'EXÉCUTER » suppose
    # qu'elle puisse s'exécuter de façon reproductible, ce que ce banc ne
    # permet pas. Et elle conditionne #832 : départager « cascade d'un 502 »
    # de « défaut réel » n'a pas de réponse stable sur un banc instable.
    # #832 retirée le 2026-09-13 : FERMÉE sur mesure. Ses quinze specs sont
    # vertes, et pas une n'a été touchée — la cause était unique (#718,
    # bcrypt tenant le thread de travail) et elle produisait des 502 que
    # l'issue lisait comme quinze défauts distincts.
    #
    # #877 RESTE, et c'est volontaire. Son correctif est vert en local
    # (`storage_s3` rend `1 passed`, code 0), mais son premier critère de
    # sortie dit « vert EN CI » — et la CI ne l'a pas vu, les commits
    # n'étant pas poussés. Un critère écrit ne se déclare pas rempli parce
    # qu'on en a rempli un voisin.
    ("C7.1", "T3", "La recette peut se connecter et s'exécuter", "Must",
     {880: "M", 966: "M", 983: "S",
      # Rattachées le 2026-12-22.
      942: "S", 954: "S", 955: "S"}),
    # #913 ajoutée le 2026-09-15, sur décision du PO : relire une promotion
    # à l'ENVERS de la pyramide — la vitrine d'abord, les unitaires en
    # dernier. Elle est de C7.2 parce qu'elle dit comment la taxonomie se
    # CONSOMME, là où #427 dit comment elle se mesure. Prolonge #875 : la
    # profondeur atteinte remplace le compteur binaire « a-t-il ouvert le
    # diff ».
    ("C7.2", "T3", "La taxonomie des tests est la gate de release", "Should",
     {427: "L", 913: "S",
      # Rattachées le 2026-12-22.
      875: "M"}),
    # Story habilitante (Sprint 0). La Méthode Foyer : « sans elle, aucune
    # autre story ne peut boucler » — et sur un projet existant, « c'est une
    # story de correction structurelle dédiée qui BLOQUE le reste du backlog
    # tant qu'elle n'est pas fermée ». Ajoutée le 2026-09-12.
    ("C7.3", "T3", "La boucle d'agents peut tourner", "Must",
     # #876 ajoutée le 2026-09-12 : #873 rend les vidéos téléchargeables, elle
     # ne les rend pas LISIBLES. Sans narration ni chapitres, arbitrer une
     # branche coûte un visionnage complet — et l'arbitre unique s'effondre.
     {999: "L"}),

    ("C8.1", "T4", "Les six parcours par persona sont filmés", "Could",
     {805: "M", 806: "L", 808: "M", 809: "M", 974: "M"}),
    ("C8.2", "T4", "Les quatre workflows transverses sont filmés", "Could",
     {810: "L", 811: "M", 812: "M", 817: "M"}),
    ("C8.3", "T4", "Les cent specs e2e racontent le produit par persona", "Could",
     {813: "L"}),
    ("C8.4", "T4", "La documentation est rangée et publiée", "Could",
     {854: "M", 595: "S", 963: "S",
      # #1030 ajoutée le 2026-10-20 : le tableau d'ordonnancement de ce
      # livrable est écrit en dur et a ignoré le reclassement du même jour.
      1030: "S",
      # Rattachées le 2026-12-22.
      970: "S", 1049: "M", 1061: "P", 1083: "M", 1087: "M"}),

    ("C9.1", "T5", "Le déploiement tient la charge et le partage du réseau", "Should",
     {731: "M", 515: "L", 453: "M", 973: "M",
      # Rattachées le 2026-12-22.
      943: "S", 953: "S", 1143: "L"}),
    ("C9.2", "T5", "L'IaC est testée et relue", "Could",
     {355: "L", 354: "L", 967: "S"}),
    ("C9.3", "T5", "Les vulnérabilités connues sont fermées", "Should",
     {432: "M",
      # Rattachées le 2026-12-22.
      1053: "M"}),
    ("C9.4", "T5", "Les garde-fous des agents sont audités", "Could",
     {425: "L", 429: "L"}),

    # Ajoutée le 2026-10-20 : le critère de sortie n°2 du jalon zéro, repoussé
    # après Taginy mais toujours au périmètre de la 0.1.0.
    ("C9.5", "T5", "La 0.1.0 est taguée et déployée par Sluis", "Must",
     {1000: "M"}),

    # ── Élargissement du 2026-12-22 ────────────────────────────────────────
    ("C1.7", "E1", "La copropriété survit au changement de syndic", "Must",
     {1046: "P", 1056: "P", 1057: "P", 1058: "P", 1068: "M", 1069: "L",
      1070: "L", 1071: "M", 1072: "L", 1073: "L", 1074: "M"}),
    ("C1.8", "E1", "Le produit dit le droit belge tel qu'il est", "Must",
     {1062: "P", 1054: "M", 1067: "S", 1085: "S", 1086: "M"}),
    ("C2.6", "E2", "Un copropriétaire peut régler ce qu'on lui demande", "Must",
     {}),
    ("C4.6", "E4", "Chaque donnée métier est rattachée à son ACP", "Must",
     {1059: "P", 1075: "L", 1076: "L", 1077: "L", 1078: "L", 1079: "L"}),
    ("C4.7", "E4", "L'isolation entre ACP est tenue par la base", "Must",
     {1060: "P", 1080: "L", 1081: "M", 1082: "L"}),
    ("C4.8", "E4", "Le MCP applique les mêmes droits que l'API", "Must",
     {1055: "P", 1063: "S", 1065: "S", 1066: "S", 1124: "S", 1151: "S"}),
    ("C4.9", "E4", "Compte, rôle et session sont sûrs de bout en bout", "Must",
     {960: "S", 961: "S", 1064: "S", 1108: "S", 1122: "S", 1135: "S",
      1145: "S", 1146: "S", 1155: "S"}),
    # Le rétrofit Foyer (ADR 0061) vit ici : une seule entrée, un seul jeu.
    ("C7.4", "T3", "Un même jeu de gates en local, sur feature/dev et sur main",
     "Must",
     {938: "S", 940: "M", 957: "S", 958: "S", 959: "S", 1039: "M", 1048: "M",
      1088: "M", 1093: "S", 1140: "M", 1141: "S", 1142: "S", 1144: "M",
      1149: "M",
      # Chapeau des 88 constats, comptés un à un par CONSTATS.
      1173: "P"}),
    ("C9.6", "T5", "Une donnée réelle se sauvegarde et se restaure", "Must", {}),
    ("C12.1", "T7", "Une personne exerce ses droits sur ses données", "Must", {}),
    ("C12.2", "T7", "Les documents publiés disent ce que le produit fait",
     "Must", {}),
    ("C13.1", "T8", "Les pages publiques disent vrai et ouvrent une entrée",
     "Must", {}),
    ("C13.2", "T8", "Un premier client est nommé et suivi", "Should", {}),
    ("C14.1", "T9", "Exploiter sur un cluster K3s", "Could",
     {266: "X", 267: "X", 268: "X"}),
    ("C14.2", "T9", "Fonctionner hors ligne et en application installée",
     "Could", {98: "X", 295: "X", 296: "X", 297: "X", 298: "X", 299: "X"}),
    ("C14.3", "T9", "Objets connectés, IA et API publique", "Could",
     {94: "X", 109: "X", 111: "X"}),
    ("C14.4", "T9", "Explorations et gouvernance", "Could",
     {48: "X", 344: "X", 353: "X", 428: "X"}),

    ("C10.1", "T6", "Le groupe « Communauté » du comptable est tranché", "Must",
     {856: "S"}),
]

# "P" : issue chapeau, dont le coût est celui de ses filles. "X" : trop grosse
# pour être chiffrée avant découpage. Les deux comptent zéro, et le livrable le
# DIT : une issue non chiffrée n'est pas une issue gratuite.
JOURS = {"S": 0.5, "M": 0.75, "L": 1.0, "P": 0.0, "X": 0.0}
# Un tour = un aller-retour rouge/vert/bleu. Première passe, resserrée par le
# CSI story après story — la méthode le prévoit explicitement.
TOURS = {"S": 2, "M": 3, "L": 4, "P": 0, "X": 0}

# Un commit de la branche cite l'issue comme correctif. À fermer sur preuve,
# par le PO : ce script ne ferme rien.
A_VERIFIER = {943, 953, 954, 955, 957, 958, 959, 960, 961, 1064, 1065, 1066,
              1067, 1108, 1113, 1118, 1120, 1122, 1124, 1126, 1129, 1131, 1134,
              1135, 1136, 1145, 1146, 1151, 1155}

# Les constats des personas n'ont pas d'issue propre : leur chapeau est #1173,
# où le PO a décidé de publier le détail le 2026-12-23.
with open(os.path.join(DEPOT, "docs", "maury", "release-0.1.0",
                       "constats-personas.json"), encoding="utf-8") as _f:
    CONSTATS = json.load(_f)["constats"]


def stories_ecrites():
    """Les stories préparées dans le dépôt, vague par vague.

    Une issue est prête si son corps porte les huit éléments OU si sa story est
    ici. Le fan-out, lui, ne lit que le corps : recopier avant de le lancer.
    """
    dossier = os.path.join(DEPOT, "docs", "maury", "release-0.1.0")
    trouvees = {}
    for nom in sorted(os.listdir(dossier)):
        if not nom.startswith("stories-vague-"):
            continue
        with open(os.path.join(dossier, nom), encoding="utf-8") as f:
            for bloc in f.read().split("\n### ")[1:]:
                trouvees[bloc.split(" — ")[0].lstrip("#")] = bloc
    return trouvees


def _toutes():
    """Toutes les issues ouvertes, par REST et page à page.

    Depuis le 2026-12-22 le périmètre n'est plus une étiquette : c'est tout ce
    qui est ouvert. `gh issue list` passe par GraphQL, que certains
    environnements refusent ; `gh api` marche partout.
    """
    if not _toutes.cache:
        page = 1
        while True:
            lot = json.loads(subprocess.run(
                ["gh", "api", "repos/{owner}/{repo}/issues?state=open"
                 f"&per_page=100&page={page}"],
                capture_output=True, text=True, cwd=DEPOT, check=True).stdout)
            _toutes.cache += [i for i in lot if "pull_request" not in i]
            if len(lot) < 100:
                break
            page += 1
    return _toutes.cache


_toutes.cache = []


def issues_ouvertes():
    return {i["number"]: i for i in _toutes()}


def verifier(vivantes):
    """Le classement doit être exhaustif et exclusif. Sinon on s'arrête."""
    classees = {}
    doublons = []
    for cid, _, _, _, issues in CAPACITES:
        for n in issues:
            if n in classees:
                doublons.append((n, classees[n], cid))
            classees[n] = cid

    connues = {c[0] for c in CAPACITES}
    egares = [c["id"] for c in CONSTATS if c["capacite"] not in connues]
    manquantes = sorted(set(vivantes) - set(classees))
    fantomes = sorted(set(classees) - set(vivantes))

    erreurs = []
    if egares:
        erreurs.append("Constats sans capacité : " + ", ".join(egares))
    if doublons:
        erreurs.append("Issues classées deux fois :\n" + "\n".join(
            f"  #{n} : {a} et {b}" for n, a, b in doublons))
    if manquantes:
        erreurs.append(
            "Issues ouvertes que le classement ignore :\n" + "\n".join(
                f"  #{n}  {vivantes[n]['title'][:72]}" for n in manquantes)
            + "\n\n  Une issue non classée n'a pas d'épopée, donc pas de "
              "capacité, donc aucun palier à franchir. Rattachez-la.")
    if fantomes:
        erreurs.append(
            "Issues classées mais fermées ou hors périmètre :\n" + "\n".join(
                f"  #{n}" for n in fantomes)
            + "\n\n  Retirez-les : un backlog qui cite des tickets fermés "
              "cesse d'être lu.")
    return classees, erreurs


def corps_des_issues():
    """Le CORPS, pas les commentaires : c'est lui qu'un agent lit en reprenant
    un ticket, et un commentaire se fait enterrer par les quarante suivants."""
    return {i["number"]: i["body"] or "" for i in _toutes()}


SORTIE = os.path.join(DEPOT, "docs", "BACKLOG_STRUCTURE_v0_1_0.md")

NON_SIGNE = [
    "signature_humaine:",
    "  date: null",
    "  nom: null",
    "  role: null",
    "  etat: NON SIGNÉ — en attente de validation du superviseur",
]


def signature_existante():
    """Relit le bloc `signature_humaine` du livrable déjà écrit.

    Le reste du document se régénère ; la signature, non. C'est la seule
    ligne que le script n'a pas produite, et l'écraser à chaque génération
    obligerait le superviseur à re-signer un document qu'il a déjà relu —
    ce qui viderait la signature de son sens.

    On ne reporte QUE le bloc, tel quel, sans l'interpréter : un état signé
    reste signé, un état vide reste vide. Le script ne signe jamais.
    """
    try:
        with open(SORTIE, encoding="utf-8") as f:
            lignes = f.read().split("\n")
    except OSError:
        return NON_SIGNE

    if not lignes or lignes[0].strip() != "---":
        return NON_SIGNE

    bloc, dedans = [], False
    for ligne in lignes[1:]:
        if ligne.strip() == "---":
            break
        if ligne.startswith("signature_humaine:"):
            dedans = True
            bloc.append(ligne)
        elif dedans and ligne.startswith("  "):
            bloc.append(ligne)
        elif dedans:
            break
    return bloc if bloc else NON_SIGNE


def livrable(vivantes, classees):
    corps = corps_des_issues()
    ecrites = stories_ecrites()
    for num in corps:
        if _pret.manquants(corps[num]):
            corps[num] = ecrites.get(str(num), corps[num])
    prets_c = {c["id"] for c in CONSTATS
               if c["id"] in ecrites and not _pret.manquants(ecrites[c["id"]])}
    par_epopee = {}
    for cid, eid, titre, moscow, issues in CAPACITES:
        par_epopee.setdefault(eid, []).append((cid, titre, moscow, issues))

    out = []
    w = out.append

    constats_de = {}
    for c in CONSTATS:
        constats_de.setdefault(c["capacite"], []).append(c)
    tailles = lambda cid, iss: (list(iss.values())
                                + [c["taille"] for c in constats_de.get(cid, [])])
    toutes = [t for cid, _, _, _, iss in CAPACITES for t in tailles(cid, iss)]
    total_j = sum(JOURS[t] for t in toutes)
    total_t = sum(TOURS[t] for t in toutes)

    # BMAD : « Chaque livrable doit inclure un frontmatter de signature
    # humaine — trace obligatoire pour le répondre-de. » Il reste VIDE tant
    # que le superviseur n'a pas relu : déclarer signé un livrable qui ne
    # l'est pas serait précisément la faute que la signature doit empêcher.
    #
    # Mais une signature est un fait HUMAIN, et tout le reste est généré :
    # la régénérer à `null` effacerait le seul élément que le script n'a pas
    # produit. On la relit donc dans le fichier existant et on la reporte.
    w("---")
    w("livrable: Epics & User Stories (BMAD phase E — TOGAF Solutions)")
    w("projet: KoproGo")
    w("jalon: v0.1.0")
    w("genere_par: scripts/backlog-structure.py")
    for ligne in signature_existante():
        w(ligne)
    w("---")
    w("")
    w("# Backlog structuré — v0.1.0")
    w("")
    w("*Épopées et capacités. Généré par `scripts/backlog-structure.py` : ne pas")
    w("éditer à la main, la prochaine génération écraserait la correction.*")
    w("")
    w(f"**{len(vivantes)} issues ouvertes et {len(CONSTATS)} constats sans "
      "issue**, "
      f"{len(EPOPEES)} épopées, {len(CAPACITES)} capacités. "
      f"Classement exhaustif et exclusif : chaque issue appartient à exactement")
    w("une capacité, et une issue non classée fait échouer la génération.")
    w("")
    w("## Comment lire ce document")
    w("")
    w("Le WBS classe par **provenance** — d'où vient le ticket. Celui-ci classe")
    w("par **capacité** — ce que le produit saura faire quand elle sera tenue.")
    w("Les deux servent : le WBS dit le périmètre, celui-ci dit l'ordre et le")
    w("coût.")
    w("")
    w("Les épopées de domaine ne sont pas inventées ici : ce sont les **quatre**")
    w("**contextes bornés** que `backend/tests/architecture.rs` déclare et dont")
    w("il interdit les dépendances croisées. Le backlog dit donc ce que le code")
    w("dit déjà.")
    w("")
    w("**Must / Should / Could ordonne, et ne retire rien.** Un `Could` veut dire")
    w("« en dernier », pas « hors release ». Seule exception, décidée par le PO le")
    w("2026-12-22 (A1) : les issues de longue portée, C14.1 à C14.4, sont cadrées")
    w("ici mais **ne retiennent pas le tag**.")
    w("")
    w("Les constats `SEC`, `TST`, `CNF`, `UX`, `EXP`, `MAR` viennent de la revue")
    w("des personas du 2026-12-22, et `RET` du rétrofit (ADR 0061). Le détail de")
    w("chacun, « réservés » compris, est dans #1173.")
    w("")
    w("Taille `P` : issue chapeau, comptée dans ses filles. Taille `X` : à")
    w("découper, **non chiffrée**. « à fermer ? » : un commit la cite comme")
    w("corrigée ; le PO ferme, sur preuve.")
    w("")
    w("Une capacité est **tenue** quand ses issues sont fermées *et* qu'un test")
    w("la traverse de bout en bout. Une fonctionnalité codée n'est pas une")
    w("capacité disponible.")
    w("")
    # ── Préparation ────────────────────────────────────────────────────
    pretes = [n for n in vivantes if not _pret.manquants(corps.get(n, ""))]
    w("## Préparation des stories")
    w("")
    w("Une capacité **structurée** n'est pas une capacité **prête**. La Méthode")
    w("Foyer pose huit éléments sans lesquels une story n'entre pas en")
    w("fabrication ; le Scrum Master de conception l'écrit sans détour :")
    w("« aucune story n'est prête sans elles ».")
    w("")
    w("| Élément | Ce qu'il pré-engage |")
    w("|---|---|")
    w("| Récit *En tant que… je veux… afin de…* | à qui ça sert, donc ce qu'on "
      "peut retirer |")
    w("| Critères Gherkin | le critère, **avant** la génération |")
    w("| `@happy` | le chemin nominal |")
    w("| `@negative` | les entrées invalides et les échecs attendus |")
    w("| `@edge` | les bornes : vide, max, concurrence |")
    w("| `@security` | abus, injection, autorisation |")
    w("| Couche(s) | où le code atterrit, donc quelles gardes s'appliquent |")
    w("| Taille + tours | le coût, sur les deux axes |")
    w("")
    w(f"**{len(pretes)} issues sur {len(vivantes)}** et **{len(prets_c)} constats "
      f"sur {len(CONSTATS)}** portent les huit,")
    w("dans le corps de l'issue ou dans `docs/maury/release-0.1.0/stories-vague-*.md`.")
    w("")
    w("Le chiffre n'est pas écrit à la main : `scripts/backlog-pret.py` le relève")
    w("à chaque exécution, et cette page est générée. Un taux de préparation")
    w("recopié vieillit en trois jours sans que personne s'en aperçoive — c'est")
    w("arrivé à la section « Ordre d'exécution » du WBS, dont les quatre")
    w("premières étapes désignent des issues toutes fermées.")
    w("")
    w("Le script cherche des marqueurs de **forme**, pas du sens : une issue qui")
    w("écrit `@security` au-dessus d'un critère creux est comptée. C'est une")
    w("**borne haute**, jamais un verdict.")
    w("")
    w("### Le neuvième élément, propre à ce dépôt : le témoin")
    w("")
    w("Un test écrit après coup peut ne rien garder. Une assertion du banc")
    w("mobile comparait `document.scrollWidth` à `window.innerWidth`, deux")
    w("valeurs qui grandissent ensemble : elle **ne pouvait pas échouer**, et")
    w("cachait un vrai débordement. Toute story livrée ici porte donc : **le")
    w("défaut est remis, et le test doit échouer.**")
    w("")
    w("### La règle de préparation")
    w("")
    w("Une story est mise au gabarit **quand elle devient la prochaine étape**,")
    w("pas trois semaines avant. Tout préparer d'un coup serait une correction")
    w("de masse et produirait des stories creuses. La préparation suit donc les")
    w("rangs de la section « Ordre » : le rang 1 est écrit, les autres attendent.")
    w("")

    for eid, slug, titre, propos in EPOPEES:
        caps = par_epopee.get(eid, [])
        ts = [t for c, _, _, iss in caps for t in tailles(c, iss)]
        jours, tours = sum(JOURS[t] for t in ts), sum(TOURS[t] for t in ts)
        n = sum(len(iss) for _, _, _, iss in caps)
        w(f"## {eid} — {titre}")
        w("")
        w(f"`epic:{slug}` · {n} issues · {jours:.2f} j · {tours} tours")
        w("")
        w(propos)
        w("")
        for cid, ctitre, moscow, issues in caps:
            cs = constats_de.get(cid, [])
            cj = sum(JOURS[t] for t in tailles(cid, issues))
            ct = sum(TOURS[t] for t in tailles(cid, issues))
            w(f"### {cid} — {ctitre}")
            w("")
            pretes = sum(1 for n in issues
                         if not _pret.manquants(corps.get(n, "")))
            pretes += sum(1 for c in cs if c["id"] in prets_c)
            w(f"**{moscow}** · `cap:{cid}` · {len(issues)} issues, {len(cs)} constats · "
              f"{cj:.2f} j · {ct} tours · **{pretes}/{len(issues) + len(cs)} prêtes**")
            w("")
            w("| Issue | Titre | Taille | Prête |")
            w("|---|---|---|---|")
            for num in sorted(issues):
                t = vivantes[num]["title"].replace("|", "\\|")
                if len(t) > 80:
                    t = t[:77] + "…"
                trous = _pret.manquants(corps.get(num, ""))
                marque = "oui" if not trous else f"manque {len(trous)}/8"
                if num in A_VERIFIER:
                    marque = "à fermer ?"
                w(f"| [#{num}](https://github.com/gilmry/koprogo/issues/{num}) "
                  f"| {t} | {issues[num]} | {marque} |")
            for c in cs:
                w(f"| {c['id']} | {c['titre']} | {c['taille']} | "
                  f"{'oui' if c['id'] in prets_c else 'à écrire'} |")
            w("")

    w("## Estimation")
    w("")
    w("| Épopée | Issues | Constats | Jours | Tours |")
    w("|---|---:|---:|---:|---:|")
    for eid, slug, titre, _ in EPOPEES:
        caps = par_epopee.get(eid, [])
        n = sum(len(iss) for _, _, _, iss in caps)
        ts = [t for c, _, _, iss in caps for t in tailles(c, iss)]
        k = sum(len(constats_de.get(c, [])) for c, _, _, _ in caps)
        j, t = sum(JOURS[x] for x in ts), sum(TOURS[x] for x in ts)
        w(f"| {eid} — {titre.split('—')[0].strip()} | {n} | {k} | {j:.2f} | {t} |")
    w(f"| **Total** | **{len(vivantes)}** | **{len(CONSTATS)}** "
      f"| **{total_j:.2f}** | **{total_t}** |")
    w("")
    w(f"Le total **ne compte pas** les {toutes.count('X')} issues de taille `X`.")
    w("")
    w("`S` = 0,5 j · `M` = 0,75 j · `L` = 1 j — wall-clock du superviseur, pas")
    w("temps machine. Les tours mesurent l'autre axe, le coût en tokens.")
    w("")
    w("**Ce sont des bornes hautes de première passe.** La méthode prévoit")
    w("qu'elles soient resserrées story après story par le CSI, à partir du réel")
    w("observé. Les publier non resserrées est le seul moyen d'avoir un point de")
    w("départ falsifiable ; les publier comme un engagement serait une faute.")
    w("")

    w("## Ordre")
    w("")
    w("| Rang | Capacités | Pourquoi ce rang |")
    w("|---|---|---|")
    w("| 1 | C7.4, C7.3, C7.1, C9.3 | Le filet : une commande rejoue tous les "
      "gates, et la CI tourne. Sans lui, aucun vert ne prouve rien. |")
    w("| 2 | C4.1, C4.8, C4.9, C12.1, C9.6 | Ce qui expose ou perd la donnée "
      "d'autrui. Préalable à toute copropriété réelle. |")
    w("| 3 | C1.7, C4.6, C4.7, C4.2 | L'ACP au centre : mandat, accès, "
      "rattachement, puis isolation en base. |")
    w("| 4 | C1.1, C1.3, C1.8, C2.4, C2.5, C2.6 | L'assemblée aboutit et les "
      "comptes sont justes. |")
    w("| 5 | C5.2, C5.1, C10.1, puis les autres `Should` et `Could` de E1 à T8 | "
      "Écrans, communauté, documents, parcours filmés. |")
    w("| 6 | C9.5 | La revue humaine signée, puis le tag. |")
    w("| 7 | C14.1 à C14.4 | Longue portée, après le tag (A1). |")
    w("")
    w("C12.2 et C13.1 corrigent des textes publics faux : sans dépendance, elles "
      "peuvent partir dès la signature. C13.2, le pilote, part en même temps (A13).")
    w("")
    w("---")
    w("")
    w("*Dérivé du Manifeste Maury (CC BY-SA 4.0). Gabarit BMAD phase E :")
    w("`foyer/bmad/livrables/epics-stories.template.md`.*")
    return "\n".join(out) + "\n"


def appliquer(vivantes, classees):
    """Pose `epic:<slug>` et `cap:<id>` sur chaque issue."""
    epopee_de = {cid: eid for cid, eid, _, _, _ in CAPACITES}
    slug_de = {eid: slug for eid, slug, _, _ in EPOPEES}

    existantes = {l["name"] for l in json.loads(subprocess.run(
        ["gh", "label", "list", "--limit", "300", "--json", "name"],
        capture_output=True, text=True, cwd=DEPOT, check=True).stdout)}

    voulues = {f"epic:{s}" for s in slug_de.values()}
    voulues |= {f"cap:{c}" for c in classees.values()}
    for nom in sorted(voulues - existantes):
        subprocess.run(["gh", "label", "create", nom, "--force",
                        "--color", "0E8A16" if nom.startswith("epic") else "C2E0C6",
                        "--description", "Backlog structuré v0.1.0"],
                       cwd=DEPOT, check=True, capture_output=True)
        print(f"  étiquette créée : {nom}")

    for num, cid in sorted(classees.items()):
        actuelles = {l["name"] for l in vivantes[num]["labels"]}
        cibles = {f"epic:{slug_de[epopee_de[cid]]}", f"cap:{cid}"}
        a_poser = cibles - actuelles
        a_retirer = {l for l in actuelles
                     if (l.startswith("epic:") or l.startswith("cap:"))
                     and l not in cibles}
        if not a_poser and not a_retirer:
            continue
        cmd = ["gh", "issue", "edit", str(num)]
        for l in sorted(a_poser):
            cmd += ["--add-label", l]
        for l in sorted(a_retirer):
            cmd += ["--remove-label", l]
        subprocess.run(cmd, cwd=DEPOT, check=True, capture_output=True)
        print(f"  #{num} → {' '.join(sorted(cibles))}")


def main():
    vivantes = issues_ouvertes()
    classees, erreurs = verifier(vivantes)
    if erreurs:
        print("\n\n".join(erreurs), file=sys.stderr)
        return 1
    if "--verifier" in sys.argv:
        print(f"Classement exhaustif : {len(classees)} issues, "
              f"{len(CAPACITES)} capacités, aucun trou.")
        return 0
    if "--appliquer" in sys.argv:
        appliquer(vivantes, classees)
        return 0
    print(livrable(vivantes, classees), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
