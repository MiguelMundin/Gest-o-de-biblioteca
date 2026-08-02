from django.urls import path

from . import views

app_name = "relatorios"

urlpatterns = [
    path("livros/", views.livros, name="livros"),
    path("exemplares/", views.exemplares, name="exemplares"),
    path("funcionarios/", views.funcionarios, name="funcionarios"),
    path("leitores/", views.leitores, name="leitores"),
    path("emprestimos/", views.emprestimos_ativos, name="emprestimos"),
    path("atrasos/", views.atrasos, name="atrasos"),
]
