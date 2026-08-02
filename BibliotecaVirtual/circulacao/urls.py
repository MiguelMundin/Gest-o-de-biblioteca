from django.urls import path

from . import views

app_name = "circulacao"

urlpatterns = [
    path("", views.emprestimos_lista, name="emprestimos_lista"),
    path("novo/", views.emprestimo_novo, name="emprestimo_novo"),
    path("<int:pk>/devolver/", views.devolucao, name="devolucao"),
    path("<int:pk>/cancelar/", views.cancelamento, name="cancelamento"),
    path("minha-area/", views.area_leitor, name="area_leitor"),
]
