from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from contas.models import Leitor, Usuario
from contas.permissoes import ADMINISTRADOR, BIBLIOTECARIO, LEITOR


class LeitorModelTests(TestCase):
    def test_bloqueio_exige_motivo(self):
        usuario = Usuario.objects.create_user(username="L001", password="Senha123!", nome_completo="Leitor", email="l@example.com")
        leitor = Leitor(usuario=usuario, matricula="L001", tipo=Leitor.Tipo.ALUNO, situacao=Leitor.Situacao.BLOQUEADO)
        with self.assertRaises(ValidationError):
            leitor.save()


class PermissoesViewsTests(TestCase):
    def setUp(self):
        self.admin = Usuario.objects.create_user(username="admin1", password="Senha123!", nome_completo="Administrador", email="a@example.com")
        self.admin.groups.add(Group.objects.get(name=ADMINISTRADOR))
        self.biblio = Usuario.objects.create_user(username="biblio1", password="Senha123!", nome_completo="Bibliotecário", email="b@example.com")
        self.biblio.groups.add(Group.objects.get(name=BIBLIOTECARIO))
        usuario = Usuario.objects.create_user(username="L001", password="Senha123!", nome_completo="Leitor", email="l@example.com")
        usuario.groups.add(Group.objects.get(name=LEITOR))
        self.leitor = Leitor.objects.create(usuario=usuario, matricula="L001", tipo=Leitor.Tipo.ALUNO)

    def test_catalogo_e_publico(self):
        self.assertEqual(self.client.get(reverse("acervo:catalogo")).status_code, 200)

    def test_visitante_nao_acessa_cadastros(self):
        resposta = self.client.get(reverse("contas:leitores_lista"))
        self.assertEqual(resposta.status_code, 302)

    def test_bibliotecario_nao_acessa_funcionarios(self):
        self.client.force_login(self.biblio)
        self.assertEqual(self.client.get(reverse("contas:funcionarios_lista")).status_code, 403)

    def test_administrador_acessa_funcionarios(self):
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse("contas:funcionarios_lista")).status_code, 200)

    def test_leitor_acessa_somente_a_propria_area(self):
        self.client.force_login(self.leitor.usuario)
        self.assertEqual(self.client.get(reverse("circulacao:area_leitor")).status_code, 200)
        self.assertEqual(self.client.get(reverse("contas:leitores_lista")).status_code, 403)
