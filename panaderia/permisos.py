from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def acceso(administrador=False, solo_lectura=False):

    def decorar(view):

        @login_required
        @wraps(view)
        def protegida(request, *args, **kwargs):

            if request.user.is_superuser:
                return view(request, *args, **kwargs)

            es_vendedor = request.user.groups.filter(
                name='Vendedor'
            ).exists()

            if not es_vendedor:
                raise PermissionDenied

            if administrador:
                raise PermissionDenied

            if solo_lectura and request.method not in ('GET', 'HEAD'):
                raise PermissionDenied

            return view(request, *args, **kwargs)

        return protegida

    return decorar