from django import forms
from django.contrib.auth.models import Group
from django.db import transaction

from .models import Leitor, Usuario
from .permissoes import ADMINISTRADOR, BIBLIOTECARIO, LEITOR


class BootstrapFormMixin:
    def aplicar_bootstrap(self):
        for campo in self.fields.values():
            classe = "form-select" if isinstance(campo.widget, forms.Select) else "form-control"
            if isinstance(campo.widget, forms.CheckboxInput):
                classe = "form-check-input"
            campo.widget.attrs["class"] = classe


class LeitorForm(BootstrapFormMixin, forms.ModelForm):
    nome_completo = forms.CharField(label="Nome completo", max_length=150)
    email = forms.EmailField(label="E-mail")
    senha_inicial = forms.CharField(label="Senha inicial", widget=forms.PasswordInput, required=False)

    class Meta:
        model = Leitor
        fields = ["nome_completo", "matricula", "email", "tipo", "telefone", "situacao", "motivo_bloqueio", "senha_inicial"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["nome_completo"].initial = self.instance.usuario.nome_completo
            self.fields["email"].initial = self.instance.usuario.email
            self.fields["senha_inicial"].help_text = "Deixe em branco para manter a senha atual."
        else:
            self.fields["senha_inicial"].required = True
        self.aplicar_bootstrap()

    def clean_matricula(self):
        matricula = self.cleaned_data["matricula"].strip()
        usuarios = Usuario.objects.filter(username=matricula)
        if self.instance.pk:
            usuarios = usuarios.exclude(pk=self.instance.usuario_id)
        if usuarios.exists():
            raise forms.ValidationError("Esta matrícula já é usada como nome de acesso.")
        return matricula

    @transaction.atomic
    def save(self, commit=True):
        leitor = super().save(commit=False)
        if leitor.pk:
            usuario = leitor.usuario
        else:
            usuario = Usuario(username=self.cleaned_data["matricula"])
        usuario.username = self.cleaned_data["matricula"]
        usuario.nome_completo = self.cleaned_data["nome_completo"]
        usuario.email = self.cleaned_data["email"]
        usuario.is_active = leitor.situacao != Leitor.Situacao.INATIVO
        if self.cleaned_data.get("senha_inicial"):
            usuario.set_password(self.cleaned_data["senha_inicial"])
        usuario.save()
        grupo, _ = Group.objects.get_or_create(name=LEITOR)
        usuario.groups.set([grupo])
        leitor.usuario = usuario
        if commit:
            leitor.save()
        return leitor


class FuncionarioForm(BootstrapFormMixin, forms.ModelForm):
    perfil = forms.ChoiceField(choices=[(ADMINISTRADOR, ADMINISTRADOR), (BIBLIOTECARIO, BIBLIOTECARIO)])
    senha = forms.CharField(widget=forms.PasswordInput, required=False)

    class Meta:
        model = Usuario
        fields = ["username", "nome_completo", "email", "perfil", "is_active", "senha"]
        labels = {"username": "Nome de acesso", "is_active": "Ativo"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            grupo = self.instance.groups.filter(name__in=[ADMINISTRADOR, BIBLIOTECARIO]).first()
            self.fields["perfil"].initial = grupo.name if grupo else ADMINISTRADOR if self.instance.is_superuser else BIBLIOTECARIO
            self.fields["senha"].help_text = "Deixe em branco para manter a senha atual."
        else:
            self.fields["senha"].required = True
        self.aplicar_bootstrap()

    @transaction.atomic
    def save(self, commit=True):
        usuario = super().save(commit=False)
        if self.cleaned_data.get("senha"):
            usuario.set_password(self.cleaned_data["senha"])
        usuario.is_staff = True
        if commit:
            usuario.save()
            grupo, _ = Group.objects.get_or_create(name=self.cleaned_data["perfil"])
            usuario.groups.set([grupo])
        return usuario
