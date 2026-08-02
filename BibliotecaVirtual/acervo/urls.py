from django.urls import path

from . import views

app_name = "acervo"

urlpatterns = [
    path("", views.catalogo, name="catalogo"),
    path("livro/<int:pk>/", views.livro_detalhe, name="livro_detalhe"),
    path("acervo/autores/", views.autores_lista, name="autores_lista"),
    path("acervo/autores/novo/", views.autor_form, name="autor_novo"),
    path("acervo/autores/<int:pk>/editar/", views.autor_form, name="autor_editar"),
    path("acervo/categorias/", views.categorias_lista, name="categorias_lista"),
    path("acervo/categorias/nova/", views.categoria_form, name="categoria_nova"),
    path("acervo/categorias/<int:pk>/editar/", views.categoria_form, name="categoria_editar"),
    path("acervo/livros/", views.livros_lista, name="livros_lista"),
    path("acervo/livros/novo/", views.livro_form, name="livro_novo"),
    path("acervo/livros/<int:pk>/editar/", views.livro_form, name="livro_editar"),
    path("acervo/exemplares/", views.exemplares_lista, name="exemplares_lista"),
    path("acervo/exemplares/novo/", views.exemplar_form, name="exemplar_novo"),
    path("acervo/exemplares/<int:pk>/editar/", views.exemplar_form, name="exemplar_editar"),
]
