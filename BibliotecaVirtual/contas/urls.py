from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "contas"

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.inicio, name="inicio"),
    path("senha/", views.alterar_senha, name="alterar_senha"),
    path("meu-cadastro/", views.meu_cadastro, name="meu_cadastro"),
    path("leitores/", views.leitores_lista, name="leitores_lista"),
    path("leitores/novo/", views.leitor_form, name="leitor_novo"),
    path("leitores/<int:pk>/editar/", views.leitor_form, name="leitor_editar"),
    path("funcionarios/", views.funcionarios_lista, name="funcionarios_lista"),
    path("funcionarios/novo/", views.funcionario_form, name="funcionario_novo"),
    path("funcionarios/<int:pk>/editar/", views.funcionario_form, name="funcionario_editar"),
]
