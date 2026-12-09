from getpass import getpass
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

class Command(BaseCommand):
    help = 'Configura las cuentas locales iniciales sin sobrescribir usuarios existentes.'

    def handle(self, *args, **options):
        grupo, _ = Group.objects.get_or_create(name='Vendedor')
        for nombre, admin in [('admin', True), ('vendedor', False)]:
            if User.objects.filter(username=nombre).exists():
                continue
            usuario = User(username=nombre, is_staff=admin, is_superuser=admin)
            while True:
                clave = getpass(f'Contrasena para {nombre}: ')
                if clave != getpass('Repite la contrasena: '):
                    self.stderr.write('Las contrasenas no coinciden.')
                    continue
                try:
                    validate_password(clave, usuario)
                except ValidationError as exc:
                    self.stderr.write('; '.join(exc.messages))
                    continue
                break
            usuario.set_password(clave)
            usuario.save()
            if not admin:
                usuario.groups.add(grupo)
            self.stdout.write(self.style.SUCCESS(f'Cuenta {nombre} creada.'))
