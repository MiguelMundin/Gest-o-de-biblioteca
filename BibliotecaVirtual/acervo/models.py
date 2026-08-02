from datetime import date

from django.core.exceptions import ValidationError
from django.db import models


class Autor(models.Model):
    nome = models.CharField(max_length=150)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Categoria(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Livro(models.Model):
    titulo = models.CharField("título", max_length=200)
    autores = models.ManyToManyField(Autor, related_name="livros")
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="livros")
    editora = models.CharField(max_length=120, blank=True)
    isbn = models.CharField("ISBN", max_length=20, unique=True, null=True, blank=True)
    ano_publicacao = models.PositiveSmallIntegerField("ano de publicação", null=True, blank=True)
    edicao = models.CharField("edição", max_length=30, blank=True)
    resumo = models.TextField(blank=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["titulo"]

    def clean(self):
        if self.ano_publicacao and not 1000 <= self.ano_publicacao <= date.today().year:
            raise ValidationError({"ano_publicacao": "Informe um ano válido."})
        if self.isbn == "":
            self.isbn = None

    def save(self, *args, **kwargs):
        self.full_clean(exclude=["autores"])
        super().save(*args, **kwargs)

    @property
    def quantidade_disponivel(self):
        return self.exemplares.filter(situacao=Exemplar.Situacao.DISPONIVEL).count()

    def __str__(self):
        return self.titulo


class Exemplar(models.Model):
    class Situacao(models.TextChoices):
        DISPONIVEL = "DISPONIVEL", "Disponível"
        EMPRESTADO = "EMPRESTADO", "Emprestado"
        INDISPONIVEL = "INDISPONIVEL", "Indisponível"

    livro = models.ForeignKey(Livro, on_delete=models.PROTECT, related_name="exemplares")
    codigo_patrimonial = models.CharField("código patrimonial", max_length=40, unique=True)
    localizacao = models.CharField("localização", max_length=100)
    situacao = models.CharField(max_length=15, choices=Situacao.choices, default=Situacao.DISPONIVEL)
    observacao = models.CharField("observação", max_length=250, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["codigo_patrimonial"]

    def __str__(self):
        return f"{self.codigo_patrimonial} - {self.livro.titulo}"
