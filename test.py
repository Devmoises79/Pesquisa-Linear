import unittest

from pesquisa import pesquisa_linear  # Importa do arquivo pesquisa.py

class TestPesquisaLinear(unittest.TestCase):

    def test_elemento_presente(self):
        lista = [10, 20, 30, 40, 50]
        self.assertEqual(pesquisa_linear(lista, 30), 2)
        self.assertEqual(pesquisa_linear(lista, 10), 0)
        self.assertEqual(pesquisa_linear(lista, 50), 4)

    def test_elemento_nao_presente(self):
        lista = [1, 2, 3, 4, 5]
        self.assertEqual(pesquisa_linear(lista, 6), -1)
        self.assertEqual(pesquisa_linear(lista, 0), -1)

    def test_lista_vazia(self):
        lista = []
        self.assertEqual(pesquisa_linear(lista, 1), -1)

    def test_multiplas_ocorrencias(self):
        lista = [5, 3, 5, 7, 5]
        self.assertEqual(pesquisa_linear(lista, 5), 0)  # retorna a primeira ocorrência

if __name__ == "__main__":
    unittest.main()
