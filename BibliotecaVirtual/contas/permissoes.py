from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


ADMINISTRADOR = "Administrador"
BIBLIOTECARIO = "Bibliotecário"
LEITOR = "Leitor"


def usuario_no_grupo(usuario, *grupos):
    return usuario.is_authenticated and (usuario.is_superuser or usuario.groups.filter(name__in=grupos).exists())


def grupos_necessarios(*grupos):
    def decorator(view):
        @login_required
        @wraps(view)
        def protegida(request, *args, **kwargs):
            if not usuario_no_grupo(request.user, *grupos):
                raise PermissionDenied
            return view(request, *args, **kwargs)

        return protegida

    return decorator


operador_necessario = grupos_necessarios(ADMINISTRADOR, BIBLIOTECARIO)
administrador_necessario = grupos_necessarios(ADMINISTRADOR)
leitor_necessario = grupos_necessarios(LEITOR)
