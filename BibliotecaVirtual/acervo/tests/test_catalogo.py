from django.test import TestCase
from django.urls import reverse

from acervo.models import Autor, Categoria, Exemplar, Livro


class CatalogoTests(TestCase):
    def setUp(self):
        categoria = Categoria.objects.create(nome="Ciências")
        autor = Autor.objects.create(nome="Autora Exemplo")
        self.ativo = Livro.objects.create(titulo="Livro Visível", categoria=categoria)
        self.ativo.autores.add(autor)
        Exemplar.objects.create(livro=self.ativo, codigo_patrimonial="P001", localizacao="E1")
        self.inativo = Livro.objects.create(titulo="Livro Oculto", categoria=categoria, ativo=False)
        self.inativo.autores.add(autor)

    def test_catalogo_mostra_somente_livros_ativos(self):
        resposta = self.client.get(reverse("acervo:catalogo"))
        self.assertContains(resposta, "Livro Visível")
        self.assertNotContains(resposta, "Livro Oculto")

    def test_detalhe_mostra_disponibilidade(self):
        resposta = self.client.get(reverse("acervo:livro_detalhe", args=[self.ativo.pk]))
        self.assertContains(resposta, "Disponível")
