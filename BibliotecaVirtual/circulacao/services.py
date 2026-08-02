from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from acervo.models import Exemplar
from contas.models import Leitor

from .models import Emprestimo


@transaction.atomic
def registrar_emprestimo(leitor, exemplar, operador, data_emprestimo=None):
    hoje = data_emprestimo or timezone.localdate()
    leitor = Leitor.objects.select_for_update().select_related("usuario").get(pk=leitor.pk)
    exemplar = Exemplar.objects.select_for_update().select_related("livro").get(pk=exemplar.pk)

    if leitor.situacao != Leitor.Situacao.ATIVO or not leitor.usuario.is_active:
        raise ValidationError("O leitor precisa estar ativo e sem bloqueio manual.")
    if Emprestimo.objects.filter(leitor=leitor, situacao=Emprestimo.Situacao.ATIVO, data_prevista__lt=hoje).exists():
        raise ValidationError("O leitor possui empréstimo em atraso.")
    if Emprestimo.objects.filter(leitor=leitor, situacao=Emprestimo.Situacao.ATIVO).count() >= 3:
        raise ValidationError("O leitor já atingiu o limite de três empréstimos ativos.")
    if not exemplar.livro.ativo or exemplar.situacao != Exemplar.Situacao.DISPONIVEL:
        raise ValidationError("O exemplar não está disponível para empréstimo.")

    emprestimo = Emprestimo.objects.create(
        leitor=leitor,
        exemplar=exemplar,
        data_emprestimo=hoje,
        data_prevista=hoje + timedelta(days=14),
        registrado_por=operador,
    )
    exemplar.situacao = Exemplar.Situacao.EMPRESTADO
    exemplar.save(update_fields=["situacao", "atualizado_em"])
    return emprestimo


@transaction.atomic
def registrar_devolucao(emprestimo, operador, destino, observacao=""):
    emprestimo = Emprestimo.objects.select_for_update().get(pk=emprestimo.pk)
    exemplar = Exemplar.objects.select_for_update().get(pk=emprestimo.exemplar_id)
    if emprestimo.situacao != Emprestimo.Situacao.ATIVO:
        raise ValidationError("Somente empréstimos ativos podem ser devolvidos.")
    if destino == Exemplar.Situacao.INDISPONIVEL and not observacao.strip():
        raise ValidationError("Informe uma observação para o exemplar indisponível.")

    emprestimo.situacao = Emprestimo.Situacao.DEVOLVIDO
    emprestimo.data_devolucao = timezone.localdate()
    emprestimo.devolvido_por = operador
    emprestimo.observacao_devolucao = observacao.strip()
    emprestimo.save(update_fields=["situacao", "data_devolucao", "devolvido_por", "observacao_devolucao"])
    exemplar.situacao = destino
    if destino == Exemplar.Situacao.INDISPONIVEL:
        exemplar.observacao = observacao.strip()
    exemplar.save(update_fields=["situacao", "observacao", "atualizado_em"])
    return emprestimo


@transaction.atomic
def cancelar_emprestimo(emprestimo, operador, motivo):
    emprestimo = Emprestimo.objects.select_for_update().get(pk=emprestimo.pk)
    exemplar = Exemplar.objects.select_for_update().get(pk=emprestimo.exemplar_id)
    if emprestimo.situacao != Emprestimo.Situacao.ATIVO:
        raise ValidationError("Somente empréstimos ativos podem ser cancelados.")
    if not motivo.strip():
        raise ValidationError("Informe o motivo do cancelamento.")

    emprestimo.situacao = Emprestimo.Situacao.CANCELADO
    emprestimo.cancelado_por = operador
    emprestimo.cancelado_em = timezone.now()
    emprestimo.motivo_cancelamento = motivo.strip()
    emprestimo.save(update_fields=["situacao", "cancelado_por", "cancelado_em", "motivo_cancelamento"])
    exemplar.situacao = Exemplar.Situacao.DISPONIVEL
    exemplar.save(update_fields=["situacao", "atualizado_em"])
    return emprestimo
