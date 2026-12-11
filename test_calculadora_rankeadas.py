import unittest

from calculadora_rankeadas import calcular_rankeadas, calcular_saldo, definir_nivel


class TestSaldo(unittest.TestCase):
    def test_saldo_positivo(self):
        self.assertEqual(calcular_saldo(30, 10), 20)

    def test_saldo_negativo(self):
        self.assertEqual(calcular_saldo(5, 12), -7)

    def test_saldo_zero(self):
        self.assertEqual(calcular_saldo(8, 8), 0)


class TestNivel(unittest.TestCase):
    def test_limites_de_cada_nivel(self):
        casos = {
            0: "Ferro",
            10: "Ferro",
            11: "Bronze",
            20: "Bronze",
            21: "Prata",
            50: "Prata",
            51: "Ouro",
            80: "Ouro",
            81: "Diamante",
            90: "Diamante",
            91: "Lendário",
            100: "Lendário",
            101: "Imortal",
            500: "Imortal",
        }
        for vitorias, esperado in casos.items():
            with self.subTest(vitorias=vitorias):
                self.assertEqual(definir_nivel(vitorias), esperado)


class TestCalculadora(unittest.TestCase):
    def test_retorna_saldo_e_nivel(self):
        self.assertEqual(calcular_rankeadas(60, 15), (45, "Ouro"))


if __name__ == "__main__":
    unittest.main()
