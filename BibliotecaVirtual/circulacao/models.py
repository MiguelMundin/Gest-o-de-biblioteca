from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone


class Emprestimo(models.Model):
    class Situacao(models.TextChoices):
        ATIVO = "ATIVO", "Ativo"
        DEVOLVIDO = "DEVOLVIDO", "Devolvido"
        CANCELADO = "CANCELADO", "Cancelado"

    leitor = models.ForeignKey("contas.Leitor", on_delete=models.PROTECT, related_name="emprestimos")
    exemplar = models.ForeignKey("acervo.Exemplar", on_delete=models.PROTECT, related_name="emprestimos")
    data_emprestimo = models.DateField("data do empréstimo")
    data_prevista = models.DateField("data prevista para devolução")
    data_devolucao = models.DateField("data da devolução", null=True, blank=True)
    situacao = models.CharField(max_length=10, choices=Situacao.choices, default=Situacao.ATIVO)
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="emprestimos_registrados")
    devolvido_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="devolucoes_registradas", null=True, blank=True)
    cancelado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="emprestimos_cancelados", null=True, blank=True)
    cancelado_em = models.DateTimeField(null=True, blank=True)
    motivo_cancelamento = models.CharField(max_length=250, blank=True)
    observacao_devolucao = models.CharField("observação da devolução", max_length=250, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data_emprestimo", "-id"]
        constraints = [
            models.UniqueConstraint(fields=["exemplar"], condition=Q(situacao="ATIVO"), name="um_emprestimo_ativo_por_exemplar")
        ]

    @property
    def atrasado(self):
        return self.situacao == self.Situacao.ATIVO and self.data_prevista < timezone.localdate()

    def __str__(self):
        return f"{self.leitor} - {self.exemplar}"
