
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import Profile


class Command(BaseCommand):
    help = "Create or update the three evaluation demo accounts."

    @transaction.atomic
    def handle(self, *args, **kwargs):
        User = get_user_model()

        accounts = [
            {
                "role": "admin",
                "username_env": "EVAL_ADMIN_USERNAME",
                "password_env": "EVAL_ADMIN_PASSWORD",
            },
            {
                "role": "auditor",
                "username_env": "EVAL_AUDITOR_USERNAME",
                "password_env": "EVAL_AUDITOR_PASSWORD",
            },
            {
                "role": "technician",
                "username_env": "EVAL_TECHNICIAN_USERNAME",
                "password_env": "EVAL_TECHNICIAN_PASSWORD",
            },
        ]

        for account in accounts:
            username = os.environ.get(account["username_env"])
            password = os.environ.get(account["password_env"])

            if not username or not password:
                raise CommandError(
                    f"Missing environment variable: "
                    f"{account['username_env']} or {account['password_env']}"
                )

            if len(password) < 12 or len(password) > 128 or any(c.isspace() for c in password):
                raise CommandError(
                    f"{account['password_env']} must contain 12-128 "
                    "characters without whitespace."
                )

            user, created = User.objects.get_or_create(
                username=username
            )

            user.set_password(password)
            user.is_active = True

            if account["role"] == "admin":
                user.is_staff = True
                user.is_superuser = True
            else:
                user.is_staff = False
                user.is_superuser = False

            user.save()

            Profile.objects.update_or_create(
                user=user,
                defaults={"role": account["role"]}
            )

            action = "Created" if created else "Updated"

            self.stdout.write(
                self.style.SUCCESS(
                    f"{action} {account['role']} account: {username}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS("Demo account setup completed.")
        )
