import unittest
from api import get_device

class TestAPI(unittest.TestCase):

    # 1. Validar tipo de dato
    def test_tipo_dato(self):
        data = get_device(1)
        self.assertIsInstance(data, dict)

    # 2. Validar atributo
    def test_atributo(self):
        data = get_device(1)
        self.assertIn("id", data)

    # 3. Validar valor esperado
    def test_valor(self):
        data = get_device(1)
        self.assertEqual(data["id"], 1)

if __name__ == "__main__":
    unittest.main()
