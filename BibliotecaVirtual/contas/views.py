from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FuncionarioForm, LeitorForm
from .models import Leitor, Usuario
from .permissoes import ADMINISTRADOR, BIBLIOTECARIO, administrador_necessario, leitor_necessario, operador_necessario, usuario_no_grupo


@login_required
def inicio(request):
    if hasattr(request.user, "leitor"):
        return redirect("circulacao:area_leitor")
    return render(request, "contas/inicio.html")


@operador_necessario
def leitores_lista(request):
    busca = request.GET.get("q", "").strip()
    leitores = Leitor.objects.select_related("usuario")
    if busca:
        leitores = leitores.filter(Q(usuario__nome_completo__icontains=busca) | Q(matricula__icontains=busca))
    pagina = Paginator(leitores, 10).get_page(request.GET.get("page"))
    return render(request, "contas/leitores_lista.html", {"pagina": pagina, "busca": busca})


@operador_necessario
def leitor_form(request, pk=None):
    leitor = get_object_or_404(Leitor, pk=pk) if pk else None
    form = LeitorForm(request.POST or None, instance=leitor)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Leitor salvo com sucesso.")
        return redirect("contas:leitores_lista")
    return render(request, "components/formulario.html", {"form": form, "titulo": "Editar leitor" if leitor else "Novo leitor"})


@administrador_necessario
def funcionarios_lista(request):
    busca = request.GET.get("q", "").strip()
    funcionarios = Usuario.objects.filter(Q(groups__name__in=[ADMINISTRADOR, BIBLIOTECARIO]) | Q(is_superuser=True)).distinct()
    if busca:
        funcionarios = funcionarios.filter(Q(nome_completo__icontains=busca) | Q(username__icontains=busca))
    pagina = Paginator(funcionarios.order_by("nome_completo"), 10).get_page(request.GET.get("page"))
    return render(request, "contas/funcionarios_lista.html", {"pagina": pagina, "busca": busca})


@administrador_necessario
def funcionario_form(request, pk=None):
    funcionario = get_object_or_404(Usuario, pk=pk) if pk else None
    form = FuncionarioForm(request.POST or None, instance=funcionario)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Funcionário salvo com sucesso.")
        return redirect("contas:funcionarios_lista")
    return render(request, "components/formulario.html", {"form": form, "titulo": "Editar funcionário" if funcionario else "Novo funcionário"})


@login_required
def alterar_senha(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    for campo in form.fields.values():
        campo.widget.attrs["class"] = "form-control"
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        update_session_auth_hash(request, usuario)
        messages.success(request, "Senha alterada com sucesso.")
        return redirect("contas:inicio")
    return render(request, "components/formulario.html", {"form": form, "titulo": "Alterar senha"})


@leitor_necessario
def meu_cadastro(request):
    return render(request, "contas/meu_cadastro.html", {"leitor": request.user.leitor})
