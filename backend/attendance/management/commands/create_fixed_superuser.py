from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Crea o actualiza el superusuario fijo admin / lufiano."

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@example.com",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        user.is_staff = True
        user.is_superuser = True
        user.set_password("lufiano")
        user.save(update_fields=["password", "is_staff", "is_superuser"])

        self.stdout.write(
            self.style.SUCCESS(
                "Superusuario fijo creado/actualizado: admin / lufiano"
            )
        )
#/los cambios se suman 