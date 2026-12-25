"""Un gate facultatif ne doit jamais passer pour vert, ni le rester en silence."""

import unittest

import gate as g

BONS = [
    ("test_couverture.py", 0, "\nRan 8 tests in 9s\n\nOK", "\nRan "),
    ("couverture.py", 0, "\n\ncouverture : vert", "\ncouverture : "),
]


def avec(rang, code, sortie):
    faux = list(BONS)
    faux[rang] = (faux[rang][0], code, sortie, faux[rang][3])
    return faux


class Gate(unittest.TestCase):
    def test_vert(self):
        self.assertEqual(g.juger(BONS, True), (g.VERT, "maquette : vert"))

    def test_rouge_facultatif_se_dit(self):
        for faux in (avec(0, 1, "\nRan 8 tests\nFAILED"), avec(1, 1, "\n50 trous\n\ncouverture : rouge")):
            code, phrase = g.juger(faux, False)
            self.assertEqual(code, g.INFORME)
            self.assertIn("ROUGE", phrase)
            self.assertIn("PAS ENCORE OBLIGATOIRE", phrase)
            self.assertNotRegex(phrase, r"\bvert\b")

    def test_rouge_obligatoire_bloque(self):
        self.assertEqual(g.juger(avec(1, 1, "\ncouverture : rouge"), True)[0], g.ROUGE)

    def test_vert_encore_facultatif_bloque(self):
        code, phrase = g.juger(BONS, False)
        self.assertEqual(code, g.ROUGE)
        self.assertIn("OBLIGATOIRE est faux", phrase)

    def test_controle_plante_ou_vide_bloque_toujours(self):
        for faux in (avec(1, 1, "\nTraceback\nKeyError"), avec(0, 5, "\nRan 0 tests in 0s"), avec(1, 0, "\n")):
            for obligatoire in (True, False):
                self.assertEqual(g.juger(faux, obligatoire)[0], g.ROUGE)


if __name__ == "__main__":
    unittest.main()
