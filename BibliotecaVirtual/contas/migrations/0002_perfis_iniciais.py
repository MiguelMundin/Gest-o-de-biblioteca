from django.db import migrations


def criar_perfis(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")

    administrador, _ = Group.objects.get_or_create(name="Administrador")
    bibliotecario, _ = Group.objects.get_or_create(name="Bibliotecário")
    leitor, _ = Group.objects.get_or_create(name="Leitor")

    permissoes_projeto = Permission.objects.filter(
        content_type__app_label__in=["contas", "acervo", "circulacao"]
    )
    administrador.permissions.set(permissoes_projeto)

    permissoes_bibliotecario = permissoes_projeto.exclude(
        content_type__app_label="contas", content_type__model="usuario"
    )
    bibliotecario.permissions.set(permissoes_bibliotecario)

    permissoes_leitor = Permission.objects.filter(
        codename__in=["view_livro", "view_exemplar", "view_emprestimo"]
    )
    leitor.permissions.set(permissoes_leitor)


def remover_perfis(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name__in=["Administrador", "Bibliotecário", "Leitor"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("contas", "0001_initial"),
        ("acervo", "0001_initial"),
        ("circulacao", "0002_initial"),
    ]

    operations = [migrations.RunPython(criar_perfis, remover_perfis)]
