from django import forms

from contas.forms import BootstrapFormMixin

from .models import Autor, Categoria, Exemplar, Livro


class AutorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Autor
        fields = ["nome", "ativo"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.aplicar_bootstrap()


class CategoriaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nome", "ativo"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.aplicar_bootstrap()


class LivroForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Livro
        fields = ["titulo", "autores", "categoria", "editora", "isbn", "ano_publicacao", "edicao", "resumo", "ativo"]
        widgets = {"autores": forms.SelectMultiple(attrs={"size": 6}), "resumo": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        autores_atuais = self.instance.autores.all() if self.instance.pk else Autor.objects.none()
        self.fields["autores"].queryset = (Autor.objects.filter(ativo=True) | autores_atuais).distinct()
        categorias = Categoria.objects.filter(ativo=True)
        if self.instance.pk:
            categorias = Categoria.objects.filter(pk=self.instance.categoria_id) | categorias
        self.fields["categoria"].queryset = categorias.distinct()
        self.aplicar_bootstrap()


class ExemplarForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Exemplar
        fields = ["livro", "codigo_patrimonial", "localizacao", "situacao", "observacao"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        livros = Livro.objects.filter(ativo=True)
        if self.instance.pk:
            livros = Livro.objects.filter(pk=self.instance.livro_id) | livros
        self.fields["livro"].queryset = livros.distinct()
        self.fields["situacao"].choices = [
            (Exemplar.Situacao.DISPONIVEL, "Disponível"),
            (Exemplar.Situacao.INDISPONIVEL, "Indisponível"),
        ]
        self.aplicar_bootstrap()
