from datetime import timedelta

from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from acervo.models import Autor, Categoria, Exemplar, Livro
from contas.models import Leitor, Usuario
from contas.permissoes import BIBLIOTECARIO, LEITOR
from circulacao.models import Emprestimo
from circulacao.services import cancelar_emprestimo, registrar_devolucao, registrar_emprestimo


class ServicosCirculacaoTests(TestCase):
    def setUp(self):
        self.operador = Usuario.objects.create_user(username="bibliotecaria", password="Senha123!", nome_completo="Bibliotecária Teste", email="biblio@example.com")
        self.operador.groups.add(Group.objects.get(name=BIBLIOTECARIO))
        usuario_leitor = Usuario.objects.create_user(username="A001", password="Senha123!", nome_completo="Leitor Teste", email="leitor@example.com")
        usuario_leitor.groups.add(Group.objects.get(name=LEITOR))
        self.leitor = Leitor.objects.create(usuario=usuario_leitor, matricula="A001", tipo=Leitor.Tipo.ALUNO)
        categoria = Categoria.objects.create(nome="Literatura")
        autor = Autor.objects.create(nome="Autor Teste")
        self.livro = Livro.objects.create(titulo="Livro Teste", categoria=categoria)
        self.livro.autores.add(autor)
        self.exemplar = Exemplar.objects.create(livro=self.livro, codigo_patrimonial="EX-001", localizacao="A1")

    def novo_exemplar(self, numero):
        return Exemplar.objects.create(livro=self.livro, codigo_patrimonial=f"EX-{numero:03}", localizacao="A1")

    def test_registra_emprestimo_por_quatorze_dias(self):
        emprestimo = registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        self.exemplar.refresh_from_db()
        self.assertEqual(emprestimo.data_prevista, emprestimo.data_emprestimo + timedelta(days=14))
        self.assertEqual(self.exemplar.situacao, Exemplar.Situacao.EMPRESTADO)

    def test_impede_quarto_emprestimo(self):
        registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        registrar_emprestimo(self.leitor, self.novo_exemplar(2), self.operador)
        registrar_emprestimo(self.leitor, self.novo_exemplar(3), self.operador)
        with self.assertRaisesMessage(ValidationError, "limite de três"):
            registrar_emprestimo(self.leitor, self.novo_exemplar(4), self.operador)

    def test_impede_emprestimo_para_leitor_bloqueado(self):
        self.leitor.situacao = Leitor.Situacao.BLOQUEADO
        self.leitor.motivo_bloqueio = "Pendência administrativa"
        self.leitor.save()
        with self.assertRaisesMessage(ValidationError, "ativo"):
            registrar_emprestimo(self.leitor, self.exemplar, self.operador)

    def test_impede_novo_emprestimo_quando_ha_atraso(self):
        registrar_emprestimo(self.leitor, self.exemplar, self.operador, timezone.localdate() - timedelta(days=15))
        with self.assertRaisesMessage(ValidationError, "atraso"):
            registrar_emprestimo(self.leitor, self.novo_exemplar(2), self.operador)

    def test_impede_exemplar_indisponivel(self):
        self.exemplar.situacao = Exemplar.Situacao.INDISPONIVEL
        self.exemplar.save()
        with self.assertRaisesMessage(ValidationError, "não está disponível"):
            registrar_emprestimo(self.leitor, self.exemplar, self.operador)

    def test_devolucao_disponibiliza_exemplar(self):
        emprestimo = registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        registrar_devolucao(emprestimo, self.operador, Exemplar.Situacao.DISPONIVEL)
        emprestimo.refresh_from_db()
        self.exemplar.refresh_from_db()
        self.assertEqual(emprestimo.situacao, Emprestimo.Situacao.DEVOLVIDO)
        self.assertEqual(self.exemplar.situacao, Exemplar.Situacao.DISPONIVEL)

    def test_devolucao_indisponivel_exige_observacao(self):
        emprestimo = registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        with self.assertRaisesMessage(ValidationError, "observação"):
            registrar_devolucao(emprestimo, self.operador, Exemplar.Situacao.INDISPONIVEL)

    def test_cancelamento_preserva_registro_e_libera_exemplar(self):
        emprestimo = registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        cancelar_emprestimo(emprestimo, self.operador, "Lançamento incorreto")
        emprestimo.refresh_from_db()
        self.exemplar.refresh_from_db()
        self.assertEqual(emprestimo.situacao, Emprestimo.Situacao.CANCELADO)
        self.assertEqual(emprestimo.motivo_cancelamento, "Lançamento incorreto")
        self.assertEqual(self.exemplar.situacao, Exemplar.Situacao.DISPONIVEL)

    def test_nao_devolve_duas_vezes(self):
        emprestimo = registrar_emprestimo(self.leitor, self.exemplar, self.operador)
        registrar_devolucao(emprestimo, self.operador, Exemplar.Situacao.DISPONIVEL)
        with self.assertRaisesMessage(ValidationError, "ativos"):
            registrar_devolucao(emprestimo, self.operador, Exemplar.Situacao.DISPONIVEL)
