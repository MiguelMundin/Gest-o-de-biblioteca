from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from contas.models import Usuario
from contas.permissoes import BIBLIOTECARIO


class RelatoriosTests(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create_user(username="biblio", password="Senha123!", nome_completo="Bibliotecária", email="b@example.com")
        self.usuario.groups.add(Group.objects.get(name=BIBLIOTECARIO))

    def test_relatorio_exige_autenticacao(self):
        self.assertEqual(self.client.get(reverse("relatorios:livros")).status_code, 302)

    def test_operador_acessa_seis_relatorios(self):
        self.client.force_login(self.usuario)
        nomes = ["livros", "exemplares", "funcionarios", "leitores", "emprestimos", "atrasos"]
        for nome in nomes:
            with self.subTest(nome=nome):
                self.assertEqual(self.client.get(reverse(f"relatorios:{nome}")).status_code, 200)
