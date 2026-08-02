from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from contas.permissoes import leitor_necessario, operador_necessario

from .forms import CancelamentoForm, DevolucaoForm, EmprestimoForm
from .models import Emprestimo
from .services import cancelar_emprestimo, registrar_devolucao, registrar_emprestimo


@operador_necessario
def emprestimos_lista(request):
    busca = request.GET.get("q", "").strip()
    situacao = request.GET.get("situacao", Emprestimo.Situacao.ATIVO)
    emprestimos = Emprestimo.objects.select_related("leitor__usuario", "exemplar__livro")
    if situacao:
        emprestimos = emprestimos.filter(situacao=situacao)
    if busca:
        emprestimos = emprestimos.filter(Q(leitor__usuario__nome_completo__icontains=busca) | Q(exemplar__livro__titulo__icontains=busca) | Q(exemplar__codigo_patrimonial__icontains=busca))
    pagina = Paginator(emprestimos, 10).get_page(request.GET.get("page"))
    return render(request, "circulacao/emprestimos_lista.html", {"pagina": pagina, "busca": busca, "situacao": situacao, "hoje": timezone.localdate(), "situacoes": Emprestimo.Situacao.choices})


@operador_necessario
def emprestimo_novo(request):
    form = EmprestimoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            registrar_emprestimo(form.cleaned_data["leitor"], form.cleaned_data["exemplar"], request.user)
        except ValidationError as erro:
            form.add_error(None, erro.message)
        else:
            messages.success(request, "Empréstimo registrado com sucesso.")
            return redirect("circulacao:emprestimos_lista")
    return render(request, "components/formulario.html", {"form": form, "titulo": "Novo empréstimo"})


@operador_necessario
def devolucao(request, pk):
    emprestimo = get_object_or_404(Emprestimo.objects.select_related("leitor__usuario", "exemplar__livro"), pk=pk)
    form = DevolucaoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            registrar_devolucao(emprestimo, request.user, form.cleaned_data["destino"], form.cleaned_data["observacao"])
        except ValidationError as erro:
            form.add_error(None, erro.message)
        else:
            messages.success(request, "Devolução registrada com sucesso.")
            return redirect("circulacao:emprestimos_lista")
    return render(request, "circulacao/movimentacao_form.html", {"form": form, "titulo": "Registrar devolução", "emprestimo": emprestimo})


@operador_necessario
def cancelamento(request, pk):
    emprestimo = get_object_or_404(Emprestimo.objects.select_related("leitor__usuario", "exemplar__livro"), pk=pk)
    form = CancelamentoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            cancelar_emprestimo(emprestimo, request.user, form.cleaned_data["motivo"])
        except ValidationError as erro:
            form.add_error(None, erro.message)
        else:
            messages.success(request, "Empréstimo cancelado com sucesso.")
            return redirect("circulacao:emprestimos_lista")
    return render(request, "circulacao/movimentacao_form.html", {"form": form, "titulo": "Cancelar empréstimo", "emprestimo": emprestimo})


@leitor_necessario
def area_leitor(request):
    leitor = request.user.leitor
    ativos = leitor.emprestimos.filter(situacao=Emprestimo.Situacao.ATIVO).select_related("exemplar__livro")
    historico = leitor.emprestimos.exclude(situacao=Emprestimo.Situacao.ATIVO).select_related("exemplar__livro")[:10]
    return render(request, "circulacao/area_leitor.html", {"leitor": leitor, "ativos": ativos, "historico": historico, "hoje": timezone.localdate()})
