from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from contas.permissoes import operador_necessario

from .forms import AutorForm, CategoriaForm, ExemplarForm, LivroForm
from .models import Autor, Categoria, Exemplar, Livro


def catalogo(request):
    busca = request.GET.get("q", "").strip()
    categoria = request.GET.get("categoria", "")
    livros = Livro.objects.filter(ativo=True).prefetch_related("autores").select_related("categoria")
    if busca:
        livros = livros.filter(Q(titulo__icontains=busca) | Q(autores__nome__icontains=busca)).distinct()
    if categoria:
        livros = livros.filter(categoria_id=categoria)
    pagina = Paginator(livros, 9).get_page(request.GET.get("page"))
    return render(request, "acervo/catalogo.html", {"pagina": pagina, "busca": busca, "categoria": categoria, "categorias": Categoria.objects.filter(ativo=True)})


def livro_detalhe(request, pk):
    livro = get_object_or_404(Livro.objects.prefetch_related("autores", "exemplares"), pk=pk, ativo=True)
    return render(request, "acervo/livro_detalhe.html", {"livro": livro})


def _lista(request, queryset, template):
    busca = request.GET.get("q", "").strip()
    if busca:
        queryset = queryset.filter(nome__icontains=busca)
    return render(request, template, {"pagina": Paginator(queryset, 10).get_page(request.GET.get("page")), "busca": busca})


@operador_necessario
def autores_lista(request):
    return _lista(request, Autor.objects.all(), "acervo/autores_lista.html")


@operador_necessario
def categorias_lista(request):
    return _lista(request, Categoria.objects.all(), "acervo/categorias_lista.html")


def _salvar_form(request, instancia, form_class, titulo, retorno):
    form = form_class(request.POST or None, instance=instancia)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"{titulo} salvo com sucesso.")
        return redirect(retorno)
    return render(request, "components/formulario.html", {"form": form, "titulo": titulo})


@operador_necessario
def autor_form(request, pk=None):
    return _salvar_form(request, get_object_or_404(Autor, pk=pk) if pk else None, AutorForm, "Autor", "acervo:autores_lista")


@operador_necessario
def categoria_form(request, pk=None):
    return _salvar_form(request, get_object_or_404(Categoria, pk=pk) if pk else None, CategoriaForm, "Categoria", "acervo:categorias_lista")


@operador_necessario
def livros_lista(request):
    busca = request.GET.get("q", "").strip()
    livros = Livro.objects.prefetch_related("autores").select_related("categoria")
    if busca:
        livros = livros.filter(Q(titulo__icontains=busca) | Q(autores__nome__icontains=busca)).distinct()
    pagina = Paginator(livros, 10).get_page(request.GET.get("page"))
    return render(request, "acervo/livros_lista.html", {"pagina": pagina, "busca": busca})


@operador_necessario
def livro_form(request, pk=None):
    return _salvar_form(request, get_object_or_404(Livro, pk=pk) if pk else None, LivroForm, "Livro", "acervo:livros_lista")


@operador_necessario
def exemplares_lista(request):
    busca = request.GET.get("q", "").strip()
    exemplares = Exemplar.objects.select_related("livro")
    if busca:
        exemplares = exemplares.filter(Q(codigo_patrimonial__icontains=busca) | Q(livro__titulo__icontains=busca))
    pagina = Paginator(exemplares, 10).get_page(request.GET.get("page"))
    return render(request, "acervo/exemplares_lista.html", {"pagina": pagina, "busca": busca})


@operador_necessario
def exemplar_form(request, pk=None):
    exemplar = get_object_or_404(Exemplar, pk=pk) if pk else None
    if exemplar and exemplar.situacao == Exemplar.Situacao.EMPRESTADO:
        messages.warning(request, "Um exemplar emprestado só pode ser alterado pela devolução ou pelo cancelamento.")
        return redirect("acervo:exemplares_lista")
    return _salvar_form(request, exemplar, ExemplarForm, "Exemplar", "acervo:exemplares_lista")
