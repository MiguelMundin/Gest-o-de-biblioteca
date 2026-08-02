from .permissoes import ADMINISTRADOR, BIBLIOTECARIO, LEITOR, usuario_no_grupo


def perfis_usuario(request):
    usuario = request.user
    return {
        "eh_administrador": usuario_no_grupo(usuario, ADMINISTRADOR),
        "eh_bibliotecario": usuario_no_grupo(usuario, BIBLIOTECARIO),
        "eh_operador": usuario_no_grupo(usuario, ADMINISTRADOR, BIBLIOTECARIO),
        "eh_leitor": usuario_no_grupo(usuario, LEITOR),
    }
