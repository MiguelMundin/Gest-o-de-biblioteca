from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Leitor, Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Dados do sistema", {"fields": ("nome_completo",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Dados do sistema", {"fields": ("nome_completo", "email")}),)


admin.site.register(Leitor)
