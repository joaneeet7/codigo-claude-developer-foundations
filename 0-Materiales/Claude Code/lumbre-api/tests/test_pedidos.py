import unittest

from src.pedidos import total_con_envio


class TotalConEnvio(unittest.TestCase):
    def test_suma_el_envio(self):
        self.assertEqual(total_con_envio(20.0), 24.95)

    def test_envio_gratis_desde_60(self):
        self.assertEqual(total_con_envio(60.0), 60.0)


if __name__ == "__main__":
    unittest.main()
