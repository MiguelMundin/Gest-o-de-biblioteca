from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models


class Usuario(AbstractUser):
    nome_completo = models.CharField("nome completo", max_length=150)
    email = models.EmailField("e-mail")
    REQUIRED_FIELDS = ["nome_completo", "email"]

    class Meta:
        verbose_name = "usuário"
        verbose_name_plural = "usuários"

    def __str__(self):
        return self.nome_completo or self.username


class Leitor(models.Model):
    class Tipo(models.TextChoices):
        ALUNO = "ALUNO", "Aluno"
        PROFESSOR = "PROFESSOR", "Professor"
        OUTRO = "OUTRO", "Outro"

    class Situacao(models.TextChoices):
        ATIVO = "ATIVO", "Ativo"
        INATIVO = "INATIVO", "Inativo"
        BLOQUEADO = "BLOQUEADO", "Bloqueado"

    usuario = models.OneToOneField(Usuario, on_delete=models.PROTECT, related_name="leitor")
    matricula = models.CharField("matrícula", max_length=30, unique=True)
    tipo = models.CharField(max_length=10, choices=Tipo.choices)
    telefone = models.CharField(max_length=20, blank=True)
    situacao = models.CharField(max_length=10, choices=Situacao.choices, default=Situacao.ATIVO)
    motivo_bloqueio = models.CharField("motivo do bloqueio", max_length=250, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["usuario__nome_completo"]
        verbose_name = "leitor"
        verbose_name_plural = "leitores"

    def clean(self):
        if self.situacao == self.Situacao.BLOQUEADO and not self.motivo_bloqueio.strip():
            raise ValidationError({"motivo_bloqueio": "Informe o motivo do bloqueio."})
        if self.situacao != self.Situacao.BLOQUEADO:
            self.motivo_bloqueio = ""

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.usuario.nome_completo} ({self.matricula})"
