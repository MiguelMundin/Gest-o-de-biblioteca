from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("acervo.urls")),
    path("contas/", include("contas.urls")),
    path("circulacao/", include("circulacao.urls")),
    path("relatorios/", include("relatorios.urls")),
]
