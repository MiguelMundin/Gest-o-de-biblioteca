from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render
from django.utils import timezone

from acervo.models import Categoria, Exemplar, Livro
from circulacao.models import Emprestimo
from contas.models import Leitor, Usuario
from contas.permissoes import ADMINISTRADOR, BIBLIOTECARIO, operador_necessario


def _texto(request):
    return request.GET.get("q", "").strip()


def _pagina_ou_todos(request, queryset):
    if request.GET.get("imprimir") == "1":
        return queryset[:500]
    return Paginator(queryset, 20).get_page(request.GET.get("page"))


def _render(request, titulo, tipo, queryset, extras=None):
    contexto = {
        "titulo": titulo,
        "tipo": tipo,
        "resultados": _pagina_ou_todos(request, queryset),
        "impressao": request.GET.get("imprimir") == "1",
        "emitido_em": timezone.localtime(),
        "busca": _texto(request),
    }
    contexto.update(extras or {})
    return render(request, "relatorios/relatorio.html", contexto)


@operador_necessario
def livros(request):
    qs = Livro.objects.prefetch_related("autores").select_related("categoria")
    if _texto(request):
        qs = qs.filter(Q(titulo__icontains=_texto(request)) | Q(autores__nome__icontains=_texto(request))).distinct()
    if request.GET.get("situacao") in ["ativo", "inativo"]:
        qs = qs.filter(ativo=request.GET["situacao"] == "ativo")
    if request.GET.get("categoria"):
        qs = qs.filter(categoria_id=request.GET["categoria"])
    return _render(request, "Relatório de livros", "livros", qs, {"categorias": Categoria.objects.all()})


@operador_necessario
def exemplares(request):
    qs = Exemplar.objects.select_related("livro")
    if _texto(request):
        qs = qs.filter(Q(livro__titulo__icontains=_texto(request)) | Q(codigo_patrimonial__icontains=_texto(request)) | Q(localizacao__icontains=_texto(request)))
    if request.GET.get("situacao"):
        qs = qs.filter(situacao=request.GET["situacao"])
    return _render(request, "Relatório de exemplares", "exemplares", qs, {"situacoes": Exemplar.Situacao.choices})


@operador_necessario
def funcionarios(request):
    qs = Usuario.objects.filter(Q(groups__name__in=[ADMINISTRADOR, BIBLIOTECARIO]) | Q(is_superuser=True)).prefetch_related("groups").distinct().order_by("nome_completo")
    if _texto(request):
        qs = qs.filter(Q(nome_completo__icontains=_texto(request)) | Q(username__icontains=_texto(request)))
    if request.GET.get("situacao") in ["ativo", "inativo"]:
        qs = qs.filter(is_active=request.GET["situacao"] == "ativo")
    if request.GET.get("perfil"):
        qs = qs.filter(groups__name=request.GET["perfil"])
    return _render(request, "Relatório de funcionários", "funcionarios", qs, {"perfis": [ADMINISTRADOR, BIBLIOTECARIO]})


@operador_necessario
def leitores(request):
    qs = Leitor.objects.select_related("usuario")
    if _texto(request):
        qs = qs.filter(Q(usuario__nome_completo__icontains=_texto(request)) | Q(matricula__icontains=_texto(request)))
    if request.GET.get("situacao"):
        qs = qs.filter(situacao=request.GET["situacao"])
    if request.GET.get("tipo"):
        qs = qs.filter(tipo=request.GET["tipo"])
    return _render(request, "Relatório de leitores", "leitores", qs, {"situacoes": Leitor.Situacao.choices, "tipos": Leitor.Tipo.choices})


def _filtrar_emprestimos(request, qs):
    if _texto(request):
        qs = qs.filter(Q(leitor__usuario__nome_completo__icontains=_texto(request)) | Q(exemplar__livro__titulo__icontains=_texto(request)) | Q(exemplar__codigo_patrimonial__icontains=_texto(request)))
    if request.GET.get("data_inicio"):
        qs = qs.filter(data_emprestimo__gte=request.GET["data_inicio"])
    if request.GET.get("data_fim"):
        qs = qs.filter(data_prevista__lte=request.GET["data_fim"])
    return qs


@operador_necessario
def emprestimos_ativos(request):
    qs = Emprestimo.objects.filter(situacao=Emprestimo.Situacao.ATIVO).select_related("leitor__usuario", "exemplar__livro")
    if request.GET.get("atraso") == "sim":
        qs = qs.filter(data_prevista__lt=timezone.localdate())
    elif request.GET.get("atraso") == "nao":
        qs = qs.filter(data_prevista__gte=timezone.localdate())
    return _render(request, "Relatório de empréstimos ativos", "emprestimos", _filtrar_emprestimos(request, qs), {"hoje": timezone.localdate()})


@operador_necessario
def atrasos(request):
    qs = Emprestimo.objects.filter(situacao=Emprestimo.Situacao.ATIVO, data_prevista__lt=timezone.localdate()).select_related("leitor__usuario", "exemplar__livro")
    return _render(request, "Relatório de empréstimos em atraso", "emprestimos", _filtrar_emprestimos(request, qs), {"hoje": timezone.localdate()})
