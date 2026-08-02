from django import forms

from acervo.models import Exemplar
from contas.forms import BootstrapFormMixin
from contas.models import Leitor


class EmprestimoForm(BootstrapFormMixin, forms.Form):
    leitor = forms.ModelChoiceField(queryset=Leitor.objects.none())
    exemplar = forms.ModelChoiceField(queryset=Exemplar.objects.none())

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["leitor"].queryset = Leitor.objects.filter(situacao=Leitor.Situacao.ATIVO, usuario__is_active=True).select_related("usuario")
        self.fields["exemplar"].queryset = Exemplar.objects.filter(situacao=Exemplar.Situacao.DISPONIVEL, livro__ativo=True).select_related("livro")
        self.aplicar_bootstrap()


class DevolucaoForm(BootstrapFormMixin, forms.Form):
    destino = forms.ChoiceField(
        label="Situação do exemplar após a devolução",
        choices=[
            (Exemplar.Situacao.DISPONIVEL, "Disponível"),
            (Exemplar.Situacao.INDISPONIVEL, "Indisponível"),
        ],
    )
    observacao = forms.CharField(label="Observação", required=False, max_length=250, widget=forms.Textarea(attrs={"rows": 3}))

    def clean(self):
        dados = super().clean()
        if dados.get("destino") == Exemplar.Situacao.INDISPONIVEL and not dados.get("observacao", "").strip():
            self.add_error("observacao", "Informe o motivo da indisponibilidade.")
        return dados

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.aplicar_bootstrap()


class CancelamentoForm(BootstrapFormMixin, forms.Form):
    motivo = forms.CharField(max_length=250, widget=forms.Textarea(attrs={"rows": 3}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.aplicar_bootstrap()
